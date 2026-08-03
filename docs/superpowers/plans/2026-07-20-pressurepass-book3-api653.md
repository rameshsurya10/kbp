# PressurePass Book 3 — API 653 Aboveground Storage Tank Inspector Exam Prep — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a print- and Kindle-ready API 653 Aboveground Storage Tank Inspector exam study guide (745 items = 685 MCQ + 60 flashcards) that mirrors the real exam's closed/open-book split, owns the calculation-workshop differentiator, is copyright-clean (zero API/ASME text or tables), and is SME-gated before publish. **Final book of the PressurePass series.**

**Design source of truth:** `docs/superpowers/specs/2026-07-20-pressurepass-book3-api653-design.md`. Chapter scope tracks the official, currently-live API 653 BOK (March/July/Nov 2026 cycle), fetched from api.org and saved at `.superpowers/sdd/API653-BOK-2026.txt`.

**Architecture:** Clone the published Book 2 (API 570) pipeline verbatim (copy scripts + CSS + Montserrat fonts from `PressurePass-API/Book-02-Piping/`, edit header constants only). Five parts: exam decoded → closed-book core → calculation bench → open-book navigation → simulation. API-653 transplant of the proven model; content differs, mechanics do not.

**Tech stack:** Python 3, pandoc 3.x (vendored under sibling books' `pandoc-temp/`), WeasyPrint, Pillow/NumPy. No new dependencies.

## Global Constraints

- **HARD RULE — zero copyright reproduction:** No text or tables from API 653, API 650, API RP 571/575/576/577/651/652, ASME V, or ASME IX — not a sentence, not a close paraphrase, not a reproduced table (including one row of API 653 Table 4.2 joint-efficiency values, an API 650 allowable-stress value, or a settlement-acceptance table). Drills cite paragraph/table/annex **numbers** and **topics** only; every numeric input is stated in the problem stem; worked examples run on invented values.
- **Disclaimers required** in front matter: not affiliated with/authorized by/endorsed by/sponsored by API, ASME, or ASM International; nominative use of "API 653" only; no reproduced text.
- **`[VERIFY]` discipline:** every real paragraph/table/annex **location**, exam counts/timing/windows, pass rates, eligibility, effectivity editions, damage-mechanism scope → inline `[VERIFY]`, on body/keyed-option lines only, **NEVER on a wrong distractor**. Tags are an answer leak → stripped for publish via `strip_verify.py`.
- **Two source-of-truth rules for numbers:** real-code/exam claims → `[VERIFY]` + `SME-PUNCHLIST.md` row; drills on the invented **"PressurePass Practice Tank File"** use its end-of-file VALUES-INDEX as source of truth (no `[VERIFY]`, must be internally consistent, stems self-contained). Tag such drills "(Practice Tank File)".
- **Units:** every calc chapter teaches and drills BOTH US customary and SI; note some API 653 tables are single-unit and must be used as the question presents.
- **Author / pen name:** `Cole Brandt` (exact).  **Trim:** 6×9. **Reading level:** Grade 8–10 technical.
- **Slug:** `API653-Inspector`.  **Folder:** `PressurePass-API/Book-03-Tanks/`.  **Internal TITLE:** `API 653 Exam Prep 2026-2027` (KDP marketing title must match the cover — do NOT use "Study Guide", per the Book-2 lesson).
- **Publish position:** Book 3 of 3 (final). Cross-sell to WeldPass + Books 1 & 2 (both PUBLISHED) — "completes the series", no dates on nothing-forward.
- **Item target:** 745 total (685 MCQ + 60 flashcards); per-chapter budgets below (MCQ sum = 685).
- **MCQ format:** `**Qn.** stem` + `A.`–`D.` options (no all/none-of-above); key `**Qn: X** rationale` (calc items: full worked dual-unit solution). Item-count regex is STEMS-ONLY `^\*\*Q\d+\.`; Practice-Tank-File headings must not match it.
- **Answer-key balance:** ~25% each A/B/C/D with D present; no run >2; no repeated 4-letter window at ANY positions.
- **GAMEABILITY DEFENSES (bake in from Task 1 — Book 1 & 2 paid for finding these late):** keyed-longest ≤35% measured by a **>10%-margin** metric (strict "unique-max" is noise on near-ties — pair it with mean key/distractor lengths); no em-dash/parenthetical/caption appearing only on keyed options (per-item asymmetry is the real tell); absolutes (always/never/only/entirely/exclusively) measured as **RATES** (1 key vs 3 distractors → raw 1:3 IS parity) and not concentrated on either side; distractors wrong on SUBSTANCE.
- **Teaching beats:** `**what it is.**` / `**why it matters.**` / `**on the test.**` / `**memory hook.**`. Damage-mechanism template (Ch 5): what it is / where it lives / what it looks like / critical factors / on the test / memory hook.
- **Conventions file:** `.superpowers/sdd/PP653-DRAFTING-CONVENTIONS.md` (controller creates before Task 1, cloned from `PP570-DRAFTING-CONVENTIONS.md` with API-653 facts). Every drafter reads it first.
- **Git:** user commits manually. Do NOT run `git add`/`git commit`. "Report task complete for user commit" = stop and report.
- **No publish/upload actions anywhere.** Light Gate 0 + SME gate first. **Do NOT introduce `format_cover.py`.**
- **Independent review writes its OWN scripts** (numeric recomputation, gameability, copyright n-gram) — never trust the implementer's reported numbers (Book 2: an implementer fabricated length numbers and another's script passed a Critical arithmetic error).

