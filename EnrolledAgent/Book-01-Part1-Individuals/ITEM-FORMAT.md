# Item format contract — Enrolled Agent (EA) Exam Part 1 Study Guide (EA1-2026)

Written 2026-11-17 from EPA608 Book 1's contract (itself from CRCST, CCMA and
SIE) with the six Part 1 domain tags (d1-d6) and the book's outline codes. This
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
  order: d1 Q1-16, d2 Q17-36, d3 Q37-56, d4 Q57-74, d5 Q75-87, d6 Q88-100.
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
<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch09-child-tax-credit -->     chapter item
<!-- ANCHOR: ch09-child-tax-credit -->                               exam item (audit)
<!-- TAG: d3 | OUTLINE: 3.6 -->                                      exam item
```

- Domain code first: `d1 d2 d3 d4 d5 d6`. Each chapter has ONE domain
  (CONVENTIONS §10); a chapter item tagged for another domain FAILS `domain_mix`.
- `OUTLINE` = one of the 46 book codes (`outline_coverage.OUTLINE_TOPICS`;
  PLAN.md §3): `1.1`-`1.9`, `2.1`-`2.11`, `3.1`-`3.9`, `4.1`-`4.7`,
  `5.1`-`5.6`, `6.1`-`6.4`, inside the item's domain (`3.6` only on a d3 item).
- `TEACH` (chapter items only) = the anchor of a heading **in the same file**
  that carries the same code:
  `## The child tax credit and its phase-out (3.6) {#ch09-child-tax-credit}`.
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
  (`tools/refcache/KEY-FACTS-2026.md` points to it). **TAX-YEAR rule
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
### Section 1: Preliminary Work with Taxpayer Data (Questions 1-16)
**Q1.** ... **Q16.**
### Section 2: Income and Assets (Questions 17-36)
### Section 3: Deductions and Credits (Questions 37-56)
### Section 4: Taxation (Questions 57-74)
### Section 5: Advising the Individual Taxpayer (Questions 75-87)
### Section 6: Specialized Returns for Individuals (Questions 88-100)
```

Exactly one h1, exactly one `## ... (100 questions)` heading (no minutes in
the heading), the six h3 dividers in order, each directly before
Q1/Q17/Q37/Q57/Q75/Q88 (`qa/exam_sections.py`); tags exactly
16/20/20/18/13/13 inside their ranges (`qa/domain_mix.py`); sequence gates on
the whole 100-key file (max run ≤ 2, 0 repeated 4-windows; letters 24-26 each
after `fix_exam_sequence.py`, which keeps the d1 lane Q1-16 fixed). Drafts:
`drafts/examN-d1.md` ... `-d6.md` (`domain_mix.py --part`).

**Never start a paragraph with `**1. `** (bold number, period, space): it is a
flashcard to `strip_verify.FLASH_RE` and fails the 800/800/0 count.

## 3. Worked example (FORMAT ONLY — never reused in the book)

The clients "Rosalind and Everett Marchbanks", this scenario, its numbers and
its wording are reserved for this example. No chapter or exam may use them.

````markdown
## The child tax credit and its phase-out (3.6) {#ch09-child-tax-credit}

For tax year 2026 the child tax credit is up to $2,200 for each qualifying
child [VERIFY: rp_2025_32 (§4.05(1))]. Once modified AGI passes $400,000 on a
joint return, or $200,000 for any other filing status, the total credit drops
$50 for every $1,000 over the line, and a partial $1,000 counts as a full step
[VERIFY: usc26_24 ((b)(1); (h)(3))]. So round the excess up to the next
$1,000 before you multiply.

### Practice set: the child tax credit (Q12)

**Q12.** Rosalind and Everett Marchbanks file a joint return for 2026. They have two qualifying children, ages 8 and 11, and every family member has a valid SSN. Their modified AGI is $412,500. What child tax credit can they claim before any limit based on their tax liability?

A. $3,100
B. $3,750
C. $3,775
D. $4,400

### Answer key
**Q12: B** — Correct: the credit before the phase-out is 2 x 2,200 = 4,400 [VERIFY: rp_2025_32 (§4.05(1))]; the excess over the joint threshold is 412,500 - 400,000 = 12,500, and 12,500 / 1,000 = 12.5 -> rounds up to 13 steps of $50 [VERIFY: usc26_24 ((b)(1); (h)(3))], so 13 x 50 = 650 and 4,400 - 650 = 3,750. Why not the others: A charges $100 per step, the rate for the tips deduction, not $50; C stops at 12.5 steps instead of rounding the fraction up to a full step; D ignores the phase-out that starts above $400,000 of joint modified AGI.

<!-- FACT-CHECK: SSN requirement for child and at least one spouse on a joint return | usc26_24 (h)(7) -->
<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch09-child-tax-credit -->
````

What the gates see: `measure` (4 options, key B; all-numeric options so the
keyed-longest gate is exempt), `domain_mix` (d3 in a chapter 09 file),
`outline_coverage` (anchor `ch09-child-tax-credit` in the same file, heading
code 3.6 = OUTLINE), `calc_check` (2 x 2,200 = 4,400; 12,500 / 1,000 = 12.5
with the stated round-up 13 = ceiling; 13 x 50 = 650), `answer_check` (every
stated computation true, and 4,400 - 650 = 3,750 lands on option B),
`distractor_check` (three "Why not" clauses), and `fix_exam_sequence` (all
four options are dollar amounts, so the item would be frozen at an exam seam).
The example was run through those gates at the scaffold (PROGRESS.md).

## 4. Command reference

```bash
python3 qa/measure.py manuscript/<file>.md             # structure, balance, length tell, sequence gates
python3 qa/domain_mix.py manuscript [--strict]         # tags + exams at 16/20/20/18/13/13 in domain order
python3 qa/domain_mix.py --part drafts/exam1-d1.md drafts/exam1-d2.md ... drafts/exam1-d6.md
python3 qa/outline_coverage.py manuscript              # OUTLINE + TEACH anchors
python3 qa/fig_order_check.py manuscript [--drafting]  # figure numbering by first appearance
python3 qa/exam_sections.py [--strict] manuscript/14-practice-exam-1.md
python3 qa/answer_check.py manuscript/<file>.md
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md
python3 qa/giveaway_check.py manuscript
python3 qa/source_domain_check.py manuscript/*.md
python3 qa/cross_dupe.py manuscript                    # no --also: no sibling book yet
python3 qa/source_overlap.py manuscript/*.md
python3 qa/shared_runs.py 7 manuscript/<file>.md tools/refcache
python3 tools/banned_targets.py [--exams] > exam-briefs/banned-targets-chapters.md
python3 tools/merge_exam.py --exam 1                   # 2, 3
python3 tools/fix_exam_sequence.py manuscript/15-practice-exam-2.md [--n 100 --fixed 16 --lo 24 --hi 26] [--apply]
bash qa/run_all.sh                                     # every gate
```
