<!-- drafting-notes
Ch 12b: Calculation Bench II — stations 6-9 of Part 3's 9 tank-specific calculation-bench
stations. Covers: (6) settlement evaluation — least-squares cosine-curve (planar/rigid tilt) fit
plus out-of-plane/edge-settlement deviation, and the acceptance-criterion FORM for each (API 653
Annex B); (7) number of settlement measurement points (this book's own invented practice
point-count guideline, scaled to shell circumference with a floor); (8) impact-test exemption
(this book's own invented two-path decision flow — reference-table lookup vs. documented
tested-basis margin — plus TK-4402's own material-group tested-basis data); (9) existing tank
shell minimum thickness (the same t_min = 2.6DGH/(SE) relationship Chapter 12 Station 3 also
uses, here framed as an adequacy check against a course's current actual thickness rather than a
fill-height ceiling).

Every formula, decision flow, and acceptance FORM is taught in fully original wording — no API
653/650 text reproduced, no "shall be"/"shall not" language, no real curve, minimum-point-count
table, or settlement-acceptance table value reproduced anywhere. The least-squares cosine-curve
fit used in Station 6 is explicitly disclaimed in 19-practice-tank-file.md as ordinary
curve-fitting statistics, NOT API 653 Annex B's own worked settlement method. Station 7's
point-count guideline and Station 8's Practice AST Impact-Exemption Reference Table are this
book's own invented stand-ins, exactly like the Practice Shell-Course Examination Category Table
in Chapter 12. All "(Practice Tank File)" worked examples and drill items were copied verbatim,
value-for-value, from 19-practice-tank-file.md's end-of-file VALUES-INDEX comment before
drafting. A standalone Python script (Task 9 report) independently RECOMPUTED — from raw stem
inputs, using only the formulas stated in this chapter — every worked-example result and every
drill's keyed AND distractor numeric value (including the 8-point least-squares cosine fit's C,
A, B, R, phase, fitted values, and residuals), and cross-checked every Practice-Tank-File-sourced
number against the VALUES-INDEX; that audit is summarized in the Task 9 report, ending in an
explicit 0-mismatch result.

Real-fact [VERIFY] claims in this chapter beyond the calculation-category LOCATIONS already
covered by SME-PUNCHLIST.md row 10 (do not duplicate that row), and beyond the evaluation-trigger/
engineering-judgment-routing concept already covered by row 33 (Station 9's "what follows a
below-minimum finding" item references, not duplicates, row 33): Station 8's two-path impact-
test-exemption decision flow (a reference-table lookup path and a documented on-file
tested-basis-margin path, with formal testing becoming required only when neither path clears the
actual/intended condition) and the practice convention that a material group's governing course
for this evaluation is its thickest course are NEW claim families first appearing in this
calculation bench, consolidated into one new row, SME-PUNCHLIST.md row 42, per the house
instruction to append only genuinely new real-claim families rather than one row per tag. No
[VERIFY] tag sits on a Practice Tank File value, a Practice Settlement-Point-Count Guideline
value, a Practice AST Impact-Exemption Reference Table value, or any drill distractor — none of
those are real-code facts; they are this book's own invented, disclaimed stand-ins.

Conversions used throughout, matching 19-practice-tank-file.md: 1 in = 25.4 mm; 1 ft = 0.3048 m;
deg F to deg C = (F - 32) x 5/9. D = TK-4402's constant nominal shell diameter (75.00 ft /
22.8600 m = 900.00 in) throughout, matching Chapter 12.

35 drill Qs (stems-only), by station: Station 6 (settlement evaluation — cosine-curve fit +
out-of-plane/edge-settlement acceptance FORM) Q1-14; Station 7 (number of settlement measurement
points) Q15-20; Station 8 (impact-test exemption) Q21-28; Station 9 (existing tank shell minimum
thickness) Q29-35. Correct-answer sequence (generated programmatically, periodicity-checked
before drafting; options placed directly at their planned letter while drafting, per
convention):
A,D,B,D,C,B,B,A,B,B,D,A,A,C,C,D,C,B,A,D,D,A,D,C,A,C,D,A,C,A,C,A,B,C,B
Tally: A x10 (28.6%), B x8 (22.9%), C x9 (25.7%), D x8 (22.9%). Longest same-letter run = 2.
Offset-periodicity check (k=1..4): 14.7% / 27.3% / 31.3% / 19.4% — all under the 40% defect
threshold. Zero repeated 4-letter windows at any pair of positions. Full script output in the
Task 9 report. No API 653/650 text quoted or closely paraphrased anywhere. Comment stripped at
build.
-->

\newpage

# Chapter 12b · Calculation Bench II — Settlement, Points, Exemption & Minimum Thickness

The first five stations were mostly formula-driven arithmetic: identify the inputs, plug them in,
get a number out. This chapter's four stations lean more on **judgment layered on top of
arithmetic** — fitting a curve to real-world scatter and knowing which of two acceptance checks
actually governs, deciding how many survey points are enough, working a two-path exemption
decision flow, and reusing a familiar formula from a different angle. Knowing *which* check
applies, and *why*, is as much a tested skill here as the calculation itself.

## 12b.1 Station 6 — Settlement Evaluation (Cosine-Curve Fit & Out-of-Plane Deviation)

**what it is.** A tank's foundation rarely settles perfectly evenly. A settlement survey reads
each shell point's elevation relative to a fixed as-built benchmark, and this station teaches TWO
separate ways of looking at that data: a **planar/rigid-tilt** evaluation (does the WHOLE tank
lean uniformly, like a slightly tilted disk?) and a **local/out-of-plane (edge-settlement)**
evaluation (does any ONE point deviate from that overall uniform trend, beyond what a simple
tilt would explain?) [VERIFY the exact two-category framing against current code].

