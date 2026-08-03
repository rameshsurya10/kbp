<!-- drafting-notes
Ch 3: Piping-Component Inspection Practice (API RP 574) & Interval-Setting Logic. Teaches, in
fully original words, the piping-specific inspection-practice concepts that distinguish this
book from Book 1's vessel-focused RP 572 chapter: injection points, deadlegs, corrosion under
insulation (CUI) at piping-specific geometry, soil-to-air interfaces on buried piping,
small-bore and threaded connections, CML placement logic for a piping circuit, consistent
thickness-measurement practice, and API 570's half-remaining-life-plus-cap interval logic
applied at the circuit/controlling-CML level, with RBI as a modifier. Per
PP570-DRAFTING-CONVENTIONS.md, the LOGIC is taught in original words; any RP 574-sourced
practice claim or API 570 interval-logic claim carries an inline [VERIFY] plus a
SME-PUNCHLIST.md row — this chapter adds four new rows (20-23): injection
points/deadlegs/small-bore as high-risk RP 574 practice areas, CUI-in-piping targeting at
piping-specific geometry plus soil-to-air interfaces, CML-placement/thickness-measurement
practice, and the circuit-level/controlling-CML interval-setting-plus-RBI-modifier logic. No
API 570 or RP 574 text is quoted or closely paraphrased anywhere — no "shall be"/"shall not"
language. All scenarios are invented ("An inspector walks down...", "A circuit's CML data
shows..."). 35 drill Qs, correct-answer spread: A x9, B x9, C x8, D x9 (25.7%/25.7%/22.9%/
25.7%) — sequence (programmatically verified against the final file):
D,B,D,A,D,B,A,A,D,C,C,D,C,B,D,A,C,A,D,A,B,D,A,B,B,C,A,C,B,C,B,B,A,C,D — max same-letter run 2;
offset self-match rates k=1..4: 11.8%/24.2%/25.0%/38.7%, all under the 40% threshold; no
repeated 4-letter window anywhere (checked exhaustively). Comment stripped at build.
-->

\newpage

# Chapter 3 · Piping-Component Inspection Practice & Interval Logic

Chapter 2 gave you the code's cast of roles. This chapter gives the Authorized Piping
Inspector's actual field toolkit — the specific piping-component conditions that RP 574
practice targets, and the logic that turns a circuit's data into an inspection interval.
This is the chapter that separates piping inspection from vessel inspection: a vessel is
one large, mostly uniform shell, while a piping circuit is a long, geometrically varied run
with dozens of localized places corrosion prefers to concentrate. Both halves of the exam
lean on this chapter — the closed-book half tests whether you recognize these locations and
the interval logic cold, and the calculation bench in Part 3 later builds the arithmetic on
top of the framework this chapter lays down.

## 3.1 Injection Points — Where Chemicals Enter the Line

**what it is.** An **injection point** is the location where a chemical — a corrosion
inhibitor, a neutralizer, a biocide, or a similar treatment — is introduced into a piping
circuit through a small nozzle or quill. The nozzle itself and the pipe wall immediately
downstream see concentrated, often turbulent chemical contact distinct from the general
condition of the rest of the line, making that specific zone a localized high-corrosion-risk
spot [VERIFY].

**why it matters.** A circuit-wide corrosion rate can look entirely benign while the small
area at and just downstream of an injection point corrodes far faster than the rest of the
run. Treating an injection point like any other length of straight pipe misses exactly the
spot most likely to actually fail first.

**on the test.** If a scenario describes a nozzle where a chemical is added to a line,
expect the question to test whether you recognize that location as warranting heightened
inspection attention distinct from the surrounding pipe.

**memory hook.** **Where the chemical goes in is where the pipe wall pays the price
first.**

## 3.2 Deadlegs — Stagnant Segments

**what it is.** A **deadleg** is a branch or segment of piping that no longer carries
continuous flow — a capped stub, an out-of-service bypass, or an infrequently used drain.
Because flow isn't sweeping through it, stagnant conditions let corrosion products, water,
and solids settle inside a deadleg in ways an actively flowing line would not
experience [VERIFY].

