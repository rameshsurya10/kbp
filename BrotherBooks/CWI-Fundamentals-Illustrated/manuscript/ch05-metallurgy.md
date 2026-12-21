# Chapter 5 — Metallurgy and Heat

Welding is a heat treatment that nobody planned on purpose. In a few seconds the arc melts a small pool of steel, heats the metal beside it almost to melting, and then lets everything cool as fast as the surrounding plate can soak the heat away. What the steel looks like inside after that trip, and how strong, hard or tough it ends up, depends on the metallurgy you will learn here.

An inspector does not need a laboratory to use this knowledge. You need to know why the welding procedure asks for preheat, why it limits interpass temperature, why one steel cracks and another does not, and what a heat treatment chart is telling you. That is what this chapter covers.

## What Metal Is Made Of

### Atoms in a Pattern

A solid metal is made of atoms packed in a regular, repeating three-dimensional pattern called a **crystal lattice**. The smallest box that shows the whole pattern is the **unit cell**. Stack millions of identical unit cells side by side and you get a crystal.

Two unit cells matter most for steel, and Figure 5-1 shows both.

- **Body-centered cubic (BCC).** One atom sits at each of the eight corners of a cube and one more sits right in the middle of the cube. Iron at room temperature has this structure. Metallurgists call it **ferrite**, or alpha iron.
- **Face-centered cubic (FCC).** One atom sits at each corner and one sits in the middle of each of the six faces, with no atom in the very center. Iron at high temperature has this structure. It is called **austenite**, or gamma iron. Austenitic stainless steels keep the FCC structure all the way down to room temperature because of their high nickel content.

![BCC and FCC unit cells](../images/diagrams/ch05-crystal-structures.png)

*Figure 5-1. The two crystal structures of iron. Left: body-centered cubic, with a single atom in the center of the cube (ferrite). Right: face-centered cubic, with an atom in the center of each face (austenite, and austenitic stainless steel).*

Why should a welder care how atoms stack? Because the structure controls behavior.

- FCC austenite can dissolve far more carbon than BCC ferrite. The gaps between atoms in the FCC cell are larger, so small carbon atoms fit in more easily. Ferrite can hold only a tiny trace of carbon.
- FCC metals stay tough at very low temperature. BCC steels, by contrast, change from tough to brittle as the temperature drops below a certain range. That is why austenitic stainless steel and aluminum (also FCC) are chosen for cryogenic tanks, and why ordinary carbon steel needs toughness testing when it will see cold service.
- Austenite is not magnetic. Ferrite is. A magnet test is a quick way to tell an austenitic stainless steel from a carbon steel or a ferritic stainless.

### Grains and Grain Boundaries

When molten metal freezes, crystals start growing at many points at once. Each one grows until it bumps into its neighbors. The result is a solid made of many small crystals, called **grains**, each with its lattice pointing in a slightly different direction. The surfaces where grains meet are **grain boundaries**.

Grain size matters. As a general rule, **fine grains give better toughness and somewhat higher strength** than coarse grains. Coarse grains form when steel is held very hot for a long time or is heated far above its transformation temperature. You will see in a later section that the metal right beside a weld gets exactly that treatment.

### Iron Changes Its Structure When Heated

Pure iron is BCC at room temperature. Heat it to about 912 °C (1674 °F) and the atoms rearrange themselves into the FCC pattern. Cool it back down and they return to BCC. A metal that can exist in more than one crystal structure in the solid state is called **allotropic**, and this change is an **allotropic transformation** (also called a phase transformation).

This one fact is the key to steel metallurgy. Because iron changes structure, steel can be hardened by quenching, softened by annealing, refined by normalizing, and made hard or soft by a welding arc. Metals that do not transform, such as aluminum or copper, cannot be hardened this way.

> **Memory aid:** "Body Cold, Face Hot." BCC is the cold (room-temperature) form of iron; FCC is the hot form.

> **What the exam asks:** Know that ferrite is BCC and austenite is FCC, that austenite is the high-temperature form of iron, and that the solid-state change between them is what makes steel heat-treatable. Grain-size questions usually want "fine grains are tougher."

## Mechanical Properties

A mechanical property describes how a metal responds to force. Chapter 7 covers the tests that measure these properties. Here you only need clear definitions, because the rest of this chapter talks about raising or lowering them.

### Strength

- **Stress** is load divided by the area carrying it, in pounds per square inch (psi) or ksi (thousands of psi).
- When you load steel lightly, it stretches a little and springs back when the load comes off. This is **elastic** behavior.
- **Yield strength** is the stress at which the metal stops springing back and starts to stretch permanently. Beyond yield, the deformation is **plastic**. Designers usually base allowable stress on yield, because a structure that has permanently bent has already failed its purpose.
- **Tensile strength** (ultimate tensile strength) is the highest stress the metal can carry before it starts to neck down and break.

### Ductility

**Ductility** is the ability to stretch or bend permanently without breaking. It is reported as percent elongation (how much longer a test bar got before breaking) or percent reduction of area (how much its cross-section shrank). A ductile weld gives warning: it bends and stretches before it fails.

### Toughness

**Toughness** is the ability to absorb energy, especially when there is a notch or crack present and the load comes on suddenly. A tough metal resists the fast growth of a crack. Toughness is not the same as strength. Glass is strong in some ways but has almost no toughness. For carbon steels, toughness falls as temperature falls, which is why some codes require impact testing at a stated temperature.

### Hardness

**Hardness** is resistance to indentation or scratching. In steel, higher hardness usually goes with higher strength and lower ductility and toughness. A hardness reading in the heat-affected zone is often the quickest clue that the weld cooled too fast.

### Fatigue

