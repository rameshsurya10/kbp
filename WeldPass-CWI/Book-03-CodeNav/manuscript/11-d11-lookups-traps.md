<!-- drafting-notes
Ch 11: Part 3 continuation — the highest-frequency D1.1 Part C lookups stated as
NAVIGATION TARGETS (location + lookup path only, never the value or wording), plus
D1.1-specific navigation traps: wrong table, imperial vs SI columns, connection-type
branches (statically/cyclically loaded, tubular/non-tubular), and normative vs informative
annex confusion. No AWS D1.1 clause/table text or paraphrase reproduced anywhere — every
real clause/table/figure/annex LOCATION carries [VERIFY] per BOOK3-DRAFTING-CONVENTIONS.md,
consistent with Chapter 10. This chapter builds directly on Chapter 10's clause skeleton
(current 2020+ eleven-clause numbering) and does not repeat that skeleton — it assumes the
reader has it.
40 drill Qs. Correct-answer spread verified by grep after drafting: A=10, B=10, C=10,
D=10 (exactly 25% each). No "shall be"/"shall not" language; no quoted code text.
Comment stripped at build.
-->

\newpage

# Chapter 11 · High-Frequency D1.1 Lookups and Navigation Traps

Chapter 10 gave you the map. This chapter gives you the routes you will actually run,
over and over, on exam day — the small handful of lookups that account for a
disproportionate share of every D1.1 Part C exam — plus the specific ways candidates
lose points on those exact lookups even when they land on the right general clause.

As in every chapter in this track: nothing here states what a table, figure, or clause
*says*. Every entry states where it *lives* and how to *get there fast*, and every real
location fact carries a `[VERIFY]` tag for confirmation against your own current code copy.

## 11.1 The High-Frequency Lookup List

**what it is.** A short list of navigation targets that a working structural CWI hits
again and again, both on Part C and on the job. Knowing these seven cold — location and
path, not value — removes the single biggest source of wasted clock time on the exam.

| # | Navigation target | Location | Path |
|---|---|---|---|
| 1 | Visual acceptance criteria | Table 8.1, Clause 8 [VERIFY] | Clause 8 → acceptance-criteria tables → visual |
| 2 | Ultrasonic testing (UT) acceptance criteria | Table 8.2, Clause 8 [VERIFY] | Clause 8 → acceptance-criteria tables → UT |
| 3 | Radiographic (RT) acceptance criteria, qualification test weld | Subclause 8.12.2, Clause 8 [VERIFY] | Clause 8 → qualification-testing subclauses → RT |
| 4 | Preheat requirements | Table 5.8, Clause 5 [VERIFY] | Clause 5 → prequalification tables → preheat |
| 5 | Prequalified joint details | Figures 5.1-5.2, Clause 5 [VERIFY] | Clause 5 → joint-detail figures |
| 6 | WPS/welder qualification ranges (essential variables) | Clause 6 [VERIFY] | Clause 6 → essential-variable tables |
| 7 | Minimum fillet weld size by thickness | Table 7.7, Clause 7 [VERIFY] | Clause 7 → fabrication tables → fillet size |

**why it matters.** These seven targets alone cover the acceptance decision (items 1-3),
the process-setup decision (item 4), the joint-identification decision (item 5), the
pass/fail-by-test decision (item 6), and the minimum-size decision (item 7) — the core
decision types a Part C scenario builds around. A candidate who can reach all seven inside
ten seconds each has already won back several minutes of clock time before the exam's
harder scenarios even start.

**on the test.** Expect a scenario to describe a situation, not name the table. "A welder
qualification radiograph shows an indication — is it acceptable" is item 3. "What preheat
condition applies before this groove weld starts" is item 4. Recognizing which of the seven
targets a scenario is pointing at, before you open the book, is the actual skill.

**memory hook.** **Visual, UT, RT, preheat, joints, ranges, size — the seven you should
never have to search for twice.**

## 11.2 Trap: Wrong Table

**what it is.** Two or more tables that live near each other, or that share a similar
"minimum/maximum value by size or thickness" shape, get swapped for one another. The
candidate lands in the right clause and even the right general neighborhood — and still
answers the wrong question, because the wrong table.

