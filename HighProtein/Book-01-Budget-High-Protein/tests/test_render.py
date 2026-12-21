from pathlib import Path

from tools.nutrition import load_nutrients
from tools.render import fmt_qty, render_recipe
from tools.schema import load_recipes

FIX = Path(__file__).parent / "fixtures"


def _r():
    nut = load_nutrients(FIX / "nutrients.yaml")
    return load_recipes([FIX / "mini.yaml"], foods=set(nut) | {"spices"})[0], nut


def test_fmt_qty_uses_fraction_glyphs():
    assert fmt_qty("1 1/2") == "1 ½" and fmt_qty("1/3") == "⅓" and fmt_qty("4") == "4"


def test_page_shows_computed_macros(tmp_path):
    r, nut = _r()
    md = render_recipe(r, nut, art_dir=tmp_path)
    assert "## Test Egg Scramble" in md
    assert "19 g" in md and "protein" in md.lower()          # (200*12.6+113*10.5)/100/2 = 18.5 -> 19
    assert "Serves** 2" in md


def test_image_only_when_file_exists(tmp_path):
    r, nut = _r()
    assert "art/raw/r-test-eggs.png" not in render_recipe(r, nut, art_dir=tmp_path)
    (tmp_path / "r-test-eggs.png").write_bytes(b"x")
    assert "art/raw/r-test-eggs.png" in render_recipe(r, nut, art_dir=tmp_path)


def test_count_unit_prints_without_unit_word(tmp_path):
    r, nut = _r()
    assert "- 4 large eggs" in render_recipe(r, nut, art_dir=tmp_path)
