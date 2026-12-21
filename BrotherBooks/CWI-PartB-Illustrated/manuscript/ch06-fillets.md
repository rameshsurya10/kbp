# Chapter 6 — Fillet Weld Replicas

Most of the plastic replicas in a Part B kit are fillet welds, and most of the gauge work you do on exam day happens on them. A fillet replica asks a short list of questions: how big is it, how much does the face bulge or dish, how deep is any undercut, is it undersize anywhere, and is there anything that is never allowed, such as overlap, an open crater or a crack. This chapter shows how to measure each one and how to turn the number into an accept or reject decision with the practice specification PS-1.

## Fillet Weld Anatomy

A fillet weld is a roughly triangular weld that joins two surfaces at about a right angle, as in a T-joint, lap joint or corner joint. Before you can measure one, you need the names of its parts, because every PS-1 clause and every exam question uses them.

![Fillet weld cross-section with root, toes, face, legs, face width, convexity and the two throats labeled](../images/diagrams/ch06-fillet-anatomy.png)

*Figure 6-1. The parts of a fillet weld. Note the two different throats: the theoretical throat runs from the root to the dashed straight line joining the toes; the actual throat runs from the root to the real face.*

Work through Figure 6-1 from the corner outward:

- **Root.** The corner where the two members meet, at the back of the weld. On a replica you cannot see it, but every throat is measured from it.
- **Toes.** The edges of the weld on each member: the line where the weld surface ends and plain plate begins.
- **Face.** Everything you can see of the weld from the outside, running from one toe across to the other.
- **Legs.** The distance from the root to each toe, measured along each member. A fillet has two legs: one on the horizontal member and one on the vertical member.
- **Face width (W).** The straight-line distance from one toe to the other. PS-1 2.2 defines it the same way: measured toe to toe.
- **Convexity (C).** How far a bulging face stands above the dashed toe-to-toe line, measured at the highest point.
- **Theoretical throat.** The distance from the root, square to the toe-to-toe line, to that line. It belongs to the imaginary triangle drawn inside the weld. In this book it is also called the **effective throat**, because it is the throat that is credited for strength when no extra penetration is counted.
- **Actual throat.** The shortest distance from the root to the real face. On a convex weld it is longer than the theoretical throat, because the bulge adds metal. On a concave weld it is shorter.

### Why the 0.707 keeps showing up

Draw a fillet with two equal legs and a flat face. The face and the two legs form a right triangle with two 45° corners. The distance from the right-angle corner (the root) to the long side (the face) is the leg times the sine of 45°, which is about **0.707**.

So, for an equal-leg fillet:

- theoretical throat = 0.707 × leg
- leg = theoretical throat ÷ 0.707 (dividing by 0.707 is the same as multiplying by about 1.414)

| Nominal leg | Decimal | 0.707 × leg (theoretical throat) |
|---|---|---|
| 3/16 in. | 0.1875 | 0.133 in. |
| 1/4 in. | 0.250 | 0.177 in. |
| 5/16 in. | 0.3125 | 0.221 in. |
| 3/8 in. | 0.375 | 0.265 in. |
| 7/16 in. | 0.4375 | 0.309 in. |
| 1/2 in. | 0.500 | 0.354 in. |
| 5/8 in. | 0.625 | 0.442 in. |

You will use the right-hand column every time you judge a concave fillet.

> **What the exam asks:** Expect to name a part from a drawing (toe, root, face, leg, throat) and to know which throat is which. If a question gives a nominal leg and asks for the throat, multiply by 0.707.

## Fillet Weld Size: Convex and Concave

The **size** of a fillet is the number the designer put on the drawing, and it is the number the weld must deliver. PS-1 2.1 calls the drawing value the **nominal size**. Your job is to find the *real* size of the replica and compare.

The rule behind every size measurement is simple: **the size is the leg of the largest equal-leg right triangle that fits inside the weld cross-section.** The shape of the face decides how you find that triangle.

![Side-by-side convex and concave fillets showing that size equals the leg on the convex weld and actual throat divided by 0.707 on the concave weld](../images/diagrams/ch06-convex-vs-concave.png)

*Figure 6-2. On the convex fillet (left) the biggest triangle reaches all the way to both toes, so the size is the leg. On the concave fillet (right) the dished face cuts into the triangle, so the size is smaller than the leg and is found from the actual throat.*

### Convex fillets: size comes from the legs

On a convex (or flat) fillet, the face bulges outward past the dashed toe-to-toe line. The triangle that runs from the root to both toes fits entirely inside the metal. That triangle's leg is the weld's leg, so **size = leg** (the shorter leg if the two differ; see the next section).

**Method — convex fillet size:**

1. Find the nominal size on the drawing or in the question.
2. Measure the leg on the horizontal member (root to toe).
3. Measure the leg on the vertical member.
4. Take the **shorter** leg. That is the size.
5. Compare with nominal: equal or larger is fine; smaller sends you to PS-1 6.6 (undersize, later in this chapter).

**Worked example.** A T-joint drawing calls for a 3/8 in. fillet. The leg gauge fits both legs at 3/8 in. and the face is convex. Size = 3/8 in., equal to nominal. The weld passes on size, and you go on to check convexity.

### Concave fillets: size comes from the actual throat

On a concave fillet the face dips **inside** the toe-to-toe line. The largest triangle that fits now has its long side touching the lowest point of the dish, not the toes. Its throat is the weld's actual throat, so:

**size of a concave fillet = actual throat ÷ 0.707**

This is why a concave fillet can have long legs and still be too small. The legs run out to the toes, but the metal in the middle is thin, and the thin part is where the weld will fail.

PS-1 6.7 puts it as an acceptance rule: a concave fillet is acceptable only if its **actual throat is at least 0.707 × the nominal leg**. You can work it either way: compare throats, or convert the throat to a size and compare sizes. Both give the same answer.

**Method — concave fillet:**

1. Find the nominal leg.
2. Required throat = 0.707 × nominal leg (or read the table above).
3. Measure the actual throat, from the root to the deepest point of the face. On a fillet gauge, this is the concave side; on a drawing, it is the line from the root to the bottom of the dish.
4. If actual throat ≥ required throat, it passes PS-1 6.7. If it is less, reject — **no matter what the legs measure.**

