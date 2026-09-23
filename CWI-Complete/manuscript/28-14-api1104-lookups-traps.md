\newpage



\newpage

# Chapter 28 · API 1104 — Lookups and Traps

Chapter 27 gave you the map. This chapter gives you the routes you will actually run, over
and over, on exam day — the small handful of lookups that account for a disproportionate
share of every API 1104 Part C exam — plus the specific ways candidates lose points on
those exact lookups even when they land on the right general section.

As in every chapter in this track: nothing here states what a section, table, or figure
*says*. Every entry states where it *lives* and how to *get there fast*, and every real location fact should be confirmed against your own current code copy.

## 28.1 The High-Frequency Lookup List

**what it is.** A short list of navigation targets an API 1104 candidate hits again and
again, both on Part C and on the job. Knowing these targets cold — location and path, not
value — removes the single biggest source of wasted clock time on the exam.

| # | Navigation target | Location | Path |
|---|---|---|---|
| 1 | Radiographic (RT) acceptance | Subsection 9.3 | Section 9 → acceptance-standards subsections → RT |
| 2 | Magnetic particle (MT) acceptance | Subsection 9.4 | Section 9 → acceptance-standards subsections → MT |
| 3 | Liquid penetrant (PT) acceptance | Subsection 9.5 | Section 9 → acceptance-standards subsections → PT |
| 4 | Ultrasonic (UT) acceptance | Subsection 9.6 | Section 9 → acceptance-standards subsections → UT |
| 5 | Visual acceptance — undercutting | Subsection 9.7 + undercut dimensions table, Table 4 | Section 9 → acceptance-standards subsections → visual/undercut |
| 6 | Essential variables, manual/semiautomatic procedure | Subsection 5.4 | Section 5 → procedure qualification → essential variables |
| 7 | Essential variables, mechanized procedure | Subsection 12.5 | Section 12 → procedure qualification → essential variables |
| 8 | Essential variables, automatic procedure (no filler) | Subsection 13.5 | Section 13 → procedure qualification → essential variables |
| 9 | Welder qualification range/records | Section 6 | Section 6 → single/multiple qualification |
| 10 | Repair procedure qualification specimen counts | Table 5 | Section 10 → repair procedure qualification → specimen table |
| 11 | Repair weld maximum hardness values | Table 6 | Section 10 → repair procedure qualification → hardness table |
| 12 | Filler metal / base metal compatibility groups | Table 1, Filler Metal Groups | Flat, sequential table numbering — confirm by table title, not by guessing a section from the number |
| 13 | Test specimen counts, automatic/flash welding qualification | Table 10, Type and Number of Test Specimens (Flash Weld Only) | Section 13 → procedure qualification → specimen table |

**why it matters.** These thirteen targets alone cover the pass/fail decision across every
major NDE method (items 1-5), the process-setup decision across every welding process type
(items 6-8), the person-qualification decision (item 9), the repair-specific decisions
(items 10-11), and two more material/specimen table lookups worth knowing cold (items
12-13). A candidate who can reach every one of these inside ten seconds has already won
back several minutes of clock time before the exam's harder scenarios even start.

**on the test.** Expect a scenario to describe a situation, not name the subsection. A
radiograph showing an indication that may or may not be acceptable is item 1. An amperage
range question for a mechanized procedure is item 7. Recognizing which target a scenario is
pointing at, before you open the book, is the actual skill.

**memory hook.** **RT, MT, PT, UT, undercut — then variables by process — then the
welder, then repair's own specimen and hardness tables.**

**also worth knowing before the drill.** A few more location facts round out this list:

- API 1104 keeps separate reference tables for ASTM-based and ISO-based wire-type image
 quality indicators (IQI), so a radiographic setup must be matched to whichever wire-type
 standard the scenario specifies before either table is read.
- The sample Welding Procedure Specification form shown at subsection 5.3, Figure 1 (see
 Chapter 27) illustrates a usable layout only — the binding content requirements for a WPS
 live in Section 5's own subsection text, not in the sample form itself.
- Section 5's procedure-qualification testing subsections carry more than one figure,
 including a guided-bend test jig drawing and a separate test-specimen-location drawing, so
 confirming the exact figure title — not just its general neighborhood — is required before
 relying on either one.

