<!-- drafting-notes
Ch 12b: Calculation Bench II — The Piping Judgment Five. Covers BOK Section I calculation-
category stations 5-9 (impact-test exemption decision logic; preheat/PWHT requirement
determination; thermal expansion; flange working pressure/system hydrotest/max working
pressure/max temperature/most-cost-effective-flange selection off the Practice Flange Table;
permanent blank minimum thickness). Every formula and decision rule is taught in fully original
wording — no B31.3/B16.5 text reproduced, no "shall be"/"shall not" language, no real curve or
rating-table value reproduced anywhere. Station 5's exemption logic is taught as a DECISION
FLOW only — no real B31.3 323.2.2 curve or 323.3 minimum-CVN table is reproduced; the
"Practice Piping Impact-Exemption Reference Table" below is this book's own invented stand-in,
exactly like the Practice Weld-Joint/Casting Quality Factor Tables and Practice Preheat/PWHT
Requirement Table are for their own stations. Station 8 runs entirely on the Practice Flange
Table (19-practice-piping-file.md Part B) and reproduces no real ASME B16.5 rating value. All
Practice Piping Circuit File ("PPCF") worked examples and drill items are tagged "(Practice
Piping Circuit File)" and were copied verbatim, value-for-value, from that file's end-of-file
VALUES-INDEX comment before drafting. A standalone Python script (Task 9 report) recomputed
every worked-example result and every drill's keyed AND distractor numeric value directly from
the stated stem inputs — independently of this file's authoring — and cross-checked every
Practice-Piping-Circuit-File-sourced number and every Practice Flange Table lookup against the
VALUES-INDEX; that audit is summarized in the Task 9 report, ending in an explicit 0-mismatch
result.

Real-fact [VERIFY] claims in this chapter beyond the calculation-category LOCATIONS already
covered by SME-PUNCHLIST.md row 11 (do not duplicate that row) are consolidated into the same
new row this book's Chapter 12 opened, SME-PUNCHLIST.md row 28: the two-path impact-test-
exemption decision flow (chart-basis, then a documented tested-basis margin as a second path,
becoming required only when neither clears the actual/intended design minimum temperature —
B31.3 323.2.2), and the preheat/PWHT requirement triggers keyed to material P-No. family and
governing weld thickness (B31.3 330 & Table 330.1.1). No [VERIFY] tag sits on a Practice Piping
Circuit File value, a Practice Piping Impact-Exemption Reference Table value, a Practice
Preheat/PWHT Requirement Table value, a Practice Flange Table value, or any drill distractor —
none of those are real-code facts; they are this book's own invented, disclaimed stand-ins.

Conversions used throughout, matching 19-practice-piping-file.md: 1 in = 25.4 mm;
1 psi = 6.894757 kPa = 0.0689476 bar; 1 ft = 0.3048 m; deg C = (deg F - 32) * 5/9.

35 drill Qs (stems-only), by station: Station 5 (impact-test exemption decision flow) Q1-8;
Station 6 (preheat/PWHT requirement determination) Q9-15; Station 7 (thermal expansion) Q16-21;
Station 8 (flange rating — Practice Flange Table) Q22-31; Station 9 (permanent blank minimum
thickness) Q32-35. Correct-answer sequence (generated programmatically, periodicity-checked
before drafting; options placed directly at their planned letter while drafting, per
convention):
A,B,D,A,C,B,B,D,B,D,C,D,A,C,A,D,A,D,C,B,D,C,A,B,A,C,B,D,B,C,A,A,C,B,C
Tally: A x9 (25.7%), B x9 (25.7%), C x9 (25.7%), D x8 (22.9%). Longest same-letter run = 2.
Offset-periodicity check (k=1..4): 5.9% / 27.3% / 21.9% / 22.6% — all under the 40% defect
threshold. Zero repeated 4-letter windows at any pair of positions. Full script output in the
Task 9 report. No B31.3/B16.5 text quoted or closely paraphrased anywhere. Comment stripped at
build.
-->

\newpage

# Chapter 12b · Calculation Bench II — The Piping Judgment Five

The first four stations were mostly pure arithmetic: plug in numbers, get a number out. This
chapter's five stations lean more on **judgment layered on top of arithmetic** — a decision flow
that only sometimes requires a full-blown pressure test, a threshold that depends on which
material family a weld belongs to, and a rating grid where reading the WRONG row is as costly an
error as any arithmetic slip. Knowing *when* a rule applies, and *which* row or path governs, is
as much a tested skill here as the calculation itself.

## 12b.1 Station 5 — Impact-Test Exemption Decision Flow

**what it is.** Not every piping circuit needs formal impact (Charpy V-notch) testing to confirm
it will behave in a ductile — not brittle — manner at its coldest expected metal temperature.
This station's scope, per the exam's own coverage of the topic, is recognizing the decision flow
that determines whether a given material/thickness combination is exempt from that requirement
at its actual or intended minimum design metal temperature (MDMT) [VERIFY the exact exemption-
determination scope against current code; SME-PUNCHLIST row 28]. Two general paths can support
exemption; this station's own invented teaching tool, the **PressurePass Practice Piping Impact-
Exemption Reference Table**, stands in for the first path's lookup:

| Practice Exemption Class | Governing thickness | Reference temperature |
|---|---|---|
| PX-1 | ≤ 0.300 in (7.6 mm) | −30 °F (−34.4 °C) |
| PX-1 | 0.300–0.500 in (7.6–12.7 mm) | −10 °F (−23.3 °C) |
| PX-2 | ≤ 0.300 in (7.6 mm) | −55 °F (−48.3 °C) |
| PX-2 | 0.300–0.500 in (7.6–12.7 mm) | −25 °F (−31.7 °C) |

> This table is this book's own invented teaching tool — not the real B31.3 323.2.2 exemption
> curve or any real material-group assignment. Its class names and four temperature values were
> chosen for decision-flow practice only; do not carry any value on this table onto a real exam
> or a real piping system.

**path 1 — the reference-table lookup.** Match the material's Practice Exemption Class and the
governing thickness at the location being evaluated to the table above. If the circuit's actual
(or intended) MDMT is **at or warmer than** the resulting reference temperature, the table alone
supports exemption.

