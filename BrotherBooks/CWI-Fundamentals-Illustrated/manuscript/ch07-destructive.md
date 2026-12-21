# Chapter 7 — Destructive Testing

Visual inspection and nondestructive testing tell you what a weld looks like. Destructive testing tells you how it behaves when you pull it, bend it, break it, dent it or hit it with a hammer. The price is that the sample is ruined, so these tests are run on coupons that stand in for the real work.

Chapter 5 defined strength, ductility, hardness and toughness as properties of a metal. This chapter shows how each one is measured, what the numbers mean, and what an inspector should look for when a test coupon comes back from the lab.

## Why Destroy a Good Weld?

### The Idea Behind a Test Coupon

You cannot pull a bridge girder apart to find out how strong its welds are. Instead, the welder makes a **test coupon**: a short length of joint, welded with the same process, filler metal, position, preheat and settings that will be used on the job. Specimens are then cut from that coupon and tested to destruction.

The logic is simple. If the coupon was made the same way as the production weld, its results are a fair sample of what the production weld can do. That is why the conditions used to make a coupon are recorded so carefully. A coupon welded under easier conditions than the real job proves very little.

### Where Destructive Tests Are Used

Destructive tests show up in four main places:

- **Procedure qualification.** Before a welding procedure specification (WPS) can be used, a procedure qualification record (PQR) shows that welds made by that procedure have the required strength and ductility. Tension tests and bend tests are the usual proof, sometimes with impact and hardness tests added.
- **Welder and welding operator qualification.** A performance test checks the skill of the person, not the procedure. Bend tests, fillet weld break tests, macroetch sections and nick-break tests are common here, because they reveal whether the welder fused the joint and kept it sound.
- **Material and filler metal verification.** Steel mills and filler metal makers test their products so that a material test report or certificate can state the strength and toughness of a heat of steel or a lot of electrodes.
- **Failure analysis.** When a weld cracks in service, sections are cut, etched, hardness-tested and examined to find out why.

### Your Role as Inspector

A welding inspector is often asked to witness the welding of a test coupon, mark and identify it, watch specimens being removed, and review the test results against the code. You do not need to run a tensile machine yourself, but you must understand what each test measures, what a good or bad result looks like, and who decides whether it passes. That last answer is always the same: **the governing code or specification sets the acceptance limits.**

> **What the exam asks:** Expect questions on why coupons are tested instead of production welds, and on which tests are used to qualify procedures versus welders. Remember that a coupon only means something if it was welded under the same conditions as the work.

## The Tension Test

The tension test (also called the tensile test) pulls a specimen in a straight line until it breaks. It is the main way to measure strength and one of the main ways to measure ductility.

### The Specimen

A tension specimen is not a plain strip. It has wide **grip ends** that are clamped in the jaws of the testing machine, and a narrower **reduced section** in the middle. Smooth **radii** (shoulders) blend the two. Figure 7-1 shows the shape.

![Transverse tension specimen before and after testing](../images/diagrams/ch07-tensile-specimen.png)

*Figure 7-1. A transverse tension specimen. The narrow reduced section, with the weld across its middle, is where the stretching and the break are meant to happen. Two gauge marks are placed on it before the test. Below: after testing, the specimen has necked down and fractured.*

Why make the middle narrower? Because the grips squeeze and notch the metal they hold. If the specimen were the same width everywhere, it would tend to break at the jaws, and the result would tell you about the grips instead of the metal. Narrowing the middle makes that region carry the highest stress, so the stretching and the fracture happen where you want them. The smooth shoulders avoid a sharp corner that would itself act as a notch.

Specimens come in two common shapes:

- **Rectangular (flat) specimens** are cut from plate. The weld reinforcement is usually machined flush so that the cross-section is uniform.
- **Round specimens** are machined to a cylinder. A classic size has a diameter of 0.505 in, which gives a cross-sectional area of almost exactly 0.200 in², with a 2 in gauge length. That convenient area makes the arithmetic easy.

### Transverse Versus All-Weld-Metal Specimens

Where the specimen is cut from the coupon decides what it measures.

- A **transverse** specimen is cut across the weld, so the weld sits in the middle of the reduced section with base metal and heat-affected zone (HAZ) on each side (Figure 7-1). The specimen is really testing the whole joint. It breaks at its weakest point, wherever that is.
- An **all-weld-metal** specimen is machined entirely from deposited weld metal, lengthwise along the weld. No base metal is in the reduced section. This test measures the properties of the weld metal itself: tensile strength, yield strength, elongation and reduction of area. Filler metal classification tests use all-weld-metal specimens, and so do some procedure qualifications.

### What the Machine Records

During the test, the machine slowly increases the pull and records the load. Instruments called extensometers, or simple gauge marks, track how much the specimen stretches. From the load and the original size of the specimen you calculate stress:

**Stress = load ÷ original cross-sectional area**

Load is in pounds-force (lbf) or newtons. Area is in square inches or square millimeters. Stress comes out in pounds per square inch (psi), thousands of psi (ksi), or megapascals (MPa).

### Ultimate Tensile Strength

The **ultimate tensile strength (UTS)**, or simply tensile strength, is the highest load the specimen carried divided by its *original* area:

**Tensile strength = maximum load ÷ original cross-sectional area**

*Worked example.* A round specimen has a diameter of 0.505 in, so its area is 0.200 in². The highest load on the machine dial was 13,000 lbf.

Tensile strength = 13,000 ÷ 0.200 = 65,000 psi (65 ksi).

*Second example.* A flat specimen measures 0.250 in thick by 1.500 in wide. Area = 0.250 × 1.500 = 0.375 in². Maximum load = 27,000 lbf.

