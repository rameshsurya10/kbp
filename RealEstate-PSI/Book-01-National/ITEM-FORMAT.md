# Item format contract — RealEstate-PSI Book 1

This document is derived directly from the QA parsers in `qa/`, not invented. Every
rule below is traced to a specific regex, with file and line number, so that any
later chapter task (3a–3j, ~1,355 items total) produces text those parsers actually
read as an item. If this file and the parser ever disagree, the parser wins — fix
this file, not the parser.

## 1. The parsed structures

### 1a. The question stem

```
qa/measure.py:6       STEM = re.compile(r'^\*\*Q(\d+)\.\*\*\s*(.*)$', re.M)
qa/answer_check.py:25 STEM = re.compile(r'^\*\*Q(\d+)\.\*\*', re.M)
```

- **The line must begin at column zero — no leading whitespace of any kind.**
  `STEM` is `^`-anchored and nothing in `measure.py` or `answer_check.py` strips
  leading whitespace before matching. Verified: `STEM.match("  **Q1.** A property
  sells...")` returns `None`. An indented stem is not reported as an error — it is
  simply invisible to the parser and the item silently vanishes (not counted in
  `stems=`, not flagged as bad). The most common way to introduce this by accident:
  nesting an item inside a Markdown list or blockquote, or pasting from an indented
  template — check for stray leading spaces/tabs before every `**Qn.**` line.
- After the column-zero `**Q`, one or more digits, then literal `.**`.
- `measure.py`'s pattern also captures the rest of that same line as the stem text
  (`(.*)$`) — because `.` does not match a newline, **the full question text must sit
  on the same physical line as `**Qn.**`**. A stem that wraps onto a second line only
  loses its captured text in `measure.py`, but the numbering and structural parse
  still work; write it on one line anyway so nothing downstream has to guess.
- **The number `n` is not required to be sequential, but it MUST be unique within the
  file.** `measure.py:30` is `qs[int(m.group(1))] = {'stem': ..., 'opts': opts}` — one
  dict, per file, keyed by the integer Q-number. A duplicate number **silently
  overwrites** the earlier item: no error, no warning, no entry in any "missing" or
  "bad" list. Verified: parsing `**Q1.**`, `**Q2.**`, `**Q1.**` (duplicate) leaves
  exactly `{1, 2}` in the dict — the first `Q1` item is gone, replaced by the second,
  and `stems=` under-reports by however many collisions occurred. See section 4a for
  why this matters specifically for `20-reserve-pool.md` and the fixed numbering
  ranges that prevent it. Teaching chapters are unaffected by this — each chapter is
  its own file, so each gets its own dict; number sequentially `Q1..Qn` within each
  chapter file, restarting at 1 per file.

### 1b. The four options

```
qa/measure.py:8        OPT = re.compile(r'^([A-D])\.\s+(.*)$')
qa/answer_check.py:26  OPT = re.compile(r'^([A-D])\.\s+(.*)$')
```

- **Also column-zero anchored — no leading whitespace.** `OPT` is `^`-anchored the
  same as `STEM`. Verified: `OPT.match("  A. $7,500")` returns `None`. An indented
  option line is invisible the same way an indented stem is (see section 1a) —
  `measure.py` will then report the item under `options != ABCD` because it never
  saw that letter at all.
- Exactly the letters `A`–`D` (uppercase), a literal period, **one or more spaces**,
  then the option text — all on one line.
- `measure.py`'s `parse()` (measure.py:10-31) scans every line between one stem and
  the next. It builds each item's `opts` dict keyed by `A`/`B`/`C`/`D`. A line that
  matches `OPT` and whose letter is already in `opts` is silently ignored (dedup
  guard) and also **resets `cur` to `None`**, so a duplicate letter mid-item breaks
  wrap-detection for anything after it — never repeat a letter within one item.
