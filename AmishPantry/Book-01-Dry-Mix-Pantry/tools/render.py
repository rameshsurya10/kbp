"""Render recipe data to markdown pages (spec §4 recipe-page standard).

    python3 -m tools.render      # writes manuscript/33-…39-… from recipes/*.yaml + prose/*-intro.md
"""
from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

from tools.schema import Ingredient, JarMeal, Mix, RecipeBook, load_recipes

BOOK_DIR = Path(__file__).resolve().parent.parent
ART_DIR = BOOK_DIR / "art" / "raw"
JAR_DIR = "figures/jars"          # jar_svg_path() in tools/jar_diagram.py uses the same folder

BAND_TEXT = {"short": "Best used within 1–3 months.",
             "standard": "Best used within 6 months.",
             "long": "Best used within 12 months when sealed."}

GLYPH = {Fraction(1, 4): "¼", Fraction(1, 3): "⅓", Fraction(1, 2): "½", Fraction(2, 3): "⅔",
         Fraction(3, 4): "¾", Fraction(1, 8): "⅛", Fraction(3, 8): "⅜", Fraction(5, 8): "⅝",
         Fraction(7, 8): "⅞"}

# chapter key -> (manuscript file, intro file, heading used if the intro file is missing)
CHAPTER_FILES = [
    ("baking", "33-baking-mixes.md", "03-baking-intro.md", "Baking Mixes"),
    ("breakfast", "34-breakfast-mixes.md", "04-breakfast-intro.md", "Breakfast Mixes"),
    ("soup", "35-soup-bases.md", "05-soup-intro.md", "Soup, Stew & Chili Bases"),
    ("main", "36-main-dish-mixes.md", "06-main-intro.md", "Main-Dish Mixes"),
    ("seasoning", "37-seasonings-gravies.md", "07-seasoning-intro.md", "Seasonings, Gravies & Sauces"),
    ("drinks-desserts", "38-drinks-desserts.md", "08-drinks-desserts-intro.md", "Drinks & Desserts"),
    ("jar-meals", "39-jar-meals.md", "09-jar-meals-intro.md", "Just-Add-Water Jar Meals"),
]


def meal_art_name(meal_id: str) -> str:
    """ART-TRACKER file for a jar meal: ids carry a '-jar' suffix, tracker keys do not."""
    return f"jm-{meal_id.removesuffix('-jar')}.png"


def fmt_qty(q: Fraction) -> str:
    q = Fraction(q)
    whole, frac = divmod(q.numerator, q.denominator)
    rest = Fraction(frac, q.denominator)
    if not rest:
        return str(whole)
    f = GLYPH.get(rest, f"{rest.numerator}/{rest.denominator}")
    return f"{whole} {f}" if whole else f


def fmt_amount(i: Ingredient) -> str:
    if i.unit == "count":
        return fmt_qty(i.qty)
    unit = i.unit
    if unit == "cup" and i.qty > 1:
        unit = "cups"
    return f"{fmt_qty(i.qty)} {unit}"


def _steps(steps: list[str]) -> str:
    return "\n".join(f"{n}. {s}" for n, s in enumerate(steps, 1))


def _box(cls: str, body: str) -> str:
    return f"::: {{.{cls}}}\n{body}\n:::\n"


def render_mix(m: Mix, book: RecipeBook, art_dir: Path = ART_DIR) -> str:
    used = [j.name for j in book.meals if m.id in j.uses]
    hero = Path(art_dir) / f"mx-{m.id}.png"
    rows = "\n".join(f"| {fmt_amount(i)} | {i.grams} g | {i.item} |" for i in m.ingredients)
    add = " · ".join(f"{fmt_amount(i)} {i.item}" for i in m.to_make.add) or "nothing else"
    parts = [
        f"::: {{.recipe #r-{m.id}}}",
        f"## {m.name}\n",
        _box("recipe-meta", f"**Makes** {m.yield_text} · **Shelf** {m.shelf.capitalize()}"),
    ]
    if hero.exists():
        parts.append(_box("hero", f"![](art/raw/mx-{m.id}.png){{width=100% fig-alt=\"{m.name}\"}}"))
    parts += [
        "::: {.cols}\n:::: {.col-main}",
        "### The Mix\n",
        "| Amount | Grams | Ingredient |\n|---:|---:|:---|\n" + rows + "\n",
        "### Make the Mix\n",
        _steps(m.steps) + "\n",
        "::::\n:::: {.col-side}",
        "### Storage\n",
        _box("storage", f"**Container:** {m.container}. **{BAND_TEXT[m.shelf]}** Keep cool and dry."),
        _box("label-line", f"**Label:** {m.label} · Use by ________"),
        "::::\n:::",
        f"### To Make\n",
        _box("tomake", f"**You add:** {add}\n\n{_steps(m.to_make.steps)}\n\n"
                       f"**Time:** {m.to_make.time} · **Makes:** {m.to_make.serves}"),
    ]
    if used:
        parts.append(_box("usedin", "**Used in:** " + " · ".join(used)))
    parts.append(":::\n")
    return "\n".join(parts)


