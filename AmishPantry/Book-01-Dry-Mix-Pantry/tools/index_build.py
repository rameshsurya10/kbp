"""Two-pass, page-numbered index + Mix-Finder page column (plan Task 7).

    python3 -m tools.index_build     # builds the PDF twice; fails loudly on any drift

Pass 1: run the tools, write the index with the FINAL line count and 000 pages, build.
Locate every recipe heading (it is the first text under the running header of its page).
Fill the index and finder, then pass 2 builds WITHOUT re-running the tools (that would
reset the finder to 000). Fails if the page count changes or a heading is not found
exactly once.
"""
from __future__ import annotations

import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import generate_book as gb
from tools.render import BOOK_DIR
from tools.schema import load_recipes

HEADER = "theamishstyledrymixpantrycookbook"


class IndexBuildError(Exception):
    pass


def norm(t: str) -> str:
    """Same idea as /build_toc.py norm(): ignore spacing, wraps, quotes and punctuation."""
    for a, b in [("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'),
                 ("—", "-"), ("–", "-"), (" ", " "), ("&", "and")]:
        t = t.replace(a, b)
    return re.sub(r"[^a-z0-9]", "", t.lower())


def _index_md(names: list[str], by_staple: dict[str, list[str]], pages: dict[str, int] | None) -> str:
    pg = (lambda n: str(pages[n])) if pages else (lambda n: "000")
    lines = ["# Index {.backmatter}", "", "## By Recipe", ""]
    lines += [f"- {n}, {pg(n)}" for n in sorted(names, key=str.lower)]
    lines += ["", "## By Main Ingredient", ""]
    for staple in sorted(by_staple, key=str.lower):
        lines.append(f"- **{staple.capitalize()}**")
        lines += [f"    - {n}, {pg(n)}" for n in sorted(by_staple[staple], key=str.lower)]
    return "\n".join(lines) + "\n"


def _pages_text(pdf: Path) -> list[str]:
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return txt.split("\f")


def is_recipe_heading(top: str, name: str) -> bool:
    """A recipe page starts with its name, then the meta line ("Makes …" for mixes,
    "Meal …" for jar meals). Label-sheet pages also start with a recipe name but not this."""
    n = norm(name)
    return top.startswith(n + "makes") or top.startswith(n + "meal")


def _locate(pdf: Path, names: list[str]) -> dict[str, int]:
    tops = []
    for page in _pages_text(pdf):
        lines = [l for l in page.splitlines() if l.strip()]
        top = norm(" ".join(lines[:4]))
        if top.startswith(HEADER):
            top = top[len(HEADER):]
        tops.append(top)
    found, errs = {}, []
    for n in names:
        hits = [i + 1 for i, top in enumerate(tops) if is_recipe_heading(top, n)]
        if len(hits) != 1:
            errs.append(f"'{n}' found as a page heading {len(hits)} times (pages {hits})")
        else:
            found[n] = hits[0]
    if errs:
        raise IndexBuildError("\n".join(errs))
    return found


def _page_count(pdf: Path) -> int:
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", info).group(1))


def _fill_finder(path: Path, pages: dict[str, int]) -> None:
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("| ") and line.rstrip().endswith("| 000 |"):
            name = line.split("|")[1].strip()
            line = line.rstrip()[: -len("000 |")] + f"{pages[name]} |"
        out.append(line)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def build_index(book_dir: Path = BOOK_DIR, order: list[str] | None = None) -> dict:
    book_dir = Path(book_dir)
    book = load_recipes(sorted((book_dir / "recipes").glob("*.yaml")))
    recs = [*book.mixes, *book.meals]
    names = [r.name for r in recs]
    by_staple = defaultdict(list)
    for r in recs:
        by_staple[r.main_staple].append(r.name)
    mdir = book_dir / "manuscript"
    mdir.mkdir(parents=True, exist_ok=True)
    index_path = mdir / "95-index.md"

    index_path.write_text(_index_md(names, by_staple, None), encoding="utf-8")
    pdf = gb.build(book_dir, formats={"pdf"}, order=order, run_tools=True)["pdf"]
    n1 = _page_count(pdf)
    pages = _locate(pdf, names)

    index_path.write_text(_index_md(names, by_staple, pages), encoding="utf-8")
    finder = mdir / "90-mix-finder.md"
    if finder.exists():
        _fill_finder(finder, pages)
    pdf = gb.build(book_dir, formats={"pdf"}, order=order, run_tools=False)["pdf"]
    n2 = _page_count(pdf)
    if n1 != n2:
        raise IndexBuildError(f"page count changed between passes: {n1} → {n2}")
    if _locate(pdf, names) != pages:
        raise IndexBuildError("recipe pages moved between passes")
    return {"pdf": pdf, "pages": pages, "pages_pass1": n1, "pages_pass2": n2}


def main() -> int:
    try:
        res = build_index()
    except (IndexBuildError, gb.BuildError) as e:
        print(f"INDEX FAILED: {e}", file=sys.stderr)
        return 1
    print(f"index: {len(res['pages'])} recipes located; {res['pages_pass2']} pages, stable across passes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
