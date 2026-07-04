# SME PUNCH-LIST — CWI Book 2 (Part B Practical Inspection)

## HANDOFF SUMMARY

- **Status:** Manuscript is draft-complete and builds clean — PDF (311-page interior), EPUB,
  and DOCX all generate without errors from `manuscript/` via `generate_book.py`
  (see `output/CWI-PartB-Practical-KDP.pdf`, `-Kindle.epub`, `-Kindle.docx`).
- **Content volume:** 498 practice items across the full manuscript (target ~500; see
  `CONTENT-OUTLINE.md` question-budget table).
- **Copyright attestation (HARD RULE):** A whole-book scan for reproduced or closely-paraphrased
  AWS D1.1 / A2.4 / A3.0 / ASME / API / Book of Specifications (BOS) text came back **clean**.
  No real code text is reproduced anywhere in this manuscript. All acceptance-criteria numbers
  used in worked examples and the sample-spec chapter are original inventions of this book
  (the "WeldPass Sample Specification"), never presented as a real AWS/ASME value.
- **Total distinct `[VERIFY]` claims requiring SME sign-off: 34**
  (24 "Real-exam facts" rows — 14 gauge/format/kit facts + 10 exam-procedure/report-form
  convention facts — plus 10 "Sample-spec plausibility" rows below). These 34 rows
  consolidate all 133 inline `[VERIFY]` tags found in `manuscript/` (duplicates of the same
  underlying fact across chapters are grouped into one row each).
- **The author is not a Certified Welding Inspector.** Every specific factual number, gauge
  tolerance, specimen/question count, and exam-procedure claim in the manuscript is flagged
  `[VERIFY]` and must be checked against the current AWS QC1 / CWI Candidate Handbook, AWS-approved
  gauge manufacturer spec sheets, or a practicing CWI/SME's direct exam experience.

**Do NOT publish to KDP until every row below is cleared by a CWI/SME.**

---

## Section A — Real-exam facts

These rows cover claims presented as facts about the actual AWS CWI Part B exam (question
count, timing, scoring, gauge tolerances, vision standard, kit contents, and exam-room
procedure). Each must be confirmed against the current AWS QC1 / CWI Candidate Handbook or an
AWS-approved gauge manufacturer's spec sheet, or reworded to a safe conceptual statement with
no numeric assertion.

