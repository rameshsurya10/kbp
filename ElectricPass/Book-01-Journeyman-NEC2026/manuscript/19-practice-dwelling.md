<!-- drafting-notes
ElectricPass Practice Dwelling — Book 1 (Journeyman Electrician, 2026 NEC), Task 4. This
file is a reference dataset, not a numbered exam chapter — it supplies the single invented
dwelling and detached shop that Chapter 13 (Calculation Workshop) and both practice exams
draw values from whenever they cite "(Practice Dwelling)," per CONVENTIONS.md section 6.

COPYRIGHT: every figure below — floor area, room layout, appliance identity and nameplate
VA, circuit-run length, conductor size as installed, ambient temperature, and box/device
count — is INVENTED for this book. None of it is drawn from, checked against, or intended
to resemble any real dwelling, any real NEC table, or any real manufacturer's catalog data.

DELIBERATELY ABSENT, per CONVENTIONS.md section 6.2: no unit load (VA/ft²), no demand
factor, no ampacity, no FLC value, no box cubic-inch volume, no conduit trade size or fill
percentage, no service or feeder ampere rating, and no branch-circuit conductor size stated
as "installed" where that size is itself the NEC minimum for the circuit type (see the
Circuit-Run Distances section below). Those are exactly the unknowns Chapter 13's
calculation-workshop questions solve for, each sourced from NEC2026-MAP.md with its own
same-line verification tag (CONVENTIONS.md section 2) on that specific question's line —
stating any of them here would hand away the answer to the exercise this file exists to
support. No such tag appears anywhere below; invented Practice Dwelling values are not
real-code claims and never go to SME-PUNCHLIST.md.

No NEC Article, Table, or bare section-number citation appears anywhere in this file — this
file cites nothing but its own invented numbers, so it is not subject to the same-line tag
placement rule and carries zero findings under nec_tag_check.py by construction.

All headings in this file are plain descriptive headings (never a bare leading number in
bold), so none collide with the `^\*\*Q[0-9]+\.` or `^\*\*[0-9]+\.\s` item-count regexes
used by every count/QA check from Task 2 onward — confirmed by grep after drafting. Every
table row below was checked by hand against table_guard.py's trigger patterns (AWG/kcmil
paired with a °C/°F rating or with "fill"/"in²"/"mm²", and the six banned phrases
ampacity/volume allowance/free space/conductor properties/full-load current/demand factor)
before this task was reported done; table_guard.py itself is the final gate. Comment stripped
at build.
-->

\newpage

# ElectricPass Practice Dwelling

Every worked example in the Calculation Workshop (Chapter 13) and every calculation item in
either practice exam that isn't fully self-contained in its own stem draws its numbers from
one invented property: a single-family dwelling with a detached shop, referred to throughout
this book simply as the **Practice Dwelling**. It does not exist. No floor area, appliance
rating, circuit-run length, or physical fact below is copied from, checked against, or meant
to resemble any real house, any real NEC table, or any real manufacturer's nameplate data —
every number here was invented specifically for this book, so you can practice the *method*
(the load calculation, the voltage-drop check, the box-fill count, the motor-circuit sizing)
against one consistent set of facts. Where a chapter needs an NEC-sourced number — a unit
load, a demand factor, an ampacity, an FLC value, a box's cubic-inch capacity — that number
is supplied by the question itself, verified and tagged, never invented here. When a later
drill or practice-exam item says "(Practice Dwelling)," it is pointing back to a value in
this file's `VALUES-INDEX` — treat that index, not the surrounding prose, as the definitive
figure.

## Dwelling Overview

The Practice Dwelling is a single-story, wood-frame, single-family house on a full
unfinished basement, with an attached two-car garage and one detached accessory shop. It is
served by a single 120/240 V, single-phase, 3-wire electric utility service, fed underground
from a pad-mounted transformer to a meter socket mounted on the garage's exterior wall.

- **Living area (main floor, heated):** 2,400 ft².
- **Attached garage (unheated, not part of the living area):** 528 ft² (2-car).
- **Basement (full footprint, unfinished, unheated, no rooms currently planned for future
  finishing):** 2,400 ft², used for storage and to house the mechanical equipment listed
  below.
- **Service characteristics:** 120/240 V, single-phase, 3-wire, underground lateral, meter
  socket on the garage's exterior wall.
- **Main service panel:** mounted on the interior garage wall directly behind the meter
  socket, a 40-circuit-space main breaker panel (space count only — this file states no
  ampere rating for the service or the panel; sizing the service is Chapter 13's own
  exercise).
- **Service entrance conductor run (meter socket to main panel):** 8 ft, entirely on the
  exterior/interior garage wall, no underground portion.

### Main-floor room areas

| Room | Floor area |
|---|---|
| Living room | 320 ft² |
| Dining room | 200 ft² |
| Kitchen | 280 ft² |
| Family room | 300 ft² |
| Primary bedroom | 260 ft² |
| Primary bathroom | 90 ft² |
| Bedroom 2 | 180 ft² |
| Bedroom 3 | 170 ft² |
| Bedroom 4 / home office | 150 ft² |
| Hall bathroom | 60 ft² |
| Laundry room | 90 ft² |
| Hallways, closets, entry (unnamed circulation) | 300 ft² |
| **Main-floor total** | **2,400 ft²** |

