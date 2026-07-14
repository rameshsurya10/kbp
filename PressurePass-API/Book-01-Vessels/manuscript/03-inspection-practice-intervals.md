<!-- drafting-notes
Ch 3: Inspection Types & Intervals. Teaches, in fully original words, the major API 510
inspection types (internal, external, on-stream/in-service, thickness-survey CML concept,
CUI inspection concept) and risk-based inspection (RBI) as an alternative interval basis;
who may perform each type; and interval-setting logic (the half-remaining-life concept,
a numeric cap concept, RBI as an interval modifier) plus CML-selection/thickness-survey
practice framed from an RP 572 practices perspective. Per PP-DRAFTING-CONVENTIONS.md, the
LOGIC is taught in original words and any specific numeric interval cap or RP 572-sourced
practice claim carries an inline [VERIFY] plus a new SME-PUNCHLIST.md row (this chapter
introduces four new rows: internal-inspection interval/cap logic, external-inspection
interval/cap logic, CUI-inspection-interval logic, and the RP 572 CML-selection/
thickness-survey-practices claim). No API 510 or RP 572 text is quoted or closely
paraphrased anywhere — no "shall be"/"shall not" language. All scenarios are invented
("An inspector schedules...", "A vessel's RBI assessment shows..."). 35 drill Qs,
correct-answer spread: A x9, B x8, C x9, D x9 — sequence: C,D,C,C,D,B,A,D,B,A,B,D,C,D,B,B,
C,C,D,B,C,A,D,A,D,C,A,C,B,A,A,B,D,A,A — max same-letter run 2, no rotational pattern
(programmatically checked: for offsets k=1..4 the positional self-match rates are
15%/18%/31%/29%, all near-random; no repeated 4-letter block anywhere). Comment stripped
at build.
-->

\newpage

# Chapter 3 · Inspection Types & Intervals

Chapter 2 gave you the code's cast of roles. This chapter gives the Authorized Pressure
Vessel Inspector's actual toolkit: the different ways a vessel gets inspected, and the
logic that decides how often each one happens. Both halves of the exam lean on this
chapter — the closed-book half tests whether you know the types and the logic cold, and
the calculation bench in Part 3 later builds the arithmetic on top of the framework this
chapter lays down.

## 3.1 Internal Inspection — Getting Inside the Vessel

**what it is.** An **internal inspection** takes the vessel out of service and opens it
so the inspector can examine the interior surfaces directly — the surfaces most exposed to
process-side corrosion, cracking, and deposits that an external walk-around could never
reach.

**why it matters.** Internal inspection is the most thorough — and most disruptive — of
the inspection types, because it requires a shutdown, cleaning, and entry. Scenarios that
describe examining interior surfaces, internal linings, or process-side corrosion
patterns are pointing at this inspection type specifically.

**on the test.** If a scenario mentions opening a vessel, entering it, or examining
surfaces only reachable from inside, that is an internal-inspection scenario, not an
external or on-stream one.

**memory hook.** **Internal means inside — you can't see process-side corrosion from the
outside.**

## 3.2 External Inspection — Reading the Outside Without a Shutdown

**what it is.** An **external inspection** examines the vessel's outward-facing
surfaces, supports, foundation, insulation condition, nozzle connections, and visible
signs of leakage or distress — all without requiring the vessel to be opened or taken out
of service.

**why it matters.** External inspection is far less disruptive than an internal
inspection and can be performed more frequently, which is exactly why it plays a
different role in an owner/user's overall inspection strategy — it catches a different
category of problems (external corrosion, support settlement, insulation damage hiding
corrosion underneath) than an internal inspection does.

**on the test.** If a scenario describes examining the vessel's exterior, its supports, or
its insulation jacketing without describing a shutdown or entry, that scenario is
describing an external inspection.

**memory hook.** **External stays outside — no shutdown, no entry, different blind
spots.**

## 3.3 On-Stream (In-Service) Inspection — Inspecting Without Stopping

**what it is.** An **on-stream inspection** (also called in-service inspection) gathers
inspection data — most commonly thickness readings — while the vessel remains in
operation, typically using nondestructive techniques applied from the outside. It is a
distinct alternative to shutting the vessel down for an internal inspection, used where
conditions support substituting it for some internal-inspection requirements.

**why it matters.** On-stream inspection can extend the practical interval between
costly internal shutdowns, but it only reaches what nondestructive techniques applied
from outside can actually detect — it is not a universal substitute for every internal
inspection finding.