**Fatigue** is failure under loads that rise and fall many times, even though each load is well below the yield strength. Bridges, cranes, rotating shafts and vibrating piping fail this way. A fatigue crack usually starts at a stress raiser such as a sharp weld toe, undercut or a small crack, and it grows a little with each cycle until the remaining metal breaks. **Fatigue strength** is the stress the metal can survive for a given number of cycles.

### Trade-offs

You rarely get everything at once. Making steel harder and stronger by adding carbon or cooling it faster usually makes it less ductile and less tough. Much of welding metallurgy is about keeping hardness under control so that toughness stays acceptable.

> **What the exam asks:** Expect plain definition questions: which property is resistance to indentation (hardness), the ability to absorb energy (toughness), the ability to deform without breaking (ductility), failure under repeated loading (fatigue), and the stress at which permanent deformation begins (yield strength).

## Carbon Steel and Alloying Elements

### Carbon: The Most Powerful Ingredient

Steel is iron with a small amount of carbon, usually less than about 1 percent and always under roughly 2 percent. Above about 2 percent carbon the material is cast iron, which behaves very differently and is much harder to weld.

Plain carbon steels are commonly grouped like this:

- **Low-carbon (mild) steel:** up to about 0.30 percent carbon. Most structural plate, shapes and pipe. Easy to weld.
- **Medium-carbon steel:** about 0.30 to 0.60 percent carbon. Shafts, gears, forgings. Usually needs preheat and sometimes postweld heat treatment.
- **High-carbon steel:** above about 0.60 percent carbon. Springs, tools, rails. Difficult to weld without careful heat control.

As carbon goes up, strength and hardness go up and ductility, toughness and weldability go down. Most important for welding, **more carbon means the steel can become much harder when it cools quickly**. That extra hardness is where cracking problems begin.

### Common Alloying Elements

Other elements are added on purpose (alloying elements) or are left over from steelmaking (impurities). Know the main job of each one.

| Element | Main effect in steel | Welding note |
|---|---|---|
| Manganese (Mn) | Adds strength; removes oxygen (deoxidizer); ties up sulfur as manganese sulfide | Raises hardenability; reduces hot cracking from sulfur |
| Silicon (Si) | Strong deoxidizer | Found in filler metals to clean the weld pool and help it wet |
| Chromium (Cr) | Raises hardenability, strength at high temperature, and resistance to oxidation and corrosion | About 10.5 percent or more makes a steel stainless |
| Nickel (Ni) | Improves toughness, especially at low temperature; promotes austenite | Main reason austenitic stainless stays FCC |
| Molybdenum (Mo) | Improves strength at high temperature (creep strength) and hardenability | Common in chrome-moly piping for heat and pressure service |
| Sulfur (S) | Usually an impurity; added on purpose only for free-machining steel | Promotes hot cracking (centerline cracks) in welds |
| Phosphorus (P) | Usually an impurity | Makes steel brittle, especially when cold |

Vanadium (V) and copper (Cu) also appear in many specifications. Vanadium refines grains and adds strength; copper improves resistance to atmospheric corrosion in weathering steels. Both raise hardenability a little, which is why they appear in the carbon equivalent formula later in this chapter.

> **Memory aid:** The two "bad actors," sulfur and phosphorus, are both kept as low as possible. Sulfur hurts when the weld is hot (hot cracking). Phosphorus hurts when the steel is cold (brittleness).

> **What the exam asks:** Match the element to its effect. Nickel for low-temperature toughness, chromium for corrosion and oxidation resistance, molybdenum for high-temperature strength, manganese and silicon as deoxidizers, sulfur and phosphorus as harmful impurities. Know that carbon has the greatest effect on hardness and weldability.

## The Iron-Carbon Diagram

### Reading the Map

The **iron-carbon phase diagram** is a map. Carbon content runs across the bottom, temperature runs up the side, and each area tells you which phases are stable at that combination if the steel is heated or cooled slowly. Figure 5-2 shows the steel portion in simplified form, with Celsius on the left scale and Fahrenheit on the right.

![Simplified iron-carbon diagram for steels](../images/diagrams/ch05-iron-carbon.png)

*Figure 5-2. The steel end of the iron-carbon diagram. The A1 line is horizontal at 727 °C; the A3 line slopes down from the left edge to meet A1 at the eutectoid point (0.77 percent carbon). The shaded band shows where most structural steels fall.*

The phases you need to name:

- **Ferrite.** BCC iron with almost no carbon dissolved in it. Soft and ductile.
- **Austenite.** FCC iron that can dissolve a lot of carbon. Stable only at high temperature in carbon steel. Every steel must be heated into the austenite region before it can be hardened, normalized or fully annealed.
- **Cementite.** Iron carbide (Fe3C), a compound of iron and carbon. Very hard and brittle.
- **Pearlite.** Not a single phase but a mixture: thin alternating plates of ferrite and cementite that form together when austenite cools slowly through the A1 temperature. Under a microscope it looks like the layered shine of mother-of-pearl, which gave it its name.

### The Critical Lines

- **A1, the lower critical temperature.** The horizontal line at about 727 °C (1341 °F). Below A1, slowly cooled carbon steel is ferrite plus pearlite (or pearlite plus cementite at higher carbon). Heat above A1 and austenite starts to form.
- **A3, the upper critical temperature.** The sloping line on the left. Above A3, a steel with less than 0.77 percent carbon is completely austenite. Notice in Figure 5-2 that A3 drops as carbon rises: pure iron transforms at about 912 °C, while a 0.5 percent carbon steel is fully austenite at a much lower temperature.
- **Between A1 and A3** the steel is part ferrite and part austenite. This is the **intercritical** range.
- **Acm** is the line on the right side that applies to steels above 0.77 percent carbon. Inspectors seldom need it.

### The Eutectoid Point

Where A3 meets A1 is the **eutectoid point**: about 0.77 percent carbon at about 727 °C (1341 °F). A steel with exactly this carbon content goes straight from austenite to 100 percent pearlite at one temperature as it cools slowly. Steels with less carbon (which includes nearly all structural steel in the shaded band of Figure 5-2) are called **hypoeutectoid**; they cool to a mix of ferrite and pearlite. Steels with more carbon are **hypereutectoid**.

