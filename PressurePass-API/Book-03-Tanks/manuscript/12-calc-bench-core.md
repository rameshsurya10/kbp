<!-- drafting-notes
Ch 12: Calculation Bench I — stations 1-5 of Part 3's 9 tank-specific calculation-bench
stations. Covers: (1) metal loss / corrosion averaging / corrosion rate / remaining life /
remaining corrosion allowance (RCA) / inspection interval (API 653 Section 4/6, API 575
Section 7.1/7.2); (2) joint efficiency E selection (API 653 Table 4.2 / Section 12, API 650
Section 8.1 — method only, this book's own invented Practice Shell-Course Examination Category
Table, established in 19-practice-tank-file.md Section A.2); (3) maximum fill height,
H = S.E.t_min / (2.6.D.G) (API 653 Section 4.3.3.1) — the signature AST calc, both directions
(given t find H; given H find t_min), per-course and whole-tank-governing-course; (4) weld sizes
for shell & roof openings (this book's own invented practice rule: leg = 0.7 x thinner member's
CURRENT thickness, rounded up to the nearest 1/16 in, established in 19-practice-tank-file.md
Section A.6); (5) hot tapping (this book's own invented practice margin rule: PASS if latest
actual thickness minus t_min >= 0.1875 in, else FAIL, established in 19-practice-tank-file.md
Section A.3/VALUES-INDEX).

Every formula is taught in fully original wording — no API 653/650/575 text reproduced, no
"shall be"/"shall not" language, no code table row copied (not one cell of the real API 650/653
Table 4.1/4.2 joint-efficiency or allowable-stress family; the Practice Shell-Course Examination
Category Table used here is this book's own invented stand-in, already established and
disclaimed in 19-practice-tank-file.md). All "(Practice Tank File)" worked examples and drill
items were copied verbatim, value-for-value, from that file's end-of-file VALUES-INDEX comment
before drafting. A standalone Python script (Task 9 report) independently RECOMPUTED — from raw
stem inputs, using only the formulas stated in this chapter, never by copying a VALUES-INDEX
figure directly — every worked-example result and every drill's keyed AND distractor numeric
value, and cross-checked every Practice-Tank-File-sourced number against the VALUES-INDEX; that
audit is summarized in the Task 9 report, ending in an explicit 0-mismatch result over 127
ground-truth checks plus this chapter's own item-level checks.

Real-fact [VERIFY] claims in this chapter are already covered by existing SME-PUNCHLIST.md rows
and are referenced, not duplicated, here: the calculation-category LOCATIONS (row 10); the
governing-rate convention when short-term and long-term corrosion rates disagree, and the
evaluation-trigger/engineering-judgment routing when a finding falls outside routine limits (row
33); the maximum-interval-cap check applied after computing a half-remaining-life figure (row
20). No new [VERIFY]-worthy real-claim family is introduced in this chapter beyond those already-
covered locations. No [VERIFY] tag sits on a Practice Tank File value (verified by construction
against the VALUES-INDEX), a Practice Shell-Course Examination Category Table value, or any
drill distractor — none of those are real-code facts; they are this book's own invented,
disclaimed stand-ins.

Conversions used throughout, matching 19-practice-tank-file.md: 1 in = 25.4 mm; 1 ft = 0.3048 m;
1 psi = 0.00689476 MPa; deg F to deg C = (F - 32) x 5/9. D = TK-4402's constant nominal shell
diameter (75.00 ft / 22.8600 m) throughout every Station 3 formula in this chapter, per the
formula's own definition — never confused with a radius (a deliberately drilled distractor path
below) or an inside/corroded-condition diameter.

45 drill Qs (stems-only), by station: Station 1 (metal loss / corrosion averaging / corrosion
rate / remaining life / RCA / inspection interval) Q1-11; Station 2 (joint efficiency E
selection) Q12-19; Station 3 (maximum fill height, both directions, per-course + governing
course) Q20-34; Station 4 (weld sizes, shell & roof openings) Q35-40; Station 5 (hot tapping)
Q41-45. Correct-answer sequence (generated programmatically, periodicity-checked before
drafting; options placed directly at their planned letter while drafting, per convention):
D,D,C,B,A,B,C,A,C,B,C,B,A,C,B,B,D,B,C,D,C,D,D,B,D,D,B,A,A,B,A,D,C,B,C,D,B,A,C,C,B,A,D,A,A
Tally: A x10 (22.2%), B x13 (28.9%), C x11 (24.4%), D x11 (24.4%). Longest same-letter run = 2.
Offset-periodicity check (k=1..4): 15.9% / 25.6% / 31.0% / 24.4% — all under the 40% defect
threshold. Zero repeated 4-letter windows at any pair of positions. Full script output in the
Task 9 report. No API 653/650/575 text quoted or closely paraphrased anywhere. Comment stripped
at build.
-->

\newpage

# Part 3 · The Calculation Bench

# Chapter 12 · Calculation Bench I — The Tank Fundamentals

Everything up to this point has been reading, recognizing, and reasoning. This chapter and the
next ask you to compute. Five stations here — corrosion averaging and remaining life, joint-
efficiency selection, maximum fill height, weld sizing for openings, and hot tapping — cover the
arithmetic the BOK lists among the most heavily and most reliably tested calculations on the
closed-book half of the exam, and Station 3's maximum-fill-height relationship is this book's
signature aboveground-storage-tank calculation: no other certification in this series drills it,
because no other certification's vessel type is evaluated this way. Work every example by hand
before checking the worked solution. A formula you have only read is not the same as a formula
you have used.

Every numeric input in every drill below is stated in the problem itself. Items tagged
**(Practice Tank File)** draw their numbers from Chapter 19's Appendix — restate those values as
you work the problem; do not flip back and forth. All other items invent their own self-
contained numbers.

## 12.1 Station 1 — Metal Loss, Corrosion Averaging, Corrosion Rate, Remaining Life, RCA & Inspection Interval

**what it is.** A run of dated thickness readings at the same course, bottom-grid point, or roof
CML yields a family of related numbers: **metal loss** (how much wall thickness has already
disappeared), **corrosion rate** (how fast it is disappearing), **remaining corrosion
allowance, RCA** (how much of today's margin above the bare required minimum thickness is still
unconsumed), and **remaining life** (how many more years the current rate can run before that
location reaches its bare required thickness). Chapter 4 already taught the *logic* of turning a
remaining-life figure into an inspection interval, including the half-remaining-life idea and the
maximum-interval cap; this station supplies the arithmetic that logic runs on.

**metal loss.** An earlier thickness reading minus a later one. No time, no rate — just how much
wall thickness is gone.

**corrosion rate.**

> **rate (mils/yr) = (earlier reading − later reading) × 1,000 ÷ years elapsed** [readings in
> inches]
> **rate (mm/yr) = (earlier reading − later reading) ÷ years elapsed** [readings in mm]

A single interval gives a **short-term rate**. Stringing every reading together since baseline
gives a **long-term rate**. On a clean, steady location the two agree closely.