**why it matters.** A deadleg's corrosion behavior can diverge sharply from the active
header it branches off of, so assuming the header's inspection history or condition applies
equally to its deadleg is unreliable — the deadleg needs its own targeted look.

**on the test.** If a scenario describes a capped, rarely used, or out-of-service branch
stubbed off an active line, expect the question to test whether you recognize it as a
deadleg needing separate inspection attention rather than an extension of the active line's
condition.

**memory hook.** **A deadleg doesn't move — and neither does what settles inside it.**

## 3.3 Corrosion Under Insulation on Piping — A Special, Localized Case

**what it is.** **Corrosion under insulation (CUI)** on piping targets the same hidden
mechanism covered for vessels, but concentrates at piping-specific geometry: elbows, tees,
pipe supports, and any point where the insulation jacketing has been breached or
compromised — a caulking failure, a damaged jacket seam — letting moisture in behind an
intact-looking exterior [VERIFY].

**why it matters.** Piping's length and the sheer number of fittings, supports, and jacket
seams along a typical run create far more potential breach points per linear foot than a
single vessel shell does, so CUI risk on piping is spread across many localized spots rather
than concentrated in one place.

**on the test.** If a scenario describes corrosion discovered near an elbow, a support
saddle, or an insulation seam under jacketing that looked intact, expect that scenario to be
testing the piping-specific CUI concept.

**memory hook.** **On piping, CUI hides at every seam, elbow, and support saddle — not
just one shell.**

## 3.4 Soil-to-Air Interfaces — Where Buried Piping Meets the Atmosphere

**what it is.** A **soil-to-air interface** is the transition zone where buried piping
emerges from soil into the open air. That zone experiences a distinct combination of
moisture retention carried up from the soil side and ordinary atmospheric exposure on the
air side, making it a corrosion hot spot separate from either fully buried piping or fully
aboveground piping [VERIFY].

**why it matters.** Because the zone is neither purely buried — where cathodic protection
and buried-piping practices might apply — nor purely aboveground — where a routine external
walk-around would normally look — it is easy for a soil-to-air interface to fall outside
both programs' normal attention unless it is specifically targeted.

**on the test.** If a scenario describes corrosion discovered right where a line exits the
ground, expect the question to test whether you recognize the soil-to-air interface as
needing its own targeted inspection rather than assuming either the buried or the
aboveground program already covers it.

**memory hook.** **The ground line is where two different corrosion worlds meet — check it
on purpose.**

## 3.5 Small-Bore and Threaded Connections — High Failure-Rate Points

**what it is.** **Small-bore piping** — generally the smallest nominal sizes present on a
circuit — and **threaded connections** carry thinner walls and mechanical joints with less
inherent margin than a larger welded run, making them disproportionately prone to failure
from vibration, thermal cycling, and corrosion relative to their small size [VERIFY].

**why it matters.** A small-bore connection failing releases the same process fluid a large
line would, but its small size makes it easy to under-inspect on the assumption that
"small" means "minor" — a costly assumption when the connection is the weakest point on the
circuit.

**on the test.** If a scenario describes a small vent, drain, or instrument connection
branching off a larger line, expect the question to test whether you recognize that
connection as warranting inspection attention disproportionate to its physical size.

**memory hook.** **Small in diameter, not small in consequence.**

## 3.6 CML Placement Logic for a Piping Circuit

**what it is.** Selecting condition-monitoring locations for a piping circuit means
choosing points that represent where the circuit is actually most likely to lose
thickness — injection points, deadlegs, elbows and tees where flow changes direction,
soil-to-air interfaces, and the other locations this chapter has already flagged — rather
than spreading points evenly along convenient, unremarkable straight runs [VERIFY].

**why it matters.** A CML grid built only around easily accessible straight-run locations
can miss exactly the localized spots — an injection point, an elbow, a deadleg — most
likely to actually become the circuit's failure point.