---

## File Structure

All paths under `PressurePass-API/Book-03-Tanks/`. Scripts/CSS/fonts cloned from `Book-02-Piping/`. Manuscript file list (CHAPTER_ORDER) with MCQ budget:

```
00-front-matter.md                     —   title, disclaimers, how-to-use, 8-week study plan
# Part 1
01-exam-decoded.md                     15  170/140, 110 CB + 60 OB, 7.5-h day, March/Jul/Nov windows,
                                           eligibility, effectivity system, excluded-topics list as strategy
# Part 2 — closed-book core
02-api653-code-core.md                 35  API 653 scope, defs, inspection types & intervals, suitability-for-service
02b-repair-alteration-reconstruction.md 30 API 653 repair/alteration/reconstruction/rerating authority chain
                                           (replaces Book 2's PCC-2 chapter — API 653 handles repair itself)
03-inspection-practice-575.md          40  API 575 AST inspection: external/internal, floor/shell/roof/appurtenances, MRT
04-data-eval-records.md                25  data evaluation, corrosion monitoring, records & reports
04b-mixed-review-1.md                  20  Ch 1–3 + 2b
05-damage-mechanisms.md                35  the 10 BOK-listed API 571 tank mechanisms + Section 2 terms
06-cathodic-protection-651.md          30  API RP 651 cathodic protection (tank-unique)
07-linings-652.md                      20  API RP 652 tank-bottom linings (tank-unique)
08-relief-and-welding.md               30  RP 576 §4.3.2/6.7 (weight-loaded PV valve, minimal) + RP 577 welding
09-wps-pqr-workshop.md                 35  Section IX WPS/PQR/WPQ review (no heat-treatment per BOK)
09b-mixed-review-2.md                  20  Ch 5–9
10-nde-methods.md                      30  ASME V Articles 1, 2, 6, 7 (yoke/prod), 23 (SE-797)
10b-mixed-review-3.md                  20  Ch 6–10
# Part 3 — calculation bench
12-calc-bench-core.md                  45  stations 1–5: metal loss/corrosion averaging/remaining life/interval ·
                                           joint efficiency E · max fill height H=SEt/(2.6DG) · weld sizes · hot tapping
12b-calc-bench-advanced.md             35  stations 6–9: settlement evaluation (cosine-curve/edge) · settlement points ·
                                           impact-exemption · existing-shell minimum thickness
# Part 4 — open-book navigation
13-navigation-maps.md                  50  what-lives-where maps for all 10 documents + timed find-the-paragraph drills
# Appendix dataset
19-practice-tank-file.md               —   invented tank: shell courses, bottom readings, settlement survey, VALUES-INDEX
# Part 5 — simulation
21-sim-exam-closed-book.md             110 timed 2.75 h
22-sim-exam-open-book.md               60  timed 3.75 h
24-rapid-fire-drill.md                 60  one-line flashcards (last-night cram)
99-back-matter.md                      —   formula card, unit sheet, glossary, checklist, cross-sell (Books 1&2 + WeldPass)
```

