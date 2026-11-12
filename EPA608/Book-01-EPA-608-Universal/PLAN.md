# PLAN — EPA 608 Universal Exam Study Guide 2027 (EPA608 Book 1)

Scaffolded 2026-11-12. Pen name **Cole Brandt** (shared with the WeldPass CWI
and PressurePass API inspection books: a different field, so no cross-book
text gates). B&W interior, 8.5 x 11, US market, US spelling. Exam facts:
EXAM-FACTS.md (Gate 0 PASS). Pipeline cloned from CRCST/Book-01-HSPA-CRCST
(same item contract, QA gates, exam merge/sequence tools, blind solves, build,
TOC, cover_wrap + listing gate). Regulatory numbers: `tools/refcache/KEY-FACTS.md`.

## 1. Title, counts, format

| Field | Value |
|---|---|
| Title | EPA 608 Universal Exam Study Guide 2027 |
| Subtitle | 800 Practice Questions, 3 Full-Length Practice Exams and Plain-English Review of Core, Type I, Type II and Type III, Including A2L and A3 Refrigerants |
| Author | Cole Brandt (first name "Cole", last name "Brandt") |
| Slug | EPA608-2027 |
| Items | **800** = 500 chapter items + 3 x 100-item Universal practice exams |
| Exams | 3 x 100 items at the real Universal split 25 Core / 25 Type I / 25 Type II / 25 Type III, printed in section order. **No time limit is printed as official** (EPA and the regulation state none; it is set by the testing program) |
| Interior | B&W, mirrored margins (CRCST kdp_style.css, unchanged) |
| Page budget | ~320 pp; hard ceiling 400 |
| Price (proposal) | **$34.99** paperback (print ≈ 1.00 + 0.017 x 320 = $6.44 → royalty ≈ $14.55) vs **$39.99** (royalty ≈ $17.55 at 320 pp); Kindle $12.99 — user decides at listing (§6) |

DECIDED 2026-11-12: the old subtitle claim "Updated for the 2027 Question Bank" was DROPPED (it rested on SECONDARY sources
(EXAM-FACTS §5)). Inside the book it is always worded "the certifying
organizations report a revised question bank"; never "EPA announced".

## 2. Item allocation

| Code | Section | Real test | Exam items (each) | Chapter items |
|---|---|---|---|---|
| core | Core (Group 1) | 25 | 25 (Q1-25) | 200 (Ch2 40 + Ch3 40 + Ch4 40 + Ch5 30 + Ch6 25 + Ch7 25) |
| t1 | Type I, small appliances | 25 | 25 (Q26-50) | 80 (Ch8) |
| t2 | Type II, high-pressure | 25 | 25 (Q51-75) | 140 (Ch9 70 + Ch10 70) |
| t3 | Type III, low-pressure | 25 | 25 (Q76-100) | 80 (Ch11) |
| | **Total** | **100** | **100** | **500** |

Book total 800 (`qa/domain_mix.py` BOOK_TOTAL; `strip_verify.py` EXPECTED_TOTALS).
Drafting lanes per exam = one per section (`drafts/examN-core.md`, `-t1`,
`-t2`, `-t3`), each numbered in its final range (`domain_mix.SECTION_RANGE`).

## 3. Outline codes (book numbering of EPA's Test Topics page)

Source: `tools/refcache/epa608_test_topics.txt` (EPA, updated Dec 5 2025).
Codes are the book's grouping of EPA's headings; EPA's topic wording is never
printed. `qa/outline_coverage.py` OUTLINE_TOPICS is the authority (24 codes).

