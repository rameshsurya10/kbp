<!-- drafting-notes
Ch 99: Back matter, closing the manuscript. Nine sections, each separated by \newpage per
convention: (1) the Formula Card — an original-layout compact reference table covering all
fourteen formula/decision-flow rows from Chapters 12 and 12b's nine calculation-bench
stations, cross-checked term-for-term against those two chapters' own formula statements
(same variable letters, same operator order, same multiplier/factor placement, same
decision-flow phrasing) so the card is a faithful original restatement, not a new or drifted
version — see the cross-check note below the table; (2) a unit-conversion sheet (psi/kPa/MPa/
bar, in/mm, ft/m, mils/in, mpy/mm-yr, °F/°C, plus the constants already taught in the body);
(3) a ~40-term glossary in this book's own original words, no code text, piping-specific
(deadleg, injection point, soil-to-air interface, small-bore connection, Ej/Ec, blank) rather
than Book 1's vessel-focused term set; (4) an exam-day checklist (pre-exam + in-exam),
carrying one genuinely new [VERIFY] claim (calculator policy) beyond what earlier chapters
already tag, plus restatements of the exam-format/eligibility/effectivity-sheet claims
already tracked in SME-PUNCHLIST.md; (5) "What to study if you failed," keyed to the
"meaningful, not rare, failure share, no exact published figure" pass-rate framing already
established in `01-exam-decoded.md` §1.6 and this book's own closed-book/open-book split,
mirroring (in original wording) the "Retaker" reader path already established in
`00-front-matter.md`; (6) cross-sell to the WeldPass CWI series (same pen name, same
publisher voice, reused near-verbatim from Book 1 since the WeldPass series description
itself hasn't changed) plus a Book 1 (API 510) back-sell and a no-date forward-sell to
PressurePass Book 3 (API 653); (7) a short, non-pushy review request; (8) a compact repeat
of the front matter's API/ASME/ASM non-affiliation and no-reproduction disclaimers, updated
for Book 2's own eleven-document reference stack; (9) an About the Author page for Cole
Brandt that does not claim any certification or fabricated credential, matching Book 1's
posture exactly.

No API 570/RP 571-578/ASME V/IX/B16.5/B31.3/PCC-2 text is reproduced anywhere below — the
Formula Card teaches every calculation-bench relationship in this book's own original layout
(a compact "what it gives you / formula / terms" table, structurally unlike any ASME or API
table), and the glossary defines every term in original plain-English phrasing, never quoting
or closely paraphrasing a code definition. Real-fact claims carry [VERIFY]; every [VERIFY] tag
below either restates a claim already carrying an SME-PUNCHLIST.md row (this file added to
that row's Chapter column) or is the one new claim (calculator policy) already given its own
new row, SME-PUNCHLIST.md row 30, when `24-rapid-fire-drill.md` was drafted — this file
restates that same claim rather than creating a second new row for it. Comment stripped at
build.
-->

\newpage

# Back Matter

# The Formula Card

Every calculation this book teaches, in one place. Same letters, same order, same decision
logic as Chapters 12 and 12b — this card is a faster reference for review, not a new version
to relearn.

| What it gives you | Formula | Terms |
|---|---|---|
| Metal loss | loss = t\_earlier − t\_later | Two dated thickness readings at the same CML. |
| Corrosion rate | rate (mils/yr) = (t\_earlier − t\_later) × 1,000 ÷ years [in]; rate (mm/yr) = (t\_earlier − t\_later) ÷ years [mm] | years = time elapsed between the two readings; governs on whichever rate is more conservative when short- and long-term disagree [VERIFY]. |
| Remaining corrosion allowance (RCA) | RCA = t\_actual − t\_required | t\_actual = latest field reading; t\_required = the bare thickness the pipe-thickness formula below demands. |
| Remaining life | remaining life = RCA ÷ corrosion rate | Same units top and bottom (mils ÷ mils/yr, or mm ÷ mm/yr). |
| Interval logic | next interval ≈ ½ × remaining life, checked against a maximum interval cap [VERIFY] | RBI may adjust the result within its own governing rules, as a modifier, not a bypass [VERIFY]. |
| Weld-joint / casting quality factor | Ej (welded seam) or Ec (casting) — selected, not calculated, from a fabrication/examination-basis table | Supplemental NDE can raise either factor to a higher category; it never lowers one [VERIFY the exact provision]. |
| Pipe minimum thickness / MAWP | t = PD ÷ (2(SEj + PY)) · MAWP = 2SEjt ÷ (D − 2Yt) | P = design (or corroded-condition) pressure, D = OUTSIDE diameter, S = allowable stress, Ej = weld-joint (or Ec = casting) quality factor, Y = temperature coefficient, t = thickness. |
| CA direction | Add CA only for a new/as-built minimum thickness; never add it when checking a current actual reading | A current reading already reflects whatever CA has been consumed by service. |
| Test pressure | test pressure = multiplier × MAWP × (S\_test ÷ S\_design) | Multiplier ≈ 1.5 hydrostatic / 1.1 pneumatic [VERIFY]; the stress ratio corrects for allowable-stress differences between test and design temperature. |
| Impact-test exemption | Path 1: reference-table lookup by class + thickness. Path 2: a documented tested-basis margin. Testing required only when neither path clears the MDMT [VERIFY] | A decision flow, not a formula — work Path 1 first. |
| Preheat / PWHT trigger | Family-specific minimum preheat temperature + PWHT-trigger thickness, keyed to material P-No. family [VERIFY] | Thickness alone never decides; match the correct family's own threshold. |
| Thermal expansion | ΔL = L × α × ΔT | L = run length between anchors; α = this problem's stated coefficient; ΔT = installation-to-design temperature change. |
| Flange rating (interpolated) | rating(T) = rating(T\_low) + (rating(T\_high) − rating(T\_low)) × (T − T\_low) ÷ (T\_high − T\_low) | Rating falls as temperature rises, so the lowest tabulated temperature row is always the ceiling. |
| System hydrotest pressure (this book's own rule) | system hydrotest pressure = 1.5 × rating at 100 °F | This book's own invented teaching convention, not a B16.5 requirement. |
| Permanent blank thickness | t = d × √(3P ÷ (16SEj)) | d = bore diameter the blank closes off; a flat-plate relationship, distinct from the pipe-wall (Barlow) family above. |

**Cross-check note:** every row above restates its source station's own formula, variable
letters, and decision-flow wording exactly as Chapters 12 and 12b state it — no relationship,
multiplier, or trigger direction on this card has been re-derived or altered from how the
calculation-bench chapters themselves teach it.

**Radius/diameter convention:** unless a problem explicitly states a corroded/current
diameter, treat D as the original nameplate outside diameter for every formula on this card.

\newpage

# Unit-Conversion Sheet

| Convert | Relationship |
|---|---|
| Pressure | 1 psi = 6.894757 kPa = 0.006894757 MPa = 0.0689476 bar |
| Length | 1 in = 25.4 mm |
| Length | 1 ft = 0.3048 m |
| Thickness | 1,000 mils = 1 in |
| Corrosion rate | 1 mpy (mil/yr) = 0.0254 mm/yr |
| Temperature | °C = (°F − 32) × 5⁄9 · °F = (°C × 9⁄5) + 32 |

**Constants this book uses repeatedly:**

- **1.5 / 1.1** — the commonly cited hydrostatic and pneumatic test-pressure multipliers
  [VERIFY the exact multiplier values against current code].
- **½ × remaining life** — the base inspection-interval rule, always checked against a
  maximum interval cap [VERIFY].

Multiply a test-pressure or interval constant exactly as shown in the Formula Card above —
the constant itself never changes with the problem.

\newpage

# Glossary

Plain-English definitions of the terms this book uses most, in this book's own words —
always defer to the current API 570, the RP 571-578 series, ASME BPVC Sections V/IX, ASME
B16.5, ASME B31.3, and ASME PCC-2 themselves for exact, current, governing definitions.

**Alteration** — a physical change that moves a piping circuit outside its original design
basis, requiring an engineering evaluation before it can proceed.

**Authorized Piping Inspector** — the certified individual whose determination governs an
in-service piping inspection's findings.

**Body of Knowledge (BOK)** — API's published outline of exactly what the exam covers and
which reference-document editions apply to a given exam window.

**Casting quality factor (Ec)** — the fraction, at most 1.00, a cast component is credited
based on how completely its casting was examined.

**Closed-book half** — the portion of the exam answered from memory alone, with no reference
material available.

**CML (condition-monitoring location)** — a marked, repeatable point on a piping circuit
where thickness readings are taken over time so they can be compared point-for-point.

**Corrosion allowance (CA)** — extra thickness given at design time, above bare required
thickness, to absorb expected in-service metal loss.

**Corrosion rate** — the average rate at which wall thickness has been lost between two
dated readings at the same CML.

**CUI (Corrosion Under Insulation)** — corrosion developing beneath insulation, driven by
trapped moisture rather than the process fluid inside the piping.

**Damage mechanism** — the underlying physical or chemical process that actually degrades
piping material.

**Damage mode** — the observable category of resulting damage (thinning, cracking,
blistering) that one or more damage mechanisms can produce.

**Deadleg** — a low-flow or no-flow branch or section of piping where whatever the process
stream carries can settle out and concentrate.

**Effectivity sheet (Publications Effectivity Sheet)** — API's published index locking down
which edition, addendum, and section range of each reference document applies to a specific
exam window.

**Engineer (piping engineer, role)** — the party providing the engineering evaluation
whenever work under consideration could affect a piping circuit's design basis.

**Essential variable** — a welding parameter that, if changed, requires a procedure to be
re-qualified with new supporting test data before further use.

**External inspection** — examining a piping circuit's outward-facing condition without
taking it out of service.

**Injection point** — a location where a chemical or treating fluid is introduced into a
piping circuit, a piping-specific hot spot for concentrated, localized damage.

**Inspection organization** — the party employing or engaging the certified inspector who
signs off on an inspection's findings.

**Joint efficiency / weld-joint quality factor (Ej)** — a fraction, at most 1.00, credited
to a welded pipe seam based on how completely it was examined.

**MAWP (Maximum Allowable Working Pressure)** — the highest pressure a piping circuit, or
one of its parts, is rated to carry at a stated temperature.

**MDMT (Minimum Design Metal Temperature)** — the coldest metal temperature a piping circuit
is designed and rated to safely operate at.

**Metal loss** — the simple difference between an earlier and a later thickness reading at
the same location.

**Morphology** — the physical appearance a mechanism's damage takes: its shape,
distribution, and typical location.

**Non-essential variable** — a welding parameter that can change without new qualification
testing, though it should still be documented.

**Nondestructive examination (NDE)** — any inspection method that evaluates a component
without damaging it.

**On-stream (in-service) inspection** — an inspection performed while a piping circuit stays
in operation, without a shutdown or physical entry.

**Open-book half** — the portion of the exam answered using on-screen reference documents
supplied at the workstation.

**Owner/user** — the party retaining overall responsibility for a piping circuit's
inspection program.

**Permanent blank** — a flat, unreinforced plate welded across a pipe end or spare
connection, capping it off entirely.

**PMI (Positive Material Identification)** — field verification that an installed piping
component's actual material matches its required specification.

**PQR (Procedure Qualification Record)** — the proof-test record documenting that a WPS's
recipe genuinely produces sound weld metal.

**PWHT (Post-Weld Heat Treatment)** — a controlled heating step applied after welding to
relieve residual stress and modify microstructure.

**Remaining corrosion allowance (RCA)** — the unused portion of a piping circuit's original
design margin, right now.

**Remaining life** — how many more years a location's current corrosion rate can run before
it reaches its required minimum thickness.

**Repair** — work that restores a piping circuit to a condition suitable for continued safe
operation within its existing design basis.

**Repair organization** — the party performing the physical repair or alteration work.

**Rerating** — changing a piping circuit's officially recognized MAWP, temperature limits,
or both, following an engineering fitness confirmation.

**Risk-based inspection (RBI)** — a structured, documented process that can modify an
inspection interval based on assessed risk, within its own governing rules.

**Small-bore connection** — a narrow branch fitting (thermowell, gauge, vent, drain) tapped
off a larger run, a piping-specific hot spot for several mechanisms.

**Soil-to-air interface** — the short transition where a buried piping run rises above
grade, where coating, moisture, and aeration all change sharply.

**Static head** — the extra pressure a column of liquid exerts below its surface, on top of
vapor-space design pressure.

**Susceptible material or component** — the specific material, geometry, or piping detail
that must be present for a given damage mechanism to operate at all.

**WPQ (Welder Performance Qualification)** — the record documenting that an individual
welder can produce an acceptable weld under a specific qualified procedure.

**WPS (Welding Procedure Specification)** — the written instruction sheet for how a given
weld is supposed to be made, in advance of any production welding.

\newpage

# Exam-Day Checklist

## Before you leave the house

- **Registration and eligibility confirmed.** Verify your registration is active and that
  you still meet the current eligibility ladder for your exam window [VERIFY].
- **Effectivity sheet checked.** Pull the Publications Effectivity Sheet for your specific
  exam window and confirm the reference-document editions you studied still match it
  [VERIFY].
- **ID ready.** Bring the identification your confirmation materials require — check the
  specific requirement for your testing center rather than assuming a general rule
  [VERIFY].
- **Calculator policy confirmed.** Confirm what calculator, if any, is permitted at your
  specific testing center before exam day — this can vary by center and by exam window
  [VERIFY]. Do not assume your own calculator will be allowed in the room.
- **Logistics locked down.** Know your reporting time, your testing center's location, and
  what you may and may not bring into the testing room beyond identification [VERIFY].

## In the room

- **Pace each half separately.** Budget the closed-book clock as a memory-retrieval clock
  and the open-book clock as a lookup-and-apply clock — do not carry one half's pacing
  habit into the other (Chapter 1 §1.2-1.3).
- **Warm up the on-screen navigation before the clock matters.** If the testing station
  offers any practice or tutorial screen, use it to confirm how search and bookmark-style
  navigation actually behave on that specific interface, before your first open-book
  question starts the real clock [VERIFY].
- **Run the search-term or TOC-jump method on every open-book item.** Pick the fastest
  entry point, jump and confirm, apply and move on (Chapter 13 §13.3).
- **Let the archetype table triage first.** A calculation, a mechanism-ID scenario, a
  component-practice question, a relief-device question, a record review, and a repair
  question each point to a different document before you read a single word of it
  (Chapter 13 §13.4).
- **Flag and move on.** A flagged, best-guess answer beats a blank one, and a blank one
  beats a rushed pass through everything that follows it.
- **Trust the rapid-fire drill's recall, not a re-derivation.** If a fact from the
  rapid-fire chapter surfaces instantly, answer and move — do not spend closed-book clock
  re-proving something you already know cold.

\newpage

# What to Study If You Failed

API does not publish an exact pass-rate figure, but a real, not rare, share of candidates
sit for a second attempt — and a second attempt prepared the same way as the first tends to
produce the same result. Before you re-open every chapter from page one, diagnose which half
actually cost you the points.

**If the closed-book half sank you.** Go back through Part 2 (Chapters 2 through 11) and the
three Mixed Reviews chapter by chapter, and be honest about which chapters you moved through
fastest the first time — those are usually the ones that need the slowest second pass, not
the ones you remember struggling with. Chapter 5's fifteen damage mechanisms and Chapter 8's
WPS/PQR/WPQ review method are the two heaviest closed-book concentrations in this book; if
either felt shaky on exam day, start there.

**If the open-book half sank you.** The open-book half rarely fails a candidate on
knowledge — it fails a candidate on speed and on landing in the wrong document. Re-drill
Chapter 13's eleven structure maps until the "which document opens first" table (§13.4) is
automatic, then re-run the Chapter 13 find-the-paragraph drill and the open-book simulated
exam (Chapter 22) against the clock, timing yourself exactly as you will be timed on the
real day.

**If the calculation bench sank you.** Go back to Chapters 12 and 12b and rework every
worked example by hand again, in both unit systems, before touching a single drill item. A
calculation-bench miss is almost always a formula-selection error (the wrong station, the
wrong direction, the wrong unit, the wrong material family) rather than a knowledge gap —
the Formula Card at the front of this back matter is built specifically to catch that kind
of error at a glance.

**If you are not sure which half cost you.** Retake both simulated exams (Chapters 21 and
22) under full timed conditions, and track your accuracy by station and by chapter, not just
by an overall score. A single overall percentage hides exactly the information you need to
study efficiently the second time.

Whatever the diagnosis, do not simply reread. Re-drill, and re-time yourself doing it.

\newpage

# Where to Go Next

**If you are also pursuing CWI welding-inspector certification.** This book's author, Cole
Brandt, also writes the **WeldPass** series for the AWS Certified Welding Inspector exam — a
three-book set covering the exam's three independently scored parts: **Book 1, Part A
Fundamentals** (the closed-book welding-process and metallurgy knowledge base); **Book 2,
Part B Practical** (hands-on weld-measurement and specification judgment); and **Book 3,
Part C Code Navigation** (open-book code-book lookup speed, covering both AWS D1.1 and API
1104 tracks). Piping-inspection and welding-inspection careers overlap heavily, and readers
moving between the two credentials tend to find the open-book navigation discipline this
book taught in Chapter 13 transfers directly.

**Already covered the vessel side?** This is **Book 2 of the PressurePass series**. Book 1
covers **API 510 (Pressure Vessel Inspector)** in the same closed-book-core /
calculation-bench / open-book-navigation format — readers pursuing both fixed-equipment
credentials tend to find the two books reinforce each other, since API 510 and API 570 share
much of the same inspection philosophy even where the specific reference stacks differ.

**More PressurePass books are coming.** A third focused, single-credential guide is planned
for the same fixed-equipment inspection family: **API 653 (Aboveground Storage Tank
Inspector)**, built on this same closed-book-core / calculation-bench / open-book-navigation
structure. Watch for it under the same PressurePass name.

\newpage

# A Small Favor

If this guide helped you study — or even if it just helped you understand where you stood
before exam day — a short, honest review helps the next candidate decide whether it is worth
their time. You do not need to write an essay; a sentence or two about what actually worked
for you is genuinely useful, and it is one of the main ways an independent study guide like
this one gets found by the people who need it. Thank you, and good luck on the exam.

\newpage

# Disclaimers, Restated

This guide is an independent study aid. It is **not affiliated with, authorized by,
endorsed by, or sponsored by** the American Petroleum Institute (API), the American Society
of Mechanical Engineers (ASME), or ASM International. "API," "API 570," the API RP
designations referenced in this book (API RP 571, 574, 576, 577, and 578), the ASME Boiler
and Pressure Vessel Code Section designations (Section V and Section IX), "ASME B16.5,"
"ASME B31.3," and "ASME PCC-2" are trademarks of their respective owners, used here solely
to identify the certification exam and the reference publications this guide prepares
candidates for, under nominative fair use.

This book reproduces **no text** from API 570, API RP 571, API RP 574, API RP 576, API RP
577, API RP 578, ASME BPVC Section V, ASME BPVC Section IX, ASME B16.5, ASME B31.3, or ASME
PCC-2 — not a clause, not a table entry, not a close paraphrase. Every reference to a real
paragraph, table, or article in this book cites only its location and topic, in the author's
own original words. Numbers used for calculations throughout this book — allowable stresses,
dimensions, pressures, thickness readings, flange ratings — are invented for teaching
purposes, drawn from this book's own Practice Piping Circuit File and Practice Flange Table,
and are never presented as real values published in any B31.3 or B16.5 table.

Reference-document editions and exam procedures change over time. **Confirm your specific
exam window's Publications Effectivity Sheet, and use only the current official editions of
every reference document, before you rely on any location cited in this book.**

\newpage

# About the Author

**Cole Brandt** researches and writes exam-preparation guides for technical certification
exams in the skilled trades and inspection professions. The PressurePass series applies that
same approach to fixed-equipment inspection certification, continuing here with API 570 —
building the working knowledge, calculation fluency, and open-book navigation speed a
candidate needs, organized the way the real exam is actually structured, rather than as a
loose collection of practice questions.

*This is an independent study guide and is not affiliated with, authorized by, or endorsed
by the American Petroleum Institute (API), the American Society of Mechanical Engineers
(ASME), or ASM International. No text from API 570, API RP 571, API RP 574, API RP 576, API
RP 577, API RP 578, ASME BPVC Section V, ASME BPVC Section IX, ASME B16.5, ASME B31.3, or
ASME PCC-2 is reproduced anywhere in this book.*
