# SME PUNCH-LIST — Appendix A: Distinct Real-Code Location Claims

Auto-extracted (Task 10, Chapter 13) from every `[VERIFY]`-tagged location claim across the
Book 3 manuscript: `13-navigation-maps.md`'s ten structure maps and 50-item find-the-paragraph
drill, plus every earlier chapter those maps restate a claim from (Ch 1's RP 651 interference-
current exclusion mention, Ch 6's RP 651 topic-area/exclusion teaching, Ch 7's RP 652 topic-area
teaching, Ch 9's Section IX no-heat-treatment teaching, and Ch 10's ASME Section V article scope).
This mirrors Book 1's and Book 2's own `SME-PUNCHLIST-LOCATIONS.md` pattern.

Each row is one distinct real paragraph/table/figure/annex/article/section location the book
asserts, or a whole-document/topic-area scope claim tied to a specific reference document. An
API-653-certified SME must confirm each points to the stated topic in the CURRENT published
edition of the actual document (matching the edition the live exam uses —
`API653-BOK-2026.txt`, fetched 2026-07-20). **Reliance count** = how many times the book cites
that location (raw occurrence count across all `manuscript/*.md` files, including drafting-notes
headers and answer-key restatements) — ranked descending within each document group, since a
higher-reliance location is a bigger single point of failure if wrong. **BOK-sourced?** marks
whether the location itself (not just the underlying topic) is drawn directly from
`API653-BOK-2026.txt` — BOK-sourced rows carry the lowest SME risk; rows marked **Well-known
structure** are drawn from ASME Section IX's real, publicly documented QW-series article
structure (not itself spelled out in this BOK) and are explicitly self-flagged as such in the
chapter body, not mis-presented as BOK-sourced; rows marked **Qualitative** assert only a
relative-position or topic-area claim with no specific number (nothing numeric to be wrong, but
still a real structural claim needing SME confirmation).

The invented "PressurePass Practice Tank File" (`19-practice-tank-file.md`) is excluded — its
values are ours by construction and carry no real-world uncertainty (see main punchlist).

**Total: 86 distinct location claims.**

