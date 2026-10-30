# Practice-exam brief — four parallel halves (2026-10-22)

Four writers draft at once, one file each:

| half | file | numbering | s1/s2/s3/s4 |
|---|---|---|---|
| E1a | `drafts/exam1-a.md` | Q1–Q38 | 6/17/12/3 |
| E1b | `drafts/exam1-b.md` | Q39–Q75 | 6/16/11/4 |
| E2a | `drafts/exam2-a.md` | Q1–Q38 | 6/17/12/3 |
| E2b | `drafts/exam2-b.md` | Q39–Q75 | 6/16/11/4 |

Read first: `CONVENTIONS.md`, `ITEM-FORMAT.md` (§1 and §2 "Practice exam"),
`EXAM-FACTS.md`, then `exam-briefs/lanes.md` and
`exam-briefs/banned-targets-chapters.md`.

## Lanes (collision-free by construction)

`exam-briefs/lanes.md` gives each half its own list of teaching sections
(anchors). **Every item you write must test a fact taught under one of YOUR
anchors.** Read those sections in `manuscript/` before writing. You may combine
two of your anchors in one scenario. Never key on a fact that belongs to another
half's anchor.

## Item rules

- Format exactly per ITEM-FORMAT. Exam tag: `<!-- TAG: sN | OUTLINE: x.y.z -->`
  (no TEACH). Add `<!-- ANCHOR: chNN-name -->` on the line before the tag
  (a comment; it never prints) so the controller can audit lanes.
- **Rationale form is strict** (`tools/fix_exam_sequence.py` parses it):
  `**Qn: X** — Correct: … [VERIFY: …]. Why not the others: A …; B …; D ….`
  — exactly three clauses after "Why not the others:", separated by `; `, each
  starting with its letter + space, in letter order, **no other semicolons
  anywhere after "Why not the others:"**, ending with one period.
- Mixed section order throughout (no section blocks). Quotas above are exact.
- Keys: each letter 9–10 times in your half; max run 2; no repeated 4-letter
  window; keyed option strictly longest in ≤ 30% and **at least 12%** of items
  (avoid a "never the longest" tell). Numeric options ascending.
- **Exam difficulty:** ≥ 50% of your items are application or analysis
  (scenario stems: "A customer …", "A representative …", "Which action …").
  Mark each item in drafting notes as R/A/N.
- Every fact you key on carries a VERIFY tag citing a cached file in
  `tools/refcache/` (index.json lists 338). Re-read the cited line; never from
  memory. Calculations carry `<!-- calc: … -->` annotations (sie_calc).
- No investment advice; no real issuers; US spelling; banned words (CONVENTIONS §3).
- In-transition rules (Rule 3290, retake periods, PDT/intraday margin, FCC
  do-not-call timing, 2027 IRS limits) are **never keyed**.
- **Fictional names**: prefer generic roles. If you need a name, use only this
  pool, never a name from the chapters:
  E1a names start with A–F · E1b G–L · E2a M–R · E2b S–Z. List them in your report.

## Not a giveaway, not a copy

- Do not reuse any chapter scenario or worked example, and do not key an item
  on the same fact **from the same angle** as a chapter item
  (`banned-targets-chapters.md`). Test the fact from a new angle or scenario.
- **Mandatory synonym check before you finish:** for each of your keys, search
  the chapter rationales and worked examples for the same fact stated as an
  answer in other words. If a reader could answer by recalling a chapter
  item rather than reasoning, re-angle the item.
- Never open competitors or the FINRA practice test. No text reuse
  (source_overlap 0, shared_runs 7 read by hand).

## Gates (run from `SIE/Book-01-SIE`; use YOUR own scratch dir `$T`)

```
python3 qa/measure.py drafts/<your-file>.md
python3 qa/answer_check.py drafts/<your-file>.md
python3 qa/distractor_check.py drafts/<your-file>.md
python3 qa/calc_check.py drafts/<your-file>.md
python3 qa/sie_calc.py drafts/<your-file>.md
python3 qa/absolutes.py drafts/<your-file>.md
python3 qa/punct_tell.py drafts/<your-file>.md
python3 qa/outlier_tell.py drafts/<your-file>.md
python3 qa/padding_tell.py drafts/<your-file>.md
python3 qa/source_domain_check.py drafts/<your-file>.md
python3 qa/section_mix.py --part drafts/<your-file>.md      # quota check for one half
python3 qa/source_overlap.py drafts/<your-file>.md --ref ../../RealEstate-PSI/Book-01-National/manuscript
python3 qa/shared_runs.py 7 drafts/<your-file>.md ../../RealEstate-PSI/Book-01-National/manuscript
python3 qa/shared_runs.py 7 drafts/<your-file>.md manuscript
# giveaway + in-book duplicates against all 16 chapters:
T=$(mktemp -d); cp manuscript/0*.md manuscript/1[0-7]-*.md $T/; cp drafts/<your-file>.md $T/18-practice-exam-1.md
python3 qa/giveaway_check.py $T ; python3 qa/cross_dupe.py $T --also ../../RealEstate-PSI/Book-01-National/manuscript
```

(If a gate needs a different flag for a single half, read its docstring.
section_mix may need both halves of an exam; if `--part` wants two files, run
it with your file twice only to read your own counts.)

## Report (NO key letters, NO key sequences)

File, item count, section counts, R/A/N counts, keyed-longest %, gate result
lines, any GIVEAWAY/WARN and how you resolved it, fictional names used, new
refcache files (save under `tools/refcache/` with line-1 URL + fetch date and
list them in `tools/refcache/_pending/<half>.json`), anything not cleared.
Never `git add`/`commit`. Never edit `manuscript/` or another half's draft.