**path 2 — a documented tested basis.** If the reference-table lookup alone does not clear the
circuit (its MDMT is **colder** than the table's reference temperature), a **second path** can
still support exemption: documented impact-test data on file — typically from the original
construction or material-certification records — showing the material was actually tested down
to a temperature that covers the actual/intended MDMT with adequate margin.

**when impact testing becomes required.** Per this station, formal impact testing generally
becomes required only when **neither** the reference-table lookup **nor** a documented tested-
basis margin supports the circuit's actual/intended MDMT [VERIFY row 28]. Where a test is
required, the applicable rules also specify a **minimum required average impact (CVN) energy**
the test result must meet or exceed — a value this station's own drills always state directly in
the stem, never a reproduced code table figure [VERIFY the exact minimum-CVN determination
against current code].

**why it matters to an in-service inspector.** The original exemption determination was made at
design/fabrication time — but a repair, alteration, or rerate review can change the governing
thickness or the intended minimum operating temperature, and the inspector needs to recognize
whether such a change could push the circuit outside the basis its original exemption or tested
margin relied on.

**on the test.** Work the reference-table lookup first (class + thickness → reference
temperature), compare it to the stated MDMT, and only reach for a documented tested-basis margin
if the table alone does not clear the circuit.

**memory hook.** **Class and thickness pick the table's reference temperature. Colder than that
isn't automatically disqualifying — a documented tested margin is the second path in. Neither
path clearing means testing is required.**

### Worked Example 1 — The reference table clears a circuit on its own

An invented circuit is Practice Exemption Class PX-1, governing thickness 0.250 in (in the
table's ≤ 0.300 in band), intended MDMT = −10 °F (−23.3 °C).

**table lookup.** PX-1, ≤ 0.300 in band → reference temperature = **−30 °F (−34.4 °C)**.

**compare to intended MDMT.** −10 °F is **warmer** than the table's −30 °F reference temperature
for this class and thickness, so the table alone **supports exemption** — no further path is
needed.

### Worked Example 2 — The table doesn't clear it, but a documented tested basis does (Practice Piping Circuit File)

PPC-108 (Reactor Charge Heater Outlet) has a stamped MDMT of 50 °F (10.0 °C) and a governing
(nominal) thickness of 0.432 in (10.9728 mm) at its 1.25Cr-0.5Mo-style material.

**the tested-basis path.** PPC-108's on-file engineering design records show impact testing down
to 40 °F (4.4 °C) — a **10 °F (5.6 °C)** margin of colder impact-tested temperature below the
50 °F stamped MDMT. That documented tested margin is this station's second path: even where a
reference-table lookup alone might not clear a circuit, an adequately margined, on-file impact-
test result can support operating at the stamped MDMT without further testing. PPC-103 (Diesel
Transfer Line, stamped MDMT −10 °F, tested basis −20 °F, margin 10 °F/5.6 °C) and PPC-104
(Nitrogen Purge Small-Bore Connection, stamped MDMT −50 °F, tested basis −60 °F, margin 10 °F/
5.6 °C) both carry the identical 10 °F tested-basis margin pattern in the Practice Piping
Circuit File.

### Worked Example 3 — Neither path clears the circuit; testing is required

A second invented circuit is Practice Exemption Class PX-2, governing thickness 0.450 in (in the
table's 0.300–0.500 in band), intended MDMT = −40 °F (−40.0 °C).

**table lookup.** PX-2, 0.300–0.500 in band → reference temperature = **−25 °F (−31.7 °C)**.
−40 °F is colder than −25 °F, so the table alone does **not** clear this circuit.

**tested-basis check.** This circuit's only on-file impact-test record shows testing down to
only −30 °F (−34.4 °C) — warmer than the −40 °F intended MDMT, so this record does **not**
provide adequate margin either.

**conclusion.** Neither path supports operating at −40 °F, so formal impact testing is
required. The applicable rules for this scenario would call for a minimum required average CVN
energy — stated directly in a real problem's stem, e.g., 20 ft-lb (27.1 J) average of three
specimens for this illustration — that the new test result would need to meet or exceed
[VERIFY the exact minimum-CVN determination against current code].

### Station 5 Drill — Impact-Test Exemption Decision Flow

**Q1.** What two inputs does the Practice Piping Impact-Exemption Reference Table use to look
up a reference temperature?

A. The material's Practice Exemption Class and the governing thickness at the location
B. The circuit's design pressure and its calculated corrosion rate
C. The weld-joint quality factor and the radiographic examination level assigned
D. The stamped MDMT alone, with no thickness input at all

**Q2.** Using the Practice Piping Impact-Exemption Reference Table, what reference temperature
applies to Practice Exemption Class PX-1 material at a governing thickness of 0.250 in (the
≤ 0.300 in band)?

A. −10 °F (−23.3 °C)
B. −30 °F (−34.4 °C)
C. −55 °F (−48.3 °C)
D. −25 °F (−31.7 °C)

**Q3.** An intended MDMT of −10 °F is compared against a reference-table temperature of −30 °F
for the same class and thickness (Worked Example 1). Does the reference table alone support
exemption from impact testing?

A. No — −10 °F is colder than −30 °F, so the table alone does not exempt it
B. The table is inconclusive, and no determination can be made from it either way
C. Yes, because the circuit has zero corrosion allowance remaining
D. Yes — −10 °F is warmer than −30 °F, so the table alone supports exemption

**Q4.** PPC-108's on-file records show impact testing down to 40 °F, against a stamped MDMT of
50 °F (Practice Piping Circuit File). What documented margin exists between the tested
temperature and the stamped MDMT?

A. 10 °F
B. 50 °F
C. 40 °F
D. 90 °F

**Q5.** What does the documented impact-test margin from Q4 provide, per this station's
teaching?

A. Proof that the circuit's corrosion rate is zero
B. Nothing; the tested-basis path carries no independent weight of its own
C. A second, tested-basis path to support operating at the stamped MDMT
D. A basis for increasing the circuit's nameplate MAWP

**Q6.** Per this station, when does formal impact testing generally become required, as opposed
to exempt [VERIFY the exact exemption-determination scope against current code]?

A. Impact testing is required for circuits fabricated before a specific year, regardless of
   exemption class
B. When neither the reference-table lookup nor a documented tested-basis margin supports the
   actual/intended MDMT
C. Impact testing is required whenever the governing thickness exceeds the table's thinnest
   listed band
D. Impact testing is required for circuits operating above 200 °F, per this scenario

**Q7.** Using the Practice Piping Impact-Exemption Reference Table, what reference temperature
applies to Practice Exemption Class PX-2 material at a governing thickness of 0.450 in (the
0.300–0.500 in band)?

A. −55 °F (−48.3 °C)
B. −25 °F (−31.7 °C)
C. −10 °F (−23.3 °C)
D. −30 °F (−34.4 °C)

**Q8.** A circuit is Practice Exemption Class PX-2 at 0.450 in (reference temperature −25 °F),
intended MDMT = −40 °F, and its only on-file tested basis shows testing down to −30 °F (Worked
Example 3). Is this circuit exempt from impact testing?

A. Yes, the reference table alone clears it
B. Yes, the on-file tested basis alone clears it
C. The scenario is inconclusive without further data
D. No, because neither the table nor the tested-basis record supports operating at −40 °F

### Station 5 Answer key

**Q1: A** Practice Exemption Class and governing thickness are the table's two lookup inputs.
**Q2: B** PX-1, ≤ 0.300 in band → −30 °F (−34.4 °C). Wrong paths: A = this is PX-1's value in the 0.300–0.500 in band, the wrong thickness band; C = this is PX-2's value in the ≤ 0.300 in band, the wrong class; D = this is PX-2's value in the 0.300–0.500 in band, the wrong class AND band.
**Q3: D** −10 °F is warmer than −30 °F, so the table alone supports exemption.
**Q4: A** 50 − 40 = 10 °F (5.6 °C) of margin. Wrong paths: B = the stamped MDMT's magnitude was used alone, with no reference to the tested temperature; C = the tested temperature's magnitude was used alone, with no subtraction of the MDMT; D = the two temperatures' magnitudes were added instead of subtracted.
**Q5: C** A documented tested-basis margin is a second exemption path, usable even where the
reference table alone would not clear the circuit.
**Q6: B** Impact testing is generally required when neither path supports the actual/intended
MDMT [VERIFY].
**Q7: B** PX-2, 0.300–0.500 in band → −25 °F (−31.7 °C). Wrong paths: A = this is PX-2's value in the ≤ 0.300 in band, the wrong thickness band; C = this is PX-1's value in the 0.300–0.500 in band, the wrong class; D = this is PX-1's value in the ≤ 0.300 in band, the wrong class AND band.
**Q8: D** −40 °F is colder than both the −25 °F table reference and the −30 °F tested basis, so
neither path clears this circuit — testing is required.

\newpage

## 12b.2 Station 6 — Preheat & PWHT Requirement Determination

**what it is.** Depending on a weld's material family and governing thickness, a piping weld may
require **preheat** — bringing the base metal to a minimum temperature before welding begins, to
reduce cracking risk — and separately may require **post-weld heat treatment (PWHT)** — a
controlled heating-and-cooling cycle after welding, to relieve residual stress and temper the
weld's microstructure. This station's own invented teaching tool, the **PressurePass Practice
Preheat/PWHT Requirement Table**, stands in for the real determination:

| Practice material family | Minimum preheat temperature | PWHT-trigger thickness |
|---|---|---|
| P-No. 1 (carbon steel) | 50 °F (10.0 °C) | 0.75 in (19.05 mm) |
| P-No. 3 (Mn-Mo low-alloy) | 175 °F (79.4 °C) | 0.625 in (15.875 mm) |
| P-No. 4 (1.25Cr-0.5Mo) | 250 °F (121.1 °C) | 0.25 in (6.35 mm) |
| P-No. 5 (2.25Cr-1Mo) | 300 °F (148.9 °C) | 0.25 in (6.35 mm) |
| P-No. 8 (austenitic stainless) | none required | not applicable |

> This table is this book's own invented teaching tool — not the real B31.3 Table 330.1.1. Its
> five temperature and thickness values were chosen for arithmetic and decision-flow practice
> only; do not carry any value on this table onto a real exam or a real piping system.

**the decision flow.** Look up the weld's material family. If that family requires preheat (every
family except P-No. 8 in this table), preheat to at least the listed minimum temperature before
welding — this applies to every weld in that family, regardless of thickness. Then separately
check the governing weld or nominal thickness against that family's own PWHT-trigger thickness:
if the governing thickness **meets or exceeds** the trigger, PWHT is additionally required.

**why the trigger threshold is family-specific, not a single universal number.** A thick P-No. 1
carbon-steel weld and a thin P-No. 4 low-alloy weld can land on opposite sides of their own
PWHT requirement even though the low-alloy weld is physically thinner — because each material
family carries its own trigger threshold. Reading thickness alone, without matching it to the
correct family's own threshold, is this station's most common error.

**why it matters.** Skipping a required preheat, or skipping a required PWHT because a governing-
thickness check used the wrong family's threshold, can leave a weld more crack-prone or more
residually stressed than the applicable rules intend — a finding an inspector needs to be able to
recognize during a repair or alteration review, not just at original fabrication.

**on the test.** Identify the material family FIRST, then apply that family's own preheat minimum
and PWHT-trigger thickness — never borrow one family's threshold for another's weld.

**memory hook.** **Family picks the preheat floor AND the PWHT trigger — and the two thresholds
move together, family by family. Thickness alone never tells the whole story.**

### Worked Example 1 — A thin carbon-steel weld: preheat yes, PWHT no (Practice Piping Circuit File)

PPC-104 (Nitrogen Purge Small-Bore Connection): P-No. 1 material, governing (nominal) thickness
0.154 in (3.9116 mm).

**preheat.** P-No. 1 → minimum preheat temperature **50 °F (10.0 °C)**, required for this weld
regardless of thickness.

**PWHT check.** 0.154 in is well below P-No. 1's 0.75 in trigger threshold → PWHT is **not
required**.

### Worked Example 2 — A thick low-alloy weld: preheat yes, PWHT yes (Practice Piping Circuit File)

PPC-108 (Reactor Charge Heater Outlet): P-No. 4 material, governing (nominal) thickness 0.432 in
(10.9728 mm).

**preheat.** P-No. 4 → minimum preheat temperature **250 °F (121.1 °C)**.

**PWHT check.** 0.432 in ≥ P-No. 4's own 0.25 in trigger threshold → PWHT **is required** —
despite PPC-108's thickness (0.432 in) being LESS than PPC-104's own family threshold (0.75 in)
in Worked Example 1, because P-No. 4's trigger sits far lower than P-No. 1's.

### Worked Example 3 — A third material family, same trigger logic (Practice Piping Circuit File)

PPC-105 (Catalyst Slurry Transfer Line): P-No. 5 material, governing (nominal) thickness 0.337 in
(8.5598 mm).

**preheat.** P-No. 5 → minimum preheat temperature **300 °F (148.9 °C)** — the highest floor of
any family in this table.

**PWHT check.** 0.337 in ≥ P-No. 5's own 0.25 in trigger threshold (identical to P-No. 4's) →
PWHT **is required**, at a thickness less than half of P-No. 1's own 0.75 in trigger — the same
family-specific-threshold point Worked Example 2 makes.

### Station 6 Drill — Preheat & PWHT Requirement Determination

**Q9.** What two inputs does the Practice Preheat/PWHT Requirement Table use to determine
preheat and PWHT requirements?

A. The circuit's design pressure and its stamped MDMT
B. The weld's material (P-No.) family and its governing thickness
C. The weld-joint quality factor and the casting quality factor
D. The corrosion rate and the remaining life at the CML nearest the weld

**Q10.** PPC-101 is P-No. 1 material (Practice Piping Circuit File). Per the Practice Preheat/
PWHT Requirement Table, what minimum preheat temperature applies?

A. 175 °F (79.4 °C)
B. 250 °F (121.1 °C)
C. 300 °F (148.9 °C)
D. 50 °F (10.0 °C)

**Q11.** PPC-108's governing thickness is 0.432 in, P-No. 4 material (Practice Piping Circuit
File). Per the Practice Preheat/PWHT Requirement Table, is PWHT required?

