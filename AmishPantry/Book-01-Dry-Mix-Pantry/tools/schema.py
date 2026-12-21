"""Recipe data model and loader. One YAML list per chapter file; every record is
a mix or a jar meal. load_recipes() validates everything in one pass and raises a
single SchemaError listing every problem, each naming the recipe id."""
from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path

import yaml

from tools import staples

CHAPTERS = {"baking", "breakfast", "soup", "main", "seasoning", "drinks-desserts"}
MEALS = {"breakfast", "lunch", "dinner"}
SHELVES = {"short", "standard", "long"}
UNITS = {"cup", "tbsp", "tsp", "oz", "lb", "pinch", "count"}   # count: "2 large eggs"


class SchemaError(Exception):
    pass


@dataclass
class Ingredient:
    item: str
    qty: Fraction
    unit: str
    grams: int | None = None


@dataclass
class ToMake:
    add: list[Ingredient]
    steps: list[str]
    time: str
    serves: str


@dataclass
class Mix:
    id: str
    name: str
    chapter: str
    type: str
    yield_text: str
    ingredients: list[Ingredient]
    steps: list[str]
    shelf: str
    container: str
    to_make: ToMake
    label: str
    main_staple: str
    tags: list[str] = field(default_factory=list)


@dataclass
class JarMeal:
    id: str
    name: str
    meal: str
    uses: list[str]
    layers: list[Ingredient]
    cook_stovetop: list[str]
    cook_slow: list[str]
    add_ins: list[str]
    shelf: str
    label: str
    main_staple: str
    type: str | None = None          # ratio-rule type, e.g. "rice-meal" (Task 2 ruling)
    liquid: Ingredient | None = None  # cooking liquid used by liquid ratio checks


@dataclass
class RecipeBook:
    mixes: list[Mix]
    meals: list[JarMeal]

    def by_id(self, rid: str) -> Mix | JarMeal:
        for r in [*self.mixes, *self.meals]:
            if r.id == rid:
                return r
        raise KeyError(rid)


def parse_qty(v) -> Fraction:
    """'2 1/4' -> 9/4, '1/3' -> 1/3, 2.25 -> 9/4, 8 -> 8."""
    if isinstance(v, (int, Fraction)):
        return Fraction(v)
    if isinstance(v, float):
        return Fraction(v).limit_denominator(16)
    s = str(v).strip()
    total = Fraction(0)
    for part in s.split():
        total += Fraction(part)
    return total


def _ingredient(rid: str, raw: dict, need_grams: bool, errs: list[str]) -> Ingredient | None:
    try:
        ing = Ingredient(item=str(raw["item"]), qty=parse_qty(raw["qty"]), unit=str(raw["unit"]),
                         grams=raw.get("grams"))
    except (KeyError, ValueError, ZeroDivisionError) as e:
        errs.append(f"{rid}: bad ingredient {raw!r} ({e})")
        return None
    if ing.unit not in UNITS:
        errs.append(f"{rid}: unit '{ing.unit}' not in {sorted(UNITS)}")
    if need_grams and ing.grams is None:
        errs.append(f"{rid}: '{ing.item}' has no grams (every mix ingredient needs grams)")
    if staples.banned(ing.item):
        errs.append(f"{rid}: banned ingredient '{ing.item}'")
    b = staples.brand(ing.item)
    if b:
        errs.append(f"{rid}: brand name '{b}' in '{ing.item}'")
    return ing


def _check_shelf(rid: str, shelf: str, items: list[Ingredient], errs: list[str]) -> None:
    if shelf not in SHELVES:
        errs.append(f"{rid}: shelf '{shelf}' not in {sorted(SHELVES)}")
        return
    fatty = [i.item for i in items if staples.short_life(i.item)]
    if fatty and shelf != "short":
        errs.append(f"{rid}: contains {fatty} so shelf must be 'short', not '{shelf}'")


def _mix(r: dict, errs: list[str]) -> Mix | None:
    rid = r.get("id", "?")
    try:
        ings = [x for x in (_ingredient(rid, i, True, errs) for i in r["ingredients"]) if x]
        tm = r["to_make"]
        add = [x for x in (_ingredient(rid, i, False, errs) for i in tm.get("add", [])) if x]
        m = Mix(id=rid, name=r["name"], chapter=r["chapter"], type=r["type"], yield_text=r["yield"],
                ingredients=ings, steps=list(r["steps"]), shelf=r["shelf"], container=r["container"],
                to_make=ToMake(add=add, steps=list(tm["steps"]), time=str(tm["time"]), serves=str(tm["serves"])),
                label=r["label"], main_staple=r["main_staple"], tags=list(r.get("tags", [])))
    except KeyError as e:
        errs.append(f"{rid}: missing field {e}")
        return None
    if m.chapter not in CHAPTERS:
        errs.append(f"{rid}: chapter '{m.chapter}' not in {sorted(CHAPTERS)}")
    _check_shelf(rid, m.shelf, m.ingredients, errs)
    return m


def _meal(r: dict, errs: list[str]) -> JarMeal | None:
    rid = r.get("id", "?")
    try:
        layers = [x for x in (_ingredient(rid, i, False, errs) for i in r["layers"]) if x]
        j = JarMeal(id=rid, name=r["name"], meal=r["meal"], uses=list(r.get("uses", [])), layers=layers,
                    cook_stovetop=list(r["cook_stovetop"]), cook_slow=list(r["cook_slow"]),
                    add_ins=list(r.get("add_ins", [])), shelf=r["shelf"], label=r["label"],
                    main_staple=r["main_staple"], type=r.get("type"),
                    liquid=_ingredient(rid, r["liquid"], False, errs) if r.get("liquid") else None)
    except KeyError as e:
        errs.append(f"{rid}: missing field {e}")
        return None
    if j.meal not in MEALS:
        errs.append(f"{rid}: meal '{j.meal}' not in {sorted(MEALS)}")
    _check_shelf(rid, j.shelf, j.layers, errs)
    return j


def load_recipes(paths: list[Path]) -> RecipeBook:
    errs: list[str] = []
    mixes: list[Mix] = []
    meals: list[JarMeal] = []
    seen: set[str] = set()
    for p in paths:
        records = yaml.safe_load(Path(p).read_text(encoding="utf-8")) or []
        for r in records:
            rid = r.get("id")
            if not rid:
                errs.append(f"{p}: record without id")
                continue
            if rid in seen:
                errs.append(f"{rid}: duplicate id")
            seen.add(rid)
            kind = r.get("kind")
            if kind == "mix":
                m = _mix(r, errs)
                if m:
                    mixes.append(m)
            elif kind == "jar-meal":
                j = _meal(r, errs)
                if j:
                    meals.append(j)
            else:
                errs.append(f"{rid}: kind '{kind}' must be 'mix' or 'jar-meal'")
    mix_ids = {m.id for m in mixes}
    for j in meals:
        for u in j.uses:
            if u not in mix_ids:
                errs.append(f"{j.id}: uses unknown mix '{u}'")
    if errs:
        raise SchemaError("\n".join(errs))
    return RecipeBook(mixes=mixes, meals=meals)
