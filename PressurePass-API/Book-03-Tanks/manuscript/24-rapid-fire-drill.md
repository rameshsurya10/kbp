<!-- drafting-notes
Ch 24: Rapid-Fire Review — the night-before flashcard drill, Part 5's closing item before back
matter. 60 flashcards, format `**N. Question?**` then a one-line-to-short-paragraph answer —
deliberately NOT the `**Qn.**` MCQ stem format, so this file does not match the `^\*\*Q[0-9]+\.`
item-counting regex per PP653-DRAFTING-CONVENTIONS.md; these 60 cards are additive to, not part
of, the book's 685-item MCQ count (745 total items when the 60 flashcards are included).

Coverage map (60 cards, by bucket): 1-15 the nine Chapter 12/12b calculation-bench stations —
Station 1 gets four cards (metal loss/corrosion rate, RCA/remaining life, corrosion-averaging +
governing-rate convention, half-life+cap interval logic) since it teaches the most distinct
figures; Station 2 (joint efficiency E) one card; Station 3 (maximum fill height, this book's
signature AST calculation) two cards (the H/t_min formula pair + D convention, and the
governing-course concept); Station 4 (weld sizes) one card; Station 5 (hot tapping) one card;
Station 6 (settlement cosine-curve fit) two cards (fitted-curve/residual meaning, and the two
separate acceptance-check forms); Station 7 (settlement point count) one card; Station 8
(impact-test exemption) one card; Station 9 (existing shell minimum thickness) one card — every
formula/rule restates Ch 12/12b's own wording, term for term, never a new claim; 16-25 all ten
Chapter 5 damage mechanisms, one card each, "what identifies it" phrasing drawn from each
mechanism's own "what it looks like"/critical-factors language, never a new claim (card 22, CUI,
carries the same [VERIFY approximate band] tag Chapter 5 itself carries on that specific claim;
no other mechanism card carries a tag, matching how the other nine mechanisms' own morphology
text carries none); 26-31 the six API RP 575 aboveground-tank inspection-practice areas Chapter 3
teaches (RP 575's practice-vs-code status, external/internal inspection items, bottom/shell/roof
component practice, appurtenance/foundation/auxiliary-equipment practice, MRT, change-of-service +
interval logic); 32-39 exam-format/logistics facts (exam-day structure, three windows, ten-
document effectivity stack, on-screen delivery, the API 650/653 calculation-exclusion list, the
RP 651 "not examined on" exclusion, the eligibility ladder, the pass-rate reality); 40-44 the
reference-stack scope-narrowing facts that distinguish this book from its two sister books (ASME
Section V's four articles matching Book 1 not Book 2, Section IX's no-heat-treatment/no-brazing
scope, RP 576's two-paragraph minimal scope, the SMAW/GMAW-only welding-process scope, and API
650's role replacing Book 2's B31.3/Book 1's ASME VIII with no PCC-2/B16.5/B31.3/ASME VIII
anywhere in this book's stack); 45-51 repair/alteration/reconstruction/rerating/records claims
from Chapter 2b and Chapter 4 (the three-way boundary, the authorization chain, the rerating
sequence, the repair-methods list + hot-tap spacing, post-repair verification + documentation,
unidentified material/toughness, and the tank history file + inspection-report sign-off); 52-53
the Chapter 4 data-evaluation chain and monitoring-point-selection concept; 54-55 the RP 651
four-topic-area scope and the RP 652 six-topic-area scope (the latter has no exclusion list,
unlike RP 651 — a deliberate contrast restated here); 56-60 a mixed close covering Chapter 13
section 13.4's "which document opens first" archetype table, the dual-unit-with-single-unit-
table-exception units policy, this book's unit-conversion constants, the four-component
(shell/bottom/roof/appurtenances) evaluation framework, and exam-day calculator policy (the one
genuinely new claim in this file, given its own new SME-PUNCHLIST.md row).

Every card restates a claim already carrying an SME-PUNCHLIST.md row (or, for the ten Chapter 5
damage mechanisms and the Ch 12/12b formulas/decision-flows without their own row number, a claim
either tagged inline at its earlier-chapter source, a fact/idea needing no [VERIFY], or already
covered by an existing row per that chapter's own drafting-notes cross-reference) except card 60
(exam-day calculator policy), which is genuinely new to the manuscript and is given its own new
row, SME-PUNCHLIST.md row 44 — matching the house convention Books 1 and 2 used for the identical
claim family in their own rapid-fire chapters. Card 56 (the "which document opens first" archetype
table) restates Chapter 13 section 13.4's own per-row [VERIFY] tags, each of which is itself
covered by that document's whole-scope or calculation-location row (rows 5, 6, 7, 10, 11, 36, 37,
38, 41, and the SME-PUNCHLIST-LOCATIONS.md appendix row 43 points to) — a coarser, document-level
restatement of claims already gated, not a new distinct location claim, so no new row is added
for it.

No API 653/650/571/575/576/577/651/652/ASME V/IX text is quoted or paraphrased anywhere below —
every answer line states a topic, a location, a formula in this book's own already-established
wording, or this book's own original teaching phrase, never code prose. Every calc-bench formula
card (1, 2, 6, 7, 9, 10, 11, 13) is copied term-for-term from Chapter 12/12b's own formula
statements, not independently re-derived, so no drift from the calculation-bench chapters is
possible. Comment stripped at build.
-->

\newpage

# Rapid-Fire Review — The Night Before

Sixty cards. No four-option guessing, no distractor to reason past — just the question and the
answer, back to back, the way you will actually need the fact to surface on exam day. Read down
the list once cold. Anything that makes you pause before the answer comes to mind is exactly what
deserves one more slow pass through the chapter it came from before you sleep. This is a recall
check, not a new lesson — every fact here was already taught in full earlier in this book.

**1. What are the metal-loss and corrosion-rate formulas, in both unit systems?**
metal loss = t\_earlier − t\_later, no time or rate involved. rate (mils/yr) = (t\_earlier −
t\_later) × 1,000 ÷ years elapsed [readings in inches]; rate (mm/yr) = (t\_earlier − t\_later) ÷
years elapsed [readings in mm]. Both readings must come from the same CML or monitoring point.

**2. What are the RCA and remaining-life formulas, and what does RCA mean?**
RCA (remaining corrosion allowance) = t\_actual − t\_min — the unused slice of today's margin
above bare required thickness, not the original design corrosion allowance. remaining life (yr)
= RCA ÷ corrosion rate, same units top and bottom.

**3. When a corrosion-averaging survey mixes several clean points with one accelerating point,
and when short-term and long-term rates at one point disagree, what governs each time?**
Neither case blends into an average. The governing figure is the single worst-performing point's
own remaining life, never a blanket average across a survey grid; and whichever rate is more
conservative — the faster, worse-case figure — governs when short-term and long-term disagree
[VERIFY].

**4. After computing a half-remaining-life interval, what additional check does this book's
interval logic require before that interval is finalized?**
The half-life figure must still be checked against a maximum interval cap before being finalized
[VERIFY].

**5. How is joint efficiency, E, selected, and what one action always moves it UP, never down?**
E is selected — not calculated — by matching a shell course's vertical-seam examination basis
(full RT, spot RT, or no RT) to a table. Additional, more complete radiographic examination can
move a course to a higher-E category; it never lowers one [VERIFY the exact category boundaries].

**6. What's the maximum-fill-height formula, its inverse for required thickness, and which
diameter does D always mean?**
H = S·E·t ÷ (2.6·D·G); the inverse, t\_min = 2.6·D·G·H ÷ (S·E), returns exactly the same H when
run back through the first formula. D is always the tank's constant NOMINAL shell diameter —
never a radius, never an inside or corroded-condition diameter.

**7. What do the maximum-fill-height formula's constant 2.6 and its factor G together account
for, and what's the whole-tank governing-course rule?**
2.6 is a fixed geometric/unit-conversion constant; G is the stored product's specific gravity —
together they convert a stress-based thickness relationship into a hydrostatic fill-height limit.
The whole-tank governing course is whichever course produces the SMALLEST absolute maximum-fill
elevation (its own base elevation plus its own H) among all courses — that course runs out of
shell strength first, not the tallest course and not the bottom course by default.

**8. What's this book's practice weld-leg rule for shell and roof openings?**
leg = 0.7 × the THINNER of the neck and the landing shell/roof plate, using each member's
CURRENT (latest field) thickness, rounded UP to the nearest 1/16 in — this book's own invented
teaching tool, not a real API 650/653 weld-sizing provision.

**9. What's this book's practice hot-tap margin rule, and which thickness reading must it use?**
margin = t\_latest − t\_min; PASS if margin is at least 0.1875 in, else FAIL. Always use the
course's LATEST actual reading, never its nominal thickness — nominal thickness overstates the
margin and can produce a false PASS. This book's own invented teaching tool, not a real API 653
hot-tap-margin provision.

**10. In this book's least-squares settlement cosine-curve fit, what do the FITTED curve and
each point's RESIDUAL separately represent?**
The fitted curve, y(θ) = C + A·cos θ + B·sin θ, represents the tank-wide rigid-tilt trend; each
point's residual (measured minus fitted) is that point's own local, out-of-plane deviation from
the trend — a raw measured elevation mixes the two together, so only the residual isolates the
local component.

**11. What TWO separate acceptance checks does this book's settlement station teach, and can a
tank pass one while failing the other?**
A rigid-tilt check (fitted amplitude R ÷ tank diameter D, against a stated allowable tilt ratio)
and a local/out-of-plane check (the largest |residual| among all survey points, against a stated
allowable deviation) [VERIFY the exact two-category framing]. Yes — the two checks are separate,
not interchangeable; a tank can pass the whole-tank tilt check while still failing the local
check at one point.

**12. What's this book's Practice Settlement-Point-Count Guideline?**
Divide shell circumference by a 32 ft (9.8 m) spacing target, round the result UP to the next
EVEN number, then compare against an 8-point absolute floor — whichever is larger governs. This
book's own invented teaching tool, not a real API 653 Annex B minimum-point-count provision.

**13. What TWO paths can independently support impact-test exemption, and when does formal
testing become required?**
Path 1: a reference-table lookup by material class and governing thickness. Path 2: a documented
on-file tested-basis margin showing testing to a colder temperature than the intended MDMT.
Formal testing becomes required only when NEITHER path clears the course's actual/intended MDMT;
a material group's evaluation is anchored to that group's THICKEST course as the more limiting
case [VERIFY].

**14. What does "existing tank shell minimum thickness," t\_min, represent, and what generally
follows when a course's latest actual reading falls below it?**
t\_min is a computed floor from a course's own design basis (S, E) and current design liquid
height (D, G, H) — not a construction record and not the course's nominal thickness. A finding
below t\_min routes to engineering evaluation rather than a routine continued-service sign-off
[VERIFY].

**15. This book's Station 3 (maximum fill height) and Station 9 (existing shell minimum
thickness) use the identical t\_min formula. What's the difference in how each station applies
it?**
Station 3 asks how HIGH a course's current thickness can support a liquid column; Station 9 asks
whether a course's current thickness still clears its own computed floor — the same relationship,
run from opposite framings.

