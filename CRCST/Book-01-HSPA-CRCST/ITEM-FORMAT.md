# Item format contract — CRCST Exam Study Guide 2027 (CRCST Book 1)

Written 2026-11-03 from CCMA Book 1's contract (itself from SIE Book 1, the
newest parser set) with the CRCST section tags and S1 outline codes. This file records exactly what the QA parsers in `qa/` and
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
  letters): temperatures, exposure and dry times, pressures, humidity
  percents, air changes, clearances, weights, counts. `tools/fix_exam_sequence.py` freezes such items automatically
  (`NUMERIC_OPT`), so their key letter is never moved at an exam seam.
- Units: one space between number and unit (`270 °F`, `4 minutes`, `25 lb`,
  `18 in`, `27 psi`); the same unit on all four options.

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
  heading + key paragraph to the chapter end (02-14), or, for the exams (15,
  16), to "Answers and Explanations: Practice Exam N" on a new page right after
  the exam, labeled with the item's content section.

### 1d. Rationale template

```
**Qn: X** — Correct: <why the key is right, with its VERIFY tag>. Why not the others: A <the concrete error>; B <the concrete error>; D <the concrete error>.
```

- Exactly three clauses after "Why not the others:", separated by `; `, each
  **starting with its option letter and a space**, in letter order, ending with
  one period, and **no other semicolon after "Why not the others:"**.
  `tools/fix_exam_sequence.py` relies on this exact form when it swaps options
  at an exam seam (it refuses an item that does not match).
