<!-- drafting-notes
Ch 3: Welding processes for CWI Part A. All original, plain-English teaching — NO AWS/AWS A3.0
or filler-spec text reproduced. Processes named by AWS letter designation (SMAW, GMAW, GTAW,
FCAW, SAW) and by common nickname only; these are widely published process names, not copyrighted
text. Concepts (arc, shielding, transfer modes, polarity) taught in author's own words.
Numeric/technical values that are commonly cited but I am not 100% certain of (transfer-mode
voltage/current ranges, exact gas mixes, electrode classification digit meanings, oxyfuel flame
temperatures) carry [VERIFY] tags rather than stated as hard fact — better to teach the concept.
Format mirrors Ch 1 exactly: 4-beat teaching, drill block, answer key. 30 drill Qs, varied keys.
Comment stripped at build.
-->

\newpage

# Chapter 3 · Welding Processes

Every weld on the exam was made by some **process** — a specific way of melting
metal and joining it. Part A expects you to know the common arc-welding processes
by their letter names, recognize how each one shields the molten metal, and match
each to its strengths and weaknesses. You will not be asked to weld. You will be
asked to *recognize, compare, and reason* about processes — which is exactly what
an inspector does. This chapter teaches the five processes the exam leans on
hardest, the variables that control any arc weld, and the basics of cutting.

## 3.1 The arc, the pool, and shielding — the idea behind every process

**what it is.** Arc welding uses an electric **arc** — a sustained spark jumping a
small gap — to create intense, concentrated heat. That heat melts the base metal
and usually a **filler** into a small **molten pool** (the weld pool or puddle).
As the arc moves on, the pool freezes behind it into solid weld metal.

**why it matters.** Molten steel loves to grab oxygen and nitrogen from the air,
and that contamination ruins the weld — it causes porosity and brittleness. So
**every** arc process must somehow keep air away from the hot metal until it cools.
The method it uses to do that is called **shielding**, and shielding is the single
biggest idea that separates one process from another.

**on the test.** Expect questions framed as "which process shields the weld with
___?" The two shielding families are: a **flux** (a mineral coating or core that
melts and forms a protective gas plus a slag blanket) and a **shielding gas**
(bottled gas blown over the pool). Some processes use one, some the other, and a
couple use both.

**memory hook.** **No shield, no weld — air is the enemy of the pool.**

## 3.2 SMAW — Shielded Metal Arc Welding (stick)

**what it is.** SMAW, nicknamed **stick** welding, strikes an arc between a
consumable, flux-**coated** electrode (the "stick") and the workpiece. The metal
core melts to add filler; the coating melts to release a shielding gas and to lay
a layer of **slag** over the cooling weld. After each pass the welder chips off
the slag.

**why it matters.** SMAW is simple, cheap, and portable. It needs no external gas
bottle, so it works **outdoors and in wind** where gas-shielded processes struggle.
That makes it the classic field, repair, and structural process — and a frequent
exam reference point.

**on the test.** Remember the trade-offs: stick is versatile and wind-tolerant but
**slow**, with a low deposition rate, frequent stops to change electrodes, and
**slag that must be cleaned** between passes. Its filler is the flux-covered
electrode. SMAW electrodes carry a standardized classification code in which the
leading letter and digits encode properties such as the deposited metal's strength,
while later digits cover usability traits like welding position and coating type —
the exact meaning of each digit is set by the governing filler-metal specification.

**memory hook.** **Stick = coated rod + chip the slag.**

## 3.3 GMAW — Gas Metal Arc Welding (MIG)

**what it is.** GMAW, commonly called **MIG**, feeds a bare, solid wire
continuously through a gun while an external **shielding gas** flows out around it
to protect the pool. There is no flux and **no slag** to chip — the gas does all
the shielding.

**why it matters.** Because the wire feeds continuously, GMAW is **fast** and has
a high deposition rate, which makes it a workhorse for production and shop work.
But it depends on that gas curtain, so a breeze can blow the shield away — GMAW is
mostly an **indoor, draft-free** process.

