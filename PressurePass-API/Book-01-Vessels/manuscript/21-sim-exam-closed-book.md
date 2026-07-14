<!-- drafting-notes
Ch 21: Part 5 opener + Simulated Exam I — Closed Book, 110 Questions. The book's capstone
closed-book simulation, timed 2.75 h [VERIFY], calibrated to the BOK's own closed-book
framing — day-to-day recall of the code and reference-document set this book teaches from,
rather than document lookup — with Section I formula/interval arithmetic specifically
characterized by the BOK as material a candidate may not need a reference document to
answer [VERIFY]. Every item is a wholly original, fully
self-contained scenario — no dependence on the Practice Vessel File (Chapter 19) or on
any other chapter's specific drill items; where a scenario needs numeric inputs, they are
invented fresh and stated in the stem, never sourced from the PVF's VALUES-INDEX. No API
510/ASME V/VIII Div 1/IX/PCC-2/RP 571/572/576/577/578 text is reproduced anywhere — every
real-fact claim teaches location/topic/characterization only, in original wording, tagged
[VERIFY] exactly where the source chapter already tags the same claim (no new real-fact
claims are introduced beyond what Chapters 1-12b already established and punchlisted).

Final topic mix (target vs. actual, both hit exactly, no adjustment needed): API 510 code
knowledge 20, inspection practices/intervals 12, data-evaluation concepts 8, damage
mechanisms 15, relief devices 8, welding + WPS/PQR review 15, NDE 12, PMI 4,
repairs/alterations/PCC-2 10, memorizable calc-formula items 6. Total = 110. Items are
INTERLEAVED across the exam in mixed topic order (23 topic-chunks in a shuffled sequence),
matching how the real exam does not block questions by subject, rather than grouped by
chapter the way the earlier drill chapters were.

Difficulty is calibrated above the chapter-drill baseline: multiple "which statement is
INCORRECT" items (Q44, Q52), two-step applied-judgment items throughout (Q21, Q38, Q68,
Q70, Q73, Q74, Q79, Q84, Q93, Q95, Q97, Q99, Q100, Q102, Q106, Q110), and no item answerable
from the stem's surface wording alone.

Correct-answer sequence (generated programmatically before drafting, options placed
directly at their planned letter per convention; full script + output in the Task 11
report):
B,D,B,D,D,C,A,C,A,C,B,A,D,C,C,A,A,C,B,B,D,A,C,D,B,C,C,D,C,C,B,B,A,D,D,A,B,A,D,A,A,C,C,D,D,
B,C,A,A,D,C,B,B,C,B,D,C,B,A,C,A,A,B,C,A,B,D,C,C,D,A,D,B,D,D,C,B,D,D,B,B,A,C,B,B,C,A,C,A,D,
D,B,A,A,D,C,D,D,A,A,D,A,B,C,C,D,A,B,D,A
Tally: A x28 (25.5%), B x25 (22.7%), C x28 (25.5%), D x29 (26.4%) — all within the ~25%
band. Longest same-letter run = 2. Offset-match check (k=1..4): 22.0% / 14.8% / 26.2% /
22.6% — all comfortably under the 40% defect threshold. 4-window check under this file's
110-item relaxation (no repeated 4-letter window closer than 20 positions apart, total
duplicate pairs <=8): 8 duplicate pairs found, closest at distance 32, farthest at 80 — the
20-position floor is cleared on every pair (full window list in the Task 11 report).

[VERIFY] discipline: every item testing a real API 510/ASME/PCC-2/RP scope, role, location-
class, or procedural characterization is tagged [VERIFY] in its answer-key rationale,
matching the SAME claim already tagged and punchlisted in its source chapter (Ch 1-12b) —
no new real-fact claims are introduced in this file, so no new SME-PUNCHLIST rows are
required beyond the existing blanket-row update covering both sim files. Items built on
this book's own invented constructs (the Practice Joint-Efficiency Table, the arithmetic
inside a formula once the formula itself is already established) carry no [VERIFY] tag,
consistent with Ch 12/12b's convention. No [VERIFY] tag sits on any wrong distractor.

Numeric verification: every keyed numeric answer and every stated wrong-path distractor in
the 6 memorizable calc-formula items (Q28-30, Q103-105) was computed by an independent
Python script (gen_calcs2.py) before drafting and re-checked against the final manuscript
text; ALL-PASS confirmed, full output in the Task 11 report.
-->

\newpage

# Part 5 · Simulation

Two full-length simulated exams close out this book — a 110-question closed-book
simulation and a 60-question open-book simulation, run back-to-back or separately,
mirroring the real exam day's own two-part structure [VERIFY]. Treat each as a genuine
dress rehearsal: set a real timer, sit somewhere you will not be interrupted, and resist
the urge to check the answer key mid-exam. The value of a simulated exam comes entirely
from experiencing the real time pressure, not from confirming answers as you go.

\newpage

# Simulated Exam I — Closed Book, 110 Questions

## Rules of Engagement

**timer.** Set a timer for **2.75 hours (165 minutes)** [VERIFY] and do not pause it once
started. That works out to roughly 1.5 minutes per question on average — a tighter budget
than the open-book half's, since nothing here requires a reference-document lookup. Bank
time on the items you know cold, and do not let any single item consume more than three or
four minutes before flagging it and moving on.

**no references.** This is the closed-book half. Do not consult this book, the API 510
code, any reference document, or any notes. Every fact and every formula tested here is
material this book teaches as day-to-day recall, not document lookup — including the
Section I corrosion-rate/remaining-life/joint-efficiency/static-head/internal-pressure/
test-pressure/impact-testing/weld-size formulas, which the BOK itself characterizes as
material a candidate may be expected to work without a reference document open [VERIFY] —
so treat any urge to look something up as itself useful diagnostic information about a gap
to close before exam day.

**answer sheet.** Write your answers on a separate sheet — question number and letter only
(1-A, 2-D, and so on) — rather than marking this book directly. This lets you re-take the
exam later without your own prior answers contaminating the second attempt, and it mirrors
the real exam's separate-answer-recording format.

**scoring guidance.** Score yourself against the answer key once the timer stops, not
before. The real exam scores 140 of its 170 total questions (110 closed-book + 60
open-book combined), with the remaining 30 unscored pretest items mixed in undetectably
[VERIFY] — so a self-scored percentage on this simulation is a useful practice signal, not
a literal preview of a real scaled pass/fail result. Treat anything below roughly 75-80%
correct on a first attempt as a signal to revisit the relevant chapters before your next
simulation, not as a final verdict on exam readiness.

\newpage

## Exam I — Questions

**Q1.** API 510 governs which of the following categories of activity?

A. Structural design of a vessel's lifting lugs during original fabrication
B. In-service inspection/rating/repair/alteration of a pressure vessel already placed into
   service
C. Sizing a pressure relief valve for new construction
D. Original design and fabrication of a new pressure vessel before its first use

**Q2.** Which party in API 510's role structure is responsible for confirming that a
completed repair or alteration meets Code requirements before the vessel returns to
service?

A. The owner/user, based on its own internal completion sign-off procedure
B. The repair organization, based on its own internal welding sign-off procedure
C. The engineer, based on a design calculation alone, before any inspector visit
D. The Authorized Pressure Vessel Inspector

**Q3.** Which party physically performs a shell patch or nozzle replacement on an
in-service vessel?

A. The Authorized Pressure Vessel Inspector
B. The repair organization
C. The National Board
D. The owner/user

**Q4.** Inside API 510 itself, which term is tied to a role that performs a specific NDE
technique and evaluates the result against acceptance criteria, without making the
governing code-compliance call unless specifically authorized to do so?

A. Inspector
B. Repair organization
C. Owner/user
D. Examiner

**Q5.** The API 510 credential is best described as...

A. A one-time credential with no further requirement once earned, for the rest of a
   career
