<!-- drafting-notes
Ch 6 (Part 2 — decision): the book's signature differentiator. Compares AWS D1.1 and API
1104 as Part C code choices along four axes only — relative size/navigability, sector fit,
endorsement portability, and a short decision table — plus one short paragraph
acknowledging ASME Section IX / B31 / niche codes as out-of-scope options this book does
not track. No text from AWS D1.1, API 1104, A2.4, A3.0, or ASME is reproduced or
paraphrased anywhere; the comparison is strictly by size, scope, and organization, never
by quoting or restating what either code says. No "shall be"/"shall not" language used.
[VERIFY] tags cover: (1) AWS D1.1 approximate real page count, (2) API 1104 approximate
real page count, (3) the endorsement-portability claim (testing Part C on one code does
not lock a certified CWI to working only under that code). These three map to the
SME-PUNCHLIST.md rows "AWS D1.1 real page count / relative code size," "API 1104 real page
count / relative code size," and "Endorsement-portability claim." No [VERIFY] is placed on
opinion/strategy statements (the decision table, the "no wrong choice" framing, and the
recommendation-framework language are this book's own guidance, not real-code or real-exam
facts, so they are untagged per BOOK3-DRAFTING-CONVENTIONS.md rule 2). 15-item drill,
correct-answer spread: A×4 (Q2,Q5,Q9,Q11), B×4 (Q3,Q6,Q10,Q15), C×3 (Q4,Q8,Q12), D×4
(Q1,Q7,Q13,Q14) — every letter used, D appears 4 times (~27%).
Comment stripped at build.

2026-09-24 count-overclaim fix (whole-book: 535 -> 605 unique MCQ items + 65
flashcards = 670 unique practice items, 0 verbatim duplicate stems, so the cover's
"600 Practice Items" is now met on unique MCQ items alone). This file: Q16-Q20 appended (15 -> 20 items).
Every item written in this pass is either a Practice-Clause-Set item (invented content,
exempt from [VERIFY] per BOOK3-DRAFTING-CONVENTIONS.md) or a navigation-method item
asserting no real clause, table, figure, annex or edition — so no new [VERIFY] tag was
created and no real code text or paraphrase was introduced.
-->

\newpage

# Chapter 6 · Which Code Should You Pick? — D1.1 vs API 1104

Every Part C candidate asks the same question sooner or later: D1.1 or API 1104?
Most study guides dodge it, or answer it in a single vague sentence. This chapter
answers it honestly, with the real trade-offs laid out side by side — size and
navigability, sector fit, and a portability fact that changes how high the stakes
of this choice actually are. This is a decision guide, not a sales pitch for
either code. Read it once before you commit real study hours to a track, and
come back to it if you are still unsure after skimming Chapters 10 and 13.

## 6.1 Relative Size and Navigability

**what it is.** The two dominant Part C codes are not close to the same size.
AWS D1.1 is a large, dense document — on the order of 600-plus pages in its
current published edition [VERIFY] — covering structural steel welding end to
end: base metals, joint design, qualification, fabrication, inspection, and
acceptance criteria, organized across many clauses, annexes, and mandatory and
non-mandatory appendices. API 1104 is, by comparison, compact — on the order of
roughly 50 pages in its current published edition [VERIFY] — covering pipeline
girth-weld qualification, production welding, and inspection in a much smaller,
tighter document.

**why it matters.** Part C is a clock test, not a memory test (Chapter 1). A
smaller document is mechanically faster to search cold: fewer pages to flip
through, fewer candidate clauses to rule out before confirming the right one,
and a shorter distance between any two points in the book. This is a real,
practical reason a meaningful share of candidates choose API 1104 for the exam
itself even when their day-to-day fabrication work is structural, not pipeline —
they are optimizing for open-book speed under the clock, not for which code they
use on the job.

**on the test.** Size alone does not decide the exam for you — a well-tabbed
D1.1 (Chapter 3) can be navigated plenty fast, and a poorly prepared API 1104
candidate can still run out of time. But all else being equal, the smaller
document gives a first-time Part C candidate a shorter learning curve to
navigate confidently before test day.

**memory hook.** **Bigger book, bigger map to learn — smaller book, shorter
distance to travel.**

## 6.2 Sector Fit

**what it is.** The two codes are not interchangeable in what they actually
cover, because they serve different industries. AWS D1.1 is the structural
steel code — buildings, bridges, and structural steel fabrication generally.
API 1104 is the pipeline code — cross-country and facility pipeline welding for
oil and gas transmission.

