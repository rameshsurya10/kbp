<!-- drafting-notes
Ch 12: Calculation Bench I — The Big Four. Part 3 opener. Covers BOK Section I stations 1-4
(corrosion rate/remaining life/RCA/inspection intervals; joint efficiency selection; static
head; internal pressure for cylindrical shells + ellipsoidal/hemispherical heads, both
directions, both unit systems). Every formula is taught in fully original wording — no API
510/ASME VIII text reproduced, no "shall be"/"shall not" language, no code table rows copied
(the joint-efficiency and MDMT tables used here are this book's own Appendix-A "Practice"
tables, already established and disclaimed in 19-practice-vessel-file.md). All Practice
Vessel File ("PVF") worked examples and drill items are tagged "(Practice Vessel File)" and
were cross-checked word-for-word against that file's end-of-file VALUES-INDEX comment before
drafting; a standalone Python verification script (Task 9 report) independently recomputed
every worked-example result, every drill's keyed answer, AND every distractor's stated wrong
path, for both this file and 12b, ending in an explicit ALL-PASS.

[VERIFY] tags in this chapter (each carries a new SME-PUNCHLIST.md row): the half-remaining-
life interval-cap tie-back to Ch 3 (no new cap digit introduced here); the "which rate
governs when short-term and long-term corrosion rates disagree" teaching convention; weld
joint categories as location families (A/B/C/D); the seamless-head/shell joint-efficiency
treatment; the welded-pipe/tubing joint-efficiency treatment; the vessel-MAWP-vs-vessel-part-
MAWP distinction; the real exam's SG = 1.0 static-head default (contrasted with this book's
own SG = 1.02 practice value on V-103, which needs no VERIFY since it is PVF-original); the
maximum-vessel-MAWP-from-part-MAWPs-and-elevations method. No [VERIFY] tag sits on a
Practice Vessel File value (verified by construction against the VALUES-INDEX) or on any
drill distractor.

Conversions used throughout, matching 19-practice-vessel-file.md: 1 in = 25.4 mm;
1 psi = 6.894757 kPa; 1 ft = 0.3048 m.

45 drill Qs (stems-only), by station: Station 1 (corrosion rate/remaining life/RCA/interval
logic) Q1-12; Station 2 (joint efficiency selection) Q13-22; Station 3 (static head) Q23-30;
Station 4 (internal pressure, shells + heads, both directions/units) Q31-45. Correct-answer
sequence (generated programmatically, periodicity-checked before drafting; re-shuffled
post-review via content swaps at Q5/Q8/Q24 to eliminate three repeated 4-letter windows;
options placed directly at their planned letter, per convention):
D,C,B,C,A,B,C,C,B,C,B,D,A,C,A,A,D,A,A,B,B,D,C,D,D,A,B,C,B,B,C,D,B,A,B,C,D,C,D,C,A,D,D,A,C
Tally: A x10 (22.2%), B x11 (24.4%), C x13 (28.9%), D x11 (24.4%). Longest same-letter run =
2. Offset-periodicity check (k=1..4): 15.9% / 25.6% / 31.0% / 14.6% — all under the 40%
defect threshold. Zero repeated 4-letter windows at ANY pair of positions (stricter than
the adjacent-block rule). Full script output in the Task 9 report. No API 510/ASME text
quoted or closely paraphrased anywhere. Comment stripped at build.
-->

\newpage

# Part 3 · The Calculation Bench

# Chapter 12 · Calculation Bench I — The Big Four

Everything up to this point has been reading, recognizing, and reasoning. This chapter and
the next ask you to compute. Four stations here — corrosion rate and remaining life, joint
efficiency selection, static head, and internal pressure — cover the calculations the BOK
lists as the most heavily and most reliably tested arithmetic on the closed-book half of the
exam. Work every example by hand before checking the worked solution. A formula you have
only read is not the same as a formula you have used.

Every numeric input in every drill below is stated in the problem itself. Items tagged
**(Practice Vessel File)** draw their numbers from Appendix A (Chapter 19) — restate those
values as you work the problem; do not flip back and forth. All other items invent their own
self-contained numbers.

## 12.1 Station 1 — Corrosion Rate, Remaining Life & Inspection Intervals

**what it is.** Four related numbers come from the same handful of thickness readings:
**corrosion rate** (how fast a location is losing metal), **metal loss** (how much it has
already lost), **remaining corrosion allowance** (how much of the original design margin is
left), and **remaining life** (how many years until that location reaches its bare required
thickness at the current rate). Chapter 3 already taught the *logic* of turning a remaining-
life figure into an inspection interval — this station supplies the arithmetic that logic
runs on.

**metal loss.** The simplest of the four: an earlier thickness reading minus a later one.
Nothing more — no time, no rate, just how much wall thickness disappeared between two dates.

**corrosion rate.** Take two dated readings at the *same* condition-monitoring location, find
how much thickness was lost between them, and divide by the years elapsed:

> **rate (mils/yr) = (earlier reading − later reading) × 1,000 ÷ years elapsed** [readings in
> inches]
> **rate (mm/yr) = (earlier reading − later reading) ÷ years elapsed** [readings in mm]