B. A credential that expires permanently after a single multi-year period, with
   absolutely no renewal path
C. A credential tied to the original employer, requiring a new application if the
   holder changes jobs
D. A maintained status requiring recertification on a defined cycle, tied to
   experience or a renewal exam

**Q6.** A gas-treating amine regenerator shows fine, branching cracks concentrated right at
an as-welded, never-stress-relieved nozzle-to-shell attachment. Which mechanism best fits?

A. Sulfidation
B. Erosion/Erosion-Corrosion
C. Amine Stress Corrosion Cracking
D. Naphthenic Acid Corrosion

**Q7.** A vessel's painted, exterior carbon-steel shell shows general rusting concentrated
where the paint has failed and rainwater collects, with no insulation present anywhere on
the vessel. Which mechanism best fits?

A. Atmospheric Corrosion
B. Corrosion Under Insulation
C. Wet H2S Damage
D. Chloride Stress Corrosion Cracking

**Q8.** A steam-generating vessel's waterside surfaces show general thinning and pitting
attributed to dissolved oxygen and poor water treatment in the boiler feedwater/condensate
system. Which mechanism best fits?

A. High-Temperature Hydrogen Attack
B. Sulfidation
C. Boiler Water and Steam Condensate Corrosion
D. Caustic Corrosion

**Q9.** A carbon steel vessel is inadvertently brought to a very low metal temperature
during a cold-weather startup, and a crack propagates rapidly with little prior plastic
deformation. Which mechanism does this describe?

A. Brittle Fracture
B. Erosion/Erosion-Corrosion
C. High-Temperature Hydrogen Attack
D. Naphthenic Acid Corrosion

**Q10.** A caustic-handling line shows localized gouging and wall loss concentrated right
at a liquid/vapor interface, with no cracking anywhere on the component. Which mechanism
does this describe?

A. Caustic Stress Corrosion Cracking
B. Chloride Stress Corrosion Cracking
C. Caustic Corrosion
D. Corrosion Under Insulation

**Q11.** Per the exam's Section IX review scope, how many welding processes can a single
reviewed WPS carry?

A. Three, one per weld pass type
B. No more than one
C. Two, provided both are GTAW-based
D. Unlimited, provided all are pre-qualified

**Q12.** Which welding processes are within the exam's Section IX weld-procedure-review
scope?

A. SMAW, GTAW, GMAW, or SAW only
B. SMAW and brazing only
C. Any AWS-recognized process, without limitation
D. FCAW and laser welding only

**Q13.** Per the exam's scope, which base-metal P-Numbers are included in Section IX
weld-procedure review?

A. P-No. 1 only
B. All P-Numbers without limitation
C. P-No. 6 through P-No. 12 only
D. P-No. 1, P-No. 3, P-No. 4, P-No. 5, and P-No. 8

**Q14.** Which of the following is explicitly EXCLUDED from the exam's Section IX
weld-procedure-review scope?

A. Reviewing whether the PQR supports the WPS
B. Reviewing whether essential variables were properly addressed
C. Dissimilar base-metal joints and dissimilar base-metal thicknesses
D. Reviewing whether the correct number/type of mechanical tests were performed

**Q15.** Which items are explicitly treated as "editorial/non-technical" and therefore NOT
tested, per the exam's Section IX review scope?

A. Whether the PQR is signed and dated
B. Whether the WPQ is signed and dated
C. The WPS's revision level, company name, WPS number/date, and testing-lab name
D. Whether the welder's test coupon and results support production welding per the WPS

**Q16.** Per this book's central interval-setting logic, the next internal/external
inspection interval is generally set at roughly...

A. Half of a vessel's calculated remaining life, subject to a maximum interval cap
B. The full calculated remaining life, with no cap
C. A fixed 10-year interval for every vessel, regardless of remaining life
D. Double the calculated remaining life

**Q17.** A vessel's calculated half-remaining-life interval comes out longer than the
maximum interval cap this book describes. What governs?

A. The maximum interval cap governs; the half-life figure may not exceed it
B. The half-life figure governs, and the cap applies only to relief-device
   intervals, not shell/head intervals
C. Neither figure applies; the vessel is exempt from any set interval
D. The average of the two figures governs

**Q18.** Risk-based inspection (RBI), per this book's teaching, generally functions as...

A. A method that replaces API 510's base interval logic only when a facility
   lacks a certified Authorized Inspector
B. A technique limited to internal inspections, with no bearing on
   external-inspection intervals
C. A modifier that adjusts an interval within its own governing rules, not a bypass
D. A one-time assessment with no ongoing documentation requirement of any kind

**Q19.** Good condition-monitoring-location (CML) selection practice, per an RP 572
inspection-practices perspective, generally targets...

A. Locations chosen purely at random, for statistical fairness
B. Locations genuinely likely to show corrosion/thinning
C. Only the single easiest-to-access point on the vessel
D. Locations specified by the vessel's original fabricator on the initial
   nameplate drawing, unchanged at each subsequent inspection

**Q20.** Physical data-gathering tasks — such as operating an NDE technique or taking
thickness readings — can generally be performed by...

A. Only a certified Authorized Pressure Vessel Inspector personally, with absolutely
   no delegation permitted
B. Qualified technicians working under or reporting to the certified Authorized
   Inspector, program-dependent
C. Any facility employee whatsoever, with no qualification requirement of any kind
D. Only personnel employed directly by the National Board, regardless of the
   facility's own inspection program

**Q21.** A vessel's calculated remaining life is 24.0 yr, and this book's maximum interval
cap for this vessel class is 10 yr. What next-inspection interval does this scenario point
to?

A. 24.0 yr
B. 12.0 yr
C. 2.4 yr
D. 10.0 yr

**Q22.** Which ASME Section V Article covers general requirements, calibration concepts,
and record-keeping applicable across the NDE methods tested on this exam?

A. Article 1
B. Article 2
C. Article 6
D. Article 7

**Q23.** A radiographic examination of a vessel weld shows an image quality indicator (IQI)
placed at the wrong location relative to the required marking scheme. Which ASME Section V
Article governs this requirement?

A. Article 1
B. Article 7
C. Article 2
D. Article 23, SE-797

**Q24.** Which examination method's tested scope explicitly includes its Mandatory
Appendices II and III?

A. Radiographic examination (Article 2)
B. Magnetic particle examination (Article 7)
C. Ultrasonic thickness measurement (Article 23, SE-797)
D. Liquid penetrant examination (Article 6)

**Q25.** Per the exam's scope, which magnetic particle techniques are tested?

A. Coil and central-conductor techniques only
B. Yoke and prod techniques only
C. All industry MT techniques without limitation
D. Only the yoke technique, with prod explicitly excluded

**Q26.** A technician takes a manual thickness reading using a straight-beam pulse-echo
ultrasonic instrument. Which ASME Section V Article/practice governs this procedure on the
exam?

A. Article 2
B. Article 6
C. Article 23, SE-797
D. Article 7

**Q27.** A radiographic film shows excessive density outside the acceptable range described
by the applicable procedure. Under which general Article 2 topic does film density fall?

A. Backscatter-radiation control
B. Location-marker placement
C. Allowable density
D. IQI selection

**Q28.** A CML's earlier thickness reading is 0.552 in and its later reading is 0.498 in.
What is the metal loss between the two readings?

A. 0.552 in
B. 0.498 in
C. 0.027 in
D. 0.054 in

**Q29.** A location loses 0.060 in of wall thickness over 6 years between two dated
readings. What is the corrosion rate?

A. 0.01 mil/yr
B. 12.0 mil/yr
C. 10.0 mil/yr
D. 7.5 mil/yr

**Q30.** A CML's latest actual reading is 0.410 in, and its required thickness at design
conditions is 0.355 in. What is the remaining corrosion allowance?