**corrosion averaging — why the governing figure is not a blanket average.** A survey grid (like
a tank bottom's multi-point MRT survey) often mixes several clean, steady-rate points with one or
two accelerating locations — a sump, a water-draw connection, a vapor-space band. This station's
governing convention does **not** blend every point into one averaged rate; it governs the
evaluation on the **single worst-performing point's own remaining life**, exactly as Chapter 4's
data-evaluation logic already teaches for the whole tank [VERIFY row 33]. Averaging away a single
fast-corroding point would hide precisely the location most likely to reach its required
thickness first.

**remaining corrosion allowance (RCA).**

> **RCA = t\_actual − t\_min**

where t\_actual is the latest field reading and t\_min is the bare existing-shell (or bottom/roof)
required minimum thickness this book's other stations compute (Station 3/Station 9 for shell
courses; a stated practice floor for the bottom grid and roof). RCA is *not* the corrosion
allowance (CA) stamped on a course's design basis — CA is the original as-built margin; RCA is
whatever fraction of it remains unconsumed today.

**remaining life.**

> **remaining life (yr) = RCA ÷ corrosion rate = (t\_actual − t\_min) × 1,000 ÷ rate (mils/yr)**
> [inches]; the equivalent mm ÷ (mm/yr) division works the same way in SI.

When a location's short-term and long-term rates disagree, this station's default convention
governs remaining life on **whichever rate is more conservative — the faster, worse-case figure**
[VERIFY the exact governing-rate rule against current code; SME-PUNCHLIST row 33].

**why it matters.** Remaining life feeds directly into Chapter 4's interval logic: the next
inspection is generally set at roughly **half** of the calculated remaining life, and that
half-life figure is then still checked against the chapter's own maximum interval cap before
being finalized [VERIFY row 20].

**on the test.** Confirm which thickness reading a problem wants — nominal (as-built), actual
(latest field reading), or required (t\_min) — before touching a calculator. Using the wrong one
of the three is the single most common calculation-bench error on this station.

**memory hook.** **Metal loss is what's gone. Corrosion rate is how fast. RCA is what's left of
today's margin above the bare minimum. Remaining life is how long that margin lasts at the
governing rate — and the governing point is the WORST one, never a blended average.**

### Worked Example 1 — An accelerating bottom course (Practice Tank File)

TK-4402 shell course 1 (bottom, PT-A283C-style): readings 2016 (baseline) 0.5000 in
(12.700 mm); 2021 0.4800 in (12.192 mm); 2026 0.4500 in (11.430 mm). S = 21,600 psi (148.9 MPa),
E = 1.00, D = 75.00 ft (22.8600 m), G = 0.87, H above this course's own base = 46.00 ft
(14.0208 m).

**corrosion rate, each interval.** 2016–2021: (0.5000 − 0.4800) × 1,000 ÷ 5 = **4.000 mil/yr**.
2021–2026: (0.4800 − 0.4500) × 1,000 ÷ 5 = **6.000 mil/yr** — **accelerating** (4.000 → 6.000
mil/yr).

**long-term average rate (2016–2026, 10 yr).** = (0.5000 − 0.4500) × 1,000 ÷ 10 = **5.000
mil/yr**.

