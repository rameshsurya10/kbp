# Chapter 6 — Weld Discontinuities and Defects

Every weld has flaws of some kind. The inspector's job is not to find a perfect weld, because there is no such thing. The job is to find what is there, name it correctly, measure it, and then let the governing code decide whether it can stay.

This chapter teaches you to recognize the common weld discontinuities by sight, the way they appear in a cross-section drawing or on the surface of a bead. For each one you will learn where it sits, what usually causes it, which inspection method is most likely to find it, and how the welder can prevent it.

## Discontinuity, Defect and Indication

Three words get mixed up on the job and on the exam. Keep them separate.

### Discontinuity

A **discontinuity** is a break in the otherwise even, consistent makeup of the weld or the metal around it. A gas pocket, a piece of trapped slag, a crack, a notch at the toe, or even a bead that is too tall are all discontinuities. The word carries no judgment. It only says "something here is not uniform."

### Defect

A **defect** is a discontinuity that is too large, too many, or of a type the governing code does not allow. In other words, a defect is a discontinuity that exceeds the acceptance criteria. Once a discontinuity is called a defect, the part is rejectable until the defect is repaired or accepted through an engineering decision.

The key point is who decides. The code, the contract or the drawing sets the acceptance criteria. The inspector does not. Two welds with the same small pore may get different answers: one built to a strict pressure-vessel code may reject it, while one built to a structural code for static loading may accept it. A good inspector can say "I do not like the look of this weld," but cannot reject it for that reason alone. You compare what you measure to the written limit, and the limit wins.

> **Memory aid:** Every defect is a discontinuity, but not every discontinuity is a defect. The code draws the line between them.

### Indication

An **indication** is the signal that an inspection method gives you: a red bleed-out line in penetrant testing, a buildup of magnetic particles, a dark spot on a radiograph, or a spike on an ultrasonic screen. An indication is evidence, not a conclusion. It must be interpreted. Some indications come from real discontinuities (relevant indications). Others come from the shape of the part, such as the edge of a weld reinforcement on a radiograph or a sharp change in section during magnetic particle testing (nonrelevant indications). Some come from poor technique, such as penetrant trapped in a scratch that was never cleaned (false indications).

The order of events is: the method produces an **indication**; the inspector interprets it as a **discontinuity** and identifies its type and size; the code's acceptance criteria decide whether that discontinuity is a **defect**.

> **What the exam asks:** Expect a definition question that asks which term means "rejectable." The answer is defect, and the thing that makes it rejectable is the acceptance criteria of the governing code, not the inspector's opinion.

## Planar and Volumetric Discontinuities

Discontinuities can also be sorted by their shape.

A **volumetric** discontinuity has real size in all three directions. Think of a gas pore (a little sphere) or a lump of slag. Volumetric discontinuities tend to have rounded edges.

A **planar** discontinuity is essentially flat. It has length and height but almost no width, like a sheet of paper. Cracks, incomplete fusion and incomplete joint penetration are planar or close to it. Laminations and lamellar tearing in the base metal are planar too.

Planar discontinuities are more serious for two reasons.

1. **Sharp edges concentrate stress.** A rounded pore spreads load around itself. A crack or an unfused sheet has a sharp tip, and stress piles up at that tip. Under repeated loading (fatigue) or at low temperature, a sharp tip can grow into a through-crack. This is why most codes allow some porosity but allow no cracks at all.
2. **They are harder to find.** Radiography (RT) sees differences in thickness in the direction of the beam. A flat crack lying edge-on to the beam shows up well, but the same crack tilted across the beam may barely show. Ultrasonic testing (UT) is the better tool for planar flaws because sound reflects strongly off a flat surface that faces the beam.

> **Memory aid:** Round is forgiving, flat is dangerous. Pores and slag are round-ish; cracks and unfused faces are flat.

> **What the exam asks:** You may be given a list and asked which item is planar. Pick the crack, the incomplete fusion or the incomplete joint penetration, and never the porosity or slag. You may also be asked why planar flaws are worse: they create sharp stress concentrations.

## How to Read the Figures in This Chapter

Every drawing in this chapter uses the same shading code, so learn it once.

- **Hatched** (diagonal lines) = base metal.
- **Gray** = weld metal.
- **White outlined shape** = a void or an unfused gap. Pores, gas pipes, the open root of an unpenetrated joint, the unfused sliver of incomplete fusion, and the notch of undercut are all white.
- **Black** = slag or a crack. Irregular black lumps are slag; thin black zigzag lines are cracks.
- **Dashed line** = the outer edge of the heat-affected zone (HAZ). The HAZ is base metal that did not melt but was heated enough to change its structure and properties. It lies between the fusion line and the dashed line.

Some figures are top views (plan views) of a bead lying in the joint between two plates. In those, the plates are plain white rectangles, the bead is gray with curved ripple marks, and the lighter circle at the right end is the crater where the welder stopped.

Figure 6-1 shows a sound single-V groove weld in cross-section. Use it as your yardstick. Notice the smooth crown that blends into both plates, the small, even bead on the root side, the fully melted groove faces, and the HAZ band on each side.

![Sound single-V groove weld in cross-section](../images/diagrams/ch06-sound-butt.png)

*Figure 6-1. A sound groove weld for comparison. The weld metal (gray) fills the groove, blends smoothly at both toes, and shows a modest, even root bead. The dashed lines mark the outer edge of the heat-affected zone in each plate.*

Figure 6-2 is the matching reference for a fillet weld in a T-joint. The face is nearly flat to slightly convex, and the two legs are about equal.

![Sound fillet weld in a T-joint](../images/diagrams/ch06-sound-fillet.png)

*Figure 6-2. A sound fillet weld for comparison. The legs on the vertical and horizontal members are about equal, and the face is close to flat, so the throat is full size.*

When you meet a picture question, compare it to these two references first and ask, "What is different?"

## Voids and Inclusions

Figure 6-3 groups the discontinuities that sit inside the weld as trapped gas or trapped solid, together with the fusion and penetration problems that most often get confused with them, plus two base-metal and fit-up conditions.

![Chart of porosity, inclusions, fusion and penetration discontinuities](../images/diagrams/ch06-chart-voids-inclusions.png)

*Figure 6-3. Voids, inclusions and related discontinuities. Compare each panel to the sound weld at top left. White marks a void or unfused gap; black marks slag.*

### Porosity

**What it is.** Porosity is a cavity left by gas that was trapped as the weld metal froze. The gas tries to bubble out of the liquid puddle. If the metal freezes first, the bubble stays.

