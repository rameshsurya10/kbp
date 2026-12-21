# Chapter 2 — Welding and Cutting Processes

A welding inspector does not have to be the best welder in the shop, but you do have to know how each process works. If you understand where the heat comes from, what protects the molten metal, and what the welder controls, you can predict which flaws a process tends to make and what to watch while it runs.

This chapter covers the arc welding processes you will meet most often on the Part A exam, plus the two common thermal cutting methods. Each section follows the same pattern: how it works, the equipment, the shielding, the filler metal, the strong and weak points, the typical discontinuities, and what you check as the inspector.

## Process Names and Letter Codes

The American Welding Society gives every process a standard name and a short letter designation. Use these letters on the exam and on your reports, because shop slang varies from one region to the next.

| AWS letters | Standard name | Common shop name |
|---|---|---|
| SMAW | Shielded metal arc welding | Stick |
| GMAW | Gas metal arc welding | MIG or MAG |
| FCAW | Flux cored arc welding | Flux core, dual shield, inner shield |
| GTAW | Gas tungsten arc welding | TIG, heli-arc |
| SAW | Submerged arc welding | Sub arc |
| OFC | Oxyfuel gas cutting | Torch cutting, burning |
| PAC | Plasma arc cutting | Plasma |

Notice the pattern in the welding names. The last two letters "AW" mean arc welding. The first letters tell you what makes this kind of arc welding different: a shielded metal electrode, a gas and a metal wire, a flux-filled wire, a gas and a tungsten electrode, or an arc buried under flux. For cutting, the last letter "C" means cutting.

> **What the exam asks:** Expect a question that gives a shop name ("stick," "TIG") and asks for the AWS letters, or the reverse. Know all seven by heart.

## The Welding Circuit

Every arc welding process uses the same basic loop of electricity. Figure 2-1 shows it on the left side.

![The welding circuit and the three current types](../images/diagrams/ch02-welding-circuit.png)

*Figure 2-1. Left: current leaves the power source through the electrode lead, passes through the electrode holder and electrode, jumps the arc to the workpiece, and returns through the work lead and clamp. Right: the three current choices, DCEP, DCEN and AC.*

Follow the path in the figure. Current leaves the **power source** on the **electrode lead**, flows into the **electrode holder** (or the torch or gun on a wire process), and down the **electrode**. At the tip of the electrode the current crosses a small gap to the **workpiece**. That gap is the **arc**: a column of hot, electrically conducting gas. The current then flows through the workpiece to the **work lead and clamp** and back to the machine.

The arc is where the welding heat comes from. Arc temperatures are far above the melting point of steel, so the arc melts both the tip of the electrode (if the electrode is meant to melt) and a small spot of base metal. Together they form the **weld pool**.

Shop workers often call the work lead the "ground." It is not an electrical safety ground. It is half of the welding circuit. A loose or rusty work clamp adds resistance, makes the arc unstable, and can heat the clamp area. Inspectors notice a poor work connection because it can cause arc strikes where the clamp touches the part, or stray current through bearings and fixtures.

### Constant Current and Constant Voltage

Welding power sources come in two basic designs. The difference is which value the machine holds steady when the arc length changes.

A **constant current (CC)** machine holds the amperage nearly steady. If the welder's hand moves and the arc gets longer, the voltage rises but the current changes only a little. Because amperage controls how fast the electrode melts and how much heat goes into the joint, the welder keeps steady heat even though the human hand is never perfectly still. This is why CC machines are used for the **manual** processes, where a person controls the arc length: **SMAW** and **GTAW**. Plasma arc cutting also uses a CC supply.

A **constant voltage (CV)** machine holds the voltage nearly steady. The welder (or the procedure) sets a voltage, and that voltage mostly sets the arc length. The current is set by how fast the wire feeder pushes wire into the arc. The CV design gives the wire processes a handy self-correction: if the wire gets too close to the pool, the arc shortens, current jumps up, and the wire burns back to the set length; if it gets too far away, current drops and the wire catches up. **GMAW** and **FCAW** use CV machines. **SAW** most often runs on CV, though large-diameter SAW wires are sometimes run on CC with a voltage-sensing feeder.

> **Memory aid:** "Hand-held stick, hand-held tungsten: hold the Current." Wire feeders and CV go together, because the wire speed sets the amps.

### Polarity: DCEP, DCEN and AC

The right side of Figure 2-1 shows the three current types.

- **DCEP** means direct current, electrode positive. The electrode lead is on the positive terminal. The older name is **reverse polarity**.
- **DCEN** means direct current, electrode negative. The older name is **straight polarity**.
- **AC** means alternating current. The polarity flips back and forth many times every second (US line power runs at 60 full cycles per second, so the current changes direction 120 times a second), so the electrode spends half its time positive and half negative.

Polarity matters because it changes where the heat goes and how the arc behaves.

In **GTAW**, where the tungsten is not supposed to melt, the rule is simple. With DCEN, most of the heat lands on the work, which gives a narrow, deep weld and keeps the tungsten cool. With DCEP, most of the heat lands on the tungsten, so the electrode overheats unless it is very large; DCEP is rarely used for GTAW. AC splits the difference: the electrode-positive half of each cycle breaks up surface oxide (the "cleaning action" that aluminum needs), and the electrode-negative half supplies penetration and lets the tungsten cool.

In the **consumable-electrode** processes the result is less obvious. For SMAW and GMAW, DCEP usually gives deeper penetration and a more stable arc, while DCEN melts the electrode faster and gives shallower penetration. That is why most GMAW is done on DCEP and why many SMAW electrodes are rated for DCEP. Several self-shielded flux cored wires are designed to run on DCEN.

AC is useful with SMAW when **arc blow** is a problem. Arc blow is the arc wandering off line because of magnetic fields in the part, most often near the ends of a joint or in magnetized steel. Since AC keeps reversing, the magnetic push averages out.

> **What the exam asks:** Know both names for each polarity (DCEP = reverse, DCEN = straight). Know that GTAW on steel uses DCEN, GTAW on aluminum uses AC, and GMAW uses DCEP. Know which processes use CC and which use CV.

### Duty Cycle

A welding machine heats up inside while it works. **Duty cycle** is the percentage of a set test period that the machine can deliver its rated output without overheating. In the United States the test period is normally ten minutes.

