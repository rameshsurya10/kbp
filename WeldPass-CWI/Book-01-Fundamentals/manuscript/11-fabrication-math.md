<!-- drafting-notes
Ch 11: Fabrication math & measurement. 100% original worked math — zero code-text risk.
All arithmetic is general-purpose (unit conversion, geometry, percentages, fillet geometry).
The fillet throat = 0.707 x leg relationship is pure right-triangle geometry (for an equal-leg
fillet), NOT a quoted code value, so it is stated plainly. The 0.707 = sin45 = 1/sqrt(2).
No AWS table, clause, or figure reproduced. Worked examples shown step by step per the brief.
Comment stripped at build.
-->

\newpage

# Chapter 11 · Fabrication Math and Measurement

Part A will put numbers in front of you, and there is no calculator-and-formula sheet riding to the rescue — it is recall and clean arithmetic, done in your head or on scratch paper. The good news is that the math is honest. There are no tricks here, only a handful of conversions, a few geometry formulas, and one weld-specific relationship you must own cold. This chapter teaches each one and then **works it out step by step**, the way you should on exam day.

## 11.1 Fractions, decimals, and reading a scale

**what it is.** Shop measurements live in **fractions of an inch** — halves, quarters, eighths, sixteenths, sometimes thirty-seconds. To calculate with them you often convert to a **decimal**. Converting is just division: the top number divided by the bottom number.

- 1/2 = 1 ÷ 2 = **0.5**
- 3/8 = 3 ÷ 8 = **0.375**
- 5/16 = 5 ÷ 16 = **0.3125**
- 1/16 = 1 ÷ 16 = **0.0625**

To go the other way — decimal back to a fraction — multiply by the denominator you want. Example: 0.25 inch in sixteenths is 0.25 × 16 = 4, so 0.25 = **4/16 = 1/4**.

**worked example.** A plate is marked 7/16 inch thick. What is that as a decimal?
7 ÷ 16 = **0.4375 inch**. (Tip: each 1/16 is 0.0625, so 7 sixteenths is 7 × 0.0625 = 0.4375 — same answer, useful as a check.)

**why it matters.** Acceptance limits, weld sizes, and gauge readings are quoted in both forms. If you can't move between 3/8 and 0.375 in one second, every measurement problem on the exam slows you down.

**on the test.** Expect a fraction-to-decimal conversion, or a "which is larger" comparison like 7/16 vs 0.450. Convert both to decimals and compare: 7/16 = 0.4375, which is **smaller** than 0.450.

**memory hook.** **Top over bottom, just divide** — the fraction bar *is* a division sign.

**reading a scale.** A standard inch on a steel rule is divided in half, then half again, building 1/2, 1/4, 1/8, 1/16. The **longest tick** past the inch mark is the 1/2; the next-longest are the 1/4 marks; shorter ticks are 1/8; the shortest are 1/16. To read a point, count the smallest divisions from the last whole inch. If the smallest divisions are sixteenths and your mark sits on the 11th tick past the 2-inch line, you are at **2 and 11/16 inches**.

## 11.2 Inch–millimeter conversion

**what it is.** Inches and millimeters measure the same thing in different units. The anchor fact is that **one inch equals 25.4 millimeters, exactly** — this is a defined value, not a rounding.

- Inches **to** millimeters: multiply by 25.4.
- Millimeters **to** inches: divide by 25.4.

**worked example (in → mm).** A 3/8-inch fillet in millimeters:
3/8 = 0.375 inch. 0.375 × 25.4 = **9.525 mm** (about 9.5 mm).

**worked example (mm → in).** A drawing calls for a 10 mm plate. In inches:
10 ÷ 25.4 = **0.3937 inch**, which is just under 0.4 inch — close to 13/32 (0.40625) or a hair over 3/8.

**why it matters.** Drawings and material certs cross borders. A weld size given in millimeters has to be checked with a gauge marked in inches, and vice versa. Getting the factor backwards turns a good weld into a "reject" on paper.

**on the test.** The classic trap is multiplying when you should divide. Keep the direction straight: **the millimeter number is always the bigger number** for the same length, because a millimeter is smaller than an inch. If your "converted" answer in millimeters is smaller than the inch value, you divided when you should have multiplied.