**on the test.** If a scenario contrasts CMLs placed at "convenient" locations against CMLs
placed at "the locations most likely to show loss," expect the question to be testing
whether you recognize that representative placement matters more than convenience.

**memory hook.** **Put the CML where the pipe is actually likely to fail, not just where
it's easy to reach.**

## 3.7 Thickness-Measurement Practice — Keeping Readings Comparable

**what it is.** Consistent **thickness-measurement practice** means using the same
ultrasonic technique, the same marked CML, and comparable surface preparation every time a
reading is taken, so that readings collected years apart at a single location are genuinely
comparable [VERIFY]. General practice also calls for taking enough readings at each CML to
represent the true condition there, rather than relying on one potentially unrepresentative
spot reading.

**why it matters.** Inconsistent technique or surface preparation can introduce
reading-to-reading variation that looks like a corrosion trend when it is really measurement
noise — undermining every downstream corrosion-rate and interval decision built on that
data.

**on the test.** If a scenario describes a sudden jump or drop in a reading history with no
plausible corrosion explanation, expect the question to be testing whether you recognize a
measurement-practice inconsistency as the more likely explanation than genuine metal loss.

**memory hook.** **A trend is only real if the measurement method didn't change along with
the metal.**

## 3.8 Interval-Setting Logic for a Piping Circuit — the Controlling CML

**what it is.** The half-remaining-life idea introduced in this book's inspection-interval
teaching applies directly to piping: setting the next inspection interval at roughly half a
circuit's calculated remaining life, bounded by a maximum interval cap the calculated
half-life is not allowed to exceed [VERIFY]. Because a circuit typically contains multiple
CMLs, the **controlling CML** — the one with the shortest calculated remaining life — is
what actually drives the interval decision for the whole circuit, not an average across all
of the circuit's CMLs.

**why it matters.** Using a circuit-wide average remaining life instead of the controlling
CML can produce an interval that looks acceptable on paper while missing the one location
actually closing in on its required thickness.

**on the test.** If a scenario gives several CMLs' individual remaining-life figures for one
circuit and asks which figure sets the governing interval, expect the answer to be the
shortest — controlling — figure among them, not an average.

**memory hook.** **One weak CML sets the whole circuit's clock — not the average of the
healthy ones.**

## 3.9 RBI as an Interval Modifier for Piping

**what it is.** As with vessels, a documented **risk-based inspection (RBI)** program can
serve as an accepted alternative basis, or modifier, layered on top of the
half-remaining-life-plus-cap logic for a piping circuit — adjusting inspection type and
interval based on the assessed likelihood and consequence of failure rather than applying a
flat, one-size-fits-all schedule [VERIFY].

**why it matters.** Piping circuits vary enormously in both damage-mechanism exposure and
consequence of failure — a small utility line and a high-pressure hydrocarbon header do not
carry the same risk — and RBI is the formal mechanism that recognizes that difference for
piping specifically.

**on the test.** If a scenario describes a documented risk assessment adjusting a piping
circuit's interval away from the generic default, expect that to be invoking RBI as a
modifier layered on the base logic, not a way to bypass the underlying interval logic
altogether.

**memory hook.** **RBI adjusts the piping interval to the real risk — it doesn't replace
the underlying logic.**

\newpage

## Chapter 3 Drill

**Q1.** What is an injection point, as this chapter describes it?
A. The single point along a piping circuit located farthest from any active flow path
B. A location selected at random for a routine, unscheduled thickness reading
C. A deadleg stub off the header that has since been permanently capped off
D. Where a chemical enters a piping circuit through a small nozzle [VERIFY]

**Q2.** Why does this chapter say a circuit-wide corrosion rate can look benign even when an injection point is corroding much faster?
A. Because injection points are located outside the circuit being measured by definition
B. The small localized zone can corrode faster than the surrounding average reflects
C. Because injection points are excluded from all circuit-level calculations by definition
D. Because chemical injection reduces the corrosion rate of the surrounding pipe