**16. What identifies Caustic Stress Corrosion Cracking?**
Fine, branching surface cracks clustered at weld toes and heat-affected zones that never received
a post-weld stress-relief step, in caustic (sodium hydroxide) service, typically near the liquid
level.

**17. What identifies Ethanol Stress Corrosion Cracking?**
Fine, branching surface cracking at as-welded, non-stress-relieved joints near the top of the
liquid level and vapor space, in tanks storing fuel-grade ethanol or an ethanol blend — the
stored product, not the crack shape, is what distinguishes it from Caustic SCC.

**18. What identifies Caustic Corrosion?**
Localized wall loss or gouging — no cracking — at a hot-wall point or crevice where caustic
solution locally concentrates, often near internal heating coils; the metal-loss counterpart to
Caustic SCC, which can appear on the same tank at a different location.

**19. What identifies Sulfuric Acid Corrosion?**
Localized wall loss concentrated at a fill nozzle, mixing/agitator zone, or a point where an
intruding stream dilutes the acid — corrosion rate does not simply climb with concentration,
since dilution or turbulence can disrupt a protective film that otherwise holds.

**20. What identifies Concentration Cell Corrosion?**
Localized pitting at the boundary between a covered, low-oxygen area (under a deposit, sediment
patch, or crevice) and the adjacent exposed, higher-oxygen area of the SAME metal — distinct from
a dissimilar-metal pairing, which is outside this book's tested scope.