A single pair of readings gives a **short-term rate** — the trend over just that one
interval. Stringing together every reading since baseline gives a **long-term rate** — the
average trend over the location's whole service history. The two usually agree closely on a
steady, well-behaved corrosion mechanism; when they diverge, this station's default teaching
convention is to govern on **whichever of the two is more conservative — the faster,
worse-case rate** — rather than automatically favoring one over the other [VERIFY the exact
governing-rate rule against API 510's own guidance]. Using an isolated, unusually low
short-term rate to justify a longer interval, while ignoring a faster long-term trend (or
the reverse), is exactly the kind of shortcut this convention guards against.

**remaining corrosion allowance (RCA).** The unused portion of the original design margin,
right now:

> **RCA = t\_actual − t\_required**

where t\_actual is the latest field reading and t\_required is the bare minimum thickness the
internal-pressure formula demands at design conditions (Station 4 computes t\_required; this
station borrows the result). RCA is *not* the same number as the corrosion allowance (CA)
stamped on the nameplate — CA is the original margin as designed; RCA is whatever fraction of
it is still unconsumed today.

**remaining life.** How many more years the current corrosion rate can run before the
location reaches t\_required:

> **remaining life (yr) = RCA ÷ corrosion rate = (t\_actual − t\_required) × 1,000 ÷ rate
> (mils/yr)** [inches]; the equivalent mm/(mm/yr) division works the same way in SI.

**why it matters.** Every one of these numbers feeds directly into the interval logic Chapter
3 already taught: the calculated remaining life is the number a half-remaining-life interval
is measured against, and the maximum interval cap Chapter 3 describes still applies on top of
that half-life figure [VERIFY].

**on the test.** Watch for which thickness reading a problem wants — nominal (as-built),
actual (latest field reading), or required. Using the wrong one of the three is the single
most common calculation-bench error on this station.

**memory hook.** **Metal loss is what's gone. Corrosion rate is how fast. RCA is what's
left of the margin. Remaining life is how long that margin lasts at that rate.**

### Worked Example 1 — Corrosion rate and remaining life, a clean baseline vessel (Practice Vessel File)

V-101 (No. 1 Feed Knockout Drum), CML-1, shell girth seam. Readings: 2009 (baseline) 0.500 in
(12.700 mm); 2014 0.475 in (12.065 mm); 2019 0.450 in (11.430 mm); 2024 0.425 in
(10.795 mm). Design: P = 250 psig (1,723.7 kPa), R = 24.000 in (609.6 mm), S = 17,500 psi
(120.7 MPa), E = 1.00, CA = 0.125 in (3.175 mm).

**corrosion rate, 2009–2014.** rate = (0.500 − 0.475) × 1,000 ÷ 5 = **5.000 mil/yr**
(SI: (12.700 − 12.065) ÷ 5 = **0.127 mm/yr**). The 2014–2019 and 2019–2024 intervals repeat
the identical 5.000 mil/yr — a clean, well-behaved rate with short-term and long-term in
full agreement.

**t\_required, shell (Station 4's formula, borrowed here).** t = PR ÷ (SE − 0.6P) =
(250 × 24) ÷ (17,500 × 1.00 − 0.6 × 250) = 6,000 ÷ 17,350 = **0.34582 in (8.784 mm)**.

**remaining corrosion allowance, 2024.** RCA = 0.425 − 0.34582 = **0.07918 in (79.18 mil,
2.011 mm)**.

**remaining life.** = 0.07918 × 1,000 ÷ 5.000 = **15.84 yr** (SI cross-check: 2.011 mm ÷
0.127 mm/yr = 15.83 yr — the small difference is ordinary mm-rounding, not a second answer).

### Worked Example 2 — A short-remaining-life vessel and the half-remaining-life idea (Practice Vessel File)

V-105 (Caustic Wash Drum), CML-1, shell lower course. Readings: 2015 (baseline) 0.375 in;
2019 0.315 in; 2023 0.255 in; 2025 0.225 in. Design: P = 150 psig, R = 20.000 in, S =
15,800 psi, E = 1.00.

**corrosion rate.** Every interval computes to a clean **15.000 mil/yr** — a deliberately
aggressive, but internally consistent, rate.

**t\_required, shell.** t = (150 × 20) ÷ (15,800 × 1.00 − 0.6 × 150) = 3,000 ÷ 15,710 =
**0.19096 in**.

**remaining life.** = (0.225 − 0.19096) × 1,000 ÷ 15.000 = **2.27 yr** — short enough that
this CML, not CML-2, governs D-105's whole inspection program.

**applying Chapter 3's half-remaining-life idea.** The next internal inspection is not set at
the full 2.27 yr; it is set at roughly **half** of that — about **1.13–1.14 yr (~14
months)** — so a worse-than-expected rate is caught well before the location actually reaches
t\_required. That half-life figure would then still be checked against Chapter 3's maximum
interval cap before being finalized [VERIFY].

### Worked Example 3 — Long-term vs. short-term rate on a horizontal vessel (Practice Vessel File)

V-102 (Reactor Effluent Exchanger Shell), CML-2, shell bottom (6 o'clock, water-wetted).
Readings: 2012 (baseline) 0.625 in; 2017 0.601 in; 2021 0.582 in; 2025 0.567 in. Design:
P = 400 psig, R = 18.000 in, S = 15,000 psi, E = 0.90.

**short-term rates.** 2012–2017: (0.625−0.601)×1,000÷5 = 4.800 mil/yr. 2017–2021:
(0.601−0.582)×1,000÷4 = 4.750 mil/yr. 2021–2025: (0.582−0.567)×1,000÷4 = 3.750 mil/yr — a
visibly slowing trend at the most recent interval.

**long-term average rate.** = (0.625 − 0.567) × 1,000 ÷ 13 = **4.462 mil/yr**.

**t\_required, shell.** t = (400 × 18) ÷ (15,000 × 0.90 − 0.6 × 400) = 7,200 ÷ 13,260 =
**0.54299 in**.

**remaining life, governed on the more conservative rate (this station's default
convention).** Here the long-term average (4.462 mil/yr) is faster than the latest
short-term interval (3.750 mil/yr), so the long-term figure is the more conservative
choice and governs: (0.567 − 0.54299) × 1,000 ÷ 4.462 = **5.38 yr**.

**why not the latest short-term rate?** Using 3.750 mil/yr instead would give (0.567 −
0.54299) × 1,000 ÷ 3.750 = 6.40 yr — a longer, more optimistic interval built on a single
recent, slowing reading rather than the worse-case rate available. This station's default
governs on whichever rate is more conservative precisely to avoid that kind of optimistic
cherry-picking; here that happens to be the long-term figure, but a scenario where the
short-term rate is the faster one would flip which figure governs.

### Station 1 Drill — Corrosion Rate, Remaining Life & Inspection Intervals

**Q1.** What does a corrosion rate calculated from two dated thickness readings represent?

A. The vessel's total original design margin
B. The vessel's remaining corrosion allowance
C. The vessel's calculated remaining life, not its corrosion rate
D. The average rate at which wall thickness has been lost between the two readings

**Q2.** V-104's CML-1 (shell, top) reads 0.4175 in (10.605 mm) in 2019 and 0.4015 in
(10.198 mm) in 2023 (Practice Vessel File). What is the corrosion rate over that interval?

A. 0.004 mil/yr
B. 3.200 mil/yr
C. 4.000 mil/yr
D. 16.000 mil/yr

**Q3.** V-106's CML-1 (shell) reads 0.3125 in in 2013 and 0.2765 in in 2025 (Practice Vessel
File). What is the total metal loss over that span?

A. 0.2765 in
B. 0.0360 in
C. 3.00 mil/yr
D. 0.3125 in

**Q4.** V-107's CML-1 reads 0.3475 in in 2025 (Practice Vessel File), and its shell's
required thickness at design conditions computes to 0.29511 in. What is the remaining
corrosion allowance at this CML?

A. 0.3475 in
B. 0.29511 in
C. 0.05239 in
D. 0.125 in

**Q5.** Per this station's teaching, when a location's short-term and long-term corrosion
rates disagree, which one generally governs, as this book's default teaching convention
[VERIFY the exact governing-rate rule against API 510's own guidance]?

A. Whichever of the two rates is more conservative — the faster, worse-case rate
B. The first interval measured after baseline, regardless of any later trend
C. The average of only the two oldest readings on file
D. The fastest short-term interval ever recorded, regardless of the current trend

**Q6.** Using V-102 CML-2's long-term average rate of 4.462 mil/yr, a required shell
thickness of 0.54299 in, and a latest actual reading of 0.567 in (Practice Vessel File),
what is the remaining life at this CML?

A. 6.40 yr
B. 5.38 yr
C. 16.62 yr
D. 44.66 yr

**Q7.** V-105 CML-1's remaining life computes to 2.27 yr (Practice Vessel File, Worked
Example 2). Applying Chapter 3's half-remaining-life idea, roughly what next-inspection
interval does that point to?

A. 2.27 yr
B. 4.54 yr
C. 1.13–1.14 yr
D. 0.00 yr

**Q8.** After computing a half-remaining-life interval, what additional check does Chapter
3's interval logic require before that interval is finalized?

A. The computed interval should automatically be doubled
B. No further check is needed once the half-life arithmetic is complete
C. Checking the half-life interval against Chapter 3's maximum interval cap [VERIFY]
D. The cap applies only to zero-rate vessels

**Q9.** V-104 CML-2 (head) shows a clean 3.000 mil/yr rate, a required head thickness of
0.33608 in, and a latest actual reading of 0.4045 in (Practice Vessel File). What is the
remaining life at this CML?

A. 13.40 yr
B. 22.81 yr
C. 0.33608 in
D. 3.000 mil/yr

**Q10.** An inspector computes a location's remaining life using the vessel's **nominal
(as-built)** thickness in place of the latest actual field reading. What error does this
introduce?

A. No error — nominal and actual thickness are interchangeable in this formula
B. It understates the true remaining life
C. It overstates remaining life
D. The calculation becomes mathematically undefined

**Q11.** Why does the remaining-life formula use the **latest** actual reading rather than
the baseline reading?

A. The baseline reading reflects equipment calibration more precisely than a later reading
B. The latest reading reflects current condition
C. The choice of reading makes no difference to the computed result
D. Regulations require averaging every reading ever taken into a single figure before use

**Q12.** V-103 CML-1's long-term average rate is 2.643 mil/yr, its shell's required
thickness is 0.34496 in, and its latest actual reading is 0.463 in (Practice Vessel File).
What is the remaining life at this CML?

A. 15.84 yr
B. 8.49 yr
C. 205.01 yr
D. 44.66 yr

### Station 1 Answer key

**Q1: D** Corrosion rate is the average metal-loss rate between two dated readings, used to
project future loss.  
**Q2: C** rate = (0.4175 − 0.4015) × 1,000 ÷ 4 = 4.000 mil/yr (0.102 mm/yr). Wrong paths: A = the thickness difference was not multiplied by 1,000; B = the interval was mistakenly treated as 5 years instead of 4; D = the total metal loss in mils was reported without dividing by the elapsed time.  
**Q3: B** metal loss = 0.3125 − 0.2765 = 0.0360 in (36.0 mil, 0.914 mm). Wrong paths: A = only the latest reading was reported, with no subtraction performed; C = the metal loss was divided by the 12-year span, confusing loss with rate; D = only the baseline reading was reported, with no subtraction performed.  
**Q4: C** RCA = 0.3475 − 0.29511 = 0.05239 in (52.39 mil, 1.331 mm). Wrong paths: A = the actual reading was reported alone, with no subtraction performed; B = the required thickness was reported alone, with no subtraction performed; D = this is V-107's original nameplate corrosion allowance, not its *remaining* corrosion allowance today.  
**Q5: A** Whichever rate is more conservative (faster/worse-case) governs by default, not
an automatic preference for either the long-term or short-term figure [VERIFY].  
**Q6: B** remaining life = (0.567 − 0.54299) × 1,000 ÷ 4.462 = 5.38 yr, using the more
conservative of the two rates (here, the long-term average at 4.462 mil/yr, which is
faster than the latest short-term rate). Wrong paths: A = this uses the slower recent
short-term rate (3.750 mil/yr) instead of the more conservative figure; C = this is CML-1's remaining life on this same vessel, not CML-2's; D = this is a different vessel's (V-103's) remaining life entirely.  
**Q7: C** Half of 2.27 yr is roughly 1.13–1.14 yr. Wrong paths: A = the full remaining life, not halved; B = double the remaining life, not half; D = misreading "half" as meaning immediate reinspection.  
**Q8: C** The computed half-life must still be checked against the maximum interval cap
[VERIFY].  
**Q9: B** remaining life = (0.4045 − 0.33608) × 1,000 ÷ 3.000 = 22.81 yr. Wrong paths: A = this is CML-1's (shell's) remaining life on this same vessel, not CML-2's; C = this restates the required thickness, not a remaining-life figure; D = this restates the corrosion rate, not a remaining-life figure.  
**Q10: C** Nominal thickness ignores metal already lost, so it overstates remaining life.  
**Q11: B** The latest reading is the vessel's actual current condition — the correct
starting point.  
**Q12: D** remaining life = (0.463 − 0.34496) × 1,000 ÷ 2.643 = 44.66 yr. Wrong paths: A = this is V-101's remaining life, a different vessel entirely; B = this is V-105 CML-2's remaining life, a different vessel entirely; C = this is V-103's OWN bottom hemispherical head (CML-2), not the shell CML-1 this question asks about.