### What the Diagram Does Not Show: Martensite

The diagram assumes slow cooling. Welds do not cool slowly. When austenite is cooled fast, the carbon atoms do not have time to move out and form cementite. They get trapped inside an iron lattice that is trying to become BCC. The trapped carbon stretches the cell into a distorted, body-centered tetragonal shape. This new structure is **martensite**.

Martensite is very hard, very strong and brittle. It is not on the equilibrium diagram because it is not an equilibrium phase; it exists only because the steel was cooled too fast to reach equilibrium. Two things decide how hard the martensite will be:

1. **Carbon content.** More carbon gives harder, more brittle martensite. A very low-carbon steel forms only mildly hard martensite even if quenched.
2. **Cooling rate.** The faster the cooling, the more of the structure becomes martensite rather than softer products such as pearlite or bainite.

Between pearlite and martensite there are intermediate structures (bainite is the one you may hear named) that form at medium cooling rates. You do not need their details for Part A; just remember the general rule: **slow cooling → soft ferrite and pearlite; fast cooling → hard martensite**.

> **Memory aid:** Martensite is "trapped carbon." Fast cooling locks the carbon in place, and the locked-in lattice is hard and brittle.

> **What the exam asks:** Know the eutectoid point (about 0.77 percent carbon, about 727 °C / 1341 °F), know that A1 is the lower and A3 the upper critical temperature, and be able to name the phase in a region of the diagram. Expect at least one question asking which structure forms when austenite is cooled very rapidly: martensite.

## The Zones of a Weld

### Three Regions

Cut through a weld, polish and etch it, and you can see distinct bands. Figure 5-3 shows them, with a graph underneath that explains where each band comes from.

![Weld zones and the peak temperature that creates them](../images/diagrams/ch05-weld-zones.png)

*Figure 5-3. Top: the zones of a single-pass groove weld. Bottom: the highest temperature each point reached during welding. Each dashed temperature line on the graph matches a boundary in the cross-section above it.*

1. **Weld metal.** Metal that was fully melted and froze again. It is a blend of filler metal and melted base metal; the share of base metal in it is called **dilution**. Its structure is a cast structure, with long grains that grew inward from the fusion line toward the center.
2. **Heat-affected zone (HAZ).** Base metal that never melted but got hot enough to change its structure or properties. In carbon steel, that means any metal heated above roughly the A1 temperature, plus a band below it that was tempered.
3. **Unaffected base metal.** Metal far enough away that the heat did nothing important to it.

The **fusion line** (also called the fusion boundary) is the border between weld metal and HAZ. It marks the farthest point the base metal melted.

### Peak Temperature Sets Each Zone

The bottom half of Figure 5-3 is the whole story in one curve. Every point in the joint reaches some highest, or **peak**, temperature as the arc passes. The peak is highest at the weld centerline and falls with distance away from it. Where the peak crossed a key temperature, a boundary forms.

- Above the melting temperature (about 1480 °C / 2700 °F in the figure): **weld metal**.
- Far above A3: the **coarse-grain HAZ**. The steel became fully austenite and stayed hot enough for the austenite grains to grow large. This band sits right against the fusion line. Coarse grains make it the region with the **highest hardenability and usually the lowest toughness**. Hydrogen cracks in the HAZ most often start here.
- Just above A3: the **fine-grain HAZ**. The steel became fully austenite but did not get hot enough for grains to grow. On cooling, it forms new, small grains. This band is often tougher than the original plate.
- Between A1 and A3: the **intercritical HAZ**. Only part of the steel turned to austenite. On cooling, that part may form small hard islands mixed in with the untouched ferrite.
- Just below A1: a **subcritical** band. No transformation took place, but the steel was warmed enough to temper or age slightly. This band is not labeled in Figure 5-3 but is often described in textbooks.
- Below that: **unaffected base metal**.

In a multipass weld the picture gets more complicated, because every new pass reheats the weld metal and HAZ of earlier passes. That reheating can refine and temper the earlier passes, which is one reason a multipass weld is usually tougher than a single large pass of the same size.

### Why the HAZ Gets the Attention

The weld metal is made from a filler metal chosen for the job, usually with low carbon and controlled hydrogen. The HAZ is made from whatever base metal you were given. If that base metal has high carbon or high alloy content, the HAZ can turn to hard martensite as it cools. That is why HAZ hardness, HAZ toughness and HAZ cracking get so much attention from codes and procedures.

> **What the exam asks:** Name the three zones and know that the HAZ did not melt. Know that the coarse-grain HAZ, right beside the fusion line, is the most crack-sensitive area. If shown a figure like 5-3, match each band to the temperature line that formed it.

## Cooling Rate and Heat Input

### Why Cooling Rate Matters

From the iron-carbon section you know that hardness depends on how fast austenite cools. For the HAZ of a carbon steel, the important part of the cooling is roughly the drop from about 800 °C to 500 °C (about 1470 °F to 930 °F), where austenite is transforming. Some engineers describe a weld's cooling by the number of seconds it takes to pass through that range. A short time means fast cooling and a harder HAZ. A longer time means softer products.

### What Speeds Up or Slows Down Cooling

A weld cools mainly by heat flowing into the cold metal around it. Anything that gives the heat more places to go, or a colder place to go to, makes cooling faster.

**Faster cooling (harder HAZ, more risk):**

- **Thicker material.** A thick plate is a large heat sink, and heat can flow away in three directions instead of two.
- **More paths for heat.** A T-joint or a cruciform joint has three or four plate legs pulling heat away, compared with two for a butt joint.
- **Low heat input.** A small, fast bead puts in little heat.
- **Cold base metal.** Steel at 0 °F (−18 °C) on a winter morning pulls heat out quickly.

