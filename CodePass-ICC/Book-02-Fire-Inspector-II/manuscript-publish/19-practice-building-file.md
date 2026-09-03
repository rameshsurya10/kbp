<!-- drafting-notes
Task 4 deliverable for CodePass Book 2 (ICC Fire Inspector II, Exam 67, 2024 edition).
Reference dataset, not a numbered exam chapter. Fifteen fabricated properties in a
fabricated municipality supply every scenario in every domain chapter and both simulated
exams.

COPYRIGHT POSTURE: nothing below is drawn from, checked against, or meant to resemble a
real 2024 IFC/IBC/IFSTA table. Areas, densities, spacings, ratings, flow figures, stored
quantities and egress-width coefficients were all made up for this title. The two width
coefficients (0.22 in and 0.35 in per occupant) and the whole density family (6, 22, 24,
32, 48, 55, 65, 110, 130, 175, 185, 190, 225, 260, 420, 480) were deliberately picked to
land away from any commonly published real figure so a reader cannot mistake a row here
for a reproduced table row. No reproduced regulatory sentence structure appears anywhere
below. No verification tag appears anywhere in this file: fabricated dataset values are not
code claims and therefore never carry one.

PARSER SAFETY: every heading here is a plain markdown heading. Nothing in this file begins
a line with a bold question number or a bold list number, so no line collides with the
stem regex or the flashcard regex used by the counting harness. Confirmed by
qa/measure.py after drafting (stems=0).

ARITHMETIC: every division and multiplication below is written as a checkable expression
and was re-run through qa/calc_check.py before this task was reported finished. Head
counts round upward without exception. Areas were chosen so that 22 of the 38 divisions
land on a fraction and 16 land on a whole number, with fractional cases present in all
fifteen properties. The fractional cases deliberately cluster in the band where candidates
wrongly truncate (.05 through .20 appears fifteen times), with .25, .44, .50, .60, .91 and
.92 supplying the wider range. calc_check.py verifies the quotient only, so the
round-upward step was separately re-verified in Python against math.ceil for all 22.

ZERO-REUSE POSTURE: cross-checked name by name and figure by figure against the Book 1
dataset. No property name, no space name, no area, no density, no width coefficient, no
flow figure, and no stored quantity is shared with that book.
This note is removed by the build script.
-->

\newpage

# CodePass Practice Building File

## How to use this dataset

Fire Inspector II work is judgment work. You are not asked to find a chapter; you are asked
to decide whether what stands in front of you is acceptable, and to say why. That kind of
question needs a fixed world to happen inside — a world where the areas, the head counts,
the pipe sizes and the witnessed test results are already settled, so the only open
question left is the inspector's conclusion.

This file is that world. Fifteen properties sit in an invented coastal municipality called
Kestrel Harbor. None of them exists. Every figure attached to them was made up for this
book. The point is never the number itself; the point is the reasoning you run on it.

Three habits will keep you out of trouble while you work through the chapters:

- Treat the VALUES-INDEX at the end of this file as final. If prose earlier in the file
  and a row in that index ever seem to disagree, the index wins.
- Read the plan-versus-field blocks slowly. Seven of the fifteen properties carry a
  documented set of differences between what the approved submittal called for and what
  the field inspection actually turned up. Those blocks are the raw material for the
  acceptance-testing and plan-comparison work, which is the part of Exam 67 that has no
  counterpart on the Exam 66 side.
- Remember that every density figure below is a fabrication of this book. When a chapter
  says a space is counted at 32 sq ft per person, that is this book's made-up density for
  that use, chosen so you can rehearse the division and the rounding without needing a
  real table open beside you.

## Shared conventions across all fifteen properties

Two width coefficients are used everywhere in this dataset. Both are inventions of this
book, set apart on purpose from anything published anywhere real:

- Level components (doors, corridors, ramps): 0.22 in of clear width per occupant served.
- Vertical components (interior exit stairways): 0.35 in of clear width per occupant served.

Required width equals occupant load served multiplied by the applicable coefficient, then
pushed up to the next whole inch.

Head counts follow the same upward-only rule, and it is worth dwelling on, because the
fraction is usually small and a small fraction is exactly what a hurried candidate throws
away. A quotient of 310.17 is 311 people, not 310. A quotient of 8.05 is 9 people, not 8.
There is no such thing as a fifth of an occupant, and there is no rounding to nearest here:
any remainder at all, however slight, buys one more whole person. Most of the spaces in
this dataset were sized on purpose to produce a remainder, so you get the repetition.

A nominal single-leaf swinging door in this dataset measures 34 in wide and yields 31 in of
clear width once hardware is accounted for. Where a property uses paired leaves, the pair
width is stated directly.

Construction-type labels below (Type I-A, I-B, II-A, II-B, III-A, III-B, V-A, V-B) are used
strictly as classification labels. No rating table is reproduced, summarised, or implied.

\newpage

## B-01 Halloway Auditorium and Civic Theatre

### Profile

A municipally owned performance hall at 41 Halloway Reach, built around a single fixed-seat
house with a full stage tower, a wrapping standing lobby, and a balcony reached by two
open stairs. Assembly occupancy, theatre configuration.

| Attribute | Figure |
|---|---|
| Occupancy classification | Assembly (A-1) |
| Construction type | Type II-B |
| Storeys above grade | 2 (orchestra level and balcony level) |
| Height to roof deck | 46 ft |
| Gross building area | 24,600 sq ft |

### Occupant load

Fixed seating is counted by seat, not by area — the seats are bolted down, so the count is
already known and no density applies.

- Orchestra-level fixed seats: 812. Balcony fixed seats: 244. 812 + 244 = 1,056 seats.
- Standing lobby, 1,861 sq ft, counted at this book's made-up standing density of 6 sq ft
  per person: 1,861 / 6 = 310.17 → rounds up to **311** occupants.
- Stage and backstage working area, 2,400 sq ft, at this book's made-up loose-seating and
  working-platform density of 22 sq ft per person: 2,400 / 22 = 109.09 → rounds up to
  **110** occupants.

Building total: 1,056 + 311 + 110 = 1,477 occupants.

### Fire protection inventory

- Sprinklers: wet-pipe coverage throughout, including the stage tower and the understage
  trap room.
- Alarm: addressable panel with voice evacuation, manual stations at each exit discharge,
  duct detection on the two air handlers.
- Standpipe: Class III, two risers, one in each enclosed exit stair.
- Extinguishers: 14 units, all rated 4-A:60-B:C, in recessed cabinets.
- Other: emergency power feeding egress illumination and the stage tower exhaust.

