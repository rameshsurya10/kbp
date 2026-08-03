# PressurePass Book 2 — API 570 Piping Inspector Exam Prep

**Date:** 2026-07-15
**Series:** PressurePass — API fixed-equipment inspector exam-prep line, Book 2 of 3.
Series roadmap: Book 1 = API 510 (Pressure Vessels, PUBLISH-READY/cleared) → **Book 2 = API 570 (Piping, this doc)** → Book 3 = API 653 (Aboveground Storage Tanks). Optional later expansion (NOT in scope): API 571 standalone, API 574/580/RBI.
**Pen name:** Cole Brandt (same as WeldPass + Book 1 — deliberate: heavy CWI ↔ API 510 ↔ API 570 audience overlap enables cross-sell in every direction).
**Status:** Design approved 2026-07-15. Grounded in the **official, currently-live API 570 Body of Knowledge (February / June / October 2026 cycle, "Replaces 2025")** and the **API 570 2026 Publications Effectivity Sheet**, both fetched from api.org 2026-07-15. Next step: implementation plan (writing-plans skill).

This design is the **API 570 transplant of the proven Book 1 (API 510) model.** Everything not called out as an API-570 difference is inherited verbatim from `2026-07-06-pressurepass-book1-api510-design.md`. Read this doc alongside that one.

---

## 1. Decision record — why API 570, why now

API 570 is Book 2 of the API inspection-cert series selected by the 2026-07-06 deep-research run (104 agents, adversarially verified). It inherits Book 1's verified niche thesis:

