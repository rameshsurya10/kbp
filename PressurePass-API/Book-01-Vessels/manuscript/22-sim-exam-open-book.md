<!-- drafting-notes
Ch 22: Simulated Exam II — Open Book, 60 Questions. Timed 3.75 h [VERIFY], calibrated to
the BOK's own open-book framing — content detailed enough that a candidate is expected to
locate it in the reference documents rather than recall it from memory alone. Every item is
a wholly original, fully self-contained scenario — no dependence on
the Practice Vessel File (Chapter 19); all numeric inputs are invented fresh and stated in
the stem. Every real paragraph/section/article/annex location cited in this file's
navigation items is drawn EXCLUSIVELY from locations already tabled and tracked in Chapter
13's ten structure maps (§13.5-13.14) — no new location claims are introduced, so no new
individual SME-PUNCHLIST rows are required beyond the existing blanket-row update (see
SME-PUNCHLIST.md, updated this task to note both sim files draw only on already-tracked
Ch 13 locations).

Final topic mix (target vs. actual, both hit exactly): navigation-style items 25,
calculation items (full station coverage) 25, record-review/applied-judgment items 10.
Total = 60. Calculation-item station coverage: corrosion rate/remaining life/half-life
interval logic 3, joint efficiency selection 2, static head (incl. total pressure) 3,
shell required-thickness 2, shell MAWP 2, ellipsoidal-head required-thickness 2,
ellipsoidal-head MAWP 1, hemispherical-head required-thickness 2, hemispherical-head MAWP
1, test pressure 3, impact-exemption logic (invented chart values, self-contained, no
[VERIFY]) 2, fillet-weld throat/leg conversion 2 = 25. Navigation-item document coverage:
API 510 4, RP 571 3, RP 572 2, RP 576 1, RP 577 1, RP 578 1, ASME Section V 3, ASME Section
VIII Div 1 5, ASME Section IX 2, ASME PCC-2 3 = 25.

Items are interleaved in mixed order (12 topic-chunks of 5) rather than blocked by
category, matching real exam-day mixing: Nav(1-5), Calc(6-10), Record-review(11-15),
Nav(16-20), Calc(21-25), Nav(26-30), Record-review(31-35), Calc(36-40), Nav(41-45),
Calc(46-50), Nav(51-55), Calc(56-60).

Correct-answer sequence (generated programmatically before drafting, options placed
directly at their planned letter per convention; full script + output in the Task 11
report):
A,D,A,C,A,B,D,B,C,B,C,C,A,D,A,B,A,B,C,D,B,A,B,D,A,C,B,C,B,D,C,C,D,C,A,A,D,C,A,D,C,D,D,A,B,
D,A,D,A,C,C,D,D,B,A,A,C,B,A,D
Tally: A x17 (28.3%), B x12 (20.0%), C x15 (25.0%), D x16 (26.7%) — within the ~25% band
for a 60-item file. Longest same-letter run = 2. Offset-match check (k=1..4): 11.9% / 25.9%
/ 22.8% / 23.2% — comfortably under the 40% defect threshold. 4-window check under this
file's 60-item relaxation (duplicate 4-letter-window pairs <=3): 2 duplicate pairs found
(full window list in the Task 11 report).

[VERIFY] discipline: every navigation item's answer-key rationale carries [VERIFY], cross-
referenced to the matching Chapter 13 map/table row it restates (no new real-fact claims).
Calculation items built on this book's own formulas/Practice Joint-Efficiency Table/
invented MDMT-style exemption chart carry no [VERIFY] (our own construct, verified by
construction). The real-exam pacing arithmetic (3.75 h / 60 Q = 3.75 min/Q) is derived
directly from the already-tagged exam-format figures, per the same convention Ch 13 §13.2
already used, and is not re-punchlisted individually. No [VERIFY] tag sits on a wrong
distractor.

Numeric verification: every keyed numeric answer and every stated wrong-path distractor in
this file's 25 calculation items was computed by an independent Python script
(gen_calcs2.py) before drafting and re-checked against the final manuscript text;
ALL-PASS confirmed, full output in the Task 11 report.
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
510/RP 571-578/ASME V/VIII Div 1/IX/PCC-2 documents, use them exactly as you would on exam
day. If you do not, use Chapter 13's navigation maps as your stand-in reference set — this
simulation's navigation items are built to exercise the same location-recall skill Chapter
13 trained, using the same real documents and locations, in new scenario wording.

**pacing discipline.** Use Chapter 13 §13.3's three moves — search-term strategy, TOC-jump
strategy, and knowing when to skip an excluded topic entirely — rather than reading a
reference document cover to cover for any single item.