**Q3.** A scenario describes a nozzle where a corrosion inhibitor is added to a line. What does this chapter say that location warrants?
A. No different treatment than any other section of straight pipe
B. Treatment identical to a deadleg, since both involve a branch connection
C. Removal from the circuit's CML program altogether
D. Heightened inspection attention distinct from the surrounding pipe [VERIFY]

**Q4.** According to this chapter's memory hook, what determines where a pipe wall is most likely to suffer first at an injection point?
A. Where the chemical enters the line [VERIFY]
B. Wherever the circuit's CML grid happens to already be placed
C. The farthest point downstream from the nozzle, regardless of flow
D. The point where the circuit was most recently repaired

**Q5.** What is a deadleg, as this chapter defines it?
A. A location where a chemical is injected into an active circuit
B. The controlling CML on a piping circuit
C. An elbow or tee where flow changes direction
D. A branch or segment of piping that no longer carries continuous flow [VERIFY]

**Q6.** Why do stagnant conditions inside a deadleg matter for inspection, according to this chapter?
A. Because stagnant conditions eliminate the need for any thickness reading
B. Corrosion products, water, and solids can settle there unlike in a flowing line [VERIFY]
C. Because deadlegs are removed from service before an inspection occurs
D. Because a deadleg automatically shares the exact corrosion rate of its parent header

**Q7.** A scenario describes a capped, rarely used branch stubbed off an active header. What does this chapter caution against assuming?
A. That a deadleg's condition can be assumed from the active header's inspection history [VERIFY]
B. That the branch is a small-bore connection rather than a deadleg
C. That the branch requires no CML of its own under any circumstances
D. That the branch is governed by a different code than the active header

**Q8.** According to this chapter's memory hook, what characterizes a deadleg?
A. It doesn't move, and neither does what settles inside it [VERIFY]
B. It moves faster than the rest of the circuit
C. It is located specifically at a soil-to-air interface
D. It is defined solely by its nominal pipe size

**Q9.** What piping-specific geometry does this chapter say corrosion under insulation (CUI) on piping concentrates at?
A. At the exact midpoint of a straight run, regardless of fittings
B. At locations already identified as deadlegs
C. At soil-to-air interfaces, rather than at fittings or supports
D. Elbows, tees, pipe supports, and breached insulation jacket seams [VERIFY]

**Q10.** Why does this chapter say CUI risk on piping is spread across many localized spots rather than concentrated in one place?
A. Because piping is not a material that retains surface moisture at all
B. Because CUI is a mechanism that cannot occur on piping below a stated diameter
C. More fittings and seams mean more breach points than one shell [VERIFY]
D. Because a piping circuit is built with a single insulation seam by design

**Q11.** A scenario describes corrosion discovered near a support saddle under insulation that looked intact from the outside. What concept is this scenario testing?
A. The controlling-CML interval logic
B. Deadleg stagnation
C. The piping-specific CUI concept [VERIFY]
D. The rerating authority chain from Chapter 2

**Q12.** According to this chapter's memory hook, where does CUI hide on a piping circuit?
A. Inside deadlegs, not on active flowing sections
B. At the single point farthest from any support
C. Where a circuit crosses a soil-to-air interface
D. At every seam, elbow, and support saddle, not just one shell [VERIFY]

**Q13.** What is a soil-to-air interface, as this chapter describes it?
A. A synonym for a deadleg located below grade
B. A location where a chemical is injected into the piping circuit
C. The transition zone where buried piping emerges from soil into open air [VERIFY]
D. The controlling CML on a fully buried piping circuit

**Q14.** Why does this chapter say a soil-to-air interface can fall outside both a buried-piping program's and an aboveground program's normal attention?
A. Because soil-to-air interfaces are excluded from API 570's tested scope
B. Neither purely buried nor purely aboveground, between two practices [VERIFY]
C. Because cathodic protection alone eliminates all corrosion risk at that transition
D. Because atmospheric exposure by itself accounts for the entire risk at that zone

