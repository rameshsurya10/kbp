from fractions import Fraction

import pytest

from tools.ratio_check import check_recipe, load_rules
from tools.schema import Ingredient, JarMeal, Mix, ToMake


def ing(item, qty, unit, grams=1):
    return Ingredient(item=item, qty=Fraction(qty), unit=unit, grams=grams)


def mix(type_, ingredients):
    return Mix(id="t", name="T", chapter="baking", type=type_, yield_text="", ingredients=ingredients,
               steps=[], shelf="standard", container="jar",
               to_make=ToMake(add=[], steps=[], time="", serves=""), label="", main_staple="flour")


def meal(type_, layers, liquid):
    return JarMeal(id="m", name="M", meal="dinner", uses=[], layers=layers, cook_stovetop=[], cook_slow=[],
                   add_ins=[], shelf="standard", label="", main_staple="rice", type=type_, liquid=liquid)


@pytest.fixture(scope="module")
def rules():
    return load_rules()


def test_good_biscuit_passes(rules):
    m = mix("biscuit", [ing("all-purpose flour", 2, "cup"), ing("baking powder", 1, "tbsp"), ing("table salt", Fraction(1, 2), "tsp")])
    assert check_recipe(m, rules) == []


def test_low_leavening_flagged(rules):
    m = mix("biscuit", [ing("all-purpose flour", 2, "cup"), ing("baking powder", Fraction(1, 2), "tsp"), ing("table salt", Fraction(1, 2), "tsp")])
    problems = check_recipe(m, rules)
    assert len(problems) == 1 and "baking powder" in problems[0]


def test_converts_tbsp_to_tsp(rules):
    # 1 tbsp baking powder per 2 cups flour = 1.5 tsp/cup (inside 1–2.5). If tbsp were read as tsp it would be 0.5 → flagged.
    m = mix("pancake", [ing("all-purpose flour", 2, "cup"), ing("baking powder", 1, "tbsp"), ing("table salt", Fraction(1, 2), "tsp")])
    assert check_recipe(m, rules) == []


def test_rice_meal_water_ratio(rules):
    j = meal("rice-meal", [ing("long-grain white rice", 1, "cup")], ing("water", 4, "cup"))
    problems = check_recipe(j, rules)
    assert len(problems) == 1 and "water" in problems[0].lower()


def test_rice_meal_ok(rules):
    j = meal("rice-meal", [ing("long-grain white rice", 1, "cup")], ing("water", 2, "cup"))
    assert check_recipe(j, rules) == []


def test_pasta_meal_needs_enough_liquid(rules):
    # 2 cups elbow macaroni (~8 oz) with only 2 cups water: below 2 cups per 4 oz.
    j = meal("pasta-meal", [ing("elbow macaroni", 2, "cup")], ing("water", 2, "cup"))
    assert len(check_recipe(j, rules)) == 1


def test_unknown_type_flagged(rules):
    m = mix("moon-cake", [ing("all-purpose flour", 1, "cup")])
    problems = check_recipe(m, rules)
    assert problems and "no rule" in problems[0]


def test_meal_missing_liquid_flagged_when_rule_needs_it(rules):
    j = meal("rice-meal", [ing("long-grain white rice", 1, "cup")], None)
    assert any("liquid" in p for p in check_recipe(j, rules))


def test_every_rule_cites_a_source(rules):
    for t, r in rules.items():
        assert r.get("source"), f"rule {t} has no source"


def test_mix_named_layer_is_not_counted_as_grain(rules):
    # "Fried Rice Seasoning" is a mix layer, not rice: 1 cup rice + 4 cups water must still be flagged
    # real rice 1.5 c + 4 c water = 2.67 → too wet. Counting the ½ c seasoning as rice would hide it (2.0).
    j = meal("rice-meal", [ing("long-grain white rice", Fraction(3, 2), "cup"), ing("Fried Rice Seasoning", Fraction(1, 2), "cup")],
             ing("water", 4, "cup"))
    assert len(check_recipe(j, rules)) == 1


def test_kit_layer_is_not_counted_as_pasta(rules):
    # 1 c macaroni = 4 oz with 2.5 c water is fine; counting the 1 c kit as pasta (8 oz) would wrongly flag it.
    j = meal("pasta-meal", [ing("elbow macaroni", 1, "cup"), ing("Beefy Tomato Macaroni Skillet Kit", 1, "cup")],
             ing("water", Fraction(5, 2), "cup"))
    assert check_recipe(j, rules) == []


def test_rice_inside_a_mix_layer_is_counted(rules):
    from tools.ratio_check import check_book
    from tools.schema import RecipeBook
    rice_mix = mix("rice-mix", [ing("long-grain white rice", 2, "cup"), ing("chicken bouillon granules", Fraction(1, 2), "cup")])
    rice_mix.id, rice_mix.name, rice_mix.chapter = "pilaf", "Rice Pilaf Mix", "main"
    j = meal("rice-meal", [ing("Rice Pilaf Mix", Fraction(5, 2), "cup")], ing("water", 4, "cup"))
    j.uses = ["pilaf"]
    # 2.5 c of the mix holds 2 c rice → 4 c water = 2.0 per cup: fine
    assert check_book(RecipeBook(mixes=[rice_mix], meals=[j]), rules) == {}
    j.liquid = ing("water", 7, "cup")          # 3.5 per cup → too wet
    assert "m" in check_book(RecipeBook(mixes=[rice_mix], meals=[j]), rules)