| Code | Section | Topic group (EPA heading it groups) |
|---|---|---|
| C.1 | core | Ozone depletion and the environment: CFC/HCFC/HFC, chlorine, ODP, GWP, health effects (Environmental Impacts) |
| C.2 | core | Clean Air Act, Montreal Protocol, phaseout dates (CFC, R-22), venting prohibitions, maximum penalty; AIM Act HFC phasedown context (Clean Air Act and Montreal Protocol) |
| C.3 | core | Section 608 regulations: pressure classes, self-contained vs system-dependent equipment, covered equipment, equipment certification, AHRI 700 reclaim standard, sales restriction, disposal, records (Section 608 Regulations) |
| C.4 | core | Substitute refrigerants, oils, blends, fractionation, no drop-ins; A2L/A3 refrigerants and safety classes (Substitute Refrigerants and oils) |
| C.5 | core | Refrigeration cycle states and pressures, gauges (color codes, ranges, use), leak detection (Refrigeration; Leak Detection) |
| C.6 | core | Recover / recycle / reclaim, avoiding mixed refrigerants, recovery speed factors, dehydration evacuation (Three R Definitions; Recovery Techniques; Dehydration Evacuation) |
| C.7 | core | Exposure risks, PPE, recovery vs disposable cylinders, 80 percent fill, nitrogen with regulator and relief valve, shipping labels (Safety; Shipping) |
| I.1 | t1 | Small-appliance definition and Type I scope (Recovery Requirements) |
| I.2 | t1 | Type I recovery requirements by compressor status and equipment date, Nov 15 1993 (Recovery Requirements) |
| I.3 | t1 | Recovery techniques: P-T to identify refrigerant and noncondensables, passive (system-dependent) recovery, two access valves, operate working compressors, remove solderless fittings, HFC-134a for CFC-12 (Recovery Techniques) |
| I.4 | t1 | Type I safety: decomposition products at high temperature (Safety) |
| II.1 | t2 | Leak signs, leak test before charging, nitrogen with trace R-22 (Leak Detection) |
| II.2 | t2 | Leak-repair rates, records, extensions (82.157 and 84.106) (Leak repair requirements) |
| II.3 | t2 | Liquid first, speeding recovery, cross-contamination, wait for pressure rise (Recovery Techniques) |
| II.4 | t2 | Evacuation by disposal / major vs non-major / leaky vs not / 200 lb / 1993 equipment; major repair definition; 15-lb system-dependent limit (Recovery Requirements) |
| II.5 | t2 | Identifying refrigerant, P-T (psig + 14.7 = psia), component states, no hydrocarbon retrofits (Refrigeration) |
| II.6 | t2 | Hermetic compressors under vacuum, ASHRAE 15 equipment-room sensors (Safety) |
| III.1 | t3 | Pressurizing methods (hot water / system heating device, then nitrogen), signs of leakage (excess purging), maximum test pressure (Leak Detection) |
| III.2 | t3 | Leak inspections, chronic leakers, allowable leak rates (Leak repair requirements) |
| III.3 | t3 | Liquid then vapor, heat oil to 130 °F, circulate/remove water, recovery-device high-pressure cut-out (Recovery Techniques) |
| III.4 | t3 | Vapor before liquid, charge through the evaporator charging valve (Recharging Techniques) |
| III.5 | t3 | Evacuation levels and repair types; pressurizing for non-major repair (Recovery Requirements) |
| III.6 | t3 | Purge units, P-T of low-pressure refrigerants (Refrigeration) |
| III.7 | t3 | ASHRAE 15 equipment room, R-123 refrigerant sensor, rupture discs (Safety) |

Every teaching heading carries its code(s) and an anchor `{#chNN-name}`:
`## Leak-rate thresholds (II.2) {#ch09-leak-rate-thresholds}`.

## 4. Chapter plan (10 chapters + 3 exams + front/back matter)

| File | Ch | Title | Section | Items | Outline codes | Figures |
|---|---|---|---|---|---|---|
| 00-front-matter.md | — | Title, copyright + disclaimer, how to use, study plans | — | 0 | — | — |
| 01-exam-decoded.md | 1 | The EPA 608 Exam Decoded (from EXAM-FACTS only) | — | 0 | — | — |
| 02-ozone-climate-law.md | 2 | Ozone, Climate and the Law (CAA, Montreal Protocol, phaseouts, AIM Act HFC phasedown, penalties) | core | 40 | C.1, C.2 | F1 |
| 03-section-608-rules.md | 3 | Section 608 Rules: Venting, Sales, Certification, Reclaim and Records | core | 40 | C.3 | — |
| 04-refrigerants-oils-a2l.md | 4 | Refrigerants, Oils, Blends and the New A2L/A3 Refrigerants | core | 40 | C.4 | F2 |
| 05-cycle-gauges-leaks.md | 5 | The Refrigeration Cycle, Pressure-Temperature, Gauges and Leak Detection | core | 30 | C.5 | F3, F4 |
| 06-recovery-evacuation.md | 6 | Recover, Recycle, Reclaim and Evacuation | core | 25 | C.6 | F5 |
| 07-safety-cylinders-shipping.md | 7 | Safety, Cylinders and Shipping | core | 25 | C.7 | F6 |
| 08-type-i-small-appliances.md | 8 | Type I: Small Appliances | t1 | 80 | I.1-I.4 | F7 |
| 09-type-ii-leaks-repair.md | 9 | Type II: Leak Detection and Leak Repair Rules | t2 | 70 | II.1, II.2 (II.5 where leak signs need P-T) | — |
| 10-type-ii-recovery-safety.md | 10 | Type II: Recovery, Evacuation and Safety | t2 | 70 | II.3-II.6 | — |
| 11-type-iii-low-pressure.md | 11 | Type III: Low-Pressure Systems and Chillers | t3 | 80 | III.1-III.7 | F8 |
| 12-practice-exam-1.md | — | Universal Practice Exam 1 (100 Q, 25 per section) | all | 100 | — | — |
| 13-practice-exam-2.md | — | Universal Practice Exam 2 | all | 100 | — | — |
| 14-practice-exam-3.md | — | Universal Practice Exam 3 | all | 100 | — | — |
| 99-back-matter.md | — | Scoring worksheets, Key Dates and Numbers, abbreviations, glossary, sources, figure credits | — | 0 | — | — |

Totals: core 200, t1 80, t2 140, t3 80 = 500 chapter; 800 overall.
Note: Ch9 + Ch10 split Type II by topic group, so a II.5 (P-T) heading may
appear in either; each item's TEACH anchor must sit in its own file.