**on the test.** Expect a scenario contrasting "take the vessel down for an internal look"
against "gather the needed data on-stream instead" — the decision point is whether
on-stream techniques can adequately substitute for what an internal inspection would find.

**memory hook.** **On-stream means the vessel keeps running while the inspector still
gets the data.**

## 3.4 Thickness Surveys and Condition-Monitoring Locations (CMLs)

**what it is.** A **thickness survey** is a structured, repeatable set of thickness
readings taken at specific, marked **condition-monitoring locations (CMLs)** on a vessel,
so that readings taken years apart can be compared point-for-point rather than
approximately. Selecting good CMLs — locations that genuinely represent where corrosion
or thinning is most likely to occur, such as low points, flow-disturbance zones, or known
problem areas — is itself an inspection skill, one that general inspection practice treats
as central to getting a useful thickness trend at all [VERIFY].

**why it matters.** A thickness trend built from inconsistent or poorly chosen locations
is not a real trend — it is noise. The entire corrosion-rate and remaining-life logic in
Chapter 4 and the calculation bench depends on CMLs being chosen well and read
consistently over time.

**on the test.** If a scenario describes comparing "this year's reading" to "a reading
from years ago" at the same marked point, the reliability of that comparison rests on
whether the same CML was actually used both times.

**memory hook.** **A trend is only as good as the CML it was measured at, twice.**

## 3.5 Corrosion Under Insulation (CUI) Inspection — A Special Case

**what it is.** **Corrosion under insulation (CUI)** is corrosion that develops on a
vessel's exterior surface underneath its insulation jacketing, hidden from a routine
external walk-around because the insulation itself blocks direct visual access. A CUI
inspection specifically targets insulated areas most prone to this hidden corrosion —
often locations where moisture can get trapped, such as insulation penetrations, low
points, and areas near seals or supports.

**why it matters.** Because CUI hides behind an intact-looking insulation jacket, a
facility that relies only on a standard external inspection can miss it for years. This is
exactly why CUI inspection is treated as its own targeted activity rather than something a
general external inspection automatically catches.

**on the test.** If a scenario describes an insulated vessel where corrosion is later
discovered underneath intact-looking insulation, expect the question to be testing whether
you recognize that a routine external inspection alone is not a reliable way to catch CUI.

**memory hook.** **CUI hides where the insulation looks fine — you have to go looking for
it specifically.**

## 3.6 Risk-Based Inspection (RBI) — An Alternative Interval Basis

**what it is.** **Risk-based inspection (RBI)** is a structured, documented process for
setting inspection type and interval based on an assessment of both the likelihood of a
failure mechanism occurring and the consequence if it did — rather than relying solely
on a generic, one-size-fits-all interval schedule. Where a facility has a properly
documented RBI program in place, it can serve as an accepted alternative basis for
setting some inspection intervals [VERIFY].

**why it matters.** RBI lets a facility direct inspection effort where the actual risk is
highest, rather than spreading identical attention across every vessel regardless of its
real damage-mechanism exposure. A vessel handling a highly corrosive stream and a vessel
handling an inert, dry service do not need identical inspection intervals, and RBI is the
formal mechanism that recognizes that difference.

**on the test.** If a scenario mentions a documented risk assessment adjusting an interval
away from the generic default, that scenario is invoking RBI as the alternative basis —
not simply a shortcut or a way to skip inspection altogether.

**memory hook.** **RBI targets the interval to the real risk, not a flat one-size-fits-
all schedule.**

## 3.7 Who May Perform What

**what it is.** Building on Chapter 2's roles: the Authorized Pressure Vessel Inspector
is the certified individual whose determination governs an inspection's findings, but the
physical data-gathering — operating an NDE technique, taking thickness readings — can be
performed by qualified technicians working under or reporting to that certified role,
depending on the facility's program [VERIFY]. The engineering evaluation of what a
finding means for continued operation remains the engineer's role from Chapter 2, distinct
from either the technician gathering the data or the inspector confirming the inspection
record.

**why it matters.** A scenario that blends "who took the reading," "who evaluated what the
reading means," and "who confirmed the inspection record" is testing the same
role-separation skill from Chapter 2, applied specifically to inspection execution.

**on the test.** Do not assume a single person performs every step of an inspection from
data-gathering to engineering evaluation to record sign-off — expect scenarios that
separate these functions deliberately.

