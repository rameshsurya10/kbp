<!-- drafting-notes
Ch 9: NDE Methods for the Vessel Inspector — taught from the BOK's own Section III scope
contract (ASME Section V, Articles 1, 2, 6, 7, and 23/SE-797 only), in fully original words.
No Section V article text, requirement lists, or numeric table values are reproduced —
every specific numeric requirement the real Articles specify (density ranges, IQI
percentages, exposure geometry, etc.) is taught directionally only ("density is controlled
within a workable range" rather than any real number) and never stated as a fact, per the
COPYRIGHT HARD RULE. Scope claims (which Articles/appendices are in scope, the yoke-and-
prod-only limit on Article 7) are tagged [VERIFY] with matching SME-PUNCHLIST rows (the
Article 1/2/6/7/23 row already exists from Task 5 planning; a new row is added for the
yoke-and-prod-only limit specifically since it constrains this chapter's entire §9.4).

Sections: 9.1 Article 1 general requirements (how another code invokes Section V,
accountability when a subcontractor performs the work, calibration concept,
inspection-vs-examination distinction, records); 9.2 Article 2 radiography as applied to vessels (marking, IQI
concept, density concept, backscatter concept, location markers, records — all
conceptual, no numeric values); 9.3 Article 6 liquid penetrant (method steps, contaminant
concerns, technique families, interpretation, documentation); 9.4 Article 7 magnetic
particle, yoke and prod only [VERIFY] (technique mechanics, calibration concept,
examination, interpretation/documentation); 9.5 Article 23/SE-797 ultrasonic thickness by
manual pulse-echo contact method (what it measures, how it works, couplant/temperature/
curvature/scale error sources); 9.6 matching NDE method family to damage-mechanism type,
tying back to Chapter 5's mechanism categories (surface-breaking vs. volumetric vs.
thickness-loss).

35 drill Qs (stems-only). Coverage: §9.1 x6, §9.2 x7, §9.3 x6, §9.4 x6, §9.5 x6, §9.6 x4.
Correct-answer sequence (generated programmatically and periodicity-checked before
drafting; options placed directly at their planned letter while drafting, per convention):
B,A,B,C,C,A,C,B,C,B,D,A,D,C,B,B,A,A,D,B,A,D,D,C,D,C,A,D,C,D,B,A,B,D,A
Tally: A x9 (25.7%), B x9 (25.7%), C x8 (22.9%), D x9 (25.7%). Longest same-letter run = 2.
Offset-periodicity check (k=1..4): 11.8% / 27.3% / 21.9% / 19.4% — all well under the 40%
defect threshold. No repeated adjacent 4-block. Full results pasted in the Task 7 report.
No [VERIFY] tag sits on a wrong distractor — verified by re-reading every option after
drafting. No Section V text quoted or closely paraphrased anywhere; every rule is restated
functionally rather than following the code's own sentence structure or word order.
Comment stripped at build.
-->

\newpage

# Chapter 9 · NDE Methods for the Vessel Inspector

## 9.1 How Another Code Invokes Section V — Article 1 General Requirements

**what it is.** ASME Section V is not a stand-alone rulebook that decides, on its own,
which vessel needs which examination. It is a toolbox of standardized examination methods —
radiography, liquid penetrant, magnetic particle, ultrasonic, and others — each with its
own technical rules for how the method is correctly performed. A separate code, such as
ASME VIII Div. 1 for new construction or API 510 for in-service inspection, is what
actually invokes Section V and tells you *which* method applies to *which* situation.
Section V answers "how do I correctly run this examination and judge its result?" The
referencing code answers "do I need this examination here at all, and by what
acceptance standard?"

**why it matters.** An inspector who understands this relationship will not go looking for
inspection-frequency or acceptance-criteria answers inside Section V itself — those live
in the referencing code. Section V's job is technical execution: procedure content,
equipment performance, examiner qualification touchpoints, and documentation of the method
itself.

**accountability when outside hands do the work.** Article 1 also addresses who stays
accountable when NDE work is farmed out to a subcontractor rather than performed by the
facility's own personnel. The general concept: hiring an outside firm to physically run an
examination does not hand off the facility's overall accountability for that work being
done right and under an adequate program — whoever's hands actually held the equipment,
the plant that owns the vessel remains on the hook for the quality and completeness of what
came back [VERIFY].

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
method works" (Section V) apart from "whether/when it's required here" (the referencing
code) — and whether you know that subcontracting the physical work does not subcontract
away the owner/user's responsibility.

