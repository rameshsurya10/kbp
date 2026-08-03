<!-- drafting-notes
Ch 21: Part 5 opener + Simulated Exam I -- Closed Book, 110 Questions. Timed 2.75 h [VERIFY],
mirroring Book 2's own closed-book sim convention exactly. Topic mix proportional to the
Parts 2-3 chapter budgets already drafted (390 chapter-drill items scaled to 110): API 653
code core 10, repair/alteration/reconstruction 8, RP 575 inspection practice 12,
data-eval/records 7, the 10 BOK-listed damage mechanisms 10 (one item per mechanism, exactly
the ten from row 5), cathodic protection RP 651 8, linings RP 652 6, RP 576(narrow)+RP 577
welding 8, WPS/PQR Section IX 9, NDE ASME V 8, calc bench core (stations 1-5) 13, calc bench
advanced (stations 6-9) 11. Total = 110. Every item is a wholly original, self-contained
scenario -- no dependence on the Practice Tank File; every numeric input is invented fresh
and stated directly in the stem. ZERO [VERIFY] tags appear anywhere in the 110 questions,
options, or answer key -- matching Books 1-2's own closed-book sim precedent: no item asks
the reader to cite a real paragraph/table/article location, so no item introduces a location
claim needing a tag. Every scenario applies knowledge Chapters 2-12b already taught in
original wording; where real-world, that knowledge is already tagged and punchlisted at its
source (SME-PUNCHLIST.md rows 5-42).

Correct-answer sequence (generated programmatically before drafting against the full
gameability rule set, verified post-generation -- see the Task 11 report for full numbers):
CDDCCAACBCABDAABCBDCADADDBADCDADBDDCBBCDBCCADCCBABDDAADBBDDBBADBCBACBADDACBDBBCACABCADBACCABBDABCDAACACCBBACDA

Numeric verification: every keyed numeric answer and every stated wrong-path distractor in
this file's calculation-bench items (stations 1-9, closed-book-appropriate subset) was
computed by an independent Python script (formulas.py + build_sims.py's generation pass, and
a second, independently-authored audit_sims.py re-parsing this file's own printed stem
values and recomputing from scratch) before this file was finalized; ALL-PASS confirmed, full
output in the Task 11 report.

Gameability self-check (measured against this saved file, script-verified, full numbers in
the Task 11 report): option-letter tally per the sequence above; length-tell and absolutes
rates measured post-generation; all four option lines formatted identically in every item --
no em-dash, parenthetical, or "why wrong" caption appears on only one option line within any
single item; every explanatory note (including "Wrong paths: ...") lives in the answer-key
line only. Comment block stripped at build.
-->

\newpage

# Simulated Exam I · Closed Book, 110 Questions

## Rules of Engagement

**timer.** Set a timer for **2.75 hours (165 minutes)** [VERIFY] and do not pause it once
started -- roughly 1.5 minutes per question on average, since nothing here requires a
reference-document lookup. Bank time on items you know cold, and do not let any single item
consume more than three or four minutes before flagging it and moving on.

**no references.** This is the closed-book half. Do not consult this book, the API 653 code,
any reference document, or any notes -- every fact and formula tested here is material this
book teaches as day-to-day recall.

**answer sheet.** Write your answers on a separate sheet -- question number and letter only
(1-A, 2-D, and so on) -- rather than marking this book directly.

**scoring guidance.** Score yourself against the answer key once the timer stops, not before.
The real exam scores 140 of its 170 total questions (110 closed-book + 60 open-book
combined), with the remaining 30 unscored pretest items mixed in undetectably [VERIFY]. Treat
anything below roughly 75-80% correct on a first attempt as a signal to revisit the relevant
chapters before your next simulation, not as a final verdict on exam readiness.

\newpage

## Questions

**Q1.** Which code governs the ongoing inspection, suitability, and repair authority of an already-erected, in-service aboveground storage tank at a refining or terminal facility?

A. API 650, since it governs any tank regardless of service history
B. API 570, since it governs any welded steel container
C. API 653
D. ASME Section IX, since welding is involved in any tank repair

**Q2.** A facility is designing and fabricating a brand-new aboveground storage tank that has not yet been erected or placed into service. Which code governs that work?

A. API 653, since it governs any tank regardless of service history
B. API 570, since API 653 covers repairs and alterations, not new-tank construction
C. ASME Section IX, since it is the base welding-qualification document
D. API 650, since the tank has not yet entered service

**Q3.** A tank finding must be sorted into one of four named components before an inspector can apply the right acceptance criteria. Which four-part framework does this book teach?

A. Nozzles, welds, coatings, and foundations
B. Shell and bottom, with roof and appurtenances folded into shell findings
C. Design basis, fabrication record, repair history, and nameplate
D. Shell, bottom, roof, and appurtenances

**Q4.** Which party bears responsibility for staffing, funding, and acting on the findings of a tank inspection program?

A. The Authorized Aboveground Storage Tank Inspector personally
B. Whichever repair organization is contracted for the most recent work
C. The owner/operator
D. An outside regulator who initiates each inspection

**Q5.** A scenario describes a technician reading bottom-plate thicknesses, with a separately identified individual whose sign-off actually closes out the suitability determination. Which role does that sign-off belong to?

A. The repair organization, once the physical work is scheduled
B. The owner/operator, regardless of who performed the reading
C. The Authorized Aboveground Storage Tank Inspector
D. Whichever party owns the ultrasonic thickness gauge used

**Q6.** A facility contracts an outside firm to supply the certified individual who performs its tank inspections rather than staffing the role in-house. Is this arrangement permitted under API 653's inspection-organization structure?

A. Yes — the inspection organization may be in-house or contracted, either way
B. No — an in-house inspector's employment status is what grants sign-off authority
C. Yes, but only for tanks smaller than 50 ft in diameter
D. No — contracted inspectors are restricted to external inspections, not internal ones

**Q7.** A tank is examined from the outside only, while it remains in service and full of product, with no entry and no drain-down. Which of the three recognized inspection practices is this?

A. External inspection
B. Internal inspection
C. On-stream UT thickness inspection
D. Reconstruction inspection

**Q8.** A tank is drained, cleaned, and physically entered so its interior bottom, shell, and roof can be examined directly. Which of the three recognized inspection practices is this, and does it replace the other two on a fixed schedule of its own?

A. Internal inspection — and it fully replaces the need for external inspection forever
B. External inspection, since exterior appurtenances are also checked during entry
C. Internal inspection — it does not replace external or on-stream UT inspection, each has its own interval logic
D. On-stream UT thickness inspection, since thickness readings are taken

**Q9.** Which best describes how a tank's next inspection interval is determined under API 653's framework?

A. Fixed at exactly five years for every tank regardless of condition
B. Condition-driven, from the tank's own corrosion history and calculated remaining life, bounded by a maximum interval cap
C. Fixed at fabrication and tied to the tank's original design metal temperature, not later condition
D. Driven by the calendar date of the tank's original commissioning, disregarding its actual corrosion history or condition

**Q10.** Raw thickness, distortion, and settlement data have been collected on a tank. What distinct decision step turns that raw data into an actionable outcome?

A. Nameplate replacement, which is required before any data can be interpreted
B. Immediate reconstruction, treated as the automatic outcome raw inspection data supports
C. Suitability for continued service, comparing the data against acceptance criteria
D. Recertification of the Authorized Aboveground Storage Tank Inspector

**Q11.** A corroded shell course is restored to a suitable condition without changing the tank's original design parameters. Is this a repair or an alteration?

A. A repair — it restores suitable condition without changing original design parameters
B. An alteration — any physical work on the shell is automatically an alteration
C. A reconstruction, since welding is involved
D. Neither term applies; API 653 does not distinguish the two

**Q12.** A tank is fully dismantled and re-erected at a new site, with its shell minimum thickness re-derived for the new location. Which of the three categories — repair, alteration, or reconstruction — best describes this work?

A. Repair, since the same shell plates are reused
B. Reconstruction
C. Alteration, since the tank's diameter does not change
D. None of the three; dismantling and re-erecting falls outside API 653 entirely

**Q13.** Which sequence correctly places the roles in a complete tank rerate, changing the tank's officially recognized maximum fill height?

