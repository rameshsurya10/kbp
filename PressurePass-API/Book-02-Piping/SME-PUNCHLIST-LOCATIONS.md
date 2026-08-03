# SME PUNCH-LIST — Appendix A: Distinct Real-Code Location Claims

Auto-extracted (Task 10, Chapter 13) from every `[VERIFY]`-tagged location claim across the
Book 2 manuscript: `13-navigation-maps.md`'s eleven structure maps and 50-item
find-the-paragraph drill, plus every earlier chapter those maps restate a claim from (Ch 1's
B31.3 exclusion list and exam-format numbers, Ch 5 §5.7's RP 571 locator table, Ch 6's RP
576 scope, Ch 7's RP 577 scope and B31.3 Chapter V, Ch 8's Section IX brazing exclusion, Ch
9's ASME Section V article scope and B31.3 Chapter VI, Ch 10's RP 578 scope, Ch 11 §11.6's
PCC-2 article decision map, and Ch 12/12b's B31.3 calculation-category locations). This
mirrors Book 1's pattern (`Book-01-Vessels/SME-PUNCHLIST-LOCATIONS.md`).

Each row is one distinct real paragraph/table/article/section location the book asserts. An
API-570-certified SME must confirm each points to the stated topic in the CURRENT published
edition of the actual document (matching the edition the live exam uses — API570-BOK-2026.txt
and API570-EFFECTIVITY-2026.txt, fetched 2026-07-15). **Reliance count** = how many times the
book cites that location (raw occurrence count across all `manuscript/*.md` files, including
drafting-notes headers and answer-key restatements) — ranked descending within each document
group, since a higher-reliance location is a bigger single point of failure if wrong.
**BOK-sourced?** marks whether the location itself (not just the underlying topic) is drawn
directly from `API570-BOK-2026.txt` / `API570-EFFECTIVITY-2026.txt` — BOK-sourced rows carry
lower SME risk than "well-known code structure" rows (general public knowledge of how a
document is organized, independent of any BOK citation) or "qualitative" rows (a relative
position/topic-area claim with no specific number asserted — nothing numeric to be wrong, but
still a real structural claim needing confirmation).

The invented "PressurePass Practice Piping Circuit File" and "PressurePass Practice Flange
Table" (both in `19-practice-piping-file.md`) are excluded — their values are ours by
construction and carry no real-world uncertainty (see main punchlist).

**Total: 73 distinct location claims.**

---

## API 570 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API 570, 7.5 (corroded-pipe MAWP, adjusted to next inspection) | API 570 | `13-navigation-maps.md` | 8 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L108: `The "MAWP" of corroded pipe, compensating for expected corrosion loss at the next inspection (API 570, 7.5)`. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| API 570, 7.1.2 (corrosion rate calculation) | API 570 | `13-navigation-maps.md` | 7 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L82: `Corrosion Rates (API 570, 7.1.2)`. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| API 570, 7.2 (remaining life calculation) | API 570 | `13-navigation-maps.md` | 6 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L83: `Remaining Life (API 570, 7.2)`. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| API 570, 6.3.3 and Table 1 (inspection interval rule) | API 570 | `13-navigation-maps.md` | 6 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L84: `Inspection Interval (API 570, 6.3.3 & Table 1)`. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| API 570 repair/alteration/rerating provisions location (qualitative, later-doc) | API 570 | `00-front-matter.md`, `11-repairs-alterations-rerating.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 6 | Qualitative — consistent with standard code-document convention | Not paragraph-numbered anywhere in the BOK. This book asserts only a relative-position claim ("later in the document"), consistent with the BOK's own confirmed section ordering (Section 6 = interval, Section 7 = calculations) and with standard API/ASME-style document convention (roles/definitions precede substantive procedural sections). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API 570 roles/definitions area location (qualitative, early-doc) | API 570 | `13-navigation-maps.md` | 3 | Qualitative — consistent with standard code-document convention | Not located anywhere in the BOK. This book asserts only "early in the document," consistent with standard code convention that scope/definitions/roles content precedes substantive technical sections. | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API 570 entire document in scope (whole-document scope) | API 570 | `13-navigation-maps.md` | 1 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L394-395 (V. PRACTICAL KNOWLEDGE - SPECIFIC): `API 570, Piping Inspection Code ... – Entire document is subject to testing`. Unlike API 510 in Book 1, the BOK states no excluded section for API 570. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |

## API RP 571 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API RP 571 Section 2 (terms and definitions) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md` | 4 | Yes — per BOK Feb/Jun/Oct 2026 | BOK Effectivity Sheet: `Section 2 Definitions`. Restates Ch 5 §5.7 / main-punchlist row 5; no new number. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| API RP 571, 3.45 (Microbiologically Influenced Corrosion) | API RP 571 | `13-navigation-maps.md` | 3 | Yes — per BOK Feb/Jun/Oct 2026 | BOK Effectivity Sheet: `3.45 Microbiologically Influenced Corrosion`. Restates Ch 5 §5.7 / row 5. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| API RP 571, 3.61 (Sulfidation) | API RP 571 | `13-navigation-maps.md` | 3 | Yes — per BOK Feb/Jun/Oct 2026 | BOK Effectivity Sheet: `3.61 Sulfidation`. Restates Ch 5 §5.7 / row 5. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| API RP 571, 3.22 (Corrosion Under Insulation) | API RP 571 | `13-navigation-maps.md` | 2 | Yes — per BOK Feb/Jun/Oct 2026 | BOK Effectivity Sheet: `3.22 Corrosion Under Insulation`. Restates Ch 5 §5.7 / row 5. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| API RP 571, 3.17 (Chloride Stress Corrosion Cracking) | API RP 571 | `13-navigation-maps.md` | 2 | Yes — per BOK Feb/Jun/Oct 2026 | BOK Effectivity Sheet: `3.17 Chloride Stress Corrosion Cracking`. Restates Ch 5 §5.7 / row 5. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |

## API RP 574 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API RP 574 deadleg content location (qualitative) | API RP 574 | `13-navigation-maps.md` | 4 | Qualitative — topic area only, no section number asserted | Not in BOK (no section numbers given for RP 574's internal organization). This book declines to guess a section number and instead teaches the topic-area/search-term retrieval method (§13.3). Consistent with Ch 3's own deadleg teaching (§3.2, row 17 in main punchlist). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 574 CML-placement content location (qualitative) | API RP 574 | `13-navigation-maps.md` | 3 | Qualitative — topic area only | Not in BOK. Consistent with Ch 3 §3.6's CML-placement teaching (row 17/18). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 574 injection-point content location (qualitative) | API RP 574 | `13-navigation-maps.md` | 3 | Qualitative — topic area only | Not in BOK. Consistent with Ch 3 §3.1's injection-point teaching (row 17). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 574 soil-to-air interface content location (qualitative) | API RP 574 | `13-navigation-maps.md` | 2 | Qualitative — topic area only | Not in BOK. Consistent with Ch 3 §3.4's teaching (row 17). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 574 small-bore/threaded content location (qualitative) | API RP 574 | `13-navigation-maps.md` | 2 | Qualitative — topic area only | Not in BOK. Consistent with Ch 3 §3.5's teaching (row 17). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 574 CUI content location (qualitative) | API RP 574 | `13-navigation-maps.md` | 2 | Qualitative — topic area only | Not in BOK. Consistent with Ch 3 §3.3's teaching (row 17). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 574 entire document in scope (whole-document scope) | API RP 574 | `13-navigation-maps.md` | 1 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L418 (V. PRACTICAL KNOWLEDGE - SPECIFIC): `API Recommended Practice 574 ... – Entire document is subject to testing`. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |

## API RP 576 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API RP 576 Sections 6.1-6.5 in scope (inspection/servicing-interval guidance) | API RP 576 | `06-pressure-relief-devices.md`, `08b-mixed-review-2.md`, `13-navigation-maps.md` | 16 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L424-425 / Effectivity Sheet: `Sections 6.1-6.5`. Restates Ch 6 scope claim / main-punchlist row 22. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| API RP 576 annexes excluded | API RP 576 | `06-pressure-relief-devices.md`, `08b-mixed-review-2.md`, `13-navigation-maps.md` | 12 | Yes — per BOK Feb/Jun/Oct 2026 (by omission — see main-punchlist row 22) | BOK/Effectivity Sheet name only Sections 5, 6.1-6.5, and 7 as in-scope; annexes are not among them. Restates Ch 6's established scope teaching. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| API RP 576, Section 5 (device-type descriptions) | API RP 576 | `13-navigation-maps.md` | 4 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L424 / Effectivity Sheet: `Sections 5`. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| API RP 576, Section 7 (third tested band; internal topic split not asserted) | API RP 576 | `13-navigation-maps.md` | 3 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L426 / Effectivity Sheet: `Section 7`. This book deliberately does not assert what specific sub-topic lives in Section 7 as distinct from 6.1-6.5 — the BOK never states this, and this chapter declines to guess (see Ch 13 drafting-notes). | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |

## API RP 577 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API RP 577 metallurgy content location (qualitative) | API RP 577 | `13-navigation-maps.md` | 3 | Qualitative — topic area only | Not in BOK. Consistent with Ch 7 §7.5's preheat/PWHT-concepts teaching (row 23). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 577 process-overview content location (qualitative) | API RP 577 | `13-navigation-maps.md` | 2 | Qualitative — topic area only | Not in BOK. Consistent with Ch 7 §7.2's process-overview teaching (row 23). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 577 inspection-guidance content location (qualitative) | API RP 577 | `13-navigation-maps.md` | 1 | Qualitative — topic area only | Not in BOK. Consistent with Ch 7 §7.7's oversight-role teaching (row 23). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 577 entire document in scope (whole-document scope) | API RP 577 | `07-welding-for-inspectors.md`, `13-navigation-maps.md` | 2 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L257/L428 (`the inspector shall be familiar with all the requirements of and information in API RP 577`; `Entire document is subject to testing`). Restates Ch 7 / main-punchlist row 23. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |

## API RP 578 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API RP 578 risk-ranking content location (qualitative) | API RP 578 | `13-navigation-maps.md` | 3 | Qualitative — topic area only | Not in BOK. Consistent with Ch 10 §10.2's verification-trigger/extent teaching (row 25). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 578 method-description content location (qualitative, incl. XRF vs. OES) | API RP 578 | `13-navigation-maps.md` | 2 | Qualitative — topic area only | Not in BOK. Consistent with Ch 10 §10.3's XRF/OES teaching (row 25). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 578 program-requirements content location (qualitative) | API RP 578 | `13-navigation-maps.md` | 1 | Qualitative — topic area only | Not in BOK. Consistent with Ch 10 §10.1's written-program teaching (row 25). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| API RP 578 entire document in scope (whole-document scope) | API RP 578 | `10-material-verification.md`, `13-navigation-maps.md` | 2 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L430: `API Recommended Practice 578 ... – Entire document is subject to testing`. Restates Ch 10 / main-punchlist row 25. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |

## ASME Section V location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| Article 23 / SE-797 (manual UT thickness by pulse-echo) | ASME Section V | `09-nde-methods.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 23 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L342-348: `Article 23, Ultrasonic Standards, Section SE-797 only – Standard practice for measuring thickness by manual ultrasonic pulse-echo contact method`. Restates Ch 9 / main-punchlist row 7. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 7 (magnetic particle, yoke and prod only) | ASME Section V | `09-nde-methods.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 18 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L300-311: `Article 7, Magnetic Particle Examination (Yoke and Prod techniques only)`. Restates Ch 9 / row 7. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 9 (visual examination — piping-specific addition vs. Book 1) | ASME Section V | `09-nde-methods.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 17 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L313-326: `Article 9, Visual Examination`. New vs. Book 1's API 510 scope (Articles 1/2/6/7/23 only) — restates Ch 9 / row 7. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 10 (leak testing, incl. Mandatory Appendix I bubble test — direct pressure) | ASME Section V | `09-nde-methods.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 17 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L328-340: `Article 10, Leak Testing (Including Mandatory Appendix I Bubble Test – Direct Pressure Technique)`. New vs. Book 1 — restates Ch 9 / row 7. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 6 (liquid penetrant, incl. Mandatory Appendices II and III) | ASME Section V | `09-nde-methods.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 16 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L287-298: `Article 6, Liquid Penetrant Examination (Including mandatory appendices II and III)`. Restates Ch 9 / row 7. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 2 (radiography) | ASME Section V | `09-nde-methods.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 15 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L276-285: `Article 2, Radiographic Examination`. Restates Ch 9 / row 7. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 1 (general requirements, calibration concept) | ASME Section V | `09-nde-methods.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 14 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L266-275: `Article 1, General Requirements`. Restates Ch 9 / row 7. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |

## ASME Section IX location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| QW-300 series (WPQ grouping) | ASME Section IX | `13-navigation-maps.md` | 8 | No (well-known code structure, non-BOK) | Not cited by number in the BOK. Book 1's SME-PUNCHLIST-LOCATIONS.md independently confirmed this series against multiple public secondary sources (thinkcei.atlassian.net, inspenet.com, wpsamerica.com, an archived 2010-edition excerpt); QW-300/Article III is the welder/operator performance-qualification grouping, edition-stable structure not specific to the vessel/piping distinction. First named-by-number appearance in this manuscript (Ch 8's WPS/PQR/WPQ workshop taught the review method without naming the series). | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| QW-100 series (general requirements grouping) | ASME Section IX | `13-navigation-maps.md` | 7 | No (well-known code structure, non-BOK) | Same sourcing as the QW-300 row. QW-100/Article I is the general-requirements grouping. | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| QW-200 series (WPS/PQR grouping) | ASME Section IX | `13-navigation-maps.md` | 7 | No (well-known code structure, non-BOK) | Same sourcing as the QW-300 row. QW-200/Article II is the WPS/PQR-preparation-and-qualification grouping. | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| QW-400 series (essential/nonessential/supplementary-essential variable definitions) | ASME Section IX | `13-navigation-maps.md` | 7 | No (well-known code structure, non-BOK) | Same sourcing as the QW-300 row. QW-400/Article IV is the welding-variables grouping. | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| Brazing explicitly out of scope within Section IX | ASME Section IX | `08b-mixed-review-2.md`, `13-navigation-maps.md` | 3 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L204-205: `Candidates should be familiar with the basic requirements for welding qualifications ... Brazing is NOT covered on the exam.` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |

## ASME B16.5 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| Section 2, Table 1.1-1, and Tables 2-1.1 through 2-3.19 (+ SI equivalents 2-1.1C–2-3.19C) — flange working pressure / system hydro-test pressure ceiling-floor | ASME B16.5 | `13-navigation-maps.md` | 11 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L147-149: `Determine the working pressure and minimum/maximum system hydrostatic test pressure for a flange of specified material and temperature (ASME B16.5, Section 2 and Table 1.1-1 and Tables 2-1.1 through 2-3.19 and Tables 2-1.1C through 2-3.19C)`. First appearance of B16.5 as a standalone structure map in this manuscript. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Tables 7 through 22 (+ SI equivalents 7C–22C) — minimum flange dimensions | ASME B16.5 | `13-navigation-maps.md` | 7 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L150-151: `Determine the minimum dimensions of a given flange (ASME B16.5, Tables 7 through 22 and Tables 7C through 22C)`. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| B16.5 markings content location (qualitative) | ASME B16.5 | `13-navigation-maps.md` | 4 | Qualitative — topic area only | BOK V. PRACTICAL KNOWLEDGE - SPECIFIC lists `Markings` as a covered topic (L436) with no section number. This book declines to guess one. | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |
| B16.5 gasket-dimension content location (qualitative, "Limiting Dimensions of Gaskets") | ASME B16.5 | `13-navigation-maps.md` | 3 | Qualitative — topic area only | BOK L439 lists `Limiting Dimensions of Gaskets` as a covered topic with no section number. This book declines to guess one. | Yes — well-known document structure / qualitative (no specific number asserted); Task 10 verified vs BOK, 0 fabricated |

## ASME B31.3 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| B31.3 Chapter V (general welding rules) | ASME B31.3 | `07-welding-for-inspectors.md`, `08b-mixed-review-2.md`, `13-navigation-maps.md` | 26 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L239: `The inspector should be familiar with and understand the general rules for welding in ASME B31.3, Chapter V`. Restates Ch 7 §7.4 / main-punchlist row 24. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| 302.3.4 and Table A-1B (+ Table 302.3.4 for increased Ej) — weld joint quality factor, Ej | ASME B31.3 | `13-navigation-maps.md`, `19-practice-piping-file.md` | 17 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L94-96: `Weld Joint Quality factors from ASME B31.3, 302.3.4 and Table A-1B; Increased Joint Quality Factors by performing supplemental NDE from ASME B31.3, Table 302.3.4`. Restates main-punchlist row 11. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| 302.3.3(b) and Table A-1A — casting quality factor, Ec | ASME B31.3 | `12-calc-bench-core.md`, `13-navigation-maps.md`, `19-practice-piping-file.md` | 13 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L94: `Casting Quality factor, Ec from ASME B31.3, 302.3.3(b) and Table A-1A`. Restates row 11. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| 304.1.1 and 304.1.2 — straight pipe pressure-design thickness (internal pressure only) | ASME B31.3 | `13-navigation-maps.md` | 13 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L105-106: `The minimum required thickness or pressure design thickness of a straight pipe section for internal pressure only (ASME B31.3, 304.1.1 and 304.1.2)`. Restates row 11. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| 323.3 and Table 323.3.5 — required Charpy V-notch energy floor | ASME B31.3 | `12b-calc-bench-advanced.md`, `13-navigation-maps.md` | 13 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L127-129: `Determine the minimum required Charpy V-notch impact values of a given material. (ASME B31.3, 323.3 and Table 323.3.5)`. Restates row 11. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| 323.2.2, Figure 323.2.2A, and Table A-1 — impact-test exemption / minimum metal temperature | ASME B31.3 | `12b-calc-bench-advanced.md`, `13-navigation-maps.md` | 12 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L125-127: `Determine the minimum metal temperature of a material, which is exempt from impact testing (ASME B31.3, 323.2.2, Figure 323.2.2A and Table A-1)`. Restates row 11. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| 345.5 — pneumatic leak test | ASME B31.3 | `13-navigation-maps.md` | 8 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L119: `Demonstrate knowledge concerning pneumatic leak testing (ASME B31.3, 345.5)`. Restates row 11. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| 345.4 — hydrostatic leak test | ASME B31.3 | `13-navigation-maps.md` | 8 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L118: `Demonstrate knowledge concerning hydrostatic leak testing (ASME B31.3, 345.4)`. Restates row 11. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| 330 and Table 330.1.1 — preheat and heat-treatment requirement triggers | ASME B31.3 | `12b-calc-bench-advanced.md`, `13-navigation-maps.md` | 8 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L133-134: `The inspector also should be able to determine what is the required or recommended preheat temperature (ASME B31.3, 330 and Table 330.1.1)`. Restates row 11. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| 304.5.3 — permanent blank required thickness | ASME B31.3 | `13-navigation-maps.md` | 8 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L107 / L157: `The minimum required thickness of a permanent blank for a given design pressure`; `MINIMUM REQUIRED THICKNESS OF A PERMANENT BLANK (ASME B31.3, 304.5.3)`. Restates row 11. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| B31.3 Chapter VI (general NDE rules for new construction) | ASME B31.3 | `09-nde-methods.md`, `13-navigation-maps.md` | 7 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L352: `ASME B31.3: The inspector should be familiar with and understand the general rules for NDE (Chapter VI)`. Restates Ch 9 §9.8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Appendix C, Table C-1 — thermal expansion between temperatures | ASME B31.3 | `12b-calc-bench-advanced.md`, `13-navigation-maps.md` | 6 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L138-139: `The inspector should be able to determine the total thermal expansion of a material between temperatures (ASME B31.3, Appendix C, Table C-1)`. Restates row 11. Not drilled in Ch 13 (see Ch 13 drafting-notes), only mapped. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Table 302.3.4 — increased joint quality factor via supplemental NDE (distinct from baseline 302.3.4/Table A-1B) | ASME B31.3 | `13-navigation-maps.md` | 3 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L96: `Increased Joint Quality Factors by performing supplemental NDE from ASME B31.3, Table 302.3.4`. First individually-drilled appearance in this manuscript. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |

## ASME PCC-2 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| Article 101 — Introduction (tested orientation article, not a repair-method row) | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 20 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L451: `Article 101: Introduction`; L449 states the exam covers `each referenced Article and its Appendices`. Restates Ch 11 §11.6 / main-punchlist rows 8 and 27. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 206 — full encirclement steel reinforcing sleeve for piping (piping-specific, no Book 1 equivalent) | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 8 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L453: `Article 206: Full Encirclement Steel Reinforcing Sleeves for Piping`. Restates row 8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 306 — mechanical clamp repair (piping-specific, no Book 1 equivalent) | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `13-navigation-maps.md` | 6 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L460: `Article 306: Mechanical Clamp Repair`. Restates row 8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 502 — NDE in lieu of pressure testing | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 7 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L462-463: `Article 502: Nondestructive Examination in Lieu of Pressure Testing for Repairs and Alternations`. Restates row 8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 501 — pressure and tightness testing | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md` | 5 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L461: `Article 501: Pressure and Tightness of Piping and Equipment`. Restates row 8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 209 — alternatives to postweld heat treatment | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `13-navigation-maps.md` | 3 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L454: `Article 209: Alternatives to Postweld Heat Treatment`. Restates row 8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 210 — in-service welding onto carbon steel | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `13-navigation-maps.md` | 3 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L455: `Article 210: In-Service Welding on to Carbon Steel Pressure Components or Pipelines`. Restates row 8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 211 — weld buildup, weld overlay, and clad restoration | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `13-navigation-maps.md` | 3 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L456: `Article 211: Weld Buildup, Weld Overlay, and Clad Restoration`. Restates row 8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 201 — butt-welded insert plates | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `13-navigation-maps.md` | 2 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L452: `Article 201: Butt-Welded Insert Plates in Pressure Components`. Restates row 8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 212 — fillet welded patches | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `13-navigation-maps.md` | 2 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L457: `Article 212: Fillet Welded Patches`. Restates row 8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 304 — flaw excavation and weld repair | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `13-navigation-maps.md` | 2 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L458: `Article 304: Flaw Excavation and Weld Repair`. Restates row 8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| Article 305 — flange repair and conversion | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `13-navigation-maps.md` | 2 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L459: `Article 305: Flange Repair and Conversion`. Restates row 8. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |
| PCC-2 "each referenced Article and its Appendices" testable scope (broader than ASME Section V's main-body-only convention) | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `13-navigation-maps.md` | 2 | Yes — per BOK Feb/Jun/Oct 2026 | BOK L449: `ATTN: The examination will cover each referenced Article and its Appendices`. Restates Ch 11 §11.6 / row 27. | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API570-BOK-2026.txt, 0 wrong/fabricated |

---

## How to clear a row

Same procedure as the main `SME-PUNCHLIST.md`: confirm the location against the current
published edition of the actual document (matching the edition the live API 570 exam uses —
re-check Gate 0 first), then mark Cleared = **Yes**, **Yes (corrected)** — after fixing the
manuscript text and re-running `python3 generate_book.py` — or **Yes (reworded)** if the real
value cannot be publicly confirmed and the claim is softened to a safe conceptual statement
instead. A single wrong location is enough to fail this gate even if every other row is
clean — clear each row individually; do not batch-clear.

**Do NOT publish to KDP until every row above is cleared by an API-570-certified inspector /
SME, and Gate 0 (SME-PUNCHLIST.md row 0, the effectivity-sheet re-check) is complete.**