**the least-squares cosine-curve fit.** A uniform rigid tilt, plotted as elevation vs. bearing
around the shell, traces a smooth cosine wave. This station's own original curve-fitting method
(ordinary least squares — general statistics, not any single code's own worked settlement
procedure) fits that wave to the survey data:

> **y(θ) = C + A·cos θ + B·sin θ**, where **C = mean(y)**, **A = (2/n)·Σ(y·cos θ)**,
> **B = (2/n)·Σ(y·sin θ)**, fitted amplitude **R = √(A² + B²)**, and phase angle =
> **atan2(B, A)** (the bearing of greatest settlement on the FITTED curve)

for n survey points at bearings θ and measured elevations y. The fitted curve at each point's own
bearing represents that point's share of the tank-WIDE rigid-tilt trend. Each point's
**residual** (measured elevation minus fitted elevation) represents whatever settlement is left
over once the uniform tilt is subtracted out — the LOCAL, out-of-plane share.

**why residual, not raw measured elevation, isolates the local condition.** A raw measured
elevation mixes the tank-wide tilt together with any local deviation at that one point. Only the
residual — measured minus fitted — separates the local deviation from the smooth trend every
other point is also following.

**two SEPARATE acceptance checks, not one.** This station teaches the FORM of two distinct
acceptance checks (never a real reproduced acceptance table): a **rigid-tilt check** compares the
fitted amplitude, expressed as a ratio to tank diameter (R ÷ D, both in the same length unit),
against a stated allowable tilt ratio; a **local/out-of-plane check** compares the LARGEST |residual|
among all survey points against a stated allowable out-of-plane deviation. A tank can pass one
check while failing the other — they are not interchangeable, and neither substitutes for the
other.

**why it matters.** Treating a large local residual as "covered" simply because the tank's
overall tilt is small would miss exactly the kind of localized foundation problem — a soft spot,
a void, uneven fill — that an edge-settlement evaluation exists to catch.

**on the test.** Work the least-squares fit first (C, A, B, R, phase), then compute each point's
residual, THEN apply the two acceptance checks separately — never conflate a passing rigid-tilt
result with a passing local result, or vice versa.

**memory hook.** **Fitted curve = the tank-wide tilt. Residual = what's left over at each point
— the local story. Two separate checks: tilt ratio (R÷D) for the whole tank, largest |residual|
for any one point. Passing one says nothing about the other.**

### Worked Example 1 — The full least-squares cosine fit (Practice Tank File)

TK-4402's eight-point settlement survey, elevation vs. bearing (Practice Tank File, Section A.7):

| Bearing θ | 0° | 45° | 90° | 135° | 180° | 225° | 270° | 315° |
|---|---|---|---|---|---|---|---|---|
| Elevation y, in | −0.0100 | −0.1000 | −0.5200 | −0.3700 | −0.3900 | −0.3000 | −0.1500 | −0.0300 |

**C (mean elevation).** Σy = −1.8700 in; C = −1.8700 ÷ 8 = **−0.23375 in (−5.9372 mm)**.

**A coefficient.** Σ(y·cos θ) = (−0.0100)(1) + (−0.1000)(0.70711) + (−0.5200)(0) + (−0.3700)
(−0.70711) + (−0.3900)(−1) + (−0.3000)(−0.70711) + (−0.1500)(0) + (−0.0300)(0.70711) = 0.76184;
A = (2 ÷ 8) × 0.76184 = **0.19046 in**.

**B coefficient.** Σ(y·sin θ) = (−0.0100)(0) + (−0.1000)(0.70711) + (−0.5200)(1) + (−0.3700)
(0.70711) + (−0.3900)(0) + (−0.3000)(−0.70711) + (−0.1500)(−1) + (−0.0300)(−0.70711) = −0.46899;
B = (2 ÷ 8) × (−0.46899) = **−0.11725 in**.

**fitted amplitude R.** = √(0.19046² + (−0.11725)²) = √(0.036275 + 0.013748) = √0.050023 =
**0.22366 in (5.6809 mm)**.

**phase angle.** = atan2(−0.11725, 0.19046) = **328.38°** — the bearing where the FITTED curve
shows the greatest settlement, distinct from any single raw measured point.

### Worked Example 2 — Identifying the out-of-plane anchor point (Practice Tank File)

Using Worked Example 1's fit, the fitted value at each bearing is y(θ) = −0.23375 + 0.19046·cos θ
− 0.11725·sin θ. At **θ = 90°**: fitted = −0.23375 + 0.19046(0) − 0.11725(1) = **−0.3510 in**.

**residual at 90°.** = measured − fitted = −0.5200 − (−0.3510) = **−0.1690 in (−4.2926 mm)** — the
LARGEST |residual| of all eight points, and this appendix's deliberate out-of-plane/
edge-settlement anchor (Point 3).

### Worked Example 3 — Applying both acceptance-criterion FORMs (Practice Tank File)

Using Worked Example 1/2's results: R = 0.22366 in, D = 75.00 ft = 900.00 in, largest |residual|
= 0.1690 in.

**rigid-tilt check.** tilt ratio = R ÷ D = 0.22366 ÷ 900.00 = **0.0002485**. Against a stated
practice allowable tilt ratio of 0.0020 for this illustration: 0.0002485 is well within 0.0020 —
the rigid-tilt check **passes**.

**local/out-of-plane check.** Against a stated practice allowable out-of-plane deviation of
0.150 in for this illustration: 0.1690 in EXCEEDS 0.150 in — the local check at Point 3 **exceeds
the allowable**, flagging that point for further engineering evaluation.

**the contrast.** TK-4402 passes its whole-tank rigid-tilt check comfortably while simultaneously
failing its local out-of-plane check at one specific point — exactly the situation this station's
two-separate-checks teaching warns against conflating.

### Station 6 Drill — Settlement Evaluation

**Q1.** In this station's least-squares cosine-curve fit, y(θ) = C + A·cos θ + B·sin θ, what do
the FITTED curve and each point's RESIDUAL (measured − fitted) separately represent?