### Approved plan versus as-installed

| Item | Approved submittal called for | Field inspection found |
|---|---|---|
| Stage tower sprinkler heads | 14 heads at 9 ft on centre | 11 heads, measured spacing 11 ft 6 in on centre |
| Voice evacuation speakers, orchestra level | 38 devices | 34 devices; the four rear-balcony positions were never roughed in |
| Standpipe hose valve outfitting | 2-1/2 in valves with 1-1/2 in reducers on both risers | Reducers present on the south riser only |
| Stage-to-lobby opening protective | 90-minute labelled assembly | 45-minute labelled assembly installed |

### Egress check available for drills

Orchestra-level exit doors serve the 1,056 fixed seats. Required width: 1,056 x 0.22 =
232.32 in, pushed up to 233 in. Provided width: four door pairs at 66 in each, 264 in
total. Margin of 31 in.

\newpage

## B-02 Tidewater Banquet Pavilion

### Profile

A single-storey rental venue at 209 Tidewater Quay used for wedding receptions and civic
dinners, with a movable-table main hall, an enclosed terrace lounge used for cocktail
service, and a full production kitchen behind the service wall.

| Attribute | Figure |
|---|---|
| Occupancy classification | Assembly (A-2) |
| Construction type | Type V-B |
| Storeys above grade | 1 |
| Height to roof deck | 28 ft |
| Gross building area | 13,200 sq ft |

### Occupant load

- Main banquet hall, 7,931 sq ft, loose tables and chairs at 22 sq ft per person:
  7,931 / 22 = 360.50 → rounds up to **361** occupants. An exact half still rounds upward;
  there is no rounding to nearest anywhere in this dataset.
- Terrace lounge used standing, 1,290 sq ft, at 6 sq ft per person: 1,290 / 6 = 215.00, an
  even division, so 215 occupants with no rounding step.
- Production kitchen, 1,850 sq ft, at this book's made-up commercial-kitchen density of 185
  sq ft per person: 1,850 / 185 = 10.00, so 10 occupants.

Building total: 361 + 215 + 10 = 586 occupants.

### Fire protection inventory

- Sprinklers: wet-pipe coverage throughout the enclosed area.
- Alarm: conventional zoned panel, manual stations at the two exit discharges, no voice.
- Kitchen: wet-chemical hood suppression over the cooking line, interlocked to fuel
  shutoff.
- Extinguishers: 9 units, 4-A:60-B:C in the assembly areas plus one K-rated unit at the
  cooking line.
- Standpipe: none. Single storey, no riser installed.

### Egress check available for drills

Terrace lounge doors serve 215 occupants. Required width: 215 x 0.22 = 47.30 in, pushed up
to 48 in. Provided width: two nominal leaves at 31 in clear, 62 in total.

\newpage

## B-03 Ridgemont Professional Tower

### Profile

A nine-storey speculative office building at 1180 Ridgemont Row with a ground-floor
conference centre available to tenants and outside groups, three enclosed exit stairs, and
a below-grade level holding parking and central plant.

| Attribute | Figure |
|---|---|
| Occupancy classification | Business (B), with an Assembly conference centre at grade |
| Construction type | Type I-B |
| Storeys above grade | 9 |
| Height to roof deck | 118 ft |
| Gross building area | 96,300 sq ft |

### Occupant load

- Tenant office area across all nine levels, 74,815 sq ft, at this book's made-up office
  density of 110 sq ft per person: 74,815 / 110 = 680.14 → rounds up to **681** occupants.
  A remainder of about a seventh of a person still adds a whole person to the load.
- Ground-floor conference centre, 3,320 sq ft, loose seating at 22 sq ft per person:
  3,320 / 22 = 150.91 → rounds up to **151** occupants.
- Below-grade parking and central plant: no head count calculated. Those are unoccupied
  service areas in this dataset.

Building total: 681 + 151 = 832 occupants.

### Fire protection inventory

- Sprinklers: wet-pipe coverage on every level including the below-grade plant.
- Fire pump: electric, with a transfer switch to the standby generator.
- Alarm: addressable panel with voice evacuation and a fire command centre off the main
  lobby.
- Standpipe: Class I, one riser in each of the three enclosed exit stairs.
- Extinguishers: 41 units, 2-A:10-B:C, in recessed corridor cabinets.

### Approved plan versus as-installed

| Item | Approved submittal called for | Field inspection found |
|---|---|---|
| Fire pump rating | 750 gpm at 100 psi | Nameplate reads 500 gpm at 100 psi |
| Standpipe hose valves | 27 valves, one per intermediate landing across three stairs | 24 valves; the level-9 stair C valve and both roof-level valves absent |
| Elevator lobby detection | Smoke detector at each of nine lobbies | Nine devices installed, two of which are heat detectors |
| Stair shaft integrity | Continuous 2-hour enclosure | One conduit penetration left unsealed at level 6 |
| Witnessed standpipe flow test | 250 gpm at 100 psi at the topmost outlet | 250 gpm delivered at 78 psi |

### Egress check available for drills

The level-9 stair pair serves 85 occupants on that floor. Required width: 85 x 0.35 = 29.75
in, pushed up to 30 in. Provided width: two 44 in stairs, 88 in total.

\newpage

## B-04 Sparrow Lane Elementary Annex

### Profile

A two-storey classroom annex at 76 Sparrow Lane serving grades one through five, connected
to the main school by an enclosed link. Contains a combined cafeteria-and-assembly room
that the district also rents out for evening events, and a media centre.

| Attribute | Figure |
|---|---|
| Occupancy classification | Educational (E) |
| Construction type | Type II-B |
| Storeys above grade | 2 |
| Height to roof deck | 31 ft |
| Gross building area | 28,400 sq ft |

### Occupant load

- Classroom area, 14,646 sq ft, at this book's made-up classroom density of 24 sq ft per
  person: 14,646 / 24 = 610.25 → rounds up to **611** occupants.
- Combined cafeteria-assembly room, 3,410 sq ft, loose seating at 22 sq ft per person:
  3,410 / 22 = 155.00, an even division, so 155 occupants.
- Media centre and reading room, 2,308 sq ft, at this book's made-up reading-room density
  of 48 sq ft per person: 2,308 / 48 = 48.08 → rounds up to **49** occupants.

Building total: 611 + 155 + 49 = 815 occupants.

### Fire protection inventory