Tensile strength = 27,000 ÷ 0.375 = 72,000 psi.

The most common mistake is to divide by the width or thickness alone instead of by the area (width times thickness). The second most common is to use the smaller, broken area at the end of the test. Tensile strength always uses the original area.

### Yield Strength

**Yield strength** is the stress at which the metal begins to stretch permanently (see Chapter 5). It is usually more important to a designer than tensile strength, because a part that has permanently bent out of shape has already failed its job.

Some steels show a clear yield point on the stress-strain curve, as you will see in the next section. Others do not, and for those the yield strength is found by the **0.2 percent offset method**, explained below.

### Elongation

**Elongation** measures ductility: how much the specimen stretched before it broke. Before the test, two marks are punched or scribed a set distance apart on the reduced section. That distance is the **original gauge length**, often 2 in. After the break, the two halves are fitted back together and the distance between the marks is measured again.

**Elongation % = (final gauge length − original gauge length) ÷ original gauge length × 100**

*Worked example.* Gauge marks started 2.000 in apart. After fracture they measure 2.480 in.

Elongation = (2.480 − 2.000) ÷ 2.000 × 100 = 0.480 ÷ 2.000 × 100 = 24 percent.

Note that you divide by the *original* length, not the final length. Dividing by the final length gives a smaller, wrong number.

### Reduction of Area

As a ductile specimen nears the end of the test, it thins sharply at one spot. This local thinning is called **necking**. **Reduction of area** compares the smallest cross-section at the break with the original cross-section:

**Reduction of area % = (original area − final area) ÷ original area × 100**

*Worked example.* A round specimen started with an area of 0.200 in². At the fracture, the narrowest diameter measures 0.320 in, so the final area is about 0.080 in².

Reduction of area = (0.200 − 0.080) ÷ 0.200 × 100 = 0.120 ÷ 0.200 × 100 = 60 percent.

A high reduction of area means the metal necked a great deal before it broke, which is a sign of good ductility. A brittle metal breaks with almost no neck and a very small reduction of area.

### Where It Broke and Why It Matters

For a transverse specimen, the location of the break is part of the result.

- **Break in the base metal, away from the weld.** The weld metal and HAZ were at least as strong as the base metal in this test. If the stress reached the minimum required, this is normally the best outcome you can hope for.
- **Break in the weld metal or at the fusion line.** The weld was the weak link. The specimen can still pass if the stress reached the minimum the code requires, which is usually tied to the specified minimum tensile strength of the base metal. A break here deserves a close look at the fracture surface for porosity, slag or incomplete fusion that may have reduced the area carrying the load.
- **Break with a visible discontinuity on the fracture face.** Note it and report it. Whether it fails the specimen depends on the code.

The fracture surface itself tells a story. A ductile break usually has a dull, fibrous look, often with a cup-and-cone shape on round specimens. A flat, bright, grainy face suggests a brittle break.

> **What the exam asks:** Be ready to calculate tensile strength, elongation and reduction of area, always dividing by the *original* value. Know the difference between a transverse specimen (tests the joint) and an all-weld-metal specimen (tests the deposit), and know that a transverse break in the base metal shows the weld was at least as strong as the plate.

## The Stress-Strain Curve

If you plot stress (up the side) against strain (along the bottom) for the whole tension test, you get the **stress-strain curve**. **Strain** is the change in length divided by the original length; it has no units and is often shown as a percent. Figure 7-2 shows two typical curves.

![Stress-strain curves for low-carbon steel and for a metal with no distinct yield point](../images/diagrams/ch07-stress-strain.png)

*Figure 7-2. Left: the curve for a low-carbon steel, with a straight elastic line, a yield point and plateau, a rising strain-hardening region, a peak at the ultimate tensile strength, then necking and fracture. Right: a metal with no sharp yield point, where yield strength is found with a line offset by 0.2 percent strain.*

### The Elastic Region

At first the curve is a straight, steep line. Stress and strain rise together in a fixed ratio. This is **elastic** behavior: take the load off and the specimen returns to its original length, the way a spring does. The rule that stress is proportional to strain in this region is known as **Hooke's law**.

The highest stress at which the line is still perfectly straight is the **proportional limit**. The highest stress the metal can take and still return completely to its original length is the **elastic limit**. For most steels the two are so close that they are treated as nearly the same point.

### Modulus of Elasticity

The slope of the straight elastic line is the **modulus of elasticity**, also called **Young's modulus**:

**Modulus of elasticity = stress ÷ strain (in the elastic region)**

It measures **stiffness**: how much a material resists stretching under load. Steel has a modulus of roughly 29 to 30 million psi (about 200 GPa). Aluminum is about one-third as stiff.

One fact surprises many people. Almost all steels, from soft mild steel to high-strength alloy steel, have nearly the same modulus. Heat treatment and alloying raise the yield and tensile strength a great deal, but they barely change the slope of the elastic line. A stronger steel is not a stiffer steel; it can just be loaded higher before it yields.

### The Yield Point

Low-carbon steel does something unusual when it reaches the end of its elastic range. The stress climbs to a peak called the **upper yield point**, drops slightly, and then the specimen stretches for a while at a nearly constant stress, the **lower yield point** or **yield plateau** (left side of Figure 7-2). During this stage, bands of permanent deformation spread along the specimen.

Many metals, including aluminum, stainless steel and many high-strength steels, show no sharp yield point. Their curve bends over gradually (right side of Figure 7-2). For these, the **0.2 percent offset method** is used:

1. Mark a point on the strain axis at 0.2 percent strain (0.002).
2. From that point, draw a line parallel to the straight elastic part of the curve.
3. Where that line crosses the curve, read the stress. That is the yield strength.

