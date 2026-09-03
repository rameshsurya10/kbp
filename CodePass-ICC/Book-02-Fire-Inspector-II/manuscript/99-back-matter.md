\newpage

# Back Matter

# Quick-Reference Card — Three Worked Formulas

This card collects the three calculation families this book leans on hardest: occupant
load, fire-flow volume, and an allowable height-and-area check. **Every coefficient,
base figure, and multiplier below is an invented teaching value built for this book's
drills.** None of them is a real 2024 IFC, 2024 IBC, or IFSTA table entry, and none should
be carried into a real inspection or a real design calculation. Use this card to remember
the *shape* of each calculation — which numbers combine, in which order, with which
rounding rule — and always pull the actual factor for a real building from the current
adopted code.

## Occupant load

**Method:** occupant load = floor area ÷ an occupant-load factor for that space's use,
then the raw quotient is pushed **up** to the next whole person whenever any remainder
exists at all — not rounded to the nearest whole number, and never down.

**Worked example (invented figures):** a 2,400 sq ft space at this book's invented
density of 22 sq ft per person: 2,400 / 22 = 109.09 → rounds up to **110** occupants. A
quotient of 109.01 would round up exactly the same way 109.99 does — the rule doesn't
care how close the fraction sits to a whole number, only whether one exists.

**Combining spaces:** round each space's own quotient up first, then add the whole-person
results together. For three invented spaces already rounded to 361, 215, and 10 occupants:
361 + 215 + 10 = 586 total. Adding the raw quotients before rounding, or rounding the
building-wide total instead of each space, both produce a different — and wrong — figure.

**Egress-width check that rides on the same number:** required clear width = occupant
load served × an invented width coefficient for that component, pushed up to the next
whole inch. At this book's invented level-component coefficient of 0.22 in per occupant,
a served load of 215: 215 x 0.22 = 47.30 → rounds up to **48** in of required width.

## Fire flow

**Method (total volume a supply has to sustain):** required volume = required flow
(gpm) × required duration (minutes). A duration quoted in hours converts to minutes
first (hours × 60) before multiplying.

**Worked example (invented figures):** an invented required flow of 1,500 gpm sustained
for an invented duration of 60 minutes: 1,500 x 60 = 90,000 gal — the **90,000** gal
figure is the total volume the supply has to deliver across the test.

**Adequacy check (the comparison an inspector actually reasons from):** margin = flow
available at the required residual pressure − the required flow. A positive margin is
headroom; a negative margin is a shortfall no amount of favorable-sounding static
pressure talk resolves. This book's flow-test material teaches you to read a static and
residual pair against a stated demand rather than to memorize one fixed acceptable
number — the reasoning, not a table lookup, is what the exam is testing.

## Height and area

**Method (an invented, simplified teaching version — real allowable-area calculations
in the field are considerably more layered than this):** allowable area = an invented
base tabular area for the construction type, increased by an invented open-perimeter
factor expressed as added coverage.

**Worked example (invented figures):** an invented base tabular area of 12,000 sq ft for
a given construction type, increased by this book's invented open-perimeter multiplier of
1.25 for a building with generous yard clearance on more than one side: 12,000 x 1.25 =
15,000 sq ft — the **15,000** sq ft figure is the allowable area under this book's
simplified teaching version of the calculation.

**Height side of the same check:** an invented base story count for the construction
type, increased by one additional story under this book's invented sprinkler-credit rule
— a flat, teaching-only version of a real trade-off that, in the current adopted code,
depends on occupancy, sprinkler coverage, and construction type together, none of which
this card substitutes for.

\newpage

# Glossary

Forty-five terms, defined here in this book's own plain-English words — never quoted or
closely paraphrased from the 2024 IFC, the 2024 IBC, or IFSTA's *Fire Inspection and Code
Enforcement*, 9th edition. Treat every entry below as a working explanation to build
intuition, not as a substitute for the governing definition in whichever of those three
references actually applies to the term.

**Acceptance test** — a scheduled demonstration, run by the installing contractor and
observed by the inspector, that a newly installed fire protection system performs the way
its approved design says it should.

**Addressable device** — a fire alarm component that reports its own individual location
to the panel, rather than sharing one signal with every other device on the same wired
loop.

**Aisle (high-piled storage)** — a maintained open lane between stored commodity runs,
sized to keep both physical access and sprinkler-discharge patterns functioning as
designed.

**Appeal board** — the panel that hears a challenge to how a specific requirement was
applied to a specific property, rather than a challenge to whether the requirement itself
should exist.

**Chain of custody (inspection record)** — the documented, unbroken history of who
created, handled, and had access to an inspection record, which is what lets that record
be relied on later in a hearing or a legal proceeding.

**Combined occupant load** — the total load a shared egress component has to be sized for,
found by adding the already-rounded loads of every individual space that funnels through
it.

**Construction documents** — the stamped drawings and specifications a builder submits
for review before work begins, and the record an inspector later compares the finished
installation against.

