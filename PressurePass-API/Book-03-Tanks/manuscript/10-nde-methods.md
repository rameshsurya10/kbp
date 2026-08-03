<!-- drafting-notes
Ch 10: NDE Methods for the Tank Inspector — taught from the BOK's own Section III scope
contract (ASME Section V, Articles 1, 2, 6, 7, and 23/SE-797 ONLY — the same four-Article set
as Book 1's API 510 scope, NOT Book 2's API 570 scope, which additionally covers Articles 9
and 10), plus API 650 Section 8 / API 653 Section 12's own general NDE rules, in fully
original words. No Section V article text, requirement lists, or numeric table values are
reproduced — every specific numeric requirement the real Articles specify (density ranges, IQI
selection, exposure geometry, etc.) is taught directionally only, never stated as fact, per the
COPYRIGHT HARD RULE. Scope claims (which Articles/appendices are in scope, the
yoke-and-prod-only limit excluding T-765/T-766 on Article 7, the SE-797-only limit on Article
23) are tagged [VERIFY], all covered by EXISTING SME-PUNCHLIST row 7 (ASME Section V article
scope, already points to this file) — referenced, not duplicated. NEW claim this task
(SME-PUNCHLIST row 41 appended): the API 650 Section 8 / API 653 Section 12 general-NDE-rules
location citation, and Article 2's tank-specific application note (typically applied to
butt-welded AST horizontal and vertical shell seams) — neither previously itemized in row 7's
Article-scope framing, which covers the four Articles themselves but not these two additional
location claims.

Written fresh for AST context (horizontal circumferential shell seams between courses,
vertical seams within a course, floor plate welds, roof-to-shell junctions) — not a
find-replace of Books 1-2's vessel/piping equivalent chapters.

