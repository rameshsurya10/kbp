<!-- drafting-notes
CodePass Practice Building File — CodePass Book 1 (ICC Fire Inspector I, Exam 66, 2024
edition), Task 9. This file is a reference dataset, not a numbered exam chapter — it
supplies the single invented building that Task 10 (Calculation Workshop, Chapter 7) and
later tasks (navigation-adjacent drills, both simulated exams) draw values from whenever
they cite "(Practice Building File)," per CONVENTIONS.md's three-sources-of-truth rule.

COPYRIGHT: every figure in this file — every floor area, occupant-load factor, egress
width, travel-distance allowance, fire-flow gpm, standpipe/sprinkler demand, and stored
quantity — is INVENTED for this book. None of it is drawn from, checked against, or
intended to resemble any real 2024 IFC/IBC/IFSTA table value; two egress capacity factors
(0.25 in/occupant for doors and corridors, 0.40 in/occupant for stairways) were
deliberately chosen to differ from commonly published real-code figures so they cannot be
mistaken for a reproduced table row. No [VERIFY] tags appear anywhere in this file — per
CONVENTIONS.md, invented Practice-Building-File values are not real-code claims and never
carry [VERIFY]. No "shall be" / "shall not" / "is permitted to" or other reproduced code
phrasing appears anywhere below (manual red-flag scan). All headings in this file are
plain descriptive headings or named-space labels (never a bare leading question/flashcard
number), so none collide with the `^\*\*Q[0-9]+\.` or `^\*\*[0-9]+\.\s` item-count regexes
used by every count/QA check from Task 4 onward — confirmed by grep after drafting (0/0).

Every occupant load below was computed as CEILING(floor area / factor) and independently
re-verified by hand against the VALUES-INDEX before this task was reported done; every
egress-capacity check (required width = occupant load served x capacity factor, rounded up
to the nearest whole inch) was likewise re-verified. The building intentionally includes
one tight-margin egress example (Level 2 South Corridor, provided width exceeds required by
only 2 in) so Task 10's egress-capacity station has a realistic "passes, but barely" item
to work with, alongside several comfortable-margin examples. Comment stripped at build.
-->

\newpage

# CodePass Practice Building File

Every calculation drill, egress-capacity check, and fire-flow exercise in this book that isn't fully self-contained in its own stem draws its numbers from one invented building: **The Brackenfield Crossing Complex**. It does not exist. No dimension, occupant-load factor, egress width, fire-flow figure, or stored quantity below is copied from, checked against, or meant to resemble any real building, any real 2024 IFC/IBC table, or any real IFSTA reference — every number in this file was invented specifically for this book, so you can practice the *method* (the division, the rounding, the capacity check, the flow comparison) without needing a real code table open. When a later drill or simulated-exam item says "(Practice Building File)," it's pointing back to a value in this file's VALUES-INDEX — treat that index, not the surrounding prose, as the definitive number.

## Building Overview

The Brackenfield Crossing Complex is a single mixed-occupancy building combining ground-floor retail and light industrial space, a second-floor event and meeting venue, third- and fourth-floor business and training space, a fifth-floor residential wing, and a basement level split between ordinary storage and a limited-quantity regulated-materials room. Five distinct occupancy groups share the structure — Mercantile, Factory/Industrial, Assembly, Business, Storage, Residential, and a small Utility space — making it a realistic composite for practicing classification, occupant-load, egress, and fire-protection calculations against a single consistent set of facts.

- **Construction type (label only):** Type II-A, a noncombustible-and-protected label invented for this building the same way this book treats every other construction-type reference — a bare classification label, never a reproduced rating table.
- **Stories above grade:** 5 (Levels 1 through 5).
- **Basement levels:** 1 (Level B1, fully below grade).
- **Overall building height above grade plane:** 70 ft to the roof deck (sum of the five above-grade floor-to-floor heights below).
- **Total gross building area (all levels combined):** 80,800 sq ft.

### Level-by-level summary

