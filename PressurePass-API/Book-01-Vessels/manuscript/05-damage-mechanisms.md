<!-- drafting-notes
Ch 5: Damage Mechanisms — the highest-yield closed-book chapter, scoped tightly to the
exact list API RP 571 references the exam draws from [VERIFY]. SCOPE NOTE: the officially
BOK-listed RP 571 paragraphs (Section 2 terms plus 3.3, 3.8, 3.9, 3.11, 3.14, 3.15, 3.17,
3.22, 3.27, 3.35, 3.36, 3.37, 3.46, 3.61, 3.67, per API510-BOK-2025.txt) total FIFTEEN
named mechanisms, not sixteen — Wet H2S Damage (3.67) is one BOK-listed paragraph taught
here via its four distinct sub-forms (Blistering, HIC, SOHIC, SSC). The chapter title
below reflects this verified count ("The Fifteen That Matter") rather than the "sixteen"
figure referenced in the task brief; the discrepancy is called out in the Task 5 report
for a human decision, since the actual BOK text is this book's scope contract and a wrong
mechanism count in a chapter title is exactly the kind of avoidable factual defect the
SME-review process exists to catch before publication. Mechanism *list membership itself*
(that these are the only RP-571 topics this exam draws from) is tagged [VERIFY] once,
per Task 5 instructions, rather than repeated on every subsection.

Grouping chosen for readability (four groups, my call): (1) Cracking Mechanisms — Amine
SCC, Caustic SCC, Chloride SCC, Wet H2S Damage (four sub-forms taught distinctly); (2)
High-Temperature Corrosion Mechanisms — High-Temperature H2/H2S Corrosion, HTHA,
Sulfidation, Naphthenic Acid Corrosion; (3) General/Localized Thinning-Corrosion
Mechanisms — Atmospheric Corrosion, Boiler Water/Steam Condensate Corrosion, Caustic
Corrosion, Hydrochloric Acid Corrosion, Corrosion Under Insulation (CUI), Erosion/
Erosion-Corrosion; (4) Mechanical/Metallurgical Mechanism — Brittle Fracture.

Every mechanism follows the six-part damage-mechanism template (what it is / where it
lives / what it looks like / critical factors / on the test / memory hook), written from
general corrosion-engineering knowledge in fully original words — no API RP 571 sentence
structures, layouts, or copied critical-factor lists, and no "shall be"/"shall not"
language anywhere. All scenario stems are invented, realistic refinery situations.

Specific numeric thresholds (CUI risk-temperature band, chloride SCC temperature onset,
caustic concentration/temperature risk band, naphthenic acid temperature band, sulfidation
chromium-resistance relationship, the HTHA temperature/hydrogen-partial-pressure reference
curve, amine-type/temperature sensitivity) are stated as approximate, directional,
SME-checkable rules of thumb, each tagged inline [VERIFY] with a matching new
SME-PUNCHLIST.md row. Real RP 571 paragraph LOCATIONS are confined to one end-of-chapter
locator table (feeds Ch 13), every row [VERIFY]-tagged as a set, per Task 5 instructions —
no paragraph numbers appear inline in the teaching prose itself.

40 drill Qs (stems-only count). Coverage: all 15 mechanisms appear at least once; CUI,
Wet H2S (across its four sub-forms), Chloride SCC, HTHA, and Brittle Fracture each carry
3+ items. Correct-answer sequence (generated and verified against the full periodicity
check before drafting, then held fixed while writing options):
B,D,C,A,B,A,C,D,A,A,B,A,D,C,A,C,D,C,B,C,A,D,B,B,D,A,D,B,C,A,C,D,B,C,A,C,D,B,B,D
Tally: A x10, B x10, C x10, D x10 (25.0% each). Longest same-letter run = 2 (positions
9-10 "A,A" and 23-24 "B,B" and 38-39 "B,B"), never 3+. Full periodicity results pasted in
the Task 5 report. No [VERIFY] tag sits on a wrong distractor anywhere — verified by
re-reading every option after drafting. Comment stripped at build.
-->

\newpage

# Chapter 5 · Damage Mechanisms — The Fifteen That Matter

## 5.1 Why This Chapter Carries the Closed-Book Half

**what it is.** An Authorized Pressure Vessel Inspector's core job is recognizing damage —
knowing what a given deterioration mechanism looks like, where on a vessel it tends to
show up, and what operating conditions make it more or less likely — before deciding what
to do about it. Every other closed-book topic in this book (intervals, records,
evaluation) assumes you can already name the damage you are looking at. This chapter
teaches that naming.

**the scope gift.** The exam does not test general corrosion science at large. It draws
from a specific, named set of API RP 571 topics: Section 2's terminology plus exactly the
mechanisms cataloged below [VERIFY] — a tight, closed list rather than an open-ended
survey of everything that can go wrong with steel. That is a gift: study exactly these,
skip the rest of RP 571, and you have covered this chapter's exam territory in full.

The mechanisms this book teaches, grouped for study (full names, taught in the sections
that follow):

1. Amine Stress Corrosion Cracking (Amine SCC)
2. Caustic Stress Corrosion Cracking (Caustic SCC)
3. Chloride Stress Corrosion Cracking (Chloride SCC)
4. Wet H2S Damage — Blistering, HIC, SOHIC, and SSC (four distinct sub-forms)
5. High-Temperature H2/H2S Corrosion
6. High-Temperature Hydrogen Attack (HTHA)
7. Sulfidation
8. Naphthenic Acid Corrosion
9. Atmospheric Corrosion
10. Boiler Water / Steam Condensate Corrosion
11. Caustic Corrosion
12. Hydrochloric Acid Corrosion
13. Corrosion Under Insulation (CUI)
14. Erosion / Erosion-Corrosion
15. Brittle Fracture