## 5. Figures (original SVG, code-drawn; planned, not drawn)

Figure numbers print in order of first reference (`qa/fig_order_check.py`),
so the files are numbered by chapter order. "Brief" = the ID in the scaffold
brief.

| Print | Brief | File | Ch | Shows |
|---|---|---|---|---|
| F1 | F5 | f01-ozone-depletion-chain.svg | 2 | CFC reaches the stratosphere → UV breaks it → chlorine atom → destroys ozone (chain, repeated) |
| F2 | F8 | f02-safety-class-grid.svg | 4 | ASHRAE 34 safety-class grid: toxicity A/B by flammability 1, 2L, 2, 3 — **class names only**, no copied table, with sourced example refrigerants (R-32, R-454B = A2L per SNAP) |
| F3 | F1 | f03-refrigeration-cycle.svg | 5 | Compressor → condenser → metering device → evaporator; high side / low side; vapor/liquid states |
| F4 | F2 | f04-manifold-gauges.svg | 5 | Manifold gauge set: low-side (compound) and high-side gauges, three hoses, connections to service valves; colors named in words |
| F5 | F3 | f05-recovery-setup.svg | 6 | System → recovery machine → recovery cylinder; liquid recovered first, then vapor |
| F6 | F4 | f06-recovery-cylinder.svg | 7 | Recovery cylinder: body and top labeled "gray" and "yellow" in words, 80 percent fill line (EPA test-topic guidance), liquid and vapor valves, relief valve |
| F7 | F6 | f07-small-appliance-passive-recovery.svg | 8 | Small appliance with high- and low-side access (piercing) valves, passive recovery to a non-pressurized container |
| F8 | F7 | f08-low-pressure-chiller.svg | 11 | Low-pressure chiller: evaporator below atmospheric pressure, purge unit, rupture disc, evaporator charging valve — **no psig values** (none sourced; GAPS.md) |

Rows in `figures/design-widths.json` at 6.5 in; `figures/build_svgs.py`
prints PENDING for each until drawn.

## 6. Build sequence

1. **Scaffold** (done 2026-11-12): CRCST tooling cloned and re-keyed; pytest
   286 pass / 3 skip; run_all ALL GATES PASS (5 PENDING).
2. **Sources** (done 2026-11-12): 110 cached rows, 9 gaps (`tools/refcache/GAPS.md`);
   `KEY-FACTS.md` written.
3. **Seed `sme/00-high-risk.md`** from KEY-FACTS (leak-repair rule split,
   Table 1, dates, penalty, sales scope, exam facts).
4. **Ch2-Ch11 in parallel** (one writer per file, WRITER-BRIEF.md) with
   `sme/NN-file.md` ledgers; blind solve per chapter.
5. **Figures F1-F8**, then placement.
6. **Ch1 + front + back matter** (Key Dates and Numbers from KEY-FACTS).
7. **Exams:** `exam-briefs/lanes.md` (generate anchor lanes once chapters are
   approved), 12 parallel lanes (3 exams x 4 sections), `tools/merge_exam.py`,
   `tools/fix_exam_sequence.py`, cross-exam overlap scan, blind solves.
8. **Final QA + build** (`run_all.sh`, pytest, `strip_verify.py --build`, TOC,
   DOCX TOC fix, US-spelling grep of the PDF).
9. **Cover** (concepts → user pick → finished wrap → explicit OK) + **listing**
   + upload with OK at each KDP step.

## 7. Open decisions (orchestrator / user)

1. **Price:** $34.99 proposed vs $39.99 (§1). Memory records a user rule from
   the PSI real-estate book that flagship paperbacks do not go below $40, while
   CCMA ($36.99) and Phlebotomy ($34.99) went lower — confirm which applies.
2. **SME pass recommended** for the regulatory thresholds (two leak-repair
   programs, Table 1, small-appliance percentages, penalty figure, dates). A
   certified HVAC/R technician or refrigerant-compliance reviewer.
3. **RESOLVED 2026-11-12: subtitle now ends "Including A2L and A3 Refrigerants".** The old "Updated for the 2027 Question Bank" rested on secondary
   sources only (EXAM-FACTS §5). Keep, soften (e.g. "...for 2027, with A2L and
   A3 Refrigerants"), or wait for an EPA notice.
4. **Practice-exam timing:** no official time limit exists. Print none (current
   gate), or print a clearly labeled suggested practice pace.
5. **Leak-repair teaching scope:** the bank most likely still reflects 82.157
   (50 lb, class I/II); current law adds 84.106 (15 lb, HFC/GWP > 53, from Jan 1
   2026). Plan: teach both, key exam items on whichever rule the stem names,
   never on an ambiguous "allowable leak rate for appliances over 50 lb" without
   naming the refrigerant class.
6. **Penalty figure:** current inflation-adjusted CAA figure is $124,426/day
   (40 CFR 19.4); older materials and possibly the bank use lower figures. Teach
   the current figure dated; avoid keying an item on an exact dollar amount.
