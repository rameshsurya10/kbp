# Recipe writer brief: The Amish-Style Dry Mix Pantry Cookbook

You write recipe **data** (YAML), not prose pages. Code turns your YAML into the printed book, index, finder table and labels, so the YAML must be exact. Book dir: `/home/development1/Desktop/kbp/AmishPantry/Book-01-Dry-Mix-Pantry/`. Design: `docs/superpowers/specs/2026-11-27-amish-pantry-book1-design.md` (§4, §5).

## Format
Copy the shape of `tests/fixtures/mini.yaml` exactly: a YAML list, with one record per recipe.

**Mix fields:** `id, kind: mix, name, chapter, type, yield, main_staple, shelf, container, label, tags (optional), ingredients[], steps[], to_make{add[], steps[], time, serves}`

**Jar-meal fields:** `id, kind: jar-meal, name, meal, type, uses[], main_staple, shelf, label, layers[], liquid, cook_stovetop[], cook_slow[], add_ins[]`

**Allowed values**
- `chapter` ∈ baking, breakfast, soup, main, seasoning, drinks-desserts
- `meal` ∈ breakfast, lunch, dinner
- `shelf` ∈ short, standard, long
- `unit` ∈ cup, tbsp, tsp, oz, lb, pinch
- `qty`: `2`, `"1/4"`, `"2 1/4"`. Keep to ¼ ⅓ ½ ⅔ ¾ ⅛ fractions.
- `type`: must be one of the keys in `tools/ratios.yaml` (biscuit, pancake, waffle, muffin, cornbread, quick-bread, scone, dumpling, cookie, brownie, cake, pie-crust, yeast-dough, granola, cereal, pudding, fruit-topping, drink-mix, cocoa, soup-base, bean-soup, seasoning-blend, gravy, sauce-mix, rice-mix, pasta-mix, casserole-base; jar meals: rice-meal, pasta-meal, soup-meal, cereal-meal, baked-meal, skillet-meal).
- `id`: lowercase-hyphenated, unique across the whole book.

**Required data**
- Every **mix ingredient** needs `grams`. Use these standard weights (King Arthur ingredient-weight chart, rounded) so the whole book agrees:

  | Ingredient | Grams |
  |---|---|
  | all-purpose flour | 120 per cup |
  | bread flour | 120 per cup |
  | whole wheat flour | 113 per cup |
  | granulated sugar | 198 per cup |
  | brown sugar (packed) | 213 per cup |
  | powdered sugar | 113 per cup |
  | cocoa | 84 per cup |
  | cornmeal | 138 per cup |
  | rolled oats | 89 per cup |
  | quick oats | 80 per cup |
  | long-grain white rice | 198 per cup |
  | instant non-fat dry milk | 68 per cup |
  | cornstarch | 112 per cup |
  | baking powder | 4 per tsp |
  | baking soda | 6 per tsp |
  | table salt | 6 per tsp |
  | instant yeast | 3 per tsp |
  | ground spices | 2 per tsp |
  | dried herbs | 1 per tsp |
  | bouillon granules | 4 per tsp |
  | dried minced onion | 2.5 per tsp |
  | dried beans/lentils/split peas | about 190 per cup |
  | small dry pasta | 113 per cup |
  | wide egg noodles | 45 per cup |

  Round to whole grams.
- **Rice and pasta jar meals** need `liquid: {item: water, qty: …, unit: cup}` (the checker tests water : rice 1.5–2.5, and at least 2 cups liquid per 4 oz pasta).

## Hard rules (the checker rejects violations)
1. **Ingredients:** only regular US grocery baking, spice, grain, bean and pasta-aisle staples. No freeze-dried anything, jerky, home-dried or home-dehydrated meat or eggs, instant refried-bean kits.
   - Store-bought dehydrated vegetables (onion, celery, corn, carrots, potato flakes) are OK.
   - Fresh or canned meat, eggs, butter, milk and oil go only in `to_make.add`, `add_ins` or cooking steps. Never in the jar, except shelf-stable fats in short-band mixes.
2. **No brand names** (Bisquick, Jiffy, Knorr, McCormick, Hidden Valley, Ball, Mylar, Instant Pot, Crock-Pot…). Say "slow cooker", "storage bag".
3. **Shelf band:**
   - Any fat (shortening, oil, butter powder), whole grain, whole wheat, cornmeal, nuts, seeds, cheese or cheese powder, coconut, buttermilk powder → `short`.
   - Mixes with dry milk → `standard` at most.
   - `long` only for plain grain, bean, sugar or salt-only blends.
4. **Raw flour (FDA):** no no-bake, edible-dough or "taste the mix" uses of any flour-based mix. Every flour mix is cooked or baked before eating.
5. **Banned words anywhere** (names, labels, steps): tested, kitchen-tested, foolproof, guaranteed, proven, ultimate, best (except the fixed phrase "best used within"), bestseller, #1, healthy, detox, clean eating, cure, forever, "lasts for years". No claim that the author or recipes are Amish ("Amish-style" and "Pennsylvania-Dutch-style" are fine, used sparingly).
6. **US spelling:** color, flavor, favorite. No "colour" or "flavour".
7. **Realistic and plain:**
   - real home-cooking ratios, normal oven temperatures in °F, real times
   - 2–4 short steps for "Make the Mix" and 2–5 steps for "To Make"
   - `label` ≤ 110 characters (the short text to write on the jar: name in CAPS, what to add, how to cook)
   - `yield` like "about 9½ cups of mix (4 batches)"
   - `serves` like "about 10 biscuits" or "4 servings"
8. **No duplicates or padding.** Every recipe is genuinely different, not the same mix with one spice swapped.

## Check before you hand back
```bash
cd /home/development1/Desktop/kbp/AmishPantry/Book-01-Dry-Mix-Pantry
python3 -m tools.check_recipes recipes/<your-file>.yaml --expect <N> --chapter <chapter>
```
It must print `0 problem(s)`. **Edit only your own file.**
