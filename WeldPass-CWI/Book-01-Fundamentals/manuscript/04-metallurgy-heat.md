<!-- drafting-notes
Ch 4: Welding metallurgy & heat effects. All original, plain-English teaching — NO AWS/ASME/API
text, tables, or figures reproduced. Concepts only (microstructure, HAZ, preheat/interpass, PWHT,
residual stress/distortion, cracking mechanisms, carbon equivalent, cooling rate/hardness).
Standards named by purpose only (D1.1 governs structural steel welding; A3.0 defines terms).
[VERIFY] tags on every specific number — carbon-equivalent formula coefficients, the ~0.40–0.45 CE
guidance threshold, the common 250–300°F preheat example, the ~1100–1250°F PWHT range for carbon
steel, the 400°F hydrogen-bake idea, the ~0.30% carbon weldability rule of thumb — these are
widely published rules of thumb but vary by code/grade/thickness; tag until SME/official-source
pass clears them. Format mirrors Chapter 1 exactly: 4-beat teaching, drill block, answer key,
final \newpage. Comment stripped at build.
-->

\newpage

# Chapter 4 · Welding Metallurgy and Heat Effects

This is the chapter most candidates dread, and it is worth slowing down for. Welding
is, at heart, a controlled act of melting and freezing steel — and steel does not
forgive sloppy heating. Master what heat does to metal and why welds crack, and you
will pick up points across Part A that no amount of code-book skill can earn you.
You do not need to be a metallurgist. You need to know the cause-and-effect story:
heat in, structure changes, stress builds, cracks may follow — and what an inspector
does about each link in that chain.

## 4.1 What steel is made of

**what it is.** Steel is mostly iron with a small amount of **carbon** plus other
alloying elements. That little bit of carbon is what makes steel hard and strong
instead of soft like pure iron. When you heat steel, the iron atoms rearrange into
different internal patterns called **microstructures** — and which pattern you end
up with depends almost entirely on how hot you got it and how fast you cooled it.

**why it matters.** Every weld property you care about — strength, toughness,
hardness, crack resistance — traces back to the microstructure. The inspector cannot
see microstructure with the naked eye, but you must understand it to know why a weld
behaved the way it did and why a procedure calls for a certain preheat or cooling
control.

**on the test.** Expect questions linking carbon content to weldability: more carbon
generally means a stronger but **harder, more crack-prone, harder-to-weld** steel.
Low-carbon (mild) steels are the easiest to weld.

**memory hook.** **More carbon, more hardness, more headaches.**

## 4.2 Common microstructures, in plain words

**what it is.** A handful of microstructure names show up again and again. You do not
need lab-level detail — you need the personality of each:

- **Ferrite** — soft, ductile, low strength. The easy-going phase.
- **Pearlite** — a layered mix of ferrite and iron carbide; moderate strength,
  forms on slow cooling.
- **Austenite** — the high-temperature form that exists while steel is hot. It is
  the "parent" that transforms into other structures as the steel cools.
- **Martensite** — very hard, very brittle. Forms when austenite is cooled
  **very fast** (quenched). This is the troublemaker in welding.

**why it matters.** When a weld cools too quickly, austenite can transform into
**martensite** in and around the weld. Hard, brittle martensite is the single biggest
ingredient in cold cracking. Most "control the cooling rate" rules exist to keep
martensite from forming where it isn't wanted.

**on the test.** Know that **martensite = hard + brittle + fast cooling**, and that
it is the structure most associated with cracking risk. Ferrite is the soft, ductile
opposite.

**memory hook.** **Martensite is the mean one — fast cooling makes it.**

## 4.3 The weld zone: three regions

**what it is.** Cut across a finished weld and you find three distinct regions:

- **Weld metal (fusion zone)** — the part that actually melted and solidified. It is
  a blend of the filler metal and some melted base metal.
- **Heat-affected zone (HAZ)** — base metal next to the weld that did **not** melt
  but got hot enough to change its microstructure. It looks unchanged but is
  metallurgically different.
- **Unaffected base metal** — far enough from the heat that nothing changed.

**why it matters.** The HAZ is where many weld failures begin. It got cooked but not
melted, often cooled fast, and can end up hard and brittle — yet it is easy to ignore
because it looks like ordinary base metal. A good inspector knows the HAZ is a prime
suspect for cracking.