| Level | Primary use(s) | Floor-to-floor height | Gross floor area |
|---|---|---|---|
| Level 5 | Residential | 12 ft | 11,000 sq ft |
| Level 4 | Business / Training | 12 ft | 5,800 sq ft |
| Level 3 | Business | 12 ft | 17,000 sq ft |
| Level 2 | Assembly | 16 ft | 16,500 sq ft |
| Level 1 | Mercantile / Industrial | 18 ft | 22,000 sq ft |
| Level B1 | Storage / Utility | 14 ft (below grade) | 8,500 sq ft |

Gross floor area on each level exceeds the sum of that level's named spaces below — the difference is unnamed circulation, restrooms, mechanical shafts, and (on Level 4) an unfinished shell space reserved for future tenant build-out that carries no current occupant load.

\newpage

## Level 1 — Mercantile and Light Industrial

### Concourse Retail Floor

Concourse Retail Floor is the building's main ground-level shopping corridor — open sales floor, display fixtures, and a checkout bank — classified as a Mercantile (Group M) use. Its floor area is 8,200 sq ft, and this file's invented occupant-load factor for that use is 30 sq ft per person. 8,200 ÷ 30 = 273.33 → rounded up to **274 occupants**.

### Anchor Boutique Suite

Anchor Boutique Suite is a single larger tenant space at the end of the concourse, also a Mercantile (Group M) use, with a floor area of 3,600 sq ft. Using the same invented factor family for a lower-density boutique layout, 40 sq ft per person, 3,600 ÷ 40 = 90.00 → **90 occupants** (an even division, no rounding needed).

### Workshop and Fabrication Bay

Workshop and Fabrication Bay is a small light-industrial tenant space behind the retail concourse, used for assembling and finishing custom furniture components — a Factory/Industrial (Group F) use. Its floor area is 4,500 sq ft, and this file's invented factor for that use is 150 sq ft per person. 4,500 ÷ 150 = 30.00 → **30 occupants**.

### Back-of-House Stockroom

Back-of-House Stockroom is a Storage (Group S) space accessory to the retail concourse — inventory reserve stock, incidental in size relative to the sales floor it supports. Its floor area is 2,800 sq ft, with an invented storage factor of 250 sq ft per person. 2,800 ÷ 250 = 11.2 → rounded up to **12 occupants**.

## Level 2 — Assembly

### Grand Event Hall

Grand Event Hall is the building's largest single room — an unconcentrated banquet and meeting space classified Assembly (Group A) — with a floor area of 9,600 sq ft. This file's invented factor for that use is 15 sq ft per person. 9,600 ÷ 15 = 640.00 → **640 occupants**.

### Pre-Function Lobby

Pre-Function Lobby is the standing-capacity gathering space outside Grand Event Hall, also Assembly (Group A), with a floor area of 2,100 sq ft. Using an invented standing-density factor of 7 sq ft per person, 2,100 ÷ 7 = 300.00 → **300 occupants**.

### Breakout Meeting Room A

Breakout Meeting Room A is a smaller Assembly (Group A) space set with rows of conference seating, floor area 1,350 sq ft, invented factor 18 sq ft per person. 1,350 ÷ 18 = 75.00 → **75 occupants**.

### Breakout Meeting Room B

Breakout Meeting Room B is a second, slightly smaller conference-seating room, also Assembly (Group A), floor area 980 sq ft, the same invented factor of 18 sq ft per person. 980 ÷ 18 = 54.44 → rounded up to **55 occupants**.

\newpage

## Level 3 — Business

### Open-Plan Office Suite

Open-Plan Office Suite is the floor's main tenant space — desks, workstations, and support offices — classified Business (Group B), with a gross floor area of 11,400 sq ft. This file's invented office-use factor is 100 sq ft per person. 11,400 ÷ 100 = 114.00 → **114 occupants**.

### Training Room

Training Room is a denser-seating Business (Group B) space on the same floor, used for internal staff meetings and short courses, floor area 2,250 sq ft. Because its seating is denser than the open office area, this file invents a separate factor of 20 sq ft per person for it. 2,250 ÷ 20 = 112.5 → rounded up to **113 occupants**.

## Level 4 — Business and Training

### Corporate Training Center Classroom Wing

