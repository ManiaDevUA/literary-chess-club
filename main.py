from __future__ import annotations

"""Offline chess application launcher and local HTTP API."""

import json
import os
import random
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

from chesscom_import import fetch_profile as fetch_chesscom_profile, download_avatar_data

from chess_engine import Board, Move, START_FEN
from ai_engine import choose_move
from storage import Storage
from trainer import LESSONS, lesson_public, check_answer, course_index

ROOT = Path(__file__).resolve().parent
WEB_ROOT = ROOT / "web"

CONTENT_TYPES = {
    # Explicit types: some Windows registries map .js to text/plain.
    ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8", ".json": "application/json; charset=utf-8",
    ".png": "image/png", ".svg": "image/svg+xml; charset=utf-8",
}

LEVELS = {
    "Початківець": {"name": "Початківець", "avatar": "♟", "depth": 1, "randomness": 130, "style": "balanced", "sacrifice": False, "rating": 650},
    "Легкий": {"name": "Легкий", "avatar": "♟", "depth": 1, "randomness": 55, "style": "balanced", "sacrifice": False, "rating": 850},
    "Середній": {"name": "Середній", "avatar": "♝", "depth": 2, "randomness": 25, "style": "balanced", "sacrifice": False, "rating": 1150},
    "Сильний": {"name": "Сильний", "avatar": "♞", "depth": 3, "randomness": 8, "style": "balanced", "sacrifice": False, "rating": 1450},
    "Майстер": {"name": "Майстер", "avatar": "♛", "depth": 4, "randomness": 0, "style": "balanced", "sacrifice": False, "rating": 1800},
}
MODES = ("Гравець проти комп’ютера", "Двоє гравців", "Комп’ютер проти комп’ютера")
CAT_LINES = [
    "Мяу. Центр тепер мій.",
    "Я це обміркував між двома дрімотами.",
    "Не відволікай мене від шахів і тунця.",
    "Хід точний. Погладити можна після партії.",
]


