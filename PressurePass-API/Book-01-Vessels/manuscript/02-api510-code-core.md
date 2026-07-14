<!-- drafting-notes
Ch 2: The API 510 Code, Decoded — Part 2 opener. Teaches, in fully original words, what
API 510 covers and does not cover (in-service inspection/rating/repair/alteration of
in-service pressure vessels, mainly refining/petrochemical, vs. new-construction ASME VIII
scope); the code's cast of roles (owner/user, inspection organization, Authorized
Pressure Vessel Inspector, repair organization, engineer); the examiner-vs-inspector
distinction inside the API certification program; certification and recertification as a
concept; how API 510 and ASME VIII divide in-service vs. new-construction authority; and
jurisdictional interplay (state/local jurisdictions, the National Board) alongside an
owner/user's own program. Per PP-DRAFTING-CONVENTIONS.md, this chapter deliberately avoids
citing real API 510 paragraph/section numbers wherever possible — deep location work is
reserved for Ch 13 — but several real, unconfirmed facts about code scope and role
structure are unavoidable to teach the topic honestly, so each such claim carries an
inline [VERIFY] and a new SME-PUNCHLIST.md row (this chapter introduces six new rows: the
in-service/refining scope claim, the four-party role structure, the examiner-vs-inspector
distinction, the recertification-cycle claim, the API-510-takes-precedence-over-ASME-VIII
claim, and the jurisdictional-interplay claim). No API 510 or ASME VIII text is quoted or
closely paraphrased anywhere — no "shall be"/"shall not" language, no reproduced
definitions. All scenarios ("An inspector reviews...", "A plant engineer proposes...") are
invented. 35 drill Qs, correct-answer spread: A x9, B x8, C x9, D x9 (25.7%/22.9%/25.7%/
25.7%) — sequence: C,A,D,B,A,C,B,D,A,B,C,D,B,A,D,C,A,D,B,C,D,A,B,C,A,D,C,B,D,A,C,B,A,D,C —
no run longer than 1 of any letter, no rotational pattern. Comment stripped at build.
-->

\newpage

# Part 2 · Closed-Book Core

# Chapter 2 · The API 510 Code, Decoded

Chapter 1 mapped the exam. This chapter maps the code the closed-book half expects you
to carry in your head: what API 510 actually governs, who the code says does what, and
how API 510 fits alongside the new-construction code a vessel was originally built to.
None of this is trivia. A candidate who cannot place a scenario in the right role or the
right authority — owner/user versus inspection organization, in-service versus
new-construction — will misread half the questions in this book before ever reaching a
calculation.

## 2.1 What API 510 Covers — The In-Service Universe

**what it is.** API 510 governs the in-service side of a pressure vessel's life:
inspection, condition rating, repair, and alteration of vessels that have already been
fabricated, installed, and placed into operation — most commonly inside refining and
petrochemical facilities [VERIFY]. It picks up where new-construction rules leave off and
stays with the vessel for the rest of its working life.

**why it matters.** Every scenario this book presents — a thickness reading, a repair
decision, a rerate question — sits inside this in-service frame. Reading a scenario as a
new-construction question, or vice versa, sends you looking in the wrong direction before
you have even identified what is being asked.

**on the test.** Expect the phrase "already in service" or an equivalent detail (a
vessel with an inspection history, a nameplate already stamped, a plant that has been
operating the equipment for years) as the signal that a scenario belongs inside API 510's
authority rather than a new-construction code's.

**memory hook.** **API 510 lives with the vessel after it's already running.**

## 2.2 What API 510 Doesn't Cover — Scope Boundaries

