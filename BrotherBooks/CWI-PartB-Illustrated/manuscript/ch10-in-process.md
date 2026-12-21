# Chapter 10 — In-Process Monitoring

A WPS is only a promise until someone checks that the welder is keeping it. In-process monitoring means measuring the numbers that matter while the weld is being made: preheat, interpass temperature, amps, volts, travel speed and heat input. On Part B these become short calculations and table look-ups, and every one ends with the same question: is the measured value inside what the WPS and the specification allow?

## Preheat and Interpass Temperature

### Why preheat

Preheat slows the cooling of the weld and the heat-affected zone. Slower cooling gives a softer, tougher heat-affected zone and gives hydrogen time to escape before the steel is cold. Thick steel needs more preheat because it pulls heat out of the weld faster, and higher-strength steel needs more because it hardens more easily. Preheat also drives off surface moisture.

**Interpass temperature** is how hot the joint is at the moment the welder is ready to strike the arc for the next pass. It has two limits:

- a **minimum**, so the joint does not cool below the preheat between passes;
- a **maximum**, so the joint does not get so hot that the weld metal and heat-affected zone lose strength and toughness.

### Reading the PS-1 preheat table

PS-1 5.1 gives the minimum preheat **and interpass** temperature by base metal group and by the **thickest part at the joint**:

| Thickest part at the joint | G1 | G2 |
|---|---|---|
| Up to 3/4 in. | 50°F | 50°F |
| Over 3/4 in. to 1-1/2 in. | 150°F | 225°F |

**Method:**

1. Find the base metal group of each part (PS-1 3.1). If the parts are in different groups, use the column that gives the higher temperature.
2. Find the **thickest** part at the joint. Not the thinnest, not the average.
3. Read the row. "Up to 3/4 in." includes 3/4 in. exactly; "over 3/4 in." starts above it.
4. Check whether the base metal is below 32°F (PS-1 5.4, below).
5. The number you get is the minimum before the first pass **and** the minimum before every later pass.

**Worked examples:**

| Joint | Group | Thickest part | Row | Minimum preheat |
|---|---|---|---|---|
| A36 1/2 in. to A36 1/2 in. | G1 | 1/2 in. | Up to 3/4 in. | 50°F |
| A36 1/2 in. to A36 1 in. | G1 | 1 in. | Over 3/4 in. | 150°F |
| A572 Gr 50, 3/4 in. (Exhibit B-5) | G2 | 3/4 in. | Up to 3/4 in. | 50°F |
| A992 1-1/4 in. flange | G2 | 1-1/4 in. | Over 3/4 in. | 225°F |

The second line is the classic trap: half the joint is 1/2 in., but the 1 in. part sets the preheat because it is the thickest part at the joint.

> **What the exam asks:** Expect "What is the minimum preheat for joining X to Y?" Identify the group, take the thickest part, and read the row. Watch for thicknesses sitting exactly on a row boundary.

### Cold base metal

PS-1 5.4 adds a rule for cold weather: when the base metal is below **32°F**, it shall be heated to **at least 70°F, or to the table value if higher**, and kept there during welding.

- A36, 1/2 in. thick, at 20°F: the table gives 50°F, but 5.4 raises it to **70°F**.
- A572 Grade 50, 1 in. thick, at 25°F: the table gives 225°F, which is higher than 70°F, so **225°F** governs.

The words "if higher" mean you always take the larger of the two numbers.

### Where and when to measure

PS-1 5.2: temperature shall be measured on the base metal **3 in. from the joint**, or at a distance equal to the thickness if that is greater, **before the arc is started** (see Figure 10-1).

![Preheat measured on the base metal 3 in. back from each side of the joint](../images/diagrams/ch10-preheat-location.png)

*Figure 10-1. The reading points sit on the base metal 3 in. back from the joint, on both sides. Even at the 1-1/2 in. PS-1 maximum thickness, 3 in. is still the larger distance.*

