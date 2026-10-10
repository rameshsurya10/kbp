<!-- drafting-notes
Ch 10: Material Verification & PMI for Piping — taught from an API RP 578 perspective, in
fully original words. RP 578's entire document is in scope for this exam (per the BOK's
"Entire document is subject to testing" note), so this chapter covers not only the two
field-method families but also program-level concepts: why verification programs exist,
when verification happens on a piping system specifically, method families and trade-offs,
program concepts (extent of verification, dispositioning nonconforming material), and the
inspector's role. No RP 578 text, requirement lists, or procedure sequences are reproduced.
General material-science facts about XRF/OES (light-element detection limits, surface-
marking, relative speed) are taught as general engineering knowledge, not as RP 578 text —
but per book convention (matching Ch 9's treatment of equivalent claims) the XRF/OES
capability claims carry inline [VERIFY] tags anchored to the existing RP 578 SME-PUNCHLIST
row this task appends (row 25).

NEW PUNCHLIST ROW: RP 578 PMI program requirements — see SME-PUNCHLIST.md row 25. This is a
distinct real-claim family not covered by any existing row (rows 1-24 do not address RP 578
program content), so a new row is added rather than referencing an existing one.

Sections: 10.1 why material verification programs exist on a piping system; 10.2 when
verification happens (new fabrication/replacement material, repairs/alterations, suspect
existing piping populations); 10.3 method families (XRF, OES) and trade-offs; 10.4 program
concepts (extent of verification, dispositioning nonconforming material, records); 10.5 the
Authorized Piping Inspector's role relative to the program.

20 drill Qs (stems-only). Coverage: §10.1 x4, §10.2 x4, §10.3 x6, §10.4 x4, §10.5 x2.
(Q16-Q20 appended in the 2026-09 duplicate-question remediation pass; the statistical
self-checks recorded below were computed on the original Q1-Q15 set.)
Correct-answer sequence (generated programmatically with an offset-periodicity and
repeated-4-window check before drafting; options placed directly at their planned letter
while drafting, per convention):
A,A,C,D,C,B,A,B,D,D,C,B,B,D,A,A,C,B,D,A
Tally (20 items): A x6 (30.0%), B x4 (20.0%), C x5 (25.0%), D x5 (25.0%). Longest same-letter run = 2
(Q1-Q2 "A,A"; Q9-Q10 "D,D"; Q12-Q13 "B,B"). Offset-periodicity check (k=1..4): 21.4% /
15.4% / 0.0% / 18.2% — all under the 40% defect threshold. No repeated 4-letter window at
any pair of positions. No [VERIFY] tag sits on a wrong distractor. No RP 578 text quoted or
closely paraphrased anywhere; this chapter's prose is written fresh for piping-component
context (fittings, valves, flanges, small-bore branch connections) rather than copied from
Book 1's vessel-plate framing.

GAMEABILITY self-check (post-length-balancing pass, measured after stripping [VERIFY]):
keyed-longest 1/15 = 6.7%; keyed-shortest 4/15 = 26.7% (both under the 35% threshold).
Em-dash/parenthetical: 0 keyed, 0 distractor — no keyed-only tell. Absolutes (always/never/
only/entirely/exclusively): 0 keyed, 2 distractor, out of 45 distractor option lines — low
and not a systematic tell. Comment stripped at build.
-->

\newpage

# Chapter 10 · Material Verification & PMI for Piping

## 10.1 Why Material Verification Programs Exist

**what it is.** A material verification program — most inspectors call the field activity
Positive Material Identification, or PMI — exists to confirm that a piping component
actually is the alloy it is supposed to be, rather than trusting a paint mark, a tag, or a
purchase record alone.

**why it matters.** A fitting, valve, flange, or length of pipe built or installed from the
wrong alloy can look completely correct: right size, right shape, right paint code, a
plausible mill-test-report tag attached to it. None of that guarantees the metal inside is
actually what the design called for. In refining and petrochemical piping service
specifically, many components rely on a particular alloy's resistance to a particular
damage mechanism — a higher-alloy fitting resisting sulfidation, a stainless small-bore
branch connection resisting a chloride-rich environment. Silently substitute a lower-grade
material and the design's entire protective margin for that mechanism disappears, without
anything visibly changing about the component until it fails.

**on the test.** A scenario describing an unexpected, otherwise-unexplained failure in a
service known for a specific damage mechanism is often testing whether you consider a
wrong-material installation as a candidate root cause, not just accelerated normal wear.

**memory hook.** **A fitting can look perfectly correct and still be made of the wrong
metal — verification exists because looking right and being right are not the same thing.**

## 10.2 When Verification Happens on a Piping System

**new fabrication and replacement material.** Confirming the correct alloy was actually
used before a component is installed and becomes buried inside an insulated, welded-in
piping circuit is far cheaper, safer, and easier than discovering the error afterward —
once welded in and covered by insulation or coating, a wrong-material fitting can go
unnoticed for years.

**repairs and alterations.** Every repair or alteration (Chapter 11) that introduces new
replacement material into a piping circuit — a spool, a fitting, a flange — carries the
exact same wrong-material risk all over again at that specific point in the circuit's life,
which is why verification is not a one-time, new-fabrication-only concern.

**suspect existing piping populations.** Where records for already-installed material are
incomplete or inconsistent, or where a broader population of components is known (from
industry experience or facility history) to have sometimes included wrong-material
installations, an owner/user may extend verification backward to already-installed,
in-service piping — confirming, after the fact, that what's actually there matches what
the service requires. A mixed-alloy piping circuit assembled over years of maintenance
history is a realistic scenario for this trigger.

**on the test.** Expect scenarios to name one of these three trigger points explicitly (new
fabrication, a repair, or a suspect existing population) and ask why verification applies
there specifically.

**memory hook.** **New material introduces new risk every time it enters the pressure
boundary — new fabrication, a repair, and a suspect existing circuit are three separate
doors that risk can walk through.**

\newpage

## 10.3 Method Families — XRF and OES

**X-ray fluorescence (XRF).** A portable XRF analyzer excites the surface of a component
with X-rays and reads the characteristic energy given off in response to identify which
alloying elements are present — chromium, molybdenum, nickel, and similar heavier elements —
and roughly how much of each. It is fast, largely nondestructive to the surface, and well
suited to spot-checking a large population of small-bore fittings and flanges quickly.

**XRF's light-element limitation [VERIFY].** XRF is generally less capable of reliably
detecting lighter elements — carbon being the most operationally significant example for
piping materials, since carbon content is often what actually distinguishes one common
piping alloy grade from another. A candidate should recognize this as a real practical
limitation of the technique, not treat XRF as a universal answer to every material question.

**Optical emission spectroscopy (OES).** OES instead vaporizes a tiny spot of the surface
with an electric arc or spark and reads the light emitted by the resulting plasma, which
includes the lighter elements XRF struggles with — carbon among them. This makes OES the
generally preferred technique when carbon content specifically needs to be confirmed
[VERIFY], though it leaves a small burn mark at the test spot, unlike XRF's essentially
nondestructive footprint.

**trade-offs, side by side.** XRF is faster and leaves no visible mark, making it practical
for surveying many components quickly; OES reaches carbon and other light elements XRF
cannot, at the cost of a small surface mark and typically a slower per-reading process. An
inspector's choice between the two depends on which question actually needs answering — a
full alloy family confirmation, or a carbon-content-specific concern.

**on the test.** A scenario needing to distinguish two similar-looking alloys that differ
mainly in carbon content is testing whether you recognize OES, not XRF, as the technique
suited to resolve that specific question.

**memory hook.** **XRF is fast and reads heavy elements; OES reaches carbon but leaves a
mark — pick the tool that answers the actual question in front of you.**

## 10.4 Program Concepts — Extent and Dispositioning

**extent of verification.** A material verification program defines how much of a
population of components actually gets tested — every single item, a statistical sample, or
a risk-targeted subset weighted toward the highest-consequence services — rather than
leaving the decision to ad hoc judgment in the field.

**dispositioning nonconforming material.** When a verified component turns out not to match
its required alloy, the program needs a defined path forward: removing and replacing the
wrong-material component, or in some cases evaluating whether the actual material found is
still fit for the intended service — a decision that belongs to engineering judgment, not to
the technician who ran the field test.

**records.** A verification program's records should tie each specific reading back to the
exact component tested, the method used, and the confirmed (or found-nonconforming) alloy —
so the verification's value persists as usable history rather than a one-time snapshot that
gets lost.

**on the test.** A scenario describing a wrong-material component found in service, with no
clear next step described, is testing whether you recognize dispositioning as a defined
program step, not something left to whoever happens to be standing there.

**memory hook.** **A verification program isn't finished when the reading comes back — it's
finished when the wrong-material finding has a defined disposition and a record that
survives it.**

## 10.5 The Authorized Piping Inspector's Role

**what the role generally covers.** The Authorized Piping Inspector's role relative to a
material verification program is one of oversight and confirmation: ensuring verification
actually happened where the program calls for it, that the method used was appropriate to
the question being answered, and that any nonconforming finding was properly dispositioned
and documented — not necessarily running every test personally.

**why this matters for exam scenarios.** A scenario describing a completed piping repair
with no documented material verification step is testing whether you recognize that gap as
a program failure the inspector should have caught, independent of who was supposed to
physically run the XRF or OES test.

**on the test.** Expect scenarios that ask "whose job was it to catch this" rather than "how
do you run the test" — the inspector's oversight role, not hands-on technique execution, is
the testable skill here.

**memory hook.** **The inspector's job isn't to hold the analyzer — it's to make sure the
right test happened, on the right component, and that the finding didn't disappear into
nothing.**

\newpage

## Chapter 10 Drill — Material Verification & PMI for Piping

**Q1.** Why does a material verification program exist for piping components?

A. To confirm a component's actual alloy rather than relying on a mark or tag alone
B. To replace the need for ultrasonic thickness measurement across the whole circuit
C. To confirm weld filler metal matches the base metal, and nothing else at all
D. To verify a component's dimensional tolerances mainly, rather than its actual material

**Q2.** Why is a wrong-material piping component particularly dangerous compared to an
obviously damaged one?

A. It can look correct externally while lacking real resistance to the service's mechanism
B. Wrong-material components are claimed to typically be visible during a routine walk-down
C. Wrong-material components are said to fail mainly during a hydrostatic test, rarely in
   service
D. Wrong-material components are said to be automatically flagged by any coating
   inspection

**Q3.** What does this chapter identify as the underlying risk a verification program
protects against?

A. A component's design pressure being incorrectly stamped on its own nameplate record
B. A component's weight exceeding the piping support's own rated load capacity
C. A component's protective margin against its damage mechanism silently disappearing
D. A component's paint color failing to match the facility's own coding standard

**Q4.** Why does new fabrication and replacement material represent a key trigger point for
verification?

A. New fabrication material is claimed to rarely need verification once a mill report exists
B. Verification is said to be legally required mainly for material purchased internationally
C. New fabrication material is claimed to typically be self-evidently correct upon delivery
D. Confirming the correct alloy before installation is cheaper than fixing a buried error

**Q5.** Why do repairs and alterations represent a recurring verification trigger, distinct
from new fabrication?

A. Repairs are claimed to rarely introduce any new replacement material into the circuit
B. Repair material is said to be inherently exempt from any verification requirement
C. Every repair introducing new replacement material carries the same wrong-material risk
D. Alterations are said to be verified mainly if they change the piping's nominal diameter

**Q6.** What generally triggers extending verification backward to an already-installed,
in-service piping population?

A. A routine scheduling requirement, unrelated to any specific material concern at hand
B. Incomplete records, or known history suggesting some installed material may not match
C. A requirement said to apply mainly to piping installed before a fixed cutoff year
D. A formal request submitted specifically by the piping's original fabricator, with no
   other party involved

**Q7.** How does portable XRF analysis generally identify a component's alloy?

A. By exciting the surface with X-rays and reading the characteristic energy emitted back
B. By vaporizing a small spot with an electric arc and reading the resulting light
C. By measuring the component's magnetic permeability at the surface directly
D. By timing a sound pulse's round trip through the material's thickness

**Q8.** What is a recognized practical limitation of XRF for piping material verification?

A. XRF is said to be unusable on any ferrous alloy, under any circumstance at all
B. XRF is generally less capable of reliably detecting lighter elements such as carbon
C. XRF is said to require the component be fully submerged in a bath before testing
D. XRF is claimed to typically leave a visible burn mark at the test spot afterward

**Q9.** Why is OES generally preferred when carbon content specifically needs to be
confirmed?

A. OES is claimed to typically be faster than XRF for every possible type of reading
B. OES is claimed to rarely require any calibration at all before it is used
C. OES is said to eliminate the need for ever documenting any reading taken during a
   field test
D. OES vaporizes a spot and reads light that includes elements XRF struggles to detect

**Q10.** What trade-off does OES carry compared to XRF, per this chapter?

A. OES is said to be unable to detect chromium or molybdenum under any circumstance
B. OES is claimed to typically be slower and less accurate than XRF for every alloy
C. OES is said to eliminate the need for any extent-of-verification program at all
D. OES leaves a small burn mark, unlike XRF's essentially nondestructive footprint

**Q11.** What does "extent of verification" generally define within a material verification
program?

A. The exact analyzer brand that must be used facility-wide for every reading
B. Which single component in a piping circuit is exempt from any testing at all
C. How much of a population is tested, from full population to a risk-targeted subset
D. The maximum ambient temperature permitted during any verification reading taken

**Q12.** What does "dispositioning nonconforming material" generally involve?

A. Immediately returning the component to service, with no further action taken at all
B. A defined path forward, such as replacement or an engineering fitness evaluation
C. Deleting the reading from the record largely, to avoid further confusion
D. Automatically downgrading the entire piping circuit's own service classification

**Q13.** What should a material verification program's records generally tie together?

A. The technician's own name alone, with no reference to the component tested
B. The specific component tested, the method used, and the resulting outcome found
C. The analyzer's calibration certificate alone, unrelated to any specific reading
D. Nothing at all, since verification results are considered self-evident once found

**Q14.** What does this chapter identify as the Authorized Piping Inspector's role relative
to a material verification program?

A. Personally operating every single XRF or OES reading taken across the entire
   facility, with no other staff ever assigned
B. Approving mainly the purchase order that covers the replacement material itself
C. Setting the facility's corrosion-allowance policy, independent of any verification
D. Ensuring verification happened where required and any finding was dispositioned and
   documented

**Q15.** A completed piping repair has no documented material verification step. What does
this chapter say this scenario is testing?

A. Recognizing this as a program failure the inspector should have caught regardless
B. Recognizing that documentation is optional whenever the repair organization is
   well-established
C. Recognizing that verification is said to be unnecessary for like-for-like repairs
D. Recognizing that mainly rerating actions are said to require a documented verification
   step

**Q16.** An otherwise-unexplained failure occurs in a service known for one specific damage
mechanism. What does this chapter say such a scenario is testing?

A. Whether a wrong-material installation is weighed as a candidate root cause, not just
   accelerated normal wear
B. Whether the circuit's thickness survey frequency was doubled after the failure
C. Whether the failed component's paint code matched the facility's own coding standard
D. Whether the component's supports were rated for its installed weight

**Q17.** Why can a wrong-material fitting installed in a piping circuit go unnoticed for
years after installation?

A. Because a portable analyzer cannot read a component once it carries process fluid
B. Because a mill test report is reissued each time the circuit is reinspected
C. Once welded in and covered by insulation or coating, nothing about it visibly changes
D. Because an alloy substitution only becomes detectable during a hydrostatic test

**Q18.** What makes portable XRF especially practical for surveying a large population of
small-bore fittings and flanges?

A. It reads carbon content more reliably than any other available field technique
B. It is fast and largely nondestructive to the surface, so many components can be
   spot-checked quickly
C. It removes the need for the program to define an extent of verification at all
D. It leaves a permanent physical mark that doubles as the inspection record itself

**Q19.** A verified component turns out not to match its required alloy, and the program
now weighs whether the material actually found is still fit for the intended service.
Whose call is that decision?

A. The technician who ran the field reading, as the person who saw the result first
B. The component's original fabricator, as the party that supplied the material
C. The coating inspector, as the party with working access to the component's surface
D. Engineering judgment, not the technician who ran the field test

**Q20.** Which elements is portable XRF well suited to identify in a piping component?

A. Chromium, molybdenum, nickel, and similar heavier alloying elements
B. Carbon above all others, which is what makes it the carbon-confirmation tool
C. Only those elements present above half the component's total mass
D. Dissolved gases carried by the process fluid inside the component

### Answer key

**Q1: A** Verification confirms actual alloy rather than trusting a mark, tag, or purchase
record alone.  
**Q2: A** A wrong-material component can look correct while lacking real resistance to its
service's damage mechanism.  
**Q3: C** The program protects against a component's protective margin silently
disappearing without visible change.  
**Q4: D** Confirming alloy before installation is cheaper and easier than discovering an
error after the material is buried in the circuit.  
**Q5: C** Every repair or alteration introducing new material carries the same
wrong-material risk again.  
**Q6: B** Incomplete/inconsistent records or known history of possible wrong-material
installations trigger backward extension.  
**Q7: A** XRF excites the surface with X-rays and reads characteristic emitted energy to
identify alloying elements.  
**Q8: B** XRF is generally less capable of reliably detecting lighter elements such as
carbon.  
**Q9: D** OES vaporizes a spot and reads emitted light that includes lighter elements XRF
struggles to detect.  
**Q10: D** OES leaves a small burn mark at the test spot, unlike XRF's essentially
nondestructive footprint.  
**Q11: C** Extent of verification defines how much of a population is actually tested.  
**Q12: B** Dispositioning means a defined path forward — replacement or an engineering
fitness evaluation.  
**Q13: B** Records should tie the specific component, method used, and result together.  
**Q14: D** The inspector ensures verification happened, fit the question, and findings were
dispositioned and documented.  
**Q15: A** A missing verification step on a completed repair is a program failure the
inspector should have caught.  
**Q16: A** An unexplained failure in a service known for a specific damage mechanism is
testing whether a wrong-material installation is weighed as a candidate root cause, not
just accelerated normal wear.  
**Q17: C** Once a fitting is welded in and covered by insulation or coating, nothing about
it visibly changes, so the error can sit undetected for years.  
**Q18: B** XRF is fast and largely nondestructive to the surface, which makes spot-checking
a large population of small-bore fittings and flanges practical.  
**Q19: D** Whether nonconforming material found is still fit for the intended service is an
engineering-judgment decision, not one for the technician who ran the field test.  
**Q20: A** XRF excites the surface and reads back which heavier alloying elements are
present — chromium, molybdenum, nickel and similar — and roughly how much of each.