\newpage

## 12.2 Station 2 — Joint Efficiency Selection

**what it is.** A weld joint's **joint efficiency (E)** is a fraction — at most 1.00 — that
credits how completely a weld was examined. A joint with full radiographic examination along
its entire length earns full credit; a joint examined only at intervals, or not examined at
all, earns less. E is selected, not calculated, by matching a joint's **category** (a
location family describing where on the vessel the joint sits) and its **radiographic
examination level** to a table [VERIFY the exact category boundaries and RT-level
definitions against current code]. This book's own **Practice Joint-Efficiency Table**
(Chapter 19, Appendix A.2) is the stand-in this station's drills use.

**weld joint categories.** This station teaches the letters A/B/C/D as **location families**
— which general zone of the vessel a joint sits in (for example, a vessel's main shell seams
sit in one family, while joints around a head or a nozzle attachment sit in others) — not a
quality grade and not the four RT levels themselves [VERIFY the specific boundaries of each
category against current code]. Category and RT level are two separate inputs that combine
to select one E value.

**radiographic examination level.** Three general levels recur across this station's
practice table: **full** (the entire length of the joint examined), **spot** (the joint
examined only at intervals), and **none** (no radiographic credit taken). More complete
coverage generally earns a higher E, up to a maximum of 1.00 for full radiography.

