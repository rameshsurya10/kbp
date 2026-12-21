import pytest

from tools.how_much import KCAL_PER_DAY, MIX, LB, table, table_md
from tools.nutrition import load_nutrients


def test_mix_shares_add_to_100_percent():
    assert sum(share for _, _, share in MIX) == pytest.approx(1.0)


def test_pounds_follow_from_usda_calories():
    nut = load_nutrients()
    rows = {r["key"]: r for r in table(nut)}
    rice = rows["white_rice_dry"]
    expected = 0.20 * KCAL_PER_DAY * 30 / (nut["white_rice_dry"]["kcal"] / 100) / LB
    assert rice["month_lb"] == pytest.approx(expected, rel=1e-6)
    assert rice["year_lb"] == pytest.approx(expected * 12, rel=1e-6)


def test_month_of_food_supplies_the_calorie_target():
    nut = load_nutrients()
    kcal = sum(r["month_lb"] * LB * nut[r["key"]]["kcal"] / 100 for r in table(nut))
    assert kcal == pytest.approx(KCAL_PER_DAY * 30, rel=1e-6)


def test_markdown_rounds_to_whole_pounds_and_shows_the_method():
    md = table_md(load_nutrients())
    assert "| White rice |" in md and "2,000 calories" in md and "USDA" in md


def test_printed_pounds_are_rounded_up():
    md = table_md(load_nutrients())
    assert "| Cooking oil | 7% | 1 lb |" not in md     # 0.95 lb/month must print as 1, 1.x as 2
    nut = load_nutrients()
    oil = {r["key"]: r for r in table(nut)}["vegetable_oil"]
    import math
    assert f"| {math.ceil(oil['month_lb'])} lb |" in md
