# PressurePass Book 2 — API 570 Piping Inspector Exam Prep — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a print- and Kindle-ready API 570 Piping Inspector exam study guide (~340–500 pp, 745 practice items marketed as "685 Practice Questions + 60 Rapid-Fire Flashcards") that mirrors the real exam's closed-book/open-book split, owns the calculation-workshop differentiator, is copyright-clean (zero API/ASME text or tables), and is SME-gated before publish.

**Design source of truth:** `docs/superpowers/specs/2026-07-15-pressurepass-book2-api570-design.md`. Chapter scope tracks the official, currently-live API 570 Body of Knowledge (Feb/Jun/Oct 2026 cycle) + the 2026 Publications Effectivity Sheet, both fetched from api.org 2026-07-15.

**Architecture:** Clone PressurePass Book 1's (API 510) Markdown→pandoc→WeasyPrint pipeline verbatim (copy scripts + CSS from `PressurePass-API/Book-01-Vessels/`, edit header constants only). Five parts: exam decoded → closed-book core → calculation bench → open-book navigation → simulation. This is the API-570 transplant of the proven Book-1 model; content differs, mechanics do not.

**Tech stack:** Python 3, pandoc 3.x (vendored under sibling books' `pandoc-temp/`), WeasyPrint, Pillow/NumPy. No new dependencies.

## Global Constraints

- **HARD RULE — zero copyright reproduction:** No API 570/571/574/576/577/578, ASME V/IX, ASME B16.5, ASME B31.3, or ASME PCC-2 text or tables — not a sentence, not a close paraphrase, not a reproduced table (including any single row/cell of a flange-rating, allowable-stress, or quality-factor table). Drills reference paragraph/table/article **numbers** and **topics** only; every numeric input a calculation needs is stated in the problem stem; worked examples run on invented values.
- **Disclaimers required** in front matter: not affiliated with, authorized by, endorsed by, or sponsored by API, ASME, or ASM International; nominative use of "API 570" to identify the exam only; no text from any API/ASME publication appears in the book.
- **`[VERIFY]` discipline:** every specific factual claim — real paragraph/table/article **location**, exam question counts/timing/windows, pass rates, eligibility rules, effectivity-stack composition/editions, damage-mechanism scope list — carries an inline `[VERIFY]` tag until SME clearance. Part 4 navigation-map location claims + the B31.3/B16.5 calc-location citations are the highest-risk category.
- **Two source-of-truth rules for numbers:**
  - Claims about the **real** exam/codes → `[VERIFY]` + row in `SME-PUNCHLIST.md`.
  - Drills against the book's **own** invented datasets ("PressurePass Practice Piping Circuit File" and "PressurePass Practice Flange Table") use the appendix's end-of-file VALUES-INDEX comment as source of truth — no `[VERIFY]`, but values must be internally consistent, and every calc stem must still be self-contained. Tag such drills "(Practice Piping Circuit File)" or "(Practice Flange Table)".
- **Units:** every calculation chapter teaches and drills BOTH US customary and SI, mirroring the exam. Worked solutions show unit handling explicitly.
- **Author / pen name:** `Cole Brandt` (exact string, same as Book 1 + WeldPass).
- **Trim:** 6 × 9 in. **Reading level:** Grade 8–10 technical.
- **Slug:** `API570-Inspector`. **Book folder:** `PressurePass-API/Book-02-Piping/`.
- **Titles:** internal PDF/EPUB metadata `TITLE = "API 570 Exam Prep 2026-2027"` (mirrors Book 1's actual constant); KDP-LISTING.md marketing title = "API 570 Exam Study Guide 2026-2027" (the longer form). These deliberately differ, exactly as Book 1.
- **Publish position:** Book 2 of 3. Cross-sell to WeldPass CWI + PressurePass Book 1 (back-sell); forward-sell Book 3 (API 653) as "coming next" without dates.
- **Item target:** 745 total (685 MCQ questions + 60 rapid-fire flashcards); per-chapter targets in each task (sum = 745).
- **MCQ format:** `**Qn.** stem` then `A. `–`D. ` option lines (no "all/none of the above"); key as `**Qn: X** one-line rationale` (calculation items: full worked dual-unit solution in the key). Correct-letter spread ~25% each — run the key-balance check per file (drafters skew B). Item-count regex is STEMS-ONLY `^\*\*Q\d+\.` — the Practice files' structural headings must not match it.
- **Teaching beat format:** `**what it is.**` / `**why it matters.**` / `**on the test.**` / `**memory hook.**`.
- **Damage-mechanism template (Ch 5 only):** what it is / where it lives (susceptible materials & equipment) / what it looks like (morphology) / critical factors / on the test / memory hook.
- **Page breaks:** literal `\newpage` / `<div class="pagebreak"></div>` per the cloned script's convention. **Drafting scaffolding:** each chapter opens with a `<!-- drafting-notes ... -->` block (stripped at build via `strip_verify.py`/build regex).
- **Git:** the user commits manually. Do NOT run `git add`/`git commit`. Where a step says "commit," pause and report the task complete for the user to commit.
- **No publish/upload actions anywhere in this plan.** Light Gate 0 (confirm no newer effectivity sheet) + SME gate first.
- **Do NOT introduce `format_cover.py`** — cover pipeline is `compose_cover.py` only.

---

## File Structure

All paths under `PressurePass-API/Book-02-Piping/`:

- `generate_book.py`, `compose_cover.py`, `compose_paperback.py`, `strip_verify.py`, `kdp_style.css` (+ `kindle_style.css` if present) — copied from `PressurePass-API/Book-01-Vessels/`, constants edited.
- `CONTENT-OUTLINE.md`, `KDP-LISTING.md`, `SME-PUNCHLIST.md` (+ `SME-PUNCHLIST-LOCATIONS.md` if Ch 13 location rows exceed ~30) — book-level docs.
- `manuscript/` — one `.md` per row below. `output/` — build artifacts. `cover/` — text-free front photo + fonts + `front-art-SOURCE.txt` license record.

Manuscript file list (CHAPTER_ORDER) with item budget (sum 745):

```
00-front-matter.md                    —    title, disclaimers, how-to-use, 8-week study plan
# Part 1 — the exam, decoded
01-exam-decoded.md                    15   170/140 Qs, 110 CB + 60 OB, 7.5-h day, Feb/Jun/Oct
                                           windows, eligibility ladder, pass-rate reality,
                                           effectivity-sheet system, the 30-item B31.3 exclusion
                                           list as strategy  [VERIFY]-heavy
# Part 2 — closed-book core
02-api570-code-core.md                35   API 570 scope, definitions, owner/user & inspector
                                           roles, certification rules, rerating authority chain
03-inspection-practice-574.md         35   API 574 piping-component inspection: injection points,
                                           deadlegs, CUI, soil-to-air, small-bore/threaded, CML
                                           placement; interval-setting logic
04-data-eval-records.md               25   data evaluation, CML corrosion monitoring, records &
                                           reports
04b-mixed-review-1.md                 20   Ch 1–4
05-damage-mechanisms.md               40   exactly the 15 BOK-listed API 571 piping mechanisms + terms
06-pressure-relief-devices.md         25   RP 576 (§5, 6.1–6.5, 7): device types, inspection,
                                           common deficiencies
07-welding-for-inspectors.md          30   RP 577 + API 570/B31.3 Ch V welding rules, PWHT concepts
08-wps-pqr-workshop.md                35   Section IX review method: essential vs non-essential
                                           variables, P-numbers (1/3/4/5/8), SMAW/GTAW/GMAW/SAW,
                                           mechanical tests, welder qualification — single-process
                                           limits per BOK; API 570 welding rules take precedence
08b-mixed-review-2.md                 20   Ch 5–8
09-nde-methods.md                     35   ASME V Articles 1, 2, 6, 7, 9, 10, 23 (SE-797) +
                                           B31.3 Ch VI & API 570 general NDE rules
10-material-verification.md           15   RP 578 PMI programs
11-repairs-alterations-rerating.md    35   API 570 repair/alteration/rerate authority chain +
                                           PCC-2's 12 tested articles as a repair-method decision map
11b-mixed-review-3.md                 20   Ch 9–11
# Part 3 — calculation bench
12-calc-bench-core.md                 45   stations 1–4: corrosion rate/remaining life/interval ·
                                           Ej weld-joint + Ec casting quality factors · pipe
                                           min-thickness & corroded MAWP (Barlow/B31.3 304.1) ·
                                           pressure testing (B31.3 345)
12b-calc-bench-advanced.md            35   stations 5–9: impact-exemption logic · preheat/PWHT ·
                                           thermal expansion (App C) · flange rating & test pressure
                                           (B16.5, on Practice Flange Table) · permanent blank (304.5.3)
# Part 4 — open-book navigation
13-navigation-maps.md                 50   what-lives-where maps for all 11 reference documents
                                           (adds B16.5, B31.3, API 574) + timed find-the-paragraph
                                           drills  [VERIFY]-heaviest chapter
# Appendix datasets
19-practice-piping-file.md            —    invented plant: 6–8 piping-circuit data sheets (line
                                           list, TML/CML grids, injection points, deadlegs) + the
                                           PressurePass Practice Flange Table (both clearly labeled
                                           original), VALUES-INDEX comment at end of file
# Part 5 — simulation
21-sim-exam-closed-book.md            110  timed 2.75 h, mirrors real closed-book half
22-sim-exam-open-book.md              60   timed 3.75 h, navigation + calculation style
24-rapid-fire-drill.md                60   one-line recall, last-night cram (flashcard format)
99-back-matter.md                     —    formula card (original layout), unit-conversion sheet,
                                           glossary, exam-day checklist, cross-sell (WeldPass +
                                           Book 1 back-sell + Book 3 forward-sell)
```

Budget arithmetic: 15 +35+35+25+20 +40+25+30+35+20 +35+15+35+20 +45+35 +50 +110+60+60 = **745** (685 MCQ + 60 flashcards).

---

## Task 1 — Scaffold folder + tooling + smoke build

**Files:**
- Create: `PressurePass-API/Book-02-Piping/{manuscript,cover,output}/`
- Copy: all `*.py` + `*.css` from `PressurePass-API/Book-01-Vessels/`
- Modify: `PressurePass-API/Book-02-Piping/generate_book.py`
- Create: `manuscript/00-front-matter.md`, `manuscript/01-exam-decoded.md` (stubs)

- [ ] **Step 1:** Create the folder tree; copy `generate_book.py`, `compose_cover.py`, `compose_paperback.py`, `strip_verify.py`, `kdp_style.css`, and `kindle_style.css` (if it exists) from `Book-01-Vessels/` into `Book-02-Piping/`.
- [ ] **Step 2:** Edit `generate_book.py` constants ONLY: `TITLE = "API 570 Exam Prep 2026-2027"`, `SUBTITLE` = the piping subtitle string (see Task 2 KDP subtitle), `AUTHOR = "Cole Brandt"`, `SLUG = "API570-Inspector"`, `CHAPTER_ORDER` = the file list above, `SMOKE_ORDER` = `["00-front-matter.md", "01-exam-decoded.md"]`. Leave pandoc-path resolution, regexes, and build logic untouched.
- [ ] **Step 3:** Write a minimal `00-front-matter.md` (`# API 570 Exam Prep 2026-2027` line only) + `01-exam-decoded.md` stub (one `##` heading + one `**Q1.**`/`A.`–`D.`/`**Q1: B**` block) so the smoke build has input.
- [ ] **Step 4:** Run `python3 generate_book.py --smoke` — verify pandoc + WeasyPrint resolve and `output/API570-Inspector-KDP.pdf` (or the smoke-suffixed name) lands. Expected: a PDF is produced, no traceback.
- [ ] **Step 5:** Report task complete for user commit. Suggested: `chore(pressurepass): scaffold Book 2 API 570 folder + tooling`.

## Task 2 — Book-level docs

**Files:**
- Create: `CONTENT-OUTLINE.md`, `SME-PUNCHLIST.md`, `KDP-LISTING.md`

- [ ] **Step 1:** Write `CONTENT-OUTLINE.md`: series header (PressurePass Book 2 of 3), HARD RULE block (all 9 in-scope documents named), the reading-order table above verbatim (with budgets), teaching-beat + MCQ format blocks, per-chapter item budget, item total 745 (685 questions + 60 flashcards). Include the five copyright-safe instruments (esp. the Practice Flange Table) and the two sources-of-truth rule.
- [ ] **Step 2:** Write `SME-PUNCHLIST.md`: gate explanation (mirror Book 1's header including the account-one-strike-from-termination paragraph), empty checklist table, seeded rows:
  - **Gate 0 (light)** — before SME pass, re-check api.org that no newer effectivity sheet has superseded the Feb/Jun/Oct 2026 sheet; re-date if so.
  - Exam format numbers (170/140/110/60, 2.75 h/3.75 h, 7.5-h day, 45-min lunch).
  - **Windows: February / June / October.**
  - Eligibility ladder; pass-rate figures.
  - The 15-mechanism API 571 scope list (paragraph numbers 3.3/3.8/3.9/3.14/3.15/3.17/3.22/3.27/3.31/3.37/3.43/3.45/3.57/3.58/3.61 + Section 2).
  - Reference editions: API 570 5th/Feb-2024; RP 574 5th/Feb-2024+Add.1; RP 576 5th/Sep-2024 (§5,6.1–6.5,7); RP 577 3rd/Oct-2020; RP 578 4th/Feb-2023; RP 571 3rd/Mar-2020; ASME BPVC 2023 Ed; B16.5 2020 Ed; B31.3 2024 Ed; PCC-2 2022.
  - ASME V article scope (1, 2, 6, 7, 9, 10, 23/SE-797).
  - PCC-2 12-article list (101, 201, 206, 209, 210, 211, 212, 304, 305, 306, 501, 502).
  - Single-process / P-No. 1-3-4-5-8 / SMAW-GTAW-GMAW-SAW WPS limits.
  - "Both unit systems" claim.
  - The 9 BOK calculation-category location citations (API 570 7.1.2/7.2/6.3.3; B31.3 302.3.3/302.3.4/304.1.1/304.1.2/304.5.3/345.4/345.5/323.2.2/323.3/330/App C; B16.5 rating tables; API 570 7.5).
  - Blanket row for every real paragraph/table location cited in Ch 13 and both sims.
- [ ] **Step 3:** Write `KDP-LISTING.md` scaffold: marketing title "API 570 Exam Study Guide 2026-2027", subtitle "Piping Inspector Certification Prep — 685 Practice Questions, Calculation Workshop, Closed-Book & Open-Book Practice Exams", 7 keyword slots seeded (`api 570 study guide`, `api 570 practice questions`, `piping inspector certification`, `api 570 exam prep`, `piping inspection code`, `api inspector certification`, `api 510`) all `[VERIFY market]`, 2 category slots `[VERIFY]` (Technology & Engineering › Industrial Technology + Study Aids › Professional & Career Exams), description leading with the "navigate, calculate, pass" hook, pricing **PB $41.99 / Kindle $9.99 + KDP Select**, API/ASME trademark disclaimer block.
- [ ] **Step 4:** Verify outline budgets sum to 745.
- [ ] **Step 5:** Report task complete for user commit.

## Task 3 — Front matter + Ch 1 (exam decoded)

**Files:** Create/replace `manuscript/00-front-matter.md`, `manuscript/01-exam-decoded.md`

- [ ] **Step 1:** Write `00-front-matter.md`: title page, copyright, **API/ASME/ASM non-affiliation + no-reproduced-text disclaimers**, "important notice" (must study current official editions per the effectivity sheet), how-to-use (three reader paths: first-timer / retaker / calc-weak), 8-week study plan.
- [ ] **Step 2:** Write `01-exam-decoded.md` per budget (15): exam-day anatomy (7.5 h, 110 CB + 60 OB, 45-min lunch), closed-vs-open-book strategy, effectivity-sheet system, eligibility ladder, scoring/pass-rate reality, the **30-item B31.3 exclusion list** taught as a scope weapon (name the excluded families — external-pressure pipe, branch connections, flexibility/stress analysis, mitered bends, reducers, nonmetallic/Category-M/high-pressure chapters, named appendices), on-screen PDF navigation vs paper. Every specific number `[VERIFY]` + punchlist row. 15-item drill + key.
- [ ] **Step 3:** Build (`python3 generate_book.py`); verify rendering, page breaks, disclaimer presence, item count (`grep -c '^\*\*Q[0-9]\+\.' manuscript/01-exam-decoded.md` = 15).
- [ ] **Step 4:** Report task complete for user commit.

## Task 4 — API 570 code core + piping-component inspection (Ch 2–4 + Mixed Review 1)

**Files:** Create `02-api570-code-core.md`, `03-inspection-practice-574.md`, `04-data-eval-records.md`, `04b-mixed-review-1.md`

- [ ] **Step 1:** Write `02-api570-code-core.md` (35): API 570 scope, definitions, owner/user & authorized-inspector roles, certification rules, rerating authority chain — original teaching, four beats, concept-level. Any real paragraph location cited → `[VERIFY]` + punchlist append.
- [ ] **Step 2:** Write `03-inspection-practice-574.md` (35): API 574 piping-component inspection practices — injection points, deadlegs, CUI, soil-to-air interfaces, small-bore/threaded connections, CML placement and thickness-measurement practice, plus API 570 interval-setting logic. Emphasize the piping-specific inspection concepts that distinguish 570 from 510.
- [ ] **Step 3:** Write `04-data-eval-records.md` (25): data-evaluation concepts, CML corrosion monitoring, records & reports.
- [ ] **Step 4:** Write `04b-mixed-review-1.md` (20) spanning Ch 1–4.
- [ ] **Step 5:** Build; verify counts; copyright sanity scan (no API-570/574 sentence structures echoed).
- [ ] **Step 6:** Report task complete for user commit.

## Task 5 — Damage mechanisms (Ch 5)

**Files:** Create `05-damage-mechanisms.md`

- [ ] **Step 1:** Write `05-damage-mechanisms.md` (40): exactly the 15 BOK-listed API 571 piping mechanisms on the damage-mechanism template — Amine SCC, Atmospheric Corrosion, Boiler-Water/Steam-Condensate Corrosion, Caustic Corrosion, Caustic SCC, Chloride SCC, CUI, Erosion/Erosion-Corrosion, Galvanic Corrosion, Hydrochloric Acid Corrosion, Mechanical Fatigue (incl. vibration-induced), Microbiologically Influenced Corrosion, Soil Corrosion, Sour Water Corrosion (acidic), Sulfidation — plus Section 2 terms. Original descriptions from general corrosion-engineering knowledge — no API 571 phrasing. Mechanism *list membership* tagged `[VERIFY]` once against the current BOK.
- [ ] **Step 2:** Build; verify count (40); copyright scan.
- [ ] **Step 3:** Report task complete for user commit.

## Task 6 — Relief, welding, WPS workshop (Ch 6–8 + Mixed Review 2)

**Files:** Create `06-pressure-relief-devices.md`, `07-welding-for-inspectors.md`, `08-wps-pqr-workshop.md`, `08b-mixed-review-2.md`

- [ ] **Step 1:** Write `06-pressure-relief-devices.md` (25) scoped to RP 576 §5/6.1–6.5/7 (scope `[VERIFY]`), and `07-welding-for-inspectors.md` (30) — RP 577 + API 570/B31.3 Chapter V welding rules and PWHT concepts (note API 570 rules take precedence over B31.3 where they overlap).
- [ ] **Step 2:** Write `08-wps-pqr-workshop.md` (35): the Section IX review method as a repeatable checklist (essential vs non-essential variables → mechanical tests → qualification range), honoring the BOK limits (single process; SMAW/GTAW/GMAW/SAW; P-No. 1/3/4/5/8; no supplemental essential variables; PQR/WPQ must be signed and dated). Include 2–3 invented practice WPS/PQR/WPQ record sets (PressurePass-original) for record-review drills.
- [ ] **Step 3:** Write `08b-mixed-review-2.md` (20) spanning Ch 5–8.
- [ ] **Step 4:** Build; counts; copyright scan.
- [ ] **Step 5:** Report task complete for user commit.

## Task 7 — NDE, material verification, repairs (Ch 9–11 + Mixed Review 3)

**Files:** Create `09-nde-methods.md`, `10-material-verification.md`, `11-repairs-alterations-rerating.md`, `11b-mixed-review-3.md`

- [ ] **Step 1:** Write `09-nde-methods.md` (35) scoped to ASME V Articles **1, 2, 6, 7, 9 (Visual), 10 (Leak Testing, incl. mandatory App I bubble/direct-pressure), 23 (SE-797)** — scope claim `[VERIFY]` — plus B31.3 Chapter VI and API 570 general NDE rules conceptually. Give Articles 9 and 10 their own teaching beats + drill items (these are the new-vs-Book-1 additions).
- [ ] **Step 2:** Write `10-material-verification.md` (15) — RP 578 PMI programs — and `11-repairs-alterations-rerating.md` (35): API 570 repair/alteration/rerate authority chain + PCC-2's **12** tested articles (101, 201, 206, 209, 210, 211, 212, 304, 305, 306, 501, 502) as a which-repair-method decision map (article numbers `[VERIFY]`). Emphasize the piping-relevant ones: 206 full-encirclement sleeves for piping, 306 mechanical clamp repair, 502 NDE in lieu of pressure testing.
- [ ] **Step 3:** Write `11b-mixed-review-3.md` (20) spanning Ch 9–11.
- [ ] **Step 4:** Build; counts; copyright scan.
- [ ] **Step 5:** Report task complete for user commit.

## Task 8 — Practice Piping Circuit File + Practice Flange Table (appendix dataset)

**Files:** Create `19-practice-piping-file.md`

- [ ] **Step 1:** Write the **Practice Piping Circuit File** section: invented plant (choose a name verified NOT to be a real operating company — e.g. "Cascade Ridge Refining"), 6–8 piping-circuit data sheets (line list with service/material by P-number, OD/nominal wall/schedule, design P & T, corrosion allowance; TML/CML thickness-survey history; at least one injection point, one deadleg, one soil-to-air interface). Prominent "all values invented for practice" notice.
- [ ] **Step 2:** Write the **PressurePass Practice Flange Table** section: a wholly-invented flange pressure-temperature rating dataset — fictional material-group labels, invented working-pressure psi/bar values across a class × temperature grid — clearly labeled "PressurePass-original, not from ASME B16.5; for practice only." This is the dataset every flange-rating drill (Task 9 station 8) computes against.
- [ ] **Step 3:** Append the end-of-file `<!-- VALUES-INDEX ... -->` comment covering BOTH datasets: every number downstream drills may reference, as single source of truth. Confirm no header in this file matches the item regex `^\*\*Q\d+\.`.
- [ ] **Step 4:** Build; verify tables render inside 6×9 margins.
- [ ] **Step 5:** Report task complete for user commit.

## Task 9 — Calculation bench (Ch 12 + 12b)

**Files:** Create `12-calc-bench-core.md`, `12b-calc-bench-advanced.md`

**Interfaces — Consumes:** the VALUES-INDEX from `19-practice-piping-file.md` (Task 8) for every "(Practice Piping Circuit File)" / "(Practice Flange Table)" drill.

- [ ] **Step 1:** Write `12-calc-bench-core.md` (45): stations 1–4, each = taught method (original words, both unit systems) → 2–3 fully worked examples on Practice Piping Circuit File data → drill set with worked-solution keys.
  - Station 1: corrosion rate (short/long term), remaining life, inspection interval (half-life rule).
  - Station 2: weld-joint quality factor Ej + casting quality factor Ec selection logic; increased Ej via supplemental NDE.
  - Station 3: pipe pressure-design thickness (Barlow/B31.3 304.1 family) and corroded-pipe MAWP (API 570 7.5), both directions t↔P, with corrosion-allowance add/subtract.
  - Station 4: hydrostatic/pneumatic leak-test pressure (B31.3 345.4/345.5) with temperature/stress-ratio correction.
- [ ] **Step 2:** Write `12b-calc-bench-advanced.md` (35): stations 5–9.
  - Station 5: impact-test exemption logic (minimum metal temperature; concept flow).
  - Station 6: preheat/PWHT requirement determination.
  - Station 7: thermal expansion (`ΔL = L·α·ΔT`) on invented α values in the stem.
  - Station 8: **flange working pressure + system hydrotest pressure + max-working-pressure / max-temperature / most-cost-effective-flange selection — computed entirely on the Practice Flange Table**, never a real B16.5 value.
  - Station 9: permanent blank minimum thickness (B31.3 304.5.3).
- [ ] **Step 3:** Cross-check every worked example against the VALUES-INDEX; recompute every key numerically (script or manual double-pass). A wrong worked answer is a book-killer in this niche.
- [ ] **Step 4:** Build; counts; copyright scan (formulas taught in original prose, no code-text framing; zero real B16.5/B31.3 table values).
- [ ] **Step 5:** Report task complete for user commit.

## Task 10 — Open-book navigation training (Ch 13)

**Files:** Create `13-navigation-maps.md` (+ `SME-PUNCHLIST-LOCATIONS.md` if location rows exceed ~30)

- [ ] **Step 1:** Write `13-navigation-maps.md` (50): what-lives-where structure maps for all **11** reference documents — API 570, 571, 574, 576, 577, 578, ASME V, ASME IX, **B16.5**, **B31.3**, PCC-2 — presented as "to find X, go to ¶/Article/Table N" with EVERY location `[VERIFY]`-tagged; then timed find-the-paragraph drills + the 3.75-min/Q open-book pacing method. It never reproduces or paraphrases any provision's text — location + lookup path + one line of reasoning only.
- [ ] **Step 2:** Append every distinct location claim as its own punchlist row; if rows exceed ~30, split them into `SME-PUNCHLIST-LOCATIONS.md` (mirror Book 1/WeldPass Book 3 pattern) and reference it from the main punchlist.
- [ ] **Step 3:** Build; counts.
- [ ] **Step 4:** Report task complete for user commit.

## Task 11 — Simulated exams (Ch 21–22)

**Files:** Create `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md`

- [ ] **Step 1:** Write `21-sim-exam-closed-book.md` (110): timed 2.75 h; topic mix proportional to Parts 2–3 budgets; self-contained stems (no dataset dependence, or restate needed values inline).
- [ ] **Step 2:** Write `22-sim-exam-open-book.md` (60): timed 3.75 h; navigation-style ("where would you find…") + calculation items with all inputs in stems (flange items may reference the Practice Flange Table). Every real-location answer `[VERIFY]`-tagged + punchlist row.
- [ ] **Step 3:** Build; counts; key-balance both files; copyright scan.
- [ ] **Step 4:** Report task complete for user commit.

## Task 12 — Rapid-fire + back matter

**Files:** Create `24-rapid-fire-drill.md`, `99-back-matter.md`

- [ ] **Step 1:** Write `24-rapid-fire-drill.md` (60 one-line flashcards in `**1. Question?**` + answer-line format — NOT A–D) and `99-back-matter.md` (formula card in original layout — Barlow/pipe-thickness, corrosion/remaining-life, thermal expansion, test-pressure; unit-conversion sheet; glossary; exam-day checklist; WeldPass + Book 1 back-sell + Book 3 forward-sell; repeat disclaimers).
- [ ] **Step 2:** Build; verify (flashcard regex `^\*\*\d+\.\s` picks up 60; MCQ regex does not double-count them).
- [ ] **Step 3:** Report task complete for user commit.

## Task 13 — Final sweep (gate preparation)

- [ ] **Step 1:** Whole-book `[VERIFY]` reconciliation: every inline tag has a punchlist row; expand blanket rows into per-location rows; write the punchlist HANDOFF SUMMARY (status, scope, tag counts, what an SME must do). Record final PDF page count.
- [ ] **Step 2:** Whole-book copyright scan — zero API/ASME text or close paraphrase; confirm no real B16.5 rating value or B31.3 stress value appears anywhere; Practice Piping Circuit File + Practice Flange Table values internally consistent with their VALUES-INDEX; attest in the punchlist.
- [ ] **Step 3:** Key-balance across all MCQ files (~25% per letter, no run >2); recompute all calculation keys once more.
- [ ] **Step 4:** Full build QA: 0 blank pages, force-broken Q/A rendering, TOC, total item count = 745 (685 MCQ via `^\*\*Q\d+\.` + 60 flashcards via `^\*\*\d+\.\s`), page count recorded for cover. Generate the publish build with `[VERIFY]` tags stripped (`strip_verify.py`) into `manuscript-publish/`.
- [ ] **Step 5:** Report task complete for user commit. Book is now **DRAFT-COMPLETE / BUILD-CLEAN / SME-GATED** (plus light Gate 0: confirm current effectivity sheet before publish).

## Task 14 — Cover + listing finalize

**Files:** Create `cover/front-art.png`, `cover/front-art-SOURCE.txt`; modify `compose_cover.py`, `KDP-LISTING.md`

- [ ] **Step 1:** Source a hi-res **text-free** refinery/pipe-rack photo (Pexels/Unsplash; record URL + license in `cover/front-art-SOURCE.txt`) → `cover/front-art.png`. Keep the PressurePass series identity (safety-orange + charcoal/steel palette already in `compose_cover.py`) but a **piping** image distinct from Book 1's vessel photo.
- [ ] **Step 2:** Edit `compose_cover.py` constants: `PAGE_COUNT` = final count from Task 13, front-cover title strings ("API 570 EXAM STUDY GUIDE 2026-2027" / "Piping Inspector Certification" / "685 practice questions · full calculation workshop · closed-book + open-book sim exams" / "Cole Brandt"), spine text "API 570 PIPING INSPECTOR", back-cover WHAT'S INSIDE + API/ASME disclaimer; keep barcode corner clear (KDP overlays its own). Do NOT touch layout math beyond `PAGE_COUNT`.
- [ ] **Step 3:** Run `python3 compose_cover.py` → wrap PDF + eBook JPG; verify spine width vs page count and no text in KDP dead zones (the script prints spine px/in @ page count).
- [ ] **Step 4:** Tighten `KDP-LISTING.md` keywords/categories (resolve `[VERIFY market]` via KDP search checks where possible; SME-independent).
- [ ] **Step 5:** Report task complete for user commit. Remaining before publish: light Gate 0 + SME clearance + user upload.

---

## Self-Review

**Spec coverage** — every design section maps to a task: §2 copyright apparatus → Global Constraints + Tasks 8/9/13; §3 exam facts → Tasks 2/3; §4 Part 1 → Task 3; Part 2 → Tasks 4–7; Part 3 calc bench → Task 9; Part 4 navigation → Task 10; Part 5 sims → Tasks 11–12; §5 damage mechanisms → Task 5; §6 build/tooling → Task 1; §7 pricing/listing → Tasks 2/14; §8 gates → Task 13/14; §9 out-of-scope → Global Constraints (no external-pressure/branch math, no real tables). The new Practice Flange Table (§2 instrument 5) is covered by Task 8 Step 2 + Task 9 station 8. ASME V Articles 9 & 10 (new vs Book 1) → Task 7 Step 1. Thermal-expansion station → Task 9 Step 2 station 7.

**Placeholder scan** — no TBD/TODO; `[VERIFY]` tags are the intended SME-gate mechanism, not plan placeholders. Item budgets are concrete and sum to 745.

**Type/name consistency** — SLUG `API570-Inspector`, folder `Book-02-Piping/`, TITLE constant `"API 570 Exam Prep 2026-2027"` vs listing title `"API 570 Exam Study Guide 2026-2027"` used consistently. PCC-2 count = 12 everywhere. Item regexes match the cloned script (`^\*\*Q\d+\.` stems, `^\*\*\d+\.\s` flashcards). CHAPTER_ORDER file names match the per-task Files blocks.