**on the test.** The **HAZ** is a favorite exam target. Know its definition cold:
base metal whose microstructure (and properties) changed from welding heat **without
melting**. Questions love to contrast "melted" (weld metal) versus "heat-changed but
solid" (HAZ).

**memory hook.** **HAZ — heat changed it, but it never melted.**

## 4.4 Cooling rate and hardness

**what it is.** How fast a weld cools controls how hard it becomes. **Fast cooling
makes harder, more brittle structures; slow cooling makes softer, tougher ones.**
Cooling rate is driven by thickness (thick, cold steel pulls heat away fast), heat
input (low heat input cools faster), and preheat (a warm part cools more slowly).

**why it matters.** Fast cooling in a crack-sensitive steel can form martensite in
the HAZ, setting up cold cracking. Controlling the cooling rate — usually by adding
preheat or raising heat input — is the inspector's and engineer's main lever against
that risk.

**on the test.** Connect the dots: **thicker section → faster cooling → harder HAZ →
more cracking risk.** Preheat and higher heat input both **slow** cooling and reduce
hardness.

**memory hook.** **Cool it fast, it gets hard; cool it slow, it stays kind.**

## 4.5 Heat input

**what it is.** **Heat input** is how much energy you put into the weld per unit of
travel — roughly, voltage times current divided by travel speed. Weld slower or hotter
and heat input goes up; weld faster goes down.

**why it matters.** Heat input shapes the cooling rate and therefore the
microstructure. Too **low** and the weld cools too fast and may get brittle. Too
**high** and you may overheat the metal, coarsen the grain, and lower toughness. A
welding procedure controls heat input precisely for this reason.

**on the test.** Know the trade-off: low heat input cools fast (hardness/cracking
risk); high heat input cools slow but can hurt toughness through grain growth. Both
extremes are bad — procedures aim for a window.

**memory hook.** **Heat input is the dial between brittle-fast and overcooked-slow.**

## 4.6 Preheat — why and how

**what it is.** **Preheat** means warming the base metal before welding (and keeping
it warm). It slows the cooling rate, softens the HAZ, and gives trapped hydrogen time
to escape before the weld gets hard.

**why it matters.** Preheat is one of the most effective cold-cracking defenses there
is. By slowing cooling it discourages martensite, and by keeping the metal warm longer
it lets hydrogen diffuse out. Thicker, higher-carbon, or higher-restraint joints need
more preheat. The actual preheat temperature is set by the governing code for the
steel's grade, thickness, and process — not a single fixed number to memorize.

**why it matters (the three jobs of preheat).** Preheat does three things at once:
(1) slows cooling to avoid hard martensite, (2) drives off moisture and helps hydrogen
escape, and (3) reduces the thermal shock that builds residual stress.

**on the test.** Know the **purposes** of preheat — slow cooling, reduce hardness,
help hydrogen leave, lower stress — far more than any exact temperature. The required
value comes from the code and depends on steel, thickness, and process; an inspector
verifies it was met, not memorizes it.

**memory hook.** **Preheat buys time — time to cool slow and let hydrogen out.**

## 4.7 Interpass temperature