**Worked example 1.** Nominal 1/4 in., concave face, actual throat 3/16 in. (0.1875 in.). Required: 0.707 × 0.250 = 0.177 in. 0.1875 is more than 0.177, so it is acceptable. As a size: 0.1875 ÷ 0.707 = 0.265 in., a little over 1/4 in.

**Worked example 2.** Nominal 7/16 in., concave face, legs 1/2 in., actual throat 9/32 in. (0.281 in.). Required: 0.707 × 0.4375 = 0.309 in. 0.281 is short. Reject per PS-1 6.7, even though both legs are bigger than nominal.

> **Bench tip:** Before you pick up a gauge, sight along the weld with a flashlight held low. A convex face throws a highlight down its middle; a concave face shows a shadow line in the dish. Knowing which kind you have tells you which side of the gauge to use.

### When the fit-up gap changes the size required

PS-1 4.3 adds a rule from fit-up that comes back at final inspection. If the gap between the members at the root was **over 1/16 in. up to 3/16 in.**, the fillet leg must be **increased by the amount of the gap**. A 1/4 in. fillet over a 1/8 in. gap must measure 3/8 in. on the leg. If the question tells you the gap, add it to the nominal before you compare. A gap of 1/16 in. or less needs no change, and a gap over 3/16 in. should have been rejected before welding.

> **What the exam asks:** Size questions give a nominal and a drawn or replica fillet. Decide first whether the face is convex or concave. Convex: take the shorter leg. Concave: measure the throat and compare it with 0.707 × nominal. The trap answer is the one that trusts the legs of a concave weld.

## Unequal Legs

Welders do not always lay a perfect 45° fillet. Heat, travel angle and position can pull more metal onto one member than the other, leaving one leg longer.

![Unequal-leg fillet with long vertical leg and short horizontal leg; the largest equal-leg triangle is drawn inside](../images/diagrams/ch06-unequal-legs.png)

*Figure 6-3. With unequal legs, the largest equal-leg triangle that fits is set by the shorter leg. The extra metal on the long leg is not counted toward size.*

The rule follows from the triangle idea: the equal-leg triangle can only be as big as the shorter side allows (Figure 6-3). So **the size of an unequal-leg fillet is its shorter leg.**

**Worked examples:**

| Nominal | Leg 1 | Leg 2 | Size | Result |
|---|---|---|---|---|
| 5/16 in. | 7/16 in. | 5/16 in. | 5/16 in. | Equal to nominal: passes on size |
| 1/2 in. | 5/8 in. | 3/8 in. | 3/8 in. | 1/8 in. under: reject per 6.6(a) |
| 3/16 in. | 1/4 in. | 3/16 in. | 3/16 in. | Passes on size |

Do not average the legs. A fillet with legs of 5/8 in. and 3/8 in. "averages" 1/2 in., but its size is 3/8 in. Averaging is the most common wrong answer on unequal-leg questions.

Some drawings deliberately call for an unequal-leg fillet and show both legs. In that case compare each leg with its own required value. The questions in this chapter use equal-leg nominal sizes unless they say otherwise.

PS-1 6.6(c) says oversize is acceptable if it does not interfere with fit or function. A leg that is longer than nominal is therefore not a defect on its own.

> **What the exam asks:** Measure both legs, keep the smaller one, compare with nominal. If one option is the average and another is the shorter leg, the shorter leg is the size.

## Face Width and Convexity (PS-1 6.7)

Some convexity is normal, but a fillet that is heaped up too high wastes metal and, more important, meets the base metal at a sharp angle at the toes. That sharp angle concentrates stress. PS-1 6.7 limits convexity, and the limit depends on how wide the weld face is.

![Convex fillet turned face up with face width W measured toe to toe and convexity C measured above the toe-to-toe line, with the PS-1 6.7 table](../images/diagrams/ch06-convexity-measure.png)

*Figure 6-4. Convexity is measured with the joint turned so the face points up. W is the toe-to-toe width; C is the height of the crown above the dashed line joining the toes.*

### The table and its row boundaries

| Face width W | Maximum convexity C |
|---|---|
| 3/8 in. or less | 1/16 in. |
| Over 3/8 in. to 3/4 in. | 1/8 in. |
| Over 3/4 in. | 3/16 in. |

Read the boundaries carefully:

- W of exactly **3/8 in.** belongs to the **first** row ("3/8 in. or less"). Maximum C is 1/16 in.
- W of **7/16 in.** is "over 3/8", so it is in the **second** row. Maximum C is 1/8 in.
- W of exactly **3/4 in.** is still in the **second** row ("to 3/4 in." includes 3/4). Maximum C is 1/8 in.
- W of **13/16 in.** is "over 3/4", the **third** row. Maximum C is 3/16 in.

A reading that is exactly equal to the maximum is acceptable. The table gives the largest value allowed, so C = 1/8 in. on a 5/8 in. face passes.

### Measuring W and C

**Method — convexity:**

1. Turn the replica (or picture it) so the weld face points up, as in Figure 6-4.
2. Find both toes. Measure **W**, toe to toe, straight across. Use a rule or the face-width scale of your gauge.
3. Use W to pick the **row** of the PS-1 6.7 table. Write the maximum C down before you measure C.
4. Measure **C**: the height of the highest point of the face above the straight line joining the toes. A convexity gauge or the bridge cam gauge does this; on a drawing, read where a line from the crown meets the height scale.
5. Compare: C at or below the limit, accept; C above the limit, reject per PS-1 6.7.

Doing step 3 before step 4 matters. If you measure C first, it is easy to fit the row to the answer you expect.

**Worked example 1.** W = 5/16 in., C = 3/32 in. W is 3/8 or less, so the limit is 1/16 in. 3/32 in. is more than 1/16 in. (2/32). **Reject.**

**Worked example 2.** W = 11/16 in., C = 3/32 in. W is over 3/8 to 3/4, so the limit is 1/8 in. (4/32). 3/32 is under it. **Accept.**

**Worked example 3.** W = 1-1/8 in., C = 1/4 in. W is over 3/4, so the limit is 3/16 in. (6/32). 1/4 in. is 8/32. **Reject**, by 1/16 in.

Notice in examples 1 and 2 that the same 3/32 in. bulge fails on a narrow weld and passes on a wider one. The face width matters as much as the height.

> **Bench tip:** Convert every value to 32nds before you compare. 1/16 = 2/32, 1/8 = 4/32, 3/16 = 6/32. Comparing 5/32 with 1/8 in your head invites mistakes; comparing 5/32 with 4/32 does not.

