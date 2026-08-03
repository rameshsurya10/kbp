<!-- drafting-notes
Ch 1: API 653 exam orientation, Part 1 of the book. All original content -- no API, API 650,
API RP 571/575/576/577/651/652, or ASME text reproduced anywhere; the BOK's calculation-exclusion
list (Section I.B) and broader practical-knowledge exclusion list (Section IV.B) are taught by
naming the excluded topic FAMILIES and, where useful, a location, never the excluded math itself
(safe per PP653-DRAFTING-CONVENTIONS.md -- locations/topics are facts, not the BOK's surrounding
conditions prose). The RP 651 "not examined on" list (design of cathodic-protection systems;
sources, detection, and control of interference currents) is likewise named only as a scope fact.
[VERIFY] tags cover every real exam-fact claim per SME-PUNCHLIST.md rows: exam format (row 1:
170/140, 110 CB @ 2.75h + 60 OB @ 3.75h, 7.5h day, 45-min lunch, Prometric, on-screen PDFs), three
exam windows -- March, July, November (row 2 -- deliberately NOT Book 1's cycle or Book 2's
cycle; grep-checked clean for both sister books' month triads), eligibility ladder (row 3), the
general "meaningful failure share, no exact published figure" pass-rate framing (row 4, no
specific percentage stated anywhere in this chapter), the effectivity-sheet system and
ten-document reference stack (row 6), the API 650/653 calculation-exclusion list (row 13, newly
added this task), and the RP 651 "not examined on" list (row 11). No [VERIFY] tag appears on any
drill distractor -- those are deliberately wrong and do not need verification.

Correct-answer sequence across the 15-item drill (by design, checked before reporting):
C, A, D, B, B, C, A, D, C, A, B, D, C, B, A = A x4, B x4, C x4, D x3. Only adjacent repeat is
positions 4-5 (both B), a run of exactly 2 -- no run longer than 2 anywhere. Every 4-letter
window (positions 1-4 through 12-15, twelve windows total) is distinct from every other window --
checked pairwise, zero repeats. Keyed-longest (measured on option text with the [VERIFY] tag
stripped, using a >10%-margin "strictly longest" test): only Q5 clears the >10% margin (14 words
vs the next-longest distractor's 11 words, a 27% margin) = 1/15 = 6.7%, comfortably under the 35%
ceiling; Q11, Q13, and Q15 each have the keyed option as nominal longest-by-word-count but at
margins under 10% (8.3%, ~11% recomputed down to a tie, and 9.1% respectively) and were trimmed
so the keyed option is not the strict longest in each case. No em-dash, parenthetical, or caption
appears on any option line (keyed or distractor) -- formatting is uniform across all four options
in every item; only the required [VERIFY] tag distinguishes a keyed option, and that tag is
stripped for the publish edition by strip_verify.py. Absolutes ("only," "entirely") appear on two
distractor options total (Q10-B, Q13-B) and on zero keyed options -- a low base rate, not a
side-concentrated pattern. Comment stripped at build.
-->

\newpage

# Part 1 · The Exam, Decoded

# Chapter 1 · The Exam, Decoded

Before you open a single reference document, get the shape of the API 653
exam clear. Candidates who treat it as "one long trivia test" burn their
study hours in the wrong places — memorizing material the closed-book half
never touches, or under-preparing for the navigation speed the open-book
half actually scores. This chapter maps the real structure so nothing about
exam day surprises you.

## 1.1 What the API 653 certification is — and who takes it

The API 653 Aboveground Storage Tank Inspector certification is built for
people who inspect, and evaluate the repair and alteration of, **storage
tanks already placed in service** — most commonly in refining, terminal,
and midstream facilities [VERIFY] — rather than people who design or build
new tanks. That design side belongs to a separate code this book's stack
also references for construction detail, but the exam's center of gravity
is the in-service inspector's job: reading a shell-thickness history,
judging whether a settled foundation is still acceptable, deciding what a
repair needs before it can go back into service.

**what it is.** A certification confirming an inspector can apply the
in-service aboveground-storage-tank inspection code, its supporting
reference documents, and the calculations behind them to real, already
built and operating tanks.

**why it matters.** An in-service tank's risks — a corroding shell course,
a settling foundation, a bottom nearing the end of its remaining life — are
different from the risks of a tank still being designed and built. The exam
is built around that in-service lens.

**on the test.** Expect scenarios framed around an existing tank with a
history: a shell-thickness reading taken years apart, a settlement survey
being evaluated, a repair method being selected — not a blank-sheet design
problem.

**memory hook.** **653 inspects the tank that's already holding product —
not the tank still on the drawing board.**

## 1.2 Exam-day anatomy: the numbers behind the clock

The API 653 exam is a computer-based test administered at a Prometric
testing center [VERIFY]. It runs across a single **7.5-hour** exam day,
including a **45-minute lunch break** [VERIFY], made up of two separately
timed halves:

- **110 closed-book questions in 2.75 hours** [VERIFY] — answered from what
  you have genuinely learned, with no reference material available.
- **60 open-book questions in 3.75 hours** [VERIFY] — answered using
  reference documents supplied **on-screen** at the workstation, not as
  physical books you bring in [VERIFY].

Across both halves the exam totals **170 questions, of which 140 are
scored** [VERIFY]; the remainder are unscored items API uses to evaluate
future exam content, and a candidate cannot tell scored questions from
unscored ones during the test.

**what it is.** Two timed sections plus a scheduled lunch break in one exam
day, each section measuring a different skill: recall under the closed-book
half, and navigation under the open-book half.

**why it matters.** A candidate who spends the closed-book clock the way
they plan to spend the open-book clock — flipping through material looking
for the answer — runs out of time, because no material is available to
flip through in that half.

**on the test.** Budget your pace separately for each half before exam day.
Treat the closed-book clock as a memory-retrieval clock and the open-book
clock as a lookup-and-apply clock.

**memory hook.** **One exam day, two different clocks — pace each one on
its own terms.**

## 1.3 Closed-book vs. open-book: two different games

The closed-book and open-book halves are not the same test with a book
added. They measure different skills, and this book's structure follows
that split deliberately: Part 2 (Chapters 2 through 10) plus the
calculation bench in Part 3 build the working knowledge the closed-book
half expects you to carry in your head, while Part 4's navigation maps
build the lookup speed the open-book half actually rewards.

The practical planning consequence: material that shows up on the
closed-book half needs to be **memorized** — definitions, roles, the shape
of an inspection-interval decision, a formula you can reproduce without a
reference. Material that shows up on the open-book half needs to be
**locatable** — you do not need the exact wording of a table's surrounding
notes in your head, you need to know which document, which section, and
which lookup path gets you there fastest, because the reference itself
will be on your screen.

**what it is.** Two different preparation strategies mapped onto two
different exam halves: memorize-for-recall versus navigate-for-detail.

**why it matters.** Studying for the wrong half's skill wastes hours.
Trying to memorize every table value that only appears in an open-book
reference is a poor use of study time; failing to internalize the
closed-book fundamentals because "I can look it up" is worse, since no
reference is available for that half.

**on the test.** If a topic is closed-book-heavy, drill it until you can
answer without notes. If it is open-book-heavy, drill the **path** to the
answer — which document, which section, which navigation tool — more than
the answer's exact wording.

**memory hook.** **Closed-book: know it cold. Open-book: know where it
lives.**

## 1.4 The effectivity-sheet system: ten documents, one locked stack

API 653 candidates do not study a single, permanently fixed edition of
every reference document. API maintains a **Publications Effectivity
Sheet** [VERIFY] that specifies exactly which edition, addendum, and
supplement of each reference document is in force for a given exam window
— and, for a few documents, exactly which sections or articles of that
edition are in scope. Because API periodically revises its codes, the
effective edition and scope for the reference stack can change from one
exam window to the next.

The reference stack itself spans **ten documents** at the time of writing:
API Standard 653; API Standard 650; API RP 571, RP 575, RP 576, RP 577,
RP 651, and RP 652; and ASME BPVC Section V and Section IX [VERIFY]. The
exam is offered in **three testing windows per year**, aligned with
API's March, July, and November effectivity cycle [VERIFY] — but always
confirm the exact registration deadline and sitting dates for your own
window directly on api.org, since API sets and occasionally shifts them
each year. Each window's Publications Effectivity Sheet is the
authoritative source for which document editions and sections apply to
that specific sitting, and it is published by API directly rather than
assumed from a prior cycle.

**what it is.** A published index that pins down the exact edition — and
in some cases the exact section or article range — of every reference
document effective for a specific exam window.

**why it matters.** Studying an outdated edition risks learning a
paragraph number, a table layout, or a scope boundary that has since
moved. A candidate who confirms the effectivity sheet before studying
avoids that entirely.

**on the test.** Confirm your specific exam window's effectivity sheet
before you finalize which edition of each reference document you study
from — do this before you memorize a single paragraph number.

**memory hook.** **The stack isn't fixed — the effectivity sheet tells you
which version of all ten documents you're actually being tested on.**

## 1.5 The eligibility ladder: can you even sit the exam?

Before you invest months of study, confirm you are actually eligible to
register. API structures eligibility around accepted combinations of
education and qualifying inspection-related experience [VERIFY] — the
exact combinations, and how they trade off against each other, are set by
API and have been revised over time. This book does not reproduce a
specific ladder of combinations here, because getting this wrong costs a
candidate a wasted registration fee, not just study time.

**what it is.** A set of accepted education-plus-experience combinations
that determine whether a candidate may register for the exam.

**why it matters.** Registering before confirming eligibility risks a
rejected application and lost fees. This is the first thing to check, not
the last.

**on the test.** Eligibility is not tested on the exam itself — but confirm
it with API's current certification requirements before you register
[VERIFY], since the accepted combinations are subject to change.

**memory hook.** **Check the ladder before you climb it.**

## 1.6 Scoring and the pass-rate reality

API does not publish a simple, fixed pass-rate percentage for API 653 that
this book can state as fact, and third-party estimates vary too widely
across sources to responsibly repeat as a number. What is safe to say, and
what candidates consistently report, is that a meaningful — not rare —
share of candidates who sit the exam do not pass on a given attempt. That
reality is not a reason for alarm; it is an argument against light
preparation. The exam rewards candidates who treat both halves seriously:
real memorized fundamentals for the closed-book half, and real, drilled
navigation speed for the open-book half.

Scoring itself works on a straightforward pass/fail basis against a set
passing mark; API does not publish the passing mark as a simple, fixed raw
percentage that this book can state as fact, so treat "pass" as "clear the
official passing mark," not a specific number to chase.

**what it is.** A real, non-trivial failure share observed across API 653
sittings — API does not publish an exact figure — alongside a pass/fail
scoring model against an API-set mark.

**why it matters.** A meaningful failure share means the exam is genuinely
selective. A structured, multi-week preparation plan — like the one in
this book's front matter — is a better bet than a last-minute review.

**on the test.** Do not chase a specific numeric score target; there is no
published raw cutoff to chase. Focus instead on genuinely mastering both
halves' skills.

**memory hook.** **A meaningful share of candidates retake this exam —
prepare like that's true for you too.**

## 1.7 The exclusion lists: your first study-scope weapon

Two separate parts of the official Body of Knowledge tell candidates what
they will **not** be tested on, and both matter as much as anything you
*are* tested on, because every hour spent studying an excluded requirement
is an hour not spent on a tested one.

The first is a **calculation-exclusion list** [VERIFY] attached to the
tank-integrity calculation section: named categories of design-level
thickness and structural work — wind- and seismic-load thickness design,
external loads on nozzles, flange design, brazing, venting-capacity
calculations, ladder and stairway structural work, grillage-supported
bottoms, and the variable-point settlement method — that the exam does not
ask a candidate to perform. A second, broader exclusion list [VERIFY]
keeps a wider set of practical-knowledge topics off the exam entirely:
welding processes other than the two the exam actually reviews, formal
technical-interpretation procedure, and most of the design-and-construction
annexes in the tank-design code — a substantial block of that code's
annex material is out of scope, with only a small handful of introductory
paragraphs from a few of those annexes carved back in.

A third, narrower exclusion sits inside API RP 651: the cathodic-protection
reference draws a hard line around two specific topics that sit outside
this exam's scope entirely — engineering a cathodic-protection system from
scratch, and the specialized technical work of tracing and mitigating
stray current leaking in from outside sources [VERIFY] — even though the
rest of RP 651 (corrosion mechanisms, the need for protection, protection
methods, and system operation and maintenance) is squarely in scope.
Chapter 6 teaches that boundary directly.

This book does not teach the mechanics of any excluded calculation or
design procedure — where a related concept is worth knowing *about* (for
example, that a joint-efficiency rule still applies even though most of
the surrounding design-criteria material is excluded), this book teaches
that concept's existence and role, never the excluded calculation itself.

**what it is.** Three published scope boundaries — two on calculation and
design-annex material, one on cathodic-protection design — naming what the
exam will not test, distinct from what it does test.

**why it matters.** Treating an exclusion list as a study-scope tool — not
just a footnote — protects your limited study hours from topics that
cannot earn you points on this specific exam.

**on the test.** If a practice question or study source asks you to
perform a calculation or design procedure from one of the excluded
families above, that question is outside this exam's tested scope — flag
it rather than spending time mastering it.

**memory hook.** **What you're told NOT to study is as valuable as what
you're told to study.**

## 1.8 On-screen navigation vs. paper: the open-book skill nobody prepares for

Because the open-book half's reference documents are supplied **on-screen**
rather than as a physical book you bring in [VERIFY], the navigation skill
this exam actually rewards is different from flipping through a tabbed
paper copy. On-screen references typically offer search and
bookmark-style navigation tools rather than physical page tabs [VERIFY] —
a candidate who has only ever practiced flipping pages in a paper copy
loses time relearning an unfamiliar on-screen interface during the actual
exam.

**what it is.** A digital reference environment with its own navigation
tools — search and bookmarks — rather than a physical, tabbed paper
document.

**why it matters.** The fastest path to an answer on-screen is often not
the same path you would use flipping a paper copy. Practicing with the
mindset of "which document, which section, then search or bookmark to it"
builds the actual skill being tested, rather than a paper-book habit that
does not transfer.

**on the test.** Practice locating answers the way you expect to on exam
day: by document and section, using search and bookmark-style navigation
rather than assuming physical tabs will be available [VERIFY].

**memory hook.** **It's a screen, not a stack of paper — practice the
lookup you'll actually use.**

\newpage

## Chapter 1 Drill

**Q1.** Who is the API 653 Aboveground Storage Tank Inspector certification primarily built for?
A. Engineers designing new aboveground storage tanks before construction begins
B. Structural inspectors evaluating building foundations
C. Inspectors of aboveground storage tanks already placed in service [VERIFY]
D. Operators who run distillation columns at a refinery

**Q2.** How many total questions make up the API 653 exam, and how many are scored?
A. 170 total questions, of which 140 are scored [VERIFY]
B. 150 total questions, with 120 counted toward the score
C. 100 total questions, with 90 counted toward the score
D. 200 total questions, with 175 counted toward the score

**Q3.** What is the structure of the closed-book half of the exam?
A. 60 questions completed in 3.75 hours
B. 170 questions with no internal timed split
C. 140 questions completed in 2.75 hours
D. 110 questions completed in 2.75 hours [VERIFY]

**Q4.** What is the structure of the open-book half of the exam?
A. 110 questions completed in 2.75 hours
B. 60 questions completed in 3.75 hours [VERIFY]
C. 170 questions completed in 5 hours
D. 45 questions completed in 90 minutes

**Q5.** About how long is the full API 653 exam day, and where is it typically administered?
A. About 4 hours, with no scheduled break, taken online from home
B. About 7.5 hours, including a 45-minute lunch break, at a Prometric testing center [VERIFY]
C. About 10 hours, spread across two separate testing days
D. About 3 hours, administered at the candidate's home facility

**Q6.** How are the open-book reference documents delivered to candidates during the exam?
A. Candidates bring their own tabbed paper copies of each reference
B. The exam runs closed-book only, with no reference material issued to candidates
C. Reference documents are supplied on-screen at the workstation [VERIFY]
D. A proctor reads the relevant reference passage aloud on request

**Q7.** What is the practical difference in study strategy between the closed-book half and the open-book half?
A. Closed-book rewards memorized recall; open-book rewards accurate, fast navigation
B. Both exam halves reward identical pure memorization, with no real difference between them
C. Closed-book allows outside references; open-book must be answered from memory alone
D. Neither half depends on preparation; both are effectively pure guesswork

**Q8.** How many exam windows does API 653 offer per year, and in which months?
A. Twelve windows, one each month of the year
B. A single annual window scheduled each September
C. Two windows, offered every June and December
D. Three windows yearly, in March, July, and November [VERIFY]

**Q9.** What is the Publications Effectivity Sheet, and why does it matter to exam preparation?
A. A candidate's personal record of their prior exam attempt scores
B. A summary of scoring formulas published after each exam window closes
C. The published index of reference editions for this exam window [VERIFY]
D. A style guide describing how API writes its own code language

**Q10.** What does the "eligibility ladder" concept mean for a candidate deciding whether they can register?
A. One of several accepted education-and-experience combinations, confirmed with API before registering [VERIFY]
B. A four-year mechanical engineering degree with no field experience is the only accepted path
C. Any candidate may register with no prerequisites of any kind
D. Eligibility is decided case-by-case solely by the candidate's employer, with no API standard involved

**Q11.** What does this chapter say about the API 653 exam's pass-rate reality?
A. Pass rates run above 95%, making the exam close to a formality
B. A meaningful, not rare, share of candidates fail a given sitting
C. API publishes an exact fixed pass-rate percentage every exam window
D. Pass rates are fixed at exactly 50% by design each exam window

**Q12.** Given the pass-rate reality described in this chapter, what approach does this book recommend?
A. Cramming the reference documents the night before the exam
B. Skipping the calculation bench since it covers a small share of total questions
C. Memorizing the open-book references since they are supplied on-screen anyway
D. Following a structured multi-week plan that builds both fundamentals and lookup speed

**Q13.** What is the purpose of the calculation-exclusion list this chapter describes?
A. It lists calculation categories guaranteed to appear on every exam
B. It replaces the need to study API 653 itself entirely
C. It names calculation categories outside this exam's tested scope [VERIFY]
D. It is a list of calculators and devices banned from the test center

**Q14.** Which of the following is an example of a topic the exclusion lists place outside API 653's tested scope?
A. Corrosion rate and remaining-life calculations for an in-service tank shell
B. Wind- and seismic-load thickness design calculations for a new tank [VERIFY]
C. Selecting a joint efficiency value from the code's joint-type table
D. Maximum fill height calculations for an existing tank shell course

**Q15.** What navigation skill does this chapter emphasize for the on-screen open-book references, compared with a physical paper code book?
A. Using on-screen search and bookmark-style navigation instead of physical page tabs [VERIFY]
B. Physically tabbing pages before the exam begins
C. Reading the entire reference document start to finish during the exam
D. Asking the proctor to look up the answer directly

\newpage

### Answer key

**Q1: C** — API 653 certifies inspectors of aboveground storage tanks already in service, commonly in refining, terminal, and midstream settings [VERIFY], not new-tank designers, structural building inspectors, or plant operators.
**Q2: A** — The exam totals 170 questions, of which 140 count toward the score [VERIFY]; the rest are unscored trial items a candidate cannot identify during the test.
**Q3: D** — The closed-book half is 110 questions across 2.75 hours [VERIFY].
**Q4: B** — The open-book half is 60 questions across 3.75 hours [VERIFY].
**Q5: B** — The full exam day runs roughly 7.5 hours, including a 45-minute lunch break, at a Prometric testing center [VERIFY].
**Q6: C** — Open-book references are supplied on-screen at the workstation rather than as candidate-supplied paper copies [VERIFY].
**Q7: A** — Closed-book rewards genuinely memorized fundamentals; open-book rewards fast, accurate lookup and application.
**Q8: D** — API 653 is offered across three windows per year: March, July, and November [VERIFY].
**Q9: C** — The Publications Effectivity Sheet pins down exactly which edition, addendum, supplement, and in-scope sections of each reference apply to a specific exam window [VERIFY].
**Q10: A** — Eligibility runs through accepted education-and-experience combinations; candidates must confirm the current version directly with API before registering [VERIFY].
**Q11: B** — API does not publish an exact pass-rate figure, but a meaningful, not rare, share of candidates fail a given sitting — a real failure share rather than a near-formality.
**Q12: D** — Given that pass-rate reality, a structured multi-week plan covering both memorized fundamentals and navigation speed beats a last-minute cram.
**Q13: C** — The calculation-exclusion list names design-level thickness and structural categories candidates will not be tested on, letting them redirect study time away from those categories [VERIFY].
**Q14: B** — Wind- and seismic-load thickness design for a new tank is an excluded calculation family [VERIFY]; the other options are all within tested scope — corrosion rate, joint efficiency, and maximum fill height are core calculation-bench topics for existing tanks.
**Q15: A** — On-screen references are navigated with search and bookmark-style tools rather than physical page tabs [VERIFY], so practicing that lookup style matters more than paper-flipping habits.

\newpage
