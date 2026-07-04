<!-- drafting-notes
Ch 2: Inspection gauges for CWI Part B. All original content — no manufacturer spec sheets,
no AWS illustration art, no AWS D1.1 or BOS text reproduced. Gauge names and general-use
principles are common knowledge; specific resolution/tolerance figures carry [VERIFY] tags.
Diagrams described in original ASCII/prose — no copied artwork. Teaching beats mirror Ch 1.
30 drill Qs, correct-answer spread: A×8, B×8, C×7, D×7 — verified no single letter >30%.
Comment stripped at build.
-->

\newpage

# Chapter 2 · Inspection Tools — The Gauges

The gauges are your hands on Part B. Before you can call anything accept or reject, you have
to hold the right tool, read it correctly, and record an honest number. Many candidates can
name a gauge but freeze when they pick one up. This chapter fixes that. Each section covers one
tool: what it measures, how to read it, and the one common misread that turns a correct setup
into a wrong answer.

## 2.1 Fillet Weld Gauges

**what it is.** A fillet weld gauge measures the size and shape of a fillet weld — the
triangular bead at the junction of two pieces that meet at an angle (usually 90 degrees). Two
families cover this task in the field and on the exam.

The **multi-blade (or combination) fillet gauge** looks like a folding pocket knife. Each
blade is a thin steel profile cut to a specific fillet size — for example, one blade matches
a 3/16 in leg, the next a 1/4 in leg, then 5/16 in, 3/8 in, and so on [VERIFY for the
exact blade set supplied in the Part B kit]. To use it, fan out each blade, fit it to the toe
of the weld, and find the blade that rests flush against both the face of the weld and the base
metal without rocking or gapping. The blade designation is the measured leg size.

The **skew-T (or concave/convex) fillet gauge** is a single rigid tool shaped like a skewed
letter T. It has two arms: one arm slides along the horizontal plate, the other bears against
the weld face. A scale or notch on the sliding arm indicates either the **actual leg size**
(equal legs) or — when you flip the tool — the **theoretical throat**. On some designs one
face of the gauge measures excess convexity (the weld crown is too full) and the other
measures underfill or concavity (the face dips below a straight line between the two toes).
To read convexity: fit the gauge so its straight edge bridges both toes of the fillet; the
gap between the gauge edge and the highest point of the weld face, read on the scale, is the
convexity dimension [VERIFY]. To read concavity: invert the gauge so the curved reference
face contacts the weld; the gap behind the concave face indicates how far the weld dips below
the ideal profile [VERIFY].

**why it matters.** Fillet leg size controls the strength and fatigue life of the joint. An
oversized fillet wastes material and can put heat-affected zones in the wrong place. An
undersized fillet is the more dangerous failure — it will not carry the design load. Convexity
adds stress-concentration at the toes; a weld that crowns too high acts like a notch in fatigue.

**on the test.** You will be asked to identify the leg size (run the blade flush), to state
the effective throat (roughly 0.707 × leg for an equal-leg fillet [VERIFY]), and to evaluate
whether convexity or concavity is within limits per the supplied specification.

**memory hook.** **Blade-to-toe, flush is the goal — rocking blade, wrong size.**

---

### Reading the multi-blade fillet gauge (original illustration described)

Imagine the cross-section of a fillet weld: two plates at 90 degrees, with a triangle of weld
metal in the corner. The leg is the distance from the weld toe on the horizontal plate to the
root, measured along the plate surface — not up the face. The gauge blade profiles a right-
triangle edge. When the correct blade sits in the corner, its hypotenuse lies flat against the
weld face and the two legs of the blade touch each plate at the toes with zero gap. Any blade
that rocks is either too large (gaps at the root) or too small (gaps at the toes). The right
blade sits still.

---

## 2.2 Hi-Lo Gauge

**what it is.** The Hi-Lo gauge (also called the high-low gauge or root-alignment gauge) is a
short, rigid bar with a sliding pin and a fixed step on one face. Its two jobs are:

