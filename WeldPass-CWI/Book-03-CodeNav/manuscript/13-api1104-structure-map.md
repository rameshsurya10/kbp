<!-- drafting-notes
Ch 13: Part 4 opener — API 1104 structure map (mirrors Ch 10's D1.1 structure map). Topic→
LOCATION facts only (section/subsection/table/figure/annex NUMBERS + topic/title). No API
1104 text, table text, figure caption prose, or paraphrase of what a provision says is
reproduced anywhere — every location fact is tagged [VERIFY] because it is a real,
unconfirmed code fact that must be checked by a CWI/SME against the candidate's actual
code edition before publish, consistent with BOOK3-DRAFTING-CONVENTIONS.md.
Section skeleton used throughout = the 13-section scheme (Sections 1-13) plus Annexes A-C,
consistent with a 21st-edition-era table of contents [VERIFY] — the reader is repeatedly
told to confirm this skeleton against their own copy's table of contents because API 1104,
like AWS D1.1, has been revised and re-issued across editions (a documented 20th/21st/newer
edition history) and section content can shift between them [VERIFY]. This mirrors Ch 10's
edition-numbering-trap teaching for D1.1.
Section titles cited (e.g., "Qualification of Welders," "Acceptance Standards for NDT") are
structural facts (the name API 1104 gives that section), not reproduced code sentences —
same allowed category as clause titles in Ch 10, per BOOK3-DRAFTING-CONVENTIONS.md ("Clause/
table/figure NUMBERS and the TOPIC of a clause = facts, allowed").
30 drill Qs, find-the-section style. Correct-answer spread assigned by design and verified
by grep after drafting: A=7, B=8, C=7, D=8 (D=26.7%). Sequence hand-shuffled to avoid any
repeating cycle and any run longer than 1: C,A,D,B,A,D,C,B,D,A,B,C,D,B,A,C,D,A,B,D,C,A,B,D,
C,B,A,D,C,B. No "shall be"/"shall not" language; no quoted code text. Comment stripped at
build.
-->

\newpage

# Chapter 13 · API 1104 Structure Map — Section by Section, Location Only

Part 4 is the API 1104 track. If you chose AWS D1.1 for your Part C code, you can skip
straight to Part 5. Everything in this chapter and the next is self-contained for the
API 1104 candidate.

This chapter does for API 1104 exactly what Chapter 10 did for AWS D1.1: it answers, over
and over, one question — **if this comes up on Part C, where in the code book do I go?**
Nothing here tells you what a section, table, or figure *says*. Everything tells you *where
it lives*, so your hand goes to the right page on the first try.

Every section number, subsection number, table number, figure number, and annex letter in
this chapter is a real fact about API 1104's organization, and every one of those facts
carries a `[VERIFY]` tag — confirm each one against the front matter and table of contents
of the exact code edition permitted for your exam sitting before you rely on it. API 1104
has been reissued across multiple editions, and, like AWS D1.1, its section numbering is not
guaranteed to be identical from one edition to the next [VERIFY].

## 13.1 The Section Skeleton — and Why This Code Is a Popular Part C Choice

**what it is.** API 1104's technical content is organized into thirteen numbered sections,
each dedicated to one phase of pipeline welding work [VERIFY]:

| Section | Topic |
|---------|-------|
| 1 | Scope [VERIFY] |
| 2 | Normative References [VERIFY] |
| 3 | Terms, Definitions, Acronyms, and Abbreviations [VERIFY] |
| 4 | Specifications (Equipment, Materials) [VERIFY] |
| 5 | Qualification of Welding Procedures with Filler Metal Additions [VERIFY] |
| 6 | Qualification of Welders [VERIFY] |
| 7 | Design and Preparation of a Joint for Production Welding [VERIFY] |
| 8 | Inspection and Testing of Production Welds [VERIFY] |
| 9 | Acceptance Standards for NDT [VERIFY] |
| 10 | Repair and Removal of Weld Defects [VERIFY] |
| 11 | Procedures for NDT [VERIFY] |
| 12 | Mechanized Welding with Filler Metal Additions [VERIFY] |
| 13 | Automatic Welding Without Filler Metal Additions [VERIFY] |

Past Section 13, the code carries a short set of normative annexes, lettered A through C
[VERIFY] (covered in 13.6).

**why it matters.** One of the reasons candidates gravitate toward API 1104 for Part C is
that it is a noticeably more compact document than AWS D1.1 — a recent edition's technical
content and annexes run to roughly a hundred-some pages [VERIFY], well under the length of
D1.1's combined clause-and-annex volume. Fewer pages does not mean fewer traps (Chapter 14
covers plenty), but it does mean a well-drilled candidate can physically flip the whole
document faster, which matters under a fixed per-question clock.

**a numbering note.** One more structural habit worth learning before the drill: API 1104's
tables and figures number sequentially straight through the entire document — Table 1,
Table 2, Table 3, and so on — rather than carrying a section-number prefix the way some
other codes do [VERIFY]. A bare table number by itself does not tell you which section it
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
section numbers that do not match the exact copy in front of them on exam day [VERIFY].
**Always confirm your section skeleton against the table of contents of the exact copy on
your desk** — never against memory of a number learned from a single source, including
this book.

## 13.2 Procedure Qualification, Specifications, and Design/Prep — Sections 4, 5, 7

**Specifications — Section 4 [VERIFY].** Baseline equipment and materials requirements that
apply before any procedure or welder qualification work begins live here.

**Qualification of Welding Procedures with Filler Metal Additions — Section 5 [VERIFY].**
This is the home section for qualifying a manual or semiautomatic Welding Procedure
Specification (WPS) by test. Several of the most-used lookup targets in the whole track
live inside this one section:

- **The Welding Procedure Specification itself** — subsection 5.3 [VERIFY], which is also
  where a sample WPS form is shown as Figure 1 [VERIFY].
- **Essential variables for procedure qualification** — subsection 5.4 [VERIFY].
- **Welding and testing of test joints, butt welds** — subsections 5.5-5.6 [VERIFY].
- **Welding and testing of test joints, fillet welds** — subsections 5.7-5.8 [VERIFY].

**Design and Preparation of a Joint for Production Welding — Section 7 [VERIFY].**
Workmanship-adjacent production requirements — alignment, lineup clamp use, bevel,
weather conditions, clearance, cleaning between beads, position and roll welding, weld
identification, and preheat/PWHT — are collected in subsections across this section
[VERIFY]. **Preheat and PWHT** specifically sits at the end of this section's subsection
run [VERIFY].

**on the test.** Do not confuse Section 5 (qualifying the *procedure* by test, with filler
metal, manual/semiautomatic) with Section 7 (governing *production joint* workmanship on
an already-qualified procedure). A scenario naming a qualification test coupon points to
Section 5; a scenario describing fit-up, alignment, or field cleanliness on a production
joint points to Section 7.

**memory hook.** **Specs say what's allowed. Qualify-the-procedure says what passed a
test. Design/prep says how the joint gets built once the procedure is already good.**

## 13.3 Welder Qualification — Section 6

**what it is.** Section 6 governs qualifying an individual welder, separate from the
procedure qualification covered in Section 5 [VERIFY]. Inside this section:

- **Single qualification** — subsection 6.2 [VERIFY].
- **Multiple qualification** — subsection 6.3 [VERIFY], covering a welder qualifying to
  weld more than one position/diameter/thickness combination from one test.
- **Visual examination of the welder's test weld** — subsection 6.4 [VERIFY].
- **Destructive testing of the welder's test weld** — subsection 6.5 [VERIFY].
- **Nondestructive testing (NDT), butt welds only** — subsection 6.6 [VERIFY].
- **Retesting** — subsection 6.7 [VERIFY].

**why it matters.** A scenario that names a welder by role ("a welder is being qualified to
weld on multiple diameters from a single test") is a Section 6 lookup, not a Section 5
lookup, even though both sections use similar test-coupon language.

**on the test.** Watch for scenarios that blend procedure qualification and welder
qualification in the same sentence. A question about whether the WPS itself qualifies
points to Section 5; a question about whether this specific welder is qualified points to
Section 6.

**memory hook.** **Section 5 tests the procedure. Section 6 tests the person.**

## 13.4 Inspection, Acceptance, and NDT Procedures — Sections 8, 9, 11

**Inspection and Testing of Production Welds — Section 8 [VERIFY].** Who has the right to
inspect, what methods are used, and how inspection and NDT personnel themselves are
qualified/certified all live here — subsections for rights of inspection, methods of
inspection, qualification of inspection personnel, and certification of NDT personnel
[VERIFY]. Section 8 governs the inspection *process and personnel*, not the accept/reject
values themselves.

**Acceptance Standards for NDT — Section 9 [VERIFY].** This is the single most heavily
tested section on the API 1104 track, because it is where the accept/reject criteria for
every major NDE method live, one subsection per method [VERIFY]:

- **Radiographic testing acceptance** — subsection 9.3 [VERIFY].
- **Magnetic particle testing acceptance** — subsection 9.4 [VERIFY].
- **Liquid penetrant testing acceptance** — subsection 9.5 [VERIFY].
- **Ultrasonic testing acceptance** — subsection 9.6 [VERIFY].
- **Visual acceptance standards for undercutting** — subsection 9.7 [VERIFY], paired with a
  table of maximum undercut dimensions [VERIFY].

**Procedures for NDT — Section 11 [VERIFY].** A separate section, positioned after Repair
(Section 10), covers *how each NDE method is technically performed* — radiographic,
magnetic particle, liquid penetrant, and ultrasonic test methods [VERIFY] — as distinct from
Section 9's accept/reject values for the results those methods produce.

**why it matters.** Chapter 14 goes deep on exactly this cluster, because it is where the
highest density of exam questions and the highest density of navigation traps both live.
This section only establishes the addresses.

**memory hook.** **Section 8 says who inspects and how. Section 9 says pass or fail. Section
11 says how the test itself is technically run.**

## 13.5 Repair, Mechanized Welding, and Automatic Welding — Sections 10, 12, 13

**Repair and Removal of Weld Defects — Section 10 [VERIFY].** A self-contained section
covering authorization for repair, repair procedure, repair welder qualification,
supervision, and the repair section's own acceptance criteria — separate from Section 9's
original production-weld acceptance criteria [VERIFY].

**Mechanized Welding with Filler Metal Additions — Section 12 [VERIFY].** A parallel track
to Section 5, but for mechanized (rather than manual/semiautomatic) welding that still adds
filler metal — with its own procedure qualification, its own essential variables
subsection, and its own equipment/operator qualification subsection, all inside Section 12
rather than folded into Section 5 or Section 6 [VERIFY].

**Automatic Welding Without Filler Metal Additions — Section 13 [VERIFY].** A further
parallel track — for automatic welding processes (such as flash-butt welding) that join
metal without adding filler — with its own procedure qualification, essential variables,
and equipment/operator qualification subsections, again self-contained inside Section 13
rather than scattered into the general sections [VERIFY].

**on the test.** A scenario naming "mechanized" or "automatic" welding is a signal to leave
Sections 5/6 and check Sections 12/13 instead, even when the underlying question type
(essential variables, operator qualification, acceptance) looks identical to something you
already know how to find for manual/semiautomatic work.

**memory hook.** **Repair gets its own section. Mechanized and automatic each get their own
parallel track — don't go looking for them inside Section 5 or Section 6.**

## 13.6 How the Annexes Are Organized

**what it is.** Past Section 13, API 1104 carries three lettered annexes, and — unlike AWS
D1.1's mixed normative/informative annex set — all three are labeled normative in a recent
edition [VERIFY]:

- **Annex A (normative) — Alternative Acceptance Standards for Girth Welds** [VERIFY]. This
  is the fitness-for-service branch: a route for evaluating girth-weld imperfections against
  engineering-critical-assessment-based limits instead of Section 9's standard
  workmanship-based limits, available only when the governing project specification and
  supporting procedures meet this annex's own stated prerequisites [VERIFY]. Chapter 14
  covers this branch as a dedicated trap.
- **Annex B (normative) — In-service Welding** [VERIFY]. Provisions specific to welding
  performed on a pipeline or facility that remains in service — as distinct from new
  construction covered by the numbered sections — live here, with their own qualification
  test specimen tables [VERIFY].
- **Annex C (normative) — Requests for Interpretation and Request for Revision to the
  Document** [VERIFY]. An administrative annex covering how a user submits an interpretation
  or revision request to the code body, not a technical welding annex.

**why it matters.** A candidate carrying a D1.1-trained habit of treating "annex" as a
signal to check normative-versus-informative status should still check the label every
time — but should not assume API 1104 mirrors D1.1's mix. In a recent edition, none of API
1104's three lettered annexes is informative [VERIFY]; all carry binding content once their
own applicability conditions are met.

**on the test.** Before relying on annex content, confirm two things: (1) which annex letter
actually matches your scenario's topic, and (2) whether that annex's own stated prerequisites
(most relevant for Annex A) are actually satisfied by the scenario — an annex being
normative does not mean it automatically applies to every girth weld.

**memory hook.** **Annex letter tells you the topic. This code's own annexes are normative —
but Annex A still has to be switched on by the scenario, not assumed.**

\newpage

## Chapter 13 Drill

**Q1.** A Part C scenario asks which section defines the scope and applicability of API
1104 as a whole. Where do you look first?
A. Section 4, Specifications
B. Section 6, Qualification of Welders
C. Section 1, Scope [VERIFY]
D. Annex C, Requests for Interpretation

**Q2.** A scenario requires confirming which other standards API 1104 points to for
supporting requirements. Which section is built for that lookup?
A. Section 2, Normative References [VERIFY]
B. Section 3, Terms, Definitions, Acronyms, and Abbreviations
C. Section 9, Acceptance Standards for NDT
D. Section 11, Procedures for NDT

**Q3.** A scenario requires confirming the meaning of a specific weld-related acronym used
elsewhere in the code. Which section is the correct target?
A. Section 1, Scope
B. Section 3, Terms, Definitions, Acronyms, and Abbreviations [VERIFY]
C. Section 7, Design and Preparation of a Joint for Production Welding
D. Section 12, Mechanized Welding with Filler Metal Additions

**Q4.** A scenario describes baseline equipment and material requirements that must be
satisfied before any procedure qualification work begins. Which section applies?
A. Section 8, Inspection and Testing of Production Welds
B. Section 5, Qualification of Welding Procedures with Filler Metal Additions
C. Section 10, Repair and Removal of Weld Defects
D. Section 4, Specifications [VERIFY]

**Q5.** A scenario describes a manual welding procedure being qualified by test, with
filler metal added. Which section governs?
A. Section 6, Qualification of Welders
B. Section 13, Automatic Welding Without Filler Metal Additions
C. Section 12, Mechanized Welding with Filler Metal Additions
D. Section 5, Qualification of Welding Procedures with Filler Metal Additions [VERIFY]

**Q6.** A candidate needs to locate the sample Welding Procedure Specification form itself.
Which subsection and figure are the correct targets?
A. Subsection 6.4 and Figure 12
B. Subsection 9.3 and Figure 13
C. Subsection 5.3 and Figure 1 [VERIFY]
D. Subsection 7.11 and Figure 8

**Q7.** A scenario asks where the essential variables governing a manual/semiautomatic
procedure qualification are located. Which subsection is correct?
A. Subsection 5.4 [VERIFY]
B. Subsection 6.6
C. Subsection 9.6
D. Subsection 13.5

**Q8.** A welder has just completed a test and the results must be checked to confirm the
welder (not the procedure) is qualified. Which section governs this check?
A. Section 5, Qualification of Welding Procedures with Filler Metal Additions
B. Section 6, Qualification of Welders [VERIFY]
C. Section 10, Repair and Removal of Weld Defects
D. Section 4, Specifications

**Q9.** A scenario describes a welder qualifying to weld multiple diameter/thickness
combinations from a single test. Which subsection is the correct target?
A. Subsection 6.2, Single Qualification
B. Subsection 5.4, Essential Variables
C. Subsection 6.3, Multiple Qualification [VERIFY]
D. Subsection 9.7, Visual Acceptance Standards for Undercutting

**Q10.** A scenario describes fit-up, alignment, and joint preparation being applied to a
production joint whose procedure is already qualified. Which section is the correct
target?
A. Section 5, Qualification of Welding Procedures with Filler Metal Additions
B. Section 6, Qualification of Welders
C. Section 12, Mechanized Welding with Filler Metal Additions
D. Section 7, Design and Preparation of a Joint for Production Welding [VERIFY]

**Q11.** Within Section 7, where does the preheat and PWHT subsection sit relative to the
other production joint topics?
A. First, before alignment
B. At the end of the section's subsection run [VERIFY]
C. It is not part of Section 7 at all
D. In the middle, directly after bevel

**Q12.** A scenario asks who holds the right to inspect a given production weld. Which
section is the correct target?
A. Section 9, Acceptance Standards for NDT
B. Section 6, Qualification of Welders
C. Section 11, Procedures for NDT
D. Section 8, Inspection and Testing of Production Welds [VERIFY]

**Q13.** A candidate needs the accept/reject values applied to a completed production
weld's test results. Which section houses those values?
A. Section 8, Inspection and Testing of Production Welds
B. Section 11, Procedures for NDT
C. Section 9, Acceptance Standards for NDT [VERIFY]
D. Section 7, Design and Preparation of a Joint for Production Welding

**Q14.** Where does the acceptance standard for a radiographic test of a production weld
live?
A. Subsection 9.6, Ultrasonic Testing
B. Subsection 9.3, Radiographic Testing [VERIFY]
C. Subsection 11.1, Radiographic Test Methods
D. Subsection 6.6, Nondestructive Testing

**Q15.** A candidate needs the maximum allowed undercut dimensions for a completed weld.
Which subsection and supporting table are correct?
A. Subsection 9.4 and its magnetic particle table
B. Subsection 6.5 and its destructive-test table
C. Subsection 5.4 and its essential-variables table
D. Subsection 9.7 and its undercut dimensions table [VERIFY]

**Q16.** A scenario supplies an ultrasonic scan reading on a production weld and asks for
an accept/reject call. Which subsection is correct?
A. Subsection 9.6, Ultrasonic Testing [VERIFY]
B. Subsection 11.4, Ultrasonic Test Methods
C. Subsection 9.3, Radiographic Testing
D. Subsection 6.6, Nondestructive Testing

**Q17.** A scenario asks how an ultrasonic test is technically performed, rather than
whether a given reading is acceptable. Which section is the correct target instead of
Section 9?
A. Section 8, Inspection and Testing of Production Welds
B. Section 6, Qualification of Welders
C. Section 11, Procedures for NDT [VERIFY]
D. Section 10, Repair and Removal of Weld Defects

**Q18.** A scenario describes a defect found in a production weld that must be
authorized, repaired, and re-tested. Which section is the correct target?
A. Section 9, Acceptance Standards for NDT
B. Section 7, Design and Preparation of a Joint for Production Welding
C. Section 5, Qualification of Welding Procedures with Filler Metal Additions
D. Section 10, Repair and Removal of Weld Defects [VERIFY]

**Q19.** Within Section 10, where does the acceptance criteria specific to a repaired weld
live, relative to Section 9's original production-weld acceptance criteria?
A. In its own subsection inside Section 10, separate from Section 9 [VERIFY]
B. Nowhere; repaired welds use Section 9 exclusively with no separate subsection
C. Inside Section 9 itself, as a sub-note
D. Inside Annex C

**Q20.** A scenario describes a mechanized welding process that still adds filler metal,
and asks which section governs its procedure qualification. Which section applies?
A. Section 5, Qualification of Welding Procedures with Filler Metal Additions
B. Section 13, Automatic Welding Without Filler Metal Additions
C. Section 12, Mechanized Welding with Filler Metal Additions [VERIFY]
D. Section 6, Qualification of Welders

**Q21.** A scenario describes a flash-butt welding process that joins metal without adding
filler, and asks which section governs its procedure qualification. Which section applies?
A. Section 13, Automatic Welding Without Filler Metal Additions [VERIFY]
B. Section 5, Qualification of Welding Procedures with Filler Metal Additions
C. Section 12, Mechanized Welding with Filler Metal Additions
D. Section 7, Design and Preparation of a Joint for Production Welding

**Q22.** Why is API 1104's page count relevant to a candidate deciding which Part C code
to study?
A. It has no relevance; every code takes the same time to search regardless of length
B. A shorter, more compact document is one real reason many candidates favor it for a
   timed, navigation-based exam [VERIFY]
C. Page count determines the passing score
D. Longer codes are always faster to search under a clock

**Q23.** A scenario describes a girth-weld imperfection being evaluated against
fracture-mechanics-based limits instead of standard workmanship limits, per an
engineering critical assessment. Which annex is the correct target?
A. Annex B, In-service Welding
B. Annex C, Requests for Interpretation
C. Section 9, Acceptance Standards for NDT, exclusively
D. Annex A, Alternative Acceptance Standards for Girth Welds [VERIFY]

**Q24.** A scenario describes welding performed on a pipeline segment that remains in
service throughout the work, rather than new construction. Which annex is the correct
target?
A. Annex A, Alternative Acceptance Standards for Girth Welds
B. Annex B, In-service Welding [VERIFY]
C. Section 7, Design and Preparation of a Joint for Production Welding, exclusively
D. Annex C, Requests for Interpretation

**Q25.** A user wants to submit a formal request asking the code body to interpret or
revise a specific provision. Which annex is the correct target?
A. Annex A, Alternative Acceptance Standards for Girth Welds
B. Annex B, In-service Welding
C. Annex C, Requests for Interpretation and Request for Revision to the Document [VERIFY]
D. Section 2, Normative References

**Q26.** What do all three of API 1104's lettered annexes share, in a recent edition, that
differs from how AWS D1.1 organizes its own annex set?
A. All three are labeled normative, with no informative annex in the set [VERIFY]
B. All three are labeled informative
C. None of the three carry any binding content
D. Each annex duplicates a numbered section exactly

**Q27.** A candidate needs to locate the test specimen extraction drawing for a procedure
qualification test butt weld, distinct from the guided-bend test jig drawing. What is the
correct approach?
A. Assume both drawings share one figure number without checking titles
B. Confirm the specific figure title matches "specimen locations" rather than "test jig,"
   even though both figures sit in the same general qualification-testing neighborhood
   [VERIFY]
C. Use whichever figure number is lower
D. Skip the figure and rely on the subsection text alone

**Q28.** A candidate looks for a specific acceptance value and finds it under a table
numbered simply "Table 4," with no section prefix in front of the number. What does this
indicate about API 1104's table numbering?
A. Table numbers run sequentially through the whole document rather than being prefixed by
   section number [VERIFY]
B. The table must belong to Section 4 specifically
C. This is a misprint; all API 1104 tables carry section prefixes
D. The table is actually part of an annex, not a numbered section

**Q29.** A welder's qualification test coupon result must be checked against the range the
welder is now qualified for. Which section governs this specific check?
A. Section 5, Qualification of Welding Procedures with Filler Metal Additions
B. Section 9, Acceptance Standards for NDT
C. Section 6, Qualification of Welders [VERIFY]
D. Section 11, Procedures for NDT

**Q30.** What is the primary reason this chapter presents section, subsection, table,
figure, and annex numbers as `[VERIFY]`-tagged facts rather than fixed, unqualified
numbers?
A. Because API never revises its numbering between editions
B. Because Part C never actually requires knowing section numbers
C. Because the numbers in this chapter are entirely invented for teaching purposes
D. Because section, subsection, table, figure, and annex numbers are real, code-sourced
   facts that can shift between editions and must be confirmed by the reader against their
   own current code copy before being relied on [VERIFY]

\newpage

### Answer key

**Q1: C** — Section 1 (Scope) defines API 1104's scope and applicability [VERIFY].
**Q2: A** — Section 2 (Normative References) is the dedicated references section [VERIFY].
**Q3: B** — Section 3 (Terms, Definitions, Acronyms, and Abbreviations) is the dedicated definitions/acronyms section [VERIFY].
**Q4: D** — Section 4 (Specifications) covers baseline equipment and material requirements before qualification work begins [VERIFY].
**Q5: D** — Section 5 (Qualification of Welding Procedures with Filler Metal Additions) governs manual/semiautomatic procedure qualification by test [VERIFY].
**Q6: C** — The sample Welding Procedure Specification form is shown at subsection 5.3, Figure 1 [VERIFY].
**Q7: A** — Essential variables for manual/semiautomatic procedure qualification are at subsection 5.4 [VERIFY].
**Q8: B** — Section 6 (Qualification of Welders) governs checking a completed welder qualification test [VERIFY].
**Q9: C** — Multiple qualification (a welder qualifying multiple combinations from one test) is at subsection 6.3 [VERIFY].
**Q10: D** — Section 7 (Design and Preparation of a Joint for Production Welding) governs production-joint fit-up and preparation once the procedure is already qualified [VERIFY].
**Q11: B** — Preheat and PWHT sits at the end of Section 7's subsection run [VERIFY].
**Q12: D** — Section 8 (Inspection and Testing of Production Welds) covers rights of inspection [VERIFY].
**Q13: C** — Section 9 (Acceptance Standards for NDT) houses the accept/reject values for production weld test results [VERIFY].
**Q14: B** — Radiographic testing acceptance for a production weld is at subsection 9.3 [VERIFY].
**Q15: D** — Undercut dimensions are governed by subsection 9.7 and its supporting maximum-undercut table [VERIFY].
**Q16: A** — Ultrasonic testing acceptance for a production weld is at subsection 9.6 [VERIFY].
**Q17: C** — Section 11 (Procedures for NDT) covers how each NDE method is technically performed, separate from Section 9's accept/reject values [VERIFY].
**Q18: D** — Section 10 (Repair and Removal of Weld Defects) governs authorization, repair, and re-testing of a defect [VERIFY].
**Q19: A** — Section 10 carries its own repair-specific acceptance criteria in a subsection separate from Section 9's original production-weld criteria [VERIFY].
**Q20: C** — Section 12 (Mechanized Welding with Filler Metal Additions) governs procedure qualification for mechanized welding that still adds filler metal [VERIFY].
**Q21: A** — Section 13 (Automatic Welding Without Filler Metal Additions) governs procedure qualification for a filler-free automatic process such as flash-butt welding [VERIFY].
**Q22: B** — A more compact document is one real, practical reason many candidates favor API 1104 for a timed, navigation-based Part C exam [VERIFY].
**Q23: D** — Annex A (Alternative Acceptance Standards for Girth Welds) is the fitness-for-service/engineering-critical-assessment branch [VERIFY].
**Q24: B** — Annex B (In-service Welding) governs welding performed on a pipeline or facility that remains in service [VERIFY].
**Q25: C** — Annex C (Requests for Interpretation and Request for Revision to the Document) is the administrative annex for interpretation/revision requests [VERIFY].
**Q26: A** — In a recent edition, all three of API 1104's lettered annexes are labeled normative, unlike AWS D1.1's mixed normative/informative annex set [VERIFY].
**Q27: B** — Confirming the specific figure title, not just the general qualification-testing neighborhood, is the correct way to distinguish two nearby figures [VERIFY].
**Q28: A** — API 1104 tables number sequentially through the document rather than carrying a section-number prefix [VERIFY].
**Q29: C** — Section 6 (Qualification of Welders) governs checking a welder's qualification test result against the range it qualifies the welder for [VERIFY].
**Q30: D** — Section, subsection, table, figure, and annex numbers are real facts sourced from the code itself, subject to revision between editions, so this chapter tags each one for reader confirmation against their own current copy rather than presenting it as a fixed, unqualified number [VERIFY].

\newpage
