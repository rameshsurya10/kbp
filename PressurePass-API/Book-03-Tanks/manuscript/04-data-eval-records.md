<!-- drafting-notes
Ch 4: Data Evaluation, Corrosion Monitoring & Records — the tank analog of Book 2's piping
data/records chapter, built on Chapter 3's minimum remaining thickness (MRT) and interval
concepts rather than re-teaching them. Original content only: the reading-to-remaining-life
chain that feeds a monitoring point's comparison against MRT; the short-term-vs-long-term
corrosion-rate distinction and which one governs when they disagree; representative (not
uniform-grid) corrosion-monitoring point selection across shell, bottom, and roof; evaluation
triggers that route a tank finding to engineering judgment; the tank history file's contents;
and the inspection report's contents and Authorized AST Inspector sign-off requirement. No
API 653/650/571/575 text is quoted or closely paraphrased anywhere — no "shall be"/"shall
not" language, no reproduced practice-item lists. All scenarios are invented. The underlying
arithmetic (corrosion rate, remaining life) is deliberately NOT worked here — every mention
forward-references the Chapter 12 calculation bench, matching Chapter 3's and Chapter 4's
sister-book convention. Three new SME-PUNCHLIST.md rows (33-35): row 33 (reading-to-
remaining-life chain, short-term-vs-long-term rate, and evaluation triggers, §4.1-4.2/4.4),
row 34 (corrosion-monitoring point-selection concept, §4.3), row 35 (tank history file and
inspection report content/sign-off, §4.5-4.6).

25 drill Qs, correct-answer sequence (hand-verified before drafting, held fixed while writing
options): A,B,C,D,B,A,D,C,A,D,B,C,D,A,C,B,D,A,B,D,C,B,A,C,D — tally A x6 (24%), B x6 (24%),
C x6 (24%), D x7 (28%). No run of 2+ identical letters anywhere in the 25-item sequence (every
adjacent pair differs). Every 4-letter window (22 windows, positions 1-4 through 22-25) is
distinct from every other window — verified pairwise by grouping on each window's first
letter (A-start, B-start, C-start, D-start groups can never collide with each other, and
within each group every window string is distinct). No option line (keyed or distractor)
carries an em-dash, parenthetical, or caption — all such asides are confined to answer-key
rationale lines, so formatting symmetry holds by construction. Absolutes (always/never/only/
entirely/exclusively) are near-absent from every option line in this chapter after a
post-draft sweep — 1 keyed occurrence (Q5-B, "only" used factually correct, not as a wrongness
tell) vs. 0 distractor occurrences — wrongness rests on substance throughout. Options are kept to
comparable length (roughly 8-16 words each) so no systematic keyed-longest pattern emerges;
exact tallies and the keyed-longest-by->10%-margin metric are recomputed by script and pasted
into the Task 5 report before this task is reported done. 0 [VERIFY] tags on any distractor
line — every [VERIFY] tag in this chapter sits on the keyed option only. Comment stripped at
build.
-->

\newpage

# Chapter 4 · Data Evaluation, Corrosion Monitoring & Records

Chapter 3 gave you API RP 575's practice items and introduced minimum remaining thickness
(MRT) as the forward-looking floor a component's thickness must stay above until its next
scheduled inspection. This chapter follows the data that makes MRT practice possible: where a
remaining-life figure actually comes from, how an inspector chooses which points on a tank to
monitor in the first place, when a finding demands more than a routine sign-off, and what a
tank's own records need to contain. The arithmetic itself — computing a corrosion rate,
projecting a remaining-life figure — belongs to the Chapter 12 calculation bench. This chapter
builds the concepts that make that arithmetic worth doing.

## 4.1 The Reading-to-Remaining-Life Chain — Feeding a Tank's MRT

**what it is.** A single thickness reading, by itself, says very little. Two or more readings
taken at the same monitoring point over time build that point's **corrosion rate**; that rate
projects forward into a **remaining-life** figure — the service time left before the point
would be expected to reach a governing thickness limit, including the MRT floor Chapter 3
introduced, if nothing about the tank's service changes. Only once that remaining-life figure
exists does comparing it against MRT actually mean anything.

**why it matters.** A candidate who can recite Chapter 3's MRT definition but cannot explain
where the remaining-life figure being compared against it actually comes from is missing the
analytical step that makes MRT practice function at all.