A machine rated at 300 amps and 60% duty cycle can weld at 300 amps for 6 minutes out of every 10, then must idle for 4 minutes to cool. Run it at a lower current and its allowable duty cycle goes up; run it above its rating and duty cycle drops. Exceeding the duty cycle can trip a thermal cutout or damage the machine. Automatic processes such as SAW often need machines rated at or near 100% duty cycle because they weld continuously.

> **What the exam asks:** A simple duty-cycle calculation is fair game: "60% duty cycle" means 6 minutes of welding in each 10-minute period at the rated current.

### Heat Input

Heat input describes how much arc energy is put into each inch of weld. A common way to estimate it is: volts × amps × 60, divided by travel speed in inches per minute, giving joules per inch. More volts or amps raise heat input; faster travel lowers it. The procedure may limit heat input because too much can harm toughness in some steels and too little can cause incomplete fusion or fast cooling. The inspector checks the welding variables that feed this calculation (current, voltage and travel speed) against the welding procedure specification (WPS).

> **What the exam asks:** Know which way each variable moves heat input. Slower travel speed means higher heat input.

## Shielded Metal Arc Welding (SMAW)

SMAW is the oldest of the common arc processes and still the most portable. Figure 2-2 shows a stick electrode making a weld.

![Electrode with a flux coating welding a plate](../images/diagrams/ch02-smaw.png)

*Figure 2-2. A covered electrode: the arc melts the core wire and the flux coating together. The burning coating gives off a gas shield, the melted flux floats up as slag on the solidified weld metal, and travel is to the right.*

### How It Works

The electrode is a short length of solid **core wire** wrapped in a **flux coating**. The welder clamps the bare end into the electrode holder, strikes an arc against the work, and feeds the electrode down into the joint by hand as it melts, while also moving it along the joint.

The coating does several jobs at once, as Figure 2-2 shows.

1. **Gas shield.** As the coating burns, it gives off gas that pushes air away from the arc and pool. Oxygen and nitrogen in the air would otherwise make the weld porous and brittle.
2. **Slag.** Melted flux floats to the top of the pool and hardens into a crust of slag. The slag protects the hot metal as it cools, slows the cooling rate a little, and helps shape the bead. It must be chipped off before the next pass.
3. **Arc stability.** Some ingredients make the arc easier to start and keep lit, which is what allows certain electrodes to run on AC.
4. **Alloys and cleaning.** The coating can add deoxidizers that tie up oxygen, plus alloying elements, and iron powder to raise the deposition rate.

### Equipment

A CC power source (AC, DC or both), an electrode lead and holder, a work lead and clamp, and the electrodes. That is all. No gas bottles, no wire feeder. The equipment is cheap and can go almost anywhere: up a tower, inside a tank, down a trench, out in the wind.

### Electrode Classification

Carbon steel covered electrodes are classified under AWS A5.1 with a code like **E7018**. Read it like this:

- **E** means electrode.
- The first two digits (**70**) give the minimum tensile strength of the weld metal in thousands of pounds per square inch (ksi). So E70XX deposits weld metal of at least 70,000 psi tensile strength. An E60XX is at least 60 ksi.
- The third digit (**1**) gives the welding positions. A 1 means all positions; a 2 means flat and horizontal fillet welds only; a 4 means flat, horizontal, overhead and vertical-down.
- The last digit (**8**), read together with the third, tells the coating type and the current the electrode is made for.

A few common examples you should recognize:

| Electrode | Coating idea | Current | Typical use |
|---|---|---|---|
| E6010 | High-cellulose, sodium | DCEP | Deep, digging arc; pipe root passes |
| E6011 | High-cellulose, potassium | AC or DCEP | Like 6010 but runs on AC |
| E6013 | High-titania (rutile) | AC or DC | Smooth, easy arc on light sheet work |
| E7018 | Low-hydrogen, iron powder | AC or DCEP | Structural work where cracking is a concern |
| E7024 | Iron powder, titania | AC or DC | Fast, heavy fillets in flat and horizontal only |


Low-alloy electrodes add a suffix after a dash, such as E8018-C3, where the suffix points to the alloy chemistry. Optional designators such as "H4" or "H8" mark electrodes that meet a limit on diffusible hydrogen in the weld metal.

### Low-Hydrogen Electrodes and Storage

Electrodes like E7018 are called **low-hydrogen** because their coatings have very little moisture or hydrogen-bearing material. Hydrogen dissolved in the weld can cause delayed cracking in the heat-affected zone of hardenable steels, sometimes hours after welding. But the coating picks up moisture from the air once the sealed can is opened. For that reason low-hydrogen electrodes are kept in heated holding ovens after opening, and the governing code or WPS limits how long they may sit out in the open air and whether they can be re-dried. Wet low-hydrogen electrodes are one of the most common causes of hydrogen cracking that an inspector can prevent.

Cellulose electrodes such as E6010 are the opposite: they are meant to contain some moisture, and baking them can ruin how they run.

### Advantages and Limits

Advantages: simple, portable, cheap equipment; works in all positions; tolerates wind better than gas-shielded processes; huge range of electrode types for many metals.

Limits: low deposition rate; the welder stops every few minutes to change electrodes, and each stop leaves a start and a stop that can hold flaws; the unused **stub** is wasted; slag must be cleaned between passes; the quality depends heavily on the welder's hand. SMAW is not used on very thin sheet or on reactive metals like titanium.

### Typical Discontinuities

- **Slag inclusions** from poor cleaning between passes or from slag running ahead of the arc.
- **Porosity**, including starting porosity on low-hydrogen electrodes when the arc is held long at a restart, and porosity from damp electrodes.
- **Hydrogen (cold) cracking** from wet low-hydrogen electrodes or missed preheat.
- **Arc strikes** outside the weld area when the welder starts the arc on the base metal.
- **Undercut** and **incomplete fusion** from wrong angle, current or travel speed.
- Flaws at **starts and stops**, such as crater cracks if the welder breaks the arc without filling the crater.

### What the Inspector Checks

Check that the electrode classification and diameter match the WPS. Check oven temperatures and how long low-hydrogen electrodes have been out. Check current and polarity at the machine. Watch interpass cleaning, restarts, and crater fill. Look for arc strikes on the base metal.

> **What the exam asks:** Be ready to decode E7018 (70 ksi minimum tensile, all positions, low-hydrogen coating) and to say why low-hydrogen electrodes go back in the oven. Know that SMAW uses a CC power source and that the flux coating provides both the gas shield and the slag.

## Gas Metal Arc Welding (GMAW)

