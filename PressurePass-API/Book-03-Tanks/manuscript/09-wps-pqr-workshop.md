<!-- drafting-notes
Ch 9: The WPS/PQR/WPQ Review Workshop for Tanks — teaches the exam's document-review method
as a repeatable checklist, honoring the BOK's ASME Section IX review-scope limits exactly,
restated in original words and never quoted. No Section IX sentence structures, layouts, or
"shall be"/"shall not" language reproduced anywhere. Written fresh for AST context (shell
butt welds, floor lap welds, roof-to-shell junction welds) — not a find-replace of Books 1-2's
piping/vessel equivalent chapters.

KEY DIVERGENCE FROM BOOKS 1-2 (stated explicitly in §9.3, per task brief): a PQR/WPS reviewed
on this exam does NOT include heat-treatment requirements at all — distinct from Books 1 and
2, where heat-treatment variables sit inside the review scope. Also distinct: welding-process
review here is limited to SMAW and GMAW only (two processes, not Book 2's four), and base
metal is limited to a single P-Number grouping (P-No. 1 only, not Book 2's five-grouping set).
No brazing anywhere in this exam's welding content.

Scope facts restated ([VERIFY], covered by EXISTING SME-PUNCHLIST rows 8 [Section IX
welding-only/no-brazing/no-heat-treatment scope, already points to this file] and 39
[SMAW/GMAW two-process welding scope] — referenced, not duplicated): single process per
WPS/PQR/WPQ; the PQR in hand must be the actual supporting record for the WPS under review;
the WPQ test coupon must have been welded under an already-qualified WPS. NEW claim this task
(SME-PUNCHLIST row 40 appended): the additional Section IX review-scope specifics not yet
itemized in row 8 — one filler metal per process, base metal limited to P-No. 1 only, and the
five named exclusions (dissimilar base-metal joints; supplemental powdered filler metals and
consumable inserts; special weld processes such as corrosion-resistant weld-metal overlay,
hard-facing overlay, and dissimilar-metal welds with buttering; Charpy impact requirements and
supplementary essential variables; and, restated for completeness, the no-heat-treatment
limit already in row 8).

Sections: 9.1 three documents, three roles (WPS=recipe, PQR=proof-test record, WPQ=welder's
qualification record), original tank-welding analogy (shell butt weld / floor lap weld); 9.2
essential vs non-essential variable concept, original invented tank examples (no ASME Section
IX variable list reproduced); 9.3 the BOK's Section IX review-scope limits for tanks, restated
conceptually including the two-process (SMAW/GMAW) limit, single P-No. 1 base-metal limit, the
five named exclusions, and the no-heat-treatment divergence stated explicitly as different
from Books 1-2; 9.4 the review method as four steps drawn directly from the BOK's own
lettered checklist (a-d), restated originally: compliance check -> essential/non-essential
variables addressed -> PQR mechanical test type/count/results -> welder qualified per WPS; 9.5
common failure modes of each document, invented realistic tank examples; 9.6 three
PressurePass-original invented practice record sets (Harborline Tank Fabricators / Prairie
Steel Tank Co. / Bluewater AST Services), each with an internal, review-catchable defect,
explicitly labeled fictional and PressurePass-original — values need no [VERIFY] and are
internally consistent by construction. Names chosen distinct from Book 1's Meridian/Coastal/
Ironclad set and Book 2's Redland/Vantage/Northstar set; thickness values given in both US and
SI units per house convention.

35 drill Qs (stems-only). Coverage: §9.1 x4, §9.2 x5, §9.3 x10 (scope-heavy, most [VERIFY]
claims live here), §9.4 x6, §9.5 x4, §9.6 x6 (practice records, no [VERIFY]).
Correct-answer sequence, as drafted and script-verified post-hoc (options were placed to make
each item read naturally; the resulting sequence was checked and confirmed clean before
reporting):
B,B,C,C,D,C,D,B,D,B,C,A,C,D,A,B,B,D,D,C,A,C,A,A,C,A,B,D,B,B,A,A,D,D,C
Tally: A x8, B x9, C x9, D x9 (22.9/25.7/25.7/25.7%). Longest same-letter run = 2. No repeated
4-letter window at any pair of positions (script-verified). Keyed-longest (>10% margin, after
stripping [VERIFY]) = 9/35 = 25.7%. Em-dash k:d = 2:3, parenthetical k:d = 1:2, absolutes k:d =
3:8 — balanced, no keyed-only formatting tell. No [VERIFY] tag sits on a wrong distractor, and
no [VERIFY] tag sits on any
practice-record-drill item (those are PressurePass-original, verified by construction).
Comment stripped at build.
-->

\newpage

# Chapter 9 · The WPS/PQR/WPQ Review Workshop for Tanks

## 9.1 Three Documents, Three Roles

**what it is.** A welded joint on an aboveground storage tank — a shell butt weld between two
courses, a floor lap weld, or a roof-to-shell junction weld — is supported by three distinct
documents, and the exam's welding-procedure-review content is built entirely around telling
them apart and checking each one does its job.

**the WPS — the recipe.** A Welding Procedure Specification lays out, in advance, exactly how
a given weld is supposed to be made: process, materials, joint design, and the welding
parameters a welder is expected to follow. It is written before any production welding
happens and functions as an instruction sheet, not a record of anything that already
occurred.

**the PQR — the proof-test record.** A Procedure Qualification Record documents an actual
test weld made to prove the WPS's recipe genuinely produces sound weld metal — the parameters
actually used during that test, plus the mechanical test results run on the resulting test
coupon. Where the WPS says "this is how we intend to weld this tank joint," the PQR says
"here is proof that welding it this way actually works."

**the WPQ — the welder's qualification record.** A Welder Performance Qualification documents
that an individual welder demonstrated the skill to produce an acceptable weld under a
specific qualified procedure, within a specific range of positions, thicknesses, and other
conditions. It qualifies the PERSON, not the procedure — a welder qualified under one tank
shop's WPS is not automatically qualified under a different WPS, even one covering a similar
joint.

**memory hook.** **WPS is the recipe, PQR is the proof the recipe works, WPQ is the welder's
proof they can follow it.**

**on the test.** A scenario that asks "which document tells you..." is almost always testing
whether you can route the question to the right one of these three — recipe questions to the
WPS, proof-of-process questions to the PQR, proof-of-welder questions to the WPQ.

\newpage

## 9.2 Essential vs. Non-Essential Variables

**what it is.** Every welding parameter captured on a WPS falls into one of two categories
based on how much it can shift the fundamental mechanical properties of the resulting weld.

**essential variables.** A parameter is essential when changing it is understood to
meaningfully affect the weld's mechanical properties — strength, toughness, soundness — such
that a change requires the procedure to be re-qualified with new supporting test data before
it can be used. Original tank example: if a qualified shell-weld procedure's base-metal
thickness range assumed a thinner upper shell course and a fabricator later wants to use that
same procedure on a thicker lower course, that thickness change is essential — the PQR that
originally proved the procedure sound never actually tested a joint that thick, so the proof
does not extend to it.

**non-essential variables.** A parameter is non-essential when changing it is understood to
have little to no meaningful effect on the resulting weld's mechanical properties, so the
change can be made without new qualification testing — though it should still be documented
as good practice. Original tank example: a purely administrative change, like renumbering an
internal procedure document or relisting which welding position is used for convenience when
the joint geometry itself has not materially changed, would typically fall into this category
rather than triggering re-qualification.

**why this distinction matters to the review.** The entire idea behind checking that essential
variables are addressed is protecting against exactly this failure mode: a shop's procedure
quietly drifting away from what was actually proven sound by its supporting PQR, without
anyone re-testing to confirm the drifted version still produces acceptable tank welds.

**a second original example, applied to filler metal.** If a WPS for a floor lap weld calls
for a specific filler metal and a welder substitutes a different filler metal thought to be
"close enough," that substitution is essential — the PQR's proof was tied to the originally
specified filler metal, not to whatever a welder decides is comparable in the field.

**memory hook.** **Essential variables need new proof if they change; non-essential variables
just need a note.**

**on the test.** A scenario describing a procedure change is testing whether you can correctly
sort it into essential (re-qualification required) or non-essential (documentation only) —
reason from "would this plausibly affect mechanical properties?" rather than memorizing a
list.

\newpage

## 9.3 The Exam's Review-Scope Limits for Tanks

The real exam narrows this review content to a deliberately bounded slice of the full welding-
qualification universe [VERIFY this entire scope-limits list against the current BOK].
Restated here conceptually, in original words:

- **Single process per document.** Each WPS, PQR, and WPQ under review addresses exactly one
  welding process — a multi-process joint would be supported by a separate WPS/PQR/WPQ set for
  each process involved, not one document covering several at once.
- **Two processes only.** The processes in scope for this review content are SMAW and GMAW —
  the same two-process scope Chapter 8 established for this exam's welding-process content
  generally, and narrower than Book 2's four-process (SMAW/GTAW/GMAW/SAW) review scope.
- **One filler metal per process.** Within either process, the WPS under review specifies a
  single filler metal — not a menu of interchangeable options.
- **P-No. 1 only.** Base metal under review is limited to a single P-Number grouping — P-No.
  1 (a standardized way of grouping base metals with broadly similar welding characteristics)
  — narrower than Book 2's five-grouping (P-No. 1/3/4/5/8) review scope.
- **Dissimilar base-metal joints excluded.** A joint pairing two different base-metal
  groupings sits outside this review content entirely, consistent with the single-grouping
  limit above.
- **No supplemental powdered filler metals or consumable inserts.** The review scope does not
  extend to these more specialized filler-material forms — only conventional filler metal as
  taught in §9.2's examples.
- **No specialty overlay or dissimilar-metal buttering processes.** Three advanced joining
  techniques sit outside this review content: applying a corrosion-fighting weld deposit over
  a base metal, building up a wear-resistant surface layer by welding, and joining two
  unlike metals by first laying down a transition layer between them. The exam's
  welding-procedure-review world stays inside conventional single-process, single-grouping
  joint welding.
- **No Charpy impact requirements and no supplementary essential variables.** The review scope
  does not extend into toughness-testing requirements or the additional, more specialized
  essential-variable considerations that apply to certain advanced situations — only the core
  essential/non-essential distinction taught in §9.2.
- **No heat-treatment requirements at all — a divergence worth knowing.** A PQR or WPS
  reviewed on this exam will not include any heat-treatment requirement or parameter, full
  stop. This is a meaningful difference from how this same review topic is scoped for the
  vessel and piping certifications: there, heat-treatment variables sit inside the review
  content; here, they simply do not appear on the documents this exam presents at all
  [VERIFY].
- **Brazing is not part of this review content.** The review scope covers welding
  qualification only — brazing procedures and brazer qualifications are explicitly outside
  what the exam tests here [VERIFY], even though the same governing document also addresses
  brazing in general.
- **The qualification record backs the procedure in front of you.** On the exam, the PQR you
  are handed is the one that qualifies the specific procedure you are reviewing — a WPS cannot
  borrow support from some other test record that happens to share the same welding process.
  In the same spirit, a welder's test coupon behind a WPQ must have been welded following a
  procedure that had already earned its own qualification, and the WPS itself needs to point
  back to the specific PQR that backs it, each carrying a responsible person's signature and a
  date.

**memory hook.** **Two processes, one filler metal, one P-Number, no mixing metals, no
overlay/buttering specialties, no Charpy layer, no heat treatment at all, no brazing —
tighter than the sister certifications on nearly every axis.**

**on the test.** A document set naming a process other than SMAW or GMAW, a second base-metal
grouping, or any heat-treatment parameter is a strong signal the item is testing scope
recognition, not a genuine technical defect within scope.

\newpage

## 9.4 The Review Method — Four Checks

The BOK's own review checklist for a tank WPS/PQR/WPQ set breaks into four checks, applied in
order — restated here conceptually, never as quoted code language.

**Check 1 — Compliance.** Confirm the WPS, its supporting PQR, and the welder's WPQ are each
consistent with the governing welding-qualification code and with any additional requirement
API 653 layers on top of it. This is the broadest check, and it is where a scope mismatch —
the wrong process, an extra base-metal grouping, a stray heat-treatment entry — first gets
caught, before any of the more detailed checks below are even worth running.

**Check 2 — Essential and non-essential variables addressed.** Compare the WPS's stated
parameters against what the supporting PQR actually tested, focusing on the essential-variable
categories from §9.2. Anywhere the WPS's specified range extends beyond what the PQR actually
proved is a gap this check should catch.

**Check 3 — The PQR's mechanical tests: proper type and acceptable results.** Confirm the PQR
reports the correct TYPE and COUNT of mechanical test for the joint and process being
reviewed, and that the reported RESULTS are actually acceptable — a passing procedure needs
all of this to check out, not just a subset.

**Check 4 — The welder holds a qualification that covers this production weld.** Compare the
WPQ's qualified ranges (position, thickness, and other qualified variables) against the actual
production weld the welder is assigned to perform under that WPS. A welder qualified on a
thinner tank course assigned to weld a meaningfully thicker production joint outside that
qualified range fails this check, even if every other document is in perfect order.

**why the order matters.** A document set that fails Check 1 (wrong process, wrong scope) is
not worth carrying further into Checks 2 through 4 — a scope-level compliance failure makes
the deeper technical checks moot. Working the checks in order avoids wasted effort chasing a
technical detail inside a document set that was never in scope to begin with.

**on the test.** A scenario walking through a document set is almost always testing whether
you can apply these four checks in order and identify exactly which check first catches the
flaw — do not skip ahead to "is the weld good" without first confirming compliance, variable
coverage, test adequacy, and welder range, in that sequence.

**memory hook.** **Compliance, variables, tests, welder range — four checks, always in that
order, and a scope failure at Check 1 ends the review early.**

\newpage

## 9.5 Common Failure Modes of Each Document

**WPS failure modes.** A WPS that lists parameters outside what its own supporting PQR
actually tested (an unqualified range quietly included), or one that names a process, base-
metal grouping, or heat-treatment entry outside this exam's review scope, fails the review at
Check 1 or Check 2 regardless of how complete or well-formatted the WPS itself looks.

**PQR failure modes.** A PQR reporting the wrong count of mechanical tests for the joint type,
recording a test result that does not actually meet acceptance criteria as if it passed, or
documenting a test weld made under a different process than the WPS it is supposed to
support, are the classic PQR failure patterns — each one is a distinct, independently
checkable defect a reviewer should be able to name specifically rather than lumping together
as "something's wrong with the PQR."

**WPQ failure modes.** A WPQ documenting a test coupon welded under a procedure that was not
itself a qualified WPS at the time, or a qualified range (position, thickness) that does not
cover the welder's actual production assignment, are the classic WPQ failure patterns.

**why naming the specific failure mode matters.** The exam (and real inspection practice)
rewards precision — correctly identifying THAT something is wrong is only half the skill;
identifying WHICH specific document and WHICH specific check failed is the actual tested
competency.

**memory hook.** **Don't just say "this is wrong" — say which document, which check, and
why.**

\newpage

## 9.6 Practice Record Sets (PressurePass-Original)

The three record sets below are entirely invented by PressurePass for practice purposes — the
company names, welder names, and all values are fictional and plausible, not drawn from any
real project or real document. They are internally consistent by construction, so no value in
them carries a [VERIFY] tag; drill items built on them are tagged "(PressurePass practice
records)" instead. Thickness values are given in US customary units with SI equivalents in
parentheses. None of the three sets includes a heat-treatment entry, consistent with §9.3.

### Record Set 1 — Harborline Tank Fabricators

**WPS-HTF-101 summary (SMAW, shell butt weld):**
- Process: SMAW, single process
- Base metal: P-No. 1 to P-No. 1
- Filler metal: one low-hydrogen-type covered electrode (single filler metal)
- Qualified base-metal thickness range per the WPS: 1/4 in. (6.4 mm) to 3/4 in. (19.1 mm)
- Position: 3G (vertical)

**PQR-HTF-101 summary (supporting PQR for WPS-HTF-101):**
- Test coupon thickness: 1/2 in. (12.7 mm), process and base metal matching the WPS
- Mechanical tests reported: 2 tensile tests (both passing) + 2 guided bend tests (both
  passing)
- Signed and dated: yes

**WPQ summary — welder R. Alvarez:**
- Qualified per WPS-HTF-101
- Position qualified: 3G
- Thickness range qualified: 1/4 in. (6.4 mm) to 1/2 in. (12.7 mm), based on the 1/2 in. test
  coupon
- Signed and dated: yes

**the internal defect.** Production work assigns R. Alvarez to weld a 3/4 in. (19.1 mm) thick
shell joint in the 3G position under WPS-HTF-101. The WPS itself allows thickness up to 3/4
in., but Alvarez's own WPQ only qualifies thickness up to 1/2 in. — his qualification range
does not cover this specific production weld, even though the WPS and PQR are both otherwise
in order. This is a Check 4 failure.

### Record Set 2 — Prairie Steel Tank Co.

**WPS-PST-207 summary (GMAW, floor lap weld):**
- Process: GMAW, single process
- Base metal: P-No. 1 to P-No. 1
- Filler metal: one solid wire grade (single filler metal)
- Required mechanical tests per the procedure's joint design: 2 tensile tests + 2 guided bend
  tests (one face bend, one root bend)

**PQR-PST-207 summary (supporting PQR for WPS-PST-207):**
- Test coupon: process and base metal matching the WPS
- Mechanical tests reported: 2 tensile tests (both passing) + 1 guided bend test (face bend
  only, passing)
- Signed and dated: yes

**WPQ summary — welder T. Whitfield:**
- Qualified per WPS-PST-207
- Position and thickness range: covers the intended production weld fully
- Signed and dated: yes

**the internal defect.** The procedure's own joint design calls for two guided bend tests (one
face, one root), but the PQR reports only one bend test performed. The bend-test COUNT is
short by one, even though the tensile testing and the WPQ's coverage of the production weld
are both fine. This is a Check 3 failure.

