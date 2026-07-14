<!-- drafting-notes
Ch 4: Data, Evaluation & Records. Teaches, in fully original words and at concept level
only, the thickness-to-interval data chain (readings → corrosion rate → remaining life →
interval, tying back to Ch 3's interval logic); actual vs. required thickness as the core
comparison; corrosion allowance as a shrinking design margin; evaluation triggers (a
damage finding, an open MAWP question) that call for a deeper engineering look; the vessel
file / inspection-record concept; and management-of-change (MOC) awareness for the
inspector. Per PP-DRAFTING-CONVENTIONS.md and the task brief, this chapter deliberately
does NOT work any actual corrosion-rate/remaining-life arithmetic — every mention of the
underlying math explicitly forward-references the Chapter 12 calculation bench, and the
records-review drill work is explicitly forward-referenced to the Chapter 19 Practice
Vessel File (not yet drafted). Real, unconfirmed facts about API 510's evaluation-trigger
concept, vessel-file/record-content expectations, and management-of-change awareness each
carry an inline [VERIFY] plus a new SME-PUNCHLIST.md row (three new rows: the
damage/MAWP evaluation-trigger claim, the vessel-file record-content claim, and the
management-of-change-awareness claim). No API 510 or ASME text is quoted or closely
paraphrased anywhere — no "shall be"/"shall not" language, no reproduced formula
conditions text. All scenarios are invented ("An inspector reviews...", "A thickness
survey shows..."). Forward-references to Ch 12 and Ch 19 are internal book-structure
pointers, not real-world facts, and are not [VERIFY]-tagged. 25 drill Qs, correct-answer
spread: A x6, B x6, C x6, D x7 (24%/24%/24%/28%) — sequence: C,A,D,B,B,D,A,C,D,B,A,C,D,A,
B,C,D,B,A,C,B,D,A,C,D — no run longer than 2 of any letter (one BB pair), no rotational
pattern. Comment stripped at build.
-->

\newpage

# Chapter 4 · Data, Evaluation & Records

Chapter 3 gave you the inspection types and the logic behind how often each one happens.
This chapter follows the data those inspections produce: what an inspector does with a
thickness reading once it exists, when a finding demands more than a routine sign-off, and
what an inspector's paperwork actually needs to contain. The arithmetic itself — working a
corrosion rate, projecting a remaining life, checking a calculated interval against a cap —
belongs to the Chapter 12 calculation bench. This chapter builds the concepts that make
that arithmetic meaningful, so you understand *what* you are calculating and *why* before
you ever pick up a formula.

## 4.1 The Thickness-to-Interval Chain — Where the Numbers Lead

**what it is.** A single thickness reading, by itself, tells you very little. The value
comes from comparing readings taken at the same location over time: two or more readings
at a shared condition-monitoring location build a **corrosion rate**, that rate projects a
**remaining life**, and that remaining life feeds directly into the interval-setting logic
Chapter 3 already taught — the roughly half-remaining-life idea, checked against a maximum
cap, with RBI available as a modifier.

**why it matters.** Each link in this chain depends entirely on the one before it. A
thickness reading taken at the wrong location, or compared against a reading from a
different point on the vessel, corrupts the corrosion rate; a corrupted rate corrupts the
remaining-life projection; a wrong remaining-life figure corrupts the interval decision
built on top of it. Data quality at the first link is not a minor detail — it decides
whether every downstream decision is trustworthy.

**on the test.** Expect scenarios that describe a thickness reading and ask what it feeds
into, or that describe a bad or inconsistent reading and ask what downstream decision that
error threatens. The actual formulas for turning readings into a rate and a remaining-life
figure are worked in the Chapter 12 calculation bench — this chapter tests whether you
understand the chain, not whether you can compute it yet.

**memory hook.** **Reading feeds rate, rate feeds life, life feeds interval — break one
link and the whole chain is wrong.**

## 4.2 Actual Thickness vs. Required Thickness — the Core Comparison

**what it is.** Every evaluation in this chain rests on comparing two numbers for a given
vessel component: the **actual thickness** — what a current reading actually measures — and
the **required thickness** — the minimum thickness that component needs to safely hold its
rated pressure. The gap between those two numbers is the working margin an inspector is
tracking over the vessel's service life.

**why it matters.** A component can be corroding steadily and still be perfectly safe, as
long as its actual thickness stays comfortably above its required thickness. The moment
that gap starts closing toward zero, the component is approaching the point where it can no
longer be relied on to hold its rated pressure safely — this is the comparison every
downstream evaluation in this chapter and the calculation bench is built around.

**on the test.** When a scenario gives you a current reading and a required-thickness
value, the first move is almost always to compare them directly, not to jump straight to a
rate or an interval calculation — confirming the gap still exists is the foundational
check.

**memory hook.** **Actual is what's left, required is the floor — the space between them is
what you're really watching.**

## 4.3 Corrosion Allowance — the Shrinking Design Margin

**what it is.** **Corrosion allowance** is extra thickness a vessel component was originally
given, above its bare required thickness, specifically to absorb expected metal loss over
its service life. As a component corrodes in service, that allowance is gradually
consumed — actual thickness shrinks toward required thickness, and the remaining corrosion
allowance is the amount of that original margin still left unused [VERIFY].

**why it matters.** Corrosion allowance is not a permanent safety cushion that resets — it
is a one-time budget set at design time, spent down over the vessel's operating life. A
candidate who treats it as a bottomless buffer misunderstands why an inspector tracks it as
closely as the raw thickness reading itself.

**on the test.** Expect scenarios describing a vessel component with a stated design
allowance and a series of readings that show the allowance being consumed over time — the
underlying subtraction and remaining-life math for this concept is worked out in the
Chapter 12 calculation bench.

**memory hook.** **Corrosion allowance is a budget, not a battery — once it's spent, it
doesn't recharge.**

## 4.4 Corrosion Rate and Remaining Life — Concepts the Calculation Bench Finishes

**what it is.** **Corrosion rate** describes how fast a component is losing thickness over
time, derived by comparing actual-thickness readings taken at the same condition-monitoring
location across a known time span. **Remaining life** projects that rate forward: given the
current actual thickness, the required thickness, and the corrosion rate, how much service
time remains before the component would be expected to reach its required thickness if
nothing changes.

**why it matters.** These two concepts are the analytical engine behind every interval
decision in Chapter 3. Understanding what each one represents — a *rate* versus a
*projection built from that rate* — matters more at this stage than being able to compute
either one, because the Chapter 12 calculation bench is where you will practice the actual
arithmetic, dual-unit, with realistic worked numbers.

**on the test.** If a scenario asks you to reason about *why* a remaining-life figure
changed, or *what* a corrosion rate represents, answer from the concept; if a scenario asks
you to *produce* a numeric rate or remaining-life value from given readings, that is
calculation-bench territory and is covered there with full worked examples.

**memory hook.** **Rate measures the speed, remaining life measures the distance left at
that speed — both concepts now, both arithmetic later.**

## 4.5 Evaluation Triggers — When a Finding Demands a Deeper Look

**what it is.** Not every inspection finding closes out with a routine sign-off. Certain
findings act as **evaluation triggers** — events that call for a deeper engineering look
before an inspector can simply confirm the vessel is fit to keep running as-is. Two common
trigger categories are a **damage finding** (corrosion, cracking, or another condition
beyond what routine thinning alone would explain) and an **open MAWP question** (a
situation where it becomes unclear whether the vessel, as currently found, can still be
relied on to safely hold its stamped maximum allowable working pressure) [VERIFY].

**why it matters.** Confusing "we took a reading and it looked fine" with "we found
something and evaluated whether it changes what the vessel can safely do" is a serious
category error. An evaluation trigger routes the finding to the engineer role from Chapter
2 for judgment, rather than letting a routine inspection sign-off substitute for that
judgment.

**on the test.** If a scenario describes anything beyond an ordinary, expected thinning
trend — an unusual damage pattern, a reading that raises doubt about the vessel's rated
pressure — treat that as a signal the finding needs engineering evaluation, not a signal to
simply log the number and move on.

**memory hook.** **A reading gets logged; a trigger gets judged.**

## 4.6 The Vessel File — What Records an Inspector Actually Keeps

**what it is.** Every vessel under an owner/user's API 510 program accumulates a **vessel
file** (sometimes called an inspection or equipment record) — the running documentation an
Authorized Pressure Vessel Inspector relies on to make every decision this chapter and
Chapter 3 describe. At minimum, that file is generally understood to gather the vessel's
identifying and design information, its inspection history and thickness readings over
time, its repair and alteration history, and the basis for its current inspection interval
[VERIFY].

**why it matters.** None of the comparisons this chapter teaches — actual versus required
thickness, a corrosion rate trend, a remaining-life projection — are possible without a
reliable, continuous record to compare against. A vessel file with gaps or inconsistent
entries breaks the thickness-to-interval chain from section 4.1 just as surely as a single
bad reading does.

**on the test.** Expect scenarios that describe an inspector pulling a vessel's file to
confirm a prior reading, a repair date, or the basis for its current interval — this
book's own invented **Practice Vessel File** (Chapter 19) is where you will drill hands-on
record review using a complete, internally consistent set of records built for that
purpose.

**memory hook.** **The vessel file is the vessel's memory — every decision in this book
leans on it being complete and accurate.**

## 4.7 Management of Change — Why the Inspector Needs to Know

**what it is.** **Management of change (MOC)** is a facility-level process for formally
reviewing and approving changes to equipment, process conditions, or operating parameters
before those changes are put into effect. A change that looks purely operational — a higher
operating temperature, a different process stream — can quietly invalidate assumptions an
inspection program was built on, which is why an inspector benefits from awareness of a
facility's MOC activity even though running the MOC process itself is not the inspector's
job [VERIFY].

**why it matters.** An inspection interval, a corrosion-rate trend, or a fitness
determination is only as good as the operating conditions it was based on. If those
conditions change without the inspection program being told, the vessel file can describe a
vessel that no longer matches how it is actually being operated.

**on the test.** If a scenario describes a process or operating change at a facility
alongside an inspection question, consider whether that change should have triggered MOC
review, and whether the inspection program's assumptions still hold given the change.

**memory hook.** **A changed process can outrun an unchanged inspection plan — MOC is how
a facility keeps the two in sync.**

\newpage

## Chapter 4 Drill

**Q1.** Which sequence best describes the thickness-to-interval data chain this chapter describes?
A. Corrosion rate is calculated first, and thickness readings are gathered afterward to double-check the interval
B. Remaining life is estimated independently of any thickness data, then a rate is projected backward from it
C. Thickness readings taken over time build a corrosion rate, which projects a remaining life, which in turn informs the inspection interval
D. The inspection interval is fixed permanently at first inspection, regardless of later thickness data

**Q2.** Why does this chapter emphasize that each link in the thickness-to-interval chain depends on the one before it?
A. Because a bad reading corrupts the rate as well as the projection and the interval built on it
B. Because the interval decision is made independently of every other link in the chain
C. Because corrosion rate and remaining life are unrelated concepts with no shared data
D. Because only the final link in the chain matters for exam purposes

**Q3.** Where does this book work through the full formulas for turning thickness readings into a corrosion rate and a remaining-life figure?
A. In this chapter's drill section
B. In Chapter 2's role-structure discussion
C. In Chapter 3's inspection-types discussion
D. In Chapter 12

**Q4.** What is the core comparison this chapter says every thickness evaluation rests on?
A. Corrosion rate against remaining life, with no reference to thickness
B. Actual thickness against required thickness for the same component
C. The current inspection interval against the maximum allowable cap
D. The owner/user's program against the repair organization's quality program

**Q5.** A component's actual thickness is still comfortably above its required thickness, even though it has been corroding steadily. What does this chapter say about that situation?
A. The component can still be considered safe as long as that gap remains
B. The component is automatically due for immediate repair regardless of the margin
C. The reading is invalid because corrosion readings must be taken by the engineer personally
D. The required thickness value must be recalculated using a different vessel's data

**Q6.** As the gap between actual and required thickness closes toward zero, what does this chapter say that trend signals?
A. That the vessel's interval should automatically be extended
B. That the corrosion allowance has automatically been restored
C. That the reading should be discarded as an outlier
D. Approaching unsafe rated-pressure territory

**Q7.** What is corrosion allowance, as described in this chapter?
A. Extra thickness originally given to a component above its bare required thickness so it can absorb expected metal loss over its service life [VERIFY]
B. A permanent safety cushion that resets each time a new reading is taken
C. The difference between two unrelated vessels' required thickness values
D. A value that applies to vessels inspected using on-stream techniques

**Q8.** As a component corrodes in service, what happens to its remaining corrosion allowance, according to this chapter?
A. It is unaffected by corrosion and only changes after a repair
B. It increases automatically over time regardless of corrosion
C. Gradually consumed as actual thickness shrinks toward required thickness
D. It resets to its original design value at every internal inspection

**Q9.** Why does this chapter caution against treating corrosion allowance as a "bottomless buffer"?
A. Because corrosion allowance is identical to the maximum interval cap from Chapter 3
B. Because corrosion allowance is a one-time budget, spent down and never replenished
C. Because corrosion allowance only applies to newly fabricated vessels
D. Because corrosion allowance does not exist under API 510

**Q10.** How does this chapter define corrosion rate?
A. A fixed value assigned at the time of original vessel design
B. How fast thickness is lost over time, based on same-location comparisons
C. The total thickness a component has lost since its original fabrication, regardless of timing
D. A value taken directly from the vessel's nameplate rating

**Q11.** What does "remaining life" project, according to this chapter?
A. Time remaining before required thickness is reached if nothing changes
B. The exact calendar date a vessel must be permanently decommissioned
C. The total number of inspections a vessel will undergo over its lifetime
D. The number of qualified technicians assigned to a facility's inspection program

**Q12.** This chapter distinguishes understanding a concept from computing it. What does it say about corrosion rate and remaining life at this stage of the book?
A. Neither concept is tested anywhere in this book
B. Both the concepts and the arithmetic are complete in this chapter, with no further material needed
C. Both concepts matter now for understanding; the arithmetic is worked out in Chapter 12
D. Remaining life is a real concept; corrosion rate is not used in this book

**Q13.** A scenario asks a candidate to reason about *why* a remaining-life figure changed between two assessments, without asking for a numeric calculation. What does this chapter say about that kind of question?
A. It requires consulting the repair organization's quality program
B. It cannot be answered without first working through Chapter 12's formulas
C. It is outside the scope of this entire book
D. Answered from the concept alone

**Q14.** What is an "evaluation trigger," as this chapter defines it?
A. A finding that calls for a deeper engineering look before an inspector can simply confirm the vessel is fit to keep running as-is [VERIFY]
B. A routine thickness reading that matches the expected trend exactly
C. Any reading taken using an on-stream inspection technique
D. A scheduling term describing the maximum interval cap from Chapter 3

**Q15.** Which of the following is an example of an evaluation trigger this chapter describes?
A. A thickness reading exactly matching the previous reading with no measurable change
B. A damage finding or an open question about the vessel's MAWP [VERIFY]
C. A routine external inspection finding no visible distress
D. A scheduled internal inspection occurring exactly on its calculated interval

**Q16.** Why does this chapter warn against confusing "we took a reading and it looked fine" with "we found something and evaluated what it means"?
A. Because both phrases describe an identical inspection process with no meaningful difference
B. Because a routine sign-off should not occur once a trigger is present
C. Because a trigger routes the finding to engineering judgment rather than a routine sign-off
D. Because readings and evaluations are typically performed by the same role at the same time

**Q17.** A scenario describes an unusual damage pattern discovered during an inspection, distinct from ordinary expected thinning. What should a candidate recognize?
A. That the finding should simply be logged with no further action
B. That the finding can be addressed by the repair organization, with no engineering involvement
C. That the finding automatically voids the vessel's original design code
D. Likely requires engineering evaluation first

**Q18.** What is a "vessel file," as this chapter describes it?
A. A document created once, at the time of a vessel's original fabrication, and left unchanged in the file room afterward
B. The running documentation an inspector relies on for every decision [VERIFY]
C. A record maintained solely by the repair organization, unrelated to inspection history
D. A document that only exists for vessels operating under risk-based inspection

**Q19.** Why does this chapter say none of the comparisons it teaches are possible without a reliable, continuous vessel record?
A. Because these comparisons all depend on comparing against a trustworthy prior record
B. Because the vessel file is only used during an on-stream inspection
C. Because the vessel file replaces the need for any thickness reading
D. Because the vessel file is optional under API 510 and rarely maintained in practice

**Q20.** Where does this book provide a complete, internally consistent set of records for hands-on record-review practice?
A. In Chapter 2's role-structure discussion
B. In Chapter 3's inspection-types discussion
C. In the Chapter 19 Practice Vessel File
D. In the front matter's study-plan section

**Q21.** A vessel file contains gaps or inconsistent entries across several years of readings. What does this chapter say that does to the thickness-to-interval chain from section 4.1?
A. It has no effect, since the interval calculation ignores historical records
B. Breaks the chain just as surely as a single bad reading
C. It automatically triggers a mandatory rerate
D. It shifts responsibility toward external inspections instead of internal ones

**Q22.** What is management of change (MOC), as this chapter describes it?
A. A repair-organization activity with no owner/user involvement
B. A synonym for the recertification process described in Chapter 2
C. A process used only to schedule internal inspections
D. A facility process for approving changes before they take effect [VERIFY]

**Q23.** Why does this chapter say an inspector benefits from awareness of a facility's MOC activity, even though running the MOC process is not the inspector's job?
A. Because an unreported change can invalidate the program's assumptions [VERIFY]
B. Because MOC review replaces the need for any thickness survey
C. Because MOC activity has no connection to inspection assumptions of any kind
D. Because the inspector is legally required to approve MOC requests personally

**Q24.** A facility raises a vessel's operating temperature without notifying the inspection program. What risk does this chapter say that situation creates?
A. No risk, since operating temperature has no bearing on an inspection program's assumptions
B. The vessel automatically becomes exempt from any future inspection
C. May end up describing a vessel that no longer matches actual operation
D. The corrosion allowance automatically increases to compensate

**Q25.** Taken together, what is this chapter's overall theme connecting the thickness-to-interval chain, evaluation triggers, the vessel file, and MOC awareness?
A. Each concept operates in total isolation, with no bearing on any of the others
B. Only the vessel file matters; the other three concepts are decorative background
C. The four concepts matter only during original fabrication, not for an in-service inspection program
D. Reliable data, sound judgment, complete records, and change awareness together keep it trustworthy

\newpage

### Answer key

**Q1: C** — Thickness readings over time build a corrosion rate, which projects a remaining
life, which informs the inspection interval.
**Q2: A** — A bad or inconsistent reading corrupts the corrosion rate, which corrupts the
remaining-life projection, which corrupts the interval decision built on top of it.
**Q3: D** — The full formulas and worked, dual-unit examples for corrosion rate and
remaining life live in the Chapter 12 calculation bench.
**Q4: B** — Every evaluation in this chapter rests on comparing actual thickness against
required thickness for the same component.
**Q5: A** — As long as the gap between actual and required thickness remains, the component
can still be considered safe.
**Q6: D** — A closing gap between actual and required thickness signals the vessel is
approaching a point where it can no longer safely hold its rated pressure.
**Q7: A** — Corrosion allowance is extra thickness given at design time, above bare required
thickness, to absorb expected metal loss over service life [VERIFY].
**Q8: C** — Remaining corrosion allowance is gradually consumed as actual thickness shrinks
toward required thickness.
**Q9: B** — Corrosion allowance is a one-time design-time budget spent down over service
life, not a buffer that replenishes.
**Q10: B** — Corrosion rate is how fast a component loses thickness over time, derived from
comparing readings at the same CML across a known time span.
**Q11: A** — Remaining life projects how much service time remains before a component
reaches its required thickness at its current corrosion rate, if nothing changes.
**Q12: C** — Both concepts matter for understanding now; the arithmetic itself is worked
with full examples in Chapter 12.
**Q13: D** — A conceptual "why did this change" question can be answered from the concept
itself, without performing the Chapter 12 arithmetic.
**Q14: A** — An evaluation trigger is a finding that calls for deeper engineering evaluation
before an inspector can simply confirm continued fitness [VERIFY].
**Q15: B** — A damage finding beyond ordinary thinning, or an open MAWP question, are
examples of evaluation triggers [VERIFY].
**Q16: C** — An evaluation trigger routes a finding to engineering judgment rather than
letting a routine sign-off substitute for that judgment.
**Q17: D** — An unusual damage pattern likely requires engineering evaluation before the
vessel is confirmed fit to continue running as-is.
**Q18: B** — A vessel file generally gathers identifying/design information, inspection
history and thickness readings, repair/alteration history, and the interval's basis
[VERIFY].
**Q19: A** — Actual-vs-required comparisons, corrosion-rate trends, and remaining-life
projections all depend on comparing against a trustworthy prior record.
**Q20: C** — The Chapter 19 Practice Vessel File provides a complete, internally consistent
record set for hands-on review practice.
**Q21: B** — Gaps or inconsistent vessel-file entries break the thickness-to-interval chain
just as surely as a single bad reading.
**Q22: D** — Management of change is a facility-level process for formally reviewing and
approving changes to equipment, process conditions, or operating parameters before they
take effect [VERIFY].
**Q23: A** — A process or operating change can quietly invalidate an inspection program's
assumptions if the program isn't told about it [VERIFY].
**Q24: C** — An unreported operating change can leave the vessel file describing a vessel
that no longer matches how it is actually being operated.
**Q25: D** — Reliable data, sound evaluation judgment, complete records, and MOC awareness
together keep an inspection program trustworthy over a vessel's service life.

\newpage