GMAW replaces the short stick with a continuous spool of bare wire and replaces the burning coating with gas from a cylinder. Figure 2-3 shows the business end of the gun.

![Wire welding gun with a gas nozzle over a plate](../images/diagrams/ch02-gmaw.png)

*Figure 2-3. A solid wire electrode is fed continuously through the contact tube. Shielding gas flows out of the gas nozzle around the arc. The finished weld metal behind the arc carries no slag.*

### How It Works

A wire feeder pushes a solid **wire electrode** off a spool, through a cable, and out the gun. Near the tip the wire slides through a copper **contact tube** (also called a contact tip). The contact tube is where the welding current actually enters the wire, so the only "live" length of wire is the short piece sticking out past the tip. That short piece is called the **electrode extension** or stickout. The welder pulls the trigger, the wire touches the work, the arc starts, and wire keeps feeding at a set speed.

The **gas nozzle** surrounds the contact tube. **Shielding gas** flows from a cylinder, through a regulator and flowmeter, out of the nozzle, and blankets the arc and pool. Because nothing else protects the metal, any draft that blows the gas away lets air reach the pool. Notice in Figure 2-3 that the weld behind the arc has **no slag**; GMAW leaves at most a few small glassy silicon islands on the bead.

Common shielding gases for carbon steel are pure carbon dioxide (CO2), argon mixed with CO2 (75% argon and 25% CO2 is a common shop mix), and argon with a little oxygen. Stainless steel and aluminum use argon-rich mixes or pure argon; aluminum needs inert gas because it would oxidize. When the gas is mostly argon or helium, the process may be called MIG (metal inert gas); when it contains active gases like CO2 or oxygen, it is sometimes called MAG (metal active gas). Both are GMAW.

### Equipment

A CV power source (normally DCEP), a wire feeder, a gun with cable, contact tubes and nozzles, a gas cylinder with regulator and flowmeter, and spools of wire. The equipment costs more than SMAW and the gun is tied to the feeder, so it is less portable.

### Wire Classification

Carbon steel solid wires are classified under AWS A5.18 with codes like **ER70S-6**:

- **ER** means the wire can be used as an electrode (in GMAW) or as a rod (in GTAW).
- **70** is the minimum tensile strength of the weld metal in ksi.
- **S** means solid wire.
- **6** identifies the chemical makeup. ER70S-6 carries higher levels of manganese and silicon deoxidizers than, for example, ER70S-3, which helps it handle mill scale and light rust.

Aluminum wires use alloy numbers, such as ER4043 and ER5356. Stainless wires use the stainless grade, such as ER308L.

### Metal Transfer Modes

How the melted metal leaves the tip of the wire and crosses the arc is called the **metal transfer mode**. The mode depends mostly on current (wire feed speed), voltage, wire size and shielding gas. Figure 2-4 shows the four modes side by side.

![Four sketches of droplets crossing the arc](../images/diagrams/ch02-gmaw-transfer-modes.png)

*Figure 2-4. GMAW transfer modes. From left: short-circuiting, where the wire touches the pool; globular, with large drops bigger than the wire; spray, a stream of fine droplets; and pulsed spray, one drop per current pulse.*

**Short-circuiting transfer (GMAW-S).** At low current and voltage, the wire tip actually touches the weld pool many times a second. Each touch is a short circuit; current surges, the tip pinches off into the pool, the arc relights, and the cycle repeats. Because the arc is out for part of each cycle, total heat is low. This makes short-circuiting good for thin sheet, wide root openings, and welding in vertical and overhead positions, since the small, cool pool does not run.

The drawback is the same low heat. On thicker material the pool may simply sit on top of cold base metal or on the previous bead without melting into it. That gives **incomplete fusion**, sometimes called "cold lap," and it is hard to see from the surface. Because of this, many structural codes handle short-circuiting GMAW more strictly than the other modes and expect the procedure to be qualified by test.

**Globular transfer.** At medium current, especially with 100% CO2 shielding, the wire tip grows a large, irregular drop, often wider than the wire itself, as Figure 2-4 shows. Gravity eventually pulls it off. The drops wobble, so globular transfer throws a lot of **spatter** and gives a rougher bead. Gravity-driven drops also limit it mostly to the flat and horizontal positions. Its benefits are cheap CO2 gas and fairly deep penetration.

**Spray transfer.** Above a certain current level (the transition current, which depends on wire size and gas), with an argon-rich gas, the metal leaves the wire as a steady stream of very fine droplets, smaller than the wire. The arc is quiet and smooth, spatter is very low, penetration is deep, and deposition is high. The cost is a large, hot, fluid pool. On carbon steel, spray is limited to the **flat position and horizontal fillet welds**; the pool would run out of a vertical or overhead joint. Spray will not happen with pure CO2.

**Pulsed spray transfer (GMAW-P).** The power source switches rapidly between a high peak current and a low background current. Each peak is set to pinch off one droplet, then the current drops back, letting the pool cool slightly. The result is the clean, spatter-free droplet transfer of spray, but at a lower average heat. That lets spray-type transfer be used out of position and on thinner material. The trade-off is a more costly, more complex power source with programs that must be set correctly.

> **Memory aid:** Short is cool and sticks to everything except thick plate. Globular is messy. Spray is hot and flat. Pulse is spray that learned to climb walls.

### Advantages and Limits

Advantages: continuous wire means few starts and stops and high welding speed; no slag to chip between passes; clean welds; easy to automate or put on a robot; welds most common metals.

Limits: wind and drafts blow the gas away, so it needs shelter outdoors; the gun is heavy and tied to the feeder; the gas nozzle needs room, so tight joints are hard to reach; short-circuiting mode risks incomplete fusion on heavy sections.

### Typical Discontinuities

- **Porosity** from lost gas coverage: drafts, too little or too much gas flow (turbulence), a spatter-clogged nozzle, leaks in the gas line, or holding the gun too far away.
- **Incomplete fusion**, especially in short-circuiting mode or when the welder lets the pool roll ahead of the arc.
- **Spatter** in globular mode or with poor settings.
- **Burn-through** on thin metal with too much heat.
- **Crater cracks** if the arc is stopped abruptly on crack-sensitive metals.

### What the Inspector Checks

Check the wire classification and diameter, the gas type and flow rate, and the transfer mode against the WPS. Check voltage and wire feed speed (or current) at the machine. Look at the contact tube and nozzle for spatter buildup. Check for wind screens outdoors. Watch for the welder running the pool too far ahead of the arc.

