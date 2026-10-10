# Item format contract — NHA Phlebotomy Exam Study Guide (Phlebotomy Book 1)

Derived from the QA parsers in `qa/` (cloned 2026-10-08 from the HESI A2 Book 1
toolchain), not invented. If this file and a parser ever disagree, **the parser
wins** — fix this file, not the parser. Read it together with the ledger
`CONVENTIONS.md` (`.superpowers/sdd/2026-10-08-phlebotomy-cpt-book1/CONVENTIONS.md`).

## 1. The parsed structures

### 1a. Stem — `**Qn.**`

```
qa/measure.py        STEM = r'^\*\*Q(\d+)\.\*\*\s*(.*)$'
qa/domain_mix.py     STEM = r"^\*\*Q(\d+)\.\*\*"
qa/exam_sections.py  STEM = r"^\*\*Q(\d+)\.\*\*"
```

- **Column zero.** No leading space, no list or blockquote nesting. An indented
  stem is invisible: the item silently vanishes from every count.
- `**Q` + digits + `.**` (a **period**), then the whole question **on the same
  physical line**.
- Number `Q1..Qn` per file, **unique within the file**. `measure.py` keys items
  by number in one dict per file: a duplicate number silently overwrites the
  earlier item. The exams number Q1-Q100 (part a = Q1-50, part b = Q51-100; the
  merge renumbers nothing).

### 1b. Options — `A.` to `D.`

```
qa/measure.py   OPT = r'^([A-D])\.\s+(.*)$'
```

- Column zero, uppercase A-D, period, space(s), text, one line each, each letter
  exactly once. Never repeat a letter (it breaks wrap detection).
- **A blank line MUST follow option D.** Only a blank line closes the "current
  option" state; without it the next unprefixed line (a TAG or FACT-CHECK comment)
  glues onto option D's text and corrupts the length gates.
- Four options, one key (house style; the number of options on the real exam is
  UNVERIFIED and is never stated as fact).

### 1c. Answer key — `**Qn: X**`

```
qa/measure.py           KEY = r'^\*\*Q(\d+):\s*([A-D])\*\*'
qa/answer_check.py      KEY = r'^\*\*Q(\d+):\s*([A-D])\*\*\s*(?:—|-)?\s*(.*)$'
qa/distractor_check.py  (same; LABEL = "Why not the others")
generate_book.py        ANSWER_KEY_HEADING = r"^#{2,4}\s+Answer key\s*$"
```

- A **colon** after the number (`**Q1: B**`), not a period. Mixing them up is the
  easiest error in the format (the item shows as "missing key").
- The key sits on the line **immediately after** a `### Answer key` heading, and
  the whole rationale is **one physical line** (the parsers capture to the first
  newline; `generate_book.py` lifts the heading + the key paragraph to the chapter
  end, or for 09-/10- to the back matter).

### 1d. Rationale template (house style; distractor_check enforces the label)

```
**Qn: X** — Correct: <why the key is right, with its [VERIFY] tag>. Why not the others: A <the concrete error>; B <...>; D <...>.
```

- Explain the key first, then **one clause per distractor naming a real error**
  (never "is incorrect"). The label is **"Why not the others:"**, NOT the
  TEAS/HESI "Wrong paths:" (the sibling label is a guaranteed 7-word shared run).
- `qa/distractor_check.py` FAILS any key line whose rationale states arithmetic
  (`9 + 1`, `4.5 / 9`) but lacks "Why not the others" in that line or the next two.
- Arithmetic: `A x B = C`, `A / B = C`, rounding with `->`, never a bare hyphen
  after `=` (calc_check / answer_check recompute it; at least one stated
  computation must land on the keyed value).

### 1e. Tag — one per item

```
qa/domain_mix.py     TAG = r"<!--\s*TAG:\s*([\w-]+)\s*-->"
qa/giveaway_check.py (same)
```

- On its own line after the key line, **after a blank line**:
  `<!-- TAG: d1 -->`. Exactly one per item.
- Allowed: `core` (Ch2 only), `d1` (Ch3), `d2` (Ch4), `d3` (Ch5, Ch6), `d4` (Ch7),
  `d5` (Ch8). Exam items (09-, 10-) carry only `d1`-`d5`; a `core` tag in an exam
  FAILS `domain_mix` (Core Knowledge is woven into domain items, as on the real
  exam). A chapter item tagged for another chapter's domain FAILS.

### 1f. Other comments inside an item block

All HTML comments are stripped at build (`generate_book.clean_chapter`), so they
never print. Each sits on its own line after the key, after the blank line:

- `<!-- FACT-CHECK: <the scenario fact> | <source> -->` — any fact stated in a
  stem or scenario that the rationale's VERIFY tag does not cover. Each becomes an
  `SME-PUNCHLIST.md` row (Task 14).
- `<!-- TARGET: term1, term2 -->` — optional: a term the item is built on that
  must NOT appear in any teaching, rationale or glossary line (giveaway_check
  probes it; BLOCKING in an exam, advisory in a chapter). Use it for terminology
  items that want a word decoded from its parts.
- `<!-- OUTLIER-OK: table-lookup -->` — only for a true table-lookup item, placed
  AFTER the stem (README in `qa/`).
