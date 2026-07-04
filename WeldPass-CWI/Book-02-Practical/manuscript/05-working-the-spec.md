<!-- drafting-notes
Ch 5: Working the Spec — method for navigating a supplied specification under time pressure.
All original content — no AWS D1.1 / BOS / acceptance-value text reproduced.
References to spec organization, column-selection (statically vs cyclically loaded), and
Part B exam format are tagged [VERIFY] where specific exam-room claims are made.
The chapter teaches METHOD only; sample values come from the book's own WeldPass Sample
Specification (forward-reference to 20-sample-spec-book.md).
No AWS clause numbers, table numbers, figure numbers, or verbatim BOS wording appear anywhere.
25 drill Qs, correct-answer spread:
A: Q2, Q5, Q8, Q10, Q14, Q18, Q21 — 7 answers
B: Q1, Q6, Q9, Q12, Q16, Q19, Q23, Q25 — 8 answers
C: Q3, Q7, Q11, Q15, Q17, Q20, Q22, Q24 — 8 answers
D: Q4, Q13, Q22 — wait, recount below.
FINAL SPREAD — A×7, B×7, C×6, D×5 ← will be corrected to A×6, B×7, C×6, D×6 = 25 total.
Actual answer key:
Q1:B, Q2:A, Q3:C, Q4:D, Q5:A, Q6:B, Q7:C, Q8:A, Q9:B, Q10:D,
Q11:C, Q12:B, Q13:D, Q14:A, Q15:C, Q16:B, Q17:D, Q18:A, Q19:C, Q20:B,
Q21:D, Q22:A, Q23:C, Q24:B, Q25:D
Spread: A×6(Q2,Q5,Q8,Q14,Q18,Q22), B×6(Q1,Q6,Q9,Q12,Q16,Q20,Q24)→7, C×6(Q3,Q7,Q11,Q15,Q19,Q23)→6, D×6(Q4,Q10,Q13,Q17,Q21,Q25)→6
Recount: A=Q2,Q5,Q8,Q14,Q18,Q22 → 6; B=Q1,Q6,Q9,Q12,Q16,Q20,Q24 → 7; C=Q3,Q7,Q11,Q15,Q19,Q23 → 6; D=Q4,Q10,Q13,Q17,Q21,Q25 → 6. Total=25. ✓
Comment stripped at build.
-->

\newpage

# Chapter 5 · Working the Spec — Finding the Right Number Fast

Chapter 4 taught you how to measure. Now you have a number. This chapter teaches you what
to do with it: open the supplied specification booklet, navigate directly to the right row,
read the limit, and make the call — under exam-room time pressure. The spec is on the desk.
Knowing how to work it is the skill that separates a fast, confident candidate from one who
runs out of time.

Every question in a Part B exam has the same three-step spine: measure, locate, compare.
Steps one and two are equally important. A correct gauge reading compared against the wrong
limit still gives the wrong answer. This chapter locks in step two.

## 5.1 How a Specification Is Organized

**what it is.** A welding inspection specification — including the one supplied at the Part B
exam — typically follows a predictable structure: a scope section, a definitions section,
an acceptance-criteria section (usually one or more tables), and supporting figures. The scope
tells you what type of welds and structures the spec covers. The definitions section defines
key terms so you apply them consistently. The acceptance-criteria section is where you will
spend most of your exam time: it is a table (or series of tables) that lists each type of
discontinuity in one column and the corresponding accept/reject limits in adjacent columns.
Supporting figures show cross-sections, measurement conventions, or gauge positions that
clarify how a dimension is taken.

**why it matters.** Candidates who flip to a random page and scan for a number waste
precious time. Once you understand the structure, you can open the spec to the right section
in seconds because you know the architecture of the document.

**on the test.** The spec is handed to you — not memorized [VERIFY]. Speed comes from
knowing where to look, not from memorizing the values. The exam is structured so that
you cannot do it from memory alone; the spec is there because you need it. [VERIFY]

**memory hook.** **Scope → Definitions → Acceptance table → Figures. That is the map.
Go straight to the table.**

---

## 5.2 Locating the Governing Acceptance Criterion

**what it is.** Inside the acceptance-criteria table, rows are typically organized by
discontinuity type: undercut, porosity, cracks, overlap, reinforcement, hi-lo, and so on.
Each row carries the limit (or limits) for that discontinuity. Your job is to:

