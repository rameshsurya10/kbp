from fractions import Fraction
from pathlib import Path

import pytest
import yaml

from tools.schema import SchemaError, load_recipes, parse_qty

FIX = Path(__file__).parent / "fixtures" / "mini.yaml"


def _write(tmp_path, records):
    p = tmp_path / "r.yaml"
    p.write_text(yaml.safe_dump(records, allow_unicode=True), encoding="utf-8")
    return p


def _base():
    return yaml.safe_load(FIX.read_text(encoding="utf-8"))


def test_loads_fixture():
    book = load_recipes([FIX])
    assert len(book.mixes) == 2
    assert len(book.meals) == 1
    assert book.by_id("biscuit").name == "All-Purpose Biscuit & Baking Mix"


def test_qty_parses_mixed_fraction():
    assert parse_qty("2 1/4") == Fraction(9, 4)
    assert parse_qty("1/3") == Fraction(1, 3)
    assert parse_qty(2.25) == Fraction(9, 4)
    assert parse_qty(8) == Fraction(8)


def test_missing_grams_rejected(tmp_path):
    recs = _base()
    del recs[0]["ingredients"][0]["grams"]
    with pytest.raises(SchemaError, match="biscuit"):
        load_recipes([_write(tmp_path, recs)])


def test_jar_meal_unknown_mix(tmp_path):
    recs = _base()
    recs[2]["uses"] = ["no-such-mix"]
    with pytest.raises(SchemaError) as e:
        load_recipes([_write(tmp_path, recs)])
    assert "chicken-corn-soup" in str(e.value) and "no-such-mix" in str(e.value)


def test_duplicate_id_rejected(tmp_path):
    recs = _base()
    recs[1]["id"] = "biscuit"
    with pytest.raises(SchemaError, match="duplicate"):
        load_recipes([_write(tmp_path, recs)])


@pytest.mark.parametrize("item", ["freeze-dried chicken", "instant refried beans", "beef jerky"])
def test_banned_ingredient_rejected(tmp_path, item):
    recs = _base()
    recs[0]["ingredients"][0]["item"] = item
    with pytest.raises(SchemaError, match="banned"):
        load_recipes([_write(tmp_path, recs)])


def test_banned_ingredient_in_jar_layer_rejected(tmp_path):
    recs = _base()
    recs[2]["layers"][1]["item"] = "freeze-dried corn"
    with pytest.raises(SchemaError, match="banned"):
        load_recipes([_write(tmp_path, recs)])


def test_brand_name_rejected(tmp_path):
    recs = _base()
    recs[0]["ingredients"][0]["item"] = "Bisquick"
    with pytest.raises(SchemaError, match="brand"):
        load_recipes([_write(tmp_path, recs)])


@pytest.mark.parametrize("item", ["vegetable shortening", "whole wheat flour", "chopped pecans", "cheddar cheese powder"])
@pytest.mark.parametrize("band", ["standard", "long"])
def test_fat_forces_short_band(tmp_path, item, band):
    recs = _base()
    recs[0]["ingredients"].append({"item": item, "qty": 1, "unit": "cup", "grams": 100})
    recs[0]["shelf"] = band
    with pytest.raises(SchemaError, match="short"):
        load_recipes([_write(tmp_path, recs)])


def test_fat_with_short_band_ok(tmp_path):
    recs = _base()
    recs[0]["ingredients"].append({"item": "vegetable shortening", "qty": 1, "unit": "cup", "grams": 190})
    recs[0]["shelf"] = "short"
    assert load_recipes([_write(tmp_path, recs)]).by_id("biscuit").shelf == "short"


def test_bad_enum_rejected(tmp_path):
    recs = _base()
    recs[0]["chapter"] = "snacks"
    with pytest.raises(SchemaError, match="chapter"):
        load_recipes([_write(tmp_path, recs)])


def test_all_problems_reported_together(tmp_path):
    recs = _base()
    recs[0]["chapter"] = "snacks"
    recs[2]["uses"] = ["no-such-mix"]
    with pytest.raises(SchemaError) as e:
        load_recipes([_write(tmp_path, recs)])
    assert "chapter" in str(e.value) and "no-such-mix" in str(e.value)