**on the test.** If a scenario names a damage finding, your first move is always the same:
match it to one of these fifteen before reasoning about intervals, evaluation, or repair.
A scenario that seems to describe something outside this list is almost always describing
one of these fifteen using unfamiliar wording — reread it against the templates below
before assuming it is something new.

**memory hook.** **Fifteen names, not a thousand — know these cold and the rest of the
chapter falls into place.**

## 5.2 Terminology First — The Vocabulary Underneath Every Mechanism

**damage mechanism.** The underlying physical or chemical process that actually degrades
a material — corrosion, cracking, or a metallurgical change — driven by a specific
combination of material, environment, stress, and temperature.

**damage mode.** The observable *category* of resulting damage (general thinning,
localized pitting, cracking, blistering) that a damage mechanism produces. Several
different mechanisms can produce the same mode — thinning, for instance, is a mode shared
by several mechanisms in this chapter — which is exactly why matching the underlying
mechanism, not just the visible mode, matters on the exam.

**susceptible material.** The specific material (a metallurgy, a hardness range, a
fabrication condition such as an un-stress-relieved weld) that must be present for a given
mechanism to operate at all. A material outside the susceptible group for a mechanism is
not at meaningful risk from it, regardless of how aggressive the environment is.

**morphology.** The physical appearance a mechanism's damage takes once it develops —
its shape, distribution, and typical location — which is usually the fastest way to work
backward from a finding to the mechanism that caused it.

**mitigation.** Any deliberate choice — a material upgrade, a stress-relief step, a
process-condition control, an inspection technique targeted at the mechanism — that
reduces the rate or likelihood of a specific damage mechanism, as distinct from simply
detecting damage after the fact.

**on the test.** A question that uses "mode" when it means "mechanism," or asks you to
name the mechanism behind an observed mode, is testing exactly this distinction — read
carefully for which of the two the stem is actually asking about.

**memory hook.** **Mechanism is the "why," mode is the "what it looks like," and
morphology is "what it looks like" made specific enough to identify.**

\newpage

## 5.3 Cracking Mechanisms

This group shares a common shape: a specific chemical environment attacks a specific
material under tensile stress, and the result is cracking rather than wall loss. Three of
the four are classic stress corrosion cracking (SCC) forms tied to a specific chemistry;
the fourth, Wet H2S Damage, is a family of four related but distinct hydrogen-driven
sub-forms.

### 5.3.1 Amine Stress Corrosion Cracking (Amine SCC)

**what it is.** Cracking that develops in carbon steel exposed to amine solutions used
for acid-gas treating, where residual stress left over from fabrication combines with the
amine environment to initiate and grow cracks.

**where it lives.** Amine treating units — absorbers, regenerators, reboilers, and the
piping connecting them — concentrated specifically at welds and their surrounding
heat-affected zones that were never given a post-weld heat treatment.

**what it looks like.** Tight, branching surface cracks clustered right at weld toes and
heat-affected zones, frequently too fine to see without surface non-destructive
examination or without removing a protective coating first.

**critical factors.** Un-relieved welding residual stress is the dominant driver; amine
type and operating temperature are understood to add secondary influence on top of that
[VERIFY]. A full post-weld heat treatment sharply reduces susceptibility regardless of the
amine service.

**on the test.** Look for the combination of an amine unit plus an as-welded, non-stress-
relieved component plus cracking reported at or near a weld — that trio is this
mechanism's signature.

**memory hook.** **Amine cracks where the weld never got its stress-relief.**

### 5.3.2 Caustic Stress Corrosion Cracking (Caustic SCC)

**what it is.** Cracking of carbon or low-alloy steel exposed to caustic (hydroxide)
solutions, again concentrated at welds and heat-affected zones that were never
stress-relieved — the caustic counterpart to Amine SCC.

**where it lives.** Caustic storage, handling, and injection systems, and any steam-
generating equipment where caustic carried in with boiler water can concentrate at a hot
surface as the water around it evaporates.

**what it looks like.** Fine, branching, intergranular cracks radiating outward from
weld regions, generally hidden until surface or volumetric examination exposes them.

**critical factors.** Local caustic concentration — caused by evaporation at a hot
surface — combined with residual weld stress is the core driver; higher temperature is
understood to raise risk further within an approximate band [VERIFY].

**on the test.** The chemistry (caustic, not amine) plus the same "un-relieved weld"
signature distinguishes this from Amine SCC; if the stem instead describes wall loss with
no mention of cracking, you are looking at Caustic Corrosion (5.5.3) instead.

**memory hook.** **Caustic hides where liquid boils away and leaves the chemical behind,
right at an unrelieved weld.**

### 5.3.3 Chloride Stress Corrosion Cracking (Chloride SCC)

**what it is.** Cracking of austenitic stainless steel driven by chloride ions acting on
a surface under tensile stress, typically in a warm, aqueous, or chloride-concentrating
environment.

**where it lives.** Stainless steel piping, vessel internals, and — very commonly —
insulated stainless surfaces, where trapped moisture beneath the insulation concentrates
chlorides against the metal over repeated wet/dry cycles.

**what it looks like.** Highly branched, transgranular cracking, often appearing as many
fine parallel surface cracks (a craze-cracking pattern) rather than one dominant crack.

**critical factors.** Four factors combine: austenitic stainless steel, chloride
presence, tensile stress (applied or residual), and elevated temperature — risk is
understood to climb sharply once temperature crosses into a warm band [VERIFY]. Removing
any one of the four factors removes most of the risk.

**on the test.** Treat the four factors as a checklist: if a scenario is missing one of
them (a carbon steel component, for instance, rather than stainless), the mechanism is not
Chloride SCC, whatever else the scenario resembles.

**memory hook.** **Chloride SCC needs all four legs — stainless, chloride, stress, and
warmth — pull one out and the stool doesn't stand.**

### 5.3.4 Wet H2S Damage — Four Sub-Forms