> **What the exam asks:** Match each transfer mode to its use: short-circuiting for thin metal and all positions but a risk of incomplete fusion; globular with CO2 and lots of spatter; spray for high deposition in flat and horizontal fillets with argon-rich gas; pulsed for spray-quality welds out of position. Know that GMAW is a CV, DCEP process.

## Flux Cored Arc Welding (FCAW)

FCAW looks almost the same as GMAW from the outside. The difference is inside the wire. Figure 2-5 shows the setup and the wire cross-section.

![Wire welding gun with a flux-filled tubular wire and slag behind the arc](../images/diagrams/ch02-fcaw.png)

*Figure 2-5. Flux cored arc welding uses a tubular wire with a metal sheath and a flux core (cross-section at upper left). The gas nozzle is needed only for the gas-shielded type. Slag forms over the weld metal behind the arc.*

### How It Works

The electrode is a **tubular wire**: a thin steel sheath folded or drawn around a core of powdered flux and metal, as the cross-section in Figure 2-5 shows. It is fed through a contact tube just like GMAW wire, on CV power. As the wire melts, the flux core does what an SMAW coating does: it adds deoxidizers and alloys, forms **slag** over the bead, and (in one type) makes its own shielding gas.

There are two kinds.

- **Self-shielded FCAW (FCAW-S).** The core makes all the shielding needed. No gas cylinder and no gas nozzle are used. Because no gas can blow away, FCAW-S works well outdoors in wind, which makes it popular for field erection of structural steel. Many self-shielded wires run on DCEN.
- **Gas-shielded FCAW (FCAW-G).** The core flux works together with an external shielding gas, usually CO2 or an argon-CO2 mix, supplied through the nozzle. The label in Figure 2-5 notes that the nozzle belongs to the gas-shielded type only. FCAW-G usually runs on DCEP, gives a smooth arc and good all-position welds in shop conditions, but like GMAW it needs shelter from drafts.

### Wire Classification

Carbon steel flux cored wires are classified under AWS A5.20 (now combined with other cored wires in AWS A5.36) with codes like **E71T-1C**:

- **E** means electrode.
- **7** is the minimum tensile strength in tens of ksi (7 means 70 ksi).
- The next digit is the position: **1** means all positions, **0** means flat and horizontal only.
- **T** means tubular (cored) wire.
- The number after the T (here **1**) is the usability group, which tells you about shielding method, polarity and use. For example, T-1 types are gas-shielded on DCEP, while T-8 and T-11 types are self-shielded on DCEN.
- A letter such as **C** (CO2) or **M** (mixed argon-CO2 gas) tells which shielding gas the wire was classified with.

### Advantages and Limits

Advantages: higher deposition rate than SMAW and often higher than GMAW; deeper penetration than short-circuiting GMAW; slag helps support the pool so many wires weld well out of position; self-shielded wire works in wind; tolerates mill scale better than solid wire.

Limits: slag must be removed between passes; more smoke and fumes than GMAW; cored wire costs more than solid wire; the wire can pick up moisture if stored poorly; equipment is less portable than SMAW.

### Typical Discontinuities

- **Slag inclusions** between passes, especially when slag is left in the corners of a groove.
- **Porosity**, including elongated **piping (wormhole) porosity**, from wet wire, lost gas coverage on FCAW-G, or wrong electrode extension on FCAW-S.
- **Incomplete fusion** from low heat or poor gun angle.
- **Hydrogen cracking** if the wire has absorbed moisture.

### What the Inspector Checks

Confirm whether the WPS calls for a self-shielded or gas-shielded wire and check that the wire classification, gas type and polarity match. Check that electrode extension (stickout) is held in the range the procedure allows; on self-shielded wires it affects the shielding as well as the heat. Check slag cleaning between passes and wire storage.

> **What the exam asks:** Know the two FCAW types and when each is chosen: self-shielded for windy field work, gas-shielded for shop work with a smoother arc. Know that FCAW makes slag and GMAW does not, and that both use CV power and a continuously fed wire.

## Gas Tungsten Arc Welding (GTAW)

GTAW is the precise, clean, slow process. The arc comes from an electrode that is not supposed to melt, and the filler metal is added separately. Figure 2-6 shows the torch.

![Torch with a tungsten electrode and a separate filler rod](../images/diagrams/ch02-gtaw.png)

*Figure 2-6. Gas tungsten arc welding. The tungsten electrode is non-consumable; it carries the arc but does not become weld metal. Shielding gas flows from the gas cup. The welder adds filler rod by hand at the leading edge of the pool.*

### How It Works

The arc runs between a pointed **tungsten electrode** and the work. Tungsten melts at a far higher temperature than any metal being welded, so the electrode is **non-consumable**. It only supplies the arc. **Shielding gas**, usually argon (sometimes helium or a mix of the two), flows out of a ceramic **gas cup** around the tungsten and protects both the hot tungsten and the pool.

If the joint needs added metal, the welder feeds a bare **filler rod** into the **leading edge of the pool** with the other hand, as Figure 2-6 shows. Dipping the rod into the pool and pulling it back out of the arc lets the welder control heat and filler separately, which no other common process allows. Thin parts and some edge joints are welded with no filler at all; this is called an **autogenous** weld.

GTAW uses a CC power source. For steel and stainless it runs on DCEN, which puts most of the heat into the work and keeps the tungsten cool. For aluminum and magnesium it runs on AC so that the electrode-positive half cycle can break up the tough oxide skin. Many machines start the arc with high frequency or a lift-start method so the tungsten does not have to be scratched on the work.

### Tungsten Electrodes

Tungsten electrodes are classified under AWS A5.12 with codes beginning "EW" (electrode, wolfram, the old name for tungsten), followed by letters for any oxide added: **EWP** is pure tungsten, **EWTh** has thorium oxide, **EWCe** has cerium oxide, **EWLa** has lanthanum oxide, and **EWZr** has zirconium oxide. The oxides help the electrode start easily and carry more current. Pure and zirconiated tungsten are traditional for AC on aluminum; thoriated, ceriated and lanthanated types are common for DCEN on steel. The electrodes are color-coded on the end, for example green for pure tungsten and red for 2% thoriated. Thoriated tungsten is slightly radioactive, so grinding dust is controlled.

Filler rods for GTAW use the same "ER" classifications as GMAW wires, such as ER70S-2 for carbon steel or ER308L for stainless.

