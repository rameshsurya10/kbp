<!-- drafting-notes
Ch 2: The API 653 Code, Decoded — Part 2 opener. Teaches, in fully original words, API 653's
in-service AST scope vs. its boundary with API Standard 650 (new-tank design) and sister
certifications API 510 (vessels) / API 570 (piping); the shell/bottom/roof/appurtenances
component framework the code's evaluation structure is organized around; the code's cast of
roles (owner/operator, inspection organization, Authorized Aboveground Storage Tank
Inspector); the three recognized inspection practices (external, internal, on-stream UT) and
how they differ; condition-driven inspection-interval logic bounded by a maximum cap; and
suitability for continued service as the decision step built on top of raw inspection data.
Per PP653-DRAFTING-CONVENTIONS.md, real-code facts about scope, component framework, role
structure, inspection-practice definitions, interval logic, and the suitability concept each
carry an inline [VERIFY] plus a SME-PUNCHLIST.md row — this chapter adds six new rows
(15-20). No API 653/650/571/575 text is quoted or closely paraphrased anywhere — no "shall
be"/"shall not" language, no reproduced definitions or table values. All scenarios are
invented. 35 drill Qs, correct-answer spread: A x9, B x9, C x9, D x8 (25.7%/25.7%/25.7%/22.9%)
— sequence (programmatically verified): B,C,B,B,D,B,C,D,D,B,A,C,A,C,B,B,A,D,A,C,D,C,D,A,C,C,
B,D,B,A,A,D,A,A,C — max same-letter run 2; no repeated 4-letter window anywhere (checked
exhaustively). Keyed-longest by a >10%-margin metric (stripped of [VERIFY] tags): 9/35 =
25.7% (mean key length 69.4 chars vs. mean distractor 67.3 chars). Em-dash/parenthetical
asymmetry: 0 keyed-only violations after Q22's option C was reworded to remove its em-dashes.
Absolutes (always/never/only/entirely/exclusively): 1 keyed occurrence vs. 3 distractor
occurrences (distractors carry the absolutes, wrong on substance, not the key). 0 [VERIFY]
tags on any distractor line — confirmed by script. Comment stripped at build.
-->

\newpage

# Part 2 · Closed-Book Core

# Chapter 2 · The API 653 Code, Decoded

Chapter 1 mapped the exam. This chapter maps the code itself: what API 653 actually
governs, the tank components its evaluation framework is organized around, who the code
says does what, the three recognized ways a tank gets inspected, and the concept that ties
inspection findings to a real operating decision. A candidate who cannot place a scenario in
the right scope, the right component, or the right role will misread a large share of the
questions in this book before ever reaching a calculation.

## 2.1 What API 653 Covers — The In-Service Tank Universe

**what it is.** API 653 governs the in-service side of an aboveground storage tank's life:
inspecting it, evaluating whether it remains suitable for continued operation, and
overseeing any repair, alteration, or reconstruction work on a tank that has already been
erected, commissioned, and placed into service — most commonly at refining, terminal, and
midstream facilities [VERIFY]. It picks up once a tank starts holding product and stays with
that tank for the rest of its working life.

**why it matters.** Every scenario this book presents — a shell-thickness reading taken
years apart, a settlement survey, a repair decision on a corroded bottom — sits inside this
in-service frame. Reading a scenario as a new-construction question sends you looking in the
wrong direction before you have even identified what is being asked.

**on the test.** Expect the phrase "already in service," "existing tank," or an equivalent
detail (a tank with an inspection history, a shell that has held product for years) as the
signal that a scenario belongs inside API 653's authority.

**memory hook.** **API 653 lives with the tank after it's already holding product.**

## 2.2 What API 653 Doesn't Cover — Scope Boundaries

**what it is.** API 653 does not govern the original design and new-construction
fabrication of an aboveground storage tank before it is first placed into service — that
side belongs to API Standard 650, the tank-design code [VERIFY] — and it does not govern
pressure vessels or in-service piping systems, which sit under sister certifications
entirely: API 510 for vessels and API 570 for piping [VERIFY].