In plain terms, the 0.2 percent offset yield strength is the stress that leaves the metal with a small, agreed amount of permanent stretch (0.2 percent) after the load is removed.

### Strain Hardening

Past yield, the curve rises again. The metal is now deforming plastically, and as it does, it gets stronger. This is **strain hardening** (also called work hardening). Each bit of permanent stretch makes the metal harder to stretch further. It is the same effect you feel when you bend a piece of wire back and forth and it grows stiffer before it snaps.

### Ultimate Tensile Strength and Necking

The curve reaches a peak: the **ultimate tensile strength**. Up to this point the specimen stretched evenly along its reduced section. After the peak, one spot starts to thin faster than the rest, and **necking** begins. The neck carries the load on a smaller and smaller area, so the machine needs less force to keep stretching it.

Because the stress on a standard (engineering) curve is always calculated with the *original* area, the curve appears to fall after the peak. The metal in the neck is not actually getting weaker; it is just that less of it is left carrying the load. The curve ends at **fracture**.

### Reading the Curve as a Whole

The shape of the curve sums up the metal's character:

- A steep elastic line means a stiff material.
- A high peak means high strength.
- A long stretch along the bottom before fracture means high ductility.
- The total area under the curve is related to the energy the metal soaks up before it breaks, a rough measure of toughness.

A hard, brittle steel gives a tall, short curve. A soft, ductile steel gives a lower, much longer curve.

> **Memory aid:** "Spring, Stretch, Strengthen, Shrink, Snap." Elastic (spring back), yield (stretch for good), strain hardening (get stronger), necking (shrink in one spot), fracture (snap).

> **What the exam asks:** Know the order of points on the curve, that the slope of the elastic line is the modulus of elasticity, and that the 0.2 percent offset method is used when no clear yield point exists. A favorite trick: stronger steels do not have a higher modulus.

## Guided Bend Tests

The guided bend test is the workhorse of welder qualification. It is cheap, quick and very good at finding the discontinuities a welder is most likely to leave: incomplete fusion, porosity, slag and cracks. It tests **ductility and soundness**, not strength.

### How the Test Works

A strip is cut across the weld, the weld reinforcement is usually removed flush, and the strip is bent through about 180 degrees into a U shape. "Guided" means the bend is formed around a tool of a set radius, so every specimen is bent to the same severity. Figure 7-3 shows the common plunger-and-die arrangement.

![Plunger and die guided bend test before and after bending](../images/diagrams/ch07-guided-bend.png)

*Figure 7-3. In a plunger-type jig, the specimen is laid across the die with the weld centered. The plunger presses it down into a U. The outside of the bend is stretched, and that convex surface is where the inspector looks for open cracks and other discontinuities.*

When a strip is bent, the inside of the bend is squeezed and the outside is stretched. Any discontinuity sitting in the stretched outer surface gets pulled open, where you can see it. That is the whole idea: the test turns small hidden flaws into open, visible ones.

The severity of the bend depends on the **diameter of the plunger (mandrel) compared with the specimen thickness**. A smaller plunger makes a tighter bend and stretches the outer surface more. Codes set the plunger size for each material and thickness, because a stronger, less ductile metal needs a gentler bend to be judged fairly.

### Kinds of Bend Jig

- **Plunger and die (shown in Figure 7-3).** A rounded plunger pushes the specimen down between two shoulders of the die. Simple and common, often driven by a hydraulic jack.
- **Wraparound jig.** One end of the specimen is clamped, and a roller travels around a fixed mandrel, wrapping the specimen around it. This jig keeps the bend centered and is often preferred for materials whose weld and base metal differ in strength, because the softer zone cannot simply take all of the bend.
- **Roller jig.** The specimen rests on two rollers and a plunger pushes it between them. Similar in action to the plunger and die.

Whatever the jig, the weld must be centered in the bend so that the weld and both HAZs are inside the stretched region.

### Face, Root and Side Bends

The three standard bend specimens differ only in which surface ends up on the outside of the bend, where it gets stretched. Figure 7-4 shows them.

![Face, root and side bend specimens after bending](../images/diagrams/ch07-bend-specimens.png)

*Figure 7-4. A face bend puts the weld face on the outside of the U. A root bend puts the weld root on the outside. A side bend is cut so that a sawn side, showing the full weld cross-section, is on the outside. The bottom row shows what the inspector sees on the stretched surface of each.*

- **Face bend.** The weld face is on the convex side. It checks the last passes and the fusion at the toes and along the groove faces near the top.
- **Root bend.** The weld root is on the convex side. It is very good at revealing incomplete joint penetration, incomplete fusion at the root and root cracks. Root bends are where poor root passes are most often caught.
- **Side bend.** The specimen is a slice cut across the weld, and it is turned on its side so that a cut surface, showing the whole depth of the weld from face to root, is stretched. One bend examines every pass and both groove faces at once. Side bends are used on **thicker material**, where a face or root bend would be too thick to bend properly and would check only the outer layers. The code sets the thickness at which side bends replace face and root bends.

For thinner plate, qualification typically uses a pair of face and root bends; for thicker plate, side bends. Pipe coupons are handled the same way, with specimens taken from set positions around the circumference.

### What the Inspector Looks For

After bending, examine the convex surface with good light and, if allowed, a magnifier. You are looking for **open discontinuities**: cracks, opened-up porosity, slag that has torn loose, and incomplete fusion that has pulled apart along a groove face.

Points to remember:

- Measure the largest open discontinuity in any direction and add up the total if the code requires it. **The governing code sets the limits** on single and total size.
- Cracks that start at the **corners** of a specimen are often treated differently from cracks in the face, because corners can tear from the cutting and bending itself. Again, the code decides.
- A specimen that breaks in two has, in most cases, failed. Look at the fracture face to learn why.
- The weld should be inside the bent zone. A specimen bent with the weld off center has not been tested properly.

> **What the exam asks:** Know which surface is stretched in a face, root and side bend, that side bends are used on thicker material, and that a root bend is the best at catching poor root fusion and penetration. Bend tests check soundness and ductility, not strength, and the acceptance limits always come from the code.

## Fillet Weld Break and Nick-Break Tests

Both of these tests break a weld open on purpose so that you can look inside it. They are simple shop tests that need no laboratory machine beyond a press or a hammer.

![Fillet weld break test and nick-break test](../images/diagrams/ch07-break-tests.png)

*Figure 7-5. Left: in the fillet weld break test, a single fillet joins a stem to a base plate, and the stem is forced over toward the weld so that the root is pulled open. Right: in the nick-break test, saw cuts are made at each edge of a butt weld strip so that the fracture is forced through the weld metal.*

### Fillet Weld Break Test

A T-joint is welded with a single fillet weld on one side only. The stem is then pushed over toward the weld side, with a press or by hammer blows, as shown on the left of Figure 7-5. Because the weld is on one side, this bending action puts the **root of the fillet** in tension and tries to pull it apart.

One of two things happens:

- The stem bends flat against the base plate without the weld breaking, which shows a ductile, well-fused weld; or
- The weld breaks, and the broken surface is examined.

On the fracture face the inspector looks for **fusion to the root**, **porosity**, **slag** and any sign that the weld did not penetrate into the corner of the joint. The fillet break test is a favorite for welder qualification on fillet welds, because incomplete fusion at the root, which cannot be seen from the outside, is exactly what it exposes. It is often paired with a macroetch section cut from the same coupon. The code sets what size and number of discontinuities are allowed on the broken face.

### Nick-Break Test

A strip is cut across a butt weld and a short **saw-cut notch** is made into each edge of the strip, right in the weld metal (right of Figure 7-5). The strip is then broken by pulling or striking it.

Why the notches? A sound weld is often stronger than the base metal, so an un-notched strip might break in the plate and show you nothing about the weld. The notches create a weak line through the weld metal and force the fracture to travel there. The broken surface then shows the inside of the weld.

The exposed weld metal is examined for slag inclusions, gas pockets, incomplete fusion and incomplete penetration. The nick-break test is widely used for pipeline welding qualification, and pipeline standards such as API 1104 include it. As always, the governing standard sets what is acceptable on the broken face.

> **What the exam asks:** Know that the fillet break test pulls the root of a single fillet open to show root fusion and porosity, and that the nick-break test uses saw-cut notches to force the break through the weld metal. Both reveal internal soundness, not strength.

## The Macroetch Test

A macroetch test lets you see the inside shape of a weld with the naked eye or a low-power magnifier. "Macro" means large-scale: no microscope needed.

### Preparing the Section

1. **Cut** a slice straight across the weld, usually with a saw or abrasive cutter. Avoid torch cutting near the area to be examined, because the heat changes the metal.
2. **Grind and polish** the cut face, working through finer and finer abrasive grits until the scratches are fine and even.
3. **Etch** the polished face by swabbing or dipping it in a mild acid or chemical solution. Common choices for carbon steel include nital (a dilute solution of nitric acid in alcohol), ammonium persulfate solution and hydrochloric acid solutions.
4. **Rinse, dry and examine** promptly, before the surface rusts.

The etchant attacks different structures at different rates. Weld metal, HAZ and unaffected base metal each have their own grain structure, so they etch to different shades. Lines and zones that were invisible on the polished face suddenly stand out.

![Macroetch section of a fillet weld](../images/diagrams/ch07-macroetch.png)

*Figure 7-6. An etched cross-section of a fillet weld. The weld metal, the fusion boundary and the heat-affected zone each show up as separate regions. The dotted lines mark where the surfaces of the two members were before welding, so the weld metal reaching past them shows penetration into both members at the root.*

### What a Macroetch Shows

From a section like Figure 7-6 you can judge:

- **Penetration and fusion.** Did the weld metal reach the root of the joint and fuse into both members? In a fillet weld, the original faces of the plates can usually be traced, and the weld metal should extend past their meeting point.
- **Weld size and profile.** Leg lengths, actual throat, convexity or concavity can be measured directly on the section.
- **The HAZ.** Its width and shape show how much heat went into the joint.
- **Internal discontinuities** that happen to lie in the plane of the cut, such as porosity, slag, cracks and incomplete fusion.
- **Pass sequence.** In multi-pass welds, individual beads are often visible.

A macroetch does **not** tell you strength, hardness or toughness. It shows only one plane through the weld, so a discontinuity a short distance away can be missed. That is why codes usually call for several sections or pair the macroetch with other tests.

### Handling Etchants Safely

Etchants are acids or strong chemicals. Handle them with care:

- Wear chemical splash goggles or a face shield, acid-resistant gloves and an apron.
- Work with good ventilation or under a fume hood; some etchants give off harmful vapor.
- **When diluting, always add acid slowly to water, never water to acid.** Pouring water into strong acid can make it boil and spatter.
- Keep the safety data sheet (SDS) for each chemical on hand and know where the eyewash and neutralizing materials are.
- Store and dispose of etchants as the SDS and site rules require.

> **Memory aid:** "Do what you oughta, add acid to water."

> **What the exam asks:** Expect questions on what a macroetch reveals (penetration, fusion, profile, size, HAZ, cross-section discontinuities) and what it cannot (strength). Etchant safety, especially adding acid to water, is a common question.