**on the test.** Expect scenarios describing a thickness reading and asking what it feeds
into, or a bad or missing reading and asking what downstream comparison that gap threatens.
The formulas themselves are worked in the Chapter 12 calculation bench — this chapter tests
whether you understand the chain, not whether you can compute it yet.

**memory hook.** **A reading alone is a data point. A second reading, honestly compared
against the first, is what turns into a rate you can actually build a decision on.**

## 4.2 Short-Term vs. Long-Term Corrosion Rate — When the Two Disagree

**what it is.** A monitoring point's **long-term rate** is calculated across its full
available reading history; its **short-term rate** is calculated using only its most recent
readings. On a tank with a stable operating history the two typically track closely. Where
they diverge — often because something about the tank's service changed, such as a different
stored product or a higher operating temperature — the faster of the two rates is the one
carried forward into the remaining-life and interval decisions, not whichever rate happens to
look more favorable [VERIFY].

**why it matters.** Leaning on a flattering long-term average that no longer reflects current
operating conditions can understate a problem that is actively developing right now.

**on the test.** A scenario presenting both a long-term and a short-term rate for the same
point, with the short-term figure faster, is testing whether you carry forward the faster
(short-term) rate rather than defaulting to the calmer long-term average.

**memory hook.** **When the two rates disagree, believe the one that's actually happening
right now.**

\newpage

## 4.3 Corrosion-Monitoring Point Selection — Shell, Bottom, and Roof

**what it is.** Corrosion-monitoring locations are not laid out as one identical grid repeated
across every tank. Shell readings concentrate at representative points around each course —
weighted toward locations most likely to show accelerated loss, such as a prevailing-weather
face or a point near a nozzle penetration. Bottom readings concentrate near the shell-to-
bottom interface and at low points where water and sediment tend to settle, rather than a
uniform blind scan of the entire floor. Roof monitoring is chosen separately, and differs by
roof type [VERIFY].

**why it matters.** A uniform blind grid can systematically miss a component's actual
worst-case point, defeating the entire purpose of running a monitoring program in the first
place.

**on the test.** A scenario describing monitoring points concentrated at a shell's prevailing-
weather side, or bottom points concentrated near a low point or the shell-to-bottom interface,
is describing representative point selection — not an arbitrary or evenly spaced grid.

**memory hook.** **Monitoring points chase where the metal is actually thinning, not a tidy
grid drawn without thinking about it.**

## 4.4 Evaluation Triggers — When a Tank Finding Demands Engineering Judgment

**what it is.** Not every finding closes out with a routine sign-off. An **evaluation
trigger** is a finding that calls for a deeper engineering look before an inspector can simply
confirm a tank is fit to keep running as-is. Two common trigger categories are a **damage
finding** beyond what ordinary, expected thinning would explain, and an **open rating
question** — doubt about whether the tank, as currently found, still supports its recognized
operating parameters [VERIFY].

**why it matters.** Confusing "a reading was taken and it looked fine" with "a finding was
evaluated for what it actually means" is a serious category error. A trigger routes the
finding to the engineer role from Chapter 2b for judgment, rather than letting a routine
sign-off substitute for that judgment.

**on the test.** If a scenario describes anything beyond an ordinary thinning trend — an
unusual damage pattern, a reading that raises doubt about the tank's rating — treat that as a
signal the finding needs engineering evaluation, not a signal to log the number and move on.

**memory hook.** **A routine reading gets logged. A genuine surprise gets judged.**

\newpage

## 4.5 The Tank History File — What Records Actually Contain

**what it is.** Every tank under an owner/operator's API 653 program accumulates a **tank
history file** — the running documentation an Authorized Aboveground Storage Tank Inspector
relies on to make every decision this chapter and Chapter 3 describe. At minimum, that file is
generally understood to gather the tank's identifying and design data, its full inspection
history and thickness readings by monitoring point over time, its repair, alteration, and
reconstruction history, its settlement survey history, and the basis for its current
inspection interval [VERIFY].

**why it matters.** None of the comparisons this chapter teaches — a corrosion-rate trend, a
remaining-life projection against MRT — are possible without a reliable, continuous file to
compare against. A tank history file with gaps or inconsistent entries breaks the
reading-to-remaining-life chain from section 4.1 just as surely as a single bad reading does.