**why it matters.** A wrong-table answer looks and feels exactly like a correct one: it is
a real number, pulled from a real table, in the right clause. Nothing about the process
signals an error, which is what makes this trap so costly.

**on the test.** Two classic wrong-table pairs on the D1.1 track:

- **Table 8.1 (visual) swapped for Table 8.2 (UT), or the reverse** — both sit inside
  Clause 8's acceptance-criteria run, both organized around a similar structure, and a
  scenario that only implies its NDE method ("an indication was found" without saying how)
  can pull a rushed candidate toward whichever table they read most recently [VERIFY].
- **Table 5.8 (preheat) swapped for Table 7.7 (minimum fillet size)**, or the reverse —
  both are "look up a value by a size/thickness input" tables, but they sit in different
  clauses (5 vs 7) and answer completely different questions [VERIFY].
- **Qualification-test RT criteria (subclause 8.12.2) swapped for production-weld RT
  criteria** — both are RT acceptance criteria, both inside Clause 8, but they are not
  guaranteed to be the same location, and a scenario about a qualification test coupon is
  not automatically answered by a production-weld RT table [VERIFY].

**memory hook.** **Same neighborhood is not the same address — confirm the table title,
not just the clause.**

## 11.3 Trap: Imperial vs SI Columns

**what it is.** AWS D1.1 is published as a dual-unit document (the "D1.1M" designation
denotes the metric companion content bound alongside the US customary content) [VERIFY].
Tables and figures that carry both unit systems side by side — or as parallel tables — can
be misread by a candidate who grabs the first number that looks plausible without
confirming which unit system the scenario actually specified.

**why it matters.** A wrong-unit-column answer, like a wrong-table answer, is a real
number pulled from a real, correctly-identified table — it just answers the question in
the wrong unit system, producing a number that is numerically wrong for the scenario asked.

**on the test.** Two situations to watch for:

- A scenario states its values in millimeters, but the candidate defaults to the inch
  column out of habit, because most of their practice used inch values [VERIFY for
  which specific tables carry parallel SI columns vs. separate SI tables in your edition].
- A scenario states its values in inches, but a table the candidate is using presents SI
  values first (left-to-right or top-to-bottom ordering varies by table) and the candidate
  reads the first column reflexively.

The fix is the same for both: identify the scenario's stated unit system **before** opening
the table, then confirm — by reading the column or table header, not by position alone —
that the values you are about to read use that same unit system.

**memory hook.** **Read the header's unit, not just its position — inch and SI can sit
right next to each other.**

## 11.4 Trap: Connection-Type Branches

**what it is.** Certain D1.1 provisions do not apply uniformly — they branch depending on
a structural classification stated (or implied) in the scenario. Two branches account for
most of the D1.1 track's connection-type traps:

- **Statically loaded vs. cyclically loaded structures.** Clause 4's design provisions
  branch on this classification [VERIFY], and it also determines which of two parallel
  normative annexes governs girder-web flatness — one annex for statically loaded
  structures, a separate annex for cyclically loaded structures [VERIFY]. Applying the
  statically-loaded annex to a cyclically loaded scenario (or the reverse) is a real trap,
  not a hypothetical one.
- **Tubular vs. non-tubular connections.** A connection involving round or box tubular
  members routes to Clause 10 for its connection-specific provisions [VERIFY], even when
  the underlying question type (a qualification range, an inspection criterion) resembles
  something the candidate already knows how to find for non-tubular work in Clauses 4-8.
  Applying a non-tubular clause's provisions to a tubular scenario, purely out of habit,
  produces a wrong answer even when every other step in the lookup was executed correctly.

**why it matters.** Both branches are easy to miss because the scenario's surface
question ("what preheat applies here," "does this qualification range cover the weld")
looks identical to a non-branching question. The branch condition is often stated in a
single word or phrase early in the scenario — "cyclically loaded," "round HSS member" —
and skipping past it sends the candidate to the wrong provision before the real lookup even
starts.

**on the test.** Before opening any table, scan the scenario for a load-classification word
(statically/cyclically loaded) or a member-geometry word (round, tubular, HSS, box) and
resolve the branch first. Only then open the book.