A. The fitted curve represents the tank's overall rigid-tilt trend; the residual is each
   point's own local deviation
B. The fitted curve represents a single point's own local settlement; the residual represents
   the tank-wide average
C. Both the fitted curve and the residual represent the identical quantity, just expressed in
   different units
D. The fitted curve represents the tank's original as-built elevation; the residual represents
   total settlement since construction

**Q2.** Per this station's teaching, what TWO separate evaluations does a settlement survey
support [VERIFY the exact two-category framing against current code]?

A. Foundation settlement and roof settlement, evaluated identically regardless of location
B. Corrosion-related settlement and mechanical settlement, evaluated as one combined figure
C. Settlement occurring during hydrotest only, versus settlement occurring afterward, as a
   timing split
D. A tank-wide rigid-tilt evaluation and a separate local out-of-plane/edge-settlement
   evaluation

**Q3.** TK-4402's 8-point settlement survey has a mean measured elevation, C, of what value
(Practice Tank File)?

A. −0.5200 in
B. −0.23375 in
C. −0.1690 in
D. 0.22366 in

**Q4.** What is TK-4402's fitted amplitude, R, from its least-squares cosine fit (Practice Tank
File)?

A. −0.23375 in
B. 0.19046 in
C. −0.11725 in
D. 0.22366 in

**Q5.** Which point in TK-4402's settlement survey shows the largest |residual| (Practice Tank
File)?

A. Point 1 (0°), residual +0.0333 in
B. Point 5 (180°), residual +0.0342 in
C. Point 3 (90°), residual −0.1690 in
D. Point 6 (225°), residual −0.0145 in

**Q6.** What is the residual at TK-4402's Point 1 (0° bearing), Practice Tank File?

A. +0.0342 in
B. +0.0333 in
C. +0.0813 in
D. +0.0820 in

**Q7.** What is the FITTED elevation value at TK-4402's 90° bearing, Practice Tank File?

A. −0.5200 in
B. −0.3510 in
C. −0.3900 in
D. −0.4513 in

**Q8.** TK-4402's Point 3 (90°) shows a large negative residual, meaning it measured
considerably more negative (more settled) than the fitted curve predicts for that bearing. What
does this indicate?

A. Point 3 has settled meaningfully more than the tank's overall trend predicts — a local
   condition
B. Point 3 has settled meaningfully less than the tank's overall trend predicts — the opposite
   deviation
C. This pattern indicates a measurement instrument error, not a genuine settlement condition at
   all
D. This pattern indicates the fitted curve itself is invalid and must be recomputed from
   scratch

**Q9.** TK-4402's Point 6 (225°) measured −0.3000 in, with a fitted value of −0.2855 in at that
bearing (Practice Tank File). What is the residual at Point 6?

A. −0.5855 in
B. −0.0145 in
C. +0.0145 in
D. −0.2855 in

**Q10.** Using this station's local/out-of-plane acceptance-criterion FORM, suppose a practice
problem states an allowable out-of-plane deviation of 0.150 in. Comparing TK-4402's Point 3
residual (magnitude 0.1690 in, Practice Tank File) against that stated allowable, what is the
result?

A. 0.1690 in is well within the 0.150 in allowable — no further evaluation is needed
B. 0.1690 in exceeds the 0.150 in allowable — flagged for further engineering evaluation
C. The comparison is invalid; a residual can never be compared against a stated allowable
D. 0.150 in exceeds 0.1690 in instead, so the tank fails outright on this comparison

**Q11.** Using this station's rigid-tilt acceptance-criterion FORM (tilt ratio = R ÷ D, both in
the same length unit), TK-4402's R = 0.22366 in and D = 75.00 ft = 900.00 in (Practice Tank
File). Against a stated allowable tilt ratio of 0.0020, what is TK-4402's actual tilt ratio, and
does it pass?

A. R ÷ D = 0.2485 — exceeds the allowable; the rigid-tilt check fails
B. R ÷ D = 2.4850 — exceeds the allowable; the rigid-tilt check fails
C. R ÷ D cannot be computed, because R and D use different original length units
D. R ÷ D = 0.0002485 — well within the 0.0020 allowable; the rigid-tilt check passes

**Q12.** TK-4402's rigid-tilt check (Q11) passes comfortably, while its out-of-plane check at
Point 3 (Q10) exceeds the stated allowable. What does this contrast illustrate?

A. A tank can pass rigid-tilt while failing a local out-of-plane check — the two are separate
   checks
B. The two forms always agree — a genuine disagreement between them signals a data error
C. Only the rigid-tilt check matters in practice; the out-of-plane check is purely informational
D. Only the out-of-plane check matters in practice; the rigid-tilt check is purely informational

**Q13.** Why does this station's local/out-of-plane check use each point's RESIDUAL (measured
minus fitted), rather than that point's raw measured elevation alone?

A. Raw elevation always mixes tank-wide tilt with local deviation; the residual isolates the
   local part alone
B. Raw measured elevation is always a positive number, making a direct comparison impossible
C. The residual is always larger in magnitude than the raw measured elevation, so it is a more
   conservative figure to check
D. There is no real difference; either quantity produces an identical local-check result

**Q14.** What does TK-4402's fitted-curve phase angle of 328.38° represent (Practice Tank File)?

A. 90°, matching Point 3's own bearing on the raw survey exactly
B. 0°, matching Point 1's bearing on the raw survey instead
C. The fitted rigid-tilt curve's own bearing of greatest settlement
D. 180°, matching Point 5's bearing on the raw survey instead

### Station 6 Answer key