- **Never put `-->` or `<!--` inside a comment** (it ends the strip early and
  prints the note). Check: `grep -c -- '-->' f` equals `grep -c -- '<!--' f`.

### 1g. VERIFY tags

`[VERIFY: <source> <section>]` on the **same physical line** as the claim it
verifies: on the key line (or the teaching sentence), **never on a distractor
line** (a tag on a wrong option is an answer leak). Sources: spec section 5
table (e.g. `[VERIFY: OSHA 29 CFR 1910.1030(d)(4)(iii)(A)]`,
`[VERIFY: CDC Isolation Precautions 2007 III.A]`, `[VERIFY: VCU Order of Draw 2025 + MLabs]`).
The section is FETCHED, never cited from memory. `strip_verify.py` removes every
`[...VERIFY...]` span into `manuscript-publish/` before the publish build.

## 2. File shapes

**Teaching chapter (02-08):** wrapped in its domain color div, items in practice
sets under `### ` headings (echoed as dividers in the chapter-end answers):

```
::: {.sec-d3}

# Chapter 5: Routine Collections I — Equipment, Tubes and Order of Draw

...teaching...

### Practice set: needles and holders (Q1-Q12)

**Q1.** ...
...

:::
```

| File | Wrapper | Tag |
|---|---|---|
| 02 | `::: {.sec-core}` | core |
| 03 | `::: {.sec-d1}` | d1 |
| 04 | `::: {.sec-d2}` | d2 |
| 05, 06 | `::: {.sec-d3}` | d3 |
| 07 | `::: {.sec-d4}` | d4 |
| 08 | `::: {.sec-d5}` | d5 |

00, 01, 09, 10 and 99 carry no `.sec-*` wrapper.

**Practice exam (09-, 10-), built by `tools/merge_exam.py --exam N`:** exactly
one h1 `# Practice Exam N` and exactly one section heading
`## Practice Exam N (100 questions, 100 minutes)` (`qa/exam_sections.py`), items
Q1-Q100 in mixed domain order at exactly 26/20/28/12/14 (`qa/domain_mix.py`),
sequence gates on the whole 100-key file (max run <= 2, 0 repeated 4-windows).
Each item keeps its own `### Answer key` + key line in the source; the build
moves the keys to "Answers and Explanations: Practice Exam N" at the start of the
back matter. Drafts: `drafts/examN-a.md` (Q1-50) and `drafts/examN-b.md`
(Q51-100), each 13/10/14/6/7 (`python3 qa/domain_mix.py --part drafts/examN-a.md`).

**Never start a paragraph with `**1. `** (bold number, period, space): it is a
flashcard to `strip_verify.FLASH_RE` and fails the 650/650/0 count. Procedure
steps use a plain list `1. ` or `**Step 1:**`.

## 3. Worked example (FORMAT ONLY — never reuse this item, its scenario or its wording in the book)

```
**Q1.** At an outpatient draw station, a phlebotomist calls a patient back from the waiting room and the patient answers to the name. What should the phlebotomist do next?

A. Begin the draw, since the patient answered to the name
B. Ask the patient to state full name and date of birth
C. Check the requisition name against the waiting-room sign-in sheet
D. Confirm the patient's identity by reading the name aloud and asking for a nod

### Answer key
**Q1: B** — Correct: answering to a called name does not confirm identity; the patient states two identifiers, which are matched to the requisition before any collection [VERIFY: Joint Commission NPSG.01.01.01]. Why not the others: A treats a response to a called name as identification; C compares two documents instead of the patient; D lets the patient agree to a name rather than state it.

<!-- FACT-CHECK: outpatients without an ID band are identified verbally with two identifiers | Joint Commission NPSG page + MedlinePlus venipuncture -->

<!-- TAG: d2 -->
```

| Element | Rule |
|---|---|
| Stem | 1a — column zero, one line, scenario + "What should the phlebotomist do next?" |
| Options | 1b — four, parallel in form and length; the key is not the only hedged or two-clause option |
| Blank line after D | 1b — required |
| Key line | 1c/1d — colon, one line, "Correct: ... Why not the others: ..." with a real error per distractor |
| VERIFY | 1g — on the key line only |
| FACT-CHECK, TAG | 1f/1e — own lines, after a blank line; one tag |

## 4. Command reference

```bash
python3 qa/measure.py manuscript/<file>.md             # structure, balance, length tell, sequence gates
python3 qa/domain_mix.py manuscript [--strict]         # tags + exam 26/20/28/12/14
python3 qa/exam_sections.py manuscript/09-practice-exam-1.md
python3 qa/answer_check.py manuscript/<file>.md        # stated arithmetic is true
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md
python3 qa/giveaway_check.py manuscript
for S in ../../TEAS/Book-01-TEAS7/manuscript ../../HESI/Book-01-HESI-A2/manuscript ../../PTCB-Exam-Prep/manuscript; do
  python3 qa/cross_dupe.py manuscript/*.md --also "$S"
  python3 qa/source_overlap.py manuscript/*.md --ref "$S"
  python3 qa/shared_runs.py 7 manuscript/<file>.md "$S"
done
bash qa/run_all.sh                                     # every gate
```
