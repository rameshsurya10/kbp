# Writer brief — EA Part 3 (Representation, Practices and Procedures) chapters 2–13 (parallel drafting)

Adapted 2026-11-25 from EA2-2026 (Part 2) WRITER-BRIEF.md (itself from EA1-2026,
EPA608 Book 1, CRCST, CCMA and SIE). You write ONE manuscript file (named in your
task). Other writers are drafting other files at the same time. Read these first,
in this order:

1. `CONVENTIONS.md` — rules of the book (voice, US spelling, claims, sources,
   technical currency, names). **§3 claims (incl. the Part 3 subject-matter
   wording), §4a TAX-YEAR rule, §4b source tiers (the IRM clears IRS procedure
   only), §4c calculations and dates and §9 technical currency are hard rules.**
2. `ITEM-FORMAT.md` — the exact item format the parsers read, with a worked d1
   example. **The parser wins.**
3. `EXAM-FACTS.md` — exam facts and book policy (§3 formats, §6 outline, §7
   2026 law and procedure, §10 naming).
4. `PLAN.md` §3-§4 — your chapter's domain, outline codes, per-code item guide
   and figures. Your stub's drafting-notes comment lists the main cached sources.
5. `tools/refcache/KEY-FACTS-2026-PROCEDURE.md` — every 2026 number you may need
   (penalty amounts with their filing-year condition, statutory amounts and time
   limits, fees, thresholds), with the cached file and paragraph to re-read, and
   its GAP section — what is NOT final or NOT cached (never key those).
6. `tools/refcache/psi_see_cib_12238.txt` pp.38-42 — PSI's Part 3 outline. Use
   it to decide WHAT to teach; **never copy or closely paraphrase its wording**.
7. The first approved chapter in `manuscript/` once one exists (until then,
   `../Book-02-Part2-Businesses/manuscript-publish/11-advising-business-taxpayer.md`
   shows the target depth and rationale length — structure only. **Parts 1 and 2
   are siblings under the same pen name: nothing of their wording, scenarios or
   items may carry over**; run_all.sh gates this against both).

## Audience and voice

Candidates for the IRS Special Enrollment Examination, Part 3: working return
preparers who want to represent clients, Part 1 and Part 2 passers, bookkeepers
and career changers. Most know return preparation; few have handled a levy, an
appeal or an OPR referral. Write **plain English**: short sentences, second
person, one idea per paragraph, a concrete representation scenario for each rule
("Your client calls about a notice of intent to levy dated ...", "You signed a
return that ..."). Explain the WHY behind each rule in one sentence (why a
practitioner must return client records, why the CDP deadline matters). Define
every term at first use; spell out each abbreviation at first use in the chapter
(OPR, CAF, CDP, CAP, CSED, TFRP, OIC, RCP, TAS, ERO, EFIN, PTIN, AFSP, RAR).
**US spelling throughout** (CONVENTIONS §1). No hype, no exclamation marks,
never "you will pass".

## What to produce

- `manuscript/<NN-file>.md`: a drafting-notes comment, `# Chapter N: Title`, a
  short intro, teaching sections `## Title (code) {#chNN-name}`, worked
  examples with the arithmetic shown, practice sets `### Practice set: …
  (Qa-Qb)` after the sections they test, items Q1..Qn per ITEM-FORMAT, one TAG
  per item `<!-- TAG: <domain> | OUTLINE: <code> | TEACH: chNN-anchor -->`
  with the TEACH anchor in the same file. Outline codes look like `2.2`.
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
  deadline, a wrong form, the wrong person's duty, a misapplied rule).
- **No "all of the above", no "none of the above".**
- **No trick negatives.** A negative stem only with a bolded **EXCEPT** or
  **NOT**.
- Key letters ≈ 25% each; max run 2; no repeated 4-letter window; keyed option
  longest in ≤ 35% of items. Numeric options ascending, same form on all four.

## Computation and date items

