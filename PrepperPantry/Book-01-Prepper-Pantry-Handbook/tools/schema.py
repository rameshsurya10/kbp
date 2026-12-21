"""Recipe data model for The Prepper Pantry Handbook.

load_recipes(paths, foods) reads recipes/*.yaml and raises ONE SchemaError listing every problem.
`foods` maps each allowed ingredient key (data/foods.yaml) to whether it is shelf-stable. Every
ingredient must be shelf-stable unless it is marked `fresh: true` (an optional "if you have it" add-in):
that is the book's promise that every recipe cooks from the stockpile.
"""
from __future__ import annotations

import re
from fractions import Fraction
from dataclasses import dataclass, field
from pathlib import Path

import yaml

BOOK = Path(__file__).resolve().parent.parent

CHAPTERS = {
    "breakfast": "Breakfasts",
    "soups": "Soups, Stews & Chili",
    "grains": "Rice, Grains & Skillets",
    "beans": "Beans & Lentils",
    "canned": "Canned Meat & Fish Mains",
    "pasta": "Pasta & Noodles",
    "breads": "Breads, Flatbreads & Bakes",
    "sides": "Sides, Snacks & Sweets",
}
STAPLES = {"rice", "oats", "beans", "lentils", "split-peas", "pasta", "flour", "cornmeal", "potato-flakes",
           "canned-chicken", "canned-tuna", "canned-salmon", "canned-beef", "canned-ham", "peanut-butter",
           "dry-milk", "mixed"}
TAGS = {"one-pot", "no-cook", "30-min", "oven", "make-ahead", "low-water"}
UNITS = {"cup", "tbsp", "tsp", "oz", "lb", "count", "pinch", "clove", "can", "slice", "jar", "packet"}
BANNED_STEPS = re.compile(r"water[- ]bath|pressure[- ]can|canning jar|process (?:the )?jars", re.I)
ING_KEYS = {"qty", "unit", "item", "food", "grams", "fresh"}
# Tags are promises to the reader, so each one is checked against the recipe's own numbers.
LOW_WATER_MAX_CUPS = 1.0     # whole recipe, cooking + mixing water
QUICK_MAX_MIN = 30           # prep + cook for "30-min"
WATER_FOOD = "water"
WATER_TOLERANCE_CUPS = 0.01   # compared unrounded, so 2 tbsp (0.125) may be written 0.12 or 0.13
CUPS_PER_UNIT = {"cup": 1.0, "tbsp": 1 / 16, "tsp": 1 / 48}


class SchemaError(Exception):
    pass


@dataclass
class Ingredient:
    qty: str
    unit: str
    item: str
    food: str
    grams: float
    fresh: bool = False


@dataclass
class Recipe:
    id: str
    name: str
    chapter: str
    serves: int
    prep_min: int
    cook_min: int
    water_cups: float
    main_staple: str
    intro: str
    ingredients: list[Ingredient]
    steps: list[str]
    tags: list[str] = field(default_factory=list)
    tip: str = ""


def load_foods(path: Path = BOOK / "data" / "foods.yaml") -> dict[str, bool]:
    """key -> shelf-stable? (every entry in foods.yaml must say `shelf: true` or `shelf: false`)."""
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return {k: bool((v or {}).get("shelf")) for k, v in raw.items()}


def _qty(q: str) -> float:
    """'1', '1.5', '1/2' or '1 1/2' -> float."""
    return float(sum(Fraction(part) for part in q.split()))


def _water_cups(ings: list, rid: str, errs: list[str]) -> float | None:
    """Total water listed as ingredients, in cups (the printed Water line must equal it)."""
    total = 0.0
    for ing in ings:
        if ing.food != WATER_FOOD:
            continue
        if ing.unit not in CUPS_PER_UNIT:
            errs.append(f"{rid}: list water in cup, tbsp or tsp ({ing.item})")
            return None
        try:
            total += _qty(ing.qty) * CUPS_PER_UNIT[ing.unit]
        except (ValueError, ZeroDivisionError):
            errs.append(f"{rid}: bad water quantity {ing.qty!r}")
            return None
    return total


