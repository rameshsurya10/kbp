# Chapter 5 — The Inspection Tool Kit, Hands-On

Part B hands you a box of small tools and a tray of plastic weld replicas, and almost every point on the test depends on reading one of those tools correctly. The tools are simple, but each one has a right way to seat it, a scale with its own logic, and a few classic ways to misread it. This chapter takes the kit apart one tool at a time, shows how each reading is made, and links every reading to the PS-1 clause that turns the number into a decision.

## What Is in the Part B Kit

The exact kit can vary, but the families of tools stay the same. Figure 5-1 shows the eight you should be ready to use without hesitation.

![Outline drawings of the eight tools in a Part B kit: fillet gauge set, bridge cam gauge, Hi-Lo gauge, caliper, steel rule, magnifier, flashlight and inspection mirror](../images/diagrams/ch05-toolkit.png)

*Figure 5-1. The Part B tool kit. The top row measures; the bottom row measures length (the rule) or helps you see (magnifier, light, mirror).*

| Tool | What it measures | PS-1 clauses it usually feeds |
|---|---|---|
| Fillet gauge set | Fillet leg size (convex welds) and actual throat (concave welds) | 6.6, 6.7 |
| Bridge cam gauge | Undercut depth, reinforcement height, fillet throat, bevel angle | 6.4, 6.7, 6.8, 4.2 |
| Hi-Lo gauge | Inside misalignment on pipe, root opening | 4.5, 4.2 |
| Vernier (or dial) caliper | Thickness, widths, depths to 0.001 in. or 0.05 mm | 1.4, 8.2, and any dimension check |
| Steel rule (1/16 in. marks) | Lengths: face width, undercut length, weld length, crack length | 6.4(b), 6.5, 6.6, 6.7, 6.13 |
| Magnifier | Nothing directly; it lets you see small features | 6.1, 6.3, 6.5 |
| Flashlight | Nothing directly; low-angle light shows surface relief | 6.1, 6.4, 6.10 |
| Inspection mirror | Nothing directly; it shows faces you cannot look at straight on | 6.9, 6.10 |

Three habits apply to every tool in the box:

1. **Seat it before you read it.** A gauge that is tilted, rocking or resting on spatter gives a confident wrong answer.
2. **Read the scale, not the drawing.** On a replica the plastic is real size, but in this book's pictures the weld sections are drawn larger than life so you can see them. Take every number from the drawn scale or the stamped blade size, never by measuring the picture with your own ruler.
3. **Write the number down before you open the spec.** If you decide first and measure second, you will "see" the number you want.

> **What the exam asks:** Expect questions that name a task and ask which tool does it, and questions where the only route to the answer is a correct gauge reading. Knowing what each tool cannot do is just as useful as knowing what it can.

## Fillet Weld Gauges

A fillet gauge set is a fan of thin steel blades, one blade per size, joined at a pivot. The size is stamped on each blade. Each blade has two working shapes:

- a **leg blade** (square notch), used on **convex** and flat fillets to check the legs, and
- a **throat blade** (pointed tip with two feet), used on **concave** fillets to check the actual throat.

Why two shapes? Because the size of a convex fillet is controlled by its legs, while the size of a concave fillet is controlled by its throat. The dished face of a concave weld cuts into the triangle, so a concave weld can have generous legs and still be too thin through the middle.

### The leg blade on a convex fillet

The notch of a leg blade is a perfect square corner whose two sides are exactly the size stamped on the blade. When the blade sits flat on both members and pushes into the corner, the edges of the notch line up with where the toes of a correctly sized weld would be.

![Leg blade, 5/16 in., on two convex fillets: on the left both toes reach the notch; on the right a gap shows at each toe](../images/diagrams/ch05-fillet-gauge-leg.png)

*Figure 5-2. The 5/16 in. leg blade. (a) Both toes reach the edges of the notch, so the weld is at least 5/16 in. (b) Light shows between each toe and the notch: the legs are short and the weld is undersize.*

**How to use it:**

1. Clean the weld area of loose spatter where the blade will sit.
2. Pick the blade that matches the nominal size on the drawing (PS-1 2.1).
3. Hold the blade square to the length of the weld, flat against both members, and slide it into the corner.
4. Look at each toe. If the toe meets the notch edge, that leg is at least the blade size. If you see a gap, that leg is short by the width of the gap.
5. If the blade will not seat because it rides up on the weld face, the weld is bigger than this blade. Try the next larger blade.
6. Step down or up through the set until a blade seats and both toes just touch the notch. That blade is the fillet size.

For a fillet with **unequal legs**, check each toe separately. The fillet size is set by the **smaller** leg, because the largest equal-leg triangle that fits inside the weld can be no bigger than the shorter side.

**Worked reading.** The drawing calls for a 3/8 in. fillet. The 3/8 in. leg blade seats; the toe on the upright member touches the notch, but there is a 1/16 in. gap at the toe on the base plate. The 5/16 in. blade then seats with both toes touching. The fillet size is 5/16 in., which is 1/16 in. under nominal. Now PS-1 6.6 takes over: 1/16 in. of undersize is allowed only over no more than 10% of the weld length, and never within 2 in. of either end. The gauge gave you the size; the spec and your steel rule decide the outcome.

### The throat blade on a concave fillet

The throat blade is cut so that when its two feet rest flat on the two members, its tip sits exactly **0.707 × the blade size** out from the root. That is the theoretical throat of an equal-leg fillet of that size. For a 5/16 in. blade, the tip sits 0.707 × 0.3125 = 0.221 in. from the root.

