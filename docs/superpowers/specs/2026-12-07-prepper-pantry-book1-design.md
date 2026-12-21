# The Prepper Pantry Handbook (Plain Pantry Kitchen, Book 3): Design

**Date:** 2026-12-07 · **Status:** DRAFT, waiting for the user's OK
**Decided by the user:** build this niche ("yes write the spec and start the book", 2026-12-07). Every other choice below is **Claude's call** unless marked ⚑ (needs the user).
**Research:** `docs/NICHE-prepper-pantry-2026-12-07.md`, raw data in `docs/niche-data-2026-12-07/`.
**Working dir:** `/home/development1/Desktop/kbp/PrepperPantry/Book-01-Prepper-Pantry-Handbook/`
**Pen name:** Ruth Ann Harlow (series voice: plain, practical, budget-minded; never claims to be Amish).

---

## 0. Gate before any upload (not before building)

Amazon now blocks AI-agent access to the store (2026-12-07), so the **user** runs these by hand. Building continues meanwhile; if a check fails, we stop and lose only the work done so far.

| # | Check (user, incognito, Deliver-to 10001) | Pass if |
|---|---|---|
| G1 | Newest Arrivals for `long term food storage` and `prepper pantry cookbook`, 3 pages each (screenshots or a Kaadugal export) | neither phrase shows 30+ launches in the last 30 days |
| G2 | 1–3★ reviews of the three winners (Meals-in-a-Jar #13.9k, Off-Grid Food Preservation Bible #22k, Storey Home Food Storage #62k) | complaints fit §2, or §2 changes to answer them |
| G3 | Autocomplete screenshots for `prepper pantry`, `food storage`, `long term food`, `shelf stable` | 7 usable keywords found (books-in-top-10 ≥ 5) |
| G4 | Re-run "prepper pantry" Newest Arrivals on upload day | still not flooded (checks expire in weeks) |

## 1. Why this book

"prepper pantry", 7 Dec 2026: **0 launches in 30 days; 12 of 35 recent books sell (34%, store average ≈ 4%); 7 under #100k → 🟢 OPEN + ⭐ HIGH RATE.** It is the first OPEN verdict under the team guide. The neighbouring frames are flooded ("amish cookbook" 66 launches in 30 days, "meals in a jar" 59), so the title must use the **prepper pantry / food storage** frame and must not use the Amish or jar wording.

Winners fall into two kinds:
- **Recipe books:** jar meals #13.9k, #14.5k; dry-mix pantry #24k.
- **Planning handbooks:** Off-Grid Food Preservation Bible, 228 pp, $21.99, #22k; Storey Home Food Storage, 176 pp, #62k.

Nobody combines the plan, the rotation system and recipes that cook from the stored food.

## 2. Product

| Item | Decision |
|---|---|
| Working title | **The Prepper Pantry Handbook** |
| Subtitle (≤ 200 chars with title; 193) | *A Step-by-Step Plan to Build a 3-Month to 1-Year Food Supply on a Grocery Budget, with Shelf-Life Charts, a Simple Rotation System and 100 Recipes from Your Stockpile* |
| Promise | You know what to buy, how much, how to store it, how to use it before it expires, and what to cook from it |
| Format | 8.5 × 11 paperback, **black & white interior**, white paper, matte cover; Kindle eBook (DOCX) |
| Length | ~200 pp (Parts 1–3 ≈ 60 pp, 100 recipes ≈ 100 pp, worksheets ≈ 20 pp, back matter ≈ 20 pp) |
| Price | **$21.99** paperback → 0.6 × 21.99 − (1.00 + 0.017 × 200) ≈ **$8.79/sale**; Kindle **$9.99**, 70%, KDP Select |
| Series | Plain Pantry Kitchen, Book 3 (with #1 Amish Dry Mix Pantry, #2 Budget High-Protein); cross-sell Book 1 for mixes |

**Why B&W:** the planning winners are B&W at $16–26. Color at $21.99 would leave about $2–4 per sale. The cover carries the color. Inside, the visuals are clean line diagrams generated in code (bucket packing, shelf rotation, the build-up ladder) plus recipe icons, with no per-recipe pictures. ⚑ If the user wants recipe pictures, the price has to rise to about $29.99 in color.

## 3. Interior

**Part 1: Plan**
1. Start small: the build-up ladder (3 days → 2 weeks → 3 months → 1 year), and why to stop at 1 year.
2. How much to store: per-person tables for adults, children and older adults by food group, plus a household worksheet. The quantities are our own arithmetic from calorie targets in the *Dietary Guidelines for Americans* (public), and the method is shown.
3. Building it on a budget: a 12-week shopping plan with three budget tiers ($10 / $20 / $40 extra a week). Item **lists** and quantities only; no dollar prices or "saves you $X" claims.
4. Water: storage amount (1 gallon per person per day, Ready.gov/FEMA), containers, and the EPA household disinfection method, quoted exactly and cited.

**Part 2: Store**
5. What lasts: the staple list (grains, legumes, canned protein, fats, dairy powders, sweeteners, seasonings).
6. Containers and conditions: food-grade buckets, Mylar, oxygen absorbers (and what never goes with them), temperature, light, pests.
7. **The Shelf-Life Chart:** about 80 staples with pantry times from USDA FoodKeeper and NCHFP, each band cited. No "years" or "forever" claims beyond what the source states.
8. Can safety: dented, bulging and rusted cans (USDA FSIS), and "when in doubt, throw it out".

**Part 3: Rotate**
9. The rotation system: first in, first out; the shelf layout diagram; the monthly "cook-down" day; a label scheme.
10. Printable worksheets (also offered as a free PDF via the book's page, ⚑ optional): household needs, inventory, rotation calendar, shopping plan, water log.

**Part 4: Cook from the pantry: 100 recipes**
- Chapters: Breakfasts · Soups, Stews & Chili · Rice, Grains & Skillets · Beans & Lentils · Canned Meat & Fish Mains · Pasta & Noodles · Breads, Flatbreads & Bakes (no yeast required) · Sides, Snacks & Sweets.
- Rule: every core ingredient is shelf-stable. Optional fresh add-ins are marked "if you have it".
- Each recipe shows: serves, prep/cook time, water needed, a stove-only/one-pot icon, and a per-serving nutrition box (calories, protein, carbs, fat, fiber) computed from USDA SR Legacy data by the High-Protein pipeline.
- One recipe per page; an index by recipe and by main stored ingredient; a "Recipes at a Glance" table.

**Back matter:** sources (all US-government public data), index, About the Author, series page.

## 4. Accuracy and safety (non-negotiable)

1. **Every storage, water or safety number is a cited claim** in `research/CLAIMS.yaml` (source URL, quote, date checked); `qa/claims.py` fails the build on any uncited number. Sources: USDA FoodKeeper, USDA FSIS, NCHFP (UGA), Ready.gov/FEMA, EPA, Dietary Guidelines. ⚑ **Downloading the FoodKeeper dataset (public USDA JSON from foodsafety.gov) needs the user's OK.**
2. **No home canning instructions** and no home-dehydrated meat or eggs. Point readers to NCHFP for canning.
3. **Indoor cooking:** never use grills, camp stoves or generators indoors (carbon monoxide), per CDC. A warning appears on every no-power cooking note.
4. **Recipes are not test-cooked.** The book says only "carefully checked against USDA nutrient data and standard cooking ratios", never "tested" or "foolproof".
5. **Tone and claims:** no fear marketing, no "survive any disaster", no health, weight or money promises, no politics, no brand names (generic "food-grade 5-gallon bucket").
6. US spelling, grep-checked in the built PDF. Zero [VERIFY] tags in the built PDF.

## 5. Build pipeline

Copy and adapt `HighProtein/Book-01-Budget-High-Protein/`:
- `tools/schema.py` (new chapters; add `water_cups`, `stove` and `fresh_optional` fields; **ban** non-shelf-stable core ingredients through a `shelf_stable` flag in `data/foods.yaml`)
- `tools/usda_build.py` (reuses the SR Legacy CSV already on disk in `HighProtein/usda-sr-legacy/`, no download)
- `nutrition.py`, `render.py`, `backmatter.py`, `index_build.py`, `spill_check.py`, `qa/margins.py`, `qa/claims.py`, `qa/spelling.py`, `generate_book.py`, `kdp_style.css` (switch to a grayscale palette and strip image heroes)
- New: `tools/diagrams.py` (code-drawn line art at 300 DPI) and `tools/worksheets.py`

Known traps apply:
- manuscript-dir override, no stale HTML
- mirrored margins (0.5 in inside for 151–300 pp)
- run `fix_docx_toc.py` on the Kindle DOCX; upload the DOCX
- render pages and look at them

## 6. Cover

- **Style:** bestseller style. Huge title, a confident text-free stock photo of a well-stocked pantry shelf (buckets, jars, cans), and a badge reading "100 Pantry Recipes + Shelf-Life Charts". The series band matches Books 1–2.
- **Photo:** Claude proposes 3–4 Pexels/Unsplash links and downloads only the one the user approves. Text is composited live at 300 DPI.
- **Approval:** the user OKs the final wrap before upload.

## 7. Listing (draft at build end)

- **Description:** plain-text promise; no superlatives; "AI-generated illustrations" disclosed to KDP; never "photos".
- **Keywords:** from G3; no title or subtitle words, no brands.
- **Categories:** Canning & Preserving (prior depth check: #30 book ≈ #19.5k, shallow) plus two from the winners' ranks.

## 8. Process rules

- Each KDP step needs the user's OK; Publish OK before any pricing page.
- The user commits to git; Claude never runs git add/commit in kbp.
- Never automate amazon.com storefront research ([[feedback-amazon-blocks-ai-agents]]).

## 9. Order of work

1. Scaffold the book directory from the High-Protein pipeline; tests green.
2. `foods.yaml` shelf-stable staples → `nutrients.yaml`.
3. Claims register + Parts 1–3 prose.
4. 100 recipes (YAML), schema/nutrition gates, render.
5. Diagrams and worksheets, then build, look at the pages, fix spills.
6. Cover concepts → user pick → wrap.
7. Listing → G1–G4 → upload with the user's OK.