A. 0.410 in
B. 0.355 in
C. 0.055 in
D. 0.110 in

**Q31.** How many PCC-2 articles are named in the exam's Body of Knowledge, counting the
introductory article?

A. Thirteen
B. Fourteen
C. Ten
D. Twenty

**Q32.** PCC-2's Article 101 is best understood, per this book's teaching, as...

A. A repair technique like any other tested article, indistinguishable from the rest
B. Introductory, explaining how the code is organized, not a repair technique itself
C. The article governing pressure testing after repair, and nothing else
D. An article that governs only flange-related repairs, unrelated to how the
   code itself is organized

**Q33.** A vessel shows a localized area of pitting too deep for a simple weld buildup, but
not extensive enough to justify replacing the entire shell course. Which general PCC-2
repair category best fits this situation?

A. A butt-welded insert plate or similarly bounded localized-damage repair
B. A full pressure test performed with no repair of any kind carried out first
C. Nozzle reinforcement redesign, applicable only to new nozzle openings
D. Impact-test exemption redetermination, applicable only to material-group changes

**Q34.** A facility needs to add a new nozzle connection to a vessel that cannot be shut
down or depressurized. Which general PCC-2 repair category addresses this situation?

A. Flange repair/conversion
B. Flaw excavation and weld repair
C. Fillet welded patches
D. A welded hot tap on the live, pressurized system

**Q35.** A repaired vessel boundary cannot practically be isolated, drained, and refilled
for a conventional pressure test after the repair. Which general PCC-2 category addresses
finding a bounded substitute confirmation method?

A. In-service welding onto a carbon steel component, without any pressure test
   involved
B. Weld buildup, weld overlay, or clad restoration, without any pressure test
   involved
C. Cr-Mo repair welding considerations, without any pressure test involved
D. NDE performed in lieu of a pressure test, used only when refilling is impractical

**Q36.** Corrosion allowance (CA), as stamped on a vessel's nameplate, is best described
as...

A. Extra design-time thickness above bare required thickness, absorbing expected
   metal loss
B. The vessel's current remaining margin after years of in-service operation and
   metal loss
C. A safety factor applied during the hydrostatic test only, unrelated to
   shell or head design thickness
D. A measurement taken only during a hydrostatic test, with no other use or meaning

**Q37.** Remaining corrosion allowance (RCA) is best described as...

A. The full original CA, unchanged regardless of service history
B. The unused portion of the original design margin, right now
C. A fixed constant equal to the vessel's original nominal thickness at
   time of fabrication
D. The vessel's total wall thickness at time of fabrication

**Q38.** An inspector finds a damage mechanism at a location that goes beyond ordinary
uniform thinning — for example, localized pitting of unusual depth pattern — raising a
genuine question about whether the vessel still safely meets its stamped MAWP. What is the
appropriate next step, per this book's teaching?

A. Route the finding to deeper engineering evaluation before confirming continued fitness,
   rather than a routine inspection sign-off
B. Sign off the inspection routinely, since any finding not immediately causing a leak is
   acceptable
C. Immediately scrap the vessel without any further evaluation
D. Ignore the finding until the next scheduled internal inspection, however many years away

**Q39.** Which of the following is generally understood to belong in an inspector's
vessel/equipment record file?

A. Only the vessel's original fabrication drawing, with no inspection history
   whatsoever
B. Only the most recent thickness reading, with no historical readings kept on file
C. Only repair/alteration history, with no design or identifying information at all
D. Identifying/design info, inspection history, repair history, and interval basis

**Q40.** A carbon steel vessel in hot caustic service, with un-stress-relieved welds,
develops a network of cracks at a hot surface where caustic concentration is elevated.
Which mechanism does this describe?

A. Caustic Stress Corrosion Cracking
B. Caustic Corrosion
C. Chloride Stress Corrosion Cracking
D. Wet H2S Damage

**Q41.** An austenitic stainless steel component operating in a warm, chloride-bearing
environment develops fine, branching, transgranular cracking. Which mechanism does this
describe, and which material family is primarily susceptible?

A. Chloride Stress Corrosion Cracking, primarily austenitic stainless steel
B. Caustic Stress Corrosion Cracking, primarily carbon steel
C. Sulfidation, primarily carbon steel piping in low-temperature aqueous service
D. High-Temperature Hydrogen Attack, primarily low-alloy Cr-Mo steel

**Q42.** An insulated carbon steel pipe support shoe shows severe localized wall loss
beneath a section of insulation that has been wet for an extended period, at an operating
temperature warm enough to sustain corrosion without being hot enough to drive off the
trapped moisture. Which mechanism does this describe?

A. Atmospheric Corrosion
B. Erosion/Erosion-Corrosion
C. Corrosion Under Insulation
D. Boiler Water and Steam Condensate Corrosion

**Q43.** A slurry-handling elbow shows localized, directional wall thinning concentrated on
the outer radius of the bend, consistent with high-velocity flow carrying entrained solids.
Which mechanism does this describe?

A. Sulfidation
B. High-Temperature Hydrogen Attack
C. Erosion/Erosion-Corrosion
D. Naphthenic Acid Corrosion

**Q44.** Which statement about High-Temperature H2/H2S Corrosion and High-Temperature
Hydrogen Attack (HTHA) is INCORRECT?

A. High-Temperature H2/H2S Corrosion is a surface-thinning mechanism
B. HTHA is an internal metallurgical attack (decarburization/fissuring), not a
   surface-thinning mechanism
C. This book teaches the two mechanisms as clearly distinct, not as points on one
   continuum
D. The two mechanisms are functionally identical and can always be evaluated with the same
   inspection technique

**Q45.** How much of API RP 576 is fair game on the exam?

A. Only its annexes
B. Its introductory scope section alone, with both the main body and
   annexes falling outside tested scope
C. RP 576 is not part of the reference stack
D. Its main body, with the annexes falling outside tested scope

**Q46.** Per the BOK's excluded-topics list, is relief-valve sizing tested on this exam?

A. Yes, relief-valve sizing is a core Section 6 calculation tested on every exam
   form
B. No — relief-valve sizing is excluded, and inspection concepts are tested instead
C. Yes, but only for pneumatic-service valves, per this particular scenario
D. No, because relief devices are not covered by this exam at all, under any
   framing

**Q47.** How does this book characterize the general logic for setting a relief device's
shop-test/servicing interval?

A. A single universal interval applies to every relief device, regardless of its
   service
B. Relief devices are bench-tested only at the same interval as the
   vessel's own internal inspection, tied to that schedule alone
C. The interval is generally tied to fouling tendency and criticality, not one
   universal figure
D. The interval is set solely by the device manufacturer's marketing literature,
   with no engineering basis

**Q48.** A relief-device inspection scenario asks about a device's general type description
and its typical inspection approach. Which reference document's main body is the fastest
route?

A. API RP 576
B. API RP 578
C. ASME Section V, Article 2
D. ASME PCC-2, Article 501

**Q49.** A vessel already in refinery service is found with a condition that touches both
API 510's in-service provisions and ASME Section VIII Div 1's original design rules. Which
code's direction generally controls?

A. API 510's in-service direction controls, since ASME VIII governs the pre-service
   design/fabrication phase
B. ASME VIII controls whenever the vessel's original fabrication records
   are still on file
C. Neither code applies once a vessel enters service
D. The two codes are applied by simple majority vote of the inspection team

**Q50.** Which statement best describes the relationship between API 510 and
state/provincial pressure-vessel law?

A. API 510 overrides state law only for vessels built after API 510 was
   first published
B. State/provincial jurisdictions have no boiler-and-pressure-vessel laws of their
   own, in any case
C. API 510 is the sole legal authority for pressure vessels in every jurisdiction,
   with no state role
D. Jurisdictions may maintain their own boiler-and-pressure-vessel laws layered atop
   API 510

