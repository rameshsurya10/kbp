<!-- drafting-notes
Ch 10 "Calculation Workshop" — CodePass Book 2 (ICC Fire Inspector II, Exam 67, 2024
edition), Task 13, file 1 of 2.

NO PRACTICE ITEMS IN THIS FILE. This is worked prose only: three stations, each a
formula stated in original words, a full substitution, a result, and a "Wrong paths:"
block naming the specific error behind each near-miss figure. qa/measure.py must report
stems=0 against this file. The drill MCQs that exercise these three skills live in the
domain chapters and the two sims, not here.

STATION SCOPE: Station 1 occupant load (sub-topic 0302), Station 2 fire flow
(sub-topic 0205), Station 3 height and area limits — new at Level II, carried by
sub-topics 0202/0209 (construction type) and 0301 (occupancy classification), and named
in ICC's published scope statement for this certification among the complex life-safety
and fire issues a Fire Inspector II evaluates. Book 1 teaches occupant load, egress
width and fire flow; it does not teach height and area at all.

NUMBER SOURCES — three, kept strictly separate and labelled in the prose itself:
  (a) Occupant-load areas, densities, quotients, rounded loads, egress coefficients and
      provided widths: every one is a row of the VALUES-INDEX in
      19-practice-building-file.md. Nothing in Station 1 was invented here and nothing
      contradicts that index. Cross-checked row by row.
  (b) Fire-flow constants (discharge constant 26.0, coefficient 0.90, the 0.50 projection
      exponent, the 40 sq ft/gpm area divisor, the 250 gpm step, the 0.60 sprinkler
      multiplier, the 1,000 gpm floor) and the hydrant test readings (56/40/1,240): the
      VALUES-INDEX carries no hydrant data and no required-flow figure, so this chapter
      supplies its own and says so in the running text, repeatedly. Chosen to sit away
      from any published real figure.
  (c) Height-and-area constants (tabular areas 21,500 and 17,400 sq ft, the frontage
      tiers 0.30/0.15, the sprinkler multipliers 3.00 and 2.00, the base ceilings of 11
      storeys and 160 ft, the 13 ft storey height): invented for this workshop, labelled
      as invented at every point of use. Building identities, gross areas, storey counts
      and heights come from Index A and are not altered.
NO REAL CODE TABLE VALUE IS STATED AS FACT ANYWHERE IN THIS FILE. No occupant-load
factor, no fire-flow requirement, no allowable-area figure, no height limit, no
frontage or sprinkler increase from any real table appears here. Every constant is
either a Practice Building File value or a declared invention of this workshop.

COPYRIGHT: no IFC/IBC/IFSTA sentence, table row, figure or heading reproduced. No
"shall be" / "shall not" / "is permitted to" phrasing (manual red-flag scan). Real code
formulas were deliberately NOT reproduced: the hydrant-discharge and available-flow
models below use this book's own constants and its own rounded 0.50 exponent, and the
text tells the reader plainly that the published values differ and must be looked up.

[VERIFY]: none in this file. There is no keyed option line here to carry one, and every
number is either a Practice Building File value or a declared workshop invention —
neither is a real-code claim. The one exam-scope statement (that height and area sit
inside the Level II role) is recorded for SME confirmation in the task report rather
than tagged inline, since an inline tag in a file with no answer key has nowhere to sit.

ARITHMETIC: every division and multiplication below is written as a checkable
expression and was run through qa/calc_check.py (0 mismatches). Separately, every stated
round-up was re-verified against math.ceil in Python — 14 of them, occupant loads and
required widths both — before this task was reported finished.

BOOK 1 SEPARATION: Book 1's Ch 7 works Brackenfield Crossing with 0.25 in and 0.40 in
coefficients, ÷ notation, and a "formula / substitution / result" beat with no
wrong-path analysis. This chapter works Kestrel Harbor with 0.22 in and 0.35 in, "/"
notation, a rounding-rules preamble Book 1 has no counterpart for, and a wrong-path
block after every answer. qa/overlap.py run against the whole Book 1 manuscript.
Comment stripped at build.
-->

\newpage

# Chapter 10 · Calculation Workshop

Most of Exam 67 asks you to judge something. Three parts of it ask you to compute something first and then judge the result, and those are the parts where a candidate who understands the subject perfectly well still loses marks — not because the concept is hard, but because a decimal got thrown away, a coefficient got swapped, or a multiplier got applied to the wrong number.