**Where and how it looks.** Porosity sits in the weld metal. In cross-section it shows as small round white holes (Figure 6-3, top middle). On a radiograph pores appear as dark, round, sharply outlined spots, because the hole is less dense than the steel around it. Pores that break the surface can be seen by eye as small round craters on the weld face.

Porosity is described by its pattern:

- **Scattered (uniformly scattered) porosity** — pores spread through the weld with no pattern (top middle).
- **Cluster porosity** — a tight group of pores in one spot (top right). Clusters often form at a start or stop, where shielding is poor for a moment.
- **Piping porosity** — long, elongated gas holes, sometimes called wormholes, that grow in the direction the metal freezes, often reaching toward the weld face (middle row, left). Because piping pores can be long, they can approach the surface or run deep through the weld.
- **Linear (aligned) porosity** — pores lined up in a row. A line of pores often follows the root or the boundary between two passes, which hints that something else is wrong there, such as incomplete fusion or incomplete penetration. Many codes treat aligned porosity more strictly than scattered porosity for that reason.

**Causes.** Almost every cause is either *contamination* or *poor shielding*:

- Oil, grease, paint, rust, mill scale, moisture or cutting fluid on the joint or filler metal.
- Damp electrodes or damp flux (moisture breaks down to hydrogen and oxygen in the arc).
- Shielding gas flow that is too low, or so high it pulls air in by turbulence; a leaking hose or fitting; a clogged or spatter-filled nozzle; drafts and wind across the arc.
- An arc that is too long, which lets air reach the molten metal.
- Base metal or filler metal that lacks enough deoxidizers for the job.

**Found by.** VT finds surface pores. RT is excellent for internal porosity. UT can find pores but is less sensitive to small round reflectors than to flat ones.

**Prevention.** Clean the joint, keep electrodes dry and stored as the manufacturer specifies, check gas flow and the gas system, protect the arc from wind, and hold the correct arc length.

> **What the exam asks:** "Cause → discontinuity" questions love porosity. Wet electrodes, dirty joints, wind, and low or excessive gas flow all point to porosity. Be ready to name cluster versus piping versus scattered from a drawing.

### Slag Inclusion

**What it is.** A slag inclusion is nonmetallic solid material trapped in the weld metal or between the weld metal and the base metal. Slag is the glassy byproduct of flux, so slag inclusions belong to the flux-using processes: shielded metal arc (SMAW), flux cored arc (FCAW), submerged arc (SAW) and electroslag welding. They do not occur in gas tungsten arc welding, which uses no flux.

**Where and how it looks.** Slag lies inside the weld, often along the side wall of the groove or between passes. In Figure 6-3 (middle row, center) the slag shows as irregular black lumps. On a radiograph slag looks like dark, irregular, jagged shapes, less round and less sharply outlined than pores. Long thin slag lines along both sides of a root pass are sometimes called "wagon tracks."

**Causes.**

- Poor cleaning between passes; slag left on the previous bead is covered by the next one.
- A bead shape that traps slag, such as a very convex pass that leaves deep valleys at its edges, or undercut along the side wall.
- Current too low or travel too slow, so slag runs ahead of the puddle and is overrun.
- Wrong electrode angle or poor manipulation.

**Found by.** RT and UT for internal slag. Slag that is still on the surface is found by VT, and the surface must be cleaned before inspection anyway.

**Prevention.** Clean each pass thoroughly with a chipping hammer, wire brush or grinder; grind out humps and notches that trap slag; use enough current and the correct angle.

> **What the exam asks:** "Inadequate interpass cleaning" almost always leads to slag inclusion. Watch for a trap answer pairing slag with GTAW.

### Tungsten Inclusion

A **tungsten inclusion** is a particle of tungsten electrode trapped in the weld. It belongs to gas tungsten arc welding (GTAW). Common causes are dipping the tungsten into the puddle, touching the filler rod to the electrode, using too much current for the tungsten size so the tip melts or spits, and an electrode that is contaminated or poorly ground.

Tungsten is much denser than steel or aluminum. On a radiograph, a dense particle lets *less* radiation through, so a tungsten inclusion shows as a **light (white) spot**, the opposite of a pore or slag, which show dark. RT is the usual way to find it.

Prevention: keep the electrode out of the puddle, use the correct electrode size and current, and regrind or replace a contaminated tungsten before continuing.

> **What the exam asks:** If a radiograph question describes a bright white spot in a GTAW weld, the answer is tungsten inclusion. Dark spots are pores or slag; a bright spot is something denser than the weld.

### Incomplete Fusion

**What it is.** Incomplete fusion (sometimes called lack of fusion) means the weld metal did not melt into and join with the base metal, or did not join with the previous bead. The metal lies against the surface without becoming one piece with it.

**Where and how it looks.** It can occur on the groove face (side wall), between passes, or at the root. In Figure 6-3 (middle row, right) a thin white sliver runs along the left groove face. That white sliver is the unfused gap between the gray weld metal and the hatched base metal. Note its location: right at the fusion line, the boundary between weld and base metal.

**Causes.**

- Heat input too low (current too low or travel too fast) for the joint.
- Wrong electrode or gun angle, so the arc does not play on the groove face.
- A puddle that runs ahead of the arc so molten metal rolls onto cold steel. This is a known problem with short-circuiting gas metal arc welding on thick sections.
- Mill scale, oxide or slag on the surface that keeps the metals from melting together.
- A groove angle too narrow to let the arc reach the side wall.

**Found by.** Because it is planar, UT is the best method, especially angle-beam UT aimed square to the groove face. RT shows it only if the beam lines up with the flat gap. If it reaches the surface, VT, PT or MT can find it.

**Prevention.** Use enough heat, keep the arc on the leading edge of the puddle, angle the electrode toward the side walls, clean between passes, and design grooves wide enough for access.

### Incomplete Joint Penetration

**What it is.** Incomplete joint penetration (IJP) means the weld stopped short of the bottom of the joint, even though the design required it to reach all the way through. The root of the joint is left unwelded.

**Where and how it looks.** IJP sits at the root of the joint. In Figure 6-3 (bottom row, left) the weld metal stops partway down and a white open gap remains between the two root faces. On the back side of a single-welded joint you would see the unmelted root faces, often with the original square edges still visible. On a radiograph it typically appears as a straight, dark line down the center of the weld.

**Causes.**