### Why It Is Slow but Clean

The heat source and the filler are separate, and filler goes in one dab at a time, so deposition rate is low. The welder needs both hands and often a foot pedal for current control. In exchange, there is no flux and no slag, almost no spatter, and very little smoke. The welder can see the pool clearly and control it closely. That is why GTAW is the first choice for thin metal, for root passes on critical pipe, for stainless steel, aluminum, nickel alloys and reactive metals like titanium, and anywhere the weld must look clean on both sides.

Stainless and reactive metals often need a **back purge**: inert gas fed to the root side of the joint so the hot underside of the weld is also protected. Without it the root can oxidize badly, which welders call "sugaring" on stainless.

### Advantages and Limits

Advantages: highest-quality, cleanest welds; welds almost every metal; works in all positions; precise control on thin material; no slag.

Limits: slowest of the common arc processes; needs high welder skill; very sensitive to drafts and to dirt, oil and paint on the joint (there is no flux to clean the metal); not economical on thick sections.

### Typical Discontinuities

- **Tungsten inclusions**: bits of tungsten in the weld when the electrode touches the pool or the filler rod, or when the current is too high for the electrode size. On a radiograph they show as very light (dense) spots.
- **Porosity** from drafts, low gas flow, a contaminated rod or joint, or a leaking torch.
- **Incomplete fusion** and **incomplete joint penetration** from low current or fast travel.
- **Oxidized root** on stainless or reactive metals without proper purge.
- **Contamination** when the hot end of the filler rod is pulled out of the gas shield and then put back into the pool.

### What the Inspector Checks

Check tungsten type and size, gas type and flow, and back purge where required. Check filler classification and that rods are clean and kept in labeled containers. Check that the joint is clean. Watch that the welder keeps the hot end of the rod inside the gas shield.

> **What the exam asks:** Know that GTAW uses a non-consumable tungsten electrode, CC power, DCEN on steel and AC on aluminum, and that the main process-specific flaw is the tungsten inclusion. Expect "which process gives the cleanest, highest-quality weld" or "which process is best for thin stainless root passes."

## Submerged Arc Welding (SAW)

SAW is the heavy-production process. The arc burns hidden under a mound of granular flux. Figure 2-7 shows a SAW head traveling to the right.

![Wire welding under a mound of granular flux](../images/diagrams/ch02-saw.png)

*Figure 2-7. Submerged arc welding. The wire electrode passes through the contact tube into a blanket of granular flux fed from the flux feed tube. The arc is covered and not visible. Behind the arc, the fused flux forms slag over the weld metal.*

### How It Works

A **flux feed tube** (or hopper) lays a pile of loose, **granular flux** along the joint just ahead of the arc. A bare **wire electrode** is fed through the **contact tube** down into the flux. The arc burns completely under the flux, so there is no visible arc light and almost no spatter or smoke. Part of the flux melts and floats on the pool as liquid, then hardens into **slag** (labeled "fused flux" in Figure 2-7). The unmelted flux is vacuumed up and can usually be reused after screening.

SAW is almost always **mechanized or automatic**: the head rides on a tractor, a boom or a fixed beam, or the part turns under a fixed head, as with pipe and vessel shells. Semiautomatic hand-held guns exist but are less common. Large welds may use two or more wires in tandem for even higher deposition.

### Equipment

A high-amperage power source rated near 100% duty cycle (CV for most work, CC sometimes for large wires), a wire feeder and welding head, the flux system, and a travel carriage or manipulator.

### Wire and Flux Classification

SAW filler is classified as a wire-flux combination, because the same wire gives different weld metal with different fluxes. For carbon steel, AWS A5.17 uses a code like **F7A2-EM12K**:

- **F** means flux.
- **7** means the weld metal has at least 70 ksi tensile strength.
- **A** means tested in the as-welded condition (**P** would mean after postweld heat treatment).
- **2** is the impact test temperature, here −20°F, at which the weld metal met a minimum toughness.
- **EM12K** is the wire: **E** electrode, **M** medium manganese, **12** for about 0.12% carbon, **K** for a silicon-killed steel.

The point for the inspector: the wire and flux used on the job must match the combination listed on the WPS. Swapping either one can change the weld metal properties.

### Advantages and Limits

Advantages: very high deposition rate and deep penetration, so thick joints need fewer passes; no visible arc (the operator needs no dark helmet, although eye protection is still used); very little spatter or fume; smooth, uniform beads; consistent quality because the machine controls the variables.

Limits: the pool and loose flux must be supported, so SAW is limited to the **flat position** for groove welds and to **flat and horizontal** fillet welds; needs heavy fixtures and long, straight or round joints; poor for short, scattered welds or tight access; the operator cannot see the pool, so joint tracking must be set up carefully; high heat input can lower toughness in some steels.

### Typical Discontinuities

- **Solidification (centerline) cracking** when the bead is deep and narrow (a high depth-to-width ratio). The two sides freeze toward the middle and trap low-melting impurities on the center line.
- **Slag inclusions** between passes or along the groove walls.
- **Porosity** from damp or dirty flux, rust or oil on the joint.
- **Incomplete fusion** from poor wire placement relative to the joint.
- **Burn-through** on thin root sections without backing.

### What the Inspector Checks

Check that the wire and flux combination matches the WPS and that flux is dry (many fluxes are kept in heated storage) and free of debris. Check current, voltage and travel speed, which are usually easy to read on the controls. Check wire placement in the joint, bead shape, and slag removal between passes.

> **What the exam asks:** SAW questions focus on its limits and strengths: highest deposition among these processes, arc hidden under granular flux, limited to flat and horizontal positions, and prone to centerline cracking when beads are too deep and narrow.

## Oxyfuel Gas Cutting (OFC)

Thermal cutting gets parts ready for welding: plate edges, bevels, holes and copes. The inspector looks at the cut surfaces, because a poor cut edge becomes a poor weld joint. Figure 2-8 shows the oxyfuel cutting tip over a plate.

![Cutting tip over a steel plate with a kerf](../images/diagrams/ch02-ofc.png)

*Figure 2-8. Oxyfuel gas cutting. Preheat flames from the outer ports of the cutting tip heat the steel; the cutting oxygen jet from the center bore burns the hot steel; the slot left behind is the kerf, and molten oxide (dross) is blown out the bottom.*

### How It Works

OFC is a chemical process, not a melting process. It works in two steps.