![Throat blade, 5/16 in., on two concave fillets: on the left the tip touches the face with the feet seated; on the right a gap shows between tip and face](../images/diagrams/ch05-fillet-gauge-concave.png)

*Figure 5-3. The 5/16 in. throat blade. (a) Feet seated and tip touching the face: the actual throat is at least 0.221 in. (b) Feet seated but a gap at the tip: the actual throat is too small for a 5/16 in. weld.*

**How to use it:**

1. Choose the throat blade that matches the nominal fillet size.
2. Set both feet flat, one on each member, and slide the blade in toward the weld.
3. If the feet seat and the tip just touches the face, the actual throat is at least the nominal throat. The weld meets PS-1 6.7's concave rule.
4. If the feet seat and there is a gap between tip and face, the actual throat is too thin. Under PS-1 6.7 the concave weld is rejected at that size.
5. If the tip hits the face before the feet can seat, the actual throat is *more* than this blade's throat. Try a larger blade to find out how much.

> **Bench tip:** On a concave weld the legs can look healthy. Do not let a long leg talk you into accepting. The throat blade, not the leg, decides a concave fillet.

### Common misreadings with fillet gauges

- **Using the leg blade on a concave weld.** The legs may reach the notch while the throat is far too thin.
- **Rocking the blade** until the gap closes. A rocked blade is not seated on both members.
- **Reading the stamped size as the weld size when the blade did not fit.** The stamp tells you what the blade checks, not what the weld is.
- **Averaging unequal legs.** The size is the smaller leg, not the average.
- **Checking one spot only.** Size varies along a weld. PS-1 6.6 cares where the undersize is and how much of the length it covers.

> **What the exam asks:** You will be shown a blade on a fillet and asked whether it fits, what size the weld is, or, when the nominal size is given, whether PS-1 6.6 or 6.7 is met. Know which blade belongs on which face shape.

## The Bridge Cam Gauge

The bridge cam gauge is a multi-purpose tool: a flat body that bridges the weld, a pivoting cam with an angle scale, and a pointer that slides up and down past a height and depth scale. Designs differ from maker to maker, so learn what each motion measures rather than where a particular mark sits on a particular gauge.

![Four uses of a bridge cam gauge: undercut depth, reinforcement height, fillet throat and bevel angle](../images/diagrams/ch05-bridge-cam-uses.png)

*Figure 5-4. Four jobs for one gauge. (1) Undercut: body on the base metal, pointer down into the notch. (2) Reinforcement: feet on the plate either side, pointer down on the crown. (3) Fillet throat: body across both members, pointer slid along the 45° line to the face. (4) Bevel angle: body on the plate face, cam arm laid on the bevel, angle read on the cam scale.*

### The scale used in this book

All bridge cam drills in this book read on the same scale:

- graduated every **1/32 in.**, with numbers every 1/16 in.;
- **zero is the base-metal surface**, where the feet rest;
- readings **below zero** are depths (undercut);
- readings **above zero** are heights (reinforcement).

The pointer's index mark lines up with the reading. Count the 1/32 in. marks from zero if the index sits on an unnumbered mark: one mark is 1/32, two marks are 2/32 = 1/16, three marks are 3/32, four marks are 4/32 = 1/8, and so on.

### Undercut depth

1. Set the body flat on the base metal right beside the toe, clear of the weld.
2. Lower the pointer into the deepest part of the undercut groove.
3. Lock it if the gauge has a lock, lift the gauge straight off, and read the depth below zero.
4. Compare with PS-1 6.4: up to 1/32 in. is fine at any length; over 1/32 in. up to 1/16 in. is fine only if the accumulated length is 1 in. or less in any 12 in.; over 1/16 in. is rejected.

**Worked reading.** The index sits two small marks below zero. Two marks of 1/32 in. are 2/32 = 1/16 in. That depth falls in PS-1 6.4(b), so the next step is to measure the undercut's length with the rule.

### Reinforcement height

1. Rest the feet on the base metal on both sides of the groove weld.
2. Bring the pointer down until it touches the highest point of the crown.
3. Read the height above zero.
4. Compare with PS-1 6.8: flush up to 1/8 in. is acceptable. Anything below the base-metal surface is underfill and is rejected.

### Fillet throat and bevel angle

To check a fillet throat, set the body across both members so the pointer runs on the 45° line from the root, then slide the pointer in until it meets the face. The reading is the actual throat. For a concave weld, compare it with 0.707 × nominal leg (PS-1 6.7).

To check a bevel angle, rest the body on the plate surface and swing the cam arm down onto the bevel face. Read the angle on the cam scale. A single-V groove with matching bevels has a groove angle of twice the bevel angle; PS-1 4.2 allows the groove angle to be 5° under or 10° over the WPS value.

### Common misreadings with the bridge cam gauge

- **Reading on the wrong side of zero.** Depth and height share one scale. Check which way the index moved.
- **Counting 1/16 in. per mark.** The small marks are 1/32 in.; only the numbers step by 1/16 in.
- **Setting the body on the weld instead of the base metal.** Zero must be the base-metal surface or every reading is off.
- **Missing the deepest point** of an undercut. Slide along the toe and take the worst reading.
- **Forgetting length.** A 1/16 in. deep undercut is not a decision by itself under PS-1 6.4(b).

