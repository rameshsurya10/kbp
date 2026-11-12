# CONVENTIONS — EPA 608 Universal Exam Study Guide 2027 (EPA608 Book 1)

Written 2026-11-12 at the scaffold, ported from CRCST Book 1's CONVENTIONS.md
(itself from CCMA and SIE). This is a **real, tracked file in the book folder**
(never a symlink).

Precedence: **parser > ITEM-FORMAT.md > this file > PLAN.md.** Exam facts come
only from EXAM-FACTS.md; regulatory numbers only from the cached regulation text
(`tools/refcache/`, summarized in `tools/refcache/KEY-FACTS.md`).

## 1. Voice, spelling, layout

- **Author:** Cole Brandt (shared pen name with the WeldPass CWI and
  PressurePass API books). Plain English for HVAC/R technicians and
  apprentices: short sentences, second person, concrete shop scenarios ("You
  are recovering R-410A from a rooftop unit..."). Honest about limits ("check
  the current regulation", "follow the equipment manufacturer's instructions").
  No hype, no exclamation marks.
- **US spelling only:** color, gray, labor, center, program, catalog, aluminum,
  vapor, liter (we print "L"), meter, odor, fiber, sulfur, license, practice
  (noun and verb), analyze, organize. Grep the built PDF for
  `licence|colour|centre|catalogue|aluminium|grey|odour|fibre|vapour|sulphur|metre|litre|-ise\b|-isation\b`.
- **Units:** US customary as the regulation writes them: psig and psia (say
  which), inches of mercury (in Hg) vacuum, mm Hg absolute, microns only where
  a source uses them, pounds (lb) of refrigerant charge, °F (°C in parentheses
  only where a source gives it). Print values **exactly as the cited source
  states them**, never rounded into a rule of thumb. One space between number
  and unit (`25 lb`, `4 in Hg`, `130 °F`). A leading zero always (0.5), never a
  trailing zero.
- **B&W interior:** no meaning carried by color. Cylinder and hose colors are
  named in words ("a recovery cylinder has a gray body and a yellow top");
  figures label every element by name, never by shade alone.
- **Never start a paragraph with `**1. `** (FLASH_RE). Steps are `1. ` lists or
  `**Step 1:**`.

## 2. Exam facts (copy from EXAM-FACTS.md only)

Four tests: Core (Group 1), Type I (small appliances), Type II (medium-, high-
and very high-pressure, except small appliances and MVACs), Type III
(low-pressure). Each type test = 25 Core + 25 type questions; **Universal = 100
(25 Core + 25 Type I + 25 Type II + 25 Type III)**, taken at once or by combining
passing scores (Appendix D (d)). **Passing score 70 percent** on the closed-book
tests; Type I mail-in **84 percent** and it cannot count toward Universal
(Appendix D (a), (e)). Core taken open book cannot be used for Universal (E1).
Closed-book, proctored; questions drawn from EPA's bank; multiple versions.
Wallet card within 30 days; **credentials do not expire**; keep a copy of the
certificate until three years after you stop working as a technician (82.161).

**Never state:** an official time limit (none exists: "set by your testing
program"); any fee amount; that the 70 percent must be earned on EACH section
of a Universal test (not in the cached regulation — "confirm with your testing
program"); that this book's questions are or resemble the EPA bank's; that EPA
announced the 2027 bank.

**2027 question bank (SECONDARY, EXAM-FACTS §5):** always "the certifying
organizations report..." (a revised bank of about 400 items adding general
A2L/A3 knowledge; the older bank used only through January 1, 2027; certified
technicians do not retest). Tell readers to confirm with their testing program.

## 3. Claims and policy (EXAM-FACTS §6)

- **Never** "EPA-approved" for this book or any study material (EPA "does not
  review or approve any training preparatory programs or materials", E4). The
  book MAY say that EPA approves **certifying programs** (40 CFR 82.161) and
  certifies reclaimers and recovery-equipment testing organizations.
- **Never** "actual/real exam questions" or "questions from the EPA test bank":
  the bank is released only to approved programs (82.161(c)).
- "Official" only as part of a source's own name, never as a claim about this
  book or the exam.
- ASHRAE 15/34, AHRI 700, UL 60335-2-40 are paywalled: **cite by name only**
  for widely published facts; never quote them or reproduce their tables.
- **Not legal or professional advice.** Every regulatory statement is "what the
  exam expects a technician to know" plus "check the current regulation and your
  certifying program"; practice defers to "the equipment manufacturer's
  instructions and your employer's procedures".
- Metadata: no dollar/income figures in title, subtitle, keywords or cover. No
  QR codes, no online-only content. Every count on the cover/listing equals the
  built book (`qa/listing_consistency.py --final`).

## 4. Sources

**Exam facts only:** EXAM-FACTS.md rows (40 CFR 82.161, Appendix D, EPA
certification pages). They clear Ch1, the front matter and the exam intros.

**Tier 1 — clears a content tag alone (US government text):**
- **40 CFR Part 82 Subpart F** (82.150-82.169, Appendices A-E) and **40 CFR
  Part 84 Subpart C** (84.100-84.120, AIM Act), via Cornell LII
  (`cfr40_*`); 42 U.S.C. 7671d, 7671g, 7413 (`usc42_*`); 40 CFR 19.4 penalty
  table.
- **EPA pages:** Section 608 program pages and fact sheets (`epa608_*`), HFC /
  AIM Act pages and ER&R fact sheets (`hfc_*`), SNAP (`snap_*`), ozone layer and
  ODS phaseout (`oz_*`, `ods_*`). EPA's Test Topics page (`epa608_test_topics`)
  clears "this is tested" and the qualitative practices it names, never a
  regulatory number.
- **OSHA and DOT regulation text** via LII: 29 CFR 1910.101/.132/.133/.138;
  49 CFR 172.400, 173.301, 173.304a.

**Tier 2 — named only, never quoted:** ASHRAE 15 and 34, AHRI 700 (its 2016
edition is incorporated into Appendix A, which IS tier 1), UL 60335-2-40.
Never state a value whose only source is the standard.

**Tier 3 — fact-check only, never cited:** manufacturer manuals and trade
training material. They may confirm a detail; the printed tag cites a tier-1
file.

**Never** cleared, cited or named as a source: prep vendors and competitors,
certifying programs' own study material, HVAC trade blogs and forums (ACHR
News, SupplyHouse, ESCO, HVAC School, Pass608...; ACHR/SupplyHouse/ESCO may be
mentioned only through the EXAM-FACTS §5 "certifying organizations report"
wording, never as a source row), Wikipedia, Quizlet, Study.com, Chegg.

- **Leak repair has two programs** (KEY-FACTS §1). Every leak-repair sentence
  and item says which refrigerant class and which rule: 82.157 (CFC/HCFC, 50 lb
  and up) or 84.106 (HFC or substitute with GWP above 53, 15 lb and up, from
  January 1, 2026). The percentages (20/30/10) are the same in both.
- Cache before citing: `python3 tools/fetch_refcache.py tools/refcache` (honest
  User-Agent; owned by the sources task). A writer who needs a new source saves
  the page text (line 1 `<URL>\tfetched <date>`) and lists it in
  `tools/refcache/_pending/<NN-file>.json`. **Never bypass a bot check or 403**
  (no other user agents, no browsers, no mirrors of the same page).
- Tag form: `[VERIFY: <refcache stem> (<paragraph>)]` on the same line as the
  claim (teaching sentence or key line), never in a stem or distractor, e.g.
  `[VERIFY: cfr40_82_157 ((c)(2))]`.

### 4b. Calculations

Calculations in this book (leak-rate percentages, psig + 14.7 = psia, pounds
recovered vs required percentage, 80 percent of a cylinder's capacity) are
written in the forms `qa/calc_check.py` and `qa/answer_check.py` parse
(ITEM-FORMAT §1d). A stated number equals the true value rounded to the
decimals written. A leak-rate item uses the numbers in its own stem; it never
asks the reader to apply a full leak-rate formula the regulation does not give
in the stem.

## 5. Brand / secondary-domain list

Mirrors `qa/source_domain_check.py` BRAND_RE; add to both together:
Wikipedia, Quizlet, Study.com, Chegg, HVAC School (hvacrschool), Pass608,
achrnews.com, blog.supplyhouse.com, escogroup.org, Mainstream Engineering,
SkillCat; Mometrix, Kaplan, Newstone, Test Prep Books, TPB Publishing, Apex Test
Prep, Practice Test Geeks, Union Test Prep, Smart Edition, Ascencia, For
Dummies; and the misuses "EPA-approved study/guide/book/practice/questions/
materials/course/review", "actual/real (EPA) exam questions", "official (EPA)
(608) study/guide/practice test". (EPA 608 shelf competitors are added here
and in BRAND_RE when the listing research names them.)

## 6. Disclaimer and listing rules

- Disclaimer (mandated, verbatim): "This book is an independent study guide. It is not affiliated with, sponsored by or endorsed by the U.S. Environmental Protection Agency or by any certifying program, and it contains no questions from the EPA test bank. Regulations change, so check the current rule in 40 CFR Part 82 and confirm exam details with your certifying program."
- Print it **verbatim** on the copyright page, in Ch1, on the back cover and in
  the listing description. `qa/source_overlap.py` exempts exactly that text and
  `qa/listing_consistency.py` checks it is present; both read it from this
  bullet (EXAM-FACTS.md has no disclaimer line). Change it here only.
- Allowed listing claim: "follows EPA's published Section 608 Test Topics".
- **Banned in the listing** (`qa/listing_consistency.py` BANNED): official,
  EPA-approved, EPA-certified study/guide/book, endorsed (outside the
  disclaimer), real/actual exam questions, test bank questions, guarantee, pass
  rate, pass on your first try, #1, best, ultimate, proven, approved, aligned,
  bestseller, top-rated, any passing percentage (70 / 84 percent are fine
  INSIDE the book, not in the listing).
- **Banned in the PDF** (PDF_CLAIMS): EPA-approved study material, actual/real
  exam questions, "questions from the EPA bank", official guide/practice,
  guarantee, pass rate.

## 7. Figures

Original code-drawn SVG line art in `figures/src/` only (8 planned, F1-F8,
PLAN.md §5; drawn by `figures/build_svgs.py`); B&W; labels ≥ 7 pt at placed
width (6.5 in, `figures/design-widths.json`); numbered F1-F8 by first
reference; placement lines and the credit line `*Figure: original illustration
by the author.*` exactly as in `figures/SOURCES.md`. No stock, CC-licensed, AI
or manufacturer images, and nothing traced or adapted from EPA, ASHRAE, AHRI,
UL, manufacturer or trade-school art. F2 (safety classes) prints class names
only. F6 and F8 print no number a cached tier-1 source does not state (the 80
percent fill line is labeled as EPA's test-topic guidance). Every SVG validates
as XML.

## 8. Fictional name registry

Fictional names only. Prefer roles ("a technician", "the service manager",
"the building owner", "an apprentice"). Register every new person, company or
building here **before** using it. No name is reused across the three practice
exams; chapter names may not appear in any exam. Reserved for ITEM-FORMAT's
example only: **Ms. Odalys Vantreese** and "Harbor Lane Bakery". Names used in
the WeldPass and PressurePass books are not reused here.

| Name | Kind | Used in |
|---|---|---|
| (none yet) | | |

## 9. Technical currency (print exactly this, dated or hedged)

- **Leak-repair thresholds and timelines:** from 82.157 / 84.106 only, naming
  the rule and refrigerant class; "as of" the cached text; the May 2026 TRU
  proposal is not law (KEY-FACTS §1).
- **Evacuation levels:** Table 1 of 82.156(a) and 82.156(b) only, with the
  November 15, 1993 equipment split. Print the table in the book's own layout
  (it is public-domain regulation text, but paraphrase the headings).
- **Phaseout dates and the AIM Act:** from the EPA ODS / HFC pages; the
  Technology Transitions dates were revised in May 2026 — print only what the
  cached fact sheet says, dated.
- **Penalty:** the current inflation-adjusted figure from 40 CFR 19.4, dated
  ("for penalties assessed on or after January 8, 2025"); say older materials
  quote lower numbers. Never key an exam item on an exact dollar amount.
- **A2L/A3:** SNAP listings (GWP, safety class) and EPA safety pages only; ASHRAE
  34 and UL 60335-2-40 named, never quoted.
- **Values with no cached source** (Type III maximum leak-test pressure,
  recovery-device high-pressure cut-out, rupture-disc setting; GAPS.md): teach
  the principle ("never exceed the manufacturer's maximum test pressure") and
  print no number unless a new tier-1 source is cached.
- **2027 re-check:** before upload, re-run `tools/fetch_refcache.py`, re-read
  EPA's 608 certification and HFC regulatory-actions pages for the bank notice
  and any final ER&R revision, and re-check every row in `sme/00-high-risk.md`.

## 10. Items (summary — ITEM-FORMAT.md is the contract)

- 4 options (A-D), one best answer; rationale "Correct: … Why not the others:
  A …; B …; D …" naming a concrete error per distractor.
- No "all of the above" / "none of the above"; no trick negatives — a negative
  stem only with a bolded **NOT** or **EXCEPT**.
- Key letters ≈ 25% each per file; max run 2; no repeated 4-window; keyed option
  is the longest in ≤ 35% of items (and ≥ 12% book-wide, no inverse tell); no
  lone hedged / two-clause / "generally" key.
- Prefer scenario and application stems (a technician at a recovery machine, a
  leak-rate calculation the owner hands you, a chiller with excessive purging);
  each exam ≥ 50% application/analysis.
- **NO TEXT REUSE** with any source (cross_dupe 0, source_overlap 0, shared_runs
  7 read by hand); no source sentence copied (the shared-run limits in §12 apply).
- **Allocation** (`qa/domain_mix.py` is the authority):

| File | Section | Items |
|---|---|---|
| 02 Ozone, climate and the law | core | 40 |
| 03 Section 608 rules | core | 40 |
| 04 Refrigerants, oils, blends, A2L/A3 | core | 40 |
| 05 Cycle, P-T, gauges, leak detection | core | 30 |
| 06 Recover, recycle, reclaim, evacuation | core | 25 |
| 07 Safety, cylinders, shipping | core | 25 |
| 08 Type I: small appliances | t1 | 80 |
| 09 Type II: leak detection and repair rules | t2 | 70 |
| 10 Type II: recovery, evacuation, safety | t2 | 70 |
| 11 Type III: low-pressure systems and chillers | t3 | 80 |
| **Chapters** | | **500** |
| 12 Universal Practice Exam 1 (Q1-25 core, Q26-50 t1, Q51-75 t2, Q76-100 t3) | all | 100 |
| 13 Universal Practice Exam 2 | all | 100 |
| 14 Universal Practice Exam 3 | all | 100 |
| **Book** | | **800** |

- **Outline codes:** `OUTLINE: II.2` (24 codes: C.1-C.7, I.1-I.4, II.1-II.6,
  III.1-III.7; `qa/outline_coverage.py` OUTLINE_TOPICS, PLAN.md §3); every
  teaching heading carries its code(s) and an anchor `{#chNN-name}`.

## 11. Real-name grep list (reviewer grep; 0 hits as examples)

No real person, contractor, building, manufacturer or product **brand** as an
example (equipment and refrigerant trade names). Generic names are fine ("a
recovery machine", "a rooftop unit", "a centrifugal chiller", "R-454B"). ASHRAE
designations (R-numbers) are not brands. Agencies, statutes and standards
bodies are allowed. Trade names in a cached SNAP table (e.g. "Opteon") are never
printed.

```
grep -nEi "\b(carrier|trane|york|daikin|lennox|rheem|goodman|copeland|danfoss|emerson|chemours|opteon|honeywell|solstice|genetron|freon|forane|arkema|koura|yellow jacket|fieldpiece|testo|appion|inficon|robinair|bacharach|mastercool)\b" manuscript/*.md
```

("Freon" is a trademark: write "R-12" / "refrigerant".)

## 12. Process

- No agent `git add` / `git commit` (the user commits).
- One writer per file; fix rounds queued.
- **Shared-run limits (as CRCST):** `source_overlap.py` 0 runs of 12+ words vs
  the refcache; `shared_runs.py 7` read by hand, target 0 apart from stock stems
  and regulation names; never paraphrase a source sentence-by-sentence.
- Reports never print key letters or key sequences.
- Every chapter and exam gets a blind solve of a keyless copy (`tools/blind.py`).
- Build traps (memory): `generate_book.py` defaults to `manuscript/` — publish
  builds use `MANUSCRIPT_DIR_OVERRIDE=manuscript-publish` after
  `strip_verify.py --build`; never `--pdf` alone on stale HTML; grep the publish
  PDF for `[VERIFY` (must be 0); run `/build_toc.py` and `/fix_docx_toc.py`;
  render covers and look.
- **Blocked pages:** if a site shows a bot check or returns 403, do not try
  alternate routes (APIs, other user agents, browsers, mirrors). Use a cached
  file or another tier-1 page that loads normally, or hedge/cut the claim and
  record it in the ledger.
- KDP: the user confirms every irreversible step; click nothing on a pricing
  page before the user's explicit Publish OK.
