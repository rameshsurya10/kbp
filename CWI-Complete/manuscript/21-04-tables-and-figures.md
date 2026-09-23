\newpage



\newpage

# Chapter 21 · Reading Tables and Figures

Chapter 19 introduced tables and figures as structural parts of a welding code. Chapter 20
taught you to tab your way to them fast. This chapter closes the gap between *arriving*
at a table or figure and *reading it correctly* — because a fast wrong read is worse on a
timed exam than a slower right one. Every table and figure used in this chapter is
invented for teaching purposes only, built in the same style you will see again, at full
scale, in the Practice Clause Set later in this book (Part 5). Nothing here is a
real D1.1 or API 1104 value.

## 21.1 Entering a Table by Row/Column Intent

**what it is.** Entering a table with intent means deciding, *before* you start scanning,
exactly which parameter identifies your row and which parameter identifies your column —
both pulled from the scenario itself. Only after both are pinned down do you go looking
for the single cell where they intersect.

**why it matters.** A candidate who opens a table and starts scanning cells for a
"familiar-looking number" is gambling. Every large table contains dozens of plausible
values; without a fixed row and column target, a scan finds *a* number fast, but not
reliably the *right* number.

**on the test.** Expect a scenario that supplies two or three identifying details — a
size, a category, a group, a condition — before it asks for a value. Extract the
row-identifying detail and the column-identifying detail from the scenario text first,
in your head or on scratch paper, before your eyes touch the table.

**memory hook.** **Name the row, name the column, then find the cell — never the other
way around.**

## 21.2 Reading a Range and Interpolating

**what it is.** Two different table designs test this skill in different ways:

- A **category-band table** lists rows as ranges — "up to X," "over X to Y," "over Y" —
 and every possible scenario value falls inside exactly one band. Reading it correctly
 means reading the boundary wording precisely: does "over X" include X itself, or start
 just above it?
- A **two-point table** lists specific values only at a few discrete points, with nothing
 printed in between. If your scenario's value falls between two listed points, the
 correct value is found by **linear interpolation** — not by rounding to whichever
 listed point happens to be closer.

**why it matters.** Boundary values and in-between values are where a rushed candidate
loses the most points, because both errors *look* like a completed lookup. A boundary
misread and a skipped interpolation both produce a confident, plausible, wrong number.

**on the test.** Watch for scenario values placed deliberately on or near a stated
boundary, and for two-point tables where the scenario value sits between the printed
rows. Both are tested on purpose, not by accident.

**memory hook.** **On the line, read the wording. Between the lines, do the math.**

## 21.3 Matching a Figure to a Scenario

**what it is.** Matching a figure to a scenario means comparing the scenario's *stated
details* — the joint type, the specific measurement point named — against each
candidate figure's caption and labeled reference points, and selecting the one whose
labels actually match. It does not mean picking whichever figure looks most similar at a
glance.

**why it matters.** Welding codes routinely place several figures that show
visually-similar shapes side by side — a groove joint here, a fillet joint two pages
later, a misalignment diagram further on — each labeling a different reference point.
Two figures can look alike from across the room and label completely different things.

**on the test.** Read the scenario for the *named* point or feature first (root, face,
toe, inner surface, and so on), then scan figure captions and labels for that same
term — not for a shape that merely resembles what you picture in your head.

**memory hook.** **Match the label, not the silhouette.**

## 21.4 Avoiding Column-Slip Errors

**what it is.** A **column-slip** happens when a candidate correctly identifies the right
row, starts sliding a finger or eye across it, and lands one column early or late —
reading a real number, just under the wrong header. It is a distinct error from a
row misread or a missed footnote: the row was right, the column drifted.

**why it matters.** A column-slip is dangerous precisely because it produces a
real, in-range, table-sourced number. Nothing about the result looks wrong on its
face — it simply answers a different question than the one asked.

**on the test.** The fix is physical, not just mental: anchor a fingertip or pointer at
the target column's *header* first, confirm the header text matches what the scenario
asked for, and only then trace straight down that same column to the target row. Do not
let your eye wander across the row hunting for a number that "looks about right."