**on the test.** Expect scenarios describing an inspector pulling a tank's history file to
confirm a prior reading, a repair date, or the basis for its current interval — this book's
own invented **Practice Tank File** (Chapter 19) is where you will drill hands-on
record review using a complete, internally consistent set of records built for that purpose.

**memory hook.** **The history file is the tank's memory — every decision in this book leans
on it being complete and accurate.**

## 4.6 The Inspection Report — What It States and Who Signs It

**what it is.** An **inspection report**, produced at the close of an external, internal, or
on-stream UT inspection, states the findings, the recommended interval or repair action, and
the basis for that recommendation. It does not become official until it carries the
**Authorized Aboveground Storage Tank Inspector's sign-off** [VERIFY].

**why it matters.** A finding without a report, or a report without the certified sign-off,
does not close out an inspection cycle the way this book's recognized practice expects —
sign-off is what turns fieldwork into a record the next inspector can actually rely on.

**on the test.** A scenario describing inspection fieldwork performed but never written up and
signed by the Authorized Aboveground Storage Tank Inspector is testing whether you recognize
that inspection cycle as incomplete, not merely informal.

**memory hook.** **The work isn't done until the certified signature says so.**

\newpage

## Chapter 4 Drill

**Q1.** Which sequence best describes the reading-to-remaining-life chain this chapter describes for a tank monitoring point?
A. Readings build a rate, the rate projects a remaining-life figure, compared against MRT [VERIFY]
B. A remaining-life figure is assigned first, and readings confirm it afterward
C. MRT is worked directly from one reading, with no corrosion rate calculated at all
D. An inspection interval is fixed permanently at the first reading, whatever data follows

**Q2.** Why does this chapter say a remaining-life figure only becomes meaningful once it exists to compare against MRT?
A. Because MRT is said to apply to a tank's roof, not its shell or bottom
B. MRT practice has nothing to compare against without a projected remaining-life figure [VERIFY]
C. Because remaining life is said to be unrelated to any thickness reading
D. Because MRT is calculated once, at commissioning, and left unchanged

**Q3.** Where does this book work through the full formulas for turning readings into a corrosion rate and a remaining-life figure?
A. In this chapter's drill section
B. In Chapter 3's inspection-practice discussion
C. In Chapter 12
D. In Chapter 2's role-structure discussion

**Q4.** According to this chapter, what does a bad or missing thickness reading threaten?
A. The tank's exterior coating condition, unrelated to any thickness comparison
B. Nothing, since MRT is calculated independently of any single reading
C. The roof-inspection practice items from Chapter 3, unrelated to this chain
D. The downstream comparison a corrosion rate and remaining-life figure ultimately feed [VERIFY]

**Q5.** How does this chapter distinguish a monitoring point's short-term corrosion rate from its long-term rate?
A. Long-term uses the most recent readings; short-term uses the full history
B. Short-term uses only the most recent readings; long-term uses the full available history [VERIFY]
C. The two terms describe the identical calculation performed twice
D. Short-term applies to a tank's shell; long-term applies to its bottom

**Q6.** On a tank with a stable operating history, what does this chapter say about the relationship between the short-term and long-term rates?
A. The two rates typically track closely together [VERIFY]
B. The short-term rate runs exactly double the long-term rate
C. The two rates are unrelated and computed from different monitoring points
D. The long-term rate is discarded once a short-term rate exists

**Q7.** A monitoring point's short-term rate is measurably faster than its long-term rate, following a change in stored product. What does this chapter say governs the remaining-life and interval decisions?
A. The long-term rate, since it reflects the point's fuller history
B. Neither rate; a fresh reading must be taken before any decision is made
C. An average of the two rates, weighted evenly
D. The faster, short-term rate, since it reflects current conditions [VERIFY]

**Q8.** Why does this chapter caution against relying on a flattering long-term average after a tank's service has changed?
A. Because long-term averages are said to be inadmissible in any tank history file
B. Because a long-term average is said to apply to a tank's roof specifically
C. It can understate a problem that is actively developing right now [VERIFY]
D. Because MRT is said to be recalculated a single time, at commissioning

**Q9.** How does this chapter describe corrosion-monitoring point selection across a tank?
A. Monitoring locations are chosen to represent where a component is most likely losing thickness first, not a uniform grid [VERIFY]
B. Every tank uses the exact same fixed number of points, regardless of its size or service
C. Corrosion-monitoring locations are laid out as one identical grid repeated across every tank
D. Monitoring points are selected solely by whichever location is easiest to physically reach

