<!-- drafting-notes
Ch 9: NDE Methods for the Piping Inspector — taught from the BOK's own Section III scope
contract (ASME Section V, Articles 1, 2, 6, 7, 9, 10, and 23/SE-797 only), in fully original
words. No Section V article text, requirement lists, or numeric table values are reproduced
— every specific numeric requirement the real Articles specify (density ranges, IQI
selection, exposure geometry, etc.) is taught directionally only, never stated as fact, per
the COPYRIGHT HARD RULE. Scope claims (which Articles/appendices are in scope, the
yoke-and-prod-only limit on Article 7, the mandatory-appendix extensions on Articles 6 and
10) are tagged [VERIFY], all covered by the existing SME-PUNCHLIST row 7 (ASME Section V
article scope for API 570) — referenced here, not duplicated with a new row.

CRITICAL DIFFERENCE FROM BOOK 1: Articles 9 (Visual Examination) and 10 (Leak Testing,
including Mandatory Appendix I Bubble Test - Direct Pressure Technique) are NEW to this
book's scope versus Book 1's API 510 scope (which covered only Articles 1/2/6/7/23). Both
get their own full teaching section (9.5 and 9.6) rather than a passing mention, each with
its own drill coverage, matching the brief's explicit instruction.

Sections: 9.1 Article 1 general requirements, as API 570 (not API 510) is the referencing
code; 9.2 Article 2 radiography as applied to piping girth/butt welds; 9.3 Article 6 liquid
penetrant, including its two mandatory appendices conceptually; 9.4 Article 7 magnetic
particle, yoke and prod only [VERIFY]; 9.5 Article 9 visual examination (NEW), its own full
beat; 9.6 Article 10 leak testing including the Mandatory Appendix I bubble test - direct
pressure technique (NEW), its own full beat, and how it differs from the pressure/tightness
test covered later in Ch 11; 9.7 Article 23/SE-797 manual ultrasonic thickness by pulse-echo
contact method; 9.8 ASME B31.3 Chapter VI and API 570's own general NDE rules, conceptually,
including the same precedence framing Ch 7/8 established for welding; 9.9 matching an NDE
method family to the kind of damage mechanism it is best suited to detect, tying back to
this book's own piping-specific damage-mechanism set.

35 drill Qs (stems-only). Coverage: §9.1 x4, §9.2 x4, §9.3 x4, §9.4 x4, §9.5 x5 (NEW),
§9.6 x5 (NEW), §9.7 x5, §9.8 x2, §9.9 x2.
Correct-answer sequence (generated programmatically with an offset-periodicity and
repeated-4-window check before drafting; options placed directly at their planned letter
while drafting, per convention):
A,B,D,D,B,C,D,C,B,D,A,C,D,B,A,B,B,C,B,D,D,A,A,B,D,C,C,A,C,A,D,A,B,C,C
Tally: A x8 (22.9%), B x9 (25.7%), C x9 (25.7%), D x9 (25.7%). Longest same-letter run = 2
(Q3-Q4 "D,D"; Q20-Q21 "D,D"; Q22-Q23 "A,A"; Q34-Q35 "C,C"). Offset-periodicity check
(k=1..4): 17.6% / 18.2% / 21.9% / 19.4% — all under the 40% defect threshold. No repeated
4-letter window at any pair of positions. No [VERIFY] tag sits on a wrong distractor —
verified by re-reading every option after drafting. No Section V text quoted or closely
paraphrased anywhere; every rule is restated functionally rather than following the code's
own sentence structure or word order. This chapter's prose is written fresh for piping
context (girth welds, branch/fillet welds, external circuits) and is not a copy of Book 1's
equivalent vessel-focused chapter.

GAMEABILITY self-check (post-length-balancing pass, measured after stripping [VERIFY]):
keyed-longest 2/35 = 5.7%; keyed-shortest 3/35 = 8.6% (both well under the 35% threshold).
Em-dash/parenthetical: 0 on keyed lines, 0 on distractor lines — no keyed-only formatting
tell. Absolutes (always/never/only/entirely/exclusively): 0 keyed, 4 distractor, out of 105
distractor option lines — low and not a systematic tell. Comment stripped at build.
-->

\newpage

# Chapter 9 · NDE Methods for the Piping Inspector

## 9.1 How Another Code Invokes Section V — Article 1 General Requirements

**what it is.** ASME Section V is not a stand-alone rulebook that decides, on its own,
which piping circuit needs which examination. It is a toolbox of standardized examination
methods — radiography, liquid penetrant, magnetic particle, visual, leak testing,
ultrasonic, and others — each with its own technical rules for how the method is correctly
performed. A separate code, in this book's case API 570 for in-service piping (or ASME
B31.3 for new construction), is what actually invokes Section V and tells you *which*
method applies to *which* situation on *which* piping circuit. Section V answers "how do I
correctly run this examination and judge its result?" The referencing code answers "do I
need this examination here at all, and by what acceptance standard?"

**why it matters.** An inspector who understands this relationship will not go looking for
inspection-frequency or acceptance-criteria answers inside Section V itself — those live in
the referencing code, most often API 570 for an in-service question. Section V's job is
technical execution: procedure content, equipment performance, examiner qualification
touchpoints, and documentation of the method itself.

