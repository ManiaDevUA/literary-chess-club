import sys
import tempfile
import unittest
import sqlite3
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chess_engine import Board
from ai_engine import choose_move
from storage import Storage, identify_opening


class AIAndStorageTests(unittest.TestCase):
    def test_ai_returns_a_legal_move(self):
        board = Board()
        move, telemetry = choose_move(board, {"name": "Тест", "depth": 1, "randomness": 0,
                                               "style": "balanced", "sacrifice": False})
        self.assertIn(move, board.legal_moves())
        self.assertEqual(telemetry["depth"], 1)

    def test_profile_and_elo_are_persisted(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = Storage(Path(folder) / "test.sqlite3")
            self.assertEqual(storage.profile()["elo"], 150)
            before, after = storage.record_game("win", "Тестовий суперник", 1200,
                                                ["e4", "e5", "Nf3", "Nc6"], 4)
            self.assertEqual(before, 150)
            self.assertGreater(after, 150)
            stats = storage.statistics()
            self.assertEqual(stats["games"], 1)
            self.assertEqual(stats["wins"], 1)
            self.assertEqual(stats["elo"], after)
            self.assertEqual(stats["openings"][0][0], "Відкрита гра · e4 e5 Nf3 Nc6")

    def test_opening_classifier(self):
        self.assertEqual(identify_opening(["e4", "c5"]), "Сицилійський захист")
        self.assertEqual(identify_opening(["d4", "d5", "c4"]), "Ферзевий гамбіт")
        self.assertEqual(identify_opening(["e4", "e5", "Nf3", "Nc6", "Bb5"]), "Іспанська партія")

    def test_language_setting_persists_and_exports(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = Storage(Path(folder) / "language.sqlite3")
            storage.update_language("en")
            self.assertEqual(storage.profile()["language"], "en")
            backup = storage.export_profile()
            other = Storage(Path(folder) / "language-copy.sqlite3")
            other.import_profile(backup)
            self.assertEqual(other.profile()["language"], "en")

    def test_chesscom_import_updates_identity_and_rating_but_preserves_bio(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = Storage(Path(folder) / "chesscom.sqlite3")
            storage.update_profile({"name":"Local player", "description":"My chess notes", "country":"UA"})
            profile = storage.import_chesscom_profile(
                {"username":"chess_member", "country":"US"},
                1842,
                "data:image/png;base64,AAAA",
            )
            self.assertEqual(profile["name"], "chess_member")
            self.assertEqual(profile["elo"], 1842)
            self.assertEqual(profile["country"], "US")
            self.assertEqual(profile["description"], "My chess notes")
            self.assertEqual(profile["avatar_media"], "data:image/png;base64,AAAA")
            self.assertEqual(storage.statistics()["elo_history"][-1][1], 1842)

    def test_chesscom_import_never_sets_russian_country(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = Storage(Path(folder) / "chesscom-ru.sqlite3")
            profile = storage.import_chesscom_profile({"username":"publicuser", "country":"RU"}, 1510, "")
            self.assertEqual(profile["country"], "")

    def test_custom_opponent_persists(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = Storage(Path(folder) / "test.sqlite3")
            storage.save_opponent({"name": "Атакувальний", "avatar": "♟", "style": "aggressive",
                                   "depth": 3, "randomness": 5, "sacrifice": True, "rating": 1500})
            saved = storage.opponents()[0]
            self.assertEqual(saved["name"], "Атакувальний")
            self.assertEqual(saved["style"], "aggressive")
            self.assertEqual(saved["sacrifice"], 1)

    def test_profile_export_import_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            first = Storage(Path(folder) / "first.sqlite3")
            first.update_profile("Олег", "♞")
            first.record_game("win", "Легкий", 800, ["e4", "e5", "Nf3", "Nc6"], 4)
            first.save_opponent({"name": "Мій суперник", "avatar": "♜", "style": "aggressive",
                                 "depth": 3, "randomness": 5, "sacrifice": True, "rating": 900})
            backup = first.export_profile()
            second = Storage(Path(folder) / "second.sqlite3")
            restored = second.import_profile(backup)
            self.assertEqual(restored["name"], "Олег")
            self.assertEqual(restored["avatar"], "♞")
            self.assertEqual(restored["elo"], first.profile()["elo"])
            self.assertEqual(second.statistics()["games"], 1)
            self.assertEqual(second.opponents()[0]["name"], "Мій суперник")

    def test_invalid_profile_backup_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = Storage(Path(folder) / "test.sqlite3")
            with self.assertRaises(ValueError):
                storage.import_profile({"format": "not-a-profile", "version": 1})

    def test_profile_media_country_description_and_theme_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            first = Storage(Path(folder) / "first.sqlite3")
            first.update_profile({
                "name": "Тестовий гравець", "avatar": "♞",
                "avatar_media": "data:image/gif;base64,R0lGODlhAQABAAD/ACwAAAAAAQABAAACADs=",
                "banner_media": "data:image/png;base64,iVBORw0KGgo=",
                "description": "Люблю позиційні партії.", "country": "UA",
            })
            first.update_theme("sweet")
            exported = first.export_profile()
            second = Storage(Path(folder) / "second.sqlite3")
            second.import_profile(exported)
            restored = second.profile()
            self.assertEqual(restored["avatar_media"], exported["player"]["avatar_media"])
            self.assertEqual(restored["banner_media"], exported["player"]["banner_media"])
            self.assertEqual(restored["description"], "Люблю позиційні партії.")
            self.assertEqual(restored["country"], "UA")
            self.assertEqual(restored["theme"], "sweet")

    def test_profile_rejects_unsupported_media_and_theme(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = Storage(Path(folder) / "test.sqlite3")
            with self.assertRaises(ValueError):
                storage.update_profile({"name": "Test", "avatar_media": "data:text/html;base64,SGVsbG8="})
            with self.assertRaises(ValueError):
                storage.update_theme("not-a-theme")

    def test_old_untouched_profile_migrates_to_150(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "legacy.sqlite3"
            storage = Storage(path)
            with storage.connect() as db:
                db.execute("UPDATE player SET elo=1200 WHERE id=1")
                db.execute("UPDATE elo_history SET elo=1200")
                db.execute("PRAGMA user_version=1")
            migrated = Storage(path)
            self.assertEqual(migrated.profile()["elo"], 150)


if __name__ == "__main__":
    unittest.main(verbosity=2)