> **What the exam asks:** You will be asked for W, for C, for the allowed C, or for the verdict. Pick the row from W first, and watch for W sitting exactly on 3/8 in. or 3/4 in.

## Undercut (PS-1 6.4)

**Undercut** is a channel the arc has melted out of the plate alongside the toe, which the weld metal never filled back in. It thins the base metal right where the stress is highest, and its bottom acts like a notch.

![Fillet with undercut at the lower toe and an enlarged section showing depth measured from the base-metal surface to the bottom of the groove](../images/diagrams/ch06-undercut.png)

*Figure 6-5. Undercut depth is measured from the original base-metal surface (dashed line) straight down to the bottom of the groove. The width of the groove does not set the depth.*

### Depth decides which rule applies

PS-1 6.4 sorts undercut by depth into three bands:

| Depth | Rule |
|---|---|
| Up to 1/32 in. | (a) Acceptable at any length |
| Over 1/32 in. up to 1/16 in. | (b) Acceptable only if the accumulated length is 1 in. or less in any 12 in. of weld |
| Over 1/16 in. | (c) Rejected |

Note the edges again. Exactly 1/32 in. is in band (a). Exactly 1/16 in. is in band (b), not (c). Anything deeper than 1/16 in., even by a hair, is band (c) and rejects the weld no matter how short it is.

**Measuring depth.** Use the undercut pointer of a bridge cam gauge or a depth gauge. Zero it on the base metal **beside** the groove, then let the pointer drop into the deepest point. Check several spots along the undercut and record the deepest.

### The length rule and the sliding 12 in. window

For band (b) undercut you must add up its length. PS-1 2.4 defines **accumulated length** as the sum of the lengths of all discontinuities of one type within the stated length. PS-1 2.5 says "in any 12 in." means **any** 12 in. window that can be placed on the weld, not only the first 12 in.

Picture a 12 in. rule laid on the weld. Slide it along from one end to the other. At every position, add up the band (b) undercut that lies under the rule. If the total under the rule is ever more than 1 in., the weld fails.

Only band (b) undercut is added. Band (a) undercut (1/32 in. or less) is acceptable at any length, so it does not count toward the 1 in. Band (c) undercut never needs adding: one spot rejects the weld.

**Method — undercut along a weld:**

1. Measure the depth of each undercut segment and sort it into band (a), (b) or (c).
2. Any band (c)? Reject per 6.4(c). Stop.
3. List the band (b) segments with their start and end positions.
4. Find the worst 12 in. window: try a window that **starts** at the beginning of each band (b) segment, and one that **ends** at the finish of each. Add the band (b) length inside each window.
5. If the largest total is 1 in. or less, accept per 6.4(b). If it is over 1 in., reject.
6. If the weld is 12 in. long or shorter, the whole weld is the window.

**Worked example.** A 20 in. fillet has band (b) undercut at:

- 1 to 1-1/2 in. (1/2 in. long)
- 9 to 9-1/2 in. (1/2 in. long)
- 12-1/2 to 13 in. (1/2 in. long)

The first 12 in. (0 to 12) holds the first two segments: 1 in. That is at the limit and passes. But slide the window to run from 1 in. to 13 in. Now all three segments are inside: 1-1/2 in. **Reject per PS-1 6.4(b).** Checking only the first 12 in. would have passed a weld that fails.

**Second example.** A 30 in. fillet has band (b) segments of 3/4 in. at 3 in. and 3/4 in. at 18 in., plus 4 in. of band (a) undercut in between. The two band (b) segments start 15 in. apart, so no 12 in. window can hold both. The worst window holds 3/4 in. The band (a) undercut does not count. **Accept.**

> **What the exam asks:** Expect a measured depth (sort it into a band) or a weld map with segment positions (find the worst window). The trap is to add the 1/32 in. undercut into the total, or to check only the first 12 in.

## Undersize Along the Length (PS-1 6.6)

A fillet can be full size in one place and thin in another. PS-1 6.6 allows a little undersize, under strict limits, because a short thin spot in the middle of a long weld is less serious than one at the end, where the load enters.

![Plan view of a 24 in. fillet with two 1/16 in. undersize zones, crosshatched end zones, and an inch scale](../images/diagrams/ch06-undersize-length.png)

*Figure 6-6. The crosshatched end zones (2 in. at each end) must be full size. The two 1/16 in. undersize zones total 1-3/4 in., under the 2.4 in. allowed for a 24 in. weld.*

### The three conditions

A fillet that is smaller than nominal is acceptable only if **all** of these are true:

1. **Amount:** no spot is more than **1/16 in.** under the nominal size (6.6(a)).
2. **Length:** the undersize spots add up to no more than **10% of the weld length** (6.6(a)).
3. **Position:** no undersize lies within **2 in. of either end** of the weld (6.6(b)).

Fail any one and the weld is rejected. Oversize is a separate matter, covered by 6.6(c).

**Method — undersize:**

1. Measure size at intervals along the weld and mark each zone that is under nominal. Record how far under and where it starts and ends.
2. Any zone more than 1/16 in. under? Reject per 6.6(a).
3. Mark the end zones: 0 to 2 in. and (length − 2) to the full length.
4. Does any undersize zone touch an end zone? Reject per 6.6(b).
5. Add the zone lengths. Allowed = 0.10 × weld length.
6. Total at or below the allowed length: accept. Above it: reject per 6.6(a).

**Worked example 1.** A 30 in. fillet, nominal 3/8 in. Zones at 5/16 in. (1/16 in. under): 8 to 9-1/2 in. (1-1/2 in.) and 20 to 21 in. (1 in.). End zones are 0 to 2 in. and 28 to 30 in.; neither zone touches them. Total 2-1/2 in.; allowed 10% × 30 = 3 in. **Accept.**

**Worked example 2.** A 12 in. fillet, nominal 1/4 in. One zone at 3/16 in., from 10-1/4 to 11 in. (3/4 in.). Allowed length: 1.2 in., so the length passes. But the end zone runs from 10 to 12 in., and the undersize sits inside it. **Reject per 6.6(b).**

**Worked example 3.** A 40 in. fillet, nominal 1/2 in. A single 1/2 in. long zone in the middle measures 3/8 in. That is 1/8 in. under. **Reject per 6.6(a)**; length and position do not matter once the amount is exceeded.