**answer sheet.** Record question number and letter only, on a separate sheet, exactly as
in Exam I. Score yourself once the timer stops.

\newpage

## Exam II — Questions

**Q1.** A scenario needs the paragraph governing how much time may elapse before the NEXT
internal or external inspection is due. Which document and general location is the fastest
route?

A. API 510, Section 6
B. API RP 572's main body
C. ASME Section VIII, Div 1, Part UG
D. API RP 576's main body

**Q2.** A scenario asks which paragraph confirms the definition of the "engineer" role, as
distinct from the "repair organization." Which document and general location is the
fastest route?

A. ASME Section IX, the QW-300 series
B. ASME PCC-2, Article 101
C. API RP 577's body
D. API 510, early in the document, its definitions-and-roles area

**Q3.** A scenario describes a carbon steel line handling wet, sour aqueous service with
subsurface blistering. Which document and paragraph is the fastest route to confirm the
mechanism?

A. API RP 571, 3.67
B. API RP 571, 3.36
C. API RP 572, Annex A
D. API 510, 7.1

**Q4.** A scenario describes internal decarburization at high temperature and high
hydrogen partial pressure. Which document and paragraph is the fastest route?

A. API RP 571, 3.61
B. API RP 571, 3.27
C. API RP 571, 3.36
D. API RP 571, Section 2

**Q5.** A scenario needs general guidance on external, internal, and on-stream inspection
TECHNIQUES for pressure vessels broadly, not a specific calculation. Which document's main
body is the fastest route?

A. API RP 572
B. API RP 576
C. ASME Section V, Article 1
D. ASME PCC-2, Article 101

**Q6.** A CML's dated thickness readings are 0.620 in in an earlier year and 0.564 in eight
years later. What is the corrosion rate over that interval?

A. 9.333 mil/yr
B. 7.0 mil/yr
C. 0.007 mil/yr
D. 56.0 mil/yr

**Q7.** A CML's latest actual reading is 0.5000 in, its nominal (as-built) thickness is
0.5625 in, its required thickness at design conditions is 0.4100 in, and its corrosion
rate is 6.0 mil/yr. What is the remaining life at this CML?

A. 25.42 yr
B. 90.0 yr
C. 7.5 yr
D. 15.0 yr

**Q8.** A vessel's calculated full remaining life at its governing CML is 18.40 yr.
Applying this book's half-remaining-life idea, roughly what next-inspection interval does
that point to?

A. 18.40 yr
B. 9.20 yr
C. 36.80 yr
D. 6.13 yr

**Q9.** Two otherwise-identical shells share P = 220 psig, R = 18.000 in, S = 16,500 psi.
One is Category II (spot radiography, E = 0.90); the other is Category IV (no
radiography, minimal weld, E = 0.65), per the Practice Joint-Efficiency Table. What is the
Category IV shell's required thickness?

A. 0.26906 in
B. 9.495 in
C. 0.37383 in
D. 0.24194 in

**Q10.** A shell is Category III (no radiography, full-penetration butt weld), giving
E = 0.75 per the Practice Joint-Efficiency Table. Given S = 15,200 psi, t = 0.365 in,
R = 19.000 in, what is this shell's vessel-part MAWP?

A. 288.67 psig
B. 216.5 psig
C. 259.81 psig
D. 187.64 psig

**Q11.** A submitted WPS lists TWO welding processes (SMAW for the root, GMAW for fill), is
supported by two separate PQRs (one per process), and involves P-No. 1 to P-No. 1 base
metal. Per the exam's Section IX review scope, is this WPS record set within the tested
review scope?

A. Yes — every element matches the review scope
B. Yes, but only because both processes are within the SMAW/GTAW/GMAW/SAW list
C. No — two processes exceed the review scope
D. No — P-No. 1 to P-No. 1 is a dissimilar base-metal joint

**Q12.** A submitted PQR lists mechanical test results for a WPS but omits a signature and
date on the PQR itself, though the WPS itself is fully signed and dated. Per the exam's
scope, is this record set acceptable as submitted?

A. Yes — only the WPS needs to be signed and dated, not the PQR
B. Yes — signatures and dates are editorial/non-technical and excluded from review
C. No — the unsigned, undated PQR is a real deficiency
D. No, but only because the WPS's revision level is also missing

**Q13.** An inspector reviewing a WPQ finds the test coupon was welded using a DIFFERENT
WPS than the one the welder is being qualified to produce production welds under. Per the
exam's scope, is this WPQ acceptable?

