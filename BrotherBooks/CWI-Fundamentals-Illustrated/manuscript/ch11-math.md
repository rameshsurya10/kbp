# Chapter 11 — Fabrication Math and Conversions

A welding inspector does arithmetic all day without calling it math. You turn a gauge reading into a decimal, check a metric drawing against an inch tape, work out whether a fillet is big enough, and estimate how much filler metal a joint will eat. None of it is hard, but a single slip, such as a missed divide-by-4 or a forgotten +32, gives a wrong answer that looks perfectly reasonable.

This chapter walks through the handful of calculations the Fundamentals exam expects, one tool at a time. Every example is worked in full so you can follow each step, and the habits taught here (estimate first, keep units attached, round last) will catch most errors before they reach your report.

![A calculator, tape measure, pencil and shop drawing on a steel bench](../images/photos/ph11-math.png)

*Figure 11-1. The inspector's math kit is simple: a drawing, a tape, a pencil and a basic calculator. Most exam calculations need nothing more than a calculator with square, square-root and trig keys.*

## Fractions and Decimals of an Inch

### Why Both Systems Show Up

Shop tapes and fillet gauges in the United States are marked in fractions: halves, quarters, eighths, sixteenths, sometimes thirty-seconds. Drawings, specifications and calculator results usually come in decimals. An inspector has to move between the two quickly and without error.

To turn any fraction into a decimal, divide the top number (numerator) by the bottom number (denominator). Three-eighths is 3 ÷ 8 = 0.375. That is the whole method.

### Sixteenths Worth Memorizing

Most fillet sizes, plate thicknesses and root openings are whole sixteenths of an inch. Knowing these values by heart saves time and stops keying errors.

| Fraction | Decimal (in.) | Approx. mm |
|---|---|---|
| 1/16 | 0.0625 | 1.6 |
| 1/8 (2/16) | 0.125 | 3.2 |
| 3/16 | 0.1875 | 4.8 |
| 1/4 (4/16) | 0.25 | 6.4 |
| 5/16 | 0.3125 | 7.9 |
| 3/8 (6/16) | 0.375 | 9.5 |
| 7/16 | 0.4375 | 11.1 |
| 1/2 (8/16) | 0.5 | 12.7 |
| 5/8 | 0.625 | 15.9 |
| 3/4 | 0.75 | 19.1 |
| 1 | 1.0 | 25.4 |

Notice the pattern. Each sixteenth adds 0.0625 in. If you remember that 1/16 = 0.0625, you can build any other value: 5/16 is 5 × 0.0625 = 0.3125.

### Going From a Decimal Back to a Fraction

Sometimes the calculator gives 0.44 in. and you want the nearest sixteenth to compare with a gauge. Multiply the decimal by 16 and round to a whole number.

*Worked example.* 0.44 × 16 = 7.04, which rounds to 7. The nearest sixteenth is 7/16 in.

The same trick works for eighths (multiply by 8) or thirty-seconds (multiply by 32).

### Adding Fractions

To add fractions, give them the same bottom number first. A 3/8 in. plate plus a 1/16 in. shim is 6/16 + 1/16 = 7/16 in. If the arithmetic feels clumsy, convert both to decimals (0.375 + 0.0625 = 0.4375) and convert back; you get the same 7/16.

### Fractions to Millimeters

Convert the fraction to a decimal, then multiply by 25.4.

*Worked example.* 3/16 in. = 0.1875 in. Then 0.1875 × 25.4 = 4.7625 mm, which you would report as about 4.8 mm.

> **What the exam asks:** Expect to convert a fraction such as 5/16 or 3/8 into a decimal or into millimeters, or to name the nearest sixteenth for a decimal. Knowing that 1/16 = 0.0625 lets you check any of these in your head.

## Unit Conversions

### The One-Line Method

Every conversion in this book uses the same idea: multiply by a factor that equals one. Because 1 in. is exactly 25.4 mm, the fraction (25.4 mm / 1 in.) has a value of one, and multiplying by it changes the units without changing the real length. Write the units next to every number and let them cancel. If the units you want are not left standing at the end, you used the factor upside down.

Figure 11-2 collects the factors you will need. Keep in mind which ones are exact (1 in. = 25.4 mm, 1 ft = 12 in.) and which are rounded (the rest).

![Table of conversion factors for length, temperature, stress, force, mass, energy and area](../images/diagrams/ch11-conversions.png)

*Figure 11-2. The conversion factors used in this chapter. The middle column goes from US customary units toward metric; the right column gives the reverse or a related formula. Note the circle-area formula in the bottom row.*

### The Bigger-or-Smaller Check

Before you press the equals key, ask a simple question: should the number get bigger or smaller?

