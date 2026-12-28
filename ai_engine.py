"""Offline minimax opponent plus optional UCI/Stockfish bridge."""
from __future__ import annotations
import os
import random
import shutil
import subprocess
import time
from pathlib import Path
from chess_engine import Board, Move

VALUES = {"P": 100, "N": 320, "B": 335, "R": 500, "Q": 900, "K": 20000}
MATE = 100000
SEARCH_SECONDS = 8.0      # soft cap so a move never takes minutes on older hardware


def piece_square_bonus(piece: str, sq: int) -> int:
    f, r = sq % 8, sq // 8
    rr = r if piece.isupper() else 7 - r
    center = 7 - (abs(3.5 - f) + abs(3.5 - rr))
    kind = piece.upper()
    if kind == "P":
        return rr * 7 + int(center * 2)
    if kind == "N":
        return int(center * 9)
    if kind == "B":
        return int(center * 4)
    if kind == "Q":
        return int(center * 2)
    if kind == "K":
        return -int(center * 3) if rr < 6 else int(center * 2)
    return 0


def evaluate(board: Board, style: str = "balanced", sacrifice: bool = False) -> int:
    score = 0
    white_king = board.king_square(True)
    black_king = board.king_square(False)
    for sq, p in enumerate(board.board):
        if p == ".":
            continue
        val = VALUES[p.upper()] + piece_square_bonus(p, sq)
        if p.isupper():
            score += val
        else:
            score -= val
        if style == "aggressive" and p.upper() != "K":
            enemy_king = black_king if p.isupper() else white_king
            if enemy_king >= 0:
                distance = max(abs(sq % 8 - enemy_king % 8), abs(sq // 8 - enemy_king // 8))
                pressure = max(0, 4 - distance) * 7
                score += pressure if p.isupper() else -pressure
        if sacrifice and p.upper() in "NB":
            enemy_king = black_king if p.isupper() else white_king
            center = 7 - (abs(3.5 - sq % 8) + abs(3.5 - sq // 8))
            distance = max(abs(sq % 8 - enemy_king % 8), abs(sq // 8 - enemy_king // 8)) if enemy_king >= 0 else 7
            attack_bonus = max(0, 4 - distance) * 5
            activity = int(center * 3) + attack_bonus
            score += activity if p.isupper() else -activity

    if style == "defensive":
        # Reward a pawn shield and penalize attacked squares around either king.
        for white, king_sq in ((True, white_king), (False, black_king)):
            if king_sq < 0:
                continue
            kf, kr = king_sq % 8, king_sq // 8
            direction = 1 if white else -1
            pawn = "P" if white else "p"
            shield = 0
            for df in (-1, 0, 1):
                ff, rr = kf + df, kr + direction
                if 0 <= ff < 8 and 0 <= rr < 8 and board.board[rr * 8 + ff] == pawn:
                    shield += 1
            danger = 0
            for df in (-1, 0, 1):
                for dr in (-1, 0, 1):
                    if not (df or dr):
                        continue
                    ff, rr = kf + df, kr + dr
                    if 0 <= ff < 8 and 0 <= rr < 8 and board.is_attacked(rr * 8 + ff, not white):
                        danger += 1
            safety = shield * 12 - danger * 8
            score += safety if white else -safety
    return score


def move_order_score(board: Board, move: Move) -> int:
    p = board.board[move.from_sq]
    target = board.board[move.to_sq]
    score = 0
    if target != ".":
        score += 10 * VALUES[target.upper()] - VALUES[p.upper()]
    elif p.upper() == "P" and move.to_sq == board.ep_square and move.from_sq % 8 != move.to_sq % 8:
        score += 900
    if move.promotion:
        score += VALUES[move.promotion.upper()] + 800
    return score


class _BudgetExceeded(Exception):
    pass


def _search(board: Board, depth: int, alpha: int, beta: int, style: str, sacrifice: bool, ply: int = 0, context: dict | None = None) -> int:
    if context is not None:
        context["nodes"] += 1
        if context.get("may_abort") and (context["nodes"] >= context["limit"] or time.monotonic() > context["deadline"]):
            raise _BudgetExceeded
    # Leaves that are not in check are scored directly: generating every legal
    # move there cost most of the search time.
    if depth <= 0 and board.halfmove_clock < 100 and not board.is_check():
        return evaluate(board, style, sacrifice)
    moves = board.legal_moves()
    if not moves:
        if board.is_check():
            return -MATE + ply if board.turn else MATE - ply
        return 0
    if board.halfmove_clock >= 100 or board.position_counts[board.position_key()] >= 3 or board.is_insufficient_material():
        return 0
    if depth <= 0:
        return evaluate(board, style, sacrifice)
    moves.sort(key=lambda m: move_order_score(board, m), reverse=True)
    if board.turn:
        best = -MATE
        for move in moves:
            child = board.copy()
            child._apply(move)
            score = _search(child, depth - 1, alpha, beta, style, sacrifice, ply + 1, context)
            if score > best: best = score
            alpha = max(alpha, best)
            if beta <= alpha: break
        return best
    best = MATE
    for move in moves:
        child = board.copy()
        child._apply(move)
        score = _search(child, depth - 1, alpha, beta, style, sacrifice, ply + 1, context)
        if score < best: best = score
        beta = min(beta, best)
        if beta <= alpha: break
    return best


def find_stockfish() -> str | None:
    root = Path(__file__).resolve().parent
    candidates = [root / "engines" / "stockfish.exe", root / "engines" / "stockfish",
                  root / "stockfish.exe", root / "stockfish"]
    for path in candidates:
        if path.is_file():
            return str(path)
    return shutil.which("stockfish") or shutil.which("stockfish.exe")


def stockfish_move(board: Board, depth: int = 20) -> Move | None:
    exe = find_stockfish()
    if not exe:
        return None
    proc = subprocess.Popen([exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, text=True, bufsize=1)
    try:
        assert proc.stdin is not None and proc.stdout is not None
        proc.stdin.write("uci\n")
        proc.stdin.flush()
        while True:
            line = proc.stdout.readline()
            if not line:
                return None
            if line.strip() == "uciok":
                break
        proc.stdin.write("isready\n")
        proc.stdin.flush()
        while True:
            line = proc.stdout.readline()
            if not line:
                return None
            if line.strip() == "readyok":
                break
        proc.stdin.write("position fen " + board.fen() + "\n")
        proc.stdin.write(f"go depth {int(depth)}\n")
        proc.stdin.flush()
        best = None
        while True:
            line = proc.stdout.readline()
            if not line:
                break
            if line.startswith("bestmove "):
                token = line.split()[1]
                if token not in ("(none)", "0000"):
                    best = Move.from_uci(token)
                break
        return best if best in board.legal_moves() else None
    finally:
        try:
            proc.stdin.write("quit\n")
            proc.stdin.flush()
            proc.wait(timeout=2)
        except Exception:
            proc.kill()


def choose_move(board: Board, config: dict) -> tuple[Move | None, dict]:
    """Return (move, telemetry). Called from a worker thread for GUI responsiveness."""
    name = config.get("name", "Комп'ютер")
    depth = max(1, min(6, int(config.get("depth", 2))))
    randomness = max(0, min(100, int(config.get("randomness", 0))))
    style = config.get("style", "balanced")
    sacrifice = bool(config.get("sacrifice", False))
    if name.upper() == "ZERO":
        try:
            stock = stockfish_move(board, 20)
        except Exception:
            stock = None
        if stock:
            return stock, {"depth": 20, "score": None, "engine": "Stockfish", "fallback": False}
        # The exact hidden opponent stays available when no offline Stockfish binary is supplied.
        # It falls back to the strongest built-in search (depth 5), and reports that fact.
        depth, randomness, style = 5, 0, "balanced"
        sacrifice = False
        fallback = True
    else:
        fallback = False
    moves = board.legal_moves()
    if not moves:
        return None, {"depth": depth, "score": 0, "engine": "Internal", "fallback": fallback, "nodes": 0}
    # Iterative deepening: only fully searched depths are compared, so running out
    # of the node budget can never make a shallow guess look better than a real one.
    context = {"nodes": 0, "limit": 50000 if name.upper() == "ZERO" else 80000, "may_abort": False,
               "deadline": time.monotonic() + SEARCH_SECONDS}
    moves.sort(key=lambda m: move_order_score(board, m), reverse=True)
    scored = []
    reached = 0
    for current in range(1, depth + 1):
        iteration = []
        best = None
        try:
            for move in moves:
                child = board.copy()
                child._apply(move)
                # Moves that cannot come within the randomness window of the best
                # one only need a bound, so the window is narrowed for them.
                alpha, beta = -MATE - 1, MATE + 1
                if best is not None:
                    if board.turn:
                        alpha = best - randomness * 2 - 1
                    else:
                        beta = best + randomness * 2 + 1
                score = _search(child, current - 1, alpha, beta, style, sacrifice, 1, context)
                best = score if best is None else (max(best, score) if board.turn else min(best, score))
                iteration.append((score, move))
        except _BudgetExceeded:
            break
        # Scores are from White's perspective; select max for White and min for Black.
        iteration.sort(key=lambda item: item[0], reverse=board.turn)
        scored, reached = iteration, current
        moves = [move for _, move in scored]
        context["may_abort"] = True
        if context["nodes"] >= context["limit"] or time.monotonic() > context["deadline"]:
            break
    best_score = scored[0][0]
    if randomness:
        # Select among close candidates with a bounded random window.
        window = randomness * 2
        if board.turn:
            candidates = [x for x in scored if x[0] >= best_score - window]
        else:
            candidates = [x for x in scored if x[0] <= best_score + window]
        chosen = random.choice(candidates[:min(4, len(candidates))])
    else:
        chosen = scored[0]
    return chosen[1], {"depth": reached, "score": best_score if board.turn else -best_score,
                       "engine": "Internal", "fallback": fallback, "nodes": context["nodes"]}