def render_meal(j: JarMeal, book: RecipeBook) -> str:
    """One page: [photo | jar diagram] / [layers | storage + label] / [stovetop | slow cooker] / add-ins."""
    rows = "\n".join(f"| {n} | {fmt_amount(i)} {i.item} |" for n, i in enumerate(j.layers, 1))
    uses = [book.by_id(u).name for u in j.uses]
    parts = [
        f"::: {{.recipe .jarmeal #r-{j.id}}}",
        f"## {j.name}\n",
        _box("recipe-meta", f"**Meal** {j.meal.capitalize()} · **Jar** 1 quart · **Shelf** {j.shelf.capitalize()}"),
        "::: {.cols .toprow}\n:::: {.col-main}",
        _box("hero", f"![](art/raw/{meal_art_name(j.id)}){{width=100% fig-alt=\"{j.name}\"}}"),
        "::::\n:::: {.col-side}",
        _box("jar-figure", f"![]({JAR_DIR}/{j.id}.svg){{width=100% fig-alt=\"Layer diagram for {j.name}\"}}"),
        "::::\n:::",
        "::: {.cols}\n:::: {.col-main}",
        "### Layer the Jar (bottom to top)\n",
        "| Layer | What goes in |\n|:---:|:---|\n" + rows + "\n",
        "::::\n:::: {.col-side}",
        _box("storage", f"**Storage:** {BAND_TEXT[j.shelf]} Keep the jar sealed, cool and dry."),
        _box("label-line", f"**Label:** {j.label} · Use by ________"),
        "::::\n:::",
        "::: {.cols .cook}\n:::: {.col-half}",
        "### To Cook: Stovetop\n",
        _box("tomake", _steps(j.cook_stovetop)),
        "::::\n:::: {.col-half}",
        "### To Cook: Slow Cooker\n",
        _box("tomake", _steps(j.cook_slow)),
        "::::\n:::",
    ]
    if j.add_ins:
        parts.append("**Add-ins (optional, add when cooking):** " + " · ".join(j.add_ins) + "\n")
    if uses:
        parts.append(_box("usedin", "**Made with:** " + " · ".join(uses)))
    parts.append(":::\n")
    return "\n".join(parts)


def render_chapter(chapter: str, book: RecipeBook, intro_md: str, art_dir: Path = ART_DIR) -> str:
    if chapter == "jar-meals":
        body = [render_meal(j, book) for j in book.meals]
    else:
        body = [render_mix(m, book, art_dir) for m in book.mixes if m.chapter == chapter]
    return intro_md.rstrip() + "\n\n" + "\n".join(body)


def main(book_dir: Path = BOOK_DIR, out: Path | None = None) -> int:
    book = load_recipes(sorted((book_dir / "recipes").glob("*.yaml")))
    out = out or book_dir / "manuscript"
    out.mkdir(parents=True, exist_ok=True)
    for key, fname, intro, heading in CHAPTER_FILES:
        ip = book_dir / "prose" / intro
        intro_md = ip.read_text(encoding="utf-8") if ip.exists() else f"# {heading}\n"
        (out / fname).write_text(render_chapter(key, book, intro_md, book_dir / "art" / "raw"), encoding="utf-8")
    print(f"rendered {len(book.mixes)} mixes and {len(book.meals)} jar meals into {len(CHAPTER_FILES)} chapters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
