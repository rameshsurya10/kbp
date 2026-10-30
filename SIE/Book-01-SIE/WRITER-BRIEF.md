# Writer brief — SIE chapters 6–17 (parallel drafting, 2026-10-22)

You write ONE manuscript file (or one pair, named in your task). Other writers are
drafting other files at the same time. Read these first, in this order:

1. `CONVENTIONS.md` — rules of the book (voice, claims, sources, names, rule currency).
2. `ITEM-FORMAT.md` — the exact item format the parsers read. **The parser wins.**
3. `EXAM-FACTS.md` — exam facts and rule-currency table (§5–§7).
4. `SIE_Content_Outline_2025-10.txt` — your outline codes (mirror only short headings).
5. `manuscript/05-equity.md` — an approved chapter. Match its structure, depth,
   voice, item style and rationale length. Do NOT reuse its wording or scenarios.
6. The plan's task text for your chapter (in your prompt).

## What to produce

- `manuscript/<NN-file>.md`: drafting-notes comment, `# Chapter N: Title`, a short
  intro, teaching sections `## Title (code) {#chNN-name}`, practice sets
  `### Practice set: … (Qa-Qb)` after the sections they test, items Q1..Qn per
  ITEM-FORMAT, one TAG per item with a TEACH anchor in the same file.
- Exactly the item count in your prompt, all tagged with your chapter's section.
- Teaching must cover every outline bullet assigned to you at exam depth, and
  every item must be answerable from your own chapter's teaching.
- `sme/<NN-file>.md`: copy `sme/_TEMPLATE.md`; one row per VERIFY tag and per
  FACT-CHECK comment, **cleared** against the cached primary text (Y / FETCHED-Y /
  CHANGED / HEDGED; quote ≤ 15 words with refcache file and line). Target: 0 rows
  left SME/ESCALATE. If a fact cannot be cleared from a primary source, hedge it
  in print or cut it.

## Sources (mandatory)

- Every rule number, dollar amount, percent, age, day count and date carries
  `[VERIFY: <refcache file> (<section>)]` on the same line, and the value is
  checked against the cached text — never from memory.
- 186 primary sources are already in `tools/refcache/` (see `index.json`). Use them.
- **New sources:** fetch primary pages only (CONVENTIONS §4). Save each as
  `tools/refcache/<stem>.txt` with line 1 = `<URL>\tfetched 2026-10-22`, then the
  page text. Record it by writing/appending a JSON list row
  `{"file","title","url","fetched","licence","words"}` in
  `tools/refcache/_pending/<NN-file>.json`. **Do NOT edit `index.json` or
  `tools/fetch_refcache.py`** (other writers run in parallel; the controller
  merges). finra.org rate-limits: space requests a few seconds apart.
- Never open competitors, prep vendors, Investopedia, Wikipedia, or the FINRA
  practice test. Never copy rule text — paraphrase and cite by number.

## Gates you must pass before you finish (from the book dir `SIE/Book-01-SIE`)

```
python3 qa/measure.py manuscript/<file>.md
python3 qa/answer_check.py manuscript/<file>.md
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md
python3 qa/sie_calc.py manuscript/<file>.md
python3 qa/outline_coverage.py manuscript
python3 qa/section_mix.py manuscript
python3 qa/absolutes.py manuscript/<file>.md
python3 qa/punct_tell.py manuscript/<file>.md
python3 qa/outlier_tell.py manuscript/<file>.md
python3 qa/padding_tell.py manuscript/<file>.md
python3 qa/source_domain_check.py manuscript/<file>.md
python3 qa/source_overlap.py manuscript/<file>.md --ref ../../RealEstate-PSI/Book-01-National/manuscript
python3 qa/cross_dupe.py manuscript --also ../../RealEstate-PSI/Book-01-National/manuscript
python3 qa/shared_runs.py 7 manuscript/<file>.md ../../RealEstate-PSI/Book-01-National/manuscript
python3 qa/fig_order_check.py manuscript --drafting
python3 qa/fig_width_check.py manuscript/<file>.md
python3 qa/fig_credit_check.py manuscript/<file>.md
```

Whole-book gates may show findings from OTHER files that are mid-draft; ignore
those, but fix anything that involves your file (including a duplicate between
your item and another chapter's — re-angle YOUR item). Read the shared_runs
report by hand: 0 runs ≥ 7 words apart from stock stems. Also grep your file
with the CONVENTIONS §6 real-issuer grep and for `T\+2`, `licence`, `-ise\b`.

Then self-check: answer every item from your chapter's teaching only, without
looking at the key, and confirm each key and each "Why not" clause.

## Hard rules

- US spelling. No "official", "guarantee", "pass rate", "best", etc. (CONVENTIONS §3).
- No real issuers/tickers/fund families. Prefer generic roles ("a customer",
  "an issuer"). If you need a fictional name, pick a distinctive one and list it
  in your final report (the controller registers it); do not edit CONVENTIONS.md.
- Never `-->` inside a comment; `->` in calc annotations.
- Key letters ≈ 25% each; max run 2; no repeated 4-letter window; keyed option
  longest in ≤ 35% of items; numeric options ascending.
- Never `git add` or `git commit`.
- **Your final report must NOT print key letters or key sequences.** Report: file,
  item count, sections/anchors, gates (pass/fail line per gate), sme rows by
  result code, new refcache files, fictional names used, page-relevant notes,
  and anything you could not clear.