Why away from the joint? The edge of the joint heats up first and cools first. A reading taken right at the groove can show the required temperature while the body of the plate is still cold. Measuring 3 in. back proves that the heat has soaked into the steel.

Because PS-1 covers material only up to 1-1/2 in. thick (PS-1 1.1), the thickness is never more than 3 in., so under PS-1 the distance is always **3 in.** The "or thickness, if greater" wording matters only in a specification that covers thicker steel.

For interpass temperature, measure at the same kind of location just before the welder strikes the arc for the next pass.

> **Bench tip:** When two parts of different thickness meet, check both sides of the joint. The thick side heats slowly and is usually the one that falls short.

### Maximum interpass

PS-1 5.3 sets the maximum interpass temperature at **500°F**. If the joint reads above 500°F, the welder waits until it cools to 500°F or less before starting the next pass. It is never quenched with water to speed things up.

Note that Exhibit B-6 (draft WPS-03) lists a maximum interpass of 600°F. That conflicts with PS-1 5.3 and is one of the planted errors in that draft.

> **What the exam asks:** Expect a short scenario: a temperature reading, a material and thickness, and the question "May welding start?" or "What must happen before the next pass?" Compare the reading with both the minimum (table or 70°F) and the maximum (500°F).

## Measuring Temperature

There are three common tools. Each works differently, and each can give a wrong answer if used carelessly.

### Temperature-indicating crayons

A temperature-indicating crayon (often called a temp stick) is made to **melt at a stated temperature**, printed on its label. It does not tell you the actual temperature; it tells you only whether the steel is **above or below** the crayon's rating.

How to read it:

- Stroke the crayon on the steel at the measuring point. If it leaves a **dry, chalky mark**, the steel is **below** the rating.
- If it leaves a **wet, melted smear**, the steel is **at or above** the rating.

Figure 10-2 shows both results side by side with a 150°F crayon.

![Two plates marked with a 150°F crayon: a dry chalky mark and a melted glossy smear](../images/diagrams/ch10-temp-crayon.png)

*Figure 10-2. Same crayon, two plates. The dry, chalky streaks mean the plate is still below 150°F; the glossy smear means it has reached at least 150°F.*

Which crayon to use depends on the question:

| Checking | Crayon rating | You want the mark to… |
|---|---|---|
| Minimum preheat 150°F | 150°F | Melt (steel is at least 150°F) |
| Maximum interpass 500°F | 500°F | Stay dry (steel is below 500°F) |

To check a range, use two crayons: one at the minimum (should melt) and one at the maximum (should not melt).

> **Bench tip:** Mark the base metal at the measuring point, not inside the groove. Crayon residue in the joint is a contaminant.

### Contact pyrometers

A contact pyrometer has a probe, usually a thermocouple, that touches the steel and gives a number on a dial or display.

- Clean the spot so the probe touches bare steel, not loose scale or slag.
- Hold the probe flat and firm, and **wait for the reading to stop changing** before you read it. A probe pulled away too soon reads low.
- Check the instrument's calibration date if the job requires calibrated tools.

### Infrared (IR) thermometers

An infrared thermometer reads the heat radiated from a surface without touching it. It is fast and safe to use on hot parts, but it has two catches:

1. **Emissivity.** Different surfaces give off different amounts of infrared at the same temperature. Bright, shiny, freshly ground steel gives off little and makes the thermometer **read low**. Dull, oxidized or scaled steel reads closer to true. Many IR thermometers let you set the emissivity; set it for the surface you are reading.
2. **Spot size.** The thermometer averages everything inside a circle that grows with distance. The **distance-to-spot ratio** (for example 12:1) tells you how big that circle is: at 24 in. away, a 12:1 instrument reads a spot 24 ÷ 12 = **2 in.** across. If the spot is bigger than the area you meant to read, cooler or hotter surroundings get averaged in.

IR thermometers also cannot read through smoke, glass or a welding lens.

> **What the exam asks:** Expect "Which crayon shows the steel has reached preheat?", "What does a melted mark mean?", or "Why might an IR thermometer read low on ground steel?" Remember: crayons say above or below; pyrometers need time to settle; IR depends on emissivity and spot size.

