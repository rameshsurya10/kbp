<!-- drafting-notes
Ch 12: Calculation Bench I — The Piping Big Four. Part 3 opener. Covers BOK Section I
calculation-category stations 1-4 (corrosion rate/remaining life/inspection interval; weld-
joint quality factor Ej + casting quality factor Ec selection; pipe pressure-design minimum
thickness (Barlow/B31.3 304.1 family) and corroded-pipe MAWP, both t<->P directions; hydro-
static/pneumatic pressure-test pressure). Every formula is taught in fully original wording —
no B31.3/API 570 text reproduced, no "shall be"/"shall not" language, no code table rows
copied (the Ej/Ec tables used here are this book's own Appendix "Practice" tables, already
established and disclaimed in 19-practice-piping-file.md). All Practice Piping Circuit File
("PPCF") worked examples and drill items are tagged "(Practice Piping Circuit File)" and were
copied verbatim, value-for-value, from that file's end-of-file VALUES-INDEX comment before
drafting. A standalone Python script (Task 9 report) recomputed every worked-example result
and every drill's keyed AND distractor numeric value directly from the stated stem inputs —
independently of this file's authoring — and cross-checked every Practice-Piping-Circuit-File-
sourced number against the VALUES-INDEX; that audit is summarized in the Task 9 report,
ending in an explicit 0-mismatch result.

Real-fact [VERIFY] claims in this chapter beyond the calculation-category LOCATIONS already
covered by SME-PUNCHLIST.md row 11 (do not duplicate that row): the governing-rate convention
when short-term and long-term corrosion rates disagree, and the half-remaining-life-plus-cap
interval tie-back, are both already covered by existing rows 18-19 (interval logic / corrosion-
rate determination) — referenced, not duplicated, here. NEW claim families first appearing in
this calculation bench (Ej/Ec selection-logic mechanics, hydro/pneumatic test precautions, the
stated 1.5/1.1 test-pressure multiplier magnitudes) are consolidated into one new row, SME-
PUNCHLIST.md row 28, per the house instruction to append only genuinely new real-claim families
rather than one row per tag. No [VERIFY] tag sits on a Practice Piping Circuit File value
(verified by construction against the VALUES-INDEX), a Practice Weld-Joint/Casting Quality
Factor Table value, or any drill distractor.

Conversions used throughout, matching 19-practice-piping-file.md: 1 in = 25.4 mm;
1 psi = 6.894757 kPa; 1 ft = 0.3048 m; deg C = (deg F - 32) * 5/9. D = outside diameter
throughout every Barlow-family formula in this chapter, per the formula's own definition —
never confused with inside diameter or radius (a deliberately drilled distractor path below).

45 drill Qs (stems-only), by station: Station 1 (corrosion rate/remaining life/interval logic)
Q1-12; Station 2 (Ej/Ec selection) Q13-22; Station 3 (pipe minimum thickness & corroded MAWP,
both directions) Q23-37; Station 4 (hydrostatic/pneumatic test pressure) Q38-45. Correct-answer
sequence (generated programmatically, periodicity-checked before drafting; options placed
directly at their planned letter while drafting, per convention):
B,C,D,D,C,D,C,C,B,B,D,B,B,C,B,A,D,A,D,B,C,D,C,A,A,D,B,D,D,A,B,C,C,A,A,C,A,A,B,A,A,C,D,B,A
Tally: A x12 (26.7%), B x11 (24.4%), C x11 (24.4%), D x11 (24.4%). Longest same-letter run = 2.
Offset-periodicity check (k=1..4): 22.7% / 23.3% / 31.0% / 19.5% — all under the 40% defect
threshold. Zero repeated 4-letter windows at any pair of positions. Full script output in the
Task 9 report. No B31.3/API 570 text quoted or closely paraphrased anywhere. Comment stripped
at build.
-->

\newpage

# Part 3 · The Calculation Bench

# Chapter 12 · Calculation Bench I — The Piping Big Four

Everything up to this point has been reading, recognizing, and reasoning. This chapter and the
next ask you to compute. Four stations here — corrosion rate and remaining life, weld-joint and
casting quality factor selection, pipe pressure-design thickness and corroded-pipe MAWP, and
pressure-test pressure — cover the arithmetic the BOK lists among the most heavily and most
reliably tested calculations on the closed-book half of the exam. Work every example by hand
before checking the worked solution. A formula you have only read is not the same as a formula
you have used.

Every numeric input in every drill below is stated in the problem itself. Items tagged
**(Practice Piping Circuit File)** draw their numbers from Appendix A (Chapter 19) — restate
those values as you work the problem; do not flip back and forth. All other items invent their
own self-contained numbers.

## 12.1 Station 1 — Corrosion Rate, Remaining Life & Inspection Intervals

**what it is.** A run of dated thickness readings at the same condition-monitoring location
(CML) — see Chapter 3 — yields four related numbers: **metal loss** (how much wall thickness
has already disappeared), **corrosion rate** (how fast it is disappearing), **remaining
corrosion allowance, RCA** (how much of today's margin above bare minimum thickness is still
unconsumed), and **remaining life** (how many more years the current rate can run before that
location reaches its bare required thickness). Chapter 3 already taught the *logic* of turning
a remaining-life figure into an inspection interval, including the half-remaining-life idea —
this station supplies the arithmetic that logic runs on.

**metal loss.** An earlier thickness reading minus a later one. No time, no rate — just how much
wall thickness is gone.

**corrosion rate.** Two dated readings at the same CML, divided by the years between them:

> **rate (mils/yr) = (earlier reading − later reading) × 1,000 ÷ years elapsed** [readings in
> inches]
> **rate (mm/yr) = (earlier reading − later reading) ÷ years elapsed** [readings in mm]

