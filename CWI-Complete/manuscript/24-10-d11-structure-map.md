\newpage



\newpage

# Chapter 24 · AWS D1.1 — Structure Map

This chapter is a map, not a lesson in welding engineering. It answers one question, over
and over, for every major topic AWS D1.1 covers: **if this comes up on Part C, where in
the code book do I go?** Nothing in this chapter tells you what any clause, table, or
figure *says*. Everything in it tells you *where that content lives*, so that on exam day
your hand goes to the right page on the first try instead of the third.

Every clause number, table number, figure number, and annex letter in this chapter is a
real fact about the current AWS D1.1 code's organization — confirm each one against the front matter and table of contents
of the exact code edition permitted for your exam sitting before you rely on it. Code
editions get revised; clause numbers have moved before and can move again. The skill this
chapter builds — reading a table of contents and building your own accurate map — matters
more than any single number printed here.

## 24.1 The Clause Skeleton

**what it is.** In the current (2020-and-later) edition of AWS D1.1, the code's technical
content is organized into eleven numbered clauses, each dedicated to one phase of
structural welding work:

| Clause | Topic |
|--------|-------|
| 1 | General Requirements |
| 2 | Normative References |
| 3 | Terms and Definitions |
| 4 | Design of Welded Connections |
| 5 | Prequalification of WPSs |
| 6 | Qualification |
| 7 | Fabrication |
| 8 | Inspection |
| 9 | Stud Welding |
| 10 | Tubular Structures |
| 11 | Strengthening and Repair of Existing Structures |

Beyond Clause 11, the code carries a set of lettered annexes (covered in 10.5).

**why it matters.** A candidate who has this skeleton memorized does not "search" for
a topic — they go straight to the clause number and start reading the local table of
contents from there. A candidate who does not have it memorized burns the clock flipping
through the whole document for every single question.

**on the test.** Part C scenarios almost never name the clause number for you. They
describe a situation — "a welder is being tested," "a bevel groove is being designed,"
"a stud is being attached to a beam flange" — and expect you to know which clause governs
that situation without being told.

**memory hook.** **General, refs, terms — then design, prequal, qualify — then fab,
inspect, stud, tube, repair.** Say the eleven topics in order until the sequence is
automatic.

### The edition-numbering trap

Older printings of AWS D1.1 (editions before 2020) used a different, shorter nine-clause
scheme, without separate clauses for normative references or terms and definitions, and
with Strengthening/Repair and Tubular Structures in the reverse clause order from the
current scheme. A candidate who studied from an old prep sheet, an old textbook
excerpt, or a hand-me-down set of tabs can walk into the exam with clause numbers that are
two off from the actual code book in front of them. This is a real, documented trap, not a
hypothetical one — **always confirm your clause skeleton against the table of contents of
the exact copy on your desk**, never against memory of a number you learned once.

## 24.2 Design, Prequalification, and Qualification — Clauses 4, 5, 6

**Design of Welded Connections — Clause 4.** Engineering-level requirements for
how a welded connection is designed live here, including the design distinction between
statically loaded and cyclically loaded structures, which governs which downstream
requirements (including certain annex content — see 10.5) apply to a given structure.

**Prequalification of WPSs — Clause 5.** This is where a Welding Procedure
Specification can qualify for use **without** a Procedure Qualification Record test, provided
every variable falls inside the limits the clause states. Two of the most-used lookup
targets in the whole book live here:

- **Preheat requirements** — Table 5.8.
- **Prequalified joint details** — Figures 5.1 and 5.2, the joint-configuration
 drawings a candidate matches a described joint against.
- **Base-metal and filler-metal grouping** — reference tables including Table 5.3 and
 Table 5.4, used to confirm a given base metal / filler metal combination is
 inside the prequalified envelope at all before checking any other prequalified limit.

**Qualification — Clause 6.** Once a WPS or a welder falls **outside** the
prequalified envelope, this is the clause governing how it gets qualified by test instead —
essential-variable tables, the ranges a passed test qualifies a welder or a procedure for,
and the required test coupons and mechanical tests. Do not confuse Clause 5 (prequalified,
no test needed) with Clause 6 (qualification by test) — a scenario that names a specific
test coupon, a bend test, or a tensile test result is almost always a Clause 6 lookup, not
a Clause 5 lookup.

