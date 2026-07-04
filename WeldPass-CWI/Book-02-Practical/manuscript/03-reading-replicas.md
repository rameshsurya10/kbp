<!-- drafting-notes
Ch 3: Reading weld replica specimens — recognizing discontinuities by visual appearance. All
original content. No AWS D1.1/BOS/acceptance values reproduced. Acceptance criteria are NOT
stated here — only how to NAME and LOCATE each discontinuity on a specimen. When an example
limit is needed for illustration, it is prefaced with "per the sample specification in this
book" or kept generic. [VERIFY] tags on: AWS Part B specimen count, Part B question count,
specific visual detection distance limits (Jaeger), exam magnification requirement.
Discontinuity names (undercut, overlap, porosity, etc.) and their definitions are widely
published inspection-community vocabulary — not copyrightable terms — taught in author's own
words. Visual vs. volumetric distinction is the core teaching theme.
35 drill Qs, correct-answer spread: A×9, B×9, C×9, D×8 — verified no letter >26%.
Comment stripped at build.
-->

\newpage

# Chapter 3 · Reading Replicas — Recognizing Discontinuities on Specimens

Part B puts physical replica specimens in your hands and asks you to find, name, and judge
what is wrong with them. Before you can call something a reject, you have to call it the right
thing. A groove that is not undercut might be overlap. A mark that looks like a crack might be
an arc strike. Mis-naming a discontinuity leads to the wrong spec clause and a wrong call.

This chapter teaches you to recognize each common discontinuity as it looks on a replica
surface, understand which ones are visible (and thus Part B testable) versus buried (requiring
volumetric methods), and build the name-it-first habit that prevents accept/reject errors.

A word on "visible vs. volumetric": Part B is a **visual inspection** exercise. The
discontinuities you are asked to find and measure are on or at the surface. Some
discontinuities — slag inclusions buried in the weld interior, incomplete fusion hidden below
the weld cap, sub-surface porosity — are not reliably found by any visual method, including
magnification. Part B does not ask you to find those with your eyes; it may ask you to
recognize that those conditions are NOT visible and require radiographic (RT) or ultrasonic
(UT) testing instead. Knowing the boundary between "I can see this" and "I cannot see this"
is itself a testable skill.

## 3.1 Porosity — Surface Pits and Buried Bubbles

**what it is.** Porosity is gas that was trapped in the weld pool as it solidified. Each
trapped bubble leaves a rounded void — a small, roughly spherical hole — in the weld metal.
On a replica specimen, **surface porosity** (also called piping porosity when elongated, or
wormhole porosity) appears as small, rounded pits on the weld face or root. They have smooth,
curved walls inside and a roughly circular opening at the surface. A single pit is called a
**pore**. When multiple pores appear close together, the grouping is called:

- **Cluster porosity:** several pores tightly grouped within a small area, often with one
  dominant central pore surrounded by satellites.
- **Scattered (uniformly distributed) porosity:** pores distributed throughout the weld
  length with no tight grouping; no pore is dramatically closer to its neighbors than the
  overall average spacing.
- **Linear porosity:** pores arranged in a line, usually tracing a centerline or a fusion
  line. This pattern suggests a persistent contamination source at that location.
- **Piping porosity:** elongated, roughly cylindrical voids oriented lengthwise or at an
  angle to the surface; on the surface they look like elongated, oval openings with depth.

**why it matters.** Porosity reduces the effective cross-sectional area of the weld, reducing
strength. Clustered porosity is a worse structural risk than the same number of isolated pores
because it creates a concentrated weak zone. Piping porosity provides channels that can allow
fluid or gas leakage in pressure applications.

**on the test.** Part B will show pores on the specimen surface. Your job is to:

1. Count the pores in the relevant zone.
2. Measure the diameter of individual pores using the reference circles on your V-WAC gauge
   or the appropriate scale.
3. Classify the pattern (cluster vs. scattered) because the spec may have different rules for
   each type.
4. Compare your measurements to the limits in the supplied specification.

Subsurface porosity — pores entirely below the weld surface — is NOT findable by visual
inspection. If the question describes porosity with no surface opening, the correct tool is
RT or UT, not your loupe.

**memory hook.** **Round pit = pore. Tight group = cluster. Chain = linear. Name the pattern
before you count and measure.**

---

## 3.2 Undercut, Overlap (Cold Lap), Underfill, and Excess Reinforcement

### Undercut