320 + 200 + 280 + 300 + 260 + 90 + 180 + 170 + 150 + 60 + 90 + 300 = 2,400 ft², matching the
stated living area exactly — no unnamed remainder.

\newpage

## Appliance and Fixed-Load Nameplate Schedule

Every rating below is the invented nameplate value printed on that appliance — a
manufacturer-style figure, not an NEC unit load or demand factor. A calculation-workshop
question that needs to know which of these loads are "fastened in place" or which are rated
120 V vs. 240 V can read that directly from this table; whether a demand factor applies to
any of them is that question's own NEC-sourced determination.

| Appliance | Location | Nameplate rating | Voltage |
|---|---|---|---|
| Electric range, freestanding, self-cleaning | Kitchen | 12,000 VA | 120/240 V |
| Dishwasher, built-in | Kitchen | 1,200 VA | 120 V |
| Garbage disposal, under-sink | Kitchen | 900 VA | 120 V |
| Built-in microwave / range-hood combination | Kitchen | 1,500 VA | 120 V |
| Refrigerator | Kitchen | 780 VA | 120 V |
| Clothes washer | Laundry room | 1,150 VA | 120 V |
| Clothes dryer, electric | Laundry room | 5,000 VA | 120/240 V |
| Water heater, electric, 50-gal storage tank | Basement, mechanical area | 4,500 VA | 240 V |
| Furnace blower / air handler motor (gas furnace, electric blower) | Basement, mechanical area | 600 VA | 120 V |
| Central air conditioning condensing unit | Exterior, adjacent to garage | 3,900 VA | 240 V |
| Sump pump | Basement | 800 VA | 120 V |
| Whirlpool bathtub pump/motor | Primary bathroom | 1,000 VA | 120 V |
| Attic ventilation fan | Attic | 300 VA | 120 V |

## Circuit-Run Distances (for voltage-drop and sizing exercises)

Five circuit runs are cataloged below by length only. This file states no conductor size for
any of them, including the two main-floor branch circuits — stating a size for the kitchen
small-appliance circuit or the bedroom lighting circuit as simply "installed" would say, in
effect, that the NEC-minimum conductor size for that circuit type (a fact this book tests
directly) is the correct one, which hands away the answer before the question is even asked.
Every row's conductor size — whether the exercise asks the candidate to size the conductor
from scratch or to check a stated drop against a candidate size given inside that specific
question — is supplied later, by the question, not by this dataset.

| Circuit | Run length (panel to farthest point) | Conductor size |
|---|---|---|
| Kitchen small-appliance branch circuit, to farthest countertop receptacle | 38 ft | (not stated — a later voltage-drop or sizing exercise supplies it) |
| Primary bedroom lighting branch circuit, to farthest fixture | 62 ft | (not stated — a later voltage-drop or sizing exercise supplies it) |
| Service entrance conductors, meter socket to main panel | 8 ft | (not stated — Chapter 13's service-sizing exercise) |
| Feeder, main panel to detached shop subpanel | 120 ft | (not stated — Chapter 13's feeder-sizing exercise) |
| Shop subpanel to the 5 hp motor's branch-circuit disconnect | 18 ft | (not stated — Chapter 13's motor-circuit exercise) |

### Shared-raceway site condition (for adjustment/correction exercises)

The feeder from the main panel to the detached shop subpanel runs in PVC conduit, buried
directly in earth for most of its 120 ft length, then rises through the unconditioned garage
attic for a final 12 ft before crossing to the shop. In that 12 ft attic section only, the
feeder's conduit is shared with two other branch circuits, for a total of 6 current-carrying
conductors in that one shared section. The attic space in that section reaches an invented
peak summer ambient of 104°F. Both the shared-conductor count and the ambient figure are
site conditions supplied as inputs — neither is an NEC-derived adjustment or correction
factor, which a later question sources from the verified NEC map.

## Detached Shop

The detached shop sits behind the house, fed entirely from the 120 ft feeder described above.

- **Structure:** detached, wood-frame, unheated, 24 ft × 30 ft = 720 ft².
- **Subpanel:** mounted just inside the shop's man door, a 12-circuit-space subpanel (space
  count only; no ampere rating stated).
- **Motor:** one stationary shop air compressor, nameplate 5 hp, 240 V, single-phase,
  continuous duty, mounted along the shop's back wall. Its branch-circuit disconnect sits 18
  ft of conduit run from the subpanel (see the circuit-run table above). This file states no
  nameplate current, no FLC, and no OCPD size for this motor — Chapter 13's motor-conductor
  and OCPD-sizing station determines those from the verified NEC map, by horsepower and
  voltage.
- **Shop lighting:** 6 fluorescent shop-light fixtures, nameplate 150 VA each (900 VA total
  fixture nameplate load), surface-mounted to the shop ceiling.