- Root opening too small.
- Root face too thick.
- Groove angle too small for the electrode to reach the root.
- Current too low, travel too fast, or electrode too large.
- Misalignment (high-low) that puts one root face out of reach.
- For double-welded joints, poor back gouging, so the second side never reaches sound metal from the first side.

**Found by.** VT from the root side when it is accessible, RT, and UT.

**Prevention.** Prepare and fit the joint to the dimensions in the welding procedure, use the correct root-pass parameters, and back gouge to sound metal when the procedure requires it.

### Telling IJP from Incomplete Fusion

These two are the most often confused pair on the test, so slow down here.

- **Incomplete fusion** is about *melting together*. The weld metal reached the surface but did not bond to it. It can happen anywhere: groove face, between beads, or at the root.
- **Incomplete joint penetration** is about *depth*. The weld metal never reached the bottom of the joint. It is found only at the root.

Picture the difference in Figure 6-3. Incomplete fusion is a thin sliver along a slanted side wall with weld metal on both sides of it. IJP is a gap at the bottom where the root faces still face each other with no weld metal between them.

> **Memory aid:** Fusion is about *touching without joining*. Penetration is about *not getting deep enough*.

> **What the exam asks:** You will see a cross-section and must pick between incomplete fusion and IJP. Look at where the gap is (side wall or root) and whether weld metal touched the surface. Also know that both are treated as planar and are often rejectable.

## Profile Discontinuities

A weld's outside shape, its profile, matters because sudden changes of shape act like notches. Figure 6-4 shows the common groove-weld and fillet-weld profile problems. All of them can be judged by VT with the right weld gauges, which is why they are a big part of a CWI's daily work.

![Chart of weld profile discontinuities](../images/diagrams/ch06-chart-profile.png)

*Figure 6-4. Profile discontinuities. Top and middle rows: groove welds. Bottom row: fillet welds, with the sound fillet weld at middle right for comparison.*

### Undercut

**What it is.** Undercut is a notch that the arc cuts into the plate beside the weld toe (or the weld root) and that the filler metal never fills back in. In Figure 6-4 (top left) it is the white half-round notch cut into the hatched plate at the left toe. Notice that the notch is in the **base metal**, not the weld.

**Why it matters.** Undercut reduces the thickness of the base metal right where stress is highest, and its sharp bottom acts as a notch. Fatigue cracks like to start there.

**Causes.**

- Current too high or arc too long.
- Travel too fast, so the melted edge is not refilled.
- Wrong electrode angle, especially pointing too much at one member.
- Too wide a weave, or too little pause at the edges of the weave.
- In fillet welds made in the horizontal position, the upper toe on the vertical member is the classic spot, because gravity pulls the puddle down and leaves the melted edge above it empty.

**Found by.** VT, with an undercut gauge to measure depth. Codes usually limit depth and sometimes length; the governing code sets the limit.

**Prevention.** Lower the current or shorten the arc, slow down, correct the angle, and pause at the edges of a weave.

### Underfill

**What it is.** Underfill is a condition where the weld face or root surface lies below the surface of the adjacent base metal. The groove was simply not filled. In Figure 6-4 (top middle) the gray weld face sags below the top of both plates.

**Undercut versus underfill.** Undercut is a notch in the *base metal* beside the weld. Underfill is a *weld metal* surface that is too low across the weld. Undercut can sit next to a weld with perfectly good reinforcement; underfill means the whole weld face is short of the plate surface.

**Causes.** Too few passes, travel too fast on the cap, or a welder who stopped before the groove was full.

**Found by.** VT, with a straightedge or weld gauge.

**Prevention.** Add the cap passes needed to bring the weld up flush or slightly above the plate.

### Excessive Weld Reinforcement

**What it is.** Reinforcement is weld metal above the surface of the base metal on the face side. A little is normal. Too much (Figure 6-4, top right) is excessive weld reinforcement, sometimes called overfill.

**Why it matters.** Extra metal does not make the joint stronger. It makes the angle at the toe sharper, which concentrates stress and lowers fatigue life. It also wastes filler metal and time, and it can hide other problems.

**Causes.** Travel too slow, too many passes, or a cap bead that is too narrow and tall.

**Found by.** VT with a reinforcement gauge.

**Prevention.** Plan the number of passes, keep a steady travel speed, and use a weave or split cap that gives a flatter profile.

### Root Concavity

**What it is.** Root concavity, often called suck-back, is a root surface that is concave and lies below the surface of the base metal on the root side. In Figure 6-4 (middle row, left) the root of the weld is drawn up into the joint, leaving a white notch on the back side.

**Causes.** It is most common in pipe welds made in the overhead part of the joint, where gravity pulls the root puddle back up. It is also linked to too much heat in the root pass, a root opening that is too wide, and backing (purge) gas pressure that is too high and pushes the root bead up.

**Found by.** VT on the root side if you can see it (a mirror or a borescope helps in pipe), and RT, where it appears as a darker area at the root because there is less metal there.

**Prevention.** Control root heat and travel speed, keep the root opening to procedure, and set purge pressure low.

### Excessive Root Reinforcement and Melt-Through

**Melt-through** is visible root reinforcement on the back side of a joint welded from one side. Some melt-through is what you want in an open-root weld: it proves the root penetrated. When there is too much, the condition is **excessive root reinforcement** or excessive melt-through. In Figure 6-4 (middle row, center) a long drop of weld metal hangs below the back of the plates.

**Why it matters.** Inside pipe, a large root bead restricts flow, collects deposits and can break loose. It also forms sharp angles where it meets the base metal.

**Causes.** Current too high, travel too slow, root opening too wide, or root face too thin.

### Burn-Through

When the heat is so great that the root puddle falls out completely and leaves a hole, shop people call it **burn-through**. AWS treats "burn-through" as a nonstandard term and prefers describing the condition as excessive melt-through or as a hole. Either way, a hole is not acceptable; it must be repaired. The causes are the same as for excessive melt-through, carried further.

### Fillet Weld Profiles

Compare the bottom row of Figure 6-4 to the sound fillet weld at middle right.

**Excessive convexity** (bottom left). The fillet face bulges outward like a hump. A slightly convex face is normal, but a very convex one makes a sharp angle at each toe, which concentrates stress, and it can trap slag if another pass goes on top. Causes: travel too slow, current too low, or too much filler for one pass.

