# Amish-Style Dry Mix Pantry Cookbook (Book 1): Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a print-ready 8.5×11 B&W paperback PDF, a Kindle DOCX, a cover wrap and a KDP listing for *The Amish-Style Dry Mix Pantry Cookbook* (120 mixes + 40 jar meals), ready for a user-approved upload around 5–9 Jan 2027.

**Architecture:**
- Recipes live as structured YAML, one file per chapter, validated by a loader.
- Code tools read that data to check ratios, render recipe pages to markdown, draw jar-layer SVGs, and generate the Mix-Finder table, labels and a page-numbered index.
- Hand-written prose chapters plus the rendered chapters are combined by `generate_book.py` (pandoc → HTML → weasyprint PDF, plus pandoc DOCX).
- A `qa/run_all.sh` gate blocks any build that breaks the spec's counts, claims or safety rules.

**Tech Stack:** Python 3 (anaconda env), PyYAML, pytest, pandoc 3.x (on PATH), weasyprint, pdftotext (poppler), SVG.

**Spec:** `docs/superpowers/specs/2026-11-27-amish-pantry-book1-design.md` (APPROVED 2026-11-27). Research: `docs/NICHE-amish-pantry-2026-11-27.md`.

**Book dir (all paths below are relative to it):** `/home/development1/Desktop/kbp/AmishPantry/Book-01-Dry-Mix-Pantry/`

## Global Constraints

- **Title:** `The Amish-Style Dry Mix Pantry Cookbook`
- **Subtitle:** `120 Homemade Mixes & 40 Just-Add-Water Jar Meals from Everyday Pantry Staples, with a Full Index, Shelf-Life Chart & Ready-to-Copy Jar Labels`
- **Author:** `Ruth Ann Harlow`. **Series:** `Plain Pantry Kitchen` (USPTO check before the cover prints).
- **Format (COLOR, user 2026-11-27):** 8.5 × 11 in, **standard color** interior, white paper, ~170–180 pp. Paperback **$32.99** (user, 2026-12-01), Kindle **$9.99** (KDP Select). Expanded Distribution ON.
- **Art:** the 96 images from `ART-TRACKER.html` live in `art/raw/<key>.png`. The tracker's jar-meal and mix names are the recipe names for those 70 recipes, and each one's `id` = the tracker key minus its `jm-`/`mx-` prefix. Placed images must be ≥ 300 DPI at printed size. A missing image is a build error, never a gap.
- **Counts:** exactly **120 mixes** and **40 jar meals**. Always written as two numbers, never "160 recipes". No two jar meals use the same set of mixes.
- **Chapter quotas:**
  - baking ~30, breakfast ~16 (at least 6 not oat-based), soup ~20, main ~22, seasoning/gravy/sauce **≤ 22**, drinks & desserts ~10
  - total mixes = 120
- **Ingredient rule:** regular US grocery baking, spice, grain, bean and pasta aisle staples only.
  - Banned: freeze-dried anything, instant refried-bean kits, home-dried eggs, home-dehydrated or jerky meat, any brand name.
  - Fresh or canned meat/veg only as optional add-ins at cooking time.
- **Shelf bands:**
  - `short` (1–3 months): any fat, whole grain, nuts or seeds
  - `standard` (6 months)
  - `long` (up to 12 months): plain grains, beans, sugar and salt-only blends in sealed containers
  - Never "years", "forever" or "indefinitely".
- **Banned words** in manuscript, cover, listing and A+:
  - testing claims: tested, kitchen-tested, foolproof, guaranteed
  - superlatives: ultimate, best, bestseller, #1, proven
  - health claims: healthy, detox, clean eating, cure
  - authorship claims: any claim the author is Amish
- **Allowed testing claim, the only one:** "carefully checked against standard home-baking ratios".
- **Never:** home canning, pressure-canned meals, or oxygen absorbers with sugar or high-moisture items.
- **Spelling and units:** US spelling; US cups/spoons **and** grams on every mix ingredient.
- **Voice:** warm, plain, practical. No fake dialect, no invented Amish characters.
- **AI disclosure:** answer Yes on KDP. Illustrations are drawings, never called photos.
- **Keywords:** no keyword may repeat a title or subtitle word; no superlatives (account posture, spec §8).
- **Git:** **the user commits** (memory `feedback_user_handles_git_commits`). Tasks end with "stop and list changed files", never `git commit`.
- **KDP:** every KDP step needs the user's explicit OK. Never touch a pricing page or "Approve" before files are final.