**Q15.** A scenario describes corrosion discovered right where a line exits the ground. What does this chapter recommend?
A. Assuming the buried-piping program already covers that exact zone
B. Assuming the aboveground external-inspection program already covers that exact zone
C. Treating the finding as unrelated to either program, and therefore untestable
D. Recognizing the soil-to-air interface as needing its own targeted inspection [VERIFY]

**Q16.** According to this chapter's memory hook, what happens at the ground line where buried and aboveground piping meet?
A. Two different corrosion worlds meet, so it should be checked on purpose [VERIFY]
B. Corrosion risk drops to its lowest point on the entire circuit
C. The circuit automatically qualifies for a maximum interval cap
D. The circuit is reclassified as a deadleg

**Q17.** What distinguishes small-bore piping and threaded connections from a larger welded run, according to this chapter?
A. They are treated as exempt from CML selection under RP 574 practice altogether
B. They are, by definition, installed right at a soil-to-air interface
C. Thinner walls, less margin, prone to vibration/thermal/corrosion failure [VERIFY]
D. They carry a measurably lower corrosion rate than a larger welded run

**Q18.** Why does this chapter caution against under-inspecting a small vent or drain connection?
A. Because it releases the same process fluid a large line would, despite its small size [VERIFY]
B. Because small-bore connections fall outside a piping circuit's interval logic
C. Because small-bore connections are classified as deadlegs by definition
D. Because a small connection's diameter automatically exempts it from RP 574 practice

**Q19.** A scenario describes a small instrument connection branching off a larger line. What does this chapter say about the inspection attention it warrants?
A. Attention scaled down in direct proportion to its diameter
B. No inspection attention, since instrument connections fall outside API 570's scope
C. Attention identical to a soil-to-air interface, since both are transition zones
D. Attention disproportionate to its small physical size [VERIFY]

**Q20.** According to this chapter's memory hook, how should a candidate think about a small-bore connection's consequence of failure?
A. Small in diameter, not small in consequence [VERIFY]
B. Small in diameter, and correspondingly small in consequence
C. Consequence of failure applies to large-bore piping specifically
D. Consequence of failure is determined solely by the connection's material of construction

**Q21.** What does good CML placement on a piping circuit prioritize, according to this chapter?
A. Locations chosen strictly by whichever ones happen to be easiest to physically access
B. Locations most likely to lose thickness: injection points, deadlegs, elbows [VERIFY]
C. An identical, perfectly evenly spaced grid regardless of the circuit's actual geometry
D. Locations selected solely by the repair organization sometime after a repair is done

**Q22.** Why does this chapter caution against a CML grid built only around convenient, unremarkable straight-run locations?
A. Because straight-run locations are the most likely to corrode
B. Because convenient locations automatically satisfy the maximum interval cap
C. Because such a grid is prohibited outright under API 570
D. It can miss the localized spots most likely to actually become the failure point [VERIFY]

**Q23.** A scenario contrasts CMLs placed at "convenient" locations against CMLs placed at "the locations most likely to show loss." What is this scenario testing?
A. Whether representative placement matters more than convenience [VERIFY]
B. Whether the circuit qualifies for risk-based inspection
C. Whether the circuit has crossed a soil-to-air interface
D. Whether the circuit's rerating authority chain has been followed

**Q24.** According to this chapter's memory hook on CML placement, where should a CML actually go?
A. Wherever a technician happens to be standing during a routine walk-down
B. Where the pipe is actually likely to fail, not just where it's easy to reach [VERIFY]
C. At the geometric center of the longest straight run on the circuit
D. At locations specified by the owner/user's budget, regardless of risk

**Q25.** What does consistent thickness-measurement practice require, according to this chapter?
A. A different ultrasonic technique at each reading, cross-validating results against the last
B. Same technique, same marked CML, comparable surface prep each time [VERIFY]
C. A single reading taken once per CML over the life of the circuit
D. Readings taken by the engineer rather than a qualified technician