**on the test.** Know that the shielding gas is **inert or mostly inert** — argon,
helium, or a CO2/argon blend are common. Pure-inert gas is the "true MIG" idea;
adding CO2 makes it technically a reactive-gas mix but it is still called MIG in
the shop.
The most tested part of GMAW is its **metal transfer modes** — how the molten wire
crosses the arc to the pool — covered next.

**memory hook.** **MIG = continuous bare wire + gas, no slag.**

## 3.4 GMAW transfer modes — short-circuit, globular, spray

**what it is.** "Transfer mode" describes the physical way droplets of melted wire
move from the electrode tip into the weld pool. The mode you get depends mainly on
the **current, voltage, and gas** you set. Three classic modes appear on the exam.

- **Short-circuiting transfer (short-arc).** The wire repeatedly touches the pool,
  shorts out, and the melted tip pinches off — many tiny "dabs" per second. It runs
  at **low** heat, so it is good for **thin metal and out-of-position** welding,
  but it can cause **incomplete fusion** if the heat is too low for the joint.
- **Globular transfer.** Large, irregular drops form and fall across the arc more
  or less by gravity. It runs at a **medium** setting, tends to be **spattery**,
  and is generally the least controllable, least desirable mode.
- **Spray transfer.** Above a certain current/voltage threshold (often with an
  argon-rich gas), the metal crosses as a fine, fast **spray** of tiny droplets.
  It gives a smooth, **high-deposition** weld with little spatter — but the high
  heat makes it a **flat / horizontal, thicker-metal** mode, not for thin or
  overhead work.

**why it matters.** The mode controls how much heat goes in, which controls
distortion, fusion, and what positions you can weld. An inspector who knows the
modes can reason about why a thin part warped or why a joint shows cold-lap.

**on the test.** Match mode to use: **short-circuit = thin / all-position / low
heat**, **spray = thick / flat / high heat / clean**, **globular = in-between and
spattery**. Spray transfer generally needs an **argon-rich** shielding gas and a
current above a transition point.

**memory hook.** **Short for thin, spray for thick, globular spits.**

## 3.5 GTAW — Gas Tungsten Arc Welding (TIG)

**what it is.** GTAW, called **TIG**, strikes the arc from a **non-consumable
tungsten** electrode. The tungsten does **not** melt into the weld — it only
carries the arc. Filler, when needed, is added **separately** by hand from a bare
rod. An inert shielding gas (usually **argon**) protects everything.

**why it matters.** TIG gives the welder the most precise control of heat and
filler, producing the **highest-quality, cleanest** welds — no slag, no spatter.
It is the go-to for thin material, exotic metals (stainless, aluminum, titanium),
and root passes on pipe where quality is critical.

**on the test.** The trade-off is **speed**: TIG is **slow** and demands high
skill. Remember the defining feature — the electrode is **non-consumable
tungsten**, and filler is a *separate* rod, unlike MIG where the wire is both
electrode and filler. The shielding gas is inert (argon, sometimes helium).

**memory hook.** **TIG = tungsten stays, you hand-feed the filler.**

## 3.6 FCAW — Flux-Cored Arc Welding (self-shielded vs gas-shielded)

**what it is.** FCAW looks like MIG — a continuously fed wire through a gun — but
the wire is a **hollow tube filled with flux** instead of solid metal. As it
melts, the inner flux shields the pool and forms a **slag** (like stick, but
automatic and continuous). It comes in two flavors.

- **Self-shielded FCAW (FCAW-S).** The flux core does **all** the shielding by
  itself — **no external gas bottle needed**. That makes it portable and
  **wind-tolerant**, a favorite for field and structural work.
- **Gas-shielded FCAW (FCAW-G).** The flux core *plus* an external shielding gas
  work together. It needs a gas bottle and is therefore better **indoors**, but
  often gives a smoother, higher-quality bead.

