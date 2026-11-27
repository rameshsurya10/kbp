# PLAN — Enrolled Agent (EA) Exam Part 2 Study Guide: Businesses (EA2-2026, Book 2)

Scaffolded 2026-11-24. Pen name **Claire Ashby** (same as Part 1, EA1-2026, which went
live 2026-11-18; the shared pen name turns on the cross-book gates in `qa/run_all.sh`).
B&W interior, 8.5 x 11, US market, US spelling. Exam facts: EXAM-FACTS.md (Gate 0 PASS
with conditions; it is the authority). Pipeline cloned from Book-01-Part1-Individuals
(same item contract, QA gates, exam merge/sequence tools, build, TOC, listing gate,
edit_cover_wrap.py). Tax-year 2026 business numbers:
`tools/refcache/KEY-FACTS-2026-BUSINESS.md`.

**User decisions (2026-11-24):** Claire Ashby; 800 items; paperback $39.99, Kindle
$12.99; tax year 2026 law; **no SME** (primary sources only; every computed answer
script-checked); cover = the user generates the image from the brief in section 8, then
`edit_cover_wrap.py` fits it to KDP geometry.

**Edition rule.** The book teaches **tax year 2026** law (the presumed 2027-28 testing
window, EXAM-FACTS section 5). Every dollar figure is the 2026 value from a FINAL
source; anything not yet final is a GAP and is never keyed.
**Publish gate:** the IRS/PSI publish the 2027-28 window, its tax-year sentence and the
Part 2 outline (EXAM-FACTS section 5). Part 1 was published before that gate by the
user's explicit choice (2026-11-18); ask the user the same question for Part 2 at the
listing step, do not assume.

## 1. Title, counts, format

| Field | Value |
|---|---|
| Title | Enrolled Agent (EA) Exam Part 2 Study Guide: Businesses |
| Subtitle | 800 Practice Questions, 3 Full-Length 100-Question Practice Exams and Plain-English Review of Tax Year 2026 Business Tax Law |
| Title + subtitle | 55 + 124 = **179 characters** (KDP limit 200; asserted in `generate_book.py`) |
| Author | Claire Ashby (first name "Claire", last name "Ashby") |
| Slug | EA2-2026 |
| Items | **800** = 500 chapter items + 3 x 100-item practice exams |
| Exams | 3 x 100 items, the real exam's 85 scored weights (30/37/18) scaled to 100: **d1 35 / d2 44 / d3 21** (35.3 / 43.5 / 21.2; d2, the largest area, takes the rounding), printed in domain order with "Section N" dividers (Q1-35, Q36-79, Q80-100). 3.5 hours each. Scores are practice estimates only, never converted to PSI's 200-800 scale |
| Interior | B&W, mirrored margins (Part 1 `kdp_style.css`, unchanged) |
| Page budget | ~360 pp; hard ceiling 450 (`generate_book.PAGE_COUNT_PLACEHOLDER` / `PAGE_CEILING`) |
| Price | **$39.99** paperback (print ≈ 1.00 + 0.017 x 360 = $7.12 → royalty ≈ $16.87); Kindle **$12.99**, KDP Select |

Title rules (EXAM-FACTS section 10, 31 U.S.C. §333): the title leads with
"Enrolled Agent (EA) Exam", never "IRS"; "IRS" and "Special Enrollment Examination
(SEE)" appear only descriptively; no seal, eagle, Treasury-style emblem or IRS-blue
roundel on the cover.

## 2. Item allocation

| Code | Domain (PSI p.17 wording) | Real exam (scored) | Exam items (each) | Chapter items |
|---|---|---|---|---|
| d1 | Business Entities and Considerations | 30 | 35 (Q1-35) | 176 (Ch2 40 + Ch3 50 + Ch4 50 + Ch5 36) |
| d2 | Business Tax Preparation | 37 | 44 (Q36-79) | 218 (Ch6 38 + Ch7 46 + Ch8 42 + Ch9 30 + Ch10 34 + Ch11 28) |
| d3 | Specialized Returns and Taxpayers | 18 | 21 (Q80-100) | 106 (Ch12 52 + Ch13 54) |
| | **Total** | **85** (+15 unscored) | **100** | **500** |

Chapter split = 500 x scored share (30/85 = 176.5, 37/85 = 217.6, 18/85 = 105.9 → 176 /
218 / 106). Book total 800 (`qa/domain_mix.py` BOOK_TOTAL; `strip_verify.py`
EXPECTED_TOTALS). Drafting lanes per exam = one per domain (`drafts/examN-d1.md` ...
`-d3.md`), each numbered in its final range (`domain_mix.SECTION_RANGE`). All three real
item formats (direct question, incomplete sentence, "all of the following **EXCEPT**")
in every chapter and every lane (ITEM-FORMAT §1a).