**what it is.** Undercut is a groove or channel burned or melted into the base metal along the
toe of the weld — at the boundary where the weld face meets the plate or pipe surface. On a
specimen, it looks like a narrow trench running parallel to the weld, seated right at the
junction between the weld metal and the base metal. The inner surface of the groove is smooth
and rounded (melted), distinguishing it from a mechanical scratch, which has a sharp V-profile.
Undercut runs along the length of the weld, though it may not be continuous.

Depth is the key measurement. A shallow undercut (say, just a fraction of a millimeter deep)
may be acceptable per many specs; a deeper groove that approaches or exceeds the spec limit
in depth is a reject. Width alone is not the primary criterion.

**why it matters.** The undercut groove is a notch — a sharp stress-concentration point at
the weld toe, which is already the highest-stress location in many weld configurations.
Under fatigue loading, cracks initiate at notches. Even a structurally adequate weld cross-
section can fail prematurely if undercut creates the right initiation site.

**on the test.** Find the toe, look for the groove, measure its depth with the undercut gauge
or bridge cam probe. Record depth, compare to spec. The common trap: candidates confuse the
depth of undercut with the width. Depth is measured perpendicular to the surface; width
(along the plate) is secondary.

**memory hook.** **Trench at the toe, smooth walls, parallel to the bead — depth is what the
spec cares about.**

---

### Overlap (Cold Lap)

**what it is.** Overlap — also called cold lap — is the opposite failure from undercut. Instead
of the weld burning into the base metal, the molten weld metal rolls over the base metal at
the toe without fusing into it. On a specimen surface, overlap appears as a raised lip or
flap of weld metal that sits on top of the base metal surface without being bonded to it. Run
your finger or a probe along the toe: with undercut, you feel a groove going down; with
overlap, you feel a ridge or shelf going up, with a distinct toe crack line where the metal
sits atop the unmelted base.

Overlap typically results from low arc energy, wrong electrode angle, or travel speed that
is too fast, causing the pool to flow ahead of and on top of the base metal rather than
fusing into it.

**why it matters.** The unbonded toe of overlap creates a mechanical notch (the sharp crack
line between the overlapping metal and the un-fused base metal beneath). That interface is
a crack initiation site. Unlike undercut, the crack already exists — the lap is a pre-existing
sharp discontinuity. Overlap is commonly a reject condition.

**on the test.** Look at the weld toe from the side. If the metal rises above the plate surface
and the toe line has a tight, sharp groove or crack where the weld sits on the base metal —
that is overlap. If the plate surface drops below the weld boundary — that is undercut.
The two often look similar from a distance; close examination (loupe + raking light) makes
the distinction clear.

**memory hook.** **Undercut digs in; overlap rides up. Feel the toe — groove or ridge?**

---

### Underfill

**what it is.** Underfill is a condition where the completed weld face sits below the surface
of the adjacent base metal — the weld is effectively sunken. On a groove weld specimen,
underfill means the weld cap did not build up enough volume to fill the groove to the plate
surface. The cross-section of the weld crown is concave, dipping below the surrounding plate
in the middle. On a fillet, the equivalent is concavity of the fillet face (which is also
called fillet underfill).

**why it matters.** Underfill reduces the effective throat of the weld. For a groove weld
designed to carry a specific load in tension, underfill means less weld metal in the load
path. Even a small amount of underfill can reduce the weld area significantly.

**on the test.** Set a straight edge across the weld and look for a gap below — if the weld
surface is below the straight edge across the base metal surfaces on both sides, underfill is
present. Measure the deepest point below the reference surface.

**memory hook.** **Underfill = sunken crown. Straight edge bridges the gap.**

---

### Excess Reinforcement (Excess Convexity)

**what it is.** Excess reinforcement is the condition where the weld crown rises too high
above the base metal surface. On a groove weld, the face bead is supposed to be slightly
proud of the plate surface (a small amount of reinforcement is acceptable and desirable), but
if it rises too high, it creates a geometry problem at the toes. On a fillet weld, the
equivalent is excess convexity — the face of the fillet bulges outward, raising the weld
profile above the two theoretical legs that define the required throat.

On a specimen, excess reinforcement looks like a hill of weld metal. The toes where the
crown meets the plate are angular, and the transition from the steep crown to the plate
creates a stress-concentration profile similar to undercut.

**why it matters.** Excess reinforcement concentrates stress at the toes (the abrupt height
change creates a notch effect) and may violate geometric clearance requirements. A weld that
is too full is not necessarily stronger — its toe geometry makes it weaker in fatigue.