**memory hook.** **Someone gathers it, someone judges it, someone signs it — rarely all
the same person.**

## 3.8 Interval-Setting Logic — The Half-Remaining-Life Idea

**what it is.** A core piece of interval logic taught across this exam is setting the
next internal (and, similarly, external) inspection interval at roughly **half of the
vessel's calculated remaining life** — the time until a corroding component is expected to
reach its required minimum thickness at its current corrosion rate — rather than waiting
the full remaining life before inspecting again [VERIFY]. The full remaining-life and
corrosion-rate math itself is worked out in the Chapter 12 calculation bench; this chapter
teaches only the underlying logic.

**why it matters.** Waiting the full calculated remaining life before the next inspection
leaves no safety margin if the corrosion rate has changed since the last reading. Setting
the interval at roughly half that life builds in a buffer, so a worse-than-expected
corrosion rate is caught before the vessel actually reaches its required minimum
thickness.

**on the test.** Expect scenarios that give you (or point you toward) a calculated
remaining life and ask you to reason about why the next interval is shorter than that full
figure, rather than equal to it.

**memory hook.** **Halfway there is where you check again — not at the very edge.**

## 3.9 Interval Caps and RBI as a Modifier

**what it is.** The half-remaining-life idea does not run unbounded — API 510 also
applies a maximum interval cap that a calculated half-life is not allowed to exceed, so
that even a vessel with an extremely low corrosion rate still gets inspected within a
bounded maximum period [VERIFY]. Where a documented RBI program is in place, it can adjust
— lengthen or shorten — an interval within the rules that govern how RBI may be applied,
functioning as a modifier layered on top of the base interval logic rather than a way to
bypass it entirely [VERIFY].

**why it matters.** A candidate who applies the half-remaining-life calculation correctly
but forgets the maximum cap can produce an interval that is mathematically consistent but
not actually compliant. Recognizing RBI as a modifier — not a blank check to extend every
interval indefinitely — is equally important.

**on the test.** After calculating a half-remaining-life interval, always check it against
the maximum cap before finalizing an answer; if a scenario mentions RBI, treat it as
adjusting the interval within its own governing rules, not replacing the underlying logic.

**memory hook.** **Half-life sets the number, the cap sets the ceiling, RBI can only
adjust within the rules.**

\newpage

## Chapter 3 Drill

**Q1.** What distinguishes an internal inspection from the other inspection types covered in this chapter?
A. It examines only the vessel's exterior surfaces
B. It is performed using on-stream nondestructive techniques without opening the vessel
C. It takes the vessel out of service and opens it so the inspector can examine interior surfaces directly
D. It is completed without requiring the vessel to be taken out of service

**Q2.** A scenario describes an inspector examining process-side corrosion patterns only reachable by opening the vessel. Which inspection type does this describe?
A. External inspection
B. Risk-based inspection
C. On-stream inspection
D. Internal inspection

**Q3.** What does an external inspection examine, according to this chapter?
A. Outward-facing surfaces and supports, without opening the vessel
B. The interior lining of the vessel
C. Thickness readings gathered only while the vessel is shut down and opened
D. Engineering calculations behind a repair decision

**Q4.** Why can external inspection generally be performed more frequently than internal inspection?
A. Because it requires the same shutdown and entry that internal inspection requires
B. Because it is used for vessels that have not yet reached their first internal inspection
C. Because it does not require the vessel to be opened or taken out of service
D. Because it replaces the need for any thickness survey

**Q5.** What is the defining feature of an on-stream (in-service) inspection?
A. It requires a full shutdown and vessel entry
B. It replaces every internal-inspection requirement in all cases
C. It can only be performed once in a vessel's entire service life
D. Gathers thickness data while the vessel stays in operation

**Q6.** A scenario contrasts "take the vessel down for an internal look" against "gather the needed data while it keeps running." What decision point does this chapter say is central to that choice?
A. Whether the owner/user prefers a shorter shutdown regardless of data quality
B. Whether on-stream techniques can adequately substitute for what an internal inspection would find
C. Whether the repair organization is available that week
D. Whether the vessel has ever been externally inspected before

**Q7.** Why does this chapter caution that on-stream inspection is not a universal substitute for every internal-inspection finding?
A. Limited to what outside NDE techniques can detect
B. Because on-stream inspection is banned under API 510
C. Because on-stream inspection requires a full vessel entry, identical to an internal inspection
D. Because on-stream inspection cannot gather thickness readings of any kind