**why it matters.** A candidate who cannot draw this boundary risks two failure modes: pulling
in rules from a different code entirely, or spending study time mastering a topic — new-tank
design math, vessel rules, piping rules — that this exam does not test.

**on the test.** If a scenario describes a tank still being erected, not yet placed in
service, or describes a pressure vessel or a piping system rather than an aboveground storage
tank, that scenario sits outside API 653's working scope even if it sounds superficially
similar.

**memory hook.** **If it's still going up, or it isn't a tank, it isn't 653's job.**

## 2.3 The Tank as a Set of Components — the Core Framework

**what it is.** API 653 organizes its evaluation of a tank around its physical components:
the **shell** (the vertical cylindrical wall, built up from stacked shell courses), the
**bottom** (the horizontal floor plate the tank rests on), the **roof** (fixed or floating),
and the tank's **appurtenances** (nozzles, ladders, gauge wells, and similar attached
fittings) [VERIFY]. Nearly every inspection finding and acceptance decision in this book is
tied to one of these named components.

**why it matters.** A shell finding and a bottom finding call for different acceptance
criteria and different follow-up actions. Collapsing every finding into one generic "tank
problem" loses the distinction the code's own evaluation structure is built around.

**on the test.** Watch for a scenario naming a specific component — shell course, bottom
plate, roof, a nozzle — that detail is telling you which part of the evaluation framework
applies.

**memory hook.** **A tank isn't one part — it's a shell, a bottom, a roof, and everything
attached to them.**

## 2.4 The Owner/Operator — Program Ownership

**what it is.** The **owner/operator** is the party that owns or operates the facility where
the tank sits, and API 653 places responsibility for running a tank's inspection program —
staffing it, funding it, and acting on what it finds — squarely on the owner/operator, not on
an outside regulator showing up unannounced [VERIFY]. In practice, the owner/operator builds
and maintains the inspection program this book describes.

**why it matters.** Exam scenarios frequently hinge on *whose* responsibility a given
decision is. A candidate who assumes an outside party initiates every inspection or repair
decision will misattribute responsibility in a scenario built specifically to test that
attribution.

**on the test.** When a scenario asks "who is responsible for," start by asking whether the
action described is a program-ownership decision (owner/operator) or a hands-on execution
decision (the roles covered next).

**memory hook.** **The owner/operator owns the program — everyone else executes inside it.**

## 2.5 The Authorized Aboveground Storage Tank Inspector

**what it is.** The hands-on inspection work is carried out by an **inspection
organization** employing one or more individuals holding the API 653 credential — the
**Authorized Aboveground Storage Tank Inspector**. This certified individual is the person
whose sign-off actually closes out an inspection finding or a suitability determination
under the code [VERIFY]. The inspection organization can be an in-house department of the
owner/operator or an independent third party the owner/operator contracts, but either way
the certified individual performing the work is the party API 653 recognizes.

**why it matters.** A scenario that describes "an inspector performing a tank inspection" is
describing this role specifically — not a general maintenance technician, and not the
owner/operator's management chain in the abstract.

**on the test.** Watch for scenarios that test whether you can tell the difference between
someone merely present at an inspection (a technician running a UT gauge, for example) and
the certified individual whose determination actually governs the outcome.

**memory hook.** **The certification travels with the person, not the tank's own nameplate.**

## 2.6 The Inspection Organization — In-House or Contracted

**what it is.** An inspection organization can be structured either way: a department the
owner/operator staffs internally, or an independent firm the owner/operator brings in under
contract. What API 653 recognizes as the responsible party is the certified individual
performing the work, not the organizational structure surrounding that individual [VERIFY].

**why it matters.** A scenario that assumes only an outside contractor can legitimately
perform a tank inspection — or that any in-house employee can, credential or not — misreads
this structure.

**on the test.** If a scenario names an in-house inspection group, check whether the specific
individual performing the work holds the credential before assuming the finding is valid
under the code.