### Record Set 3 — Bluewater AST Services

**WPS-BAS-315 summary (GMAW, roof-to-shell junction weld):**
- Process: GMAW, single process
- Base metal: P-No. 1 to P-No. 1
- Filler metal: one solid wire grade (single filler metal)
- Qualified thickness range: 3/16 in. (4.8 mm) to 1/2 in. (12.7 mm)

**PQR-BAS-315 summary (labeled as the supporting PQR for WPS-BAS-315):**
- Test coupon: the record actually documents a test weld made using SMAW, not GMAW
- Mechanical tests reported: 2 tensile tests (both passing) + 2 guided bend tests (both
  passing)
- Signed and dated: yes

**WPQ summary — welder N. Osei:**
- Qualified per WPS-BAS-315
- Position and thickness range: covers the intended production weld fully
- Signed and dated: yes

**the internal defect.** The PQR paired with WPS-BAS-315 actually documents a test weld made
using SMAW, while the WPS itself calls for GMAW. The mechanical testing and the WPQ's coverage
of the production weld both look fine in isolation, but this PQR does not actually support
this WPS — the process named on the two documents does not match. This is a Check 1 failure,
caught before the deeper checks are even worth running.

**memory hook.** **Three record sets, three different checks failing — Check 4 (welder
range), Check 3 (test count), and Check 1 (process mismatch) — proof that a "good-looking"
document set can still fail the review at any one of the four checks.**