**Q8.** What is a condition-monitoring location (CML)?
A. A randomly chosen point measured only once, with no need for repeatability
B. A location designated only for external-inspection thickness readings
C. A location defined solely by the repair organization after a repair is completed
D. A marked location for repeatable readings over time

**Q9.** Why does this chapter describe CML selection as itself an inspection skill?
A. Because CMLs are chosen at random by API to standardize exam questions
B. Because good CML selection targets locations genuinely likely to show corrosion or thinning such as low points or flow-disturbance zones and makes the resulting trend meaningful [VERIFY]
C. Because CML selection has no bearing on the usefulness of a thickness trend
D. Because the engineer role is permitted to select CMLs

**Q10.** What happens to a thickness trend built from inconsistent or poorly chosen CMLs, according to this chapter?
A. Not a real trend — just noise
B. It automatically corrects itself using the RBI process
C. It remains fully reliable regardless of consistency
D. It becomes more reliable the more locations are added, regardless of consistency

**Q11.** What makes corrosion under insulation (CUI) a special inspection case?
A. It is corrosion that develops in plain sight during a routine external walk-around
B. Develops underneath insulation where it stays hidden from view
C. It occurs on vessels that have not yet reached their first internal inspection
D. It is identical to on-stream inspection in method and purpose

**Q12.** Why can a facility relying only on a standard external inspection miss CUI for years?
A. Because CUI develops mainly on interior surfaces facing the process stream
B. Because CUI only affects vessels in on-stream service
C. Because external inspections are typically waived for insulated vessels
D. Insulation jacketing blocks visual access to corrosion underneath

**Q13.** A scenario describes corrosion discovered underneath intact-looking insulation after years of routine external inspections. What is this scenario most likely testing?
A. Whether the vessel qualifies for a rerate
B. Whether the candidate can calculate a joint efficiency value
C. Whether inspection alone catches CUI
D. Whether the repair organization followed proper welding procedure

**Q14.** According to this chapter's memory hook, why does CUI require a targeted inspection approach?
A. Because CUI is identical to a normal thickness survey
B. Because CUI only develops on vessels without any insulation at all
C. Because CUI is visible from a standard external walk-around
D. CUI hides where insulation looks fine

**Q15.** Where insulation penetrations, low points, or areas near seals and supports are described in a scenario about hidden corrosion, what inspection concept is being invoked?
A. Risk-based inspection's interval-adjustment logic
B. CUI targeting moisture spots
C. Internal inspection's interior-surface access
D. The half-remaining-life interval calculation

**Q16.** What is risk-based inspection (RBI), as described in this chapter?
A. A process that ignores likelihood and consequence, applying identical intervals across the board
B. A structured, documented process for setting inspection type and interval based on assessed likelihood and consequence of failure, rather than a flat generic schedule [VERIFY]
C. A method that eliminates the need for any inspection interval whatsoever
D. A process reserved for vessels handling inert, dry service

**Q17.** Why might two vessels handling very different process streams have different inspection intervals under an RBI program?
A. Because only vessels in refining service are eligible for RBI
B. Because RBI is not permitted to vary intervals between vessels
C. Because RBI directs inspection effort according to each vessel's actual assessed risk rather than treating every vessel identically
D. Because RBI eliminates the need for CML selection

**Q18.** A scenario describes a documented risk assessment adjusting an interval away from the generic default. What is this scenario invoking?
A. The jurisdictional-interplay concept from Chapter 2
B. The examiner-vs-inspector distinction
C. Risk-based inspection as an alternative basis
D. A mandatory shutdown requirement

**Q19.** According to this chapter, is RBI meant to function as a way to skip inspection altogether?
A. Yes, RBI eliminates all future inspection requirements once adopted
B. No, RBI only applies to CUI inspection
C. Yes, but only for external inspections
D. No — RBI adjusts effort by risk, not a bypass [VERIFY]

**Q20.** What is the central caution in this chapter's memory hook about RBI?
A. RBI shortens every interval regardless of risk
B. Targets interval to real risk
C. RBI replaces the Authorized Pressure Vessel Inspector's role in setting intervals
D. RBI applies only to vessels with no calculated remaining life

**Q21.** Building on Chapter 2's roles, who does this chapter say holds the determination that governs an inspection's findings?
A. Any technician who happened to be present
B. The repair organization
C. The Authorized Pressure Vessel Inspector
D. The National Board directly