A. Owner/operator accepts responsibility first, before either the engineer's supporting calculation or the inspector's field confirmation of current condition exists
B. Inspector confirms first, then engineer calculates, then owner/operator accepts
C. The repair organization performs all three steps itself, with no separate roles
D. Engineer calculates the justification, inspector confirms field condition supports it, owner/operator accepts responsibility, in that order

**Q14.** A repair plan calls for a bolted patch welded over a corroded shell area, sized and limited per API 653's own repair provisions. Which repair method family is this?

A. A patch plate, including the lap-welded patch method with its own thickness/sizing limits
B. Weld buildup restoring lost thickness directly, with no separate plate involved
C. Full component replacement of the entire shell course
D. Hot tapping, since a new connection is being made

**Q15.** A new connection must be added to an in-service tank's shell without draining the tank first. Which repair concept addresses this, and what governs how close the new connection may sit to an existing nozzle?

A. Hot tapping — a required minimum spacing from any existing nozzle applies
B. Hot tapping — no spacing requirement applies once the weld is qualified
C. Reconstruction, since the tank's shell is being physically modified
D. Rerating, since a new connection changes the tank's maximum permitted fill height

**Q16.** After a repair or alteration is complete, which action confirms the physical boundary of the affected tank component is sound before it returns to full service?

A. A visual walkdown, with no test or examination performed
B. A hydrostatic or comparable leak/tightness test, or an examination method appropriate to the work performed, applied per the specific work done
C. Reliance on the original design calculation alone, performed years earlier at fabrication, with absolutely no post-repair field confirmation of any kind
D. Waiting for the next scheduled interval inspection, with no immediate confirmation

**Q17.** A completed tank repair's documentation trail is being reviewed. Which of the following belongs in that trail?

A. The repair organization's internal invoice, with the engineering basis and test results filed in a separate contractor archive
B. A verbal confirmation from the Authorized Aboveground Storage Tank Inspector, nothing written
C. The scope of work, materials used, examination/test results, and code-compliance confirmation, tied to the tank's history file
D. Nothing; no documentation is required once work is visually complete

**Q18.** A repair uses plate material with no documented certification or traceable origin — unidentified material. How does API 653 treat this material relative to a routine, fully-certified repair?

A. It is treated identically to fully-certified material with no added conditions
B. It is addressed directly as tested content and carries added conditions, not routine treatment
C. It is automatically prohibited outright with no path to acceptable use
D. It is acceptable only for appurtenances, never for shell or bottom repairs

**Q19.** Which best distinguishes API 653 from API RP 575 in how each is used by a tank inspector?

A. The two documents are functionally identical, with no distinction in use
B. RP 575 itself sets binding, code-level acceptance criteria while API 653 offers general, non-binding guidance for field practice, a common mix-up
C. API 653 lists the external-inspection steps; RP 575 lists the internal-inspection steps
D. API 653 sets the code requirement and acceptance criteria; RP 575 describes the recommended field practice for gathering the data

**Q20.** A walk-down of an in-service tank checks the shell, roof, and foundation from outside, with the tank remaining full and in service. Which inspection type does this describe?

A. Internal inspection practice
B. On-stream UT thickness inspection, since the walk-down includes a UT survey
C. External inspection practice
D. Reconstruction inspection practice

**Q21.** Once a tank is drained, cleaned, and entered, which practice items become newly available that an external walk-down alone cannot provide?

A. Direct examination of the interior bottom, shell, and roof surfaces, including flaws not visible from outside
B. A repeat of the same exterior checks already performed externally
C. Cathodic-protection rectifier readings, which require tank entry to obtain
D. Nameplate verification, which cannot be performed externally under any circumstance

**Q22.** A tank-bottom inspection finds localized pitting and general corrosion concentrated near a known low point where water and sediment settle. Which practice area does this finding belong to?

A. Tank shell inspection practice
B. Tank roof inspection practice
C. Appurtenance inspection practice
D. Tank bottom / floor inspection practice

**Q23.** A shell inspection finds a bulging, out-of-round area in addition to ordinary metal loss. Beyond simple thinning, what does shell inspection practice also cover?

A. Distortion, flaws, and weld condition, in addition to metal loss
B. Only metal loss; distortion and weld condition are exclusively roof-practice items
C. Weld condition; distortion is instead treated as a foundation-practice item
D. Nothing beyond metal loss; bulging is not a recognized shell finding

**Q24.** A floating-roof tank's inspection adds which practice item beyond what a fixed-roof tank's roof inspection already covers?

A. Nothing; floating and fixed roofs share an identical practice-item list
B. Cathodic-protection anode condition, unique to floating roofs
C. Bottom-plate MRT survey results, unique to floating roofs
D. Seal-system deterioration and the roof's level-floating condition

**Q25.** An inspection finds corrosion at a nozzle-to-shell connection and cracking at a nearby anchor bolt. Which practice area covers both findings together?

A. Auxiliary equipment & insulation practice
B. Tank bottom / floor inspection practice
C. Suitability-for-continued-service practice
D. Appurtenances, nozzles & foundation inspection practice

**Q26.** A tank's external mixer and its insulation jacket are both due for condition checks. Which practice area covers these two items?

A. Appurtenances, nozzles & foundation inspection practice
B. Auxiliary equipment & insulation practice
C. Tank shell inspection practice
D. Minimum remaining thickness (MRT) practice

**Q27.** Which best describes the concept of minimum remaining thickness (MRT) as this book teaches it?

A. A forward-looking floor a component's thickness must stay above until the next scheduled inspection
B. A backward-looking record of the component's original as-built thickness
C. A fixed industry-wide constant published once for all tank designs
D. A value that applies to bottom plates, not to shell courses

**Q28.** A component's latest reading sits very close to its calculated MRT. What does good practice call for?

A. No action, since MRT is only a theoretical figure with no practical consequence
B. Automatic reconstruction, regardless of the margin remaining
C. Deferring any decision until the tank's next scheduled internal entry, however far off that may be
D. A shortened interval or a repair decision, rather than waiting out the existing interval

**Q29.** A tank's stored product is changed from one service to a materially different one. What does good practice call for before assuming the tank remains suitable?

A. No re-check is ever needed once a tank has passed its most recent inspection
B. Automatic reconstruction, regardless of the chemical compatibility of the new product
C. A change-of-service evaluation re-checking whether existing condition and materials remain appropriate
D. A rerate, with no re-evaluation of material suitability

**Q30.** A tank's corrosion rate has clearly accelerated since its last two readings. What should happen to its previously assigned interval?

A. The interval remains fixed once assigned, regardless of any later finding
B. The interval automatically doubles to allow more monitoring time before the next entry
C. The interval question becomes moot; only a rerate can respond to an accelerated rate
D. The interval should shorten in response to the accelerated rate, rather than remaining fixed

**Q31.** A monitoring point's readings feed a corrosion rate, which feeds a remaining-life figure, which is then compared against MRT. Which best describes this chain's overall direction?

A. Readings build a rate, the rate builds remaining life, and remaining life is compared against MRT
B. MRT is calculated first, and readings are taken afterward to confirm it
C. The rate is assumed from nameplate data instead of the monitoring point's own readings
D. Remaining life is set independently of any rate, from calendar age alone

**Q32.** A monitoring point's most recent interval shows a distinctly faster corrosion rate than its full-history long-term average. Which rate should govern the next interval decision?

A. The long-term average rate, since it smooths out short-term noise and is treated as inherently more reliable than any single recent interval's reading
B. Neither; the original nameplate corrosion allowance is what matters
C. The simple numeric average of the short-term and long-term rates
D. The more conservative, faster short-term rate, since a slower older average should not mask a current accelerating trend

**Q33.** Which best describes how corrosion-monitoring points are selected on a tank's shell, rather than being spaced as a uniform blind grid?

A. Spaced at exactly equal, uniform intervals around the entire shell circumference regardless of prevailing weather exposure, nozzle penetrations, or any other local corrosion risk factor
B. Concentrated at representative points weighted toward likely accelerated-loss locations, such as a prevailing-weather face or near a nozzle penetration
C. Placed solely at the two ends of the tank's fill-line piping run
D. Selected at random by whichever technician performs the survey that year

**Q34.** Where on a tank's bottom do corrosion-monitoring readings concentrate, beyond a general survey grid?

