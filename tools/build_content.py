"""Build web/content/*.json from the sources below and verify every position and move.

Run:  python tools/build_content.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from chess_engine import Board, START_FEN
from content_articles import ARTICLES, CATEGORIES, SOURCES
from content_games import GAMES


def bi(uk, en):
    return {"uk": uk, "en": en}


def play(board, sans):
    """Play SAN moves strictly; return canonical SAN and the FEN after each move."""
    out, fens = [], [board.fen()]
    for san in sans:
        move = board.legal_san(san)
        canonical = board.push(move)
        if canonical.rstrip("+#") != san.rstrip("+#!?"):
            raise ValueError(f"notation mismatch: {san} != {canonical}")
        out.append(canonical)
        fens.append(board.fen())
    return out, fens


def build_articles():
    ids = {a["id"] for a in ARTICLES}
    assert len(ids) == len(ARTICLES), "duplicate article id"
    result = []
    for a in ARTICLES:
        item = {k: a[k] for k in ("id", "category", "title", "intro", "sections", "takeaway", "sources", "related")}
        assert item["category"] in {c["id"] for c in CATEGORIES}, a["id"]
        assert set(item["related"]) <= ids - {a["id"]}, (a["id"], "related")
        assert set(item["sources"]) <= set(SOURCES), (a["id"], "sources")
        if "after" in a:      # opening: show the position reached by the moves
            board = Board()
            sans, _ = play(board, a["after"].split())
            item["fen"] = board.fen()
            item["line"] = [f"{i // 2 + 1}. {s}" if i % 2 == 0 else s for i, s in enumerate(sans)]
        elif "fen" in a:      # study position, optionally with a continuation
            board = Board(a["fen"])
            item["fen"] = board.fen()
            if a.get("line"):
                black = not board.turn
                sans, _ = play(board, a["line"].split())
                item["line"] = []
                for i, s in enumerate(sans):
                    ply = i + black
                    number = f"{ply // 2 + 1}. " if ply % 2 == 0 else ("1… " if i == 0 else "")
                    item["line"].append(number + s)
        if "caption" in a:
            item["caption"] = a["caption"]
        result.append(item)
    return {"categories": CATEGORIES, "sources": SOURCES, "articles": result}


def build_games():
    result = []
    for g in GAMES:
        board = Board()
        sans, fens = play(board, g["moves"].split())
        if sans[-1].endswith("#"):
            assert board.outcome() == g["result"], g["id"]
        assert all(1 <= int(k) <= len(sans) for k in g["notes"]), g["id"]
        movetext = " ".join((f"{i // 2 + 1}. " if i % 2 == 0 else "") + s for i, s in enumerate(sans))
        pgn = (f'[Event "{g["event"]["en"]}"] [Date "{g["year"]}.??.??"] [White "{g["white"]}"] '
               f'[Black "{g["black"]}"] [Result "{g["result"]}"] {movetext} {g["result"]}')
        result.append({**g, "moves": sans, "fens": fens, "pgn": pgn})
    return {"games": result}


def main():
    target = ROOT / "web" / "content"
    target.mkdir(exist_ok=True)
    for name, data in (("articles.json", build_articles()), ("games.json", build_games())):
        (target / name).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", "utf-8")
        print(name, len(data.get("articles", data.get("games"))))


if __name__ == "__main__":
    main()