**memory hook.** **Anchor the header first — then trace straight down, never sideways.**

\newpage

## Worked Examples

The examples below use two invented tables and three invented figure descriptions,
built only for this chapter. None of the values or labels are real code content.

### Table WP-4.1 — Illustrative Minimum Hold Time (minutes) by Category and Treatment Group

| Category | Thickness Range | Group A | Group B | Group C |
|----------|-------------------------|---------|---------|---------|
| I | up to 3/8 in | 10 | 15 | 20 |
| II | over 3/8 in to 3/4 in | 15 | 25 | 35 |
| III | over 3/4 in to 1-1/2 in | 25 | 40 | 55 |
| IV | over 1-1/2 in | 40† | 60 | 80 |

† Category IV, Group A only: add 10 minutes when ambient conditions fall in Temperature
Band 1 (see table note). This footnote applies only to the marked cell — not to the
entire row or the entire column.

### Table WP-4.2 — Illustrative Two-Point Table (Parameter Value by Thickness)

| Thickness (in) | Value |
|-----------------|-------|
| 0.500 | 20 |
| 1.000 | 40 |

No value is printed for thicknesses between 0.500 in and 1.000 in; a value in that range
must be found by linear interpolation (Example 3, below).

### Figures used in this chapter (described, not drawn)

- **Figure WP-4.1 — Groove-Weld Reference Points.** A butt-joint groove weld cross-section
 labeled with Point R (root), Point M (mid-face/crown), and Point T (toe, each side).
- **Figure WP-4.2 — Fillet-Weld Reference Points.** A fillet corner labeled with Point L
 (leg, on each plate), Point H (hypotenuse/face), and Point V (vertex/root).
- **Figure WP-4.3 — Butt-Joint Misalignment Reference.** A butt joint cross-section
 labeled at the inner (root-side) surfaces of both pieces, showing the step-height
 reference point used for a misalignment measurement.

---

### Example 1 — Entering the Table by Row/Column Intent

A scenario describes a Category III component being processed under Treatment Group B.
Before opening Table WP-4.1, the candidate names the target row ("Category III") and the
target column ("Group B") from the scenario text alone. Landing on Table WP-4.1, the
candidate goes straight to the Category III row, then straight to the Group B column,
and reads the intersecting cell.

**Result: 40 minutes.** No other cell in the table was scanned or considered, because the
row and column were fixed before the table was even opened.

---

### Example 2 — Reading a Range at a Boundary