**why it matters.** FCAW marries stick's wind tolerance and high deposition with
MIG's continuous feed — high productivity in tough field conditions. The
self-shielded version, in particular, is prized for outdoor structural steel.

**on the test.** Key contrasts: FCAW has a **flux core and makes slag** (unlike
solid-wire GMAW, which makes none). **Self-shielded = no gas, wind-OK;
gas-shielded = needs gas, indoor.** Both deposit fast.

**memory hook.** **Flux-cored = tube of flux; self-shielded brings its own.**

## 3.7 SAW — Submerged Arc Welding

**what it is.** In SAW the arc and pool are **buried under a blanket of granular
flux** poured ahead of a continuously fed bare wire. You literally cannot see the
arc — it is *submerged*. The flux melts to shield and form slag; unmelted flux is
recovered and reused.

**why it matters.** Because the arc is fully covered, SAW puts **enormous heat and
filler** into the joint with very high deposition and deep penetration, and it is
nearly always **mechanized/automatic**. That makes it ideal for **long, straight,
thick welds in the flat position** — think large plate, beams, and pipe seams in a
shop.

**on the test.** Remember the limits: SAW is **flat (or horizontal) position
only**, essentially a shop process, not for thin material or field positions
because the flux blanket and high heat demand a controlled, level setup. Its
defining trait is the **hidden arc under granular flux**.

**memory hook.** **SAW = arc buried in flux, flat and fast.**

## 3.8 Current and polarity — DCEN, DCEP, and AC

**what it is.** Most arc welding runs on **direct current (DC)**, where electrons
flow one direction, and **polarity** says which way. Two terms matter:

- **DCEN — Direct Current Electrode Negative** (older name: straight polarity).
  The electrode is negative; **more heat goes into the base metal**, giving deeper
  penetration into the work and faster melt-off of the base.
- **DCEP — Direct Current Electrode Positive** (older name: reverse polarity). The
  electrode is positive; **more heat concentrates at the electrode**. In many
  processes DCEP also helps clean the oxide off the work (important on aluminum).

**Alternating current (AC)** switches direction many times per second, splitting
the heat and giving a cleaning action each half-cycle — useful for aluminum on TIG.

**why it matters.** Polarity changes where the heat lands, which changes
penetration, electrode behavior, and even oxide cleaning. A wrong polarity makes a
bad weld — so it is a real procedure variable an inspector may check on a WPS.

**on the test.** Lock the direction of heat: **DCEN → more heat in the work (deep
into base)**; **DCEP → more heat on the electrode** (and oxide cleaning). Watch for
the old names: **EN = straight, EP = reverse.**

**memory hook.** **EN heats the workpiece, EP heats the electrode.**

## 3.9 The other process variables — voltage, current, travel speed

**what it is.** Beyond polarity, three settings control any arc weld and show up as
**essential variables** on procedures:

- **Amperage (current).** Roughly controls **heat and penetration** and, with
  wire processes, the **wire feed/deposition** rate. More amps, more heat, deeper
  fusion — up to a point.
- **Voltage (arc voltage).** Roughly controls the **arc length and bead width/
  shape**. Too high and the arc grows long, the bead flattens and widens, and you
  invite spatter and porosity.
- **Travel speed.** How fast the arc moves along the joint. **Too slow** piles up
  metal and overheats; **too fast** gives a thin, undercut, poorly fused bead.

**why it matters.** These three, plus polarity and heat input, decide whether the
weld fuses properly without distortion. Inspectors verify them against the WPS and
watch for the defects that wrong settings cause.

**on the test.** Associate each variable with what it mainly affects:
**amperage → penetration/heat, voltage → bead width/arc length, travel speed →
bead size and fusion.** A combined idea, **heat input**, rises with amps and volts
and falls with faster travel.

**memory hook.** **Amps dig in, volts spread out, travel sets the bead.**

## 3.10 Oxyfuel and plasma cutting — the basics