A single interval gives a **short-term rate**. Stringing every reading together since baseline
gives a **long-term rate**. On a clean, steady mechanism the two agree closely. When they
diverge, this station's default teaching convention governs on **whichever rate is more
conservative — the faster, worse-case figure** [VERIFY the exact governing-rate rule against
API 570's own guidance; SME-PUNCHLIST row 19], not an automatic preference for one over the
other. A single unusually slow recent interval should never be used to justify a longer
interval while a faster underlying trend is ignored — nor should a single unusually fast recent
interval be waved off by an older, slower average.

**remaining corrosion allowance (RCA).**

> **RCA = t\_actual − t\_required**

where t\_actual is the latest field reading and t\_required is the bare pressure-design minimum
thickness Station 3 computes (this station borrows that result). RCA is *not* the corrosion
allowance (CA) stamped on the circuit's design basis — CA is the original as-built margin; RCA
is whatever fraction of it remains unconsumed today.

**remaining life.**

> **remaining life (yr) = RCA ÷ corrosion rate = (t\_actual − t\_required) × 1,000 ÷ rate
> (mils/yr)** [inches]; the equivalent mm ÷ (mm/yr) division works the same way in SI.

**why it matters.** Remaining life feeds directly into Chapter 3's interval logic: the next
inspection is generally set at roughly **half** of the calculated remaining life, and that
half-life figure is then still checked against Chapter 3's own maximum interval cap before being
finalized [VERIFY row 18].

**on the test.** Confirm which thickness reading a problem wants — nominal (as-built), actual
(latest field reading), or required — before touching a calculator. Using the wrong one of the
three is the single most common calculation-bench error on this station.

**memory hook.** **Metal loss is what's gone. Corrosion rate is how fast. RCA is what's left of
today's margin. Remaining life is how long that margin lasts at the governing rate.**

### Worked Example 1 — A clean, well-behaved deadleg branch (Practice Piping Circuit File)

PPC-102 (Amine Regenerator Deadleg), CML-1, branch near the main-header tee. Readings: 2016
(baseline) 0.2160 in (5.4864 mm); 2020 0.2040 in (5.1816 mm); 2024 0.1920 in (4.8768 mm); 2026
0.1860 in (4.7244 mm). Design: D = 3.500 in (88.900 mm), P = 175 psig (1,206.6 kPa), S = 17,400
psi (119.97 MPa), Ej = 0.87 (PJ-III), Y = 0.40.

**corrosion rate, every interval.** 2016–2020: (0.2160 − 0.2040) × 1,000 ÷ 4 = **3.000 mil/yr**
(SI: (5.4864 − 5.1816) ÷ 4 = **0.0762 mm/yr**). 2020–2024 and 2024–2026 repeat the identical
3.000 mil/yr — a clean rate with short-term and long-term in full agreement.

**t\_required (Station 3's formula, borrowed here).** t = PD ÷ (2(SEj + PY)) = (175 × 3.500) ÷
(2 × (17,400 × 0.87 + 175 × 0.40)) = 612.5 ÷ 30,416 = **0.02014 in (0.5115 mm)**.

**remaining life.** = (0.1860 − 0.02014) × 1,000 ÷ 3.000 = 0.16586 × 1,000 ÷ 3.000 = **55.29
yr**.

### Worked Example 2 — A short-remaining-life MIC branch and the half-life idea (Practice Piping Circuit File)

PPC-107 (Cooling Water Loop Branch), CML-2, low-flow standby branch to a spare exchanger.
Readings: 2018 (baseline) 0.1480 in; 2022 0.1280 in; 2025 0.0960 in; 2026 0.0790 in. Design:
D = 8.625 in, P = 90 psig, S = 15,800 psi, Ej = 0.87 (PJ-III), Y = 0.40. This branch sees
continuous flow only during rare service swaps — the low-flow condition that lets a
microbiologically-influenced-corrosion (MIC) colony establish itself and pit the wall locally.

**short-term rates.** 2018–2022: (0.1480−0.1280)×1,000÷4 = 5.000 mil/yr. 2022–2025:
(0.1280−0.0960)×1,000÷3 = 10.667 mil/yr. 2025–2026: (0.0960−0.0790)×1,000÷1 = **17.000
mil/yr** — sharply accelerating.

**long-term average rate.** = (0.1480 − 0.0790) × 1,000 ÷ 8 = **8.625 mil/yr**.

**t\_required.** t = (90 × 8.625) ÷ (2 × (15,800 × 0.87 + 90 × 0.40)) = 776.25 ÷ 27,564 =
**0.02816 in**.

**remaining life, governed on the more conservative rate.** The latest short-term interval
(17.000 mil/yr) is far faster than the long-term average (8.625 mil/yr), so the short-term
figure is the more conservative choice and governs: (0.0790 − 0.02816) × 1,000 ÷ 17.000 =
0.05084 × 1,000 ÷ 17.000 = **2.99 yr** — the shortest remaining life anywhere in the Practice
Piping Circuit File.

**applying the half-remaining-life idea.** The next inspection is not set at the full 2.99 yr;
it is set at roughly **half** — about **1.49–1.50 yr**, roughly 18 months — so a worse-than-
expected rate is caught well before this CML actually reaches t\_required. That half-life figure
would then still be checked against Chapter 3's maximum interval cap before being finalized
[VERIFY row 18].

### Worked Example 3 — Long-term vs. short-term rate on a soil-to-air interface (Practice Piping Circuit File)

PPC-103 (Diesel Transfer Line), CML-2, the soil-to-air interface itself at grade on the riser.
Readings: 2012 (baseline) 0.2800 in; 2018 0.2620 in; 2024 0.2360 in; 2026 0.2260 in. Design:
D = 6.625 in, P = 230 psig, S = 19,200 psi, Ej = 0.94 (PJ-II), Y = 0.40.

**short-term rates.** 2012–2018: (0.2800−0.2620)×1,000÷6 = 3.000 mil/yr. 2018–2024:
(0.2620−0.2360)×1,000÷6 = 4.333 mil/yr. 2024–2026: (0.2360−0.2260)×1,000÷2 = **5.000 mil/yr** —
accelerating at the interface.

**long-term average rate.** = (0.2800 − 0.2260) × 1,000 ÷ 14 = **3.857 mil/yr**.

**t\_required.** t = (230 × 6.625) ÷ (2 × (19,200 × 0.94 + 230 × 0.40)) = 1,523.75 ÷ 36,280 =
**0.04200 in (1.0668 mm)**.

**remaining life, governed on the more conservative rate.** Here the latest short-term rate
(5.000 mil/yr) is faster than the long-term average (3.857 mil/yr), so the short-term figure
governs: (0.2260 − 0.04200) × 1,000 ÷ 5.000 = **36.80 yr**.

**why not the long-term average?** Using 3.857 mil/yr instead would give (0.2260 − 0.04200) ×
1,000 ÷ 3.857 = 47.70 yr — a longer, more optimistic interval built on the whole-history average
rather than the faster, worse-case trend now visible at the interface itself. Governing on the
more conservative rate is precisely what avoids that kind of optimism.

### Station 1 Drill — Corrosion Rate, Remaining Life & Inspection Intervals

**Q1.** What does a corrosion rate calculated from two dated thickness readings represent?

A. The circuit's original design corrosion allowance
B. The average rate at which wall thickness has been lost between the two readings
C. The circuit's calculated remaining life, restated as a rate
D. The circuit's remaining corrosion allowance today

**Q2.** PPC-106's CML-2 reads 0.2800 in in 2013 and 0.2560 in in 2019 (Practice Piping Circuit
File). What is the total metal loss over that span?

A. 0.2560 in
B. 0.2800 in
C. 0.0240 in
D. 4.000 mil/yr

**Q3.** PPC-104's CML-1 reads 0.1380 in in 2025 and 0.1350 in in 2026 (Practice Piping Circuit
File). What is the corrosion rate over that single-year interval?

A. 0.0030 mil/yr
B. 1.500 mil/yr
C. 0.1380 mil/yr
D. 3.000 mil/yr

**Q4.** PPC-108's CML-1 reads 0.4020 in in 2026 (Practice Piping Circuit File), its shell's
required thickness computes to 0.11161 in, and its corrosion rate is a clean 2.000 mil/yr. What
is the remaining life at this CML?

A. 91.80 yr
B. 0.29039 in
C. 2.000 mil/yr
D. 145.19 yr

**Q5.** Per this station's teaching, when a CML's short-term and long-term corrosion rates
disagree, which one generally governs, as this book's default convention [VERIFY the exact
governing-rate rule against API 570's own guidance]?

A. The average of the two oldest readings on file, ignoring every reading taken since
B. The first interval measured after baseline, regardless of any later trend
C. Whichever of the two rates is more conservative — the faster, worse-case rate
D. The fastest short-term interval ever recorded, regardless of the current trend