**Q1: A** The fitted curve is the tank-wide rigid-tilt trend; each residual is that point's own
local, out-of-plane deviation from the trend.
**Q2: D** A tank-wide planar/rigid-tilt evaluation and a local out-of-plane/edge-settlement
evaluation are the two separate checks this station teaches [VERIFY].
**Q3: B** C = mean(y) = −0.23375 in (−5.9372 mm). Wrong paths: A = the single largest raw reading was reported, mislabeled as the mean; C = the largest residual was reported, mislabeled as the mean; D = the fitted amplitude R was reported, mislabeled as the mean.
**Q4: D** R = √(A² + B²) = √(0.19046² + (−0.11725)²) = 0.22366 in (5.6809 mm). Wrong paths: A = the mean elevation, C, was reported, mislabeled as R; B = the A coefficient alone was reported, mislabeled as R; C = the B coefficient alone was reported, mislabeled as R, with its sign uncorrected.
**Q5: C** Point 3 (90°) shows the largest |residual|, −0.1690 in — this appendix's deliberate
out-of-plane anchor.
**Q6: B** residual at 0° = −0.0100 − (−0.0433) = +0.0333 in. Wrong paths: A = Point 5's (180°) residual (+0.0342 in) was mistakenly reported instead of Point 1's own; C = Point 4's (135°) residual (+0.0813 in) was mistakenly reported instead of Point 1's own; D = Point 2's residual (a different bearing) was reported instead.
**Q7: B** fitted(90°) = −0.23375 + 0.19046(0) − 0.11725(1) = −0.3510 in. Wrong paths: A = the raw measured elevation was reported, mislabeled as the fitted value; C = Point 5's (180°) raw measured elevation (−0.3900 in) was mistakenly reported instead of Point 3's fitted value; D = Point 4's (135°) fitted value was reported instead of Point 3's.
**Q8: A** A large negative residual means this point settled meaningfully more than the fitted
tank-wide trend predicts — a candidate localized/out-of-plane condition.
**Q9: B** residual = −0.3000 − (−0.2855) = −0.0145 in. Wrong paths: A = the two values were added instead of subtracted; C = the subtraction was performed in the wrong order (fitted minus measured), flipping the sign; D = the fitted value alone was reported, mislabeled as the residual.
**Q10: B** 0.1690 in exceeds the stated 0.150 in allowable, so Point 3 would be flagged for
further engineering evaluation under this form.
**Q11: D** R ÷ D = 0.22366 ÷ 900.00 = 0.0002485, well within the stated 0.0020 allowable — the
rigid-tilt check passes. Wrong paths: A = a decimal-place error inflated the correct ratio by roughly 1,000×; B = a further decimal-place error inflated it again; C = R and D were in fact both converted to inches (900.00 in) before dividing, so the comparison is entirely valid.
**Q12: A** A tank can pass its whole-tank rigid-tilt check while still failing a local
out-of-plane check at one point — the two forms are separate, not interchangeable.
**Q13: A** Raw measured elevation mixes the tank-wide tilt with any local deviation; only the
residual isolates the local component alone.
**Q14: C** 328.38° is the bearing where the FITTED curve shows the greatest settlement — a
property of the whole-tank trend, not any single raw measured point.

\newpage

## 12b.2 Station 7 — Number of Settlement Measurement Points

**what it is.** A settlement survey's usefulness depends on having enough points spaced around
the shell to characterize how elevation actually varies from location to location. This book's
own invented **Practice Settlement-Point-Count Guideline** (not a real API 653 Annex B
minimum-point-count provision) stands in for the real determination:

> Choose a point count so that adjacent points are spaced no more than about **32 ft (9.8 m)**
> apart around the shell circumference, rounding the raw result UP to the next EVEN number, with
> **8 points as an absolute practice floor** regardless of tank size.

> This 32 ft spacing target, even-number rounding rule, and 8-point floor are this book's own
> invented teaching tool — not a real API 653 Annex B minimum-point-count provision. These values
> were chosen for arithmetic practice only; do not carry them onto a real exam or a real tank.

**why point count scales with circumference.** A larger-circumference shell needs more points
spaced around it to achieve the SAME point-to-point resolution a smaller tank gets with fewer
points — otherwise a survey on a large tank could miss a localized condition that falls between
two widely-spaced points.

**why the floor exists even on a small tank.** Too few points — even on a very small tank —
cannot reliably separate a genuine tank-wide rigid-tilt trend (Station 6) from a purely local
anomaly; a minimum point count is needed just to define both quantities at all.

**why it matters.** A sparse survey risks placing its points on either side of a localized
anomaly, missing the very deviation an out-of-plane/edge-settlement check (Station 6) exists to
catch.

**on the test.** Compute the circumference from the tank's diameter, divide by the spacing
target, round UP to the next EVEN integer, then compare that result against the 8-point floor —
whichever is LARGER governs.

**memory hook.** **Bigger circumference needs more points — divide by the spacing target, round
UP to the next even number, then check against the 8-point floor. The floor always wins if the
raw calculation falls below it.**

### Worked Example 1 — TK-4402 confirms its own actual point count (Practice Tank File)

TK-4402's circumference = π × D = π × 75.00 ft = **235.6 ft (71.8 m)** (Practice Tank File,
Section A.1).

**guideline calculation.** 235.6 ÷ 32 = 7.3625 → rounded UP to the next even number = **8**.

**confirmation.** TK-4402's actual settlement survey uses exactly **8 points at 45° bearing
spacing** (Practice Tank File, Section A.7) — the guideline's result matches the tank's own
as-surveyed count.

### Worked Example 2 — A larger invented tank

An invented tank has D = 150.00 ft (45.72 m). Circumference = π × 150.00 = **471.24 ft
(143.6 m)**.

**guideline calculation.** 471.24 ÷ 32 = 14.7263 → rounded UP to the next even number = **16**.

### Worked Example 3 — A smaller invented tank, where the floor overrides

An invented tank has D = 30.00 ft (9.144 m). Circumference = π × 30.00 = **94.25 ft (28.73 m)**.

**guideline calculation.** 94.25 ÷ 32 = 2.9452 → rounded UP to the next even number = 4.

