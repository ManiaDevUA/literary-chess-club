"""Create release/source, release/build and the distribution ZIP from an explicit file list."""
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "literary-chess-club-1.0.0"
FILES = ["*.py", "*.md", "*.bat", "*.sh", "LICENSE", "requirements.txt", ".gitignore", ".gitattributes", "data/.keep",
         "engines/README.txt", "web/**/*", "tests/*.py", "tests/*.cjs", "tools/*.py", "docs/**/*"]
# The downloadable build leaves out development files.
BUILD_SKIP = ("tests/", "tools/", ".gitignore", ".gitattributes", "test.bat", "CONTRIBUTING.md", "docs/ITCH_IO.md")


def collect():
    return sorted({p for pattern in FILES for p in ROOT.glob(pattern)
                   if p.is_file() and "__pycache__" not in p.parts})


def main():
    release = ROOT / "release"
    shutil.rmtree(release, ignore_errors=True)
    for path in collect():
        rel = path.relative_to(ROOT).as_posix()
        targets = [release / "source" / rel]
        if not rel.startswith(BUILD_SKIP):
            targets.append(release / "build" / NAME / rel)
        for target in targets:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
    for doc in ("README.md", "FINAL_AUDIT_REPORT.md", "ASSET_LICENSES.md", "CONTENT_SOURCES.md", "CHANGELOG.md"):
        if (ROOT / doc).is_file():
            shutil.copy2(ROOT / doc, release / doc)
    with zipfile.ZipFile(release / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted((release / "build").rglob("*")):
            if path.is_file():
                info = zipfile.ZipInfo.from_file(path, path.relative_to(release / "build").as_posix())
                if path.suffix == ".sh":
                    info.external_attr = 0o100755 << 16
                archive.writestr(info, path.read_bytes(), zipfile.ZIP_DEFLATED)
    print("built", release / f"{NAME}.zip")


if __name__ == "__main__":
    main()