**Q6.** PPC-103's CML-2 shows a long-term average rate of 3.857 mil/yr and a latest short-term
rate of 5.000 mil/yr, a required thickness of 0.04200 in, and a latest actual reading of
0.2260 in (Practice Piping Circuit File). Governed correctly on the more conservative rate,
what is the remaining life at this CML?

A. 224.00 yr
B. 144.67 yr
C. 47.70 yr
D. 36.80 yr

**Q7.** PPC-107 CML-2's remaining life computes to 2.99 yr (Practice Piping Circuit File, Worked
Example 2). Applying the half-remaining-life idea, roughly what next-inspection interval does
that point to?

A. 2.99 yr
B. 5.98 yr
C. ~1.49–1.50 yr
D. 0.00 yr

**Q8.** After computing a half-remaining-life interval, what additional check does this
station's interval logic require before that interval is finalized [VERIFY row 18]?

A. The computed interval should automatically be doubled
B. No further check is needed once the half-life arithmetic is complete
C. Checking the half-life interval against the maximum interval cap
D. The cap does not apply when the circuit's own corrosion rate is nonzero

**Q9.** PPC-107's CML-1 (main loop, continuous flow) shows a clean long-term average rate of
0.875 mil/yr, a required thickness of 0.02816 in, and a latest actual reading of 0.1410 in
(Practice Piping Circuit File). What is the remaining life at this CML?

A. 5.89 yr
B. 128.96 yr
C. 2.99 yr
D. 0.875 mil/yr

**Q10.** An inspector computes a CML's remaining life using the circuit's **nominal (as-built)**
thickness in place of the latest actual field reading. What error does this introduce?

A. No error — nominal and actual thickness are interchangeable in this formula
B. It overstates remaining life
C. It understates remaining life
D. The calculation becomes mathematically undefined

**Q11.** Why does the remaining-life formula use the **latest** actual reading rather than the
baseline reading?

A. The baseline reading reflects instrument calibration more precisely than a later reading
B. Regulations require averaging every reading ever taken into one figure before use
C. The choice of reading makes no difference to the computed result
D. The latest reading reflects the CML's current condition

**Q12.** PPC-105's CML-2 (elbow extrados, erosion-governed) shows a long-term average rate of
11.455 mil/yr and a latest short-term rate of 14.000 mil/yr, a required thickness of 0.05642 in,
and a latest actual reading of 0.2110 in (Practice Piping Circuit File). Governed correctly on
the more conservative rate, what is the remaining life at this CML?

A. 13.50 yr
B. 11.04 yr
C. 82.53 yr
D. 0.05642 in

### Station 1 Answer key

**Q1: B** Corrosion rate is the average metal-loss rate between two dated readings, used to
project future loss.
**Q2: C** metal loss = 0.2800 − 0.2560 = 0.0240 in (24.0 mil, 0.6096 mm). Wrong paths: A = the latest reading was reported alone, with no subtraction performed; B = the baseline reading was reported alone, with no subtraction performed; D = the metal loss was already divided by the elapsed years, confusing loss with rate.
**Q3: D** rate = (0.1380 − 0.1350) × 1,000 ÷ 1 = 3.000 mil/yr (0.0762 mm/yr). Wrong paths: A = the thickness difference was not multiplied by 1,000; B = the one-year interval was mistakenly treated as two years; C = the later reading was reported alone, mislabeled as a rate.
**Q4: D** remaining life = (0.4020 − 0.11161) × 1,000 ÷ 2.000 = 145.19 yr. Wrong paths: A = this is PPC-108 CML-2's remaining life, not CML-1's; B = this restates the remaining corrosion allowance in inches, not a years figure; C = this restates the corrosion rate, not a remaining-life figure.
**Q5: C** Whichever rate is more conservative (faster/worse-case) governs by default, not an
automatic preference for either figure [VERIFY row 19].
**Q6: D** remaining life = (0.2260 − 0.04200) × 1,000 ÷ 5.000 = 36.80 yr, using the more
conservative (faster) rate. Wrong paths: A = this is CML-1's remaining life on this same circuit, not CML-2's; B = this is CML-3's remaining life on this same circuit, not CML-2's; C = this uses the slower long-term average rate (3.857 mil/yr) instead of the more conservative figure.
**Q7: C** Half of 2.99 yr is roughly 1.49–1.50 yr. Wrong paths: A = the full remaining life, not
halved; B = double the remaining life, not half; D = misreading "half" as meaning immediate
reinspection.
**Q8: C** The computed half-life must still be checked against the maximum interval cap
[VERIFY row 18].
**Q9: B** remaining life = (0.1410 − 0.02816) × 1,000 ÷ 0.875 = 128.96 yr. Wrong paths: A = this is CML-2's long-term remaining life on this same circuit, not CML-1's; C = this is CML-2's short-term remaining life, a different CML entirely; D = this restates the corrosion rate, not a remaining-life figure.
**Q10: B** Nominal thickness ignores metal already lost, inflating the RCA term and overstating
remaining life.
**Q11: D** The latest reading reflects the CML's actual current condition — the correct starting
point for a forward-looking projection.
**Q12: B** remaining life = (0.2110 − 0.05642) × 1,000 ÷ 14.000 = 11.04 yr, using the more
conservative (faster) rate. Wrong paths: A = this uses the slower long-term average rate (11.455 mil/yr) instead of the more conservative figure; C = this is CML-1's remaining life on this same circuit, not CML-2's; D = this restates the required thickness, not a remaining-life figure.

\newpage

## 12.2 Station 2 — Weld-Joint Quality Factor (Ej) & Casting Quality Factor (Ec)

**what it is.** A pipe's pressure-design-thickness calculation credits how completely its
longitudinal weld seam was examined through a **weld-joint quality factor, Ej** — a fraction, at
most 1.00. A cast component (a valve body, a fitting) gets the analogous credit through a
**casting quality factor, Ec**. Both are **selected**, not calculated, by matching a
**fabrication basis** — how the product form was made and how thoroughly its seam or its
casting was examined — to a table [VERIFY the exact category boundaries and RT-level definitions
against current code]. This book's own **Practice Weld-Joint & Casting Quality Factor Tables**
(Chapter 19, Appendix A.2) are the stand-ins this station's drills use.

**the PressurePass Practice Weld-Joint Quality Factor (Ej) Table (from Chapter 19).**

| Practice category | Fabrication basis | Ej |
|---|---|---|
| PJ-I | Seamless pipe — no longitudinal weld seam | 1.00 |
| PJ-II | Welded, full radiography of the longitudinal seam | 0.94 |
| PJ-III | Welded, spot radiography of the longitudinal seam | 0.87 |
| PJ-IV | Welded, no radiographic examination of the seam | 0.77 |
| PJ-V | Furnace butt-welded (continuous weld), no RT | 0.61 |

**the PressurePass Practice Casting Quality Factor (Ec) Table (from Chapter 19).**

| Practice category | Examination basis | Ec |
|---|---|---|
| PC-I | Fully radiographed casting | 1.00 |
| PC-II | Supplementary spot-examined casting (UT or RT) | 0.92 |
| PC-III | Visual-examined casting only, no volumetric NDE | 0.84 |