**applying the floor.** 4 is below this guideline's 8-point absolute floor, so the floor
overrides: this tank's suggested point count is **8**, not 4.

### Station 7 Drill — Number of Settlement Measurement Points

**Q15.** Per this station's teaching, why does the suggested settlement-point count generally
scale with a tank's shell circumference (or diameter)?

A. Point count is fixed by code at exactly 8 points, regardless of tank size
B. Point count depends on the tank's shell height instead, not its diameter
C. A larger shell circumference needs more points for the same point-to-point resolution
D. Point count decreases as circumference increases, to keep total survey time constant

**Q16.** How many points does TK-4402's actual settlement survey use, and at what bearing
spacing (Practice Tank File)?

A. 4 points, spaced at 90°
B. 12 points, spaced at 30°
C. 16 points, spaced at 22.5°
D. 8 points, spaced at 45°

**Q17.** Applying the Practice Settlement-Point-Count Guideline to an invented tank with D =
150.00 ft (circumference = π × 150.00 = 471.24 ft), spacing target 32 ft, rounded up to the next
even number — how many points does the guideline suggest?

A. 14
B. 15
C. 16
D. 8

**Q18.** Applying the same guideline to a small invented tank with D = 30.00 ft (circumference =
π × 30.00 = 94.25 ft), spacing target 32 ft — the raw calculation suggests 4 points, rounded up
to the next even number. What point count does the guideline actually call for, and why?

A. 4 points — the raw calculation alone governs, with no floor applied at any tank size
B. 8 points — the practice floor overrides the raw 4-point calculation, regardless of tank size
C. 2 points — half of the raw calculation, with no floor considered
D. 16 points — double the raw calculation, with no floor considered

**Q19.** Why does this guideline set an absolute floor of 8 points, even for a very small tank?

A. Too few points can't separate a genuine rigid-tilt trend from a local anomaly, even on a
   small tank
B. Fewer than 8 points would make the least-squares cosine-curve math mathematically undefined
   at any tank size
C. The floor exists purely as a labor-cost minimum for the surveying crew, unrelated to the
   resulting data's reliability
D. The floor applies to tanks built before a specific year, not to newer construction

**Q20.** What is the practical risk of surveying a tank with too few settlement points?

A. A sparse survey tends to overstate settlement at each point, regardless of anomaly location
B. A sparse survey has no effect on the reliability of the out-of-plane check at any point
C. A sparse survey affects the rigid-tilt fit far more than the local out-of-plane check
D. A sparse survey could miss a localized anomaly like Point 3, between two widely-spaced
   points

### Station 7 Answer key

**Q15: C** A larger circumference needs more points spaced around it to keep the same
point-to-point resolution a smaller tank achieves with fewer points.
**Q16: D** TK-4402 uses 8 points at 45° bearing spacing (Practice Tank File).
**Q17: C** 471.24 ÷ 32 = 14.7263, rounded UP to the next EVEN number = 16. Wrong paths: A = the raw result was rounded up to the next integer without enforcing the even-number rule; B = the raw result was rounded to the nearest integer instead of up to the next even number; D = the 8-point floor was mistakenly applied even though the raw calculation exceeds it.
**Q18: B** The raw calculation (4) falls below the 8-point floor, so the floor governs.
**Q19: A** Even a small tank needs enough points to reliably separate the whole-tank rigid-tilt
trend from a local anomaly.
**Q20: D** Too few points risk missing a localized anomaly by placing survey points on either
side of it — exactly the deviation an out-of-plane check is meant to catch.

\newpage

## 12b.3 Station 8 — Impact-Test Exemption

**what it is.** Not every shell course needs formal impact (Charpy V-notch) testing to confirm it
will behave in a ductile — not brittle — manner at its actual or intended minimum design metal
temperature (MDMT) [VERIFY the exact exemption-determination scope against current code].
Per this station's own invented decision flow, TWO general paths can independently support
exemption:

**path 1 — a reference-table lookup.** This station's own invented **PressurePass Practice AST
Impact-Exemption Reference Table** stands in for the real determination:

| Practice Class | Governing thickness | Reference temperature |
|---|---|---|
| PAE-1 | ≤ 0.375 in (9.5 mm) | −20 °F (−28.9 °C) |
| PAE-1 | 0.375–0.750 in (9.5–19.0 mm) | 0 °F (−17.8 °C) |
| PAE-2 | ≤ 0.375 in (9.5 mm) | −40 °F (−40.0 °C) |
| PAE-2 | 0.375–0.750 in (9.5–19.0 mm) | −15 °F (−26.1 °C) |

> This table is this book's own invented teaching tool — not a real API 653 impact-test-exemption
> curve or material-group assignment. Its class names and four temperature values were chosen for
> decision-flow practice only; do not carry any value on this table onto a real exam or a real
> tank.

Match the material's Practice Class and governing thickness to the table. If the actual/intended
MDMT is **at or warmer than** the resulting reference temperature, the table alone supports
exemption.

**path 2 — a documented tested basis.** Independent of the table, a **documented on-file impact
test result**, showing the material was actually tested down to a colder temperature that
adequately margins the stamped/intended MDMT, can ALSO support exemption — even where the
reference-table lookup alone would not clear the course [VERIFY row 42].

**when formal testing becomes required.** Per this station's decision flow, formal impact
testing generally becomes required only when **NEITHER** path — the table lookup NOR a documented
tested-basis margin — supports the course's actual/intended MDMT [VERIFY row 42].

**the governing course within a material group.** Per this book's own convention (matching TK-4402's own appendix data), a material group's impact-test-exemption evaluation is anchored to
that group's THICKEST course, treated as the more limiting case [VERIFY the exact
governing-thickness rationale against current code; SME-PUNCHLIST row 42].

**why it matters to an in-service inspector.** The original exemption determination was made at
design/fabrication time — but a repair, alteration, or rerate review can change the governing
thickness or the intended minimum operating temperature, and the inspector needs to recognize
whether such a change could push a course outside the basis its original exemption or tested
margin relied on.

