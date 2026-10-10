<!-- drafting-notes
Ch 2: Code Anatomy — the universal, code-agnostic parts of a welding code (clauses,
sub-clauses, annexes, tables, figures, definitions, commentary, numbering hierarchy,
cross-references, TOC vs index). This chapter teaches the SHAPE of a welding code in
general terms only. No AWS D1.1, API 1104, A2.4, A3.0, or ASME text is reproduced or
paraphrased anywhere — no clause reads, no sentence-level content from any real code.
No real clause/table/figure NUMBERS from D1.1 or API 1104 are cited in this chapter;
those begin in the Part 3/4 tracks, each individually [VERIFY]-tagged there. All
structural facts here (how numbering hierarchies work, normative vs informative annex
status, TOC-vs-index tradeoffs) describe how welding codes are conventionally organized
as a document type, not a claim about a specific code's exact table of contents — so
none of it requires [VERIFY] under BOOK3-DRAFTING-CONVENTIONS.md (that tag is reserved
for real, code-specific, unconfirmed facts). No "shall be"/"shall not" code language is
used anywhere in this chapter. 30 drill Qs, correct-answer spread: A×7, B×8, C×8, D×7 —
every letter used, no letter exceeds 27%. Comment stripped at build.

2026-09-24 count-overclaim fix (whole-book: 535 -> 605 unique MCQ items + 65
flashcards = 670 unique practice items, 0 verbatim duplicate stems, so the cover's
"600 Practice Items" is now met on unique MCQ items alone). This file: Q31-Q40 appended (30 -> 40 items).
Every item written in this pass is either a Practice-Clause-Set item (invented content,
exempt from [VERIFY] per BOOK3-DRAFTING-CONVENTIONS.md) or a navigation-method item
asserting no real clause, table, figure, annex or edition — so no new [VERIFY] tag was
created and no real code text or paraphrase was introduced.
-->

\newpage

# Chapter 2 · Code Anatomy — The Universal Parts of a Welding Code

Every code book you might bring to Part C — structural, pipeline, pressure vessel,
whatever your industry uses — is built from the same handful of structural parts,
arranged the same general way. Learn the parts once, generically, and you can navigate
*any* code fast, including one you have never opened before. This chapter is the
skeleton. The two code-specific tracks later in this book (D1.1 and API 1104) hang real
locations on that skeleton. Nothing in this chapter names a real clause number or quotes
a real code sentence — it teaches the shape only.

## 2.1 Clauses and Sub-Clauses — the Numbering Hierarchy

**what it is.** A welding code is organized into numbered **clauses** (sometimes called
sections), each covering one broad topic — general requirements, qualification,
fabrication, inspection, and so on. Each clause breaks down into **sub-clauses**, and
sub-clauses often break down further into sub-sub-clauses. The numbering is almost
always decimal: a top-level clause might be "6," a sub-clause under it "6.3," and a
sub-sub-clause under that "6.3.2." The number of dots tells you how deep you are — more
dots means a narrower, more specific provision.

This hierarchy is not decoration. It is a map. A provision numbered with three levels of
decimal (X.Y.Z) sits *inside* the broader topic of X.Y, which sits inside the still
broader topic of X. When you see a cross-reference to a deep sub-clause, you already know
which top-level clause and which general topic it belongs to before you even turn a page.

**why it matters.** On a timed exam, guessing which top-level clause a scenario belongs
to — inspection, qualification, fabrication — is the single fastest way to narrow a
100-plus-page book down to a 10-page neighborhood. Candidates who don't understand the
hierarchy flip pages randomly; candidates who do jump straight to the right
neighborhood, then narrow inside it.

**on the test.** Expect questions that describe a real-world scenario and ask which
*type* of clause would govern it — not the exact number, but the category (a
qualification question, an inspection-criteria question, a fabrication-tolerance
question). Recognizing the category is the first navigation move, before you touch the
table of contents.

**memory hook.** **More dots, narrower spot — the decimal count tells you how deep
you've drilled.**

## 2.2 Annexes — Normative vs. Informative

**what it is.** Most welding codes carry one or more **annexes** (sometimes called
appendices) at the back of the book, after the numbered clauses. Annexes fall into two
categories that matter enormously for how you use them:

