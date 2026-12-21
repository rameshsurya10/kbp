from fractions import Fraction
from pathlib import Path

from tools.render import BAND_TEXT, fmt_qty, render_chapter, render_meal, render_mix
from tools.schema import load_recipes

FIX = Path(__file__).parent / "fixtures" / "mini.yaml"
BOOK = load_recipes([FIX])


def test_render_mixed_fraction():
    assert fmt_qty(Fraction(9, 4)) == "2 ¼"
    assert fmt_qty(Fraction(1, 3)) == "⅓"
    assert fmt_qty(Fraction(5, 1)) == "5"
    assert fmt_qty(Fraction(2, 3)) == "⅔"
    assert fmt_qty(Fraction(1, 5)) == "1/5"


def test_mix_has_all_sections():
    md = render_mix(BOOK.by_id("chicken-soup-base"), BOOK)   # a mix that a jar meal uses
    heads = ["### The Mix", "### Make the Mix", "### Storage", "**Label:**", "### To Make", "**Used in:**"]
    pos = [md.index(h) for h in heads]
    assert pos == sorted(pos)
    assert md.lstrip().startswith("::: {.recipe") and "## Golden Chicken Soup Base" in md


def test_used_in_lists_meals():
    md = render_mix(BOOK.by_id("chicken-soup-base"), BOOK)
    assert "Pennsylvania-Dutch-Style Chicken Corn Soup Jar" in md.split("**Used in:**")[1]


def test_unused_mix_says_so():
    md = render_mix(BOOK.by_id("biscuit"), BOOK)
    assert "**Used in:**" not in md or "Pennsylvania" not in md.split("**Used in:**")[1]


def test_band_text_exact():
    assert BAND_TEXT == {"short": "Best used within 1–3 months.",
                         "standard": "Best used within 6 months.",
                         "long": "Best used within 12 months when sealed."}
    assert "Best used within 6 months." in render_mix(BOOK.by_id("biscuit"), BOOK)


def test_anchor_present():
    assert "{.recipe #r-biscuit}" in render_mix(BOOK.by_id("biscuit"), BOOK)
    assert "#r-chicken-corn-soup" in render_meal(BOOK.by_id("chicken-corn-soup"), BOOK)


def test_mix_table_has_grams():
    md = render_mix(BOOK.by_id("biscuit"), BOOK)
    assert "| 8 cups | 1000 g | all-purpose flour |" in md
    assert "| ¼ cup | 55 g | baking powder |" in md


def test_meal_page_parts():
    md = render_meal(BOOK.by_id("chicken-corn-soup"), BOOK)
    for part in ["### Layer the Jar", "### To Cook: Stovetop", "### To Cook: Slow Cooker",
                 "(optional, add when cooking)", "**Label:**", "jars/chicken-corn-soup.svg",
                 "art/raw/jm-chicken-corn-soup.png"]:
        assert part in md, part


def test_mix_hero_image_only_when_art_exists(tmp_path):
    md = render_mix(BOOK.by_id("biscuit"), BOOK, art_dir=tmp_path)
    assert "mx-biscuit.png" not in md
    (tmp_path / "mx-biscuit.png").write_bytes(b"x")
    assert "mx-biscuit.png" in render_mix(BOOK.by_id("biscuit"), BOOK, art_dir=tmp_path)


def test_main_uses_the_built_books_art_dir(tmp_path):
    import shutil
    from tools import render
    (tmp_path / "recipes").mkdir()
    shutil.copy(FIX, tmp_path / "recipes" / "mini.yaml")
    (tmp_path / "art" / "raw").mkdir(parents=True)
    (tmp_path / "art" / "raw" / "mx-biscuit.png").write_bytes(b"x")
    render.main(tmp_path)
    assert "art/raw/mx-biscuit.png" in (tmp_path / "manuscript" / "33-baking-mixes.md").read_text(encoding="utf-8")


def test_chapter_starts_with_intro_and_lists_recipes():
    md = render_chapter("soup", BOOK, "# Soup, Stew & Chili Bases\n\nIntro text.")
    assert md.startswith("# Soup, Stew & Chili Bases")
    assert "Golden Chicken Soup Base" in md and "All-Purpose Biscuit" not in md


def test_count_unit_reads_naturally():
    from tools.render import fmt_amount
    from tools.schema import Ingredient
    assert f"{fmt_amount(Ingredient('large eggs', Fraction(2), 'count'))} large eggs" == "2 large eggs"


def test_jar_meal_art_key_drops_jar_suffix():
    from tools.render import meal_art_name
    assert meal_art_name("chicken-corn-soup-jar") == "jm-chicken-corn-soup.png"
    assert meal_art_name("chicken-corn-soup") == "jm-chicken-corn-soup.png"