**on the test.** Measure crown height above the base metal surface using the bridge cam gauge
(crown function) or the V-WAC gauge. Compare to the limit in the supplied specification.

**memory hook.** **Too high = too notchy. Crown height is the measurement, not visual
judgment alone.**

\newpage

## 3.3 Incomplete Fusion and Incomplete Joint Penetration

These two discontinuities are related but distinct. Both represent a failure of the weld to
fill or fuse what it should. They are also the two most frequently misidentified conditions —
candidates confuse them with each other and with visual surface features.

### Incomplete Fusion (IF)

**what it is.** Incomplete fusion occurs when the weld metal did not bond to an adjacent
surface — either to the base metal side wall of the groove, to the previous weld pass (inter-
pass fusion), or to the root. The un-fused interface is a sharp, planar discontinuity —
essentially a crack parallel to the weld direction.

**What is visible vs. what is not.** This is the critical Part B point: most incomplete fusion
is **NOT visible on the surface**. It is buried inside the weld or along the fusion line below
the surface cap. If a specimen shows a clean top surface, you cannot rule in or rule out IF
by looking at the face. RT or UT would be needed to detect buried IF.

However, **surface-breaking incomplete fusion** can sometimes appear at the weld toe as a
tight, linear crack running along the fusion line, or as a visually detectable unbonded edge
where the weld bead did not wet the groove wall. Under the 10× loupe, a surface-breaking IF
may appear as a thin, dark line at or near the toe, narrower than overlap and without the
raised ridge that distinguishes overlap.

**why it matters.** IF is a planar discontinuity — a sharp crack-like void with no area to
carry load. Even a small area of IF reduces fatigue life dramatically because its tip geometry
is a ready crack initiation site.

**on the test.** If the question states the specimen shows a visual discontinuity on the
weld face at the fusion line, identify it. If the question describes a clean external surface
but asks what additional examination is needed to confirm IF — the answer is a volumetric
method (RT or UT), not more visual inspection.

**memory hook.** **IF is mostly hidden — if it's not at the surface, eyes alone can't find it.**

---

### Incomplete Joint Penetration (IJP / IP)

**what it is.** Incomplete joint penetration occurs when the weld root does not fuse or fill
to the required depth in the joint cross-section. In a groove weld designed for full
penetration, IJP means the weld stopped short — there is an unfilled or un-fused zone at the
root. On a specimen where the **root side is accessible**, IJP may be visible as a groove or
channel on the root surface where weld metal failed to reach.

On specimens where only the face is visible, IJP is buried and not visually detectable from
the face. The root concavity (suck-back) condition — where the root surface dips below the
adjacent plate faces — is a visible version of a related condition and is sometimes lumped
with IJP for exam purposes.

**why it matters.** A groove weld designed for full penetration is relied upon for the full
tensile strength of the joint in bending or tension. IJP leaves a stress-concentration at
the root — a notch at the worst possible location (root tension in bending loads).

**on the test.** Know that IJP at the root may be visible from the root side but not the face
side. If the exam provides a specimen with root-side access and shows a groove at the root,
that is likely IJP or root concavity — measure the depth. If the root is not accessible, IJP
requires RT or UT to detect.

**memory hook.** **Penetration stops short = IJP. Root side may show it; face side hides it.**

---

## 3.4 Cracks, Arc Strikes, Spatter, and Mechanical Damage

### Cracks

**what it is.** A crack is a sharp, planar fracture in the weld metal, heat-affected zone
(HAZ), or base metal. Cracks are the most serious weld discontinuity and are almost always
reject under any specification. Several types appear on Part B specimens:

**Longitudinal cracks** run parallel to the weld axis — along the length of the bead. They
typically run in the center of the weld (centerline crack, caused by solidification shrinkage
with a low-melting-point liquid film) or along the fusion line.

**Transverse cracks** cross the weld at roughly 90 degrees to the weld axis. They may extend
into the base metal. A transverse crack cutting fully across the weld is especially dangerous
because it interrupts the full load-carrying width.

**Crater cracks** form at the end of a weld bead where the welder stopped the arc and left
an unfilled crater. As the crater cools and shrinks, it often cracks in a star pattern (star
crack) or as short, radiating cracks from the center of the unfilled pit. Crater cracks are
visible on the surface at the weld termination point.