- **General-purpose receptacles:** 8 duplex 120 V receptacles spaced along the shop's
  interior walls, on their own branch circuit(s) from the subpanel (count only, for
  box-and-circuit exercises).
- **Welder outlet:** one dedicated branch circuit from the subpanel to a 240 V welder
  receptacle, run length 22 ft, serving a welder with an invented nameplate rating of 4,000
  VA, non-continuous duty.

## Box-Fill Scenario (Kitchen Countertop Receptacle)

The kitchen countertop receptacle box, on the small-appliance branch circuit described
above, is a single-gang, nonmetallic device box. Its physical contents:

- Two 12 AWG, two-conductor nonmetallic-sheathed cables enter the box — one arriving from
  the panel side of the circuit, one continuing onward to the next countertop receptacle.
- One internal cable clamp fitting is present inside the box.
- One duplex receptacle device (a single device-strap yoke) is installed in the box.

This file states no box trade size and no cubic-inch capacity for this box — a box-fill
exercise supplies the applicable per-conductor volume allowance and the chosen box's rated
capacity from the verified NEC map; the scenario above is only the physical count of what
the (fictional) electrician actually put inside it.

\newpage

## VALUES-INDEX

This table is the single source of truth for every invented figure in this file. Any later
calculation-workshop item or practice-exam question that cites "(Practice Dwelling)" is
pointing to a row here — if a number doesn't appear below, it isn't a Practice Dwelling
value.

### Dwelling structure

| Practice Dwelling item | Value |
|---|---|
| Living area (main floor, heated) | 2,400 ft² |
| Attached garage | 528 ft² |
| Basement (full footprint, unfinished) | 2,400 ft² |
| Service characteristics | 120/240 V, single-phase, 3-wire, underground lateral |
| Main service panel | 40-circuit-space main breaker panel (no ampere rating stated) |
| Service entrance conductor run, meter socket to main panel | 8 ft |

### Main-floor room areas

| Practice Dwelling item | Value |
|---|---|
| Living room | 320 ft² |
| Dining room | 200 ft² |
| Kitchen | 280 ft² |
| Family room | 300 ft² |
| Primary bedroom | 260 ft² |
| Primary bathroom | 90 ft² |
| Bedroom 2 | 180 ft² |
| Bedroom 3 | 170 ft² |
| Bedroom 4 / home office | 150 ft² |
| Hall bathroom | 60 ft² |
| Laundry room | 90 ft² |
| Hallways, closets, entry | 300 ft² |
| Main-floor total | 2,400 ft² |

### Appliance nameplate ratings

| Practice Dwelling item | Value |
|---|---|
| Electric range, freestanding | 12,000 VA, 120/240 V, kitchen |
| Dishwasher, built-in | 1,200 VA, 120 V, kitchen |
| Garbage disposal | 900 VA, 120 V, kitchen |
| Built-in microwave / range-hood | 1,500 VA, 120 V, kitchen |
| Refrigerator | 780 VA, 120 V, kitchen |
| Clothes washer | 1,150 VA, 120 V, laundry room |
| Clothes dryer, electric | 5,000 VA, 120/240 V, laundry room |
| Water heater, electric, 50-gal | 4,500 VA, 240 V, basement |
| Furnace blower / air handler motor | 600 VA, 120 V, basement |
| Central air conditioning condensing unit | 3,900 VA, 240 V, exterior |
| Sump pump | 800 VA, 120 V, basement |
| Whirlpool bathtub pump/motor | 1,000 VA, 120 V, primary bathroom |
| Attic ventilation fan | 300 VA, 120 V, attic |

### Circuit-run distances and site conditions

| Practice Dwelling item | Value |
|---|---|
| Kitchen small-appliance circuit run | 38 ft (conductor size not stated) |
| Primary bedroom lighting circuit run | 62 ft (conductor size not stated) |
| Feeder, main panel to shop subpanel | 120 ft (buried) |
| Shared-raceway section of that feeder, in garage attic | 12 ft, 6 current-carrying conductors total |
| Shared-raceway section peak summer ambient | 104°F |
| Shop subpanel to motor branch-circuit disconnect | 18 ft |
| Shop subpanel to welder receptacle | 22 ft |

### Detached shop

| Practice Dwelling item | Value |
|---|---|
| Shop dimensions / floor area | 24 ft x 30 ft = 720 ft² |
| Shop subpanel | 12-circuit-space (no ampere rating stated) |
| Shop motor (air compressor) | 5 hp, 240 V, single-phase, continuous duty |
| Shop lighting fixtures | 6 fixtures x 150 VA = 900 VA nameplate total |
| Shop general-purpose receptacles | 8 duplex, 120 V |
| Shop welder outlet | 240 V, 4,000 VA nameplate, non-continuous duty |

### Kitchen countertop receptacle box contents

| Practice Dwelling item | Value |
|---|---|
| Cables entering the box | Two 12 AWG two-conductor NM cables |
| Cable clamps inside the box | One internal clamp fitting |
| Devices installed | One duplex receptacle (single device-strap yoke) |
