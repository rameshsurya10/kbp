# Writer brief — EPA 608 chapters 2–11 (parallel drafting)

Adapted 2026-11-12 from CRCST Book 1's WRITER-BRIEF.md (itself from CCMA and
SIE). You write ONE manuscript file (named in your task). Other writers are
drafting other files at the same time. Read these first, in this order:

1. `CONVENTIONS.md` — rules of the book (voice, US spelling, claims, sources,
   technical currency, names). **§3 claims, §4 sources (two leak-repair
   programs) and §9 technical currency are hard rules.**
2. `ITEM-FORMAT.md` — the exact item format the parsers read. **The parser wins.**
3. `EXAM-FACTS.md` — exam facts and book policy (§6).
4. `PLAN.md` §3-§4 — your chapter's section, outline codes, item count and figures.
5. `tools/refcache/KEY-FACTS.md` — every regulatory number you may need, with
   the cached file and paragraph to re-read; `tools/refcache/GAPS.md` — what is
   NOT sourced (never key those).
6. `tools/refcache/epa608_test_topics.txt` — EPA's topic list for your section.
   Use it to decide WHAT to teach; **never copy or closely paraphrase its
   wording**.
7. The first approved chapter in `manuscript/` once one exists (until then,
   `../../CRCST/Book-01-HSPA-CRCST/manuscript/09-steam-sterilization.md` shows
   the target depth and rationale length — structure only; nothing of its
   wording or subject carries over).

## Audience and voice

HVAC/R technicians and apprentices preparing for Section 608 Universal
certification. Plain English, second person, shop-floor scenarios (a rooftop
unit, a walk-in cooler, a centrifugal chiller, a window AC headed for scrap).
Explain the WHY behind each rule in one sentence (why liquid recovery is faster,
why vapor goes in first on a chiller). US spelling throughout (CONVENTIONS §1).

## What to produce

- `manuscript/<NN-file>.md`: a drafting-notes comment, `# Chapter N: Title`, a
  short intro, teaching sections `## Title (code) {#chNN-name}`, practice sets
  `### Practice set: … (Qa-Qb)` after the sections they test, items Q1..Qn per
  ITEM-FORMAT, one TAG per item `<!-- TAG: <section> | OUTLINE: <code> | TEACH: chNN-anchor -->`
  with the TEACH anchor in the same file. Outline codes look like `II.2`.
- **Exactly the item count in your task**, all tagged with your chapter's
  section (`python3 qa/domain_mix.py manuscript` shows `<section> n/N`).
- Teaching covers every EPA test topic grouped under your codes at exam depth,
  and every item is answerable from your own chapter's teaching.
- Spread items across your codes roughly in proportion to how much EPA lists
  under each; no code in your range left without items.
- `sme/<NN-file>.md`: copy `sme/_TEMPLATE.md`; one row per VERIFY tag and per
  FACT-CHECK comment, **cleared** against the cached text (Y / FETCHED-Y /
  CHANGED / HEDGED; quote ≤ 15 words with refcache file and paragraph). Target 0
  rows left SME/ESCALATE. A claim that matches a row in `sme/00-high-risk.md`
  also points to that row. If a fact cannot be cleared, hedge it in print or cut it.

## Item rules (all hard)

- Four options A-D, **one best answer**; a rationale for **every** distractor
  ("Why not the others: A …; B …; D …", each naming the concrete error).
- **No "all of the above", no "none of the above".**
- **No trick negatives.** A negative stem only with a bolded **NOT** or
  **EXCEPT**, and sparingly.
- Numbers checked: every calculation is written in the calc_check form and
  lands on the key (`qa/calc_check.py`, `qa/answer_check.py`); numeric options
  ascending with one shared unit.
- Key letters ≈ 25% each; max run 2; no repeated 4-letter window; keyed option
  longest in ≤ 35% of items.

## Regulatory accuracy (this book's main risk)

- **Every keyed fact traces to a cached source row** with
  `[VERIFY: <file stem> (<paragraph>)]` on the same line as the teaching
  sentence or key line, and the value is read in the cached text — **never from
  memory**.
- **Regulatory dates and thresholds come only from cached regulation text** (the
  `cfr40_*` LII files, `usc42_*`, `cfr40_19_4`) or the EPA page that states
  them. The Test Topics page names topics; it never clears a number.
- **Two leak-repair programs** (KEY-FACTS §1): 40 CFR 82.157 (CFC/HCFC, 50 lb
  and up) and 40 CFR 84.106 (HFC or substitute with GWP above 53, 15 lb and up,
  from January 1, 2026; not residential/light-commercial AC). The 20/30/10
  percent rates are the same; the coverage differs. Every leak-repair stem names
  the refrigerant (or class) and charge so only one rule fits. The Oct 2024
  rule may still change (a May 2026 TRU exemption is only proposed): teach the
  cached text.