**the PressurePass Practice Joint-Efficiency Table (from Chapter 19).**

| Practice category | RT basis | E |
|---|---|---|
| Category I | Full radiography | 1.00 |
| Category II | Spot radiography | 0.90 |
| Category III | No radiography, full-penetration butt weld | 0.75 |
| Category IV | No radiography, minimal/single-welded joint | 0.65 |

**seamless sections.** A seamless head or shell section has no weld seam to examine at all,
so it is generally assigned its own joint-efficiency treatment rather than being run through
the same RT-level table built for welded joints [VERIFY the exact seamless-joint-efficiency
provision against current code].

**welded pipe and tubing.** Welded pipe or tubing likewise carries its own joint-efficiency
treatment, distinct from the shell-plate RT-level table, reflecting how that product form's
seam is manufactured and examined [VERIFY the exact welded-pipe/tubing joint-efficiency
provision against current code].

**why it matters — how E feeds Station 4.** E is not an end in itself. Once selected, it
plugs directly into every required-thickness and vessel-part-MAWP formula in Station 4 below
— for both shells and heads. A lower E always demands more metal for the same pressure,
because a less-completely-examined weld is credited with less strength.

**on the test.** Match the joint's category and RT level to the table first; only then carry
that E into whichever internal-pressure formula the problem is really testing.

**memory hook.** **Category tells you WHERE the joint is. RT level tells you HOW WELL it was
checked. Together they pick E — and E is what Station 4's formulas actually use.**

### Worked Example — What a lower E costs in required thickness

Two otherwise-identical shells: P = 200 psig, R = 20.000 in, S = 15,000 psi. One is
Category I (E = 1.00); the other is Category IV (E = 0.65).

**Category I.** t = (200 × 20) ÷ (15,000 × 1.00 − 0.6 × 200) = 4,000 ÷ 14,880 =
**0.26882 in**.

**Category IV.** t = (200 × 20) ÷ (15,000 × 0.65 − 0.6 × 200) = 4,000 ÷ 9,630 =
**0.41537 in**.

The lower-E shell needs roughly 55% more metal for the identical pressure, radius, and
allowable stress — a direct, arithmetic illustration of why joint efficiency selection is not
a side detail but a load-bearing input to every Station 4 answer.

### Station 2 Drill — Joint Efficiency Selection

**Q13.** What two inputs does a joint-efficiency table use to select an E value, per this
station?

A. The weld joint's category and its radiographic examination level
B. The vessel's operating temperature alone
C. The inspector's personal judgment alone
D. The vessel's overall diameter alone

**Q14.** V-104 is Category III, no radiography (Practice Vessel File). Per the Practice
Joint-Efficiency Table, what E value applies?

A. E = 1.00
B. E = 0.90
C. E = 0.75
D. E = 0.65

**Q15.** Per this station's teaching, what do the letters used to categorize weld joints
generally represent [VERIFY the specific boundaries of each category against current code]?

A. Vessel joint-location families
B. A quality grade running from best to worst, not a location descriptor
C. The four allowed radiography levels
D. The vessel's four possible mounting orientations

**Q16.** Per the Practice Joint-Efficiency Table, how does increasing radiographic coverage
generally affect the resulting E value?

A. More RT yields higher E
B. More radiographic coverage generally lowers E
C. Radiographic coverage has no relationship to E
D. Only spot radiography can ever reach the maximum E value of 1.00

**Q17.** Two shells share identical P, R, and S. One is Category I (E = 1.00); the other is
Category IV (E = 0.65). Which requires more thickness, and why?

A. The Category I shell requires more thickness
B. Both require identical thickness regardless of joint efficiency
C. Thickness depends only on the material's allowable stress value, not on joint
   efficiency
D. The Category IV shell requires more thickness, due to its lower joint efficiency

**Q18.** Which vessel in the Practice Vessel File carries the lowest joint efficiency in the
roster (Category IV, E = 0.65)?

A. V-107 (Slop Oil Surge Drum)
B. V-101 (No. 1 Feed Knockout Drum)
C. V-103 (Amine Contactor Tower)
D. V-105 (Caustic Wash Drum)

**Q19.** How does this station describe the general treatment of a seamless (no-weld) head
or shell section when selecting a joint efficiency [VERIFY the exact seamless-joint-
efficiency provision against current code]?

A. Seamless sections have no seam to examine
B. A seamless section is generally assigned E = 0
C. A seamless section must still be radiographed at full RT to receive any credit
D. Seamless sections are not addressed anywhere in joint-efficiency selection logic

**Q20.** How does this station describe joint-efficiency selection for welded pipe or
tubing, as distinct from a vessel shell plate seam [VERIFY the exact welded-pipe/tubing
joint-efficiency provision against current code]?

A. Pipe and tubing use a fixed E = 1.00 rating drawn directly from the vessel's nameplate
B. Welded pipe/tubing carries its own treatment, distinct from shell-plate seams
C. Pipe and tubing use the exact same table as shell-plate seams
D. Joint efficiency applies to pipe or tubing only after a full engineering rerate

**Q21.** Once selected, where does a joint efficiency value get used, per this station?

A. Only in the static-head calculation
B. Directly in the required-thickness and vessel-part-MAWP formulas
C. Only in the corrosion-rate calculation
D. Only in the vessel's nameplate stamping, not in any calculation

**Q22.** V-102 is Category II, spot radiography (Practice Vessel File). What E value applies,
and which other vessel in the roster shares that same E?