**21. What identifies Atmospheric Corrosion, and what's its tank-specific hot spot?**
General surface rust and scale on exposed, uncoated or poorly coated exterior surfaces; the
shell-to-bottom corner, where coating is hardest to maintain and moisture collects, is this
mechanism's tank-specific hot spot.

**22. What identifies Corrosion Under Insulation (CUI), and what's its tank-specific hot spot?**
Hidden, often severe thinning found only once insulation is removed, worst inside a temperature
band warm enough to sustain corrosion without driving off trapped moisture [VERIFY approximate
band]; the base of the shell where insulation meets the foundation ring is this mechanism's
tank-specific hot spot.

**23. What identifies Microbiologically Influenced Corrosion (MIC), and what's its tank-specific
trigger?**
Localized pitting under a raised deposit or tubercle on the floor plate, often near a weld seam
or the water draw-off; prolonged standing water and sediment — including in a chronically
stagnant firewater tank — is this mechanism's classic trigger.

**24. What identifies Soil Corrosion, and what's its tank-specific hot spot?**
Localized pitting at coating holidays on a tank bottom's underside; the annular plate near the
shell's perimeter, where moisture collects against the foundation, is this mechanism's
tank-specific hot spot.

**25. What identifies Brittle Fracture, and how does it differ from every other mechanism in
this chapter?**
A sudden, low-ductility fracture with little or no prior plastic deformation — unlike the other
nine mechanisms, which act by gradually removing or degrading metal, Brittle Fracture is about
how a flawed or stressed component fails once it does, favored by low metal temperature, an
existing stress concentrator, and applied or residual stress.

