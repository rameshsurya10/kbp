# Writer brief — CCMA chapters 2–16 (parallel drafting)

Adapted 2026-10-28 from SIE Book 1's WRITER-BRIEF.md. You write ONE manuscript
file (named in your task). Other writers are drafting other files at the same
time. Read these first, in this order:

1. `CONVENTIONS.md` — rules of the book (voice, US spelling, trademark, sources,
   clinical currency, names). **§3 trademark and §9 clinical currency are hard rules.**
2. `ITEM-FORMAT.md` — the exact item format the parsers read. **The parser wins.**
3. `EXAM-FACTS.md` — exam facts; §5–§6 domains and task codes.
4. `PLAN.md` §3 — your chapter's sections, outline codes, knowledge range,
   item count and figures.
5. `CCMA_Test_Plan_2026-10-28.txt` — your task/knowledge statements. Use it to
   decide WHAT to teach; **never copy or closely paraphrase its wording**
   (© ATI/NHA; `source_overlap` and `shared_runs` read it).
6. The first approved chapter in `manuscript/` once one exists (until then, the
   SIE book's `manuscript/05-equity.md` shows the target depth and rationale
   length — structure only; nothing of its wording or subject carries over).

## What to produce

- `manuscript/<NN-file>.md`: a drafting-notes comment, `# Chapter N: Title`, a
  short intro, teaching sections `## Title (code) {#chNN-name}`, practice sets
  `### Practice set: … (Qa-Qb)` after the sections they test, items Q1..Qn per
  ITEM-FORMAT, one TAG per item `<!-- TAG: <domain> | OUTLINE: <code> | TEACH: chNN-anchor -->`
  with the TEACH anchor in the same file.
- **Exactly the item count in your task**, all tagged with your chapter's domain
  (`python3 qa/domain_mix.py manuscript` shows `dX n/N`).
- Teaching covers every knowledge statement in your range at exam depth, and
  every item is answerable from your own chapter's teaching.
- Spread items across your outline codes roughly in proportion to how much the
  test plan lists under each; no code in your range left without items.
- `sme/<NN-file>.md`: copy `sme/_TEMPLATE.md`; one row per VERIFY tag and per
  FACT-CHECK comment, **cleared** against the cached primary text (Y / FETCHED-Y /
  CHANGED / HEDGED; quote ≤ 15 words with refcache file and line). Target 0
  rows left SME/ESCALATE. A claim that matches a row in `sme/00-high-risk.md`
  also points to that row. If a fact cannot be cleared, hedge it in print or cut it.

## Clinical accuracy (this book's main risk)

- Every normal range, dose, angle, gauge, needle length, volume, time limit,
  schedule interval, regulation number and day count carries
  `[VERIFY: <refcache file> (<section>)]` on the same line, and the value is
  checked against the cached text — **never from memory**.
- Where sources disagree (ranges, BP categories, pediatric values), print the
  cited source's numbers with "typically" and defer to "your facility's policy";
  never key an item on a value that sources disagree about.
- MA scope only: the MA prepares, assists, measures, documents, reports and
  educates as directed; items never ask the MA to diagnose, prescribe or
  interpret beyond recognizing "normal vs report it".
- Never key an item on a state-specific scope rule or on this year's
  immunization schedule detail (CONVENTIONS §9).

## Sources (mandatory)

- 109 sources are already cached in `tools/refcache/` (see `index.json`). Use them.
- **New sources:** tier-1 primary pages first (CONVENTIONS §4). Save each as
  `tools/refcache/<stem>.txt` with line 1 = `<URL>\tfetched <YYYY-MM-DD>`, then
  the page text, and append a JSON row `{"file","title","url","fetched","licence","words"}`
  to `tools/refcache/_pending/<NN-file>.json`. **Do NOT edit `index.json` or
  `tools/fetch_refcache.py`** (the controller merges). cdc.gov, hhs.gov,
  fda.gov and dea.gov often refuse scripted requests: read them in a browser
  or with WebFetch and save the text by hand. Never bypass a site's bot check.
- Never open competitors, prep vendors, consumer-health sites, Wikipedia,
  Quizlet, or NHA's paid practice tests. Never copy agency text — paraphrase
  and cite.
- Do not read the CPT book's chapters for wording. Facts may overlap; text may not.

## Gates you must pass before you finish (from the book dir `CCMA/Book-01-NHA-CCMA`)

```
CPT=../../Phlebotomy/Book-01-NHA-CPT/manuscript
python3 qa/measure.py manuscript/<file>.md
python3 qa/answer_check.py manuscript/<file>.md
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md          # dosage/conversion chapters
python3 qa/outline_coverage.py manuscript
python3 qa/domain_mix.py manuscript
python3 qa/absolutes.py manuscript/<file>.md
python3 qa/punct_tell.py manuscript/<file>.md
python3 qa/outlier_tell.py manuscript/<file>.md
python3 qa/padding_tell.py manuscript/<file>.md
python3 qa/source_domain_check.py manuscript/<file>.md
python3 qa/source_overlap.py manuscript/<file>.md --ref "$CPT"
python3 qa/cross_dupe.py manuscript --also "$CPT"
python3 qa/shared_runs.py 7 manuscript/<file>.md "$CPT"
python3 qa/shared_runs.py 7 manuscript/<file>.md tools/refcache
python3 qa/fig_order_check.py manuscript --drafting
python3 qa/fig_width_check.py manuscript/<file>.md
python3 qa/fig_credit_check.py manuscript/<file>.md
```

Whole-book gates may show findings from OTHER files that are mid-draft; ignore
those, but fix anything that involves your file (including a duplicate between
your item and another chapter's — re-angle YOUR item). Read the shared_runs
reports by hand: 0 runs ≥ 7 words apart from stock stems. Also grep your file
with the CONVENTIONS §6 real-name grep and the §1 US-spelling grep, and for
`CCMA®|NHA®|Certified Medical Assistant\b|\bCMA\b`.

Then self-check: answer every item from your chapter's teaching only, without
looking at the key, and confirm each key and each "Why not" clause.

## Hard rules

- US spelling. Banned claims (CONVENTIONS §3). No brand-name drugs, no real
  clinics, providers, EHR vendors or patients.
- Prefer roles ("a patient", "a 4-year-old patient"). If you need a fictional
  name, pick a distinctive one and list it in your final report (the controller
  registers it); do not edit CONVENTIONS.md.
- Never `-->` inside a comment.
- Key letters ≈ 25% each; max run 2; no repeated 4-letter window; keyed option
  longest in ≤ 35% of items; numeric options ascending with one shared unit.
- Never `git add` or `git commit`.
- **Your final report must NOT print key letters or key sequences.** Report:
  file, item count, sections/anchors with codes, gates (pass/fail line per
  gate), sme rows by result code, high-risk rows touched, new refcache files,
  fictional names used, and anything you could not clear.


## Rule (controller, 2026-10-28): blocked pages
If a site shows a bot check or returns 403, do NOT try alternate routes (APIs, other user agents, browsers) to get around it. Use an already-cached file, another tier-1 page that loads normally, or hedge/cut the claim in print and record it in your ledger.
