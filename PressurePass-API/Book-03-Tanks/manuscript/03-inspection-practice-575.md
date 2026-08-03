<!-- drafting-notes
Ch 3: Tank Inspection Practice (API RP 575) & Interval Logic — the tank analog of Book 2's RP
574 chapter; no reference to RP 574 or RP 572 anywhere. Teaches, in fully original words: RP
575's status as advisory inspection-practice guidance distinct from API 653's own code
requirements; external and internal inspection practice items; bottom/floor, shell, and roof
(fixed vs. floating) practice items; appurtenance/nozzle/foundation and auxiliary-equipment/
insulation practice items; minimum remaining thickness (MRT) as a forward-looking floor and
its consequence when a component approaches it; and change-of-service evaluation plus
interval logic tied back to condition. Per PP653-DRAFTING-CONVENTIONS.md, each of these real-
code claims carries an inline [VERIFY] plus a SME-PUNCHLIST.md row — this chapter adds six
new rows (27-32). No API RP 575 text is quoted or closely paraphrased anywhere — no "shall
be"/"shall not" language, no reproduced practice-item lists. All scenarios are invented. 40
drill Qs, correct-answer spread: A x10, B x10, C x10, D x10 (25.0% each, exact quartile
split) — sequence (programmatically verified): B,D,B,C,A,A,D,A,D,B,A,C,B,B,A,D,D,C,C,D,D,C,A,
B,C,A,C,C,D,B,C,C,B,B,D,A,B,A,A,D — max same-letter run 2; no repeated 4-letter window
anywhere (checked exhaustively). Keyed-longest by a >10%-margin metric (stripped of [VERIFY]
tags): 13/40 = 32.5% (mean key length 69.3 chars vs. mean distractor 61.0 chars) — under the
35% cap but above the ~25% target; flagged for a closer look at the next revision pass rather
than blocking this task, since no individual item is a hard violation. Em-dash/parenthetical
asymmetry: 0 keyed-only violations (this chapter uses no em-dashes in any option line).
Absolutes: 0 keyed occurrences vs. 14 distractor occurrences (distractors wrong on
substance). 0 [VERIFY] tags on any distractor line — confirmed by script. Two five-gram
overlaps with API653-BOK-2026.txt are permitted location facts (the RP 575 document title
phrase "for atmospheric and low pressure" and the generic phrase "thickness at the next
inspection"); the 6-gram scan against the source is clean (0 shared runs). Comment stripped
at build.
-->

\newpage

# Chapter 3 · Tank Inspection Practice (API RP 575) & Interval Logic

Chapter 2 gave you the code's cast of roles and the three ways a tank gets inspected.
This chapter gives the Authorized Aboveground Storage Tank Inspector's actual field
toolkit — the specific practice API RP 575 describes for walking down and evaluating each
part of a tank, the concept of a minimum remaining thickness a component has to stay above,
and the logic that ties condition to an inspection interval. Both halves of the exam lean on
this chapter — the closed-book half tests whether you recognize these practice items and the
interval logic cold, and the calculation bench in Part 3 later builds the arithmetic on top
of the framework this chapter lays down.

## 3.1 What API RP 575 Covers — Practice, Not Just Code

**what it is.** API RP 575 is the inspection-**practice** reference for atmospheric and
low-pressure aboveground storage tanks — the practical companion that describes how an
inspector actually performs external and internal inspection, distinct from API 653's own
code requirements and acceptance criteria [VERIFY]. Much of RP 575's guidance reads as an
advisory, recommended good-practice description of sound fieldwork rather than a strict,
mandatory pass/fail rule the way a code requirement is written [VERIFY].

**why it matters.** Confusing an advisory practice description with a strict code
requirement misreads the kind of guidance being described — one tells you a sound way to do
the work, the other tells you a pass/fail line.

**on the test.** If a scenario describes a generally recommended fieldwork habit rather than
a fixed pass/fail rule, expect it to be describing RP 575 practice guidance rather than an
API 653 code requirement.

**memory hook.** **653 sets the rule; 575 shows you how to actually go find out.**

## 3.2 External Inspection Practice — the Walk-Down

**what it is.** RP 575's external inspection practice examines a tank's shell, roof,
foundation, and appurtenances for visible distortion, coating failure, corrosion, and
leakage while the tank remains in service, together with a general condition check of anchor
bolts, ground connections, and any insulation present [VERIFY].

**why it matters.** A consistent external walk-down catches deterioration developing between
the far less frequent internal entries, giving the inspection program continuous visibility
rather than a picture that only updates once a tank is finally taken out of service.

**on the test.** A scenario listing several exterior-only findings — a coating failure, a
loose anchor bolt, a leaking gasket — is describing external inspection practice items.

**memory hook.** **External walks the outside, checking everything you can see without
opening anything up.**

## 3.3 Internal Inspection Practice — Once the Tank Is Entered

**what it is.** RP 575's internal inspection practice, performed once a tank is drained,
cleaned, and entered, examines the interior condition of the bottom, the inside surface of
the shell, and the underside of the roof directly, along with distortions and flaws that
simply are not visible from outside [VERIFY].

**why it matters.** Internal practice is where the inspector finally sees the side of the
metal that has been in continuous contact with the stored product, which is exactly the side
external practice cannot reach.

**on the test.** A scenario describing an examination of the tank's interior bottom surface,
performed with the tank drained and entered, is describing internal inspection practice.

**memory hook.** **Internal is where the practice finally sees the side of the metal that's
been touching the product all along.**

\newpage

## 3.4 Tank Bottom / Floor Inspection Practice

**what it is.** RP 575 practice for a tank's bottom focuses on general corrosion, localized
pitting, and settlement-related distortion of the floor plates, because a tank's bottom sits
in prolonged, direct contact with any water or sediment that settles out of the stored
product over time [VERIFY].

**why it matters.** That prolonged contact with settled water and sediment, combined with the
bottom's hidden position beneath the stored product, makes it one of the more failure-prone
components on a typical tank.

**on the test.** A scenario describing pitting or corrosion concentrated on a tank's floor
plates, rather than its shell or roof, is describing bottom-inspection practice items.

**memory hook.** **The bottom sits in whatever settles out of the product — inspect it like
that's true.**

## 3.5 Tank Shell Inspection Practice

**what it is.** RP 575 shell-inspection practice evaluates distortions, flaws, and the
general condition of shell welds across each shell course, watching specifically for
bulging, denting, or other out-of-round distortion in addition to straightforward metal
loss [VERIFY].

**why it matters.** A shell can lose no measurable thickness at all and still be unsuitable
for continued service if it has developed a dangerous physical distortion — thickness alone
does not tell the whole story.

**on the test.** A scenario describing a bulge or an out-of-round section on a shell course,
with no corrosion mentioned, is still describing a shell-inspection practice finding.

**memory hook.** **The shell isn't just measured for thickness — it's also checked for
shape.**

## 3.6 Tank Roof Inspection Practice

**what it is.** RP 575 roof-inspection practice differs by roof type. A fixed roof is checked
for its own deterioration and drainage condition; a floating roof adds practice items
covering the deterioration of its seal system and whether the roof is still floating level
across the liquid surface [VERIFY].

**why it matters.** A floating roof's seal and level-floating condition are unique failure
points a fixed roof simply does not have, so the practice items genuinely differ by roof
type rather than applying one universal roof checklist.

**on the test.** A scenario describing seal deterioration or an uneven floating position is
describing a floating-roof-specific practice item, not a concern that applies to a fixed
roof.

**memory hook.** **A floating roof adds one more moving part to check: the seal, and whether
the roof is still floating level.**

\newpage

## 3.7 Appurtenances, Nozzles & Foundation Inspection Practice

**what it is.** Appurtenance and nozzle practice covers windgirders, stiffeners, nozzle
connections, and pipe and ground connections for corrosion, leakage, and mechanical damage,
while a separate foundation check evaluates the tank's supporting ring or pad for cracking,
erosion, and uneven settlement [VERIFY].

**why it matters.** A tank's shell can be in excellent condition while a failing foundation
or a leaking nozzle connection still threatens the tank's overall integrity — these items
need their own dedicated attention, not an assumption that a sound shell means a sound tank
overall.

**on the test.** A scenario describing a windgirder, a stiffener, or a foundation crack is
describing an appurtenance, nozzle, or foundation practice item, separate from the shell,
bottom, or roof itself.

**memory hook.** **Everything hanging off the tank, and the ground underneath it, both get
their own dedicated look.**

## 3.8 Auxiliary Equipment & Insulation Practice

**what it is.** RP 575 practice also checks a tank's auxiliary equipment — mixers, heaters,
gauging devices — and, where insulation is present, its general condition as a separate
practice item from the shell metal it covers [VERIFY].

**why it matters.** Insulation that looks intact from a distance can be hiding a compromised
seam and moisture retention against the shell underneath — treating insulation's own
condition as a distinct check catches that gap rather than assuming an intact-looking
exterior means the metal underneath is fine.

**on the test.** A scenario describing a mixer, a heater, or a gauging device malfunction is
describing an auxiliary-equipment practice item, distinct from the tank's structural
components.

**memory hook.** **Insulation and the auxiliary gear both get checked as their own line
items, not folded into the shell's.**

## 3.9 Minimum Remaining Thickness (MRT) Practice

**what it is.** **Minimum remaining thickness (MRT)** practice sets a floor a component's
thickness must stay above until the next scheduled inspection — a figure calculated so the
component does not reach an unacceptably thin condition before that next look actually
happens [VERIFY]. MRT looks forward to the next inspection, not merely at the thickness
measured today.

**why it matters.** A thickness reading that is currently acceptable can still fail MRT
practice if the tank is corroding fast enough that it would drop below an acceptable
condition before the next scheduled inspection arrives.

**on the test.** A scenario describing a component whose projected thickness at the next
inspection date falls close to an unacceptable condition is testing MRT practice, not simply
today's raw reading.

**memory hook.** **MRT isn't today's number — it's the floor the component has to stay above
until the next time someone checks.**

**what happens when a component is already close to MRT.** A component found already
close to its calculated minimum remaining thickness triggers either a shortened inspection
interval or a repair decision — it does not simply wait out whatever interval the tank was
already on [VERIFY].

**why it matters.** Treating a component approaching MRT the same as one comfortably above
it ignores the entire purpose of calculating MRT in the first place.

**on the test.** A scenario describing a component projected to approach MRT well before its
next scheduled inspection is testing whether you recognize that finding as calling for
either a shorter interval or a repair, not business as usual.

**memory hook.** **Getting close to MRT changes what happens next — it doesn't just get
noted and filed.**

\newpage

## 3.10 Suitability, Change-of-Service & Interval Logic

**what it is.** Suitability for continued service, introduced in Chapter 2, is re-evaluated
whenever a tank's stored product changes. A **change-of-service evaluation** specifically
checks whether the tank's existing condition and materials remain appropriate for the new
product, since a condition or material suitable for one product is not automatically
suitable for another [VERIFY].

**why it matters.** A tank that was entirely suitable for its original product can become
unsuitable the moment a more corrosive or otherwise incompatible product is introduced,
regardless of how sound the tank's condition was under the old service.

**on the test.** A scenario describing a tank being switched to a new stored product,
without a fresh suitability check, is testing whether you recognize the change-of-service
evaluation as a required re-check, not an assumption that yesterday's suitability still
holds.

**memory hook.** **Changing what's inside the tank means re-checking whether the tank is
still suitable for it — not assuming yesterday's answer still stands.**

**interval logic, tied back to condition.** Inspection intervals for external, internal, and
UT-thickness practice all tie back to the same underlying logic introduced in Chapter 2: a
tank showing accelerated corrosion, or a component projected to approach its MRT, earns a
shorter interval than it previously had — the interval is not a fixed figure a tank keeps
indefinitely once assigned [VERIFY].

**why it matters.** A tank whose condition is deteriorating faster than expected needs to be
looked at again sooner, not on whatever schedule was set when its condition was better.

**on the test.** A scenario describing a tank's corrosion rate increasing since its last
inspection is testing whether you recognize that its next interval should shorten in
response, rather than remain unchanged.

**memory hook.** **The interval moves with the condition — it doesn't sit still just because
it was already assigned.**

\newpage

## Chapter 3 Drill

**Q1.** What does API RP 575 primarily provide, as this chapter describes it?
A. A set of pass/fail acceptance criteria replacing API 653
B. The inspection-practice reference describing how inspection is actually performed [VERIFY]
C. A design code governing new-tank fabrication before commissioning
D. A record-keeping form used for reconstruction projects

**Q2.** How does this chapter distinguish RP 575's general practice statements from a strict code requirement?
A. RP 575 is said to carry no distinction between practice and requirement at all
B. RP 575 practice statements are said to generally outrank an API 653 requirement
C. RP 575 uses mandatory phrasing identical to a code requirement throughout
D. Much of RP 575 reads as advisory good-practice description rather than mandatory language [VERIFY]

**Q3.** A scenario describes a generally recommended fieldwork habit rather than a fixed pass/fail rule. What does this chapter say that framing signals?
A. A strict, pass/fail API 653 code requirement
B. RP 575 practice guidance rather than a strict code requirement [VERIFY]
C. A requirement found in the tank-design code
D. A requirement that applies during reconstruction

**Q4.** According to this chapter's memory hook, what is the practical difference between API 653 and API RP 575?
A. 575 sets the rule; 653 shows you how to actually go find out
B. Both documents are said to set identical rules with no distinction
C. 653 sets the rule; 575 shows you how to actually go find out [VERIFY]
D. Neither document is said to address inspection at all

**Q5.** What does RP 575's external inspection practice examine, according to this chapter?
A. Shell, roof, foundation, and appurtenances, with the tank in service [VERIFY]
B. Only the tank's interior bottom surface, with the tank drained
C. Only the tank's roof underside, with the tank drained and entered
D. Only the tank's auxiliary equipment, regardless of the tank's service status

**Q6.** Why does a consistent external walk-down matter, per this chapter?
A. It catches deterioration developing between the far less frequent internal entries [VERIFY]
B. Because internal inspection is said to be unnecessary once external practice begins
C. Because external practice is said to replace the need for any interval logic
D. Because external inspection is said to require draining the tank first

**Q7.** A scenario lists a coating failure, a loose anchor bolt, and a leaking gasket, all observed with the tank in service. What is this scenario describing?
A. Internal inspection practice items
B. A change-of-service evaluation
C. A minimum-remaining-thickness calculation
D. External inspection practice items [VERIFY]

**Q8.** What does RP 575's internal inspection practice examine that external practice cannot reach, per this chapter?
A. The interior condition of the bottom, shell, and roof underside directly [VERIFY]
B. Only the tank's exterior coating condition
C. Only the tank's foundation and anchor bolts
D. Only the tank's auxiliary equipment, with the tank in service

**Q9.** Why is internal inspection practice described as seeing a side of the metal external practice cannot reach?
A. Because internal practice is performed without ever draining the tank
B. Because internal practice examines the tank's exterior coating
C. Because internal practice is performed at a shorter interval than external practice in every case
D. Because internal practice examines the side that has been in continuous contact with the stored product [VERIFY]

**Q10.** A scenario describes an inspector examining a tank's interior bottom surface with the tank drained and entered. What practice does this describe?
A. External inspection practice
B. Internal inspection practice [VERIFY]
C. A change-of-service evaluation
D. Auxiliary-equipment practice

**Q11.** According to this chapter's memory hook, what does internal practice finally see?
A. The side of the metal that's been touching the product all along [VERIFY]
B. Only the tank's exterior coating and anchor bolts
C. Only the tank's roof, regardless of its type
D. The tank's foundation, with no reference to the shell

**Q12.** What does RP 575 practice for a tank's bottom focus on, according to this chapter?
A. Roof seal deterioration and whether the roof is still floating level
B. Windgirder and stiffener condition, checked separately from the bottom
C. General corrosion, localized pitting, and settlement-related distortion of floor plates [VERIFY]
D. Auxiliary-equipment malfunction, such as a mixer, heater, or gauging device

**Q13.** Why does this chapter say a tank bottom is one of the more failure-prone components?
A. Because bottoms are said to rarely contact any settled water or sediment
B. Prolonged contact with settled water and sediment, plus its hidden position [VERIFY]
C. Because bottoms are excluded from RP 575's tested practice scope
D. Because bottoms are said to be inspected during reconstruction

**Q14.** A scenario describes pitting concentrated on a tank's floor plates, with no mention of the shell or roof. What practice item does this describe?
A. Roof-inspection practice
B. Bottom-inspection practice [VERIFY]
C. Foundation-inspection practice
D. Auxiliary-equipment practice

**Q15.** According to this chapter's memory hook, what should an inspector expect the bottom to be sitting in?
A. Whatever settles out of the product [VERIFY]
B. A layer of insulation identical to the shell's own insulation
C. A dry, sediment-free surface at every inspection
D. A surface identical in condition to the tank's roof

**Q16.** What does RP 575 shell-inspection practice evaluate, beyond metal loss, per this chapter?
A. Roof seal deterioration, tracked as a roof-inspection practice item instead
B. Auxiliary-equipment condition, such as a mixer or heater malfunction
C. Foundation cracking, erosion, or uneven settlement of the supporting pad
D. Bulging, denting, or other out-of-round distortion [VERIFY]

**Q17.** Why does this chapter say thickness alone doesn't tell the whole story for a shell?
A. Because shell thickness is said to be irrelevant to suitability for continued service
B. Because distortion is said to occur on a tank's bottom, rarely its shell
C. Because thickness readings are said to be unreliable on any shell course
D. Because a shell can develop a dangerous distortion without losing measurable thickness [VERIFY]

**Q18.** A scenario describes a bulge on a shell course, with no corrosion mentioned. What does this chapter say about that finding?
A. It cannot be a valid finding, since no metal loss was reported
B. It is automatically reclassified as a foundation-inspection finding
C. It is still a shell-inspection practice finding [VERIFY]
D. It applies if the bulge also appears on the tank's roof

**Q19.** What practice items does a floating roof add beyond what a fixed roof requires, per this chapter?
A. Windgirder and stiffener condition, tracked for both fixed and floating roofs
B. Anchor-bolt and ground-connection condition, tracked for both fixed and floating roofs
C. Deterioration of the seal system and whether the roof is floating level [VERIFY]
D. Auxiliary-equipment malfunction, tracked for both fixed and floating roofs

**Q20.** Why does this chapter say roof practice items genuinely differ by roof type?
A. Because fixed roofs are said to require no drainage check at all
B. Because floating roofs are said to be excluded from RP 575's practice scope
C. Because roof type is said to have no bearing on which practice items apply
D. Because a floating roof's seal and level-floating condition are unique failure points a fixed roof lacks [VERIFY]

**Q21.** A scenario describes seal deterioration and an uneven floating position. What roof type does this scenario describe?
A. A fixed roof specifically
B. Neither roof type, since seals apply to nozzles
C. A roof type this chapter does not address
D. A floating roof [VERIFY]

**Q22.** What does appurtenance and nozzle practice cover, according to this chapter?
A. Only the tank's interior bottom surface
B. Only the tank's roof seal system
C. Windgirders, stiffeners, nozzle connections, and pipe/ground connections [VERIFY]
D. Only the tank's auxiliary equipment

**Q23.** What does a separate foundation check evaluate, per this chapter?
A. Cracking, erosion, and uneven settlement of the supporting ring or pad [VERIFY]
B. Roof seal deterioration, tracked as a roof-inspection practice item instead
C. Auxiliary-equipment condition, such as a mixer or heater malfunction
D. The tank's shell thickness, tracked as a shell-inspection practice item instead

**Q24.** Why does this chapter caution against assuming a sound shell means a sound tank overall?
A. Because shell condition is said to have no bearing on overall tank integrity
B. Because a failing foundation or leaking nozzle connection can still threaten integrity [VERIFY]
C. Because foundation condition is said to be identical to shell condition by definition
D. Because nozzle connections are said to be excluded from RP 575's practice scope

**Q25.** A scenario describes a windgirder and a foundation crack. What is this scenario describing?
A. A minimum-remaining-thickness calculation, unrelated to either finding described
B. A change-of-service evaluation, unrelated to either finding described
C. Appurtenance and foundation practice items, separate from the shell, bottom, or roof [VERIFY]
D. Internal inspection practice items, unrelated to either finding described

**Q26.** What does RP 575 practice check regarding a tank's auxiliary equipment, per this chapter?
A. Mixers, heaters, and gauging devices [VERIFY]
B. Only the tank's shell welds
C. Only the tank's bottom plates
D. Only the tank's windgirders and stiffeners

**Q27.** Why does this chapter treat insulation's condition as a distinct practice item from the shell metal underneath it?
A. Because insulation and shell condition are said to generally match exactly
B. Because insulation is said to be excluded from RP 575's practice scope
C. Intact-looking insulation can be hiding a compromised seam and retained moisture [VERIFY]
D. Because insulation is said to be inspected during reconstruction

**Q28.** A scenario describes a mixer malfunction inside a tank. What practice item does this scenario describe?
A. Roof-inspection practice
B. Bottom-inspection practice
C. Auxiliary-equipment practice [VERIFY]
D. Shell-inspection practice

**Q29.** What does minimum remaining thickness (MRT) practice set, according to this chapter?
A. The exact thickness a component had when the tank was first commissioned
B. A ceiling above which a component's thickness may rarely rise
C. A figure applied to a tank's roof, rarely its shell or bottom
D. A floor a component's thickness must stay above until the next scheduled inspection [VERIFY]

**Q30.** Why does MRT practice look forward rather than only at today's reading, per this chapter?
A. Because today's reading is said to be irrelevant to MRT practice
B. A currently acceptable reading can still fail MRT if it would drop too low before the next inspection [VERIFY]
C. Because MRT is said to apply to a tank's very first inspection
D. Because MRT is said to replace the need for any future inspection at all

**Q31.** A scenario describes a component projected to approach an unacceptable condition before the next scheduled inspection. What is this scenario testing?
A. A change-of-service evaluation
B. Whether the component is automatically reclassified as an appurtenance
C. Whether a shorter interval or a repair decision follows from an MRT finding [VERIFY]
D. Whether the component's foundation condition alone determines the outcome

**Q32.** According to this chapter's memory hook, what does MRT actually represent?
A. Today's raw thickness reading, with no reference to future condition
B. A figure that rarely changes once first calculated
C. The floor a component has to stay above until the next time someone checks [VERIFY]
D. A figure that applies to a tank's foundation

**Q33.** What happens when a component is found already close to its calculated MRT, per this chapter?
A. Nothing changes; the tank keeps its previously assigned interval regardless
B. It triggers either a shortened interval or a repair decision [VERIFY]
C. The component is reclassified as an auxiliary-equipment item automatically
D. The finding is deferred until the tank's next reconstruction

**Q34.** Why does this chapter caution against treating a component approaching MRT the same as one comfortably above it?
A. Because MRT is said to apply to a tank's shell, rarely its bottom
B. Doing so ignores the entire purpose of calculating MRT in the first place [VERIFY]
C. Because approaching MRT is said to require no further action of any kind
D. Because MRT is said to be recalculated once per tank's service life

**Q35.** What is a "change-of-service evaluation," as this chapter defines it?
A. A determination performed at a tank's original commissioning
B. A synonym this chapter uses interchangeably with minimum remaining thickness
C. A determination that applies to a tank's foundation
D. A check of whether a tank's condition and materials remain suitable for a new stored product [VERIFY]

**Q36.** Why does this chapter say a tank suitable for its original product can become unsuitable after a service change?
A. Because a condition or material suitable for one product isn't automatically suitable for another [VERIFY]
B. Because suitability is said to depend solely on the tank's construction date
C. Because change-of-service evaluations are said to apply to floating-roof tanks
D. Because product changes are said to have no bearing on tank suitability at all

**Q37.** A scenario describes a tank switched to a new stored product without a fresh suitability check. What is this scenario testing?
A. Whether hot tapping is required before the product change may proceed
B. Whether the change-of-service evaluation is a required re-check, not an assumption [VERIFY]
C. Whether the tank automatically qualifies for reconstruction instead
D. Whether the owner/operator alone may waive the evaluation informally

**Q38.** According to this chapter, do inspection intervals for external, internal, and UT-thickness practice tie back to a shared underlying logic?
A. Yes, all three tie back to the same condition-driven logic introduced earlier in this book [VERIFY]
B. No, each of the three practices is said to use a completely unrelated interval logic
C. No, interval logic is said to apply to internal inspection specifically
D. Yes, but for tanks that have rarely previously undergone a repair

**Q39.** Why does this chapter say a tank's next interval should shorten if its corrosion rate has increased since the last inspection?
A. Because a faster-deteriorating tank needs to be looked at again sooner [VERIFY]
B. Because increased corrosion is said to have no bearing on interval length
C. Because interval length is said to be fixed once a tank is first commissioned
D. Because a shortened interval is said to apply after reconstruction

**Q40.** According to this chapter's memory hook, does an inspection interval stay fixed once assigned?
A. Yes, an interval is said to remain fixed for the tank's entire remaining service life
B. Yes, but for tanks storing a single, unchanging product for their entire service life
C. No, but because reconstruction is said to reset every interval automatically
D. No, the interval moves with the condition rather than sitting still once assigned [VERIFY]

### Answer key

**Q1: B** — API RP 575 is the inspection-practice reference describing how inspection is actually performed [VERIFY], distinct from API 653's own code requirements.
**Q2: D** — Much of RP 575 reads as an advisory, recommended good-practice description rather than the mandatory language a code requirement carries [VERIFY].
**Q3: B** — A generally recommended fieldwork habit, rather than a fixed pass/fail rule, signals RP 575 practice guidance rather than a strict code requirement [VERIFY].
**Q4: C** — 653 sets the rule; 575 shows you how to actually go find out [VERIFY].
**Q5: A** — External inspection practice examines shell, roof, foundation, and appurtenances with the tank in service [VERIFY].
**Q6: A** — A consistent external walk-down catches deterioration developing between the far less frequent internal entries.
**Q7: D** — Exterior-only findings observed with the tank in service describe external inspection practice items [VERIFY].
**Q8: A** — Internal inspection practice examines the interior condition of the bottom, shell, and roof underside directly [VERIFY].
**Q9: D** — Internal practice examines the side of the metal that has been in continuous contact with the stored product.
**Q10: B** — Examining a tank's interior bottom surface with the tank drained and entered describes internal inspection practice [VERIFY].
**Q11: A** — Internal practice finally sees the side of the metal that's been touching the product all along.
**Q12: C** — Bottom practice focuses on general corrosion, localized pitting, and settlement-related distortion of floor plates [VERIFY].
**Q13: B** — Prolonged contact with settled water and sediment, plus the bottom's hidden position, makes it failure-prone.
**Q14: B** — Pitting concentrated on floor plates describes a bottom-inspection practice item [VERIFY].
**Q15: A** — An inspector should expect the bottom to be sitting in whatever settles out of the product.
**Q16: D** — Shell practice evaluates bulging, denting, or other out-of-round distortion beyond metal loss [VERIFY].
**Q17: D** — A shell can develop a dangerous distortion without losing measurable thickness.
**Q18: C** — A bulge with no corrosion mentioned is still a valid shell-inspection practice finding [VERIFY].
**Q19: C** — A floating roof adds practice items for seal-system deterioration and whether the roof floats level [VERIFY].
**Q20: D** — A floating roof's seal and level-floating condition are unique failure points a fixed roof lacks.
**Q21: D** — Seal deterioration and an uneven floating position describe a floating roof [VERIFY].
**Q22: C** — Appurtenance and nozzle practice covers windgirders, stiffeners, nozzle connections, and pipe/ground connections [VERIFY].
**Q23: A** — A separate foundation check evaluates cracking, erosion, and uneven settlement of the supporting ring or pad [VERIFY].
**Q24: B** — A failing foundation or a leaking nozzle connection can still threaten integrity even with a sound shell.
**Q25: C** — A windgirder and a foundation crack describe appurtenance and foundation practice items, separate from shell, bottom, or roof [VERIFY].
**Q26: A** — Auxiliary-equipment practice checks mixers, heaters, and gauging devices [VERIFY].
**Q27: C** — Intact-looking insulation can be hiding a compromised seam and retained moisture against the shell.
**Q28: C** — A mixer malfunction describes an auxiliary-equipment practice item [VERIFY].
**Q29: D** — MRT practice sets a floor a component's thickness must stay above until the next scheduled inspection [VERIFY].
**Q30: B** — A currently acceptable reading can still fail MRT if it would drop too low before the next inspection.
**Q31: C** — A component projected to approach an unacceptable condition tests whether a shorter interval or repair follows [VERIFY].
**Q32: C** — MRT represents the floor a component has to stay above until the next time someone checks.
**Q33: B** — A component already close to its MRT triggers either a shortened interval or a repair decision [VERIFY].
**Q34: B** — Treating an approaching-MRT component the same as one comfortably above it ignores MRT's entire purpose.
**Q35: D** — A change-of-service evaluation checks whether a tank's condition and materials remain suitable for a new product [VERIFY].
**Q36: A** — A condition or material suitable for one product isn't automatically suitable for another.
**Q37: B** — The scenario tests whether the change-of-service evaluation is a required re-check, not an assumption that yesterday's suitability still holds [VERIFY].
**Q38: A** — All three inspection practices tie back to the same condition-driven interval logic introduced earlier in this book [VERIFY].
**Q39: A** — A faster-deteriorating tank needs to be looked at again sooner than its previously assigned interval.
**Q40: D** — The interval moves with the condition rather than sitting still once assigned [VERIFY].

\newpage