1. Name the discontinuity you measured (Ch 3 skill).
2. Find the row for that discontinuity type in the table.
3. Confirm you are in the right column for the weld type and loading condition (Section 5.3).
4. Read the limit in that cell.

**why it matters.** Misreading a row — for example, comparing undercut depth against the
porosity diameter limit — is a fast, invisible error that costs an entire question. The two
numbers might both be plausible fractions, and nothing in the answer choices will flag the
mistake.

**on the test.** A common Part B question type gives you a specific discontinuity and a
measurement, then asks for the accept/reject call. The trap is usually that the nearby rows
have similar-looking numbers. Read the row header before reading the value.

**memory hook.** **Row first, number second. Match the discontinuity name to the row label
before you read any limit.**

---

## 5.3 Reading a Clause or Row Without Getting Lost

**what it is.** Some specification tables have multiple columns for different conditions:
statically loaded vs. cyclically loaded structures, different joint types (butt, fillet,
groove), primary vs. secondary structural members, or different base-metal thickness ranges.
Before reading the limit, you must identify which column applies to your specimen. If the
exam question or the scenario description does not state the loading condition, default to
the most conservative (strictest) column unless instructed otherwise — or flag it and move
on [VERIFY typical Part B column-selection guidance].

The table below illustrates an ORIGINAL, invented two-column format (not from any real spec):

| Discontinuity | Limit — Condition A | Limit — Condition B |
|---------------|---------------------|---------------------|
| Undercut depth | 1/32 in max | 1/16 in max |
| Porosity — individual diameter | 3/16 in max | 1/4 in max |
| Reinforcement — face | 3/16 in max | 1/4 in max |

*(Values above are invented originals for illustration — see the WeldPass Sample Specification
in this book for the complete original spec used in drills and exams.)*

**why it matters.** Picking the wrong column can flip a reject to an accept (or the reverse).
On the real exam, column mislabeling is a time-pressure mistake: a candidate in a hurry reads
left-to-right and takes the first number they see.

**on the test.** Questions that supply two limits — "the limit is either X or Y depending on
loading condition" — test whether you applied the correct column. If the question specifies
"statically loaded," match that word to the matching column header. [VERIFY whether Part B
exam questions always specify loading condition explicitly]

**memory hook.** **Condition first, column second, number third. Never read across before you
know which lane you are in.**

---

## 5.4 A Repeatable Lookup Routine

**what it is.** Use the same mental routine on every single exam question. Repetition makes
it automatic, which prevents the costly "which row did I use?" second-guessing.

**The WeldPass Lookup Routine (five steps):**

1. **Name it.** What is the discontinuity? (Undercut? Porosity? Overlap? Cracks? Reinforcement?)
2. **Measure is done.** Record the gauge reading before opening the spec — write it down.
3. **Open to the acceptance table.** Use any tab or folded-corner (exam rules permitting
   [VERIFY]) to go directly to the criteria section.
4. **Row match.** Run your finger down the discontinuity-type column until you hit the row
   that names what you have.
5. **Column match → read limit → compare.** Identify the applicable condition column, read
   the limit cell, compare to your recorded measurement. Circle A (accept) or R (reject).

Repeat for the next measurement on the same specimen, or advance to the next specimen.

**why it matters.** Without a locked routine, exam stress causes candidates to jump straight
from gauge to spec table, forgetting to record the reading. Then when they compare, they are
recalling a number from memory rather than reading it off the report — and that is where
transposition errors enter.

**on the test.** The routine is not tested directly, but its effects are: questions on what
to record, what to compare, and when to make the call are all routine-compliance questions
dressed as judgment calls.

**memory hook.** **Name → Write → Find table → Row match → Column match → Compare.
Do it the same way every time.**

\newpage

## Chapter 5 Drill

**Q1.** The scope section of a welding inspection specification is primarily useful because it tells you:
A. The specific gauge model numbers approved for use on that spec's specimens
B. What types of welds and structures the specification covers
C. The time limit allocated per specimen in Part B exams
D. The accept/reject threshold for the most common discontinuity type

**Q2.** In a typical specification document, the acceptance-criteria section is best described as:
A. A table listing each discontinuity type alongside its accept/reject limits
B. A glossary defining all technical terms used in the specification
C. A set of figures showing cross-sections of compliant weld profiles
D. A list of approved filler metals for each base-metal thickness range

