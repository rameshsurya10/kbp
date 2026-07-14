<!-- drafting-notes
Ch 10: Material Verification & PMI — taught from an API RP 578 perspective, in fully
original words. No RP 578 text, requirement lists, or procedure sequences are reproduced.
This chapter stays at the concept level: why verification programs exist, when
verification happens, the two dominant field method families and their trade-offs, program
concepts (extent of verification, dispositioning nonconforming material), and the
inspector's role relative to the program. General material-science facts about XRF/OES
(light-element detection limits, surface-marking, relative speed) are taught as general
engineering knowledge, not as RP 578 text — but per book convention (matching Ch 5's
treatment of equivalent general-literature claims) the XRF-light-element and OES-trade-off
capability claims carry inline [VERIFY] tags in §10.3 and on the keyed answer-key lines for
Q7-Q10 and Q15, anchored to the XRF/OES SME-PUNCHLIST row.

Sections: 10.1 why PMI programs exist; 10.2 when verification happens (new construction,
repairs/alterations, suspect existing assets); 10.3 method families (XRF, OES); 10.4
program concepts (extent of verification, dispositioning); 10.5 inspector's role.

15 drill Qs (stems-only). Coverage: §10.1 x3, §10.2 x3, §10.3 x4, §10.4 x3, §10.5 x2.
Correct-answer sequence (generated programmatically and periodicity-checked before
drafting; options placed directly at their planned letter while drafting, per convention):
A,A,B,D,B,D,C,C,B,A,A,B,C,D,D
Tally: A x4 (26.7%), B x4 (26.7%), C x3 (20.0%), D x4 (26.7%). Longest same-letter run = 2.
Offset-periodicity check (k=1..4): 28.6% / 15.4% / 8.3% / 9.1% — all under the 40% defect
threshold. No repeated adjacent 4-block. Full results pasted in the Task 7 report. No
[VERIFY] tag sits on a wrong distractor. No RP 578 text quoted or closely paraphrased.
Comment stripped at build.
-->

\newpage

# Chapter 10 · Material Verification & PMI

## 10.1 Why Material Verification Programs Exist

**what it is.** A material verification program — most inspectors call the field activity
Positive Material Identification, or PMI — exists to confirm that a component actually is
the alloy it is supposed to be, rather than trusting a paint mark, a tag, or a purchase
record alone.

**why it matters.** A component built or installed from the wrong alloy can look completely
correct: right size, right shape, right paint code, a plausible mill-test-report tag
attached to it. None of that guarantees the metal inside is actually what the design
called for. In refining and petrochemical service specifically, many components rely on a
particular alloy's resistance to a particular damage mechanism from Chapter 5 — a
higher-alloy fitting resisting sulfidation, a stainless component resisting a
chloride-rich environment. Silently substitute a lower-grade material and the design's
entire protective margin for that mechanism disappears, without anything visibly changing
about the component until it fails.

**on the test.** A scenario describing an unexpected, otherwise-unexplained failure in a
service known for a specific damage mechanism is often testing whether you consider a
wrong-material installation as a candidate root cause, not just accelerated normal wear.

**memory hook.** **A component can look perfectly correct and still be made of the wrong
metal — verification exists because looking right and being right are not the same thing.**

## 10.2 When Verification Happens

**new construction and fabrication.** Confirming the correct alloy was actually used before
a component is installed and becomes buried inside the finished assembly is far cheaper,
safer, and easier than discovering the error afterward — once welded in and covered by
insulation or coating, a wrong-material component can go unnoticed for years.

**repairs and alterations.** Every repair or alteration (Chapter 11) that introduces new
replacement material — a plate, a section of pipe, fittings — carries the exact same
wrong-material risk all over again at that specific point in the vessel's life, which is
why verification is not a one-time, new-construction-only concern.