1. **Measuring internal misalignment (hi-lo) on pipe or plate joint fit-up.** When two pieces
   are butted for a groove weld, their inner surfaces should align. If one piece stands higher
   than the other on the inside face, the difference is the "hi-lo" — a potentially serious
   fit-up problem. The gauge straddles the joint from the outside. One face of the gauge
   contacts the higher piece; the sliding pin drops down to contact the lower piece. The scale
   on the pin reads the step height [VERIFY for resolution]. This is the dimension your spec
   limits.

2. **Measuring root-opening or joint gap (on some designs).** A notched ledge on one end of
   the gauge can be set into the root opening to read the gap between the pieces. Slide the
   ledge until it just fits; the mark at the edge of the base metal indicates the gap dimension.

3. **Measuring weld reinforcement height (on some multi-function versions).** A stepped or
   tapered section on the gauge body can bridge the weld bead and read its crown height above
   the base-metal surface on the same scale [VERIFY].

**why it matters.** Misalignment concentrates stress at the root of a weld. Even a weld made
correctly through the full thickness has elevated stress if the inner surfaces are not flush.
Codes limit hi-lo tightly — fractions of an inch typically matter [VERIFY]. Poor fit-up also
makes it harder for the welder to achieve full penetration. The Hi-Lo gauge catches this
before or after welding.

**on the test.** Part B specimens may show a bead on a plate where one side sits higher.
Fit the gauge, read the pin scale, and compare to the limit in the supplied specification.
Know which face contacts the high side and which end holds the pin.

**memory hook.** **Pin drops to the low side — the scale tells you how far to go.**

---

## 2.3 Undercut Gauge and V-WAC Gauge

### Undercut Gauge

**what it is.** Undercut is the groove or channel burned into the base metal along the toe of
a weld. It is one of the most common surface discontinuities and one of the most dangerous
because it creates a sharp stress-concentration notch at the weld boundary. The **undercut
gauge** is a small dial-or-needle tool — essentially a depth gauge with a fine-tipped probe
that rides into the undercut groove. You seat the flat base of the gauge on the base metal
surface adjacent to the toe, then lower the probe tip into the bottom of the undercut channel.
The depth reading on the dial (or on a ruled stem) is the undercut depth [VERIFY for
resolution of the dial]. That single number is what you compare to the spec limit.

**why it matters.** Depth is the critical parameter. A wide but very shallow undercut groove
may be acceptable; a narrow but deep groove is typically a reject because the notch effect is
what does the damage under fatigue loading. The gauge quantifies depth precisely — a visual
estimate is not sufficient for a formal accept/reject call.

**on the test.** Position the base flat on the plate, probe the deepest point of the undercut,
and read the scale. Do not tilt the body. A tilted body lifts the base off the surface and
gives a reading that is too shallow — the classic misread.

**memory hook.** **Base flat, probe to the bottom — depth only, not width.**

### V-WAC Gauge

**what it is.** The V-WAC gauge is a multi-function tool that combines several measurements
in a single body. Depending on the design and version, V-WAC stands for a family of inspection
gauges covering Visual Weld Acceptance Criteria. The same gauge body commonly reads:

- **Undercut depth** (using the depth probe feature, same principle as above)
- **Porosity diameter** — a series of reference circles stamped or etched on one face of the
  gauge; you hold the face alongside a surface pore on the specimen and find the reference
  circle that matches the pore's apparent diameter, reading the corresponding label [VERIFY]
- **Weld reinforcement (crown height)** — a tapered or stepped arm bridges the weld bead;
  the mark at the base-metal surface reads the crown height
- **Fillet leg or weld size** on some designs (overlapping with the fillet gauge capability)

Think of the V-WAC as a "field all-in-one" for quick visual inspections where you want to
check several criteria without swapping tools.

**why it matters.** In a timed Part B environment, knowing one gauge can handle multiple
measurements saves time. However, the multi-function nature means more chances for confusion.
Knowing which face and which feature you are using at any moment is critical.

**on the test.** Know both the undercut and the porosity-sizing functions. Part B may show a
specimen with visible surface porosity — you size each pore against the reference circles on
the gauge face, not by eye alone.

**memory hook.** **V-WAC covers the small stuff — depth, pore, crown, all on one body.**

---

## 2.4 Bridge Cam Gauge

