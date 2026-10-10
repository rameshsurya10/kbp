<!-- drafting-notes
Ch 22: Simulated Exam II — Open Book, 60 Questions. Timed 3.75 h [VERIFY], calibrated to
the BOK's own open-book framing — content detailed enough that a candidate is expected to
locate it in the reference documents rather than recall it from memory alone. Every item is
a wholly original, fully self-contained scenario — no dependence on the Practice Piping
Circuit File except where explicitly tagged; all numeric inputs are invented fresh and
stated directly in the stem, except the four flange items (Q49, Q50, Q56, Q57), which draw
on the PressurePass Practice Flange Table and are tagged "(Practice Flange Table)". Every
real paragraph/section/article/table location cited in this file's 25 navigation items is
drawn EXCLUSIVELY from locations already tabled and tracked in Chapter 13's eleven structure
maps (§13.5-13.15) and itemized in `SME-PUNCHLIST-LOCATIONS.md` — no new location claims are
introduced, so no new individual SME-PUNCHLIST-LOCATIONS rows are required beyond the
existing blanket-row update (see `SME-PUNCHLIST.md` row 12, updated this task to note both
sim files draw only on already-tracked Ch 13 locations).

Final topic mix (target vs. actual, both hit exactly): navigation-style items 25,
calculation items 25, record-review/applied-judgment items 10. Total = 60. Navigation-item
document coverage: API 570 4, RP 571 1, RP 574 3, RP 576 1, RP 577 1, RP 578 1, ASME Section
V 4, ASME Section IX 1, ASME B16.5 2, ASME B31.3 5, ASME PCC-2 2 = 25 — weighted toward
B31.3 (the calculation code this exam's math is built on) and API 570 itself, mirroring Ch
13's own drill weighting. Calculation-item station coverage (Ch 12/12b's nine stations):
corrosion rate/remaining life logic (Station 1) 4, Ej/Ec quality-factor selection (Station
2) 2, pipe required-thickness/corroded MAWP (Station 3) 4, hydrostatic/pneumatic test
pressure (Station 4) 3, impact-exemption decision flow (Station 5, invented reference
table, self-contained, no [VERIFY]) 2, preheat/PWHT determination (Station 6, invented
reference table, self-contained, no [VERIFY]) 2, thermal expansion (Station 7) 2, flange
rating (Station 8, Practice Flange Table) 4, permanent-blank thickness (Station 9) 2 = 25.

Items are interleaved in mixed order (12 topic-chunks of 5) rather than blocked by
category, matching real exam-day mixing: Nav(1-5), Calc(6-10), Record-review(11-15),
Nav(16-20), Calc(21-25), Nav(26-30), Record-review(31-35), Calc(36-40), Nav(41-45),
Calc(46-50), Nav(51-55), Calc(56-60).

Correct-answer sequence (generated programmatically before drafting against the full
gameability rule set below, options placed directly at their planned letter per
convention; generator script + verification output in the Task 11 report):
DBBCACBADCAACBDBBACADCCAADDCACCDABDDCCDDABCDCADABBABCCBBDCDB
Tally: A x14 (23.3%), B x14 (23.3%), C x17 (28.3%), D x15 (25.0%) — within the ~25% band
for a 60-item file, D present at 1-in-4. Longest same-letter run = 2 (no run > 2
anywhere). Offset-match check (k=1..4): 22.0% / 13.8% / 21.1% / 25.0% — all comfortably
under the 40% defect threshold. 4-window check (strict, any-position rule): all 57
four-letter windows across the 60-item sequence are pairwise distinct — zero duplicate
windows, clearing the no-repeated-4-window requirement outright.

Tag discipline: the four original navigation items still in this file carry a bracketed
SME tag in their answer-key rationale, cross-referenced to the matching Chapter 13 map/location
they restate (no new real-fact claims). The 21 navigation items rewritten in the 2026-09
duplicate-question remediation pass (see below) carry a plain "(see Ch 13 §13.x)" pointer
to the same maps instead of a bracketed tag, so that no bracketed tag can ever reach a
reader through this file even if the strip pass is skipped; their locations are drawn from
exactly the same already-tracked Chapter 13 map rows and need no new punchlist row. Calculation items built on this book's own formulas, the Practice Weld-Joint/
Casting Quality Factor Tables, the invented Impact-Exemption Reference Table, the invented
Preheat/PWHT Requirement Table, or the Practice Flange Table carry no [VERIFY] tag — our
own construct, verified by construction, per Ch 12/12b's established convention. No
[VERIFY] tag appears on any question or option line anywhere in this file — every tag sits
in the answer-key line only, matching Book 1's own open-book sim precedent exactly
(verified against `Book-01-Vessels/manuscript/22-sim-exam-open-book.md`). No [VERIFY] tag
sits on a wrong distractor. The real-exam pacing arithmetic (3.75 h / 60 Q = 3.75 min/Q) is
derived directly from the already-tagged exam-format figures, per the same convention Ch 13
§13.2 already used, and is not re-punchlisted individually.

Numeric verification: every keyed numeric answer and every stated wrong-path distractor in
this file's 25 calculation items was computed by an independent Python script
(calc_verify.py) before finalizing the manuscript text and cross-checked against the final
printed option values; ALL-PASS confirmed, full script output in the Task 11 report. The
four flange-table items (Q49, Q50, Q56, Q57) were additionally cross-checked directly
against `19-practice-piping-file.md`'s end-of-file VALUES-INDEX comment, the book's single
source of truth for Practice Flange Table figures; all four match exactly.