**Slower cooling (softer HAZ, less risk):**

- **Preheat.** Warming the steel before welding reduces the temperature difference between the weld and its surroundings.
- **Higher heat input.** A larger bead, higher current or slower travel adds more heat.
- **Thin material** with fewer heat paths.

### Heat Input

**Heat input** is the arc energy delivered per unit length of weld. The general engineering formula is:

**Heat input (J/in.) = (Volts × Amps × 60) ÷ Travel speed (in./min)**

The 60 converts minutes to seconds, because one watt is one joule per second. The answer is in joules per inch; divide by 1,000 for kilojoules per inch (kJ/in.).

*Worked example.* A welder runs at 25 volts and 180 amps with a travel speed of 9 in./min.

Heat input = (25 × 180 × 60) ÷ 9 = 270,000 ÷ 9 = 30,000 J/in., or 30 kJ/in.

Notice what moves the answer:

- Raise voltage or amperage and heat input goes up.
- **Travel faster and heat input goes down.** Double the travel speed and heat input is cut in half.
- Weaving the electrode side to side slows travel along the joint, so it raises heat input.

Some procedures also apply an efficiency factor for the process, because not all the arc energy reaches the work. When a WPS states a heat input limit, use the method that the WPS and the governing code specify.

### Too Little or Too Much Heat

Heat input is a balance.

- **Too little** gives fast cooling, a narrow and hard HAZ, and a higher risk of hydrogen cracking. It can also cause incomplete fusion.
- **Too much** gives slow cooling, a wide HAZ, large grains and lower toughness. For quenched-and-tempered steels, excessive heat can also soften the plate and erase the strength it was bought for. That is why some procedures set a **maximum** heat input as well as a minimum.

> **What the exam asks:** Be ready to calculate heat input from volts, amps and travel speed, and to answer what happens when one value changes. Know that thicker plate, lower heat input and no preheat all increase cooling rate.

## Preheat and Interpass Temperature

### What Preheat Does

**Preheat** is heating the base metal to a stated minimum temperature before welding starts, and holding at least that temperature in the area being welded. Figure 5-4 shows why it works.

![Cooling curves with and without preheat](../images/diagrams/ch05-preheat-cooling.png)

*Figure 5-4. Cooling of the HAZ with no preheat (solid line, plate at 70 °F) and with 300 °F preheat (dashed line). The gray band is the critical cooling range. The preheated weld takes longer to pass through it.*

Both curves start at the same peak. The solid curve (no preheat) falls steeply through the gray band; the dashed curve (preheated) falls more gently and takes longer to cross it. The dashed curve also levels off at a higher temperature, because the plate itself is warm. That gives three benefits:

1. **Softer HAZ.** Slower cooling through the critical range forms less martensite.
2. **Hydrogen escapes.** Steel that stays warm longer lets dissolved hydrogen diffuse out before the weld reaches room temperature.
3. **Lower shrinkage stress.** A smaller temperature difference between weld and plate means less distortion and lower residual stress. Preheat also drives off surface moisture.

Preheat is not only for exotic steels. It is required for thick sections, high-carbon or high-alloy steels, high-restraint joints, and cold base metal. Many codes require that steel below a certain temperature be warmed before any welding at all; the governing code sets that temperature.

### How Preheat Is Applied

Shops use fuel-gas torches with a broad, soft flame (often called rosebud tips), electric resistance heating pads, induction coils, or ovens. Figure 5-5 shows a torch being used. The goal is even heat through the full thickness, not a hot surface with a cold core. Spreading the heat slowly and checking it at the right spot is more important than the tool used.

![Worker preheating a thick steel plate with a fuel-gas torch](../images/photos/ph05-preheat.png)

*Figure 5-5. Preheating a heavy plate with a fuel-gas torch before welding.*

### How Preheat Is Measured

Three tools are common.

- **Temperature-indicating crayons.** Each crayon is rated for one temperature. Stroke it on the steel: if the mark melts and turns liquid or glossy, the metal is at or above the rating. If the mark stays dry and chalky, the metal is below it. To check a minimum preheat, use a crayon rated at that minimum and expect it to melt. To check a maximum interpass temperature, use a crayon rated at the maximum and expect it **not** to melt.
- **Contact pyrometers.** A probe with a thermocouple tip is pressed against the steel and gives a direct reading.
- **Infrared (IR) thermometers.** These read surface temperature without contact. They are fast, but shiny or scaled surfaces can fool them, so the emissivity setting and the spot size must suit the job.

**Where** you measure matters as much as how. The procedure or code states how far from the joint to measure and on which side. In general you check a set distance away from the weld edge, on the base metal, so that you are reading the temperature of the surrounding steel and not just the hot spot where the torch just played. Where practical, the reading is taken on the face opposite the heat source, or after the heat has had time to soak through. Follow the WPS; it governs.

### Interpass Temperature

**Interpass temperature** is the temperature of the weld area just before the next pass is started. Procedures commonly set:

- A **minimum** interpass temperature, usually equal to the minimum preheat, so the weld never cools below preheat between passes.
- A **maximum** interpass temperature on some steels, to protect toughness and strength. Too much accumulated heat acts like excessive heat input: coarse grains, low toughness, and softening of quenched-and-tempered or heat-treated steels. Austenitic stainless steel is also often limited to reduce problems from sensitization and distortion.

The inspector's job is to confirm both limits with the same tools used for preheat, at the location the procedure specifies.

### Converting Temperatures

Preheat may be stated in either scale, and the exam may ask you to convert.

- °F = (°C × 1.8) + 32
- °C = (°F − 32) ÷ 1.8

*Example.* A preheat of 120 °C is (120 × 1.8) + 32 = 216 + 32 = 248 °F. A preheat of 200 °F is (200 − 32) ÷ 1.8 = 168 ÷ 1.8 = 93 °C (rounded).

