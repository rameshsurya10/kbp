<!-- drafting-notes
Ch 6: Report Forms — filling an inspection report and making the accept/reject call.
All original content — report layout, field names, and weld-map conventions are invented
originals; no AWS official form wording is reproduced or closely paraphrased.
Any reference to official form requirements or Part B scoring is tagged [VERIFY].
Entry-error examples use invented measurements cross-referenced to the WeldPass Sample
Specification (20-sample-spec-book.md).
25 drill Qs, correct-answer spread:
Q1:C, Q2:D, Q3:A, Q4:B, Q5:D, Q6:A, Q7:C, Q8:B, Q9:D, Q10:A,
Q11:B, Q12:C, Q13:D, Q14:A, Q15:B, Q16:D, Q17:C, Q18:A, Q19:B, Q20:D,
Q21:C, Q22:A, Q23:D, Q24:B, Q25:C
Spread: A×6(Q3,Q6,Q10,Q14,Q18,Q22), B×6(Q4,Q8,Q12,Q15,Q19,Q24), C×6(Q1,Q7,Q11,Q17,Q21,Q25), D×7(Q2,Q5,Q9,Q13,Q16,Q20,Q23) — total 25 ✓
Max single letter: D at 7 (28%) — within the <40% rule.
[VERIFY] tags: exact official Part B form field names, Part B scoring rules, weld map conventions if mandated.
Comment stripped at build.
-->

\newpage

# Chapter 6 · Report Forms — Recording the Measurement and Making the Call

Measuring accurately is necessary. Recording accurately is equally necessary. In Part B, a
correct gauge reading written in the wrong field — or a call left blank — is a wrong answer.
This chapter covers the inspection report form from top to bottom: what each field captures,
how to plot indications on a weld map, how to apply the accept/reject decision logic, and the
four most common entry errors that cost candidates points.

The report form used in this chapter is an ORIGINAL WeldPass layout — a teaching tool
designed to mirror the purpose and structure of an inspection form without reproducing any
official exam form wording [VERIFY exact fields required on the Part B exam form].

## 6.1 Fields of an Original Inspection Report Layout

**what it is.** The WeldPass Original Inspection Report (WOIR) contains seven field groups.
Every field serves a specific purpose; blank fields create ambiguity about what was measured
or decided.

**WeldPass Original Inspection Report — field groups:**

| Field group | Contents |
|-------------|----------|
| **Header** | Specimen ID, date, candidate ID, specification reference, weld type (fillet / groove / other) |
| **Weld Description** | Joint configuration (butt, T-joint, lap), position, base-metal thickness noted on specimen |
| **Measurement Log** | One row per dimension: dimension name, gauge used, raw reading, unit (in/mm) |
| **Spec Limit** | The limit from the applicable specification row and column; entered by the inspector |
| **Call** | Accept (A) or Reject (R) for each dimension |
| **Weld Map** | Schematic of the weld face showing indication locations marked with a symbol and ID number |
| **Signature / Remarks** | Inspector signature, date of inspection, and any remarks about atypical conditions |

*(This layout is original to this book. It is a teaching format, not an official form.)*

**why it matters.** The field groups enforce a sequence: describe what you are looking at,
record what you measured, state the limit you are comparing against, and then make the call.
Skipping fields shortcuts the traceability of the decision — if you wrote "accept" without a
limit entered, there is no way to check whether the right limit was used.

**on the test.** You will be given a form to fill in as part of Part B [VERIFY form-type
provided at the exam]. The exam is scored on both the recorded measurements and the resulting
calls [VERIFY]. A misrecorded unit or a call that contradicts the limit-versus-measurement
comparison can each cost points.

**memory hook.** **Describe → Measure → Record limit → Call → Sign. Every line, every field.**

---

## 6.2 Recording Each Measurement Against Its Limit

**what it is.** For each dimension, the Measurement Log row and the Spec Limit field work
together. The Measurement Log row captures what the gauge read; the Spec Limit field captures
the value from the specification table for that dimension under the applicable condition. Once
both cells are filled, the comparison is immediate: is the measurement within the limit?

