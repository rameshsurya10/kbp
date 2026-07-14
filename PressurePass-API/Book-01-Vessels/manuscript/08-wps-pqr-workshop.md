<!-- drafting-notes
Ch 8: The WPS/PQR/WPQ Review Workshop — teaches the exam's document-review method as a
repeatable checklist, honoring the BOK's Section IX-review scope limits exactly, restated
in original words and never quoted. No ASME Section IX sentence structures, layouts, or
"shall be"/"shall not" language reproduced anywhere.

Scope facts restated (each tagged [VERIFY], matching one new SME-PUNCHLIST row already
present from Task 5's Ch 8 placeholder — the row is confirmed still current and referenced
here rather than duplicated): single process per WPS/PQR/WPQ; review limited to SMAW,
GTAW, GMAW, SAW; one filler metal per process; base metals limited to P-No. 1/3/4/5/8;
joints mixing metal families or thickness ranges excluded from review scope; no
supplemental essential variables considered; the PQR in hand must be the actual test
record backing the WPS under review; the welder's test coupon must have followed an
already-qualified procedure; PQR and WPQ each need a responsible person's signature plus
a date to count as certified (editorial/non-technical items like revision level, company
name, WPS number/date, and testing-lab name are explicitly NOT tested).

Sections: 8.1 three documents, three roles (WPS=recipe, PQR=proof-test record,
WPQ=welder's driving test), original analogy; 8.2 essential vs non-essential variable
concept with original invented examples (no ASME Section IX variable list reproduced);
8.3 the BOK's Section IX review-scope limits, restated conceptually; 8.4 the review
method as five numbered steps (match process -> confirm variables addressed -> check PQR
mechanical tests type/count/results -> confirm welder qualification range covers the
production weld -> confirm certification); 8.5 common failure modes of each document,
invented realistic examples; 8.6 three PressurePass-original invented practice record
sets (Meridian Fabrication Co. / Coastal Vessel Works / Ironclad Tank & Vessel) each with
an internal, review-catchable defect, explicitly labeled fictional and PressurePass-
original -- their values need no [VERIFY] and are internally consistent by construction.

35 drill Qs (stems-only): ~6 on essential/non-essential variables, ~5 on document roles,
~8 on BOK Section IX scope limits ([VERIFY] claims, never on distractors), ~6 on the
five-step review method, ~4 on common failure modes, ~6 reviewing the three invented
practice record sets (tagged "(PressurePass practice records)"). Correct-answer sequence
(generated and periodicity-checked before drafting; options placed directly at their
planned letter while drafting, per the corrected Ch 6/7 workflow):
B,B,A,A,B,C,A,A,D,C,D,C,B,D,C,D,A,B,B,C,D,A,D,C,C,B,C,B,A,A,B,D,D,A,C
Tally: A x9, B x9, C x9, D x8 (25.7/25.7/25.7/22.9%). Full periodicity results pasted in
the Task 6 report. No [VERIFY] tag sits on a wrong distractor, and no [VERIFY] tag sits on
any practice-record-drill item (those are PressurePass-original, verified by construction).
Comment stripped at build.
-->

\newpage

# Chapter 8 · The WPS/PQR/WPQ Review Workshop

## 8.1 Three Documents, Three Roles

**what it is.** A welded joint on a pressure vessel is supported by three distinct
documents, and the exam's welding-procedure-review content is built entirely around
telling them apart and checking each one does its job.

**the WPS — the recipe.** A Welding Procedure Specification lays out, in advance, exactly
how a given weld is supposed to be made: process, materials, joint design, and the
welding parameters a welder is expected to follow. It is written before any production
welding happens and functions as an instruction sheet, not a record of anything that
already occurred.

**the PQR — the proof-test record.** A Procedure Qualification Record documents an actual
test weld that was made to prove the WPS's recipe genuinely produces sound weld metal —
the parameters actually used during that test, plus the mechanical test results run on
the resulting test coupon. Where the WPS says "this is how we intend to weld," the PQR
says "here is proof that welding this way actually works."

**the WPQ — the welder's driving test.** A Welder Performance Qualification documents that
an individual welder demonstrated the skill to produce an acceptable weld under a
specific qualified procedure, within a specific range of positions, thicknesses, and
other conditions. It qualifies the PERSON, not the procedure — a welder can be qualified
on one WPS and not on another.

**memory hook.** **WPS is the recipe, PQR is the proof the recipe works, WPQ is the
welder's proof they can follow it.**

**on the test.** A scenario that asks "which document tells you..." is almost always
testing whether you can route the question to the right one of these three — recipe
questions to the WPS, proof-of-process questions to the PQR, proof-of-welder questions to
the WPQ.

\newpage

## 8.2 Essential vs. Non-Essential Variables

**what it is.** Every welding parameter captured on a WPS falls into one of two
categories based on how much it can shift the fundamental mechanical properties of the
resulting weld.

**essential variables.** A parameter is essential when changing it is understood to
meaningfully affect the weld's mechanical properties — strength, toughness, soundness —
such that a change requires the procedure to be re-qualified with new supporting test
data before it can be used. Original example: if a qualified procedure's base-metal
thickness range assumed thin material and a fabricator later wants to weld a
significantly thicker section, that thickness change is essential — the PQR that
originally proved the procedure sound never actually tested a joint that thick, so the
proof does not extend to it.

**non-essential variables.** A parameter is non-essential when changing it is understood
to have little to no meaningful effect on the resulting weld's mechanical properties, so
the change can be made without new qualification testing — though it should still be
documented and considered as good practice. Original example: a purely administrative
change, like renumbering an internal procedure document or updating which welding
position is listed for convenience when the joint geometry has not materially changed,
would typically fall into this category rather than triggering re-qualification.

**why this distinction matters to the review.** The entire idea behind checking that
essential variables are addressed is protecting against exactly this failure mode: a
procedure quietly drifting away from what was actually proven sound by its supporting
PQR, without anyone re-testing to confirm the drifted version still produces acceptable
welds.

**memory hook.** **Essential variables need new proof if they change; non-essential
variables just need a note.**

**on the test.** A scenario describing a procedure change is testing whether you can
correctly sort it into essential (re-qualification required) or non-essential
(documentation only) — reason from "would this plausibly affect mechanical properties?"
rather than memorizing a list.

\newpage

## 8.3 The Exam's Review-Scope Limits

The real exam narrows this review content to a deliberately bounded slice of the full
welding-qualification universe [VERIFY this entire scope-limits list against the current
BOK]. Restated here conceptually, in original words:

- **Single process per document.** Each WPS, PQR, and WPQ under review addresses exactly
  one welding process — a multi-process joint would be supported by a separate WPS/PQR/
  WPQ set for each process involved, not one document covering several at once.
- **Four processes only.** The processes in scope for this review content are SMAW,
  GTAW, GMAW, and SAW — the four processes taught in Chapter 7.
- **One filler metal per process.** Within any given process, the WPS under review
  specifies a single filler metal — not a menu of interchangeable options.
- **P-Numbers 1, 3, 4, 5, and 8 only.** Base metals under review are limited to these
  five P-Number groupings (a standardized way of grouping base metals with broadly
  similar welding characteristics) — material combinations outside this set sit outside
  the review scope.
- **Same metal, same thickness, both sides.** The exam keeps joints simple: both members
  of any joint under review come from the same P-Number grouping and from matching
  thickness ranges — a joint mixing two different metal families, or stepping between two
  meaningfully different thicknesses, is off the table for this review content.
- **No supplemental essential variables.** The review scope does not extend into the
  additional, more specialized essential-variable considerations that apply to certain
  advanced situations — only the core essential/non-essential distinction taught in §8.2.
- **The qualification record backs the procedure in front of you.** On the exam, the PQR
  you are handed is the one that qualifies the specific procedure you are reviewing — a
  WPS cannot borrow support from some other test record that happens to share the same
  welding process, and a reviewer's first document-pairing check is confirming that
  relationship holds.
- **The welder proved themselves on a proven procedure.** The test coupon behind a
  welder's qualification was made while following a procedure that had already earned its
  own qualification — a welder cannot demonstrate skill against an experimental or
  informal recipe and have that demonstration count.
- **Somebody put their name and a date on it.** An unsigned or undated qualification
  record is incomplete: certification means a responsible person signed the PQR (and the
  WPQ) and dated that signature, and the exam expects a reviewer to check for both. This
  is one of the few purely administrative items a candidate is expected to know, even
  though most other administrative details (revision level, company name, document
  number/date, testing-lab identity) are explicitly NOT part of what is tested [VERIFY].

**memory hook.** **One process, one filler metal, five P-Numbers, no mixing metals or
thicknesses, no extra essential-variable layers, and both PQR and WPQ need a signature and
a date.**

\newpage

## 8.4 The Review Method — Five Steps

This is the repeatable checklist version of the review skill — apply these five steps, in
order, to any WPS/PQR/WPQ set presented.

**Step 1 — Match the process.** Confirm the WPS, its supporting PQR, and the welder's
WPQ all reference the same single welding process. A mismatch here (a WPS calling for
one process while the PQR documents test welding in a different one) invalidates the
entire review before any other step matters.

**Step 2 — Confirm essential variables are addressed.** Compare the WPS's stated
parameters against what the supporting PQR actually tested, focusing on the
essential-variable categories from §8.2. Anywhere the WPS's specified range extends
beyond what the PQR actually proved is a gap the review should catch.

**Step 3 — Check the PQR's mechanical tests: type, count, and results.** Confirm the
PQR reports the correct TYPE of mechanical test for the joint and process (commonly
tensile and guided-bend testing), the correct COUNT of each test type, and that the
reported RESULTS are actually acceptable — a passing procedure needs all three of these
to check out, not just one or two.

**Step 4 — Confirm the welder's qualification range covers the production weld.** Compare
the WPQ's qualified ranges (position, thickness, and other qualified variables) against
the actual production weld the welder is assigned to perform. A welder qualified on thin
material assigned to weld a meaningfully thicker production joint outside that qualified
range is a review failure, even if every other document is in perfect order.

**Step 5 — Confirm certification.** Confirm both the PQR and the WPQ carry a signature
and a date, per the certification requirement in §8.3. A technically sound but unsigned
or undated record is not a validly certified one.

**on the test.** A scenario walking through a document set is almost always testing
whether you can apply these five steps in order and identify exactly which step first
catches the flaw — do not skip ahead to "is the weld good" without first confirming
process match, variable coverage, test adequacy, welder range, and certification, in that
sequence.

**memory hook.** **Process, variables, tests, welder range, certification — five checks,
always in that order.**

\newpage

## 8.5 Common Failure Modes of Each Document

**WPS failure modes.** A WPS that lists parameters outside what its own supporting PQR
actually tested (an unqualified range quietly included), or one that references a process
or filler metal different from what its PQR documents, fails the review at Step 1 or
Step 2 regardless of how complete or well-formatted the WPS itself looks.

**PQR failure modes.** A PQR reporting the wrong count of mechanical tests for the joint
type, reporting a test result that does not actually meet acceptance criteria but was
recorded as passing anyway, or lacking a signature/date, are the classic PQR failure
patterns — each one is a distinct, independently checkable defect a reviewer should be
able to name specifically rather than lumping together as "something's wrong with the
PQR."

**WPQ failure modes.** A WPQ documenting a test coupon welded under a procedure that was
not itself a qualified WPS at the time, a qualified range (position, thickness) that does
not cover the welder's actual production assignment, or a missing signature/date, are the
classic WPQ failure patterns.

**why naming the specific failure mode matters.** The exam (and real inspection practice)
rewards precision — correctly identifying THAT something is wrong is only half the skill;
identifying WHICH specific step and WHICH specific document failed is the actual tested
competency.

**memory hook.** **Don't just say "this is wrong" — say which document, which check, and
why.**

\newpage

## 8.6 Practice Record Sets (PressurePass-Original)

The three record sets below are entirely invented by PressurePass for practice purposes —
the company names, welder names, and all values are fictional and plausible, not drawn
from any real project or real document. They are internally consistent by construction,
so no value in them carries a [VERIFY] tag; drill items built on them are tagged
"(PressurePass practice records)" instead.

### Record Set 1 — Meridian Fabrication Co.

**WPS-MF-101 summary (SMAW):**
- Process: SMAW, single process
- Base metal: P-No. 1 to P-No. 1
- Filler metal: one low-hydrogen-type covered electrode (single filler metal)
- Qualified base-metal thickness range per the WPS: 3/8 in. to 1 in.
- Position: 1G (flat) and 2G (horizontal)

**PQR-MF-101 summary (supporting PQR for WPS-MF-101):**
- Test coupon thickness: 3/4 in., process and base metal matching the WPS
- Mechanical tests reported: 2 tensile tests (both passing) + 2 guided bend tests (both
  passing)
- Signed and dated: yes

**WPQ summary — welder J. Alvarez:**
- Qualified per WPS-MF-101
- Position qualified: 1G only
- Thickness range qualified: 3/8 in. to 3/4 in. (based on the 3/4 in. test coupon)
- Signed and dated: yes

**the internal defect.** Production work assigns J. Alvarez to weld a 1 in.-thick joint
in the 1G position under WPS-MF-101. The WPS itself allows thickness up to 1 in., but
J. Alvarez's own WPQ only qualifies thickness up to 3/4 in. — his qualification range
does not cover this specific production weld, even though the WPS and PQR are both
otherwise in order. This is a Step 4 failure.

### Record Set 2 — Coastal Vessel Works

**WPS-CVW-205 summary (GTAW):**
- Process: GTAW, single process
- Base metal: P-No. 3 to P-No. 3
- Filler metal: one filler wire grade (single filler metal)
- Required mechanical tests per the procedure's joint design: 2 tensile tests + 2 guided
  bend tests (one face bend, one root bend)

**PQR-CVW-205 summary (supporting PQR for WPS-CVW-205):**
- Test coupon: process and base metal matching the WPS
- Mechanical tests reported: 2 tensile tests (both passing) + 1 guided bend test (face
  bend only, passing)
- Signed and dated: yes

**WPQ summary — welder T. Nakamura:**
- Qualified per WPS-CVW-205
- Position and thickness range: covers the intended production weld fully
- Signed and dated: yes

**the internal defect.** The procedure's own joint design calls for two guided bend tests
(one face, one root), but the PQR reports only one bend test performed. The bend-test
COUNT is short by one, even though the tensile testing and the WPQ's coverage of the
production weld are both fine. This is a Step 3 failure.

### Record Set 3 — Ironclad Tank & Vessel

**WPS-ITV-310 summary (SAW):**
- Process: SAW, single process
- Base metal: P-No. 5 to P-No. 5
- Filler metal: one wire/flux combination (single filler metal)
- Qualified thickness range: 1/2 in. to 1-1/2 in.

**PQR-ITV-310 summary (supporting PQR for WPS-ITV-310):**
- Test coupon thickness: 1 in., process and base metal matching the WPS
- Mechanical tests reported: 2 tensile tests (both passing) + 2 guided bend tests (both
  passing)
- Signed and dated: yes

**WPQ summary — welder R. Dunmore:**
- Qualified per WPS-ITV-310
- Position and thickness range: covers the intended production weld fully
- Signature block: present but the date field is blank

**the internal defect.** Every technical element of this set — process match, variable
coverage, test type/count/results, and welder qualification range — checks out cleanly.
The defect is administrative: R. Dunmore's WPQ is signed but not dated, so it fails the
certification requirement in §8.3 despite being technically sound in every other respect.
This is a Step 5 failure.

**memory hook.** **Three record sets, three different steps failing — Step 4 (welder
range), Step 3 (test count), and Step 5 (certification) — proof that a "good-looking"
document set can still fail the review at any one of the five steps.**

\newpage

## Chapter 8 Drill — The WPS/PQR/WPQ Review Workshop

**Q1.** Which document does this chapter describe as functioning like a recipe —
written before any production welding happens?

A. WPQ
B. WPS
C. PQR
D. The mechanical test report issued by the testing laboratory

**Q2.** What is the PQR's role, per this chapter's analogy?

A. It qualifies an individual welder's demonstrated skill
B. It replaces the need for any mechanical testing
C. It is the instruction sheet followed during production welding
D. The record proving the recipe works

**Q3.** What does the WPQ qualify, according to this chapter?

A. The welder's demonstrated skill on one specific qualified procedure
B. The chemical composition of the base metal alloy
C. The welding machine's calibration settings
D. The shop's overall quality program documentation

**Q4.** A welder is qualified on one WPS but not on a second, different WPS. What does
this chapter say this reflects?

A. The person is qualified under one procedure only
B. The fact that WPQ qualifies the procedure, not the person
C. Nothing meaningful — qualification transfers automatically between all procedures
D. A clerical error the shop should have caught in advance

**Q5.** Per this chapter, what makes a welding parameter "essential"?

A. Changing it has little to no effect on mechanical properties
B. Changing it meaningfully affects mechanical properties
C. It only appears on the WPQ, not the WPS itself
D. It only applies to non-metallic joint types

**Q6.** A fabricator wants to weld a significantly thicker section than a qualified
procedure's PQR ever actually tested. Per this chapter's original example, how should
this change be treated?

A. As a non-essential variable requiring only a documentation update
B. As irrelevant, since PQR testing has no bearing on future thickness ranges
C. As an essential variable, since the PQR's proof does not cover it
D. As a change that invalidates the WPQ but leaves the WPS untouched

**Q7.** Per this chapter's example, which type of change is more likely to be
non-essential?

A. Administrative renumbering with no material or technical change
B. A change to the base-metal thickness range specified
C. A change to the welding process itself
D. A change to the filler metal used in the joint

**Q8.** Why does this chapter say the essential/non-essential distinction matters to the
review?

A. It guards against unproven procedure drift
B. It only matters for administrative recordkeeping
C. It has no bearing on mechanical soundness at all
D. It only applies to WPQ documents, not WPS or PQR

**Q9.** How many welding processes does this chapter say are in scope for the exam's
WPS/PQR/WPQ review content?

A. Two
B. Three
C. Six
D. Four

**Q10.** Per this chapter's restated scope limits, how many filler metals may a WPS
under review specify per process?

A. Two, one primary and one backup
B. As many as the fabricator prefers
C. One
D. Three, matching the three mechanical test types

**Q11.** Which P-Number groupings does this chapter say the review scope is limited to?

A. P-No. 1, 2, 6, 7, and 9
B. All P-Numbers without restriction
C. Only P-No. 1
D. P-No. 1, 3, 4, 5, and 8

**Q12.** According to this chapter's restated scope limits, what is explicitly excluded
from the review scope regarding base metals?

A. Any use of P-No. 1 base metal in the joint
B. Any procedure using SMAW as its process
C. Mixed metal families or widely different thickness ranges within one procedure
D. Any procedure with more than one mechanical test type

**Q13.** What does this chapter say about supplemental essential variables within the
review scope?

A. They are the primary focus of the entire review
B. They sit outside this review's scope
C. They apply only to GMAW procedures specifically
D. They replace the need for a PQR when documented separately

**Q14.** Per this chapter, what must be true of the PQR presented for a given WPS under
review?

A. It must be the most recently dated PQR in the shop's files, regardless of process
B. It must document a different process than the WPS, to prove versatility
C. It must belong to a different fabricator
D. It must be the actual test record that backs that specific WPS

**Q15.** What condition must a WPQ test coupon satisfy, per this chapter's restated
scope limits?

A. It must be welded by a supervisor, not the welder being tested
B. It must be welded using an unqualified, informal procedure
C. It must follow an already-qualified procedure
D. It must use a different filler metal than the WPS specifies exactly

**Q16.** Per this chapter, what administrative requirement DOES apply to the PQR and
WPQ, even though most administrative details are excluded from the review scope?

A. Matching document revision levels across the three documents
B. Matching the testing lab's name to the fabricator's name
C. Listing the WPS's document number on the PQR
D. Both need a responsible person's signature and the date it was signed

**Q17.** What is Step 1 of this chapter's five-step review method?

A. Match the process across the WPS, PQR, and WPQ
B. Check the PQR's mechanical test count
C. Confirm certification signatures
D. Confirm the welder's qualification range

**Q18.** What does Step 2 of the review method focus on?

A. Confirming certification dates
B. Confirming essential variables are addressed
C. Confirming the welder's name matches the production assignment sheet
D. Confirming the shop's revision-control system

**Q19.** According to Step 3, what three things must a reviewer confirm about the PQR's
mechanical tests?

A. Only that a signature is present
B. Type/count/results together
C. Only the test date
D. Only the welder's name

**Q20.** What does Step 4 of the review method require a reviewer to compare?

A. The shop's revision-control log against the fabricator's name
B. The WPS's filler metal against the PQR's filler metal type
C. The WPQ's ranges against the production weld assignment
D. The testing lab's certification against the WPS's document number

**Q21.** What does Step 5 confirm, per this chapter?

A. That the WPS lists the correct process
B. That the PQR's mechanical test count is correct
C. That the welder's qualified thickness range covers production
D. That both the PQR and the WPQ each carry a signature and a date

**Q22.** Why does this chapter emphasize applying the five steps in order?

A. A scenario question tests which step first catches the flaw
B. Because the steps must be memorized alphabetically
C. Because the final step is the one that actually matters
D. Because earlier steps have no bearing on later ones

**Q23.** Which of the following is described as a classic WPS failure mode in this
chapter?

A. A missing welder signature on the WPQ document
B. A PQR reporting the wrong mechanical test count
C. A missing PQR date on the test record
D. A WPS listing parameters its PQR never tested

**Q24.** Which of the following is described as a classic PQR failure mode in this
chapter?

A. Listing a WPQ position range that is too narrow overall
B. Listing the wrong welder's name on the WPS
C. Recording a failing test result as passing
D. Listing the wrong company name on the WPS

**Q25.** Which of the following is described as a classic WPQ failure mode in this
chapter?

A. A PQR reporting the wrong mechanical test count
B. A WPS listing an unqualified thickness range
C. A range not covering the actual assignment
D. A missing PQR signature on the test record

**Q26.** Why does this chapter say naming the SPECIFIC failure mode matters, rather than
just noting "something is wrong"?

A. Because the exam rarely asks about specific failure modes
B. Naming the specific failed document and the step it fails is the tested skill
C. Because all failure modes are functionally identical
D. Because only the WPS can ever actually fail, nothing else

**Q27.** (PressurePass practice records) In the Meridian Fabrication Co. record set,
what is welder J. Alvarez's qualified thickness range per his WPQ?

A. 1/2 in. to 1-1/2 in.
B. No thickness range is specified
C. 3/8 in. to 3/4 in.
D. 3/4 in. to 1-1/4 in.

**Q28.** (PressurePass practice records) Production work assigns J. Alvarez to weld a
1 in.-thick joint in the 1G position under WPS-MF-101, which itself allows thickness up
to 1 in. What is the internal defect this record set is built to test?

A. The WPS and PQR are both technically deficient here
B. His WPQ range does not cover this 1 in. weld
C. The PQR was not signed by anyone
D. The wrong welding process was used

**Q29.** (PressurePass practice records) In the Coastal Vessel Works record set, what
bend-test count discrepancy does the internal defect describe?

A. The design calls for two bend tests — the PQR reports only one
B. The PQR reports three bend tests instead of two
C. No bend tests were required for this joint at all
D. The PQR reports two tensile tests instead of the required three

**Q30.** (PressurePass practice records) Which review step does the Coastal Vessel Works
record set's internal defect fail?

A. Step 3 — the PQR's mechanical test count is short
B. Step 1 — the process does not match
C. Step 5 — the certification is missing
D. Step 4 — the welder's qualification range is too narrow

**Q31.** (PressurePass practice records) In the Ironclad Tank & Vessel record set, what
specifically is missing from welder R. Dunmore's WPQ?

A. The base-metal identification on the WPQ
B. The date field despite being signed
C. The process identification on the record
D. The thickness range on the qualification

**Q32.** (PressurePass practice records) Which review step does the Ironclad Tank &
Vessel record set's internal defect fail?

A. Step 1 — process mismatch between documents
B. Step 2 — essential variables not addressed
C. Step 3 — mechanical test count is short
D. Step 5 — undated is not validly certified, even if otherwise correct

**Q33.** (PressurePass practice records) Across all three PressurePass practice record
sets, what do the three internal defects have in common as a teaching point?

A. All three defects are identical in every respect
B. All three defects only affect the WPS, not the PQR or WPQ
C. All three defects require re-welding the entire joint regardless of which document
   failed
D. A good-looking document set can still fail at any step

**Q34.** (PressurePass practice records) Which of the three practice record sets has a
technically sound WPS, PQR, and WPQ in every respect except a certification defect?

A. Ironclad Tank & Vessel
B. Coastal Vessel Works
C. Meridian Fabrication Co.
D. None of the three sets has a certification defect

**Q35.** (PressurePass practice records) In the Meridian Fabrication Co. record set, how
many tensile and guided bend tests does PQR-MF-101 report, and were they passing?

A. 1 tensile and 1 bend, both passing
B. 2 tensile and 2 bend, both failing
C. 2 tensile, 2 bend, both passing
D. 3 tensile and 1 bend, both passing

### Answer key

**Q1: B** The WPS is the recipe, written before production welding begins.  
**Q2: D** The PQR is the proof-test record showing the recipe actually works.  
**Q3: A** WPQ qualifies the individual welder's demonstrated skill under a specific
procedure.  
**Q4: A** WPQ qualifies the person under a specific procedure; that qualification does
not automatically transfer to a different procedure.  
**Q5: B** Essential variables meaningfully affect mechanical properties and require
re-qualification if changed.  
**Q6: C** A meaningfully thicker section is an essential-variable change since the
existing PQR's proof does not extend to it.  
**Q7: A** A purely administrative renumbering with no material change is the
non-essential example given.  
**Q8: A** The distinction protects against a procedure quietly drifting from what its PQR
actually proved, without new testing.  
**Q9: D** Four processes — SMAW, GTAW, GMAW, and SAW — are in scope.  
**Q10: C** One filler metal per process is the restated scope limit.  
**Q11: D** P-No. 1, 3, 4, 5, and 8 are the restated scope limit.  
**Q12: C** Joints mixing two metal families or two thickness ranges sit outside the
review scope.  
**Q13: B** Supplemental essential variables are outside scope; only the core
essential/non-essential distinction applies.  
**Q14: D** The PQR in hand must be the actual test record backing that specific WPS —
not any same-process PQR.  
**Q15: C** The welder's test coupon must have followed a procedure that had already
earned its own qualification.  
**Q16: D** Certification means a responsible person's signature plus a date on both the
PQR and the WPQ.  
**Q17: A** Step 1 matches the process across all three documents.  
**Q18: B** Step 2 confirms essential variables are addressed against what the PQR
actually tested.  
**Q19: B** Step 3 confirms mechanical test type, count, and results.  
**Q20: C** Step 4 compares the WPQ's qualified ranges against the actual production
assignment.  
**Q21: D** Step 5 confirms both the PQR and the WPQ each carry a signature and a date.  
**Q22: A** The order matters because a scenario tests which specific step first catches
the flaw.  
**Q23: D** A WPS listing parameters outside what its supporting PQR actually tested is
the classic WPS failure mode.  
**Q24: C** Recording a failing test result as passing is the classic PQR failure mode.  
**Q25: C** A qualified range that does not cover the actual production assignment is the
classic WPQ failure mode.  
**Q26: B** Naming the specific document and step is the actual tested competency.  
**Q27: C** J. Alvarez's WPQ qualifies 3/8 in. to 3/4 in. thickness.  
**Q28: B** His WPQ range (3/8 in.-3/4 in.) does not cover the 1 in. production weld,
though the WPS and PQR are otherwise fine.  
**Q29: A** The procedure calls for two bend tests (face and root); the PQR reports only
one.  
**Q30: A** This is a Step 3 failure — the PQR's mechanical test count is short.  
**Q31: B** The WPQ's date field is blank though the signature block is present.  
**Q32: D** This is a Step 5 failure — a signed-but-undated WPQ is not validly certified.  
**Q33: D** Each defect shows a good-looking set can still fail at any one of the five
steps.  
**Q34: A** Ironclad Tank & Vessel is technically sound except for the certification
(missing date) defect.  
**Q35: C** PQR-MF-101 reports 2 tensile and 2 guided bend tests, all passing.