**Q51.** Which of the following is explicitly outside the API 510 exam's tested engineering
scope?

A. Corrosion rate calculation
B. Remaining life calculation
C. Flange calculations
D. Static head calculation

**Q52.** Which of the following is NOT one of the BOK's excluded engineering topics?

A. Flange calculations
B. Corrosion rate and remaining life calculations
C. Lifting-lug design and other structural calculations for a vessel's rigging hardware
D. External pressure design calculations

**Q53.** Risk-based inspection (RBI), when run under a properly documented program, is best
described on the exam as...

A. A method that replaces API 510's calculation-based interval logic only
   for vessels in intermittent, non-continuous service
B. An accepted alternative/modifying basis for setting some inspection intervals
C. A technique applicable only to newly constructed vessels, not to any
   vessel already placed in service
D. A one-time assessment performed only at initial vessel startup

**Q54.** Per the exam's scope, how many filler metals per process are included in Section
IX weld-procedure review?

A. Unlimited filler metals per process
B. Two filler metals per process, one for root and one for fill
C. A single filler metal for each reviewed process
D. Filler metal is reviewed only when the process is SAW, not for any
   other reviewed process

**Q55.** Per the exam's scope, what must be true of the WPS behind a welder performance
qualification (WPQ) test coupon?

A. The test coupon may be welded using any convenient process, regardless of the WPS being
   qualified against
B. The test coupon must have followed an already-qualified WPS
C. The test coupon must be welded only by a second, unrelated welder acting as a witness
D. The test coupon may be welded without any inspector present

**Q56.** Per the exam's scope, which two records must each carry a responsible person's signature and a date to be validly certified?

A. Only the WPS
B. Only the drawing package
C. Only the material test reports
D. The PQR and the WPQ

**Q57.** Which of the following welding scenarios is explicitly EXCLUDED from the exam's
weld-procedure-review scope?

A. A single-process SMAW WPS supported by one PQR
B. A WPQ coupon whose test weld followed an already-qualified WPS
C. Corrosion-resistant weld metal overlay or hard-facing overlay
D. A base metal within the P-No. 1/3/4/5/8 family

**Q58.** How much of API RP 577 is fair game on the exam?

A. Only its process-overview sections
B. The entire document
C. Only its metallurgy content
D. RP 577 is outside the current reference stack

**Q59.** Which material-verification method is generally weak at detecting light elements
such as carbon, limiting its ability to distinguish some carbon-steel from low-alloy grades
on carbon content alone?

A. XRF (X-ray fluorescence)
B. OES (optical emission spectroscopy)
C. Manual ultrasonic pulse-echo thickness measurement
D. Liquid penetrant examination

**Q60.** Which material-verification method can detect carbon, but at the cost of a small
surface burn mark and more prep/time per reading?

A. XRF
B. Radiographic examination
C. OES
D. Magnetic particle examination

**Q61.** A PMI program scenario asks which components at a facility need verification at
all, rather than how to verify them. Which general RP 578 content area does this fall
under?

A. Risk-ranking / verification-level guidance
B. Method-description content (XRF vs. OES)
C. ASME Section IX's QW-200 series
D. ASME Section V, Article 6

**Q62.** A field crew needs to confirm carbon content specifically (not just alloy family)
on a critical low-alloy nozzle, and surface marking is an acceptable tradeoff for that
facility. Which method is the better fit, and why?

A. OES, because it can detect carbon, unlike XRF's general weakness with light elements
B. XRF, because it detects carbon more reliably than OES at typical field settings
C. Magnetic particle examination, because it directly measures elemental composition
D. Radiographic examination, because it is faster than either PMI method

**Q63.** A lead letter "B" symbol placed on the back of a radiographic film cassette,
visible on the developed film, indicates a specific finding related to which Article 2
topic?

A. IQI placement
B. Control of backscatter radiation
C. Location markers
D. Allowable density

**Q64.** A liquid penetrant examination is performed on a weld recently cleaned with a
chlorinated solvent, and the results show an unusual, unexpected indication pattern. What
general PT topic area does this finding most likely relate to?

A. Interpretation only, unrelated to preparation
B. Documentation and record-keeping only
C. Contaminants, since solvent residues can affect a penetrant examination's results
D. Calibration of the penetrant materials' shelf life only

**Q65.** A scenario describes a magnetic yoke being used to examine a ferromagnetic weld
for surface-breaking cracks. Which method and Article govern?

A. Magnetic particle examination, Article 7
B. Liquid penetrant examination, Article 6
C. Radiographic examination, Article 2
D. Ultrasonic thickness measurement, Article 23, SE-797

**Q66.** Per Article 1, which of the following falls within its general scope?

A. IQI selection specific to radiographic examination procedures and film density
   limits
B. Definitions distinguishing "inspection" from "examination," and calibration
   concepts
C. Yoke-technique-specific procedure steps used only in magnetic particle
   examination work
D. SE-797 thickness-measurement procedure steps used only in ultrasonic examination
   work

**Q67.** Which NDE method is generally the fastest, most direct route for confirming a
suspected internal, subsurface flaw within a vessel weld, rather than a surface-breaking
flaw?

A. Liquid penetrant examination
B. Magnetic particle examination
C. Visual examination alone
D. Radiographic examination

**Q68.** An inspector needs to confirm the remaining wall thickness at a suspected thin
spot on an in-service vessel shell, without cutting into the vessel. Which NDE method and
Article/practice is the fastest, most direct route?

A. Liquid penetrant examination, Article 6
B. Magnetic particle examination, Article 7
C. Manual ultrasonic pulse-echo thickness measurement, Article 23, SE-797
D. Radiographic examination, Article 2

**Q69.** Which of the following is a "type of maintenance inspection," per this book's
practical-knowledge framing, distinct from a shell/head calculation?

A. A metal loss calculation
B. A joint efficiency selection
C. An on-stream inspection performed without opening the vessel
D. A hydrostatic test multiplier lookup

**Q70.** Two candidate CML locations are proposed for a new thickness-monitoring program:
Location X sits at a known low point where condensate collects, and Location Y sits on an
easily accessible but otherwise unremarkable stretch of upper shell. Which location better
reflects good CML-selection practice, and why?

A. Location Y, because ease of access is the only factor that matters
B. Neither — CML locations should be chosen by whichever technician is
   scheduled for that shift, not by corrosion likelihood
C. Both are equally good, since CML selection has no relationship to expected corrosion
   behavior
D. Location X, because it is genuinely more likely to show corrosion/thinning, which is the
   actual goal of CML selection

**Q71.** An inspection program built entirely on an outdated interval calculation, without
reflecting a documented RBI program's own governing rules, would be...

A. Missing RBI's proper modifier role within its own governing rules
B. Perfectly acceptable, since RBI's governing rules only apply once a
   vessel exceeds twenty years in service
C. Compliant as long as the facility's RBI program was documented at any
   point in the vessel's service history, even if outdated
D. A synonym for a management-of-change review, not a distinct inspection concept

**Q72.** Which of the following is explicitly a "type of process corrosion and
deterioration" category, as opposed to a calculation-bench station?

A. Static head, a calculation-bench station rather than a corrosion category
B. Joint efficiency selection, a calculation-bench station rather than a corrosion
   category
C. Test pressure, a calculation-bench station rather than a corrosion category
D. Damage mechanisms such as sulfidation or corrosion under insulation

**Q73.** A vessel's CML-1 shows a calculated remaining life of 6.0 yr, while CML-2 on the
same vessel shows a calculated remaining life of 30.0 yr. Which CML should generally govern
the vessel's overall inspection interval, per this book's teaching?

A. CML-2, since averaging is the standard practice
B. CML-1, the shorter-remaining-life location, since it is the weaker, governing location
C. Neither — only the vessel's original nameplate figure matters
D. CML-2, because its remaining-life figure was calculated more recently
   than CML-1's