Gameability self-check (measured against this saved file): length tell (keyed option
strictly longer/shorter than all three others) measured at 19/60 = 31.7% keyed-longest,
3/60 = 5.0% keyed-shortest (both under the 35% ceiling); absolutes (always/never/only/
entirely/exclusively) measured keyed=2 (3.3%) vs. distractor=9 (5.0% of 180 distractor
slots) after a light remediation pass added a couple of natural absolutes to correct
answers and reworded a couple of distractors to drop the trigger word; no numeric keyed
value is systematically the largest or middle option among the 25 calc items. All four
option lines are formatted identically in every item; every explanatory note lives in the
answer-key line only. Comment block stripped at build.

2026-09 DUPLICATE-QUESTION REMEDIATION: 21 of this file's 25 navigation items (Q1-Q4, Q16,
Q19, Q20, Q26-Q30, Q41-Q45, Q51-Q53, Q55) repeated a Chapter 13 §13.16 drill item's stem
verbatim or near-verbatim, so the book delivered 664 distinct questions against a cover and
listing claim of 685. All 21 were rewritten as fresh scenarios, deliberately routed to
Chapter 13 map rows the §13.16 drill did not already use where one was available (RP 574
injection-point / small-bore-threaded / CUI content; RP 576 Section 7; RP 577
process-overview content; RP 578 risk-ranking content; ASME Section V Articles 2, 6 and 10;
ASME Section IX QW-400; B16.5 markings and gasket-dimension content; B31.3 Table 302.3.4,
304.5.3, 345.5, 323.3/Table 323.3.5 and Chapter VI; PCC-2 Article 304). Topic mix, the
25/25/10 split, the interleave pattern and every calculation item are unchanged. The
correct-answer sequence, tally, run/offset and 4-window checks above were all recomputed
against the rewritten file.
-->

\newpage

# Simulated Exam II — Open Book, 60 Questions

## Rules of Engagement

**timer.** Set a timer for **3.75 hours (225 minutes)** [VERIFY] and do not pause it once
started — that works out to a **3.75-minute-per-question** average pacing budget [VERIFY,
arithmetic derived directly from those already-flagged exam-format figures: 3.75 hours =
225 minutes ÷ 60 questions], per Chapter 13 §13.2's own framing. Spend well under that
average on any item whose location Chapter 13 already made automatic, and bank the surplus
for the smaller number of genuinely unfamiliar lookups.

**references allowed.** This is the open-book half. If you have access to the real API
570/RP 571-574-576-577-578/ASME V/IX/B16.5/B31.3/PCC-2 documents, use them exactly as you
would on exam day. If you do not, use Chapter 13's navigation maps as your stand-in
reference set — this simulation's navigation items are built to exercise the same
location-recall skill Chapter 13 trained, using the same real documents and locations, in
new scenario wording.

**pacing discipline.** Use Chapter 13 §13.3's three moves — search-term strategy, TOC-jump
strategy, and knowing when to skip an excluded topic entirely — rather than reading a
reference document cover to cover for any single item.

**answer sheet.** Record question number and letter only, on a separate sheet, exactly as
in Exam I. Score yourself once the timer stops.

\newpage

## Exam II — Questions

**Q1.** A circuit file already holds an established corrosion rate along with the current
actual thickness and the required thickness, and the scenario asks how many years of
service the circuit has left. Which API 570 paragraph is the target?

A. API 570, 6.3.3
B. API 570, 7.1.2
C. API 570, 7.5
D. API 570, 7.2

**Q2.** A circuit's remaining life has just been recalculated, and the scenario asks which
API 570 location caps how long the owner/user may wait before the next thickness survey.
Where do you look?

A. API 570, 7.2
B. API 570, 6.3.3 and Table 1
C. API 570, 7.5
D. API 570, 7.1.2

**Q3.** A scenario describes an insulated line with a breached jacket seam and asks which
content area covers how such piping should be inspected — an inspection-practice question,
not a description of the mechanism itself. Where do you look?

A. RP 571, 3.22
B. RP 574's CUI content
C. RP 574's soil-to-air interface content
D. RP 571, Section 2

**Q4.** A scenario describes a chemical injected into a flowing process line and asks how
far along the circuit the associated inspection extent should reach. Which RP 574 content
area is the fastest route?

A. RP 574's small-bore/threaded content
B. RP 574's CML-placement content
C. RP 574's injection-point content
D. RP 574's deadleg content

**Q5.** A scenario asks a general question about calibration expectations that applies
across NDE methods, without naming a specific examination technique. Which Article
governs?

A. Article 1
B. Article 2
C. Article 7
D. Article 23, SE-797

**Q6.** A CML on a piping circuit reads 0.560 in in an earlier year and 0.480 in nine
years later. What is the corrosion rate over that interval?

A. 8.00 mil/yr
B. 10.00 mil/yr
C. 8.89 mil/yr
D. 80.00 mil/yr

**Q7.** A circuit's latest actual thickness is 0.310 in, its required minimum thickness is
0.140 in, and its established corrosion rate is 5.0 mil/yr. What is the remaining life?

A. 62.0 yr
B. 34.0 yr
C. 17.0 yr
D. 3.4 yr