This chapter is three stations. Each one states a method in plain language, runs it end to end on a property from the Practice Building File, and then does something the rest of the book does not do: it lays out the near-miss answers beside the right one and names the exact mistake that produces each. Those are the **Wrong paths** blocks. Read them as carefully as you read the worked answer, because on a multiple-choice exam the wrong paths are not hypothetical — they are sitting in front of you as options B, C and D, and every one of them was manufactured by someone who knew precisely which slip you were most likely to make.

A word on where the numbers come from, because it matters for how you use them:

- Station 1 runs entirely on the VALUES-INDEX at the back of the Practice Building File. Every area, every density, every quotient and every rounded head count below is a row in that table.
- Stations 2 and 3 need inputs the VALUES-INDEX does not carry — hydrant test readings, a required-flow model, tabular areas, frontage credits, height ceilings. This workshop invents them and labels them as invented at every point of use. They are teaching scaffolding, chosen deliberately to sit nowhere near any published figure. **Never carry a constant from this chapter into a real inspection.** In the exam room and in the field you look the real ones up; what you carry out of here is the method and the discipline.

## 10.1 Four rounding rules, and the only one that is automatic

Rounding is where these three stations diverge, and mixing the rules up is the single most productive error an item writer has available. Fix these four in place before you compute anything.

**Head counts go up, always, without exception, and without regard to size.** A quotient of 473.25 is 474 people. A quotient of 8.05 is 9 people. There is no threshold to clear and no "nearest whole number" step anywhere in this — the fraction does not have to be large, or even visible at two decimal places, to buy one more whole occupant. The reason is not arithmetic convention, it is that the fraction represents a real person standing in the room, and you cannot evacuate four-fifths of somebody.

**Required egress widths go up too, to the next whole inch.** Same logic, different unit: a computed 233.20 in becomes 234 in of required clear width, because a component that provides 233 in provides less than the calculation demands.

**Flow figures do not round automatically in either direction.** Gallons per minute is a measured rate, not a count of people. You carry the decimal through the working and you report the result to whatever precision the question is asking for. If you find yourself rounding a flow up "to be safe", stop — you are importing the occupant-load rule into a place it does not belong, and you will disagree with the key.

**Height and area comparisons do not round at all; they are pass-or-fail against a computed ceiling.** Once you have an allowable figure, you compare the actual against it and report the margin. A building 60 sq ft over its computed allowable area is over. Rounding either number to something tidier is not conservatism, it is changing the answer.

Say the four rules out loud once before you start Station 1. Under a two-hour clock they need to be reflex, not recall.

\newpage

## 10.2 Station 1 — Occupant load

**The method.** Divide a space's floor area by the density assigned to that use, then push any remainder up to the next whole person. Where several spaces feed one shared component — a corridor, a stair, a set of exit doors — work out each space on its own, round each one, and only then add the rounded results together. Spaces with fixed seating skip the division entirely: the seats are already a count, so you count them.

The order matters more than it looks. Rounding each component before summing is not the same operation as summing the raw quotients and rounding once at the end, and the second version quietly loses people. Station 1's third example is built to show you exactly how many.

### Worked example 1A — a fraction small enough to ignore, and why you cannot

Quill River Technical Academy (B-05) has an academic classroom wing of 11,358 sq ft. The Practice Building File counts that wing at its invented classroom density of 24 sq ft per person.

    11,358 / 24 = 473.25 → rounds up to **474 occupants**

A quarter of a person is not a rounding error to be tidied away. It is the 474th occupant, and every downstream figure — required exit width, number of exits, whether the wing needs a second stair — is computed from 474, not 473.

**Wrong paths:** one near-miss answer reads 473, produced by truncating the decimal instead of rounding up; another reads 473 as well but arrives there by rounding 473.25 to the nearest whole number, which is a different error with the same output and is worth recognising separately, because the candidate who makes it will make it again on a quotient ending .60 and get away with it, reinforcing the habit. A third reads 207, from `11,358 / 55 = 206.51 → 207` — the arithmetic and the round-up are both flawless, but the divisor is the vocational shop density from a different space in the same building. A fourth reads 1,738, from `41,700 / 24 = 1,737.50 → 1,738` — the classroom density applied to the whole building's gross area, which sweeps in the shops, the corridors and the plant rooms as though they were classrooms.

