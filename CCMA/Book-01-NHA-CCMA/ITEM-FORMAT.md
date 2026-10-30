# Item format contract — NHA CCMA Exam Study Guide 2027 (CCMA Book 1)

Written 2026-10-28 from SIE Book 1's contract (the newest parser set) with the
CCMA domain tags. This file records exactly what the QA parsers in `qa/` and
`tools/` read. **If this file and a parser ever disagree, the parser wins**:
fix this file, not the parser. Read it with `CONVENTIONS.md` (a real tracked
file in the book root — never a symlink).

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
- Number `Q1..Qn` per file, **unique within the file**. `measure.py` keys items
  by number in one dict per file, so a duplicate number silently overwrites the
  earlier item. Exams number Q1-Q150 (part a = Q1-75, part b = Q76-150; the
  merge renumbers nothing and refuses anything but 1..150 in order).

### 1b. Options — `A.` to `D.`

```
qa/measure.py   OPT = r'^([A-D])\.\s+(.*)$'
```

- Column zero, uppercase A-D, period, space, text, one line each, each letter
  exactly once. Four options, one key (4 options is house style; the exam's
  option count is UNVERIFIED — EXAM-FACTS section 10).
- **A blank line MUST follow option D.** Only a blank line closes the "current
  option" state; without it the next unprefixed line glues onto option D's text
  and corrupts the length gates.
- **Numeric options stay in ascending order** (never permuted to balance
  letters): doses, volumes, vital-sign values, temperatures, needle gauges,
  counts. `tools/fix_exam_sequence.py` freezes such items automatically
  (`NUMERIC_OPT`), so their key letter is never moved at an exam seam.
- Units: one space between number and unit (`0.5 mL`, `98.6 °F`,
  `120/80 mm Hg`, `25 gauge`); the same unit on all four options.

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
  heading + key paragraph to the chapter end (02-16), or, for the exams (17,
  18), to "Answers and Explanations: Practice Exam N" on a new page right after
  the exam, labeled with the item's domain.

### 1d. Rationale template

```
**Qn: X** — Correct: <why the key is right, with its VERIFY tag>. Why not the others: A <the concrete error>; B <the concrete error>; D <the concrete error>.
```

- Exactly three clauses after "Why not the others:", separated by `; `, each
  **starting with its option letter and a space**, in letter order, ending with
  one period, and **no other semicolon after "Why not the others:"**.
  `tools/fix_exam_sequence.py` relies on this exact form when it swaps options
  at an exam seam (it refuses an item that does not match).