**memory hook.** **Section V is the toolbox; the referencing code is the one who decides
which tool gets picked up.**

\newpage

## 9.2 Article 2 — Radiographic Examination, as Applied to Vessels

**what it is.** Radiography passes penetrating radiation through the material and captures
the result on film (or a digital detector), producing an image where thicker or denser
regions absorb more radiation than thinner or less dense ones — so an internal void,
inclusion, or lack of fusion inside a weld shows up as a distinct pattern against the
surrounding sound metal. Article 2 governs the general rules for performing and evaluating
this method as it is typically applied to pressure vessel construction and repair welds.

**required marking.** Before exposure, identifying markers are placed on the part so that a
finished radiograph can later be tied back to an exact, traceable location on the vessel —
without this, a flaw visible on film would be nearly impossible to physically locate
afterward.

**IQI type, selection, and placement — the concept.** An image quality indicator (IQI) is a
small, standardized reference piece placed on the part during exposure. It gives a reviewer
a known, built-in benchmark proving the radiograph's sensitivity was adequate to reveal a
flaw of a relevant size — rather than the reviewer having to simply trust that the
technique "should have" caught something. Selecting the right IQI type, and placing it
appropriately relative to the area being examined, is what makes that built-in proof
meaningful. This book does not state which specific IQI or placement rule applies to a
given thickness or geometry — that is exactly the kind of numeric/tabular requirement
governed directly by Article 2's own text, and reproducing it here would cross the
copyright line this book must never cross.

**density, conceptually.** A radiograph's usefulness depends on the film (or digital image)
being neither too light nor too dark — either extreme washes out the contrast needed to
reliably reveal a flaw. Article 2 controls this density within a workable range; this
chapter deliberately does not restate that numeric range as a fact.

**backscatter control.** A backscatter check confirms the film was not fogged by radiation
scattering back from behind the film holder — a real but easily overlooked source of image
degradation that has nothing to do with the weld itself.

**location markers.** Distinct from the identifying markers discussed above, location
markers pinpoint exactly where on the vessel a specific section of film corresponds to —
so a flaw found on film can be walked directly to its physical spot on the vessel later.

**records.** A radiographic examination's documentation should establish enough detail —
technique used, film identification, resulting findings — that the examination can be
reviewed and its location revisited by someone who wasn't in the room when it was taken.

**on the test.** Any scenario that asks you to state a specific numeric density value, IQI
percentage, or exposure geometry rule is testing whether you recognize that as belonging to
the real code text rather than to this book's conceptual teaching — this chapter teaches
the *why* and *what for* of each rule, never the literal numeric requirement.

**memory hook.** **Radiography's whole value depends on proof it worked — the IQI, the
density check, and the backscatter check are all forms of that proof, not decoration.**

\newpage

## 9.3 Article 6 — Liquid Penetrant Examination

**what it is.** Liquid penetrant is a surface method: a low-viscosity liquid is applied to a
cleaned surface, drawn by capillary action into any surface-breaking flaw, then the excess
surface liquid is removed and a developer draws the trapped penetrant back out, bleeding
it into a visible indication larger than the flaw itself. Article 6 (including its
mandatory appendices [VERIFY]) governs the working technique itself — how it is set up,
run, and judged when applied to vessel welds.

**the method's general sequence.** Surface cleaning first — a contaminated surface can
block penetrant from entering a genuine flaw or produce a false indication of its own,
undermining the whole method before it starts. Then penetrant application and dwell time,
giving the liquid time to work its way into any flaw present. Then removal of excess
surface penetrant, careful enough not to also pull penetrant back out of a real flaw. Then
developer application, which draws trapped penetrant back to the surface and spreads it
into a visible pattern. Finally, interpretation.