Budget arithmetic (MCQ): 15 +35+30+40+25+20 +35+30+20+30+35+20+30+20 +45+35 +50 +110+60 = **685** MCQ + 60 flashcards = **745**.

---

## Task 1 — Scaffold folder + tooling + smoke build

**Files:** Create `PressurePass-API/Book-03-Tanks/{manuscript,cover,output}/`; copy all `*.py` + `*.css` and `cover/fonts/` from `Book-02-Piping/`; Modify `Book-03-Tanks/generate_book.py`; create stub `00-front-matter.md` + `01-exam-decoded.md`.

- [ ] **Step 1:** Create folder tree; copy `generate_book.py`, `compose_cover.py`, `compose_paperback.py`, `strip_verify.py`, `kdp_style.css`, and the whole `cover/fonts/` dir (Anton, Oswald, Montserrat-Bold/SemiBold/Medium/Regular) from `Book-02-Piping/`.
- [ ] **Step 2:** Edit `generate_book.py` constants ONLY: `TITLE = "API 653 Exam Prep 2026-2027"`, `SUBTITLE` = the tank subtitle (Task 2), `AUTHOR = "Cole Brandt"`, `SLUG = "API653-Inspector"`, `CHAPTER_ORDER` = the 23-file list above, `SMOKE_ORDER = ["00-front-matter.md","01-exam-decoded.md"]`. Leave all build logic, regexes, and pandoc-path resolution untouched.
- [ ] **Step 3:** Write minimal `00-front-matter.md` (`# API 653 Exam Prep 2026-2027`) + `01-exam-decoded.md` stub (one `##` + one `**Q1.**`/`A.`–`D.`/`**Q1: B**` block).
- [ ] **Step 4:** Run `python3 generate_book.py --smoke`; verify pandoc + WeasyPrint resolve and a PDF lands in `output/`, no traceback.
- [ ] **Step 5:** Verify the constants diff vs Book 2's `generate_book.py` is ONLY those constants (diff + eyeball, 0 logic lines). Report task complete for user commit.

## Task 2 — Book-level docs

**Files:** Create `CONTENT-OUTLINE.md`, `SME-PUNCHLIST.md`, `KDP-LISTING.md`.

- [ ] **Step 1:** `CONTENT-OUTLINE.md`: series header (Book 3 of 3), HARD RULE block (all 10 in-scope docs named), the reading-order table above verbatim, teaching-beat + MCQ format blocks, item total 745 (685 + 60). Verify budgets sum to 685 MCQ; state the sum.
- [ ] **Step 2:** `SME-PUNCHLIST.md` (mirror Book 2 header incl. account-posture paragraph), empty table + seed rows all Cleared=No: Gate 0 (light effectivity re-check); exam format (170/140/110/60, 2.75/3.75 h, 7.5-h day, 45-min lunch); **windows March/July/November**; eligibility ladder; pass-rate guard (assert none); the **10-mechanism** RP 571 list (para numbers 3.8/3.11/3.14/3.15/3.19/3.22/3.28/3.45/3.57/3.62 + Section 2); reference editions (API 653/650/RP 571/575/576[§4.3.2+6.7]/577/651/652, ASME V, ASME IX); ASME V article scope (1,2,6[App II],7[yoke/prod, excl T-765/766],23[SE-797]); Section IX no-heat-treatment limit; both-units + single-unit-table note; the 9 calc-category locations (API 653 §4/§6, API 575 §7.1/7.2, joint-eff Table 4.2/API 650 §8.1, max-fill-height 4.3.3.1, settlement Annex B, etc.); RP 651 "not examined on" exclusion; blanket row for Ch 13 + both sims.
- [ ] **Step 3:** `KDP-LISTING.md`: KDP title `API 653 Exam Prep 2026-2027` (matches cover); subtitle `Aboveground Storage Tank Inspector — 685 Practice Questions, Calculation Workshop & 2 Simulated Exams`; 7 long-tail keywords all `[VERIFY market]` (`api 653 practice test questions and answers`, `aboveground storage tank inspection`, `api 650 welded steel tanks exam`, `tank settlement evaluation`, `api 510 570 inspector study`, `tank shell corrosion remaining life`, `api icp authorized tank inspector`); 2 categories `[VERIFY]` (Test Preparation; Engineering › Industrial/Petrochemical); description hook (navigate/calculate/pass); **PB $41.99 / Kindle $9.99 + KDP Select**; API/ASME disclaimer; NO pass-rate figure; keep description ≤4000 chars.
- [ ] **Step 4:** Verify outline budgets sum to 685 MCQ. Report task complete for user commit.