**memory hook.** **Static or cyclic, tube or flat — decide the branch before you decide
the table.**

## 11.5 Trap: Normative vs. Informative Annex

**what it is.** Chapter 10 introduced the normative/informative split. On the exam, this
distinction becomes a live trap in two directions:

- **Treating an informative annex as binding** — for example, pulling a sample form from
  an informative annex and treating its example content as a requirement the scenario must
  satisfy, when the annex itself only offers a non-binding example [VERIFY].
- **Treating a normative annex as optional** — for example, skipping content in a
  normative annex (such as the annex governing alternative preheat determination methods,
  or the annex governing UT unit qualification and calibration [VERIFY]) because it "is
  only in an annex," when that annex's content is exactly as binding as a numbered clause.

**why it matters.** Both directions of this trap produce a wrong answer for the same
underlying reason: the candidate substituted a guess about the annex's status for the
actual normative/informative label the code states.

**on the test.** Never infer an annex's binding status from its position, its length, or
its subject matter alone. Check the stated label every time an annex is about to decide (not
merely support) an answer.

**memory hook.** **The annex letter tells you where. Only the printed label tells you
whether it counts.**

\newpage

## 11.6 Trap: Edition Numbering

**what it is.** AWS D1.1 has been renumbered across editions. Older printings organized the
book on a different clause count than the current edition, so a clause number that pointed to
one topic in a pre-2020 printing can point somewhere else in a newer one — the References and
Definitions material was pulled into its own numbered clauses, which pushed the design,
prequalification, qualification, fabrication, and inspection clauses to higher numbers
[VERIFY]. A lookup target you memorized from an old study guide, an old instructor's notes, or
a borrowed codebook may be off by that offset.

**why it matters.** Part C is scored on the copy of the code in front of you. If you walk in
carrying a clause number from the wrong edition, you will flip confidently to the wrong clause,
read a real but irrelevant provision, and answer wrong — the worst kind of miss, because
nothing on the page warns you that you are in the wrong place.

**on the test.** Before you trust ANY clause number — yours or one printed in a question's
framing — confirm it against the edition on your desk by checking that clause's title in the
table of contents, not just its number. Titles survive renumbering; numbers do not. Whenever a
lookup "feels" one clause off from what you expected, suspect an edition shift first.

**memory hook.** **Trust the title, not the number — editions move the number but keep the
name.**

\newpage

## Chapter 11 Drill

**Q1.** A scenario asks whether a completed weld's surface passes a straight visual
inspection. What is the fastest correct lookup path?
A. Clause 8 → acceptance-criteria tables → visual → Table 8.1 [VERIFY]
B. Clause 5 → prequalification tables → Table 5.8
C. Clause 7 → fabrication tables → Table 7.7
D. Clause 6 → essential-variable tables

**Q2.** A scenario supplies a UT scan reading and asks for an accept/reject call. What is
the fastest correct lookup path?
A. Clause 8 → acceptance-criteria tables → visual → Table 8.1
B. Clause 8 → acceptance-criteria tables → UT → Table 8.2 [VERIFY]
C. Clause 5 → Figures 5.1-5.2
D. Clause 9 → stud bend test criteria

**Q3.** A scenario describes a radiograph taken of a welder qualification test weld and
asks whether an indication is acceptable. Where should the candidate look?
A. Table 5.8, Clause 5
B. Table 7.7, Clause 7
C. Subclause 8.12.2, Clause 8 [VERIFY]
D. Annex J, informative

**Q4.** A scenario asks what preheat condition should be confirmed before a groove weld
starts, with no unusual circumstances stated. What is the fastest correct lookup path?
A. Clause 8 → Table 8.1
B. Clause 6 → essential-variable tables
C. Clause 7 → Table 7.7
D. Clause 5 → prequalification tables → preheat → Table 5.8 [VERIFY]

**Q5.** A scenario describes a groove joint configuration and asks the candidate to match
it to its prequalified detail. What is the fastest correct lookup path?
A. Clause 5 → joint-detail figures → Figures 5.1-5.2 [VERIFY]
B. Clause 8 → Table 8.2
C. Clause 10 → tubular connection figures
D. Clause 4 → design provisions text only, no figures