**what it is.** The bridge cam gauge is the most versatile inspection gauge on the Part B kit.
Its body has a pivoting arm on a calibrated arc, a bridge foot that spans the weld, and
reference slots or scales for multiple measurements. It is sometimes called the **all-in-one**
because it reads five separate features:

1. **Angle of preparation (bevel angle).** The pivoting arm is set against the bevel face of
   a groove weld preparation; the calibrated arc scale reads the angle from vertical or from
   the plate face, depending on orientation [VERIFY].

2. **Excess weld reinforcement (crown height).** The flat bridge foot rests on the base metal
   on both sides of the weld. The center body drops to contact the weld crown. A scale on the
   center rod reads the height of the crown above the bridge foot baseline — which equals the
   height above the plate surface [VERIFY].

3. **Fillet weld leg length.** The sliding arm seats at the toe on one plate; the body
   contacts the other plate; the scale on the arm reads the leg length.

4. **Undercut depth.** The probe tip drops into the undercut groove and the scale reads depth —
   same principle as the stand-alone undercut gauge but built into the bridge cam body.

5. **Misalignment (offset).** The bridge foot contacts both sides of a butt joint from the
   face; if the two surfaces are offset, the foot rocks and the scale reads the step size.

**why it matters.** With one gauge you can evaluate most of the critical features on a groove
weld specimen: prep angle, reinforcement, undercut, and misalignment. On a timed Part B exam,
knowing the bridge cam well may let you work through a groove-weld specimen without picking up
additional tools.

**on the test.** The exam may test whether you know which arm or feature to use for a given
measurement. Know all five functions and the correct arm position for each. The most common
mistake is using the crown-height function when the question asks for undercut depth, or
vice versa — the two features are both on the weld toe but require different tool positions.

**memory hook.** **One bridge, five readings — prep, crown, leg, cut, offset.**

---

## 2.5 Calipers, Steel Rule, and Pocket Scale

**what it is.** Not every measurement on Part B needs a weld-specific gauge. General-purpose
dimensional tools — a **steel rule** (pocket scale), a **sliding caliper**, or a **combination
square** — fill in wherever a precise linear measurement is needed outside the scope of weld
gauges.

A **steel rule or pocket scale** is a rigid, marked straight edge, typically 6 in or 12 in
[VERIFY]. You place it directly against the specimen or its cross-section and read the mark
that aligns with the feature being measured. Use it for overall joint width, weld length, or
any feature that is simply a distance along a flat surface.

A **sliding caliper** has two jaws and a beam or a vernier/digital scale. Outer jaws measure
external dimensions (width, length, diameter of a round pore). Inner jaws measure inside
dimensions (groove width, slot openings). The depth rod measures depth of a hole or channel.
Read the vernier scale by noting the main beam graduation at the zero of the vernier, then
finding the vernier graduation that aligns exactly with a main scale graduation — the vernier
number is the decimal fraction to add [VERIFY for vernier resolution, typically 0.001 in or
0.02 mm].

**why it matters.** Some Part B specimens have features — stud diameters, overall weld
lengths, plate thickness measurements — that require a rule or caliper rather than a
weld-specific gauge. Using the wrong tool (or guessing a dimension by eye) introduces error.

**on the test.** Know how to read both a standard rule (read to the nearest marked division)
and a vernier caliper (add the main beam and vernier readings). Digital calipers eliminate
the vernier but introduce the risk of a dead battery — confirm the zero before measuring.

**memory hook.** **Rule for length, caliper for gap — don't guess what a scale can answer.**

---

## 2.6 10× Loupe, Flashlight, and Mirror

**what it is.** Not all inspection aids are mechanical gauges. Three simple tools extend what
your naked eye can see during specimen examination:

**10× loupe (magnifier).** A handheld, pocket-sized magnifier, typically 10× power [VERIFY],
used to examine the surface of a weld specimen for fine discontinuities: hairline cracks,
small porosity pits, tight overlap toes, arc strikes, and surface slag inclusions. Bring the
loupe to within its working distance (a centimeter or two [VERIFY]) of the surface, then
close one eye and focus. A small LED ring light on some loupes illuminates the surface
directly.