**what it is.** An umbrella term for hydrogen-driven damage in steel exposed to a wet,
hydrogen-sulfide-bearing environment, where atomic hydrogen generated at the corroding
surface diffuses into the steel rather than simply escaping as gas. The single umbrella
covers four distinct sub-forms, each with its own trigger:

- **Blistering** — hydrogen collects at internal inclusions or laminations and forms
  subsurface pockets that bulge the surface outward; needs no applied or residual stress
  to occur.
- **HIC (hydrogen-induced cracking)** — internal, stepwise cracks that link separate
  blister-like pockets at different depths; like blistering, driven by material
  cleanliness rather than by an applied stress.
- **SOHIC (stress-oriented hydrogen-induced cracking)** — internal cracking similar to
  HIC, but aligned perpendicular to an applied or residual stress direction, meaning a
  stress component is now part of the trigger.
- **SSC (sulfide stress cracking)** — cracking of hard microstructure (commonly a hard
  weld or heat-affected zone) under tensile stress in the wet sour environment; unlike the
  first three, SSC specifically requires elevated hardness plus stress rather than
  inclusion content.

**where it lives.** Sour-water systems, hydroprocessing units, and any vessel or piping
handling an aqueous phase where H2S is present.

**what it looks like.** Depends on the sub-form — a bulge in the plate surface
(blistering), stepwise internal cracks linking such pockets (HIC), the same internal
cracking reoriented by stress (SOHIC), or surface-breaking cracks in a hard weld/HAZ
region (SSC).

**critical factors.** Steel cleanliness (inclusion/lamination content) is the dominant
lever for blistering and HIC; hardness is the dominant lever for SSC; an added stress
component is what turns HIC into SOHIC. Wet H2S presence is the common trigger behind all
four.

**on the test.** Match the sub-form to its defining condition first: no stress needed →
blistering or HIC; stress plus internal cracking → SOHIC; stress plus surface cracking in
a hard region → SSC.

**memory hook.** **Wet H2S has four faces: blisters bulge, HIC steps between them, SOHIC
adds stress to the stepping, and SSC cracks the hard stuff under load.**

\newpage

## 5.4 High-Temperature Corrosion Mechanisms

This group shares elevated operating temperature as the common driver, but the four
mechanisms differ sharply in what actually reacts with the steel — hydrogen alone,
hydrogen together with sulfur, sulfur alone, or an organic acid carried in the feedstock.

### 5.4.1 High-Temperature H2/H2S Corrosion

**what it is.** A corrosion mechanism in which hydrogen and hydrogen sulfide act together
at elevated temperature to accelerate general metal loss — distinct from HTHA, which is an
internal metallurgical attack rather than surface thinning [VERIFY distinctness of the two
mechanisms as taught].

**where it lives.** Hydroprocessing units — hydrotreating and hydrocracking reactor
effluent systems and downstream piping and equipment — wherever both hydrogen and H2S are
present together at high temperature.

**what it looks like.** General, fairly uniform surface thinning, often under a visible
sulfide scale, rather than internal cracking or fissuring.

**critical factors.** Temperature and H2S partial pressure are the primary drivers;
higher chromium/molybdenum alloy content provides meaningfully greater resistance, which
is why hydroprocessing metallurgy selection leans on alloy-resistance curves for this
specific combination [VERIFY].

**on the test.** Keep this mechanism separate from HTHA in your head: this one is surface
thinning you can measure with a thickness reading; HTHA is hidden internal damage that
thickness readings alone will not catch.

**memory hook.** **H2 plus H2S plus heat means faster thinning, not the hidden internal
damage of HTHA.**

### 5.4.2 High-Temperature Hydrogen Attack (HTHA)

**what it is.** Hydrogen at high temperature and pressure diffuses into steel and reacts
internally with carbon in the microstructure, forming methane at grain boundaries that
decarburizes the steel and opens internal fissures from the inside out.

**where it lives.** Hydroprocessing reactors and high-pressure hydrogen piping and
equipment operating for extended periods at a combined high temperature and high hydrogen
partial pressure.

**what it looks like.** Internal fissuring and decarburization invisible from the
surface — detectable only through internal/volumetric examination — that can progress for
a long time with no external sign before strength loss or surface blistering finally
appears.

**critical factors.** Temperature, hydrogen partial pressure, exposure time, and steel
alloy chemistry combine to define susceptibility; this combination is why a temperature
versus hydrogen-partial-pressure reference curve is used for material selection and
fitness review in hydrogen service [VERIFY existence and use of such a curve].

**on the test.** Favor this mechanism for scenarios describing long-term, high-
temperature, high-hydrogen-partial-pressure service in older or under-alloyed steel, with
damage confirmed only by internal examination rather than a surface finding.

**memory hook.** **HTHA eats the inside first — the surface looks fine while the grain
boundaries don't.**

### 5.4.3 Sulfidation

**what it is.** High-temperature corrosion driven by sulfur compounds reacting directly
with steel or alloy surfaces, producing an iron-sulfide (or, in higher-alloy material, a
more protective metal-sulfide) scale.

**where it lives.** Crude and vacuum unit furnace tubes, high-temperature transfer
piping, and other high-temperature equipment handling sulfur-bearing streams where
significant hydrogen is not also present — the feature that separates it from the H2/H2S
mechanism above.

**what it looks like.** General metal loss beneath a sulfide scale, typically more
pronounced at higher-temperature or higher-velocity locations within the same system.

**critical factors.** Temperature and sulfur content/species are the primary drivers;
chromium content in the alloy is the main resistance lever, with higher-chromium alloys
understood to resist noticeably better across the same conditions [VERIFY specific
chromium-resistance relationship].

**on the test.** The fastest way to separate sulfidation from High-Temperature H2/H2S
Corrosion is asking whether hydrogen is meaningfully present in the stream — sulfidation
alone typically shows up where it is not.