**accountability when outside hands do the work.** Article 1 also addresses who stays
accountable when NDE work is farmed out to a subcontractor rather than performed by the
facility's own personnel. The general concept: hiring an outside firm to physically run an
examination does not hand off the facility's overall accountability for that work being
done right and under an adequate program — whoever's hands actually held the probe or
the film, the plant that owns the piping remains on the hook for the quality and
completeness of what came back [VERIFY].

**calibration, conceptually.** Any NDE technique is only as trustworthy as the equipment
producing its readings. Calibration is the practice of checking and adjusting an
examination system's response against known reference standards before relying on it, so a
result can be trusted rather than merely observed.

**inspection vs. examination.** These two words get used carefully in this world.
*Examination* is the hands-on technical task — running the method, generating the data.
*Inspection* is the broader oversight and acceptance role: reviewing that the examination
was done correctly, interpreting what it found, and accepting or rejecting the result
against the applicable standard. A technician examines; an inspector inspects the
examination's adequacy and outcome.

**records.** Article 1's general record-keeping expectation is that whatever gets written
down about an examination should be complete enough to let someone reconstruct, later,
exactly what was examined, by what method, under what parameters, and with what result —
not just a pass/fail mark with no supporting detail.

**on the test.** Questions built on Article 1 tend to test whether you can tell "how the
method works" (Section V) apart from "whether/when it's required here" (API 570 as the
referencing code) — and whether you know that subcontracting the physical work does not
subcontract away the owner/user's responsibility.

**memory hook.** **Section V is the toolbox; API 570 is the one who decides which tool gets
picked up, and when.**

\newpage

## 9.2 Article 2 — Radiographic Examination, as Applied to Piping

**what it is.** Radiography passes penetrating radiation through the material and captures
the result on film (or a digital detector), producing an image where thicker or denser
regions absorb more radiation than thinner or less dense ones — so an internal void,
inclusion, or lack of fusion inside a weld shows up as a distinct pattern against the
surrounding sound metal. Article 2 governs the general rules for performing and evaluating
this method as it is typically applied to a piping circuit's circumferential (girth) butt
welds and longitudinal seam welds.

**required marking.** Before exposure, identifying markers are placed on the pipe so that a
finished radiograph can later be tied back to an exact, traceable location around the
circumference of that specific joint — without this, a flaw visible on film would be nearly
impossible to physically locate afterward on a long run of otherwise-identical pipe.

**IQI type, selection, and placement — the concept.** An image quality indicator (IQI) is a
small, standardized reference piece placed on the part during exposure. It gives a reviewer
a known, built-in benchmark proving the radiograph's sensitivity was adequate to reveal a
flaw of a relevant size — rather than the reviewer having to simply trust that the technique
"should have" caught something. This book does not state which specific IQI or placement
rule applies to a given wall thickness or joint geometry — that is exactly the kind of
numeric/tabular requirement governed directly by Article 2's own text, and reproducing it
here would cross the copyright line this book must never cross.

**density, conceptually.** A radiograph's usefulness depends on the film (or digital image)
being neither too light nor too dark — either extreme washes out the contrast needed to
reliably reveal a flaw. Article 2 controls this density within a workable range; this
chapter deliberately does not restate that numeric range as a fact.

**backscatter control.** A backscatter check confirms the film was not fogged by radiation
scattering back from behind the film holder — a real but easily overlooked source of image
degradation that has nothing to do with the weld itself.

**location markers.** Distinct from the identifying markers discussed above, location
markers pinpoint exactly where on the pipe circumference a specific section of film
corresponds to — so a flaw found on film can be walked directly to its physical spot on the
circuit later.

**records.** A radiographic examination's documentation should establish enough detail —
technique used, film identification, resulting findings — that the examination can be
reviewed and its location revisited by someone who wasn't in the room when it was taken.

**on the test.** Any scenario that asks you to state a specific numeric density value, IQI
percentage, or exposure geometry rule is testing whether you recognize that as belonging to
the real code text rather than to this book's conceptual teaching — this chapter teaches the
*why* and *what for* of each rule, never the literal numeric requirement.

**memory hook.** **Radiography's whole value depends on proof it worked — the IQI, the
density check, and the backscatter check are all forms of that proof, not decoration.**

\newpage

## 9.3 Article 6 — Liquid Penetrant Examination (Including Mandatory Appendices II and III)

**what it is.** Liquid penetrant is a surface method: a low-viscosity liquid is applied to a
cleaned surface and drawn by capillary action into any surface-breaking discontinuity. After
a dwell period, excess penetrant is removed from the surface, a developer is applied to draw
trapped penetrant back out, and the resulting bleed-out is interpreted against the
background. Article 6 is the source Article covering how this method is correctly set up
and run.

**the general sequence.** Surface cleaning comes first — any contaminant left in a
discontinuity can block penetrant entry or produce a false indication. Penetrant application
and dwell come next, giving the liquid time to be drawn into any real flaw. Excess removal
follows, taking penetrant off the surface without pulling it back out of a genuine
discontinuity. Developer application then draws the trapped penetrant back to the surface
where it becomes visible, and interpretation closes the sequence.

**mandatory appendices II and III — the concept [VERIFY].** Article 6 carries mandatory
appendices that extend its general rules to specific technique situations the main body of
the Article does not fully spell out on its own. This book does not restate what those
appendices specifically require — only that a candidate should recognize they exist as
testable, binding extensions of Article 6's rules, not optional supplementary reading.

