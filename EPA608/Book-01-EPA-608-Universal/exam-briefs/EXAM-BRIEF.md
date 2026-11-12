# Practice-exam brief — twelve parallel section lanes

Adapted 2026-11-12 from CRCST Book 1's EXAM-BRIEF.md (itself from CCMA/SIE) for
three 100-item EPA 608 Universal practice exams. The real Universal test is 25
Core + 25 Type I + 25 Type II + 25 Type III (Appendix D (d)); the book prints
each exam in that section order. Twelve writers can draft at once, one lane
file each (`exam-briefs/lanes.md` has the table, the outline-code quotas and,
once chapters are approved, the anchor lists):

| Exam | core lane | t1 lane | t2 lane | t3 lane |
|---|---|---|---|---|
| E1 → `manuscript/12-practice-exam-1.md` | `drafts/exam1-core.md` Q1-25 | `drafts/exam1-t1.md` Q26-50 | `drafts/exam1-t2.md` Q51-75 | `drafts/exam1-t3.md` Q76-100 |
| E2 → `manuscript/13-practice-exam-2.md` | `drafts/exam2-core.md` Q1-25 | `drafts/exam2-t1.md` Q26-50 | `drafts/exam2-t2.md` Q51-75 | `drafts/exam2-t3.md` Q76-100 |
| E3 → `manuscript/14-practice-exam-3.md` | `drafts/exam3-core.md` Q1-25 | `drafts/exam3-t1.md` Q26-50 | `drafts/exam3-t2.md` Q51-75 | `drafts/exam3-t3.md` Q76-100 |

Each lane = exactly 25 items of ONE section, numbered in its final range
(`python3 qa/domain_mix.py --part drafts/<your-file>.md`).

Read first: `CONVENTIONS.md`, `ITEM-FORMAT.md` (§1 and §2 "Universal practice
exam"), `EXAM-FACTS.md`, `tools/refcache/KEY-FACTS.md`, then
`exam-briefs/lanes.md` and `exam-briefs/banned-targets-chapters.md` (generated
by the controller once all chapters are approved:
`python3 tools/banned_targets.py > exam-briefs/banned-targets-chapters.md`).

## Lanes (collision-free by construction)

`exam-briefs/lanes.md` gives each lane its own list of teaching sections
(anchors) in its section. **Every item you write must test a fact taught under
one of YOUR anchors.** Read those sections in `manuscript/` before writing. You
may combine two of your anchors in one scenario. Never key on a fact that
belongs to another lane's anchor (the same section in another exam has
different anchors, so the three exams do not test the same facts).

## Item rules

- Format exactly per ITEM-FORMAT. Exam tag: `<!-- TAG: <section> | OUTLINE: code -->`
  (no TEACH), with `<!-- ANCHOR: chNN-name -->` on the line before it.
- **Rationale form is strict** (`tools/fix_exam_sequence.py` parses it):
  `**Qn: X** — Correct: … [VERIFY: …]. Why not the others: A …; B …; D ….`
  — exactly three clauses after "Why not the others:", separated by `; `, each
  starting with its letter + space, in letter order, **no other semicolons
  after "Why not the others:"**, ending with one period.
- Four options, one best answer; no "all/none of the above"; negatives only
  with bolded **NOT**/**EXCEPT**.
- Outline-code quotas for your lane are in `lanes.md` (exact).
- Keys: each letter 6 or 7 times in your 25; max run 2; no repeated 4-letter
  window; keyed option strictly longest in ≤ 30% and **at least 12%** of items.
  Numeric options ascending, one unit (frozen by `fix_exam_sequence.py`, so
  balance letters with the non-numeric items).
- **Difficulty:** ≥ 50% of your items are application or analysis (scenario
  stems: "You arrive at a supermarket whose rack system has needed refrigerant
  twice this quarter…", "A chiller's purge unit is running far more than
  usual…"). Mark each item in drafting notes as R/A/N.
- Every fact you key on carries a VERIFY tag citing a cached file; re-read the
  cited passage, never from memory. Leak-repair items name the refrigerant
  class and charge so only one rule (82.157 or 84.106) applies. Never key a GAP
  value (GAPS.md) or an exact penalty dollar figure.
- US spelling; no brand or trade names; banned claims (CONVENTIONS §3, §6).
- **Fictional names**: prefer generic roles. If you need a name, use only this
  pool, never a name from the chapters: E1 names start with A–H, E2 with I–P, E3
  with Q–Z; within an exam, core lane uses the first two letters of the range,
  t1 the next two, t2 the next two, t3 the rest. List them in your report.

## Not a giveaway, not a copy

- Do not reuse any chapter scenario or worked example, and do not key an item
  on the same fact **from the same angle** as a chapter item
  (`banned-targets-chapters.md`). Test the fact from a new angle or scenario.
- **Mandatory synonym check before you finish:** for each of your keys, search
  the chapter rationales and worked examples for the same fact stated as an
  answer in other words. If a reader could answer by recalling a chapter item
  rather than reasoning, re-angle the item.
- No text reuse with any source (source_overlap 0, shared_runs 7 read by hand).

## Gates (run from `EPA608/Book-01-EPA-608-Universal`; use YOUR own scratch dir `$T`)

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
python3 qa/shared_runs.py 7 drafts/<your-file>.md tools/refcache
python3 qa/shared_runs.py 7 drafts/<your-file>.md manuscript
# giveaway + in-book duplicates against all chapters (00-11):
T=$(mktemp -d); cp manuscript/0*.md manuscript/1[01]-*.md $T/; cp drafts/<your-file>.md $T/12-practice-exam-1.md
python3 qa/giveaway_check.py $T ; python3 qa/cross_dupe.py $T
```

After all four lanes of an exam pass, the controller runs
`tools/merge_exam.py --exam N` (writes the h1, the `(100 questions)` heading and
the four section dividers), `tools/fix_exam_sequence.py manuscript/1N-…md --apply`
(defaults 100 / fixed 25 / 24–26 per letter; numeric items frozen), then
`qa/exam_sections.py`, `qa/domain_mix.py`, and a cross-exam overlap scan
(`qa/cross_dupe.py manuscript`).

## Report (NO key letters, NO key sequences)

File, item count, outline-code counts, R/A/N counts, keyed-longest %, gate
result lines, any GIVEAWAY/WARN and how you resolved it, fictional names used,
new refcache files (saved under `tools/refcache/` with line-1 URL + fetch date
and listed in `tools/refcache/_pending/<lane>.json`), anything not cleared.
Never `git add`/`commit`. Never edit `manuscript/` or another lane's draft.