- **Evacuation levels:** 82.156(a) Table 1 and 82.156(b) only; always state the
  November 15, 1993 equipment split and the 200-lb split where they matter.
- **2027 question bank:** "the certifying organizations report…" (EXAM-FACTS §5),
  never "EPA announced". No "EPA-approved" study material, no "actual exam
  questions" (CONVENTIONS §3).
- **ASHRAE 15/34, AHRI 700, UL 60335-2-40 are paywalled:** name them for widely
  published facts, never quote them, never reproduce their tables, never key an
  item on a value only they state. A2L/A3 facts come from SNAP and EPA pages.
- **GAP values** (Type III maximum leak-test pressure, recovery-device
  high-pressure cut-out, rupture-disc setting; GAPS.md): teach the principle,
  print no number, never key.
- Technician scope: the technician recovers, evacuates, leak-tests, charges,
  keeps records and reports; owner/operator duties (leak-rate calculation
  records, retrofit plans, EPA reports) are taught as the owner's, and items say
  whose duty it is.
- Equipment and refrigerant names are generic (CONVENTIONS §11): R-numbers yes,
  trade names no ("Freon", "Opteon" never).

## Sources and copying

- Use what is cached in `tools/refcache/` (`index.json`, 110 cached rows).
- **No copying source sentences.** Paraphrase in your own order and words.
  Limits as in CRCST: `qa/source_overlap.py` 0 runs of 12+ words vs the
  refcache; `qa/shared_runs.py 7` vs the refcache read by hand, target 0 runs
  apart from stock stems, regulation titles and defined terms (e.g. "industrial
  process refrigeration").
- **New sources:** tier-1 primary pages first (CONVENTIONS §4). Save each as
  `tools/refcache/<stem>.txt` with line 1 = `<URL>\tfetched <YYYY-MM-DD>`, then
  the page text, and append a JSON row
  `{"file","title","url","fetched","status","licence","words"}` to
  `tools/refcache/_pending/<NN-file>.json`. **Do NOT edit `index.json` or
  `tools/fetch_refcache.py`** (the controller merges and assigns the row id).
  Identify your client honestly.
- **Blocked pages:** if a site shows a bot check, an "unblock" redirect or
  returns 403 (osha.gov, cdc.gov/niosh, phmsa.dot.gov and federalregister.gov
  already do), do NOT try alternate routes (other user agents, browsers, APIs,
  mirrors of the same page). Use a cached file or another tier-1 page that
  loads normally, or hedge/cut the claim and record it in your ledger.
- Never open prep vendors, competitors, certifying programs' study material,
  HVAC trade blogs, Wikipedia or Quizlet for content.

## Gates you must pass before you finish (from `EPA608/Book-01-EPA-608-Universal`)

```
python3 qa/measure.py manuscript/<file>.md
python3 qa/answer_check.py manuscript/<file>.md
python3 qa/distractor_check.py manuscript/<file>.md
python3 qa/calc_check.py manuscript/<file>.md          # chapters with leak-rate / percent / psia math
python3 qa/outline_coverage.py manuscript
python3 qa/domain_mix.py manuscript
python3 qa/absolutes.py manuscript/<file>.md
python3 qa/punct_tell.py manuscript/<file>.md
python3 qa/outlier_tell.py manuscript/<file>.md
python3 qa/padding_tell.py manuscript/<file>.md
python3 qa/source_domain_check.py manuscript/<file>.md
python3 qa/source_overlap.py manuscript/<file>.md
python3 qa/cross_dupe.py manuscript
python3 qa/shared_runs.py 7 manuscript/<file>.md tools/refcache
python3 qa/fig_order_check.py manuscript --drafting
python3 qa/fig_width_check.py manuscript/<file>.md
python3 qa/fig_credit_check.py manuscript/<file>.md
```

Whole-book gates may show findings from OTHER files that are mid-draft; ignore
those, but fix anything that involves your file (including a duplicate between
your item and another chapter's — re-angle YOUR item). Also grep your file with
the CONVENTIONS §11 real-name grep, the §1 US-spelling grep, and for
`EPA[- ]approved|official|actual exam|real exam|test bank questions|Freon`.

Then self-check: answer every item from your chapter's teaching only, without
looking at the key, and confirm each key and each "Why not" clause.

## Hard rules

- US spelling. Banned claims (CONVENTIONS §3, §6). No brand names, no real
  contractors, buildings or products.
- Prefer roles ("a technician", "the service manager", "the building owner").
  If you need a fictional name, pick a distinctive one and list it in your final
  report (the controller registers it); do not edit CONVENTIONS.md.
- Never `-->` inside a comment.
- Never `git add` or `git commit`.
- **Your final report must NOT print key letters or key sequences.** Report:
  file, item count, sections/anchors with codes, gates (pass/fail line per
  gate), sme rows by result code, high-risk rows touched, new refcache files,
  fictional names used, and anything you could not clear.
