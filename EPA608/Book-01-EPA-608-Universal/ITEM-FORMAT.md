# Item format contract — EPA 608 Universal Exam Study Guide 2027 (EPA608 Book 1)

Written 2026-11-12 from CRCST Book 1's contract (itself from CCMA and SIE) with
the EPA 608 section tags (core, t1, t2, t3) and the book's outline codes. This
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
  by number; a duplicate silently overwrites). Exams number Q1-Q100 in section
  order: Core Q1-25, Type I Q26-50, Type II Q51-75, Type III Q76-100. Each lane
  draft is already numbered in its final range; the merge renumbers nothing.
- A negative stem is allowed only with a bolded **NOT** or **EXCEPT**
  ("Which of these is **NOT** a permitted release?"). No "all of the above" or
  "none of the above" options.

### 1b. Options — `A.` to `D.`

```
qa/measure.py   OPT = r'^([A-D])\.\s+(.*)$'
```

- Column zero, uppercase A-D, period, space, text, one line each, each letter
  exactly once. Four options, one best answer.
- **A blank line MUST follow option D.** Only a blank line closes the "current
  option" state; without it the next line glues onto option D.
- **Numeric options stay in ascending order** (never permuted to balance
  letters): pressures, vacuum levels, percentages, pounds, temperatures, days,
  years. `tools/fix_exam_sequence.py` freezes such items automatically
  (`NUMERIC_OPT`, which knows psig, psia, in Hg, mm Hg absolute, microns, lb,
  °F, percent, days, years).
- Units: one space between number and unit (`4 in Hg`, `25 lb`, `130 °F`,
  `30 days`); the same unit on all four options; say psig or psia, never bare
  "psi" where the difference matters.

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
  heading + key to the chapter end (02-11), or, for the exams (12, 13, 14), to
  "Answers and Explanations: Universal Practice Exam N" on a new page right
  after the exam, labeled with the item's section (Core / Type I / II / III).

### 1d. Rationale template

```
**Qn: X** — Correct: <why the key is right> [VERIFY: <file> (<paragraph>)]. Why not the others: A <the concrete error>; B <the concrete error>; D <the concrete error>.
```

- Exactly three clauses after "Why not the others:", separated by `; `, each
  **starting with its option letter and a space**, in letter order, ending with
  one period, and **no other semicolon after "Why not the others:"**.
  `tools/fix_exam_sequence.py` relies on this exact form.