A. No, PWHT is not required at this thickness
B. The scenario is inconclusive without further data
C. Yes, because 0.432 in meets or exceeds P-No. 4's own 0.25 in PWHT-trigger thickness
D. PWHT is required if preheat was skipped during welding

**Q12.** PPC-104's governing thickness is 0.154 in, P-No. 1 material (Practice Piping Circuit
File). Per the Practice Preheat/PWHT Requirement Table, is PWHT required?

A. Yes, PWHT is required at this thickness
B. The scenario is inconclusive without further data
C. PWHT is required for welds operating above 250 °F
D. No, because 0.154 in is well below P-No. 1's own 0.75 in PWHT-trigger thickness

**Q13.** PPC-107 is P-No. 8 austenitic stainless material (Practice Piping Circuit File). Per
the Practice Preheat/PWHT Requirement Table, what preheat and PWHT requirement applies?

A. Neither preheat nor PWHT is required, regardless of thickness
B. A 50 °F (10.0 °C) preheat minimum applies, identical to P-No. 1
C. PWHT is required above a 0.25 in threshold, identical to P-No. 4 and P-No. 5
D. The requirement depends on governing thickness alone, with material family playing no role

**Q14.** PPC-105 is P-No. 5 material (Practice Piping Circuit File). Per the Practice Preheat/
PWHT Requirement Table, what minimum preheat temperature applies?