- A millimeter is much smaller than an inch, so a length in millimeters is a **bigger number** than the same length in inches (about 25 times bigger).
- A meter is a bit longer than a yard, so a length in meters is a **smaller number** than the same length in feet (about one-third).
- A megapascal is a smaller unit than a ksi, so a stress in MPa is a **bigger number** (almost 7 times).
- A joule is smaller than a foot-pound, so impact energy in joules is a **bigger number** (about 1.36 times).
- A kilogram is heavier than a pound, so a mass in kilograms is a **smaller number** (a bit under half).

If your answer moves the wrong way, you multiplied when you should have divided. This one check catches the most common conversion mistake on the exam.

### Length

- In. → mm: multiply by 25.4.
- mm → in.: divide by 25.4 (the same as multiplying by 0.03937).
- Feet to meters: multiply by 0.3048.

*Worked examples.*
- A 6 mm fillet: 6 ÷ 25.4 = 0.236 in., a little under 1/4 in. Smaller number, as expected.
- A 20 ft beam: 20 × 0.3048 = 6.096 m, about 6.1 m.

### Temperature

Temperature is the one conversion that is not a plain multiplication, because the two scales do not start at the same zero. Water freezes at 0 °C and 32 °F, and boils at 100 °C and 212 °F. So 100 Celsius degrees cover the same span as 180 Fahrenheit degrees, a ratio of 1.8.

- °F = (°C × 1.8) + 32
- °C = (°F − 32) ÷ 1.8

Order matters. Going to Celsius, **subtract 32 first**, then divide. Going to Fahrenheit, multiply first, then add 32.

*Worked examples.*
- A preheat of 300 °F: (300 − 32) ÷ 1.8 = 268 ÷ 1.8 = 148.9 °C, about 149 °C.
- A test temperature of −20 °F: (−20 − 32) ÷ 1.8 = −52 ÷ 1.8 = −28.9 °C.
- Boiling water, 100 °C: (100 × 1.8) + 32 = 212 °F. A good self-check.

One curiosity is worth knowing: at −40 the two scales read the same. Put −40 into either formula and −40 comes out.

### Stress and Pressure

- 1 ksi = 1,000 psi.
- 1 ksi ≈ 6.895 MPa, so 1 MPa ≈ 0.145 ksi (145 psi).
- 1 MPa is the same as 1 newton per square millimeter (N/mm²), a form you will see on metric test reports.

*Worked examples.*
- A 70 ksi tensile strength: 70 × 6.895 = 482.65 MPa, about 483 MPa.
- A 485 MPa requirement: 485 ÷ 6.895 = 70.3 ksi.

### Force and Mass

Force and mass are different quantities, and US practice uses "pound" for both. A **pound-force (lbf)** is a push or pull; a **pound (lb)** of mass is an amount of material.

- 1 lbf ≈ 4.448 newtons (N). A tensile machine reading of 1,000 lbf is about 4,448 N.
- 1 lb ≈ 0.4536 kg. A 50 lb box of electrodes holds about 22.7 kg.

### Energy

Charpy impact energy is reported in foot-pounds (ft·lbf) or joules (J).

- 1 ft·lbf ≈ 1.356 J
- 1 J ≈ 0.7376 ft·lbf

*Worked examples.* A 20 ft·lbf requirement is 20 × 1.356 = 27.1 J. A 27 J result is 27 × 0.7376 = 19.9 ft·lbf. The two values match up, which is a good sign you used the factors the right way round.

### Area

Because area is length times length, the length factor is used twice. One square inch is 25.4 × 25.4 = 645.16 mm². Do not convert a square-inch area to square millimeters with plain 25.4; that gives an answer about 25 times too small.

> **Memory aid:** Before converting, say out loud "bigger" or "smaller." The calculator does not know which way the units go; you do.

> **What the exam asks:** Expect one or two straight conversions, most often temperature (a preheat or test temperature), ksi to MPa, or inches to millimeters. Wrong options are built from the classic slips: forgetting the 32, dividing instead of multiplying, or using a factor upside down.

## Percentages and Ratios

### Percent Is Part Over Whole

A percentage is a fraction written per hundred.

**Percent = (part ÷ whole) × 100**

*Worked example.* An inspector checks 48 welds and rejects 6. The rejection rate is 6 ÷ 48 × 100 = 12.5 percent.

The trap is choosing the wrong "whole." If the question asks what percent of the welds were accepted, the part is 42, not 6, and the answer is 87.5 percent. Read which group the question is asking about.

### Percent Change

Percent change compares a new value with the original value.

**Percent change = (new − original) ÷ original × 100**

Percent elongation in a tension test is exactly this calculation applied to a gauge length. Chapter 7 covers it in detail: if the marks on a specimen start 2.000 in. apart and end up 2.500 in. apart, the elongation is (2.500 − 2.000) ÷ 2.000 × 100 = 25 percent. Always divide by the **original** length, not the final length.

### Ratios and Drawing Scales