**on the test.** The single most common Clause 4/5/6 mix-up is treating a *qualification*
question (Clause 6) as a *prequalification* question (Clause 5), or vice versa. The
scenario tells you which one applies: "does this WPS qualify without testing" points to
Clause 5; language noting the WPS or welder was tested and asking if the result is within range points to Clause 6.

**memory hook.** **Design says what's needed. Prequalify says what's exempt. Qualify says
what passed a test.**

## 24.3 Fabrication and Inspection — Clauses 7, 8

**Fabrication — Clause 7.** Shop and field workmanship requirements — base
material and consumable handling, fit-up, and weld-size requirements applied during actual
construction — live here. One frequently tested lookup target:

- **Minimum fillet weld size by material thickness** — Table 7.7.

**Inspection — Clause 8.** Inspector qualification, responsibility, and the
acceptance-criteria tables an inspector applies to a finished weld all live here. This is
the single most heavily tested clause on Part C for a D1.1 candidate, because it is where
every NDE method's acceptance criteria live:

- **Visual acceptance criteria** — Table 8.1.
- **Ultrasonic testing (UT) acceptance criteria** — Table 8.2.
- **Radiographic (RT) acceptance criteria for welder/welding-operator qualification test
 welds** — subclause 8.12.2; production-weld RT acceptance criteria are governed
 by a separate location within the clause — do not assume the qualification-test
 RT criteria and the production-weld RT criteria sit in the same spot without checking.

**why it matters.** Chapter 25 goes deep on exactly this cluster of lookups, because it is
where the highest density of exam questions and the highest density of navigation traps
both live. This section only establishes the addresses; Chapter 25 covers how not to grab
the wrong table once you get there.

**memory hook.** **Fabrication builds it, inspection judges it — Clause 8 is where every
accept/reject table lives.**

## 24.4 Stud Welding, Tubular Structures, and Strengthening/Repair — Clauses 9, 10, 11

**Stud Welding — Clause 9.** A self-contained clause covering the stud welding
process end to end — equipment, procedure qualification specific to studs, and the bend
test used to confirm an installed stud. Because stud welding is its own process (not a
variant of arc welding covered elsewhere), a stud-specific scenario should send you to
Clause 9 directly rather than to Clause 6's general qualification provisions.

**Tubular Structures — Clause 10.** Requirements specific to round and box
(tubular) connections — the geometry, joint types, and qualification provisions that do not
apply to the flat-plate connections covered by Clauses 4-6 — are collected here rather than
scattered as sub-notes inside the general clauses. A scenario describing a pipe-to-pipe or
tube-to-tube connection is a Clause 10 flag, even if the underlying question (a WPS
qualification, an inspection criterion) resembles something covered elsewhere for
non-tubular work.

**Strengthening and Repair of Existing Structures — Clause 11.** Provisions
specific to welding on a structure that is already in service — as opposed to new
fabrication — live here, separate from Clause 7's new-construction fabrication provisions.

**on the test.** Tubular and stud-welding scenarios are two of the easiest "which clause"
identifications on the exam once you know they each have a dedicated home — the trap is
candidates who, expecting everything to be folded into Clauses 4-8, waste time searching
the general clauses first.

**memory hook.** **Studs, tubes, and repairs each get their own clause — don't go looking
for them inside Design or Fabrication.**

## 24.5 How the Annexes Are Organized

**what it is.** Past Clause 11, AWS D1.1 carries a set of lettered annexes split into two
categories:

- **Normative annexes** carry binding requirements — content a normative annex states is
 as enforceable as content in a numbered clause.
- **Informative annexes** carry background, sample forms, or reference material — useful,
 but not binding requirements on their own.

The normative/informative split is stated for each annex individually, near its title, in
the front matter or at the start of the annex itself — it is not something you can
guess from an annex's position or length.

Some annexes a D1.1 candidate should be able to name on sight, with their general subject
:

- An early-lettered **normative** annex on effective throats of fillet welds in skewed
 T-joints.