> **What the exam asks:** Expect to read undercut depth or reinforcement height from the pointer and then accept or reject it. Undercut questions in the 1/32 to 1/16 in. band will also give you a length; use it.

## The Hi-Lo Gauge

The Hi-Lo gauge is a pipe fit-up tool. It has two jobs that matter for Part B: measuring **internal misalignment** (how far one pipe wall sits below the other at the inside surface) and measuring **root opening** with a tapered leaf. Many Hi-Lo gauges carry extra features, such as a bevel edge or a wall-thickness scale; use only what the question needs.

![Hi-Lo gauge measuring internal misalignment on the left and root opening with a tapered leaf on the right](../images/diagrams/ch05-hilo-uses.png)

*Figure 5-5. (a) Internal misalignment: the body sits on the high wall inside the bore and the finger reaches out to the low wall; the scale reads 3/32 in. (b) Root opening: the tapered leaf is pushed in until it touches both root faces; read the leaf width at the root-face edge, here 1/8 in.*

### Internal misalignment (hi-lo)

1. Place the body flat against the inside surface of the pipe that sits **higher** (closer to the center of the bore).
2. Slide the finger out until it touches the inside surface of the **lower** pipe wall.
3. Read the scale. Zero means the finger is flush with the body face, which would be no offset at all.
4. Compare with PS-1 4.5: the inside offset at the root may not exceed **1/16 in.**

The scale in this book's drills reads in 1/32 in., numbered every 1/16 in., just like the bridge cam gauge.

**Worked reading.** In Figure 5-5(a) the arrow sits one small mark above the 1/16 mark, which is 3/32 in. That is more than 1/16 in., so PS-1 4.5 rejects the fit-up.

> **Bench tip:** PS-1 has two misalignment rules. Pipe inside offset (4.5) is a flat 1/16 in. Plate butt joints (4.4) use 10% of the thinner part or 1/8 in., whichever is smaller. Read the joint type before you pick the clause.

### Root opening with the tapered leaf

1. Push the leaf straight into the gap until it touches both root faces. Do not force it.
2. Find the level of the root-face edges. That is where the leaf's width equals the gap.
3. Read the leaf width at that level.
4. Compare with the WPS root opening and the PS-1 4.2 tolerance of ±1/16 in.

**Worked reading.** The WPS calls for a 1/8 in. root opening, so PS-1 4.2 allows anything from 1/16 in. to 3/16 in. If the leaf touches both root faces where its width is 3/16 in., the opening is acceptable, right at the top of the range.

### Common misreadings with the Hi-Lo gauge

- **Swapping the walls.** The body goes on the high wall and the finger reaches to the low wall.
- **Using the plate rule (4.4) on pipe** or the pipe rule (4.5) on plate.
- **Reading the leaf at its tip or its widest point** instead of at the root-face edge.
- **Using the wrong WPS.** Check which WPS the question gives you before you build the tolerance range.

> **What the exam asks:** Expect a Hi-Lo picture with a scale to read, then an accept or reject against the pipe misalignment limit or the WPS root opening with its tolerance.

## The Vernier Caliper

A caliper measures outside sizes with its outside jaws, inside sizes with its inside jaws, and depths with the rod that slides out of the end of the beam. A vernier caliper has no electronics and no dial: you read it from two scales. A dial caliper or a digital caliper does the fine part of the reading for you, but the exam can still show a vernier, so learn it.

![Labeled vernier caliper showing main scale, vernier scale, fixed and sliding outside jaws, inside jaws, depth rod, thumb roller and lock screw](../images/diagrams/ch05-caliper-anatomy.png)

*Figure 5-6. Parts of a vernier caliper. The main scale is on the beam; the vernier scale is on the slide that carries the sliding jaw.*

### Zero it and hold it

1. Wipe the jaw faces clean.
2. Close the outside jaws gently. The vernier zero line must sit exactly on the main-scale zero. If it does not, the caliper reads wrong by that amount on every measurement.
3. Open the jaws, place the part between them, and close them with light, even pressure from the thumb roller. Too much pressure tilts the sliding jaw.
4. Keep the jaws square to the part. A caliper held at an angle measures a diagonal.
5. Tighten the lock screw if you need to lift the caliper away before reading.

### Reading an inch vernier (0.001 in.)

On the inch caliper in this book, the beam is numbered in tenths of an inch (0.100 in.), with bold whole-inch numbers. Each tenth is split into four divisions of **0.025 in.** The vernier on the slide has **25 divisions**. Each vernier line is 0.001 in. shorter than a main-scale division, so the vernier line that lines up exactly with a main-scale line tells you how many thousandths to add.

**Steps:**

1. Find where the **vernier zero** sits on the beam. Read whole inches and tenths to its left.
2. Count the 0.025 in. divisions between that tenth and the vernier zero. Add 0.025 in. for each.
3. Look along the vernier for the **one line** that lines up perfectly with any beam line. Its number is the thousandths to add.
4. Add the three parts.

**Worked reading.** The vernier zero sits past the 1.4 mark and past one more small division. The vernier line numbered 12 is the one that lines up.

| Part | Value |
|---|---|
| Whole inches and tenths | 1.400 in. |
| One 0.025 in. division | + 0.025 in. |
| Vernier line 12 | + 0.012 in. |
| **Reading** | **1.437 in.** |

### Reading a metric vernier (0.05 mm)