A. 175 °F (79.4 °C)
B. 250 °F (121.1 °C)
C. 300 °F (148.9 °C)
D. 50 °F (10.0 °C)

**Q15.** PPC-104 (0.154 in, P-No. 1, no PWHT required) and PPC-108 (0.432 in, P-No. 4, PWHT
required) illustrate what point about this station's PWHT-trigger logic?

A. PWHT depends on both the governing thickness AND the material family's own trigger
   threshold, not thickness alone
B. PWHT depends on governing thickness, with material family playing no role
C. PWHT depends on material family, with governing thickness playing no role
D. PWHT is set by a single 500 °F design-temperature cutoff, not by thickness or family

### Station 6 Answer key

**Q9: B** Material (P-No.) family and governing thickness are the table's two inputs.
**Q10: D** P-No. 1 → minimum preheat 50 °F (10.0 °C) (Practice Piping Circuit File). Wrong
paths: A = this is P-No. 3's minimum preheat temperature, the wrong family; B = this is P-No. 4's minimum preheat temperature, the wrong family; C = this is P-No. 5's minimum preheat temperature, the wrong family.
**Q11: C** 0.432 in ≥ 0.25 in (P-No. 4's trigger) → PWHT is required.
**Q12: D** 0.154 in < 0.75 in (P-No. 1's trigger) → PWHT is not required.
**Q13: A** P-No. 8 requires neither preheat nor PWHT under this table, regardless of thickness.
**Q14: C** P-No. 5 → minimum preheat 300 °F (148.9 °C) (Practice Piping Circuit File). Wrong
paths: A = this is P-No. 3's minimum preheat temperature, the wrong family; B = this is P-No. 4's minimum preheat temperature, the wrong family; D = this is P-No. 1's minimum preheat temperature, the wrong family.
**Q15: A** Each material family carries its own preheat floor and PWHT trigger; thickness alone
never determines the outcome without matching it to the correct family's threshold.

\newpage

## 12b.3 Station 7 — Thermal Expansion

**what it is.** A straight run of pipe grows longer as it heats from its installation temperature
to its design operating temperature, and that growth must be accommodated (by an expansion loop,
an offset, or an anchor/guide scheme) or the pipe and its supports take the load instead. The
growth in length is:

> **ΔL = L × α × ΔT**

where L is the pipe run length between anchors, α is the material's thermal-expansion
coefficient for that specific problem, and ΔT is the temperature change from installation to
design operating temperature (or the reverse, for a cooldown). Every drill in this station states
its own α value directly in the stem — **never look up a real code table value for α**; this
station's numbers are invented for arithmetic practice only [VERIFY the calculation-category
location against current code — B31.3 Appendix C — already covered by SME-PUNCHLIST row 11].

**which direction ΔT runs.** Heating from a cooler installation temperature to a hotter design
operating temperature gives a positive ΔL — the pipe grows longer. Cooling from a hotter starting
condition to a colder one gives the same magnitude of length change in the opposite direction —
the pipe shrinks. Either way, ΔT is simply the larger temperature minus the smaller one; the
formula itself does not care which direction the change runs, only how large it is.

**why it matters.** A run of pipe that is not free to grow or shrink by its full ΔL pushes that
same movement into whatever restrains it — a support, a nozzle, an anchor — as mechanical load
instead. Knowing how much a run WANTS to move is the first step toward recognizing whether its
supports and guides are actually accommodating that movement.

**on the test.** Confirm the run length is converted to the same length unit as the rest of the
problem (feet to inches is the most common slip), confirm which α value the stem states for that
specific problem, and confirm ΔT is taken as a straightforward difference between the two stated
temperatures.

**memory hook.** **ΔL = L times alpha times delta-T — every input stated in the stem, every
time. Convert your length units before you multiply, not after.**

### Worked Example 1 — Heating expansion on a long injection-point run (Practice Piping Circuit File)

PPC-101 (Crude Charge Header): run length between anchors L = 260 ft (79.248 m) = 3,120 in;
α = 6.8 × 10⁻⁶ in/in-°F (1.224 × 10⁻⁵ mm/mm-°C) for this problem; installation temperature
70 °F (21.1 °C); design operating temperature 450 °F (232.2 °C); ΔT = 380 °F (211.1 °C).

**ΔL.** = 3,120 × 6.8 × 10⁻⁶ × 380 = **8.0621 in (204.777 mm)** = 0.6718 ft (0.2048 m) of growth
this run must accommodate between anchors.

### Worked Example 2 — Heating expansion on a shorter, hotter erosion-circuit run (Practice Piping Circuit File)

PPC-105 (Catalyst Slurry Transfer Line): L = 95 ft (28.956 m) = 1,140 in; α = 7.1 × 10⁻⁶ in/in-°F
(1.278 × 10⁻⁵ mm/mm-°C); installation temperature 70 °F (21.1 °C); design operating temperature
550 °F (287.8 °C); ΔT = 480 °F (266.7 °C).

**ΔL.** = 1,140 × 7.1 × 10⁻⁶ × 480 = **3.8851 in (98.682 mm)**.

Despite running less than half PPC-101's length, this circuit's much larger ΔT (480 °F vs.
380 °F) and slightly larger α keep its total growth from shrinking proportionally — length is
only one of the three multiplied inputs.

### Worked Example 3 — SI-first calculation (invented)

A run L = 40.0 m = 40,000 mm; α = 1.35 × 10⁻⁵ mm/mm-°C for this problem; ΔT = 210 °C.

**ΔL.** = 40,000 × 1.35 × 10⁻⁵ × 210 = **113.40 mm (4.4646 in)**.

### Station 7 Drill — Thermal Expansion

**Q16.** In the thermal-expansion formula ΔL = L × α × ΔT, what does each symbol represent?

A. L = pipe outside diameter, α = corrosion rate, ΔT = pressure change
B. L = pipe wall thickness, α = weld-joint quality factor, ΔT = stress ratio
C. α is a fixed constant with the same value for every material, so no problem needs to state it
D. L = run length between anchors, α = this problem's stated coefficient, ΔT = temperature
   change from installation to design operating temperature

**Q17.** PPC-101's run: L = 3,120 in, α = 6.8 × 10⁻⁶ in/in-°F, ΔT = 380 °F (Practice Piping
Circuit File). What is the thermal expansion?