**Excessive concavity (insufficient throat)** (bottom middle). The fillet face is dished inward deeply. The legs may measure the right length, but the **effective throat** (the shortest distance from the root to the face) is too small, so the weld is weaker than its size suggests. A fillet weld is sized by its legs, but its strength comes from its throat, so a strongly concave fillet can be undersized even when the legs pass. Causes: travel too fast, too much current, or too much weave for the size.

**Unequal legs** (bottom right). One leg is much longer than the other. In the drawing the leg on the horizontal plate is long and the leg on the vertical plate is short. Unless the drawing calls for an unequal-leg fillet on purpose, this means the shorter leg may be undersized. Causes: electrode angle aimed too much at one member, or gravity pulling the puddle down in the horizontal position.

All three are checked by VT with a fillet weld gauge.

> **What the exam asks:** Expect "undercut or underfill?" with a drawing. Undercut is a notch in the base metal at the toe; underfill is a low weld face. For fillets, know that excessive concavity reduces the effective throat, and that excessive convexity and excessive reinforcement are mainly a problem because they sharpen the toe angle.

## Fit-Up and Base Metal Discontinuities

Some discontinuities are not caused by the welder's hands at all. They come from the steel mill or from the fitter.

### Misalignment (High-Low)

**What it is.** Misalignment, called high-low in pipe work, is an offset between the surfaces of two members that should line up. In Figure 6-3 (bottom row, right) the right plate sits higher than the left plate, and the weld has to bridge the step.

**Why it matters.** At the root, one root face may be partly out of reach of the arc, which causes incomplete joint penetration on the low side. The offset also creates a stress concentration and, in pipe, a ledge inside the bore.

**Causes.** Poor fit-up, members of different thickness or different out-of-roundness, and tack welds that shift.

**Found by.** VT and measurement with a high-low gauge before and after welding. This is a dimensional check, and it is best done at fit-up, when it can still be corrected cheaply.

**Prevention.** Careful fit-up, clamps and fixtures, and checking alignment before the root pass.

### Lamination

**What it is.** A lamination is a flat, layer-like separation inside the base metal, running parallel to the plate surface. It is created at the mill. When an ingot or slab with shrinkage voids or nonmetallic inclusions is rolled flat, those voids and inclusions are flattened into thin sheets. In Figure 6-3 (bottom row, center) the laminations are the thin lens-shaped white voids lying flat inside each plate, away from the weld.

**Why it matters.** A lamination is planar. If it reaches a plate edge that is being welded, the weld can open it up. It also blocks through-thickness load. When a lamination separates under stress, the result is sometimes called delamination.

**Found by.** Straight-beam UT from the plate surface is the standard method. Laminations can also be seen as a thin line on a cut or beveled edge, so VT, PT or MT of the prepared bevel can find ones that reach the edge. RT is poor at finding them because they lie flat, at right angles to the beam.

**Prevention.** It is a material problem, not a welding one. Order material with appropriate quality, check plate edges after cutting, and UT the material where the design requires it.

> **What the exam asks:** If a question asks which discontinuity was present before any welding was done, lamination is the answer. It sits in the base metal and runs parallel to the surface.

## Cracks

A **crack** is a fracture-type discontinuity: the metal has actually separated. Cracks have a sharp tip and are long compared with their width. They are the most dangerous discontinuities because a sharp tip under load can keep growing. Most codes do not allow any crack, whatever its size.

Cracks are named in two ways: by **where** they are and **which way** they run. Figure 6-5 shows the main types.

![Chart of crack types and surface-related discontinuities](../images/diagrams/ch06-chart-cracks-surface.png)

*Figure 6-5. Crack types in cross-section and top view, plus overlap and fillet-weld undercut. Thin black zigzag lines are cracks.*

### Hot Cracks and Cold Cracks

Before learning each location, learn the two families, because the cause tells you the prevention.

**Hot cracks** form at high temperature, while the weld metal is freezing or just after. As the metal solidifies, low-melting impurities (sulfur and phosphorus are the usual examples) are pushed to the last part to freeze, often the center of the bead. Shrinkage then pulls that weak, still-mushy zone apart. Hot cracks are therefore most common along the **centerline** and in **craters**. They are encouraged by:

- High sulfur or phosphorus in the base metal or filler.
- A bead that is deep and narrow (a high depth-to-width ratio), which freezes from both sides toward a single center plane where impurities collect.
- A concave bead surface that is too thin to resist shrinkage.
- High restraint.

**Cold cracks** form after the weld has cooled, at or near room temperature, and they may appear hours or even days after welding. The most common cold crack in steel is **hydrogen cracking** (also called hydrogen-induced or delayed cracking). It needs three things at the same time:

1. **Hydrogen** in the weld, from moisture in electrodes or flux, damp joints, oil, grease or rust.
2. **A susceptible (hard) microstructure**, usually a hard, brittle HAZ formed when a hardenable steel cools quickly.
3. **Tensile stress**, from shrinkage, restraint or applied load.

Remove any one of the three and hydrogen cracking is unlikely. That is why the cures are:

- Low-hydrogen electrodes and fluxes, stored and handled as the manufacturer and the procedure require.
- Clean, dry joints.
- **Preheat** and controlled interpass temperature, which slow the cooling rate. Slower cooling gives a softer HAZ and gives hydrogen time to escape.
- Post-weld heat treatment or post-heat when the procedure calls for it.
- Reducing restraint where possible.

Because hydrogen cracks can be delayed, some codes require a waiting period before final inspection of certain high-strength steels. The governing code sets that time.

> **Memory aid:** For hydrogen cracking think "H, H, S": Hydrogen, Hard microstructure, Stress. Break the triangle at any corner.

### Cracks by Location

**Centerline (longitudinal) crack.** Runs along the center of the weld, in the weld metal (Figure 6-5, top left). It is usually a hot crack. In a fillet weld, a crack along the center of the face is often called a throat crack. Causes: deep, narrow beads, high sulfur, high restraint, concave beads. Prevention: change the bead shape (wider and less deep), use filler with better crack resistance, lower restraint. Found by VT if it breaks the surface, PT or MT, and RT or UT if it is internal.

**Toe crack.** Starts at the weld toe and runs into the base metal, through the HAZ (Figure 6-5, top middle, at the right toe). The toe is a natural stress concentration, so toe cracks are often cold (hydrogen) cracks or fatigue cracks that grow in service. Excessive convexity or reinforcement, which sharpens the toe angle, makes them more likely. Found by VT, PT and MT.