**contaminants.** Oil, scale, coatings, and prior cleaning residues can each interfere with
penetrant entry or produce a misleading indication that has nothing to do with a real
discontinuity — which is why surface preparation is treated as inseparable from the
technique itself, not a separate housekeeping step.

**technique families.** Penetrant systems vary by how the penetrant is visualized (visible
dye under normal light versus fluorescent dye under ultraviolet light) and by how excess
penetrant is removed (water-washable, solvent-removable, or post-emulsifiable), each with
its own trade-offs in sensitivity and field practicality — taught here conceptually, with no
numeric sensitivity value asserted as fact.

**interpretation and documentation.** An indication's size, shape, and location are compared
against the applicable acceptance standard to judge whether it represents a real
discontinuity requiring disposition, and the result is documented with enough detail to
reconstruct what was examined and found.

**on the test.** A scenario describing a false or misleading indication is usually testing
whether you can trace it back to inadequate surface cleaning rather than a real flaw. A
scenario naming a specific appendix number or its literal content is testing recognition
that this book does not restate that level of detail.

**memory hook.** **Clean it, coat it, wipe it, develop it, judge it — and don't skip the
first step, because a dirty surface can lie to every step that follows.**

\newpage

## 9.4 Article 7 — Magnetic Particle Examination (Yoke and Prod Techniques Only)

**what it is.** Magnetic particle examination induces a magnetic field in a ferromagnetic
part and applies fine magnetic particles to the surface. Where a surface-breaking or
near-surface discontinuity interrupts the field, a leakage field forms and pulls particles
into a visible pattern that outlines the flaw — a pattern the particles themselves would
never form on defect-free material.

**scope note [VERIFY].** This book's — and the exam's — Article 7 content is limited to two
specific magnetization techniques: yoke and prod. Other magnetic particle techniques exist
in the broader field of NDE practice but sit outside this book's scope and are not taught
here.

**the yoke technique.** A yoke applies an electromagnet with two contact poles directly
against the part's surface, inducing a local magnetic field between the poles that runs
roughly parallel to the line connecting them — well suited to examining a defined local area
without passing current through the part itself.

**the prod technique.** Prods pass current directly through the part between two handheld
contact points, inducing a circular magnetic field around the current path — useful for
covering a broader area quickly, though contact-point burn risk and current-path control
are practical considerations specific to this technique.

**calibration.** As with any NDE method, the equipment's ability to reliably produce an
adequate examining field is confirmed against known reference standards before field use,
not simply assumed from the equipment's rated specification.

**examination and interpretation.** A relevant particle pattern is evaluated against the
applicable acceptance standard, distinguishing a genuine flaw indication from a
non-relevant pattern caused by a surface irregularity that has nothing to do with an actual
discontinuity.

**documentation and record keeping.** As with the other Section V methods this chapter
covers, the result needs to be documented with enough detail that a later reviewer can
reconstruct what technique was used, where, and with what outcome.

**on the test.** A scenario naming a magnetization technique other than yoke or prod (coil,
central conductor, longitudinal-field induction by other means) is testing whether you
recognize it as outside this chapter's — and the exam's — scoped Article 7 content
[VERIFY].

**memory hook.** **Yoke poles the field between two contact points; prods pass current
straight through the part — same particles, two different ways to make the field.**

\newpage

## 9.5 Article 9 — Visual Examination (New for API 570)

**what it is.** Visual examination is the direct or remotely aided observation of a piping
system's surface condition, configuration, and general state — the examiner's own eye
(assisted, where needed, by lighting, mirrors, borescopes, or cameras) rather than any
instrument that reads a physical property like sound velocity or magnetic leakage. It is
one of the most frequently applied NDE methods on an in-service piping circuit precisely
because so much of a piping system's condition is externally visible without any special
equipment at all.

**why this book gives it its own section.** Visual examination sits outside Book 1's
vessel-focused Section V scope entirely — this is genuinely new content for the piping
exam, not a minor extension of familiar material [VERIFY]. A piping system's sheer physical
extent, and the fact that so much of it runs externally exposed along pipe racks, through
pipe rack crossings, and past soil-to-air interfaces, makes direct visual observation a
uniquely powerful and uniquely piping-relevant tool — one this book treats with the same
weight as any other scoped Article.

**physical requirements.** Article 9 addresses the physical conditions an examiner needs to
reliably see what needs to be seen — adequate lighting, adequate access to the surface being
evaluated, and a viewing position and distance close enough to resolve relevant surface
detail. None of these are restated here as specific numeric values; the concept is that
visual examination's reliability depends on the examiner genuinely being able to see the
surface, not merely being near it.

**procedure and technique — direct versus remote.** Direct visual examination relies on the
examiner's own eye placed close enough to the surface to evaluate it firsthand. Remote
visual examination substitutes an aid — a mirror, a borescope threaded into an inaccessible
space, or a camera — to extend the examiner's effective reach into locations a direct
examination cannot physically access, such as the interior of a piping run or a heavily
congested pipe rack.

**evaluation.** What is directly (or remotely) observed is compared against the applicable
acceptance criteria to judge condition — coating breakdown, external corrosion, mechanical
damage, insulation condition suggestive of trapped moisture, or any other visually
detectable indication of a developing problem.