**Q26.** Why does general practice call for taking enough readings at each CML rather than relying on a single point value?
A. Because a single point value is legally prohibited under API 570
B. Because multiple readings automatically qualify a circuit for a longer interval
C. To represent the true condition at that location rather than one unrepresentative spot [VERIFY]
D. Because a single reading cannot be compared against any prior reading at all

**Q27.** A scenario describes a sudden jump in a thickness reading with no plausible corrosion explanation. What does this chapter say is a more likely explanation than genuine metal loss?
A. A measurement-practice inconsistency [VERIFY]
B. An undocumented rerate
C. A newly discovered injection point
D. A change in the circuit's owner/user

**Q28.** According to this chapter's memory hook on measurement practice, when is a thickness trend genuinely real?
A. Whenever at least two readings exist, regardless of how they were taken
B. Whenever the readings were all taken by the Authorized Piping Inspector personally
C. Only if the measurement method didn't change along with the metal [VERIFY]
D. If the readings were all taken on the same calendar date each year

**Q29.** How does the half-remaining-life interval idea apply to a piping circuit, according to this chapter?
A. It applies to vessels, not to piping circuits
B. Roughly half the calculated remaining life, bounded by a maximum cap [VERIFY]
C. It sets the next interval at exactly double the circuit's calculated remaining life
D. It eliminates the need for a maximum interval cap on a piping circuit

**Q30.** What is the "controlling CML" on a piping circuit, as this chapter defines it?
A. The CML nearest the circuit's soil-to-air interface, regardless of its remaining life
B. The first CML installed when the circuit was originally placed in service
C. The CML with the shortest calculated remaining life among the circuit's CMLs [VERIFY]
D. The CML with the longest calculated remaining life among the circuit's CMLs

**Q31.** Why does this chapter caution against using a circuit-wide average remaining life instead of the controlling CML?
A. Because an average remaining life is prohibited outright under API 570
B. It can miss the one location actually closing in on its required thickness [VERIFY]
C. Because an average produces a shorter interval than the controlling CML would
D. Because averages cannot be calculated for a circuit containing more than two CMLs

**Q32.** A scenario gives several CMLs' individual remaining-life figures for one circuit and asks which figure sets the governing interval. What does this chapter say the answer is?
A. Whichever CML the owner/user selects as most convenient
B. The shortest figure among them, since it controls the circuit's governing interval [VERIFY]
C. The average figure across all CMLs on the circuit
D. The longest figure among them, since it reflects the circuit's best-case condition

**Q33.** What role can a documented risk-based inspection (RBI) program serve for a piping circuit's interval, according to this chapter?
A. An alternative basis or modifier on the base logic [VERIFY]
B. A complete replacement that removes the need for any CML data whatsoever
C. A program reserved for circuits with no recorded injection points on record
D. A program that eliminates the maximum interval cap altogether

**Q34.** Why does this chapter say piping circuits benefit from RBI's risk-based approach specifically?
A. Because every piping circuit at a facility carries an identical consequence of failure
B. Because RBI applies to circuits with no small-bore connections
C. Circuits vary widely in damage-mechanism exposure and consequence of failure [VERIFY]
D. Because RBI removes the distinction between a utility line and a hydrocarbon header

**Q35.** According to this chapter's memory hook, what is RBI's actual relationship to the base interval logic for piping?
A. RBI replaces the base logic outright for any circuit with a documented risk assessment
B. RBI applies after the maximum interval cap has already been exceeded
C. RBI has no relationship to a piping circuit's interval logic
D. RBI adjusts the interval to the real risk without replacing the underlying logic [VERIFY]

\newpage

### Answer key