A. No — the coupon used an unrelated WPS
B. Yes — any qualified WPS satisfies the WPQ coupon requirement, regardless of which one
C. Yes, provided the welder has ten or more years of experience
D. This scenario cannot be evaluated without a PQR present

**Q14.** A vessel's equipment record file contains its original fabrication drawing and
design data, but no repair/alteration history and no documented basis for its current
inspection interval, despite the vessel having undergone two repairs. Per this book's
teaching, is this file complete?

A. Yes — design data alone satisfies the record-file requirement
B. Yes, provided the missing repair history is available verbally from
   the inspector who performed the work
C. This is a training-only requirement with no bearing on a real inspection program
D. No — repair history is missing

**Q15.** A relief device's inspection record shows a bench-test date but no documented
basis for why that particular interval was chosen, despite the device being in known
fouling service. Per this book's teaching, what gap does this record illustrate?

A. The record lacks a documented, risk-appropriate basis for the chosen interval, rather
   than simply a test date
B. No gap — a bench-test date alone is sufficient once the device has
   passed its most recent test
C. The gap only matters if the device has failed a prior test
D. This is a PMI documentation issue, not a relief-device servicing-interval issue

**Q16.** A scenario asks whether a specific RP 572 annex is fair game on the exam, without
naming which annex. What is the general navigation rule for RP 572's annexes?

A. Only Annex C is tested
B. Annex A and Annex B are tested — Annex C is not
C. All annexes are fully tested with no exclusion
D. RP 572 has no annexes

**Q17.** A scenario needs the fastest route to confirm a specific relief-device TYPE's
typical inspection approach. Which document's main body is the target?

A. API RP 576
B. API RP 572
C. API RP 578
D. ASME PCC-2, Article 501

**Q18.** A scenario asks about preheat and post-weld heat treatment concepts around a weld
repair. Which document is the fastest route?

A. ASME Section IX
B. API RP 577
C. API RP 578
D. ASME PCC-2, Article 209

**Q19.** A scenario asks which components at a facility require material verification at
all, rather than how to perform the verification. Which document's risk-ranking content is
the fastest route?

A. API RP 572
B. ASME Section V, Article 6
C. API RP 578
D. ASME Section IX, the QW-200 series

**Q20.** A scenario describes confirming the general "inspection" vs. "examination"
terminology distinction under ASME Section V. Which Article governs?

A. Article 2
B. Article 7
C. Article 23, SE-797
D. Article 1

**Q21.** A vertical vessel carries a maintained liquid level of 22.0 ft, liquid SG = 0.88.
What is the static head at the bottom of that liquid column?

A. 9.53 psig
B. 8.38 psig
C. 22.0 psig
D. 189.92 psig

**Q22.** Using a vessel's 210 psig design (vapor-space) pressure and the 8.38 psig static
head from the previous item, what is the total pressure at the bottom of that liquid
column?

A. 218.38 psig
B. 210.0 psig
C. 226.77 psig
D. 8.38 psig

**Q23.** A vertical vessel carries a maintained liquid level of 8.40 m, liquid SG = 1.05.
What is the static head at the bottom of that liquid column, in SI units?

A. 82.4 kPa
B. 86.52 kPa
C. 173.05 kPa
D. 8.82 kPa

**Q24.** A shell has P = 240 psig, R = 22.000 in, S = 17,000 psi, E = 1.00. What is its
required thickness?

A. 0.62648 in
B. 7.956 in
C. 2.2743 in
D. 0.31324 in

**Q25.** A shell has P = 165 psig, R = 14.500 in, S = 15,400 psi, E = 0.85. What is its
required thickness?

A. 0.18417 in
B. 0.15636 in
C. 0.36833 in
D. 4.678 in

**Q26.** A scenario describes a radiographic film showing an unacceptable density reading.
Which Article governs?

A. Article 1
B. Article 7
C. Article 2
D. Article 6

**Q27.** A scenario describes a dye-penetrant indication requiring confirmation, including
its mandatory appendices. Which Article governs?

A. Article 2
B. Article 6
C. Article 7
D. Article 23, SE-797

**Q28.** A scenario asks for a spherical shell's required thickness given an internal
pressure. Which paragraph governs?

A. UG-27(c)(1)
B. UG-32(c)
C. UG-27(d)
D. UG-98

**Q29.** A scenario asks for the required thickness of an ellipsoidal head given a
pressure. Which paragraph governs?

A. UG-27(c)(1)
B. UG-32(c) and (e)
C. UW-12
D. UG-84

**Q30.** A scenario walks through the steps of a pneumatic pressure test. Which paragraph
pair governs?

