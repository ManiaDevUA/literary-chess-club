"""Build web/content/books from public-domain source files kept outside the repository.

Usage: python tools/build_books.py <folder with pg33870.txt pg12.txt pg4902.txt franklin.html poe.html bierce.html>
"""
import html
import json
import re
import sys
from pathlib import Path

from content_franklin_uk import TEXT as FRANKLIN_UK, TITLE as FRANKLIN_UK_TITLE

OUT = Path(__file__).resolve().parents[1] / "web" / "content" / "books"


def clean(text):
    text = re.sub(r"\{\d+\}\s?", "", text)                      # printed page numbers
    text = re.sub(r"\[Illustration[^\]]*\]", "[⋯ diagram not included ⋯]", text)
    text = re.sub(r"(?<![A-Za-z0-9])_([^_]+)_(?![A-Za-z0-9])", r"\1", text)  # _italics_
    return re.sub(r"(?m)^\s*(\*\s+){3,}\*?\s*$", "", text)


def blocks(text):
    """Split into paragraphs; verse, notation and tables keep their line breaks."""
    result = []
    for chunk in re.split(r"\n[ \t]*\n", clean(text)):
        lines = [line.rstrip() for line in chunk.split("\n") if line.strip()]
        if not lines:
            continue
        preformatted = any(line.startswith("  ") for line in lines) or (
            len(lines) > 1 and max(map(len, lines)) < 58)
        if preformatted:
            result.append({"pre": "\n".join(lines)})
        else:
            result.append({"p": " ".join(line.strip() for line in lines)})
    return result


def split_at(text, pattern, first_title):
    marks = list(re.finditer(pattern, text, re.M))
    chapters = []
    if marks and text[:marks[0].start()].strip():
        chapters.append((first_title, text[:marks[0].start()]))
    for index, mark in enumerate(marks):
        end = marks[index + 1].start() if index + 1 < len(marks) else len(text)
        chapters.append((mark.group("title"), text[mark.end():end]))
    return [{"title": " ".join(clean(title).split()), "blocks": blocks(body)} for title, body in chapters if blocks(body)]


def between(text, start, end=None):
    begin = re.search(start, text, re.M)
    assert begin, start
    text = text[begin.start():]
    if end:
        stop = re.search(end, text, re.M)
        assert stop, end
        text = text[:stop.start()]
    return text


def gutenberg(path):
    text = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    body = re.split(r"\*\*\* START OF [^\n]*\*\*\*", text)[1]
    body = re.split(r"\*\*\* END OF ", body)[0]
    return re.sub(r"(?m)^End of (the )?Project Gutenberg[^\n]*$", "", body)


def wikisource(path, start, end):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"(?s)<(style|script|head)[ >].*?</\1>", "", text)
    text = re.sub(r"(?i)</(p|div|h\d|li)>|<br\s*/?>", "\n\n", text)
    text = html.unescape(re.sub(r"<[^>]+>", "", text)).replace("\u200b", "").replace("\ufffd", "—")
    return between(text, start, end)


def build(source):
    capablanca = between(gutenberg(source / "pg33870.txt"), r"^PART I$")  # later prefaces are left out
    capablanca = re.sub(r"(?m)^(PART I+|CHAPTER [IVX]+)$\n+(^[A-Z ,:\-]+$)?", "", capablanca)
    carroll = between(gutenberg(source / "pg12.txt"), r"^CHAPTER I\.$")
    bird = between(gutenberg(source / "pg4902.txt"), r"^PREFACE\n\nThis little work")

    books = [
        ("capablanca-fundamentals", "Chess Fundamentals", "J. R. Capablanca", 1921, "manual",
         split_at(capablanca, r"^(?P<title>(?:\d{1,2}\. [A-Z\"][^a-z\n]*(?:_v\._[^a-z\n]*)?|GAME \d{1,2}\.[^\n]*))$", "Part I")),
        ("carroll-looking-glass", "Through the Looking-Glass", "Lewis Carroll", 1871, "fiction",
         split_at(carroll, r"^(?P<title>CHAPTER [IVX]+\.\n[^\n]+)$", "Chapter I")),
        ("bird-history", "Chess History and Reminiscences", "H. E. Bird", 1893, "history",
         group(split_at(bird, r"^(?P<title>[A-Z][A-Z0-9 ,.'&\-:()]{5,60})$\n(?=\n)", "Preface"))),
        ("franklin-morals", "The Morals of Chess", "Benjamin Franklin", 1786, "essay",
         [{"title": "The Morals of Chess", "blocks": blocks(wikisource(
             source / "franklin.html", r"Playing at Chess, is", r"This work was published before"))}]),
        ("poe-maelzel", "Maelzel’s Chess-Player", "Edgar Allan Poe", 1836, "essay",
         [{"title": "Maelzel’s Chess-Player", "blocks": blocks(wikisource(
             source / "poe.html", r"Perhaps no exhibition", r"This work was published before"))}]),
        ("bierce-moxon", "Moxon’s Master", "Ambrose Bierce", 1899, "fiction",
         [{"title": "Moxon’s Master", "blocks": blocks(wikisource(
             source / "bierce.html", r"\"?ARE you serious", r"Authority control|This work was published before"))}]),
    ]

    OUT.mkdir(parents=True, exist_ok=True)
    index = []
    for book_id, title, author, year, kind, chapters in books:
        data = {"id": book_id, "title": title, "author": author, "year": year, "kind": kind,
                "language": "en", "chapters": chapters}
        write(book_id, data)
        index.append({key: data[key] for key in ("id", "title", "author", "year", "kind", "language")}
                     | {"chapters": len(chapters)})
    uk = {"id": "franklin-morals-uk", "title": FRANKLIN_UK_TITLE, "author": "Бенджамін Франклін",
          "year": 1786, "kind": "essay", "language": "uk",
          "chapters": [{"title": FRANKLIN_UK_TITLE, "blocks": blocks(FRANKLIN_UK)}]}
    write(uk["id"], uk)
    index.insert(0, {key: uk[key] for key in ("id", "title", "author", "year", "kind", "language")} | {"chapters": 1})
    write("index", index)
    for entry in index:
        data = json.loads((OUT / f"{entry['id']}.json").read_text(encoding="utf-8"))
        size = sum(len(b.get("p", b.get("pre", ""))) for c in data["chapters"] for b in c["blocks"])
        print(entry["id"], entry["chapters"], "chapters", size, "chars")


def group(chapters, size=9000):
    """Join short headed pieces so that a chapter is a comfortable read."""
    result = []
    for chapter in chapters:
        length = sum(len(b.get("p", b.get("pre", ""))) for b in chapter["blocks"])
        if result and result[-1][1] < size:
            result[-1][0]["blocks"] += [{"h": chapter["title"]}] + chapter["blocks"]
            result[-1][1] += length
        else:
            result.append([chapter, length])
    return [chapter for chapter, _ in result]


def write(name, data):
    (OUT / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")),
                                      encoding="utf-8")


if __name__ == "__main__":
    build(Path(sys.argv[1]))
