# Practice-exam brief — twelve domain lanes, seven code-group writers (EA3-2026)

Adapted 2026-11-25 from EA2-2026 (Part 2) `exam-briefs/EXAM-BRIEF.md` (method only, no
content) for three 100-item EA Part 3 practice exams. The real Part 3 is 100 questions, 85
scored over four domains weighted 26/25/20/14 (PSI bulletin p.17; EXAM-FACTS section 6); the
book scales that to **d1 31 / d2 29 / d3 24 / d4 16** and prints each exam in domain order
(PLAN.md section 2; `qa/domain_mix.py` SECTION_RANGE).

| Exam | d1 lane (Q1-31) | d2 lane (Q32-60) | d3 lane (Q61-84) | d4 lane (Q85-100) |
|---|---|---|---|---|
| E1 → `manuscript/14-practice-exam-1.md` | `drafts/exam1-d1.md` | `drafts/exam1-d2.md` | `drafts/exam1-d3.md` | `drafts/exam1-d4.md` |
| E2 → `manuscript/15-practice-exam-2.md` | `drafts/exam2-d1.md` | `drafts/exam2-d2.md` | `drafts/exam2-d3.md` | `drafts/exam2-d4.md` |
| E3 → `manuscript/16-practice-exam-3.md` | `drafts/exam3-d1.md` | `drafts/exam3-d2.md` | `drafts/exam3-d3.md` | `drafts/exam3-d4.md` |

Part 3 has 33 outline codes over 113 teaching anchors, so the lanes are drafted by **seven
code-group writers** (G1-G7, `exam-briefs/lanes.md` §1), each covering its codes in all three
exams and saving one part per exam: `drafts/parts/examN-dK-GX.md`, numbered in its final range.
The controller concatenates the parts into the lane file and gates it
(`python3 qa/domain_mix.py --part drafts/examN-dK.md`).

Read first: `CONVENTIONS.md` (§3 claims incl. the Part 3 wording rules, §4a TAX-YEAR rule, §4c
calculations and dates, §11 real names), `ITEM-FORMAT.md` (§1 and §2 "Practice exam"),
`EXAM-FACTS.md`, `tools/refcache/KEY-FACTS-2026-PROCEDURE.md` (and its §8 GAP list),
`PROGRESS.md` (controller rulings), then `exam-briefs/lanes.md` and
`exam-briefs/banned-targets-chapters.md` (generated from the chapters with
`python3 tools/banned_targets.py`).

## Controller rulings that bind every lane (PROGRESS.md 2026-11-25)

- Statutory and regulatory terms are kept verbatim, e.g. section 7525's "federally authorized
  tax practitioner", Circular 230's "authorized representative" where it is the Form 2848 term,
  and the program name "Authorized IRS e-file Provider". Never invent a substitute to dodge a word
  list.
- Never "IRS-approved", "IRS-authorized", "authorized by the IRS" or "approved by the IRS" as a
  claim; write "a qualified continuing education provider" and "accepted into IRS e-file".
- **Form 872 is a GAP:** an extension of the assessment period is taught from section 6501(c)(4)
  and Pub 1035; no item keys a Form 872 line or form detail.

## Lanes (collision-free by construction)

`exam-briefs/lanes.md` §3 gives each code's anchors per exam. **Every item tests a fact taught
under its anchor** (read that section in `manuscript/` before writing; do NOT edit it). Where an
anchor serves more than one exam, each exam keys a different fact; the writer lists the fact keyed
per item in the part's drafting-notes comment. §4 settles facts that several chapters teach and
overrides any choice. A fact you do not own may appear in a stem as given information or behind a
wrong option, never as your key.

## Item rules

- Format exactly per ITEM-FORMAT. Exam item block, after the key line and a blank line:
  `<!-- FORMAT: direct | incomplete | except -->`, then `<!-- ANCHOR: chNN-name -->`, then
  `<!-- TAG: <domain> | OUTLINE: code -->` (no TEACH).