- A **normative annex** carries requirements the same way a main clause does — it is
  part of what a fabrication or inspection must satisfy. Skipping a normative annex
  because it's "just an appendix" is a real error.
- An **informative annex** (sometimes labeled "non-mandatory" or "for reference only")
  provides background, guidance, commentary, or example material. It explains or
  illustrates but does not itself impose a requirement.

A code book will typically state, near the front of each annex or in its front matter,
whether that annex is normative or informative. That label is the single most important
thing to check before you rely on anything inside an annex.

**why it matters.** An exam scenario that hinges on annex content is testing whether you
know the difference. Treating informative guidance as a binding requirement — or worse,
skipping a normative annex because it "felt optional" — produces a wrong answer even when
you found the right page.

**on the test.** When a question references material located in an annex, the first
thing to determine is which type of annex it is. That single fact often decides whether
the material you found actually governs the scenario.

**memory hook.** **Normative binds, informative explains — check the label before you
trust the page.**

## 2.3 Tables — the Fastest Lookups in the Book

**what it is.** A **table** presents values — dimensions, ranges, categories, limits —
in rows and columns rather than in narrative sentences. Tables are numbered separately
from clauses (often "Table 4.1" rather than continuing the clause's decimal chain), and
a table is usually paired with the clause that introduces or governs it. The clause text
tells you *when* and *how* to use the table; the table itself gives you the *value*.

Reading a table correctly means identifying the right row (usually a category, size, or
condition) and the right column (usually a parameter or limit), then reading the cell
where they intersect. Some tables have footnotes attached to specific cells or headers —
those footnotes can change how a value applies and are easy to miss under time pressure.

**why it matters.** Tables are often the fastest possible lookup in a welding code,
because the answer is a single cell rather than a paragraph you have to parse. But a
misread row or column produces a confident, fast, and completely wrong answer — which is
worse on a timed exam than a slow correct one.

**on the test.** Expect scenarios that give you two or three parameters (a thickness, a
process, a joint type, for example) and ask you to find the governing table and read the
correct cell. Practice identifying row and column headers before scanning for the value —
scanning first is how footnotes get missed.

**memory hook.** **Row, then column, then footnote — read the table in that order, every
time.**

## 2.4 Figures — What They Show and What They Don't

**what it is.** A **figure** is a drawing or diagram — a joint configuration, a
groove-preparation profile, a symbol reference, a measurement point — placed near the
clause it illustrates. Figures are numbered on their own sequence, similar to tables, and
usually referenced by number from the clause text ("see Figure X").

Figures typically show *shape* and *labeled dimensions or reference points* — where a
measurement is taken from, how a joint is prepared, what a symbol looks like. They
generally do not carry acceptance limits by themselves; the limit values usually live in
a nearby table or in the clause text, with the figure showing where to apply them.

**why it matters.** A candidate who finds the right figure but stops there — without
also finding the table or clause that supplies the actual limit — has found half the
answer. Figures orient you; they rarely complete the lookup alone.

**on the test.** When a scenario references a joint configuration or a measurement
point, expect the figure to show you *where* on the joint the measurement applies and a
nearby table or clause to show you the *limit*. Treat a figure reference as a signpost
to the rest of the answer, not the answer itself.

**memory hook.** **The figure shows you where to look — the table or clause tells you
what's allowed there.**

## 2.5 Definitions — the Section That Changes Every Other Answer

**what it is.** Nearly every welding code opens (or carries in an early clause or annex)
a dedicated **definitions** section — a list of terms used throughout the book, each
given a precise, code-specific meaning. A term that sounds like everyday English —
"defect," "discontinuity," "qualified," "essential" — often carries a narrower or
different meaning inside the code than it does in ordinary shop talk.

**why it matters.** Exam scenarios are written using the code's own vocabulary on
purpose. If you answer using the everyday meaning of a term instead of the code's
defined meaning, you can misidentify which clause governs the scenario entirely — before
you've even opened a table. The definitions section is not background reading; it is
load-bearing for every other lookup in the book.

**on the test.** When a scenario hinges on a term that could be read two ways, check the
definitions section first. A five-second definitions check can save minutes of searching
in the wrong clause.

**memory hook.** **The code's dictionary overrules the shop floor's — check the
definition before you trust the term.**

## 2.6 Commentary — Guidance That Explains, Not Requires

**what it is.** Some welding codes include **commentary** — explanatory text, often set
apart visually (a different typeface, a shaded box, or a separate section) from the
numbered clause text it accompanies. Commentary explains the reasoning behind a
requirement, offers examples, or gives historical context for why a provision exists the
way it does.

Commentary is a close cousin of an informative annex: it exists to help you understand
and apply the requirement correctly, but it is not itself the requirement. The binding
provision is in the numbered clause; the commentary sits beside it as a teaching aid.

**why it matters.** Commentary can be genuinely useful for understanding *why* a
provision exists — which helps you apply it correctly to an unusual scenario. But an
exam answer sourced from commentary alone, without checking the actual numbered
provision, risks missing something the binding clause says that the commentary
simplified or left out.

**on the test.** If you find commentary that seems to answer a question, glance at the
adjacent numbered clause before finalizing your answer — the commentary is there to
support the clause, not replace it as your source.

**memory hook.** **Commentary explains the why — the numbered clause is still the
what.**

## 2.7 Reading a Cross-Reference

**what it is.** A **cross-reference** is a pointer inside the code text that sends you
to another clause, table, figure, or annex — phrased something like "see [location]" or
"as specified in [location]." Cross-references are how a code avoids repeating the same
requirement in multiple places: instead of restating a value, the text points you to
where that value actually lives.

Following a cross-reference correctly means treating the destination as part of the
same answer, not a separate, optional detour. A scenario answered from the first clause
you land on, while ignoring a cross-reference inside it, is frequently an incomplete —
and therefore wrong — answer.

**why it matters.** Codes are cross-referenced deliberately to keep a single value
consistent across many uses. Skipping a cross-reference risks applying an outdated,
generic, or wrong value instead of the one the code actually intends for your specific
scenario.

**on the test.** Treat every "see [location]" you encounter as a required stop, not a
suggestion. Budget time for at least one hop past the first clause you land on — many
Part C scenarios are built specifically to test whether you follow the reference through
to the end.

**memory hook.** **"See [location]" means go there — the answer isn't finished until you
do.**

## 2.8 Table of Contents vs. Index — Choosing the Right Tool

**what it is.** A welding code offers two different navigation tools, and they are not
interchangeable:

- The **table of contents (TOC)** lists clauses and sub-clauses in the order they
  appear in the book, by number and title. It is organized by the book's own structure.
- The **index** lists terms alphabetically, each pointing to the page or clause number
  where that term is discussed. It is organized by vocabulary, not by structure.

Use the TOC when you already know which broad topic or clause governs your scenario —
you jump straight to that clause's location in the structure. Use the index when you
know the *term* the scenario is built around but are not sure which clause covers it —
you look up the word and let the index tell you where it lives.

**why it matters.** Reaching for the wrong tool wastes time. Flipping through the TOC
hunting for an unfamiliar term is slow; searching the index for a broad topic you already
know the clause number for is an unnecessary detour. Matching the tool to the situation
is a navigation-speed skill in its own right.

**on the test.** If a scenario names a specific term you don't recognize as a clause
title, go to the index first. If a scenario clearly describes a broad topic you already
associate with a clause number, skip the index and go straight to that clause via the
TOC or your own tabs (covered in the next chapter).

**memory hook.** **Know the topic, use the TOC. Know the word, use the index.**

\newpage

## Chapter 2 Drill

**Q1.** In a welding code's clause numbering, what does a provision numbered with three
decimal levels (for example, X.Y.Z) tell you compared to one numbered with a single
level (X)?
A. Nothing — decimal depth has no relationship to how broad or narrow a provision is
B. It is a narrower, more specific provision nested inside the broader topic of X.Y, which itself sits inside X
C. It is an informative note rather than a binding requirement
D. It belongs to a different top-level clause entirely, unrelated to X

**Q2.** A candidate is scanning a code and sees a cross-reference land them on a clause
numbered with two decimal levels. What is the fastest way to know the general topic area
that clause belongs to, without reading it end to end?
A. Read the entire clause from its first sentence to its last
B. Assume it belongs to whichever annex is closest in the book
C. Check the index for a term that matches the clause number
D. Look at the top-level clause number it is nested under, which identifies the broad topic

**Q3.** What distinguishes a normative annex from an informative annex?
A. A normative annex is always shorter than an informative annex
B. A normative annex only contains tables, while an informative annex only contains figures
C. A normative annex carries requirements the same way a main clause does; an informative annex provides background or guidance without imposing a requirement
D. There is no meaningful distinction — both types are optional reading

**Q4.** Before relying on content inside an annex to answer a scenario, what should a
candidate check first?
A. Whether the annex is normative or informative, since that determines whether it binds the scenario
B. Whether the annex appears before or after the definitions section
C. Whether the annex contains any figures
D. Whether the annex is longer than ten pages

**Q5.** A code table is paired with the clause that introduces it. What is the general
division of labor between the clause text and the table?
A. The table gives narrative explanation; the clause gives the numeric value
B. The clause only repeats what the table already states, with no added guidance
C. Tables and clauses never relate to each other in a welding code
D. The clause text explains when and how to use the table; the table supplies the specific value

**Q6.** When reading a table to find a specific value, what is the recommended order of
operations?
A. Scan for the value first, then confirm the row and column afterward
B. Read every footnote in the table before locating the row or column
C. Identify the correct row, then the correct column, then check for any footnote that modifies the cell
D. Read the clause text only and skip the table entirely, since values are usually restated there

**Q7.** What is most likely to cause a fast but wrong table lookup under time pressure?
A. Missing a footnote attached to a specific cell or header that changes how the value applies
B. Checking whether the annex containing the table is normative
C. Reading the table's title before scanning rows
D. Using the index instead of the table of contents to find the table

**Q8.** In general, what does a figure in a welding code typically show?
A. A complete acceptance limit with no need to consult any other part of the code
B. Shape and labeled dimensions or reference points, such as where a measurement is taken
C. A restatement of the definitions section in picture form
D. Only historical or non-technical background information

**Q9.** A candidate locates the figure referenced in a scenario but finds no acceptance
limit stated on the figure itself. What should the candidate do next?
A. Assume there is no limit and treat any measurement as acceptable
B. Discard the figure as irrelevant to the scenario
C. Search a different annex entirely, since figures never pair with limits
D. Look for a nearby table or clause that supplies the limit value the figure is illustrating

**Q10.** Why does the chapter describe a figure reference as "a signpost, not the
answer itself"?
A. Because figures typically show where to look, while a nearby table or clause typically supplies what is allowed there
B. Because figures are always located in informative annexes
C. Because figures cannot be numbered the same way clauses are
D. Because figures are optional reading on the exam

**Q11.** Why does a welding code include a dedicated definitions section?
A. To provide light reading unrelated to the technical clauses
B. Because ordinary shop-floor meanings of technical terms always match the code's intended meaning
C. It is required only in codes that have no annexes
D. To give a precise, code-specific meaning to terms that might otherwise be read using their everyday meaning

**Q12.** A scenario uses a term that could plausibly be read two different ways. What
should a candidate check before selecting which clause governs the scenario?
A. The definitions section, to confirm the code's specific meaning of that term
B. The longest clause in the book, on the assumption it is the most authoritative
C. The figure list, since figures always resolve ambiguous terms
D. The front-matter disclaimer page

**Q13.** Why does the chapter call the definitions section "load-bearing for every other
lookup in the book"?
A. Because it is always the longest section in a welding code
B. Because misreading a defined term can send a candidate to the wrong clause before any table or figure is even opened
C. Because definitions sections are always located in a normative annex
D. Because the definitions section replaces the need for a table of contents

**Q14.** What is the relationship between commentary text and the numbered clause it
accompanies?
A. Commentary and the numbered clause are functionally identical and interchangeable
B. Commentary replaces the numbered clause whenever the two appear to conflict
C. Commentary explains the reasoning or context behind a requirement, but the numbered clause remains the binding provision
D. Commentary is only used in tables, never near clause text

**Q15.** A candidate finds commentary that appears to answer a scenario. What is the
recommended next step before finalizing the answer?
A. Stop there, since commentary is written specifically to answer exam questions
B. Check the adjacent numbered clause, since the commentary supports the clause rather than replacing it as the source
C. Ignore the commentary entirely and search a completely unrelated clause
D. Report the commentary as an error, since codes should not contain explanatory text

**Q16.** What is the purpose of a cross-reference inside a code's clause text?
A. To repeat the same requirement in full at every location it applies
B. To mark which figures are optional
C. To indicate that the current clause is informative rather than normative
D. To point the reader to another location where a value or requirement actually lives, avoiding repetition

**Q17.** A candidate reads a clause, finds a cross-reference to another location, but
answers the scenario using only the first clause without following the reference. What
is the risk of this approach?
A. There is no risk, since cross-references are always optional suggestions
B. The candidate may apply an outdated, generic, or incorrect value instead of the one the cross-reference points to
C. The candidate will automatically fail Part A of the exam as well
D. Cross-references only appear in informative annexes, so this scenario would not occur

**Q18.** According to the chapter, how should a candidate treat a "see [location]"
cross-reference during a timed lookup?
A. As an optional aside that can be skipped if time is short
B. As a note relevant only to Part B specimen measurements
C. As a required stop — the answer isn't complete until the reference is followed
D. As a signal that the current clause is normative rather than informative

**Q19.** What distinguishes a table of contents (TOC) from an index in a welding code?
A. The TOC lists clauses in the book's structural order; the index lists terms alphabetically by vocabulary
B. The index only appears in informative annexes
C. The TOC and the index always point to identical page numbers
D. The TOC is organized alphabetically; the index follows the book's clause structure

**Q20.** A candidate already knows the broad topic and approximate clause number that
governs a scenario. Which navigation tool is the fastest choice?
A. The definitions section
B. The index
C. The table of contents, or the candidate's own tabs, to jump straight to that location
D. A cross-reference search starting from an unrelated annex

**Q21.** A candidate recognizes a specific term in a scenario but does not know which
clause discusses it. Which navigation tool is the fastest choice?
A. The index, since it is organized by vocabulary and points directly to where the term is discussed
B. The table of contents, since it lists every term used in the code
C. A random annex, chosen because annexes tend to define more terms than clauses
D. The table of contents' page-number column

**Q22.** Why does the chapter warn against using the index to search for a broad topic
the candidate can already associate with a clause number?
A. Because indexes are always inaccurate in welding codes
B. Because broad topics are never indexed at all
C. Because the index does not exist in most welding codes
D. Because it wastes time on an unnecessary detour when the table of contents or tabs would reach the same clause faster

**Q23.** A scenario describes a groove-preparation shape and asks which measurement
point applies. Which code element is most directly designed to show that shape and its
labeled reference points?
A. The definitions section
B. The front-matter disclaimer
C. A figure numbered on its own sequence and referenced from the relevant clause
D. The index alone, without consulting any figure

**Q24.** A candidate finds a table cell that appears to answer a scenario, but a small
superscript symbol sits next to the value in that cell. What does the chapter say this
symbol most likely signals?
A. That the value is informative only and can be disregarded
B. That the cell belongs to a different table entirely
C. A misprint that should be ignored
D. A footnote that may change how the value applies and must be checked before finalizing the answer

**Q25.** Which best summarizes the general division of the code's back matter between
normative and informative annexes?
A. Every annex in every welding code is automatically normative
B. A normative annex functions as a binding requirement; an informative annex offers guidance or reference material without binding force
C. Every annex in every welding code is automatically informative
D. Annexes are never labeled either way, so the distinction cannot be determined

**Q26.** A scenario hinges on the meaning of the word "qualified." Where should a
candidate look first to confirm the code's intended meaning?
A. The nearest figure to the scenario's topic
B. The table of contents
C. The definitions section
D. The commentary attached to an unrelated clause

**Q27.** What is the main practical difference between commentary and an informative
annex, as this chapter frames them?
A. Commentary is placed near the specific clause it explains, while an informative annex is a separate, longer section — but both function as explanatory, non-binding material
B. Commentary is always longer than an informative annex
C. Informative annexes are binding while commentary is never binding
D. There is no functional similarity between the two at all

**Q28.** A candidate is under time pressure and skips checking whether an annex is
normative or informative before applying its content. What is the most likely
consequence described in this chapter?
A. No consequence — annex type never affects whether an exam answer is correct
B. The candidate may treat non-binding guidance as a requirement, or skip a binding requirement thinking it was optional, either of which produces a wrong answer
C. The exam automatically flags annex-based answers for manual review
D. The candidate's Part B score is affected instead of Part C

**Q29.** Why does the chapter describe the numbering hierarchy (clause, sub-clause,
sub-sub-clause) as a "map" rather than just an organizational habit?
A. Because it has no bearing on how quickly a candidate can narrow down a search
B. Because the depth of the decimal numbering tells a reader how specific a provision is and which broader topic it nests inside, narrowing the search fast
C. Because every code uses a completely different numbering system with no shared pattern
D. Because only figures use decimal numbering, not clauses

**Q30.** Put in the correct order, which sequence best reflects the fastest general
lookup path this chapter recommends when a candidate recognizes the broad topic of a
scenario immediately?
A. Index first, then definitions, then a randomly chosen table
B. Read the entire book start to finish, then answer
C. Identify the governing topic/clause area, jump there via the TOC or tabs, then follow any cross-reference to the table or figure that supplies the actual value
D. Open the informative annex first, then work backward toward the clause text

**Q31.** A candidate is reading a provision numbered three levels deep and needs the
broader requirement that frames it. Where do they read next?
A. Upward through the two shallower levels, since each one frames the level nested inside it
B. Downward into the next level of decimal detail, since deeper levels restate the broader rule
C. Into the index, under the first digit of the number
D. Into the nearest informative annex

**Q32.** Two tables inside the same clause both return a value keyed to thickness, but
only one of them also requires a material category. A scenario supplies both a thickness
and a category. What does that tell the candidate?
A. Either table may be used, since both are keyed to thickness
B. The table requiring fewer inputs is faster and therefore the correct choice
C. The extra detail is a signal about which table the scenario expects — but the table's own title, not the number of inputs, is what confirms the match
D. The category can be ignored once the thickness row has been located

**Q33.** A candidate finds a figure whose drawn shape matches the scenario's joint, but
whose caption names a measurement point the scenario never mentions. What is the correct
reading?
A. The figure governs, because the shape matched
B. The figure is misprinted and should be disregarded
C. The scenario cannot be answered from any figure
D. A shape match alone is not enough — the labeled point has to match what the scenario asks about before the figure is used

**Q34.** Why can a code's definitions section change the answer to a question that never
mentions a definition at all?
A. Because definitions sections carry the acceptance tables
B. Because a defined term used inside a clause carries the code's meaning rather than everyday shop-floor usage, and that can change which clause governs
C. Because definitions are numbered last and therefore override earlier clauses
D. Because a definitions section restates every requirement in plainer words

**Q35.** A candidate reads a passage that explains why a requirement exists and what
problem it prevents, but that states no requirement of its own. What have they most
likely found?
A. Commentary — explanatory material supporting the adjacent numbered clause without replacing it
B. A normative annex
C. A definitions entry
D. A table footnote

**Q36.** A clause resolves its requirement by pointing to a document outside the code
itself. What has to happen before that requirement can be applied?
A. Substitute the nearest comparable value found elsewhere inside the code
B. Treat the pointer as optional, since only the code itself is binding
C. Confirm which outside document the code actually recognizes, since the pointer — not the candidate's memory — decides which one applies
D. Skip the question, since an outside document is never on the desk

**Q37.** A candidate knows the exact term a scenario turns on but has no idea which
clause discusses it. Which tool is built for exactly that situation?
A. The table of contents, because it lists every term alphabetically
B. A table footnote
C. The nearest figure caption
D. The index, because it is organized around vocabulary and points to where a term is discussed

**Q38.** What does an annex's letter tell a candidate about whether its content is
binding?
A. Earlier letters are binding; later letters are reference only
B. Nothing — only the printed label, normative or informative, settles binding status
C. A lettered annex is always binding while a numbered appendix never is
D. The letter indicates how many tables the annex contains

**Q39.** A superscript symbol sits on one single cell of a table rather than on the
column header. What is the correct reading of that symbol's scope?
A. It modifies the entire column beneath the header
B. It modifies the entire table
C. It modifies only the marked cell, unless the note itself states a wider scope
D. It marks a value the code has withdrawn

**Q40.** A scenario could plausibly be answered from a clause, from a table, and from an
informative annex, all on the same topic. Which does the candidate apply, and why?
A. The clause and the table it points to, because an informative annex cannot impose a requirement
B. The informative annex, because it is written in plainer language
C. Whichever is reached first, because all three say the same thing
D. The table alone, because a table always overrides clause text

\newpage

### Answer key

**Q1: B** — Each added decimal level nests a narrower provision inside the broader topic above it; X.Y.Z sits inside X.Y, which sits inside X.
**Q2: D** — The top-level clause number a sub-clause is nested under identifies its broad topic without reading the full clause.
**Q3: C** — A normative annex carries binding requirements like a main clause; an informative annex provides background or guidance without imposing a requirement.
**Q4: A** — Checking normative-vs-informative status first determines whether the annex's content actually governs the scenario.
**Q5: D** — The clause text explains when and how to use a table; the table itself supplies the specific value.
**Q6: C** — Identify the row, then the column, then check for any footnote that might modify the cell — in that order.
**Q7: A** — A missed footnote attached to a cell or header is the classic cause of a fast, confident, and wrong table read.
**Q8: B** — Figures typically show shape and labeled dimensions or reference points, such as where a measurement is taken.
**Q9: D** — A figure usually signposts where to look; the actual limit typically lives in a nearby table or clause.
**Q10: A** — Figures orient the reader to where a measurement or feature applies; the table or clause supplies what is actually allowed there.
**Q11: D** — Definitions give code-specific meanings to terms that could otherwise be misread using everyday shop-floor usage.
**Q12: A** — Checking the definitions section resolves which meaning the code intends before committing to a clause.
**Q13: B** — Misreading a defined term can send a candidate into the wrong clause before any table or figure lookup even begins.
**Q14: C** — Commentary explains reasoning or context; the numbered clause remains the binding provision.
**Q15: B** — Check the adjacent numbered clause, since commentary is written to support it, not replace it as the authoritative source.
**Q16: D** — A cross-reference points to where a value or requirement actually lives, avoiding repeating it in multiple places.
**Q17: B** — Skipping the reference risks applying an outdated, generic, or incorrect value instead of the one the code intends for that scenario.
**Q18: C** — Treat every cross-reference as a required stop; the lookup is not complete until it is followed.
**Q19: A** — The TOC follows the book's own structural order; the index is organized alphabetically by vocabulary.
**Q20: C** — When the broad topic and clause area are already known, the TOC or personal tabs reach the location fastest.
**Q21: A** — The index is built around vocabulary and points directly to where an unfamiliar term is discussed.
**Q22: D** — Searching the index for a topic already tied to a known clause number is an unnecessary detour when the TOC or tabs are faster.
**Q23: C** — A figure, numbered on its own sequence and referenced from the relevant clause, is designed to show shape and labeled reference points.
**Q24: D** — A superscript symbol on a table value typically marks a footnote that may change how the value applies.
**Q25: B** — A normative annex functions as a binding requirement; an informative annex offers non-binding guidance or reference material.
**Q26: C** — The definitions section is the first place to confirm a code's intended, code-specific meaning of a term.
**Q27: A** — Commentary sits near the specific clause it explains, while an informative annex is a separate section — but both are explanatory and non-binding.
**Q28: B** — Skipping the normative/informative check risks either treating guidance as binding or skipping a real requirement — either produces a wrong answer.
**Q29: B** — Decimal depth signals specificity and nesting, letting a reader narrow a search fast without reading unrelated material.
**Q30: C** — Identify the governing topic, jump there via the TOC or tabs, then follow any cross-reference to the table or figure supplying the value — the fastest general path.
**Q31: A** — Each shallower decimal level frames the level nested inside it, so the broader requirement is read upward, never downward.
**Q32: C** — The scenario's extra detail hints at which table is intended, but only the table's own title confirms it.
**Q33: D** — A figure is matched on its labels, not its silhouette; the named point has to appear on the figure before it can be used.
**Q34: B** — A defined term carries the code's own meaning inside a clause, and that meaning can send the candidate to a different clause entirely.
**Q35: A** — Explanatory material that states no requirement of its own, sitting beside the clause it explains, is commentary.
**Q36: C** — A cross-reference to an outside document is a required stop; the code itself names which document applies.
**Q37: D** — The index is organized by vocabulary and is the right tool when the term is known but its location is not.
**Q38: B** — An annex letter carries no meaning about binding status; only the printed normative or informative label does.
**Q39: C** — A symbol attached to a single cell modifies that cell alone unless the note itself states otherwise.
**Q40: A** — The numbered clause and the table it points to carry the requirement; an informative annex can support an answer but cannot impose one.

\newpage