**Q8.** Per the PressurePass Practice Weld-Joint Quality Factor Table (Practice Piping
Circuit File), a longitudinal seam is welded with no radiographic examination performed.
Which practice category and Ej value apply?

A. PJ-IV, Ej = 0.77
B. PJ-III, Ej = 0.87
C. PJ-II, Ej = 0.94
D. PJ-V, Ej = 0.61

**Q9.** Per the PressurePass Practice Casting Quality Factor Table (Practice Piping
Circuit File), a cast component receives only visual examination with no volumetric NDE
performed. Which practice category and Ec value apply?

A. PC-I, Ec = 1.00
B. PC-II, Ec = 0.92
C. PC-I, Ec = 0.92
D. PC-III, Ec = 0.84

**Q10.** A straight pipe section carries a design pressure of 240 psig, outside diameter
4.500 in, allowable stress 17,500 psi, weld-joint quality factor Ej = 0.90, and
temperature coefficient Y = 0.40. What is the pressure-design (required) thickness under
internal pressure only?

A. 0.0170 in
B. 0.0307 in
C. 0.0341 in
D. 0.0682 in

**Q11.** A submitted WPS lists two welding processes (SMAW for the root, GTAW for fill),
supported by two separate PQRs, base metal P-No. 1 to P-No. 1. Per this exam's Section IX
review scope, is this record set within scope?

A. No — a second process within the same WPS/PQR document pair exceeds the review scope
B. Yes — every element matches the review scope
C. Yes, provided both processes are on the approved SMAW/GTAW/GMAW/SAW list
D. No — P-No. 1 to P-No. 1 is a dissimilar base-metal joint

**Q12.** A submitted PQR lists acceptable mechanical test results but is missing a
signature and date on the PQR itself, though the WPS is fully signed and dated. Is this
record set acceptable as submitted?

A. No — an unsigned, undated PQR is a real deficiency
B. Yes — the WPS alone needs to be signed and dated, not the PQR
C. Yes — signatures and dates are editorial and excluded from review
D. No, but only because the WPS's revision level is also missing

**Q13.** A WPQ's test coupon was welded using a WPS other than the one the welder is being
qualified to produce production welds under. Is this WPQ acceptable?

A. Yes — any qualified WPS satisfies the coupon requirement, regardless of which one
B. Yes, provided the welder has ten or more years of experience
C. No — the coupon must be produced under a qualified WPS matching the intended production work, never an unrelated one
D. This scenario cannot be evaluated without a PQR present

**Q14.** A piping circuit's record file contains its original design basis and CML
thickness-survey history, but no repair/alteration history despite the circuit having
undergone two documented repairs. Is this file complete?

A. Yes — design data and survey history alone satisfy the record requirement
B. No — repair/alteration history is missing
C. This is a training-only requirement with no bearing on a real inspection program
D. Yes, provided the missing history is available verbally from whoever performed the work

**Q15.** A relief device's record shows a bench-test date but no documented basis for why
that particular servicing interval was chosen, despite the device being in known fouling
service. What gap does this record illustrate?

A. No gap — a bench-test date alone is sufficient once the device has passed its most recent test
B. The gap only matters if the device has already failed a prior test
C. This is a PMI documentation issue, not a relief-device servicing issue
D. The record lacks a documented, risk-appropriate basis for the chosen interval, not simply a test date

**Q16.** A circuit has lost measurable wall, and an engineer needs the pressure the pipe
can still carry once the metal expected to be lost before the next scheduled inspection is
also taken off. Which API 570 paragraph supplies that calculation?

A. API 570, 7.2
B. API 570, 7.5
C. API 570, 7.1.2
D. API 570, 6.3.3

**Q17.** A scenario needs to confirm repair/alteration/rerating authority content within
API 570 itself, not a calculation paragraph. Where in the document does that content
generally live?

A. Early in the document, in its definitions-and-roles area
B. Later in the document, in its repair/alteration/rerating provisions
C. ASME Section IX, the QW-300 series
D. ASME PCC-2's introductory article

**Q18.** A scenario describes high-temperature wall loss from sulfur compounds in a hot
hydrocarbon stream and asks for the fastest RP 571 paragraph. Which is it?

A. 3.61
B. 3.45
C. 3.22
D. 3.17

**Q19.** A scenario describes a threaded three-quarter-inch branch connection on a
vibration-prone pump discharge line and asks which RP 574 content area covers its
inspection practice. Where do you look?

A. RP 574's injection-point content
B. RP 574's CML-placement content
C. RP 574's small-bore/threaded content
D. RP 574's deadleg content

**Q20.** A scenario asks whether a proposed change to a welding parameter would force the
procedure to be requalified, and you first need the definition of the variable class that
decides it. Which ASME Section IX numbering series is the target?

A. The QW-400 series
B. The QW-100 series
C. The QW-200 series
D. The QW-300 series

**Q21.** A pipe section has outside diameter 6.625 in, allowable stress 16,000 psi,
weld-joint quality factor Ej = 0.85, temperature coefficient Y = 0.40, and a latest actual
thickness reading of 0.250 in. What is the MAWP at this latest reading?

A. 1245.1 psig
B. 1026.4 psig
C. 1042.2 psig
D. 1058.4 psig

**Q22.** A straight pipe section carries a design pressure of 600 psig, outside diameter
10.750 in, allowable stress 20,000 psi, weld-joint quality factor Ej = 1.00 (seamless),
and Y = 0.40. What is its pressure-design (required) thickness?