## Hardness Testing

Hardness is resistance to indentation (see Chapter 5). Every common hardness test works the same basic way: press a hard indenter into the metal with a known force and measure how big or how deep a dent it makes. A small dent means a hard metal.

Figure 7-7 compares the three methods you need to know.

![Brinell, Vickers and Rockwell hardness indenters and impressions](../images/diagrams/ch07-hardness.png)

*Figure 7-7. Brinell presses a ball and measures the diameter of the round dent. Vickers presses a square diamond pyramid and measures the two diagonals of the square dent. Rockwell applies a minor and then a major load and reads hardness from the depth of penetration.*

### Brinell

The **Brinell** test presses a hardened steel or tungsten carbide ball into the metal. For steel, the usual setup is a 10 mm ball under a load of 3000 kgf, held for a set time. The load is removed and the diameter of the round impression is measured with a low-power measuring microscope. A table or formula converts that diameter into a **Brinell hardness number (HB or HBW)**. A larger dent means a lower number.

Because the dent is large, the Brinell test averages over many grains. That makes it good for castings, forgings and coarse-grained base metal. The same large dent is a drawback on welds: it is too big to fit inside a narrow HAZ, and it leaves a visible mark. Portable Brinell testers are used in the field on piping and vessels.

### Vickers

The **Vickers** test uses a **square-based diamond pyramid** with an angle of **136 degrees** between opposite faces. It leaves a square impression. Both diagonals are measured under a microscope and averaged, and the result is converted to a **Vickers hardness number (HV)**.

The Vickers test can be run at a wide range of loads. At very light loads it becomes a **microhardness** test, with an impression so small it can be placed in a single narrow zone. That is why Vickers is the method of choice for **HAZ hardness surveys**, where the coarse-grained zone beside the fusion line may be only a millimeter or two wide. Because the diamond does not deform, the same Vickers scale covers very soft to very hard metals.

### Rockwell

The **Rockwell** test does not measure the size of the dent at all. Instead:

1. A small **minor load** seats the indenter and sets a zero point, cancelling out small surface effects.
2. A heavier **major load** is added, held briefly, and removed (the minor load stays on).
3. The machine measures how much **deeper** the indenter sits than it did at the zero point and shows the hardness number directly on a dial or display.

Different indenters and loads make different **Rockwell scales**, named by letter. The two to know:

- **Rockwell B (HRB):** a 1/16 in hardened steel ball with a 100 kgf major load. Used for softer metals such as mild steel, annealed steel, brass and aluminum alloys.
- **Rockwell C (HRC):** a 120-degree **diamond cone** (often called a Brale) with a 150 kgf major load. Used for hardened steels, tool steels and other hard materials.

The minor load is 10 kgf for both. Rockwell is fast and needs no optical measurement, which makes it popular for production checks. Readings must always state the scale; "35" means nothing without "HRC" or "HRB" attached.

### Which Test When?

| Situation | Usual choice | Reason |
|---|---|---|
| Castings, forgings, coarse base metal | Brinell | Large dent averages over many grains |
| HAZ and weld metal surveys | Vickers (often microhardness) | Small dent fits in narrow zones |
| Quick checks on finished parts | Rockwell | Direct reading, no optical measurement |
| Hardened steel | Rockwell C or Vickers | Diamond indenter will not flatten |
| Soft steel, nonferrous metals | Rockwell B or Brinell | Ball indenter suits softer metal |

Hardness numbers from different scales can be converted roughly with published tables, but conversions are approximate and should be noted as converted values.

### Hardness and Tensile Strength

For carbon and low-alloy steels, hardness and tensile strength rise together. A rough rule of thumb is:

**Tensile strength (psi) ≈ 500 × Brinell hardness number**

So steel at about 200 HB has a tensile strength somewhere near 100,000 psi. This is only an estimate. It is useful for a quick check on a part that cannot be cut up, but it never replaces a real tension test when one is required.

### HAZ Hardness Surveys

A **hardness survey** (or traverse) is a row of hardness readings across a weld section: through unaffected base metal, across the HAZ, through the weld metal, and out the other side. It is done on a polished and etched cross-section so the zones can be seen and each indent placed in the right one.

Why bother? As Chapter 5 explained, fast cooling can turn the HAZ of a hardenable steel into hard, brittle martensite, which is prone to cracking. A survey finds the **peak hardness**, usually in the coarse-grained HAZ next to the fusion line. Some services, such as equipment handling sour (hydrogen sulfide) environments, set a **maximum allowable hardness** for welds and HAZs. Procedure qualification for those jobs includes a hardness survey, and the governing specification sets the limit.

> **What the exam asks:** Match each test to its indenter and measurement: Brinell, ball, diameter; Vickers, 136-degree diamond pyramid, diagonals; Rockwell, depth under minor and major load. Know that Rockwell C uses a diamond cone for hard steel and Rockwell B uses a ball for softer metal, and that hardness and tensile strength rise together.

## Impact Testing: Charpy V-Notch

A tension test pulls slowly. A real structure may be hit suddenly, may contain a sharp notch such as a crack or an undercut, and may be cold. Under those three conditions, some steels that are perfectly ductile in a tension test break like glass. The **Charpy V-notch (CVN) impact test** measures how well a metal resists that kind of fracture. The property it measures is **notch toughness**.

### The Specimen

The standard Charpy specimen is a small square bar, **10 mm × 10 mm × 55 mm long**, with a **V-shaped notch** machined into the middle of one face. The notch is **2 mm deep** with a **45-degree** included angle and a small, carefully controlled radius at its tip (0.25 mm). The left side of Figure 7-8 shows it. The notch must be machined accurately, because a sharper or deeper notch would give a lower result.