> **What the exam asks:** Know why preheat is used (slower cooling, softer HAZ, hydrogen escape, lower stress), the three common measuring tools, and the crayon rule: a crayon that melts shows the steel is at or above its rated temperature. Expect a temperature conversion and a question about maximum interpass temperature.

## Hardenability and Carbon Equivalent

### Hardness Versus Hardenability

These two words sound alike but mean different things.

- **Hardness** is how hard a piece of steel is right now.
- **Hardenability** is how easily a steel forms martensite when it cools, and how deep the hardening goes. A steel with high hardenability will form martensite even at moderate cooling rates, such as those in a normal weld.

Carbon controls how hard martensite can get. Alloying elements such as manganese, chromium, molybdenum and nickel mainly control hardenability: they make it easier for martensite to form at slower cooling rates. A low-alloy steel with modest carbon can therefore be harder to weld than a plain carbon steel with a little more carbon.

### Carbon Equivalent

Because many elements push in the same direction, engineers combine them into one number: the **carbon equivalent (CE)**. It expresses the whole chemistry as if it were all carbon. The formula widely used for carbon and carbon-manganese steels is the one published by the International Institute of Welding (IIW), shown in Figure 5-6.

![Carbon equivalent formula with example and scale](../images/diagrams/ch05-carbon-equivalent.png)

*Figure 5-6. The IIW carbon equivalent formula, a worked example, and what a low or high CE means for welding. All amounts are in percent by weight from the material test report.*

**CE = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15**

Read it as a weighting system. Carbon counts in full. Manganese counts one-sixth as much. Chromium, molybdenum and vanadium count one-fifth. Nickel and copper count only one-fifteenth, because they add far less to hardenability.

*Worked example.* A plate's mill test report shows C 0.16, Mn 1.20, Cr 0.15, Mo 0.05, V 0.00, Ni 0.20, Cu 0.25.

- C = 0.16
- Mn/6 = 1.20 ÷ 6 = 0.20
- (Cr + Mo + V)/5 = (0.15 + 0.05 + 0.00) ÷ 5 = 0.20 ÷ 5 = 0.04
- (Ni + Cu)/15 = (0.20 + 0.25) ÷ 15 = 0.45 ÷ 15 = 0.03
- CE = 0.16 + 0.20 + 0.04 + 0.03 = **0.43**

### What the Number Means

The scale at the bottom of Figure 5-6 shows the trend: the **higher the CE, the harder the HAZ can become and the more preheat and care the steel needs**. As a rough guide often quoted in welding texts:

- CE below about 0.40: generally good weldability; preheat often not needed for thin material.
- CE about 0.40 to 0.60: preheat is usually needed, and low-hydrogen practice is important.
- CE above about 0.60: difficult to weld; high preheat, strict hydrogen control and often postweld heat treatment.

These bands are only a guide. Thickness, restraint and hydrogen level also matter, and the actual preheat comes from the code or the qualified procedure. The inspector's use for CE is practical: if a different heat of steel arrives with higher carbon or manganese than the procedure expected, the CE tells you the welding may need more care, and you raise the question before welding starts.

> **Memory aid:** "Six, five, fifteen." Manganese over 6; chromium, molybdenum and vanadium over 5; nickel and copper over 15.

> **What the exam asks:** Expect to compute a CE from a list of elements, and to know that a higher CE calls for more preheat. Know the difference between hardness (the state now) and hardenability (the ability to form martensite).

## The Metallurgy of Hydrogen Cracking

Chapter 6 shows what hydrogen cracks look like and where they sit. This section explains why they happen inside the steel, because every preventive step in the procedure attacks one link of that chain.

### The Three Conditions

Hydrogen cracking (also called cold cracking or delayed cracking) needs three conditions at the same time, and a fourth factor, temperature, that sets when it happens. Figure 5-7 shows the three as overlapping circles.

![Three overlapping conditions for hydrogen cracking](../images/diagrams/ch05-hydrogen-cracking.png)

*Figure 5-7. Hydrogen cracking occurs where all three circles overlap: hydrogen in the weld, a hard, crack-sensitive microstructure, and tensile (residual) stress. The box lists the ways to prevent it.*

1. **Hydrogen in the weld.** The arc breaks down water, oil, grease, paint and the moisture held in electrode coatings and fluxes. The separated hydrogen dissolves in the molten pool as single atoms.
2. **A susceptible microstructure.** Usually hard martensite in the HAZ, especially the coarse-grain region next to the fusion line.
3. **Tensile stress.** Shrinkage of the cooling weld pulls on the surrounding metal. High restraint, thick sections and poor fit-up add to it.

The temperature factor: hydrogen cracks form when the steel is near room temperature, roughly below about 200 °C (about 400 °F), which is why they are called cold cracks.

### Where the Hydrogen Goes

Here is the part that the crystal structure explains.

- **Austenite (FCC) can hold much more hydrogen than ferrite (BCC)**, but hydrogen moves through it slowly.
- **Ferrite and martensite (BCC-type) hold very little hydrogen**, but hydrogen moves through them quickly.

In a typical carbon steel weld, the low-carbon weld metal transforms from austenite to ferrite at a higher temperature than the higher-carbon HAZ next to it. When the weld metal transforms first, its ability to hold hydrogen drops sharply, and the hydrogen is pushed into the HAZ, which is still austenite and can accept it. A moment later the HAZ itself transforms, often to martensite, trapping that hydrogen in the hardest, most brittle part of the joint. Hydrogen atoms then collect at tiny flaws and grain boundaries, where they combine and build pressure while shrinkage stress pulls on the same spot. A crack starts and grows step by step.

Because hydrogen needs time to migrate, the crack may appear hours or even days after welding. That is why the cracking is called **delayed**, and why some codes require a waiting time before final inspection of high-strength steels.