**Q74.** A facility's inspection program has an unqualified employee, with no oversight from
any certified inspector, independently take and record thickness readings that later feed
an interval calculation. Per this book's teaching, is this arrangement consistent with the
qualified-technician convention?

A. Yes — any employee may take thickness readings with absolutely no oversight
   requirement of any kind
B. Yes, provided the readings are later reviewed by the vessel's owner only, with
   no inspector involvement
C. This scenario has no bearing whatsoever on data quality or interval integrity,
   per this framing
D. No — data-gathering should occur under, or reporting to, the certified
   Authorized Inspector

**Q75.** A crude unit's atmospheric column sidecut piping, running an elevated-temperature
acid crude, shows sharply localized, high-velocity-pattern wall loss at flow-disturbance
points, tracked against a numeric crude acidity measure. Which mechanism does this
describe?

A. Sulfidation
B. Chloride Stress Corrosion Cracking
C. Erosion/Erosion-Corrosion
D. Naphthenic Acid Corrosion

**Q76.** A high-temperature hydroprocessing line handling sulfur compounds shows general
wall thinning, with a lower-chromium-alloy fitting showing measurably worse thinning than an
adjacent higher-chromium-alloy fitting at the same conditions. Which mechanism does this
describe, and which factor most improved resistance?

A. High-Temperature Hydrogen Attack; higher hydrogen partial pressure improved resistance
B. Caustic Corrosion; lower temperature improved resistance
C. Sulfidation; higher chromium content improved resistance
D. Erosion/Erosion-Corrosion; lower flow velocity improved resistance

**Q77.** A carbon steel vessel in wet, sour (H2S-containing) aqueous service shows
subsurface blistering and stepwise cracking linking adjacent blisters. Which mechanism
family does this describe?

A. Brittle Fracture
B. Wet H2S Damage
C. Atmospheric Corrosion
D. Amine Stress Corrosion Cracking

**Q78.** A crude unit overhead system, where trace chlorides hydrolyze and condense as
hydrochloric acid at the water dew point, shows severe localized pitting/thinning
concentrated at that dew-point location. Which mechanism does this describe?

A. Chloride Stress Corrosion Cracking
B. Sulfidation
C. Caustic Corrosion
D. Hydrochloric Acid Corrosion

**Q79.** A vessel operator reports a component with both fine, branching, transgranular
cracking AND a general surface-thinning component at the same location, in a warm,
chloride-bearing aqueous environment, with no insulation present. Which single mechanism
most parsimoniously explains BOTH observations?

A. Corrosion Under Insulation, since it explains the general thinning component
B. Sulfidation, since it can explain the general thinning component observed here
C. Brittle Fracture, since it can explain the cracking component observed here
D. Chloride Stress Corrosion Cracking, since it explains both effects

**Q80.** An inspector finds a discrete, bounded pit that appears fully removable by
grinding, on a carbon-steel vessel shell, with no need to add a full insert plate. Which
general PCC-2 repair category is the most fitting, most conservative match?

A. Butt-welded insert plate
B. Flaw excavation and weld repair
C. Welded hot tap
D. Flange repair/conversion

**Q81.** Per this book's repairs/alterations authorization-chain teaching, who evaluates
whether a proposed change moves a vessel outside its original design basis?

A. The repair organization
B. The engineer
C. The Authorized Inspector alone, with no engineer involvement
D. The National Board, based on its own registration filing for the vessel

**Q82.** Per this book's teaching, why is a hydrostatic test generally preferred over a
pneumatic test after a repair, where a liquid test is practical?

A. A liquid test medium stores far less energy than a compressed gas at the same
   pressure
B. Pneumatic testing avoids the risk of trapped water damaging internal
   linings, which outweighs its added hazard
C. Hydrostatic testing requires no minimum test temperature consideration at all,
   unlike pneumatic testing
D. The two test media are equally hazardous in every scenario, regardless of the
   pressure involved

**Q83.** Per this book's teaching, when is NDE-in-lieu-of-pressure-testing appropriate
after a repair?

A. As a default convenience option whenever a pressure test would take extra time
B. Only when a facility's engineer prefers to avoid the added schedule
   delay of a pressure test
C. Only when isolating, draining, and refilling for a pressure test is genuinely
   impractical
D. Only for vessels with zero corrosion allowance

**Q84.** A Cr-Mo steel pressure vessel needs a repair weld, and the crew is concerned about
hydrogen-cracking risk specific to that alloy family during the repair. Which general
PCC-2 repair category speaks most directly to that alloy-specific concern?

A. Fillet welded patches
B. Cr-Mo repair welding considerations
C. Alternatives to postweld heat treatment
D. Heat exchanger shell/tube repair

**Q85.** Within API 510's own document structure, where does content defining the
owner/user, inspection organization, Authorized Inspector, and repair organization
generally sit relative to the calculation-and-interval core?

A. After the repair/alteration provisions, at the very end of the document
B. Early in the document, ahead of the calculation-and-interval core
C. Only in an appendix that is excluded from the exam
D. Interleaved randomly throughout, with no consistent location

**Q86.** A modification that keeps a vessel within its original design basis is best
classified as...

A. An alteration
B. A rerate
C. A repair
D. A new construction project requiring a new nameplate

**Q87.** A modification that moves a vessel outside its original design basis is best
classified as...

A. An alteration
B. A repair
C. A pressure test
D. A metal loss calculation

**Q88.** Rerating a vessel is best described as...

A. Requiring a full re-fabrication of the vessel shell before a new
   nameplate can be issued
B. Changing a vessel's serial number without changing any of its rated conditions
C. Changing a vessel's MAWP/temperature limits by re-evaluation or alteration
D. A synonym for a routine internal inspection, not a distinct engineering action

**Q89.** Before a rerate takes effect, what must first be confirmed?

A. An engineering evaluation confirms the vessel's current actual condition is fit for the
   new rated conditions
B. The vessel must first be taken out of service permanently
C. The vessel's original nameplate must be physically destroyed
D. No prerequisite is required; a rerate takes effect immediately upon owner request

**Q90.** An inspector notices a relief device has been in fouling, particulate-laden
service since its last bench test, well beyond a device in clean, non-fouling service. Per
this book's servicing-interval logic, how should the two devices' next test intervals
generally compare?

A. Both devices should receive an identical interval, regardless of service or
   fouling
B. The fouling-service device should receive a LONGER interval, since fouling is
   assumed to protect it
C. Interval-setting has no relationship to fouling tendency at all, per this
   framing
D. The fouling-service device should generally receive a SHORTER interval

**Q91.** Which of the following is generally understood to be excluded from this exam's
tested RP 576 content?

A. Relief-device type descriptions
B. Servicing/testing-interval guidance
C. General inspection-approach content in the main body
D. Content found only in RP 576's annexes

**Q92.** A candidate is asked to calculate the required orifice area for a new relief
valve. Is this within the exam's tested scope?

A. Yes, this is a core Section I calculation
B. No, relief-valve sizing is on the BOK's excluded-topics list
C. Yes, but only using the hemispherical-head formula
D. No, because orifice-area calculations fall under ASME Section IX
   rather than this exam's Section I scope

**Q93.** A relief device's inspection record shows it was last bench-tested several years
ago, in continuous service on a stream known for heavy particulate fouling, with no
documented interim inspection. What is the most defensible next step per this book's
teaching?

A. Flag the device for a shortened, risk-appropriate next test interval given its
   known fouling tendency
B. Assume the device is fine until the vessel's next internal inspection,
   since relief-device testing follows the same interval as the vessel shell
C. Immediately replace the entire vessel, regardless of the device's own actual
   condition or history
D. Apply the ellipsoidal-head MAWP formula to determine whether the device is due
   for testing, per this scenario