**Example row (invented values from the WeldPass Sample Specification):**

| Dimension | Gauge | Reading | Unit | Spec Limit | Call |
|-----------|-------|---------|------|------------|------|
| Undercut depth | Undercut gauge | 3/64 | in | 1/32 in max | R |
| Fillet leg — minimum | Multi-blade gauge | 5/16 | in | 5/16 in min | A |
| Face reinforcement | Bridge cam | 7/32 | in | 3/16 in max | R |

Reading against limit: 3/64 in = 0.047 in; limit 1/32 in = 0.031 in → exceeds max → R.
Fillet leg: 5/16 in measured equals 5/16 in minimum → exactly at limit → A.
Face reinforcement: 7/32 in = 0.219 in; limit 3/16 in = 0.188 in → exceeds max → R.

**why it matters.** Writing the spec limit in the form — not just in your head — creates a
checkable record. If you write "3/16 in max" and then circle "A" when the reading is 7/32 in
(0.219 in > 0.188 in), any reviewer can spot the error immediately. Keeping the limit blank
lets a wrong call go undetected.

**on the test.** A subset of Part B questions may ask for the call based on the recorded
measurement and the stated limit, making the limit field essential to answering correctly.

**memory hook.** **Write the limit. Write the reading. Then the call writes itself.**

---

## 6.3 Plotting Indications on the Weld Map

**what it is.** The Weld Map field is a schematic representation of the weld face — a simple
rectangle or line drawing that approximates the specimen being inspected. When an indication
is found (e.g., undercut at the weld toe, porosity cluster at the mid-length), the inspector
marks its location on the weld map using a standard symbol and assigns it an ID number that
matches a row in the Measurement Log.

**A simple original weld-map convention (WOIR standard):**

- Draw the weld face as a rectangle; label the start end "S" and the finish end "F."
- Mark each indication with the following symbols:
  - **UC** = undercut (mark at the toe where it occurs)
  - **PR** = porosity (mark at the center of the affected zone)
  - **OL** = overlap (mark at the toe)
  - **CR** = crack (mark with a short diagonal line at the crack location)
  - **RF** = reinforcement out of limit (mark at the crown midpoint)
- Write the ID number (matching the Measurement Log row number) next to each symbol.

**why it matters.** Without a weld map, a report that says "undercut — reject" gives no
location information. On a real inspection, location data tells the welder where to repair.
In Part B, plotting indications shows that the inspector worked the entire specimen rather
than measuring only obvious areas.

**on the test.** If the exam form includes a weld map section, leave no indication unplotted
[VERIFY whether the Part B exam form includes a required weld map section].

**memory hook.** **S to F on the rectangle. Symbol + ID number for every indication found.**

---

## 6.4 The Accept/Reject Decision Logic

**what it is.** The accept/reject call for each dimension follows three rules:

**Rule 1 — Compared to stated limit.** The measured value must be within the applicable
specification limit to accept. "Within limit" means: at or below a maximum limit, or at or
above a minimum limit.

**Rule 2 — Exactly at the limit accepts.** A measurement that equals the stated limit exactly
meets the requirement — it is an accept, not a reject, unless the spec uses exclusive language
("less than" rather than "equal to or less than") [VERIFY spec language convention].

**Rule 3 — Most-restrictive governs (multiple dimensions).** When a specimen has multiple
measured dimensions, each dimension is judged independently against its own limit. If any one
dimension is a reject, the specimen is rejected regardless of how many dimensions accepted.
The overall call is the most restrictive outcome across all individual calls.

**Example (invented values):**

| Dimension | Reading | Limit | Call |
|-----------|---------|-------|------|
| Undercut depth | 1/64 in | 1/32 in max | A |
| Fillet leg | 5/16 in | 5/16 in min | A |
| Convexity | 1/4 in | 3/16 in max | R |

Overall specimen call: **Reject** — one R overrides two A calls.

