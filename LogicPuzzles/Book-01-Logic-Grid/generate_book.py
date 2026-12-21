"""Build the logic grid puzzle book (8.5x11 black-and-white paperback interior).

    python3 generate_book.py             # PDF + HTML into output/
    python3 generate_book.py --sample 2  # quick proof: only 2 puzzles per level

Every puzzle is generated from a fixed seed, so the book is reproducible. Before anything
is written, every puzzle must pass both quality gates:
  1. `deduce()` solves it with sound grid logic alone (no guessing), and
  2. `count_solutions()` (brute force, independent code) finds exactly one solution.
"""
from __future__ import annotations

import argparse
import random
import re
import subprocess
import sys
import time
from html import escape
from pathlib import Path

from tools.model import Less, Puzzle, Same, Diff, count_solutions, deduce, generate
from tools.render import Dressed, clue_text, dress, grid_svg, intro_text
from tools.themes import THEMES

PROJECT_ROOT = Path(__file__).resolve().parent
KBP_FONTS = PROJECT_ROOT.parent.parent / "fonts"
OUT_DIR = PROJECT_ROOT / "output"
NAME = "LogicGrid-Book1"
TITLE = "Logic Grid Puzzles for Adults"
SUBTITLE = "120 Original Brain Teasers from Easy to Expert, with a Step-by-Step Solving Guide and Full Answers"
AUTHOR = "Hollis Grant"                       # pen name: placeholder until the user confirms
YEAR = 2027
LIST_PRICE = 16.99
PRINT_FIXED, PRINT_PER_PAGE = 1.00, 0.017      # KDP black-and-white, large trim (memory: print cost)
SEED = 20261211
LEVELS = {                                     # level: (puzzle count, layout, most clues that fit the page)
    "Easy": (30, "single", 8),
    "Medium": (40, "single", 9),
    "Hard": (30, "spread", 17),
    "Expert": (20, "spread", 19),
}
LEVEL_BLURB = {
    "Easy": "Four people and three categories. A gentle start: learn the grid and the clue types.",
    "Medium": "Four people and four categories. More grid to fill and more ways for clues to connect.",
    "Hard": "Five people and four categories. Each puzzle has its own two-page spread: clues on the left, a large grid on the right.",
    "Expert": "Five people and five categories. The longest chains of reasoning in the book.",
}
GRID_WIDTH = {"Easy": 430.0, "Medium": 350.0, "Hard": 470.0, "Expert": 470.0}   # points
ANSWER_TABLE_ON_SINGLE = {"Easy"}         # Medium pages are too full for a second answer area


class BuildError(Exception):
    pass


# ------------------------------------------------------------ puzzles
def make_puzzles(per_level: dict[str, int]) -> list[tuple[str, Dressed]]:
    """Generate, verify and dress every puzzle; returns (level, dressed) in book order."""
    rng = random.Random(SEED)
    book: list[tuple[str, Dressed]] = []
    seen: set[tuple[str, ...]] = set()
    for level, count in per_level.items():
        themes = []
        batch: list[Dressed] = []
        while len(batch) < count:
            if not themes:
                themes = rng.sample(THEMES, len(THEMES))
            p = generate(level, rng)
            if len(p.clues) > LEVELS[level][2]:
                continue                       # would not fit its page
            if not deduce(p.n, p.m, p.clues).solved():
                raise BuildError(f"{level} puzzle not solvable by logic")
            if count_solutions(p.n, p.m, p.clues, limit=2) != 1:
                raise BuildError(f"{level} puzzle does not have exactly one solution")
            d = dress(p, themes.pop(), rng)
            key = tuple(clue_text(c, d) for c in p.clues)
            if key in seen:
                continue
            seen.add(key)
            batch.append(d)
        batch.sort(key=lambda d: (len(d.puzzle.clues), sum(isinstance(c, Less) for c in d.puzzle.clues)))
        book.extend((level, d) for d in batch)
    return book


def example_puzzle() -> Dressed:
    """The hand-built 3x3 walkthrough on the How to Solve pages."""
    theme = next(t for t in THEMES if t.key == "bake")
    pie, price = theme.attrs[0], theme.ordered
    # entities: Ann 0, Bob 1, Cal 2 | pies: apple 0, cherry 1, pecan 2 | prices: $4 0, $5 1, $6 2
    sol = {1: (1, 0, 2), 2: (2, 0, 1)}             # Ann cherry $6 · Bob apple $4 · Cal pecan $5
    clues = [Same((0, 2), (2, 1)), Less((1, 0), (0, 0), 2), Diff((0, 2), (1, 0)), Diff((0, 0), (1, 2))]
    p = Puzzle(3, 3, 2, sol, clues, "Example")
    if count_solutions(3, 3, clues) != 1 or not deduce(3, 3, clues).solved():
        raise BuildError("worked example is not a valid puzzle")
    labels = [["Ann", "Bob", "Cal"], ["apple", "cherry", "pecan"], ["$4", "$5", "$6"]]
    return Dressed(p, theme, [None, pie, price], labels, labels, [4, 5, 6])