**what it is.** Not all of the chapter is welding — Part A also touches **thermal
cutting**, where heat severs metal instead of joining it.

- **Oxyfuel cutting (OFC).** A fuel gas (commonly **acetylene**) burns with oxygen
  to **preheat** the steel, then a separate jet of pure oxygen **oxidizes (burns)
  and blows away** the metal. It works because steel will rapidly oxidize once hot
  enough — so OFC cuts **carbon and low-alloy steels** well but struggles on
  metals that don't oxidize that way, like **aluminum and stainless steel**.
- **Plasma arc cutting (PAC).** A high-velocity jet of **ionized gas (plasma)** at
  very high temperature **melts and blasts** the metal out of the cut. Because it
  melts rather than oxidizes, plasma cuts **almost any conductive metal**,
  including aluminum and stainless, and is fast on thinner material.

**why it matters.** Cutting prepares joints (bevels, edges) and can leave a
**heat-affected zone or hard, oxidized edge** that affects the weld that follows —
so the inspector cares about cut quality. The metal-compatibility difference is a
favorite exam point.

**on the test.** Memorize the split: **oxyfuel = burns/oxidizes steel** (great on
carbon steel, poor on aluminum/stainless); **plasma = melts** (works on aluminum,
stainless, and most conductive metals). Acetylene is the classic oxyfuel gas.

**memory hook.** **Oxyfuel burns steel, plasma melts anything that conducts.**

## 3.11 Putting the processes side by side

**what it is.** The exam loves comparison. Here is the working summary an inspector
keeps in mind:

- **SMAW (stick)** — coated electrode, makes slag, no gas, portable, wind-OK,
  slow. Field/repair.
- **GMAW (MIG)** — bare solid wire + gas, no slag, fast, indoor. Production.
- **GTAW (TIG)** — non-consumable tungsten + separate filler + inert gas, cleanest,
  slow, high skill. Precision/thin/exotic.
- **FCAW** — flux-cored wire, makes slag, fast; **self-shielded** needs no gas
  (wind-OK), **gas-shielded** needs gas (indoor). Structural/field.
- **SAW** — bare wire under granular flux, hidden arc, very high deposition, flat
  only, mechanized. Thick shop welds.

**why it matters.** Half of process questions are really "which one fits this
situation?" Knowing the shield, the slag, the speed, and the position for each
process answers most of them.

**on the test.** Sort by three questions: **Does it use gas, flux, or both? Does it
make slag? Can it weld outdoors / out of position?** Those three filters separate
the five processes cleanly.

**memory hook.** **Shield it, slag it, position it — that's how processes differ.**

\newpage

## Chapter 3 Drill

**Q1.** What is the main job of "shielding" in any arc-welding process?
A. To increase the electrode feed speed
B. To cool the base metal faster
C. To keep oxygen and nitrogen in the air away from the molten weld pool
D. To raise the arc voltage automatically

**Q2.** SMAW is commonly known by which nickname?
A. MIG
B. TIG
C. Stick
D. Sub-arc

**Q3.** What protects the weld pool in SMAW?
A. An external bottle of inert gas only
B. A granular flux poured over the joint
C. The melting flux coating on the electrode, which makes gas and slag
D. Nothing; SMAW needs no shielding

**Q4.** Which process feeds a continuous bare solid wire and shields with an external gas, leaving no slag?
A. SMAW
B. GTAW
C. SAW
D. GMAW

**Q5.** A key reason SMAW is favored for field and outdoor work is that it:
A. Welds fastest of all processes
B. Leaves no slag to clean
C. Uses a non-consumable electrode
D. Needs no external shielding-gas bottle and tolerates wind

**Q6.** In GTAW (TIG), the tungsten electrode is:
A. Non-consumable; it carries the arc but does not melt into the weld
B. Consumed and becomes the filler metal
C. Coated in flux
D. Fed continuously through a gun