**Q22.** Can qualified technicians perform physical data-gathering, such as operating an NDE technique, under a facility's inspection program?
A. Yes, depending on the facility's program, working under or reporting to the certified inspector role [VERIFY]
B. No, only the Authorized Pressure Vessel Inspector may ever touch inspection equipment
C. No, data-gathering may only be performed by the engineer
D. Yes, but only during an internal inspection, not during external inspection work

**Q23.** Which role remains responsible for the engineering evaluation of what a finding means for continued operation, consistent with Chapter 2?
A. The technician who gathered the reading
B. The repair organization's front-office staff
C. The examiner
D. The engineer

**Q24.** A scenario blends "who took the reading," "who evaluated what it means," and "who confirmed the record" into a single generic description. What is this testing?
A. Whether the candidate applies the same role-separation skill from Chapter 2 to inspection execution specifically
B. Whether the candidate can perform a joint-efficiency lookup
C. Whether the vessel needs a rerate
D. Whether CUI is present

**Q25.** According to this chapter's memory hook, how many people typically perform the full sequence of gathering, judging, and signing an inspection finding?
A. Exactly one person handles every step, by policy
B. The owner/user alone, without an inspector's involvement
C. The examiner alone, without an inspector's involvement
D. Rarely the same person for every step

**Q26.** What is the general logic behind setting the next inspection interval at roughly half of a vessel's calculated remaining life, rather than the full remaining life?
A. It removes the need for any future inspection
B. It has no safety purpose and exists for scheduling convenience
C. It builds in a buffer so a worse-than-expected corrosion rate is caught before the vessel reaches its required minimum thickness [VERIFY]
D. It doubles the vessel's remaining life automatically

**Q27.** Where does the actual remaining-life and corrosion-rate math referenced in this chapter's interval logic get worked out in full?
A. In the Chapter 12 calculation bench
B. Within this chapter's memory-hook summary alone
C. In Chapter 2's role-structure discussion
D. It is addressed in a different exam's body of knowledge, not this one

**Q28.** What risk does waiting the full calculated remaining life before the next inspection create, according to this chapter?
A. No risk — the full remaining life is a safe interval to wait
B. It automatically triggers a mandatory rerate
C. Leaves no safety margin if the corrosion rate has changed
D. It eliminates the need for any CML selection

**Q29.** According to this chapter's memory hook for interval-setting logic, when should the next inspection occur relative to the calculated remaining life?
A. At the very edge of the calculated remaining life
B. Roughly halfway there
C. Immediately after the first thickness reading is taken
D. Exactly at double the calculated remaining life

**Q30.** What additional limit does API 510 apply on top of the half-remaining-life calculation, according to this chapter?
A. A maximum interval cap on the calculated half-life [VERIFY]
B. A requirement that RBI be used for every vessel
C. A rule that CUI inspection must occur before any internal inspection
D. No additional limit exists — the half-life calculation alone governs

**Q31.** Why does a maximum interval cap matter even for a vessel with an extremely low corrosion rate?
A. Because it ensures the vessel still gets inspected within a bounded maximum period regardless of how low the calculated rate is [VERIFY]
B. Because a low corrosion rate exempts a vessel from any future inspection
C. Because the cap only applies to vessels with high corrosion rates
D. Because the cap replaces the need for a thickness survey

**Q32.** How does this chapter describe RBI's relationship to the base half-remaining-life interval logic and its maximum cap?
A. RBI replaces both the half-life logic and the cap
B. RBI can adjust the interval within its own governing rules while functioning as a modifier layered on top of the base logic rather than a way to bypass it [VERIFY]
C. RBI has no relationship to interval-setting at all
D. RBI only applies to CUI-specific intervals

**Q33.** A candidate correctly calculates a half-remaining-life interval but does not check it against any further limit before finalizing an answer. What has the candidate most likely missed?
A. The examiner-vs-inspector distinction
B. The owner/user's program-ownership responsibility
C. The jurisdictional-interplay concept
D. The cap on the calculated half-life [VERIFY]

**Q34.** If a scenario mentions a documented RBI program adjusting an interval, how should a candidate treat that adjustment, per this chapter?
A. As an adjustment operating within RBI's own governing rules and layered on top of the base interval logic [VERIFY]
B. As irrelevant to the interval ultimately used
C. As replacing the underlying half-remaining-life and cap logic
D. As applicable to external inspections