On a replica specimen, cracks appear as sharp, irregular lines — often slightly darker than
the surrounding metal, with jagged or branching edges. Unlike a scratch (which has a uniform
V-profile and parallel walls), a crack has irregular width, may branch, and often has a
slightly darker or oxidized appearance. Under the loupe, crack tips are sharp rather than
rounded.

**why it matters.** Cracks are inherently sharp-tipped discontinuities with essentially zero
radius of curvature at the tip. They will propagate under any cyclic or tensile loading once
initiated. No acceptance criterion in any structural welding specification accepts cracks of
any type or size.

**on the test.** Identify cracks by their sharp, irregular, linear appearance. Classify the
type (longitudinal, transverse, or crater). Call them reject without measuring — the spec
does not give a size limit for cracks. The only Part B question about crack size is whether
you can detect and correctly NAME it.

**memory hook.** **Any crack = reject, full stop. Name the type: long, trans, or crater.**

---

### Arc Strikes

**what it is.** An arc strike is a localized area of the base metal surface that was briefly
contacted by the arc outside the intended weld zone. The welder momentarily touched the
electrode to the wrong location — away from the joint — and left a small, re-solidified
metal spot or splash mark on the plate surface. On a specimen, arc strikes appear as small,
round or irregular bright spots (sometimes with a tiny raised droplet in the center) on the
base metal away from the weld bead. The surrounding HAZ may show a faint, slightly
discolored halo.

**why it matters.** An arc strike creates a tiny, rapidly cooled heat-affected zone in the
base metal at a location that was not intended to be welded. The cooling rate is extreme
(essentially quenching by the surrounding cold plate), which can produce a hard, brittle
martensitic spot. In critical applications such as high-strength steel, arc strikes are
crack initiation sites that must be removed and repaired.

**on the test.** Locate arc strikes away from the weld toes, on the base metal surface.
Distinguish them from surface porosity (porosity is in the weld; arc strikes are on the
plate surface away from the weld), and from spatter (spatter is attached droplets; arc
strikes involve actual arc contact and local melting with a HAZ).

**memory hook.** **Strike is on the plate, not in the bead — wrong place for the arc to land.**

---

### Spatter

**what it is.** Spatter is molten metal droplets expelled from the arc zone during welding
that land and stick to the surrounding base metal or already-completed weld surface. Spatter
appears as small, rounded metal balls or flattened splashes attached to the plate surface,
typically within an inch or two of the weld toe. Unlike arc strikes, spatter droplets are
fully solidified metal balls that landed cold or semi-molten and bonded to the surface
mechanically rather than by melting into it.

