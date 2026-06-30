<!-- drafting-notes
Ch 6: Discontinuities and Defects. All original prose — no AWS A3.0/D1.1 text, tables, or
acceptance-limit values reproduced. Standards are NAMED only (A3.0 governs terms/definitions;
D1.1 sets acceptance criteria for structural steel) with a one-line statement of what they
govern; no clause text, no shade numbers, no numeric acceptance limits quoted.
KEY CONCEPT taught: discontinuity = any interruption in uniform structure; DEFECT = a
discontinuity that exceeds the code's acceptance limit (rejectable). This distinction is
the single most-tested idea in this chapter and is stated in our own words.
Causes/fixes and surface-vs-subsurface classification are general welding-engineering
knowledge taught descriptively. Any specific numeric threshold or code-tied limit is either
avoided (taught as "the code sets a limit") or [VERIFY]-tagged. No exact undercut depths or
porosity sizes are stated as fact.
Follows the locked 4-beat format and drill/answer-key blocks from Ch 1. Comment stripped at build.
-->

\newpage

# Chapter 6 · Discontinuities and Defects

This is the chapter the whole exam orbits. An inspector is paid to find the flaws
in a weld, name them correctly, judge whether the code allows them, and document
the call. Get the vocabulary exact and the accept-or-reject logic clean, and a
large block of Part A questions falls into place. The trap in this chapter is
loose language — calling everything a "defect." The exam rewards precision, so we
start with the one distinction that separates a trained inspector from a bystander.

## 6.1 Discontinuity versus defect — the one distinction that matters

**what it is.** A **discontinuity** is *any* interruption in the normal, uniform
structure of a weld or base metal — a pore, a bit of trapped slag, a change in
shape. It is a neutral word: it simply means "something is not continuous here."
A **defect** is narrower. A defect is a discontinuity that is **bad enough to be
rejected** under the governing code — one that exceeds the code's acceptance
limit. Every defect is a discontinuity; not every discontinuity is a defect.

**why it matters.** The code, not the inspector's opinion, draws the line. A small
pore may be a perfectly acceptable discontinuity on one job and a rejectable
defect on another, depending on which code applies and what limit it sets. The
inspector measures the discontinuity, compares it to the acceptance criteria, and
only *then* may use the word "defect."

**on the test.** Expect a question that hinges entirely on this wording: "All
defects are discontinuities, but not all discontinuities are defects — true or
false?" (True.) Or it will describe a tiny, in-limit flaw and ask whether it is a
"defect." If it passes the code limit, it is a discontinuity, not a defect.

**memory hook.** **A defect is a discontinuity that broke the rules.**

## 6.2 Surface versus subsurface — where the flaw lives

**what it is.** Discontinuities are sorted by *location* as well as by type. A
**surface** discontinuity breaks the surface of the weld or part — you can find it
by looking, or with a method that only reads the surface. A **subsurface** (or
internal/embedded) discontinuity sits inside the weld where the eye cannot reach;
it needs a volumetric method to be found.

**why it matters.** Location decides which test will catch the flaw. Visual,
liquid penetrant, and the surface form of magnetic particle testing find
**surface** flaws. Radiography and ultrasonic testing look **inside** the metal
for subsurface flaws. If you misjudge where a flaw lives, you choose the wrong
test and miss it.

**on the test.** You will be asked to classify a named discontinuity as surface or
subsurface. Memorize the usual home of each: undercut, overlap, underfill, surface
porosity, arc strikes, and spatter are **surface**; incomplete fusion, incomplete
joint penetration, slag inclusions, and most porosity are typically **subsurface**
(though any of these can also break the surface). Cracks can be either.

**memory hook.** **Surface flaws you can see or touch; subsurface flaws you must
shoot or scan.**

## 6.3 Porosity — gas trapped in the weld

**what it is.** **Porosity** is rounded, gas-filled voids frozen into the weld
metal. As the molten pool solidifies, dissolved gas tries to escape; gas that
cannot get out in time is trapped as a smooth-walled cavity. Because it forms from
gas bubbles, porosity is almost always **rounded**, which helps tell it apart from
the sharp, crack-like flaws.