**memory hook.** **In-house or contracted — the credential is what actually matters, not
the org chart.**

## 2.7 External Inspection — Looking at the Tank from Outside

**what it is.** An **external inspection** is performed with the tank remaining in service:
the exterior condition of the shell, roof, foundation, and appurtenances, along with the
tank's coating and any visible signs of distress, is examined without draining or entering
the tank [VERIFY].

**why it matters.** External inspection catches visible deterioration — coating failure,
foundation settlement, a leaking nozzle connection — without taking a tank out of service,
which is why it runs more often than an internal inspection.

**on the test.** A scenario describing a walk-around examination performed while the tank
continues to hold product is describing an external inspection, not an internal one.

**memory hook.** **External looks at the tank from the outside, in service, without ever
opening it up.**

## 2.8 Internal Inspection — Opening the Tank Up

**what it is.** An **internal inspection** requires taking the tank out of service —
emptying, cleaning, and physically entering it — to examine the interior of the bottom, the
inside of the shell, and the underside of the roof directly, including examination methods
that are not practical to perform from outside [VERIFY].

**why it matters.** Some deterioration, particularly bottom corrosion on the product side,
is effectively invisible from an external walk-around and can only be confirmed once the
tank is drained and entered.

**on the test.** A scenario describing a tank taken out of service, drained, and physically
entered for examination is describing an internal inspection.

**memory hook.** **Internal is where you open the tank up and look at what's actually
touching the product.**

## 2.9 On-Stream UT Thickness Inspection — a Third Recognized Practice

**what it is.** A third recognized inspection practice measures shell thickness with the
tank remaining in service, using ultrasonic thickness (UT) readings taken from the exterior
— tracking corrosion progress without the cost and downtime of a full internal entry
[VERIFY]. None of the three practices — external, internal, on-stream UT — replaces the
other two; each contributes different information toward the tank's overall condition
picture.

**why it matters.** A candidate who assumes only a full internal entry can generate valid
thickness data misses that on-stream UT is itself a recognized, standalone inspection
practice with its own role.

**on the test.** A scenario describing shell thickness readings collected from outside a
tank that remains in service, without draining it, is describing on-stream UT inspection —
distinct from both external and internal inspection as this chapter defines them.

**memory hook.** **On-stream UT reads the metal without ever taking the tank down.**

## 2.10 Inspection Intervals — Driven by Condition, Not the Calendar

**what it is.** The interval before a tank's next external, internal, or UT thickness
inspection is not a flat, one-size-fits-all calendar date. It is driven by that specific
tank's own corrosion history and calculated remaining life, bounded by a maximum interval the
calculated figure is not allowed to exceed [VERIFY].

**why it matters.** Treating every tank on a site as due for the same interval ignores that
two tanks in different services can corrode at very different rates — one tank's interval
being shorter than another's is often the expected, correct outcome, not an anomaly.

**on the test.** A scenario comparing two tanks with different corrosion rates and asking
which one is due for inspection sooner is testing whether you recognize the interval as
condition-driven rather than assigned by a fixed schedule.

**memory hook.** **The interval isn't a date on a calendar — it's driven by how fast that
specific tank is actually corroding.**

## 2.11 Suitability for Continued Service — Turning Data into a Decision

**what it is.** **Suitability for continued service** is the determination that measures
whether a tank's current physical condition — thickness, distortion, settlement — meets the
code's acceptance criteria for continued operation. It is a distinct step built on top of
raw inspection data, not the inspection itself [VERIFY].

**why it matters.** Collecting a thickness reading tells you a number; suitability for
continued service is the separate step that decides what that number means for whether the
tank can keep operating as-is, needs a repair, or needs its operating conditions changed.

**on the test.** A scenario asking "can this tank keep operating" — rather than "what did the
inspection find" — is asking a suitability-for-continued-service question, one level removed
from the raw inspection data itself.

**memory hook.** **Inspection finds the number; suitability for continued service decides
what that number means.**

\newpage

## Chapter 2 Drill