On the metric caliper in this book the beam is marked in **1 mm** divisions, numbered every 10 mm. The vernier has **20 divisions** spread over 19 mm, so each vernier division is 0.05 mm shorter than a main-scale millimeter. The vernier is numbered 0 to 10, and each number stands for **0.1 mm**, so there is one unnumbered line between each pair of numbers (that line is the extra 0.05 mm).

**Steps:**

1. Read the whole millimeters to the left of the vernier zero.
2. Find the vernier line that lines up with a beam line. Count its position: each line is 0.05 mm, or read the number and add 0.05 mm if the line is the unnumbered one just past it.
3. Add the two parts.

**Worked reading.** The vernier zero sits just past 31 mm. The line that lines up is the one labeled 4. The reading is 31 + 0.40 = **31.40 mm**. If the line just past the 4 had lined up instead, the reading would be 31.45 mm.

PS-1 1.4 makes inches the units of record. To convert a metric reading, divide by 25.4: 31.40 mm ÷ 25.4 = 1.236 in.

### Common misreadings with the caliper

- **Mixing up line count and label on the metric vernier.** The line labeled 7 is worth 0.70 mm; the 7th line counted from zero is worth only 0.35 mm.
- **Forgetting the 0.025 in. steps** between tenths on the inch scale, which drops 0.025, 0.050 or 0.075 in. from the answer.
- **Reading the main scale at the vernier line that matches** instead of at the vernier zero.
- **Skipping the zero check**, so every reading carries the same hidden error.
- **Too much jaw pressure**, which squeezes plastic replicas and tilts the slide.

> **What the exam asks:** Expect a vernier picture and four readings that differ by exactly the common mistakes. Do the reading in three written parts and you will not fall for them.

## The Steel Rule

The steel rule in the kit is graduated in **1/16 in.** It measures every length that PS-1 cares about: face width, undercut length, weld length, segment length, crack length and the distance from a weld end.

![Enlarged steel rule from 0 to 2 in. with 1/16 in. marks and six points labeled A to F](../images/diagrams/ch05-rule-reading.png)

*Figure 5-7. Reading a 1/16 in. rule. The mark lengths tell you the fraction: inch marks are longest, then 1/2, 1/4, 1/8 and 1/16. Points A to F read 3/16, 9/16, 15/16, 1-1/4, 1-5/8 and 1-15/16 in.*

### How to read it

1. Find the last whole-inch mark to the left of the point.
2. Find the nearest longer mark (1/2, 1/4 or 1/8) to the left of the point.
3. Count the 1/16 in. marks from that longer mark to the point, and add.
4. Reduce the fraction: 2/16 = 1/8, 4/16 = 1/4, 8/16 = 1/2, and so on.

For point C in Figure 5-7: past the 7/8 mark (which is 14/16) by one 1/16 mark, so 15/16 in.

### Measuring from a mark other than zero

The end of a rule wears, and it is often easier to line a feature up with a clean inch mark. When you do that, **subtract the starting mark**:

length = far-end reading − starting mark

**Worked reading.** A crack starts on the 1 in. mark and ends on the 2-3/8 in. mark. Its length is 2-3/8 − 1 = 1-3/8 in. Reporting 2-3/8 in. is the classic mistake.

### Where the rule meets PS-1

- **6.7:** the face width W picks the maximum convexity row. Watch the boundaries: exactly 3/8 in. is in the "3/8 in. or less" row.
- **6.4(b):** the accumulated undercut length within any 12 in. must be 1 in. or less for undercut over 1/32 in. up to 1/16 in. deep.
- **6.6:** undersize length (10% of the weld length) and the 2 in. zone at each end.
- **6.13:** weld length and intermittent segment length may not be short.
- **6.1:** a crack's length does not matter; any crack rejects.

> **Bench tip:** Lay the rule on its edge so the marks touch the replica. Reading across the thickness of a flat rule adds a parallax error that can easily be 1/32 in.

> **What the exam asks:** Expect a rule laid against a feature, sometimes starting at a mark other than zero, and a PS-1 decision that depends on the length.

## Magnifier, Flashlight and Mirror

These three tools do not produce numbers, but they decide whether you see the feature that needs a number.

**Magnifier.** A hand lens helps you confirm what your eye only suspects: a fine crack at a crater, a pore that might or might not be 1/32 in. across, a hairline at a toe that could be undercut or just a shadow. Hold the lens close to your eye and bring the replica toward it until the surface is sharp. If what you see is a crack, PS-1 6.1 rejects the weld; no length or depth makes a crack acceptable.

**Flashlight.** Light from straight overhead flattens a surface. Hold the flashlight low, almost parallel to the weld, and every bump and groove throws a shadow. Low-angle light shows undercut, overlap, ripples, shallow cracks and craters that are hard to see in flat light. Move the light along the weld and from both sides.

**Inspection mirror.** A small mirror on a handle lets you see surfaces you cannot look at directly: the back of a replica, the inside of a pipe replica's root, or the far side of a fillet. Pair it with the flashlight; bounce the light off the mirror to light the hidden surface.

> **Bench tip:** On exam day, do a quick visual pass with light and magnifier before you pick up any gauge. Finding a crack first can save you from measuring a weld that is already rejected.

> **What the exam asks:** Expect "which tool" and "what next" questions: which tool shows a hidden face, which lighting reveals undercut, and what PS-1 says once a crack is seen.

## Pulling It Together

A Part B decision always runs the same way:

1. Look first, with good light and the magnifier.
2. Pick the tool that measures the feature the question is about.
3. Seat it correctly and read the scale, not the picture.
4. Write the reading down with its units.
5. Find the PS-1 clause, compare, and decide.
6. Record the clause and the measured value for any reject (PS-1 11.1).