**26. What is API RP 575's status relative to API 653 itself?**
RP 575 is inspection-PRACTICE guidance — advisory, describing how fieldwork is actually done —
distinct from API 653's own code requirements and pass/fail acceptance criteria [VERIFY]. 653
sets the rule; 575 shows you how to go find out.

**27. What does RP 575 distinguish between external and internal inspection practice?**
External practice covers shell/roof/foundation/appurtenance visible distortion, coating failure,
corrosion, leakage, anchor bolts, ground connections, and insulation, with the tank in service
[VERIFY]. Internal practice requires the tank drained, cleaned, and entered, examining the
interior bottom, shell, and roof directly — catching flaws simply not visible from outside
[VERIFY].

**28. What does RP 575 teach component by component for the bottom, shell, and roof?**
Bottom practice covers general corrosion, localized pitting, and settlement-related distortion of
floor plates. Shell practice adds distortion, flaws, weld condition, and bulging/denting/
out-of-round beyond metal loss. Roof practice covers fixed-roof deterioration and drainage, plus
seal-system deterioration and level-floating condition for a floating roof [VERIFY].

**29. What does RP 575 teach about appurtenances, foundations, and auxiliary equipment?**
Appurtenance/nozzle practice checks windgirders, stiffeners, and nozzle/pipe/ground connections
for corrosion, leakage, and mechanical damage; foundation practice checks separately for
cracking, erosion, and uneven settlement; auxiliary-equipment practice (mixers, heaters, gauging
devices) and insulation condition are each checked as their own item [VERIFY].

**30. What is MRT (minimum remaining thickness), and how does it differ from a backward-looking
reading?**
A forward-looking floor a component's thickness must stay above until the next scheduled
inspection, calculated so the component does not reach an unacceptable condition before that
inspection happens [VERIFY] — MRT looks forward, not merely at today's thickness.

**31. What does RP 575 teach about change-of-service evaluation and interval logic?**
A change-of-service evaluation re-checks whether existing condition and materials remain
appropriate when the stored product changes [VERIFY]; inspection intervals are not fixed once
assigned — they shorten in response to accelerated corrosion or an approaching-MRT finding
[VERIFY].

**32. How is the API 653 exam day structured? [VERIFY]**
170 questions, 140 scored (the rest unscored pretest items): 110 closed-book in 2.75 hours, then
60 open-book in 3.75 hours — a 7.5-hour day, including a 45-minute lunch break, at a Prometric
CBT center.

**33. How many exam windows run per year, and in which months? [VERIFY]**
Three — March, July, and November. Do not carry over Book 1's API 510 cadence (January/May/
September) or Book 2's API 570 cadence (February/June/October) — all three exams run on
different calendars.

**34. What is the Publications Effectivity Sheet, and how many reference documents does it
govern for this exam? [VERIFY]**
API's published index locking down which edition, addendum, and — for several documents — which
sections or articles apply to a given exam window; ten documents at the time of writing (API 653,
API 650, RP 571, RP 575, RP 576, RP 577, RP 651, RP 652, ASME Section V, ASME Section IX).

**35. Are the open-book reference documents paper or on-screen, and what follows from that?
[VERIFY]**
On-screen at the workstation, not candidate-tabbed paper copies; the on-screen viewer offers
search and bookmark-style navigation rather than physical page tabs.