**memory hook.** **One inch, two-five-point-four** (25.4) — and **mm is the bigger number**.

## 11.3 Temperature: Fahrenheit and Celsius

**what it is.** Preheat, interpass, and post-weld heat numbers may appear in either scale. Two formulas convert them:

- Fahrenheit **to** Celsius: **C = (F − 32) ÷ 1.8**
- Celsius **to** Fahrenheit: **F = (C × 1.8) + 32**

(The 1.8 is the same as 9/5. Subtract or add the 32 to line up the freezing points, since water freezes at 32 °F and 0 °C.)

**worked example (F → C).** A procedure calls for 300 °F preheat. In Celsius:
300 − 32 = 268; 268 ÷ 1.8 = **148.9 °C** (about 149 °C).

**worked example (C → F).** An interpass limit of 200 °C in Fahrenheit:
200 × 1.8 = 360; 360 + 32 = **392 °F**.

**why it matters.** Preheat and interpass control protect steel from cracking. If you misread the scale, you could pass a joint that was actually run too cold or too hot.

**on the test.** Watch the **order of operations**: for F→C you subtract 32 *first*, then divide. For C→F you multiply *first*, then add 32. The two scales cross at **−40°**, where −40 °F = −40 °C — a handy sanity-check anchor.

**memory hook.** **Going to Celsius, minus 32 first; going to Fahrenheit, times before plus.**

## 11.4 Perimeter, area, and volume

**what it is.** Three geometry ideas cover most fabrication math.

- **Perimeter** is the distance around a shape (add up the sides). A rectangle's perimeter is **2 × (length + width)**. A circle's perimeter is its **circumference = π × diameter** (use π ≈ 3.1416).
- **Area** is the surface a shape covers, in *square* units. A rectangle is **length × width**. A triangle is **½ × base × height**. A circle is **π × radius²** (radius is half the diameter).
- **Volume** is the space a solid fills, in *cubic* units. A box is **length × width × height**. A cylinder is **area of the circle × length** = π × radius² × length.

**worked example (area).** A rectangular plate is 24 inches by 8 inches. Its area:
24 × 8 = **192 square inches**.

**worked example (circumference).** A pipe has a 6-inch outside diameter. The distance around it:
π × 6 = 3.1416 × 6 = **18.85 inches** — useful for estimating the length of a weld that runs all the way around the pipe.

**worked example (volume).** A solid steel bar 2 in × 2 in × 36 in:
2 × 2 × 36 = **144 cubic inches**.

**why it matters.** You estimate weld length around a pipe, paint or coating coverage by area, and material weight by volume. Weight follows from volume: multiply cubic inches of steel by its density to get pounds.

**on the test.** Mind your **units**: area answers end in *square* units, volume in *cubic* units. A frequent error is using diameter where the formula wants radius — for area and volume of a circle or cylinder, **always halve the diameter first**.

**memory hook.** **Around is plain, surface is squared, solid is cubed.**

## 11.5 Fillet weld leg and throat

**what it is.** A **fillet weld** fills the corner of a joint and, in cross-section, looks like a right triangle. The two sides along the base metal are the **legs**. The **theoretical throat** is the shortest straight line from the root (the inside corner) to the face of that triangle — the weld's true load-carrying thickness.

For an **equal-leg** fillet, the throat and the leg are tied together by simple right-triangle geometry. The throat is the leg multiplied by **0.707** (that number is 1 divided by the square root of 2, the same as the sine of 45°).

- **throat ≈ 0.707 × leg**
- turned around: **leg ≈ throat ÷ 0.707 ≈ 1.414 × throat**

**worked example.** An equal-leg fillet has a 1/2-inch leg. Its theoretical throat:
0.707 × 0.5 = **0.354 inch** (about 0.35 in, or just over 11/32).

**worked example (reverse).** A design needs a 0.25-inch throat. The required leg:
0.25 ÷ 0.707 = **0.354 inch**, round up to the next standard size (3/8 = 0.375) to be safe.