Remember that PS-1 is a practice specification. On exam day the numbers come from the book you are handed, but the method is exactly the same.

> **What the exam asks:** Many Part B items combine two tools: a gauge for depth or size and the rule for length or location. If a question gives you a depth, ask yourself whether the clause also needs a length.

## Practice Questions

**5-1.** Which tool in the Part B kit is meant for measuring the inside offset at the root of a pipe joint?

A. Bridge cam gauge
B. Hi-Lo gauge
C. Fillet gauge
D. Vernier caliper

**5-2.** Before taking any reading with a vernier caliper, the inspector should first:

A. lock the slide so it cannot move
B. read the vernier line nearest the main-scale zero
C. close the clean jaws and confirm the vernier zero sits on the main-scale zero
D. extend the depth rod fully

**5-3.** The pointed throat blade of a fillet gauge set is used to check:

A. the actual throat of a concave fillet
B. the leg length of a convex fillet
C. the face width of any fillet
D. the reinforcement of a groove weld

**5-4.** A fillet gauge throat blade is stamped 3/8 in. How far from the root does its tip sit when the feet are seated?

A. 0.375 in.
B. 0.221 in.
C. 0.265 in.
D. 0.530 in.

![Leg blade on a convex fillet](../images/diagrams/ch05-fg-01.png)

*Figure for Question 5-5.*

**5-5.** The leg blade shown is placed on a convex fillet weld. What does the gauge show?

A. The blade seats on both members and both toes touch the notch, so the fillet is 5/16 in.
B. There is a gap at both toes, so the fillet is undersize.
C. The blade rides up on the face, so the weld is larger than the blade.
D. The actual throat is 5/16 in.

![Leg blade on an undersize convex fillet](../images/diagrams/ch05-fg-02.png)

*Figure for Question 5-6.*

**5-6.** The drawing calls for a 5/16 in. fillet. With the blade shown seated, the gap at each toe measures 1/16 in. Per PS-1, which statement is correct?

A. The weld is rejected, because no undersize is ever allowed.
B. The weld is accepted, because undersize up to 1/8 in. is allowed.
C. The weld is 1/16 in. undersize and is acceptable only if that undersize covers no more than 10% of the weld length and is not within 2 in. of either end.
D. The weld is accepted, because a convex fillet is judged by its throat, not its legs.

![Leg blade on a fillet with one short leg](../images/diagrams/ch05-fg-03.png)

*Figure for Question 5-7.*

**5-7.** The blade shown is seated on a convex fillet. The upright toe touches the notch, and the gap at the base-plate toe is 1/16 in. What is the fillet size?

A. 3/8 in.
B. 7/16 in.
C. 11/32 in.
D. 5/16 in.

![Throat blade on a concave fillet](../images/diagrams/ch05-fg-04.png)

*Figure for Question 5-8.*

**5-8.** The nominal size of this concave fillet is 1/4 in. The throat blade shown is seated with its tip touching the face. Per PS-1 6.7, the weld is:

A. rejected, because concave fillets are not permitted
B. accepted, because the actual throat is at least the 0.177 in. required
C. rejected, because the legs are larger than the nominal size
D. not able to be judged until the legs are measured

![Throat blade with a gap at the tip](../images/diagrams/ch05-fg-05.png)

*Figure for Question 5-9.*

**5-9.** This concave fillet has a nominal size of 3/8 in., and its legs measure 7/16 in. The throat blade shown is seated with a gap at the tip. Per PS-1, the weld is:

A. accepted, because the legs are larger than 3/8 in.
B. accepted, because a concave fillet is sized by its legs
C. rejected, because the actual throat is less than the 0.265 in. required
D. rejected, because concave fillets are never acceptable

![Leg blade on a convex fillet](../images/diagrams/ch05-fg-06.png)

*Figure for Question 5-10.*

**5-10.** What does the gauge shown tell you about this convex fillet?

A. It is undersize, with a gap at both toes.
B. Both toes touch the notch with the blade seated, so the fillet size is 1/2 in.
C. The weld is larger than 1/2 in., because the blade rides up.
D. The actual throat is 1/2 in.

![Leg blade on a convex fillet with gaps at the toes](../images/diagrams/ch05-fg-07.png)

*Figure for Question 5-11.*

**5-11.** With the blade shown seated, the gap at each toe measures 1/16 in. What is the fillet size?

A. 1/2 in.
B. 9/16 in.
C. 3/8 in.
D. 7/16 in.

![Three leg blades tried on the same convex fillet, panels A, B and C](../images/diagrams/ch05-fg-08.png)

*Figure for Question 5-12.*

**5-12.** Three leg blades are tried on the same convex fillet, as shown in panels A, B and C. Which panel shows the blade that fits, and what is the fillet size?

A. Panel A; 5/16 in.
B. Panel C; 7/16 in.
C. Panel A; the weld is 5/16 in. because the blade rides up
D. Panel B; 3/8 in.

![Three throat blades tried on the same concave fillet, panels A, B and C](../images/diagrams/ch05-fg-09.png)

*Figure for Question 5-13.*

**5-13.** Three throat blades are tried on the same concave fillet. Which blade seats with its tip touching the face, and what actual throat does that show?

A. The 1/4 in. blade; 0.177 in.
B. The 5/16 in. blade; 0.221 in.
C. The 3/16 in. blade; 0.133 in.
D. The 5/16 in. blade; 0.177 in.