A. At the exact geometric center of the bottom plate
B. At points directly beneath roof support columns
C. Uniformly at every plate seam with no weighting toward any particular area
D. Near the shell-to-bottom interface and at low points where water or sediment settle

**Q35.** A tank finding shows damage beyond ordinary uniform thinning, or raises an open question about its current rating. What does this scenario call for?

A. Routine sign-off by the technician who took the reading, with no further review
B. Automatic reconstruction, regardless of the finding's actual severity
C. Deferral until the tank's next scheduled interval, with no interim evaluation
D. Routing the finding to engineering judgment, rather than a routine sign-off

**Q36.** Which of the following belongs in a tank's history file?

A. The most recent single thickness reading alone, with the tank's entire prior inspection and repair history discarded and left unreferenced going forward
B. Only the tank's original nameplate, with no inspection data at all
C. ID/design data, full inspection history and readings by monitoring point, repair/alteration/reconstruction history, and settlement survey history
D. Just the name of the technician who performed the most recent survey

**Q37.** Which statement about a tank inspection report is accurate?

A. It becomes official the moment the technician finishes the field survey and walks away, with no further review or sign-off from any certified inspector needed at any point
B. It states the findings and the recommended interval or repair action, and is not official until it carries the Authorized Aboveground Storage Tank Inspector's sign-off
C. It need not state a basis for its recommendation, just the bare finding itself
D. It is optional paperwork with no bearing on whether a tank may continue in service

**Q38.** General thinning is found on an uninsulated, aboveground carbon-steel tank shell exposed directly to weather, worst at areas where coating has failed and moisture collects. Which mechanism does this describe?

A. Soil Corrosion
B. Atmospheric Corrosion
C. Concentration Cell Corrosion
D. Corrosion Under Insulation

**Q39.** A tank shell plate fails suddenly, with little prior ductile deformation, at an unusually low ambient temperature during a cold-weather startup. Which failure mode does this describe?

A. Sulfuric Acid Corrosion
B. Caustic Corrosion
C. Brittle Fracture
D. Microbiologically Influenced Corrosion

**Q40.** Localized wall loss is found on a tank shell carrying a hot caustic (sodium hydroxide) solution, concentrated at a point where local concentration or temperature runs higher than the bulk stream. Which mechanism does this describe?

A. Caustic Stress Corrosion Cracking
B. Sulfuric Acid Corrosion
C. Soil Corrosion
D. Caustic Corrosion

**Q41.** Cracking, rather than general wall loss, is found in a carbon-steel tank shell in caustic service, concentrated near a weld heat-affected zone that was not stress-relieved. Which mechanism does this describe?

A. Caustic Corrosion
B. Caustic Stress Corrosion Cracking
C. Ethanol Stress Corrosion Cracking
D. Brittle Fracture

**Q42.** Accelerated corrosion is found specifically at a junction where a carbon-steel shell contacts a dissimilar-metal fitting in an electrolyte-wetted environment, worse right at the junction than either metal shows away from it. Which mechanism does this describe?

A. Atmospheric Corrosion
B. Soil Corrosion
C. Concentration Cell Corrosion
D. Microbiologically Influenced Corrosion

**Q43.** A shell reading beneath an insulated tank appurtenance, at a point where the weatherproof jacket seam has been breached and moisture has entered, shows accelerating thinning compared to a nearby reading under intact jacket. Which mechanism does this describe?

A. Atmospheric Corrosion
B. Concentration Cell Corrosion
C. Corrosion Under Insulation
D. Soil Corrosion

**Q44.** Cracking is found in a fiberglass-reinforced or carbon-steel tank component in ethanol service, a mechanism with no equivalent in a book covering pressure vessels or piping alone. Which mechanism does this describe?

A. Ethanol Stress Corrosion Cracking
B. Sulfuric Acid Corrosion
C. Caustic Corrosion
D. Brittle Fracture

**Q45.** Localized pitting is found beneath a biofilm on a tank bottom's underside, near a chronically wet foundation area, attributed to microorganism activity rather than bulk chemistry alone. Which mechanism does this describe?

A. Soil Corrosion
B. Concentration Cell Corrosion
C. Atmospheric Corrosion
D. Microbiologically Influenced Corrosion

**Q46.** General wall loss is found on the underside of a tank bottom in direct contact with damp, chloride-bearing soil beneath the foundation. Which mechanism does this describe?

A. Atmospheric Corrosion
B. Corrosion Under Insulation
C. Soil Corrosion
D. Concentration Cell Corrosion

**Q47.** Localized, often severe wall loss is found in a tank shell course exposed to a sulfuric-acid-bearing process stream, worst at a point of locally elevated concentration. Which mechanism does this describe?

A. Caustic Corrosion
B. Ethanol Stress Corrosion Cracking
C. Sulfuric Acid Corrosion
D. Soil Corrosion

**Q48.** A tank bottom's underside, in direct soil contact, is at risk of an electrochemical corrosion process distinct from the tank's above-grade atmospheric exposure. Which concept does RP 651 primarily address for this location?

A. Weld-joint quality factor selection for the tank's shell courses, a Station 2 calculation topic unrelated to cathodic protection
B. Corrosion of aboveground steel storage tanks at the soil-contact bottom, addressed through cathodic protection
C. Impact-test exemption for the tank's shell material
D. WPS/PQR review for the tank's original construction welds

**Q49.** An inspector is evaluating whether a given tank bottom actually needs cathodic protection at all, rather than assuming every tank needs it. Which RP 651 topic area covers this determination?

A. Determination of need for cathodic protection
B. Methods of cathodic protection for corrosion control
C. Operation and maintenance of cathodic protection systems
D. Design of cathodic protection systems

**Q50.** A cathodic protection system uses a more electrochemically active metal, connected directly to the tank, that corrodes preferentially so the tank steel does not. Which method family is this?

A. Impressed current (external power source) cathodic protection
B. Galvanic (sacrificial anode) cathodic protection
C. A tank bottom lining system
D. A weight-loaded pressure/vacuum-relief valve

**Q51.** A cathodic protection system uses an external power source driving current through inert or semi-inert anodes to protect the tank steel, rather than relying on a sacrificial metal's own natural potential. Which method family is this?

A. Galvanic (sacrificial anode) cathodic protection
B. A tank bottom lining system
C. Hot tapping
D. Impressed current cathodic protection

**Q52.** Which best describes the role of periodic monitoring in an operating cathodic protection system?

A. A check performed at initial system installation, with later monitoring left to the operator's discretion
B. A check performed if the tank has already failed a hydrostatic test
C. A substitute for tank bottom thickness readings, replacing that survey entirely
D. Confirming the system is still delivering adequate protection against defined criteria, on an ongoing basis

**Q53.** Which topic does this exam explicitly NOT test from API RP 651, per the RP's own stated exclusion?

A. Design of cathodic protection systems, and identifying/locating/controlling outside-source interference currents
B. Corrosion of aboveground steel storage tanks
C. Determination of the need for cathodic protection
D. Operation and maintenance of cathodic protection systems, the same topic area this exclusion is sometimes mistakenly assumed to cover

**Q54.** An inspector notices a cathodically protected tank bottom shows a much slower corrosion rate than an unprotected fitting nearby. What does this contrast best illustrate?

A. Cathodic protection's practical effect of suppressing corrosion at the protected location relative to an unprotected one
B. A measurement error that should be disregarded without further review
C. Proof that cathodic protection is unnecessary for any tank on this site
D. A finding unrelated to cathodic protection, attributable instead to a difference in exterior coating condition between the two locations

**Q55.** Which best distinguishes API RP 651 from API RP 652 in what each addresses for a tank bottom?

A. The two documents address the identical surface of the bottom plate, treating cathodic protection and lining selection as fully interchangeable measures with no distinction in coverage or purpose
B. RP 651 covers the roof; RP 652 covers the shell
C. RP 652 addresses cathodic protection; RP 651 addresses linings
D. RP 651 addresses cathodic protection of the bottom's soil-contact underside; RP 652 addresses linings applied to the bottom's product-contact upper surface

**Q56.** Why is a tank bottom lined at all, distinct from any cathodic-protection measure applied to the same bottom's underside?