**why it matters.** The most-restrictive-governs rule means an inspector cannot mentally
"average out" a good leg reading against a bad convexity. Every dimension must independently
satisfy its own limit.

**on the test.** Multi-dimension questions are common. The candidate who checks only the
first dimension and moves on will miss the reject buried in the third row.

**memory hook.** **One R rejects the specimen. All must be A for the overall call to be A.**

\newpage

## 6.5 Common Entry Errors

**what it is.** Four entry errors account for most scoring losses on the report form:

**Error 1 — Wrong unit.** Writing "3/64 mm" when the gauge is reading in inches, or writing
a decimal value when the specification uses fractions. The comparison then fails because
the numbers are not in the same unit system.

**Error 2 — Transposed digits.** Writing "7/23 in" instead of "7/32 in," or "13/6 in"
instead of "1/3 in." Under time pressure, fraction numerators and denominators swap. Read the
gauge, write the number, then read it back to the gauge before moving on.

**Error 3 — Wrong row applied.** Entering the porosity-diameter limit in the undercut-depth
cell — either because the inspector used the wrong row in the spec or copied from the wrong
line of their own form. Cross-checking the dimension name against the row header at the time
of entry catches this.

**Error 4 — Blank call.** Filling in the measurement and the limit but leaving the Call
column blank. Blank cells may be scored as wrong answers [VERIFY Part B scoring of blank
cells]. Make the call immediately — do not leave it for a "second pass" that may not happen.

**why it matters.** Each of these errors requires no gauge mistake; the gauge was read
correctly. The loss comes entirely from recording or comparison errors — avoidable with a
disciplined recording habit.

**on the test.** Some Part B questions directly test error recognition: "A candidate entered
X. What is wrong with this entry?" Knowing the four error types lets you answer those
questions even if you did not make the measurement yourself.

**memory hook.** **Unit → Read-back → Row name → Fill every call. Four checks, no blanks.**

---

## Chapter 6 Drill

**Q1.** In the WeldPass Original Inspection Report, the Spec Limit field is filled in by:
A. The exam proctor at the start of the testing session
B. The gauge manufacturer based on the tool's calibration certificate
C. The inspector, by reading the applicable limit from the specification table
D. The specimen label, which pre-prints the governing limit for each dimension

**Q2.** The Measurement Log entry for undercut depth should include which of the following?
A. The inspector's judgment about whether the undercut appears deep or shallow
B. The weld position (flat, horizontal, vertical, overhead) where the undercut occurred
C. The cumulative depth across all undercut locations averaged together
D. The gauge type used, the raw reading, and the unit (inches or millimeters)

**Q3.** A candidate fills in the Measurement Log but leaves the Spec Limit field blank for
every row. The risk is:
A. Without a recorded limit, there is no checkable basis for the call, making errors invisible in the report
B. The call column defaults to "Accept" when the limit is blank, producing incorrect accepts
C. The exam proctor will disqualify the form and award no points for any row
D. No risk — the limit is looked up only mentally; the field is optional

**Q4.** An inspector records "face reinforcement = 7/23 in." This entry contains:
A. A unit error — the reading should be in millimeters for reinforcement
B. A transposed-digit error — the denominator should be 32, not 23, giving 7/32 in
C. A wrong-row error — reinforcement should be entered in the hi-lo field
D. A rounding error — 7/23 in should be rounded to 3/8 in before entry

**Q5.** In the WeldPass weld-map convention, the symbol "UC" placed at the weld toe on the
schematic represents:
A. Unclassified discontinuity — an indication that does not match any standard type
B. Under-crown measurement — the depth of the weld crown below the plate surface
C. Uniform coverage — confirmation that the toe area was fully inspected
D. Undercut — a groove melted into the base metal at the weld toe

**Q6.** After marking a porosity cluster on the weld map with the symbol "PR" and the number
"3," the inspector must also:
A. Ensure that row 3 in the Measurement Log contains the porosity diameter reading for that cluster
B. Write the spec limit for porosity on the weld map next to the symbol
C. Re-measure the cluster with a second gauge to confirm the indication type
D. Cross out the "PR" symbol after making the call to indicate it has been judged