**seamless product has no seam to grade.** A seamless pipe has no longitudinal weld to examine at
all, so its own fabrication basis (PJ-I) carries the maximum Ej rather than being run through a
radiographic-coverage scale built for a welded seam [VERIFY the exact seamless-product Ej
provision against current code].

**increasing Ej through supplemental NDE.** A joint fabricated and initially examined at one
level is not permanently locked to that level's Ej. Performing additional, supplemental
nondestructive examination — upgrading a spot-radiographed seam to full-length radiography, for
example — can move a joint from a lower-Ej category to a higher one, and every Barlow-family
formula downstream (Station 3) picks up the higher, less-conservative Ej the moment that
supplemental examination is documented [VERIFY the exact supplemental-NDE-upgrade provision
against current code, B31.3 302.3.3(b)].

**why it matters — how Ej and Ec feed Station 3.** Neither factor is an end in itself. Once
selected, it plugs directly into every required-thickness and MAWP formula in Station 3 —
Ej for a welded pipe, tube, or fitting; Ec for a cast component. A lower factor always demands
more metal for the same pressure, because a less-completely-examined product is credited with
less strength.

**on the test.** Match the product's fabrication basis (welded seam RT level, seamless, or
casting examination level) to the correct table first; only then carry that factor into whichever
Station 3 formula the problem is really testing. Do not reach for the Ej table when the problem
is describing a cast component, or the Ec table when it is describing a welded seam.

**memory hook.** **Ej grades a WELDED SEAM's examination. Ec grades a CASTING's examination.
Seamless product skips both scales at the top. More NDE always moves the factor up, never
down.**

### Worked Example 1 — What a lower Ej costs in required thickness

Two otherwise-identical pipe runs: D = 6.625 in (168.275 mm), P = 230 psig (1,585.8 kPa), S =
19,200 psi (132.38 MPa), Y = 0.40. One is PJ-I, seamless (Ej = 1.00); the other is PJ-V,
furnace butt-welded with no RT (Ej = 0.61).

**PJ-I.** t = (230 × 6.625) ÷ (2 × (19,200 × 1.00 + 230 × 0.40)) = 1,523.75 ÷ 38,584 =
**0.03949 in (1.0030 mm)**.

**PJ-V.** t = (230 × 6.625) ÷ (2 × (19,200 × 0.61 + 230 × 0.40)) = 1,523.75 ÷ 23,608 =
**0.06454 in (1.6393 mm)**.

The PJ-V run needs roughly **63% more** metal for the identical pressure, diameter, and
allowable stress — a direct, arithmetic illustration of why quality-factor selection is not a
side detail but a load-bearing input to every Station 3 answer.

### Worked Example 2 — Increasing Ej through supplemental NDE (Practice Piping Circuit File geometry)

PPC-102's geometry: D = 3.500 in, P = 175 psig, S = 17,400 psi, Y = 0.40. As built, PPC-102 is
PJ-III, spot-radiographed (Ej = 0.87), giving the Worked Example 1 (Station 1) figure of
t = **0.02014 in**. Suppose the same joint were upgraded to full-length radiography — PJ-II,
Ej = 0.94 — through supplemental NDE.

**t\_required at the upgraded Ej.** t = (175 × 3.500) ÷ (2 × (17,400 × 0.94 + 175 × 0.40)) =
612.5 ÷ 32,872 = **0.01864 in (0.4735 mm)** — a smaller required thickness than the as-built
spot-RT figure, because the upgraded examination now supports more of the joint's own strength
credit.

### Worked Example 3 — Selecting Ec for a cast component (Practice Piping Circuit File)

XV-1084, the cast gate valve body on PPC-108: equivalent OD = 9.000 in (228.6 mm), P = 485 psig
(3,344.0 kPa), S = 13,600 psi (93.77 MPa), Y = 0.40. Its casting was supplementary spot-examined
by UT — Practice category PC-II, Ec = 0.92.

**t\_required, using Ec in place of Ej.** t = (485 × 9.000) ÷ (2 × (13,600 × 0.92 + 485 × 0.40))
= 4,365 ÷ 25,412 = **0.17177 in (4.3629 mm)** — matching the Practice Piping Circuit File
VALUES-INDEX exactly. Using the fully-radiographed PC-I basis (Ec = 1.00) instead would give t =
4,365 ÷ 27,588 = 0.15822 in; using the visual-only PC-III basis (Ec = 0.84) would give t = 4,365
÷ 23,236 = 0.18786 in — the same downward-with-more-examination pattern Ej shows.

### Station 2 Drill — Ej & Ec Selection

**Q13.** What two inputs does a fabrication-basis table use to select a weld-joint quality
factor, per this station?

A. The circuit's operating temperature alone
B. The product form's fabrication method and its radiographic examination level
C. The inspector's personal judgment alone
D. The circuit's overall diameter alone

**Q14.** PPC-105 is PJ-IV, no radiography of its longitudinal seam (Practice Piping Circuit
File). Per the Practice Weld-Joint Quality Factor Table, what Ej applies?

A. Ej = 1.00
B. Ej = 0.94
C. Ej = 0.77
D. Ej = 0.61

**Q15.** Per this station's teaching, what do the Practice categories (PJ-I through PJ-V)
represent [VERIFY the exact category boundaries against current code]?

A. The five allowed radiography levels, with no reference to how the product was fabricated
B. A fabrication/examination basis, not a fixed quality grade unrelated to how the joint was
   made
C. A running count of how many times a joint has been repaired
D. The pipe's four possible orientation classes on the drawing

**Q16.** Per the Practice Weld-Joint Quality Factor Table, how does increasing radiographic
coverage generally affect the resulting Ej value?

A. More RT coverage generally yields a higher Ej, up to 1.00
B. More radiographic coverage generally lowers Ej
C. Radiographic coverage has no relationship to Ej
D. Spot radiography reaches the maximum Ej value of 1.00, the same as full radiography

**Q17.** Two pipe runs share identical D, P, and S. One is PJ-I (Ej = 1.00); the other is PJ-V
(Ej = 0.61). Which requires more thickness, and why?

A. Both require identical thickness regardless of Ej
B. Thickness depends on the material's allowable stress value, with Ej playing no role
C. The PJ-I run requires more thickness
D. The PJ-V run requires more thickness, due to its lower Ej

**Q18.** Which circuit in the Practice Piping Circuit File carries the lowest Ej in the roster
(PJ-IV, Ej = 0.77)?

A. PPC-105 (Catalyst Slurry Transfer Line)
B. PPC-101 (Crude Charge Header)
C. PPC-103 (Diesel Transfer Line)
D. PPC-108 (Reactor Charge Heater Outlet)

**Q19.** XV-1084, the cast valve body on PPC-108, is a supplementary spot-examined casting
(Practice Piping Circuit File). Per the Practice Casting Quality Factor Table, what Ec applies?

A. Ec = 1.00
B. Ec = 0.84
C. Ec = 0.77
D. Ec = 0.92

**Q20.** PPC-102's spot-radiographed joint (PJ-III, Ej = 0.87, t\_required = 0.02014 in) is
upgraded to full-length radiography (PJ-II, Ej = 0.94) through supplemental NDE, with D = 3.500
in, P = 175 psig, S = 17,400 psi, and Y = 0.40 unchanged. What is the required thickness at the
upgraded Ej?

