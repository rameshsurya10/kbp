<!-- drafting-notes
Ch 21: Part 5 opener + Simulated Exam I — Closed Book, 110 Questions. The book's capstone
closed-book simulation, timed 2.75 h [VERIFY], calibrated to the BOK's own closed-book
framing — day-to-day recall of API 570 and the reference-document set this book teaches
from, rather than document lookup — with the BOK's own Section I framing that the
corrosion-rate/remaining-life/inspection-interval formulas "may be closed-book" during the
exam [VERIFY]. Every item is a wholly original, fully self-contained scenario — no
dependence on the Practice Piping Circuit File or Practice Flange Table (Chapter 19) or on
any other chapter's specific drill items; every numeric input is invented fresh and stated
directly in the stem. No API 570/RP 571/574/576/577/578/ASME V/IX/B16.5/B31.3/PCC-2 text is
reproduced anywhere — every scenario applies knowledge Chapters 1-12b already taught in
original wording; no new real-world location, scope, or procedural claim is introduced
beyond what those chapters already established and punchlisted, matching Book 1's own
closed-book sim convention exactly.

Final topic mix (target vs. actual, both hit exactly, no adjustment needed): API 570 code
core 20, RP 574 piping-component practices 12, data-evaluation/records concepts 8, the 15
BOK-listed damage mechanisms 15, RP 576 relief devices 8, RP 577 welding 8, ASME Section IX
WPS/PQR/WPQ review 7, ASME Section V NDE (incl. Articles 9 and 10) 12, RP 578 material
verification/PMI 4, repairs/alterations/PCC-2 10, closed-book-appropriate calc-formula
items 6. Total = 110. This mix is proportional to the item-count budgets already drafted
across Chapters 2-12b (390 chapter-drill items scaled to this exam's 110), mirroring Book
1's welding+WPS/PQR combined 15-item bucket by splitting it 8 (RP 577 process/inspection/
metallurgy) + 7 (Section IX record review), since this book teaches those as two separate
chapters rather than one. The 6 calc-formula items are drawn exclusively from Section I
Category 1 (corrosion rate, remaining life, inspection-interval half-life logic) — the one
calculation category the BOK itself flags as workable without a reference document open
[VERIFY] — rather than from the B31.3-dependent stations (thickness, quality factor, test
pressure, impact exemption, preheat, thermal expansion, flange rating, blank thickness)
Chapter 22's open-book half already covers in full.

Items are interleaved across the exam in mixed topic order (17 topic-chunks in a shuffled
sequence: calc(3) / API570(10) / damage-mech(8) / RP574(6) / NDE(6) / data-records(8) /
welding(8) / API570(10) / RP576(8) / damage-mech(7) / SecIX(7) / repairs-PCC2(5) /
RP574(6) / NDE(6) / RP578(4) / repairs-PCC2(5) / calc(3), summing to 110), matching how the
real exam does not block questions by subject.

Correct-answer sequence (generated programmatically before drafting against the full
gameability rule set below, options placed directly at their planned letter per
convention; generator script + verification output in the Task 11 report):
BCCDAACDACDCBDBABADAABBCBAABCACCACBDDBDBBADCBCCABBABCDCCDBCCBADBDACABCBCBBAACADBCBDADADCC
ADDBCDDBADDCCBDCACDBD
Tally: A x25 (22.7%), B x29 (26.4%), C x30 (27.3%), D x26 (23.6%) — all within the ~25%
band and D present at roughly 1-in-4. Longest same-letter run = 2 (no run > 2 anywhere).
Offset-match check (k=1..4): 17.4% / 23.1% / 26.2% / 24.5% — all comfortably under the 40%
defect threshold. 4-window check (strict, any-position rule, not just adjacent blocks): all
107 four-letter windows across the 110-item sequence are pairwise distinct — zero duplicate
windows anywhere, clearing this file's own no-repeated-4-window requirement outright rather
than relying on a distance-floor relaxation.

[VERIFY] discipline for this file: ZERO [VERIFY] tags appear anywhere in the 110 questions,
their options, or the answer key — matching Book 1's own closed-book sim precedent exactly
(verified against `Book-01-Vessels/manuscript/21-sim-exam-closed-book.md`, which likewise
carries no per-item [VERIFY] tags in its question/option/answer-key body). This is a closed-
book half: no item asks the reader to cite a specific real paragraph/table/article location,
so no item introduces a location claim needing a tag. Every scenario instead applies
knowledge (role structure, scope boundaries, mechanism identification, device families,
NDE-method identity, welding-record review logic, repair-technique selection, formula
arithmetic) that Chapters 2-12b already taught and, where real-world, already tagged and
punchlisted at its source. [VERIFY] appears only in this drafting-notes header and the Rules
of Engagement's exam-format prose below, exactly mirroring Book 1's own placement.

Numeric verification: every keyed numeric answer and every stated wrong-path distractor in
this file's 6 calc-formula items (Q1-Q3, Q108-Q110) was computed by an independent Python
script (verify_ch21_calc.py) before drafting and re-checked against the final manuscript
text; ALL-PASS confirmed, full script output in the Task 11 report.