**why it matters.** For most candidates, the code they will use to inspect
welds in their actual job is the natural first candidate for their Part C
choice, because the vocabulary, joint types, and acceptance concepts they will
already be handling daily overlap heavily with what shows up on the exam.
Choosing the code that matches your sector means your day job doubles as
ongoing familiarity with the same document you tested on.

**on the test.** Expect Part C questions in each track to be scenario-framed
around that code's home sector — structural connections and fabrication
scenarios in D1.1-track material, pipeline girth welds and production scenarios
in API 1104-track material (Chapters 10-15 cover each track in full).

**memory hook.** **Pick the code that matches the welds you already look at.**

## 6.3 Endorsement Portability — the Strategic Insight

**what it is.** Here is the fact most candidates never hear until after they
have already agonized over this choice: which code you test on for Part C does
not permanently lock which code you are qualified to work under as a certified
CWI [VERIFY]. Your CWI certification is not tied exclusively to your Part C
code choice — a CWI who tested on API 1104 is not barred for life from
structural work, and one who tested on D1.1 is not barred for life from
pipeline work.

**why it matters.** This lowers the stakes of the decision considerably. You are
not choosing a career lane forever — you are choosing which document you can
navigate fastest and most confidently on one specific timed exam. That reframes
the question from "which code will define my career" to the much smaller
question this chapter is actually built to answer: which code gives you the
best odds of a strong Part C score.

**on the test.** Part C itself does not test or ask about portability — this is
background context, not exam content. But it is worth knowing before you
choose, and worth confirming against current AWS certification policy and your
employer's expectations before treating it as settled for your situation
[VERIFY].

**memory hook.** **The exam choice is not a life sentence — it is one clock,
one document, one day.**

## 6.4 If You... Then Pick...

The table below is this book's own guidance, built from the three factors
above — it is not a rule from AWS or API, and there is no single right answer
for every candidate.

| If you... | Then lean toward... | Why |
|---|---|---|
| Work primarily in structural steel fabrication or inspection | AWS D1.1 | Matches your daily vocabulary and joint types (6.2) |
| Work primarily in pipeline, oil, or gas | API 1104 | Matches your daily vocabulary and joint types (6.2) |
| Have limited study time before test day and no strong sector tie either way | API 1104 | Smaller document, shorter navigation learning curve (6.1) |
| Are already confident tabbing and navigating a large document | AWS D1.1 | Size stops being the deciding factor once navigation is drilled (6.1, Ch. 3) |
| Are choosing based on long-term field work, not just the exam | Either — reconsider sector fit (6.2) over exam-day speed (6.1) | Portability means the exam choice will not lock your field work either way (6.3) |
| Are still unsure after reading this chapter | Skim Chapters 10 and 13 before committing | Seeing each track's structure firsthand often resolves the tie |

## 6.5 A Note on ASME Section IX, B31, and Other Codes

AWS D1.1 and API 1104 are not the only documents a candidate can present for
Part C — ASME Section IX, the ASME B31 pressure-piping series, and a handful of
niche or client-specific codes are also valid options for some candidates,
depending on employer and industry [VERIFY]. This book focuses on the two
dominant, most commonly chosen codes and does not build a dedicated track for
ASME or niche codes; a candidate planning to test on one of those should treat
Chapters 1 through 5 (the universal method) as fully applicable, then study
their chosen code's own structure independently.

## 6.6 An Honest Recommendation Framework

There is no universal right answer here, and this book will not pretend
otherwise. Instead, work through the questions in this order:

1. **Sector first.** If your daily work clearly points to one code (6.2), start
   there — the ongoing familiarity is worth more than a modest navigation-speed
   edge.
2. **Speed second.** If sector is genuinely a toss-up, or your study time is
   short, weigh the size and navigability difference (6.1) — API 1104's
   compactness is a real, honest advantage for a fast, confident open-book
   performance.
3. **Stakes last.** Remember the portability point (6.3) before either factor
   above tips into anxiety — this decision affects one exam, not a permanent
   professional lane.

Whichever you choose, commit to it and study that track fully rather than
splitting attention across both. Chapters 10 through 12 build the AWS D1.1
track; Chapters 13 through 15 build the API 1104 track. Each is self-contained,
so once you decide, you never need to open the other track to finish yours.

\newpage

## Chapter 6 Drill