## 28.2 Trap: Wrong Section (Accept/Reject vs. How-To vs. Who-Can-Inspect)

**what it is.** Three sections sit close together in subject matter — Section 8
(inspection process and personnel), Section 9 (accept/reject values), and Section 11
(how an NDE method is technically performed) — and a candidate who lands in the right
general neighborhood can still open the wrong one of the three.

**why it matters.** All three produce real, correctly-worded content about NDT. Nothing
about the process signals an error — the candidate just answers a question about
inspection rights when the scenario asked about an accept/reject value, or vice versa.

**on the test.** Three classic wrong-section pairs on the API 1104 track:

- **Section 9 (accept/reject values) swapped for Section 11 (how the test method is run)**
 — a scenario about how a radiograph is technically produced is a Section 11 lookup; a
 scenario about whether a radiograph's indication is acceptable is a Section 9 lookup
.
- **Section 8 (who may inspect, and how inspection personnel are qualified) swapped for
 Section 9 (whether a specific result passes)** — a scenario asking who holds the right to
 reject a weld is Section 8; a scenario asking whether a specific indication is within
 limits is Section 9.
- **Section 6 (qualifying the welder) swapped for Section 12's own equipment/operator
 qualification subsection** when the scenario actually names a mechanized process — covered
 further in 14.5.

**memory hook.** **Section 8 is who and how-qualified. Section 9 is pass or fail. Section 11
is the technical how-to. Don't let "NDT" alone send you to the wrong one of the three.**

## 28.3 Trap: Terminology and Numbering That Differ from AWS D1.1

**what it is.** A candidate who cross-trained on both Part C codes can carry a D1.1 mental
model into an API 1104 exam and misapply it. Two specific differences matter most:

- API 1104's numbered top-level divisions are called **Sections**, while AWS D1.1's are
 called **Clauses**. This is a labeling difference, not just a synonym — a
 candidate reading Section 9 on an API 1104 tab and expecting the content of D1.1's Clause
 9 (Stud Welding, in the D1.1 numbering this book uses) will be looking at an
 entirely unrelated topic.
- API 1104's tables and figures are numbered **sequentially through the whole document**
 (Table 1, Table 2 ... Table 10, then Annex-prefixed A.1, A.2 ...), rather than
 **section-prefixed** the way AWS D1.1 numbers its own tables (Table 5.8, Table 8.1)
. A candidate expecting every API 1104 table number to start with its section
 number, out of D1.1 habit, will misjudge which section a bare "Table 4" or "Table 6"
 belongs to without checking the surrounding text.

**why it matters.** Both differences are invisible until the candidate is actually holding
the book. A tab system built for one code's numbering convention, applied without
adjustment to the other code, can send a rushed candidate to the wrong neighborhood
entirely.

**on the test.** Before trusting a number from memory or a tab, confirm which code you are
actually holding and which numbering convention that specific copy uses.

**memory hook.** **API counts by Section, not Clause. API's tables run straight through the
book — the number alone won't tell you the section.**

## 28.4 Trap: The Alternative Acceptance Standards Branch (Annex A)

**what it is.** API 1104 has a real, well-established branch that AWS D1.1's Part C track
does not: an alternative to the standard workmanship-based acceptance criteria in Section
9, found in Annex A, based on an engineering critical assessment (ECA) using
fracture-mechanics data such as CTOD test results. This is the code's
fitness-for-service route — larger imperfections can be judged acceptable than Section 9's
standard limits would allow, provided the annex's own prerequisites are actually satisfied
.

**why it matters.** Two opposite mistakes are both common:

- **Defaulting to Section 9 when the scenario has already established an ECA basis** — a
 scenario that mentions fracture-mechanics data, CTOD results, or an engineering critical
 assessment performed for the project is signaling Annex A, not the standard Section 9
 criteria.
- **Assuming Annex A applies automatically to any girth weld** — Annex A only applies when
 the governing project specification and the qualified procedures/inspection method meet
 the annex's own stated prerequisites; a scenario that does not establish those
 prerequisites should stay on Section 9's standard criteria.