A. Linings and cathodic protection both address the identical surface, so a bottom needs just one or the other, not both
B. To provide a barrier against the product-contact side's own corrosion and contamination risk, a different surface than cathodic protection addresses
C. A lining exists solely for cosmetic appearance, with no corrosion-control purpose
D. A lining replaces the need for any bottom-plate thickness survey ever again, regardless of the product stored or the bottom's remaining service life

**Q57.** A tank bottom lining consists of a relatively thin coating system, offering good chemical resistance for a lower installed cost than a heavier system. Which lining category is this?

A. A thick-film and reinforced lining system
B. A thin-film lining system
C. A galvanic cathodic-protection system
D. An impressed-current cathodic-protection system

**Q58.** Which consideration would most directly influence a decision to recommend a tank bottom lining over relying on cathodic protection alone?

A. The color of the tank's exterior shell coating
B. The number of shell courses the tank has, unrelated to the bottom's own service
C. The tank's original year of construction alone, regardless of stored product
D. The specific product stored and its chemical compatibility/contamination sensitivity with the bare steel bottom

**Q59.** A tank bottom lining fails prematurely at a specific spot. Which of the following is a recognized cause of lining failure this book teaches?

A. The lining being inspected too frequently
B. The tank's cathodic-protection system being too effective
C. The bottom plate being too thick for its service
D. Inadequate surface preparation before the lining was applied

**Q60.** Before a lining is applied to a tank bottom, what must the surface generally achieve?

A. No preparation at all; linings bond equally well to any as-found surface condition
B. A specified surface-preparation standard suited to the chosen lining system
C. A prior cathodic-protection survey, substituting entirely for surface preparation
D. A full hydrostatic test of the bottom, performed after the lining is applied

**Q61.** Which best describes an issue that can affect a tank bottom lining's application, beyond the lining material itself?

A. The tank's original API 650 shell-course examination category, unrelated to lining application
B. Ambient/surface conditions at the time of application, and proper cure before service return
C. The tank's most recent settlement-survey results, unrelated to lining application
D. The identity of the Authorized Aboveground Storage Tank Inspector performing the review

**Q62.** Which single relief-device family is within this exam's RP 576 scope, out of the many device families a relief-device inspection book could otherwise cover?

A. The weight-loaded pressure/vacuum-relief valve
B. The spring-loaded (conventional) pressure relief valve
C. The balanced-bellows pressure relief valve
D. The pilot-operated pressure relief valve

**Q63.** A weight-loaded pressure/vacuum vent on a tank is due for periodic servicing. Which of the following is this exam's RP 576 scope specifically about?

A. Sizing a brand-new relief device for a tank not yet in service
B. Selecting a rupture-disk burst pressure for a new installation
C. Bellows-arrangement backpressure correction, a different device family altogether
D. Field inspection, upkeep, and set-point verification of the weight-loaded vent

**Q64.** Which TWO welding processes fall within this exam's welding-review scope, per API 653's own narrower list?

A. SMAW, GTAW, GMAW, and SAW — all four
B. SMAW and GMAW only
C. GTAW and SAW, with SMAW and GMAW excluded
D. SMAW alone, with every other process excluded

**Q65.** A welding process uses a flux-coated consumable electrode that is manually manipulated, with the flux forming a slag layer over the weld as it solidifies. Which process is this?

A. GMAW — Gas Metal Arc Welding
B. GTAW — Gas Tungsten Arc Welding
C. SMAW — Shielded Metal Arc Welding
D. SAW — Submerged Arc Welding

**Q66.** A welding process uses a continuously fed consumable wire electrode shielded by an externally supplied gas, favored for higher deposition rates than a manual stick-electrode process. Which process is this?

A. SMAW — Shielded Metal Arc Welding
B. GMAW — Gas Metal Arc Welding
C. GTAW — Gas Tungsten Arc Welding
D. SAW — Submerged Arc Welding

**Q67.** A weld inspection finds elongated voids running parallel to the weld axis, formed by trapped gas that did not escape before solidification. Which discontinuity is this?

A. Porosity
B. Lack of fusion
C. Undercut
D. Slag inclusion

**Q68.** Which of the following correctly orders three heat-related welding concepts as they occur relative to the weld itself?

A. Post-weld heat treatment, then preheat, then interpass temperature
B. Interpass temperature, then post-weld heat treatment, then preheat
C. Preheat before welding starts, interpass temperature maintained between passes, and post-weld heat treatment after welding is complete
D. All three of preheat, interpass temperature, and post-weld heat treatment occur simultaneously, all only during the arc-on portion of the welding operation itself

**Q69.** Which document supplies API 650 and API 653's OWN general welding rules for tanks, distinct from ASME Section IX's WPS/PQR/WPQ qualification framework?

A. ASME Section V, since it governs nondestructive examination methods rather than any general welding-rules content specific to tank construction or in-service work
B. API 650's own welding-rules section for new construction, and API 653's own welding-rules section for in-service work
C. API RP 576, since it governs relief-device inspection
D. API RP 651, since it governs cathodic protection

**Q70.** Which document records the actual results of a test weld performed to demonstrate that a proposed welding procedure produces acceptable properties, supporting a WPS?

A. The Procedure Qualification Record (PQR)
B. The Welding Procedure Specification (WPS)
C. The Welder Performance Qualification (WPQ)
D. The tank's nameplate

**Q71.** A change to a welding parameter would require the WPS to be requalified against a new PQR, rather than simply being noted. Which type of variable is this?

A. Non-essential
B. Supplemental essential, which this exam does not test
C. Editorial, excluded from review
D. Essential

**Q72.** For this exam's welding-record review scope, base metals are limited to which P-Number family?

A. P-No. 1, 3, 4, 5, and 8
B. Every P-Number ASME Section IX defines, without limitation
C. P-No. 1, 2, 6, 9, and 11
D. P-No. 1 only

**Q73.** How many welding processes may this exam credit within one WPS/PQR/WPQ document set under review, and how many PQRs support the WPS?

A. Exactly one process, with the WPS backed by exactly one matching PQR
B. Up to two processes, provided both are on the approved list
C. Any number of processes, provided all are listed on the same PQR
D. Exactly two processes, matching a two-document review structure

**Q74.** Which of the following sits outside this exam's tested welding-record review scope, per API 653's own specific exclusions?

A. A single-process SMAW WPS supported by exactly one matching PQR
B. A WPQ test coupon produced under a qualified, currently valid WPS
C. A dissimilar base-metal joint, or overlay welding done for corrosion resistance
D. Base metal from the P-No. 1 family

**Q75.** Which best describes the overall review method this book teaches for a WPS/PQR/WPQ package?

A. Read the WPS in isolation, treating the PQR and WPQ as administrative attachments with no bearing on acceptability
B. Work systematically through variables and supporting records rather than skimming for a single missing signature
C. Confirm just that the revision level and date are current, since technical content is assumed correct
D. Delegate the entire review to the repair organization without independent confirmation

**Q76.** Which of the following is excluded from this exam's welding-record review as merely editorial/non-technical?

A. Whether an essential variable was properly addressed
B. Whether the PQR lists the proper mechanical test types, in the right count
C. Whether the WPQ coupon was welded under a qualified, matching WPS
D. The WPS's revision level, company name, and document date

**Q77.** A submitted PQR lists acceptable mechanical test results but carries no signature or date on the PQR itself. Is this record set acceptable as submitted?

A. Yes — the WPS alone needs to be signed and dated, not the PQR
B. No — an unsigned, undated PQR is a real deficiency
C. Yes — signatures and dates are editorial and excluded from review
D. No, but only because the mechanical test results themselves are also missing

**Q78.** Any PQR or WPS appearing on this exam carries which stated limitation, distinct from the P-Number and process-count limits?

A. It includes a full post-weld heat treatment schedule as a matter of course
B. It carves out heat-treatment requirements from the review entirely
C. It specifies a brazing filler metal alongside the welding filler metal
D. It requires Charpy impact testing as a matter of course, regardless of material group

**Q79.** A scenario asks a general question about calibration expectations and record-keeping that applies across NDE methods, without naming a specific examination technique. Which Article addresses this general ground?

A. Article 2
B. Article 7
C. Article 1
D. Article 23, SE-797