**why it matters.** Fillet weld size is specified by **leg**, but strength depends on **throat**. An inspector who knows the 0.707 link can sanity-check whether a measured leg gives enough throat. (For an *unequal-leg* fillet the throat is found from the actual triangle, not the 0.707 shortcut — that shortcut is only for equal legs.)

**on the test.** The number to remember is **0.707** for an equal-leg fillet, and that it converts **leg to throat** (throat is the *smaller* number). If a question gives the leg and asks for the throat, multiply by 0.707; if it gives the throat and asks for the leg, divide.

**memory hook.** **Throat is point-seven-oh-seven of the leg** — the throat is always the smaller of the two.

## 11.6 Percentages and ratios

**what it is.** A **percentage** is a part out of 100. To find a percent of a number, turn the percent into a decimal (divide by 100) and multiply. To find what percent one number is of another, **divide the part by the whole** and multiply by 100.

A **ratio** compares two quantities, like a 75/25 shielding-gas blend or a 3:1 reduction. Ratios scale: if a mix is 3 parts to 1 part, then 4 total parts contain 3/4 of the first and 1/4 of the second.

**worked example (percent of).** A test plate of 80 welds, and 5% are rejected. How many?
5% = 0.05; 0.05 × 80 = **4 welds rejected**.

**worked example (what percent).** Of 250 radiographs, 10 show a rejectable flaw. The reject rate:
10 ÷ 250 = 0.04; × 100 = **4%**.

**worked example (ratio).** A 75/25 argon–CO₂ blend in a 200-cubic-foot total: argon is 75% = 150 cubic feet, CO₂ is 25% = 50 cubic feet.

**why it matters.** Reject rates, weld coverage, gas blends, and pass/fail statistics are all percentages and ratios. Inspectors report them and must read them correctly.

**on the test.** Keep "**percent of**" (multiply) separate from "**what percent**" (divide, then × 100). And remember a percentage point is not the raw count — 5% of 80 is 4 welds, not 5.

**memory hook.** **"Of" means multiply; "what percent" means divide.**

\newpage

## Chapter 11 Drill

**Q1.** What is 3/8 expressed as a decimal?
A. 0.375
B. 0.325
C. 0.38
D. 0.625

**Q2.** Which fraction equals 0.5 inch?
A. 1/2
B. 1/4
C. 3/8
D. 5/8

**Q3.** One inch equals how many millimeters?
A. 2.54 mm
B. 12.7 mm
C. 25.4 mm
D. 39.4 mm

**Q4.** Convert 1/2 inch to millimeters.
A. 6.35 mm
B. 12.7 mm
C. 9.525 mm
D. 25.4 mm

**Q5.** A drawing specifies a 10 mm plate. What is that in inches (approximately)?
A. 0.254 in
B. 0.500 in
C. 0.394 in
D. 2.54 in

**Q6.** To convert millimeters to inches, you should:
A. Multiply by 25.4
B. Multiply by 1.8
C. Divide by 25.4
D. Subtract 32

**Q7.** Convert 300 °F to Celsius.
A. 148.9 °C
B. 132.4 °C
C. 168.9 °C
D. 540 °C

**Q8.** Convert 150 °C to Fahrenheit.
A. 270 °F
B. 302 °F
C. 332 °F
D. 662 °F

**Q9.** When converting Fahrenheit to Celsius, what do you do first?
A. Subtract 32
B. Multiply by 1.8
C. Add 32
D. Divide by 25.4

**Q10.** At what temperature do the Fahrenheit and Celsius scales read the same number?
A. 0°
B. −40°
C. 32°
D. 100°

**Q11.** A rectangular plate measures 12 in by 6 in. What is its area?
A. 18 square inches
B. 36 square inches
C. 144 square inches
D. 72 square inches

**Q12.** What is the perimeter of a rectangle 10 in long and 4 in wide?
A. 14 in
B. 40 in
C. 56 in
D. 28 in

**Q13.** The circumference of a circle is found by:
A. π × radius²
B. ½ × base × height
C. length × width
D. π × diameter

**Q14.** A pipe has a 4-inch outside diameter. About how long is a weld that runs once around it?
A. 6.28 in
B. 16.0 in
C. 25.1 in
D. 12.57 in