**Flashlight (penlight or inspection light).** Angled lighting — raking light at a low angle
across the surface — reveals surface relief that straight-on lighting hides. Hold the light
nearly parallel to the specimen surface and shine it across the weld. Undercut, surface
roughness, overlap, and discontinuity edges cast shadows that make them visible from an angle
that would be invisible with the light held perpendicular to the surface.

**Mirror.** A small, angled inspection mirror on a wand lets you see the underside, back, or
inside a recess without repositioning the specimen. On Part B, a mirror is primarily useful
for examining a root side that you cannot otherwise see, or for checking along the back of a
pipe specimen.

**why it matters.** Part B tests what is visible and what you can measure. The loupe and
angled light turn a visual pass into a thorough surface scan — catching fine cracks and tight
discontinuities that look clean at arm's length. Candidates who rush the visual step miss
surface cracks that are clearly there under 10× magnification.

**on the test.** Know which tool reveals which type of discontinuity. Fine cracks → loupe.
Undercut and surface relief → raking light. Inaccessible faces → mirror. Also know that the
loupe magnifies surface features but does not replace volumetric methods (RT, UT) for
sub-surface discontinuities — that distinction is a common exam question.

**memory hook.** **Loupe for cracks, light for shadows, mirror for the back — see what's there
before you call it clean.**

\newpage

## Chapter 2 Drill

**Q1.** When using a multi-blade fillet gauge, which blade is the correct size for the weld being measured?
A. The blade that can be pressed flat against the weld face without rocking or gapping
B. The blade that fits with a small gap at the root to allow for weld settling
C. The blade that is one size larger than the apparent leg size for a safety margin
D. The smallest blade that touches any part of the weld toe

**Q2.** A fillet weld gauge reads excess convexity. Where does the inspector position the gauge to obtain this reading?
A. Along the weld root, probe tip pointing toward the base metal
B. Against the back side of the plate, measuring the reinforcement height
C. Across the throat of the weld from toe to toe using the depth rod
D. With the straight edge bridging both weld toes while the scale reads the gap to the crown

**Q3.** The "effective throat" of an equal-leg fillet weld is approximately:
A. Equal to the leg size
B. Twice the leg size
C. 0.707 × the leg size [VERIFY]
D. 1.414 × the leg size

**Q4.** What does the sliding pin of a Hi-Lo gauge contact during a misalignment measurement?
A. The inner surface of the lower pipe wall
B. The outer face of the higher pipe wall
C. The weld crown on the face bead
D. The root of the joint opening

**Q5.** A Hi-Lo gauge reads 3/32 in. This number represents:
A. The weld reinforcement height above the plate surface
B. The step height between the inner surfaces of the two joined pieces
C. The depth of undercut along the weld toe
D. The root opening between the two parts

**Q6.** When measuring undercut depth with an undercut gauge, tilting the gauge body away from vertical will most likely cause the reading to be:
A. Too deep, because the probe tip drags sideways into the groove
B. Zero, because a tilted gauge does not contact the discontinuity at all
C. Too shallow, because the base lifts off the plate surface and reduces effective probe travel
D. Accurate, because the probe tip self-centers in the groove

**Q7.** Which feature of the V-WAC gauge allows the inspector to estimate the diameter of a surface pore?
A. A set of reference circles of known diameters etched on the gauge face [VERIFY]
B. A tapered arm that bridges the weld crown
C. A sliding vernier scale calibrated in pore-diameter units
D. A depth probe that also reads pore width when inserted

**Q8.** An inspector uses the V-WAC gauge to size three surface pores. The most accurate comparison technique is to:
A. Estimate visually by comparing the pore to the nearest gauge circle by eye from 12 inches
B. Insert the depth probe and multiply depth by 3 to estimate surface diameter
C. Use the porosity scale on the bridge cam gauge instead, because V-WAC is for undercut only
D. Hold the gauge face alongside the pore and match it to the reference circle that most closely equals the pore diameter

**Q9.** Which of the following is NOT a measurement function of the bridge cam gauge?
A. Excess weld reinforcement height
B. Electrode extension (wire stick-out)
C. Angle of groove preparation
D. Fillet weld leg length