A. 0.02014 in
B. 0.01864 in
C. 0.01753 in
D. 0.94 in

**Q21.** XV-1084's cast body: D = 9.000 in, P = 485 psig, S = 13,600 psi, Ec = 0.92 (PC-II),
Y = 0.40 (Practice Piping Circuit File). What is the required thickness?

A. 0.15822 in
B. 0.18786 in
C. 0.17177 in
D. 0.18148 in

**Q22.** PPC-103 is PJ-II, full radiography (Ej = 0.94) (Practice Piping Circuit File). Which
other circuit in the roster shares that same Ej?

A. PPC-102
B. PPC-107
C. PPC-104
D. PPC-106

### Station 2 Answer key

**Q13: B** Fabrication method (or examination basis) and radiographic examination level are the
two selection inputs.
**Q14: C** PJ-IV, no radiography → Ej = 0.77 (Practice Piping Circuit File).
**Q15: B** The Practice categories describe a fabrication/examination basis, not an arbitrary
grade divorced from how the joint was made [VERIFY].
**Q16: A** More complete radiographic coverage generally yields a higher Ej, up to 1.00.
**Q17: D** t (PJ-I) = 0.03949 in vs. t (PJ-V) = 0.06454 in — the lower-Ej run needs roughly 63%
more metal.
**Q18: A** PPC-105 is PJ-IV, Ej = 0.77 (Practice Piping Circuit File).
**Q19: D** XV-1084 is PC-II, supplementary spot-examined → Ec = 0.92 (Practice Piping Circuit
File).
**Q20: B** t = (175 × 3.500) ÷ (2 × (17,400 × 0.94 + 175 × 0.40)) = 0.01864 in (0.4735 mm). Wrong paths: A = the original as-built spot-RT thickness was reported, with the upgrade not applied; C = Ej was mistakenly credited as if the joint were seamless (Ej = 1.00), over-crediting the upgrade; D = the Ej value itself was reported, mislabeled as a thickness.
**Q21: C** t = (485 × 9.000) ÷ (2 × (13,600 × 0.92 + 485 × 0.40)) = 0.17177 in (4.3629 mm). Wrong paths: A = the fully-radiographed PC-I basis (Ec = 1.00) was used instead of this casting's actual PC-II basis; B = the visual-only PC-III basis (Ec = 0.84) was used instead; D = the weld-joint Ej table's PJ-III value (0.87) was mistakenly substituted for the casting's own Ec.
**Q22: D** PPC-103 and PPC-106 are both PJ-II, Ej = 0.94 (Practice Piping Circuit File).

\newpage

## 12.3 Station 3 — Pipe Minimum Thickness & Corroded-Pipe MAWP

**what it is.** One formula family, run in two directions, covers every pressure-design-
thickness and MAWP problem this station drills: given a pressure, find the required thickness;
given a thickness, find the maximum allowable working pressure (MAWP). Both directions use the
**outside diameter, D**, throughout — never the inside diameter, never a radius:

> **t = PD ÷ (2(SEj + PY))** required thickness, given pressure
> **MAWP = 2SEjt ÷ (D − 2Yt)** maximum allowable working pressure, given thickness

where P = design (or corroded-condition) pressure, D = outside diameter, S = allowable stress,
Ej = weld-joint quality factor (Station 2) — or Ec for a cast component — Y = a temperature-
dependent coefficient stated in every problem, and t = thickness.

**corrosion allowance — when it gets added, and when it doesn't.** This station's formulas
always work with a bare required thickness, with no corrosion allowance folded in. Two
different questions call for CA in two different ways:

- **Setting a minimum new/as-built thickness** a fabricator must supply: **add** CA to the bare
  t\_required.
- **Checking a circuit's CURRENT actual thickness** against bare t\_required (this is exactly
  Station 1's RCA calculation): **do not add** CA — the current reading already reflects
  whatever CA has been consumed by service.

**corroded-pipe MAWP.** Running the MAWP formula with a **latest actual field reading** in place
of nominal thickness gives the circuit's present-day corroded MAWP — the maximum pressure the
CML as it stands today can still support, distinct from the nameplate MAWP computed at the
original nominal thickness.

**which condition governs.** A circuit's nameplate MAWP is reported at its ORIGINAL nominal
thickness, rounded down to the nearest 5 psig (25 kPa) as a conservative reporting convention.
A corroded-condition MAWP, computed at a later, thinner actual reading, is always the LOWER of
the two — thinner metal supports less pressure at the same D, S, and Ej.

**why it matters.** This formula family, run in both directions, is this book's single most
heavily tested calculation type — and the most common source of book-killer arithmetic errors
if a unit, a diameter definition, or a CA direction gets crossed.

**on the test.** Before touching a calculator: confirm which direction (t or MAWP), which unit
system, whether the diameter given is truly the outside diameter, and whether CA belongs in the
answer at all.

**memory hook.** **D is always OUTSIDE diameter. CA gets ADDED for a new/as-built minimum, never
added when checking current actual thickness. A thinner actual reading always gives a LOWER
MAWP than the nameplate.**

### Worked Example 1 — Full round trip: t\_required, the minimum-thickness check, MAWP, and CA-added minimum (Practice Piping Circuit File)

PPC-101 (Crude Charge Header): D = 8.625 in (219.075 mm), P = 275 psig (1,896.1 kPa), S =
18,900 psi (130.31 MPa), Ej = 1.00 (PJ-I), Y = 0.40, CA = 0.0625 in (1.588 mm), nominal
thickness = 0.322 in (8.1788 mm).

**t\_required.** t = (275 × 8.625) ÷ (2 × (18,900 × 1.00 + 275 × 0.40)) = 2,371.875 ÷ 38,020 =
**0.06238 in (1.5845 mm)**.

**minimum-thickness check.** nominal − CA = 0.322 − 0.0625 = 0.2595 in, comfortably ≥ 0.06238 in
— **passes**.

**MAWP at nominal thickness.** MAWP = (2 × 18,900 × 1.00 × 0.322) ÷ (8.625 − 2 × 0.40 × 0.322) =
12,171.6 ÷ 8.3674 = 1,454.65 psig — reported as the nameplate figure **1,450 psig (9,997.4
kPa)**, rounded down to the nearest 5 psig.

**minimum new/as-built thickness, CA added.** t\_min-new = 0.06238 + 0.0625 = **0.12488 in
(3.1720 mm)** — well below the circuit's actual 0.322 in nominal wall, confirming the as-built
plate carries its full stated margin.

### Worked Example 2 — Full round trip on a high-temperature, thick-wall circuit (Practice Piping Circuit File)

PPC-108 (Reactor Charge Heater Outlet): D = 6.625 in (168.275 mm), P = 485 psig (3,344.0 kPa),
S = 14,200 psi (97.91 MPa), Ej = 1.00 (PJ-I), Y = 0.40, nominal thickness = 0.432 in
(10.9728 mm).

**t\_required.** t = (485 × 6.625) ÷ (2 × (14,200 × 1.00 + 485 × 0.40)) = 3,213.125 ÷ 28,788 =
**0.11161 in (2.8349 mm)**.