**Q1.** Which best describes the universe of aboveground storage tanks API 653 governs?
A. Tanks and pressure vessels evaluated together under one shared in-service certification
B. Already-erected tanks placed into service, commonly refining, terminal, and midstream settings [VERIFY]
C. Tanks still being fabricated, before ever being placed into service at all
D. Tanks operating outside any refining, terminal, or midstream facility, regardless of history

**Q2.** A scenario describes a tank with an existing inspection history and years of storing product. What does that detail signal about which authority governs the scenario?
A. It signals a new-construction question governed by the tank-design code alone
B. It signals a vessel question governed by a sister certification instead
C. It signals the scenario sits inside API 653's in-service authority [VERIFY]
D. It signals a piping question governed by a sister certification instead

**Q3.** A candidate encounters a practice question asking them to design the wall thickness of a brand-new tank shell still being erected. What does this chapter say about that scenario?
A. It falls inside API 653's scope, since the tank will eventually hold product
B. It sits outside API 653's working scope [VERIFY]
C. It is governed by API 653's suitability-for-continued-service determination
D. It is a core topic tested on the closed-book half of this exam

**Q4.** Which of the following best distinguishes API 653 from its sister certifications covering vessels and piping?
A. API 653 covers all three equipment types under one combined credential
B. API 653 is scoped specifically to aboveground storage tanks, with vessels and piping governed separately [VERIFY]
C. Vessels, tanks, and piping are all governed by a single shared design code
D. API 653 applies only to tanks smaller than a stated diameter threshold

**Q5.** A scenario describes a pressure vessel receiving a repair evaluation, with no tank involved. Which of the following applies?
A. API 653 governs the scenario because pressure vessels are tank-adjacent equipment
B. The scenario cannot be answered without a suitability-for-continued-service determination
C. API 653 governs the scenario because vessel repairs use the same acceptance criteria
D. The scenario sits outside API 653's scope, since vessels fall under a sister certification [VERIFY]

**Q6.** According to this chapter, does API 653 govern the design and fabrication of a brand-new tank before it enters service?
A. Yes, in every scenario involving a settlement survey
B. No, that side belongs to a separate tank-design code [VERIFY]
C. Yes, but for tanks operating below a stated diameter threshold specifically
D. No, but for tanks located in refining service specifically

**Q7.** Which physical components does this chapter say API 653's evaluation framework is organized around?
A. A single continuous surface, with no distinction drawn between components
B. Only the shell, since bottom and roof findings use identical criteria
C. Shell, bottom, roof, and appurtenances [VERIFY]
D. The components visible during an external walk-around specifically

**Q8.** Why does this chapter caution against treating every inspection finding as one generic "tank problem"?
A. Because API 653 does not recognize the bottom as a distinct component
B. Because appurtenances are excluded from this exam's tested scope
C. Because bottom findings are treated identically to appurtenance findings
D. Because a shell finding and a bottom finding call for different criteria and follow-up [VERIFY]

**Q9.** What is the "shell," as this chapter describes it?
A. The horizontal floor plate a tank rests on
B. A term reserved for a tank's attached appurtenances
C. A synonym this chapter uses interchangeably with "bottom"
D. The vertical cylindrical wall, built up from stacked shell courses [VERIFY]

**Q10.** What does this chapter mean by a tank's "appurtenances"?
A. The tank's foundation, with no reference to attached fittings
B. Nozzles, ladders, gauge wells, and similar attached fittings [VERIFY]
C. A synonym this chapter uses interchangeably with "shell course"
D. Fittings located on the tank's roof specifically

**Q11.** A scenario names a specific component — a bottom plate — rather than describing "the tank" generically. What does this chapter say that detail signals?
A. Which part of the evaluation framework applies to the scenario [VERIFY]
B. That the scenario is automatically a suitability-for-continued-service question
C. That the finding described cannot be evaluated under API 653 at all
D. That the scenario is describing a new-construction question by default