When the material is too thin for a full-size bar, **subsize specimens** (for example 10 × 7.5 mm or 10 × 5 mm) are used. Their results are lower and the code adjusts the requirement.

![Charpy V-notch specimen and pendulum impact tester](../images/diagrams/ch07-charpy.png)

*Figure 7-8. Left: the Charpy specimen rests on supports at both ends with the notch facing away from the striker, which hits the opposite face. Right: the pendulum starts high, swings down, breaks the specimen, and rises on the far side. The energy used to break the specimen is found from the difference between the start height and the rise height.*

### How the Test Works

1. The specimen is brought to the **test temperature**, usually in a liquid bath or a chamber, and held long enough to be uniform.
2. It is quickly placed on the anvil supports with the notch facing away from the striker, and the test is run within a few seconds so the specimen does not warm or cool.
3. A heavy pendulum hammer is released from a fixed height. It swings down, strikes the back of the specimen opposite the notch, and breaks it.
4. The pendulum keeps swinging and rises on the far side. Because it spent some of its energy breaking the specimen, it does not rise as high as it started.
5. The machine's pointer or display shows the **absorbed energy**: the energy the hammer lost.

The result is reported in **foot-pounds (ft·lbf)** or **joules (J)**. One ft·lbf is about 1.36 J. A high number means the metal absorbed a lot of energy before breaking: it is tough. A low number means it broke easily: it is brittle at that temperature.

Charpy tests are usually run in sets, most often three specimens per location. Codes typically set both a minimum average for the set and a minimum for any single specimen. The numbers themselves come from the governing code.

### Why Temperature Matters So Much

The same carbon steel can absorb a great deal of energy at room temperature and very little at a sub-zero temperature. A Charpy result means nothing unless the test temperature is reported with it. Codes normally require the test to be run at or below the **lowest temperature the structure will see in service**, so that the results show the metal will still be tough on the coldest day.

### Where the Notch Goes

On a welded coupon, the notch can be placed in different zones, and each placement tests something different:

- **Weld metal**, usually on the weld centerline.
- **Heat-affected zone**, often at a set distance from the fusion line, to test the coarse-grained HAZ.
- **Fusion line**, where the notch tip straddles weld metal and HAZ.

The notch is normally cut through the thickness direction, so it samples the zone across the full depth of the specimen. The specification states exactly where the notch must be, and the lab usually etches the specimen first so it can place the notch correctly.

### Lateral Expansion and Percent Shear

Absorbed energy is the main result, but two more measurements are often taken on the broken halves:

- **Lateral expansion.** A tough specimen squashes on the compression side opposite the notch and bulges sideways. The increase in width is measured, in thousandths of an inch (mils) or in millimeters. More bulge means more ductile behavior.
- **Percent shear.** The fracture surface is examined. Ductile (shear) fracture looks dull, gray and fibrous. Brittle (cleavage) fracture looks flat, bright and crystalline. The share of the face that is fibrous is estimated and reported as percent shear.

> **What the exam asks:** Know the specimen (10 × 10 × 55 mm, 2 mm deep 45-degree V-notch), that the pendulum measures absorbed energy in ft·lbf or joules, that the property is notch toughness, and that the test temperature must always be reported. Expect a question on notch location in the weld metal or HAZ.

## The Ductile-to-Brittle Transition

If you break Charpy specimens of the same carbon steel at a range of temperatures and plot the absorbed energy against temperature, you get an S-shaped curve like Figure 7-9.

![Ductile-to-brittle transition curve for carbon steel](../images/diagrams/ch07-transition-curve.png)

*Figure 7-9. At warm temperatures the steel sits on the upper shelf: high energy and a fibrous fracture. At cold temperatures it drops to the lower shelf: low energy and a crystalline fracture. Between them is the transition region, where the energy falls steeply as temperature drops.*

### Reading the Curve

- **Upper shelf.** At warmer temperatures the steel absorbs a lot of energy and breaks in a ductile way, with a dull, fibrous fracture and large lateral expansion.
- **Transition region.** As the temperature drops, the energy falls steeply over a fairly narrow range. Fracture faces show a mix of fibrous and crystalline areas.
- **Lower shelf.** At cold temperatures the steel absorbs very little energy and breaks in a brittle way, with a flat, shiny, crystalline fracture and almost no deformation.

The **transition temperature** is a single temperature chosen to represent the transition region. Different definitions exist, such as the temperature at which the energy reaches a set value or the fracture is half shear. What matters for service is that the structure should operate on the upper shelf, well above the transition region.

### Why It Matters

Steel used below its transition range can fail suddenly by brittle fracture, at stresses well below its yield strength, with little or no warning and with cracks running at very high speed. Famous failures of welded ships, tanks and bridges in cold weather were of this kind. Weld procedures for cold-service structures therefore include impact testing, and the HAZ and weld metal must be tough as well as the plate.

### What Moves the Curve

The transition is a property of body-centered cubic (BCC) metals such as carbon and low-alloy steels. Face-centered cubic (FCC) metals such as austenitic stainless steel and aluminum do not show a sharp transition and stay tough at very low temperatures (see Chapter 5). For carbon steels:

- **Fine grain size** lowers the transition temperature and improves toughness. Coarse-grained HAZs and high heat input move it the wrong way.
- **Nickel** additions lower the transition temperature, which is why nickel steels are used for low-temperature service.
- **Hard, untempered microstructures** such as martensite raise it.
- **Thicker sections** and sharper notches make brittle behavior more likely.