## Review Focus

1. **Fractions in amounts** (`1/3`, `2 1/4`, `0.33`) must render as clean typographic fractions in every place an amount appears (recipe, label, jar diagram), never `0.333…`. Owner: Task 3, `test_render_mixed_fraction`.
2. **A fat or whole-grain mix wrongly given `shelf: long`** must fail the build, not ship. Owner: Task 1, `test_fat_forces_short_band`.
3. **A jar meal pointing at a renamed or missing mix id** must stop the loader with a clear message naming both ids. Owner: Task 1, `test_jar_meal_unknown_mix`.
4. **The index adding pages and shifting every number after it** must be caught: two-pass, fixed line count, fail loudly if the page count changes. Owner: Task 7, `test_index_pass_stability`.
5. **Long recipe names overflowing a jar label or diagram** must wrap within the box, never be clipped. Owner: Task 4, `test_long_name_wraps`.

---

### Task 0: Re-check the market (gate before writing)

**Files:**
- Create: `research/LAUNCH-WAVE-RECHECK.md`

- [ ] **Step 1:** In the user's Chrome (amazon.com, Books, Sort: Newest Arrivals), run the team guide's launch-wave test (`nitch book.md` Step 2) on **"prepper pantry"** and **"amish dry mix pantry"**. Use the deep 21–180-day cohort sample where the newest 48 books are all under 30 days old. At most **2** parallel scan workers (4 froze the tab before).
- [ ] **Step 2:** Record A/B/C/D/sell rate in the file.
- [ ] **Step 3:** **Stop and report to the user** if "prepper pantry" shows A ≥ 30 with sell rate < 15%. Otherwise continue.

### Task 1: Scaffold, recipe schema and loader

**Files:**
- Create: `tools/__init__.py`, `tools/schema.py`, `tools/staples.py`, `recipes/` (empty YAML per chapter: `03-baking.yaml`, `04-breakfast.yaml`, `05-soup.yaml`, `06-main.yaml`, `07-seasoning.yaml`, `08-drinks-desserts.yaml`, `09-jar-meals.yaml`), `tests/fixtures/mini.yaml`, `tests/test_schema.py`, `README.md` (how to build)

**Interfaces:**
- Produces:
  - `load_recipes(paths: list[Path]) -> RecipeBook`
  - `RecipeBook.mixes: list[Mix]`, `RecipeBook.meals: list[JarMeal]`, `RecipeBook.by_id(id: str) -> Mix | JarMeal`
  - `Ingredient(item: str, qty: Fraction, unit: str, grams: int | None)`
  - `Mix(id, name, chapter, type, yield_text, ingredients: list[Ingredient], steps: list[str], shelf: str, container: str, to_make: ToMake, label: str, main_staple: str, tags: list[str])`
  - `ToMake(add: list[Ingredient], steps: list[str], time: str, serves: str)`
  - `JarMeal(id, name, meal: str, uses: list[str], layers: list[Ingredient], cook_stovetop: list[str], cook_slow: list[str], add_ins: list[str], shelf: str, label: str, main_staple: str)`
  - `SchemaError(Exception)`, whose message names the recipe id
- Field values:
  - `chapter` ∈ {baking, breakfast, soup, main, seasoning, drinks-desserts}
  - `meal` ∈ {breakfast, lunch, dinner}
  - `shelf` ∈ {short, standard, long}
  - `unit` ∈ {cup, tbsp, tsp, oz, lb, pinch}
  - qty parses `"2 1/4"`, `"1/3"`, `2.25` into `Fraction`
  - every mix ingredient must have `grams` (the jar-meal `layers` and `to_make.add` may omit it)

- [ ] **Step 1: Write failing tests** in `tests/test_schema.py`:
  - `test_loads_fixture`: `mini.yaml` (2 mixes + 1 jar meal) loads; `len(book.mixes) == 2`
  - `test_qty_parses_mixed_fraction`: `"2 1/4"` → `Fraction(9, 4)`
  - `test_missing_grams_rejected`: a mix ingredient without grams → `SchemaError` mentioning the id
  - `test_jar_meal_unknown_mix`: a meal using `"no-such-mix"` → `SchemaError` whose message contains both the meal id and `no-such-mix`
  - `test_duplicate_id_rejected`
  - `test_banned_ingredient_rejected`: item `"freeze-dried chicken"` → `SchemaError`; also `"instant refried beans"` and `"jerky"`
  - `test_brand_name_rejected`: item `"Bisquick"` → `SchemaError` (brand list in `staples.py`)
  - `test_fat_forces_short_band`: an ingredient matching `staples.SHORT_LIFE` (butter powder, shortening, oil, whole wheat flour, nuts, seeds, cheese powder) with `shelf: long` or `standard` → `SchemaError`