A. 8.0621 in
B. 3.8851 in
C. 10.4695 in
D. 0.6718 in

**Q18.** PPC-105's run: L = 1,140 in, α = 7.1 × 10⁻⁶ in/in-°F, ΔT = 480 °F (Practice Piping
Circuit File). What is the thermal expansion?

A. 8.0621 in
B. 10.4695 in
C. 98.682 in
D. 3.8851 in

**Q19.** PPC-108's run: L = 2,160 in, α = 7.4 × 10⁻⁶ in/in-°F, ΔT = 655 °F (Practice Piping
Circuit File). What is the thermal expansion?

A. 8.0621 in
B. 3.8851 in
C. 10.4695 in
D. 265.926 in

**Q20.** A run: L = 40,000 mm, α = 1.35 × 10⁻⁵ mm/mm-°C, ΔT = 210 °C. What is the thermal
expansion?

A. 4.4646 mm
B. 113.40 mm
C. 1,134.00 mm
D. 11.34 mm

**Q21.** A run: L = 150 ft (1,800 in), α = 6.5 × 10⁻⁶ in/in-°F, installation temperature
T1 = 650 °F, design operating (cooldown) temperature T2 = 60 °F. What is the magnitude of the
length change?

A. 175.336 in
B. 7.605 in
C. 0.7605 in
D. 6.9030 in

### Station 7 Answer key

**Q16: D** L is run length, α is this problem's own stated coefficient, ΔT is the installation-
to-design temperature change.
**Q17: A** ΔL = 3,120 × 6.8 × 10⁻⁶ × 380 = 8.0621 in (204.777 mm). Wrong paths: B = this is PPC-105's expansion, a different circuit; C = this is PPC-108's expansion, a different circuit; D = the result was correctly converted to feet (0.6718 ft) but then reported as if that were still inches.
**Q18: D** ΔL = 1,140 × 7.1 × 10⁻⁶ × 480 = 3.8851 in (98.682 mm). Wrong paths: A = this is PPC-101's expansion, a different circuit; B = this is PPC-108's expansion, a different circuit; C = the SI mm result was reported but mislabeled as inches.
**Q19: C** ΔL = 2,160 × 7.4 × 10⁻⁶ × 655 = 10.4695 in (265.926 mm). Wrong paths: A = this is PPC-101's expansion, a different circuit; B = this is PPC-105's expansion, a different circuit; D = the SI mm result was reported but mislabeled as inches.
**Q20: B** ΔL = 40,000 × 1.35 × 10⁻⁵ × 210 = 113.40 mm (4.4646 in). Wrong paths: A = the correctly-computed inch-equivalent was reported but mislabeled as mm; C = a decimal-place error inflated the correct result by 10×; D = a decimal-place error reduced the correct result by 10×.
**Q21: D** ΔL = 1,800 × 6.5 × 10⁻⁶ × (650 − 60) = 1,800 × 6.5 × 10⁻⁶ × 590 = 6.9030 in (175.336 mm). Wrong paths: A = the correctly-computed mm-equivalent was reported but mislabeled as inches; B = ΔT was mistakenly taken as T1 alone (650 °F) instead of the actual 590 °F difference; C = a decimal-place error reduced the wrong-ΔT result (B) by 10×.

