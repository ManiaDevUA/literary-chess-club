"""Local SQLite persistence for player profiles, opponents and statistics."""
from __future__ import annotations
import json
import os
import re
import sqlite3
from pathlib import Path
from datetime import datetime
from trainer import LESSONS

DATA_DIR = Path(os.environ.get("CHESS_DATA_DIR") or Path(__file__).resolve().parent / "data")
BACKUPS_KEPT = 5
DB_PATH = DATA_DIR / "chess.sqlite3"


class _ClosingSQLiteConnection(sqlite3.Connection):
    """SQLite context manager that also closes the connection on exit."""
    def __exit__(self, exc_type, exc_value, traceback):
        try:
            return super().__exit__(exc_type, exc_value, traceback)
        finally:
            self.close()


def identify_opening(sans: list[str]) -> str:
    """A compact local opening classifier based on the first plies."""
    seq = sans[:6]
    if seq[:2] == ["e4", "c5"]: return "Сицилійський захист"
    if seq[:2] == ["e4", "e6"]: return "Французький захист"
    if seq[:2] == ["e4", "c6"]: return "Захист Каро — Канн"
    if seq[:2] == ["e4", "d5"]: return "Скандинавський захист"
    if seq[:2] == ["e4", "Nf6"]: return "Захист Алехіна"
    if seq[:2] == ["e4", "e5"]:
        if seq[:5] == ["e4", "e5", "Nf3", "Nc6", "Bb5"]: return "Іспанська партія"
        if seq[:5] == ["e4", "e5", "Nf3", "Nc6", "Bc4"]: return "Італійська партія"
        if seq[:4] == ["e4", "e5", "Nf3", "Nf6"]: return "Дебют двох коней / захист Петрова"
        return "Відкрита гра"
    if seq[:3] == ["d4", "d5", "c4"]: return "Ферзевий гамбіт"
    if seq[:2] == ["d4", "Nf6"]:
        if seq[:4] == ["d4", "Nf6", "c4", "g6"]: return "Староіндійський захист"
        return "Індійський захист"
    if seq[:2] == ["d4", "d5"]: return "Закритий дебют"
    if seq[:1] == ["e4"]: return "Дебют королівського пішака"
    if seq[:1] == ["d4"]: return "Дебют ферзевого пішака"
    return "Інший дебют"