- [ ] **Step 2:** Run `pytest tests/test_schema.py -v`. Expected: FAIL (module missing).
- [ ] **Step 3:** Implement `tools/staples.py`:
  - `BANNED_PATTERNS: list[re.Pattern]`
  - `BRANDS: set[str]` (seed: Bisquick, Jiffy, Knorr, Lipton, McCormick, Hidden Valley, Carnation, Nestle, Hershey, Kraft, Velveeta, Ball, Presto, Nesco, Mylar, Instant Pot, Crock-Pot)
  - `SHORT_LIFE: list[re.Pattern]`
- [ ] **Step 4:** Implement `tools/schema.py` with dataclasses and `load_recipes`. Validate everything above in one pass, then raise one `SchemaError` listing all problems.
- [ ] **Step 5:** Run `pytest tests/test_schema.py -v`. Expected: all PASS.
- [ ] **Step 6:** Stop; list changed files for the user to commit.

### Task 2: Ratio checker

**Files:**
- Create: `tools/ratio_check.py`, `tools/ratios.yaml`, `research/RATIO-SOURCES.md`, `tests/test_ratio_check.py`

**Interfaces:**
- Consumes: `RecipeBook`, `Mix`, `JarMeal` (Task 1)
- Produces:
  - `check_recipe(r: Mix | JarMeal, rules: dict) -> list[str]` (problems; empty = OK)
  - `check_book(book: RecipeBook, rules: dict) -> dict[str, list[str]]`
  - CLI: `python -m tools.ratio_check recipes/*.yaml` exits 1 on any problem
- `ratios.yaml` maps each `type` (biscuit, pancake, muffin, cornbread, pie-crust, cookie, brownie, cake, rice-meal, pasta-meal, bean-soup, gravy, seasoning-blend, cocoa, …) to ranges.
  - Each range cites a row in `RATIO-SOURCES.md`.
  - Sources: standard published baking references and USDA/extension publications, found by web search and recorded with URL and date.
- Pinned starter ranges (keep unless a cited source says otherwise):
  - biscuit: baking powder 1–2.5 tsp per cup flour; salt 0.25–0.75 tsp per cup flour
  - pancake: baking powder 1–2.5 tsp per cup flour
  - rice-meal: water : long-grain white rice 1.75–2.5 by volume
  - pasta-meal: liquid ≥ 2 cups per 4 oz dry pasta for one-pot cooking
- A `type` with no rule in `ratios.yaml` is itself a problem ("no rule for type X"), so nothing slips through unchecked.

- [ ] **Step 1: Write failing tests:**
  - `test_good_biscuit_passes` (2 cups flour, 1 tbsp baking powder, ½ tsp salt → `[]`)
  - `test_low_leavening_flagged` (2 cups flour, ½ tsp baking powder → one problem naming "baking powder")
  - `test_rice_meal_water_ratio` (1 cup rice + 4 cups water → flagged)
  - `test_unknown_type_flagged`
  - `test_converts_tbsp_to_tsp` (1 tbsp = 3 tsp in the per-cup math)
- [ ] **Step 2:** Run `pytest tests/test_ratio_check.py -v`. Expected: FAIL.
- [ ] **Step 3:** Research and write `RATIO-SOURCES.md` (≥ 1 source per type) and `ratios.yaml`.
- [ ] **Step 4:** Implement `check_recipe` / `check_book` / CLI. Convert volumes with a small unit table (cup = 16 tbsp = 48 tsp).
- [ ] **Step 5:** Run the tests. Expected: PASS.
- [ ] **Step 6:** Stop; list changed files.

### Task 3: Recipe renderer (data → markdown pages)

**Files:**
- Create: `tools/render.py`, `templates/` (none needed if f-strings suffice), `tests/test_render.py`

