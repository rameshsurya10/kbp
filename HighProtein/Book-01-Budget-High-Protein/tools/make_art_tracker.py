"""Build ART-TRACKER.html: copy-ready image prompts for The Budget High-Protein Cookbook.

One prompt per recipe (built from the recipe's own name and main ingredients, so the picture
matches the page), plus chapter openers and A+ banners. Every prompt = scene + one shared
STYLE + framing + one shared AVOID block, so all images come out in one look.

    python3 tools/make_art_tracker.py      # writes ART-TRACKER.html in the book folder
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BOOK))
from tools.schema import CHAPTERS, load_recipes  # noqa: E402

SKIP_FOODS = {"spices", "water", "salt", "olive_oil", "vegetable_oil", "cooking_spray", "garlic",
              "lemon_juice", "lime_juice", "vinegar", "baking_powder", "vanilla", "soy_sauce_low_sodium",
              "hot_sauce", "mustard", "chicken_broth_low_sodium", "beef_broth_low_sodium"}

STYLE = (
    "Style: bright, fresh, appetizing food photography look for a modern full-color home cookbook. "
    "Natural daylight from a window, soft shadows, true-to-life colors, the food glossy and just-cooked. "
    "Simple everyday setting: light wood or white tabletop, plain white or speckled stoneware, a linen "
    "napkin, a fork or spoon; a few raw ingredients from the recipe scattered naturally. Generous, "
    "realistic home portions - this is filling, protein-rich family food, not restaurant plating."
)
FRAMING = {
    "Landscape 3:2": "Composition: 45-degree or overhead view, the finished dish fills the center "
                     "two-thirds of the frame, background softly out of focus, nothing cut off at the top.",
    "Portrait 2:3": "Composition: tall full-page image, a generous spread of several finished dishes, "
                    "top third calm and uncluttered.",
}
AVOID = (
    "Do NOT include: any text, letters, numbers, labels, logos, brand names or packaging with printing; "
    "no protein powder tubs, shakers or supplement products; no gym equipment; no people, faces or hands; "
    "no watermark, frame or border; no garnish or ingredient that is not in the recipe; no cartoon or "
    "illustration look."
)

OPENERS = [
    ("ch01-protein-budget", "Ch 1 · Protein on a Budget",
     "A kitchen counter with everyday budget protein staples: a carton of eggs, tubs of cottage cheese and plain Greek yogurt "
     "(unlabeled), raw chicken thighs on a board, cans with no labels, a glass jar of dry lentils, canned beans in a bowl, "
     "a block of tofu, rolled oats, a jar of peanut butter."),
    ("ch02-meal-prep", "Ch 2 · Meal Prep Basics",
     "A row of glass meal-prep containers filled with sliced chicken, rice, roasted broccoli and beans, plus a sheet pan of "
     "roasted chicken and vegetables cooling on a counter."),
    ("ch03-breakfast", "Ch 3 · Breakfasts", "A breakfast table: a golden egg bake in a baking dish, cottage-cheese pancakes "
     "with berries, a jar of Greek-yogurt overnight oats, coffee."),
    ("ch04-bowls", "Ch 4 · Bowls, Salads & Lunch Boxes", "Colorful grain bowls with chicken, black beans, corn, rice and greens, "
     "a hearty tuna salad and a packed lunch box."),
    ("ch05-chicken", "Ch 5 · Chicken & Turkey", "A skillet of crispy lemon-garlic chicken thighs, a pot of turkey chili and "
     "a sheet pan of chicken and vegetables."),
    ("ch06-beef", "Ch 6 · Beef & Pork", "A pot of beef and bean chili, sliced roast pork tenderloin with apples and a "
     "skillet of beef and broccoli."),
    ("ch07-fish", "Ch 7 · Fish & Seafood", "Golden salmon patties, a garlic shrimp stir-fry and fish tacos with cabbage slaw."),
    ("ch08-meatless", "Ch 8 · Beans, Lentils, Tofu & Eggs", "A pot of lentil bolognese, a black bean and egg skillet and "
     "a chickpea curry with a spoon of yogurt."),
    ("ch09-slowsheet", "Ch 9 · Slow Cooker & Sheet Pan", "A slow cooker of pot roast with potatoes and carrots beside a "
     "sheet pan of chicken fajitas with peppers and onions."),
    ("ch10-snacks", "Ch 10 · Snacks & Sweet Treats", "Cottage-cheese chocolate mousse cups, Greek-yogurt berry bark, "
     "a parfait and an egg-white bite platter."),
]
APLUS = [
    ("aplus-spread", "A+ banner · Recipe spread", "A wide spread of 8 colorful high-protein dishes on a long light wood table, "
     "plain cream space on the left third."),
    ("aplus-meal-prep", "A+ banner · Meal prep", "A wide row of filled glass meal-prep containers on a counter, plain space on one side."),
    ("aplus-breakfast", "A+ banner · Breakfast", "A wide breakfast spread: egg bake, pancakes, overnight oats, plain space on one side."),
    ("aplus-staples", "A+ banner · Budget staples", "A wide flat-lay of budget protein staples, plain space in the middle."),
]


def prompt(scene: str, shape: str) -> str:
    return f"{scene}\n\n{STYLE}\n\n{FRAMING[shape]}\n\n{AVOID}"


def recipe_scene(r) -> str:
    seen, main = set(), []
    for i in sorted(r.ingredients, key=lambda x: -x.grams):
        if i.food in SKIP_FOODS or i.food in seen:
            continue
        seen.add(i.food)
        main.append(i.item.split(",")[0])
        if len(main) == 5:
            break
    return (f"The finished dish \"{r.name}\" ({CHAPTERS[r.chapter].lower()}), plated and ready to eat. "
            f"It visibly contains: {', '.join(main)}.")


def items():
    out = [dict(key=k, file=f"{k}.png", caption=c, group="1 · Chapter openers (full page)",
                shape="Portrait 2:3", prompt=prompt(s, "Portrait 2:3")) for k, c, s in OPENERS]
    recipes = load_recipes(sorted(glob.glob(str(BOOK / "recipes" / "*.yaml"))))
    for ch, title in CHAPTERS.items():
        for r in (x for x in recipes if x.chapter == ch):
            out.append(dict(key=f"r-{r.id}", file=f"r-{r.id}.png", caption=r.name, group=f"2 · Recipes · {title}",
                            shape="Landscape 3:2", prompt=prompt(recipe_scene(r), "Landscape 3:2")))
    out += [dict(key=k, file=f"{k}.png", caption=c, group="3 · A+ content banners (crop to 970×600)",
                 shape="Landscape 3:2", prompt=prompt(s, "Landscape 3:2")) for k, c, s in APLUS]
    return out


HTML = (Path(__file__).with_name("tracker_template.html")).read_text(encoding="utf-8")


def main() -> None:
    data = items()
    keys = [d["key"] for d in data]
    assert len(keys) == len(set(keys)), "duplicate image keys"
    (BOOK / "ART-TRACKER.html").write_text(HTML.replace("__ITEMS__", json.dumps(data, ensure_ascii=False)), encoding="utf-8")
    print(f"wrote ART-TRACKER.html with {len(data)} prompts")


if __name__ == "__main__":
    main()