Exactly 10% passes, because the clause says "no more than". A 10 in. weld can carry 1 in. of 1/16 in. undersize, provided none of it is within 2 in. of an end.

> **What the exam asks:** A weld map with undersize zones, a weld length and a nominal size. Check amount, then position, then total length. The common trap is a zone that passes the 10% test but sits in an end zone.

## Overlap (PS-1 6.10)

**Overlap** is weld metal that has flowed out past the toe and lies on the base metal surface **without fusing to it**. It often happens when the puddle is too large or the travel too slow, and in horizontal fillets it tends to sag onto the lower member.

![Fillet weld with a lip of weld metal rolled onto the lower plate past the true toe, not fused](../images/diagrams/ch06-overlap.png)

*Figure 6-7. Overlap: the weld metal has rolled over the surface beyond the true toe. The heavy line under the lip marks the unfused contact. It makes a sharp notch and hides incomplete fusion.*

PS-1 6.10 is short: **overlap is not acceptable.** There is no size limit and no length allowance.

Why so strict? The lip is not attached. Under load it acts like a crack lying along the toe, and it can hide incomplete fusion underneath. It can also make a fillet *look* bigger than it is, because the leg gauge may stop on the lip instead of on the true toe.

**How to tell it from convexity.** A convex face rounds over and meets the base metal at the toe. Overlap has a distinct lip with a **re-entrant angle**: a notch that points back under the weld. On a replica, run a fingernail or the tip of a feeler from the base metal toward the weld. A convex toe lets the nail ride up; overlap catches it.

> **What the exam asks:** Name the discontinuity from a drawing or replica and give the verdict. Overlap is rejected per PS-1 6.10 at any size.

## Craters (PS-1 6.3)

When a welder breaks the arc, the molten pool shrinks as it freezes and leaves a dish at the end of the bead: a **crater**. A crater that is left low has less cross-section than the rest of the weld, and the metal in it was the last to freeze, which makes it prone to cracking.

PS-1 6.3: **craters shall be filled to the full cross-section of the weld.** A visible dish that is lower than the surrounding weld profile is rejected.

On a plan-view drawing, an unfilled crater shows as a rounded end with a darker depression or rings stepping down toward the center. On a replica, look hard at every stop and every start: the end of each bead, the tie-in points in multi-pass welds and both ends of intermittent segments.

> **What the exam asks:** A drawing or replica of a weld stop. An unfilled crater fails PS-1 6.3. If cracks radiate from it, it also fails 6.1, and the crack is the more serious finding.

## Cracks (PS-1 6.1)

A crack is a fracture: metal that has pulled apart. It has a sharp tip, and a sharp tip under load can grow. That is why PS-1 6.1 is absolute: **no crack of any size is acceptable.** You do not measure a crack to decide whether it passes. You find it, name it and reject the weld.

Cracks you may see on fillet replicas:

- **Longitudinal crack.** Runs along the weld, often on or near the centerline of the face. It shows as a thin jagged line parallel to the weld axis.
- **Transverse crack.** Runs across the weld.
- **Crater crack.** Forms in the crater at a stop. A **star crack** is a crater crack with several legs radiating from the center.
- **Toe crack.** Starts at the toe and runs into the base metal.

The jagged line is the giveaway. Ripples (the curved marks left by each wave of the puddle) are smooth arcs that repeat across the bead; a crack wanders and does not follow the ripple pattern.

**Worked example.** A replica has acceptable convexity, 1/32 in. undercut over 3 in., full size along its length, and a 1/16 in. hairline at one stop. Everything else would pass, but the hairline is a crack. **Reject per PS-1 6.1.** Record the crack location and type.

> **Bench tip:** Cracks in replicas are fine. Hold the flashlight almost flat to the surface and rotate the replica slowly. A crack shows as a line that stays dark while the ripples around it light up and go dark as you turn. Use the magnifier to confirm.

> **What the exam asks:** Identify the crack type from a drawing and give the PS-1 clause. Any crack rejects, regardless of length. A crater crack in an unfilled crater breaks two clauses, 6.1 and 6.3.

## A Step-by-Step Replica Inspection Routine

On exam day the clock is the enemy. A fixed routine keeps you from measuring the same thing twice and from forgetting a check. Use the same order every time:

1. **Identify.** Read the replica number. Read the question: what is the nominal size, the weld length, and which clause or exhibit applies? Write the nominal down.
2. **Look before you measure.** Scan the whole weld under the flashlight, both toes and both ends. Note any crack, overlap or unfilled crater. Any one of them rejects the weld (PS-1 6.1, 6.10, 6.3), and if the question only asks for the verdict you may be done.
3. **Face shape.** Decide convex or concave. That chooses the size method.
4. **Size.** Convex: measure both legs, take the shorter. Concave: measure the actual throat, compare with 0.707 × nominal (PS-1 6.7). Check several points along the weld, not one.
5. **Undersize along the length** (PS-1 6.6). Mark where the size drops under nominal. Check amount, end zones, then total against 10%.
6. **Convexity** (PS-1 6.7, convex welds). Measure W, pick the row, then measure C at the highest point.
7. **Undercut** (PS-1 6.4). Measure depth at the deepest spot on each toe. Sort into bands. For band (b), do the sliding-window check.
8. **Record.** Write the measured value next to the clause, as PS-1 11.1 asks: "undercut 3/32 in., 6.4(c), reject." A verdict with no number and no clause is incomplete.

A replica can carry more than one defect. Some questions ask for the reason a weld is rejected, and the answer options may each be partly true. Pick the option that matches a clause the weld actually breaks, with the value you measured.

> **What the exam asks:** Part B questions often give you one replica and several questions about it. Doing the whole routine once and writing the numbers down lets you answer each question from your notes instead of re-measuring.

## Bench Tips for Gauges on Replicas

Replicas are plastic copies of real welds. They are light, they slide on a smooth table, and they show detail well under raking light. A few habits make your readings faster and more repeatable.

![A plastic T-joint fillet replica on a bench with a fillet weld gauge leg blade held against it](../images/diagrams/ch06-replica-photo-style.png)

*Figure 6-8. A fillet weld gauge leg blade set square across a T-joint replica. The replica ID (R-07 here) is molded into the base; check it against the question before you start.*

