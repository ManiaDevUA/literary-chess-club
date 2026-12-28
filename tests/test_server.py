import http.client
import json
import os
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
_DATA = tempfile.TemporaryDirectory()
os.environ["CHESS_DATA_DIR"] = _DATA.name      # never touch the real player database
import storage  # noqa: E402

storage.DB_PATH = Path(_DATA.name) / "chess.sqlite3"
storage.Storage.__init__.__defaults__ = (storage.DB_PATH,)
import main  # noqa: E402


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), main.Handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.port = cls.server.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def request(self, method, path, body=None, headers=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=30)
        try:
            if body is not None:
                headers = {"Content-Type": "application/json", **(headers or {})}
                body = json.dumps(body)
            connection.request(method, path, body, headers or {})
            response = connection.getresponse()
            raw = response.read()
            kind = response.getheader("Content-Type", "")
            return response.status, json.loads(raw) if "json" in kind else raw.decode("utf-8", "replace")
        finally:
            connection.close()

    def post(self, path, body=None, **kwargs):
        return self.request("POST", path, body or {}, **kwargs)

    def setUp(self):
        self.post("/api/new", {"mode": main.MODES[1]})

    def test_start_page_and_content_are_served(self):
        for path in ("/", "/app.js", "/articles.js", "/content/articles.json", "/content/games.json", "/assets/beho.png"):
            with self.subTest(path=path):
                self.assertEqual(self.request("GET", path)[0], 200)

    def test_foreign_host_origin_and_form_posts_are_rejected(self):
        self.assertEqual(self.request("GET", "/api/profile", headers={"Host": "evil.example"})[0], 403)
        self.assertEqual(self.post("/api/new", headers={"Origin": "http://evil.example"})[0], 403)
        self.assertEqual(self.request("POST", "/api/new", headers={"Content-Type": "text/plain"})[0], 415)

    def test_path_traversal_is_blocked(self):
        for path in ("/../main.py", "/..%2fmain.py", "/%2e%2e/storage.py"):
            with self.subTest(path=path):
                self.assertIn(self.request("GET", path)[0], (403, 404))

    def test_bad_requests_return_errors_instead_of_dropping(self):
        self.assertEqual(self.request("GET", "/api/trainer?level=abc")[0], 400)
        self.assertEqual(self.post("/api/move", {"uci": "e2e5"})[0], 400)
        self.assertEqual(self.post("/api/load", {"format": "local-chess-save", "initial_fen": 5})[0], 400)

    def test_save_load_and_pgn(self):
        for uci in ("e2e4", "e7e5", "g1f3"):
            self.assertEqual(self.post("/api/move", {"uci": uci})[0], 200)
        _, saved = self.request("GET", "/api/save-payload")
        self.post("/api/new")
        status, state = self.post("/api/load", saved)
        self.assertEqual((status, len(state["history"])), (200, 3))
        pgn = self.request("GET", "/api/export-pgn")[1]
        self.assertIn('[Date "', pgn)
        self.assertIn("1. e4 e5 2. Nf3 *", pgn)

    def test_pgn_from_black_to_move_position(self):
        self.post("/api/fen", {"fen": "4k3/8/8/8/8/8/4q3/K7 b - - 0 7"})
        self.post("/api/move", {"uci": "e8d8"})
        self.assertIn("7... Kd8", self.request("GET", "/api/export-pgn")[1])

    def test_custom_position_and_midgame_switch_are_unrated(self):
        games = self.request("GET", "/api/stats")[1]["games"]
        _, state = self.post("/api/fen", {"fen": "6k1/8/6K1/8/8/8/8/R7 w - - 0 1"})
        self.assertFalse(state["rated"])
        self.post("/api/move", {"uci": "a1a8"})
        self.assertEqual(self.request("GET", "/api/stats")[1]["games"], games)
        self.post("/api/new", {"mode": main.MODES[1]})
        self.post("/api/move", {"uci": "e2e4"})
        _, state = self.post("/api/mode", {"mode": main.MODES[0]})
        self.assertFalse(state["rated"])

    def test_timeout_is_final_and_survives_save_and_load(self):
        self.post("/api/move", {"uci": "e2e4"})
        _, state = self.post("/api/timeout")
        self.assertEqual((state["outcome"], state["legal_moves"]), ("1-0", []))
        self.assertEqual(self.post("/api/move", {"uci": "e7e5"})[0], 400)
        _, saved = self.request("GET", "/api/save-payload")
        self.assertTrue(self.post("/api/load", saved)[1]["finished"])

    def test_bot_game_reply_and_language_theme(self):
        self.post("/api/new", {"mode": main.MODES[0], "opponent": "Легкий"})
        self.post("/api/move", {"uci": "e2e4"})
        _, state = self.post("/api/ai-move")
        self.assertEqual(len(state["history"]), 2)
        self.assertEqual(self.post("/api/language", {"language": "en"})[1]["language"], "en")
        self.assertEqual(self.post("/api/settings", {"theme": "dark"})[1]["theme"], "dark")
        self.assertEqual(self.post("/api/language", {"language": "xx"})[0], 400)


if __name__ == "__main__":
    unittest.main()