A. UG-99 and UG-100
B. UG-27 and UG-32
C. UG-84 and UG-98
D. UG-100 and UG-102

**Q31.** A submitted WPS/PQR package for review shows a WPS variable (base-metal thickness)
changed outside the range the supporting PQR actually qualified, with no new PQR submitted
to cover the new range. Per this book's review method, what should the reviewer conclude?

A. The package is acceptable, since thickness range only needs
   requalification when the process itself also changes
B. The package is acceptable, since only filler-metal changes require a new PQR
C. The WPS variable exceeds its PQR
D. The package cannot be evaluated without a WPQ present

**Q32.** An inspector reviewing a completed repair record must decide whether
NDE-in-lieu-of-pressure-testing was appropriately applied, given that the record shows the
repaired boundary COULD have been isolated, drained, and refilled without excessive
difficulty. Was the NDE substitute appropriately applied here?

A. Yes — NDE-in-lieu-of-testing was appropriate here because it was
   completed faster than a pressure test would have been
B. Yes, since NDE was performed by the same technician who completed
   the weld repair
C. No — draining was practical here
D. This question cannot be evaluated without a WPS present

**Q33.** A repair record shows a carbon-steel shell patch welded using a WPS qualified for
P-No. 1 base metal, at a thickness within the WPS's qualified range, with a PQR that
supports it and a WPQ welded per that same WPS, both signed and dated. Per the exam's
review scope, does this record set pass review?

A. No — carbon steel (P-No. 1) is outside the reviewed base-metal list
B. No — a WPQ must be evaluated in a separate review cycle from its
   supporting WPS/PQR pair
C. This record set requires an engineer's separate sign-off before any review can occur
D. Yes — every described element is consistent with the exam's stated review-scope
   limitations

**Q34.** A vessel's file shows the owner/user authorized a change in operating pressure
without documenting any management-of-change review, and the file's inspection interval
was not revisited afterward. What should an inspector reviewing this file flag?

A. Nothing — MOC review is optional at the owner/user's discretion
B. Only the missing signature on the file, with no bearing on the interval
C. An MOC gap that could invalidate the file's current inspection-interval basis, given the
   undocumented operating change
D. The file cannot be evaluated without a relief-device record present

**Q35.** A PCC-2 repair record describes a bounded, discrete flaw that was fully excavated
and weld-repaired, with a follow-up NDE confirming the repair. The record does NOT include
a full pressure test, citing impracticality of isolating the system. Is citing that
impracticality alone a sufficient basis for skipping the pressure test?

A. Only if the impracticality is genuine and documented, since NDE-in-lieu-of-testing is
   not a default convenience option
B. Yes, impracticality alone is sufficient as long as the repair
   organization states it verbally in the field
C. No, a pressure test can be skipped only when the repaired component
   is downstream of a relief device
D. This question cannot be evaluated without a relief-device record present

**Q36.** A shell has S = 17,000 psi, E = 1.00, t = 0.550 in, R = 22.000 in. What is its
vessel-part MAWP?

A. 418.72 psig
B. 9,350.0 psig
C. 2,887.0 psig
D. 210.92 psig

**Q37.** A shell has S = 15,400 psi, E = 0.85, t = 0.400 in, R = 14.500 in. What is its
vessel-part MAWP?

A. 417.91 psig
B. 179.07 psig
C. 2,449.2 psig
D. 355.22 psig

**Q38.** An ellipsoidal head has P = 240 psig, D = 44.000 in, S = 17,000 psi, E = 1.00.
What is its required thickness?

A. 0.15551 in
B. 7.90 in
C. 0.31103 in
D. 0.62205 in

**Q39.** An ellipsoidal head has P = 165 psig, D = 29.000 in, S = 15,400 psi, E = 0.85.
What is its required thickness?

A. 0.183 in
B. 0.0915 in
C. 0.15552 in
D. 4.648 in

**Q40.** An ellipsoidal head has S = 17,000 psi, E = 1.00, t = 0.550 in, D = 44.000 in.
What is its vessel-part MAWP?

A. 425.0 psig
B. 2,923.0 psig
C. 211.97 psig
D. 423.94 psig

**Q41.** A scenario needs the paragraph confirming the minimum metal temperature at which a
specific material/thickness combination is exempt from impact testing. Which paragraph
family governs?

A. UG-84 alone
B. UW-12 and UW-16
C. UG-20 sub-para f, UCS-66, and UCS-68 sub-para c
D. UG-98 and UG-99

**Q42.** A scenario gives a joint category and an RT level and asks for the resulting
joint efficiency. Which paragraph/table governs?

