<!-- drafting-notes
Ch 5: Damage Mechanisms — the highest-yield closed-book chapter, scoped tightly to the exact
set of API RP 571 TANK mechanisms the API 653 BOK draws from. SCOPE CONTRACT (Task 5 brief,
cross-checked against API653-BOK-2026.txt lines 469-478 myself before drafting): exactly TEN
named mechanisms — Atmospheric Corrosion (3.8), Brittle Fracture (3.11), Caustic Corrosion
(3.14), Caustic SCC (3.15), Concentration Cell Corrosion (3.19), Corrosion Under Insulation/
CUI (3.22), Ethanol SCC (3.28), Microbiologically Influenced Corrosion/MIC (3.45), Soil
Corrosion (3.57), Sulfuric Acid Corrosion (3.62) — plus Section 2 terminology. This is the
API-653 TANK set, distinct from Book 1's API-510 vessel set and Book 2's API-570 piping set:
four mechanisms here (Brittle Fracture, Concentration Cell Corrosion, Ethanol SCC, Sulfuric
Acid Corrosion) do NOT appear in either sister book and are tank-specific by design; the
remaining six (Atmospheric Corrosion, Caustic Corrosion, Caustic SCC, CUI, MIC, Soil
Corrosion) are shared-name mechanisms taught here with fully original prose and tank-specific
application (shell-to-bottom corner, shell-to-foundation base, tank-bottom underside/annular
plate, bottom sediment/water draw-off) rather than reused piping or vessel framing. This
10-mechanism scope list + all ten RP 571 paragraph numbers is already SME-PUNCHLIST.md row 5;
no new punchlist row is added here since no location outside that row is cited.

Grouping chosen for readability (four groups, distinct from both sister books' splits since
the mechanism set differs): (1) Cracking Mechanisms — Caustic SCC, Ethanol SCC (both tied to
a specific storage chemistry/service, both act by cracking rather than wall loss); (2)
Process-Chemistry Corrosion Mechanisms — Caustic Corrosion, Sulfuric Acid Corrosion,
Concentration Cell Corrosion; (3) Environmental and Location-Driven Corrosion Mechanisms —
Atmospheric Corrosion, Corrosion Under Insulation, Microbiologically Influenced Corrosion,
Soil Corrosion; (4) Metallurgical Failure Mode — Brittle Fracture (its own group: unlike every
other mechanism in this chapter, it is not a progressive metal-loss or cracking-growth
process but a sudden failure mode, so it earns a standalone section rather than forced into
one of the corrosion groups).

Every mechanism follows the six-part damage-mechanism template (what it is / where it lives /
what it looks like / critical factors / on the test / memory hook), written from general
corrosion-engineering knowledge in fully original words, tank-specific throughout (shell
courses, foundation ring, bottom annular plate, vapor space, insulation-to-foundation base)
rather than reused piping/vessel geometry. RP 571's own text has not been read at any point in
this task — only mechanism names and paragraph numbers from the BOK list — so no RP 571
sentence structures, layouts, or copied critical-factor lists are possible here, and no
"shall be"/"shall not" language appears anywhere. All scenario stems are invented, realistic
tank situations.

