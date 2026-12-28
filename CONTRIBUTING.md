# Contributing

- Keep the club's look: the existing palette, Georgia and Inter, thin borders, straight corners. No UI frameworks or dependencies.
- Interface and content are Ukrainian and English; every new string needs both (`web/i18n.js`).
- Library articles live in `tools/content_articles.py` and `tools/content_games.py`; run `python tools/build_content.py`, which verifies every position and move.
- Only original, public-domain or compatibly licensed material. Record it in `CONTENT_SOURCES.md` or `ASSET_LICENSES.md`.
- Do not copy annotations or article text from books or websites.
- Run `python -m unittest discover -s tests` before sending a pull request.
- Never commit anything from `data/`.