- **Compute every numeric answer yourself, in full, before you write the
  options**, and print the arithmetic in the rationale, one step per clause,
  in the calc_check form (ITEM-FORMAT §1d): `0.05 x 8,000 = 400`,
  `5 x 400 = 2,000`, `0.5 x 3,000 = 1,500`. **No `$` inside the arithmetic.**
- `qa/calc_check.py` and `qa/answer_check.py` must PASS on your file: every
  stated computation true, and at least one landing exactly on the keyed
  option.
- Build distractors from **named, realistic errors**: the 25 percent cap
  ignored, the failure-to-pay reduction of the failure-to-file rate skipped,
  the section 6694(b) amount used for a section 6694(a) case, the per-return
  amount applied per client, the wrong lookback period.
- **Rates and allowances come from the stem.** An interest rate, a Collection
  Financial Standards allowance or a quarterly figure is stated in the stem;
  never key a moving figure the reader would have to remember.
- **Dates:** statute, deadline and lookback items state every date the rule
  needs in the stem; avoid weekend and holiday due dates unless the stem says
  how section 7503 applies. Write each date step in words in the rationale and
  add a FACT-CHECK comment with the dates so the controller can re-compute them.
- State every condition the rule needs (who signed what, which form is on file,
  whether a return was filed, whether the taxpayer requested a hearing in time).

## Law and procedure accuracy

- **TAX-YEAR rule (CONVENTIONS §4a): every number is the 2026 value**, read in
  the cached FINAL source and tagged `[VERIFY: <file stem> (<paragraph>)]` on
  the same line. Indexed penalty amounts carry the Rev. Proc.'s filing-year
  condition in the printed sentence. Never a pre-2026 figure.
- **GAP rows are never keyed** (KEY-FACTS-2026-PROCEDURE GAP section).
- **Circular 230 is 31 CFR Part 10** (`cfr31_10_*`): cite the section you
  re-read; where Pub 230 (Rev. 6-2014) and the current CFR text differ, the CFR
  text wins. The old covered-opinion rules are history only.
- **IRM = IRS procedure, not law.** Phrase IRM-sourced rules as what the IRS's
  procedures provide.
- Verify section and paragraph numbers in the cached text before printing them.
- Exam facts only from EXAM-FACTS (PSI since March 2026; 200-800 scale, 500
  passes; never the old Prometric scale).
- Who does what: the practitioner, the preparer, the taxpayer, the IRS
  function (Collection, Examination, Appeals, OPR, TAS), the court. Items say
  whose duty or right it is.
- Names are generic (CONVENTIONS §11): no real practitioners, firms, IRS
  employees, software, banks or case names as scenarios.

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

## Gates you must pass before you finish (from `EnrolledAgent/Book-03-Part3-Representation`)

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
python3 qa/cross_dupe.py --also ../Book-02-Part2-Businesses/manuscript-publish manuscript
python3 qa/source_overlap.py --ref ../Book-01-Part1-Individuals/manuscript-publish manuscript/<file>.md
python3 qa/source_overlap.py --ref ../Book-02-Part2-Businesses/manuscript-publish manuscript/<file>.md
python3 qa/shared_runs.py 7 manuscript/<file>.md ../Book-01-Part1-Individuals/manuscript-publish
python3 qa/shared_runs.py 7 manuscript/<file>.md ../Book-02-Part2-Businesses/manuscript-publish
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
for the Part 3 claim forms `IRS-approved|IRS-authorized|authorized by the IRS|approved by the IRS`,
and for stale pre-2026 figures you may remember (e.g. a prior-year section 6695
per-return amount, minimum failure-to-file penalty or user fee;
KEY-FACTS-2026-PROCEDURE lists the 2026 values); every hit must go.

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


**Rule clarified 2026-11-17 (controller):** never print a pre-2026 dollar figure anywhere, not even as a labeled wrong-year distractor (CONVENTIONS §4a wins). Build wrong answers from 2026 figures only: another penalty's amount, the other subsection's floor, a skipped cap or reduction, a wrong period.