- A **normative** annex on alternative methods for determining preheat.
- A **normative** annex on qualification and calibration of ultrasonic testing units.
- A **normative** annex specifically on phased array ultrasonic testing (PAUT).
- A **normative** annex on symbols used for tubular connection weld design.
- An **informative** annex containing sample welding forms.
- An **informative** annex summarizing the contents required in a prequalified WPS.
- An **informative** annex on filler metal strength properties.
- A late-lettered **informative** annex containing guidelines for submitting technical
 inquiries to the code committee.

**why it matters.** A candidate who assumes every annex is "just reference material" will
treat a binding normative-annex requirement as optional — a direct path to a wrong answer.
A candidate who assumes every annex is binding will waste time cross-checking an
informative annex's sample form against a scenario that does not require it.

**on the test.** Before you rely on anything found inside an annex, check whether that
specific annex is labeled normative or informative. That one check determines whether the
annex content can decide your answer or only support it.

**memory hook.** **Annex letter tells you where. Normative or informative tells you whether
it binds.**

\newpage

## Chapter 24 Drill

**Q1.** A Part C scenario asks which clause defines the scope of AWS D1.1 and its basic
terminology-adjacent general provisions. Where do you look first?
A. Clause 8, Inspection
B. Clause 4, Design of Welded Connections
C. Clause 1, General Requirements 
D. Annex J, Sample Welding Forms

**Q2.** A scenario describes an engineer deciding how a connection should be designed for a
cyclically loaded structure. Which clause governs this design decision?
A. Clause 2, Normative References
B. Clause 4, Design of Welded Connections 
C. Clause 7, Fabrication
D. Clause 5, Prequalification of WPSs

**Q3.** A welder has just completed a qualification test coupon and the results need to be
checked against essential-variable ranges. Which clause governs this check?
A. Clause 6, Qualification 
B. Clause 5, Prequalification of WPSs
C. Clause 9, Stud Welding
D. Clause 2, Normative References

**Q4.** A scenario describes fit-up and workmanship requirements being applied during
actual shop construction. Which clause is the correct target?
A. Clause 3, Terms and Definitions
B. Clause 4, Design of Welded Connections
C. Clause 10, Tubular Structures
D. Clause 7, Fabrication

**Q5.** A candidate must find the acceptance criteria an inspector applies to a completed
weld. Which clause houses that content?
A. Clause 5, Prequalification of WPSs
B. Clause 6, Qualification
C. Clause 8, Inspection 
D. Clause 7, Fabrication

**Q6.** A scenario involves a stud being attached to a beam flange, including the process
equipment and the bend test used to confirm the installed stud. Which clause applies?
A. Clause 9, Stud Welding 
B. Clause 6, Qualification
C. Clause 7, Fabrication
D. Clause 4, Design of Welded Connections

**Q7.** A scenario describes a round pipe-to-pipe connection with joint geometry that does
not match any flat-plate joint detail. Which clause is built specifically for this case?
A. Clause 4, Design of Welded Connections
B. Clause 10, Tubular Structures 
C. Clause 11, Strengthening and Repair
D. Clause 8, Inspection

**Q8.** Where does the preheat requirements table live?
A. Table 8.1, Clause 8
B. Table 6.1, Clause 6
C. Table 7.7, Clause 7
D. Table 5.8, Clause 5

**Q9.** A candidate needs to match a described groove joint to its prequalified joint
detail drawing. Which figures are the correct target?
A. Figures 8.1 and 8.2, Clause 8
B. Figures 5.1 and 5.2, Clause 5 
C. Figures 4.1 and 4.2, Clause 4
D. Figures 7.1 and 7.2, Clause 7

**Q10.** Before applying any other prequalified limit, a candidate must confirm the stated
base metal and filler metal combination is inside the prequalified envelope at all. Which
tables support that first check?
A. Tables 5.3 and 5.4, Clause 5 
B. Tables 8.1 and 8.2, Clause 8
C. Table 7.7, Clause 7
D. Annex K

**Q11.** A scenario asks whether a completed weld's surface condition passes a straight
visual inspection. Which table is the correct target?
A. Table 8.2, Clause 8
B. Table 5.8, Clause 5
C. Table 7.7, Clause 7
D. Table 8.1, Clause 8