**Q6.** A welder's qualification test coupon result needs to be checked against the range
it qualifies the welder for. What is the fastest correct lookup path?
A. Clause 5 → prequalification tables
B. Clause 6 → essential-variable tables [VERIFY]
C. Clause 9 → stud welding tables
D. Clause 11 → repair provisions

**Q7.** A scenario gives a material thickness and asks for the minimum allowed fillet
weld size. What is the fastest correct lookup path?
A. Clause 5 → Table 5.8
B. Clause 8 → Table 8.1
C. Clause 7 → fabrication tables → Table 7.7 [VERIFY]
D. Clause 6 → essential-variable tables

**Q8.** Before applying a preheat value from Table 5.8, a candidate must first confirm
the stated base metal and filler metal fall inside the prequalified envelope at all. Where
does that first check happen?
A. Tables 5.3 and 5.4, Clause 5 [VERIFY]
B. Table 8.1, Clause 8
C. Annex J, informative
D. Clause 9, Stud Welding

**Q9.** A scenario asks for the correct method to determine effective throat on a skewed
T-joint fillet weld configuration. Which annex is the correct target?
A. Annex J, informative
B. Annex G, normative
C. Annex A, normative [VERIFY]
D. Annex T, informative

**Q10.** A scenario requires an alternative method for determining preheat outside the
standard table lookup. Which annex is the correct target?
A. Annex A, normative
B. Annex B, normative [VERIFY]
C. Annex K, informative
D. Annex H, normative

**Q11.** A scenario requires confirming that a UT unit was qualified and calibrated
against approved reference blocks. Which annex is the correct target?
A. Annex J, informative
B. Annex B, normative
C. Annex G, normative [VERIFY]
D. Annex L, informative

**Q12.** A candidate wants a sample welding form for reference purposes only, not a
binding requirement. Which annex is the correct target?
A. Annex A, normative
B. Annex G, normative
C. Annex H, normative
D. Annex J, informative [VERIFY]

**Q13.** A scenario only states "an indication was found" without naming the NDE method
used, and a rushed candidate defaults to whichever acceptance table they read most
recently. What trap is this?
A. A wrong-table swap between Table 8.1 (visual) and Table 8.2 (UT) inside Clause 8 [VERIFY]
B. An imperial/SI column trap
C. A normative/informative annex trap
D. A connection-type branch trap

**Q14.** A candidate needs a minimum fillet weld size and instead reads a value from
Table 5.8. What error occurred?
A. A connection-type branch error
B. A wrong-table trap — Table 5.8 (preheat, Clause 5) was read instead of Table 7.7 (minimum fillet size, Clause 7) because both are "value by thickness" tables [VERIFY]
C. An imperial/SI unit mismatch
D. A normative/informative annex mismatch

**Q15.** A candidate applies a production-weld RT acceptance criterion to a scenario that
actually describes a welder qualification test weld's radiograph. What is the risk here?
A. There is no risk; both are always in the same location
B. This is only a risk in the SI-unit tables
C. This is only a risk for tubular connections
D. Qualification-test RT criteria and production-weld RT criteria are not guaranteed to share the same location within Clause 8, so this substitution can produce a wrong answer [VERIFY]

**Q16.** A scenario states its values in millimeters, but a candidate reflexively reads
the inch column of a dual-unit table. What is the correct first defense against this?
A. Assume all D1.1 tables print inch values first, so read the leftmost column
B. Ignore the stated unit and use whichever column has smaller numbers
C. Convert every SI table value to inches by memory before reading
D. Confirm the scenario's stated unit system before opening the table, then confirm the table or column header's unit before reading a value [VERIFY]

**Q17.** Why is the "D1.1M" designation relevant to the imperial/SI trap?
A. It has no relevance; D1.1 and D1.1M are unrelated documents
B. It means D1.1M only covers tubular structures
C. It denotes the metric companion content bound alongside the US customary content, meaning dual-unit tables and figures are a real feature of the code, not an edge case [VERIFY]
D. It means all SI content is located in a single separate annex only

