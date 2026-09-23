\newpage



\newpage

# Chapter 27 · API 1104 — Structure Map

Part 4 is the API 1104 track. If you chose AWS D1.1 for your Part C code, you can skip
straight to Part 5. Everything in this chapter and the next is self-contained for the
API 1104 candidate.

This chapter does for API 1104 exactly what Chapter 24 did for AWS D1.1: it answers, over
and over, one question — **if this comes up on Part C, where in the code book do I go?**
Nothing here tells you what a section, table, or figure *says*. Everything tells you *where
it lives*, so your hand goes to the right page on the first try.

Every section number, subsection number, table number, figure number, and annex letter in
this chapter is a real fact about API 1104's organization — confirm each one against the front matter and table of contents
of the exact code edition permitted for your exam sitting before you rely on it. API 1104
has been reissued across multiple editions, and, like AWS D1.1, its section numbering is not
guaranteed to be identical from one edition to the next.

## 27.1 The Section Skeleton — and Why This Code Is a Popular Part C Choice

**what it is.** API 1104's technical content is organized into thirteen numbered sections,
each dedicated to one phase of pipeline welding work:

| Section | Topic |
|---------|-------|
| 1 | Scope |
| 2 | Normative References |
| 3 | Terms, Definitions, Acronyms, and Abbreviations |
| 4 | Specifications (Equipment, Materials) |
| 5 | Qualification of Welding Procedures with Filler Metal Additions |
| 6 | Qualification of Welders |
| 7 | Design and Preparation of a Joint for Production Welding |
| 8 | Inspection and Testing of Production Welds |
| 9 | Acceptance Standards for NDT |
| 10 | Repair and Removal of Weld Defects |
| 11 | Procedures for NDT |
| 12 | Mechanized Welding with Filler Metal Additions |
| 13 | Automatic Welding Without Filler Metal Additions |

Past Section 13, the code carries a short set of normative annexes, lettered A through C
 (covered in 13.6).

**why it matters.** One of the reasons candidates gravitate toward API 1104 for Part C is
that it is a noticeably more compact document than AWS D1.1 — a recent edition's technical
content and annexes run to roughly a hundred-some pages, well under the length of
D1.1's combined clause-and-annex volume. Fewer pages does not mean fewer traps (Chapter 28
covers plenty), but it does mean a well-drilled candidate can physically flip the whole
document faster, which matters under a fixed per-question clock.

**a numbering note.** One more structural habit worth learning before the drill: API 1104's
tables and figures number sequentially straight through the entire document — Table 1,
Table 2, Table 3, and so on — rather than carrying a section-number prefix the way some
other codes do. A bare table number by itself does not tell you which section it
belongs to; confirm the section from the surrounding text, not from the number alone.

**on the test.** Part C scenarios describe a pipeline welding situation — a girth weld
being radiographed, a welder being qualified, a defect found in a production weld — and
expect you to know which section governs without being told the number.

**memory hook.** **Scope, refs, terms, specs — then qualify the procedure, qualify the
welder — then design, inspect, accept, repair — then NDT procedures, then mechanized,
then automatic.** Say the thirteen topics in order until it is automatic.

### The edition trap

Like AWS D1.1, API 1104 has been revised and reissued across editions, and a candidate
studying from an older printing, an old prep sheet, or a hand-me-down tab set can carry
section numbers that do not match the exact copy in front of them on exam day.
**Always confirm your section skeleton against the table of contents of the exact copy on
your desk** — never against memory of a number learned from a single source, including
this book.

## 27.2 Procedure Qualification, Specifications, and Design/Prep — Sections 4, 5, 7

**Specifications — Section 4.** Baseline equipment and materials requirements that
apply before any procedure or welder qualification work begins live here.

**Qualification of Welding Procedures with Filler Metal Additions — Section 5.**
This is the home section for qualifying a manual or semiautomatic Welding Procedure
Specification (WPS) by test. Several of the most-used lookup targets in the whole track
live inside this one section:

- **The Welding Procedure Specification itself** — subsection 5.3, which is also
 where a sample WPS form is shown as Figure 1.
- **Essential variables for procedure qualification** — subsection 5.4.
- **Welding and testing of test joints, butt welds** — subsections 5.5-5.6.
- **Welding and testing of test joints, fillet welds** — subsections 5.7-5.8.

