"""The cover promise, checked against the real recipe files and USDA data on every test run."""
import glob
from pathlib import Path

import pytest

from tools.nutrition import MIN_PROTEIN, load_nutrients, per_serving
from tools.schema import load_recipes

BOOK = Path(__file__).resolve().parent.parent
RECIPES = sorted(glob.glob(str(BOOK / "recipes" / "*.yaml")))


@pytest.fixture(scope="module")
def book():
    return load_recipes(RECIPES), load_nutrients()


def test_exactly_100_recipes(book):
    assert len(book[0]) == 100


def test_every_recipe_meets_protein_promise(book):
    recipes, nut = book
    low = [(r.name, round(per_serving(r, nut)["protein"], 1)) for r in recipes if per_serving(r, nut)["protein"] < MIN_PROTEIN]
    assert low == []


def test_every_food_key_has_usda_values(book):
    recipes, nut = book
    for r in recipes:
        per_serving(r, nut)          # raises KeyError on any missing nutrient row