\newpage

## 12b.4 Station 8 — Flange Rating (Practice Flange Table)

**what it is.** A flange's rated **working pressure** at a given temperature comes from a
pressure-temperature rating grid keyed to the flange's material group and pressure class — with
the real values coming from ASME B16.5, a table this book does not reproduce. This station runs
entirely on the book's own invented stand-in, the **PressurePass Practice Flange Table**
(Chapter 19, Part B): three fictional material groups (PG-A, PG-B, PG-C), three class labels
(150/300/600 — familiar B16.5 class NUMBERS used only as labels; every pressure value behind
them is invented), and six temperature points from 100 °F to 600 °F. Restate whichever cells a
problem needs directly from its stem or from the group/class the circuit sheet specifies — never
carry a value from this station onto a real flange.

**flange working pressure — interpolation.** When a circuit's design temperature falls between
two tabulated points, interpolate linearly between the bracketing rows:

> **rating(T) = rating(T\_low) + (rating(T\_high) − rating(T\_low)) × (T − T\_low) ÷
> (T\_high − T\_low)**

**max working pressure.** Because rated working pressure falls as temperature rises across every
group and class in this table, a given group/class combination's **highest** rated pressure —
its ceiling — always occurs at the table's **lowest** tabulated temperature, 100 °F.

**max temperature.** The inverse question — given a required minimum working pressure, what is
the highest temperature at which a group/class combination can still deliver at least that
pressure — is worked the same interpolation formula run in reverse: find the two bracketing rows
where the rating crosses the required value, then solve for the temperature at that crossing
point.

**system hydrostatic test pressure.** This book teaches, as its own invented rule (not a B16.5
requirement), that a flanged system's hydrostatic test pressure is commonly set from **1.5 times
the governing flange's rated working pressure at 100 °F** — its highest ambient-temperature
rating in this table:

> **system hydrotest pressure = 1.5 × rating at 100 °F**

**most-cost-effective flange selection.** Each Practice Group carries its own invented, unitless
relative-cost multiplier: **PG-A = 1.00, PG-B = 1.55, PG-C = 2.35**. Given a minimum required
working pressure at a stated temperature, the most cost-effective choice is the LOWEST-cost
group/class combination whose rating at that temperature still meets or exceeds the requirement
— never simply the cheapest option overall, and never an option that fails to meet the
requirement at all.

**why it matters.** Reading the wrong row, skipping interpolation, or picking the cheapest option
without first checking that it actually meets the pressure requirement are this station's most
common errors — all avoidable by working the lookup or interpolation methodically before
comparing cost.

**on the test.** Identify group, class, and temperature first; confirm whether the temperature
falls exactly on a tabulated row or needs interpolation; and for a cost-effectiveness question,
confirm every candidate actually meets the stated requirement before comparing cost.

**memory hook.** **Rating falls as temperature rises — so the 100 °F row is always the ceiling.
Interpolate between the two nearest rows for anything in between. Cheapest only counts once it
still meets the requirement.**

### Worked Example 1 — Interpolated flange working pressure (Practice Piping Circuit File)

PPC-101's flanges are specified Practice Group PG-A, Class 300, at this circuit's 450 °F design
temperature — between the table's 400 °F row (459.9 psig) and 500 °F row (391.0 psig).

**interpolation.** rating(450) = 459.9 + (391.0 − 459.9) × (450 − 400) ÷ (500 − 400) = 459.9 +
(−68.9) × 0.50 = 459.9 − 34.45 = **425.45 psig (2,933.0 kPa)**.

### Worked Example 2 — System hydrotest pressure from the flange rating

A system built entirely of PG-A Class 300 flanges: rating at 100 °F = 611.0 psig (4,212.7 kPa).

**system hydrotest pressure.** = 1.5 × 611.0 = **916.5 psig (6,319.0 kPa)** — matching the
Practice Flange Table's own VALUES-INDEX figure exactly.

### Worked Example 3 — Max temperature (inverse interpolation) and most-cost-effective selection

A system needs a rated working pressure of at least 450 psig at whatever temperature its PG-A
Class 300 flanges can still deliver it. The 400 °F row rates 459.9 psig (still above 450) and the
500 °F row rates 391.0 psig (below 450) — the crossing point lies between them.

**max temperature.** T = 400 + (450 − 459.9) × (500 − 400) ÷ (391.0 − 459.9) = 400 + (−9.9) ×
100 ÷ (−68.9) = 400 + 14.37 = **414.37 °F (212.4 °C)** — the highest temperature at which this
group/class combination still meets the 450 psig requirement.

**most-cost-effective selection.** Separately, a system needing at least 300 psig at 300 °F could
be met by PG-A Class 300 (522.6 psig, cost index 1.00), PG-B Class 300 (636.1 psig, cost index
1.55, more pressure than needed), or PG-C Class 300 (513.7 psig, cost index 2.35, also more than
needed and the most expensive of the three) — **PG-A Class 300** is the cheapest option that
still meets the requirement.

### Station 8 Drill — Flange Rating (Practice Flange Table)

**Q22.** PPC-102's flanges are specified Practice Group PG-A, Class 150. At this circuit's
240 °F design temperature — between the 200 °F row (244.4 psig) and 300 °F row (222.4 psig) —
what is the interpolated flange working pressure?

A. 244.4 psig
B. 222.4 psig
C. 235.6 psig
D. 1,624.2 psig