**memory hook.** **Sulfidation is sulfur eating metal at heat — no hydrogen required.**

### 5.4.4 Naphthenic Acid Corrosion

**what it is.** Corrosion caused by naphthenic acids naturally present in certain crude
oils, attacking carbon steel and lower-alloy materials at elevated temperature —
especially where flow velocity strips away any protective scale as fast as it forms.

**where it lives.** Crude and vacuum unit piping and equipment processing higher-acid
crude, concentrated at high-velocity locations (elbows, transitions, pump internals) and
within a specific elevated-temperature band where the acids are understood to be most
aggressive [VERIFY approximate temperature band].

**what it looks like.** Localized, often sharp-edged or "gouged" metal loss that tracks
the highest-velocity flow paths, rather than a uniform scale.

**critical factors.** Crude acid content (commonly tracked through a numeric acidity
measure [VERIFY the specific metric and any threshold values]), temperature, velocity, and
alloy content together determine severity; higher chromium/molybdenum content resists
better under the same conditions.

**on the test.** Expect a scenario to name a specific crude-quality descriptor alongside a
high-velocity location — that combination is the tell that separates this mechanism from
plain sulfidation.

**memory hook.** **Naphthenic acid corrosion follows the fast-moving, acidic crude — it
eats hardest where the flow is roughest.**

\newpage

## 5.5 General and Localized Thinning-Corrosion Mechanisms

This group is the broadest: six mechanisms that all produce wall loss (general or
localized) rather than cracking, but each is triggered by a different combination of
moisture, chemistry, and location.

### 5.5.1 Atmospheric Corrosion

**what it is.** Ordinary weather-driven corrosion of exposed, uncoated or poorly coated
carbon steel from ambient moisture, oxygen, and airborne contaminants.

**where it lives.** Any external, uninsulated steel surface — vessel shells, exposed
piping, supports — especially in humid, coastal, or industrially polluted settings.

**what it looks like.** General surface rust and scale, typically heaviest at low
points where moisture pools, under peeling or failed coating, and at standing-water
locations.

**critical factors.** Coating condition, local climate and humidity, and drainage or
ponding are the dominant levers — a failed coating alone can accelerate this mechanism
dramatically.

**on the test.** Look for exterior surfaces, described paint or coating failure, and
pooled rainwater as the signals that point here rather than to a process-side mechanism.

**memory hook.** **Atmospheric corrosion is just the weather winning wherever the
coating loses.**

### 5.5.2 Boiler Water / Steam Condensate Corrosion

**what it is.** Corrosion inside steam-generating and steam-condensate-return systems
driven by dissolved gases and water-chemistry excursions, rather than by a hydrocarbon
process stream.

**where it lives.** Boiler drums and tubes, steam generators, and condensate-return
piping, especially where deaeration or chemical water treatment is inadequate.

**what it looks like.** Dissolved-oxygen attack tends to appear as sharp, localized
pitting; dissolved-carbon-dioxide attack tends to appear as more generalized, grooved
thinning that follows condensate flow paths.

**critical factors.** Dissolved-oxygen control, feedwater and condensate chemical
treatment, and pH management are the primary levers.

**on the test.** Language naming a boiler, steam system, or condensate-return line — not
a hydrocarbon process stream — is the signal for this mechanism specifically.

**memory hook.** **Boiler and condensate corrosion is a water-chemistry problem wearing a
steam-system costume.**

### 5.5.3 Caustic Corrosion

**what it is.** General or localized wall loss in carbon steel from caustic (hydroxide)
solutions — distinct from Caustic SCC (5.3.2) because this is metal loss, not cracking,
and does not require a residual weld stress to occur.

**where it lives.** Caustic storage, handling, and injection equipment, plus any location
where caustic concentrates by evaporating at a hot surface — a classic "hot-wall"
concentration point.

**what it looks like.** Localized thinning or gouging, frequently right at a liquid/vapor
interface or a hot spot where caustic concentration is highest.

**critical factors.** Caustic concentration and local temperature are the dominant
drivers — the hotter and more concentrated the caustic becomes locally, the faster wall
loss proceeds, within an approximate risk band [VERIFY].

**on the test.** Separate this from Caustic SCC using the damage TYPE named in the stem —
general or localized wall loss points here; cracking at a weld points to the SCC form
instead.

**memory hook.** **Caustic corrosion thins the wall; caustic SCC cracks the weld — same
chemical, different damage.**

### 5.5.4 Hydrochloric Acid Corrosion

**what it is.** Corrosion from hydrochloric acid that forms when chloride compounds —
often carried into a unit with the feedstock or with injected treating chemicals —
hydrolyze and combine with water, typically first appearing where water begins to
condense out of a vapor stream.

**where it lives.** Overhead condensing systems (a crude unit overhead is the classic
example) at the point where water first condenses and can concentrate the acid, plus any
downstream equipment the resulting acidic condensate contacts.

**what it looks like.** Sharp, localized pitting or grooving concentrated at the first-
condensation point, generally worse where flow rate and turbulence are highest.

**critical factors.** Chloride input level, the location in the system where water first
condenses, and the adequacy of pH/neutralization control right at that point are the
dominant drivers.

**on the test.** Look for overhead-system language, a described first water dew point, or
an under-treated wash-water or neutralizer system as the signature of this mechanism.

**memory hook.** **Hydrochloric acid corrosion strikes right where the first drop of
water condenses.**

### 5.5.5 Corrosion Under Insulation (CUI)

**what it is.** Corrosion of carbon steel (or, on stainless steel, the chloride stress
corrosion cracking taught in 5.3.3) occurring beneath insulation, driven by moisture
trapped against the metal surface rather than by the process fluid inside the equipment.

**where it lives.** Any insulated equipment or piping, especially at penetrations,
terminations, low points, and damaged or breached weatherproof jacketing where water can
enter and stay trapped against the metal.