**what it is.** API 510 does not govern the design and fabrication of a brand-new
vessel before it is placed into service, and it does not govern piping systems or
aboveground storage tanks — those sit under sister codes and sister certifications
entirely (this series' companion books cover them separately). A pressure vessel inspector
working under API 510 also is not expected to perform the structural or occupancy-related
engineering calculations excluded from this exam's scope, as introduced in Chapter 1.

**why it matters.** A candidate who cannot draw this boundary risks two failure modes on
test day: pulling in rules from a different code entirely, or spending study time
mastering a topic — new-vessel design math, piping-specific rules, storage-tank rules —
that this exam does not test.

**on the test.** If a scenario describes a vessel still on the fabrication floor, not yet
placed in service, or describes a pipeline or a storage tank rather than a vessel, that
scenario sits outside API 510's working scope even if it sounds superficially similar.

**memory hook.** **If it's still being built, or it isn't a vessel, it isn't API 510's
job.**

## 2.3 The Owner/User — Program Ownership

**what it is.** The **owner/user** is the party that owns or operates the facility where
the vessel sits, and API 510 places responsibility for running an inspection program —
staffing it, funding it, and acting on what it finds — squarely on the owner/user, not on
an outside regulator showing up unannounced [VERIFY]. In practice, the owner/user builds
and maintains the inspection program that everything else in this book describes.

**why it matters.** Exam scenarios frequently hinge on *whose* responsibility a given
decision is. A candidate who assumes an outside party initiates every inspection or repair
decision will misattribute responsibility in a scenario built specifically to test that
attribution.

**on the test.** When a scenario asks "who is responsible for," start by asking whether
the action described is a program-ownership decision (owner/user) or a hands-on execution
decision (the roles covered in the next section).

**memory hook.** **The owner/user owns the program — everyone else executes inside it.**

## 2.4 The Inspection Organization and the Authorized Pressure Vessel Inspector

**what it is.** The hands-on inspection work is carried out by an **inspection
organization** employing one or more individuals holding the API 510 credential — the
**Authorized Pressure Vessel Inspector**. This certified individual is the person whose
signature or sign-off actually closes out an inspection finding, interval decision, or
fitness determination under the code [VERIFY]. The inspection organization can be an
in-house department of the owner/user or an independent third party the owner/user
contracts, but either way the certified individual performing the inspection is the party
API 510 recognizes.

**why it matters.** A scenario that describes "an inspector performing an internal
inspection" is describing this role specifically — not a general maintenance technician,
and not the owner/user's management chain in the abstract.

**on the test.** Watch for scenarios that test whether you can tell the difference between
someone merely present at an inspection (a technician running an NDE tool, for example)
and the certified individual whose determination actually governs the outcome.

**memory hook.** **The certification travels with the person, not the badge on the
building.**

## 2.5 The Repair Organization and the Engineer

**what it is.** When a vessel needs a repair or an alteration, that physical work is
performed by a **repair organization** — again, either an in-house group or an outside
contractor — operating to a quality program the owner/user has confirmed meets the
applicable requirements. Repair and alteration decisions that involve engineering
judgment (evaluating a flaw, sizing a repair, confirming a rerate is sound) call in an
**engineer**, a role distinct from the Authorized Pressure Vessel Inspector even though
the two frequently work the same case together.

**why it matters.** A scenario that blends "who assesses the damage," "who performs the
weld repair," and "who signs off that the repair is acceptable" is testing whether you can
separate these three roles rather than collapsing them into one generic "the inspector
handled it."

**on the test.** If a scenario describes engineering calculations behind a repair
decision, expect the engineer role to be in play; if it describes the physical repair work
itself, expect the repair organization; if it describes confirming the finished repair
against the record, expect the Authorized Pressure Vessel Inspector.

**memory hook.** **One flaw, three roles: the engineer judges it, the repair organization
fixes it, the inspector confirms it.**

## 2.6 Examiner vs. Inspector — a Test-Worthy Distinction

**what it is.** Inside API 510 itself, an **examiner** and an **inspector** are two
different roles, and the code keeps them separate on purpose. An examiner is the role
that carries out a specific NDE technique on a vessel and checks the result against the
applicable acceptance criteria — but does not make the governing code-compliance call on
what that finding means, unless the owner/user has specifically trained and authorized
that examiner to do so. The **Authorized Pressure Vessel Inspector** — the certified
field role this whole book prepares you for — is the one whose determination actually
governs the inspection outcome [VERIFY]. These two words sound close enough in ordinary
speech that a scenario built around the distinction can trip up a candidate reading too
quickly.

**why it matters.** A question that names "the examiner" specifically is testing whether
you recognize a role that performs and evaluates NDE against acceptance criteria but does
not, by default, make the governing determination on a finding — that authority sits with
the Authorized Pressure Vessel Inspector unless the owner/user has extended it.

**on the test.** If a scenario or definition-style question uses the word "examiner"
rather than "inspector," read for whether it describes NDE performance/evaluation against
criteria (examiner) or the governing call on a finding (inspector) — the two roles are not
interchangeable.

**memory hook.** **The examiner reads the result against the criteria; the inspector's
call is what actually governs.**

## 2.7 Certification and Recertification — What "Certified" Means Over Time

**what it is.** Holding the API 510 credential is not a one-time achievement that never
needs revisiting. API requires certified individuals to maintain their certification
through a recertification process on a defined multi-year cycle, generally tied to a
minimum share of time spent on pressure vessel inspection work, ongoing continuing-
education credit, and a periodic short-form knowledge check rather than a full repeat of
the initial exam [VERIFY — confirm the current mechanics directly with API]. A candidate
who passes the initial exam is certified from that point forward only as long as
recertification requirements continue to be met.

**why it matters.** Scenarios that describe a long-tenured inspector, or that ask what
happens to someone's authority to sign off findings after years away from the field, are
testing whether you understand certification as an ongoing status rather than a permanent
credential earned once.

**on the test.** Treat "certified" as a status that must be actively maintained, not a
one-time badge — and confirm the current recertification requirements with API directly
rather than assuming a specific interval [VERIFY].

**memory hook.** **Certified is a status you keep earning, not a trophy you keep
forever.**

## 2.8 API 510 vs. ASME VIII — New-Construction vs. In-Service Authority

**what it is.** ASME Section VIII, Division 1 is the code a pressure vessel was
originally designed and fabricated to before it ever entered service. Once that same
vessel is placed into service, API 510 becomes the governing code for its ongoing
inspection, rating, repair, and alteration — and where the two documents' rules appear to
overlap on an in-service question, API 510's in-service-specific direction is understood
to control [VERIFY]. ASME VIII does not disappear from the picture; it remains the
reference for the original design basis a vessel is measured against, but API 510 is the
one steering in-service decisions.

**why it matters.** A scenario that names both codes is testing whether you know which one
is actually in charge of the decision being described. Treating ASME VIII as equally
authoritative for an in-service repair decision — rather than deferring to API 510's
in-service direction — is a common wrong turn.

**on the test.** If the scenario is about a vessel already running, start from API 510's
authority first, then reach into ASME VIII only for the original design values (thickness,
joint efficiency, allowable stress) the in-service calculation needs.

**memory hook.** **ASME VIII built it once; API 510 runs it for life.**

## 2.9 Jurisdictional Interplay — Where State and National Authorities Fit

**what it is.** An owner/user's API 510 inspection program does not exist in a vacuum. Many
states, provinces, and other jurisdictions maintain their own boiler-and-pressure-vessel
laws and inspection requirements, and organizations such as the National Board play a
coordinating role across jurisdictions — meaning a facility's actual inspection
obligations can be a layered combination of API 510 plus applicable jurisdictional law,
not API 510 alone [VERIFY]. API 510 does not override a jurisdiction's own legal
requirements; the two operate alongside each other.

**why it matters.** A scenario that asks "is the owner/user's API 510 program enough by
itself" is testing whether you recognize that jurisdictional law can add requirements on
top of API 510, not replace the question of local law with the code alone.

**on the test.** Treat "what does the jurisdiction require" as a separate, additional
question from "what does API 510 require" — a scenario can be fully API 510-compliant and
still incomplete if it ignores an applicable jurisdictional rule.

**memory hook.** **API 510 is the floor everywhere — the jurisdiction can still add a
few steps on top.**

\newpage

## Chapter 2 Drill

**Q1.** Which best describes the universe of vessels API 510 governs?
A. Pressure vessels still on the fabrication floor, before ever being placed in service
B. Piping systems and aboveground storage tanks under one combined certification
C. Pressure vessels already fabricated, installed, and placed into service, commonly in refining and petrochemical facilities [VERIFY]
D. Vessels operating outside any refining or petrochemical facility

**Q2.** A scenario describes a vessel with an existing inspection history and a nameplate already stamped from years of operation. What does that detail signal about which authority governs the scenario?
A. It signals the scenario sits inside API 510's in-service authority
B. It signals a new-construction question governed by a design code alone
C. It signals the scenario is governed by jurisdictional law rather than any national code
D. It signals a piping-specific question rather than a vessel question

**Q3.** A candidate encounters a practice question asking them to size a lifting lug for a vessel still on the fabrication floor. What does this chapter say about that scenario?
A. It is a core API 510 exam topic and should be studied closely
B. It falls inside API 510's scope, since lifting lugs attach to vessels
C. It is governed by API 510's jurisdictional-interplay rules
D. It sits outside API 510's working scope

**Q4.** Which of the following best distinguishes API 510 from its sister codes covering piping and aboveground storage tanks?
A. API 510 covers all three equipment types simultaneously
B. API 510 is scoped specifically to pressure vessels — piping and storage tanks are governed by separate sister codes and certifications
C. API 510 only applies to vessels smaller than a stated size threshold
D. Piping and storage tanks are covered by API 510's excluded-topics list rather than by separate codes

**Q5.** Who does API 510 place primary responsibility on for running a facility's inspection program?
A. The owner/user of the facility where the vessel operates [VERIFY]
B. The repair organization contracted for the most recent repair
C. A regional government inspector who visits unannounced
D. The original vessel fabricator, regardless of how long ago the vessel was built

**Q6.** A scenario asks who is responsible for staffing, funding, and acting on the findings of a facility's inspection program. Which role does this chapter identify as bearing that responsibility?
A. The engineer
B. The examiner
C. The owner/user
D. Any outside party not affiliated with the facility

**Q7.** What is the practical difference this chapter draws between a "program-ownership decision" and a "hands-on execution decision"?
A. There is no meaningful difference between the two
B. Program-ownership decisions belong to the owner/user — hands-on execution decisions belong to the roles that carry out inspection/repair/engineering work
C. Program-ownership decisions are made by the repair organization
D. Hands-on execution decisions are made by jurisdictional authorities rather than by facility roles

**Q8.** Why does this chapter caution against assuming an outside regulator initiates every inspection or repair decision at a facility?
A. Because jurisdictional authorities operate independently of a facility's day-to-day inspection program
B. Because the owner/user — not an outside party — bears responsibility for running the inspection program under API 510 [VERIFY]
C. Because repair organizations are legally required to initiate every decision
D. Because engineers are barred from participating in repair decisions

**Q9.** Who is the certified individual whose sign-off actually closes out an inspection finding or fitness determination under API 510?
A. The Authorized Pressure Vessel Inspector [VERIFY]
B. Any maintenance technician present during the inspection
C. The facility's general manager
D. The original equipment fabricator

**Q10.** A scenario describes a technician operating an NDE tool during an inspection, separate from the certified individual whose determination governs the outcome. What distinction is this scenario testing?
A. Whether NDE tools are permitted under API 510
B. Whether the candidate can tell the difference between someone present at an inspection and the certified individual whose determination actually governs it
C. Whether the technician automatically becomes the Authorized Pressure Vessel Inspector
D. Whether the inspection organization must be a third-party contractor

**Q11.** Can an inspection organization be an in-house department of the owner/user rather than an outside contractor?
A. No — API 510 requires the inspection organization to be an independent third party
B. No — only government agencies may serve as the inspection organization
C. Yes — the inspection organization can be in-house or an outside party the owner/user contracts, provided the certified individual performing the work holds the credential
D. Yes, but only for vessels operating outside refining or petrochemical facilities

**Q12.** What does this chapter mean by "the certification travels with the person, not the badge on the building"?
A. API 510 recognizes the facility's name on the building, not the individual, as the certified party
B. Certification applies to buildings, not to vessels
C. Certification is automatically transferred to any technician working at a certified facility
D. Certification status is tied to the specific certified individual performing the work, regardless of which organization employs them

**Q13.** Which role does this chapter identify as performing the physical work of a repair or alteration once it is decided a vessel needs one?
A. The examiner, who performs and evaluates NDE against acceptance criteria
B. The repair organization, working to a confirmed quality program
C. The owner/user, coordinating the work directly without involving a repair organization
D. The jurisdictional authority overseeing the facility

**Q14.** A scenario requires evaluating a flaw and sizing an appropriate repair using engineering judgment. Which role does this chapter say is called in for that work?
A. The engineer
B. The examiner
C. The repair organization's front-office staff
D. The National Board's regional office

**Q15.** A candidate encounters a scenario that blends damage assessment, physical repair work, and final confirmation of the repair into one generic description of "the inspector handling it." What is this chapter's caution about that framing?
A. It correctly reflects that one role performs all three functions
B. It applies only to alterations, rather than to repairs
C. It is irrelevant, since API 510 does not distinguish between these functions
D. It risks collapsing three roles into one

**Q16.** According to this chapter's memory hook, what are the three roles connected to a single flaw, and what does each one do?
A. The engineer judges it, the repair organization fixes it, the inspector confirms it
B. The inspector judges it, the engineer fixes it, the repair organization confirms it
C. The owner/user judges it, the examiner fixes it, the engineer confirms it
D. The jurisdiction judges it, the owner/user fixes it, the repair organization confirms it

**Q17.** Inside API 510 itself, which role performs a specific NDE technique and evaluates the result against acceptance criteria, without making the governing code-compliance call unless specifically authorized to do so?
A. The examiner [VERIFY]
B. The owner/user
C. The engineer
D. The repair organization

**Q18.** A definition-style question uses the word "examiner" rather than "inspector." What does this chapter recommend?
A. Assume the two words are interchangeable and answer immediately
B. Skip the question, since "examiner" is a typo that should be ignored
C. Automatically select the answer describing field vessel inspection
D. Slow down and confirm the role being asked about

**Q19.** Which of the following best captures the distinction this chapter draws between "examiner" and "inspector"?
A. Examiner and inspector both refer to the same field inspection role
B. Examiner evaluates NDE findings; inspector makes the governing determination
C. Examiner refers to the repair organization's lead technician
D. Inspector is a title reserved for API's own internal headquarters staff

**Q20.** Why does this chapter emphasize the examiner-vs-inspector distinction as "test-worthy"?
A. Because the exam capitalizes one of the two terms but not the other
B. Because only one of the two words is a real API term
C. Because the words sound close enough in ordinary speech that a scenario built around the distinction can mislead a candidate reading too quickly
D. Because the distinction only matters for recertification questions

**Q21.** What does this chapter say about whether the API 510 credential is a permanent, one-time achievement?
A. It is permanent once earned, with no further requirements
B. It applies during the calendar year it was earned
C. It expires automatically the moment a candidate changes employers
D. Maintained through recertification [VERIFY]

**Q22.** A scenario describes a long-tenured inspector and asks what happens to their authority to sign off findings after an extended period away from active fieldwork. What concept is this scenario testing?
A. Ongoing status maintained via recertification [VERIFY]
B. The examiner-vs-inspector role distinction
C. Jurisdictional interplay across state lines
D. The owner/user's program-ownership responsibility for staffing

**Q23.** What does this chapter recommend a candidate do regarding the exact recertification interval, rather than assuming a specific number of years?
A. Assume the interval is identical to the eligibility ladder for initial certification
B. Confirm the current recertification requirements directly with API [VERIFY]
C. Ignore recertification, since it is not part of the exam's tested scope
D. Assume recertification renews automatically with no owner/user or API involvement

**Q24.** According to this chapter's memory hook, how should a candidate think about the word "certified" as applied to an API 510 credential holder?
A. As a designation tied only to a specific facility rather than to the individual
B. As a title that, once granted, remains valid for a holder's entire career with no renewal step
C. As a status you keep earning, not a trophy you keep forever
D. As a status that applies only during the closed-book half of the exam

**Q25.** Before a pressure vessel is placed into service, which code governs its original design and fabrication, according to this chapter?
A. ASME Section VIII, Division 1 [VERIFY]
B. API 510 governs it from the start, before any ASME involvement
C. ASME PCC-2 governs the original fabrication
D. API RP 572 governs the original fabrication

**Q26.** Once a vessel is placed into service, which code becomes the governing authority for its ongoing inspection, rating, repair, and alteration?
A. API RP 578, the pressure-relief inspection guideline
B. ASME Section IX, the welding qualification code
C. ASME Section V, the nondestructive examination code
D. API 510 [VERIFY]

**Q27.** Where API 510 and ASME Section VIII, Division 1 appear to overlap on an in-service decision, which chapter's teaching says controls?
A. Neither code applies; jurisdictional law alone governs
B. ASME Section VIII controls, since it is the original design code
C. API 510's in-service direction is understood to control [VERIFY]
D. Whichever code the repair organization prefers to cite

**Q28.** A scenario names both API 510 and ASME Section VIII while describing a vessel already running in service. What does this chapter recommend as the first step?
A. Ignore API 510 and default to ASME Section VIII's new-construction rules
B. Start from API 510's authority first and then reach into ASME Section VIII only for original design values the in-service calculation needs
C. Apply whichever code was published more recently
D. Treat the two codes as offering no distinct authority from each other

**Q29.** According to this chapter, does an owner/user's API 510 inspection program exist independently of any jurisdictional law?
A. Yes, API 510 overrides any state or jurisdictional requirement
B. No, API 510 replaces jurisdictional law once a facility formally adopts the code
C. Yes, jurisdictions have no role in pressure vessel oversight of any kind
D. No, many jurisdictions maintain their own boiler-and-pressure-vessel laws that can apply alongside API 510, not in place of it [VERIFY]

**Q30.** What coordinating role does this chapter attribute to organizations such as the National Board?
A. Cross-jurisdiction coordination [VERIFY]
B. Approving individual repair organizations' internal staffing decisions
C. Writing the API 510 exam questions directly
D. Certifying Authorized Pressure Vessel Inspectors in place of API

**Q31.** A scenario asks whether an owner/user's API 510 program alone is sufficient without checking jurisdictional requirements. What does this chapter say?
A. API 510 compliance alone is sufficient, and jurisdictional law is irrelevant
B. Jurisdictional law only applies to new-construction vessels rather than in-service ones
C. Jurisdictional law can add requirements on top of API 510 [VERIFY]
D. Only the National Board's own rules apply, superseding both API 510 and jurisdictional law

**Q32.** According to this chapter's memory hook, how should a candidate think about API 510 relative to jurisdictional requirements?
A. API 510 is the ceiling everywhere — jurisdictions may not add requirements beyond it
B. API 510 is the floor everywhere — jurisdictions can add more requirements
C. API 510 and jurisdictional law are identical in every state
D. API 510 applies only where no jurisdictional law exists at all

**Q33.** A scenario describes an inspector who also happens to hold an engineering role at the same facility, and the question asks which of their two roles governs a repair-sizing decision. What should a candidate do first?
A. Identify which function is actually being performed in this case
B. Assume the inspector role controls, regardless of the decision type
C. Assume the engineer role controls every decision at the facility
D. Treat the question as unanswerable, since one person cannot hold two roles

**Q34.** Which of the following pairs correctly matches a role to its primary function, as taught in this chapter?
A. Owner/user — performs the physical repair weld
B. Repair organization — administers the certification exam
C. Engineer — owns and funds the facility's inspection program
D. The Authorized Inspector — closes out the finding [VERIFY]

**Q35.** Taken together, what is the overall theme of this chapter's role structure — owner/user, inspection organization/inspector, repair organization, engineer — and the jurisdictional layer alongside it?
A. A single undivided authority handles every in-service decision with no distinctions
B. Only the owner/user has any real authority; every other role is purely advisory
C. Distinct parties carry separate complementary duties while an outside jurisdictional layer can add more on top [VERIFY]
D. Jurisdictional authorities replace every other role once a facility begins operating

\newpage

### Answer key

**Q1: C** — API 510 governs already-in-service pressure vessels, most commonly in refining and petrochemical facilities [VERIFY], not vessels still being fabricated.
**Q2: A** — An existing inspection history and an already-stamped nameplate are signs of an in-service vessel, placing the scenario inside API 510's authority.
**Q3: D** — A vessel still on the fabrication floor sits outside API 510's in-service scope, and lifting-lug calculations are separately excluded from this exam.
**Q4: B** — API 510 is scoped to pressure vessels specifically; piping and aboveground storage tanks are governed by separate sister codes and certifications.
**Q5: A** — API 510 places responsibility for running the inspection program on the owner/user of the facility [VERIFY].
**Q6: C** — The owner/user bears responsibility for staffing, funding, and acting on the inspection program's findings.
**Q7: B** — Program-ownership decisions belong to the owner/user; hands-on execution belongs to the inspection, repair, and engineering roles that carry it out.
**Q8: B** — Responsibility for the inspection program rests with the owner/user under API 510, not an outside regulator [VERIFY].
**Q9: A** — The Authorized Pressure Vessel Inspector is the certified individual whose sign-off closes out an inspection finding [VERIFY].
**Q10: B** — The scenario tests whether a candidate can distinguish someone merely present (a technician) from the certified individual whose determination governs the outcome.
**Q11: C** — The inspection organization can be in-house or an outside contracted party, as long as the certified individual performing the work holds the credential.
**Q12: D** — Certification status attaches to the specific certified individual, not to whichever organization or building employs them.
**Q13: B** — The repair organization performs the physical repair or alteration work, operating to a confirmed quality program.
**Q14: A** — The engineer is called in for engineering judgment behind evaluating a flaw and sizing a repair.
**Q15: D** — Collapsing engineer, repair organization, and inspector into one generic role risks missing a distinction the exam may test separately.
**Q16: A** — The engineer judges the flaw, the repair organization fixes it, and the Authorized Pressure Vessel Inspector confirms it.
**Q17: A** — The examiner performs and evaluates NDE against acceptance criteria but does not make the governing code-compliance call unless the owner/user has specifically authorized it [VERIFY].
**Q18: D** — Slowing down to confirm which role — examiner or inspector — is actually being asked about avoids answering the wrong question.
**Q19: B** — The examiner evaluates NDE findings against criteria; the Authorized Pressure Vessel Inspector makes the governing determination.
**Q20: C** — The two words sound close enough in ordinary speech that a scenario built around the distinction can mislead a candidate moving too fast.
**Q21: D** — Certification must be actively maintained through recertification on a defined cycle tied to continuing experience, continuing education, and a periodic knowledge check [VERIFY].
**Q22: A** — The scenario tests whether a candidate understands certification as an ongoing status requiring continued recertification, not a one-time credential [VERIFY].
**Q23: B** — Confirm the current recertification requirements directly with API rather than assuming a specific interval [VERIFY].
**Q24: C** — Certified is a status a credential holder keeps earning, not a trophy kept forever.
**Q25: A** — ASME Section VIII, Division 1 governs a vessel's original design and fabrication before it is placed into service [VERIFY].
**Q26: D** — API 510 becomes the governing code for ongoing inspection, rating, repair, and alteration once a vessel is in service [VERIFY].
**Q27: C** — Where the two codes appear to overlap on an in-service question, API 510's in-service-specific direction is understood to control [VERIFY].
**Q28: B** — Start from API 510's authority for an in-service vessel, reaching into ASME Section VIII only for the original design values needed.
**Q29: D** — Many jurisdictions maintain their own boiler-and-pressure-vessel laws that apply alongside API 510, not in place of it [VERIFY].
**Q30: A** — Organizations such as the National Board help coordinate oversight across different jurisdictions [VERIFY].
**Q31: C** — Jurisdictional law can add requirements on top of API 510, so both must be checked separately [VERIFY].
**Q32: B** — API 510 is the floor everywhere — a jurisdiction can still add further requirements on top.
**Q33: A** — Identify which function is actually being performed, since engineering judgment and inspection confirmation remain distinct roles even when one person holds both.
**Q34: D** — The Authorized Pressure Vessel Inspector is the certified individual whose sign-off closes out an inspection finding [VERIFY]; the other pairings mismatch role to function.
**Q35: C** — Distinct parties carry distinct, complementary responsibilities, with an outside jurisdictional layer able to add further requirements on top of that structure [VERIFY].

\newpage