**Q1: D** — An injection point is where a chemical is introduced into a piping circuit through a small nozzle or quill [VERIFY].
**Q2: B** — A localized zone right at an injection point can corrode faster than the circuit-wide average reflects.
**Q3: D** — A chemical-injection nozzle warrants heightened inspection attention distinct from the surrounding pipe [VERIFY].
**Q4: A** — Where the chemical enters the line is where the pipe wall pays the price first [VERIFY].
**Q5: D** — A deadleg is a branch or segment of piping that no longer carries continuous flow [VERIFY].
**Q6: B** — Stagnant conditions in a deadleg let corrosion products, water, and solids settle unlike in a flowing line [VERIFY].
**Q7: A** — Assuming a deadleg's condition matches its active header's inspection history is the caution this chapter raises [VERIFY].
**Q8: A** — A deadleg doesn't move, and neither does what settles inside it [VERIFY].
**Q9: D** — CUI on piping concentrates at elbows, tees, pipe supports, and breached insulation jacket seams [VERIFY].
**Q10: C** — Piping's many fittings and jacket seams create more potential breach points than a single vessel shell [VERIFY].
**Q11: C** — Corrosion under intact-looking insulation near a support saddle is the piping-specific CUI concept [VERIFY].
**Q12: D** — CUI hides at every seam, elbow, and support saddle on a piping circuit, not just one shell [VERIFY].
**Q13: C** — A soil-to-air interface is the transition zone where buried piping emerges from soil into open air [VERIFY].
**Q14: B** — A soil-to-air interface is neither purely buried nor purely aboveground, sitting between two different practices [VERIFY].
**Q15: D** — A soil-to-air interface needs its own targeted inspection rather than assuming either program already covers it [VERIFY].
**Q16: A** — Two different corrosion worlds meet at the ground line, so this chapter says to check it on purpose [VERIFY].
**Q17: C** — Small-bore piping and threaded connections carry thinner walls and less inherent margin, making them more prone to failure [VERIFY].
**Q18: A** — A small connection releases the same process fluid a large line would, despite its small size [VERIFY].
**Q19: D** — Small-bore connections warrant inspection attention disproportionate to their small physical size [VERIFY].
**Q20: A** — Small in diameter, not small in consequence, is this chapter's memory hook for small-bore connections [VERIFY].
**Q21: B** — Good CML placement prioritizes locations most likely to lose thickness — injection points, deadlegs, elbows, soil-to-air interfaces [VERIFY].
**Q22: D** — A CML grid built only around convenient locations can miss the spots most likely to actually fail [VERIFY].
**Q23: A** — The scenario tests whether a candidate recognizes representative placement matters more than convenience.
**Q24: B** — A CML should go where the pipe is actually likely to fail, not just where it's easy to reach [VERIFY].
**Q25: B** — Consistent measurement practice uses the same technique, the same marked CML, and comparable surface preparation each time [VERIFY].
**Q26: C** — Taking enough readings at each CML represents the true condition there rather than one unrepresentative spot [VERIFY].
**Q27: A** — A measurement-practice inconsistency is a more likely explanation for an unexplained jump than genuine metal loss [VERIFY].
**Q28: C** — A thickness trend is genuinely real only if the measurement method didn't change along with the metal [VERIFY].
**Q29: B** — The half-remaining-life idea sets a piping circuit's next interval at roughly half its calculated remaining life, bounded by a maximum cap [VERIFY].
**Q30: C** — The controlling CML is the one with the shortest calculated remaining life among the circuit's CMLs [VERIFY].
**Q31: B** — A circuit-wide average can miss the one location actually closing in on its required thickness [VERIFY].
**Q32: B** — The shortest — controlling — remaining-life figure among a circuit's CMLs sets the governing interval [VERIFY].
**Q33: A** — A documented RBI program can serve as an accepted alternative basis or modifier layered on top of the base interval logic [VERIFY].
**Q34: C** — Piping circuits vary widely in damage-mechanism exposure and consequence of failure, which RBI's risk-based approach recognizes [VERIFY].
**Q35: D** — RBI adjusts a piping circuit's interval to the real risk without replacing the underlying half-remaining-life-plus-cap logic [VERIFY].

\newpage