**Q12.** A scenario supplies a UT scan reading and asks whether the indication is
acceptable. Which table is the correct target?
A. Table 8.1, Clause 8
B. Table 8.2, Clause 8 
C. Table 5.3, Clause 5
D. Table 7.7, Clause 7

**Q13.** A scenario asks for the acceptance criteria applied to a radiographic (RT) test of
a welder qualification test weld specifically. Where should the candidate look first?
A. Table 7.7, Clause 7
B. Table 5.8, Clause 5
C. Annex G
D. Subclause 8.12.2, Clause 8

**Q14.** A prep sheet a candidate studied from years ago lists "Design of Welded
Connections" as Clause 2. The candidate's actual code book lists it as Clause 4. What is
the most likely explanation?
A. The candidate misread the table of contents
B. Design was moved to an annex in a recent edition
C. The prep sheet used the pre-2020 nine-clause numbering scheme, and the candidate's copy uses the current eleven-clause scheme 
D. Clause 2 and Clause 4 are interchangeable in every edition

**Q15.** What is the single safest habit for avoiding the edition-numbering trap described
in 10.1?
A. Memorize the clause numbers from any one prep source and trust them for every edition
B. Confirm the clause skeleton against the table of contents printed in the exact code copy on the desk, every time 
C. Use whichever numbering the exam proctor mentions verbally, without checking further
D. Assume all editions use identical clause numbers, since the topics stay the same

**Q16.** A scenario requires locating whether a given annex's content is binding on the
scenario or only offered as background. What single label must the candidate check first?
A. Whether the annex is labeled normative or informative 
B. Whether the annex appears before or after Clause 11
C. Whether the annex contains a figure
D. Whether the annex letter is early or late in the alphabet

**Q17.** A candidate needs the annex addressing effective throats of fillet welds in
skewed T-joints. What kind of annex is this, and roughly where should the candidate expect
to find its normative/informative label stated?
A. An informative annex; the label appears only in Clause 1
B. A normative annex; a label near its own title states this 
C. A normative annex; the label appears only in the index at the very back
D. It is not an annex at all — it is folded into Clause 4

**Q18.** A candidate needs an annex covering alternative methods for determining preheat.
What category of annex is this?
A. Informative
B. A subclause of Clause 6, not an annex
C. Normative 
D. Not part of D1.1 at all

**Q19.** A candidate is asked to locate an annex on qualification and calibration of
ultrasonic testing units against approved reference blocks. What category of annex is
this, and why does that category matter?
A. Informative — but treated as binding by convention only
B. Informative — meaning it can be skipped safely
C. Normative — but only for tubular structures
D. Normative — meaning its content is binding, not merely reference material

**Q20.** A candidate needs symbols used specifically for tubular connection weld design.
Which category of annex houses this content?
A. Normative 
B. Informative
C. Not part of the annex system — folded into Clause 10 directly
D. Located only in the definitions clause

**Q21.** A candidate needs a sample welding form for reference — not a binding
requirement, just a usable example format. What category of annex is the correct target?
A. Normative
B. Not present in D1.1 at all
C. A subclause of Clause 7
D. Informative

**Q22.** A candidate wants guidance on how to properly submit a technical inquiry to the
code committee. Which category of resource is the correct target, and roughly where in
the annex lettering should the candidate expect to find it?
A. An informative annex, late in the lettering 
B. Clause 1, General Requirements
C. A normative annex, early in the lettering
D. Not addressed anywhere in D1.1

**Q23.** A scenario names a structure explicitly as "cyclically loaded" and asks which
clause's design provisions branch based on that load classification. Which clause is the
correct target?
A. Clause 8, Inspection
B. Clause 9, Stud Welding
C. Clause 4, Design of Welded Connections 
D. Clause 6, Qualification

**Q24.** A candidate confuses a Clause 5 lookup (prequalified, no test required) with a
Clause 6 lookup (qualification by test). Which detail in a scenario most reliably signals
a Clause 6 lookup instead of a Clause 5 lookup?
A. The scenario mentions a joint configuration drawing
B. The scenario mentions a preheat value
C. The scenario mentions filler metal grouping
D. The scenario names a specific test coupon or a mechanical test result (bend, tensile) that was produced