**Q7.** Which GMAW transfer mode runs at the lowest heat and suits thin metal and out-of-position welding?
A. Spray transfer
B. Short-circuiting transfer
C. Globular transfer
D. Submerged transfer

**Q8.** Spray transfer in GMAW is best described as:
A. A low-heat mode for thin sheet and overhead work
B. The spattery, least-controllable mode
C. A mode that produces heavy slag
D. A high-heat mode giving a fine droplet spray, used flat on thicker metal

**Q9.** Which transfer mode is generally the most spattery and least desirable?
A. Globular
B. Spray
C. Short-circuiting
D. Pulsed

**Q10.** In GTAW, how is filler metal usually added?
A. It is the melting tungsten electrode
B. From a separate bare rod fed in by hand
C. From a flux coating
D. No filler is ever used

**Q11.** FCAW differs from solid-wire GMAW mainly because FCAW wire:
A. Is a hollow tube filled with flux, so it produces slag
B. Is a solid bar with no core
C. Is a non-consumable tungsten
D. Cannot be fed continuously

**Q12.** Self-shielded FCAW (FCAW-S) is valued for field work because it:
A. Produces no slag
B. Uses a tungsten electrode
C. Only welds in the flat position
D. Requires no external shielding gas and tolerates wind

**Q13.** What is "submerged" in Submerged Arc Welding (SAW)?
A. The welder's hands
B. The workpiece, placed underwater
C. The arc, hidden beneath a blanket of granular flux
D. The shielding-gas nozzle

**Q14.** A defining limitation of SAW is that it is generally restricted to:
A. The flat (or horizontal) position and mechanized setups
B. Overhead welding only
C. Thin sheet metal only
D. Field repair in high wind

**Q15.** In DCEN (electrode negative, "straight polarity"), the greater share of heat goes to:
A. The electrode
B. The base metal / workpiece
C. The shielding gas
D. The slag

**Q16.** "Reverse polarity" is another name for:
A. DCEN
B. AC
C. DCEP
D. High-frequency start

**Q17.** Which process produces the cleanest, highest-quality welds but is slow and demands high skill?
A. SMAW
B. SAW
C. FCAW-S
D. GTAW

**Q18.** Which two processes normally leave a slag that must be removed?
A. SMAW and SAW
B. GMAW and GTAW
C. GTAW and GMAW
D. Plasma cutting and GMAW

**Q19.** Increasing welding amperage generally increases:
A. Heat input and penetration
B. Bead width only, with no heat change
C. Travel speed automatically
D. Arc length only

**Q20.** Arc voltage in an arc weld mainly affects:
A. Penetration depth into the base
B. Arc length and bead width/shape
C. The polarity
D. The shielding-gas flow rate

**Q21.** If travel speed is too fast, the likely result is:
A. A wide, overheated bead
B. A thin bead with undercut and poor fusion
C. Deeper penetration with no downside
D. More slag formation

**Q22.** Oxyfuel cutting severs steel primarily by:
A. Preheating, then oxidizing (burning) the steel and blowing it away with oxygen
B. Melting it with an ionized-gas jet
C. Grinding it mechanically
D. Vaporizing it with a laser

**Q23.** Why does oxyfuel cutting work poorly on aluminum and stainless steel?
A. Those metals conduct no electricity
B. They melt at too low a temperature
C. They cannot be preheated
D. Those metals do not oxidize readily the way carbon steel does

**Q24.** Plasma arc cutting removes metal by:
A. Oxidizing it like oxyfuel
B. Melting it with a high-temperature ionized-gas jet and blowing it out
C. Chemically dissolving it
D. Freezing and cracking it

**Q25.** A practical advantage of plasma cutting over oxyfuel is that plasma:
A. Cuts almost any conductive metal, including aluminum and stainless
B. Needs no electricity
C. Produces no heat-affected edge
D. Only works on carbon steel

**Q26.** In GMAW, the wire serves as:
A. The electrode only, with filler added separately
B. The shielding source only
C. A non-consumable arc carrier
D. Both the electrode and the filler metal