A. 0.3187 in
B. 0.1613 in
C. 0.1593 in
D. 0.0797 in

**Q23.** A circuit's MAWP is 320 psig, its allowable stress at design temperature is
17,200 psi, and its allowable stress at 100 °F test temperature is 19,800 psi. Using the
hydrostatic multiplier of 1.5, what is its hydrostatic test pressure?

A. 480.0 psig
B. 417.0 psig
C. 552.6 psig
D. 368.4 psig

**Q24.** A circuit's MAWP is 150 psig, its allowable stress at design temperature is
14,500 psi, and its allowable stress at 100 °F test temperature is 16,000 psi. Using the
hydrostatic multiplier of 1.5, what is its hydrostatic test pressure?

A. 248.3 psig
B. 225.0 psig
C. 203.9 psig
D. 165.5 psig

**Q25.** A circuit's MAWP is 380 psig. At the actual pneumatic test temperature, the
stress ratio S-test / S-design = 0.95. Using the pneumatic multiplier of 1.1, what is the
pneumatic test pressure?

A. 397.1 psig
B. 418.0 psig
C. 541.5 psig
D. 361.0 psig

**Q26.** A relief-device scenario's subject matter falls outside both the device-type
descriptions and the inspection/servicing-interval bands, yet the topic is still tested.
Which RP 576 section is the remaining in-scope location?

A. RP 576, Section 5
B. RP 576, Sections 6.1 through 6.5
C. RP 576's annexes
D. RP 576, Section 7

**Q27.** A scenario asks for a general overview of a named welding process — SMAW, GTAW,
GMAW, or SAW — rather than for a heat-treatment concept or an inspection-oversight
practice. Which RP 577 content area is the fastest route?

A. RP 577's metallurgy content
B. RP 577's inspection-guidance content
C. ASME Section IX, the QW-100 series
D. RP 577's process-overview content

**Q28.** A scenario asks which piping populations at a facility need material verification
at all, rather than how any one reading is physically taken. Which RP 578 content area
governs?

A. RP 578's method-description content
B. RP 578's program-requirements content
C. RP 578's risk-ranking content
D. API 570, Section 6

**Q29.** A scenario describes examining a piping weld for surface-breaking flaws with a
dye and a developer, and asks which Section V Article — including its mandatory
appendices — supplies the physical requirements. Which is it?

A. Article 6, liquid penetrant
B. Article 7, magnetic particle
C. Article 2, radiography
D. Article 9, visual

**Q30.** A scenario describes a piping weld examined volumetrically using penetrating
radiation, and asks which Section V Article governs. Which is it?

A. Article 23, SE-797
B. Article 9
C. Article 2
D. Article 10

**Q31.** A circuit's file documents an engineer's calculation supporting a proposed higher
rating and the owner/user's formal acceptance of that new rating, but no field
confirmation from the Authorized Piping Inspector that current condition supports it. Is
this rerate complete?

A. Yes — the engineer's calculation alone is sufficient
B. Yes — the owner/user's acceptance alone closes the loop
C. No — the inspector's field confirmation of current condition is missing
D. Yes, provided the calculation was performed within the last twelve months

**Q32.** A newly installed alloy fitting has no documented PMI verification result in its
file, despite the facility's written program requiring verification for its risk
category. What does this gap represent?

A. No gap — PMI is optional once a component passes visual inspection
B. A relief-device servicing gap, unrelated to material verification
C. A gap that only matters if the fitting later fails
D. A program-compliance gap — verification was required but not documented as performed

**Q33.** A scenario describes cracking in an austenitic stainless steel fitting in warm,
chloride-bearing service, and a technician has tentatively logged it as general
corrosion. Based on RP 571's mechanism characteristics, is that logging correct?

A. No — the described cracking pattern in this service is the signature of Chloride Stress Corrosion Cracking, not general corrosion
B. Yes — general corrosion is the correct classification for any stainless steel finding
C. Yes, provided the fitting is less than five years old
D. This cannot be determined without a metallurgical lab report

**Q34.** A circuit's four most recent readings show a corrosion rate that is decreasing at
each successive interval, from 12 mil/yr down to 4 mil/yr. Which rate should govern the
next interval decision?

A. The very first, oldest rate on record, ignoring the recent trend
B. The most recent (slowest) rate, since a genuinely improving trend should never be overridden by an older, faster average
C. An average of the fastest and slowest rates recorded
D. The fastest rate ever recorded on this CML, regardless of when

**Q35.** A repair organization completes a weld repair and submits paperwork showing the
WPS used, but the Authorized Piping Inspector's file has no record confirming the
welder's WPQ was current at the time of the repair. Is this repair record complete?

A. Yes — a WPS on file is sufficient regardless of welder qualification status
B. Yes, provided the repair passed its post-repair pressure test
C. This gap is immaterial, since welder qualification is the repair organization's internal matter only
D. No — confirmation that the welder held a current WPQ at the time of the work is missing

**Q36.** A CML reads 0.640 in at baseline and 0.616 in five years later. What is the
corrosion rate?

A. 2.400 mil/yr
B. 3.429 mil/yr
C. 6.000 mil/yr
D. 4.800 mil/yr

**Q37.** A circuit's latest actual thickness is 0.480 in, its required minimum thickness
is 0.210 in, and its established corrosion rate is 4.8 mil/yr. What is the remaining life?