- Sprinklers: wet-pipe coverage throughout.
- Alarm: addressable panel with voice evacuation, manual stations at every exit, smoke
  detection in corridors and the media centre.
- Kitchen: wet-chemical hood suppression over the warming line.
- Extinguishers: 22 units, 2-A:10-B:C, plus one K-rated unit in the serving kitchen.
- Standpipe: none.

### Egress check available for drills

Cafeteria-assembly room doors serve 155 occupants. Required width: 155 x 0.22 = 34.10 in,
pushed up to 35 in. Provided width: two leaves at 31 in clear, 62 in total.

\newpage

## B-05 Quill River Technical Academy

### Profile

A three-storey career and technical high school at 3 Quill River Road. Academic classrooms
occupy levels two and three; the ground level holds vocational shop bays, including a metal
joining area with cylinder storage and a small automotive lab.

| Attribute | Figure |
|---|---|
| Occupancy classification | Educational (E), with a Factory-classified metal joining area |
| Construction type | Type II-A |
| Storeys above grade | 3 |
| Height to roof deck | 44 ft |
| Gross building area | 41,700 sq ft |

### Occupant load

- Academic classroom wing, 11,358 sq ft, at 24 sq ft per person: 11,358 / 24 = 473.25 →
  rounds up to **474** occupants.
- Vocational shop bays, 9,350 sq ft, at this book's made-up shop-and-laboratory density of
  55 sq ft per person: 9,350 / 55 = 170.00, an even division, so 170 occupants.
- Metal joining area, 2,660 sq ft, at this book's made-up industrial density of 175 sq ft
  per person: 2,660 / 175 = 15.20 → rounds up to **16** occupants.

Building total: 474 + 170 + 16 = 660 occupants.

### Fire protection inventory

- Sprinklers: wet-pipe coverage on all three levels.
- Alarm: addressable panel with voice evacuation, corridor smoke detection, heat detection
  in the shop bays to limit nuisance signals from grinding dust.
- Standpipe: Class I, one riser in the east exit stair.
- Extinguishers: 27 units; 2-A:10-B:C in the academic wing and 4-A:60-B:C in the shops.
- Other: local exhaust hoods over the metal joining benches; a fenced cylinder cage outside
  the shop overhead door.

### Regulated materials on site

Oxygen and fuel-gas cylinders for the metal joining benches. This book's made-up ceiling
for that cage is 20 cylinders; the count recorded at the most recent inspection was 15.

\newpage

## B-06 Ferrous Line Assembly Works

### Profile

A two-storey light manufacturing plant at 500 Ferrous Line that assembles and finishes
steel shelving. The high bay runs the length of the building; an office mezzanine
overlooks the production floor from the north wall; a spray finishing booth sits at the
south end.

| Attribute | Figure |
|---|---|
| Occupancy classification | Factory / Industrial (F-1) |
| Construction type | Type III-B |
| Storeys above grade | 2 (production floor plus office mezzanine) |
| Height to roof deck | 39 ft |
| Gross building area | 62,500 sq ft |

### Occupant load

- Production floor, 43,770 sq ft, at 175 sq ft per person: 43,770 / 175 = 250.11 → rounds
  up to **251** occupants.
- Office mezzanine, 4,290 sq ft, at 110 sq ft per person: 4,290 / 110 = 39.00, an even
  division, so 39 occupants.

Building total: 251 + 39 = 290 occupants.

### Fire protection inventory

- Sprinklers: early-suppression fast-response heads over the high bay, wet-pipe standard
  coverage over the mezzanine and the office block.
- Alarm: addressable panel, manual stations at each exit, waterflow and valve supervision
  reporting to a monitoring service.
- Standpipe: Class I, two risers.
- Extinguishers: 36 units, 4-A:60-B:C, on painted posts at 75 ft intervals along the
  production aisles.
- Other: dedicated dry-chemical suppression over the spray finishing booth.

### Approved plan versus as-installed

| Item | Approved submittal called for | Field inspection found |
|---|---|---|
| High-bay sprinkler layout | 96 heads at 10 ft by 10 ft spacing | 88 heads; spacing measured 11 ft by 10 ft in two bays |
| Spray booth manual actuator | Mounted on the egress path outside the booth | Mounted inside the booth, behind the workpiece rack |
| Standpipe riser size | 3 in riser | 2-1/2 in riser installed |
| Sectional valve supervision | Tamper switch on each of five sectional valves | Four switches wired; the finishing-bay valve is unmonitored |

### Regulated materials on site

Finishing solvent and coating stock in listed cabinets adjoining the booth. This book's
made-up ceiling for the booth area is 220 gal; the quantity recorded at the most recent
inspection was 165 gal.

\newpage

## B-07 Cobalt Print and Bindery

### Profile

A single-storey commercial printing plant at 82 Cobalt Way running sheet-fed presses and a
perfect-binding line, with a small customer-facing office at the street frontage and a
solvent room off the press floor.

| Attribute | Figure |
|---|---|
| Occupancy classification | Factory / Industrial (F-1) |
| Construction type | Type II-B |
| Storeys above grade | 1 |
| Height to roof deck | 26 ft |
| Gross building area | 19,800 sq ft |

### Occupant load

- Press and bindery floor, 14,190 sq ft, at 175 sq ft per person: 14,190 / 175 = 81.09 →
  rounds up to **82** occupants.
- Front office, 2,090 sq ft, at 110 sq ft per person: 2,090 / 110 = 19.00, an even
  division, so 19 occupants.

Building total: 82 + 19 = 101 occupants.

### Fire protection inventory

- Sprinklers: wet-pipe coverage throughout, with a separate sectional valve on the solvent
  room branch.
- Alarm: conventional zoned panel with waterflow supervision; no voice notification.
- Extinguishers: 16 units, 4-A:60-B:C.
- Other: mechanical exhaust serving the solvent room, running continuously; bonded and
  grounded dispensing at the press-side solvent station.
- Standpipe: none.

### Regulated materials on site

Ink solvent and press wash in the solvent room. This book's made-up ceiling for that room
is 140 gal; the quantity recorded at the most recent inspection was 118 gal.

\newpage

## B-08 Halcyon Solvents Blending Facility

### Profile

A single-storey blending and packaging plant at 1400 Halcyon Spur that receives bulk
flammable liquid, blends to customer specification, and drums the finished product. A small
control and office annex is separated from the process area. This is the dataset's
hazardous-occupancy property and the richest source of regulated-materials scenarios.