## Task 3 — Front matter + Ch 1 (exam decoded)

**Files:** Create/replace `manuscript/00-front-matter.md`, `manuscript/01-exam-decoded.md`.

- [ ] **Step 1:** `00-front-matter.md`: title page, copyright, **3 disclaimers** (API/ASME/ASM non-affiliation; no-reproduced-text; study-current-editions notice), how-to-use (first-timer/retaker/calc-weak), 8-week study plan.
- [ ] **Step 2:** `01-exam-decoded.md` (15 Q): exam-day anatomy (7.5 h, 110 CB + 60 OB, 45-min lunch, 170/140); **March/July/November windows** (NOT 510's Jan/May/Sep or 570's Feb/Jun/Oct — highest cross-contamination risk); CB/OB strategy; effectivity-sheet system; eligibility ladder; scoring/pass-rate reality (no numeric figure); the excluded-topics lists as a scope weapon; on-screen PDF navigation. Every real number `[VERIFY]` + punchlist row.
- [ ] **Step 3:** Build; verify rendering, 3 disclaimers present, count = 15 (`grep -c '^\*\*Q[0-9]\+\.'`); grep for "Jan/May/Sep" and "Feb/Jun/Oct" (must be absent from rendered body); copyright self-scan. Report complete.

## Task 4 — API 653 code core + repair + AST inspection (Ch 2, 2b, 3)

**Files:** Create `02-api653-code-core.md` (35), `02b-repair-alteration-reconstruction.md` (30), `03-inspection-practice-575.md` (40).