**MAWP at nominal thickness.** MAWP = (2 × 14,200 × 1.00 × 0.432) ÷ (6.625 − 2 × 0.40 × 0.432) =
12,268.8 ÷ 6.2794 = 1,953.82 psig — nameplate **1,950 psig (13,444.8 kPa)**.

Despite carrying nearly double PPC-101's design pressure, PPC-108's much thicker nominal wall
(0.432 in vs. 0.322 in) and lower allowable stress at its much higher design temperature
together still clear the same style of check — a reminder that no single input alone predicts
the outcome; all of D, P, S, Ej, and Y interact.

### Worked Example 3 — Checking a CORRODED circuit's current actual thickness, no CA added (Practice Piping Circuit File)

PPC-107 (Cooling Water Loop Branch), CML-2, latest (2026) actual reading = 0.0790 in. D = 8.625
in, P = 90 psig, S = 15,800 psi, Ej = 0.87 (PJ-III), Y = 0.40.

**t\_required.** t = (90 × 8.625) ÷ (2 × (15,800 × 0.87 + 90 × 0.40)) = 776.25 ÷ 27,564 =
**0.02816 in**.

**checking the current actual reading — no CA added.** 0.0790 in (actual) ≥ 0.02816 in
(required) — **still passes**, with a shrinking margin of 0.05084 in.

**corroded-condition MAWP at the latest actual reading.** MAWP = (2 × 15,800 × 0.87 × 0.0790) ÷
(8.625 − 2 × 0.40 × 0.0790) = 2,171.868 ÷ 8.5618 = **253.67 psig (1,749.0 kPa)** — well below
this circuit's original nameplate MAWP of 475 psig, illustrating how sharply a corroded-
condition MAWP can fall from the nameplate figure once metal loss accumulates.

### Station 3 Drill — Pipe Minimum Thickness & Corroded MAWP

**Q23.** PPC-103's shell: D = 6.625 in, P = 230 psig, S = 19,200 psi, Ej = 0.94, Y = 0.40
(Practice Piping Circuit File). What is the required thickness?

A. 0.03949 in
B. 0.03845 in
C. 0.04200 in
D. 0.04467 in

**Q24.** PPC-106's shell: S = 18,500 psi, Ej = 0.94, t = 0.280 in, D = 6.625 in, Y = 0.40
(Practice Piping Circuit File). What is the nameplate MAWP?

A. 1,520 psig
B. 1,521.39 psig
C. 1,618.50 psig
D. 10,480.0 psig

**Q25.** A circuit: D = 8.625 in, P = 300 psig, S = 18,000 psi, Ej = 0.87, Y = 0.40, and a
stated corrosion allowance of 0.0625 in. What minimum new/as-built thickness must the
fabricator supply?

A. 0.14449 in
B. 0.08199 in
C. 0.01949 in
D. 0.0625 in

**Q26.** PPC-103's geometry: D = 6.625 in, P = 230 psig, S = 19,200 psi, Ej = 0.94, Y = 0.40,
required thickness 0.04200 in. A CML's latest actual reading is 0.205 in. Checking this current
reading directly against t\_required, with no corrosion allowance added, what margin remains?

A. 0.04200 in
B. 0.205 in
C. 0.1005 in
D. 0.16300 in

**Q27.** In the pipe minimum-thickness and MAWP formulas taught in this station, what does the
diameter, D, represent?

A. The pipe's inside diameter
B. The pipe's outside diameter
C. The pipe's mean-wall diameter
D. The pipe's corroded-condition diameter

**Q28.** PPC-101's CML-2 has thinned to its latest (2026) actual reading of 0.2020 in, with
S = 18,900 psi, Ej = 1.00, D = 8.625 in, Y = 0.40 (Practice Piping Circuit File). What is the
corroded-condition MAWP at this reading?

A. 1,450 psig
B. 1,454.65 psig
C. 6,220.4 psig
D. 902.19 psig

**Q29.** PPC-107's CML-2 has thinned to its latest (2026) actual reading of 0.0790 in, with
S = 15,800 psi, Ej = 0.87, D = 8.625 in, Y = 0.40 (Practice Piping Circuit File). What is the
corroded-condition MAWP at this reading?

A. 475 psig
B. 1,749.0 psig
C. 478.31 psig
D. 253.67 psig

**Q30.** PPC-105's shell: D = 4.500 in, P = 320 psig, S = 16,400 psi, Ej = 0.77, Y = 0.42
(Practice Piping Circuit File). What is the required thickness?

A. 0.05642 in
B. 0.04355 in
C. 0.04797 in
D. 1.4330 in

**Q31.** PPC-105's shell: S = 16,400 psi, Ej = 0.77, t = 0.337 in, D = 4.500 in, Y = 0.42
(Practice Piping Circuit File). What is the nameplate MAWP?

A. 2,018.36 psig
B. 2,015 psig
C. 2,621.25 psig
D. 13,892.9 psig

**Q32.** A circuit: D = 10.750 in, P = 400 psig, S = 20,000 psi, Ej = 0.94, Y = 0.40. What is
the required thickness?

A. 0.10665 in
B. 0.11436 in
C. 0.11340 in
D. 2.8803 in

**Q33.** A circuit: D = 12.750 in, S = 17,500 psi, Ej = 1.00, t = 0.375 in, Y = 0.40. What is
the MAWP?

A. 6,562.50 psig
B. 1,005.75 psig
C. 1,054.22 psig
D. 7,268.6 psig

**Q34.** A circuit's latest actual reading has thinned to t = 0.250 in, with D = 10.750 in,
S = 20,000 psi, Ej = 0.94, Y = 0.40. What is the corroded-condition MAWP?

A. 891.00 psig
B. 947.87 psig
C. 6,143.2 psig
D. 858.45 psig

**Q35.** Per this station, when should a corrosion allowance generally be ADDED to a computed
bare required thickness, and when should it NOT be added?

A. Add CA for a new/as-built minimum thickness; do not add CA when checking a current actual
   reading
B. Add CA to every problem's final answer, regardless of what the thickness represents
C. Subtract CA from the bare required thickness whenever the reading is from a corroded
   location
D. Add CA when converting between US customary and SI units, not when computing thickness

**Q36.** PPC-104's nominal thickness is 0.154 in, its stated corrosion allowance is 0.0400 in,
and its required thickness computes to 0.00462 in (Practice Piping Circuit File). Checking the
minimum-thickness requirement, by what margin does the as-built minimum (nominal minus CA)
exceed the bare required thickness?

A. 0.1140 in
B. 0.00462 in
C. 0.10938 in
D. 0.0400 in

**Q37.** An inspector computes PPC-101's required thickness (D = 8.625 in, P = 275 psig,
S = 18,900 psi, Ej = 1.00, Y = 0.40) but mistakenly uses this circuit's inside diameter,
7.981 in, in place of the outside diameter. Compared with the correct result of 0.06238 in,
what does this error produce?

A. A smaller result, 0.05773 in
B. A larger result, 0.06740 in
C. No change — the formula is insensitive to which diameter is used
D. A negative, physically meaningless result

### Station 3 Answer key