| Attribute | Figure |
|---|---|
| Occupancy classification | Hazardous (H-3) process area, Business annex |
| Construction type | Type II-B |
| Storeys above grade | 1 |
| Height to roof deck | 33 ft |
| Gross building area | 16,200 sq ft |

### Occupant load

- Blending and drumming process area, 11,290 sq ft, at this book's made-up hazardous-process
  density of 225 sq ft per person: 11,290 / 225 = 50.18 → rounds up to **51** occupants.
- Control and office annex, 1,760 sq ft, at 110 sq ft per person: 1,760 / 110 = 16.00, an
  even division, so 16 occupants.

Building total: 51 + 16 = 67 occupants.

### Fire protection inventory

- Sprinklers: foam-water deluge over the blending and drumming area; wet-pipe standard
  coverage over the annex and the warehouse aisle.
- Alarm: addressable panel tied to flammable-vapour detection, with an outdoor horn and
  beacon at the truck apron.
- Extinguishers: 24 units total, comprising 18 hand-portable 4-A:60-B:C units and 6 wheeled
  125-lb dry-chemical units.
- Other: kerbed secondary containment around the blending pad; emergency exhaust serving the
  process area; bonding and grounding at every transfer point.
- Standpipe: Class I, one riser at the truck apron door.

### Approved plan versus as-installed

| Item | Approved submittal called for | Field inspection found |
|---|---|---|
| Foam concentrate | 300 gal of 3 percent concentrate | Tank gauge reads 190 gal, and the product on hand is a 6 percent concentrate |
| Vapour detection mounting | 12 sensors at 18 in above finished floor | 12 sensors installed, nine of them at 5 ft above finished floor |
| Emergency exhaust power source | Fed from the standby generator | Wired to normal building power only |
| Secondary containment volume | Sized to hold 3,600 gal | Kerb geometry measured to hold 2,400 gal |
| Wheeled extinguisher provision | 6 wheeled 125-lb units | 4 wheeled units; two positions carry 20-lb hand portables |

### Regulated materials on site

This book's made-up ceiling for flammable liquid in the process area is 3,600 gal; the
quantity recorded at the most recent inspection was 2,850 gal. Compressed gas for the
inerting system is capped in this dataset at 24 cylinders, with 18 on hand.

\newpage

## B-09 Meridian Rehabilitation Hospital

### Profile

A four-storey inpatient rehabilitation hospital at 250 Meridian Bank. Patients are not
capable of self-preservation without staff assistance, so the building relies on defend-in-
place smoke compartmentation rather than immediate full evacuation. Levels two through four
hold patient rooms; level one holds the therapy gym, dining hall, and administration.

| Attribute | Figure |
|---|---|
| Occupancy classification | Institutional (I-2) |
| Construction type | Type I-B |
| Storeys above grade | 4 |
| Height to roof deck | 58 ft |
| Gross building area | 71,600 sq ft |

### Occupant load

- Patient care area across levels two through four, 52,039 sq ft, at this book's made-up
  inpatient density of 260 sq ft per person: 52,039 / 260 = 200.15 → rounds up to **201**
  occupants.
- Therapy gym and dining hall, 6,600 sq ft, at 22 sq ft per person: 6,600 / 22 = 300.00, an
  even division, so 300 occupants.
- Administration suite, 3,861 sq ft, at 110 sq ft per person: 3,861 / 110 = 35.10 → rounds
  up to **36** occupants.

Building total: 201 + 300 + 36 = 537 occupants.

### Fire protection inventory

- Sprinklers: wet-pipe coverage throughout, quick-response heads in all patient sleeping
  areas.
- Alarm: addressable panel with private-mode staff notification and coded overhead paging,
  smoke detection in corridors and at every smoke barrier opening.
- Standpipe: Class I, two risers.
- Extinguishers: 54 units, 2-A:10-B:C, in semi-recessed cabinets with staff-side latches.
- Other: eight smoke compartments, four per upper level; standby generator carrying life
  safety, critical and equipment branches; medical gas zone valves outside each nursing
  unit.

### Egress check available for drills

Therapy gym doors serve 300 occupants. Required width: 300 x 0.22 = 66.00 in, so 66 in
required. Provided width: two 36 in leaves yielding 72 in of clear width.

\newpage

## B-10 Northgate Detention Annex

### Profile

A two-storey county detention annex at 9 Northgate Bastion holding six housing groups.
Occupants are under restraint and cannot self-evacuate; every movement depends on staff and
on the remote lock release. Programme and visitation space and a staff wing sit on the
ground level.

| Attribute | Figure |
|---|---|
| Occupancy classification | Institutional (I-3) |
| Construction type | Type I-A |
| Storeys above grade | 2 |
| Height to roof deck | 34 ft |
| Gross building area | 34,320 sq ft |

### Occupant load

- Housing units, 20,943 sq ft, at this book's made-up detention-housing density of 130 sq ft
  per person: 20,943 / 130 = 161.10 → rounds up to **162** occupants.
- Programme and visitation space, 2,860 sq ft, at 22 sq ft per person: 2,860 / 22 = 130.00,
  an even division, so 130 occupants.
- Staff and administration wing, 2,200 sq ft, at 110 sq ft per person: 2,200 / 110 = 20.00,
  an even division, so 20 occupants.

Building total: 162 + 130 + 20 = 312 occupants.

### Fire protection inventory

- Sprinklers: wet-pipe coverage throughout, institutional tamper-resistant heads in all
  occupant-accessible areas.
- Alarm: addressable panel reporting to the control room only, no occupant-audible
  notification in the housing groups.
- Standpipe: Class I, one riser in the central stair.
- Extinguishers: 19 units, 2-A:10-B:C, in locked cabinets keyed to staff.
- Other: remote lock release from the control room; four smoke compartment openings with
  self-closing barrier doors.

### Approved plan versus as-installed

| Item | Approved submittal called for | Field inspection found |
|---|---|---|
| Housing sprinkler heads | 148 institutional tamper-resistant heads | 148 heads present, but 12 in Housing Unit B are standard pendent heads |
| Sleeping room detection | Individually addressed detector in each of 24 rooms | Detectors wired six to a zone across four zones |
| Remote lock release performance | All six housing group locks released within 10 seconds of alarm | Witnessed release took 34 seconds; one group did not release at all |
| Smoke barrier door closing | Four openings on alarm-released magnetic hold-opens | Three on hold-opens; the fourth is held by a mechanical wedge |

\newpage

## B-11 Pell Street Market Hall

### Profile