**Q7.** A specimen has the following calls: undercut depth = A, fillet leg = A, convexity = R.
The overall specimen call is:
A. Accept — two accepts outweigh one reject
B. Accept pending — request a repair before issuing a final call
C. Reject — one reject makes the overall specimen call reject
D. Inconclusive — the mix of calls requires supervisor review

**Q8.** A specification limit states: "Undercut depth: 1/32 in maximum." The inspector
measures 1/32 in exactly. The correct call is:
A. Reject — "maximum" means the measurement must be strictly less than the stated value
B. Accept — the measured value equals the maximum limit, which meets the "equal to or less than" requirement
C. Inconclusive — a measurement exactly at the limit requires re-measurement with a second gauge
D. Reject — on Part B exams, exactly-at-limit values are scored as rejections

**Q9.** An inspector records fillet leg size = 3/8 in in the undercut depth row because the
two rows are adjacent on the form and the wrong row was used. This is an example of:
A. A unit error, because inches and depth measurements are incompatible
B. A transposed-digit error, because 3/8 was intended for a different fraction
C. A blank-call error, because the call field was skipped in the resulting confusion
D. A wrong-row error — the correct measurement was recorded in the wrong field

**Q10.** Which action best prevents the transposed-digit error described in Section 6.5?
A. After writing a fraction on the form, re-read the gauge and verify the written entry matches
B. Convert all fractions to decimals before writing them, eliminating numerator/denominator confusion
C. Use only gauges with digital readouts, which display the full decimal automatically
D. Write the numerator and denominator in separate columns of the Measurement Log

**Q11.** The Header field group of the WOIR includes the specimen ID for which primary reason?
A. The specimen ID is required by OSHA for all welding inspection documents
B. The specimen ID links the report to the physical specimen, ensuring the right measurements are compared to the right form
C. The exam proctor uses the specimen ID to assign a passing score before the form is submitted
D. The specimen ID auto-fills the weld-type field, eliminating one entry step

**Q12.** The weld map's "S" and "F" labels on the weld-face rectangle stand for:
A. "Score" and "Finish" — the first and last graded measurement zones on the specimen
B. The start end and finish end of the weld, providing location orientation for indicated discontinuity positions [VERIFY typical weld-map conventions]
C. "Surface" and "Face" — the two sides of the plate visible during inspection
D. "Standard" and "Flaw" — the compliant and non-compliant halves of the weld

**Q13.** A specimen has five measured dimensions. Three are accept, one is at exactly the
limit (accept), and one is reject. The overall specimen call is:
A. Accept — four accepts outweigh one reject
B. Accept — one exactly-at-limit and three accepts represent majority acceptance
C. Accept pending — the at-limit dimension must be rechecked before a final call
D. Reject — the single reject dimension makes the overall specimen call reject under the most-restrictive rule

**Q14.** The Remarks field of the WOIR is most appropriately used to:
A. Note atypical conditions on the specimen — for example, surface contamination that limited gauge seating
B. List all gauge models used during the inspection for calibration record-keeping
C. Record the names of other candidates who inspected the same specimen
D. Indicate the candidate's confidence level in each measurement taken

**Q15.** A candidate completes all measurement entries and calls, then runs out of time before
signing the Signature field. The most likely consequence for the report is:
A. No consequence — the signature is a formality and is not scored
B. The report may be considered incomplete or invalid, depending on exam rules [VERIFY]
C. All calls are reversed to "Reject" because an unsigned report defaults to maximum conservatism
D. The exam system auto-signs the form using the candidate ID number

**Q16.** An inspector writes "R" in the Call field for fillet leg size after measuring 3/8 in
on a specimen with a 5/16 in minimum leg requirement. The error type is:
A. Unit error — the reading should be converted before comparison
B. Wrong-row error — fillet leg should be compared in the throat row
C. Transposed-digit error — the inspector wrote 3/8 when they meant 5/16
D. Comparison error — 3/8 in (0.375 in) exceeds the 5/16 in (0.313 in) minimum, so the correct call is Accept, not Reject