> **What the exam asks:** Be able to read the transition curve: upper shelf ductile and high energy, lower shelf brittle and low energy, steep transition between. Know that service temperature must be above the transition range and that fine grains and nickel improve low-temperature toughness.

## Chapter Summary

- Destructive tests ruin the sample, so they are run on coupons welded under the same conditions as the work. They qualify procedures and welders, verify materials and help explain failures. The governing code sets every acceptance limit.
- Tension specimens have a reduced section so they break away from the grips. Transverse specimens test the whole joint; all-weld-metal specimens test the deposit alone.
- Tensile strength = maximum load ÷ original area. Elongation % = (final − original gauge length) ÷ original × 100. Reduction of area % = (original − final area) ÷ original area × 100.
- The stress-strain curve runs: elastic line (slope = modulus of elasticity), yield, strain hardening, ultimate tensile strength, necking, fracture. Use the 0.2 percent offset method when there is no distinct yield point.
- Guided bends stretch one surface so discontinuities open up. Face bend: face outside. Root bend: root outside. Side bend: full cross-section outside, used on thicker material.
- The fillet weld break test opens the root of a single fillet; the nick-break test uses saw cuts to force the break through the weld metal.
- A macroetch shows penetration, fusion, profile, size and the HAZ on a polished, etched cross-section. Add acid to water, never the reverse.
- Brinell: ball, measure diameter. Vickers: 136-degree diamond pyramid, measure diagonals, best for HAZ surveys. Rockwell: minor then major load, read depth; B scale ball, C scale diamond cone.
- Charpy V-notch: 10 × 10 × 55 mm bar, 2 mm deep 45-degree notch, pendulum, energy in ft·lbf or J. Test temperature must be reported. Carbon steel shows a ductile-to-brittle transition as temperature falls.

## Practice Questions

**7-1.** Why are destructive tests normally performed on test coupons rather than on the production weld itself?

A. Coupons are always welded by a more experienced welder
B. The test destroys the sample, so a coupon made under the same conditions is tested in its place
C. Codes prohibit testing any weld that is part of a structure
D. Coupons give higher results, which makes passing easier

![Figure for Question 7-2](../images/diagrams/ch07-tensile-specimen.png)

*Figure for Question 7-2.*

**7-2.** In the figure, the middle of the specimen is made narrower than the grip ends mainly to:

A. Reduce the amount of weld metal that must be machined
B. Allow the specimen to fit inside a bend jig
C. Make the specimen lighter to handle
D. Make the stretching and fracture occur in the gauge section, away from the grips

**7-3.** Which tension specimen is machined entirely from deposited weld metal and is used to measure the properties of the filler metal itself?

A. All-weld-metal specimen
B. Transverse specimen
C. Nick-break specimen
D. Side bend specimen

**7-4.** A round tension specimen with an original area of 0.200 in² carries a maximum load of 14,000 lbf before it breaks. What is its tensile strength?

A. 28,000 psi
B. 7,000 psi
C. 70,000 psi
D. 56,000 psi

**7-5.** A flat tension specimen measures 0.375 in thick by 1.500 in wide. The maximum load recorded is 42,750 lbf. What is its tensile strength?

A. 64,125 psi
B. 28,500 psi
C. 76,000 psi
D. 114,000 psi

**7-6.** Gauge marks on a tension specimen are 2.00 in apart before testing and 2.56 in apart after the broken halves are fitted together. What is the elongation?

A. 28 percent
B. 22 percent
C. 56 percent
D. 0.28 percent

**7-7.** A tension specimen has an original cross-sectional area of 0.200 in². The area at the fracture is 0.090 in². What is the reduction of area?

A. 45 percent
B. 122 percent
C. 11 percent
D. 55 percent

**7-8.** A transverse tension specimen breaks in the base metal, well away from the weld, at a stress above the base metal's specified minimum. What is the best conclusion?

A. The weld contains incomplete fusion that must be investigated
B. The weld metal and HAZ were at least as strong as the base metal in this test
C. The test is invalid and must be repeated
D. The base metal is defective and must be rejected

![Figure for Question 7-9](../images/diagrams/ch07-stress-strain.png)

*Figure for Question 7-9.*

**7-9.** On the left-hand curve in the figure, what is happening to the metal during the portion labeled strain hardening?

A. It is becoming stronger as it is permanently stretched
B. It will spring back to its original length if unloaded
C. It is thinning in one spot as the load falls
D. It is fracturing in a brittle manner

![Figure for Question 7-10](../images/diagrams/ch07-stress-strain.png)

*Figure for Question 7-10.*

**7-10.** On the left-hand curve in the figure, the stress drops after the peak. Why?

A. The metal has returned to elastic behavior
B. The machine has reduced its speed
C. The specimen is necking, so it carries less load, while stress is still figured on the original area
D. The metal has reached its proportional limit

**7-11.** The slope of the straight elastic part of the stress-strain curve is called the:

A. Yield strength
B. Modulus of elasticity
C. Reduction of area
D. Strain hardening rate

![Figure for Question 7-12](../images/diagrams/ch07-stress-strain.png)

*Figure for Question 7-12.*

**7-12.** The method shown on the right-hand curve of the figure is used because the metal:

A. Is too brittle to be tested in tension
B. Breaks before it reaches its tensile strength
C. Has a modulus of elasticity of zero
D. Shows no distinct yield point

**7-13.** A specimen loaded only within its elastic region is then unloaded. What happens?

A. It keeps a permanent stretch of 0.2 percent
B. It necks down at the center
C. It returns to its original length
D. It becomes harder by strain hardening

**7-14.** The highest stress at which stress is still directly proportional to strain is the:

A. Proportional limit
B. Ultimate tensile strength
C. Lower yield point
D. Fracture stress

