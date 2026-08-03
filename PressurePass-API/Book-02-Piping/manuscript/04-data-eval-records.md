<!-- drafting-notes
Ch 4: Data, Evaluation & Records. Teaches, in fully original words and at concept level only,
the thickness-to-interval data chain for a piping circuit (readings at each CML -> that CML's
corrosion rate -> that CML's remaining life -> the controlling CML feeding the circuit's
interval, tying back to Ch 3's controlling-CML logic); actual vs. required thickness as the
core comparison; corrosion allowance as a shrinking design margin; evaluation triggers (a
damage finding, an open rating question) that call for a deeper engineering look; the piping
circuit record concept; and management-of-change (MOC) awareness for the piping inspector.
Per PP570-DRAFTING-CONVENTIONS.md and the task brief, this chapter deliberately does NOT work
any actual corrosion-rate/remaining-life arithmetic — every mention of the underlying math
explicitly forward-references the Chapter 12 calculation bench, and the records-review drill
work is explicitly forward-referenced to the invented Practice Piping Circuit File
(manuscript/19-practice-piping-file.md, not yet drafted). Real, unconfirmed facts about API
570's evaluation-trigger concept, piping-circuit-record content expectations, and
management-of-change awareness each carry an inline [VERIFY] plus a SME-PUNCHLIST.md row —
three new rows (24-26): the damage/open-rating-question evaluation-trigger claim, the piping
circuit record content claim, and the management-of-change-awareness claim. No API 570 or
ASME text is quoted or closely paraphrased anywhere — no "shall be"/"shall not" language, no
reproduced formula conditions text. All scenarios are invented ("An inspector reviews...", "A
circuit's CML data shows..."). Forward-references to Ch 12 and Ch 19 are internal
book-structure pointers, not real-world facts, and are not [VERIFY]-tagged. 25 drill Qs,
correct-answer spread: A x6, B x6, C x6, D x7 (24%/24%/24%/28%) — sequence (programmatically
verified): B,D,C,D,A,B,C,B,A,B,A,D,B,C,A,B,D,A,D,A,C,D,C,B,C — no run longer than 2 of any
letter; offset self-match rates k=1..4 all under the 40% threshold; no repeated 4-letter
window anywhere. Comment stripped at build.
-->

\newpage

# Chapter 4 · Data, Evaluation & Records

Chapter 3 gave you the piping-specific inspection targets and the interval logic built
around a circuit's controlling CML. This chapter follows the data those inspections produce:
what an inspector does with a thickness reading once it exists, when a finding demands more
than a routine sign-off, and what an inspector's paperwork actually needs to contain. The
arithmetic itself — working a corrosion rate, projecting a remaining life, checking a
calculated interval against a cap — belongs to the Chapter 12 calculation bench. This chapter
builds the concepts that make that arithmetic meaningful, so you understand *what* you are
calculating and *why* before you ever pick up a formula.

## 4.1 The Thickness-to-Interval Chain — Where a Circuit's Numbers Lead

**what it is.** A single thickness reading, by itself, tells you very little. The value
comes from comparing readings taken at the same CML over time: two or more readings at a
shared condition-monitoring location build that CML's **corrosion rate**, that rate projects
that CML's **remaining life**, and — per Chapter 3's controlling-CML logic — the shortest
remaining life among a circuit's CMLs feeds directly into the interval-setting decision for
the whole circuit.

**why it matters.** Each link in this chain depends entirely on the one before it. A
thickness reading taken at the wrong location, or compared against a reading from a
different point on the circuit, corrupts that CML's corrosion rate; a corrupted rate corrupts
the remaining-life projection; a wrong remaining-life figure at the controlling CML corrupts
the interval decision for the entire circuit built on top of it.

**on the test.** Expect scenarios that describe a thickness reading and ask what it feeds
into, or that describe a bad or inconsistent reading and ask what downstream decision that
error threatens. The actual formulas for turning readings into a rate and a remaining-life
figure are worked in the Chapter 12 calculation bench — this chapter tests whether you
understand the chain, not whether you can compute it yet.

**memory hook.** **Reading feeds rate, rate feeds life, life feeds interval — and the
controlling CML decides for the whole circuit.**

## 4.2 Actual Thickness vs. Required Thickness — the Core Comparison

**what it is.** Every evaluation in this chain rests on comparing two numbers for a given
piping component: the **actual thickness** — what a current reading actually measures — and
the **required thickness** — the minimum thickness that component needs to safely hold its
rated pressure. The gap between those two numbers is the working margin an inspector is
tracking over the circuit's service life.

**why it matters.** A component can be corroding steadily and still be perfectly safe, as
long as its actual thickness stays comfortably above its required thickness. The moment that
gap starts closing toward zero, the component is approaching the point where it can no
longer be relied on to hold its rated pressure safely.

**on the test.** When a scenario gives you a current reading and a required-thickness
value, the first move is almost always to compare them directly, not to jump straight to a
rate or an interval calculation — confirming the gap still exists is the foundational check.

**memory hook.** **Actual is what's left, required is the floor — the space between them is
what you're really watching.**

## 4.3 Corrosion Allowance — the Shrinking Design Margin

**what it is.** **Corrosion allowance** is extra thickness a piping component was
originally given, above its bare required thickness, specifically to absorb expected metal
loss over its service life. As a component corrodes in service, that allowance is gradually
consumed — actual thickness shrinks toward required thickness, and the remaining corrosion
allowance is the amount of that original margin still left unused [VERIFY].

**why it matters.** Corrosion allowance is not a permanent safety cushion that resets — it
is a one-time budget set at design time, spent down over the circuit's operating life. A
candidate who treats it as a bottomless buffer misunderstands why an inspector tracks it as
closely as the raw thickness reading itself.

**on the test.** Expect scenarios describing a piping component with a stated design
allowance and a series of readings that show the allowance being consumed over time — the
underlying subtraction and remaining-life math for this concept is worked out in the Chapter
12 calculation bench.

**memory hook.** **Corrosion allowance is a budget, not a battery — once it's spent, it
doesn't recharge.**

## 4.4 Corrosion Rate and Remaining Life — the Circuit's Analytical Engine

**what it is.** **Corrosion rate** describes how fast a component is losing thickness over
time, derived by comparing actual-thickness readings taken at the same CML across a known
time span. **Remaining life** projects that rate forward: given the current actual
thickness, the required thickness, and the corrosion rate, how much service time remains
before the component would be expected to reach its required thickness if nothing changes.
Because a circuit typically carries several CMLs, each one gets its own rate and its own
remaining-life figure before Chapter 3's controlling-CML logic picks the one that governs.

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
before an inspector can simply confirm a piping circuit is fit to keep running as-is. Two
common trigger categories are a **damage finding** (corrosion, cracking, or another
condition beyond what routine thinning alone would explain) and an **open rating question**
(a situation where it becomes unclear whether the circuit, as currently found, can still be
relied on to safely hold its currently recognized pressure and temperature rating) [VERIFY].

**why it matters.** Confusing "we took a reading and it looked fine" with "we found
something and evaluated whether it changes what the circuit can safely do" is a serious
category error. An evaluation trigger routes the finding to the engineer role from Chapter 2
for judgment, rather than letting a routine inspection sign-off substitute for that
judgment.

**on the test.** If a scenario describes anything beyond an ordinary, expected thinning
trend — an unusual damage pattern, a reading that raises doubt about the circuit's rating —
treat that as a signal the finding needs engineering evaluation, not a signal to simply log
the number and move on.

**memory hook.** **A reading gets logged; a trigger gets judged.**

## 4.6 The Piping Circuit Record — What Records an Inspector Actually Keeps

**what it is.** Every circuit under an owner/user's API 570 program accumulates a **piping
circuit record** (sometimes called an inspection or equipment record) — the running
documentation an Authorized Piping Inspector relies on to make every decision this chapter
and Chapter 3 describe. At minimum, that record is generally understood to gather the
circuit's identifying and design information, its inspection history and thickness readings
at each CML over time, its repair, alteration, and rerate history, and the basis for its
current inspection interval [VERIFY].

**why it matters.** None of the comparisons this chapter teaches — actual versus required
thickness, a corrosion rate trend, a remaining-life projection — are possible without a
reliable, continuous record to compare against. A piping circuit record with gaps or
inconsistent entries breaks the thickness-to-interval chain from section 4.1 just as surely
as a single bad reading does.

**on the test.** Expect scenarios that describe an inspector pulling a circuit's record to
confirm a prior reading, a repair date, or the basis for its current interval — this book's
own invented **Practice Piping Circuit File** (Chapter 19) is where you will drill hands-on
record review using a complete, internally consistent set of records built for that purpose.

**memory hook.** **The circuit record is the circuit's memory — every decision in this book
leans on it being complete and accurate.**

## 4.7 Management of Change — Why the Piping Inspector Needs to Know

**what it is.** **Management of change (MOC)** is a facility-level process for formally
reviewing and approving changes to equipment, process conditions, or operating parameters
before those changes are put into effect. A change that looks purely operational — a higher
operating temperature, a different process stream routed through an existing circuit — can
quietly invalidate assumptions a piping inspection program was built on, which is why an
inspector benefits from awareness of a facility's MOC activity even though running the MOC
process itself is not the inspector's job [VERIFY].

**why it matters.** An inspection interval, a corrosion-rate trend, or a rating
determination is only as good as the operating conditions it was based on. If those
conditions change without the inspection program being told, the piping circuit record can
describe a circuit that no longer matches how it is actually being operated.

**on the test.** If a scenario describes a process or operating change at a facility
alongside an inspection question, consider whether that change should have triggered MOC
review, and whether the inspection program's assumptions still hold given the change.

**memory hook.** **A changed process can outrun an unchanged inspection plan — MOC is how a
facility keeps the two in sync.**

\newpage

## Chapter 4 Drill

**Q1.** Which sequence best describes the thickness-to-interval data chain this chapter describes?
A. Remaining life is estimated independently of any thickness data, then a rate is projected backward from it
B. Thickness readings taken over time at a CML build a corrosion rate, which projects a remaining life, which feeds the interval decision [VERIFY]
C. The inspection interval is fixed permanently at first inspection, regardless of later thickness data
D. Corrosion rate is calculated first, and thickness readings are gathered afterward to double-check the interval

**Q2.** Why does this chapter emphasize that each link in the thickness-to-interval chain depends on the one before it?
A. Because the final link in the chain is the one that matters for exam purposes
B. Because corrosion rate and remaining life are unrelated concepts with no shared data
C. Because the interval decision is made independently of every other link in the chain
D. A bad reading corrupts the rate as well as the projection and the interval built on it [VERIFY]

**Q3.** Where does this book work through the full formulas for turning thickness readings into a corrosion rate and a remaining-life figure?
A. In this chapter's drill section
B. In Chapter 3's inspection-practice discussion
C. In Chapter 12
D. In Chapter 2's role-structure discussion

**Q4.** Because a circuit typically carries several CMLs, what happens to each one's corrosion rate and remaining-life figure before an interval is set?
A. The CML nearest the inlet is the one calculated
B. All CMLs are averaged together before any figure is calculated
C. The CML the owner/user selects is the one calculated
D. Each CML gets its own figure before the controlling-CML logic picks the one that governs [VERIFY]

**Q5.** What is the core comparison this chapter says every thickness evaluation rests on?
A. Actual thickness against required thickness for the same component [VERIFY]
B. The current inspection interval against the maximum allowable cap
C. Corrosion rate against remaining life, with no reference to thickness
D. The owner/user's program against the repair organization's quality program

**Q6.** A component's actual thickness is still comfortably above its required thickness, even though it has been corroding steadily. What does this chapter say about that situation?
A. The reading is invalid because corrosion readings must be taken by the engineer personally
B. The component can still be considered safe as long as that gap remains [VERIFY]
C. The component is automatically due for immediate repair regardless of the margin
D. The required thickness value must be recalculated using a different circuit's data

**Q7.** As the gap between actual and required thickness closes toward zero, what does this chapter say that trend signals?
A. That the reading should be discarded as an outlier
B. That the corrosion allowance has automatically been restored
C. Approaching unsafe rated-pressure territory [VERIFY]
D. That the circuit's interval should automatically be extended

**Q8.** What is corrosion allowance, as described in this chapter?
A. The difference between two unrelated circuits' required thickness values
B. Extra thickness originally given to a component above its bare required thickness so it can absorb expected metal loss over its service life [VERIFY]
C. A value that applies to piping inspected using on-stream techniques specifically
D. A permanent safety cushion that resets each time a new reading is taken

**Q9.** As a component corrodes in service, what happens to its remaining corrosion allowance, according to this chapter?
A. Gradually consumed as actual thickness shrinks toward required thickness [VERIFY]
B. It resets to its original design value at every internal inspection
C. It increases automatically over time regardless of corrosion
D. It is unaffected by corrosion and changes after a repair instead

**Q10.** Why does this chapter caution against treating corrosion allowance as a "bottomless buffer"?
A. Because corrosion allowance is identical to the maximum interval cap from Chapter 3
B. Because corrosion allowance is a one-time budget, spent down and never replenished [VERIFY]
C. Because corrosion allowance applies to newly fabricated piping specifically
D. Because corrosion allowance does not exist under API 570

**Q11.** How does this chapter define corrosion rate?
A. How fast thickness is lost over time, based on same-CML comparisons [VERIFY]
B. A value taken directly from the circuit's nameplate rating
C. A fixed value assigned at the time of original piping design
D. The total thickness a component has lost since its original fabrication, regardless of timing

**Q12.** What does "remaining life" project, according to this chapter?
A. The exact calendar date a circuit must be permanently decommissioned
B. The number of qualified technicians assigned to a facility's inspection program
C. The total number of inspections a circuit will undergo over its lifetime
D. Time remaining before required thickness is reached if nothing changes [VERIFY]

**Q13.** This chapter distinguishes understanding a concept from computing it. What does it say about corrosion rate and remaining life at this stage of the book?
A. Remaining life is a real concept; corrosion rate is not used in this book
B. Both concepts matter now for understanding; the arithmetic is worked out in Chapter 12 [VERIFY]
C. Neither concept is tested anywhere in this book
D. Both the concepts and the arithmetic are complete in this chapter, with no further material needed

**Q14.** A scenario asks a candidate to reason about *why* a remaining-life figure changed between two assessments, without asking for a numeric calculation. What does this chapter say about that kind of question?
A. It requires consulting the repair organization's quality program
B. It cannot be answered without first working through Chapter 12's formulas
C. Answered from the concept alone [VERIFY]
D. It is outside the scope of this entire book

**Q15.** What is an "evaluation trigger," as this chapter defines it?
A. A finding that calls for a deeper engineering look before an inspector can simply confirm a circuit is fit to keep running as-is [VERIFY]
B. A routine thickness reading that matches the expected trend exactly
C. Any reading taken using an on-stream inspection technique
D. A scheduling term describing the maximum interval cap from Chapter 3

**Q16.** Which of the following is an example of an evaluation trigger this chapter describes?
A. A scheduled inspection occurring exactly on its calculated interval
B. A damage finding or an open question about the circuit's rating [VERIFY]
C. A routine external inspection finding no visible distress
D. A thickness reading exactly matching the previous reading with no measurable change

**Q17.** Why does this chapter warn against confusing "we took a reading and it looked fine" with "we found something and evaluated what it means"?
A. Because readings and evaluations are typically performed by the same role at the same time
B. Because both phrases describe an identical inspection process with no meaningful difference
C. Because a routine sign-off should not occur once a trigger is present
D. A trigger routes the finding to engineering judgment rather than a routine sign-off [VERIFY]

**Q18.** What is a "piping circuit record," as this chapter describes it?
A. The running documentation an inspector relies on for every decision [VERIFY]
B. A document that exists for circuits operating under risk-based inspection specifically
C. A record maintained solely by the repair organization, unrelated to inspection history
D. A document created once, at the time of a circuit's original fabrication, and left unchanged afterward

**Q19.** Why does this chapter say none of the comparisons it teaches are possible without a reliable, continuous circuit record?
A. Because the circuit record replaces the need for any thickness reading
B. Because the circuit record is optional under API 570 and rarely maintained in practice
C. Because the circuit record is used during an on-stream inspection specifically
D. Because these comparisons all depend on comparing against a trustworthy prior record [VERIFY]

**Q20.** Where does this book provide a complete, internally consistent set of records for hands-on record-review practice?
A. In the Chapter 19 Practice Piping Circuit File [VERIFY]
B. In Chapter 2's role-structure discussion
C. In Chapter 3's inspection-practice discussion
D. In the front matter's study-plan section

**Q21.** A piping circuit record contains gaps or inconsistent entries across several years of readings. What does this chapter say that does to the thickness-to-interval chain from section 4.1?
A. It shifts responsibility toward external inspections instead of internal ones
B. It has no effect, since the interval calculation ignores historical records
C. Breaks the chain just as surely as a single bad reading [VERIFY]
D. It automatically triggers a mandatory rerate

**Q22.** What is management of change (MOC), as this chapter describes it?
A. A synonym for the recertification process described in Chapter 2
B. A repair-organization activity with no owner/user involvement
C. A process used to schedule internal inspections specifically
D. A facility process for approving changes before they take effect [VERIFY]

**Q23.** Why does this chapter say an inspector benefits from awareness of a facility's MOC activity, even though running the MOC process is not the inspector's job?
A. Because MOC activity has no connection to inspection assumptions of any kind
B. Because the inspector is legally required to approve MOC requests personally
C. Because an unreported change can invalidate the program's assumptions [VERIFY]
D. Because MOC review replaces the need for any thickness survey

**Q24.** A facility raises a piping circuit's operating temperature without notifying the inspection program. What risk does this chapter say that situation creates?
A. The corrosion allowance automatically increases to compensate
B. May end up describing a circuit that no longer matches actual operation [VERIFY]
C. The circuit automatically becomes exempt from any future inspection
D. No risk, since operating temperature has no bearing on an inspection program's assumptions

**Q25.** Taken together, what is this chapter's overall theme connecting the thickness-to-interval chain, evaluation triggers, the piping circuit record, and MOC awareness?
A. The circuit record matters; the other three concepts are decorative background
B. Each concept operates in total isolation, with no bearing on any of the others
C. Reliable data, sound judgment, complete records, and change awareness together keep it trustworthy [VERIFY]
D. The four concepts matter during original fabrication, not for an in-service inspection program

\newpage

### Answer key

**Q1: B** — Thickness readings over time at a CML build a corrosion rate, which projects a remaining life, which feeds the circuit's interval decision [VERIFY].
**Q2: D** — A bad or inconsistent reading corrupts the corrosion rate, which corrupts the remaining-life projection, which corrupts the interval decision built on top of it [VERIFY].
**Q3: C** — The full formulas and worked, dual-unit examples for corrosion rate and remaining life live in the Chapter 12 calculation bench.
**Q4: D** — Each CML gets its own corrosion rate and remaining-life figure before Chapter 3's controlling-CML logic picks the one that governs [VERIFY].
**Q5: A** — Every evaluation in this chapter rests on comparing actual thickness against required thickness for the same component.
**Q6: B** — As long as the gap between actual and required thickness remains, the component can still be considered safe.
**Q7: C** — A closing gap between actual and required thickness signals the circuit is approaching a point where it can no longer safely hold its rated pressure.
**Q8: B** — Corrosion allowance is extra thickness given at design time, above bare required thickness, to absorb expected metal loss over service life [VERIFY].
**Q9: A** — Remaining corrosion allowance is gradually consumed as actual thickness shrinks toward required thickness.
**Q10: B** — Corrosion allowance is a one-time design-time budget spent down over service life, not a buffer that replenishes.
**Q11: A** — Corrosion rate is how fast a component loses thickness over time, derived from comparing readings at the same CML across a known time span.
**Q12: D** — Remaining life projects how much service time remains before a component reaches its required thickness at its current corrosion rate, if nothing changes.
**Q13: B** — Both concepts matter for understanding now; the arithmetic itself is worked with full examples in Chapter 12 [VERIFY].
**Q14: C** — A conceptual "why did this change" question can be answered from the concept itself, without performing the Chapter 12 arithmetic.
**Q15: A** — An evaluation trigger is a finding that calls for deeper engineering evaluation before an inspector can simply confirm continued fitness [VERIFY].
**Q16: B** — A damage finding beyond ordinary thinning, or an open rating question, are examples of evaluation triggers [VERIFY].
**Q17: D** — An evaluation trigger routes a finding to engineering judgment rather than letting a routine sign-off substitute for that judgment.
**Q18: A** — A piping circuit record generally gathers identifying/design information, inspection history and thickness readings, repair/alteration/rerate history, and the interval's basis [VERIFY].
**Q19: D** — Actual-vs-required comparisons, corrosion-rate trends, and remaining-life projections all depend on comparing against a trustworthy prior record.
**Q20: A** — The Chapter 19 Practice Piping Circuit File provides a complete, internally consistent record set for hands-on review practice.
**Q21: C** — Gaps or inconsistent circuit-record entries break the thickness-to-interval chain just as surely as a single bad reading.
**Q22: D** — Management of change is a facility-level process for formally reviewing and approving changes to equipment, process conditions, or operating parameters before they take effect [VERIFY].
**Q23: C** — A process or operating change can quietly invalidate an inspection program's assumptions if the program isn't told about it [VERIFY].
**Q24: B** — An unreported operating change can leave the piping circuit record describing a circuit that no longer matches how it is actually being operated.
**Q25: C** — Reliable data, sound evaluation judgment, complete records, and MOC awareness together keep a piping inspection program trustworthy over a circuit's service life.

\newpage