**t\_min (Station 3's formula, borrowed here).** t\_min = 2.6 × D × G × H ÷ (S × E) = 2.6 × 75.00
× 0.87 × 46.00 ÷ (21,600 × 1.00) = 7,803.90 ÷ 21,600 = **0.36129 in (9.1768 mm)**.

**remaining life, governed on the more conservative (faster, most recent) rate.** = (0.4500 −
0.36129) × 1,000 ÷ 6.000 = 0.08871 × 1,000 ÷ 6.000 = **14.78 yr** — shorter than the 17.74 yr the
slower long-term average alone would suggest, and the figure this station's convention actually
governs on.

### Worked Example 2 — The bottom grid's governing point and the half-life idea (Practice Tank File)

TK-4402's nine-point bottom MRT grid (Section A.4) shares one as-built thickness, 0.2500 in
(6.3500 mm), and one practice minimum acceptable thickness, 0.1000 in (2.540 mm). Point **S**
(sump/water-draw connection) reads 2016 0.2500 in; 2021 0.2280 in (5.791 mm); 2026 0.1920 in
(4.877 mm) — while the other eight points hold a clean, modest rate at every interval (Section
A.4).

**point S corrosion rates.** 2016–2021: (0.2500 − 0.2280) × 1,000 ÷ 5 = 4.400 mil/yr. 2021–2026:
(0.2280 − 0.1920) × 1,000 ÷ 5 = **7.200 mil/yr** — sharply accelerating. Long-term average
(2016–2026, 10 yr) = (0.2500 − 0.1920) × 1,000 ÷ 10 = 5.800 mil/yr.

**remaining life, governed on the more conservative rate.** = (0.1920 − 0.1000) × 1,000 ÷ 7.200 =
0.0920 × 1,000 ÷ 7.200 = **12.78 yr** — the shortest remaining life anywhere in the appendix, and
(per this station's corrosion-averaging teaching above) the figure that governs the whole
bottom-grid evaluation, not an average across all nine points.

**applying the half-remaining-life idea.** The next inspection is not set at the full 12.78 yr;
it is set at roughly **half** — about **6.39 yr** — so a worse-than-expected rate at this one
location is caught well before the grid actually reaches its practice floor. That half-life
figure would then still be checked against Chapter 4's maximum interval cap before being
finalized [VERIFY row 20].

### Worked Example 3 — A clean course and the RCA concept (Practice Tank File)

TK-4402 shell course 3 (PT-A283C-style): readings 2016 0.3750 in; 2021 0.3675 in; 2026 0.3600 in
(9.144 mm) — a clean 1.500 mil/yr at every interval. S = 21,600 psi, E = 0.88, D = 75.00 ft,
G = 0.87, H above this course's own base = 34.00 ft (10.3632 m).

**t\_min.** = 2.6 × 75.00 × 0.87 × 34.00 ÷ (21,600 × 0.88) = 5,768.10 ÷ 19,008 = **0.30346 in
(7.7078 mm)**.

**RCA.** = t\_actual − t\_min = 0.3600 − 0.30346 = **0.05654 in (1.4362 mm)** — this course's
current margin above bare minimum, distinct from its 0.0625 in (1.588 mm) stamped corrosion
allowance, most of which has already been consumed by 46 years of service life plus corrosion.

**remaining life.** = 0.05654 × 1,000 ÷ 1.500 = **37.70 yr**.

### Station 1 Drill — Metal Loss, Corrosion Rate, Remaining Life, RCA & Inspection Interval

**Q1.** TK-4402's nine-point bottom MRT grid (Practice Tank File) has eight points at a clean,
modest corrosion rate and one point (S, at the sump/water-draw connection) at a much faster,
accelerating rate. Per this station's teaching on corrosion averaging, how should the grid's
governing remaining-life figure be determined?

A. By averaging all nine points' remaining-life figures into one blended number
B. By using only the center point, ignoring the other eight points entirely
C. By discarding point S as a statistical outlier, since it disagrees with the other eight
D. By governing on the single worst-performing point's own remaining life, not a blanket average

**Q2.** TK-4402 shell course 4 reads 0.3440 in in 2016 (baseline) and 0.3340 in in 2026
(Practice Tank File). What is the total metal loss over that span?

A. 0.3340 in
B. 0.3440 in
C. 1.000 mil/yr
D. 0.0100 in

**Q3.** TK-4402 shell course 6 reads 0.2760 in in 2021 and 0.2710 in in 2026 (Practice Tank
File). What is the corrosion rate over that single five-year interval?

A. 0.0050 mil/yr
B. 0.500 mil/yr
C. 1.000 mil/yr
D. 0.2710 mil/yr

**Q4.** TK-4402 shell course 6's t\_min computes to 0.15959 in, its latest (2026) actual reading
is 0.2710 in, and its corrosion rate is a clean 1.000 mil/yr (Practice Tank File). What is the
remaining life at this course?

A. 51.92 yr
B. 111.41 yr
C. 0.11141 in
D. 1.000 mil/yr

**Q5.** Per this station's teaching, when a location's short-term and long-term corrosion rates
disagree, which one generally governs, as this book's default convention [VERIFY the exact
governing-rate rule against current code]?

A. Whichever of the two rates is more conservative — the faster, worse-case rate
B. The average of the two oldest readings on file, ignoring every reading taken since
C. The first interval measured after baseline, regardless of any later trend
D. The fastest short-term interval ever recorded — regardless of the current trend

**Q6.** TK-4402 shell course 5 (vapor-space course) shows a long-term average rate of 3.200
mil/yr and a latest short-term rate of 4.000 mil/yr, a t\_min of 0.18203 in, and a latest actual
reading of 0.2810 in (Practice Tank File). Governed correctly on the more conservative rate, what
is the remaining life at this course?

A. 30.93 yr
B. 24.74 yr
C. 32.74 yr
D. 4.000 mil/yr

**Q7.** TK-4402's bottom-grid point S has a remaining life of 12.78 yr, governed on its more
conservative (short-term) rate (Practice Tank File, Worked Example 2). Applying the
half-remaining-life idea, roughly what next-inspection interval does that point to?

A. 12.78 yr
B. 25.56 yr
C. 6.39 yr
D. 0.00 yr

**Q8.** After computing a half-remaining-life interval, what additional check does this
station's interval logic require before that interval is finalized [VERIFY row 20]?

A. Checking the half-life interval against the maximum interval cap
B. The computed interval should automatically be doubled
C. No further check is needed once the half-life arithmetic is complete
D. The cap does not apply when the location's own corrosion rate is nonzero

**Q9.** TK-4402 shell course 2's t\_min computes to 0.31417 in, and its latest (2026) actual
reading is 0.4180 in (Practice Tank File). What is the remaining corrosion allowance, RCA, at
this course?

A. 0.4180 in
B. 0.31417 in
C. 0.10383 in
D. 0.08871 in

**Q10.** An inspector computes a location's remaining life using its **nominal (as-built)**
thickness in place of the latest actual field reading. What error does this introduce?

A. No error — nominal and actual thickness are interchangeable in this formula
B. It overstates remaining life
C. It understates remaining life
D. The calculation becomes mathematically undefined

**Q11.** Why does the remaining-life formula use the **latest** actual reading rather than the
baseline reading?

A. The baseline reading reflects instrument calibration more precisely than a later reading
B. Regulations require averaging every reading ever taken into one figure before use
C. The latest reading reflects the location's actual current condition
D. The choice of reading makes no difference to the computed result

### Station 1 Answer key

**Q1: D** Corrosion averaging governs on the single worst-performing point (here, point S), not
a blended average across the whole grid — averaging away the fast-corroding point would hide it.
**Q2: D** metal loss = 0.3440 − 0.3340 = 0.0100 in (10.0 mil, 0.2540 mm). Wrong paths: A = the latest reading was reported alone, with no subtraction performed; B = the baseline reading was reported alone, with no subtraction performed; C = the metal loss was already divided by the elapsed years, confusing loss with rate.
**Q3: C** rate = (0.2760 − 0.2710) × 1,000 ÷ 5 = 1.000 mil/yr (0.0254 mm/yr). Wrong paths: A = the thickness difference was not multiplied by 1,000; B = a ten-year interval was mistakenly used instead of the actual five; D = the later reading was reported alone, mislabeled as a rate.
**Q4: B** remaining life = (0.2710 − 0.15959) × 1,000 ÷ 1.000 = 111.41 yr. Wrong paths: A = course 2's remaining life (51.92 yr) was mistakenly reported instead of course 6's own, a different course entirely; C = this restates the RCA in inches, not a years figure; D = this restates the corrosion rate, not a remaining-life figure.
**Q5: A** Whichever rate is more conservative (faster/worse-case) governs by default, not an
automatic preference for either figure [VERIFY row 33].
**Q6: B** remaining life = (0.2810 − 0.18203) × 1,000 ÷ 4.000 = 24.74 yr, using the more
conservative (faster, short-term) rate. Wrong paths: A = the slower long-term average rate (3.200 mil/yr) was used instead of the more conservative figure; C = the nominal thickness (0.3130 in) was mistakenly used in place of the latest actual reading; D = the corrosion rate itself was reported, mislabeled as a remaining-life figure.
**Q7: C** Half of 12.78 yr is roughly 6.39 yr. Wrong paths: A = the full remaining life, not
halved; B = double the remaining life, not half; D = misreading "half" as meaning immediate
reinspection.
**Q8: A** The computed half-life must still be checked against the maximum interval cap
[VERIFY row 20].
**Q9: C** RCA = 0.4180 − 0.31417 = 0.10383 in. Wrong paths: A = the actual reading was reported alone, with no subtraction performed; B = the t\_min value was reported alone, mislabeled as RCA; D = this is course 1's margin, a different course entirely.
**Q10: B** Nominal thickness ignores metal already lost, inflating the RCA term and overstating
remaining life.
**Q11: C** The latest reading reflects the location's actual current condition — the correct
starting point for a forward-looking projection.

\newpage

## 12.2 Station 2 — Joint Efficiency (E) Selection

**what it is.** A shell course's pressure-design-thickness and maximum-fill-height calculations
(Station 3/9) need a **joint efficiency, E** — a fraction, at most 1.00 — that credits how
thoroughly the course's vertical (longitudinal) weld seams were examined at construction, with
the real values coming from an API 650 table this book does not reproduce [VERIFY the exact
category boundaries against current code]. E is **selected**, not calculated, by matching an
**examination basis** to a table. This book's own **Practice Shell-Course Examination Category
Table** (Chapter 19, Appendix A.2) is the stand-in this station's drills use.

**the PressurePass Practice Shell-Course Examination Category Table (from Chapter 19).**

| Practice category | Examination basis (this table only) | E |
|---|---|---|
| PSC-I | Full radiographic examination of the vertical seam | 1.00 |
| PSC-II | Spot radiographic examination of the vertical seam | 0.88 |
| PSC-III | No radiographic examination of the vertical seam | 0.73 |

> This table is this book's own invented teaching tool — not API 650's real shell-joint-
> efficiency table. Its category count, category order, and values were chosen independently of
> that table; do not carry any value on this table onto a real exam or a real tank.

**why it matters — how E feeds Stations 3 and 9.** E is not an end in itself. Once selected, it
plugs directly into every existing-shell-minimum-thickness and maximum-fill-height calculation
downstream. A lower E always demands more metal (a smaller t\_min, and correspondingly a lower
maximum fill height at a given actual thickness) for the same S, D, G, and H, because a
less-completely-examined seam is credited with less strength.

**on the test.** Match the course's stated examination basis to the correct table row first; only
then carry that E into whichever Station 3/9 formula the problem is really testing. Do not
confuse a course's examination category with its material grade or its allowable stress.

**memory hook.** **E grades a SHELL COURSE's VERTICAL SEAM examination — full RT, spot RT, or no
RT. A lower E always costs more metal, never less, for the identical S, D, G, and H.**

### Worked Example 1 — What a lower E costs in required thickness

Two otherwise-identical invented shell courses: D = 75.00 ft (22.8600 m), G = 0.87, H = 30.00 ft
(9.144 m) above the course's own base, S = 22,000 psi (151.68 MPa). One is PSC-I, full RT
(E = 1.00); the other is PSC-III, no RT (E = 0.73).

**PSC-I.** t\_min = 2.6 × 75.00 × 0.87 × 30.00 ÷ (22,000 × 1.00) = 5,088.60 ÷ 22,000 = **0.23134
in (5.8760 mm)**.

**PSC-III.** t\_min = 2.6 × 75.00 × 0.87 × 30.00 ÷ (22,000 × 0.73) = 5,088.60 ÷ 16,060 = **0.31691
in (8.0495 mm)**.

The PSC-III course needs roughly **37% more** metal for the identical S, D, G, and H — a direct,
arithmetic illustration of why examination-category selection is not a side detail but a
load-bearing input to every Station 3/9 answer.

### Worked Example 2 — Selecting E from the course's stated examination basis (Practice Tank File)

TK-4402 shell course 5 is stated to have received spot radiographic examination of its vertical
seam (Section A.3, Practice Tank File) — Practice category **PSC-II**.

**selecting E.** PSC-II, spot RT → **E = 0.88**.

**carrying E into t\_min (Station 3's formula, borrowed here).** With S = 23,300 psi (160.6 MPa),
D = 75.00 ft, G = 0.87, H above this course's own base = 22.00 ft (6.7056 m): t\_min = 2.6 × 75.00
× 0.87 × 22.00 ÷ (23,300 × 0.88) = 3,732.30 ÷ 20,504 = **0.18203 in (4.6235 mm)** — matching the
Practice Tank File VALUES-INDEX exactly.

### Station 2 Drill — Joint Efficiency (E) Selection

**Q12.** What does the Practice Shell-Course Examination Category Table use to select the joint
efficiency, E, that applies to a shell course?

A. The course's currently measured wall thickness
B. How thoroughly that course's vertical, longitudinal weld seam was examined at construction
C. The tank's overall nominal diameter
D. The stored product's specific gravity

**Q13.** TK-4402 shell course 3 is assigned Practice category PSC-II (Practice Tank File). Per
the Practice Shell-Course Examination Category Table, what E applies?

A. 0.88
B. 1.00
C. 0.73
D. 0.80

**Q14.** Per this station's teaching, what do the Practice categories (PSC-I through PSC-III)
represent [VERIFY the exact category boundaries against current code]?

A. A running count of how many times a course's seam has been repaired
B. The pipe's four possible orientation classes on the drawing
C. A construction-time examination basis — how thoroughly the seam was examined, not an
   arbitrary grade unrelated to that method
D. The five allowed radiography levels — with no reference to how the seam was examined

**Q15.** Per the Practice Shell-Course Examination Category Table, how does more complete
radiographic examination generally affect the resulting E value?

A. Radiographic examination has no relationship to E
B. More complete radiographic examination generally yields a higher E, up to 1.00
C. More radiographic examination generally lowers E
D. Spot radiography reaches the same maximum E value as full radiography

**Q16.** Two invented shell courses share identical S, D, G, and H. One is PSC-I (E = 1.00); the
other is PSC-III (E = 0.73). Which requires more thickness, and why?

A. Both require identical thickness regardless of E
B. The PSC-III course requires more thickness, due to its lower E
C. The PSC-I course requires more thickness
D. Thickness depends on the tank's specific gravity alone, with E playing no role

**Q17.** Which two TK-4402 shell courses carry the PSC-I examination category (Practice Tank
File)?

A. Courses 3 and 4
B. Courses 6 and 7
C. Courses 5 and 6
D. Courses 1 and 2

**Q18.** Which three TK-4402 shell courses carry the PSC-III examination category (Practice Tank
File)?

A. Courses 1, 2, and 3
B. Courses 6, 7, and 8
C. Courses 3, 4, and 5
D. Courses 5, 6, and 7

**Q19.** If a shell course's assigned examination category were upgraded from PSC-III (E = 0.73)
to PSC-II (E = 0.88) ahead of a future rerate review, what happens to that course's computed
existing-shell minimum thickness, t\_min, with S, D, G, and H unchanged?

A. t\_min increases
B. t\_min is unaffected, since E is not part of this formula
C. t\_min decreases, since t\_min is inversely proportional to E
D. t\_min becomes undefined

### Station 2 Answer key

**Q12: B** Examination basis — how thoroughly the vertical seam was examined at construction —
is this table's selection input.
**Q13: A** PSC-II → E = 0.88 (Practice Tank File).
**Q14: C** The Practice categories describe a construction-time examination basis, not an
arbitrary grade divorced from how the seam was examined [VERIFY].
**Q15: B** More complete radiographic examination generally yields a higher E, up to 1.00.
**Q16: B** t\_min (PSC-I) = 0.23134 in vs. t\_min (PSC-III) = 0.31691 in — the lower-E course
needs roughly 37% more metal for identical S, D, G, and H.
**Q17: D** Courses 1 and 2 are both PSC-I, full RT (Practice Tank File).
**Q18: B** Courses 6, 7, and 8 are all PSC-III, no RT (Practice Tank File).
**Q19: C** Because t\_min = 2.6DGH ÷ (SE), a higher E in the denominator produces a smaller
t\_min, with every other input unchanged.

\newpage

## 12.3 Station 3 — Maximum Fill Height (the Signature AST Calculation)

**what it is.** One relationship, worked in two directions, is this book's single most important
calculation: given a course's actual thickness, find the maximum liquid height that course can
support above its own base; given a required design liquid height, find the minimum thickness
that course needs. This is the calculation that makes an aboveground storage tank's shell
evaluation fundamentally different from a pressure vessel's or a piping system's:

> **H = S·E·t ÷ (2.6·D·G)** maximum fill height above a course's own base, given thickness
> **t\_min = 2.6·D·G·H ÷ (S·E)** required minimum thickness, given a design liquid height

where S = allowable stress, E = joint efficiency (Station 2), t (or t\_min) = the course's
thickness, D = the tank's constant **nominal shell diameter** — never a radius, never an inside
or corroded-condition diameter — G = the stored product's specific gravity, and H = the liquid
height above that specific course's own base (not above grade, not above the tank's overall
bottom, unless the course being evaluated IS the bottom course). The two formulas are algebraic
inverses of each other, so a t\_min computed from a target H, then run back through the H formula,
returns exactly that same target H.

**why the 2.6 and G matter.** The constant 2.6 is a fixed geometric/unit-conversion factor built
into this hydrostatic relationship; G is the stored product's specific gravity — a lighter
product (lower G) lets a given shell thickness support a taller liquid column than a heavier
product would, because a taller column of a lighter fluid produces the same hydrostatic pressure
at the course's base as a shorter column of a heavier one. Both factors sit in the same position
(the denominator, for the H direction) and both must be carried through every substitution — a
common test trap is dropping either one, or dropping only G while keeping the 2.6.

**per-course vs. whole-tank governing course.** Every course has its OWN maximum fill height
above its OWN base. Adding a course's base elevation to its own H gives that course's
**absolute maximum-fill elevation** — the highest liquid surface, measured from the tank's
overall bottom, that course alone could support. The **whole-tank governing course** is whichever
course produces the **SMALLEST** absolute maximum-fill elevation among all courses — that course
runs out of shell strength first as the tank is filled, so it (not the tallest course, not the
bottom course by default, and not any single course chosen by convention) sets the ceiling for
the entire tank.

**why it matters.** This calculation directly supports a rerating decision — changing a tank's
officially recognized maximum permitted fill height — and is the single most heavily tested
calculation type in this book's calculation bench.

**on the test.** Before touching a calculator: confirm which direction (H or t\_min) the problem
wants, confirm the diameter given is truly the constant nominal diameter (never a radius),
confirm G and the 2.6 factor are both carried through, and — for a governing-course question —
confirm you are comparing ABSOLUTE elevations (base + H), not each course's bare H value in
isolation.

**memory hook.** **H = S times E times t, over 2.6 times D times G. D is always the constant
NOMINAL diameter, never a radius. The governing course is whichever one gives the SMALLEST
absolute elevation — it runs out of shell strength first.**

### Worked Example 1 — Course 1's maximum fill height (Practice Tank File)

TK-4402 shell course 1 (bottom): S = 21,600 psi (148.9 MPa), E = 1.00, t (2026 actual) = 0.4500
in (11.430 mm), D = 75.00 ft (22.8600 m), G = 0.87. Course 1's base elevation = 0 ft (it is the
bottom course).