**why it matters.** Porosity reduces the solid cross-section carrying load and can
signal a contamination or shielding problem in the process. Rounded voids are less
dangerous than sharp cracks because they don't concentrate stress as severely, but
enough of them — or one large one — still weakens the joint and the code will
reject it past a limit.

**on the test.** Know the common **types** by their pattern and recognize the
likely cause behind each:

- **Scattered (uniformly distributed) porosity** — pores spread fairly evenly
  through the weld.
- **Cluster porosity** — pores grouped in a localized bunch, often tied to
  starts and stops.
- **Linear porosity** — pores aligned in a row, frequently following a joint
  edge, root, or interpass boundary.
- **Piping porosity (wormhole)** — an elongated, tube-shaped gas channel
  stretching toward the surface, often at the root.

**Likely causes:** lost or poor gas shielding (wind, too-high gas flow causing
turbulence, a clogged nozzle), moisture or contamination (damp electrodes,
oil, rust, mill scale), too long an arc, or dirty base metal. **Likely fixes:**
restore proper shielding, dry and store electrodes correctly, clean the joint,
and control arc length.

**memory hook.** **Porosity is round and full of gas — trapped bubbles, not
breaks.**

## 6.4 Slag inclusions — nonmetallic leftovers trapped inside

**what it is.** A **slag inclusion** is nonmetallic solid material — the slag
produced by a flux-bearing process — trapped inside the weld instead of floating
to the top and being chipped off. It shows up in processes that produce slag
(stick welding, flux-cored, submerged arc), where slag from one pass is not
cleaned before the next pass covers it.

**why it matters.** Slag is weaker than weld metal and can have irregular, sharp
edges that concentrate stress. Because it is usually elongated or irregular rather
than round, it can be more harmful than scattered porosity, and the code limits it
more tightly.

**on the test.** Tie slag to **flux processes** and to **poor interpass
cleaning**. Causes include failing to remove slag between passes, a joint design
too tight or angled to let slag float free, too low a travel speed letting slag
run ahead of the pool, or improper electrode handling. The fix is grind/chip and
clean each pass, open the joint geometry, and adjust technique. Slag is normally a
**subsurface** flaw but can surface.

**memory hook.** **Slag inclusions: clean each pass, or you weld the trash in.**

## 6.5 Incomplete fusion — metal that never melted together

**what it is.** **Incomplete fusion** (also called **lack of fusion**) is a
failure of the weld metal to fuse with the base metal or with a previous weld bead.
The metals touch but never melted into one another, leaving an unbonded boundary.
It can occur along a sidewall, between passes, or at the root.

**why it matters.** This is a serious flaw: the joint looks filled but the metals
are not actually joined along that face, so the load path is broken. The unbonded
line is often tight and crack-like, making it a strong stress raiser and a tough
find for some testing methods.

**on the test.** Causes point to **not enough heat or wrong technique**: heat input
too low, travel speed too high, a too-small included angle, an electrode angle that
washes the arc away from the sidewall, or welding over dirty or oxidized surfaces.
Fixes: raise heat input, slow down, correct electrode angle, open the groove, and
clean. Distinguish it from incomplete *penetration*, which is about the **root**,
while incomplete fusion is about **bonding between faces**.

**memory hook.** **Incomplete fusion: it touched but never melted — no bond.**

## 6.6 Incomplete joint penetration — the root that didn't fill

**what it is.** **Incomplete joint penetration (IJP)** means the weld metal did not
extend through the joint thickness as the design required — the **root** of the
joint is not fully filled or fused as intended. It is specifically a **root-region**
shortfall: the weld stopped short of the depth the joint called for.

**why it matters.** An unfilled root leaves a built-in notch at the most
stress-loaded part of many joints, and the missing throat reduces strength. In
some single-sided pipe and plate joints a controlled amount may be allowed, but
where full penetration is required, IJP is a rejectable defect.

**on the test.** Causes are **root-focused**: a root opening too narrow, a root
face too large, travel speed too high, heat input too low, or an electrode too
large to reach the root. Fixes: widen the root opening, reduce the root face,
slow down, raise heat, or use a smaller electrode for the root pass. Keep the
exam's distinction crisp — **penetration is a root/depth problem; fusion is a
bonding problem.** Both are typically **subsurface**.