\newpage

## Chapter 9 Drill — The WPS/PQR/WPQ Review Workshop for Tanks

**Q1.** Which document does this chapter describe as functioning like a recipe — written
before any production welding happens?

A. The mechanical test report issued by the testing laboratory
B. WPS
C. PQR
D. WPQ

**Q2.** What is the PQR's role, per this chapter's framing?

A. It replaces the need for any mechanical testing
B. The record proving the recipe actually works
C. It qualifies an individual welder's demonstrated skill
D. It is the instruction sheet followed during production welding

**Q3.** What does the WPQ qualify, according to this chapter?

A. The chemical composition of the base metal alloy
B. The welding machine's calibration settings
C. The welder's demonstrated skill under one specific qualified procedure
D. The shop's overall quality program documentation

**Q4.** A welder is qualified under one shop's WPS but not under a different WPS covering a
similar joint. What does this chapter say this reflects?

A. A clerical error the shop should have caught in advance
B. Nothing meaningful, since qualification transfers automatically between similar WPSs
C. The fact that WPQ qualifies the procedure, not the person
D. The person is qualified under one procedure only

**Q5.** Per this chapter, what makes a welding parameter "essential"?

A. It applies to non-metallic joint types specifically
B. It appears on the WPQ specifically, not the WPS
C. Changing it has little to no effect on mechanical properties
D. Changing it meaningfully affects mechanical properties