Austenitic stainless steel welds are largely free of this problem: they stay FCC, they do not form martensite, and they can hold hydrogen without trouble.

### Breaking the Chain

Look again at the box in Figure 5-7. Each measure removes or weakens one condition.

- **Reduce hydrogen:** use low-hydrogen processes and electrodes, store and re-dry them as the manufacturer and procedure require, keep fluxes dry, and weld on clean, dry metal.
- **Reduce hardness:** preheat, maintain interpass temperature, use adequate heat input, and choose steels with lower CE where possible.
- **Let hydrogen escape:** keep the weld warm. Preheat helps, and a **post-heat** (sometimes called a hydrogen bake-out), in which the joint is held at an elevated temperature for a period right after welding, drives hydrogen out before the joint cools. The procedure sets the temperature and time.
- **Reduce stress:** good fit-up, sensible weld sequence, no oversize welds, and less restraint.

> **What the exam asks:** Know the three conditions, know that the HAZ (especially the coarse-grain region) is the usual crack location, and know that preheat works on two conditions at once: it lowers hardness and gives hydrogen time to leave. Expect a "which is NOT a way to prevent hydrogen cracking" question.

## Heat Treatments

### Postweld Heat Treatment (Stress Relief)

When a weld cools, the shrinking metal is held by the cooler metal around it. The result is **residual stress** locked into the joint, often as high as the yield strength of the material. **Postweld heat treatment (PWHT)**, in its most common form called **stress relief**, heats the welded part to a temperature high enough that the steel's yield strength drops, so the locked-in stresses relax by slight plastic flow. The same heating also **tempers** hard martensite in the HAZ, making it tougher and less crack-sensitive.

Figure 5-8 shows a typical cycle.

![Postweld heat treatment cycle](../images/diagrams/ch05-pwht-cycle.png)

*Figure 5-8. A stress-relief cycle: controlled heating, a hold (soak) at temperature, controlled cooling, then still-air cooling. The whole cycle stays below the lower critical temperature (A1).*

Notice the key features:

- **Below A1.** Stress relief of carbon steel is done below the lower critical temperature, so the steel does not transform back to austenite. For carbon steel, the range is commonly around 1100 °F to 1200 °F (about 595 °C to 650 °C), but the code or WPS sets the actual values.
- **Controlled heating rate.** Above a certain temperature (the dotted line in the figure), the heating rate is limited. Heating too fast makes the thin parts hotter than the thick parts, which creates new stresses and distortion.
- **Holding (soak) time.** The part is held at temperature long enough for heat to soak through and for stress to relax. Holding time usually depends on thickness.
- **Controlled cooling rate.** Cooling is also limited above the same temperature, for the same reason.
- **Still-air cooling.** Once below the controlled range, the part may cool in still air.

The rates, temperature range, holding time and the temperature at which control begins all come from the governing code and the WPS. The inspector's role is to check the records: thermocouples attached at the required locations, the chart from the recorder, and the readings against the specified limits. A gap in the chart, a thermocouple that fell off, or a hold that ran short is a nonconformance to report.

PWHT has side effects. On some steels it can lower strength or toughness if overdone, and some low-alloy steels can crack during the heating (called reheat or stress-relief cracking). That is another reason the cycle is specified and recorded, not guessed.

### Other Heat Treatments to Know

These are mainly done by the steel mill or a heat treating shop, but you should know the names.

- **Annealing (full annealing).** Heat above the upper critical temperature (A3), hold, then cool very slowly, usually in the furnace. Produces the softest, most ductile condition, with coarse pearlite.
- **Normalizing.** Heat above A3, hold, then cool in still air. Cooling is faster than annealing, so the grains are finer and the steel is a bit stronger and tougher. Normalizing is often used to refine the coarse grain structure of forgings, castings and some welds.
- **Quenching.** Heat into the austenite range, then cool rapidly in water, oil or brine. Produces martensite: very hard and strong but brittle.
- **Tempering.** Reheat a quenched (hardened) steel to a temperature below A1, then cool. Tempering trades some hardness for much better toughness. Steels sold as **quenched and tempered (Q&T)** get their strength from this two-step process, which is why welding procedures for them often limit heat input and interpass temperature: too much heat can undo the treatment.

| Treatment | Heated to | Cooled by | Result |
|---|---|---|---|
| Stress relief (PWHT) | Below A1 | Controlled, then still air | Lower residual stress; tempered HAZ |
| Annealing | Above A3 | Very slowly in the furnace | Softest, most ductile |
| Normalizing | Above A3 | Still air | Fine grains, good strength and toughness |
| Quenching | Austenite range | Water, oil or brine | Martensite: hard, brittle |
| Tempering | Below A1, after quench | Air | Tougher, slightly less hard |

> **Memory aid:** Annealing cools in the furnace, normalizing cools in the air, quenching cools in the tank. The faster the cooling, the harder the steel.

> **What the exam asks:** Know that stress relief is done below A1 and that the code or WPS sets its rates, temperature and holding time. Know the cooling medium for annealing (furnace), normalizing (still air) and quenching (liquid), and that tempering follows quenching to restore toughness.

## Chapter Summary

- Iron is BCC (ferrite) at room temperature and FCC (austenite) at high temperature. This allotropic change is what makes steel heat-treatable.
- Strength, ductility, toughness, hardness and fatigue resistance are separate properties. Harder usually means less ductile and less tough.
- Carbon has the biggest effect on hardness and weldability. Know the job of Mn, Si, Cr, Ni, Mo, and the harm done by S and P.
- On the iron-carbon diagram, A1 is about 727 °C (1341 °F), A3 slopes down to meet it at the eutectoid point, about 0.77 percent carbon. Slow cooling gives ferrite and pearlite; fast cooling gives martensite.
- A weld has weld metal, a HAZ, and unaffected base metal. Peak temperature sets each zone. The coarse-grain HAZ beside the fusion line is the most crack-sensitive region.
- Heat input = (V × A × 60) ÷ travel speed. Thick plate, low heat input and cold steel cool fast; preheat and higher heat input slow cooling.
- Preheat and interpass temperature are measured with crayons, contact pyrometers or IR thermometers, at the location the procedure specifies.
- CE = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15. Higher CE means more preheat.
- Hydrogen cracking needs hydrogen, a hard microstructure and tensile stress. Remove any one to prevent it.
- Stress relief is done below A1 with controlled heating, holding and cooling set by the code or WPS.