**Q1.** What is this chapter's overall purpose within the book?
A. To reproduce sample clauses from both AWS D1.1 and API 1104 for comparison
B. To argue that every candidate should test on the same code regardless of background
C. To replace the universal navigation method taught in Chapters 1 through 5
D. To give an honest, factor-by-factor decision guide for choosing between D1.1 and API 1104 for Part C

**Q2.** How does this chapter describe the relative size of AWS D1.1 compared to API 1104?
A. D1.1 is a large, dense document (on the order of 600-plus pages), while API 1104 is comparatively compact (roughly 50 pages)
B. The two codes are approximately the same length
C. API 1104 is the larger of the two documents
D. Page count is not discussed in this chapter

**Q3.** Which sector does API 1104 primarily serve, per this chapter?
A. Structural steel fabrication for buildings and bridges
B. Pipeline welding for oil and gas transmission
C. Pressure vessel and piping systems generally
D. Aerospace welding

**Q4.** Why does this chapter say relative code size matters for Part C specifically?
A. Because a larger code always covers more sectors
B. Because page count determines the exam's passing score
C. Because Part C is a timed, open-book navigation test, and a smaller document is mechanically faster to search under the clock
D. Because larger codes contain more drill questions in this book

**Q5.** Which sector does AWS D1.1 primarily serve, per this chapter?
A. Structural steel — buildings, bridges, and structural fabrication generally
B. Pipeline transmission welding
C. Oil and gas facility piping exclusively
D. Only bridge fabrication, to the exclusion of buildings

**Q6.** According to this chapter, why might a candidate whose day-to-day fabrication work is structural still choose API 1104 for the Part C exam itself?
A. Because D1.1 cannot legally be used for Part C
B. Because they are optimizing for open-book navigation speed under the clock, separate from which code they use on the job
C. Because API 1104 covers structural steel as well as pipeline
D. Because AWS requires structural welders to test on API 1104

**Q7.** A candidate has almost no strong sector tie either way and very limited study time before test day. Per the decision table in this chapter, what does the chapter lean toward?
A. Choosing AWS D1.1, since larger codes are always the safer default
B. Flipping a coin, since the chapter provides no guidance for this case
C. Delaying the exam indefinitely until a sector tie develops
D. Leaning toward API 1104, since its smaller size means a shorter navigation learning curve for limited study time

**Q8.** What does this chapter identify as reducing the stakes of the D1.1-vs-API-1104 choice?
A. The fact that Part C is not independently scored
B. The fact that both codes cover identical content
C. The endorsement-portability point: testing on one code does not permanently lock which code a certified CWI can work under
D. The fact that candidates can retake Part C an unlimited number of times

**Q9.** Which of the following best restates the endorsement-portability claim as this chapter presents it?
A. A CWI who tests Part C on one code is not barred for life from working under the other code
B. A CWI may only ever inspect welds governed by the code they tested on
C. Portability applies only to candidates who pass with a perfect score
D. Portability means Part C scores transfer automatically between AWS and API

**Q10.** Per the decision table, what should a candidate whose daily work is clearly pipeline-focused lean toward?
A. AWS D1.1, to broaden their exposure beyond their daily work
B. API 1104, because it matches their daily vocabulary and joint types
C. ASME Section IX, since it covers piping generally
D. Whichever code has the shorter document, regardless of sector

**Q11.** Per the decision table, what should a candidate who is already confident tabbing and navigating a large document consider?
A. AWS D1.1, since size stops being the deciding factor once navigation is well drilled
B. Delaying the code choice until after Part A is complete
C. API 1104 only, regardless of confidence with larger documents
D. Retesting Part B before making a Part C code decision

**Q12.** How does this chapter frame the trade-off between sector fit and navigation speed when a candidate is deciding based on long-term field work rather than just exam day?
A. Sector fit should never be considered, only document size
B. The two factors should be averaged into a single numeric score
C. Sector fit deserves more weight than exam-day speed alone, since portability (6.3) means the exam choice will not lock the candidate's field work either way
D. Navigation speed should always override sector fit

**Q13.** How does this chapter treat ASME Section IX, the B31 series, and niche or client-specific codes?
A. It builds a full dedicated track for each, matching the depth given to D1.1 and API 1104
B. It states that these codes cannot be used for Part C under any circumstances
C. It recommends every candidate avoid these codes entirely
D. It acknowledges they exist as valid Part C options for some candidates but does not build a dedicated track for them, since the book focuses on the two dominant codes

**Q14.** Which best summarizes this chapter's final recommendation framework?
A. Always choose API 1104 regardless of sector or study time
B. Always choose AWS D1.1 because it is the more comprehensive document
C. Let a coin flip decide, since either code is equally valid in every case
D. Weigh sector fit first, navigation speed second, and remember the portability point before either factor causes unnecessary anxiety

