"""Screen every recipe against tools/ratios.yaml (sources: research/RATIO-SOURCES.md).

    python3 -m tools.ratio_check recipes/*.yaml     # exit 1 on any problem
"""
from __future__ import annotations

import re
import sys
from fractions import Fraction
from pathlib import Path

import yaml

from tools.schema import Ingredient, JarMeal, Mix, RecipeBook, load_recipes

RULES_PATH = Path(__file__).with_name("ratios.yaml")
TSP = {"cup": 48, "tbsp": 3, "tsp": 1, "pinch": Fraction(1, 16)}
FLOUR = re.compile(r"\bflour\b", re.I)
# A layer that IS one of the book's mixes ("Fried Rice Seasoning", "… Skillet Kit") is not raw grain/pasta.
MIX_LAYER = re.compile(r"\b(mix|base|seasoning|kit|blend|sauce|gravy|topping)\b", re.I)
# PASTA-DENSITY: ounces per cup of dry pasta.
OZ_PER_CUP = [(re.compile(r"egg noodle", re.I), Fraction(16, 10)), (re.compile(r".", re.I), Fraction(4))]


def load_rules(path: Path = RULES_PATH) -> dict:
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    return {k: v for k, v in raw.items() if not k.startswith("_")}


def _tsp(i: Ingredient) -> Fraction | None:
    return i.qty * TSP[i.unit] if i.unit in TSP else None


def _cups(i: Ingredient) -> Fraction | None:
    t = _tsp(i)
    return t / 48 if t is not None else None


def _sum_cups(items, pat) -> Fraction:
    return sum((_cups(i) or 0) for i in items if pat.search(i.item) and not MIX_LAYER.search(i.item))


def check_recipe(r: Mix | JarMeal, rules: dict) -> list[str]:
    rtype = r.type
    if rtype not in rules:
        return [f"{r.id}: no rule for type '{rtype}' in ratios.yaml"]
    items = r.ingredients if isinstance(r, Mix) else r.layers
    probs: list[str] = []
    for c in rules[rtype].get("checks", []):
        kind = c["kind"]
        if kind == "per_cup_flour":
            flour = _sum_cups(items, FLOUR)
            if not flour:
                probs.append(f"{r.id}: rule needs flour but none found")
                continue
            pat = re.compile(c["match"], re.I)
            amt = sum((_tsp(i) or 0) for i in items if pat.search(i.item) and not FLOUR.search(i.item))
            per = float(amt / flour)
            if not c["min"] <= per <= c["max"]:
                probs.append(f"{r.id}: {c['match']} = {per:.2f} tsp per cup of flour (allowed {c['min']}–{c['max']})")
        elif kind in ("liquid_per_cup", "liquid_per_4oz"):
            liq = getattr(r, "liquid", None)
            if liq is None or _cups(liq) is None:
                probs.append(f"{r.id}: rule '{kind}' needs a 'liquid' in cups")
                continue
            liquid_cups = _cups(liq)
            if kind == "liquid_per_cup":
                grain = _sum_cups(items, re.compile(c["grain"], re.I))
                if not grain:
                    probs.append(f"{r.id}: no ingredient matches '{c['grain']}'")
                    continue
                per = float(liquid_cups / grain)
                if not c["min"] <= per <= c["max"]:
                    probs.append(f"{r.id}: water/liquid = {per:.2f} cups per cup of grain (allowed {c['min']}–{c['max']})")
            else:
                pat = re.compile(c["match"], re.I)
                oz = Fraction(0)
                for i in items:
                    if pat.search(i.item) and not MIX_LAYER.search(i.item) and _cups(i):
                        oz += _cups(i) * next(d for rx, d in OZ_PER_CUP if rx.search(i.item))
                if not oz:
                    probs.append(f"{r.id}: no ingredient matches '{c['match']}'")
                    continue
                per = float(liquid_cups / (oz / 4))
                if per < c["min"]:
                    probs.append(f"{r.id}: liquid = {per:.2f} cups per 4 oz pasta (minimum {c['min']})")
    return probs


def expand_layers(meal: JarMeal, book: RecipeBook) -> JarMeal:
    """Replace each layer that is one of the meal's mixes by that mix's own ingredients,
    scaled to the amount in the jar, so rice/pasta hidden inside a mix is counted."""
    from dataclasses import replace
    by_name = {}
    for u in meal.uses:
        try:
            m = book.by_id(u)
        except KeyError:
            continue
        by_name[m.name.lower()] = m
    layers = []
    for lay in meal.layers:
        m = by_name.get(lay.item.lower())
        total = sum((_cups(i) or 0) for i in m.ingredients) if m else 0
        if m and total and _cups(lay):
            f = _cups(lay) / total
            layers += [replace(i, qty=i.qty * f) for i in m.ingredients]
        else:
            layers.append(lay)
    return replace(meal, layers=layers)


def check_book(book: RecipeBook, rules: dict) -> dict[str, list[str]]:
    out = {}
    for r in [*book.mixes, *book.meals]:
        p = check_recipe(expand_layers(r, book) if isinstance(r, JarMeal) else r, rules)
        if p:
            out[r.id] = p
    return out


def main(argv: list[str]) -> int:
    book = load_recipes([Path(a) for a in argv])
    res = check_book(book, load_rules())
    for probs in res.values():
        for p in probs:
            print(p)
    print(f"ratio check: {len(book.mixes)} mixes, {len(book.meals)} meals, {len(res)} with problems")
    return 1 if res else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
