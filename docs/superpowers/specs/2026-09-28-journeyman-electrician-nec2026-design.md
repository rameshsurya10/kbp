# ElectricPass Book 1 — Journeyman Electrician Exam Prep, 2026 NEC — Design

**Date:** 2026-09-28 · **Status:** DESIGN (awaiting user review) · **Series:** ElectricPass (new vertical)
**Working dir (to create):** `/home/development1/Desktop/kbp/ElectricPass/Book-01-Journeyman-NEC2026/`
**Pen name:** `Dane Ostrander`, which returned zero Amazon book results on 2026-09-28. The other clean names were Hollis Brandvold, Merritt Calloway, Brody Tallman, Everett Kincaid and Lane Harrower. Keep this name separate from Cole Brandt, Elliot Mayfield, Dean Whitaker, Ray Mercer and the colleague's Raymond T. McCabe.

## 1. Why this book (decision record)

A demand scan on 2026-09-28 (live amazon.com, en_US, top 5 organic results across 22 exams) ranked journeyman electrician as the best mix of demand, price and openness to new books:

| Book | Best Sellers Rank | Published | Paperback | Pages | Ratings |
|---|---|---|---|---|---|
| Hopperfield Education | #7,022 | 2026-07-28 | $37.97 | — | — |
| Daniel Harper, "NEC 2026" | #8,178 | 2026-01-06 | $39.81 | — | 206, 4.7★ |
| MS Publications (now 2026) | #31,490 | 2024-09-09 | $37.63 | 224 | 501, 4.4★ |
| Ray Holder 2026 | #43,864 | 2025-11-11 | $28.26 | 196 | 92 |

Two 2026 books hold #1 and #2 on the shelf, so the shelf is still open. The competitors carry about 400 questions in about 200 pages. None is built around what moved from the 2023 NEC to the 2026 NEC.

**Timing:** the exams have just switched to the 2026 NEC:
- Texas (PSI): from 2026-09-01
- Colorado (PSI): from 2026-08-01
- Minnesota (DLI): from 2026-09-08

All three were confirmed in primary bulletins on 2026-09-28. BLS projects about 72,700 electrician openings a year.

