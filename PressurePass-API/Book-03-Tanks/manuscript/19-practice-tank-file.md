<!-- drafting-notes
Appendix · The PressurePass Practice Tank File — the book's single original,
invented aboveground storage tank dataset. Built so every calculation-bench
station (Part 3, the 9 tank stations) that needs numbers has one single,
internally consistent source to draw from. This file carries ZERO practice
items (no MCQ budget) — it is a reference appendix only.

PLANT/TANK NAME WEB-CHECK: "Thornmoor Terminal & Storage" was checked against
live web search on 2026-07-30 (two queries: the full name paired with
"storage tanks"/"petroleum", and the single word "Thornmoor" paired with
"oil terminal facility company"). No real operating tank farm, terminal, or
storage-facility operator by this name was found in either search. Hits
returned unrelated general industry resources (Tank Storage Magazine,
TankTerminals.com, Wikipedia's "Oil terminal" and UK terminal list articles,
several named real UK/Alaska terminals — Flotta, Teesside, Tranmere, Eastham,
Kingsbury, Drift River — none sharing the name). "Thornmoor Terminal &
Storage" is a different fictional name from Book 1's "Calder Point
Processing Complex" and Book 2's "Kestrel Bend Refining & Terminal Complex,"
and is not modeled on any specific real site. (An earlier candidate name,
"Sable Reach Terminal," was rejected after web search because the bare word
"Sable" collides with a real, currently newsworthy operator, Sable Offshore
Corp. — a California oil producer — even though "Sable Reach" itself
returned no facility match; "Thornmoor" carries no such collision.)

COPYRIGHT: every tank tag, course number, elevation, nominal/measured
thickness, material label, allowable stress S, examination-category/joint-
efficiency E value, corrosion allowance, specific gravity, bottom-grid
reading, settlement elevation, roof/nozzle dimension, weld-leg value, and
MDMT/impact-test-basis temperature in this appendix is invented for this
book. Nothing here is copied or paraphrased from API 653, API 650, API RP
571/575/576/577/651/652, or ASME Section V/IX. In particular: the
"PT-A283C-style" and "PT-A573-70-style" labels below are used only as
flavor labels naming real, commonly known steel-plate designation families
(the same convention Books 1-2 used for "SA-516-70-style"/"A106-B-style");
no real API 650 allowable-stress table value tied to either designation is
reproduced anywhere in this file — every S value was chosen by the author
for arithmetic practice, never looked up in a code table. The "Practice
Shell-Course Examination Category" table (Section A.3) is this book's own
invented stand-in for API 650's real shell-joint-efficiency table; its
category count, category order, and E values (1.00 / 0.88 / 0.73) were
chosen independently of — and do not match — the real API 650 table's
values (which most editions state as 1.00 / 0.85 / 0.70). Nozzle/opening
sizes (24 in, 8 in) and the neck-wall-thickness figures borrowed from
ordinary published pipe dimensional data (NPS 8 Schedule 40 = 8.625 in OD /
0.322 in nominal wall, the same ASME B36.10M size standard Book 2 used) are
physical geometry, not a protected design-stress or rating table.

[VERIFY] tags are NOT used anywhere in this appendix. Per PP653-DRAFTING-
CONVENTIONS.md, the Practice Tank File is one of the book's three sources of
truth for numbers — drills against it cite THIS file's end-of-file
VALUES-INDEX comment, not a real-world fact, so every value here is ours by
construction and carries no real-world uncertainty.