**Q94.** Management of change (MOC) is best described, from an inspector's perspective,
as...

A. A facility-level change-review and approval process the inspector should stay
   aware of
B. A process the inspector personally approves or denies on the facility's
   behalf, with no other party involved
C. A process handled by the equipment's original manufacturer, with no
   facility-level review involved
D. A synonym for a routine internal inspection performed on a fixed calendar
   schedule

**Q95.** A vessel's process conditions were quietly changed to run a more corrosive
feedstock several months ago, but the inspection program's interval was never revisited.
What risk does this scenario illustrate?

A. No risk — inspection intervals depend only on a vessel's calendar age,
   not on its process conditions
B. The change automatically voids the vessel's nameplate MAWP with no further evaluation
   needed
C. The risk applies only to vessels that have exceeded their original
   design life, not to newer vessels
D. An unreported process change can invalidate the assumptions the current inspection
   interval was based on

**Q96.** A vessel's nameplate lists a corrosion allowance (CA) of 0.125 in. After years in
service, its actual thickness has thinned to a point where only 0.030 in of that original
margin remains unconsumed. Which figure is the 0.030 in?

A. The nameplate CA, unchanged
B. The vessel's nominal as-built thickness
C. The remaining corrosion allowance
D. The vessel's required thickness at design conditions

**Q97.** An inspector reviewing a vessel's file finds thickness readings trending steadily
downward over 15 years, a design-basis corrosion allowance of 0.125 in, and no record of
any management-of-change review despite a known feedstock change 3 years ago. What
combination of concerns does this file raise?

A. None — a steadily trending thickness reading only matters once the
   corrosion allowance is fully consumed
B. Only a records-completeness concern, with no bearing whatsoever on interval
   validity
C. Only an MOC concern here, since the thickness trend alone would be
   expected on any vessel this age
D. An MOC gap and a thickness trend both need re-evaluation

**Q98.** A welding-metallurgy scenario describes hardness testing across a weld's
heat-affected zone and a discussion of preheat and post-weld heat treatment. Which
reference document is this content drawn from?

A. ASME Section IX
B. API RP 576
C. API RP 578
D. API RP 577

**Q99.** A WPS's qualified base-metal thickness range is exceeded by a proposed production
weld's actual thickness. Per Section IX's variable framework, is this the kind of change
that would require requalification?

A. Yes — thickness range is treated as an essential variable whose change outside the
   qualified range would require requalification
B. No — thickness range is a non-essential variable, so requalification
   is not required
C. No — thickness only affects WPQ qualification, not WPS qualification
D. Yes, but only if the process is SAW

**Q100.** A shop wants to weld a P-No. 3 to P-No. 5 dissimilar-metal joint and have a
welder qualify on it. Per the exam's Section IX review scope, is this joint within scope
for the exam's weld-procedure review?

A. No — dissimilar base-metal joints are explicitly excluded from this exam's review scope
B. Yes — P-No. 3 and P-No. 5 are both within the exam's base-metal list, so any combination
   is automatically in scope
C. Yes, but only if GTAW is the process
D. No — because P-No. 3 and P-No. 5 are not both within the exam's base-metal list

**Q101.** A scenario asks specifically about a welding inspector's role in verifying
process parameters during production welding, as distinct from a metallurgical concept.
Which of RP 577's three broad content areas does this fall under?

A. Process-overview content
B. Metallurgy/heat-treatment content
C. None of RP 577's content areas
D. Welding-inspection guidance content

**Q102.** A WPS under review lists SMAW as its only process, is supported by one PQR, uses
P-No. 1 base metal on both sides at equal thickness, and lists one filler metal. The WPQ
coupon was welded per this same qualified WPS. Both the PQR and WPQ are signed and dated.
Per the exam's review scope, is this record set within the tested review scope?

A. Yes — every element described matches the exam's stated review-scope limitations
B. No — a single PQR cannot support a WPS under any circumstance
C. No — P-No. 1 base metal is excluded from the review scope
D. No — the WPQ must be welded per a DIFFERENT WPS than the one it qualifies against

**Q103.** A CML's remaining corrosion allowance is 0.055 in, and its corrosion rate is 5.0
mil/yr. What is the remaining life at this CML?

A. 0.055 in
B. 11.0 yr
C. 22.0 yr
D. 90.91 yr

**Q104.** A vertical vessel carries a maintained liquid level of 20.0 ft, using the real
exam's default specific-gravity assumption of SG = 1.0. What is the static head at the
bottom of that liquid column?

A. 20.00 psig
B. 17.32 psig
C. 8.66 psig
D. 59.80 psig

**Q105.** A fillet weld's measured leg is 0.400 in. What is its effective throat dimension?

A. 0.400 in
B. 0.5714 in
C. 0.28 in
D. 0.300 in

**Q106.** An inspector working across two states finds that one state's boiler-and-
pressure-vessel law imposes an inspection requirement stricter than API 510 alone would
call for. What is the correct read of this situation?

A. The stricter state law is void once the facility completes its next
   scheduled API 510 audit
B. The inspector should apply API 510's interval but defer the state
   law's stricter requirement to the next code edition
C. This situation indicates the state law is preempted by API 510
   whenever a facility operates under a National Board registration
D. The state law may layer atop API 510's baseline, with the stricter
   requirement generally governing

**Q107.** Which party retains overall program responsibility for a facility's in-service
inspection program under API 510's role structure?

A. The owner/user
B. The repair organization, for the duration of any repair project it
   is currently performing
C. The Authorized Inspector, for only the duration of a single inspection visit
D. The engineer, limited to the scope of any single alteration under review

**Q108.** A vessel's design basis includes its MAWP, design temperature, and material of
construction. Which of the following changes would generally be classified as an
alteration rather than a repair?

A. Replacing a corroded shell patch with identical material and thickness
B. Increasing a vessel's design pressure beyond its original nameplate rating
C. Re-welding a crack using the original qualified WPS
D. Performing a routine internal visual inspection

**Q109.** Who evaluates whether a proposed alteration keeps a vessel's design basis sound,
as distinct from who confirms Code compliance for return to service?

A. The repair organization evaluates design-basis impact, using the same
   review the Authorized Inspector performs for Code compliance
B. The owner/user evaluates design-basis impact, based on the engineer's
   report but without the engineer performing the evaluation directly
C. The Authorized Inspector evaluates design-basis impact, not the engineer
D. The engineer evaluates design-basis impact; the AI confirms Code compliance
   separately

**Q110.** A vessel inspector is asked to also check the design of a new lifting lug being
welded onto a vessel for a rigging contractor's upcoming shutdown lift. Per the API 510
exam's own scope, is lifting-lug design something the inspector is expected to calculate?

A. No — lifting-lug design and other structural calculations for rigging hardware are on
   excluded-topics list
B. Yes — lifting lug design is a core Section 6 interval calculation
C. Yes — but only using the ellipsoidal-head formula
D. No — because lifting-lug attachment welds are governed by ASME Section
   IX rather than this exam's calculation scope

\newpage

### Answer key

