import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chess_engine import Board, Move, START_FEN


class ChessRulesTests(unittest.TestCase):
    def test_start_position_has_20_legal_moves(self):
        board = Board()
        self.assertEqual(len(board.legal_moves()), 20)
        self.assertEqual(board.fen(), START_FEN)

    def test_start_position_perft_depth_three(self):
        def perft(position, depth):
            if depth == 0:
                return 1
            total = 0
            for move in position.legal_moves():
                child = position.copy()
                child._apply(move, record=False)
                total += perft(child, depth - 1)
            return total
        self.assertEqual(perft(Board(), 3), 8902)

    def test_san_and_fen_after_opening_moves(self):
        board = Board()
        sans = [board.push_uci(x) for x in ("e2e4", "e7e5", "g1f3", "b8c6", "f1b5")]
        self.assertEqual(sans, ["e4", "e5", "Nf3", "Nc6", "Bb5"])
        self.assertEqual(Board(board.fen()).fen(), board.fen())

    def test_kingside_and_queenside_castling(self):
        board = Board("r3k2r/8/8/8/8/8/8/R3K2R w KQkq - 0 1")
        legal = {m.uci() for m in board.legal_moves()}
        self.assertIn("e1g1", legal)
        self.assertIn("e1c1", legal)
        self.assertEqual(board.push_uci("e1g1"), "O-O")
        self.assertEqual(board.board[5], "R")
        self.assertEqual(board.board[6], "K")
        self.assertNotIn("K", board.castling)
        self.assertNotIn("Q", board.castling)

    def test_castling_through_attacked_square_is_illegal(self):
        board = Board("r3k2r/8/8/8/8/5r2/8/R3K2R w KQkq - 0 1")
        legal = {m.uci() for m in board.legal_moves()}
        self.assertNotIn("e1g1", legal)

    def test_move_cannot_expose_own_king(self):
        board = Board("k3r3/8/8/8/8/8/4R3/4K3 w - - 0 1")
        self.assertNotIn("e2d2", {m.uci() for m in board.legal_moves()})

    def test_pinned_en_passant_capture_is_illegal(self):
        board = Board("k7/8/8/4KPpr/8/8/8/8 w - g6 0 1")
        self.assertNotIn("f5g6", {m.uci() for m in board.legal_moves()})
        # An EP target that cannot be legally captured is ignored in repetition identity.
        key_with_target = board.position_key()
        without_target = Board("k7/8/8/4KPpr/8/8/8/8 w - - 0 1")
        self.assertEqual(key_with_target, without_target.position_key())

    def test_en_passant_only_immediately_after_double_pawn_move(self):
        board = Board()
        for uci in ("e2e4", "a7a6", "e4e5", "d7d5"):
            board.push_uci(uci)
        self.assertIn("e5d6", {m.uci() for m in board.legal_moves()})
        self.assertEqual(board.push_uci("e5d6"), "exd6")
        self.assertEqual(board.board[parse("d5")], ".")
        self.assertIsNone(board.ep_square)

    def test_pawn_promotion_choices(self):
        board = Board("7k/P7/8/8/8/8/8/7K w - - 0 1")
        choices = {m.uci() for m in board.legal_moves() if m.from_sq == parse("a7")}
        self.assertEqual(choices, {"a7a8q", "a7a8r", "a7a8b", "a7a8n"})
        self.assertEqual(board.push_uci("a7a8q"), "a8=Q+")
        self.assertEqual(board.board[parse("a8")], "Q")

    def test_checkmate_and_stalemate(self):
        mate = Board()
        for uci in ("f2f3", "e7e5", "g2g4", "d8h4"):
            mate.push_uci(uci)
        self.assertEqual(mate.termination(), "Мат")
        self.assertEqual(mate.outcome(), "0-1")
        stale = Board("7k/5K2/6Q1/8/8/8/8/8 b - - 0 1")
        self.assertEqual(stale.termination(), "Пат")
        self.assertEqual(stale.outcome(), "1/2-1/2")

    def test_fifty_move_rule(self):
        board = Board("4k3/8/8/8/8/8/8/4K3 w - - 99 50")
        board.push_uci("e1d1")
        self.assertEqual(board.termination(), "Правило 50 ходів")
        self.assertEqual(board.outcome(), "1/2-1/2")

    def test_threefold_repetition(self):
        board = Board()
        cycle = ("g1f3", "g8f6", "f3g1", "f6g8")
        for uci in cycle * 2:
            board.push_uci(uci)
        self.assertEqual(board.termination(), "Трикратне повторення позиції")

    def test_insufficient_material(self):
        board = Board("4k3/8/8/8/8/8/8/4K2N w - - 0 1")
        self.assertTrue(board.is_insufficient_material())
        self.assertEqual(board.outcome(), "1/2-1/2")

    def test_san_disambiguation(self):
        board = Board("4k3/8/8/8/8/5N2/8/1N2K3 w - - 0 1")
        moves = {m.uci(): board.san(m) for m in board.legal_moves() if m.to_sq == parse("d2")}
        self.assertEqual(moves["b1d2"], "Nbd2")
        self.assertEqual(moves["f3d2"], "Nfd2")


def parse(square):
    return (ord(square[0]) - 97) + 8 * (int(square[1]) - 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