- **Steady the replica.** Set it on a flat surface and hold the vertical member with your free hand, or brace it against a block. A replica that rocks gives a different reading every time.
- **Hold the gauge square to the weld.** The blade must lie across the weld at a right angle to its length, as in Figure 6-8. A blade held on a slant reads long.
- **Seat the gauge on the base metal, not on the weld.** For a leg reading, the gauge body rests flat on the member and the blade tip touches the toe. If the tip touches the weld face first, try the next smaller blade.
- **Find the true toe.** If a lip of overlap sits past the toe, the gauge will stop on the lip and read a false size. Note the overlap and measure to where the weld is fused.
- **Use the right side of the gauge.** Most fillet gauges have a convex side (for legs) and a concave side (for the throat). Using the leg side on a concave weld is the classic error. Chapter 5 shows how each gauge reads.
- **Measure in several places.** Check the size and the undercut at the start, middle and end, and anywhere that looks thin. One reading tells you about one spot.
- **Use raking light.** Hold the flashlight low and to the side. Undercut, overlap and cracks all cast shadows that a light pointed straight down washes out.
- **Use the mirror for the far side.** Some replicas have a second toe or a back face you cannot see from your seat. The inspection mirror saves you from turning the replica over and losing your place.
- **Write as you go.** Note each value in the margin of the answer sheet or on scratch paper if allowed. Fractions are easy to mix up when you try to hold three of them in your head.
- **Treat the replica as shared property.** Do not scratch, mark or bend it. The next candidate will be measuring the same piece.

> **What the exam asks:** Gauge technique is not asked directly very often, but every picture and replica question depends on it. Most wrong Part B answers come from a reading taken in the wrong place or on the wrong scale, not from a wrong clause.

## Practice Questions

**6-1.** For a convex fillet weld with equal legs, the weld size is equal to:

A. the actual throat
B. the leg length
C. the face width
D. the leg length times 0.707

**6-2.** What is the theoretical throat of a 5/16 in. equal-leg fillet weld?

A. 0.177 in.
B. 0.265 in.
C. 0.442 in.
D. 0.221 in.

**6-3.** The shortest distance from the root of a fillet weld to its real face is the:

A. actual throat
B. theoretical throat
C. leg
D. face width

**6-4.** A fillet weld with a convex face measures 3/8 in. on the vertical leg and 5/16 in. on the horizontal leg. What is its size?

A. 3/8 in.
B. 11/32 in., the average of the legs
C. 5/16 in.
D. 0.265 in.

**6-5.** A concave fillet weld has an actual throat of 0.265 in. What fillet size does that throat represent?

A. 3/16 in.
B. 1/4 in.
C. 3/8 in.
D. 1/2 in.

**6-6.** Per PS-1 2.2, the face width W of a fillet weld is measured:

A. from toe to toe
B. from the root to the highest point of the face
C. along each member from the root to the toe
D. from the root to the toe-to-toe line

**6-7.** Per PS-1 6.7, which measurement does NOT decide whether a concave fillet weld is acceptable?

A. The actual throat
B. The nominal leg size shown on the drawing
C. The required throat, 0.707 × nominal leg
D. The leg lengths measured on the two members

**6-8.** A 5/16 in. fillet weld is specified on a T-joint. Before welding, the gap at the root measured 1/8 in. Per PS-1 4.3, what leg size must the finished fillet have?

A. 5/16 in.
B. 7/16 in.
C. 3/8 in.
D. The fit-up must be rejected

**6-9.** Per PS-1 6.7, what is the maximum convexity for a fillet weld with a face width of exactly 3/8 in.?

A. 1/16 in.
B. 1/8 in.
C. 3/16 in.
D. 3/32 in.

**6-10.** Per PS-1 6.7, what is the maximum convexity for a fillet weld with a face width of exactly 3/4 in.?

A. 1/16 in.
B. 3/32 in.
C. 1/8 in.
D. 3/16 in.

**6-11.** A fillet weld has a face width of 7/8 in. and convexity of 3/16 in. Per PS-1 6.7, the convexity is:

A. rejected, because 3/16 in. exceeds the 1/8 in. limit
B. acceptable, because it equals the 3/16 in. limit
C. rejected, because any convexity over 1/8 in. is excessive
D. acceptable only if the weld is 3/4 in. wide or less

**6-12.** When applying the PS-1 6.7 convexity table, what should you measure FIRST?

A. The convexity C
B. The actual throat
C. The shorter leg
D. The face width W

![CX-01 convexity drill](../images/diagrams/ch06-cx-01.png)

*Figure for Question 6-13.*

**6-13.** Read W and C from the drawing. Per PS-1 6.7, what is the verdict?

A. Reject: C is 1/16 in., over the limit for this width
B. Reject: C is 1/32 in., but W is too narrow for a fillet
C. Accept: W is 3/8 in., limit 1/16 in.
D. Accept: W is 1/4 in., C is 1/32 in., limit 1/16 in.

![CX-02 convexity drill](../images/diagrams/ch06-cx-02.png)

*Figure for Question 6-14.*

**6-14.** Read W and C from the drawing. Per PS-1 6.7, what is the verdict?

A. Reject: W is over 3/8 in., so C must be 1/32 in. or less
B. Accept: W is 3/8 in., C is 1/16 in., at the 1/16 in. limit
C. Reject: C is 1/16 in. and exceeds the limit
D. Accept: W is 1/2 in., limit 1/8 in.

![CX-03 convexity drill](../images/diagrams/ch06-cx-03.png)

*Figure for Question 6-15.*

**6-15.** Read W and C from the drawing. Per PS-1 6.7, what is the verdict?

A. Reject: W is 3/8 in. (limit 1/16 in.), and C is 3/32 in.
B. Accept: W is over 3/8 in., so the limit is 1/8 in.
C. Accept: C is 3/32 in., under 1/8 in.
D. Reject: C is 1/8 in.

![CX-04 convexity drill](../images/diagrams/ch06-cx-04.png)

*Figure for Question 6-16.*

**6-16.** Read W and C from the drawing. Per PS-1 6.7, what is the verdict?

A. Reject: C is 3/32 in., over the 1/16 in. limit
B. Reject: W is 1/2 in. and C is 1/8 in.
C. Accept: W is 7/16 in., limit 1/8 in., C is 3/32 in.
D. Accept: W is 3/8 in., limit 1/16 in.

![CX-05 convexity drill](../images/diagrams/ch06-cx-05.png)