A ratio compares two quantities of the same kind. A drawing scale of 1:4 means one unit on the paper equals four units on the part. A detail that measures 1.5 in. on a 1:4 drawing represents a part dimension of 6 in. Never scale a dimension off a print when a written dimension is given; the written number governs, and prints shrink and stretch when copied.

> **What the exam asks:** Percent questions are usually rejection rates or percent elongation. Check which number is the "whole" and remember that elongation is divided by the original gauge length.

## Areas and the Tensile Specimen

### Three Shapes You Need

- **Rectangle:** area = width × thickness.
- **Triangle:** area = ½ × base × height. A triangle is half of the rectangle that boxes it in.
- **Circle:** area = π × d² ÷ 4, where d is the diameter. This is the same as π × r² with r = d ÷ 2.

The circle formula is where people slip. The three classic mistakes are forgetting to divide by 4, squaring the radius but then also dividing by 4, and using π × d, which is the distance around the circle (the circumference), not its area.

### Why Area Matters: Stress

Stress is force divided by the area that carries it.

**Stress (psi) = load (lbf) ÷ area (in.²)**

A tensile specimen is machined to a known size so the area can be calculated exactly. Chapter 7 explains the test itself; here is the arithmetic.

*Worked example (round bar).* A small round specimen has a diameter of 0.357 in.

- Area = π × 0.357² ÷ 4 = 3.1416 × 0.12745 ÷ 4 = 0.1001 in.², about 0.100 in.²
- Maximum load = 7,200 lbf.
- Tensile strength = 7,200 ÷ 0.1001 = 71,930 psi, about 71.9 ksi.

*Worked example (flat strap).* A reduced-section strap measures 1.500 in. wide by 0.500 in. thick. Area = 1.500 × 0.500 = 0.750 in.². If it breaks at 52,500 lbf, the tensile strength is 52,500 ÷ 0.750 = 70,000 psi.

A useful fact to remember: the common 0.505 in. round specimen has an area of very nearly 0.200 in.², which makes test-lab arithmetic easy.

> **What the exam asks:** You may be asked for the area of a round or rectangular specimen, then the tensile strength from a load. Watch for an option that used π × d or skipped the ÷ 4.

## Right-Triangle Trigonometry

### The Triangle and Its Names

Almost every weld-joint calculation in this chapter comes down to a right triangle: a triangle with one 90° corner. Figure 11-3 labels its sides relative to an angle θ (theta).

![Right triangle with angle theta, sides labeled adjacent, opposite and hypotenuse, with the sine, cosine, tangent and Pythagoras formulas](../images/diagrams/ch11-right-triangle.png)

*Figure 11-3. A right triangle labeled from the point of view of angle θ. The hypotenuse is always the longest side, across from the square corner. "Opposite" and "adjacent" change if you look from the other sharp angle.*

- The **hypotenuse (H)** is the longest side, opposite the 90° corner.
- The **opposite side (O)** faces the angle θ.
- The **adjacent side (A)** touches the angle θ and is not the hypotenuse.

### SOH-CAH-TOA

The three trig ratios are:

- **sin θ = O ÷ H**
- **cos θ = A ÷ H**
- **tan θ = O ÷ A**

The memory word SOH-CAH-TOA spells them out: Sine-Opposite-Hypotenuse, Cosine-Adjacent-Hypotenuse, Tangent-Opposite-Adjacent. Your calculator must be in **degree** mode, not radian mode. A quick test: tan 45° should read exactly 1.

To find an angle when you know two sides, use the inverse key (often marked tan⁻¹, sin⁻¹ or cos⁻¹). If O ÷ A = 1, then θ = tan⁻¹(1) = 45°.

### Pythagoras

For any right triangle, **H² = A² + O²**. If you know two sides, you can find the third.

*Worked example.* A fitter wants to check that a 6 ft by 8 ft frame is square. The diagonal should be √(6² + 8²) = √(36 + 64) = √100 = 10 ft. If both diagonals read 10 ft, the corners are square. This 3-4-5 pattern (and its multiples, such as 6-8-10) is a fast shop check.

### Applying It to a Bevel

Look at one side of a single-V groove in cross-section. The plate thickness **T** runs straight down through the plate. The **bevel angle θ** is measured between the bevel face and a line square to the plate surface. Together they form a right triangle in which:

- T is the side **adjacent** to θ,
- the horizontal width of the bevel at the top surface is the side **opposite** θ,
- the bevel face itself is the **hypotenuse**.

So the bevel width at the surface is **T × tan θ**, and the length of the bevel face is **T ÷ cos θ**.

*Worked example.* A 1.0 in. plate has a 37.5° bevel.

- Bevel width at the top = 1.0 × tan 37.5° = 1.0 × 0.7673 = 0.767 in.
- Bevel face length = 1.0 ÷ cos 37.5° = 1.0 ÷ 0.7934 = 1.260 in.

