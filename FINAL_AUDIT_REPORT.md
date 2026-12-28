# Final audit report — 2026-12-28

## Original problems found and fixed
| Problem | Fix |
|---|---|
| English interface: mode `<option>`s had no values, so switching modes failed | explicit values |
| No bot reply after loading a FEN or study position where it was the bot's turn | one shared handler for new positions |
| Search budget ran out mid-iteration, so later moves were scored shallowly | iterative deepening |
| A level 4–5 move took 33–44 s on the test machine | cheaper leaves, pruning, 8 s cap (now 2.4 s at level 4, 8 s at level 5) |
| Coach board collapsed to about 100 px at 1024 px width | grid columns corrected |
| Black pieces in diagrams drawn white in dark themes; faint outline buttons | theme rules |
| Elo could be gained from custom FEN positions or by switching mode mid-game | such games are unrated |
| Timeout result missing from PGN and saves; a bare king could "win" on time | stored result; draw |
| A late bot reply could change a newly started game | game generation counter |
| Bad GET requests raised unhandled exceptions | error responses |
| PGN lacked Site/Date/Round, did not escape names, misnumbered Black-to-move starts | corrected |
| `.js` MIME type depended on the Windows registry | explicit types |
| Large parts of the interface and library stayed Ukrainian in English mode | translations |
| No drag-and-drop; home animation kept computing on other pages | added; paused |

## Features improved
Keyboard focus is kept on the boards, dialogs close with Escape and trap focus, the brand link works,
automatic database backups were added.

## New library content
54 bilingual articles (basics 6, tactics 8, openings 9, strategy 7, endgames 7, history 6, players 11) and
5 annotated games, with search, category filter, sorting, curated related reading and a previous-page button.
The library existed in Ukrainian only; its older parts now also have English.

## Sources, copyright and licensing
See CONTENT_SOURCES.md and ASSET_LICENSES.md. No third-party files, fonts, audio or photographs are included.
Update (1.1.0): the owner states that the Beho mascot image was generated with an AI image tool; the tool was not recorded. Book texts and their status are listed in CONTENT_SOURCES.md.
Biography dates and title years and the five game scores were checked against Wikipedia; other statements in the
articles rest on general chess knowledge and were not individually checked against the listed references.
Reference links were not all opened. The Ukrainian and English texts were AI-written and have not been reviewed by a human editor.

## Tests executed
| Test | Result |
|---|---|
| `python -m unittest discover -s tests` (Python 3.14.5, Windows 10) | 57 passed, 0 failed (44 existing + 13 new) |
| `node tests/test_clock.cjs` | passed |
| `node --check` on all JavaScript; Python parse of all `.py` | passed |
| Every article position and line, every game, replayed by the engine (`tools/build_content.py`) | passed |
| Browser: navigation, language, themes, library search and links, mode switching, bot reply, drag-and-drop on both boards, lesson unlocking, 375 px width without horizontal scroll | passed |
| Unpacked release ZIP started from another folder | passed: pages and content served, bot replied, database created inside the package (run.bat itself was not launched) |

The server tests use a temporary database; the player's own database was not opened by the application during this work.

## Not tested
Linux and `run.sh`; Python 3.10–3.13; a real Chess.com import (only mocked); Stockfish; tablet sizes;
screen readers; measured colour contrast; other browsers than the built-in Chromium pane.

## Remaining limitations and known issues
- A game in progress is lost when the program closes unless saved. No undo/redo, PGN import or online play.
- No piece-move animation. The coach has 7 lessons with one accepted answer each and no playing opponent.
- Level names and ratings for bots are approximate, not measured.
- Draws at threefold repetition and 50 moves are automatic (FIDE makes them claims).
- Unicode pieces look slightly different depending on installed fonts.
- Saved game files can be edited by hand; ratings are local and not tamper-proof.
- Some secondary text is very light and may be hard to read.

## Security findings
No passwords, keys, tokens or personal data in the published files. The local database is excluded.
Fixed: missing Host/Origin checks (DNS rebinding, cross-site requests), non-JSON POST accepted, negative
Content-Length. Remaining: no authentication; any local process can use the local port. No third-party dependencies.

## Performance findings
Static files are small (no libraries). Bot moves are capped at about 8 s; level 5 usually completes depth 4 within that.

## Release readiness
Ready for a public source release and an itch.io download, with the rights notes in ASSET_LICENSES.md and CONTENT_SOURCES.md
and ideally after a human proofreads the library.

## Recommendations (not done)
Persist the unfinished game, add PGN import and undo, more coach lessons, contrast review, test on Linux.