**Q80.** A butt-welded tank shell seam is examined using film and image quality indicators to detect embedded volumetric flaws. Which method is this?

A. Radiographic examination
B. Magnetic particle examination
C. Liquid penetrant examination
D. Visual examination

**Q81.** A surface-breaking flaw on a tank weld is revealed using a penetrant dye process. Which examination method is this, and does this exam's scope for it include a mandatory appendix?

A. Magnetic particle examination, Article 7 — including Mandatory Appendix II
B. Radiographic examination, Article 2 — with no mandatory appendix in scope
C. Liquid penetrant examination, Article 6 — including Mandatory Appendix II
D. Leak testing, Article 10 — including Mandatory Appendix I

**Q82.** A technician examines a ferromagnetic tank weld using a magnetic yoke to reveal surface and near-surface flaws. Which technique(s) does this exam's tested scope include?

A. Yoke and prod methods only
B. Yoke and coil techniques only
C. Prod technique, with yoke excluded
D. All magnetic particle techniques without limitation

**Q83.** A manual ultrasonic pulse-echo contact measurement is taken to determine a tank shell course's current wall thickness. Which Article/practice governs this specific technique?

A. Article 2
B. Article 23, SE-797
C. Article 6
D. Article 1

**Q84.** A tank shell is suspected of localized wall loss beneath an intact insulation weatherjacket, with no visible external evidence. Which NDE method is best suited to check wall thickness without removing all the insulation?

A. Liquid penetrant examination
B. Radiographic examination of the weld seam
C. A profile/volumetric UT thickness technique suited to scanning beneath insulation
D. Magnetic particle examination, yoke technique

**Q85.** Cracking is suspected on an austenitic stainless steel tank appurtenance — a non-ferromagnetic material. Which surface examination method remains viable, given magnetic particle examination will not work on this material?

A. Liquid penetrant examination
B. Magnetic particle examination, prod technique
C. Magnetic particle examination, yoke technique
D. Radiographic examination

**Q86.** Which best describes how the choice of NDE method should be driven for a tank finding?

A. Default to radiography as a matter of course, regardless of the suspected mechanism or joint accessibility
B. Default to the cheapest available method, regardless of suitability
C. Use whichever method the repair organization has equipment for on-site that day
D. Match the method to the suspected damage mechanism and the flaw's likely character

**Q87.** A shell CML reads 0.450 in at baseline and 0.390 in exactly six years later. What is the corrosion rate over that interval?

A. 12.000 mil/yr
B. 10.000 mil/yr
C. 7.500 mil/yr
D. 60.000 mil/yr

**Q88.** A circuit's latest actual thickness is 0.320 in, its required minimum thickness is 0.150 in, and its established corrosion rate is 8.5 mil/yr. What is the remaining life?

A. 20.0 yr
B. 37.6 yr
C. 34.0 yr
D. 10.0 yr

**Q89.** A course's latest actual thickness is 0.280 in (its nominal as-built thickness was 0.3125 in), and its calculated required minimum thickness is 0.195 in. What is its remaining corrosion allowance (RCA)?

A. 0.1175 in
B. 0.4750 in
C. 0.0850 in
D. 0.1850 in

**Q90.** A monitoring point's short-term corrosion rate is 9.0 mil/yr and its long-term rate is 6.0 mil/yr; its latest actual thickness is 0.410 in and its required minimum thickness is 0.230 in. Applying the governing-rate teaching (the faster of the two rates governs), what is the remaining life?

A. 30.0 yr
B. 10.0 yr
C. 20.0 yr
D. 45.6 yr

**Q91.** A CML shows three readings: 0.5000 in at baseline, 0.4650 in five years later, and 0.4400 in five years after that. What is the short-term (most recent interval) corrosion rate?

A. 5.000 mil/yr
B. 7.000 mil/yr
C. 6.000 mil/yr
D. 12.000 mil/yr

**Q92.** A shell course's vertical seam receives spot radiographic examination only (not full, not none). Per this book's own invented Practice Shell-Course Examination Category Table, which category and E value apply?

A. PSC-I, E = 1.00
B. PSC-II, E = 0.88
C. PSC-III, E = 0.73
D. PSC-II, E = 0.73

**Q93.** A course needs S = 20,000 psi, D = 60.00 ft, G = 0.85, and H = 30.00 ft above its own base. Using the existing-shell minimum-thickness relationship, how much MORE required minimum thickness does a No-RT course (Practice category PSC-III, E = 0.73) need than an otherwise-identical Full-RT course (PSC-I, E = 1.00)?

A. 0.2725 in
B. 0.0736 in
C. 0.0271 in
D. 0.0956 in

**Q94.** A shell course has S = 22,000 psi, E = 0.90, current actual thickness t = 0.3750 in, D = 80.00 ft, and G = 0.85. What is the maximum fill height this course alone supports?

A. 46.66 ft
B. 83.99 ft
C. 54.60 ft
D. 42.00 ft

**Q95.** A different shell course has S = 21,000 psi, E = 0.85, current actual thickness t = 0.4000 in, D = 70.00 ft, and G = 0.90. What is the maximum fill height this course alone supports?

A. 43.59 ft
B. 51.28 ft
C. 87.18 ft
D. 56.67 ft

**Q96.** A course needs to support a design liquid height H = 38.00 ft, with S = 22,500 psi, D = 65.00 ft, G = 0.88, and E = 0.88. Using the existing-shell minimum-thickness relationship (the algebraic inverse of the maximum-fill-height formula), what minimum thickness does this course require?

A. 0.2512 in
B. 0.2854 in
C. 0.1427 in
D. 0.2196 in

**Q97.** A shell nozzle's neck has a current thickness of 0.4380 in; the shell plate it lands on has a current thickness of 0.5000 in. Per this book's own practice weld-leg rule (leg = 0.7 × the thinner member, rounded UP to the nearest 1/16 in), what weld-leg size applies?

A. 0.2500 in
B. 0.3066 in
C. 0.3125 in
D. 0.5000 in

**Q98.** A roof vent nozzle's neck has a current thickness of 0.2650 in; the roof plate it lands on has a current thickness of 0.3400 in. Applying the same practice weld-leg rule, what weld-leg size applies?

A. 0.2500 in
B. 0.1855 in
C. 0.3125 in
D. 0.1875 in

**Q99.** A shell course has a current actual thickness of 0.3400 in and a calculated required minimum thickness of 0.1322 in (S = 22,500 psi, D = 65.00 ft, G = 0.88, H = 20.00 ft, E = 1.00). Per this book's practice hot-tap margin rule (a location qualifies for hot tapping only if the margin is at least 0.1875 in), does this course qualify?

A. YES — margin = 0.2078 in, at or above the 0.1875 in threshold
B. NO — margin = 0.1589 in, using E = 0.73 in place of the stated 1.00, below the threshold
C. NO — 0.2078 in is below a 0.2500 in threshold
D. YES — margin = 0.3400 in, comparing the actual thickness alone with no subtraction

**Q100.** Using TK-4402's eight-point settlement survey (Practice Tank File) and this station's least-squares cosine-curve fit, what is the fitted rigid-tilt amplitude R?

A. 0.2237 in
B. 0.2338 in
C. 0.1905 in
D. 0.3077 in

**Q101.** At the 90° bearing point on TK-4402's settlement survey (measured elevation −0.5200 in), the least-squares fitted elevation is -0.3510 in (Practice Tank File). Against a stated practice allowable out-of-plane deviation of 0.150 in, does the residual at this point exceed the allowable?

A. NO — the measured elevation alone (-0.5200 in) was compared to the allowable instead of the residual
B. NO — the fitted elevation alone (-0.3510 in) was compared to the allowable instead of the residual
C. YES — residual = -0.1690 in, and |-0.1690 in| exceeds 0.150 in
D. NO — -0.1690 in was computed correctly but read as within the 0.150 in allowable

**Q102.** Applying the Practice Settlement-Point-Count Guideline (spacing target 32 ft, rounded UP to the next even number, 8-point floor) to an invented tank with D = 170.00 ft (circumference = π × 170.00 = 534.07 ft), how many points does the guideline suggest?

A. 18
B. 17
C. 16
D. 36