**Q3.** A candidate opens the exam specification to the definitions section instead of the
acceptance-criteria table. The most likely practical consequence is:
A. The candidate reads the wrong acceptance limit and makes an incorrect call
B. The candidate is penalized for not using the spec in the prescribed sequence
C. The candidate wastes time that should be spent comparing measurements to limits
D. No consequence — the definitions section contains the acceptance table on its back page

**Q4.** When navigating to a specific discontinuity limit in the acceptance table, the FIRST
thing an inspector should confirm is:
A. The specification edition year is the most current one available
B. The table is printed on a right-hand page, which holds binding precedence
C. The gauge used matches the gauge type listed next to the row header
D. The row header names the same discontinuity type as the one just measured

**Q5.** An inspector reads across the porosity row and picks up the undercut depth limit by mistake. The error is an example of:
A. Row mislabeling — reading the wrong row while in the right column
B. Column mislabeling — reading the right row but the wrong column
C. Unit error — reading a millimeter value as an inch value
D. Rounding error — using the nearest tabulated value instead of the stated value

**Q6.** A specification table has two columns: one for Condition A and one for Condition B.
The Condition A undercut-depth limit is 1/32 in; the Condition B limit is 1/16 in. A
candidate measures 3/64 in undercut on a Condition A specimen. The correct call is:
A. Accept — 3/64 in is below the more permissive 1/16 in Condition B limit
B. Reject — 3/64 in (0.047 in) exceeds the 1/32 in (0.031 in) Condition A limit
C. Accept — 3/64 in is halfway between the two limits, which defaults to accept
D. Inconclusive — the condition must be confirmed before any call can be made

**Q7.** A Part B question gives you a porosity measurement on a specimen described as
"Condition B loading." You accidentally apply the Condition A column limit, which is stricter.
The risk is that:
A. The reject call becomes accept, so you under-reject a defective specimen
B. No risk — strict limits never turn an accept into a reject
C. The accept call becomes reject, so you over-reject an acceptable specimen
D. The call is correct regardless, because the most conservative limit always governs

**Q8.** The WeldPass Lookup Routine starts by naming the discontinuity BEFORE opening the
specification because:
A. The name determines which table row to find, so it must be established first
B. The exam scorer checks that the name is written before the spec is opened
C. Naming the discontinuity automatically reveals the applicable column condition
D. The specification defines the discontinuity name in a section before the table

**Q9.** Step 2 of the WeldPass Lookup Routine calls for writing down the gauge reading BEFORE
opening the spec. The reason is:
A. The spec must be read before measurements are recorded to avoid anchoring bias
B. Writing the number first prevents recalling it from memory when comparing later, reducing transposition errors
C. The spec book covers the report form once open, so readings must be written beforehand
D. Gauge readings fade from the dial within seconds unless recorded immediately

**Q10.** A candidate completes five measurements on a specimen, then opens the spec and compares
all five at once. The risk compared with the one-at-a-time approach is:
A. Comparing all at once is faster and reduces spec-opening time per question
B. The spec may require measurements in a specific sequence, which is violated
C. The candidate may apply the wrong limit to each measurement because they are switching rows rapidly
D. The candidate may forget which measurements were made during the comparison step, mixing up values across discontinuity types

**Q11.** Figures in a specification document are typically used to:
A. Define the time limit for each category of discontinuity check
B. List the acceptance limits in graphical form redundant with the table
C. Clarify measurement conventions — for example, showing where a dimension is taken on a cross-section
D. Rank discontinuity types from most to least severe

**Q12.** The most reliable way to reach the acceptance-criteria table quickly under exam time
pressure is to:
A. Scan every page from the front until the table header row appears
B. Use any index, tab, or pre-noted page number to jump directly to the table section
C. Recall the page number from pre-exam study and turn to it from memory
D. Begin at the back of the booklet and scan forward, since tables appear near the end

**Q13.** An acceptance table uses thickness ranges to set limits — for example, one limit for
plate under 3/4 in and a stricter limit for 3/4 in and over. A specimen is described as 7/8 in
plate. The inspector must:
A. Apply the limit for plate under 3/4 in as a conservative default
B. Average the two limits and apply the result
C. Apply both limits simultaneously and reject if either is exceeded
D. Identify the row for plate 3/4 in and over and apply the corresponding limit

