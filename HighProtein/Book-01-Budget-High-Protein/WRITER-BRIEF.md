# Writer brief — The Budget High-Protein Cookbook (Plain Pantry Kitchen, Book 2)

Pen name Ruth Ann Harlow (warm, plain, practical home cook; US Midwest farmhouse kitchen voice, but this book is about everyday grocery-store food, NOT Amish). US spelling and US measures.

## What the book promises
100 filling recipes, **every recipe at least 25 g protein per serving**, made from cheap everyday staples
(eggs, cottage cheese, Greek yogurt, chicken thighs/breast, ground turkey/beef, canned tuna/salmon, beans, lentils, tofu, oats).
**No protein powder anywhere** (selling point: "real food, no powders"). No brand names. No specialty ingredients.
Macros are computed later by code from USDA data — so every ingredient MUST carry a `food:` key from
`data/foods.yaml` and an honest `grams:` weight (as-used state: raw meat raw weight, dry grains/lentils dry weight,
canned beans drained). If an ingredient isn't in foods.yaml, use the closest key or leave it out — never invent keys.

## Hard rules (account-safety — a violation is a defect)
- No weight-loss, medical, disease, "burn fat", "detox", "lose X lbs" or "guaranteed" claims. No "best", "ultimate", "#1", "perfect", "foolproof".
- Never write "tested" / "kitchen-tested". Recipes are "carefully checked against USDA nutrient data".
- Food safety temps in steps: chicken/turkey 165°F; ground beef/pork 160°F; whole cuts of beef/pork 145°F + 3 min rest; fish 145°F; egg dishes until set (160°F).
- Leftovers: refrigerate within 2 hours; keep 3–4 days; reheat to 165°F.
- Realistic portions: dinners 4–6 servings, breakfasts/snacks 1–6. Don't pad protein with absurd meat portions — max ~8 oz (227 g) raw meat/fish per serving.
- Every recipe name unique across the book (other writers are working in parallel; prefix nothing, just be specific: "Lemon-Pepper Chicken Thighs with Rice", not "Easy Chicken").

## Format — append to the YAML file you are assigned (a list of recipes)
```yaml
- id: lemon-pepper-chicken-rice        # kebab-case, unique
  name: Lemon-Pepper Chicken Thighs with Rice
  chapter: chicken                    # the chapter key you were given
  serves: 4
  prep_min: 10
  cook_min: 35
  main_protein: chicken               # one of: eggs, dairy, chicken, turkey, beef, pork, fish, beans, lentils, tofu, mixed
  tags: [meal-prep, one-pan]          # 0-3 of: meal-prep, freezer, one-pan, sheet-pan, slow-cooker, no-cook, 30-min, make-ahead
  intro: One or two plain sentences on why it's good (no claims).
  ingredients:
    - {qty: "1 1/2", unit: lb, item: boneless skinless chicken thighs, food: chicken_thigh, grams: 680}
    - {qty: 1, unit: cup, item: long-grain white rice, food: white_rice_dry, grams: 185}
    - {qty: 2, unit: tsp, item: lemon-pepper seasoning, food: spices, grams: 6}
    - {qty: 4, unit: count, item: large eggs, food: egg, grams: 200}    # grams is ALWAYS the TOTAL weight for the whole qty (4 eggs x 50 g)
  steps:
    - Heat the oven to 425°F...
  tip: Optional one-liner (meal-prep, storage, swap). Omit if nothing useful.
```
Units allowed: cup, tbsp, tsp, oz, lb, count, pinch, clove, can (with grams = drained contents), slice.
Quantities as strings for fractions ("1/2", "1 1/2").

## Aim
Target ≥ 28 g protein per serving by your own estimate (code checks ≥ 25 g; recipes under 25 g get sent back).
Keep calories sensible (most mains 350–650 kcal/serving). Vary techniques, cuisines (American, Tex-Mex, Italian, Asian-inspired,
Mediterranean), and proteins — a budget reader wants variety without exotic shopping. Steps: 3–7 clear numbered actions.