A scenario gives a component thickness of exactly 3/4 in. The candidate must decide
between the Category II row ("over 3/8 in to 3/4 in") and the Category III row ("over
3/4 in to 1-1/2 in"). Reading the boundary wording precisely: "over 3/4 in" **excludes**
3/4 in itself, while "to 3/4 in" in the row above **includes** it as the upper end of
that band.

**Result: 3/4 in belongs to Category II**, not Category III, because the Category II
band's own wording extends up to and including 3/4 in, while Category III only begins
strictly *above* 3/4 in.

---

### Example 3 — Interpolating Between Two Listed Values

A scenario gives a component thickness of 0.75 in, using Table WP-4.2, which lists only
0.500 in (value = 20) and 1.000 in (value = 40), with nothing printed between them. The
candidate applies linear interpolation:

value = 20 + [(0.75 − 0.50) / (1.00 − 0.50)] × (40 − 20) = 20 + (0.5 × 20) = 30

**Result: 30.** Rounding to the nearer listed point (either 20 or 40) would have produced
a wrong answer; the table requires the calculated in-between value.

---

### Example 4 — Catching a Column-Slip Before It Happens

A candidate is reading the Category III row of Table WP-4.1, looking for the Group B
value. Sliding a finger across the row without first anchoring on the Group B header, the
finger lands on the Group C column instead and reads 55 — the wrong value for this
scenario.

Catching the error: before recording 55, the candidate re-anchors a fingertip directly
under the "Group B" header at the top of the table, confirms the header text, and traces
straight down that column to the Category III row.

**Result: 40 (Group B), not 55 (Group C).** The row was correct throughout; only the
column drifted, and re-anchoring on the header — not the row — caught it.

---

### Example 5 — Matching a Figure to a Named Scenario Detail

A scenario asks where the inner-surface step is measured on a butt joint between two
plates of slightly different thickness. Three figures are available on nearby pages:
Figure WP-4.1 (groove-weld root/face/toe points), Figure WP-4.2 (fillet-weld leg/face/
vertex points), and Figure WP-4.3 (butt-joint misalignment reference).

Figures WP-4.1 and WP-4.2 both show butt- or corner-style joints that could look similar
at a glance to an unfamiliar reader, but neither one labels an inner-surface step —
WP-4.1 labels root, face, and toe; WP-4.2 labels leg, face, and vertex. Only Figure WP-4.3
labels the specific inner-surface step reference point the scenario named.

**Result: Figure WP-4.3** is the correct match, selected because its labels — not its
general resemblance to the other two figures — match the scenario's named detail.

\newpage

## Chapter 21 Drill

**Q1.** What is a "column-slip" error?
A. Reading the correct column but landing in the wrong row entirely
B. Skipping a footnote attached to the correct cell
C. Reading the value one column away from the intended column while sliding down a row
D. Misreading a row's stated boundary wording

**Q2.** When two figures show similar-looking joint configurations, what should a
candidate compare to choose correctly between them?
A. Which figure appears first in the numbering sequence
B. Which figure is physically larger on the page
C. The scenario's named measurement point against each figure's labeled reference points, not visual similarity alone
D. Whichever figure sits closest to the relevant table

**Q3.** A thickness value falls exactly on the boundary wording stated between two
adjacent category rows (for example, "up to X" and "over X"). What must a candidate do?
A. Always default to the higher category to be conservative
B. Read the boundary wording precisely — inclusive versus exclusive — to determine which single row governs
C. Skip the table and rely on the clause text alone
D. Average the values found in both rows

**Q4.** Table WP-4.1 marks one cell with a footnote symbol (†). What must a candidate do
before finalizing a value taken from that cell?
A. Read the footnote text and determine whether the stated condition applies to the current scenario before finalizing the value
B. Assume the footnote automatically lowers the value with no further reading
C. Ignore the symbol; footnotes apply only to figures, not tables
D. Use the value from an adjacent, unfootnoted cell instead

**Q5.** A scenario describes a component with a stated thickness and a stated treatment
group. What is the correct first move when entering Table WP-4.1?
A. Scan every cell in the table until a familiar-looking number appears
B. Identify both the thickness category (row) and the treatment group (column) from the scenario before locating the intersecting cell
C. Start with the thickness row only, ignoring the Group column entirely
D. Start with the Group column headers only, ignoring thickness entirely

**Q6.** Why does entering a table with row and column intent already decided save time,
compared to scanning first?
A. It lets a candidate go directly to the one intersecting cell instead of scanning rows and columns that do not apply
B. It removes the need to read any footnotes
C. It guarantees the table has no boundary cases
D. It allows the candidate to skip the figure-matching step entirely

**Q7.** In a category-band table such as Table WP-4.1, how are the row boundaries
typically worded?
A. As a single exact value with no stated range at all
B. As percentages rather than as thickness or size values
C. As footnotes rather than as row labels
D. As bounded ranges such as "up to X" or "over X to Y," where the wording itself determines which side of a boundary belongs to which row

**Q8.** Why is visual similarity alone unreliable for matching a figure to a scenario?
A. Because two figures can look visually similar while showing different joint types or different labeled reference points, so only the labels and scenario details confirm a match
B. Because every figure in a code uses the exact same numbering sequence
C. Because figures are never captioned in a welding code
D. Because figures cannot be distinguished at all under a time limit

**Q9.** Using Table WP-4.2 (0.500 in = 20; 1.000 in = 40), what value corresponds to a
scenario thickness of 0.75 in?
A. 20 — the lower listed value only
B. 40 — the higher listed value only
C. 25 — an incorrect midpoint shortcut
D. 30 — linear interpolation: 20 + (0.75 − 0.50)/(1.00 − 0.50) × (40 − 20) = 30

**Q10.** A candidate's finger drifts one column to the right while reading across Table
WP-4.1's Category III row, landing on the Group C value instead of the intended Group B
value. What is this error called?
A. Row-slip
B. Column-slip
C. Boundary misread
D. Footnote omission

**Q11.** Which figure in this chapter would a candidate consult for the inner-surface
step at a butt joint?
A. Figure WP-4.1
B. Figure WP-4.3 (misalignment/inner-surface step reference)
C. Figure WP-4.2
D. Table WP-4.2

**Q12.** What is the primary purpose of a labeled reference point on a figure, as this
chapter describes it?
A. To state a numeric acceptance limit directly on the figure itself
B. To replace the need for any accompanying table
C. To show precisely where on the joint or specimen a named measurement or feature applies
D. To indicate which annex the figure is filed under

**Q13.** A category-band table states a row as "over 3/8 in to 3/4 in." A scenario
thickness of exactly 3/8 in belongs to which row?
A. The "over 3/8 in to 3/4 in" row, since 3/8 in is the starting point mentioned
B. Both rows simultaneously, using the higher value to be conservative
C. The row that ends at 3/8 in (the "up to 3/8 in" row), because "over" excludes the boundary value itself
D. Neither row; the value must first be rounded up to 1/2 in

**Q14.** A candidate first reads a Category III, Group B value from Table WP-4.1, then
realizes the scenario's actual thickness places it in Category IV instead. What must the
candidate do?
A. Keep the Category III value, since the error falls within an acceptable margin
B. Discard the table entirely and switch to Table WP-4.2 instead
C. Average the Category III and Category IV values
D. Re-enter the table with the corrected thickness, which now falls in Category IV, and re-read the correct row

**Q15.** Why does this chapter recommend confirming the column header's *text*, not just
its position, before reading a value?
A. Because column headers are never printed in a real code table
B. Because table layouts are not identical across every code, and confirming the header text — not just counting columns over — prevents column-slip even in an unfamiliar table
C. Because footnotes are located exclusively inside headers
D. Because header position always matches header text with no exceptions

**Q16.** What is the risk of matching a figure to a scenario by visual similarity alone,
without checking the scenario's stated measurement point?
A. There is no risk; visually similar figures always show the same reference points
B. Visual similarity is the only reliable method and should always be used alone
C. The figure numbering will automatically correct the mismatch
D. The candidate may land on a figure that looks right but labels a different point than the one the scenario is actually asking about

**Q17.** A scenario states a treatment group but gives only a raw dimension, not a named
category. What must the candidate do before opening Table WP-4.1?
A. Convert the raw dimension into the correct category by comparing it against the row boundary wording
B. Use Category I by default whenever a category is not named directly
C. Skip the table since the category is not explicitly stated
D. Contact the exam proctor for clarification before proceeding

**Q18.** Which statement best describes the relationship between reading a range
correctly and avoiding a column-slip error?
A. They are the same error under two different names
B. They are two distinct failure points in the same lookup — one governs which row you land in, the other governs which column you read across — and either alone can produce a wrong value
C. Column-slip affects only rows, never columns
D. Range-reading errors occur only in figures, never in tables

**Q19.** A scenario requires both a table lookup and a figure to fully answer it. What
order does this chapter imply is typical?
A. The figure typically orients the candidate to where a feature or point is located, and the table typically supplies the value that applies there — both are usually needed together
B. The figure is read last, only after the table lookup is fully complete
C. Only the table matters; the figure is optional decoration
D. Only the figure matters; the table is optional decoration

**Q20.** In the worked example where a candidate's finger drifted from the Group B
column into the Group C column while reading the Category III row, what was the correct
recovery step?
A. Accept the Group C value, since it was the first number located
B. Switch to a completely different row
C. Use the average of the Group B and Group C values
D. Re-anchor at the Group B header and trace straight down again, confirming the header text before reading the cell

**Q21.** A scenario gives a thickness of exactly 1.500 in against a row boundary worded
"over 3/4 in to 1-1/2 in." Which category applies?
A. Category III, because "to 1-1/2 in" includes the boundary value itself in that row
B. Category IV, because 1.500 in is the largest value mentioned anywhere in the table
C. Category II, because 1.500 in is closer to 3/4 in than to the next boundary
D. The table does not apply to exact boundary values

**Q22.** What is the single biggest practical reason this chapter treats table-reading
and figure-matching as a combined skill rather than two separate ones?
A. Because figures and tables always share the same page number
B. Because every code merges its tables and figures into one combined appendix
C. Because a realistic Part C scenario often requires locating the right figure to understand where a measurement applies and the right table to learn the limit that applies there — both skills are used together on the same lookup
D. Because footnotes appear exclusively in figures, requiring the two to be cross-checked

### Answer key

**Q1: C** — A column-slip is landing one column away from the intended column while sliding down an otherwise correct row.
**Q2: C** — Matching depends on the scenario's named point against each figure's actual labels, not on which figure merely looks similar.
**Q3: B** — Precise boundary wording (inclusive vs. exclusive) determines which single row a boundary value belongs to.
**Q4: A** — A footnote symbol must be read and evaluated against the current scenario before the cell's value is finalized.
**Q5: B** — Both the row-identifying (thickness category) and column-identifying (treatment group) parameters must be identified from the scenario before the table is entered.
**Q6: A** — Deciding row and column intent first means only the one intersecting cell needs to be located — no scanning of irrelevant rows or columns.
**Q7: D** — Category-band tables use bounded range wording ("up to X," "over X to Y") to assign each possible value to exactly one row.
**Q8: A** — Two figures can resemble each other visually while labeling entirely different reference points, so only the labels (matched against the scenario) confirm the correct figure.
**Q9: D** — 20 + (0.75 − 0.50)/(1.00 − 0.50) × (40 − 20) = 30, the correct linear-interpolation result.
**Q10: B** — Landing on the wrong column while the row remains correct is, by definition, a column-slip.
**Q11: B** — Figure WP-4.3 is the butt-joint misalignment reference figure, labeled at the inner-surface step point.
**Q12: C** — A labeled reference point shows precisely where on a joint or specimen a named measurement or feature applies.
**Q13: C** — "Over 3/8 in" excludes 3/8 in itself, so the boundary value belongs to the row ending "to 3/8 in" instead.
**Q14: D** — A corrected thickness changes which row applies; the table must be re-entered with the corrected category rather than reusing the earlier reading.
**Q15: B** — Confirming header text (not just column position) protects against column-slip, since table layouts are not identical from one code, or one table, to the next.
**Q16: D** — Choosing by visual similarity risks landing on a figure that resembles the right one but labels a different point than the scenario is actually asking about.
**Q17: A** — A raw dimension must be compared against the stated row boundaries to determine the correct category before the table can be entered.
**Q18: B** — Row misreads and column-slips are two separate failure points in the same lookup, and either one alone is enough to produce a wrong value.
**Q19: A** — Figures typically orient the candidate to a feature's location, while tables typically supply the applicable value — the two work together on a single lookup.
**Q20: D** — Re-anchoring at the intended column's header and tracing straight down again, confirming the header text, is the correct recovery from a column-slip.
**Q21: A** — The row wording "over 3/4 in to 1-1/2 in" includes 1-1/2 in as its own upper boundary, so an exact 1.500 in value belongs to that row (Category III).
**Q22: C** — Realistic Part C scenarios frequently require both a figure (to locate a feature) and a table (to learn its limit) on the same lookup, which is why the two skills are taught together.