A. E = 0.90, also shared with V-101
B. E = 1.00, also shared with V-105
C. E = 0.75, also shared with V-104
D. E = 0.90, shared with V-106

### Station 2 Answer key

**Q13: A** Category (location family) and RT level (full, spot, or none) are the two
selection inputs.  
**Q14: C** Category III, no radiography → E = 0.75 (Practice Vessel File).  
**Q15: A** Categories are location families, not a quality grade [VERIFY].  
**Q16: A** More complete radiographic coverage generally yields a higher E, up to 1.00.  
**Q17: D** t (Cat I) = 0.26882 in vs. t (Cat IV) = 0.41537 in — the lower-E shell needs more
metal.  
**Q18: A** V-107 is Category IV, E = 0.65 (Practice Vessel File).  
**Q19: A** A seamless section has no seam to examine and gets its own treatment [VERIFY].  
**Q20: B** Welded pipe/tubing gets its own treatment, distinct from shell-plate seams
[VERIFY].  
**Q21: B** E feeds directly into Station 4's required-thickness and MAWP formulas.  
**Q22: D** V-102 is Category II, E = 0.90 — shared with V-106, also Category II (Practice
Vessel File).

\newpage

## 12.3 Station 3 — Static Head

**what it is.** A vessel holding a liquid carries an extra pressure component below the
liquid surface — **static head** — on top of whatever vapor-space (design) pressure the
nameplate lists. Static head grows with the height of liquid above the point being checked
and with the liquid's density relative to water:

> **P\_static (psi) = 0.433 × SG × height (ft)** [US customary]
> **P\_static (kPa) ≈ 9.81 × SG × height (m)** [SI — 9.81 kPa per meter of height per unit
> specific gravity]

where SG is the liquid's specific gravity (water = 1.00) and 0.433 psi/ft is the pressure a
one-foot column of water exerts.

**vessel MAWP vs. vessel-part MAWP.** These are not automatically the same number. A
**vessel-part MAWP** is the maximum allowable pressure computed for one specific part — a
given shell course or head — at its own elevation and thickness. The **vessel MAWP** is the
single nameplate-controlling figure for the whole vessel, referenced to one elevation
[VERIFY the exact vessel-MAWP/vessel-part-MAWP relationship against current code]. Static
head is the bridge between the two: translate each part's MAWP to a common reference
elevation using the static-head relationship, and the lowest translated value governs the
vessel's overall MAWP.

**total pressure at a part.** Below the liquid surface, the pressure a part actually
experiences is the vapor-space (design) pressure plus the static head above that part:

> **total pressure at a part = design (top) pressure + static head above that part**

**why it matters.** A part low in a liquid-filled vessel sees more total pressure than the
nameplate design pressure alone suggests — ignoring static head understates what that part
must actually withstand.

**on the test.** The real exam is generally understood to base static-head problems on a
specific gravity of 1.0 [VERIFY]; this book's own Practice Vessel File example below
deliberately uses a non-unity SG (1.02) for additional arithmetic practice — restate whichever
SG a given problem states, and never assume 1.0 unless the problem says so.

**memory hook.** **Static head is what the liquid ADDS on top of vapor-space pressure — and
it only ever adds, never subtracts, as you go deeper.**

### Worked Example 1 — Static head and total pressure at the bottom tangent line (Practice Vessel File)

V-103 (Amine Contactor Tower) normally carries a maintained liquid level of 14 ft (4.267 m)
above the bottom tangent line, amine SG = 1.02. Design (vapor-space) pressure = 185 psig
(1,275.5 kPa).

**static head, US customary.** P\_static = 0.433 × 1.02 × 14 = **6.18 psig** (rounded from
6.1832).

**static head, SI.** P\_static ≈ 9.81 × 1.02 × 4.267 = **42.70 kPa**. Cross-check by direct
unit conversion instead: 6.1832 psig × 6.894757 = 42.63 kPa — the two routes agree to within
ordinary rounding, as expected.

**total pressure at the bottom tangent line.** = 185 + 6.18 = **191.18 psig** (SI: 1,275.5 +
42.7 = **1,318.2 kPa**).

### Worked Example 2 — Static head, SI-first (invented)

A vertical vessel carries a maintained liquid level of 6.10 m, liquid SG = 0.95.

**static head.** P\_static ≈ 9.81 × 0.95 × 6.10 = **56.85 kPa**.

**US customary cross-check.** height = 6.10 m ÷ 0.3048 = 20.01 ft; P\_static = 0.433 × 0.95 ×
20.01 = 8.23 psig; 8.23 psig × 6.894757 = 56.75 kPa — again agreeing with the SI-direct result
to within rounding.

### Station 3 Drill — Static Head

**Q23.** V-103 carries a liquid level of 14 ft above its bottom tangent line, amine SG = 1.02
(Practice Vessel File). What is the static head at the bottom tangent line?

A. 14.00 psig
B. 6.06 psig
C. 6.18 psig
D. 42.70 psig

**Q24.** Per this station, how does the single nameplate rating for a whole vessel relate
to the maximum allowable pressure computed for one individual part of that vessel [VERIFY
the exact relationship against current code]?

A. The whole-vessel figure is set higher than every individual part's figure, as a fixed
   safety margin
B. The two figures become numerically identical whenever the vessel has only one shell
   course
C. A single part's figure applies only to nozzle-rated components, not shell or head
   courses
D. The whole-vessel figure is referenced to one common elevation, while a part's own figure
   uses its own elevation

**Q25.** Using V-103's 185 psig design pressure and its 6.18 psig static head at the bottom
tangent line (Practice Vessel File), what is the total pressure at the bottom tangent line?

A. 185.00 psig
B. 6.18 psig
C. 197.36 psig
D. 191.18 psig

**Q26.** A vertical vessel carries a liquid level of 6.10 m, SG = 0.95. What is the static
head at the bottom of that liquid column?

A. 56.85 kPa
B. 59.84 kPa
C. 6.10 kPa
D. 113.70 kPa

**Q27.** Per this station, when does a static-head component typically enter an internal-
pressure problem [VERIFY]?

A. Static head is folded directly into the material's allowable stress value, not into the
   pressure term
B. When liquid-level and SG data are given
C. Static head replaces the internal-pressure formula whenever the vessel is horizontal
D. Static head applies only when the vessel operates at its original nameplate MAWP

**Q28.** How does this station describe the real exam's typical specific-gravity assumption
for static-head problems, compared with this book's own V-103 practice example?