class GameSession:
    def __init__(self):
        self.lock = threading.RLock()
        self.storage = Storage()
        self.board = Board()
        self.initial_fen = START_FEN
        self.mode = MODES[0]
        self.opponent_name = "Середній"
        self.last_move: str | None = None
        self.telemetry = {"depth": 0, "score": 0, "engine": "—", "fallback": False, "nodes": 0}
        self.ai_thinking = False
        self.finished = False
        self.result_recorded = False
        self.cat_unlocked = False
        self.neon = False
        self.message = "Партію розпочато. Хід білих."
        self.rated = True
        self.forced_result: str | None = None
        self.generation = 0
        self.started_at = time.time()
        self.chesscom_preview = None
        self.chesscom_preview_at = 0.0

    def _opponent_config(self) -> dict:
        if self.opponent_name == "Кіт-майстер" and self.cat_unlocked:
            return {"name": "Кіт-майстер", "avatar": "🐈", "depth": 5, "randomness": 0,
                    "style": "balanced", "sacrifice": False, "rating": 2100}
        if self.opponent_name.upper() == "ZERO":
            return {"name": "ZERO", "avatar": "♜", "depth": 5, "randomness": 0,
                    "style": "balanced", "sacrifice": False, "rating": 2600}
        if self.opponent_name in LEVELS:
            return LEVELS[self.opponent_name].copy()
        for opponent in self.storage.opponents():
            if opponent["name"] == self.opponent_name:
                opponent["sacrifice"] = bool(opponent.get("sacrifice", 0))
                return opponent
        return LEVELS["Середній"].copy()

    def opponent_list(self) -> list[dict]:
        items = [dict(x) for x in LEVELS.values()]
        items.extend(self.storage.opponents())
        if self.cat_unlocked:
            items.append({"name": "Кіт-майстер", "avatar": "🐈", "rating": 2100, "depth": 5})
        if self.opponent_name.upper() == "ZERO":
            items.append({"name": "ZERO", "avatar": "♜", "rating": 2600, "depth": 5, "hidden": True})
        return items

    def reset(self, mode: str | None = None, opponent: str | None = None):
        with self.lock:
            if mode in MODES:
                self.mode = mode
            if opponent:
                self.opponent_name = opponent
            self.board = Board()
            self.initial_fen = START_FEN
            self.last_move = None
            self.finished = False
            self.result_recorded = False
            self.ai_thinking = False
            self.rated = True
            self.forced_result = None
            self.generation += 1
            self.telemetry = {"depth": 0, "score": 0, "engine": "—", "fallback": False, "nodes": 0}
            self.started_at = time.time()
            self.message = "Партію розпочато. Хід білих."
            return self.state()

    def _record_if_finished(self):
        outcome = self.board.outcome()
        if not outcome or self.result_recorded:
            return
        self.finished = True
        self.ai_thinking = False
        if self.mode != MODES[2] and self.rated:
            result = "win" if outcome == "1-0" else "loss" if outcome == "0-1" else "draw"
            cfg = self._opponent_config() if self.mode == MODES[0] else {"name": "Локальний суперник", "rating": 1200}
            self.storage.record_game(result, cfg["name"], int(cfg.get("rating", 1200)),
                                     [san for _, san in self.board.move_stack], len(self.board.move_stack))
        self.result_recorded = True
        self.message = ("Білі перемогли" if outcome == "1-0" else
                        "Чорні перемогли" if outcome == "0-1" else "Нічия") + ". " + (self.board.termination() or "Партію завершено") + "."

    def make_move(self, uci: str):
        with self.lock:
            if self.finished or self.ai_thinking:
                raise ValueError("Зараз хід недоступний.")
            if self.mode == MODES[2]:
                raise ValueError("У режимі комп’ютер проти комп’ютера людина не ходить.")
            if self.mode == MODES[0] and not self.board.turn:
                raise ValueError("Зараз хід комп’ютера.")
            try:
                self.board.push_uci(uci)
            except ValueError as exc:
                raise ValueError("Цей хід нелегальний.") from exc
            self.last_move = uci
            self.message = "Хід білих" if self.board.turn else "Хід чорних"
            self._record_if_finished()
            return self.state()

    def ai_move(self):
        with self.lock:
            if self.finished:
                return self.state()
            should_move = self.mode == MODES[2] or (self.mode == MODES[0] and not self.board.turn)
            if not should_move:
                return self.state()
            if self.ai_thinking:
                return self.state()
            self.ai_thinking = True
            snapshot = self.board.copy()
            config = self._opponent_config()
            generation = self.generation
            self.message = f"{config.get('name', 'Комп’ютер')} обмірковує хід…"
        try:
            move, telemetry = choose_move(snapshot, config)
        except Exception as exc:
            with self.lock:
                if generation == self.generation:
                    self.ai_thinking = False
                    self.message = f"Помилка під час пошуку ходу: {exc}"
            return self.state()
        with self.lock:
            if generation != self.generation:
                return self.state()
            self.ai_thinking = False
            if snapshot.fen() != self.board.fen() or self.finished:
                return self.state()
            self.telemetry = telemetry
            if move is not None:
                self.board.push(move)
                self.last_move = move.uci()
                if config.get("name") == "Кіт-майстер":
                    self.message = f"Кіт-майстер: «{random.choice(CAT_LINES)}»"
                elif config.get("name", "").upper() == "ZERO":
                    self.message = "ZERO · Stockfish, глибина 20" if telemetry.get("engine") == "Stockfish" else "ZERO · локальний резервний пошук"
                else:
                    self.message = "Хід білих" if self.board.turn else "Хід чорних"
                self._record_if_finished()
            else:
                self._record_if_finished()
            return self.state()

    def trainer_state(self, level: int | None = None):
        progress = self.storage.trainer_progress()
        current = min(int(progress.get("completed", 0)), len(LESSONS) - 1)
        selected = current if level is None else int(level)
        if selected < 0 or selected >= len(LESSONS):
            raise ValueError("Такого уроку немає.")
        if selected > int(progress.get("completed", 0)):
            raise ValueError("Спочатку пройди попередній урок.")
        return {
            "progress": progress,
            "lessons": course_index(),
            "lesson": lesson_public(selected, progress),
            "course_complete": int(progress.get("completed", 0)) >= len(LESSONS),
        }

    def trainer_answer(self, level: int, uci: str):
        with self.lock:
            return self._trainer_answer(level, uci)

    def _trainer_answer(self, level: int, uci: str):
        progress = self.storage.trainer_progress()
        if level < 0 or level >= len(LESSONS):
            raise ValueError("Такого уроку немає.")
        if level > int(progress.get("completed", 0)):
            raise ValueError("Спочатку пройди попередній урок.")
        is_correct, message_uk, message_en = check_answer(level, uci)
        updated = self.storage.record_trainer_attempt(
            LESSONS[level]["id"], is_correct, level, len(LESSONS)
        )
        if is_correct:
            next_level = min(int(updated.get("completed", 0)), len(LESSONS) - 1)
        else:
            next_level = level
        return {
            "correct": is_correct,
            "message": message_uk,
            "message_en": message_en,
            "progress": updated,
            "lessons": course_index(),
            "lesson": lesson_public(next_level, updated),
            "course_complete": int(updated.get("completed", 0)) >= len(LESSONS),
        }

    def save_opponent(self, data: dict):
        with self.lock:
            name = str(data.get("name", "")).strip()[:32]
            if not name:
                raise ValueError("Вкажіть ім’я суперника.")
            self._unrate_if_started()
            if name.upper() == "ZERO":
                self.opponent_name = "ZERO"
                return {"unlocked": True, "message": "Суперник ZERO активований."}
            if name == "Кіт-майстер" and self.cat_unlocked:
                self.opponent_name = name
                return {"unlocked": True, "message": "Кіт-майстер уже доступний."}
            data = {
                "name": name,
                "avatar": str(data.get("avatar", "♟"))[:8] or "♟",
                "style": data.get("style", "balanced") if data.get("style") in ("aggressive", "defensive", "balanced") else "balanced",
                "depth": max(1, min(6, int(data.get("depth", 2)))),
                "randomness": max(0, min(100, int(data.get("randomness", 0)))),
                "sacrifice": bool(data.get("sacrifice", False)),
                "rating": max(100, min(3000, int(data.get("rating", 1200)))),
            }
            self.storage.save_opponent(data)
            self.opponent_name = name
            return {"unlocked": False, "message": "Суперника збережено."}

    def load_game(self, data: dict):
        with self.lock:
            if data.get("format") != "local-chess-save":
                raise ValueError("Невідомий формат файлу партії.")
            initial = data.get("initial_fen", START_FEN)
            moves = data.get("moves", [])
            if not isinstance(initial, str) or not isinstance(moves, list) or len(moves) > 2000:
                raise ValueError("Файл партії пошкоджений.")
            board = Board(initial)
            for uci in moves:
                board.push_uci(str(uci))
            expected = data.get("current_fen")
            if expected and board.fen() != expected:
                raise ValueError("Контрольний FEN не збігається з історією ходів.")
            self.board = board
            self.initial_fen = initial
            self.mode = data.get("mode") if data.get("mode") in MODES else MODES[0]
            self.opponent_name = str(data.get("opponent", self.opponent_name))[:32]
            forced = data.get("result")
            self.forced_result = forced if forced in ("1-0", "0-1", "1/2-1/2") else None
            self.rated = bool(data.get("rated", True)) and initial == START_FEN
            self.generation += 1
            self.last_move = board.move_stack[-1][0].uci() if board.move_stack else None
            self.finished = bool(self.forced_result or board.outcome())
            self.result_recorded = self.finished
            self.ai_thinking = False
            self.message = "Партію завантажено."
            return self.state()

    def state(self):
        board = self.board
        outcome = self.forced_result or board.outcome()
        term = board.termination()
        if self.finished:
            status = self.message if self.message else (term or "Партію завершено")
        elif self.ai_thinking:
            status = self.message
        elif board.is_check():
            status = "Шах! · хід білих" if board.turn else "Шах! · хід чорних"
        else:
            status = "Хід білих" if board.turn else "Хід чорних"
        profile = self.storage.profile()
        # Large base64 media is fetched separately from /api/profile to keep every
        # move/state response small while preserving the profile in local storage.
        profile_state = {key: value for key, value in profile.items()
                         if key not in ("avatar_media", "banner_media")}
        cfg = self._opponent_config()
        return {
            "fen": board.fen(),
            "pieces": board.board,
            "turn": "white" if board.turn else "black",
            "check": board.is_check(),
            "terminal": term,
            "outcome": outcome,
            "status": status,
            "message": self.message,
            "legal_moves": [] if outcome else [m.uci() for m in board.legal_moves()],
            "rated": self.rated and self.mode != MODES[2],
            "history": [{"ply": i + 1, "san": san, "uci": move.uci(), "side": "white" if i % 2 == 0 else "black"}
                        for i, (move, san) in enumerate(board.move_stack)],
            "last_move": self.last_move,
            "mode": self.mode,
            "opponent": self.opponent_name,
            "opponent_config": cfg,
            "opponents": self.opponent_list(),
            "profile": profile_state,
            "telemetry": self.telemetry,
            "thinking": self.ai_thinking,
            "finished": self.finished or bool(outcome),
            "neon": self.neon,
            "cat_unlocked": self.cat_unlocked,
            "can_move": (not outcome and not self.ai_thinking and self.mode != MODES[2]
                         and not (self.mode == MODES[0] and not board.turn)),
            "result_recorded": self.result_recorded,
            "initial_fen": self.initial_fen,
        }

    def save_payload(self):
        with self.lock:
            return {"format": "local-chess-save", "version": 1, "initial_fen": self.initial_fen,
                    "moves": [move.uci() for move, _ in self.board.move_stack],
                    "current_fen": self.board.fen(), "mode": self.mode,
                    "opponent": self.opponent_name, "rated": self.rated,
                    "result": self.forced_result, "saved_at": time.strftime("%Y-%m-%d %H:%M:%S")}

    def export_pgn(self):
        with self.lock:
            player = self.storage.profile()["name"]
            opponent = self._opponent_config()["name"]
            names = {MODES[0]: (player, opponent), MODES[1]: ("Білі", "Чорні"),
                     MODES[2]: (opponent, opponent)}[self.mode]
            return self.board.pgn(*names, self.forced_result or self.board.outcome(),
                                  self.initial_fen, time.strftime("%Y.%m.%d"))

    def set_mode(self, mode):
        with self.lock:
            if mode not in MODES:
                raise ValueError("Невідомий режим гри.")
            if mode != self.mode:
                self._unrate_if_started()
                self.mode = mode
            return self.state()

    def set_opponent(self, name: str):
        with self.lock:
            if name not in {x["name"] for x in self.opponent_list()}:
                raise ValueError("Такого суперника немає у списку.")
            if name != self.opponent_name:
                self._unrate_if_started()
                self.opponent_name = name
            return self.state()

    def _unrate_if_started(self):
        # Switching sides or opponents mid-game must not earn rating points.
        if self.board.move_stack and not self.finished:
            self.rated = False

    def timeout(self):
        with self.lock:
            if self.finished or self.board.outcome() or self.mode == MODES[0] or self.mode == MODES[2]:
                return self.state()
            winner_white = not self.board.turn
            # A side with a bare king cannot win on time.
            pieces = [p for p in self.board.board if p != "." and p.isupper() == winner_white]
            if len(pieces) == 1:
                self.forced_result = "1/2-1/2"
                self.message = "Час вичерпано. Нічия: у суперника лише король."
            else:
                self.forced_result = "1-0" if winner_white else "0-1"
                self.message = "Час вичерпано. Перемогу зараховано супернику."
            self.finished = True
            if self.rated and not self.result_recorded:
                result = {"1-0": "win", "0-1": "loss", "1/2-1/2": "draw"}[self.forced_result]
                self.storage.record_game(result, "Локальний суперник", 1200,
                                         [san for _, san in self.board.move_stack], len(self.board.move_stack))
            self.result_recorded = True
            return self.state()

    def unlock_cat(self):
        with self.lock:
            self.cat_unlocked = True
            self.neon = True
            self.message = "Мяу. Неонова дошка відкрита."
            return self.state()

    def set_fen(self, fen: str):
        with self.lock:
            board = Board(fen)
            self.board = board
            self.initial_fen = board.fen()
            self.last_move = None
            self.finished = False
            self.result_recorded = False
            self.forced_result = None
            self.rated = False
            self.ai_thinking = False
            self.generation += 1
            self.message = "Позицію FEN завантажено."
            return self.state()

    def chesscom_preview_profile(self, value: str):
        preview = fetch_chesscom_profile(value)
        with self.lock:
            self.chesscom_preview = preview
            self.chesscom_preview_at = time.time()
        return preview

    def import_chesscom_profile(self, username: str, rating_type: str):
        with self.lock:
            preview = self.chesscom_preview
            fresh = bool(preview and time.time() - self.chesscom_preview_at <= 600
                         and preview.get("username", "").lower() == username.lower())
        if not fresh:
            preview = fetch_chesscom_profile(username)
            with self.lock:
                self.chesscom_preview = preview
                self.chesscom_preview_at = time.time()
        ratings = preview.get("ratings", {})
        if rating_type not in ratings:
            raise ValueError("Для цього режиму Chess.com не опублікував рейтинг.")
        avatar_media = download_avatar_data(preview.get("avatar_url", ""))
        profile = self.storage.import_chesscom_profile(preview, ratings[rating_type], avatar_media)
        return {"profile": profile, "rating_type": rating_type, "rating": ratings[rating_type]}

    def profile_update(self, data: dict):
        return self.storage.update_profile(data)