### Groove Angle and Bevel Angle

For a **symmetric** single-V groove, both members have the same bevel, so the **groove angle = 2 × bevel angle**. A 37.5° bevel on each side gives a 75° groove angle. A 30° bevel gives a 60° groove.

This is the single most common trap in groove calculations. Trig formulas in this chapter use the **bevel angle** (one side), not the groove angle. If a drawing gives a 60° groove angle, use 30° in the formula.

The full width of a single-V groove at the face, before welding, is the root opening plus one bevel width from each side:

**Groove width at face = R + 2 × T × tan θ**

*Worked example.* With a 1.0 in. plate, 37.5° bevels and a 1/8 in. root opening: 0.125 + 2 × 0.767 = 1.660 in. (Any root face simply makes the beveled height smaller than T; for this chapter assume a knife edge, or no root face, unless the stem says otherwise.)

### Finding the Angle From Two Measurements

Sometimes you measure a prepared bevel and want to know its angle. Measure the beveled depth and the horizontal width at the surface, then take the inverse tangent.

*Worked example.* A bevel on a 0.625 in. plate is 0.36 in. wide at the surface. tan θ = 0.36 ÷ 0.625 = 0.576, so θ = tan⁻¹(0.576) ≈ 29.9°, which is a 30° bevel within the accuracy of the measurement.

> **Memory aid:** "Groove is double, bevel is single." The formulas want the single (bevel) angle.

> **What the exam asks:** Expect a SOH-CAH-TOA question on a bevel: find the width from the thickness and angle, or the angle from two dimensions. Know that groove angle is twice the bevel angle for a symmetric V, and use Pythagoras for a diagonal check.

## Fillet Weld Throat Calculations

### Leg and Throat

A fillet weld's size is normally given by its **leg**, the distance from the root of the joint to the toe of the weld on each member. But the weld's strength depends on its **throat**, the shortest line you can draw from the joint root out to the weld face. That is where a fillet weld breaks under load. Chapter 3 introduces the parts of a fillet; here we calculate.

Figure 11-4 shows an equal-leg fillet with a flat face. The cross-section is a right triangle with two equal legs and two 45° angles. The **theoretical throat** is the line from the root that meets the face at a right angle.

![Equal-leg flat-faced fillet weld between two plates, showing the two legs, the 45-degree face angle and the throat](../images/diagrams/ch11-fillet-throat.png)

*Figure 11-4. An equal-leg, flat-faced fillet weld. The throat runs from the root straight to the face, square to the face. Because the triangle has 45° angles, throat = 0.707 × leg.*

### The 0.707 Rule

Inside the fillet, the throat and one leg form a smaller right triangle with a 45° angle at the toe. The leg is the hypotenuse of that small triangle, and the throat is the side opposite the 45° angle. So throat = leg × sin 45° = leg × 0.707. (Sin 45° and cos 45° are both 0.707, which equals 1 ÷ √2.)

- **Throat = 0.707 × leg**
- **Leg = throat ÷ 0.707**

The throat is always **smaller** than the leg (about 70 percent of it). If your throat comes out bigger than the leg, you divided where you should have multiplied.

*Worked example.* A 3/8 in. fillet: throat = 0.707 × 0.375 = 0.265 in.

*Worked example (reverse).* A design needs a throat of at least 0.30 in. Minimum leg = 0.30 ÷ 0.707 = 0.424 in. The next whole sixteenth above that is 7/16 in. (0.4375 in.), which gives a throat of 0.309 in. Always round a required size **up**, never down; rounding down would leave the weld undersized.

### Convex and Concave Faces

The 0.707 rule describes the flat-faced triangle. A **convex** fillet (built up in the middle) carries extra metal on its face, but that extra metal is not counted as part of the effective throat; you size the weld by the largest flat-faced triangle that fits inside it. A **concave** fillet (dished in) has a throat smaller than 0.707 × leg, because the face sinks below the straight line between the toes. That is why a concave fillet can have full legs yet still be undersized in throat, and why fillet gauges include a separate throat check for concave welds.

### Unequal-Leg Fillets

When the two legs differ, the triangle is no longer 45-45-90, so 0.707 no longer applies. The throat is still the perpendicular distance from the root to the face. For a right triangle with legs a and b, that distance is:

**Throat = (a × b) ÷ √(a² + b²)**

The bottom part, √(a² + b²), is simply the length of the weld face (Pythagoras), and the whole formula comes from writing the triangle's area two ways.

*Worked example.* A fillet has legs of 1/4 in. and 3/8 in.

- a × b = 0.25 × 0.375 = 0.09375
- √(0.25² + 0.375²) = √(0.0625 + 0.140625) = √0.203125 = 0.4507
- Throat = 0.09375 ÷ 0.4507 = 0.208 in.