A. The real exam and this book's V-103 example both use SG = 1.0 as their shared default
B. Specific gravity is calculated by the candidate from the fluid's molecular weight on the
   real exam
C. The real exam defaults to SG = 1.0 [VERIFY]
D. The real exam requires candidates to look up specific gravity in a reference table for
   each fluid

**Q29.** Given several vessel-part MAWPs computed at different elevations on the same
vessel, how does this station describe finding the vessel's overall governing MAWP
[VERIFY]?

A. Simply average all the vessel-part MAWPs together
B. Translate each part's MAWP to a common elevation, and the lowest resulting value governs
C. Use the topmost part's MAWP directly, skipping any elevation translation
D. Use the bottommost part's MAWP unadjusted, since it is closest to the liquid surface

**Q30.** V-103's bottom shell course computes to a vessel-part MAWP of 267.33 psig at the
bottom tangent elevation. Using the SG = 1.02, 14 ft static-head relationship from Worked
Example 1 (Practice Vessel File), what is that MAWP translated up to the liquid surface (top
of the 14 ft column)?

A. 273.51 psig
B. 261.15 psig
C. 267.33 psig
D. 6.18 psig

### Station 3 Answer key

**Q23: C** P\_static = 0.433 × 1.02 × 14 = 6.18 psig (SI: 9.81 × 1.02 × 4.267 = 42.7 kPa). Wrong paths: A = the height was used directly, with neither the 0.433 psi/ft factor nor SG applied; B = the SG factor was omitted (0.433 × 14 only); D = the SI result was reported but mislabeled as psig.  
**Q24: D** Vessel MAWP is whole-vessel/reference-elevation; vessel-part MAWP is per-part;
the two are not automatically the same number [VERIFY].  
**Q25: D** total = 185 + 6.18 = 191.18 psig (SI: 1,275.5 + 42.7 = 1,318.2 kPa). Wrong paths: A = the static-head component was omitted entirely; B = only the static-head component was reported, not the total; C = the static head was double-counted (added twice).  
**Q26: A** P\_static ≈ 9.81 × 0.95 × 6.10 = 56.85 kPa. Wrong paths: B = the SG factor was omitted (9.81 × 6.10 only); C = the height was reported directly, with neither the 9.81 kPa/m factor nor SG applied; D = the correct result was mistakenly doubled.  
**Q27: B** Static head enters when liquid-level/SG data accompany the geometry, adding to
design pressure at the governing part [VERIFY].  
**Q28: C** Real exam: SG = 1.0 by default [VERIFY]; this book's V-103 example uses SG = 1.02
deliberately.  
**Q29: B** Translate each part's MAWP to a common elevation via static head; the lowest
translated value governs [VERIFY].  
**Q30: B** Translating upward SUBTRACTS the static head between the two elevations: 267.33 −
6.18 = 261.15 psig. Wrong paths: A = the static head was added instead of subtracted when translating upward; C = the elevation translation was skipped entirely; D = only the static-head component was reported, not the translated MAWP.

\newpage

## 12.4 Station 4 — Internal Pressure

**what it is.** Two formula families cover every internal-pressure problem this book's scope
allows: one for a **cylindrical shell**, and one each for the two head shapes this book
covers, **2:1 ellipsoidal** and **hemispherical**. Each family runs in two directions — given
a pressure, find the required thickness; given a thickness, find the vessel-part MAWP — and
every formula below runs in both US customary and SI units.

**cylindrical shell** (uses inside radius R):

> **t = PR ÷ (SE − 0.6P)** required thickness, given pressure
> **MAWP = SEt ÷ (R + 0.6t)** vessel-part MAWP, given thickness

**2:1 ellipsoidal head** (uses inside diameter D):

> **t = PD ÷ (2SE − 0.2P)**
> **MAWP = 2SEt ÷ (D + 0.2t)**

**hemispherical head** (uses inside radius R):

> **t = PR ÷ (2SE − 0.2P)**
> **MAWP = 2SEt ÷ (R + 0.2t)**

In every formula: P = design pressure, R = inside radius, D = inside diameter, S = allowable
stress, E = joint efficiency (Station 2), t = thickness.

**which part governs.** A vessel's overall nameplate MAWP is set by whichever part comes out
**weakest** — the part with the **larger** required thickness, which is the same as the part
with the **lower** computed vessel-part MAWP. A vessel's rating cannot exceed what its
weakest checked part can actually support, so the lower of the shell-vs-head comparison
always governs, never the higher.

**corrosion allowance — when it gets added, and when it doesn't.** This station's formulas always work with a bare,
bare-metal required thickness with no corrosion allowance folded in. Two different questions
call for CA in two different ways:

- **Setting a minimum NEW/as-built thickness** a fabricator must provide: **add** CA to the
  bare t\_required.
- **Checking a vessel's CURRENT actual thickness** against bare t\_required (this is exactly
  Station 1's RCA calculation): **do not add** CA — the current reading already reflects
  whatever CA has been consumed by service.

**the corroded-condition radius — a simplifying convention.** As a shell's inside surface
corrodes, its inside radius technically grows by a hair as metal is lost. Unless a problem
explicitly states the corroded/current radius to use, this station's convention is to treat R
as the original nameplate inside radius — the radius growth from ordinary internal corrosion
is negligible for this class of problem unless a scenario deliberately makes it the point.

**why it matters.** These two formula families, run in both directions, are this book's
single most heavily tested calculation type — and the most common source of book-killer
arithmetic errors if a unit, a governing part, or a CA direction gets crossed.

**on the test.** Before touching a calculator: confirm which shape (shell, ellipsoidal head,
hemispherical head), which direction (t or MAWP), which unit system, and whether CA belongs
in the answer at all.

**memory hook.** **Shell uses R. Ellipsoidal head uses D. Hemispherical head uses R. The
weaker part — larger t, lower MAWP — always governs. CA gets ADDED for new/as-built, never
added when checking current actual thickness.**

### Worked Example 1 — Shell and ellipsoidal head, both directions (Practice Vessel File)

V-101: P = 250 psig (1,723.7 kPa), R = 24.000 in (609.6 mm), D = 48.000 in (1,219.2 mm),
S = 17,500 psi (120.7 MPa), E = 1.00, nominal t = 0.500 in (12.700 mm).