**Q15.** What is the area of a circle with a 10-inch diameter? (Use π ≈ 3.14)
A. 31.4 square inches
B. 100 square inches
C. 78.5 square inches
D. 314 square inches

**Q16.** What is the volume of a box 3 in × 4 in × 5 in?
A. 12 cubic inches
B. 60 cubic inches
C. 27 cubic inches
D. 120 cubic inches

**Q17.** For an equal-leg fillet weld, the theoretical throat is approximately what fraction of the leg?
A. 0.5 × leg
B. 0.707 × leg
C. 1.0 × leg
D. 1.414 × leg

**Q18.** An equal-leg fillet weld has a 1/2-inch leg. What is its approximate theoretical throat?
A. 0.354 in
B. 0.25 in
C. 0.5 in
D. 0.707 in

**Q19.** In a fillet weld, the throat dimension primarily represents:
A. The weld's effective load-carrying thickness
B. The total width across the weld face
C. The length of the weld
D. The reinforcement height only

**Q20.** A leg of 0.375 in on an equal-leg fillet gives a throat of about:
A. 0.18 in
B. 0.27 in
C. 0.375 in
D. 0.53 in

**Q21.** Out of 80 welds, 5% are rejected. How many welds is that?
A. 2
B. 5
C. 8
D. 4

**Q22.** Of 250 radiographs, 10 are rejectable. What is the reject rate?
A. 0.4%
B. 2.5%
C. 25%
D. 4%

**Q23.** A 75/25 argon–CO₂ blend fills a 200-cubic-foot total. How much is CO₂?
A. 50 cu ft
B. 25 cu ft
C. 75 cu ft
D. 150 cu ft

**Q24.** Which value is larger, 7/16 inch or 0.450 inch?
A. 7/16 inch
B. They are equal
C. 0.450 inch
D. Cannot be compared

**Q25.** A steel rule's smallest divisions are sixteenths. A mark sits on the 5th small tick past the 3-inch line. What is the reading?
A. 3 and 5/8 in
B. 3 and 1/16 in
C. 3 and 5/16 in
D. 5 and 3/16 in

\newpage

### Chapter 11 — Answer Key

**Q1: A** — 3 ÷ 8 = 0.375.
**Q2: A** — 1 ÷ 2 = 0.5 inch.
**Q3: C** — One inch equals exactly 25.4 mm.
**Q4: B** — 0.5 × 25.4 = 12.7 mm.
**Q5: C** — 10 ÷ 25.4 = 0.394 inch.
**Q6: C** — Millimeters to inches: divide by 25.4 (a millimeter is smaller than an inch).
**Q7: A** — (300 − 32) ÷ 1.8 = 268 ÷ 1.8 = 148.9 °C.
**Q8: B** — (150 × 1.8) + 32 = 270 + 32 = 302 °F.
**Q9: A** — Subtract 32 first, then divide by 1.8.
**Q10: B** — The scales cross at −40°, where −40 °F = −40 °C.
**Q11: D** — Area = length × width = 12 × 6 = 72 square inches.
**Q12: D** — Perimeter = 2 × (10 + 4) = 28 in.
**Q13: D** — Circumference = π × diameter.
**Q14: D** — π × 4 = 3.1416 × 4 = 12.57 in.
**Q15: C** — Radius = 5; area = π × 5² = 3.14 × 25 = 78.5 square inches.
**Q16: B** — Volume = 3 × 4 × 5 = 60 cubic inches.
**Q17: B** — For equal legs, throat ≈ 0.707 × leg (0.707 = sine of 45°).
**Q18: A** — 0.707 × 0.5 = 0.354 in.
**Q19: A** — The throat is the weld's effective load-carrying thickness.
**Q20: B** — 0.707 × 0.375 = 0.265 ≈ 0.27 in.
**Q21: D** — 0.05 × 80 = 4 welds.
**Q22: D** — 10 ÷ 250 = 0.04 = 4%.
**Q23: A** — 25% of 200 = 0.25 × 200 = 50 cu ft.
**Q24: C** — 7/16 = 0.4375, which is smaller than 0.450, so 0.450 is larger.
**Q25: C** — Five sixteenths past the 3-inch line reads 3 and 5/16 in.

\newpage