Note what separates the third and fourth wrong paths from the first two. The first two are arithmetic failures. The last two are *reading* failures — the candidate divided correctly and rounded correctly, and still got it wrong, because they picked up the wrong number off the page. Under time pressure, the reading failures are the more common of the two.

### Worked example 1B — the smallest fraction in the whole dataset

Pell Street Market Hall (B-11) has a shared stock room of 3,381 sq ft, counted at this book's invented storage density of 420 sq ft per person.

    3,381 / 420 = 8.05 → rounds up to **9 occupants**

Five hundredths of a person. The quotient is 8.05, and the answer is 9. If any single line in this chapter is worth memorising as a shape rather than a number, it is this one — it is the cleanest demonstration available that the round-up rule has no minimum.

**Wrong paths:** one reads 8, the truncation. One reads 106, from `3,381 / 32 = 105.66 → 106` — the sales-floor density applied to a stock room, which is the same category of substitution as 1A's third path and turns nine people into a hundred and six. One reads 29, from `12,174 / 420 = 28.99 → 29` — the right density paired with the ground sales floor's area instead of the stock room's, a line-tracking slip on a table with three rows for the same property. And one reads 0.12, from inverting the division and computing 420 / 3,381 — an error that looks absurd written down and happens constantly on a calculator when the operands go in backwards under pressure. Its tell is that the answer is smaller than one; if a head count comes out below 1 for an occupied space, you have flipped the fraction.

### Worked example 1C — rounding order, and the person it costs

Halloway Auditorium and Civic Theatre (B-01) needs its whole-building load. Four components:

- Orchestra-level fixed seats: **812**. Counted, not calculated — the seats are bolted down.
- Balcony fixed seats: **244**. Same treatment.
- Standing lobby, 1,861 sq ft at the invented standing density of 6 sq ft per person: `1,861 / 6 = 310.17 → rounds up to **311**`
- Stage and backstage working area, 2,400 sq ft at the invented working-platform density of 22 sq ft per person: `2,400 / 22 = 109.09 → rounds up to **110**`

Sum the four rounded figures: 812 + 244 + 311 + 110 = **1,477 occupants**, which is the figure Index A carries for this property.

Now watch what happens if the rounding is deferred. A candidate who adds the raw quotients first gets 310.17 + 109.09 = 419.26, rounds that once to 420, adds the 1,056 seats and reports 1,476. One person short — and one person is not a rounding curiosity when the whole-building load sits at the boundary of an exit-count or a width requirement. Round every component, then add. Never the other way round.

**Wrong paths:** the 1,476 above, from summing before rounding. One near-miss reads 1,367, which is the correct method with the stage and backstage simply left out — the classic omission on a property whose obvious spaces are the house and the lobby and whose working areas sit behind the proscenium where nobody thinks to look. One applies a density to the fixed seating instead of counting seats, which produces a plausible-looking figure from an entirely inapplicable method. And one runs the lobby at the stage's 22 sq ft per person, `1,861 / 22 = 84.59 → 85`, collapsing a standing crowd of 311 to 85 because the two densities sat adjacent in the notes.

### Worked example 1D — a load carried straight into an egress width

Ashgrove Home Improvement Warehouse (B-12) shows both halves of the skill in one property: build the load, then spend it.

- Warehouse-format sales floor, 68,900 sq ft at 65 sq ft per person: `68,900 / 65 = 1,060.00` — no remainder, so no rounding step applies. **1,060 occupants.**
- Covered garden centre, 6,300 sq ft at the same density: `6,300 / 65 = 96.92 → rounds up to **97**`
- Receiving and back stock, 8,463 sq ft at 420 sq ft per person: `8,463 / 420 = 20.15 → rounds up to **21**`

Whole building: 1,060 + 97 + 21 = **1,178 occupants**, matching Index A.

The sales-floor exit doors, though, serve the sales floor — 1,060 occupants, not 1,178. Level components in this dataset are sized at 0.22 in of clear width per occupant:

    1,060 × 0.22 = 233.20 → rounds up to **234 in required**

The doors provide 240 in. Margin: 240 − 234 = **6 in**. Adequate, and adequate by very little, which is the condition worth flagging in a report because any future change to the layout eats the margin immediately.