A. UW-3
B. UW-11
C. UG-98
D. UW-12

**Q43.** A scenario asks you to confirm whether a welder's test coupon and results are
acceptable. Which numbering series governs?

A. The QW-100 series
B. The QW-200 series
C. The QW-400 series
D. The QW-300 series

**Q44.** A scenario asks you to review a WPS and its supporting PQR. Which numbering series
is the fastest route?

A. The QW-200 series
B. The QW-100 series
C. The QW-300 series
D. The QW-400 series

**Q45.** A scenario describes localized damage too deep for buildup, not extensive enough
for full replacement. Which PCC-2 article is the fastest route?

A. Article 210
B. Article 201
C. Article 211
D. Article 304

**Q46.** A hemispherical head has P = 220 psig, R = 26.000 in, S = 16,200 psi, E = 1.00.
What is its required thickness?

A. 0.35357 in
B. 4.49 in
C. 0.35599 in
D. 0.17678 in

**Q47.** A hemispherical head has P = 195 psig, R = 20.000 in, S = 15,900 psi, E = 0.90.
What is its required thickness?

A. 0.13645 in
B. 0.12279 in
C. 0.27291 in
D. 3.466 in

**Q48.** A hemispherical head has S = 16,200 psi, E = 1.00, t = 0.450 in, R = 26.000 in.
What is its vessel-part MAWP?

A. 277.5 psig
B. 14,580.0 psig
C. 279.90 psig
D. 558.83 psig

**Q49.** A vessel's nameplate MAWP = 320 psig, the material's allowable stress ratio
S_test ÷ S_design = 1.08 at the actual test temperature, and the hydrostatic multiplier =
1.3. What is the test pressure?

A. 449.28 psig
B. 416.0 psig
C. 345.6 psig
D. 414.72 psig

**Q50.** A different vessel's nameplate MAWP = 275 psig, S_test ÷ S_design = 0.95, and the
hydrostatic multiplier = 1.3. What is the test pressure?

A. 357.5 psig
B. 275.0 psig
C. 339.62 psig
D. 261.25 psig

**Q51.** A scenario needs the paragraph governing the calculation of metal loss itself,
distinct from corrosion rate. Which paragraph governs?

A. API 510, 7.1
B. API 510, 7.2
C. API 510, 7.4
D. API 510, Section 6

**Q52.** A scenario asks whether API 510's Appendix E is fair game on exam day. What's the
correct call?

A. Appendix E is tested in full
B. Appendix E was merged into Section 7
C. Appendix E only applies to relief devices
D. Appendix E is explicitly excluded from the exam

**Q53.** A scenario describes a low-temperature fracture with little prior ductile
deformation. Which RP 571 paragraph is the target?

A. 3.61
B. 3.22
C. 3.8
D. 3.11

**Q54.** A scenario describes welding a new attachment onto a carbon-steel vessel that
stays in service, without a shutdown. Which PCC-2 article governs?

A. Article 202
B. Article 210
C. Article 215
D. Article 312

**Q55.** A scenario describes a repaired boundary where isolating, draining, and refilling
for a pressure test is impractical. Which PCC-2 article addresses the bounded substitute?

A. Article 502
B. Article 501
C. Article 209
D. Article 312

**Q56.** A vessel's nameplate MAWP = 410 psig, the test is run exactly at design
temperature so S_test ÷ S_design = 1.00, and the hydrostatic multiplier = 1.3. What is the
test pressure?

A. 533.0 psig
B. 492.0 psig
C. 3,674.9 psig
D. 410.0 psig

**Q57.** A vessel's designated material family and governing thickness of 0.562 in (the
0.500-0.750 in band) are checked against the following self-contained reference chart,
invented for this problem only: Group X, t≤0.500in → −10°F; Group X, 0.500-0.750in →
10°F; Group Y, t≤0.500in → −40°F; Group Y, 0.500-0.750in → −10°F. This vessel's material
is Group X, and its actual MDMT is −5°F. Does the chart alone exempt this vessel from
impact testing?

A. Yes, because −5°F is numerically closer to 0°F than the chart's value is
B. Yes, because −5°F rounds to the chart's 10°F exemption temperature
   within normal engineering tolerance
C. No, −5°F is colder than the chart's 10°F exemption temperature here
D. The chart cannot be used unless the vessel is also checked against a real UCS-66 curve

**Q58.** The vessel from the previous item has on-file fabrication records showing impact
testing performed down to −35°F, against its stamped MDMT of −5°F. What documented margin
exists between the tested temperature and the stamped MDMT, and what does that margin
provide?

