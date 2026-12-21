# Chapter 2 — WPS, PQR and Welder Qualification Records

Part B does not stop at the replicas. A good share of the questions hand you a stack of paperwork (a welding procedure, the test record behind it and a welder's qualification card) and ask whether the work in front of you is allowed. This chapter shows you how to read each document line by line, how the three connect, and how to catch the errors in a draft procedure before anyone strikes an arc.

All the examples use Practice Specification PS-1 (Appendix A) and Practice Exhibits B-1 to B-6 (Appendix B). Keep both open while you read. The numbers are made up for this book; the method is what carries over to the real exam book.

## The three documents and how they connect

### The WPS: the recipe

A **welding procedure specification (WPS)** is a written instruction for making a production weld. It tells the welder what process to use, on what base metal, in what thickness range, with what joint design, filler metal, current, preheat and travel speed. Most values are given as **ranges**, not single numbers, because no two welds on the shop floor are made at exactly the same settings.

Think of the WPS as the recipe. It is written for the welder and the inspector to follow, and it is the document you check production against.

### The PQR: the proof that the recipe works

A **procedure qualification record (PQR)** is a record of one real test weld. Someone welded a test plate, wrote down the **actual** values used (one set of amps, one voltage, one travel speed), then cut the plate into specimens and tested them. The PQR records those test results: tension tests, bend tests and visual examination.

The PQR is history. It says "this is what we did and this is how it tested." It is never changed to suit a new job. If the job changes in an important way, you weld a new test plate and write a new PQR.

PS-1 10.1 ties the two together: every production weld shall be made to a WPS **supported by** a PQR. The WPS names its supporting PQR on the form (Exhibit B-1 lists "Supporting PQR: PQR-01").

### The welder qualification record: proof of the person

The WPS and PQR prove the **procedure** is sound. They say nothing about whether a particular welder has the skill to follow it. That is the job of the **welder qualification record** (sometimes called a welder performance qualification record). It records the test the welder passed and, from that, the **ranges the welder is qualified for**: process, positions, thickness and filler metal.

| Document | Answers the question | Exhibit |
|---|---|---|
| WPS | How must this weld be made? | B-1, B-3, B-6 |
| PQR | Did this procedure produce sound, strong weld metal when tested? | B-2 |
| Welder qualification record | Is this person qualified to make this kind of weld? | B-4 |
| Mill test report (MTR) | What is this steel, and does its heat number trace? | B-5 |

A production weld is in order only when all three line up: the weld is made to a WPS, the WPS is supported by a PQR, and the welder is qualified for the process, position, thickness and filler being used (see Figure 2-1).

![PQR-01 supports WPS-01, which is used by welder W-14, qualified by record B-4](../images/diagrams/ch02-wps-pqr-welder.png)

*Figure 2-1. Each document answers a different question: the PQR proves the procedure, the WPS gives the production ranges, and the welder's own record shows what that person may weld.*

> **What the exam asks:** Expect recall questions on which document does what ("Which record shows the actual amperage used on the test plate?"), and apply questions that make you move between documents to reach one decision.

## Reading a WPS line by line

Open Exhibit B-1 (WPS-01). Read it top to bottom once before any question, and say to yourself what each line limits.

| Line on WPS-01 | What it tells you | What you check in production |
|---|---|---|
| Supporting PQR: PQR-01 | The test record this WPS rests on | That PQR-01 exists and supports every line (next section) |
| Process: SMAW | Stick welding only | No other process may be used under this WPS |
| Base metal: Group G1 | A36 or A53 Grade B (PS-1 3.1) | The material on the job is G1 (check the MTR) |
| Thickness range: 1/8 in. to 3/4 in. | Limits of thickness this WPS covers | The joint is within that range |
| Joint: single-V, CJP, steel backing; 45°, 1/4 in. root opening, 0 in. root face | Joint design | Fit-up against PS-1 4.2 tolerances |
| Positions: flat, horizontal, vertical (uphill) | Where the weld may be made | No overhead and no vertical downhill under this WPS |
| Filler metal: E7018 | One electrode classification | Electrode box label and stub ends |
| DCEP | Current type and polarity | Machine setting |
| Preheat per PS-1 Table 5.1, never below 50°F | Minimum temperature before welding | Temperature-indicating crayon or thermometer, 3 in. from the joint (PS-1 5.2) |
| Interpass 500°F maximum | Hottest the joint may be before the next pass | Measure before each pass |
| Maximum heat input: 45 kJ/in. | Upper limit of energy per inch | Calculate from amps, volts and travel speed |
| Pass table | Electrode size and amp, volt and speed ranges for root and for fill and cap | Readings taken during welding |

Two things trip people up on the pass table. First, the root pass and the fill passes have **different** ranges. A reading of 115 A is fine on a fill pass (110–150 A) but too high on the root (80–110 A). Always ask "which pass is being made?" before you compare. Second, the ranges and the heat input limit are **separate** checks. Being inside every range does not prove the heat input is under the maximum, as the worked examples below show.

### Checking production against the WPS

PS-1 10.3 gives the production tolerances: amperage, voltage and travel speed must each be **within the WPS range**, and heat input must be **not more than the WPS maximum**. The method:

1. Identify the WPS in use and the pass being welded (root or fill and cap).
2. Read the amps and volts (from a calibrated meter at or near the arc, not only the machine dial).
3. Measure travel speed: mark a length of weld, time it, and divide length by time in minutes.
4. Compare each of the three readings with its range. Any one outside = the weld is not being made to the WPS.
5. Calculate heat input with PS-1 10.4 and compare with the maximum.
6. Record the result. For a reject, record the PS-1 clause and the measured value (PS-1 11.1).

### The heat input formula

PS-1 10.4:

**Heat input (kJ/in.) = (volts × amps × 60) ÷ (travel speed in in./min × 1,000)**

The 60 turns minutes into seconds (the arc delivers volts × amps joules every second; travel speed is in inches per minute). The 1,000 turns joules into kilojoules. Heat input goes **up** with more amps or more volts, and goes **up** when the welder travels **slower**. Slow travel is the most common way a welder pushes heat input over the limit without touching the machine.

**Worked example 1 — the PQR value.** PQR-01 lists 125 A, 24 V and 5.0 in./min for the fill passes.

- Top: 24 × 125 × 60 = 180,000
- Bottom: 5.0 × 1,000 = 5,000
- Heat input = 180,000 ÷ 5,000 = **36.0 kJ/in.**, which matches the 36.0 kJ/in. recorded on Exhibit B-2.

**Worked example 2 — a fill pass that passes.** A fill pass on WPS-01 reads 140 A, 24 V, 5 in./min.

- Ranges: 140 A is within 110–150; 24 V is within 22–26; 5 in./min is within 4–8. All three pass.
- Heat input = (24 × 140 × 60) ÷ (5 × 1,000) = 201,600 ÷ 5,000 = **40.3 kJ/in.**
- 40.3 is not more than 45. **Acceptable** (PS-1 10.3).

**Worked example 3 — inside every range, still rejected.** A fill pass reads 145 A, 25 V, 4.5 in./min. (See Figure 2-2 for the four checks side by side.)

- Ranges: 145 A (110–150), 25 V (22–26), 4.5 in./min (4–8). All three pass.
- Heat input = (25 × 145 × 60) ÷ (4.5 × 1,000) = 217,500 ÷ 4,500 = **48.3 kJ/in.**
- 48.3 is more than 45. **Not acceptable** under PS-1 10.3, even though every individual reading is in range.

This is why WPS-01 needs a separate heat input limit. At the top of the fill ranges (150 A, 26 V) and the slowest travel (4 in./min), heat input would be 234,000 ÷ 4,000 = 58.5 kJ/in., far over the limit.

![Production check of a WPS-01 fill pass: amps, volts and travel in range, heat input over the maximum](../images/diagrams/ch02-heat-input-check.png)

*Figure 2-2. Amps, volts and travel speed all pass their ranges, yet the calculated heat input of 48.3 kJ/in. is over the 45 kJ/in. maximum, so the weld is rejected.*

**Worked example 4 — measuring travel speed.** You mark 9 in. of a fill pass and time it at 2 minutes 15 seconds. Convert the time to minutes first: 15 seconds = 0.25 minute, so the time is 2.25 minutes. Travel speed = 9 ÷ 2.25 = **4.0 in./min**. (A common slip is to read "2:15" as 2.15 or 2.5 minutes.) If the readings were 150 A and 25 V, heat input = (25 × 150 × 60) ÷ (4.0 × 1,000) = 225,000 ÷ 4,000 = **56.3 kJ/in.** Travel speed is in range, amps and volts are in range, and the weld is still rejected for heat input.

**Worked example 5 — working backward.** On WPS-01, a welder running a fill pass at 150 A and 26 V asks how slowly he may travel. Set heat input equal to 45 and solve for speed:

- Speed = (volts × amps × 60) ÷ (heat input × 1,000) = (26 × 150 × 60) ÷ (45 × 1,000) = 234,000 ÷ 45,000 = **5.2 in./min**
- Any travel speed **slower** than 5.2 in./min at these settings puts heat input over 45 kJ/in.

**Worked example 6 — the range governs first.** On Exhibit B-3 (WPS-02, FCAW), what is the highest amperage allowed at 26 V and 12 in./min? Solving the heat input formula for amps gives (40 × 12 × 1,000) ÷ (26 × 60) = 480,000 ÷ 1,560 = about 308 A. But the WPS amperage range stops at **250 A**. Both limits apply, so the answer is 250 A. Always take the tighter of the two.

> **Bench tip:** Write the formula at the top of your scratch work the same way every time, top line first, then bottom line, then divide. Most heat input errors on the exam come from dropping the 60 or the 1,000, not from bad multiplication. A quick sense check: SMAW fill passes in this book land in the 25–60 kJ/in. band; an answer of 3.6 or 360 means a factor slipped.

> **What the exam asks:** You will be given amps, volts and travel speed (or a length and a time) and asked whether production meets the WPS. Check the pass type, check each range, then calculate heat input. A distractor will almost always be "acceptable, because every reading is within range."

## Checking that a PQR supports a WPS

When you hold a WPS, the first question is whether its supporting PQR really supports it. Put Exhibit B-1 (WPS-01) beside Exhibit B-2 (PQR-01) and work through four checks. (See Figure 2-3 for the whole check as one flow.)

![Checklist flow: does PQR-01 support WPS-01](../images/diagrams/ch02-pqr-support-check.png)

*Figure 2-3. Six essential variables, then the tension and bend results; one NO anywhere means the PQR does not support the WPS.*

### Check 1 — Essential variables (PS-1 10.2)

An **essential variable** is one that, if changed, requires a new or revised WPS **and a new PQR**. The idea is that these variables change the strength or soundness of the weld enough that the old test no longer proves anything. PS-1 10.2 lists six:

| PS-1 10.2 | Essential variable | WPS-01 | PQR-01 | Supported? |
|---|---|---|---|---|
| (a) | Welding process | SMAW | SMAW | Yes |
| (b) | Filler metal classification | E7018 | E7018 | Yes |
| (c) | Base metal group | G1 | A36 = G1 | Yes |
| (d) | Shielding gas | None (SMAW) | None | Yes |
| (e) | Preheat decrease more than 25°F | Per Table 5.1, 50°F minimum | 60°F | Yes (10°F lower, within 25°F) |
| (f) | Thickness range (1/8 in. to 2T) | 1/8 in. to 3/4 in. | T = 3/8 in. | Yes (see Check 2) |

Notice what is **not** on the list. Under PS-1, welding position, travel speed, interpass temperature, electrode diameter and joint details are not essential variables. A WPS may list positions the PQR was not tested in without a new PQR. (Other values on the WPS must still meet PS-1 itself, as the WPS-03 review below shows.) Real codes have their own lists, often longer, and some depend on whether impact testing applies; the lesson is to read the list in the book you are given and nothing more.

### Check 2 — Thickness range

PS-1 10.2(f) says a PQR qualifies **1/8 in. to 2T**, where T is the PQR test plate thickness. A test plate of 1 in. or more qualifies 1/8 in. and over.

For PQR-01, T = 3/8 in.:

- 2T = 2 × 3/8 = 6/8 = **3/4 in.**
- Range qualified: **1/8 in. to 3/4 in.**
- WPS-01 lists 1/8 in. to 3/4 in. Exactly supported.

| PQR test plate T | Range qualified (PS-1 10.2(f)) |
|---|---|
| 1/4 in. | 1/8 in. to 1/2 in. |
| 3/8 in. | 1/8 in. to 3/4 in. |
| 1/2 in. | 1/8 in. to 1 in. |
| 5/8 in. | 1/8 in. to 1-1/4 in. |
| 1 in. or more | 1/8 in. and over |

Keep in mind that PS-1 itself covers only 1/8 in. to 1-1/2 in. (PS-1 1.1), so "and over" never takes a PS-1 job past 1-1/2 in.

### Check 3 — Tension results (PS-1 8)

PS-1 8.1 requires each reduced-section tension specimen to reach at least the minimum tensile strength of the base metal group: **58,000 psi for G1**, **65,000 psi for G2**. PS-1 8.2 gives the arithmetic: tensile strength = maximum load ÷ (width × thickness).

Check both specimens on PQR-01 yourself; never trust the typed-in answer.

- Area = 0.750 in. × 0.375 in. = **0.28125 in.²** (about 0.281 in.²)
- T-1: 19,400 lb ÷ 0.28125 in.² = 68,978 psi, which rounds to the **68,980 psi** shown. 68,980 is at least 58,000. Pass.
- T-2: 18,900 lb ÷ 0.28125 in.² = **67,200 psi**. At least 58,000. Pass.

T-2 broke in the weld metal. Under PS-1 8.1 that does not matter: the only test is whether the strength reached the minimum. Do not reject a specimen for its failure location unless the specification you are using says to.

Two common slips: dividing the load by only the width or only the thickness (giving 25,867 or 51,733 psi for T-1), and comparing with the wrong group's minimum. If the base metal were G2, the bar would be 65,000 psi.

### Check 4 — Bend results (PS-1 7)

PS-1 7.2 rejects a bend specimen for (a) any single open discontinuity longer than 1/8 in., (b) more than 3/8 in. in total of open discontinuities between 1/32 in. and 1/8 in., or (c) a corner crack longer than 1/4 in. (unless it clearly comes from slag or another internal discontinuity). PS-1 7.3: discontinuities smaller than 1/32 in. are not counted.

Work in 32nds so the fractions add easily: 1/32 = 1, 1/16 = 2, 3/32 = 3, 1/8 = 4, 3/8 = 12.

- B-1: one discontinuity, 1/16 in. Not over 1/8 in. Total 2/32, far under 12/32. Pass.
- B-2 and B-3: none. Pass.
- B-4: 1/16 in. and 3/32 in. Neither is over 1/8 in. Total = 2/32 + 3/32 = **5/32 in.**, under 12/32 (3/8 in.). Pass.

PQR-01 also records an acceptable visual examination. All four checks pass, so PQR-01 supports WPS-01.

> **Bench tip:** When a PQR question gives load and dimensions, write the area on its own line before dividing. Seeing "0.281" in front of you makes it obvious when an option was computed with 0.375 or 0.750 instead.

> **What the exam asks:** Expect to recompute a tensile strength, judge a bend specimen against the acceptance clause, work out the thickness range a test plate qualifies, and decide whether a change (new filler, new base metal, thicker plate) needs a new PQR.

## Reading a welder qualification record

Open Exhibit B-4 (Welder W-14). The top half records the test; the bottom half records what the test qualifies. Check that the bottom half really follows from the top half and PS-1 Section 9.

| Test fact | PS-1 rule | What W-14 is qualified for |
|---|---|---|
| SMAW | 9.4 — a change of process requires a new test | SMAW only |
| 3G (vertical uphill) | 9.1 table, row 3G | Groove: flat, horizontal, vertical. Fillet: flat, horizontal, vertical |
| 3/8 in. test plate | 9.2 table | 1/8 in. to 3/4 in. |
| E7018 | 9.3 — E7018 qualifies E7018 only | E7018 only (not E6010) |
| Tested March 10, 2026 | 9.5 — lapses after 6 months without using the process | Kept current by the continuity log |

The record's "Qualified ranges" table matches PS-1 Section 9, so it is correct as written. On the exam, do this check anyway. A record can be filled in wrongly, and a question may ask you to spot it.

### Positions

Under PS-1 9.1, a 3G test does **not** qualify overhead. To weld overhead, W-14 would need to pass a 4G test as well; 3G and 4G together qualify all positions. Read the 9.1 table by row (test taken) and then across (what it qualifies), not the other way round.

### Continuity

PS-1 9.5 says the qualification lapses if the welder has not used the process for 6 months. The clock runs from the **last date the process was used**, not from the test date. W-14's log shows SMAW use on June 2, 2026 and August 28, 2026. With no later entry, the qualification stays in force until 6 months after August 28, 2026, that is, until about **February 28, 2027**. After that, W-14 needs a new test before welding SMAW on PS-1 work.

The common trap is counting 6 months from the test date (which would give September 10, 2026). The continuity log exists exactly to extend the qualification past that.

### Worked examples: can W-14 weld this joint?

Use the same four questions every time: process, position, thickness, filler metal. Then check continuity on the date of the work. One "no" is enough to stop.

| Job | Process | Position | Thickness | Filler | Continuity | Decision |
|---|---|---|---|---|---|---|
| Overhead groove, 1/2 in. A36, E7018, Nov. 2026 | SMAW, yes | Overhead, **no** (9.1) | yes | yes | yes | **No** |
| Vertical groove, 1 in. A36, E7018, Nov. 2026 | yes | yes | 1 in., **no** (9.2, max 3/4 in.) | yes | yes | **No** |
| Horizontal fillet with FCAW E71T-1C, Nov. 2026 | FCAW, **no** (9.4) | — | — | **no** | — | **No** |
| Flat groove, 1/2 in., E6010 root, E7018 fill, Nov. 2026 | yes | yes | yes | E6010, **no** (9.3) | yes | **No** |
| Vertical groove, 1/2 in. A36, E7018, Jan. 15, 2027 | yes | yes | yes | yes | Aug. 28, 2026 to Jan. 15, 2027 is under 6 months, yes | **Yes** |
| Horizontal fillet, 1/2 in. A36, E7018, Nov. 2026 | yes | yes (fillet F, H, V) | yes | yes | yes | **Yes** |

Note that the last two "yes" answers are about the **welder** only. The job must still be made to a WPS that covers it (here WPS-01, which allows flat, horizontal and vertical uphill on G1 up to 3/4 in.).

> **What the exam asks:** A typical question describes a job and asks whether the welder is qualified. Check the four items and the continuity date; the wrong options usually rest on one overlooked limit (overhead, thickness, process, electrode, or counting continuity from the test date).

## Reviewing a draft WPS: a full worked review of Exhibit B-6

Exhibit B-6 is a draft WPS-03 sent to you for review before use. The drafter claims PQR-01 supports it. Your job is to find every line that conflicts with PS-1 or with PQR-01, and to avoid calling something an error when it is not.

### The review method

1. Confirm the supporting PQR named on the draft, and pull it.
2. Check each essential variable in PS-1 10.2 against the PQR.
3. Check every other line against the body of PS-1 (scope, materials, filler use, preheat, interpass).
4. For each finding, write the line, the value, the clause, and why it fails.
5. Note anything that looks unusual but is **not** a violation, so you do not reject it by mistake.

### Line-by-line findings

**Finding 1 — Base metal group G2.** PQR-01 was welded on A36, which is G1 (PS-1 3.1). A change from G1 to G2 is an essential variable under PS-1 10.2(c). PQR-01 cannot support a G2 procedure. **Error.** A new PQR on G2 material is needed.

**Finding 2 — Thickness range 1/8 in. to 2 in.** PQR-01's test plate is 3/8 in., so it qualifies 1/8 in. to 2T = 3/4 in. (PS-1 10.2(f)). Two inches is beyond that. **Error.** Separately, 2 in. is outside the scope of PS-1 itself, which covers 1/8 in. to 1-1/2 in. (PS-1 1.1), so even a new PQR on 1 in. plate could not take this WPS past 1-1/2 in. under PS-1.

**Finding 3 — E6010 root on G2.** PS-1 3.2 allows E6010 on **G1 root passes only**. It may not be used on G2 at all. **Error.** It is also an essential-variable change from the PQR, which used E7018 for every pass, including the root (PS-1 10.2(b)).

**Finding 4 — Preheat 50°F for all thicknesses.** For G2, PS-1 5.1 requires 50°F up to 3/4 in. but **225°F** for joints over 3/4 in. to 1-1/2 in. A blanket 50°F is too low for every G2 thickness over 3/4 in. that the draft claims to cover. **Error** against PS-1 5.1.

**Finding 5 — Interpass maximum 600°F.** PS-1 5.3 sets a maximum interpass temperature of 500°F. **Error.** (The PQR's recorded 340°F does not change this; the specification limit governs.)

**Not an error on its own — Positions: All.** Welding position is not an essential variable in PS-1 10.2, and PS-1 does not limit the positions a WPS may list. PQR-01 was tested in 3G, but that does not restrict the WPS to 3G under PS-1. Rejecting the draft for "All" would be a wrong call. What "All" does mean in practice is that each **welder** using WPS-03 must be qualified for the position being welded; that is checked on the welder's record, not on the WPS.

**Worth a comment, not a PS-1 violation — no maximum heat input.** Unlike WPS-01, the draft gives no maximum heat input. PS-1 10.3 says production heat input must not exceed "the WPS maximum," so without one the inspector has nothing to check against. A good review asks the drafter to add it.

### Summary of the review

| Line on draft WPS-03 | Value | Against | Verdict |
|---|---|---|---|
| Base metal | G2 | PS-1 10.2(c); PQR-01 is G1 | Error |
| Thickness range | 1/8 in. to 2 in. | PS-1 10.2(f) (max 3/4 in. from T = 3/8 in.); PS-1 1.1 scope | Error |
| Filler metal | E6010 root | PS-1 3.2 (E6010 on G1 roots only); PS-1 10.2(b) | Error |
| Preheat | 50°F for all thicknesses | PS-1 5.1 (225°F for G2 over 3/4 in.) | Error |
| Interpass | 600°F | PS-1 5.3 (500°F max) | Error |
| Positions | All | Not an essential variable under PS-1 10.2 | Not an error on its own |
| Maximum heat input | Not stated | PS-1 10.3 needs a WPS maximum to check against | Comment |
| Process, joint, fill amps/volts/travel | SMAW; single-V 45°, 1/4 in. root opening, backing; 110–150 A, 22–26 V, 4–8 in./min | Same as PQR-01 and WPS-01 | No conflict |

Of the five errors, three are essential-variable changes from PQR-01 (base metal group, thickness, filler classification). Those three alone mean PQR-01 cannot support this WPS. The other two (preheat and interpass) break PS-1 directly and would be errors even with a new G2 PQR.

> **Bench tip:** On a review question, make a two-column list before you read the options: "Essential variable changes" and "Other PS-1 violations." Then add a third short column, "Looks odd but allowed." Most wrong options come from the third column.

> **What the exam asks:** You may be asked to find the one error in a WPS, to pick the item that is **not** an error, or to count how many essential variables changed from the PQR. Know the 10.2 list cold and you can answer all three.

## Practice Questions

**2-1.** Which document is a record of the actual variables used to weld a test coupon and the results of testing it?

A. Welding procedure specification (WPS)
B. Procedure qualification record (PQR)
C. Welder qualification record
D. Mill test report (MTR)

**2-2.** Per PS-1 10.1, every production weld shall be made to:

A. a PQR signed by a welding engineer
B. the welder's qualification record
C. the dimensions on the drawing
D. a WPS supported by a PQR

**2-3.** Per PS-1 10.4, which expression gives heat input in kJ/in.?

A. (volts × amps × 60) ÷ (travel speed in in./min × 1,000)
B. (volts × amps) ÷ (travel speed in in./min × 1,000)
C. (volts × amps × 1,000) ÷ (travel speed in in./min × 60)
D. (volts × travel speed × 60) ÷ (amps × 1,000)

**2-4.** Using Exhibit B-2 (PQR-01), what heat input results from the recorded fill-pass values of 125 A, 24 V and 5.0 in./min?

A. 30.0 kJ/in.
B. 33.3 kJ/in.
C. 36.0 kJ/in.
D. 60.0 kJ/in.

**2-5.** Using Exhibit B-1 (WPS-01), a fill pass is made at 140 A, 24 V and 5 in./min. Per PS-1 10.3 and 10.4, what is the heat input and is the pass acceptable?

A. 40.3 kJ/in.; not acceptable, because it exceeds the 36.0 kJ/in. on PQR-01
B. 33.6 kJ/in.; acceptable
C. 40.3 kJ/in.; acceptable
D. 48.4 kJ/in.; not acceptable

**2-6.** Using Exhibit B-1 (WPS-01), a fill pass reads 145 A, 25 V and 4.5 in./min. Per PS-1 10.3, the pass is:

A. not acceptable; heat input is 48.3 kJ/in., over the 45 kJ/in. maximum, even though each reading is within its range
B. acceptable, because amps, volts and travel speed are each within the WPS ranges
C. acceptable; heat input is 40.3 kJ/in.
D. not acceptable, because the voltage is outside the WPS range

**2-7.** Using Exhibit B-1 (WPS-01), the **root** pass is run at 115 A, 23 V and 4 in./min. Per PS-1 10.3, the pass is:

A. acceptable; heat input is 39.7 kJ/in., under the 45 kJ/in. maximum
B. acceptable, because 115 A is within the 110–150 A range
C. not acceptable, because the travel speed is below the root range
D. not acceptable, because 115 A is above the 80–110 A root-pass range

**2-8.** Using Exhibit B-3 (WPS-02), an FCAW fillet weld is made at 250 A, 28 V and 10 in./min. Per PS-1 10.3 and 10.4:

A. heat input is 42.0 kJ/in.; acceptable, because it is under 45 kJ/in.
B. heat input is 42.0 kJ/in.; not acceptable, because it exceeds the WPS-02 maximum of 40 kJ/in.
C. heat input is 4.2 kJ/in.; acceptable
D. heat input is 70.0 kJ/in.; not acceptable

**2-9.** An inspector times a WPS-01 fill pass: 12 in. of weld is deposited in 2.5 minutes. Using Exhibit B-1, the travel speed is:

A. 4.8 in./min, within the fill-pass range
B. 30 in./min, outside the fill-pass range
C. 0.21 in./min, outside the fill-pass range
D. 4.8 in./min, outside the fill-pass range

**2-10.** Using Exhibit B-1 (WPS-01), a welder runs a fill pass at 150 A and 26 V. What is the slowest travel speed that keeps heat input at or below the WPS maximum?

A. 4.0 in./min
B. 4.8 in./min
C. 5.2 in./min
D. 6.0 in./min

**2-11.** Which of the following is NOT an essential variable under PS-1 10.2?

A. Welding process
B. Filler metal classification
C. Shielding gas
D. Welding position

**2-12.** Per PS-1 10.2(f), PQR-01 (Exhibit B-2), welded on 3/8 in. plate, qualifies a WPS thickness range of:

A. 1/8 in. to 3/8 in.
B. 1/8 in. to 3/4 in.
C. 3/16 in. to 3/4 in.
D. 1/8 in. and over

**2-13.** Per PS-1 10.2(f), a PQR welded on a 1-1/4 in. test plate qualifies:

A. 1/8 in. to 2-1/2 in.
B. 5/8 in. to 2-1/2 in.
C. 1/8 in. to 1-1/4 in.
D. 1/8 in. and over

**2-14.** Per PS-1 10.2(f), a PQR welded on 5/8 in. plate qualifies:

A. 1/8 in. to 1-1/4 in.
B. 1/8 in. to 5/8 in.
C. 5/16 in. to 1-1/4 in.
D. 1/8 in. and over

**2-15.** Using Exhibit B-2, what is the original cross-sectional area of tension specimen T-1 used in the PS-1 8.2 calculation?

A. 1.125 in.²
B. 0.281 in.²
C. 0.375 in.²
D. 0.563 in.²

**2-16.** Using Exhibit B-2, specimen T-2 broke in the weld metal at 67,200 psi. Per PS-1 8.1, T-2 is:

A. rejected, because a tension specimen must fail in the base metal
B. rejected, because it is below the 70,000 psi strength of E7018 weld metal
C. acceptable, because it reached at least the 58,000 psi G1 minimum
D. acceptable only if a third specimen is tested

**2-17.** A reduced-section tension specimen from a G1 PQR measures 0.750 in. × 0.375 in. and breaks at 15,800 lb. Per PS-1 8, the result is:

A. 56,180 psi; fails the 58,000 psi G1 minimum
B. 56,180 psi; passes the G1 minimum
C. 42,130 psi; fails the G1 minimum
D. 21,070 psi; fails the G1 minimum

**2-18.** A tension specimen from a **G2** PQR measures 0.750 in. × 0.375 in. and breaks at 18,000 lb. Per PS-1 8, the result is:

A. passes; 64,000 psi exceeds the 58,000 psi minimum
B. passes; 64,000 psi rounds up to the 65,000 psi minimum
C. fails; 64,000 psi is below the 70,000 psi filler metal strength
D. fails; 64,000 psi is below the 65,000 psi G2 minimum

**2-19.** Using Exhibit B-2, root bend B-4 shows open discontinuities of 1/16 in. and 3/32 in. Why is it acceptable per PS-1 7.2?

A. Root bends are not judged against PS-1 7.2.
B. Neither discontinuity is larger than 1/32 in.
C. Neither is longer than 1/8 in., and their total of 5/32 in. does not exceed 3/8 in.
D. Their total is under the 1/4 in. corner-crack limit.

**2-20.** A face-bend specimen on a new PQR shows a single open discontinuity 3/16 in. long that is not at a corner. Per PS-1 7.2, the specimen is:

A. acceptable, because the total does not exceed 3/8 in.
B. rejected, because a single open discontinuity is longer than 1/8 in.
C. acceptable, if the discontinuity came from slag
D. acceptable, because discontinuities under 1/4 in. are not counted

**2-21.** A bend specimen shows five open discontinuities: four at 3/32 in. and one at 1/16 in. None is at a corner. Per PS-1 7.2, the specimen is:

A. acceptable, because none is longer than 1/8 in.
B. rejected, because the total of 7/16 in. exceeds 3/8 in.
C. acceptable, because the total of 7/16 in. is under 1/2 in.
D. rejected, because more than four discontinuities are present

**2-22.** A face-bend specimen shows thirty tiny open discontinuities, each 1/64 in. long, and nothing else. Per PS-1 7, the specimen is:

A. rejected, because the total of 15/32 in. exceeds 3/8 in.
B. rejected, because any open discontinuity on a bend specimen rejects it
C. rejected, because more than ten discontinuities are present
D. acceptable, because open discontinuities smaller than 1/32 in. are not counted

**2-23.** Compare Exhibit B-1 (WPS-01) with Exhibit B-2 (PQR-01). The WPS thickness range of 1/8 in. to 3/4 in. is:

A. exactly the range PQR-01 qualifies, since 2T = 2 × 3/8 in. = 3/4 in.
B. too wide, because PQR-01 qualifies only its own 3/8 in. thickness
C. too narrow; PQR-01 qualifies 1/8 in. and over
D. impossible to judge without the bend test results

**2-24.** The shop wants to revise WPS-01 to use GMAW with ER70S-6 while keeping PQR-01 as support. Per PS-1 10.2, this is:

A. acceptable, because the base metal group is unchanged
B. acceptable, if heat input stays under 45 kJ/in.
C. not acceptable; process and filler metal classification are essential variables, so a new PQR is required
D. acceptable, if every welder requalifies with GMAW

**2-25.** The shop wants to add ASTM A992 to WPS-01 as a base metal. Per PS-1 3.1 and 10.2:

A. no change is needed; both are carbon steels
B. only the preheat line must change
C. it is acceptable if the thickness stays at 3/4 in. or less
D. a new PQR is required, because A992 is G2 and PQR-01 is G1

**2-26.** Using Exhibit B-5 (mill test report) and PS-1, what base metal group is the plate, and what minimum tensile strength must a tension specimen from a PQR on it reach?

A. G2; 65,000 psi
B. G1; 58,000 psi
C. G2; 74,100 psi
D. G1; 57,800 psi

**2-27.** May the plate in Exhibit B-5 be welded under WPS-01 (Exhibit B-1)?

A. Yes; 3/4 in. is within the WPS thickness range.
B. Yes; E7018 is approved for G2 in PS-1 3.2.
C. No; WPS-01 covers G1 only, and the plate is G2.
D. No; 3/4 in. is beyond the WPS thickness range.

**2-28.** Using Exhibit B-4 and PS-1 9.1, which weld is welder W-14 NOT qualified to make?

A. Flat groove weld
B. Overhead groove weld
C. Vertical fillet weld
D. Horizontal groove weld

**2-29.** Welder W-14 (Exhibit B-4) is assigned a vertical groove weld on 1 in. A36 plate with E7018. Per PS-1 9.2, W-14 is:

A. not qualified; the 3/8 in. test plate qualifies 1/8 in. to 3/4 in. only
B. qualified, because a 3G test qualifies all thicknesses
C. qualified, if the joint is preheated to 150°F
D. qualified, because WPS-01 allows vertical welding

**2-30.** Welder W-14 (Exhibit B-4) is asked to make horizontal fillet welds with FCAW, E71T-1C. Per PS-1, W-14 is:

A. qualified, because the record lists horizontal fillets
B. qualified, because E71T-1C and E7018 have the same strength
C. qualified, if the work is within 6 months of the last SMAW use
D. not qualified; a change of process requires a new test (PS-1 9.4)

**2-31.** Welder W-14 (Exhibit B-4) is asked to run an E6010 root pass on A36 plate in the flat position. Per PS-1, W-14 is:

A. qualified, because E6010 is approved for G1 root passes
B. not qualified; a welder qualified with E7018 is qualified for E7018 only (PS-1 9.3)
C. qualified, because the root pass is the easiest pass
D. not qualified, because flat is not listed on the record

**2-32.** On January 15, 2027, welder W-14 (Exhibit B-4) is assigned a vertical-uphill groove weld on 1/2 in. A36 with E7018, using WPS-01. The continuity log has no entries after August 28, 2026. Is W-14 qualified?

A. No; the qualification lapsed 6 months after the March 10, 2026 test date.
B. No; 1/2 in. is thicker than the 3/8 in. test plate.
C. Yes; process, position, thickness and filler are within range, and less than 6 months have passed since the last SMAW use.
D. No; vertical groove welds require both 3G and 4G tests.

**2-33.** If the continuity log in Exhibit B-4 receives no entries after August 28, 2026, at about what date does W-14's SMAW qualification lapse per PS-1 9.5?

A. September 10, 2026
B. December 2, 2026
C. February 28, 2027
D. August 28, 2027

**2-34.** Which document shows the positions, thickness range and filler metal a particular welder is qualified for?

A. Welder qualification record
B. Procedure qualification record
C. Welding procedure specification
D. Mill test report

**2-35.** In the review of draft WPS-03 (Exhibit B-6) against PS-1 and PQR-01, which line is NOT an error on its own?

A. Base metal: Group G2
B. Thickness range: 1/8 in. to 2 in.
C. Interpass (maximum): 600°F
D. Positions: All

**2-36.** Draft WPS-03 (Exhibit B-6) lists a maximum interpass temperature of 600°F. Per PS-1, this is:

A. acceptable, because PQR-01 recorded only 340°F
B. an error, because PS-1 5.3 sets a 500°F maximum
C. acceptable for G2 base metal
D. acceptable if the preheat is raised to 225°F

**2-37.** Draft WPS-03 (Exhibit B-6) calls for an E6010 root pass on G2 base metal. Why is this an error?

A. It is not an error, because E6010 is used for the root pass only.
B. E6010 is not an SMAW electrode.
C. E6010 must be stored in an oven at 250°F.
D. PS-1 3.2 allows E6010 on G1 root passes only.

**2-38.** Per PS-1 5.1, what minimum preheat applies to a G2 joint whose thickest part is 1 in., a thickness draft WPS-03 (Exhibit B-6) claims to cover at 50°F?

A. 50°F
B. 150°F
C. 225°F
D. 300°F

**2-39.** Ignoring its other errors, what is the greatest thickness draft WPS-03 (Exhibit B-6) could list while still being supported by PQR-01?

A. 3/4 in.
B. 3/8 in.
C. 1-1/2 in.
D. 2 in.

**2-40.** Besides exceeding what PQR-01 qualifies, the 2 in. upper thickness on draft WPS-03 also conflicts with which PS-1 clause?

A. PS-1 5.3, maximum interpass temperature
B. PS-1 1.1, scope of 1/8 in. to 1-1/2 in.
C. PS-1 9.2, welder thickness ranges
D. PS-1 4.4, butt joint misalignment

**2-41.** Which choice correctly lists the essential-variable changes (PS-1 10.2) between draft WPS-03 (Exhibit B-6) and PQR-01 (Exhibit B-2)?

A. Base metal group, thickness range and filler metal classification
B. Base metal group, thickness range, filler metal classification and positions
C. Base metal group and thickness range only
D. Base metal group, thickness range, filler metal, interpass temperature and preheat

**2-42.** What is the main purpose of a WPS?

A. To record the results of tension and bend tests
B. To prove that a welder has the skill to make a sound weld
C. To tell the welder the ranges of variables to use when making a production weld
D. To certify the chemistry and strength of the base metal

**2-43.** Using Exhibit B-1 (WPS-01), a fill pass reads 130 A, 27 V and 6 in./min. Per PS-1 10.3, the pass is:

A. acceptable; heat input is 35.1 kJ/in., under the 45 kJ/in. maximum
B. acceptable, because PQR-01 was welded at 24 V
C. not acceptable; heat input exceeds the 36.0 kJ/in. on PQR-01
D. not acceptable; 27 V is above the 22–26 V range, even though heat input of 35.1 kJ/in. is under the maximum

**2-44.** A job under WPS-01 uses 1/2 in. A36 plate. The plate and shop are at 40°F. Per PS-1 Section 5, before welding the joint must be:

A. welded as is, because preheat is needed only below 32°F
B. heated to at least 50°F, the PS-1 5.1 table value
C. heated to at least 70°F per PS-1 5.4
D. heated to at least 150°F

**2-45.** Using Exhibit B-3 (WPS-02), what is the highest amperage allowed for a pass at 26 V and 12 in./min?

A. 307 A
B. 180 A
C. 250 A
D. 280 A

**2-46.** Which exhibit records heat number 7K3390, the heat of the plate used to qualify the procedure in WPS-01?

A. Exhibit B-2 (PQR-01)
B. Exhibit B-1 (WPS-01)
C. Exhibit B-4 (welder W-14 record)
D. Exhibit B-5 (mill test report)

**2-47.** During a WPS-01 fill pass at 150 A and 25 V, an inspector times 9 in. of weld at 2 minutes 15 seconds. Per PS-1 10.3 and 10.4:

A. travel speed is 4.0 in./min; heat input is 56.3 kJ/in.; acceptable because speed is in range
B. travel speed is 4.0 in./min; heat input is 56.3 kJ/in.; not acceptable
C. travel speed is 3.6 in./min; heat input is 62.5 kJ/in.; not acceptable
D. travel speed is 4.0 in./min; heat input is 33.8 kJ/in.; acceptable

**2-48.** An inspector receives a draft WPS for review before use. What should be checked FIRST?

A. That the draft is signed by the shop supervisor
B. That every welder in the shop holds a current qualification
C. That the base metal heat numbers match the mill test reports
D. That a supporting PQR is named, and that the PQR's essential variables support the draft

**2-49.** In November 2026, welder W-14 (Exhibit B-4) is assigned a horizontal fillet weld on 1/2 in. A36 with E7018, using WPS-01. W-14 is:

A. not qualified, because fillet welds need a separate fillet test
B. not qualified, because the horizontal position requires a 2G test
C. qualified; SMAW, horizontal fillet, 1/2 in. and E7018 are all within the record, and continuity is current
D. not qualified, because 6 months have passed since the test date

**2-50.** Per PS-1 9.1, what additional test would qualify welder W-14 (Exhibit B-4) for all positions?

A. A 4G test
B. A 2G test
C. A 1G test
D. A second 3G test on 1 in. plate