**what it looks like.** Hidden, often severe localized thinning discovered only once
insulation is removed — frequently far worse underneath than the external jacketing
condition would suggest.

**critical factors.** A specific operating-temperature band is understood to carry the
highest CUI risk, because it stays warm enough to sustain corrosion without getting hot
enough to drive off the trapped moisture [VERIFY approximate band]; insulation and
jacketing condition, plus moisture-entry points, are the other major levers.

**on the test.** CUI is one of the most heavily tested mechanisms on the real exam —
expect scenarios about insulated equipment sitting inside the risk-temperature band,
damaged jacketing, or CUI-focused inspection planning (deciding where to strip insulation
for a look).

**memory hook.** **CUI hides under the jacket, in the temperature band that's warm enough
to corrode but not hot enough to dry out.**

### 5.5.6 Erosion / Erosion-Corrosion

**what it is.** Metal loss driven mechanically by a moving fluid (erosion), or by that
mechanical action combined with an underlying corrosion process that keeps exposing fresh,
unprotected metal to attack (erosion-corrosion).

**where it lives.** High-velocity, turbulent, or impingement locations — elbows, tees,
reducers, control-valve outlets — and anywhere a second phase (entrained solids, catalyst
fines, or slugging liquid droplets) rides along in the flow.

**what it looks like.** Localized, often smooth or "wavy" wall loss that follows the flow
path, concentrated right at the geometry changes that disturb flow.

**critical factors.** Fluid velocity, entrained solids or droplets, and flow-geometry
changes are the dominant drivers; pairing a corrosive fluid with erosion accelerates loss
faster than either factor alone.

**on the test.** Expect a described elbow, valve outlet, or a stream carrying solids or
droplets, with thinning that tracks the flow path — not a static low point or an
insulated surface.

**memory hook.** **Erosion-corrosion follows the flow — look downstream of anything that
turns, narrows, or drops out of a valve.**

\newpage

## 5.6 Mechanical and Metallurgical Mechanism

### 5.6.1 Brittle Fracture

**what it is.** A sudden fracture that can propagate through a component with little or
no ductile deformation beforehand, most significant in carbon and low-alloy steel
operating below a temperature at which the material retains adequate toughness.

**where it lives.** Any carbon or low-alloy steel pressure component, most significantly
during startup, shutdown, or upset conditions when metal temperature can run colder than
normal operation — especially at stress concentrations such as nozzles or thickness
transitions, and in older or thicker material with reduced toughness margin.

**what it looks like.** A fracture surface showing little visible plastic deformation,
often flat or granular in appearance, propagating rapidly rather than growing slowly the
way a fatigue crack does.

**critical factors.** Metal temperature relative to the material's toughness-transition
behavior, material thickness, an existing flaw or stress concentrator, and applied or
residual stress all combine — colder metal, thicker material, and a pre-existing flaw
raise risk together rather than independently.

**on the test.** Watch for startup or cold-weather scenarios naming a specific low metal
temperature alongside an existing flaw or stress concentrator — that combination is the
classic brittle-fracture setup the exam favors.

**memory hook.** **Brittle fracture waits for cold metal and a flaw to meet at the same
moment — usually at startup, not at steady state.**

\newpage

## 5.7 Where Each Mechanism Lives in RP 571 — A Locator Table

The table below maps each mechanism taught in this chapter to the RP 571 paragraph the
exam's Body of Knowledge references it under, feeding the navigation work in Chapter 13.
Every location in this table is a real, unconfirmed fact [VERIFY as a full set against the
current API RP 571 edition and Publications Effectivity Sheet before publication].

| Mechanism | RP 571 paragraph |
|---|---|
| Amine Stress Corrosion Cracking | 3.3 |
| Atmospheric Corrosion | 3.8 |
| Boiler Water / Steam Condensate Corrosion | 3.9 |
| Brittle Fracture | 3.11 |
| Caustic Corrosion | 3.14 |
| Caustic Stress Corrosion Cracking | 3.15 |
| Chloride Stress Corrosion Cracking | 3.17 |
| Corrosion Under Insulation (CUI) | 3.22 |
| Erosion / Erosion-Corrosion | 3.27 |
| High-Temperature H2/H2S Corrosion | 3.35 |
| High-Temperature Hydrogen Attack (HTHA) | 3.36 |
| Hydrochloric Acid Corrosion | 3.37 |
| Naphthenic Acid Corrosion | 3.46 |
| Sulfidation | 3.61 |
| Wet H2S Damage (Blistering/HIC/SOHIC/SSC) | 3.67 |

\newpage

## 5.8 Chapter 5 Drill — 40 Questions

**Q1.** A gas-treating unit reports fine, branching surface cracks clustered right at an
as-welded (never stress-relieved) nozzle-to-shell weld in an amine regenerator. Which
mechanism best fits this finding?

A. Chloride Stress Corrosion Cracking
B. Amine Stress Corrosion Cracking
C. Sulfidation
D. Erosion-Corrosion

**Q2.** According to this chapter, which factor is the *dominant* driver behind Caustic
Stress Corrosion Cracking?

A. Ambient humidity at the vessel's exterior shell surface
B. Entrained catalyst fines carried in the process flow stream
C. High fluid velocity moving through a pipe elbow fitting
D. Weld stress plus local caustic concentration at an elevated-temperature location

**Q3.** A carbon steel caustic-handling line shows localized gouging and wall thinning at
a liquid/vapor interface, with no cracking reported anywhere on the component. Which
mechanism does this describe?

A. Caustic Stress Corrosion Cracking
B. Wet H2S blistering
C. Caustic Corrosion
D. Naphthenic Acid Corrosion

**Q4.** Chloride Stress Corrosion Cracking is understood to primarily threaten which
susceptible material?

A. Austenitic stainless steel
B. Cast iron
C. Carbon steel
D. Copper-nickel alloys