**36. What does the API 650/653 calculation-exclusion list cover, and how should a candidate use
it? [VERIFY]**
Named design-level categories the exam does NOT ask a candidate to compute — wind- and
seismic-load thickness design, external nozzle loads, flange design, brazing, venting-capacity
calculations, ladder/stairway structural work, grillage-supported bottoms, and the variable-point
settlement method. Treat it as a study-scope weapon, redirecting hours away from these families
rather than mastering math that cannot earn points on this exam.

**37. What does API RP 651's "not examined on" exclusion cover? [VERIFY]**
Two specific topics sit outside this exam's scope even though the rest of RP 651 is in scope:
engineering a cathodic-protection system from scratch, and the specialized work of tracing and
mitigating stray current leaking in from outside sources.

**38. What is the eligibility ladder, and when should a candidate confirm it? [VERIFY]**
A set of accepted education-plus-experience combinations that determine whether a candidate may
register — confirm the current version directly with API before registering, not after, since a
rejected application costs a registration fee.

**39. What does this book say about the API 653 exam's pass-rate reality? [VERIFY]**
API does not publish an exact pass-rate figure, but a meaningful — not rare — share of candidates
who sit the exam do not pass on a given attempt; treat that as an argument for structured,
multi-week preparation, not a reason for alarm.

**40. What ASME Section V articles are tested on this exam, and how does that scope compare to
this series' other two books? [VERIFY]**
Articles 1, 2, 6 (incl. Mandatory Appendix II), 7 (limited to the yoke and prod methods;
T-765 and T-766 sit outside the tested scope), and 23 (SE-797 only) — the same four-article set as Book 1's API 510
scope, NOT Book 2's API 570 scope, which additionally includes Articles 9 and 10.

**41. What is this exam's ASME Section IX scope? [VERIFY]**
Welding only — no brazing content — and any WPS/PQR reviewed on this exam has
heat-treatment requirements carved out of its scope entirely.

**42. What is API RP 576's scope on this exam, and how does it compare to Book 2's RP 576
scope? [VERIFY]**
Exactly two items: the weight-loaded pressure/vacuum-relief valve (RP 576 section 4.3.2), and
field inspection, upkeep, and set-point verification of weight-loaded pressure/vacuum vents on
tanks (RP 576 section 6.7) — a narrower scope than Book 2's API-570 RP 576 coverage.

**43. What welding processes does this exam's welding-process scope cover? [VERIFY]**
Only shielded metal arc welding (SMAW) and gas metal arc welding (GMAW) — narrower than Book 2's
API-570 scope, which taught SMAW/GTAW/GMAW/SAW as four in-scope processes.

**44. What role does API 650 play in this book's reference stack, and what does this book's
stack deliberately NOT include?**
API 650 is the tank DESIGN code, replacing Book 2's ASME B31.3 and Book 1's ASME Section VIII in
this series' role of "the code covering new construction." This book's stack carries NO ASME
PCC-2, no ASME B16.5, no ASME B31.3, and no ASME Section VIII — API 653 and API 650 handle
repair, alteration, and reconstruction internally.

**45. What is the repair/alteration/reconstruction three-way boundary? [VERIFY]**
Repair restores a tank within its existing design basis; alteration is a physical change that
moves the tank outside its original design envelope; reconstruction is dismantling and
re-erecting — often at a new site — with re-derived minimum required thickness.

**46. What is the authorization chain for repair, alteration, and reconstruction work? [VERIFY]**
The repair organization performs the physical work under its own quality/procedure program; an
engineer evaluates any design-basis impact; the Authorized Aboveground Storage Tank Inspector
confirms completed work meets code before return to service; the owner/operator retains overall
program responsibility throughout.

**47. What does rerating change, and what's the authority-chain sequence? [VERIFY]**
Rerating changes a tank's officially recognized operating parameters — most notably a shell
course's maximum permitted fill height. The sequence runs engineer's calculation, then
Authorized AST Inspector's field confirmation, then owner/operator's formal acceptance, in that
order.

**48. What repair methods does API 653 address, and what applies to hot tapping? [VERIFY]**
Patch plate (including a lap-welded patch method with its own sizing limits), weld buildup
restoring lost thickness, and full component replacement — method follows damage type, extent,
and location, not a single default. Hot tapping (a new connection into the shell or a nozzle
while the tank stays in service) requires a minimum spacing from any existing nozzle.