**on the test.** Work the reference-table lookup first (class + thickness → reference
temperature), compare it to the stated MDMT, and only reach for a documented tested-basis margin
if the table alone does not clear the course.

**memory hook.** **Class and thickness pick the table's reference temperature. Colder than that
isn't automatically disqualifying — a documented tested margin is the second path in. Neither
path clearing means testing is required. The group's THICKEST course is the governing case.**

### Worked Example 1 — The reference table clears a course on its own

An invented shell course is Practice Class PAE-1, governing thickness 0.300 in (in the table's
≤ 0.375 in band), intended MDMT = −10 °F (−23.3 °C).

**table lookup.** PAE-1, ≤ 0.375 in band → reference temperature = **−20 °F (−28.9 °C)**.

**compare to intended MDMT.** −10 °F is **warmer** than the table's −20 °F reference temperature,
so the table alone **supports exemption** — no further path is needed.

### Worked Example 2 — The table doesn't apply here; TK-4402's own documented tested basis governs (Practice Tank File)

TK-4402's Material A group (PT-A283C-style, courses 1–4) has a stamped/design MDMT of 10 °F
(−12.2 °C) and an on-file impact-test basis of −5 °F (−20.6 °C) (Practice Tank File, Section
A.8). The group's governing course is course 1, its thickest at 0.5000 in (12.700 mm).

**the tested-basis margin.** margin = stamped MDMT − tested basis = 10 − (−5) = **15 °F
(8.3 °C)**. TK-4402's Material B group (PT-A573-70-style, courses 5–8, governing course 5 at
0.3130 in / 7.950 mm) carries the identical **15 °F (8.3 °C)** margin pattern, from a stamped
MDMT of 0 °F and a tested basis of −15 °F.

**conclusion.** This documented, adequately margined on-file tested basis is direct evidence
supporting operation at each group's stamped MDMT, independent of any reference-table lookup.

### Worked Example 3 — Neither path clears the course; testing is required

An invented shell course is Practice Class PAE-2, governing thickness 0.600 in (in the table's
0.375–0.750 in band), intended MDMT = −40 °F (−40.0 °C).

**table lookup.** PAE-2, 0.375–0.750 in band → reference temperature = **−15 °F (−26.1 °C)**.
−40 °F is colder than −15 °F, so the table alone does **not** clear this course.

**tested-basis check.** This course's only on-file impact-test record shows testing down to only
−20 °F (−28.9 °C) — still warmer than the −40 °F intended MDMT, so this record does **not**
provide adequate margin either.

**conclusion.** Neither path supports operating at −40 °F, so formal impact testing is required.

### Station 8 Drill — Impact-Test Exemption

**Q21.** Per this station's decision flow, what TWO paths can independently support impact-test
exemption?

A. Only a reference-table lookup can ever support exemption, with no other path available
B. Only a documented tested-basis margin can ever support exemption, with no other path
   available
C. Exemption requires BOTH paths to agree together; either path alone is always insufficient
D. A reference-table lookup or a documented tested-basis margin can each independently clear a
   course

**Q22.** An invented shell course is Practice Class PAE-1, governing thickness 0.300 in (the ≤
0.375 in band), intended MDMT = −10 °F. Per the Practice AST Impact-Exemption Reference Table,
does the table alone support exemption?

A. Yes — the −10 °F intended MDMT is warmer than the table's −20 °F reference temperature
B. No — −10 °F is colder than the table's −20 °F reference temperature for this class
C. The table is inconclusive here without a documented tested-basis record on file
D. Yes, but only because the course's governing thickness happens to exceed 0.375 in

**Q23.** TK-4402's Material A group carries a stamped/design MDMT of 10 °F and an on-file
impact-test basis of −5 °F (Practice Tank File). What documented margin exists between the
tested temperature and the stamped MDMT?

A. 5 °F
B. −5 °F
C. 10 °F
D. 15 °F

**Q24.** TK-4402's Material B group carries a stamped/design MDMT of 0 °F and an on-file
impact-test basis of −15 °F (Practice Tank File). What documented margin exists?

A. 0 °F
B. −15 °F
C. 15 °F
D. 30 °F

**Q25.** Which course governs TK-4402's Material A group's impact-test-exemption evaluation, and
why (Practice Tank File)?

A. Course 1 — the group's thickest course at 0.5000 in, this appendix's stated governing basis
B. Course 4 — the group's thinnest course
C. Course 2 — the group's second course, chosen arbitrarily
D. All four courses equally, since impact-test exemption does not depend on thickness

**Q26.** An invented shell course is Practice Class PAE-2, governing thickness 0.600 in (the
0.375–0.750 in band, table reference temperature −15 °F), intended MDMT = −40 °F. Its only
on-file impact-test record shows testing down to −20 °F. Does either path support exemption?

A. Yes — the table alone clears it at this course's stated governing thickness
B. Yes, the on-file tested record alone clears it at this intended MDMT
C. No — the table and tested record are both warmer than −40 °F; testing is required
D. The scenario is inconclusive without further data beyond what's stated

**Q27.** Why can a documented tested-basis margin support exemption even where a reference-table
lookup alone would not clear a course?

A. It cannot; the reference-table lookup is the sole valid basis, with no alternative path
B. Because a tested-basis record overrides the reference table regardless of margin adequacy
C. Because the reference table applies to courses built after a specific year, not older ones
D. A documented, margined test result is direct evidence of ductile behavior at a colder
   temperature

**Q28.** TK-4402's appendix anchors each material group's impact-test-exemption evaluation to
that group's THICKEST course, not its thinnest (Practice Tank File). What is the practical reason
for anchoring the evaluation there [VERIFY the exact governing-thickness rationale against
current code]?