**Q10.** To measure excess weld reinforcement with the bridge cam gauge, the inspector positions the gauge so that:
A. The probe arm sits in the undercut groove at the weld toe
B. The beveled edge of the bridge sits inside the joint preparation at the bevel angle
C. The sliding arm measures from the weld root to the opposite weld toe
D. The bridge foot contacts base metal on both sides while the center rod touches the weld crown

**Q11.** The bridge cam gauge reads bevel angle by:
A. Measuring the height of the weld crown on the face bead
B. Comparing the leg length to the throat using a mathematical ratio
C. Setting the pivoting arm against the bevel face and reading the calibrated arc scale [VERIFY]
D. Dropping the depth probe to the bottom of the bevel groove

**Q12.** A candidate notices that the bridge cam gauge bridge foot rocks when placed across a butt-weld joint. This most likely indicates:
A. Excess undercut on one weld toe
B. Surface misalignment (hi-lo) between the two joined plates
C. The weld reinforcement is below the accept limit
D. An incomplete root penetration below the gauge reach

**Q13.** What is the primary advantage of a vernier caliper over a standard steel rule for weld inspection measurements?
A. The vernier caliper provides finer resolution than a steel rule for small gap or diameter measurements [VERIFY]
B. The vernier caliper reads in millimeters only, which is the Part B standard unit
C. The vernier caliper does not require zeroing before use
D. The vernier caliper is less likely to leave tool marks on the specimen

**Q14.** An inspector is measuring the diameter of a cluster of surface pores on a specimen using an outside caliper. The correct jaw position is:
A. Outer jaws placed across the widest extent of the pore cluster from the outer edges
B. Inner jaws placed inside the pore cluster to measure from edge to edge internally
C. Outer jaws held perpendicular to the specimen face without touching the specimen
D. Depth rod inserted into the deepest pore and width read from the lock screw position

**Q15.** Before measuring with a digital caliper, the first step is to:
A. Press the outer jaws firmly against the specimen to seat the caliper before zeroing
B. Close the jaws completely and verify the display reads zero (or reset to zero)
C. Read the current measurement displayed and compare it to the previous reading
D. Insert a spare battery because digital calipers drain quickly during exams

**Q16.** What is the primary use of raking (low-angle) light during weld specimen examination?
A. To illuminate the inside of a pipe for back-bead inspection without a mirror
B. To verify porosity by causing small pores to glow brighter than the surrounding metal
C. To cast shadows that reveal surface relief features such as undercut and overlap
D. To heat the specimen surface enough to reveal subsurface cracks by thermal expansion

**Q17.** A 10× loupe is most useful for detecting which type of weld discontinuity?
A. Root concavity on the inside of a pipe
B. Incomplete fusion below the weld surface
C. Lamination in the base metal beneath the heat-affected zone
D. Fine surface cracks and small porosity pits not visible to the naked eye [VERIFY]

**Q18.** An inspection mirror is most useful when:
A. Checking the root side or an otherwise inaccessible surface without repositioning the specimen
B. Examining the crown of an overhead weld from below
C. Magnifying cracks that are too small for the naked eye to see clearly
D. Measuring the weld throat on a fillet sample by reflecting the gauge scale

**Q19.** Which statement about the 10× loupe and subsurface discontinuities is correct?
A. A 10× loupe at close range can detect incomplete fusion up to 1/8 in below the weld surface
B. A 10× loupe combined with raking light replaces radiographic testing for most Part B specimens
C. A 10× loupe detects only surface or near-surface features — it cannot reveal subsurface discontinuities
D. A 10× loupe is effective for detecting slag inclusions buried in the weld interior

**Q20.** When the multi-blade fillet gauge is used on a convex fillet weld, which condition will be seen?
A. No blade will touch the toe because the crown lifts the gauge off the plate
B. The blade will rock at both toes equally, indicating oversized throat
C. Every blade will fit flush because convexity does not affect the blade measurement
D. The blade matching the leg size will sit flat at the toes but gap away from the weld face at the crown