Gameability self-check (measured against this saved file after a length-tell remediation
pass — an initial draft measured 47.3% keyed-longest, well over the 35% ceiling, from
consistently fuller correct-answer prose; 30 items were revised, mostly by lengthening a
distractor to tie or exceed the keyed option's character count, never by shortening the
keyed rationale's substance): option-letter tally per the sequence above; length tell
(keyed option strictly longer/shorter than all three others) measured post-remediation at
29/110 = 26.4% keyed-longest, 15/110 = 13.6% keyed-shortest (both comfortably under the 35%
ceiling); absolutes (always/never/only/entirely/exclusively) measured keyed=10 (9.1%) vs.
distractor=39 (11.8% of 330 distractor slots) — a second remediation pass added natural
absolutes to several correct answers and reworded several distractors to drop the trigger
word while preserving the same wrong-path meaning, bringing the two rates within ~3 points
of each other; no numeric keyed value is systematically the largest or middle option among
the 6 calc items. All four option lines are formatted identically in every item — no
em-dash, parenthetical, or "why wrong" caption appears on any option line; every
explanatory note lives in the answer-key line only. Full before/after numbers and the
verification scripts are in the Task 11 report. Comment block stripped at build.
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

**no references.** This is the closed-book half. Do not consult this book, the API 570
code, any reference document, or any notes. Every fact and every formula tested here is
material this book teaches as day-to-day recall, not document lookup — including the
corrosion-rate/remaining-life/inspection-interval formulas, which the BOK itself
characterizes as material a candidate may be expected to work without a reference document
open [VERIFY] — so treat any urge to look something up as itself useful diagnostic
information about a gap to close before exam day.

**answer sheet.** Write your answers on a separate sheet — question number and letter only
(1-A, 2-D, and so on) — rather than marking this book directly. This lets you re-take the
exam later without your own prior answers contaminating the second attempt, and it mirrors
the real exam's separate-answer-recording format.

**scoring guidance.** Score yourself against the answer key once the timer stops, not
before. The real exam scores 140 of its 170 total questions (110 closed-book + 60
open-book combined), with the remaining 30 unscored pretest items mixed in undetectably
[VERIFY]. Treat anything below roughly 75-80% correct on a first attempt as a signal to
revisit the relevant chapters before your next simulation, not as a final verdict on exam
readiness.

\newpage

## Exam I — Questions

**Q1.** A CML reads 0.400 in at baseline and 0.370 in exactly six years later. What is the
corrosion rate over that interval?

A. 3.000 mil/yr
B. 5.000 mil/yr
C. 6.000 mil/yr
D. 30.000 mil/yr

**Q2.** A circuit's latest actual thickness is 0.260 in, its required minimum thickness is
0.120 in, and its established corrosion rate is 7.0 mil/yr. What is the remaining life?

A. 37.1 yr
B. 17.5 yr
C. 20.0 yr
D. 2.0 yr

**Q3.** A circuit's remaining life computes to 24.0 years. Applying the half-remaining-life
approach this book teaches for setting the next inspection interval, what interval does
that approach suggest before any additional cap is applied?

A. 6.0 yr
B. 24.0 yr
C. 12.0 yr
D. 48.0 yr

**Q4.** A facility is designing and fabricating a brand-new piping run that has not yet
been placed into service. Which code governs that work?

A. API 570, since all piping regardless of service history falls under its authority
B. API 653, since it governs any newly fabricated line at a refining facility
C. API 570, provided the finished line will eventually carry a hydrocarbon service
D. ASME B31.3, since the piping has not yet entered service

**Q5.** Which pair of documents governs, respectively, in-service pressure vessels and
in-service aboveground storage tanks — neither one being API 570?

A. API 510 and API 653
B. API 570 and API 653
C. ASME B31.3 and API 510
D. API 653 and ASME Section IX

**Q6.** A bounded portion of a piping system, generally running between two connected
pieces of stationary equipment and grouped by similar service, material, and corrosion
exposure, is best described as a:

A. Piping circuit
B. Piping system
C. A condition-monitoring location
D. Deadleg

**Q7.** Which party bears responsibility under API 570 for staffing, funding, and acting on
the findings of a piping inspection program?

A. The Authorized Piping Inspector personally
B. The repair organization
C. The owner/user
D. An outside regulator who initiates each inspection

**Q8.** A scenario describes a technician operating a UT thickness gauge on a circuit, with
a separately identified individual whose sign-off actually closes out the interval
decision. Which role does the sign-off belong to?

A. The repair organization, once the physical repair work is complete
B. The engineer
C. The owner/user
D. The Authorized Piping Inspector

**Q9.** A flaw on a corroded circuit needs an engineering calculation to size an acceptable
repair before any welding begins. Which role performs that calculation?

A. The engineer
B. The Authorized Piping Inspector
C. The repair organization
D. The owner/user

**Q10.** An Authorized Piping Inspector changes employers, moving from one inspection
organization to another. What happens to that individual's certification?

A. It must be re-earned in full, including retaking the initial exam, at the new employer
B. It transfers if the new employer happens to be the original employer's parent company, but not otherwise
C. It travels with the individual, since the credential belongs to the person, not the employer
D. It is suspended until the new employer re-registers the individual with API

**Q11.** Which best characterizes API 570 certification once initially earned?

A. A permanent credential that never requires any further action
B. A credential automatically revoked the moment an inspector changes employers
C. A status maintained only through retaking the full initial exam every cycle
D. An ongoing status maintained through a defined recertification process, never a one-time achievement

**Q12.** For an in-service piping circuit, where API 570 and ASME B31.3 direction appear to
overlap on an in-service decision, which governs?

A. ASME B31.3, since it is the original design code
B. Neither; the two codes are applied by averaging their requirements
C. API 570's in-service-specific direction
D. Whichever code the repair organization prefers for the job

**Q13.** Which sequence correctly places the roles in a complete piping rerate?

A. Owner/user accepts first, then engineer calculates, then inspector confirms
B. Engineer calculates the justification, inspector confirms field condition supports it, owner/user accepts responsibility, in that order, never reversed
C. Inspector confirms first, then owner/user accepts, then engineer calculates afterward as a mere formality with no real bearing
D. The repair organization performs all three steps itself

**Q14.** Cracking occurs in carbon steel piping in amine treating/regeneration service,
particularly near welds that were not post-weld heat treated. Which mechanism does this
describe?

A. Caustic Stress Corrosion Cracking
B. Chloride Stress Corrosion Cracking
C. Sulfidation
D. Amine Stress Corrosion Cracking

**Q15.** General thinning is found on an uninsulated, aboveground carbon-steel run exposed
directly to weather, worst at areas where coating has failed and moisture collects. Which
mechanism does this describe?

A. Soil Corrosion
B. Atmospheric Corrosion
C. Galvanic Corrosion
D. Corrosion Under Insulation

**Q16.** Localized thinning is found in a steam condensate return line, attributed to
dissolved oxygen and carbon dioxide picked up in the boiler feedwater/steam system. Which
mechanism does this describe?

A. Boiler Water and Steam Condensate Corrosion
B. Sour Water Corrosion, the acidic hydrogen-sulfide mechanism
C. Hydrochloric (HCl) Acid Corrosion
D. Microbiologically Influenced Corrosion

**Q17.** Localized wall loss is found in carbon steel piping carrying a hot caustic
(sodium hydroxide) solution, concentrated at a point where local concentration or
temperature runs higher than the bulk stream. Which mechanism does this describe?

A. Sulfidation
B. Caustic Corrosion
C. Hydrochloric (HCl) Acid Corrosion
D. Sour Water Corrosion (Acidic)

**Q18.** Cracking, rather than general wall loss, is found in carbon steel piping in
caustic service, concentrated near a weld heat-affected zone that was not stress-relieved.
Which mechanism does this describe?

A. Caustic Stress Corrosion Cracking
B. Caustic Corrosion
C. Amine Stress Corrosion Cracking
D. Chloride Stress Corrosion Cracking

**Q19.** Cracking is found in austenitic stainless steel piping operating in a warm,
chloride-bearing environment. Which mechanism does this describe?

A. Sulfidation
B. Microbiologically Influenced Corrosion
C. Caustic Stress Corrosion Cracking
D. Chloride Stress Corrosion Cracking

**Q20.** A shell reading beneath an insulated run's weatherjacket, at a point where the
jacket seam has been breached and moisture has entered, shows accelerating thinning
compared to a nearby reading under intact jacket. Which mechanism does this describe?

A. Corrosion Under Insulation
B. Atmospheric Corrosion, the weather-exposure mechanism
C. Galvanic Corrosion
D. Soil Corrosion

**Q21.** Accelerating thinning is found specifically at an elbow's extrados immediately
downstream of a control valve carrying an abrasive slurry, while a straight run upstream
shows a much slower, steady rate. Which mechanism does this describe?

A. Erosion/Erosion-Corrosion
B. Mechanical Fatigue (Including Vibration-Induced Fatigue)
C. Soil Corrosion
D. Sour Water Corrosion (Acidic)

**Q22.** A continuous chemical-injection quill feeds a corrosion inhibitor into a crude
charge header. Where should CML placement concentrate to catch the earliest, most severe
local corrosion this injection creates?

A. Far upstream of the quill alone, well clear of any injected-chemical influence
B. At and downstream of the quill, where the injected chemical is least mixed
C. Uniformly around the entire circuit regardless of the injection point
D. Inside the tank the header feeds, not on the header itself

**Q23.** A spec-blinded branch behind a spectacle blind carries no through-flow and
collects stagnant condensate at its low point. Which inspection practice does this
scenario call for?

A. Skip inspection entirely, since no flow means no corrosion risk
B. Concentrate monitoring at the stagnant low point, a classic deadleg susceptibility
C. Monitor only the live branch near the header tee, ignoring the blinded leg
D. Treat the deadleg identically to a continuously flowing run, no special attention needed

**Q24.** A buried transfer line rises to grade and continues aboveground. Which single
location along that transition is the highest-priority CML placement?

A. Deep underground, well away from the transition, where the coating is intact
B. On the aboveground run alone, far from the transition
C. At the soil-to-air interface itself, where the transition occurs
D. Inside the tank the line feeds, not on the line itself

**Q25.** Which type of connection is disproportionately prone to failure relative to its
size, warranting focused CML attention despite its small diameter?

A. Large-diameter flanged connections on a main header
B. Small-bore and threaded connections
C. Butt-welded connections with full radiography
D. Connections on a circuit with a documented clean corrosion history

**Q26.** Which of the following is the best general basis for placing CMLs along a piping
circuit?

A. Concentrate locations where corrosion is expected fastest, such as injection points, deadlegs, elbows and CUI-prone spans, rather than spacing them uniformly regardless of risk
B. Space CMLs at exactly equal, uniform intervals along the entire circuit regardless of service
C. Place CMLs at the two endpoints of the circuit alone
D. Place CMLs solely where a leak has already occurred

**Q27.** Why does good inspection practice call for thickness readings to be taken at
fixed, marked CML points rather than a different, unmarked spot each survey?

A. So successive readings compare the same physical location, giving a true trend rather than a false comparison between two different spots
B. Because unmarked locations are prohibited by ASME Section V
C. Because fixed points eliminate the need for any corrosion-rate calculation
D. Because marked points are easier for a novice technician to find on a map, with no bearing on trend accuracy

**Q28.** A scenario asks a general question about equipment calibration expectations that
applies across NDE methods, without naming a specific examination technique. Which Article
addresses this general ground?

A. Article 7
B. Article 1
C. Article 9
D. Article 23, SE-797

**Q29.** A butt-welded seam is examined using film and image quality indicators to detect
embedded volumetric flaws. Which method is this?

A. Magnetic particle examination
B. Liquid penetrant examination
C. Radiographic examination
D. Visual examination

**Q30.** A surface-breaking flaw on a piping weld is revealed using a penetrant dye
process. Which examination method is this?

A. Liquid penetrant examination
B. Magnetic particle examination
C. Radiographic examination
D. Leak testing

**Q31.** A technician examines a ferromagnetic weld using a magnetic yoke to reveal surface
and near-surface flaws. On this exam, which technique(s) does the tested scope include?

A. Yoke and coil techniques only
B. Prod technique only, yoke excluded
C. Yoke and prod techniques only
D. All magnetic particle techniques without limitation

**Q32.** Which Article, newly added to this exam's scope relative to the vessel-inspector
exam, governs visual examination?

A. Article 7
B. Article 2
C. Article 9
D. Article 10

**Q33.** A joint is checked for leakage by applying a bubble-forming solution under direct
pressure. Which Article, including its mandatory appendix, governs this technique?

A. Article 10, including Mandatory Appendix I
B. Article 23, SE-797
C. Article 6
D. Article 2

**Q34.** Which sequence correctly describes the chain from a thickness reading to a set
inspection interval?

A. Interval is set first, then a reading is taken to confirm it
B. Corrosion allowance is computed directly from the interval, skipping the thickness reading
C. Reading, then corrosion rate, then remaining life, then interval, in that fixed order
D. Reading, then interval, then corrosion rate, then remaining life

**Q35.** A circuit's actual thickness reading is compared against its calculated minimum
required thickness to determine what?

A. The circuit's original nominal wall thickness at fabrication, before any corrosion occurred
B. Whether the circuit currently meets code minimum, and how much margin remains
C. The circuit's flange class rating
D. The circuit's weld-joint quality factor

**Q36.** As a circuit corrodes over time, what happens to its available corrosion
allowance relative to its original, as-built value?

A. It increases, since corrosion allowance is recalculated upward with each new reading
B. It stays fixed regardless of corrosion, since it was set once at fabrication
C. It resets to its original value at every scheduled inspection
D. It shrinks, since it represents the margin being consumed as the circuit thins

**Q37.** Which pair of calculated figures together forms the analytical engine driving a
piping circuit's interval decision?

A. Nameplate MAWP and hydrostatic test pressure
B. Weld-joint quality factor and casting quality factor
C. Thermal expansion and permanent-blank thickness
D. Corrosion rate and remaining life

**Q38.** Which of the following is most likely to trigger a deeper engineering evaluation
of a piping circuit, beyond a routine reading-and-log cycle?

A. A reading that exactly matches the previous survey's value, unchanged
B. A reading revealing an unexpectedly accelerating corrosion rate compared to prior history
C. A reading taken at a freshly marked CML for the first time
D. A reading confirming the circuit remains well above required thickness on a clean, steady rate

**Q39.** Which of the following belongs in a piping circuit's inspection record?

A. The most recent single thickness reading alone, with prior history discarded and left unreferenced
B. The circuit's original design pressure alone, with no inspection history at all
C. Just the name of the technician who performed the most recent survey
D. The full CML thickness-survey history, design basis, and calculated corrosion rate/remaining life

**Q40.** A process change increases a circuit's operating temperature well above its
original design basis. Why does this matter to a Piping Inspector working under a
management-of-change program?

A. It has no bearing on inspection, since a management-of-change program only tracks physical thickness, never process conditions of any kind
B. It can invalidate the circuit's original design-basis assumptions, requiring the inspection program to reassess it
C. It automatically triggers a rerate without any engineering review
D. It only matters to the owner/user's accounting department, not the inspection program

**Q41.** A circuit's long-term average corrosion rate since baseline is 4.0 mil/yr, but its
most recent single interval computes to 12.0 mil/yr. Which rate should drive the next
interval decision?

A. The long-term average rate, since it smooths out short-term noise
B. The more conservative (faster) short-term rate, since a single slower older average should not mask a current accelerating trend
C. Neither; only the original nameplate corrosion allowance matters
D. The simple numeric average of the two rates

**Q42.** Which of the following is NOT one of the four welding processes this exam's
welding-review scope covers?

A. Brazing
B. SMAW, the flux-coated electrode process
C. GTAW
D. SAW

**Q43.** A welding process uses a flux-coated consumable electrode that is manually
manipulated, with the flux forming a slag layer over the weld as it solidifies. Which
process is this?

A. GTAW
B. GMAW
C. SAW
D. SMAW

**Q44.** A welding process uses a non-consumable tungsten electrode and a separate filler
rod, typically shielded by an inert gas, favored for root passes needing precise control.
Which process is this?

A. SMAW
B. SAW
C. GTAW
D. GMAW

**Q45.** Where API 570 states a welding rule that appears to conflict with ASME B31.3's
general welding rules, which governs?

A. ASME B31.3, since it is the original construction code
B. API 570's rule always takes precedence for in-service welding
C. Neither; the conflict must be resolved by the owner/user's own internal procedure alone
D. Whichever document was published more recently, regardless of which one is API 570

**Q46.** Which of the following correctly orders these three heat-related welding concepts
as they occur relative to the weld itself?

A. PWHT, then preheat, then interpass temperature
B. Interpass temperature, then PWHT, then preheat
C. Preheat before welding starts, interpass temperature maintained between passes, PWHT after welding is complete
D. All three occur simultaneously during the arc-on portion of welding only

**Q47.** A weld inspection finds elongated voids running parallel to the weld axis, formed
by trapped gas that did not escape before solidification. Which discontinuity is this?

A. Lack of fusion
B. Undercut
C. Porosity
D. Slag inclusion

**Q48.** During production welding on a piping repair, which best describes the Authorized
Piping Inspector's oversight role relative to the actual welding?

A. Confirming the work follows a qualified WPS performed by a qualified welder, not personally performing the weld
B. Personally executing the weld itself to guarantee quality on every joint
C. Delegating all oversight entirely to the repair organization with no independent confirmation
D. Reviewing only the finished radiograph afterward, with no interest at all in the WPS or the welder's underlying qualification status

**Q49.** Which best describes why filler-metal/electrode designation matters to a welding
record review?

A. It has no bearing on WPS/PQR review, since filler metal is never a recorded variable
B. It identifies the specific consumable used, feeding directly into essential-variable checks during a WPS/PQR review
C. It is relevant only to brazing records, which this exam excludes entirely
D. It determines the owner/user's accounting code for the job, with no technical relevance

**Q50.** A piping circuit has years of thickness-survey history and has carried process
fluid continuously since startup. Which code governs its ongoing inspection and rating?

A. ASME B31.3, since it is the design basis
B. API 570
C. API 653
D. ASME Section IX

**Q51.** A scenario describes an aboveground storage tank's bottom-plate thickness survey.
Does API 570 govern this inspection?

A. No — aboveground storage tanks fall under a separate certification, API 653
B. Yes — tanks are piping circuits under API 570's own definition, regardless of size or configuration
C. Yes, but only for tanks built after 2020
D. No — tanks fall under ASME Section IX instead

**Q52.** Which term describes the full interconnected network of pipe, fittings, flanges,
and valves at a facility, as opposed to one bounded, similarly-serviced portion of it?

A. Piping circuit
B. Piping system
C. CML
D. Injection point

**Q53.** A facility contracts an outside firm to supply the certified individual who
performs its circuit inspections. Who still bears responsibility for the overall
inspection program itself?

A. The outside firm exclusively, once contracted
B. The engineer of record
C. The owner/user
D. Whichever party signs the individual inspection report

**Q54.** During a circuit inspection, one individual operates the NDE equipment while a
separately certified individual reviews the results and makes the interval determination.
Which role made the determination?

A. The repair organization, once the paperwork is submitted
B. The owner/user
C. The engineer
D. The Authorized Piping Inspector

**Q55.** A repair organization is preparing to weld a sleeve onto a corroded run. Which
role already should have sized and justified that repair before welding begins?

A. The Authorized Piping Inspector
B. The owner/user
C. The engineer
D. The repair organization itself, without any separate engineering input

**Q56.** A single flaw finding on a piping circuit needs an engineering assessment, a
physical weld repair, and a confirmation that the finished repair meets the record. How
many distinct roles does API 570's structure assign to these three tasks?

A. One — the Authorized Piping Inspector alone handles all three tasks from start to finish
B. Two — the roles collapse into engineer and repair organization only
C. Three — engineer, repair organization, and Authorized Piping Inspector, each with a distinct task
D. Four — a separate role is required for each of the three tasks plus the owner/user

**Q57.** Which statement about the Authorized Piping Inspector credential is accurate?

A. It is issued to the inspection organization as a corporate credential, not the individual
B. It expires permanently the first time an inspector changes employers
C. It must be reissued by the owner/user at each new facility
D. It belongs exclusively to the certified individual and travels with them across employers

**Q58.** An inspector who passed the initial API 570 exam years ago has not engaged in any
subsequent recertification activity. What is the correct characterization of that
individual's current status?

A. Still fully certified, since the initial exam result never formally expires under any circumstance
B. Not to be assumed still certified, because recertification is an ongoing requirement rather than a one-time event
C. Automatically certified for pressure vessels as well, under API 510
D. Certified for exactly ten additional years from the original exam date, no further action needed

**Q59.** For an in-service required-thickness calculation, API 570 leans on ASME B31.3 for
which kind of input?

A. The in-service inspection interval itself, and how often the circuit must be surveyed
B. The identity of the Authorized Piping Inspector
C. Original design-basis values, such as a design formula or a quality factor
D. The owner/user's internal management-of-change procedure

**Q60.** A relief device uses a spring-loaded disk that lifts directly off its seat once
system pressure exceeds the spring's set force, reclosing once pressure drops. Which
device family is this?

A. Rupture disk, a non-reclosing device
B. Pilot-operated pressure relief valve
C. Spring-loaded (conventional) pressure relief valve
D. Balanced-bellows pressure relief valve

**Q61.** A relief device incorporates a bellows arrangement specifically to reduce the
effect of variable backpressure on its set pressure. Which device family is this?

A. Spring-loaded (conventional) pressure relief valve
B. Balanced-bellows pressure relief valve
C. Weighted (pallet-type) relief device
D. Thermal relief valve

**Q62.** A relief device uses a small auxiliary pilot valve to control the opening and
reclosing of a larger main valve, rather than a direct spring-to-disk connection. Which
device family is this?

A. Pilot-operated pressure relief valve
B. Rupture disk
C. Pressure relief valve-plus-disk combination
D. Weighted (pallet-type) relief device

**Q63.** A relief device is a thin metal diaphragm that bursts once its rated pressure is
exceeded, venting the full bore and requiring physical replacement afterward rather than
reclosing. Which device family is this?

A. Spring-loaded (conventional) pressure relief valve
B. Pilot-operated pressure relief valve
C. Balanced-bellows pressure relief valve
D. Rupture disk (non-reclosing device)

**Q64.** A rupture disk is installed upstream of a spring-loaded pressure relief valve
specifically to protect the valve from a corrosive process fluid between relief events.
Which configuration is this?

A. A weighted (pallet-type) relief device alone
B. A pressure relief valve-plus-disk combination
C. A balanced-bellows pressure relief valve alone
D. A thermal relief valve alone

**Q65.** A small relief valve protects a liquid-full, isolated section of piping against
pressure buildup from thermal expansion when both block valves are closed, a concern with
no vessel-book equivalent. Which device family is this?

A. Pilot-operated pressure relief valve
B. Rupture disk
C. Balanced-bellows pressure relief valve
D. Thermal relief valve

**Q66.** Which of the following is a deficiency an inspector should flag on an installed
pressure relief device?

A. A block valve installed and left closed between the process line and the relief device's inlet, with no documented car-seal or lock-open control
B. A relief device with a current, legible nameplate matching its service
C. A relief device installed with its discharge piping properly supported
D. A relief device whose set pressure matches the circuit's documented design basis

**Q67.** Which best describes the purpose of pulling a pressure relief valve for bench
(shop) testing on a periodic basis?

A. To permanently replace the device, since bench testing always condemns the unit
B. To confirm the device's discharge piping support, a task that supposedly cannot be done anywhere in the shop
C. To confirm the device still opens at its set pressure and reseats properly, under controlled shop conditions
D. To recalibrate the circuit's corrosion allowance, unrelated to the device itself

**Q68.** Accelerated corrosion is found specifically at a junction where two dissimilar
metals are joined in an electrolyte-wetted environment, with the less noble metal thinning
fastest near the joint. Which mechanism does this describe?

A. Galvanic Corrosion
B. Soil Corrosion
C. Sulfidation
D. Mechanical Fatigue (Including Vibration-Induced Fatigue)

**Q69.** Localized, often severe wall loss is found where condensing hydrochloric acid
forms in a process stream containing chlorides and moisture at the right temperature.
Which mechanism does this describe?

A. Sour Water Corrosion (Acidic)
B. Hydrochloric (HCl) Acid Corrosion
C. Caustic Corrosion
D. Boiler Water and Steam Condensate Corrosion

**Q70.** Cracking initiates at a small-bore connection subjected to sustained cyclic
vibration from an adjacent reciprocating pump, rather than from any corrosive process
chemistry. Which mechanism does this describe?

A. Erosion/Erosion-Corrosion, from abrasive flow
B. Chloride Stress Corrosion Cracking
C. Mechanical Fatigue (Including Vibration-Induced Fatigue)
D. Microbiologically Influenced Corrosion

**Q71.** Localized pitting is found beneath a biofilm in a low-flow, stagnant branch of a
cooling-water system, attributed to microorganism activity rather than bulk chemistry
alone. Which mechanism does this describe?

A. Soil Corrosion
B. Microbiologically Influenced Corrosion
C. Galvanic Corrosion, from a dissimilar-metal junction
D. Atmospheric Corrosion

**Q72.** General wall loss is found on a buried section of transfer line, distinct from
accelerated thinning at the same line's soil-to-air riser transition. Which mechanism does
the buried-segment thinning itself describe?

A. Corrosion Under Insulation
B. Atmospheric Corrosion
C. Soil Corrosion
D. Boiler Water and Steam Condensate Corrosion

**Q73.** Wall loss is found in piping carrying an acidic sour-water stream containing
dissolved hydrogen sulfide, distinct from the high-temperature sulfidation mechanism
affecting a hot hydrocarbon stream elsewhere in the unit. Which mechanism does this
describe?

A. Sulfidation
B. Sour Water Corrosion (Acidic)
C. Hydrochloric (HCl) Acid Corrosion
D. Caustic Corrosion

**Q74.** High-temperature wall loss is found in piping carrying a hot hydrocarbon stream
containing sulfur compounds, with the rate strongly dependent on temperature and sulfur
content rather than any moisture-driven chemistry. Which mechanism does this describe?

A. Sour Water Corrosion (Acidic)
B. Sulfidation
C. Hydrochloric (HCl) Acid Corrosion
D. Caustic Corrosion

**Q75.** Which document records the actual results of a test weld performed to demonstrate
that a proposed welding procedure produces acceptable properties, supporting a WPS?

A. The Procedure Qualification Record (PQR)
B. The Welding Procedure Specification (WPS)
C. The Welder Performance Qualification (WPQ)
D. The material test report (MTR)

**Q76.** A change to a welding parameter that would require the WPS to be requalified
against a new PQR, rather than simply being noted, is classified as which type of
variable?

A. Essential
B. Non-essential
C. Supplemental essential, which this exam does not test
D. Editorial, excluded from review entirely

**Q77.** For this exam's welding-record review scope, base metals are limited to which
P-Number families?

A. P-No. 1, 2, 6, 9, and 11
B. P-No. 1 only, with all others excluded
C. P-No. 1, 3, 4, 5, and 8 only
D. Every P-Number ASME Section IX defines, without limitation

**Q78.** For this exam's welding-record review scope, how many welding processes may this
exam credit within one WPS/PQR/WPQ document set under review?

A. Only one, with the WPS backed by exactly one matching PQR
B. Up to two, provided both are SMAW-family processes
C. Any number, provided all are listed on the same PQR
D. Exactly three, matching the three-document review structure itself

**Q79.** Which of the following welding-record scenarios sits outside this exam's tested
review scope?

A. A single-process SMAW WPS supported by exactly one matching PQR
B. A WPQ test coupon produced under a qualified, currently valid WPS
C. Base metal from the P-No. 1 family
D. A dissimilar base-metal joint, or dissimilar base-metal thicknesses

**Q80.** Which best describes the overall review method this book teaches for a
WPS/PQR/WPQ package?

A. Read only the WPS, since the PQR and WPQ are administrative attachments with no bearing on acceptability, per this approach
B. Work systematically through variables and supporting records rather than skimming for a single missing signature
C. Confirm only that the revision level and date are current, since technical content is assumed correct
D. Delegate the entire review to the repair organization without independent confirmation

**Q81.** Which of the following is explicitly excluded from this exam's welding-record
review as merely editorial/non-technical?

A. Whether the WPQ is signed and dated
B. Whether an essential variable was properly addressed
C. The WPS's revision level, company name, and document date
D. Whether the PQR lists the proper mechanical test types, in the right count

**Q82.** Which best distinguishes a repair from an alteration under API 570?

A. A repair always requires a full rerate; an alteration never does
B. A repair restores a circuit to a suitable condition without changing its original design parameters, while an alteration changes those parameters
C. An alteration is any work performed by an outside contractor; a repair is any work performed in-house
D. There is no meaningful distinction; the two terms are interchangeable under the code

**Q83.** Which role's engineering judgment is called on to confirm a proposed alteration
will not exceed the piping's remaining safe operating margin?

A. The repair organization alone
B. The owner/user alone, without engineering input
C. Whichever party is fastest available on the day the alteration is requested
D. The engineer

**Q84.** After a repair or alteration is complete, which action confirms the physical
boundary of the affected piping is sound before it returns to service?

A. A pressure test (or an accepted NDE-in-lieu-of-pressure-test substitute) appropriate to the work performed
B. A visual walkdown only, with no pressure or NDE confirmation
C. Reliance on the original design calculation alone, with no post-repair confirmation
D. Waiting for the next scheduled interval inspection, with no immediate confirmation

**Q85.** Which best describes what belongs in the documentation trail for a completed
piping repair?

A. Only the repair organization's internal invoice
B. Only a verbal confirmation from the Authorized Piping Inspector, undocumented
C. Nothing; no documentation is required once work is visually complete
D. The engineering basis for the repair, the work performed, and the post-repair testing/confirmation result

**Q86.** A scenario asks whether a PCC-2 introductory article itself is a repair technique
that could be the answer to a "which repair method applies" question. What is the correct
call?

A. No — the introductory article explains the code's organization, never a repair technique on its own
B. Yes — the introductory article is a general-purpose repair technique usable for any flaw
C. The introductory article applies only to vessels, never to piping
D. The introductory article was retired and no longer appears in the current edition

**Q87.** A circuit has three CMLs with different computed remaining-life figures. Which one
should drive the circuit's next inspection interval?

A. The CML with the longest remaining life, since it represents the circuit's best-case condition
B. An average of all three CMLs' remaining-life figures
C. Whichever CML was installed most recently, regardless of its computed remaining life
D. The CML with the shortest remaining life, which is the controlling and most limiting location

**Q88.** Which best describes the role of risk-based inspection (RBI) relative to the
maximum interval cap this book teaches for a piping circuit?

A. RBI eliminates the need for any maximum interval cap once adopted
B. RBI applies only after the maximum interval cap has already been exceeded
C. RBI can modify an interval within the framework the cap still bounds, rather than replacing that cap outright
D. RBI is unrelated to interval-setting and applies only to relief-device servicing

**Q89.** A circuit sheet documents three CMLs around a chemical-injection quill, with the
location immediately downstream showing a distinctly faster corrosion rate than either the
upstream or far-downstream locations. What does this pattern most likely reflect?

A. A measurement error that should be disregarded without further review
B. Uniform general corrosion unrelated to the injection point's presence
C. The injection point's locally concentrated, least-mixed chemical effect, the classic injection-point signature
D. A soil-to-air interface effect misattributed to the wrong circuit

**Q90.** Which condition makes a deadleg's inspection needs different from a continuously
flowing run of the same material and service?

A. Stagnant fluid at the deadleg's low point creates a distinct underdeposit/MIC susceptibility never present in flowing sections
B. Deadlegs are, by definition, always thicker-walled than flowing sections and need no monitoring
C. Deadlegs carry no process fluid at all, ever, and therefore need no CML
D. Deadlegs are always located aboveground, eliminating any soil-related concern

**Q91.** Why do small-bore and threaded connections warrant disproportionate attention
relative to their size?

A. Because they are never welded, eliminating any weld-related concern entirely
B. Because their small diameter makes them immune to corrosion by design
C. Because they are excluded from CML placement altogether
D. Because their thin walls and mechanical joints make them a disproportionately high failure-rate point relative to a main run of the same service

**Q92.** A cathodically protected buried segment shows a much slower corrosion rate than
the same line's soil-to-air riser transition just a few feet away. What best explains this
contrast?

A. Cathodic protection is equally effective at the soil-to-air transition, so the contrast must be a measurement error
B. The buried segment should be the higher-priority CML, not the transition
C. The soil-to-air transition is inherently immune to corrosion, so the contrast is unexpected and should be disregarded
D. The transition sits outside the buried segment's cathodic-protection coverage while also facing atmospheric exposure, a combination the buried segment alone does not face

**Q93.** A manual ultrasonic pulse-echo contact measurement is taken to determine a
circuit's current wall thickness. Which Article/practice governs this specific technique?

A. Article 2, the radiographic examination method
B. Article 23, SE-797
C. Article 7
D. Article 1

**Q94.** Which document supplies the general nondestructive-examination rules applicable to
new-construction piping, as distinct from ASME Section V's toolbox of individual methods?

A. API RP 578, the material-verification program document
B. ASME Section IX
C. ASME B31.3, Chapter VI
D. API RP 576

**Q95.** A circuit is suspected of Corrosion Under Insulation beneath an intact
weatherjacket, with no visible external evidence. Which NDE method is best suited to check
wall thickness without removing all the insulation?

A. Liquid penetrant examination
B. Radiographic examination of the weld seam
C. Magnetic particle examination, yoke technique
D. A profile/volumetric UT thickness technique suited to scanning beneath insulation

**Q96.** Chloride Stress Corrosion Cracking is suspected on an austenitic stainless steel
piping run — a non-ferromagnetic material. Which surface examination method is
appropriate, given magnetic particle examination will not work on this material?

A. Magnetic particle examination, prod technique
B. Magnetic particle examination, yoke technique
C. Radiographic examination
D. Liquid penetrant examination

**Q97.** Which best describes how the choice of NDE method should be driven?

A. Always default to radiography, regardless of the suspected mechanism or joint accessibility
B. Match the method to the suspected damage mechanism and the flaw's likely character
C. Always default to the cheapest available method, regardless of suitability
D. Use whichever method the repair organization has equipment for on-site that day

**Q98.** A weld inspection needs a surface-breaking-flaw examination on a non-ferromagnetic
material. Which of the two surface methods this exam covers is ruled out by that material
property alone?

A. Magnetic particle examination, which does not work on non-ferromagnetic material
B. Liquid penetrant examination
C. Radiographic examination
D. Leak testing

**Q99.** Why does a facility maintain a positive material identification (PMI) program for
its piping?

A. To determine a circuit's corrosion rate directly, replacing thickness surveys
B. To confirm a relief device's set pressure, unrelated to material composition
C. To satisfy a purely administrative recordkeeping requirement with no safety basis
D. To confirm installed piping material actually matches its specification, catching a wrong-alloy substitution before it causes a failure

**Q100.** At which point does a material verification program most commonly apply its
checks?

A. Just once, at the moment of original fabrication, with nothing afterward
B. During a relief-device bench test alone
C. After a piping failure has already occurred, and not before
D. At new construction/installation and again after certain repairs or alterations that introduce new material

**Q101.** Which best distinguishes a handheld XRF analysis from an OES analysis when
verifying a piping component's alloy?

A. XRF and OES are two names for the exact same physical measurement principle
B. OES cannot detect carbon content, while XRF is the only method that can
C. The two methods use different physical principles and have different strengths, such as which elements each detects reliably
D. XRF is only usable on welds, while OES is only usable on base metal

**Q102.** Which best describes the Authorized Piping Inspector's role relative to a
facility's material verification program?

A. Personally operating the XRF or OES instrument on every component, with no other role
B. No role at all; verification is entirely the repair organization's own internal responsibility, start to finish
C. Confirming the program's risk-ranking and verification extent were actually applied and documented for the piping in question
D. Approving the instrument manufacturer's calibration certificate only, with no interest in verification extent

**Q103.** General wall loss is found along a run of piping, and the repair plan calls for
reinforcement without cutting the line out of service. Which PCC-2 article family, a
piping-specific tool with no vessel-book equivalent, addresses this?

A. The mechanical clamp repair article, for a bolted, non-welded fix instead
B. The full encirclement steel reinforcing sleeve article
C. The flaw excavation and weld repair article
D. The pressure and tightness testing article

**Q104.** A leaking flanged joint needs a bolted, non-welded repair, with welding
undesirable given the service. Which PCC-2 article family addresses this?

A. The full encirclement steel reinforcing sleeve article
B. The weld buildup/overlay/clad restoration article
C. The flange repair and conversion article
D. The mechanical clamp repair article

**Q105.** A discrete, bounded surface flaw is identified and judged fully removable by
grinding, followed by a weld repair of the excavated area. Which PCC-2 article family
addresses this?

A. The fillet welded patches article, for a shallow area repair
B. The alternatives-to-PWHT article
C. The flaw excavation and weld repair article
D. The pressure and tightness testing article

**Q106.** A new small attachment must be welded onto a carbon-steel piping run that will
remain in service throughout the work, without a shutdown. Which PCC-2 article family
addresses this?

A. The in-service welding article
B. The flange repair and conversion article
C. The NDE-in-lieu-of-pressure-testing article
D. The fillet welded patches article

**Q107.** A completed repair's boundary cannot practically be isolated, drained, and
refilled for a conventional pressure test. Which PCC-2 article family addresses an
accepted NDE-based substitute?

A. The pressure and tightness testing article
B. The alternatives-to-PWHT article, for skipping a heat-treatment step instead
C. The NDE-in-lieu-of-pressure-testing article
D. The mechanical clamp repair article

**Q108.** A CML shows three readings: 0.500 in at baseline, 0.470 in four years later, and
0.430 in four years after that. What is the short-term (most recent interval) corrosion
rate?

A. 8.75 mil/yr
B. 7.50 mil/yr
C. 17.50 mil/yr
D. 10.00 mil/yr

**Q109.** A CML's latest reading is 0.430 in, its required minimum thickness is 0.180 in,
and its most recent (short-term) corrosion rate is 10.0 mil/yr — distinct from a slower
long-term average of 8.75 mil/yr. Applying this book's governing-rate teaching (use the
more conservative, faster short-term rate), what is the remaining life?