**memory hook.** **Penetration = depth at the root; fusion = bond at the face.**

## 6.7 Undercut — a groove melted into the base metal

**what it is.** **Undercut** is a groove melted into the base metal **along the
toe** (the edge) of the weld that the weld metal failed to fill back in. It leaves
the base metal thinner than it should be right where the weld meets it.

**why it matters.** Undercut both removes load-carrying base metal and creates a
sharp notch at the weld toe — a classic stress concentration where fatigue cracks
like to start. The governing code sets the allowable limit on undercut depth and
length — and that limit can change with the joint and the loading — so the
inspector measures the undercut and compares it to whatever the applicable code
allows rather than to any fixed number.

**why it matters (further).** Because it is a **surface** flaw at the toe, undercut
is a high-yield visual-inspection item — exactly the kind of flaw an inspector
catches with a gauge and good light.

**on the test.** Causes: too much current/heat, too long an arc, too fast a travel
speed, wrong electrode angle, or an erratic weave. Fixes: lower current, shorten
the arc, slow down, and correct angle and technique. Know it is found at the
**weld toe** and is a **surface** discontinuity.

**memory hook.** **Undercut eats the edge — too hot, too fast, a notch at the toe.**

## 6.8 Overlap — weld metal lapped over without fusing

**what it is.** **Overlap** is weld metal that has rolled or flowed over the base
metal at the toe **without fusing to it** — cold metal lying on top of the surface
like icing that never bonded. It often looks like a lip or overhang at the toe.

**why it matters.** Overlap creates a sharp crevice between the unfused weld lip
and the base metal — another stress-raising notch and a spot where cracks and
corrosion can begin. It is, in effect, a lack-of-fusion condition at the surface,
so it is a surface defect when it exceeds limits.

**on the test.** Don't confuse **overlap** (metal lapped over, *unfused*) with a
simple convex reinforcement (which *is* fused). Causes: travel speed too slow,
current too low, wrong electrode angle, too large an electrode, or too much weld
metal deposited too cold. Fixes: increase travel speed, adjust current and angle,
and control deposition. Overlap is a **surface** flaw at the **toe**.

**memory hook.** **Overlap laps over but never bonds — a cold lip at the toe.**

## 6.9 Underfill — not enough weld metal

**what it is.** **Underfill** is a depression where the finished weld surface sits
**below** the adjacent base metal surface — the groove or fillet simply was not
filled to the required level, leaving the weld thinner than designed.

**why it matters.** A thin, under-filled weld has a reduced throat or
cross-section, so it carries less load than the design assumed. It is a
straightforward **surface** condition that visual inspection and a gauge will
catch.

**on the test.** Causes: too few passes, travel speed too high, or insufficient
filler deposited. The fix is simple — add weld metal (more passes/fill) and
control travel speed. Contrast it with overlap (too much, unfused) and undercut (a
groove in the base metal at the toe). Underfill is the **"not enough fill"** flaw.

**memory hook.** **Underfill is under-full — the weld came up short.**

## 6.10 Cracks — the most serious discontinuity

**what it is.** A **crack** is a sharp, fracture-type discontinuity with a very
small tip radius — essentially a fissure in the metal. Of all discontinuities,
cracks are treated as the most serious because the sharp tip concentrates stress
intensely and can grow under load.

**why it matters.** Because cracks are such severe stress raisers and can propagate,
most codes treat any crack as a **defect regardless of size** — that is, cracks are
generally **not acceptable at all** and must be removed and repaired. This zero-
tolerance posture toward cracks is a favorite exam point; treat the governing code's
acceptance section as the final word on any specific wording or exception.

**on the test — crack types and locations.** Know the family:

- **Hot cracks** form at high temperature while the weld is solidifying
  (solidification cracking) or in the heat-affected zone (liquation cracking).
  They tend to follow grain boundaries and are linked to contamination such as
  sulfur and to high restraint.
- **Cold cracks** form after the weld has cooled, sometimes hours later
  (delayed cracking). The classic cause is **hydrogen-induced (underbead)
  cracking** — hydrogen plus a hard, brittle microstructure plus tensile stress.
