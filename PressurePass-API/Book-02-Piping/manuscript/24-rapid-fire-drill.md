<!-- drafting-notes
Ch 24: Rapid-Fire Review — the night-before flashcard drill, Part 5's closing item before
back matter. 60 flashcards, format `**N. Question?**` then a one-line answer — deliberately
NOT the `**Qn.**` MCQ stem format, so this file does not match the `^\*\*Q[0-9]+\.` item-
counting regex per PP570-DRAFTING-CONVENTIONS.md; these 60 cards are additive to, not part
of, the book's 685-item MCQ count (745 total items when the 60 flashcards are included).

Coverage map (60 cards, by bucket): 1-11 the nine Chapter 12/12b calculation-bench stations
(corrosion rate, remaining life, interval/half-life+cap logic, Ej/Ec selection, pipe minimum
thickness & MAWP, corrosion-allowance direction, hydro/pneumatic test pressure, impact-test
exemption decision flow, preheat/PWHT trigger logic, thermal expansion, flange-rating
interpolation + permanent blank thickness) — station 1 gets three cards (corrosion rate,
remaining life, interval logic) since it teaches three related figures; every formula/rule
restates Ch 12/12b's own wording, term for term, never a new claim; 12-26 all fifteen
Chapter 5 damage mechanisms, one card each, "what identifies it" phrasing drawn from each
mechanism's own "what it looks like"/critical-factors language, never a new claim; 27-31 the
five RP 574 piping-component inspection-practice areas Chapter 3 teaches (injection point,
deadleg, CUI inspection practice vs. the Ch 5 CUI mechanism, soil-to-air interface,
CML placement/small-bore); 32-36 exam-format/logistics facts (exam-day structure, three
windows, on-screen delivery, effectivity sheet/eleven-document stack, B31.3 exclusion list);
37-41 Section IX WPS/PQR/WPQ roles, essential-variable distinction, the QW-100/200/300/400
series, the welding-only/brazing-excluded scope, and this exam's WPS/PQR/WPQ review limits;
42-48 the seven tested ASME Section V Articles one card each (1, 2, 6, 7, 9, 10, 23/SE-797),
naming Articles 9 and 10 as the piping-specific additions vs. this series' vessel book;
49-56 PCC-2 coverage (article count + appendix scope, Article 101's non-tested status, the
four highest-frequency technique articles 206/306/304/210/502, and a closing card restating
Ch 13 §13.4's "which document opens first" archetype table); 57-60 a mixed close covering
this book's unit-conversion constants, RBI as an interval-logic modifier (not a bypass),
who carries program responsibility and may gather field data, and exam-day calculator
policy (the one genuinely new claim in this file, given its own new SME-PUNCHLIST.md row).

Every card restates a claim already carrying an SME-PUNCHLIST.md row (or, for the fifteen
Chapter 5 damage mechanisms and Ch 12/12b formulas, a claim tagged inline in an earlier
chapter and either a fact/idea needing no [VERIFY] or already covered by an existing row)
except card 60 (testing-center calculator policy), which is genuinely new to the manuscript
and is given its own new row, SME-PUNCHLIST.md row 30 — matching the house convention Book 1
used for the identical claim family in its own rapid-fire chapter. Card 56 (the "which
document opens first" archetype table) restates Ch 13 §13.4's own per-row [VERIFY] tags,
each of which is itself covered by that document's whole-scope or calculation-location row
(rows 5, 6, 7, 8/27, 9, 11, 17, 22, 23, 25) — a coarser, document-level restatement of
claims already gated, not a new distinct location claim, so no new row is added for it.

No API 570/RP 571-578/ASME V/IX/B16.5/B31.3/PCC-2 text is quoted or paraphrased anywhere
below — every answer line states a topic, a location, a formula in this book's own already-
established wording, or this book's own original teaching phrase, never code prose. Every
formula card (1, 2, 5, 6, 7, 10, 11) is copied term-for-term from Chapter 12/12b's own
formula statements, not independently re-derived, so no drift from the calculation-bench
chapters is possible. Comment stripped at build.
-->

\newpage

# Rapid-Fire Review — The Night Before

Sixty cards. No four-option guessing, no distractor to reason past — just the question and
the answer, back to back, the way you will actually need the fact to surface on exam day.
Read down the list once cold. Anything that makes you pause before the answer comes to mind
is exactly what deserves one more slow pass through the chapter it came from before you
sleep. This is a recall check, not a new lesson — every fact here was already taught in full
earlier in this book.

**1. What's the formula for corrosion rate, in both unit systems?**
rate (mils/yr) = (earlier reading − later reading) × 1,000 ÷ years elapsed [readings in
inches]; rate (mm/yr) = (earlier reading − later reading) ÷ years elapsed [readings in mm].
Both readings must come from the same CML.

**2. What's the remaining-life formula, and what does RCA mean inside it?**
remaining life = RCA ÷ corrosion rate. RCA (remaining corrosion allowance) = t\_actual −
t\_required — the unused slice of today's margin above bare required thickness, not the
original design corrosion allowance stamped on the circuit's design basis.

**3. When short-term and long-term corrosion rates disagree, and once a remaining-life
figure is in hand, what two rules set the next interval?**
This book's default governs on whichever rate is more conservative — the faster, worse-case
figure [VERIFY]; the next inspection interval is then generally set at roughly half of
remaining life, still checked against a maximum interval cap before being finalized [VERIFY].

**4. How are Ej and Ec selected, and what one action always moves either factor UP, never
down?**
Both are selected — not calculated — by matching a product's fabrication/examination basis
to a table (Ej for a welded seam, Ec for a casting). Performing additional, supplemental NDE
can move a joint from a lower-factor category to a higher one [VERIFY].

**5. What's the pipe pressure-design thickness formula, its MAWP rearrangement, and which
diameter does D always mean?**
t = PD ÷ (2(SEj + PY)); MAWP = 2SEjt ÷ (D − 2Yt). D is always the OUTSIDE diameter — never
the inside diameter, never a radius.

**6. When does corrosion allowance get ADDED to a bare required thickness, and when
doesn't it?**
Add CA when setting a minimum new/as-built thickness a fabricator must supply. Never add CA
when checking a circuit's CURRENT actual thickness — that reading already reflects whatever
CA has been consumed by service.

**7. What's the test-pressure formula, and what do its two multiplied factors correct for?**
test pressure = multiplier × MAWP × (S\_test ÷ S\_design). The multiplier is the standard
code factor for the test type — commonly cited as 1.5 for a hydrostatic test and 1.1 for a
pneumatic test [VERIFY]; the stress ratio corrects for the allowable-stress difference
between test temperature and design temperature.

**8. What two paths can support impact-test exemption, and when does formal testing become
required?**
Path 1: a reference-table lookup against the material's exemption class and governing
thickness. Path 2: a documented tested-basis margin on file. Formal testing is generally
required only when NEITHER path supports the circuit's actual/intended minimum design metal
temperature [VERIFY].

**9. What two thresholds does a material's P-No. family set for a weld, and why can't
thickness alone decide whether PWHT is required?**
Family sets both a minimum preheat temperature and its own PWHT-trigger thickness, and the
two move together, family by family — so a thinner low-alloy weld can require PWHT while a
thicker carbon-steel weld doesn't [VERIFY].

**10. What's the thermal-expansion formula, and which unit slip is this station's most
common error?**
ΔL = L × α × ΔT. The most common slip is a mixed length unit — convert the run length to the
same unit as the rest of the problem BEFORE multiplying, not after.

**11. How does a flange's rated working pressure behave as temperature rises, and what's
the permanent-blank thickness formula?**
Rated working pressure FALLS as temperature rises, so a group/class combination's ceiling
sits at the lowest tabulated temperature; interpolate linearly between bracketing rows for
anything in between. A permanent blank's required thickness — a flat-plate formula distinct
from the pipe-wall (Barlow) family — is t = d × √(3P ÷ (16SEj)), where d is the bore
diameter the blank closes off.

**12. What identifies Amine Stress Corrosion Cracking?**
Fine, branching surface cracks clustered at an as-welded, never-stress-relieved joint in
amine-service piping — including small-bore branch welds easy to overlook on a walk-down.

**13. What identifies Caustic Stress Corrosion Cracking?**
Fine, branching, intergranular cracks radiating from a weld or heat-affected zone that never
received stress relief, in caustic service — cracking, with no wall loss, is the tell.

**14. What identifies Chloride Stress Corrosion Cracking?**
Highly branched, transgranular craze-cracking on warm, chloride-exposed austenitic stainless
piping — needs all four factors together: stainless steel, chloride, tensile stress, and
elevated temperature.

**15. What identifies Caustic Corrosion?**
Localized thinning or gouging — no cracking — at a hot-wall point where caustic concentrates
by evaporation; the metal-loss counterpart to Caustic SCC.

**16. What identifies Hydrochloric (HCl) Acid Corrosion?**
Sharp, localized pitting or grooving right at the point where water first condenses out of a
vapor stream, often worsened by under-treated wash water.

**17. What identifies Sour Water Corrosion (Acidic), and what's its piping-specific hot
spot?**
General or localized thinning wherever an acidic, sour-gas-bearing water phase pools; a
deadleg, low point, or poorly sloped horizontal run — where line slope decides whether the
phase keeps moving or settles — is the piping-specific hot spot.

**18. What identifies Sulfidation?**
General metal loss beneath a visible sulfide scale in a high-temperature, sulfur-bearing
stream with no meaningful hydrogen present; chromium content is the main resistance lever.

**19. What identifies Atmospheric Corrosion?**
General rust and scale on an exposed, uncoated or poorly coated exterior surface — heaviest
at pooling low points, failed coating, and pipe-to-support contact points.

**20. What identifies Boiler Water / Steam Condensate Corrosion?**
Sharp pitting (dissolved-oxygen attack) or grooved, generalized thinning (dissolved-CO2
attack) inside a steam-generating or condensate-return system — a water-chemistry problem,
not a hydrocarbon-process one.

**21. What identifies Corrosion Under Insulation (CUI), and what's its piping-specific hot
spot?**
Hidden, often severe thinning found only once insulation is removed, worst inside a
temperature band warm enough to sustain corrosion without driving the trapped moisture off
[VERIFY approximate band]; a small-bore attachment where jacketing is hardest to seal is the
piping-specific hot spot.

**22. What identifies Galvanic Corrosion, and what detail decides its severity?**
Accelerated wall loss on the less-noble metal right at a dissimilar-metal joint, with the
more-noble metal largely spared; the size of the anodic metal relative to the cathodic metal
is the severity lever — a small anode against a large cathode corrodes fastest.

**23. What identifies Microbiologically Influenced Corrosion (MIC), and what's its
piping-specific trigger?**
Localized pitting under a raised deposit at a weld, driven by a microbial colony that
stagnant water lets establish itself; standing water left in a line after a hydrotest is
this mechanism's classic piping trigger.

**24. What identifies Soil Corrosion, and what's its piping-specific hot spot?**
Localized pitting at a coating holiday on buried piping; the soil-to-air transition, where a
buried line rises above grade, is the piping-specific hot spot, since coating condition,
moisture, and aeration all change sharply right there.

**25. What identifies Erosion / Erosion-Corrosion?**
Smooth, wavy wall loss that tracks the flow path, concentrated at elbows, tees, reducers,
and control-valve outlets — worse wherever a second phase (entrained solids or droplets)
rides along in the flow.

**26. What identifies Mechanical Fatigue, and what's its piping-specific hot spot?**
A crack at a stress-concentration point that grows with a visible, progressive pattern from
repeated cyclic stress — vibration, thermal cycling, or pulsation; an unsupported small-bore
branch (thermowell, gauge, vent, drain) off a poorly supported run is the piping-specific
hot spot.

**27. What does RP 574 teach about injection-point circuit inspection?**
The inspection extent an injection point needs, given how concentrated and localized
injection-driven damage tends to be right at, and just downstream of, the injection nozzle
[VERIFY qualitative].

**28. What does RP 574 teach about deadleg inspection, and why does it need its own
attention?**
Deadleg susceptibility and inspection practice — a deadleg's low or absent flow lets
whatever the process stream carries settle out and concentrate, so it needs inspection
attention distinct from a flowing run [VERIFY qualitative].

**29. How do RP 574's CUI content and RP 571's CUI mechanism (Chapter 5) differ?**
RP 574 teaches HOW to inspect CUI-susceptible piping conditions — where and how to strip
insulation for a look [VERIFY qualitative]; RP 571 teaches WHAT the CUI mechanism itself is
and why it develops (card 21) — inspection practice versus mechanism identification.

**30. What does RP 574 teach about the soil-to-air interface?**
Inspection practice at the short transition where a buried line rises above grade [VERIFY
qualitative] — the same location Chapter 5 flags as Soil Corrosion's piping-specific hot
spot (card 24).

**31. What does RP 574 teach about CML placement and small-bore/threaded connections?**
Thickness-measurement method and where to place condition-monitoring locations along a
circuit, plus dedicated practice for small-bore and threaded connections — the fittings
easiest to under-inspect on a routine survey [VERIFY qualitative].

**32. How is the API 570 exam day structured? [VERIFY]**
170 questions, 140 scored: 110 closed-book in 2.75 hours, then 60 open-book in 3.75 hours —
a 7.5-hour day, including a 45-minute lunch break, at a Prometric CBT center.

**33. How many exam windows run per year, and in which months? [VERIFY]**
Three — February, June, and October. Do not carry over Book 1's API 510 cadence
(January/May/September) — the two exams run on different calendars.

**34. Are the open-book reference documents paper or on-screen, and what follows from
that? [VERIFY]**
On-screen at the workstation, not candidate-tabbed paper copies; the on-screen viewer offers
search and bookmark-style navigation rather than physical page tabs.

**35. What is the Publications Effectivity Sheet, and how many reference documents does it
govern for this exam? [VERIFY]**
API's published index locking down which edition, addendum, and — for a few documents —
which sections apply to a given exam window; eleven documents at the time of writing.

**36. What is the B31.3 exclusion list, and how should a candidate use it? [VERIFY]**
A published list of roughly thirty ASME B31.3 requirements the exam will NOT test — treat it
as a study-scope weapon, redirecting hours away from excluded families rather than mastering
math that cannot earn points on this exam.

**37. What is a WPS, a PQR, and a WPQ, in one line each?**
WPS = the written welding recipe, written before any production welding. PQR = the
proof-test record showing that recipe genuinely produces sound weld metal. WPQ = proof an
individual welder can follow a qualified procedure — it qualifies the person, not the
procedure.

**38. What makes a welding parameter "essential" rather than "non-essential"?**
Changing an essential variable is understood to meaningfully affect a weld's mechanical
properties, requiring the procedure to be re-qualified with new supporting test data; a
non-essential change needs documentation only, not re-qualification.

**39. What do ASME Section IX's QW-100/200/300/400 series each cover? [VERIFY]**
100 = general requirements/overall scope. 200 = welding procedure qualification (WPS review,
supporting PQR). 300 = welding performance qualification (WPQ, the person). 400 =
essential/nonessential/supplementary-essential variable definitions.

**40. Is brazing content tested under this exam's Section IX scope? [VERIFY]**
No — this exam's Section IX scope is welding only; brazing-qualification content sits
outside it.

**41. What review limits does this exam apply to WPS/PQR/WPQ scenarios? [VERIFY]**
A single welding process per record; SMAW/GTAW/GMAW/SAW only; base metals limited to
P-No. 1/3/4/5/8; no supplemental essential variables considered.

**42. What does ASME Section V Article 1 cover on this exam? [VERIFY]**
General requirements and the calibration concept underlying every examination method that
follows it.

**43. What does Article 2 cover, and what kind of flaw does it best reveal?**
Radiographic examination — best at a buried, volumetric weld flaw such as porosity or slag,
revealing a flaw's presence and general form throughout the material's volume.

**44. What does Article 6 cover, and what beyond the base method is in this exam's
scope? [VERIFY]**
Liquid penetrant examination — a surface method for a surface-breaking flaw — including its
Mandatory Appendices II and III.

**45. What does Article 7 cover, and what technique limit applies on this exam? [VERIFY]**
Magnetic particle examination — limited on this exam to yoke and prod techniques only, not
every industry MT technique.

**46. What does Article 9 cover, and why is it new on this exam versus this series' vessel
book? [VERIFY]**
Visual examination — one of two Articles (with Article 10) added specifically for this
exam's piping stack, absent from the vessel book's own Section V scope.

**47. What does Article 10 cover, and what mandatory appendix travels with it? [VERIFY]**
Leak testing, including its mandatory-appendix direct-pressure bubble test —
the second piping-specific addition to this exam's Section V scope.

**48. What does Article 23, SE-797 cover? [VERIFY]**
Ultrasonic thickness measurement by the manual pulse-echo contact method — it directly
quantifies remaining thickness, rather than locating a discrete flaw.

**49. How many PCC-2 articles are tested on this exam, and how far does their scope
extend? [VERIFY]**
Twelve — Article 101 plus eleven technique articles — with scope extending to each article's
own attached appendices, not just its main body.

**50. Is PCC-2's Article 101 itself a tested repair technique? [VERIFY]**
No. It's introductory, explaining the code's scope and organization — never the answer to a
"which repair method" question.

**51. Which PCC-2 article is the piping-specific tool for wall loss on a run needing
reinforcement without cutting it out? [VERIFY]**
Article 206, the full encirclement steel reinforcing sleeve.

**52. Which PCC-2 article is the piping-specific tool for a bolted, non-welded fix? [VERIFY]**
Article 306, the mechanical clamp repair — for leaking or damaged piping where welding is
undesirable.

**53. Which PCC-2 article fits a discrete, bounded flaw that is likely fully
removable? [VERIFY]**
Article 304, flaw excavation and weld repair.

**54. Which PCC-2 article fits a new attachment welded onto a carbon-steel run that stays
in service, without a shutdown? [VERIFY]**
Article 210, in-service welding.

**55. Which PCC-2 article fits a repaired boundary where a pressure test is impractical to
run? [VERIFY]**
Article 502, NDE in lieu of pressure testing.

**56. Before reading a word of any reference document, how does a scenario's archetype tell
you which document to open first? [VERIFY]**
A calculation points to ASME B31.3; damage/mechanism identification points to API RP 571; a
component inspection-practice question points to API RP 574; a relief-device question
points to API RP 576; a welding-record review points to ASME Section IX; a repair-method
question points to ASME PCC-2. Treat this as a first triage step, not a guarantee a second
document won't be needed.

**57. What are this book's key unit-conversion constants?**
1 in = 25.4 mm; 1 psi = 6.894757 kPa; 1 ft = 0.3048 m; °C = (°F − 32) × 5⁄9; and 1,000 mils =
1 in.

**58. Does risk-based inspection (RBI) replace the base half-remaining-life-plus-cap
interval logic? [VERIFY]**
No — a documented RBI program can adjust an interval within its own governing rules, acting
as a modifier layered on top of the base logic, not a way to bypass it.

**59. Who carries overall responsibility for a piping inspection program, and who may
gather field data under it? [VERIFY]**
The owner/user retains overall program responsibility; qualified technicians can gather
thickness/NDE data, working under or reporting to the certified Authorized Piping Inspector,
depending on the facility's program.

**60. What calculator, if any, is permitted at the testing center? [VERIFY]**
Policy varies by testing center and can change between exam windows — confirm the current
calculator policy directly with API/Prometric before exam day rather than assuming your own
calculator, or any calculator at all, is allowed in the room.

\newpage
