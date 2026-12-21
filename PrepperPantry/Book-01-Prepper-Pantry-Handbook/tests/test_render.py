import pytest
from pathlib import Path

from tools.nutrition import load_nutrients
from tools.render import fmt_water
from tools.render import fmt_qty, render_recipe
from tools.schema import load_recipes

FIX = Path(__file__).parent / "fixtures"
FOODS = {"rice_white": True, "black_beans_canned": True, "salt": True, "water": True, "green_onion": False}


def _r():
    nut = load_nutrients(FIX / "nutrients.yaml")
    return load_recipes([FIX / "mini.yaml"], foods=FOODS)[0], nut


def test_fmt_qty_uses_fraction_glyphs():
    assert fmt_qty("1 1/2") == "1 ½" and fmt_qty("1/3") == "⅓" and fmt_qty("4") == "4"


def test_page_shows_computed_macros_and_water():
    r, nut = _r()
    md = render_recipe(r, nut)
    assert "## Test Rice and Beans" in md
    assert "Serves** 2" in md and "**Water** 2 cups" in md
    assert "14 g" in md                       # (185*7.1 + 240*6.0)/100/2 = 13.8 -> 14 g protein


def test_fresh_add_in_is_marked_optional():
    r, nut = _r()
    assert "- 1 green onion *(if you have it)*" in render_recipe(r, nut)


def test_no_picture_on_recipe_pages():
    r, nut = _r()
    assert "art/raw" not in render_recipe(r, nut)



@pytest.mark.parametrize("cups, text", [
    (0, "none"), (0.125, "2 tbsp"), (0.16, "2½ tbsp"), (0.31, "5 tbsp"), (0.33, "⅓ cup"),
    (0.5, "½ cup"), (0.67, "⅔ cup"), (1, "1 cup"), (1.16, "1 cup + 2½ tbsp"),
    (1.25, "1¼ cups"), (4.25, "4¼ cups"), (14, "14 cups")])
def test_water_prints_as_kitchen_measures(cups, text):
    assert fmt_water(cups) == text