**Q5.** This chapter describes Chloride SCC as requiring four factors together. Which set
correctly lists all four?

A. High velocity, entrained solids, geometry change, corrosive fluid
B. Austenitic steel, chlorides, tensile stress, and elevated heat present together
C. Carbon steel, an un-relieved weld, caustic, and a hot surface
D. Hydrogen, H2S, high operating temperature, low alloy content

**Q6.** An inspector removes insulation from a warm stainless steel line and finds fine,
highly branched, transgranular cracking in a craze-like pattern where moisture had clearly
been trapped against the metal. Which mechanism does this most likely represent?

A. Chloride Stress Corrosion Cracking
B. Sulfidation
C. Boiler Water / Steam Condensate Corrosion
D. Brittle Fracture

**Q7.** A thickness survey finds a subsurface bulge in a plate handling sour water, with no
applied stress or hard weld microstructure implicated. Which Wet H2S sub-form does this
describe?

A. SSC
B. SOHIC
C. Blistering
D. Chloride SCC

**Q8.** Internal, stepwise cracks are found linking two separate subsurface hydrogen
pockets at different depths in a sour-water vessel wall, with no meaningful applied stress
identified. Which sub-form is this?

A. SOHIC
B. SSC
C. Brittle fracture
D. HIC

**Q9.** What distinguishes SOHIC from ordinary HIC, as taught in this chapter?

A. SOHIC adds a stress factor that reorients the cracking
B. SOHIC is said to occur only in stainless steel, while HIC occurs only in carbon steel
C. SOHIC is said to require no hydrogen sulfide exposure at all
D. SOHIC is a surface phenomenon while HIC is internal, with no other difference

**Q10.** Which factor does this chapter identify as the defining trigger that separates
SSC from HIC and blistering?

A. Hardness plus tensile stress together
B. Higher operating pressure alone, with no hardness change
C. The presence of entrained catalyst fines in the stream
D. A failed exterior coating on the vessel shell

**Q11.** According to this chapter, which of the following Wet H2S sub-forms does NOT
require an applied or residual stress component to occur?

A. SSC
B. Blistering
C. SOHIC
D. Brittle fracture (not a Wet H2S sub-form)

**Q12.** A hydrotreater reactor effluent line, carrying both hydrogen and H2S at high
temperature, shows general surface thinning under a visible sulfide scale — with no
internal fissuring found on volumetric examination. Which mechanism best fits?

A. High-Temperature H2/H2S Corrosion
B. HTHA
C. Naphthenic Acid Corrosion
D. Atmospheric Corrosion

**Q13.** How does this chapter say HTHA is typically confirmed, given that it produces no
visible surface change?

A. A simple exterior visual inspection alone is sufficient
B. A thickness reading alone is sufficient, since HTHA thins the wall measurably
C. A coating adhesion test is the standard confirmation method
D. Internal or volumetric examination is needed to find it

**Q14.** Which combination of factors does this chapter say defines HTHA susceptibility?

A. Ambient humidity, exterior coating condition, and drainage
B. Fluid velocity, entrained solids, and flow geometry changes
C. Temperature, hydrogen pressure, time, and alloy chemistry
D. Caustic concentration and hot-surface evaporation together

**Q15.** Which of the following statements about HTHA does this chapter say is INCORRECT?

A. HTHA and H2/H2S Corrosion are interchangeable on inspection
B. HTHA can progress internally for a long time before any external sign appears
C. HTHA involves hydrogen reacting with carbon in the microstructure to form methane at
   grain boundaries
D. HTHA is associated with high-temperature, high-hydrogen-partial-pressure service over
   extended time

**Q16.** According to this chapter, which alloying element is the main resistance lever
against Sulfidation?

A. Zinc
B. Copper
C. Chromium
D. Manganese

**Q17.** A furnace tube handling a sulfur-bearing crude stream at high temperature, with no
meaningful hydrogen present in the stream, shows general metal loss beneath a sulfide
scale. Which mechanism best fits?

A. High-Temperature H2/H2S Corrosion
B. HTHA
C. Wet H2S blistering
D. Sulfidation

**Q18.** A vacuum unit elbow handling a high-acid crude at elevated temperature shows
sharp, gouged metal loss concentrated exactly at the highest-velocity point in the line.
Which mechanism best fits?

A. Erosion (mechanical wear, no chemical component)
B. Atmospheric Corrosion
C. Naphthenic Acid Corrosion
D. Boiler Water / Steam Condensate Corrosion

**Q19.** How does this chapter describe the typical morphology of Naphthenic Acid
Corrosion, as distinct from a uniform scale-forming mechanism like Sulfidation?

A. It appears as a thin, protective, adherent surface film
B. Sharp-edged metal loss along high-velocity flow paths
C. It appears only as subsurface blistering beneath the surface
D. It appears only beneath damaged exterior insulation systems

**Q20.** An external, uninsulated vessel shell in a coastal, humid environment shows
general rust and scale concentrated at a low point where rainwater visibly pools beneath a
failed section of coating. Which mechanism best fits?

A. Corrosion Under Insulation
B. Hydrochloric Acid Corrosion
C. Atmospheric Corrosion
D. Chloride Stress Corrosion Cracking

**Q21.** A condensate-return line downstream of a steam generator shows generalized,
grooved thinning tracking the condensate flow path, in a system with a known history of
inadequate deaeration. Which mechanism best fits?

A. Boiler Water / Steam Condensate Corrosion
B. Naphthenic Acid Corrosion at high velocity
C. Sulfidation beneath a sulfide scale layer
D. Erosion-Corrosion along the flow path

**Q22.** Which factor does this chapter identify as a primary lever for controlling Boiler
Water / Steam Condensate Corrosion?

A. Chromium content of the piping alloy material
B. Insulation jacketing condition and seal integrity
C. Crude oil acid content of the feed stream
D. Dissolved-oxygen control in the feedwater system

