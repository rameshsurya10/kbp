"""Generate the Figure Credits section of manuscript/99-back-matter.md.

Reads figures/SOURCES.md (one row per figure file) and the image references in
manuscript/*.md, then rewrites the block between the FIGURE-CREDITS:BEGIN and
FIGURE-CREDITS:END markers in the back matter. Every figure used in the book is
listed in book order with its source; a Servier row marked modified gets
", modified". The verbatim Servier attribution sentence (CONVENTIONS.md 9a) is
printed once above the list. US spelling ("License") throughout.

Usage:
    python3 tools/build_figure_credits.py           # rewrite the block
    python3 tools/build_figure_credits.py --check   # exit 1 if the block is stale
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "figures" / "SOURCES.md"
MANUSCRIPT = ROOT / "manuscript"
BACK = MANUSCRIPT / "99-back-matter.md"
BEGIN = "<!-- FIGURE-CREDITS:BEGIN -->"
END = "<!-- FIGURE-CREDITS:END -->"
SERVIER_SENTENCE = (
    "Image(s) provided by Servier Medical Art (https://smart.servier.com), "
    "licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)."
)
IMG_RE = re.compile(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)|<img[^>]*src="([^"]+)"')
CHAPTER_RE = re.compile(r"^# Chapter (\d+)")
SUBHEAD_RE = re.compile(r"^###\s+(.*)")


def read_sources() -> dict[str, dict[str, str]]:
    rows = {}
    for line in SOURCES.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 6 or cells[0] in ("file", "") or set(cells[0]) <= {"-"}:
            continue
        name, book, _fig, _url, lic, modified = cells
        rows[name] = {"book": book, "license": lic, "modified": modified.lower().startswith("yes")}
    return rows


def figures_in_book_order() -> list[tuple[str, str]]:
    """Return (label, filename) for every image reference, in reading order."""
    out = []
    for md in sorted(MANUSCRIPT.glob("*.md")):
        chapter, subhead = None, None
        for line in md.read_text(encoding="utf-8").splitlines():
            m = CHAPTER_RE.match(line)
            if m:
                chapter = m.group(1)
            m = SUBHEAD_RE.match(line)
            if m:
                subhead = m.group(1).strip()
            for m in IMG_RE.finditer(line):
                alt, src, title, img = m.group(1), m.group(2), m.group(3), m.group(4)
                path = src or img
                name = Path(path).name
                if alt and re.match(r"Figure (?:F\d+|\d+\.\d+)\.", alt):
                    # Keep the credits page short: the figure number plus the
                    # caption without its parentheticals, cut at the first
                    # colon, semicolon or ", with" (where captions add detail).
                    # A plain comma is kept: list captions (F10) need it.
                    label = re.sub(r"\s*\([^)]*\)", "", alt)
                    label = re.split(r"[:;]|, with ", label, maxsplit=1)[0].rstrip(". ")
                    label = label.removeprefix("Figure ")   # column header already says Figure
                else:
                    where = f"Chapter {chapter}" if chapter else md.stem
                    label = f"{where}, {subhead}" if subhead else where
                out.append((label, name))
    return out


def source_text(row: dict[str, str]) -> str:
    if row["book"] == "Servier Medical Art":
        return "Servier Medical Art, CC BY 4.0" + (", modified" if row["modified"] else "")
    if row["book"] == "original":
        return "Original illustration by the author"
    raise ValueError(f"unexpected source {row['book']!r}")


def build_block() -> str:
    sources = read_sources()
    figs = figures_in_book_order()
    missing = [n for _, n in figs if n not in sources]
    if missing:
        raise SystemExit(f"not listed in SOURCES.md: {', '.join(missing)}")
    lines = [
        BEGIN,
        "",
        SERVIER_SENTENCE,
        "",
        "Each Servier Medical Art drawing used here was lifted from its slide deck as a "
        "separate object, resized and given titles and labels written by the author, "
        "which is why it is credited as modified. Every other figure is an original "
        "illustration made for this book.",
        "",
        "| Figure | Credit |",
        "|---|---|",
    ]
    for label, name in figs:
        label = label.replace("|", "/")
        lines.append(f"| {label} | {source_text(sources[name])} |")
    lines += ["", END]
    return "\n".join(lines)


def main() -> int:
    text = BACK.read_text(encoding="utf-8")
    start, stop = text.index(BEGIN), text.index(END) + len(END)
    new = text[:start] + build_block() + text[stop:]
    if "--check" in sys.argv:
        stale = new != text
        print("figure credits: STALE" if stale else "figure credits: up to date")
        return 1 if stale else 0
    BACK.write_text(new, encoding="utf-8")
    print(f"figure credits: wrote {len(figures_in_book_order())} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
