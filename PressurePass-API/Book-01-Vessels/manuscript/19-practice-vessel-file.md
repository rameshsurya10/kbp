<!-- drafting-notes
Appendix · The PressurePass Practice Vessel File — the book's ORIGINAL, invented dataset:
a fictional plant, a fictional roster of seven vessels, and a fictional joint-efficiency
table, built so every calculation-bench station (Ch 12/12b) and every record-review drill
that needs numbers has one single, internally consistent source to draw from.

COPYRIGHT: every company name, vessel tag, dimension, material label, design condition,
allowable stress, joint efficiency, corrosion allowance, MAWP, and thickness-survey value
in this appendix is invented for this book. Nothing here is copied or paraphrased from API
510/571/572/576/577/578, ASME V/VIII/IX, ASME PCC-2, or any real ASME Section II-D material
table or UCS-66 MDMT curve. "SA-516-70-style," "SA-387-11-style," and "SA-333-6-style" are
used only as flavor labels naming a real, commonly known material family — no real
allowable-stress value, real chemistry limit, or real impact-test curve tied to those
designations is reproduced anywhere in this file; every S value, every E value, and every
MDMT below was chosen by the author for arithmetic practice, not looked up in a code table.
Calder Point Processing Complex is a fictional facility; a good-faith check turned up no
real operating company by that name, and the plant is not modeled on any specific real
site.

[VERIFY] tags are NOT used anywhere in this appendix. Per PP-DRAFTING-CONVENTIONS.md, the
Practice Vessel File is one of the book's two sources of truth for numbers — drills against
it cite THIS file's end-of-file VALUES-INDEX comment, not a real-world fact, so every value
here is ours by construction and carries no real-world uncertainty.