**Control area** — a portion of a building set aside for storing or using a limited amount
of a regulated material before a stricter set of protection requirements applies.

**Deficiency** — a specific field condition an inspector records as falling short of what
the approved design, the adopted code, or a prior commitment called for.

**Deluge valve** — a valve that releases water to an entire array of open sprinkler or
spray heads at once when its detection system activates, rather than releasing water only
at heads individually opened by heat.

**Discrepancy** — a documented difference between what an approved plan shows and what an
inspector actually finds installed, without yet assigning fault for why the two disagree.

**Dry-pipe trip time** — the interval a dry sprinkler system takes, once a head opens, to
clear air from the piping and deliver water — a performance figure a witnessed test can
measure directly rather than assume.

**Fire watch** — a temporary assignment of trained personnel to actively monitor for fire
conditions while a required protection system is impaired or out of service.

**Flue space** — a vertical gap deliberately maintained through a storage rack or pallet
stack so water from overhead sprinklers can reach fire low in the array.

**Foam-water deluge system** — a suppression arrangement that discharges a foam-water
mixture across an open array, typically protecting a hazard too severe for standard
automatic sprinklers alone.

**Impairment** — any period during which a required fire protection system is not fully
capable of performing its intended function, whether from maintenance, a fault, or a
deliberate shutdown.

**Impairment tag** — the physical or logged notice attached to a valve or system marking
it out of service, recording who closed it, when, and why.

**Incidental use** — a smaller, specific activity inside a larger occupancy that carries
enough of its own hazard to need dedicated protection features without shifting the
building's overall classification.

**Interior finish classification** — a rating assigned to a wall, ceiling, or floor
surface material describing how it performs against flame spread compared to a reference
standard.

**Jockey pump** — a small pump that maintains normal system pressure on its own, so the
much larger fire pump doesn't cycle on and off for ordinary, minor pressure fluctuations.

**Key box** — a secured container holding building keys or access credentials, positioned
for fire department entry without forced access during an emergency response.

**Mixed occupancy** — a building containing more than one occupancy classification,
evaluated either as separated portions each meeting their own requirements, or as a whole
meeting the most restrictive classification present.

**Notice of violation** — a formal written record telling a responsible party what
condition was found out of compliance, and what correction is expected and by when.

**Notification appliance** — a fire alarm component, such as a horn, strobe, or speaker,
whose job is alerting occupants rather than sensing a fire condition.

**Nuisance alarm** — an alarm signal triggered by a real but non-hazardous condition, such
as steam, dust, or cooking smoke, rather than by an actual fire — a pattern that erodes
occupant response if it isn't corrected at the source.

**Occupant load factor** — the area-per-person figure used to convert a space's floor area
into a calculated number of occupants.

**Open-perimeter increase** — a design credit that allows a larger building footprint or
additional height when a building has more open yard space around it than a minimum
baseline assumes.

**Plan-versus-installed comparison** — the structured process of checking an as-built
condition against the approved construction documents, item by item, to identify where the
two disagree.

**Post-indicator valve** — an outdoor control valve for a fire protection water supply,
built with a visible external indicator so its open or closed position can be read from a
distance without opening the valve housing.

**Pre-test** — the informal run-through a contractor performs before a scheduled
acceptance test, intended to catch and fix problems before an inspector ever witnesses the
system.

**Punch list** — the itemized list of open discrepancies generated from a plan-versus-
installed comparison, used to track each item through correction and re-verification.

**Sensitivity (detector)** — how readily a smoke or heat detector responds to the
condition it monitors; set too high, it misses real events, and set too low, it produces
nuisance alarms.

**Sequence of operations** — the documented, step-by-step description of what a fire
protection system is supposed to do, in what order, once it activates — the standard a
functional test is actually measured against.

**Standpipe class** — a designation describing which hose connections a standpipe system
provides, and therefore whether it is intended primarily for fire department use, occupant
use, or both.

**Supervisory signal** — a fire alarm signal reporting an off-normal but non-emergency
condition, such as a closed control valve, distinct from an actual alarm condition.

**Textile wall covering** — a fabric-based finish material applied to an interior wall,
evaluated for its own flame-spread performance separately from the wall assembly beneath
it.

**Trouble signal** — a fire alarm signal reporting a system fault, such as a wiring break
or a low battery, that needs correction before the system can be relied on at full
function.

**Waterflow switch** — a device that senses moving water in a sprinkler system's piping
and reports that movement to the fire alarm panel as an alarm condition.

**Witnessed test** — any acceptance or functional test that an inspector directly observes
and records, as distinct from a contractor's own self-certified result submitted after the
fact.

**Zone (fire alarm)** — a defined portion of a building or system whose devices report
together under one shared designation, giving responders a general area rather than an
exact device location.

**Aggregate quantity** — the running total of a regulated material actually present in a
location, counted across every container and delivery rather than by any single shipment
in isolation.

