"""Recipe data model for The Budget High-Protein Cookbook.

load_recipes(paths, foods) reads recipes/*.yaml and raises ONE SchemaError listing every problem.
`foods` is the set of allowed ingredient keys (data/foods.yaml) so every ingredient can be costed
against USDA nutrient data.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

BOOK = Path(__file__).resolve().parent.parent

CHAPTERS = {
    "breakfast": "Breakfasts",
    "bowls": "Bowls, Salads & Lunch Boxes",
    "chicken": "Chicken & Turkey",
    "beef": "Beef & Pork",
    "fish": "Fish & Seafood",
    "meatless": "Beans, Lentils, Tofu & Eggs",
    "slowsheet": "Slow Cooker & Sheet Pan",
    "snacks": "Snacks & Sweet Treats",
}
PROTEINS = {"eggs", "dairy", "chicken", "turkey", "beef", "pork", "fish", "beans", "lentils", "tofu", "mixed"}
TAGS = {"meal-prep", "freezer", "one-pan", "sheet-pan", "slow-cooker", "no-cook", "30-min", "make-ahead"}
UNITS = {"cup", "tbsp", "tsp", "oz", "lb", "count", "pinch", "clove", "can", "slice"}
BANNED = re.compile(r"protein powder|whey|collagen peptides", re.I)


class SchemaError(Exception):
    pass


@dataclass
class Ingredient:
    qty: str
    unit: str
    item: str
    food: str
    grams: float


@dataclass
class Recipe:
    id: str
    name: str
    chapter: str
    serves: int
    prep_min: int
    cook_min: int
    main_protein: str
    intro: str
    ingredients: list[Ingredient]
    steps: list[str]
    tags: list[str] = field(default_factory=list)
    tip: str = ""


def load_foods(path: Path = BOOK / "data" / "foods.yaml") -> set[str]:
    return set(yaml.safe_load(Path(path).read_text(encoding="utf-8")))


def _recipe(raw: dict, foods: set[str], errs: list[str]) -> Recipe | None:
    rid = str(raw.get("id", "?"))
    need = ["id", "name", "chapter", "serves", "prep_min", "cook_min", "main_protein", "intro", "ingredients", "steps"]
    missing = [k for k in need if k not in raw]
    if missing:
        errs.append(f"{rid}: missing {missing}")
        return None
    if raw["chapter"] not in CHAPTERS:
        errs.append(f"{rid}: unknown chapter {raw['chapter']!r}")
    if raw["main_protein"] not in PROTEINS:
        errs.append(f"{rid}: unknown main_protein {raw['main_protein']!r}")
    bad_tags = set(raw.get("tags") or []) - TAGS
    if bad_tags:
        errs.append(f"{rid}: unknown tags {sorted(bad_tags)}")
    if not isinstance(raw["serves"], int) or raw["serves"] < 1:
        errs.append(f"{rid}: serves must be a positive integer")
    ings = []
    for i in raw["ingredients"]:
        extra = set(i) - {"qty", "unit", "item", "food", "grams"}
        if extra:   # an unquoted comma in a flow map ("oil, divided") leaves a stray key and a cut-off name
            errs.append(f"{rid}: unexpected keys {sorted(extra)} in {i!r} - quote the item text")
        try:
            ing = Ingredient(qty=str(i["qty"]), unit=str(i["unit"]), item=str(i["item"]),
                             food=str(i["food"]), grams=float(i["grams"]))
        except (KeyError, TypeError, ValueError) as e:
            errs.append(f"{rid}: bad ingredient {i!r} ({e})")
            continue
        if ing.food not in foods:
            errs.append(f"{rid}: unknown food key {ing.food!r} ({ing.item})")
        if ing.unit not in UNITS:
            errs.append(f"{rid}: unknown unit {ing.unit!r} ({ing.item})")
        if BANNED.search(ing.item):
            errs.append(f"{rid}: protein powder / supplements are not allowed ({ing.item})")
        if ing.grams < 0:
            errs.append(f"{rid}: negative grams ({ing.item})")
        ings.append(ing)
    return Recipe(id=rid, name=str(raw["name"]), chapter=raw["chapter"], serves=raw["serves"],
                  prep_min=int(raw["prep_min"]), cook_min=int(raw["cook_min"]),
                  main_protein=raw["main_protein"], intro=str(raw["intro"]).strip(),
                  ingredients=ings, steps=[str(s) for s in raw["steps"]],
                  tags=list(raw.get("tags") or []), tip=str(raw.get("tip") or "").strip())


def load_recipes(paths, foods: set[str] | None = None) -> list[Recipe]:
    foods = foods if foods is not None else load_foods()
    errs: list[str] = []
    out: list[Recipe] = []
    for p in paths:
        for raw in yaml.safe_load(Path(p).read_text(encoding="utf-8")) or []:
            r = _recipe(raw, foods, errs)
            if r:
                out.append(r)
    seen_id, seen_name = set(), set()
    for r in out:
        if r.id in seen_id:
            errs.append(f"duplicate id {r.id}")
        if r.name.lower() in seen_name:
            errs.append(f"duplicate name {r.name}")
        seen_id.add(r.id)
        seen_name.add(r.name.lower())
    if errs:
        raise SchemaError("\n".join(errs))
    return out