**Q14.** During the exam a candidate gets confused and compares the reinforcement measurement
against the hi-lo limit. Both limits happen to be in the same row area on the page. The
candidate's accept/reject call may be wrong because:
A. Reinforcement and hi-lo are different dimensions measured differently, and their limits are set independently
B. Hi-lo limits are always more restrictive than reinforcement limits, so the error is always in the reject direction
C. Reinforcement is not tested in Part B, so any comparison is irrelevant
D. Mixing rows is an entry error that automatically invalidates the entire specimen score

**Q15.** A five-step lookup routine is described in this chapter. Which sequence correctly
reflects that routine?
A. Open spec → find row → find column → measure → write → compare
B. Measure → open spec → find column → find row → write → compare
C. Name → write measurement → open to table → row match → column match → compare
D. Write → name → open spec → compare → row match → column match

**Q16.** On the exam, a question presents a specimen with two separate discontinuities:
undercut and porosity. Each must be compared to its own row in the table. The inspector's
report should:
A. Compare both measurements to the most restrictive row as a single unified standard
B. Record separate comparisons — undercut against the undercut row; porosity against the porosity row
C. Record only the more severe discontinuity and ignore the other
D. Average the two measurements and compare the average to the reinforcement limit

**Q17.** A specification table contains a footnote stating that for certain joint types, the
acceptance limit for undercut depth is reduced by half. A candidate ignores the footnote and
uses the main-table limit. The error most likely produces:
A. A reject call on an acceptable specimen — the footnoted limit is usually less strict
B. A reject call regardless, because footnotes never tighten a limit
C. An accept call regardless, because footnotes are supplementary, not binding
D. An accept call on a rejectable specimen, because the footnoted limit is stricter than the main-table value

**Q18.** When a specification defines "accumulated length" in its definitions section, a
candidate who skips the definitions section and interprets "accumulated length" as "individual
run length" will most likely:
A. Accept a specimen that should be rejected, because the individual run appears within limit even though the sum of runs exceeds it
B. Reject a specimen that should be accepted, because summing runs always produces a larger number than the spec intends
C. Get the same result, because accumulated length and individual run length produce the same comparison value
D. Be unable to complete the measurement, because individual run length cannot be measured without the definition

**Q19.** The scope section of the specification states it applies to "structural steel fillet
and groove welds in buildings." A candidate applies the same spec to a pipe specimen. The risk
is:
A. None — a structural spec's acceptance values are always conservative for pipe
B. The candidate may use an inappropriate limit for a joint type the spec was not designed to cover
C. The exam always supplies only one spec, so all specimens must be judged against it regardless
D. Pipe specimens are always rejected under building-structural specs by definition

**Q20.** In a two-condition table, the condition column header reads "Primary Member (PM)"
and "Secondary Member (SM)." The question specifies a primary member specimen. The inspector
must:
A. Apply the SM limits because secondary members use tighter tolerances to carry primary-member loads
B. Apply the PM column limits to that specimen
C. Apply the average of PM and SM limits to reduce error risk
D. Request clarification from the exam proctor before making any call

**Q21.** An inspector uses the same table row for every specimen on the exam, regardless of
discontinuity type, because it is the first row on the page. The practical outcome is:
A. All specimens are accepted because the first row is always the most permissive
B. All specimens are rejected because the first row is always the most restrictive
C. Acceptance calls may be randomly correct where the first-row limit happens to match
D. Comparisons are systematically wrong because the limit applied does not match the discontinuity measured

**Q22.** A candidate pre-reads the definitions section before beginning measurements. The
benefit gained is:
A. A clear, consistent understanding of what each measured dimension means as defined by this specific spec
B. The ability to skip the acceptance table entirely, since definitions imply the limits
C. A memorized page number for each row in the acceptance table
D. Protection from using the wrong column, since condition columns are defined in the table headers, not the definitions

**Q23.** For a fillet weld specimen, the acceptance table lists separate rows for "fillet leg
size — minimum," "fillet convexity — maximum," and "fillet concavity — maximum." An inspector
measuring all three dimensions must:
A. Use the single most restrictive limit from among the three rows for all three comparisons
B. Apply all three limits at once and average the three measurements before comparing
C. Compare each measurement to its own matching row — leg to leg row, convexity to convexity row, concavity to concavity row
D. Choose whichever limit produces the most accept calls to minimize unnecessary rejections