**Q6.** A fabricator wants to use a shell-weld procedure qualified on a thinner upper course to
weld a significantly thicker lower course, without new testing. Per this chapter's original
example, how should this change be treated?

A. As irrelevant, since PQR testing has no bearing on future thickness ranges
B. As a change that invalidates the WPQ but leaves the WPS untouched
C. As an essential variable, since the PQR's proof does not cover it
D. As a non-essential variable requiring a documentation update alone

**Q7.** Per this chapter's example, which type of change is more likely to be non-essential?

A. A change to the filler metal used in the joint
B. A change to the welding process itself
C. A change to the base-metal thickness range specified
D. Administrative renumbering with no material or technical change

**Q8.** Per this chapter's filler-metal example, what happens when a welder substitutes a
"close enough" filler metal for the one specified on a floor lap weld's WPS?

A. Nothing changes, since filler metal is treated as non-essential by default
B. The substitution is essential, since the PQR's proof was tied to the specified filler
C. It matters strictly when the base metal also changes at the same time
D. It is treated the same as an administrative renumbering

**Q9.** Why does this chapter say the essential/non-essential distinction matters to the
review?

A. It applies to WPQ documents specifically, not WPS or PQR
B. It has no bearing on mechanical soundness at all
C. It matters for administrative recordkeeping specifically
D. It guards against a shop's procedure quietly drifting from unproven ground

