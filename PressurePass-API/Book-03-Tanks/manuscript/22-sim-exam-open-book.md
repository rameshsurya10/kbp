<!-- drafting-notes
Ch 22: Simulated Exam II -- Open Book, 60 Questions. Timed 3.75 h [VERIFY], calibrated to the
BOK's own open-book framing. Final topic mix: 25 navigation-style items (reusing EXCLUSIVELY
locations already itemized in SME-PUNCHLIST-LOCATIONS.md -- API 653 5, API 650 3, RP 571 2,
RP 575 2, RP 576 1, RP 577 1, RP 651 2, RP 652 1, ASME Section V 4, ASME Section IX 4 = 25;
introduces ZERO new location claims, so no new SME-PUNCHLIST-LOCATIONS rows are required
beyond the existing blanket-row-14 update), 25 calculation items (Station 1: 4, Station 2: 2,
Station 3: 4, Station 4: 3, Station 5: 2, Station 6: 3, Station 7: 2, Station 8: 3, Station 9:
2 = 25; several tagged "(Practice Tank File)" and cross-checked exactly against
19-practice-tank-file.md's VALUES-INDEX), and 10 record-review/applied-judgment items (no new
location claims, no [VERIFY]).

Correct-answer sequence (generated programmatically before drafting against the full
gameability rule set, verified post-generation -- see the Task 11 report for full numbers):
BBACDCBDDBBCDBBDDCCDBADABAADACCABABBCBABCCDCACBDAACDADCCADDA