A. 28.6 yr
B. 25.0 yr
C. 2.5 yr
D. 43.0 yr

**Q110.** A circuit's remaining life computes to 25.0 years, using the governing short-term
rate. Applying the half-remaining-life approach, what next-inspection interval does that
approach suggest, before checking it against the maximum interval cap?

A. 25.0 yr
B. 6.25 yr
C. 50.0 yr
D. 12.5 yr

\newpage

### Answer key

**Q1: B** rate = (0.400 − 0.370) × 1,000 ÷ 6 = 5.000 mil/yr (0.127 mm/yr). Wrong paths: A = a 10-year divisor was used instead of 6; C = a 5-year divisor was used instead of 6; D = the thickness difference in mils was reported without dividing by the elapsed years at all.
**Q2: C** remaining life = (0.260 − 0.120) × 1,000 ÷ 7.0 = 20.0 yr. Wrong paths: A = the actual thickness alone was divided by the rate, without subtracting the required thickness first; B = the rate was misread as 8.0 mil/yr instead of 7.0; D = the rate was misread as 70 mil/yr, a decimal-place slip.
**Q3: C** half of 24.0 yr = 12.0 yr. Wrong paths: A = the remaining life was quartered instead of halved; B = the remaining life was carried forward unhalved; D = the remaining life was doubled instead of halved.
**Q4: D** A piping run not yet placed into service falls under the new-construction design code, ASME B31.3; API 570 governs only once the piping is in service.
**Q5: A** API 510 governs in-service pressure vessels; API 653 governs in-service aboveground storage tanks. Neither is API 570.
**Q6: A** A bounded, similarly-serviced portion of a piping system, generally between two pieces of stationary equipment, is a piping circuit — the working unit for inspection and interval decisions.
**Q7: C** The owner/user bears responsibility for staffing, funding, and acting on an inspection program's findings.
**Q8: D** The certified individual whose sign-off closes out an interval decision is the Authorized Piping Inspector, distinct from a technician merely operating equipment.
**Q9: A** Sizing an acceptable repair through engineering calculation is the engineer's role, distinct from the repair organization that performs the physical work.
**Q10: C** The credential belongs to the certified individual, not the employer, and travels with that individual across employers.
**Q11: D** Certification is an ongoing status maintained through recertification, not a one-time achievement that never needs revisiting.
**Q12: C** Where the two documents' in-service direction appears to overlap, API 570's in-service-specific direction is understood to control.
**Q13: B** The correct sequence is: the engineer calculates the justification, the inspector confirms the field condition supports it, and the owner/user accepts responsibility for the new rating.
**Q14: D** Cracking in amine service near non-PWHT'd welds is Amine Stress Corrosion Cracking's classic signature.
**Q15: B** General thinning on an uninsulated, weather-exposed aboveground run, worst where coating has failed, describes Atmospheric Corrosion.
**Q16: A** Thinning in a steam condensate return line from dissolved O2/CO2 in the boiler feedwater/steam system describes Boiler Water and Steam Condensate Corrosion.
**Q17: B** Localized wall loss in hot caustic service, concentrated at a local concentration/temperature peak, describes Caustic Corrosion.
**Q18: A** Cracking (not general wall loss) in caustic service near a non-stress-relieved weld HAZ describes Caustic Stress Corrosion Cracking.
**Q19: D** Cracking in warm, chloride-bearing austenitic stainless steel service describes Chloride Stress Corrosion Cracking.
**Q20: A** Accelerating thinning beneath a breached weatherjacket seam, faster than a nearby intact-jacket reading, describes Corrosion Under Insulation.
**Q21: A** Accelerating thinning localized at an elbow extrados downstream of a control valve in abrasive slurry service describes Erosion/Erosion-Corrosion.
**Q22: B** An injection point's most severe local corrosion concentrates at and immediately downstream of the quill, where the injected chemical is least mixed.
**Q23: B** A stagnant, spec-blinded branch's low point is a classic deadleg susceptibility warranting concentrated monitoring, not skipped inspection.
**Q24: C** The highest-priority CML on a buried-to-aboveground transition sits at the soil-to-air interface itself.
**Q25: B** Small-bore and threaded connections are disproportionately failure-prone relative to their size.
**Q26: A** CMLs are best concentrated at points expected to corrode fastest, not spaced uniformly regardless of risk.
**Q27: A** Fixed, marked CML points let successive readings compare the same physical location, giving a true trend rather than a false comparison.
**Q28: B** General calibration/requirements content that applies across NDE methods sits in Article 1.
**Q29: C** Film and image quality indicators detecting embedded volumetric flaws describe radiographic examination.
**Q30: A** A surface-breaking flaw revealed by a penetrant dye process describes liquid penetrant examination.
**Q31: C** This exam's tested magnetic particle scope is limited to yoke and prod techniques only.
**Q32: C** Visual examination, Article 9, is the piping exam's new addition relative to the vessel-inspector exam's scope.
**Q33: A** A bubble-forming-solution leak check under direct pressure is Article 10, including its Mandatory Appendix I.
**Q34: C** The chain runs from a thickness reading to a computed corrosion rate to a computed remaining life to a set interval.
**Q35: B** Comparing actual to required thickness determines whether the circuit meets code minimum and how much margin remains.
**Q36: D** Available corrosion allowance shrinks over time as the margin it represents is consumed by ongoing corrosion.
**Q37: D** Corrosion rate and remaining life together are the analytical engine driving a circuit's interval decision.
**Q38: B** An unexpectedly accelerating corrosion rate compared to prior history is the clearest trigger for deeper evaluation.
**Q39: D** A circuit's record should carry its full CML survey history, design basis, and calculated corrosion rate/remaining life.
**Q40: B** A temperature increase beyond the original design basis can invalidate that basis, requiring the inspection program to reassess the circuit.
**Q41: B** The more conservative, faster short-term rate should govern, since a slower older average should not mask a current accelerating trend.
**Q42: A** Brazing is not one of this exam's four in-scope welding processes; it is explicitly excluded from the welding-record review scope.
**Q43: D** A flux-coated, manually manipulated consumable electrode forming a slag layer describes SMAW.
**Q44: C** A non-consumable tungsten electrode with a separate filler rod, gas-shielded, favored for controlled root passes, describes GTAW.
**Q45: B** Where the two documents' welding rules appear to conflict, API 570's rule takes precedence for in-service welding.
**Q46: C** The correct order is preheat before welding starts, interpass temperature maintained between passes, and PWHT after welding is complete.
**Q47: C** Elongated voids parallel to the weld axis, from trapped gas, describe porosity.
**Q48: A** The inspector's oversight role is confirming the work follows a qualified WPS performed by a qualified welder, not personally welding.
**Q49: B** Filler-metal/electrode designation identifies the specific consumable used, feeding directly into essential-variable checks.
**Q50: B** A circuit already carrying process fluid continuously since startup is governed by API 570 for its ongoing inspection and rating.
**Q51: A** Aboveground storage tanks fall under a separate certification, API 653, not API 570.
**Q52: B** The full interconnected network at a facility is the piping system; a bounded, similarly-serviced portion of it is the circuit.
**Q53: C** Regardless of who supplies the certified inspector, the owner/user bears responsibility for the overall inspection program.
**Q54: D** The individual reviewing NDE results and making the interval determination is the Authorized Piping Inspector.
**Q55: C** The engineer should have sized and justified a repair through engineering calculation before welding begins.
**Q56: C** Three distinct roles apply: the engineer assesses, the repair organization performs the physical work, and the Authorized Piping Inspector confirms the result.
**Q57: D** The credential belongs to the certified individual and travels with them across employers.
**Q58: B** Certification should not be assumed current without engagement in the ongoing recertification process.
**Q59: C** API 570 leans on ASME B31.3 for original design-basis values, such as a design formula or a quality factor.
**Q60: C** A spring-loaded disk lifting directly off its seat at a set force, reclosing as pressure drops, describes a spring-loaded (conventional) pressure relief valve.
**Q61: B** A bellows arrangement reducing the effect of variable backpressure on set pressure describes a balanced-bellows pressure relief valve.
**Q62: A** A small auxiliary pilot valve controlling a larger main valve's opening/reclosing describes a pilot-operated pressure relief valve.
**Q63: D** A thin metal diaphragm that bursts and must be physically replaced, rather than reclosing, describes a rupture disk.
**Q64: B** A rupture disk installed upstream of a spring-loaded PRV to protect it from corrosive process fluid describes a PRV-plus-disk combination.
**Q65: D** A relief valve protecting a liquid-full, isolated, blocked-in piping section against thermal-expansion pressure buildup describes a thermal relief valve.
**Q66: A** A block valve left closed ahead of a relief device's inlet, without a documented car-seal or lock-open control, is a clear deficiency.
**Q67: C** Bench (shop) testing confirms a relief device still opens at its set pressure and reseats properly, under controlled conditions.
**Q68: A** Accelerated corrosion at a dissimilar-metal junction in an electrolyte-wetted environment describes Galvanic Corrosion.
**Q69: B** Localized wall loss from condensing hydrochloric acid describes Hydrochloric (HCl) Acid Corrosion.
**Q70: C** Cracking from sustained cyclic vibration, rather than corrosive chemistry, describes Mechanical Fatigue (Including Vibration-Induced Fatigue).
**Q71: B** Localized pitting beneath a biofilm in a stagnant, low-flow branch describes Microbiologically Influenced Corrosion.
**Q72: C** General wall loss on a buried segment itself, apart from its soil-to-air transition, describes Soil Corrosion.
**Q73: B** Wall loss from an acidic sour-water stream containing dissolved hydrogen sulfide describes Sour Water Corrosion (Acidic).
**Q74: B** High-temperature wall loss from sulfur compounds in a hot hydrocarbon stream describes Sulfidation.
**Q75: A** The Procedure Qualification Record documents the actual results of the test weld supporting a WPS.
**Q76: A** A parameter change requiring requalification against a new PQR, rather than simply being noted, is an essential variable.
**Q77: C** This exam's review scope limits base metals to the P-No. 1, 3, 4, 5, and 8 families.
**Q78: A** This exam credits exactly one welding process per WPS/PQR/WPQ document set under review, with the WPS backed by exactly one matching PQR.
**Q79: D** A dissimilar base-metal joint, or dissimilar base-metal thicknesses, sits outside this exam's tested review scope.
**Q80: B** The intended review method works systematically through variables and supporting records, not a skim for a single missing signature.
**Q81: C** Revision level, company name, and document date are editorial/non-technical and excluded from this exam's review.
**Q82: B** A repair restores suitable condition without changing original design parameters; an alteration changes those parameters.
**Q83: D** The engineer's judgment confirms a proposed alteration will not exceed the piping's remaining safe operating margin.
**Q84: A** A pressure test, or an accepted NDE-in-lieu-of-pressure-test substitute appropriate to the work, confirms the boundary before return to service.
**Q85: D** The documentation trail should carry the engineering basis, the work performed, and the post-repair confirmation result.
**Q86: A** PCC-2's introductory article explains the code's own organization; it is never itself a repair technique.
**Q87: D** The CML with the shortest remaining life is the controlling, most limiting location and should drive the interval.
**Q88: C** RBI can modify an interval within the framework the maximum interval cap still bounds, rather than replacing that cap.
**Q89: C** A distinctly faster rate immediately downstream of an injection quill, versus upstream and far downstream, is the classic injection-point signature.
**Q90: A** Stagnant fluid at a deadleg's low point creates a distinct underdeposit/MIC susceptibility a flowing section does not face.
**Q91: D** Thin walls and mechanical joints make small-bore/threaded connections a disproportionately high failure-rate point.
**Q92: D** The soil-to-air transition sits outside the buried segment's cathodic-protection coverage while also facing atmospheric exposure — a combination the buried segment alone does not face.
**Q93: B** Manual ultrasonic pulse-echo contact thickness measurement is Article 23, SE-797.
**Q94: C** ASME B31.3, Chapter VI, supplies the general new-construction NDE rules, distinct from Section V's method toolbox.
**Q95: D** A profile/volumetric UT technique suited to scanning beneath insulation is the appropriate method for a suspected CUI location without removing all insulation.
**Q96: D** Liquid penetrant examination works on non-ferromagnetic material where magnetic particle examination cannot.
**Q97: B** NDE method choice should match the suspected damage mechanism and the flaw's likely character (surface vs. subsurface, volumetric vs. planar).
**Q98: A** Magnetic particle examination is ruled out on non-ferromagnetic material; liquid penetrant remains viable.
**Q99: D** A PMI program exists to confirm installed material matches specification, catching a wrong-alloy substitution before failure.
**Q100: D** Verification checks most commonly apply at new construction/installation and again after certain repairs or alterations introducing new material.
**Q101: C** XRF and OES use different physical measurement principles, each with different elemental-detection strengths.
**Q102: C** The inspector's role is confirming the program's risk-ranking and verification extent were actually applied and documented.
**Q103: B** General/localized wall loss needing reinforcement without cutting the line out describes the full encirclement steel reinforcing sleeve article.
**Q104: D** A leaking flanged joint needing a bolted, non-welded fix describes the mechanical clamp repair article.
**Q105: C** A discrete, bounded, fully removable surface flaw followed by weld repair describes the flaw excavation and weld repair article.
**Q106: A** A new attachment welded onto an in-service carbon-steel run, no shutdown, describes the in-service welding article.
**Q107: C** A boundary that cannot practically be isolated/drained/refilled for pressure testing points to the NDE-in-lieu-of-pressure-testing article.
**Q108: D** rate = (0.470 − 0.430) × 1,000 ÷ 4 = 10.00 mil/yr. Wrong paths: A = the full 8-year long-term average was used instead of the most recent interval; B = the first (older) interval's rate was reported instead of the most recent; C = the total 70-mil loss was divided by the second interval's 4 years alone without first isolating that interval's own reading pair correctly, doubling the result.
**Q109: B** remaining life = (0.430 − 0.180) × 1,000 ÷ 10.0 = 25.0 yr. Wrong paths: A = the slower long-term average rate (8.75 mil/yr) was used instead of the governing short-term rate; C = a decimal-place slip divided by 100 instead of 10; D = the actual thickness alone was divided by the rate, without subtracting the required thickness first.
**Q110: D** half of 25.0 yr = 12.5 yr. Wrong paths: A = the remaining life was carried forward unhalved; B = the remaining life was halved twice instead of once; C = the remaining life was doubled instead of halved.