**on the test.** Read for two signals before choosing a branch: (1) does the scenario name
an engineering critical assessment, fracture mechanics, or CTOD data at all, and (2) does
the scenario's project specification actually invoke the alternative route, rather than
merely mentioning that such a route theoretically exists.

**memory hook.** **Annex A is a real branch, not a default — it has to be switched on by the
scenario, not assumed for every girth weld.**

## 28.5 Trap: Process-Type Branch (Manual/Semiautomatic vs. Mechanized vs. Automatic)

**what it is.** Three separate, self-contained tracks exist for three different welding
process categories — Section 5 (manual/semiautomatic, with filler metal), Section 12
(mechanized, with filler metal), and Section 13 (automatic, without filler metal).
Each has its own procedure qualification, essential variables subsection, and
equipment/operator qualification approach. Applying one track's provisions to a scenario
that actually names a different process category is a real trap.

**why it matters.** The underlying question type (an essential-variable range, an
operator-qualification requirement) can look identical across all three tracks — the
process name in the scenario is what tells you which section to open.

**on the test.** A scenario naming "mechanized" welding routes to Section 12, including its
own equipment/operator qualification subsection, rather than to Section 6's general welder
qualification provisions. A scenario naming an automatic, filler-free process
(such as flash-butt welding) routes to Section 13. Neither substitutes for Section
5's manual/semiautomatic provisions, and Section 5's provisions do not substitute for
either of them.

**memory hook.** **Manual/semi is Section 5. Mechanized is Section 12. Automatic-without-filler
is Section 13 — match the process word in the scenario to its own section, every time.**

\newpage

## 28.6 Trap: Edition Numbering

**what it is.** API 1104 has been revised and reissued across multiple editions, and, like
AWS D1.1, its section and subsection numbers are not guaranteed to be identical from one
edition to the next. A candidate carrying a section number from an old prep sheet,
an old instructor's notes, or a borrowed codebook may be relying on a number that has since
shifted.

**why it matters.** Part C is scored on the copy of the code in front of you. A lookup
target that "feels right" from prior study, but was memorized from a different edition, can
send a confident candidate to the wrong section — a miss that nothing on the page will
flag, because the section the candidate lands on is a real, valid section, just not the one
the current scenario needs.

**on the test.** Before trusting any section number — yours or one printed in a question's
framing — confirm it against the edition on your desk by checking that section's title in
the table of contents, not just its number. Titles are far more stable across editions than
numbers.

**memory hook.** **Trust the title, not the number — API 1104 editions can move the number
but keep the name, exactly like D1.1.**

\newpage

## Chapter 28 Drill

**Q1.** A scenario describes a radiograph of a production girth weld and asks whether an
indication is acceptable. What is the fastest correct lookup path?
A. Section 11 → Radiographic Test Methods
B. Section 9 → acceptance-standards subsections → Radiographic Testing, subsection 9.3 
C. Section 8 → Rights of Inspection
D. Section 6 → Qualification of Welders

**Q2.** A scenario supplies a magnetic particle indication on a production weld and asks
for an accept/reject call. What is the fastest correct lookup path?
A. Section 9 → acceptance-standards subsections → Ultrasonic Testing
B. Section 11 → Magnetic Particle Test Method
C. Section 8 → Methods of Inspection
D. Section 9 → acceptance-standards subsections → Magnetic Particle Testing, subsection 9.4

**Q3.** A scenario asks for the maximum allowed undercut dimension on a completed weld.
What is the fastest correct lookup path?
A. Section 9 → acceptance-standards subsections → Radiographic Testing
B. Section 9 → acceptance-standards subsections → visual acceptance for undercutting, subsection 9.7 and its dimensions table 
C. Section 7 → Preheat and PWHT
D. Section 11 → Radiographic Test Methods

**Q4.** A scenario asks where the essential variables for a manual, filler-metal WPS
qualification are found. What is the fastest correct lookup path?
A. Section 5 → procedure qualification → essential variables, subsection 5.4 
B. Section 12 → essential variables, subsection 12.5
C. Section 6 → single qualification
D. Section 13 → essential variables

