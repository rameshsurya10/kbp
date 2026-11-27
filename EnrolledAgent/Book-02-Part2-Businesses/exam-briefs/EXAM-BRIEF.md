# Practice-exam brief — nine parallel domain lanes (EA2-2026)

Adapted 2026-11-24 from EA1-2026 (Part 1) `exam-briefs/EXAM-BRIEF.md` (method only,
no content) for three 100-item EA Part 2 practice exams. The real Part 2 is 100
questions, 85 scored over three domains weighted 30/37/18 (PSI bulletin p.17;
EXAM-FACTS section 6); the book scales that to **d1 35 / d2 44 / d3 21** and prints
each exam in domain order (PLAN.md section 2; `qa/domain_mix.py` SECTION_RANGE).
Nine writers can draft at once, one lane file each (`exam-briefs/lanes.md` has the
table, the outline-code quotas, the name pools and the anchor split):

| Exam | d1 lane (Q1-35) | d2 lane (Q36-79) | d3 lane (Q80-100) |
|---|---|---|---|
| E1 → `manuscript/14-practice-exam-1.md` | `drafts/exam1-d1.md` | `drafts/exam1-d2.md` | `drafts/exam1-d3.md` |
| E2 → `manuscript/15-practice-exam-2.md` | `drafts/exam2-d1.md` | `drafts/exam2-d2.md` | `drafts/exam2-d3.md` |
| E3 → `manuscript/16-practice-exam-3.md` | `drafts/exam3-d1.md` | `drafts/exam3-d2.md` | `drafts/exam3-d3.md` |

Each lane = exactly its domain's item count, numbered in its final range
(`python3 qa/domain_mix.py --part drafts/<your-file>.md`).

Read first: `CONVENTIONS.md` (§3 claims, §4a TAX-YEAR rule, §4c calculations, §11
real names), `ITEM-FORMAT.md` (§1 and §2 "Practice exam"), `EXAM-FACTS.md`,
`tools/refcache/KEY-FACTS-2026-BUSINESS.md` (and its §9 GAP list), then
`exam-briefs/lanes.md` and `exam-briefs/banned-targets-chapters.md` (generated from
the approved chapters with `python3 tools/banned_targets.py`).

## Lanes (collision-free by construction)

`exam-briefs/lanes.md` §3 gives each lane its teaching sections (anchors) and, where
an anchor is shared across exams, its **fact slice** ("keys:"). **Every item you
write must test a fact taught under one of YOUR anchors and inside YOUR slice.**
Read those sections in `manuscript/` before writing (do NOT edit them). You may
combine two of your anchors in one scenario. §4 settles facts that several chapters
teach; §4 overrides any slice. A fact you do not own may appear in a stem as given
information or as the idea behind a wrong option, but never as your key.

## Item rules

- Format exactly per ITEM-FORMAT. Exam tag: `<!-- TAG: <domain> | OUTLINE: code -->`
  (no TEACH), with `<!-- ANCHOR: chNN-name -->` on the line before it and
  `<!-- FORMAT: direct | incomplete | except -->` before that.
- **Rationale form is strict** (`tools/fix_exam_sequence.py` parses it):
  `**Qn: X** — Correct: … [VERIFY: …]. Why not the others: A …; B …; D ….`
  — exactly three clauses after "Why not the others:", separated by `; `, each
  starting with its letter + space, in letter order, **no other semicolon after
  "Why not the others:"**, ending with one period. Each clause names a concrete
  error, never "is incorrect".
- Every item sits under its own `### Answer key` heading, the key line directly
  after it (the merge keeps every such heading; generate_book lifts them).
- Four options, one best answer; no "all/none of the above"; no trick negatives.
- **The three real formats, in every lane** (quotas in lanes.md §2): direct question
  (≈ 60%), incomplete sentence (≈ 25%; the stem stops mid-sentence and each option
  completes it), "all of the following **EXCEPT**" (≈ 15%; **EXCEPT** or **NOT**
  bolded caps).
- Outline-code quotas for your lane are in lanes.md §2 (exact).
- Keys: each letter about a quarter of your items (35: 9/9/9/8; 44: 11 each; 21:
  5/5/5/6); max run 2; no repeated 4-letter window; keyed option strictly longest
  in ≤ 30% and **at least 12%** of items. Numeric options ascending, one form
  (frozen by `fix_exam_sequence.py`, so balance letters with the non-numeric items).
- **Difficulty:** ≥ 50% of your items are application or analysis (client scenarios
  and computations). Record R/A/N per item in your drafting-notes comment.
- **Computations:** at least 8 per d1 lane, 14 per d2 lane, 6 per d3 lane. Compute
  every numeric answer in full **in python** before writing the options, and print
  the arithmetic in the rationale in the calc_check form, no `$` inside the
  arithmetic (CONVENTIONS §4c; ITEM-FORMAT §1d). Every stated computation true, at
  least one landing exactly on the keyed number. Distractors come from named,
  realistic errors (FMV for basis, skipped ordering step, the wrong limit), and any
  arithmetic printed for them is true arithmetic of the wrong method.
- **TAX-YEAR rule:** every number is the 2026 value from a FINAL cached source, with
  a `[VERIFY: <refcache stem> (<paragraph>)]` tag on the key line (never in a stem or
  distractor); re-read the value in the cached file. Never a 2025 or earlier figure,
  not even as a labeled distractor. **Never key a GAP row** (KEY-FACTS-2026-BUSINESS
  §9): no 2026 §280F caps, no de minimis safe harbor dollar amounts, no Form 990-N /
  990-EZ thresholds, no 2026 form line numbers, and do not print the §6721
  "August 1, 2026" date. Statutory dates printed for 2026/2027 must come from the
  Code or the chapter's cited source (e.g. due dates as "the 15th day of the 3rd
  month", turned into a calendar date only when the stem gives the year end).