**Interfaces:**
- Consumes: `RecipeBook` (Task 1); `jar_svg_path(meal_id: str) -> Path` (Task 4) for image links
- Produces:
  - `fmt_qty(q: Fraction) -> str`
  - `render_mix(m: Mix, book: RecipeBook) -> str`
  - `render_meal(j: JarMeal, book: RecipeBook) -> str`
  - `render_chapter(chapter: str, book: RecipeBook, intro_md: str) -> str`
  - CLI `python -m tools.render` writes `manuscript/30-…` to `manuscript/39-…` generated chapter files (one per chapter + jar meals), each starting with the hand-written intro from `prose/<chapter>-intro.md`
- Recipe page order (spec §4), each section with a fixed heading:
  1. name (H2, with a stable anchor `{#r-<id>}` used by the index)
  2. yield
  3. **The Mix** (table: amount in US units | grams | ingredient)
  4. **Make the Mix**
  5. **Storage** (container + band text + "keep cool and dry")
  6. **To Make** (add list, steps, time, serves)
  7. **Label** line
  8. **Used in** (names of jar meals that use this mix, from the data)
- Jar meal pages also have the diagram image, stovetop and slow-cooker steps, and optional add-ins marked "(optional, add when cooking)".
- Band text, verbatim:
  - short = "Best used within 1–3 months."
  - standard = "Best used within 6 months."
  - long = "Best used within 12 months when sealed."

- [ ] **Step 1: Write failing tests:**
  - `test_render_mixed_fraction`: `fmt_qty(Fraction(9,4)) == "2 ¼"`; `fmt_qty(Fraction(1,3)) == "⅓"`; `fmt_qty(Fraction(5,1)) == "5"`
  - `test_mix_has_all_sections`: rendered text contains each of the 7 section headings in order
  - `test_used_in_lists_meals`
  - `test_band_text_exact`
  - `test_anchor_present` (`{#r-biscuit-mix}`)
- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement. Fractions outside ¼ ⅓ ½ ⅔ ¾ ⅛ ⅜ ⅝ ⅞ fall back to "n/d".
- [ ] **Step 4:** Run. Expected: PASS.
- [ ] **Step 5:** Stop; list changed files.

### Task 4: Jar-layer diagrams and labels

**Files:**
- Create: `tools/jar_diagram.py`, `tools/labels.py`, `tests/test_jar_diagram.py`, output dirs `figures/jars/`, `figures/labels/`

**Interfaces:**
- Consumes: `JarMeal`, `Mix`, `fmt_qty` (Tasks 1 and 3)
- Produces:
  - `draw_jar(meal: JarMeal) -> str` (SVG text)
  - `jar_svg_path(meal_id: str) -> Path` → `figures/jars/<id>.svg`
  - `render_label_sheet(items: list[Mix | JarMeal]) -> str` (markdown/HTML of a 2-page grid of label boxes, ~2.5 × 1.5 in each, for the back matter)
  - CLI writes all SVGs
- Jar SVG: quart mason-jar outline, layers stacked bottom-up in `layers` order, each band labelled `qty unit item` with callouts outside the jar (labels never overlap the fill). Soft color fills from the art palette (butter yellow, barn red, sage green, cream, honey, walnut), assigned by `main_staple` so the same ingredient always gets the same color. Dark-brown outlines. viewBox fixed at 440×420.

- [ ] **Step 1: Write failing tests:**
  - `test_one_band_per_layer`
  - `test_svg_valid_xml` (parses with `xml.etree`)
  - `test_long_name_wraps`: an item name of 60 chars produces ≥ 2 `<tspan>` lines and no text x-extent beyond the jar width (estimate 6.5 px per char at the set font size)
  - `test_label_count`: 12 items → 12 label boxes
- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement.
- [ ] **Step 4:** Run. Expected: PASS.
- [ ] **Step 5:** Stop; list changed files.

### Task 5: Book build script and print styles

**Files:**
- Create: `generate_book.py`, `kdp_style.css`, `tests/test_build.py`
- Reference: `../../Mindful-Drinking-Workbook/generate_book.py` (pattern) and `../../EnrolledAgent/Book-03-Part3-Representation/generate_book.py` (`find_pandoc`, `MANUSCRIPT_DIR_OVERRIDE`)

**Interfaces:**
- Consumes: the CLIs of Tasks 3 and 4, which it runs first so outputs are never stale (memory `feedback_build_tool_traps`)
- Produces:
  - `python generate_book.py [--pdf|--docx|--all]` → `output/AmishPantry-Book1-interior.pdf`, `output/AmishPantry-Book1-Kindle.docx`
  - `CHAPTER_ORDER: list[str]` (literal list, so `build_toc.py` can read it)
  - `MANUSCRIPT_DIR_OVERRIDE` env honored