**Wrong paths:** one reads 371 in, from `1,060 × 0.35 = 371.00` — the stairway coefficient applied to a set of level doors, which converts a comfortable pass into a 131 in deficit and would have an inspector writing up a compliant building. One reads 260 in, from `1,178 × 0.22 = 259.16 → 260` — the correct coefficient driven by the whole-building load rather than the load those particular doors actually serve, again failing a building that passes. One reads 233 in, the required width truncated instead of pushed up, which reports a 7 in margin where 6 in exists; on this property the verdict survives, but on a component sitting one inch inside the line it will not. And one reads 1,178 occupants for the doors themselves, skipping the width calculation entirely and comparing a head count against an inch measurement — a units error that is obvious when named and invisible at speed.

\newpage

## 10.3 Station 2 — Fire flow

Sub-topic 0205 asks a Fire Inspector II to evaluate fire flow test data. Note the verb. You are not being asked to run the test; you are being handed somebody else's readings and asked whether they support the conclusion someone has drawn from them. That is a three-part skill: turn a raw gauge reading into a flow figure, project what the supply will deliver at a stated residual pressure, and compare that projection against what the building needs.

**Every constant in this station is an invention of this workshop.** The Practice Building File carries no hydrant data, so this chapter supplies its own. The real discharge constant, the real projection exponent and the real required-flow method all differ from what follows, live in your permitted references, and must be looked up rather than recalled. What transfers out of this station is the shape of the three calculations and the errors that sit around them.

### Worked example 2A — a pitot reading becomes a flow

A flow test is run at Ashgrove Home Improvement Warehouse (B-12). One 2.5 in outlet is opened, and the pitot gauge in the stream reads 9 psi.

This workshop's discharge model is: flow = K × c × d² × √p, where **K is this book's invented discharge constant of 26.0**, **c is this book's invented outlet coefficient of 0.90** for the outlet type in use, d is the outlet diameter in inches and p is the pitot reading in psi.

Step by step:

    d² : 2.5 × 2.5 = 6.25
    K × c : 26.0 × 0.90 = 23.40
    K × c × d² : 23.40 × 6.25 = 146.25
    √p : 3 × 3 = 9, so √9 = 3
    flow : 146.25 × 3 = **438.75 gpm**

Report it as 438.75 gpm, or call it 439 gpm if the question wants a whole number. Do not push it up to 439 out of habit — this is a rate, not a head count, and the round-up rule from Station 1 has no business here.

**Wrong paths:** one option reads 487.50 gpm, from `26.00 × 6.25 = 162.50` then `162.50 × 3 = 487.50` — the outlet coefficient dropped, 1.00 used where the problem states 0.90, an omission that inflates the result by 11 percent and is completely silent because the arithmetic that follows it is correct. One reads 109.69 gpm, from `1.25 × 1.25 = 1.5625` then `23.40 × 1.5625 = 36.5625` and `36.5625 × 3 = 109.69` — the diameter halved into a radius before squaring, which is the single most durable error in this family and quarters the answer every time. One reads 1,316.25 gpm, from `146.25 × 9 = 1,316.25` — the pitot pressure used directly instead of its square root, which triples the flow and should be caught by a sanity check long before it reaches the answer sheet. And one reads 337.50 gpm, from `20.0 × 0.90 = 18.00`, `18.00 × 6.25 = 112.50`, `112.50 × 3 = 337.50` — a rounded-off 20.0 substituted for the model's stated 26.0, the error of a candidate reaching for a remembered constant instead of reading the one in front of them.

That last one deserves a moment. In an open-book exam, the constant is on the page. Reaching for memory instead of reading is not a knowledge failure — it is a time-pressure failure, and it is fixed by a habit, not by more study: when a problem states a constant, put your finger on it before you touch the calculator.

### Worked example 2B — projecting the supply to a target residual

The same test at B-12 records a static pressure of **56 psi** and a residual of **40 psi** while **1,240 gpm** is flowing. The question is what the supply will deliver at a residual of **20 psi**.

The idea is that pressure drop and flow move together in a fixed relationship, so a drop you have measured lets you project a drop you have not. Two drops:

    drop observed during the test : 56 − 40 = 16 psi
    drop available down to the target : 56 − 20 = 36 psi

Their ratio, and the scaling factor drawn from it — **this workshop uses a rounded projection exponent of 0.50, which makes the factor a plain square root**; the published exponent is a different figure and must be looked up:

    ratio : 36 / 16 = 2.25
    factor : 1.50 × 1.50 = 2.25, so the factor is 1.50
    projected flow : 1,240 × 1.50 = **1,860 gpm at 20 psi residual**