**Q27.** Which process is the classic high-deposition workhorse for production indoor shop work using continuous bare wire and gas?
A. SMAW
B. GMAW
C. GTAW
D. SAW

**Q28.** Compared with GMAW, GTAW is generally:
A. Faster but lower quality
B. Identical in speed and quality
C. Slower but capable of higher-quality, cleaner welds
D. Unable to weld thin metal

**Q29.** Which combination correctly pairs a process with its shielding?
A. GTAW — granular flux blanket
B. SAW — inert gas from a bottle
C. SMAW — flux coating on the electrode
D. GMAW — flux core inside the wire

**Q30.** "Heat input" in arc welding generally rises when you:
A. Decrease amps and speed up travel
B. Increase amps and volts and slow the travel speed
C. Switch from DC to AC
D. Add more shielding gas

\newpage

### Chapter 3 — Answer Key

**Q1: C** — Shielding keeps atmospheric oxygen and nitrogen off the molten pool, preventing porosity and brittleness.
**Q2: C** — SMAW (Shielded Metal Arc Welding) is universally nicknamed "stick."
**Q3: C** — In SMAW the electrode's flux coating melts to release shielding gas and form a protective slag.
**Q4: D** — GMAW (MIG) feeds bare solid wire with external shielding gas and leaves no slag.
**Q5: D** — Stick carries its shielding in the electrode coating, so it needs no gas bottle and works in wind.
**Q6: A** — TIG's tungsten is non-consumable; it carries the arc but does not melt into the weld.
**Q7: B** — Short-circuiting transfer is the low-heat mode suited to thin and out-of-position welding.
**Q8: D** — Spray transfer crosses as a fine droplet spray at high heat, used flat on thicker material.
**Q9: A** — Globular transfer throws large irregular drops and is the most spattery, least controllable mode.
**Q10: B** — In TIG, filler is a separate bare rod added by hand, not the electrode.
**Q11: A** — FCAW uses a hollow flux-filled wire, so unlike solid-wire GMAW it produces slag.
**Q12: D** — Self-shielded FCAW carries its shielding in the flux core, so it needs no gas and tolerates wind.
**Q13: C** — In SAW the arc is submerged beneath a blanket of granular flux.
**Q14: A** — SAW's flux blanket and high heat limit it to the flat/horizontal position and mechanized setups.
**Q15: B** — DCEN (straight polarity) puts more heat into the base metal.
**Q16: C** — DCEP (electrode positive) is the older "reverse polarity."
**Q17: D** — GTAW gives the cleanest, highest-quality welds but is slow and skill-intensive.
**Q18: A** — SMAW and SAW both use flux that forms a slag needing removal; GMAW and GTAW make none.
**Q19: A** — More amperage means more heat input and deeper penetration.
**Q20: B** — Arc voltage chiefly governs arc length and bead width/shape.
**Q21: B** — Excessive travel speed gives a thin, undercut, poorly fused bead.
**Q22: A** — Oxyfuel preheats, then a pure-oxygen jet oxidizes the steel and blows it out of the cut.
**Q23: D** — Aluminum and stainless do not oxidize readily like carbon steel, so oxyfuel cutting struggles on them.
**Q24: B** — Plasma cutting melts metal with a high-temperature ionized-gas jet and blows it away.
**Q25: A** — Because it melts rather than oxidizes, plasma cuts almost any conductive metal, including aluminum and stainless.
**Q26: D** — In GMAW the continuously fed wire is both the electrode and the filler metal.
**Q27: B** — GMAW is the high-deposition indoor production workhorse using continuous bare wire and gas.
**Q28: C** — GTAW is slower than GMAW but produces higher-quality, cleaner welds.
**Q29: C** — SMAW is correctly paired with its flux-coated electrode as the shielding source.
**Q30: B** — Heat input rises with higher amps and volts and lower travel speed.

\newpage