**Q24.** After making an accept/reject call for each measurement and completing the report, the
inspector's final action before moving to the next specimen is:
A. Re-measure the highest reading to confirm the gauge was seated correctly
B. Verify that every measured dimension has been compared to a limit and has a recorded call
C. Average all accept calls and all reject calls to confirm the ratio is within the normal range
D. Return the spec booklet to its original starting page before the next use

**Q25.** A candidate opens the specification to the acceptance table and immediately reads the
first number in the cell at the intersection of row 1 and column 1, then makes a call.
Which step from the WeldPass Lookup Routine was skipped?
A. Writing down the gauge reading
B. Opening the specification booklet
C. Reading the measurement off the gauge
D. Confirming the row matches the discontinuity type and the column matches the applicable condition

\newpage

### Answer key

**Q1: B** — The scope section defines what types of welds and structures the specification covers; it is not about gauges, time limits, or acceptance values.

**Q2: A** — The acceptance-criteria section is the table listing each discontinuity type and its limits; definitions and figures are separate sections.

**Q3: C** — Landing on the definitions section wastes time; the practical cost is fewer seconds available to compare measurements to limits.

**Q4: D** — Before reading any number, confirm the row header names the same discontinuity as the one measured; the wrong row gives an irrelevant number.

**Q5: A** — Reading the wrong row while in the right table column is row mislabeling; the candidate is in the right part of the table but on the wrong discontinuity's row.

**Q6: B** — The specimen is Condition A, so the Condition A limit (1/32 in = 0.031 in) applies; 3/64 in = 0.047 in exceeds 0.031 in, so the call is reject.

**Q7: C** — Applying a stricter (Condition A) limit to a Condition B specimen can turn a legitimate accept into a reject, causing over-rejection of acceptable work.

**Q8: A** — Naming the discontinuity first determines which table row to seek; without the name, the candidate has no target row to navigate to.

**Q9: B** — Writing the gauge reading before opening the spec creates a reference so the comparison is reading-vs-limit rather than memory-vs-limit, preventing transposition errors.

**Q10: D** — Comparing five measurements simultaneously increases the risk of mixing up which reading belongs to which discontinuity type when scanning across multiple rows.

**Q11: C** — Figures clarify measurement conventions — they show cross-sections with dimension lines explaining where a gauge is placed or how a distance is defined.

**Q12: B** — A tab, index entry, or pre-noted page number lets a candidate reach the acceptance table directly without scanning every page.

**Q13: D** — 7/8 in plate falls in the "3/4 in and over" range, so the inspector must apply the limit in that specific thickness-range row.

**Q14: A** — Reinforcement and hi-lo are geometrically different dimensions with independently set limits; comparing one to the other's limit can produce the wrong call.

**Q15: C** — The correct five-step sequence is: name the discontinuity → write the measurement → open to the table → match the row → match the column → compare. Only option C reflects this order.

**Q16: B** — Each discontinuity must be compared to its own row; undercut limits and porosity limits are set independently and cannot be merged into a single comparison.

**Q17: D** — A footnote that halves the main-table limit makes the actual limit stricter; ignoring the footnote means applying a more permissive limit, which can produce an incorrect accept on a rejectable specimen.

**Q18: A** — If accumulated length means the sum of all runs in a zone, treating it as individual run length means only looking at the longest single run — which is smaller than the sum — so runs that collectively exceed the limit appear to pass.

**Q19: C** — In Part B, the examinees use only the supplied specification; all specimens are judged against that single document regardless of joint type, within the scope of what the exam provides [VERIFY whether a single spec covers all specimen types].

**Q20: B** — The specimen is identified as a primary member, so the PM column limits apply directly; SM limits apply only to secondary members.

**Q21: D** — Always applying row 1 means the limit used never matches the actual discontinuity being judged; comparisons are systematically wrong for every non-row-1 discontinuity.

**Q22: A** — Pre-reading definitions gives the inspector the spec's own meaning for each measured dimension, ensuring consistent interpretation throughout the exam.

**Q23: C** — Each dimension has its own acceptance limit; a fillet leg limit, a convexity limit, and a concavity limit are independent — each measured value is compared only to its matching row.

**Q24: B** — Before moving on, every measured dimension must have a recorded call; an unsigned or uncalled measurement is an incomplete report entry.

**Q25: D** — The candidate jumped directly to the first cell without confirming that row 1 matches the discontinuity type and that column 1 matches the applicable loading condition — skipping both the row-match and column-match steps.

\newpage
