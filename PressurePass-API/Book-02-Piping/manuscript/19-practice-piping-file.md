<!-- drafting-notes
Appendix · The PressurePass Practice Piping Circuit File + The PressurePass Practice Flange
Table — the book's TWO original, invented datasets: a fictional plant with an eight-circuit
piping roster and multi-year TML/CML thickness-survey history (Part A), plus a wholly
invented flange pressure-temperature rating grid (Part B), built so every calculation-bench
station (Ch 12/12b) that needs numbers has one single, internally consistent source to draw
from. This file carries ZERO practice items (no MCQ budget) — it is a reference appendix only.

PLANT NAME WEB-CHECK: "Kestrel Bend Refining & Terminal Complex" and its short form
"Kestrel Bend" were checked against live web search on 2026-07-16. No real operating
refinery, terminal, or processing company by either name was found. Search hits returned
unrelated companies sharing only the word "Kestrel" (an engineering consultancy, a coal
mine, a recruiting firm, a defunct oil-and-gas operator named "Kestrel Energy Inc." — a
different name, different sector, no terminal/refining scope). Kestrel Bend is not modeled
on any specific real site and is a different fictional name from Book 1's "Calder Point
Processing Complex."

COPYRIGHT: every circuit tag, service description, material label, dimension, design
condition, allowable stress, weld-joint/casting quality factor, corrosion allowance, MAWP,
thickness-survey reading, MDMT/impact-exemption temperature, thermal-expansion coefficient,
and flange working-pressure value in this appendix is invented for this book. Nothing here
is copied or paraphrased from API 570/571/574/576/577/578, ASME Section V/IX, ASME B16.5,
ASME B31.3, ASME PCC-2, or any real ASME B31.3 Appendix A stress table, Table A-1A/A-1B
weld-joint/casting quality-factor table, or B16.5 pressure-temperature rating table — not
one row, not one cell. "A106-B-style," "Mn-Mo-style," "1.25Cr-0.5Mo-style," "2.25Cr-1Mo-
style," and "TP316L-style" are used only as flavor labels naming a real, commonly known
material family (the same convention Book 1 used for "SA-516-70-style"); no real allowable-
stress value tied to any of those designations is reproduced anywhere in this file — every
S value and every Y value below was chosen by the author for arithmetic practice, never
looked up in a code table. NPS/schedule outside-diameter and nominal-wall pairs (e.g. "NPS 8
Schedule 40 = 8.625 in OD, 0.322 in nominal wall") are ordinary published pipe DIMENSIONAL
data (the ASME B36.10M/B36.19M size standard) — physical geometry, not a B31.3 stress table
or a B16.5 rating table — and are used here only as realistic sizing inputs, the same role
Book 1's vessel radii played.

[VERIFY] tags are NOT used anywhere in this appendix. Per PP570-DRAFTING-CONVENTIONS.md, the
Practice Piping Circuit File and the Practice Flange Table are two of the book's three
sources of truth for numbers — drills against them cite THIS file's end-of-file VALUES-INDEX
comment, not a real-world fact, so every value here is ours by construction and carries no
real-world uncertainty.

ARITHMETIC VERIFICATION: every derived number in this file (pressure-design thickness,
nameplate MAWP, corroded MAWP, per-CML corrosion rates at every interval, long-term and
short-term remaining life, hydrostatic test pressure, thermal expansion, permanent-blank
thickness, and the cast-component thickness) was computed with a standalone Python script
and is reproduced in the VALUES-INDEX with its arithmetic shown. A second, independent
Python script re-parsed the raw thickness-survey tables and stated inputs straight out of
this finished file and recomputed every one of those same derived numbers from scratch,
comparing its results against the VALUES-INDEX; that audit is summarized in the Task 8
report. Formulas used only to GENERATE these internally-consistent invented numbers (never
printed as code-book teaching content in this file — that is Chapter 12/12b's job):
  pressure design thickness (Barlow-family): t = P*D/(2*(S*E+P*Y))
  corroded/nameplate MAWP:                   P = 2*S*E*t/(D-2*Y*t)
  corrosion rate:                             CR = (t_earlier - t_later)*1000/years, mil/yr
  remaining life:                             RL = (t_actual - t_required)*1000/CR, years
  hydrostatic test pressure (stress-ratio):   P_test = 1.5*P_design*(S_test/S_design)
  thermal expansion:                          dL = L*alpha*dT
  permanent blank thickness:                  t = d*sqrt(3*P/(16*S*E))
These are the same generic thin-wall/flat-plate relationships already flagged in the design
doc as facts/ideas (not protected expression) — the same category Book 1 used for its shell
and head formulas; no B31.3 note, condition text, or figure surrounds them here. D = outside
diameter throughout, per the formula's own definition, not a copied convention.

STATION COVERAGE MAP (which circuit(s)/table row primarily feed which Ch 12/12b calculation-
bench station — see the "Station-Coverage Map" section below and the VALUES-INDEX for the
full cross-reference).

Structural headings in this appendix use "## Part A/B ...", "### A.n ..." / "### B.n ...",
and plain sub-headers, never the "**Qn.**" stem pattern, so this file cannot be miscounted
by the item-counting regex `^\*\*Q[0-9]+\.` and carries zero of the book's 745 practice items.

Comment block stripped at build.
-->

\newpage

# Appendix · Practice Datasets — Piping Circuit File & Flange Table

## Part A — The PressurePass Practice Piping Circuit File

### A.0 What This Part Is — and Is Not

> **Teaching fiction — read this before using a single number below.** Every circuit tag,
> service description, material label, dimension, design condition, stress value, weld-joint
> quality factor, corrosion allowance, nameplate MAWP, and thickness-survey reading in this
> appendix was **invented for this book**. Kestrel Bend Refining & Terminal Complex does not
> exist; it resembles no real refinery, pipeline, or products terminal, operating or retired.
> This appendix is **not** an excerpt, summary, or paraphrase of any API or ASME publication,
> any real inspection report, or any real piping system's design or CML data. Every number
> here was chosen by the author for arithmetic practice — clean corrosion-rate math, a
> believable injection-point profile, a workable deadleg/MIC scenario — never as design
> guidance. **Do not use any value in this appendix to evaluate, design, rerate, or make a
> fitness decision about a real piping system.** If a number below happens to resemble a
> real-world figure, that is coincidence, not sourcing.

This part exists for one reason: the calculation-bench chapters (12 and 12b) and the
data/record-review drills scattered through this book need piping numbers to compute
against, and those numbers must be **stated once, correctly, and consistently** so a reader
can trust every worked example and every drill key that cites them. Rather than inventing a
fresh, disconnected set of numbers every time a chapter needs a worked example, this book
invents one small fictional plant — Kestrel Bend Refining & Terminal Complex — and gives it
eight piping circuits with complete design-basis data and multi-year TML/CML thickness-
survey histories. Any drill in this book tagged **(Practice Piping Circuit File)** draws its
numbers from this appendix; the `VALUES-INDEX` comment at the end of this file is the single
source of truth those drills must match.

**memory hook.** **Kestrel Bend is not a real plant — it is this book's shared answer key for
every piping calculation drill that needs a starting number.**

---

### A.1 The Plant — Kestrel Bend Refining & Terminal Complex

Kestrel Bend Refining & Terminal Complex is a fictional, mid-size integrated refining and
products-terminal facility invented for this book. It runs a crude/vacuum unit, a fluid
catalytic cracking (FCC) unit with an associated spent-catalyst slurry system, a
hydrotreating unit with a fired charge heater, an amine treating/regeneration package, a
once-through cooling-water system, a utility nitrogen distribution header, and a finished-
products tank farm connected to a truck rack by a partially buried transfer line. This
spread of services was chosen deliberately so the circuit roster below covers ordinary
carbon-steel general process piping, a genuinely erosive slurry service, a genuinely
insulated/CUI-prone line, a genuinely low-flow/MIC-prone branch, and a buried transmission
line crossing to grade — the same spread of conditions an API 570 inspector encounters
across a real unit turnaround, without the numbers belonging to any real unit.

Kestrel Bend's inspection program uses **condition-monitoring locations (CMLs)** at each
circuit exactly as Chapter 3 describes: fixed, marked points where thickness is read
repeatedly over time so the readings can be trusted as a true trend rather than a comparison
between two different, unmarked spots on the pipe.

---

### A.2 The PressurePass Practice Weld-Joint & Casting Quality Factor Table

**what it is.** Chapter 2 teaches that a straight pipe's pressure-design-thickness
calculation needs a weld-joint quality factor, **Ej**, and that a cast component's needs a
casting quality factor, **Ec** — selected by fabrication method and the level of examination
performed, with the real values coming from ASME B31.3 tables this book does not reproduce.
The tables below are this book's own **invented stand-ins** — the **PressurePass Practice
Weld-Joint Quality Factor Table** and **PressurePass Practice Casting Quality Factor Table**
— built only so Practice Piping Circuit File calculations have a labeled, citable Ej or Ec to
select. They are **not** ASME B31.3 Table A-1A or Table A-1B, and their categories, category
order, and values were chosen independently of those tables; do not carry any value below
onto a real exam or a real piping system.

**Practice Weld-Joint Quality Factor (Ej) Table**

| Practice category | Fabrication basis (this table only) | Ej |
|---|---|---|
| PJ-I | Seamless pipe — no longitudinal weld seam | 1.00 |
| PJ-II | Welded, full radiography of the longitudinal seam | 0.94 |
| PJ-III | Welded, spot radiography of the longitudinal seam | 0.87 |
| PJ-IV | Welded, no radiographic examination of the seam | 0.77 |
| PJ-V | Furnace butt-welded (continuous weld), no RT | 0.61 |

**Practice Casting Quality Factor (Ec) Table**

| Practice category | Examination basis (this table only) | Ec |
|---|---|---|
| PC-I | Fully radiographed casting | 1.00 |
| PC-II | Supplementary spot-examined casting (UT or RT) | 0.92 |
| PC-III | Visual-examined casting only, no volumetric NDE | 0.84 |

**how to read these tables.** Each circuit sheet below states which Practice category
applies and cites the resulting Ej directly — you will not need to re-derive Ej from
fabrication method in this appendix; that selection logic (and its own drill set) is Chapter
12 Station 2's job. The eight circuits together use all five Ej rows at least once; a single
cast valve body on PPC-108 (Section A.10) carries the appendix's one Ec example.

\newpage

### A.3 Circuit PPC-101 · Crude Charge Header — Corrosion-Inhibitor Injection Point

**Service.** Crude oil charge to the crude/vacuum unit, with continuous corrosion-inhibitor
injection through a small quill fitted into the header — this appendix's **injection-point
circuit**; use it to see how an injection point's local corrosion profile differs from an
ordinary run of pipe both upstream and well downstream of the quill.

| Geometry | US customary | SI |
|---|---|---|
| NPS / Schedule | NPS 8, Schedule 40 | same |
| Outside diameter, D | 8.625 in | 219.075 mm |
| Nominal wall, t-nom | 0.322 in | 8.1788 mm |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 275 psig | 1896.1 kPa |
| Design temperature, T | 450 °F | 232.2 °C |
| Allowable stress, S (at design T) | 18,900 psi | 130.31 MPa |
| Allowable stress, S-test (at 100 °F test temp) | 21,200 psi | 146.17 MPa |
| Temperature coefficient, Y | 0.40 | same |
| Weld-joint quality factor, Ej | PJ-I — Seamless, **Ej = 1.00** | same |
| Corrosion allowance, CA | 0.0625 in | 1.588 mm |
| Material | A106-B-style seamless carbon steel (P-No. 1 family) | same |
| Year built | 2014 | — |

**Thermal-expansion data (Station 7).** Run length between anchors, L = 260 ft (79.248 m);
temperature coefficient (this problem) alpha = 6.8 x 10^-6 in/in-°F (1.224 x 10^-5 mm/mm-°C);
installation temperature 70 °F (21.1 °C) to design operating temperature 450 °F (232.2 °C).

**Permanent-blank data (Station 9).** Bore (D minus 2 x nominal wall) d = 7.981 in
(202.717 mm), for a spare-connection blank sized at this circuit's design pressure and S.

**Service history.** PPC-101 has run continuous crude-charge service with corrosion-
inhibitor injection since 2014. Three CMLs are tracked: CML-1 upstream of the injection
quill (baseline, uninhibited flow pattern), CML-2 immediately downstream of the quill (where
injected chemical is least mixed and locally concentrated), and CML-3 roughly 200 ft
downstream (where the inhibitor has fully dispersed into the bulk flow).

**CML-1 (shell, 20 ft upstream of injection quill) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2014 (baseline) | 0.3220 | 8.1788 |
| 2018 | 0.3100 | 7.8740 |
| 2022 | 0.2980 | 7.5692 |
| 2026 | 0.2860 | 7.2644 |

**CML-2 (shell, immediately downstream of injection quill) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2014 (baseline) | 0.3220 | 8.1788 |
| 2018 | 0.2980 | 7.5692 |
| 2022 | 0.2580 | 6.5532 |
| 2026 | 0.2020 | 5.1308 |

**CML-3 (shell, approximately 200 ft downstream of injection quill) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2014 (baseline) | 0.3220 | 8.1788 |
| 2018 | 0.3060 | 7.7724 |
| 2022 | 0.2900 | 7.3660 |
| 2026 | 0.2740 | 6.9596 |

**Flange reference (Station 8).** PPC-101 flanges are specified Practice Group PG-A,
Class 300 (see Part B) — a value between the 400 °F and 500 °F rows of that table, since
this circuit's 450 °F design temperature falls between the table's tabulated points.

\newpage

### A.4 Circuit PPC-102 · Amine Regenerator Deadleg

**Service.** A spare, spec-blinded branch off the lean-amine regenerator overhead line —
this appendix's **deadleg circuit**. The branch was originally installed for a future spare
exchanger that was never added; it now sits behind a spectacle blind with no through-flow,
and its low point collects stagnant condensate — a classic setup for both underdeposit
corrosion and a microbiologically-influenced-corrosion (MIC) discussion.

| Geometry | US customary | SI |
|---|---|---|
| NPS / Schedule | NPS 3, Schedule 40 | same |
| Outside diameter, D | 3.500 in | 88.900 mm |
| Nominal wall, t-nom | 0.216 in | 5.4864 mm |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 175 psig | 1206.6 kPa |
| Design temperature, T | 240 °F | 115.6 °C |
| Allowable stress, S (at design T) | 17,400 psi | 119.97 MPa |
| Temperature coefficient, Y | 0.40 | same |
| Weld-joint quality factor, Ej | PJ-III — Spot RT, **Ej = 0.87** | same |
| Corrosion allowance, CA | 0.0625 in | 1.588 mm |
| Material | Mn-Mo-style low-alloy steel (P-No. 3 family) | same |
| Year built | 2016 | — |

**Deadleg note.** The branch beyond the spectacle blind carries no process flow; CML-2 below
sits in that stagnant leg's low point, roughly 3 ft downstream of the blind.

**Service history.** PPC-102 has been in service since 2016. Two CMLs are tracked: CML-1 on
the live branch near the main-header tee (intermittently flushed whenever the header itself
is in service) and CML-2 in the stagnant leg beyond the spectacle blind.

**CML-1 (branch, near main-header tee) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2016 (baseline) | 0.2160 | 5.4864 |
| 2020 | 0.2040 | 5.1816 |
| 2024 | 0.1920 | 4.8768 |
| 2026 | 0.1860 | 4.7244 |

**CML-2 (low point, stagnant leg beyond spectacle blind) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2016 (baseline) | 0.2160 | 5.4864 |
| 2020 | 0.1860 | 4.7244 |
| 2024 | 0.1500 | 3.8100 |
| 2026 | 0.1280 | 3.2512 |

**Flange reference (Station 8).** PPC-102 flanges are specified Practice Group PG-A,
Class 150 — a value between the 200 °F and 300 °F rows of Part B's table, since this
circuit's 240 °F design temperature falls between the table's tabulated points.

\newpage

### A.5 Circuit PPC-103 · Diesel Transfer Line — Soil-to-Air Interface

**Service.** Diesel product transfer from the tank farm to the truck rack — this appendix's
**soil-to-air interface circuit**. Roughly two-thirds of the line is buried and cathodically
protected; it rises out of grade on a riser, crosses a short aboveground pipe-support run,
and re-enters a manifold.

| Geometry | US customary | SI |
|---|---|---|
| NPS / Schedule | NPS 6, Schedule 40 | same |
| Outside diameter, D | 6.625 in | 168.275 mm |
| Nominal wall, t-nom | 0.280 in | 7.1120 mm |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 230 psig | 1585.8 kPa |
| Design temperature, T | 130 °F | 54.4 °C |
| Minimum design metal temperature, MDMT | -10 °F | -23.3 °C |
| Allowable stress, S (at design T) | 19,200 psi | 132.38 MPa |
| Temperature coefficient, Y | 0.40 | same |
| Weld-joint quality factor, Ej | PJ-II — Full RT, **Ej = 0.94** | same |
| Corrosion allowance, CA | 0.0625 in | 1.588 mm |
| Material | A106-B-style seamless carbon steel (P-No. 1 family) | same |
| Year built | 2012 | — |

**Impact-exemption data (Station 5).** PPC-103's stamped MDMT of -10 °F (-23.3 °C) is
compared against an on-file impact-test/exemption reference temperature of -20 °F
(-28.9 °C) from the original construction records — a 10 °F (5.6 °C) margin of colder
impact-tested temperature below the stamped MDMT.

**Service history.** PPC-103 has run continuous diesel transfer service since 2012. Three
CMLs are tracked: CML-1 on the buried, cathodically protected run; CML-2 at the soil-to-air
interface itself, at grade on the riser; and CML-3 on the short aboveground run.

**CML-1 (buried, cathodically protected) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2012 (baseline) | 0.2800 | 7.1120 |
| 2018 | 0.2740 | 6.9596 |
| 2024 | 0.2680 | 6.8072 |
| 2026 | 0.2660 | 6.7564 |

**CML-2 (soil-to-air interface, riser at grade) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2012 (baseline) | 0.2800 | 7.1120 |
| 2018 | 0.2620 | 6.6548 |
| 2024 | 0.2360 | 5.9944 |
| 2026 | 0.2260 | 5.7404 |

**CML-3 (aboveground, atmospheric) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2012 (baseline) | 0.2800 | 7.1120 |
| 2018 | 0.2710 | 6.8834 |
| 2024 | 0.2620 | 6.6548 |
| 2026 | 0.2590 | 6.5786 |

**Flange reference (Station 8).** PPC-103 flanges are specified Practice Group PG-A,
Class 150 — a value between the 100 °F and 200 °F rows of Part B's table, since this
circuit's 130 °F design temperature falls between the table's tabulated points.

\newpage

### A.6 Circuit PPC-104 · Nitrogen Purge Small-Bore Connection (Threaded)

**Service.** A utility nitrogen purge/blanketing tap threaded directly into a main header
coupling — this appendix's **small-bore/threaded connection circuit**, included so
thickness-monitoring drills have a genuine threaded small-bore example (thread-root wear
matters more here than general wall loss).

| Geometry | US customary | SI |
|---|---|---|
| NPS / Schedule | NPS 3/4, Schedule 80, threaded coupling | same |
| Outside diameter, D | 1.050 in | 26.670 mm |
| Nominal wall, t-nom | 0.154 in | 3.9116 mm |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 150 psig | 1034.2 kPa |
| Design temperature, T | 100 °F | 37.8 °C |
| Minimum design metal temperature, MDMT | -50 °F | -45.6 °C |
| Allowable stress, S (at design T) | 17,000 psi | 117.21 MPa |
| Temperature coefficient, Y | 0.40 | same |
| Weld-joint quality factor, Ej | PJ-I — Seamless small-bore, **Ej = 1.00** | same |
| Corrosion allowance, CA | 0.0400 in | 1.016 mm |
| Material | A106-B-style seamless carbon steel (P-No. 1 family) | same |
| Year built | 2017 | — |

**Impact-exemption data (Station 5).** PPC-104's stamped MDMT of -50 °F (-45.6 °C) is
compared against an on-file impact-test/exemption reference temperature of -60 °F
(-51.1 °C) from the original material certification — a 10 °F (5.6 °C) margin of colder
impact-tested temperature below the stamped MDMT.

**Service history.** PPC-104 has been in nitrogen purge service since 2017. One CML is
tracked at the threaded coupling's thread-root engagement, the governing wear location for
a threaded small-bore connection.

**CML-1 (threaded coupling, root of thread engagement) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2017 (baseline) | 0.1540 | 3.9116 |
| 2021 | 0.1460 | 3.7084 |
| 2025 | 0.1380 | 3.5052 |
| 2026 | 0.1350 | 3.4290 |

**Flange reference (Station 8).** PPC-104 flanges are specified Practice Group PG-A,
Class 150 — read directly at the 100 °F row of Part B's table (an exact match to this
circuit's design temperature, no interpolation needed).

\newpage

### A.7 Circuit PPC-105 · Catalyst Slurry Transfer Line — Erosion

**Service.** Spent fluid-catalytic-cracker (FCC) catalyst slurry transfer, immediately
downstream of the unit's slurry let-down control valve — this appendix's **erosion
circuit**. Fine catalyst fines carried in the high-velocity slurry stream wear the elbow
extrados downstream of the valve far faster than the straight run upstream of it.

| Geometry | US customary | SI |
|---|---|---|
| NPS / Schedule | NPS 4, Schedule 80 | same |
| Outside diameter, D | 4.500 in | 114.300 mm |
| Nominal wall, t-nom | 0.337 in | 8.5598 mm |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 320 psig | 2206.3 kPa |
| Design temperature, T | 550 °F | 287.8 °C |
| Allowable stress, S (at design T) | 16,400 psi | 113.07 MPa |
| Temperature coefficient, Y | 0.42 | same |
| Weld-joint quality factor, Ej | PJ-IV — No RT, **Ej = 0.77** | same |
| Corrosion allowance, CA | 0.0625 in | 1.588 mm |
| Material | 2.25Cr-1Mo-style low-alloy steel (P-No. 5 family) | same |
| Year built | 2015 | — |

**Thermal-expansion data (Station 7).** Run length between anchors, L = 95 ft (28.956 m);
temperature coefficient (this problem) alpha = 7.1 x 10^-6 in/in-°F (1.278 x 10^-5
mm/mm-°C); installation temperature 70 °F (21.1 °C) to design operating temperature 550 °F
(287.8 °C).

**Service history.** PPC-105 has run continuous slurry-transfer service since 2015. Two
CMLs are tracked: CML-1 on the straight run upstream of the let-down control valve's
downstream elbow, and CML-2 on that elbow's extrados (outer bend radius), the erosion-
governed location.

**CML-1 (straight run, upstream of elbow) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2015 (baseline) | 0.3370 | 8.5598 |
| 2019 | 0.3250 | 8.2550 |
| 2023 | 0.3130 | 7.9502 |
| 2026 | 0.3040 | 7.7216 |

**CML-2 (elbow extrados, downstream of control valve — erosion) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2015 (baseline) | 0.3370 | 8.5598 |
| 2019 | 0.3010 | 7.6454 |
| 2023 | 0.2530 | 6.4262 |
| 2026 | 0.2110 | 5.3594 |

**Flange reference (Station 8).** PPC-105 flanges are specified Practice Group PG-A,
Class 300 — a value between the 500 °F and 600 °F rows of Part B's table, since this
circuit's 550 °F design temperature falls between the table's tabulated points; note how
close the Class 300 rating at 600 °F alone comes to this circuit's required pressure — a
good illustration of why interpolating between rows (rather than reading only the nearer
row) matters here.

\newpage

### A.8 Circuit PPC-106 · Insulated Naphtha Line — Corrosion Under Insulation

**Service.** An insulated, steam-traced naphtha product line running from the crude unit to
the tank farm — this appendix's **CUI circuit**. Its 180 °F operating temperature sits
squarely inside the classic corrosion-under-insulation temperature window, and a section of
weatherjacket near a support clamp has a known seam breach that lets moisture reach the pipe
wall beneath the insulation.

| Geometry | US customary | SI |
|---|---|---|
| NPS / Schedule | NPS 6, Schedule 40 | same |
| Outside diameter, D | 6.625 in | 168.275 mm |
| Nominal wall, t-nom | 0.280 in | 7.1120 mm |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 210 psig | 1447.9 kPa |
| Design temperature, T | 180 °F | 82.2 °C |
| Allowable stress, S (at design T) | 18,500 psi | 127.55 MPa |
| Temperature coefficient, Y | 0.40 | same |
| Weld-joint quality factor, Ej | PJ-II — Full RT, **Ej = 0.94** | same |
| Corrosion allowance, CA | 0.0625 in | 1.588 mm |
| Material | A106-B-style seamless carbon steel (P-No. 1 family) | same |
| Year built | 2013 | — |

**Service history.** PPC-106 has run continuous insulated naphtha service since 2013. Two
CMLs are tracked: CML-1 under intact weatherjacket (routine, low general-corrosion rate) and
CML-2 under insulation at the known weatherjacket seam breach near the support clamp, where
moisture ingress drives a CUI-governed, accelerating loss rate.

**CML-1 (under insulation, weatherjacket intact) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2013 (baseline) | 0.2800 | 7.1120 |
| 2019 | 0.2720 | 6.9088 |
| 2024 | 0.2640 | 6.7056 |
| 2026 | 0.2610 | 6.6294 |

**CML-2 (under insulation, at weatherjacket seam breach — CUI) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2013 (baseline) | 0.2800 | 7.1120 |
| 2019 | 0.2560 | 6.5024 |
| 2024 | 0.2200 | 5.5880 |
| 2026 | 0.2010 | 5.1054 |

**Flange reference (Station 8).** PPC-106 flanges are specified Practice Group PG-A,
Class 150 — a value between the 100 °F and 200 °F rows of Part B's table, since this
circuit's 180 °F design temperature falls between the table's tabulated points.

\newpage

### A.9 Circuit PPC-107 · Cooling Water Loop Branch — MIC

**Service.** A once-through cooling-water branch feeding a spare, normally idle heat
exchanger — this appendix's **MIC circuit**. The branch sees continuous flow only during the
spare exchanger's occasional service swaps; most of the time it sits at low or no flow,
which is exactly the condition that lets microbiologically-influenced-corrosion colonies
establish themselves and pit the wall locally, in sharp contrast to the always-flowing main
loop.

| Geometry | US customary | SI |
|---|---|---|
| NPS / Schedule | NPS 8, Schedule 10S | same |
| Outside diameter, D | 8.625 in | 219.075 mm |
| Nominal wall, t-nom | 0.148 in | 3.7592 mm |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 90 psig | 620.5 kPa |
| Design temperature, T | 100 °F | 37.8 °C |
| Allowable stress, S (at design T) | 15,800 psi | 108.94 MPa |
| Temperature coefficient, Y | 0.40 | same |
| Weld-joint quality factor, Ej | PJ-III — Spot RT, **Ej = 0.87** | same |
| Corrosion allowance, CA | 0.000 in (none credited for this problem) | 0.000 mm |
| Material | TP316L-style austenitic stainless steel (P-No. 8 family) | same |
| Year built | 2018 | — |

**Service history.** PPC-107 has been in service since 2018. Two CMLs are tracked: CML-1 on
the main loop's continuously flowing run and CML-2 on the low-flow standby branch to the
spare exchanger, where a sharply accelerating loss rate points to localized MIC pitting
rather than ordinary general corrosion.

**CML-1 (main loop, continuous flow) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2018 (baseline) | 0.1480 | 3.7592 |
| 2022 | 0.1450 | 3.6830 |
| 2025 | 0.1420 | 3.6068 |
| 2026 | 0.1410 | 3.5814 |

**CML-2 (low-flow standby branch — MIC pitting) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2018 (baseline) | 0.1480 | 3.7592 |
| 2022 | 0.1280 | 3.2512 |
| 2025 | 0.0960 | 2.4384 |
| 2026 | 0.0790 | 2.0066 |

**Flange reference (Station 8).** PPC-107 flanges are specified Practice Group PG-C,
Class 150 — read directly at the 100 °F row of Part B's table (an exact match to this
circuit's design temperature, no interpolation needed).

\newpage

### A.10 Circuit PPC-108 · Reactor Charge Heater Outlet — High-Temperature Baseline

**Service.** The hydrotreater reactor charge heater's outlet piping, immediately upstream of
the reactor inlet — this appendix's **high-temperature baseline circuit**, carrying the most
demanding design conditions in the roster and anchoring the widest span of calculation-bench
stations (hydrostatic test, impact exemption, preheat/PWHT, thermal expansion, and permanent
blank).

| Geometry | US customary | SI |
|---|---|---|
| NPS / Schedule | NPS 6, Schedule 80/XS | same |
| Outside diameter, D | 6.625 in | 168.275 mm |
| Nominal wall, t-nom | 0.432 in | 10.9728 mm |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 485 psig | 3344.0 kPa |
| Design temperature, T | 725 °F | 385.0 °C |
| Minimum design metal temperature, MDMT | 50 °F | 10.0 °C |
| Allowable stress, S (at design T) | 14,200 psi | 97.91 MPa |
| Allowable stress, S-test (at 100 °F test temp) | 19,600 psi | 135.14 MPa |
| Temperature coefficient, Y | 0.40 | same |
| Weld-joint quality factor, Ej | PJ-I — Seamless, **Ej = 1.00** | same |
| Corrosion allowance, CA | 0.0625 in | 1.588 mm |
| Material | 1.25Cr-0.5Mo-style low-alloy steel (P-No. 4 family) | same |
| Year built | 2011 | — |

**Impact-exemption data (Station 5).** PPC-108's stamped MDMT of 50 °F (10.0 °C) is compared
against an on-file impact-test/exemption reference temperature of 40 °F (4.4 °C) from the
original engineering design records for this circuit's governing 0.432 in (10.9728 mm)
nominal wall — a 10 °F (5.6 °C) margin of colder impact-tested temperature below the stamped
MDMT.

**Thermal-expansion data (Station 7).** Run length between anchors, L = 180 ft (54.864 m);
temperature coefficient (this problem) alpha = 7.4 x 10^-6 in/in-°F (1.332 x 10^-5
mm/mm-°C); installation temperature 70 °F (21.1 °C) to design operating temperature 725 °F
(385.0 °C).

**Permanent-blank data (Station 9).** Bore (D minus 2 x nominal wall) d = 5.761 in
(146.329 mm), for a spare-connection blank sized at this circuit's design pressure and S.

**Cast component — for Ec practice.** A cast gate valve, tag XV-1084, sits immediately
downstream of the heater outlet. Its cast body is a 2.25Cr-1Mo-style low-alloy steel
(P-No. 5 casting family), equivalent outside diameter 9.000 in (228.6 mm), allowable stress
13,600 psi (93.77 MPa) at design temperature, Practice category PC-II — supplementary
spot-examined, **Ec = 0.92**. All other design-basis values (P = 485 psig, T = 725 °F,
Y = 0.40) match the circuit above.

**Service history.** PPC-108 has run continuous reactor-charge-heater-outlet service since
2011. Two CMLs are tracked: CML-1 on the straight-run shell and CML-2 on the shell near the
outlet elbow.

**CML-1 (shell, straight run) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2011 (baseline) | 0.4320 | 10.9728 |
| 2017 | 0.4200 | 10.6680 |
| 2023 | 0.4080 | 10.3632 |
| 2026 | 0.4020 | 10.2108 |

**CML-2 (shell, near outlet elbow) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2011 (baseline) | 0.4320 | 10.9728 |
| 2017 | 0.4140 | 10.5156 |
| 2023 | 0.3960 | 10.0584 |
| 2026 | 0.3870 | 9.8298 |

**Flange reference (Station 8).** PPC-108's 725 °F design temperature exceeds the Practice
Flange Table's 600 °F coverage entirely (see Part B) — this circuit is this appendix's
anchor for a "the table does not cover this temperature" drill, not a lookup or
interpolation drill.

---

### A.11 Circuit Roster — Quick Index

| Circuit | Service | NPS/Sched | Material (P-No.) |
|---|---|---|---|
| PPC-101 | Crude charge header — injection point | 8 / 40 | 1 |
| PPC-102 | Amine regen deadleg | 3 / 40 | 3 |
| PPC-103 | Diesel transfer — soil-to-air | 6 / 40 | 1 |
| PPC-104 | N2 purge small-bore, threaded | 3/4 / 80 | 1 |
| PPC-105 | Catalyst slurry transfer — erosion | 4 / 80 | 5 |
| PPC-106 | Insulated naphtha line — CUI | 6 / 40 | 1 |
| PPC-107 | Cooling water loop branch — MIC | 8 / 10S | 8 |
| PPC-108 | Reactor charge heater outlet | 6 / 80/XS | 4 |

| Circuit | Ej | Notes |
|---|---|---|
| PPC-101 | 1.00 (PJ-I) | Injection-point corrosion profile; blank + thermal-expansion data |
| PPC-102 | 0.87 (PJ-III) | Deadleg; MIC-suspect stagnant low point |
| PPC-103 | 0.94 (PJ-II) | Soil-to-air interface; MDMT/exemption data |
| PPC-104 | 1.00 (PJ-I) | Small-bore threaded; MDMT/exemption data |
| PPC-105 | 0.77 (PJ-IV) | Erosion-governed elbow; thermal-expansion data |
| PPC-106 | 0.94 (PJ-II) | CUI-governed CML at jacket breach |
| PPC-107 | 0.87 (PJ-III) | MIC-governed branch; shortest remaining life in roster |
| PPC-108 | 1.00 (PJ-I) | High-temp baseline: hydrotest, MDMT, thermal expansion, blank, Ec (cast valve) |

\newpage

## Part B — The PressurePass Practice Flange Table

### B.0 What This Part Is — and Is Not

> **PressurePass-original — invented for practice; NOT from ASME B16.5; do not use for real
> flange rating.** Every material-group label, class label, and working-pressure value in
> the grid below was invented by the author for this book's arithmetic drills. "Practice
> Group PG-A," "Practice Group PG-B," and "Practice Group PG-C" are **not** ASME B16.5
> material groups; the pressure values in every cell are **not** B16.5 ratings, at any
> class, any temperature, for any real material. The relative SHAPE of the data is
> realistic — pressure falls as temperature rises, a higher class number rates higher than
> a lower one at the same temperature — because that shape is simple physics (hotter metal
> is weaker metal), not a copied fact. The specific VALUE in every cell is ours. **Do not use
> any pressure value in this table to rate, select, or accept a real flange.**

### B.1 Practice Material Groups & Class x Temperature Grid

**what it is.** Chapter 12b Station 8 teaches that a flange's allowable working pressure at
a given temperature comes from a pressure-temperature rating table keyed to the flange's
material group and pressure class, and that the real values come from ASME B16.5 — a table
this book does not reproduce. The grid below is this book's own invented stand-in, covering
three fictional material groups across three class labels (using B16.5's real, generic class
NUMBERS — 150/300/600 — only as familiar labels; the pressure values behind each number are
entirely invented) and six temperature points.

**PG-A working pressure, psig (bar)**

| Temp | Class 150 | Class 300 | Class 600 |
|---|---|---|---|
| 100 °F (37.8 °C) | 260.0 (17.93) | 611.0 (42.13) | 1196.0 (82.47) |
| 200 °F (93.3 °C) | 244.4 (16.85) | 574.3 (39.60) | 1124.2 (77.52) |
| 300 °F (148.9 °C) | 222.4 (15.33) | 522.6 (36.04) | 1023.0 (70.54) |
| 400 °F (204.4 °C) | 195.7 (13.49) | 459.9 (31.71) | 900.2 (62.08) |
| 500 °F (260.0 °C) | 166.4 (11.47) | 391.0 (26.96) | 765.4 (52.78) |
| 600 °F (315.6 °C) | 136.4 (9.40) | 320.5 (22.10) | 627.4 (43.26) |

**PG-B working pressure, psig (bar)**

| Temp | Class 150 | Class 300 | Class 600 |
|---|---|---|---|
| 100 °F (37.8 °C) | 300.0 (20.68) | 705.0 (48.61) | 1380.0 (95.15) |
| 200 °F (93.3 °C) | 288.0 (19.86) | 676.8 (46.66) | 1324.8 (91.35) |
| 300 °F (148.9 °C) | 270.7 (18.67) | 636.1 (43.86) | 1245.2 (85.86) |
| 400 °F (204.4 °C) | 249.1 (17.18) | 585.4 (40.36) | 1145.9 (79.02) |
| 500 °F (260.0 °C) | 224.2 (15.46) | 526.9 (36.33) | 1031.3 (71.10) |
| 600 °F (315.6 °C) | 195.0 (13.44) | 458.2 (31.59) | 897.0 (61.85) |

**PG-C working pressure, psig (bar)**

| Temp | Class 150 | Class 300 | Class 600 |
|---|---|---|---|
| 100 °F (37.8 °C) | 230.0 (15.86) | 540.5 (37.27) | 1058.0 (72.95) |
| 200 °F (93.3 °C) | 225.4 (15.54) | 529.7 (36.53) | 1036.8 (71.49) |
| 300 °F (148.9 °C) | 218.6 (15.07) | 513.7 (35.42) | 1005.6 (69.34) |
| 400 °F (204.4 °C) | 209.9 (14.47) | 493.3 (34.02) | 965.5 (66.58) |
| 500 °F (260.0 °C) | 199.4 (13.75) | 468.6 (32.31) | 917.2 (63.24) |
| 600 °F (315.6 °C) | 187.4 (12.92) | 440.4 (30.36) | 862.0 (59.44) |

**Table coverage note.** This table covers 100-600 °F (37.8-315.6 °C) only. A circuit whose
design temperature exceeds 600 °F (315.6 °C) — PPC-108, Section A.10, is this appendix's
example — is outside this table's coverage entirely; no row above it exists to interpolate
toward, and a real inspector would need a different material selection or a manufacturer's
extended rating, not a guess.

**how to read this table.** Pick the group and class the circuit sheet specifies, find the
temperature row (interpolating between rows when the design temperature falls between two
tabulated points, the same way Chapter 12b teaches for any pressure-temperature table), and
read the working pressure across. Every circuit sheet in Part A states which group/class its
flanges are specified to and, where relevant, flags whether that circuit's design
temperature lands exactly on a tabulated row or needs interpolation.

### B.2 Relative Cost Index & the Hydrotest Rule

**Relative cost index (for "most cost-effective flange" drills).** This book assigns each
Practice Group a simple, invented, unitless relative-cost multiplier so a "most
cost-effective flange" drill has something concrete to compare: **PG-A = 1.00, PG-B = 1.55,
PG-C = 2.35**. Worked illustration (not a drill item — Chapter 12b Station 8 builds the
drill set): a system needing at least 300 psig of rated working pressure at 300 °F could be
met by PG-A Class 300 (522.6 psig, cost index 1.00), PG-B Class 300 (636.1 psig, cost index
1.55, more pressure than needed), or PG-C Class 300 (513.7 psig, cost index 2.35, also more
pressure than needed and the most expensive of the three) — PG-A Class 300 is the cheapest
option that still meets the requirement. Note the crossover between PG-A and PG-C: at 100-
300 °F PG-A rates higher than PG-C at the same class, but above roughly 350 °F PG-C's
flatter high-temperature decline overtakes PG-A's steeper one (see Class 150 column,
400-600 °F rows) — material selection can flip which group is the pressure leader as
temperature rises, a genuine flange-selection teaching point built into this invented data.

**System hydrostatic test pressure rule (Station 4/8 crossover).** For a flanged system, this
book teaches (as a fact/formula, not a copied B16.5 note) that a system's hydrostatic test
pressure is commonly set from 1.5 times the governing flange's rated working pressure at
100 °F (its highest ambient-temperature rating in this table). Worked illustration: a system
built entirely of PG-A Class 300 flanges would use 1.5 x 611.0 = 916.5 psig (6319.0 kPa) as
its flange-governed hydrotest target — see the VALUES-INDEX for this and the other eight
group/class combinations worked the same way.

\newpage

## Station-Coverage Map

Which circuit(s) or table row primarily anchor each of the nine Chapter 12/12b calculation-
bench stations (full cross-reference and arithmetic in the VALUES-INDEX below):

- **Station 1 (corrosion rate / remaining life / interval).** PPC-101 (injection-point rate
  contrast between CML-1/2/3), PPC-102 (deadleg, accelerating), PPC-105 (erosion, short
  life), PPC-106 (CUI, accelerating), and **PPC-107** (MIC — this appendix's short-
  remaining-life anchor, CML-2 at 2.99 yr on the short-term rate) are the primary vessels
  for this station.
- **Station 2 (Ej weld-joint + Ec casting quality factors).** All eight circuits together
  span every row of the Practice Weld-Joint Quality Factor Table (PJ-I through PJ-V); the
  cast valve body XV-1084 on PPC-108 anchors the Ec example (PC-II).
- **Station 3 (pipe minimum thickness & corroded MAWP).** All eight circuit sheets carry a
  full t-required check; PPC-101, PPC-105, and PPC-107 additionally carry a worked corroded-
  MAWP figure at their governing CML's latest reading.
- **Station 4 (pressure testing).** PPC-101 and PPC-108 carry both S-at-design-temperature
  and S-at-test-temperature, anchoring the stress-ratio hydrostatic test calculation; Part
  B's group/class table anchors the flange-governed hydrotest rule.
- **Station 5 (impact exemption).** PPC-103, PPC-104, and PPC-108 each carry a stamped MDMT
  and an on-file impact-test/exemption reference temperature.
- **Station 6 (preheat/PWHT).** Every circuit sheet states P-No. and governing nominal wall;
  PPC-104 (thin, P-No. 1) and PPC-108 (thick, P-No. 4) are the deliberate thin/thick
  contrast pair, with PPC-105 (P-No. 5) as a third material family.
- **Station 7 (thermal expansion).** PPC-101, PPC-105, and PPC-108 each carry a run length,
  temperature coefficient, and installation-to-design temperature span.
- **Station 8 (flange rating — Practice Flange Table).** Every Part A circuit cites a
  group/class flange reference; PPC-104 and PPC-107 give exact-row lookups, PPC-101/102/
  103/105/106 give interpolation drills, and PPC-108 anchors the "outside table coverage"
  drill. Part B Section B.2 anchors cost-effectiveness and hydrotest-rule drills.
- **Station 9 (permanent blank thickness).** PPC-101 and PPC-108 each carry a bore diameter
  for a blank-thickness worked example.

\newpage

<!-- VALUES-INDEX
Kestrel Bend Refining & Terminal Complex — Practice Piping Circuit File + Practice Flange
Table — canonical values and derived arithmetic for every circuit and table row in this
appendix. Every "(Practice Piping Circuit File)" or "(Practice Flange Table)" drill in this
book (Ch 12/12b calculation-bench worked examples and drill keys, and any future sim-exam
item) must match these exact figures; do not invent new Practice Piping Circuit File or
Practice Flange Table values elsewhere. All arithmetic below was run through and cross-
checked with a standalone Python script (see Task 8 report for full script output) and
independently re-derived from this file's own raw thickness-survey tables and stated inputs
by a second audit script. Conversions used throughout: 1 in = 25.4 mm; 1 psi = 6.894757 kPa
= 0.00689476 MPa = 0.0689476 bar; 1 ft = 0.3048 m; deg C = (deg F - 32) * 5/9.
Formulas used only to derive these numbers (never taught as code content in this file):
  pressure design thickness: t = P*D/(2*(S*E+P*Y))     D = outside diameter throughout
  MAWP (nameplate or corroded):  P = 2*S*E*t/(D-2*Y*t)
  corrosion rate:  CR = (t_earlier - t_later)*1000/years, mil/yr
  remaining life:  RL = (t_latest - t_required)*1000/CR, years
  hydrostatic test pressure:  P_test = 1.5*P_design*(S_test/S_design)
  thermal expansion:  dL = L*alpha*dT
  permanent blank thickness:  t = d*sqrt(3*P/(16*S*E))

practice_weld_joint_quality_factor_table (Ej):
  PJ-I   (Seamless):                       Ej = 1.00
  PJ-II  (Welded, full RT):                Ej = 0.94
  PJ-III (Welded, spot RT):                Ej = 0.87
  PJ-IV  (Welded, no RT):                  Ej = 0.77
  PJ-V   (Furnace butt-welded, no RT):     Ej = 0.61
  NOTE: PressurePass-original practice table, not ASME B31.3 Table A-1A.

practice_casting_quality_factor_table (Ec):
  PC-I   (Fully radiographed):             Ec = 1.00
  PC-II  (Supplementary spot-examined):    Ec = 0.92
  PC-III (Visual only, no volumetric NDE): Ec = 0.84
  NOTE: PressurePass-original practice table, not ASME B31.3 Table A-1B.

===============================================================================
PPC-101 -- Crude Charge Header (Injection Point) -- built 2014
===============================================================================
inputs: D=8.625 in (219.075 mm); P=275 psig (1896.1 kPa); T=450 F (232.2 C);
  S=18,900 psi (130.31 MPa); S-test(100F)=21,200 psi (146.17 MPa); Y=0.40; E=1.00 (PJ-I
  Seamless); CA=0.0625 in (1.588 mm); t_nominal=0.322 in (8.1788 mm); material A106-B-style
  CS, P-No.1; year built 2014.
t_required = P*D/(2*(S*E+P*Y)) = (275*8.625)/(2*(18900*1.00+275*0.40))
  = 2371.875/(2*19010) = 2371.875/38020 = 0.06238 in (1.5845 mm)
check: t_nominal - CA = 0.322-0.0625 = 0.2595 in >= 0.06238 in -> TRUE
MAWP at t_nominal = 2*S*E*t/(D-2*Y*t) = (2*18900*1.00*0.322)/(8.625-2*0.40*0.322)
  = 12171.6/8.3674 = 1454.65 psig (10029.4 kPa)
NAMEPLATE MAWP = 1450 psig (9997.4 kPa) [1454.65 rounded down to nearest 5 psig]
HYDROSTATIC TEST PRESSURE = 1.5*P*(S-test/S) = 1.5*275*(21200/18900) = 1.5*275*1.12169
  = 462.70 psig (3190.2 kPa)
THERMAL EXPANSION: L=260 ft (79.248 m) = 3120 in; alpha=6.8e-6 in/in-F (1.224e-5 mm/mm-C);
  T1=70 F (21.1 C); T2=450 F (232.2 C); dT=380 F (211.1 C)
  dL = 3120*6.8e-6*380 = 8.0621 in (204.777 mm) = 0.6718 ft (0.2048 m)
PERMANENT BLANK: bore d=D-2*t_nominal=8.625-2*0.322=7.981 in (202.717 mm); P=275 psig;
  S=18,900 psi; E=1.00
  t_blank = d*sqrt(3*P/(16*S*E)) = 7.981*sqrt(3*275/(16*18900*1.00))
  = 7.981*sqrt(825/302400) = 7.981*sqrt(0.0027282) = 7.981*0.052232 = 0.4169 in (10.5883 mm)
CML-1 (20 ft upstream of injection quill): readings 2014=0.3220, 2018=0.3100, 2022=0.2980,
  2026=0.2860 (in)
  rate 2014-2018 = (0.3220-0.3100)*1000/4 = 3.000 mil/yr
  rate 2018-2022 = (0.3100-0.2980)*1000/4 = 3.000 mil/yr
  rate 2022-2026 = (0.2980-0.2860)*1000/4 = 3.000 mil/yr
  -> CLEAN 3.000 mil/yr at every interval (upstream baseline)
  remaining life = (0.2860-0.06238)*1000/3.000 = 0.22362*1000/3.000 = 74.54 yr
CML-2 (immediately downstream of injection quill): readings 2014=0.3220, 2018=0.2980,
  2022=0.2580, 2026=0.2020 (in)
  rate 2014-2018 = (0.3220-0.2980)*1000/4 = 6.000 mil/yr
  rate 2018-2022 = (0.2980-0.2580)*1000/4 = 10.000 mil/yr
  rate 2022-2026 = (0.2580-0.2020)*1000/4 = 14.000 mil/yr
  -> ACCELERATING (6 -> 10 -> 14 mil/yr)
  long-term avg (2014-2026, 12 yr) = (0.3220-0.2020)*1000/12 = 10.000 mil/yr
  remaining life (long-term avg) = (0.2020-0.06238)*1000/10.000 = 0.13962*1000/10.000
    = 13.96 yr
  remaining life (short-term, most recent 14.000 mil/yr) = 0.13962*1000/14.000 = 9.97 yr
  -> GOVERNING CML for PPC-101; short-term rate should drive interval-setting, not the
  long-term average (Station 1 teaching anchor)
  corroded MAWP at latest reading (0.2020 in) = 2*18900*1.00*0.2020/(8.625-2*0.40*0.2020)
    = 7635.6/8.4636 = 902.19 psig (6220.4 kPa)
CML-3 (approx. 200 ft downstream of injection quill): readings 2014=0.3220, 2018=0.3060,
  2022=0.2900, 2026=0.2740 (in)
  rate 2014-2018 = (0.3220-0.3060)*1000/4 = 4.000 mil/yr
  rate 2018-2022 = (0.3060-0.2900)*1000/4 = 4.000 mil/yr
  rate 2022-2026 = (0.2900-0.2740)*1000/4 = 4.000 mil/yr
  -> CLEAN 4.000 mil/yr at every interval (inhibitor redispersed, rate between CML-1 and
  CML-2's short-term rate)
  remaining life = (0.2740-0.06238)*1000/4.000 = 0.21162*1000/4.000 = 52.90 yr
FLANGE REFERENCE: Practice Group PG-A, Class 300, interpolate 400 F/500 F rows for 450 F.

===============================================================================
PPC-102 -- Amine Regenerator Deadleg -- built 2016
===============================================================================
inputs: D=3.500 in (88.900 mm); P=175 psig (1206.6 kPa); T=240 F (115.6 C);
  S=17,400 psi (119.97 MPa); Y=0.40; E=0.87 (PJ-III Spot RT); CA=0.0625 in (1.588 mm);
  t_nominal=0.216 in (5.4864 mm); material Mn-Mo-style low-alloy steel, P-No.3; year built
  2016.
t_required = (175*3.500)/(2*(17400*0.87+175*0.40)) = 612.5/(2*(15138+70)) = 612.5/30416
  = 0.02014 in (0.5115 mm)
check: t_nominal - CA = 0.216-0.0625 = 0.1535 in >= 0.02014 in -> TRUE
MAWP at t_nominal = (2*17400*0.87*0.216)/(3.500-2*0.40*0.216) = 6540.336/3.3272
  = 1965.50 psig (13551.7 kPa)
NAMEPLATE MAWP = 1965 psig (13548.2 kPa) [1965.50 rounded down to nearest 5 psig]
CML-1 (branch, near main-header tee): readings 2016=0.2160, 2020=0.2040, 2024=0.1920,
  2026=0.1860 (in)
  rate 2016-2020 = (0.2160-0.2040)*1000/4 = 3.000 mil/yr
  rate 2020-2024 = (0.2040-0.1920)*1000/4 = 3.000 mil/yr
  rate 2024-2026 = (0.1920-0.1860)*1000/2 = 3.000 mil/yr
  -> CLEAN 3.000 mil/yr at every interval
  remaining life = (0.1860-0.02014)*1000/3.000 = 0.16586*1000/3.000 = 55.29 yr
CML-2 (low point, stagnant leg beyond spectacle blind -- MIC-suspect): readings 2016=0.2160,
  2020=0.1860, 2024=0.1500, 2026=0.1280 (in)
  rate 2016-2020 = (0.2160-0.1860)*1000/4 = 7.500 mil/yr
  rate 2020-2024 = (0.1860-0.1500)*1000/4 = 9.000 mil/yr
  rate 2024-2026 = (0.1500-0.1280)*1000/2 = 11.000 mil/yr
  -> ACCELERATING (7.5 -> 9.0 -> 11.0 mil/yr)
  long-term avg (2016-2026, 10 yr) = (0.2160-0.1280)*1000/10 = 8.800 mil/yr
  remaining life (long-term avg) = (0.1280-0.02014)*1000/8.800 = 0.10786*1000/8.800
    = 12.26 yr
  remaining life (short-term, most recent 11.000 mil/yr) = 0.10786*1000/11.000 = 9.81 yr
  -> GOVERNING CML for PPC-102 (deadleg/MIC-suspect anchor)
FLANGE REFERENCE: Practice Group PG-A, Class 150, interpolate 200 F/300 F rows for 240 F.

===============================================================================
PPC-103 -- Diesel Transfer Line (Soil-to-Air Interface) -- built 2012
===============================================================================
inputs: D=6.625 in (168.275 mm); P=230 psig (1585.8 kPa); T=130 F (54.4 C);
  MDMT=-10 F (-23.3 C); S=19,200 psi (132.38 MPa); Y=0.40; E=0.94 (PJ-II Full RT);
  CA=0.0625 in (1.588 mm); t_nominal=0.280 in (7.1120 mm); material A106-B-style CS,
  P-No.1; on-file impact-test basis -20 F (-28.9 C); year built 2012.
t_required = (230*6.625)/(2*(19200*0.94+230*0.40)) = 1523.75/(2*(18048+92)) = 1523.75/36280
  = 0.04200 in (1.0668 mm)
check: t_nominal - CA = 0.280-0.0625 = 0.2175 in >= 0.04200 in -> TRUE
MAWP at t_nominal = 2*S*E*t/(D-2*Y*t) = (2*19200*0.94*0.280)/(6.625-2*0.40*0.280)
  = 10106.88/6.401 = 1578.95 psig (10886.5 kPa)
NAMEPLATE MAWP = 1575 psig (10859.2 kPa) [1578.95 rounded down to nearest 5 psig]
MDMT MARGIN: stamped MDMT -10 F (-23.3 C); on-file impact-test basis -20 F (-28.9 C);
  margin = 10 F (5.6 C) of colder impact-tested temperature below the stamped MDMT
CML-1 (buried, cathodically protected): readings 2012=0.2800, 2018=0.2740, 2024=0.2680,
  2026=0.2660 (in)
  rate 2012-2018 = (0.2800-0.2740)*1000/6 = 1.000 mil/yr
  rate 2018-2024 = (0.2740-0.2680)*1000/6 = 1.000 mil/yr
  rate 2024-2026 = (0.2680-0.2660)*1000/2 = 1.000 mil/yr
  -> CLEAN 1.000 mil/yr at every interval
  remaining life = (0.2660-0.04200)*1000/1.000 = 0.22400*1000/1.000 = 224.00 yr
CML-2 (soil-to-air interface, riser at grade): readings 2012=0.2800, 2018=0.2620,
  2024=0.2360, 2026=0.2260 (in)
  rate 2012-2018 = (0.2800-0.2620)*1000/6 = 3.000 mil/yr
  rate 2018-2024 = (0.2620-0.2360)*1000/6 = 4.333 mil/yr
  rate 2024-2026 = (0.2360-0.2260)*1000/2 = 5.000 mil/yr
  -> ACCELERATING (3.0 -> 4.333 -> 5.0 mil/yr)
  long-term avg (2012-2026, 14 yr) = (0.2800-0.2260)*1000/14 = 3.857 mil/yr
  remaining life (long-term avg) = (0.2260-0.04200)*1000/3.857 = 0.18400*1000/3.857
    = 47.70 yr
  remaining life (short-term, most recent 5.000 mil/yr) = 0.18400*1000/5.000 = 36.80 yr
  -> GOVERNING CML for PPC-103 (soil-to-air interface anchor)
CML-3 (aboveground, atmospheric): readings 2012=0.2800, 2018=0.2710, 2024=0.2620,
  2026=0.2590 (in)
  rate 2012-2018 = (0.2800-0.2710)*1000/6 = 1.500 mil/yr
  rate 2018-2024 = (0.2710-0.2620)*1000/6 = 1.500 mil/yr
  rate 2024-2026 = (0.2620-0.2590)*1000/2 = 1.500 mil/yr
  -> CLEAN 1.500 mil/yr at every interval
  remaining life = (0.2590-0.04200)*1000/1.500 = 0.21700*1000/1.500 = 144.67 yr
FLANGE REFERENCE: Practice Group PG-A, Class 150, interpolate 100 F/200 F rows for 130 F.

===============================================================================
PPC-104 -- Nitrogen Purge Small-Bore Connection (Threaded) -- built 2017
===============================================================================
inputs: D=1.050 in (26.670 mm); P=150 psig (1034.2 kPa); T=100 F (37.8 C);
  MDMT=-50 F (-45.6 C); S=17,000 psi (117.21 MPa); Y=0.40; E=1.00 (PJ-I Seamless
  small-bore); CA=0.0400 in (1.016 mm); t_nominal=0.154 in (3.9116 mm); material
  A106-B-style CS, P-No.1; on-file impact-test basis -60 F (-51.1 C); year built 2017.
t_required = (150*1.050)/(2*(17000*1.00+150*0.40)) = 157.5/(2*17060) = 157.5/34120
  = 0.00462 in (0.1172 mm)
check: t_nominal - CA = 0.154-0.0400 = 0.1140 in >= 0.00462 in -> TRUE
MAWP at t_nominal = (2*17000*1.00*0.154)/(1.050-2*0.40*0.154) = 5236/0.9268
  = 5649.55 psig (38952.3 kPa)
NAMEPLATE MAWP = 5645 psig (38920.9 kPa) [5649.55 rounded down to nearest 5 psig]
MDMT MARGIN: stamped MDMT -50 F (-45.6 C); on-file impact-test basis -60 F (-51.1 C);
  margin = 10 F (5.6 C) of colder impact-tested temperature below the stamped MDMT
CML-1 (threaded coupling, root of thread engagement): readings 2017=0.1540, 2021=0.1460,
  2025=0.1380, 2026=0.1350 (in)
  rate 2017-2021 = (0.1540-0.1460)*1000/4 = 2.000 mil/yr
  rate 2021-2025 = (0.1460-0.1380)*1000/4 = 2.000 mil/yr
  rate 2025-2026 = (0.1380-0.1350)*1000/1 = 3.000 mil/yr
  -> mostly steady, most-recent single-year reading upticks to 3.000 mil/yr
  long-term avg (2017-2026, 9 yr) = (0.1540-0.1350)*1000/9 = 2.111 mil/yr
  remaining life (long-term avg) = (0.1350-0.00462)*1000/2.111 = 0.13038*1000/2.111
    = 61.76 yr
  remaining life (short-term, most recent 3.000 mil/yr) = 0.13038*1000/3.000 = 43.46 yr
FLANGE REFERENCE: Practice Group PG-A, Class 150, exact match at 100 F row.

===============================================================================
PPC-105 -- Catalyst Slurry Transfer Line (Erosion) -- built 2015
===============================================================================
inputs: D=4.500 in (114.300 mm); P=320 psig (2206.3 kPa); T=550 F (287.8 C);
  S=16,400 psi (113.07 MPa); Y=0.42; E=0.77 (PJ-IV No RT); CA=0.0625 in (1.588 mm);
  t_nominal=0.337 in (8.5598 mm); material 2.25Cr-1Mo-style low-alloy steel, P-No.5; year
  built 2015.
t_required = (320*4.500)/(2*(16400*0.77+320*0.42)) = 1440/(2*(12628+134.4)) = 1440/25524.8
  = 0.05642 in (1.4330 mm)
check: t_nominal - CA = 0.337-0.0625 = 0.2745 in >= 0.05642 in -> TRUE
MAWP at t_nominal = 2*S*E*t/(D-2*Y*t) = (2*16400*0.77*0.337)/(4.500-2*0.42*0.337)
  = 8511.272/4.21692 = 2018.36 psig (13916.1 kPa)
NAMEPLATE MAWP = 2015 psig (13892.9 kPa) [2018.36 rounded down to nearest 5 psig]
THERMAL EXPANSION: L=95 ft (28.956 m) = 1140 in; alpha=7.1e-6 in/in-F (1.278e-5 mm/mm-C);
  T1=70 F (21.1 C); T2=550 F (287.8 C); dT=480 F (266.7 C)
  dL = 1140*7.1e-6*480 = 3.8851 in (98.682 mm) = 0.3238 ft (0.0987 m)
CML-1 (straight run, upstream of elbow): readings 2015=0.3370, 2019=0.3250, 2023=0.3130,
  2026=0.3040 (in)
  rate 2015-2019 = (0.3370-0.3250)*1000/4 = 3.000 mil/yr
  rate 2019-2023 = (0.3250-0.3130)*1000/4 = 3.000 mil/yr
  rate 2023-2026 = (0.3130-0.3040)*1000/3 = 3.000 mil/yr
  -> CLEAN 3.000 mil/yr at every interval
  remaining life = (0.3040-0.05642)*1000/3.000 = 0.24758*1000/3.000 = 82.53 yr
CML-2 (elbow extrados, downstream of control valve -- erosion): readings 2015=0.3370,
  2019=0.3010, 2023=0.2530, 2026=0.2110 (in)
  rate 2015-2019 = (0.3370-0.3010)*1000/4 = 9.000 mil/yr
  rate 2019-2023 = (0.3010-0.2530)*1000/4 = 12.000 mil/yr
  rate 2023-2026 = (0.2530-0.2110)*1000/3 = 14.000 mil/yr
  -> ACCELERATING (9.0 -> 12.0 -> 14.0 mil/yr)
  long-term avg (2015-2026, 11 yr) = (0.3370-0.2110)*1000/11 = 11.455 mil/yr
  remaining life (long-term avg) = (0.2110-0.05642)*1000/11.455 = 0.15458*1000/11.455
    = 13.50 yr
  remaining life (short-term, most recent 14.000 mil/yr) = 0.15458*1000/14.000 = 11.04 yr
  -> GOVERNING CML for PPC-105 (erosion anchor)
  corroded MAWP at latest reading (0.2110 in) = 2*16400*0.77*0.2110/(4.500-2*0.42*0.2110)
    = 5328.056/4.32276 = 1232.78 psig (8499.7 kPa)
FLANGE REFERENCE: Practice Group PG-A, Class 300, interpolate 500 F/600 F rows for 550 F.

===============================================================================
PPC-106 -- Insulated Naphtha Line (CUI) -- built 2013
===============================================================================
inputs: D=6.625 in (168.275 mm); P=210 psig (1447.9 kPa); T=180 F (82.2 C);
  S=18,500 psi (127.55 MPa); Y=0.40; E=0.94 (PJ-II Full RT); CA=0.0625 in (1.588 mm);
  t_nominal=0.280 in (7.1120 mm); material A106-B-style CS, P-No.1; year built 2013.
t_required = (210*6.625)/(2*(18500*0.94+210*0.40)) = 1391.25/(2*(17390+84)) = 1391.25/34948
  = 0.03981 in (1.0112 mm)
check: t_nominal - CA = 0.280-0.0625 = 0.2175 in >= 0.03981 in -> TRUE
MAWP at t_nominal = 2*S*E*t/(D-2*Y*t) = (2*18500*0.94*0.280)/(6.625-2*0.40*0.280)
  = 9738.4/6.401 = 1521.39 psig (10489.6 kPa)
NAMEPLATE MAWP = 1520 psig (10480.0 kPa) [1521.39 rounded down to nearest 5 psig]
CML-1 (under insulation, weatherjacket intact): readings 2013=0.2800, 2019=0.2720,
  2024=0.2640, 2026=0.2610 (in)
  rate 2013-2019 = (0.2800-0.2720)*1000/6 = 1.333 mil/yr
  rate 2019-2024 = (0.2720-0.2640)*1000/5 = 1.600 mil/yr
  rate 2024-2026 = (0.2640-0.2610)*1000/2 = 1.500 mil/yr
  long-term avg (2013-2026, 13 yr) = (0.2800-0.2610)*1000/13 = 1.462 mil/yr
  remaining life (long-term avg) = (0.2610-0.03981)*1000/1.462 = 0.22119*1000/1.462
    = 151.34 yr
CML-2 (under insulation, at weatherjacket seam breach -- CUI): readings 2013=0.2800,
  2019=0.2560, 2024=0.2200, 2026=0.2010 (in)
  rate 2013-2019 = (0.2800-0.2560)*1000/6 = 4.000 mil/yr
  rate 2019-2024 = (0.2560-0.2200)*1000/5 = 7.200 mil/yr
  rate 2024-2026 = (0.2200-0.2010)*1000/2 = 9.500 mil/yr
  -> ACCELERATING (4.0 -> 7.2 -> 9.5 mil/yr, CUI-governed)
  long-term avg (2013-2026, 13 yr) = (0.2800-0.2010)*1000/13 = 6.077 mil/yr
  remaining life (long-term avg) = (0.2010-0.03981)*1000/6.077 = 0.16119*1000/6.077
    = 26.53 yr
  remaining life (short-term, most recent 9.500 mil/yr) = 0.16119*1000/9.500 = 16.97 yr
  -> GOVERNING CML for PPC-106 (CUI anchor)
FLANGE REFERENCE: Practice Group PG-A, Class 150, interpolate 100 F/200 F rows for 180 F.

===============================================================================
PPC-107 -- Cooling Water Loop Branch (MIC) -- built 2018
===============================================================================
inputs: D=8.625 in (219.075 mm); P=90 psig (620.5 kPa); T=100 F (37.8 C);
  S=15,800 psi (108.94 MPa); Y=0.40; E=0.87 (PJ-III Spot RT); CA=0.000 in (none credited);
  t_nominal=0.148 in (3.7592 mm); material TP316L-style austenitic SS, P-No.8; year built
  2018.
t_required = (90*8.625)/(2*(15800*0.87+90*0.40)) = 776.25/(2*(13746+36)) = 776.25/27564
  = 0.02816 in (0.7153 mm)
check: t_nominal - CA = 0.148-0.000 = 0.1480 in >= 0.02816 in -> TRUE
MAWP at t_nominal = 2*S*E*t/(D-2*Y*t) = (2*15800*0.87*0.148)/(8.625-2*0.40*0.148)
  = 4068.816/8.5066 = 478.31 psig (3297.9 kPa)
NAMEPLATE MAWP = 475 psig (3275.0 kPa) [478.31 rounded down to nearest 5 psig]
CML-1 (main loop, continuous flow): readings 2018=0.1480, 2022=0.1450, 2025=0.1420,
  2026=0.1410 (in)
  rate 2018-2022 = (0.1480-0.1450)*1000/4 = 0.750 mil/yr
  rate 2022-2025 = (0.1450-0.1420)*1000/3 = 1.000 mil/yr
  rate 2025-2026 = (0.1420-0.1410)*1000/1 = 1.000 mil/yr
  long-term avg (2018-2026, 8 yr) = (0.1480-0.1410)*1000/8 = 0.875 mil/yr
  remaining life (long-term avg) = (0.1410-0.02816)*1000/0.875 = 0.11284*1000/0.875
    = 128.96 yr
CML-2 (low-flow standby branch -- MIC pitting): readings 2018=0.1480, 2022=0.1280,
  2025=0.0960, 2026=0.0790 (in)
  rate 2018-2022 = (0.1480-0.1280)*1000/4 = 5.000 mil/yr
  rate 2022-2025 = (0.1280-0.0960)*1000/3 = 10.667 mil/yr
  rate 2025-2026 = (0.0960-0.0790)*1000/1 = 17.000 mil/yr
  -> SHARPLY ACCELERATING (5.0 -> 10.667 -> 17.0 mil/yr, MIC pitting signature)
  long-term avg (2018-2026, 8 yr) = (0.1480-0.0790)*1000/8 = 8.625 mil/yr
  remaining life (long-term avg) = (0.0790-0.02816)*1000/8.625 = 0.05084*1000/8.625
    = 5.89 yr
  remaining life (short-term, most recent 17.000 mil/yr) = 0.05084*1000/17.000 = 2.99 yr
  -> GOVERNING CML for PPC-107 AND the shortest remaining life in this appendix (MIC
  anchor; short-term rate should drive an urgent interval-shortening drill, the same
  teaching point Book 1's V-105 anchored for vessels)
  corroded MAWP at latest reading (0.0790 in) = 2*S*E*t/(D-2*Y*t)
    = (2*15800*0.87*0.0790)/(8.625-2*0.40*0.0790) = 2171.868/8.5618 = 253.67 psig
    (1749.0 kPa)
FLANGE REFERENCE: Practice Group PG-C, Class 150, exact match at 100 F row.

===============================================================================
PPC-108 -- Reactor Charge Heater Outlet -- built 2011
===============================================================================
inputs: D=6.625 in (168.275 mm); P=485 psig (3344.0 kPa); T=725 F (385.0 C);
  MDMT=50 F (10.0 C); S=14,200 psi (97.91 MPa); S-test(100F)=19,600 psi (135.14 MPa);
  Y=0.40; E=1.00 (PJ-I Seamless); CA=0.0625 in (1.588 mm); t_nominal=0.432 in
  (10.9728 mm); material 1.25Cr-0.5Mo-style low-alloy steel, P-No.4; on-file impact-test
  basis 40 F (4.4 C); year built 2011.
t_required = (485*6.625)/(2*(14200*1.00+485*0.40)) = 3213.125/(2*14394) = 3213.125/28788
  = 0.11161 in (2.8349 mm)
check: t_nominal - CA = 0.432-0.0625 = 0.3695 in >= 0.11161 in -> TRUE
MAWP at t_nominal = (2*14200*1.00*0.432)/(6.625-2*0.40*0.432) = 12268.8/6.2794
  = 1953.82 psig (13471.1 kPa)
NAMEPLATE MAWP = 1950 psig (13444.8 kPa) [1953.82 rounded down to nearest 5 psig]
HYDROSTATIC TEST PRESSURE = 1.5*P*(S-test/S) = 1.5*485*(19600/14200) = 1.5*485*1.38028
  = 1004.15 psig (6923.4 kPa)
MDMT MARGIN: stamped MDMT 50 F (10.0 C); on-file impact-test basis 40 F (4.4 C); margin =
  10 F (5.6 C) of colder impact-tested temperature below the stamped MDMT
THERMAL EXPANSION: L=180 ft (54.864 m) = 2160 in; alpha=7.4e-6 in/in-F (1.332e-5 mm/mm-C);
  T1=70 F (21.1 C); T2=725 F (385.0 C); dT=655 F (363.9 C)
  dL = 2160*7.4e-6*655 = 10.4695 in (265.926 mm) = 0.8725 ft (0.2659 m)
PERMANENT BLANK: bore d=D-2*t_nominal=6.625-2*0.432=5.761 in (146.329 mm); P=485 psig;
  S=14,200 psi; E=1.00
  t_blank = d*sqrt(3*P/(16*S*E)) = 5.761*sqrt(3*485/(16*14200*1.00))
  = 5.761*sqrt(1455/227200) = 5.761*sqrt(0.0064040) = 5.761*0.080025 = 0.4610 in
  (11.7101 mm)
CAST COMPONENT XV-1084 (gate valve body, downstream of outlet): OD_equiv=9.000 in
  (228.6 mm); S=13,600 psi (93.77 MPa); Ec=0.92 (PC-II); P=485 psig; Y=0.40
  t_required(cast, using Ec in place of Ej) = (485*9.000)/(2*(13600*0.92+485*0.40))
  = 4365/(2*(12512+194)) = 4365/25412 = 0.17177 in (4.3629 mm)
CML-1 (shell, straight run): readings 2011=0.4320, 2017=0.4200, 2023=0.4080, 2026=0.4020
  (in)
  rate 2011-2017 = (0.4320-0.4200)*1000/6 = 2.000 mil/yr
  rate 2017-2023 = (0.4200-0.4080)*1000/6 = 2.000 mil/yr
  rate 2023-2026 = (0.4080-0.4020)*1000/3 = 2.000 mil/yr
  -> CLEAN 2.000 mil/yr at every interval
  remaining life = (0.4020-0.11161)*1000/2.000 = 0.29039*1000/2.000 = 145.19 yr
CML-2 (shell, near outlet elbow): readings 2011=0.4320, 2017=0.4140, 2023=0.3960,
  2026=0.3870 (in)
  rate 2011-2017 = (0.4320-0.4140)*1000/6 = 3.000 mil/yr
  rate 2017-2023 = (0.4140-0.3960)*1000/6 = 3.000 mil/yr
  rate 2023-2026 = (0.3960-0.3870)*1000/3 = 3.000 mil/yr
  -> CLEAN 3.000 mil/yr at every interval
  remaining life = (0.3870-0.11161)*1000/3.000 = 0.27539*1000/3.000 = 91.80 yr
FLANGE REFERENCE: this circuit's 725 F design temperature exceeds the Practice Flange
  Table's 600 F coverage; no lookup or interpolation applies (Station 8 "outside table
  coverage" anchor).

===============================================================================
PRACTICE FLANGE TABLE -- group/class x temperature grid (psig; bar in parentheses)
===============================================================================
PG-A relative cost index = 1.00
  Class150: 100F=260.0(17.93) 200F=244.4(16.85) 300F=222.4(15.33) 400F=195.7(13.49)
    500F=166.4(11.47) 600F=136.4(9.40)
  Class300: 100F=611.0(42.13) 200F=574.3(39.60) 300F=522.6(36.04) 400F=459.9(31.71)
    500F=391.0(26.96) 600F=320.5(22.10)
  Class600: 100F=1196.0(82.47) 200F=1124.2(77.52) 300F=1023.0(70.54) 400F=900.2(62.08)
    500F=765.4(52.78) 600F=627.4(43.26)
PG-B relative cost index = 1.55
  Class150: 100F=300.0(20.68) 200F=288.0(19.86) 300F=270.7(18.67) 400F=249.1(17.18)
    500F=224.2(15.46) 600F=195.0(13.44)
  Class300: 100F=705.0(48.61) 200F=676.8(46.66) 300F=636.1(43.86) 400F=585.4(40.36)
    500F=526.9(36.33) 600F=458.2(31.59)
  Class600: 100F=1380.0(95.15) 200F=1324.8(91.35) 300F=1245.2(85.86) 400F=1145.9(79.02)
    500F=1031.3(71.10) 600F=897.0(61.85)
PG-C relative cost index = 2.35
  Class150: 100F=230.0(15.86) 200F=225.4(15.54) 300F=218.6(15.07) 400F=209.9(14.47)
    500F=199.4(13.75) 600F=187.4(12.92)
  Class300: 100F=540.5(37.27) 200F=529.7(36.53) 300F=513.7(35.42) 400F=493.3(34.02)
    500F=468.6(32.31) 600F=440.4(30.36)
  Class600: 100F=1058.0(72.95) 200F=1036.8(71.49) 300F=1005.6(69.34) 400F=965.5(66.58)
    500F=917.2(63.24) 600F=862.0(59.44)
CROSSOVER: PG-C exceeds PG-A at Class150 for the first time at 400F (PG-A=195.7 vs
  PG-C=209.9); at 100-300F PG-A > PG-C at every class.
COST-EFFECTIVENESS ILLUSTRATION (>=300 psig required at 300F): PG-A Class300=522.6
  (cost 1.00, cheapest sufficient); PG-B Class300=636.1 (cost 1.55, oversized); PG-C
  Class300=513.7 (cost 2.35, oversized and most expensive) -> PG-A Class300 wins.
SYSTEM HYDROTEST (1.5 x rating@100F), all nine group/class combinations:
  PG-A Class150: 1.5*260.0=390.0 psig (2689.0 kPa)
  PG-A Class300: 1.5*611.0=916.5 psig (6319.0 kPa)
  PG-A Class600: 1.5*1196.0=1794.0 psig (12369.2 kPa)
  PG-B Class150: 1.5*300.0=450.0 psig (3102.6 kPa)
  PG-B Class300: 1.5*705.0=1057.5 psig (7291.2 kPa)
  PG-B Class600: 1.5*1380.0=2070.0 psig (14272.1 kPa)
  PG-C Class150: 1.5*230.0=345.0 psig (2378.7 kPa)
  PG-C Class300: 1.5*540.5=810.75 psig (5589.9 kPa)
  PG-C Class600: 1.5*1058.0=1587.0 psig (10942.0 kPa)

END VALUES-INDEX -->