## 3. Outline codes (book numbering of the PSI Part 2 content outline)

Source: `tools/refcache/psi_see_cib_12238.txt`, bulletin pp.34-38 (EXAM-FACTS section 6).
Codes are the book's grouping of PSI's lines; PSI's wording is never printed.
`qa/outline_coverage.py` OUTLINE_TOPICS is the authority (29 codes).

| Code | Domain | Topic group (PSI lines it groups) |
|---|---|---|
| 1.1 | d1 | Entity types: sole proprietorships, partnerships and QJVs, corporations, S corporations, LLCs, tax-exempt entities and associations |
| 1.2 | d1 | Default classification and elections (check-the-box, Form 8832, Form 2553 overview), EINs, accounting periods (tax year) |
| 1.3 | d1 | Information reporting (W-2, W-4, 1099 series) and hobby vs business with its loss limits |
| 1.4 | d1 | Partnership income, expenses, distributions and flow-through (SE income of partners); family partnerships |
| 1.5 | d1 | Partner–partnership dealings (guaranteed payments, property exchanges), contributions of property or services, partner's outside basis |
| 1.6 | d1 | Formation (agreement, general vs limited partners, capital), disposition of an interest, dissolution (sale, death of a partner) |
| 1.7 | d1 | Partnership filing, due dates, penalties, audit notices, partnership COD, the centralized audit regime and opt-out |
| 1.8 | d1 | C corporation filing, due dates, penalties, estimated tax, accumulated earnings tax, corporate minimum tax credit |
| 1.9 | d1 | Earnings and profits, dividends and distributions, dividends-received and charitable deductions, liquidations and redemptions |
| 1.10 | d1 | Forming a corporation: §351, services for stock, boot, liabilities (§357); controlled groups; closely held corporations |
| 1.11 | d1 | S corporations: eligibility, election, separately stated items, distributions (AAA), shareholder stock and loan basis, revocation, termination, reinstatement, debt discharge |
| 2.1 | d2 | Gross receipts, COGS (inventory, UNICAP §263A), net income or loss and at-risk (§465), cancellation of business debt |
| 2.2 | d2 | Officer and employee compensation, fringe benefits, family employees, statutory employees, reasonable compensation |
| 2.3 | d2 | Rent incl. self-rentals, travel, meals, gifts, vehicles, interest (§163(j)), insurance, taxes, bad debts, home office |
| 2.4 | d2 | Employment taxes (FICA, FUTA, deposits basics) |
| 2.5 | d2 | Depreciation (MACRS), bonus (§168(k)), §179, amortization (§§195, 248), depletion, correcting errors, recapture, §280F, capitalization and repair regulations |
| 2.6 | d2 | QBI deduction (SSTB, W-2 wage/UBIA limits, phase-in, the 2026 thresholds) |
| 2.7 | d2 | General business credits (disabled access, research, small employer health insurance, FTC overview) and the NOL deduction |
| 2.8 | d2 | Business assets: basis, dispositions (§1231), like-kind exchanges (§1031), converted property, casualties, thefts and condemnations (§1033) |
| 2.9 | d2 | Financial records: activity codes, year-to-year comparison, income statement, balance sheet, accounting methods and changes (§§446, 448, 481; Form 3115) |
| 2.10 | d2 | Pass-through reporting (K-1, separately stated, nondeductible), book-tax reconciliation (M-1, M-2, M-3), related parties (§267), owner loans |
| 2.11 | d2 | Advising: filing and reporting obligations (extensions and penalties, international information returns, 1099 series, Form 8300), payment and deposit obligations |
| 2.12 | d2 | Advising: recordkeeping and accountable plans, entity selection, commingling, method advice, property transfers, business life cycle, SSTB owners, worker classification, timing and depreciation planning, ACA employer rules |
| 3.1 | d3 | Trust types (simple, complex, grantor, foreign), DNI and fiduciary accounting income, exclusions and deductions, fraudulent trusts |
| 3.2 | d3 | Trust and estate income allocation (corpus vs income), K-1 items, filing requirements, tax years, penalties |
| 3.3 | d3 | Exempt organizations: §501(c) qualification, Forms 1023/1024, Form 990 series, UBTI |
| 3.4 | d3 | Retirement plans: contributions and limits, reporting, SEP and SIMPLE, prohibited transactions, qualified vs nonqualified, nondiscrimination |
| 3.5 | d3 | Farmers: farm income, farm depreciation, disaster provisions, Form 4835, Schedule J, Schedule SE, estimated tax |
| 3.6 | d3 | Rental property: real estate professionals, commercial vs residential, mixed-use and vacation homes, passive limits ($25,000 allowance), rental income and expenses |