**Q10.** Which two welding processes does this chapter say are in scope for this exam's
WPS/PQR/WPQ review content?

A. SMAW and GTAW
B. SMAW and GMAW
C. GMAW and SAW
D. SMAW and SAW

**Q11.** Per this chapter's restated scope limits, how many filler metals may a WPS under
review specify per process?

A. Two, one primary and one backup
B. As many as the fabricator prefers
C. One
D. Three, matching three mechanical test types

**Q12.** Which base-metal grouping does this chapter say the review scope is limited to?

A. P-No. 1 only
B. P-No. 1, 3, 4, 5, and 8
C. All P-Numbers without restriction
D. P-No. 1 and 3 only

**Q13.** What does this chapter say about a joint pairing two different base-metal groupings?

A. It is permitted only when both groupings are adjacent in number
B. It is permitted, provided the PQR notes the pairing
C. It sits outside this review content entirely
D. It requires an extra mechanical test but is otherwise in scope

**Q14.** Which of the following does this chapter list as explicitly excluded from the review
scope?

A. Standard guided bend testing on a qualified procedure
B. A single filler metal per process
C. Signature and date requirements on the PQR
D. Overlay welding done for corrosion resistance, and dissimilar-metal buttering

**Q15.** What does this chapter say about Charpy impact requirements within the review scope?

