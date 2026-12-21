"""The cover promise, checked against the real recipe files and USDA data on every test run.

These stay red until the 100 recipes are written: they are the content gate, not unit tests.
"""
import glob
from collections import Counter
from pathlib import Path

import pytest

from tools.nutrition import load_nutrients, per_serving
from tools.schema import CHAPTERS, load_recipes

BOOK = Path(__file__).resolve().parent.parent
RECIPES = sorted(glob.glob(str(BOOK / "recipes" / "*.yaml")))


@pytest.fixture(scope="module")
def book():
    return load_recipes(RECIPES), load_nutrients()


def test_exactly_100_recipes(book):
    assert len(book[0]) == 100


def test_every_chapter_has_at_least_10_recipes(book):
    n = Counter(r.chapter for r in book[0])
    assert {c: n[c] for c in CHAPTERS if n[c] < 10} == {}


def test_every_food_key_has_usda_values(book):
    recipes, nut = book
    for r in recipes:
        per_serving(r, nut)          # raises KeyError on any missing nutrient row


KCAL_RANGE = (60, 1000)   # per serving; outside this a gram weight is almost certainly wrong


def test_per_serving_calories_are_plausible(book):
    recipes, nut = book
    lo, hi = KCAL_RANGE
    odd = {r.id: round(per_serving(r, nut)["kcal"]) for r in recipes
           if not lo <= per_serving(r, nut)["kcal"] <= hi}
    assert odd == {}


def test_recipe_text_has_no_banned_claims():
    from qa.claims import check_claims
    probs = []
    for f in RECIPES:
        probs += check_claims(Path(f).read_text(encoding="utf-8"), Path(f).name)
    assert probs == []