Corporate Training Center Classroom Wing hosts multi-day professional-development courses for adult staff (not school-age instruction, so it stays a Business, Group B, use under this book's own classification framework rather than an Educational, Group E, use). Its floor area is 3,060 sq ft, with an invented classroom-seating factor of 25 sq ft per person. 3,060 ÷ 25 = 122.4 → rounded up to **123 occupants**.

### Staff Break Room

Staff Break Room is a small accessory Business (Group B) space supporting the classroom wing — incidental in size and function to the training use it serves. Its floor area is 450 sq ft, with the same invented office-density factor of 100 sq ft per person used for Level 3's open office. 450 ÷ 100 = 4.5 → rounded up to **5 occupants**.

## Level 5 — Residential

### Residential Common Lounge

Residential Common Lounge is a shared amenity space serving the dwelling units on this level, classified Residential (Group R) accessory space. Its floor area is 1,200 sq ft, with an invented lounge-use factor of 15 sq ft per person. 1,200 ÷ 15 = 80.00 → **80 occupants**.

### Residential Dwelling Units

Residential Dwelling Units make up the rest of Level 5 — 14 individual apartments averaging 650 sq ft each (9,100 sq ft total dwelling-unit area), classified Residential (Group R). This file uses a different, deliberately simpler invented method for this space than the area-÷-factor method used everywhere else in this building: a fixed per-unit planning figure of 2 occupants per dwelling unit, independent of each unit's individual area. 14 units × 2 occupants per unit = **28 occupants**. (This per-unit method is invented for this file specifically to contrast with the area-÷-factor method — a reminder that not every space in a real building is counted the same way, and a drill can ask which method applies before it asks for the number.)

\newpage

## Basement Level B1 — Storage and Utility

### General Storage Room

General Storage Room holds ordinary combustible stock for the building's tenants, classified Storage (Group S), floor area 6,000 sq ft, invented storage factor 250 sq ft per person. 6,000 ÷ 250 = 24.00 → **24 occupants**.

### Regulated Materials Storage Room

Regulated Materials Storage Room holds a limited quantity of flammable liquid in listed storage cabinets (quantities and thresholds below, under Regulated Materials Notes) — its stored quantity stays under this file's invented threshold for that room, which is why it remains classified Storage (Group S) rather than shifting to a Hazardous (Group H) use, the same idea this book's occupancy-classification material teaches about quantity thresholds. Floor area 900 sq ft, invented storage factor 300 sq ft per person (lower density, reflecting cabinet spacing requirements). 900 ÷ 300 = 3.00 → **3 occupants**.

### Mechanical and Electrical Room

Mechanical and Electrical Room is a 1,200 sq ft utility (Group U) space housing building equipment, with restricted access limited to maintenance personnel. This file does not calculate an occupant load for it — it's a non-occupied utility space, not a space the occupant-load method is applied to.

## Egress Components

This file invents two separate egress-capacity factors — one for doors and corridors (level components), one for stairways — deliberately set apart from commonly published real-code figures so they read as this book's own invented numbers, not a reproduced table:

- **Door/corridor capacity factor (invented):** 0.25 in of clear width per occupant.
- **Stairway capacity factor (invented):** 0.40 in of clear width per occupant.
- **Standard single-leaf egress door (invented, typical of this building):** nominal 36 in door leaf, 33 in clear width after hardware.

Required width in every row below = occupant load served × the applicable capacity factor, rounded up to the next whole inch — the same round-up rule used for occupant-load calculations, applied here to a width instead of a headcount.

| Egress component | Occupant load served | Required width | Provided width | Result |
|---|---|---|---|---|
| Grand Event Hall exit doors (4 door pairs, 72 in clear each) | 640 (Grand Event Hall) | 160 in | 288 in | Passes, +128 in margin |
| Level 2 South Corridor (serves Pre-Function Lobby + Breakout Room A) | 375 (300 + 75) | 94 in | 96 in | Passes, +2 in margin |
| Level 2 North Corridor (serves Breakout Room B) | 55 (Breakout Room B) | 14 in | 44 in | Passes, +30 in margin |
| Level 3 exit stairways (2 stairs, 48 in provided width each) | 227 (114 + 113, whole Level 3) | 91 in | 96 in (2 × 48 in) | Passes, +5 in margin |

Two invented maximum travel-distance allowances and their measured paths, for the egress-distance side of the calculation workshop:

| Space | Maximum allowable travel distance (invented) | Measured longest travel path | Result |
|---|---|---|---|
| Grand Event Hall | 250 ft | 118 ft | Within limit, 132 ft to spare |
| Level 3 (Open-Plan Office Suite) | 300 ft | 187 ft | Within limit, 113 ft to spare |

## Fire Protection Systems

- **Sprinkler system:** automatic wet-pipe sprinkler coverage throughout the entire building, all levels including the basement. Invented system demand: **550 gpm at 15 psi residual pressure**, with an invented required water-supply duration of **60 minutes**.
- **Fire alarm system:** fully addressable fire alarm system building-wide, with manual pull stations at every exit discharge point, area smoke detection in the Assembly and Business spaces, and heat detection in the Storage and Industrial spaces (heat detection chosen over smoke detection there to reduce nuisance activation from normal dust and process conditions).
- **Standpipe system:** Class I standpipe system, 2 risers, one in each of the two exit stairways serving Levels B1 through 5. Invented required standpipe flow: **750 gpm** (500 gpm for the first riser plus 250 gpm for the second riser), with an invented required duration of **30 minutes**.
- **Required fire flow:** this file's invented required fire flow for the whole building is **4,750 gpm at 20 psi residual pressure**, sustained for an invented duration of **4 hours**.
- **Available fire flow:** the site's private fire-main loop delivers an invented **5,200 gpm**, exceeding the required fire flow by 450 gpm.

## Regulated Materials and Storage Notes

- **Regulated Materials Storage Room (Level B1):** 4 listed flammable-liquid storage cabinets at an invented 60 gal capacity each, for an invented maximum permitted quantity of **240 gal**. Quantity on hand at last inspection: **180 gal** — 60 gal under the invented threshold.
- **Workshop and Fabrication Bay (Level 1):** compressed gas cylinders (oxygen and fuel gas, combined) used for metal-joining work. Invented maximum permitted quantity: **12 cylinders**. Count on hand at last inspection: **9 cylinders** — 3 under the invented threshold.
- **General Storage Room (Level B1):** ordinary combustible commodity stored on open racking. Invented maximum permitted pile height, measured to the sprinkler deflector: **15 ft**. Height measured at last inspection: **11 ft 6 in** — under the invented threshold.

\newpage

## VALUES-INDEX

This table is the single source of truth for every invented figure in this file. Any later drill, calculation-workshop item, or simulated-exam question that cites "(Practice Building File)" is pointing to a row here — if a number doesn't appear below, it isn't a Practice Building File value.

### Building and level data

| Value | Figure |
|---|---|
| Construction type (label only) | Type II-A |
| Stories above grade | 5 |
| Basement levels | 1 |
| Building height above grade plane | 70 ft |
| Total gross building area | 80,800 sq ft |
| Level 5 gross floor area / floor-to-floor height | 11,000 sq ft / 12 ft |
| Level 4 gross floor area / floor-to-floor height | 5,800 sq ft / 12 ft |
| Level 3 gross floor area / floor-to-floor height | 17,000 sq ft / 12 ft |
| Level 2 gross floor area / floor-to-floor height | 16,500 sq ft / 16 ft |
| Level 1 gross floor area / floor-to-floor height | 22,000 sq ft / 18 ft |
| Level B1 gross floor area / floor-to-floor height | 8,500 sq ft / 14 ft (below grade) |

### Space areas, factors, and occupant loads

| Space (level) | Group | Floor area | Factor | Raw quotient | Occupant load |
|---|---|---|---|---|---|
| Concourse Retail Floor (L1) | M | 8,200 sq ft | 30 sq ft/person | 273.33 | 274 |
| Anchor Boutique Suite (L1) | M | 3,600 sq ft | 40 sq ft/person | 90.00 | 90 |
| Workshop and Fabrication Bay (L1) | F | 4,500 sq ft | 150 sq ft/person | 30.00 | 30 |
| Back-of-House Stockroom (L1) | S (accessory) | 2,800 sq ft | 250 sq ft/person | 11.2 | 12 |
| Grand Event Hall (L2) | A | 9,600 sq ft | 15 sq ft/person | 640.00 | 640 |
| Pre-Function Lobby (L2) | A | 2,100 sq ft | 7 sq ft/person | 300.00 | 300 |
| Breakout Meeting Room A (L2) | A | 1,350 sq ft | 18 sq ft/person | 75.00 | 75 |
| Breakout Meeting Room B (L2) | A | 980 sq ft | 18 sq ft/person | 54.44 | 55 |
| Open-Plan Office Suite (L3) | B | 11,400 sq ft | 100 sq ft/person | 114.00 | 114 |
| Training Room (L3) | B | 2,250 sq ft | 20 sq ft/person | 112.5 | 113 |
| Corporate Training Center Classroom Wing (L4) | B | 3,060 sq ft | 25 sq ft/person | 122.4 | 123 |
| Staff Break Room (L4) | B (accessory) | 450 sq ft | 100 sq ft/person | 4.5 | 5 |
| Residential Common Lounge (L5) | R (accessory) | 1,200 sq ft | 15 sq ft/person | 80.00 | 80 |
| Residential Dwelling Units (L5) | R | 14 units, 650 sq ft avg. (9,100 sq ft total) | 2 occupants/unit (fixed, not area÷factor) | n/a | 28 |
| General Storage Room (B1) | S | 6,000 sq ft | 250 sq ft/person | 24.00 | 24 |
| Regulated Materials Storage Room (B1) | S (limited-quantity) | 900 sq ft | 300 sq ft/person | 3.00 | 3 |
| Mechanical and Electrical Room (B1) | U | 1,200 sq ft | n/a — non-occupied utility space | n/a | not calculated |
| **Building Total Occupant Load** | — | — | — | — | **1,966** |

Building Total Occupant Load is the sum of all 16 calculated space loads above (274+90+30+12+640+300+75+55+114+113+123+5+80+28+24+3 = 1,966); the Mechanical and Electrical Room is excluded because no occupant load is calculated for it.

### Egress values

| Value | Figure |
|---|---|
| Door/corridor capacity factor | 0.25 in per occupant |
| Stairway capacity factor | 0.40 in per occupant |
| Standard single-leaf egress door, clear width | 33 in |
| Grand Event Hall exit doors — occupant load served / required width / provided width | 640 / 160 in / 288 in |
| Level 2 South Corridor — occupant load served / required width / provided width | 375 / 94 in / 96 in |
| Level 2 North Corridor — occupant load served / required width / provided width | 55 / 14 in / 44 in |
| Level 3 exit stairways (2 stairs) — occupant load served / required width / provided width | 227 / 91 in / 96 in |
| Grand Event Hall — maximum allowable travel distance / measured longest path | 250 ft / 118 ft |
| Level 3 Open-Plan Office Suite — maximum allowable travel distance / measured longest path | 300 ft / 187 ft |

### Fire protection values

| Value | Figure |
|---|---|
| Sprinkler system demand | 550 gpm at 15 psi residual |
| Sprinkler water-supply duration required | 60 minutes |
| Standpipe risers | 2 |
| Standpipe required flow | 750 gpm |
| Standpipe required duration | 30 minutes |
| Required fire flow | 4,750 gpm at 20 psi residual |
| Required fire flow duration | 4 hours |
| Available fire flow (site private main loop) | 5,200 gpm |

### Regulated materials values

| Value | Figure |
|---|---|
| Regulated Materials Storage Room — max permitted flammable liquid | 240 gal (4 cabinets × 60 gal) |
| Regulated Materials Storage Room — quantity on hand at last inspection | 180 gal |
| Workshop and Fabrication Bay — max permitted compressed gas cylinders | 12 cylinders |
| Workshop and Fabrication Bay — cylinders on hand at last inspection | 9 cylinders |
| General Storage Room — max permitted pile height to sprinkler deflector | 15 ft |
| General Storage Room — pile height measured at last inspection | 11 ft 6 in |