**contaminant concerns.** Oil, scale, prior coatings, or even residual cleaning agents left
on the surface are a persistent liquid-penetrant concern precisely because they interfere
with the capillary action the whole method depends on — a technically correct penetrant
and developer applied to a poorly prepared surface can still produce a misleading result.

**technique families.** "Technique family" distinctions include things like visible-dye
versus fluorescent penetrant (affecting how the indication is viewed) and different
approaches to removing excess surface penetrant (water-washable versus solvent-removable
versus other approaches) — each suited to different field conditions, access, and
sensitivity needs.

**interpretation.** Interpretation is the judgment step: deciding whether a developed
indication represents a genuine surface-breaking flaw, or an irrelevant/false indication
from something like a surface scratch, an edge effect, or leftover contamination.

**documentation.** A liquid penetrant record should capture the materials and technique
used, the surface examined, and the resulting indications and their disposition — enough
for someone else to understand what was found and what was done about it.

**on the test.** Watch for scenarios describing a "bleedout" pattern or a developed
indication and asking what step of the method produced it, or whether a described surface
condition (oil film, old paint) would threaten the result — these test the sequence and the
contaminant concept directly.

**memory hook.** **Liquid penetrant only finds what capillary action can reach — a dirty
surface defeats the method before the penetrant is even opened.**

\newpage

## 9.4 Article 7 — Magnetic Particle Examination (Yoke and Prod Only)

**scope note [VERIFY].** The exam's Article 7 content is limited to two specific
techniques — yoke and prod — rather than the full range of magnetic particle techniques
that exist industry-wide (such as coil or central-conductor methods). This chapter teaches
only those two.

**what it is, conceptually.** Magnetic particle examination reveals surface and near-surface
flaws by inducing a magnetic field in the part and then applying fine ferromagnetic
particles to its surface. A flaw disrupts the field enough that particles gather into a
visible pattern right at the flaw's location — the particles are, in effect, drawn to the
"leak" in the field the flaw creates.

**yoke technique.** An electromagnetic yoke with two poles is placed directly against the
part, inducing a magnetic field in the material between the poles; the operator then
examines the area between (and somewhat beyond) the poles for indications.

**prod technique.** Two hand-held electrode prods are pressed against the surface, and
current is passed through the part between them — this generates a local magnetic field
circling the current path, revealing flaws oriented favorably to that local field.

**calibration, in this context.** Calibrating magnetic particle equipment means verifying
the field-generating equipment actually produces an adequate, known field strength before
an operator relies on it to reveal flaws — an under-strength field can simply fail to
reveal a real flaw, with nothing about the process visibly signaling the shortfall.

**examination and interpretation.** Examination is running the technique and observing
where particles gather; interpretation is judging whether that gathering represents a
genuine, relevant surface or near-surface discontinuity, as opposed to an irrelevant
pattern from a surface irregularity, prior grinding marks, or a benign metallurgical
feature.

**documentation and record keeping.** As with the other methods in this chapter, the
record should establish the technique used, what was examined, and the judged disposition
of any indication found.

**on the test.** If a scenario describes a magnetic particle technique that is not yoke or
prod (coil, for example), treat that as a signal the scenario has wandered outside this
chapter's — and the exam's — scoped Article 7 content [VERIFY].

**memory hook.** **Yoke: two poles making a field between them. Prod: two electrodes
pushing current through the part itself. Same goal, different path to the field.**

\newpage

## 9.5 Article 23, SE-797 — Ultrasonic Thickness by Manual Pulse-Echo

**what it measures.** SE-797 covers manual ultrasonic pulse-echo thickness measurement —
the method most vessel inspectors use constantly in the field to track remaining wall
thickness for corrosion-rate and remaining-life work (Chapter 3, Chapter 4).