- **Rationale form is strict** (`tools/fix_exam_sequence.py` parses it):
  `**Qn: X** — Correct: … [VERIFY: …]. Why not the others: A …; B …; D ….` — exactly three
  clauses after "Why not the others:", separated by `; `, each starting with its letter + space,
  in letter order, **no other semicolon after "Why not the others:"**, ending with one period.
  Each clause names a concrete error, never "is incorrect".
- Every item sits under its own `### Answer key` heading, the key line directly after it.
- Four options, one best answer; no "all/none of the above"; no trick negatives.
- **The three real formats** (quotas in lanes.md §1): direct question (≈ 60%), incomplete
  sentence (≈ 25%; the stem stops mid-sentence and each option completes it), "all of the
  following **EXCEPT**" (≈ 15%; **EXCEPT** or **NOT** bolded caps).
- Outline-code quotas and anchors: lanes.md §2-§3 (exact).
- Keys: each letter about a quarter of each part (16 items: 4 each; 15: 4/4/4/3; 13: 4/3/3/3;
  11: 3/3/3/2); max run 2 inside the part; no repeated 4-letter window; keyed option strictly
  longest in ≤ 30% and **at least 12%** of the part's non-numeric items. Numeric options ascending,
  one form (frozen by `fix_exam_sequence.py`, so balance letters with the non-numeric items).
- **Difficulty:** ≥ 50% of each part is application (a client or practitioner scenario the rule
  must be applied to), not bare recall of a section number. Record R/A per item in the part's
  drafting-notes comment.
- **Computations** where the chapters teach them (preparer penalties, accuracy and fraud
  penalties, failure-to-file / failure-to-pay, the TFRP, offer and installment arithmetic,
  monthly disposable income, interest at a stated rate): at least 6 per exam overall (G2 ≥ 2,
  G4 ≥ 1, G5 ≥ 2, G6 ≥ 1 per exam). Compute every numeric answer **in python** before writing
  the options and print the arithmetic in the calc_check form, no `$` inside it (CONVENTIONS
  §4c; ITEM-FORMAT §1d). Every stated computation true; at least one lands exactly on the keyed
  number; any arithmetic printed for a distractor is true arithmetic of the wrong method.
- **Dates** (statutes, 30/90-day windows, CDP deadlines, CE and renewal cycles): state every date
  the rule needs in the stem, avoid weekend/holiday due dates unless the stem says how section
  7503 applies, write each step in words in the rationale, add a
  `<!-- FACT-CHECK: dates ... | source -->` comment, and re-compute it in python
  (`datetime`); record the check in the ledger.
- **TAX-YEAR rule:** every number is the 2026 value from a FINAL cached source, with a
  `[VERIFY: <refcache stem> (<paragraph>)]` tag on the key line (never in a stem or distractor);
  re-read the value in the cached file. Indexed penalty amounts carry the Rev. Proc. filing-year
  condition in the stem or key ("a return filed in 2027"). Moving figures (interest rates, CFS
  allowances, user fees) are given in the stem with their period. Never a pre-2026 figure, not
  even as a labeled distractor. **Never key a GAP row** (lanes.md §4 list).
- IRM-sourced rules are worded as IRS procedure ("the IRS's procedures provide ..."), never as
  what the Code requires. Circular 230 citations to the section you re-read in `cfr31_10_*`.
- Mirror PSI's "single best answer" rule: when the exact true answer is not offered, the key is
  the closest correct statement, and the rationale says so.
- US spelling; no brand or real names (CONVENTIONS §11 grep); banned claims (CONVENTIONS §3, §6):
  no "official", "IRS-approved", "authorized by the IRS", "actual/real exam", "recalled",
  "guarantee", "Prometric", "40-130", "105".
- **Fictional names:** roles first. A name, if needed, only from the writer's pool (lanes.md §1),
  never one in `manuscript/`, ITEM-FORMAT's reserved example, or Parts 1-2 (grep before use).

## Not a giveaway, not a copy

- Do not reuse any chapter scenario or worked example, and do not key an item on the same fact
  **from the same angle** as a chapter item (`banned-targets-chapters.md`). Test the fact from a
  new angle, with different numbers and a different client.
- **Synonym check before you finish:** for each key, search the chapter rationales and worked
  examples for the same fact stated as an answer in other words; if a reader could answer by
  recalling a chapter item rather than reasoning, re-angle the item.