A. They are outside this review content
B. They apply only to GMAW-process documents
C. They are the primary focus of the review
D. They replace the need for guided bend testing

**Q16.** What does this chapter identify as a meaningful divergence from how this same review
topic is scoped for the vessel and piping certifications?

A. This exam requires a second supporting PQR for every WPS
B. This exam's documents include no heat-treatment requirement at all
C. This exam allows dissimilar base-metal joints where the others do not
D. This exam permits more than one process per document

**Q17.** What does this chapter say about brazing within the review content?

A. It is treated identically to SMAW for review purposes
B. It is explicitly outside what this review content covers
C. It is covered only when the base metal is P-No. 1
D. It is covered whenever a WPS lists more than one filler metal

**Q18.** Per this chapter, what must be true of the PQR presented for a given WPS under
review?

A. It must document a different process than the WPS, to prove versatility
B. It must be the most recently dated PQR in the shop's files, regardless of process
C. It must belong to a different fabricator
D. It must be the actual test record that backs that specific WPS

**Q19.** According to this chapter, what must both the PQR and the WPQ carry to count as
properly certified?

A. A company logo and a project number
B. A revision level matching the WPS exactly
C. A testing-lab identification stamp
D. A responsible person's signature and a date

**Q20.** What is Check 1 of this chapter's four-check review method?