1. **Preheat.** The **preheat flames**, a mix of oxygen and a fuel gas, burn at the ring of small ports around the outside of the **cutting tip**. They heat a spot of steel to its **kindling (ignition) temperature**, a bright red heat well below its melting point.
2. **Oxidation.** The operator presses the cutting lever. A stream of nearly pure oxygen, the **cutting oxygen jet**, blasts out of the center bore. Hot iron reacts quickly with pure oxygen; it actually burns, forming iron oxide and giving off more heat. The jet's force blows the liquid oxide out the bottom of the cut, leaving a narrow slot called the **kerf**. The oxide blown out (and any that sticks to the bottom edge) is **dross** or slag.

Fuel gases include acetylene (hottest flame), propane, propylene and natural gas. The fuel only drives the preheat; the cutting itself is done by oxygen.

### Why It Will Not Cut Stainless Steel or Aluminum Well

OFC only works on a metal that meets a few conditions:

- the metal must ignite (burn in oxygen) at a temperature **below its melting point**, so it burns instead of just melting;
- the oxide formed must melt at a temperature **lower than the metal itself**, so the jet can blow it out as a liquid;
- the burning must give off enough heat to keep the reaction going.

Carbon steel and low-alloy steel meet all three. **Stainless steel** does not: its chromium forms a tough chromium oxide that melts at a far higher temperature than the steel, so a skin of oxide blocks the oxygen from reaching fresh metal. **Aluminum** fails for the same reason; its oxide melts at about 3,700°F while the metal itself melts at about 1,220°F, so the metal melts and runs before it burns. **Cast iron** cuts poorly because its high carbon content gets in the way. For these metals, plasma arc cutting is the normal choice.

### Advantages and Limits

Advantages: cheap, portable equipment; needs no electricity; cuts very thick carbon steel; can bevel and pierce; easy to mount on cutting machines.

Limits: works well only on carbon and low-alloy steel; wide heat-affected zone; the hot cut edge can harden on higher-carbon or alloy steels; slower than plasma on thin plate; distortion on thin parts.

### Cut Quality and What the Inspector Checks

A good machine cut has a flat, square face with fine, nearly vertical **drag lines**, a sharp top edge, and little or no dross. Common problems:

- **Gouges and notches** from a hesitating torch or poor travel speed. Many codes limit the depth of notches on cut edges and require repair by grinding or welding.
- **Rounded or melted top edge** from too much preheat or a tip held too close.
- **Heavy dross** on the bottom edge from travel speed or oxygen pressure that is wrong.
- **Bevel angle** that does not match the drawing.
- **Hardened edges** on steels that harden easily; the procedure may call for preheating before cutting or grinding the cut edge.
- **Laminations** in the plate, which often first show up as a line on a freshly cut edge.

> **What the exam asks:** Know that OFC cuts by rapid oxidation (burning) of steel heated to kindling temperature, that the oxygen jet does the cutting while the fuel gas only preheats, and why it does not work on stainless steel or aluminum.

## Plasma Arc Cutting (PAC)

Plasma arc cutting uses electricity, not burning, to sever metal. Figure 2-9 shows the torch.

![Plasma cutting torch with a narrow arc through a plate](../images/diagrams/ch02-pac.png)

*Figure 2-9. Plasma arc cutting. Plasma gas flows around the electrode and is forced through the small orifice of the constricting nozzle. The constricted plasma arc, very hot and fast-moving, passes through the plate, leaving a kerf and blowing out dross.*

### How It Works

An arc runs from the **electrode** inside the torch to the workpiece. **Plasma gas** flows around the electrode and is forced, along with the arc, through the tiny hole in the **constricting nozzle**. Squeezing the arc through that small orifice packs its energy into a thin, intense column and heats the gas until it becomes **plasma**: gas so hot that it is ionized and conducts electricity. The **constricted plasma arc** is far hotter than any oxyfuel flame and leaves the nozzle at very high speed.

The plasma melts a narrow line of metal, and the high-velocity gas blows the melt out of the **kerf** as **dross**. Because PAC cuts by **melting**, not by oxidation, it does not care whether the metal's oxide melts easily. It cuts any metal that conducts electricity: carbon steel, stainless steel, aluminum, copper and more.

The power source is a CC type. Plasma gases include compressed air (cheap and common for general shop work), nitrogen, oxygen (for clean edges on carbon steel), and argon-hydrogen mixes (for thick stainless and aluminum).

### Advantages and Limits

Advantages: cuts stainless, aluminum and other metals that OFC cannot; very fast on thin and medium plate; narrow kerf and a smaller heat-affected zone than OFC; little distortion; easy to automate on CNC tables. Plasma torches can also be used for gouging out welds.

Limits: needs electric power and usually compressed air or bottled gas; equipment costs more than OFC; practical thickness limits are lower than oxyfuel on very thick steel; cut faces often have a slight bevel; intense ultraviolet light, noise and fume require protection.

### What the Inspector Checks

Cut-face squareness and bevel, dross on the bottom edge, the top-edge condition, and any nitrided or hardened layer on the cut face where the WPS requires it to be removed before welding. As with OFC, check notches and gouges against the governing code.

> **What the exam asks:** The classic question compares OFC and PAC: OFC burns (oxidizes) carbon steel, so it cannot cut stainless or aluminum; PAC melts the metal with a constricted plasma arc, so it cuts any conductive metal.

## Process Comparison

The table below pulls the chapter together. Read across a row to see a process in one line, or down a column to compare processes on one feature.

| Feature | SMAW | GMAW | FCAW | GTAW | SAW |
|---|---|---|---|---|---|
| Electrode | Covered stick, consumable | Solid wire, consumable | Tubular wire with flux core | Tungsten, non-consumable | Bare wire, consumable |
| Shielding | Gas and slag from coating | External gas | Core flux (S) or core flux plus gas (G) | External inert gas | Granular flux |
| Slag | Yes | No | Yes | No | Yes |
| Power source | CC | CV | CV | CC | Usually CV |
| Usual current | AC, DCEP or DCEN | DCEP | DCEP (G), often DCEN (S) | DCEN (steel), AC (aluminum) | DC or AC |
| Filler added by | Electrode melting | Wire feeder | Wire feeder | Hand-fed rod (or none) | Wire feeder |
| Positions | All | All (short-circuit, pulse); flat and horizontal (spray, globular) | All, depending on wire | All | Flat; horizontal fillet |
| Deposition rate | Low | Medium to high | High | Lowest | Highest |
| Wind tolerance | Good | Poor | Good (S); poor (G) | Very poor | Good (arc is covered) |
| Signature flaws | Slag inclusions, starting porosity, hydrogen cracking, arc strikes | Porosity from lost gas, incomplete fusion (short-circuit) | Slag inclusions, wormhole porosity | Tungsten inclusions, contamination | Centerline cracking, slag inclusions |

