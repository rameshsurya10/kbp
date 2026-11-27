# PLAN — Enrolled Agent (EA) Exam Part 1 Study Guide: Individuals (EA1-2026, Book 1)

Scaffolded 2026-11-17. Pen name **Claire Ashby** (new pen name; no shared-name
books, so no cross-book text gates yet). B&W interior, 8.5 x 11, US market, US
spelling. Exam facts: EXAM-FACTS.md (Gate 0 PASS with conditions; it is the
authority). Pipeline cloned from EPA608/Book-01-EPA-608-Universal (same item
contract, QA gates, exam merge/sequence tools incl. the 2026-11-12
merge_exam "### Answer key" fix, blind solves, build, TOC, cover_wrap + listing
gate). Tax-year 2026 numbers: `tools/refcache/KEY-FACTS-2026.md`.

**Edition rule.** The book teaches **tax year 2026** law (the presumed 2027-28
testing window, EXAM-FACTS section 5). Every dollar figure is the 2026 value
from a FINAL source; anything not yet final is a GAP and is never keyed.
**Publish gate:** the IRS/PSI must publish the 2027-28 window, its tax-year
sentence and the Part 1 outline (EXAM-FACTS section 5); re-map chapters
against the new outline before upload.

## 1. Title, counts, format

| Field | Value |
|---|---|
| Title | Enrolled Agent (EA) Exam Part 1 Study Guide: Individuals |
| Subtitle | 800 Practice Questions, 3 Full-Length 100-Question Practice Exams and Plain-English Review of Tax Year 2026 Individual Tax Law |
| Title + subtitle | 182 characters (KDP limit 200; asserted in `generate_book.py`) |
| Author | Claire Ashby (first name "Claire", last name "Ashby") |
| Slug | EA1-2026 |
| Items | **800** = 500 chapter items + 3 x 100-item practice exams |
| Exams | 3 x 100 items, the real exam's 85 scored weights (14/17/17/15/11/11) scaled to 100: **d1 16 / d2 20 / d3 20 / d4 18 / d5 13 / d6 13**, printed in domain order with "Section N" dividers. 3.5 hours each, as on the real exam (EXAM-FACTS section 3). Scores are practice estimates only, never converted to PSI's 200-800 scale |
| Interior | B&W, mirrored margins (EPA608 `kdp_style.css`, unchanged) |
| Page budget | ~360 pp; hard ceiling 450 (`generate_book.PAGE_COUNT_PLACEHOLDER` / `PAGE_CEILING`) |
| Price (proposal) | **$39.99** paperback (print ≈ 1.00 + 0.017 x 360 = $7.12 → royalty ≈ $16.87) vs $34.99 (≈ $13.87); Kindle $12.99 — user decides at listing (§7) |

Title rules (EXAM-FACTS section 10, 31 U.S.C. §333): the title leads with
"Enrolled Agent (EA) Exam", never "IRS"; "IRS" and "Special Enrollment
Examination (SEE)" appear only descriptively (description, Chapter 1); no
seal, eagle, Treasury-style emblem or IRS-blue roundel on the cover.

## 2. Item allocation

| Code | Domain (PSI p.17 wording) | Real exam (scored) | Exam items (each) | Chapter items |
|---|---|---|---|---|
| d1 | Preliminary Work with Taxpayer Data | 14 | 16 (Q1-16) | 82 (Ch2 44 + Ch3 38) |
| d2 | Income and Assets | 17 | 20 (Q17-36) | 100 (Ch4 36 + Ch5 38 + Ch6 26) |
| d3 | Deductions and Credits | 17 | 20 (Q37-56) | 100 (Ch7 40 + Ch8 16 + Ch9 44) |
| d4 | Taxation | 15 | 18 (Q57-74) | 88 (Ch10 44 + Ch11 44) |
| d5 | Advising the Individual Taxpayer | 11 | 13 (Q75-87) | 65 (Ch12) |
| d6 | Specialized Returns for Individuals | 11 | 13 (Q88-100) | 65 (Ch13) |
| | **Total** | **85** (+15 unscored) | **100** | **500** |

