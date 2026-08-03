<!-- drafting-notes
Ch 99: Back matter, closing the manuscript — the final file in the FINAL book of the
PressurePass series. Nine sections, each separated by \newpage per convention: (1) the Formula
Card — an ORIGINAL layout distinct from Books 1-2's own back-matter table shape: grouped by the
nine Chapter 12/12b calculation-bench STATIONS (a "Station | What it computes | Formula /
decision rule | Key terms" table) rather than an ungrouped formula list, cross-checked
term-for-term against Chapters 12 and 12b's own formula statements (same variable letters, same
operator order, same multiplier/factor placement, same decision-flow phrasing) so the card is a
faithful original restatement, not a new or drifted version — see the cross-check note below the
table; (2) a unit-conversion sheet (psi/kPa/MPa, in/mm, ft/m, deg F/deg C, mpy/mm-yr) matching
19-practice-tank-file.md's own conversions; (3) a 44-term glossary in this book's own original
words, no code text, tank-specific (annular plate, shell course, appurtenance, governing course,
shell-to-bottom corner, MRT, cathodic protection) rather than Book 1's vessel-focused or Book 2's
piping-focused term sets; (4) an exam-day checklist (pre-exam + in-exam), carrying one genuinely
new [VERIFY] claim (calculator policy, SME-PUNCHLIST.md row 44 — same new row 24-rapid-fire-
drill.md's card 60 was given) plus restatements of the exam-format/eligibility/effectivity-sheet
claims already tracked in SME-PUNCHLIST.md; (5) "What to study if you failed," keyed to the
"meaningful, not rare, failure share, no exact published figure" pass-rate framing already
established in 01-exam-decoded.md section 1.6, and this book's own closed-book/open-book split,
mirroring (in original wording) the "Retaker" reader path already established in
00-front-matter.md; (6) cross-sell to the WeldPass CWI series (same pen name, same publisher
voice, reused near-verbatim from Books 1-2 since the WeldPass series description itself hasn't
changed) plus a back-sell to BOTH Book 1 (API 510) and Book 2 (API 570) as PUBLISHED, "completes
the series" framing — this is Book 3 of 3, the FINAL book, so there is deliberately no
forward-sell to a fourth PressurePass title; (7) a short, non-pushy review request; (8) a compact
repeat of the front matter's API/ASME/ASM non-affiliation and no-reproduction disclaimers,
updated for Book 3's own ten-document reference stack; (9) an About the Author page for Cole
Brandt that does not claim any certification or fabricated credential, matching Books 1-2's
posture exactly, updated to note this book completes the series.

No API 653/650/571/575/576/577/651/652/ASME V/IX text is reproduced anywhere below — the Formula
Card teaches every calculation-bench relationship in this book's own original layout (a
station-grouped table, structurally unlike any ASME or API table, and structurally distinct from
Books 1-2's own ungrouped back-matter formula lists), and the glossary defines every term in
original plain-English phrasing, never quoting or closely paraphrasing a code definition.
Real-fact claims carry [VERIFY]; every [VERIFY] tag below either restates a claim already
carrying an SME-PUNCHLIST.md row (this file added to that row's Chapter column where applicable)
or is the one new claim (calculator policy) already given its own new row, SME-PUNCHLIST.md row
44, when 24-rapid-fire-drill.md was drafted — this file restates that same claim rather than
creating a second new row for it. Comment stripped at build.
-->

\newpage

# Back Matter

# The Formula Card

Every calculation this book teaches, grouped by the nine calculation-bench stations from
Chapters 12 and 12b. Same letters, same order, same decision logic as those two chapters — this
card is a faster reference for review, not a new version to relearn.

| Station | What it computes | Formula / decision rule | Key terms |
|---|---|---|---|
| 1 — Metal loss, corrosion rate, RCA, remaining life, interval | metal loss; corrosion rate; remaining corrosion allowance; remaining life; next-interval guidance | metal loss = t\_earlier − t\_later. rate (mils/yr) = (t\_earlier − t\_later) × 1,000 ÷ years [in]; rate (mm/yr) = (t\_earlier − t\_later) ÷ years [mm]. RCA = t\_actual − t\_min. remaining life = RCA ÷ corrosion rate. Next interval ≈ ½ × remaining life, checked against a maximum interval cap [VERIFY]. | Governs on the single worst-performing point's remaining life, never a blended average across a survey; whichever rate is more conservative (faster) governs when short- and long-term rates disagree [VERIFY]. |
| 2 — Joint efficiency (E) | Which E applies to a shell course's vertical-seam calculations | E is SELECTED, not calculated, by matching a course's construction-time examination basis (full RT / spot RT / no RT) to a table [VERIFY the exact category boundaries]. | More complete radiographic examination raises E, up to 1.00; it never lowers it. |
| 3 — Maximum fill height (this book's signature AST calculation) | Maximum liquid height a course's current thickness supports above its own base; the inverse, required thickness for a target height | H = S·E·t ÷ (2.6·D·G). Inverse: t\_min = 2.6·D·G·H ÷ (S·E). | D = the tank's constant NOMINAL shell diameter, never a radius or corroded-condition diameter. Whole-tank governing course = whichever course gives the SMALLEST absolute maximum-fill elevation (its own base elevation + its own H). |
| 4 — Weld sizes, shell & roof openings | Required fillet-weld leg size for a nozzle or manway attachment | leg = 0.7 × (thinner of the neck and the landing shell/roof plate), using CURRENT (latest field) thickness, rounded UP to the nearest 1/16 in. | This book's own invented practice rule, not a real API 650/653 weld-sizing provision. |
| 5 — Hot tapping | Whether a course has enough margin to safely accept a hot-tap connection in service | margin = t\_latest − t\_min. PASS if margin ≥ 0.1875 in, else FAIL. | Always use the LATEST actual reading; nominal thickness overstates the margin. This book's own invented practice rule. |
| 6 — Settlement (cosine-curve fit) | The tank-wide rigid-tilt trend and each point's local deviation from it | y(θ) = C + A·cos θ + B·sin θ, where C = mean(y), A = (2/n)·Σ(y·cos θ), B = (2/n)·Σ(y·sin θ), R = √(A² + B²), phase = atan2(B, A). Residual at a point = measured − fitted. | TWO separate acceptance checks: rigid-tilt ratio R ÷ D vs. a stated allowable; largest \|residual\| vs. a stated allowable deviation [VERIFY the exact two-category framing]. A tank can pass one and fail the other. |
| 7 — Number of settlement points | How many survey points a settlement evaluation needs | points = circumference ÷ 32 ft, rounded UP to the next EVEN number, floored at 8 regardless of tank size. | This book's own invented guideline, not a real API 653 Annex B minimum-point-count provision. |
| 8 — Impact-test exemption | Whether formal impact testing is required for a shell course | Path 1: reference-table lookup by material class + governing thickness. Path 2: a documented on-file tested-basis margin. Testing required only when NEITHER path clears the actual/intended MDMT [VERIFY]. | A material group's evaluation is anchored to that group's THICKEST course, the more limiting case [VERIFY]. |
| 9 — Existing tank shell minimum thickness | Whether a course's current thickness still clears its own required floor | t\_min = 2.6·D·G·H ÷ (S·E) — the SAME relationship Station 3 uses, run from the opposite framing. | Adequate at or above t\_min; below t\_min routes to engineering evaluation rather than a routine continued-service sign-off [VERIFY]. |

**Cross-check note:** every row above restates its source station's own formula, variable
letters, and decision-flow wording exactly as Chapters 12 and 12b state it — no relationship,
multiplier, or trigger direction on this card has been re-derived or altered from how the
calculation-bench chapters themselves teach it. Station 3's H-formula and Station 9's t\_min
formula are deliberately shown as the same relationship, because they are — the two stations
apply it from opposite directions, not two different formulas.

**Diameter convention:** unless a problem explicitly states a corroded/current diameter, treat D
as the tank's constant nominal shell diameter for every formula on this card, in every station.

\newpage

# Unit-Conversion Sheet

| Convert | Relationship |
|---|---|
| Pressure | 1 psi ≈ 0.00689476 MPa (≈ 6.894757 kPa) |
| Length | 1 in = 25.4 mm |
| Length | 1 ft = 0.3048 m |
| Thickness | 1,000 mils = 1 in |
| Corrosion rate | 1 mpy (mil/yr) = 0.0254 mm/yr |
| Temperature | °C = (°F − 32) × 5⁄9 · °F = (°C × 9⁄5) + 32 |

**Constants this book uses repeatedly:**

- **0.7 / 1/16 in** — this book's practice weld-leg multiplier and rounding increment (Station 4;
  invented teaching tool, not a real weld-sizing provision).
- **0.1875 in** — this book's practice hot-tap margin threshold (Station 5; invented teaching
  tool, not a real API 653 provision).
- **32 ft / 8-point floor** — this book's practice settlement-point-spacing target and absolute
  floor (Station 7; invented guideline, not a real Annex B provision).
- **2.6** — the fixed geometric/unit-conversion constant inside the maximum-fill-height
  relationship (Station 3/9); never drop it, and never drop G alongside it.

Apply a constant exactly as shown on the Formula Card above — the constant itself never changes
with the problem.

\newpage

# Glossary

Plain-English definitions of the terms this book uses most, in this book's own words — always
defer to the current API 653, API Standard 650, the RP 571/575/576/577/651/652 series, and ASME
BPVC Sections V and IX themselves for exact, current, governing definitions.

**Alteration** — a physical change that moves a tank outside its original design basis, requiring
an engineering evaluation before it can proceed.

**Annular plate** — the ring of bottom plate at the shell's perimeter, especially exposed to
trapped moisture and a frequent focus of soil-side corrosion inspection.

**Appurtenance** — a nozzle, ladder, gauge well, or similar fitting attached to a tank, one of the
four components API 653 findings are organized around.

**Authorized Aboveground Storage Tank Inspector** — the certified individual whose sign-off
closes out an in-service tank finding or suitability determination.

**Body of Knowledge (BOK)** — API's published outline of exactly what the exam covers and which
reference-document editions apply to a given exam window.

**Bottom (floor plate)** — the tank component resting on the foundation, one of the four
components API 653 findings are organized around.

**Cathodic protection (CP)** — an electrochemical method of controlling corrosion on a tank
bottom's underside or other buried/submerged surfaces.

**Change-of-service evaluation** — re-checking whether a tank's existing condition and materials
remain appropriate when the stored product changes.

**Closed-book half** — the portion of the exam answered from memory alone, with no reference
material available.

**Corrosion allowance (CA)** — extra thickness given at design time, above bare required
thickness, to absorb expected in-service metal loss.

**Corrosion averaging** — this book's governing convention that a survey's remaining-life figure
tracks the single worst-performing point, never a blended average across the whole survey.

**Corrosion rate** — the average rate at which wall thickness has been lost between two dated
readings at the same location.

**CUI (Corrosion Under Insulation)** — corrosion developing beneath insulation, driven by trapped
moisture rather than the stored product inside the tank.

**Damage mechanism** — the underlying physical or chemical process that actually degrades tank
material.

**Damage mode** — the observable category of resulting damage (thinning, cracking, gouging) that
one or more damage mechanisms can produce.

**Effectivity sheet (Publications Effectivity Sheet)** — API's published index locking down which
edition, addendum, and section range of each reference document applies to a specific exam
window.

**Engineer (role)** — the party providing the engineering evaluation whenever work under
consideration could affect a tank's design basis.

**Existing tank shell minimum thickness (t\_min)** — the computed floor a shell course's own
design basis and current design liquid height require today.

**External inspection** — examining a tank's outward-facing condition without taking it out of
service.

**Fixed roof** — a tank roof of a stationary design, distinct from a floating roof's own
seal-system inspection concerns.

**Floating roof** — a tank roof that rides on the stored liquid's surface, adding seal-system
deterioration and level-floating condition to its inspection scope.

**Foundation** — the structure a tank bottom rests on, inspected separately for cracking,
erosion, and uneven settlement.

**Governing course** — whichever shell course produces the smallest absolute maximum-fill
elevation among all courses, or the thickest course in a material group's impact-test-exemption
evaluation — the specific course that limits the whole-tank evaluation.

**Hot tapping** — welding a new connection onto a shell course or nozzle while the tank remains
in service.

**Impact-test exemption** — a determination that a shell course does not require formal Charpy
impact testing to confirm ductile behavior at its minimum design metal temperature.

**Inspection organization** — the party employing or engaging the certified inspector who signs
off on an inspection's findings.

**Internal inspection** — examining a tank's interior bottom, shell, and roof directly, requiring
the tank drained, cleaned, and entered.

**Joint efficiency (E)** — a fraction, at most 1.00, credited to a shell course's vertical seam
based on how completely it was examined at construction.

**Lining** — a protective coating system applied to a tank bottom, evaluated for material type,
failure causes, and application/surface-preparation practice.

**Maximum fill height (H)** — the highest liquid level a shell course's current thickness can
support above that course's own base.

**MDMT (Minimum Design Metal Temperature)** — the coldest metal temperature a shell course is
designed and rated to safely operate at.

**MRT (Minimum Remaining Thickness)** — a forward-looking floor a component's thickness must stay
above until the next scheduled inspection.

**NDE (Nondestructive examination)** — any inspection method that evaluates a component without
damaging it.

**On-stream (UT thickness) inspection** — an inspection performed while a tank stays in service,
using exterior ultrasonic thickness readings rather than physical entry.

**Open-book half** — the portion of the exam answered using on-screen reference documents
supplied at the workstation.

**Owner/operator** — the party retaining overall responsibility for a tank's inspection program.

**PMI (Positive Material Identification)** — field verification that an installed tank
component's actual material matches its required specification.

**PQR (Procedure Qualification Record)** — the proof-test record documenting that a WPS's recipe
genuinely produces sound weld metal.

**Reconstruction** — dismantling and re-erecting a tank, often at a new site, with re-derived
minimum required thickness.

**Remaining corrosion allowance (RCA)** — the unused portion of a location's margin above bare
required thickness, right now.

**Remaining life** — how many more years a location's current corrosion rate can run before it
reaches its required minimum thickness.

**Repair** — work that restores a tank to a condition suitable for continued safe operation
within its existing design basis.

**Repair organization** — the party performing the physical repair or alteration work.

**Rerating** — changing a tank's officially recognized operating parameters, most notably a shell
course's maximum permitted fill height, following an engineering fitness confirmation.

**Settlement (rigid-tilt / out-of-plane)** — a foundation's uneven lowering, evaluated separately
as a whole-tank uniform tilt and as a local, point-specific deviation from that tilt.

**Shell course** — one ring of a tank's stacked shell plates, the unit every Station 1-3/8-9
calculation is performed on.

**Shell-to-bottom corner** — the junction where a tank's shell meets its bottom and foundation, a
tank-specific hot spot for atmospheric corrosion and moisture collection.

**Specific gravity (G)** — the stored product's density relative to water, a required input to
every maximum-fill-height and shell-minimum-thickness calculation.

**Suitability for continued service** — the decision step, built on top of raw inspection data,
of whether a tank may keep operating as found or requires a repair, rerate, or shortened
interval.

**Tank history file** — the complete record of a tank's ID/design data, inspection history,
repair/alteration/reconstruction history, and settlement survey history.

**WPQ (Welder Performance Qualification)** — the record documenting that an individual welder can
produce an acceptable weld under a specific qualified procedure.

**WPS (Welding Procedure Specification)** — the written instruction sheet for how a given weld is
supposed to be made, in advance of any production welding.

\newpage

# Exam-Day Checklist

## Before you leave the house

- **Registration and eligibility confirmed.** Verify your registration is active and that you
  still meet the current eligibility ladder for your exam window [VERIFY].
- **Effectivity sheet checked.** Pull the Publications Effectivity Sheet for your specific exam
  window and confirm the reference-document editions you studied still match it [VERIFY].
- **ID ready.** Bring the identification your confirmation materials require — check the specific
  requirement for your testing center rather than assuming a general rule [VERIFY].
- **Calculator policy confirmed.** Confirm what calculator, if any, is permitted at your specific
  testing center before exam day — this can vary by center and by exam window [VERIFY]. Do not
  assume your own calculator will be allowed in the room.
- **Logistics locked down.** Know your reporting time, your testing center's location, and what
  you may and may not bring into the testing room beyond identification [VERIFY].

## In the room

- **Pace each half separately.** Budget the closed-book clock as a memory-retrieval clock and the
  open-book clock as a lookup-and-apply clock — do not carry one half's pacing habit into the
  other (Chapter 1 sections 1.2-1.3).
- **Warm up the on-screen navigation before the clock matters.** If the testing station offers
  any practice or tutorial screen, use it to confirm how search and bookmark-style navigation
  actually behave on that specific interface, before your first open-book question starts the
  real clock [VERIFY].
- **Let the archetype table triage first.** A calculation, a mechanism-ID scenario, a general
  inspection-practice question, a relief-device question, a cathodic-protection or lining
  question, an NDE method question, and a welding-record review each point to a different
  document before you read a single word of it (Chapter 13 section 13.4).
- **Confirm the diameter and the direction before you calculate.** Station 3/9's most common
  error is a radius substituted for the constant nominal diameter, or the wrong direction (H vs.
  t\_min) worked — confirm both before touching the calculator.
- **Flag and move on.** A flagged, best-guess answer beats a blank one, and a blank one beats a
  rushed pass through everything that follows it.
- **Trust the rapid-fire drill's recall, not a re-derivation.** If a fact from the rapid-fire
  chapter surfaces instantly, answer and move — do not spend closed-book clock re-proving
  something you already know cold.

\newpage

# What to Study If You Failed

API does not publish an exact pass-rate figure, but a real, not rare, share of candidates sit for
a second attempt — and a second attempt prepared the same way as the first tends to produce the
same result. Before you re-open every chapter from page one, diagnose which half actually cost
you the points.

**If the closed-book half sank you.** Go back through Part 2 (Chapters 2 through 10, including 2b
and the three Mixed Reviews) chapter by chapter, and be honest about which chapters you moved
through fastest the first time — those are usually the ones that need the slowest second pass,
not the ones you remember struggling with. Chapter 3's API RP 575 inspection-practice content
(this book's single largest closed-book chapter) and Chapter 5's ten damage mechanisms are the
two heaviest closed-book concentrations in this book; if either felt shaky on exam day, start
there.

**If the open-book half sank you.** The open-book half rarely fails a candidate on knowledge — it
fails a candidate on speed and on landing in the wrong document. Re-drill Chapter 13's ten
structure maps until the "which document opens first" table (section 13.4) is automatic, then
re-run the Chapter 13 find-the-paragraph drill and the open-book simulated exam (Chapter 22)
against the clock, timing yourself exactly as you will be timed on the real day.

**If the calculation bench sank you.** Go back to Chapters 12 and 12b and rework every worked
example by hand again, in both unit systems, before touching a single drill item. A
calculation-bench miss is almost always a formula-selection error (the wrong station, the wrong
direction, the wrong diameter, the wrong unit) rather than a knowledge gap — the Formula Card at
the front of this back matter is built specifically to catch that kind of error at a glance, and
Station 3's maximum-fill-height relationship deserves an extra pass, since it is this book's
single most heavily tested calculation type.

**If you are not sure which half cost you.** Retake both simulated exams (Chapters 21 and 22)
under full timed conditions, and track your accuracy by station and by chapter, not just by an
overall score. A single overall percentage hides exactly the information you need to study
efficiently the second time.

Whatever the diagnosis, do not simply reread. Re-drill, and re-time yourself doing it.

\newpage

# Where to Go Next

**If you are also pursuing CWI welding-inspector certification.** This book's author, Cole
Brandt, also writes the **WeldPass** series for the AWS Certified Welding Inspector exam — a
three-book set covering the exam's three independently scored parts: **Book 1, Part A
Fundamentals** (the closed-book welding-process and metallurgy knowledge base); **Book 2, Part B
Practical** (hands-on weld-measurement and specification judgment); and **Book 3, Part C Code
Navigation** (open-book code-book lookup speed, covering both AWS D1.1 and API 1104 tracks).
Tank-inspection and welding-inspection careers overlap heavily, and readers moving between the
two credentials tend to find the open-book navigation discipline this book taught in Chapter 13
transfers directly.

**This completes the PressurePass series.** This is **Book 3 of 3**, the final entry. **Book 1**
covers **API 510 (Pressure Vessel Inspector)** and **Book 2** covers **API 570 (Piping
Inspector)** — both already published, in the same closed-book-core / calculation-bench /
open-book-navigation format this book uses. Readers pursuing more than one fixed-equipment
credential tend to find the books reinforce each other: API 510, API 570, and API 653 share much
of the same inspection philosophy even where each certification's specific reference stack and
signature calculation differ. Together, the three books span the full fixed-equipment inspection
credential family — vessels, piping, and now aboveground storage tanks.

\newpage

# A Small Favor

If this guide helped you study — or even if it just helped you understand where you stood before
exam day — a short, honest review helps the next candidate decide whether it is worth their
time. You do not need to write an essay; a sentence or two about what actually worked for you is
genuinely useful, and it is one of the main ways an independent study guide like this one gets
found by the people who need it. Thank you, and good luck on the exam.

\newpage

# Disclaimers, Restated

This guide is an independent study aid. It is **not affiliated with, authorized by, endorsed by,
or sponsored by** the American Petroleum Institute (API), the American Society of Mechanical
Engineers (ASME), or ASM International. "API," "API 653," "API 650," and the API RP designations
referenced in this book (API RP 571, 575, 576, 577, 651, and 652) are trademarks of the American
Petroleum Institute; the ASME Boiler and Pressure Vessel Code Section designations referenced in
this book (Section V and Section IX) are trademarks of ASME; "ASM International" is a trademark
of ASM International — all used here solely to identify the certification exam and the reference
publications this guide prepares candidates for, under nominative fair use.

This book reproduces **no text** from API 653, API Standard 650, API RP 571, API RP 575, API RP
576, API RP 577, API RP 651, API RP 652, ASME BPVC Section V, or ASME BPVC Section IX — not a
clause, not a table entry, not a close paraphrase, and not a figure. Every reference to a real
paragraph, table, annex, or article in this book cites only its location and topic, in the
author's own original words. Numbers used for calculations throughout this book — allowable
stresses, dimensions, specific gravities, thickness readings, settlement elevations — are
invented for teaching purposes, drawn from this book's own Practice Tank File, and are never
presented as real values published in any API 650 or API 653 table.

Reference-document editions and exam procedures change over time. **Confirm your specific exam
window's Publications Effectivity Sheet, and use only the current official editions of every
reference document, before you rely on any location cited in this book.**

\newpage

# About the Author

**Cole Brandt** researches and writes exam-preparation guides for technical certification exams
in the skilled trades and inspection professions. The PressurePass series applies that same
approach to fixed-equipment inspection certification — Book 1 (API 510), Book 2 (API 570), and
this book, API 653, completing the series — building the working knowledge, calculation fluency,
and open-book navigation speed a candidate needs, organized the way the real exam is actually
structured, rather than as a loose collection of practice questions.

*This is an independent study guide and is not affiliated with, authorized by, or endorsed by the
American Petroleum Institute (API), the American Society of Mechanical Engineers (ASME), or ASM
International. No text from API 653, API Standard 650, API RP 571, API RP 575, API RP 576, API
RP 577, API RP 651, API RP 652, ASME BPVC Section V, or ASME BPVC Section IX is reproduced
anywhere in this book.*
