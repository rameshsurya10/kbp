"""Back matter: "Recipes at a Glance" — every recipe with protein, calories and page.

The Page column is written as "000"; tools.index_build fills real page numbers on pass 2.
"""
from __future__ import annotations

import glob
from pathlib import Path

from tools.nutrition import load_nutrients, per_serving, rounded
from tools.schema import CHAPTERS, load_recipes

BOOK_DIR = Path(__file__).resolve().parent.parent
PAGE_PLACEHOLDER = "000"


def at_a_glance(recipes, nutrients) -> str:
    lines = ["# Recipes at a Glance {.backmatter}", "",
             "Every recipe in the book, sorted by protein per serving. Macros are per serving, calculated "
             "from USDA FoodData Central data for the listed ingredients.", "", "::: {.glance}",
             "| Recipe | Chapter | Protein | Calories | Page |", "|:---|:---|---:|---:|---:|"]
    rows = sorted(((rounded(per_serving(r, nutrients)), r) for r in recipes), key=lambda x: (-x[0]["protein"], x[1].name))
    for m, r in rows:
        lines.append(f"| {r.name} | {CHAPTERS[r.chapter]} | {m['protein']} g | {m['kcal']} | {PAGE_PLACEHOLDER} |")
    lines.append(":::")
    return "\n".join(lines) + "\n"


def main(book_dir: Path = BOOK_DIR) -> None:
    book_dir = Path(book_dir)
    recipes = load_recipes(sorted(glob.glob(str(book_dir / "recipes" / "*.yaml"))))
    nut = load_nutrients(book_dir / "data" / "nutrients.yaml")
    out = book_dir / "manuscript"
    out.mkdir(exist_ok=True)
    (out / "90-at-a-glance.md").write_text(at_a_glance(recipes, nut), encoding="utf-8")
    print("wrote recipes-at-a-glance")


if __name__ == "__main__":
    main()
