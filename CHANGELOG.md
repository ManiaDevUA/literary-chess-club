# Changelog

## 1.1.0
- Reading room with six public-domain works and a Ukrainian translation of Franklin's "The Morals of Chess".
- Interface restyled as an old club library.

## 1.0.0 — 2026-12-28

### Added
- 54 bilingual library articles and 5 annotated historical games with a viewer; search, category filter, sorting, related reading and a back button.
- Drag-and-drop on the game and coach boards; keyboard focus handling and Escape in dialogs.
- English text for book notes, positions, puzzle themes and the rest of the interface.
- Automatic database backups; server, content and robustness tests.

### Fixed
- Switching the game mode did not work in the English interface.
- The bot did not reply after loading a position where it was its turn.
- Strong levels could compare unfinished searches, and a single move could take about 40 seconds.
- The coach board shrank to about 100 px at ordinary window widths.
- Diagrams showed black pieces as white in dark themes.
- Rating could be gained from custom positions or by switching sides mid-game.
- A timed-out game lost its result in PGN and saved files.
- A late bot reply could affect a new game.
- Invalid requests dropped the connection instead of returning an error.
- PGN headers and numbering for positions with Black to move.

### Security
- Host and Origin checks, JSON-only POST requests and a content security policy for the local server.
