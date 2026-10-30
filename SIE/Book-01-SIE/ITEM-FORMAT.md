# Item format contract — SIE Exam Study Guide 2027 (SIE Book 1)

Rewritten in SIE Task 2 (2026-10-13). This file records exactly what the QA
parsers in `qa/` and `tools/` read. **If this file and a parser ever disagree,
the parser wins**: fix this file, not the parser. Read it with `CONVENTIONS.md`
(a real tracked file in the book root since 2026-10-22; the old symlink target was lost).

## 1. The parsed structures

### 1a. Stem — `**Qn.**`

```
qa/measure.py           STEM = r'^\*\*Q(\d+)\.\*\*\s*(.*)$'
qa/section_mix.py       STEM = r"^\*\*Q(\d+)\.\*\*"
qa/outline_coverage.py  STEM = r"^\*\*Q(\d+)\.\*\*"
qa/sie_calc.py          STEM = r"^\*\*Q(\d+)\.\*\*\s*(.*)$"
```

- **Column zero.** No leading space, no list or blockquote nesting. An indented
  stem is invisible: the item silently drops out of every count.
- `**Q` + digits + `.**` (a **period**), then the whole question **on the same
  physical line**.
- Number `Q1..Qn` per file, **unique within the file**. `measure.py` keys items
  by number in one dict per file, so a duplicate number silently overwrites the
  earlier item. Exams number Q1-Q75 (part a = Q1-38, part b = Q39-75; the merge
  renumbers nothing and refuses anything but 1..75 in order).

### 1b. Options — `A.` to `D.`

```
qa/measure.py   OPT = r'^([A-D])\.\s+(.*)$'
```

- Column zero, uppercase A-D, period, space, text, one line each, each letter
  exactly once. Four options, one key.
- **A blank line MUST follow option D.** Only a blank line closes the "current
  option" state; without it the next unprefixed line glues onto option D's text
  and corrupts the length gates.
- Numeric options stay in ascending order (never permuted to balance letters).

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
  heading + key paragraph to the chapter end (02-17), or, for the exams (18,
  19), to "Answers and Explanations: Practice Exam N" on a new page right after
  the exam.

### 1d. Rationale template

```
**Qn: X** — Correct: <why the key is right, with its VERIFY tag>. Why not the others: A <the concrete error>; B <the concrete error>; D <the concrete error>.
```

- Exactly three clauses after "Why not the others:", separated by `; `, each
  **starting with its option letter and a space**, in letter order, ending with
  one period. `tools/fix_exam_sequence.py` relies on this exact form when it
  swaps options at an exam seam (it refuses an item that does not match).