**Bonding (static control)** — an electrical connection between two conductive objects
intended to equalize charge between them and prevent a spark from jumping across the gap.

**Change of use** — a shift in how a building or space is actually being used, significant
enough that its fire-and-life-safety classification needs to be evaluated against current
conditions rather than the conditions it was last approved under.

**Existing-building maintenance provision** — a requirement in the fire code aimed at
keeping an already-approved condition — an exit path, a fire door, a protection system —
functioning in ongoing operation, distinct from the design provisions that set the
condition up in the first place.

**Exposure hazard** — the risk that fire, heat, or embers travel from a burning source to
a separate building or stored hazard that never caught fire on its own.

**Field verification** — the act of physically confirming, on site, that a condition
matches what a drawing, a record, or a prior inspection assumed, rather than accepting the
paper record as current.

**Secondary containment** — a barrier, curb, or basin built to hold a spill or release from
its primary container, sized against the volume that container could actually release.

\newpage

# A Note on Reviews

If this book helped you walk into Exam 67 with a clearer sense of what "evaluate" actually
means in practice, an honest review on Amazon — even two or three sentences — helps the
next candidate decide whether this is the right prep for them. Say what worked, and just as
usefully, say what didn't; a review that names a weak spot is worth more to a stranger
deciding whether to buy than a review that only praises. Reviews are also the main way a
small, independent study-guide title like this one gets found at all, so if it was useful
to you, a few honest minutes writing one is genuinely appreciated.

\newpage

# Disclaimers, Restated

This book is an independently produced study aid. It carries **no affiliation with, and no
endorsement or sponsorship from,** the International Code Council (ICC), the International
Fire Service Training Association (IFSTA), or any organization or committee connected to
either. "ICC," "International Fire Code," "IFC," "International Building Code," "IBC,"
"IFSTA," and "Fire Inspection and Code Enforcement" remain the property of their respective
owners; this book names them solely to identify the certification exam and the reference
works it teaches candidates to navigate, under nominative fair use.

No text, table, or figure from the 2024 International Fire Code, the 2024 International
Building Code, or IFSTA's *Fire Inspection and Code Enforcement*, 9th edition, is
reproduced anywhere in this book — not a full sentence, not a close paraphrase, not a
single table row. Every real chapter or section this book names is cited by its bare
location, explained afterward in this author's own original words. Every coefficient,
density figure, flow number, quantity ceiling, and worked calculation in this book's
drills, its Practice Building File, its glossary, and the Quick-Reference Card above is
invented for teaching purposes and is never offered as a real published code value.

The exam's structure, its permitted-reference list, its scheduling method, and its passing
score all belong to ICC and can change without notice to this book's author or publisher.
**Before you rely on anything in this book, confirm directly at iccsafe.org.**

\newpage

# Before You Sit the Exam

A short checklist for your last week, built around the three things this book will not
guess at on your behalf, plus the practical logistics worth confirming alongside them.

- **Confirm the current exam edition at iccsafe.org.** This book targets the 2024-edition
  configuration of Exam 67 — the 2024 International Fire Code, the 2024 International
  Building Code, and IFSTA's *Fire Inspection and Code Enforcement*, 9th edition [VERIFY].
  A separate 2021-edition configuration of this same exam also exists, built on the 2021
  IFC and 2021 IBC alongside that same IFSTA 9th-edition text — confirm which configuration
  your own scheduled exam actually names before you assume this book still lines up [VERIFY].
- **Confirm the current permitted-reference list at iccsafe.org.** Three references are
  permitted as of this book's writing — the 2024 IFC, the 2024 IBC, and IFSTA's *Fire
  Inspection and Code Enforcement*, 9th edition — and ICC controls that list, not this book
  [VERIFY]. Bring your own copies, tabbed and indexed, in whatever physical or digital form
  your scheduling method allows.
- **Confirm the current passing score at iccsafe.org.** This book intentionally never
  states a number here, because ICC does not publish one in a form safe to repeat as
  settled fact. Anyone who tells you a specific passing score secondhand is guessing; the
  only source worth trusting is ICC's own site on the day you check it [VERIFY].
- **Confirm your scheduling and identification requirements.** Exam 67 runs on demand
  through PRONTO, either remotely proctored or at a test center, and the confirmation you
  receive at booking will list exactly what identification and reporting-time requirements
  apply to your specific appointment [VERIFY].
- **Remember this book itself doesn't travel with you.** ICC's own exam rules exclude study
  guides and practice-question materials from the testing room — this book built the
  judgment and the navigation speed beforehand; the room only has your three approved
  references and you [VERIFY].
- **Recheck your rounding instinct one last time.** Occupant load rounds up on any
  remainder, however small, and required egress width follows the same rule — the Quick-
  Reference Card above exists so a habit you built over hundreds of practice items doesn't
  slip in the last week before test day.

\newpage