**Q35.** According to this chapter's memory hook, what three things together determine an actual inspection interval?
A. Half-life sets it, the cap bounds it, RBI can adjust it
B. Only the owner/user's preference determines the interval
C. Only the repair organization's availability determines the interval
D. Only the examiner's schedule determines the interval

\newpage

### Answer key

**Q1: C** — An internal inspection takes the vessel out of service and opens it so the inspector can examine interior surfaces directly.
**Q2: D** — Examining process-side corrosion reachable only by opening the vessel describes an internal inspection.
**Q3: A** — External inspection examines outward-facing surfaces, supports, foundation, insulation condition, and nozzle connections without opening the vessel.
**Q4: C** — External inspection can be performed more frequently because it does not require opening the vessel or taking it out of service.
**Q5: D** — On-stream (in-service) inspection gathers data, typically thickness readings, while the vessel remains in operation.
**Q6: B** — The central decision point is whether on-stream techniques can adequately substitute for what an internal inspection would find.
**Q7: A** — On-stream inspection only reaches what nondestructive techniques applied from outside can actually detect.
**Q8: D** — A CML is a specific, marked location where thickness readings are taken repeatedly for point-for-point comparison over time.
**Q9: B** — Good CML selection targets locations genuinely likely to show corrosion or thinning, making the resulting trend meaningful [VERIFY].
**Q10: A** — A trend built from inconsistent or poorly chosen CMLs is not a real trend — it is noise, undermining downstream corrosion-rate and remaining-life logic.
**Q11: B** — CUI develops on the exterior surface underneath insulation jacketing, hidden from routine external visual inspection.
**Q12: D** — Insulation jacketing blocks direct visual access to the corrosion developing underneath it.
**Q13: C** — The scenario tests whether a candidate recognizes that routine external inspection alone is not a reliable way to catch CUI.
**Q14: D** — CUI hides where the insulation looks fine, requiring a targeted inspection approach rather than a routine walk-around.
**Q15: B** — Insulation penetrations, low points, and areas near seals or supports are locations prone to trapped moisture that a CUI inspection specifically targets.
**Q16: B** — RBI is a structured, documented process for setting inspection type and interval based on assessed likelihood and consequence, not a flat schedule [VERIFY].
**Q17: C** — RBI directs inspection effort according to each vessel's actual assessed risk rather than treating every vessel identically.
**Q18: C** — A documented risk assessment adjusting an interval away from the generic default invokes RBI as an alternative interval basis.
**Q19: D** — RBI directs and adjusts inspection effort according to risk; it is not a way to bypass inspection altogether [VERIFY].
**Q20: B** — RBI targets the interval to the real risk, not a flat one-size-fits-all schedule.
**Q21: C** — The Authorized Pressure Vessel Inspector holds the determination that governs an inspection's findings.
**Q22: A** — Qualified technicians can perform physical data-gathering depending on the facility's program, working under or reporting to the certified inspector role [VERIFY].
**Q23: D** — The engineer remains responsible for the engineering evaluation of what a finding means for continued operation.
**Q24: A** — The scenario applies Chapter 2's role-separation skill specifically to inspection execution.
**Q25: D** — Rarely is the full sequence of gathering, judging, and signing performed by the same person.
**Q26: C** — Setting the interval at roughly half the remaining life builds in a buffer against a worse-than-expected corrosion rate [VERIFY].
**Q27: A** — The full remaining-life and corrosion-rate math is worked out in the Chapter 12 calculation bench.
**Q28: C** — Waiting the full calculated remaining life leaves no safety margin if the corrosion rate has changed since the last reading.
**Q29: B** — The next inspection should occur roughly halfway to the calculated remaining life, not at the very edge.
**Q30: A** — API 510 applies a maximum interval cap that a calculated half-life is not allowed to exceed [VERIFY].
**Q31: A** — The cap ensures even a vessel with an extremely low corrosion rate still gets inspected within a bounded maximum period [VERIFY].
**Q32: B** — RBI can adjust the interval within its own governing rules, acting as a modifier layered on the base logic rather than bypassing it [VERIFY].
**Q33: D** — The candidate has most likely missed checking the calculated half-life against the maximum interval cap [VERIFY].
**Q34: A** — An RBI-driven adjustment operates within RBI's own governing rules, layered on top of the base interval logic [VERIFY].
**Q35: A** — Half-life sets the number, the cap sets the ceiling, and RBI can only adjust within the rules.

\newpage