**Q18.** A scenario names a structure as "cyclically loaded" before asking a design
question. What must the candidate do before opening any table?
A. Ignore the load classification; it never changes which provisions apply
B. Resolve the statically-loaded/cyclically-loaded branch first, since Clause 4's design provisions branch on this classification [VERIFY]
C. Assume statically loaded is always the default regardless of scenario wording
D. Treat the classification as relevant only to Clause 9

**Q19.** A scenario describes a connection between two round HSS (tubular) members and
asks a qualification-range question. What should the candidate do differently than for a
non-tubular qualification-range question?
A. Nothing; Clause 6's general provisions always apply regardless of member geometry
B. Use Clause 9's stud welding provisions instead
C. Check Clause 10's tubular-specific provisions rather than assuming the general non-tubular provisions apply without modification [VERIFY]
D. Use Clause 11's repair provisions instead

**Q20.** A candidate pulls a sample form from an informative annex and treats its example
content as a binding requirement the scenario must satisfy. What is wrong with this?
A. Nothing; all annex content is equally binding
B. The candidate should have used Clause 6 instead of any annex
C. Informative annex content is not part of D1.1 at all
D. An informative annex offers non-binding example or reference material — it does not carry a requirement the way a normative annex or numbered clause does [VERIFY]

**Q21.** A candidate skips a requirement stated inside a normative annex, reasoning that
"it's just an annex, not a real clause." What is wrong with this reasoning?
A. Nothing; annex content is always optional
B. This reasoning is correct only for stud welding provisions
C. This reasoning is correct only for tubular structures
D. A normative annex's content is binding, exactly as binding as content in a numbered clause — it is not optional simply because it is located in an annex [VERIFY]

**Q22.** A candidate studying from an old prep sheet expects "Prequalification of WPSs"
at Clause 3, but their current code copy places it at Clause 5. What should the candidate
do?
A. Trust the prep sheet's numbering since it was studied first
B. Assume the topic was removed from the code entirely
C. Confirm the clause skeleton against the current code copy's own table of contents, since this is the documented pre-2020/post-2020 numbering shift [VERIFY]
D. Split the difference and check Clause 4 only

**Q23.** A candidate finds the baseline preheat value in Table 5.8, but the scenario
describes an unusual field condition that the standard table does not address directly.
What should the candidate do?
A. Use the Table 5.8 baseline value regardless, since no other option exists
B. Assume no preheat requirement applies under unusual conditions
C. Check whether the normative annex covering alternative methods for determining preheat applies to the stated condition [VERIFY]
D. Switch to Table 7.7 instead, since it is the next closest "value by thickness" table

**Q24.** A candidate applies Clause 6's general welder-qualification ranges directly to a
scenario describing a tubular connection, without checking Clause 10. What is the risk?
A. There is no risk; Clause 6 always overrides Clause 10 for qualification questions
B. Clause 10 carries tubular-specific provisions that may modify or add to the general Clause 6 provisions, so skipping that check risks a wrong answer [VERIFY]
C. This risk applies only to visual acceptance criteria, not qualification
D. Clause 10 only applies to stud welding, not to general tubular connections

**Q25.** A scenario requires checking girder-web flatness for a statically loaded
structure. Which annex is the correct target, and what happens if the candidate instead
uses the annex written for cyclically loaded structures?
A. The annex for cyclically loaded structures is always the safe default for any structure
B. The annex written for statically loaded structures is correct; using the cyclically loaded annex instead applies the wrong classification's requirement to the scenario [VERIFY]
C. Girder-web flatness is not covered by any annex
D. Both annexes are interchangeable regardless of load classification

**Q26.** A preheat scenario states its temperature and thickness values in SI (metric)
units. What is the correct navigation approach?
A. Use Table 5.8 as usual, but confirm the SI-unit values or column before reading, rather than defaulting to the inch presentation [VERIFY]
B. Switch to Table 7.7 since it is the SI-only table
C. Skip Table 5.8 entirely; SI scenarios use a different clause
D. Convert the scenario to inches by rounding before opening any table

**Q27.** A scenario requires both confirming an RT indication is acceptable and
confirming whether the weld in question is a qualification test weld or a production
weld. What is the correct order of operations?
A. Read whichever RT table appears first in Clause 8, regardless of weld type
B. Skip the RT check entirely if the weld type is not stated in the first sentence
C. Average the two possible criteria sets
D. Determine whether the weld is a qualification test weld or a production weld first, since that determines which RT acceptance criteria location applies, then read that specific location [VERIFY]

