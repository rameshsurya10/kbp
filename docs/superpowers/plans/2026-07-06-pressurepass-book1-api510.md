# PressurePass Book 1 — API 510 Pressure Vessel Inspector Exam Prep — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a print- and Kindle-ready API 510 exam study guide (~340–380 pp, ~745 practice items marketed as "700+") that mirrors the real exam's closed-book/open-book split, owns the calculation-workshop differentiator, is copyright-clean (zero API/ASME text), and is SME-gated before publish.

**Design source of truth:** `docs/superpowers/specs/2026-07-06-pressurepass-book1-api510-design.md`. The chapter scope tracks the official API 510 Body of Knowledge (Sept 2025–May 2026 cycle); Gate 0 reconciles against the September 2026 BOK before SME review.

**Architecture:** Reuse WeldPass Book 3's Markdown→pandoc→WeasyPrint pipeline verbatim (copy scripts + CSS, edit header constants only). Five parts: exam decoded → closed-book core → calculation bench → open-book navigation → simulation.

**Tech stack:** Python 3, pandoc 3.x (vendored under sibling books' `pandoc-temp/`), WeasyPrint, Pillow. No new dependencies.

## Global Constraints

- **HARD RULE — zero copyright reproduction:** No API 510/571/572/576/577/578, ASME V/VIII/IX, or ASME PCC-2 text — not a sentence, not a close paraphrase, not a reproduced table (including any single row of an allowable-stress or joint-efficiency table). Drills reference paragraph/table/article **numbers** and **topics** only; every numeric input a calculation needs is stated in the problem stem; worked examples run on invented values.
- **Disclaimers required** in front matter: not affiliated with, authorized by, endorsed by, or sponsored by API, ASME, or ASM International; nominative use of "API 510" to identify the exam only; no text from any API/ASME publication appears in the book.
- **`[VERIFY]` discipline:** every specific factual claim — real paragraph/table/article **location**, exam question counts/timing/windows, pass rates, eligibility rules, effectivity-stack composition, damage-mechanism scope list — carries an inline `[VERIFY]` tag until SME clearance. Part 4 navigation-map location claims are the highest-risk category.
- **Two source-of-truth rules for numbers:**
  - Claims about the **real** exam/codes → `[VERIFY]` + row in `SME-PUNCHLIST.md`.
  - Drills against the book's **own** invented "PressurePass Practice Vessel File" use that file's end-of-file VALUES-INDEX comment as source of truth — no `[VERIFY]`, but must be internally consistent, and every calc stem must still be self-contained.
- **Units:** every calculation chapter teaches and drills BOTH US customary and SI, mirroring the exam. Worked solutions show unit handling explicitly.
- **Author / pen name:** `Cole Brandt` (exact string, same as WeldPass).
- **Trim:** 6 × 9 in. **Reading level:** Grade 8–10 technical.
- **Slug:** `API510-Inspector`. **Book folder:** `PressurePass-API/Book-01-Vessels/`.
- **Publish position:** Book 1 of 3. Cross-sell to WeldPass CWI series (shared audience); forward-sell Books 2 (API 570) and 3 (API 653) as "coming next" without dates.
- **Item target:** ~745 total; per-chapter targets in each task (sum = 745).
- **MCQ format:** `**Qn.** stem` then `A. `–`D. ` option lines (no "all/none of the above"); key as `**Qn: X** one-line rationale` (calculation items: full worked solution in the key). Correct-letter spread ~25% each — run the key-balance check per file (drafters skew B).
- **Teaching beat format:** `**what it is.**` / `**why it matters.**` / `**on the test.**` / `**memory hook.**`.
- **Damage-mechanism template (Ch 5 only):** what it is / where it lives (susceptible materials & equipment) / what it looks like (morphology) / critical factors / on the test / memory hook.
- **Page breaks:** literal `\newpage` lines. **Drafting scaffolding:** each chapter opens with a `<!-- drafting-notes ... -->` block (stripped at build).
- **Git:** the user commits manually. Do NOT run `git add`/`git commit`. Where a step says "commit," pause and report the task complete for the user to commit.
- **No publish/upload actions anywhere in this plan.** Gate 0 (Sept-2026 BOK reconciliation) + SME gate first.
- **Do NOT introduce `format_cover.py`** — cover pipeline is `compose_cover.py` only.

---

## File Structure

All paths under `PressurePass-API/Book-01-Vessels/`:

- `generate_book.py`, `compose_cover.py`, `compose_paperback.py`, `kdp_style.css` — copied from `WeldPass-CWI/Book-03-CodeNav/`, constants edited.
- `CONTENT-OUTLINE.md`, `KDP-LISTING.md`, `SME-PUNCHLIST.md` — book-level docs.
- `manuscript/` — one `.md` per row below. `output/` — build artifacts. `cover/` — text-free front photo + fonts + `front-art-SOURCE.txt` license record.

Manuscript file list (CHAPTER_ORDER) with item budget (sum 745):

```
00-front-matter.md                    —    title, disclaimers, how-to-use, 8-week study plan
# Part 1 — the exam, decoded
01-exam-decoded.md                    15   170/140 Qs, 110 CB + 60 OB, 7.5-h day, windows,
                                           eligibility ladder, pass-rate reality, effectivity-sheet
                                           system, the official exclusion list as strategy [VERIFY]-heavy
# Part 2 — closed-book core
02-api510-code-core.md                35   scope, definitions, owner/user-inspector-jurisdiction
                                           roles, certification rules
03-inspection-practice-intervals.md   35   inspection types (internal/external/on-stream/CUI),
                                           RP 572 practices, interval-setting logic
04-data-eval-records.md               25   data evaluation concepts, corrosion-monitoring CMLs,
                                           records & reports
04b-mixed-review-1.md                 20   Ch 1–4
05-damage-mechanisms.md               40   exactly the 15 BOK-listed API 571 mechanisms + terms
06-pressure-relief-devices.md         25   RP 576: device types, inspection, common deficiencies
07-welding-for-inspectors.md          30   RP 577 + API 510/ASME VIII welding rules, PWHT concepts
08-wps-pqr-workshop.md                35   Section IX review method: essential vs non-essential
                                           variables, P-numbers (1/3/4/5/8), mechanical tests,
                                           welder qualification — single-process limits per BOK
08b-mixed-review-2.md                 20   Ch 5–8
09-nde-methods.md                     35   ASME V Articles 1, 2, 6, 7, SE-797 + VIII/510 NDE rules
10-material-verification.md           15   RP 578 PMI programs
11-repairs-alterations-rerating.md    35   510 repair/alteration/rerate authority chain + the 13 (of 14 BOK-listed)
                                           tested PCC-2 articles as a repair-method decision map
11b-mixed-review-3.md                 20   Ch 9–11
# Part 3 — calculation bench
12-calc-bench-core.md                 45   stations 1–4: corrosion rate/remaining life/intervals ·
                                           joint efficiency selection · static head · internal
                                           pressure (shell + heads, both directions t↔MAWP)
12b-calc-bench-advanced.md            35   stations 5–9: test pressure w/ temp correction · impact-
                                           exemption logic · fillet throat↔leg + opening welds ·
                                           nozzle-reinforcement concepts · external-pressure rules-only
# Part 4 — open-book navigation
13-navigation-maps.md                 50   what-lives-where maps for all 10 reference documents +
                                           timed find-the-paragraph drills [VERIFY]-heaviest chapter
# Appendix dataset
19-practice-vessel-file.md            —    invented plant: 6–8 vessel data sheets, thickness surveys,
                                           practice E-table (PressurePass-original, clearly labeled),
                                           VALUES-INDEX comment at end of file
# Part 5 — simulation
21-sim-exam-closed-book.md            110  timed 2.75 h, mirrors real closed-book half
22-sim-exam-open-book.md              60   timed 3.75 h, navigation + calculation style
24-rapid-fire-drill.md                60   one-line recall, last-night cram
99-back-matter.md                     —    formula card (original layout), unit-conversion sheet,
                                           glossary, exam-day checklist, cross-sell (WeldPass +
                                           Books 2–3 forward-sell)
```

---

## Task 1 — Scaffold folder + tooling + smoke build

- [ ] **Step 1:** Create `PressurePass-API/Book-01-Vessels/{manuscript,cover,output}`; copy `generate_book.py`, `compose_cover.py`, `compose_paperback.py`, `kdp_style.css` from `WeldPass-CWI/Book-03-CodeNav/`.
- [ ] **Step 2:** Edit `generate_book.py` constants: SLUG `API510-Inspector`, TITLE/SUBTITLE strings, AUTHOR `Cole Brandt`, CHAPTER_ORDER = file list above, pandoc path resolution unchanged.
- [ ] **Step 3:** Write minimal `00-front-matter.md` (`# Title` line) + `01-exam-decoded.md` stub (one heading + one Q/A block) so the smoke build has input.
- [ ] **Step 4:** Run `python3 generate_book.py` (smoke) — verify pandoc + WeasyPrint resolve and a PDF lands in `output/`.
- [ ] **Step 5:** Report task complete for user commit. Suggested: `chore(pressurepass): scaffold Book 1 API 510 folder + tooling`.

## Task 2 — Book-level docs

- [ ] **Step 1:** Write `CONTENT-OUTLINE.md`: series header (PressurePass Book 1 of 3), HARD RULE block, the reading-order table above verbatim (with budgets), teaching-beat + MCQ format blocks, item total 745.
- [ ] **Step 2:** Write `SME-PUNCHLIST.md`: gate explanation (mirror Book 3's header including the account-risk paragraph), empty checklist table, seeded with: **Gate 0 row — reconcile whole manuscript against the September 2026 BOK + effectivity sheet when published by API**; exam format numbers (170/140/110/60, 2.75 h/3.75 h, 7.5-h day); three windows; eligibility ladder; pass-rate figures; the 15-mechanism scope list; ASME V article scope (1, 2, 6, 7, SE-797 only); the PCC-2 article list (14 BOK-listed: 101 Introduction + 13 technique articles); single-process/P-number WPS limits; "both units systems" claim; blanket row for every real paragraph/table location cited in Ch 13 and both sims.
- [ ] **Step 3:** Write `KDP-LISTING.md` scaffold: title "API 510 Exam Study Guide 2026-2027", subtitle "Pressure Vessel Inspector Certification Prep — 700+ Practice Questions, Calculation Workshop, Closed-Book & Open-Book Practice Exams", 7 keyword slots seeded per design §7 (all `[VERIFY market]`), 2 category slots `[VERIFY]`, description leading with the pass-rate/navigate-calculate-pass hook, pricing **PB $41.99 / Kindle $9.99 + KDP Select**, API/ASME trademark disclaimer block.
- [ ] **Step 4:** Verify outline budgets sum to 745.
- [ ] **Step 5:** Report task complete for user commit.

## Task 3 — Front matter + Ch 1 (exam decoded)

- [ ] **Step 1:** Write `00-front-matter.md`: title page, copyright, **API/ASME/ASM non-affiliation + no-reproduced-text disclaimers**, "important notice" (must study current official editions per effectivity sheet), how-to-use (three reader paths: first-timer / retaker / calc-weak), 8-week study plan.
- [ ] **Step 2:** Write `01-exam-decoded.md` per budget: exam-day anatomy, closed-vs-open-book strategy, effectivity-sheet system, eligibility ladder, scoring/pass-rate reality, the official exclusion list as scope weapon, on-screen PDF navigation vs paper. Every specific number `[VERIFY]` + punchlist row. 15-item drill + key.
- [ ] **Step 3:** Build; verify rendering, page breaks, disclaimer presence, item count.
- [ ] **Step 4:** Report task complete for user commit.

## Task 4 — API 510 code core (Ch 2–4 + Mixed Review 1)

- [ ] **Step 1:** Write `02-api510-code-core.md` (35), `03-inspection-practice-intervals.md` (35), `04-data-eval-records.md` (25) — original teaching, four beats, concept-level; any real paragraph location cited → `[VERIFY]` + punchlist append.
- [ ] **Step 2:** Write `04b-mixed-review-1.md` (20) spanning Ch 1–4.
- [ ] **Step 3:** Build; verify counts + copyright sanity scan (no API-510 sentence structures echoed).
- [ ] **Step 4:** Report task complete for user commit.

## Task 5 — Damage mechanisms (Ch 5)

- [ ] **Step 1:** Write `05-damage-mechanisms.md` (40): exactly the 15 BOK mechanisms on the damage-mechanism template; original descriptions from general corrosion-engineering knowledge — no API 571 phrasing; mechanism *list membership* itself tagged `[VERIFY]` once against the current BOK.
- [ ] **Step 2:** Build; verify count; copyright scan.
- [ ] **Step 3:** Report task complete for user commit.

## Task 6 — Relief, welding, WPS workshop (Ch 6–8 + Mixed Review 2)

- [ ] **Step 1:** Write `06-pressure-relief-devices.md` (25) and `07-welding-for-inspectors.md` (30).
- [ ] **Step 2:** Write `08-wps-pqr-workshop.md` (35): the review method as a repeatable checklist (variables → tests → qualification range), honoring the BOK limits (single process; SMAW/GTAW/GMAW/SAW; P-No. 1/3/4/5/8; no supplemental essential variables); include 2–3 invented practice WPS/PQR/WPQ record sets (PressurePass-original) for record-review drills.
- [ ] **Step 3:** Write `08b-mixed-review-2.md` (20) spanning Ch 5–8.
- [ ] **Step 4:** Build; counts; copyright scan.
- [ ] **Step 5:** Report task complete for user commit.

## Task 7 — NDE, material verification, repairs (Ch 9–11 + Mixed Review 3)

- [ ] **Step 1:** Write `09-nde-methods.md` (35) scoped to ASME V Articles 1, 2, 6, 7, SE-797 only (scope claim `[VERIFY]`), plus VIII/510 NDE rules conceptually.
- [ ] **Step 2:** Write `10-material-verification.md` (15) and `11-repairs-alterations-rerating.md` (35) — the 13 PCC-2 repair-technique articles (BOK lists 14 incl. 101 Introduction) as a which-repair-method decision map (article numbers `[VERIFY]`).
- [ ] **Step 3:** Write `11b-mixed-review-3.md` (20) spanning Ch 9–11.
- [ ] **Step 4:** Build; counts; copyright scan.
- [ ] **Step 5:** Report task complete for user commit.

## Task 8 — Practice Vessel File (appendix dataset)

- [ ] **Step 1:** Write `19-practice-vessel-file.md`: invented plant ("Meridian Gulf Processing" or similar — verify name is not a real operating company), 6–8 vessel data sheets (nameplate data, dims, materials by P-number, corrosion allowance, thickness-survey history per CML), one practice joint-efficiency table clearly labeled PressurePass-original, prominent "all values invented for practice" notice.
- [ ] **Step 2:** Append the end-of-file `<!-- VALUES-INDEX ... -->` comment: every number that downstream drills may reference, as single source of truth.
- [ ] **Step 3:** Build; verify tables render inside 6×9 margins.
- [ ] **Step 4:** Report task complete for user commit.

## Task 9 — Calculation bench (Ch 12 + 12b)

- [ ] **Step 1:** Write `12-calc-bench-core.md` (45): stations 1–4, each = taught method (original words, both unit systems) → 2–3 fully worked examples on Practice Vessel File data → drill set with worked-solution keys. Internal-pressure station covers t and MAWP both directions for cylindrical shells + ellipsoidal/hemispherical heads, with corrosion-allowance handling.
- [ ] **Step 2:** Write `12b-calc-bench-advanced.md` (35): stations 5–9; external-pressure station is rules-awareness only (no calcs — mirrors BOK).
- [ ] **Step 3:** Cross-check every worked example against the VALUES-INDEX; recompute every key numerically (script or manual double-pass) — a wrong worked answer is a book-killer in this niche.
- [ ] **Step 4:** Build; counts; copyright scan (formulas taught in original prose, no code-text framing).
- [ ] **Step 5:** Report task complete for user commit.

## Task 10 — Open-book navigation training (Ch 13)

- [ ] **Step 1:** Write `13-navigation-maps.md` (50): what-lives-where structure maps for API 510, 571, 572, 576, 577, 578, ASME V, VIII Div 1, IX, PCC-2 — presented as "to find X, go to ¶/Article N" with EVERY location `[VERIFY]`-tagged; then timed find-the-paragraph drills + the 3.75-min/Q open-book pacing method.
- [ ] **Step 2:** Append every distinct location claim as its own punchlist row (this chapter feeds most of the SME workload — mirror Book 3's `SME-PUNCHLIST-LOCATIONS.md` pattern if rows exceed ~30).
- [ ] **Step 3:** Build; counts.
- [ ] **Step 4:** Report task complete for user commit.

## Task 11 — Simulated exams (Ch 21–22)

- [ ] **Step 1:** Write `21-sim-exam-closed-book.md` (110): timed 2.75 h; topic mix proportional to Parts 2–3 budgets; no dataset dependence (self-contained stems).
- [ ] **Step 2:** Write `22-sim-exam-open-book.md` (60): timed 3.75 h; navigation-style ("where would you find…") + calculation items with all inputs in stems.
- [ ] **Step 3:** Build; counts; key-balance both files; copyright scan.
- [ ] **Step 4:** Report task complete for user commit.

## Task 12 — Rapid-fire + back matter

- [ ] **Step 1:** Write `24-rapid-fire-drill.md` (60 one-liners) and `99-back-matter.md` (formula card in original layout, unit-conversion sheet, glossary, exam-day checklist, WeldPass cross-sell + Books 2–3 forward-sell, repeat disclaimers).
- [ ] **Step 2:** Build; verify.
- [ ] **Step 3:** Report task complete for user commit.

## Task 13 — Final sweep (gate preparation)

- [ ] **Step 1:** Whole-book `[VERIFY]` reconciliation: every inline tag has a punchlist row; expand blanket rows into per-location rows; write the punchlist HANDOFF SUMMARY (status, scope, tag counts, what an SME must do).
- [ ] **Step 2:** Whole-book copyright scan — zero API/ASME text or close paraphrase; attest in the punchlist.
- [ ] **Step 3:** Key-balance across all MCQ files (~25% per letter); recompute all calculation keys once more.
- [ ] **Step 4:** Full build QA: 0 blank pages, force-broken Q/A rendering, TOC, page count recorded for cover.
- [ ] **Step 5:** Report task complete for user commit. Book is now **DRAFT-COMPLETE / SME-GATED** (plus Gate 0: Sept-2026 BOK reconciliation when API publishes it).

## Task 14 — Cover + listing finalize

- [ ] **Step 1:** Source hi-res **text-free** refinery/pressure-vessel photo (Pexels/Unsplash; record URL + license in `cover/front-art-SOURCE.txt`) → `cover/front-art.png`. Safety-orange + charcoal palette (new series identity; distinct from WeldPass blue).
- [ ] **Step 2:** Edit `compose_cover.py` constants (titles, PAGE_COUNT from Task 13, spine text "API 510 PRESSURE VESSEL INSPECTOR", back-cover WHAT'S INSIDE + disclaimer; barcode corner clear).
- [ ] **Step 3:** Run `python3 compose_cover.py` → wrap PDF + eBook JPG; verify spine width vs page count, no text in KDP dead zones.
- [ ] **Step 4:** Tighten `KDP-LISTING.md` keywords/categories (resolve `[VERIFY market]` via KDP search checks where possible; SME-independent).
- [ ] **Step 5:** Report task complete for user commit. Remaining before publish: Gate 0 + SME clearance + user upload.