**t\_required, shell.** t = (250 × 24) ÷ (17,500 × 1.00 − 0.6 × 250) = 6,000 ÷ 17,350 =
**0.34582 in (8.784 mm)**. SI cross-check with P and S both converted to MPa: t = (1.7237 ×
609.6) ÷ (120.7 × 1.00 − 0.6 × 1.7237) = 1,050.77 ÷ 119.666 = **8.781 mm** — matching the
US-customary result to within ordinary rounding of the converted inputs.

**t\_required, ellipsoidal head.** t = (250 × 48) ÷ (2 × 17,500 × 1.00 − 0.2 × 250) =
12,000 ÷ 34,950 = **0.34335 in (8.721 mm)**.

**governing part.** The shell's 0.34582 in exceeds the head's 0.34335 in, so the **shell
governs**.

**MAWP, shell, at nominal t = 0.500 in.** MAWP = (17,500 × 1.00 × 0.500) ÷ (24 + 0.6 × 0.500)
= 8,750 ÷ 24.300 = **360.08 psig (2,482.7 kPa)** — rounded down to the nameplate figure of
360 psig (2,482.1 kPa).

**MAWP, ellipsoidal head, at nominal t = 0.500 in.** MAWP = (2 × 17,500 × 1.00 × 0.500) ÷
(48 + 0.2 × 0.500) = 17,500 ÷ 48.100 = **363.83 psig (2,508.5 kPa)**.

**governing MAWP.** The shell's 360.08 psig is the LOWER of the two, so the shell again
governs — confirming the same part governs in both directions, as it must.

**adding CA for a minimum as-built thickness.** The bare t\_required of 0.34582 in plus this
vessel's 0.125 in CA gives a minimum as-built thickness of **0.47082 in** — comfortably below
the vessel's actual 0.500 in nominal thickness, confirming the as-built plate carries its
full stated margin.

### Worked Example 2 — Hemispherical head, both directions (Practice Vessel File)

V-103: P = 185 psig (1,275.5 kPa), R = 30.000 in (762.0 mm), S = 16,200 psi (111.7 MPa),
E = 1.00, bottom head hemispherical, nominal t = 0.500 in (12.700 mm).

**t\_required, hemispherical head.** t = (185 × 30) ÷ (2 × 16,200 × 1.00 − 0.2 × 185) =
5,550 ÷ 32,363 = **0.17149 in (4.356 mm)** — notably less than the shell's own 0.34496 in at
the same P, R, S, E. This is the arithmetic reason a hemispherical head is the strongest
practical head shape: at the same conditions, it always needs less metal than the cylinder it
caps.

**MAWP, hemispherical head, at nominal t = 0.500 in.** MAWP = (2 × 16,200 × 1.00 × 0.500) ÷
(30 + 0.2 × 0.500) = 16,200 ÷ 30.100 = **538.21 psig** — far above the shell's own 267.33
psig at the same nominal thickness, so the **shell governs V-103's nameplate MAWP**, not the
hemispherical head, despite the head being the "stronger" shape by formula.

### Station 4 Drill — Internal Pressure

**Q31.** V-106's shell: P = 175 psig, R = 16.000 in, S = 17,200 psi, E = 0.90 (Practice
Vessel File). What is the required shell thickness?

A. 0.18108 in
B. 0.36423 in
C. 0.18211 in
D. 4.626 in

**Q32.** V-106's ellipsoidal head: P = 175 psig, D = 32.000 in, S = 17,200 psi, E = 0.90
(Practice Vessel File). What is the required head thickness?

A. 0.18211 in
B. 0.09054 in
C. 18.108 in
D. 0.18108 in

**Q33.** V-101's shell: S = 17,500 psi, E = 1.00, t = 0.500 in, R = 24.000 in (Practice
Vessel File). What is the vessel-part MAWP?

A. 363.83 psig
B. 360.08 psig
C. 8,750 psig
D. 2,482.7 psig

**Q34.** V-101's ellipsoidal head: S = 17,500 psi, E = 1.00, t = 0.500 in, D = 48.000 in
(Practice Vessel File). What is the vessel-part MAWP?

A. 363.83 psig
B. 360.08 psig
C. 364.58 psig
D. 2,508.5 psig

**Q35.** V-103's bottom hemispherical head: P = 185 psig, R = 30.000 in, S = 16,200 psi,
E = 1.00 (Practice Vessel File). What is the required head thickness?

A. 0.34496 in
B. 0.17149 in
C. 0.34298 in
D. 4.356 in

**Q36.** V-103's bottom hemispherical head: S = 16,200 psi, E = 1.00, t = 0.500 in,
R = 30.000 in (Practice Vessel File). What is the vessel-part MAWP?

A. 267.33 psig
B. 269.55 psig
C. 538.21 psig
D. 30.100 psig

**Q37.** When a vessel's shell and heads are each checked for required thickness, which
value determines the vessel's overall nameplate MAWP?

A. The higher computed vessel-part MAWP governs the rating
B. The average of the shell and head MAWPs
C. Whichever part was manufactured first
D. The LOWER of the computed vessel-part MAWPs governs the nameplate rating

**Q38.** V-107's shell: P = 125 psig, R = 21.000 in, S = 13,800 psi, E = 0.65 (Practice
Vessel File). What is the required shell thickness?

A. 0.29305 in
B. 0.19126 in
C. 0.29511 in
D. 0.59022 in

**Q39.** V-107's ellipsoidal head: P = 125 psig, D = 42.000 in, S = 13,800 psi, E = 0.65
(Practice Vessel File). What is the required head thickness?

A. 0.29511 in
B. 0.19039 in
C. 0.14653 in
D. 0.29305 in

**Q40.** V-101's shell requires 0.34582 in of bare thickness at design conditions (Practice
Vessel File). Including this vessel's stated 0.125 in corrosion allowance, what minimum
as-built (new/cold) shell thickness must the fabricator provide?

A. 0.34582 in
B. 0.22082 in
C. 0.47082 in
D. 0.500 in

**Q41.** As a shell's inside surface corrodes, its inside radius technically grows very
slightly. Per this station's convention, how should a typical t-required/MAWP problem treat
the radius, unless told otherwise?

A. Treat R as the original nameplate inside radius unless the problem explicitly states the
   corroded/current radius to use
B. Recompute a larger radius by adding the metal loss to the original radius by default
C. Subtract the total metal loss from the original radius by default
D. The radius must be independently laser-scanned before any calculation can proceed