**suspect existing assets.** Where records for already-installed material are incomplete
or inconsistent, or where a broader population of components is known (from industry
experience or facility history) to have sometimes included wrong-material installations, an
owner/user may extend verification backward to already-installed, in-service material —
confirming, after the fact, that what's actually there matches what the service requires.

**on the test.** Expect scenarios to name one of these three trigger points explicitly
(new fabrication, a repair, or a suspect existing population) and ask why verification
applies there specifically.

**memory hook.** **New material introduces new risk every time it enters the pressure
boundary — new construction, a repair, and a suspect existing asset are three separate
doors that risk can walk through.**

\newpage

## 10.3 Method Families — XRF and OES

**X-ray fluorescence (XRF).** A portable XRF analyzer excites the surface of a component
with X-rays and reads the characteristic energy given off in response to identify which
alloying elements are present — chromium, molybdenum, nickel, and similar heavier elements
— and roughly how much of each. It is fast, largely nondestructive to the surface, and
well suited to quick field screening across many components.

**XRF's limitation.** XRF is generally weak at detecting light elements, carbon chief among
them [VERIFY]. That limits its ability, on its own, to distinguish some carbon-steel grades
from certain low-alloy grades when the distinguishing factor is primarily carbon content
rather than a heavier alloying element XRF reads well.

**optical emission spectroscopy (OES).** OES creates a small electrical arc or spark at the
surface and analyzes the light given off by the excited material to identify its elemental
composition — including light elements like carbon that XRF generally cannot read well.

**OES's trade-off.** What OES gains in reading carbon content, it trades against leaving a
small surface burn mark at the test point and generally requiring more surface preparation
and time per reading than a quick XRF scan [VERIFY].

**on the test.** When a scenario specifically turns on confirming carbon content (as
opposed to confirming a heavier alloying element like chromium or molybdenum), that is a
strong signal pointing toward OES over XRF alone.

**memory hook.** **XRF is fast and reads the heavy elements well; OES is slower, leaves a
mark, but is what you reach for when carbon content is the actual question.**

## 10.4 Program Concepts — Extent of Verification and Dispositioning

**extent of verification.** Not every component in a facility gets checked to the same
degree. The "extent of verification" decision — how much of a given population gets
checked, from a full 100% check down to a risk-based sample — is driven by the consequence
of a wrong-material error in that service and by that population's own history of
wrong-material findings.

**dispositioning nonconforming material.** When a check finds a component that does not
match its required alloy, the finding is not simply noted and left alone. The nonconforming
material is set aside from continued service, tracked, and evaluated for removal,
replacement, or a formal engineering disposition before it is allowed to remain in the
pressure boundary.

**program ownership.** Consistent with the role structure established for other inspection
programs in this book (Chapter 2), the owner/user owns the material verification program's
overall scope and risk-based decisions — the extent-of-verification call is a program-level
decision, not an individual technician's call in the field.

**on the test.** A scenario describing a found mismatch and asking "what happens next" is
testing the dispositioning concept — removal/replacement/engineering evaluation before
continued service, not a simple paperwork note.

**memory hook.** **Finding the wrong material is only step one — dispositioning it out of
service (or formally clearing it) is the step that actually protects the vessel.**

## 10.5 The Inspector's Role

**what it is.** The certified inspector's role with a material verification program mirrors
the oversight role this book has already established elsewhere: confirming verification
was actually performed where the program requires it, and that the documented results
genuinely support the material claimed for a given component — not personally running
every XRF scan in the facility.

**why it matters.** An inspector who treats material verification as someone else's problem
misses one of the more consequential silent-failure risks a vessel faces — one that
ordinary visual inspection and even routine thickness surveys will never catch, because a
wrong-material component can look, and even measure, entirely normal right up until it
fails by a mechanism it was never actually resistant to.

**on the test.** Expect the inspector's role to be tested as a documentation-and-program
oversight question — confirming verification happened and its result supports the claimed
material — rather than as a hands-on method-operation question.