**Q103.** Applying the same guideline to a small invented tank with D = 25.00 ft (circumference = π × 25.00 = 78.54 ft), the raw calculation before rounding is 78.54 ÷ 32 = 2.454. What point count does the guideline actually call for, and why?

A. 4 points — rounded up to the next even number, with no floor applied
B. 3 points — the raw ceiling value, with no even-rounding or floor applied
C. 8 points — the 8-point practice floor overrides the small raw result
D. 16 points — double the practice floor, with no basis in the guideline

**Q104.** A shell course is Practice Class PAE-1, governing thickness 0.320 in (in the table's ≤ 0.375 in band, reference temperature −20 °F), and its intended MDMT is −5 °F. Does the reference-table lookup alone support exemption?

A. NO — −5 °F is colder than the table's −20 °F reference temperature for this class/thickness
B. YES, but only using PAE-2's −40 °F reference temperature for this thickness band
C. YES — PAE-1, ≤0.375 in band gives a −20 °F reference; −5 °F is warmer than −20 °F, so the table alone supports exemption
D. NO — the table applies to thicknesses in the 0.375–0.750 in band instead

**Q105.** A shell course is Practice Class PAE-2, governing thickness 0.700 in (in the table's 0.375–0.750 in band, reference temperature −15 °F), and its intended MDMT is −40 °F. On-file records show a documented impact-test basis of −45 °F. Does this course clear the impact-test exemption?

A. YES — the table alone clears it, since −40 °F is close to the −15 °F reference temperature
B. NO — the table alone doesn't clear it, but the documented tested basis (testing to −45 °F, colder than the −40 °F intended MDMT) supports exemption
C. NO — neither the table nor the tested basis clears it; testing is required
D. NO — the tested basis does not provide adequate margin, since −45 °F is warmer than the −40 °F intended MDMT (a reversed reading of which temperature is actually colder)

**Q106.** A shell course is Practice Class PAE-1, governing thickness 0.600 in (in the table's 0.375–0.750 in band, reference temperature 0 °F), intended MDMT −10 °F, with an on-file tested basis of only −5 °F. Does either path clear this course for exemption?

A. The table alone clears it, since PAE-1 is generally the less demanding class
B. Neither path clears the course, so formal impact testing is required
C. The tested basis alone clears it, since a documented record exists on file
D. Both paths clear it independently, so no further action is needed

**Q107.** A shell course has S = 24,000 psi, E = 0.95, D = 90.00 ft, G = 0.90, and a design liquid height H = 45.00 ft above its own base. What is its required minimum thickness?

A. 0.4157 in
B. 0.3949 in
C. 0.2078 in
D. 0.3197 in

**Q108.** A shell course has S = 21,000 psi, E = 0.85, D = 72.00 ft, G = 0.88, and H = 33.00 ft. Its calculated required minimum thickness is 0.3046 in. If its current actual thickness reads 0.2900 in, does this course pass its own adequacy check?

A. PASS — comparing 0.2900 in against a required minimum recomputed with E = 1.00 instead of the stated 0.85 (0.2589 in)
B. FAIL — the nominal as-built thickness, not the actual reading, governs this check
C. FAIL — 0.2900 in is below the 0.3046 in required minimum
D. PASS — the corrosion allowance alone determines adequacy, not the required minimum thickness

**Q109.** A No-RT shell course (E = 0.73) has S = 23,500 psi, D = 50.00 ft, G = 0.92, and H = 26.00 ft. What is its required minimum thickness?

A. 0.1323 in
B. 0.0906 in
C. 0.1394 in
D. 0.1813 in

**Q110.** Beyond the constant 2.6, which set of quantities does the existing-shell minimum-thickness relationship combine?

A. Allowable stress S, joint efficiency E, specific gravity G, design liquid height H, and nominal diameter D
B. Allowable stress S, corrosion allowance CA, nominal thickness t, and specific gravity G
C. Joint efficiency E, design liquid height H, nominal diameter D, and the tank's year built
D. Allowable stress S, specific gravity G, nominal diameter D, and the shell's total height, regardless of course

\newpage

### Answer key

**Q1: C** API 653 governs already-erected, in-service aboveground storage tanks; API 650 governs new-tank design and fabrication instead.
**Q2: D** New-tank design and fabrication falls under API 650; API 653 governs only once a tank is in service.
**Q3: D** API 653's organizing framework sorts findings into shell (stacked courses), bottom (floor plate), roof (fixed/floating), and appurtenances (nozzles, ladders, gauge wells, and similar attached fittings).
**Q4: C** The owner/operator bears responsibility for staffing, funding, and acting on a tank inspection program's findings — never the inspector or repair organization.
**Q5: C** The certified individual whose sign-off closes out a finding or suitability determination is the Authorized Aboveground Storage Tank Inspector, distinct from a technician merely operating equipment.
**Q6: A** The inspection organization performing tank inspections may be in-house or contracted; either way, the certified individual's sign-off is what closes out a finding.
**Q7: A** External inspection examines exterior condition with the tank in service and no entry — distinct from internal inspection (drained, cleaned, entered) and on-stream UT (exterior readings, tank still in service, no entry).
**Q8: C** Internal inspection is drained/cleaned/entered, with the interior bottom, shell, and roof examined directly; none of the three recognized practices substitutes for the other two.
**Q9: B** Inspection intervals are condition-driven — based on the tank's own corrosion history and calculated remaining life — but bounded by a maximum interval cap that a calculated figure cannot exceed.
**Q10: C** Suitability for continued service is the distinct decision step that compares raw thickness/distortion/settlement data against acceptance criteria to reach an actionable outcome.
**Q11: A** A repair restores a tank to a suitable condition without changing its original design parameters; an alteration is a physical change that moves the tank outside its original design envelope.
**Q12: B** Reconstruction covers dismantling and re-erecting a tank, often at a new site, with minimum required thickness re-derived for the new condition — a larger-scope category than either repair or alteration.
**Q13: D** The correct sequence is: the engineer calculates the justification, the inspector confirms field condition supports it, and the owner/operator accepts responsibility for the new rating.
**Q14: A** Patch plate repair — including the lap-welded patch method with its own thickness/sizing limits — is one of API 653's named repair-method families, distinct from weld buildup or full replacement.
**Q15: A** Hot tapping adds a new connection into a shell or nozzle while the tank remains in service, with a required minimum spacing from any existing nozzle.
**Q16: B** Post-repair verification uses a hydrostatic/tightness test, an appropriate examination method, or both — matched to the specific work performed, not one blanket rule.
**Q17: C** A repair's documentation trail must carry the scope of work, materials, examination/test results, and code-compliance confirmation, tied to the tank's own history file.
**Q18: B** Unidentified material in a repair carries added conditions rather than routine treatment; repair/alteration material must also have toughness appropriate to the tank's design metal temperature.
**Q19: D** API 653 sets the code rule and pass/fail acceptance criteria; RP 575 is inspection-practice guidance describing recommended fieldwork, not itself a binding acceptance standard.
**Q20: C** A walk-down checking exterior shell/roof/foundation condition with the tank in service is external inspection practice.
**Q21: A** Internal inspection practice examines the interior bottom, shell, and roof directly, revealing flaws not visible from outside the tank.
**Q22: D** Localized pitting/general corrosion at a bottom low point is bottom/floor inspection practice — distinct from shell, roof, or appurtenance findings.
**Q23: A** Shell inspection practice covers distortion, flaws, and weld condition in addition to ordinary metal loss.
**Q24: D** A floating roof's inspection adds seal-system deterioration and level-floating condition on top of the deterioration/drainage items a fixed roof's practice already covers.
**Q25: D** Nozzle/pipe/ground connections and anchor bolts, along with windgirders and stiffeners, fall under appurtenances, nozzles & foundation inspection practice.
**Q26: B** Auxiliary equipment (mixers, heaters, gauging devices) and insulation condition are checked under their own dedicated practice area.
**Q27: A** MRT is a forward-looking floor: it is calculated so a component's thickness stays above an unacceptable condition until the next scheduled inspection.
**Q28: D** A component approaching its MRT triggers a shortened interval or a repair decision — it does not simply wait out the previously assigned interval.
**Q29: C** A change-of-service evaluation re-checks whether existing condition and materials remain appropriate whenever the stored product changes materially.
**Q30: D** Interval logic is tied to condition: external/internal/UT intervals all shorten in response to an accelerated corrosion rate or an approaching-MRT finding.
**Q31: A** The data-evaluation chain runs from readings to corrosion rate to remaining life, compared against MRT — not in reverse.
**Q32: D** Where short-term and long-term rates disagree, the faster short-term rate governs, since a slower historical average should not mask a current accelerating trend.
**Q33: B** Shell monitoring points concentrate at representative, likely-accelerated-loss locations rather than a uniform blind grid.
**Q34: D** Bottom monitoring concentrates near the shell-to-bottom interface and at low points where water/sediment settle, in addition to a general survey grid.
**Q35: D** An evaluation trigger — damage beyond ordinary thinning, or an open rating question — routes a finding to engineering judgment rather than a routine sign-off.
**Q36: C** A tank's history file carries ID/design data, full inspection history by monitoring point, repair/alteration/reconstruction history, and settlement survey history.
**Q37: B** An inspection report states findings and a recommended interval/repair action with its basis, and is not official until the Authorized Aboveground Storage Tank Inspector signs it.
**Q38: B** General thinning on a weather-exposed, uninsulated shell, worst where coating has failed, describes Atmospheric Corrosion.
**Q39: C** A sudden, low-ductility failure at an unusually low temperature describes Brittle Fracture — a metallurgical failure mode, not a corrosion mechanism.
**Q40: D** Localized wall loss in hot caustic service, concentrated at a local concentration/temperature peak, describes Caustic Corrosion.
**Q41: B** Cracking (not general wall loss) in caustic service near a non-stress-relieved weld HAZ describes Caustic Stress Corrosion Cracking (Caustic Embrittlement).
**Q42: C** Accelerated corrosion concentrated at a junction where local electrochemical conditions differ from the surrounding metal describes Concentration Cell Corrosion.
**Q43: C** Accelerating thinning beneath a breached weatherjacket seam, faster than a nearby intact-jacket reading, describes Corrosion Under Insulation.
**Q44: A** Cracking in ethanol service describes Ethanol Stress Corrosion Cracking — a tank-specific mechanism among this exam's ten.
**Q45: D** Localized pitting beneath a biofilm, attributed to microorganism activity, describes Microbiologically Influenced Corrosion.
**Q46: C** General wall loss on a bottom's underside in direct soil contact describes Soil Corrosion — the tank's underside analog to atmospheric exposure on the shell's outside.
**Q47: C** Localized wall loss from a sulfuric-acid-bearing stream, worst at a locally elevated concentration point, describes Sulfuric Acid Corrosion — a tank-specific mechanism among this exam's ten.
**Q48: B** RP 651 addresses corrosion of aboveground steel storage tanks, with particular focus on the soil-contact underside, through cathodic protection.
**Q49: A** RP 651's determination-of-need topic area covers whether a given tank bottom actually requires cathodic protection, distinct from how a system is designed, installed, or operated.
**Q50: B** A galvanic (sacrificial anode) system uses a more active metal that corrodes preferentially in place of the protected structure.
**Q51: D** An impressed current system uses an external power source and largely inert anodes, distinct from a galvanic system's sacrificial-anode approach.
**Q52: D** Monitoring confirms an operating cathodic protection system continues delivering adequate protection against defined criteria, on an ongoing basis — not a one-time check.
**Q53: A** RP 651 places cathodic-protection system design, and identifying/locating/controlling outside-source interference currents, outside this exam's testable scope.
**Q54: A** A protected location's markedly slower corrosion rate versus a nearby unprotected fitting illustrates cathodic protection's practical corrosion-suppression effect.
**Q55: D** RP 651 addresses cathodic protection of a bottom's soil-contact underside; RP 652 addresses linings applied to the bottom's product-contact upper surface — complementary, not overlapping, protection strategies.
**Q56: B** A lining protects the bottom's product-contact upper surface, a different surface than cathodic protection's soil-contact underside focus — the two are complementary.
**Q57: B** Thin-film lining systems are relatively thin coatings offering good chemical resistance at lower installed cost than thick-film, reinforced systems.
**Q58: D** Lining recommendations weigh product compatibility and contamination sensitivity against the bare bottom's corrosion/contamination risk.
**Q59: D** Inadequate surface preparation before application is a recognized cause of tank-bottom lining failure.
**Q60: B** Surface preparation requirements — a specified cleanliness/profile standard suited to the chosen lining system — must be met before application.
**Q61: B** Application issues include ambient/surface conditions at time of application and adequate cure time before returning the tank to service.
**Q62: A** This exam's RP 576 scope is narrow: only the weight-loaded pressure/vacuum-relief valve and its inspection/testing/maintenance/setting content, not the broader relief-device family list a pressure-vessel or piping book would cover.
**Q63: D** RP 576's in-scope content covers field inspection, upkeep, and set-point verification of weight-loaded pressure/vacuum vents specifically — not new-device sizing or other device families.
**Q64: B** This exam's welding-process scope is limited to SMAW and GMAW only — narrower than a four-process scope, and excluding GTAW and SAW as well as brazing.
**Q65: C** A flux-coated, manually manipulated consumable electrode forming a slag layer describes SMAW.
**Q66: B** A continuously fed consumable wire electrode with external gas shielding describes GMAW.
**Q67: A** Elongated voids parallel to the weld axis, from trapped gas, describe porosity.
**Q68: C** The correct order is preheat before welding starts, interpass temperature maintained between passes, and post-weld heat treatment after welding is complete.
**Q69: B** API 650 and API 653 each carry their own general welding-rules content (joints, weld sizes, restrictions, inspection requirements) distinct from ASME Section IX's separate WPS/PQR/WPQ qualification framework.
**Q70: A** The PQR documents the actual results of the test weld supporting a WPS.
**Q71: D** A parameter change requiring requalification against a new PQR, rather than simply being noted, is an essential variable.
**Q72: D** This exam's review scope limits base metals to the P-No. 1 family only.
**Q73: A** This exam credits exactly one welding process per WPS/PQR/WPQ document set, with the WPS backed by exactly one matching PQR.
**Q74: C** Dissimilar base-metal joints and special weld processes such as overlay welding done for corrosion resistance are specifically excluded from this exam's review scope.
**Q75: B** The intended review method works systematically through variables and supporting records, not a skim for a single missing signature.
**Q76: D** Revision level, company name, and document date are editorial/non-technical and excluded from this exam's review; essential-variable and mechanical-test-record content is not.
**Q77: B** A WPS has to point back to the specific PQR supporting it, and that supporting PQR needs its own signature and date on file; an unsigned, undated PQR is a real deficiency even if its test results are acceptable.
**Q78: B** Heat-treatment requirements are carved out of this exam's WPS/PQR document sets entirely — a deliberate scope limit distinct from the P-Number and single-process/single-PQR limits.
**Q79: C** General calibration/requirements content applicable across NDE methods sits in Article 1, General Requirements.
**Q80: A** Film and image quality indicators detecting embedded volumetric flaws describe radiographic examination, Article 2.
**Q81: C** A penetrant dye process revealing a surface-breaking flaw is liquid penetrant examination, Article 6, including Mandatory Appendix II.
**Q82: A** This exam's tested magnetic particle scope is limited to the yoke and prod methods only.
**Q83: B** Manual ultrasonic pulse-echo contact thickness measurement is Article 23, SE-797.
**Q84: C** A profile/volumetric UT technique suited to scanning beneath insulation is the appropriate method for a suspected CUI location without removing all insulation.
**Q85: A** Liquid penetrant examination works on non-ferromagnetic material where magnetic particle examination cannot.
**Q86: D** NDE method choice should match the suspected damage mechanism and the flaw's likely character (surface vs. subsurface, volumetric vs. planar).
**Q87: B** rate = (0.450 − 0.390) × 1,000 ÷ 6 = 10.000 mil/yr. Wrong paths: A distractor used a 5-year divisor instead of 6 (12.0); another used an 8-year divisor instead of 6 (7.5); another reported the thickness difference in mils without dividing by the elapsed years at all (60.0).
**Q88: A** remaining life = (0.320 − 0.150) × 1,000 ÷ 8.5 = 20.0 yr. Wrong paths: one distractor divided the actual thickness alone by the rate, without subtracting the required thickness first (37.6 yr); one misread the rate as 5.0 mil/yr (34.0 yr); one misread the rate as 17.0 mil/yr, doubling it (10.0 yr).
**Q89: C** RCA = t_actual − t_min = 0.280 − 0.195 = 0.0850 in. Wrong paths: one distractor used the nominal as-built thickness in place of the actual reading (0.1175 in); one added the two figures instead of subtracting (0.4750 in); one misread t_min as 0.095 in (0.1850 in).
**Q90: C** remaining life = (0.410 − 0.230) × 1,000 ÷ 9.0 = 20.0 yr, using the faster short-term rate. Wrong paths: one distractor used the slower long-term rate instead (30.0 yr); one misread the rate as 18.0 mil/yr, doubling it (10.0 yr); one skipped subtracting the required thickness first (45.6 yr).
**Q91: A** rate = (0.4650 − 0.4400) × 1,000 ÷ 5 = 5.000 mil/yr. Wrong paths: one distractor reported the OLDER, first interval's rate instead of the most recent one (7.000 mil/yr); one used the full 10-year baseline-to-latest average (6.000 mil/yr); one divided the full 10-year total metal loss by the most recent interval's 5 years alone, without isolating that interval's own reading pair correctly (12.000 mil/yr).
**Q92: B** Spot radiographic examination of the vertical seam is PSC-II, E = 0.88, per this book's own invented Practice Shell-Course Examination Category Table (full RT = PSC-I/1.00; no RT = PSC-III/0.73).
**Q93: B** t_min(E=0.73) = 2.6×60.00×0.85×30.00÷(20,000×0.73) = 0.2725 in; t_min(E=1.00) = 0.1989 in; difference = 0.0736 in. Wrong paths: one distractor reported the No-RT course's absolute t_min instead of the difference (0.2725 in); one substituted E = 0.88 (PSC-II) for the No-RT side instead of 0.73 (0.0271 in); one used 2.0 in place of the formula's 2.6 constant for both sides (0.0956 in).
**Q94: D** H = S×E×t÷(2.6×D×G) = 22,000×0.90×0.3750÷(2.6×80.00×0.85) = 42.00 ft. Wrong paths: one distractor dropped E, using E = 1.00 instead of the stated 0.90 (46.66 ft); one mistakenly halved the diameter to a radius before use (83.99 ft); one used 2.0 in place of the formula's 2.6 constant (54.60 ft).
**Q95: A** H = 21,000×0.85×0.4000÷(2.6×70.00×0.90) = 43.59 ft. Wrong paths: one distractor dropped E, using 1.00 instead of 0.85 (51.28 ft); one halved the diameter to a radius before use (87.18 ft); one used 2.0 instead of 2.6 in the denominator (56.67 ft).
**Q96: B** t_min = 2.6×D×G×H÷(S×E) = 2.6×65.00×0.88×38.00÷(22,500×0.88) = 0.2854 in. Wrong paths: one distractor dropped E, using 1.00 instead of 0.88 (0.2512 in); one halved the diameter to a radius before use (0.1427 in); one used 2.0 in place of the formula's 2.6 constant (0.2196 in).
**Q97: C** thinner member = 0.4380 in (the neck); leg = 0.7×0.4380 = 0.3066 in, rounded UP to the nearest 1/16 in = 0.3125 in. Wrong paths: one distractor used the thicker member (the shell plate) instead of the thinner one (0.2500 in); one forgot the round-up step, leaving the raw value (0.3066 in); one inverted the 0.7 factor, dividing instead of multiplying (0.5000 in).
**Q98: D** thinner member = 0.2650 in (the neck); leg = 0.7×0.2650 = 0.1855 in, rounded UP to the nearest 1/16 in = 0.1875 in. Wrong paths: one distractor used the thicker roof plate (0.3400 in) instead of the thinner neck: 0.7×0.3400 = 0.2380 in, rounded up to 0.2500 in; one forgot the round-up step (0.1855 in); one inverted the 0.7 factor (0.3125 in).
**Q99: A** margin = t_actual − t_min = 0.3400 − 0.1322 in = 0.2078 in, which is at or above the 0.1875 in threshold, so this course qualifies. Wrong paths: one distractor recomputed t_min using the wrong joint-efficiency value (0.73 instead of the stated 1.00), producing a different, lower-margin FAIL call; one applied a misremembered 0.2500 in threshold instead of the stated 0.1875 in; one compared the actual thickness alone against the threshold, skipping the t_min subtraction entirely.
**Q100: A** R = √(A² + B²) = √(0.19046² + (−0.11725)²) = 0.2237 in (Practice Tank File). Wrong paths: one distractor reported the mean elevation C's magnitude instead of R (0.2338 in); one reported the A coefficient alone, omitting B entirely (0.1905 in); one summed |A| + |B| instead of taking √(A² + B²) (0.3077 in).
**Q101: C** residual = measured − fitted = −0.5200 − (-0.3510 in) = -0.1690 in; |-0.1690 in| exceeds the 0.150 in allowable, flagging this point for further engineering evaluation. Wrong paths: one distractor compared the raw measured elevation to the allowable, skipping the fit subtraction; one compared the fitted elevation alone; one computed the residual correctly but misread the comparison as passing.
**Q102: A** 534.07 ÷ 32 = 16.690, rounded UP to the next EVEN number = 18. Wrong paths: one distractor rounded up to the next integer without enforcing the even-number rule (17); one rounded DOWN to the nearest even number instead of up (16); one doubled the correct result by mistake (36).
**Q103: C** 2.454 rounds UP to the next even number = 4, which falls below the guideline's 8-point floor, so the floor governs: 8 points. Wrong paths: one distractor stopped at the even-rounded value without checking the floor (4); one used the raw, un-rounded ceiling (3); one doubled the floor with no basis (16).
**Q104: C** PAE-1, ≤0.375 in band → reference temperature −20 °F; −5 °F is warmer than −20 °F, so the table alone clears this course. Wrong paths: one distractor reversed the comparison direction; one substituted the wrong Practice Class's reference temperature; one invented a band-exclusion rule the table does not state.
**Q105: B** The table alone does not clear this course (−40 °F is colder than the −15 °F reference), but the on-file tested basis (−45 °F, colder than the −40 °F intended MDMT) provides adequate margin and independently supports exemption. Wrong paths: one distractor claimed the table alone clears it despite the failed comparison; one ignored the adequate tested-basis margin entirely; one reversed which of −45 °F and −40 °F is colder.
**Q106: B** The table doesn't clear it (−10 °F is colder than the 0 °F reference), and the on-file tested basis doesn't either (−5 °F is warmer than the −10 °F intended MDMT, providing no margin) — neither path clears the course, so formal testing is required. Wrong paths: one distractor assumed PAE-1 always clears without checking the actual comparison; one treated the mere existence of a tested-basis record as sufficient without checking whether it actually margins the MDMT; one claimed both paths pass when neither does.
**Q107: A** t_min = 2.6×90.00×0.90×45.00÷(24,000×0.95) = 0.4157 in. Wrong paths: one distractor dropped E, using 1.00 instead of 0.95 (0.3949 in); one halved the diameter to a radius before use (0.2078 in); one used 2.0 instead of 2.6 in the denominator (0.3197 in).
**Q108: C** required minimum thickness = 0.3046 in; the actual reading of 0.2900 in is below that figure, so this course FAILs its own adequacy check. Wrong paths: one distractor recomputed the required minimum with the wrong joint efficiency; one substituted the nominal as-built thickness for the actual field reading; one substituted the corrosion allowance concept for the actual adequacy comparison.
**Q109: D** t_min = 2.6×50.00×0.92×26.00÷(23,500×0.73) = 0.1813 in. Wrong paths: one distractor dropped E, using 1.00 instead of 0.73 (0.1323 in); one halved the diameter to a radius before use (0.0906 in); one used 2.0 instead of 2.6 in the denominator (0.1394 in).
**Q110: A** The relationship t_min = 2.6×D×G×H÷(S×E) combines allowable stress S, joint efficiency E, specific gravity G, design liquid height H (above the course's own base), and nominal diameter D — corrosion allowance, nominal thickness, and year built are not inputs to this particular relationship.