ARITHMETIC VERIFICATION: every derived number in this file (shell course
required minimum thickness, per-course maximum fill height and the
whole-tank governing course, shell/bottom/roof corrosion rates at every
interval, long-term and short-term remaining life, the hot-tap margin
pass/fail check, nozzle weld-leg sizes, and the settlement least-squares
cosine-curve fit with its point-by-point residuals) was computed with a
standalone Python script (gen_tank_file.py) and is reproduced in the
VALUES-INDEX with its arithmetic shown. A second, independent Python script
(audit_tank_file.py) re-parsed the raw geometry/design-basis/thickness/
settlement tables straight out of this finished file and recomputed every
one of those same derived numbers from scratch, comparing its results
against the VALUES-INDEX; that audit is summarized in the Task 8 report.
Formulas used only to GENERATE these internally-consistent invented numbers
(never printed as code-book teaching content in this file — that is Part
3's job):
  existing-shell required minimum thickness: t_min = 2.6*D*G*H/(S*E)
    (H = design liquid height, in ft, above the BOTTOM of the course in
    question; this is the algebraic inverse of the maximum-fill-height
    relationship below, so the two stay internally consistent by
    construction)
  maximum fill height above a course's own base: H = S*E*t/(2.6*D*G)
  corrosion rate:  CR = (t_earlier - t_later)*1000/years, mil/yr
  remaining life:  RL = (t_latest - t_floor)*1000/CR, years
  nozzle weld-leg size (this practice's rule only): leg = 0.7 * (thinner of
    the two members joined), rounded UP to the nearest 1/16 in
  hot-tap practice margin rule (this practice's rule only): a location
    qualifies for hot tapping only if (t_latest - t_min) >= 0.1875 in
    (4.7625 mm)
  settlement cosine-curve fit (ordinary least-squares, generic curve-fitting
    math, not API 653 Annex B's own worked method): y(theta) = C + A*cos
    (theta) + B*sin(theta), C = mean(y), A = (2/n)*sum(y*cos(theta)),
    B = (2/n)*sum(y*sin(theta)); fitted amplitude R = sqrt(A^2+B^2);
    residual at each point = measured - fitted
These are generic engineering/statistics relationships (a rearranged
thin-wall pressure-vessel-family formula, elementary rate/interval algebra,
a generic fillet-weld sizing convention, and ordinary least-squares curve
fitting) — the same category of "facts/ideas, not protected expression"
Books 1-2 already used for their own calc-bench formulas; no API 650/653
surrounding text, note, or figure accompanies any of them here. D = nominal
shell diameter (constant for all 8 courses, the simplifying choice made for
this practice tank) throughout.

STATION COVERAGE MAP: see the "Station-Coverage Map" section below and the
VALUES-INDEX for the full cross-reference to Part 3's 9 calculation-bench
stations.

Structural headings in this appendix use "## Part A ...", "### A.n ...", and
plain sub-headers, never the "**Qn.**" stem pattern or the "**n. **"
flashcard pattern, so this file cannot be miscounted by the item-counting
regexes `^\*\*Q[0-9]+\.` or `^\*\*[0-9]+\.\s` and carries zero of the book's
685 practice items.

Comment block stripped at build.
-->

\newpage

# Appendix · The PressurePass Practice Tank File

## Part A — Thornmoor Terminal & Storage, Tank TK-4402

### A.0 What This Part Is — and Is Not

> **Teaching fiction — read this before using a single number below.** Every
> tank tag, course number, elevation, thickness reading, material label,
> allowable stress, examination-category/joint-efficiency value, corrosion
> allowance, specific gravity, bottom-grid reading, settlement elevation,
> roof/nozzle dimension, and MDMT figure in this appendix was **invented for
> this book**. Thornmoor Terminal & Storage does not exist; it resembles no
> real tank farm, products terminal, or storage-facility operator, operating
> or retired. This appendix is **not** an excerpt, summary, or paraphrase of
> any API or ASME publication, any real inspection report, or any real
> tank's design or thickness-survey data. Every number here was chosen by
> the author for arithmetic practice — clean corrosion-rate math, a
> believable settlement profile, a workable hot-tap contrast — never as
> design guidance. **Do not use any value in this appendix to evaluate,
> design, rerate, or make a fitness decision about a real aboveground
> storage tank.** If a number below happens to resemble a real-world
> figure, that is coincidence, not sourcing.

This part exists for one reason: Part 3's nine calculation-bench stations
and the data/records drills scattered through this book need tank numbers
to compute against, and those numbers must be **stated once, correctly, and
consistently** so a reader can trust every worked example and every drill
key that cites them. Rather than inventing a fresh, disconnected set of
numbers every time a station needs a worked example, this book invents one
small fictional tank — TK-4402 at Thornmoor Terminal & Storage — and gives
it a complete eight-course shell, a bottom-plate thickness grid, a
settlement survey, a roof, and three shell/roof nozzles, each with dated
thickness history. Any drill in this book tagged **(Practice Tank File)**
draws its numbers from this appendix; the `VALUES-INDEX` comment at the end
of this file is the single source of truth those drills must match.

**memory hook.** **TK-4402 is not a real tank — it is this book's shared
answer key for every tank calculation drill that needs a starting number.**

---

### A.1 The Tank — TK-4402

TK-4402 is a fictional, mid-size fixed-cone-roof aboveground storage tank
invented for this book, built in 2016 and holding a mid-distillate product
(a diesel-range material) at a design specific gravity of **G = 0.87**. It
sits in Thornmoor Terminal & Storage's finished-products tank farm. The
tank was sized and instrumented so its data supports every one of Part 3's
nine calculation-bench stations: a tapered eight-course shell (thickest at
the bottom, thinnest at the top, exactly as hydrostatic head demands) for
existing-shell-minimum-thickness and maximum-fill-height practice; a
nine-point bottom-plate thickness grid, including one accelerating
sump-area location, for corrosion-averaging and remaining-life practice; an
eight-point settlement survey (one point carrying a deliberate localized
anomaly) for cosine-curve and edge-settlement practice; a roof plate and
three shell/roof nozzles for weld-size practice; and a stated hot-tap margin
rule and impact-test-basis pair for the two remaining stations.

| Tank identity | Value |
|---|---|
| Tag | TK-4402 |
| Facility | Thornmoor Terminal & Storage |
| Service | Mid-distillate product (diesel-range), G = 0.87 |
| Roof type | Fixed cone roof |
| Year built | 2016 |
| Nominal shell diameter, D | 75.00 ft (22.8600 m) — constant, all 8 courses |
| Shell height (8 courses x 6 ft) | 48.00 ft (14.6304 m) |
| Design/operating liquid level, H-design | 46.00 ft (14.0208 m) |
| Approx. shell circumference (pi x D) | 235.6 ft (71.8 m) |

**how the courses are numbered.** Course 1 is the bottom course (the
greatest hydrostatic head, and this practice tank's thickest, best-inspected
plate); course 8 is the top course, immediately below the roof. All eight
courses share the same 75.00 ft nominal diameter — the simplifying choice
made for this practice tank, so every course's fill-height and
minimum-thickness math uses the same D.

\newpage

### A.2 The PressurePass Practice Shell-Course Examination Category Table

**what it is.** Part 3 Station 2 teaches that a shell course's
pressure-design-thickness and maximum-fill-height calculations need a
joint-efficiency value, **E**, selected by how thoroughly the course's
vertical weld seams were examined at construction — with the real values
coming from an API 650 table this book does not reproduce. The table below
is this book's own **invented stand-in**, built only so this tank's course
sheets have a labeled, citable E to select. It is **not** API 650's real
shell-joint-efficiency table, and its category count, category order, and
values were chosen independently of that table; do not carry any value
below onto a real exam or a real tank.

**Practice Shell-Course Examination Category Table**

| Practice category | Examination basis (this table only) | E |
|---|---|---|
| PSC-I | Full radiographic examination of the vertical seam | 1.00 |
| PSC-II | Spot radiographic examination of the vertical seam | 0.88 |
| PSC-III | No radiographic examination of the vertical seam | 0.73 |

**how to read this table.** Section A.3 states which Practice category
applies to each of TK-4402's eight courses and cites the resulting E
directly. The tank's lower, higher-stress courses (1-2) carry the best
examination category; its upper, lower-stress courses (6-8) carry the
lightest — the same shape a real inspector would expect, built from
invented numbers.

---

### A.3 Shell Course Data

**Shell Course Geometry**

| Course | Elevation, ft (m) | Nominal thickness t-nom, in (mm) |
|---|---|---|
| 1 (bottom) | 0-6 (0.00-1.83) | 0.5000 (12.700) |
| 2 | 6-12 (1.83-3.66) | 0.4380 (11.125) |
| 3 | 12-18 (3.66-5.49) | 0.3750 (9.525) |
| 4 | 18-24 (5.49-7.32) | 0.3440 (8.738) |
| 5 | 24-30 (7.32-9.14) | 0.3130 (7.950) |
| 6 | 30-36 (9.14-10.97) | 0.2810 (7.137) |
| 7 | 36-42 (10.97-12.80) | 0.2500 (6.350) |
| 8 (top) | 42-48 (12.80-14.63) | 0.2500 (6.350) |

**Shell Course Design Basis**

| Course | Material | Allowable stress S, psi (MPa) | Exam. category (E) | Corrosion allowance CA, in (mm) |
|---|---|---|---|---|
| 1 | PT-A283C-style CS | 21,600 (148.9) | PSC-I (1.00) | 0.0625 (1.588) |
| 2 | PT-A283C-style CS | 21,600 (148.9) | PSC-I (1.00) | 0.0625 (1.588) |
| 3 | PT-A283C-style CS | 21,600 (148.9) | PSC-II (0.88) | 0.0625 (1.588) |
| 4 | PT-A283C-style CS | 21,600 (148.9) | PSC-II (0.88) | 0.0625 (1.588) |
| 5 | PT-A573-70-style CS | 23,300 (160.7) | PSC-II (0.88) | 0.0625 (1.588) |
| 6 | PT-A573-70-style CS | 23,300 (160.7) | PSC-III (0.73) | 0.0625 (1.588) |
| 7 | PT-A573-70-style CS | 23,300 (160.7) | PSC-III (0.73) | 0.0625 (1.588) |
| 8 | PT-A573-70-style CS | 23,300 (160.7) | PSC-III (0.73) | 0.0625 (1.588) |

**Shell Course Thickness History — dual units, in (mm)**

| Course | 2016 baseline | 2021 | 2026 (latest) |
|---|---|---|---|
| 1 | 0.5000 (12.700) | 0.4800 (12.192) | 0.4500 (11.430) |
| 2 | 0.4380 (11.125) | 0.4280 (10.871) | 0.4180 (10.617) |
| 3 | 0.3750 (9.525) | 0.3675 (9.335) | 0.3600 (9.144) |
| 4 | 0.3440 (8.738) | 0.3390 (8.611) | 0.3340 (8.484) |
| 5 | 0.3130 (7.950) | 0.3010 (7.645) | 0.2810 (7.137) |
| 6 | 0.2810 (7.137) | 0.2760 (7.010) | 0.2710 (6.883) |
| 7 | 0.2500 (6.350) | 0.2460 (6.248) | 0.2420 (6.147) |
| 8 | 0.2500 (6.350) | 0.2470 (6.274) | 0.2440 (6.198) |

**what each course is watching for.** Course 1 (bottom, near the product/
water interface where sediment and free water tend to settle) and course 5
(the mid-shell course nearest this tank's normal vapor-liquid interface, the
classic vapor-space corrosion band) are this appendix's two
**accelerating-rate** courses — their 2021-2026 loss outpaces their
2016-2021 loss, exactly the pattern Part 3 Station 1 teaches you to catch.
Courses 2, 3, 4, 6, 7, and 8 hold a clean, constant rate at every interval —
this appendix's baseline contrast.

\newpage

### A.4 Bottom Plate — MRT Thickness Grid

**Service.** TK-4402's bottom is a nine-point survey grid: one center point
(C) plus eight points at the eight compass bearings, each read at
approximately half the tank's radius from center. All nine points share the
same 0.2500 in (6.3500 mm) as-built nominal thickness. Point **S** sits
nearest the tank's low-point sump and water-draw connection — this
appendix's bottom-corrosion anchor, included so a genuine
accelerating-pitting bottom location contrasts with eight ordinary,
steady-rate points.

**Bottom Plate Thickness History — dual units, in (mm)**

| Grid point | 2016 baseline | 2021 | 2026 (latest) |
|---|---|---|---|
| C (center) | 0.2500 (6.350) | 0.2460 (6.248) | 0.2420 (6.147) |
| N | 0.2500 (6.350) | 0.2465 (6.261) | 0.2430 (6.172) |
| NE | 0.2500 (6.350) | 0.2450 (6.223) | 0.2400 (6.096) |
| E | 0.2500 (6.350) | 0.2455 (6.236) | 0.2410 (6.121) |
| SE | 0.2500 (6.350) | 0.2445 (6.210) | 0.2390 (6.071) |
| S (sump/water-draw) | 0.2500 (6.350) | 0.2280 (5.791) | 0.1920 (4.877) |
| SW | 0.2500 (6.350) | 0.2460 (6.248) | 0.2420 (6.147) |
| W | 0.2500 (6.350) | 0.2470 (6.274) | 0.2440 (6.198) |
| NW | 0.2500 (6.350) | 0.2440 (6.198) | 0.2380 (6.045) |

**Bottom-plate practice minimum thickness (this file's stated floor, not a
derived value).** For every remaining-life drill against this grid, use a
practice minimum acceptable bottom thickness of **0.1000 in (2.540 mm)** —
a value stated directly for this practice tank, not derived from any
API 653 bottom-evaluation method.

\newpage

### A.5 Roof

**Roof plate CML RC-1.** TK-4402's fixed cone roof carries one tracked
condition-monitoring location, RC-1, near a roof-vent penetration where
condensation drip is heaviest.

| Roof plate | US customary | SI |
|---|---|---|
| Nominal thickness, t-nom | 0.1875 in | 4.7625 mm |
| Corrosion allowance, CA | 0.0313 in | 0.7950 mm |
| Practice minimum acceptable thickness | 0.0900 in | 2.2860 mm |

**Roof Plate CML RC-1 Thickness History — dual units, in (mm)**

| CML | 2016 baseline | 2021 | 2026 (latest) |
|---|---|---|---|
| RC-1 | 0.1875 (4.7625) | 0.1795 (4.5593) | 0.1715 (4.3561) |

### A.6 Nozzles / Openings

**Service.** Three openings anchor Part 3 Station 4's weld-leg-sizing
practice: a shell manway on the bottom course, a shell fill nozzle on the
second course, and a roof vent nozzle.

| Tag | Description | Location | Opening size, in (mm) | Neck nominal thickness, in (mm) |
|---|---|---|---|---|
| MW-1 | Shell manway | Course 1, bearing 0 deg | 24.000 (609.600) | 0.3750 (9.525) |
| FN-1 | Shell fill nozzle | Course 2, bearing 90 deg | 8.625 (219.075) | 0.3220 (8.179) |
| RV-1 | Roof vent nozzle | Roof, center region | 8.625 (219.075) | 0.2500 (6.350) |

**how weld-leg sizing uses these numbers.** This appendix's practice rule
(stated in the VALUES-INDEX, not a copied API 650/653 rule) sizes each
nozzle's attachment fillet weld off the THINNER of the nozzle neck and the
shell or roof plate it lands on, using each member's **current (2026)**
measured thickness — the as-found metal a weld made today must actually be
sized against, not the original nominal.

\newpage

### A.7 Settlement Survey

**Service.** Eight points, spaced at 45-degree bearings around TK-4402's
shell, each read as a differential elevation relative to a fixed as-built
benchmark (negative = settled downward). Point 3 (90 deg) sits adjacent to
a known local foundation soft spot near the shell-to-bottom weld — this
appendix's deliberate **out-of-plane/edge-settlement anomaly**, included so
a cosine-curve (rigid-tilt) fit and a localized-deviation check produce
genuinely different answers, the same contrast Part 3 Station 6 teaches.

**Settlement Survey Points — differential elevation, in (mm)**

| Point | Bearing, deg | Elevation reading, in (mm) |
|---|---|---|
| 1 | 0 | -0.0100 (-0.2540) |
| 2 | 45 | -0.1000 (-2.5400) |
| 3 | 90 | -0.5200 (-13.2080) |
| 4 | 135 | -0.3700 (-9.3980) |
| 5 | 180 | -0.3900 (-9.9060) |
| 6 | 225 | -0.3000 (-7.6200) |
| 7 | 270 | -0.1500 (-3.8100) |
| 8 | 315 | -0.0300 (-0.7620) |

**how many points this survey used (Station 7).** Eight points were
surveyed on TK-4402, spaced evenly at 45-degree bearings around its 235.6 ft
(71.8 m) shell circumference — stated here as a given, as-surveyed fact.
Whether eight points is an adequate count for a tank this size is Part 3
Station 7's own teaching question, worked with its own original method; this
appendix supplies only the as-surveyed data, not that judgment.

\newpage

### A.8 Impact-Test Exemption Data

| Material group | Governing course (thickest) | Stamped/design MDMT | On-file impact-test basis |
|---|---|---|---|
| PT-A283C-style (courses 1-4) | Course 1, 0.5000 in (12.700 mm) | 10 F (-12.2 C) | -5 F (-20.6 C) |
| PT-A573-70-style (courses 5-8) | Course 5, 0.3130 in (7.950 mm) | 0 F (-17.8 C) | -15 F (-26.1 C) |

### A.9 Shell Course Roster — Quick Index

| Course | Material | S, psi | E (category) | Notes |
|---|---|---|---|---|
| 1 | PT-A283C-style | 21,600 | 1.00 (PSC-I) | Bottom; accelerating corrosion; MW-1 manway; impact-exemption governing (Mat. A) |
| 2 | PT-A283C-style | 21,600 | 1.00 (PSC-I) | Clean, constant rate; FN-1 fill nozzle |
| 3 | PT-A283C-style | 21,600 | 0.88 (PSC-II) | Clean, constant rate; whole-tank fill-height governing course |
| 4 | PT-A283C-style | 21,600 | 0.88 (PSC-II) | Clean, constant rate |
| 5 | PT-A573-70-style | 23,300 | 0.88 (PSC-II) | Vapor-space course; accelerating corrosion; impact-exemption governing (Mat. B) |
| 6 | PT-A573-70-style | 23,300 | 0.73 (PSC-III) | Clean, constant rate |
| 7 | PT-A573-70-style | 23,300 | 0.73 (PSC-III) | Clean, constant rate |
| 8 | PT-A573-70-style | 23,300 | 0.73 (PSC-III) | Top; clean, constant rate; only course passing the hot-tap margin rule |

---

## Station-Coverage Map

Which part of this appendix primarily anchors each of Part 3's nine
calculation-bench stations (full cross-reference and arithmetic in the
VALUES-INDEX below):

- **Station 1 (metal loss / corrosion averaging / corrosion rate /
  remaining life / remaining CA / inspection interval).** Shell courses 1
  and 5 (accelerating), courses 2-4/6-8 (clean baseline contrast), the
  bottom-grid point S (this appendix's shortest-remaining-life anchor, a
  sump/water-draw location), and roof CML RC-1 are the primary vessels for
  this station.
- **Station 2 (joint efficiency E).** The Practice Shell-Course Examination
  Category Table (Section A.2); all three categories are used across the
  eight courses (PSC-I on 1-2, PSC-II on 3-5, PSC-III on 6-8).
- **Station 3 (maximum fill height, H = S.E.t/(2.6.D.G)).** Every course's
  2026 actual thickness, this tank's D and G; Course 3 is this appendix's
  whole-tank-governing-course anchor (see VALUES-INDEX).
- **Station 4 (weld sizes for shell & roof openings).** Nozzles MW-1, FN-1,
  and RV-1 (Section A.6), each pairing a neck thickness against its landing
  course's or the roof's current thickness.
- **Station 5 (hot tapping).** The hot-tap practice margin rule applied to
  all eight courses' t_min-vs-actual margin (Section A.3 data); course 8 is
  this appendix's sole PASS, courses 1-7 are FAILs of varying margin (see
  VALUES-INDEX).
- **Station 6 (settlement evaluation — cosine curve + edge settlement).**
  The eight-point settlement survey (Section A.7); Point 3 (90 deg) is this
  appendix's out-of-plane/edge-settlement anchor.
- **Station 7 (number of settlement measurement points).** The stated
  as-surveyed count (eight points at 45-degree spacing) and shell
  circumference (Section A.7).
- **Station 8 (impact-test exemption).** The two material groups' stamped
  MDMT and on-file impact-test basis (Section A.8).
- **Station 9 (existing tank shell minimum thickness).** Every course's
  geometry, material, S, E, and design liquid level (Section A.1 and A.3);
  the full t_min-per-course table is in the VALUES-INDEX.

\newpage

<!-- VALUES-INDEX
Thornmoor Terminal & Storage, Tank TK-4402 -- Practice Tank File -- canonical
values and derived arithmetic for every course, grid point, nozzle, and
survey point in this appendix. Every "(Practice Tank File)" drill in this
book (Part 3 calculation-bench worked examples and drill keys, and any
future sim-exam item) must match these exact figures; do not invent new
Practice Tank File values elsewhere. All arithmetic below was run through a
standalone Python script (gen_tank_file.py; see the Task 8 report for full
output) and independently re-derived from this file's own raw tables by a
second audit script (audit_tank_file.py). Conversions used throughout:
1 in = 25.4 mm; 1 ft = 0.3048 m; 1 psi = 0.00689476 MPa; deg C = (deg F -
32) * 5/9.

Formulas used only to derive these numbers (never taught as code content in
this file):
  existing-shell required minimum thickness:  t_min = 2.6*D*G*H/(S*E)
    (D in ft, H in ft = design liquid height above the course's own base,
    S in psi, result in inches)
  maximum fill height above a course's own base:  H = S*E*t/(2.6*D*G)
  corrosion rate:  CR = (t_earlier - t_later)*1000/years, mil/yr
  remaining life:  RL = (t_latest - t_floor)*1000/CR, years
  nozzle weld-leg size (practice rule):  leg = 0.7*(thinner member),
    rounded UP to the nearest 1/16 in
  hot-tap practice margin rule:  PASS if (t_latest - t_min) >= 0.1875 in
    (4.7625 mm), else FAIL
  settlement cosine fit (ordinary least squares over the 8 points):
    C = mean(y); A = (2/n)*sum(y*cos(theta)); B = (2/n)*sum(y*sin(theta));
    fitted y(theta) = C + A*cos(theta) + B*sin(theta); R = sqrt(A^2+B^2);
    residual = measured - fitted

practice_shell_course_examination_category_table (E):
  PSC-I   (Full RT):   E = 1.00
  PSC-II  (Spot RT):   E = 0.88
  PSC-III (No RT):     E = 0.73
  NOTE: PressurePass-original practice table, not API 650's real shell
  joint-efficiency table.

TANK GEOMETRY: D = 75.00 ft (22.8600 m), constant all 8 courses. Shell
height = 48.00 ft (14.6304 m). Design/operating liquid level H-design =
46.00 ft (14.0208 m). G = 0.87. Course height = 6.00 ft (1.8288 m) each.
Course bottom elevations (ft): C1=0, C2=6, C3=12, C4=18, C5=24, C6=30,
C7=36, C8=42. Liquid height above each course's own base at H-design=46 ft:
C1=46, C2=40, C3=34, C4=28, C5=22, C6=16, C7=10, C8=4 (ft).

===============================================================================
SHELL COURSE 1 -- bottom, PT-A283C-style, S=21,600 psi, E=1.00 (PSC-I)
===============================================================================
inputs: D=75.00 ft; H above base=46.00 ft; S=21,600 psi (148.9 MPa); E=1.00; t_nom=0.5000 in (12.700 mm); CA=0.0625 in (1.588 mm);
  readings 2016=0.5000, 2021=0.4800, 2026=0.4500 (in).
t_min = 2.6*75.00*0.87*46.00/(21,600*1.00) = 7,803.90/21,600 = 0.36129 in (9.1768 mm)
rate 2016-2021 = (0.5000-0.4800)*1000/5 = 4.000 mil/yr
rate 2021-2026 = (0.4800-0.4500)*1000/5 = 6.000 mil/yr
-> ACCELERATING (4.000 -> 6.000 mil/yr; bottom)
long-term avg (2016-2026, 10 yr) = (0.5000-0.4500)*1000/10 = 5.000 mil/yr
remaining life (long-term avg) = (0.4500-0.36129)*1000/5.000 = 17.74 yr
remaining life (short-term, most recent 6.000 mil/yr) = (0.4500-0.36129)*1000/6.000 = 14.78 yr
margin (t_2026 - t_min) = 0.4500-0.36129 = 0.08871 in (2.2532 mm)
-> HOT-TAP PRACTICE RULE: 0.08871 < 0.1875 -> FAIL
H_max above course-1 base = 21,600*1.00*0.4500/(2.6*75.00*0.87) = 9,720.000/169.65 = 57.294 ft (17.463 m)
absolute max-fill elevation via this course = 0+57.294 = 57.294 ft (17.463 m)

===============================================================================
SHELL COURSE 2 -- PT-A283C-style, S=21,600 psi, E=1.00 (PSC-I)
===============================================================================
inputs: D=75.00 ft; H above base=40.00 ft; S=21,600 psi (148.9 MPa); E=1.00; t_nom=0.4380 in (11.125 mm); CA=0.0625 in (1.588 mm);
  readings 2016=0.4380, 2021=0.4280, 2026=0.4180 (in).
t_min = 2.6*75.00*0.87*40.00/(21,600*1.00) = 6,786.00/21,600 = 0.31417 in (7.9798 mm)
rate 2016-2021 = (0.4380-0.4280)*1000/5 = 2.000 mil/yr
rate 2021-2026 = (0.4280-0.4180)*1000/5 = 2.000 mil/yr
-> CLEAN 2.000 mil/yr at every interval
remaining life = (0.4180-0.31417)*1000/2.000 = 51.92 yr
margin (t_2026 - t_min) = 0.4180-0.31417 = 0.10383 in (2.6374 mm)
-> HOT-TAP PRACTICE RULE: 0.10383 < 0.1875 -> FAIL
H_max above course-2 base = 21,600*1.00*0.4180/(2.6*75.00*0.87) = 9,028.800/169.65 = 53.220 ft (16.222 m)
absolute max-fill elevation via this course = 6+53.220 = 59.220 ft (18.050 m)

===============================================================================
SHELL COURSE 3 -- PT-A283C-style, S=21,600 psi, E=0.88 (PSC-II)
===============================================================================
inputs: D=75.00 ft; H above base=34.00 ft; S=21,600 psi (148.9 MPa); E=0.88; t_nom=0.3750 in (9.525 mm); CA=0.0625 in (1.588 mm);
  readings 2016=0.3750, 2021=0.3675, 2026=0.3600 (in).
t_min = 2.6*75.00*0.87*34.00/(21,600*0.88) = 5,768.10/19,008 = 0.30346 in (7.7078 mm)
rate 2016-2021 = (0.3750-0.3675)*1000/5 = 1.500 mil/yr
rate 2021-2026 = (0.3675-0.3600)*1000/5 = 1.500 mil/yr
-> CLEAN 1.500 mil/yr at every interval
remaining life = (0.3600-0.30346)*1000/1.500 = 37.70 yr
margin (t_2026 - t_min) = 0.3600-0.30346 = 0.05654 in (1.4362 mm)
-> HOT-TAP PRACTICE RULE: 0.05654 < 0.1875 -> FAIL
H_max above course-3 base = 21,600*0.88*0.3600/(2.6*75.00*0.87) = 6,842.880/169.65 = 40.335 ft (12.294 m)
absolute max-fill elevation via this course = 12+40.335 = 52.335 ft (15.952 m)

===============================================================================
SHELL COURSE 4 -- PT-A283C-style, S=21,600 psi, E=0.88 (PSC-II)
===============================================================================
inputs: D=75.00 ft; H above base=28.00 ft; S=21,600 psi (148.9 MPa); E=0.88; t_nom=0.3440 in (8.738 mm); CA=0.0625 in (1.588 mm);
  readings 2016=0.3440, 2021=0.3390, 2026=0.3340 (in).
t_min = 2.6*75.00*0.87*28.00/(21,600*0.88) = 4,750.20/19,008 = 0.24991 in (6.3476 mm)
rate 2016-2021 = (0.3440-0.3390)*1000/5 = 1.000 mil/yr
rate 2021-2026 = (0.3390-0.3340)*1000/5 = 1.000 mil/yr
-> CLEAN 1.000 mil/yr at every interval
remaining life = (0.3340-0.24991)*1000/1.000 = 84.09 yr
margin (t_2026 - t_min) = 0.3340-0.24991 = 0.08409 in (2.1360 mm)
-> HOT-TAP PRACTICE RULE: 0.08409 < 0.1875 -> FAIL
H_max above course-4 base = 21,600*0.88*0.3340/(2.6*75.00*0.87) = 6,348.672/169.65 = 37.422 ft (11.406 m)
absolute max-fill elevation via this course = 18+37.422 = 55.422 ft (16.893 m)

===============================================================================
SHELL COURSE 5 -- vapor-space course, PT-A573-70-style, S=23,300 psi, E=0.88 (PSC-II)
===============================================================================
inputs: D=75.00 ft; H above base=22.00 ft; S=23,300 psi (160.6 MPa); E=0.88; t_nom=0.3130 in (7.950 mm); CA=0.0625 in (1.588 mm);
  readings 2016=0.3130, 2021=0.3010, 2026=0.2810 (in).
t_min = 2.6*75.00*0.87*22.00/(23,300*0.88) = 3,732.30/20,504 = 0.18203 in (4.6235 mm)
rate 2016-2021 = (0.3130-0.3010)*1000/5 = 2.400 mil/yr
rate 2021-2026 = (0.3010-0.2810)*1000/5 = 4.000 mil/yr
-> ACCELERATING (2.400 -> 4.000 mil/yr; vapor-space course)
long-term avg (2016-2026, 10 yr) = (0.3130-0.2810)*1000/10 = 3.200 mil/yr
remaining life (long-term avg) = (0.2810-0.18203)*1000/3.200 = 30.93 yr
remaining life (short-term, most recent 4.000 mil/yr) = (0.2810-0.18203)*1000/4.000 = 24.74 yr
margin (t_2026 - t_min) = 0.2810-0.18203 = 0.09897 in (2.5139 mm)
-> HOT-TAP PRACTICE RULE: 0.09897 < 0.1875 -> FAIL
H_max above course-5 base = 23,300*0.88*0.2810/(2.6*75.00*0.87) = 5,761.624/169.65 = 33.962 ft (10.352 m)
absolute max-fill elevation via this course = 24+33.962 = 57.962 ft (17.667 m)

===============================================================================
SHELL COURSE 6 -- PT-A573-70-style, S=23,300 psi, E=0.73 (PSC-III)
===============================================================================
inputs: D=75.00 ft; H above base=16.00 ft; S=23,300 psi (160.6 MPa); E=0.73; t_nom=0.2810 in (7.137 mm); CA=0.0625 in (1.588 mm);
  readings 2016=0.2810, 2021=0.2760, 2026=0.2710 (in).
t_min = 2.6*75.00*0.87*16.00/(23,300*0.73) = 2,714.40/17,009 = 0.15959 in (4.0535 mm)
rate 2016-2021 = (0.2810-0.2760)*1000/5 = 1.000 mil/yr
rate 2021-2026 = (0.2760-0.2710)*1000/5 = 1.000 mil/yr
-> CLEAN 1.000 mil/yr at every interval
remaining life = (0.2710-0.15959)*1000/1.000 = 111.41 yr
margin (t_2026 - t_min) = 0.2710-0.15959 = 0.11141 in (2.8299 mm)
-> HOT-TAP PRACTICE RULE: 0.11141 < 0.1875 -> FAIL
H_max above course-6 base = 23,300*0.73*0.2710/(2.6*75.00*0.87) = 4,609.439/169.65 = 27.170 ft (8.282 m)
absolute max-fill elevation via this course = 30+27.170 = 57.170 ft (17.426 m)

===============================================================================
SHELL COURSE 7 -- PT-A573-70-style, S=23,300 psi, E=0.73 (PSC-III)
===============================================================================
inputs: D=75.00 ft; H above base=10.00 ft; S=23,300 psi (160.6 MPa); E=0.73; t_nom=0.2500 in (6.350 mm); CA=0.0625 in (1.588 mm);
  readings 2016=0.2500, 2021=0.2460, 2026=0.2420 (in).
t_min = 2.6*75.00*0.87*10.00/(23,300*0.73) = 1,696.50/17,009 = 0.09974 in (2.5334 mm)
rate 2016-2021 = (0.2500-0.2460)*1000/5 = 0.800 mil/yr
rate 2021-2026 = (0.2460-0.2420)*1000/5 = 0.800 mil/yr
-> CLEAN 0.800 mil/yr at every interval
remaining life = (0.2420-0.09974)*1000/0.800 = 177.82 yr
margin (t_2026 - t_min) = 0.2420-0.09974 = 0.14226 in (3.6134 mm)
-> HOT-TAP PRACTICE RULE: 0.14226 < 0.1875 -> FAIL
H_max above course-7 base = 23,300*0.73*0.2420/(2.6*75.00*0.87) = 4,116.178/169.65 = 24.263 ft (7.395 m)
absolute max-fill elevation via this course = 36+24.263 = 60.263 ft (18.368 m)

===============================================================================
SHELL COURSE 8 -- top, PT-A573-70-style, S=23,300 psi, E=0.73 (PSC-III)
===============================================================================
inputs: D=75.00 ft; H above base=4.00 ft; S=23,300 psi (160.6 MPa); E=0.73; t_nom=0.2500 in (6.350 mm); CA=0.0625 in (1.588 mm);
  readings 2016=0.2500, 2021=0.2470, 2026=0.2440 (in).
t_min = 2.6*75.00*0.87*4.00/(23,300*0.73) = 678.60/17,009 = 0.03990 in (1.0134 mm)
rate 2016-2021 = (0.2500-0.2470)*1000/5 = 0.600 mil/yr
rate 2021-2026 = (0.2470-0.2440)*1000/5 = 0.600 mil/yr
-> CLEAN 0.600 mil/yr at every interval
remaining life = (0.2440-0.03990)*1000/0.600 = 340.17 yr
margin (t_2026 - t_min) = 0.2440-0.03990 = 0.20410 in (5.1842 mm)
-> HOT-TAP PRACTICE RULE: 0.20410 >= 0.1875 -> PASS
H_max above course-8 base = 23,300*0.73*0.2440/(2.6*75.00*0.87) = 4,150.196/169.65 = 24.463 ft (7.456 m)
absolute max-fill elevation via this course = 42+24.463 = 66.463 ft (20.258 m)

-> GOVERNING COURSE for TK-4402's whole-tank maximum fill height: the SMALLEST
  absolute max-fill elevation among all 8 courses is course 3's 52.335 ft (15.952 m)
  (compare course 1 = 57.294 ft, course 2 = 59.220 ft, course 4 = 55.422 ft, course 5 = 57.962 ft, course 6 = 57.170 ft, course 7 = 60.263 ft, course 8 = 66.463 ft -- course 3 is the minimum of all eight).
  Because 52.335 ft exceeds TK-4402's actual 48.00 ft shell height,
  shell strength is NOT the limiting factor on fill height at current (2026)
  readings -- a legitimate result, not a data error; it shows this tank is
  currently constrained by freeboard/overflow protection, not shell thickness.

===============================================================================
BOTTOM PLATE MRT GRID -- t_nom=0.2500 in (6.3500 mm) all 9 points; practice
  minimum acceptable thickness = 0.1000 in (2.540 mm)
===============================================================================
C:   2016=0.2500 2021=0.2460 2026=0.2420 (in) | rate16-21=0.800 rate21-26=0.800 long10yr=0.800 mil/yr | RL(long)=177.50 yr RL(short)=177.50 yr
N:   2016=0.2500 2021=0.2465 2026=0.2430 (in) | rate16-21=0.700 rate21-26=0.700 long10yr=0.700 mil/yr | RL(long)=204.29 yr RL(short)=204.29 yr
NE:  2016=0.2500 2021=0.2450 2026=0.2400 (in) | rate16-21=1.000 rate21-26=1.000 long10yr=1.000 mil/yr | RL(long)=140.00 yr RL(short)=140.00 yr
E:   2016=0.2500 2021=0.2455 2026=0.2410 (in) | rate16-21=0.900 rate21-26=0.900 long10yr=0.900 mil/yr | RL(long)=156.67 yr RL(short)=156.67 yr
SE:  2016=0.2500 2021=0.2445 2026=0.2390 (in) | rate16-21=1.100 rate21-26=1.100 long10yr=1.100 mil/yr | RL(long)=126.36 yr RL(short)=126.36 yr
S:   2016=0.2500 2021=0.2280 2026=0.1920 (in) | rate16-21=4.400 rate21-26=7.200 long10yr=5.800 mil/yr
  -> ACCELERATING (4.400 -> 7.200 mil/yr; sump/water-draw location)
  RL(long-term avg) = (0.1920-0.1000)*1000/5.800 = 15.86 yr
  RL(short-term, most recent 7.200 mil/yr) = (0.1920-0.1000)*1000/7.200 = 12.78 yr
  -> GOVERNING BOTTOM POINT: shortest remaining life in the whole appendix
  (short-term rate should drive an urgent interval-shortening drill)
SW:  2016=0.2500 2021=0.2460 2026=0.2420 (in) | rate16-21=0.800 rate21-26=0.800 long10yr=0.800 mil/yr | RL(long)=177.50 yr RL(short)=177.50 yr
W:   2016=0.2500 2021=0.2470 2026=0.2440 (in) | rate16-21=0.600 rate21-26=0.600 long10yr=0.600 mil/yr | RL(long)=240.00 yr RL(short)=240.00 yr
NW:  2016=0.2500 2021=0.2440 2026=0.2380 (in) | rate16-21=1.200 rate21-26=1.200 long10yr=1.200 mil/yr | RL(long)=115.00 yr RL(short)=115.00 yr

===============================================================================
ROOF PLATE CML RC-1 -- t_nom=0.1875 in (4.7625 mm); practice minimum=
  0.0900 in (2.2860 mm)
===============================================================================
readings 2016=0.1875, 2021=0.1795, 2026=0.1715 (in)
rate 2016-2021 = (0.1875-0.1795)*1000/5 = 1.600 mil/yr
rate 2021-2026 = (0.1795-0.1715)*1000/5 = 1.600 mil/yr
-> CLEAN 1.600 mil/yr at every interval
remaining life = (0.1715-0.0900)*1000/1.600 = 50.94 yr

===============================================================================
NOZZLES -- weld-leg size (practice rule: leg = 0.7 x thinner member, rounded
  UP to the nearest 1/16 in), using each member's CURRENT (2026) thickness
===============================================================================
MW-1 (24.000 in / 609.600 mm shell manway, Course 1): shell t(2026)=0.4500 in, neck t=0.3750 in; thinner=0.3750 in
  leg_raw = 0.7*0.3750 = 0.26250 in -> round up to next 1/16 -> 0.3125 in (7.9375 mm)
FN-1 (8.625 in / 219.075 mm shell fill nozzle, Course 2): shell t(2026)=0.4180 in, neck t=0.3220 in; thinner=0.3220 in
  leg_raw = 0.7*0.3220 = 0.22540 in -> round up to next 1/16 -> 0.2500 in (6.3500 mm)
RV-1 (8.625 in / 219.075 mm roof vent nozzle): roof t(2026)=0.1715 in, neck t=0.2500 in; thinner=0.1715 in
  leg_raw = 0.7*0.1715 = 0.12005 in -> round up to next 1/16 -> 0.1250 in (3.1750 mm)

===============================================================================
IMPACT-TEST EXEMPTION DATA
===============================================================================
Material PT-A283C-style (courses 1-4), governing course = Course 1
  (thickest, 0.5000 in / 12.700 mm): stamped/design MDMT = 10 F (-12.2 C); on-file impact-test basis = -5 F (-20.6 C); margin = 15 F (8.3 C) of colder
  impact-tested temperature below the stamped MDMT.
Material PT-A573-70-style (courses 5-8), governing course = Course 5
  (thickest, 0.3130 in / 7.950 mm): stamped/design MDMT = 0 F (-17.8 C); on-file impact-test basis = -15 F (-26.1 C); margin = 15 F (8.3 C) of colder
  impact-tested temperature below the stamped MDMT.

===============================================================================
SETTLEMENT SURVEY -- 8 points, least-squares cosine fit
  y(theta) = C + A*cos(theta) + B*sin(theta)
===============================================================================
raw points (bearing deg, elevation in): (0,-0.0100) (45,-0.1000) (90,-0.5200) (135,-0.3700) (180,-0.3900) (225,-0.3000) (270,-0.1500) (315,-0.0300)
C (mean elevation) = -0.23375 in (-5.9372 mm)
A = 0.19046 in ; B = -0.11725 in
R (fitted cosine amplitude) = sqrt(A^2+B^2) = 0.22366 in (5.6809 mm)
phase angle = atan2(B,A) = 328.38 deg (bearing of maximum settlement on the
  fitted rigid-tilt curve)
point-by-point fit and residual (measured - fitted):
    0 deg:  measured=-0.0100 fitted=-0.0433 residual=+0.0333 in (+0.8456 mm)
   45 deg:  measured=-0.1000 fitted=-0.1820 residual=+0.0820 in (+2.0823 mm)
   90 deg:  measured=-0.5200 fitted=-0.3510 residual=-0.1690 in (-4.2926 mm)
  135 deg:  measured=-0.3700 fitted=-0.4513 residual=+0.0813 in (+2.0658 mm)
  180 deg:  measured=-0.3900 fitted=-0.4242 residual=+0.0342 in (+0.8689 mm)
  225 deg:  measured=-0.3000 fitted=-0.2855 residual=-0.0145 in (-0.3678 mm)
  270 deg:  measured=-0.1500 fitted=-0.1165 residual=-0.0335 in (-0.8509 mm)
  315 deg:  measured=-0.0300 fitted=-0.0162 residual=-0.0138 in (-0.3513 mm)
LARGEST |residual| at 90 deg = -0.1690 in (-4.2926 mm) -> this
  appendix's out-of-plane/edge-settlement anchor point (Point 3), the point
  Station 6's edge-settlement drills should key on; the smooth
  7-point-consistent rigid-tilt trend (phase 328.38 deg) is the
  cosine-curve/planar-tilt drill anchor.

END VALUES-INDEX -->