**Overlap with Part 1 by design:** QBI, recapture, like-kind exchanges, rental passive
losses and SE tax also sit in Part 1's outline. Part 2 teaches them from the business
return's side, with new scenarios and new wording; the cross-book gates
(`run_all.sh`: cross_dupe --also, source_overlap --ref against
`../Book-01-Part1-Individuals/manuscript-publish`) must stay at 0.

Every teaching heading carries its code(s) and an anchor `{#chNN-name}`:
`## The section 179 deduction and its 2026 limits (2.5) {#ch08-section-179}`.

## 4. Chapter plan (12 teaching chapters + 3 exams + front/back matter)

| File | Ch | Title | Domain | Items | Outline codes (items per code, guide) | Figures |
|---|---|---|---|---|---|---|
| 00-front-matter.md | — | Title, copyright + disclaimer, how to use, study plans, sources and method | — | 0 | — | — |
| 01-exam-decoded.md | 1 | The EA Exam Part 2 Decoded (EXAM-FACTS only) | — | 0 | — | — |
| 02-entities-classification-reporting.md | 2 | Business Entities, Classification, EINs, Tax Years and Information Reporting | d1 | 40 | 1.1 14, 1.2 14, 1.3 12 | F1 |
| 03-partnerships.md | 3 | Partnerships | d1 | 50 | 1.4 14, 1.5 16, 1.6 10, 1.7 10 | F2 |
| 04-c-corporations.md | 4 | C Corporations | d1 | 50 | 1.8 14, 1.9 20, 1.10 16 | — |
| 05-s-corporations.md | 5 | S Corporations | d1 | 36 | 1.11 36 | F3 |
| 06-business-income-accounting-methods.md | 6 | Business Income, Cost of Goods Sold and Accounting Methods | d2 | 38 | 2.1 22, 2.9 16 | — |
| 07-business-expenses-compensation.md | 7 | Business Expenses, Compensation and Employment Taxes | d2 | 46 | 2.2 16, 2.3 20, 2.4 10 | — |
| 08-depreciation-capitalization.md | 8 | Depreciation, Section 179, Amortization and Capitalization | d2 | 42 | 2.5 42 | F4 |
| 09-business-assets-dispositions.md | 9 | Business Assets: Basis, Sales, Exchanges and Casualties | d2 | 30 | 2.8 30 | — |
| 10-qbi-nol-credits-financial-records.md | 10 | QBI, NOLs, Business Credits and Book-Tax Reconciliation | d2 | 34 | 2.6 12, 2.7 10, 2.10 12 | — |
| 11-advising-business-taxpayer.md | 11 | Advising the Business Taxpayer | d2 | 28 | 2.11 14, 2.12 14 | — |
| 12-trusts-estates-exempt-orgs.md | 12 | Trusts, Estates and Exempt Organizations | d3 | 52 | 3.1 18, 3.2 14, 3.3 20 | F5 |
| 13-retirement-plans-farmers-rentals.md | 13 | Retirement Plans, Farmers and Rental Property | d3 | 54 | 3.4 20, 3.5 14, 3.6 20 | F6 |
| 14-practice-exam-1.md | — | Practice Exam 1 (100 Q: 35/44/21) | all | 100 | — | — |
| 15-practice-exam-2.md | — | Practice Exam 2 | all | 100 | — | — |
| 16-practice-exam-3.md | — | Practice Exam 3 | all | 100 | — | — |
| 99-back-matter.md | — | Scoring worksheets, Key 2026 Business Numbers, abbreviations, glossary, sources, figure credits | — | 0 | — | — |

Totals: d1 176, d2 218, d3 106 = 500 chapter; 800 overall. The per-code split is a
writer guide (domain_mix gates only the per-file domain count); no code may be left with
zero items. The 18 manuscript files exist as stubs (heading + drafting-notes comment).

## 5. Figures (original SVG, code-drawn; planned, not drawn)

Numbered by first reference (`qa/fig_order_check.py`). Design width 6.5 in. No form
facsimiles; dollar values only from FINAL KEY-FACTS-2026-BUSINESS rows. `figures/` is
empty at the scaffold: the figure step re-creates `build_svgs.py` and
`design-widths.json` from the Part 1 tooling.

| Print | File | Ch | Shows |
|---|---|---|---|
| F1 | f01-entity-classification.svg | 2 | Eligible entity → default classification by owner count and liability → elections (8832, 2553) |
| F2 | f02-partner-outside-basis.svg | 3 | Partner outside basis: contributions + income + liability share − distributions − losses (ordering) |
| F3 | f03-s-corp-shareholder-basis.svg | 5 | S corporation stock basis and loan basis adjustment order; losses beyond basis carried forward |
| F4 | f04-cost-recovery-order.svg | 8 | §179 → bonus (§168(k)) → MACRS on the remainder, with the business-income limit on §179 |
| F5 | f05-dni-flow.svg | 12 | Trust accounting income vs DNI; the distribution deduction and K-1 inclusion |
| F6 | f06-rental-passive-loss.svg | 13 | Rental loss path: personal use test → material/active participation → $25,000 allowance and phase-out → REP exception |