Compare that with 0.707 × 0.25 = 0.177 in. (using the short leg) and 0.707 × 0.375 = 0.265 in. (using the long leg). The true throat falls between them, closer to the short-leg value. Taking 0.707 times the average leg overstates it slightly, so do not use that shortcut on an exam.

### Fillet Cross-Section Area and Weight

An equal-leg flat fillet is a triangle with base and height both equal to the leg, so its area is **½ × leg²**.

*Worked example.* A 5/16 in. fillet running 10 ft:

- Area = ½ × 0.3125² = 0.0488 in.²
- Length = 10 ft × 12 = 120 in.
- Volume = 0.0488 × 120 = 5.86 in.³
- Weight of steel = 5.86 × 0.283 lb/in.³ = 1.66 lb

The figure 0.283 lb/in.³ is the approximate density of carbon steel. Note how fast weld metal grows with size: because area depends on leg squared, doubling the leg makes four times the weld metal.

> **What the exam asks:** Throat from leg (× 0.707), leg from throat (÷ 0.707), and occasionally an unequal-leg throat. Wrong options usually divide by 0.707 instead of multiplying, or average the legs.

## Groove Weld Cross-Section, Volume and Weight

### Breaking the Groove Into Shapes

Figure 11-5 shows a single-V groove with a root opening, cut through the joint. The trick is to split the groove into simple shapes whose areas you already know.

![Cross-section of a single-V groove showing a central rectangle A1 of width R and two triangles A2 of width T times tan theta, with the area formula](../images/diagrams/ch11-groove-area.png)

*Figure 11-5. A single-V groove with root opening R in plate of thickness T. The groove splits into one rectangle (A1) and two right triangles (A2). θ is the bevel angle of one side, not the full groove angle.*

- **A1, the rectangle** in the middle, is the root opening times the thickness: **R × T**.
- **Each A2 triangle** has a height of T and a top width of T × tan θ (from the trig section). Its area is ½ × T × (T × tan θ).
- There are **two** triangles, so together they make T × T × tan θ, which is **T² × tan θ**.

Add them:

**Area = R × T + T² × tan θ**

This gives the area of the groove itself, with no reinforcement on the face and no penetration below the root. Real welds carry extra metal at both places, so actual weld metal is somewhat more.

### Worked Example: Area, Volume, Weight

A butt joint in 3/4 in. plate has a 60° groove angle and a 1/8 in. root opening. The weld is 10 ft long. Find the weld-metal weight.

1. **Bevel angle.** 60° groove ÷ 2 = 30° bevel. tan 30° = 0.5774.
2. **Rectangle.** R × T = 0.125 × 0.75 = 0.09375 in.²
3. **Triangles.** T² × tan θ = 0.75² × 0.5774 = 0.5625 × 0.5774 = 0.3248 in.²
4. **Area.** 0.09375 + 0.3248 = 0.4185 in.²
5. **Length in inches.** 10 ft × 12 = 120 in.
6. **Volume.** 0.4185 × 120 = 50.2 in.³
7. **Weight.** 50.2 × 0.283 = 14.2 lb

Check the units at each step: in. × in. gives in.²; in.² × in. gives in.³; in.³ × lb/in.³ gives lb. If the units do not come out right, a step is missing.

### The Traps

- **Using the groove angle.** Put 60° into tan and you get 1.732 instead of 0.577. The answer comes out three times too big for the triangle part.
- **Counting only one triangle.** A single-V has two bevels. Forgetting the second one halves the A2 portion.
- **Leaving the length in feet.** Area in square inches times length in feet is a meaningless mix; convert feet to inches first.
- **Stopping at volume.** If the question asks for pounds, multiply by density.

### From Weld Metal to Filler Metal

The weight calculated above is metal that ends up in the joint. The amount of electrode or wire you buy is larger, because some is lost to spatter, slag, stub ends and fumes. The fraction that actually lands in the weld is the **deposition efficiency**. For a rough estimate, divide the weld-metal weight by the efficiency. At 14.2 lb of weld metal and an assumed 65 percent efficiency for stick electrodes, you would need about 14.2 ÷ 0.65 = 21.8 lb of electrodes. The real efficiency depends on the process, electrode and stub length.

> **What the exam asks:** Expect to compute a V-groove area with A = R × T + T² × tan θ, then possibly the volume and weight. The wrong options are built from the groove-angle trap, the one-triangle trap and the feet-versus-inches trap.

## Travel Speed, Heat Input and Time Estimates

### Travel Speed

Travel speed is the length of weld made divided by the time it took, usually in inches per minute (in./min or ipm).

*Worked example.* A welder completes 24 in. of weld in 3 minutes of arc time. Travel speed = 24 ÷ 3 = 8 in./min.

An inspector checks travel speed by marking a start point, timing the arc with a watch, and measuring the length covered. Be sure to divide length by time, not time by length; 3 ÷ 24 gives 0.125 minutes per inch, a different (and less common) way of expressing the same thing.