## Checking Amps and Volts at the Arc

### Current (amperage)

Welding current is measured with a **clamp-on (tong) ammeter** while the welder is welding. Figure 10-3 shows where both meters go.

![Clamp ammeter around one welding lead and voltmeter connected between holder and work near the arc](../images/diagrams/ch10-amp-volt-check.png)

*Figure 10-3. The clamp ammeter's jaws go around a single lead. The voltmeter leads go on the holder and on the work close to the arc, not at the machine terminals.*

- Clamp around **one** welding cable only: the electrode lead or the work lead. The same current flows in both. Clamping around both at once cancels the reading to near zero, because the currents flow in opposite directions.
- For DC welding, the meter must be able to read DC current (most use a Hall-effect sensor). An AC-only clamp meter will not read DC.
- Read during a steady arc, not at the strike. SMAW current wanders, so watch for several seconds and record a typical value.

### Voltage

Arc voltage is measured with a voltmeter **as close to the arc as practical**:

- SMAW: between the electrode holder and the workpiece near the joint.
- GMAW and FCAW: between the wire feeder or gun and the workpiece near the joint.

Why near the arc? The welding cables have resistance, and some voltage is lost along them. The meter on the front of the power source measures at its own terminals, so it reads **higher** than the true arc voltage, especially with long cables. And measure **while welding**: the open-circuit voltage with no arc is much higher than the arc voltage.

> **Bench tip:** Agree with the welder before you clip any leads on. Never put a meter in series with a welding cable, and stay clear of the arc and spatter.

> **What the exam asks:** Expect a question on how to clamp the ammeter or why the machine meter disagrees with your reading at the arc. The answers are "one cable" and "voltage drop in the cables."

## Measuring Travel Speed

**Travel speed** is how fast the arc moves along the joint, in inches per minute (in./min).

**Method:**

1. Mark two points on the joint a known distance apart with soapstone (for example, 6 in. or 12 in.).
2. Start a stopwatch as the arc passes the first mark; stop it as the arc passes the second.
3. Speed = **length ÷ time in minutes**. If the time is in seconds: speed = length × 60 ÷ seconds.

See Figure 10-4 for the first worked example below laid out on a weld.

![Weld with start and stop marks 10 in. apart and a stopwatch reading 2:00](../images/diagrams/ch10-travel-speed.png)

*Figure 10-4. Time only the stretch between the two soapstone marks. Here 10 in. took 2:00 on the stopwatch, so the travel speed is 5.0 in./min.*

**Worked examples:**

- 10 in. in 2 minutes: 10 ÷ 2 = **5.0 in./min**.
- 12 in. in 90 seconds: 12 × 60 ÷ 90 = **8.0 in./min**.
- 12 in. in 2 min 24 s = 144 s: 12 × 60 ÷ 144 = **5.0 in./min**.

Two points that catch people:

- **Convert seconds properly.** 2 min 24 s is 2.4 minutes (144 ÷ 60), not 2.24 minutes.
- **Measure along the weld axis.** When a welder weaves, the electrode travels much farther side to side, but travel speed is measured along the length of the joint only.

> **What the exam asks:** Expect a length and a time, sometimes in minutes and seconds, and a question on the travel speed or on whether it is within the WPS range.

## Heat Input

### The formula

Heat input is the amount of arc energy delivered per inch of weld. PS-1 10.4 gives:

**Heat input (kJ/in.) = (volts × amps × 60) ÷ (travel speed in in./min × 1,000)**

What each part does:

- **volts × amps** = arc power in watts (joules per second).
- **× 60** turns "per second" into "per minute," to match a speed measured in inches per minute.
- **÷ travel speed** spreads that energy over the inches welded each minute.
- **÷ 1,000** turns joules into kilojoules.

Because travel speed is on the bottom, **slower travel means higher heat input**. Double the speed and the heat input halves; halve the speed and it doubles. Higher amps or volts raise it in direct proportion.