**49. What verification and documentation follow a completed repair? [VERIFY]**
A hydrostatic or comparable leak/tightness test, examination methods appropriate to the work
performed, or both — applied per the specific work done, not one blanket rule. The documentation
trail must include scope of work, materials, examination/test results, code-compliance
confirmation, and nameplate updates where affected, tied to the tank's own history file.

**50. How is unidentified material treated in a repair, and what toughness requirement applies?
[VERIFY]**
Material without documented certification or traceable origin carries added conditions rather
than routine treatment. Repair or alteration material must have toughness appropriate to the
tank's design metal temperature — the same brittle-fracture-resistance concern this book's
impact-testing calc station addresses for new construction.

**51. What does a complete tank history file contain, and what makes an inspection report
official? [VERIFY]**
ID/design data, full inspection history and readings by monitoring point, repair/alteration/
reconstruction history, settlement survey history, and interval basis. An inspection report
states findings, the recommended interval or repair action, and the basis for that
recommendation — but is not official until it carries the Authorized Aboveground Storage Tank
Inspector's sign-off.

**52. What is the tank data-evaluation chain, and which rate governs when short-term and
long-term readings disagree? [VERIFY]**
Readings at a monitoring point build a corrosion rate that projects a remaining-life figure,
compared against MRT. Short-term rate uses only the most recent readings; long-term uses the
full available history; where they disagree, the faster (short-term) rate governs remaining-life
and interval decisions.

**53. How are corrosion-monitoring points selected across a tank, rather than as a uniform blind
grid? [VERIFY]**
Shell readings concentrate at representative points weighted toward likely accelerated-loss
locations (the prevailing-weather face, near a nozzle penetration). Bottom readings concentrate
near the shell-to-bottom interface and at low points where water and sediment settle. Roof
monitoring is chosen separately and differs by roof type.

**54. What four topic areas does API RP 651 cover on this exam? [VERIFY]**
Corrosion of Aboveground Steel Storage Tanks; Determination of Need for Cathodic Protection;
Methods of Cathodic Protection for Corrosion Control; Operation and Maintenance of Cathodic
Protection Systems — Sections 1, 2, 3, 4, 5, 6, 8, and 11 only.

**55. What six topic areas does API RP 652 cover, and how does its exclusion posture differ from
RP 651's? [VERIFY]**
Types of tank-bottom linings and their advantages/disadvantages; considerations for recommending
a lining; causes of lining failures; types of lining materials; surface-preparation requirements;
and issues affecting application. Unlike RP 651, RP 652 carries no "not examined on" exclusion
list — all six areas are simply in scope.

**56. Before reading a word of any reference document, how does a scenario's archetype tell you
which document to open first? [VERIFY]**
A thickness/corrosion-rate/remaining-life/interval or settlement calculation points to API 653; a
joint-efficiency or weld-size table lookup points to API 650; damage/mechanism identification
points to API RP 571; a general inspection-practice question points to API RP 575; a
weight-loaded relief-valve question points to API RP 576; a welding-process or metallurgy
question points to API RP 577; a cathodic-protection question points to API RP 651; a lining
question points to API RP 652; an NDE method question points to ASME Section V; a welding-record
review points to ASME Section IX. Treat this as a first triage step, not a guarantee a second
document won't be needed.

**57. What is this exam's units policy? [VERIFY]**
Candidates handle both US customary and SI units — except that some API 653 tables (such as
Table 4.1a/4.1b) are single-unit and must be used exactly as the question presents them, never
converted.

**58. What are this book's key unit-conversion constants?**
1 in = 25.4 mm; 1 ft = 0.3048 m; 1 psi ≈ 0.00689476 MPa (≈ 6.894757 kPa); °C = (°F − 32) × 5⁄9;
and 1,000 mils = 1 in.

**59. What four-component framework organizes API 653 findings and acceptance criteria?
[VERIFY]**
Shell (stacked shell courses), bottom (floor plate), roof (fixed or floating), and appurtenances
(nozzles, ladders, gauge wells, and similar attached fittings) — nearly every later chapter ties
a finding to one of these four named components.

**60. What calculator, if any, is permitted at the testing center?**
Policy varies by testing center and can change between exam windows — confirm the current
calculator policy directly with API/Prometric before exam day rather than assuming your own
calculator, or any calculator at all, is allowed in the room.

\newpage