**Wrong paths:** one option reads 2,790 gpm, from `1,240 × 2.25 = 2,790` — the exponent forgotten entirely and the ratio applied straight, scaling the flow linearly with pressure drop, which overstates the supply by half. One reads 1,386.32 gpm, from `40 − 20 = 20`, `20 / 16 = 1.25`, `1.118 × 1.118 = 1.25` and `1,240 × 1.118 = 1,386.32` — the target subtracted from the *test residual* rather than from the *static*, which is the most frequent structural error in this calculation because both figures are sitting right there on the same test sheet. One reads 830.80 gpm, from the ratio inverted: `16 / 36 = 0.44`, `0.67 × 0.67 = 0.45`, `1,240 × 0.67 = 830.80` — the tell is that a projection down to a lower residual came out lower than the measured flow, which is physically backwards and should be caught on sight. And one reads 2,318.80 gpm, from `56 / 16 = 3.50`, `1.87 × 1.87 = 3.50`, `1,240 × 1.87 = 2,318.80` — the static pressure used as the numerator instead of the drop down to the target, mixing an absolute pressure into a calculation that only ever works on differences.

Three of those four wrong paths are the same underlying mistake wearing different clothes: treating a pressure and a pressure *drop* as interchangeable. Label your two subtractions on the page before you divide anything, and the whole family disappears.

### Worked example 2C — what the building actually needs

A projection is only half an evaluation. Now the demand side, and again with this workshop's own invented model: **required flow = gross floor area / 40, pushed up to the next whole 250 gpm step, then multiplied by 0.60 for a fully sprinklered building, with a floor of 1,000 gpm.** No part of that model is a real requirement. It is a set of moves chosen so you can practise the sequence.

B-12's gross area is 88,400 sq ft.

    base : 88,400 / 40 = 2,210.00 gpm
    step up to the next 250 gpm increment : 2,250 gpm
    sprinklered adjustment : 2,250 × 0.60 = 1,350 gpm
    floor check : 1,350 is above the 1,000 gpm floor, so 1,350 stands

**Required: 1,350 gpm. Available at 20 psi residual, from 2B: 1,860 gpm.** Comparison: 1,860 − 1,350 = **510 gpm of surplus**. The supply is adequate for this building as it stands, and the surplus is the number that belongs in the report — a bare "adequate" tells a plan reviewer nothing about how much expansion the site can absorb.

**Wrong paths:** one option reads 1,500 gpm, from `2,210 × 0.60 = 1,326.00` stepped up afterwards — the sprinkler adjustment applied before the 250 gpm step instead of after it, which is a sequencing error rather than an arithmetic one and is the hardest of the four to spot, because every individual operation is performed correctly. One reads 1,200 gpm, from `2,000 × 0.60 = 1,200.00` — the step taken downward to 2,000 rather than up to 2,250, importing a nearest-value habit into a model that only ever steps up. One reads 1,000 gpm, from `2,250 × 0.40 = 900.00` then floored — the 0.60 read as the size of the reduction rather than as the multiplier that survives it, so the candidate takes 60 percent off instead of keeping 60 percent, lands below the floor, and reports the floor. And one reads 2,250 gpm, the stepped figure with no sprinkler adjustment at all, which overstates the demand by 900 gpm and would have the inspector calling an adequate supply short.

A closing observation on this station. Wrong paths in 2A and 2B produce numbers that are visibly odd — a quartered flow, a projection that runs backwards. The wrong paths in 2C all produce perfectly reasonable-looking gpm figures. That is why sequencing errors are the dangerous ones: there is no sanity check available, only the discipline of doing the steps in the stated order.

\newpage

## 10.4 Station 3 — Height and area limits

This station is new at Level II. A Fire Inspector I is not asked to work it; a Fire Inspector II is, because the certification's scope covers evaluating complex life-safety and fire issues, and height and area limitations sit squarely inside that. The question usually arrives disguised as something else — a proposed addition, a mezzanine nobody counted, an existing building whose gross area you are asked to check against what its construction type and occupancy will carry.

**Everything numeric in this station except the buildings themselves is invented for this workshop.** Tabular areas, frontage credits, sprinkler multipliers, base storey counts, base height ceilings — all of them. The buildings, their gross areas, their storey counts and their heights come from the Practice Building File and are unchanged. The real ceilings live in your permitted references and are the whole reason this is an open-book exam.