- No text reuse with any source (source_overlap 0, shared_runs 7 read by hand), with the
  chapters, or with Parts 1 and 2 (same pen name). IRS sample SEE questions are never reproduced
  or paraphrased.

## SME ledger (exam lanes)

Each writer writes `sme/lanes/parts/examN-dK-GX.md` in the `sme/_TEMPLATE.md` row format, one
row per VERIFY tag and per FACT-CHECK comment, `file:line` written as `examN-dK:Qn`. Result codes
Y / FETCHED-Y / CHANGED / HEDGED; quote ≤ 15 words with the refcache file and line. Target 0 rows
SME/ESCALATE. Record each computation's python check in the note column. The controller joins the
parts into `sme/lanes/examN-dK.md` and, after the merge, into `sme/14-practice-exam-1.md`,
`sme/15-practice-exam-2.md`, `sme/16-practice-exam-3.md` with merged-file line numbers.

## Gates (run from `EnrolledAgent/Book-03-Part3-Representation`; `$P` = your part file)

```
python3 qa/measure.py $P
python3 qa/answer_check.py $P
python3 qa/distractor_check.py $P
python3 qa/calc_check.py $P
python3 qa/absolutes.py $P
python3 qa/punct_tell.py $P
python3 qa/outlier_tell.py $P
python3 qa/padding_tell.py $P
python3 qa/source_domain_check.py $P
python3 qa/source_overlap.py $P
python3 qa/source_overlap.py --ref ../Book-01-Part1-Individuals/manuscript-publish $P
python3 qa/source_overlap.py --ref ../Book-02-Part2-Businesses/manuscript-publish $P
python3 qa/shared_runs.py 7 $P tools/refcache
python3 qa/shared_runs.py 7 $P manuscript
python3 qa/shared_runs.py 7 $P ../Book-01-Part1-Individuals/manuscript-publish
python3 qa/shared_runs.py 7 $P ../Book-02-Part2-Businesses/manuscript-publish
# giveaway + in-book duplicates against all chapters (02-13), and vs Parts 1 and 2 (own scratch dir):
T=$(mktemp -d); cp manuscript/0[2-9]-*.md manuscript/1[0-3]-*.md $T/; cat <your three parts> > $T/14-practice-exam-1.md
python3 qa/giveaway_check.py $T ; python3 qa/cross_dupe.py $T
python3 qa/cross_dupe.py --also ../Book-01-Part1-Individuals/manuscript-publish $T
python3 qa/cross_dupe.py --also ../Book-02-Part2-Businesses/manuscript-publish $T
```

Plus the greps: CONVENTIONS §11 real names, §1 US spelling,
`official|IRS-approved|IRS-authorized|authorized by the IRS|approved by the IRS|actual exam|real exam|recalled|guarantee|Prometric|40-130|\b105\b`,
and any pre-2026 figure you may remember. Then self-check: answer every item from the chapters'
teaching only without looking at the key, recompute every number, confirm each key and each
"Why not" clause.

After the lanes of an exam pass, the controller runs `tools/merge_exam.py --exam N`, writes the
intro, runs `tools/fix_exam_sequence.py manuscript/1N-…md --apply` (100 items, d1 Q1-31 fixed,
24-26 per letter; numeric items frozen), then `qa/exam_sections.py --strict`,
`qa/domain_mix.py --strict manuscript`, the cross-exam and cross-book scans and a blind solve of
each exam (`tools/blind.py`). After the merge, `manuscript/` is authoritative: edits go there and
`merge_exam.py` is never re-run.

## Report (NO key letters, NO key sequences)

Files, item counts, outline-code counts, format counts, R/A counts, computation count,
keyed-longest %, gate result lines, any GIVEAWAY/WARN and how it was resolved, fictional names
used, ledger rows by result code, new refcache files (none expected), anything not cleared.
Never `git add`/`commit`. Never edit `manuscript/` chapters, front/back matter, figures,
`PLAN.md`, `PROGRESS.md`, `edit_cover_wrap.py` or the sibling books.