### A Quick Heat-Input Review

Travel speed feeds straight into heat input, which Chapter 5 covers in full:

**Heat input (J/in.) = volts × amps × 60 ÷ travel speed (in./min)**

At 24 V, 200 A and 8 in./min: 24 × 200 × 60 ÷ 8 = 36,000 J/in., or 36 kJ/in. The 60 converts minutes to seconds. Leaving it out is the most common heat-input error.

### Arc Time and Welder Time

A **deposition rate** is how many pounds of weld metal a process lays down per hour of arc-on time. Dividing the weld weight by the deposition rate gives the arc time.

*Worked example.* The groove example above needs 14.2 lb of weld metal. A welder deposits about 6 lb per hour of arc time. Arc time = 14.2 ÷ 6 = 2.37 hours.

But a welder does not keep the arc lit all shift. Time goes to chipping slag, changing electrodes, grinding, moving, and inspection. The fraction of paid time with the arc actually on is the **operating factor** (also called arc-on time percentage). If the operating factor is 35 percent, total welder time = 2.37 ÷ 0.35 = 6.8 hours.

Notice the direction: welder time must be **longer** than arc time, so you divide by the operating factor. Multiplying would give a shorter time, which cannot be right.

> **What the exam asks:** Travel speed from length and time, heat input with the factor of 60, and occasionally a simple arc-time or welder-time estimate. Use the bigger-or-smaller check on every one.

## Two More Quick Reviews

Two formulas from other chapters sometimes appear in a math-flavored question. You only need to plug in numbers.

### Carbon Equivalent (Chapter 5)

CE = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15

*Worked example.* C 0.20, Mn 1.20, Cu 0.30, all others zero. CE = 0.20 + 0.20 + 0 + 0.02 = 0.42. Divide each group by its own number before adding.

### Geometric Unsharpness (Chapter 8)

Ug = F × d ÷ D, where F is the source size, d is the object-to-film distance and D is the source-to-object distance.

*Worked example.* F = 0.10 in., d = 2 in., D = 40 in. Ug = 0.10 × 2 ÷ 40 = 0.005 in. Keep F, d and D in the same units, and be careful to use the source-to-object distance, not the source-to-film distance, for D.

> **What the exam asks:** These are plug-in problems. The trap is usually a misplaced term, such as adding all elements without the divisors in CE, or swapping d and D in Ug.

## Rounding and Significant Figures

### Round Only at the End

Every time you round a number in the middle of a calculation, you add a little error. Several small roundings can add up to a wrong answer choice.

*Worked example.* In the groove calculation, suppose you round tan 30° to 0.6 instead of keeping 0.5774. The area becomes 0.09375 + 0.5625 × 0.6 = 0.4313 in.², and the 10 ft weld weighs 0.4313 × 120 × 0.283 = 14.6 lb instead of 14.2 lb. That is about 3 percent high from one careless rounding. Keep the full calculator value until the last step.

### Match the Precision of the Measurement

A result cannot be more precise than the measurement that produced it. If a fillet gauge reads in sixteenths of an inch (about 1.6 mm steps), a reading of 3/8 in. means "somewhere close to 3/8." Converting gives 9.525 mm, but reporting 9.525 mm suggests you measured to a thousandth of a millimeter, which you did not. Report about 9.5 mm, or even 10 mm, depending on what the job asks for.

A practical rule:

- Keep all digits during the calculation.
- At the end, round to the same number of meaningful digits as your least precise input.
- When the answer must meet a minimum (a throat, a leg, a thickness), round in the safe direction: up for what must be supplied, and never report a measured value as larger than it was.

### Reading Exam Answer Choices

Exam answer choices are often rounded. Work the problem with full precision, then pick the closest option. If two options are very close, such as 0.300 in. and 0.309 in., one is almost always the result of a shortcut or a rounding slip; recheck your method, not just your arithmetic.

> **What the exam asks:** A rounding question may ask which reported value is sensible for a given measurement. More often, rounding just decides whether your answer lands on the right choice. Round once, at the end.

## Chapter Summary

- 1/16 in. = 0.0625 in. Multiply a decimal by 16 to find the nearest sixteenth; multiply inches by 25.4 for millimeters.
- Multiply by factors equal to one and let units cancel. Before calculating, decide whether the answer should be bigger or smaller.
- °C = (°F − 32) ÷ 1.8 and °F = (°C × 1.8) + 32. The two scales meet at −40.
- 1 ksi ≈ 6.895 MPa; 1 lbf ≈ 4.448 N; 1 lb ≈ 0.4536 kg; 1 ft·lbf ≈ 1.356 J.
- Percent = part ÷ whole × 100. Elongation divides by the original gauge length.
- Circle area = π × d² ÷ 4. Stress = load ÷ area.
- SOH-CAH-TOA: sin = O/H, cos = A/H, tan = O/A. Pythagoras: H² = A² + O².
- Groove angle = 2 × bevel angle for a symmetric V. Formulas use the bevel angle.
- Equal-leg flat fillet: throat = 0.707 × leg; leg = throat ÷ 0.707. Unequal legs: throat = ab ÷ √(a² + b²).
- V-groove area = R × T + T² × tan θ; volume = area × length (in inches); weight = volume × 0.283 lb/in.³ for steel.
- Travel speed = length ÷ time. Arc time = weld weight ÷ deposition rate; welder time = arc time ÷ operating factor.
- Round once, at the end, and never report more precision than you measured.

