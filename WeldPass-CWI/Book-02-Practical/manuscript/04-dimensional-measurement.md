<!-- drafting-notes
Ch 4: Dimensional Measurement — measuring and recording Part B dimensions.
All original content — no AWS D1.1 / BOS / acceptance-value text reproduced.
Gauge cross-references point only to Ch 2 by name (no manufacturer specs).
Acceptance values in worked examples come from "the WeldPass Sample Specification
in this book" (generic framing) or are labeled [VERIFY]; never stated as real-
standard limits. [VERIFY] tags on: spec-limit figures used in examples (as
explicitly flagged), effective-throat formula, Part B report-form requirements.
Worked examples use 5 original invented scenarios with explicit arithmetic.
35 drill Qs, correct-answer spread: A×9, B×8, C×9, D×9 — no letter >26%.
Q correct answers: A(Q2,Q4,Q7,Q9,Q10,Q18,Q23,Q27,Q32), B(Q1,Q6,Q14,Q16,Q20,Q24,Q29,Q33),
C(Q3,Q19,Q22,Q26,Q28,Q30,Q31,Q34,Q35), D(Q5,Q8,Q11,Q12,Q13,Q15,Q17,Q21,Q25).
NOTE: letter spread VERIFIED from answer key below — A×9, B×8, C×9, D×9.
Comment stripped at build.
-->

\newpage

# Chapter 4 · Dimensional Measurement — Reading the Number and Recording It

Chapter 3 taught you to name a discontinuity. Chapter 2 taught you which gauge to pick up.
This chapter closes the loop: you now have a named discontinuity and a gauge in your hand.
Chapter 4 teaches you how to get the correct number from that gauge, what that number means,
and how to write it on the report so the accept/reject call is traceable. Part B does not
award partial credit for getting close — the number has to be right.

Each section covers one measurement type: what it means geometrically, which gauge you use
(cross-reference to Chapter 2), the exact steps to set the gauge and read the scale, and how
to record the result. Worked examples with invented numbers follow the teaching sections so
you can see the full decision chain from raw gauge reading to accept/reject.

## 4.1 Fillet Weld Measurements — Leg, Throat, Convexity, and Concavity

### Fillet Leg Size

**what it is.** The fillet leg is the distance measured along the face of one base-metal
plate from the root of the fillet to the weld toe on that plate. An equal-leg fillet has two
legs of the same length. The leg size is the primary sizing dimension called out on an
engineering drawing — "a 3/8 in fillet" means a 3/8 in leg on each plate.

**gauge to use.** Multi-blade fillet gauge (see Ch 2.1). For continuous-reading measurement,
the skew-T gauge or bridge cam leg arm may be used.

**step-by-step read.**
1. Fan out the blade set. Start with the blade you estimate to be closest to the visible
   leg size.
2. Fit the blade into the fillet corner with the blade's two legs contacting each plate
   and the hypotenuse facing the weld face.
3. Check for rocking (blade too large — gaps at the root) or toe-gapping (blade too small —
   gaps at the toes). Both are wrong.
4. The correct blade sits flush at both toes and flat against the weld face with zero gap
   everywhere. The blade's label is the leg size.
5. If no blade fits perfectly, bracket — the leg is between the largest flush blade and the
   smallest rocking blade.

**how to record it.** Write the leg size in the "Weld Size" column of the report form, with
the unit (in or mm). If it brackets, record both boundary values and note "between X and Y."

**memory hook.** **Blade flush at toes and face = correct leg. Rock or gap = wrong blade.**

---

### Actual Throat vs. Theoretical Throat

**what it is.** For an equal-leg fillet, the **theoretical throat** is the shortest distance
from the root to the face of the weld, calculated as: theoretical throat = leg × 0.707
[VERIFY effective-throat formula]. This assumes a flat face connecting the two toes. The
**actual throat** (sometimes called the effective throat for a convex weld) is the measured
shortest distance from the root to the actual weld face, which may be longer if the weld is
convex, or shorter if the weld is concave.

**gauge to use.** Skew-T gauge (flipped to the throat-reading face) or a calculated value
from the measured leg.

**step-by-step read.**
1. Measure the leg size using the blade gauge as above.
2. If the spec requires theoretical throat only: multiply the leg by 0.707 [VERIFY].
3. If the spec requires actual throat: use the skew-T gauge throat-reading position, seating
   the tool so one arm contacts the root and the other reads the face, or use a caliper to
   measure directly to the deepest weld-face point.