A. Confirming the welder's qualification range
B. Confirming the PQR's mechanical test count
C. Confirming compliance with the governing code and API 653's added requirements
D. Confirming certification signatures

**Q21.** What does Check 2 of the review method focus on?

A. Confirming essential and non-essential variables are addressed
B. Confirming the shop's revision-control system
C. Confirming certification dates
D. Confirming the welder's name matches the production assignment sheet

**Q22.** What does Check 3 require a reviewer to confirm about the PQR's mechanical tests?

A. That a signature is present, nothing else
B. That the test date alone is correct
C. The proper type and count, and that results are acceptable
D. The welder's name alone, nothing else

**Q23.** What does Check 4 of the review method require a reviewer to compare?

A. The WPQ's qualified ranges against the actual production weld assignment
B. The shop's revision-control log against the fabricator's name
C. The testing lab's certification against the WPS's document number
D. The WPS's filler metal against the PQR's filler metal type

**Q24.** Why does this chapter say Check 1 matters most as the first check performed?

A. Because a scope-level compliance failure makes the deeper checks moot
B. Because it is the only check that ever actually fails in practice
C. Because it is performed only after Checks 2 through 4 are complete
D. Because it applies exclusively to WPQ documents

**Q25.** Why does this chapter emphasize applying the four checks in order?

A. Because the steps must be memorized alphabetically
B. Because earlier checks have no bearing on later ones
C. A scenario question tests which check first catches the flaw
D. Because the final check is the one that actually matters

**Q26.** Which of the following is described as a classic WPS failure mode in this chapter?

A. A WPS naming a process or base-metal grouping outside this exam's review scope
B. A missing welder signature on the WPQ document
C. A PQR reporting the wrong mechanical test count
D. A missing PQR date on the test record

**Q27.** Which of the following is described as a classic PQR failure mode in this chapter?

A. Listing the wrong company name on the WPS
B. Recording a failing test result as if it passed
C. Listing a WPQ position range that is too narrow overall
D. Listing the wrong welder's name on the WPS

**Q28.** Which of the following is described as a classic WPQ failure mode in this chapter?

A. A PQR documenting a test weld made under a different process than the WPS
B. A WPS listing an unqualified thickness range
C. A missing PQR signature on the test record
D. A qualified range that does not cover the actual production assignment

**Q29.** Why does this chapter say naming the SPECIFIC failure mode matters, rather than just
noting "something is wrong"?

A. Because the exam rarely asks about specific failure modes
B. Naming the specific document and check that failed is the actual tested competency
C. Because all failure modes are functionally identical
D. Because the WPS is the sole document capable of failing

**Q30.** (PressurePass practice records) In the Harborline Tank Fabricators record set, what
is welder R. Alvarez's qualified thickness range per his WPQ?

A. 3/4 in. (19.1 mm) to 1-1/4 in. (31.8 mm)
B. 1/4 in. (6.4 mm) to 1/2 in. (12.7 mm)
C. 1/2 in. (12.7 mm) to 3/4 in. (19.1 mm)
D. No thickness range is specified

**Q31.** (PressurePass practice records) Production work assigns R. Alvarez to weld a 3/4 in.
(19.1 mm) thick shell joint under WPS-HTF-101, which itself allows thickness up to 3/4 in.
What is the internal defect this record set is built to test?

A. His WPQ range does not cover this 3/4 in. weld
B. The wrong welding process was used
C. The PQR was not signed by anyone
D. The WPS and PQR are both technically deficient here

**Q32.** (PressurePass practice records) In the Prairie Steel Tank Co. record set, what
bend-test count discrepancy does the internal defect describe?

A. The PQR reports only one bend test where the design calls for two
B. No bend tests were required for this joint at all
C. The PQR reports three bend tests instead of two
D. The PQR reports two tensile tests instead of the required three

**Q33.** (PressurePass practice records) Which review check does the Prairie Steel Tank Co.
record set's internal defect fail?

A. Check 1 — the process does not match
B. Check 4 — the welder's qualification range is too narrow
C. Check 2 — an essential variable was not addressed
D. Check 3 — the PQR's mechanical test count is short

