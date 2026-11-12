# PLAN — CRCST Exam Study Guide 2027 (CRCST Book 1)

Scaffolded 2026-11-03. Pen name **Leah Brennan** (the health-certification line:
NHA CPT, NHA CCMA). B&W interior, 8.5 x 11, US market, US spelling. Exam facts:
EXAM-FACTS.md (Gate 0 PASS). Pipeline cloned from CCMA/Book-01-NHA-CCMA (same
item contract, QA gates, exam merge/sequence tools, blind solves, build, TOC,
cover_wrap + listing gate).

## 1. Title, counts, format

| Field | Value |
|---|---|
| Title | CRCST Exam Study Guide 2027 |
| Subtitle (draft) | 900 Practice Questions, 2 Full-Length Practice Exams and Plain-English Sterile Processing Review for the HSPA Certified Registered Central Service Technician Exam |
| Slug | CRCST2027 |
| Items | **900** = 600 chapter items + 2 x 150-item practice exams |
| Exams | 2 x 150 items at the S1 section weights, 3 hours each (the real sitting: 150 items / 3 h, 125 scored) |
| Interior | B&W, mirrored margins (CCMA kdp_style.css) |
| Page budget | ~400 pp; hard ceiling 480 |
| Price (proposal) | $39.99 paperback (print ≈ 1.00 + 0.017 × pages ≈ $7.80 → royalty ≈ $16.19); Kindle $12.99 — user decides at listing |

## 2. Item allocation (S1 weights; exam = 150-item split, chapters = 600)

| Code | Section | Weight | Exam items (each) | Part a / b | Chapter items |
|---|---|---|---|---|---|
| s1 | Departmental Considerations | 15% | 22 | 11 / 11 | 90 (Ch2 45 + Ch3 45) |
| s2 | Cleaning, Decontamination and Disinfection | 21% | 32 | 16 / 16 | 126 (Ch4 42 + Ch5 54 + Ch6 30) |
| s3 | Preparation and Packaging | 21% | 32 | 16 / 16 | 126 (Ch7 54 + Ch8 72) |
| s4 | Sterilization Process | 21% | 32 | 16 / 16 | 126 (Ch9 54 + Ch10 30 + Ch11 42) |
| s5 | Sterile Storage, Transport and Inventory Management | 9% | 13 | 6 / 7 | 54 (Ch12) |
| s6 | Patient Care Equipment and Distribution | 5% | 7 | 4 / 3 | 30 (Ch13) |
| s7 | Professional Development and Human Relation Skills | 8% | 12 | 6 / 6 | 48 (Ch14) |
| | **Total** | 100% | **150** | **75 / 75** | **600** |

## 3. Chapter plan (14 chapters + 2 exams + back matter)

Outline codes = S1 section.roman.letter (e.g. `4.III.A`). Every teaching heading
carries its code(s) and an anchor `{#chNN-name}`.

| File | Ch | Title | Section | Items | Outline topics | Figures |
|---|---|---|---|---|---|---|
| 00-front-matter.md | — | Title, copyright + disclaimer, how to use, study plans | — | 0 | — | — |
| 01-exam-decoded.md | 1 | The CRCST Exam Decoded | — | 0 | EXAM-FACTS only | — |
| 02-department-workflow-safety.md | 2 | The SP Department: Workflow, Environment, Attire and Safety | s1 | 45 | 1.I, 1.II | F1 |
| 03-standards-records-quality.md | 3 | Regulations, Standards, Records and Quality | s1 | 45 | 1.III, 1.IV, 1.V | — |
| 04-microbiology-infection-prevention.md | 4 | Microbiology, Infection Prevention and Decon Safety | s2 | 42 | 2.I | F2 |
| 05-cleaning-decontamination.md | 5 | Point of Use, Manual and Mechanical Cleaning | s2 | 54 | 2.II–2.V | F3 |
| 06-disinfection.md | 6 | Disinfection and the Spaulding Classification | s2 | 30 | 2.VI | F4 |
| 07-instruments-inspection.md | 7 | Surgical Instruments: Identification, Inspection and Care (incl. medical/surgical terminology for instrument names) | s3 | 54 | 3.I–3.III | F5 |
| 08-assembly-packaging-labeling.md | 8 | Assembly, Packaging, Indicators and Labeling | s3 | 72 | 3.IV–3.VI | F6, F7 |
| 09-steam-sterilization.md | 9 | Steam Sterilization: Sterilizers, Cycles, Loading and IUSS | s4 | 54 | 4.I, 4.II, 4.IV (A, C–E), 4.V | F8, F9 |
| 10-low-temperature-sterilization.md | 10 | Low-Temperature Sterilization | s4 | 30 | 4.IV.B, 4.VI.D | — |
| 11-monitoring-release-recalls.md | 11 | Monitoring, Load Release, Failures and Recalls | s4 | 42 | 4.III, 4.VI (A–C), 4.VII–4.IX | F10 |
| 12-storage-distribution-inventory.md | 12 | Sterile Storage, Distribution and Inventory | s5 | 54 | 5.I–5.V | F11 |
| 13-patient-care-equipment.md | 13 | Patient Care Equipment | s6 | 30 | 6.I–6.V | — |
| 14-communication-professional.md | 14 | Communication, Teamwork, Terminology and Career Growth | s7 | 48 | 7.I–7.III | — |
| 15-practice-exam-1.md | — | Practice Exam 1 (150 questions) | all | 150 | — | — |
| 16-practice-exam-2.md | — | Practice Exam 2 (150 questions) | all | 150 | — | — |
| 99-back-matter.md | — | Scoring worksheets, Numbers to Know, abbreviations, glossary, sources, figure credits | — | 0 | — | — |