- Each clause names a real error ("is the subcutaneous angle", "skips the
  patient-identifier check"), never "is incorrect" or "is wrong".
- Arithmetic (dosage, conversions, BMI) is written `A x B = C` / `A / B = C`
  (`qa/calc_check.py`, `qa/answer_check.py`). **A percent is written
  `A / B x 100 = C`, then "%" in words after it.** At least one stated
  computation must land on the keyed option's number (answer_check). A rounded
  result keeps its decimals ("150 / 2.2 = 68.18, rounded to 68.2 kg"); a
  whole-number result must be exact.
- Temperature conversions are written out in the same form:
  `(98.6 - 32) x 5 / 9 = 37` or `37 x 9 / 5 + 32 = 98.6`.

### 1e. Tag — one per item

```
qa/domain_mix.py        TAG = r"<!--\s*TAG:\s*([\w-]+)\s*(?:\|[^>]*?)?-->"
qa/outline_coverage.py  TAG = r"<!--\s*TAG:\s*([^>]*?)\s*-->"   (fields split on "|")
qa/giveaway_check.py    (same as domain_mix)
generate_book.py        ITEM_TAG (same as domain_mix)
```

On its own line after the key line and a blank line, exactly one per item:

```
<!-- TAG: d3a | OUTLINE: 3A4 | TEACH: ch05-blood-pressure -->     chapter item
<!-- TAG: d3e | OUTLINE: 3E6 -->                                 exam item
```

- Domain code first: `d1 d2 d3a d3b d3c d3d d3e d3f d4 d5 d6 d7`
  (EXAM-FACTS section 5). Each chapter has ONE domain (CONVENTIONS section 10 /
  PLAN.md); a chapter item tagged for another domain FAILS `domain_mix`.
- `OUTLINE` = an NHA CCMA test-plan task code (`outline_coverage.OUTLINE_CODES`,
  127 codes): `1A`-`1E` (Domain 1 knowledge areas), `2A`-`2B`, `3A1`-`3A7`,
  `3B1`-`3B21`, `3C1`-`3C9`, `3D1`-`3D9`, `3E1`-`3E15`, `3F1`-`3F7`, `4A`-`4J`,
  `5A`-`5V`, `6A`-`6M`, `7A`-`7G`, inside the item's domain.
- `TEACH` (chapter items only) = the anchor of a heading **in the same file**
  that carries the same code: `## Blood pressure (3A4, 3A5) {#ch05-blood-pressure}`.
  A heading may carry several codes. Anchors are `chNN-name`, unique in the book.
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
- One tag per checkable value: every normal range, dose, needle gauge/length,
  angle, temperature, time limit, schedule interval, regulation number, day
  count and effective date. The value is fetched, never remembered.
- A cited source must be in `tools/refcache/index.json` first. Only CONVENTIONS
  section 4 tier-1 sources clear a tag alone; tier-2 values are attributed in
  print ("per the American Heart Association").
- Values that vary by source or setting (normal-range cut-offs, CLIA-waived
  menus, state scope of practice) are hedged **in the printed sentence**
  ("typically", "per your facility's policy", "check your state"); the tag alone
  is not a hedge.

### 1g. FACT-CHECK comments

`<!-- FACT-CHECK: <the scenario fact> | <refcache file + passage> -->` in the
item block or after the teaching paragraph, for scenario facts no VERIFY tag
covers. Each becomes a row in the file's `sme/` ledger.

### 1h. Comments

All HTML comments are stripped at build and never print. **Never put `-->` or
`<!--` inside a comment.** Check: `grep -c -- '-->' f` equals `grep -c -- '<!--' f`.

## 2. File shapes

**Teaching chapter (02-16):** h1 `# Chapter N: Title`; teaching sections under
`## Title (code) {#chNN-name}` headings; items in practice sets under
`### Practice set: …` headings (echoed as dividers in the chapter-end answers).
The interior is black and white: no color wrappers, no meaning carried by color
(tube colors are named in words, never shown as color).

**Practice exam (17, 18), built by `tools/merge_exam.py --exam N`:** exactly
one h1 `# Practice Exam N` and exactly one section heading
`## Practice Exam N (150 questions, 150 minutes)` (`qa/exam_sections.py`),
items Q1-Q150 in mixed domain order at exactly the test-plan split
15/8/14/28/15/9/12/6/12/12/12/7 (`qa/domain_mix.py`), sequence gates on the whole
150-key file (max run ≤ 2, 0 repeated 4-windows). Drafts: `drafts/examN-a.md`
(Q1-75) and `drafts/examN-b.md` (Q76-150) at `domain_mix.PART_MIX`.

**Never start a paragraph with `**1. `** (bold number, period, space): it is a
flashcard to `strip_verify.FLASH_RE` and fails the 900/900/0 count. Procedure
steps use a plain list `1. ` or `**Step 1:**`.

## 3. Worked example (FORMAT ONLY — never reused in the book)

The patient "Mr. Quinby Tallis", this scenario, its numbers and its wording are
reserved for this example. No chapter or exam may use them.

````markdown
## Dosage calculations for oral and injectable medications (1C) {#ch03-dosage-math}

To find how much to give, divide the ordered dose by the strength on the label
(dose on hand per unit), then multiply by that unit: ordered / on hand x
quantity. Check that both doses use the same unit first; convert if they do not.
[VERIFY: fda_<cached label page> (strength statement)]

### Practice set: dosage math (Q7)

**Q7.** A provider orders 250 mg of a liquid antibiotic for Mr. Quinby Tallis. The bottle reads 125 mg per 5 mL. How many milliliters should the medical assistant prepare?

A. 2 mL
B. 5 mL
C. 10 mL
D. 12.5 mL

### Answer key
**Q7: C** — Correct: 250 / 125 = 2 doses on hand, and 2 x 5 = 10 mL. Why not the others: A stops at the ratio and forgets each dose on hand is 5 mL; B gives one labeled dose (125 mg); D multiplies 2.5 by 5 after dividing the wrong way.

<!-- FACT-CHECK: ordered / on hand x quantity formula | <cached source + passage> -->
<!-- TAG: d1 | OUTLINE: 1C | TEACH: ch03-dosage-math -->
````

What the gates see: `measure` (4 options, key C), `domain_mix` (d1 in a
chapter 03 file), `outline_coverage` (anchor `ch03-dosage-math` in the same
file, heading code 1C = OUTLINE), `calc_check` (250 / 125 = 2; 2 x 5 = 10),
`answer_check` (2 x 5 = 10 lands on option C), and `fix_exam_sequence` (all
four options are numbers with a unit, so the item would be frozen at an exam
seam; a non-numeric item's "A …; B …; D …" clauses would be relabelled on a
swap).

## 4. Command reference

```bash
python3 qa/measure.py manuscript/<file>.md             # structure, balance, length tell, sequence gates
python3 qa/domain_mix.py manuscript [--strict]         # tags + exams at the 150-item test-plan split
python3 qa/domain_mix.py --part drafts/exam1-a.md drafts/exam1-b.md
python3 qa/outline_coverage.py manuscript              # OUTLINE + TEACH anchors
python3 qa/fig_order_check.py manuscript [--drafting]  # figure numbering by first appearance
python3 qa/exam_sections.py manuscript/17-practice-exam-1.md
python3 qa/answer_check.py manuscript/<file>.md
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md
python3 qa/giveaway_check.py manuscript
python3 qa/source_domain_check.py manuscript/*.md
CPT=../../Phlebotomy/Book-01-NHA-CPT/manuscript
python3 qa/cross_dupe.py manuscript/*.md --also "$CPT"
python3 qa/source_overlap.py manuscript/*.md --ref "$CPT"
python3 qa/shared_runs.py 7 manuscript/<file>.md "$CPT"
python3 tools/banned_targets.py [--exams] > exam-briefs/banned-targets-chapters.md
python3 tools/merge_exam.py --exam 1
python3 tools/fix_exam_sequence.py manuscript/17-practice-exam-1.md [--n 150 --fixed 75 --lo 36 --hi 39] [--apply]
bash qa/run_all.sh                                     # every gate
```