- CSS:
  - `@page { size: 8.5in 11in; }`
  - margins: inside 0.75 in, outside 0.5 in, top/bottom 0.6 in. KDP needs ≥ 0.5 in inside for 151–300 pp; using 0.75 for safety.
  - running footer page numbers
  - each recipe starts on a new page only if under ⅓ of the page remains (`break-inside: avoid` on the recipe block)
  - chapter openers on a right-hand page
  - fonts embedded (serif body, one sans for headings), body 11 pt
  - color accents (barn red rules, sage boxes)
  - images: chapter openers full-bleed-safe (no bleed: kept inside margins, to avoid KDP bleed rules); recipe images 7 in wide at the top of the recipe page
  - `image_dpi_check(html) -> list[str]` fails the build for any image under 300 DPI at its printed width, or any `src` that does not exist

- [ ] **Step 1: Write failing tests:**
  - `test_pdf_page_size`: build with fixture data → first page MediaBox is 612 × 792 pt (read with `pdfinfo`)
  - `test_html_rebuilt_every_time`: `--pdf` alone regenerates HTML (mtime newer than the run start)
  - `test_override_dir_used`
- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement. The `--pdf` path always rebuilds HTML first.
- [ ] **Step 4:** Run. Expected: PASS.
- [ ] **Step 5:** Stop; list changed files.

### Task 6: Back-matter generators

**Files:**
- Create: `tools/backmatter.py`, `tests/test_backmatter.py`

**Interfaces:**
- Consumes: `RecipeBook`, `render_label_sheet` (Task 4)
- Produces:
  - `mix_finder(book) -> str` (markdown table: Recipe | Kind | Meal/Chapter | Main staple | Shelf band | Page, with Page filled by Task 7)
  - `shelf_summary(book) -> str` (one page: band → list of recipe names)
  - CLI writes `manuscript/90-mix-finder.md`, `91-shelf-life.md`, `92-labels.md`
- Measurement and substitution charts are hand-written prose (`prose/93-charts.md`), not generated.

- [ ] **Step 1: Write failing tests:**
  - `test_finder_has_every_recipe` (row count == mixes + meals)
  - `test_finder_sorted_by_chapter_then_name`
  - `test_shelf_summary_groups_by_band`
- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement.
- [ ] **Step 4:** Run. Expected: PASS.
- [ ] **Step 5:** Stop; list changed files.

### Task 7: Page-numbered index (two-pass)

**Files:**
- Create: `tools/index_build.py`, `tests/test_index.py`

**Interfaces:**
- Consumes: `RecipeBook`, the `generate_book.py` CLI, the `{#r-<id>}` anchors (Task 3)
- Produces:
  - `build_index(book_dir: Path) -> None` writes `manuscript/95-index.md` and fills the Page column of `90-mix-finder.md`
  - two parts: **By Recipe** (A–Z) and **By Main Ingredient** (staple → recipes)
- Algorithm (same approach as `/build_toc.py`):
  1. Write placeholders with the **final line count** and `000` page numbers.
  2. Build the PDF.
  3. Locate each recipe's page by finding its exact heading text with `pdftotext -layout` page by page (normalize quotes and dashes as `build_toc.py` `norm()` does).
  4. Rewrite with real numbers, same line count.
  5. Rebuild.
  6. **Fail** if the page count differs between builds, or if any recipe is not found exactly once as a heading.

- [ ] **Step 1: Write failing tests** (fixture of 6 recipes):
  - `test_index_pass_stability` (page count equal across passes)
  - `test_every_entry_resolves` (no `000` left)
  - `test_page_matches_heading`: for 3 sampled entries, `pdftotext -f N -l N` contains the recipe name
  - `test_missing_heading_fails` (rename a heading → raises)
- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement.
- [ ] **Step 4:** Run. Expected: PASS.
- [ ] **Step 5:** Stop; list changed files.

### Task 8: QA gate

**Files:**
- Create: `qa/run_all.sh`, `qa/counts.py`, `qa/claims.py`, `qa/spelling.py`, `qa/tests/test_qa.py`