A two-storey covered market at 64 Pell Street housing about thirty independent vendor stalls
on the ground level and a smaller upper sales gallery reached by an open stair, with a
shared stock room at the rear.

| Attribute | Figure |
|---|---|
| Occupancy classification | Mercantile (M) |
| Construction type | Type III-A |
| Storeys above grade | 2 |
| Height to roof deck | 32 ft |
| Gross building area | 26,880 sq ft |

### Occupant load

- Ground sales floor, 12,174 sq ft, at this book's made-up retail sales density of 32 sq ft
  per person: 12,174 / 32 = 380.44 → rounds up to **381** occupants.
- Upper sales gallery, 7,040 sq ft, at the same 32 sq ft per person: 7,040 / 32 = 220.00, an
  even division, so 220 occupants.
- Shared stock room, 3,381 sq ft, at this book's made-up ordinary storage density of 420 sq
  ft per person: 3,381 / 420 = 8.05 → rounds up to **9** occupants. This is the smallest
  remainder in the dataset and the easiest one to throw away by mistake.

Building total: 381 + 220 + 9 = 610 occupants.

### Fire protection inventory

- Sprinklers: wet-pipe coverage throughout both sales levels and the stock room.
- Alarm: addressable panel with voice evacuation and manual stations at the three exit
  discharges.
- Standpipe: Class I, one riser in the rear stair.
- Extinguishers: 21 units, 2-A:10-B:C, wall-mounted at vendor aisle ends.

\newpage

## B-12 Ashgrove Home Improvement Warehouse

### Profile

A single-storey warehouse-format retailer at 3300 Ashgrove Terrace, selling from pallet rack
on the sales floor itself, with an attached covered garden centre open on two sides and a
receiving and back-stock area behind a demising wall. The rack storage on the sales floor is
what makes this property useful for high-piled scenarios.

| Attribute | Figure |
|---|---|
| Occupancy classification | Mercantile (M) with high-piled storage on the sales floor |
| Construction type | Type II-B |
| Storeys above grade | 1 |
| Height to roof deck | 37 ft |
| Gross building area | 88,400 sq ft |

### Occupant load

- Warehouse-format sales floor, 68,900 sq ft, at this book's made-up warehouse-retail density
  of 65 sq ft per person: 68,900 / 65 = 1,060.00, an even division, so 1,060 occupants.
- Covered garden centre, 6,300 sq ft, at the same 65 sq ft per person: 6,300 / 65 = 96.92 →
  rounds up to **97** occupants.
- Receiving and back stock, 8,463 sq ft, at 420 sq ft per person: 8,463 / 420 = 20.15 →
  rounds up to **21** occupants.

Building total: 1,060 + 97 + 21 = 1,178 occupants.

### Fire protection inventory

- Sprinklers: early-suppression fast-response coverage over the sales floor rack and the
  back-stock area; standard wet-pipe coverage over the checkout front and offices.
- Alarm: addressable panel with voice evacuation; waterflow, valve and fire-pump supervision.
- Standpipe: Class I, two risers at the front and rear exits.
- Extinguishers: 44 units, 4-A:60-B:C, on rack uprights at aisle ends.
- Other: smoke and heat vents over the storage array; aisle width maintained by painted floor
  striping.

### Regulated materials and storage limits

This book's made-up ceiling on pile height measured to the sprinkler deflector is 22 ft; the
height recorded at the most recent inspection was 19 ft 4 in. Aerosol and paint stock in the
back-stock cage is capped in this dataset at 900 gal equivalent, with 640 gal on hand.

### Egress check available for drills

Sales floor exit doors serve 1,060 occupants. Required width: 1,060 x 0.22 = 233.20 in,
pushed up to 234 in. Provided width: 240 in across the vestibule bank. Margin of 6 in, the
tightest in this dataset.

\newpage

## B-13 Wren Court Apartments

### Profile

A four-storey apartment building at 118 Wren Court with 46 dwelling units, double-loaded
corridors, a ground-floor community room, and one level of parking below grade.

| Attribute | Figure |
|---|---|
| Occupancy classification | Residential (R-2) |
| Construction type | Type V-A |
| Storeys above grade | 4 |
| Height to roof deck | 47 ft |
| Gross building area | 52,250 sq ft |

### Occupant load

- Dwelling units, 46 units totalling 38,228 sq ft, at this book's made-up dwelling density of
  190 sq ft per person: 38,228 / 190 = 201.20 → rounds up to **202** occupants.
- Community room, 1,584 sq ft, loose seating at 22 sq ft per person: 1,584 / 22 = 72.00, an
  even division, so 72 occupants.

Building total: 202 + 72 = 274 occupants.

### Fire protection inventory

- Sprinklers: wet-pipe coverage in units and corridors with residential heads in the
  dwelling units; dry-pipe coverage in the below-grade parking level.
- Alarm: addressable panel with corridor and common-area detection, single-station smoke
  alarms inside each unit, manual stations at each stair discharge.
- Standpipe: one riser in the west stair.
- Extinguishers: 28 units, 2-A:10-B:C, in corridor cabinets.

### Approved plan versus as-installed

| Item | Approved submittal called for | Field inspection found |
|---|---|---|
| Residential sprinkler heads | 4 heads per unit across 46 units, 4 x 46 = 184 heads | 176 heads; two units have no head in the walk-in closet |
| Corridor smoke detection spacing | Detectors at 28 ft on centre, 22 devices | 22 devices installed, but level-3 spacing measured 34 ft on centre |
| Below-grade dry-pipe performance | Water at the inspector test connection within 60 seconds | Witnessed delivery took 92 seconds |
| Floor landing hose connections | 1-1/2 in hose valve at every floor landing | Level 4 landing has a capped outlet and no valve |

### Egress check available for drills

The level-3 stair serves 68 occupants. Required width: 68 x 0.35 = 23.80 in, pushed up to 24
in. Provided width: 44 in.

\newpage

## B-14 Larkspur Extended-Stay Inn

### Profile

A five-storey extended-stay hotel at 700 Larkspur Bend with 84 guest suites, a ground-floor
breakfast room adjoining the lobby lounge, and two enclosed exit stairs at opposite ends of
a single central corridor.

| Attribute | Figure |
|---|---|
| Occupancy classification | Residential (R-1) |
| Construction type | Type II-A |
| Storeys above grade | 5 |
| Height to roof deck | 61 ft |
| Gross building area | 44,900 sq ft |

### Occupant load

- Guest suites, 84 suites totalling 30,894 sq ft, at 190 sq ft per person: 30,894 / 190 =
  162.60 → rounds up to **163** occupants.