- **Demand:** ~17,900 active API 570 certs (the #2 API fixed-equipment cert after 510's ~21.6k), three exam windows/yr (Feb/Jun/Oct), retake-driven repeat-purchase behavior. US-heavy holder base like 510.
- **Price ceiling:** same incumbent — ASME's Clifford Matthews 815-pp handbook at **$179 list** covers all three certs in one volume. The focused single-cert lane stays open at $37.99–41.99.
- **Amazon competition:** the API-inspection shelf is effectively empty of a living dedicated 570 KDP bestseller (same shelf Book 1 targets; confirm current state at listing time — `[VERIFY market]`).
- **Model fit:** identical to 510 — a 7.5-hour code-navigation exam (110 closed-book + 60 open-book of 170 Qs, 140 scored) where reference PDFs are supplied on-screen at Prometric and cannot be brought as tabbed hard copies. Prep = document-structure mastery + original questions + calculation fluency. Exactly the copyright-safe model.
- **Cross-sell:** shared audience with WeldPass CWI and PressurePass Book 1; Book 2 forward-sells Book 3 (API 653) and back-sells Book 1.

**Advantage over Book 1:** API 570's 2026 BOK is **already published and effective** (Feb/Jun/Oct 2026, "Replaces 2025"). Book 1 launched into an announced-but-unpublished Sept-2026 BOK and carried a heavy Gate-0 reconciliation. Book 2 is grounded on the live, current published documents — Gate 0 shrinks to a light "has a newer effectivity sheet superseded this?" check before publish.

## 2. HARD RULE — copyright (account is one strike from termination)

Reproduce **NO** copyrighted standard text or tables: API 570, API RP 571/574/576/577/578, ASME BPVC Sections V / IX, ASME B16.5, ASME B31.3, ASME PCC-2 — not a sentence, not a close paraphrase, not a reproduced table (not even a single row of a flange-rating, allowable-stress, or quality-factor table). Same discipline that passed clean on WeldPass Books 1–3 and PressurePass Book 1.

**Copyright-safe apparatus — four inherited instruments + one new (fifth) for piping:**

1. **Locations-and-concepts only.** Drills reference paragraph/table/article *numbers* and *topics* ("Which B31.3 paragraph gives the pressure-design thickness of straight pipe, and what two inputs select the stress value?") — never quoted or closely-paraphrased code sentences. Locations are functional facts, not protected expression.
2. **All numeric inputs are given in the problem stem.** Allowable stress S, pipe OD/wall, pressures, thickness readings, flange class/temperature are supplied per-problem — exactly how the real exam presents them. We NEVER reproduce real B31.3 Appendix A allowable-stress values, real B16.5 rating-table values, or any real code table.
3. **Original "PressurePass Practice Piping Circuit File"** — an invented plant's set of 6–8 piping-circuit data sheets (line list, TML/CML grids, injection points, deadlegs, soil-to-air interfaces, invented material/stress practice values, clearly labeled PressurePass-original) so every calculation and record-review drill is computable without owning any code. Piping-side analog of Book 1's Practice Vessel File. Carries an end-of-file `VALUES-INDEX` HTML comment as single source of truth.
4. **Formulas as facts.** The engineering formulas (Barlow `t = PD/2(SE+PY)` / B31.3 pressure-design thickness, corrosion rate `= Δt/Δtime`, remaining life `= (t_actual − t_min)/CR`, thermal-expansion `= L·α·ΔT`, `0.7` fillet throat↔leg factor) are facts/ideas, not expression — teach them in original words with original derivation-lite explanations. Never reproduce the code's surrounding text, conditions, notes, or figures.
5. **🆕 Original "PressurePass Practice Flange Table."** The API 570 exam requires flange working-pressure and hydrotest-pressure lookups from ASME B16.5 rating tables (material group + class + temperature). To teach the *method* without reproducing any real B16.5 value, the book supplies a **wholly-invented, clearly-labeled flange pressure-temperature rating dataset** (fictional material-group letters, invented psi values on a realistic-but-original grid). Every flange-rating drill runs on this table and is tagged **"(Practice Flange Table)."** Its values live in the Practice Piping Circuit File appendix's `VALUES-INDEX`. This is the single largest new copyright-risk surface in Book 2 and the reason the flange station is dataset-backed, not location-only.

**Disclaimers (front matter, REQUIRED):** not affiliated with, authorized by, endorsed by, or sponsored by the American Petroleum Institute (API), ASME, or ASM International; API 570®-adjacent marks used nominatively to identify the exam only; book contains no text from any API/ASME publication; readers must use the current official editions per the API effectivity sheet for exam prep.

## 3. Exam facts the book is built around (all [VERIFY] until SME-cleared)

From the official BOK (Feb/Jun/Oct 2026 cycle) + the 2026 Publications Effectivity Sheet, fetched 2026-07-15:

- 170 questions, 140 scored; **110 closed-book (2.75 h) + 45-min lunch + 60 open-book (3.75 h)**; 7.5-h exam day; CBT at Prometric; reference PDFs on-screen for the open-book half. `[VERIFY]`
- **Three windows/yr: February / June / October** (note: different from API 510's Jan/May/Sep). Eligibility by education+experience ladder. `[VERIFY]`
- Candidates must handle **both US customary and SI units**. `[VERIFY]`
- **Reference publications with exact effective editions (the "effectivity stack"):** `[VERIFY against the current effectivity sheet before publish — Gate 0]`
  - API 570, 5th Ed, Feb 2024 — **entire document** subject to testing.
  - API RP 571, 3rd Ed, Mar 2020 — **15 listed damage mechanisms only** (see §5) + Section 2 Definitions.
  - API RP 574, 5th Ed, Feb 2024 (Addendum 1, Mar 2025) — **entire document** (piping-component inspection practices; the piping analog to 510's RP 572).
  - API RP 576, 5th Ed, Sep 2024 — Sections **5, 6.1–6.5, 7** only.
  - API RP 577, 3rd Ed, Oct 2020 — **entire document**.
  - API RP 578, 4th Ed, Feb 2023 — **entire document**.
  - ASME BPVC **2023 Edition**: Section V (NDE) — Articles **1, 2, 6, 7, 9, 10, and 23 (SE-797 only)**; Section IX (welding only, no brazing).
  - ASME **B16.5, 2020 Edition** (issued Jan 2021) — Pipe Flanges: scope, pressure-temperature ratings, markings, materials, dimensions, test, gasket limiting dimensions, rating-establishment methods.
  - ASME **B31.3, 2024 Edition** (issued Dec 2024) — Process Piping (the in-scope design code).
  - ASME **PCC-2, 2022** — 12 piping-relevant articles (see §4, Part 2 repair chapter).
- **B31.3 excluded-topics list (30 items)** — the BOK explicitly excludes external-pressure straight pipe (304.1.3), curved/mitered segments (304.2), branch connections (304.3), closures (304.4), flange/blank pressure design except blanks 304.5.3, reducers (304.6), flexibility analysis (319.4–.7), nonmetallic piping (Chap VII), Category M (Chap VIII), high-pressure piping (Chap IX), and named appendices (B, D, E, G, H, J, K, R, X, Z). **The book teaches this exclusion list as a study-scope weapon** (what NOT to study) — a differentiator no competitor leads with, same as Book 1.

## 4. Architecture — same 5-part structure as Book 1, piping content

- **Part 1 — The exam, decoded (shared method):** how the 7.5-h day runs; closed vs open book psychology; the effectivity-sheet system (which editions apply); eligibility ladder; scoring and the pass-rate reality; the 30-item B31.3 exclusion list as a scope weapon; how on-screen PDF navigation differs from paper (search, bookmarks, no tabs).
- **Part 2 — Closed-book core (~7 chapters):**
  - API 570 code knowledge (scope, definitions, owner/user & inspector roles, inspection types & intervals, data evaluation, repairs/alterations/rerating authority chain).
  - **Piping damage mechanisms** — the 15 tested API 571 mechanisms (fixed template: what it is / where it lives / what it looks like / critical factors / on the test / memory hook). Piping set — see §5.
  - **API 574 piping-component inspection practices** — injection points, deadlegs, CUI, soil-to-air interfaces, small-bore/threaded connections, CML placement, thickness-measurement practice. (Replaces Book 1's API 572 vessel chapter.)
  - Pressure-relieving devices (RP 576 §5/6.1–6.5/7): device types, inspection, common deficiencies.
  - Welding for inspectors (RP 577 + API 570/B31.3 Chapter V welding rules, PWHT concepts).
  - **WPS/PQR/WPQ review workshop** (Section IX essential-variables method under the BOK's single-process / P-No. 1-3-4-5-8 / SMAW-GTAW-GMAW-SAW limits; API 570 welding rules take precedence over B31.3 where they overlap).
  - **NDE methods (ASME V)** — Articles 1, 2, 6, 7, **9 (Visual), 10 (Leak Testing, incl. Mandatory App I bubble/direct-pressure), 23 (SE-797)** + B31.3 Chapter VI and API 570 general NDE rules. **Articles 9 and 10 are new vs Book 1** and get their own teaching beats + drills.
  - Material verification (API 578 PMI programs).
  - **Repairs/alterations/rerating** — API 570 authority chain + PCC-2's 12 tested articles as a repair-method decision map: 101 (Introduction), 201 (butt-welded insert plates), 206 (full-encirclement sleeves for piping), 209 (alternatives to PWHT), 210 (in-service welding on carbon steel), 211 (weld buildup/overlay/clad restoration), 212 (fillet-welded patches), 304 (flaw excavation & weld repair), 305 (flange repair & conversion), 306 (mechanical clamp repair), 501 (pressure/tightness testing), 502 (NDE in lieu of pressure testing).
- **Part 3 — The calculation bench (flagship differentiator) — 9 stations tracking the BOK's 9 calculation categories exactly:**
  1. **Corrosion rates, remaining life, inspection intervals** (API 570 7.1.2, 7.2, 6.3.3 & Table 1) — short-term/long-term CR, remaining-life, interval-setting logic (half-life rule).
  2. **Weld-joint quality factor Ej + casting quality factor Ec** (B31.3 302.3.3(b) & Table A-1A; 302.3.4 & Table A-1B; increased Ej via supplemental NDE, Table 302.3.4) — feeds into internal-pressure problems.
  3. **Internal pressure / minimum thickness of pipe** — pressure-design thickness of straight pipe (B31.3 304.1.1 & 304.1.2, Barlow-family); MAWP of corroded pipe compensating for expected future corrosion loss (API 570 7.5); add/subtract corrosion allowance per problem.
  4. **Pressure testing** — hydrostatic (B31.3 345.4) and pneumatic (345.5) leak-test pressure, with temperature/stress-ratio correction.
  5. **Impact testing** — minimum metal temperature exempt from impact testing (B31.3 323.2.2 + Fig 323.2.2A concept flow); minimum required CVN values (323.3).
  6. **Preheating & heat treatment** — which weld sizes require preheat/PWHT and the required/recommended preheat temperature (B31.3 330 & Table 330.1.1).
  7. **🆕 Thermal expansion** — total thermal expansion of a material between two temperatures (B31.3 Appendix C, Table C-1); `ΔL = L·α·ΔT` taught on invented α values in the stem. New calc unique to piping.
  8. **🆕 Flange minimum wall & working/test pressures (B16.5)** — determine flange working pressure and system hydrotest pressure from material group + class + temperature; determine max working pressure / max temperature / most cost-effective flange. **Runs entirely on the invented Practice Flange Table** — never a real B16.5 value.
  9. **Permanent blank thickness** (B31.3 304.5.3) — minimum required thickness of a permanent blank for a given design pressure.
  - Every station: taught method → 2–3 fully worked dual-unit examples on Practice Piping Circuit File / Practice Flange Table data → drill set. All inputs invented and stated per-problem.
- **Part 4 — Open-book navigation training:** structure maps ("what lives where") for **11 documents** — API 570, 571, 574, 576, 577, 578, ASME V, ASME IX, **B16.5**, **B31.3**, PCC-2 — locations only, every location claim `[VERIFY]`-tagged; find-the-paragraph timed drills; the 60-question open-book pacing method (3.75 min/Q). Adds B16.5, B31.3, and API 574 maps vs Book 1.
- **Part 5 — Simulation:** full closed-book sim exam (110 Qs, timed 2.75 h) + full open-book sim exam (60 Qs, timed 3.75 h) — mirroring the real 170-Q day; rapid-fire last-night drill.
- **Back matter:** formula card (original layout — Barlow, corrosion/remaining-life, thermal expansion, test-pressure), units/conversion sheet, glossary, exam-day checklist, cross-sell to WeldPass CWI + PressurePass Book 1 (back-sell) and Book 3 (forward-sell, no dates).

## 5. Scope & content targets (exact parity with Book 1)

- **745 practice items**, marketed as **"685 Practice Questions + 60 Rapid-Fire Flashcards"** (same honest framing adopted for Book 1 on 2026-07-13; "700+" retired as a content-mill tell). Indicative split mirrors Book 1; exact per-file budget finalized in the implementation plan.
- **~340–500 pp** PDF, 6×9 in, Grade 8–10 technical reading level (dual-unit calc bench + Practice files push page count up as in Book 1). Well under the 828-pp 6×9 KDP limit.
- **Item format (series-locked):** teaching beats *what it is / why it matters / on the test / memory hook*; MCQ blocks (4 options A–D, no all/none-of-above); `**Q1.**` stems / `**Q1: B**` keys / `A.`–`D.` force-broken by build regex; answer-key letter balance ~25% each (run rebalance script); calculation drills show full worked step-by-step solutions in both unit systems where dual-unit. Every keyed numeric answer recomputed before a chapter is marked done — a wrong worked answer is a book-killer in this niche.
- **The 15 tested API 571 piping damage mechanisms (from the official BOK, RP 571 3rd Ed paragraph numbers):** Amine SCC (3.3), Atmospheric Corrosion (3.8), Boiler Water/Steam Condensate Corrosion (3.9), Caustic Corrosion (3.14), Caustic SCC (3.15), Chloride SCC (3.17), Corrosion Under Insulation (3.22), Erosion/Erosion-Corrosion (3.27), **Galvanic Corrosion (3.31)**, Hydrochloric Acid Corrosion (3.37), **Mechanical Fatigue incl. vibration-induced (3.43)**, **Microbiologically Influenced Corrosion (3.45)**, **Soil Corrosion (3.57)**, **Sour Water Corrosion / acidic (3.58)**, Sulfidation (3.61) + Section 2 terms. Chapter covers exactly these — no more (scope discipline is a selling point). **Bolded five are piping-specific and NOT in Book 1's vessel set** (which instead had brittle fracture, HTHA, naphthenic acid, high-temp H2/H2S, wet H2S).

## 6. Build & tooling (clone from Book 1 — `Book-01-Vessels/`)

- **Folder:** `PressurePass-API/Book-02-Piping/`. **SLUG:** `API570-Inspector`. **AUTHOR:** Cole Brandt.
- Copy `generate_book.py`, `compose_cover.py`, `compose_paperback.py`, `strip_verify.py`, `kdp_style.css` from `PressurePass-API/Book-01-Vessels/`; edit constants only (SLUG, AUTHOR, PAGE_COUNT, cover strings, CHAPTER_ORDER). Do NOT introduce `format_cover.py`.
- Build: `python3 generate_book.py` → KDP PDF + EPUB + DOCX; EPUB cover renamed to SLUG before EPUB build; 0-blank-page and force-break QA identical to Book 1.
- **Cover:** live-text-on-text-free-photo pattern (never AI-baked lettering). **Same PressurePass series identity** — safety-orange + charcoal/steel palette — but a **piping/refinery pipe-rack photo** (distinct from Book 1's pressure-vessel image, so the two are visibly a set yet not confusable on the shelf). Hi-res text-free source (Pexels/Unsplash, license recorded in `cover/front-art-SOURCE.txt`). Front: PRESSUREPASS eyebrow · "API 570 EXAM STUDY GUIDE 2026-2027" · "Piping Inspector Certification" · "685 practice questions · full calculation workshop · closed-book + open-book sim exams" · Cole Brandt. Spine: "API 570 PIPING INSPECTOR". Back: WHAT'S INSIDE + API/ASME non-affiliation disclaimer; barcode corner clear (KDP overlays its own).

## 7. Pricing & listing (parity)

- **Paperback $41.99 / Kindle $9.99 + KDP Select.** Anchors: ASME incumbent $179; WeldPass Book 3 + PressurePass Book 1 $41.99. Premium-flagship posture.
- **KDP-LISTING.md:** title "API 570 Exam Study Guide 2026-2027" + subtitle rich in long-tail ("Piping Inspector Certification Prep — 685 Practice Questions, Calculation Workshop, Closed-Book & Open-Book Exams"); seed 7 keywords (`api 570 study guide`, `api 570 practice questions`, `piping inspector certification`, `api 570 exam prep`, `piping inspection code`, `api inspector certification`, `api 510` for series-adjacency capture) — all `[VERIFY market]`; categories: Technology & Engineering › Industrial Technology + Study Aids › Professional & Career Exams `[VERIFY]`; description leads with the "navigate, calculate, pass" hook. Nominative use of "API 570" (exam identification); disclaimer carries the trademark statement.

## 8. Gates before publish (WeldPass/Book-1 discipline; lighter Gate 0)

0. **Effectivity-cycle gate (light):** Book 2 is grounded on the **live, published Feb/Jun/Oct 2026 BOK + 2026 effectivity sheet**. Before the SME pass, re-check api.org that no newer effectivity sheet has superseded it and re-date the book if so. (Much lighter than Book 1's Gate 0, which reconciled against an unpublished future BOK.)
1. **SME GATE** — `SME-PUNCHLIST.md`: every real paragraph/table/article location, every exam-logistics number (170/140/110/60, hours, Feb/Jun/Oct windows), every eligibility claim, all 15 damage-mechanism scope claims, all B31.3/B16.5 calc-location claims → `[VERIFY]` rows; cleared only by an API-570-certified inspector or against current official documents. Highest-risk categories: Part 4 navigation-map location claims + the B31.3/B16.5 calculation-location citations.
2. **Copyright scan** — whole-book, zero API/ASME text or close paraphrase; Practice Piping Circuit File **and** Practice Flange Table values internally consistent with their `VALUES-INDEX`; confirm no real B16.5 rating value or B31.3 stress value appears anywhere.
3. **Answer-key balance + build-clean** (0 blank pages, force-broken rendering, worked-solution formatting; every numeric key recomputed).
4. **KDP-LISTING.md finalized** (keywords/categories confirmed, pricing locked).
5. **Cover** wrap + eBook at final page count (re-run compose_cover.py if PAGE_COUNT changes).
6. **User commits git manually** (never auto-commit kbp/ books). No publish/upload actions by agents. Conservative KDP posture throughout.

## 9. Out of scope (YAGNI)

- API 653 content (Book 3 — same skeleton, different BOK; do not pre-build).
- API 571 standalone, 580/RBI, source-inspector certs.
- The math behind the 30 excluded B31.3 topics (external-pressure pipe, branch reinforcement, flexibility/stress analysis, mitered bends, reducers, etc.). Teaching the *existence and use* of the exclusion list is in scope; teaching the excluded calculations is not.
- Reproducing any real B16.5 flange rating, B31.3 allowable stress, or code table — even "just one row/one cell".
- A combo 510+570+653 mega-volume (the incumbent's lane; our edge is the focused per-cert flagship).