**how to record it.** Enter "Theoretical throat = X in" or "Actual throat = Y in" in the
report, stating which was measured and how. Flag which value the spec is comparing against.

**memory hook.** **Theoretical = leg × 0.707. Actual = what you measure root-to-face.**

---

### Convexity and Concavity

**what it is.** Convexity is the distance the weld face crowns above the straight line
connecting the two toes of the fillet. Concavity is the distance the weld face dips below
that same line. Both are measured in the direction perpendicular to the toe-to-toe line.

**gauge to use.** Skew-T gauge (see Ch 2.1), straight-edge method, or bridge cam gauge
(crown function). The skew-T straight edge bridges both toes; the gap between the edge and
the weld face at its highest point (for convexity) or deepest point (for concavity) is the
measurement.

**step-by-step read (convexity).**
1. Orient the skew-T or straight edge so it bridges both toes of the fillet without
   touching the weld face in the middle.
2. Read the scale where the gap between the straight edge and the weld face is largest. That
   gap is the convexity dimension.
3. Verify the gauge is not rocking on the toes (which would give a false reading).

**step-by-step read (concavity).**
1. Place the concave reference face of the skew-T gauge against the fillet face so the
   curved reference presses against the two toes.
2. The gap between the concave reference and the weld surface at the deepest point is the
   concavity dimension.

**how to record it.** Enter "Convexity = X in" or "Concavity = Y in" in the report. Note
whether the measurement is at the midpoint of the weld or at the worst-case location.

**memory hook.** **Convexity = gap above the toe-to-toe line. Concavity = gap below it.**

---

## 4.2 Groove Weld Measurements — Reinforcement, Face vs. Root

### Weld Reinforcement Height

**what it is.** On a completed groove weld, the weld crown sits slightly above the surrounding
base metal surface. That extra metal is **weld reinforcement**. Specifications set both a
minimum (to ensure full fill) and a maximum (to prevent the toe-stress-concentration problems
described in Ch 3). Reinforcement is always measured as the height of the crown above the
adjacent base metal surface — not from the root.

**gauge to use.** Bridge cam gauge (crown-height function) or V-WAC gauge (reinforcement
arm). See Ch 2.4 and 2.3.

**step-by-step read (bridge cam).**
1. Place the bridge foot flat on the base metal surface on both sides of the weld crown.
   Both feet must contact the base metal — not the weld.
2. Lower the center rod until the probe tip contacts the highest point of the weld crown.
3. Read the scale on the center rod at the reference line on the gauge body. That number is
   the reinforcement height.
4. Double-check: neither foot is resting on the weld metal. If the weld bead is very wide,
   reposition the gauge to find the widest side clearance.

**how to record it.** Enter "Reinforcement = X in (face)" or "Reinforcement = Y in (root)"
as applicable. Both face and root reinforcement must be within spec limits.

**memory hook.** **Feet on base metal, rod to crown — height above the plate is the number.**

---

### Face Reinforcement vs. Root Reinforcement

**what it is.** On a full-penetration groove weld, the weld metal appears on both sides of
the joint. The **face reinforcement** is the crown visible on the top (face) side; the
**root reinforcement** is the bead visible on the bottom (root) side — sometimes called
the root bead crown. Both can be above the base metal surface, and both have their own
specification limits. Root reinforcement may also be negative (root concavity, see Ch 3).

**gauge to use.** Same gauges as face reinforcement. For root reinforcement, position the
gauge on the root surface with the bridge foot contacting the root side base metal.

**step-by-step read.** Same procedure as face reinforcement above, but with the specimen
flipped or the gauge applied to the root side. Confirm you are measuring crown height above
the root-side base metal surface — not the face-side reference.

**how to record it.** Use separate rows or labeled entries for face and root reinforcement on
the report form. Mix-ups (reporting a face measurement as root) are a common error.

**memory hook.** **Face crown from the top; root crown from the bottom. Both have limits.**

---

## 4.3 High-Low / Misalignment

**what it is.** High-low (also written "hi-lo") is the step between the inner surfaces of
two pieces being joined at a butt joint. If one piece stands higher than the other on the
inside, the difference is the misalignment. On pipe, this is measured at the bore; on plate,
at the facing surfaces. Specifications typically limit hi-lo to a fraction of the base-metal
thickness, because misalignment concentrates stress at the root regardless of weld quality.

**gauge to use.** Hi-Lo gauge (see Ch 2.2). The bridge cam gauge can also read surface
misalignment (the bridge foot rocks when one side is higher — see Ch 2.4).