**Q5.** A scenario describes a mechanized welding procedure and asks for its essential
variables. What is the fastest correct lookup path?
A. Section 5 → essential variables, subsection 5.4
B. Section 6 → multiple qualification
C. Section 13 → essential variables, subsection 13.5
D. Section 12 → procedure qualification → essential variables, subsection 12.5

**Q6.** A scenario describes a welder qualifying to weld only one specific
position/diameter/thickness combination. Which subsection is the correct target?
A. Subsection 6.3, Multiple Qualification
B. Subsection 6.2, Single Qualification 
C. Subsection 5.4, Essential Variables
D. Subsection 12.6, Qualification of Welding Equipment and Operators

**Q7.** A scenario asks for the maximum hardness value permitted on a qualified repair
weld. What is the fastest correct lookup path?
A. Section 9 → acceptance standards
B. Section 6 → destructive testing
C. Section 5 → testing of welded joints
D. Section 10 → repair procedure qualification → hardness table

**Q8.** A scenario asks how a radiographic test should be technically performed
(technique, exposure, equipment), not whether a result is acceptable. Which section is the
correct target?
A. Section 9, Acceptance Standards for NDT
B. Section 8, Inspection and Testing of Production Welds
C. Section 11, Procedures for NDT 
D. Section 6, Qualification of Welders

**Q9.** A scenario asks who holds the authority to reject a completed production weld.
Which section is the correct target?
A. Section 8, Inspection and Testing of Production Welds 
B. Section 9, Acceptance Standards for NDT
C. Section 10, Repair and Removal of Weld Defects
D. Section 11, Procedures for NDT

**Q10.** A candidate reads "Section 9" on an API 1104 exam tab and expects it to cover the
same subject as "Clause 9" in the AWS D1.1 track covered earlier in this book. What is
wrong with this expectation?
A. Nothing; both codes number identical topics identically
B. API 1104 has no Section 9 at all
C. This expectation only fails for tubular structures
D. API 1104 uses "Sections," AWS D1.1 uses "Clauses," and the two numbering schemes cover unrelated topics at the same number — Section 9 here is Acceptance Standards for NDT, not Stud Welding

**Q11.** A candidate expects every API 1104 table number to begin with its governing
section number, the way AWS D1.1 numbers its own tables. What is the correct expectation
instead?
A. API 1104 numbers its tables sequentially through the whole document, not prefixed by section number, so a bare "Table 4" must be confirmed against surrounding text rather than assumed to belong to Section 4 
B. API 1104 and AWS D1.1 use identical table-numbering conventions
C. API 1104 has no numbered tables at all, only figures
D. API 1104 only numbers tables inside its annexes

**Q12.** A candidate assumes, out of AWS D1.1 habit, that at least one of API 1104's three
lettered annexes must be informative. What is the actual situation in a recent edition?
A. All three annexes are informative
B. Only Annex C is informative
C. All three lettered annexes are labeled normative, with no informative annex in the current set 
D. Annex status alternates by edition on a fixed schedule

**Q13.** A scenario states that an engineering critical assessment using CTOD
fracture-mechanics data has been performed for a girth weld, and that the project
specification invokes the alternative route. Which annex is the correct target?
A. Annex A, Alternative Acceptance Standards for Girth Welds 
B. Annex B, In-service Welding
C. Section 9, Acceptance Standards for NDT, exclusively
D. Annex C, Requests for Interpretation

**Q14.** A candidate assumes Annex A's alternative acceptance route applies automatically
to any girth weld, without checking whether the project specification and qualified
procedures actually meet the annex's own prerequisites. What is wrong with this
assumption?
A. Annex A cannot apply to girth welds under any circumstance
B. This assumption is correct; Annex A always overrides Section 9
C. Annex A only applies to repair welds, never to original production welds
D. Annex A applies only when its own stated prerequisites are actually satisfied — it is not a default that displaces Section 9 for every girth weld

**Q15.** A scenario names a mechanized welding process explicitly and asks which section
governs its procedure qualification. Which section should the candidate check instead of
Section 5?
A. Section 6, Qualification of Welders
B. Section 9, Acceptance Standards for NDT
C. Section 12, Mechanized Welding with Filler Metal Additions 
D. Section 13, Automatic Welding Without Filler Metal Additions