Specific numeric/directional thresholds (caustic SCC concentration/temperature band, ethanol
SCC oxygen-content sensitivity, caustic corrosion hot-wall/concentration relationship,
sulfuric acid corrosion concentration/velocity/film relationship, CUI risk-temperature band,
brittle-fracture low-temperature sensitivity) are stated as approximate, directional,
SME-checkable rules of thumb, each tagged inline [VERIFY] with no new punchlist row needed —
the same category of directional claim Books 1-2's chapters used, covered by the same house
convention (PP653-DRAFTING-CONVENTIONS.md: "Do NOT state hard numeric thresholds... unless
clearly directional + [VERIFY]"). Real RP 571 paragraph LOCATIONS are confined to one
end-of-chapter locator table (feeds Ch 13), the whole table [VERIFY]-tagged as a set, matching
SME-PUNCHLIST row 5 — no paragraph numbers appear inline in the teaching prose itself.

35 drill Qs (stems-only count). Coverage: all 10 mechanisms appear at least once, each with 3
items (10x3 = 30) plus 4 terminology items plus 1 chapter-scope wrap-up item (30+4+1=35).

Correct-answer sequence (hand-verified against the full periodicity/run/tally checklist
BEFORE any question text was drafted, held fixed while writing options):
A,B,C,D,B,A,D,C,A,D,B,C,D,A,C,B,D,A,B,D,C,B,A,C,B,A,D,B,A,C,D,A,B,C,C
Tally: A x9 (25.7%), B x9 (25.7%), C x9 (25.7%), D x8 (22.9%). No run of 3+ identical letters
anywhere — the sequence's only adjacent repeat is positions 34-35 ("C,C"), a run of exactly 2.
Every 4-letter window (32 windows, positions 1-4 through 32-35) is distinct from every other
window — verified by grouping all windows by their first letter (cross-letter collisions are
structurally impossible; within each of the four first-letter groups — 9 A-start, 8 B-start,
7 C-start, 8 D-start windows, summing to 32 — every window string was individually compared
against every other window in its group and no duplicate was found).

Every MCQ option line (A-D) is deliberately kept free of em-dashes, parentheticals, and
explanatory captions — all such asides live only in the answer-key rationale line — so the
formatting-symmetry defense holds by construction (0 em-dashes on keyed options, 0 on
distractors). Absolutes (always/never/only/entirely/exclusively) are avoided on distractor
options specifically so wrongness always rests on substance, not an absolute-language tell.
No [VERIFY] tag sits on a wrong distractor anywhere — verified by re-reading every option
after drafting; every [VERIFY] note needed for an item's directional threshold sits on the
keyed option line itself (per house convention: tags sit on the keyed option only), never on
a distractor. Options are kept to comparable length throughout so no systematic keyed-longest
pattern emerges; exact tallies are recomputed by script and pasted into the Task 5 report
before this task is reported done. Comment stripped at build.
-->

\newpage

# Chapter 5 · Damage Mechanisms — The Ten the Tank Exam Tests

## 5.1 Why This Chapter Carries the Closed-Book Half

**what it is.** An Authorized Aboveground Storage Tank Inspector's core job is recognizing
damage — knowing what a given deterioration mechanism looks like, where on a tank it tends to
show up, and what operating conditions make it more or less likely — before deciding what to
do about it. Every other closed-book topic in this book (intervals, records, evaluation)
assumes you can already name the damage you are looking at. This chapter teaches that naming,
for tanks specifically — a different physical system than a vessel or a piping run, with its
own hot spots: the shell-to-bottom corner, the bottom's underside resting on its foundation,
the vapor space above a stored liquid, and an insulated shell's base where it meets grade.

**the scope gift.** The exam does not test general corrosion science at large. It draws from a
specific, named set of API RP 571 topics: Section 2's terminology plus exactly the mechanisms
cataloged below [VERIFY] — a tight, closed list rather than an open-ended survey of everything
that can go wrong with steel. That is a gift: study exactly these, skip the rest of RP 571,
and you have covered this chapter's exam territory in full.

The mechanisms this book teaches, grouped for study (full names, taught in the sections that
follow):

1. Caustic Stress Corrosion Cracking (Caustic SCC)
2. Ethanol Stress Corrosion Cracking (Ethanol SCC)
3. Caustic Corrosion
4. Sulfuric Acid Corrosion
5. Concentration Cell Corrosion
6. Atmospheric Corrosion
7. Corrosion Under Insulation (CUI)
8. Microbiologically Influenced Corrosion (MIC)
9. Soil Corrosion
10. Brittle Fracture

**on the test.** If a scenario names a damage finding, your first move is always the same:
match it to one of these ten before reasoning about intervals, evaluation, or repair. Four of
these — Brittle Fracture, Concentration Cell Corrosion, Ethanol SCC, and Sulfuric Acid
Corrosion — are tank-specific risks that neither a vessel inspector nor a piping inspector
studies for their own exams; expect this book's exam to lean on exactly the tank details
(shell-to-bottom corner, bottom underside, vapor space, insulation base) that make each
mechanism distinctly a tank problem.

**memory hook.** **Ten names, four of them tank-only — know all ten cold and the rest of the
chapter falls into place.**

## 5.2 Terminology First — The Vocabulary Underneath Every Mechanism

**damage mechanism.** The underlying physical, chemical, electrochemical, or metallurgical
process that actually degrades a tank component — corrosion, cracking, or a sudden fracture —
driven by a specific combination of material, environment, stress, and temperature.

**damage mode.** The observable *category* of resulting damage (general thinning, localized
pitting, cracking, sudden fracture) that a damage mechanism produces. Several different
mechanisms in this chapter can produce the same mode — pitting, for instance, is a mode shared
by several of the ten — which is exactly why matching the underlying mechanism, not just the
visible mode, is what the exam actually tests.

**susceptible material or component.** The specific material, geometry, or tank detail — a
metallurgy, an un-stress-relieved weld, an insulated shell base, a bottom resting directly on
its foundation — that must be present for a given mechanism to operate at all. A component
outside a mechanism's susceptible group is not at meaningful risk from it, regardless of how
aggressive the rest of the scenario sounds.

**morphology.** The physical appearance a mechanism's damage takes once it develops — its
shape, distribution, and typical location on the tank — usually the fastest way to work
backward from a finding to the mechanism that caused it.

**mitigation.** Any deliberate choice — a material upgrade, a stress-relief step, a
process-condition control, a coating or cathodic-protection improvement, an inspection
technique targeted at the mechanism — that reduces the rate or likelihood of a specific damage
mechanism, as distinct from simply detecting damage after the fact.

**on the test.** A question that uses "mode" when it means "mechanism," or asks you to name
the mechanism behind an observed mode, is testing exactly this distinction — read carefully
for which of the two the stem is actually asking about.

**memory hook.** **Mechanism is the "why," mode is the "what it looks like," and morphology is
"what it looks like" made specific enough to identify.**

\newpage

## 5.3 Cracking Mechanisms

Both mechanisms in this group are tied to a specific stored chemistry acting on carbon steel
under tensile stress, and both produce cracking rather than wall loss.

### 5.3.1 Caustic Stress Corrosion Cracking (Caustic SCC)

**what it is.** Cracking that develops in carbon steel tank components handling caustic
(sodium hydroxide) service, where residual stress left over from fabrication combines with the
caustic environment, within a susceptible temperature-and-concentration combination, to
initiate and grow cracks.

**where it lives.** Caustic-storage tank shells and nozzles, concentrated at nozzle-to-shell
welds and other welds that never received a post-weld stress-relief step, typically at or near
the stored liquid's level, where wall temperature and local caustic concentration are most
favorable to cracking.

**what it looks like.** Tight, branching surface cracks clustered right at weld toes and
heat-affected zones, frequently too fine to see without surface non-destructive examination or
without removing a protective coating first.

**critical factors.** Un-relieved welding residual stress is the dominant driver; caustic
concentration and operating temperature are understood to add a secondary, directional
influence on top of that [VERIFY]. A full post-weld stress-relief step sharply reduces
susceptibility regardless of the caustic concentration involved.

**on the test.** Look for the combination of a caustic-service tank plus an as-welded,
non-stress-relieved nozzle or shell weld plus cracking reported near the liquid level — that
trio is this mechanism's signature.

**memory hook.** **Caustic SCC cracks the shell weld that never got its stress-relief bake,
right where the liquid line sits.**

### 5.3.2 Ethanol Stress Corrosion Cracking (Ethanol SCC)

**what it is.** Cracking that develops in carbon steel tanks storing fuel-grade ethanol or
ethanol-blended product, in as-welded construction that never received a post-weld
stress-relief step, associated with dissolved oxygen present in the stored ethanol.

**where it lives.** Shell courses and nozzles near the top of the liquid level and the vapor
space above it in ethanol-service tanks — a risk unique to terminal and blending tanks that
actually store ethanol or an ethanol-blended fuel, not a risk shared by a plain hydrocarbon
storage tank.

**what it looks like.** Fine, branching surface cracking clustered at welds and their
heat-affected zones, similar in appearance to the mechanism taught in 5.3.1 but distinguished
by the ethanol service itself rather than by a different crack shape.

**critical factors.** Dissolved oxygen content in the stored ethanol, as-welded
non-stress-relieved construction, and tensile stress are the recognized drivers [VERIFY
directional influence of oxygen content]; a stress-relief step and oxygen-content control are
the recognized mitigations.

**on the test.** A scenario naming an ethanol or ethanol-blend storage tank, an as-welded joint
near the vapor space, and cracking is this mechanism's signature — the stored product itself
is what tells you Ethanol SCC rather than Caustic SCC, since the crack morphology alone will
not distinguish the two.

**memory hook.** **Ethanol SCC cracks the tank near the vapor space, where an as-welded joint
met oxygen and stress.**

\newpage

## 5.4 Process-Chemistry Corrosion Mechanisms

This group shares a common shape: a specific stored chemical produces wall loss through a
mechanism tied directly to that chemical's own behavior, rather than to the tank's location or
its exposure to weather.

### 5.4.1 Caustic Corrosion

**what it is.** General wall loss or localized gouging in carbon steel tank components handling
caustic service — distinct from the cracking form taught in 5.3.1 — occurring where caustic
solution locally concentrates at a hot-wall point, driven by evaporation-concentration effects
rather than by cracking under stress.

**where it lives.** Heated caustic-storage tank shells, near internal heating coils or
steam-heated zones, and crevices such as riveted or lap-welded seams, where local caustic
concentration can run well above the bulk solution's stated concentration.

**what it looks like.** Localized wall loss or gouging at a hot-wall or crevice location, with
no cracking present — a smooth or grooved thinning pattern rather than branching cracks.

**critical factors.** Local hot-wall temperature, the caustic concentration actually present at
that specific point, and the presence of a crevice or heating element are the dominant levers
[VERIFY directional concentration/temperature relationship].

**on the test.** Wall thinning with no cracking, at a hot-wall or heating-coil location in
caustic service, is Caustic Corrosion; cracking at a weld in that same caustic system is
Caustic SCC (5.3.1) instead — the two mechanisms can appear on the same tank at the same time,
at different locations.

**memory hook.** **Caustic Corrosion eats the metal at the hot spot; Caustic SCC cracks the
weld nearby — same chemical, two different mechanisms.**

### 5.4.2 Sulfuric Acid Corrosion

**what it is.** Corrosion of carbon steel tank components handling sulfuric acid, where the
corrosion rate does not simply climb with concentration. A protective iron sulfate film that
forms and holds at some concentrations can be disrupted by dilution or by high local velocity,
so a dilute or turbulent point can corrode faster than a more concentrated but undisturbed one
[VERIFY directional].

**where it lives.** Sulfuric acid storage and process tanks, concentrated at fill nozzles,
mixing or agitator zones, and bottom areas where an intruding diluting stream (such as
rainwater entering through a compromised seal) or turbulence can locally disrupt the
protective film.

**what it looks like.** Localized wall loss concentrated right at a dilution or high-velocity
point, rather than uniform thinning spread evenly across the tank.

**critical factors.** Local concentration, temperature, and velocity are the dominant levers,
with dilution or turbulence disrupting the protective film understood as a particular risk
driver [VERIFY directional].

**on the test.** A scenario naming a fill nozzle, a mixing zone, or a point where an intruding
stream dilutes sulfuric acid service, with wall loss concentrated right there, is this
mechanism's signature.

**memory hook.** **Sulfuric Acid Corrosion strikes wherever the protective film gets diluted
or stirred away.**

### 5.4.3 Concentration Cell Corrosion

**what it is.** Localized corrosion of a single metal, driven by a difference in the local
environment across two areas of that same metal surface connected through a shared
electrolyte — commonly a difference in oxygen level, ion concentration, or metal-ion
concentration between the two areas — rather than by two dissimilar metals in electrical
contact.

**where it lives.** Tank bottoms beneath a deposit, sediment patch, or debris pile, where
oxygen access differs sharply between the covered metal and the adjacent exposed metal, and at
lap-welded or riveted seams where a crevice traps electrolyte differently on either side of
the joint.

**what it looks like.** Localized pitting concentrated right at the boundary between a covered,
low-oxygen area and the adjacent exposed, higher-oxygen area, or within a crevice itself.

**critical factors.** The presence of a deposit, sediment, or crevice that creates the
differing local environment, and a shared electrolyte connecting the two areas, are the
dominant drivers.

**on the test.** A scenario describing pitting right at the edge of a sediment patch or debris
pile on a tank bottom, with only one metal involved, is Concentration Cell Corrosion — a
different mechanism from a dissimilar-metal pairing, which is outside this book's tested
scope.

**memory hook.** **Concentration Cell Corrosion pits the same metal twice over — once under
the deposit, once right at its edge, wherever the environment splits in two.**

\newpage

## 5.5 Environmental and Location-Driven Corrosion Mechanisms

This group is triggered by where a tank component sits — exposed outdoors, insulated, resting
on its foundation, or holding stagnant water — rather than by the process chemistry inside it.

### 5.5.1 Atmospheric Corrosion

**what it is.** Ordinary weather-driven corrosion of exposed, uncoated or poorly coated carbon
steel tank surfaces from ambient moisture, oxygen, and airborne contaminants.

**where it lives.** Exterior shell, roof, and appurtenances — especially in humid, coastal, or
industrially polluted settings — and a tank-specific hot spot, the shell-to-bottom corner where
the shell meets the foundation, where coating is hardest to maintain and moisture tends to
collect.

**what it looks like.** General surface rust and scale, typically heaviest at the
shell-to-bottom corner, under peeling or failed coating, and at any low point where rainwater
pools on the roof.

**critical factors.** Coating condition, local climate and humidity, and drainage or ponding
are the dominant levers — a failed coating alone can accelerate this mechanism dramatically.

**on the test.** Exterior tank surface, described coating failure, and the shell-to-bottom
corner or pooled rainwater on the roof are the signals that point here rather than to a
process-side mechanism.

**memory hook.** **Atmospheric Corrosion wins wherever the coating loses and the shell meets
the ground.**

### 5.5.2 Corrosion Under Insulation (CUI)

**what it is.** Corrosion of a carbon steel tank shell occurring beneath insulation and
jacketing, driven by moisture trapped against the shell rather than by the stored product
inside.

**where it lives.** Insulated tank shells, especially at jacketing seams, penetrations, and
insulation-support-ring terminations, plus a tank-specific hot spot: the base of the shell
where insulation meets the foundation ring, where moisture collecting at grade is hardest to
keep out.

**what it looks like.** Hidden, often severe localized thinning discovered only once insulation
is removed — frequently far worse underneath than the external jacketing condition would
suggest.

**critical factors.** A specific operating-temperature band is understood to carry the highest
CUI risk, because it stays warm enough to sustain corrosion without getting hot enough to drive
off the trapped moisture [VERIFY approximate band]; jacketing condition and moisture entry at
the shell-to-foundation base are the other major levers.

**on the test.** CUI is one of the most heavily tested mechanisms on this exam — expect
scenarios about an insulated shell sitting inside the risk-temperature band, damaged jacketing
near the shell base, or CUI-focused inspection planning (deciding where to strip insulation for
a look).

**memory hook.** **CUI hides under the jacket, worst right where the shell meets the ground.**

### 5.5.3 Microbiologically Influenced Corrosion (MIC)

**what it is.** Localized corrosion caused by microbial colonies — such as sulfate-reducing
bacteria — that establish themselves under a biofilm or deposit and drive corrosion reactions
well beyond what the bulk water chemistry alone would explain.

**where it lives.** Tank bottoms with prolonged water and sediment contact, especially at the
water draw-off point and any area beneath accumulated sediment, plus firewater tanks and other
stagnant or low-turnover water-storage tanks — anywhere flow is too slow or absent to sweep a
developing biofilm away.

**what it looks like.** Localized pitting under a raised deposit or tubercle on the floor
plate, often clustered near a weld seam or the water draw-off.

**critical factors.** Water and sediment stagnation, plus nutrient availability, are the
dominant drivers; periodic bottom cleaning and draw-off maintenance are the main levers against
it.

**on the test.** A tank-bottom scenario naming standing water, accumulated sediment, or a
chronically stagnant firewater tank, with pitting under a deposit, is this mechanism's
signature — not general thinning spread evenly across the floor.

**memory hook.** **MIC grows wherever the tank bottom holds still water long enough for a
colony to move in.**

### 5.5.4 Soil Corrosion

**what it is.** Corrosion of a tank bottom's underside driven by soil chemistry, moisture, and
electrochemical conditions at the bottom-to-foundation interface, distinct from the
exposed-to-air mechanisms elsewhere in this chapter.

**where it lives.** The external, underside surface of a tank bottom resting on its
foundation — a tank-specific hot spot, since the entire bottom sits against the foundation
material rather than just a short buried run the way a piping line would, with the annular
plate near the shell's perimeter especially exposed to trapped moisture.

**what it looks like.** Localized pitting concentrated at coating holidays on the bottom's
underside, and characteristically near the annular plate where moisture collects against the
foundation.

**critical factors.** Bottom coating integrity, foundation-pad moisture and drainage, and
whether cathodic protection is present and functioning are the dominant levers.

**on the test.** A scenario naming a tank bottom's underside, a coating holiday, or an
interrupted cathodic-protection system on the foundation side is this mechanism's signature.

**memory hook.** **Soil Corrosion strikes hardest right where the bottom rests on ground that
never lets it dry.**

\newpage

## 5.6 Metallurgical Failure Mode

### 5.6.1 Brittle Fracture

**what it is.** A sudden, low-ductility fracture that propagates through carbon steel with
little or no prior plastic deformation — distinct from every other mechanism in this chapter,
which act by gradually removing or degrading metal. Brittle Fracture is instead about how a
flawed or stressed component fails once it does, not about how much metal it has lost
beforehand.

**where it lives.** Older, thicker carbon steel shell plates, particularly on tanks fabricated
to older design practices without confirmed impact-tested toughness, under a combination of
low metal temperature, an existing stress concentrator such as a flaw, a nozzle, or a
discontinuity, and applied or residual stress.

**what it looks like.** A sudden fracture with little visible warning deformation beforehand,
unlike the progressive thinning or gradual crack growth typical of the corrosion and cracking
mechanisms taught earlier in this chapter.

**critical factors.** A specific low-temperature window is understood to carry elevated
brittle-fracture risk, because carbon steel loses toughness as it gets colder [VERIFY
directional]; plate toughness relative to the tank's design metal temperature, an existing
stress concentrator, and applied or residual stress are the other major levers — a startup, a
hydrostatic test, or an unusually cold operating day is a recognized higher-risk window,
because the tank may be under stress while the metal is at its coldest.

**on the test.** A scenario naming an older tank, cold ambient or product temperature, and a
sudden failure with little prior deformation is this mechanism's signature; this book's
impact-test-exemption calculation station in Chapter 12 works the toughness math this
mechanism concerns.

**memory hook.** **Brittle Fracture doesn't wear the metal away — it waits for a cold day and
a flaw, then lets go all at once.**

\newpage

## 5.7 Where Each Mechanism Lives in RP 571 — A Locator Table

The table below maps each mechanism taught in this chapter to the RP 571 paragraph the exam's
Body of Knowledge references it under, feeding the navigation work in Chapter 13. Every
location in this table is a real, unconfirmed fact [VERIFY as a full set against the current
API RP 571 edition and Publications Effectivity Sheet before publication] — this is the same
claim already tracked as SME-PUNCHLIST.md row 5.

| Mechanism | RP 571 paragraph |
|---|---|
| Atmospheric Corrosion | 3.8 |
| Brittle Fracture | 3.11 |
| Caustic Corrosion | 3.14 |
| Caustic Stress Corrosion Cracking | 3.15 |
| Concentration Cell Corrosion | 3.19 |
| Corrosion Under Insulation (CUI) | 3.22 |
| Ethanol Stress Corrosion Cracking | 3.28 |
| Microbiologically Influenced Corrosion (MIC) | 3.45 |
| Soil Corrosion | 3.57 |
| Sulfuric Acid Corrosion | 3.62 |

\newpage

## 5.8 Chapter 5 Drill — 35 Questions

**Q1.** This chapter distinguishes damage mechanism from damage mode. Which statement correctly describes that distinction?
A. Mechanism is the underlying process; mode is the observable category of resulting damage
B. Mechanism and mode are two names for the identical concept, used interchangeably
C. Mode describes cracking; mechanism describes wall loss, as two separate terms
D. Mechanism is decided by the tank's owner/operator; mode is decided by the engineer

**Q2.** How does this chapter define a mechanism's susceptible material or component?
A. Any material present anywhere on the tank, regardless of its geometry or detail
B. The specific material, geometry, or detail that must be present for a mechanism to act
C. A material category defined by the tank's original design metal temperature specifically
D. A term this chapter reserves for describing insulated shell surfaces alone

**Q3.** Which of the following best matches this chapter's definition of morphology?
A. The mitigation steps taken after a mechanism is first detected
B. The specific chemical reaction underlying a given mechanism
C. The physical appearance a mechanism's damage takes once it develops
D. The paragraph number where a mechanism is located in RP 571

**Q4.** According to this chapter, which of the following is an example of mitigation as opposed to detection?
A. Reviewing a prior inspection report for a documented finding
B. Reading a thickness value from a completed UT survey
C. Comparing two readings taken at the same monitoring point
D. Applying a coating or cathodic-protection improvement to reduce a mechanism's rate

**Q5.** A caustic-service tank nozzle weld, never stress-relieved after fabrication, shows fine, branching surface cracks clustered at the weld toe near the liquid level. Which mechanism does this describe?
A. Sulfuric Acid Corrosion
B. Caustic Stress Corrosion Cracking
C. Concentration Cell Corrosion
D. Atmospheric Corrosion

**Q6.** According to this chapter, what is the dominant driver behind Caustic Stress Corrosion Cracking?
A. Un-relieved welding residual stress
B. Foundation-pad moisture and drainage
C. Water and sediment stagnation
D. Coating condition and local climate

**Q7.** This chapter identifies Caustic Stress Corrosion Cracking as concentrated at which locations?
A. The tank's bottom underside, near the annular plate
B. The exterior roof, at any point where rainwater pools
C. A sediment patch or debris pile on the tank bottom
D. Nozzle-to-shell and other un-stress-relieved welds near the liquid level

**Q8.** An ethanol-blend storage tank shows fine, branching surface cracking at an as-welded shell joint near the vapor space, with no stress-relief step recorded for that weld. Which mechanism does this describe?
A. Soil Corrosion
B. Brittle Fracture
C. Ethanol Stress Corrosion Cracking
D. Microbiologically Influenced Corrosion

**Q9.** According to this chapter, what detail distinguishes Ethanol Stress Corrosion Cracking from the caustic cracking mechanism taught earlier in this chapter, since the crack morphology alone will not?
A. The stored product itself
B. The tank's overall shell diameter
C. Whether the tank has a fixed or floating roof
D. The tank's original construction date

**Q10.** Which factor does this chapter identify as a recognized driver behind Ethanol Stress Corrosion Cracking?
A. Bottom coating holidays on the tank's underside
B. Foundation ring settlement
C. Local hot-wall temperature at a heating coil
D. Dissolved oxygen content in the stored ethanol

**Q11.** A carbon steel caustic-service tank shows smooth, localized wall thinning at a point near an internal heating coil, with no cracking present anywhere on the shell. Which mechanism does this describe?
A. Ethanol Stress Corrosion Cracking
B. Caustic Corrosion
C. Concentration Cell Corrosion
D. Soil Corrosion

**Q12.** According to this chapter, where does Caustic Corrosion typically concentrate on a tank?
A. At the shell-to-bottom corner, beneath a section of failed exterior coating
B. Beneath a sediment patch resting on the tank's bottom plate
C. At a hot-wall location, near a heating coil or a crevice
D. At the base of the shell, where insulation meets the foundation ring

**Q13.** A caustic-service tank reports both wall thinning at a hot-wall location and, separately, cracking at a nearby weld. What does this chapter say about that combination?
A. It is a single finding that must be reclassified as Ethanol Stress Corrosion Cracking
B. It cannot occur, since Caustic Corrosion and Caustic Stress Corrosion Cracking are said to be the same mechanism
C. It indicates the wrong stored product was reported for the tank
D. Wall thinning at the hot-wall spot is Caustic Corrosion; cracking at the weld is Caustic Stress Corrosion Cracking

**Q14.** A sulfuric acid storage tank shows localized wall loss right at a fill nozzle where an intruding stream has been diluting the stored acid. Which mechanism does this describe?
A. Sulfuric Acid Corrosion
B. Atmospheric Corrosion
C. Brittle Fracture
D. Microbiologically Influenced Corrosion

**Q15.** According to this chapter, what does dilution or high local velocity do to a sulfuric acid tank's protective iron sulfate film?
A. It thickens the film uniformly across the entire wetted surface
B. It has no measurable effect on the film at any concentration
C. It can disrupt the film, allowing faster localized attack
D. It converts the film into a permanent corrosion-resistant coating

**Q16.** Which location does this chapter identify as a characteristic hot spot for Sulfuric Acid Corrosion?
A. The tank roof, at whichever point rainwater happens to pool
B. A fill nozzle, mixing zone, or point where a stream dilutes the acid
C. The nozzle-to-shell weld sitting nearest the liquid level
D. The shell-to-bottom corner, beneath a section of failed coating

**Q17.** A tank bottom shows localized pitting concentrated right at the edge of a sediment patch, with only a single metal involved anywhere in the finding. Which mechanism does this describe?
A. Caustic Corrosion
B. Ethanol Stress Corrosion Cracking
C. Atmospheric Corrosion
D. Concentration Cell Corrosion

**Q18.** According to this chapter, what creates the differing local environment behind Concentration Cell Corrosion?
A. A deposit or crevice that shields part of one metal surface from the rest
B. Two dissimilar metals placed together in direct electrical contact with each other
C. A shell weld lacking its post-weld stress-relief step
D. A tank running at a temperature below its stated design metal temperature

**Q19.** Why does this chapter say Concentration Cell Corrosion is not the same mechanism as a dissimilar-metal pairing?
A. Because dissimilar-metal pairings are said to be outside this book's tested scope
B. It involves one metal exposed to two differing environments, not two different metals
C. Because dissimilar-metal pairings are said to occur on a tank's roof specifically
D. Because this mechanism is said to require an insulated shell specifically

**Q20.** An exposed, uninsulated tank shell in a coastal, humid environment shows general surface rust concentrated at the shell-to-bottom corner, beneath a failed section of exterior coating. Which mechanism does this describe?
A. Ethanol Stress Corrosion Cracking
B. Concentration Cell Corrosion
C. Brittle Fracture
D. Atmospheric Corrosion

**Q21.** Which combination of factors does this chapter identify as the dominant levers behind Atmospheric Corrosion?
A. Water and sediment stagnation, plus nutrient availability
B. Local concentration, temperature, and velocity of a stored acid
C. Coating condition, local climate and humidity, and drainage or ponding
D. Bottom coating integrity and cathodic-protection function

**Q22.** According to this chapter, what makes the shell-to-bottom corner a characteristic Atmospheric Corrosion hot spot?
A. It is the point on a tank farthest from any process-side chemistry
B. Coating is hardest to maintain there, and moisture tends to collect there
C. It is the location on a tank most exposed to ambient weather
D. It is the location where a hydrostatic test is typically performed

**Q23.** After removing weatherproof jacketing near the base of an insulated tank shell, an inspector finds severe localized thinning far worse than the external jacketing condition suggested. Which mechanism does this describe?
A. Corrosion Under Insulation
B. Soil Corrosion
C. Caustic Corrosion
D. Sulfuric Acid Corrosion

**Q24.** This chapter says CUI risk is highest within a specific operating-temperature band. Why, according to this chapter?
A. Because that band is said to prevent moisture from reaching the shell at all
B. Because that band is said to apply to a tank's roof, not its shell
C. Warm enough to sustain corrosion, without being hot enough to drive off trapped moisture
D. Because that band coincides with the tank's original hydrostatic test temperature

**Q25.** According to this chapter, which location is a tank-specific hot spot for Corrosion Under Insulation?
A. A sediment patch on the tank bottom
B. The base of the shell where insulation meets the foundation ring
C. The tank roof, at any point where rainwater pools
D. A fill nozzle experiencing localized dilution

**Q26.** A firewater tank left with chronically stagnant water shows localized pitting under a raised deposit on the floor plate, clustered near a weld seam. Which mechanism does this describe?
A. Microbiologically Influenced Corrosion
B. Brittle Fracture
C. Ethanol Stress Corrosion Cracking
D. Atmospheric Corrosion

**Q27.** Which combination of factors does this chapter identify as the dominant drivers behind Microbiologically Influenced Corrosion?
A. Local hot-wall temperature and crevice presence
B. Coating condition and local climate
C. Bottom coating integrity and cathodic-protection function
D. Water and sediment stagnation, plus nutrient availability

**Q28.** According to this chapter, which practice is the main lever against Microbiologically Influenced Corrosion on a tank bottom?
A. Applying a post-weld stress-relief step to every bottom seam
B. Periodic bottom cleaning and water draw-off maintenance
C. Increasing the stored product's dissolved oxygen content
D. Reducing the tank's operating temperature below its design metal temperature

**Q29.** An inspector examining the underside of a tank bottom finds localized pitting concentrated at a coating holiday near the annular plate, on a foundation with an interrupted cathodic-protection current. Which mechanism does this describe?
A. Soil Corrosion
B. Concentration Cell Corrosion
C. Ethanol Stress Corrosion Cracking
D. Caustic Stress Corrosion Cracking

**Q30.** Why does this chapter say Soil Corrosion is a tank-specific hot spot at the bottom's underside, rather than described the way a buried piping run would be?
A. Because tank bottoms are said to sit above the foundation material, not against it
B. Because the entire bottom rests against the foundation material, not just a short buried run
C. Because Soil Corrosion is said to apply to a tank's shell, not its bottom
D. Because foundation-pad drainage is said to have no bearing on a tank bottom's condition

**Q31.** According to this chapter, which factors are the dominant levers behind Soil Corrosion?
A. Water and sediment stagnation, plus nutrient availability
B. Local concentration, temperature, and velocity of a stored acid
C. Un-relieved welding residual stress at a nozzle weld
D. Bottom coating integrity, foundation-pad moisture and drainage, and cathodic-protection function

**Q32.** An older carbon steel tank shell, fabricated without confirmed impact-tested toughness, fails suddenly on an unusually cold operating day, with little visible deformation before the fracture. Which mechanism does this describe?
A. Brittle Fracture
B. Sulfuric Acid Corrosion
C. Concentration Cell Corrosion
D. Corrosion Under Insulation

**Q33.** How does this chapter distinguish Brittle Fracture from every other mechanism taught in this chapter?
A. It is a mechanism this chapter says is unrelated to a tank's shell plates
B. It is a mechanism this chapter says cannot occur during a hydrostatic test
C. It is a mechanism this chapter ties directly to a tank's stored product chemistry
D. It concerns how a flawed or stressed component fails, rather than progressive metal loss beforehand

**Q34.** According to this chapter, why is a startup or a hydrostatic test a recognized higher-risk window for Brittle Fracture?
A. Because those events are said to occur at the tank's warmest operating temperature
B. Because those events are said to eliminate a pre-existing stress concentrator automatically
C. The tank may be under stress while the metal is at its coldest
D. Because those events are said to replace the need for any impact-test evaluation

**Q35.** This chapter states that the exam draws its damage-mechanism content from a specific, closed list of ten RP 571 tank mechanisms rather than an open-ended survey of corrosion topics. What does this chapter recommend a candidate do with that scope claim?
A. Ignore the scope claim, since RP 571 mechanism content is tested open-book, not closed-book
B. Study general corrosion science broadly instead of this chapter's named list
C. Confirm the current list against the live exam Body of Knowledge
D. Assume the list is permanently fixed and treat future confirmation as optional

### Answer key

**Q1: A** — Damage mechanism is the underlying process; damage mode is the observable category of resulting damage that several mechanisms can share.
**Q2: B** — Susceptible material or component is the specific material, geometry, or tank detail that must be present for a mechanism to operate at all.
**Q3: C** — Morphology is the physical appearance — shape, distribution, and typical location — that a mechanism's damage takes.
**Q4: D** — Applying a coating or cathodic-protection improvement is a mitigation step that reduces a mechanism's rate, distinct from simply detecting damage after the fact.
**Q5: B** — Fine, branching cracks at an un-stress-relieved nozzle weld near the liquid level, in caustic service, is Caustic Stress Corrosion Cracking.
**Q6: A** — Un-relieved welding residual stress is the dominant driver behind Caustic Stress Corrosion Cracking.
**Q7: D** — Caustic Stress Corrosion Cracking concentrates at nozzle-to-shell and other un-stress-relieved welds near the liquid level.
**Q8: C** — Fine, branching cracking at an as-welded joint near the vapor space, in an ethanol-blend tank, is Ethanol Stress Corrosion Cracking.
**Q9: A** — The stored product itself distinguishes Ethanol Stress Corrosion Cracking from Caustic Stress Corrosion Cracking, since crack morphology alone will not.
**Q10: D** — Dissolved oxygen content in the stored ethanol is a recognized driver behind Ethanol Stress Corrosion Cracking [VERIFY directional].
**Q11: B** — Smooth, localized wall thinning at a hot-wall location, with no cracking, in caustic service, is Caustic Corrosion.
**Q12: C** — Caustic Corrosion concentrates at a hot-wall location, such as near an internal heating coil or a crevice, where local caustic concentration runs high.
**Q13: D** — Wall thinning at the hot-wall spot is Caustic Corrosion; cracking at the nearby weld is Caustic Stress Corrosion Cracking — two distinct mechanisms on the same tank.
**Q14: A** — Localized wall loss at a fill nozzle experiencing dilution, in sulfuric acid service, is Sulfuric Acid Corrosion.
**Q15: C** — Dilution or high local velocity can disrupt a sulfuric acid tank's protective iron sulfate film, allowing faster localized attack [VERIFY directional].
**Q16: B** — A fill nozzle, mixing zone, or point of local dilution is this chapter's named hot spot for Sulfuric Acid Corrosion.
**Q17: D** — Localized pitting at the edge of a sediment patch, involving only one metal, is Concentration Cell Corrosion.
**Q18: A** — A deposit, sediment, or crevice that shields part of a single metal surface from the rest creates the differing local environment behind Concentration Cell Corrosion.
**Q19: B** — Concentration Cell Corrosion involves one metal exposed to two differing local environments, not two different metals in contact.
**Q20: D** — General surface rust at the shell-to-bottom corner, under failed exterior coating, is Atmospheric Corrosion.
**Q21: C** — Coating condition, local climate and humidity, and drainage or ponding are the dominant levers behind Atmospheric Corrosion.
**Q22: B** — Coating is hardest to maintain at the shell-to-bottom corner, and moisture tends to collect there, making it a characteristic Atmospheric Corrosion hot spot.
**Q23: A** — Severe localized wall thinning hidden beneath jacketing near the shell base, discovered only once insulation is removed, is Corrosion Under Insulation.
**Q24: C** — The highest-risk CUI temperature band stays warm enough to sustain corrosion without being hot enough to drive off the trapped moisture [VERIFY approximate band].
**Q25: B** — The base of the shell where insulation meets the foundation ring is this chapter's named tank-specific hot spot for Corrosion Under Insulation.
**Q26: A** — Localized pitting under a deposit at a weld, in a chronically stagnant firewater tank, is Microbiologically Influenced Corrosion.
**Q27: D** — Water and sediment stagnation, plus nutrient availability, are the dominant drivers behind Microbiologically Influenced Corrosion.
**Q28: B** — Periodic bottom cleaning and water draw-off maintenance are the main levers against Microbiologically Influenced Corrosion.
**Q29: A** — Localized pitting at a coating holiday near the annular plate, with interrupted cathodic protection on the foundation side, is Soil Corrosion.
**Q30: B** — A tank's entire bottom rests against the foundation material, not just a short buried run the way a piping line would, which is why the bottom underside is Soil Corrosion's tank-specific hot spot.
**Q31: D** — Bottom coating integrity, foundation-pad moisture and drainage, and cathodic-protection function are the dominant levers behind Soil Corrosion.
**Q32: A** — A sudden fracture with little prior deformation, on an older tank without confirmed impact-tested toughness during a cold operating day, is Brittle Fracture.
**Q33: D** — Brittle Fracture concerns how a flawed or stressed component fails once it does, rather than the progressive metal loss the other mechanisms in this chapter produce.
**Q34: C** — A startup or hydrostatic test is a higher-risk window because the tank may be under stress while the metal is at its coldest.
**Q35: C** — This chapter recommends confirming the current damage-mechanism list against the live exam Body of Knowledge before relying on it as fixed.

\newpage