![Leg blade on a fillet with a short upright leg](../images/diagrams/ch05-fg-10.png)

*Figure for Question 5-14.*

**5-14.** The blade shown is seated on a convex fillet. The base-plate toe touches the notch, and the gap at the upright toe is 1/16 in. What is the fillet size?

A. 1/4 in.
B. 3/16 in.
C. 7/32 in.
D. 1/8 in.

**5-15.** On the bridge cam gauge scale used in this book, the zero mark represents:

A. the base-metal surface
B. the weld root
C. the top of the reinforcement
D. the bottom of the deepest undercut

**5-16.** To measure groove weld reinforcement with a bridge cam gauge, the inspector:

A. sets the pointer in the undercut and reads below zero
B. rests the feet on the base metal on both sides and lowers the pointer onto the crown
C. sets the body on the weld face and lowers the pointer to the base metal
D. lays the cam arm on the bevel and reads the angle

![Bridge cam gauge measuring undercut](../images/diagrams/ch05-bc-01.png)

*Figure for Question 5-17.*

**5-17.** What undercut depth does the gauge show, and what does PS-1 say?

A. 1/16 in.; acceptable only if 1 in. or less in any 12 in.
B. 1/32 in.; rejected
C. 1/32 in.; acceptable at any length
D. 3/32 in.; rejected

![Bridge cam gauge measuring reinforcement](../images/diagrams/ch05-bc-02.png)

*Figure for Question 5-18.*

**5-18.** What reinforcement height does the gauge show, and is it acceptable per PS-1?

A. 1/8 in.; acceptable at the limit
B. 3/32 in.; acceptable
C. 3/32 in.; rejected
D. 1/16 in.; acceptable

![Bridge cam gauge measuring undercut, with undercut length noted](../images/diagrams/ch05-bc-03.png)

*Figure for Question 5-19.*

**5-19.** Read the undercut depth and use the undercut length given in the figure. Per PS-1, the undercut is:

A. acceptable; it is 1/16 in. deep and its 3/4 in. length is within 1 in. in any 12 in.
B. rejected; any undercut deeper than 1/32 in. is rejected
C. rejected; it is over 1/16 in. deep
D. acceptable; undercut of any depth is allowed if it is shorter than 1 in.

![Bridge cam gauge measuring reinforcement](../images/diagrams/ch05-bc-04.png)

*Figure for Question 5-20.*

**5-20.** What reinforcement height does the gauge show, and what does PS-1 say?

A. 5/32 in.; acceptable
B. 1/8 in.; acceptable
C. 3/16 in.; rejected
D. 5/32 in.; rejected

![Bridge cam gauge measuring undercut](../images/diagrams/ch05-bc-05.png)

*Figure for Question 5-21.*

**5-21.** What undercut depth does the gauge show, and what does PS-1 say?

A. 3/32 in.; acceptable if 1 in. or less in any 12 in.
B. 1/16 in.; acceptable
C. 1/8 in.; rejected
D. 3/32 in.; rejected regardless of length

![Bridge cam gauge measuring reinforcement](../images/diagrams/ch05-bc-06.png)

*Figure for Question 5-22.*

**5-22.** What reinforcement height does the gauge show, and what does PS-1 say?

A. 1/8 in.; rejected, because reinforcement must be less than 1/8 in.
B. 5/32 in.; rejected
C. 1/8 in.; acceptable
D. 3/32 in.; acceptable

![Bridge cam gauge measuring undercut, with undercut length noted](../images/diagrams/ch05-bc-07.png)

*Figure for Question 5-23.*

**5-23.** Read the undercut depth and use the undercut length given in the figure. Per PS-1, the undercut is:

A. acceptable under 6.4(a), since it is no deeper than 1/32 in.
B. acceptable, because the length is under 2 in.
C. rejected under 6.4(c), because it is deeper than 1/16 in.
D. rejected, because its 1-1/2 in. length exceeds 1 in. in any 12 in.

![Bridge cam gauge measuring reinforcement](../images/diagrams/ch05-bc-08.png)

*Figure for Question 5-24.*

**5-24.** What reinforcement height does the gauge show, and what does PS-1 say?

A. 1/16 in. of underfill; rejected
B. 1/16 in.; acceptable
C. 1/8 in.; acceptable
D. 1/32 in.; acceptable

![Bridge cam gauge measuring reinforcement](../images/diagrams/ch05-bc-09.png)

*Figure for Question 5-25.*

**5-25.** What reinforcement height does the gauge show, and what does PS-1 say?

A. 3/16 in.; acceptable
B. 3/16 in.; rejected
C. 5/32 in.; rejected
D. 1/8 in.; acceptable

![Bridge cam gauge measuring reinforcement](../images/diagrams/ch05-bc-10.png)

*Figure for Question 5-26.*

**5-26.** What reinforcement height does the gauge show, and what does PS-1 say?

A. 7/32 in.; rejected
B. 3/16 in.; rejected
C. 7/32 in.; acceptable
D. 1/4 in.; rejected

**5-27.** Per PS-1, the largest inside offset allowed at the root of a pipe butt joint is:

A. 1/16 in.
B. 1/8 in.
C. 10% of the thinner wall or 1/8 in., whichever is smaller
D. 3/32 in.

**5-28.** When the tapered leaf of a Hi-Lo gauge is used to measure root opening, the reading is taken:

A. at the tip of the leaf
B. at the level of the root-face edges, where the leaf touches both faces
C. at the outside surface of the pipe
D. at the widest part of the leaf that enters the groove

![Hi-Lo gauge measuring internal misalignment](../images/diagrams/ch05-hl-01.png)

*Figure for Question 5-29.*

**5-29.** What internal misalignment does the gauge show, and what does PS-1 say?

A. 1/16 in.; acceptable at the limit
B. 1/32 in.; rejected
C. 1/32 in.; acceptable
D. 3/32 in.; rejected

![Hi-Lo gauge measuring internal misalignment](../images/diagrams/ch05-hl-02.png)

*Figure for Question 5-30.*

**5-30.** What internal misalignment does the gauge show, and what does PS-1 say?

A. 3/32 in.; acceptable, because it is less than 1/8 in.
B. 1/16 in.; acceptable
C. 3/32 in.; rejected
D. 1/8 in.; rejected

![Hi-Lo tapered leaf in a pipe root opening](../images/diagrams/ch05-hl-03.png)

*Figure for Question 5-31.*

**5-31.** The WPS calls for a 1/8 in. root opening. What root opening does the leaf show, and what does PS-1 4.2 say?

A. 5/32 in.; rejected, because it is more than 1/8 in.
B. 5/32 in.; acceptable, because it is within 1/8 in. ± 1/16 in.
C. 3/16 in.; acceptable
D. 1/8 in.; acceptable

![Hi-Lo gauge measuring internal misalignment](../images/diagrams/ch05-hl-04.png)

*Figure for Question 5-32.*

**5-32.** What internal misalignment does the gauge show, and what does PS-1 say?

A. 1/16 in.; rejected, because it must be less than 1/16 in.
B. 1/32 in.; acceptable
C. 3/32 in.; rejected
D. 1/16 in.; acceptable, exactly at the limit

![Hi-Lo gauge measuring internal misalignment](../images/diagrams/ch05-hl-05.png)

*Figure for Question 5-33.*

**5-33.** What internal misalignment does the gauge show, and what does PS-1 say?

A. 1/8 in.; acceptable, because 1/8 in. is the limit
B. 1/16 in.; acceptable
C. 1/8 in.; rejected
D. 3/16 in.; rejected

![Hi-Lo tapered leaf in a pipe root opening](../images/diagrams/ch05-hl-06.png)

*Figure for Question 5-34.*

**5-34.** The WPS calls for a 1/8 in. root opening. What root opening does the leaf show, and what does PS-1 4.2 say?

A. 1/4 in.; acceptable, because it matches the root opening in WPS-01
B. 1/4 in.; rejected, because the allowed range is 1/16 in. to 3/16 in.
C. 3/16 in.; acceptable
D. 1/4 in.; acceptable, because the ±1/16 in. tolerance applies only to plate

**5-35.** On the inch vernier caliper described in this chapter, each division on the main scale (beam) equals:

A. 0.025 in.
B. 0.001 in.
C. 0.100 in.
D. 1/16 in.

**5-36.** On a 0.05 mm metric vernier, the vernier zero sits just past the 23 mm mark, and the 9th vernier line from zero is the one that lines up with a beam line. What is the reading?

A. 23.09 mm
B. 23.90 mm
C. 24.45 mm
D. 23.45 mm

**5-37.** Which part of a caliper is used to measure the depth of a groove or step?

A. Inside jaws
B. Lock screw
C. Thumb roller
D. Depth rod

![Inch vernier caliper scale](../images/diagrams/ch05-cal-01.png)

*Figure for Question 5-38.*

**5-38.** What is the caliper reading?

A. 0.338 in.
B. 0.413 in.
C. 0.388 in.
D. 0.375 in.

![Metric vernier caliper scale](../images/diagrams/ch05-cal-02.png)

*Figure for Question 5-39.*

**5-39.** What is the caliper reading?

A. 12.35 mm
B. 12.70 mm
C. 12.07 mm
D. 13.35 mm

![Inch vernier caliper scale](../images/diagrams/ch05-cal-03.png)

*Figure for Question 5-40.*

**5-40.** What is the caliper reading?

A. 1.304 in.
B. 1.254 in.
C. 1.250 in.
D. 0.254 in.

![Metric vernier caliper scale](../images/diagrams/ch05-cal-04.png)

*Figure for Question 5-41.*

**5-41.** What is the caliper reading?

A. 27.16 mm
B. 28.80 mm
C. 27.80 mm
D. 27.08 mm

![Inch vernier caliper scale](../images/diagrams/ch05-cal-05.png)

*Figure for Question 5-42.*

**5-42.** What is the caliper reading?

A. 2.021 in.
B. 2.546 in.
C. 2.071 in.
D. 2.050 in.

![Metric vernier caliper scale](../images/diagrams/ch05-cal-06.png)

*Figure for Question 5-43.*

**5-43.** What is the caliper reading?

A. 8.13 mm
B. 9.65 mm
C. 8.60 mm
D. 8.65 mm

![Inch vernier caliper scale](../images/diagrams/ch05-cal-07.png)

*Figure for Question 5-44.*

**5-44.** What is the caliper reading?

A. 0.619 in.
B. 0.494 in.
C. 0.019 in.
D. 0.519 in.

![Metric vernier caliper scale](../images/diagrams/ch05-cal-08.png)

*Figure for Question 5-45.*

**5-45.** What is the caliper reading?

A. 41.15 mm
B. 41.30 mm
C. 41.03 mm
D. 42.15 mm