Book total 800 (`qa/domain_mix.py` BOOK_TOTAL; `strip_verify.py` EXPECTED_TOTALS).
Drafting lanes per exam = one per domain (`drafts/examN-d1.md` ... `-d6.md`),
each numbered in its final range (`domain_mix.SECTION_RANGE`). Item formats:
all three real formats (direct question, incomplete sentence, "all of the
following **EXCEPT**") in every chapter and every lane (ITEM-FORMAT §1a).

## 3. Outline codes (book numbering of the PSI Part 1 content outline)

Source: `tools/refcache/psi_see_cib_12238.txt` pp.29-32 (PSI bulletin, revised
Oct 9 2026; EXAM-FACTS section 6). Codes are the book's grouping of PSI's
lines; PSI's wording is never printed. `qa/outline_coverage.py` OUTLINE_TOPICS
is the authority (46 codes); `qa/tests/test_outline_coverage.py` checks every
code against a PSI line in its domain.

| Code | Domain | Topic group (PSI lines it groups) |
|---|---|---|
| 1.1 | d1 | Prior-year returns for comparison and carryovers; taxpayer identity data (DOB, marital status, IP PIN, photo ID) |
| 1.2 | d1 | Residency and citizenship (resident vs nonresident alien, green card and substantial presence, visas, ITIN) |
| 1.3 | d1 | Filing requirements and due dates (incl. who must file for a decedent's final return) |
| 1.4 | d1 | Filing status |
| 1.5 | d1 | Dependency (qualifying child, qualifying relative, tie-breakers) |
| 1.6 | d1 | Sourcing the return: worldwide taxable and non-taxable income, exclusions and adjustments, standard vs itemized, credits, payments and refundable credits |
| 1.7 | d1 | Prior IRS correspondence; other required filings (employment, gift, information returns, FBAR/8938 triggers); disaster areas; injured spouse |
| 1.8 | d1 | Kiddie tax |
| 1.9 | d1 | ACA: household income, household size, premium tax credit reconciliation |
| 2.1 | d2 | Wages and other compensation; constructive receipt |
| 2.2 | d2 | Interest, dividends and fund distributions; constructive dividends |
| 2.3 | d2 | Other income: personal property rental, gambling (W-2G), cancellation of debt, scholarships, barter, hobby, alimony, combat pay, recoveries and state refunds, NOL, illegal income, royalties |
| 2.4 | d2 | Foreign income (treaties, Forms 1116, 2555, 3520, 5471) |
| 2.5 | d2 | Passive income and loss; K-1 items, basis and QBI items; PTPs; Forms 1099-MISC/-NEC/-K |
| 2.6 | d2 | Retirement distributions: IRA basis (8606), traditional vs Roth, plan distributions and rollovers, QCDs, excess contributions, early-distribution tax and exceptions, prohibited transactions, conversions, RMDs, plan loans, inherited accounts, foreign pensions |
| 2.7 | d2 | Social Security and railroad retirement benefits |
| 2.8 | d2 | Basis (purchased, gifted, inherited; stock splits and stock dividends) |
| 2.9 | d2 | Capital gains and losses (netting, holding period, virtual currency, mark-to-market, options/ISO/ESPP, investor vs trader, nonbusiness bad debts) |
| 2.10 | d2 | Dispositions (depreciation recapture, Form 1099-A, §121 home sale, installment sales, like-kind exchanges) |
| 2.11 | d2 | Adjustments to income (SE tax, retirement contributions, HSAs, student loan interest, alimony, military moving, SE health insurance, write-ins) |
| 3.1 | d3 | Standard deduction (aged/blind, dependents) vs itemizing; the new §68 overall limit |
| 3.2 | d3 | Medical and dental (incl. LTC); taxes paid (SALT cap and phase-down) |
| 3.3 | d3 | Interest (mortgage, investment, points, tracing, debt limits), charitable (itemizers and the new non-itemizer deduction), casualty and theft, other itemized, 1040-NR itemized |
| 3.4 | d3 | **Book-added:** Schedule 1-A deductions (qualified tips, qualified overtime, car-loan interest, senior deduction) — P.L. 119-21; the current PSI outline has no line for them (re-check the 2027-28 outline) |
| 3.5 | d3 | QBI deduction (incl. the new $400 minimum) |
| 3.6 | d3 | CTC / ACTC / ODC, child and dependent care credit, adoption credit |
| 3.7 | d3 | EITC (eligibility, preparer due diligence, disallowance) |
| 3.8 | d3 | Education credits (AOTC, LLC) |
| 3.9 | d3 | Foreign tax credit, premium tax credit, other credits (saver's credit, terminated energy credits, HCTC) |
| 4.1 | d4 | Regular tax computation (brackets; qualified dividend and capital gain rates) |
| 4.2 | d4 | AMT and the prior-year minimum tax credit (Form 8801) |
| 4.3 | d4 | NIIT and Additional Medicare Tax |
| 4.4 | d4 | Income in respect of a decedent |
| 4.5 | d4 | SE tax; clergy; military |
| 4.6 | d4 | Household employees; excess Social Security withholding; uncollected Social Security and Medicare tax |
| 4.7 | d4 | Underpayment penalties and interest; other taxes (e.g. first-time homebuyer credit repayment) |
| 5.1 | d5 | Reporting obligations (1099, barter, cash), recordkeeping, penalties of perjury |
| 5.2 | d5 | Property sales advice, timing strategies, capital vs ordinary character, carryovers (NOL, Schedule D, 8801, negative QBI) |
| 5.3 | d5 | Education planning (credits, §529) |
| 5.4 | d5 | Estate planning (gift vs inheritance, trusts, family partnerships, charity, LTC, life insurance) and retirement planning (annuities, IRAs, employer plans, early retirement, RMDs, beneficiaries, QCDs) |
| 5.5 | d5 | Marriage and divorce (settlements, common-law, community property, alimony); MFJ/MFS/HOH trade-offs and joint and several liability; injured and innocent spouse |
| 5.6 | d5 | Estimated tax and penalty avoidance; refund claims and amended returns |
| 6.1 | d6 | Estate tax: gross and taxable estate, unified credit, jointly held property, marital deduction and portability, life insurance and retirement assets |
| 6.2 | d6 | Forms 706 and 1041 filing requirements and due dates |
| 6.3 | d6 | Gift tax: annual exclusion, gift-splitting, unified credit, GST, Form 709 |
| 6.4 | d6 | International information reporting: FBAR, Forms 8938, 8865, 5471, 3520; covered accounts; penalties; FBAR vs 8938 |

Overlaps by design (each item's TEACH anchor sits in its own file): FBAR/8938
*triggers* (1.7, Ch3) vs requirements and penalties (6.4, Ch13); kiddie tax
*who it applies to* (1.8) vs the AMT/rate mechanics (4.1); filing-status
*rules* (1.4) vs *trade-off advice* (5.5); retirement *taxation* (2.6) vs
*planning* (5.4); estimated-tax *penalty* (4.7) vs *planning* (5.6).

Every teaching heading carries its code(s) and an anchor `{#chNN-name}`:
`## The child tax credit and its phase-out (3.6) {#ch09-child-tax-credit}`.

## 4. Chapter plan (12 teaching chapters + 3 exams + front/back matter)

| File | Ch | Title | Domain | Items | Outline codes (items per code, guide) | Figures |
|---|---|---|---|---|---|---|
| 00-front-matter.md | — | Title, copyright + disclaimer, how to use, study plans | — | 0 | — | — |
| 01-exam-decoded.md | 1 | The Enrolled Agent Exam, Part 1, Decoded (EXAM-FACTS only) | — | 0 | — | — |
| 02-taxpayer-data-filing-status.md | 2 | Taxpayer Data, Residency, Filing Requirements and Filing Status | d1 | 44 | 1.1 8, 1.2 10, 1.3 12, 1.4 14 | F1 |
| 03-dependents-other-filings.md | 3 | Dependents, the Shape of the Return and Other Filings | d1 | 38 | 1.5 14, 1.6 8, 1.7 6, 1.8 5, 1.9 5 | F2, F3 |
| 04-income.md | 4 | Wages, Investment Income and Other Income | d2 | 36 | 2.1 6, 2.2 7, 2.3 10, 2.4 5, 2.5 8 | — |
| 05-retirement-income-adjustments.md | 5 | Retirement Income, Social Security and Adjustments to Income | d2 | 38 | 2.6 18, 2.7 6, 2.11 14 | — |
| 06-property-basis-gains.md | 6 | Property: Basis, Capital Gains and Dispositions | d2 | 26 | 2.8 8, 2.9 10, 2.10 8 | F4 |
| 07-standard-itemized-deductions.md | 7 | The Standard Deduction and Itemized Deductions (SALT cap, §68 limit, mortgage, charity) | d3 | 40 | 3.1 10, 3.2 12, 3.3 18 | — |
| 08-schedule-1a-qbi.md | 8 | Schedule 1-A Deductions (tips, overtime, car-loan interest, seniors) and the QBI Deduction | d3 | 16 | 3.4 10, 3.5 6 | — |
| 09-credits.md | 9 | Tax Credits (CTC/ODC, care, adoption, EITC, education, FTC, PTC, other) | d3 | 44 | 3.6 16, 3.7 10, 3.8 9, 3.9 9 | — |
| 10-tax-computation-amt-niit.md | 10 | Computing the Tax: Rates, AMT, NIIT, Additional Medicare Tax and IRD | d4 | 44 | 4.1 12, 4.2 12, 4.3 12, 4.4 8 | F5 |
| 11-se-employment-taxes-penalties.md | 11 | Self-Employment Tax, Clergy, Military, Household Employees and Penalties | d4 | 44 | 4.5 18, 4.6 12, 4.7 14 | — |
| 12-advising.md | 12 | Advising the Individual Taxpayer | d5 | 65 | 5.1 10, 5.2 12, 5.3 10, 5.4 12, 5.5 11, 5.6 10 | — |
| 13-estate-gift-international.md | 13 | Estate, Gift and International Information Returns | d6 | 65 | 6.1 20, 6.2 10, 6.3 20, 6.4 15 | F6 |
| 14-practice-exam-1.md | — | Practice Exam 1 (100 Q: 16/20/20/18/13/13) | all | 100 | — | — |
| 15-practice-exam-2.md | — | Practice Exam 2 | all | 100 | — | — |
| 16-practice-exam-3.md | — | Practice Exam 3 | all | 100 | — | — |
| 99-back-matter.md | — | Scoring worksheets, Key 2026 Numbers, abbreviations, glossary, sources, figure credits | — | 0 | — | — |

Totals: d1 82, d2 100, d3 100, d4 88, d5 65, d6 65 = 500 chapter; 800 overall.
The per-code split is a writer guide (domain_mix gates only the per-file
domain count); no code may be left with zero items.

## 5. Figures (original SVG, code-drawn; planned, not drawn)

Numbered by first reference (`qa/fig_order_check.py`). Rows in
`figures/design-widths.json` at 6.5 in; `figures/build_svgs.py` prints PENDING
for each until drawn. No form facsimiles; dollar values only from FINAL
KEY-FACTS-2026 rows.

| Print | File | Ch | Shows |
|---|---|---|---|
| F1 | f01-filing-status-decision.svg | 2 | Decision path to the filing status |
| F2 | f02-qualifying-child-vs-relative.svg | 3 | Qualifying-child tests beside qualifying-relative tests |
| F3 | f03-income-to-taxable-income.svg | 3 | Gross income → adjustments → AGI → standard/itemized + Schedule 1-A + QBI → taxable income → tax → credits → payments |
| F4 | f04-capital-gain-netting.svg | 6 | Short/long-term netting, cross-netting, the $3,000 loss limit |
| F5 | f05-amt-flow.svg | 10 | Taxable income → adjustments/preferences → AMTI → exemption/phase-out → TMT vs regular tax |
| F6 | f06-estate-tax-computation.svg | 13 | Gross estate → deductions → taxable estate + adjusted taxable gifts → tentative tax → unified credit |

## 6. Build sequence

1. **Scaffold** (done 2026-11-17): EPA608 tooling cloned and re-keyed; pytest
   + run_all pass on the empty manuscript (PROGRESS.md).
2. **Sources** (done 2026-11-17): `tools/refcache/` 119 rows (118 cached, 1
   gap), `GAPS.md`, `KEY-FACTS-2026.md`.
3. **Seed `sme/00-high-risk.md`** from KEY-FACTS-2026 (every 2026 threshold,
   phase-out and effective year; exam facts; the publish gate).
4. **Ch2-Ch13 in parallel** (one writer per file, WRITER-BRIEF.md) with
   `sme/NN-file.md` ledgers; blind solve per chapter.
5. **Figures F1-F6**, then placement.
6. **Ch1 + front + back matter** (Key 2026 Numbers from FINAL KEY-FACTS rows).
7. **Exams:** `exam-briefs/lanes.md` anchor split once chapters are approved,
   18 parallel lanes (3 exams x 6 domains), `tools/merge_exam.py`,
   `tools/fix_exam_sequence.py`, cross-exam overlap scan, blind solves.
8. **Jan-Feb 2027 refresh:** re-fetch the 2026 forms, instructions and
   publications when final; clear every DRAFT-FORM row; re-check GAPS.md;
   legislation sweep (EXAM-FACTS section 5).
9. **Publish gate** (EXAM-FACTS section 5): the 2027-28 window, tax-year
   sentence and outline published → re-map, then final QA + build
   (`run_all.sh`, pytest, `strip_verify.py --build`, TOC, DOCX TOC fix,
   US-spelling grep of the PDF).
10. **Cover** (concepts → user pick → finished wrap → explicit OK; §333 trade
    dress rules) + **listing** + upload with OK at each KDP step.

## 7. Open decisions (orchestrator / user)

1. **Price:** $39.99 proposed (flagship rule from the PSI real-estate book) vs
   $34.99 (HOCK's TY2025 book was seen at $34.97 and $67.89).
2. **SME spot-check:** EXAM-FACTS section 1 condition 4 asks a credentialed EA
   or CPA to check about 10 % of items. Who, and when (before or after the
   Jan-Feb 2027 forms refresh)?
3. **Disclaimer wording:** CONVENTIONS §6 copies EXAM-FACTS §10 verbatim,
   including the bracketed drafting note "[edition year]". Confirm the printed
   text (drop the bracket? keep "December 31, 2026"?) before Ch1/front matter
   are written; gates read the CONVENTIONS bullet, so change it there only.
4. **Schedule 1-A placement:** the book files tips/overtime/car-loan/senior
   deductions under d3 as book-added code 3.4 (the current PSI outline has no
   line for them). Alternative: d2 adjustments (2.11). Re-check against the
   2027-28 outline.
5. **Practice-exam scoring:** the book prints per-domain percentages only and
   says they do not convert to PSI's 200-800 scale. Confirm no "target score"
   is printed (PSI publishes no raw cut score).
6. **Edition branding:** "Tax Year 2026" in the subtitle (current). Add window
   dates ("2027-2028") only after the IRS/PSI publish them.
7. **Temporary provisions:** tips, overtime, car-loan and senior deductions end
   after 2028; the SALT $40,400 cap after 2029. The book teaches them as 2026
   law with their end years stated.