**Q28.** A scenario asks for the range of amperage and travel speed a specific welder
qualified for, based on a completed test. What is the fastest correct lookup path?
A. Clause 6 → essential-variable tables, applied to the welder's specific test results [VERIFY]
B. Clause 5 → prequalification tables
C. Clause 8 → acceptance-criteria tables
D. Clause 9 → stud welding tables

**Q29.** A candidate is about to read a preheat value from Table 5.8 for a base
metal/filler metal combination they have not yet confirmed is inside the prequalified
envelope. What is the correct order of operations?
A. Confirm the base metal/filler metal grouping in Tables 5.3-5.4 first, then read Table 5.8 only if the combination is confirmed prequalified [VERIFY]
B. Read Table 5.8 first; grouping tables are only relevant to fabrication
C. Skip the grouping check entirely if the scenario does not mention it explicitly
D. Read Table 7.7 instead, since it does not require a grouping check

**Q30.** A candidate is deciding whether Annex G (UT unit qualification/calibration) or
Annex J (sample welding forms) is binding on a scenario. What determines the answer?
A. Whichever annex letter comes first alphabetically is always binding
B. Annex G is normative and therefore binding; Annex J is informative and therefore not binding on its own — the printed label, not the letter or topic, determines this [VERIFY]
C. Neither annex is ever binding; only numbered clauses bind a scenario
D. Both annexes are equally binding regardless of their labels

**Q31.** A UT scenario states its indication length in millimeters. What is the correct
navigation approach for Table 8.2?
A. Use Table 8.2 as usual, confirming the SI-unit presentation or column matches the scenario's stated unit before reading a value [VERIFY]
B. Switch to Table 8.1 since SI scenarios always route to visual criteria
C. Convert the millimeter value to a rounded inch estimate before opening the table
D. Skip Table 8.2 and use the preheat table instead

**Q32.** A candidate assumes that because Clause 8 covers "inspection," any acceptance
value found anywhere in Clause 8 can answer any NDE-method question. What is wrong with
this assumption?
A. Nothing; all Clause 8 tables are interchangeable across NDE methods
B. Clause 8 contains separate, method-specific acceptance-criteria tables (visual, UT, RT, and others), and reading the wrong method's table produces a wrong-table error even though the clause itself was correct [VERIFY]
C. Clause 8 only covers visual inspection; UT and RT are covered elsewhere
D. This assumption is correct only for tubular structures

**Q33.** A candidate realizes mid-scenario that they read Table 8.2 (UT) when the
scenario actually described a straight visual inspection. What is the correct recovery
step?
A. Keep the Table 8.2 value, since re-reading wastes time
B. Average the Table 8.1 and Table 8.2 values
C. Switch to Clause 7's fabrication tables instead
D. Re-enter Clause 8's acceptance-criteria tables at Table 8.1, confirming the table title matches "visual" before reading a new value [VERIFY]

**Q34.** A candidate realizes mid-scenario that they applied general Clause 6
qualification ranges to a tubular connection without checking Clause 10. What is the
correct recovery step?
A. Keep the Clause 6-only answer, since Clause 10 only affects design, not qualification
B. Discard qualification entirely and treat the scenario as unanswerable
C. Switch to Clause 9's stud welding provisions instead
D. Return to Clause 10 to confirm whether any tubular-specific qualification provision modifies or adds to the general Clause 6 result before finalizing an answer [VERIFY]

**Q35.** A scenario gives a specific material thickness bracket and asks for the minimum
fillet weld size within that bracket. What is the fastest correct lookup path?
A. Clause 7 → fabrication tables → Table 7.7 → the row matching the stated thickness bracket [VERIFY]
B. Clause 5 → Table 5.8 → the row matching the stated thickness bracket
C. Clause 8 → Table 8.1 → the row matching the stated thickness bracket
D. Clause 6 → essential-variable tables → the row matching the stated thickness bracket