A. 100.0 yr
B. 27.0 yr
C. 56.25 yr
D. 5.625 yr

**Q38.** Per the PressurePass Practice Piping Impact-Exemption Reference Table (Practice
Piping Circuit File), a circuit is Practice Exemption Class PX-2 with a governing
thickness of 0.280 in, and its intended MDMT is −40 °F. Does the reference-table lookup
alone support exemption?

A. No — a documented tested basis would still be required regardless of the table result
B. No — −40 °F is colder than the table's reference temperature
C. Yes — −40 °F is warmer than the table's −55 °F reference temperature for this class/thickness
D. Yes, but only because PX-2 is inherently exempt at every thickness

**Q39.** Per the same reference table, a circuit is Practice Exemption Class PX-1 with a
governing thickness of 0.400 in, and its intended MDMT is −35 °F. On-file records show
impact testing down to −40 °F. Does this circuit clear the impact-test exemption?

A. Yes — the table alone clears it, since −35 °F is close to the reference temperature
B. No — neither the table nor the tested basis clears it; testing is required
C. No — the tested basis does not provide adequate margin, since −40 °F is colder than the intended MDMT
D. No, the table alone doesn't clear it, but the documented tested basis (testing to −40 °F, colder than the −35 °F intended MDMT) supports exemption

**Q40.** Per the PressurePass Practice Preheat/PWHT Requirement Table (Practice Piping
Circuit File), a weld is P-No. 3 material with a governing thickness of 0.500 in. Does
this weld require preheat, and does it require PWHT?

A. No preheat required; PWHT required
B. Preheat required at 250 °F minimum; PWHT required
C. Preheat required at 175 °F minimum; PWHT required, since thickness exceeds the family trigger
D. Preheat required at 175 °F minimum; PWHT not required, since 0.500 in is below this family's 0.625 in trigger

**Q41.** A scenario asks which identifying markings a finished flange is required to carry
on the flange itself. Which B16.5 content area governs?

A. B16.5's markings content
B. Tables 7 through 22
C. Section 2 and Table 1.1-1
D. Tables 2-1.1 through 2-3.19

**Q42.** A scenario asks for the limiting dimensions of a gasket intended to seat on a
given flange. Which B16.5 content area governs?

A. Tables 7 through 22
B. B16.5's gasket-dimension content
C. Section 2 and Table 1.1-1
D. Tables 2-1.1 through 2-3.19

**Q43.** A scenario states that supplemental nondestructive examination beyond the base
requirement was performed on a longitudinal seam, and asks for the increased joint quality
factor that credit allows. Which B31.3 location supplies it?

A. B31.3, 302.3.3(b) and Table A-1A
B. B31.3, 302.3.4 and Table A-1B
C. B31.3, Table 302.3.4
D. B31.3, 304.1.1 and 304.1.2

**Q44.** A scenario asks for the required thickness of a permanent blank installed in a
process piping line. Which B31.3 paragraph governs?

A. B31.3, 304.1.1 and 304.1.2
B. B31.3, 302.3.4
C. B31.3, 345.4
D. B31.3, 304.5.3

**Q45.** A scenario asks about B31.3's own general nondestructive-examination rules for
new construction, rather than about an ASME Section V method's physical requirements. Which
part of B31.3 collects that material?

A. B31.3, Chapter V
B. B31.3, 345.4 and 345.5
C. B31.3, Chapter VI
D. B31.3, 323.2.2

**Q46.** Per the PressurePass Practice Preheat/PWHT Requirement Table, a weld is P-No. 8
(austenitic stainless) material with a governing thickness of 0.600 in. Does this weld
require preheat, and does it require PWHT?

A. Neither preheat nor PWHT is required for this family under the table
B. Preheat required at 300 °F minimum; PWHT required, since thickness exceeds 0.25 in
C. Preheat is required, but PWHT is not, regardless of thickness
D. PWHT is required, but preheat is not, since P-No. 8 has no preheat floor

**Q47.** A run of piping has a length between anchors of L = 200 ft, a temperature
coefficient alpha = 7.0 x 10^-6 in/in-°F, an installation temperature of 70 °F, and a
design operating temperature of 470 °F. What is the total thermal expansion, dL?

A. 0.56 in
B. 7.90 in
C. 67.20 in
D. 6.72 in

**Q48.** A different run has L = 90 ft, alpha = 7.3 x 10^-6 in/in-°F, installation
temperature 70 °F, and design operating temperature 600 °F. What is the total thermal
expansion, dL?

A. 4.18 in
B. 0.35 in
C. 4.73 in
D. 41.79 in

**Q49.** Per the PressurePass Practice Flange Table (Practice Flange Table), a flange is
specified Practice Group PG-A, Class 300. What is its working pressure at exactly 300 °F?

A. 574.3 psig
B. 522.6 psig
C. 459.9 psig
D. 1023.0 psig

**Q50.** Per the same table, a flange is specified Practice Group PG-B, Class 150. Its
design temperature is 350 °F, between the table's 300 °F and 400 °F rows (270.7 psig and
249.1 psig respectively). Using straight-line interpolation, what is its working pressure
at 350 °F?

A. 270.7 psig
B. 259.9 psig
C. 249.1 psig
D. 294.0 psig

