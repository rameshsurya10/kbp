from pathlib import Path

import pytest

from tools.nutrition import load_nutrients, per_serving
from tools.schema import load_recipes

FIX = Path(__file__).parent / "fixtures"
FOODS = {"rice_white": True, "black_beans_canned": True, "salt": True, "green_onion": False, "spices": True, "water": True}


def _r():
    nut = load_nutrients(FIX / "nutrients.yaml")
    return load_recipes([FIX / "mini.yaml"], foods=FOODS)[0], nut


def test_per_serving_math_excludes_optional_fresh_add_ins():
    r, nut = _r()
    m = per_serving(r, nut)
    # (185 g rice * 7.1 + 240 g beans * 6.0) / 100 / 2 ; the fresh green onion is not counted
    assert m["protein"] == pytest.approx((185 * 7.1 + 240 * 6.0) / 100 / 2, abs=0.05)
    assert m["kcal"] == pytest.approx((185 * 365 + 240 * 91) / 100 / 2, abs=0.5)


def test_spices_count_as_zero():
    r, nut = _r()
    r.ingredients[3].food = "spices"
    assert per_serving(r, nut)["protein"] > 0


def test_missing_nutrient_row_is_an_error():
    r, nut = _r()
    del nut["black_beans_canned"]
    with pytest.raises(KeyError, match="black_beans_canned"):
        per_serving(r, nut)