- Mirror PSI's "single best answer" rule where it fits: when the exact true answer is
  not offered, the key is the closest correct statement, and the rationale says so.
- US spelling; no brand or real names (CONVENTIONS §11 grep); banned claims
  (CONVENTIONS §3, §6): no "official", "IRS-approved", "authorized", "actual/real
  exam", "guarantee", "Prometric", "40-130", "105".
- **Fictional names:** prefer roles ("your client", "a calendar-year S corporation",
  "a two-partner LLC"). If you need a person's or business's name, use only your
  lane's pool in lanes.md §1, never a name that appears in `manuscript/` chapters or
  ITEM-FORMAT's reserved example (grep before use). List every name in your report.

## Not a giveaway, not a copy

- Do not reuse any chapter scenario or worked example, and do not key an item on the
  same fact **from the same angle** as a chapter item
  (`banned-targets-chapters.md`). Test the fact from a new angle, with different
  numbers and a different client.
- **Mandatory synonym check before you finish:** for each of your keys, search the
  chapter rationales and worked examples for the same fact stated as an answer in
  other words. If a reader could answer by recalling a chapter item rather than
  reasoning, re-angle the item.
- No text reuse with any source (source_overlap 0, shared_runs 7 read by hand), with
  the chapters, or with Part 1 (`../Book-01-Part1-Individuals/manuscript-publish`,
  same pen name). IRS sample SEE questions are never reproduced or paraphrased.

## SME ledger (exam lanes)

Write `sme/lanes/exam<N>-d<K>.md` in the `sme/_TEMPLATE.md` row format, one row per
VERIFY tag and per FACT-CHECK comment in your lane, with `file:line` written as
`exam<N>-d<K>:Q<n>` (the controller rewrites it to the merged file's line). Result
codes Y / FETCHED-Y / CHANGED / HEDGED; quote ≤ 15 words with the refcache file and
line. Target 0 rows SME/ESCALATE. Also record each computation's python check in the
note column ("python: 72,000 - 24,500 = 47,500 ok").

## Gates (run from `EnrolledAgent/Book-02-Part2-Businesses`; use YOUR own scratch dir `$T`)

```
python3 qa/measure.py drafts/<your-file>.md
python3 qa/answer_check.py drafts/<your-file>.md
python3 qa/distractor_check.py drafts/<your-file>.md
python3 qa/calc_check.py drafts/<your-file>.md
python3 qa/absolutes.py drafts/<your-file>.md
python3 qa/punct_tell.py drafts/<your-file>.md
python3 qa/outlier_tell.py drafts/<your-file>.md
python3 qa/padding_tell.py drafts/<your-file>.md
python3 qa/source_domain_check.py drafts/<your-file>.md
python3 qa/domain_mix.py --part drafts/<your-file>.md        # quota + range check for one lane
python3 qa/source_overlap.py drafts/<your-file>.md
python3 qa/source_overlap.py --ref ../Book-01-Part1-Individuals/manuscript-publish drafts/<your-file>.md
python3 qa/shared_runs.py 7 drafts/<your-file>.md tools/refcache
python3 qa/shared_runs.py 7 drafts/<your-file>.md manuscript
python3 qa/shared_runs.py 7 drafts/<your-file>.md ../Book-01-Part1-Individuals/manuscript-publish
# giveaway + in-book duplicates against all chapters (02-13), and vs Part 1:
T=$(mktemp -d); cp manuscript/0[2-9]-*.md manuscript/1[0-3]-*.md $T/; cp drafts/<your-file>.md $T/14-practice-exam-1.md
python3 qa/giveaway_check.py $T ; python3 qa/cross_dupe.py $T
python3 qa/cross_dupe.py --also ../Book-01-Part1-Individuals/manuscript-publish $T
```

Plus the greps: CONVENTIONS §11 real names, §1 US spelling,
`official|IRS-approved|authorized|actual exam|real exam|recalled|guarantee|Prometric|40-130|\b105\b`,
and any pre-2026 figure you may remember. Then self-check: answer every item from the
chapters' teaching only without looking at the key, recompute every number, confirm
each key and each "Why not" clause.

After all three lanes of an exam pass, the controller runs
`tools/merge_exam.py --exam N`, finalizes the intro, runs
`tools/fix_exam_sequence.py manuscript/1N-…md --apply` (defaults 100 / fixed 35 /
24–26 per letter; numeric items frozen), then `qa/exam_sections.py --strict`,
`qa/domain_mix.py --strict manuscript`, the cross-exam and cross-book scans and a
blind solve of each exam (`tools/blind.py`).

## Report (NO key letters, NO key sequences)

File, item count, outline-code counts, format counts (direct / incomplete / except),
R/A/N counts, computation count, keyed-longest %, gate result lines, any
GIVEAWAY/WARN and how you resolved it, fictional names used, SME ledger row counts by
result code, new refcache files (saved under `tools/refcache/` with line-1 URL +
fetch date and listed in `tools/refcache/_pending/<lane>.json`), anything not cleared.
Never `git add`/`commit`. Never edit `manuscript/`, `PLAN.md`, `PROGRESS.md` or
another lane's draft.