**what it is.** On a multi-pass weld, the **interpass temperature** is how hot the
metal is just before you start the next bead. There is usually a **minimum** (don't
weld the next pass on cold metal) and a **maximum** (don't let it get too hot).

**why it matters.** Keeping above the minimum keeps the cooling-rate benefits of
preheat going pass after pass. Staying below the maximum prevents the overheating that
coarsens grain and lowers toughness. So interpass temperature is bounded on **both**
ends, which trips up a lot of candidates.

**on the test.** Remember: preheat is mostly a **minimum** floor; interpass has both a
**minimum and a maximum**. Too cold risks cracking; too hot risks loss of toughness.

**memory hook.** **Interpass has a floor and a ceiling — not too cold, not too hot.**

## 4.8 Post-weld heat treatment (PWHT)

**what it is.** **PWHT** is a controlled reheating of the finished weldment — heated
to a chosen temperature, soaked, then cooled slowly. The most common form for steel is
**stress relief**: it does not melt or re-weld anything; it relaxes locked-in stresses
and can soften an over-hard HAZ.

**why it matters.** Welding leaves behind high residual stress and sometimes a hard,
brittle HAZ. PWHT reduces residual stress, tempers (softens) hard zones to improve
toughness, and lets remaining hydrogen escape — lowering crack risk and improving
service life. Thick sections and certain steels often **require** PWHT by code. The
stress-relief soak temperature is chosen high enough to relax stress yet below the
point where the steel would re-transform — the exact value comes from the governing
code for the material, and an inspector verifies it was met rather than memorizing it.

**on the test.** Know PWHT's **purposes**: relieve residual stress, temper/soften hard
HAZ, improve toughness, drive off hydrogen. Distinguish it from preheat (before
welding) — PWHT comes **after**. Heating and cooling rates during PWHT are themselves
controlled and recorded.

**memory hook.** **PWHT = heat it after to let the stress go.**

## 4.9 Residual stress and distortion

**what it is.** When a weld cools, it shrinks. The surrounding cold metal resists that
shrinkage, so the weld and the part end up pulling against each other. The
locked-in pulling force that remains is **residual stress**; the visible warping or
movement of the part is **distortion**. They are two faces of the same shrinkage.

**why it matters.** High residual stress adds to service loads and feeds cracking,
including delayed cracking. Distortion ruins fit-up and dimensions, causing rework. An
inspector sees the consequences — out-of-tolerance parts, cracks at restrained joints
— so understanding the cause helps explain what you find.

**on the test.** Tie residual stress and distortion to one root cause: **weld
shrinkage during cooling, resisted by surrounding metal.** More restraint (a rigid,
clamped, thick joint) means more residual stress; less restraint can mean more
distortion (the part is free to move).

**memory hook.** **Welds shrink; if the part can't move you get stress, if it can you
get distortion.**

## 4.10 Controlling distortion and residual stress

**what it is.** Several practical techniques fight shrinkage and its effects:

- **Preheat and controlled cooling** — gentler temperature changes, less stress.
- **Balanced/symmetric welding** — welding alternately on opposite sides so
  shrinkage forces cancel.
- **Backstep and skip (intermittent) sequencing** — depositing weld in a planned
  order so heat and shrinkage don't all pull one way.
- **Minimizing weld size and passes** — less weld metal, less shrinkage; don't
  over-weld.
- **Fixturing and presetting** — clamping the part, or pre-bending it against the
  expected pull, so it ends up correct.
- **PWHT** — relieves the residual stress that's already locked in after welding.

**why it matters.** Controlling distortion saves rework and keeps parts in tolerance;
controlling residual stress improves fatigue life and lowers crack risk. The inspector
should recognize when a procedure uses these controls and why.

**on the test.** Match technique to goal: **symmetry and sequencing** balance
shrinkage forces; **minimizing weld metal** reduces total shrinkage; **PWHT** relieves
stress **after** the fact; **clamping** controls movement but can raise residual stress
because it adds restraint.

**memory hook.** **Balance it, sequence it, don't over-weld it — then relieve it.**

## 4.11 The carbon equivalent (CE) concept

**what it is.** Different alloying elements add to a steel's hardenability — its
tendency to form hard, crack-prone structures on fast cooling. The **carbon
equivalent** rolls carbon plus those other elements into a single number that estimates
how weldable (and crack-sensitive) the steel is. The higher the CE, the more care
(preheat, low-hydrogen practice) the steel needs.

**why it matters.** Two steels can have the same carbon but weld very differently
because of manganese, chromium, and other additions. CE captures that in one figure, so
engineers use it to set preheat and procedure requirements. An inspector who knows the
CE concept understands *why* a high-alloy steel calls for more preheat than plain mild
steel.

**on the test.** Know what CE **means and predicts** (higher CE → harder to weld →
more preheat/precautions) rather than the exact formula. As a rough guide, a lower CE
means the steel welds readily, while a higher CE means it needs preheat and low-hydrogen
controls — the specific formula and the threshold that triggers precautions are set by
the governing code.

**memory hook.** **CE squeezes the whole alloy into one number — high means handle with
care.**

## 4.12 Hydrogen (cold) cracking

**what it is.** **Hydrogen-induced cracking**, also called **cold cracking** or
**delayed cracking**, happens when four things line up: dissolved **hydrogen** in the
weld, a hard/brittle (often martensitic) microstructure, **tensile stress**
(residual or applied), and relatively low temperature. It often appears **hours or
days after** welding — which is why it's called delayed.

**why it matters.** It is one of the most dangerous defects precisely because it
shows up late, after the weld passed an initial look. It commonly forms in the HAZ.
Hydrogen comes from moisture — damp electrodes, wet base metal, oil, humidity — so
clean, dry, **low-hydrogen** practice is the front-line defense.

**on the test.** Memorize the recipe: **hydrogen + hard microstructure + tensile
stress + (cooler) temperature.** Remove any one ingredient and you prevent the crack.
Prevention: low-hydrogen consumables kept dry, preheat (slows cooling and lets hydrogen
escape), and reducing restraint/stress. A post-weld **hydrogen bake** — holding the
weld warm for a time at the temperature the code or procedure specifies — can drive
hydrogen out before it cracks.

**memory hook.** **Cold crack needs four — hydrogen, hardness, stress, and time.**

## 4.13 Hot (solidification) cracking

**what it is.** **Hot cracking** forms while the weld is still very hot and
solidifying. As the weld metal freezes, low-melting impurities — especially **sulfur
and phosphorus** — stay liquid in the spaces between forming grains. The shrinking,
solidifying weld pulls these weak liquid films apart, leaving a crack, often right
down the **center of the bead**.

**why it matters.** Hot cracking is tied to base-metal and filler chemistry (sulfur,
phosphorus) and to bead shape. A deep, narrow bead concentrates the weak zone at the
center and is more prone to it. It happens during welding, not days later — the
opposite timing from cold cracking.

**on the test.** Contrast it with cold cracking: **hot cracking = during
solidification, high temperature, driven by sulfur/phosphorus impurities and bead
shape.** Prevention: clean base metal, low-impurity fillers, and a better bead profile
(avoid deep, narrow beads).

**memory hook.** **Hot crack happens hot — sulfur and a skinny deep bead split the
center.**

## 4.14 Lamellar tearing

**what it is.** **Lamellar tearing** is a step-like, terraced crack that runs
**parallel to the surface** of a rolled plate, just beneath it. It happens when a weld
shrinks and pulls on the plate in the **through-thickness** direction — the weakest
direction in rolled steel because flattened impurity layers (inclusions) lie in
sheets along the rolling plane.

**why it matters.** It shows up in highly **restrained**, thick joints — like a
T-joint or corner joint where the weld loads the plate through its thickness. It is a
base-metal-quality problem as much as a welding one, so material selection matters.

**on the test.** Key markers: **step/terrace shape, parallel to plate surface, caused
by through-thickness shrinkage stress on plates with planar inclusions.** Prevention:
cleaner steel (low inclusion content, sometimes called improved through-thickness or
"Z-quality" plate), joint redesign to reduce through-thickness loading, and lower-
restraint detailing.

**memory hook.** **Lamellar tearing tears in layers — the plate is pulled through its
thickness.**

## 4.15 Putting the three cracks side by side

**what it is.** The exam loves to test whether you can tell the three apart. Here is
the contrast that matters:

- **Hydrogen / cold cracking** — *after* welding (delayed), at lower temperature, in
  hard HAZ; needs hydrogen + hardness + stress.
- **Hot / solidification cracking** — *during* welding, while hot; driven by
  sulfur/phosphorus impurities and bead shape; often centerline.
- **Lamellar tearing** — terraced cracks parallel to a rolled plate's surface; caused
  by through-thickness shrinkage on plates with planar inclusions.

**why it matters.** Naming the mechanism tells you the fix. Misdiagnose the crack and
you prescribe the wrong cure — adding preheat won't stop hot cracking caused by dirty
filler.

**on the test.** Anchor on **timing and direction**: cold = late, hot = immediate,
lamellar = parallel to plate and step-shaped. These three cues separate almost any
exam question.

**memory hook.** **Cold comes late, hot comes hot, lamellar layers the plate.**

\newpage

## Chapter 4 Drill

**Q1.** The element that, in small amounts, makes steel hard and strong but also harder to weld as it increases is:
A. Nitrogen
B. Carbon
C. Aluminum
D. Copper

**Q2.** Which microstructure is very hard and brittle and forms when steel is cooled very rapidly?
A. Ferrite
B. Pearlite
C. Austenite
D. Martensite

**Q3.** The heat-affected zone (HAZ) is best defined as:
A. The portion of the weld that melted and resolidified
B. Filler metal added during welding
C. Base metal far from the weld that was unaffected
D. Base metal that changed microstructure from welding heat without melting

**Q4.** Of the three regions in a welded cross-section, which one actually melted?
A. The unaffected base metal
B. The heat-affected zone
C. The weld metal (fusion zone)
D. None of the regions melt

**Q5.** Increasing the cooling rate of a weld generally makes the resulting structure:
A. Harder and more brittle
B. Softer and tougher
C. Unchanged in hardness
D. Free of all residual stress

**Q6.** A thicker steel section tends to cool a weld:
A. Faster, raising hardness and cracking risk
B. Slower, lowering hardness
C. At the same rate as thin sections
D. Only if no preheat is used

**Q7.** Which of the following is a primary purpose of preheat?
A. To increase the cooling rate
B. To add filler metal to the joint
C. To slow cooling and help hydrogen escape
D. To raise the carbon content of the steel

**Q8.** Compared with preheat, interpass temperature differs in that interpass typically has:
A. Only a minimum limit
B. No limits at all
C. Both a minimum and a maximum limit
D. Only a maximum limit

**Q9.** Exceeding the maximum interpass temperature most directly risks:
A. Faster cooling and cold cracking
B. Loss of all preheat benefit
C. Grain coarsening and reduced toughness
D. Increased hydrogen in the weld

**Q10.** Post-weld heat treatment (PWHT) in its common stress-relief form is performed:
A. Before any welding begins
B. After the weld is complete
C. Only during the root pass
D. While the joint is still molten

**Q11.** A primary purpose of stress-relief PWHT is to:
A. Add residual stress to strengthen the part
B. Relieve residual stress and temper a hard HAZ
C. Re-melt the weld metal
D. Increase the cooling rate of future passes

**Q12.** Residual stress in a weldment is fundamentally caused by:
A. Excess filler metal
B. Weld shrinkage during cooling resisted by surrounding metal
C. Too little heat input
D. The use of low-hydrogen electrodes

**Q13.** Distortion and residual stress are related because they both arise from:
A. Different cooling mechanisms
B. Excessive preheat only
C. The same weld shrinkage during cooling
D. Hydrogen in the weld

**Q14.** Welding alternately on opposite sides of a joint to cancel shrinkage forces is an example of:
A. Balanced (symmetric) welding to control distortion
B. Increasing restraint
C. Raising the carbon equivalent
D. Post-weld heat treatment

**Q15.** Which action relieves residual stress that is already locked into a finished weld?
A. Preheat
B. Post-weld heat treatment
C. Faster travel speed
D. Reducing interpass temperature

**Q16.** The carbon equivalent (CE) is most useful because it:
A. Measures the weld's final hardness directly
B. Reports the exact preheat temperature required
C. Combines carbon and other alloying elements into one weldability indicator
D. Counts the number of weld passes

**Q17.** As a steel's carbon equivalent rises, the steel generally:
A. Requires more preheat and low-hydrogen precautions
B. Becomes easier to weld with no precautions
C. Loses all hardenability
D. No longer needs any procedure

**Q18.** Hydrogen-induced (cold) cracking is also commonly called:
A. Hot cracking
B. Solidification cracking
C. Lamellar tearing
D. Delayed cracking

**Q19.** Which combination is required for hydrogen cold cracking to occur?
A. Hydrogen, a hard microstructure, tensile stress, and lower temperature
B. Oxygen, soft ferrite, and high temperature
C. Sulfur, phosphorus, and a molten weld pool
D. Through-thickness inclusions and plate shrinkage

**Q20.** A practical reason cold cracking is dangerous is that it:
A. Can appear hours or days after welding, after initial inspection
B. Always appears immediately and is easy to catch
C. Only occurs in the molten weld pool
D. Cannot occur in the HAZ

**Q21.** The most effective front-line defense against introducing hydrogen into a weld is:
A. Welding faster
B. Using clean, dry, low-hydrogen consumables and base metal
C. Raising the interpass maximum
D. Adding more sulfur to the filler

**Q22.** Hot (solidification) cracking occurs:
A. Days after welding at room temperature
B. Only in the unaffected base metal
C. Only after post-weld heat treatment
D. While the weld is still hot and solidifying

**Q23.** Hot cracking is most associated with which base-metal impurities?
A. Chromium and nickel
B. Carbon and manganese
C. Sulfur and phosphorus
D. Copper and aluminum

**Q24.** A deep, narrow weld bead is more prone to hot cracking because it:
A. Concentrates weak, low-melting films at the bead center
B. Cools too slowly
C. Adds hydrogen to the weld
D. Reduces residual stress

**Q25.** Lamellar tearing is best described as a crack that is:
A. Centerline and forms during solidification
B. A delayed crack in the weld metal only
C. Caused by excess carbon equivalent
D. Step-like and runs parallel to a rolled plate's surface

**Q26.** Lamellar tearing is driven by stress acting in which direction of a rolled plate?
A. Along the rolling direction
B. Through the thickness of the plate
C. Only along the weld axis
D. In no particular direction

**Q27.** Lamellar tearing risk is highest in joints that are:
A. Thick and highly restrained, loading the plate through its thickness
B. Thin and free to move
C. Made with low-hydrogen electrodes only
D. Welded without any filler

**Q28.** Which cracking type appears during welding rather than afterward?
A. Hydrogen cold cracking
B. Hot (solidification) cracking
C. Delayed cracking
D. Hydrogen-assisted cracking

**Q29.** Low heat input tends to cause a weld to cool faster, which raises the risk of:
A. A soft, ductile HAZ
B. Reduced residual stress
C. Lamellar tearing in thin plate
D. A hard HAZ and cold cracking

**Q30.** Preheat, low-hydrogen electrodes, and reducing restraint are all prevention measures aimed primarily at:
A. Lamellar tearing
B. Hot solidification cracking
C. Distortion only
D. Hydrogen (cold) cracking

\newpage

### Chapter 4 — Answer Key

**Q1: B** — Carbon is the element that makes steel hard and strong; more carbon means harder, more crack-prone, harder-to-weld steel.
**Q2: D** — Martensite is the hard, brittle structure that forms from very fast cooling (quenching).
**Q3: D** — The HAZ is base metal whose microstructure changed from welding heat without ever melting.
**Q4: C** — Only the weld metal (fusion zone) actually melted and resolidified; the HAZ was heated but stayed solid.
**Q5: A** — Faster cooling produces harder, more brittle microstructures; slow cooling produces softer, tougher ones.
**Q6: A** — Thick sections pull heat away quickly, cooling the weld faster and raising hardness and cracking risk.
**Q7: C** — Preheat slows the cooling rate and gives hydrogen time to escape, reducing cold-cracking risk.
**Q8: C** — Interpass temperature is bounded on both ends: a minimum (avoid fast cooling/cracking) and a maximum (avoid loss of toughness).
**Q9: C** — Too-high interpass temperature coarsens grain and lowers toughness.
**Q10: B** — PWHT is performed after the weld is complete; preheat is the before-welding step.
**Q11: B** — Stress-relief PWHT relaxes residual stress and tempers (softens) a hard HAZ to improve toughness.
**Q12: B** — Residual stress comes from weld shrinkage during cooling being resisted by the surrounding cold metal.
**Q13: C** — Distortion and residual stress are two outcomes of the same cooling shrinkage.
**Q14: A** — Welding alternately on opposite sides is balanced/symmetric welding, which cancels shrinkage forces to limit distortion.
**Q15: B** — PWHT relieves residual stress already locked into the finished weld; preheat acts before welding.
**Q16: C** — CE combines carbon with other alloying elements into a single number indicating weldability and crack sensitivity.
**Q17: A** — Higher CE means more hardenability, so the steel needs more preheat and low-hydrogen precautions.
**Q18: D** — Hydrogen cracking is also called cold cracking or delayed cracking because it can appear well after welding.
**Q19: A** — Cold cracking needs hydrogen, a hard microstructure, tensile stress, and lower temperature together.
**Q20: A** — Its danger is that it can appear hours or days later, after the weld passed an initial look.
**Q21: B** — Clean, dry, low-hydrogen consumables and base metal keep hydrogen out in the first place.
**Q22: D** — Hot (solidification) cracking happens while the weld is still hot and freezing, not later.
**Q23: C** — Low-melting sulfur and phosphorus stay liquid between grains and get pulled apart, causing hot cracks.
**Q24: A** — A deep, narrow bead concentrates the weak low-melting films at the centerline, favoring hot cracking.
**Q25: D** — Lamellar tearing is a step-like crack running parallel to a rolled plate's surface.
**Q26: B** — It is driven by through-thickness shrinkage stress on the plate's weakest (rolling-plane) direction.
**Q27: A** — Thick, highly restrained joints that load the plate through its thickness are most at risk.
**Q28: B** — Hot solidification cracking occurs during welding while hot; hydrogen cracking is delayed.
**Q29: D** — Low heat input cools the weld faster, raising HAZ hardness and cold-cracking risk.
**Q30: D** — Preheat, low-hydrogen electrodes, and reduced restraint all target hydrogen (cold) cracking.

\newpage