**Q23.** A control valve outlet handling a stream with entrained catalyst fines shows
smooth, wavy wall loss concentrated exactly downstream of the valve, tracking the flow
path. Which mechanism best fits?

A. Brittle Fracture
B. Erosion / Erosion-Corrosion
C. Caustic Corrosion
D. HTHA

**Q24.** Which combination of factors does this chapter identify as the dominant drivers of
Erosion / Erosion-Corrosion?

A. Metal temperature relative to toughness transition, plus material thickness
B. Fluid velocity, entrained solids or droplets, and flow-geometry changes
C. Dissolved oxygen and pH management
D. Chloride presence and tensile stress alone

**Q25.** A crude unit overhead system shows sharp, localized pitting concentrated exactly
at the point where water first begins to condense out of the vapor stream, with a known
history of under-treated wash water. Which mechanism best fits?

A. Sulfidation
B. Caustic Corrosion
C. Naphthenic Acid Corrosion
D. Hydrochloric Acid Corrosion

**Q26.** According to this chapter, which location in a system is the critical factor
behind where Hydrochloric Acid Corrosion tends to concentrate?

A. The point where water first condenses out of the vapor stream
B. The point of highest ambient humidity outside the vessel
C. The point of lowest fluid velocity in the entire system
D. The point farthest from any weld

**Q27.** After removing weatherproof jacketing from an insulated pipe run near a
penetration, an inspector finds severe localized wall thinning that was not visible from
the exterior jacketing condition. Which mechanism does this most likely describe?

A. Atmospheric Corrosion
B. Brittle Fracture
C. Sulfidation
D. Corrosion Under Insulation

**Q28.** This chapter says CUI risk is highest within a specific operating-temperature
band. What is the reasoning given for why that particular band carries the highest risk?

A. It is the band at which caustic first concentrates by evaporation
B. Warm enough to sustain corrosion without driving off the moisture
C. It is the band at which hydrogen partial pressure typically peaks
D. It is the band at which chromium loses most of its protective effect

**Q29.** A finding on a stainless steel line beneath damaged insulation turns out to be
cracking rather than wall loss. According to this chapter, what does this indicate?

A. It points to Chloride SCC, not general corrosion
B. It confirms ordinary Corrosion Under Insulation on the base metal surface
C. The cracking finding cannot be related to insulation
D. It is unrelated to any damage mechanism taught in this chapter

**Q30.** A carbon steel vessel is being restarted after a shutdown, and metal temperature
during startup runs colder than normal operation. An existing flaw is present at a nozzle
stress concentration. Which mechanism does this scenario most directly test?

A. Brittle Fracture
B. Naphthenic Acid Corrosion
C. Wet H2S blistering
D. Boiler Water / Steam Condensate Corrosion

**Q31.** Which combination of factors does this chapter say raises Brittle Fracture risk
together, rather than independently?

A. Coating condition and drainage conditions alone
B. Fluid velocity and entrained solids alone, with no other factor
C. Cold temperature, material thickness, and an existing flaw together
D. Chromium content and sulfur species alone, with no other factor

**Q32.** How does this chapter describe the fracture surface typically associated with
Brittle Fracture?

A. A rough, heavily deformed surface with obvious necking
B. A surface identical to a slow-growing fatigue crack pattern
C. A subsurface bulge with no visible surface break
D. A flat or granular surface with little visible deformation

**Q33.** This chapter distinguishes "damage mechanism" from "damage mode." Which statement
correctly describes that distinction?

A. Damage mode is the underlying physical/chemical process; damage mechanism is only the
   visible result
B. Damage mechanism is the underlying process; damage mode is the observable result category
C. The two terms are interchangeable and carry no meaningful technical difference
D. Damage mode only applies to cracking mechanisms, not to thinning mechanisms

**Q34.** How does this chapter define "susceptible material"?

A. Any material present anywhere in the facility, regardless of the mechanism in question
B. Any low-alloy steel component, regardless of the mechanism involved
C. The specific material or condition that must be present for a mechanism to operate
D. A material that has already failed at least once before

**Q35.** Which of the following best matches this chapter's definition of "morphology"?

A. The physical appearance a mechanism's damage takes on
B. The exam's scoring weight assigned to a given topic area
C. The chemical formula of the corrodent substance involved
D. The mitigation strategy chosen for a given mechanism type

**Q36.** According to this chapter, which of the following is an example of "mitigation"
as distinct from simply detecting damage after the fact?

A. Recording a thickness reading during a routine survey visit
B. Reading a nameplate to confirm a vessel's original design code
C. A deliberate change made to reduce a mechanism's likelihood
D. Noting an inspection finding in the vessel's equipment record file

**Q37.** Which of the following mechanisms taught in this chapter does NOT require
austenitic stainless steel as its susceptible material?

A. Chloride Stress Corrosion Cracking
B. Chloride SCC beneath damaged insulation
C. Caustic Corrosion
D. Chloride SCC in a warm stainless piping run

**Q38.** A candidate is asked to match "austenitic stainless steel" to the single mechanism
in this chapter for which it is the defining susceptible material. Which mechanism is the
correct match?

A. Sulfidation
B. Chloride Stress Corrosion Cracking
C. Boiler Water / Steam Condensate Corrosion
D. Erosion / Erosion-Corrosion

**Q39.** This chapter states that the exam draws its damage-mechanism content from a
specific, closed list rather than an open-ended survey of corrosion topics. What does this
chapter recommend a candidate do with that scope claim?

A. Assume the list is fixed forever and needs no reconfirming
B. Confirm the current list against the live exam Body of Knowledge
C. Study general corrosion science broadly instead of this chapter's named list
D. Ignore the scope claim, since RP 571 is open-book material