- **By location:** a **longitudinal** crack runs along the weld axis; a
  **transverse** crack runs across it; a **crater** crack forms in the crater at
  a weld stop; **throat** and **toe** cracks are named for where they appear;
  **underbead** and **heat-affected-zone** cracks sit in the base metal next to
  the weld.

**likely causes and fixes.** High restraint, rapid cooling, hydrogen pickup
(damp electrodes, moisture), poor crater fill, and high-sulfur or high-carbon
material drive cracking. Fixes target the cause: control hydrogen (dry, properly
stored low-hydrogen electrodes), apply preheat and controlled cooling, fill craters,
reduce restraint, and choose suitable filler. Cracks may be **surface or
subsurface**.

**memory hook.** **Cracks are sharp, cracks spread — usually reject every one.**

## 6.11 Arc strikes, spatter, and lamellar tearing

**what it is.** Three more flaws round out the chapter:

- **Arc strike** — a small spot of melted/re-solidified metal where the arc was
  struck (or accidentally touched down) **outside** the weld joint, on the base
  metal. It creates a tiny, rapidly cooled hard spot that can crack.
- **Spatter** — small droplets of weld metal thrown out of the pool that stick to
  the surface beside the weld. Mostly a cleanliness and appearance issue, though
  it can hide other flaws and, on some critical surfaces, must be removed.
- **Lamellar tearing** — a step-like, terraced crack in the **base metal**,
  parallel to the rolled surface, caused by through-thickness (short-transverse)
  shrinkage stress pulling apart non-metallic inclusions stacked in layers from
  the rolling process. It shows up under highly restrained, thick joints loaded
  through the plate thickness.

**why it matters.** Arc strikes are dangerous out of proportion to their size — a
hard, brittle spot in an unintended place can start a crack in service, so codes
often require them to be removed and the area checked. Spatter is usually
cosmetic but governed on critical work. Lamellar tearing is a base-metal failure
mode that drives joint-design and steel-selection decisions.

**on the test.** Match each to its key fact: arc strike = **a hard spot outside
the joint**, remove and inspect; spatter = **stuck droplets**, mainly cleanliness;
lamellar tearing = **terraced tear in the base metal from through-thickness stress
on layered inclusions**. Arc strikes and spatter are **surface**; lamellar tearing
is in the base metal, often **subsurface**.

**memory hook.** **Strike outside = hard spot; spatter = droplets; lamellar =
layers torn through the plate.**

## 6.12 Putting it together — the inspector's flaw checklist

