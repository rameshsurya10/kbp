<!-- drafting-notes
Ch 2: The API 570 Code, Decoded — Part 2 opener. Teaches, in fully original words, what API
570 covers and does not cover (in-service piping already fabricated/installed/placed into
operation, mainly refining/petrochemical, vs. new-construction ASME B31.3 scope, vs. its
sister certifications API 510 for vessels and API 653 for aboveground storage tanks); the
piping-specific "piping system" vs. "piping circuit" definitions that organize
the rest of the book; the code's cast of roles (owner/user, inspection organization,
Authorized Piping Inspector, repair organization, engineer); certification and
recertification as an ongoing status; how API 570 and ASME B31.3 divide in-service vs.
new-construction authority; and the rerating authority chain (engineer justifies, Authorized
Piping Inspector confirms condition, owner/user accepts) as the piping-specific closer. Per
PP570-DRAFTING-CONVENTIONS.md, real-code facts about scope, role structure, certification
status, code-authority precedence, and rerating sequencing each carry an inline [VERIFY] plus
a SME-PUNCHLIST.md row — this chapter adds six new rows (14-19): scope/boundary, piping
system/circuit definitions, role structure, certification-maintained-via-recertification,
API-570-controls-on-overlap-with-B31.3, and the rerating authority chain. No API 570 or ASME
B31.3 text is quoted or closely paraphrased anywhere — no "shall be"/"shall not" language, no
reproduced definitions. All scenarios ("An inspector reviews...", "A plant engineer
proposes...") are invented. 35 drill Qs, correct-answer spread: A x9, B x9, C x8, D x9
(25.7%/25.7%/22.9%/25.7%) — sequence (programmatically generated and verified):
B,A,B,C,C,A,C,A,C,B,D,A,D,C,B,B,A,A,D,B,A,D,C,D,D,C,B,D,C,D,A,B,B,D,A — max same-letter run 2
(positions 24-25 D,D and 32-33 B,B); offset self-match rates k=1..4: 14.7%/21.2%/21.9%/25.8%,
all under the 40% threshold; no repeated 4-letter window anywhere (checked exhaustively).
Comment stripped at build.
-->

\newpage

# Part 2 · Closed-Book Core

# Chapter 2 · The API 570 Code, Decoded

Chapter 1 mapped the exam. This chapter maps the code the closed-book half expects you
to carry in your head: what API 570 actually governs, the two units of piping it organizes
its whole method around, who the code says does what, and how a piping system's officially
recognized rating actually gets changed. None of this is trivia. A candidate who cannot
place a scenario in the right scope, the right unit of analysis, or the right authority will
misread a large share of the questions in this book before ever reaching a calculation.

## 2.1 What API 570 Covers — The In-Service Piping Universe

**what it is.** API 570 governs the in-service side of a metallic piping system's life:
inspecting it, rating its condition, and overseeing any repair or alteration work on piping
that has already been fabricated, installed, and placed into operation — most commonly
inside refining and petrochemical facilities [VERIFY]. It picks up where new-construction
rules leave off and stays with the piping for the rest of its working life.

**why it matters.** Every scenario this book presents — a thickness reading on an elbow, a
repair decision on a corroded run, a rerate question on an aging circuit — sits inside this
in-service frame. Reading a scenario as a new-construction question sends you looking in the
wrong direction before you have even identified what is being asked.

**on the test.** Expect the phrase "already in service" or an equivalent detail (a piping
circuit with an inspection history, a line that has carried product for years) as the signal
that a scenario belongs inside API 570's authority rather than a new-construction code's.

**memory hook.** **API 570 lives with the pipe after it's already carrying product.**

## 2.2 What API 570 Doesn't Cover — Scope Boundaries

**what it is.** API 570 does not govern the design and fabrication of brand-new piping
before it is placed into service, and it does not govern pressure vessels or aboveground
storage tanks — those sit under sister certifications entirely, API 510 for vessels and API
653 for aboveground storage tanks [VERIFY]. A Piping Inspector working under API 570 also is
not expected to perform the excluded engineering math introduced in Chapter 1's exclusion
list.

**why it matters.** A candidate who cannot draw this boundary risks two failure modes on
test day: pulling in rules from a different code entirely, or spending study time mastering
a topic — new-piping design math, vessel rules, tank rules — that this exam does not test.

**on the test.** If a scenario describes piping still on the fabrication floor, not yet
placed in service, or describes a pressure vessel or a storage tank rather than a piping
system, that scenario sits outside API 570's working scope even if it sounds superficially
similar.

**memory hook.** **If it's still on the drawing board, or it isn't piping, it isn't 570's
job.**

## 2.3 Piping System and Piping Circuit — the Core Definitions

**what it is.** A **piping system** is the full interconnected network of pipe, fittings,
flanges, and valves at a facility. A **piping circuit** is a defined, bounded portion of
that system — generally running between two connected pieces of stationary equipment —
grouped together because it shares similar service, material, and corrosion exposure closely
enough to be inspected and evaluated as one unit [VERIFY]. Nearly every inspection, interval,
and record decision in this book is organized around the circuit, not the system as a whole.

**why it matters.** A system-wide average thickness figure would hide the one corroded run
inside it. Managing piping at the circuit level is what lets an inspector catch a localized
problem instead of burying it inside a plant-wide average.

**on the test.** Watch for "circuit" used as the working unit for a corrosion-rate,
interval, or record question — a scenario that instead describes "the whole system" is
usually setting up a distinction, not describing the level a real inspection decision is made
at.

**memory hook.** **The system is the whole network; the circuit is the piece you actually
manage.**

## 2.4 The Owner/User — Program Ownership

**what it is.** The **owner/user** is the party that owns or operates the facility where
the piping sits, and API 570 places responsibility for running an inspection program —
staffing it, funding it, and acting on what it finds — squarely on the owner/user, not on an
outside regulator showing up unannounced [VERIFY]. In practice, the owner/user builds and
maintains the inspection program that everything else in this book describes.

**why it matters.** Exam scenarios frequently hinge on *whose* responsibility a given
decision is. A candidate who assumes an outside party initiates every inspection or repair
decision will misattribute responsibility in a scenario built specifically to test that
attribution.

**on the test.** When a scenario asks "who is responsible for," start by asking whether the
action described is a program-ownership decision (owner/user) or a hands-on execution
decision (the roles covered next).

**memory hook.** **The owner/user owns the program — everyone else executes inside it.**

## 2.5 The Inspection Organization and the Authorized Piping Inspector

**what it is.** The hands-on inspection work is carried out by an **inspection
organization** employing one or more individuals holding the API 570 credential — the
**Authorized Piping Inspector**. This certified individual is the person whose sign-off
actually closes out an inspection finding, interval decision, or fitness determination under
the code [VERIFY]. The inspection organization can be an in-house department of the
owner/user or an independent third party the owner/user contracts, but either way the
certified individual performing the inspection is the party API 570 recognizes.

**why it matters.** A scenario that describes "an inspector performing a circuit
inspection" is describing this role specifically — not a general maintenance technician, and
not the owner/user's management chain in the abstract.

**on the test.** Watch for scenarios that test whether you can tell the difference between
someone merely present at an inspection (a technician running an NDE tool, for example) and
the certified individual whose determination actually governs the outcome.

**memory hook.** **The certification travels with the person, not the badge on the
building.**

## 2.6 The Repair Organization and the Engineer

**what it is.** When piping needs a repair or an alteration, that physical work is
performed by a **repair organization** — again, either an in-house group or an outside
contractor — operating to a quality program the owner/user has confirmed meets the
applicable requirements. Repair and alteration decisions that involve engineering judgment
(evaluating a flaw, sizing a repair, confirming a rerate is sound) call in an **engineer**, a
role distinct from the Authorized Piping Inspector even though the two frequently work the
same case together.

**why it matters.** A scenario that blends "who assesses the damage," "who performs the weld
repair," and "who signs off that the repair is acceptable" is testing whether you can
separate these three roles rather than collapsing them into one generic "the inspector
handled it."

**on the test.** If a scenario describes engineering calculations behind a repair decision,
expect the engineer role to be in play; if it describes the physical repair work itself,
expect the repair organization; if it describes confirming the finished repair against the
record, expect the Authorized Piping Inspector.

**memory hook.** **One flaw, three roles: the engineer judges it, the repair organization
fixes it, the inspector confirms it.**

## 2.7 Certification — What "Certified" Actually Means

**what it is.** Passing the API 570 exam earns an individual the Authorized Piping
Inspector credential itself — the certification belongs to the person, not to whichever
inspection organization or facility currently employs them [VERIFY]. Chapter 1 covered
whether a candidate is eligible to sit the exam; this section covers what a candidate has
actually earned once they pass it: standing to be the certified individual API 570 recognizes
under Chapter 2's role structure, wherever that individual goes to work next.

**why it matters.** A scenario that asks whether a certified individual's authority follows
them to a new employer, or whether a facility can simply designate its own inspector without
the credential, is testing this exact point.

**on the test.** Treat the credential as attached to the individual, portable across
employers, rather than a status a facility grants informally to whoever it assigns to the
job.

**memory hook.** **You earn the credential — you don't borrow it from your employer.**

## 2.8 Recertification — Maintaining Status Over Time

**what it is.** Holding the API 570 credential is not a one-time achievement that never
needs revisiting. API requires certified individuals to maintain their certification through
a recertification process on a defined multi-year cycle, generally tied to a minimum share of
time spent on piping inspection work, ongoing continuing-education credit, and a periodic
short-form knowledge check rather than a full repeat of the initial exam [VERIFY — confirm
the current mechanics directly with API]. A candidate who passes the initial exam is
certified from that point forward only as long as recertification requirements continue to be
met.

**why it matters.** Scenarios that describe a long-tenured inspector, or that ask what
happens to someone's authority to sign off findings after years away from the field, are
testing whether you understand certification as an ongoing status rather than a permanent
credential earned once.

**on the test.** Treat "certified" as a status that must be actively maintained, not a
one-time badge — and confirm the current recertification requirements with API directly
rather than assuming a specific interval [VERIFY].

**memory hook.** **Certified is a status you keep earning, not a trophy you keep forever.**

## 2.9 API 570 vs. ASME B31.3 — New-Construction vs. In-Service Authority

**what it is.** ASME B31.3, Process Piping, is the code a piping system was originally
designed and fabricated to before it ever entered service. Once that same piping is placed
into service, API 570 becomes the governing code for its ongoing inspection, rating, repair,
and alteration — and where the two documents' rules appear to overlap on an in-service
question, API 570's in-service-specific direction is understood to control [VERIFY]. ASME
B31.3 does not disappear from the picture; it remains the reference for the original design
basis a piping system is measured against, and it also supplies specific values (a quality
factor, a design formula) API 570 leans on for in-service calculations — but API 570 is the
one steering the in-service decision itself.

**why it matters.** A scenario that names both codes is testing whether you know which one
is actually in charge of the decision being described. Treating ASME B31.3 as equally
authoritative for an in-service repair decision — rather than deferring to API 570's
in-service direction — is a common wrong turn.

**on the test.** If the scenario is about piping already running, start from API 570's
authority first, then reach into ASME B31.3 only for the original design values (thickness,
joint quality factor) the in-service calculation needs.

**memory hook.** **ASME B31.3 built it once; API 570 runs it for life.**

## 2.10 Rerating Authority Chain — Who Can Change a Piping System's Rating

**what it is.** A **rerate** formally changes a piping system's officially recognized
pressure and/or temperature rating — a distinct action from a routine repair or alteration.
Changing that rating is not a single person's call: the **engineer** performs the calculation
justifying the proposed new rating against the piping's current actual condition, the
**Authorized Piping Inspector** confirms that the physical condition found in the field
actually supports operating at that new rating, and the **owner/user** formally accepts
responsibility for operating the piping at the new rating going forward — in that sequence
[VERIFY]. The result is documented in the piping circuit's record.

**why it matters.** A scenario that compresses a rerate into "the inspector approved the new
pressure" or "the owner/user decided to raise the rating" is skipping the roles that actually
justify and confirm the change. A rerate that skips the engineering justification or the
condition confirmation is not a complete rerate under the code's authority chain.

**on the test.** If a scenario describes piping being asked to run at a higher pressure or
temperature than its current rating, expect the question to test whether you can place the
engineer's calculation, the inspector's field confirmation, and the owner/user's acceptance
in their correct roles and order — not collapse them into one generic approval.

**memory hook.** **Rerating isn't one signature — it's the engineer's math, the inspector's
confirmation, and the owner/user's acceptance, in that order.**

\newpage

## Chapter 2 Drill

**Q1.** Which best describes the universe of piping API 570 governs?
A. Piping systems and pressure vessels evaluated together under one shared in-service certification program
B. Metallic piping already placed into service, commonly refining and petrochemical settings [VERIFY]
C. Piping still on the fabrication floor, before ever being placed in service at all
D. Piping operating outside any refining or petrochemical facility, regardless of its service history

**Q2.** A scenario describes a piping circuit with an existing inspection history and years of carrying product. What does that detail signal about which authority governs the scenario?
A. It signals the scenario sits inside API 570's in-service authority
B. It signals a new-construction question governed by ASME B31.3 alone
C. It signals a vessel question governed by API 510 instead
D. It signals a storage-tank question governed by API 653 instead

**Q3.** A candidate encounters a practice question asking them to design the wall thickness of a new pipe run still on the fabrication floor. What does this chapter say about that scenario?
A. It falls inside API 570's scope, since the run will eventually carry product
B. It sits outside API 570's working scope
C. It is governed by API 570's rerating authority chain
D. It is a core topic tested on the closed-book half of this exam

**Q4.** Which of the following best distinguishes API 570 from its sister certifications covering vessels and storage tanks?
A. API 570 covers all three equipment types under one combined credential
B. Piping, vessels, and tanks are covered by API 570's excluded-topics list rather than by separate certifications
C. API 570 is scoped specifically to piping, and vessels and aboveground storage tanks are governed by API 510 and API 653 [VERIFY]
D. API 570 applies to piping smaller than a stated diameter threshold specifically

**Q5.** A scenario describes a pressure vessel receiving a repair evaluation, with no piping involved. Which of the following applies?
A. API 570 governs the scenario because pressure vessels are piping-adjacent equipment
B. The scenario cannot be answered without a rerate
C. The scenario sits outside API 570's scope, since vessels fall under API 510 [VERIFY]
D. The scenario is governed by API 570's exclusion list rather than by a sister certification

**Q6.** According to this chapter, is a Piping Inspector expected to perform the engineering math excluded from this exam's scope, as introduced in Chapter 1?
A. No, the excluded math sits outside this exam's tested scope
B. Yes, in every scenario involving a rerate
C. Yes, but for piping operating underground specifically
D. No, but for piping in refining service specifically

**Q7.** What is a "piping system," as this chapter defines it?
A. A single length of pipe between two flanges, with no fittings included
B. A synonym for a piping circuit, used interchangeably in this book
C. The full interconnected network of pipe, fittings, flanges, and valves at a facility [VERIFY]
D. A term reserved for piping that has not yet been placed into service

**Q8.** What is a "piping circuit," as this chapter defines it?
A. A defined, bounded portion of a piping system grouped by similar service, material, and corrosion exposure [VERIFY]
B. The entire interconnected network of pipe at a facility, with no internal subdivisions
C. A term used for piping operating under risk-based inspection specifically
D. A record maintained solely by the repair organization

**Q9.** Why does this chapter say a system-wide average thickness figure can hide a real problem?
A. Because system-wide averages are more accurate than circuit-level readings
B. Because a system-wide average is not a figure API 570 recognizes
C. It can mask a localized corroded run inside the average
D. Because the owner/user alone is permitted to calculate a system-wide average

**Q10.** A scenario describes "the circuit" as the unit a corrosion-rate decision is being made at. What does this chapter say about that framing?
A. It reflects an error, since API 570 organizes decisions at the whole-system level
B. It matches how this book says most inspection, interval, and record decisions are organized [VERIFY]
C. It is valid for piping operating underground specifically
D. It reflects a rerate decision rather than a corrosion-rate decision

**Q11.** Who does API 570 place primary responsibility on for running a facility's piping inspection program?
A. The repair organization contracted for the most recent repair
B. A regional government inspector who visits unannounced
C. The original piping fabricator, regardless of how long ago it was installed
D. The owner/user of the facility where the piping operates [VERIFY]

**Q12.** A scenario asks who is responsible for staffing, funding, and acting on the findings of a facility's piping inspection program. Which role does this chapter identify as bearing that responsibility?
A. The owner/user
B. The engineer
C. The repair organization
D. Any outside party not affiliated with the facility

**Q13.** What is the practical difference this chapter draws between a "program-ownership decision" and a "hands-on execution decision"?
A. Hands-on execution decisions are made by outside regulators rather than by the facility's own roles
B. There is no meaningful difference between the two kinds of decision at all
C. Program-ownership decisions are made by the repair organization rather than the owner/user
D. Owner/user owns the program; inspection/repair/engineering roles carry out execution

**Q14.** Why does this chapter caution against assuming an outside regulator initiates every inspection or repair decision at a facility?
A. Because repair organizations are legally required to initiate every decision
B. Because engineers are barred from participating in repair decisions
C. Because the owner/user bears responsibility for running the inspection program under API 570 [VERIFY]
D. Because outside regulators operate independently of a facility's day-to-day program

**Q15.** Who is the certified individual whose sign-off actually closes out an inspection finding or fitness determination under API 570?
A. Any maintenance technician present during the inspection
B. The Authorized Piping Inspector [VERIFY]
C. The facility's general manager
D. The original piping fabricator

**Q16.** A scenario describes a technician operating an NDE tool during an inspection, separate from the certified individual whose determination governs the outcome. What distinction is this scenario testing?
A. Whether the inspection organization must be structured as a third-party contractor rather than in-house
B. Distinguishing someone present at an inspection from the one whose determination governs it
C. Whether NDE tools of any kind are permitted for use under API 570 generally
D. Whether the technician automatically becomes the Authorized Piping Inspector as a result

**Q17.** Can an inspection organization be an in-house department of the owner/user rather than an outside contractor?
A. Yes — in-house or contracted, as long as the certified individual performing the work holds the credential
B. No — API 570 requires the inspection organization to be an independent, unaffiliated third party
C. No — a government agency of some kind must serve as the inspection organization
D. Yes, but for piping operating outside refining or petrochemical facilities specifically

**Q18.** What does this chapter mean by "the certification travels with the person, not the badge on the building"?
A. Certification status is tied to the specific certified individual performing the work, regardless of which organization employs them
B. Certification is automatically transferred to any technician working at a certified facility
C. API 570 recognizes the facility's name on the building, not the individual, as the certified party
D. Certification applies to buildings, not to piping

**Q19.** Which role does this chapter identify as performing the physical work of a repair or alteration once it is decided piping needs one?
A. The owner/user, coordinating the work directly without involving a repair organization
B. The examiner, who performs and evaluates NDE against acceptance criteria
C. The engineer, sizing the repair using calculations alone
D. The repair organization, working to a confirmed quality program

**Q20.** A scenario requires evaluating a flaw and sizing an appropriate repair using engineering judgment. Which role does this chapter say is called in for that work?
A. The repair organization's front-office staff
B. The engineer
C. The Authorized Piping Inspector, acting alone
D. A regional government inspector

**Q21.** According to this chapter, does the API 570 credential belong to the individual or to the inspection organization currently employing them?
A. It belongs to the individual, portable across employers [VERIFY]
B. It belongs to whichever organization currently employs the individual
C. It belongs jointly to the individual and the owner/user of their current facility
D. It belongs to the facility's general manager

**Q22.** A scenario asks whether a facility can simply designate its own inspector without that person holding the API 570 credential. What does this chapter say?
A. Yes, provided the facility documents the designation in the piping circuit record
B. Yes, but for external inspection work specifically
C. No, a government inspector may be designated without the credential instead
D. No, the credential is attached to a certified individual, not informally granted by a facility

**Q23.** According to this chapter's memory hook on certification, how should a candidate think about the credential once earned?
A. As a status borrowed from the employer for as long as that job lasts
B. As a status tied to the specific facility where it was first earned
C. As a status a candidate earns and does not merely borrow from an employer
D. As a status that expires automatically upon changing employers

**Q24.** What does this chapter say about whether the API 570 credential is a permanent, one-time achievement?
A. It applies during the calendar year it was earned
B. It expires automatically the moment a candidate changes employers
C. It is permanent once earned, with no further requirements
D. Maintained through recertification on a defined cycle [VERIFY]

**Q25.** A scenario describes a long-tenured inspector and asks what happens to their authority to sign off findings after an extended period away from active fieldwork. What concept is this scenario testing?
A. The rerating authority chain
B. The owner/user's program-ownership responsibility for staffing
C. The API 570 vs. ASME B31.3 authority split
D. Ongoing status maintained via recertification [VERIFY]

**Q26.** What does this chapter recommend a candidate do regarding the exact recertification interval, rather than assuming a specific number of years?
A. Assume recertification renews automatically with no owner/user or API involvement
B. Ignore recertification, since it is not part of the exam's tested scope
C. Confirm the current recertification requirements directly with API [VERIFY]
D. Assume the interval is identical to the eligibility ladder for initial certification

**Q27.** Before a piping system is placed into service, which code governs its original design and fabrication, according to this chapter?
A. API 570 governs it from the start, before any ASME involvement
B. ASME B31.3 [VERIFY]
C. ASME PCC-2 governs the original fabrication
D. API RP 574 governs the original fabrication

**Q28.** Once piping is placed into service, which code becomes the governing authority for its ongoing inspection, rating, repair, and alteration?
A. ASME B16.5, the flange-rating standard
B. ASME Section IX, the welding qualification code
C. ASME Section V, the nondestructive examination code
D. API 570 [VERIFY]

**Q29.** Where API 570 and ASME B31.3 appear to overlap on an in-service decision, which chapter's teaching says controls?
A. ASME B31.3 controls, since it is the original design code
B. Whichever code the repair organization prefers to cite
C. API 570's in-service direction is understood to control [VERIFY]
D. Neither code applies; the effectivity sheet governs instead

**Q30.** A scenario names both API 570 and ASME B31.3 while describing piping already running in service. What does this chapter recommend as the first step?
A. Apply whichever of the two codes happens to have been published more recently
B. Ignore API 570 and default straight to ASME B31.3's new-construction rules
C. Treat the two codes as offering no distinct authority from each other whatsoever
D. Start from API 570's authority, then reach into B31.3 only for design values needed

**Q31.** What does a "rerate" formally change, according to this chapter?
A. A piping system's officially recognized pressure and/or temperature rating [VERIFY]
B. The identity of the piping's original fabricator
C. The owner/user's inspection-program budget
D. The exam window a candidate is scheduled to sit

**Q32.** According to this chapter's rerating authority chain, which role performs the calculation justifying a proposed new rating against the piping's current actual condition?
A. The Authorized Piping Inspector, acting alone
B. The engineer [VERIFY]
C. The repair organization's front-office staff
D. The owner/user

**Q33.** After the engineer's calculation, which role confirms that the physical condition found in the field actually supports operating at the new rating?
A. A regional government inspector
B. The Authorized Piping Inspector [VERIFY]
C. The repair organization
D. The original piping fabricator

**Q34.** A scenario compresses a rerate into "the owner/user decided to raise the pressure rating," with no mention of an engineering calculation or a field confirmation. What is this chapter's caution about that framing?
A. It correctly reflects the complete rerating authority chain
B. It is irrelevant, since API 570 does not distinguish a rerate from a routine repair
C. It applies to temperature rerates, not pressure rerates
D. It skips the roles that actually justify and confirm the change [VERIFY]

**Q35.** According to this chapter's memory hook, what is the correct order of roles in a complete rerate?
A. The engineer's math, the inspector's confirmation, the owner/user's acceptance [VERIFY]
B. The owner/user's acceptance, the engineer's math, the inspector's confirmation
C. The inspector's confirmation, the owner/user's acceptance, the engineer's math
D. All three roles act simultaneously with no defined order

\newpage

### Answer key

**Q1: B** — API 570 governs already-in-service metallic piping systems, most commonly in refining and petrochemical facilities [VERIFY], not vessels, tanks, or piping still on the fabrication floor.
**Q2: A** — An existing inspection history and years of carrying product are signs of in-service piping, placing the scenario inside API 570's authority.
**Q3: B** — Piping still on the fabrication floor sits outside API 570's in-service scope, regardless of what it will eventually carry.
**Q4: C** — API 570 is scoped to piping specifically; vessels and aboveground storage tanks are governed by the sister certifications API 510 and API 653 [VERIFY].
**Q5: C** — A scenario about a pressure vessel, with no piping involved, sits outside API 570's scope and belongs to API 510 [VERIFY].
**Q6: A** — The engineering math excluded from this exam's tested scope, as introduced in Chapter 1, remains outside scope regardless of the scenario.
**Q7: C** — A piping system is the full interconnected network of pipe, fittings, flanges, and valves at a facility [VERIFY].
**Q8: A** — A piping circuit is a defined, bounded portion of a piping system grouped by similar service, material, and corrosion exposure [VERIFY].
**Q9: C** — A system-wide average can mask a localized corroded run that a circuit-level view would catch.
**Q10: B** — This book organizes most inspection, interval, and record decisions at the circuit level, not the whole-system level [VERIFY].
**Q11: D** — API 570 places responsibility for running the inspection program on the owner/user of the facility [VERIFY].
**Q12: A** — The owner/user bears responsibility for staffing, funding, and acting on the inspection program's findings.
**Q13: D** — Program-ownership decisions belong to the owner/user; hands-on execution belongs to the inspection, repair, and engineering roles that carry it out.
**Q14: C** — Responsibility for the inspection program rests with the owner/user under API 570, not an outside regulator [VERIFY].
**Q15: B** — The Authorized Piping Inspector is the certified individual whose sign-off closes out an inspection finding [VERIFY].
**Q16: B** — The scenario tests whether a candidate can distinguish someone merely present (a technician) from the certified individual whose determination governs the outcome.
**Q17: A** — The inspection organization can be in-house or an outside contracted party, as long as the certified individual performing the work holds the credential.
**Q18: A** — Certification status attaches to the specific certified individual, not to whichever organization or building employs them.
**Q19: D** — The repair organization performs the physical repair or alteration work, operating to a confirmed quality program.
**Q20: B** — The engineer is called in for engineering judgment behind evaluating a flaw and sizing a repair.
**Q21: A** — The credential belongs to the certified individual and is portable across employers [VERIFY].
**Q22: D** — The credential is attached to a certified individual and is not informally granted by a facility to whoever it assigns to the job.
**Q23: C** — The credential is a status earned by the individual, not merely borrowed from an employer.
**Q24: D** — Certification must be actively maintained through recertification on a defined cycle tied to continuing experience, continuing education, and a periodic knowledge check [VERIFY].
**Q25: D** — The scenario tests whether a candidate understands certification as an ongoing status requiring continued recertification, not a one-time credential [VERIFY].
**Q26: C** — Confirm the current recertification requirements directly with API rather than assuming a specific interval [VERIFY].
**Q27: B** — ASME B31.3 governs a piping system's original design and fabrication before it is placed into service [VERIFY].
**Q28: D** — API 570 becomes the governing code for ongoing inspection, rating, repair, and alteration once piping is in service [VERIFY].
**Q29: C** — Where the two codes appear to overlap on an in-service question, API 570's in-service-specific direction is understood to control [VERIFY].
**Q30: D** — Start from API 570's authority for in-service piping, reaching into ASME B31.3 only for the original design values needed.
**Q31: A** — A rerate formally changes a piping system's officially recognized pressure and/or temperature rating [VERIFY].
**Q32: B** — The engineer performs the calculation justifying the proposed new rating against the piping's current actual condition [VERIFY].
**Q33: B** — The Authorized Piping Inspector confirms that the field condition actually supports operating at the new rating [VERIFY].
**Q34: D** — Compressing a rerate into a single generic approval skips the engineering justification and field confirmation the authority chain requires [VERIFY].
**Q35: A** — The engineer's math comes first, then the inspector's field confirmation, then the owner/user's formal acceptance [VERIFY].

\newpage