**step-by-step read (Hi-Lo gauge).**
1. Straddle the joint from the outside. The fixed reference face contacts the higher piece.
2. Slide the pin down until it contacts the lower piece. Do not force the pin — seat it
   snugly.
3. Read the scale on the pin at the reference line on the gauge body. That distance is the
   hi-lo dimension.
4. Take readings at several clock positions around a pipe joint (at least four), or at
   multiple points along a plate butt joint, because hi-lo is often not uniform.

**how to record it.** Record the maximum hi-lo reading, the location (clock position on pipe,
or station along plate), and whether the measurement was taken from the ID or OD side.

**memory hook.** **Pin drops to the low side — the scale tells you how far. Maximum matters.**

---

## 4.4 Undercut Depth and Underfill Depth

### Undercut Depth

**what it is.** Undercut is the groove melted into the base metal along the weld toe.
Depth is the critical measurement — the gauge reads how far below the base metal surface
the bottom of the groove lies. This was introduced in Ch 3; the measurement procedure was
started in Ch 2. Chapter 4 adds the recording discipline.

**gauge to use.** Undercut gauge or bridge cam gauge depth-probe function (see Ch 2.3 and 2.4).

**step-by-step read.**
1. Seat the base of the undercut gauge flat on the base metal surface adjacent to the toe.
   The base must not rest on the weld metal or on the raised edge of any overlap.
2. Lower the probe tip until it contacts the bottom of the deepest point in the undercut
   groove. Do not tilt the gauge.
3. Read the dial or ruled stem. That value is the undercut depth at this location.
4. Walk the gauge along the length of the undercut to find the maximum depth. The maximum
   is what the spec is compared against.

**how to record it.** Enter "Undercut depth (max) = X in" with the location noted. If
undercut appears on both toes, measure and record each independently.

**memory hook.** **Base flat, probe deepest point, walk the length — max depth is the call.**

---

### Underfill Depth

**what it is.** Underfill is the opposite of reinforcement — the weld crown sits below the
base metal surface. The measurement is the maximum depth of the depression below the adjacent
base metal reference surface, measured perpendicular to that surface.

**gauge to use.** Straight edge (steel rule or bridge cam bridge foot) plus a depth gauge or
the bridge cam center rod used in reverse. With the bridge foot spanning the weld, if the
weld surface is below the foot, the rod reads the underfill depth downward instead of upward.

**step-by-step read.**
1. Place the straight edge (or bridge foot) across the weld so it contacts the base metal
   on each side. The weld face should be below the straight edge if underfill is present.
2. Lower the probe to the lowest visible point on the weld face.
3. Read the gap between the straight edge and the lowest weld surface point. That is the
   underfill depth.

**how to record it.** Enter "Underfill = X in (face)" or "Underfill = Y in (root)" as
applicable. Underfill is always a positive number even though it represents a deficit.

**memory hook.** **Straight edge bridges the gap — the drop below the plate is the underfill.**

---

## 4.5 Length and Accumulated Length of Discontinuities

**what it is.** Many spec limits for porosity, undercut, and overlap are expressed not only
in terms of a single dimension (depth or diameter) but also in terms of **length** — how far
a continuous run extends along the weld — and **accumulated length** — the total of all
individual runs within a defined zone length (for example, within any 12 in of weld). These
two parameters control the total extent of damage along the joint.

**gauge to use.** Steel rule or pocket scale for individual run length. For accumulated
length, mark each run's start and end with a felt-tip pen and measure each segment, then
add the segments.

**step-by-step read (single run).**
1. Place the rule along the toe (or along the weld for porosity extent).
2. Note the start and end of the continuous indication.
3. Measure the distance between those two marks. That is the run length.

**step-by-step read (accumulated length).**
1. Define the measurement zone per the spec (e.g., any 12 in of weld length).
2. Within that zone, measure the length of each individual indication.
3. Sum all individual lengths. The sum is the accumulated length for that zone.
4. If the weld is shorter than the zone length, the entire weld length is the zone.

**how to record it.** Enter "Undercut length = X in at weld toe A, Y in at weld toe B;
accumulated in 12 in zone = Z in." Always state the zone length used.

**memory hook.** **Length is the run. Accumulated is the sum of runs in the zone. Both count.**

---

## Worked Measurement Examples

The five examples below use invented numbers and the WeldPass Sample Specification limits
for illustration. In each case the limit stated is from that sample specification and must
not be taken as a real code requirement [VERIFY all limits against your governing document].

