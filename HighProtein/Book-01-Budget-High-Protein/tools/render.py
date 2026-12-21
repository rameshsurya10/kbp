"""Render recipes/*.yaml into manuscript chapter pages with USDA-computed macros.

    python3 -m tools.render      # writes manuscript/3X-*.md (intros from prose/*-intro.md)
"""
from __future__ import annotations

import glob
from fractions import Fraction
from pathlib import Path

from tools.nutrition import load_nutrients, per_serving, rounded
from tools.schema import CHAPTERS, load_recipes

BOOK_DIR = Path(__file__).resolve().parent.parent
ART_DIR = BOOK_DIR / "art" / "raw"

GLYPH = {Fraction(1, 4): "¼", Fraction(1, 3): "⅓", Fraction(1, 2): "½", Fraction(2, 3): "⅔",
         Fraction(3, 4): "¾", Fraction(1, 8): "⅛"}
TAG_TEXT = {"meal-prep": "Meal prep", "freezer": "Freezer-friendly", "one-pan": "One pan",
            "sheet-pan": "Sheet pan", "slow-cooker": "Slow cooker", "no-cook": "No cook",
            "30-min": "30 minutes", "make-ahead": "Make ahead"}
PLURAL = {"cup": "cups", "can": "cans", "slice": "slices", "clove": "cloves"}

# chapter key -> (manuscript file, intro file)
CHAPTER_FILES = {
    "breakfast": ("33-breakfast.md", "03-breakfast-intro.md"),
    "bowls": ("34-bowls.md", "04-bowls-intro.md"),
    "chicken": ("35-chicken.md", "05-chicken-intro.md"),
    "beef": ("36-beef.md", "06-beef-intro.md"),
    "fish": ("37-fish.md", "07-fish-intro.md"),
    "meatless": ("38-meatless.md", "08-meatless-intro.md"),
    "slowsheet": ("39-slowsheet.md", "09-slowsheet-intro.md"),
    "snacks": ("40-snacks.md", "10-snacks-intro.md"),
}


def art_name(recipe_id: str) -> str:
    return f"r-{recipe_id}.png"


def fmt_qty(q) -> str:
    total = sum(Fraction(p) for p in str(q).split())
    whole, rest = divmod(total, 1)
    if not rest:
        return str(int(whole))
    f = GLYPH.get(Fraction(rest), f"{rest.numerator}/{rest.denominator}")
    return f"{int(whole)} {f}" if whole else f


def fmt_ingredient(i) -> str:
    q = fmt_qty(i.qty)
    if i.unit == "count":
        return f"{q} {i.item}"
    unit = i.unit
    if unit in PLURAL and sum(Fraction(p) for p in str(i.qty).split()) > 1:
        unit = PLURAL[unit]
    return f"{q} {unit} {i.item}"


def _box(cls: str, body: str) -> str:
    return f"::: {{.{cls}}}\n{body}\n:::\n"


def render_recipe(r, nutrients: dict, art_dir: Path = ART_DIR) -> str:
    m = rounded(per_serving(r, nutrients))
    meta = [f"**Serves** {r.serves}", f"**Prep** {r.prep_min} min", f"**Cook** {r.cook_min} min"]
    tags = " · ".join(TAG_TEXT[t] for t in r.tags)
    macro = (f"[{m['protein']} g]{{.big}}\n\n[protein per serving]{{.biglabel}}\n\n"
             f"| | |\n|:--|--:|\n| Calories | {m['kcal']} |\n| Carbohydrate | {m['carbs']} g |\n"
             f"| Fat | {m['fat']} g |\n| Fiber | {m['fiber']} g |\n")
    parts = [f"::: {{.recipe #r-{r.id}}}", f"## {r.name}\n",
             _box("recipe-meta", " · ".join(meta) + (f" · {tags}" if tags else ""))]
    if (Path(art_dir) / art_name(r.id)).exists():
        parts.append(_box("hero", f"![](art/raw/{art_name(r.id)}){{width=100% fig-alt=\"{r.name}\"}}"))
    parts += [
        _box("intro", r.intro),
        "::: {.cols}\n:::: {.col-main}",
        "### Ingredients\n",
        "\n".join(f"- {fmt_ingredient(i)}" for i in r.ingredients) + "\n",
        "### Steps\n",
        "\n".join(f"{n}. {s}" for n, s in enumerate(r.steps, 1)) + "\n",
        "::::\n:::: {.col-side}",
        _box("macros", "#### Per Serving\n\n" + macro),
    ]
    if r.tip:
        parts.append(_box("tip", f"**Tip:** {r.tip}"))
    parts += ["::::\n:::", ":::\n"]
    return "\n".join(parts)


def render_chapter(key: str, recipes: list, nutrients: dict, intro_md: str, art_dir: Path = ART_DIR) -> str:
    head = intro_md.strip() if intro_md.strip() else f"# {CHAPTERS[key]}"
    return head + "\n\n" + "\n".join(render_recipe(r, nutrients, art_dir) for r in recipes if r.chapter == key)


def main(book_dir: Path = BOOK_DIR) -> None:
    book_dir = Path(book_dir)
    recipes = load_recipes(sorted(glob.glob(str(book_dir / "recipes" / "*.yaml"))))
    nut = load_nutrients(book_dir / "data" / "nutrients.yaml")
    out = book_dir / "manuscript"
    out.mkdir(exist_ok=True)
    for key, (fname, intro) in CHAPTER_FILES.items():
        ip = book_dir / "prose" / intro
        text = render_chapter(key, recipes, nut, ip.read_text(encoding="utf-8") if ip.exists() else "",
                              book_dir / "art" / "raw")
        (out / fname).write_text(text, encoding="utf-8")
    print(f"rendered {len(recipes)} recipes into {len(CHAPTER_FILES)} chapters")


if __name__ == "__main__":
    main()