**Q23: C** t = (230 × 6.625) ÷ (2 × (19,200 × 0.94 + 230 × 0.40)) = 0.04200 in (1.0668 mm). Wrong paths: A = Ej was mistakenly left at 1.00 instead of this circuit's actual 0.94; B = the inside diameter (6.065 in) was used in place of the outside diameter; D = the pressure was mistakenly converted to psia (P + 14.7) before substitution.
**Q24: A** MAWP = (2 × 18,500 × 0.94 × 0.280) ÷ (6.625 − 2 × 0.40 × 0.280) = 1,521.39 psig, reported as nameplate 1,520 psig (10,480.0 kPa). Wrong paths: B = the raw unrounded figure was reported, without applying the round-down-to-nearest-5-psig convention; C = Ej was mistakenly left at 1.00 instead of this circuit's actual 0.94; D = the SI kPa result was reported but mislabeled as psig.
**Q25: A** t\_required = 0.08199 in; t\_min-new = 0.08199 + 0.0625 = 0.14449 in. Wrong paths: B = the bare required thickness was reported alone, with CA not added; C = CA was subtracted from t\_required instead of added; D = the corrosion allowance itself was reported, mislabeled as a minimum thickness.
**Q26: D** margin = 0.205 − 0.04200 = 0.16300 in, with no CA subtracted. Wrong paths: A = only the required thickness was reported, with no subtraction performed; B = only the actual reading was reported, with no subtraction performed; C = the corrosion allowance was incorrectly subtracted a second time from the margin.
**Q27: B** D is the outside diameter throughout, per the formula's own definition.
**Q28: D** MAWP = (2 × 18,900 × 1.00 × 0.2020) ÷ (8.625 − 2 × 0.40 × 0.2020) = 902.19 psig. Wrong paths: A = this is PPC-101's nameplate MAWP at nominal (new) thickness, not the corroded-condition figure at this CML's latest reading; B = the raw unrounded nameplate figure at nominal thickness was reported, not the corroded-condition figure; C = the SI kPa result was reported but mislabeled as psig.
**Q29: D** MAWP = (2 × 15,800 × 0.87 × 0.0790) ÷ (8.625 − 2 × 0.40 × 0.0790) = 253.67 psig. Wrong paths: A = this is PPC-107's nameplate MAWP at nominal (new) thickness, not the corroded-condition figure; B = the SI kPa result was reported but mislabeled as psig; C = the raw unrounded nameplate figure at nominal thickness was reported, not the corroded-condition figure.
**Q30: A** t = (320 × 4.500) ÷ (2 × (16,400 × 0.77 + 320 × 0.42)) = 0.05642 in (1.4330 mm). Wrong paths: B = Ej was mistakenly left at 1.00 instead of this circuit's actual 0.77; C = the inside diameter (3.826 in) was used in place of the outside diameter; D = the SI result (in mm) was reported but mislabeled as inches.
**Q31: B** MAWP = (2 × 16,400 × 0.77 × 0.337) ÷ (4.500 − 2 × 0.42 × 0.337) = 2,018.36 psig, reported as nameplate 2,015 psig. Wrong paths: A = the raw unrounded figure was reported, without applying the round-down convention; C = Ej was mistakenly left at 1.00 instead of this circuit's actual 0.77; D = the SI kPa result of the raw MAWP was reported but mislabeled as psig.
**Q32: C** t = (400 × 10.750) ÷ (2 × (20,000 × 0.94 + 400 × 0.40)) = 0.11340 in (2.8803 mm). Wrong paths: A = Ej was mistakenly left at 1.00 instead of the stated 0.94; B = the P×Y term was dropped from the denominator entirely; D = the SI result (in mm) was reported but mislabeled as inches.
**Q33: C** MAWP = (2 × 17,500 × 1.00 × 0.375) ÷ (12.750 − 2 × 0.40 × 0.375) = 1,054.22 psig. Wrong paths: A = S × Ej × t was computed on its own — the factor of 2 was dropped and the denominator never divided; B = the 2Yt term was mistakenly added to, instead of subtracted from, the denominator; D = the SI kPa result was reported but mislabeled as psig.
**Q34: A** MAWP = (2 × 20,000 × 0.94 × 0.250) ÷ (10.750 − 2 × 0.40 × 0.250) = 891.00 psig. Wrong paths: B = Ej was mistakenly left at 1.00 instead of the stated 0.94; C = the SI kPa result was reported but mislabeled as psig; D = the 2Yt term was mistakenly added to, instead of subtracted from, the denominator.
**Q35: A** Add CA for a new/as-built minimum; do not add CA when checking a current actual
reading.
**Q36: C** (0.154 − 0.0400) − 0.00462 = 0.10938 in. Wrong paths: A = the as-built minimum (nominal minus CA) was reported alone, with no comparison to the required thickness; B = only the required thickness was reported, with no comparison performed; D = only the corrosion allowance was reported, with no comparison performed.
**Q37: A** Using the smaller inside diameter (7.981 in) in place of the outside diameter (8.625
in) scales the result down proportionally to t = 7.981 × 275 ÷ (2 × (18,900 × 1.00 + 275 ×
0.40)) = 0.05773 in — a smaller, not larger, result.

\newpage

## 12.4 Station 4 — Hydrostatic & Pneumatic Test Pressure

**what it is.** A pressure test — hydrostatic (liquid) or pneumatic (gas) — confirms a piping
circuit's boundary holds at a pressure above its normal MAWP. The **test pressure** is not
simply "some multiple of MAWP" — it also corrects for the fact that a circuit is often tested at
a different temperature than its design temperature, where the material's allowable stress can
differ:

> **test pressure = multiplier × MAWP × (S\_test ÷ S\_design)**

where the **multiplier** is the standard code factor for the test type — commonly cited as
**1.5 for a hydrostatic test and 1.1 for a pneumatic test** [VERIFY the exact multiplier values
against current code; SME-PUNCHLIST row 28] — and **(S\_test ÷ S\_design)** is a stress-ratio
correction comparing the material's allowable stress at the temperature the test is actually run
at against its allowable stress at the circuit's design temperature. Both the multiplier and the
stress ratio are given directly in this station's stems; no code table lookup is required to
work these drills.

**hydrostatic vs. pneumatic precautions.** A pressure-test procedure generally specifies a
**minimum test temperature**, so the test is not run cold enough for the material to behave in a
brittle rather than ductile manner under the elevated test pressure — a concern that applies to
both test media but carries extra weight for a pneumatic test given how much more energy a
compressed gas stores at the same pressure [VERIFY row 28]. A test procedure also generally
calls for **overpressure protection** — a relief device or a pressure-limiting control on the
test pump — so an excursion cannot climb past the intended test pressure unchecked [VERIFY row
28].

**why it matters.** Skipping the stress-ratio correction and using the multiplier alone
understates the pressure a properly corrected test would call for whenever the material is
actually stronger at test temperature than at design temperature.

**on the test.** Confirm three things before multiplying: the multiplier value stated for that
test type (hydrostatic vs. pneumatic — do not swap them), the MAWP being tested from, and the
direction and size of the given stress ratio — then multiply all three together.

**memory hook.** **Test pressure is never just "MAWP times a number" — it's MAWP times the
correct-test-type multiplier times a temperature-correction ratio, every time a ratio is
given.**

### Worked Example 1 — Hydrostatic test, ratio above 1.0 (Practice Piping Circuit File)