**Q16.** A scenario names an automatic, filler-free process such as flash-butt welding and
asks which section governs its procedure qualification. Which section applies?
A. Section 5, Qualification of Welding Procedures with Filler Metal Additions
B. Section 13, Automatic Welding Without Filler Metal Additions 
C. Section 12, Mechanized Welding with Filler Metal Additions
D. Section 6, Qualification of Welders

**Q17.** A scenario asks for the acceptance criteria applied specifically to a repaired
weld, as distinct from an original production weld's Section 9 criteria. Which location is
correct?
A. Section 9, Acceptance Standards for NDT, exclusively
B. Section 8, Inspection and Testing of Production Welds
C. Section 10's own acceptance criteria subsection, separate from Section 9's original production-weld criteria 
D. Annex A, Alternative Acceptance Standards for Girth Welds

**Q18.** A scenario describes welding performed on a pipeline segment that remains in
service throughout the work, rather than as new construction. Which location is correct,
and what should the candidate avoid assuming?
A. Section 7, Design and Preparation of a Joint for Production Welding, exclusively
B. Annex B, In-service Welding — the candidate should not assume Section 7's new-construction provisions cover this situation without checking Annex B 
C. Annex A, Alternative Acceptance Standards for Girth Welds
D. Section 10, Repair and Removal of Weld Defects, exclusively

**Q19.** A candidate studying from an older prep sheet expects "Acceptance Standards for
NDT" at a different section number than their current code copy shows. What is the most
likely explanation and the correct response?
A. The prep sheet reflects an earlier edition's numbering, and the candidate should confirm the section title against the current copy's own table of contents rather than trust the prep sheet's number 
B. The topic was removed from the code entirely
C. Both numbers are correct simultaneously and either may be used
D. The candidate misread the table of contents; no edition difference is possible

**Q20.** A candidate needs the maximum undercut dimension for a completed weld and instead
reads a value from the filler metal groups table. What error occurred?
A. A process-type branch error
B. An edition-numbering error
C. A wrong-table trap — the filler metal groups table (Table 1) was read instead of the undercut dimensions table (paired with subsection 9.7) because both are short reference tables 
D. A normative/informative annex mismatch

**Q21.** A candidate needs to confirm a base metal and filler metal are compatible before
relying on any procedure qualification result. Which table is the correct reference?
A. Table 1, Filler Metal Groups 
B. Table 4, Maximum Dimensions of Undercutting
C. Table 6, Repair Weld Maximum Hardness Values
D. Table 10, Type and Number of Test Specimens (Flash Weld Only)

**Q22.** A candidate treats the sample Welding Procedure Specification form shown as a
figure as if it were itself the binding requirement text for what a WPS must contain. What
is wrong with this?
A. Nothing; the sample form is binding in its own right
B. The figure is not part of API 1104 at all
C. The sample form only applies to mechanized welding
D. The sample form illustrates a usable layout, but the binding content requirements for a WPS live in the subsection text itself, not in the sample form alone

**Q23.** A candidate is looking for the guided-bend test jig drawing but instead opens the
test-specimen-location drawing for a procedure qualification test butt weld, because both
sit in the same general qualification-testing neighborhood. What is the correct recovery?
A. Keep using the specimen-location drawing; it is close enough
B. Assume both drawings are interchangeable for any bend-test question
C. Re-enter the qualification-testing figures and confirm the exact figure title matches "guided-bend test jig" before relying on it, rather than the first similarly-located figure found 
D. Switch to Section 9's acceptance tables instead

**Q24.** A candidate realizes mid-scenario that an ECA basis and an alternative-route
project specification were both stated, but the candidate had already started applying
Section 9's standard criteria. What is the correct recovery step?
A. Continue with the Section 9 result, since switching mid-scenario wastes time
B. Re-check whether Annex A's stated prerequisites are met by the scenario's ECA basis and project specification, and if so, apply Annex A's criteria instead of Section 9's 
C. Average the Section 9 and Annex A results
D. Switch to Annex B instead, since it is the next annex in order