def _recipe(raw: dict, foods: dict[str, bool], errs: list[str]) -> Recipe | None:
    rid = str(raw.get("id", "?"))
    need = ["id", "name", "chapter", "serves", "prep_min", "cook_min", "water_cups", "main_staple", "intro", "ingredients", "steps"]
    missing = [k for k in need if k not in raw]
    if missing:
        errs.append(f"{rid}: missing {missing}")
        return None
    if raw["chapter"] not in CHAPTERS:
        errs.append(f"{rid}: unknown chapter {raw['chapter']!r}")
    if raw["main_staple"] not in STAPLES:
        errs.append(f"{rid}: unknown main_staple {raw['main_staple']!r}")
    if not isinstance(raw["water_cups"], (int, float)) or raw["water_cups"] < 0:
        errs.append(f"{rid}: water_cups must be a number >= 0")
    for st in raw["steps"]:
        if BANNED_STEPS.search(str(st)):
            errs.append(f"{rid}: home canning instructions are not allowed ({st})")
    tags = set(raw.get("tags") or [])
    bad_tags = tags - TAGS
    if bad_tags:
        errs.append(f"{rid}: unknown tags {sorted(bad_tags)}")
    if "no-cook" in tags and raw["cook_min"] != 0:
        errs.append(f"{rid}: no-cook recipes must have cook_min 0")
    if "low-water" in tags and isinstance(raw["water_cups"], (int, float)) and raw["water_cups"] > LOW_WATER_MAX_CUPS:
        errs.append(f"{rid}: low-water recipes may use at most {LOW_WATER_MAX_CUPS} cups of water")
    if "30-min" in tags and raw["prep_min"] + raw["cook_min"] > QUICK_MAX_MIN:
        errs.append(f"{rid}: 30-min recipes must total {QUICK_MAX_MIN} minutes or less")
    if not isinstance(raw["serves"], int) or raw["serves"] < 1:
        errs.append(f"{rid}: serves must be a positive integer")
    ings = []
    for i in raw["ingredients"]:
        extra = set(i) - ING_KEYS
        if extra:   # an unquoted comma in a flow map ("oil, divided") leaves a stray key and a cut-off name
            errs.append(f"{rid}: unexpected keys {sorted(extra)} in {i!r} - quote the item text")
        try:
            ing = Ingredient(qty=str(i["qty"]), unit=str(i["unit"]), item=str(i["item"]),
                             food=str(i["food"]), grams=float(i["grams"]),
                             fresh=bool(i.get("fresh", False)))
        except (KeyError, TypeError, ValueError) as e:
            errs.append(f"{rid}: bad ingredient {i!r} ({e})")
            continue
        if ing.food not in foods:
            errs.append(f"{rid}: unknown food key {ing.food!r} ({ing.item})")
        if ing.unit not in UNITS:
            errs.append(f"{rid}: unknown unit {ing.unit!r} ({ing.item})")
        if ing.food in foods and not foods[ing.food] and not ing.fresh:
            errs.append(f"{rid}: {ing.food!r} is not shelf-stable; mark it `fresh: true` or swap it ({ing.item})")
        if ing.grams < 0:
            errs.append(f"{rid}: negative grams ({ing.item})")
        ings.append(ing)
    listed = _water_cups(ings, rid, errs)
    if isinstance(raw["water_cups"], (int, float)) and listed is not None and abs(listed - raw["water_cups"]) > WATER_TOLERANCE_CUPS:
        errs.append(f"{rid}: water_cups is {raw['water_cups']} but the ingredients list {listed:.3g} cups of water")
    return Recipe(id=rid, name=str(raw["name"]), chapter=raw["chapter"], serves=raw["serves"],
                  prep_min=int(raw["prep_min"]), cook_min=int(raw["cook_min"]),
                  water_cups=raw["water_cups"], main_staple=raw["main_staple"], intro=str(raw["intro"]).strip(),
                  ingredients=ings, steps=[str(s) for s in raw["steps"]],
                  tags=list(raw.get("tags") or []), tip=str(raw.get("tip") or "").strip())


def load_recipes(paths, foods: dict[str, bool] | None = None) -> list[Recipe]:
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