**Design and Preparation of a Joint for Production Welding — Section 7.**
Workmanship-adjacent production requirements — alignment, lineup clamp use, bevel,
weather conditions, clearance, cleaning between beads, position and roll welding, weld
identification, and preheat/PWHT — are collected in subsections across this section
. **Preheat and PWHT** specifically sits at the end of this section's subsection
run.

**on the test.** Do not confuse Section 5 (qualifying the *procedure* by test, with filler
metal, manual/semiautomatic) with Section 7 (governing *production joint* workmanship on
an already-qualified procedure). A scenario naming a qualification test coupon points to
Section 5; a scenario describing fit-up, alignment, or field cleanliness on a production
joint points to Section 7.

**memory hook.** **Specs say what's allowed. Qualify-the-procedure says what passed a
test. Design/prep says how the joint gets built once the procedure is already good.**

## 27.3 Welder Qualification — Section 6

**what it is.** Section 6 governs qualifying an individual welder, separate from the
procedure qualification covered in Section 5. Inside this section:

- **Single qualification** — subsection 6.2.
- **Multiple qualification** — subsection 6.3, covering a welder qualifying to
 weld more than one position/diameter/thickness combination from one test.
- **Visual examination of the welder's test weld** — subsection 6.4.
- **Destructive testing of the welder's test weld** — subsection 6.5.
- **Nondestructive testing (NDT), butt welds only** — subsection 6.6.
- **Retesting** — subsection 6.7.