**how the method works, conceptually.** A transducer sends a short pulse of sound energy
into the material. The pulse travels to the back wall, reflects, and returns to the
transducer. Because sound moves through a given material at a known, characteristic
velocity, the instrument converts the round-trip travel time into a thickness value — the
longer the pulse takes to return, the thicker the material.

**where readings go wrong — couplant.** Sound does not transmit efficiently across an air
gap, so a liquid or gel couplant is used to exclude air between the transducer face and the
part. A missing, thin, or inconsistent couplant layer is one of the most common causes of
an unreliable or simply absent reading.

**where readings go wrong — temperature.** Sound velocity through a material is not
perfectly constant — it shifts with temperature. A reading taken on a hot surface without
accounting for that shift can misstate the true thickness, reading differently than the
same spot would read once cooled.

**where readings go wrong — curvature.** A standard flat-contact transducer assumes
reasonably good, even contact with the surface. On a tightly curved surface — a
small-diameter nozzle or pipe — that contact can become inconsistent or the returning
signal distorted, calling for technique adjustments (such as a contoured shoe) to get a
dependable reading.

**where readings go wrong — scale or coating.** A loose or poorly bonded layer between the
transducer and the true base metal — mill scale, a thick coating, or corrosion product —
can reflect or absorb the sound pulse before it ever reaches the actual back wall,
producing a false reading that looks plausible but is not measuring what the inspector
thinks it is measuring.

**on the test.** A scenario presenting an inconsistent or "jumping" UT reading is almost
always testing whether you can name which of these four culprits — couplant, temperature,
curvature, or surface condition — best explains it.

**memory hook.** **UT thickness is only as good as what's between the transducer and the
true back wall — couplant, heat, curvature, and scale can all get in the way of that path.**

\newpage

## 9.6 Matching NDE Method to Damage-Mechanism Type

**the mapping concept.** Chapter 5 grouped damage mechanisms by how they physically
manifest. This chapter's five methods map naturally onto those categories: a
surface-breaking mechanism (most cracking mechanisms) is best suited to a surface method —
liquid penetrant or magnetic particle. A volumetric, internally embedded flaw (weld
porosity, slag inclusions, lack of fusion buried inside the weld) is best suited to
radiography, since it reveals a flaw's presence and general form throughout the material's
volume rather than only at the surface. General wall loss (most corrosion mechanisms) is
best suited to ultrasonic thickness measurement, which directly quantifies remaining
thickness rather than locating a discrete flaw.

**why this matters on the job and on the test.** Choosing a method that cannot physically
detect the mechanism you're actually worried about wastes the examination entirely — liquid
penetrant will not reveal an internally embedded flaw, and radiography is not an efficient
tool for tracking gradual, distributed wall loss across a large surface. Matching the
method family to the mechanism's expected form is the first decision an inspector makes,
before any procedure-level detail matters at all.

**on the test.** When a scenario names a specific damage mechanism from Chapter 5 and then
asks which NDE method is most appropriate, first classify the mechanism as
surface-breaking, volumetric, or thickness-loss — the right method family usually follows
directly from that classification.

**memory hook.** **Surface flaw → surface method. Buried flaw → radiography. Thinning →
ultrasonic thickness. Match the method to the shape of the problem, not habit.**

\newpage

## Chapter 9 Drill — NDE Methods for the Vessel Inspector

**Q1.** Per Article 1, what is Section V's fundamental relationship to a code like ASME
VIII Div. 1 or API 510 that references it for NDE?

A. Section V independently decides on its own which NDE method is mandatory for any vessel
   or service
B. Section V governs how the method is performed; the code decides when it applies
C. Section V sets the acceptance criteria that the referencing code is then required to
   adopt as its own
D. Section V applies only to radiographic and ultrasonic methods, not to surface
   examination methods

**Q2.** Article 1 addresses who stays accountable when NDE work is farmed out to a
subcontractor instead of performed in-house. Which statement best captures that concept,
per this chapter?

A. The owner/user retains overall responsibility even when a subcontractor performs the
   work
B. A subcontractor automatically assumes all owner/user responsibility the moment it is
   hired