**Q25.** A candidate is deciding between Clause 7 (Fabrication) and Clause 11
(Strengthening and Repair) for a scenario describing welding performed on a bridge already
in service. Which clause applies?
A. Clause 11, because the work is performed on an existing, in-service structure rather than new construction 
B. Both clauses equally, with no way to distinguish
C. Clause 7, because all welding on structural steel is fabrication by definition
D. Neither — this scenario is governed by Clause 9

**Q26.** Why should you confirm every clause and annex number in this chapter against your own copy of the code rather than treating it as fixed?
A. Because the numbers are entirely invented for teaching purposes
B. Because AWS revises clause numbers weekly
C. Because clause and annex numbers are real, code-sourced facts that can shift between editions and must be confirmed by the reader against their own current code copy before being relied on 
D. Because Part C never actually requires knowing clause numbers

### Answer key

**Q1: C** — Clause 1 (General Requirements) is where scope and other book-wide general provisions live.
**Q2: B** — Clause 4 (Design of Welded Connections) governs design decisions, including the statically-loaded/cyclically-loaded distinction.
**Q3: A** — Clause 6 (Qualification) governs checking a completed qualification test's results against essential-variable ranges.
**Q4: D** — Clause 7 (Fabrication) covers workmanship and fit-up requirements applied during shop or field construction.
**Q5: C** — Clause 8 (Inspection) houses the acceptance-criteria tables an inspector applies to a completed weld.
**Q6: A** — Clause 9 (Stud Welding) is the self-contained clause covering the stud welding process, including its bend test.
**Q7: B** — Clause 10 (Tubular Structures) is built specifically for round/box tubular connection geometry not covered by the flat-plate clauses.
**Q8: D** — The preheat requirements table is Table 5.8, inside Clause 5 (Prequalification).
**Q9: B** — Prequalified joint details are shown in Figures 5.1 and 5.2, inside Clause 5.
**Q10: A** — Base-metal and filler-metal grouping reference tables (including Tables 5.3 and 5.4) confirm the combination is inside the prequalified envelope before any other prequalified limit is checked.
**Q11: D** — Visual acceptance criteria live in Table 8.1, inside Clause 8 (Inspection).
**Q12: B** — Ultrasonic testing (UT) acceptance criteria live in Table 8.2, inside Clause 8.
**Q13: D** — RT acceptance criteria for welder/welding-operator qualification test welds are addressed at subclause 8.12.2, inside Clause 8.
**Q14: C** — Editions before 2020 used a shorter nine-clause numbering scheme without the current edition's separate Normative References and Terms/Definitions clauses, shifting Design from Clause 2 (old) to Clause 4 (current).
**Q15: B** — Confirming the clause skeleton against the exact code copy's own table of contents, every time, is the safest defense against the edition-numbering trap.
**Q16: A** — Whether an annex is labeled normative or informative is the single check that determines whether its content binds the scenario.
**Q17: B** — Effective throats of fillet welds in skewed T-joints is covered by a normative annex, with the normative/informative label stated near the annex's own title.
**Q18: C** — Alternative methods for determining preheat is covered by a normative annex.
**Q19: D** — Qualification and calibration of UT units against approved reference blocks is covered by a normative annex, meaning its content is binding rather than merely reference material.
**Q20: A** — Symbols for tubular connection weld design are addressed in a normative annex.
**Q21: D** — Sample welding forms are provided in an informative annex — useful examples, not binding requirements.
**Q22: A** — Guidelines for preparing technical inquiries to the code committee are provided in an informative annex, positioned late in the annex lettering.
**Q23: C** — Clause 4 (Design of Welded Connections) branches its design provisions on whether a structure is statically or cyclically loaded.
**Q24: D** — A scenario naming a specific test coupon or mechanical test result that was actually produced points to a Clause 6 qualification-by-test lookup rather than a Clause 5 prequalification lookup.
**Q25: A** — Welding performed on a structure already in service, rather than new construction, is governed by Clause 11 (Strengthening and Repair of Existing Structures).
**Q26: C** — Clause and annex numbers are real facts sourced from the code itself, subject to revision between editions, so this chapter tags each one for reader confirmation against their own current copy rather than presenting it as a fixed, unqualified number.