## Practice Questions

**5-1.** At room temperature, plain carbon steel with low carbon content consists mainly of which crystal structure?

A. Face-centered cubic
B. Body-centered cubic
C. Hexagonal close-packed
D. Body-centered tetragonal

![Figure for Question 5-2](../images/diagrams/ch05-crystal-structures.png)

*Figure for Question 5-2.*

**5-2.** In the figure, the structure on the right, with an atom at the center of each face, is the structure of:

A. Ferrite
B. Martensite
C. Cementite
D. Austenite

**5-3.** A metal that can change from one crystal structure to another while still solid is described as:

A. Allotropic
B. Eutectoid
C. Ductile
D. Hypoeutectoid

**5-4.** Which statement about grain size in steel is generally true?

A. Coarse grains give the best toughness
B. Grain size has no effect on properties
C. Fine grains give better toughness than coarse grains
D. Grains only form in the weld metal

**5-5.** A quick magnet check is MOST useful for telling apart:

A. Two grades of carbon steel
B. A normalized and an annealed carbon steel
C. An austenitic stainless steel and a carbon steel
D. Weld metal and HAZ in the same carbon steel joint

**5-6.** The ability of a metal to absorb energy and resist a crack growing, especially under sudden loading, is called:

A. Toughness
B. Hardness
C. Yield strength
D. Elasticity

**5-7.** The stress at which a metal begins to deform permanently is its:

A. Tensile strength
B. Fatigue strength
C. Modulus
D. Yield strength

**5-8.** A crane girder cracks after years of service, even though each lift loaded it well below the yield strength. The MOST likely failure mode is:

A. Ductile overload
B. Fatigue
C. Hydrogen cracking
D. Lamellar tearing

**5-9.** In carbon steel, increasing hardness usually causes:

A. Lower ductility and toughness
B. Higher ductility
C. Higher toughness at low temperature
D. No change in other properties

**5-10.** Which element has the greatest effect on the hardness and weldability of carbon steel?

A. Silicon
B. Manganese
C. Carbon
D. Copper

**5-11.** Which alloying element is added mainly to improve toughness at low temperature?

A. Molybdenum
B. Sulfur
C. Phosphorus
D. Nickel

**5-12.** Sulfur in steel is a concern during welding mainly because it promotes:

A. Underbead cracking
B. Hot cracking
C. Porosity from moisture
D. Lamellar tearing only in the weld metal

**5-13.** Manganese and silicon are both used in filler metals partly because they:

A. Make the weld nonmagnetic
B. Act as deoxidizers
C. Reduce hardenability
D. Prevent all forms of cracking

**5-14.** Chromium-molybdenum steels are commonly used in high-temperature piping. Molybdenum is added mainly for:

A. Strength at high temperature
B. Free machining
C. Lower hardenability
D. Nonmagnetic behavior

![Figure for Question 5-15](../images/diagrams/ch05-iron-carbon.png)

*Figure for Question 5-15.*

**5-15.** Using the figure, at what carbon content and temperature is the eutectoid point?

A. About 2.1 percent carbon, about 1150 °C
B. About 0.02 percent carbon, about 912 °C
C. About 0.77 percent carbon, about 727 °C
D. About 0.30 percent carbon, about 800 °C

![Figure for Question 5-16](../images/diagrams/ch05-iron-carbon.png)

*Figure for Question 5-16.*

**5-16.** Using the figure, a steel with 0.20 percent carbon is held at 1000 °C. Which phase is present?

A. Ferrite + pearlite
B. Liquid
C. Ferrite + austenite
D. Austenite

**5-17.** The horizontal line at about 727 °C (1341 °F) on the iron-carbon diagram is the:

A. Lower critical temperature, A1
B. Upper critical temperature, A3
C. Acm line
D. Melting line

**5-18.** Pearlite is BEST described as:

A. A single hard phase of iron carbide
B. FCC iron with dissolved carbon
C. Thin alternating layers of ferrite and cementite
D. Iron with trapped carbon in a distorted lattice

**5-19.** Austenite in a carbon steel is cooled very rapidly to room temperature. The hard, brittle structure that forms is:

A. Pearlite
B. Martensite
C. Ferrite
D. Cementite

**5-20.** Two steels are quenched at the same rate. Which one will form the HARDEST martensite?

A. 0.05 percent carbon
B. 0.10 percent carbon
C. 0.20 percent carbon
D. 0.45 percent carbon

![Figure for Question 5-21](../images/diagrams/ch05-weld-zones.png)

*Figure for Question 5-21.*

**5-21.** In the figure, which zone lies directly against the fusion line on the base-metal side?

A. Fine-grain HAZ
B. Intercritical HAZ
C. Coarse-grain HAZ
D. Unaffected base metal

![Figure for Question 5-22](../images/diagrams/ch05-weld-zones.png)

*Figure for Question 5-22.*

**5-22.** According to the graph in the figure, the intercritical HAZ is the band whose peak temperature fell:

A. Between A1 and A3
B. Above the melting temperature
C. Well above A3
D. Below A1

**5-23.** The heat-affected zone is BEST defined as base metal that:

A. Was melted and mixed with filler metal
B. Did not melt but had its structure or properties changed by the heat
C. Was not affected by welding at all
D. Was removed by grinding before welding

