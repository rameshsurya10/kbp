"""Build Volume 2 of the large-print KJV Bible word search book (8.5x11 black-and-white paperback interior).

    python3 generate_book.py             # PDF + HTML into output/
    python3 generate_book.py --sample 2  # quick proof: only the first 2 puzzles of each part

Every grid comes from a fixed per-puzzle seed, so the book (and any sample) is reproducible.
Nothing is written unless every puzzle passes `verify()` (each word exactly once in all 8 directions,
allowed directions only, no blocked words in the filler) and every puzzle fits on its own page.
"""
from __future__ import annotations

import argparse
import random
import re
import subprocess
import sys
import time
from dataclasses import dataclass
from html import escape
from pathlib import Path

from data.blocklist import BLOCKLIST
from data.themes import THEMES, Theme
from tools.kjv import parse_reference
from tools.render import answer_grid, compass_svg, puzzle_grid
from tools.wordsearch import ALL_DIRS, GENTLE_DIRS, Dir, Puzzle, generate, hidden, verify

PROJECT_ROOT = Path(__file__).resolve().parent
KBP_FONTS = PROJECT_ROOT.parent.parent / "fonts"
OUT_DIR = PROJECT_ROOT / "output"
NAME = "BibleWS-Book2"
TITLE = "Large Print Bible Word Search for Adults, Volume 2"
SUBTITLE = "100 New KJV Puzzles from Genesis to Revelation, with Easy-to-Read Grids and Full Answers"
AUTHOR = "Grace Whitfield"                    # pen name confirmed by the user 2026-12-11
YEAR = 2027
LIST_PRICE = 19.99                             # user decided 2026-12-11
PRINT_FIXED, PRINT_PER_PAGE = 1.00, 0.017      # KDP black-and-white, large trim
ROYALTY_RATE = 0.60
SEED = 20270517

GRID_SIZE = 15
GRID_CELL = 28.0          # points per grid square on a puzzle page (15 x 28 = 420pt wide)
GRID_FONT = 22.0          # grid letters, points
WORD_FONT = 16.0          # word list, points
TITLE_FONT = 26.0         # puzzle title, points
WORD_COLUMNS = 3
ANSWER_CELL, ANSWER_FONT = 18.0, 16.0   # answer keys are large print too (KDP: 16pt+)
ANSWERS_PER_PAGE = 2


@dataclass(frozen=True)
class Part:
    number: int
    first: int            # index into THEMES
    last: int             # inclusive
    dirs: tuple[Dir, ...]
    blurb: str


def _span(first: int, last: int) -> str:
    """'Genesis to Isaiah.': the books a part's puzzles are drawn from, read off the themes themselves."""
    return f"{parse_reference(THEMES[first].reference)[0]} to {parse_reference(THEMES[last].reference)[0]}."


PARTS = {
    "Gentle": Part(1, 0, 49, GENTLE_DIRS,
                   "Words read forward only: left to right, top to bottom, or on a slant "
                   "going down or up to the right. " + _span(0, 49)),
    "Challenging": Part(2, 50, 99, ALL_DIRS,
                        "Words may run in any of the eight directions, including backward and upward. "
                        + _span(50, 99)),
}


def title_html() -> str:
    """The title page heading: the series name, then the volume on a line of its own (never a stray '2')."""
    name, _, volume = TITLE.partition(", Volume ")
    return escape(name) + (f"<span class='vol'>Volume {escape(volume)}</span>" if volume else "")


class BuildError(Exception):
    pass


# ------------------------------------------------------------ puzzles
def make_puzzles(sample: int | None = None) -> list[tuple[str, Theme, Puzzle]]:
    """Generate and verify the puzzles in book order; `sample` keeps only the first N of each part."""
    book = []
    for part, spec in PARTS.items():
        last = spec.last if sample is None else min(spec.last, spec.first + sample - 1)
        for idx in range(spec.first, last + 1):
            theme = THEMES[idx]
            words = [hidden(w) for w in theme.words]
            try:
                p = generate(words, GRID_SIZE, spec.dirs, random.Random(SEED + idx), BLOCKLIST)
            except ValueError as e:
                raise BuildError(f"{theme.title}: {e}") from e
            problems = verify(p, words, spec.dirs, BLOCKLIST)
            if problems:
                raise BuildError(f"{theme.title}: {'; '.join(problems)}")
            book.append((part, theme, p))
    return book


