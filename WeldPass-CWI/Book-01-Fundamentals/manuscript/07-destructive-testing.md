<!-- drafting-notes
Ch 7: Destructive testing for CWI Part A. All original, plain-English teaching — NO AWS/ASME
text, tables, or figures reproduced. Standards named only by purpose (e.g., "the structural
welding code" / "ASME Section IX" governs qualification testing) — never quoted.
Tagged with [VERIFY] every specific number tied to a code value, hardness-scale detail,
Charpy temperature, or quantitative bend/tensile threshold I am not fully certain of, because
exact acceptance values vary by code/edition and must clear an SME pass. Concepts (what each
test measures, what each reveals) are widely published engineering fundamentals and stated in
original words. Mirrors the locked Ch 1 four-beat + drill + answer-key format.
Comment stripped at build.
-->

\newpage

# Chapter 7 · Destructive Testing

Some tests find a flaw without harming the weld. Destructive tests do the
opposite — they **pull, bend, break, or cut** a sample apart to learn the truth
about it. You sacrifice the test piece to prove the procedure, the welder, or the
material is sound. As an inspector you rarely swing the hammer yourself, but you
must know what each test measures, what a failure looks like, and which test is
called for when. That is pure Part A recall, and this chapter drills it.

## 7.1 Why we destroy a weld on purpose

**what it is.** Destructive testing takes a finished weld or a coupon (a test
plate or pipe welded just for the test) and loads it until it deforms or breaks,
then reads the result. The sample is consumed — you cannot use that piece in the
real structure afterward.

**why it matters.** Some weld qualities cannot be seen from the outside or even
on a radiograph. Strength, ductility, toughness, and hardness are *mechanical*
properties — the only honest way to measure them is to apply force and watch what
happens. Destructive tests are how a welding **procedure** and a **welder** earn
their qualification before any production work begins.

**on the test.** Know the split: **destructive** tests change or break the part;
**nondestructive** tests (Chapter 8) leave it usable. A favorite question gives
you a method and asks which family it belongs to.

**memory hook.** **Destroy to prove, leave to use** — destructive sacrifices the
sample, NDT keeps it.

## 7.2 The tensile test — how strong is it?

**what it is.** A tensile test clamps a prepared specimen in a machine and pulls
it straight apart at a steady rate until it breaks. The machine records the force
and the stretch the whole way.

**why it matters.** This single test yields several headline numbers an inspector
hears constantly:

- **Tensile strength** (ultimate strength) — the highest stress the specimen
  carried before breaking. For a welded coupon, the rule of thumb in
  qualification is that the joint should be **at least as strong as the base
  metal** — and a sound joint often breaks in the base metal, not the weld.
- **Yield strength** — the stress at which the metal stops springing back and
  begins to deform permanently.
- **Elongation** — how much the specimen stretched before it broke, given as a
  percent. More elongation means more **ductility**.
- **Reduction of area** — how much the cross-section necked down at the break,
  another measure of ductility.

**on the test.** A reduced-section tensile specimen that **breaks in the base
metal at or above the required strength passes** — that tells you the weld was at
least as strong as the plate. If it breaks **in the weld below the required
value**, that is a fail. Don't confuse **yield** (start of permanent deformation)
with **ultimate** (the peak before fracture). The exact pass wording and the
required strength value come from the governing code and its edition.

**memory hook.** **Pull tells strength** — tensile answers "how hard can I pull
before it breaks?"

## 7.3 Guided bend tests — how ductile and how sound?

**what it is.** A guided bend test forces a strip cut from the weld around a
**die** of a set radius, bending it into a U. "Guided" means a machine controls
the bend so every test is the same. After bending, the inspector examines the
stretched (convex) surface for cracks and openings.

**why it matters.** Bending stretches the outer fibers hard. A ductile, sound
weld follows the curve without opening up; a brittle weld or one hiding a flaw
**cracks** as it bends. So a bend test checks **ductility and soundness at the
same time** — it exposes lack of fusion, slag, and porosity that were buried
inside.

The three common bend orientations each "look" at a different part of the joint:

- **Face bend** — bent so the **face** of the weld (the side you welded last, the
  outside) is stretched on the outside of the U. Good at revealing flaws near the
  weld face.
- **Root bend** — bent so the **root** of the weld (the bottom of the first pass)
  is stretched on the outside. Excellent for catching **incomplete root
  penetration and lack of root fusion** — the classic root-side problems.
- **Side bend** — a slice is taken **through the full thickness**, and that side
  is stretched. This puts the **entire cross-section, root to face**, under
  tension at once, which is why side bends are favored on **thicker material**.

**on the test.** Match the orientation to what it reveals: **root bend → root
fusion/penetration**, **face bend → face-side flaws**, **side bend → full
thickness, used on thicker plate.** Acceptance is usually stated as no crack or
open discontinuity exceeding a set length on the convex surface, sometimes with
an allowance for the very corners. The maximum allowed length and the corner
rule are set by the governing code, so always read acceptance from the code in
force.

**memory hook.** **Root checks the bottom, face checks the top, side checks it
all** — and thick plate gets the side bend.

## 7.4 Impact testing — Charpy V-notch toughness

**what it is.** A Charpy V-notch (CVN) impact test takes a small notched bar,
chills or heats it to a **specified temperature**, then strikes it with a swinging
pendulum hammer that snaps it in one blow. The machine reads how much **energy**
the break absorbed, usually in foot-pounds or joules.

**why it matters.** Strength alone is not enough — a weld can be strong yet
**brittle**, shattering without warning, especially when **cold**. Toughness is a
metal's ability to absorb energy and resist sudden fracture. The Charpy test
measures that toughness **at the service temperature that matters**, which is why
the test temperature is specified. Steels can pass at room temperature and fail
badly when cold; the impact test catches that **ductile-to-brittle transition**.

**why it matters (where it's read).** The notch is placed deliberately so the
break runs through the zone of interest — the **weld metal** or the
**heat-affected zone (HAZ)** — because those are the regions whose toughness an
inspector worries about.

**on the test.** Charpy = **toughness / resistance to brittle, sudden fracture**,
reported as **energy absorbed at a stated temperature**. Expect a question
pairing "impact test" with "low-temperature service" or "brittle fracture." Higher
absorbed energy = tougher = better. The exact bar size and notch geometry are
fixed by the test standard, so machine the specimen to whatever that standard
specifies.

**memory hook.** **Charpy chills it and clobbers it** — it measures toughness in
the cold.

## 7.5 Hardness testing — how does it resist denting?

**what it is.** A hardness test presses a hard **indenter** into the metal under a
known load and measures the dent. A smaller dent means a harder material. It is
fast, only lightly marks the surface, and is often called "semi-destructive" for
that reason.

**why it matters.** Hardness tracks two things an inspector cares about. First, it
roughly **correlates with tensile strength** — harder usually means stronger.
Second, and more important on a weld, a **too-hard heat-affected zone** signals a
brittle, crack-prone microstructure (often from cooling too fast). Many codes set
a **maximum hardness** for the HAZ to guard against cracking. So hardness is a
window into the metallurgy right next to the weld.

The three methods you must know differ in indenter and how they read the dent:

- **Brinell** presses a **hardened ball** under a heavy load and measures the
  **diameter** of the round dent. The big ball averages over a wide area, so
  Brinell suits **coarse, rough, or non-uniform material** like castings and
  forgings — but it leaves a large dent.
- **Rockwell** presses a **cone or small ball**, applies a minor then a major
  load, and reads hardness directly off a **depth** measurement on a dial or
  display. It is fast and common in the shop. Different **scales** (such as B and
  C) use different indenters and loads for soft versus hard metals.
- **Vickers** (and the similar **Knoop**) presses a **pointed diamond pyramid**
  and measures the tiny diagonal of the dent under a microscope. The small,
  precise impression makes Vickers ideal for **microhardness** — traversing
  across a weld to map hardness from base metal, through the HAZ, into the weld
  metal.

**on the test.** Match method to use: **Brinell → big ball, rough/heavy parts**;
**Rockwell → fast depth reading, shop-floor scales (B, C)**; **Vickers/Knoop →
tiny diamond, microhardness surveys across a weld.** A common item: which test
best maps hardness change across the HAZ? Vickers (microhardness). The specific
indenter and load that go with each Rockwell scale are defined by the hardness
standard, so pick the scale the standard assigns to your material.

**memory hook.** **Brinell big Ball, Rockwell reads Depth, Vickers tiny
Diamond.**

## 7.6 Macroetch and microetch — reading the cross-section

**what it is.** Etch tests slice the weld across its section, polish the cut face,
and apply a chemical **etchant** that darkens different regions at different
rates. The result is a map of the weld you can see.

- A **macroetch** is read with the **naked eye or a low magnifier**. It reveals
  the overall picture: number and shape of passes, **penetration depth**, **fusion
  at the edges**, the size of the HAZ, and gross flaws like cracks, lack of
  fusion, or slag.
- A **microetch** is polished finer and viewed under a **microscope** to study the
  fine **grain structure** and microscopic features.

**why it matters.** A macroetch is the fastest honest answer to "did this joint
actually fuse and penetrate the way the symbol called for?" It is widely used to
qualify procedures and to verify **fillet weld size, leg, and throat** on a real
cross-section.

**on the test.** Remember the magnification split: **macro = low/none (overall
fusion and penetration)**, **micro = high (grain structure)**. The Greek roots
help — *macro* big-picture, *micro* small detail.

**memory hook.** **Macro you see with your eyes, micro needs the 'scope.**

## 7.7 Nick-break and fillet-break tests

**what it is.** These tests **break a weld open on purpose** so the inspector can
examine the freshly exposed fracture surface inside the weld.

- A **nick-break** test notches a groove-weld coupon on each side, then breaks it
  across the weld. The exposed fracture face is read for **internal
  porosity, slag inclusions, and incomplete fusion** that no surface look would
  catch.
- A **fillet-weld break** test bends or hammers a fillet weld over until it
  fractures, forcing the break through the joint. The opened face shows whether
  the **root actually fused** — a fillet can look perfect outside while never
  fusing at its root, and this test exposes exactly that.

**why it matters.** Both are cheap, fast soundness checks that reveal **internal**
flaws. The fillet break is especially valued because the fillet root is a blind
spot for most surface and even some volumetric methods — breaking it open is the
sure way to confirm root fusion.

**on the test.** Tie **fillet-weld break → proves root fusion of a fillet**, and
**nick-break → exposes internal porosity/slag/fusion on a groove weld.** Both read
the **fracture surface**, not the outside.

**memory hook.** **Break it to see inside** — the fracture face never lies.

## 7.8 Where destructive tests are used — qualification

**what it is.** The main job of destructive testing is **qualification**: proving,
with broken samples, that a setup works *before* it is trusted in production.

- **Procedure qualification** welds a test coupon following a draft procedure, then
  destructively tests it — typically **tensile and bend** specimens, sometimes
  impact and macroetch. Passing results become the record (the PQR) that supports
  the written procedure (the WPS). Chapter 9 covers this paperwork in depth.
- **Welder/operator qualification** has a person weld a coupon, which is then bend-
  tested (or sometimes radiographed instead) to prove **that individual** can lay
  a sound weld to the procedure.

**why it matters.** Production welds are usually checked by NDT, which finds flaws
but cannot directly measure strength, ductility, or toughness. Destructive testing
on coupons supplies those mechanical guarantees **up front**, so the inspector can
trust the procedure and the welder before the real work starts.

**on the test.** Know the pairing: **destructive tests qualify procedures and
welders (on coupons); nondestructive tests inspect production welds (on the real
part).** Tensile + bend are the workhorse qualification tests. Which additional
tests are required — and whether impact testing applies — is set by the governing
code and section, which calls toughness testing only when service conditions
demand it.

**memory hook.** **Coupons get destroyed so production doesn't have to** —
qualify with destructive, inspect with NDT.

\newpage

## Chapter 7 Drill

**Q1.** What fundamentally separates a destructive test from a nondestructive test?
A. The destructive test damages or breaks the sample so it cannot be used afterward
B. Destructive tests are always cheaper
C. Destructive tests require no operator
D. Destructive tests only work on aluminum

**Q2.** A tensile test on a welded coupon is performed mainly to measure the weld's:
A. Strength and ductility under a pulling load
B. Surface roughness
C. Electrical conductivity
D. Corrosion resistance

**Q3.** In a reduced-section tensile test, a result that generally indicates a sound joint is the specimen breaking:
A. In the base metal at or above the required strength
B. In the weld below the required strength
C. At the grip ends
D. Without any measurable load

**Q4.** Yield strength is best described as the stress at which a metal:
A. Reaches its highest load before fracture
B. Melts
C. First shows surface rust
D. Begins to deform permanently instead of springing back

**Q5.** A higher percent elongation in a tensile test indicates greater:
A. Hardness
B. Ductility
C. Brittleness
D. Density

**Q6.** A guided bend test primarily evaluates a weld's:
A. Electrical resistance
B. Magnetic permeability
C. Ductility and soundness
D. Color match

**Q7.** Which bend orientation is best at revealing incomplete penetration or lack of fusion at the weld root?
A. Face bend
B. Side bend
C. Free bend
D. Root bend

**Q8.** A side bend test is generally preferred over face and root bends when the material is:
A. Very thin sheet
B. Only aluminum
C. Already known to be cracked
D. Thicker plate, because it stresses the full thickness

**Q9.** In a guided bend test, where does the inspector look for cracks?
A. The grip ends
B. The inside compressed surface only
C. Nowhere; bends are not examined
D. The convex (stretched) surface of the bend

**Q10.** The Charpy V-notch test measures a metal's:
A. Toughness — its resistance to sudden, brittle fracture
B. Tensile strength
C. Surface hardness
D. Weld penetration depth

**Q11.** Why is a Charpy specimen tested at a specified temperature?
A. Because toughness changes with temperature and service cold-temperature behavior matters
B. To control the color of the fracture
C. To make the test faster
D. Temperature has no effect on the result

**Q12.** A Charpy V-notch result is reported as:
A. A percentage of elongation
B. Energy absorbed in the break (e.g., foot-pounds or joules)
C. A hardness number
D. A diameter in millimeters

**Q13.** Which property does hardness testing most directly assess?
A. Resistance to corrosion
B. Resistance to indentation
C. Magnetic strength
D. Thermal expansion

**Q14.** A maximum hardness limit is often set for the heat-affected zone because excessive hardness suggests:
A. A brittle, crack-prone microstructure
B. A tougher, safer weld
C. Better corrosion resistance
D. Lower tensile strength

**Q15.** Which hardness test presses a hardened ball and measures the diameter of the resulting dent?
A. Rockwell
B. Vickers
C. Brinell
D. Charpy

**Q16.** Which hardness method reads hardness from indentation depth and is common for fast shop-floor checks?
A. Brinell
B. Knoop
C. Macroetch
D. Rockwell

**Q17.** To map how hardness changes across a weld from base metal through the HAZ, the best method is:
A. Brinell, because of its large dent
B. Vickers (microhardness), because of its small precise impression
C. Nick-break
D. Tensile test

**Q18.** A macroetch examination is read:
A. Only under high microscope magnification
B. With the naked eye or low magnification to show overall fusion and penetration
C. By pulling the specimen to failure
D. By measuring electrical resistance

**Q19.** A microetch differs from a macroetch mainly because it:
A. Uses no etchant
B. Destroys nothing
C. Is viewed at high magnification to study grain structure
D. Measures tensile strength

**Q20.** A nick-break test exposes which kind of flaws?
A. Internal flaws such as porosity, slag, and incomplete fusion on the fracture face
B. Only external undercut
C. Surface paint defects
D. Electrical shorts

**Q21.** The fillet-weld break test is especially valued because it confirms:
A. The fillet's color
B. Whether the fillet's root actually fused
C. The base metal's corrosion rate
D. The weld's electrical continuity

**Q22.** Destructive testing's primary role in welding is to:
A. Inspect every production weld in service
B. Replace all nondestructive testing
C. Qualify procedures and welders using sacrificial coupons
D. Measure paint thickness

**Q23.** Which pair of destructive tests are the typical workhorses of procedure and welder qualification?
A. Radiography and ultrasonics
B. Liquid penetrant and magnetic particle
C. Paint adhesion and salt spray
D. Tensile and bend tests

**Q24.** A weld can be strong yet still fail badly in cold service. Which test is designed to catch that risk?
A. Brinell hardness
B. Macroetch
C. Charpy V-notch impact test
D. Reduction-of-area measurement

**Q25.** Which statement correctly contrasts destructive testing with NDT?
A. Both leave the part usable
B. NDT measures tensile strength directly
C. Destructive tests qualify with sacrificial coupons; NDT inspects the real production part without destroying it
D. Destructive testing is only used on finished bridges in service

\newpage

### Chapter 7 — Answer Key

**Q1: A** — A destructive test damages or breaks the sample; the piece cannot be reused.
**Q2: A** — Tensile testing pulls a specimen to measure strength and ductility.
**Q3: A** — Breaking in the base metal at or above the required strength shows the weld was at least as strong as the plate.
**Q4: D** — Yield strength is where permanent (plastic) deformation begins, past the elastic springback.
**Q5: B** — Greater elongation means the metal stretched more before breaking — more ductility.
**Q6: C** — Bending stretches the outer fibers, testing ductility and revealing soundness flaws at once.
**Q7: D** — A root bend stretches the root side, exposing incomplete root penetration and lack of root fusion.
**Q8: D** — Side bends stress the full thickness, so they are favored on thicker plate.
**Q9: D** — Cracks open on the convex (stretched) outer surface of the bend, where the inspector examines.
**Q10: A** — Charpy V-notch measures toughness — resistance to sudden, brittle fracture.
**Q11: A** — Toughness drops as temperature falls, so the test temperature matches the service concern.
**Q12: B** — A Charpy result is the energy absorbed in the break, in foot-pounds or joules.
**Q13: B** — Hardness testing measures resistance to indentation from a loaded indenter.
**Q14: A** — Excess HAZ hardness signals a brittle, crack-prone microstructure, so codes cap it.
**Q15: C** — Brinell presses a hardened ball and measures the dent's diameter.
**Q16: D** — Rockwell reads hardness from indentation depth and is fast for shop use.
**Q17: B** — Vickers microhardness leaves a small precise dent, ideal for traversing across the HAZ.
**Q18: B** — A macroetch is read with the eye or low magnification to show overall fusion and penetration.
**Q19: C** — A microetch is viewed at high magnification to study grain structure.
**Q20: A** — Breaking the weld open reveals internal porosity, slag, and incomplete fusion on the fracture face.
**Q21: B** — The fillet break opens the joint to confirm the fillet's root actually fused.
**Q22: C** — Destructive testing qualifies procedures and welders using sacrificial coupons.
**Q23: D** — Tensile and bend tests are the standard qualification workhorses.
**Q24: C** — The Charpy impact test catches brittle, low-temperature fracture risk that strength tests miss.
**Q25: C** — Destructive tests destroy coupons to qualify; NDT inspects the real part without destroying it.

\newpage
