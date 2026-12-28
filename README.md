# Шахи / Chess — a literary chess club

An offline chess room: play, study and read. It combines a chess board, a coach, a bilingual library
and a quiet editorial design. Python's standard library serves the pages on your own computer and your
browser shows them. No accounts, no telemetry, no packages to install.

[Українською](README.uk.md)

## Philosophy

A club more than a website: paper tones, sage and wood, Georgia for reading, thin borders.
The library matters as much as the board.

## Screenshots

| Home | Game |
|---|---|
| ![Home](docs/screenshots/home.jpg) | ![Game](docs/screenshots/game.jpg) |

| Library | Coach |
|---|---|
| ![Library](docs/screenshots/library.jpg) | ![Coach](docs/screenshots/trainer.jpg) |

![A famous game in the New Year evening theme](docs/screenshots/famous-game-evening.jpg)

## Features

- Full rules: castling, en passant, promotion, check, mate, stalemate, threefold repetition, 50 moves, insufficient material.
- Play a bot (five levels or your own opponent), another person on the same computer, or watch two bots. Bots think on your machine.
- Clocks for two-player games, move history, save/load (JSON), FEN, PGN export, drag-and-drop or click.
- Library: 54 articles (fundamentals, tactics, openings, strategy, endgames, history, players), 5 annotated historical games with a move viewer, book notes, study positions, puzzle-theme links; search, category filter and sorting.
- Reading room: full public-domain texts (Capablanca, Carroll, Bird, Franklin, Poe, Bierce), mostly in English; Franklin also in Ukrainian. Offline.
- Coach Beho: 7 lessons that unlock one by one.
- Six themes; Ukrainian and English interface.
- Profile with rating history, backup export/import, optional import of a public Chess.com profile.

Not included: online play, account sync, undo/redo, PGN import.

## Requirements

- Python 3.10 or newer (tested with 3.14 on Windows 10).
- A current browser.
- Internet only for external links and the optional Chess.com import.

## Install and start

```powershell
git clone https://github.com/ManiaDevUA/literary-chess-club.git
cd literary-chess-club
python main.py
```

On Windows you can also double-click `run.bat`; on Linux run `sh run.sh`. The browser opens by itself.
Keep the console window open while playing; `Ctrl+C` stops the program.

## Data storage

Everything is in `data/chess.sqlite3` next to the program: profile, rating, game summaries, custom opponents,
coach progress, theme and language. A copy is saved in `data/backups/` before a profile import or a database upgrade
(the five newest are kept). To move to another computer, use Profile → Export profile.
A game in progress is not restored after the program is closed; use **Save** first.

## Rating

A new profile starts at 150 Elo (K = 32). Games from a custom FEN position, or where the mode or opponent
was changed mid-game, do not change the rating.

## Configuration

| Variable | Meaning |
|---|---|
| `CHESS_DATA_DIR` | Store the database somewhere else |
| `CHESS_PORT` | Fixed port instead of a random free one |
| `CHESS_NO_BROWSER` | Set to `1` to not open the browser |

Optional Stockfish for the hidden opponent: see `engines/README.txt`. It is not distributed here.

## Troubleshooting

- **Nothing opens:** copy the address printed in the console into your browser.
- **`python` is not found:** install Python from python.org and tick "Add to PATH".
- **Data cannot be saved:** unpack the program into a folder you can write to.
- **A high-level bot is slow:** its search is capped at about eight seconds per move.

## Tests

```powershell
python -m unittest discover -s tests
```

With Node.js, also `node tests/test_clock.cjs`. After editing library sources run `python tools/build_content.py`.

## License and credits

Code and original texts: MIT, see [LICENSE](LICENSE). Assets: [ASSET_LICENSES.md](ASSET_LICENSES.md).
Sources of facts, book notes and games: [CONTENT_SOURCES.md](CONTENT_SOURCES.md).
The project is not affiliated with Chess.com, Lichess, FIDE or Project Gutenberg.