- [ ] **Step 1:** `02-api653-code-core.md` (35): API 653 scope, definitions, owner/operator & inspector roles, inspection types & intervals, suitability-for-service concept. Locations `[VERIFY]` + punchlist.
- [ ] **Step 2:** `02b-repair-alteration-reconstruction.md` (30): the API 653 repair/alteration/reconstruction/rerating authority chain and methods (this REPLACES Book 2's PCC-2 chapter — API 653 covers repair internally; there is NO PCC-2 or B16.5 in this book).
- [ ] **Step 3:** `03-inspection-practice-575.md` (40): API RP 575 AST inspection practices — external/internal inspection, floor/shell/roof/appurtenance inspection, minimum-remaining-thickness (MRT) practice, inspection intervals. This is the tank analog of Book 2's RP 574 chapter (do NOT reference RP 574/572).
- [ ] **Step 4:** Build; per-file counts (35/30/40); 6-gram copyright self-scan vs `API653-BOK-2026.txt`; gameability self-check (report tally / keyed-longest >10%-margin / em-dash k:d / absolutes k:d per file); grep no Book-1/2 contamination (no B31.3, RP 574, PCC-2, ASME VIII); 0 distractor `[VERIFY]`. Append punchlist rows. Report complete.

## Task 5 — Data/records + Mixed Review 1 + damage mechanisms (Ch 4, 4b, 5)

**Files:** Create `04-data-eval-records.md` (25), `04b-mixed-review-1.md` (20), `05-damage-mechanisms.md` (35).

- [ ] **Step 1:** `04-data-eval-records.md` (25): data-evaluation, corrosion monitoring, records & reports.
- [ ] **Step 2:** `04b-mixed-review-1.md` (20): spanning Ch 1–3 + 2b.
- [ ] **Step 3:** `05-damage-mechanisms.md` (35): EXACTLY the 10 BOK-listed API 571 tank mechanisms on the damage-mechanism template — Atmospheric Corrosion (3.8), Brittle Fracture (3.11), Caustic Corrosion (3.14), Caustic SCC (3.15), Concentration Cell Corrosion (3.19), CUI (3.22), Ethanol SCC (3.28), MIC (3.45), Soil Corrosion (3.57), Sulfuric Acid Corrosion (3.62) + Section 2 terms. Verify the list against `API653-BOK-2026.txt` yourself — a wrong list (adding a vessel/piping-only mechanism, or dropping one) is a Critical defect. Original descriptions from general corrosion-engineering knowledge; no RP 571 phrasing; list membership `[VERIFY]`.
- [ ] **Step 4:** Build; counts (25/20/35); confirm exactly 10 mechanisms; copyright scan; gameability numbers; 0 distractor `[VERIFY]`. Report complete.

## Task 6 — Cathodic protection + linings + relief/welding (Ch 6, 7, 8)

**Files:** Create `06-cathodic-protection-651.md` (30), `07-linings-652.md` (20), `08-relief-and-welding.md` (30).

- [ ] **Step 1:** `06-cathodic-protection-651.md` (30): API RP 651 — corrosion of aboveground steel tanks, CP methods (galvanic/impressed-current), monitoring/criteria, and the RP 651 "not examined on" exclusion taught as scope. Tank-unique chapter (no analog in Books 1–2).
- [ ] **Step 2:** `07-linings-652.md` (20): API RP 652 — tank-bottom lining types, selection, surface prep, inspection. Tank-unique chapter.
- [ ] **Step 3:** `08-relief-and-welding.md` (30): RP 576 **§4.3.2 + §6.7 only** (weight-loaded pressure/vacuum-relief valve — minimal scope; tag scope `[VERIFY]`) + RP 577 welding processes/inspection/metallurgy + API 650/653 welding rules.
- [ ] **Step 4:** Build; counts (30/20/30); copyright scan; gameability numbers; punchlist rows for RP 651/652 scope + RP 576 §4.3.2/6.7 scope; 0 distractor `[VERIFY]`. Report complete.

## Task 7 — WPS/PQR workshop + NDE + Mixed Reviews 2 & 3 (Ch 9, 9b, 10, 10b)

**Files:** Create `09-wps-pqr-workshop.md` (35), `09b-mixed-review-2.md` (20), `10-nde-methods.md` (30), `10b-mixed-review-3.md` (20).

- [ ] **Step 1:** `09-wps-pqr-workshop.md` (35): Section IX WPS/PQR/WPQ review method (essential vs non-essential variables → mechanical tests → qualification range). Honor the BOK limits: no brazing; **PQR/WPS on the exam do NOT include heat-treatment requirements** (state this — it differs from Books 1–2). Include 2–3 invented practice WPS/PQR/WPQ record sets (PressurePass-original).
- [ ] **Step 2:** `09b-mixed-review-2.md` (20): spanning Ch 5–9.
- [ ] **Step 3:** `10-nde-methods.md` (30): ASME V Articles **1, 2, 6 (incl. Mandatory Appendix II), 7 (yoke & prod only, excluding T-765/T-766), 23 (SE-797)** — scope claim `[VERIFY]`; plus API 650/653 NDE rules conceptually. (Same article set as Book 1 — NOT Book 2's added Art 9/10.)
- [ ] **Step 4:** `10b-mixed-review-3.md` (20): spanning Ch 6–10.
- [ ] **Step 5:** Build; counts (35/20/30/20); copyright scan (Section IX/ASME V are close-paraphrase risk — n-gram hard); gameability numbers; 0 distractor `[VERIFY]`. Report complete.

## Task 8 — Practice Tank File (appendix dataset)

**Files:** Create `19-practice-tank-file.md`.

- [ ] **Step 1:** Write the invented tank dataset: a plant/tank name web-checked NOT to be a real facility; a full aboveground storage tank spec — shell courses (diameter D, nominal & measured thicknesses per course, material, allowable stress S, joint efficiency E basis, specific gravity G of product), bottom-plate thickness readings (grid), a **settlement-survey point set** (elevations around the shell circumference for cosine-curve/edge-settlement drills), roof and nozzle data, and dated thickness histories. Prominent "all values invented for practice" notice.
- [ ] **Step 2:** Append end-of-file `<!-- VALUES-INDEX ... -->` covering every value downstream drills reference, with derived-value arithmetic shown. Add a station-coverage map for all 9 calc stations. Confirm no line matches `^\*\*Q\d+\.` or `^\*\*\d+\.\s`.
- [ ] **Step 3:** Write a recomputation script that recomputes every derived value (corrosion rates, remaining life, max fill height, settlement fit) from the raw readings; report checks-run and 0 mismatches.
- [ ] **Step 4:** Build; verify tables render inside 6×9 margins; item-regex count = 0. Report complete.

## Task 9 — Calculation bench (Ch 12 + 12b)

**Files:** Create `12-calc-bench-core.md` (45), `12b-calc-bench-advanced.md` (35).
**Interfaces — Consumes:** the VALUES-INDEX from `19-practice-tank-file.md`.

- [ ] **Step 1:** `12-calc-bench-core.md` (45): stations 1–5, each = taught method (original words, both units) → 2–3 worked examples on Practice Tank File data → drill set with worked keys.
  - S1: metal loss / corrosion averaging / corrosion rate / remaining life / remaining CA / inspection interval (API 653 §4/§6, API 575 §7.1/7.2).
  - S2: joint efficiency E selection (method only; invented E values — never reproduce Table 4.2).
  - S3: **maximum fill height** `H = S·E·t_min / (2.6·D·G)` (API 653 §4.3.3.1) — the signature AST calc; both directions H↔t.
  - S4: weld sizes for shell & roof openings.
  - S5: hot tapping.
- [ ] **Step 2:** `12b-calc-bench-advanced.md` (35): stations 6–9.
  - S6: **settlement evaluation** — cosine-curve (planar/rigid tilt vs out-of-plane deviation) and edge-settlement acceptance (API 653 Annex B). Teach the method + acceptance-criterion form with invented readings.
  - S7: number of settlement measurement points.
  - S8: impact-test exemption logic.
  - S9: existing tank shell minimum thickness.
- [ ] **Step 3:** Cross-check every worked example + keyed number against the VALUES-INDEX; recompute every key with a script; 0 mismatches before reporting. Distractors = plausible wrong paths (unit slip, forgot corrosion allowance, wrong E, used diameter for radius, G omitted), never random.
- [ ] **Step 4:** Build; counts (45/35); copyright scan (formulas in original prose; no real table values); gameability numbers; 0 distractor `[VERIFY]`. Report complete.

## Task 10 — Open-book navigation training (Ch 13)

**Files:** Create `13-navigation-maps.md` (50) (+ `SME-PUNCHLIST-LOCATIONS.md` if location rows exceed ~30).

- [ ] **Step 1:** `13-navigation-maps.md` (50): method section (on-screen PDF nav + 3.75-min/Q pacing) + structure maps for all **10** documents (API 653, API 650, RP 571, RP 575, RP 576, RP 577, RP 651, RP 652, ASME V, ASME IX) + timed find-the-paragraph drills. Every location = location + lookup path + one line reasoning, NEVER reproduced text. **NO GUESSING:** assert only locations grounded in `API653-BOK-2026.txt` or well-known public document structure; where the BOK states no location (e.g. a doc with no BOK-cited section numbers), teach the navigation method qualitatively — do NOT invent a number. Mark each claim BOK-sourced vs general-structure.
- [ ] **Step 2:** Create `SME-PUNCHLIST-LOCATIONS.md` (mirror Book 2): one row per distinct location, with reliance count + BOK-sourced? + Cleared=No; add a pointer row to the main punchlist; narrow the blanket row to the sims only.
- [ ] **Step 3:** Build; count = 50; every location `[VERIFY]`-tagged; 0 distractor tags. Report complete.

## Task 11 — Simulated exams (Ch 21 + 22)

**Files:** Create `21-sim-exam-closed-book.md` (110), `22-sim-exam-open-book.md` (60).

- [ ] **Step 1:** `21-sim-exam-closed-book.md` (110), timed 2.75 h: topic mix proportional to Parts 2–3 budgets; self-contained stems.
- [ ] **Step 2:** `22-sim-exam-open-book.md` (60), timed 3.75 h: navigation-style ("where would you find…") + calculation items with all inputs in stems. Every real-location answer `[VERIFY]` + punchlist/locations row. **All four option lines formatted identically** (Book 2 lesson: no captions/em-dashes only on keyed or only on distractor lines); "why wrong" goes in the answer key.
- [ ] **Step 3:** Write a script that recomputes every numeric keyed answer from its stem AND verifies each printed option letter carries the value the key attributes to it (Book 1/2 lesson: option-mislabeling Critical); 0 mismatches. Build; counts (110/60); gameability numbers; copyright scan; 0 distractor `[VERIFY]`. Report complete.

## Task 12 — Rapid-fire + back matter (Ch 24 + 99)

**Files:** Create `24-rapid-fire-drill.md` (60 flashcards), `99-back-matter.md`.

- [ ] **Step 1:** `24-rapid-fire-drill.md`: exactly 60 flashcards, format `**1. Question?**` + answer line (no A–D). Must produce 60 flashcard-regex (`^\*\*[0-9]+\.\s`) matches and 0 MCQ-regex matches. Whole-book coverage (windows, 10 mechanisms, calc formulas, key locations).
- [ ] **Step 2:** `99-back-matter.md`: original-layout formula card (remaining life, corrosion averaging, max fill height H=SEt/(2.6DG), settlement) cross-checked against Ch 12/12b; unit-conversion sheet; ~40-term glossary; exam-day checklist; "what to study if you failed"; cross-sell to WeldPass + **Books 1 & 2 (both PUBLISHED — "completes the series")**; review ask; disclaimers; About-the-Author with NO fabricated credentials.
- [ ] **Step 3:** Build with **0 missing-file warnings** (all 23 chapters exist); verify whole-book totals — `grep -c '^\*\*Q[0-9]\+\.' manuscript/*.md` sum = **685**, flashcards = 60 → 745; formula-card cross-check; record PDF page count. Report complete.

## Task 13 — Final sweep (gate preparation)

- [ ] **Step 1:** Whole-book `[VERIFY]` reconciliation: every inline tag maps to a `SME-PUNCHLIST.md` or `SME-PUNCHLIST-LOCATIONS.md` row; expand blanket rows to per-location; write the punchlist HANDOFF SUMMARY (status, tag/row counts, page count, SME instructions).
- [ ] **Step 2:** **Independent whole-book numeric re-check** — a fresh script recomputes every numeric keyed answer book-wide (Ch 12/12b/21/22) from stem inputs and verifies option-letter/value attribution; fix any mismatch. (Do NOT trust prior tasks' reported numbers.)
- [ ] **Step 3:** Whole-book 5- and 6-gram copyright scan vs `API653-BOK-2026.txt`; confirm no reproduced code/BOK sentence, no real API 653/650 table value; Practice Tank File consistent with its VALUES-INDEX; write the COPYRIGHT ATTESTATION into `SME-PUNCHLIST.md`.
- [ ] **Step 4:** Whole-book gameability pass: key-letter tally/run/window; keyed-longest by strict AND >10%-margin metric; em-dash/absolutes as rates + per-item asymmetry. Fix residuals (reword option prose only — never change key letter/sequence/value/count/code-ref).
- [ ] **Step 5:** Build publish edition via `strip_verify.py` → `manuscript-publish/`; assert every MCQ still has exactly 4 options after stripping (Book 1 landmine: a newline bug once collapsed 52 items to 3 options), 0 residual `[VERIFY]` (both tag shapes), keys byte-identical. Full QA both editions: 0 missing warnings, 0 blank pages, force-broken rendering, 745 items, record publish-build page count for the cover. Report complete.

## Task 14 — Cover + listing finalize

**Files:** Create `cover/front-art.png`, `cover/front-art-SOURCE.txt`; modify `compose_cover.py`, `KDP-LISTING.md`.

- [ ] **Step 1:** Source a hi-res **text-free storage-tank photo** (a tank farm / row of aboveground tanks with depth/perspective; Unsplash/Pexels; license in `cover/front-art-SOURCE.txt`) → `cover/front-art.png`. Distinct image from Books 1 & 2, same series treatment.
- [ ] **Step 2:** `compose_cover.py` already carries Book 2's cinematic trade-cover layout (full-bleed photo + Montserrat: PRESSUREPASS mark, tracked tagline, big tracked title, gold subtitle, selling line + Cole Brandt, soft scrims, no bars). Edit constants only: `PAGE_COUNT` = Task 13 count, title strings ("API 653 / EXAM PREP" + "AGST 2026-2027" style / "Aboveground Storage Tank Inspector Certification · 2026–2027" subtitle / selling line / Cole Brandt), spine "API 653 STORAGE TANK INSPECTOR", back-cover WHAT'S INSIDE + API/ASME disclaimer; barcode corner clear. Do NOT touch layout math beyond PAGE_COUNT.
- [ ] **Step 3:** Run `python3 compose_cover.py`; verify spine width vs page count, no text in dead zones, title legible, view the eBook JPG.
- [ ] **Step 4:** Tighten `KDP-LISTING.md` keywords/categories (resolve `[VERIFY market]` where possible; description ≤4000 chars). Report complete. Remaining before publish: light Gate 0 + SME clearance + user commits/uploads.

---

## Self-Review

**Spec coverage** — every design section maps to a task: §2 copyright apparatus → Global Constraints + Tasks 8/9/13; §3 exam facts → Tasks 2/3; §4 Part 1 → Task 3; Part 2 (incl. tank-unique RP 651/652) → Tasks 4–7; Part 3 calc bench (incl. settlement) → Task 9; Part 4 nav (10 docs) → Task 10; Part 5 sims → Tasks 11–12; §5 the 10 damage mechanisms → Task 5; §6 build/tooling + trade-cover → Tasks 1/14; §7 pricing/listing → Tasks 2/14; §8 gates → Tasks 13/14; §9 out-of-scope → Global Constraints (no PCC-2/B16.5, no new-tank design math, no real tables). The tank-unique pieces (RP 651 CP → Task 6 Step 1; RP 652 linings → Task 6 Step 2; settlement stations 6–7 → Task 9 Step 2; API 653 repair-in-lieu-of-PCC-2 → Task 4 Step 2) are all covered.

**Placeholder scan** — no TBD/TODO; `[VERIFY]` tags are the intended SME mechanism. Budgets concrete, sum to 685 MCQ.

**Type/name consistency** — SLUG `API653-Inspector`, folder `Book-03-Tanks/`, internal TITLE `API 653 Exam Prep 2026-2027` vs KDP title (same, matches cover — the "Study Guide" split from Books 1/2 is dropped per the Book-2 KDP lesson). Item regexes match the cloned script. CHAPTER_ORDER filenames match the per-task Files blocks. 10 mechanisms and their paragraph numbers consistent between §5-equivalent (Task 5) and the punchlist (Task 2). ASME V article set (1,2,6,7,23) consistent between Task 7 and Task 2.
