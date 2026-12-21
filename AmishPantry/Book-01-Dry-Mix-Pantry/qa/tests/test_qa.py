from pathlib import Path

from qa.claims import check_claims
from qa.counts import check_counts
from qa.spelling import check_spelling
from tools.schema import load_recipes

FIX = Path(__file__).resolve().parents[2] / "tests" / "fixtures" / "mini.yaml"


def book():
    return load_recipes([FIX])


def test_flags_160_recipes():
    probs = check_counts(book(), expect_mixes=2, expect_meals=1, texts={"listing": "Over 160 Recipes inside"})
    assert any("160 recipes" in p.lower() for p in probs)


def test_flags_wrong_counts():
    assert any("mixes" in p for p in check_counts(book(), expect_mixes=120, expect_meals=1))


def test_flags_kitchen_tested():
    assert check_claims("Every recipe is kitchen-tested.", "manuscript")
    assert check_claims("A foolproof method.", "listing")


def test_best_used_within_is_allowed():
    assert check_claims("Best used within 6 months.", "manuscript") == []
    assert check_claims("The best pantry book.", "listing")


def test_flags_shelf_years():
    assert check_claims("This mix will last for years on the shelf.", "manuscript")
    assert check_claims("Store it forever.", "manuscript")


def test_flags_amish_authorship():
    assert check_claims("As an Amish grandmother, I learned these recipes.", "manuscript")
    assert check_claims("Amish-style cooking, plain and thrifty.", "manuscript") == []


def test_flags_verify_and_todo():
    assert check_claims("[VERIFY] grams", "manuscript") and check_claims("TODO fix", "manuscript")


def test_flags_colour():
    assert check_spelling("A golden colour and rich flavour.") == ["colour", "flavour"]


def test_flags_duplicate_meal_uses():
    b = book()
    b.meals.append(b.meals[0].__class__(**{**b.meals[0].__dict__, "id": "dup", "name": "Dup"}))
    probs = check_counts(b, expect_mixes=2, expect_meals=2)
    assert any("same mixes" in p for p in probs)


def test_clean_fixture_passes():
    texts = {"listing": "The Amish-Style Dry Mix Pantry Cookbook: 2 Homemade Mixes & 1 Just-Add-Water Jar Meals"}
    assert check_counts(book(), expect_mixes=2, expect_meals=1, texts=texts, min_breakfast_non_oat=0) == []
    assert check_claims("Best used within 6 months. Keep cool and dry.", "manuscript") == []
    assert check_spelling("A golden color and rich flavor.") == []


def test_flags_raw_flour_uses():
    # FDA-FLOUR (research/FOOD-SAFETY-SOURCES.md): no raw/no-bake uses of flour mixes, no tasting the mix
    assert check_claims("Stir in chocolate chips for an edible cookie dough.", "manuscript")
    assert check_claims("A no-bake treat from the biscuit mix.", "manuscript")
    assert check_claims("Taste the mix and adjust the salt.", "manuscript")
    assert check_claims("Do not taste the mix before cooking.", "manuscript") == []


def test_art_check_uses_tracker_name_for_jar_suffix(tmp_path):
    b = book()
    b.meals[0].id = "chicken-corn-soup-jar"
    (tmp_path / "jm-chicken-corn-soup.png").write_bytes(b"x")
    probs = check_counts(b, expect_mixes=2, expect_meals=1, art_dir=tmp_path, min_breakfast_non_oat=0)
    assert not any("jm-" in p for p in probs)