![Figure for Question 7-15](../images/diagrams/ch07-guided-bend.png)

*Figure for Question 7-15.*

**7-15.** In the figure, what does the diameter of the plunger, compared with the specimen thickness, control?

A. The tensile strength the weld must reach
B. How severely the outer surface of the specimen is stretched
C. Whether the specimen is a face or root bend
D. The test temperature

![Figure for Question 7-16](../images/diagrams/ch07-bend-specimens.png)

*Figure for Question 7-16.*

**7-16.** The middle specimen in the figure is most likely to reveal which problem?

A. Excessive weld reinforcement on the face
B. Undercut at the face toes
C. Low hardness in the base metal
D. Incomplete joint penetration or incomplete fusion at the root

**7-17.** Side bend specimens are generally used instead of face and root bends when:

A. The material is thicker
B. The material is very thin sheet
C. The weld is a fillet weld
D. Only the root pass needs to be checked

**7-18.** Which bend specimen stretches the full cross-section of the weld, from face to root, in a single test?

A. Face bend
B. Root bend
C. Side bend
D. Longitudinal face bend

**7-19.** On a guided bend specimen, who or what sets the largest open discontinuity that may be accepted?

A. The welder who made the coupon
B. The governing code or specification
C. The testing machine operator
D. The welding inspector's personal judgment

**7-20.** In a wraparound bend jig, the specimen is:

A. Laid across two shoulders and pushed down by a plunger
B. Struck by a swinging pendulum
C. Pulled in a straight line until it breaks
D. Clamped at one end while a roller wraps it around a fixed mandrel

![Figure for Question 7-21](../images/diagrams/ch07-break-tests.png)

*Figure for Question 7-21.*

**7-21.** In the right-hand test in the figure, what is the purpose of the saw-cut notches?

A. To measure the tensile strength of the weld
B. To remove the weld reinforcement
C. To force the fracture to travel through the weld metal so its interior can be examined
D. To create a specimen of standard Charpy size

**7-22.** The fillet weld break test is used mainly to reveal:

A. Incomplete fusion at the root and porosity in the fillet weld
B. The yield strength of the weld metal
C. The hardness of the heat-affected zone
D. The ductile-to-brittle transition temperature

**7-23.** The nick-break test is most closely associated with qualification for which kind of work?

A. Sheet-metal spot welding
B. Pipeline welding
C. Hardfacing overlays
D. Brazed joints

![Figure for Question 7-24](../images/diagrams/ch07-macroetch.png)

*Figure for Question 7-24.*

**7-24.** What can the inspector conclude from the root area of the weld in the figure?

A. The weld has incomplete fusion at the root
B. The HAZ is wider than the weld metal, so the weld is rejected
C. The weld is undersized because the HAZ is visible
D. The weld metal fused into both members beyond the original joint root

**7-25.** Why is a polished weld cross-section etched before a macro examination?

A. To harden the surface so it can be hardness-tested
B. To remove the heat-affected zone
C. To make the weld metal, HAZ and base metal show up as different regions
D. To measure the weld's tensile strength

**7-26.** When diluting an acid to make an etchant, the safe practice is to:

A. Add the acid slowly to the water
B. Add the water quickly to the acid
C. Heat the acid before adding water
D. Mix them in a sealed container

**7-27.** Which of the following can NOT be determined from a macroetch section?

A. Depth of penetration
B. Weld profile and leg size
C. Width of the heat-affected zone
D. Tensile strength of the weld metal

![Figure for Question 7-28](../images/diagrams/ch07-hardness.png)

*Figure for Question 7-28.*

**7-28.** The middle method in the figure is often chosen for HAZ hardness surveys because:

A. It reads hardness from depth, with no measuring needed
B. Its small impression can be placed within a narrow zone
C. It uses the heaviest load of the three methods
D. It is the only method that works on carbon steel

**7-29.** In the Brinell hardness test, the hardness number is found by:

A. Reading the depth of penetration on a dial
B. Measuring the two diagonals of a square impression
C. Measuring the diameter of the round impression left by a ball
D. Measuring how high a hammer rebounds

**7-30.** Which statement about Rockwell hardness scales is correct?

A. Rockwell C uses a diamond cone and is used for hardened steels
B. Rockwell B uses a diamond pyramid and is used for hardened steels
C. Rockwell C uses a steel ball and is used for aluminum
D. Rockwell B and C give identical numbers on the same steel

**7-31.** A carbon steel part tests at about 200 HB. Using the common rule of thumb, its approximate tensile strength is:

A. 40,000 psi
B. 200,000 psi
C. 20,000 psi
D. 100,000 psi

![Figure for Question 7-32](../images/diagrams/ch07-charpy.png)

*Figure for Question 7-32.*

**7-32.** The test shown in the figure measures which property?

A. Hardness
B. Notch toughness
C. Modulus of elasticity
D. Yield strength

![Figure for Question 7-33](../images/diagrams/ch07-transition-curve.png)

*Figure for Question 7-33.*

**7-33.** A structure made of the steel in the figure will operate at a temperature well to the left of the transition region. What is the main concern?

A. Excessive stretching under normal loads
B. Loss of stiffness
C. Sudden brittle fracture with little warning
D. Strain hardening during service

**7-34.** Why must the test temperature always be stated with Charpy impact results for carbon steel?

A. The toughness of carbon steel changes greatly with temperature
B. The specimen dimensions change with temperature
C. The pendulum swings faster in cold air
D. The notch angle depends on temperature

**7-35.** Charpy impact results are reported in which units?

A. Pounds per square inch or megapascals
B. Percent of original length
C. Rockwell C or Brinell numbers
D. Foot-pounds or joules