**The workshop model.** Allowable area per storey = a tabular base area for the occupancy-and-construction pairing, multiplied by a single combined multiplier. That multiplier is built by addition, not by multiplication:

    multiplier = 1.00 + frontage credit + sprinkler credit

with this workshop's invented tiers:

- **Frontage credit** — 0.30 where the open-perimeter fraction reaches 0.75 or better, 0.15 where it reaches 0.50, otherwise nothing.
- **Sprinkler credit** — 3.00 for a fully sprinklered single-storey building, 2.00 for a fully sprinklered building of more than one storey.

Height is evaluated separately and by two independent tests: feet above grade against a base ceiling in feet, and storeys against a base ceiling in storeys. **Both have to pass.** A scheme that clears one and fails the other fails.

### Worked example 3A — an area check with almost nothing left in it

Ashgrove Home Improvement Warehouse (B-12): mercantile use, Type II-B construction, one storey above grade, 37 ft to the roof deck, 88,400 sq ft gross (Index A). It is fully sprinklered — ESFR over the racking, wet-pipe at the front (Index C). This workshop assigns the pairing a tabular base area of **21,500 sq ft per storey** and the site an open-perimeter fraction of **0.60**.

    frontage credit : 0.60 reaches the 0.50 tier but not the 0.75 tier, so 0.15
    sprinkler credit : fully sprinklered, single storey, so 3.00
    multiplier : 1.00 + 0.15 + 3.00 = 4.15
    allowable area : 21,500 × 4.15 = **89,225 sq ft**
    actual : 88,400 sq ft
    margin : 89,225 − 88,400 = **825 sq ft**

Compliant, with 825 sq ft in hand. That is the finding, and the margin is the part that earns its place in a report: an owner proposing to enclose another 1,200 sq ft of the garden centre has just been told, in advance, that the proposal breaks the building's allowable area — which is a far more useful thing for an inspector to be able to say than "it complies today."

**Wrong paths:** one option reads 67,725 sq ft allowable, from `21,500 × 3.15 = 67,725` — the multi-storey sprinkler credit of 2.00 applied to a single-storey building, which fails a compliant warehouse by nearly 21,000 sq ft. One reads 92,450 sq ft, from `21,500 × 4.30 = 92,450` — the frontage credit taken at the 0.75 tier when the stated fraction is 0.60, a tier misread that hands the building 3,225 sq ft it has not earned and would let that garden-centre enclosure through. One reads 64,500 sq ft, from `21,500 × 3.00 = 64,500` — the base 1.00 dropped out of the multiplier, so the building is credited for its sprinklers and its frontage but not for existing. And one reports a margin of 20,325 sq ft, which is `89,225 − 68,900` — the correct allowable compared against the sales floor's area instead of the building's gross, an error that leaves the verdict right and the margin wildly wrong, and therefore survives every check except reading the question again.

### Worked example 3B — two ceilings, both binding

Ridgemont Professional Tower (B-03): business occupancy over an assembly space at grade, Type I-B, nine storeys above grade, 118 ft to the roof deck, fully sprinklered on every level with an electric fire pump (Index A and Index C). This workshop assigns the pairing base ceilings of **11 storeys and 160 ft**, and applies no sprinkler height increase, on the workshop rule that a building already sprinklered by reason of its height does not also collect an increase for being sprinklered.

Two proposals arrive for a rooftop addition, each storey 13 ft floor to floor.

*Proposal A — two added storeys:*

    added height : 2 × 13 = 26 ft
    finished height : 118 + 26 = 144 ft, against the 160 ft ceiling → passes, 16 ft spare
    finished storeys : 9 + 2 = 11, against the 11-storey ceiling → passes, exactly at the limit

*Proposal B — three added storeys:*

    added height : 3 × 13 = 39 ft
    finished height : 118 + 39 = 157 ft, against the 160 ft ceiling → passes, 3 ft spare
    finished storeys : 9 + 3 = 12, against the 11-storey ceiling → **fails**

Proposal B is the whole point of this example. It clears the height ceiling in feet with room to spare and fails on storey count, and a reviewer who checks only the figure printed on the elevation drawing will approve it. The two ceilings are independent tests. Run both, every time, and state which one governs.