ARITHMETIC VERIFICATION: every derived number in this file (t-required at nameplate
conditions for shell and heads, nameplate MAWP, per-CML corrosion rates, remaining life,
and the V-103 static-head figure) was computed with a standalone Python script and is
reproduced in the VALUES-INDEX with its arithmetic shown. Formulas used only to GENERATE
these internally-consistent invented numbers (never printed as code-book teaching content
in this file — that is Chapter 12/12b's job):
  cylindrical shell:      t = P*R/(S*E-0.6*P)         MAWP = S*E*t/(R+0.6*t)
  2:1 ellipsoidal head:   t = P*D/(2*S*E-0.2*P)        MAWP = 2*S*E*t/(D+0.2*t)
  hemispherical head:     t = P*R/(2*S*E-0.2*P)        MAWP = 2*S*E*t/(R+0.2*t)
These are the same generic thin-shell relationships already flagged in the design doc as
facts/ideas (not protected expression); no code text, note, or table surrounds them here.

STATION COVERAGE MAP (which vessel primarily feeds which Ch 12/12b calculation-bench
station — see VALUES-INDEX for the full cross-reference):
  Station 1 (corrosion rate / remaining life / intervals) — V-101 (clean 5 mil/yr) and
    V-105 (short remaining life, ~2.3 yr governing CML) are the anchor vessels.
  Station 2 (joint-efficiency selection) — all seven vessels, spanning all four rows of
    the Practice Joint-Efficiency Table (E = 1.00 / 0.90 / 0.75 / 0.65).
  Station 3 (static head) — V-103 (vertical tower, liquid level + SG given).
  Station 4 (internal pressure, shell + heads, t <-> MAWP both directions) — V-101, V-102,
    V-104, V-106, V-107 all carry clean t_required/MAWP pairs in both unit systems.
  Stations 5-9 (test pressure, impact exemption, fillet/opening welds, nozzle
    reinforcement, external pressure awareness) — V-104 (cold-service MDMT data) anchors
    Station 6; any vessel's shell/head geometry can anchor Stations 5, 7, 8, 9 as Chapter
    12b needs.

Structural headings in this appendix use "## V-1xx ..." and plain sub-headers, never the
"**Qn.**" stem pattern, so this file cannot be miscounted by the item-counting regex.

Comment block stripped at build.
-->

\newpage

# Appendix · The PressurePass Practice Vessel File

## A.0 What This Appendix Is — and Is Not

> **Teaching fiction — read this before using a single number below.** Every company name,
> vessel, tag number, dimension, material label, design condition, stress value, joint
> efficiency, corrosion allowance, nameplate MAWP, and thickness-survey reading in this
> appendix was **invented for this book**. Calder Point Processing Complex does not exist;
> it resembles no real refinery, gas plant, or chemical facility, operating or retired. This
> appendix is **not** an excerpt, summary, or paraphrase of any API or ASME publication, any
> real inspection report, or any real vessel's fabrication or U-1 data. Every number here
> was chosen by the author for arithmetic practice — clean corrosion-rate math, a
> believable static-head scenario, a workable MDMT data set — never as design guidance.
> **Do not use any value in this appendix to evaluate, design, rerate, or make a fitness
> decision about a real vessel.** If a number below happens to resemble a real-world figure,
> that is coincidence, not sourcing.

This appendix exists for one reason: the calculation-bench chapters (12 and 12b) and the
record-review drills scattered through this book need numbers to compute against, and
those numbers must be **stated once, correctly, and consistently** so a reader can trust
every worked example and every drill key that cites them. Rather than inventing a fresh,
disconnected set of numbers every time a chapter needs a worked example, this book invents
one small fictional plant — Calder Point Processing Complex — and gives it seven pressure
vessels with complete nameplate data and multi-year thickness-survey histories. Any drill
in this book tagged **(Practice Vessel File)** draws its numbers from this appendix; the
`VALUES-INDEX` comment at the end of this file is the single source of truth those drills
must match.

**memory hook.** **Calder Point is not a real plant — it is this book's shared answer key
for every calculation drill that needs a starting number.**

---

## A.1 The Plant — Calder Point Processing Complex

Calder Point Processing Complex is a fictional, mid-size hydroprocessing and treating
facility invented for this book. It runs three process units feeding the seven vessels
described below: a hydrotreating unit (feed knockout, reactor effluent exchange), an amine
treating unit (acid-gas contacting), a propane refrigeration/storage loop (cold service),
and a caustic-treating/sour-water package (aggressive, higher-corrosion-rate service). This
spread of services was chosen deliberately so the vessel roster below covers ordinary
carbon-steel general process service, a genuinely cold-service vessel, and a genuinely
aggressive-service vessel — the same spread of conditions an API 510 inspector encounters
across a real unit turnaround, without the numbers belonging to any real unit.

Calder Point's inspection program uses **condition-monitoring locations (CMLs)** at each
vessel exactly as Chapter 3 describes: fixed, marked points where thickness is read
repeatedly over time so the readings can be trusted as a true trend rather than a
comparison between two different, unmarked spots on the shell.

---

## A.2 The PressurePass Practice Joint-Efficiency Table

**what it is.** Chapter 2 teaches that a vessel's internal-pressure calculations need a
joint efficiency, **E**, selected by weld category and radiographic examination level, and
that the real value comes from an ASME VIII Div 1 table this book does not reproduce. The
table below is this book's own **invented stand-in** — the **PressurePass Practice
Joint-Efficiency Table** — built only so Practice Vessel File calculations have a labeled,
citable E value to select. It is **not** ASME Table UW-12, and its rows, row order, and
values were chosen independently of that table; do not carry any value below onto a real
exam or a real vessel.

| Practice category | RT basis (this table only) | E |
|---|---|---|
| Category I | Full radiography — entire butt-weld length examined | 1.00 |
| Category II | Spot radiography — butt weld examined at intervals | 0.90 |
| Category III | No radiography — full-penetration butt weld, no RT credit taken | 0.75 |
| Category IV | No radiography — minimal/single-welded joint, no backing | 0.65 |

**how to read this table.** Each vessel sheet below states which Practice category applies
and cites the resulting E directly — you will not need to re-derive E from weld type in
this appendix; that selection logic (and its own drill set) is Chapter 12 Station 2's job.
All seven vessels together use all four rows of this table at least once.

\newpage

## A.3 Vessel V-101 · No. 1 Feed Knockout Drum (D-101)

**Service.** Feed knockout ahead of the hydrotreating reactor charge pump — the plant's
plainest, most-cited vessel; use it as the baseline worked example before the more
unusual vessels later in this appendix.

**Orientation.** Vertical, ellipsoidal (2:1) top and bottom heads.

| Dimension | US customary | SI |
|---|---|---|
| Inside radius, R | 24.000 in | 609.6 mm |
| Inside diameter, D | 48.000 in | 1219.2 mm |
| Shell length, tangent-to-tangent | 10 ft | 3.048 m |
| Head type (both ends) | Ellipsoidal, 2:1 | Ellipsoidal, 2:1 |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 250 psig | 1723.7 kPa |
| Design temperature, T | 300 °F | 148.9 °C |
| Allowable stress, S (at design T) | 17,500 psi | 120.7 MPa |
| Joint efficiency, E | Category I — Full RT, **E = 1.00** | same |
| Corrosion allowance, CA | 0.125 in | 3.175 mm |
| Material | SA-516-70-style carbon steel (P-No. 1 family) | same |
| Nameplate MAWP (new/cold) | 360 psig | 2482.1 kPa |
| Nominal (as-built) thickness | 0.500 in | 12.700 mm |
| Year built | 2009 | — |

**Service history.** D-101 has run continuous feed-knockout service since 2009 with no
repairs or alterations on record. Two CMLs are tracked: CML-1 on the shell at the 90° girth
seam, and CML-2 at the top head apex.

**CML-1 (shell, girth seam @ 90°) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2009 (baseline) | 0.500 | 12.700 |
| 2014 | 0.475 | 12.065 |
| 2019 | 0.450 | 11.430 |
| 2024 | 0.425 | 10.795 |

**CML-2 (top head, apex) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2009 (baseline) | 0.500 | 12.700 |
| 2014 | 0.484 | 12.294 |
| 2019 | 0.467 | 11.862 |
| 2024 | 0.451 | 11.455 |

\newpage

## A.4 Vessel V-102 · Reactor Effluent Exchanger Shell (E-201 Shell)

**Service.** Shell side of the reactor effluent/feed exchanger — this book's horizontal,
exchanger-style vessel, included so calculation-bench drills are not all vertical drums.

**Orientation.** Horizontal, ellipsoidal (2:1) heads at both the channel end and the
floating-head end.

| Dimension | US customary | SI |
|---|---|---|
| Inside radius, R | 18.000 in | 457.2 mm |
| Inside diameter, D | 36.000 in | 914.4 mm |
| Shell length, tangent-to-tangent | 16 ft | 4.877 m |
| Head type (both ends) | Ellipsoidal, 2:1 | Ellipsoidal, 2:1 |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 400 psig | 2757.9 kPa |
| Design temperature, T | 450 °F | 232.2 °C |
| Allowable stress, S (at design T) | 15,000 psi | 103.4 MPa |
| Joint efficiency, E | Category II — Spot RT, **E = 0.90** | same |
| Corrosion allowance, CA | 0.0625 in | 1.588 mm |
| Material | SA-387-11-style low-alloy steel (P-No. 4 family) | same |
| Nameplate MAWP (new/cold) | 455 psig | 3137.1 kPa |
| Nominal (as-built) thickness | 0.625 in | 15.875 mm |
| Year built | 2012 | — |

**Service history.** E-201 shell has been in continuous reactor-effluent exchange service
since 2012. As a horizontal vessel, its bottom (6 o'clock) CML runs measurably faster than
its top (12 o'clock) CML — the shell's low point collects a thin water/solids layer between
turnarounds, an ordinary horizontal-vessel pattern worth noting for record-review drills.
Three CMLs are tracked: CML-1 (shell, 12 o'clock), CML-2 (shell, 6 o'clock, water-wetted),
and CML-3 (channel-end head).

**CML-1 (shell, top dead center, 12 o'clock) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2012 (baseline) | 0.625 | 15.875 |
| 2017 | 0.611 | 15.519 |
| 2021 | 0.599 | 15.215 |
| 2025 | 0.589 | 14.961 |

**CML-2 (shell, bottom, 6 o'clock, water-wetted) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2012 (baseline) | 0.625 | 15.875 |
| 2017 | 0.601 | 15.265 |
| 2021 | 0.582 | 14.783 |
| 2025 | 0.567 | 14.402 |

**CML-3 (channel-end head) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2012 (baseline) | 0.625 | 15.875 |
| 2017 | 0.605 | 15.367 |
| 2021 | 0.588 | 14.935 |
| 2025 | 0.574 | 14.580 |

\newpage

## A.5 Vessel V-103 · Amine Contactor Tower (T-301)

**Service.** Lean/rich amine contacting tower on the acid-gas treating unit — this book's
tall vertical vessel with a maintained liquid inventory, included to anchor the static-head
station.

**Orientation.** Vertical, tall column. Bottom head **hemispherical**, top head ellipsoidal
(2:1) — the one vessel in this appendix carrying a hemispherical head, mixed deliberately
with an ellipsoidal head on the same vessel.

| Dimension | US customary | SI |
|---|---|---|
| Inside radius, R | 30.000 in | 762.0 mm |
| Inside diameter, D | 60.000 in | 1524.0 mm |
| Shell length, tangent-to-tangent | 40 ft | 12.192 m |
| Bottom head type | Hemispherical | Hemispherical |
| Top head type | Ellipsoidal, 2:1 | Ellipsoidal, 2:1 |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 185 psig | 1275.5 kPa |
| Design temperature, T | 250 °F | 121.1 °C |
| Allowable stress, S (at design T) | 16,200 psi | 111.7 MPa |
| Joint efficiency, E | Category I — Full RT, **E = 1.00** | same |
| Corrosion allowance, CA | 0.125 in | 3.175 mm |
| Material | SA-516-70-style carbon steel (P-No. 1 family) | same |
| Nameplate MAWP (new/cold) | 265 psig | 1827.1 kPa |
| Nominal (as-built) thickness | 0.500 in | 12.700 mm |
| Year built | 2011 | — |

**Static-head data (for Station 3 practice).** T-301 normally carries a maintained amine
liquid level of **14 ft (4.267 m)** above the bottom tangent line, with a lean/rich amine
solution specific gravity of **SG = 1.02**. This adds a static (hydrostatic) pressure
component at the bottom of the tower, on top of the vapor-space design pressure — see the
VALUES-INDEX for the worked static-head figure.

**Service history.** T-301 has run continuous amine service since 2011. Two CMLs are
tracked: CML-1 on the shell's lower course (below the normal liquid level, where amine
solution contact is continuous) and CML-2 on the bottom hemispherical head.

**CML-1 (shell, lower course) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2011 (baseline) | 0.500 | 12.700 |
| 2016 | 0.486 | 12.344 |
| 2021 | 0.4735 | 12.027 |
| 2025 | 0.463 | 11.760 |

**CML-2 (bottom hemispherical head) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2011 (baseline) | 0.500 | 12.700 |
| 2016 | 0.492 | 12.497 |
| 2021 | 0.485 | 12.319 |
| 2025 | 0.479 | 12.167 |

\newpage

## A.6 Vessel V-104 · Propane Feed Drum (D-104)

**Service.** Propane refrigerant feed drum on the plant's refrigeration loop — this book's
cold-service vessel, included to anchor impact-test-exemption/MDMT record-review drills.

**Orientation.** Horizontal, ellipsoidal (2:1) heads.

| Dimension | US customary | SI |
|---|---|---|
| Inside radius, R | 15.000 in | 381.0 mm |
| Inside diameter, D | 30.000 in | 762.0 mm |
| Shell length, tangent-to-tangent | 15 ft | 4.572 m |
| Head type (both ends) | Ellipsoidal, 2:1 | Ellipsoidal, 2:1 |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 280 psig | 1930.5 kPa |
| Design temperature, T (upper, normal operation) | 100 °F | 37.8 °C |
| Minimum design metal temperature, MDMT | −20 °F | −28.9 °C |
| Allowable stress, S (at design T) | 16,700 psi | 115.1 MPa |
| Joint efficiency, E | Category III — No RT, **E = 0.75** | same |
| Corrosion allowance, CA | 0.0625 in | 1.588 mm |
| Material | SA-333-6-style fine-grain, low-temperature-practice carbon steel (P-No. 1 family) | same |
| Nameplate MAWP (new/cold) | 355 psig | 2447.6 kPa |
| Nominal (as-built) thickness | 0.4375 in | 11.113 mm |
| Year built | 2014 | — |

**Cold-service / MDMT data (for Station 6 practice).** D-104's stamped MDMT of **−20 °F
(−28.9 °C)** reflects the coldest metal temperature the vessel is expected to see, driven
by the propane refrigeration loop's normal low-temperature operating swing rather than by
ambient conditions alone. The original fabrication records on file at Calder Point show the
plate material was impact-tested (Charpy V-notch, per the original U-1 data report) down to
**−50 °F (−45.6 °C)** — 30 °F (16.7 °C) of margin below the stamped MDMT. This drum is
built so a record-review or impact-exemption drill can be worked either from the governing
thickness/MDMT pairing or from the on-file impact-test margin, without this appendix
pre-deciding which lookup path Chapter 12b's exemption-logic drill uses.

**Service history.** D-104 has run continuous propane refrigerant feed service since 2014,
with no repairs or alterations on record. Two CMLs are tracked: CML-1 on the shell and
CML-2 on a head.

**CML-1 (shell, top) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2014 (baseline) | 0.4375 | 11.113 |
| 2019 | 0.4175 | 10.605 |
| 2023 | 0.4015 | 10.198 |
| 2025 | 0.3935 | 9.995 |

**CML-2 (head) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2014 (baseline) | 0.4375 | 11.113 |
| 2019 | 0.4225 | 10.732 |
| 2023 | 0.4105 | 10.427 |
| 2025 | 0.4045 | 10.274 |

\newpage

## A.7 Vessel V-105 · Caustic Wash Drum (D-105)

**Service.** Caustic wash drum on the treating unit — this book's **short-remaining-life**
vessel, included to anchor interval-shortening drills; its governing CML runs a visibly
higher corrosion rate than any other vessel in this appendix.

**Orientation.** Vertical, ellipsoidal (2:1) heads.

| Dimension | US customary | SI |
|---|---|---|
| Inside radius, R | 20.000 in | 508.0 mm |
| Inside diameter, D | 40.000 in | 1016.0 mm |
| Shell length, tangent-to-tangent | 8 ft | 2.438 m |
| Head type (both ends) | Ellipsoidal, 2:1 | Ellipsoidal, 2:1 |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 150 psig | 1034.2 kPa |
| Design temperature, T | 200 °F | 93.3 °C |
| Allowable stress, S (at design T) | 15,800 psi | 108.9 MPa |
| Joint efficiency, E | Category I — Full RT, **E = 1.00** | same |
| Corrosion allowance, CA | 0.125 in | 3.175 mm |
| Material | SA-516-70-style carbon steel (P-No. 1 family) | same |
| Nameplate MAWP (new/cold) | 290 psig | 1999.5 kPa |
| Nominal (as-built) thickness | 0.375 in | 9.525 mm |
| Year built | 2015 | — |

**Service history.** D-105 has run continuous caustic wash service since 2015. Its shell
CML (CML-1) shows a markedly faster wear rate than its head CML (CML-2) — a realistic
pattern for a wash vessel whose shell sees continuous caustic-solution contact at the
liquid line while the head sees intermittent vapor-space exposure. CML-1 is this appendix's
governing short-remaining-life location; see the VALUES-INDEX for the worked remaining-life
figure that should drive an interval-shortening drill.

**CML-1 (shell, lower course) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2015 (baseline) | 0.375 | 9.525 |
| 2019 | 0.315 | 8.001 |
| 2023 | 0.255 | 6.477 |
| 2025 | 0.225 | 5.715 |

**CML-2 (bottom head) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2015 (baseline) | 0.375 | 9.525 |
| 2019 | 0.335 | 8.509 |
| 2023 | 0.295 | 7.493 |
| 2025 | 0.275 | 6.985 |

\newpage

## A.8 Vessel V-106 · Sour Water Stripper Reflux Drum (D-106)

**Service.** Reflux drum on the sour-water stripper — a general-purpose vessel included for
joint-efficiency variety and additional dual-unit t-required/MAWP practice.

**Orientation.** Horizontal, ellipsoidal (2:1) heads.

| Dimension | US customary | SI |
|---|---|---|
| Inside radius, R | 16.000 in | 406.4 mm |
| Inside diameter, D | 32.000 in | 812.8 mm |
| Shell length, tangent-to-tangent | 12 ft | 3.658 m |
| Head type (both ends) | Ellipsoidal, 2:1 | Ellipsoidal, 2:1 |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 175 psig | 1206.6 kPa |
| Design temperature, T | 225 °F | 107.2 °C |
| Allowable stress, S (at design T) | 17,200 psi | 118.6 MPa |
| Joint efficiency, E | Category II — Spot RT, **E = 0.90** | same |
| Corrosion allowance, CA | 0.125 in | 3.175 mm |
| Material | SA-516-70-style carbon steel (P-No. 1 family) | same |
| Nameplate MAWP (new/cold) | 295 psig | 2034.0 kPa |
| Nominal (as-built) thickness | 0.3125 in | 7.938 mm |
| Year built | 2013 | — |

**Service history.** D-106 has run continuous sour-water stripper reflux service since
2013, with a steady, unremarkable corrosion trend at both tracked CMLs.

**CML-1 (shell) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2013 (baseline) | 0.3125 | 7.938 |
| 2018 | 0.2975 | 7.557 |
| 2022 | 0.2855 | 7.252 |
| 2025 | 0.2765 | 7.023 |

**CML-2 (head) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2013 (baseline) | 0.3125 | 7.938 |
| 2018 | 0.3025 | 7.684 |
| 2022 | 0.2945 | 7.480 |
| 2025 | 0.2885 | 7.328 |

\newpage

## A.9 Vessel V-107 · Slop Oil Surge Drum (D-107)

**Service.** Slop oil surge drum — this appendix's lowest-joint-efficiency vessel,
included so the Practice Joint-Efficiency Table's Category IV row has a citable example.

**Orientation.** Vertical, ellipsoidal (2:1) heads.

| Dimension | US customary | SI |
|---|---|---|
| Inside radius, R | 21.000 in | 533.4 mm |
| Inside diameter, D | 42.000 in | 1066.8 mm |
| Shell length, tangent-to-tangent | 9 ft | 2.743 m |
| Head type (both ends) | Ellipsoidal, 2:1 | Ellipsoidal, 2:1 |

| Design basis | US customary | SI |
|---|---|---|
| Design pressure, P | 125 psig | 861.8 kPa |
| Design temperature, T | 150 °F | 65.6 °C |
| Allowable stress, S (at design T) | 13,800 psi | 95.1 MPa |
| Joint efficiency, E | Category IV — Minimal, no RT, **E = 0.65** | same |
| Corrosion allowance, CA | 0.125 in | 3.175 mm |
| Material | SA-516-70-style carbon steel (P-No. 1 family) | same |
| Nameplate MAWP (new/cold) | 180 psig | 1241.1 kPa |
| Nominal (as-built) thickness | 0.4375 in | 11.113 mm |
| Year built | 2010 | — |

**Service history.** D-107 has run continuous slop-oil surge service since 2010, with a
steady corrosion trend at both tracked CMLs.

**CML-1 (shell) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2010 (baseline) | 0.4375 | 11.113 |
| 2015 | 0.4075 | 10.351 |
| 2020 | 0.3775 | 9.589 |
| 2025 | 0.3475 | 8.826 |

**CML-2 (head) — thickness survey**

| Date | Reading, in | Reading, mm |
|---|---|---|
| 2010 (baseline) | 0.4375 | 11.113 |
| 2015 | 0.4175 | 10.605 |
| 2020 | 0.3975 | 10.097 |
| 2025 | 0.3775 | 9.589 |

\newpage

## A.10 Vessel Roster — Quick Index

| Vessel | Service | Orientation | Heads |
|---|---|---|---|
| V-101 D-101 | Feed knockout | Vertical | Ellipsoidal/Ellipsoidal |
| V-102 E-201 Shell | Reactor effluent exchanger | Horizontal | Ellipsoidal/Ellipsoidal |
| V-103 T-301 | Amine contactor tower | Vertical | Hemispherical/Ellipsoidal |
| V-104 D-104 | Propane feed drum | Horizontal | Ellipsoidal/Ellipsoidal |
| V-105 D-105 | Caustic wash drum | Vertical | Ellipsoidal/Ellipsoidal |
| V-106 D-106 | SWS reflux drum | Horizontal | Ellipsoidal/Ellipsoidal |
| V-107 D-107 | Slop oil surge drum | Vertical | Ellipsoidal/Ellipsoidal |

| Vessel | E | Notes |
|---|---|---|
| V-101 D-101 | 1.00 | Baseline; clean 5 mil/yr corrosion rate |
| V-102 E-201 Shell | 0.90 | Exchanger-style; top-vs-bottom wear contrast |
| V-103 T-301 | 1.00 | Static-head data (level + SG) |
| V-104 D-104 | 0.75 | Cold service; MDMT −20 °F data |
| V-105 D-105 | 1.00 | Short remaining life (~2.3 yr governing CML) |
| V-106 D-106 | 0.90 | General-purpose; steady trend |
| V-107 D-107 | 0.65 | Lowest-E vessel in the roster |

\newpage

<!-- VALUES-INDEX
Calder Point Processing Complex — Practice Vessel File — canonical values and derived
arithmetic for every vessel in this appendix. Every "(Practice Vessel File)" drill in this
book (Ch 12/12b calculation-bench worked examples and drill keys, and any future sim-exam
item) must match these exact figures; do not invent new Practice Vessel File values
elsewhere. All arithmetic below was run through and cross-checked with a standalone Python
script (see Task 8 report for full script output). Conversions used throughout: 1 in =
25.4 mm; 1 psi = 6.894757 kPa = 0.00689476 MPa; 1 ft = 0.3048 m; deg C = (deg F - 32) * 5/9.
Formulas used only to derive these numbers (never taught as code content in this file):
  cylindrical shell:    t = P*R/(S*E-0.6*P)      MAWP = S*E*t/(R+0.6*t)
  2:1 ellipsoidal head: t = P*D/(2*S*E-0.2*P)     MAWP = 2*S*E*t/(D+0.2*t)
  hemispherical head:   t = P*R/(2*S*E-0.2*P)     MAWP = 2*S*E*t/(R+0.2*t)
Per-CML corrosion rate = (earlier reading - later reading) * 1000 / (years elapsed),
in mils/yr. Remaining life = (latest reading - t_required) * 1000 / long-term average
corrosion rate, in years, using t_required computed at the vessel's stated design
pressure/S/E (the governing "nameplate condition" required thickness, no CA subtracted).

practice_joint_efficiency_table:
  Category I  (Full RT):                E = 1.00
  Category II (Spot RT):                 E = 0.90
  Category III (No RT, full-pen butt):   E = 0.75
  Category IV (No RT, minimal/no backing): E = 0.65
  NOTE: this is the PressurePass-original practice table, not ASME Table UW-12; the specific
  values 0.90/0.75 were chosen to be distinct from any real code table's values.

===============================================================================
V-101 -- No. 1 Feed Knockout Drum (D-101) -- built 2009
===============================================================================
inputs: R=24.000 in (609.60 mm); D=48.000 in (1219.20 mm); P=250 psig (1723.7 kPa);
  T=300 F (148.9 C); S=17,500 psi (120.7 MPa); E=1.00 (Category I, Full RT);
  CA=0.125 in (3.175 mm); t_nominal=0.500 in (12.700 mm); material SA-516-70-style CS,
  P-No.1; year built 2009.
t_required, shell = P*R/(S*E-0.6P) = (250*24)/(17500*1.00-0.6*250) = 6000/17350
  = 0.34582 in (8.784 mm)
t_required, ellipsoidal head = P*D/(2SE-0.2P) = (250*48)/(2*17500*1.00-0.2*250)
  = 12000/34950 = 0.34335 in (8.721 mm)
  -> shell governs (larger t_required of the two)
check: t_nominal - CA = 0.500-0.125 = 0.375 in >= 0.34582 in (shell) and >= 0.34335 in
  (head) -> TRUE, as-built thickness carries full stated CA above minimum
MAWP at t_nominal: shell = S*E*t/(R+0.6t) = (17500*1.00*0.500)/(24+0.6*0.500)
  = 8750/24.300 = 360.08 psig; head = 2SEt/(D+0.2t) = (2*17500*1.00*0.500)/(48+0.2*0.500)
  = 17500/48.100 = 363.83 psig -> shell governs, lower value
NAMEPLATE MAWP = 360 psig (2482.1 kPa) [360.08 rounded down to nearest 5 psig, conservative]
CML-1 (shell, girth seam @ 90deg): readings 2009=0.500in, 2014=0.475in, 2019=0.450in,
  2024=0.425in
  rate 2009-2014 = (0.500-0.475)*1000/5 = 5.000 mil/yr
  rate 2014-2019 = (0.475-0.450)*1000/5 = 5.000 mil/yr
  rate 2019-2024 = (0.450-0.425)*1000/5 = 5.000 mil/yr
  -> CLEAN 5.000 mil/yr at every interval (Station 1 anchor vessel)
  remaining life = (0.425-0.34582)*1000/5.000 = 0.07918*1000/5.000 = 15.84 yr
    (retirement ~2039-2040 at this rate if unchanged)
CML-2 (top head, apex): readings 2009=0.500in, 2014=0.484in, 2019=0.467in, 2024=0.451in
  rate 2009-2014 = (0.500-0.484)*1000/5 = 3.200 mil/yr
  rate 2014-2019 = (0.484-0.467)*1000/5 = 3.400 mil/yr
  rate 2019-2024 = (0.467-0.451)*1000/5 = 3.200 mil/yr
  long-term avg (2009-2024) = (0.500-0.451)*1000/15 = 3.267 mil/yr
  remaining life = (0.451-0.34335)*1000/3.267 = 0.10765*1000/3.267 = 32.95 yr

===============================================================================
V-102 -- Reactor Effluent Exchanger Shell (E-201 Shell) -- built 2012
===============================================================================
inputs: R=18.000 in (457.20 mm); D=36.000 in (914.40 mm); P=400 psig (2757.9 kPa);
  T=450 F (232.2 C); S=15,000 psi (103.4 MPa); E=0.90 (Category II, Spot RT);
  CA=0.0625 in (1.588 mm); t_nominal=0.625 in (15.875 mm); material SA-387-11-style
  low-alloy steel, P-No.4; year built 2012.
t_required, shell = (400*18)/(15000*0.90-0.6*400) = 7200/13260 = 0.54299 in (13.792 mm)
t_required, ellipsoidal head = (400*36)/(2*15000*0.90-0.2*400) = 14400/26920
  = 0.53492 in (13.587 mm)
  -> shell governs
check: t_nominal - CA = 0.625-0.0625 = 0.5625 in >= 0.54299 (shell) and >= 0.53492 (head)
  -> TRUE
MAWP at t_nominal: shell = (15000*0.90*0.625)/(18+0.6*0.625) = 8437.5/18.375 = 459.18 psig
  head = (2*15000*0.90*0.625)/(36+0.2*0.625) = 16875/36.125 = 467.13 psig -> shell governs
NAMEPLATE MAWP = 455 psig (3137.1 kPa) [459.18 rounded down to nearest 5 psig]
CML-1 (shell, 12 o'clock): readings 2012=0.625, 2017=0.611, 2021=0.599, 2025=0.589 (in)
  rate 2012-2017 = (0.625-0.611)*1000/5 = 2.800 mil/yr
  rate 2017-2021 = (0.611-0.599)*1000/4 = 3.000 mil/yr
  rate 2021-2025 = (0.599-0.589)*1000/4 = 2.500 mil/yr
  long-term avg (2012-2025) = (0.625-0.589)*1000/13 = 2.769 mil/yr
  remaining life = (0.589-0.54299)*1000/2.769 = 0.04601*1000/2.769 = 16.62 yr
CML-2 (shell, 6 o'clock, water-wetted): readings 2012=0.625, 2017=0.601, 2021=0.582,
  2025=0.567 (in)
  rate 2012-2017 = (0.625-0.601)*1000/5 = 4.800 mil/yr
  rate 2017-2021 = (0.601-0.582)*1000/4 = 4.750 mil/yr
  rate 2021-2025 = (0.582-0.567)*1000/4 = 3.750 mil/yr
  long-term avg (2012-2025) = (0.625-0.567)*1000/13 = 4.462 mil/yr
  remaining life = (0.567-0.54299)*1000/4.462 = 0.02401*1000/4.462 = 5.38 yr
  -> governing CML for V-102 (bottom, water-wetted location wears fastest, as expected
  on a horizontal vessel)
CML-3 (channel-end head): readings 2012=0.625, 2017=0.605, 2021=0.588, 2025=0.574 (in)
  rate 2012-2017 = (0.625-0.605)*1000/5 = 4.000 mil/yr
  rate 2017-2021 = (0.605-0.588)*1000/4 = 4.250 mil/yr
  rate 2021-2025 = (0.588-0.574)*1000/4 = 3.500 mil/yr
  long-term avg (2012-2025) = (0.625-0.574)*1000/13 = 3.923 mil/yr
  remaining life = (0.574-0.53492)*1000/3.923 = 0.03908*1000/3.923 = 9.96 yr

===============================================================================
V-103 -- Amine Contactor Tower (T-301) -- built 2011
===============================================================================
inputs: R=30.000 in (762.00 mm); D=60.000 in (1524.00 mm); P=185 psig (1275.5 kPa);
  T=250 F (121.1 C); S=16,200 psi (111.7 MPa); E=1.00 (Category I, Full RT);
  CA=0.125 in (3.175 mm); t_nominal=0.500 in (12.700 mm); material SA-516-70-style CS,
  P-No.1; bottom head hemispherical, top head ellipsoidal 2:1; year built 2011.
t_required, shell = (185*30)/(16200*1.00-0.6*185) = 5550/16089 = 0.34496 in (8.762 mm)
t_required, hemispherical bottom head = P*R/(2SE-0.2P) = (185*30)/(2*16200*1.00-0.2*185)
  = 5550/32363 = 0.17149 in (4.356 mm)
  -> shell governs (hemispherical head requires much less thickness than the shell for
  the same P, R, S, E -- the arithmetic reason hemispherical heads are the strongest
  practical head shape)
check: t_nominal - CA = 0.500-0.125 = 0.375 in >= 0.34496 (shell) and >= 0.17149 (head)
  -> TRUE
MAWP at t_nominal: shell = (16200*1.00*0.500)/(30+0.6*0.500) = 8100/30.300 = 267.33 psig
  hemispherical head = (2*16200*1.00*0.500)/(30+0.2*0.500) = 16200/30.100 = 538.21 psig
  -> shell governs by a wide margin
NAMEPLATE MAWP = 265 psig (1827.1 kPa) [267.33 rounded down to nearest 5 psig]
STATIC HEAD (Station 3 data): liquid level = 14 ft (4.267 m) above bottom tangent line;
  amine solution SG = 1.02
  P_static = 0.433 psi/ft * SG * height = 0.433 * 1.02 * 14 = 6.1832 psig (approx. 6.18
    psig once rounded to hundredths)
  SI check: kPa/m-per-unit-SG = SG * 9.81 = 1.02*9.81 = 10.0062 kPa/m; height in m =
    14*0.3048 = 4.2672 m; P_static = 10.0062*4.2672 = 42.698 kPa
    cross-check via unit conversion: 6.1832 psig * 6.894757 = 42.632 kPa (both routes
    agree to within rounding, as expected)
CML-1 (shell, lower course): readings 2011=0.500, 2016=0.486, 2021=0.4735, 2025=0.463 (in)
  rate 2011-2016 = (0.500-0.486)*1000/5 = 2.800 mil/yr
  rate 2016-2021 = (0.486-0.4735)*1000/5 = 2.500 mil/yr
  rate 2021-2025 = (0.4735-0.463)*1000/4 = 2.625 mil/yr
  long-term avg (2011-2025) = (0.500-0.463)*1000/14 = 2.643 mil/yr
  remaining life = (0.463-0.34496)*1000/2.643 = 0.11804*1000/2.643 = 44.66 yr
CML-2 (bottom hemispherical head): readings 2011=0.500, 2016=0.492, 2021=0.485,
  2025=0.479 (in)
  rate 2011-2016 = (0.500-0.492)*1000/5 = 1.600 mil/yr
  rate 2016-2021 = (0.492-0.485)*1000/5 = 1.400 mil/yr
  rate 2021-2025 = (0.485-0.479)*1000/4 = 1.500 mil/yr
  long-term avg (2011-2025) = (0.500-0.479)*1000/14 = 1.500 mil/yr
  remaining life = (0.479-0.17149)*1000/1.500 = 0.30751*1000/1.500 = 205.01 yr

===============================================================================
V-104 -- Propane Feed Drum (D-104) -- built 2014
===============================================================================
inputs: R=15.000 in (381.00 mm); D=30.000 in (762.00 mm); P=280 psig (1930.5 kPa);
  T(upper)=100 F (37.8 C); MDMT=-20 F (-28.9 C); S=16,700 psi (115.1 MPa); E=0.75
  (Category III, No RT); CA=0.0625 in (1.588 mm); t_nominal=0.4375 in (11.113 mm);
  material SA-333-6-style fine-grain low-temperature-practice CS, P-No.1; impact-tested
  per original U-1 data report to -50 F (-45.6 C); year built 2014.
t_required, shell = (280*15)/(16700*0.75-0.6*280) = 4200/12357 = 0.33989 in (8.633 mm)
t_required, ellipsoidal head = (280*30)/(2*16700*0.75-0.2*280): 2*16700*0.75=25050;
  0.2*280=56; 25050-56=24994; 8400/24994 = 0.33608 in (8.536 mm)
  -> shell governs
check: t_nominal - CA = 0.4375-0.0625 = 0.375 in >= 0.33989 (shell) and >= 0.33608
  (head) -> TRUE
MAWP at t_nominal: shell = (16700*0.75*0.4375)/(15+0.6*0.4375) = 5479.6875/15.2625
  = 359.03 psig; head = (2*16700*0.75*0.4375)/(30+0.2*0.4375) = 10959.375/30.0875
  = 364.25 psig -> shell governs
NAMEPLATE MAWP = 355 psig (2447.6 kPa) [359.03 rounded down to nearest 5 psig]
MDMT margin: stamped MDMT -20 F (-28.9 C); on-file impact-test basis -50 F (-45.6 C);
  margin = 30 F (16.7 C) of impact-tested temperature below the stamped MDMT
CML-1 (shell, top): readings 2014=0.4375, 2019=0.4175, 2023=0.4015, 2025=0.3935 (in)
  rate 2014-2019 = (0.4375-0.4175)*1000/5 = 4.000 mil/yr
  rate 2019-2023 = (0.4175-0.4015)*1000/4 = 4.000 mil/yr
  rate 2023-2025 = (0.4015-0.3935)*1000/2 = 4.000 mil/yr
  -> CLEAN 4.000 mil/yr at every interval
  remaining life = (0.3935-0.33989)*1000/4.000 = 0.05361*1000/4.000 = 13.40 yr
CML-2 (head): readings 2014=0.4375, 2019=0.4225, 2023=0.4105, 2025=0.4045 (in)
  rate 2014-2019 = (0.4375-0.4225)*1000/5 = 3.000 mil/yr
  rate 2019-2023 = (0.4225-0.4105)*1000/4 = 3.000 mil/yr
  rate 2023-2025 = (0.4105-0.4045)*1000/2 = 3.000 mil/yr
  -> CLEAN 3.000 mil/yr at every interval
  remaining life = (0.4045-0.33608)*1000/3.000 = 0.06842*1000/3.000 = 22.81 yr

===============================================================================
V-105 -- Caustic Wash Drum (D-105) -- built 2015
===============================================================================
inputs: R=20.000 in (508.00 mm); D=40.000 in (1016.00 mm); P=150 psig (1034.2 kPa);
  T=200 F (93.3 C); S=15,800 psi (108.9 MPa); E=1.00 (Category I, Full RT);
  CA=0.125 in (3.175 mm); t_nominal=0.375 in (9.525 mm); material SA-516-70-style CS,
  P-No.1; year built 2015.
t_required, shell = (150*20)/(15800*1.00-0.6*150) = 3000/15710 = 0.19096 in (4.850 mm)
t_required, ellipsoidal head = (150*40)/(2*15800*1.00-0.2*150) = 6000/31570
  = 0.19005 in (4.827 mm)
  -> shell governs (barely)
check: t_nominal - CA = 0.375-0.125 = 0.250 in >= 0.19096 (shell) and >= 0.19005 (head)
  -> TRUE
MAWP at t_nominal: shell = (15800*1.00*0.375)/(20+0.6*0.375) = 5925/20.225 = 292.95 psig
  head = (2*15800*1.00*0.375)/(40+0.2*0.375) = 11850/40.075 = 295.70 psig -> shell governs
NAMEPLATE MAWP = 290 psig (1999.5 kPa) [292.95 rounded down to nearest 5 psig]
CML-1 (shell, lower course) -- SHORT-REMAINING-LIFE ANCHOR: readings 2015=0.375,
  2019=0.315, 2023=0.255, 2025=0.225 (in)
  rate 2015-2019 = (0.375-0.315)*1000/4 = 15.000 mil/yr
  rate 2019-2023 = (0.315-0.255)*1000/4 = 15.000 mil/yr
  rate 2023-2025 = (0.255-0.225)*1000/2 = 15.000 mil/yr
  -> CLEAN 15.000 mil/yr at every interval (deliberately aggressive rate)
  remaining life = (0.225-0.19096)*1000/15.000 = 0.03404*1000/15.000 = 2.27 yr
  -> SHORT remaining life; this is the governing CML for V-105 and should drive an
  interval-shortening drill (next inspection well inside the default interval, not at
  half the full calculated remaining life of a healthier CML)
CML-2 (bottom head): readings 2015=0.375, 2019=0.335, 2023=0.295, 2025=0.275 (in)
  rate 2015-2019 = (0.375-0.335)*1000/4 = 10.000 mil/yr
  rate 2019-2023 = (0.335-0.295)*1000/4 = 10.000 mil/yr
  rate 2023-2025 = (0.295-0.275)*1000/2 = 10.000 mil/yr
  -> CLEAN 10.000 mil/yr at every interval
  remaining life = (0.275-0.19005)*1000/10.000 = 0.08495*1000/10.000 = 8.49 yr

===============================================================================
V-106 -- Sour Water Stripper Reflux Drum (D-106) -- built 2013
===============================================================================
inputs: R=16.000 in (406.40 mm); D=32.000 in (812.80 mm); P=175 psig (1206.6 kPa);
  T=225 F (107.2 C); S=17,200 psi (118.6 MPa); E=0.90 (Category II, Spot RT);
  CA=0.125 in (3.175 mm); t_nominal=0.3125 in (7.938 mm); material SA-516-70-style CS,
  P-No.1; year built 2013.
t_required, shell = (175*16)/(17200*0.90-0.6*175) = 2800/15375 = 0.18211 in (4.626 mm)
t_required, ellipsoidal head = (175*32)/(2*17200*0.90-0.2*175) = 5600/30925
  = 0.18108 in (4.600 mm)
  -> shell governs
check: t_nominal - CA = 0.3125-0.125 = 0.1875 in >= 0.18211 (shell) and >= 0.18108
  (head) -> TRUE
MAWP at t_nominal: shell = (17200*0.90*0.3125)/(16+0.6*0.3125) = 4837.5/16.1875
  = 298.84 psig; head = (2*17200*0.90*0.3125)/(32+0.2*0.3125) = 9675/32.0625
  = 301.75 psig -> shell governs
NAMEPLATE MAWP = 295 psig (2034.0 kPa) [298.84 rounded down to nearest 5 psig]
CML-1 (shell): readings 2013=0.3125, 2018=0.2975, 2022=0.2855, 2025=0.2765 (in)
  rate 2013-2018 = (0.3125-0.2975)*1000/5 = 3.000 mil/yr
  rate 2018-2022 = (0.2975-0.2855)*1000/4 = 3.000 mil/yr
  rate 2022-2025 = (0.2855-0.2765)*1000/3 = 3.000 mil/yr
  -> CLEAN 3.000 mil/yr at every interval
  remaining life = (0.2765-0.18211)*1000/3.000 = 0.09439*1000/3.000 = 31.46 yr
CML-2 (head): readings 2013=0.3125, 2018=0.3025, 2022=0.2945, 2025=0.2885 (in)
  rate 2013-2018 = (0.3125-0.3025)*1000/5 = 2.000 mil/yr
  rate 2018-2022 = (0.3025-0.2945)*1000/4 = 2.000 mil/yr
  rate 2022-2025 = (0.2945-0.2885)*1000/3 = 2.000 mil/yr
  -> CLEAN 2.000 mil/yr at every interval
  remaining life = (0.2885-0.18108)*1000/2.000 = 0.10742*1000/2.000 = 53.71 yr

===============================================================================
V-107 -- Slop Oil Surge Drum (D-107) -- built 2010
===============================================================================
inputs: R=21.000 in (533.40 mm); D=42.000 in (1066.80 mm); P=125 psig (861.8 kPa);
  T=150 F (65.6 C); S=13,800 psi (95.1 MPa); E=0.65 (Category IV, minimal/no RT);
  CA=0.125 in (3.175 mm); t_nominal=0.4375 in (11.113 mm); material SA-516-70-style CS,
  P-No.1; year built 2010.
t_required, shell = (125*21)/(13800*0.65-0.6*125) = 2625/8895 = 0.29511 in (7.496 mm)
t_required, ellipsoidal head = (125*42)/(2*13800*0.65-0.2*125) = 5250/17915
  = 0.29305 in (7.443 mm)
  -> shell governs
check: t_nominal - CA = 0.4375-0.125 = 0.3125 in >= 0.29511 (shell) and >= 0.29305
  (head) -> TRUE
MAWP at t_nominal: shell = (13800*0.65*0.4375)/(21+0.6*0.4375) = 3924.375/21.2625
  = 184.57 psig; head = (2*13800*0.65*0.4375)/(42+0.2*0.4375) = 7848.75/42.0875
  = 186.49 psig -> shell governs
NAMEPLATE MAWP = 180 psig (1241.1 kPa) [184.57 rounded down to nearest 5 psig]
CML-1 (shell): readings 2010=0.4375, 2015=0.4075, 2020=0.3775, 2025=0.3475 (in)
  rate 2010-2015 = (0.4375-0.4075)*1000/5 = 6.000 mil/yr
  rate 2015-2020 = (0.4075-0.3775)*1000/5 = 6.000 mil/yr
  rate 2020-2025 = (0.3775-0.3475)*1000/5 = 6.000 mil/yr
  -> CLEAN 6.000 mil/yr at every interval
  remaining life = (0.3475-0.29511)*1000/6.000 = 0.05239*1000/6.000 = 8.73 yr
CML-2 (head): readings 2010=0.4375, 2015=0.4175, 2020=0.3975, 2025=0.3775 (in)
  rate 2010-2015 = (0.4375-0.4175)*1000/5 = 4.000 mil/yr
  rate 2015-2020 = (0.4175-0.3975)*1000/5 = 4.000 mil/yr
  rate 2020-2025 = (0.3975-0.3775)*1000/5 = 4.000 mil/yr
  -> CLEAN 4.000 mil/yr at every interval
  remaining life = (0.3775-0.29305)*1000/4.000 = 0.08445*1000/4.000 = 21.11 yr

END VALUES-INDEX -->