**H\_max above course 1's own base.** H = (21,600 × 1.00 × 0.4500) ÷ (2.6 × 75.00 × 0.87) =
9,720.000 ÷ 169.65 = **57.294 ft (17.463 m)**.

**absolute maximum-fill elevation.** = base (0 ft) + H\_max (57.294 ft) = **57.294 ft
(17.463 m)**, since course 1's own base is the tank's overall bottom.

### Worked Example 2 — Course 3's maximum fill height and the whole-tank governing course (Practice Tank File)

TK-4402 shell course 3: S = 21,600 psi, E = 0.88, t (2026 actual) = 0.3600 in (9.144 mm), D =
75.00 ft, G = 0.87. Course 3's base elevation = 12 ft (1.5 courses below it at 6 ft each).

**H\_max above course 3's own base.** H = (21,600 × 0.88 × 0.3600) ÷ (2.6 × 75.00 × 0.87) =
6,842.880 ÷ 169.65 = **40.335 ft (12.294 m)**.

**absolute maximum-fill elevation.** = 12 + 40.335 = **52.335 ft (15.952 m)**.

**identifying the governing course.** Working the identical two steps for all eight of TK-4402's
courses gives absolute maximum-fill elevations of 57.294 ft (course 1), 59.220 ft (course 2),
**52.335 ft (course 3)**, 55.422 ft (course 4), 57.962 ft (course 5), 57.170 ft (course 6), 60.263
ft (course 7), and 66.463 ft (course 8, Practice Tank File VALUES-INDEX). Course 3's 52.335 ft is
the SMALLEST of all eight — course 3 is TK-4402's whole-tank-governing course.