SESSION = GameSession()


class Handler(BaseHTTPRequestHandler):
    server_version = "LocalChess/2.0"

    def log_message(self, fmt, *args):
        # Keep the launcher console quiet; errors are returned to the local client.
        return

    def _send(self, status: int, body: bytes, content_type: str):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy",
                         "default-src 'self'; style-src 'self' 'unsafe-inline'; "
                         "img-src 'self' data: https://images.chesscomfiles.com; media-src data:; "
                         "object-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status: int, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self._send(status, body, "application/json; charset=utf-8")

    def _local_request(self) -> bool:
        """Reject DNS-rebinding and cross-site requests to the local server."""
        port = self.server.server_address[1]
        allowed = {f"127.0.0.1:{port}", f"localhost:{port}"}
        if self.headers.get("Host", "") not in allowed:
            return False
        origin = self.headers.get("Origin")
        return origin is None or origin in {f"http://{host}" for host in allowed}

    def _read_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        if not 0 <= length <= 20_000_000:
            raise ValueError("Запит завеликий. Перевірте розмір зображення або відео.")
        raw = self.rfile.read(length) if length else b"{}"
        data = json.loads(raw.decode("utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Некоректний запит.")
        return data

    def do_GET(self):
        if not self._local_request():
            return self._json(403, {"error": "Доступ заборонено."})
        try:
            return self._get()
        except (ValueError, KeyError, TypeError) as exc:
            return self._json(400, {"error": str(exc)})
        except Exception as exc:
            return self._json(500, {"error": f"Внутрішня помилка: {exc}"})

    def _get(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/state":
            return self._json(200, SESSION.state())
        if parsed.path == "/api/stats":
            return self._json(200, SESSION.storage.statistics())
        if parsed.path == "/api/profile":
            return self._json(200, SESSION.storage.profile())
        if parsed.path == "/api/profile-export":
            return self._json(200, SESSION.storage.export_profile())
        if parsed.path == "/api/export-pgn":
            data = SESSION.export_pgn().encode("utf-8")
            return self._send(200, data, "application/x-chess-pgn; charset=utf-8")
        if parsed.path == "/api/save-payload":
            return self._json(200, SESSION.save_payload())
        if parsed.path == "/api/trainer":
            query = parse_qs(parsed.query)
            raw_level = query.get("level", [None])[0]
            level = int(raw_level) if raw_level is not None else None
            return self._json(200, SESSION.trainer_state(level))
        if parsed.path.startswith("/api/"):
            return self._json(404, {"error": "Невідомий API-маршрут."})
        relative = "index.html" if parsed.path in ("", "/") else parsed.path.lstrip("/")
        target = (WEB_ROOT / relative).resolve()
        if WEB_ROOT.resolve() not in target.parents:
            return self._json(403, {"error": "Доступ заборонено."})
        if not target.is_file():
            return self._json(404, {"error": "Файл не знайдено."})
        content_type = CONTENT_TYPES.get(target.suffix.lower(), "application/octet-stream")
        return self._send(200, target.read_bytes(), content_type)

    def do_POST(self):
        if not self._local_request():
            return self._json(403, {"error": "Доступ заборонено."})
        # A JSON content type forces a CORS preflight for any foreign page.
        if self.headers.get_content_type() != "application/json":
            return self._json(415, {"error": "Очікується JSON."})
        try:
            data = self._read_json()
            path = urlparse(self.path).path
            if path == "/api/new":
                result = SESSION.reset(data.get("mode"), data.get("opponent"))
            elif path == "/api/move":
                result = SESSION.make_move(str(data.get("uci", "")))
            elif path == "/api/ai-move":
                result = SESSION.ai_move()
            elif path == "/api/mode":
                result = SESSION.set_mode(data.get("mode"))
            elif path == "/api/opponent":
                result = SESSION.set_opponent(str(data.get("name", "Середній")))
            elif path == "/api/opponent/save":
                result = SESSION.save_opponent(data)
                result["state"] = SESSION.state()
            elif path == "/api/profile":
                result = SESSION.profile_update(data)
            elif path == "/api/settings":
                result = SESSION.storage.update_theme(str(data.get("theme", "classic")))
            elif path == "/api/language":
                result = SESSION.storage.update_language(str(data.get("language", "uk")))
            elif path == "/api/chesscom-preview":
                result = SESSION.chesscom_preview_profile(str(data.get("profile", "")))
            elif path == "/api/chesscom-import":
                result = SESSION.import_chesscom_profile(
                    str(data.get("username", "")), str(data.get("rating_type", "rapid"))
                )
            elif path == "/api/profile-import":
                result = SESSION.storage.import_profile(data)
                result = SESSION.state()
            elif path == "/api/load":
                result = SESSION.load_game(data)
            elif path == "/api/fen":
                result = SESSION.set_fen(str(data.get("fen", "")))
            elif path == "/api/unlock-cat":
                result = SESSION.unlock_cat()
            elif path == "/api/best-move":
                with SESSION.lock:
                    snapshot = SESSION.board.copy()
                    cfg = SESSION._opponent_config().copy()
                    if cfg.get("name", "").upper() != "ZERO":
                        cfg["depth"] = max(2, min(4, int(cfg.get("depth", 2))))
                move, telemetry = choose_move(snapshot, cfg)
                SESSION.telemetry = telemetry
                result = {"move": move.uci() if move else None, "telemetry": telemetry, "state": SESSION.state()}
            elif path == "/api/trainer/answer":
                result = SESSION.trainer_answer(int(data.get("level", -1)), str(data.get("uci", "")))
            elif path == "/api/timeout":
                result = SESSION.timeout()
            else:
                return self._json(404, {"error": "Невідомий API-маршрут."})
            return self._json(200, result)
        except (ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
            return self._json(400, {"error": str(exc)})
        except Exception as exc:
            return self._json(500, {"error": f"Внутрішня помилка: {exc}"})


def main():
    server = ThreadingHTTPServer(("127.0.0.1", int(os.environ.get("CHESS_PORT") or 0)), Handler)
    server.daemon_threads = True
    host, port = server.server_address
    url = f"http://{host}:{port}/"
    print("Локальні шахи запущено.")
    print(f"Відкрийте у браузері: {url}")
    print("Для завершення роботи закрийте це вікно або натисніть Ctrl+C.")
    if not os.environ.get("CHESS_NO_BROWSER"):
        threading.Timer(0.45, lambda: webbrowser.open(url, new=2)).start()
    try:
        server.serve_forever(poll_interval=0.4)
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