**memory hook.** **The inspector's job isn't running the XRF gun — it's making sure someone
did, and that the paperwork actually backs up what's installed.**

\newpage

## Chapter 10 Drill — Material Verification & PMI

**Q1.** Why does this chapter say a material verification program exists in the first
place?

A. A wrong-alloy component can look correct yet fail in service in a way ordinary
   inspection would miss
B. Because it is required only for cosmetic quality control, unrelated to structural
   safety or service life
C. Because it replaces the need for any pressure test once fabrication is complete
D. Because it only matters for vessels fabricated before 1950, not for any modern
   construction

**Q2.** What kind of failure mode is a material verification program specifically designed
to prevent, per this chapter?

A. A substituted lower-grade alloy silently loses the corrosion or strength margin the
   design assumed for that specific service
B. A vessel painted the wrong color, which has no bearing on its structural integrity or
   safety
C. A nameplate stamped with the wrong font style, unrelated to the material actually
   installed in the vessel
D. A relief device opening at the wrong set pressure, a calibration issue rather than a
   material substitution

**Q3.** Per this chapter, why does material verification carry particular weight in
refining and petrochemical service specifically?

A. Because refining vessels are generally fabricated from a single universal alloy grade
   regardless of service
B. Because many refining services rely on one alloy's resistance to one specific damage
   mechanism
C. Because refining vessels are exempt from any inspection code once initial construction
   and startup are complete
D. Because material verification is a documentation step performed solely at the original
   construction stage

**Q4.** Why does material verification matter at new construction / fabrication, per this
chapter?

A. New construction is fully exempt from any verification requirement under this program or
   any similar one
B. Verification at new construction is satisfied once the mill certification paperwork is
   filed, regardless of the piece installed
C. New construction relies on the fabricator's visual sort of stock by color coding alone
D. Confirming the correct alloy before burial in the assembly beats finding the error later

**Q5.** Why does this chapter flag repairs and alterations as a distinct trigger point for
material verification?

A. Repairs draw replacement material from the vessel's own original construction offcuts
B. A repair or alteration introduces new replacement material into the pressure boundary,
   renewing that risk
C. Alterations are verified through the nameplate's original stamped data alone, without
   checking the new material itself
D. Verification during a repair is satisfied by matching the work order's paperwork
   description to inventory

**Q6.** What does this chapter mean by verification of "suspect existing assets"?

A. Vessels are considered suspect only if they are visibly leaking, actively corroding, or
   structurally bulging externally
B. Existing assets are verified only once, at the moment they first enter active service
C. Suspect assets are exempt from verification because their history is already fully
   documented
D. Where records are incomplete or a population's history includes wrong-material findings,
   verification may extend to it as an added check on what's actually installed

**Q7.** What does a portable X-ray fluorescence (XRF) analyzer generally do, per this
chapter?

A. It measures wall thickness by timing a sound pulse's round trip through the metal wall
B. It photographs the internal structure of a weld using penetrating radiation and exposed
   film
C. It excites the surface with X-rays and reads the emitted energy to identify alloying
   elements present
D. It applies a dye penetrant to reveal cracks open to the surface, made visible once a
   developer is applied

**Q8.** What is a commonly cited limitation of XRF for material verification, per this
chapter?

A. XRF cannot be used in the field at all and requires a fixed laboratory setting with
   reference calibration standards
B. XRF destroys the surface of the component being tested during every single reading
C. XRF is generally weak at detecting light elements such as carbon, limiting some
   carbon-steel distinctions
D. XRF requires the surface to be freshly painted immediately before each reading is taken

**Q9.** How does optical emission spectroscopy (OES) generally work, per this chapter?

A. It measures back-wall reflection time using a focused ultrasonic sound pulse
B. It creates a small arc at the surface and analyzes the emitted light to identify the
   material's elemental composition