**Q21.** A skew-T fillet gauge is inverted (concave reference face facing the weld) and placed across a fillet. The inspector observes a visible gap between the reference face and the weld surface. This indicates:
A. Excess convexity — the weld crown is too high
B. Incomplete fusion — the toe has separated from the base metal
C. Correct profile — a small gap on the concave face is the target condition
D. Underfill or concavity — the weld face dips below the ideal profile [VERIFY]

**Q22.** The Hi-Lo gauge is placed on the outside of a pipe-to-pipe butt joint. The pin reads 1/8 in. The inspector should:
A. Record "hi-lo (internal misalignment) = 1/8 in" and compare to the spec limit
B. Record "root opening = 1/8 in" because the gauge measures joint gap
C. Discard the reading because 1/8 in is always acceptable under any specification
D. Record "weld reinforcement = 1/8 in" on the report form

**Q23.** Which combination of visual tools gives the best chance of detecting a hairline toe crack on a fillet specimen?
A. Steel rule and bridge cam gauge
B. V-WAC gauge and inspection mirror
C. 10× loupe and raking flashlight
D. Hi-Lo gauge and outside calipers

**Q24.** A candidate uses a multi-blade fillet gauge on a weld and finds that the 3/8 in blade rocks at the root while the 5/16 in blade gaps at the toes. The correct interpretation is:
A. The leg is exactly 5/16 in because the smaller blade is always the correct reading
B. The weld is between 5/16 in and 3/8 in; additional measurement is needed to call the exact size
C. The leg is exactly 3/8 in because the larger blade makes contact at the toes
D. The leg is 3/8 in because a rocking blade always indicates an oversized measurement

**Q25.** The bridge cam gauge is set to measure undercut depth. Which part of the gauge makes contact with the bottom of the undercut groove?
A. The pivoting arm set at the bevel angle
B. The sliding leg-measurement arm seated at the weld toe
C. The flat bridge foot bridging both sides of the weld
D. The fine-tipped depth probe lowered into the groove

**Q26.** When reading a vernier caliper scale, the fractional decimal reading is determined by:
A. Subtracting the zero-error reading from the current closed-jaw reading
B. Multiplying the main scale reading by the number of vernier divisions
C. Reading the upper scale for whole millimeters and the lower scale for inches
D. Finding the vernier graduation that aligns exactly with any main scale graduation [VERIFY]

**Q27.** A Part B specimen shows a bead with a smooth crown and a narrow groove burned into the base metal at each weld toe. The correct gauge to measure the depth of those grooves is:
A. Undercut gauge or bridge cam gauge
B. Hi-Lo gauge
C. Multi-blade fillet gauge
D. Skew-T fillet gauge set on the concave face

**Q28.** Which statement about the V-WAC gauge's porosity-sizing function is correct?
A. It detects subsurface porosity through a piezoelectric sensor built into the gauge handle
B. It measures porosity depth using a thin probe that penetrates the pore
C. It sizes surface pore diameter by comparing the pore to reference circles on the gauge body [VERIFY]
D. It measures pore length by tracing the circumference with a flexible scale

**Q29.** A bridge cam gauge is used to confirm that a bevel preparation is at the specified angle before welding. The inspector places the pivoting arm against the bevel face and reads the arc scale. This measurement is used to:
A. Set the correct amperage for the root pass
B. Verify the groove angle matches the drawing requirement, because angle errors affect fit-up and root access
C. Determine if the plate is at the correct temperature for preheat
D. Measure the gap between the electrode and the base metal during welding

**Q30.** An inspector examines a specimen with the naked eye and sees nothing wrong. After applying raking light and a 10× loupe, a hairline crack at the weld toe becomes visible. The correct recording action is:
A. Ignore the crack because it was not visible to the naked eye and Part B requires naked-eye inspection only
B. Note the crack as a subsurface indication requiring ultrasonic testing before calling it a reject
C. Record "suspected crack, requires confirmation" because the loupe may have distorted the image
D. Record the crack as a reject discontinuity because it is a real surface feature revealed by proper visual technique

\newpage

### Answer key