**what it means that the governing elevation exceeds the actual shell height.** TK-4402's actual
shell height is 48.00 ft (14.6304 m) — LESS than course 3's own 52.335 ft governing elevation.
Shell strength is not currently the limiting factor on this tank's fill height at 2026 readings —
the tank is constrained by freeboard/overflow protection instead, a legitimate result, not a data
error.

### Worked Example 3 — The inverse direction: required t\_min for a target design liquid height (Practice Tank File)

TK-4402 shell course 5: S = 23,300 psi (160.6 MPa), E = 0.88, D = 75.00 ft, G = 0.87, and a
target design liquid height above this course's own base of H = 22.00 ft (6.7056 m).

**t\_min.** = 2.6 × 75.00 × 0.87 × 22.00 ÷ (23,300 × 0.88) = 3,732.30 ÷ 20,504 = **0.18203 in
(4.6235 mm)** — the same figure Station 2's Worked Example 2 reached, confirming the two
directions are consistent inverses of each other.

### Station 3 Drill — Maximum Fill Height (Both Directions)

**Q20.** In H = S·E·t ÷ (2.6·D·G), what do the constant 2.6 and the factor G together account
for?

A. G is the tank's joint efficiency, unrelated to product density
B. 2.6 is a corrosion allowance factor
C. G is a temperature correction, not a specific gravity term
D. A fixed geometric/unit-conversion constant, 2.6, combined with the stored product's specific
   gravity, G, converting a stress-based thickness relationship into a hydrostatic fill-height
   limit

**Q21.** In every Station 3 formula in this chapter, what does D represent?

A. The shell's inside radius
B. The course's corroded-condition diameter, recalculated at each inspection
C. The tank's constant nominal shell diameter, never a radius
D. The mean-wall diameter, averaged across all eight courses

**Q22.** TK-4402 shell course 2: S = 21,600 psi, E = 1.00, D = 75.00 ft, G = 0.87, t (2026
actual) = 0.4180 in (Practice Tank File). What is the maximum fill height above course 2's own
base?

A. 59.220 ft
B. 106.440 ft
C. 57.294 ft
D. 53.220 ft

**Q23.** TK-4402 shell course 4: S = 21,600 psi, E = 0.88, D = 75.00 ft, G = 0.87, t (2026
actual) = 0.3340 in (Practice Tank File). What is the maximum fill height above course 4's own
base?

A. 42.525 ft
B. 55.422 ft
C. 74.844 ft
D. 37.422 ft

**Q24.** TK-4402 shell course 6: S = 23,300 psi, E = 0.73, D = 75.00 ft, G = 0.87, t (2026
actual) = 0.2710 in (Practice Tank File). What is the maximum fill height above course 6's own
base?

A. 57.170 ft
B. 27.170 ft
C. 32.756 ft
D. 54.340 ft

**Q25.** TK-4402 shell course 7: S = 23,300 psi, E = 0.73, D = 75.00 ft, G = 0.87, t (2026
actual) = 0.2420 in (Practice Tank File). What is the maximum fill height above course 7's own
base?

A. 60.263 ft
B. 48.526 ft
C. 21.109 ft
D. 24.263 ft

**Q26.** TK-4402 shell course 4's maximum fill height above its own base is 37.422 ft, and course
4's base elevation is 18 ft (Practice Tank File). What is course 4's absolute maximum-fill
elevation?

A. 37.422 ft
B. 18.000 ft
C. 43.422 ft
D. 55.422 ft

**Q27.** TK-4402 shell course 7's maximum fill height above its own base is 24.263 ft, and
course 7's base elevation is 36 ft (Practice Tank File). What is course 7's absolute
maximum-fill elevation?

A. 24.263 ft
B. 60.263 ft
C. 54.263 ft
D. 36.000 ft