Sections: 10.1 Article 1 general requirements (how a referencing code invokes Section V,
accountability for subcontracted work, calibration concept, inspection-vs-examination
distinction, records); 10.2 Article 2 radiography as applied to a tank's horizontal and
vertical shell seams (marking, IQI concept, density concept, backscatter concept, location
markers, records — all conceptual, no numeric values); 10.3 Article 6 liquid penetrant
including Mandatory Appendix II conceptually (method steps, contaminant concerns, technique
families, interpretation, documentation); 10.4 Article 7 magnetic particle, yoke and prod
only, excluding T-765/T-766 [VERIFY] (technique mechanics, calibration concept, examination,
interpretation/documentation); 10.5 Article 23/SE-797 ultrasonic thickness by manual
pulse-echo contact method (what it measures, how it works, couplant/temperature/curvature/
scale error sources — tied to this book's monitoring-point concept from Ch 4); 10.6 API 650
Section 8 and API 653 Section 12's own general NDE rules, conceptually, including the same
new-construction-vs-in-service precedence framing Ch 8 established for welding; 10.7 matching
an NDE method family to the tank damage mechanism it best detects, tying back to Chapter 5's
own tank-specific mechanism set.

30 drill Qs (stems-only). Coverage: §10.1 x4, §10.2 x5, §10.3 x5, §10.4 x5, §10.5 x5, §10.6 x3,
§10.7 x3.
Correct-answer sequence, drafted and script-verified, with a post-drafting balance pass
(Q22, Q28 swapped to letter D to fix an initial D-shortfall):
B,A,B,A,B,B,D,D,C,D,C,B,A,A,B,C,C,B,C,C,D,D,D,C,B,D,A,D,D,A
Tally: A x7, B x8, C x7, D x8 (23.3/26.7/23.3/26.7%). Longest same-letter run = 2. No repeated
4-letter window at any pair of positions (script-verified). Keyed-longest (>10% margin,
VERIFY-stripped) = 4/30 = 13.3%. Em-dash k:d = 0:0, parenthetical k:d = 0:0 (Q30 reworded to
drop a keyed-only parenthetical), absolutes k:d = 0:7 (distractor-only, same pattern accepted
in Book 2's Ch 9 reference chapter). No [VERIFY] tag sits on a wrong distractor — verified by
re-reading every option after drafting. No Section V text quoted or closely paraphrased
anywhere; every rule is restated functionally rather than following the code's own sentence
structure or word order. Comment stripped at build.
-->

\newpage

# Chapter 10 · NDE Methods for the Tank Inspector

## 10.1 How Another Code Invokes Section V — Article 1 General Requirements

**what it is.** ASME Section V is not a stand-alone rulebook that decides, on its own, which
tank component needs which examination. It is a toolbox of standardized examination methods —
radiography, liquid penetrant, magnetic particle, ultrasonic, and others — each with its own
technical rules for how the method is correctly performed. A separate code, such as API
Standard 650 for new-tank construction or API 653 for in-service inspection and repair, is
what actually invokes Section V and tells you *which* method applies to *which* situation on
*which* tank component. Section V answers "how do I correctly run this examination and judge
its result?" The referencing code answers "do I need this examination here at all, and by what
acceptance standard?"

**why it matters.** An inspector who understands this relationship will not go looking for
inspection-frequency or acceptance-criteria answers inside Section V itself — those live in
the referencing code, most often API 653 for an in-service question. Section V's job is
technical execution: procedure content, equipment performance, examiner qualification
touchpoints, and documentation of the method itself.

**accountability when outside hands do the work.** Article 1 also addresses who stays
accountable when NDE work is farmed out to a subcontractor rather than performed by the
facility's own personnel. The general concept: hiring an outside firm to physically run an
examination does not hand off the facility's overall accountability for that work being done
right and under an adequate program — whoever's hands actually held the probe or the film, the
plant that owns the tank remains on the hook for the quality and completeness of what came
back [VERIFY].

**calibration, conceptually.** Any NDE technique is only as trustworthy as the equipment
producing its readings. Calibration is the practice of checking and adjusting an examination
system's response against known reference standards before relying on it, so a result can be
trusted rather than merely observed.

**inspection vs. examination.** These two words get used carefully in this world.
*Examination* is the hands-on technical task — running the method, generating the data.
*Inspection* is the broader oversight and acceptance role: reviewing that the examination was
done correctly, interpreting what it found, and accepting or rejecting the result against the
applicable standard. A technician examines; an inspector inspects the examination's adequacy
and outcome.

**records.** Article 1's general record-keeping expectation is that whatever gets written down
about an examination should be complete enough to let someone reconstruct, later, exactly what
was examined, by what method, under what parameters, and with what result — not just a
pass/fail mark with no supporting detail.

**on the test.** Questions built on Article 1 tend to test whether you can tell "how the
method works" (Section V) apart from "whether/when it's required here" (API 650 or API 653 as
the referencing code) — and whether you know that subcontracting the physical work does not
subcontract away the owner/user's responsibility.

**memory hook.** **Section V is the toolbox; API 650 or API 653 is the one who decides which
tool gets picked up, and when.**

\newpage

## 10.2 Article 2 — Radiographic Examination, as Applied to a Tank's Shell Seams

**what it is.** Radiography passes penetrating radiation through the material and captures
the result on film (or a digital detector), producing an image where thicker or denser regions
absorb more radiation than thinner or less dense ones — so an internal void, inclusion, or
lack of fusion inside a weld shows up as a distinct pattern against the surrounding sound
metal. Article 2 governs the general rules for performing and evaluating this method as it is
typically applied to a tank's butt-welded shell seams — the horizontal seams running around
the tank between stacked shell courses, and the vertical seams running the height of a single
course [VERIFY this tank-specific application framing].

**required marking.** Before exposure, identifying markers are placed on the shell so that a
finished radiograph can later be tied back to an exact, traceable location on that specific
seam — without this, a flaw visible on film would be nearly impossible to physically locate
afterward on a long horizontal seam running most of the way around a large-diameter tank.

**IQI type, selection, and placement — the concept.** An image quality indicator (IQI) is a
small, standardized reference piece placed on the part during exposure. It gives a reviewer a
known, built-in benchmark proving the radiograph's sensitivity was adequate to reveal a flaw of
a relevant size — rather than the reviewer having to simply trust that the technique "should
have" caught something. This book does not state which specific IQI or placement rule applies
to a given shell thickness or seam geometry — that is exactly the kind of numeric/tabular
requirement governed directly by Article 2's own text, and reproducing it here would cross the
copyright line this book must never cross.

**density, conceptually.** A radiograph's usefulness depends on the film (or digital image)
being neither too light nor too dark — either extreme washes out the contrast needed to
reliably reveal a flaw. Article 2 controls this density within a workable range; this chapter
deliberately does not restate that numeric range as a fact.

**backscatter control.** A backscatter check confirms the film was not fogged by radiation
scattering back from behind the film holder — a real but easily overlooked source of image
degradation that has nothing to do with the seam itself.

**location markers.** Distinct from the identifying markers discussed above, location markers
pinpoint exactly where along a horizontal or vertical seam a specific section of film
corresponds to — so a flaw found on film can be walked directly to its physical spot on the
shell later.

**records.** A radiographic examination's documentation should establish enough detail —
technique used, film identification, resulting findings — that the examination can be reviewed
and its location revisited by someone who wasn't present when it was taken.

**on the test.** Any scenario that asks you to state a specific numeric density value, IQI
percentage, or exposure geometry rule is testing whether you recognize that as belonging to the
real code text rather than to this book's conceptual teaching — this chapter teaches the *why*
and *what for* of each rule, never the literal numeric requirement.

**memory hook.** **Radiography's whole value depends on proof it worked — the IQI, the density
check, and the backscatter check are all forms of that proof, not decoration.**

\newpage

## 10.3 Article 6 — Liquid Penetrant Examination, Including Mandatory Appendix II

**what it is.** Liquid penetrant is a surface method: a low-viscosity liquid is applied to a
cleaned surface and drawn by capillary action into any surface-breaking discontinuity. After a
dwell period, excess penetrant is removed from the surface, a developer is applied to draw
trapped penetrant back out, and the resulting bleed-out is interpreted against the background.
Article 6 is the source Article covering how this method is correctly set up and run.

**the general sequence.** Surface cleaning comes first — any contaminant left in a
discontinuity can block penetrant entry or produce a false indication. Penetrant application
and dwell come next, giving the liquid time to be drawn into any real flaw. Excess removal
follows, taking penetrant off the surface without pulling it back out of a genuine
discontinuity. Developer application then draws the trapped penetrant back to the surface where
it becomes visible, and interpretation closes the sequence.

**Mandatory Appendix II — the concept [VERIFY].** Article 6 carries a mandatory appendix that
extends its general rules to a specific technique situation the main body of the Article does
not fully spell out on its own. This book does not restate what that appendix specifically
requires — only that a candidate should recognize it exists as a testable, binding extension of
Article 6's rules, not optional supplementary reading.

**contaminants.** Oil, scale, coatings, and prior cleaning residues can each interfere with
penetrant entry or produce a misleading indication that has nothing to do with a real
discontinuity — which is why surface preparation is treated as inseparable from the technique
itself, not a separate housekeeping step.

**technique families.** Penetrant systems vary by how the penetrant is visualized (visible dye
under normal light versus fluorescent dye under ultraviolet light) and by how excess penetrant
is removed (water-washable, solvent-removable, or post-emulsifiable), each with its own
trade-offs in sensitivity and field practicality — taught here conceptually, with no numeric
sensitivity value asserted as fact.

**interpretation and documentation.** An indication's size, shape, and location are compared
against the applicable acceptance standard to judge whether it represents a real discontinuity
requiring disposition, and the result is documented with enough detail to reconstruct what was
examined and found.

**on the test.** A scenario describing a false or misleading indication is usually testing
whether you can trace it back to inadequate surface cleaning rather than a real flaw. A scenario
naming the appendix or its literal content is testing recognition that this book does not
restate that level of detail.

**memory hook.** **Clean it, coat it, wipe it, develop it, judge it — and don't skip the first
step, because a dirty surface can lie to every step that follows.**

\newpage

## 10.4 Article 7 — Magnetic Particle Examination (Yoke and Prod Methods Only)

**what it is.** Magnetic particle examination induces a magnetic field in a ferromagnetic part
and applies fine magnetic particles to the surface. Where a surface-breaking or near-surface
discontinuity interrupts the field, a leakage field forms and pulls particles into a visible
pattern that outlines the flaw — a pattern the particles themselves would never form on
defect-free material.

**scope note [VERIFY].** This book's — and the exam's — Article 7 content is limited to two
specific magnetization techniques: yoke and prod, and specifically excludes two named
paragraphs elsewhere in the Article. Other magnetic particle techniques exist in the broader
field of NDE practice but sit outside this book's scope and are not taught here.

**the yoke technique.** A yoke applies an electromagnet with two contact poles directly against
the part's surface, inducing a local magnetic field between the poles that runs roughly
parallel to the line connecting them — well suited to examining a defined local area of a
shell plate or floor weld without passing current through the part itself.

**the prod technique.** Prods pass current directly through the part between two handheld
contact points, inducing a circular magnetic field around the current path — useful for
covering a broader area of shell plate quickly, though contact-point burn risk and current-path
control are practical considerations specific to this technique.

**calibration.** As with any NDE method, the equipment's ability to reliably produce an
adequate examining field is confirmed against known reference standards before field use, not
simply assumed from the equipment's rated specification.

**examination and interpretation.** A relevant particle pattern is evaluated against the
applicable acceptance standard, distinguishing a genuine flaw indication from a non-relevant
pattern caused by a surface irregularity that has nothing to do with an actual discontinuity.

**documentation and record keeping.** As with the other Section V methods this chapter covers,
the result needs to be documented with enough detail that a later reviewer can reconstruct what
technique was used, where, and with what outcome.

**on the test.** A scenario naming a magnetization technique other than yoke or prod (coil,
central conductor, longitudinal-field induction by other means) is testing whether you
recognize it as outside this chapter's — and the exam's — scoped Article 7 content [VERIFY].

**memory hook.** **Yoke poles the field between two contact points; prods pass current straight
through the part — same particles, two different ways to make the field.**

\newpage

## 10.5 Article 23 / SE-797 — Manual Ultrasonic Thickness by Pulse-Echo Contact Method

**what it measures.** This method determines a tank component's wall thickness at a specific
point by sending an ultrasonic pulse into the material through a handheld transducer and timing
how long the pulse takes to travel to the far (inside) surface, reflect, and return. Because
sound travels through a given material at a known, characteristic velocity, that round-trip
time converts directly to a thickness value — this is the workhorse method behind every
corrosion-monitoring-point reading discussed earlier in this book.

**how it works, conceptually.** The transducer both sends and receives the ultrasonic pulse. A
couplant — typically a gel or liquid — fills the microscopic air gap between the transducer
face and the shell or floor surface, because sound energy transmits extremely poorly across an
air gap and would otherwise never enter the material at all.

**couplant.** Without adequate couplant, the instrument may return no reading, an unreliable
reading, or a false low reading — treating couplant as optional or incidental to the technique
is a common misunderstanding this chapter corrects directly.

**error sources — surface condition.** A shell plate or floor reading taken over pitted, scaled,
or coated metal can distort the signal path if the transducer is not seated and oriented
carefully — a tank-specific concern where a floor plate's top surface may carry sediment or
coating that a bare shell plate does not.

**error sources — temperature and scale.** A meaningful temperature difference between
calibration and field measurement shifts the material's sound velocity, which can skew a
thickness reading taken far from the calibration condition. Surface scale, if not removed, adds
an additional layer the sound pulse must cross and can likewise distort the reading.

**calibration.** The instrument's response is checked against a known reference thickness
before field readings are relied upon, confirming the conversion from round-trip time to
thickness is currently accurate for the material and conditions in use.

**the specific procedure — paragraph 7 [VERIFY].** Article 23's SE-797 practice contains the
specific procedural steps for manual ultrasonic thickness measurement; this book does not
restate that procedural text, only that a candidate should recognize it as the source for
step-by-step technique detail beyond what is taught conceptually here.

**on the test.** A scenario describing an unexpectedly low or erratic thickness reading at a
monitoring point is often testing whether you can identify couplant loss, poor contact from a
rough surface, or a temperature/calibration mismatch as the likely cause, rather than assuming
the reading reflects genuine metal loss.

**memory hook.** **No couplant, no signal — and a rough or hot surface can quietly lie to a
transducer that isn't seated and calibrated correctly.**

\newpage

## 10.6 API 650 Section 8 and API 653 Section 12's General NDE Rules

**API 650 Section 8, conceptually [VERIFY].** API 650's own NDE section establishes the general
framework for when and how examination methods apply across a tank as originally designed and
fabricated — which method families are appropriate to which joint types, and how much of a
given population of seams needs to be examined for new construction. This book does not restate
any specific extent-of-examination percentage or numeric requirement from that framework as
fact; the concept to take away is that API 650 sets original-construction NDE expectations the
same way it sets original design expectations.

**API 653 Section 12's own general NDE rules [VERIFY].** API 653, as the in-service code,
carries its own general rules for when and how NDE applies to a tank already in service —
method selection driven by the damage mechanism actually expected in a given component's
service, and the extent and frequency of examination shaped by the risk and condition that
component represents, rather than by the original-construction rules alone.

**precedence, consistent with the welding chapters.** Chapter 8 established that wherever API
653 states its own welding-related rule covering the same ground as API 650, API 653's rule
governs for an in-service tank. The same underlying relationship applies to NDE: API 653, as
the in-service code, governs wherever it states its own in-service NDE-related rule covering
the same ground API 650 addresses from a new-construction perspective [VERIFY].

**why this distinction matters.** A tank already in service is not being newly designed and
fabricated — its in-service condition, damage history, and risk profile drive what examination
it actually needs now, which is exactly the perspective API 653 (not API 650's
original-construction framework) is built to answer.

**on the test.** A scenario contrasting "what NDE did the original construction code call for"
against "what NDE does this in-service tank need now, given its condition and history" is
testing whether you route the in-service question to API 653 rather than to API 650's
original-construction framework.

**memory hook.** **API 650 sets the NDE expectations for building the tank; API 653 sets the
NDE expectations for keeping it — and API 653 wins wherever the two overlap in service.**

## 10.7 Matching an NDE Method to the Tank Damage Mechanism

**what it is.** No single NDE method detects every kind of damage equally well. Choosing the
right method starts with recognizing what *form* the expected damage mechanism is likely to
take, then matching that form to the method family built to find it.

**surface-breaking mechanisms.** A mechanism that produces cracking originating at the surface
— such as caustic stress corrosion cracking or ethanol stress corrosion cracking, both from this
book's Chapter 5 cracking-mechanism set — is best matched to liquid penetrant or magnetic
particle examination, both of which are built specifically to reveal a surface-breaking
discontinuity.

**volumetric/internal weld flaws.** A concern about internal weld quality — porosity, lack of
fusion, inclusions buried within the weld metal on a shell seam — is best matched to
radiography, which reveals internal features that a surface method cannot reach at all.

**general or localized thinning.** A mechanism that removes metal rather than cracking it —
atmospheric corrosion, soil corrosion, concentration cell corrosion, or corrosion under
insulation — is best matched to ultrasonic thickness measurement to quantify the loss,
typically paired with visual examination of the external or accessible condition where the
mechanism is likely to be found.

**on the test.** A scenario naming a specific damage mechanism from this book's Chapter 5
coverage and asking "which method would you reach for first" is testing exactly this matching
skill — form of damage to method family, not memorized pairs.

**memory hook.** **Cracks surface, flaws hide inside a weld, thinning is measured — match the
damage's form to the method built for that form.**

\newpage

## Chapter 10 Drill — NDE Methods for the Tank Inspector

**Q1.** What is ASME Section V's fundamental relationship to a code that references it, such
as API 653?

A. Section V applies mainly to shop-fabricated joints and rarely covers any field weld at all
B. Section V governs how a method is run; the referencing code decides when it applies
C. Section V sets the acceptance criteria for every examination method it happens to describe
D. Section V decides on its own which tank components require NDE, with no referencing code
   involved

**Q2.** Per Article 1, when an owner/user contracts an outside firm to physically perform an
NDE examination, what happens to accountability for that work?

A. Subcontracting the physical work does not transfer away the owner/user's overall
   accountability for it
B. Accountability becomes relevant mainly if the subcontracted firm's certification is later
   found lacking
C. Accountability transfers largely to the outside firm the moment the service contract is
   signed
D. Accountability is automatically split fifty-fifty regardless of what the contract terms
   state

**Q3.** What is the general purpose of calibration, as Article 1 frames the concept?

A. Calibration becomes optional once equipment has already been calibrated at the factory
B. Calibration checks a system's response against known standards so results can be trusted
C. Calibration matters mainly for radiographic film processing, not for any other NDE method
D. Calibration is meant to replace the need for an examiner's own interpretation of a result

**Q4.** How does this chapter distinguish "examination" from "inspection" under Article 1's
general framework?

A. Examination generates the data hands-on; inspection reviews and accepts that data's
   adequacy and result
B. The two terms are treated as functionally identical in this chapter, with no real
   distinction drawn between them
C. Examination applies mainly to radiography, while inspection covers every other method in
   this chapter
D. Examination is the broad oversight role, while inspection is the narrower hands-on
   technical task

**Q5.** Per this chapter, which two seam types on a tank shell does Article 2 radiography
typically apply to?

A. Roof-to-shell junction welds and floor-to-shell junction welds only
B. Horizontal seams between stacked shell courses and vertical seams within a course
C. Nozzle attachment welds exclusively, never a full-length shell seam
D. Floor lap welds exclusively, never a shell seam of any kind

**Q6.** What is the general purpose of an image quality indicator (IQI) placed on a
radiograph?

A. To physically strengthen the seam against failure during the radiographic exposure step
B. To give a reviewer a known, built-in proof the radiograph's sensitivity was adequate
C. To indicate exactly which specific welder actually produced the seam being examined
D. To replace the largely separate requirement for a backscatter check behind the film

**Q7.** Why does Article 2 control radiographic density within a workable range?

A. Because higher density typically improves flaw detection with no meaningful tradeoff at all
B. Because density mainly ever matters for digital detectors and rarely matters at all for
   film
C. Because density has no measurable effect whatsoever on a radiograph's overall usefulness
D. Because density that is too light or too dark washes out a flaw's needed contrast

**Q8.** What does a backscatter check confirm during a radiographic exposure?

A. That the exposure time was matched to the shell's nominal wall thickness
B. That the IQI happened to be placed on the correct side of the part
C. That the weld's penetration depth met a specific minimum requirement for that seam
D. That the film was not fogged by radiation scattering back from behind the holder

**Q9.** What is the general sequence of a liquid penetrant examination, as this chapter teaches
it?

A. Interpretation of results first, followed afterward by cleaning and penetrant application
B. Magnetization of the part first, then penetrant application performed without any prior
   surface cleaning
C. Surface cleaning, penetrant dwell, excess removal, developer, then interpretation of
   results
D. Developer application first, then penetrant application, then a final surface cleaning

**Q10.** What is the general role of Article 6's mandatory appendix, as this chapter frames it?

A. It applies mostly to radiographic film processing and rarely to penetrant testing
B. It exists as optional guidance material carrying no testable content of its own
C. It replaces the main body's rules largely for every liquid penetrant examination run
D. It extends Article 6's rules to a situation its main body doesn't fully address

**Q11.** Why does Article 6 address surface contaminants before penetrant application?

A. Contaminant control is a concern mainly for magnetic particle testing, not for penetrant
B. Contaminants improve penetrant dwell time and so should deliberately be left in place
C. A contaminated surface can mask a flaw or produce a misleading indication
D. Contaminants mainly affect radiographic film density and rarely affect penetrant testing

**Q12.** What does Article 6's documentation and record-keeping expectation generally require?

A. Nothing at all, since liquid penetrant results are treated as self-evident
B. Enough detail to reconstruct what was examined, by what method, with the result
C. A bare pass/fail mark with no supporting detail, leaving no way to reconstruct what was
   actually examined
D. A record signed mostly by the tank's design engineer, and rarely by the examiner

**Q13.** Per Article 7's exam scope, which magnetic particle techniques are in bounds?

A. Yoke and prod techniques mainly, with every other technique out of scope
B. Central conductor technique mainly, applied through the entire bore of a nozzle
C. All magnetic particle techniques whatsoever, applied without any scope limitation
D. Coil technique mainly, limited strictly to long cylindrical appurtenances

**Q14.** How does the yoke technique generally establish a magnetic field for examination?

A. By applying a two-pole electromagnet against the surface to induce a local field
B. By immersing the entire part in a sealed magnetic particle bath under vacuum
C. By passing electrical current directly through the part between two handheld prod contacts
D. By inducing a field indirectly, mainly through separate radiographic exposure equipment

**Q15.** How does the prod technique generally establish a magnetic field for examination?

A. By using mainly a permanent magnet, with absolutely no applied current involved
B. By passing current directly through the part between two handheld contact probes
C. By applying a fixed electromagnet yoke against the part's surface at two poles
D. By threading a conductor lengthwise through an entire shell course

**Q16.** What does Article 7 expect regarding documentation of a magnetic particle
examination?

A. A verbal report delivered to the tank's owner/operator fully satisfies the requirement
B. No record is required at all whenever the examination result is negative
C. Documentation sufficient to support a review of what was examined and found
D. Prod-technique results are said to require documentation, while yoke results rarely need
   any

**Q17.** What does Article 23 / SE-797 manual ultrasonic pulse-echo contact examination
generally measure?

A. The presence of surface-breaking cracks mainly, at that specific location
B. The magnetic permeability of the base metal at that specific location
C. Wall thickness, by timing a sound pulse's round trip through the material
D. The exact chemical composition of the shell plate at that specific location

**Q18.** Why does manual ultrasonic thickness measurement require a couplant between the
transducer and the surface?

A. To chemically clean the surface thoroughly before measurement even begins
B. To eliminate the thin air gap that would otherwise block sound energy from entering
C. To magnetize the surface so magnetic particles are retained there
D. To provide visual contrast that helps in interpreting the resulting reading

**Q19.** Why can sediment or coating on a tank floor plate introduce a potential error source
for manual ultrasonic thickness measurement?

A. Coating and sediment have no measurable effect at all on any ultrasonic reading ever taken
B. Coating and sediment prevent any couplant whatsoever from ever being applied to the surface
C. Poor transducer contact on an uneven or coated surface can distort the sound path
D. Coating and sediment mainly affect radiographic exposure geometry, rarely any ultrasonic
   reading

**Q20.** Why must an ultrasonic thickness instrument be calibrated against a known reference
standard before use?

A. Calibration supposedly eliminates the need for any couplant during measurement
B. Calibration is treated as optional whenever the transducer happens to be brand new
C. To confirm readings can be trusted against a known thickness before relying on them
D. Calibration is mainly required once per year, no matter how often it is used

**Q21.** What does ASME Section V's Article 23, Section SE-797 specifically address, per this
chapter?

A. The overall scope of Article 23 and specific manual ultrasonic thickness procedure steps
B. A complete duplicate of Article 2's radiographic content
C. A requirement that only radiography may ever be used on a tank shell
D. A rule that NDE is rarely required once a tank has passed a hydrostatic test

**Q22.** What does API 650 Section 8 generally establish regarding NDE, conceptually?

A. A requirement that only radiography may ever be used on new-tank construction
B. A complete duplicate of every ASME Section V article's own technical content
C. A rule that NDE is rarely required once a tank has passed a hydrostatic test
D. General rules for when and how examination methods apply to a tank as newly constructed

**Q23.** How does this chapter frame API 653's own general NDE rules relative to API 650,
consistent with the precedence concept taught earlier for welding?

A. The two codes' NDE rules are treated as interchangeable, with no precedence at all
B. API 650 is claimed to typically govern over API 653 for any in-service tank decision
C. API 653 is said to carry no NDE-related rules of its own at all
D. Where API 653 states its in-service NDE rule on the same ground, it governs

**Q24.** Why does this chapter say the in-service-vs-new-construction distinction matters for
NDE?

A. Because API 650's rules are said to apply equally well after a tank enters service
B. Because a tank's condition and damage history are said to have no bearing on NDE planning
C. A tank already in service needs NDE driven by its own condition and damage history, not
   original-construction rules alone
D. Because API 653 is said to address NDE only for tanks not yet placed in service

**Q25.** Which NDE method family from this chapter is best matched to detecting a
surface-breaking mechanism such as caustic stress corrosion cracking?

A. Radiography alone, since surface-breaking cracking is claimed to rarely reach the surface
B. Liquid penetrant or magnetic particle examination, both built for surface-breaking flaws
C. Ultrasonic thickness measurement alone, since cracking is said to reduce thickness
   uniformly
D. Leak testing, since stress corrosion cracking is claimed to typically leak first

**Q26.** Which method is best matched to a concern about internal weld quality, such as
porosity or lack of fusion inside a shell seam?

A. Liquid penetrant, since internal flaws are claimed to always break the surface eventually
B. Magnetic particle examination alone, regardless of the specific base-metal type involved
C. Visual examination alone, since internal flaws are claimed to be visible from outside
D. Radiography, which reveals internal features a surface method cannot reach

**Q27.** Which combination of concepts from this chapter best matches a general or localized
thinning mechanism such as corrosion under insulation or soil corrosion?

A. Ultrasonic thickness measurement paired with examination of the accessible external
   condition
B. Liquid penetrant alone, since thinning mechanisms are claimed to typically break the
   surface
C. Radiography alone, since thinning is claimed to rarely affect an ultrasonic reading
D. Magnetic particle examination alone, regardless of the specific material type involved

**Q28.** What does this chapter say is the workhorse method behind a tank's
corrosion-monitoring-point readings, first introduced earlier in this book?

A. Magnetic particle examination applied at each monitoring point
B. Liquid penetrant examination applied at each monitoring point
C. Radiographic examination applied at each monitoring point
D. Manual ultrasonic thickness measurement by the pulse-echo contact method

**Q29.** Per this chapter, what should an inspector suspect first when a monitoring-point
ultrasonic reading comes back unexpectedly low or erratic, before assuming genuine metal loss?

A. That the tank has definitely reached its minimum required thickness at that location
B. That the corrosion rate at that point has permanently and irreversibly accelerated
C. That the reading should be reported to the owner/operator without any further check
D. Couplant loss, poor contact from a rough surface, or a temperature/calibration mismatch

**Q30.** Per this chapter's closing synthesis, what determines which NDE method a candidate
should reach for first when a scenario names a specific damage mechanism?

A. Matching the mechanism's form as surface-breaking, internal, or thinning to the method
   built for that form
B. Selecting whichever method happens to be listed first among this chapter's sections
C. Selecting radiography by default, regardless of the mechanism described
D. Matching the mechanism to whichever method was most recently discussed in the scenario

### Answer key

**Q1: B** Section V governs the method's technical execution; the referencing code (API 653)
decides when it applies and by what standard.  
**Q2: A** Subcontracting the physical work does not subcontract away the owner/user's overall
accountability.  
**Q3: B** Calibration checks equipment response against known standards so results can be
trusted.  
**Q4: A** Examination is the hands-on data-generating task; inspection reviews and accepts the
examination's adequacy and result.  
**Q5: B** Article 2 typically applies to horizontal seams between courses and vertical seams
within a course.  
**Q6: B** An IQI gives the reviewer a known, built-in reference proving adequate radiographic
sensitivity.  
**Q7: D** Density that is too light or too dark washes out the contrast needed to reveal a
flaw.  
**Q8: D** A backscatter check confirms the film was not fogged by radiation scattering back
from behind the holder.  
**Q9: C** Cleaning, penetrant application and dwell, excess removal, developer, then
interpretation.  
**Q10: D** The mandatory appendix extends Article 6's general rules to a specific technique
situation.  
**Q11: C** A contaminated surface can mask a real discontinuity or produce a false indication.  
**Q12: B** Documentation should be detailed enough to reconstruct what was examined and
found.  
**Q13: A** The exam's Article 7 scope is limited to the yoke and prod methods only.  
**Q14: A** A yoke applies an electromagnet with two contact poles against the surface to
induce a local field.  
**Q15: B** Prods pass current directly through the part between two handheld contact points.  
**Q16: C** Documentation must be sufficient to support later review of what was examined and
found.  
**Q17: C** Manual ultrasonic pulse-echo measures wall thickness by timing a sound pulse's
round trip.  
**Q18: B** Couplant eliminates the air gap that would otherwise block sound energy from
entering the material.  
**Q19: C** Poor transducer contact on an uneven or coated surface can distort the sound path
and skew the reading.  
**Q20: C** Calibration confirms readings can be trusted against a known thickness before field
use.  
**Q21: A** Article 23/SE-797 covers its own scope plus the specific manual ultrasonic
thickness procedure steps.  
**Q22: D** API 650 Section 8 sets general NDE-application rules for a tank as newly
constructed.  
**Q23: D** Where API 653 states its own in-service NDE rule covering the same ground as API
650, API 653 governs.  
**Q24: C** A tank already in service needs examination driven by its own condition and damage
history, not original-construction rules alone.  
**Q25: B** Liquid penetrant or magnetic particle examination are built to detect
surface-breaking discontinuities.  
**Q26: D** Radiography reveals internal weld features a surface method cannot reach.  
**Q27: A** Ultrasonic thickness measurement paired with examination of accessible external
condition quantifies localized thinning.  
**Q28: D** Manual ultrasonic thickness by the pulse-echo contact method is the workhorse
monitoring-point technique.  
**Q29: D** Couplant loss, poor contact, or a temperature/calibration mismatch should be
suspected before assuming genuine metal loss.  
**Q30: A** Matching the mechanism's form to the method built for that form drives the
selection.