C. Subcontractors are exempt from following the same written procedures as owner/user
   personnel
D. Responsibility only shifts to the subcontractor if the examination result turns out
   unfavorable

**Q3.** What does "calibration" mean, conceptually, as Article 1 frames it for an NDE
technique?

A. A factory setting completed before equipment ships, unrelated to conditions in the field
B. Verifying a system's response against known reference standards so readings can be
   trusted throughout the exam
C. A record-keeping requirement satisfied by noting the equipment's serial number
D. A step performed only after an examination has already failed its written acceptance
   criteria

**Q4.** Article 1 draws a distinction between "inspection" and "examination." How does
this chapter frame that distinction?

A. The two terms are fully interchangeable with no meaningful difference at all between
   them
B. "Examination" refers only to visual methods; "inspection" refers only to volumetric
   methods
C. "Examination" is the technical task; "inspection" is the oversight role reviewing it
D. "Inspection" applies only to new construction; "examination" applies only to in-service
   work

**Q5.** Per Article 1's general record-keeping expectation, what should an NDE record
reliably establish?

A. The technician's personal opinion of the vessel's overall condition
B. The vessel's original purchase price and the vendor's contact information
C. What was examined, by what method, and with what result
D. Nothing beyond a simple pass/fail checkbox with no supporting detail

**Q6.** What is the best summary of Section V's overall scope, per this chapter?

A. A collection of standardized methods, meant to be invoked by other referencing codes
B. A single, self-contained code governing vessel design and fabrication
C. A relief-device sizing standard used for overpressure protection calculations
D. A welding-procedure qualification standard governing both procedure and welder
   performance testing

**Q7.** Per Article 2's general rules as applied to vessels, why does a radiograph require
identifying markers placed on the part before exposure?

A. Markers are strictly cosmetic and add no interpretive value to the finished radiograph
B. Markers exist to satisfy a shop's internal inventory tracking system
C. Markers let a reviewer later tie a specific film to an exact vessel location
D. Markers replace the need for any written examination procedure whatsoever

**Q8.** What is the general purpose of an image quality indicator (IQI) placed on the part
during radiography, per this chapter?

A. To physically strengthen the weld being examined during the radiographic exposure
B. To give the reviewer a known, verifiable reference proving adequate radiographic
   sensitivity
C. To replace the need for film density measurement
D. To indicate the technician's certification level printed directly on the film

**Q9.** Conceptually, why does Article 2 govern the allowable density of a radiographic
film?

A. Density has no bearing on whether a flaw is visible on the finished film
B. Density matters for long-term storage and archiving purposes
C. A film too light or dark loses contrast needed to show a flaw
D. Density is determined solely by the finished radiograph's storage conditions after
   processing

**Q10.** What does a backscatter check on a radiograph verify, per this chapter?

A. That the correct image quality indicator (IQI) was selected for the exposure
B. That the film wasn't fogged by scattering from behind the holder
C. That the vessel's wall thickness meets minimum required values
D. That the exposure time matched the written procedure exactly as specified

**Q11.** Why does Article 2 require location markers distinct from the identifying markers
already discussed?

A. Location markers are optional decorative additions with no technical purpose
B. Location markers indicate only the technician's name and certification number
C. Location markers replace the need for any identifying markers on the film at all
D. Location markers pinpoint exactly where on the vessel a film section was taken from

**Q12.** What should a radiographic examination record generally establish, per this
chapter's records concept?

A. Enough detail to allow the examination to be reviewed later
B. The film's storage shelf location within the records room
C. The technician's personal preference for a particular film brand
D. Nothing beyond an overall accept/reject stamp with no supporting detail

**Q13.** Per this chapter, what is the general scope of Article 2 as applied to vessels?

A. It governs only postweld heat treatment procedures and cooling rate control after
   welding
B. It governs only liquid penetrant technique families and their excess-removal variants
C. It governs only vacuum-relief device inspection, sizing, and set-pressure criteria
D. It governs radiographic examination of pressure vessel welds

**Q14.** What is the general sequence of steps in a liquid penetrant examination, per this
chapter?