**Q12.** Who does API 653 place primary responsibility on for running a tank's inspection program?
A. A regional government inspector who visits unannounced
B. The original tank fabricator, regardless of how long ago it was erected
C. The owner/operator of the facility where the tank sits [VERIFY]
D. The repair organization contracted for the most recent repair

**Q13.** A scenario asks who is responsible for staffing, funding, and acting on the findings of a facility's tank inspection program. Which role does this chapter identify as bearing that responsibility?
A. The owner/operator [VERIFY]
B. The engineer
C. The repair organization
D. Any outside party not affiliated with the facility

**Q14.** What is the practical difference this chapter draws between a "program-ownership decision" and a "hands-on execution decision"?
A. Hands-on execution decisions are made by outside regulators rather than facility roles
B. There is no meaningful difference between the two kinds of decision at all
C. The owner/operator owns the program; inspection and repair roles carry out execution [VERIFY]
D. Program-ownership decisions are made by the inspection organization rather than the owner/operator

**Q15.** Who is the certified individual whose sign-off actually closes out an inspection finding under API 653?
A. The facility's general manager
B. The Authorized Aboveground Storage Tank Inspector [VERIFY]
C. Any maintenance technician present during the inspection
D. The original tank fabricator

**Q16.** A scenario describes a technician operating a UT gauge during an inspection, separate from the certified individual whose determination governs the outcome. What distinction is this scenario testing?
A. Whether UT gauges of any kind are permitted for use under API 653 generally
B. Distinguishing someone present at an inspection from the one whose determination governs it [VERIFY]
C. Whether the inspection organization must be structured as an outside contractor
D. Whether the technician automatically becomes the certified inspector as a result

**Q17.** Can an inspection organization be an in-house department of the owner/operator rather than an outside contractor?
A. Yes — in-house or contracted, as long as the certified individual holds the credential [VERIFY]
B. No — API 653 requires the inspection organization to be an unaffiliated third party
C. No — a government agency of some kind must serve as the inspection organization
D. Yes, but for tanks operating outside refining, terminal, or midstream facilities specifically

**Q18.** What does this chapter mean by "the certification travels with the person, not the tank's own nameplate"?
A. Certification is automatically transferred to any technician working at a certified facility
B. API 653 recognizes the tank's nameplate, not the individual, as the certified party
C. Certification applies to tank foundations, not to inspectors
D. Certification status is tied to the specific certified individual, regardless of employer [VERIFY]

**Q19.** According to this chapter, what does API 653 recognize as the responsible party within an inspection organization?
A. The certified individual actually performing the work, not the organizational structure [VERIFY]
B. An outside contractor specifically, not an in-house department
C. An in-house department specifically, not an outside contractor
D. Whichever party the owner/operator names first in the inspection contract

**Q20.** A scenario names an in-house inspection group performing a tank inspection. What does this chapter say to check first?
A. Whether the group's budget was approved by the owner/operator that same year
B. Whether the group has previously performed an inspection at that same facility
C. Whether the specific individual performing the work holds the credential [VERIFY]
D. Whether the group is physically located on the same site as the tank

**Q21.** According to this chapter's memory hook, what actually matters for whether an inspection organization's finding is valid — in-house status or contracted status?
A. Contracted status outweighs in-house status, regardless of individual credentials
B. In-house status outweighs contracted status, regardless of individual credentials
C. Neither; validity depends solely on the owner/operator's internal budget approval
D. Neither in-house nor contracted status by itself; the credential is what matters [VERIFY]

**Q22.** What is an external inspection, as this chapter describes it?
A. Draining and physically entering the tank to examine its interior directly
B. A synonym this chapter uses interchangeably with on-stream UT inspection
C. Examining the shell, roof, foundation, and appurtenances for exterior condition while the tank stays in service [VERIFY]
D. An inspection performed once, at the time a tank is first commissioned

**Q23.** Why does external inspection run more often than internal inspection, according to this chapter?
A. Because internal inspection is not a recognized practice under API 653 at all
B. Because external inspection requires no qualified individual to perform it
C. Because external findings are said to outweigh internal findings in importance
D. It catches visible deterioration without taking the tank out of service [VERIFY]