**documentation and record keeping.** As with every other Section V method, a visual
examination's record needs to establish what was examined, by what technique (direct or
remote), and with what result, in enough detail to support later review.

**on the test.** A scenario describing an inspector walking a piping circuit and noting
coating failure, insulation damage, or an external corrosion indication is testing whether
you recognize visual examination as the method actually being performed — and that its
result still needs to be documented and evaluated against acceptance criteria like any other
NDE method, not simply noted informally.

**memory hook.** **Visual examination is new to this exam's Section V scope for a reason —
so much of a piping system's condition is written on its surface, in plain sight, for
whoever knows to look.**

\newpage

## 9.6 Article 10 — Leak Testing, and Its Mandatory-Appendix Direct-Pressure Bubble Test (New for API 570)

**what it is.** Leak testing is an NDE method family aimed squarely at one question: does
the pressure boundary actually hold without a through-leak, under an applied pressure
differential? Unlike the surface- and volumetric-flaw methods covered earlier in this
chapter, leak testing does not characterize a discontinuity's size or shape — it simply
detects whether fluid (typically a gas) is escaping through the boundary somewhere.

**why this book gives it its own section.** Like Article 9, Article 10 sits outside Book
1's vessel-focused Section V scope — genuinely new content for this exam, not a minor
extension [VERIFY]. Piping systems accumulate leak-prone connection points — flanged
joints, threaded connections, valve packing, small-bore branch fittings — at a rate a
single vessel shell rarely does, which is part of why leak testing earns its own dedicated
Article for a piping-focused code.

**how Article 10's internal-pressurization bubble check works [VERIFY].** In this
technique, the system under test is pressurized from within using a gas, and a
bubble-forming solution is applied to the outside of the joints and areas of interest.
Where the internal pressure is escaping through a through-wall opening, gas passing through
that opening forms visible bubbles in the solution on the outside — a directly observable,
low-cost way to both detect a leak and pinpoint its exact location on the surface.

**procedures, equipment, and calibration.** Article 10 addresses what equipment is adequate
to reliably detect and evaluate a leak of the relevant sensitivity, and expects that
equipment's performance be confirmed through appropriate calibration practice before it is
relied upon — the same underlying discipline every other Section V method in this chapter
applies.

**test and evaluation.** The test itself applies the pressure differential and holds it for
long enough to give any real leak the opportunity to reveal itself, and the evaluation step
distinguishes a genuine through-leak indication (a bubble stream that persists and grows)
from a non-relevant artifact (a stray surface bubble with no persistent source).

**documentation and record keeping.** As with the other methods in this chapter, the leak
test's record should establish what was tested, by what technique, at what test pressure,
and with what result.

**leak testing versus the repair-confirmation pressure test.** Chapter 11 later covers
pressure and tightness testing as a step performed *after* a repair or alteration is
completed, to prove the repaired boundary holds under a load above normal operating
pressure — a broader, code-required strength-and-tightness proof of newly completed work.
Article 10 leak testing is narrower: it is an NDE method focused specifically on detecting a
through-leak, and it can be applied in situations having nothing to do with a recent repair
at all.

**on the test.** A scenario describing bubbles forming at a joint under an applied internal
pressure is testing recognition of the Mandatory Appendix I direct-pressure bubble
technique specifically. A scenario asking you to distinguish "did this hold pressure without
leaking" from "does this repaired joint meet the strength/tightness standard for returning
to service" is testing the leak-testing-versus-pressure-test distinction above.

**memory hook.** **Leak testing answers one question — is it leaking — and the bubble test
answers it by making the leak visible where it lives.**

\newpage

## 9.7 Article 23 / SE-797 — Manual Ultrasonic Thickness by Pulse-Echo Contact Method

**what it measures.** This method determines a piping component's wall thickness at a
specific point by sending an ultrasonic pulse into the material through a handheld
transducer and timing how long the pulse takes to travel to the far (inside) surface,
reflect, and return. Because sound travels through a given material at a known,
characteristic velocity, that round-trip time converts directly to a thickness value —
this is the workhorse method behind every condition-monitoring-location reading discussed
earlier in this book.

**how it works, conceptually.** The transducer both sends and receives the ultrasonic
pulse. A couplant — typically a gel or liquid — fills the microscopic air gap between the
transducer face and the pipe surface, because sound energy transmits extremely poorly
across an air gap and would otherwise never enter the material at all.

**couplant.** Without adequate couplant, the instrument may return no reading, an
unreliable reading, or a false low reading — treating couplant as optional or incidental to
the technique is a common misunderstanding this chapter corrects directly.

**error sources — curvature.** On small-diameter pipe, the surface curves away sharply
beneath the transducer face, which can reduce contact quality and skew the returned signal
if the transducer is not seated and oriented carefully — a piping-specific concern that
rarely arises on the flatter surfaces of a large vessel shell.

**error sources — temperature and scale.** A meaningful temperature difference between
calibration and field measurement shifts the material's sound velocity, which can skew a
thickness reading taken far from the calibration condition. Surface scale, if not removed,
adds an additional layer the sound pulse must cross and can likewise distort the reading.

**calibration.** The instrument's response is checked against a known reference thickness
before field readings are relied upon, confirming the conversion from round-trip time to
thickness is currently accurate for the material and conditions in use.