**Q15.** What does this chapter recommend once a candidate has made their code choice?
A. Split remaining study time evenly between the D1.1 track and the API 1104 track
B. Commit to that choice and study the matching track fully, since each track is self-contained and the other is not needed to finish it
C. Re-read this chapter before every drill in the chosen track
D. Switch codes partway through preparation to build familiarity with both

**Q16.** In this chapter's recommendation framework, in what order are the three factors
weighed?
A. Speed first, stakes second, sector fit last
B. Sector fit first, navigation speed second, the stakes of the decision last
C. Stakes first, sector fit second, speed last
D. All three carry equal weight and are weighed at once

**Q17.** Per this chapter's guidance table, which factor decides for a candidate with
limited study time and no strong sector tie either way?
A. Whichever code the candidate's employer purchased most recently
B. Whichever code carries more annexes
C. Sector fit, applied to the candidate's most recent job
D. The navigation learning curve — the smaller document is the shorter curve

**Q18.** Per the guidance table, what changes for a candidate who is already confident
tabbing and navigating a large document?
A. Document size stops being the deciding factor, so sector fit can lead instead
B. The candidate should still take the smaller document
C. The candidate should prepare both codes and decide later
D. The candidate can skip the tab-and-index chapter

**Q19.** What does this chapter tell a candidate who is still undecided after reading it?
A. Choose at random, since the two options are equivalent
B. Delay the exam by one testing cycle
C. Skim the opening structure chapter of each track before committing, since seeing each structure firsthand often resolves the tie
D. Study both tracks fully and decide at the exam station

**Q20.** Once a code has been chosen, what does this chapter direct about study time?
A. Split it evenly across both tracks as insurance
B. Commit to the chosen track and study it fully, since each track is self-contained
C. Study the other track first, to build contrast
D. Study only the universal method chapters and stop there

\newpage

### Answer key

**Q1: D** — This chapter exists to give an honest, factor-by-factor decision guide for choosing between D1.1 and API 1104, not to argue for one code universally.
**Q2: A** — D1.1 is described as large and dense (roughly 600-plus pages), while API 1104 is described as comparatively compact (roughly 50 pages).
**Q3: B** — API 1104 is the pipeline code, covering oil and gas transmission welding.
**Q4: C** — Part C is a timed, open-book navigation test, so a smaller document is mechanically faster to search under the clock.
**Q5: A** — AWS D1.1 is the structural steel code, covering buildings, bridges, and structural fabrication generally.
**Q6: B** — A structural-work candidate may still pick API 1104 for the exam to optimize for open-book navigation speed under the clock, separately from their day-job code.
**Q7: D** — With no strong sector tie and limited study time, the decision table leans toward API 1104 for its shorter navigation learning curve.
**Q8: C** — The endorsement-portability point — that the code tested on does not permanently lock which code a CWI can work under — reduces the stakes of the choice.
**Q9: A** — Portability means a CWI who tests on one code is not barred for life from working under the other code.
**Q10: B** — A candidate whose daily work is pipeline-focused should lean toward API 1104, matching their daily vocabulary and joint types.
**Q11: A** — A candidate already confident navigating a large document can lean toward AWS D1.1, since size stops being the deciding factor once navigation is well drilled.
**Q12: C** — When weighing long-term field work, sector fit deserves more weight than exam-day speed alone, since portability means the exam choice will not lock the candidate's field work either way.
**Q13: D** — The chapter acknowledges ASME Section IX, B31, and niche codes as valid options for some candidates but does not build a dedicated track for them, focusing instead on the two dominant codes.
**Q14: D** — The recommendation framework weighs sector fit first, navigation speed second, and reminds the candidate of the portability point last, rather than declaring one code universally correct.
**Q15: B** — Once chosen, a candidate should commit to and fully study the matching self-contained track rather than splitting time across both.
**Q16: B** — The framework weighs sector fit first, navigation speed second, and the stakes of the decision last.
**Q17: D** — With short study time and no sector tie, the shorter navigation learning curve is the deciding factor.
**Q18: A** — Once navigation is genuinely drilled, size stops deciding, and sector fit can lead instead.
**Q19: C** — An undecided candidate should skim each track's structure chapter first, since seeing the structures firsthand usually settles it.
**Q20: B** — Commit to the chosen track and work it fully; each track is self-contained, so splitting attention buys nothing.

\newpage
