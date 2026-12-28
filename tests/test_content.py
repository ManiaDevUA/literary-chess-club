import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from chess_engine import Board
from ai_engine import choose_move
from storage import Storage


def load(name):
    return json.loads((ROOT / "web" / "content" / name).read_text("utf-8"))


class ContentTests(unittest.TestCase):
    def test_articles_are_complete_and_linked(self):
        data = load("articles.json")
        ids = {a["id"] for a in data["articles"]}
        for a in data["articles"]:
            with self.subTest(article=a["id"]):
                for lang in ("uk", "en"):
                    for text in [a["title"], a["intro"], a["takeaway"]] + [s["h"] for s in a["sections"]] + [s["p"] for s in a["sections"]]:
                        self.assertTrue(text[lang].strip())
                        self.assertIsNone(re.search("[ыэъёЫЭЪЁ]", text[lang]))
                self.assertTrue(a["sources"] and set(a["sources"]) <= set(data["sources"]))
                self.assertTrue(a["related"] and set(a["related"]) <= ids - {a["id"]})
                if a.get("fen"):
                    Board(a["fen"])

    def test_every_famous_game_replays_move_for_move(self):
        for game in load("games.json")["games"]:
            with self.subTest(game=game["id"]):
                board = Board()
                for san, fen in zip(game["moves"], game["fens"][1:]):
                    self.assertEqual(board.push(board.legal_san(san)), san)
                    self.assertEqual(board.fen(), fen)


class RobustnessTests(unittest.TestCase):
    def test_deep_search_within_budget_still_answers_legally(self):
        board = Board("r1bqkbnr/pppp1ppp/2n5/4p3/2B1P3/5N2/PPPP1PPP/RNBQK2R b KQkq - 3 3")
        move, telemetry = choose_move(board, {"name": "Тест", "depth": 6})
        self.assertIn(move, board.legal_moves())
        self.assertTrue(1 <= telemetry["depth"] < 6)

    def test_profile_import_leaves_a_backup(self):
        with tempfile.TemporaryDirectory() as folder:
            storage = Storage(Path(folder) / "chess.sqlite3")
            storage.import_profile(storage.export_profile())
            self.assertEqual(len(list((Path(folder) / "backups").glob("*before-import*"))), 1)


class ReadingRoomTests(unittest.TestCase):
    def test_every_listed_book_is_complete_and_unbranded(self):
        folder = Path(__file__).resolve().parents[1] / "web" / "content" / "books"
        index = json.loads((folder / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(len(index), 7)
        for entry in index:
            text = (folder / f"{entry['id']}.json").read_text(encoding="utf-8")
            book = json.loads(text)
            self.assertEqual(len(book["chapters"]), entry["chapters"])
            self.assertTrue(all(chapter["blocks"] for chapter in book["chapters"]))
            self.assertNotIn("gutenberg", text.lower())
            self.assertNotIn("All rights reserved", text)


if __name__ == "__main__":
    unittest.main()