class Storage:
    def __init__(self, path: Path = DB_PATH):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.path = path
        if path.is_file() and path.stat().st_size:
            with self.connect() as db:
                old_version = int(db.execute("PRAGMA user_version").fetchone()[0])
            if old_version < 4:
                self.backup("before-migration")
        with self.connect() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS player (
                    id INTEGER PRIMARY KEY CHECK(id=1), name TEXT NOT NULL DEFAULT 'Гравець',
                    avatar TEXT NOT NULL DEFAULT '♟', elo INTEGER NOT NULL DEFAULT 150,
                    games INTEGER NOT NULL DEFAULT 0, wins INTEGER NOT NULL DEFAULT 0,
                    losses INTEGER NOT NULL DEFAULT 0, draws INTEGER NOT NULL DEFAULT 0,
                    avatar_media TEXT NOT NULL DEFAULT '', banner_media TEXT NOT NULL DEFAULT '',
                    description TEXT NOT NULL DEFAULT '', country TEXT NOT NULL DEFAULT '',
                    theme TEXT NOT NULL DEFAULT 'classic',
                    language TEXT NOT NULL DEFAULT 'uk'
                );
                INSERT OR IGNORE INTO player(id) VALUES(1);
                CREATE TABLE IF NOT EXISTS elo_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT NOT NULL, elo INTEGER NOT NULL
                );
                CREATE TABLE IF NOT EXISTS games (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT NOT NULL,
                    result TEXT NOT NULL, opponent TEXT NOT NULL, plies INTEGER NOT NULL,
                    opening TEXT NOT NULL, elo_before INTEGER NOT NULL, elo_after INTEGER NOT NULL
                );
                CREATE TABLE IF NOT EXISTS openings (
                    opening TEXT PRIMARY KEY, count INTEGER NOT NULL DEFAULT 0
                );
                CREATE TABLE IF NOT EXISTS opponents (
                    name TEXT PRIMARY KEY, avatar TEXT NOT NULL, style TEXT NOT NULL,
                    depth INTEGER NOT NULL, randomness INTEGER NOT NULL,
                    sacrifice INTEGER NOT NULL DEFAULT 0, rating INTEGER NOT NULL DEFAULT 1200
                );
                CREATE TABLE IF NOT EXISTS trainer_progress (
                    id INTEGER PRIMARY KEY CHECK(id=1),
                    completed INTEGER NOT NULL DEFAULT 0,
                    correct INTEGER NOT NULL DEFAULT 0,
                    mistakes INTEGER NOT NULL DEFAULT 0,
                    topic_mistakes TEXT NOT NULL DEFAULT '{}'
                );
                INSERT OR IGNORE INTO trainer_progress(id) VALUES(1);
            """)
            # Version 2 moves the initial rating from the old 1200 default to 150.
            # Only untouched legacy profiles are migrated; imported or played profiles
            # retain their actual rating.
            schema_version = int(db.execute("PRAGMA user_version").fetchone()[0])
            if schema_version < 2:
                player = db.execute("SELECT elo, games FROM player WHERE id=1").fetchone()
                history_count = db.execute("SELECT COUNT(*) FROM elo_history").fetchone()[0]
                if player and player["games"] == 0 and player["elo"] == 1200 and history_count <= 1:
                    db.execute("UPDATE player SET elo=150 WHERE id=1")
                    db.execute("DELETE FROM elo_history")
                    db.execute("INSERT INTO elo_history(created_at, elo) VALUES(?, 150)",
                               (datetime.now().isoformat(timespec="seconds"),))
                db.execute("PRAGMA user_version=2")
            # Version 3/4 add profile appearance fields and persistent Beho training progress.
            columns = {row[1] for row in db.execute("PRAGMA table_info(player)")}
            additions = {
                "avatar_media": "TEXT NOT NULL DEFAULT ''",
                "banner_media": "TEXT NOT NULL DEFAULT ''",
                "description": "TEXT NOT NULL DEFAULT ''",
                "country": "TEXT NOT NULL DEFAULT ''",
                "theme": "TEXT NOT NULL DEFAULT 'classic'",
                "language": "TEXT NOT NULL DEFAULT 'uk'",
            }
            for column, definition in additions.items():
                if column not in columns:
                    db.execute(f"ALTER TABLE player ADD COLUMN {column} {definition}")
            db.execute("PRAGMA user_version=4")
            if db.execute("SELECT COUNT(*) FROM elo_history").fetchone()[0] == 0:
                elo = db.execute("SELECT elo FROM player WHERE id=1").fetchone()[0]
                db.execute("INSERT INTO elo_history(created_at, elo) VALUES(?, ?)", (datetime.now().isoformat(timespec="seconds"), elo))

    def backup(self, reason: str) -> Path:
        """Copy the database into data/backups before a risky change."""
        folder = self.path.parent / "backups"
        folder.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        target = folder / f"{self.path.stem}-{stamp}-{reason}.sqlite3"
        source = sqlite3.connect(self.path)
        copy = sqlite3.connect(target)
        try:
            source.backup(copy)
        finally:
            copy.close()
            source.close()
        for old in sorted(folder.glob(f"{self.path.stem}-*.sqlite3"))[:-BACKUPS_KEPT]:
            old.unlink()
        return target

    def connect(self):
        db = sqlite3.connect(self.path, timeout=10, factory=_ClosingSQLiteConnection)
        db.row_factory = sqlite3.Row
        return db

    def profile(self):
        with self.connect() as db:
            return dict(db.execute("SELECT * FROM player WHERE id=1").fetchone())

    def export_profile(self):
        """Return a portable profile including rating history, games and custom AI opponents."""
        with self.connect() as db:
            player = dict(db.execute(
                "SELECT name, avatar, elo, games, wins, losses, draws, avatar_media, banner_media, description, country, theme, language "
                "FROM player WHERE id=1"
            ).fetchone())
            elo_history = [dict(row) for row in db.execute(
                "SELECT created_at, elo FROM elo_history ORDER BY id"
            )]
            games = [dict(row) for row in db.execute(
                "SELECT created_at, result, opponent, plies, opening, elo_before, elo_after "
                "FROM games ORDER BY id"
            )]
            opponents = [dict(row) for row in db.execute(
                "SELECT name, avatar, style, depth, randomness, sacrifice, rating "
                "FROM opponents ORDER BY name COLLATE NOCASE"
            )]
            training = dict(db.execute(
                "SELECT completed, correct, mistakes, topic_mistakes FROM trainer_progress WHERE id=1"
            ).fetchone())
        try:
            training["topic_mistakes"] = json.loads(training.get("topic_mistakes") or "{}")
        except (TypeError, json.JSONDecodeError):
            training["topic_mistakes"] = {}
        return {
            "format": "local-chess-profile",
            "version": 1,
            "exported_at": datetime.now().isoformat(timespec="seconds"),
            "player": player,
            "elo_history": elo_history,
            "games": games,
            "opponents": opponents,
            "training_progress": training,
        }

    def import_profile(self, payload: dict):
        """Replace local player data from a validated profile backup."""
        if not isinstance(payload, dict) or payload.get("format") != "local-chess-profile":
            raise ValueError("Це не файл профілю шахів.")
        if payload.get("version") != 1:
            raise ValueError("Версія файлу профілю не підтримується.")

        player = payload.get("player")
        if not isinstance(player, dict):
            raise ValueError("У файлі немає даних гравця.")
        name = str(player.get("name", "Гравець")).strip()[:32] or "Гравець"
        avatar = str(player.get("avatar", "♟")).strip()[:8] or "♟"
        avatar_media = self._validated_media(player.get("avatar_media", ""), {"image/png", "image/jpeg", "image/webp", "image/gif", "video/mp4", "video/webm"}, 6_000_000)
        banner_media = self._validated_media(player.get("banner_media", ""), {"image/png", "image/jpeg", "image/webp", "image/gif"}, 6_000_000)
        description = str(player.get("description", ""))[:280]
        country = str(player.get("country", "")).strip().upper()[:2]
        if country == "RU":
            country = ""
        if country and (len(country) != 2 or not country.isascii() or not country.isalpha()):
            raise ValueError("Код країни має бути дволітерним.")
        theme = str(player.get("theme", "classic"))
        if theme not in self.THEMES:
            theme = "classic"
        language = str(player.get("language", "uk"))
        if language not in self.LANGUAGES:
            language = "uk"
        elo = int(player.get("elo", 150))
        games_count = int(player.get("games", 0))
        wins = int(player.get("wins", 0))
        losses = int(player.get("losses", 0))
        draws = int(player.get("draws", 0))
        if not 100 <= elo <= 4000:
            raise ValueError("Рейтинг у файлі має бути від 100 до 4000 Elo.")
        if min(games_count, wins, losses, draws) < 0 or wins + losses + draws != games_count:
            raise ValueError("Статистика профілю має некоректні значення.")

        history_in = payload.get("elo_history", [])
        games_in = payload.get("games", [])
        opponents_in = payload.get("opponents", [])
        if not all(isinstance(x, list) for x in (history_in, games_in, opponents_in)):
            raise ValueError("Структура історії або списку суперників пошкоджена.")
        if len(history_in) > 20000 or len(games_in) > 20000 or len(opponents_in) > 500:
            raise ValueError("Файл профілю містить забагато записів.")

        history = []
        for row in history_in:
            if not isinstance(row, dict):
                raise ValueError("Некоректний запис історії Elo.")
            value = int(row.get("elo", elo))
            if not 100 <= value <= 4000:
                raise ValueError("Історія містить рейтинг поза допустимим діапазоном.")
            stamp = str(row.get("created_at", ""))[:40] or datetime.now().isoformat(timespec="seconds")
            history.append((stamp, value))
        if not history:
            history.append((datetime.now().isoformat(timespec="seconds"), elo))
        elif history[-1][1] != elo:
            history.append((datetime.now().isoformat(timespec="seconds"), elo))

        games = []
        for row in games_in:
            if not isinstance(row, dict) or row.get("result") not in ("win", "loss", "draw"):
                raise ValueError("У файлі знайдено некоректну партію.")
            plies = int(row.get("plies", 0))
            before = int(row.get("elo_before", elo))
            after = int(row.get("elo_after", elo))
            if plies < 0 or not (100 <= before <= 4000 and 100 <= after <= 4000):
                raise ValueError("Партія містить некоректні значення.")
            games.append((
                str(row.get("created_at", ""))[:40] or datetime.now().isoformat(timespec="seconds"),
                row["result"], str(row.get("opponent", "Суперник"))[:64], plies,
                str(row.get("opening", "Інший дебют"))[:120], before, after,
            ))
        if len(games) != games_count:
            raise ValueError("Кількість партій не збігається зі статистикою профілю.")
        result_totals = {
            "win": sum(1 for row in games if row[1] == "win"),
            "loss": sum(1 for row in games if row[1] == "loss"),
            "draw": sum(1 for row in games if row[1] == "draw"),
        }
        if (result_totals["win"], result_totals["loss"], result_totals["draw"]) != (wins, losses, draws):
            raise ValueError("Результати партій не збігаються зі статистикою профілю.")

        training = payload.get("training_progress")
        if training is None:
            training = self.trainer_progress()
        if not isinstance(training, dict):
            raise ValueError("Прогрес тренера має некоректний формат.")
        training_completed = max(0, min(len(LESSONS), int(training.get("completed", 0))))
        training_correct = max(0, int(training.get("correct", 0)))
        training_mistakes = max(0, int(training.get("mistakes", 0)))
        topic_mistakes = training.get("topic_mistakes", {})
        if not isinstance(topic_mistakes, dict) or len(topic_mistakes) > 50:
            raise ValueError("Історія помилок тренера має некоректний формат.")
        topic_mistakes = {str(k)[:40]: max(0, int(v)) for k, v in topic_mistakes.items()}

        opponents = []
        for row in opponents_in:
            if not isinstance(row, dict):
                raise ValueError("Некоректний опис власного суперника.")
            opponent_name = str(row.get("name", "")).strip()[:32]
            if not opponent_name or opponent_name.upper() == "ZERO":
                continue
            opponents.append((
                opponent_name, str(row.get("avatar", "♟"))[:8] or "♟",
                row.get("style", "balanced") if row.get("style") in ("aggressive", "defensive", "balanced") else "balanced",
                max(1, min(6, int(row.get("depth", 2)))),
                max(0, min(100, int(row.get("randomness", 0)))),
                int(bool(row.get("sacrifice", False))),
                max(100, min(3000, int(row.get("rating", 1200)))),
            ))

        self.backup("before-import")
        with self.connect() as db:
            db.execute("DELETE FROM games")
            db.execute("DELETE FROM openings")
            db.execute("DELETE FROM elo_history")
            db.execute("DELETE FROM opponents")
            db.execute("UPDATE player SET name=?, avatar=?, elo=?, games=?, wins=?, losses=?, draws=?, "
                       "avatar_media=?, banner_media=?, description=?, country=?, theme=?, language=? WHERE id=1",
                       (name, avatar, elo, games_count, wins, losses, draws, avatar_media, banner_media,
                        description, country, theme, language))
            db.executemany("INSERT INTO elo_history(created_at, elo) VALUES(?,?)", history)
            db.executemany(
                "INSERT INTO games(created_at,result,opponent,plies,opening,elo_before,elo_after) VALUES(?,?,?,?,?,?,?)",
                games,
            )
            db.executemany(
                "INSERT INTO opponents(name,avatar,style,depth,randomness,sacrifice,rating) VALUES(?,?,?,?,?,?,?)",
                opponents,
            )
            db.execute("UPDATE trainer_progress SET completed=?, correct=?, mistakes=?, topic_mistakes=? WHERE id=1",
                       (training_completed, training_correct, training_mistakes,
                        json.dumps(topic_mistakes, ensure_ascii=False)))
            for _, _, _, _, opening, _, _ in games:
                db.execute("INSERT INTO openings(opening,count) VALUES(?,1) "
                           "ON CONFLICT(opening) DO UPDATE SET count=count+1", (opening,))
        return self.profile()

    def trainer_progress(self):
        with self.connect() as db:
            row = db.execute(
                "SELECT completed, correct, mistakes, topic_mistakes FROM trainer_progress WHERE id=1"
            ).fetchone()
        data = dict(row)
        try:
            data["topic_mistakes"] = json.loads(data.get("topic_mistakes") or "{}")
        except (TypeError, json.JSONDecodeError):
            data["topic_mistakes"] = {}
        return data

    def record_trainer_attempt(self, lesson_id: str, correct: bool, lesson_index: int, total_lessons: int):
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT completed, correct, mistakes, topic_mistakes FROM trainer_progress WHERE id=1"
            ).fetchone()
            completed = int(row["completed"])
            total_correct = int(row["correct"])
            mistakes = int(row["mistakes"])
            try:
                topic_mistakes = json.loads(row["topic_mistakes"] or "{}")
            except (TypeError, json.JSONDecodeError):
                topic_mistakes = {}
            if correct:
                total_correct += 1
                if lesson_index == completed:
                    completed = min(total_lessons, completed + 1)
            else:
                mistakes += 1
                topic_mistakes[lesson_id] = int(topic_mistakes.get(lesson_id, 0)) + 1
            db.execute(
                "UPDATE trainer_progress SET completed=?, correct=?, mistakes=?, topic_mistakes=? WHERE id=1",
                (completed, total_correct, mistakes, json.dumps(topic_mistakes, ensure_ascii=False)),
            )
        return self.trainer_progress()

    THEMES = {"classic", "dark", "sweet", "gothic", "newyear-morning", "newyear-evening"}
    LANGUAGES = {"uk", "en"}
    AVATAR_MEDIA_TYPES = {"image/png", "image/jpeg", "image/webp", "image/gif", "video/mp4", "video/webm"}
    BANNER_MEDIA_TYPES = {"image/png", "image/jpeg", "image/webp", "image/gif"}

    @staticmethod
    def _validated_media(value, allowed_types, max_chars):
        value = str(value or "")
        if not value:
            return ""
        if len(value) > max_chars:
            raise ValueError("Медіафайл завеликий.")
        match = re.fullmatch(r"data:([a-zA-Z0-9.+-]+/[a-zA-Z0-9.+-]+);base64,([A-Za-z0-9+/=]+)", value)
        if not match or match.group(1).lower() not in allowed_types:
            raise ValueError("Формат медіафайлу не підтримується.")
        return value

    def update_profile(self, data: dict | str, avatar: str | None = None):
        # Keep the two-argument form for callers from earlier project versions.
        if not isinstance(data, dict):
            data = {"name": data, "avatar": avatar or "♟"}
        name = (str(data.get("name", "Гравець")).strip() or "Гравець")[:32]
        avatar = (str(data.get("avatar", "♟")).strip() or "♟")[:8]
        avatar_media = self._validated_media(data.get("avatar_media", ""), self.AVATAR_MEDIA_TYPES, 6_000_000)
        banner_media = self._validated_media(data.get("banner_media", ""), self.BANNER_MEDIA_TYPES, 6_000_000)
        description = str(data.get("description", ""))[:280]
        country = str(data.get("country", "")).strip().upper()[:2]
        if country == "RU":
            country = ""
        if country and (len(country) != 2 or not country.isascii() or not country.isalpha()):
            raise ValueError("Код країни має бути дволітерним.")
        with self.connect() as db:
            db.execute("UPDATE player SET name=?, avatar=?, avatar_media=?, banner_media=?, description=?, country=? WHERE id=1",
                       (name, avatar, avatar_media, banner_media, description, country))
        return self.profile()

    def update_theme(self, theme: str):
        if theme not in self.THEMES:
            raise ValueError("Невідома тема оформлення.")
        with self.connect() as db:
            db.execute("UPDATE player SET theme=? WHERE id=1", (theme,))
        return self.profile()

    def update_language(self, language: str):
        if language not in self.LANGUAGES:
            raise ValueError("Ця мова інтерфейсу поки не підтримується.")
        with self.connect() as db:
            db.execute("UPDATE player SET language=? WHERE id=1", (language,))
        return self.profile()

    def import_chesscom_profile(self, player_data: dict, rating: int, avatar_media: str = ""):
        """Apply public Chess.com identity and selected rating without changing local results."""
        username = str(player_data.get("username", "")).strip()[:32]
        if not username:
            raise ValueError("У профілі Chess.com немає імені користувача.")
        rating = int(rating)
        if not 100 <= rating <= 4000:
            raise ValueError("Рейтинг Chess.com поза допустимим діапазоном.")
        avatar_media = self._validated_media(
            avatar_media, self.AVATAR_MEDIA_TYPES, 6_000_000
        ) if avatar_media else ""
        country = str(player_data.get("country", "")).strip().upper()[:2]
        if country == "RU" or (country and (len(country) != 2 or not country.isascii() or not country.isalpha())):
            country = ""
        with self.connect() as db:
            current = db.execute("SELECT elo, avatar_media FROM player WHERE id=1").fetchone()
            media_to_save = avatar_media or current["avatar_media"] or ""
            db.execute(
                "UPDATE player SET name=?, elo=?, avatar_media=?, country=? WHERE id=1",
                (username, rating, media_to_save, country),
            )
            if int(current["elo"]) != rating:
                db.execute(
                    "INSERT INTO elo_history(created_at, elo) VALUES(?, ?)",
                    (datetime.now().isoformat(timespec="seconds"), rating),
                )
        return self.profile()

    def save_opponent(self, data: dict):
        with self.connect() as db:
            db.execute("""INSERT INTO opponents(name, avatar, style, depth, randomness, sacrifice, rating)
                VALUES(?,?,?,?,?,?,?) ON CONFLICT(name) DO UPDATE SET
                avatar=excluded.avatar, style=excluded.style, depth=excluded.depth,
                randomness=excluded.randomness, sacrifice=excluded.sacrifice, rating=excluded.rating""",
                (data["name"], data.get("avatar", "♟"), data.get("style", "balanced"),
                 int(data.get("depth", 2)), int(data.get("randomness", 0)),
                 int(bool(data.get("sacrifice", False))), int(data.get("rating", 1200))))

    def opponents(self):
        with self.connect() as db:
            return [dict(row) for row in db.execute("SELECT * FROM opponents ORDER BY name COLLATE NOCASE")]

    def record_game(self, result: str, opponent: str, opponent_rating: int,
                    sans: list[str], plies: int):
        """Record a rated human-vs-computer game. result is white/black/draw from human side."""
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            profile = db.execute("SELECT * FROM player WHERE id=1").fetchone()
            before = int(profile["elo"])
            score = 1.0 if result == "win" else (0.0 if result == "loss" else 0.5)
            expected = 1.0 / (1.0 + 10 ** ((int(opponent_rating) - before) / 400.0))
            after = max(100, round(before + 32 * (score - expected)))
            games = profile["games"] + 1
            wins = profile["wins"] + (result == "win")
            losses = profile["losses"] + (result == "loss")
            draws = profile["draws"] + (result == "draw")
            opening = identify_opening(sans) + (" · " + " ".join(sans[:4]) if sans else "")
            db.execute("UPDATE player SET elo=?, games=?, wins=?, losses=?, draws=? WHERE id=1",
                       (after, games, wins, losses, draws))
            now = datetime.now().isoformat(timespec="seconds")
            db.execute("INSERT INTO elo_history(created_at, elo) VALUES(?,?)", (now, after))
            db.execute("INSERT INTO games(created_at,result,opponent,plies,opening,elo_before,elo_after) VALUES(?,?,?,?,?,?,?)",
                       (now, result, opponent, int(plies), opening, before, after))
            db.execute("INSERT INTO openings(opening,count) VALUES(?,1) ON CONFLICT(opening) DO UPDATE SET count=count+1", (opening,))
            return before, after

    def statistics(self):
        with self.connect() as db:
            p = dict(db.execute("SELECT * FROM player WHERE id=1").fetchone())
            avg = db.execute("SELECT AVG(plies) FROM games").fetchone()[0]
            history = [tuple(row) for row in db.execute("SELECT created_at, elo FROM elo_history ORDER BY id")]
            openings = [tuple(row) for row in db.execute("SELECT opening,count FROM openings ORDER BY count DESC LIMIT 5")]
            p["win_rate"] = round(100 * p["wins"] / p["games"], 1) if p["games"] else 0.0
            p["avg_plies"] = round(avg or 0, 1)
            p["elo_history"] = history
            p["openings"] = openings
            return p