**5-24.** Which region of a carbon steel weld is usually the MOST sensitive to hydrogen cracking?

A. The unaffected base metal
B. The weld face
C. The fine-grain HAZ
D. The coarse-grain HAZ

**5-25.** Calculate the heat input for a weld made at 28 volts, 220 amps and a travel speed of 12 in./min.

A. 513 J/in.
B. 6,160 J/in.
C. 22,000 J/in.
D. 30,800 J/in.

**5-26.** A welder doubles travel speed while keeping volts and amps the same. The heat input will:

A. Double
B. Stay the same
C. Drop by half
D. Increase by four times

**5-27.** Which condition causes the FASTEST cooling of a weld HAZ?

A. Thick plate with no preheat and low heat input
B. Thin plate with preheat
C. Thick plate with preheat and high heat input
D. Thin plate with high heat input

**5-28.** Which result is MOST likely if heat input is far too high on a quenched-and-tempered steel?

A. A narrower, harder HAZ
B. Coarse grains, lower toughness and softening of the HAZ
C. Faster cooling and more martensite
D. More hydrogen in the weld metal

**5-29.** A procedure requires 300 °F minimum preheat. The inspector strokes a 300 °F temperature-indicating crayon on the base metal and the mark stays dry and chalky. This shows that the steel is:

A. At exactly 300 °F
B. Above 300 °F
C. Below 300 °F
D. Too hot to weld

![Figure for Question 5-30](../images/diagrams/ch05-preheat-cooling.png)

*Figure for Question 5-30.*

**5-30.** In the figure, which curve takes LONGER to pass through the gray critical cooling range?

A. The dashed curve, preheated to 300 °F
B. The solid curve, no preheat
C. Both take the same time
D. Neither curve enters the range

![Figure for Question 5-31](../images/diagrams/ch05-preheat-cooling.png)

*Figure for Question 5-31.*

**5-31.** According to the note in the figure, preheat helps because it gives:

A. A harder HAZ and faster cooling
B. A wider weld face
C. Higher heat input from the arc
D. A softer HAZ and more time for hydrogen to escape

**5-32.** Convert a preheat of 150 °C to Fahrenheit.

A. 270 °F
B. 302 °F
C. 238 °F
D. 334 °F

**5-33.** A procedure sets a maximum interpass temperature of 500 °F. Which crayon check confirms the steel is NOT too hot to start the next pass?

A. A 500 °F crayon that does not melt
B. A 500 °F crayon that melts
C. A 200 °F crayon that melts
D. A 600 °F crayon that melts

**5-34.** Where should preheat temperature be measured?

A. Only on the weld face of the previous pass
B. Directly in the torch flame
C. At the distance and location stated in the procedure or code
D. Anywhere on the part, since temperature is uniform

**5-35.** Which is NOT a common tool for measuring preheat temperature?

A. Temperature-indicating crayon
B. Contact pyrometer
C. Infrared thermometer
D. Fillet weld gauge

**5-36.** Hardenability is BEST defined as:

A. The hardness of the steel as received
B. The ability of a steel to form martensite on cooling
C. The resistance of steel to scratching
D. The maximum hardness allowed by the code

![Figure for Question 5-37](../images/diagrams/ch05-carbon-equivalent.png)

*Figure for Question 5-37.*

**5-37.** Using the formula in the figure, calculate the CE of a steel with C 0.18, Mn 1.50, Cr 0.20, Mo 0.10, V 0.05, Ni 0.30, Cu 0.15.

A. 0.43
B. 0.48
C. 0.53
D. 0.60

![Figure for Question 5-38](../images/diagrams/ch05-carbon-equivalent.png)

*Figure for Question 5-38.*

**5-38.** Using the formula in the figure, a steel contains C 0.25 and Mn 0.90, with no other alloying elements listed. Its CE is:

A. 0.40
B. 0.34
C. 1.15
D. 0.43

**5-39.** Steel X has a CE of 0.35 and steel Y has a CE of 0.55. Both are the same thickness. Which statement is MOST likely true?

A. Steel X needs more preheat than steel Y
B. Both need the same preheat because thickness is the same
C. Neither needs preheat because CE does not affect cracking
D. Steel Y needs more preheat than steel X

![Figure for Question 5-40](../images/diagrams/ch05-hydrogen-cracking.png)

*Figure for Question 5-40.*

**5-40.** According to the figure, which is NOT one of the three conditions needed for hydrogen cracking?

A. Hydrogen in the weld
B. Porosity in the weld metal
C. A hard, crack-sensitive microstructure
D. Tensile (residual) stress

**5-41.** Hydrogen cracks may not appear until hours or days after welding because:

A. The steel keeps transforming to austenite at room temperature
B. Sulfur slowly collects at grain boundaries
C. Hydrogen needs time to migrate and build up at a flaw
D. Inspection tools cannot detect cracks until they are cold

**5-42.** Austenitic stainless steel welds rarely suffer hydrogen cracking mainly because:

A. They stay FCC, do not form martensite, and can hold hydrogen
B. They contain more carbon than carbon steel
C. They are always welded with high heat input
D. They are always stress relieved

![Figure for Question 5-43](../images/diagrams/ch05-pwht-cycle.png)

*Figure for Question 5-43.*

**5-43.** In the figure, the whole stress-relief cycle stays below which temperature?

A. The melting temperature
B. The upper critical temperature, A3
C. The preheat temperature
D. The lower critical temperature, A1

**5-44.** Who or what sets the heating rate, holding time and temperature for a postweld heat treatment?

A. The welder, based on experience
B. The governing code and the WPS
C. The inspector, based on plate color
D. The steel mill test report

**5-45.** A steel is heated above A3 and then allowed to cool in still air. This heat treatment is:

A. Annealing
B. Quenching
C. Normalizing
D. Tempering