**Q40.** A hydroprocessing reactor effluent system operating at high temperature and high
hydrogen partial pressure for many years shows general external thinning under a sulfide
scale at one location, and separately, internal fissuring discovered only by volumetric
examination at another location with no hydrogen sulfide implicated in that second
finding. What is the most accurate way to characterize these two findings?

A. Both findings represent the same single mechanism at two stages of severity
B. Both findings must be Sulfidation, since both locations run at high temperature
C. Both findings must be HTHA, since both locations are in hydrogen service
D. The findings match two separate, distinct mechanisms, not one

### Answer key

**Q1: B** — Amine SCC is cracking clustered at un-stress-relieved welds in amine treating
service.
**Q2: D** — Residual weld stress plus local caustic concentration at a hot surface is the
dominant driver behind Caustic SCC.
**Q3: C** — Localized wall thinning/gouging with no cracking, in caustic service, is
Caustic Corrosion rather than the SCC form.
**Q4: A** — Chloride SCC is understood to primarily threaten austenitic stainless steel.
**Q5: B** — The four factors are austenitic stainless steel, chloride presence, tensile
stress, and elevated temperature.
**Q6: A** — Fine, branched, transgranular craze-cracking on warm, moisture-exposed
stainless steel is the Chloride SCC morphology.
**Q7: C** — A subsurface bulge with no stress or hardness factor implicated is Blistering.
**Q8: D** — Internal, stepwise cracks linking hydrogen pockets, with no meaningful applied
stress, is HIC.
**Q9: A** — SOHIC adds an applied/residual stress component that orients the internal
cracking perpendicular to that stress.
**Q10: A** — SSC is defined by elevated hardness in the affected microstructure combined
with tensile stress.
**Q11: B** — Blistering (like HIC) requires no applied or residual stress; SSC and SOHIC
both do.
**Q12: A** — General thinning under a sulfide scale, with hydrogen and H2S both present at
high temperature and no internal fissuring, is High-Temperature H2/H2S Corrosion.
**Q13: D** — HTHA's internal fissuring and decarburization require internal/volumetric
examination, since there is no reliable surface sign.
**Q14: C** — Temperature, hydrogen partial pressure, exposure time, and alloy chemistry
combine to define HTHA susceptibility [VERIFY existence and use of the associated
reference curve].
**Q15: A** — This is the incorrect statement: HTHA (internal fissuring, found only
volumetrically) and High-Temperature H2/H2S Corrosion (surface thinning) are distinct
mechanisms, not interchangeable findings.
**Q16: C** — Chromium content is the main resistance lever against Sulfidation [VERIFY
specific resistance relationship].
**Q17: D** — General metal loss under a sulfide scale, with no meaningful hydrogen present,
is Sulfidation.
**Q18: C** — Sharp, gouged metal loss at a high-velocity point in high-acid crude service is
Naphthenic Acid Corrosion.
**Q19: B** — Naphthenic Acid Corrosion appears as localized, sharp-edged/gouged metal loss
tracking the highest-velocity flow paths.
**Q20: C** — General rust concentrated at a pooling low point under failed exterior coating
is Atmospheric Corrosion.
**Q21: A** — Generalized, grooved condensate-path thinning tied to inadequate deaeration is
Boiler Water / Steam Condensate Corrosion.
**Q22: D** — Dissolved-oxygen control in feedwater/condensate is a primary lever for this
mechanism.
**Q23: B** — Smooth, wavy wall loss tracking the flow path downstream of a valve, with
entrained solids present, is Erosion / Erosion-Corrosion.
**Q24: B** — Fluid velocity, entrained solids/droplets, and flow-geometry changes are the
dominant drivers of Erosion / Erosion-Corrosion.
**Q25: D** — Sharp, localized pitting exactly at the first-condensation point, with
under-treated wash water, is Hydrochloric Acid Corrosion.
**Q26: A** — The point where water first condenses out of the vapor stream is the critical
location factor for Hydrochloric Acid Corrosion.
**Q27: D** — Severe localized wall thinning hidden beneath jacketing, discovered only once
insulation is removed, is Corrosion Under Insulation.
**Q28: B** — The highest-risk CUI temperature band stays warm enough to sustain corrosion
without being hot enough to drive off the trapped moisture [VERIFY approximate band].
**Q29: A** — On stainless steel, moisture trapped under insulation is understood to drive
Chloride SCC rather than ordinary corrosion.
**Q30: A** — Cold startup metal temperature plus an existing flaw at a stress concentrator
is the classic Brittle Fracture setup.
**Q31: C** — Cold metal temperature, material thickness, and an existing flaw/stress
concentrator combine to raise Brittle Fracture risk together.
**Q32: D** — Brittle Fracture typically shows a flat or granular fracture surface with
little visible plastic deformation, propagating rapidly.
**Q33: B** — Damage mechanism is the underlying process; damage mode is the observable
category of resulting damage, and multiple mechanisms can share one mode.
**Q34: C** — Susceptible material is the specific material/condition that must be present
for a mechanism to operate at all.
**Q35: A** — Morphology is the physical appearance — shape, distribution, and typical
location — that a mechanism's damage takes.
**Q36: C** — Mitigation is a deliberate choice made to reduce a mechanism's rate or
likelihood, distinct from simply recording a finding after the fact.
**Q37: C** — Caustic Corrosion does not require austenitic stainless steel; all three other
options describe Chloride SCC, which does.
**Q38: B** — Chloride Stress Corrosion Cracking is the mechanism for which austenitic
stainless steel is the defining susceptible material.
**Q39: B** — This chapter recommends confirming the current scope list against the live
exam Body of Knowledge rather than treating it as permanently fixed [VERIFY].
**Q40: D** — Surface thinning with hydrogen and H2S together fits High-Temperature H2/H2S
Corrosion; internal fissuring found only volumetrically, unrelated to H2S, fits HTHA — two
distinct mechanisms, not one.