A. Interpretation, then developer, then penetrant application, then final surface cleaning
B. Developer, applied directly with no penetrant application
C. Cleaning, penetrant application/dwell, excess removal, developer, interpretation
D. Magnetization, then penetrant application, then full demagnetization of the part

**Q15.** Why does this chapter flag surface contaminants (oil, scale, prior coatings) as a
liquid penetrant concern?

A. Contaminants only affect the technician's paperwork and recordkeeping accuracy
B. A contaminated surface can block penetrant from a genuine flaw or create a false reading
C. Contaminants improve penetrant sensitivity and flaw detection reliability
D. Contaminants are addressed only by the final interpretation step, after penetrant and
   developer are already applied

**Q16.** What is meant by liquid penetrant "technique families," per this chapter?

A. Different levels of vessel material grade specified by the original design and
   fabrication code
B. Distinctions such as visible-dye versus fluorescent penetrant and removal approach
C. Different postweld heat treatment cycles applied after final welding
D. Different radiographic film speeds used for varying exposure thicknesses

**Q17.** What does "interpretation" mean in a liquid penetrant context, per this chapter?

A. Evaluating the developed indication to judge a genuine flaw versus a false indication
B. Selecting which vessel in the facility gets examined next in the schedule
C. Determining the vessel's remaining corrosion allowance from wall-thickness data
D. Calibrating a radiographic densitometer against a certified step wedge

**Q18.** What should a liquid penetrant examination's documentation generally capture, per
this chapter?

A. The materials/technique used, surface examined, and resulting indications
B. The penetrant manufacturer's marketing claims and product literature
C. The vessel's original design pressure alone, with no other detail
D. Nothing, since liquid penetrant results are inherently temporary and unrecorded

**Q19.** Per this chapter, what does Article 6's scope generally cover?

A. Ultrasonic thickness measurement procedures used for corrosion monitoring
B. Radiographic film density standards used to judge exposure quality
C. Magnetic particle yoke and prod technique limits established for this exam
D. How the liquid penetrant method is set up, run, and judged

**Q20.** Per this chapter's scope note, which magnetic particle techniques are within the
exam's Article 7 scope?

A. All magnetic particle techniques without limitation
B. Yoke and prod techniques only [VERIFY]
C. Coil technique only
D. Central-conductor technique only

**Q21.** Conceptually, how does the magnetic particle method reveal a surface-breaking
flaw?

A. A magnetic field is induced in the part, and a flaw disrupts it, drawing visible
   particles into a telltale pattern
B. Particles chemically react with any corrosion product present on the surface
C. The part is bombarded with radiation and particles fluoresce brightly at the flaw
D. A pulse of sound reflects identically in each direction regardless of the flaw's actual
   location

**Q22.** What is the general mechanism of a yoke technique, per this chapter?

A. A pilot senses field strength and automatically adjusts particle concentration in real
   time
B. A central conductor rod is passed directly through the part's own bore
C. A rupture disk redirects the magnetic field around the part
D. An electromagnet induces a field the operator then examines

**Q23.** What is the general mechanism of a prod technique, per this chapter?

A. It relies on the part's residual magnetism left over from an earlier yoke exposure
B. It uses radiographic film placed against the surface to detect indications directly
C. It requires fully immersing the part in penetrant before magnetizing it
D. Two hand-held prods pass current through the part, generating a local magnetic field

**Q24.** What does "calibration" mean in a magnetic particle context, per this chapter?

A. Selecting which vessel in the facility gets examined first each morning shift
B. Reviewing radiographic film density from a prior, unrelated exposure
C. Verifying the equipment produces an adequate, known field strength before use
D. Recording the ambient temperature, with no equipment check

**Q25.** What does interpretation of a magnetic particle indication require, per this
chapter?

A. Confirming the vessel's remaining corrosion allowance from recent thickness survey data
B. Comparing the film's density against a certified reference step wedge and tolerance band
C. Verifying the developer layer thickness applied evenly during penetrant testing
D. Judging whether the pattern is a genuine, relevant discontinuity, not a false indication