Figure 10-5 runs the formula on its own example: the fill-pass settings recorded on PQR-01 (Exhibit B-2), which are not the numbers used in the worked examples below.

![Heat input formula worked with 24 V, 125 A and 5 in./min to give 36.0 kJ/in.](../images/diagrams/ch10-heat-input.png)

*Figure 10-5. Plug in volts, amps and travel speed, multiply out the top line, then divide. The PQR-01 fill values of 24 V, 125 A and 5 in./min give 36.0 kJ/in., under the 45 kJ/in. WPS-01 limit.*

### Worked example 1 — WPS-01 fill pass, within limits

A welder on WPS-01 (Exhibit B-1) is running a fill pass with 1/8 in. E7018. You read 130 A and 24 V, and time 12 in. of weld in 2 min 24 s.

1. Travel speed: 12 × 60 ÷ 144 = 5.0 in./min.
2. Heat input: (24 × 130 × 60) ÷ (5.0 × 1,000) = 187,200 ÷ 5,000 = **37.4 kJ/in.**
3. Compare with WPS-01, fill and cap: amps 110–150 (130, inside), volts 22–26 (24, inside), travel 4–8 in./min (5.0, inside), maximum heat input 45 kJ/in. (37.4, not more). **Acceptable** under PS-1 10.3.

### Worked example 2 — WPS-02, within limits

A welder on WPS-02 (Exhibit B-3) runs at 230 A and 26 V and covers 9 in. in 45 s.

1. Travel speed: 9 × 60 ÷ 45 = 12.0 in./min.
2. Heat input: (26 × 230 × 60) ÷ (12.0 × 1,000) = 358,800 ÷ 12,000 = **29.9 kJ/in.**
3. Compare: amps 180–250 (inside), volts 24–28 (inside), travel 10–16 (inside), maximum 40 kJ/in. (29.9, not more). **Acceptable.**

### Worked example 3 — every setting in range, heat input over

A welder on WPS-01 fill passes runs 145 A, 25 V, at 4.5 in./min.

1. Amps 145 (110–150, inside). Volts 25 (22–26, inside). Travel 4.5 (4–8, inside).
2. Heat input: (25 × 145 × 60) ÷ (4.5 × 1,000) = 217,500 ÷ 4,500 = **48.3 kJ/in.**
3. WPS-01 maximum is 45 kJ/in. 48.3 is more. **Not acceptable** (PS-1 10.3).

This is the lesson of the chapter: checking each number against its own range is not enough. High amps, high volts and slow travel can each be in range and still combine to exceed the heat input limit. The welder must travel faster or turn the current down.

### Worked example 4 — exactly on the limit

A WPS-01 root pass: 105 A, 25 V, 3.5 in./min.

Heat input = (25 × 105 × 60) ÷ (3.5 × 1,000) = 157,500 ÷ 3,500 = **45.0 kJ/in.** PS-1 10.3 says "not more than the WPS maximum." 45.0 is not more than 45, so it is **acceptable**, as are amps 105 (80–110), volts 25 (21–25) and travel 3.5 (3–6).

### Worked example 5 — the slowest allowed travel speed

A welder on WPS-02 wants to run 240 A and 27 V. What is the slowest travel speed that keeps the heat input at or below 40 kJ/in.?

Rearrange the formula: speed = (volts × amps × 60) ÷ (heat input × 1,000).

Speed = (27 × 240 × 60) ÷ (40 × 1,000) = 388,800 ÷ 40,000 = **9.72 in./min**.

But WPS-02 also requires 10–16 in./min, so the welder must travel at **10 in./min or faster** anyway. Always check both limits; the stricter one governs.

> **Bench tip:** Write the formula the same way every time and multiply the top line out fully before dividing. Most heat input mistakes on the exam come from dropping the 60 or the 1,000.

> **What the exam asks:** Expect two or three heat input problems: compute the value, then compare with the WPS maximum. Some will have every setting in range and the heat input over, to see whether you did the arithmetic.

## Checking Production Values Against the WPS