## Practice Questions

**11-1.** What is 5/16 in. expressed as a decimal?

A. 0.2500 in.
B. 0.3125 in.
C. 0.3750 in.
D. 0.5160 in.

**11-2.** A calculation gives a required plate thickness of 0.30 in. What is the nearest sixteenth of an inch?

A. 1/4 in.
B. 3/16 in.
C. 3/8 in.
D. 5/16 in.

**11-3.** A drawing calls for a 3/8 in. fillet weld. What is this size in millimeters, to one decimal place?

A. 9.5 mm
B. 0.015 mm
C. 3.8 mm
D. 14.8 mm

**11-4.** A metric drawing shows a 10 mm root face. What is this in inches?

A. 254 in.
B. 0.254 in.
C. 0.394 in.
D. 3.94 in.

![Figure for Question 11-5](../images/diagrams/ch11-conversions.png)

*Figure for Question 11-5.*

**11-5.** Using the factors in the figure, convert a 400 °F maximum interpass temperature to degrees Celsius.

A. 222 °C
B. 204 °C
C. 240 °C
D. 752 °C

**11-6.** At what temperature do the Fahrenheit and Celsius scales show the same number?

A. −40
B. 0
C. 32
D. 100

![Figure for Question 11-7](../images/diagrams/ch11-conversions.png)

*Figure for Question 11-7.*

**11-7.** Using the factors in the figure, a base metal has a specified minimum tensile strength of 60 ksi. About how many megapascals is this?

A. 8.7 MPa
B. 41.4 MPa
C. 413,700 MPa
D. 414 MPa

**11-8.** A Charpy test result is 40 J. About how many foot-pounds is this?

A. 54.2 ft·lbf
B. 18.1 ft·lbf
C. 29.5 ft·lbf
D. 40.0 ft·lbf

**11-9.** A girder is 25 ft long. What is its length in meters?

A. 7.62 m
B. 82.0 m
C. 0.82 m
D. 76.2 m

**11-10.** A steel plate weighs 2,000 lb. What is its mass in kilograms?

A. 4,409 kg
B. 907 kg
C. 2,000 kg
D. 454 kg

**11-11.** When a length is converted from inches to millimeters, the number should:

A. Get smaller, by about 25 times
B. Stay the same
C. Get larger, by about 2.5 times
D. Get larger, by about 25 times

**11-12.** An inspector examines 60 welds and rejects 9. What is the rejection rate?

A. 9 percent
B. 6.7 percent
C. 15 percent
D. 85 percent

**11-13.** Gauge marks on a tension specimen start 2.000 in. apart and measure 2.460 in. apart after fracture. What is the percent elongation?

A. 23 percent
B. 18.7 percent
C. 46 percent
D. 123 percent

**11-14.** A round tensile specimen has a diameter of 0.505 in. What is its cross-sectional area?

A. 0.801 in.²
B. 0.200 in.²
C. 1.587 in.²
D. 0.255 in.²

**11-15.** The specimen in Question 11-14 breaks at a maximum load of 14,500 lbf. What is the tensile strength?

A. 18,100 psi
B. 28,700 psi
C. 7,320 psi
D. 72,400 psi

**11-16.** A rectangular strap specimen is 1.500 in. wide and 0.375 in. thick. What is its cross-sectional area?

A. 1.875 in.²
B. 4.000 in.²
C. 0.5625 in.²
D. 0.2813 in.²

![Figure for Question 11-17](../images/diagrams/ch11-fillet-throat.png)

*Figure for Question 11-17.*

**11-17.** The fillet in the figure is equal-legged and flat-faced, with a leg of 1/2 in. What is its theoretical throat?

A. 0.354 in.
B. 0.707 in.
C. 0.250 in.
D. 0.500 in.

![Figure for Question 11-18](../images/diagrams/ch11-fillet-throat.png)

*Figure for Question 11-18.*

**11-18.** A flat-faced, equal-leg fillet like the one in the figure must have a throat of at least 0.220 in. What is the smallest leg, in whole sixteenths, that meets this?

A. 1/4 in.
B. 0.156 in.
C. 5/16 in.
D. 3/8 in.

