# Writer brief — EA Part 2 (Businesses) chapters 2–13 (parallel drafting)

Adapted 2026-11-24 from EA1-2026 (Part 1) WRITER-BRIEF.md (itself from EPA608
Book 1, CRCST, CCMA and SIE). You write ONE manuscript file (named in your task). Other
writers are drafting other files at the same time. Read these first, in this
order:

1. `CONVENTIONS.md` — rules of the book (voice, US spelling, claims, sources,
   technical currency, names). **§3 claims, §4a TAX-YEAR rule, §4c
   calculations and §9 technical currency are hard rules.**
2. `ITEM-FORMAT.md` — the exact item format the parsers read, with a worked d1
   example. **The parser wins.**
3. `EXAM-FACTS.md` — exam facts and book policy (§3 formats, §6 outline, §7
   2026 law, §10 naming).
4. `PLAN.md` §3-§4 — your chapter's domain, outline codes, per-code item guide
   and figures.
5. `tools/refcache/KEY-FACTS-2026-BUSINESS.md` — every 2026 business number you
   may need, with the cached file and paragraph to re-read, and its GAP section —
   what is NOT final or NOT cached (never key those).
6. `tools/refcache/psi_see_cib_12238.txt` pp.34-38 — PSI's Part 2 outline. Use
   it to decide WHAT to teach; **never copy or closely paraphrase its wording**.
7. The first approved chapter in `manuscript/` once one exists (until then,
   `../Book-01-Part1-Individuals/manuscript-publish/09-credits.md` shows the target
   depth and rationale length — structure only. **Part 1 is a sibling under the same
   pen name: nothing of its wording, scenarios or items may carry over**; run_all.sh
   gates this).

## Audience and voice