C. It relies on a technician's visual color comparison against a printed reference chart
D. It requires immersing the entire component in a heated liquid penetrant bath

**Q10.** What trade-off does this chapter associate with OES compared to XRF?

A. OES can identify carbon content that XRF generally cannot
B. OES generally weighs less and needs a shorter warm-up period than a comparable XRF unit
C. OES cannot detect chromium, molybdenum, or any heavier alloying element at all
D. OES requires no surface contact, preparation, or calibration whatsoever

**Q11.** What does this chapter mean by the "extent of verification" decision in a
material verification program?

A. How much of a population gets checked, based on error consequence and history
B. The physical size, weight, and battery life of the portable XRF analyzer used in the
   field
C. The exact wording and font printed on a component's nameplate or tag
D. Whether a vessel is painted, left unpainted, or coated in insulation

**Q12.** What happens, conceptually, when a verification check finds a component that does
not match its required alloy, per this chapter?

A. The finding is forwarded directly to the original equipment vendor for a warranty claim
B. The nonconforming material is set aside, tracked, and evaluated for a formal
   engineering disposition
C. The component is automatically upgraded to the correct alloy without further action
D. The finding is recorded in a log, with no further action required

**Q13.** Who generally owns the material verification program's scope and risk decisions,
per this chapter's framing?

A. The XRF equipment manufacturer that sold and services the analyzer
B. A third-party equipment vendor with no facility involvement, accountability, or
   oversight
C. The owner/user, per this book's established ownership role
D. No one; verification decisions occur automatically without any review or approval

**Q14.** What is the Authorized Inspector's general role with respect to a material
verification program, per this chapter?

A. Personally operating the XRF gun on components across the entire facility
   grounds
B. Designing the alloy specifications used for new construction and repair projects
C. Approving the artwork and font printed on a component's nameplate
D. Confirming verification happened and results support the claimed material

**Q15.** An inspector needs to confirm a component's carbon content specifically, not just
its major alloying elements. Per this chapter, which method family is better suited to
that specific question?

A. Liquid penetrant, since it detects surface chemistry directly through indication color
B. Radiography, since film density directly reflects elemental composition
C. XRF alone, since it reads carbon and other light elements with full accuracy
D. OES, since it detects light elements such as carbon that XRF reads poorly

### Answer key

**Q1: A** A wrong-alloy component can look correct yet fail in service in a way routine
inspection misses.  
**Q2: A** A substituted lower-grade alloy silently loses the margin the design assumed for
that service.  
**Q3: B** Refining services often rely on a specific alloy resisting a specific mechanism;
substitution defeats that basis.  
**Q4: D** Confirming the alloy before it's buried in the finished assembly is far cheaper
than finding the error later.  
**Q5: B** Repairs/alterations introduce new replacement material (plate, pipe, fittings),
carrying the same wrong-material risk again.  
**Q6: D** Suspect existing assets get verified after the fact when records or population
history warrant it.  
**Q7: C** XRF excites the surface with X-rays and reads emitted energy to identify major
alloying elements (such as chromium, molybdenum, nickel) [VERIFY].  
**Q8: C** XRF is generally weak at detecting light elements like carbon [VERIFY].  
**Q9: B** OES uses a small arc/spark and analyzes emitted light, including for light
elements like carbon [VERIFY].  
**Q10: A** OES reads carbon that XRF generally can't, but leaves a burn mark and takes
more time/prep [VERIFY].  
**Q11: A** Extent of verification is how much of a population gets checked, from 100% to a
risk-based sample.  
**Q12: B** Nonconforming material is set aside, tracked, and evaluated for
removal/replacement/disposition.  
**Q13: C** The owner/user owns the program's scope and risk decisions, per this book's
established role structure.  
**Q14: D** The inspector confirms verification happened and that results support the
claimed material.  
**Q15: D** OES reads light elements like carbon that XRF is generally weak at detecting
[VERIFY].