---

### Example 1 — Fillet Leg and Convexity, Groove Weld Fillet Return

An inspector examines a fillet weld return at the end of a groove weld. The required leg size
per the drawing is 5/16 in. The multi-blade gauge shows the 5/16 in blade sits flush at both
toes with no gap at the face. The 3/8 in blade rocks at the root. **Leg reading = 5/16 in.**

Next, convexity is checked. The skew-T gauge bridges the two toes and the scale reads 3/32 in
of crown above the toe-to-toe line. The sample spec limit for convexity is 3/16 in [VERIFY].

Check: 3/32 in = 0.094 in; spec limit = 3/16 in = 0.188 in. 0.094 < 0.188.
**Result: Leg accept (equals minimum); convexity accept (0.094 in < 0.188 in limit).**

---

### Example 2 — Groove Weld Face Reinforcement

A groove weld on a 3/8 in thick plate is measured for face reinforcement. The bridge cam
bridge foot contacts the base metal on each side. The center rod reads 7/32 in. The sample
spec permits face reinforcement between 0 in and 3/16 in (0.188 in) for this plate thickness
[VERIFY].

Check: 7/32 in = 0.219 in. The spec maximum is 3/16 in = 0.188 in. 0.219 > 0.188.
**Result: Reject — face reinforcement of 0.219 in exceeds the 0.188 in maximum.**

Record: "Face reinforcement = 7/32 in (0.219 in); limit = 3/16 in (0.188 in). REJECT."

---

### Example 3 — Hi-Lo at a Plate Butt Joint

A plate-to-plate butt joint is measured at three stations along its length with the Hi-Lo
gauge. Readings are: Station 1 = 1/16 in, Station 2 = 3/32 in, Station 3 = 1/16 in. The
sample spec limit for hi-lo on this joint is 1/8 in (0.125 in) [VERIFY].

Maximum reading = 3/32 in = 0.094 in. Spec limit = 1/8 in = 0.125 in. 0.094 < 0.125.
**Result: Accept — maximum hi-lo of 3/32 in is within the 1/8 in limit.**

Record: "Hi-lo (max) = 3/32 in at Station 2; limit = 1/8 in. ACCEPT."

---

### Example 4 — Undercut Depth and Length

A fillet weld specimen shows undercut at the weld toe on the horizontal plate. The undercut
gauge is walked along the toe. Maximum depth reading = 5/64 in (0.078 in). The sample spec
limit for undercut depth is 1/32 in (0.031 in) for this weld type [VERIFY].

Check: 0.078 in > 0.031 in. The maximum depth exceeds the limit.
**Result: Reject — undercut depth of 5/64 in (0.078 in) exceeds the 1/32 in limit.**

The inspector also measures the undercut run length: 1-7/8 in continuous. Even though the
length would be within the accumulated-length limit (3 in per 12 in of weld [VERIFY]), the
depth rejection stands. Both criteria must be met; failing either makes it reject.

---

### Example 5 — Accumulated Porosity Length in a Zone

A Class 1 groove weld face shows three separate clusters of porosity. Using a rule, the inspector
measures the extent of each cluster: Cluster A = 1/2 in, Cluster B = 3/8 in, Cluster C =
7/16 in. All three clusters fall within the same 12 in zone. The sample spec limits
Class 1 accumulated porosity extent to 1 in per 12 in of weld length [VERIFY].

Arithmetic: 1/2 + 3/8 + 7/16 = 8/16 + 6/16 + 7/16 = 21/16 in = 1-5/16 in = 1.313 in.
Spec limit = 1 in = 1.000 in. 1.313 > 1.000.
**Result: Reject — accumulated extent of 1-5/16 in exceeds the 1 in Class 1 zone limit, even
though every individual pore and every 1 in count check passed.**

The inspector also checks individual cluster sizes against the individual-pore diameter limit
separately — accumulated length and individual size are two different criteria.

\newpage

## Chapter 4 Drill

**Q1.** The leg of a fillet weld is defined as the distance measured:
A. Perpendicular to the weld face from root to face midpoint
B. Along one base-metal plate from the root to the weld toe on that plate
C. Across the weld throat from the root to the crown
D. Along the hypotenuse of the weld cross-section from toe to toe

**Q2.** When using the multi-blade fillet gauge, which sign tells you that the selected blade is too large for the fillet?
A. The blade rocks at the root — it gaps away from the root corner
B. The blade gaps at both weld toes while sitting flat at the root
C. The blade extends above the weld face on one side
D. The blade fits flush at one toe but not the other