**Q24.** A scenario describes a walk-around examination performed while a tank continues to hold product. What type of inspection does this describe?
A. External inspection [VERIFY]
B. Internal inspection
C. A suitability-for-continued-service determination, not an inspection type
D. A reconstruction evaluation

**Q25.** What does an internal inspection require, according to this chapter?
A. Ultrasonic readings taken from outside the tank, with the tank kept in service
B. A walk-around of the tank's exterior condition, with the tank kept in service
C. Draining and physically entering the tank to examine bottom, shell, and roof directly [VERIFY]
D. Reviewing the tank's existing repair and alteration documentation

**Q26.** Why can bottom corrosion on the product side be effectively invisible during an external walk-around, per this chapter?
A. Because bottom corrosion never occurs on tanks meeting API 653's scope
B. Because external inspection is said to cover the tank's interior as well
C. Some deterioration can only be confirmed once the tank is drained and entered [VERIFY]
D. Because bottom plates are classified as appurtenances rather than a distinct component

**Q27.** A scenario describes a tank taken out of service, drained, and physically entered for examination. What type of inspection does this describe?
A. On-stream UT thickness inspection
B. Internal inspection [VERIFY]
C. External inspection
D. A rerating determination, unrelated to draining the tank

**Q28.** What does on-stream UT thickness inspection measure, and under what condition, per this chapter?
A. Bottom settlement, with the tank drained and out of service
B. Roof deterioration, with the tank drained and out of service
C. Foundation condition, with the tank drained and out of service
D. Shell thickness, with the tank remaining in service [VERIFY]

**Q29.** According to this chapter, does on-stream UT thickness inspection replace external and internal inspection?
A. Yes, on-stream UT is said to make both other practices unnecessary
B. No, each of the three practices contributes different information toward the tank's condition picture [VERIFY]
C. Yes, but for tanks storing a stated class of product specifically
D. No, on-stream UT is said to have been discontinued as a recognized practice

**Q30.** A scenario describes shell thickness readings collected from outside a tank that remains in service, without draining it. What inspection practice does this describe?
A. On-stream UT thickness inspection [VERIFY]
B. Internal inspection
C. A settlement survey, not an inspection practice covering thickness
D. A suitability-for-continued-service determination, not an inspection practice

**Q31.** According to this chapter's memory hook, what does on-stream UT accomplish without doing?
A. Reading the metal without ever taking the tank down [VERIFY]
B. Reading the metal after the tank has been fully dismantled
C. Reading the metal once, at initial commissioning
D. Reading the metal without any qualified individual involved at all

**Q32.** What determines the interval before a tank's next inspection, according to this chapter?
A. A single flat calendar date applied identically to every tank at a facility
B. Whichever interval the repair organization proposes for scheduling convenience
C. The interval assigned to the very first tank ever inspected at that facility
D. The tank's own corrosion history and calculated remaining life, bounded by a maximum cap [VERIFY]

**Q33.** Why does this chapter say two tanks at the same site can have different inspection intervals?
A. Different tanks can corrode at different rates depending on their service [VERIFY]
B. Because inspection intervals are assigned randomly rather than by condition
C. Because a single tank per facility is permitted an internal inspection at all
D. Because interval length is determined solely by a tank's construction date

**Q34.** A scenario compares two tanks with different corrosion rates and asks which is due for inspection sooner. What is this scenario testing?
A. Recognizing the interval as condition-driven rather than assigned by a fixed schedule [VERIFY]
B. Recognizing that both tanks share an identical interval regardless of corrosion rate
C. Recognizing that interval length depends on which tank was built first
D. Recognizing that interval length is unrelated to either tank's condition

**Q35.** What is "suitability for continued service," as this chapter defines it?
A. A synonym for the interval-setting logic covered earlier in this chapter
B. The raw thickness or settlement reading collected during an inspection itself
C. The determination of whether a tank's condition meets acceptance criteria for continued operation [VERIFY]
D. A determination performed solely at the time a tank is first commissioned