**what it is.** A working inspector runs every indication through the same loop:
**name it** (correct term), **locate it** (surface or subsurface), **measure it**
(size, length, depth), **judge it** (compare to the code's acceptance criteria),
and **record it** (document accept or reject).

**why it matters.** The exam mirrors that loop. Most discontinuity questions are
really asking one of those five things: what is it called, where does it live,
what caused it, how is it fixed, or is it a defect under the code.

**on the test.** When a question describes a flaw, identify which step it is
testing. A "what caused this?" question wants the cause list; a "is this
acceptable?" question wants the discontinuity-versus-defect logic and the fact
that the **code** sets the limit.

**memory hook.** **Name it, place it, measure it, judge it, record it.**

\newpage

## Chapter 6 Drill

**Q1.** Which statement correctly describes the relationship between a discontinuity and a defect?
A. Every discontinuity is automatically a defect
B. A defect and a discontinuity mean exactly the same thing
C. A defect is a discontinuity that exceeds the code's acceptance limit
D. A discontinuity is more serious than a defect

**Q2.** A small pore is found in a weld and measured to be well within the code's allowable limit. It is best called:
A. A defect
B. A rejectable indication
C. An acceptable discontinuity
D. A crack

**Q3.** Porosity in a weld is almost always what shape?
A. Rounded
B. Sharp and crack-like
C. Terraced and step-like
D. Flat and planar

**Q4.** An elongated, tube-shaped gas channel running toward the surface, often at the root, is called:
A. Cluster porosity
B. Scattered porosity
C. Slag inclusion
D. Piping porosity (wormhole)

**Q5.** A weld made with a flux-bearing process shows trapped nonmetallic material between passes. The most likely flaw is:
A. Slag inclusion
B. Undercut
C. Overlap
D. Arc strike

**Q6.** The most common cause of slag inclusions is:
A. Excess shielding gas flow
B. Failure to clean slag between passes
C. Too high a preheat temperature
D. An overly wide root opening

**Q7.** Incomplete fusion is best defined as:
A. A rounded gas void in the weld
B. Weld metal sitting below the base metal surface
C. A groove melted into the toe of the weld
D. A failure of the weld metal to fuse with the base metal or a prior bead

**Q8.** Incomplete joint penetration is specifically a problem at the:
A. Toe of the weld
B. Weld face
C. Surface reinforcement
D. Root of the joint

**Q9.** Which pair correctly separates the two flaws?
A. Fusion is a root problem; penetration is a bonding problem
B. Both are strictly surface flaws
C. Both refer only to porosity
D. Penetration is a root/depth problem; fusion is a bonding problem

**Q10.** Undercut is found at which part of the weld?
A. The center of the weld face
B. The root only
C. The toe, as a groove in the base metal
D. Inside the weld, fully subsurface

**Q11.** Which of these is a typical cause of undercut?
A. Travel speed too slow with current too low
B. Excessive current or arc length with travel speed too fast
C. Too many weld passes
D. Insufficient filler metal deposited

**Q12.** Weld metal that has rolled over the base metal at the toe without fusing to it is called:
A. Underfill
B. Overlap
C. Undercut
D. Reinforcement

**Q13.** Underfill is best described as:
A. Excess weld metal lapped over the toe
B. A weld surface that sits below the adjacent base metal
C. A rounded gas pocket
D. A terraced crack in the base metal

**Q14.** Why are cracks treated as the most serious discontinuity?
A. They are always rounded and easy to see
B. They only occur on the surface
C. They never reduce weld strength
D. Their sharp tips concentrate stress and they can propagate

**Q15.** Under most common structural codes, how are cracks generally treated?
A. Acceptable if short enough
B. Not acceptable regardless of size; remove and repair
C. Acceptable if subsurface
D. Acceptable in compression joints only

**Q16.** Hydrogen-induced (underbead) cracking is a type of:
A. Cold (delayed) crack
B. Hot crack
C. Solidification crack
D. Crater crack

**Q17.** A crack that forms in the crater at the end of a weld where the arc was broken is a:
A. Crater crack
B. Longitudinal crack
C. Transverse crack
D. Toe crack

**Q18.** Solidification (hot) cracking is most associated with:
A. Hydrogen and a hard microstructure after cooling
B. Slag left between passes
C. High temperature, grain-boundary weakness, contamination such as sulfur, and restraint
D. Spatter on the base metal

**Q19.** An accidental spot of melted and re-solidified metal struck outside the weld joint is a/an:
A. Spatter
B. Arc strike
C. Overlap
D. Slag inclusion

**Q20.** Why are arc strikes a concern despite their small size?
A. They add too much weld metal
B. They always cause porosity
C. They create a rapidly cooled hard spot that can initiate a crack
D. They only affect appearance

**Q21.** Spatter is primarily considered:
A. A cleanliness/appearance issue, though removed on critical work
B. A serious structural defect in all cases
C. A subsurface crack
D. A form of incomplete penetration

**Q22.** Lamellar tearing occurs in the:
A. Weld metal only
B. Shielding gas envelope
C. Crater at a weld stop
D. Base metal, as a step-like tear parallel to the rolled surface

**Q23.** Lamellar tearing is driven by:
A. Excess shielding gas
B. Through-thickness shrinkage stress acting on layered non-metallic inclusions
C. Too low a travel speed
D. Surface contamination only

**Q24.** Which group of flaws is normally classified as surface discontinuities?
A. Incomplete fusion, slag inclusions, internal porosity
B. Undercut, overlap, underfill, arc strikes
C. Incomplete joint penetration, lamellar tearing
D. Piping porosity deep in the root

**Q25.** Which inspection methods are suited to finding subsurface (internal) discontinuities?
A. Visual and liquid penetrant
B. Surface magnetic particle only
C. A gauge and good lighting
D. Radiographic and ultrasonic testing

**Q26.** A weld shows a tight, unbonded line along the sidewall where the metals touched but never melted together. This is:
A. Porosity
B. Undercut
C. Incomplete fusion
D. Spatter

**Q27.** Linear porosity aligned along the root or a joint edge is most directly tied to:
A. Gas trapped along that boundary, often from shielding or contamination problems
B. Excess base-metal thickness
C. Too many weld passes
D. Lamellar inclusions

**Q28.** Which statement about the discontinuity-versus-defect logic is correct?
A. The code's acceptance limit determines whether a discontinuity is a defect
B. The inspector's personal judgment, not the code, defines a defect
C. The same-size pore is a defect on every job
D. Only cracks can ever be defects

**Q29.** The best single fix for incomplete joint penetration in a root pass is to:
A. Widen the root opening, reduce the root face, and raise heat input
B. Increase travel speed and use a larger electrode
C. Add more cover passes
D. Lower the current and lengthen the arc

**Q30.** A weld surface is judged by running each indication through which inspector loop?
A. Guess, weld, hope
B. Reject everything, then re-test
C. Name it, locate it, measure it, judge it, record it
D. Accept everything within sight

\newpage

### Chapter 6 — Answer Key

**Q1: C** — A defect is specifically a discontinuity that exceeds the code's acceptance limit; the two terms are not the same.
**Q2: C** — Within the code limit, it is an acceptable discontinuity, not a defect.
**Q3: A** — Porosity forms from trapped gas bubbles, so it is almost always rounded.
**Q4: D** — A tube-shaped gas channel toward the surface, often at the root, is piping porosity (wormhole).
**Q5: A** — Trapped nonmetallic material from a flux process between passes is a slag inclusion.
**Q6: B** — The leading cause of slag inclusions is failing to clean slag between passes.
**Q7: D** — Incomplete (lack of) fusion is a failure of weld metal to fuse with the base metal or a prior bead.
**Q8: D** — Incomplete joint penetration is a root-region shortfall; the weld did not extend through the joint as required.
**Q9: D** — Penetration is a root/depth problem; fusion is a bonding (between-faces) problem.
**Q10: C** — Undercut is a groove melted into the base metal at the toe of the weld.
**Q11: B** — Excess current/heat or arc length with too-fast travel typically causes undercut.
**Q12: B** — Weld metal lapped over the toe without fusing is overlap.
**Q13: B** — Underfill is a weld surface that sits below the adjacent base metal — not enough fill.
**Q14: D** — Cracks have sharp tips that concentrate stress and can propagate under load.
**Q15: B** — Most common structural codes reject cracks regardless of size; they must be removed and repaired.
**Q16: A** — Hydrogen-induced (underbead) cracking is a cold, often delayed crack.
**Q17: A** — A crack in the weld crater at the arc-break point is a crater crack.
**Q18: C** — Hot/solidification cracking ties to high temperature, grain-boundary weakness, contamination such as sulfur, and restraint.
**Q19: B** — A melted spot struck outside the joint is an arc strike.
**Q20: C** — Arc strikes create a rapidly cooled hard spot that can initiate a crack.
**Q21: A** — Spatter is mainly a cleanliness/appearance issue, removed on critical work.
**Q22: D** — Lamellar tearing is a step-like tear in the base metal parallel to the rolled surface.
**Q23: B** — It is driven by through-thickness shrinkage stress acting on layered non-metallic inclusions.
**Q24: B** — Undercut, overlap, underfill, and arc strikes are normally surface discontinuities.
**Q25: D** — Radiographic and ultrasonic testing are volumetric methods for subsurface flaws.
**Q26: C** — A tight, unbonded line where metals touched but never melted is incomplete fusion.
**Q27: A** — Linear porosity along a boundary comes from gas trapped there, often from shielding or contamination problems.
**Q28: A** — The code's acceptance limit, not personal judgment, determines whether a discontinuity is a defect.
**Q29: A** — Widening the root opening, reducing the root face, and raising heat input correct incomplete joint penetration.
**Q30: C** — Inspectors name it, locate it, measure it, judge it against the code, and record it.

\newpage