**why it matters.** A scenario that names a welder by role ("a welder is being qualified to
weld on multiple diameters from a single test") is a Section 6 lookup, not a Section 5
lookup, even though both sections use similar test-coupon language.

**on the test.** Watch for scenarios that blend procedure qualification and welder
qualification in the same sentence. A question about whether the WPS itself qualifies
points to Section 5; a question about whether this specific welder is qualified points to
Section 6.

**memory hook.** **Section 5 tests the procedure. Section 6 tests the person.**

## 27.4 Inspection, Acceptance, and NDT Procedures — Sections 8, 9, 11

**Inspection and Testing of Production Welds — Section 8.** Who has the right to
inspect, what methods are used, and how inspection and NDT personnel themselves are
qualified/certified all live here — subsections for rights of inspection, methods of
inspection, qualification of inspection personnel, and certification of NDT personnel
. Section 8 governs the inspection *process and personnel*, not the accept/reject
values themselves.

**Acceptance Standards for NDT — Section 9.** This is the single most heavily
tested section on the API 1104 track, because it is where the accept/reject criteria for
every major NDE method live, one subsection per method:

- **Radiographic testing acceptance** — subsection 9.3.
- **Magnetic particle testing acceptance** — subsection 9.4.
- **Liquid penetrant testing acceptance** — subsection 9.5.
- **Ultrasonic testing acceptance** — subsection 9.6.
- **Visual acceptance standards for undercutting** — subsection 9.7, paired with a
 table of maximum undercut dimensions.

**Procedures for NDT — Section 11.** A separate section, positioned after Repair
(Section 10), covers *how each NDE method is technically performed* — radiographic,
magnetic particle, liquid penetrant, and ultrasonic test methods — as distinct from
Section 9's accept/reject values for the results those methods produce.

**why it matters.** Chapter 28 goes deep on exactly this cluster, because it is where the
highest density of exam questions and the highest density of navigation traps both live.
This section only establishes the addresses.

**memory hook.** **Section 8 says who inspects and how. Section 9 says pass or fail. Section
11 says how the test itself is technically run.**

## 27.5 Repair, Mechanized Welding, and Automatic Welding — Sections 10, 12, 13

**Repair and Removal of Weld Defects — Section 10.** A self-contained section
covering authorization for repair, repair procedure, repair welder qualification,
supervision, and the repair section's own acceptance criteria — separate from Section 9's
original production-weld acceptance criteria.

**Mechanized Welding with Filler Metal Additions — Section 12.** A parallel track
to Section 5, but for mechanized (rather than manual/semiautomatic) welding that still adds
filler metal — with its own procedure qualification, its own essential variables
subsection, and its own equipment/operator qualification subsection, all inside Section 12
rather than folded into Section 5 or Section 6.

**Automatic Welding Without Filler Metal Additions — Section 13.** A further
parallel track — for automatic welding processes (such as flash-butt welding) that join
metal without adding filler — with its own procedure qualification, essential variables,
and equipment/operator qualification subsections, again self-contained inside Section 13
rather than scattered into the general sections.

**on the test.** A scenario naming "mechanized" or "automatic" welding is a signal to leave
Sections 5/6 and check Sections 12/13 instead, even when the underlying question type
(essential variables, operator qualification, acceptance) looks identical to something you
already know how to find for manual/semiautomatic work.

**memory hook.** **Repair gets its own section. Mechanized and automatic each get their own
parallel track — don't go looking for them inside Section 5 or Section 6.**

## 27.6 How the Annexes Are Organized

**what it is.** Past Section 13, API 1104 carries three lettered annexes, and — unlike AWS
D1.1's mixed normative/informative annex set — all three are labeled normative in a recent
edition:

- **Annex A (normative) — Alternative Acceptance Standards for Girth Welds**. This
 is the fitness-for-service branch: a route for evaluating girth-weld imperfections against
 engineering-critical-assessment-based limits instead of Section 9's standard
 workmanship-based limits, available only when the governing project specification and
 supporting procedures meet this annex's own stated prerequisites. Chapter 28
 covers this branch as a dedicated trap.
- **Annex B (normative) — In-service Welding**. Provisions specific to welding
 performed on a pipeline or facility that remains in service — as distinct from new
 construction covered by the numbered sections — live here, with their own qualification
 test specimen tables.
- **Annex C (normative) — Requests for Interpretation and Request for Revision to the
 Document**. An administrative annex covering how a user submits an interpretation
 or revision request to the code body, not a technical welding annex.

**why it matters.** A candidate carrying a D1.1-trained habit of treating "annex" as a
signal to check normative-versus-informative status should still check the label every
time — but should not assume API 1104 mirrors D1.1's mix. In a recent edition, none of API
1104's three lettered annexes is informative; all carry binding content once their
own applicability conditions are met.

**on the test.** Before relying on annex content, confirm two things: (1) which annex letter
actually matches your scenario's topic, and (2) whether that annex's own stated prerequisites
(most relevant for Annex A) are actually satisfied by the scenario — an annex being
normative does not mean it automatically applies to every girth weld.

**memory hook.** **Annex letter tells you the topic. This code's own annexes are normative —
but Annex A still has to be switched on by the scenario, not assumed.**

\newpage

## Chapter 27 Drill

**Q1.** A Part C scenario asks which section defines the scope and applicability of API
1104 as a whole. Where do you look first?
A. Section 4, Specifications
B. Section 6, Qualification of Welders
C. Section 1, Scope 
D. Annex C, Requests for Interpretation

**Q2.** A scenario requires confirming which other standards API 1104 points to for
supporting requirements. Which section is built for that lookup?
A. Section 2, Normative References 
B. Section 3, Terms, Definitions, Acronyms, and Abbreviations
C. Section 9, Acceptance Standards for NDT
D. Section 11, Procedures for NDT

**Q3.** A scenario describes a manual welding procedure being qualified by test, with
filler metal added. Which section governs?
A. Section 6, Qualification of Welders
B. Section 13, Automatic Welding Without Filler Metal Additions
C. Section 12, Mechanized Welding with Filler Metal Additions
D. Section 5, Qualification of Welding Procedures with Filler Metal Additions

**Q4.** A scenario asks where the essential variables governing a manual/semiautomatic
procedure qualification are located. Which subsection is correct?
A. Subsection 5.4 
B. Subsection 6.6
C. Subsection 9.6
D. Subsection 13.5

**Q5.** A welder has just completed a test and the results must be checked to confirm the
welder (not the procedure) is qualified. Which section governs this check?
A. Section 5, Qualification of Welding Procedures with Filler Metal Additions
B. Section 6, Qualification of Welders 
C. Section 10, Repair and Removal of Weld Defects
D. Section 4, Specifications

**Q6.** A scenario describes a welder qualifying to weld multiple diameter/thickness
combinations from a single test. Which subsection is the correct target?
A. Subsection 6.2, Single Qualification
B. Subsection 5.4, Essential Variables
C. Subsection 6.3, Multiple Qualification 
D. Subsection 9.7, Visual Acceptance Standards for Undercutting

**Q7.** Within Section 7, where does the preheat and PWHT subsection sit relative to the
other production joint topics?
A. First, before alignment
B. At the end of the section's subsection run 
C. It is not part of Section 7 at all
D. In the middle, directly after bevel

**Q8.** A scenario asks who holds the right to inspect a given production weld. Which
section is the correct target?
A. Section 9, Acceptance Standards for NDT
B. Section 6, Qualification of Welders
C. Section 11, Procedures for NDT
D. Section 8, Inspection and Testing of Production Welds

**Q9.** A candidate needs the accept/reject values applied to a completed production
weld's test results. Which section houses those values?
A. Section 8, Inspection and Testing of Production Welds
B. Section 11, Procedures for NDT
C. Section 9, Acceptance Standards for NDT 
D. Section 7, Design and Preparation of a Joint for Production Welding

**Q10.** A candidate needs the maximum allowed undercut dimensions for a completed weld.
Which subsection and supporting table are correct?
A. Subsection 9.4 and its magnetic particle table
B. Subsection 6.5 and its destructive-test table
C. Subsection 5.4 and its essential-variables table
D. Subsection 9.7 and its undercut dimensions table

**Q11.** A scenario supplies an ultrasonic scan reading on a production weld and asks for
an accept/reject call. Which subsection is correct?
A. Subsection 9.6, Ultrasonic Testing 
B. Subsection 11.4, Ultrasonic Test Methods
C. Subsection 9.3, Radiographic Testing
D. Subsection 6.6, Nondestructive Testing

**Q12.** A scenario describes a defect found in a production weld that must be
authorized, repaired, and re-tested. Which section is the correct target?
A. Section 9, Acceptance Standards for NDT
B. Section 7, Design and Preparation of a Joint for Production Welding
C. Section 5, Qualification of Welding Procedures with Filler Metal Additions
D. Section 10, Repair and Removal of Weld Defects

**Q13.** Within Section 10, where does the acceptance criteria specific to a repaired weld
live, relative to Section 9's original production-weld acceptance criteria?
A. In its own subsection inside Section 10, separate from Section 9 
B. Nowhere; repaired welds use Section 9 exclusively with no separate subsection
C. Inside Section 9 itself, as a sub-note
D. Inside Annex C

**Q14.** A scenario describes a mechanized welding process that still adds filler metal,
and asks which section governs its procedure qualification. Which section applies?
A. Section 5, Qualification of Welding Procedures with Filler Metal Additions
B. Section 13, Automatic Welding Without Filler Metal Additions
C. Section 12, Mechanized Welding with Filler Metal Additions 
D. Section 6, Qualification of Welders

**Q15.** A scenario describes a flash-butt welding process that joins metal without adding
filler, and asks which section governs its procedure qualification. Which section applies?
A. Section 13, Automatic Welding Without Filler Metal Additions 
B. Section 5, Qualification of Welding Procedures with Filler Metal Additions
C. Section 12, Mechanized Welding with Filler Metal Additions
D. Section 7, Design and Preparation of a Joint for Production Welding

**Q16.** Why is API 1104's page count relevant to a candidate deciding which Part C code
to study?
A. It has no relevance; every code takes the same time to search regardless of length
B. A shorter, more compact document is one real reason many candidates favor it for a
 timed, navigation-based exam 
C. Page count determines the passing score
D. Longer codes are always faster to search under a clock

**Q17.** A scenario describes a girth-weld imperfection being evaluated against
fracture-mechanics-based limits instead of standard workmanship limits, per an
engineering critical assessment. Which annex is the correct target?
A. Annex B, In-service Welding
B. Annex C, Requests for Interpretation
C. Section 9, Acceptance Standards for NDT, exclusively
D. Annex A, Alternative Acceptance Standards for Girth Welds

**Q18.** A scenario describes welding performed on a pipeline segment that remains in
service throughout the work, rather than new construction. Which annex is the correct
target?
A. Annex A, Alternative Acceptance Standards for Girth Welds
B. Annex B, In-service Welding 
C. Section 7, Design and Preparation of a Joint for Production Welding, exclusively
D. Annex C, Requests for Interpretation

**Q19.** What do all three of API 1104's lettered annexes share, in a recent edition, that
differs from how AWS D1.1 organizes its own annex set?
A. All three are labeled normative, with no informative annex in the set 
B. All three are labeled informative
C. None of the three carry any binding content
D. Each annex duplicates a numbered section exactly

**Q20.** A candidate needs to locate the test specimen extraction drawing for a procedure
qualification test butt weld, distinct from the guided-bend test jig drawing. What is the
correct approach?
A. Assume both drawings share one figure number without checking titles
B. Confirm the specific figure title matches "specimen locations" rather than "test jig,"
 even though both figures sit in the same general qualification-testing neighborhood
 
C. Use whichever figure number is lower
D. Skip the figure and rely on the subsection text alone

**Q21.** A welder's qualification test coupon result must be checked against the range the
welder is now qualified for. Which section governs this specific check?
A. Section 5, Qualification of Welding Procedures with Filler Metal Additions
B. Section 9, Acceptance Standards for NDT
C. Section 6, Qualification of Welders 
D. Section 11, Procedures for NDT

**Q22.** Why should you confirm every section, subsection, table, figure, and annex number in this chapter against your own copy of the code rather than treating it as fixed?
A. Because API never revises its numbering between editions
B. Because Part C never actually requires knowing section numbers
C. Because the numbers in this chapter are entirely invented for teaching purposes
D. Because section, subsection, table, figure, and annex numbers are real, code-sourced
 facts that can shift between editions and must be confirmed by the reader against their
 own current code copy before being relied on

### Answer key

**Q1: C** — Section 1 (Scope) defines API 1104's scope and applicability.
**Q2: A** — Section 2 (Normative References) is the dedicated references section.
**Q3: D** — Section 5 (Qualification of Welding Procedures with Filler Metal Additions) governs manual/semiautomatic procedure qualification by test.
**Q4: A** — Essential variables for manual/semiautomatic procedure qualification are at subsection 5.4.
**Q5: B** — Section 6 (Qualification of Welders) governs checking a completed welder qualification test.
**Q6: C** — Multiple qualification (a welder qualifying multiple combinations from one test) is at subsection 6.3.
**Q7: B** — Preheat and PWHT sits at the end of Section 7's subsection run.
**Q8: D** — Section 8 (Inspection and Testing of Production Welds) covers rights of inspection.
**Q9: C** — Section 9 (Acceptance Standards for NDT) houses the accept/reject values for production weld test results.
**Q10: D** — Undercut dimensions are governed by subsection 9.7 and its supporting maximum-undercut table.
**Q11: A** — Ultrasonic testing acceptance for a production weld is at subsection 9.6.
**Q12: D** — Section 10 (Repair and Removal of Weld Defects) governs authorization, repair, and re-testing of a defect.
**Q13: A** — Section 10 carries its own repair-specific acceptance criteria in a subsection separate from Section 9's original production-weld criteria.
**Q14: C** — Section 12 (Mechanized Welding with Filler Metal Additions) governs procedure qualification for mechanized welding that still adds filler metal.
**Q15: A** — Section 13 (Automatic Welding Without Filler Metal Additions) governs procedure qualification for a filler-free automatic process such as flash-butt welding.
**Q16: B** — A more compact document is one real, practical reason many candidates favor API 1104 for a timed, navigation-based Part C exam.
**Q17: D** — Annex A (Alternative Acceptance Standards for Girth Welds) is the fitness-for-service/engineering-critical-assessment branch.
**Q18: B** — Annex B (In-service Welding) governs welding performed on a pipeline or facility that remains in service.
**Q19: A** — In a recent edition, all three of API 1104's lettered annexes are labeled normative, unlike AWS D1.1's mixed normative/informative annex set.
**Q20: B** — Confirming the specific figure title, not just the general qualification-testing neighborhood, is the correct way to distinguish two nearby figures.
**Q21: C** — Section 6 (Qualification of Welders) governs checking a welder's qualification test result against the range it qualifies the welder for.
**Q22: D** — Section, subsection, table, figure, and annex numbers are real facts sourced from the code itself, subject to revision between editions, so this chapter tags each one for reader confirmation against their own current copy rather than presenting it as a fixed, unqualified number.