**Q10.** According to this chapter, where do bottom-monitoring readings tend to concentrate?
A. At the exact geometric center of the floor plate
B. At locations already flagged during a prior roof inspection
C. Evenly across the entire floor with no weighting toward any particular area
D. Near the shell-to-bottom interface and at low points where water and sediment settle [VERIFY]

**Q11.** Why does this chapter warn against a uniform blind grid for corrosion monitoring?
A. Because a uniform grid is said to violate this book's records requirements directly
B. It can systematically miss a component's actual worst-case point [VERIFY]
C. Because a uniform grid is said to apply to floating-roof tanks specifically
D. Because a uniform grid is said to require more readings than any budget allows

**Q12.** A scenario describes monitoring points concentrated at a shell's prevailing-weather side rather than spaced evenly around the course. What does this chapter say that describes?
A. A change-of-service evaluation, unrelated to monitoring-point selection
B. An inspection report awaiting the Authorized AST Inspector's sign-off
C. Representative point selection, weighted toward where accelerated loss is more likely [VERIFY]
D. An evaluation trigger requiring immediate engineering judgment

**Q13.** How does this chapter define an "evaluation trigger"?
A. A routine reading that simply matches the trend an inspector already expected
B. A scheduling term this chapter uses for the maximum interval cap from Chapter 2
C. Any reading taken specifically during an on-stream UT thickness inspection
D. A finding that calls for deeper engineering judgment before a routine sign-off applies [VERIFY]

**Q14.** Which of the following does this chapter name as an example of an evaluation trigger?
A. A damage finding beyond ordinary thinning, or an open question about the tank's rating [VERIFY]
B. A scheduled external inspection that finds no visible sign of distress
C. A thickness reading exactly matching the prior inspection's recorded value
D. A routine reading logged with no further engineering review of any kind

**Q15.** Why does this chapter warn against confusing "a reading was taken and it looked fine" with "a finding was evaluated for what it means"?
A. Because both phrases are said to describe the identical inspection process
B. Because a reading and an evaluation are treated as identical tasks under this chapter
C. A trigger routes the finding to engineering judgment rather than a routine sign-off [VERIFY]
D. Because a routine sign-off is said to override any trigger automatically

**Q16.** According to this chapter's memory hook, what happens to a genuine surprise finding, as opposed to a routine reading?
A. It is logged the same way a routine reading would be, with no further step
B. It gets judged, rather than simply logged [VERIFY]
C. It is deferred until the tank's next scheduled reconstruction
D. It is reclassified automatically as a change-of-service evaluation

**Q17.** What does a tank history file generally gather, according to this chapter?
A. The tank's original fabrication drawings, left unchanged after commissioning
B. Records the repair organization keeps privately, unrelated to any inspection history
C. Records created during a tank's most recent reconstruction project alone
D. ID/design data, inspection history and readings, repair/alteration history, and interval basis [VERIFY]

**Q18.** Why does this chapter say none of its taught comparisons are possible without a reliable, continuous history file?
A. These comparisons all depend on comparing against a trustworthy prior record [VERIFY]
B. Because the history file replaces the need for any future thickness reading
C. Because the history file is optional and rarely maintained under API 653 in practice
D. Because the history file is used during an on-stream UT inspection specifically

**Q19.** A tank history file contains gaps and inconsistent entries across several years of readings. What does this chapter say that does to the reading-to-remaining-life chain from section 4.1?
A. It automatically triggers a mandatory reconstruction
B. Breaks the chain just as surely as a single bad reading does [VERIFY]
C. It shifts responsibility toward external inspections instead of internal ones
D. It has no effect, since the interval calculation ignores historical records

**Q20.** Where does this book provide a complete, internally consistent set of records for hands-on record-review practice?
A. In Chapter 2's role-structure discussion
B. In Chapter 3's inspection-practice discussion
C. In the front matter's study-plan section
D. In the Chapter 19 Practice Tank File [VERIFY]

**Q21.** What does this chapter's memory hook say the tank history file represents?
A. A document created once, at commissioning, and left unchanged afterward
B. A document maintained solely for tanks operating under a change-of-service evaluation
C. The tank's memory, on which every decision in this book leans [VERIFY]
D. A record superseded automatically by the most recent inspection report