Other shelves compared (full data in memory `project_niche_scan_2026_09_28`): ATI TEAS has bigger demand but is brand-dominated (runner-up). NMLS has mid-level demand (#61k).

## 2. Verified exam facts (Gate-0 anchored)

| | Texas (PSI) | Colorado (PSI) | Minnesota (DLI) | ICC G17 |
|---|---|---|---|---|
| Items | NEC Knowledge 59 (56 scored) + Calculations 26 (24 scored) | 90 scored + up to 10 unscored | 80 | 80 |
| Time | 130 + 110 min | 240 + 30 min | 5.5 h | 4 h |
| Pass mark | 70% on each part | 70% | 70% | not stated |
| References | Own softbound NEC. Pre-exam highlighting and notes allowed. Only the publisher's permanent tabs; no homemade tabs, no Handbook | NEC + formula page provided, no marking | Untabbed NEC provided + calculator | NEC + Ugly's |

**Primary sources:**
- Texas: PSI bulletin 1682, updated 2026-09-15. The old TDLR PDF (2023 NEC, 80 items / 240 minutes) is **stale**.
- Colorado: PSI bulletin 3399.
- Minnesota: DLI LicensingExaminationGuide.pdf.
- ICC: icc-exam.com OL-17.

**Content weights used to size chapters.** These blend the Texas, Colorado and ICC G17 outlines:

| Topic | Weight |
|---|---|
| Wiring methods | ~20% |
| Branch circuits + feeders | ~18% |
| Grounding and bonding | ~12% |
| Equipment + overcurrent | ~12% |
| Services / separately derived systems | ~10% |
| Motors, transformers and control | ~10% |
| Special occupancies and equipment (incl. PV/EV) | ~10% |
| General, definitions and theory | ~8% |

**State-variable facts: never state them as universal.**
- Which NEC edition is tested:
  - North Carolina: still 2020
  - Washington: 2023, with 2026 expected about 2026-12-31 (UNVERIFIED)
- Item counts, time limits and allowed references all differ by state.

Chapter 1 carries a "confirm your state's edition and rules" table and never claims every state tests the 2026 NEC.

**2026 NEC changes the book is built on. Each is a Gate-0 item to confirm in NFPA 70-2026 before drafting depends on it:**
- Load calculations moved from Article 220 to the new **Article 120**, and nearly every section number changed.
- The dwelling general lighting load dropped from **3 to 2 VA/ft²**.

Both come from several secondary sources and have not yet been read in the NFPA text.

## 3. Copyright-safe model (non-negotiable; the account is one strike from termination)

**Allowed:**
- Article, section and table numbers as locations
- Individual values used inside a question ("12 AWG copper, 75°C column")
- Electrical formulas (Ohm's law, power, voltage drop), which are public-domain physics
- Original explanations

**Never:**
- Reproducing an NEC table, figure or section wording, including close paraphrase
- Printing a whole table. When a calculation needs table data, the question supplies only the one or two values it needs.

**Other rules:**
- Mentions of "NEC®" and "NFPA 70®" are nominative only.
- The copyright page states the book is not affiliated with or endorsed by NFPA, and that candidates must use their own NEC.
- A whole-book copyright scan runs before publishing (CodePass standard).
- Every item is original. Nothing is claimed as a "real exam question".

## 4. Verification model (the one-strike safeguard)

1. **Two manuscripts:**
   - `manuscript/` is the verification edition. Every NEC value and location claim carries a `[VERIFY: 2026 NEC <loc>]` tag.
   - `manuscript-publish/` is generated from it by `strip_verify.py` once every tag is cleared.
   - The publish build uses `MANUSCRIPT_DIR_OVERRIDE=manuscript-publish`.
2. **The tags feed `SME-PUNCHLIST.md`,** one row per claim, each with a Cleared Y/N and an evidence column.
3. **Clearing rows:**
   - The user logs in to NFPA's free read-only NFPA 70-2026 in the Playwright browser, and Claude checks each row there, reading screenshots if copying is blocked.
   - **Fallback:** the user checks rows personally, or buys the softbound 2026 NEC.
4. **Nothing publishes with an uncleared row.** Any value that can't be confirmed is rewritten or cut.
5. **Arithmetic:** every calculation answer is recomputed independently. Zero mismatches are allowed.
6. **Answer-key quality** is measured per file, and the numbers are reported before a task counts as done:
   - Each of A/B/C/D is keyed about 25% of the time, with no run longer than 2.
   - The keyed option is the longest in no more than 35% of items.
   - Formatting is symmetric across options.
   - The absolutes tell ("always"/"never" marking the right answer) is measured as a rate.
   - Ascending numeric ladders are locked from option permutation, per the PTCB lesson.
7. **US spelling,** checked by grepping the built PDF.
8. **Duplicates:** check for near-duplicate stems across the whole book. The School Bus book had about 66 reworded pairs.

## 5. Interior architecture (745 items = 685 MCQ + 60 flashcards)

| # | Chapter | MCQ |
|---|---|---|
| 00 | Front matter: how to use this book, study plans (6-week / 2-week / weekend) | — |
| 01 | Exam decoded: vendors by state, NEC edition by state, allowed references, 70% scoring, test-day strategy | — |
| 02 | **What moved in the 2026 NEC**: 2023 → 2026 change map (flagship) | 25 |
| 03 | **Navigating the NEC**: 9-chapter structure, index technique, tabbing within the rules. 40 `**Drill N.**` locate-it drills, not counted as MCQ | — |
| 04 | Definitions, theory, Ohm's law | 30 |
| 05 | Branch circuits and feeders | 50 |
| 06 | Conductors and overcurrent protection (ampacity, adjustment/correction) | 50 |
| R1 | Mixed review 1 | 25 |
| 07 | Wiring methods, raceways, boxes | 50 |
| 08 | Grounding and bonding | 50 |
| 09 | Services and separately derived systems | 30 |
| R2 | Mixed review 2 | 25 |
| 10 | Equipment and devices | 35 |
| 11 | Motors, transformers and control | 45 |
| 12 | Special occupancies and equipment (hazardous locations, pools, PV, EV) | 35 |
| R3 | Mixed review 3 | 25 |
| 13 | **Calculation workshop** (flagship): Article 120 dwelling loads, voltage drop, box fill, conduit fill, motor FLC/OCPD, adjustment and correction | 50 |
| 14 | Practice exam 1: 80 items at the outline weights, 70% pass line | 80 |
| 15 | Practice exam 2: 80 items | 80 |
| 16 | Flashcards | 60 cards |
| 99 | Back matter: formula card (physics only), original glossary, answer notes | — |

**MCQ total:** 25+30+50+50+25+50+50+30+25+35+45+35+25+50+80+80 = **685**.

- Every MCQ has four options and one keyed answer, with a rationale that cites the NEC location.
- The practice exams don't reuse stems from the chapters. Build tool: `build_exams.py`, which removes duplicates on stem plus options (the CWI Complete fix).
- An invented worksheet, the **"ElectricPass Practice Dwelling"**, runs through Chapter 13 and both practice exams. It has fixed square footage, appliances and service size, like the CodePass "Brackenfield Crossing".

## 6. Format, price, listing

- **Format:** 6×9 black-and-white, target 450–500pp. Mirrored margins of 0.875in inside and 0.625in outside (the 500+ page gutter lesson).
- **Price:** $39.99 paperback and $12.99 Kindle, with KDP Select and Expanded Distribution. At about 480pp the print cost is about $6.6, so royalty is about $17.3. Price follows the user's rule that flagship paperbacks stay near $40.
- **Title:** `Journeyman Electrician Exam Prep — 2026 NEC Edition`
- **Subtitle:** `685 Practice Questions, Load-Calculation Workshop & 2 Full Practice Exams`
- **No edition year** beyond "2026 NEC", which is the code edition and is accurate.
- The cover and listing claim only what's inside. Every count must match the built book. No pass guarantee, no "real exam questions".
- **Kindle:** upload the DOCX, not the EPUB. Run `/fix_docx_toc.py` first.
- **Description:** plain text, no `<angle-bracket>` notation.
- **AI questionnaire:** re-answer it fresh; don't keep KDP's prefill.

## 7. Build tooling

- Clone `CodePass-ICC/Book-01-Fire-Inspector-I/`: `generate_book.py` (with `MANUSCRIPT_DIR_OVERRIDE`), `strip_verify.py`, `kdp_style.css`, `compose_cover.py`. **Do not introduce `format_cover.py`.**
- Always rebuild the HTML together with the PDF. Using `--pdf` alone has rendered stale HTML before.
- Drafting follows the plan, with an independent review after each task.
- Every task ends at a **REVIEW STOP**. Claude never runs git commit/add and never uploads to KDP; the user does both.

## 8. Cover

- A text-free, brand-free stock photo from Pexels or Unsplash (panel, conduit runs or wiring work). Record the photo ID in `cover/front-art-SOURCE.txt`.
- Live text composited at 300 DPI through `compose_cover.py`.
- Spine text at least 0.375in from the trimmed top and bottom, measured in rendered pixels.
- Keep the back cover's barcode corner clear of text, and draw no white box.
- Build three cover directions and compare them side by side at thumbnail size (the ASVAB lesson). Render them and look; geometry checks alone aren't enough.

## 9. Series roadmap

1. **Book 1:** National, 2026 NEC (this spec)
2. **Book 2:** Texas edition from the same manuscript. It follows PSI's two-part structure (56 scored NEC + 24 scored calculation items, 70% each) and Texas's reference rules. Build it only after Book 1 shows sales data.
3. **Book 3:** 5×8 pocket reference, "2026 NEC Changes & Formulas", about 150pp. This is the colleague's best-earning format, which we don't have yet.
4. **Later:** a Master Electrician edition, plus Colorado and ICC G17 editions.

## 10. Risks and mitigations

| Risk | Mitigation |
|---|---|
| 2026 NEC values are wrong (account risk) | Every claim is tagged, the punch list is gated, NFPA is checked row by row, and unconfirmable items are cut |
| NFPA's free viewer resists automation | Read screenshots; fallback is the user checking rows or buying the softbound NEC |
| Some states are still on the 2020/2023 NEC | A per-state edition table in Chapter 1; no nationwide claim |
| Competitors update to 2026 quickly | Ship fast. The change map and a 685-question bank are hard for 200-page books to match |
| Copyright claim from NFPA | Locations and single values only, no tables or code text, disclaimer, pre-publish scan |
| AI-content scrutiny on upload | Answer the AI questionnaire accurately and ship original, reviewed content |

## 11. Gate 0 (before Task 1 drafting)

1. Confirm in NFPA 70-2026 that load calculations are Article 120, and record the section map.
2. Confirm the 2 VA/ft² dwelling lighting value.
3. Confirm the Chapter 9 tables and Table 310.16 / 310.15 numbering for 2026.
4. Re-read PSI Texas bulletin 1682 and Colorado bulletin 3399 for outline changes.
5. The user confirms the pen name (`Dane Ostrander`) and the series brand (`ElectricPass`).
