# CONVENTIONS — Enrolled Agent (EA) Exam Part 2 Study Guide: Businesses (EA2-2026)

Written 2026-11-24 at the scaffold, ported from EA1-2026 (Part 1) CONVENTIONS.md
(itself from EPA608 Book 1, CRCST, CCMA and SIE). This is a **real, tracked file in the book
folder** (never a symlink).

Precedence: **parser > ITEM-FORMAT.md > this file > PLAN.md.** Exam facts come
only from EXAM-FACTS.md; tax-law numbers only from the cached sources in
`tools/refcache/` (summarized in `tools/refcache/KEY-FACTS-2026-BUSINESS.md`).

## 1. Voice, spelling, layout

- **Author:** Claire Ashby (same pen name as Part 1, EA1-2026; series voice). Plain English for tax-preparation
  candidates (return preparers, bookkeepers, career changers): short
  sentences, second person, concrete client scenarios ("Your client, a
  two-member LLC with $180,000 of gross receipts, ..."). Honest about limits ("check the
  current instructions", "confirm in the current PSI bulletin"). No hype, no
  exclamation marks. Never imply the author is an enrolled agent.
- **US spelling only:** license, practice (noun and verb), analyze, organize,
  program, center, labor, favor, judgment, installment, enrollment, canceled,
  traveled. Grep the built PDF for
  `licence|colour|centre|catalogue|favour|labour|judgement|instalment|enrolment|cancelled|travelled|-ise\b|-isation\b|-yse\b`.
- **Numbers:** dollars with `$` and thousands commas (`$2,200`, `$15,000,000`);
  percentages as `22%` in prose tables and `22 percent` in running text (pick
  one per chapter and keep it); ages and years as digits. Print values
  **exactly as the cited source states them**, never rounded into a rule of
  thumb. A leading zero always (0.9%), never a trailing zero.
- **Form and line names** as the IRS writes them: Form 1065, Schedule K-1 (Form 1065),
  Form 1120, Form 1120-S, Form 1041, Form 4562, Form 8995, Form 990, Schedule C, Schedule F. Line numbers only
  from a FINAL 2026 form (a DRAFT line number is HEDGED or omitted).
- **B&W interior:** no meaning carried by color.
- **Never start a paragraph with `**1. `** (FLASH_RE). Steps are `1. ` lists or
  `**Step 1:**`.

## 2. Exam facts (copy from EXAM-FACTS.md only)

Special Enrollment Examination (SEE), three parts; **Part 2 Businesses = 100
multiple-choice questions, 85 scored + 15 unscored** (not identified), four
options, one best answer, three formats (direct question, incomplete sentence,
"all of the following EXCEPT"), **3.5 hours** (4-hour appointment), two
optional 10-minute breaks that lock completed sections, closed book, on-screen
calculator only. **Administered by PSI Services LLC since March 1, 2026.**
**Scaled score 200-800; 500 passes**; a passing report shows no score. **$317
per part**. Up to 4 attempts per part per window; 3-year carryover; Form 23
within 1 year ($140). Domain weights (scored): 30 / 37 / 18 (Business Entities and Considerations / Business Tax Preparation / Specialized Returns and Taxpayers).
Teach PSI's "single best answer" rule explicitly (EXAM-FACTS section 3).

**Never state:** the old Prometric scale (40-130, pass 105) or Prometric as
the current vendor; any raw passing percentage or "you need N right to pass"
(PSI publishes none); the 2027-28 window dates or its tax-year sentence as
fact before the IRS/PSI publish them (until then: "the IRS's annual pattern
suggests ...; confirm in the current PSI bulletin", EXAM-FACTS section 5); pass
rates as IRS statistics (only "prep providers citing the exam administrator
report ...", EXAM-FACTS section 8); that this book's questions are or resemble
real exam questions; that international testing is available.

## 3. Claims and policy (EXAM-FACTS section 10; 31 U.S.C. §333)

- **Never** "official", "IRS-approved", "authorized", "endorsed" (outside the
  disclaimer), "certified" study material, "sanctioned", or any wording that
  could suggest IRS, Treasury or PSI approval. A disclaimer does **not** cure
  a false impression (§333(b)).
- **Never** "actual", "real", "recalled", "leaked" or "live" exam questions;
  never solicit them. Candidates sign an NDA (PSI bulletin pp.11, 19).
- **Never** "guarantee" (pass, results, refund of score).
- **No** IRS logo, eagle or seal, Treasury-style emblem, or government-look
  trade dress (IRS blue plus a seal-like roundel), in the book, figures or cover.
- **Allowed as exam identifiers:** "Enrolled Agent", "EA", "Special Enrollment
  Examination (SEE)", "IRS" (descriptively: "the IRS's Special Enrollment
  Examination", "IRS Publication 17"), "PSI" (as the exam administrator only),
  "Prometric" (historically only). "IRS-approved CE providers" may be printed
  as the IRS's own term for continuing-education sponsors.
- The title leads with "Enrolled Agent (EA) Exam", never "IRS".
- **Not tax or legal advice.** Every rule is "what the exam expects for tax
  year 2026" plus "check the current instructions"; scenarios are exam
  practice, not advice for a reader's own return.
- Metadata: no dollar figures in title, subtitle, keywords or cover. No QR
  codes, no online-only content. Every count on the cover/listing equals the
  built book (`qa/listing_consistency.py --final`).

## 4. Sources and the TAX-YEAR rule

### 4a. TAX-YEAR rule (hard)

- **Every dollar figure, threshold, phase-out, rate, limit and effective year
  printed in the book is the tax-year 2026 value**, read in one of: Rev. Proc.
  2025-32 (`rp_2025_32`), Pub 6079 (`p6079`), the text of P.L. 119-21
  (`pl119_21`) or the Internal Revenue Code as amended by it (`usc26_*`),
  another final 2026 Rev. Proc./Notice/news release (`rp_2025_19`,
  `notice_2025_67`, `notice_2026_10`, `irs_ir_2025_111`), or a **final** 2026
  form or publication (`p505`). `tools/refcache/KEY-FACTS-2026-BUSINESS.md` lists each
  value with its file and paragraph.
- Each such value carries `[VERIFY: <refcache stem> (<section/paragraph>)]`
  on the same line (ITEM-FORMAT §1f). The value is re-read in the cached file,
  never recalled.
- **Never a 2025 (or earlier) figure.** A prior-year publication (Pub 17 2025,
  501, 596, 970, 590-A/B, 969, 525, 523, 550, 559, 555; GAPS.md) explains
  rules OBBBA did not change; it never supplies a number.
- **DRAFT 2026 forms** (`*_2026_draft`) may confirm a statutory figure and show
  line mechanics; they never clear a number alone (cite the statute or Rev.
  Proc.). A form whose tax year is not legible is treated as DRAFT.
- **Items on not-yet-final details are banned:** any KEY-FACTS-2026 row marked
  GAP (2026 instruction wording, the §68 worksheet, enhanced-PTC status, §25D
  carryforward mechanics, full EITC lookup table, 1099-K 2026 instructions,
  529 K-12 effective year until re-read, the 2027-28 window/outline) may be
  taught only as "check the 2026 instructions" and is **never keyed**.
- Temporary provisions state their years in print: tips, overtime, car-loan
  and senior deductions apply to 2025-2028; the $40,400 SALT cap runs through
  2029 ($10,000 from 2030); the main energy credits ended after 2025.
- Name the 2025 law as "Public Law 119-21 (the 2025 reconciliation act,
  commonly called the One, Big, Beautiful Bill Act)" at first use; "P.L.
  119-21" after. Never a political nickname alone. The IRS's "Working Families
  Tax Cuts" page title may be cited as a page title.
- **Re-check before upload:** re-fetch the final 2026 forms, instructions and
  publications (Jan-Feb 2027), clear every DRAFT-FORM row, and run the
  post-2025 legislation sweep (EXAM-FACTS section 5).

### 4b. Source tiers

**Exam facts only:** EXAM-FACTS.md rows (PSI bulletin, irs.gov EA pages). They
clear Ch1, the front matter and the exam intros.

**Tier 1 — clears a content tag alone (US government text, final):**
- Internal Revenue Code, Title 26 (`usc26_*`, Cornell LII mirror of the OLRC
  text, amended through P.L. 119-21); P.L. 119-21 text (`pl119_21`).
- Treasury regulations and FinCEN regulations (`cfr26_*`, `cfr31_*`); note
  `cfr31_1010_306` still prints the old June 30 FBAR date (use `irs_fbar_compare`).
- Rev. Procs, Notices, news releases (`rp_*`, `notice_*`, `irs_ir_*`).
- Final IRS publications for 2026 (`p505`, `p6079`) and irs.gov pages (`irs_*`).
- The PSI bulletin (`psi_see_cib_12238`) for exam facts and outline scope only.

**Tier 2 — rules only, never a number:** prior-year (2025) publications and
forms; 2026 drafts.

**Tier 3 — fact-check only, never cited:** VITA/TCE training material (Pub 4491,
Link & Learn), IRS sample SEE questions (style only, **never reproduced**).

**Never** cleared, cited or named as a source: prep vendors and competitors,
paid tax services (CCH, Checkpoint/RIA, Tax Notes, Bloomberg Tax), tax blogs
and personal-finance sites, Wikipedia, Quizlet, Study.com, Chegg.

- Cache before citing: `python3 tools/fetch_refcache.py tools/refcache` (honest
  User-Agent; owned by the sources task). A writer who needs a new source saves
  the page text (line 1 `<URL>\tfetched <date>`) and lists it in
  `tools/refcache/_pending/<NN-file>.json`. **Never bypass a bot check, 403,
  503 or redirect loop** (no other user agents, no browsers, no mirrors of the
  same page). uscode.house.gov returned 404 for section views on 2026-11-17;
  the LII mirror is the cached IRC.
- Tag form: `[VERIFY: <refcache stem> (<paragraph>)]` on the same line as the
  claim (teaching sentence or key line), never in a stem or distractor, e.g.
  `[VERIFY: rp_2025_32 (§4.05(1))]`, `[VERIFY: usc26_24 ((b)(1))]`.

### 4c. Calculations

Most Part 2 numeric items are computations (partner and shareholder basis, E&P and
distributions, depreciation and section 179, QBI, NOLs, DNI, recapture, employment taxes, penalties). Every computed answer:
- uses only numbers given in the stem plus 2026 values the chapter taught;
- is computed in full and the arithmetic is printed in the rationale in the
  forms `qa/calc_check.py` and `qa/answer_check.py` parse (ITEM-FORMAT §1d):
  `A x B = C`, `A / B = C`, `A - B = C`, `A + B = C`, **no `$` inside the
  arithmetic** (write `2 x 2,200 = 4,400`, then "$4,400" in words after it);
- states a round-up as `A / B = C -> rounds up to D` (calc_check verifies D =
  ceiling), e.g. "each $1,000 or fraction thereof"; any other rounding is
  written as its own exact step;
- has at least one stated computation that lands exactly on the keyed
  option's number (answer_check), and every stated computation is true.
A stated number equals the true value rounded to the decimals written.

## 5. Brand / secondary-domain list

Mirrors `qa/source_domain_check.py` BRAND_RE; add to both together:
Wikipedia, Quizlet, Study.com, Chegg, Investopedia, NerdWallet, Kiplinger,
Bankrate, TurboTax, H&R Block, TaxAct, The Tax Adviser, forbes.com; CCH,
Checkpoint RIA/Edge, Tax Notes, Bloomberg Tax; HOCK, PassKey, Gleim, Fast
Forward Academy, Surgent, Lambers, Becker, NATP; Mometrix, Kaplan, Newstone,
Test Prep Books, TPB Publishing, Apex Test Prep, Practice Test Geeks, Union
Test Prep, Smart Edition, Ascencia, For Dummies; and the misuses
"IRS-/Treasury-/PSI-approved/endorsed/authorized/certified", "approved/
endorsed/authorized/sponsored by the IRS/Treasury", "official (IRS/SEE/EA)
study/guide/prep/practice/review/book/questions", "officially approved",
"actual/real/recalled/leaked/live exam questions", "guarantee", "IRS/Treasury
seal/emblem/logo/eagle", and the obsolete scale "40-130" / "passing score of 105".

## 6. Disclaimer and listing rules

- Disclaimer (mandated, verbatim): "This book is an independent study aid. It is not affiliated with, prepared by, sponsored by, or endorsed by the Internal Revenue Service, the U.S. Department of the Treasury, PSI Services LLC, or Prometric. "Enrolled Agent" and "Special Enrollment Examination (SEE)" are used only to identify the examination. The book contains no actual examination questions; all practice questions are original. Tax law is stated as of December 31, 2026 (tax year 2026); exam policies, fees and testing windows change, so confirm them in the current PSI Candidate Information Bulletin and at irs.gov before scheduling. This book is not tax or legal advice."
- Copied verbatim from EXAM-FACTS.md section 10 (2026-11-17), including its
  bracketed drafting note "[edition year]" — PLAN §7 item 3 asks the user to
  confirm the printed form before Ch1 and the front matter are written.
- Print it **verbatim** on the copyright page, in Ch1, on the back cover and in
  the listing description. `qa/source_overlap.py` exempts exactly that text and
  `qa/listing_consistency.py` checks it is present; both read it from this
  bullet. Change it here only.
- Allowed listing claim: "follows the Part 2 content outline in the PSI
  Candidate Information Bulletin".
- **Banned in the listing** (`qa/listing_consistency.py` BANNED): official,
  IRS-/Treasury-approved, authorized, endorsed (outside the disclaimer),
  real/actual/recalled exam questions, guarantee, pass rate, pass on your first
  try, #1, best, ultimate, proven, approved, aligned, bestseller, top-rated,
  seal, emblem, Prometric, 40-130, 105, "passing score", "500 to pass", any
  passing percentage (the 200-800 / 500 scale is fine INSIDE the book).
- **Banned in the PDF** (PDF_CLAIMS): IRS-approved study material,
  actual/real/recalled exam questions, official guide/practice, guarantee,
  pass rate, the old 40-130 scale or "passing score of 105".

## 7. Figures

Original code-drawn SVG line art in `figures/src/` only (6 planned, F1-F6,
PLAN.md §5; drawn by `figures/build_svgs.py`); B&W; labels ≥ 7 pt at placed
width (6.5 in, `figures/design-widths.json`); numbered F1-F6 by first
reference; placement lines and the credit line `*Figure: original illustration
by the author.*` exactly as in `figures/SOURCES.md`. No stock, CC-licensed, AI
or vendor images; no form facsimiles (name a form line in words); nothing
traced from IRS publication art or PSI material. Dollar values only from FINAL
KEY-FACTS-2026 rows. Every SVG validates as XML.

## 8. Fictional name registry

Fictional names only. Prefer roles ("your client", "a single filer", "the
executor", "a self-employed plumber"). Register every new person, business or
estate here **before** using it. No name is reused across the three practice
exams; chapter names may not appear in any exam. Reserved for ITEM-FORMAT's
example only: **Rosalind and Everett Marchbanks**. No real taxpayer,
preparer, business or celebrity; no real case names as scenarios (a real case
may be cited by name only where a cached primary source cites it).

| Name | Kind | Used in |
|---|---|---|
| (none yet) | | |

## 9. Technical currency (print exactly this, dated or hedged)

- **Inflation-adjusted figures:** Rev. Proc. 2025-32 (§4.xx) and Rev. Proc.
  2025-19 (HSA), IR-2025-111 (retirement), Notice 2025-67 (saver's credit),
  Notice 2026-10 (mileage) — "for tax year 2026".
- **Statutory (not indexed) figures:** read in the amended Code (NIIT and
  Additional Medicare thresholds, AOTC/LLC phase-outs, Social Security base
  amounts, §121, CTC phase-out thresholds and $50 step, senior/tips/overtime/
  car-loan caps and phase-outs, SALT cap and $505,000 phase-down threshold).
- **OBBBA effective years:** from the amended section or `pl119_21`; say
  "for 2025 through 2028" etc. in print.
- **Energy credits:** taught as terminated (§25C/§25D after 2025, §30D for
  vehicles acquired after Sep 30 2025); carryforward mechanics = GAP.
- **ACA/PTC:** the repayment cap is removed from 2026 (FINAL); whether the
  enhanced credit continues is UNVERIFIED — teach reconciliation mechanics and
  print no 2026 applicable-percentage table.
- **FBAR due date:** April 15 with an automatic extension to October 15
  (`irs_fbar_compare`); never the June 30 date in the cached CFR text.
- **Exam facts:** PSI bulletin revised Oct 9 2026 (2026-27 window); re-read
  the 2027-28 bulletin at the publish gate.

## 10. Items (summary — ITEM-FORMAT.md is the contract)

- 4 options (A-D), one best answer; rationale "Correct: … Why not the others:
  A …; B …; D …" naming a concrete error per distractor.
- **All three real formats** in every chapter and every exam lane: direct
  question, incomplete sentence (stem ends without "?", options complete it),
  and "all of the following **EXCEPT**" (bolded caps). A negative stem only
  with a bolded **EXCEPT** or **NOT**. Target per file: ≈ 60% direct, ≈ 25%
  incomplete sentence, ≈ 15% EXCEPT/NOT.
- No "all of the above" / "none of the above"; no trick negatives.
- Key letters ≈ 25% each per file; max run 2; no repeated 4-window; keyed option
  is the longest in ≤ 35% of items (and ≥ 12% book-wide, no inverse tell); no
  lone hedged / two-clause / "generally" key.
- Prefer client-scenario and computation stems; each exam ≥ 50%
  application/analysis.
- **NO SIBLING REUSE:** no item, stem, rationale or teaching sentence is copied or closely
  paraphrased from Part 1 (EA1-2026, same pen name); run_all.sh gates this against
  ../Book-01-Part1-Individuals/manuscript-publish.
- **NO TEXT REUSE** with any source (cross_dupe 0, source_overlap 0,
  shared_runs 7 read by hand); IRS sample questions are never reproduced or
  closely paraphrased.
- **Allocation** (`qa/domain_mix.py` is the authority):

| File | Domain | Items |
|---|---|---|
| 02 Business entities, classification, EINs, tax years, information reporting | d1 | 40 |
| 03 Partnerships | d1 | 50 |
| 04 C corporations | d1 | 50 |
| 05 S corporations | d1 | 36 |
| 06 Business income, cost of goods sold, accounting methods | d2 | 38 |
| 07 Business expenses, compensation, employment taxes | d2 | 46 |
| 08 Depreciation, section 179, amortization, capitalization | d2 | 42 |
| 09 Business assets: basis, sales, exchanges, casualties | d2 | 30 |
| 10 QBI, NOLs, business credits, book-tax reconciliation | d2 | 34 |
| 11 Advising the business taxpayer | d2 | 28 |
| 12 Trusts, estates, exempt organizations | d3 | 52 |
| 13 Retirement plans, farmers, rental property | d3 | 54 |
| **Chapters** | | **500** |
| 14 Practice Exam 1 (Q1-35 d1, Q36-79 d2, Q80-100 d3) | all | 100 |
| 15 Practice Exam 2 | all | 100 |
| 16 Practice Exam 3 | all | 100 |
| **Book** | | **800** |

- **Outline codes:** `OUTLINE: 2.5` (29 codes: 1.1-1.11, 2.1-2.12, 3.1-3.6; `qa/outline_coverage.py` OUTLINE_TOPICS, PLAN.md
  §3); every teaching heading carries its code(s) and an anchor `{#chNN-name}`.

## 11. Real-name grep list (reviewer grep; 0 hits as examples)

No real person, preparer, firm, employer, brokerage, bank, crypto exchange,
software product or celebrity as an example. Generic names are fine ("a
brokerage account", "a payroll service", "tax software"). Agencies, statutes,
forms and courts are allowed.

```
grep -nEi "\b(turbotax|h&r block|taxact|intuit|jackson hewitt|liberty tax|fidelity|vanguard|schwab|robinhood|coinbase|binance|paypal|venmo|uber|lyft|doordash|amazon|walmart|gleim|hock|passkey|becker|surgent)\b" manuscript/*.md
```

## 12. Process

- No agent `git add` / `git commit` (the user commits).
- One writer per file; fix rounds queued.
- **Shared-run limits:** `source_overlap.py` 0 runs of 12+ words vs the
  refcache; `shared_runs.py 7` read by hand, target 0 apart from stock stems,
  form names and defined terms ("qualifying surviving spouse", "modified
  adjusted gross income"); never paraphrase a source sentence-by-sentence.
- Reports never print key letters or key sequences.
- Every chapter and exam gets a blind solve of a keyless copy (`tools/blind.py`).
- Build traps (memory): `generate_book.py` defaults to `manuscript/` — publish
  builds use `MANUSCRIPT_DIR_OVERRIDE=manuscript-publish` after
  `strip_verify.py --build`; never `--pdf` alone on stale HTML; grep the publish
  PDF for `[VERIFY` (must be 0); run `/build_toc.py` and `/fix_docx_toc.py`;
  render covers and look.
- **Blocked pages:** if a site shows a bot check or returns 403/503 or loops,
  do not try alternate routes (APIs, other user agents, browsers, mirrors). Use
  a cached file or another tier-1 page that loads normally, or hedge/cut the
  claim and record it in the ledger.
- KDP: the user confirms every irreversible step; click nothing on a pricing
  page before the user's explicit Publish OK.
