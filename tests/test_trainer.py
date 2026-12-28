import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from chess_engine import Board
from storage import Storage
from trainer import LESSONS, check_answer, lesson_public


class TrainerCourseTests(unittest.TestCase):
    def test_every_lesson_solution_is_legal(self):
        self.assertEqual(len(LESSONS), 7)
        for index, lesson in enumerate(LESSONS):
            with self.subTest(lesson=lesson["id"]):
                board = Board(lesson["fen"])
                self.assertIn(lesson["solution"], {move.uci() for move in board.legal_moves()})
                correct, message_uk, message_en = check_answer(index, lesson["solution"])
                self.assertTrue(correct)
                self.assertTrue(message_uk)
                self.assertTrue(message_en)

    def test_course_difficulty_increases_one_step_at_a_time(self):
        self.assertEqual([lesson["difficulty"] for lesson in LESSONS], list(range(1, len(LESSONS) + 1)))

    def test_mate_lessons_are_real_checkmates(self):
        for lesson_id in ("mate-one", "back-rank"):
            with self.subTest(lesson=lesson_id):
                lesson = next(item for item in LESSONS if item["id"] == lesson_id)
                board = Board(lesson["fen"])
                board.push_uci(lesson["solution"])
                self.assertTrue(board.is_check())
                self.assertEqual(board.outcome(), "1-0")
                self.assertEqual(board.legal_moves(), [])

    def test_fork_and_double_check_positions_deliver_check(self):
        for lesson_id in ("knight-fork", "double-check"):
            with self.subTest(lesson=lesson_id):
                lesson = next(item for item in LESSONS if item["id"] == lesson_id)
                board = Board(lesson["fen"])
                board.push_uci(lesson["solution"])
                self.assertTrue(board.is_check())

    def test_promotion_lesson_promotes_to_queen_with_check(self):
        lesson = next(item for item in LESSONS if item["id"] == "promotion")
        board = Board(lesson["fen"])
        board.push_uci(lesson["solution"])
        self.assertEqual(board.board[58], "Q")
        self.assertTrue(board.is_check())

    def test_wrong_legal_move_does_not_pass_lesson(self):
        board = Board(LESSONS[0]["fen"])
        wrong = next(move.uci() for move in board.legal_moves() if move.uci() != LESSONS[0]["solution"])
        correct, message_uk, message_en = check_answer(0, wrong)
        self.assertFalse(correct)
        self.assertIn("не розв’язує", message_uk)
        self.assertIn("does not solve", message_en)

    def test_progress_advances_only_after_correct_move(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = Storage(Path(folder) / "trainer.sqlite3")
            initial = storage.trainer_progress()
            self.assertEqual(initial["completed"], 0)
            storage.record_trainer_attempt(LESSONS[0]["id"], False, 0, len(LESSONS))
            failed = storage.trainer_progress()
            self.assertEqual(failed["completed"], 0)
            self.assertEqual(failed["mistakes"], 1)
            self.assertEqual(failed["topic_mistakes"][LESSONS[0]["id"]], 1)
            passed = storage.record_trainer_attempt(LESSONS[0]["id"], True, 0, len(LESSONS))
            self.assertEqual(passed["completed"], 1)
            self.assertEqual(passed["correct"], 1)

    def test_second_hint_personalizes_after_repeated_mistakes(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = Storage(Path(folder) / "trainer.sqlite3")
            storage.record_trainer_attempt(LESSONS[0]["id"], False, 0, len(LESSONS))
            storage.record_trainer_attempt(LESSONS[0]["id"], False, 0, len(LESSONS))
            lesson = lesson_public(0, storage.trainer_progress())
            self.assertIn("назвати всі фігури", lesson["hint"])
            self.assertIn("list every piece", lesson["hint_en"])

    def test_training_progress_is_in_profile_backup(self):
        with tempfile.TemporaryDirectory() as folder:
            first = Storage(Path(folder) / "source.sqlite3")
            first.record_trainer_attempt(LESSONS[0]["id"], True, 0, len(LESSONS))
            first.record_trainer_attempt(LESSONS[1]["id"], False, 1, len(LESSONS))
            backup = first.export_profile()
            second = Storage(Path(folder) / "restored.sqlite3")
            second.import_profile(backup)
            progress = second.trainer_progress()
            self.assertEqual(progress["completed"], 1)
            self.assertEqual(progress["correct"], 1)
            self.assertEqual(progress["mistakes"], 1)
            self.assertEqual(progress["topic_mistakes"][LESSONS[1]["id"]], 1)

    def test_legacy_profile_backup_does_not_erase_trainer_progress(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = Storage(Path(folder) / "profile.sqlite3")
            storage.record_trainer_attempt(LESSONS[0]["id"], True, 0, len(LESSONS))
            backup = storage.export_profile()
            backup.pop("training_progress", None)
            storage.import_profile(backup)
            self.assertEqual(storage.trainer_progress()["completed"], 1)

    def test_knight_route_is_a_closed_64_square_tour(self):
        source = (ROOT / "web" / "app.js").read_text(encoding="utf-8")
        match = re.search(r"const KNIGHT_TOUR = `([^`]+)`\.split\(' '\);", source)
        self.assertIsNotNone(match)
        route = match.group(1).split()
        self.assertEqual(len(route), 65)
        self.assertEqual(route[0], "a1")
        self.assertEqual(route[-1], "a1")
        self.assertEqual(len(set(route[:-1])), 64)
        for origin, target in zip(route, route[1:]):
            dx = abs(ord(origin[0]) - ord(target[0]))
            dy = abs(int(origin[1]) - int(target[1]))
            self.assertEqual(sorted((dx, dy)), [1, 2], f"Invalid knight move: {origin} to {target}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