**Q17.** Which statement correctly describes the most-restrictive-governs rule?
A. The most commonly occurring call across all rows determines the overall specimen call
B. The most recently recorded call overrides all previous calls for the specimen
C. If any single dimension produces a reject call, the entire specimen is rejected regardless of all other calls
D. The largest measured value determines the overall call for all dimensions on the specimen

**Q18.** Before comparing a measurement to a spec limit, an inspector should verify that both
values are expressed in:
A. The same unit — both in inches or both in millimeters — to make the comparison valid
B. Decimal form — fractions must be converted before any comparison is valid
C. The unit specified on the weld-map schematic, regardless of gauge output format
D. Millimeters, since all welding specifications use SI units

**Q19.** An inspector finds porosity at mid-length and undercut at the start end of the same
fillet weld specimen. On the weld map, both should be:
A. Marked at the midpoint of the schematic, regardless of their actual locations, for simplicity
B. Marked at their respective positions — porosity symbol at mid-length, undercut symbol at the start end
C. Combined into one symbol labeled "PR/UC" at the more severe location
D. Left off the weld map and noted only in the Remarks field

**Q20.** A spec limit states "Porosity — individual diameter: 3/16 in maximum." An inspector
measures a pore diameter of 3/16 in. The call is:
A. Reject — "maximum" implies the measured value must be strictly smaller
B. Reject — any porosity at the limit requires re-measurement before accepting
C. Inconclusive — the inspector must consult the proctor for at-limit pore decisions
D. Accept — a measured value equal to the stated maximum is within the limit

**Q21.** A candidate writes a unit of "mm" in the reading column but took the measurement
with an inch-graduated gauge. The comparison against an inch-based spec limit will:
A. Produce a correct result, since fractional inches and millimeters are numerically close
B. Produce a correct result only if the number is below 1 in either unit
C. Produce an invalid comparison, potentially yielding a wrong call because the units do not match
D. Automatically be corrected by the exam proctor before scoring

**Q22.** The "most-restrictive-governs" rule requires inspectors to:
A. Judge each dimension independently and treat any single reject as a specimen-level reject
B. Recalculate the average of all measurements and compare the average to the strictest limit
C. Apply only the tightest limit in the table to every dimension regardless of its row
D. Reject the specimen only when more than half of the measured dimensions are rejectable

**Q23.** An inspector measures undercut depth at 1/32 in (at the maximum spec limit — accept)
and face reinforcement at 1/4 in (limit 3/16 in max — reject). What is the correct overall
specimen call?
A. Accept — the undercut is at limit, which pulls the overall call toward accept
B. Accept — one accept and one reject average to an inconclusive, which defaults to accept
C. Inconclusive — the two opposing calls must be escalated to the exam proctor
D. Reject — the reinforcement reject overrides the undercut accept under the most-restrictive rule

**Q24.** An inspector leaves the Call column blank on two of five rows because they planned
to return after completing all measurements. They run out of time. The practical result is:
A. The two blank rows auto-default to Accept, improving the candidate's score on those rows
B. The two blank calls are missing, potentially scoring as wrong answers regardless of what the measurements showed
C. The exam is invalidated, since all rows must be completed before any can be scored
D. The exam proctor fills in the blank calls by comparing the listed readings to the listed limits

**Q25.** Which sequence correctly describes the full inspection loop for one dimension on a
Part B specimen?
A. Open spec → find limit → measure → record reading → make call → plot on map
B. Plot on map → measure → open spec → record reading → find limit → make call
C. Measure → record reading → find spec limit → record limit → compare → make call → plot indication if present
D. Find limit → record limit → plot on map → measure → compare → make call

\newpage

### Answer key

**Q1: C** — The inspector fills in the Spec Limit field by reading the applicable limit from the specification table; no one else pre-fills it on their behalf.