**Q51.** A scenario describes a leak test performed with gas rather than liquid, and asks
which B31.3 paragraph sets out that test's own procedure. Which is it?

A. B31.3, 345.5
B. B31.3, 345.4
C. B31.3, 330
D. B31.3, 304.1.1

**Q52.** A scenario has already established that impact testing is required and now asks
for the absorbed-energy value the material must actually achieve. Which B31.3 paragraph and
table supply that floor?

A. B31.3, 323.2.2 and Figure 323.2.2A
B. B31.3, 323.3 and Table 323.3.5
C. B31.3, 330 and Table 330.1.1
D. B31.3, 302.3.4 and Table A-1B

**Q53.** A scenario describes a discrete, bounded flaw in a piping component that the
inspector expects can be fully removed by excavation and then restored by welding. Which
PCC-2 article is the fastest route?

A. Article 206
B. Article 306
C. Article 304
D. Article 101

**Q54.** A scenario describes a repaired boundary where isolating, draining, and
refilling for a pressure test is impractical. Which PCC-2 article addresses the accepted
substitute?

A. Article 501
B. Article 209
C. Article 502
D. Article 306

**Q55.** A scenario describes a piping leak test in which the component is pressurized and
a solution applied to the surface is watched for bubbles. Which Section V Article,
including its mandatory appendix, governs?

A. Article 1
B. Article 10
C. Article 23, SE-797
D. Article 2

**Q56.** Per the Practice Flange Table, a system needs at least 400 psig of rated working
pressure at 400 °F. Compare PG-A Class 300 (459.9 psig, cost index 1.00) against PG-B
Class 300 (585.4 psig, cost index 1.55) at that temperature. Which is the most
cost-effective flange that still meets the requirement?

A. PG-B Class 300, since higher pressure rating is always preferred regardless of cost
B. PG-A Class 300, since it meets the requirement at the lowest cost index
C. Neither meets the 400 psig requirement at 400 °F
D. PG-B Class 300, since PG-A's rating does not actually meet 400 psig

**Q57.** Per the Practice Flange Table's system-hydrotest rule (1.5 x the governing
flange's rated working pressure at 100 °F), what is the hydrotest target for a system
built entirely of PG-C Class 600 flanges (rated 1058.0 psig at 100 °F)?

A. 1058.0 psig
B. 705.3 psig
C. 1375.8 psig
D. 1587.0 psig

**Q58.** Per the Practice Flange Table, a system requires at least 900 psig at Class 600.
PG-A Class 600 reads 900.2 psig at 400 °F and 765.4 psig at 500 °F. To the nearest
tabulated row, what is the highest temperature at which PG-A Class 600 still meets the
900 psig requirement?

A. 300 °F
B. 500 °F
C. 400 °F
D. 600 °F

**Q59.** A spare connection needs a permanent blank sized for a design pressure of 300
psig, at a bore diameter d = 4.250 in, allowable stress S = 17,000 psi, and E = 1.00.
What is the required blank thickness, t = d x sqrt(3P / (16SE))?

A. 0.1222 in
B. 0.1411 in
C. 0.3457 in
D. 0.2445 in

**Q60.** A different spare connection needs a permanent blank at design pressure 550
psig, bore diameter d = 6.065 in, allowable stress S = 15,000 psi, and E = 0.94. What is
the required blank thickness?

A. 0.5029 in
B. 0.5187 in
C. 0.2593 in
D. 0.7335 in

\newpage

### Answer key