**Q23.** PPC-105's flanges are specified Practice Group PG-A, Class 300. At this circuit's
550 °F design temperature — between the 500 °F row (391.0 psig) and 600 °F row (320.5 psig) —
what is the interpolated flange working pressure?

A. 355.75 psig
B. 391.0 psig
C. 320.5 psig
D. 2,452.5 psig

**Q24.** A system is built entirely of Practice Group PG-B, Class 300 flanges (rating at 100 °F
= 705.0 psig). Per this station's system hydrotest rule, what is the system hydrostatic test
pressure?

A. 705.0 psig
B. 1,057.5 psig
C. 916.5 psig
D. 7,291.2 psig

**Q25.** A system is built entirely of Practice Group PG-C, Class 600 flanges (rating at 100 °F
= 1,058.0 psig). Per this station's system hydrotest rule, what is the system hydrostatic test
pressure?

A. 1,587.0 psig
B. 1,058.0 psig
C. 1,794.0 psig
D. 10,942.0 psig

**Q26.** Across the Practice Flange Table, a Practice Group PG-B, Class 600 flange's rated
working pressure falls as temperature rises from 897.0 psig at 600 °F up to 1,380.0 psig at
100 °F. What is this group/class combination's max working pressure?

A. 897.0 psig
B. 1,324.8 psig
C. 1,380.0 psig
D. 95.15 psig

**Q27.** A Practice Group PG-C, Class 300 flange's rated working pressure ranges from 440.4 psig
at 600 °F up to 540.5 psig at 100 °F. What is this group/class combination's max working
pressure?

A. 440.4 psig
B. 540.5 psig
C. 529.7 psig
D. 37.27 psig

**Q28.** A system needs at least 450 psig from its Practice Group PG-A, Class 300 flanges. The
400 °F row rates 459.9 psig and the 500 °F row rates 391.0 psig. What is the highest temperature
at which this group/class combination still meets the 450 psig requirement?

A. 400 °F
B. 500 °F
C. 459.9 °F
D. 414.37 °F

**Q29.** A system needs at least 260 psig from its Practice Group PG-B, Class 150 flanges. The
300 °F row rates 270.7 psig and the 400 °F row rates 249.1 psig. What is the highest temperature
at which this group/class combination still meets the 260 psig requirement?

A. 300 °F
B. 349.54 °F
C. 400 °F
D. 270.7 °F

**Q30.** A system needs at least 300 psig at 300 °F. Among PG-A Class 300 (522.6 psig, cost
index 1.00), PG-B Class 300 (636.1 psig, cost index 1.55), PG-C Class 300 (513.7 psig, cost
index 2.35), and PG-A Class 150 (222.4 psig, cost index 1.00 but insufficient pressure), which
is the most cost-effective flange that still meets the requirement?

A. PG-B Class 300 (636.1 psig, cost index 1.55)
B. PG-C Class 300 (513.7 psig, cost index 2.35)
C. PG-A Class 300 (522.6 psig, cost index 1.00)
D. PG-A Class 150 (222.4 psig, cost index 1.00)

**Q31.** PPC-108's design temperature is 725 °F, exceeding the Practice Flange Table's 600 °F
coverage entirely (Practice Piping Circuit File). What does this station say about applying the
table to this circuit?

A. It is outside the table's coverage entirely; no lookup or interpolation applies
B. Interpolate between the 600 °F row and an assumed 700 °F row
C. Round down to the 600 °F row and use that rating directly
D. The Class 600 column covers this circuit by name coincidence, regardless of temperature

### Station 8 Answer key

**Q22: C** rating(240) = 244.4 + (222.4 − 244.4) × (240 − 200) ÷ 100 = 235.6 psig (1,624.2 kPa). Wrong paths: A = the 200 °F row was read directly, with no interpolation performed; B = the 300 °F row was read directly, with no interpolation performed; D = the SI kPa result was reported but mislabeled as psig.
**Q23: A** rating(550) = 391.0 + (320.5 − 391.0) × (550 − 500) ÷ 100 = 355.75 psig (2,452.5 kPa). Wrong paths: B = the 500 °F row was read directly, with no interpolation performed; C = the 600 °F row was read directly, with no interpolation performed; D = the SI kPa result was reported but mislabeled as psig.
**Q24: B** 1.5 × 705.0 = 1,057.5 psig (7,291.2 kPa). Wrong paths: A = the 100 °F rating was reported alone, with no multiplier applied; C = this is PG-A Class 300's hydrotest figure, the wrong group; D = the SI kPa result was reported but mislabeled as psig.
**Q25: A** 1.5 × 1,058.0 = 1,587.0 psig (10,942.0 kPa). Wrong paths: B = the 100 °F rating was reported alone, with no multiplier applied; C = this is PG-A Class 600's hydrotest figure, the wrong group; D = the SI kPa result was reported but mislabeled as psig.
**Q26: C** The 100 °F row (1,380.0 psig) is this combination's ceiling, since rating falls as
temperature rises. Wrong paths: A = the 600 °F row (the FLOOR, not the ceiling) was reported instead; B = an intermediate row (200 °F) was reported instead of the true 100 °F ceiling; D = the bar-unit value at 100 °F was reported but mislabeled as psig.
**Q27: B** The 100 °F row (540.5 psig) is this combination's ceiling. Wrong paths: A = the 600 °F row (the floor) was reported instead; C = an intermediate row (200 °F) was reported instead of the true ceiling; D = the bar-unit value at 100 °F was reported but mislabeled as psig.
**Q28: D** T = 400 + (450 − 459.9) × 100 ÷ (391.0 − 459.9) = 414.37 °F (212.4 °C). Wrong paths: A = the lower bracketing row's temperature was reported directly, with no interpolation performed; B = the upper bracketing row's temperature was reported directly, with no interpolation performed; C = the 400 °F row's pressure rating was reported, mislabeled as a temperature.
**Q29: B** T = 300 + (260 − 270.7) × 100 ÷ (249.1 − 270.7) = 349.54 °F (176.4 °C). Wrong paths: A = the lower bracketing row's temperature was reported directly, with no interpolation performed; C = the upper bracketing row's temperature was reported directly, with no interpolation performed; D = the 300 °F row's pressure rating was reported, mislabeled as a temperature.
**Q30: C** PG-A Class 300 (522.6 psig ≥ 300 psig required) is the cheapest sufficient option at
cost index 1.00. Wrong paths: A, B = both meet the pressure requirement but cost more (1.55 and 2.35) than the sufficient PG-A Class 300 option; D = PG-A Class 150 shares PG-A's cheap cost index but does NOT meet the 300 psig requirement at all, so it cannot be the answer to a "meets the requirement" question regardless of cost.
**Q31: A** PPC-108's 725 °F temperature exceeds the table's 600 °F coverage entirely; no row
exists to interpolate toward.