**Wrong paths:** one option approves Proposal B on the strength of 157 ft being under 160 ft — the feet-only check, and the reason this example exists. One allows twelve storeys by applying a sprinkler storey increase that this workshop's rule withholds from a building already sprinklered because of its height, which is a rule-scope error rather than an arithmetic one and is exactly the kind of thing an open-book candidate is expected to confirm on the page rather than assume. One measures height to the top of the rooftop mechanical screen at 127 ft instead of to the roof deck at 118 ft, and rejects Proposal B at `127 + 39 = 166 ft` — the right verdict reached through the wrong measurement, which is worse than a plain error because it survives the answer key and fails the next building; note that the same mistake leaves Proposal A at 153 ft, still passing, so nothing about the pair of results reveals the flaw. And one compares the addition's own 39 ft against the 160 ft ceiling and finds enormous headroom, evaluating the new work in isolation instead of the finished building.

### Worked example 3C — sixty square feet on the wrong side of the line

Drayton Cold Storage Terminal (B-15): storage occupancy, Type II-B, one storey plus a mezzanine, 42 ft to the roof deck, 74,880 sq ft gross (Index A). Dry-pipe through the freezer hall, wet-pipe over the dock — fully sprinklered (Index C). The office mezzanine is 1,760 sq ft (Index B) and that area is inside the 74,880 sq ft gross figure. This workshop assigns the pairing a tabular base area of **17,400 sq ft** and the site an open-perimeter fraction of **0.85**.

    frontage credit : 0.85 reaches the 0.75 tier, so 0.30
    sprinkler credit : fully sprinklered, single storey, so 3.00
    multiplier : 1.00 + 0.30 + 3.00 = 4.30
    allowable area : 17,400 × 4.30 = **74,820 sq ft**
    actual : 74,880 sq ft
    result : 74,880 − 74,820 = **60 sq ft over the allowable area**

Sixty square feet. A patch of floor roughly eight feet by eight feet, on a building the size of a city block, and the building is over. This is the mirror image of Station 1's 8.05: the fraction is trivial and the verdict is not. An inspector who computes 74,820 and then thinks "call it 75,000, that is close enough" has just passed a non-compliant building on a rounding preference.

**Wrong paths:** one option passes the terminal by 1,700 sq ft, computing `74,880 − 1,760 = 73,120` and comparing that — the mezzanine excluded from the counted area on the assumption that a mezzanine is not a storey and therefore does not count, which conflates two different questions and is the most substantive of the four errors here. One reads 57,420 sq ft allowable, from `17,400 × 3.30 = 57,420` — the base 1.00 dropped, failing the building by more than 17,000 sq ft and driving a fire-wall requirement that the correct arithmetic does not support. One reads 72,210 sq ft, from `17,400 × 4.15 = 72,210` — the frontage credit taken at the lower tier, which reaches the same over-area verdict by 2,670 sq ft rather than 60 and therefore looks like agreement while being a different finding entirely. And one rounds the allowable to 75,000 sq ft and passes the building, the rounding-preference error described above, which is the only one of the four that turns a fail into a pass.

## 10.5 Before you leave the workshop

Six habits, drawn from every wrong path above. They are worth more than the formulas, because the formulas will be printed in the references sitting open in front of you and these will not.

1. **Circle the divisor before you press a key.** Most wrong occupant loads in this chapter came from a correct division of the wrong two numbers. The buildings in the Practice Building File deliberately carry three or four rows apiece for exactly this reason.
2. **Round each component, then add.** Never sum raw quotients and round once. B-01 loses a person to that habit; a tighter building loses a required exit.
3. **Ask what the component actually serves.** A door serves the space behind it, not the building it sits in. B-12's sales-floor doors answer to 1,060 people, not 1,178.
4. **Label your subtractions in a flow calculation.** Static minus residual, static minus target — write both down before dividing, and three of the four fire-flow wrong paths become impossible.
5. **Do the steps in the stated order.** Step, then adjust. Not adjust, then step. Sequencing errors produce believable numbers and leave no trace.
6. **Never tidy a boundary figure.** 8.05 is nine people. 74,880 against 74,820 is over. The moment a number looks close enough to round, it is a number that decides the answer.

One last thing, and it applies to all three stations. Every constant in this chapter is invented — the densities, the coefficients, the discharge constant, the exponent, the tabular areas, the credits, the ceilings. That is deliberate, and it is not a limitation of the workshop; it is the workshop's point. Exam 67 is open book. You are not being asked to carry the numbers in your head. You are being asked to know which calculation the scenario is really pointing at, to run it in the right order, and to spot the four plausible ways it could have gone wrong before you commit to an option. That skill is portable to whatever the real tables say. The numbers are not.