**Q1: D** Remaining life = API 570, 7.2 (see Ch 13 §13.5).
**Q2: B** The interval rule itself = API 570, 6.3.3 and Table 1, distinct from the 7.2 remaining-life math that feeds it (see Ch 13 §13.5).
**Q3: B** Inspection practice for CUI-susceptible piping sits in RP 574's CUI content; RP 571, 3.22 describes the mechanism, a different question (see Ch 13 §13.6 and §13.7).
**Q4: C** Injection-point circuit inspection extent sits in RP 574's injection-point content (see Ch 13 §13.7).
**Q5: A** General calibration/requirements content applicable across NDE methods sits in Article 1 [VERIFY — Ch 9 §9.1; Ch 13 §13.11].
**Q6: C** rate = (0.560 − 0.480) × 1,000 ÷ 9 = 8.89 mil/yr. Wrong paths: A = a 10-year divisor was used instead of 9; B = an 8-year divisor was used instead of 9; D = the thickness difference in mils was reported without dividing by the elapsed years.
**Q7: B** remaining life = (0.310 − 0.140) × 1,000 ÷ 5.0 = 34.0 yr. Wrong paths: A = the actual thickness alone was divided by the rate, without subtracting the required thickness; C = the rate was misread as 10 mil/yr instead of 5.0; D = the rate was misread as 50 mil/yr, a decimal-place slip.
**Q8: A** No radiographic examination of a longitudinal seam is PJ-IV, Ej = 0.77 (Practice Piping Circuit File).
**Q9: D** Visual examination only, no volumetric NDE, is PC-III, Ec = 0.84 (Practice Piping Circuit File).
**Q10: C** t = 240 × 4.500 ÷ (2 × (17,500 × 0.90 + 240 × 0.40)) = 1,080 ÷ 31,692 = 0.0341 in. Wrong paths: A = the outside diameter was mistakenly halved to a radius before use; B = the weld-joint quality factor was left at 1.00 instead of the stated 0.90; D = the factor of 2 in the denominator was dropped.
**Q11: A** This exam credits exactly one welding process per WPS/PQR/WPQ document set, with the WPS backed by exactly one matching PQR.
**Q12: A** An unsigned, undated PQR is a real deficiency; the WPQ and PQR must be signed and dated even though revision level, company name, and date are otherwise editorial.
**Q13: C** A WPQ test coupon must be produced under a qualified WPS matching the intended production work, not an unrelated qualified WPS.
**Q14: B** Repair/alteration history belongs in a circuit's record file; its absence, despite two documented repairs, is a real gap.
**Q15: D** The record lacks a documented, risk-appropriate basis for the chosen servicing interval, not simply proof a test occurred.
**Q16: B** Corroded-pipe MAWP, adjusted forward to the next scheduled inspection, = API 570, 7.5 (see Ch 13 §13.5).
**Q17: B** Repair/alteration/rerating authority content sits later in API 570, after the roles/definitions area [VERIFY — Ch 13 §13.5].
**Q18: A** Sulfidation sits at RP 571, 3.61 [VERIFY — Ch 5 §5.7; Ch 13 §13.6].
**Q19: C** Small-bore and threaded connection practice sits in RP 574's small-bore/threaded content (see Ch 13 §13.7).
**Q20: A** Essential, nonessential, and supplementary essential variable definitions sit in the QW-400 series (see Ch 13 §13.12).
**Q21: D** MAWP = 2 × 16,000 × 0.85 × 0.250 ÷ (6.625 − 2 × 0.40 × 0.250) = 6,800 ÷ 6.425 = 1,058.4 psig. Wrong paths: A = the weld-joint quality factor was left at 1.00 instead of 0.85; B = the entire Y-term correction in the denominator was dropped, using D alone; C = the factor of 2 on the Y-term was dropped, using D − Yt instead of D − 2Yt.
**Q22: C** t = 600 × 10.750 ÷ (2 × (20,000 × 1.00 + 600 × 0.40)) = 6,450 ÷ 40,480 = 0.1593 in. Wrong paths: A = the factor of 2 in the denominator was dropped; B = the pressure-times-Y correction term was dropped entirely; D = the outside diameter was mistakenly halved to a radius before use.
**Q23: C** ratio = 19,800 ÷ 17,200 = 1.15116; test pressure = 1.5 × 320 × 1.15116 = 552.6 psig. Wrong paths: A = the stress-ratio correction was omitted, using the multiplier alone; B = the ratio was inverted (S ÷ S-test instead of S-test ÷ S); D = the 1.5 multiplier was omitted, using MAWP × ratio alone.
**Q24: A** ratio = 16,000 ÷ 14,500 = 1.10345; test pressure = 1.5 × 150 × 1.10345 = 248.3 psig. Wrong paths: B = the stress-ratio correction was omitted; C = the ratio was inverted; D = the 1.5 multiplier was omitted.
**Q25: A** test pressure = 1.1 × 380 × 0.95 = 397.1 psig. Wrong paths: B = the stress ratio was omitted, using the pneumatic multiplier alone; C = the hydrostatic multiplier (1.5) was mistakenly used instead of the pneumatic multiplier (1.1); D = the multiplier was omitted, using MAWP × ratio alone.
**Q26: D** RP 576's tested scope is Sections 5, 6.1-6.5, and 7; content beyond the first two bands sits in Section 7, never in the excluded annexes (see Ch 13 §13.8).
**Q27: D** Welding-process overviews sit in RP 577's process-overview content, ahead of its inspection-guidance and metallurgy areas (see Ch 13 §13.9).
**Q28: C** Deciding what gets checked is a risk-ranking/verification-extent lookup; the method-description content answers how a reading is taken, a different question (see Ch 13 §13.10).
**Q29: A** Liquid penetrant examination, including Mandatory Appendices II and III, is Article 6 (see Ch 13 §13.11).
**Q30: C** Radiographic examination is Article 2; Article 23, SE-797 is the ultrasonic thickness pairing, not the radiographic one (see Ch 13 §13.11).
**Q31: C** A complete rerate needs the inspector's field confirmation that current condition supports the new rating, in addition to the engineer's calculation and the owner/user's acceptance.
**Q32: D** A required-but-undocumented verification is a program-compliance gap, not an acceptable absence.
**Q33: A** Cracking in warm, chloride-bearing austenitic stainless steel service is the signature of Chloride Stress Corrosion Cracking, not general corrosion.
**Q34: B** A genuinely improving (decreasing) trend should govern via its most recent, slowest rate — the mirror image of the accelerating-trend teaching, which governs on the faster short-term rate.
**Q35: D** Confirmation that the welder held a current WPQ at the time of the work belongs in the repair record; its absence is a real gap.
**Q36: D** rate = (0.640 − 0.616) × 1,000 ÷ 5 = 4.800 mil/yr. Wrong paths: A = a 10-year divisor was used instead of 5; B = a 7-year divisor was used instead of 5; C = a 4-year divisor was used instead of 5.
**Q37: C** remaining life = (0.480 − 0.210) × 1,000 ÷ 4.8 = 56.25 yr. Wrong paths: A = the actual thickness alone was divided by the rate, without subtracting the required thickness; B = the rate was misread as 10 mil/yr instead of 4.8; D = the rate was misread as 48 mil/yr, a decimal-place slip.
**Q38: C** PX-2, ≤ 0.300 in band → reference temperature −55 °F; −40 °F is warmer than −55 °F, so the table alone supports exemption.
**Q39: D** PX-1, 0.300-0.500 in band → reference temperature −10 °F; −35 °F is colder, so the table alone does not clear it, but the on-file tested basis (−40 °F, colder than the −35 °F intended MDMT) provides adequate margin and supports exemption.
**Q40: D** P-No. 3 → preheat 175 °F minimum, required regardless of thickness; PWHT trigger 0.625 in; 0.500 in is below that trigger, so PWHT is not required.
**Q41: A** Markings a finished flange must carry sit in B16.5's markings content, in neither of the two numeric table families (see Ch 13 §13.13).
**Q42: B** Limiting gasket dimensions for a given flange sit in B16.5's gasket-dimension content, not in the flange dimension tables (see Ch 13 §13.13).
**Q43: C** An increased joint quality factor earned through supplemental NDE sits at B31.3, Table 302.3.4, distinct from the baseline Ej lookup at 302.3.4 and Table A-1B (see Ch 13 §13.14).
**Q44: D** Permanent blank required thickness sits at B31.3, 304.5.3; 304.1.1 and 304.1.2 are the straight-pipe pairing, not the blank one (see Ch 13 §13.14).
**Q45: C** B31.3's general NDE rules for new construction sit in Chapter VI; Chapter V is the general welding-rules pairing (see Ch 13 §13.14).
**Q46: A** P-No. 8 requires neither a preheat floor nor a PWHT trigger under this table.
**Q47: D** dL = (200 × 12) × 7.0e-6 × (470 − 70) = 2,400 × 7.0e-6 × 400 = 6.72 in. Wrong paths: A = the feet-to-inches conversion was skipped, using 200 directly as if already in inches; B = the raw operating temperature (470 °F) was used in place of the delta-T (400 °F); C = the temperature coefficient was misread with an extra decimal place (7.0e-5 instead of 7.0e-6).
**Q48: A** dL = (90 × 12) × 7.3e-6 × (600 − 70) = 1,080 × 7.3e-6 × 530 = 4.18 in. Wrong paths: B = the feet-to-inches conversion was skipped; C = the raw operating temperature (600 °F) was used in place of the delta-T (530 °F); D = the temperature coefficient was misread with an extra decimal place.
**Q49: B** PG-A Class 300 at 300 °F = 522.6 psig, an exact tabulated row (Practice Flange Table). Wrong paths: A = the 200 °F row was read instead of 300 °F; C = the 400 °F row was read instead of 300 °F; D = the Class 600 column was read instead of Class 300.
**Q50: B** Straight-line interpolation at the temperature midpoint: (270.7 + 249.1) ÷ 2 = 259.9 psig (Practice Flange Table). Wrong paths: A = the 300 °F row was reported directly with no interpolation; C = the 400 °F row was reported directly with no interpolation; D = the wrong pair of rows (100 °F/200 °F: 300.0 and 288.0) was averaged instead of the 300 °F/400 °F pair.
**Q51: A** Pneumatic leak testing is B31.3, 345.5; 345.4 is the hydrostatic pairing (see Ch 13 §13.14).
**Q52: B** The required Charpy V-notch energy floor sits at B31.3, 323.3 and Table 323.3.5; the 323.2.2 family decides whether testing is required at all, not how much energy is needed (see Ch 13 §13.14).
**Q53: C** A discrete, bounded flaw likely fully removable points to PCC-2, Article 304, flaw excavation and weld repair (see Ch 13 §13.15).
**Q54: C** An accepted substitute where pressure testing is impractical is Article 502, NDE in lieu of pressure testing [VERIFY — Ch 11 §11.6; Ch 13 §13.15].
**Q55: B** Leak testing, including the mandatory-appendix direct-pressure bubble test, is Article 10 — one of the two Articles added for this exam's piping stack (see Ch 13 §13.11).
**Q56: B** PG-A Class 300 (459.9 psig at 400 °F, cost index 1.00) meets the 400 psig requirement at the lowest cost index of the two options (Practice Flange Table).
**Q57: D** hydrotest = 1.5 × 1,058.0 = 1,587.0 psig (Practice Flange Table). Wrong paths: A = the 1.5 multiplier was omitted; B = the multiplier was applied as division instead of multiplication; C = the 500 °F row (917.2 psig) was used instead of the required 100 °F row.
**Q58: C** PG-A Class 600 meets the 900 psig requirement at 400 °F (900.2 psig) but fails it at 500 °F (765.4 psig), making 400 °F the highest tabulated row that still clears the requirement (Practice Flange Table).
**Q59: D** t = 4.250 × sqrt(3 × 300 ÷ (16 × 17,000 × 1.00)) = 4.250 × sqrt(0.003309) = 0.2445 in. Wrong paths: A = the bore diameter was mistakenly halved to a radius before use; B = the factor of 3 in the numerator was dropped; C = 8 was used in the denominator instead of 16.
**Q60: B** t = 6.065 × sqrt(3 × 550 ÷ (16 × 15,000 × 0.94)) = 6.065 × sqrt(0.007314) = 0.5187 in. Wrong paths: A = the joint efficiency E was left at 1.00 instead of the stated 0.94; C = the bore diameter was mistakenly halved to a radius before use; D = 8 was used in the denominator instead of 16.