*Figure for Question 6-17.*

**6-17.** Read W and C from the drawing. Per PS-1 6.7, what is the verdict?

A. Accept: W is 1/2 in., limit 3/16 in.
B. Reject: W is 1/2 in., limit 1/8 in., C is 5/32 in.
C. Accept: C is 5/32 in., which rounds to 1/8 in.
D. Reject: W is 3/4 in., limit 1/16 in.

![CX-06 convexity drill](../images/diagrams/ch06-cx-06.png)

*Figure for Question 6-18.*

**6-18.** Read W and C from the drawing. Per PS-1 6.7, what is the verdict?

A. Accept: W is 3/4 in., limit 1/8 in., C is 1/8 in.
B. Reject: W is over 3/4 in., so the limit is 1/16 in.
C. Reject: C equals the limit, and the limit must not be reached
D. Accept: W is 3/4 in., limit 3/16 in., C is 5/32 in.

![CX-07 convexity drill](../images/diagrams/ch06-cx-07.png)

*Figure for Question 6-19.*

**6-19.** Read W and C from the drawing. Per PS-1 6.7, what is the verdict?

A. Accept: W is 3/4 in., so the third row applies and the limit is 3/16 in.
B. Accept: C is 1/8 in., at the limit
C. Reject: C is 3/16 in.
D. Reject: W is 3/4 in., limit 1/8 in., C is 5/32 in.

![CX-08 convexity drill](../images/diagrams/ch06-cx-08.png)

*Figure for Question 6-20.*

**6-20.** Read W and C from the drawing. Per PS-1 6.7, what is the verdict?

A. Reject: W is 3/4 in., limit 1/8 in., C is 5/32 in.
B. Reject: C is 3/16 in., at the limit
C. Accept: W is 13/16 in., limit 3/16 in., C is 5/32 in.
D. Accept: W is 7/8 in., limit 1/4 in.

![CX-09 convexity drill](../images/diagrams/ch06-cx-09.png)

*Figure for Question 6-21.*

**6-21.** What convexity C does the drawing show?

A. 3/16 in.
B. 1/8 in.
C. 5/32 in.
D. 7/8 in.

![CX-10 convexity drill](../images/diagrams/ch06-cx-10.png)

*Figure for Question 6-22.*

**6-22.** Read W and C from the drawing. Per PS-1 6.7, by how much does the convexity exceed the limit, if at all?

A. It does not exceed the limit
B. 3/32 in.
C. 1/16 in.
D. 1/32 in.

![SZ-01 fillet size drill](../images/diagrams/ch06-sz-01.png)

*Figure for Question 6-23.*

**6-23.** The nominal size is shown in the box. Read both legs. What is the size of this fillet and the verdict on size?

A. 1/4 in.; reject, 1/16 in. under nominal
B. 3/8 in.; accept, oversize
C. 5/16 in.; accept, equal to nominal
D. 5/16 in.; reject, the legs must exceed nominal

![SZ-02 fillet size drill](../images/diagrams/ch06-sz-02.png)

*Figure for Question 6-24.*

**6-24.** The nominal size is shown in the box. Read both legs. Per PS-1 6.6, what is the verdict on size?

A. Accept: the horizontal leg is 3/8 in., equal to nominal
B. Reject: the size is 1/4 in., which is 1/8 in. under nominal
C. Accept: the average leg is 5/16 in., only 1/16 in. under
D. Accept if the undersize is not within 2 in. of an end

![SZ-03 fillet size drill](../images/diagrams/ch06-sz-03.png)

*Figure for Question 6-25.*

**6-25.** The nominal size is shown in the box. Read both legs. What is the verdict on size?

A. Reject: the legs are unequal
B. Size 3/8 in.; accept, 1/8 in. oversize
C. Size 1/4 in.; accept, equal to nominal; the longer leg is acceptable oversize per PS-1 6.6(c)
D. Size 5/16 in.; accept, the average of the legs

![SZ-04 fillet size drill](../images/diagrams/ch06-sz-04.png)

*Figure for Question 6-26.*

**6-26.** The nominal size is shown in the box. Read both legs. Per PS-1 6.6, which statement is correct about this section?

A. It is acceptable without condition, because the vertical leg equals nominal
B. It is 1/16 in. under nominal, so it is acceptable only if total undersize is no more than 10% of the weld length and none is within 2 in. of either end
C. It is rejected outright, because any undersize is rejected
D. It is 1/8 in. under nominal and is rejected

![SZ-05 fillet size drill](../images/diagrams/ch06-sz-05.png)

*Figure for Question 6-27.*

**6-27.** The nominal size is shown in the box. What is the measured size of this fillet, and how does it compare with nominal?

A. 7/16 in.; 1/16 in. under nominal
B. 9/16 in.; 1/16 in. over nominal
C. 1/2 in.; equal to nominal (average of the legs)
D. 7/16 in.; 1/8 in. under nominal

![SZ-06 concave fillet drill](../images/diagrams/ch06-sz-06.png)

*Figure for Question 6-28.*

**6-28.** The box gives the nominal size and the measured legs. Read the actual throat. Per PS-1 6.7, what is the verdict?

A. Reject: the actual throat is less than 5/16 in.
B. Accept: the legs are 7/16 in., larger than nominal
C. Reject: concave fillets are not acceptable
D. Accept: the actual throat is 1/4 in., more than the 0.221 in. required

![SZ-07 concave fillet drill](../images/diagrams/ch06-sz-07.png)

*Figure for Question 6-29.*

**6-29.** The box gives the nominal size and the measured legs. Read the actual throat. Per PS-1 6.7, what is the verdict?

A. Accept: the legs are 7/16 in., 1/16 in. oversize
B. Accept: the actual throat is 1/4 in., close enough to 0.265 in.
C. Reject: the legs exceed nominal by more than 1/16 in.
D. Reject: the actual throat is 7/32 in. (0.219 in.), less than the 0.265 in. required

![SZ-08 concave fillet drill](../images/diagrams/ch06-sz-08.png)

*Figure for Question 6-30.*

**6-30.** The box gives the nominal size and the measured legs. Read the actual throat. Per PS-1 6.7, what is the verdict?

A. Reject: the actual throat is 11/32 in. (0.344 in.), less than the 0.354 in. required
B. Accept: the actual throat is 3/8 in., more than 0.354 in.
C. Accept: the legs are 9/16 in., larger than nominal
D. Reject: the actual throat is 5/16 in.