**Q42.** V-105's shell has thinned to its 2025 actual reading of 0.225 in (S = 15,800 psi,
E = 1.00, R = 20.000 in) (Practice Vessel File). Using this corroded-condition thickness
directly in the MAWP formula, what is the corroded-condition MAWP?

A. 290 psig
B. 0.19096 in
C. 292.95 psig
D. 176.56 psig

**Q43.** Per this station, when should a corrosion allowance generally be ADDED to a
computed bare required thickness, and when should it NOT be added?

A. Add CA to every problem's final answer, regardless of what the thickness represents
B. Subtract CA from the bare required thickness whenever the reading is from a corroded
   location
C. Add CA only when converting between US customary and SI units
D. Add CA for as-built, not current-thickness

**Q44.** V-102's shell required thickness computes to 0.54299 in (vessel-part MAWP 459.18
psig), and its ellipsoidal head required thickness computes to 0.53492 in (vessel-part MAWP
467.13 psig) (Practice Vessel File). Which part governs V-102's nameplate MAWP, and why?

A. The shell governs, because it produces the larger required thickness and
   correspondingly the lower vessel-part MAWP
B. The head governs, because it is the more geometrically complex shape
C. Both parts govern equally, and the nameplate MAWP is their average
D. Neither part's calculation matters, since the nameplate MAWP is fixed at fabrication

**Q45.** Confirm V-101's shell required thickness fully in SI: P = 1,723.7 kPa converted to
1.7237 MPa, R = 609.6 mm, S = 120.7 MPa, E = 1.00 (Practice Vessel File). Using t = PR ÷
(SE − 0.6P) with P and S both in MPa, what SI result should match the 8.784 mm US-customary
result already computed?

A. 0.34582 in
B. A large, physically meaningless negative result — P was left in kPa (1,723.7) while S
   stayed in MPa (120.7), mismatching units in the same formula
C. 8.781 mm
D. 8.719 mm

### Station 4 Answer key

**Q31: C** t = (175 × 16) ÷ (17,200 × 0.90 − 0.6 × 175) = 0.18211 in (4.626 mm). Wrong paths: A = this is the required HEAD thickness for this same vessel, not the shell; B = the diameter (32.000 in) was used in place of the radius; D = the SI result (in mm) was reported but mislabeled as inches.  
**Q32: D** t = (175 × 32) ÷ (2 × 17,200 × 0.90 − 0.2 × 175) = 0.18108 in (4.600 mm). Wrong paths: A = this is the required SHELL thickness for this same vessel, not the head; B = the hemispherical-head formula was mistakenly applied to this ellipsoidal head; C = a decimal-point error inflated the correct result by 100×.  
**Q33: B** MAWP = (17,500 × 1.00 × 0.500) ÷ (24 + 0.6 × 0.500) = 360.08 psig (2,482.7 kPa). Wrong paths: A = this is the ellipsoidal HEAD's MAWP for this same vessel, not the shell's; C = only the numerator (SEt) was computed, with no division by (R + 0.6t); D = the SI kPa result was reported but mislabeled as psig.  
**Q34: A** MAWP = (2 × 17,500 × 1.00 × 0.500) ÷ (48 + 0.2 × 0.500) = 363.83 psig (2,508.5
kPa). Wrong paths: B = this is the SHELL's MAWP for this same vessel, not the head's; C = the 0.2t term was dropped from the denominator; D = the SI kPa result was reported but mislabeled as psig.  
**Q35: B** t = (185 × 30) ÷ (2 × 16,200 × 1.00 − 0.2 × 185) = 0.17149 in (4.356 mm). Wrong paths: A = this is V-103's SHELL required thickness, not the hemispherical head's; C = the ellipsoidal-head formula (using D = 60.000 in) was mistakenly applied to this hemispherical head; D = the SI result (in mm) was reported but mislabeled as inches.  
**Q36: C** MAWP = (2 × 16,200 × 1.00 × 0.500) ÷ (30 + 0.2 × 0.500) = 538.21 psig. Wrong paths: A = this is V-103's SHELL MAWP at the same nominal thickness, not the hemispherical head's; B = the ellipsoidal-head MAWP formula (using D = 60.000 in) was mistakenly applied to this hemispherical head; D = only the denominator was reported, not the completed MAWP.  
**Q37: D** The lower vessel-part MAWP (larger required thickness) governs the nameplate
MAWP.  
**Q38: C** t = (125 × 21) ÷ (13,800 × 0.65 − 0.6 × 125) = 0.29511 in (7.496 mm). Wrong paths: A = this is the required HEAD thickness for this same vessel, not the shell; B = E was mistakenly left at 1.00 instead of this vessel's actual E = 0.65; D = the diameter (42.000 in) was used in place of the radius, exactly doubling the correct result.  
**Q39: D** t = (125 × 42) ÷ (2 × 13,800 × 0.65 − 0.2 × 125) = 0.29305 in (7.443 mm). Wrong paths: A = this is the required SHELL thickness for this same vessel, not the head; B = E was mistakenly left at 1.00 instead of this vessel's actual E = 0.65; C = the radius (21.000 in) was used in place of the diameter, exactly halving the correct result.  
**Q40: C** 0.34582 + 0.125 = 0.47082 in. Wrong paths: A = the corrosion allowance was omitted entirely; B = the corrosion allowance was subtracted instead of added; D = the vessel's actual nominal thickness was reported instead of the computed minimum.  
**Q41: A** Treat R as the nameplate radius unless the problem states otherwise.  
**Q42: D** MAWP = (15,800 × 1.00 × 0.225) ÷ (20 + 0.6 × 0.225) = 176.56 psig. Wrong paths: A = this is V-105's NEW/nameplate-condition MAWP (at nominal t = 0.375 in), not the corroded-condition MAWP; B = this restates the required thickness, mislabeled as a pressure; C = the uncorroded nominal thickness (0.375 in) was used instead of the actual corroded reading (0.225 in).  
**Q43: D** Add CA for a new/as-built minimum; do not add CA when checking current actual
thickness.  
**Q44: A** The shell governs: larger t\_required, lower vessel-part MAWP.  
**Q45: C** t = (1.7237 × 609.6) ÷ (120.7 × 1.00 − 0.6 × 1.7237) = 8.781 mm. Wrong paths: A = the US-customary inch value was restated directly, with no unit conversion performed at all; D = the ellipsoidal-head formula (with D = 1,219.2 mm) was mistakenly applied to this cylindrical shell.