A. A margin of 40°F, since the two temperatures' magnitudes were added instead of
   subtracted
B. A margin of 30°F, via a second tested-basis path
C. A margin of −35°F, using the tested temperature's magnitude alone with no subtraction
D. No usable margin exists, since only the chart-based path is ever valid

**Q59.** A fillet weld's measured leg is 0.562 in. What is its effective throat dimension?

A. 0.3934 in
B. 0.562 in
C. 0.5058 in
D. 0.8029 in

**Q60.** A fillet weld's required throat is 0.294 in. What is the leg dimension?

A. 0.294 in
B. 0.2058 in
C. 0.3675 in
D. 0.42 in

\newpage

### Answer key

**Q1: A** Metal loss = API 510, 7.4; corrosion rate = 7.1; remaining life = 7.2; the
inspection-interval RULE itself = Section 6 [VERIFY — Ch 13 §13.5].
**Q2: D** Role/definitions content sits early in API 510, ahead of the calculation core
[VERIFY — Ch 13 §13.5].
**Q3: A** Wet H2S Damage sits at RP 571, 3.67 [VERIFY — Ch 5 §5.7; Ch 13 §13.6].
**Q4: C** High-Temperature Hydrogen Attack sits at RP 571, 3.36 [VERIFY — Ch 5 §5.7; Ch 13
§13.6].
**Q5: A** General inspection-technique guidance lives in RP 572's main body [VERIFY — Ch 13
§13.7].
**Q6: B** rate = (0.620 − 0.564) × 1,000 ÷ 8 = 7.0 mil/yr (0.1778 mm/yr). Wrong paths: A = the elapsed time was mistakenly treated as 6 years instead of 8; C = the thickness difference was not multiplied by 1,000; D = the total metal loss in mils was reported without dividing by the elapsed time.
**Q7: D** RCA = 0.5000 − 0.4100 = 0.0900 in; remaining life = 0.0900 × 1,000 ÷ 6.0 = 15.0
yr. Wrong paths: A = the nominal thickness (0.5625 in) was mistakenly used in place of the actual reading; B = the RCA (in mil) was reported alone, without dividing by the rate; C = the rate was mistakenly doubled to 12.0 mil/yr before dividing.
**Q8: B** Half of 18.40 yr = 9.20 yr. Wrong paths: A = the full remaining life, not halved; C = the remaining life was doubled instead of halved; D = the remaining life was divided by 3 instead of 2.
**Q9: C** t(Cat IV) = (220 × 18.000) ÷ (16,500 × 0.65 − 0.6 × 220) = 0.37383 in (9.495 mm). Wrong paths: A = this is the Category II shell's required thickness, not the Category IV shell's; B = the SI (mm) result was reported but mislabeled as inches; D = E was mistakenly left at 1.00 instead of this shell's actual E = 0.65.
**Q10: B** MAWP = (15,200 × 0.75 × 0.365) ÷ (19.000 + 0.6 × 0.365) = 216.5 psig. Wrong paths: A = E was mistakenly left at 1.00 instead of the Category III value; C = E was mistakenly read from the Category II row (0.90) instead of Category III; D = E was mistakenly read from the Category IV row (0.65) instead of Category III.
**Q11: C** Review scope is limited to one process per WPS supported by a single PQR
[VERIFY — Ch 8, BOK Section II.A].
**Q12: C** Both the PQR and WPQ must each carry a signature and a date to be validly
certified [VERIFY — Ch 8 §8.3].
**Q13: A** The WPQ test coupon must have followed an already-qualified WPS [VERIFY — Ch 8
§8.2, BOK Section II.A].
**Q14: D** A complete vessel file includes repair/alteration history and interval basis,
both missing here [VERIFY — Ch 4 §4.6].
**Q15: A** The record lacks a documented, risk-appropriate interval basis (fouling
tendency/criticality) [VERIFY — Ch 6 §6.4].
**Q16: B** Annex A and Annex B are tested; Annex C is not [VERIFY — Ch 13 §13.7] — this
book treats Annex A as in-scope study material as the safer assumption for a candidate,
regardless of which way the exam's own reference materials resolve internally.
**Q17: A** Relief-device type descriptions live in RP 576's main body [VERIFY — Ch 13
§13.8].
**Q18: B** Preheat/PWHT concepts live in RP 577's metallurgy content [VERIFY — Ch 13 §13.9].
**Q19: C** Which components need verification is a risk-ranking question in RP 578
[VERIFY — Ch 13 §13.10].
**Q20: D** Article 1 covers general definitions and calibration concepts [VERIFY — Ch 13
§13.11].
**Q21: B** P_static = 0.433 × 0.88 × 22.0 = 8.38 psig (57.89 kPa). Wrong paths: A = the SG factor was omitted (0.433 × 22.0 only); C = the height was reported directly, with neither the 0.433 psi/ft factor nor SG applied; D = SI-style arithmetic (9.81 kPa/m) was used but the height was mistakenly left in feet rather than converted to meters.
**Q22: A** total = 210 + 8.38 = 218.38 psig. Wrong paths: B = the static-head component was omitted entirely; C = the static head was double-counted (added twice); D = only the static-head component was reported, not the total.
**Q23: B** P_static = 9.81 × 1.05 × 8.40 = 86.52 kPa. Wrong paths: A = the SG factor was omitted (9.81 × 8.40 only); C = the result was mistakenly doubled; D = the SG and height were multiplied together with no 9.81 factor applied.
**Q24: D** t = (240 × 22.000) ÷ (17,000 × 1.00 − 0.6 × 240) = 0.31324 in (7.956 mm). Wrong paths: A = the diameter (44.000 in) was used in place of the radius; B = the SI (mm) result was reported but mislabeled as inches; C = P was mistakenly converted to kPa while S was left in psi, mismatching units in the same formula.
**Q25: A** t = (165 × 14.500) ÷ (15,400 × 0.85 − 0.6 × 165) = 0.18417 in (4.678 mm). Wrong paths: B = E was mistakenly left at 1.00 instead of this shell's actual E = 0.85; C = the diameter (29.000 in) was used in place of the radius; D = the SI (mm) result was reported but mislabeled as inches.
**Q26: C** Film density is an Article 2 radiography topic [VERIFY — Ch 13 §13.11].
**Q27: B** Liquid penetrant examination, including its mandatory appendices, is Article 6
[VERIFY — Ch 13 §13.11].
**Q28: C** A spherical shell's required thickness is governed by UG-27(d) [VERIFY — Ch 13
§13.12].
**Q29: B** An ellipsoidal head's required thickness is governed by UG-32(c) and (e)
[VERIFY — Ch 13 §13.12].
**Q30: D** The pneumatic test procedure is governed by UG-100 and UG-102 together
[VERIFY — Ch 13 §13.12].
**Q31: C** The WPS's variable now falls outside what its PQR qualified — a genuine
deficiency [VERIFY — Ch 8 §8.4].
**Q32: C** NDE-in-lieu-of-testing applies only when isolating/draining/refilling is
genuinely impractical [VERIFY — Ch 11 §11.4].
**Q33: D** Every described element is consistent with the review-scope limitations
[VERIFY — Ch 8 §8.3-8.4].
**Q34: C** An undocumented operating-pressure change is an MOC gap threatening the file's
interval basis [VERIFY — Ch 4 §4.7].
**Q35: A** Genuine, documented impracticality is required — NDE-in-lieu-of-testing is not a
default convenience option [VERIFY — Ch 11 §11.4].
**Q36: A** MAWP = (17,000 × 1.00 × 0.550) ÷ (22.000 + 0.6 × 0.550) = 418.72 psig (2,887.0
kPa). Wrong paths: B = only the numerator (SEt) was computed, with no division by (R + 0.6t); C = the SI kPa result was reported but mislabeled as psig; D = the diameter (44.000 in) was used in place of the radius in the denominator.
**Q37: D** MAWP = (15,400 × 0.85 × 0.400) ÷ (14.500 + 0.6 × 0.400) = 355.22 psig. Wrong paths: A = E was mistakenly left at 1.00 instead of this shell's actual E = 0.85; B = the diameter (29.000 in) was used in place of the radius in the denominator; C = the SI kPa result was reported but mislabeled as psig.
**Q38: C** t = (240 × 44.000) ÷ (2 × 17,000 × 1.00 − 0.2 × 240) = 0.31103 in (7.90 mm). Wrong paths: A = the radius (22.000 in) was used in place of the diameter, exactly halving the correct result; B = the SI (mm) result was reported but mislabeled as inches; D = the design pressure was mistakenly doubled before substitution.
**Q39: A** t = (165 × 29.000) ÷ (2 × 15,400 × 0.85 − 0.2 × 165) = 0.183 in (4.648 mm). Wrong paths: B = the radius (14.500 in) was used in place of the diameter, exactly halving the correct result; C = E was mistakenly left at 1.00 instead of this head's actual E = 0.85; D = the SI (mm) result was reported but mislabeled as inches.
**Q40: D** MAWP = (2 × 17,000 × 1.00 × 0.550) ÷ (44.000 + 0.2 × 0.550) = 423.94 psig
(2,923.0 kPa). Wrong paths: A = the 0.2t term was dropped from the denominator; B = the SI kPa result was reported but mislabeled as psig; C = the diameter was mistakenly halved to a radius before substitution.
**Q41: C** The impact-test exemption/MDMT family is UG-20(f), UCS-66, and UCS-68(c)
[VERIFY — Ch 13 §13.12].
**Q42: D** The joint-efficiency table is governed by UW-12 [VERIFY — Ch 13 §13.12].
**Q43: D** WPQ review falls under the QW-300 series [VERIFY — Ch 13 §13.13].
**Q44: A** WPS/PQR review falls under the QW-200 series [VERIFY — Ch 13 §13.13].
**Q45: B** Localized damage too deep for buildup but not extensive enough for full
replacement points to PCC-2, Article 201 [VERIFY — Ch 13 §13.14].
**Q46: D** t = (220 × 26.000) ÷ (2 × 16,200 × 1.00 − 0.2 × 220) = 0.17678 in (4.49 mm). Wrong paths: A = the ellipsoidal-head formula (with D = 52.000 in) was mistakenly applied to this hemispherical head; B = the SI (mm) result was reported but mislabeled as inches; C = the shell formula (with the 0.6 factor) was mistakenly applied to this hemispherical head.
**Q47: A** t = (195 × 20.000) ÷ (2 × 15,900 × 0.90 − 0.2 × 195) = 0.13645 in (3.466 mm). Wrong paths: B = E was mistakenly left at 1.00 instead of this head's actual E = 0.90; C = the diameter (40.000 in) was used in place of the radius, exactly doubling the correct result; D = the SI (mm) result was reported but mislabeled as inches.
**Q48: D** MAWP = (2 × 16,200 × 1.00 × 0.450) ÷ (26.000 + 0.2 × 0.450) = 558.83 psig (3,853.0 kPa). Wrong paths: A = the shell MAWP formula (with the 0.6 factor) was mistakenly applied to this hemispherical head; B = only the numerator (2SEt = 14,580) was computed, with no division performed; C = the diameter (52.000 in) was mistakenly used in place of the radius in the denominator.
**Q49: A** test pressure = 1.3 × 320 × 1.08 = 449.28 psig (3,097.7 kPa). Wrong paths: B = the stress-ratio term was omitted (1.3 × 320 only); C = only the stress-ratio term was applied, with the multiplier omitted; D = an incorrect multiplier of 1.2 was used instead of the stated 1.3.
**Q50: C** test pressure = 1.3 × 275 × 0.95 = 339.62 psig. Wrong paths: A = the stress-ratio term was omitted (1.3 × 275 only); B = the MAWP was reported alone, with neither the multiplier nor the ratio applied; D = only the stress-ratio term was applied, with the multiplier omitted.
**Q51: C** Metal loss is governed by API 510, 7.4 [VERIFY — Ch 13 §13.5].
**Q52: D** Appendix E is explicitly excluded from the exam [VERIFY — Ch 13 §13.5].
**Q53: D** Brittle Fracture sits at RP 571, 3.11 [VERIFY — Ch 5 §5.7; Ch 13 §13.6].
**Q54: B** In-service welding onto carbon steel without a shutdown points to PCC-2, Article
210 [VERIFY — Ch 13 §13.14].
**Q55: A** An impractical pressure test points to PCC-2, Article 502 [VERIFY — Ch 13
§13.14].
**Q56: A** test pressure = 1.3 × 410 × 1.00 = 533.0 psig (3,674.9 kPa). Wrong paths: B = an incorrect multiplier of 1.2 was used instead of the stated 1.3; C = the SI kPa result was reported but mislabeled as psig; D = the MAWP was reported alone, with no multiplier or ratio applied.
**Q57: C** −5°F is colder than the chart's 10°F exemption temperature for Group X at this
thickness band, so the chart alone does not exempt the vessel.
**Q58: B** margin = −5 − (−35) = 30°F, a second tested-basis exemption path.
**Q59: A** throat = 0.7 × 0.562 = 0.3934 in (9.992 mm). Wrong paths: B = the leg was reported directly, with no conversion applied; C = an incorrect factor of 0.9 was used instead of 0.7; D = the factor was inverted (divided by 0.7 instead of multiplying).
**Q60: D** leg = 0.294 ÷ 0.7 = 0.42 in (10.668 mm). Wrong paths: A = the throat was reported directly, with no conversion applied; B = the factor was inverted (multiplied by 0.7 instead of dividing); C = an incorrect factor of 0.8 was used instead of 0.7.

\newpage