## 6. Build sequence (tasks)

1. **Scaffold** (done 2026-11-24): Part 1 tooling cloned and re-keyed to 3 domains / 29
   codes; cross-book gates against Part 1; pytest + run_all on the stub manuscript
   (PROGRESS.md).
2. **Sources** (done 2026-11-24): `tools/refcache/` Part 2 business corpus
   (`tools/fetch_refcache.py`; `index.json`), `KEY-FACTS-2026-BUSINESS.md` with GAPs.
3. **Seed `sme/00-high-risk.md`** from KEY-FACTS-2026-BUSINESS (every 2026 limit,
   threshold, rate, effective date; the P.L. 119-21 business changes; exam facts).
4. **Ch2-Ch13 in parallel** (one writer per file, WRITER-BRIEF.md) with
   `sme/NN-file.md` ledgers cleared from cached primary sources (no SME); blind solve per
   chapter; cross-book gates against Part 1 at 0.
5. **Figures F1-F6**, then placement.
6. **Ch1 + front + back matter** (Key 2026 Business Numbers from FINAL rows only; the
   CONVENTIONS §6 disclaimer verbatim).
7. **Exams:** `exam-briefs/lanes.md` anchor split once chapters are approved, 9 parallel
   lanes (3 exams x 3 domains), `tools/merge_exam.py`, `tools/fix_exam_sequence.py`,
   cross-exam overlap scan, blind solves.
8. **Jan-Feb 2027 refresh:** re-fetch the 2026 forms, instructions and publications when
   final (1065, 1120, 1120-S, 1041, 4562, Pubs 15/334/946...); close DRAFT rows;
   business legislation sweep (EXAM-FACTS section 12).
9. **Final QA + build:** `run_all.sh`, pytest, `domain_mix --strict`,
   `exam_sections --strict`, `strip_verify.py --build`, TOC, DOCX TOC fix, US-spelling
   grep of the PDF; set PAGE_COUNT in generate_book.py and edit_cover_wrap.py.
10. **Cover** (section 8): brief → user generates the image → `edit_cover_wrap.py`
    (re-measure panels, OCR-check back + spine, replace every TODO-COVER constant) →
    show the finished wrap at full size and 150 px → explicit OK.
11. **Listing** (`KDP-LISTING.md`, `qa/listing_consistency.py --final`) → ask the user
    about the publish gate → KDP upload with the user's OK at each step.

## 7. Open decisions (user)

1. **Publish timing:** now (as Part 1) or after the 2027-28 bulletin (EXAM-FACTS
   section 5)? Asked at step 11.
2. **Series cross-sell:** add a one-paragraph "Part 1 and Part 3 of this series" note in
   the front matter and the description? (Part 3 not built.)
3. **"EA Complete" later:** Parts 1-3 combined (the CWI Complete pattern). Out of scope
   here; noted for the roadmap.

## 8. Cover brief (for the user's image tool; same template as Part 1)

Ask the user to generate it with the Part 1 cover attached as the style reference, so the
series matches. Required wording (all of it is also in `edit_cover_wrap.py` as
TODO-COVER constants; update those to match what the image actually prints):

- **Front:** UPDATED FOR TAX YEAR 2026 · ENROLLED AGENT (EA) · EXAM PART 2 · STUDY GUIDE ·
  BUSINESSES · 3 Full-Length Practice Exams / All 3 Content Areas / Tax Year 2026 Law in
  Plain English · circle badge "800 PRACTICE QUESTIONS" · CLAIRE ASHBY
- **Spine:** ENROLLED AGENT EXAM PART 2 · BUSINESSES — CLAIRE ASHBY
- **Back:** SPECIAL ENROLLMENT EXAMINATION · PART 2 / LEARN THE RULES. THEN TEST
  YOURSELF. / body, "INSIDE THIS BOOK" checklist and audience line as in
  `edit_cover_wrap.py` / the CONVENTIONS §6 disclaimer verbatim, small print at the foot.
- **Rules:** a different accent colour or photo from Part 1 is fine, but the same layout;
  no IRS seal, eagle or emblem; nothing in the bottom-right 2.0 x 1.2 in of the back
  (KDP barcode); keep text well inside the edges. The image is fitted by code, so the
  user's tool may export any size; the larger the better (Part 1's 1536 x 1024 printed at
  about 91 DPI of real detail).
- The spine width depends on the final page count; `edit_cover_wrap.py` crops the
  spine to it, so the image's spine text must sit centred with room on both sides.