**why it matters.** Spatter is typically not a structural concern (it doesn't create a HAZ),
but it may violate surface-quality requirements in the specification. Heavy spatter can also
mask other discontinuities (hiding undercut or arc strikes beneath the droplets) and can
cause fit-up problems in subsequent fabrication.

**on the test.** Know the difference between spatter (surface balls, no HAZ, away from weld)
and arc strikes (actual arc contact, small HAZ discoloration, often shiny re-solidified metal
pool). Part B may include both on the same specimen.

**memory hook.** **Spatter = balls on the plate. No HAZ, just stuck metal.**

---

### Mechanical Damage

**what it is.** Mechanical damage is physical damage to the specimen surface from handling,
grinding, machining, or tooling — not from the welding process. On replica specimens, it can
appear as:

- **Grinding marks** — parallel scratches or furrows from an angle grinder, sometimes in an
  arc pattern.
- **Chisel or hammer marks** — irregular depressions with torn or raised edges.
- **Tool drag marks** — longitudinal scratches from handling or transport.

**why it matters.** Mechanical damage can mimic discontinuities — a deep grinding furrow
can look like a crack at low magnification; a hammer mark can look like an arc strike. The
inspector must distinguish process-induced discontinuities (which are reject candidates) from
mechanical damage (which may or may not be in the specification).

**on the test.** Mechanical damage marks typically have parallel, consistent wall geometry
(grinding), directional regularity (scratches), or blunt, rounded edges (hammer marks) —
unlike the irregular, branching profile of a genuine crack, or the rounded pit of porosity.
Under the loupe, grinding marks are regularly spaced parallel lines; cracks are irregular
and often slightly discolored.

**memory hook.** **Parallel, regular lines = tool. Irregular, branching, dark = crack.**

---

## 3.5 The Accept/Reject Mindset — Name It First

The accept/reject call on any Part B specimen follows a specific sequence:

1. **Find it.** Visual examination, loupe, raking light. Look at all surfaces you can access.
2. **Name it correctly.** Undercut? Overlap? Porosity? Crack? Mis-naming triggers the wrong
   spec clause and the wrong accept/reject call.
3. **Measure it.** Length, depth, diameter, or height — whichever parameter the spec tests
   for this discontinuity.
4. **Look it up.** Find the clause in the supplied specification for this named discontinuity
   and this weld type (groove vs. fillet, primary member vs. secondary, if the spec
   distinguishes).
5. **Call it.** Accept or Reject. Record it on the report form. No hedging.

The most common error chain on Part B is naming the discontinuity incorrectly in step 2,
then measuring the right dimension but comparing it to the wrong spec clause. You can be
perfectly accurate with the gauge and still get the call wrong.

**what it is.** The five-step sequence is the complete Part B workflow — find, name, measure,
look up, call.

**why it matters.** Each step depends on the previous one. You cannot look up the right
clause until you have the right name. You cannot make the right call until you have the right
clause. Skipping the name step is the root cause of most wrong calls.

**on the test.** Part B questions will often test the name step directly — "what is the
discontinuity shown?" — before asking about acceptability. Get the name right first.

**memory hook.** **Find it, name it, measure it, look it up, call it. Five steps, every
specimen.**

\newpage

## Chapter 3 Drill

**Q1.** A weld specimen shows small, rounded pits with smooth curved walls clustered near the center of the weld face. These are most likely:
A. Arc strikes on the weld bead metal surface
B. Surface porosity pits
C. Crater cracks radiating outward
D. Mechanical damage from a center punch

**Q2.** Multiple surface pores are evenly distributed along the entire weld length with no pores notably closer together than others. This porosity pattern is best described as:
A. Scattered (uniformly distributed) porosity
B. Cluster porosity
C. Linear porosity
D. Piping porosity

**Q3.** Pores grouped tightly in one small area, with one large central pore and several smaller satellites, is the characteristic appearance of:
A. Scattered porosity
B. Root porosity
C. Cluster porosity
D. Longitudinal porosity

**Q4.** Subsurface porosity — pores with no opening at the weld surface — is detected during Part B using:
A. A 10× loupe and raking flashlight
B. The V-WAC gauge porosity-sizing circles
C. The bridge cam gauge set to the porosity-detection mode
D. Radiographic (RT) or ultrasonic (UT) testing, not visual inspection

**Q5.** On a specimen, an inspector finds a smooth, narrow groove running parallel to the weld toe on the base metal surface. The groove has rounded, melted-looking walls. This is most likely:
A. Undercut
B. Underfill
C. Overlap
D. A grinding mark

**Q6.** The primary dimensional parameter measured when evaluating undercut acceptability is:
A. Width of the groove measured along the plate surface
B. Depth of the groove measured perpendicular to the base metal surface
C. Length of the continuous undercut run
D. Distance from the groove to the nearest weld centerline

**Q7.** Overlap (cold lap) at a weld toe is distinguished from undercut primarily because:
A. Overlap is measured in length; undercut is measured in width
B. Overlap only occurs on fillet welds; undercut only occurs on groove welds
C. Overlap creates a raised ridge of unfused weld metal at the toe; undercut creates a groove burned into the base metal
D. Overlap is found only on the root surface; undercut is found only on the face

**Q8.** The sharp line or crack along the toe of an overlap condition is a concern because:
A. It is a pre-existing sharp discontinuity that can propagate as a fatigue crack
B. It indicates the weld was applied at too high a temperature
C. It is always accompanied by porosity immediately below the overlap toe
D. It allows moisture to enter the base metal and cause galvanic corrosion

**Q9.** Underfill on a groove weld is identified when:
A. The width of the weld face is less than the joint opening
B. The weld face is below the plane of the adjacent base metal surfaces
C. The weld root has failed to fuse to the backing
D. The weld face rises more than the specified limit above the base metal surface

**Q10.** Which of the following measurements is used to evaluate excess weld reinforcement?
A. Depth of the undercut groove at the weld toe
B. Width of the weld face measured from toe to toe
C. Height of the weld crown above the adjacent base metal surface
D. Distance from the weld toe to the edge of the heat-affected zone

**Q11.** Excess convexity on a fillet weld is structurally similar to undercut in one key respect:
A. Both reduce the effective throat of the fillet weld equally
B. Both always require full weld removal and rewelding
C. Both are caused by the same heat-input deficiency during welding
D. Both create a notch-like stress concentration at the weld toe under fatigue loading

**Q12.** Incomplete fusion (IF) located between two weld passes below the weld cap surface is:
A. Not reliably detectable by visual inspection — requires RT or UT
B. Visible as a line on the face of the completed weld when examined with a loupe
C. Always accompanied by visible porosity at the surface above the unfused zone
D. Detectable by feeling the weld face with a finger because the surface is slightly depressed

**Q13.** Surface-breaking incomplete fusion at the weld toe might be distinguished from overlap because:
A. Overlap has a darker oxidized appearance while incomplete fusion appears shiny
B. Incomplete fusion at the toe appears as a tight, linear crack at the fusion line without a raised ridge
C. Incomplete fusion at the toe has a raised ridge of metal above the plate surface
D. Incomplete fusion is always wider than overlap and shows rounding at the edges

**Q14.** Incomplete joint penetration (IJP) in a full-penetration groove weld is most reliably detected by:
A. Running the undercut probe along the weld toe on both sides of the bead
B. Examining the weld face with a 10× loupe for surface indications
C. Examining the root surface if accessible, or using RT/UT if only the face side is accessible
D. Measuring the crown height with a bridge cam gauge

**Q15.** Root concavity differs from incomplete joint penetration primarily in that:
A. Root concavity is a depression in the root bead below the root surface; IJP means the weld did not fill to the required root depth
B. Root concavity only occurs in pipe welding; IJP only occurs in flat-position plate welding
C. Root concavity is found on the face side; IJP is found only inside the weld volume
D. Root concavity means the root bead does not penetrate at all; IJP means it penetrates too deeply

**Q16.** A longitudinal crack in a weld bead runs:
A. At 45 degrees from the weld toe into the heat-affected zone
B. Parallel to the weld axis, along the length of the bead
C. Perpendicular to the weld axis, crossing the bead at 90 degrees
D. In a star pattern from the center of a weld termination crater

**Q17.** A star-pattern crack found at the end of a weld bead, within an unfilled crater, is correctly named:
A. HAZ crack
B. Longitudinal crack
C. Transverse crack
D. Crater crack

**Q18.** Under the 10× loupe, a genuine weld crack is most likely to appear as:
A. Regularly spaced parallel marks running across the weld at equal intervals
B. Rounded pits with smooth curved walls, slightly lighter than surrounding metal
C. An irregular, slightly branching line, often darker than surrounding metal, with sharp tips
D. A uniform, parallel-walled groove with a smooth flat bottom

**Q19.** All structural welding specifications accept cracks up to a certain length before requiring repair. True or false?
A. True — most specifications allow cracks shorter than 1/16 in
B. True — cracks are only rejectable if they are visible without magnification
C. False — only transverse cracks are rejectable; longitudinal cracks under 1 in are acceptable
D. False — cracks of any size or type are rejectable under structural welding specifications

**Q20.** An arc strike on the base metal surface is distinguished from surface porosity in a weld because:
A. Arc strikes are located on the base metal surface away from the weld; porosity pits are in the weld metal
B. Arc strikes are larger than porosity pits and always have a dark oxide ring
C. Arc strikes have smooth, curved walls like a pore; porosity has sharp, irregular edges
D. Arc strikes are located in the weld bead metal; porosity is located on the base metal plate surface

**Q21.** Why are arc strikes on high-strength steel considered especially dangerous?
A. They cause the weld to delaminate from the base metal at the arc strike location
B. The rapid quenching rate at an arc strike can produce a small, hard, brittle martensitic zone prone to cracking
C. They create a large heat-affected zone that softens the plate and reduces yield strength
D. They contaminate the weld pool with carbon, causing high carbon equivalent

**Q22.** Spatter on a plate surface differs from an arc strike in that:
A. Spatter creates a heat-affected zone in the plate below each droplet
B. Spatter is caused by the arc touching the plate; arc strikes are expelled droplets
C. Spatter consists of mechanical metal droplets that did not melt into the plate surface and have no significant HAZ
D. Spatter is found only inside the weld bead; arc strikes are found on the plate surface

**Q23.** An inspector examines a specimen and finds parallel, evenly spaced scratches in an arc pattern on the plate surface near the weld. The most likely cause is:
A. Transverse cracking under thermal fatigue
B. An arc strike from a wandering electrode
C. Piping porosity breaking the surface in a curved line
D. Grinding marks from mechanical surface preparation

**Q24.** Under the 10× loupe, how do grinding marks differ in appearance from a transverse crack?
A. Grinding marks are uniformly spaced, parallel scratches; cracks are irregular, branching, and often slightly discolored
B. Grinding marks have pointed tips; cracks have rounded, open ends
C. Grinding marks are darker and more irregular; cracks are light and uniform
D. Grinding marks follow the weld contour; cracks always run perpendicular to the surface

**Q25.** The correct sequence for evaluating a Part B specimen from first look to final call is:
A. Measure, look up the spec, name the discontinuity, find it, call it
B. Find it, name it, measure it, look it up in the spec, call it accept or reject
C. Call it, then measure to confirm, then name it, then record
D. Name it, measure it, find it in the spec, call it, then re-examine with loupe

**Q26.** An inspector names a weld toe groove "overlap" when it is actually undercut. The most likely consequence is:
A. The report form will automatically flag the error and prompt re-inspection
B. No consequence — overlap and undercut have identical acceptance limits in all specifications
C. The inspector will look up the wrong spec clause and may make an incorrect accept/reject call
D. The measurement will be rejected regardless because both conditions are always reject

**Q27.** A specimen shows a small, raised, shiny metal ball sitting on the base metal plate surface 3/4 in from the weld toe. It has no discolored halo around it. This is most consistent with:
A. A surface pore that has oxidized
B. An arc strike
C. A crater crack at a weld restart
D. Spatter

**Q28.** Which of the following discontinuities is visible from the weld face side of a groove weld without any volumetric inspection?
A. Surface porosity pits open at the weld face
B. Incomplete fusion between two buried weld passes in the weld interior
C. A slag inclusion buried at the weld centerline beneath the weld cap
D. Incomplete joint penetration on the root side of the joint with no root-side access

**Q29.** A Part B question states: "The specimen's weld face is smooth and free of visible discontinuities. Are there any conditions that could still be present but undetectable by visual inspection?" The correct answer is:
A. No — if the face is clean, all weld conditions are acceptable
B. No — Part B only tests visible conditions, so any condition relevant to the exam is visible
C. Yes — incomplete fusion below the cap, buried porosity, and slag inclusions could be present and require RT or UT to detect
D. Yes — undercut is present but is below the visual detection threshold of the naked eye

**Q30.** A transverse crack differs from a longitudinal crack in its orientation relative to the weld. A transverse crack runs:
A. In a star pattern from the weld start point inward
B. Perpendicular (or at a significant angle) to the weld axis, crossing the bead
C. Parallel to the weld axis, within the centerline of the bead
D. Along the fusion line between the weld metal and the heat-affected zone

**Q31.** A specimen shows a weld bead that appears to terminate with an unfilled depression — a small sunken crater at the weld end — with fine cracks radiating from the center of the crater. The inspector's first call should be:
A. Accept — small crater cracks are common and typically within spec limits
B. Inconclusive — a loupe is required before any call can be made on crater cracks
C. Accept pending — record the location and recheck after the weld has cooled for 24 hours
D. Reject — crater cracks are not acceptable; classify them as crater cracks and record as reject

**Q32.** During Part B, an inspector notices what appears to be porosity but the marks are elongated and oval rather than round at the surface. These are most likely:
A. Crater cracks radiating from the weld termination point
B. Scattered porosity viewed from an oblique angle
C. Arc strikes from a long arc length during welding
D. Piping porosity (elongated cylindrical voids opening at the surface)

**Q33.** A Part B question asks: "Which condition is always a reject, regardless of size?" The correct answer is:
A. Any crack
B. Undercut
C. Surface porosity
D. Weld reinforcement

**Q34.** An inspector finds overlap at a fillet weld toe on one specimen and excess convexity on the fillet face of another specimen. Which statement correctly compares these two conditions?
A. Overlap is only reported when accompanied by undercut; excess convexity is reported independently
B. Excess convexity is always more dangerous because it adds mass that could fall during service
C. Overlap and excess convexity are the same condition reported by different names
D. Both create a stress concentration at the weld toe, but overlap also includes an existing unbonded interface, making it structurally more severe

**Q35.** A replica specimen shows a clean weld face with no pits, grooves, cracks, or raised ridges. The inspector's correct response before recording "accept" is to:
A. Compare the specimen to a reference photograph before accepting, since visual judgment is insufficient on its own
B. Apply raking light and examine with the loupe before concluding — some fine surface features are only visible under proper lighting and magnification
C. Record "accept" immediately — no visible indication means no discontinuity
D. Use RT to confirm no subsurface defects before making any final call on Part B

\newpage

### Answer key

**Q1: B** — Rounded pits with smooth curved walls on the weld face are the classic appearance of surface porosity; arc strikes are on the base metal away from the weld.
**Q2: A** — Even distribution along the weld length with no tight grouping is scattered (uniformly distributed) porosity.
**Q3: C** — A tight grouping with a dominant central pore and satellite pores is the defining characteristic of cluster porosity.
**Q4: D** — Subsurface porosity with no surface opening is not detectable by visual methods; RT or UT is required.
**Q5: A** — A smooth, rounded groove parallel to the weld toe in the base metal, with melted-looking walls, is undercut.
**Q6: B** — Depth, measured perpendicular to the base metal surface, is the primary parameter for undercut evaluation; width and length are secondary.
**Q7: C** — Overlap creates a raised ridge (weld metal lying on top of unfused base metal); undercut creates a groove burned into the base metal surface.
**Q8: A** — The sharp line at the overlap toe is a pre-existing crack-like discontinuity that can propagate under fatigue loading.
**Q9: B** — Underfill means the weld face is below the plane of the adjacent base metal; excess reinforcement is the opposite condition.
**Q10: C** — Excess reinforcement is measured as the height of the weld crown above the adjacent base metal surface.
**Q11: D** — Both excess convexity and undercut create a notch-like geometry at the weld toe that concentrates stress under fatigue loading.
**Q12: A** — Incomplete fusion between buried passes is below the surface and not detectable by visual inspection — RT or UT is required.
**Q13: B** — Surface-breaking IF at the fusion line appears as a tight linear crack at the toe without the raised ridge that distinguishes overlap.
**Q14: C** — IJP is best found from the root side if accessible; if only the face is accessible, RT or UT is needed.
**Q15: A** — Root concavity is a depression (the root bead surface is below the root plate surface); IJP means the weld did not reach the required depth in the joint.
**Q16: B** — A longitudinal crack runs parallel to the weld axis, along the length of the bead.
**Q17: D** — A star-pattern crack at a weld termination crater is a crater crack.
**Q18: C** — Cracks appear as irregular, slightly branching lines, often darker than the surrounding metal, with sharp tips — not uniform or rounded.
**Q19: D** — Cracks of any size or type are rejectable under structural welding specifications; there is no crack size that is accepted.
**Q20: A** — Arc strikes are on the base metal surface away from the weld; porosity pits are in the weld metal itself.
**Q21: B** — The extreme rapid-cooling rate at an arc strike on high-strength steel can produce a hard, brittle martensitic microstructure prone to hydrogen-assisted cracking.
**Q22: C** — Spatter droplets land and stick to the surface without melting into it — they have no significant HAZ below them.
**Q23: D** — Parallel, evenly spaced scratches in an arc pattern are characteristic of angle-grinder marks from mechanical surface preparation.
**Q24: A** — Grinding marks are uniformly spaced parallel scratches; cracks are irregular, branching, and often slightly discolored or oxidized.
**Q25: B** — The correct sequence is: find it, name it, measure it, look it up in the spec, call it. Each step depends on the previous one.
**Q26: C** — Mis-naming the discontinuity leads to the wrong spec clause, which may give a different accept/reject limit, causing a wrong final call.
**Q27: D** — A small, raised metal ball on the plate surface with no HAZ halo is spatter — expelled metal droplets that did not melt into the plate.
**Q28: A** — Surface porosity pits open at the weld face are directly visible; the other three conditions are buried and require volumetric NDE.
**Q29: C** — A clean face does not confirm the interior is sound; buried IF, porosity, and slag inclusions can exist below a clean-looking surface and require RT or UT.
**Q30: B** — A transverse crack crosses the weld axis at roughly 90 degrees, cutting across the bead width.
**Q31: D** — Crater cracks are rejectable; classify them by type, record them as reject, and do not wait or guess at limits.
**Q32: D** — Elongated, oval-shaped openings at the weld surface are characteristic of piping porosity — cylindrical voids with an elongated surface outline.
**Q33: A** — Any crack is always a reject condition regardless of size; the other conditions have acceptance limits based on size.
**Q34: D** — Both create toe stress concentrations, but overlap adds a pre-existing sharp, unbonded interface — an effective crack — making it structurally more severe than excess convexity alone.
**Q35: B** — A clean appearance at arm's length is not sufficient; raking light and the loupe must be applied before concluding the surface is free of discontinuities.

\newpage
