# Item format contract — Enrolled Agent (EA) Exam Part 3 Study Guide: Representation, Practices and Procedures (EA3-2026)

Written 2026-11-25 from EA2-2026's contract (itself from EA1-2026, EPA608 Book 1,
CRCST, CCMA and SIE) with the four Part 3 domain tags (d1-d4) and the book's outline codes. This
file records exactly what the QA parsers in `qa/` and `tools/` read. **If this
file and a parser ever disagree, the parser wins**: fix this file, not the
parser. Read it with `CONVENTIONS.md`.

## 1. The parsed structures

### 1a. Stem — `**Qn.**`

```
qa/measure.py           STEM = r'^\*\*Q(\d+)\.\*\*\s*(.*)$'
qa/domain_mix.py        STEM = r"^\*\*Q(\d+)\.\*\*"
qa/outline_coverage.py  STEM = r"^\*\*Q(\d+)\.\*\*"
```

- **Column zero.** No leading space, no list or blockquote nesting. An indented
  stem is invisible: the item silently drops out of every count.
- `**Q` + digits + `.**` (a **period**), then the whole question **on the same
  physical line**.
- Number `Q1..Qn` per file, **unique within the file** (`measure.py` keys items
  by number; a duplicate silently overwrites). Exams number Q1-Q100 in domain
  order: d1 Q1-31, d2 Q32-60, d3 Q61-84, d4 Q85-100.
  Each lane draft is already numbered in its final range; the merge renumbers
  nothing.
- **The three real formats** (PSI bulletin p.28), all used in every file:
  1. *Direct question*: "What is the amount of ... ?"
  2. *Incomplete sentence*: the stem stops mid-sentence (no question mark) and
     each option completes it: "For tax year 2026, the additional standard
     deduction for an unmarried taxpayer who is 65 or older is"
  3. *All of the following EXCEPT*: "All of the following are ... **EXCEPT**:"
     with **EXCEPT** (or **NOT**) bolded in caps. No other negative stems.
- No "all of the above" or "none of the above" options.

### 1b. Options — `A.` to `D.`

```
qa/measure.py   OPT = r'^([A-D])\.\s+(.*)$'
```

- Column zero, uppercase A-D, period, space, text, one line each, each letter
  exactly once. Four options, one best answer.
- **A blank line MUST follow option D.** Only a blank line closes the "current
  option" state; without it the next line glues onto option D.
- **Numeric options stay in ascending order** (never permuted to balance
  letters): dollar amounts, percentages, ages, days, months, years.
  `tools/fix_exam_sequence.py` freezes such items automatically (`NUMERIC_OPT`
  accepts `$2,200`, `$15,000,000`, `7.65%`, `15.3 percent`, `65 years`,
  `60 days`, `24 months`).
- Dollar options carry `$` and commas, the same form on all four (`$3,750`,
  never `3,750 dollars`); a zero is `$0`. Incomplete-sentence options may end
  with a period only if all four do.

### 1c. Answer key — `**Qn: X**`

```
qa/measure.py           KEY = r'^\*\*Q(\d+):\s*([A-D])\*\*'
qa/answer_check.py      KEY = r'^\*\*Q(\d+):\s*([A-D])\*\*\s*(?:—|-)?\s*(.*)$'
qa/distractor_check.py  (same; LABEL = "Why not the others")
generate_book.py        ANSWER_KEY_HEADING = r"^#{2,4}\s+Answer key\s*$"
```

- A **colon** after the number (`**Q1: B**`), not a period.
- The key sits on the line **immediately after** a `### Answer key` heading, and
  the whole rationale is **one physical line**. `generate_book.py` lifts the
  heading + key to the chapter end (02-13), or, for the exams (14, 15, 16), to
  "Answers and Explanations: Practice Exam N" on a new page right after the
  exam, labeled with the item's domain name. `tools/merge_exam.py` keeps every
  `### Answer key` heading (EPA608 2026-11-12 fix; tested by
  `qa/tests/test_exam_tools.py::test_merge_keeps_every_answer_key_heading`).

### 1d. Rationale template and arithmetic

```
**Qn: X** — Correct: <why the key is right, with the full arithmetic> [VERIFY: <file> (<paragraph>)]. Why not the others: A <the concrete error>; B <the concrete error>; D <the concrete error>.
```

- Exactly three clauses after "Why not the others:", separated by `; `, each
  **starting with its option letter and a space**, in letter order, ending with
  one period, and **no other semicolon after "Why not the others:"**.
  `tools/fix_exam_sequence.py` relies on this exact form.