**Q36.** A candidate applies the statically loaded girder-web flatness annex to a
scenario explicitly describing a cyclically loaded structure. What is the error?
A. There is no error; the two annexes are interchangeable
B. The candidate should have used Clause 9 instead of any annex
C. The candidate applied the wrong load-classification annex — cyclically loaded structures require the annex written for that classification, not the statically loaded one [VERIFY]
D. The candidate should have used Clause 10 instead of any annex

**Q37.** A candidate applies the cyclically loaded girder-web flatness annex to a scenario
explicitly describing a statically loaded structure. What is the error?
A. The candidate applied the wrong load-classification annex — statically loaded structures require the annex written for that classification, not the cyclically loaded one [VERIFY]
B. There is no error; flatness requirements ignore load classification entirely
C. The candidate should have used Clause 7 instead of any annex
D. The candidate should have used Clause 11 instead of any annex

**Q38.** Across every annex-related trap in this chapter, what single printed detail
decides whether an annex's content can determine (not merely support) a scenario's answer?
A. The annex's position relative to Clause 11
B. The annex's length in pages
C. Whether the annex is labeled normative or informative [VERIFY]
D. The number of tables the annex contains

**Q39.** Across every wrong-table trap in this chapter, what single habit most reliably
prevents grabbing a lookalike table by mistake?
A. Reading only the first table found in the relevant clause
B. Confirming the exact table title (not just the clause and general neighborhood) matches the scenario's actual question before reading a value [VERIFY]
C. Memorizing every table number in advance and never re-checking during the exam
D. Always preferring the lower-numbered table when two tables look similar

**Q40.** A candidate is unsure whether their code copy uses the pre-2020 nine-clause
numbering or the current eleven-clause numbering discussed in Chapter 10. What is the
single best action before relying on any clause number in this chapter?
A. Assume the current eleven-clause numbering always applies, without checking
B. Assume the pre-2020 numbering always applies, without checking
C. Guess based on how thick the code book appears to be
D. Check the table of contents printed in the exact code copy in front of them before relying on any clause number cited in this book or elsewhere [VERIFY]

\newpage

### Answer key

