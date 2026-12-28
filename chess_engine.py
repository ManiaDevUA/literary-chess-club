"""Self-contained orthodox chess rules engine.

Squares are numbered a1=0 .. h8=63. Piece letters follow FEN conventions.
The implementation includes legal move generation, SAN, FEN, repetition,
50-move and insufficient-material draw detection.
"""
from __future__ import annotations
from dataclasses import dataclass
from collections import Counter
from typing import Optional

FILES = "abcdefgh"
RANKS = "12345678"
START_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
PROMOTIONS = "qrbn"


def square_name(sq: int) -> str:
    return FILES[sq % 8] + RANKS[sq // 8]


def parse_square(name: str) -> int:
    if len(name) != 2 or name[0] not in FILES or name[1] not in RANKS:
        raise ValueError(f"Invalid square: {name}")
    return FILES.index(name[0]) + 8 * RANKS.index(name[1])


@dataclass(frozen=True)
class Move:
    from_sq: int
    to_sq: int
    promotion: Optional[str] = None

    def uci(self) -> str:
        return square_name(self.from_sq) + square_name(self.to_sq) + (self.promotion or "")

    @classmethod
    def from_uci(cls, text: str) -> "Move":
        text = text.strip().lower()
        if len(text) not in (4, 5):
            raise ValueError("UCI move must have 4 or 5 characters")
        promotion = text[4] if len(text) == 5 else None
        if promotion and promotion not in PROMOTIONS:
            raise ValueError("Invalid promotion piece")
        return cls(parse_square(text[:2]), parse_square(text[2:4]), promotion)


class Board:
    def __init__(self, fen: str = START_FEN):
        self.board: list[str] = ["."] * 64
        self.turn = True  # True = White
        self.castling = "KQkq"
        self.ep_square: Optional[int] = None
        self.halfmove_clock = 0
        self.fullmove_number = 1
        self.move_stack: list[tuple[Move, str]] = []
        self.position_counts: Counter = Counter()
        self.set_fen(fen)

    def copy(self) -> "Board":
        b = object.__new__(Board)
        b.board = self.board.copy()
        b.turn = self.turn
        b.castling = self.castling
        b.ep_square = self.ep_square
        b.halfmove_clock = self.halfmove_clock
        b.fullmove_number = self.fullmove_number
        b.move_stack = self.move_stack.copy()
        b.position_counts = self.position_counts.copy()
        return b

    def _clone(self) -> "Board":
        """Position-only copy for legality tests (no history or repetition table)."""
        b = object.__new__(Board)
        b.board = self.board.copy()
        b.turn = self.turn
        b.castling = self.castling
        b.ep_square = self.ep_square
        b.halfmove_clock = self.halfmove_clock
        b.fullmove_number = self.fullmove_number
        return b

    def set_fen(self, fen: str) -> None:
        parts = fen.strip().split()
        if len(parts) != 6:
            raise ValueError("FEN must contain six fields")
        rows = parts[0].split("/")
        if len(rows) != 8:
            raise ValueError("FEN board must have eight ranks")
        board = ["."] * 64
        for fen_rank, row in enumerate(rows):
            file_no = 0
            rank = 7 - fen_rank
            for ch in row:
                if ch.isdigit() and ch in "12345678":
                    file_no += int(ch)
                elif ch in "pnbrqkPNBRQK":
                    if file_no >= 8:
                        raise ValueError("Invalid FEN rank")
                    board[rank * 8 + file_no] = ch
                    file_no += 1
                else:
                    raise ValueError("Invalid FEN piece placement")
            if file_no != 8:
                raise ValueError("Invalid FEN rank width")
        if parts[1] not in ("w", "b"):
            raise ValueError("Invalid FEN active color")
        if parts[2] != "-" and any(c not in "KQkq" for c in parts[2]):
            raise ValueError("Invalid castling rights")
        ep = None if parts[3] == "-" else parse_square(parts[3])
        try:
            halfmove, fullmove = int(parts[4]), int(parts[5])
            if halfmove < 0 or fullmove < 1:
                raise ValueError
        except Exception as exc:
            raise ValueError("Invalid FEN move counters") from exc
        self.board = board
        self.turn = parts[1] == "w"
        self.castling = "" if parts[2] == "-" else "".join(c for c in "KQkq" if c in parts[2])
        self.ep_square = ep
        self.halfmove_clock = halfmove
        self.fullmove_number = fullmove
        self.move_stack = []
        self.position_counts = Counter({self.position_key(): 1})
        if self.board.count("K") != 1 or self.board.count("k") != 1:
            raise ValueError("A valid position must contain exactly one king of each color")
        if any(self.board[sq].upper() == "P" for sq in list(range(8)) + list(range(56, 64))):
            raise ValueError("Pawns cannot stand on the first or eighth rank")
        if self.is_check(not self.turn):
            raise ValueError("The king of the side that just moved cannot remain in check")
        required = {"K": (4, "K", 7, "R"), "Q": (4, "K", 0, "R"),
                    "k": (60, "k", 63, "r"), "q": (60, "k", 56, "r")}
        for right, (king_sq, king_piece, rook_sq, rook_piece) in required.items():
            if right in self.castling and (self.board[king_sq] != king_piece or self.board[rook_sq] != rook_piece):
                raise ValueError("FEN castling rights do not match the king and rook squares")
        if self.ep_square is not None:
            expected_rank = 5 if self.turn else 2
            captured_sq = self.ep_square - 8 if self.turn else self.ep_square + 8
            captured_pawn = "p" if self.turn else "P"
            if (self.ep_square // 8 != expected_rank or self.board[self.ep_square] != "." or
                    self.board[captured_sq] != captured_pawn):
                raise ValueError("Invalid FEN en-passant target")

    def fen(self) -> str:
        rows = []
        for rank in range(7, -1, -1):
            out, empty = "", 0
            for file_no in range(8):
                p = self.board[rank * 8 + file_no]
                if p == ".":
                    empty += 1
                else:
                    if empty:
                        out += str(empty)
                        empty = 0
                    out += p
            if empty:
                out += str(empty)
            rows.append(out)
        return ("/".join(rows) + (" w " if self.turn else " b ") +
                (self.castling or "-") + " " +
                (square_name(self.ep_square) if self.ep_square is not None else "-") +
                f" {self.halfmove_clock} {self.fullmove_number}")

    def position_key(self) -> tuple:
        # FIDE repetition identity includes side, castling rights and a usable EP target.
        ep = self.ep_square
        if ep is not None:
            # FIDE repetition identity considers EP only when a legal EP capture exists.
            rank = ep // 8
            file_no = ep % 8
            pawn = "P" if self.turn else "p"
            source_rank = rank - 1 if self.turn else rank + 1
            usable = False
            if 0 <= source_rank < 8:
                for df in (-1, 1):
                    ff = file_no + df
                    if 0 <= ff < 8 and self.board[source_rank * 8 + ff] == pawn:
                        test = self._clone()
                        test._apply(Move(source_rank * 8 + ff, ep), record=False)
                        if not test.is_check(self.turn):
                            usable = True
                            break
            if not usable:
                ep = None
        return ("".join(self.board), self.turn, self.castling, ep)

    def king_square(self, white: bool) -> int:
        target = "K" if white else "k"
        try:
            return self.board.index(target)
        except ValueError:
            return -1

    @staticmethod
    def color_of(piece: str) -> Optional[bool]:
        if piece == ".":
            return None
        return piece.isupper()

    def is_attacked(self, sq: int, by_white: bool) -> bool:
        f, r = sq % 8, sq // 8
        pawn = "P" if by_white else "p"
        pr = r - 1 if by_white else r + 1
        if 0 <= pr < 8:
            for df in (-1, 1):
                ff = f + df
                if 0 <= ff < 8 and self.board[pr * 8 + ff] == pawn:
                    return True
        knight = "N" if by_white else "n"
        for df, dr in ((1,2),(2,1),(2,-1),(1,-2),(-1,-2),(-2,-1),(-2,1),(-1,2)):
            ff, rr = f + df, r + dr
            if 0 <= ff < 8 and 0 <= rr < 8 and self.board[rr * 8 + ff] == knight:
                return True
        king = "K" if by_white else "k"
        for df in (-1, 0, 1):
            for dr in (-1, 0, 1):
                if not (df or dr):
                    continue
                ff, rr = f + df, r + dr
                if 0 <= ff < 8 and 0 <= rr < 8 and self.board[rr * 8 + ff] == king:
                    return True
        # Sliding attacks
        for df, dr, pieces in (
            (1,0,"RQ"),(-1,0,"RQ"),(0,1,"RQ"),(0,-1,"RQ"),
            (1,1,"BQ"),(1,-1,"BQ"),(-1,1,"BQ"),(-1,-1,"BQ")):
            ff, rr = f + df, r + dr
            while 0 <= ff < 8 and 0 <= rr < 8:
                p = self.board[rr * 8 + ff]
                if p != ".":
                    if self.color_of(p) == by_white and p.upper() in pieces:
                        return True
                    break
                ff += df
                rr += dr
        return False

    def is_check(self, white: Optional[bool] = None) -> bool:
        if white is None:
            white = self.turn
        ksq = self.king_square(white)
        return ksq >= 0 and self.is_attacked(ksq, not white)

    def _pseudo_moves(self, white: Optional[bool] = None) -> list[Move]:
        if white is None:
            white = self.turn
        moves: list[Move] = []
        for sq, p in enumerate(self.board):
            if p == "." or p.isupper() != white:
                continue
            f, r = sq % 8, sq // 8
            kind = p.upper()
            if kind == "P":
                step = 1 if white else -1
                start_rank = 1 if white else 6
                last_rank = 7 if white else 0
                nr = r + step
                if 0 <= nr < 8 and self.board[nr * 8 + f] == ".":
                    if nr == last_rank:
                        for promo in PROMOTIONS:
                            moves.append(Move(sq, nr * 8 + f, promo))
                    else:
                        moves.append(Move(sq, nr * 8 + f))
                        nr2 = r + 2 * step
                        if r == start_rank and self.board[nr2 * 8 + f] == ".":
                            moves.append(Move(sq, nr2 * 8 + f))
                for df in (-1, 1):
                    ff, rr = f + df, r + step
                    if not (0 <= ff < 8 and 0 <= rr < 8):
                        continue
                    target = rr * 8 + ff
                    tp = self.board[target]
                    if (tp != "." and tp.isupper() != white) or target == self.ep_square:
                        if rr == last_rank:
                            for promo in PROMOTIONS:
                                moves.append(Move(sq, target, promo))
                        else:
                            moves.append(Move(sq, target))
            elif kind == "N":
                for df, dr in ((1,2),(2,1),(2,-1),(1,-2),(-1,-2),(-2,-1),(-2,1),(-1,2)):
                    ff, rr = f + df, r + dr
                    if 0 <= ff < 8 and 0 <= rr < 8:
                        target = rr * 8 + ff
                        tp = self.board[target]
                        if tp == "." or tp.isupper() != white:
                            moves.append(Move(sq, target))
            elif kind in "BRQK":
                directions = []
                if kind in "RQK": directions += [(1,0),(-1,0),(0,1),(0,-1)]
                if kind in "BQK": directions += [(1,1),(1,-1),(-1,1),(-1,-1)]
                for df, dr in directions:
                    ff, rr = f + df, r + dr
                    while 0 <= ff < 8 and 0 <= rr < 8:
                        target = rr * 8 + ff
                        tp = self.board[target]
                        if tp == ".":
                            moves.append(Move(sq, target))
                        else:
                            if tp.isupper() != white:
                                moves.append(Move(sq, target))
                            break
                        if kind == "K":
                            break
                        ff += df
                        rr += dr
            if kind == "K":
                # Castling: the king may not start in, cross, or finish in check.
                home = 4 if white else 60
                enemy = not white
                if sq == home and not self.is_attacked(home, enemy):
                    rights = ("K", "Q") if white else ("k", "q")
                    rook = "R" if white else "r"
                    rank_base = 0 if white else 56
                    # King side
                    if rights[0] in self.castling and self.board[rank_base + 7] == rook:
                        if self.board[home + 1] == "." and self.board[home + 2] == ".":
                            if not self.is_attacked(home + 1, enemy) and not self.is_attacked(home + 2, enemy):
                                moves.append(Move(home, home + 2))
                    # Queen side: b-, c-, d-file clear, king crosses d and ends c.
                    if rights[1] in self.castling and self.board[rank_base] == rook:
                        if self.board[home - 1] == "." and self.board[home - 2] == "." and self.board[home - 3] == ".":
                            if not self.is_attacked(home - 1, enemy) and not self.is_attacked(home - 2, enemy):
                                moves.append(Move(home, home - 2))
        return moves

    def legal_moves(self, white: Optional[bool] = None) -> list[Move]:
        if white is None:
            white = self.turn
        result = []
        for move in self._pseudo_moves(white):
            test = self._clone()
            test._apply(move, record=False)
            if not test.is_check(white):
                result.append(move)
        return result

    def is_capture(self, move: Move) -> bool:
        piece = self.board[move.from_sq]
        return (self.board[move.to_sq] != "." or
                (piece.upper() == "P" and move.to_sq == self.ep_square and move.from_sq % 8 != move.to_sq % 8))

    def _apply(self, move: Move, record: bool = True) -> None:
        piece = self.board[move.from_sq]
        if piece == ".":
            raise ValueError("No piece on the origin square")
        white = piece.isupper()
        target = self.board[move.to_sq]
        is_pawn = piece.upper() == "P"
        capture = target != "."
        # En-passant capture
        if is_pawn and move.to_sq == self.ep_square and move.from_sq % 8 != move.to_sq % 8 and target == ".":
            cap_sq = move.to_sq - 8 if white else move.to_sq + 8
            self.board[cap_sq] = "."
            capture = True
        self.board[move.from_sq] = "."
        placed = piece
        if move.promotion:
            promo = move.promotion.upper() if white else move.promotion.lower()
            placed = promo
        self.board[move.to_sq] = placed
        # Castling rook relocation
        if piece.upper() == "K" and abs(move.to_sq - move.from_sq) == 2:
            if move.to_sq > move.from_sq:  # king side
                rook_from, rook_to = move.from_sq + 3, move.from_sq + 1
            else:
                rook_from, rook_to = move.from_sq - 4, move.from_sq - 1
            self.board[rook_to] = self.board[rook_from]
            self.board[rook_from] = "."
        rights = self.castling
        if piece == "K": rights = rights.replace("K", "").replace("Q", "")
        if piece == "k": rights = rights.replace("k", "").replace("q", "")
        corner_rights = {0: "Q", 7: "K", 56: "q", 63: "k"}
        if piece.upper() == "R" and move.from_sq in corner_rights:
            rights = rights.replace(corner_rights[move.from_sq], "")
        if target.upper() == "R" and move.to_sq in corner_rights:
            rights = rights.replace(corner_rights[move.to_sq], "")
        self.castling = "".join(c for c in "KQkq" if c in rights)
        self.ep_square = None
        if is_pawn and abs(move.to_sq - move.from_sq) == 16:
            self.ep_square = (move.from_sq + move.to_sq) // 2
        self.halfmove_clock = 0 if is_pawn or capture else self.halfmove_clock + 1
        if not white:
            self.fullmove_number += 1
        self.turn = not self.turn
        if record:
            self.position_counts[self.position_key()] += 1

    def san(self, move: Move) -> str:
        if move not in self.legal_moves():
            raise ValueError("Illegal move")
        piece = self.board[move.from_sq]
        kind = piece.upper()
        if kind == "K" and abs(move.to_sq - move.from_sq) == 2:
            text = "O-O" if move.to_sq > move.from_sq else "O-O-O"
        else:
            capture = self.is_capture(move)
            prefix = ""
            if kind != "P":
                prefix = kind
                competitors = [m for m in self.legal_moves()
                               if m.to_sq == move.to_sq and m.from_sq != move.from_sq
                               and self.board[m.from_sq].upper() == kind]
                if competitors:
                    same_file = any(m.from_sq % 8 == move.from_sq % 8 for m in competitors)
                    same_rank = any(m.from_sq // 8 == move.from_sq // 8 for m in competitors)
                    if not same_file:
                        prefix += FILES[move.from_sq % 8]
                    elif not same_rank:
                        prefix += RANKS[move.from_sq // 8]
                    else:
                        prefix += square_name(move.from_sq)
            elif capture:
                prefix = FILES[move.from_sq % 8]
            text = prefix + ("x" if capture else "") + square_name(move.to_sq)
            if move.promotion:
                text += "=" + move.promotion.upper()
        test = self.copy()
        test._apply(move, record=False)
        if test.is_check():
            text += "#" if not test.legal_moves() else "+"
        return text

    def push(self, move: Move) -> str:
        if move not in self.legal_moves():
            raise ValueError(f"Illegal move: {move.uci()}")
        notation = self.san(move)
        self._apply(move)
        self.move_stack.append((move, notation))
        return notation

    def push_uci(self, uci: str) -> str:
        return self.push(Move.from_uci(uci))

    def outcome(self) -> Optional[str]:
        legal = self.legal_moves()
        if not legal:
            return "1-0" if self.is_check() and not self.turn else ("0-1" if self.is_check() else "1/2-1/2")
        if self.halfmove_clock >= 100:
            return "1/2-1/2"
        if self.position_counts[self.position_key()] >= 3:
            return "1/2-1/2"
        if self.is_insufficient_material():
            return "1/2-1/2"
        return None

    def termination(self) -> Optional[str]:
        legal = self.legal_moves()
        if not legal:
            return "Мат" if self.is_check() else "Пат"
        if self.halfmove_clock >= 100:
            return "Правило 50 ходів"
        if self.position_counts[self.position_key()] >= 3:
            return "Трикратне повторення позиції"
        if self.is_insufficient_material():
            return "Недостатньо матеріалу для мату"
        return None

    def is_insufficient_material(self) -> bool:
        pieces = [(i, p) for i, p in enumerate(self.board) if p != "." and p.upper() != "K"]
        if not pieces:
            return True
        if any(p.upper() in "PQR" for _, p in pieces):
            return False
        if len(pieces) == 1 and pieces[0][1].upper() in "BN":
            return True
        if all(p.upper() == "B" for _, p in pieces):
            colors = {(sq % 8 + sq // 8) % 2 for sq, _ in pieces}
            return len(colors) == 1
        return False

    def legal_san(self, text: str) -> Move:
        normalized = text.strip().replace("0-0-0", "O-O-O").replace("0-0", "O-O")
        normalized = normalized.rstrip("!?+#")
        for move in self.legal_moves():
            san = self.san(move).rstrip("!?+#")
            if san == normalized:
                return move
        raise ValueError(f"No legal move matches SAN: {text}")

    def pgn(self, white_name: str = "Білі", black_name: str = "Чорні", result: Optional[str] = None,
            initial_fen: str = START_FEN, date: str = "????.??.??") -> str:
        result = result or self.outcome() or "*"

        def tag(name: str, value: str) -> str:
            clean = " ".join(str(value).split()).replace("\\", "\\\\").replace('"', '\\"')
            return f'[{name} "{clean}"]'

        lines = [tag("Event", "Локальна партія"), tag("Site", "?"), tag("Date", date), tag("Round", "-"),
                 tag("White", white_name), tag("Black", black_name), tag("Result", result)]
        number, black_starts = 1, False
        if initial_fen != START_FEN:
            lines.extend((tag("SetUp", "1"), tag("FEN", initial_fen)))
            fields = initial_fen.split()
            black_starts, number = fields[1] == "b", int(fields[5])
        lines.append("")
        chunks = []
        for idx, (_, san) in enumerate(self.move_stack):
            ply = idx + (1 if black_starts else 0)
            if ply % 2 == 0:
                chunks.append(f"{number + ply // 2}. {san}")
            elif idx == 0:
                chunks.append(f"{number}... {san}")
            else:
                chunks[-1] += f" {san}"
        lines.append(" ".join(chunks) + (" " if chunks else "") + result)
        return "\n".join(lines) + "\n"