**Q3.** The theoretical throat of an equal-leg fillet weld with a 1/2 in leg is:
A. 1/2 in
B. 5/8 in
C. Approximately 0.354 in (1/2 × 0.707) [VERIFY]
D. 1/4 in

**Q4.** An inspector finds that the 3/8 in blade sits flush and the 7/16 in blade rocks on a fillet weld. The correct record entry is:
A. "Leg = 3/8 in" — the flush blade defines the leg size
B. "Leg = 7/16 in" — the rocking blade indicates the upper bound
C. "Leg = 13/32 in" — average the two measurements
D. "Leg = 1/4 in" — start from the smallest blade in the set

**Q5.** Convexity on a fillet weld is the distance the weld face:
A. Drops below the root during the welding pass
B. Falls below the minimum required leg dimension
C. Extends beyond the plate edges on either side
D. Rises above the straight line drawn between the two weld toes

**Q6.** To measure fillet convexity with the skew-T gauge, the inspector places the straight-edge arm of the gauge:
A. Inside the fillet corner with the arm pointing toward the root
B. Bridging both weld toes so the arm does not touch the weld face
C. Against the base metal surface at an angle matching the bevel
D. Along the weld crown parallel to the weld axis

**Q7.** Face reinforcement on a groove weld is measured as:
A. The height of the weld crown above the adjacent base metal surface
B. The depth of the crown below the adjacent base metal surface
C. The weld face width from toe to toe
D. The shortest distance from the weld root to the weld face

**Q8.** When using the bridge cam gauge to measure weld reinforcement, both bridge feet must rest on:
A. The weld face surface, straddling the weld crown
B. The outer edge of the heat-affected zone on each side
C. The root side of the specimen simultaneously
D. The base metal surface on each side of the weld, not on the weld metal

**Q9.** Root reinforcement on a full-penetration groove weld specimen is measured from:
A. The root side base metal surface to the highest point of the root bead
B. The face side crown to the root side crown
C. The root of the groove to the face bead crown
D. The root of the groove to the base metal surface on the face side

**Q10.** A candidate confuses face reinforcement with root reinforcement on the report form. The practical risk is:
A. The accepted/rejected values may be compared against the wrong spec limits for each surface
B. No risk — face and root reinforcement use the same limit in all specifications
C. The gauge reading will be automatically corrected by the exam software
D. Root reinforcement is not measured in Part B, so the error doesn't matter

**Q11.** The Hi-Lo gauge measures the step between:
A. The weld crown height on the face side and the root bead height on the root side
B. The groove depth before welding and the finished weld height after welding
C. The weld face crown and the nearest weld toe
D. The inner (root side) surfaces of two pieces joined at a butt joint