**Q26.** What does the pulse-echo ultrasonic thickness method, per SE-797, actually
measure?

A. The chemical composition of the base metal at the examination point
B. The vessel's design pressure as stamped on the original nameplate
C. Remaining wall thickness, calculated from round-trip pulse travel time and known sound
   velocity
D. The presence of subsurface porosity, not any wall-thickness value

**Q27.** Conceptually, how does a pulse-echo thickness gauge determine a reading?

A. A transducer sends a pulse that reflects off the back wall — the transit time gives the thickness
B. It measures the part's surface temperature directly using a calibrated handheld infrared
   sensor
C. It relies on a chemical color-change indicator that develops during a penetrant dwell
   period
D. It requires a radioactive source positioned directly behind the part

**Q28.** Why does a UT thickness reading require a couplant between the transducer and the
part, per this chapter?

A. Couplant is purely a mechanical lubricant with no acoustic function in the measurement
   process at all
B. Couplant is needed only when the transducer contacts a coated or painted surface
C. Couplant restores a transducer's calibration each time it is freshly reapplied
D. Couplant excludes the air gap between transducer and part, since sound crosses air
   poorly

**Q29.** Why can hot surface temperatures cause a UT thickness reading to be inaccurate,
per this chapter?

A. Heat has no measurable effect on ultrasonic thickness measurement accuracy
B. Heat causes the couplant to become significantly more effective and accurate than at
   ambient temperature
C. Sound velocity changes with temperature so an uncorrected hot reading can significantly
   misstate the true wall thickness
D. Heat prevents the transducer from generating any sound pulse whatsoever

**Q30.** Why does surface curvature (a small-diameter pipe or nozzle) complicate a UT
thickness reading, per this chapter?

A. Curvature makes couplant application completely impossible on any pipe or nozzle
B. Curvature increases the apparent thickness reading in a fully predictable,
   correctable way
C. Curvature has no measurable effect on transducer contact or signal quality whatsoever
D. A standard flat-contact transducer can lose contact or get a distorted signal on tight
   surface curvature

**Q31.** Why can loose scale or a thick coating on the examination surface distort a UT
thickness reading, per this chapter?

A. Scale improves sound transmission compared to clean, bare base metal
B. A loose bonded layer can reflect the sound pulse before it reaches the true back wall
C. Coatings have no measurable acoustic properties at any thickness or bonding condition
   whatsoever
D. Scale affects radiographic film density, not any ultrasonic reading

**Q32.** How does this chapter frame the general logic for choosing an NDE method based on
a damage mechanism's expected form?

A. Surface flaws favor a surface method; volumetric flaws favor radiography; thinning
   favors ultrasonic
B. Every single damage mechanism is examined the exact same way regardless of where a flaw
   is expected to form
C. Radiography is the preferred first choice specifically for general wall-thinning
   mechanisms
D. Liquid penetrant can reliably detect flaws buried deep inside the material's interior

**Q33.** A vessel is suspected of chloride stress corrosion cracking, a surface-breaking
cracking mechanism (Ch 5). Which method family does this chapter's mapping logic point to
first?

A. Radiography, since SCC produces a broad pattern of general volumetric wall loss
B. A surface method such as liquid penetrant or magnetic particle, since SCC breaks the
   surface
C. Ultrasonic thickness measurement, since SCC is best characterized as a widespread
   thinning mechanism
D. Positive material identification only, since SCC is a material-selection error

**Q34.** A vessel shows suspected general thinning from erosion-corrosion, a wall-loss
mechanism (Ch 5). Which method family does this chapter's mapping logic point to?

A. Liquid penetrant, since general thinning leaves a visible dye-retaining surface texture
B. Radiography, since erosion-corrosion typically leaves a sharply defined planar reflector
C. Magnetic particle, since erosion-corrosion produces a magnetically detectable
   surface-breaking pattern
D. Ultrasonic thickness measurement, since it directly quantifies remaining wall thickness

