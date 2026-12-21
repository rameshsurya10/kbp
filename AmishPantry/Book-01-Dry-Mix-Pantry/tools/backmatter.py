"""Back matter generated from the recipe data (spec §4): Mix-Finder table,
one-page shelf-life summary, ready-to-copy jar labels.

    python3 -m tools.backmatter     # writes manuscript/90-mix-finder.md, 91-shelf-life.md, 92-labels.md

The finder's Page column is written as "000" (fixed width); tools.index_build
fills in the real page numbers after the PDF is built.
"""
from __future__ import annotations

import sys
from pathlib import Path

from tools.labels import render_label_sheet
from tools.render import BAND_TEXT, BOOK_DIR
from tools.schema import RecipeBook, load_recipes

CHAPTER_RANK = {"baking": 1, "breakfast": 2, "soup": 3, "main": 4, "seasoning": 5, "drinks-desserts": 6}
CHAPTER_NAME = {"baking": "Baking", "breakfast": "Breakfast", "soup": "Soup & stew", "main": "Main dish",
                "seasoning": "Seasoning & gravy", "drinks-desserts": "Drinks & desserts"}
PAGE_PLACEHOLDER = "000"


def _ordered(book: RecipeBook):
    mixes = sorted(book.mixes, key=lambda m: (CHAPTER_RANK[m.chapter], m.name.lower()))
    meals = sorted(book.meals, key=lambda j: j.name.lower())
    return [*mixes, *meals]


def mix_finder(book: RecipeBook) -> str:
    rows = []
    for r in _ordered(book):
        if hasattr(r, "chapter"):
            kind, where = "Mix", CHAPTER_NAME[r.chapter]
        else:
            kind, where = "Jar meal", r.meal.capitalize()
        rows.append(f"| {r.name} | {kind} | {where} | {r.main_staple} | {r.shelf.capitalize()} | {PAGE_PLACEHOLDER} |")
    return ("# Mix-Finder Table {.backmatter}\n\nEvery mix and jar meal in the book, with what it is made from, "
            "how long it keeps and where to find it.\n\n"
            "| Recipe | Kind | Chapter / meal | Main staple | Shelf | Page |\n|:---|:---|:---|:---|:---|---:|\n"
            + "\n".join(rows) + "\n")


def shelf_summary(book: RecipeBook) -> str:
    out = ["# Shelf-Life at a Glance {.backmatter}\n",
           "Bands are conservative. Keep every mix sealed, cool, dry and dark, and write the date on the lid.\n"]
    for band in ("short", "standard", "long"):
        names = sorted(r.name for r in [*book.mixes, *book.meals] if r.shelf == band)
        if names:
            out.append(f"## {band.capitalize()}: {BAND_TEXT[band]}\n")
            out.append("\n".join(f"- {n}" for n in names) + "\n")
    return "\n".join(out)


def labels_page(book: RecipeBook) -> str:
    return ("# Ready-to-Copy Jar Labels {.backmatter}\n\nPhotocopy these pages, cut along the dashed lines "
            "and tape a label to each jar.\n\n" + render_label_sheet(_ordered(book)))


def main(book_dir: Path = BOOK_DIR) -> int:
    book = load_recipes(sorted((book_dir / "recipes").glob("*.yaml")))
    out = book_dir / "manuscript"
    out.mkdir(parents=True, exist_ok=True)
    (out / "90-mix-finder.md").write_text(mix_finder(book), encoding="utf-8")
    (out / "91-shelf-life.md").write_text(shelf_summary(book), encoding="utf-8")
    (out / "92-labels.md").write_text(labels_page(book), encoding="utf-8")
    print("wrote mix finder, shelf-life summary, labels")
    return 0


if __name__ == "__main__":
    sys.exit(main())