- Breakfast room and lobby lounge, 2,772 sq ft, loose seating at 22 sq ft per person:
  2,772 / 22 = 126.00, an even division, so 126 occupants.

Building total: 163 + 126 = 289 occupants.

### Fire protection inventory

- Sprinklers: wet-pipe coverage throughout, residential heads in guest suites.
- Alarm: addressable panel with voice evacuation, corridor smoke detection, single-station
  smoke alarms in every suite.
- Standpipe: Class I, two risers, one in each enclosed exit stair.
- Extinguishers: 32 units, 2-A:10-B:C, in recessed corridor cabinets.
- Other: emergency illumination along the full corridor run and at both stair discharges.

\newpage

## B-15 Drayton Cold Storage Terminal

### Profile

A refrigerated distribution terminal at 88 Drayton Siding with a large freezer hall, a dry
staging dock, and an office mezzanine above the dock office. Refrigeration is an ammonia
system with an enclosed machinery room on the north wall.

| Attribute | Figure |
|---|---|
| Occupancy classification | Storage (S-1 dry staging, S-2 refrigerated hall) |
| Construction type | Type II-B |
| Storeys above grade | 1, plus an office mezzanine |
| Height to roof deck | 42 ft |
| Gross building area | 74,880 sq ft |

### Occupant load

- Refrigerated storage hall, 57,648 sq ft, at this book's made-up cold-storage density of 480
  sq ft per person: 57,648 / 480 = 120.10 → rounds up to **121** occupants.
- Dry goods staging dock, 12,600 sq ft, at 420 sq ft per person: 12,600 / 420 = 30.00, an
  even division, so 30 occupants.
- Office mezzanine, 1,760 sq ft, at 110 sq ft per person: 1,760 / 110 = 16.00, an even
  division, so 16 occupants.

Building total: 121 + 30 + 16 = 167 occupants.

### Fire protection inventory

- Sprinklers: dry-pipe coverage in the refrigerated hall, wet-pipe coverage over the staging
  dock and mezzanine.
- Alarm: addressable panel tied to ammonia detection in the machinery room, with an outdoor
  beacon at the dock apron.
- Standpipe: Class I, two risers.
- Extinguishers: 30 units on the posted plan, all 4-A:60-B:C.
- Other: emergency ventilation serving the machinery room; a listed ammonia diffusion
  arrangement discharging above the roofline.

### Approved plan versus as-installed

| Item | Approved submittal called for | Field inspection found |
|---|---|---|
| Dry-pipe air supply | Two compressors, 30-minute restore time | One compressor; restore timed at 71 minutes |
| Ammonia detection setpoint | Alarm at 25 ppm, eight sensors in the machinery room | Eight sensors present, setpoint programmed at 100 ppm |
| Ventilation interlock | Emergency ventilation starts on detector alarm | Ventilation runs only from a local manual switch |
| Extinguisher rating | All 30 units 4-A:60-B:C | 30 units present; seven are rated 2-A:10-B:C |

### Regulated materials on site

Anhydrous ammonia charge in the refrigeration system. This book's made-up ceiling for this
property is 5,500 lb; the charge recorded at the most recent inspection was 4,100 lb.

\newpage

## VALUES-INDEX

Everything a chapter author needs sits in the six tables below. If a figure is not here, it
is not a Practice Building File value, and no item should cite it.

### Index A — property master table

| ID | Property | Address | Group | Construction | Storeys | Height | Gross area | Occupant load | Plan-vs-field set |
|---|---|---|---|---|---|---|---|---|---|
| B-01 | Halloway Auditorium and Civic Theatre | 41 Halloway Reach | A-1 | II-B | 2 | 46 ft | 24,600 sq ft | 1,477 | Yes |
| B-02 | Tidewater Banquet Pavilion | 209 Tidewater Quay | A-2 | V-B | 1 | 28 ft | 13,200 sq ft | 586 | No |
| B-03 | Ridgemont Professional Tower | 1180 Ridgemont Row | B (A at grade) | I-B | 9 | 118 ft | 96,300 sq ft | 832 | Yes |
| B-04 | Sparrow Lane Elementary Annex | 76 Sparrow Lane | E | II-B | 2 | 31 ft | 28,400 sq ft | 815 | No |
| B-05 | Quill River Technical Academy | 3 Quill River Road | E (F area) | II-A | 3 | 44 ft | 41,700 sq ft | 660 | No |
| B-06 | Ferrous Line Assembly Works | 500 Ferrous Line | F-1 | III-B | 2 | 39 ft | 62,500 sq ft | 290 | Yes |
| B-07 | Cobalt Print and Bindery | 82 Cobalt Way | F-1 | II-B | 1 | 26 ft | 19,800 sq ft | 101 | No |
| B-08 | Halcyon Solvents Blending Facility | 1400 Halcyon Spur | H-3 (B annex) | II-B | 1 | 33 ft | 16,200 sq ft | 67 | Yes |
| B-09 | Meridian Rehabilitation Hospital | 250 Meridian Bank | I-2 | I-B | 4 | 58 ft | 71,600 sq ft | 537 | No |
| B-10 | Northgate Detention Annex | 9 Northgate Bastion | I-3 | I-A | 2 | 34 ft | 34,320 sq ft | 312 | Yes |
| B-11 | Pell Street Market Hall | 64 Pell Street | M | III-A | 2 | 32 ft | 26,880 sq ft | 610 | No |
| B-12 | Ashgrove Home Improvement Warehouse | 3300 Ashgrove Terrace | M (high-piled) | II-B | 1 | 37 ft | 88,400 sq ft | 1,178 | No |
| B-13 | Wren Court Apartments | 118 Wren Court | R-2 | V-A | 4 | 47 ft | 52,250 sq ft | 274 | Yes |
| B-14 | Larkspur Extended-Stay Inn | 700 Larkspur Bend | R-1 | II-A | 5 | 61 ft | 44,900 sq ft | 289 | No |
| B-15 | Drayton Cold Storage Terminal | 88 Drayton Siding | S-1 / S-2 | II-B | 1 plus mezzanine | 42 ft | 74,880 sq ft | 167 | Yes |

Sum of all fifteen property occupant loads: 8,195.

### Index B — spaces, densities and head counts

Every density in this column is a fabrication of this book. The quotient column shows the
raw division; the occupant load column shows that quotient pushed upward to the next whole
person. Where the two agree, the division came out even and no rounding step applied.