## 4. Figures (original SVG, code-drawn; no copying from HSPA/AAMI art)

| ID | File | Ch | Shows |
|---|---|---|---|
| F1 | f01-one-way-workflow.svg | 2 | Floor plan flow: soiled receiving → decontamination (negative pressure) → prep/pack → sterilization → sterile storage (positive pressure) → distribution; arrows one way |
| F2 | f02-chain-of-infection.svg | 4 | Six-link chain with an SP break-the-chain example at each link |
| F3 | f03-cleaning-sequence.svg | 5 | Point of use → transport → sort/disassemble → manual clean → mechanical clean → inspect |
| F4 | f04-spaulding.svg | 6 | Critical / semi-critical / non-critical with required process and examples |
| F5 | f05-instrument-anatomy.svg | 7 | Ring-handled instrument: rings, shanks, ratchet, box lock, jaws, serrations, tips |
| F6 | f06-wrapping-folds.svg | 8 | Envelope fold vs square fold, numbered steps |
| F7 | f07-indicator-types.svg | 8 | Chemical indicator types 1–6 (ISO 11140-1 classification) with where each is used |
| F8 | f08-steam-sterilizer.svg | 9 | Chamber, jacket, door gasket, drain/thermostatic trap, recording printout |
| F9 | f09-cycle-phases.svg | 9 | Dynamic-air-removal cycle: conditioning pulses → exposure → exhaust → dry (schematic, no invented numbers) |
| F10 | f10-monitoring-release.svg | 11 | Physical → chemical → biological monitoring → release/quarantine decision, with recall path |
| F11 | f11-storage-clearances.svg | 12 | Shelving clearances from floor, ceiling/sprinklers and outside wall (values only as sourced) |

**Source gaps (tools/refcache/GAPS.md, 2026-11-03):** F7 and F11 have no free
primary source (indicator types come from ISO 11140-1; shelf clearances from
AAMI ST79/NFPA). F7 may show only what CDC/FDA describe (external vs internal
indicators, integrators, BI and Bowie-Dick roles) — no "Type 1–6" table unless a
free primary source is cached. F11 shows the layout with labels such as
"clearance per facility policy and standards", **no inch values**, unless the
writer cites a cached free source for each number.

## 5. Build sequence

1. **Scaffold** (clone CCMA tooling; constants → CRCST; tests green).
2. **Sources:** cache the free sources in EXAM-FACTS §8 into `tools/refcache/`.
3. **Ch2–Ch14 in parallel** (one writer per file, WRITER-BRIEF.md) with `sme/NN-file.md` ledgers; blind solve per chapter.
4. **Figures F1–F11**, then placement.
5. **Ch1 + front + back matter.**
6. **Exams:** lanes, four parallel halves, merge, sequence fix, cross-exam overlap scan, blind solves.
7. **Final QA + build** (`run_all.sh`, pytest, `strip_verify.py --build`, TOC, DOCX TOC fix).
8. **Cover** (concepts → user pick → finished wrap → explicit OK) + **listing** + upload with OK at each KDP step.

## 6. Open decisions for the user (asked at listing time)

1. Price ($39.99 proposed; print cost uses the large-trim 0.017/page rate).
2. Optional SME pass (a practising CRCST) — the clinical-accuracy risk is lower than CCMA but non-zero (temperatures, times, test frequencies).
3. Subtitle wording.