- **Only a truly blank line ends the "current option" state (`cur = None`).** A
  non-blank line that starts with `**`, `#`, `|`, or `>` merely *fails to glue onto*
  the open option (measure.py:24's exclusion) — it does **not** reset `cur`. The
  state is left stale, still pointing at whatever option was last open, and the
  *next* line that is non-blank and does **not** start with one of those four
  prefixes gets silently appended to that stale option. Verified: parsing
  `A./B./C./D.` immediately followed (no blank line) by `### Answer key`, then
  `**Q1: A** -- rationale.`, then `<!-- TAG: Calculations -->` with no separating
  blank line anywhere, leaves option D's parsed text as `'d <!-- TAG: Calculations
  -->'` — the heading and key lines failed to glue (both prefixed) but also failed
  to close `cur`, so the unprefixed tag line glued onto D instead. Parsing the same
  content **with** a blank line between option D and `### Answer key` leaves D as
  `'d'`, clean. **Therefore: a blank line MUST separate the last option line from
  everything that follows it (the `### Answer key` heading, the key line, and the
  topic tag) — this is a hard requirement, not formatting taste.** See section 3b/3c
  for how this applies to the tag specifically.
- `measure.py`'s structural gate requires the parsed option-letter set to equal
  exactly `{A, B, C, D}` (measure.py:42, printed as `options != ABCD`) — no more, no
  fewer, no duplicates.

### 1c. The answer key

```
qa/measure.py:7        KEY = re.compile(r'^\*\*Q(\d+):\s*([A-D])\*\*', re.M)
qa/answer_check.py:27  KEY = re.compile(
                          r'^\*\*Q(\d+):\s*([A-D])\*\*\s*(?:—|-)?\s*(.*)$', re.M)
qa/distractor_check.py:11
                        KEY = re.compile(r'^\*\*Q(\d+):\s*([A-D])\*\*\s*(?:—|-)?\s*(.*)$', re.M)
```

- **Note the punctuation change from the stem**: the stem uses a **period**
  (`**Q1.**`), the key uses a **colon** (`**Q1: A**`). This is the single easiest
  transcription error in the whole format — mixing them up produces an item
  `measure.py` reports under "missing keys" even though a key-looking line is
  present.
- Format: `**Qn: X**` where `n` matches the stem's number and `X` is one of `A`–`D`,
  optionally followed by an em dash (`—`) or hyphen (`-`), then the explanation —
  **all on one physical line** (no DOTALL, so a wrapped explanation is invisible to
  `answer_check.py`/`distractor_check.py`, which only capture up to the first
  newline).
- `measure.py` uses only the number+letter; `answer_check.py` and
  `distractor_check.py` also capture the trailing explanation text as their
  "rationale" group.
- Convention (existing in this repo, e.g. `answer_check.py`'s own docstring
  example): put the key on the line immediately after a `### Answer key` heading.
  `measure.py` does not require this heading — it is documentation only. **The
  heading does NOT by itself close the option-continuation state** — see the
  correction in section 1b: only a blank line does that. The blank line that must
  already separate option `D` from this heading (per section 1b) is what protects
  the key line here, not the `#`.

### 1d. The explanation / rationale

- Everything after the `Qn: X**` marker on that same line is the explanation.
  `answer_check.py` looks inside it for a stated computation:
  `CALC = re.compile(r'(-?[\d,]+(?:\.\d+)?(?:\s*[-+*/x×÷^]\s*-?[\d,]+(?:\.\d+)?)+)\s*=\s*(-?[\d,]+(?:\.\d+)?)')`
  (answer_check.py:33). If found, **every** stated computation must be arithmetically
  true, and **at least one** of them must equal the keyed option's numeric value —
  both are checked (answer_check.py:82-95); items whose rationale has no such
  expression are simply skipped as "non-math" (informational, not a failure).
- `distractor_check.py:11-22` additionally requires, for any key whose rationale
  matches its own (broader) arithmetic pattern
  (`[\d,]+(?:\.\d+)?\s*[-+*/x×÷^]\s*[\d,]+`), that the literal string `Wrong paths`
  appear within that key line plus the two lines after it. This gate only fires for
  chapter-level runs via `bash qa/run_all.sh` (Task 3+); it is documented here so
  chapter authors write it from the start rather than retrofitting it.
- Every item — math or not — should carry a worked explanation, not just a letter,
  per the Task 2 brief. For non-numeric items, explain briefly why the keyed answer
  is correct and, where useful, name the error each distractor represents.

## 2. Worked reference example

This is the exact item used to validate this format against the live parsers (see
the Task 2 report for the commands and their output, including the Fix round 1
re-validation at `Q1800`, the first number in the `Calculations` reserve block from
section 4a). It is **not** left in `manuscript/20-reserve-pool.md` — it was deleted
after each validation pass.

```
**Q1800.** A property sells for $250,000. The listing broker's total commission is 6% of the sale price, split evenly between the listing brokerage and the selling brokerage. What is the selling brokerage's share of the commission?

A. $7,500
B. $12,500
C. $15,000
D. $25,000

### Answer key
**Q1800: A** — 250,000 x 0.06 = 15,000 total commission; 15,000 / 2 = 7,500 per side. Wrong paths: B treats the split as if the rate were 5%, not 6%; C is the full 6% commission before the 50/50 split is applied; D applies a 10% rate instead of 6%.

<!-- TAG: Calculations -->
```

Element-by-element mapping to the rules in section 1:

| Element | Text | Rule it satisfies |
|---|---|---|
| Stem | `**Q1800.** A property sells...` | Section 1a/4a: `**Qn.**` + text, one line; number 1800 is the first slot of the `Calculations` reserve block (section 4a) |
| Options | `A. $7,500` … `D. $25,000` | Section 1b: letters A–D, period, space(s), text, one line each, no duplicates |
| Heading | `### Answer key` | Convention only — does not itself reset parser state (section 1b); the required blank line before it does |
| Key | `**Q1800: A** — ...` | Section 1c: `**Qn: X**` (colon, not period), em dash, rationale, one line |
| Rationale | `250,000 x 0.06 = 15,000 ...; 15,000 / 2 = 7,500 ... Wrong paths: ...` | Section 1d: two `NUM OP NUM = NUM` computations, both true, one lands on the keyed value ($7,500); `Wrong paths` present |
| Tag | `<!-- TAG: Calculations -->` | Section 3: topic tag, placed after a blank line so it cannot glue onto option D |

## 3. Topic-tag convention

### 3a. The eleven keys

Every reserve-pool item MUST carry **exactly one** of these eleven keys, spelled
exactly as shown (they are the keys of Task 5's `PER_EXAM` dict in
`build_exams.py`):

`Contracts` `Agency` `Practice` `Ownership` `Financing` `Valuation` `Disclosures`
`Transfer` `Calculations` `LandUse` `PropertyMgmt`

Teaching-chapter items do not need this tag — a teaching item's topic is already
determined by which chapter file it lives in. The tag exists so
`build_exams.py` can select items **out of the single, mixed-topic**
`20-reserve-pool.md` file.

### 3b. Syntax and placement

```
<!-- TAG: <Key> -->
```

placed on its own line, after the item's answer-key line, with a blank line
somewhere between the last option (`D.`) and the tag (see the worked example in
section 2). **The blank line is a hard requirement, not a style choice** — see
section 1b for why (it is the only thing that resets the parser's "current option"
state; without it the tag glues onto option D). One tag per item; the pool never
mixes tags on one line or splits one item across two tags.

### 3c. Evidence that it both parses and strips

**Parses (does not corrupt `measure.py`'s structural parse) when the blank-line
requirement from section 1b is followed:** ran `measure.py` against the reference
item from section 2 both without and with the tag appended, in both cases with the
required blank line before `### Answer key`. Output was byte-for-byte identical
(`stems=1 keys=1`, options for `A` unchanged in length, `RESULT: PASS` both times).
This is because the blank line after option `D` — not the `#` on the following
heading line — is what resets `measure.py`'s "current option" pointer to `None`
(see section 1b for the corrected mechanism and the counter-example showing what
happens *without* that blank line: the tag glues onto option D instead). By the
time the tag line is reached, no option is "open" to glue onto, so the tag
contributes nothing to any option's text.

**Strips (does not print in the reader-facing build):** `generate_book.py`'s
`clean_chapter()` runs
```
text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
```
(generate_book.py:123) over the **entire chapter text in one pass**, before any
per-line processing — so it removes any `<!-- ... -->` span regardless of where it
falls relative to stems/options/keys. Verified directly against this repo's own
`clean_chapter()` on the real `manuscript/20-reserve-pool.md` file (with the tagged
reference item still in it):
```
raw file contains <!-- TAG:      True
cleaned output contains <!-- TAG: False
cleaned output contains "Calculations": False
```
(full transcript in section 4). `20-reserve-pool.md` is auto-discovered by
`generate_book.py`'s `CHAPTER_ORDER = sorted(p.name for p in MANUSCRIPT_DIR.glob("*.md"))`
(generate_book.py:64), so it goes through the same `clean_chapter()` pass as every
other chapter file — the tag is stripped the same way regardless of whether this
file itself is ever rendered directly.

This convention already exists in this repo for the same purpose: front matter and
Chapter 1 both use `<!-- drafting-notes ... -->` blocks that are stripped the same
way (see `manuscript/00-front-matter.md` and `manuscript/01-how-the-exam-works.md`).
The topic tag is the same mechanism, reused.

## 4. Reserve-pool rule

`manuscript/20-reserve-pool.md` holds **355 items total**, never used in any
teaching chapter, reserved solely to supply Task 5's `build_exams.py` (4 mock exams
of 80 items each, selected by topic tag). Per-topic reserve quotas:

| Topic key | Reserve quota |
|---|---|
| `Contracts` | 66 |
| `Agency` | 44 |
| `Practice` | 44 |
| `Ownership` | 36 |
| `Financing` | 31 |
| `Valuation` | 27 |
| `Disclosures` | 27 |
| `Transfer` | 22 |
| `Calculations` | 22 |
| `LandUse` | 18 |
| `PropertyMgmt` | 18 |
| **Total** | **355** |

(These match the reserve counts against each chapter in the plan's Task 3a–3j list;
an earlier draft of the plan rounded this to "320" — 355 is the number actually
implied by the per-chapter quotas and is the one to build against.)

### 4a. Fixed Q-number ranges per topic (HARD RULE for the reserve pool only)

**Why this rule exists:** `qa/measure.py:30` keys items into **one dict per file**
by `int(Q-number)`. Ten separate chapter tasks (3a–3j) each append reserve items to
the **same file**, `manuscript/20-reserve-pool.md`, with no visibility into each
other's work. Section 1a's normal per-file `Q1..Qn` convention, applied naively to a
shared file, means every topic starts at `Q1` — the ranges overlap across tasks and
later-appended items **silently overwrite** earlier ones with the same number
(verified in section 1a: the dict collapses, no error is raised). Applied here,
~355 items could collapse to as few as ~66, and the only symptom is an
unexplained low count discovered after all eleven chapters are already written.

**Fix — every reserve item's Q-number MUST fall in its topic's fixed block below.**
Blocks are fixed, not "continue from the file's current highest number": a
continue-from-max scheme makes each of the ten tasks depend on the live state of a
file the others are concurrently editing, which is order-dependent and race-prone.
Fixed blocks are stateless — every task can compute its own numbers without reading
anyone else's output — and collision-proof by construction, since no two topics'
blocks overlap.

| Topic key | Q-number block | Reserve quota | Block width vs. quota |
|---|---|---|---|
| `Contracts` | 1000–1099 | 66 | 100 vs 66 |
| `Agency` | 1100–1199 | 44 | 100 vs 44 |
| `Practice` | 1200–1299 | 44 | 100 vs 44 |
| `Ownership` | 1300–1399 | 36 | 100 vs 36 |
| `Financing` | 1400–1499 | 31 | 100 vs 31 |
| `Valuation` | 1500–1599 | 27 | 100 vs 27 |
| `Disclosures` | 1600–1699 | 27 | 100 vs 27 |
| `Transfer` | 1700–1799 | 22 | 100 vs 22 |
| `Calculations` | 1800–1899 | 22 | 100 vs 22 |
| `LandUse` | 1900–1999 | 18 | 100 vs 18 |
| `PropertyMgmt` | 2000–2099 | 18 | 100 vs 18 |

Each block is 100 numbers wide against a maximum need of 66 — comfortable headroom.
Within its own block, a topic numbers sequentially from the start (e.g. `Contracts`
reserve items are `Q1000`, `Q1001`, `Q1002`, ... up to `Q1065` for 66 items) — no
different in spirit from section 1a's per-file sequential convention, just shifted
to a fixed offset so ten independent files' worth of additions to one shared file
cannot collide.

**This rule applies ONLY to `manuscript/20-reserve-pool.md`.** Teaching chapters
(`06-agency.md`, `07-contracts.md`, etc.) are separate files, so each gets its own
independent dict in `measure.py` — there is no cross-task collision risk there, and
they keep the normal per-file `Q1..Qn` numbering from section 1a. **Do not apply the
1000+ ranges to a teaching chapter** — a teaching chapter's `measure.py` structural
gate (`bash qa/run_all.sh`, per chapter) expects that file's own items to count
correctly on their own; borrowing reserve-pool numbers there serves no purpose and
only invites confusion.

**A teaching chapter and the reserve pool must never share a question stem.** A
chapter author writing reserve items for their topic must write genuinely different
scenarios/stems from their own teaching-chapter items on the same topic — not
reworded duplicates. `build_exams.py` (Task 5) enforces this by fingerprint at build
time; it is written here so chapter authors do not have to guess or discover the
rule only when a later build fails.

An untagged, or incorrectly tagged, item left in `20-reserve-pool.md` corrupts
Task 5's per-topic counts and can be drawn into a mock exam under the wrong topic
(or not drawn at all) — every reserve item must carry its tag before it is
considered done.

## 5. Command reference (for chapter authors)

```bash
python3 qa/measure.py manuscript/<file>.md        # structural gate, per file
python3 qa/answer_check.py manuscript/<file>.md   # math-answer correctness
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md
python3 qa/intra_overlap.py manuscript
python3 qa/absolutes.py manuscript/*.md
bash qa/run_all.sh                                 # every gate, whole book
```
