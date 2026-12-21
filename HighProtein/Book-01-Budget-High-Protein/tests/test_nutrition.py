from pathlib import Path

import pytest

from tools.nutrition import load_nutrients, per_serving
from tools.schema import load_recipes

FIX = Path(__file__).parent / "fixtures"


def test_per_serving_math():
    nut = load_nutrients(FIX / "nutrients.yaml")
    r = load_recipes([FIX / "mini.yaml"], foods=set(nut) | {"spices"})[0]
    m = per_serving(r, nut)
    # (200 g egg * 12.6 + 113 g cottage * 10.5) / 100 / 2 servings
    assert m["protein"] == pytest.approx((200 * 12.6 + 113 * 10.5) / 100 / 2, abs=0.05)
    assert m["kcal"] == pytest.approx((200 * 143 + 113 * 81) / 100 / 2, abs=0.5)


def test_spices_count_as_zero():
    nut = load_nutrients(FIX / "nutrients.yaml")
    r = load_recipes([FIX / "mini.yaml"], foods=set(nut) | {"spices"})[0]
    r.ingredients[2].food = "spices"
    assert per_serving(r, nut)["protein"] > 0      # no KeyError for spices


def test_missing_nutrient_row_is_an_error():
    nut = load_nutrients(FIX / "nutrients.yaml")
    del nut["cottage_cheese_2"]
    r = load_recipes([FIX / "mini.yaml"], foods={"egg", "cottage_cheese_2", "salt"})[0]
    with pytest.raises(KeyError, match="cottage_cheese_2"):
        per_serving(r, nut)