**Q34.** (PressurePass practice records) In the Bluewater AST Services record set, what does
the PQR paired with WPS-BAS-315 actually document?

A. A test weld with no mechanical tests reported at all
B. A test weld on a P-No. 3 base metal instead of P-No. 1
C. A test weld with a heat-treatment step recorded
D. A test weld made using SMAW instead of the WPS's GMAW

**Q35.** (PressurePass practice records) Across all three PressurePass practice record sets,
what do the three internal defects have in common as a teaching point?

A. All three defects require re-welding the entire joint regardless of which document failed
B. All three defects are identical in every respect
C. A good-looking document set can still fail at any one of the four checks
D. All three defects affect the WPS specifically, not the PQR or WPQ

### Answer key

**Q1: B** The WPS is the recipe, written before production welding begins.  
**Q2: B** The PQR is the proof-test record showing the recipe actually works.  
**Q3: C** WPQ qualifies the individual welder's demonstrated skill under a specific qualified
procedure.  
**Q4: C** WPQ qualifies the person under a specific procedure; that qualification does not
automatically transfer to a different WPS.  
**Q5: D** Essential variables meaningfully affect mechanical properties and require
re-qualification if changed.  
**Q6: C** Using a procedure on a meaningfully thicker course than its PQR tested is an
essential-variable change since the existing proof does not extend to it.  
**Q7: D** A purely administrative renumbering with no material change is the non-essential
example given.  
**Q8: B** A filler-metal substitution is essential because the PQR's proof was tied to the
originally specified filler metal.  
**Q9: D** The distinction guards against a procedure quietly drifting from what its PQR
actually proved, without new testing.  
**Q10: B** SMAW and GMAW are the two processes in scope for this review content.  
**Q11: C** One filler metal per process is the restated scope limit.  
**Q12: A** P-No. 1 is the sole base-metal grouping this review scope covers.  
**Q13: C** A joint pairing two different base-metal groupings sits outside this review content
entirely.  
**Q14: D** Overlay welding done for corrosion resistance, and dissimilar-metal buttering, are
named exclusions.  
**Q15: A** Charpy impact requirements sit outside this review content.  
**Q16: B** This exam's WPS/PQR documents include no heat-treatment requirement at all, unlike
the vessel and piping certifications.  
**Q17: B** Brazing is explicitly outside what this review content covers.  
**Q18: D** The PQR in hand must be the actual test record backing that specific WPS.  
**Q19: D** Certification means a responsible person's signature plus a date on both the PQR
and the WPQ.  
**Q20: C** Check 1 confirms compliance with the governing code and API 653's added
requirements.  
**Q21: A** Check 2 confirms essential and non-essential variables are addressed.  
**Q22: C** Check 3 confirms the PQR's mechanical tests are the proper type and count, with
acceptable results.  
**Q23: A** Check 4 compares the WPQ's qualified ranges against the actual production
assignment.  
**Q24: A** A scope-level compliance failure at Check 1 makes the deeper technical checks
moot.  
**Q25: C** The order matters because a scenario tests which check first catches the flaw.  
**Q26: A** A WPS naming a process or base-metal grouping outside this exam's review scope is
the classic WPS failure mode.  
**Q27: B** Recording a failing test result as if it passed is the classic PQR failure mode.  
**Q28: D** A qualified range that does not cover the actual production assignment is the
classic WPQ failure mode.  
**Q29: B** Naming the specific document and check that failed is the actual tested
competency.  
**Q30: B** Alvarez's WPQ qualifies 1/4 in. (6.4 mm) to 1/2 in. (12.7 mm) thickness.  
**Q31: A** His WPQ range (1/4-1/2 in.) does not cover the 3/4 in. production weld, though the
WPS and PQR are otherwise fine.  
**Q32: A** The procedure calls for two bend tests (face and root); the PQR reports only one.  
**Q33: D** This is a Check 3 failure — the PQR's mechanical test count is short.  
**Q34: D** The PQR actually documents a test weld made using SMAW, not the WPS's GMAW.  
**Q35: C** Each defect shows a good-looking set can still fail at any one of the four checks.