PS-1 10.3 lists what the inspector checks in production:

| Variable | Allowed range |
|---|---|
| Current (amperage) | within the WPS range |
| Arc voltage | within the WPS range |
| Travel speed | within the WPS range |
| Heat input | not more than the WPS maximum |

**Method:**

1. Identify the WPS for the weld (from the drawing, weld map or traveler).
2. Identify the **pass**. WPS-01 has separate ranges for the root and for fill and cap. Use the right row.
3. Measure amps, volts and travel speed.
4. Compare each with its range.
5. Compute heat input and compare with the maximum.
6. Record the values. If all are acceptable, welding continues.

**The wrong-row trap.** A welder running the WPS-01 **root** pass at 115 A is outside the root range (80–110 A), even though 115 A is inside the fill range (110–150 A). Always read the row for the pass being welded.

**Values outside the range, even "better" ones.** A welder on WPS-02 traveling at 18 in./min produces a lower heat input, which may sound harmless, but 18 is outside 10–16 in./min. Too-fast travel can cause incomplete fusion and a small, peaked bead. Outside the WPS range is outside, whichever way it goes.

PS-1 10.3 does not list a minimum heat input. Low heat input is controlled indirectly, through the minimum amps, volts and the maximum travel speed.

> **What the exam asks:** Expect a table of measured values and a question such as "Which value does not comply with WPS-02?" Check every line, including the computed heat input.

## When a Value Is Out of Range

Finding the problem is only half the job. What you do next must be calm, correct and written down.

1. **Confirm it.** Re-measure. A clamp meter on the wrong cable, a crayon on shiny steel or a stopwatch started late can all give a false reading.
2. **Stop the work at a safe point.** Ask the welder to stop before the next pass. Do not reach into the arc, and do not adjust the machine yourself; settings are the welder's and supervisor's job.
3. **Notify** the welding supervisor.
4. **Record** the facts as PS-1 11.1 requires: weld identification, date, WPS, welder identification, and for any reject, the PS-1 clause and the **measured value** (for example, "Heat input 48.3 kJ/in., WPS-01 max. 45 kJ/in., PS-1 10.3").
5. **Report the weld.** Every production weld must be made to a WPS (PS-1 10.1). Weld metal deposited outside the WPS is nonconforming; mark it and list it on a nonconformance report (PS-1 11.2) so the engineer can decide what happens to it (accept as is, test, or cut out and reweld).
6. **Recheck** after the correction. Repaired welds are re-inspected to the same criteria (PS-1 11.3).

Temperature problems follow the same pattern:

- **Below minimum preheat before the arc starts:** welding does not start until the steel is heated and the reading at 3 in. is correct.
- **Above 500°F between passes:** the welder waits until the joint cools to 500°F or less.
- **Welding found under way without preheat:** stop, preheat, and report the passes already made.

> **What the exam asks:** Expect "What should the inspector do FIRST?" or "What should be recorded?" Confirming the measurement and stopping further work come before paperwork; the record must include the measured value and the clause.

## Practice Questions

**10-1.** Per PS-1 5.1, what is the minimum preheat for a groove weld joining two A36 plates, each 1 in. thick?

A. 50°F
B. 150°F
C. 225°F
D. 70°F

**10-2.** Per PS-1 5.1, what is the minimum preheat for an A992 flange 1-1/4 in. thick?

A. 50°F
B. 150°F
C. 70°F
D. 225°F

**10-3.** Per PS-1 5.1, what is the minimum preheat for A572 Grade 50 plate, 1/2 in. thick, at a shop temperature of 60°F?

A. 50°F
B. 70°F
C. 150°F
D. 225°F

**10-4.** A 1/2 in. A36 plate is welded to a 1 in. A36 plate. Per PS-1 5.1, what is the minimum preheat?

A. 50°F, based on the thinner part
B. 100°F, the average of the two rows
C. 150°F, based on the thickest part at the joint
D. 225°F, because the plates differ in thickness

**10-5.** Per PS-1 5.1, what is the minimum preheat for A36 plate exactly 3/4 in. thick, base metal at 55°F?

