#!/usr/bin/env python3
"""fig_order_check.py -- figures are numbered by first appearance (CONVENTIONS section 7).

Phlebotomy numbered figures by drafting order and had to renumber 201
references at final QA (Phlebotomy ledger line 88). This book numbers F1, F2, ...
by the order in which each figure FIRST APPEARS in the book from the start,
and this gate runs after every chapter and at final QA.

Book order = manuscript files sorted by name (generate_book.py reads them the
same way), then line order. A figure's first appearance is the earlier of its
first prose reference ("Figure F3"; "Figures F3 and F4" counts both) and
its placement:

    ![Figure F3. Caption](../figures/src/f03-x.svg "Figure F3"){width=6.5in}

HTML comments never count. FAILS on:
  - first appearances out of order or with a gap (the k-th new figure must be Fk);
  - an .svg in the figures dir (default <manuscript>/../figures/src) that no
    placement uses (names starting "_" are ignored);
  - a placed figure with no prose reference anywhere (the text must point to it);
  - a prose reference to a figure that is never placed;
  - a placement whose image file does not exist; a figure placed twice.

Usage: python3 qa/fig_order_check.py [manuscript_dir] [--figures DIR]
Exit 0 = PASS, 1 = FAIL.
"""
import argparse
import re
import sys
from pathlib import Path

COMMENT = re.compile(r"<!--.*?-->", re.S)
PLACEMENT = re.compile(r"!\[\s*Figure\s+F(\d+)\b[^\]]*\]\(\s*([^)\s]+)[^)]*\)")
PROSE_REF = re.compile(r"\bFigures?\s+F\d+(?:\s*(?:,|and|or|to|through|–|-)\s*F\d+)*\b")
FIG_NUM = re.compile(r"F(\d+)")


def blank_comments(text: str) -> str:
    """Remove comments but keep line numbers."""
    return COMMENT.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def scan(mdir: Path):
    """Return (appearances, placements, prose) in book order.

    appearances: [(n, file, line)] every appearance (prose or placement)
    placements:  [(n, file, line, path)]
    prose:       [(n, file, line)]
    """
    appearances, placements, prose = [], [], []
    for p in sorted(mdir.glob("*.md")):
        for ln, line in enumerate(blank_comments(p.read_text(encoding="utf-8")).splitlines(), 1):
            spans = []
            for m in PLACEMENT.finditer(line):
                placements.append((int(m.group(1)), p.name, ln, m.group(2)))
                spans.append(m.span())
            events = [(m.start(), int(m.group(1)), "place") for m in PLACEMENT.finditer(line)]
            for m in PROSE_REF.finditer(line):
                if any(s <= m.start() < e for s, e in spans):
                    continue                   # alt text / title inside the placement itself
                for k in FIG_NUM.finditer(m.group(0)):
                    prose.append((int(k.group(1)), p.name, ln))
                    events.append((m.start() + k.start(), int(k.group(1)), "prose"))
            for _, n, _kind in sorted(events):
                appearances.append((n, p.name, ln))
    return appearances, placements, prose


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Figures numbered by first appearance.")
    ap.add_argument("manuscript", nargs="?", type=Path,
                    default=Path(__file__).resolve().parent.parent / "manuscript")
    ap.add_argument("--figures", type=Path, help="figure source dir (default <manuscript>/../figures/src)")
    ap.add_argument("--drafting", action="store_true",
                    help="book incomplete: allow numbering gaps and unplaced figure files "
                         "(chapters are drafted out of order); still fail out-of-order, "
                         "missing, double-placed and unreferenced figures")
    a = ap.parse_args(argv)
    mdir = a.manuscript
    fdir = a.figures or (mdir.parent / "figures" / "src")
    appearances, placements, prose = scan(mdir)
    fails = 0

    def fail(msg):
        nonlocal fails
        fails += 1
        print(msg)

    order = []
    for n, f, ln in appearances:
        if n not in order:
            order.append(n)
            if a.drafting:
                if len(order) > 1 and n < max(order[:-1]):
                    fail(f"ORDER {f}:{ln}: F{n} first appears after F{max(order[:-1])} "
                         f"(renumber by first appearance)")
            elif n != len(order):
                fail(f"ORDER {f}:{ln}: first appearance of F{n} is new figure #{len(order)} "
                     f"(should be F{len(order)}; renumber by first appearance)")

    placed: dict = {}
    used_files = set()
    for n, f, ln, path in placements:
        if n in placed:
            fail(f"F{n} placed twice: {placed[n][0]}:{placed[n][1]} and {f}:{ln}")
            continue
        placed[n] = (f, ln)
        target = (mdir / path).resolve()
        used_files.add(target)
        if not target.is_file():
            fail(f"{f}:{ln}: F{n} image file not found: {path}")

    referenced = {n for n, _, _ in prose}
    for n, (f, ln) in sorted(placed.items()):
        if n not in referenced:
            fail(f"{f}:{ln}: F{n} is placed but no prose sentence refers to it")
    for n in sorted(referenced - set(placed)):
        f, ln = next((f, ln) for m, f, ln in prose if m == n)
        fail(f"{f}:{ln}: Figure F{n} is referenced but never placed")

    if fdir.is_dir() and not a.drafting:
        for svg in sorted(fdir.glob("*.svg")):
            if not svg.name.startswith("_") and svg.resolve() not in used_files:
                fail(f"figure file {svg.name} is not placed in any chapter")

    print(f"fig_order_check: {len(order)} figure(s), {len(placed)} placed, "
          f"{len(prose)} prose reference(s); {fails} finding(s)   gate 0")
    print("RESULT: PASS" if fails == 0 else "RESULT: FAIL")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
