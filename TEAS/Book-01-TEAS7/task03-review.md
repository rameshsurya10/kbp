# Task 3 review — Front matter and Chapter 1 "Exam Decoded"

**Scope note on this review:** the task's hard rules forbid dispatching any
subagent, so this is a **self-review pass** by the same agent that drafted
the content, not an independent second reader. It is done as rigorously as
an independent check would be — every factual sentence in both files was
re-traced to its exact source in `EXAM-FACTS.md`, and every claim-ban rule
in `CONVENTIONS.md` section 7 was checked individually — but the user should
weigh that against an actual independent human or second-agent pass before
this front matter/Chapter 1 is treated as fully cleared.

## What was checked

1. **Every factual sentence in `manuscript/01-exam-decoded.md` against
   `EXAM-FACTS.md`.** Walked the chapter section by section (section table,
   item-count/format claims, timing, calculator, scoring, delivery,
   retakes) and matched each sentence to its EXAM-FACTS.md citation.

2. **Every claim ban in `CONVENTIONS.md` section 7**, checked individually
   against both files: no "real exam question" claim, no guaranteed-score
   language, no universal passing-score/cutoff statement, no ATI
   endorsement/affiliation implication, no QR-gated or online-only content,
   no unbuilt count claimed as if shipped.

3. **The trademark-line placement instruction** (`CONVENTIONS.md` section 8
   / the task brief): confirmed the verbatim sentence now sits under the
   single "### Copyright" heading, not a separately headed page.

## Findings, all fixed during this review pass

**1. Misquoted source text (fixed).** The first draft of Chapter 1's item-
format paragraph put ATI's format list in quotation marks but silently
changed the source's `"hot spot & ordered response"` to `"hot spot, and
ordered response"` — altering text inside quote marks that must be verbatim
if quoted at all. Fixed by removing the quotation marks and presenting it as
a paraphrase instead (`ATI's own content outline lists five item formats
used on the exam: multiple-choice, multiple-select, fill-in-the-blank
numeric, hot spot, and ordered response.`), which needs no verbatim match.

**2. Unsourced percentile definition (fixed).** The scoring section
originally stated the national percentile rank "shows the percentage of
test-takers nationwide who scored at or below your score." That specific
definition came from a general web-search summary (a third-party aggregator
snippet), not from the primary `help.atitesting.com` page fetched into
`EXAM-FACTS.md` section 4, and was never added to `EXAM-FACTS.md` with its
own citation. Per the fact-base rule ("if a later drafting task needs a fact
not listed here, it does not go in the manuscript until it is added here
first, sourced"), this should not have been stated without that step. Fixed
by trimming to the confirmed claim only: "your national percentile rank,
which compares you to test-takers nationwide."

**3. Unsourced retake-policy specifics (fixed).** The retakes paragraph
originally stated "some allow only two or three attempts within a
twelve-month period" — a specific figure pulled from secondary aggregator
sites (nursing.study.com-style "common pattern" summaries) surfaced during
research, never confirmed against a primary ATI source and never recorded in
`EXAM-FACTS.md`. `EXAM-FACTS.md` section 5 only confirms that ATI itself sets
no limit or waiting period and that programs set their own rules — it does
not confirm any specific attempt count. Fixed by generalizing to "some cap
the number of attempts, some require a waiting period between attempts, and
some set neither restriction," which states only what is actually confirmed.

**4. Build-time defect, not a fact-accuracy issue (fixed, verified in
render).** The first build leaked the tail of Chapter 1's own HTML
drafting-notes comment as visible body text on its own page. Cause: the
comment's drafting text itself contained a literal `<!-- [VERIFY] -->`
example, whose inner `-->` closed `generate_book.py`'s non-greedy
`<!--\s*drafting-notes.*?-->` strip regex early, leaving everything after
that inner `-->` — a full paragraph plus the real closing `-->` — printed as
plain text. Fixed by rewriting the drafting note without an embedded
`<!-- -->` sequence. Re-verified: `grep -n -- '-->' manuscript/*.md` now
shows exactly one `-->` per file (the real end of each drafting-notes
block), and the rebuilt PDF page count dropped from 11 to 10 with no leaked
text on re-render.

## Independently re-verified after fixes

- Re-fetched all four exam-fact URLs this task added (calculator, scoring/
  APL, retakes, delivery options) — see `EXAM-FACTS.md` sections 3–6 for the
  verbatim quotes and dates (all fetched 2026-09-28).
- Rebuilt with `python3 generate_book.py --html --pdf`: 10 pages, no
  traceback, no leaked comment text.
- Rendered pages 1–8 to PNG and visually reviewed every one: title page,
  merged Copyright page (trademark sentence present, verbatim), "How to use
  this book" (states no QR codes/website/app), "Your study plan" (all three
  plans, referencing only 01–09/99, no invented feature), and all of Chapter
  1 through the end of the "Delivery options and retakes" section.
- `pdftotext output/TEAS7-KDP.pdf - | grep -ciE 'colour|licence|centre|behaviour|programme'`
  → `0`.
- Full US-spelling list from `CONVENTIONS.md` section 10 (23 terms) → `0`
  hits, `grep` exit code 1 (no match).
- `pdftotext` verbatim-match on the exact trademark sentence → found once,
  on the Copyright page.
- `grep -inE 'QR code|flashcard app|bonus content|companion (app|website)'`
  against the built PDF text → the only hit is this book's own required
  disclaimer sentence ("This book contains no QR codes, no companion
  website, and no separate app...").
- `bash qa/run_all.sh` → no Python traceback anywhere; the item-count/
  statistical gates that fail do so only because `manuscript/02-reading.md`
  still holds a single Task-1 scaffold item (out of this task's scope, and
  the script's own header comment documents this as expected at this stage).
  `manuscript/01-exam-decoded.md` itself: `stems=0 keys=0`, `RESULT: PASS`
  (correctly — Chapter 1 carries no quiz items). `fig_credit_check`: 0
  findings (no figures in either file, none needed).

## Verdict

**No blocking findings remain.** The three sourcing/quoting issues found
above were fixed during this same review pass, not left open, and the build
defect was fixed and re-verified in a fresh render. No git commands were
run. No subagents were dispatched. Nothing outside
`TEAS/Book-01-TEAS7/` was modified except this file's sibling report at
`.superpowers/sdd/2026-09-28-ati-teas7-book1/task-3-report.md`.