**the specific procedure — paragraph 7 [VERIFY].** Article 23's SE-797 practice contains
the specific procedural steps for manual ultrasonic thickness measurement; this book does
not restate that procedural text, only that a candidate should recognize it as the source
for step-by-step technique detail beyond what is taught conceptually here.

**on the test.** A scenario describing an unexpectedly low or erratic thickness reading is
often testing whether you can identify couplant loss, poor contact from curvature, or a
temperature/calibration mismatch as the likely cause, rather than assuming the reading
reflects genuine metal loss.

**memory hook.** **No couplant, no signal — and a curved or hot surface can quietly lie to
a transducer that isn't seated and calibrated correctly.**

\newpage

## 9.8 ASME B31.3 Chapter VI and API 570's General NDE Rules

**B31.3 Chapter VI, conceptually.** ASME B31.3's own NDE chapter establishes the general
framework for when and how examination methods apply across process piping as originally
designed and fabricated — which method families are appropriate to which joint types and
service classifications, and how much of a given population of joints needs to be examined
for a given service. This book does not restate any specific extent-of-examination
percentage or numeric requirement from that framework as fact; the concept to take away is
that B31.3 sets original-construction NDE expectations the same way it sets original
pressure-design expectations, and that extent generally scales with the severity of
consequence a given service represents.

**API 570's own general NDE rules.** API 570, as the in-service code, carries its own
general rules for when and how NDE applies to piping already in service — method selection
driven by the damage mechanism actually expected in a given circuit's service, and the
extent and frequency of examination shaped by the risk and consequence that circuit
represents, rather than by the original-construction rules alone.

**precedence, consistent with the welding chapters.** Chapters 7 and 8 established that
wherever API 570 states its own welding-related rule covering the same ground as ASME
B31.3, API 570's rule governs. The same underlying relationship applies to NDE: API 570, as
the in-service code, governs wherever it states its own in-service NDE-related rule
covering the same ground B31.3 addresses from a new-construction perspective [VERIFY].

