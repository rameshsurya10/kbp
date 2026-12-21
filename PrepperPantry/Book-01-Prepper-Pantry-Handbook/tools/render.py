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

GLYPH = {Fraction(1, 4): "¼", Fraction(1, 3): "⅓", Fraction(1, 2): "½", Fraction(2, 3): "⅔",
         Fraction(3, 4): "¾", Fraction(1, 8): "⅛"}
TAG_TEXT = {"one-pot": "One pot", "no-cook": "No cook", "30-min": "30 minutes", "oven": "Oven",
            "make-ahead": "Make ahead", "low-water": "Low water"}
PLURAL = {"cup": "cups", "can": "cans", "slice": "slices", "clove": "cloves"}

# chapter key -> (manuscript file, intro file)
CHAPTER_FILES = {
    "breakfast": ("33-breakfast.md", "13-breakfast-intro.md"),
    "soups": ("34-soups.md", "14-soups-intro.md"),
    "grains": ("35-grains.md", "15-grains-intro.md"),
    "beans": ("36-beans.md", "16-beans-intro.md"),
    "canned": ("37-canned.md", "17-canned-intro.md"),
    "pasta": ("38-pasta.md", "18-pasta-intro.md"),
    "breads": ("39-breads.md", "19-breads-intro.md"),
    "sides": ("40-sides.md", "20-sides-intro.md"),
}


def fmt_qty(q) -> str:
    total = sum(Fraction(p) for p in str(q).split())
    whole, rest = divmod(total, 1)
    if not rest:
        return str(int(whole))
    f = GLYPH.get(Fraction(rest), f"{rest.numerator}/{rest.denominator}")
    return f"{int(whole)} {f}" if whole else f


TBSP_PER_CUP = 16
CUP_FRACTIONS = {0.25: "¼", 1 / 3: "⅓", 0.5: "½", 2 / 3: "⅔", 0.75: "¾"}


def _tbsp(cups: float) -> str:
    half_tbsp = round(cups * TBSP_PER_CUP * 2) / 2
    whole = int(half_tbsp)
    return f"{whole if whole else ''}{'½' if half_tbsp - whole else ''} tbsp"


def fmt_water(cups: float) -> str:
    """Water in measures a cook can pour: tbsp under ¼ cup, common cup fractions, or cups + tbsp."""
    if cups <= 0:
        return "none"
    whole, frac = int(cups), cups - int(cups)
    if frac * TBSP_PER_CUP < 0.5:                      # within half a tablespoon of whole cups
        return f"{whole} {'cup' if whole == 1 else 'cups'}"
    near = min(CUP_FRACTIONS, key=lambda f: abs(f - frac))
    if abs(near - frac) * TBSP_PER_CUP < 0.25 and (whole or near >= 1 / 3):
        return f"{whole or ''}{CUP_FRACTIONS[near]} {'cups' if whole else 'cup'}"
    if not whole:
        return _tbsp(frac)
    return f"{whole} {'cup' if whole == 1 else 'cups'} + {_tbsp(frac)}"


def fmt_ingredient(i) -> str:
    q = fmt_qty(i.qty)
    if i.unit == "count":
        text = f"{q} {i.item}"
    else:
        unit = i.unit
        if unit in PLURAL and sum(Fraction(p) for p in str(i.qty).split()) > 1:
            unit = PLURAL[unit]
        text = f"{q} {unit} {i.item}"
    return text + (" *(if you have it)*" if i.fresh else "")


def _box(cls: str, body: str) -> str:
    return f"::: {{.{cls}}}\n{body}\n:::\n"


def render_recipe(r, nutrients: dict) -> str:
    m = rounded(per_serving(r, nutrients))
    meta = [f"**Serves** {r.serves}", f"**Prep** {r.prep_min} min", f"**Cook** {r.cook_min} min",
            f"**Water** {fmt_water(r.water_cups)}"]
    tags = " · ".join(TAG_TEXT[t] for t in r.tags)
    macro = (f"[{m['protein']} g]{{.big}}\n\n[protein per serving]{{.biglabel}}\n\n"
             f"| | |\n|:--|--:|\n| Calories | {m['kcal']} |\n| Carbohydrate | {m['carbs']} g |\n"
             f"| Fat | {m['fat']} g |\n| Fiber | {m['fiber']} g |\n")
    parts = [f"::: {{.recipe #r-{r.id}}}", f"## {r.name}\n",
             _box("recipe-meta", " · ".join(meta) + (f" · {tags}" if tags else ""))]
    parts += [
        _box("intro", r.intro),
        "::: {.cols}\n:::: {.col-main}",
        "### Ingredients\n",
        "\n".join(f"- {fmt_ingredient(i)}" for i in r.ingredients) + "\n",
        "### Steps\n",
        "\n".join(f"{n}. {s}" for n, s in enumerate(r.steps, 1)) + "\n",
        "::::\n:::: {.col-side}",
        _box("macros", "#### Per Serving\n\n" + macro
             + ("\n[Without the optional add-ins.]{.note}\n" if any(i.fresh for i in r.ingredients) else "")),
    ]
    if r.tip:
        parts.append(_box("tip", f"**Tip:** {r.tip}"))
    parts += ["::::\n:::", ":::\n"]
    return "\n".join(parts)


def render_chapter(key: str, recipes: list, nutrients: dict, intro_md: str) -> str:
    head = intro_md.strip() if intro_md.strip() else f"# {CHAPTERS[key]}"
    return head + "\n\n" + "\n".join(render_recipe(r, nutrients) for r in recipes if r.chapter == key)


def main(book_dir: Path = BOOK_DIR) -> None:
    book_dir = Path(book_dir)
    recipes = load_recipes(sorted(glob.glob(str(book_dir / "recipes" / "*.yaml"))))
    nut = load_nutrients(book_dir / "data" / "nutrients.yaml")
    out = book_dir / "manuscript"
    out.mkdir(exist_ok=True)
    for key, (fname, intro) in CHAPTER_FILES.items():
        ip = book_dir / "prose" / intro
        text = render_chapter(key, recipes, nut, ip.read_text(encoding="utf-8") if ip.exists() else "")
        (out / fname).write_text(text, encoding="utf-8")
    print(f"rendered {len(recipes)} recipes into {len(CHAPTER_FILES)} chapters")


if __name__ == "__main__":
    main()