And the two cutting processes:

| Feature | OFC | PAC |
|---|---|---|
| Cuts by | Rapid oxidation (burning) | Melting with a constricted arc |
| Metals | Carbon and low-alloy steel | Any electrically conductive metal |
| Heat-affected zone | Wider | Narrower |
| Needs electricity | No | Yes |
| Typical edge problems | Gouges, notches, dross, melted top edge, hardened edge | Dross, slight bevel on the cut face |

> **What the exam asks:** Comparison questions are common. "Which process has the highest deposition?" (SAW). "Which uses a non-consumable electrode?" (GTAW). "Which process produces no slag?" (GMAW and GTAW). "Which can weld outdoors in wind without a gas bottle?" (SMAW and self-shielded FCAW).

## Practice Questions

**2-1.** What do the AWS letters GTAW stand for?

A. Gas tungsten arc welding
B. Gas tubular arc welding
C. Gas-shielded transfer arc welding
D. General tungsten alloy welding

**2-2.** A welder says he is going to "stick weld" a repair. Which AWS process designation is correct?

A. GMAW
B. FCAW
C. SMAW
D. SAW

![Figure for Question 2-3](../images/diagrams/ch02-smaw.png)

*Figure for Question 2-3.*

**2-3.** Which welding process is shown?

A. Flux cored arc welding
B. Submerged arc welding
C. Gas tungsten arc welding
D. Shielded metal arc welding

**2-4.** In the welding circuit, the cable that returns current from the workpiece to the power source is the:

A. electrode lead
B. work lead
C. safety ground
D. contact tube

**2-5.** Why is a constant current power source used for SMAW?

A. It holds the voltage steady so the arc length never changes.
B. It lets the wire burn back automatically when it gets too close to the pool.
C. It keeps the amperage nearly steady even though the welder's hand changes the arc length.
D. It is the only kind of machine that can supply AC.

**2-6.** Which pair of processes normally uses a constant voltage power source?

A. GMAW and FCAW
B. SMAW and GTAW
C. GTAW and PAC
D. SMAW and FCAW

**2-7.** DCEP is also known as:

A. straight polarity
B. reverse polarity
C. alternating polarity
D. balanced polarity

**2-8.** In GTAW of carbon steel, why is DCEN used?

A. It gives the most cleaning action on the surface oxide.
B. It puts most of the heat on the tungsten so the arc starts easily.
C. It prevents arc blow at the ends of the joint.
D. It puts most of the heat into the work and keeps the tungsten cool.

**2-9.** A GTAW welder must join aluminum. Which current type is normally used?

A. AC
B. DCEN
C. DCEP
D. Pulsed DCEN only

**2-10.** A machine is rated at 250 amps with a 40% duty cycle. At 250 amps, how long can it weld in each 10-minute period?

A. 2.5 minutes
B. 6 minutes
C. 4 minutes
D. 10 minutes

**2-11.** If travel speed is cut in half while volts and amps stay the same, heat input will:

A. stay the same
B. drop by half
C. depend only on the polarity
D. double

**2-12.** In the electrode classification E7018, what does the "70" mean?

A. The electrode diameter in thousandths of an inch
B. A minimum weld metal tensile strength of 70,000 psi
C. The maximum current in tens of amps
D. A minimum yield strength of 70,000 psi

**2-13.** In E7018, the digit "1" in the third place indicates the electrode:

A. can be used in all positions
B. is limited to the flat position
C. contains 1% nickel
D. must be run on DCEN

**2-14.** Why are E7018 electrodes kept in a heated oven after the can is opened?

A. To keep the slag from sticking to the weld
B. To soften the coating so it strikes more easily
C. To keep the coating from absorbing moisture that adds hydrogen to the weld
D. To raise the deposition rate

![Figure for Question 2-15](../images/diagrams/ch02-smaw.png)

*Figure for Question 2-15.*

**2-15.** In the figure, which part supplies both the gas shield and the slag?

A. Core wire
B. Flux coating
C. Molten weld pool
D. Base metal

**2-16.** Which discontinuity is MOST closely linked to wet low-hydrogen SMAW electrodes?

A. Hydrogen cracking
B. Tungsten inclusion
C. Spatter
D. Undercut

**2-17.** Which is NOT an advantage of SMAW?

A. Simple, portable equipment
B. Can weld in all positions
C. Tolerates wind better than gas-shielded processes
D. High deposition rate with few starts and stops

![Figure for Question 2-18](../images/diagrams/ch02-gmaw.png)

*Figure for Question 2-18.*

**2-18.** Which welding process is shown?

A. Gas metal arc welding
B. Self-shielded flux cored arc welding
C. Shielded metal arc welding
D. Submerged arc welding

![Figure for Question 2-19](../images/diagrams/ch02-gmaw.png)

*Figure for Question 2-19.*

**2-19.** What is the main job of the part labeled "Contact tube"?

A. To direct the shielding gas around the arc
B. To cool the weld pool
C. To transfer welding current into the wire electrode
D. To straighten the wire as it leaves the spool

**2-20.** In the wire classification ER70S-6, the letter "S" means:

A. stainless steel
B. solid wire
C. self-shielded
D. short-circuiting transfer

**2-21.** Which GMAW transfer mode has the wire touch the weld pool many times each second?

A. Spray
B. Globular
C. Pulsed spray
D. Short-circuiting

**2-22.** Short-circuiting GMAW on thick plate is MOST likely to cause which discontinuity?

A. Incomplete fusion
B. Tungsten inclusion
C. Centerline cracking
D. Excessive penetration

**2-23.** Which transfer mode produces large drops, often bigger than the wire, and a lot of spatter, especially with 100% CO2 shielding?

A. Spray
B. Globular
C. Short-circuiting
D. Pulsed spray

**2-24.** Spray transfer on carbon steel is generally limited to which positions?

A. Vertical and overhead only
B. All positions
C. Flat, plus horizontal fillet welds
D. Overhead only

**2-25.** What is the main benefit of pulsed spray transfer compared with ordinary spray transfer?

