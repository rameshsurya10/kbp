from pathlib import Path

import pytest

from tools.schema import SchemaError, load_recipes

FIX = Path(__file__).parent / "fixtures"
FOODS = {"egg", "cottage_cheese_2", "salt", "spices"}


def test_loads_fixture():
    book = load_recipes([FIX / "mini.yaml"], foods=FOODS)
    r = book[0]
    assert r.id == "test-eggs" and r.serves == 2 and len(r.ingredients) == 3
    assert r.ingredients[1].grams == 113


def _write(tmp_path, text):
    p = tmp_path / "r.yaml"
    p.write_text(text, encoding="utf-8")
    return p


def test_unknown_food_key_is_an_error(tmp_path):
    p = _write(tmp_path, (FIX / "mini.yaml").read_text().replace("food: egg,", "food: unicorn,"))
    with pytest.raises(SchemaError, match="unicorn"):
        load_recipes([p], foods=FOODS)


def test_duplicate_ids_and_names_are_errors(tmp_path):
    t = (FIX / "mini.yaml").read_text()
    p = _write(tmp_path, t + t)
    with pytest.raises(SchemaError, match="duplicate"):
        load_recipes([p], foods=FOODS)


def test_protein_powder_is_banned(tmp_path):
    p = _write(tmp_path, (FIX / "mini.yaml").read_text().replace("item: cottage cheese", "item: vanilla protein powder"))
    with pytest.raises(SchemaError, match="protein powder"):
        load_recipes([p], foods=FOODS)


def test_bad_chapter_is_an_error(tmp_path):
    p = _write(tmp_path, (FIX / "mini.yaml").read_text().replace("chapter: breakfast", "chapter: dessert"))
    with pytest.raises(SchemaError, match="chapter"):
        load_recipes([p], foods=FOODS)


def test_unquoted_comma_in_item_is_caught(tmp_path):
    # YAML flow maps split "olive oil, divided" into item + a stray `divided: null` key
    t = (FIX / "mini.yaml").read_text().replace("item: cottage cheese,", "item: cottage cheese, divided,")
    with pytest.raises(SchemaError, match="unexpected keys"):
        load_recipes([_write(tmp_path, t)], foods=FOODS)