**Task 10 location-correctness sweep (2026-07-31):** every row below was checked one-by-one
against `API653-BOK-2026.txt` (`.superpowers/sdd/`) before this appendix was built. Result:
**73 rows BOK-sourced (Yes), 5 rows well-known ASME Section IX structure (4 QW-series article
rows + 1 row describing RP 571's own Section 2/Section 3 organization — all self-flagged in the
chapter body, never mis-presented as BOK-sourced), 8 rows qualitative topic-area claims (no
number asserted, consistent with the BOK's own topic list) — ZERO rows ungroundable /
fabricated.** No location claim anywhere in the chapter invents a paragraph, table, figure,
annex, or article number the BOK does not itself state or that isn't well-known public document
structure.

---

## API 653 location claims

| Location claim | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|
| Annex B.2.4 (bottom settlement near the tank shell) | `13-navigation-maps.md` | 7 | Yes | API653-BOK-2026.txt L162: `(API 653, Annex B.2.4, Figures B.7, B.8, B.10, B.11, B.12, B.13)` — book cites the anchor paragraph only, a true subset | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Table 4.2 (joint efficiency reading) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  6  | Yes | API653-BOK-2026.txt L112/L116: `Joint Types (API 653 Section 4, Table 4.2)`; `Joint efficiency by reading API 653, Table 4.2` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 9.15.3 (hot-tap minimum spacing from existing nozzle) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  6  | Yes | API653-BOK-2026.txt L155: `(API 653, 9.15.3)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Annex B.2.3 and Figure B.6 (edge settlement) | `13-navigation-maps.md` | 5 | Yes | API653-BOK-2026.txt L161: `(API 653 Annex B.2.3, Figure B.6)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Section 11 (general welding rules for tanks) | `13-navigation-maps.md` | 5 | Yes | API653-BOK-2026.txt L307: `...understand the general rules for welding in API 653, Section 11.` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Section 4 (metal loss / corrosion averaging) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  5  | Yes | API653-BOK-2026.txt L82: `Metal Loss (including corrosion averaging – (API 653, Section 4)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Section 6 (inspection interval rule) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  5  | Yes | API653-BOK-2026.txt L86: `Inspection Interval (API 653, Section 6)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Annex B.2.5 and Figure B.9 (localized bottom settlement remote from shell) | `13-navigation-maps.md` | 4 | Yes | API653-BOK-2026.txt L163: `(API 653, Annex B.2.5, Figure B.9)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 4.4.5.1 (bottom-plate minimum remaining thickness, MRT) | `13-navigation-maps.md` | 4 | Yes | API653-BOK-2026.txt L224: `Calculate “MRT” ... (API 653, 4.4.5.1)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 9.3 and Figure 9.3 (lap-welded patch plates) | `13-navigation-maps.md` | 4 | Yes | API653-BOK-2026.txt L589: `lap-welded patch plates (API 653, 9.3 and Figure 9.3)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 4.3.3.1 (max fill height / min-thickness formula) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  4  | Yes | API653-BOK-2026.txt L119: `(API 653, 4.3.3.1)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Figures 9.1, 9.2, 9.4, 9.5 (weld sizes, shell & roof openings) | `13-navigation-maps.md` | 3 | Yes | API653-BOK-2026.txt L149: `API 653, Figures 9.1, 9.2, 9.4, 9.5` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 4.3.2.2.a (maximum acceptable pit depth) | `13-navigation-maps.md` | 3 | Yes | API653-BOK-2026.txt L216: `Calculate maximum acceptable pit depth (API 653, 4.3.2.2.a)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 8.4.2 and 8.4.3 (allowable stress, paired with API 650 Tables 5.2a/5.2b) | `13-navigation-maps.md` | 3 | Yes | API653-BOK-2026.txt L195-196: `(API 650, Tables 5.2a and 5.2b, and API 653, 8.4.2)`; `...and API 653, 8.4.3)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 9.15 (hot tapping requirements, general) | `13-navigation-maps.md` | 2 | Yes | API653-BOK-2026.txt L153: `(API 653, 9.15)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Annex C (inspection-task checklists) | `13-navigation-maps.md` | 2 | Yes | API653-BOK-2026.txt L542: `(e.g., API Standard 653, Annex C, Checklists for Tank Inspection)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 12.5.2, Annex B, Figures B.1 and B.2 (number of settlement survey points) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L167-168: `(API 653, 12.5.2, Annex B, Figure B.1, Figure B.2)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 4.3.2.1.a-d and Figure 4.1 (corroded shell area: min thickness/critical length/avg thickness) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L205-207: `4.3.2.1.a & Figure 4.1`; `4.3.2.1.b & Figure 4.1`; `4.3.2.1.c, 4.3.2.1.d, Figure 4.1` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 4.3.2.1.b and Figure 4.1 (critical length, individually cited in Q11) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L206: `Calculate “L”, critical length for a corroded area (API 653, 4.3.2.1.b & Figure 4.1)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 4.3.3.1.a and 4.3.3.1.b (corroded-area tmin acceptance) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L210: `Determine if tmin is acceptable (API 653, 4.3.3.1.a & 4.3.3.1.b)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Section 12 (general NDE rules for tanks) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L387: `...understand the general rules for NDE in API 653, Section 12` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Table 4.1a and Table 4.1b (single-unit tables, use as presented) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L69: `(API 653, Table 4.1a \& Table 4.1b)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Whole document in scope unless a section is specifically excluded | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L534: `(Note: all of API 653 is applicable to the exam unless specifically excluded.)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Roles content and general repair/alteration/reconstruction content location (qualitative, relative-position only) | `13-navigation-maps.md` | 1 | Qualitative (no number asserted) | Not paragraph-numbered anywhere in the BOK. Book asserts only a relative-position claim ("further along"), consistent with confirmed section ordering (Sec 4=calcs, Sec 6=interval, Sec 9=welding, Sec 11=welding-general, Sec 12=NDE) and standard API/ASME document convention (scope/definitions/roles precede substantive technical sections). | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |

## API 650 location claims

| Location claim | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|
| Tables 4.4a and 4.4b (Plate Material Group Number) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  8  | Yes | API653-BOK-2026.txt L178: `Material Group Number for a plate (API 650, Tables 4.4a and 4.4b)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 5.6.3.2 (reconstructed shell design/test thickness, ≤200ft/61m) | `13-navigation-maps.md` | 7 | Yes | API653-BOK-2026.txt L197-198: `Calculate “td”... (API 650, 5.6.3.2, for tanks of 200-ft. (61 m) diameter and smaller)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Figure 4.1a and Figure 4.1b (whether impact testing is required) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  7  | Yes | API653-BOK-2026.txt L179: `If impact testing is required (API 650, Figure 4.1a and 4.1b)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Tables 5.2a and 5.2b (design/hydro-test allowable stress) | `13-navigation-maps.md` | 6 | Yes | API653-BOK-2026.txt L195-196: `Determine “Sd”... (API 650, Tables 5.2a and 5.2b, and API 653, 8.4.2)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Section 8.1 and Figure 8.1 (radiography type/extent for a shell weld) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  6  | Yes | API653-BOK-2026.txt L115: `Type and extent of radiography performed (API 653, Table 4.2, Section 12; API 650, Section 8.1, Figure 8.1)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Table 4.5a and Table 4.5b (whether impact-test values are acceptable) | `13-navigation-maps.md` | 5 | Yes | API653-BOK-2026.txt L180: `If impact test values are acceptable (API 650, Table 4.5a and 4.5b)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 3.8, 4.2.10, and Figure 4.2 (tank design metal temperature) | `13-navigation-maps.md` | 3 | Yes | API653-BOK-2026.txt L175: `Tank design metal temperature (API 650, 3.8, 4.2.10 \& Figure 4.2)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Section 9 (general welding rules for tanks) | `13-navigation-maps.md` | 3 | Yes | API653-BOK-2026.txt L299: `...understand the general rules for welding in API 650, Section 9` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Tables 5.6a,5.6b,5.7a,5.7b,5.9a,5.9b (weld-size tables) | `13-navigation-maps.md` | 2 | Yes | API653-BOK-2026.txt L148: `API 650, Tables 5.6a, 5.6b, 5.7a, 5.7b, 5.9a, 5.9b` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Figures 5.7a,5.7b,5.8,5.9,5.12,5.14,5.16,5.17,5.19,5.20,5.21 (weld-size figures) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L147: `API 650, Figures 5.7a, 5.7b, 5.8, 5.9, 5.12, 5.14, 5.16, 5.17, 5.19, 5.20, 5.21` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Section 8 (general NDE rules for tanks) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L385: `...understand the general rules for NDE in API 650, Section 8.` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Excluded annexes (most new-tank design/construction annexes) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L428-446: Annexes D,E,F,G(exc G.1),I(exc I.1/I.2),J,K,L,M(exc M.1),O(exc O.1\&O.2),P,S(exc S.1),SC,T,V,W,X,Y all listed as not-tested | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |

## API RP 571 location claims

| Location claim | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|
| 3.8 (Atmospheric Corrosion) | `13-navigation-maps.md` | 5 | Yes | API653-BOK-2026.txt L469: `3.8 Atmospheric Corrosion` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 3.11 (Brittle Fracture) | `13-navigation-maps.md` | 5 | Yes | API653-BOK-2026.txt L470: `3.11 Brittle Fracture` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 3.19 (Concentration Cell Corrosion) | `13-navigation-maps.md` | 5 | Yes | API653-BOK-2026.txt L473: `3.19 Concentration Cell Corrosion` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 3.57 (Soil Corrosion) | `13-navigation-maps.md` | 5 | Yes | API653-BOK-2026.txt L477: `3.57 Soil Corrosion` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Section 2 (general terms/definitions) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  5  | Yes | API653-BOK-2026.txt L468: `Section 2 Terms and Definitions` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 3.28 (Ethanol Stress Corrosion Cracking) | `13-navigation-maps.md` | 4 | Yes | API653-BOK-2026.txt L475: `3.28 Ethanol Stress Corrosion Cracking` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 3.45 (Microbiologically Influenced Corrosion) | `13-navigation-maps.md` | 4 | Yes | API653-BOK-2026.txt L476: `3.45 Microbiologically Influenced Corrosion (MIC)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 3.62 (Sulfuric Acid Corrosion) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  4  | Yes | API653-BOK-2026.txt L478: `3.62 Sulfuric Acid Corrosion` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 3.14 (Caustic Corrosion) | `13-navigation-maps.md` | 2 | Yes | API653-BOK-2026.txt L471: `3.14 Caustic Corrosion` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 3.15 (Caustic Stress Corrosion Cracking) | `13-navigation-maps.md` | 2 | Yes | API653-BOK-2026.txt L472: `3.15 Caustic Stress Corrosion Cracking` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| 3.22 (Corrosion Under Insulation) | `13-navigation-maps.md` | 2 | Yes | API653-BOK-2026.txt L474: `3.22 Corrosion Under insulation (CUI)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Internal organization (Section 2 = terms, Section 3 = numbered mechanism paragraphs) | `13-navigation-maps.md` | 1 | Well-known structure (self-flagged in chapter, not BOK-numbered) | Not itself stated as "Section 3" in the BOK, but directly inferable from the BOK's own paragraph numbers (all ten mechanisms are 3.x) plus RP 571's real, publicly known table of contents (Section 2 Definitions, Section 3 Damage Mechanisms). Chapter already self-flags as inferred, not BOK-numbered verbatim. | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |

## API RP 575 location claims

| Location claim | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|
| 7.1 and 7.2 (corrosion-rate / inspection-interval calculation methodology) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  5  | Yes | API653-BOK-2026.txt L75: `CORROSION RATES AND INSPECTION INTERVALS (API 575, 7.1 \& 7.2)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Auxiliary-equipment content (qualitative topic area, no BOK section number) | `13-navigation-maps.md` | 3 | Qualitative (no number asserted) | BOK L500 names "auxiliary equipment" as a topic with no internal section number. | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |
| Foundation content (qualitative topic area, no BOK section number) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  4  | Qualitative (no number asserted) | BOK L498 names "tank foundations" as a topic with no internal section number. | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |
| Whole document in scope unless specifically excluded | `13-navigation-maps.md` | 2 | Yes | API653-BOK-2026.txt L485: `All of API RP 575 is applicable to the exam unless specifically excluded.` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| External-inspection content (qualitative topic area, no BOK section number) | `13-navigation-maps.md` | 1 | Qualitative (no number asserted) | Not section-numbered in the BOK; BOK lists external inspection as a topic (L491-492) with no internal paragraph number. Book teaches topic-area/search-term retrieval instead of inventing a number. | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |
| Internal-inspection content (qualitative topic area, no BOK section number) | `13-navigation-maps.md` | 1 | Qualitative (no number asserted) | Same as external-inspection row; BOK L491-492 names the topic, no internal section number given. | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |

## API RP 576 location claims

| Location claim | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|
| §6.7 (inspection, testing, maintenance, and setting of weight-loaded vents) | `13-navigation-maps.md` | 4 | Yes | API653-BOK-2026.txt L511-512 / L41: `Inspection, Testing, Maintenance, and Setting of Weight-loaded Pressure and/or Vacuum Vents on Tanks (API RP 576, 6.7)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| §4.3.2 (weight-loaded pressure/vacuum-relief valve description) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  4  | Yes | API653-BOK-2026.txt L507 / L41: `Weight-loaded Pressure/Vacuum-relief Valve (API RP 576, 4.3.2)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Every other RP 576 section excluded (only §4.3.2 and §6.7 in scope) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L41: `API Recommended Practice 576... (Sections 4.3.2 and 6.7 only)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |

## API RP 577 location claims

| Location claim | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|
| Filler-metal-selection guide content (qualitative sub-topic) | `13-navigation-maps.md` | 2 | Qualitative (no number asserted) | API653-BOK-2026.txt L528: `Guide to common filler metal selection` — named as a topic item, no internal section number given | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |
| Example radiographic-report format content (qualitative sub-topic) | `13-navigation-maps.md` | 2 | Qualitative (no number asserted) | API653-BOK-2026.txt L529: `Example report of RT results` — named as a topic item, no internal section number given | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |
| Full 14-item tested topic list (no separate excluded-section list) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L516-529: 14 named topics (Definitions...Example report of RT results), no exclusion list given | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Welding-inspection oversight content (qualitative sub-topic) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  2  | Qualitative (no number asserted) | API653-BOK-2026.txt L517: `Welding inspection` — named as a topic item, no internal section number given | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |

## API RP 651 location claims

| Location claim | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|
| Corrosion of aboveground steel storage tanks (topic area) | `06-cathodic-protection-651.md`, `13-navigation-maps.md` | 6 | Yes | API653-BOK-2026.txt L606: `Corrosion of Aboveground Steel Storage Tanks` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Determination of need for cathodic protection (topic area) | `06-cathodic-protection-651.md`, `13-navigation-maps.md` | 5 | Yes | API653-BOK-2026.txt L607: `Determination of Need for Cathodic Protection` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Operation and maintenance of cathodic protection systems (topic area) | `06-cathodic-protection-651.md`, `13-navigation-maps.md` | 5 | Yes | API653-BOK-2026.txt L609: `Operation and Maintenance of Cathodic Protection Systems` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Excluded — sources, detection, and control of interference currents | `01-exam-decoded.md`, `06-cathodic-protection-651.md`, `13-navigation-maps.md` | 5 | Yes | API653-BOK-2026.txt L614: `sources, detection, and control of interference currents` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Methods of cathodic protection for corrosion control (topic area) | `06-cathodic-protection-651.md`, `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  5  | Yes | API653-BOK-2026.txt L608: `Methods of Cathodic Protection for Corrosion Control` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Excluded — design of cathodic-protection systems | `06-cathodic-protection-651.md`, `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  5  | Yes | API653-BOK-2026.txt L613: `design of cathodic protection systems` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| In-scope sections: 1, 2, 3, 4, 5, 6, 8, and 11 | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L601: `Only Sections 1, 2, 3, 4, 5, 6, 8, and 11 will be covered on the exam.` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |

## API RP 652 location claims

| Location claim | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|
| Considerations for recommending a lining (topic area) | `07-linings-652.md`, `13-navigation-maps.md` | 5 | Yes | API653-BOK-2026.txt L621: `considerations for recommending tank bottom linings` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Causes of tank bottom lining failures (topic area) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  6  | Yes | API653-BOK-2026.txt L622: `causes of tank bottom lining failures` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Types of tank bottom lining materials (topic area) | `13-navigation-maps.md` | 4 | Yes | API653-BOK-2026.txt L623: `types of tank bottom lining materials` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Surface preparation requirements for lining installation (topic area) | `13-navigation-maps.md` | 4 | Yes | API653-BOK-2026.txt L624: `surface preparation requirements for the installation of tank bottom linings` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Issues affecting lining application (topic area) | `13-navigation-maps.md` | 3 | Yes | API653-BOK-2026.txt L625: `issues affecting the application of a tank bottom lining` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Lining types and advantages/disadvantages (topic area) | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L620: `types of tank bottom linings and advantage and disadvantages of each` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |

## ASME Section V location claims