A. Thicker sections are always treated as more limiting for brittle fracture
B. Thinner sections are more limiting instead, so this convention is actually backwards
C. The choice of governing course has no real engineering basis; it is simply arbitrary
D. The governing course is simply whichever course happened to be inspected most recently

### Station 8 Answer key

**Q21: D** A reference-table lookup (Path 1) and a documented tested-basis margin (Path 2) can
each independently support exemption.
**Q22: A** −10 °F is warmer than the table's −20 °F reference temperature for PAE-1 at this
thickness, so the table alone supports exemption.
**Q23: D** 10 − (−5) = 15 °F (8.3 °C) of margin. Wrong paths: A = the two temperatures' magnitudes were subtracted in the wrong direction/sign, giving too small a result; B = the tested temperature's magnitude was reported alone, with no reference to the stamped MDMT; C = the stamped MDMT's magnitude was reported alone, with no reference to the tested temperature.
**Q24: C** 0 − (−15) = 15 °F (8.3 °C) of margin. Wrong paths: A = the stamped MDMT's magnitude was reported alone, with no reference to the tested temperature; B = the tested temperature's magnitude was reported alone, with no reference to the stamped MDMT; D = the two temperatures' magnitudes were added instead of subtracted.
**Q25: A** Course 1, the group's thickest at 0.5000 in, is this appendix's stated governing
course for Material A's evaluation.
**Q26: C** Both the table (−15 °F) and the tested record (−20 °F) are warmer than the −40 °F
intended MDMT, so neither path clears this course — testing is required.
**Q27: D** A documented, adequately margined tested result is direct physical evidence,
independent of the reference table's more generic lookup.
**Q28: A** Anchoring the evaluation to the thickest course treats the more limiting section as
the governing case — the conservative choice [VERIFY].

\newpage

## 12b.4 Station 9 — Existing Tank Shell Minimum Thickness

**what it is.** Every shell course has an **existing-shell minimum thickness, t\_min** — the bare
structural floor its own design basis (S, E) and its current design liquid height (D, G, H)
require today. This is the SAME relationship Chapter 12 Station 3 uses to find a maximum fill
height, run here from the opposite framing: rather than asking "how high can this course's
CURRENT thickness support the liquid," this station asks "does this course's CURRENT thickness
still clear its own computed floor?"

> **t\_min = 2.6 · D · G · H ÷ (S · E)**

where D = the tank's constant nominal shell diameter, G = specific gravity, H = the design liquid
height above that course's own base, S = allowable stress, and E = joint efficiency (Station 2).

**t\_min is not the course's nominal (as-built) thickness.** A course's nominal thickness reflects
what was originally installed; t\_min is a computed floor based on the course's DESIGN BASIS and
CURRENT design liquid level — a value to compare actual thickness against, not a construction
record.

**adequacy.** A course is adequate wherever its LATEST actual reading is at or above its own
t\_min. Where the latest actual reading falls BELOW t\_min, the finding is not routine — it routes
to engineering evaluation rather than a standard continued-service sign-off [VERIFY the exact
required-action provision against current code; SME-PUNCHLIST row 33].