# ------------------------------------------------------------ HTML pieces
def _word_table(theme: Theme) -> str:
    """Alphabetical word list, filled down each column, with a tick box per word."""
    words = sorted(theme.words, key=hidden)
    rows = -(-len(words) // WORD_COLUMNS)
    cells = []
    for r in range(rows):
        tds = []
        for c in range(WORD_COLUMNS):
            i = c * rows + r
            tds.append(f"<td><span class='box'></span>{escape(words[i])}</td>" if i < len(words) else "<td></td>")
        cells.append("<tr>" + "".join(tds) + "</tr>")
    return f"<table class='words'>{''.join(cells)}</table>"


def puzzle_html(num: int, part: str, theme: Theme, p: Puzzle) -> str:
    return (f"<section class='puzzle'><div class='phead' id='p{num}'><span>Puzzle {num}</span>"
            f"<span>{part}</span></div><h2>{escape(theme.title)}</h2>"
            f"<p class='read'>Read: {escape(theme.reference)}</p>"
            f"<div class='gridwrap'>{puzzle_grid(p, GRID_CELL, GRID_FONT)}</div>"
            f"{_word_table(theme)}<span id='e{num}'></span></section>")


def section_page(part: str, first: int, last: int) -> str:
    spec = PARTS[part]
    return (f"<section class='secpage' id='part{spec.number}'><p class='partno'>Part {spec.number}</p>"
            f"<h1>{part} Puzzles</h1><p class='range'>Puzzles {first}–{last}</p>"
            f"<div class='seccompass'>{compass_svg(spec.dirs, size=150.0)}</div>"
            f"<p>{escape(spec.blurb)}</p></section>")


def how_to_html() -> str:
    return f"""
<section class="prose" id="howto">
<h1>How to Play</h1>
<p>Each puzzle hides a list of words from one story or passage of the King James Bible.
Find each word in the grid of letters, circle it, and check it off the list.</p>
<ul>
<li>Words run in a straight line, with no gaps and no bends.</li>
<li>A word shown with a space in the list is hidden without the space:
<b>HOLY GROUND</b> is hidden as <b>HOLYGROUND</b>.</li>
<li>Words may cross and share a letter.</li>
<li>Every word is hidden exactly once.</li>
</ul>
<div class="compasses">
<div><div class="ctitle">Part 1: Gentle</div>{compass_svg(GENTLE_DIRS, size=170.0)}
<p>Words read forward only: to the right, down, or on a slant to the right.</p></div>
<div><div class="ctitle">Part 2: Challenging</div>{compass_svg(ALL_DIRS, size=170.0)}
<p>Words may run in all eight directions, even backward.</p></div>
</div>
<p>Under each title you will find the chapter where the words come from, so you can read
the story in your own Bible. The answers begin on page <a class="pg" href="#answers"></a>.</p>
</section>"""


def contents_html(book: list[tuple[str, Theme, Puzzle]]) -> str:
    groups = []
    for part, spec in PARTS.items():
        items = "".join(f"<li><a href='#p{n}'><span class='n'>{n}</span>{escape(t.title)}</a></li>"
                        for n, (pt, t, _) in enumerate(book, 1) if pt == part)
        groups.append(f"<h3>Part {spec.number}: {part} Puzzles</h3><ul class='plist'>{items}</ul>")
    return f"""
<section class="toc"><h1>Contents</h1>
<ul class="main">
<li><a href="#howto">How to Play</a></li>
<li><a href="#part1">Part 1: Gentle Puzzles</a></li>
<li><a href="#part2">Part 2: Challenging Puzzles</a></li>
<li><a href="#answers">Answers</a></li>
</ul>
{''.join(groups)}
</section>"""


def front_matter() -> str:
    return f"""
<section class="titlepage"><h1>{title_html()}</h1>
<p class="sub">{escape(SUBTITLE)}</p><p class="author">{escape(AUTHOR)}</p></section>
<section class="copyright"><p><b>{escape(TITLE)}</b></p>
<p>Copyright © {YEAR} {escape(AUTHOR)}. All rights reserved.</p>
<p>No part of this book may be reproduced in any form without written permission from the author,
except for brief quotations in a review.</p>
<p>Puzzle words follow the wording of the King James Version, which is in the public domain in the
United States. Each puzzle lists the chapter its words come from; no verse text is reproduced.</p>
<p>Every puzzle was checked by computer: each listed word is hidden exactly once.</p></section>"""


def answers_html(book: list[tuple[str, Theme, Puzzle]]) -> str:
    pages = []
    for start in range(0, len(book), ANSWERS_PER_PAGE):
        cells = []
        for n in range(start + 1, min(start + ANSWERS_PER_PAGE, len(book)) + 1):
            _, theme, p = book[n - 1]
            cells.append(f"<td><div class='ans' id='a{n}'><h4>Puzzle {n} — {escape(theme.title)}</h4>"
                         f"{answer_grid(p, ANSWER_CELL, ANSWER_FONT)}</div></td>")
        cells += ["<td></td>"] * (ANSWERS_PER_PAGE - len(cells))
        head = "<h1 class='anshead' id='answers'>Answers</h1>" if start == 0 else ""
        rows = "".join(f"<tr>{c}</tr>" for c in cells)                 # one answer grid per row
        pages.append(f"<section class='anspage'>{head}<table class='ansgrid'>{rows}</table></section>")
    return "".join(pages)


def _font_css() -> str:
    faces = [("Playfair Display", "PlayfairDisplay.ttf", 400, "normal"),
             ("Playfair Display", "PlayfairDisplay-Italic.ttf", 400, "italic"),
             ("Montserrat", "Montserrat.ttf", 400, "normal"), ("Montserrat", "Montserrat-Medium.ttf", 500, "normal"),
             ("Montserrat", "Montserrat-Bold.ttf", 700, "normal"), ("Montserrat", "Montserrat-Black.ttf", 900, "normal")]
    missing = [fn for _, fn, _, _ in faces if not (KBP_FONTS / fn).exists()]
    if missing:
        raise BuildError(f"missing fonts in {KBP_FONTS}: {', '.join(missing)}")
    return "\n".join(f'@font-face {{ font-family: "{f}"; font-weight: {w}; font-style: {s}; '
                     f'src: url("{(KBP_FONTS / fn).as_uri()}"); }}' for f, fn, w, s in faces)


CSS = f"""
@page {{ size: 8.5in 11in; margin: 0.6in 0.5in 0.7in 0.75in;
  @bottom-center {{ content: counter(page); font: 16pt Montserrat; color: #333; }} }}
@page :left {{ margin: 0.6in 0.75in 0.7in 0.5in; }}
@page :blank {{ @bottom-center {{ content: none; }} }}
@page bare {{ @bottom-center {{ content: none; }} }}
body {{ font: 16pt/1.5 Montserrat, sans-serif; color: #000; }}
h1, h2 {{ font-family: "Playfair Display", serif; font-weight: normal; }}
h1 {{ font-size: 32pt; margin: 0 0 14pt; }}
section {{ break-before: page; }}
a {{ color: #000; text-decoration: none; }}
.titlepage {{ page: bare; text-align: center; padding-top: 2.6in; }}
.titlepage h1 {{ font-size: 44pt; line-height: 1.15; margin-bottom: 20pt; }}
.vol {{ display: block; font-size: 30pt; letter-spacing: 3pt; margin-top: 14pt; }}
.titlepage .sub {{ font-size: 17pt; margin: 0 0.4in; }}
.titlepage .author {{ margin-top: 1.8in; font-size: 16pt; letter-spacing: 3pt; text-transform: uppercase; }}
.copyright {{ page: bare; font-size: 16pt; line-height: 1.45; padding-top: 1.6in; }}
.toc h1 {{ margin-bottom: 6pt; }}
.toc ul {{ list-style: none; padding: 0; margin: 0; }}
.toc ul.main {{ font-size: 16pt; line-height: 1.8; margin-bottom: 10pt; }}
.toc h3 {{ font-size: 18pt; margin: 12pt 0 4pt; border-bottom: 1pt solid #000; break-after: avoid; }}
.toc ul.plist {{ font-size: 16pt; line-height: 1.5; }}   /* one column: 16pt titles wrapped in two */
.toc ul.plist li {{ break-inside: avoid; }}
.toc .n {{ display: inline-block; width: 34pt; font-weight: 700; }}
.toc a::after {{ content: leader('.') target-counter(attr(href), page); }}
.prose h1 {{ margin-bottom: 8pt; }}
.prose p, .prose li {{ font-size: 16pt; }}
.prose ul {{ padding-left: 18pt; margin: 6pt 0; }}
.prose li {{ margin-bottom: 4pt; }}
.pg::after {{ content: target-counter(attr(href), page); }}
.compasses {{ display: flex; justify-content: space-around; text-align: center; margin: 10pt 0; }}
.compasses > div {{ width: 46%; }}
.compasses p {{ font-size: 16pt; line-height: 1.35; margin: 4pt 0 0; }}
.ctitle {{ font-weight: 700; font-size: 17pt; margin-bottom: 4pt; }}
.secpage {{ break-before: right; page: bare; text-align: center; padding-top: 2.4in; }}
.secpage .partno {{ font-size: 18pt; letter-spacing: 6pt; text-transform: uppercase; margin: 0; }}
.secpage h1 {{ font-size: 48pt; margin: 4pt 0 6pt; }}
.secpage .range {{ font-size: 17pt; margin: 0 0 14pt; }}
.secpage p {{ margin: 12pt 0.7in 0; font-size: 16pt; }}
.phead {{ display: flex; justify-content: space-between; border-bottom: 1.5pt solid #000;
  font-size: 16pt; font-weight: 700; letter-spacing: 2pt; text-transform: uppercase; padding-bottom: 2pt; }}
.puzzle h2 {{ font-size: {TITLE_FONT}pt; line-height: 1.15; margin: 6pt 0 0; text-align: center; }}
.read {{ font-size: 16pt; font-style: italic; text-align: center; margin: 2pt 0 8pt; }}
.gridwrap {{ text-align: center; margin: 0 0 10pt; }}
table.words {{ width: 100%; border-collapse: collapse; font-size: {WORD_FONT}pt; font-weight: 500;
  letter-spacing: 0.5pt; }}
table.words td {{ width: {100 / WORD_COLUMNS:.2f}%; padding: 0.5pt 0 0.5pt 10pt; line-height: 1.32; white-space: nowrap; }}
.box {{ display: inline-block; width: 9pt; height: 9pt; border: 1pt solid #000; margin-right: 7pt;
  vertical-align: 1pt; }}
.anshead {{ font-size: 28pt; margin: 0 0 6pt; text-align: center; }}
table.ansgrid {{ width: 100%; border-collapse: collapse; }}
table.ansgrid td {{ width: 100%; vertical-align: top; text-align: center; padding: 6pt 0 10pt; }}
.ans h4 {{ font-size: 17pt; margin: 0 0 6pt; font-weight: 700; }}
"""


def check_layout(doc, count: int) -> None:
    """One puzzle per page with nothing spilling over, and every answer group on a single page."""
    where = {a: i + 1 for i, pg in enumerate(doc.pages) for a in pg.anchors}
    bad = []
    for n in range(1, count + 1):
        start, end = where.get(f"p{n}"), where.get(f"e{n}")
        if start is None or start != end or (n > 1 and start == where.get(f"p{n - 1}")):
            bad.append(f"puzzle {n} (pages {start}/{end})")
    for first in range(1, count + 1, ANSWERS_PER_PAGE):
        group = [where.get(f"a{n}") for n in range(first, min(first + ANSWERS_PER_PAGE, count + 1))]
        if None in group or len(set(group)) != 1:
            bad.append(f"answers {first}+ (pages {group})")
    if bad:
        raise BuildError("layout overflow: " + ", ".join(bad))


# ------------------------------------------------------------ build
def build(sample: int | None = None) -> dict[str, Path]:
    t0 = time.time()
    book = make_puzzles(sample)
    body = []
    for part in PARTS:
        nums = [n for n, (pt, *_) in enumerate(book, 1) if pt == part]
        body.append(section_page(part, nums[0], nums[-1]))
        body += [puzzle_html(n, part, book[n - 1][1], book[n - 1][2]) for n in nums]
    html = (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>{escape(TITLE)}</title>"
            f"<style>{_font_css()}{CSS}</style></head><body>{front_matter()}{contents_html(book)}{how_to_html()}"
            f"{''.join(body)}{answers_html(book)}</body></html>")
    OUT_DIR.mkdir(exist_ok=True)
    html_path = OUT_DIR / f"{NAME}-Interior.html"
    pdf_path = OUT_DIR / f"{NAME}-Interior.pdf"
    html_path.write_text(html, encoding="utf-8")
    from weasyprint import HTML
    doc = HTML(string=html, base_url=str(PROJECT_ROOT)).render()
    check_layout(doc, len(book))
    doc.write_pdf(pdf_path)
    print(f"  {len(book)} puzzles verified and rendered in {time.time() - t0:.0f}s")
    return {"html": html_path, "pdf": pdf_path}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sample", type=int, help="build a short proof with the first N puzzles of each part")
    a = ap.parse_args()
    try:
        res = build(a.sample)
    except BuildError as e:
        print(f"BUILD FAILED: {e}", file=sys.stderr)
        return 1
    for k, v in res.items():
        print(f"  {k}: {v}")
    info = subprocess.run(["pdfinfo", str(res["pdf"])], capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    cost = PRINT_FIXED + PRINT_PER_PAGE * pages
    print(f"  pages: {pages} · B&W 8.5x11 print ≈ ${cost:.2f} · "
          f"royalty at ${LIST_PRICE} ≈ ${ROYALTY_RATE * LIST_PRICE - cost:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