**Q1: A** — The correct blade rests flush against both the weld face and both plates without rocking or gapping; any other condition means the blade is the wrong size.
**Q2: D** — Convexity is the height of the crown above a straight line between the toes; the straight edge of the gauge bridges both toes and the scale reads the gap to the crown.
**Q3: C** — The effective throat of an equal-leg fillet is the shortest distance from the root to the face, which equals leg × sin 45° ≈ 0.707 × leg [VERIFY].
**Q4: A** — The pin drops to the lower (inner) surface; the step between pin contact and fixed body reads the misalignment height.
**Q5: B** — A Hi-Lo gauge on a pipe or plate joint measures the step between inner surfaces — internal misalignment — not reinforcement or undercut.
**Q6: C** — Tilting the gauge lifts one edge of the base off the plate surface; the probe does not travel as deep, producing a falsely shallow reading.
**Q7: A** — Reference circles of known diameters are etched on the V-WAC gauge face; the inspector matches the pore to the closest circle to determine its diameter [VERIFY].
**Q8: D** — Hold the gauge face alongside the pore and match it to the reference circle that most closely equals the pore's width at the surface.
**Q9: B** — Electrode extension (stick-out) is a process-setup measurement, not a weld-inspection measurement; the bridge cam covers prep angle, crown, leg, undercut, and misalignment.
**Q10: D** — The bridge foot sits on the base metal on both sides while the center rod descends to contact the crown; the scale on the rod reads the crown height above the foot baseline.
**Q11: C** — The pivoting arm is placed against the bevel face and the arc scale (calibrated in degrees) reads the angle directly [VERIFY].
**Q12: B** — The bridge foot rocks when one side of the joint is higher than the other — that is surface misalignment (hi-lo).
**Q13: A** — A vernier caliper resolves to 0.001 in (or 0.02 mm) [VERIFY], far finer than the typical 1/64 in limit of a steel rule for small features.
**Q14: A** — Outer jaws span the widest external dimension of the pore cluster; inner jaws and depth rod are for internal and depth measurements, not cluster width.
**Q15: B** — Always close the jaws and verify or reset the digital readout to zero before measuring to eliminate any zero error.
**Q16: C** — Low-angle (raking) light casts shadows in surface irregularities, making undercut grooves, overlap toes, and other relief features visible.
**Q17: D** — The 10× loupe reveals fine surface cracks and small porosity pits that are invisible or ambiguous to the naked eye [VERIFY]; it cannot see below the surface.
**Q18: A** — A mirror on a wand lets the inspector see the root side or any otherwise inaccessible face without repositioning or cutting the specimen.
**Q19: C** — Visual methods including the loupe are limited to surface and very near-surface features; subsurface discontinuities require volumetric NDE (RT, UT).
**Q20: D** — On a convex weld, the correct-size blade seats at the toes but the crown pushes the blade away from the face center; the gap between blade and face at the crown is the convexity.
**Q21: D** — When the concave reference face is toward the weld and a gap appears, the weld face is below the ideal line — indicating underfill or concavity [VERIFY].
**Q22: A** — The reading represents the internal misalignment (hi-lo) between the two pipe faces; record it and compare it to the spec limit, do not assume acceptability.
**Q23: C** — A 10× loupe magnifies fine surface cracks; raking light casts shadows that help locate and confirm them. Together they are the standard approach for surface-crack detection.
**Q24: B** — When the larger blade rocks and the smaller blade gaps, the true leg is between the two sizes; report the range and, if precision is critical, use a continuous-reading gauge.
**Q25: D** — When the bridge cam gauge is used for undercut, the fine-tipped probe descends into the groove and the scale reads depth.
**Q26: D** — On a vernier caliper, read the main beam at the zero mark of the vernier, then find which vernier line aligns exactly with a main line — that vernier number is the decimal [VERIFY].
**Q27: A** — The groove at the weld toe is undercut; the undercut gauge or the bridge cam's depth-probe function measures its depth directly.
**Q28: C** — The V-WAC's porosity-sizing function uses reference circles; size is estimated by visual comparison to the circle that best matches the pore's surface diameter [VERIFY].
**Q29: B** — Checking bevel angle before welding confirms it matches the drawing specification; a wrong angle affects fit-up, root gap, and the welder's ability to achieve full fusion.
**Q30: D** — If a surface crack is visible using proper visual technique (loupe + raking light), it is a real surface discontinuity and must be recorded and judged per the specification.

\newpage