# ------------------------------------------------------------ HTML pieces
def _clue_list(d: Dressed) -> str:
    return "<ol class='clues'>" + "".join(f"<li>{escape(clue_text(c, d))}</li>" for c in d.puzzle.clues) + "</ol>"


def _answer_table(d: Dressed, solved: bool = False) -> str:
    heads = "".join(f"<th>{escape(h)}</th>" for h in d.headers)
    rows = []
    for e, nm in enumerate(d.labels[0]):
        cells = [f"<td>{escape(nm)}</td>"]
        for c in range(1, d.puzzle.m):
            txt = d.labels[c][d.puzzle.solution[c][e]] if solved else ""
            cells.append(f"<td>{escape(txt)}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    cls = "solution" if solved else "answer"
    return f"<table class='{cls}'><tr>{heads}</tr>{''.join(rows)}</table>"


def puzzle_html(num: int, level: str, d: Dressed) -> str:
    layout = LEVELS[level][1]
    head = (f"<div class='phead'><span class='pnum' id='p{num}'>Puzzle {num}</span>"
            f"<span class='plevel'>{level}</span></div><h2>{escape(d.theme.title)}</h2>"
            f"<p class='intro'>{escape(intro_text(d))}</p>")
    grid = f"<div class='gridwrap' id='g{num}'>{grid_svg(d, width=GRID_WIDTH[level])}</div>"
    if layout == "single":
        table = _answer_table(d) if level in ANSWER_TABLE_ON_SINGLE else ""
        return (f"<section class='puzzle single'>{head}{_clue_list(d)}{grid}{table}"
                f"<span id='e{num}'></span></section>")
    return (f"<section class='puzzle left'>{head}{_clue_list(d)}</section>"
            f"<section class='puzzle right'><p class='gridnote'>Puzzle {num} grid</p>{grid}"
            f"<h3>Your answers</h3>{_answer_table(d)}<span id='e{num}'></span></section>")


def how_to_html() -> str:
    d = example_puzzle()
    c = [clue_text(cl, d) for cl in d.puzzle.clues]
    return f"""
<section class="prose" id="howto">
<h1>How to Solve a Logic Grid Puzzle</h1>
<p>Each puzzle describes a small group of people. Every person has exactly one item from each
category, and no two people share an item. Your job is to work out who has what, using only the clues.
Every puzzle in this book has exactly one answer, and every one can be solved by reasoning alone.
You never need to guess.</p>
<h3>The grid</h3>
<p>The grid compares every category with every other category. Each small square asks one question:
"Does this row go with this column?" Mark it with an <b>X</b> when the answer is no, and with a
<b>dot</b> when the answer is yes. Each row and each column inside a block has exactly one dot.
As soon as you place a dot, you can cross out the rest of its row and column in that block.</p>
<h3>Reading the clues</h3>
<ul>
<li><b>Direct clues</b> tell you a match ("Cal sold a pie for $5") or a non-match ("Ann did not bake the pecan pie").</li>
<li><b>Either/or clues</b> name two choices. Exactly one of them is right, and the two choices are always different people.</li>
<li><b>Comparison clues</b> ("sold a pie for less than") also tell you the two people are different.
The lower one cannot hold the top value, and the higher one cannot hold the bottom value.
When a clue says "exactly", the gap is fixed.</li>
<li><b>Linked clues.</b> Once you know a match, copy what you know across the grid. If Bob baked the apple
pie and Bob sold his pie for $4, then the apple pie sold for $4.</li>
</ul>
<h2>A worked example</h2>
<p>Three bakers, Ann, Bob and Cal, each baked one pie (apple, cherry or pecan) and sold it for $4, $5 or $6.</p>
<ol class="clues">{''.join(f'<li>{escape(x)}</li>' for x in c)}</ol>
<ol class="steps">
<li><b>Clue 1</b> is a direct match: put a dot at Cal / $5 and cross out the rest of that row and column.</li>
<li><b>Clue 2</b> says someone sold for less than Ann, so Ann did not sell for the lowest price, $4.
With $5 already taken by Cal, Ann sold for $6. That leaves $4 for Bob.</li>
<li><b>Clue 2 again:</b> the apple pie sold for less than Ann's pie, and Ann did not bake it. By <b>clue 3</b>,
Cal did not bake it either. So Bob baked the apple pie.</li>
<li><b>Clue 4:</b> Ann did not bake the pecan pie, and the apple pie is taken, so Ann baked the cherry pie
and Cal baked the pecan pie.</li>
<li>Fill in the last block by linking what you know: the cherry pie (Ann) sold for $6,
the apple pie (Bob) for $4, and the pecan pie (Cal) for $5.</li>
</ol>
<div class="example">{grid_svg(d, width=300.0, solved=True)}{_answer_table(d, solved=True)}</div>
<h3>Tips</h3>
<ul>
<li>Use a pencil. A small dot for "yes" and an X for "no" keeps the grid easy to read.</li>
<li>After every new dot, read through the clues again. A clue that told you nothing earlier often helps later.</li>
<li>If you get stuck, look for a row or column with only one empty square left. That square must be the dot.</li>
</ul>
</section>"""


def front_matter(sections: list[tuple[str, int, int]]) -> str:
    toc = "".join(f"<li><a href='#sec-{lv.lower()}'>{lv} puzzles</a> <span class='range'>({a}–{b})</span></li>"
                  for lv, a, b in sections)
    return f"""
<section class="titlepage"><h1>{escape(TITLE)}</h1><p class="sub">{escape(SUBTITLE)}</p>
<p class="author">{escape(AUTHOR)}</p></section>
<section class="copyright"><p>{escape(TITLE)}</p>
<p>Copyright © {YEAR} {escape(AUTHOR)}. All rights reserved.</p>
<p>No part of this book may be reproduced in any form without written permission from the author,
except for brief quotations in a review.</p>
<p>All puzzles in this book are original. Every puzzle was checked by computer to make sure it has
exactly one solution and can be solved by logic alone.</p>
<p>The people, places and events in the puzzles are fictional. Any resemblance to real persons is coincidental.</p></section>
<section class="toc"><h1>Contents</h1><ul>
<li><a href="#howto">How to Solve a Logic Grid Puzzle</a></li>{toc}<li><a href="#answers">Answers</a></li></ul></section>
{how_to_html()}"""


def section_page(level: str, first: int, last: int) -> str:
    return (f"<section class='secpage' id='sec-{level.lower()}'><h1>{level}</h1>"
            f"<p class='range'>Puzzles {first}–{last}</p><p>{escape(LEVEL_BLURB[level])}</p></section>")


def answers_html(book: list[tuple[str, Dressed]]) -> str:
    boxes = "".join(f"<div class='ans'><h4>Puzzle {i}</h4>{_answer_table(d, solved=True)}</div>"
                    for i, (_, d) in enumerate(book, 1))
    return f"<section class='answers' id='answers'><h1>Answers</h1><div class='anscols'>{boxes}</div></section>"


def _font_css() -> str:
    faces = [("Playfair Display", "PlayfairDisplay.ttf", "normal"),
             ("Montserrat", "Montserrat.ttf", "normal"), ("Montserrat", "Montserrat-Bold.ttf", "bold")]
    return "\n".join(f'@font-face {{ font-family: "{f}"; font-weight: {w}; src: url("{(KBP_FONTS / fn).as_uri()}"); }}'
                     for f, fn, w in faces if (KBP_FONTS / fn).exists())


CSS = """
@page { size: 8.5in 11in; margin: 0.6in 0.5in 0.7in 0.75in;
  @bottom-center { content: counter(page); font: 9pt Montserrat; color: #444; } }
@page :left { margin: 0.6in 0.75in 0.7in 0.5in; }
@page blank { @bottom-center { content: none; } }
body { font: 11pt/1.45 Montserrat, sans-serif; color: #111; }
h1, h2 { font-family: "Playfair Display", serif; font-weight: normal; }
h1 { font-size: 26pt; margin: 0 0 12pt; }
h2 { font-size: 17pt; margin: 2pt 0 4pt; }
h3 { font-size: 11.5pt; margin: 12pt 0 4pt; }
section { break-before: page; }
.titlepage { page: blank; text-align: center; padding-top: 2.6in; }
.titlepage h1 { font-size: 40pt; line-height: 1.15; }
.titlepage .sub { font-size: 13pt; margin: 0 0.5in; }
.titlepage .author { margin-top: 1.6in; font-size: 14pt; letter-spacing: 2pt; text-transform: uppercase; }
.copyright { page: blank; font-size: 9pt; padding-top: 6in; }
.toc ul { list-style: none; padding: 0; font-size: 13pt; line-height: 2.1; }
.toc a { color: #111; text-decoration: none; }
.toc a::after { content: leader('.') target-counter(attr(href), page); }
.secpage { break-before: right; page: blank; text-align: center; padding-top: 3in; }
.secpage h1 { font-size: 46pt; }
.secpage .range { font-size: 14pt; letter-spacing: 1pt; }
.secpage p { margin: 0 0.8in 8pt; }
.phead { display: flex; justify-content: space-between; border-bottom: 1.5pt solid #111;
  font-size: 9.5pt; letter-spacing: 1.5pt; text-transform: uppercase; padding-bottom: 2pt; }
.pnum { font-weight: bold; }
.intro { font-style: italic; margin: 0 0 6pt; }
ol.clues { margin: 0 0 8pt; padding-left: 20pt; }
ol.clues li { margin-bottom: 2.5pt; }
.gridwrap { text-align: center; margin: 6pt 0; }
.puzzle.left { break-before: left; }
.puzzle.right { break-before: right; }
.gridnote { text-align: right; font-size: 9pt; letter-spacing: 1.5pt; text-transform: uppercase; color: #444; }
.puzzle.right .gridwrap { margin-top: 0.15in; }
table.answer, table.solution { border-collapse: collapse; width: 100%; font-size: 9.5pt; }
table.answer td, table.answer th { border: 0.6pt solid #333; padding: 2pt 4pt; height: 16pt; }
table.answer th, table.solution th { background: #e8e8e8; text-align: left; }
table.answer td:first-child { font-weight: bold; width: 18%; }
.puzzle.left ol.clues { font-size: 11.5pt; line-height: 1.55; }
.puzzle.left ol.clues li { margin-bottom: 6pt; }
.prose ul, .prose ol { padding-left: 18pt; }
.prose li { margin-bottom: 4pt; }
.example { display: flex; gap: 18pt; align-items: center; margin: 8pt 0; }
.example table { width: 45%; }
table.solution td, table.solution th { border: 0.5pt solid #555; padding: 1.5pt 3pt; font-size: 8pt; }
.answers h1 { margin-bottom: 8pt; }
.anscols { column-count: 2; column-gap: 18pt; }
.ans { break-inside: avoid; margin-bottom: 10pt; }
.ans h4 { margin: 0 0 2pt; font-size: 9.5pt; }
.ans table.solution { font-size: 7.5pt; }
"""


def check_layout(doc, levels: list[str]) -> None:
    """Each puzzle must fill exactly its own page (single) or a left/right spread, with nothing spilling over."""
    where = {a: i + 1 for i, pg in enumerate(doc.pages) for a in pg.anchors}
    bad = []
    for num, level in enumerate(levels, 1):
        start, grid, end = where.get(f"p{num}"), where.get(f"g{num}"), where.get(f"e{num}")
        if LEVELS[level][1] == "single":
            ok = start == grid == end
        else:
            ok = start is not None and start % 2 == 0 and grid == end == start + 1
        if not ok:
            bad.append(f"{num} (pages {start}/{grid}/{end})")
    if bad:
        raise BuildError("layout overflow in puzzle(s): " + ", ".join(bad))


# ------------------------------------------------------------ build
def build(per_level: dict[str, int]) -> dict[str, Path]:
    t0 = time.time()
    book = make_puzzles(per_level)
    body, sections, num = [], [], 1
    for level in per_level:
        group = [d for lv, d in book if lv == level]
        sections.append((level, num, num + len(group) - 1))
        body.append(section_page(level, num, num + len(group) - 1))
        for d in group:
            body.append(puzzle_html(num, level, d))
            num += 1
    html = (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>{escape(TITLE)}</title>"
            f"<style>{_font_css()}{CSS}</style></head><body>{front_matter(sections)}{''.join(body)}"
            f"{answers_html(book)}</body></html>")
    OUT_DIR.mkdir(exist_ok=True)
    html_path = OUT_DIR / f"{NAME}-Interior.html"
    pdf_path = OUT_DIR / f"{NAME}-Interior.pdf"
    html_path.write_text(html, encoding="utf-8")
    from weasyprint import HTML
    doc = HTML(string=html, base_url=str(PROJECT_ROOT)).render()
    check_layout(doc, [lv for lv, _ in book])
    doc.write_pdf(pdf_path)
    print(f"  {len(book)} puzzles verified and rendered in {time.time() - t0:.0f}s")
    return {"html": html_path, "pdf": pdf_path}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sample", type=int, help="build a short proof with N puzzles per level")
    a = ap.parse_args()
    per_level = {lv: (a.sample or count) for lv, (count, *_) in LEVELS.items()}
    try:
        res = build(per_level)
    except BuildError as e:
        print(f"BUILD FAILED: {e}", file=sys.stderr)
        return 1
    for k, v in res.items():
        print(f"  {k}: {v}")
    info = subprocess.run(["pdfinfo", str(res["pdf"])], capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    cost = PRINT_FIXED + PRINT_PER_PAGE * pages
    print(f"  pages: {pages} · B&W 8.5x11 print ≈ ${cost:.2f} · royalty at ${LIST_PRICE} ≈ ${0.6 * LIST_PRICE - cost:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