- Each clause names a real error ("applies the comfort-cooling rate to a
  supermarket system", "is the level for equipment made before November 15,
  1993"), never "is incorrect" or "is wrong".
- Arithmetic is written `A x B = C` / `A / B = C` (`qa/calc_check.py`,
  `qa/answer_check.py`). **A percent is written `A / B x 100 = C`, then "%" in
  words after it.** At least one stated computation lands on the keyed option's
  number (answer_check). A rounded result keeps its decimals; a whole-number
  result must be exact. Gauge to absolute: `45 + 14.7 = 59.7` psia.

### 1e. Tag — one per item

```
qa/domain_mix.py        TAG = r"<!--\s*TAG:\s*([\w-]+)\s*(?:\|[^>]*?)?-->"
qa/outline_coverage.py  TAG = r"<!--\s*TAG:\s*([^>]*?)\s*-->"   (fields split on "|")
qa/giveaway_check.py    (same as domain_mix)
generate_book.py        ITEM_TAG (same as domain_mix)
```

On its own line after the key line and a blank line, exactly one per item:

```
<!-- TAG: t2 | OUTLINE: II.2 | TEACH: ch09-leak-rate-thresholds -->     chapter item
<!-- ANCHOR: ch09-leak-rate-thresholds -->                                 exam item (audit)
<!-- TAG: t2 | OUTLINE: II.2 -->                                           exam item
```

- Section code first: `core t1 t2 t3`. Each chapter has ONE section
  (CONVENTIONS §10); a chapter item tagged for another section FAILS `domain_mix`.
- `OUTLINE` = one of the 24 book codes (`outline_coverage.OUTLINE_TOPICS`;
  PLAN.md §3): `C.1`-`C.7` (core), `I.1`-`I.4` (t1), `II.1`-`II.6` (t2),
  `III.1`-`III.7` (t3), inside the item's section (`II.2` only on a t2 item).
- `TEACH` (chapter items only) = the anchor of a heading **in the same file**
  that carries the same code:
  `## Leak-rate thresholds (II.2) {#ch09-leak-rate-thresholds}`. A heading may
  carry several codes `(II.3, II.4)`. Anchors are `chNN-name`, unique in the book.
- Exam items carry `<!-- ANCHOR: chNN-name -->` (the lane anchor they test) on
  the line before the TAG; it never prints.
- Optional, same block: `<!-- TARGET: term -->` (probed by giveaway_check).

### 1f. VERIFY tags

```
strip_verify.py   removes [VERIFY: ...] before the publish build
build_sources.py  VERIFY_RE = r"\[VERIFY:[^\]]*\]"  (a cited refcache file stem -> Sources list)
```

- `[VERIFY: <refcache file stem> (<paragraph or heading>)]` **on the same
  physical line** as the claim: the teaching sentence or the key line. **Never
  on a distractor or in a stem.**
- One tag per checkable value: every leak-rate percentage, pound threshold,
  day count, vacuum level, pressure, temperature, date, penalty figure,
  record-retention period and regulation section. The value is read in the
  cached text, never remembered (`tools/refcache/KEY-FACTS.md` points to it).
- A cited source must be in `tools/refcache/index.json` first. Only CONVENTIONS
  §4 tier-1 sources clear a tag alone.
- Values that the rule ties to a condition (refrigerant class, charge size,
  equipment date, appliance type) state that condition **in the printed
  sentence**; the tag alone is not a qualifier.

### 1g. FACT-CHECK comments

`<!-- FACT-CHECK: <the scenario fact> | <refcache file + passage> -->` in the
item block or after the teaching paragraph, for scenario facts no VERIFY tag
covers. Each becomes a row in the file's `sme/` ledger.

### 1h. Comments

All HTML comments are stripped at build and never print. **Never put `-->` or
`<!--` inside a comment.** Check: `grep -c -- '-->' f` equals `grep -c -- '<!--' f`.

## 2. File shapes

**Teaching chapter (02-11):** h1 `# Chapter N: Title`; teaching sections under
`## Title (code) {#chNN-name}` headings; items in practice sets under
`### Practice set: …` headings (echoed as dividers in the chapter-end answers).
B&W: colors named in words, never shown.

**Universal practice exam (12, 13, 14), built by `tools/merge_exam.py --exam N`:**

```
# Universal Practice Exam N
<intro: no official time limit; answer sheet; score each section separately>
## Universal Practice Exam N (100 questions)
### Section 1: Core (Questions 1-25)
**Q1.** ... **Q25.**
### Section 2: Type I (Questions 26-50)
### Section 3: Type II (Questions 51-75)
### Section 4: Type III (Questions 76-100)
```

Exactly one h1, exactly one `## ... (100 questions)` heading (no minutes), the
four h3 dividers in order, each directly before Q1/Q26/Q51/Q76
(`qa/exam_sections.py`); tags exactly 25 per section inside their ranges
(`qa/domain_mix.py`); sequence gates on the whole 100-key file (max run ≤ 2,
0 repeated 4-windows; letters 24-26 each after `fix_exam_sequence.py`).
Drafts: `drafts/examN-core.md`, `-t1.md`, `-t2.md`, `-t3.md` (`domain_mix.py --part`).

**Never start a paragraph with `**1. `** (bold number, period, space): it is a
flashcard to `strip_verify.FLASH_RE` and fails the 800/800/0 count.

## 3. Worked example (FORMAT ONLY — never reused in the book)

The technician "Ms. Odalys Vantreese", "Harbor Lane Bakery", this scenario,
its numbers and its wording are reserved for this example. No chapter or exam
may use them.

````markdown
## Recovery from a small appliance (I.2) {#ch08-small-appliance-recovery}

How much refrigerant you must recover from a small appliance depends on two
things: when your recovery equipment was made, and whether the appliance's
compressor still runs. With equipment made on or after November 15, 1993, you
recover 90 percent when the compressor works and 80 percent when it does not;
the other option is to pull the appliance down to 4 inches of mercury vacuum.
[VERIFY: cfr40_82_156 ((b))]

### Practice set: small-appliance recovery (Q7)

**Q7.** Ms. Odalys Vantreese is recovering refrigerant from a reach-in display cooler at Harbor Lane Bakery. The cooler is a small appliance holding 20 oz of refrigerant, its compressor will not run, and her recovery machine was built in 2019. What is the least amount she must recover to meet the percentage requirement?

A. 14 oz
B. 16 oz
C. 18 oz
D. 20 oz

### Answer key
**Q7: B** — Correct: with post-1993 equipment and a compressor that does not run, the rule is 80 percent, and 20 x 0.8 = 16 oz [VERIFY: cfr40_82_156 ((b)(2))]. Why not the others: A is 70 percent, a figure that is not in the rule; C is the 90 percent level that applies only when the compressor works; D is the full charge, more than the rule requires.

<!-- FACT-CHECK: reach-in display cooler counts as a small appliance only if factory-sealed with 5 lb or less | cfr40_82_152 "Small appliance" -->
<!-- TAG: t1 | OUTLINE: I.2 | TEACH: ch08-small-appliance-recovery -->
````

What the gates see: `measure` (4 options, key B), `domain_mix` (t1 in a
chapter 08 file), `outline_coverage` (anchor `ch08-small-appliance-recovery`
in the same file, heading code I.2 = OUTLINE), `calc_check` (20 x 0.8 = 16),
`answer_check` (20 x 0.8 = 16 lands on option B), and `fix_exam_sequence`
(all four options are numbers with a unit, so the item would be frozen at an
exam seam; a non-numeric item's "A …; B …; D …" clauses would be relabelled on
a swap). The example was run through those gates at the scaffold.

## 4. Command reference

```bash
python3 qa/measure.py manuscript/<file>.md             # structure, balance, length tell, sequence gates
python3 qa/domain_mix.py manuscript [--strict]         # tags + exams at 25/25/25/25 in section order
python3 qa/domain_mix.py --part drafts/exam1-core.md drafts/exam1-t1.md drafts/exam1-t2.md drafts/exam1-t3.md
python3 qa/outline_coverage.py manuscript              # OUTLINE + TEACH anchors
python3 qa/fig_order_check.py manuscript [--drafting]  # figure numbering by first appearance
python3 qa/exam_sections.py [--strict] manuscript/12-practice-exam-1.md
python3 qa/answer_check.py manuscript/<file>.md
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md
python3 qa/giveaway_check.py manuscript
python3 qa/source_domain_check.py manuscript/*.md
python3 qa/cross_dupe.py manuscript                    # no --also: no same-field sibling book
python3 qa/source_overlap.py manuscript/*.md
python3 qa/shared_runs.py 7 manuscript/<file>.md tools/refcache
python3 tools/banned_targets.py [--exams] > exam-briefs/banned-targets-chapters.md
python3 tools/merge_exam.py --exam 1                   # 2, 3
python3 tools/fix_exam_sequence.py manuscript/13-practice-exam-2.md [--n 100 --fixed 25 --lo 24 --hi 26] [--apply]
bash qa/run_all.sh                                     # every gate
```