A. 50°F
B. 70°F
C. 150°F
D. 225°F

**10-6.** Per PS-1 5.2, where is preheat temperature measured on a 1 in. thick plate?

A. In the groove, at the root
B. 3 in. from the joint, on the base metal
C. 1 in. from the joint, on the base metal
D. On the back side of the plate directly under the joint

**10-7.** Per PS-1 5.2, when must the preheat temperature be measured?

A. After the root pass
B. When the weld is complete
C. Only when the shop is below 32°F
D. Before the arc is started

**10-8.** A36 plate 1/2 in. thick is at 20°F. Per PS-1, what is the minimum temperature it must be heated to before welding?

A. 32°F
B. 50°F
C. 70°F
D. 150°F

**10-9.** A572 Grade 50 plate 1 in. thick is at 25°F. Per PS-1, what is the minimum preheat?

A. 70°F
B. 225°F
C. 150°F
D. 295°F

**10-10.** Per PS-1 5.3, what is the maximum interpass temperature?

A. 400°F
B. 450°F
C. 600°F
D. 500°F

**10-11.** Before the third pass on a WPS-01 joint, the interpass reading is 520°F. What is required?

A. Wait until the joint cools to 500°F or less before the next pass
B. Cool the joint with a wet rag, then continue
C. Continue; 520°F is within 5% of the limit
D. Reject the weld and cut it out

**10-12.** Using Exhibit B-6 (draft WPS-03), which value conflicts with PS-1 5.3?

A. 50°F minimum preheat
B. 600°F maximum interpass
C. 110–150 A
D. 4–8 in./min

**10-13.** The inspector strokes a 150°F temperature-indicating crayon on the base metal at the measuring point, and it leaves a wet, melted smear. What does this show?

A. The steel is below 150°F
B. The steel is exactly 150°F
C. The steel is at or above 150°F
D. The crayon is defective

**10-14.** To confirm the joint is below the PS-1 maximum interpass temperature before the next pass, which crayon should be used and what result is wanted?

A. A 500°F crayon; the mark should melt
B. A 150°F crayon; the mark should stay dry
C. A 500°F crayon; the mark should stay dry
D. A 600°F crayon; the mark should melt

**10-15.** Where should temperature-indicating crayon marks be placed when checking preheat?

A. Inside the groove, on the fusion faces
B. On the root of the previous pass
C. On the electrode stub
D. On the base metal at the measuring distance, outside the groove

**10-16.** An IR thermometer is used on freshly ground, shiny steel without adjusting its settings. What is the most likely result?

A. It reads higher than the true temperature
B. It reads lower than the true temperature
C. It reads correctly; IR is not affected by the surface
D. It cannot read steel at all

**10-17.** An IR thermometer has a 12:1 distance-to-spot ratio and is held 24 in. from the part. How wide is the area it reads?

A. 1/2 in.
B. 1 in.
C. 2 in.
D. 12 in.

**10-18.** What is the most important technique point when reading a contact pyrometer?

A. Hold the probe on clean steel until the reading stops changing
B. Touch the probe for one second only
C. Read it in the groove at the root
D. Hold the probe 1 in. above the surface

**10-19.** A clamp-on ammeter is closed over the electrode lead and the work lead at the same time. What reading should the inspector expect?

A. Twice the welding current
B. The true welding current
C. Close to zero
D. The open-circuit voltage

**10-20.** The voltmeter on the power source reads 27 V, but the inspector measures 24 V between the electrode holder and the workpiece while welding. What is the most likely reason?

A. The inspector's meter is reading AC
B. The power source meter is broken
C. The arc is unstable
D. Voltage is lost in the welding cables

**10-21.** A welder covers 10 in. of weld in 2 minutes. What is the travel speed?

A. 5.0 in./min
B. 20 in./min
C. 2.0 in./min
D. 12 in./min

**10-22.** A welder covers 12 in. in 90 seconds. What is the travel speed?