| # | Claim / number | Chapter(s) | Why it needs verifying | Source to confirm | Cleared? |
|---|-----------------|------------|-------------------------|--------------------|----------|
| 1 | Part B question count (~46 questions per sitting/sim exam) | `01-partb-at-a-glance`, `21-sim-exam-1`, `22-sim-exam-2`, `23-sim-exam-3`, `24-rapid-fire-drill`, `99-back-matter`, `CONTENT-OUTLINE.md` | AWS has changed the Part B structure before; if the real count differs, all four sim exams and the pacing coaching are mis-framed | Current AWS QC1 / CWI Candidate Handbook (latest edition) | No |
| 2 | Part B total time limit (~2 hours per sitting) | `01-partb-at-a-glance`, `21-sim-exam-1`, `22-sim-exam-2`, `23-sim-exam-3`, `24-rapid-fire-drill`, `99-back-matter` | Timing advice and "time management" tactics are worthless if the stated window is wrong | Current AWS QC1 / CWI Candidate Handbook | No |
| 3 | Derived pace-per-question (~2.6 minutes/question, from #1 ÷ #2) | `01-partb-at-a-glance`, `05-working-the-spec` (per-specimen time limit), `08-traps-and-timing`, `24-rapid-fire-drill` | Purely arithmetic on claims #1 and #2 — automatically wrong if either input is wrong; must be re-derived once #1/#2 are confirmed | Recompute after AWS QC1 confirms #1 and #2 | No |
| 4 | Part B passing score / scoring mechanics (pass/fail as its own part; not averaged with Part A or Part C) | `01-partb-at-a-glance`, `04b-mixed-review-1` | Overstating or understating how Part B is scored mis-calibrates candidate confidence; AWS may not publish a raw cutoff, and part-averaging rules must not be invented | Current AWS QC1 / CWI Candidate Handbook | No |
| 5 | Near-vision (Jaeger) requirement for Part B candidacy | `01-partb-at-a-glance` (seeded row, no new occurrences in this sweep — carried forward) | AWS requires candidates to meet a near-vision standard; the Jaeger number and Snellen-equivalent notation must match the current QC1 | Current AWS QC1 (vision section) | No |
| 6 | 10× magnifier/loupe power and working distance ("a centimeter or two") | `01-partb-at-a-glance`, `02-inspection-tools`, `24-rapid-fire-drill` | The specific magnification power and working distance of the AWS-approved/typical loupe must be confirmed; wrong power changes what candidates expect to see | Manufacturer spec sheets for common inspection loupes; AWS QC1 kit description | No |
| 7 | Specimen kit / gauges furnished at the station (candidates do not bring their own gauges) | `01-partb-at-a-glance`, `07-specimen-scenarios`, `99-back-matter` | If kit contents or the "furnished, don't bring your own" policy has changed, candidates could show up under- or over-prepared | Current AWS QC1 / CWI Candidate Handbook; AWS exam administration notes | No |
| 8 | Number of weld specimens presented to each candidate during the exam | `01-partb-at-a-glance`, `07-specimen-scenarios`, `08-traps-and-timing` | All time-per-specimen coaching depends on this number; a wrong count breaks the pacing advice throughout the book | Current AWS QC1 / CWI Candidate Handbook | No |
| 9 | Steel rule / pocket scale typical length (6 in or 12 in) | `02-inspection-tools` | Minor but factual claim about common tool sizing; should read as generic shop knowledge, not an exam-specific spec, unless confirmed | General tool-catalog / shop-practice confirmation (low priority) | No |
| 10 | Bridge cam gauge — theoretical throat formula (leg × 0.707 / leg × sin 45°) and worked arithmetic (e.g., 3/8 in → 17/64 in, 1/2 in → 23/64 in) | `02-inspection-tools`, `04-dimensional-measurement` | The 0.707 theoretical-throat constant is standard trigonometry (sin 45°) and the arithmetic is checkable, but an SME should confirm the book states the correct convention (theoretical vs. actual throat) that the real Part B spec typically requires | SME experienced with Part B specs; recheck arithmetic independently | No |
| 11 | Vernier caliper resolution (0.001 in / 0.02 mm) vs. steel rule resolution (~1/64 in) | `02-inspection-tools` | Comparative precision claim used to justify tool choice; wrong resolution numbers could mislead a candidate on which tool to reach for | Manufacturer spec sheets for vernier/dial/digital calipers | No |
| 12 | Hi-Lo gauge tolerance framing ("codes limit hi-lo tightly — fractions of an inch typically matter") and reading method (misalignment pin reading vs. base-metal scale) | `02-inspection-tools` | Hi-Lo gauges have different step graduations across models; a wrong tolerance framing or reading method causes candidates to record misalignment incorrectly on exam day | Manufacturer spec sheets for AWS-approved Hi-Lo gauges | No |
| 13 | Undercut / pit gauge — reference-circle diameters for porosity sizing, and gauge depth-resolution claims | `02-inspection-tools` | Undercut/porosity depth and diameter are common accept/reject thresholds; wrong gauge resolution or reference-circle values undermine the teaching | Manufacturer spec sheets for AWS-approved undercut/pit/porosity comparator gauges | No |
| 14 | Weld profile terminology and visual-inspection calls presented as generic fact (convexity/concavity/underfill definitions, crack acceptance framing — e.g., "cracks under 1/16 in," "longitudinal cracks under 1 in acceptable," "crater cracks typically within spec limits") | `02-inspection-tools`, `03-reading-replicas`, `04-dimensional-measurement`, `04b-mixed-review-1` | These read as general visual-inspection concepts, but the specific numeric crack-length claims in `03-reading-replicas` are exam-relevant enough that an SME should confirm they aren't overstated as universal (crack acceptance is spec-dependent and AWS structural welding code generally treats all cracks as rejectable regardless of length) | SME experienced with Part B visual acceptance criteria; current AWS D1.1 general practice (paraphrase only, do not reproduce) | No |

### Exam-procedure / report-form convention claims (Section A, continued)

These are procedural assertions about how the real Part B exam and its official report form
work (not sample-spec numbers). Several appear as answer options embedded in multiple-choice
drill questions across Chapters 5–6; the underlying procedural claim is the same regardless of
which chapter or which answer letter it appears under.

| # | Claim / number | Chapter(s) | Why it needs verifying | Source to confirm | Cleared? |
|---|-----------------|------------|-------------------------|--------------------|----------|
| 15 | The specification is handed to the candidate during the exam (open-book/open-spec), not memorized | `05-working-the-spec` | If Part B is not open-spec, the book's entire "how to work the spec fast" strategy is invalid | Current AWS QC1 / CWI Candidate Handbook | No |
| 16 | Proctor procedure: candidate's name must be written before the spec is opened; who fills in the Spec Limit field; signature requirement and consequence of an unsigned report | `05-working-the-spec`, `06-report-forms` | These are specific claims about exam-room administrative procedure and the official Original Inspection Report form; getting them wrong could cause a candidate to violate actual exam rules | AWS exam administration notes; SME who has sat the exam and used the real report form | No |
| 17 | "One spec applies to all specimen types" / spec-scope and proctor-consultation rules (e.g., disqualification for using spec outside defined scope, when to ask the proctor for clarification) | `05-working-the-spec`, `06b-mixed-review-2` | These are specific claims about exam governance rules; if AWS's actual rules differ, the "ask the proctor" guidance could itself be wrong | AWS exam administration notes; SME experience | No |
| 18 | Accept/reject ratio thresholds trigger supervisor/proctor review (e.g., "4-to-1 ratio requires supervisor review," "mixed calls require supervisor review") | `06b-mixed-review-2`, `06-report-forms` | This specific administrative trigger is presented as fact in some answer options; if AWS has no such rule, framing it as real could confuse candidates about exam mechanics (most such rows are the WRONG multiple-choice answer, but the tag was applied broadly — confirm none of these are stated as the book's actual teaching) | SME experience; AWS exam administration notes | No |
| 19 | At-limit value scoring convention: whether a measurement exactly at the stated spec maximum is Accept, Reject, or requires re-measurement, and whether this differs for Part B exam scoring specifically vs. general spec-reading logic | `04-dimensional-measurement`, `06b-mixed-review-2`, `06-report-forms` (multiple Q/A instances) | This is the single most-repeated procedural question type in the drills; the book's correct-answer key must be checked against real spec-reading convention (typically "maximum" is inclusive unless stated otherwise) and against whether AWS scores at-limit differently on the exam itself | SME experienced with Part B specs; spec-language convention (inclusive vs. exclusive limits) | No |
| 20 | Units convention on the official report form (inches vs. millimeters; claim that "all welding specifications use SI units" appears as a distractor) | `06-report-forms` | Confirm the real WOIR/official form's expected unit convention so the book's correct answer matches actual practice | SME who has used the real Part B report form | No |
| 21 | OSHA requirement for specimen ID on welding inspection documents (appears as a distractor answer) | `06-report-forms` | This is a specific regulatory claim (OSHA vs. AWS) used as a wrong-answer distractor; confirm it is not accidentally presented as true, since OSHA does not govern CWI exam paperwork | SME / regulatory cross-check; confirm distractor framing is intentional | No |
| 22 | Weld-map "S" and "F" label convention (start/finish end labeling) | `06-report-forms` | Presented as a "typical weld-map convention" claim (already flagged in-line as such); confirm this matches real weld-map/report-form labeling practice, not just this book's invented WOIR | SME familiar with real weld maps and report forms | No |
| 23 | Report form field-level procedural details: gauge-model logging in Remarks, blank Spec Limit field risk, wrong-row/transposed-digit error handling | `06-report-forms` | These are claims about what the Remarks field is for and what happens with incomplete entries on the real form; confirm against actual WOIR practice (this book's WOIR is original, but claims about "how the real form works" must not mislead) | SME who has used a real Part B report form | No |
| 24 | Calibration record-keeping requirement ("certified metrology lab within the previous 30 days") for gauges used at the exam | `04-dimensional-measurement` | Specific calibration-interval claim; if AWS/exam-site calibration practice differs, this misstates equipment-integrity expectations | AWS exam administration notes; SME experience | No |

---

## Section B — Sample-spec plausibility

These rows cover the **invented** acceptance-criteria values used in the "WeldPass Sample
Specification" (`20-sample-spec-book.md`) and the worked examples/drills in Chapters 4–6 that
reference it. These values are **original by design** — they are `[VERIFY]`-tagged only so a
CWI/SME can confirm they are **pedagogically sensible** (produce realistic, teachable pass/fail
outcomes) and are **NOT** a match to any real AWS Book of Specifications (BOS) table. Do not
"correct" these against a real code — the goal is plausibility, not accuracy to a real spec.

| # | Claim / number | Chapter(s) | Why it needs verifying (plausibility, not accuracy) | Source to confirm | Cleared? |
|---|-----------------|------------|-------------------------------------------------------|--------------------|----------|
| 1 | Face reinforcement / convexity limit — 3/16 in (0.188 in) maximum | `04-dimensional-measurement` (Example 2), `20-sample-spec-book` | Confirm this invented limit is a realistic order of magnitude for a groove/fillet reinforcement limit so worked examples teach correct calibration | CWI SME review for plausibility only — must NOT match any real AWS BOS value | No |
| 2 | Hi-Lo (misalignment) limit — 1/8 in (0.125 in) for the referenced joint | `04-dimensional-measurement`, `20-sample-spec-book` | Same plausibility gate — confirm the invented value produces a realistic accept/reject split in the sim exams | CWI SME review for plausibility only | No |
| 3 | Undercut depth limit — 1/32 in (0.031 in) for the referenced weld type | `04-dimensional-measurement` (also echoed as a drill distractor in `06-report-forms` Q8, "1/32 in maximum") | Confirm plausibility of this invented undercut depth limit | CWI SME review for plausibility only | No |
| 4 | Accumulated undercut length limit — 3 in per 12 in of weld | `04-dimensional-measurement` | Confirm this invented accumulated-length ratio is a realistic teaching value | CWI SME review for plausibility only | No |
| 5 | Accumulated porosity extent limit — 1-1/2 in per 12 in of weld length | `04-dimensional-measurement` | Confirm this invented ratio produces realistic pass/fail calibration in the porosity-scoring drills | CWI SME review for plausibility only | No |
| 6 | Porosity individual-diameter limit — 3/16 in maximum (used in `06-report-forms` Q20 at-limit drill) | `06-report-forms`, `20-sample-spec-book` | Confirm plausibility of the invented individual-pore-diameter limit and that the at-limit example (measured = limit) is pedagogically clear | CWI SME review for plausibility only | No |
| 7 | Porosity cluster definition — "two pores never constitute a cluster" (minimum pore count for cluster classification) | `06b-mixed-review-2` | Confirm the invented cluster-definition threshold is a plausible teaching convention, not presented as a universal spec rule | CWI SME review for plausibility only | No |
| 8 | Footnote-vs-main-table precedence rule (main-table limit vs. footnote applicability) | `06b-mixed-review-2` | This is this book's own invented spec-reading rule; confirm the teaching logic (most-restrictive / footnote-governs) is pedagogically sound and doesn't imply a false universal convention | CWI SME review for plausibility only | No |
| 9 | Reinforcement plausibility — invented worked-example dimension pairs and their accept/reject outcomes (e.g., 7/32 in measured vs. 3/16 in limit) | `04-dimensional-measurement`, `04b-mixed-review-1` | Confirm arithmetic and outcome framing reads as realistic, teachable inspection scenarios | CWI SME review for plausibility only | No |
| 10 | General "realistic replica" plausibility of invented specimen descriptions and their accept/reject calls across worked scenarios | `03-reading-replicas`, `04b-mixed-review-1`, `07-specimen-scenarios` | These specimen scenarios use original descriptions/measurements; confirm the disposition calls "feel" like realistic Part B inspection judgment calls, without implying any real BOS values | CWI SME review for plausibility only | No |

---

## How to clear an item

1. For **Section A** rows: look up the current AWS QC1 / CWI Candidate Handbook, an AWS-approved
   gauge manufacturer's spec sheet, or rely on direct CWI exam experience.
   - If the manuscript states a number/procedure that matches the confirmed value — mark
     Cleared = **Yes** and note the source and date.
   - If the manuscript is wrong — correct the chapter text, re-run the build
     (`python3 generate_book.py`), then mark Cleared = **Yes (corrected)**.
   - If the real value is not publicly available — reword the manuscript to a safe conceptual
     statement (no number), then mark Cleared = **Yes (reworded)**.
2. For **Section B** rows: do NOT check against any real AWS BOS. Confirm only that the invented
   value is pedagogically plausible and produces a sensible, teachable accept/reject outcome.
   Mark Cleared = **Yes (plausible)** or, if a value needs adjustment for teaching clarity,
   correct it in `20-sample-spec-book.md` and any chapter that echoes it, then mark
   Cleared = **Yes (corrected for plausibility)**.
3. Do not publish until every row in both sections reads Cleared = **Yes**, **Yes (corrected)**,
   **Yes (reworded)**, **Yes (plausible)**, or **Yes (corrected for plausibility)**.

_SME reviewer: please add your name, credential number, and review date when clearing items._

---

**Do NOT publish to KDP until every row above is cleared by a CWI/SME.**