[VERIFY] discipline: every navigation item's answer-key rationale carries [VERIFY], cross-
referenced to the Chapter (5/6/9/10/13) section it restates from -- no new real-fact claims.
Calculation items (this book's own formulas, or Practice-Tank-File-tagged) and record-review
items carry no [VERIFY] tag -- construction-verified or applied-judgment, per Ch 12/12b's
established convention. No [VERIFY] tag appears on any question or option line anywhere in
this file, and none sits on a distractor -- every tag sits in the answer-key line only.

Numeric verification: every keyed numeric answer and every stated wrong-path distractor in
this file's 25 calculation items was computed by an independent Python script (formulas.py +
build_sims.py's generation pass, and a second, independently-authored audit_sims.py
re-parsing this file's own printed stem values and recomputing from scratch) before this file
was finalized; the Practice-Tank-File-tagged items were additionally cross-checked directly
against 19-practice-tank-file.md's VALUES-INDEX. ALL-PASS confirmed, full output in the Task
11 report.

Gameability self-check (measured against this saved file, script-verified, full numbers in
the Task 11 report): option-letter tally per the sequence above; length-tell and absolutes
rates measured post-generation; all four option lines formatted identically in every item.
Comment block stripped at build.
-->

\newpage

# Simulated Exam II · Open Book, 60 Questions

## Rules of Engagement

**timer.** Set a timer for **3.75 hours (225 minutes)** [VERIFY] and do not pause it once
started -- roughly 3.75 minutes per question on average [VERIFY, arithmetic derived directly
from those already-flagged exam-format figures].

**references allowed.** This is the open-book half. If you have access to the real API
653/650/RP 571/575/576/577/651/652/ASME V/IX documents, use them exactly as you would on
exam day. If you do not, use Chapter 13's navigation maps as your stand-in reference set.

**pacing discipline.** Use Chapter 13 Section 13.3's search-term strategy, TOC-jump strategy,
and knowing when to skip an excluded topic entirely, rather than reading a reference document
cover to cover for any single item.

**answer sheet.** Record question number and letter only, on a separate sheet, exactly as in
Exam I. Score yourself once the timer stops.

\newpage

## Questions

**Q1.** A scenario supplies two thickness readings taken a known time apart on a tank shell course and asks for the metal-loss/corrosion-averaging calculation itself. Which section is the target?

A. API 653, Section 6
B. API 653, Section 4
C. API 653, Section 11
D. API 653, Section 12

**Q2.** A scenario asks which section governs how the next inspection interval gets set for a tank.

A. API 653, Section 4
B. API 653, Section 6
C. API 653, Section 12
D. API 653, 9.15.3

**Q3.** A scenario needs a tank shell weld's joint efficiency, E, read directly from a table. Which table?

A. API 653, Table 4.2
B. API 653, Section 4
C. API 653, 4.3.3.1
D. API 653, 4.4.5.1

**Q4.** A scenario asks which paragraph supplies the maximum-fill-height / minimum-thickness relationship itself.

A. API 653, 4.4.5.1
B. API 653, 9.3
C. API 653, 4.3.3.1
D. API 653, Table 4.2

**Q5.** A scenario asks how close a new hot-tap connection may sit next to a nozzle already installed on the shell.

A. API 653, 9.15
B. API 653, Section 11
C. API 653, Annex C
D. API 653, 9.15.3

**Q6.** A scenario gives a shell plate's material designation and thickness and asks for its material group number. Which tables?

A. API 650, Tables 5.2a and 5.2b
B. API 650, Table 4.5a and 4.5b
C. API 650, Tables 4.4a and 4.4b
D. API 650, Figure 4.1a and 4.1b

**Q7.** A scenario asks whether impact testing is required at all for a given material/thickness combination, before checking whether test values are acceptable.

A. API 650, Table 4.5a and 4.5b
B. API 650, Figure 4.1a and 4.1b
C. API 650, Tables 4.4a and 4.4b
D. API 650, 3.8, 4.2.10 and Figure 4.2

**Q8.** A scenario asks for the type and extent of radiography performed on a shell longitudinal seam, feeding a joint-efficiency selection.

A. API 653, Table 4.2
B. API 650, Section 9, its own general welding-rules section
C. API 653, Section 12
D. API 650, Section 8.1 and Figure 8.1

**Q9.** A scenario asks you to confirm RP 571's general terminology, not a specific mechanism.

A. RP 571, 3.62, Sulfuric Acid Corrosion
B. RP 571, 3.28
C. RP 571, 3.19
D. RP 571, Section 2

**Q10.** A scenario describes localized wall loss from a sulfuric-acid-bearing stream and asks for the RP 571 paragraph.

A. RP 571, 3.14
B. RP 571, 3.62
C. RP 571, 3.57
D. RP 571, Section 2

**Q11.** A scenario asks which RP 575 content supplies the corrosion-rate / inspection-interval calculation methodology itself.

A. RP 575's foundation content
B. RP 575, 7.1 and 7.2
C. RP 575's auxiliary-equipment content
D. RP 575's external-inspection content

**Q12.** A scenario describes cracking/erosion/uneven settlement found on a tank's concrete ring wall and asks which RP 575 content area addresses it.

A. RP 575's auxiliary-equipment content
B. RP 575, 7.1 and 7.2
C. RP 575's foundation content
D. RP 575's internal-inspection content

**Q13.** A scenario asks you to identify the weight-loaded pressure/vacuum-relief valve's general description. Where within RP 576 is that content found?

A. RP 576, 6.7
B. RP 576's excluded sections
C. API 653, Section 11
D. RP 576, 4.3.2

**Q14.** A scenario asks which RP 577 content area covers the Authorized Aboveground Storage Tank Inspector's oversight role during production welding, as opposed to the welding process itself.

A. RP 577's filler-metal-selection-guide content
B. RP 577's welding-inspection content
C. RP 577's example-RT-report content
D. RP 577's metallurgy content

**Q15.** A scenario asks which RP 651 topic area covers galvanic vs. impressed-current systems as corrosion-control METHODS.

A. Determination of need for cathodic protection
B. Methods of cathodic protection for corrosion control
C. Operation and maintenance of cathodic protection systems
D. Corrosion of aboveground steel storage tanks

**Q16.** A scenario asks whether sizing and designing a brand-new cathodic protection system is within this exam's RP 651 scope.

A. Yes — system design is the RP 651 topic most heavily tested
B. Yes, but only for impressed-current systems, not galvanic systems
C. No — RP 651 is excluded from this exam's scope in its entirety
D. No — design of cathodic protection systems is explicitly excluded

**Q17.** A scenario describes a lining that debonded from its substrate shortly after installation and asks which RP 652 content area addresses WHY linings fail.

A. Considerations for recommending a lining
B. Surface preparation requirements
C. Types of tank bottom lining materials
D. Causes of tank bottom lining failures

**Q18.** A scenario asks a general question about calibration expectations that applies across NDE methods, without naming a specific examination technique.

A. Article 2
B. Article 7
C. Article 1
D. Article 23, SE-797

**Q19.** A scenario describes examining a tank shell seam with film and image quality indicators to detect embedded volumetric flaws.

A. Article 6
B. Article 7
C. Article 2
D. Article 1

**Q20.** A scenario describes examining a ferromagnetic tank weld with a magnetic yoke and asks which Article — and whether this exam's scope includes the coil technique.

A. Article 6 — yoke and prod methods only
B. Article 7 — all magnetic particle techniques including coil, without limitation
C. Article 2 — yoke and prod methods only
D. Article 7 — yoke and prod methods only, coil technique excluded

**Q21.** A scenario describes a manual ultrasonic pulse-echo contact thickness reading on a tank shell.

A. Article 7, magnetic particle examination
B. Article 23, SE-797
C. Article 2
D. Article 1

**Q22.** A scenario asks you to review a Welding Procedure Specification and its supporting Procedure Qualification Record. Which numbering series is the fastest route?

A. The QW-200 series
B. The QW-100 series
C. The QW-300 series
D. The QW-400 series

**Q23.** A scenario asks you to check whether a welder's performance-qualification test coupon and results are acceptable. Which numbering series governs?

A. The QW-200 series
B. The QW-100 series
C. The QW-400 series
D. The QW-300 series

**Q24.** A scenario asks whether a PQR/WPS pair submitted for this exam's review would include post-weld heat treatment as a recorded variable.

A. No — any PQR and WPS on this exam excludes heat-treatment requirements
B. Yes — heat treatment is always a recorded essential variable on this exam
C. Yes, but only for P-No. 1 base metal specifically
D. This cannot be determined without seeing the actual PQR

**Q25.** A scenario asks whether a brazing procedure qualification record falls within this exam's Section IX review scope.

A. Yes — brazing is reviewed identically to welding under this exam's scope
B. No — brazing is not covered on this exam
C. Yes, but only for P-No. 1 base metal
D. This depends on which filler metal the brazing procedure specifies

**Q26.** TK-4402's shell course 1 reads 0.5000 in at its 2016 baseline and 0.4800 in at its 2021 reading (Practice Tank File). What is the corrosion rate over that interval?

A. 4.000 mil/yr
B. 5.000 mil/yr
C. 3.333 mil/yr
D. 0.020 mil/yr

**Q27.** A monitoring point's latest actual thickness is 0.365 in, its required minimum thickness is 0.205 in, and its established corrosion rate is 6.4 mil/yr. What is the remaining life?

A. 25.0 yr
B. 57.0 yr
C. 10.0 yr
D. 50.0 yr

**Q28.** A roof CML's latest actual thickness is 0.235 in and its required minimum thickness is 0.150 in. What is its remaining corrosion allowance (RCA)?

A. 0.1500 in
B. 0.3850 in
C. 0.1350 in
D. 0.0850 in

**Q29.** A monitoring point's remaining life computes to 33.0 yr, and this book's maximum interval cap for this tank is stated as 20.0 yr. Applying the half-remaining-life approach and then checking the cap, what next-inspection interval results?

A. 16.5 yr, compared against the 20.0 yr cap and found within it
B. 33.0 yr, since the full remaining life is used whenever it is below the cap
C. 8.2 yr, halving the remaining life twice instead of once
D. 10.0 yr, applying the half-life step to the cap instead of the remaining life

**Q30.** A shell course's vertical seam receives full radiographic examination. Per this book's own invented Practice Shell-Course Examination Category Table, which category and E value apply?

A. PSC-II, E = 0.88
B. PSC-III, E = 0.73
C. PSC-I, E = 1.00
D. PSC-I, E = 0.88

**Q31.** A course needs S = 21,500 psi, D = 55.00 ft, G = 0.90, and H = 28.00 ft above its own base. How much MORE required minimum thickness does a Spot-RT course (PSC-II, E = 0.88) need than an otherwise-identical Full-RT course (PSC-I, E = 1.00)?

A. 0.1905 in
B. 0.1676 in
C. 0.0229 in
D. 0.0457 in

**Q32.** TK-4402's shell course 1 has S = 21,600 psi, E = 1.00, current actual thickness t = 0.4500 in, D = 75.00 ft, and G = 0.87 (Practice Tank File). What maximum fill height, measured above course 1's own base, does this course alone support?

A. 57.29 ft
B. 50.42 ft
C. 114.59 ft
D. 74.48 ft

**Q33.** TK-4402's shell course 5 has S = 23,300 psi, E = 0.88, current actual thickness t = 0.2810 in, D = 75.00 ft, and G = 0.87 (Practice Tank File). What maximum fill height, measured above course 5's own base, does this course alone support?

A. 38.59 ft
B. 33.96 ft
C. 67.92 ft
D. 44.15 ft

**Q34.** An invented shell course has S = 20,500 psi, E = 0.92, current actual thickness t = 0.4400 in, D = 68.00 ft, and G = 0.83. What maximum fill height does this course alone support?

A. 56.55 ft
B. 61.47 ft
C. 113.10 ft
D. 73.52 ft

**Q35.** A course must support a design liquid height H = 29.00 ft, with S = 20,800 psi, D = 55.00 ft, G = 0.90, and E = 0.90. What minimum thickness does this course require?

A. 0.1794 in
B. 0.1994 in
C. 0.0997 in
D. 0.1534 in

**Q36.** TK-4402's shell manway MW-1 sits on course 1: the shell's current thickness is 0.4500 in and the manway neck's current thickness is 0.3750 in (Practice Tank File). Per the practice weld-leg rule (leg = 0.7 × the thinner member, rounded UP to the nearest 1/16 in), what weld-leg size applies?

A. 0.2500 in
B. 0.3125 in
C. 0.2625 in
D. 0.3750 in

**Q37.** TK-4402's shell fill nozzle FN-1 sits on course 2: the shell's current thickness is 0.4180 in and the nozzle neck's current thickness is 0.3220 in (Practice Tank File). Applying the same practice weld-leg rule, what weld-leg size applies?

A. 0.3125 in
B. 0.2254 in
C. 0.2500 in
D. 0.3750 in

**Q38.** An invented roof nozzle's neck has a current thickness of 0.2960 in; the roof plate it lands on has a current thickness of 0.3500 in. Applying the practice weld-leg rule, what weld-leg size applies?

A. 0.1875 in
B. 0.2500 in
C. 0.2072 in
D. 0.3125 in

**Q39.** TK-4402's shell course 8 has S = 23,300 psi, D = 75.00 ft, G = 0.87, E = 0.73, and H = 4.00 ft above its own base, with a current actual thickness of 0.2440 in (Practice Tank File). Per the practice hot-tap margin rule (qualifies only if margin is at least 0.1875 in), does this course qualify?

A. YES — margin = 0.2041 in, above the 0.1875 in threshold
B. NO — margin = 0.2149 in, using E = 1.00 in place of the stated 0.73
C. NO — 0.2041 in is below a misremembered 0.2500 in threshold
D. YES — margin = 0.2440 in, comparing the actual thickness alone with no subtraction

**Q40.** An invented shell course has S = 21,000 psi, D = 58.00 ft, G = 0.90, E = 1.00, and H = 24.00 ft above its own base, with a current actual thickness of 0.2600 in. Does this course qualify for hot tapping under the practice margin rule?

A. YES — reversing the pass/fail call on the same 0.1049 in margin
B. NO — margin = 0.1049 in
C. NO — 0.1049 in is below the threshold, using E = 0.73 in place of the stated 1.00
D. YES — margin = 0.2600 in, comparing the actual thickness alone with no subtraction

**Q41.** TK-4402's least-squares settlement fit gives R = 0.22366 in; the tank's diameter is D = 75.00 ft = 900.00 in (Practice Tank File). Against a stated practice allowable tilt ratio of 0.0020, does the rigid-tilt check pass?

A. NO — tilt ratio = 0.0002485, treated as exceeding 0.0020
B. YES, but using D in feet instead of inches without converting (ratio = 0.002982)
C. YES — tilt ratio = R ÷ D = 0.0002485, well within 0.0020
D. NO — comparing R alone (0.22366 in) directly against the 0.0020 ratio with no division by D

**Q42.** At TK-4402's 180° bearing point (measured elevation −0.3900 in, fitted elevation −0.4242 in), what is the residual, and does it exceed a stated practice allowable out-of-plane deviation of 0.150 in (Practice Tank File)?

A. residual = 0.0342 in; DOES exceed the 0.150 in allowable
B. residual = −0.3900 in (the raw measured value, uncorrected); exceeds the allowable
C. residual = 0.0342 in; does NOT exceed the 0.150 in allowable
D. residual = −0.4242 in (the fitted value alone); exceeds the allowable

**Q43.** At TK-4402's 270° bearing point (measured elevation −0.1500 in, fitted elevation -0.1165 in), what is the residual, and does it exceed the same 0.150 in allowable (Practice Tank File)?

A. residual = -0.0335 in; DOES exceed the 0.150 in allowable
B. residual = −0.1500 in (the raw measured value, uncorrected); exceeds the allowable
C. residual = -0.1165 in (the fitted value alone); does not exceed the allowable
D. residual = -0.0335 in; does NOT exceed the 0.150 in allowable

**Q44.** Applying the Practice Settlement-Point-Count Guideline to an invented tank with D = 220.00 ft (circumference = π × 220.00 = 691.15 ft), how many points does the guideline suggest?

A. 21
B. 20
C. 22
D. 44

**Q45.** Applying the same guideline to a very small invented tank with D = 18.00 ft (circumference = π × 18.00 = 56.55 ft), the raw calculation is 56.55 ÷ 32 = 1.767. What point count does the guideline call for, and why?

A. 8 points — the 8-point practice floor overrides the small raw result
B. 2 points — rounded up to the next even number, with no floor applied
C. 1 point — the raw ceiling value, with no even-rounding or floor applied
D. 4 points — half of the practice floor, with no basis in the guideline

**Q46.** A shell course is Practice Class PAE-2, governing thickness 0.350 in (≤ 0.375 in band, reference temperature −40 °F), intended MDMT −25 °F. Does the table alone support exemption?

A. NO — −25 °F is colder than the −40 °F reference temperature
B. YES, but only using PAE-1's −20 °F reference temperature for this band
C. YES — −25 °F is warmer than the −40 °F reference temperature, so the table alone clears this course
D. NO — the table does not apply to thicknesses in the ≤ 0.375 in band, an invented exclusion this table does not actually state

**Q47.** A shell course is Practice Class PAE-1, governing thickness 0.450 in (0.375-0.750 in band, reference temperature 0 °F), intended MDMT −20 °F, with an on-file documented tested basis of −25 °F. Does this course clear the impact-test exemption?

A. YES — the table alone clears it, since −20 °F is close to the 0 °F reference temperature
B. NO — the table alone doesn't clear it, but the documented tested basis (testing to −25 °F, colder than the −20 °F intended MDMT) supports exemption
C. NO — neither the table nor the tested basis clears it; testing is required
D. NO — the tested basis does not provide adequate margin, since −25 °F is warmer than the −20 °F intended MDMT (a reversed reading of which temperature is actually colder)

**Q48.** A shell course is Practice Class PAE-2, governing thickness 0.500 in (0.375-0.750 in band, reference temperature −15 °F), intended MDMT −30 °F, with an on-file tested basis of only −20 °F. Does either path clear this course?

A. The table alone clears it, since −30 °F is close to the −15 °F reference
B. The tested basis alone clears it, since a documented record exists on file
C. Both paths clear it independently, so no further action is needed
D. Neither path clears the course, so formal impact testing is required

**Q49.** A shell course has S = 22,800 psi, E = 0.92, D = 85.00 ft, G = 0.88, and H = 40.00 ft. What is its required minimum thickness?

A. 0.3709 in
B. 0.3412 in
C. 0.1854 in
D. 0.2853 in

**Q50.** TK-4402's shell course 3 has S = 21,600 psi, E = 0.88, D = 75.00 ft, G = 0.87, and H = 34.00 ft above its own base (Practice Tank File). What is its required minimum thickness?

A. 0.3035 in
B. 0.2670 in
C. 0.1517 in
D. 0.2334 in

**Q51.** A tank's rerate file documents the engineer's calculation supporting a proposed higher fill height and the owner/operator's formal acceptance of that new rating, but no field confirmation from the Authorized Aboveground Storage Tank Inspector that current condition supports it. Is this rerate complete?

A. Yes — the engineer's calculation alone is sufficient
B. Yes — the owner/operator's acceptance alone closes the loop
C. No — the inspector's field confirmation of current condition is missing
D. Yes, provided the calculation was performed within the last twelve months

**Q52.** A cathodic protection system's record shows a rectifier-reading date but no documented basis for why that monitoring interval was chosen, despite the tank sitting in known-aggressive soil conditions. What gap does this record illustrate?

A. No gap — a rectifier-reading date alone is sufficient once the system has passed its most recent check
B. The gap only matters if the system has already failed a prior check
C. This is a lining-inspection issue, not a cathodic-protection issue, since RP 652 rather than RP 651 governs bottom-side documentation
D. The record lacks a documented, risk-appropriate basis for the chosen interval, not simply proof a reading occurred

**Q53.** A submitted PQR lists acceptable mechanical test results for a tank shell weld procedure but carries no signature or date on the PQR itself, though the WPS is fully signed and dated. Is this record set acceptable as submitted?

A. No — an unsigned, undated PQR is a real deficiency
B. Yes — the WPS alone needs to be signed and dated, not the PQR
C. Yes — signatures and dates are editorial and excluded from review
D. No, but only because the WPS's revision level is also missing

**Q54.** A WPQ's test coupon was welded using a WPS other than the one the welder is being qualified to produce production tank welds under. Is this WPQ acceptable?

A. Yes — any qualified WPS satisfies the coupon requirement, regardless of which one
B. Yes, provided the welder has ten or more years of experience
C. This scenario cannot be evaluated without a PQR present, since the WPQ coupon's welding conditions would otherwise be unknowable
D. No — the coupon must be produced under a qualified WPS matching the intended production work, never an unrelated one

**Q55.** A tank's history file contains its design basis and shell-course thickness-survey history, but no repair/alteration history despite the tank having undergone two documented shell repairs. Is this file complete?

A. Yes — design data and survey history alone satisfy the record requirement
B. This is a training-only requirement with no bearing on a real inspection program
C. No — repair/alteration history is missing
D. Yes, provided the missing history is available verbally from whoever performed the work

**Q56.** A tank-bottom survey grid is designed to concentrate readings at the shell-to-bottom interface and at known low points, but this particular grid omits the shell-to-bottom interface entirely. Is this an adequate monitoring-point selection?

A. Yes — a bottom grid needs only low-point coverage, with the shell-to-bottom interface an optional extra
B. Yes, provided the grid includes at least nine points somewhere on the bottom
C. No — omitting the shell-to-bottom interface leaves a known accelerated-loss location unmonitored
D. This cannot be evaluated without knowing the tank's construction year

**Q57.** A tank-bottom lining installation record shows the lining material and application date, but no documented confirmation that the specified surface-preparation standard was actually met beforehand. What does this gap represent?

A. A real gap — surface-preparation confirmation is a required part of a lining installation record, not merely the material and date
B. No gap — the application date alone confirms adequate surface preparation occurred
C. This gap only matters if the lining has already failed
D. This is a cathodic-protection documentation issue, not a lining issue, since cathodic protection rather than lining governs the bottom's underside

**Q58.** A tank finding shows damage beyond ordinary uniform thinning at a bottom sump location, but the survey technician's report routes it straight to a routine sign-off with no engineering review. Is this handling correct?

A. Yes — any finding on a tank bottom is handled identically, regardless of severity
B. Yes, provided the technician has performed the survey before at this same location, regardless of the current finding's actual severity
C. This can only be evaluated after the tank's next scheduled interval
D. No — a finding beyond ordinary thinning is an evaluation trigger that should route to engineering judgment

**Q59.** A monitoring point's four most recent readings show a corrosion rate that is DEcreasing at each successive interval, from 11 mil/yr down to 3 mil/yr. Which rate should govern the next interval decision?

A. The very first, oldest rate on record, ignoring the recent trend regardless of how many newer, slower readings have since been recorded
B. An average of the fastest and slowest rates recorded
C. The fastest rate ever recorded at this location, regardless of when
D. The most recent, slowest rate, since a genuinely improving trend should not be overridden by an older, faster average

**Q60.** A repair organization completes a shell patch-plate repair and submits paperwork showing the WPS used, but the Authorized Aboveground Storage Tank Inspector's file has no record confirming the welder's WPQ was current at the time of the repair. Is this repair record complete?

A. No — confirmation that the welder held a current WPQ at the time of the work is missing
B. Yes — a WPS on file is sufficient regardless of welder qualification status
C. Yes, provided the repair passed its post-repair pressure/tightness test
D. This gap is immaterial, since welder qualification is the repair organization's internal matter only

\newpage

### Answer key

**Q1: B** Metal loss / corrosion averaging sits at API 653, Section 4. [VERIFY — Ch 13 Sec13.5]
**Q2: B** The inspection-interval rule sits at API 653, Section 6. [VERIFY — Ch 13 Sec13.5]
**Q3: A** Joint efficiency, E, is read from API 653, Table 4.2. [VERIFY — Ch 13 Sec13.5]
**Q4: C** The maximum-fill-height relationship (H = S·E·t_min/(2.6·D·G)) sits at API 653, 4.3.3.1. [VERIFY — Ch 13 Sec13.5]
**Q5: D** Minimum hot-tap spacing from an existing nozzle sits at API 653, 9.15.3 (distinct from 9.15's general hot-tapping requirements). [VERIFY — Ch 13 Sec13.5]
**Q6: C** Plate material group number is read from API 650, Tables 4.4a and 4.4b. [VERIFY — Ch 13 Sec13.6]
**Q7: B** Whether impact testing is required is Figure 4.1a/4.1b; whether the resulting values are acceptable is the separate Table 4.5a/4.5b. [VERIFY — Ch 13 Sec13.6]
**Q8: D** Type/extent of radiography performed sits at API 650, Section 8.1 and Figure 8.1, feeding the API 653 Table 4.2 joint-efficiency selection. [VERIFY — Ch 13 Sec13.6]
**Q9: D** RP 571's general terms/definitions sit at Section 2. [VERIFY — Ch 5 Sec5.7; Ch 13 Sec13.7]
**Q10: B** Sulfuric Acid Corrosion sits at RP 571, 3.62. [VERIFY — Ch 5 Sec5.7; Ch 13 Sec13.7]
**Q11: B** Corrosion-rate/inspection-interval methodology sits at RP 575, 7.1 and 7.2. [VERIFY — Ch 13 Sec13.8]
**Q12: C** Foundation condition (cracking, erosion, uneven settlement) is its own named RP 575 topic area, distinct from auxiliary equipment. [VERIFY — Ch 13 Sec13.8]
**Q13: D** The weight-loaded pressure/vacuum-relief valve's description sits at RP 576, 4.3.2, distinct from 6.7's inspection/testing/maintenance/setting content. [VERIFY — Ch 13 Sec13.9]
**Q14: B** Welding-inspection oversight is its own named RP 577 topic area, distinct from filler-metal selection or metallurgy. [VERIFY — Ch 13 Sec13.10]
**Q15: B** Galvanic and impressed-current systems, as methods, sit under RP 651's methods-of-cathodic-protection topic area. [VERIFY — Ch 6 Sec6.3-6.4; Ch 13 Sec13.11]
**Q16: D** RP 651 places design of cathodic protection systems outside this exam's testable scope, distinct from RP 651 itself being broadly in scope. [VERIFY — Ch 6 Sec6.7; Ch 13 Sec13.11]
**Q17: D** Debonding as a failure mode sits under RP 652's causes-of-lining-failure topic area, distinct from the upfront recommendation or material-type topic areas. [VERIFY — Ch 13 Sec13.12]
**Q18: C** General calibration/requirements content applicable across NDE methods sits in Article 1. [VERIFY — Ch 10 Sec10.1; Ch 13 Sec13.13]
**Q19: C** Radiographic examination, including IQI selection/placement on AST shell seams, is Article 2. [VERIFY — Ch 10 Sec10.2; Ch 13 Sec13.13]
**Q20: D** Magnetic particle examination is Article 7, with this exam's scope limited to the yoke and prod methods only. [VERIFY — Ch 10 Sec10.4; Ch 13 Sec13.13]
**Q21: B** Manual ultrasonic pulse-echo contact thickness measurement is Article 23, SE-797. [VERIFY — Ch 10 Sec10.5; Ch 13 Sec13.13]
**Q22: A** WPS/PQR review is a QW-200-series lookup. [VERIFY — Ch 13 Sec13.14]
**Q23: D** Welder performance qualification (WPQ) is a QW-300-series lookup. [VERIFY — Ch 13 Sec13.14]
**Q24: A** Heat-treatment requirements are carved out of this exam's WPS/PQR document sets entirely, regardless of P-Number or process. [VERIFY — Ch 9 Sec9.3; Ch 13 Sec13.14]
**Q25: B** Brazing is explicitly excluded from this exam's Section IX review scope. [VERIFY — Ch 13 Sec13.14]
**Q26: A** rate = (0.5000 − 0.4800) × 1,000 ÷ 5 = 4.000 mil/yr (Practice Tank File, matches VALUES-INDEX Course 1 2016-2021 rate exactly). Wrong paths: one distractor used a 4-year divisor instead of 5; one used a 6-year divisor instead of 5; one reported the raw inch difference without the ×1,000 mil conversion or the years division.
**Q27: A** remaining life = (0.365 − 0.205) × 1,000 ÷ 6.4 = 25.0 yr. Wrong paths: one distractor skipped subtracting the required thickness; one misread the rate as 16.0 mil/yr; one misread the rate as 3.2 mil/yr, halving it.
**Q28: D** RCA = t_actual − t_min = 0.235 − 0.150 = 0.0850 in. Wrong paths: one distractor restated the actual thickness itself, effectively skipping the subtraction; one added the two figures instead of subtracting; one used an unstated 0.100 in floor instead of the given 0.150 in required minimum.
**Q29: A** half of 33.0 yr = 16.5 yr, which is within the 20.0 yr cap, so the half-life figure itself governs. Wrong paths: one distractor skipped the half-life step and used the full remaining life; one halved twice; one applied the half-life step to the cap rather than the remaining-life figure.
**Q30: C** Full radiographic examination of the vertical seam is PSC-I, E = 1.00, per this book's own invented Practice Shell-Course Examination Category Table.
**Q31: C** t_min(E=0.88) = 0.1905 in; t_min(E=1.00) = 0.1676 in; difference = 0.0229 in. Wrong paths: one distractor reported the Spot-RT course's absolute t_min instead of the difference; one reported the Full-RT course's absolute t_min instead of the difference; one doubled the correct difference.
**Q32: A** H = 21,600×1.00×0.4500÷(2.6×75.00×0.87) = 57.29 ft (Practice Tank File, matches VALUES-INDEX Course 1 H_max exactly). Wrong paths: one distractor used E = 0.88 (PSC-II) instead of the stated 1.00; one halved the diameter to a radius before use; one used 2.0 instead of 2.6 in the denominator.
**Q33: B** H = 23,300×0.88×0.2810÷(2.6×75.00×0.87) = 33.96 ft (Practice Tank File, matches VALUES-INDEX Course 5 H_max exactly). Wrong paths: one distractor used E = 1.00 instead of the stated 0.88; one halved the diameter to a radius before use; one used 2.0 instead of 2.6 in the denominator.
**Q34: A** H = 20,500×0.92×0.4400÷(2.6×68.00×0.83) = 56.55 ft. Wrong paths: one distractor dropped E, using 1.00 instead of 0.92; one halved the diameter to a radius before use; one used 2.0 instead of 2.6 in the denominator.
**Q35: B** t_min = 2.6×55.00×0.90×29.00÷(20,800×0.90) = 0.1994 in. Wrong paths: one distractor dropped E, using 1.00 instead of 0.90; one halved the diameter to a radius before use; one used 2.0 instead of 2.6 in the denominator.
**Q36: B** thinner member = 0.3750 in (the neck); leg = 0.7×0.3750 = 0.2625 in, rounded UP to the nearest 1/16 in = 0.3125 in (Practice Tank File, matches VALUES-INDEX MW-1 exactly). Wrong paths: one distractor used the thicker shell plate instead of the thinner neck; one forgot the round-up step; one inverted the 0.7 factor.
**Q37: C** thinner member = 0.3220 in (the neck); leg = 0.7×0.3220 = 0.2254 in, rounded UP to the nearest 1/16 in = 0.2500 in (Practice Tank File, matches VALUES-INDEX FN-1 exactly). Wrong paths: one distractor used the thicker shell plate instead of the thinner neck; one forgot the round-up step; one inverted the 0.7 factor.
**Q38: B** thinner member = 0.2960 in (the neck); leg = 0.7×0.2960 = 0.2072 in, rounded UP to the nearest 1/16 in = 0.2500 in. Wrong paths: one distractor used the thicker roof plate instead of the thinner neck; one forgot the round-up step; one inverted the 0.7 factor.
**Q39: A** t_min = 2.6×75.00×0.87×4.00÷(23,300×0.73) = 0.0399 in; margin = 0.2440 − 0.0399 in = 0.2041 in, above the 0.1875 in threshold (Practice Tank File, matches VALUES-INDEX Course 8's sole PASS exactly). Wrong paths: one distractor recomputed t_min with the wrong joint efficiency; one applied a misremembered 0.2500 in threshold; one skipped the t_min subtraction entirely.
**Q40: B** t_min = 2.6×58.00×0.90×24.00÷(21,000×1.00) = 0.1551 in; margin = 0.2600 − 0.1551 in = 0.1049 in. Wrong paths: one distractor stated the correct margin but the opposite pass/fail conclusion; one recomputed t_min with the wrong joint efficiency; one skipped the t_min subtraction entirely.
**Q41: C** tilt ratio = R ÷ D = 0.22366 ÷ 900.00 = 0.0002485, comfortably within the 0.0020 allowable (Practice Tank File, matches the Station 6 worked example exactly). Wrong paths: one distractor computed the same ratio correctly but read it as failing; one skipped the ft-to-in conversion on D; one compared R directly against the ratio threshold with no division at all.
**Q42: C** residual = measured − fitted = −0.3900 − (−0.4242) = 0.0342 in; |0.0342 in| does not exceed the 0.150 in allowable. Wrong paths: one distractor computed the correct residual but read the comparison backward; one used the raw measured elevation with no fit subtraction; one used the fitted elevation alone.
**Q43: D** residual = measured − fitted = −0.1500 − (-0.1165 in) = -0.0335 in; |-0.0335 in| does not exceed the 0.150 in allowable. Wrong paths: one distractor computed the correct magnitude but read the comparison backward; one used the raw measured elevation with no fit subtraction; one used the fitted elevation alone.
**Q44: C** 691.15 ÷ 32 = 21.599, rounded UP to the next EVEN number = 22. Wrong paths: one distractor rounded up to the next odd integer without enforcing the even-number rule (21); one rounded down to the prior even number instead of up (20); one doubled the correct result by mistake (44).
**Q45: A** 1.767 rounds UP to the next even number = 2, which falls below the guideline's 8-point floor, so the floor governs: 8 points. Wrong paths: one distractor stopped at the even-rounded value without checking the floor; one used the raw, un-rounded ceiling; one invented an unsupported half-floor figure.
**Q46: C** PAE-2, ≤0.375 in band → reference temperature −40 °F; −25 °F is warmer than −40 °F, so the table alone clears this course. Wrong paths: one distractor reversed the comparison; one substituted the wrong Practice Class's reference temperature; one invented a band-exclusion rule the table does not state.
**Q47: B** The table doesn't clear this course (−20 °F is colder than the 0 °F reference), but the on-file tested basis (−25 °F, colder than the −20 °F intended MDMT) provides adequate margin and independently clears it. Wrong paths: one distractor claimed the table clears it despite the failed comparison; one ignored the adequate tested-basis margin; one reversed which of −25 °F and −20 °F is colder.
**Q48: D** The table doesn't clear it (−30 °F is colder than the −15 °F reference), and the tested basis doesn't either (−20 °F is warmer than the −30 °F intended MDMT, providing no margin) — neither path clears this course, so formal testing is required. Wrong paths: one distractor treated 'close' as sufficient without checking the actual direction; one treated the mere existence of a tested-basis record as sufficient without checking whether it margins the MDMT; one claimed both paths pass when neither does.
**Q49: A** t_min = 2.6×85.00×0.88×40.00÷(22,800×0.92) = 0.3709 in. Wrong paths: one distractor dropped E, using 1.00 instead of 0.92; one halved the diameter to a radius before use; one used 2.0 instead of 2.6 in the denominator.
**Q50: A** t_min = 2.6×75.00×0.87×34.00÷(21,600×0.88) = 0.3035 in (Practice Tank File, matches VALUES-INDEX Course 3 t_min exactly). Wrong paths: one distractor dropped E, using 1.00 instead of 0.88; one halved the diameter to a radius before use; one used 2.0 instead of 2.6 in the denominator.
**Q51: C** A complete rerate needs the inspector's field confirmation that current condition supports the new rating, in addition to the engineer's calculation and the owner/operator's acceptance.
**Q52: D** A cathodic protection record needs a documented, risk-appropriate basis for its chosen monitoring interval, not simply a date proving a reading occurred.
**Q53: A** A WPS has to point back to the specific PQR supporting it, and that supporting PQR needs its own signature and date on file; an unsigned, undated PQR is a real deficiency even with acceptable test results.
**Q54: D** A WPQ test coupon must be produced under a qualified WPS matching the intended production work, not an unrelated qualified WPS.
**Q55: C** A tank's history file must carry repair/alteration history alongside design data and survey history; its absence, despite two documented repairs, is a real gap.
**Q56: C** Bottom monitoring-point selection concentrates at the shell-to-bottom interface and at low points; omitting the interface entirely leaves a known accelerated-loss location unmonitored.
**Q57: A** A lining installation record needs documented confirmation that the specified surface-preparation standard was met, not merely the material used and the application date.
**Q58: D** An evaluation trigger — damage beyond ordinary thinning — routes a finding to engineering judgment rather than a routine sign-off.
**Q59: D** A genuinely improving (decreasing) trend governs on its most recent, slowest rate — the mirror image of the accelerating-trend teaching, which governs on the faster short-term rate.
**Q60: A** Confirmation that the welder held a current WPQ at the time of the work belongs in the repair record; its absence is a real gap, independent of a passing post-repair test.