**Underbead (HAZ) crack.** Lies in the heat-affected zone, just outside the fusion line, usually under the bead and often without reaching the surface (Figure 6-5, top right, running alongside the left fusion line inside the dashed HAZ boundary). It is the classic hydrogen crack: hard HAZ plus hydrogen plus stress. Because it is often subsurface, VT and PT cannot find it; UT is the best method, with RT or MT (near-surface) possible depending on depth and orientation. Prevention: everything in the hydrogen list above, especially low-hydrogen practice and preheat.

**Root crack.** Starts at the root of the weld and runs into the weld metal or base metal (Figure 6-5, middle left). The root pass is small and thin, and it takes the full shrinkage of the joint, so it cracks easily, especially with poor fit-up or a concave root. Found by VT on the root side if accessible, PT or MT on the root, and RT or UT.

**Crater crack.** Forms in the crater at the end of a weld bead, where the arc was broken (Figure 6-5, bottom left, the star-shaped cracks in the lighter end circle). When the welder simply stops, the shallow crater freezes quickly and shrinks from all sides, so the cracks often radiate in a star pattern. They are hot cracks. A crater crack can grow into a longitudinal crack when the next bead is laid over it. Prevention: fill the crater before breaking the arc, back-step a short distance into the bead, use a crater-fill function, or run off onto a run-off tab. Found by VT and PT or MT.

### Cracks by Direction

**Longitudinal crack.** Runs parallel to the weld axis (Figure 6-5, middle right, a zigzag line along the length of the bead in top view). A centerline crack is a type of longitudinal crack.

**Transverse crack.** Runs across the weld, at right angles to the weld axis (Figure 6-5, middle center). Transverse cracks can stay in the weld metal or extend into the HAZ and base metal. They are often linked to hydrogen and to high-strength weld metal under longitudinal shrinkage stress.

> **What the exam asks:** Know the hot/cold split: centerline and crater cracks are typically hot cracks; underbead and many toe cracks are cold hydrogen cracks. Know the three requirements for hydrogen cracking and that preheat helps by slowing the cooling rate. Expect to name a crack from its location in a drawing.

## Overlap

**What it is.** Overlap is weld metal that has flowed out beyond the weld toe (or root) and is lying on the base metal surface **without fusing** to it. It is sometimes called cold lap or rollover. In Figure 6-5 (bottom middle) a tongue of gray weld metal sticks out past the lower toe of the fillet and rests on top of the horizontal plate.

**Why it matters.** Underneath the overlap is an unfused, crack-like gap with a sharp edge at the toe. In effect it is incomplete fusion at the surface, and it is a notch.

**Causes.** Travel too slow, so the puddle gets ahead and rolls over the cold plate; current too low; wrong electrode angle; in the horizontal position, gravity pulling a large puddle down onto the lower plate.

**Found by.** VT, often confirmed with PT or MT along the toe line.

**Prevention.** Correct travel speed and angle, enough current, and smaller beads in the horizontal position.

### Overlap versus Undercut

Overlap and undercut are mirror images. Undercut *removes* metal at the toe (a notch melted into the base metal). Overlap *adds* unfused metal past the toe. In Figure 6-5, compare the overlap drawing at bottom middle with the fillet-weld undercut at bottom right, where a white notch has been melted into the vertical member just above the upper toe of the fillet. Both are toe problems, and both create notches, but for opposite reasons: undercut usually means too much heat at the edge, and overlap usually means too little heat or too much metal.

> **What the exam asks:** In fillet weld drawings, a notch above the upper toe on the vertical member is undercut; extra unfused metal past the lower toe on the horizontal member is overlap. Do not confuse overlap with excessive convexity, which is a bulging face that is still fused at its toes.

## Lamellar Tearing, Arc Strikes and Spatter

Figure 6-6 shows three conditions that sit outside the normal cross-section view: one deep in the base metal under a T-joint and two on the plate surface beside a bead.

![Chart of lamellar tearing, arc strike and spatter](../images/diagrams/ch06-chart-other.png)

*Figure 6-6. Left: lamellar tearing in the base plate under a double fillet T-joint. Center and right: top views of an arc strike and spatter on the plates beside a weld bead.*

### Lamellar Tearing

**What it is.** Lamellar tearing is a crack-like separation in the base metal, under or near the weld, with a stepped or terrace-like shape. In Figure 6-6 (left) the black line in the bottom plate runs parallel to the surface in short flat steps joined by short vertical jumps.

**Why it happens.** Rolled plate contains nonmetallic inclusions (sulfides are the classic ones) that rolling has flattened into thin sheets parallel to the surface. These sheets make the plate weak in the **through-thickness direction** (sometimes called the short-transverse or Z direction). When a large weld on a T-joint or corner joint shrinks, it pulls on the plate surface in exactly that direction. The flat inclusion layers open up, and the tears link from one layer to the next by short shear steps, which is where the terrace pattern comes from.

**Where.** In the base metal, under T-joints and corner joints, usually in thick plate with large welds and high restraint.

**Found by.** UT. If the tear runs out to a plate edge, it can be seen by VT, PT or MT on that edge.

**Prevention.**

- Use steel with low sulfur and guaranteed through-thickness ductility (often called Z-quality steel).
- Change the joint design so the weld does not pull directly through the thickness of the plate.
- **Butter** the surface first: lay a layer of weld metal on the plate face, then make the joint weld onto the buttering.
- Use smaller welds and reduce restraint where the design allows.

### Lamellar Tearing versus Lamination

Both are flat and lie in the base metal, parallel to the surface, and both trace back to inclusions in rolled plate. The difference is cause and timing. A **lamination** exists before welding; it was made at the mill. **Lamellar tearing** is caused by welding shrinkage stress acting through the thickness of the plate, and it has the stepped terrace shape. A lamination is a single smooth layer.

### Arc Strike

**What it is.** An arc strike is a spot where the arc touched the base metal outside the weld, either by accident or by striking the arc away from the joint. It leaves a small area of remelted metal and heat-affected metal, sometimes with a small pit or crater. In Figure 6-6 (center) the arc strike is the small oval mark with a dark center on the upper plate, well away from the bead.

**Why it matters.** The spot is heated and cooled very quickly. In hardenable steels this forms a small, hard, brittle zone that can contain tiny cracks, and that becomes a starting point for fatigue or brittle fracture. Many codes do not allow arc strikes to be left on the work, especially on critical or high-strength material.

**Causes.** Striking the arc outside the joint; a worn electrode holder or cable touching the work; a poor ground (work) connection that arcs.