**Q12.** When measuring hi-lo on a pipe butt joint, an inspector takes readings at four clock positions and finds: 12 o'clock = 1/16 in, 3 o'clock = 3/32 in, 6 o'clock = 1/16 in, 9 o'clock = 1/8 in. The value recorded on the report is:
A. The average of all four readings (5/64 in)
B. The first reading taken (12 o'clock, 1/16 in)
C. The reading at the 6 o'clock position because pipes are measured from the bottom
D. The maximum reading (9 o'clock, 1/8 in) compared against the spec limit

**Q13.** Why does hi-lo matter structurally, even if the weld is otherwise well made?
A. Misalignment causes the shielding gas to be deflected away from the weld pool
B. Misalignment increases the wire feed rate needed to fill the joint
C. Hi-lo is cosmetic only and has no structural effect on a completed weld
D. It concentrates stress at the root regardless of weld quality, because the load path bends at the step

**Q14.** When walking the undercut gauge along the weld toe to find the worst reading, the inspector is looking for:
A. The highest reinforcement reading along the toe
B. The maximum depth reading — the deepest point along the length of the undercut groove
C. The point where the undercut groove is widest measured across the plate
D. The location where undercut transitions to overlap

**Q15.** An undercut gauge is tilted 20 degrees off vertical while measuring. The most likely effect on the reading is:
A. The reading is doubled because the probe travels a longer arc path
B. The reading is unchanged because the probe self-levels inside the groove
C. The reading is zero because the probe never reaches the groove bottom
D. The reading is falsely shallow because the base lifts off the plate surface, reducing effective probe travel

**Q16.** Underfill depth on a groove weld is measured as the distance:
A. The weld crown rises above the adjacent base metal surface
B. The weld face falls below the adjacent base metal surface at the lowest point
C. From the root of the groove to the first pass crown
D. From the weld face to the root, measuring through the weld cross-section

**Q17.** An inspector places a straight edge across a groove weld and observes that the weld face sits below the straight edge in the center. The condition is:
A. Excess reinforcement — the crown is oversized
B. Root concavity — the root bead is below the root surface
C. Undercut — the base metal was burned away at the toe
D. Underfill — the weld face is below the base metal surface level

**Q18.** For accumulated undercut length, the inspector measures:
A. The total of all individual undercut run lengths within the specified measurement zone
B. The depth of the deepest undercut reading along the entire weld length
C. The product of the maximum depth and maximum length readings multiplied together
D. Only the single longest continuous undercut run

**Q19.** An undercut run measures 3/4 in. Two additional separate runs in the same 12 in zone measure 1/2 in and 5/8 in. The accumulated undercut length in this zone is:
A. 1-1/4 in (the two shorter runs, ignoring the longest)
B. 3/4 in (the longest individual run only)
C. 1-7/8 in (3/4 + 1/2 + 5/8 = 6/8 + 4/8 + 5/8 = 15/8) [check: 3/4=6/8; 1/2=4/8; 5/8=5/8; sum=15/8=1-7/8 in]
D. 2-5/8 in (incorrect; that would be if you doubled the longest)

**Q20.** The sample specification in this book limits accumulated porosity extent to 1 in per 12 in of weld. An inspector finds four pore clusters measuring 1/4 in, 3/8 in, 1/4 in, and 1/8 in within the same 12 in zone. The accumulated extent is:
A. 3/8 in — only the largest cluster counts
B. 1 in (1/4 + 3/8 + 1/4 + 1/8 = 2/8 + 3/8 + 2/8 + 1/8 = 8/8 = 1 in) — exactly at the limit
C. 1-1/8 in — exceeds the limit
D. 7/8 in — if you omit the smallest cluster

**Q21.** After measuring accumulated porosity extent at exactly the spec limit, the inspector's correct call is:
A. Reject — a reading at exactly the limit implies the actual dimension is beyond it
B. Accept pending — request a weld repair to move it below the limit as a precaution
C. Inconclusive — measuring exactly at the limit requires a second gauge for confirmation
D. Accept — a reading at or below the limit meets the spec requirement

**Q22.** The difference between "single run length" and "accumulated length" for undercut is:
A. Single run length is measured in inches; accumulated length is measured in millimeters
B. Single run length is only recorded when undercut exceeds 1 in; accumulated length is always recorded
C. Single run length is the extent of one continuous indication; accumulated length is the total of all individual runs within a defined zone
D. They are the same measurement recorded in two different columns for redundancy

**Q23.** During an exam, a candidate measures weld reinforcement with the bridge cam gauge but places one foot on the weld metal edge instead of the base metal. The reading will most likely be:
A. Falsely low — the foot on the weld raises the bridge reference line, making the rod read less than the actual crown height
B. Falsely high — one foot lower means the rod must extend further to contact the crown
C. Accurate — the gauge self-compensates for foot position
D. Zero — the gauge cannot operate with one foot on the weld

**Q24.** The skew-T gauge is inverted to its concave reference face. An inspector seats it across a fillet weld and observes a gap between the gauge face and the weld surface at the midpoint. This gap represents:
A. Excess convexity — the weld is too high
B. Fillet concavity — the weld face dips below the ideal profile line [VERIFY]
C. Incomplete leg size — the leg is smaller than the gauge reference
D. Correct profile — a small gap on the concave face is the design target

**Q25.** Which tool is most appropriate for measuring the length of a continuous undercut run?
A. Bridge cam gauge set to the bevel-angle function
B. Multi-blade fillet gauge — the blade length matches the undercut length
C. V-WAC gauge set to the porosity-sizing circles
D. Steel rule (pocket scale) placed along the weld toe

**Q26.** A groove weld shows face reinforcement of 1/4 in and root reinforcement of 1/16 in. The sample spec limits both face and root reinforcement to 3/16 in. The correct calls are:
A. Both accept — the average (5/32 in) is within the limit
B. Both reject — any reinforcement beyond 1/8 in is rejectable
C. Face reject (1/4 in > 3/16 in limit); root accept (1/16 in < 3/16 in limit)
D. Face accept (1/4 in is close enough); root reject (1/16 in too thin)

**Q27.** An inspector walks the Hi-Lo gauge around a pipe joint and finds readings of 3/32 in, 1/8 in, 5/32 in, and 3/32 in. The spec limit is 3/16 in. The correct outcome is:
A. Accept — the maximum reading of 5/32 in is below the 3/16 in (6/32 in) limit
B. Reject — the reading at 1/8 in already exceeded the acceptable tolerance
C. Inconclusive — only one reading per joint is permitted
D. Accept — average (10.5/32 in) is below the 3/16 in limit

**Q28.** A fillet weld with a concave face — underfill on the fillet — is structurally concerning because concavity:
A. Adds stress-concentration notches at both toes, identical to the overlap condition
B. Causes the weld crown to interfere with adjacent structural members
C. Reduces the effective throat of the fillet below the design minimum
D. Makes the weld appearance unacceptable, which is always rejectable for aesthetic reasons

**Q29.** An inspector measures the theoretical throat on a 3/8 in equal-leg fillet weld. Using the 0.707 factor [VERIFY], the theoretical throat is approximately:
A. 3/16 in
B. 17/64 in (approximately 0.707 × 0.375 in ≈ 0.265 in, nearest 64th = 17/64 in) [VERIFY]
C. 3/8 in
D. 1/2 in

**Q30.** Which pair of measurements is always recorded separately — one for each side of the joint — on a full-penetration groove weld?
A. Weld leg size and effective throat
B. Hi-lo reading and bevel angle
C. Face reinforcement and root reinforcement
D. Accumulated porosity length and individual pore diameter

**Q31.** On a Part B report form, the "max" notation after a measurement (for example, "undercut depth = 3/64 in max") means:
A. The measurement was taken three times and 3/64 in was the median reading
B. The gauge's maximum measurable range is 3/64 in
C. The reported value is the largest individual reading found along the entire weld inspected
D. The inspector is estimating and believes the value is no more than 3/64 in

**Q32.** A groove weld on a 1/2 in thick plate has face reinforcement measured at 5/32 in. The sample spec limit is 3/16 in for this thickness. The inspector's call is:
A. Accept — 5/32 in (0.156 in) is less than 3/16 in (0.188 in)
B. Reject — any reinforcement on a 1/2 in plate exceeds the limit
C. Accept — 5/32 in equals exactly 3/16 in after rounding
D. Reject — reinforcement must be measured with a caliper, not a bridge cam

**Q33.** An inspector measures undercut depth at four locations: 1/32 in, 3/64 in, 1/64 in, and 3/64 in. The sample spec limit is 1/32 in. Which readings, if any, are rejectable?
A. None — all readings are at or below 1/32 in and therefore acceptable
B. The two readings of 3/64 in — because 3/64 in (0.047 in) is greater than 1/32 in (0.031 in)
C. All four readings — once any undercut is found, the entire length is reject
D. Only the first reading — subsequent readings on the same pass are secondary

**Q34.** For a Part B measurement to be valid, the gauge must be:
A. Held in the dominant hand and read within 30 seconds of contact
B. Calibrated by a certified metrology lab within the previous 30 days
C. Applied in the correct orientation as intended by the gauge design, with all contact surfaces properly seated
D. Used only once per specimen to avoid wear affecting subsequent readings

**Q35.** After completing all gauge readings on a specimen, the last step before signing the report is to:
A. Convert all measurements from inches to millimeters for international consistency
B. Photograph the specimen to document each measurement location
C. Compare every recorded measurement to the corresponding spec limit and make the accept/reject call for each
D. Average all accept measurements and all reject measurements to produce a single final score

\newpage

### Answer key

**Q1: B** — Fillet leg is measured along the base metal plate surface from the root to the weld toe; it is not across the throat or the hypotenuse.
**Q2: A** — A rocking blade at the root indicates the blade is too large; the blade's legs exceed the actual leg size, so the blade cannot seat fully in the corner.
**Q3: C** — Theoretical throat = 0.707 × leg; 0.707 × 1/2 in ≈ 0.354 in; that is approximately 23/64 in [VERIFY].
**Q4: A** — The flush blade defines the leg size; the rocking (too large) blade establishes only the upper bound, and the 3/8 in flush blade is the correct measurement.
**Q5: D** — Convexity is the height the weld face rises above the straight line connecting both toes; it is measured from that toe-to-toe reference line to the crown.
**Q6: B** — The straight-edge arm bridges both toes without touching the weld face; the gap between the arm and the crown is the convexity dimension.
**Q7: A** — Face reinforcement is the height the weld crown rises above the adjacent base metal surface on the face side; it is not depth, width, or throat distance.
**Q8: D** — Both bridge feet must rest on the base metal surface on each side of the weld; if either foot rests on weld metal, the height reference is wrong.
**Q9: A** — Root reinforcement is measured from the root-side base metal surface to the highest point of the root bead; it is the same concept as face reinforcement but on the opposite side.
**Q10: A** — Face and root reinforcement may have different spec limits; recording them in the wrong rows means each reading is compared against the wrong limit, potentially flipping the call.
**Q11: D** — Hi-lo is the step between the inner surfaces of the two pieces at a butt joint; it is an alignment measurement, not a crown or throat dimension.
**Q12: D** — The maximum reading (9 o'clock, 1/8 in) is recorded and compared to the spec limit; all positions are checked but the worst case governs.
**Q13: D** — Misalignment puts a step in the load path at the joint root; even a well-made weld experiences elevated root stress because the inner surfaces are not flush.
**Q14: B** — The purpose of walking the gauge is to find the maximum depth; that single worst-case reading is what the spec limit is applied to.
**Q15: D** — Tilting the gauge lifts the base off the plate surface and reduces the effective probe travel into the groove, producing a reading that is shallower than the actual depth.
**Q16: B** — Underfill depth is the distance the weld face falls below the adjacent base metal reference surface; rising above the surface would be reinforcement.
**Q17: D** — If the weld face sits below the straight edge stretched across the base metal, that is underfill — the weld has not filled to the plate surface level.
**Q18: A** — Accumulated length is the sum of all individual run lengths within the specified zone; it is not depth, not product, and not limited to the single longest run.
**Q19: C** — 3/4 + 1/2 + 5/8 = 6/8 + 4/8 + 5/8 = 15/8 in = 1-7/8 in; all three runs within the zone are summed.
**Q20: B** — 1/4 + 3/8 + 1/4 + 1/8 = 2/8 + 3/8 + 2/8 + 1/8 = 8/8 = 1 in, which equals the spec limit and is therefore at (not over) the limit.
**Q21: D** — A reading at exactly the spec limit meets the requirement; spec limits are expressed as equal-to-or-less-than the stated value for most weld dimensions.
**Q22: C** — Single run length is the extent of one continuous indication; accumulated length is the total of all individual run lengths added together within a defined zone length.
**Q23: A** — Placing a foot on the weld metal raises that side of the bridge, lifting the reference level and making the rod read less height than the actual crown; the reading is falsely low.
**Q24: B** — When the concave reference face is toward the weld and a gap appears at the midpoint, the weld face is below the ideal profile — that gap is the concavity (underfill on the fillet face) [VERIFY].
**Q25: D** — A steel rule placed along the weld toe is the correct tool for measuring the length of a continuous undercut run; fillet blades and porosity circles do not measure linear run length.
**Q26: C** — Each surface is compared to the same limit independently; 1/4 in (0.250 in) exceeds 3/16 in (0.188 in) on the face → reject; 1/16 in (0.063 in) is within 3/16 in on the root → accept.
**Q27: A** — Maximum reading = 5/32 in = 0.156 in; spec limit = 3/16 in = 0.188 in; 0.156 < 0.188, so accept. Maximum governs, not the average.
**Q28: C** — A concave fillet face reduces the effective throat of the fillet below the design value; the load-carrying cross-section is less than what the leg size implies.
**Q29: B** — 0.707 × 0.375 in = 0.265 in; the nearest 64th is 17/64 in (0.266 in) [VERIFY]; approximately 17/64 in is the correct answer.
**Q30: C** — Face and root reinforcement are independent measurements on opposite sides of the joint and are always recorded separately with their own spec comparisons.
**Q31: C** — The "max" notation means the reported value is the worst case (largest individual reading) found along the weld during inspection; it is not an average or an estimate.
**Q32: A** — 5/32 in = 0.156 in; spec limit = 3/16 in = 0.188 in; 0.156 < 0.188 → accept. The reading is clearly below the limit.
**Q33: B** — 3/64 in = 0.047 in; 1/32 in = 0.031 in; the two readings of 3/64 in exceed the limit and are rejectable; the two readings at 1/32 in and 1/64 in are within the limit.
**Q34: C** — The gauge must be applied in the correct orientation with all contact surfaces properly seated; tilted or mispositioned gauges produce invalid readings regardless of calibration status.
**Q35: C** — The final step before signing is to compare every measured value to its corresponding spec limit and record the accept/reject determination for each measurement; signing without making the call is incomplete.

\newpage