**why this distinction matters.** A piping circuit already in service is not being newly
designed and fabricated — its in-service condition, damage history, and risk profile drive
what examination it actually needs now, which is exactly the perspective API 570 (not
B31.3's original-construction framework) is built to answer.

**on the test.** A scenario contrasting "what NDE did the original fabrication code call
for" against "what NDE does this in-service circuit need now, given its condition and
service" is testing whether you route the in-service question to API 570 rather than to
B31.3's original-construction framework.

**memory hook.** **B31.3 sets the NDE expectations for building it; API 570 sets the NDE
expectations for keeping it — and API 570 wins wherever the two overlap in service.**

## 9.9 Matching an NDE Method to the Damage Mechanism

**what it is.** No single NDE method detects every kind of damage equally well. Choosing
the right method starts with recognizing what *form* the expected damage mechanism is
likely to take, then matching that form to the method family built to find it.

**surface-breaking mechanisms.** A mechanism that produces cracking originating at the
surface — such as chloride stress corrosion cracking, caustic stress corrosion cracking, or
amine stress corrosion cracking — is best matched to liquid penetrant or magnetic particle
examination, both of which are built specifically to reveal a surface-breaking
discontinuity.

**volumetric/internal weld flaws.** A concern about internal weld quality — porosity, lack
of fusion, inclusions buried within the weld metal — is best matched to radiography, which
reveals internal features that a surface method cannot reach at all.

**general or localized thinning.** A mechanism that removes metal rather than cracking it —
erosion, general corrosion, sulfidation, corrosion under insulation — is best matched to
ultrasonic thickness measurement to quantify the loss, typically paired with visual
examination of the external condition where the mechanism is likely to be found.

**through-wall leakage.** Once a mechanism is suspected of having actually breached the
wall, leak testing is the method built to directly confirm whether the boundary is holding
or not — a different question than characterizing a flaw that has not yet penetrated.

**externally visible conditions.** Atmospheric corrosion, coating breakdown, and a
soil-to-air interface's visible condition are typically first identified through visual
examination, often before any other method is even called for.

**on the test.** A scenario naming a specific damage mechanism from this book's damage
mechanism coverage and asking "which method would you reach for first" is testing exactly
this matching skill — form of damage to method family, not memorized pairs.

**memory hook.** **Cracks surface, flaws hide inside a weld, thinning is measured, leaks are
tested for, and the outside is looked at first — match the damage's form to the method built
for that form.**

\newpage

## Chapter 9 Drill — NDE Methods for the Piping Inspector

**Q1.** What is ASME Section V's fundamental relationship to a code that references it,
such as API 570?

A. Section V governs how a method is run; the referencing code decides when it applies
B. Section V decides on its own which piping circuits require NDE, with no referencing
   code involved
C. Section V sets the acceptance criteria for every examination method it happens to
   describe
D. Section V applies mainly to shop-fabricated joints and rarely covers any field weld at all

**Q2.** Per Article 1, when an owner/user contracts an outside firm to physically perform an
NDE examination, what happens to accountability for that work?

A. Accountability transfers largely to the outside firm the moment the service contract is
   signed
B. Subcontracting the physical work does not transfer away the owner/user's overall
   accountability for it
C. Accountability is automatically split fifty-fifty regardless of what the contract terms
   state
D. Accountability becomes relevant mainly if the subcontracted firm's certification is
   later found lacking

**Q3.** What is the general purpose of calibration, as Article 1 frames the concept?

A. Calibration is meant to replace the need for an examiner's own interpretation of a
   result
B. Calibration matters mainly for radiographic film processing, not for any other NDE
   method
C. Calibration becomes optional once equipment has already been calibrated at the factory
D. Calibration checks a system's response against known standards so results can be
   trusted

**Q4.** How does this chapter distinguish "examination" from "inspection" under Article 1's
general framework?

A. Examination is the broad oversight role, while inspection is the narrower hands-on
   technical task
B. The two terms are treated as functionally identical in this chapter, with no real
   distinction drawn between them
C. Examination applies mainly to radiography, while inspection covers every other method in
   this chapter
D. Examination generates the data hands-on; inspection reviews and accepts that data's
   adequacy and result

**Q5.** What does Article 2 radiography generally reveal about a piping girth weld?

A. Surface-breaking cracks mainly, since radiography cannot reach anything below the surface
B. Internal flaws such as voids or lack of fusion, seen as density variations
C. The weld's external reinforcement profile alone, not any condition found beneath the
   surface
D. Whether the weld metal's chemistry precisely matches the surrounding base metal's
   chemistry

**Q6.** What is the general purpose of an image quality indicator (IQI) placed on a
radiograph?

A. To replace the largely separate requirement for a backscatter check behind the film
B. To physically strengthen the joint against failure during the radiographic exposure step
C. To give a reviewer a known, built-in proof the radiograph's sensitivity was adequate
D. To indicate exactly which specific welder actually produced the joint being examined

**Q7.** Why does Article 2 control radiographic density within a workable range?

A. Because higher density typically improves flaw detection with no meaningful tradeoff at
   all
B. Because density has no measurable effect whatsoever on a radiograph's overall
   usefulness
C. Because density mainly ever matters for digital detectors and rarely matters at all for
   film
D. Because density that is too light or too dark washes out a flaw's needed
   contrast

**Q8.** What does a backscatter check confirm during a radiographic exposure?

A. That the weld's penetration depth met a specific minimum requirement for that joint
B. That the IQI happened to be placed on the correct side of the part
C. That the film was not fogged by radiation scattering back from behind the holder
D. That the exposure time was matched to the pipe's nominal wall thickness

**Q9.** What is the general sequence of a liquid penetrant examination, as this chapter
teaches it?

A. Developer application first, then penetrant application, then a final surface cleaning
B. Surface cleaning, penetrant dwell, excess removal, developer, then interpretation of
   results
C. Magnetization of the part first, then penetrant application performed without any
   prior surface cleaning
D. Interpretation of results first, followed afterward by cleaning and penetrant
   application

**Q10.** What is the general role of Article 6's mandatory appendices, as this chapter
frames them?

A. They replace the main body's rules largely for every liquid penetrant examination run
B. They apply mostly to radiographic film processing and rarely to penetrant testing
C. They exist as optional guidance material carrying no testable content of their own
D. They extend Article 6's rules to situations its main body doesn't fully address

**Q11.** Why does Article 6 address surface contaminants before penetrant application?

A. A contaminated surface can mask a flaw or produce a misleading indication
B. Contaminants mainly affect radiographic film density and rarely affect penetrant testing
C. Contaminants improve penetrant dwell time and so should deliberately be left in place
D. Contaminant control is a concern mainly for magnetic particle testing, not for penetrant

**Q12.** What does Article 6's documentation and record-keeping expectation generally
require?

A. A bare pass/fail mark with no supporting detail, leaving no way to reconstruct what
   was actually examined
B. Nothing at all, since liquid penetrant results are treated as self-evident
C. Enough detail to reconstruct what was examined, by what method, with the result
D. A record signed mostly by the piping engineer, and rarely by the examiner

**Q13.** Per Article 7's exam scope, which magnetic particle techniques are in bounds?

A. Coil technique mainly, limited strictly to long cylindrical sections of pipe
B. All magnetic particle techniques whatsoever, applied without any scope limitation
C. Central conductor technique mainly, applied through the entire bore of the pipe
D. Yoke and prod techniques mainly, with every other technique out of scope

**Q14.** How does the yoke technique generally establish a magnetic field for examination?

A. By passing electrical current directly through the part between two handheld prod
   contacts
B. By applying a two-pole electromagnet against the surface to induce a local field
C. By immersing the entire part in a sealed magnetic particle bath under vacuum
D. By inducing a field indirectly, mainly through separate radiographic exposure equipment

**Q15.** How does the prod technique generally establish a magnetic field for examination?

A. By passing current directly through the part between two handheld contact probes
B. By applying a fixed electromagnet yoke against the part's surface at two poles
C. By threading a conductor lengthwise through the entire bore of the pipe
D. By using mainly a permanent magnet, with absolutely no applied current involved

**Q16.** What does Article 7 expect regarding documentation of a magnetic particle
examination?

A. No record is required at all whenever the examination result is negative
B. Documentation sufficient to support a review of what was examined and found
C. Prod-technique results are said to require documentation, while yoke results rarely
   need any
D. A verbal report delivered to the piping engineer fully satisfies the requirement

**Q17.** What role does Article 9 visual examination generally play among the NDE methods
this chapter covers?

A. It is used mainly as a final confirmation after every other method has already failed
B. It is a foundational, frequently used method for directly observing surface condition
C. It applies mostly to piping segments buried largely underground
D. It is limited strictly to confirming weld filler metal chemistry alone

**Q18.** What do Article 9's physical requirements for visual examination generally
address?

A. The precise chemical composition of the base metal being examined
B. The specific brand of camera equipment permitted for a remote visual examination
C. Conditions such as adequate lighting and access for the examiner to see
D. The maximum ambient temperature permitted during any NDE method whatsoever

**Q19.** What distinction does this chapter draw between direct and remote visual
examination technique?

A. Direct visual examination is rarely permitted on any in-service piping system at all
B. Direct visual uses the examiner's own eye; remote visual uses aids like borescopes
C. Remote visual examination eliminates the need for any documentation of the result
D. Direct and remote visual examination differ mainly in cost, and rarely in method

**Q20.** What does the evaluation step of a visual examination generally involve?

A. Comparing the examined surface mainly against a single prior-inspection photograph
B. Immersing the part fully in a developer solution to reveal a hidden penetrant
   indication there
C. Measuring wall thickness directly with a calibrated ultrasonic transducer instead
D. Comparing what was observed against the applicable acceptance criteria to judge
   condition

**Q21.** Why does this chapter give Article 9 visual examination its own dedicated teaching
section, distinct from Book 1's vessel-focused NDE scope?

A. Because visual examination was previously untested on any API certification exam at all
B. Because piping systems supposedly rarely require any other NDE method
C. Because Article 9 supposedly replaces the need for ultrasonic thickness measurement
D. Because Article 9 is newly scoped for API 570, unlike Book 1's scope

**Q22.** What does Article 10 leak testing generally confirm about a piping system?

A. Whether the pressure boundary holds without a through-leak under applied pressure
B. The exact chemical composition of the pipe material at that specific location
C. The remaining corrosion allowance at one specific condition-monitoring location on the pipe
D. Whether a weld's mechanical properties meet a specific minimum required strength value

**Q23.** What is the general purpose of Article 10's mandatory-appendix direct-pressure bubble test?

A. It pressurizes the system internally and watches for bubbles forming on the outer
   surface
B. It applies a penetrant dye externally to detect surface-breaking cracks mainly
C. It uses radiographic film placed against the surface to detect internal porosity
D. It measures wall thickness at that location using a calibrated ultrasonic transducer

**Q24.** What does Article 10 generally require regarding equipment used for leak testing?

A. No calibration is ever required at all for any leak-testing equipment used
B. Equipment adequate to detect and evaluate a leak, confirmed through calibration
C. Equipment manufactured under one particular proprietary industry standard, and no
   other
D. Equipment identical in every respect to whatever magnetic particle equipment uses

**Q25.** How does this chapter distinguish Article 10 leak testing from the pressure and
tightness testing covered later as a repair-confirmation step?

A. They are treated as the same activity, just performed under two different code names
B. Leak testing is mainly ever performed before fabrication and rarely after any repair
C. Pressure and tightness testing supposedly rarely uses any bubble-test technique
D. Leak testing detects a through-leak; the repair-confirmation test proves strength and
   tightness

**Q26.** What does Article 10's documentation and record-keeping expectation generally
require?

A. No record at all is needed whenever the test result happens to come back negative
B. A record limited strictly to noting the pressure gauge's own serial number
C. A record sufficient to establish what was tested, by what method, and the result
D. A verbal confirmation delivered directly to the owner/user fully satisfies the
   requirement

**Q27.** What does Article 23 / SE-797 manual ultrasonic pulse-echo contact examination
generally measure?

A. The exact chemical composition of the pipe wall at that specific location
B. The presence of surface-breaking cracks mainly, at that specific location
C. Wall thickness, by timing a sound pulse's round trip through the material
D. The magnetic permeability of the base metal at that specific location

**Q28.** Why does manual ultrasonic thickness measurement require a couplant between the
transducer and the pipe surface?

A. To eliminate the thin air gap that would otherwise block sound energy from
   entering
B. To chemically clean the surface thoroughly before measurement even begins
C. To magnetize the surface so magnetic particles are retained there
D. To provide visual contrast that helps in interpreting the resulting reading

**Q29.** Why does small-diameter pipe curvature introduce a potential error source for
manual ultrasonic thickness measurement?

A. Curvature has no measurable effect at all on any ultrasonic reading ever taken
B. Curvature mainly affects radiographic exposure geometry, rarely any ultrasonic reading
C. Poor transducer contact on a tightly curved surface can distort the sound path
D. Curvature prevents any couplant whatsoever from ever being applied to the surface

**Q30.** Why must an ultrasonic thickness instrument be calibrated against a known reference
standard before use?

A. To confirm readings can be trusted against a known thickness before relying on them
B. Calibration is mainly required once per year, no matter how often it is used
C. Calibration supposedly eliminates the need for any couplant during measurement
D. Calibration is treated as optional whenever the transducer happens to be brand new

**Q31.** Why can a significant temperature difference between calibration and field
measurement affect an ultrasonic thickness reading?

A. Temperature is said to have no effect whatsoever on sound velocity through metal
B. Temperature is said to matter mainly for radiographic film processing, not for UT
C. Temperature changes are said to affect mainly the instrument's display brightness
D. Sound velocity shifts with temperature, so a distant-temperature reading can be skewed

**Q32.** What does ASME B31.3 Chapter VI generally establish regarding NDE, conceptually?

A. General rules for when and how examination methods apply across the process piping
   code
B. A complete duplicate of every ASME Section V article's own technical content
C. A requirement that mainly radiography may ever be used on process piping anywhere
D. A rule that NDE is rarely required once a system has passed a pressure test

**Q33.** How does this chapter frame API 570's own general NDE rules relative to ASME
B31.3, consistent with the precedence concept taught earlier for welding?

A. API 570 is said to carry no NDE-related rules of its own at all
B. Where API 570 states its in-service NDE rule on the same ground, it governs
C. B31.3 is claimed to typically govern over API 570 for any in-service piping decision
D. The two codes' NDE rules are treated as interchangeable, with no precedence at all

**Q34.** Which NDE method family from this chapter is best matched to detecting a
surface-breaking mechanism such as chloride stress corrosion cracking?

A. Leak testing, since stress corrosion cracking is claimed to typically leak first
B. Ultrasonic thickness measurement alone, since cracking is said to reduce thickness
   uniformly
C. Liquid penetrant or magnetic particle examination, both built for surface-breaking
   flaws
D. Radiography alone, since surface-breaking cracking is claimed to rarely reach the surface

**Q35.** Which combination of methods from this chapter best matches a general or localized
thinning mechanism such as corrosion under insulation?

A. Liquid penetrant alone, since thinning mechanisms are claimed to typically break the surface
B. Radiography alone, since thinning is claimed to rarely affect an ultrasonic reading
C. Visual examination of external condition plus ultrasonic thickness measurement together
D. Magnetic particle examination alone, regardless of the specific material type involved

### Answer key

**Q1: A** Section V governs the method's technical execution; the referencing code (API
570) decides when it applies and by what standard.  
**Q2: B** Subcontracting the physical work does not subcontract away the owner/user's
overall accountability.  
**Q3: D** Calibration checks equipment response against known reference standards so
results can be trusted.  
**Q4: D** Examination is the hands-on data-generating task; inspection reviews and accepts
the examination's adequacy and result.  
**Q5: B** Radiography reveals internal discontinuities as density variations against sound
weld metal.  
**Q6: C** An IQI gives the reviewer a known, built-in reference proving adequate
radiographic sensitivity.  
**Q7: D** Density that is too light or too dark washes out the contrast needed to reveal a
flaw.  
**Q8: C** A backscatter check confirms the film was not fogged by radiation scattering back
from behind the holder.  
**Q9: B** Cleaning, penetrant application and dwell, excess removal, developer, then
interpretation.  
**Q10: D** The mandatory appendices extend Article 6's general rules to specific technique
situations.  
**Q11: A** A contaminated surface can mask a real discontinuity or produce a false
indication.  
**Q12: C** Documentation should be detailed enough to reconstruct what was examined and
found.  
**Q13: D** The exam's Article 7 scope is limited to yoke and prod techniques only.  
**Q14: B** A yoke applies an electromagnet with two contact poles against the surface to
induce a local field.  
**Q15: A** Prods pass current directly through the part between two handheld contact
points.  
**Q16: B** Documentation must be sufficient to support later review of what was examined
and found.  
**Q17: B** Visual examination is a foundational, frequently used method for observing
surface condition and configuration.  
**Q18: C** Physical requirements address conditions like lighting and access needed for
reliable observation.  
**Q19: B** Direct visual uses the examiner's own eye at the surface; remote visual uses aids
to reach inaccessible areas.  
**Q20: D** Evaluation compares what was observed against the applicable acceptance
criteria.  
**Q21: D** Article 9 is newly in scope for API 570, unlike Book 1's narrower vessel-focused
Section V scope.  
**Q22: A** Leak testing confirms whether the pressure boundary holds without a through-leak
under applied pressure.  
**Q23: A** The bubble test pressurizes from within and observes a bubble-forming solution
on the outside for leak evidence.  
**Q24: B** Equipment must be adequate to reliably detect and evaluate a leak, confirmed
through calibration.  
**Q25: D** Leak testing detects a through-leak; the repair-confirmation pressure test is a
broader strength and tightness proof.  
**Q26: C** A leak-test record must establish what was tested, by what technique, and with
what result.  
**Q27: C** Manual ultrasonic pulse-echo measures wall thickness by timing a sound pulse's
round trip.  
**Q28: A** Couplant eliminates the air gap that would otherwise block sound energy from
entering the material.  
**Q29: C** Poor transducer contact on tightly curved surfaces can distort the sound path and
skew the reading.  
**Q30: A** Calibration confirms readings can be trusted against a known thickness before
field use.  
**Q31: D** Sound velocity shifts with temperature, so a reading far from calibration
temperature can be skewed.  
**Q32: A** B31.3 Chapter VI sets general NDE-application rules across the process piping
code, without any restated numeric value.  
**Q33: B** Where API 570 states its own in-service NDE rule covering the same ground as
B31.3, API 570 governs.  
**Q34: C** Liquid penetrant or magnetic particle examination are built to detect
surface-breaking discontinuities.  
**Q35: C** Visual examination of external condition plus ultrasonic thickness measurement
quantifies localized thinning.