**Found by.** VT. After an arc strike is ground out, the area is usually checked by MT or PT to be sure no cracks remain.

**Prevention.** Strike the arc in the joint or on a run-on tab, keep holders and cables in good repair, and make a solid work connection close to the weld.

### Spatter

**What it is.** Spatter is the small droplets of metal thrown out during welding that land on the base metal or weld but do not become part of the weld. In Figure 6-6 (right) the black dots scattered over both plates on each side of the bead are spatter.

**Why it matters.** Spatter is mostly a workmanship and coating problem, but it is not harmless. It can hide surface discontinuities from the inspector, it keeps paint and coatings from bonding, it can cause local hard spots on some steels, and loose spatter is a problem in equipment that must stay clean. Some codes and specifications require its removal.

**Causes.** Current or voltage that is too high or poorly matched to wire feed, an arc that is too long, arc blow (the arc wandering because of magnetic forces), damp electrodes, the wrong polarity, and the shielding gas (carbon dioxide alone produces more spatter in GMAW than argon-rich mixes).

**Found by.** VT.

**Prevention.** Correct settings, shorter arc, correct polarity, dry consumables, anti-spatter compound where allowed, and control of arc blow by moving the work connection or changing technique.

> **What the exam asks:** Lamellar tearing is a base-metal crack with a stepped, terrace shape under T- and corner joints, caused by through-thickness stress acting on rolled plate. Arc strikes and spatter are surface conditions found by VT; arc strikes are taken seriously because they can form hard, cracked spots.

## Finding Each Discontinuity: Matching to the Method

You will study the inspection methods in later chapters, but the matching below is often tested with this topic.

| Method | What it finds best | Key limits |
|---|---|---|
| VT (visual) | Surface conditions: profile problems, undercut, overlap, surface porosity, surface cracks, arc strikes, spatter, misalignment | Surface only; needs good lighting and clean welds |
| PT (penetrant) | Discontinuities open to the surface, such as fine cracks and pores | Cannot find anything that does not break the surface |
| MT (magnetic particle) | Surface and slightly subsurface discontinuities, especially cracks | Ferromagnetic materials only (not austenitic stainless or aluminum); best when the flaw lies across the magnetic field |
| RT (radiography) | Volumetric internal flaws: porosity, slag, tungsten (shows light), IJP | Planar flaws found only when lined up with the beam; laminations poorly found |
| UT (ultrasonic) | Planar internal flaws: cracks, incomplete fusion, laminations, lamellar tearing | Needs skilled operator and good coupling; small round flaws reflect weakly |

## Weld Metal or Base Metal?

The exam often asks where a discontinuity lives. Sort them like this:

- **Weld metal:** porosity (all forms), slag inclusion, tungsten inclusion, centerline and crater cracks, underfill, excessive reinforcement, excessive convexity or concavity, root concavity, excessive root reinforcement.
- **At the fusion boundary or joint root:** incomplete fusion (weld-to-base or weld-to-weld), incomplete joint penetration, overlap at the toe.
- **Heat-affected zone:** underbead cracks; toe cracks run from the toe into the HAZ and base metal.
- **Base metal:** undercut (a notch melted into the base metal), lamination, lamellar tearing, arc strike (on the base metal surface), spatter (on the surface).
- **Fit-up/dimensional:** misalignment (high-low), unequal fillet legs, wrong weld size.

## How the Exam Tests This Chapter

Put everything together and the questions fall into four groups.

1. **Identify from a drawing.** Compare to the sound weld. Ask where the change is (face, toe, root, side wall, HAZ, base metal) and what the shading says (white = void, black = slag or crack, gray = weld metal).
2. **Cause → discontinuity.** Contamination and poor shielding → porosity. Poor interpass cleaning → slag. Tungsten touching the puddle → tungsten inclusion. Low heat or bad angle → incomplete fusion. Tight root opening or thick root face → IJP. High current at the toe → undercut. Slow travel and low current → overlap. Hydrogen + hard HAZ + stress → underbead or toe cracks. Deep, narrow bead and high sulfur → centerline crack. Stopping without filling the crater → crater crack. Through-thickness stress on rolled plate → lamellar tearing.
3. **Which is planar?** Cracks, incomplete fusion, IJP, laminations and lamellar tearing. Planar flaws are the most serious because their sharp edges concentrate stress.
4. **Base metal or weld metal?** Use the list above. Undercut, lamination, lamellar tearing and arc strikes are the base-metal answers most often tested.

> **What the exam asks:** Many questions combine two of these ideas, such as "Which discontinuity in the base metal is caused by welding?" (lamellar tearing or undercut, not lamination) or "Which planar flaw is best found by UT?" Read every word of the stem.

## Practice Questions

![Figure for Question 6-1](../images/diagrams/ch06-porosity.png)

*Figure for Question 6-1.*

**6-1.** What discontinuity is shown in the weld metal?

A. Slag inclusion
B. Scattered porosity
C. Cluster porosity
D. Tungsten inclusion

![Figure for Question 6-2](../images/diagrams/ch06-cluster-porosity.png)

*Figure for Question 6-2.*

**6-2.** What discontinuity is shown?

A. Scattered porosity
B. Piping porosity
C. Cluster porosity
D. Slag inclusion

![Figure for Question 6-3](../images/diagrams/ch06-piping-porosity.png)

*Figure for Question 6-3.*

**6-3.** The long, narrow white voids in this weld are BEST described as:

A. Piping porosity
B. Incomplete fusion
C. Centerline cracks
D. Slag inclusions

![Figure for Question 6-4](../images/diagrams/ch06-slag-inclusion.png)

*Figure for Question 6-4.*

**6-4.** The irregular black shapes inside this weld are MOST likely:

A. Tungsten inclusions
B. Cluster porosity
C. Underbead cracks
D. Slag inclusions

![Figure for Question 6-5](../images/diagrams/ch06-incomplete-fusion.png)

*Figure for Question 6-5.*

**6-5.** What discontinuity is shown along the left groove face?

A. Incomplete joint penetration
B. Undercut
C. Incomplete fusion
D. Lamination

![Figure for Question 6-6](../images/diagrams/ch06-incomplete-joint-penetration.png)

*Figure for Question 6-6.*

**6-6.** What is the MOST likely cause of the condition shown?

A. Excessive welding current in the root pass
B. Damp electrodes
C. Inadequate cleaning between passes
D. A root face too thick or a root opening too small

![Figure for Question 6-7](../images/diagrams/ch06-undercut.png)