**why it matters.** Every one of TK-4402's eight courses currently clears its own t\_min at 2026
readings (this appendix's realistic, not contrived, outcome) — but the SAME formula, run on a
course whose actual thickness has fallen further, can just as easily show the opposite result,
and recognizing that case is exactly what this station drills.

**on the test.** Confirm which diameter (constant nominal, never a radius), which E, and which H
(above THIS course's own base) apply before substituting — the identical common-error paths
Station 3 warns against apply here too.

**memory hook.** **t\_min is a computed floor from design basis and current design liquid level —
not a construction record. Compare the LATEST actual reading against it: at or above is
adequate; below routes straight to engineering evaluation.**

### Worked Example 1 — Course 1's adequacy check (Practice Tank File)

TK-4402 shell course 1: D = 75.00 ft, G = 0.87, H above this course's own base = 46.00 ft, S =
21,600 psi, E = 1.00, latest (2026) actual reading = 0.4500 in.

**t\_min.** = 2.6 × 75.00 × 0.87 × 46.00 ÷ (21,600 × 1.00) = 7,803.90 ÷ 21,600 = **0.36129 in
(9.1768 mm)**.

**adequacy.** 0.4500 in ≥ 0.36129 in → **adequate**, with a 0.08871 in (2.2532 mm) margin.

### Worked Example 2 — Course 5's adequacy check (Practice Tank File)

TK-4402 shell course 5: D = 75.00 ft, G = 0.87, H above this course's own base = 22.00 ft, S =
23,300 psi, E = 0.88, latest (2026) actual reading = 0.2810 in.

**t\_min.** = 2.6 × 75.00 × 0.87 × 22.00 ÷ (23,300 × 0.88) = 3,732.30 ÷ 20,504 = **0.18203 in
(4.6235 mm)**.

**adequacy.** 0.2810 in ≥ 0.18203 in → **adequate**, with a 0.09897 in (2.5138 mm) margin.

### Worked Example 3 — An invented course that FAILS its own adequacy check

An invented shell course: D = 75.00 ft, G = 0.87, H above this course's own base = 20.00 ft, S =
20,000 psi, E = 0.70, latest actual reading = 0.14 in (3.556 mm).

**t\_min.** = 2.6 × 75.00 × 0.87 × 20.00 ÷ (20,000 × 0.70) = 3,393.00 ÷ 14,000 = **0.24236 in
(6.1559 mm)**.

**adequacy.** 0.14 in < 0.24236 in → **NOT adequate** — this course's latest reading has fallen
below its own computed floor, routing this finding to engineering evaluation rather than a
routine continued-service determination.

### Station 9 Drill — Existing Tank Shell Minimum Thickness

**Q29.** What does "existing tank shell minimum thickness," t\_min, represent, as distinct from a
course's nominal (as-built) or latest actual thickness?

A. The course's original as-built thickness, unchanged since the day it was constructed
B. The course's latest field-measured thickness alone, regardless of its own design basis
C. The computed floor a course's own design basis and current liquid level require today
D. A fixed value stamped once on the nameplate at construction, never recalculated again

**Q30.** TK-4402 shell course 1: D = 75.00 ft, G = 0.87, H = 46.00 ft above this course's own
base, S = 21,600 psi, E = 1.00 (Practice Tank File). What is its t\_min, and is its latest (2026)
actual reading of 0.4500 in adequate?

A. t\_min = 0.36129 in; 0.4500 in ≥ 0.36129 in — adequate, with a 0.08871 in margin
B. t\_min = 0.5000 in — the course's nominal (as-built) thickness, mistakenly used in place of the computed floor
C. t\_min = 0.4500 in — the actual reading itself, mislabeled as the required minimum
D. t\_min = 0.36129 in; 0.4500 in < 0.36129 in — NOT adequate

**Q31.** TK-4402 shell course 5: D = 75.00 ft, G = 0.87, H = 22.00 ft above this course's own
base, S = 23,300 psi, E = 0.88 (Practice Tank File). What is its t\_min, and is its latest (2026)
actual reading of 0.2810 in adequate?

A. t\_min = 0.18203 in; 0.2810 in < 0.18203 in — NOT adequate
B. t\_min = 0.15959 in — this is course 6's figure, a different course
C. t\_min = 0.18203 in; 0.2810 in ≥ 0.18203 in — adequate, with a 0.09897 in margin
D. t\_min = 0.2810 in — the actual reading itself, mislabeled as the required minimum

**Q32.** TK-4402 shell course 7: D = 75.00 ft, G = 0.87, H = 10.00 ft above this course's own
base, S = 23,300 psi, E = 0.73 (Practice Tank File). What is its t\_min?

A. 0.09974 in
B. 0.18203 in
C. 0.15959 in
D. 0.11464 in

**Q33.** TK-4402 shell course 3: D = 75.00 ft, G = 0.87, H = 34.00 ft above this course's own
base, S = 21,600 psi, E = 0.88 (Practice Tank File). What is its t\_min?

A. 0.31417 in
B. 0.30346 in
C. 0.36129 in
D. 0.34881 in

**Q34.** An invented shell course: D = 75.00 ft, G = 0.87, H = 20.00 ft above this course's own
base, S = 20,000 psi, E = 0.70, latest actual reading = 0.14 in. What is its t\_min, and is the
0.14 in reading adequate?

A. t\_min = 0.24236 in; the actual 0.14 in reading is ABOVE t\_min — adequate
B. t\_min = 0.14 in (the actual reading itself, mislabeled as the required minimum)
C. t\_min = 0.24236 in; 0.14 in is BELOW t\_min — NOT adequate, evaluation required
D. t\_min = 0.27857 in, computed with the specific gravity G omitted (used as 1.00) from the numerator

**Q35.** Per this station's teaching, what generally follows when a course's latest actual
thickness is found BELOW its computed t\_min [VERIFY the exact required-action provision against
current code]?

A. No action is required until the next scheduled inspection interval
B. The finding routes to engineering evaluation rather than a routine continued-service sign-off
C. The course is automatically re-rated to a lower fill height, with no further review required
D. The reading is treated as a probable instrument error and re-measured only if convenient

### Station 9 Answer key

**Q29: C** t\_min is a computed floor from design basis and current design liquid level, not a
construction record.
**Q30: A** t\_min = 2.6 × 75.00 × 0.87 × 46.00 ÷ (21,600 × 1.00) = 0.36129 in (9.1768 mm); 0.4500 in ≥ 0.36129 in — adequate. Wrong paths: B = the course's nominal (as-built) thickness (0.5000 in) was mistakenly used in place of the computed t\_min floor; C = the actual reading was reported alone, mislabeled as t\_min; D = the correct t\_min figure was reported but paired with the wrong (NOT adequate) verdict.
**Q31: C** t\_min = 2.6 × 75.00 × 0.87 × 22.00 ÷ (23,300 × 0.88) = 0.18203 in (4.6235 mm); 0.2810 in ≥ 0.18203 in — adequate. Wrong paths: A = the correct t\_min figure was reported but paired with the wrong (NOT adequate) verdict; B = course 6's t\_min was reported instead of course 5's; D = the actual reading was reported alone, mislabeled as t\_min.
**Q32: A** t\_min = 2.6 × 75.00 × 0.87 × 10.00 ÷ (23,300 × 0.73) = 0.09974 in (2.5334 mm). Wrong paths: B = course 5's t\_min (0.18203 in) was mistakenly reported instead of course 7's own, a different course entirely; C = course 6's t\_min (0.15959 in) was mistakenly reported instead of course 7's own, a different course entirely; D = the specific gravity G was omitted from the denominator entirely.
**Q33: B** t\_min = 2.6 × 75.00 × 0.87 × 34.00 ÷ (21,600 × 0.88) = 0.30346 in (7.7078 mm). Wrong paths: A = course 2's t\_min (0.31417 in) was mistakenly reported instead of course 3's own, a different course entirely; C = course 1's t\_min (0.36129 in) was mistakenly reported instead of course 3's own, a different course entirely; D = the specific gravity G was omitted from the denominator entirely.
**Q34: C** t\_min = 2.6 × 75.00 × 0.87 × 20.00 ÷ (20,000 × 0.70) = 0.24236 in (6.1559 mm); 0.14 in < 0.24236 in — NOT adequate. Wrong paths: A = the correct t\_min figure was reported but paired with the wrong (adequate) verdict; B = the actual reading was reported alone, mislabeled as t\_min; D = the specific gravity G was mistakenly omitted (used as 1.00 instead of the stated 0.87), producing a larger, incorrect t\_min.
**Q35: B** A below-minimum finding routes to engineering evaluation rather than a routine
continued-service sign-off [VERIFY].