**Q25.** Across every wrong-section trap in this chapter, what single habit most reliably
prevents landing in the right neighborhood but the wrong specific section or subsection?
A. Confirming the exact section/subsection title and its stated scope, not just general subject-matter proximity, before relying on its content 
B. Always preferring the lower-numbered section when two sections look similar
C. Reading only the first section found in the table of contents
D. Memorizing every section number in advance and never re-checking during the exam

**Q26.** A candidate is unsure whether their code copy reflects an older or a more recent
API 1104 edition, given the section-numbering differences discussed in this chapter. What
is the single best action before relying on any section number from any source?
A. Assume the most recently studied numbering always applies, without checking
B. Guess based on how thick the code book appears to be
C. Check the table of contents printed in the exact code copy in front of them before relying on any section number cited in this book or elsewhere 
D. Assume all editions use identical section numbers, since the underlying welding topics stay the same

### Answer key

**Q1: B** — RT acceptance for a production weld is reached via Section 9's acceptance-standards subsections at subsection 9.3.
**Q2: D** — MT acceptance for a production weld is reached via Section 9's acceptance-standards subsections at subsection 9.4.
**Q3: B** — Undercut acceptance is reached via Section 9's subsection 9.7 and its supporting dimensions table.
**Q4: A** — Essential variables for a manual, filler-metal WPS qualification are at subsection 5.4.
**Q5: D** — Essential variables for a mechanized procedure are at subsection 12.5.
**Q6: B** — A welder qualifying one specific combination is a Single Qualification case, subsection 6.2.
**Q7: D** — Repair weld maximum hardness values are found in Section 10's own hardness table.
**Q8: C** — Section 11 (Procedures for NDT) covers how an NDE method is technically performed, separate from Section 9's accept/reject values.
**Q9: A** — Section 8 (Inspection and Testing of Production Welds) covers the authority to reject a completed weld.
**Q10: D** — API 1104 numbers its top-level divisions as Sections, AWS D1.1 as Clauses, and the same number covers unrelated topics across the two codes — API 1104's Section 9 is Acceptance Standards for NDT, not Stud Welding.
**Q11: A** — API 1104 tables are numbered sequentially through the document, not section-prefixed, so a bare table number must be confirmed against surrounding text.
**Q12: C** — In a recent edition, all three of API 1104's lettered annexes are labeled normative, with no informative annex in the current set.
**Q13: A** — An ECA basis with CTOD data and a project specification invoking the alternative route points to Annex A, Alternative Acceptance Standards for Girth Welds.
**Q14: D** — Annex A only applies once its own stated prerequisites are satisfied; it is not an automatic default for every girth weld.
**Q15: C** — A named mechanized process routes to Section 12 (Mechanized Welding with Filler Metal Additions) rather than Section 5.
**Q16: B** — A named automatic, filler-free process such as flash-butt welding routes to Section 13 (Automatic Welding Without Filler Metal Additions).
**Q17: C** — Section 10 carries its own repair-specific acceptance criteria subsection, separate from Section 9's original production-weld criteria.
**Q18: B** — Annex B (In-service Welding) governs welding performed on a pipeline that remains in service; the candidate should not assume Section 7 alone covers this without checking Annex B.
**Q19: A** — The prep sheet likely reflects an earlier edition's numbering; the candidate should confirm the section title against the current copy's table of contents rather than trust the outdated number.
**Q20: C** — Reading the filler metal groups table (Table 1) instead of the undercut dimensions table is a wrong-table trap caused by both being short reference tables.
**Q21: A** — Base metal/filler metal compatibility is confirmed using Table 1, Filler Metal Groups.
**Q22: D** — The sample WPS form illustrates a usable layout; the binding content requirements for a WPS live in the subsection text itself, not the sample form alone.
**Q23: C** — The correct recovery is re-entering the qualification-testing figures and confirming the exact figure title matches the guided-bend test jig before relying on it.
**Q24: B** — The correct recovery is re-checking whether Annex A's prerequisites are actually met and, if so, applying Annex A's criteria instead of Section 9's.
**Q25: A** — Confirming the exact section/subsection title and stated scope, rather than relying on general subject-matter proximity, is the most reliable defense against a wrong-section trap.
**Q26: C** — Checking the table of contents in the exact code copy in front of the candidate, before relying on any section number from any source, is the single best defense against the edition-numbering trap.