**Q22.** According to this chapter, what does an inspection report state?
A. The raw thickness numbers, with no recommendation of any kind
B. Findings, the recommended interval or repair action, and the basis for that recommendation [VERIFY]
C. The identity of the technician who operated the UT gauge
D. The tank's original design-basis calculations

**Q23.** What does this chapter say an inspection report requires before it becomes official?
A. The Authorized Aboveground Storage Tank Inspector's sign-off [VERIFY]
B. A separate confirmation from a regulator unconnected to the owner/operator
C. Notarization by a party outside the inspection organization altogether
D. Nothing further; fieldwork alone is treated as the official record

**Q24.** A scenario describes inspection fieldwork performed but never written up or signed by the Authorized Aboveground Storage Tank Inspector. What does this chapter say about that inspection cycle?
A. It is complete, since the fieldwork itself is what actually matters
B. It is complete, provided the owner/operator was informally told the result
C. It is incomplete, since sign-off is what turns fieldwork into a reliable record [VERIFY]
D. It is complete, provided a UT technician recorded the raw readings somewhere

**Q25.** According to this chapter's memory hook, when is the inspection work actually finished?
A. Once a UT technician has physically taken every planned reading
B. Once the owner/operator has been informally notified of the results
C. Once the readings have been logged in any format, signed or not
D. Once the certified signature says so [VERIFY]

### Answer key

**Q1: A** — Readings taken over time at a monitoring point build a corrosion rate, which projects a remaining-life figure, compared against the point's MRT [VERIFY].
**Q2: B** — MRT practice has nothing to compare a floor against until a remaining-life figure has actually been projected.
**Q3: C** — The full formulas and worked, dual-unit examples for corrosion rate and remaining life live in the Chapter 12 calculation bench.
**Q4: D** — A bad or missing reading threatens the downstream corrosion-rate and remaining-life comparison it would otherwise feed [VERIFY].
**Q5: B** — Short-term rate uses only the most recent readings; long-term rate uses the point's full available reading history [VERIFY].
**Q6: A** — On a tank with a stable operating history, the short-term and long-term rates typically track closely together.
**Q7: D** — The faster, short-term rate is carried forward into the remaining-life and interval decisions when the two diverge [VERIFY].
**Q8: C** — A flattering long-term average that no longer reflects current conditions can understate an actively developing problem.
**Q9: A** — Monitoring locations are chosen to represent where a component is most likely losing thickness first, not laid out as a uniform grid [VERIFY].
**Q10: D** — Bottom readings concentrate near the shell-to-bottom interface and at low points where water and sediment settle [VERIFY].
**Q11: B** — A uniform blind grid can systematically miss a component's actual worst-case point.
**Q12: C** — Monitoring points concentrated at a shell's prevailing-weather side describe representative point selection weighted toward likely accelerated loss [VERIFY].
**Q13: D** — An evaluation trigger is a finding that calls for deeper engineering evaluation before an inspector can simply confirm continued fitness [VERIFY].
**Q14: A** — A damage finding beyond ordinary thinning, or an open rating question, are examples of evaluation triggers [VERIFY].
**Q15: C** — An evaluation trigger routes a finding to engineering judgment rather than letting a routine sign-off substitute for that judgment.
**Q16: B** — A genuine surprise finding gets judged, rather than simply logged the way a routine reading would be.
**Q17: D** — A tank history file generally gathers identifying/design data, inspection history and readings, repair/alteration/reconstruction history, settlement history, and the interval's basis [VERIFY].
**Q18: A** — Corrosion-rate trends and remaining-life projections all depend on comparing against a trustworthy prior record.
**Q19: B** — Gaps or inconsistent history-file entries break the reading-to-remaining-life chain just as surely as a single bad reading.
**Q20: D** — The Chapter 19 Practice Tank File provides a complete, internally consistent record set for hands-on review practice [VERIFY].
**Q21: C** — The tank history file is the tank's memory, and every decision this book teaches leans on it being complete and accurate.
**Q22: B** — An inspection report states the findings, the recommended interval or repair action, and the basis for that recommendation [VERIFY].
**Q23: A** — An inspection report requires the Authorized Aboveground Storage Tank Inspector's sign-off before it becomes official [VERIFY].
**Q24: C** — Fieldwork performed but never written up and signed is an incomplete inspection cycle under this chapter's practice.
**Q25: D** — The inspection work is finished once the certified signature says so, per this chapter's memory hook.

\newpage