- Each clause names a real error ("is a semi-critical item, so high-level
  disinfection is the floor, not sterilization", "skips the visual inspection
  under magnification"), never "is incorrect" or "is wrong".
- Arithmetic (dilution ratios, unit conversions, load weights) is written `A x B = C` / `A / B = C`
  (`qa/calc_check.py`, `qa/answer_check.py`). **A percent is written
  `A / B x 100 = C`, then "%" in words after it.** At least one stated
  computation must land on the keyed option's number (answer_check). A rounded
  result keeps its decimals ("25 / 2.2 = 11.36, rounded to 11.4 kg"); a
  whole-number result must be exact.
- Temperature conversions are written out in the same form:
  `(270 - 32) x 5 / 9 = 132.22`, rounded to 132.2 °C, or `132 x 9 / 5 + 32 = 269.6`.

### 1e. Tag — one per item

```
qa/domain_mix.py        TAG = r"<!--\s*TAG:\s*([\w-]+)\s*(?:\|[^>]*?)?-->"
qa/outline_coverage.py  TAG = r"<!--\s*TAG:\s*([^>]*?)\s*-->"   (fields split on "|")
qa/giveaway_check.py    (same as domain_mix)
generate_book.py        ITEM_TAG (same as domain_mix)
```

On its own line after the key line and a blank line, exactly one per item:

```
<!-- TAG: s4 | OUTLINE: 4.III.A | TEACH: ch11-bowie-dick -->     chapter item
<!-- TAG: s2 | OUTLINE: 2.VI.B -->                               exam item
```

- Section code first: `s1 s2 s3 s4 s5 s6 s7` (EXAM-FACTS section 4). Each
  chapter has ONE section (CONVENTIONS section 10 / PLAN.md); a chapter item
  tagged for another section FAILS `domain_mix`.
- `OUTLINE` = an HSPA CRCST content-outline topic code in the form
  section.roman.letter (`outline_coverage.OUTLINE_CODES`, 143 codes from S1,
  revised November 2023): e.g. `1.I.A`-`1.V.B`, `2.I.A`-`2.VI.H`,
  `3.I.A`-`3.VI.D`, `4.I.A`-`4.IX.C`, `5.I.A`-`5.V.F`, `6.I.A`-`6.V.D`,
  `7.I.A`-`7.III.B`, inside the item's section (`4.III.A` only on an s4 item).
  The codes are numbers only: the outline's topic wording is never printed.
- `TEACH` (chapter items only) = the anchor of a heading **in the same file**
  that carries the same code: `## The Bowie-Dick test (4.III.A, 4.III.B) {#ch11-bowie-dick}`.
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
- One tag per checkable value: every temperature, exposure/dry time,
  pressure, humidity or air-change value, test frequency, storage clearance,
  regulation number, day count and effective date. The value is fetched, never remembered.
- A cited source must be in `tools/refcache/index.json` first. Only CONVENTIONS
  section 4 tier-1 sources clear a tag alone; AAMI/AORN/ASHRAE are named only,
  never quoted, and never the sole source of a printed value.
- Values that vary by device, sterilizer or setting (cycle parameters, test
  frequencies, environmental ranges) are hedged **in the printed sentence**
  ("typically", "follow the IFU", "per your department's policy"); the tag
  alone is not a hedge.

### 1g. FACT-CHECK comments

`<!-- FACT-CHECK: <the scenario fact> | <refcache file + passage> -->` in the
item block or after the teaching paragraph, for scenario facts no VERIFY tag
covers. Each becomes a row in the file's `sme/` ledger.

### 1h. Comments

All HTML comments are stripped at build and never print. **Never put `-->` or
`<!--` inside a comment.** Check: `grep -c -- '-->' f` equals `grep -c -- '<!--' f`.

## 2. File shapes

**Teaching chapter (02-14):** h1 `# Chapter N: Title`; teaching sections under
`## Title (code) {#chNN-name}` headings; items in practice sets under
`### Practice set: …` headings (echoed as dividers in the chapter-end answers).
The interior is black and white: no color wrappers, no meaning carried by color
(indicator color changes and tag colors are named in words, never shown as color).

**Practice exam (15, 16), built by `tools/merge_exam.py --exam N`:** exactly
one h1 `# Practice Exam N` and exactly one section heading
`## Practice Exam N (150 questions, 180 minutes)` (`qa/exam_sections.py`),
items Q1-Q150 in mixed section order at exactly the S1 split
22/32/32/32/13/7/12 (`qa/domain_mix.py`), sequence gates on the whole
150-key file (max run ≤ 2, 0 repeated 4-windows). Drafts: `drafts/examN-a.md`
(Q1-75) and `drafts/examN-b.md` (Q76-150) at `domain_mix.PART_MIX`.

**Never start a paragraph with `**1. `** (bold number, period, space): it is a
flashcard to `strip_verify.FLASH_RE` and fails the 900/900/0 count. Procedure
steps use a plain list `1. ` or `**Step 1:**`.

## 3. Worked example (FORMAT ONLY — never reused in the book)

The technician "Mr. Quinby Tallis", this scenario, its numbers and its wording are
reserved for this example. No chapter or exam may use them.

````markdown
## Mixing cleaning chemistry to the label (2.II.C) {#ch05-dilution}

Mix a detergent at the dilution its manufacturer's instructions for use (IFU)
state: the amount of concentrate per unit of water, multiplied by the water
volume. Too little leaves soil behind; too much can leave residue and harm
instruments. Measure, never pour by eye. [VERIFY: <cached CDC/FDA page> (follow the IFU)]

### Practice set: chemistry at the sink (Q7)

**Q7.** A detergent label in the decontamination area calls for 0.5 oz of concentrate per gallon of water. Mr. Quinby Tallis is filling a sink with 4 gallons of water. How many ounces of concentrate should he add?

A. 0.5 oz
B. 2 oz
C. 4 oz
D. 8 oz

### Answer key
**Q7: B** — Correct: 0.5 x 4 = 2 oz, the label rate times the water volume. Why not the others: A is the rate for one gallon, not four; C adds one ounce per gallon, double the label rate; D doubles the correct amount, which the IFU does not allow.

<!-- FACT-CHECK: concentrate x volume dilution method | <cached source + passage> -->
<!-- TAG: s2 | OUTLINE: 2.II.C | TEACH: ch05-dilution -->
````

What the gates see: `measure` (4 options, key B), `domain_mix` (s2 in a
chapter 05 file), `outline_coverage` (anchor `ch05-dilution` in the same file,
heading code 2.II.C = OUTLINE), `calc_check` (0.5 x 4 = 2), `answer_check`
(0.5 x 4 = 2 lands on option B), and `fix_exam_sequence` (all four options are
numbers with a unit, so the item would be frozen at an exam seam; a
non-numeric item's "A …; B …; D …" clauses would be relabelled on a swap).

## 4. Command reference

```bash
python3 qa/measure.py manuscript/<file>.md             # structure, balance, length tell, sequence gates
python3 qa/domain_mix.py manuscript [--strict]         # tags + exams at the 150-item S1 split
python3 qa/domain_mix.py --part drafts/exam1-a.md drafts/exam1-b.md
python3 qa/outline_coverage.py manuscript              # OUTLINE + TEACH anchors
python3 qa/fig_order_check.py manuscript [--drafting]  # figure numbering by first appearance
python3 qa/exam_sections.py [--strict] manuscript/15-practice-exam-1.md
python3 qa/answer_check.py manuscript/<file>.md
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md
python3 qa/giveaway_check.py manuscript
python3 qa/source_domain_check.py manuscript/*.md
CCMA=../../CCMA/Book-01-NHA-CCMA/manuscript; CPT=../../Phlebotomy/Book-01-NHA-CPT/manuscript
python3 qa/cross_dupe.py manuscript/*.md --also "$CCMA" --also "$CPT"
python3 qa/source_overlap.py manuscript/*.md --ref "$CCMA" --ref "$CPT"
python3 qa/shared_runs.py 7 manuscript/<file>.md "$CCMA"
python3 tools/banned_targets.py [--exams] > exam-briefs/banned-targets-chapters.md
python3 tools/merge_exam.py --exam 1
python3 tools/fix_exam_sequence.py manuscript/16-practice-exam-2.md [--n 150 --fixed 75 --lo 36 --hi 39] [--apply]
bash qa/run_all.sh                                     # every gate
```