**6-31.** A 12 in. fillet weld has undercut 1/32 in. deep along 6 in. of one toe and no other discontinuities. Per PS-1 6.4, the undercut is:

A. rejected, because it is more than 1 in. long in 12 in.
B. acceptable, because undercut up to 1/32 in. deep is allowed at any length
C. acceptable only if it is not within 2 in. of an end
D. rejected, because more than 10% of the weld length is affected

**6-32.** Undercut depth is measured from:

A. the weld face to the bottom of the groove
B. the root of the weld to the toe
C. the base-metal surface beside the groove to the bottom of the groove
D. the top edge of the groove to the weld face

**6-33.** Per PS-1 2.5, "1 in. in any 12 in." of weld means the 1 in. limit applies to:

A. every 12 in. window that can be placed anywhere on the weld
B. the first 12 in. of the weld only
C. each separate 12 in. section marked from the start of the weld
D. the whole weld, divided by 12

**6-34.** A single spot of undercut on a 24 in. fillet is 5/64 in. deep and 1/4 in. long. Per PS-1 6.4, the weld is:

A. acceptable, because 1/4 in. is less than 1 in. in 12 in.
B. acceptable, because 5/64 in. rounds to 1/16 in.
C. rejected, because the undercut is deeper than 1/16 in.
D. acceptable only if no other undercut lies in the same 12 in. window

![UC-01 undercut depth drill](../images/diagrams/ch06-uc-01.png)

*Figure for Question 6-35.*

**6-35.** Read the undercut depth from the drawing. Which statement agrees with PS-1 6.4?

A. 3/32 in.; rejected at any length
B. 1/32 in.; acceptable at any length
C. 1/16 in.; rejected at any length
D. 1/16 in.; acceptable only if undercut of this depth totals 1 in. or less in any 12 in. of weld

![UC-02 undercut depth drill](../images/diagrams/ch06-uc-02.png)

*Figure for Question 6-36.*

**6-36.** Read the undercut depth from the drawing. Per PS-1 6.4, this undercut is:

A. acceptable only if it totals 1 in. or less in any 12 in.
B. acceptable at any length; its depth is 1/32 in.
C. rejected; its depth is 1/16 in.
D. rejected; any undercut is rejected

![UC-03 undercut depth drill](../images/diagrams/ch06-uc-03.png)

*Figure for Question 6-37.*

**6-37.** Read the undercut depth from the drawing. Per PS-1 6.4, this undercut is:

A. acceptable if it is less than 1 in. long
B. rejected at any length; its depth is 3/32 in.
C. acceptable at any length; its depth is 1/32 in.
D. rejected only if it is longer than 1 in. in any 12 in.

![UC-04 undercut map drill](../images/diagrams/ch06-uc-04.png)

*Figure for Question 6-38.*

**6-38.** The drawing shows undercut along a 12 in. fillet, with depths labeled. Per PS-1 6.4, what is the verdict?

A. Reject: total undercut is 3-3/4 in., over 1 in.
B. Reject: the 1/32 in. undercut is 3 in. long
C. Accept: the 1/16 in. undercut is only 1/2 in. long
D. Accept: the 1/16 in. undercut totals 3/4 in.; the 1/32 in. undercut is acceptable at any length

![UC-05 undercut map drill](../images/diagrams/ch06-uc-05.png)

*Figure for Question 6-39.*

**6-39.** The drawing shows undercut along a 12 in. fillet, with depths labeled. Per PS-1 6.4, what is the verdict?

A. Accept: each 1/16 in. segment is under 1 in. long
B. Accept: the 1/32 in. segment is acceptable at any length
C. Reject: the 1/16 in. undercut totals 1-1/4 in. in 12 in.
D. Reject: the total of all undercut is 3-1/4 in.

![UC-06 undercut map drill](../images/diagrams/ch06-uc-06.png)

*Figure for Question 6-40.*

**6-40.** The drawing shows undercut along an 18 in. fillet, with depths labeled. Per PS-1 6.4, what is the verdict?

A. Reject: a 12 in. window from 6 in. to 18 in. holds 1-1/4 in. of 1/16 in. undercut
B. Accept: the first 12 in. holds only 3/4 in. of 1/16 in. undercut
C. Accept: the 1/16 in. undercut totals 1-1/4 in., under 10% of 18 in.
D. Reject: the 1/32 in. undercut is 2 in. long

![UC-07 undercut map drill](../images/diagrams/ch06-uc-07.png)

*Figure for Question 6-41.*

**6-41.** The drawing shows undercut along a 24 in. fillet, with depths labeled. Per PS-1 6.4, what is the verdict?

A. Reject: the 1/16 in. undercut totals 2 in. on the weld
B. Reject: the first 12 in. holds 4 in. of undercut
C. Accept: no 12 in. window holds more than 1 in. of 1/16 in. undercut
D. Accept: undercut is judged only in the first 12 in.

![UC-08 undercut map drill](../images/diagrams/ch06-uc-08.png)

*Figure for Question 6-42.*

**6-42.** The drawing shows undercut along a 12 in. fillet, with depths labeled. Per PS-1 6.4, what is the verdict?

A. Reject: one segment is 3/32 in. deep, over 1/16 in.
B. Accept: the total undercut is 2-1/4 in., but most is 1/32 in. deep
C. Accept: the deep segment is only 1/4 in. long, under 1 in.
D. Reject: the 1/32 in. undercut is over 1 in. long

**6-43.** A fillet weld is 30 in. long. Per PS-1 6.6(a), what is the most accumulated length that may be 1/16 in. under nominal size?

A. 1 in.
B. 3 in.
C. 2-1/2 in.
D. 6 in.

**6-44.** A 36 in. fillet weld, nominal 3/8 in., measures 1/4 in. over a 1/2 in. length near its center. Everything else is full size. Per PS-1 6.6, the weld is:

A. acceptable, because 1/2 in. is less than 10% of 36 in.
B. acceptable, because the undersize is not within 2 in. of an end
C. acceptable only if the drawing allows it
D. rejected, because the weld is more than 1/16 in. under nominal

**6-45.** A 20 in. fillet weld is 1/16 in. undersize from 1/2 in. to 1-1/2 in. from one end. Nowhere else is undersize. Per PS-1 6.6, the weld is:

A. rejected, because undersize is not permitted within 2 in. of either end
B. acceptable, because 1 in. is less than 10% of 20 in.
C. acceptable, because the undersize is only 1/16 in.
D. rejected, because more than 1 in. of undersize is never allowed

![US-01 undersize map drill](../images/diagrams/ch06-us-01.png)

*Figure for Question 6-46.*

**6-46.** The drawing shows the undersize zones on a fillet weld. Per PS-1 6.6, what is the verdict?

A. Reject: there are two separate undersize zones
B. Reject: the undersize totals more than 1 in.
C. Accept only if each zone is shorter than 1/2 in.
D. Accept: 1-1/2 in. total, under the 2 in. allowed, and none in the end zones

![US-02 undersize map drill](../images/diagrams/ch06-us-02.png)

*Figure for Question 6-47.*

**6-47.** The drawing shows the undersize zones on a fillet weld. Per PS-1 6.6, what is the verdict?

A. Accept: each zone is only 1/16 in. under
B. Accept: neither zone is within 2 in. of an end
C. Reject: the undersize totals 2-1/2 in., over the 2 in. allowed
D. Reject: one zone is 1-1/2 in. long

![US-03 undersize map drill](../images/diagrams/ch06-us-03.png)

*Figure for Question 6-48.*

**6-48.** The drawing shows the undersize zone on a fillet weld. Per PS-1 6.6, what is the verdict?

A. Accept: 1 in. is under the 1.6 in. allowed
B. Reject: the undersize lies within 2 in. of the end
C. Accept: the zone is only 1/16 in. under
D. Reject: the undersize is more than 1/16 in.

![US-04 undersize map drill](../images/diagrams/ch06-us-04.png)

*Figure for Question 6-49.*

**6-49.** The drawing shows the undersize zone on a fillet weld. Per PS-1 6.6, what is the verdict?

A. Reject: the undersize equals 10%, and 10% is not allowed
B. Reject: the zone is within 2 in. of an end
C. Reject: undersize is never acceptable on a weld under 12 in. long
D. Accept: 1 in. of 1/16 in. undersize on a 10 in. weld is exactly the 10% allowed

![US-05 undersize map drill](../images/diagrams/ch06-us-05.png)

*Figure for Question 6-50.*

**6-50.** The drawing shows the undersize zones on a fillet weld. Per PS-1 6.6, what is the verdict?

A. Accept: 2 in. total is under the 2.4 in. allowed
B. Reject: the zone near the right end lies within 2 in. of the end
C. Accept: both zones are only 1/16 in. under
D. Reject: the undersize totals more than 10% of the weld length

![US-06 undersize map drill](../images/diagrams/ch06-us-06.png)

*Figure for Question 6-51.*

**6-51.** The drawing shows the undersize zone on a fillet weld. Per PS-1 6.6, what is the verdict?

A. Reject: the zone is 1/8 in. under nominal
B. Accept: the zone is only 1/2 in. long, under the 1.8 in. allowed
C. Accept: the zone is not within 2 in. of an end
D. Reject: the zone is longer than 1/4 in.

![ID-01 identification drill](../images/diagrams/ch06-id-01.png)

*Figure for Question 6-52.*

**6-52.** Identify the condition at the lower toe and give the PS-1 verdict.

A. Excessive convexity; judge by PS-1 6.7
B. Undercut; judge by PS-1 6.4
C. Overlap; rejected per PS-1 6.10
D. Oversize leg; acceptable per PS-1 6.6(c)

![ID-02 identification drill](../images/diagrams/ch06-id-02.png)

*Figure for Question 6-53.*

**6-53.** Identify the condition at the weld stop and give the PS-1 verdict.

A. A crater crack; rejected per PS-1 6.1
B. A normal weld stop; acceptable
C. An unfilled crater; rejected per PS-1 6.3
D. Surface porosity; judge by PS-1 6.5

![ID-03 identification drill](../images/diagrams/ch06-id-03.png)

*Figure for Question 6-54.*

**6-54.** Identify the condition at the weld stop and give the PS-1 verdict.

A. A star (crater) crack in an unfilled crater; rejected per PS-1 6.1, and the crater also fails 6.3
B. An unfilled crater only; acceptable if it is less than 1/16 in. deep
C. Ripple marks; acceptable
D. A crater crack; acceptable if each leg is under 1/32 in.

![ID-04 identification drill](../images/diagrams/ch06-id-04.png)

*Figure for Question 6-55.*

**6-55.** Identify the line along the bead and give the PS-1 verdict.

A. Ripple marks; acceptable
B. Undercut along the centerline; judge by PS-1 6.4
C. A transverse crack; rejected per PS-1 6.1
D. A longitudinal (centerline) crack; rejected per PS-1 6.1

**6-56.** Why is overlap rejected at any size?

A. It always makes the weld undersize
B. The unfused lip forms a sharp notch at the toe and can hide incomplete fusion
C. It increases the face width beyond the PS-1 6.7 table
D. It is a form of undercut deeper than 1/16 in.

**6-57.** In the replica routine in this chapter, what should you do FIRST after reading the replica number?

A. Measure convexity
B. Read the question for the nominal size, weld length and governing clause, and write the nominal down
C. Measure the undercut depth at the deepest spot
D. Measure both legs

**6-58.** A fillet weld passes every visual check except for a crack 1/32 in. long at one toe. Per PS-1, the weld is:

A. acceptable, because cracks under 1/16 in. are not counted
B. acceptable if the crack is not within 2 in. of an end
C. rejected, because no crack of any size is acceptable
D. rejected only if the crack is linear

**6-59.** A fillet weld has full size along its length, convexity within the PS-1 6.7 limit, and 1/32 in. undercut along 4 in. At the final stop there is a shallow, unfilled crater with no crack. Per PS-1, the verdict is:

A. accept, because the crater has no crack
B. accept, because the undercut is within 6.4(a)
C. reject per PS-1 6.4, because the undercut is over 1 in. long
D. reject per PS-1 6.3, because craters must be filled to the full cross-section

**6-60.** When taking a leg reading with a fillet weld gauge on a replica, which practice is correct?

A. Hold the blade square across the weld with the gauge seated on the member and the blade tip on the true toe
B. Tilt the gauge along the weld so the blade touches more of the face
C. Seat the gauge on the weld face and read where the blade meets the base metal
D. Take one reading at the middle of the weld; the ends are not checked for size