| Property | Space | Area | Density | Quotient | Occupant load |
|---|---|---|---|---|---|
| B-01 | Orchestra fixed seats | n/a | seat count, not area | n/a | 812 |
| B-01 | Balcony fixed seats | n/a | seat count, not area | n/a | 244 |
| B-01 | Standing lobby | 1,861 sq ft | 6 sq ft/person | 310.17 | 311 |
| B-01 | Stage and backstage | 2,400 sq ft | 22 sq ft/person | 109.09 | 110 |
| B-02 | Main banquet hall | 7,931 sq ft | 22 sq ft/person | 360.50 | 361 |
| B-02 | Terrace lounge, standing | 1,290 sq ft | 6 sq ft/person | 215.00 | 215 |
| B-02 | Production kitchen | 1,850 sq ft | 185 sq ft/person | 10.00 | 10 |
| B-03 | Tenant office area, all levels | 74,815 sq ft | 110 sq ft/person | 680.14 | 681 |
| B-03 | Ground-floor conference centre | 3,320 sq ft | 22 sq ft/person | 150.91 | 151 |
| B-03 | Below-grade parking and plant | n/a | unoccupied service area | n/a | not calculated |
| B-04 | Classroom area | 14,646 sq ft | 24 sq ft/person | 610.25 | 611 |
| B-04 | Cafeteria-assembly room | 3,410 sq ft | 22 sq ft/person | 155.00 | 155 |
| B-04 | Media centre and reading room | 2,308 sq ft | 48 sq ft/person | 48.08 | 49 |
| B-05 | Academic classroom wing | 11,358 sq ft | 24 sq ft/person | 473.25 | 474 |
| B-05 | Vocational shop bays | 9,350 sq ft | 55 sq ft/person | 170.00 | 170 |
| B-05 | Metal joining area | 2,660 sq ft | 175 sq ft/person | 15.20 | 16 |
| B-06 | Production floor | 43,770 sq ft | 175 sq ft/person | 250.11 | 251 |
| B-06 | Office mezzanine | 4,290 sq ft | 110 sq ft/person | 39.00 | 39 |
| B-07 | Press and bindery floor | 14,190 sq ft | 175 sq ft/person | 81.09 | 82 |
| B-07 | Front office | 2,090 sq ft | 110 sq ft/person | 19.00 | 19 |
| B-08 | Blending and drumming area | 11,290 sq ft | 225 sq ft/person | 50.18 | 51 |
| B-08 | Control and office annex | 1,760 sq ft | 110 sq ft/person | 16.00 | 16 |
| B-09 | Patient care area, levels 2 to 4 | 52,039 sq ft | 260 sq ft/person | 200.15 | 201 |
| B-09 | Therapy gym and dining hall | 6,600 sq ft | 22 sq ft/person | 300.00 | 300 |
| B-09 | Administration suite | 3,861 sq ft | 110 sq ft/person | 35.10 | 36 |
| B-10 | Housing units | 20,943 sq ft | 130 sq ft/person | 161.10 | 162 |
| B-10 | Programme and visitation | 2,860 sq ft | 22 sq ft/person | 130.00 | 130 |
| B-10 | Staff and administration wing | 2,200 sq ft | 110 sq ft/person | 20.00 | 20 |
| B-11 | Ground sales floor | 12,174 sq ft | 32 sq ft/person | 380.44 | 381 |
| B-11 | Upper sales gallery | 7,040 sq ft | 32 sq ft/person | 220.00 | 220 |
| B-11 | Shared stock room | 3,381 sq ft | 420 sq ft/person | 8.05 | 9 |
| B-12 | Warehouse-format sales floor | 68,900 sq ft | 65 sq ft/person | 1,060.00 | 1,060 |
| B-12 | Covered garden centre | 6,300 sq ft | 65 sq ft/person | 96.92 | 97 |
| B-12 | Receiving and back stock | 8,463 sq ft | 420 sq ft/person | 20.15 | 21 |
| B-13 | Dwelling units, 46 units | 38,228 sq ft | 190 sq ft/person | 201.20 | 202 |
| B-13 | Community room | 1,584 sq ft | 22 sq ft/person | 72.00 | 72 |
| B-14 | Guest suites, 84 suites | 30,894 sq ft | 190 sq ft/person | 162.60 | 163 |
| B-14 | Breakfast room and lobby lounge | 2,772 sq ft | 22 sq ft/person | 126.00 | 126 |
| B-15 | Refrigerated storage hall | 57,648 sq ft | 480 sq ft/person | 120.10 | 121 |
| B-15 | Dry goods staging dock | 12,600 sq ft | 420 sq ft/person | 30.00 | 30 |
| B-15 | Office mezzanine | 1,760 sq ft | 110 sq ft/person | 16.00 | 16 |

Twenty-two of the thirty-eight divisions above leave a remainder and therefore need the
upward step; sixteen come out even. Every one of the fifteen properties contains at least
one space that needs rounding, so an item writer never has to reach outside this table to
find one.

### Index C — fire protection inventory by property

| Property | Sprinkler arrangement | Alarm arrangement | Standpipe | Extinguishers |
|---|---|---|---|---|
| B-01 | Wet-pipe throughout, stage tower included | Addressable, voice evacuation, duct detection | Class III, 2 risers | 14 at 4-A:60-B:C |
| B-02 | Wet-pipe throughout enclosed area | Conventional zoned, no voice | None | 9 plus 1 K-rated |
| B-03 | Wet-pipe all levels, electric fire pump | Addressable, voice, fire command centre | Class I, 3 risers | 41 at 2-A:10-B:C |
| B-04 | Wet-pipe throughout | Addressable, voice, corridor detection | None | 22 plus 1 K-rated |
| B-05 | Wet-pipe all three levels | Addressable, voice, heat detection in shops | Class I, 1 riser | 27 mixed ratings |
| B-06 | ESFR over high bay, wet-pipe elsewhere | Addressable, waterflow and valve supervision | Class I, 2 risers | 36 at 4-A:60-B:C |
| B-07 | Wet-pipe throughout, sectional valve on solvent room | Conventional zoned, waterflow supervision | None | 16 at 4-A:60-B:C |
| B-08 | Foam-water deluge over process, wet-pipe elsewhere | Addressable tied to vapour detection | Class I, 1 riser | 18 hand plus 6 wheeled 125-lb |
| B-09 | Wet-pipe throughout, quick-response in sleeping areas | Addressable, private-mode staff notification | Class I, 2 risers | 54 at 2-A:10-B:C |
| B-10 | Wet-pipe, institutional tamper-resistant heads | Addressable, control-room only notification | Class I, 1 riser | 19 in locked cabinets |
| B-11 | Wet-pipe both sales levels and stock room | Addressable, voice evacuation | Class I, 1 riser | 21 at 2-A:10-B:C |
| B-12 | ESFR over rack and back stock, wet-pipe at front | Addressable, voice, pump supervision | Class I, 2 risers | 44 at 4-A:60-B:C |
| B-13 | Wet-pipe with residential heads, dry-pipe in parking | Addressable common areas, in-unit smoke alarms | 1 riser | 28 at 2-A:10-B:C |
| B-14 | Wet-pipe throughout, residential heads in suites | Addressable, voice, in-suite smoke alarms | Class I, 2 risers | 32 at 2-A:10-B:C |
| B-15 | Dry-pipe in freezer hall, wet-pipe over dock | Addressable tied to ammonia detection | Class I, 2 risers | 30 on the posted plan |