A. It works with pure CO2 shielding.
B. It needs no shielding gas.
C. It gives the deepest penetration of all modes.
D. It allows spray-type transfer at a lower average heat, so it can be used out of position.

**2-26.** A GMAW weld made outdoors on a breezy day shows heavy porosity. What is the MOST likely cause?

A. Wind blowing away the shielding gas
B. Too much slag on the previous pass
C. Using DCEP instead of DCEN
D. Wire feed speed set to spray transfer

![Figure for Question 2-27](../images/diagrams/ch02-fcaw.png)

*Figure for Question 2-27.*

**2-27.** Which welding process is shown?

A. Gas metal arc welding
B. Gas tungsten arc welding
C. Flux cored arc welding
D. Shielded metal arc welding

![Figure for Question 2-28](../images/diagrams/ch02-fcaw.png)

*Figure for Question 2-28.*

**2-28.** If this process were run with the gas nozzle and gas supply removed, which type would it have to be?

A. Gas-shielded, using CO2 from the core
B. Self-shielded, with all shielding made by the core
C. Submerged, with flux added by hand
D. Short-circuiting GMAW

**2-29.** Why is self-shielded FCAW often chosen for field erection of structural steel?

A. It produces no slag.
B. It has the lowest deposition rate.
C. It needs no shielding gas cylinder and tolerates wind.
D. It uses a non-consumable electrode.

**2-30.** In the classification E71T-1C, the "T" indicates:

A. tubular (cored) wire
B. tungsten electrode
C. tensile strength of 100 ksi
D. tested after heat treatment

**2-31.** Which statement BEST compares GMAW and FCAW?

A. GMAW uses CC power; FCAW uses CV power.
B. FCAW forms slag on the weld; GMAW does not.
C. GMAW uses a tubular wire; FCAW uses a solid wire.
D. FCAW cannot weld out of position; GMAW can.

![Figure for Question 2-32](../images/diagrams/ch02-gtaw.png)

*Figure for Question 2-32.*

**2-32.** The process shown is BEST suited to which job?

A. Long, heavy fillet welds on thick plate in the flat position
B. Cutting stainless steel plate
C. High-deposition fill passes on a thick structural column splice
D. A clean, controlled root pass on thin stainless steel pipe

**2-33.** In GTAW, the tungsten electrode:

A. carries the arc but is not meant to melt into the weld
B. melts and becomes filler metal
C. supplies the flux that forms slag
D. is fed continuously by a wire feeder

**2-34.** Which discontinuity is MOST specific to GTAW?

A. Slag inclusion
B. Centerline cracking from a deep, narrow bead
C. Tungsten inclusion
D. Starting porosity from a long arc on a low-hydrogen electrode

**2-35.** What is a GTAW weld made with no filler metal called?

A. Fused flux
B. Short-circuited
C. Submerged
D. Autogenous

**2-36.** When welding stainless steel pipe with GTAW, why is a back purge used?

A. To add filler metal to the root
B. To cool the tungsten
C. To remove slag from the root
D. To protect the hot root side from oxidation

**2-37.** Which is the MAIN reason GTAW is slower than the other common arc processes?

A. It can only be used in the flat position.
B. The filler is added separately, by hand, a little at a time.
C. It requires slag removal after every pass.
D. Its arc is hidden under flux.

![Figure for Question 2-38](../images/diagrams/ch02-saw.png)

*Figure for Question 2-38.*

**2-38.** Which welding process is shown?

A. Flux cored arc welding
B. Submerged arc welding
C. Shielded metal arc welding
D. Oxyfuel gas welding

![Figure for Question 2-39](../images/diagrams/ch02-saw.png)

*Figure for Question 2-39.*

**2-39.** The process shown is normally limited to which positions?

A. Vertical and overhead
B. Overhead only
C. All positions
D. Flat, plus horizontal fillet welds

**2-40.** Which process generally has the HIGHEST deposition rate?

A. SAW
B. GTAW
C. SMAW
D. Short-circuiting GMAW

**2-41.** A SAW weld with a very deep, narrow bead cracks straight down its center line. This is called:

A. hydrogen cracking
B. lamellar tearing
C. solidification (centerline) cracking
D. crater cracking

**2-42.** In the SAW classification F7A2-EM12K, which part identifies the wire electrode?

A. F7
B. EM12K
C. A2
D. F7A2

![Figure for Question 2-43](../images/diagrams/ch02-ofc.png)

*Figure for Question 2-43.*

**2-43.** The cutting process shown works well on which base metal?

A. Aluminum
B. Austenitic stainless steel
C. Carbon steel
D. Copper

**2-44.** In oxyfuel cutting, what actually severs the steel?

A. The fuel gas burning in the kerf
B. The preheat flames melting the metal
C. An electric arc between the tip and the plate
D. Rapid oxidation of the hot steel by the cutting oxygen jet

**2-45.** Why can oxyfuel cutting NOT cut stainless steel well?

A. Chromium oxide forms with a melting point higher than the steel, blocking the cut.
B. Stainless steel does not conduct electricity.
C. Stainless steel melts at a much higher temperature than carbon steel.
D. Stainless steel is too hard for the oxygen jet.

**2-46.** In oxyfuel cutting, the slot left by the cut is called the:

A. groove
B. kerf
C. drag line
D. root opening

![Figure for Question 2-47](../images/diagrams/ch02-pac.png)

*Figure for Question 2-47.*

**2-47.** Why can the process shown cut stainless steel and aluminum when oxyfuel cutting cannot?

A. It uses a hotter fuel gas than acetylene.
B. It cuts by melting the metal with a constricted arc, not by oxidation.
C. It burns the metal with pure oxygen.
D. It works without any electric power.

**2-48.** What makes the plasma arc so hot and concentrated?

A. Mixing acetylene with the plasma gas
B. Using a tungsten filler rod
C. Forcing the arc and gas through the small orifice of the constricting nozzle
D. Covering the arc with granular flux

**2-49.** An inspector checking the WPS for an SAW joint finds that a different flux has been loaded into the hopper than the one listed. What is the BEST action?

A. Stop and resolve it, because the wire-flux combination controls weld metal properties.
B. Accept it, because flux only affects appearance.
C. Accept it if the wire is the correct type.
D. Have the welder raise the current to make up for the difference.

**2-50.** Which processes produce NO slag on the finished weld?

A. SMAW and SAW
B. FCAW and SMAW
C. SAW and FCAW
D. GMAW and GTAW