**Q2: D** — A Measurement Log entry for any dimension must include the gauge type used, the raw reading from the gauge, and the unit; subjective judgments, positions, and averages do not belong there.

**Q3: A** — Without a recorded limit, the call cannot be independently verified; an error in comparison (wrong limit used mentally) is invisible because there is no written limit to check against.

**Q4: B** — "7/23 in" is a transposed-digit error; the correct fraction is 7/32 in — the numerator and denominator have swapped positions.

**Q5: D** — In the WeldPass weld-map convention, "UC" marks undercut at the weld toe; it is not used for unclassified, under-crown, or coverage confirmations.

**Q6: A** — The map symbol "PR-3" links to row 3 in the Measurement Log; that row must contain the porosity cluster reading so the map reference has a matching measurement entry.

**Q7: C** — Under the most-restrictive-governs rule, one reject call makes the overall specimen reject regardless of how many dimensions accepted.

**Q8: B** — A measurement that exactly equals the stated maximum satisfies the "equal to or less than" requirement and is an accept; the limit is inclusive unless the spec uses exclusive language [VERIFY].

**Q9: D** — Recording fillet leg size in the undercut depth row is a wrong-row error; the measurement itself may be correct, but it has been filed under the wrong dimension name.

**Q10: A** — Reading the gauge again after writing the fraction and verifying the written entry catches a transposition before it becomes a permanent record entry.

**Q11: B** — The specimen ID links the physical specimen to the specific report form; without it, measurements could be accidentally applied to the wrong specimen's evaluation.

**Q12: C** — Wait — C reads "Surface and Face," which are not the conventional meanings. The correct answer is B: "S" marks the start end and "F" marks the finish end, giving location orientation for indication placement [VERIFY standard weld-map labeling].

**Q13: D** — Four accepts and one reject still result in an overall reject under the most-restrictive rule; every dimension must independently meet its limit.

**Q14: A** — Remarks appropriately document atypical conditions such as surface contamination that affected gauge seating; calibration records, co-inspector names, and confidence levels are not standard remarks content.

**Q15: B** — An unsigned report may be considered incomplete or invalid depending on exam rules; candidates should complete the signature field before time is called [VERIFY Part B form-completion requirements].

**Q16: D** — 3/8 in (0.375 in) exceeds the 5/16 in (0.313 in) minimum, meaning the weld meets and exceeds the minimum size requirement — the correct call is Accept, not Reject; the candidate made a comparison error by treating a minimum limit as a maximum.

**Q17: C** — The most-restrictive-governs rule means any single reject dimension results in an overall specimen reject; the rule is not based on majority, recency, or largest value.

**Q18: A** — The measurement and the spec limit must be in the same unit (both inches or both millimeters) for the comparison to be numerically valid; mixing units produces an invalid result.

**Q19: B** — Each indication is marked at its actual location on the weld map — porosity at mid-length and undercut at the start end — so the map accurately represents the specimen.

**Q20: D** — A measured value equal to the stated maximum is within the limit and is an accept call; "maximum" limits are inclusive unless the specification says otherwise [VERIFY].

**Q21: C** — Writing "mm" for an inch reading makes the comparison invalid; for example, 3/64 in ≈ 0.047 in, but labeled as mm it becomes numerically equivalent to 47 mm, a completely different value compared to any inch-based spec limit.

**Q22: A** — The rule requires each dimension to be judged on its own, and any single reject elevates the overall call to reject; averaging, applying a single limit to all, and majority-reject thresholds are all incorrect interpretations.

**Q23: D** — The reinforcement reject (1/4 in > 3/16 in limit) overrides the undercut accept under the most-restrictive rule; the specimen is rejected.

**Q24: B** — Blank call fields may score as wrong answers; returning to fill them later is a risky strategy because Part B time pressure frequently prevents second passes.

**Q25: C** — The correct full loop is: measure with the gauge → record the reading → find the applicable limit in the spec → record the limit → compare the two → make the call → plot the indication on the weld map if one is present. This sequence matches both the WeldPass Lookup Routine and the WOIR field-completion order.

\newpage