- Each clause names a real error ("uses the $200,000 threshold for a joint
  return", "ignores the 'or fraction thereof' round-up", "applies the single amount
  to a joint return"), never "is incorrect" or "is wrong".
- **Arithmetic** (`qa/calc_check.py`, `qa/answer_check.py`): write
  `A x B = C`, `A / B = C`, `A - B = C`, `A + B = C` with plain numbers and
  commas, **no `$` inside the arithmetic** (the `$` breaks the parser): write
  `2 x 2,200 = 4,400`, never `$2,200 x 2 = $4,400`. A percent is
  `A / B x 100 = C` then "percent" in words; a rate is `0.153 x 58,000 = 8,874`.
  - **Every** stated computation must be true (answer_check evaluates them all),
    including any in the "Why not" clauses.
  - **At least one** stated computation lands exactly on the keyed option's
    number.
  - A round-up ("for each $1,000 or fraction thereof") is written
    `12,500 / 1,000 = 12.5 -> rounds up to 13`; calc_check verifies 13 is the
    ceiling. Any other rounding is its own exact step.
  - A rounded result keeps its decimals; a whole-number result must be exact.
  - `calc_check.py` checks single `A op B = C` pairs (x and /); chained
    expressions are skipped, so break long chains into one step per clause.

### 1e. Tag — one per item

```
qa/domain_mix.py        TAG = r"<!--\s*TAG:\s*([\w-]+)\s*(?:\|[^>]*?)?-->"
qa/outline_coverage.py  TAG = r"<!--\s*TAG:\s*([^>]*?)\s*-->"   (fields split on "|")
qa/giveaway_check.py    (same as domain_mix)
generate_book.py        ITEM_TAG (same as domain_mix)
```

On its own line after the key line and a blank line, exactly one per item:

```
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch05-preparer-6694 -->         chapter item
<!-- ANCHOR: ch05-preparer-6694 -->                                  exam item (audit)
<!-- TAG: d1 | OUTLINE: 1.9 -->                                      exam item
```

- Domain code first: `d1 d2 d3 d4`. Each chapter has ONE domain
  (CONVENTIONS §10); a chapter item tagged for another domain FAILS `domain_mix`.
- `OUTLINE` = one of the 33 book codes (`outline_coverage.OUTLINE_TOPICS`;
  PLAN.md §3): `1.1`-`1.9`, `2.1`-`2.9`, `3.1`-`3.9`, `4.1`-`4.6`, inside the
  item's domain (`1.9` only on a d1 item).
- `TEACH` (chapter items only) = the anchor of a heading **in the same file**
  that carries the same code:
  `## Collection due process hearings (3.3) {#ch09-cdp}`.
  A heading may carry several codes `(2.9, 2.10)`. Anchors are `chNN-name`,
  unique in the book.
- Exam items carry `<!-- ANCHOR: chNN-name -->` (the lane anchor they test) on
  the line before the TAG; it never prints.
- Optional, same block: `<!-- TARGET: term -->` (probed by giveaway_check) and
  `<!-- FORMAT: direct | incomplete | except -->` (drafting audit of the three
  formats; never printed).

### 1f. VERIFY tags

```
strip_verify.py   removes [VERIFY: ...] before the publish build
build_sources.py  VERIFY_RE = r"\[VERIFY:[^\]]*\]"  (a cited refcache file stem -> Sources list)
```

- `[VERIFY: <refcache file stem> (<section or paragraph>)]` **on the same
  physical line** as the claim: the teaching sentence or the key line. **Never
  on a distractor or in a stem.**
- One tag per checkable value: every 2026 dollar amount, threshold, phase-out
  range and step, rate, age, date, due date, effective year and Code section.
  The value is read in the cached text, never remembered
  (`tools/refcache/KEY-FACTS-2026-PROCEDURE.md` points to it). **TAX-YEAR rule
  (CONVENTIONS §4a): 2026 values only; never a 2025 figure; never a GAP row.**
- A cited source must be in `tools/refcache/index.json` first. Only CONVENTIONS
  §4b tier-1 sources clear a tag alone; a `*_2026_draft` file or a prior-year
  publication never clears a number.
- Values the law ties to a condition (filing status, age, MAGI, SSN, the
  taxpayer's year of death) state that condition **in the printed sentence**;
  the tag alone is not a qualifier.

### 1g. FACT-CHECK comments

`<!-- FACT-CHECK: <the scenario fact> | <refcache file + passage> -->` in the
item block or after the teaching paragraph, for scenario facts no VERIFY tag
covers. Each becomes a row in the file's `sme/` ledger.

### 1h. Comments

All HTML comments are stripped at build and never print. **Never put `-->` or
`<!--` inside a comment.** Check: `grep -c -- '-->' f` equals `grep -c -- '<!--' f`.

## 2. File shapes

**Teaching chapter (02-13):** h1 `# Chapter N: Title`; teaching sections under
`## Title (code) {#chNN-name}` headings; items in practice sets under
`### Practice set: …` headings (echoed as dividers in the chapter-end answers).
B&W: nothing carried by color.

**Practice exam (14, 15, 16), built by `tools/merge_exam.py --exam N`:**

```
# Practice Exam N
<intro: 3.5 hours for 100 questions as on the real exam; answer sheet; score each domain separately; practice percentages do not convert to PSI's 200-800 scale>
## Practice Exam N (100 questions)
### Section 1: Practices and Procedures (Questions 1-31)
**Q1.** ... **Q31.**
### Section 2: Representation before the IRS (Questions 32-60)
### Section 3: Specific Areas of Representation (Questions 61-84)
### Section 4: Filing Process (Questions 85-100)
```

Exactly one h1, exactly one `## ... (100 questions)` heading (no minutes in
the heading), the four h3 dividers in order, each directly before
Q1/Q32/Q61/Q85 (`qa/exam_sections.py`); tags exactly
31/29/24/16 inside their ranges (`qa/domain_mix.py`); sequence gates on
the whole 100-key file (max run ≤ 2, 0 repeated 4-windows; letters 24-26 each
after `fix_exam_sequence.py`, which keeps the d1 lane Q1-31 fixed). Drafts:
`drafts/examN-d1.md` ... `-d4.md` (`domain_mix.py --part`).

**Never start a paragraph with `**1. `** (bold number, period, space): it is a
flashcard to `strip_verify.FLASH_RE` and fails the 800/800/0 count.

## 3. Worked example (FORMAT ONLY — never reused in the book)

The preparer "Thaddeus Okonkwo-Reyes", this scenario, its numbers and its wording
are reserved for this example. No chapter or exam may use them.

````markdown
## The preparer penalty for an unreasonable position (1.9) {#ch05-preparer-6694}

When part of a client's understatement comes from a position that the preparer
knew or reasonably should have known about, and the position lacks the support
the statute requires, the preparer owes a penalty for each such return. The
amount is $1,000 or half of the fee the preparer earned for that return,
whichever is larger [VERIFY: usc26_6694 ((a)(1))]. An undisclosed position needs
substantial authority to escape the penalty [VERIFY: usc26_6694 ((a)(2)(A))].

### Practice set: preparer penalties (Q7)

**Q7.** Thaddeus Okonkwo-Reyes, a paid preparer, charged a client $3,000 to prepare a return. Part of the understatement on that return comes from a position he knew about, did not disclose and that has no substantial authority; nothing shows reasonable cause or good faith. What penalty does section 6694(a) impose on him for that return?

A. $1,000
B. $1,500
C. $3,000
D. $5,000

### Answer key
**Q7: B** — Correct: the penalty is the greater of $1,000 or 50 percent of the income he derived from the return, and 0.5 x 3,000 = 1,500, which exceeds the statutory minimum [VERIFY: usc26_6694 ((a)(1))]. Why not the others: A stops at the $1,000 minimum and never compares it with half the fee; C takes the whole fee instead of 50 percent of it; D uses the $5,000 floor that belongs to the willful or reckless conduct penalty in section 6694(b).

<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch05-preparer-6694 -->
````

What the gates see: `measure` (4 options, key B; all-numeric options so the
keyed-longest gate is exempt), `domain_mix` (d1 in a chapter 05 file),
`outline_coverage` (anchor `ch05-preparer-6694` in the same file, heading
code 1.9 = OUTLINE), `answer_check` (0.5 x 3,000 = 1,500 is true and lands on
option B), `calc_check` (one `x` step, true), `distractor_check` (three "Why not"
clauses), and `fix_exam_sequence` (all four options are dollar amounts, so the
item would be frozen at an exam seam). Run at the scaffold 2026-11-25 (PROGRESS.md
records the result).

## 4. Command reference

```bash
python3 qa/measure.py manuscript/<file>.md             # structure, balance, length tell, sequence gates
python3 qa/domain_mix.py manuscript [--strict]         # tags + exams at 31/29/24/16 in domain order
python3 qa/domain_mix.py --part drafts/exam1-d1.md drafts/exam1-d2.md drafts/exam1-d3.md drafts/exam1-d4.md
python3 qa/outline_coverage.py manuscript              # OUTLINE + TEACH anchors
python3 qa/fig_order_check.py manuscript [--drafting]  # figure numbering by first appearance
python3 qa/exam_sections.py [--strict] manuscript/14-practice-exam-1.md
python3 qa/answer_check.py manuscript/<file>.md
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md
python3 qa/giveaway_check.py manuscript
python3 qa/source_domain_check.py manuscript/*.md
python3 qa/cross_dupe.py manuscript                    # within this book
python3 qa/cross_dupe.py --also ../Book-01-Part1-Individuals/manuscript-publish manuscript   # vs Part 1
python3 qa/cross_dupe.py --also ../Book-02-Part2-Businesses/manuscript-publish manuscript    # vs Part 2
python3 qa/source_overlap.py manuscript/*.md
python3 qa/shared_runs.py 7 manuscript/<file>.md tools/refcache
python3 tools/banned_targets.py [--exams] > exam-briefs/banned-targets-chapters.md
python3 tools/merge_exam.py --exam 1                   # 2, 3
python3 tools/fix_exam_sequence.py manuscript/15-practice-exam-2.md [--n 100 --fixed 31 --lo 24 --hi 26] [--apply]
bash qa/run_all.sh                                     # every gate
```