\newpage

## 12b.5 Station 9 — Permanent Blank Minimum Thickness

**what it is.** A permanent blank is a flat, unreinforced closure welded across a pipe end or a
spare connection — capping it off entirely rather than fitting a removable flange cover. Because
a flat plate resists internal pressure very differently than a curved pipe wall does (bending
across the flat face, not simple hoop tension), its required thickness uses its own formula
family, not the Barlow-family relationship Station 3 teaches:

> **t = d × √(3P ÷ (16SEj))**

where d is the blank's bore diameter (the opening it closes off), P is the design pressure,
S is the allowable stress, and Ej is the weld-joint quality factor of the attachment weld
joining the blank to the pipe.

**why the formula looks different from Station 3's.** A pipe wall under internal pressure is
loaded mainly in hoop tension around its circumference — the Barlow-family relationship Station 3
teaches. A flat blank welded across an opening is loaded instead as a flat plate spanning that
opening, resisting pressure by bending across its own diameter — a fundamentally different
structural action, which is why its formula uses a square root and a different constant rather
than Station 3's linear relationship.

**why it matters.** A permanent blank sized using the wrong formula family — Station 3's pipe-wall
relationship instead of this station's flat-plate relationship — will not match the actual
bending demand a flat closure experiences, in either direction.

**on the test.** Confirm every input — bore diameter, design pressure, allowable stress, and Ej —
is read from the correct circuit or stem before substituting; this formula is otherwise
mechanical once the four inputs are identified.

**memory hook.** **A blank isn't a pipe wall — it's a flat plate spanning an opening. Different
loading, different formula: t equals the bore diameter times the square root of three-P over
sixteen-S-Ej.**

### Worked Example 1 — Permanent blank on the injection-point circuit (Practice Piping Circuit File)

PPC-101: bore d = D − 2 × t\_nominal = 8.625 − 2 × 0.322 = 7.981 in (202.717 mm), for a spare-
connection blank sized at this circuit's design pressure and allowable stress. P = 275 psig,
S = 18,900 psi, Ej = 1.00.

**t\_blank.** = 7.981 × √(3 × 275 ÷ (16 × 18,900 × 1.00)) = 7.981 × √(825 ÷ 302,400) = 7.981 ×
√0.0027282 = 7.981 × 0.052232 = **0.4169 in (10.5883 mm)**.

### Worked Example 2 — Permanent blank on the high-temperature baseline circuit (Practice Piping Circuit File)

PPC-108: bore d = D − 2 × t\_nominal = 6.625 − 2 × 0.432 = 5.761 in (146.329 mm). P = 485 psig,
S = 14,200 psi, Ej = 1.00.

**t\_blank.** = 5.761 × √(3 × 485 ÷ (16 × 14,200 × 1.00)) = 5.761 × √(1,455 ÷ 227,200) = 5.761 ×
√0.0064040 = 5.761 × 0.080025 = **0.4610 in (11.7101 mm)** — a larger blank than PPC-101's,
consistent with its larger design pressure, despite its smaller bore diameter.

### Station 9 Drill — Permanent Blank Minimum Thickness

**Q32.** PPC-101's permanent blank: d = 7.981 in, P = 275 psig, S = 18,900 psi, Ej = 1.00
(Practice Piping Circuit File). What is the required blank thickness?

A. 0.4169 in
B. 0.4610 in
C. 7.981 in
D. 10.5883 in

**Q33.** PPC-108's permanent blank: d = 5.761 in, P = 485 psig, S = 14,200 psi, Ej = 1.00
(Practice Piping Circuit File). What is the required blank thickness?

A. 5.761 in
B. 0.4169 in
C. 0.4610 in
D. 11.7101 in

**Q34.** A spare-connection blank: d = 4.813 in, P = 210 psig, S = 18,500 psi, Ej = 0.94. What
is the required blank thickness?

A. 0.94 in
B. 0.22902 in
C. 4.813 in
D. 5.8171 in

**Q35.** A spare-connection blank: d = 3.068 in, P = 150 psig, S = 17,000 psi, Ej = 1.00. What
is the required blank thickness?

A. 3.068 in
B. 3.1696 in
C. 0.12479 in
D. 150 in

### Station 9 Answer key

**Q32: A** t = 7.981 × √(3 × 275 ÷ (16 × 18,900 × 1.00)) = 0.4169 in (10.5883 mm). Wrong paths: B = this is PPC-108's blank thickness, a different circuit; C = the bore diameter was reported alone, with no formula applied; D = the SI mm result was reported but mislabeled as inches.
**Q33: C** t = 5.761 × √(3 × 485 ÷ (16 × 14,200 × 1.00)) = 0.4610 in (11.7101 mm). Wrong paths: A = the bore diameter was reported alone, with no formula applied; B = this is PPC-101's blank thickness, a different circuit; D = the SI mm result was reported but mislabeled as inches.
**Q34: B** t = 4.813 × √(3 × 210 ÷ (16 × 18,500 × 0.94)) = 0.22902 in (5.8171 mm). Wrong paths: A = the Ej value itself was reported, mislabeled as a thickness; C = the bore diameter was reported alone, with no formula applied; D = the SI mm result was reported but mislabeled as inches.
**Q35: C** t = 3.068 × √(3 × 150 ÷ (16 × 17,000 × 1.00)) = 0.12479 in (3.1696 mm). Wrong paths: A = the bore diameter was reported alone, with no formula applied; B = the SI mm result was reported but mislabeled as inches; D = the design pressure was reported alone, mislabeled as a thickness.
