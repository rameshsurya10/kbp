# CONVENTIONS — Enrolled Agent (EA) Exam Part 3 Study Guide: Representation, Practices and Procedures (EA3-2026)

Written 2026-11-25 at the scaffold, ported from EA2-2026 (Part 2) CONVENTIONS.md
(itself from EA1-2026, EPA608 Book 1, CRCST, CCMA and SIE). This is a **real,
tracked file in the book folder** (never a symlink).

Precedence: **parser > ITEM-FORMAT.md > this file > PLAN.md.** Exam facts come
only from EXAM-FACTS.md; law, procedure and penalty numbers only from the cached
sources in `tools/refcache/` (summarized in
`tools/refcache/KEY-FACTS-2026-PROCEDURE.md`).

## 1. Voice, spelling, layout

- **Author:** Claire Ashby (same pen name as Part 1, EA1-2026, and Part 2,
  EA2-2026; series voice). Plain English for EA candidates (return preparers,
  bookkeepers, Part 1 and Part 2 passers, career changers): short sentences,
  second person, concrete representation scenarios ("Your client brings you a
  CP2000 notice dated ...", "You hold a Form 2848 for 2023 and 2024 ...").
  Honest about limits ("check the current instructions", "confirm in the
  current PSI bulletin"). No hype, no exclamation marks. Never imply the author
  is an enrolled agent, attorney or CPA.
- **US spelling only:** license, practice (noun and verb), analyze, organize,
  program, center, labor, favor, judgment, installment, enrollment, canceled,
  traveled, defense, offense. Grep the built PDF for
  `licence|colour|centre|catalogue|favour|labour|judgement|instalment|enrolment|cancelled|travelled|defence|offence|-ise\b|-isation\b|-yse\b`.
- **Numbers:** dollars with `$` and thousands commas; percentages as `25%` in
  tables and `25 percent` in running text (one choice per chapter). Print values
  **exactly as the cited source states them**. Dates in full ("April 15, 2027").
- **Citations in prose:** "section 6694(b)" or "IRC §6694(b)" (one choice per
  chapter); Circular 230 as "Circular 230 §10.34" (31 CFR 10.34); IRM as
  "IRM 5.14.1"; never a pinpoint not re-read in the cached text.
- **Form and notice names** as the IRS writes them: Form 2848, Form 8821, Form
  656, Form 433-A, Form 433-F, Form 9465, Form 12153, Form 9423, Form 843, Form
  1040-X, Form 911, Form 14039, Form 8879, Form 8453, Form 8948, Form 8867;
  "a CP2000 notice", "Letter 1058", "a 30-day letter", "a notice of deficiency
  (90-day letter)". A notice or letter number is printed only when a cached
  source names it.
- **B&W interior:** no meaning carried by color.
- **Never start a paragraph with `**1. `** (FLASH_RE). Steps are `1. ` lists or
  `**Step 1:**`.

## 2. Exam facts (copy from EXAM-FACTS.md only)

Special Enrollment Examination (SEE), three parts; **Part 3 Representation,
Practices and Procedures = 100 multiple-choice questions, 85 scored + 15
unscored** (not identified), four options, one best answer, three formats
(direct question, incomplete sentence, "all of the following EXCEPT"), **3.5
hours** (4-hour appointment), two optional 10-minute breaks that lock completed
sections, closed book, on-screen calculator only. **Administered by PSI Services
LLC since March 1, 2026.** **Scaled score 200-800; 500 passes**; a passing
report shows no score. **$317 per part**. Up to 4 attempts per part per window;
3-year carryover; Form 23 within 1 year ($140). Domain weights (scored): 26 / 25
/ 20 / 14 (Practices and Procedures / Representation before the IRS / Specific
Areas of Representation / Filing Process). Teach PSI's "single best answer" rule
explicitly (EXAM-FACTS section 3).

**Never state:** the old Prometric scale (40-130, pass 105) or Prometric as
the current vendor; any raw passing percentage or "you need N right to pass"
(PSI publishes none); the 2027-28 window dates or its tax-year sentence as
fact before the IRS/PSI publish them (until then: "the IRS's annual pattern
suggests ...; confirm in the current PSI bulletin", EXAM-FACTS section 5); pass
rates as IRS statistics; that this book's questions are or resemble real exam
questions; that international testing is available.

## 3. Claims and policy (EXAM-FACTS section 10; 31 U.S.C. §333)

- **Never** "official", "IRS-approved", "authorized", "endorsed" (outside the
  disclaimer), "certified" study material, "sanctioned", or any wording that
  could suggest IRS, Treasury, OPR or PSI approval of the book. A disclaimer
  does **not** cure a false impression (§333(b)).
- **Never** "actual", "real", "recalled", "leaked" or "live" exam questions;
  never solicit them. Candidates sign an NDA (PSI bulletin pp.11, 19).
- **Never** "guarantee" (pass, results, refund of score).
- **No** IRS logo, eagle or seal, Treasury-style emblem, or government-look
  trade dress (IRS blue plus a seal-like roundel), in the book, figures or cover.
- **Allowed as exam identifiers:** "Enrolled Agent", "EA", "Special Enrollment
  Examination (SEE)", "IRS" (descriptively), "PSI" (as the exam administrator
  only), "Prometric" (historically only).
- **Part 3 subject-matter wording (the gate `qa/source_domain_check.py` flags
  the claim forms even when they describe IRS programs):** write "a qualified
  continuing education provider" (Circular 230 §10.9), never "IRS-approved CE
  provider"; "accepted into IRS e-file" or "an Authorized IRS e-file Provider"
  (the program's own name, capitalized, IRS after "Authorized"), never "IRS-
  authorized" or "authorized by the IRS"; "the representative named on Form
  2848" or "an authorized representative" (Circular 230 wording) is fine, but
  never "approved/authorized/endorsed by the IRS" in any sentence.
- The title leads with "Enrolled Agent (EA) Exam", never "IRS".
- **Not tax or legal advice.** Every rule is "what the exam expects for tax
  year 2026" plus "check the current instructions / IRM"; scenarios are exam
  practice, not advice for a reader's own case. Part 3 also never coaches
  evasion, concealment or a frivolous position; fraud, evasion and frivolous
  submissions are taught as what the law penalizes.
- Metadata: no dollar figures in title, subtitle, keywords or cover. No QR
  codes, no online-only content. Every count on the cover/listing equals the
  built book (`qa/listing_consistency.py --final`).

## 4. Sources and the TAX-YEAR rule

### 4a. TAX-YEAR rule (hard)

- **Every dollar figure, rate, threshold, time limit and effective date printed
  in the book is the tax-year 2026 value**, read in one of: the Internal Revenue
  Code as amended (`usc26_*`), 31 CFR Part 10 (`cfr31_10_*`, current text),
  Treasury regulations (`cfr26_*`), Rev. Proc. 2025-32 (`rp_2025_32`) or another
  final Rev. Proc./Notice, a final irs.gov page with its date (`irs_*`), the IRM
  (`irm_*`, for IRS procedure), or a final current form, instruction or
  publication. `tools/refcache/KEY-FACTS-2026-PROCEDURE.md` lists each value
  with its file and paragraph.
- **Indexed penalty amounts** (Rev. Proc. 2025-32) are tied to a filing year,
  not always the tax year: the section states, for example, "returns required to
  be filed in 2027" (= tax year 2026 returns). Print the amount with the
  condition exactly as the Rev. Proc. states it (KEY-FACTS-2026-PROCEDURE
  section 1 gives each row's condition). Never a 2025-filing amount.
- **Moving figures** (quarterly underpayment and overpayment interest rates,
  Collection Financial Standards, user fees, e-file program details) are
  printed with the period or effective date the source gives ("for the quarter
  beginning ..."), and never keyed in an item unless the stem states the rate
  or allowance. Numeric items give the rate in the stem.
- Each such value carries `[VERIFY: <refcache stem> (<section/paragraph>)]`
  on the same line (ITEM-FORMAT §1f). The value is re-read in the cached file,
  never recalled.
- **Never a pre-2026 figure** (no prior-year penalty amount, no prior user fee,
  not even as a labeled wrong-year distractor). An older publication edition
  explains rules that did not change; it never supplies a number.
- **Items on not-yet-final details are banned:** any KEY-FACTS-2026-PROCEDURE
  row marked GAP, and every refcache fetch GAP row, may be taught only as
  "check the current instructions" and is **never keyed**.
- **Proposed regulations are not law.** A proposed Circular 230 or Title 26
  amendment is never taught as the rule; at most "proposed in [month year],
  not final" if a cached Federal Register text says so.
- Name the 2025 law, if needed, as "Public Law 119-21 (the 2025 reconciliation
  act, commonly called the One, Big, Beautiful Bill Act)" at first use.
- **Re-check before upload:** re-fetch the forms, instructions, IRM sections and
  irs.gov pages whose content moves (Jan-Feb 2027 refresh), and run the
  Circular 230 / procedure legislation sweep (EXAM-FACTS section 12).

### 4b. Source tiers

**Exam facts only:** EXAM-FACTS.md rows (PSI bulletin, irs.gov EA pages). They
clear Ch1, the front matter and the exam intros.

**Tier 1 — clears a content tag alone (US government text, final):**
- Internal Revenue Code, Title 26 (`usc26_*`, Cornell LII mirror of the OLRC
  text); other titles (`usc31_330`, `usc5_552`, `usc11_*`).
- 31 CFR Part 10 = Treasury Department Circular No. 230 (`cfr31_10_*`, current
  text via LII). Pub 230 (`pcir230`, Rev. 6-2014) is the IRS's printed edition:
  where it and the current CFR text differ, the CFR text wins.
- Treasury regulations (`cfr26_*`), incl. the Statement of Procedural Rules
  (26 CFR 601.501-601.509, conference and practice requirements).
- Rev. Procs, Notices (`rp_*`, `notice_*`).
- Final IRS publications, forms and instructions (`p*`, `f*`, `i*`) and irs.gov
  pages (`irs_*`) for the rules and amounts they state with their own date.
- **The Internal Revenue Manual (`irm_*`)** clears a claim about IRS procedure
  ("the IRS's procedures provide ...", "under IRM 5.14.1 ..."). It is not law
  and never clears a statement of what the Code or Circular 230 requires.
- The PSI bulletin (`psi_see_cib_12238`) for exam facts and outline scope only.

**Tier 2 — rules only, never a number:** an older publication or form revision;
a draft form.

**Tier 3 — fact-check only, never cited:** VITA/TCE training material, IRS
sample SEE questions (style only, **never reproduced**).

**Never** cleared, cited or named as a source: prep vendors and competitors,
paid tax services (CCH, Checkpoint/RIA, Tax Notes, Bloomberg Tax), tax blogs
and practice-management sites, Wikipedia, Quizlet, Study.com, Chegg.

- Cache before citing: `python3 tools/fetch_refcache.py tools/refcache` (honest
  User-Agent; owned by the sources task). A writer who needs a new source saves
  the page text (line 1 `<URL>\tfetched <date>`) and lists it in
  `tools/refcache/_pending/<NN-file>.json`. **Never bypass a bot check, 403,
  503 or redirect loop** (no other user agents, no browsers, no mirrors of the
  same page).
- Tag form: `[VERIFY: <refcache stem> (<paragraph>)]` on the same line as the
  claim (teaching sentence or key line), never in a stem or distractor, e.g.
  `[VERIFY: cfr31_10_34 ((a)(1)(i))]`, `[VERIFY: usc26_6694 ((b)(1))]`,
  `[VERIFY: irm_5_14_1 (5.14.1.4)]`.

### 4c. Calculations

Part 3 numeric items are fewer than Part 2's but just as exposed: failure-to-file
and failure-to-pay penalties (the monthly rates, the combined-month reduction,
the 25 percent caps, the minimum failure-to-file penalty), accuracy-related and
fraud penalties, preparer penalties (the greater-of tests in section 6694, the
per-return amounts in section 6695), the trust fund recovery penalty, interest
at a stated rate, offer-in-compromise reasonable collection potential, and
statute-of-limitations dates. Every computed answer:
- uses only numbers given in the stem plus 2026 values the chapter taught (an
  interest rate or a Collection Financial Standards allowance is always given in
  the stem);
- is computed in full and the arithmetic is printed in the rationale in the
  forms `qa/calc_check.py` and `qa/answer_check.py` parse (ITEM-FORMAT §1d):
  `A x B = C`, `A / B = C`, `A - B = C`, `A + B = C`, **no `$` inside the
  arithmetic**;
- states a round-up as `A / B = C -> rounds up to D`;
- has at least one stated computation that lands exactly on the keyed option's
  number (answer_check), and every stated computation is true.
- **Dates** (assessment, refund and collection statutes, the 30/90-day and
  CDP windows, the 3-year/2-year lookback) are not parsed by the gates: write
  each date step in words ("three years after April 15, 2027, the due date, is
  April 15, 2030") and record it as a FACT-CHECK row that the controller
  re-computes with a script (`python3 -c "import datetime ..."`) before the
  chapter is approved. Weekend/holiday shifts (section 7503) are stated in the
  stem or avoided.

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
- Copied verbatim from EXAM-FACTS.md section 10 (2026-11-17); the same text is
  printed in Parts 1 and 2 (series boilerplate; the cross-book --ref gate skips
  front matter, Ch1 and back matter for that reason).
- Print it **verbatim** on the copyright page, in Ch1, on the back cover and in
  the listing description. `qa/source_overlap.py` exempts exactly that text and
  `qa/listing_consistency.py` checks it is present; both read it from this
  bullet. Change it here only.
- Allowed listing claim: "follows the Part 3 content outline in the PSI
  Candidate Information Bulletin".
- **Banned in the listing** (`qa/listing_consistency.py` BANNED): official,
  IRS-/Treasury-approved, authorized, endorsed (outside the disclaimer),
  real/actual/recalled exam questions, guarantee, pass rate, pass on your first
  try, #1, best, ultimate, proven, approved, aligned, bestseller, top-rated,
  seal, emblem, Prometric, 40-130, 105, "passing score", "500 to pass", any
  passing percentage (the 200-800 / 500 scale is fine INSIDE the book).
  **Part 3 trap:** "authorized" and "approved" are banned words in the listing,
  so the description says "representative", "power of attorney" and "accepted
  into IRS e-file", never "authorized representative" or "approved provider".
- **Banned in the PDF** (PDF_CLAIMS): IRS-approved study material,
  actual/real/recalled exam questions, official guide/practice, guarantee,
  pass rate, the old 40-130 scale or "passing score of 105".

## 7. Figures

Original code-drawn SVG line art in `figures/src/` only (6 planned, F1-F6,
PLAN.md §5; drawn by `figures/build_svgs.py`, re-created at the figure step); B&W; labels ≥ 7 pt at placed
width (6.5 in, `figures/design-widths.json`); numbered F1-F6 by first
reference; placement lines and the credit line `*Figure: original illustration
by the author.*` exactly as in `figures/SOURCES.md`. No stock, CC-licensed, AI
or vendor images; no form facsimiles (name a form line in words); nothing
traced from IRS publication art or PSI material. Dollar values only from FINAL
KEY-FACTS-2026-PROCEDURE rows. No form facsimile of Form 2848, 8821, 12153
or any notice (CP2000, CP504, Letter 1058): name the form and its parts in words. Every SVG validates as XML.

## 8. Fictional name registry

Fictional names only. Prefer roles ("your client", "the representative", "a
revenue officer", "the responsible officer", "the executor"). Register every new
person, business or estate here **before** using it. No name is reused across
the three practice exams; chapter names may not appear in any exam; **no name
used in Part 1 or Part 2** (grep both siblings' manuscript-publish before
registering). Reserved for ITEM-FORMAT's example only: **Thaddeus Okonkwo-Reyes**.
No real taxpayer, practitioner, preparer, IRS employee, business or celebrity;
no real case names as scenarios.

| Name | Kind | Used in |
|---|---|---|
| (none yet) | | |

## 9. Technical currency (print exactly this, dated or hedged)

- **Circular 230:** the current 31 CFR Part 10 text as cached (fetch date in
  index.json). The covered-opinion rules (old §10.35) were removed in 2014:
  teach §10.37 (written advice) as the rule and mention covered opinions only as
  history if a cached source says so. Re-check the Federal Register for
  amendments at the refresh.
- **Enrolled agent facts:** CE 72 hours per 3-year cycle, 16 per year incl. 2
  ethics (EXAM-FACTS section 4 + cfr31_10_6); renewal cycle by SSN last digit
  (cfr31_10_6); PTIN renewal by Dec 31 (irs_ptin_req); fees only as the
  cached source states them with its date.
- **Indexed penalty amounts:** Rev. Proc. 2025-32 with its filing-year condition
  (section 4a). **Statutory** amounts (not indexed) from the Code as cached.
- **Interest:** the rate formula from section 6621 (federal short-term rate plus
  3 points for individuals); a quarterly rate only with its quarter
  (`irs_interest_rates`).
- **Collection Financial Standards:** amounts only with their effective date
  (`irs_cfs*`); items give the allowance in the stem.
- **Passport certification threshold:** the indexed 2026 amount from Rev. Proc.
  2025-32 if the cached text states it; otherwise GAP.
- **IRS program details** (e-Services, Tax Pro Account, IP PIN availability,
  e-file application steps): from the cached irs.gov page or publication with its
  date; hedge "as of [month year]".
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
- Prefer client-scenario stems ("Your client ...", "A practitioner ...");
  Part 3 is rule-heavy, so each exam is ≥ 50% application (a scenario the rule
  must be applied to), not bare recall of a section number.
- **NO SIBLING REUSE:** no item, stem, rationale or teaching sentence is copied or
  closely paraphrased from Part 1 (EA1-2026) or Part 2 (EA2-2026), both under the
  same pen name; run_all.sh gates this against
  ../Book-01-Part1-Individuals/manuscript-publish AND
  ../Book-02-Part2-Businesses/manuscript-publish.
- **NO TEXT REUSE** with any source (cross_dupe 0, source_overlap 0,
  shared_runs 7 read by hand); Circular 230 and Code text is paraphrased, never
  transcribed (quote at most a defined term); IRS sample questions are never
  reproduced or closely paraphrased.
- **Allocation** (`qa/domain_mix.py` is the authority):

| File | Domain | Items |
|---|---|---|
| 02 Practice before the IRS: who may practice, enrollment, renewal, PTINs | d1 | 36 |
| 03 Practitioner duties under Circular 230 | d1 | 38 |
| 04 Advertising, fees, standards for advice and return positions | d1 | 36 |
| 05 Sanctions, fraud, accuracy penalties, return preparer penalties | d1 | 43 |
| 06 Powers of attorney, tax information authorizations, disclosure | d2 | 50 |
| 07 Building the case: issues, finances, documentation, legal authority | d2 | 50 |
| 08 Statutes of limitations, deadlines, notices, taxpayer rights | d2 | 47 |
| 09 Collection: payment options, liens, levies, collection appeals | d3 | 46 |
| 10 Trust fund recovery penalty, account adjustments, refund claims, abatement | d3 | 36 |
| 11 Audits and appeals | d3 | 36 |
| 12 Return accuracy, recordkeeping, data security | d4 | 30 |
| 13 IRS e-file: providers, EROs, compliance, signatures | d4 | 52 |
| **Chapters** | | **500** |
| 14 Practice Exam 1 (Q1-31 d1, Q32-60 d2, Q61-84 d3, Q85-100 d4) | all | 100 |
| 15 Practice Exam 2 | all | 100 |
| 16 Practice Exam 3 | all | 100 |
| **Book** | | **800** |

- **Outline codes:** `OUTLINE: 2.2` (33 codes: 1.1-1.9, 2.1-2.9, 3.1-3.9,
  4.1-4.6; `qa/outline_coverage.py` OUTLINE_TOPICS, PLAN.md §3); every teaching
  heading carries its code(s) and an anchor `{#chNN-name}`.

## 11. Real-name grep list (reviewer grep; 0 hits as examples)

No real person, preparer, firm, employer, brokerage, bank, crypto exchange,
software product or celebrity as an example. Generic names are fine ("a
brokerage account", "a payroll service", "tax software"). Agencies, statutes,
forms and courts are allowed.

```
grep -nEi "\b(turbotax|h&r block|taxact|intuit|jackson hewitt|liberty tax|fidelity|vanguard|schwab|robinhood|coinbase|binance|paypal|venmo|uber|lyft|doordash|amazon|walmart|gleim|hock|passkey|becker|surgent)\b" manuscript/*.md
```

Part 3 adds: no real practitioner, firm, OPR case name or court case as a
scenario (a court case may be named only where a cached primary source, such
as the IRM or a regulation, cites it), and no real IRS employee name.

## 12. Process

- No agent `git add` / `git commit` (the user commits).
- One writer per file; fix rounds queued.
- **Shared-run limits:** `source_overlap.py` 0 runs of 12+ words vs the
  refcache; `shared_runs.py 7` read by hand, target 0 apart from stock stems,
  form names and defined terms ("power of attorney", "reasonable cause",
  "Office of Professional Responsibility"); never paraphrase a source sentence-by-sentence.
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