### Answer key

**Q1: B** — API 653 governs already-erected, in-service aboveground storage tanks, most commonly at refining, terminal, and midstream facilities [VERIFY], not vessels or tanks still being fabricated.
**Q2: C** — An existing inspection history and years of storing product are signs of in-service status, placing the scenario inside API 653's authority.
**Q3: B** — A tank still being erected sits outside API 653's in-service scope, regardless of what it will eventually hold.
**Q4: B** — API 653 is scoped to aboveground storage tanks specifically; vessels and piping are governed by separate sister certifications [VERIFY].
**Q5: D** — A scenario about a pressure vessel, with no tank involved, sits outside API 653's scope and belongs to a sister certification [VERIFY].
**Q6: B** — The design and fabrication of a new tank before it enters service belongs to a separate tank-design code [VERIFY].
**Q7: C** — API 653's evaluation framework is organized around the shell, bottom, roof, and appurtenances [VERIFY].
**Q8: D** — A shell finding and a bottom finding call for different acceptance criteria and different follow-up actions.
**Q9: D** — The shell is the vertical cylindrical wall, built up from stacked shell courses [VERIFY].
**Q10: B** — Appurtenances are nozzles, ladders, gauge wells, and similar attached fittings [VERIFY].
**Q11: A** — Naming a specific component signals which part of the evaluation framework applies to that scenario.
**Q12: C** — API 653 places responsibility for running the inspection program on the owner/operator of the facility [VERIFY].
**Q13: A** — The owner/operator bears responsibility for staffing, funding, and acting on the inspection program's findings.
**Q14: C** — Program-ownership belongs to the owner/operator; inspection and repair roles carry out execution.
**Q15: B** — The Authorized Aboveground Storage Tank Inspector is the certified individual whose sign-off closes out an inspection finding [VERIFY].
**Q16: B** — The scenario tests distinguishing someone present (a technician) from the certified individual whose determination governs the outcome.
**Q17: A** — The inspection organization can be in-house or contracted, as long as the certified individual holds the credential.
**Q18: D** — Certification status attaches to the specific certified individual, not to whichever employer or tank they work on.
**Q19: A** — API 653 recognizes the certified individual actually performing the work, not the surrounding organizational structure.
**Q20: C** — Check whether the specific individual performing the work holds the credential before relying on the finding.
**Q21: D** — Neither in-house nor contracted status by itself determines validity; the individual's credential is what matters.
**Q22: C** — External inspection examines exterior condition — shell, roof, foundation, appurtenances — with the tank remaining in service [VERIFY].
**Q23: D** — External inspection catches visible deterioration without requiring the tank to be taken out of service.
**Q24: A** — A walk-around performed while the tank continues to hold product describes an external inspection [VERIFY].
**Q25: C** — Internal inspection requires draining and physically entering the tank to examine bottom, shell, and roof directly [VERIFY].
**Q26: C** — Some deterioration, particularly on the bottom's product side, can only be confirmed once the tank is drained and entered.
**Q27: B** — A tank drained and physically entered for examination describes an internal inspection [VERIFY].
**Q28: D** — On-stream UT thickness inspection measures shell thickness with the tank remaining in service [VERIFY].
**Q29: B** — Each of the three inspection practices contributes different information; none replaces the other two.
**Q30: A** — Shell thickness readings collected from outside a tank that remains in service describe on-stream UT thickness inspection [VERIFY].
**Q31: A** — On-stream UT reads the metal without ever taking the tank down.
**Q32: D** — The interval is driven by the tank's own corrosion history and remaining life, bounded by a maximum cap [VERIFY].
**Q33: A** — Different tanks in different services can corrode at different rates, driving different intervals.
**Q34: A** — The scenario tests recognizing the interval as condition-driven, not assigned by a fixed calendar schedule.
**Q35: C** — Suitability for continued service determines whether a tank's condition meets acceptance criteria for continued operation [VERIFY].

\newpage