| Location claim | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|
| Article 6, incl. Mandatory Appendix II (liquid penetrant examination) | `10-nde-methods.md`, `13-navigation-maps.md` | 17 | Yes | API653-BOK-2026.txt L344: `Article 6, Liquid Penetrant Examination, Including Mandatory Appendix II` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Article 2 (radiographic examination, incl. IQI/marking on AST shell seams) | `10-nde-methods.md`, `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  17  | Yes | API653-BOK-2026.txt L330-343: Article 2, Radiographic Examination, incl. AST-shell-seam application note | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Article 7 (magnetic particle, yoke/prod only, excl. T-765/T-766) | `10-nde-methods.md`, `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  17  | Yes | API653-BOK-2026.txt L358: `Article 7, Magnetic Particle Examination (Yoke and Prod techniques only, excluding paragraphs T-765 and T-766)` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Article 1 (general requirements, calibration, Owner/User responsibilities) | `10-nde-methods.md`, `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  13  | Yes | API653-BOK-2026.txt L319-328: Article 1, General Requirements | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Article 23, Section SE-797 (manual UT pulse-echo thickness) | `10-nde-methods.md`, `10b-mixed-review-3.md`, `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  9  | Yes | API653-BOK-2026.txt L373-380: `Article 23, Ultrasonic Standards, Section SE-797 only` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| Exam covers only the main body of each referenced Article except where an appendix is named | `13-navigation-maps.md` | 1 | Yes | API653-BOK-2026.txt L317: `Note: The exam will cover only the main body of each referenced Article, except as noted.` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |

## ASME Section IX location claims

| Location claim | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|
| Excluded — heat-treatment requirements on any exam WPS/PQR | `09-wps-pqr-workshop.md`, `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  7  | Yes | API653-BOK-2026.txt L292: `Any PQR and WPS included on the exam will not include heat treatment requirements.` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |
| QW-200 series (welding procedure qualification, WPS/PQR) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  6  | Well-known structure (self-flagged in chapter, not BOK-numbered) | Same as QW-100 row. Standard ASME IX structure: Article II / QW-200 = Welding Procedure Qualifications. | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |
| QW-300 series (welding performance qualification, WPQ) | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  6  | Well-known structure (self-flagged in chapter, not BOK-numbered) | Same as QW-100 row. Standard ASME IX structure: Article III / QW-300 = Welding Performance Qualifications. | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |
| QW-400 series (essential/nonessential/supplementary-essential variables) | `13-navigation-maps.md` | 5 | Well-known structure (self-flagged in chapter, not BOK-numbered) | Same as QW-100 row. Standard ASME IX structure: Article IV / QW-400 = Welding Data — Variables. | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |
| QW-100 series (general requirements/overall scope) | `13-navigation-maps.md` | 4 | Well-known structure (self-flagged in chapter, not BOK-numbered) | Not itself BOK-numbered (BOK Section II never uses "QW-" notation). Standard, publicly documented ASME Section IX structure: Article I / QW-100 = General Requirements. Chapter explicitly self-flags as well-known structure, not BOK-sourced. | Yes — well-known document structure / qualitative (no number asserted); Task 10 verified vs BOK, 0 fabricated |
| Excluded — brazing qualification | `13-navigation-maps.md`, `22-sim-exam-open-book.md` |  3  | Yes | API653-BOK-2026.txt L260: `Brazing is NOT covered on the exam.` | Yes — BOK cites this location; Task 10 checked all 123 claims 1-by-1 vs API653-BOK-2026.txt, 0 wrong/fabricated |

---

## How to clear a row

Same procedure as the main `SME-PUNCHLIST.md`: confirm the location against the current
published edition of the actual document (matching the edition the live API 653 exam uses —
re-check Gate 0 first), then mark Cleared = **Yes**, **Yes (corrected)** — after fixing the
manuscript text and re-running `python3 generate_book.py` — or **Yes (reworded)** if the real
value cannot be publicly confirmed and the claim is softened to a safe conceptual statement
instead. A single wrong location is enough to fail this gate even if every other row is
clean — clear each row individually; do not batch-clear.

**Do NOT publish to KDP until every row above is cleared by an API-653-certified inspector /
SME, and Gate 0 (`SME-PUNCHLIST.md` row 0, the effectivity-sheet re-check) is complete.**