**Q35.** An inspector suspects an embedded, internal weld discontinuity (not
surface-breaking) such as a slag inclusion. Which method family does this chapter's
mapping logic favor?

A. Radiography, since it reveals a flaw's presence, size, and form throughout the
   material's volume
B. Liquid penetrant, since a slag inclusion typically breaks through to the surface as the
   weld cools
C. Magnetic particle, since it examines only what's beneath the surface directly
D. Ultrasonic thickness measurement only, since it cannot detect any discrete internal
   flaws

### Answer key

**Q1: B** Section V governs technical execution of a method; the referencing code decides
when/which method applies.  
**Q2: A** The owner/user keeps overall responsibility even when a subcontractor performs
the physical work.  
**Q3: B** Calibration verifies/adjusts equipment against known reference standards so
readings can be trusted.  
**Q4: C** Examination is the hands-on task; inspection is the oversight/acceptance role
reviewing it.  
**Q5: C** A record should let someone reconstruct what was examined, how, and with what
result.  
**Q6: A** Section V is a toolbox of methods meant to be invoked by other referencing
codes.  
**Q7: C** Identifying markers tie a radiograph to an exact, traceable vessel location.  
**Q8: B** An IQI gives a built-in reference proving adequate sensitivity to reveal a
relevant flaw size.  
**Q9: C** Density outside a workable range loses the contrast needed to reveal a flaw
reliably.  
**Q10: B** A backscatter check confirms the film wasn't fogged by radiation scattering from
behind the holder.  
**Q11: D** Location markers pinpoint exactly where on the vessel a given film section was
taken.  
**Q12: A** A radiographic record should carry enough detail (technique, film
identification, results) to review and relocate the finding later.  
**Q13: D** Article 2 governs general rules for performing/evaluating radiography as applied
to vessel welds.  
**Q14: C** Clean, apply/dwell penetrant, remove excess, develop, then interpret is the
general sequence.  
**Q15: B** Contaminants can block penetrant from a real flaw or create a false indication.  
**Q16: B** Technique families include dye type (visible/fluorescent) and excess-removal
approach.  
**Q17: A** Interpretation judges whether a developed indication is a genuine flaw or an
irrelevant/false one.  
**Q18: A** Documentation should capture materials/technique, surface examined, and
indications/disposition.  
**Q19: D** Article 6 covers general rules for liquid penetrant, including its mandatory
appendices [VERIFY].  
**Q20: B** The exam's Article 7 scope is limited to yoke and prod techniques only
[VERIFY].  
**Q21: A** An induced field is disrupted by a flaw, drawing particles into a visible
pattern at that location.  
**Q22: D** A two-pole electromagnet placed against the part induces a field the operator
examines between the poles.  
**Q23: D** Two hand-held prods pass current through the part, generating a local field
around that current path.  
**Q24: C** Calibration verifies the equipment produces an adequate, known field strength
before use.  
**Q25: D** Interpretation judges genuine relevance of an indication, and the result is then
documented.  
**Q26: C** Pulse-echo UT measures remaining wall thickness from round-trip sound travel
time.  
**Q27: A** A transducer's pulse reflects off the back wall; transit time converts to a
thickness value.  
**Q28: D** Couplant excludes the air gap sound can't cross efficiently; a bad couplant
layer gives unreliable readings.  
**Q29: C** Sound velocity shifts with temperature, so an uncorrected hot reading can
misstate true thickness.  
**Q30: D** A flat-contact transducer can lose contact or get a distorted signal on tight
curvature.  
**Q31: B** A loose scale/coating layer can reflect or absorb the pulse before it reaches
the true back wall.  
**Q32: A** Surface-breaking → surface method (liquid penetrant or magnetic particle);
volumetric → radiography; wall loss → ultrasonic thickness.  
**Q33: B** SCC is surface-breaking, so a surface method (PT or MT) is the first choice.  
**Q34: D** General thinning is a wall-loss mechanism, matched to ultrasonic thickness
measurement.  
**Q35: A** An embedded flaw is volumetric, matched to radiography's whole-volume view.