PPC-101: nameplate MAWP = 275 psig (1,896.1 kPa) [design pressure, per this circuit's sheet], S
at design temperature = 18,900 psi, S at the 100 °F test temperature = 21,200 psi. Stress ratio
S\_test ÷ S\_design = 21,200 ÷ 18,900 = 1.12169.

**US customary.** test pressure = 1.5 × 275 × 1.12169 = **462.70 psig**.

**SI.** test pressure = 1.5 × 1,896.1 × 1.12169 = **3,190.2 kPa**.

### Worked Example 2 — Hydrostatic test, a much larger stress ratio (Practice Piping Circuit File)

PPC-108: design pressure = 485 psig (3,344.0 kPa), S at design temperature (725 °F) = 14,200
psi, S at the 100 °F test temperature = 19,600 psi. Stress ratio = 19,600 ÷ 14,200 = 1.38028.

**US customary.** test pressure = 1.5 × 485 × 1.38028 = **1,004.15 psig**.

**SI.** test pressure = 1.5 × 3,344.0 × 1.38028 = **6,923.4 kPa** — matching the psig result
converted directly (1,004.15 × 6.894757 = 6,923.4 kPa) to within ordinary rounding.

**why the multiplier alone would understate this.** Using 1.5 × 485 = 727.5 psig and skipping the
stress-ratio term ignores that this circuit's material is genuinely stronger at the 100 °F test
temperature than at its 725 °F design temperature — the ratio scales the result up to reflect
that real strength difference, not down.

### Worked Example 3 — Pneumatic test, ratio below 1.0

A different circuit's MAWP = 450 psig (3,102.6 kPa). At the actual pneumatic test temperature,
S\_test ÷ S\_design = 0.92. Using the pneumatic multiplier of 1.1:

**US customary.** test pressure = 1.1 × 450 × 0.92 = **455.4 psig**.

**SI.** test pressure = 1.1 × 3,102.6 × 0.92 = **3,141.9 kPa**.

A ratio below 1.0 still multiplies through exactly the same way — the formula does not care
whether the ratio pushes the result up or down. Because a pneumatic test stores far more energy
in the compressed test medium at a given pressure than a hydrostatic (liquid) test does, its
minimum-test-temperature and overpressure-protection precautions carry extra weight relative to
a hydrostatic test at the same pressure [VERIFY row 28].

### Station 4 Drill — Hydrostatic & Pneumatic Test Pressure

**Q38.** What does the stress-ratio term (S\_test ÷ S\_design) in the test-pressure formula
account for?

A. The stress difference between test temperature and design temperature
B. The circuit's corrosion allowance, unrelated to this particular formula
C. The weld-joint quality factor of the tested seam, folded into this formula's multiplier
D. A static-head contribution from the column of test fluid in the circuit

**Q39.** PPC-101's design pressure = 275 psig, S\_test ÷ S\_design = 1.12169, and the hydrostatic
multiplier = 1.5 (Practice Piping Circuit File). What is the test pressure?

A. 401.01 psig
B. 462.70 psig
C. 367.75 psig
D. 412.50 psig

**Q40.** PPC-108's design pressure = 485 psig, S\_test ÷ S\_design = 1.38028, and the hydrostatic
multiplier = 1.5 (Practice Piping Circuit File). What is the test pressure?

A. 1,004.15 psig
B. 870.27 psig
C. 527.07 psig
D. 727.50 psig

**Q41.** A circuit's MAWP = 300 psig, S\_test ÷ S\_design = 1.10526 (Stest = 21,000 psi,
Sdesign = 19,000 psi), and the pneumatic multiplier = 1.1. What is the test pressure?

A. 364.74 psig
B. 497.37 psig
C. 298.57 psig
D. 300.00 psig

**Q42.** A circuit's MAWP = 450 psig, S\_test ÷ S\_design = 0.94595 (Stest = 17,500 psi,
Sdesign = 18,500 psi), and the pneumatic multiplier = 1.1. What is the test pressure?

A. 638.51 psig
B. 450.00 psig
C. 468.24 psig
D. 523.29 psig

**Q43.** What precautions does this station describe for a pressure test in progress
[VERIFY row 28]?

A. No precautions are needed once a circuit has passed its original design review
B. Overpressure protection is satisfied by posting a warning sign near the test area
C. Precautions apply to pneumatic tests but not to hydrostatic tests
D. A minimum test temperature (against brittle behavior) and overpressure protection

**Q44.** A circuit's MAWP = 200 psig, the test is run exactly at design temperature so
S\_test ÷ S\_design = 1.00, and the hydrostatic multiplier = 1.5. What is the test pressure?

A. 200.0 psig
B. 300.0 psig
C. 260.0 psig
D. 330.0 psig

**Q45.** A circuit's MAWP = 340 psig, S\_test ÷ S\_design = 1.15169 (Stest = 20,500 psi,
Sdesign = 17,800 psi), and the hydrostatic multiplier = 1.5. What is the test pressure?

A. 587.36 psig
B. 430.73 psig
C. 442.83 psig
D. 340.00 psig

### Station 4 Answer key

**Q38: A** The stress ratio corrects for the allowable-stress difference between test
temperature and design temperature.
**Q39: B** test pressure = 1.5 × 275 × 1.12169 = 462.70 psig (3,190.2 kPa). Wrong paths: A = an incorrect multiplier of 1.3 was used instead of the stated 1.5; C = the stress ratio was inverted (S\_design ÷ S\_test) before multiplying; D = the stress-ratio term was omitted entirely (1.5 × 275 only).
**Q40: A** test pressure = 1.5 × 485 × 1.38028 = 1,004.15 psig. Wrong paths: B = an incorrect multiplier of 1.3 was used instead of the stated 1.5; C = the stress ratio was inverted before multiplying; D = the stress-ratio term was omitted entirely (1.5 × 485 only).
**Q41: A** test pressure = 1.1 × 300 × 1.10526 = 364.74 psig. Wrong paths: B = the hydrostatic multiplier (1.5) was mistakenly used on this pneumatic test instead of 1.1; C = the stress ratio was inverted before multiplying; D = the MAWP was reported alone, with neither the multiplier nor the ratio applied.
**Q42: C** test pressure = 1.1 × 450 × 0.94595 = 468.24 psig. Wrong paths: A = the hydrostatic multiplier (1.5) was mistakenly used on this pneumatic test instead of 1.1; B = the MAWP was reported alone, with neither the multiplier nor the ratio applied; D = the stress ratio was inverted before multiplying.
**Q43: D** A minimum test temperature and overpressure protection are the precautions this
station describes [VERIFY].
**Q44: B** test pressure = 1.5 × 200 × 1.00 = 300.0 psig. Wrong paths: A = the MAWP was reported alone, with no multiplier applied; C = an incorrect multiplier of 1.3 was used instead of the stated 1.5; D = an incorrect multiplier of 1.65 was used instead of the stated 1.5.
**Q45: A** test pressure = 1.5 × 340 × 1.15169 = 587.36 psig. Wrong paths: B = the pneumatic multiplier (1.1) was mistakenly used on this hydrostatic test instead of 1.5; C = the stress ratio was inverted before multiplying; D = the MAWP was reported alone, with neither the multiplier nor the ratio applied.