- Each clause names a real error ("uses one quarter's dividend", "is the former
  T+2 cycle"), never "is incorrect" or "is wrong".
- Arithmetic in a rationale is written `A x B = C` / `A / B = C`
  (`qa/calc_check.py`, `qa/answer_check.py`). **A percent is written
  `A / B x 100 = C`, then "%" in words after it** ("1.20 / 40 x 100 = 3.00, so
  the yield is 3.00%"). `1.20 / 40 = 3.00%` FAILS both gates: they read it as a
  ratio of 3.00. At least one stated computation must land on the keyed
  option's number (answer_check). A rounded result keeps its decimals
  ("50 / 950 x 100 = 5.26"); a whole-number result must be exact.

### 1e. Tag — one per item

```
qa/section_mix.py       TAG = r"<!--\s*TAG:\s*([\w-]+)\s*(?:\|[^>]*?)?-->"
qa/outline_coverage.py  TAG = r"<!--\s*TAG:\s*([^>]*?)\s*-->"   (fields split on "|")
qa/giveaway_check.py    (same as section_mix)
generate_book.py        ITEM_TAG (same as section_mix)
```

On its own line after the key line and a blank line, exactly one per item:

```
<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->     chapter item
<!-- TAG: s3 | OUTLINE: 3.1.2 -->                            exam item
```

- Section `s1`-`s4` first. Chapter section: 02-04 `s1`; 05-11 `s2`; 12-16
  `s3`; 17 `s4`. A chapter item tagged for another section FAILS `section_mix`.
- `OUTLINE` = a code from the October 2025 outline (`outline_coverage.OUTLINE_CODES`),
  inside the item's section.
- `TEACH` (chapter items only) = the anchor of a heading **in the same file**
  that carries the same code:
  `## Breakeven, maximum gain and maximum loss (2.1.3) {#ch08-breakeven}`.
  A heading may carry two codes: `(1.2.1, 1.4)`. Anchors are `chNN-name`,
  unique in the book.
- Optional, same block: `<!-- TARGET: term -->` (a term the item wants decoded;
  probed by giveaway_check).

### 1f. VERIFY tags

```
strip_verify.py   removes [VERIFY: ...] before the publish build
build_sources.py  VERIFY_RE = r"\[VERIFY:[^\]]*\]"  (a cited refcache file stem -> Sources list)
```

- `[VERIFY: <refcache file stem or .txt name> <section/paragraph>]`, or a
  primary URL, **on the same physical line** as the claim: the teaching sentence
  or the key line. **Never on a distractor or in a stem.**
- One tag per checkable value: every rule number, dollar threshold, percentage,
  age, day count and effective date. The value is fetched, never remembered.
- A cited source must be in `tools/refcache/index.json` first. Only primary
  sources (CONVENTIONS section 4) may be cited.
- In-transition facts are hedged **in the printed sentence** as well
  ("as of October 2026 …; check finra.org"); the tag alone is not a hedge.

### 1g. Calculation annotation

```
qa/sie_calc.py   ANNOT = r"<!--\s*calc:(.*?)-->"
                 BODY  = type, then k=v pairs, then " -> ", then the result
```

`<!-- calc: <type> k=v k=v ... -> <result> -->` on its own line in the item
block (calculation items) or after the worked example (teaching). The arrow is
`->`; never write `-->` inside the comment. Types, parameters and the rounding
rule are listed in CONVENTIONS section 4b and the `qa/sie_calc.py` docstring.
Every item whose stem uses the calc lexicon (current yield, breakeven, NAV,
split, …) with numbers in it MUST carry one, or it fails as NAKED.

### 1h. FACT-CHECK comments

`<!-- FACT-CHECK: <the scenario fact> | <refcache file + passage> -->` in the
item block or after the teaching paragraph, for scenario facts no VERIFY tag
covers (a business-day count in a stem, a described account feature). Each
becomes a row in the file's `sme/` ledger.

### 1i. Comments

All HTML comments are stripped at build and never print. **Never put `-->` or
`<!--` inside a comment.** Check: `grep -c -- '-->' f` equals `grep -c -- '<!--' f`.

## 2. File shapes

**Teaching chapter (02-17):** h1 `# Chapter N: Title`; teaching sections under
`## Title (code) {#chNN-name}` headings; items in practice sets under
`### Practice set: …` headings (echoed as dividers in the chapter-end answers).
The interior is black and white: no color wrappers.

**Practice exam (18, 19), built by `tools/merge_exam.py --exam N`:** exactly
one h1 `# Practice Exam N` and exactly one section heading
`## Practice Exam N (75 questions, 105 minutes)` (`qa/exam_sections.py`), items
Q1-Q75 in mixed section order at exactly 12/33/23/7 (`qa/section_mix.py`),
sequence gates on the whole 75-key file (max run ≤ 2, 0 repeated 4-windows).
Drafts: `drafts/examN-a.md` (Q1-38, 6/17/12/3) and `drafts/examN-b.md`
(Q39-75, 6/16/11/4).

**Never start a paragraph with `**1. `** (bold number, period, space): it is a
flashcard to `strip_verify.FLASH_RE` and fails the 750/750/0 count. Procedure
steps use a plain list `1. ` or `**Step 1:**`.

## 3. Worked example (FORMAT ONLY — never reused in the book)

The issuer "Quillon Mills Inc.", this scenario, its numbers and its wording are
reserved for this example. No chapter or exam may use them.

````markdown
## Dividend yield (3.1.2) {#ch12-dividend-yield}

Dividend yield compares one year of dividends with today's share price: add up
the year's payments, then divide by the price. A company that pays quarterly
pays four times a year, so multiply one payment by four first.
[VERIFY: investor_gov_ex_dividend.txt (dividend basics)]

### Practice set: returns (Q7)

**Q7.** Quillon Mills Inc. pays a dividend of $0.30 per share every quarter, and its stock trades at $40. What is the stock's dividend yield?

A. 0.75%
B. 1.20%
C. 3.00%
D. 30.00%

### Answer key
**Q7: C** — Correct: the annual dividend is 4 x 0.30 = 1.20, and 1.20 / 40 x 100 = 3.00, so the yield is 3.00%. Why not the others: A uses one quarter's payment instead of the year's; B reads the annual dollar dividend as a percent; D moves the decimal point one place.

<!-- calc: dividend_yield dividend=1.20 price=40 -> 3.00% -->
<!-- FACT-CHECK: four payments a year for a quarterly payer | investor_gov_ex_dividend.txt -->
<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-dividend-yield -->
````

What the gates see: `measure` (4 options, key C), `section_mix` (s3 in a
chapter 12 file), `outline_coverage` (anchor `ch12-dividend-yield` in the same
file, heading code 3.1.2 = OUTLINE), `sie_calc` (1.20 / 40 = 3.00%, 2 decimals),
`calc_check` (4 x 0.30 = 1.20), `answer_check` (1.20 / 40 x 100 = 3.00 lands on option C), and `fix_exam_sequence` (if it
were an exam item, the "A …; B …; D …" clauses would be relabelled on a swap).

## 4. Command reference

```bash
python3 qa/measure.py manuscript/<file>.md             # structure, balance, length tell, sequence gates
python3 qa/section_mix.py manuscript [--strict]        # tags + exams 12/33/23/7
python3 qa/section_mix.py --part drafts/exam1-a.md drafts/exam1-b.md
python3 qa/outline_coverage.py manuscript              # OUTLINE + TEACH anchors
python3 qa/sie_calc.py manuscript/*.md                 # calc annotations
python3 qa/fig_order_check.py manuscript               # figure numbering by first appearance
python3 qa/exam_sections.py manuscript/18-practice-exam-1.md
python3 qa/answer_check.py manuscript/<file>.md
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md
python3 qa/giveaway_check.py manuscript
python3 qa/source_domain_check.py manuscript/*.md
PSI=../../RealEstate-PSI/Book-01-National/manuscript
python3 qa/cross_dupe.py manuscript/*.md --also "$PSI"   # PSI must parse 1,679 items
python3 qa/source_overlap.py manuscript/*.md --ref "$PSI"
python3 qa/shared_runs.py 7 manuscript/<file>.md "$PSI"
python3 tools/banned_targets.py [--exams] > <ledger>/taskNN-banned-targets.md
python3 tools/merge_exam.py --exam 1
python3 tools/fix_exam_sequence.py manuscript/18-practice-exam-1.md --n 75 --fixed 38 --lo 18 --hi 20 [--apply]
bash qa/run_all.sh                                     # every gate
```