*Figure for Question 6-7.*

**6-7.** The condition shown at the left weld toe is:

A. Undercut
B. Underfill
C. Overlap
D. Surface porosity

![Figure for Question 6-8](../images/diagrams/ch06-underfill.png)

*Figure for Question 6-8.*

**6-8.** What discontinuity is shown?

A. Undercut
B. Root concavity
C. Underfill
D. Excessive concavity

![Figure for Question 6-9](../images/diagrams/ch06-excessive-reinforcement.png)

*Figure for Question 6-9.*

**6-9.** What discontinuity is shown?

A. Overlap
B. Excessive weld reinforcement
C. Misalignment
D. Excessive root reinforcement

![Figure for Question 6-10](../images/diagrams/ch06-root-concavity.png)

*Figure for Question 6-10.*

**6-10.** What discontinuity is shown at the root?

A. Incomplete joint penetration
B. Root crack
C. Underfill
D. Root concavity

![Figure for Question 6-11](../images/diagrams/ch06-excessive-root-reinforcement.png)

*Figure for Question 6-11.*

**6-11.** What discontinuity is shown?

A. Excessive root reinforcement
B. Root concavity
C. Excessive weld reinforcement
D. Overlap

![Figure for Question 6-12](../images/diagrams/ch06-misalignment.png)

*Figure for Question 6-12.*

**6-12.** The condition shown is BEST described as:

A. Unequal legs
B. Excessive weld reinforcement
C. Misalignment (high-low)
D. Incomplete joint penetration

![Figure for Question 6-13](../images/diagrams/ch06-lamination.png)

*Figure for Question 6-13.*

**6-13.** The thin, flat voids lying inside both plates, away from the weld, MOST likely formed:

A. During welding, from shrinkage stress through the plate thickness
B. At the mill, when the plate was rolled
C. During cooling, from hydrogen in the HAZ
D. During cutting of the bevel

![Figure for Question 6-14](../images/diagrams/ch06-centerline-crack.png)

*Figure for Question 6-14.*

**6-14.** What discontinuity is shown?

A. Piping porosity
B. Underbead crack
C. Root crack
D. Centerline crack

![Figure for Question 6-15](../images/diagrams/ch06-toe-crack.png)

*Figure for Question 6-15.*

**6-15.** What discontinuity is shown at the right side of the weld?

A. Toe crack
B. Undercut
C. Underbead crack
D. Incomplete fusion

![Figure for Question 6-16](../images/diagrams/ch06-underbead-crack.png)

*Figure for Question 6-16.*

**6-16.** The crack shown lies inside the heat-affected zone, below the surface. It is BEST described as:

A. A toe crack
B. A centerline crack
C. An underbead crack
D. A root crack

![Figure for Question 6-17](../images/diagrams/ch06-root-crack.png)

*Figure for Question 6-17.*

**6-17.** What discontinuity is shown?

A. Centerline crack
B. Root crack
C. Incomplete joint penetration
D. Root concavity

![Figure for Question 6-18](../images/diagrams/ch06-excessive-convexity.png)

*Figure for Question 6-18.*

**6-18.** Compared with a sound fillet weld, what discontinuity is shown?

A. Overlap
B. Unequal legs
C. Excessive concavity
D. Excessive convexity

![Figure for Question 6-19](../images/diagrams/ch06-insufficient-throat.png)

*Figure for Question 6-19.*

**6-19.** The fillet weld shown is MOST likely to be rejected because:

A. Its effective throat is too small
B. Its legs are unequal
C. It has overlap at the toe
D. It has undercut on the vertical member

![Figure for Question 6-20](../images/diagrams/ch06-unequal-legs.png)

*Figure for Question 6-20.*

**6-20.** What discontinuity is shown?

A. Excessive convexity
B. Overlap
C. Unequal legs
D. Excessive concavity

![Figure for Question 6-21](../images/diagrams/ch06-overlap.png)

*Figure for Question 6-21.*

**6-21.** What discontinuity is shown at the toe on the horizontal member?

A. Excessive convexity
B. Overlap
C. Spatter
D. Undercut

![Figure for Question 6-22](../images/diagrams/ch06-fillet-undercut.png)

*Figure for Question 6-22.*

**6-22.** What is the MOST likely cause of the condition shown on the vertical member?

A. Travel speed too slow with low current
B. Damp electrodes
C. Current too high or electrode aimed too much at the vertical member
D. Root opening too small

![Figure for Question 6-23](../images/diagrams/ch06-lamellar-tearing.png)

*Figure for Question 6-23.*

**6-23.** What discontinuity is shown in the base plate?

A. Lamellar tearing
B. Lamination
C. Underbead crack
D. Slag inclusion

![Figure for Question 6-24](../images/diagrams/ch06-transverse-crack.png)

*Figure for Question 6-24.*

**6-24.** This top view shows a crack running across the bead. It is a:

A. Longitudinal crack
B. Crater crack
C. Transverse crack
D. Toe crack

![Figure for Question 6-25](../images/diagrams/ch06-longitudinal-crack.png)

*Figure for Question 6-25.*

**6-25.** What discontinuity is shown in this top view?

A. Transverse crack
B. Linear porosity
C. Crater crack
D. Longitudinal crack

![Figure for Question 6-26](../images/diagrams/ch06-crater-crack.png)

*Figure for Question 6-26.*

**6-26.** Which practice would BEST have prevented the condition shown at the end of this bead?

A. Filling the crater before breaking the arc
B. Increasing travel speed at the end of the weld
C. Increasing the shielding gas flow
D. Grinding the weld toes smooth

![Figure for Question 6-27](../images/diagrams/ch06-arc-strike.png)

*Figure for Question 6-27.*

**6-27.** What discontinuity is shown on the upper plate?

A. Spatter
B. Surface porosity
C. Tungsten inclusion
D. Arc strike

![Figure for Question 6-28](../images/diagrams/ch06-spatter.png)

*Figure for Question 6-28.*

**6-28.** The many small dots on both plates beside the bead are:

A. Arc strikes
B. Spatter
C. Surface porosity
D. Slag inclusions

**6-29.** A discontinuity becomes a defect when it:

A. Can be seen without magnification
B. Is found by two different NDE methods
C. Exceeds the acceptance criteria of the governing code
D. Is located in the weld metal rather than the base metal

**6-30.** Who or what determines whether a discontinuity is rejectable?