A. 7.5 in./min
B. 13.3 in./min
C. 10.8 in./min
D. 8.0 in./min

**10-23.** A welder on WPS-02 (Exhibit B-3) covers 15 in. in 75 seconds. Is the travel speed within the WPS range?

A. No; it is 5 in./min, below the range
B. Yes; it is 12 in./min, inside 10–16 in./min
C. No; it is 20 in./min, above the range
D. Yes; it is 15 in./min

**10-24.** A welder on WPS-01 makes a fill pass at 125 A, 24 V and 5.0 in./min. Per PS-1 10.4, what is the heat input?

A. 3.6 kJ/in.
B. 30.0 kJ/in.
C. 36.0 kJ/in.
D. 360 kJ/in.

**10-25.** A welder on WPS-02 (Exhibit B-3) runs at 230 A, 26 V and 12 in./min. What is the heat input, and does it comply?

A. 29.9 kJ/in.; complies
B. 29.9 kJ/in.; does not comply
C. 49.8 kJ/in.; does not comply
D. 35.9 kJ/in.; complies

**10-26.** A welder on a WPS-01 fill pass runs 145 A, 25 V, 4.5 in./min. Which statement is correct?

A. All values comply; each is within its range
B. The amperage is outside the WPS range
C. The travel speed is outside the WPS range
D. The heat input is 48.3 kJ/in., which exceeds the 45 kJ/in. maximum

**10-27.** A welder on WPS-02 (Exhibit B-3) runs 250 A, 28 V, 10 in./min. Which statement is correct?

A. Complies; every value is at the edge of its range
B. Does not comply; heat input is 42.0 kJ/in., over the 40 kJ/in. maximum
C. Does not comply; the voltage is outside the range
D. Complies; heat input is 4.2 kJ/in.

**10-28.** A welder on a WPS-01 root pass with 3/32 in. E7018 is measured at 115 A, 23 V, 5 in./min. Which statement is correct?

A. The amperage is outside the root-pass range of 80–110 A
B. All values comply, because 115 A is inside 110–150 A
C. The voltage is outside the range
D. The heat input exceeds 45 kJ/in.

**10-29.** A welder on WPS-02 (Exhibit B-3) is traveling at 18 in./min with amps and volts in range. Which statement is correct?

A. Acceptable, because the heat input is lower than at 10 in./min
B. Acceptable, because PS-1 10.3 sets no limit on speed
C. Not acceptable, because the travel speed is outside 10–16 in./min
D. Not acceptable, because heat input must be at least 40 kJ/in.

**10-30.** A WPS-01 root pass is measured at 105 A, 25 V and 3.5 in./min. Which statement is correct?

A. Heat input is 45.0 kJ/in.; not acceptable because it reaches the maximum
B. Heat input is 45.0 kJ/in.; acceptable because it is not more than the maximum
C. Heat input is 4.5 kJ/in.; acceptable
D. The voltage is outside the root range

**10-31.** A welder on WPS-01 fill passes runs 140 A and 24 V. To keep heat input at or below 45 kJ/in., what is the slowest travel speed that may be used (to the nearest tenth)?

A. 3.7 in./min
B. 4.0 in./min
C. 4.5 in./min
D. 5.6 in./min

**10-32.** If a welder halves the travel speed while keeping the same amps and volts, the heat input will:

A. Halve
B. Stay the same
C. Rise by 50%
D. Double

**10-33.** Which variable is NOT listed in the PS-1 10.3 production tolerance table?

A. Shielding gas flow rate
B. Arc voltage
C. Travel speed
D. Heat input

**10-34.** An inspector's ammeter reading on a WPS-02 weld shows 265 A. What should the inspector do FIRST?

A. Turn the machine down to 240 A
B. Re-measure to confirm the reading
C. Cut out the weld
D. Revise WPS-02 to 180–270 A

**10-35.** A reject for heat input is being written up. Per PS-1 11.1, which item must the record include?

A. The welder's years of experience
B. The machine serial number
C. The power source's meter reading only
D. The PS-1 clause and the measured value