**Q1: A** — Visual acceptance criteria are reached via Clause 8's acceptance-criteria tables at Table 8.1 [VERIFY].
**Q2: B** — UT acceptance criteria are reached via Clause 8's acceptance-criteria tables at Table 8.2 [VERIFY].
**Q3: C** — RT acceptance criteria for a welder qualification test weld are addressed at subclause 8.12.2 in Clause 8 [VERIFY].
**Q4: D** — Baseline preheat requirements are reached via Clause 5's prequalification tables at Table 5.8 [VERIFY].
**Q5: A** — Prequalified joint details are matched using Figures 5.1-5.2 in Clause 5 [VERIFY].
**Q6: B** — A completed qualification test result is checked against Clause 6's essential-variable tables [VERIFY].
**Q7: C** — Minimum fillet weld size by thickness is reached via Clause 7's fabrication tables at Table 7.7 [VERIFY].
**Q8: A** — The base metal/filler metal grouping check that confirms the prequalified envelope happens at Tables 5.3 and 5.4 in Clause 5, before Table 5.8 is used [VERIFY].
**Q9: C** — Effective throat on a skewed T-joint fillet weld is addressed by the normative Annex A [VERIFY].
**Q10: B** — Alternative methods for determining preheat are addressed by the normative Annex B [VERIFY].
**Q11: C** — UT unit qualification and calibration against approved reference blocks is addressed by the normative Annex G [VERIFY].
**Q12: D** — Sample welding forms are provided in the informative Annex J, for reference rather than as a binding requirement [VERIFY].
**Q13: A** — Defaulting to whichever acceptance table was read most recently, without confirming the NDE method stated, is the classic Table 8.1/Table 8.2 wrong-table swap inside Clause 8 [VERIFY].
**Q14: B** — Reading Table 5.8 (preheat, Clause 5) instead of Table 7.7 (minimum fillet size, Clause 7) is a wrong-table trap caused by both tables sharing a "value by thickness" shape [VERIFY].
**Q15: D** — Qualification-test RT criteria and production-weld RT criteria are not guaranteed to share one location within Clause 8, so substituting one for the other risks a wrong answer [VERIFY].
**Q16: D** — Confirming the scenario's stated unit system before opening the table, then confirming the header's unit before reading a value, is the correct defense against the imperial/SI trap [VERIFY].
**Q17: C** — The "D1.1M" designation denotes the metric companion content bound alongside the US customary content, making dual-unit tables and figures a real, common feature rather than an edge case [VERIFY].
**Q18: B** — Clause 4's design provisions branch depending on whether the structure is statically or cyclically loaded, so this classification must be resolved before opening any design table [VERIFY].
**Q19: C** — A tubular connection routes to Clause 10's tubular-specific provisions, which may modify or add to the general non-tubular provisions found elsewhere [VERIFY].
**Q20: D** — An informative annex offers non-binding example or reference material; it does not carry a requirement the way a normative annex or numbered clause does [VERIFY].
**Q21: D** — A normative annex's content is binding, exactly as binding as content in a numbered clause, regardless of its location in an annex rather than a clause [VERIFY].
**Q22: C** — This is the documented pre-2020/post-2020 clause-numbering shift; the candidate must confirm the current code copy's own table of contents rather than trust an outdated prep sheet [VERIFY].
**Q23: C** — When an unusual condition falls outside the standard preheat table, the normative annex covering alternative preheat-determination methods is the correct next check [VERIFY].
**Q24: B** — Clause 10 carries tubular-specific provisions that may modify or add to Clause 6's general qualification provisions, so skipping that check risks a wrong answer [VERIFY].
**Q25: B** — The annex written for statically loaded structures is the correct target for a statically loaded scenario; using the cyclically loaded annex instead applies the wrong classification's requirement [VERIFY].
**Q26: A** — Table 5.8 remains the correct table for an SI-stated preheat scenario, but the SI-unit values or column must be confirmed before reading, rather than defaulting to the inch presentation [VERIFY].
**Q27: D** — Determining whether the weld is a qualification test weld or a production weld comes first, since that determines which RT acceptance-criteria location applies, before that specific location is read [VERIFY].
**Q28: A** — A specific welder's qualified range, based on completed test results, is found in Clause 6's essential-variable tables applied to that welder's own test data [VERIFY].
**Q29: A** — Confirming the base metal/filler metal grouping in Tables 5.3-5.4 comes before reading Table 5.8, since Table 5.8 only applies once the combination is confirmed inside the prequalified envelope [VERIFY].
**Q30: B** — Annex G is normative and therefore binding; Annex J is informative and therefore not binding on its own — the printed label determines this, not the annex letter or general topic [VERIFY].
**Q31: A** — Table 8.2 remains correct for an SI-stated UT scenario, but the SI-unit presentation or column must be confirmed before a value is read [VERIFY].
**Q32: B** — Clause 8 contains separate, method-specific acceptance-criteria tables, so reading the wrong method's table produces a wrong-table error even though the clause itself was correctly identified [VERIFY].
**Q33: D** — The correct recovery is re-entering Clause 8's acceptance-criteria tables at Table 8.1 and confirming the table title matches visual before reading a new value [VERIFY].
**Q34: D** — The correct recovery is returning to Clause 10 to confirm whether a tubular-specific provision modifies or adds to the general Clause 6 result before finalizing an answer [VERIFY].
**Q35: A** — A minimum fillet weld size for a stated thickness bracket is found in Clause 7's fabrication tables at Table 7.7, in the row matching that bracket [VERIFY].
**Q36: C** — Applying the statically loaded flatness annex to a cyclically loaded scenario is the wrong load-classification annex for that structure [VERIFY].
**Q37: A** — Applying the cyclically loaded flatness annex to a statically loaded scenario is the wrong load-classification annex for that structure [VERIFY].
**Q38: C** — Whether an annex is labeled normative or informative is the single printed detail that decides whether its content can determine, rather than merely support, a scenario's answer [VERIFY].
**Q39: B** — Confirming the exact table title matches the scenario's actual question, rather than relying on clause and general neighborhood alone, is the most reliable defense against a wrong-table trap [VERIFY].
**Q40: D** — Checking the table of contents in the exact code copy in front of the candidate, before relying on any clause number from any source, is the single best defense against the edition-numbering trap [VERIFY].

\newpage