A. The governing code, contract or drawing acceptance criteria
B. The welder who made the weld
C. The inspector's experience and personal judgment
D. The NDE technician who found the indication

**6-31.** A red bleed-out line seen during penetrant testing is BEST called:

A. A defect
B. A discontinuity
C. A rejectable indication
D. An indication

**6-32.** Which of the following is a planar discontinuity?

A. Scattered porosity
B. Slag inclusion
C. Incomplete fusion
D. Tungsten inclusion

**6-33.** Planar discontinuities are generally considered more serious than volumetric ones because they:

A. Have sharp edges that concentrate stress
B. Always break the surface
C. Contain trapped gas
D. Are always larger in size

**6-34.** Which method is generally BEST for finding internal planar discontinuities such as incomplete fusion?

A. Penetrant testing
B. Visual testing
C. Radiographic testing
D. Ultrasonic testing

**6-35.** On a radiograph of a GTAW weld, a small bright white spot is MOST likely:

A. A gas pore
B. A tungsten inclusion
C. A slag inclusion
D. Undercut

**6-36.** Slag inclusions are NOT expected in welds made by which process?

A. SMAW
B. FCAW
C. GTAW
D. SAW

**6-37.** A welder works outdoors with GMAW on a windy day. Which discontinuity is MOST likely?

A. Porosity
B. Slag inclusion
C. Lamellar tearing
D. Tungsten inclusion

**6-38.** Poor cleaning between passes in a multipass SMAW weld MOST often causes:

A. Undercut
B. Lamination
C. Crater cracks
D. Slag inclusions

**6-39.** Which is NOT one of the three conditions needed for hydrogen cracking?

A. Hydrogen in the weld
B. A hard, susceptible microstructure
C. High sulfur content in the weld metal
D. Tensile stress

**6-40.** Centerline cracks that form while the weld metal is solidifying are classified as:

A. Hot cracks
B. Cold cracks
C. Hydrogen cracks
D. Fatigue cracks

**6-41.** Some codes require a waiting period before final inspection of welds on certain high-strength steels because:

A. Porosity can rise to the surface over time
B. The weld must cool enough to read the weld gauge
C. Slag needs time to loosen before removal
D. Hydrogen cracks can form hours or days after welding

**6-42.** Preheat helps prevent hydrogen cracking MAINLY because it:

A. Burns oil and paint off the joint
B. Slows the cooling rate, giving a softer HAZ and time for hydrogen to escape
C. Increases the penetration of the root pass
D. Removes sulfur from the base metal

**6-43.** Lamellar tearing is MOST likely to occur in:

A. Thin sheet butt joints welded from one side
B. Fillet welds on aluminum
C. Thick rolled plate under a large T-joint or corner joint weld
D. Small-diameter pipe root passes

**6-44.** The standard method for finding laminations in plate before welding is:

A. Straight-beam ultrasonic testing
B. Radiographic testing
C. Visual testing of the plate surface
D. Magnetic particle testing of the plate face

**6-45.** Undercut is located in the:

A. Weld metal at the center of the face
B. Base metal adjacent to the weld toe
C. Root of the weld
D. Weld metal between passes

**6-46.** Which base-metal discontinuity exists BEFORE any welding is done?

A. Lamellar tearing
B. Undercut
C. Arc strike
D. Lamination

**6-47.** Arc strikes are a concern on hardenable steel MAINLY because they:

A. Leave a thick deposit of filler metal
B. Can form a hard, brittle spot that may contain cracks
C. Reduce the effective throat of nearby welds
D. Always cause porosity in the next pass

**6-48.** Overlap is defined as weld metal that:

A. Is higher than the surface of the base metal
B. Extends beyond the toe or root without fusing to the base metal
C. Has a convex face on a fillet weld
D. Appears on the back side of a joint welded from one side

**6-49.** Melt-through is:

A. Visible root reinforcement in a joint welded from one side
B. A concave root surface
C. Weld metal that did not fuse at the root
D. A crack through the full thickness of the weld

**6-50.** Which is the LEAST likely cause of incomplete joint penetration?

A. Root face too thick
B. Root opening too small
C. Travel speed too fast
D. Welding current too high

**6-51.** In a single-welded open-root butt joint, high-low misalignment is MOST likely to cause:

A. Porosity at the cap
B. Incomplete joint penetration on one side of the root
C. Lamination in the thinner member
D. Crater cracks at the stop

**6-52.** Excessive weld reinforcement is undesirable MAINLY because it:

A. Weakens the weld metal chemically
B. Causes porosity in the cap
C. Creates a sharper toe angle that concentrates stress and reduces fatigue life
D. Always hides undercut

**6-53.** The difference between underfill and undercut is that:

A. Underfill is a low weld face; undercut is a notch melted into the base metal at the toe
B. Underfill is in the base metal; undercut is in the weld metal
C. Underfill occurs only in fillet welds; undercut occurs only in groove welds
D. They are two names for the same discontinuity

**6-54.** Magnetic particle testing CANNOT be used on:

A. Carbon steel
B. Low-alloy steel
C. Austenitic stainless steel
D. Cast iron

**6-55.** Which discontinuity is LEAST likely to be found by penetrant testing?

A. A surface crater crack
B. A toe crack open to the surface
C. Surface porosity
D. A subsurface underbead crack

**6-56.** Crater cracks are usually:

A. Long cracks in the HAZ parallel to the weld
B. Star-shaped cracks in the crater at the end of a bead
C. Cracks in the base metal far from the weld
D. Stepped cracks under a T-joint

**6-57.** A weld bead that is deep and narrow (a high depth-to-width ratio) is MOST likely to develop:

A. Undercut
B. Centerline cracking
C. Arc strikes
D. Lamination

**6-58.** An inspector finds a single small pore on the face of a weld. What is the BEST next step?

A. Reject the weld because porosity is a defect
B. Accept the weld because porosity is volumetric
C. Ask the welder whether the weld is acceptable
D. Measure it and compare it with the acceptance criteria of the governing code

**6-59.** Which group lists only discontinuities located in the base metal?

A. Lamination, lamellar tearing, undercut
B. Porosity, slag inclusion, underfill
C. Centerline crack, crater crack, root concavity
D. Excessive convexity, overlap, piping porosity

**6-60.** Which change would MOST likely reduce spatter in GMAW?

A. Lengthening the arc
B. Switching from 100% carbon dioxide to an argon-rich shielding gas
C. Increasing the voltage well above the wire-feed setting
D. Using electrodes that have absorbed moisture
