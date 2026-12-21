from pathlib import Path

import pytest

from tools.schema import SchemaError, load_recipes

FIX = Path(__file__).parent / "fixtures"
# key -> shelf-stable?
FOODS = {"rice_white": True, "black_beans_canned": True, "salt": True, "water": True, "green_onion": False}


def _write(tmp_path, text):
    p = tmp_path / "r.yaml"
    p.write_text(text, encoding="utf-8")
    return p


def _mod(tmp_path, old, new):
    t = (FIX / "mini.yaml").read_text()
    assert old in t
    return _write(tmp_path, t.replace(old, new))


def test_loads_fixture():
    r = load_recipes([FIX / "mini.yaml"], foods=FOODS)[0]
    assert r.id == "test-rice-beans" and r.serves == 2 and len(r.ingredients) == 5
    assert r.water_cups == 2 and r.main_staple == "beans"
    assert r.ingredients[4].fresh and not r.ingredients[0].fresh


def test_unknown_food_key_is_an_error(tmp_path):
    with pytest.raises(SchemaError, match="unicorn"):
        load_recipes([_mod(tmp_path, "food: rice_white", "food: unicorn")], foods=FOODS)


def test_duplicate_ids_and_names_are_errors(tmp_path):
    t = (FIX / "mini.yaml").read_text()
    with pytest.raises(SchemaError, match="duplicate"):
        load_recipes([_write(tmp_path, t + t)], foods=FOODS)


def test_bad_chapter_is_an_error(tmp_path):
    with pytest.raises(SchemaError, match="chapter"):
        load_recipes([_mod(tmp_path, "chapter: beans", "chapter: dessert")], foods=FOODS)


def test_unquoted_comma_in_item_is_caught(tmp_path):
    p = _mod(tmp_path, "item: long-grain white rice,", "item: long-grain white rice, rinsed,")
    with pytest.raises(SchemaError, match="unexpected keys"):
        load_recipes([p], foods=FOODS)


def test_perishable_core_ingredient_is_an_error(tmp_path):
    # the book's promise: everything except marked add-ins comes from the stockpile
    p = _mod(tmp_path, "food: green_onion, grams: 15, fresh: true}", "food: green_onion, grams: 15}")
    with pytest.raises(SchemaError, match="not shelf-stable"):
        load_recipes([p], foods=FOODS)


def test_water_cups_is_required_and_non_negative(tmp_path):
    with pytest.raises(SchemaError, match="water_cups"):
        load_recipes([_mod(tmp_path, "water_cups: 2", "water_cups: -1")], foods=FOODS)
    with pytest.raises(SchemaError, match="water_cups"):
        load_recipes([_mod(tmp_path, "  water_cups: 2\n", "")], foods=FOODS)


def test_home_canning_instructions_are_banned(tmp_path):
    p = _mod(tmp_path, "Stir in the beans.", "Process in a water bath canner for 10 minutes.")
    with pytest.raises(SchemaError, match="canning"):
        load_recipes([p], foods=FOODS)


def test_unknown_staple_is_an_error(tmp_path):
    with pytest.raises(SchemaError, match="main_staple"):
        load_recipes([_mod(tmp_path, "main_staple: beans", "main_staple: caviar")], foods=FOODS)


def test_no_cook_tag_requires_zero_cook_time(tmp_path):
    with pytest.raises(SchemaError, match="no-cook"):
        load_recipes([_mod(tmp_path, "tags: [one-pot]", "tags: [no-cook]")], foods=FOODS)


def test_low_water_tag_requires_little_water(tmp_path):
    with pytest.raises(SchemaError, match="low-water"):
        load_recipes([_mod(tmp_path, "tags: [one-pot]", "tags: [low-water]")], foods=FOODS)  # fixture uses 2 cups


def test_30_min_tag_requires_total_time_within_30(tmp_path):
    p = _mod(tmp_path, "tags: [one-pot]", "tags: [30-min]").read_text().replace("cook_min: 20", "cook_min: 40")
    with pytest.raises(SchemaError, match="30-min"):
        load_recipes([_write(tmp_path, p)], foods=FOODS)


def test_water_cups_must_match_the_water_in_the_ingredients(tmp_path):
    with pytest.raises(SchemaError, match="water_cups"):
        load_recipes([_mod(tmp_path, "qty: 2, unit: cup, item: water", "qty: 1.5, unit: cup, item: water")], foods=FOODS)


def test_water_in_tablespoons_counts_toward_water_cups(tmp_path):
    p = _mod(tmp_path, "qty: 2, unit: cup, item: water", "qty: 32, unit: tbsp, item: water")
    assert load_recipes([p], foods=FOODS)[0].water_cups == 2


def test_two_tablespoons_of_water_matches_either_rounding(tmp_path):
    for printed in ("0.12", "0.13"):
        p = _mod(tmp_path, "qty: 2, unit: cup, item: water", "qty: 2, unit: tbsp, item: water")
        p.write_text(p.read_text().replace("water_cups: 2", f"water_cups: {printed}"))
        assert load_recipes([p], foods=FOODS)[0].water_cups == float(printed)