**Q28.** TK-4402's eight courses' absolute maximum-fill elevations are 57.294, 59.220, 52.335,
55.422, 57.962, 57.170, 60.263, and 66.463 ft for courses 1 through 8 respectively (Practice
Tank File). Which course governs the tank's whole-tank maximum fill height?

A. Course 3 (52.335 ft, the smallest of the eight)
B. Course 8 (66.463 ft, the largest of the eight)
C. Course 1 (57.294 ft, the bottom course)
D. Course 7 (60.263 ft)

**Q29.** Why does the SMALLEST absolute maximum-fill elevation among all courses govern the
whole tank, rather than the largest?

A. Because the smallest-elevation course is the first course to run out of shell strength as the
   tank is filled — every other course could still hold more
B. Because the largest-elevation course is always the newest course installed
C. Because course 1 always governs by convention, regardless of its computed value
D. Because the tank's design liquid level always governs — never any single course's own value

**Q30.** TK-4402's governing elevation (course 3, 52.335 ft) exceeds the tank's actual 48.00 ft
shell height. What does this mean?

A. The tank is unsafe to operate at any fill level
B. Shell strength is not currently the limiting factor on fill height — the tank is constrained
   by freeboard/overflow protection instead
C. The calculation must be in error — a governing elevation can never exceed actual shell height
D. The tank must be immediately re-plated to correct the discrepancy

**Q31.** TK-4402 shell course 8: S = 23,300 psi, E = 0.73, D = 75.00 ft, G = 0.87, and a target
design liquid height above course 8's own base of H = 4.00 ft (Practice Tank File). What is the
required minimum thickness, t\_min?

A. 0.03990 in
B. 0.01995 in
C. 0.02913 in
D. 0.04586 in

**Q32.** TK-4402 shell course 2: S = 21,600 psi, E = 1.00, D = 75.00 ft, G = 0.87, and a target
design liquid height above course 2's own base of H = 40.00 ft (Practice Tank File). What is the
required minimum thickness, t\_min?

A. 0.15709 in
B. 0.35701 in
C. 0.36112 in
D. 0.31417 in

**Q33.** An inspector computes course 1's maximum fill height above its own base using TK-4402's
radius, 37.50 ft, in place of its diameter, 75.00 ft — while correctly using S = 21,600 psi,
E = 1.00, t = 0.4500 in, and G = 0.87. Compared with the correct result of 57.294 ft, what does
this error produce?

A. A smaller result, 28.647 ft
B. No change — the formula is insensitive to which diameter definition is used
C. A larger result, 114.588 ft
D. A negative, physically meaningless result

**Q34.** An inspector computes course 6's maximum fill height above its own base but mistakenly
uses E = 1.00 in place of course 6's actual E = 0.73 — while correctly using S = 23,300 psi,
D = 75.00 ft, G = 0.87, and t = 0.2710 in. Compared with the correct result of 27.170 ft, what
does this error produce?

A. A smaller result, 19.834 ft
B. A larger, non-conservative result, 37.219 ft
C. No change, since E does not affect the maximum-fill-height formula
D. A negative, physically meaningless result

### Station 3 Answer key

**Q20: D** The 2.6 constant and the product specific gravity G together convert a stress-based
thickness relationship into a hydrostatic fill-height limit.
**Q21: C** D is the tank's constant nominal shell diameter throughout, per the formula's own
definition — never a radius.
**Q22: D** H = (21,600 × 1.00 × 0.4180) ÷ (2.6 × 75.00 × 0.87) = 53.220 ft (16.221 m). Wrong paths: A = course 2's base elevation (6 ft) was added in, reporting the absolute elevation instead of H alone; B = the tank's radius (37.50 ft) was used in place of the diameter, doubling the result; C = course 1's maximum fill height (57.294 ft) was mistakenly reported instead of course 2's own, a different course entirely.
**Q23: D** H = (21,600 × 0.88 × 0.3340) ÷ (2.6 × 75.00 × 0.87) = 37.422 ft (11.406 m). Wrong paths: A = E was mistakenly left at 1.00 instead of course 4's actual 0.88; B = this is course 4's absolute maximum-fill elevation (base 18 ft + H), not H alone; C = the tank's radius was used in place of the diameter, doubling the result.
**Q24: B** H = (23,300 × 0.73 × 0.2710) ÷ (2.6 × 75.00 × 0.87) = 27.170 ft (8.281 m). Wrong paths: A = this is course 6's absolute maximum-fill elevation (base 30 ft + H), not H alone; C = E was mistakenly used as 0.88 instead of course 6's actual 0.73; D = the tank's radius was used in place of the diameter, doubling the result.
**Q25: D** H = (23,300 × 0.73 × 0.2420) ÷ (2.6 × 75.00 × 0.87) = 24.263 ft (7.395 m). Wrong paths: A = this is course 7's absolute maximum-fill elevation (base 36 ft + H), not H alone; B = the tank's radius was used in place of the diameter, doubling the result; C = the specific gravity G was omitted from the denominator entirely.
**Q26: D** absolute elevation = 18 + 37.422 = 55.422 ft (16.893 m). Wrong paths: A = H alone was reported, with the base elevation not added; B = the base elevation alone was reported, with H not added; C = course 2's base elevation (6 ft) was mistakenly added instead of course 4's own (18 ft).
**Q27: B** absolute elevation = 36 + 24.263 = 60.263 ft (18.368 m). Wrong paths: A = H alone was reported, with the base elevation not added; C = course 6's base elevation (30 ft) was mistakenly added instead of course 7's own (36 ft); D = the base elevation alone was reported, with H not added.
**Q28: A** Course 3's 52.335 ft is the smallest of all eight absolute elevations, so it governs.
**Q29: A** The smallest-elevation course runs out of shell strength first as the tank is filled;
every other course could still hold a taller liquid column.
**Q30: B** A governing elevation above actual shell height means shell strength is not currently
limiting — the tank is constrained by freeboard/overflow protection instead, at 2026 readings.
**Q31: A** t\_min = 2.6 × 75.00 × 0.87 × 4.00 ÷ (23,300 × 0.73) = 0.03990 in (1.0134 mm). Wrong paths: B = the tank's radius was used in place of the diameter, halving the result; C = E was mistakenly left at 1.00 instead of course 8's actual 0.73; D = the specific gravity G was omitted from the denominator entirely.
**Q32: D** t\_min = 2.6 × 75.00 × 0.87 × 40.00 ÷ (21,600 × 1.00) = 0.31417 in (7.9799 mm). Wrong paths: A = the tank's radius was used in place of the diameter, halving the result; B = E was mistakenly used as 0.88 instead of course 2's actual 1.00; C = the specific gravity G was omitted from the denominator entirely.
**Q33: C** Using the radius (37.50 ft) halves the diameter term in the denominator, which
DOUBLES the result: 57.294 × 2 = 114.588 ft (34.926 m) — a larger, not smaller, result.
**Q34: B** Using E = 1.00 in place of the actual 0.73 (E sits in the numerator) scales the result
up by 1.00 ÷ 0.73: 27.170 × (1.00 ÷ 0.73) = 37.219 ft (11.344 m) — a larger, non-conservative
result.

\newpage

## 12.4 Station 4 — Weld Sizes for Shell & Roof Openings