### Index D — approved plan versus as-installed, quick reference

Seven properties carry documented differences. Each row is one discrepancy an item can be
built on. The discrepancy type in the last column tells a chapter author what kind of
judgment the row supports.

| Property | Discrepancy | Type |
|---|---|---|
| B-01 | 14 stage heads at 9 ft on centre planned; 11 heads at 11 ft 6 in found | Count and spacing |
| B-01 | 38 orchestra speakers planned; 34 found | Device count |
| B-01 | Reducers on both standpipe risers planned; south riser only | Component omission |
| B-01 | 90-minute stage opening assembly planned; 45-minute installed | Rating |
| B-03 | 750 gpm at 100 psi pump planned; 500 gpm at 100 psi nameplate | Rating |
| B-03 | 27 hose valves planned; 24 found | Device count |
| B-03 | Smoke detectors at nine elevator lobbies planned; two are heat detectors | Component substitution |
| B-03 | Continuous 2-hour stair shaft planned; unsealed penetration at level 6 | Enclosure integrity |
| B-03 | 250 gpm at 100 psi topmost outlet planned; witnessed 250 gpm at 78 psi | Acceptance test result |
| B-06 | 96 ESFR heads at 10 ft by 10 ft planned; 88 heads, 11 ft by 10 ft in two bays | Count and spacing |
| B-06 | Booth actuator on the egress path planned; found inside the booth | Location |
| B-06 | 3 in standpipe riser planned; 2-1/2 in installed | Size substitution |
| B-06 | Five supervised sectional valves planned; four supervised | Supervision gap |
| B-08 | 300 gal of 3 percent foam concentrate planned; 190 gal of 6 percent found | Quantity and product substitution |
| B-08 | 12 vapour sensors at 18 in planned; nine mounted at 5 ft | Mounting height |
| B-08 | Emergency exhaust on standby power planned; on normal power only | Power source |
| B-08 | 3,600 gal containment planned; 2,400 gal measured | Capacity shortfall |
| B-08 | 6 wheeled 125-lb units planned; 4 wheeled plus 2 hand portables | Component substitution |
| B-10 | 148 tamper-resistant heads planned; 12 standard pendent found in Unit B | Component substitution |
| B-10 | 24 individually addressed detectors planned; six per zone across four zones | Addressability |
| B-10 | Lock release within 10 seconds planned; 34 seconds and one failure witnessed | Acceptance test result |
| B-10 | Four alarm-released hold-opens planned; one door held by a wedge | Closing arrangement |
| B-13 | 184 residential heads planned; 176 found, two closets uncovered | Device count |
| B-13 | Corridor detectors at 28 ft on centre planned; 34 ft measured at level 3 | Spacing |
| B-13 | Dry-pipe delivery within 60 seconds planned; 92 seconds witnessed | Acceptance test result |
| B-13 | Hose valve at every floor landing planned; level 4 capped with no valve | Component omission |
| B-15 | Two dry-pipe compressors, 30-minute restore planned; one compressor, 71 minutes | Count and performance |
| B-15 | Ammonia alarm at 25 ppm planned; setpoint programmed at 100 ppm | Setpoint |
| B-15 | Ventilation interlocked to detection planned; local manual switch only | Interlock |
| B-15 | Thirty units at 4-A:60-B:C planned; seven at 2-A:10-B:C | Rating |

### Index E — egress coefficients, worked width checks, and travel allowances

| Value | Figure |
|---|---|
| Level component coefficient | 0.22 in per occupant |
| Stairway coefficient | 0.35 in per occupant |
| Nominal single leaf, clear width | 31 in (34 in nominal leaf) |
| B-01 orchestra doors: load served / required / provided | 1,056 / 233 in / 264 in |
| B-02 terrace lounge doors: load served / required / provided | 215 / 48 in / 62 in |
| B-03 level-9 stair pair: load served / required / provided | 85 / 30 in / 88 in |
| B-04 cafeteria-assembly doors: load served / required / provided | 155 / 35 in / 62 in |
| B-09 therapy gym doors: load served / required / provided | 300 / 66 in / 72 in |
| B-12 sales floor doors: load served / required / provided | 1,060 / 234 in / 240 in |
| B-13 level-3 stair: load served / required / provided | 68 / 24 in / 44 in |
| B-06 production floor travel allowance / measured longest path | 340 ft / 268 ft |
| B-12 sales floor travel allowance / measured longest path | 380 ft / 355 ft |
| B-15 refrigerated hall travel allowance / measured longest path | 420 ft / 311 ft |

Each width check above is worked against a load that does not itself need rounding, so an
egress item and an occupant-load item can be set independently without one contaminating
the other.

### Index F — regulated materials and storage ceilings

Every ceiling below is a fabrication of this book, not a real threshold.

| Property | Material | Ceiling used in this book | Recorded at last inspection |
|---|---|---|---|
| B-05 | Oxygen and fuel-gas cylinders | 20 cylinders | 15 cylinders |
| B-06 | Finishing solvent and coating stock | 220 gal | 165 gal |
| B-07 | Ink solvent and press wash | 140 gal | 118 gal |
| B-08 | Flammable liquid, process area | 3,600 gal | 2,850 gal |
| B-08 | Inerting-system compressed gas | 24 cylinders | 18 cylinders |
| B-12 | Aerosol and paint stock, back-stock cage | 900 gal equivalent | 640 gal |
| B-12 | Pile height to sprinkler deflector | 22 ft | 19 ft 4 in |
| B-15 | Anhydrous ammonia charge | 5,500 lb | 4,100 lb |