Tax-preparation candidates for the IRS Special Enrollment Examination, Part 2:
working return preparers who file business returns, bookkeepers, Part 1
passers, and career changers. Many are good at software but shaky on the statute behind each line.
Write **plain English**: short sentences, second person, one idea per
paragraph, a concrete client scenario for each rule ("Your client, a two-member LLC that
never filed Form 8832, ..."). Explain the WHY behind each rule in one sentence
(why a partner's share of debt raises basis, why E&P limits dividends).
Define every term at first use; spell out each abbreviation at first use in
the chapter (E&P, DNI, QBI, UBTI, AAA). **US spelling throughout** (CONVENTIONS §1).
No hype, no exclamation marks, never "you will pass".

## What to produce

- `manuscript/<NN-file>.md`: a drafting-notes comment, `# Chapter N: Title`, a
  short intro, teaching sections `## Title (code) {#chNN-name}`, worked
  examples with the arithmetic shown, practice sets `### Practice set: …
  (Qa-Qb)` after the sections they test, items Q1..Qn per ITEM-FORMAT, one TAG
  per item `<!-- TAG: <domain> | OUTLINE: <code> | TEACH: chNN-anchor -->`
  with the TEACH anchor in the same file. Outline codes look like `2.5`.
- **Exactly the item count in your task**, all tagged with your chapter's
  domain (`python3 qa/domain_mix.py manuscript` shows `<domain> n/N`).
- Teaching covers every PSI outline line grouped under your codes at exam
  depth, and every item is answerable from your own chapter's teaching.
- Spread items across your codes as the PLAN §4 guide says; no code left
  without items.
- **Use all three real formats** (ITEM-FORMAT §1a): about 60% direct
  questions, 25% incomplete sentences, 15% "all of the following **EXCEPT**"
  (or **NOT**), bolded caps. Mark each with `<!-- FORMAT: … -->` in the item
  block.
- `sme/<NN-file>.md`: copy `sme/_TEMPLATE.md`; one row per VERIFY tag and per
  FACT-CHECK comment, **cleared** against the cached text (Y / FETCHED-Y /
  CHANGED / HEDGED; quote ≤ 15 words with refcache file and paragraph). Target
  0 rows left SME/ESCALATE. A claim that matches a row in `sme/00-high-risk.md`
  also points to that row. If a fact cannot be cleared, hedge it in print or
  cut it.

## Item rules (all hard)

- Four options A-D, **one best answer**; a rationale for **every** distractor
  ("Why not the others: A …; B …; D …", each naming the concrete error — the
  wrong limit, the wrong entity rule, a skipped
  ordering step, a misapplied rule).
- **No "all of the above", no "none of the above".**
- **No trick negatives.** A negative stem only with a bolded **EXCEPT** or
  **NOT**.
- Key letters ≈ 25% each; max run 2; no repeated 4-letter window; keyed option
  longest in ≤ 35% of items. Numeric options ascending, same form on all four.

## Computation items (this book's main risk)

- **Compute every numeric answer yourself, in full, before you write the
  options**, and print the arithmetic in the rationale, one step per clause,
  in the calc_check form (ITEM-FORMAT §1d): `40,000 + 25,000 = 65,000`,
  `65,000 + 15,000 = 80,000`, `80,000 x 0.2 = 16,000`.
  **No `$` inside the arithmetic.**
- `qa/calc_check.py` and `qa/answer_check.py` must PASS on your file: every
  stated computation true, and at least one landing exactly on the keyed
  option. A rationale that only asserts the result ("so the credit is $3,750")
  is not enough.
- Build distractors from **named, realistic errors** and show their
  arithmetic too if you state it (it must be true arithmetic of the wrong
  method): FMV instead of adjusted basis, ignoring the liability share,
  the wrong ordering of basis adjustments, the wrong recovery period or rate.
- Use only numbers in the stem plus 2026 values your chapter taught. State
  every condition the rule needs (entity type and elections, tax year,
  placed-in-service date, ownership percentages, material participation).
- Corporate tax is the flat §11 rate; trust and estate tax uses the 2026 estates and
  trusts schedule in Rev. Proc. 2025-32 (KEY-FACTS-2026-BUSINESS).

## Tax-law accuracy

- **TAX-YEAR rule (CONVENTIONS §4a): every number is the 2026 value**, read in
  the cached FINAL source and tagged `[VERIFY: <file stem> (<paragraph>)]` on
  the same line. Never a 2025 figure; never a prior-year publication or a
  draft form as the only source of a number.
- **GAP rows are never keyed** (KEY-FACTS-2026-BUSINESS GAP section): teach them
  as "check the 2026 instructions" if at all.
- **P.L. 119-21 business provisions**: state each one's effective date as the
  cached statute gives it (bonus depreciation, §179 limits, §163(j), §174A,
  QBI, information-reporting thresholds; KEY-FACTS-2026-BUSINESS §0). Name the
  law as CONVENTIONS §4a says.
- Verify section numbers in the cached text before printing them.
- Exam facts only from EXAM-FACTS (PSI since March 2026; 200-800 scale, 500
  passes; never the old Prometric scale).
- Who does what: the partnership, the partner, the corporation, the shareholder,
  the fiduciary, the employer, the IRS. Items say whose duty it is.
- Names are generic (CONVENTIONS §11): no real brokerages, banks, software,
  employers, gig platforms or crypto exchanges.

## Sources and copying

- Use what is cached in `tools/refcache/` (`index.json`).
- **No copying source sentences** (statute, publications, PSI outline, IRS
  sample questions). Paraphrase in your own order and words. Limits:
  `qa/source_overlap.py` 0 runs of 12+ words vs the refcache;
  `qa/shared_runs.py 7` vs the refcache read by hand, target 0 runs apart from
  stock stems, form names and defined terms ("qualifying surviving spouse").
- **New sources:** tier-1 primary pages first (CONVENTIONS §4b). Save each as
  `tools/refcache/<stem>.txt` with line 1 = `<URL>\tfetched <YYYY-MM-DD>`, then
  the page text, and append a JSON row
  `{"file","title","url","fetched","status","licence","words"}` to
  `tools/refcache/_pending/<NN-file>.json`. Use the stem prefixes in
  `tools/build_sources.py` GROUPS (`usc26_`, `rp_`, `notice_`, `p<num>`,
  `f<form>`/`i<form>`, `irs_`, `cfr26_`/`cfr31_`). **Do NOT edit `index.json`
  or `tools/fetch_refcache.py`** (the controller merges and assigns the row
  id). Identify your client honestly.
- **Blocked pages:** if a site shows a bot check, an "unblock" redirect, a
  redirect loop or returns 403/503 (ssa.gov already does), do NOT try
  alternate routes (other user agents, browsers, APIs, mirrors of the same
  page). Use a cached file or another tier-1 page that loads normally, or
  hedge/cut the claim and record it in your ledger.
- Never open prep vendors, competitors, paid tax services, tax blogs,
  Wikipedia or Quizlet for content. IRS sample SEE questions: style only,
  never reproduced.

## Gates you must pass before you finish (from `EnrolledAgent/Book-02-Part2-Businesses`)

```
python3 qa/measure.py manuscript/<file>.md
python3 qa/answer_check.py manuscript/<file>.md
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md
python3 qa/outline_coverage.py manuscript
python3 qa/domain_mix.py manuscript
python3 qa/absolutes.py manuscript/<file>.md
python3 qa/punct_tell.py manuscript/<file>.md
python3 qa/outlier_tell.py manuscript/<file>.md
python3 qa/padding_tell.py manuscript/<file>.md
python3 qa/source_domain_check.py manuscript/<file>.md
python3 qa/source_overlap.py manuscript/<file>.md
python3 qa/cross_dupe.py manuscript
python3 qa/cross_dupe.py --also ../Book-01-Part1-Individuals/manuscript-publish manuscript
python3 qa/source_overlap.py --ref ../Book-01-Part1-Individuals/manuscript-publish manuscript/<file>.md
python3 qa/shared_runs.py 7 manuscript/<file>.md ../Book-01-Part1-Individuals/manuscript-publish
python3 qa/shared_runs.py 7 manuscript/<file>.md tools/refcache
python3 qa/fig_order_check.py manuscript --drafting
python3 qa/fig_width_check.py manuscript/<file>.md
python3 qa/fig_credit_check.py manuscript/<file>.md
```

Whole-book gates may show findings from OTHER files that are mid-draft; ignore
those, but fix anything that involves your file (including a duplicate between
your item and another chapter's — re-angle YOUR item). Also grep your file with
the CONVENTIONS §11 real-name grep, the §1 US-spelling grep, for
`official|IRS-approved|authorized|actual exam|real exam|recalled|guarantee|Prometric|40-130|\b105\b`,
and for stale pre-2026 figures you may remember (e.g. a pre-2026 §179 limit,
wage base, mileage rate or 1099 threshold; KEY-FACTS-2026-BUSINESS lists the
2026 values); every hit must go.

Then self-check: answer every item from your chapter's teaching only, without
looking at the key, recompute every numeric answer, and confirm each key and
each "Why not" clause.

## Hard rules

- US spelling. Banned claims (CONVENTIONS §3, §6). No brand names, no real
  people, preparers, firms or businesses.
- Prefer roles ("your client", "a single filer", "the executor"). If you need
  a fictional name, pick a distinctive one and list it in your final report
  (the controller registers it); do not edit CONVENTIONS.md.
- Never `-->` inside a comment.
- Never `git add` or `git commit`.
- **Your final report must NOT print key letters or key sequences.** Report:
  file, item count, sections/anchors with codes, format counts (direct /
  incomplete / except), gates (pass/fail line per gate), sme rows by result
  code, high-risk rows touched, new refcache files, fictional names used, and
  anything you could not clear.


**Rule clarified 2026-11-17 (controller):** never print a pre-2026 dollar figure anywhere, not even as a labeled wrong-year distractor (CONVENTIONS §4a wins). Build wrong answers from 2026 figures only: another filing status's amount, a pre-phase-out cap, a neighbouring bracket boundary, a skipped step.