**11-19.** A mill test report shows C 0.18, Mn 1.38, Cr 0.10, Mo 0.05, V 0.00, Ni 0.15 and Cu 0.30. Using CE = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15, what is the carbon equivalent?

A. 0.41
B. 0.47
C. 2.16
D. 0.53

**11-20.** A flat-faced fillet weld has unequal legs of 3/8 in. and 1/2 in. What is its theoretical throat?

A. 0.309 in.
B. 0.265 in.
C. 0.354 in.
D. 0.300 in.

**11-21.** What is the cross-sectional area of an equal-leg, flat-faced 3/8 in. fillet weld?

A. 0.0703 in.²
B. 0.1406 in.²
C. 0.2651 in.²
D. 0.0497 in.²

![Figure for Question 11-22](../images/diagrams/ch11-groove-area.png)

*Figure for Question 11-22.*

**11-22.** A single-V groove like the one in the figure is in 1/2 in. plate, with a 1/8 in. root opening and a 60° groove angle. Ignoring reinforcement, what is the groove's cross-sectional area?

A. 0.496 in.²
B. 0.207 in.²
C. 0.135 in.²
D. 0.144 in.²

![Figure for Question 11-23](../images/diagrams/ch11-groove-area.png)

*Figure for Question 11-23.*

**11-23.** A single-V groove like the one in the figure is in 3/4 in. plate with a 1/8 in. root opening and 30° bevel angles, and the weld is 8 ft long. Its cross-sectional area works out to 0.4185 in.². About how much does the weld metal weigh? (Use 0.283 lb/in.³ for steel.)

A. 0.95 lb
B. 40.2 lb
C. 11.4 lb
D. 142 lb

**11-24.** A symmetric single-V groove has a bevel angle of 22.5° on each member. What is the groove angle?

A. 11.25°
B. 22.5°
C. 67.5°
D. 45°

![Figure for Question 11-25](../images/diagrams/ch11-right-triangle.png)

*Figure for Question 11-25.*

**11-25.** Treat one bevel as the right triangle in the figure, with plate thickness as the adjacent side. A 3/4 in. plate has a 30° bevel. How wide is the bevel at the plate surface?

A. 0.433 in.
B. 0.375 in.
C. 0.650 in.
D. 1.299 in.

![Figure for Question 11-26](../images/diagrams/ch11-right-triangle.png)

*Figure for Question 11-26.*

**11-26.** Using the triangle in the figure, a bevel on 1.000 in. plate measures 0.577 in. wide at the surface, with no root face. What is the bevel angle?

A. 60°
B. 35°
C. 30°
D. 55°

**11-27.** A single-V groove in 1/2 in. plate has 37.5° bevels on both members and a 1/8 in. root opening. What is the total width of the groove at the plate surface?

A. 0.509 in.
B. 0.892 in.
C. 0.767 in.
D. 3.857 in.

**11-28.** A rectangular frame measures 36 in. by 48 in. If the corners are square, what should the diagonal measure?

A. 84 in.
B. 42 in.
C. 72 in.
D. 60 in.

**11-29.** A welder makes a 15 in. weld in 1.5 minutes of arc time. What is the travel speed?

A. 10 in./min
B. 22.5 in./min
C. 0.1 in./min
D. 6 in./min

**11-30.** A joint needs 12 lb of weld metal. The process deposits 5 lb per hour of arc time, and the welder's operating factor is 30 percent. About how many hours of welder time will the joint take?

A. 2.4 hours
B. 0.72 hours
C. 8.0 hours
D. 3.6 hours

**11-31.** A WPS run uses 28 V, 220 A and a travel speed of 11 in./min. What is the heat input?

A. 0.56 kJ/in.
B. 33.6 kJ/in.
C. 369.6 kJ/in.
D. 3.36 kJ/in.

**11-32.** An X-ray source has an effective size of 0.15 in. The source-to-object distance is 30 in., and the object-to-film distance is 1.5 in. What is the geometric unsharpness?

A. 3.0 in.
B. 0.225 in.
C. 0.0071 in.
D. 0.0075 in.

**11-33.** Which is the BEST practice for rounding in a multi-step weld calculation?

A. Keep full calculator values and round once, at the final answer
B. Round every intermediate result to two decimal places
C. Round trig values to one decimal place to save time
D. Round each step down so the answer is conservative

**11-34.** A fillet leg is measured with a gauge that reads in 1/16 in. steps and shows 5/16 in. Which metric value is the most sensible way to report it?

A. 7.9375 mm
B. About 8 mm
C. 0.3125 mm
D. About 79 mm

**11-35.** Which of the following relationships is NOT correct?

A. Groove angle = 2 × bevel angle, for a symmetric single-V groove
B. Throat = 0.707 × leg, for an equal-leg, flat-faced fillet
C. °C = (°F × 1.8) + 32
D. Area of a circle = π × d² ÷ 4