**Q1: B** API 510 governs in-service inspection/rating/repair/alteration of vessels already
in service [VERIFY — Ch 2 §2.1].
**Q2: D** The certified inspection organization/Authorized Pressure Vessel Inspector
confirms Code compliance before return to service [VERIFY — Ch 2 §2.3-2.5].
**Q3: B** The repair organization performs the physical work [VERIFY — Ch 2 §2.3-2.5].
**Q4: D** "Examiner" is tied to performing/evaluating NDE against acceptance criteria,
without the governing code-compliance call unless specifically authorized [VERIFY — Ch 2
§2.6].
**Q5: D** API 510 is a maintained status requiring recertification on a defined cycle
[VERIFY — Ch 2 §2.7].
**Q6: C** Amine SCC fits fine, branching cracking at an as-welded, non-stress-relieved
amine-service weld [see Ch 5 §5.3.1; RP 571 3.3 — VERIFY].
**Q7: A** General exterior rusting with no insulation present is Atmospheric Corrosion, not
CUI [RP 571 3.8 — VERIFY].
**Q8: C** Waterside thinning/pitting from dissolved oxygen and poor water treatment is
Boiler Water/Steam Condensate Corrosion [RP 571 3.9 — VERIFY].
**Q9: A** Rapid low-temperature fracture with little prior deformation is Brittle Fracture
[RP 571 3.11 — VERIFY].
**Q10: C** Localized gouging at a liquid/vapor interface with no cracking is Caustic
Corrosion, not the SCC form [RP 571 3.14 — VERIFY].
**Q11: B** No more than one process per WPS/PQR/WPQ reviewed [VERIFY — Ch 8, BOK Section
II.A].
**Q12: A** Review is limited to SMAW, GTAW, GMAW, or SAW [VERIFY — Ch 8, BOK Section II.A].
**Q13: D** Base metals are limited to P-No. 1, 3, 4, 5, and 8 [VERIFY — Ch 8, BOK Section
II.A].
**Q14: C** Dissimilar base-metal joints/thicknesses are excluded from review [VERIFY — Ch 8,
BOK Section II.A].
**Q15: C** Revision level, company name, WPS number/date, and testing-lab name are
editorial/non-technical and untested [VERIFY — Ch 8 §8.3].
**Q16: A** Interval is generally set at roughly half the calculated remaining life, subject
to a maximum cap [VERIFY — Ch 3 §3.8-3.9].
**Q17: A** The maximum interval cap governs when half-life would exceed it [VERIFY — Ch 3
§3.8-3.9].
**Q18: C** RBI functions as a modifier within its own governing rules, not a bypass
[VERIFY — Ch 3 §3.6].
**Q19: B** Good CML selection targets locations genuinely likely to show corrosion/thinning
— low points, flow-disturbance zones, known problem areas [VERIFY — Ch 3 §3.4].
**Q20: B** Qualified technicians may gather data under/reporting to the certified AI,
depending on the facility's program [VERIFY — Ch 3 §3.7].
**Q21: D** Half of 24.0 yr = 12.0 yr, which exceeds the stated 10 yr cap, so the cap governs
at 10.0 yr [VERIFY — Ch 3 §3.8-3.9 cap logic]. Wrong paths: A = the full remaining life; B = half of the remaining life, uncapped; C = a misapplied 10% figure.
**Q22: A** Article 1 covers general requirements, calibration, and record-keeping [VERIFY —
Ch 9 §9.2].
**Q23: C** IQI placement/marking is an Article 2 radiography requirement [VERIFY — Ch 9
§9.3].
**Q24: D** Liquid penetrant examination's tested scope includes Mandatory Appendices II and
III [VERIFY — Ch 13 §13.11].
**Q25: B** Magnetic particle testing is limited to yoke and prod techniques on this exam
[VERIFY — Ch 9 §9.4].
**Q26: C** Manual pulse-echo thickness measurement is Article 23, SE-797 [VERIFY — Ch 9
§9.5].
**Q27: C** Film density is an Article 2 radiography topic [VERIFY — Ch 9 §9.3].
**Q28: D** metal loss = 0.552 − 0.498 = 0.054 in. Wrong paths: A = only the earlier reading was reported, with no subtraction performed; B = only the later reading was reported, with no subtraction performed; C = the difference was mistakenly halved.
**Q29: C** rate = 0.060 × 1,000 ÷ 6 = 10.0 mil/yr. Wrong paths: A = the thickness difference was not multiplied by 1,000; B = the elapsed time was mistakenly treated as 5 years instead of 6; D = the elapsed time was mistakenly treated as 8 years instead of 6.
**Q30: C** RCA = 0.410 − 0.355 = 0.055 in. Wrong paths: A = the actual reading was reported alone, with no subtraction performed; B = the required thickness was reported alone, with no subtraction performed; D = the difference between the two readings was mistakenly doubled.
**Q31: B** The BOK names fourteen PCC-2 articles, including the introductory Article 101
[VERIFY — Ch 11 §11.6; PCC-2 article-count discrepancy row].
**Q32: B** Article 101 is introductory framing, not a repair technique in its own right
[VERIFY — Ch 11 §11.6].
**Q33: A** Localized damage too deep for buildup but not extensive enough for full
replacement points to a butt-welded-insert-plate-style repair (Article 201) [VERIFY — Ch 11
§11.6].
**Q34: D** A new connection on a live, pressurized system points to a welded-hot-tap-style
repair (Article 216) [VERIFY — Ch 11 §11.6].
**Q35: D** An impractical pressure test points to NDE-in-lieu-of-testing (Article 502)
[VERIFY — Ch 11 §11.4, §11.6].
**Q36: A** CA is design-time extra thickness above bare required thickness [VERIFY — Ch 4
§4.3].
**Q37: B** RCA is the unused portion of the original margin, right now [VERIFY — Ch 4 §4.3].
**Q38: A** A finding beyond ordinary thinning routes to deeper engineering evaluation
[VERIFY — Ch 4 §4.5].
**Q39: D** A vessel file generally holds identifying/design info, inspection history,
repair/alteration history, and interval basis [VERIFY — Ch 4 §4.6].
**Q40: A** Caustic SCC fits cracking at a hot, un-stress-relieved, elevated-caustic-
concentration surface [RP 571 3.15 — VERIFY].
**Q41: A** Chloride SCC fits fine, branching, transgranular cracking of austenitic
stainless in a warm chloride environment [RP 571 3.17 — VERIFY].
**Q42: C** Localized wall loss under wet insulation in the CUI risk-temperature band is CUI
[RP 571 3.22 — VERIFY].
**Q43: C** Directional, high-velocity-pattern wall thinning at a flow-disturbance point is
Erosion/Erosion-Corrosion [RP 571 3.27 — VERIFY].
**Q44: D** The two mechanisms are taught as clearly distinct — D is the incorrect statement
[VERIFY — Ch 5 §5.4.1-5.4.2].
**Q45: D** RP 576's main body is in scope; its annexes are excluded [VERIFY — Ch 6 §6.1].
**Q46: B** Relief-valve sizing is on the excluded-topics list [VERIFY — Ch 1 §1.7, Ch 6
§6.1].
**Q47: C** Servicing-interval logic is tied to fouling tendency and criticality, not one
universal figure [VERIFY — Ch 6 §6.4].
**Q48: A** Device-type descriptions and inspection approach live in RP 576's main body
[VERIFY — Ch 6 §6.2-6.3].
**Q49: A** API 510's in-service direction controls where the two codes overlap [VERIFY —
Ch 2 §2.8].
**Q50: D** Jurisdictions may layer stricter law atop API 510's baseline; the National Board
plays a coordinating role [VERIFY — Ch 2 §2.9].
**Q51: C** Flange calculations are on the BOK's excluded-topics list [VERIFY — Ch 1 §1.7].
**Q52: B** Corrosion rate and remaining-life calculations are TESTED, not excluded — B is
the item that is NOT on the excluded list [VERIFY — Ch 1 §1.7].
**Q53: B** RBI is an accepted alternative/modifying basis for setting some intervals
[VERIFY — Ch 3 §3.6].
**Q54: C** One filler metal per process is the reviewed limit [VERIFY — Ch 8, BOK Section
II.A].
**Q55: B** The WPQ test coupon must have followed an already-qualified WPS [VERIFY — Ch 8
§8.2, BOK Section II.A].
**Q56: D** The PQR and WPQ must each carry a signature and a date to be validly certified [VERIFY — Ch 8 §8.3].
**Q57: C** Corrosion-resistant overlay/hard-facing overlay is excluded from review scope
[VERIFY — Ch 8, BOK Section II.A].
**Q58: B** RP 577 is tested in its entirety [VERIFY — Ch 7 §7.1].
**Q59: A** XRF is generally weak at detecting light elements such as carbon [VERIFY — Ch 10
§10.3].
**Q60: C** OES can detect carbon, at the cost of a small surface burn mark [VERIFY — Ch 10
§10.3].
**Q61: A** Which components need verification at all is a risk-ranking question [VERIFY —
Ch 10 §10.2].
**Q62: A** OES is the better fit for confirming carbon content specifically [VERIFY — Ch 10
§10.3].
**Q63: B** A backscatter symbol relates to control of backscatter radiation [VERIFY — Ch 9
§9.3].
**Q64: C** An unexpected PT indication pattern after solvent cleaning points to a
contaminants issue [VERIFY — Ch 9 §9.3].
**Q65: A** A yoke examination for surface-breaking cracks is magnetic particle testing,
Article 7 [VERIFY — Ch 9 §9.4].
**Q66: B** Article 1 covers general definitions (inspection vs. examination) and
calibration concepts [VERIFY — Ch 9 §9.2].
**Q67: D** Radiographic examination is the fastest, most direct route for a suspected
internal/subsurface (volumetric) flaw [VERIFY — Ch 9 §9.6].
**Q68: C** Manual ultrasonic pulse-echo (Article 23, SE-797) is the fastest, most direct
route for a thickness check [VERIFY — Ch 9 §9.5].
**Q69: C** An on-stream inspection is a type of maintenance inspection, distinct from a
calculation-bench station [VERIFY — Ch 3 §3.3].
**Q70: D** Location X (a known low point) better reflects good CML-selection practice
[VERIFY — Ch 3 §3.4].
**Q71: A** Ignoring a documented RBI program's own governing rules misses RBI's proper
modifier role [VERIFY — Ch 3 §3.6].
**Q72: D** Damage mechanisms (sulfidation, CUI, etc.) are a process-corrosion/deterioration
category, not a calculation-bench station [VERIFY — Ch 5 §5.1].
**Q73: B** The shorter-remaining-life CML (CML-1) is the weaker, governing location
[VERIFY — Ch 12 §12.1 governing-CML convention].
**Q74: D** Data-gathering should occur under/reporting to the certified AI depending on the
facility's program, not entirely unsupervised [VERIFY — Ch 3 §3.7].
**Q75: D** Localized, velocity-pattern wall loss tracked against an acidity measure is
Naphthenic Acid Corrosion [RP 571 3.46 — VERIFY].
**Q76: C** Sulfidation resistance improves with higher chromium content [RP 571 3.61 —
VERIFY].
**Q77: B** Subsurface blistering with stepwise cracking is Wet H2S Damage
(blistering/HIC/SOHIC/SSC) [RP 571 3.67 — VERIFY].
**Q78: D** Localized attack at the water dew point from hydrolyzed chlorides is
Hydrochloric Acid Corrosion [RP 571 3.37 — VERIFY].
**Q79: D** Chloride SCC can present with both a cracking and a thinning component in an
aggressive chloride environment [VERIFY — Ch 5 §5.3.3].
**Q80: B** A discrete, fully removable flaw points to flaw excavation and weld repair
(Article 304) [VERIFY — Ch 11 §11.6].
**Q81: B** The engineer evaluates design-basis impact [VERIFY — Ch 11 §11.1-11.2].
**Q82: A** A liquid medium stores far less energy than a compressed gas at the same
pressure [VERIFY — Ch 11 §11.4].
**Q83: C** NDE-in-lieu-of-testing applies only when isolating/draining/refilling is
genuinely impractical [VERIFY — Ch 11 §11.4].
**Q84: B** Cr-Mo repair welding considerations (Article 215) addresses
that alloy-specific concern [VERIFY — Ch 11 §11.6].
**Q85: B** Role/definitions content sits early in API 510, ahead of the calculation core
[VERIFY — Ch 13 §13.5].
**Q86: C** Staying within the original design basis is a repair [VERIFY — Ch 11 §11.1].
**Q87: A** Moving outside the original design basis is an alteration [VERIFY — Ch 11
§11.1].
**Q88: C** Rerating changes MAWP/temperature limits, via engineering re-evaluation alone or
with a physical alteration [VERIFY — Ch 11 §11.3].
**Q89: A** An engineering evaluation of current fitness must precede a rerate [VERIFY — Ch
11 §11.3].
**Q90: D** Higher fouling tendency and criticality generally point to a SHORTER interval
[VERIFY — Ch 6 §6.4].
**Q91: D** RP 576's annexes are excluded from tested content [VERIFY — Ch 6 §6.1].
**Q92: B** Relief-valve sizing (including orifice-area calculations) is on the excluded-
topics list [VERIFY — Ch 1 §1.7, Ch 6 §6.1].
**Q93: A** A known fouling tendency should drive a shortened, risk-appropriate interval
[VERIFY — Ch 6 §6.4].
**Q94: A** MOC is a facility-level change-review process the inspector should stay aware of
[VERIFY — Ch 4 §4.7].
**Q95: D** An unreported process change can invalidate the current interval's assumptions
[VERIFY — Ch 4 §4.7].
**Q96: C** The unconsumed portion of the original margin, right now, is the RCA [VERIFY —
Ch 4 §4.3].
**Q97: D** The file raises both an MOC gap and a thickness trend needing re-evaluation
[VERIFY — Ch 4 §4.5, §4.7].
**Q98: D** HAZ/preheat/PWHT metallurgy content is drawn from RP 577 [VERIFY — Ch 7 §7.4].
**Q99: A** Thickness range outside the qualified range is an essential-variable change
requiring requalification [VERIFY — Ch 8 §8.2].
**Q100: A** Dissimilar base-metal joints are explicitly excluded from this exam's review
scope [VERIFY — Ch 8, BOK Section II.A].
**Q101: D** Verifying process parameters during production welding is welding-inspection
guidance content [VERIFY — Ch 7 §7.1]. Wrong paths: C = this belongs to ASME Section IX instead.
**Q102: A** Every described element matches the exam's stated review-scope limitations
[VERIFY — Ch 8 §8.3-8.4].
**Q103: B** remaining life = 0.055 × 1,000 ÷ 5.0 = 11.0 yr. Wrong paths: A = the RCA was reported alone, mislabeled as a remaining-life figure; C = the result was mistakenly doubled; D = the rate and RCA were mistakenly divided in the wrong direction (rate ÷ RCA).
**Q104: C** P_static = 0.433 × 1.0 × 20.0 = 8.66 psig. Wrong paths: A = the height was used directly, with neither the 0.433 psi/ft factor nor SG applied; B = the result was mistakenly doubled; D = SI-style arithmetic (9.81 kPa/m) was used but mislabeled as psig.
**Q105: C** throat = 0.7 × 0.400 = 0.28 in. Wrong paths: A = the leg was reported directly, with no conversion applied; B = the factor was inverted (divided by 0.7 instead of multiplying); D = an incorrect factor of 0.75 was used instead of 0.7.
**Q106: D** A stricter state law may validly layer atop API 510's baseline [VERIFY — Ch 2
§2.9].
**Q107: A** The owner/user retains overall program responsibility [VERIFY — Ch 2 §2.3].
**Q108: B** Increasing design pressure beyond the original nameplate rating moves the
vessel outside its design basis — an alteration [VERIFY — Ch 11 §11.1].
**Q109: D** The engineer evaluates design-basis impact; the AI separately confirms Code
compliance [VERIFY — Ch 11 §11.1-11.2].
**Q110: A** Lifting-lug design and other structural rigging-hardware calculations are on
the BOK's excluded-
topics list [VERIFY — Ch 1 §1.7].

\newpage