**5-46.** On a steel rule graduated in 1/16 in., which mark between the 1 in. and 2 in. marks is the longest?

A. 1-1/4 in.
B. 1-1/16 in.
C. 1-3/8 in.
D. 1-1/2 in.

**5-47.** The end of a rule is worn, so the inspector lines up the start of an undercut with the 1 in. mark. The far end of the undercut is at 2-5/16 in. How long is the undercut?

A. 2-5/16 in.
B. 1-5/16 in.
C. 1-3/8 in.
D. 1-1/4 in.

![Steel rule against a fillet weld face](../images/diagrams/ch05-rule-01.png)

*Figure for Question 5-48.*

**5-48.** Read the face width of this fillet weld. Per PS-1 6.7, what is the maximum convexity allowed?

A. Face width 5/16 in.; 1/16 in.
B. Face width 3/8 in.; 1/8 in.
C. Face width 3/8 in.; 1/16 in.
D. Face width 7/16 in.; 1/8 in.

![Steel rule against a fillet weld face, starting at the 1 in. mark](../images/diagrams/ch05-rule-02.png)

*Figure for Question 5-49.*

**5-49.** Read the face width of this fillet weld. Per PS-1 6.7, what is the maximum convexity allowed?

A. Face width 1-13/16 in.; 3/16 in.
B. Face width 13/16 in.; 1/8 in.
C. Face width 3/4 in.; 1/8 in.
D. Face width 13/16 in.; 3/16 in.

![Steel rule against a crack in a weld face](../images/diagrams/ch05-rule-03.png)

*Figure for Question 5-50.*

**5-50.** The rule is laid along a crack in the weld face. What is the crack length, and what does PS-1 say?

A. 1-3/16 in.; rejected, because no crack of any size is acceptable
B. 1-3/16 in.; acceptable if it is the only crack in 12 in.
C. 1-1/4 in.; rejected
D. 1-3/16 in.; acceptable if the crack is shallower than 1/32 in.

![Steel rule against a length of undercut, starting at the 1 in. mark](../images/diagrams/ch05-rule-04.png)

*Figure for Question 5-51.*

**5-51.** The black band marks undercut along the toe. Its depth was measured at 1/16 in., and it is the only undercut in the weld. What is its length, and what does PS-1 say?

A. 2-1/8 in.; rejected
B. 1-1/8 in.; rejected
C. 1-1/8 in.; acceptable, because it is shorter than 2 in.
D. 1-1/8 in.; acceptable under 6.4(a)

![Steel rule against an intermittent fillet weld segment](../images/diagrams/ch05-rule-05.png)

*Figure for Question 5-52.*

**5-52.** The drawing specifies intermittent fillet segments 1-1/2 in. long. What is the length of the segment shown, and what does PS-1 say?

A. 1-7/16 in.; rejected, because the segment is shorter than specified
B. 1-7/16 in.; acceptable, because it is within 1/16 in.
C. 1-1/2 in.; acceptable
D. 1-3/8 in.; rejected

![Steel rule against a fillet weld face, starting at the 2 in. mark](../images/diagrams/ch05-rule-06.png)

*Figure for Question 5-53.*

**5-53.** Read the face width of this fillet weld. Per PS-1 6.7, what is the maximum convexity allowed?

A. Face width 2-5/8 in.; 3/16 in.
B. Face width 5/8 in.; 1/16 in.
C. Face width 9/16 in.; 1/8 in.
D. Face width 5/8 in.; 1/8 in.

**5-54.** Holding a flashlight low, almost parallel to the weld surface, is most useful for:

A. reading the vernier scale of a caliper
B. checking the temperature of the replica
C. measuring the face width
D. making small surface relief such as undercut, ripples and shallow cracks cast shadows

**5-55.** An inspection mirror is used to:

A. magnify small pores so they can be counted
B. view surfaces that cannot be seen directly, such as the inside root of a pipe replica
C. measure the bevel angle
D. replace the flashlight when lighting is poor

**5-56.** Which of the following is NOT one of the bridge cam gauge uses described in this chapter?

A. Undercut depth
B. Reinforcement height
C. Root opening of a pipe joint
D. Bevel angle

**5-57.** Under the magnifier, a fine line at the crater of a fillet replica turns out to be a crack 1/32 in. long. Per PS-1, the inspector should:

A. reject the weld under 6.1, since no crack of any size is acceptable
B. accept it, since it is no longer than 1/32 in.
C. accept it if the crater is filled to full cross-section
D. reject it only if it is longer than 1/8 in.

**5-58.** Per PS-1 11.1, what must the inspector record for a rejected weld in addition to the weld, date, WPS, welder and result?

A. The serial number of each gauge used
B. The time spent on each replica
C. The PS-1 clause and the measured value
D. The welder's explanation of the defect

**5-59.** Which of the following is a misuse of a fillet gauge?

A. Rocking the blade until the gap at the toe disappears
B. Holding the blade square to the length of the weld
C. Checking each toe separately on a fillet with unequal legs
D. Checking the size at several points along the weld

**5-60.** A plate butt joint between two 1/2 in. plates has a surface offset of 1/16 in. Per PS-1, the fit-up is:

A. rejected, because the 4.4 limit is 10% of 1/2 in., or 0.050 in.
B. acceptable, because 4.5 allows up to 1/16 in.
C. acceptable, because the 4.4 limit is 1/8 in.
D. acceptable, because 10% of 1/2 in. is 1/8 in.