**what it is.** A shell manway, a shell nozzle, or a roof nozzle is attached to its landing plate
with a fillet weld, and that weld's leg size must be matched to the thinner of the two members it
joins — because the thinner member is the one that limits how much weld metal the joint can
actually develop. This book's own invented **practice weld-leg rule** (Chapter 19, Appendix A.6)
stands in for the real determination:

> **leg = 0.7 × (thinner of the neck and the landing shell/roof plate), rounded UP to the
> nearest 1/16 in (nearest 0.5 mm in SI)**

using each member's **CURRENT (latest field)** thickness — the as-found metal a weld made today
must actually be sized against — never the original nominal thickness, which ignores whatever
has already corroded away.

> This 0.7-times-thinner-member, round-up-to-the-nearest-1/16-in rule is this book's own invented
> teaching tool — not a real API 650/653 weld-sizing provision. Its multiplier and rounding
> convention were chosen for arithmetic practice only; do not carry this rule onto a real exam or
> a real tank.

**why "thinner," and why "current."** Comparing the neck and the landing plate and taking the
THINNER of the two mirrors a real fillet weld's actual limiting behavior — a weld leg larger than
the thinner member can develop is wasted metal, and one smaller may not develop full joint
strength. Using each member's CURRENT thickness, rather than its nominal, matters because a
course or roof plate that has corroded since construction may now be thinner than its neck — or
thinner than it was when the tank was new — and a weld leg sized off an out-of-date nominal figure
would not reflect the metal actually available today.

**why it matters.** A weld-leg calculation that reads the wrong member as "thinner," or that uses
nominal instead of current thickness, produces a leg size that does not match the metal actually
on the tank today.

**on the test.** Compare BOTH members' CURRENT thicknesses before selecting the thinner one;
compute the raw 0.7× figure; then round UP — never down — to the nearest 1/16 in (0.5 mm).

**memory hook.** **Leg = 0.7 times the THINNER member's CURRENT thickness, rounded UP to the
next 1/16 in. Compare both members first — never assume which one is thinner, and never reach
for nominal thickness.**

### Worked Example 1 — Shell manway MW-1 (Practice Tank File)

TK-4402's MW-1 (24.000 in / 609.600 mm shell manway, course 1): shell current (2026) thickness =
0.4500 in, neck current thickness = 0.3750 in.

**thinner member.** 0.3750 in (neck) < 0.4500 in (shell), so the neck governs.

**leg.** = 0.7 × 0.3750 = 0.26250 in → rounded UP to the next 1/16 in → **0.3125 in (7.9375 mm)**.

### Worked Example 2 — Shell fill nozzle FN-1 (Practice Tank File)

TK-4402's FN-1 (8.625 in / 219.075 mm shell fill nozzle, course 2): shell current (2026)
thickness = 0.4180 in, neck current thickness = 0.3220 in.

**thinner member.** 0.3220 in (neck) < 0.4180 in (shell), so the neck governs.

**leg.** = 0.7 × 0.3220 = 0.22540 in → rounded UP to the next 1/16 in → **0.2500 in (6.3500 mm)**.

### Worked Example 3 — Roof vent nozzle RV-1, where the ROOF plate governs (Practice Tank File)

TK-4402's RV-1 (8.625 in / 219.075 mm roof vent nozzle): roof current (2026) thickness = 0.1715
in, neck thickness = 0.2500 in.

**thinner member.** 0.1715 in (roof plate) < 0.2500 in (neck) — the ROOF plate governs this time,
not the neck, because it has corroded further.

**leg.** = 0.7 × 0.1715 = 0.12005 in → rounded UP to the next 1/16 in → **0.1250 in (3.1750 mm)**.

### Station 4 Drill — Weld Sizes for Shell & Roof Openings

**Q35.** This practice's nozzle weld-leg rule sizes each opening's attachment fillet weld off
which thickness?

A. The neck's nominal (as-built) thickness alone
B. The THICKER of the two members, using nominal thickness
C. 0.7 times the THINNER of the neck and the landing shell/roof plate, using each member's
   CURRENT (latest field) thickness
D. The average of the neck and landing-plate CURRENT thicknesses

**Q36.** TK-4402's MW-1: shell current thickness = 0.4500 in, neck current thickness = 0.3750 in
(Practice Tank File). What is the required weld-leg size?

A. 0.2625 in
B. 0.3750 in
C. 0.2500 in
D. 0.3125 in

**Q37.** TK-4402's FN-1: shell current thickness = 0.4180 in, neck current thickness = 0.3220 in
(Practice Tank File). What is the required weld-leg size?

A. 0.2254 in
B. 0.2500 in
C. 0.3125 in
D. 0.1875 in

**Q38.** TK-4402's RV-1: roof current thickness = 0.1715 in, neck thickness = 0.2500 in
(Practice Tank File). What is the required weld-leg size?

A. 0.1250 in
B. 0.1875 in
C. 0.12005 in
D. 0.0625 in

**Q39.** An invented shell nozzle: neck current thickness = 0.2800 in, landing shell current
thickness = 0.3600 in. What is the required weld-leg size?

A. 0.1960 in
B. 0.1250 in
C. 0.2500 in
D. 0.1875 in

**Q40.** TK-4402's roof plate at RV-1 has corroded from its 0.1875 in nominal thickness down to
its 0.1715 in current (2026) thickness (Practice Tank File); RV-1's neck is 0.2500 in. If an
inspector used the roof's NOMINAL 0.1875 in instead of its CURRENT 0.1715 in when sizing this
weld leg, what result would this error produce, compared with the correct current-based 0.1250
in?

A. The identical result, 0.1250 in, since nominal and current are interchangeable in this rule
B. A smaller, undersized leg — 0.1000 in
C. A larger, oversized leg, 0.1875 in — inflated because the corroded current thickness, not the
   original nominal, is the true governing metal available today
D. The calculation becomes undefined without a stated corrosion allowance

### Station 4 Answer key

**Q35: C** The rule sizes each weld leg at 0.7 times the thinner member's CURRENT thickness,
rounded up to the nearest 1/16 in.
**Q36: D** thinner member = 0.3750 in (neck); leg = 0.7 × 0.3750 = 0.2625 in, rounded up to 0.3125 in (7.9375 mm). Wrong paths: A = the raw (unrounded) figure was reported; B = the shell thickness was mistakenly compared as "thinner" without checking the neck, then rounded up; C = this is FN-1's correct leg, a different nozzle entirely.
**Q37: B** thinner member = 0.3220 in (neck); leg = 0.7 × 0.3220 = 0.2254 in, rounded up to 0.2500 in (6.3500 mm). Wrong paths: A = the raw (unrounded) figure was reported; C = this is MW-1's correct leg, a different nozzle entirely; D = the raw figure was rounded DOWN instead of up.
**Q38: A** thinner member = 0.1715 in (the ROOF plate, not the neck); leg = 0.7 × 0.1715 = 0.12005 in, rounded up to 0.1250 in (3.1750 mm). Wrong paths: B = the neck (0.2500 in) was mistakenly compared as "thinner" instead of the roof plate; C = the raw (unrounded) figure was reported; D = the raw figure was rounded DOWN instead of up.
**Q39: C** thinner member = 0.2800 in (neck); leg = 0.7 × 0.2800 = 0.1960 in, rounded up to 0.2500 in (6.3500 mm). Wrong paths: A = the raw (unrounded) figure was reported; B = this is RV-1's correct leg size (0.1250 in), a different nozzle entirely; D = the raw figure was rounded DOWN instead of up.
**Q40: C** Using the roof's 0.1875 in nominal thickness (still the thinner member vs. the 0.2500
in neck) gives leg = 0.7 × 0.1875 = 0.13125 in, rounded up to 0.1875 in — larger than the correct
0.1250 in current-based figure, because it credits metal that has already corroded away.