**Interfaces:**
- Consumes: `RecipeBook`, built PDF (`pdftotext`), `manuscript/`, `KDP-LISTING.md`
- Produces: `bash qa/run_all.sh` exits non-zero on any failure, printing one line per problem. It also runs `pytest`, `python -m tools.ratio_check`, `counts.py`, `claims.py`, `spelling.py`.

**Checks:**
- `counts.py`:
  - mixes == 120, meals == 40
  - seasoning chapter ≤ 22
  - breakfast chapter has ≥ 6 recipes whose main_staple ≠ oats
  - no two meals have the same `set(uses)`
  - every mix is used by ≥ 0 meals (report the unused count, don't fail)
  - "120" and "40" appear in the title/subtitle strings in `KDP-LISTING.md` and on the cover text file `cover/COVER-TEXT.md`
  - the string "160 recipes" appears nowhere
- `claims.py`: banned-word regexes from Global Constraints (case-insensitive, word-bounded) over the PDF text, manuscript, listing, cover text and A+ text; also "years", "forever" and "indefinitely" within 6 words of "store|shelf|last"; also `[VERIFY]` and `TODO`.
- `spelling.py`: British-spelling list (colour, flavour, favourite, centre, litre, metre, grey, mould, programme, licence, organise/-ise verbs) over the PDF text (memory `feedback_us_spelling_default`).

- [ ] **Step 1: Write failing tests** in `qa/tests/test_qa.py`:
  - `test_flags_160_recipes`
  - `test_flags_kitchen_tested`
  - `test_flags_shelf_years`
  - `test_flags_colour`
  - `test_flags_duplicate_meal_uses`
  - `test_clean_fixture_passes`
- [ ] **Step 2:** Run. Expected: FAIL.
- [ ] **Step 3:** Implement.
- [ ] **Step 4:** Run. Expected: PASS.
- [ ] **Step 5:** Stop; list changed files.

### Task 9: Prose chapters and safety research

**Files:**
- Create:
  - `research/FOOD-SAFETY-SOURCES.md`
  - `prose/00-front-matter.md` (title page, copyright + disclaimer, how to use this book)
  - `prose/01-plain-pantry-way.md`
  - `prose/02-storing-mixes-safely.md` (includes the full Shelf-Life Chart)
  - `prose/<chapter>-intro.md` ×7
  - `prose/10-gift-jars-and-plans.md`
  - `prose/93-charts.md`
  - `prose/99-about.md` (author bio + series teaser)
  - `PEN-NAME-PROFILE.md`

- [ ] **Step 1:** Research USDA / National Center for Home Food Preservation / extension guidance on:
  - dry-goods storage
  - oxygen absorbers (not with sugar or moist foods)
  - fat rancidity and whole-grain flour shelf life
  - non-fat dry milk storage
  - raw-flour safety

  Record each source with URL and date in `FOOD-SAFETY-SOURCES.md`. Every number in Chapter 2 must trace to a row there.
- [ ] **Step 2:** Write the prose files per spec §4.
  - The copyright page carries the disclaimer: general information, follow package directions, allergy note, "When in doubt, throw it out."
  - The bio says Ruth Ann Harlow is a home cook who loves plain, thrifty, Pennsylvania-Dutch-style cooking. **No claim of being Amish.**
- [ ] **Step 3:** Run `bash qa/run_all.sh` (claims and spelling). Expected: no prose findings.
- [ ] **Step 4:** Stop; list changed files.

### Task 10: The 120 mixes (recipe data)

**Files:**
- Modify: `recipes/03-baking.yaml` … `recipes/08-drinks-desserts.yaml`

- [ ] **Step 1:** Write the baking (~30) and breakfast (~16) mixes.
  - Include PA-Dutch-style whoopie pie and shoofly crumb mixes.
  - Breakfast must have ≥ 6 not oat-based.
- [ ] **Step 2:** Run `python -m tools.ratio_check recipes/*.yaml` and `pytest`. Expected: 0 problems. Fix the recipe, never the rule, unless a cited source supports the change.
- [ ] **Step 3:** Write the soup (~20), main (~22), seasoning (≤ 22) and drinks & desserts (~10) mixes to reach exactly 120.
- [ ] **Step 4:** Run `bash qa/run_all.sh` (the counts check will report meals = 0 until Task 11). Expected: all non-meal checks pass.
- [ ] **Step 5:** Stop; list changed files.

### Task 11: The 40 jar meals, illustrations and the full build

**Files:**
- Modify: `recipes/09-jar-meals.yaml`
- Uses: `art/raw/*.png` (96 images generated by the user from ART-TRACKER.html, upscaled 2×). The interior does not build until all images referenced by the manuscript exist.
- Output: `output/AmishPantry-Book1-interior.pdf`, `output/AmishPantry-Book1-Kindle.docx`

- [ ] **Step 1:** Write 40 jar meals (breakfast, lunch, dinner), each using a unique set of mixes, with stovetop and slow-cooker steps.
- [ ] **Step 2:** Wire the art in: chapter openers into the prose files, `jm-*` images into jar-meal pages, `mx-*` images into the 30 headline mix pages, how-to images into Chapters 2, 9 and 10. Run the image DPI check.
- [ ] **Step 3:** Run `python generate_book.py --all`, then `python -m tools.index_build`, then `bash qa/run_all.sh`. Expected: all PASS; the page count is printed, and the expected royalty at $19.99 is about $8.
- [ ] **Step 4:** Run `/home/development1/Desktop/kbp/fix_docx_toc.py` on the Kindle DOCX (memory `feedback_pandoc_docx_toc_empty`).
- [ ] **Step 5:** **Render and look.** Convert 12 sample pages to PNG (title, copyright, a chapter opener, 3 mixes, 2 jar meals, finder, shelf chart, labels, index) with `pdftoppm -r 60` and inspect them. Check:
  - no clipped text
  - tables fit
  - diagrams readable
  - gutter clear
- [ ] **Step 6:** Stop; list changed files and report the page count.

### Task 12: Cover (user approval required)

**Files:**
- Create: `cover/PHOTO-LICENCE.md`, `cover/COVER-TEXT.md`, `cover/compose_cover.py` (adapt the repo's existing `compose_cover.py` pattern from the CDL books), outputs `cover/…-wrap.pdf`, `cover/…-ebook.jpg`

- [ ] **Step 1:** Search Pexels and Unsplash for 3–4 **text-free**, high-resolution photos (mason jars of dry mixes, a pantry shelf). **Show the user the links. Download only the one they pick** (downloads need their OK). Record the licence.
- [ ] **Step 2:** Compose the wrap (KDP cover calculator for the final page count, cream paper):
  - huge title; "120 Mixes & 40 Jar Meals" badge; author; series name
  - spine text 0.375 in clear of the trims (measure rendered pixels, memory `feedback_kdp_spine_text_clearance`)
  - barcode corner clear, no white box
- [ ] **Step 3:** Render the front at full size and at 150 px. Show 2–3 concepts. **Wait for the user's explicit OK on the final wrap.**
- [ ] **Step 4:** Run `bash qa/run_all.sh` (it scans `COVER-TEXT.md`). Expected: PASS.
- [ ] **Step 5:** Stop; list changed files.

### Task 13: Listing, A+ and upload

**Files:**
- Create: `KDP-LISTING.md`, `aplus/` (3–5 module images via `../../make_aplus_images.py` pattern), `KDP-UPLOAD-CHECKLIST.md`

- [ ] **Step 1:** Keywords.
  - Verify each candidate from spec §8 with Amazon autocomplete and the "books in top 10, All departments ≥ 5" test.
  - Drop any that fail; **no title or subtitle words**.
  - Record the evidence.
- [ ] **Step 2:** Categories. Open each candidate's Best Sellers list and read the #30 book's overall BSR. Pick 3 that are truthful and shallow (#30 at #15,000 or worse); record the full paths.
- [ ] **Step 3:** Description in plain HTML. No `<` or `>` characters in the text (memory `reference_kdp_description_html_tags`). Lead with: full index, everyday staples, real meals, storage chart.
- [ ] **Step 4:** A+ modules: mix-finder sample, jar label sample, shelf-life chart, series row.
- [ ] **Step 5:** Re-run Task 0's launch-wave check (the second re-check). Stop if the gate fails.
- [ ] **Step 6:** Run `bash qa/run_all.sh`. Expected: PASS.
- [ ] **Step 7:** **Upload only with the user's explicit OK at each KDP step.**
  - Submit Tue–Thu, 9am–4pm US Eastern.
  - Answer the AI question Yes and re-check the prefilled answers.
  - Never open a pricing page or click "Approve" until files are final.
  - Read the "Uploaded on…" stamp. If KDP rejects the EPUB, upload the DOCX.
- [ ] **Step 8:** Record the IDs, ISBN and royalties in `KDP-LISTING.md` and memory.