\newpage

## 12.5 Station 5 — Hot Tapping

**what it is.** Hot tapping — welding a new connection onto a shell course or nozzle while the
tank remains in service — is only appropriate where the course being tapped carries enough EXTRA
wall thickness, beyond its own bare structural minimum, to safely absorb the welding heat input
and the new connection without compromising the course's remaining pressure-retaining or
hydrostatic-retaining capacity. This book's own invented **practice hot-tap margin rule**
(Chapter 19, VALUES-INDEX) stands in for the real determination:

> **margin = t\_latest − t\_min ; PASS if margin ≥ 0.1875 in (4.7625 mm), else FAIL**

where t\_latest is the course's CURRENT (latest field) actual reading and t\_min is that same
course's existing-shell required minimum thickness (Station 3/9's formula).

> This 0.1875 in margin threshold is this book's own invented teaching tool — not a real API 653
> hot-tap-margin provision. Its value was chosen for arithmetic practice only; do not carry it
> onto a real exam or a real tank.

**why margin, not just meeting minimum.** A course could show its actual thickness comfortably
above t\_min and still fail this rule, if the margin between the two is too thin to safely absorb
a hot-tap weld's local heat input on top of the course's already-reduced remaining wall. Passing
this rule requires more than simply "still above minimum" — it requires a stated cushion above
minimum.

**why it matters.** Hot tapping lets a tank stay in service during a repair or a new-connection
installation, but only where this margin genuinely exists; tapping a course that fails this check
risks burning through or otherwise compromising a course that already has little wall to spare.

**on the test.** Always use the course's LATEST actual reading, never its nominal thickness, for
t\_latest — a nominal-based margin overstates how much cushion actually exists today.

**memory hook.** **Margin = latest actual minus t\_min. PASS needs at least 0.1875 in of cushion
— not just "still above minimum." Nominal thickness overstates the margin; always use the
LATEST actual reading.**

### Worked Example 1 — The only course that passes (Practice Tank File)

TK-4402 shell course 8 (top): t\_latest (2026) = 0.2440 in, t\_min = 0.03990 in.

**margin.** = 0.2440 − 0.03990 = **0.20410 in (5.1842 mm)**.

**verdict.** 0.20410 in ≥ 0.1875 in → **PASS** — course 8 is the only course in TK-4402's roster
that clears this rule.

### Worked Example 2 — A course with a wide FAIL margin (Practice Tank File)

TK-4402 shell course 1 (bottom): t\_latest (2026) = 0.4500 in, t\_min = 0.36129 in.

**margin.** = 0.4500 − 0.36129 = **0.08871 in (2.2532 mm)**.

**verdict.** 0.08871 in < 0.1875 in → **FAIL** — despite course 1 having by far the thickest
actual wall (0.4500 in) of any course, its correspondingly high t\_min (driven by its large H
above its own base) leaves too little margin to clear this rule.

### Worked Example 3 — The closest FAIL (Practice Tank File)

TK-4402 shell course 7: t\_latest (2026) = 0.2420 in, t\_min = 0.09974 in.

**margin.** = 0.2420 − 0.09974 = **0.14226 in (3.6134 mm)**.

**verdict.** 0.14226 in < 0.1875 in → **FAIL** — the closest call of any course in the roster,
still short of the 0.1875 in threshold by 0.04524 in.

### Station 5 Drill — Hot Tapping

**Q41.** This practice's hot-tap margin rule (PASS if latest actual thickness minus t\_min is at
least 0.1875 in) is checking for what?

A. Whether the course's joint efficiency, E, is at least 0.88
B. Enough extra wall thickness beyond the bare structural minimum to safely make a hot-tap
   connection while the tank remains in service
C. Whether the course has ever previously been repaired
D. Whether the course's corrosion rate is currently decelerating

**Q42.** TK-4402 shell course 5: t\_latest (2026) = 0.2810 in, t\_min = 0.18203 in (Practice Tank
File). What is the hot-tap margin, and does this course pass?

A. 0.09897 in — FAIL, below the 0.1875 in threshold
B. 0.18203 in — PASS
C. 0.2810 in — PASS
D. 0.09897 in — PASS

**Q43.** TK-4402 shell course 6: t\_latest (2026) = 0.2710 in, t\_min = 0.15959 in (Practice Tank
File). What is the hot-tap margin, and does this course pass?

A. 0.15959 in — PASS
B. 0.2710 in — PASS
C. 0.11141 in — PASS
D. 0.11141 in — FAIL, below the 0.1875 in threshold

**Q44.** Which TK-4402 shell course is the only one whose hot-tap margin meets or exceeds the
0.1875 in threshold (Practice Tank File)?

A. Course 8 — margin 0.20410 in, the only PASS in the roster
B. Course 1 — margin 0.08871 in
C. Course 7 — margin 0.14226 in, the closest FAIL
D. All eight courses pass

**Q45.** If an inspector checked a course's hot-tap margin using its ORIGINAL NOMINAL thickness
instead of its LATEST actual (current) reading, what error would this introduce?

A. It overstates the margin, since nominal thickness ignores metal already lost to corrosion —
   a course could show a false PASS
B. It understates the margin, since nominal thickness is always less than actual thickness
C. No error — nominal and actual thickness are interchangeable in this rule
D. The calculation becomes mathematically undefined

### Station 5 Answer key

**Q41: B** The rule checks for enough extra wall thickness beyond the bare structural minimum to
safely make a hot-tap connection with the tank in service.
**Q42: A** margin = 0.2810 − 0.18203 = 0.09897 in (2.5138 mm), below the 0.1875 in threshold →
FAIL. Wrong paths: B = the t\_min value was reported alone, mislabeled as the margin, with an incorrect PASS verdict; C = the actual reading was reported alone, mislabeled as the margin, with an incorrect PASS verdict; D = the correct margin figure was reported but paired with the wrong (PASS) verdict.
**Q43: D** margin = 0.2710 − 0.15959 = 0.11141 in (2.8298 mm), below the 0.1875 in threshold →
FAIL. Wrong paths: A = the t\_min value was reported alone, mislabeled as the margin, with an incorrect PASS verdict; B = the actual reading was reported alone, mislabeled as the margin, with an incorrect PASS verdict; C = the correct margin figure was reported but paired with the wrong (PASS) verdict.
**Q44: A** Course 8's 0.20410 in margin is the only one in the roster meeting or exceeding 0.1875
in; every other course (including course 7's closest-call 0.14226 in) FAILs.
**Q45: A** Nominal thickness ignores metal already lost to corrosion, so it always overstates a
course's actual current margin — potentially producing a false PASS on a course that would
actually FAIL against its true latest reading.
