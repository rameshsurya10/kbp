<!-- drafting-notes
SIE Book 1 back matter (plan Task 20 Step 1, written 2026-10-22). Sections are h1
because the tools key on them: qa/giveaway_check.py reads "# Glossary" and
"# Numbers to Know" into the exam haystack; tools/domain_lookup.py rewrites the
DOMAIN-LOOKUP blocks; tools/build_sources.py rewrites the SOURCES block;
tools/build_figure_credits.py rewrites the FIGURE-CREDITS block. Never hand-edit
the generated blocks. Every figure on the numbers page is copied from the chapter
sentence that already prints it (chapter and tag named in sme/99-back-matter.md),
so this file cannot contradict a chapter. The formula examples use number sets
that appear nowhere in chapters 02-17 or the two practice exams. The glossary
leaves out terms whose definition would restate a practice-exam key (hand
synonym-check, CONVENTIONS section 10 / plan Review Focus 2). No key letters and
no item-to-answer mapping anywhere in this file. About the author: no invented
credentials; flagged for the user's review at Task 24.
-->

# Scoring Your Practice Exams

Score each practice exam by section as soon as you finish it. The scored SIE has four sections with 12, 33, 23 and 7 items [VERIFY: finra_sie_exam_page.txt], and each practice exam in this book uses the same split. The worksheets below list which question numbers belong to which section. They do not show answers; check those against the answer key that follows each exam.

**How to fill in a worksheet**

1. Mark each question right or wrong using the exam's answer key.
2. For each section, count the questions you got right and write the number in the "Number correct" column.
3. Divide that number by the section's item count and multiply by 100 to get the percent. Example: 9 right out of 12 is 9 / 12 = 0.75, or 75%.
4. Add the four section counts for your total, and divide by 75 for your overall percent.

**What to aim for**

This book suggests reaching about 80% correct on both practice exams, in every section, before you book your seat. That target is this book's study advice, not a FINRA standard. FINRA reports a scaled score, as Chapter 1 explains, and these worksheets cannot convert your practice results into one. Treat the percents as a map of where to study next, not as a forecast of your result.

| Section | Items | Correct answers for about 80% |
|---|---|---|
| Capital Markets | 12 | 10 (10 / 12 = 0.83, or 83%) |
| Products and Their Risks | 33 | 27 (27 / 33 = 0.82, or 82%) |
| Trading, Customer Accounts and Prohibited Activities | 23 | 19 (19 / 23 = 0.83, or 83%) |
| Regulatory Framework | 7 | 6 (6 / 7 = 0.86, or 86%) |
| **Whole exam** | **75** | **60 (60 / 75 = 0.8, or 80%)** |

A section below that line tells you where your next study hours go. Reread the chapters that teach it (the table in Chapter 1 lists them), then rework that section's chapter questions before you try the second exam.

### Practice Exam 1 worksheet

<!-- DOMAIN-LOOKUP:18:BEGIN -->

| Section | Items | Item numbers | Number correct | Percent |
|---|---|---|---|---|
| Capital Markets | 12 | 3, 10, 16, 23, 29, 36, 41, 47, 53, 58, 65, 72 | | |
| Products and Their Risks | 33 | 1, 4, 6, 8, 11, 13, 14, 17, 19, 21, 24, 26, 27, 30, 32, 34, 38, 39, 42, 45, 46, 49, 51, 54, 56, 59, 60, 63, 66, 68, 70, 73, 75 | | |
| Trading, Customer Accounts and Prohibited Activities | 23 | 2, 5, 9, 12, 15, 18, 22, 25, 28, 31, 33, 37, 40, 44, 48, 50, 55, 57, 61, 64, 67, 71, 74 | | |
| Regulatory Framework | 7 | 7, 20, 35, 43, 52, 62, 69 | | |
| **Total** | **75** | | | |

<!-- DOMAIN-LOOKUP:18:END -->

### Practice Exam 2 worksheet

<!-- DOMAIN-LOOKUP:19:BEGIN -->

| Section | Items | Item numbers | Number correct | Percent |
|---|---|---|---|---|
| Capital Markets | 12 | 7, 9, 13, 18, 26, 32, 41, 46, 52, 60, 68, 73 | | |
| Products and Their Risks | 33 | 1, 4, 5, 8, 11, 12, 15, 17, 19, 21, 23, 25, 28, 29, 31, 34, 37, 39, 42, 45, 48, 49, 51, 53, 55, 57, 59, 61, 63, 64, 67, 70, 72 | | |
| Trading, Customer Accounts and Prohibited Activities | 23 | 3, 6, 10, 14, 16, 20, 24, 27, 30, 33, 35, 38, 40, 43, 47, 50, 54, 58, 62, 65, 69, 71, 74 | | |
| Regulatory Framework | 7 | 2, 22, 36, 44, 56, 66, 75 | | |
| **Total** | **75** | | | |

<!-- DOMAIN-LOOKUP:19:END -->

# Numbers to Know

Every figure on these pages is printed in the chapter named beside it, where you will find the full rule and its exceptions. Figures that were changing when this book was checked are grouped at the end, each with its date. Confirm those on finra.org, sec.gov or irs.gov shortly before your exam.

::: {.compact}

#### The exam itself (Chapter 1)

| Item | Figure |
|---|---|
| Items on the exam | 80: 75 scored plus 5 unscored pretest items [VERIFY: _reference_only/finra_sie_content_outline_2025_10.txt] |
| Time | 105 minutes [VERIFY: finra_sie_exam_page.txt] |
| Passing score | 70 on a scaled score, not 70% correct [VERIFY: finra_sie_faq.txt] |
| Fee | $100 [VERIFY: finra_sie_exam_page.txt] |
| Minimum age | 18 [VERIFY: finra_sie_faq.txt] |
| How long a pass lasts | Four years from the pass date [VERIFY: finra_sie_faq.txt] |

#### Settlement and margin (Chapters 12 and 13)

| Item | Figure |
|---|---|
| Standard settlement | T+1, one business day after the trade date; compliance date May 28, 2024 [VERIFY: ecfr_17cfr240_15c6_1.txt (a); sec_t1_fact_sheet.txt (compliance date May 28, 2024)] |
| Regulation T payment period | Settlement cycle plus two business days, so three business days after the trade date under T+1 [VERIFY: ecfr_12cfr220.txt (§ 220.2 Payment period); ecfr_17cfr240_15c6_1.txt (a)] |
| Regulation T initial margin, equity securities | 50% of current market value [VERIFY: ecfr_12cfr220.txt (§ 220.12(a) Supplement: margin requirements)] |
| FINRA minimum equity for new margin purchases | The greater of the Regulation T amount, the maintenance amount or $2,000, never more than the cost of the purchase [VERIFY: finra_rule_4210.txt (b)(1)-(4)] |
| FINRA maintenance, long margin positions | Equity of at least 25% of current market value; firms may require more [VERIFY: finra_rule_4210.txt (c)(1)] |

#### Customer protection and anti-money laundering (Chapters 2 and 14)

| Item | Figure |
|---|---|
| SIPC protection | Up to $500,000 per customer, of which no more than $250,000 may be cash [VERIFY: sipc_what_sipc_protects.txt] |
| FDIC deposit insurance | $250,000 per depositor, per insured bank, per ownership category [VERIFY: fdic_understanding_deposit_insurance.txt] |
| Currency Transaction Report | Currency transactions of more than $10,000, with one person's cash for one business day added together [VERIFY: ecfr_31cfr1010_311.txt (more than $10,000); fincen_ctr_faq.txt (aggregated)] |
| CTR filing deadline | Within 15 calendar days of the transaction [VERIFY: fincen_ctr_faq.txt (filed within 15 calendar days)] |
| Suspicious Activity Report threshold | Transactions of $5,000 or more [VERIFY: ecfr_31cfr1023_320.txt (a)(2) at least $5,000] |

#### Records (Chapters 13 and 14)

| Item | Figure |
|---|---|
| Blotters, general ledgers, customer account ledgers, position records | 6 years [VERIFY: ecfr_17cfr240_17a_4.txt (a) not less than 6 years] |
| Order tickets, trade confirmations, written complaint records, communications | 3 years [VERIFY: ecfr_17cfr240_17a_4.txt (b)(1), (b)(4) not less than three years] |
| A FINRA record with no period of its own | At least six years [VERIFY: finra_rule_4511.txt (b) at least six years] |

#### Offerings and private sales (Chapters 2, 3 and 16)

| Item | Figure |
|---|---|
| Accredited investor, net worth test | More than $1,000,000, alone or with a spouse or spousal equivalent, not counting the primary residence [VERIFY: ecfr_17cfr230_501.txt (a)(5)] |
| Accredited investor, income test | More than $200,000 in each of the last two years, or more than $300,000 jointly, with the same expected this year [VERIFY: ecfr_17cfr230_501.txt (a)(6)] |
| Qualified institutional buyer | Generally $100 million or more of securities of unaffiliated issuers, owned and invested at its discretion [VERIFY: ecfr_17cfr230_144a.txt (a)(1)(i)] |
| Rule 144 holding period, restricted securities | Six months if the issuer has reported to the SEC for at least 90 days; one year if not [VERIFY: ecfr_17cfr230_144.txt] |
| Rule 144 affiliate volume limit | In any three months, the greater of 1% of the class outstanding or the average weekly trading volume over the prior four calendar weeks [VERIFY: ecfr_17cfr230_144.txt (e)(1)(i)-(ii)] |
| Form 144 notice | Planned sales in three months of more than 5,000 shares or $50,000 [VERIFY: ecfr_17cfr230_144.txt] |
| Shelf registration | Sales for up to three years after the registration statement first becomes effective [VERIFY: ecfr_17cfr230_415.txt] |
| New issue rule, de minimis | Restricted persons together hold no more than 10% of the account's beneficial interest [VERIFY: finra_rule_5130.txt ((c)(4))] |

#### Products (Chapters 6, 8 and 9)

| Item | Figure |
|---|---|
| Standard equity option | 100 shares of the underlying per contract [VERIFY: finra_investor_options.txt (contract equal to 100 shares)] |
| Mutual fund sales charge ceiling | 8.5% of the offering price for a fund with no asset-based sales charge [VERIFY: finra_rule_2341.txt ((d)(1)(A) 8.5%)] |
| 12b-1 caps | Asset-based sales charge 0.75% of average annual net assets; service fee 0.25% [VERIFY: finra_rule_2341.txt ((d)(2)(E)(i) .75 of 1%; (d)(5) .25 of 1%)] |
| One basis point | 0.01%, so 100 basis points make one percentage point [VERIFY: investor_gov_glossary_basis_point.txt] |

#### Conduct and registration (Chapters 15, 16 and 17)

| Item | Figure |
|---|---|
| Gifts to another firm's employees, FINRA Rule 3220 | $300 per person per year (see the dated box below) [VERIFY: finra_rule_3220.txt (a)] |
| Gifts in municipal business, MSRB Rule G-20 | $300 per person per year (see the dated box below) [VERIFY: msrb_rule_g_20.txt (c)] |
| Political contributions, MSRB Rule G-37 exception | Up to $250 per election, only from a municipal finance professional entitled to vote for the official [VERIFY: msrb_rule_g_37.txt (b)(ii)(A)] |
| Specified adult, FINRA Rule 2165 | Age 65 or older, or 18 or older with an impairment described in the rule [VERIFY: finra_rule_2165.txt ((a)(1))] |
| Regulatory Element continuing education | Every year, by December 31, for each registration held [VERIFY: finra_rule_1240.txt (a)(1)] |
| Form U4 amendments | Within 30 days after the firm learns the facts [VERIFY: finra_bylaws_art_v_sec2_application.txt (c)] |
| Form U5 | Within 30 days after the person's termination [VERIFY: finra_bylaws_art_v_sec3_termination.txt (a)-(b)] |
| Rule 4530 event reports | Within 30 calendar days after the firm knows or should have known [VERIFY: finra_rule_4530.txt (a)] |

#### Retirement accounts, tax year 2026 (Chapter 13)

| Item | Figure |
|---|---|
| IRA contribution limit, 2026 | $7,500, or $8,600 at age 50 or older, capped at taxable compensation [VERIFY: irs_ira_contribution_limits.txt (For 2026)] |
| IRA contribution limit, 2025 | $7,000, or $8,000 at age 50 or older [VERIFY: irs_ira_contribution_limits.txt (For 2025 and 2024)] |
| 401(k), 403(b) and governmental 457 elective deferrals, 2026 | $24,500, plus a catch-up of $8,000 at age 50 or older [VERIFY: irs_ir_2025_111_2026_limits.txt (401(k) $24,500; catch-up $8,000)] |
| Required minimum distributions begin | Age 73, for tax years 2023 and later [VERIFY: irs_rmd_topic.txt (when you reach age 73); irs_pub_590b.txt (Age 73 for tax years 2023 and later)] |

These are the limits the IRS had published as of October 2026. The IRS usually announces the next year's figures late in the year, so check irs.gov for 2027 limits, and for any change to the RMD age, before you test. [VERIFY: irs_ir_2025_111_2026_limits.txt (IR-2025-111, Nov. 13, 2025)]

:::

::: {.callout}
**Rules in transition: dated, check before you test (as of October 2026).**

- **Retake waiting periods.** Until January 19, 2027: 30 days after a first or second failed attempt, and 180 days after a third failed attempt and every attempt after it [VERIFY: finra_sie_faq_2026_10_22.txt]. From January 19, 2027: 15 days after a first or second failure, and 60 days after three or more failures in a row within two years, as FINRA announced in Regulatory Notice 26-18 [VERIFY: finra_rule_1210.txt .06; finra_sie_exam_page_2026_10_22.txt; finra_sie_faq_2026_10_22.txt]. Check finra.org.
- **Gift limit.** FINRA Rule 3220's limit rose from $100 to $300 on March 30, 2026 [VERIFY: finra_notice_26_05.txt (Effective Date: March 30, 2026)]. Under MSRB Rule G-20 the $300 limit took effect June 1, 2026 for FINRA-member dealers and December 1, 2026 for municipal advisors and bank dealers [VERIFY: msrb_notice_2026_04.txt (Effective Dates)].
- **Regulation S-P amendments.** Adopted May 15, 2024 [VERIFY: sec_reg_sp_2024_fact_sheet.txt (adopted amendments on May 15, 2024)]. Larger firms had to comply by December 3, 2025 and smaller firms by June 3, 2026, so the amended rule now applies to all covered firms; affected customers must be notified of a breach no later than 30 days after the firm becomes aware of it [VERIFY: sec_reg_sp_2024_fact_sheet.txt (18 months ... 24 months after publication; not later than 30 days); ecfr_17cfr248_subpart_a.txt (89 FR 47786, June 3, 2024)].
- **Day-trading margin.** Regulatory Notice 26-10 (April 20, 2026) replaced the pattern day trader framework, including its $25,000 minimum, with intraday margin standards. The change took effect June 4, 2026, and firms may phase it in until October 20, 2027, so some firms still apply the old rules [VERIFY: finra_notice_26_10.txt (Summary; Effective Date; Phase-in Period)].
- **Rule 3290.** The SEC approved FINRA's new outside activities rule on September 15, 2026. As of October 2026 FINRA had not announced an effective date, so Rules 3270 and 3280 remain in force [VERIFY: finra_weekly_2026_09_16.txt (SEC Approves Streamlined Outside Activities Rule); finra_notices_2026_10_22.txt (Regulatory Notices through 26-19)]. Check finra.org.
:::

# Formula Sheet

Each formula has one short example. The numbers are made up for this page and do not come from any question in this book. Percents are rounded to two decimals unless the result is exact.

::: {.compact}

#### Bond yields

**Nominal yield** = annual interest / par value.
<!-- calc: nominal_yield interest=55 par=1000 -> 5.5% -->
Example: a bond paying $55 a year with a $1,000 par: 55 / 1,000 = 0.055, or 5.5%.

**Current yield** = annual interest / current market price. Use the full year's interest and today's price [VERIFY: msrb_glossary_2013.txt (CURRENT YIELD)].
<!-- calc: current_yield coupon=35 price=875 -> 4% -->
Example: $35 a year on a bond priced at $875: 35 / 875 = 0.04, or 4%.

**Basis points.** One basis point = 0.01 percentage point, so percentage points = basis points / 100 [VERIFY: investor_gov_glossary_basis_point.txt].
<!-- calc: basis_points bp=40 -> 0.4% -->
Example: a move of 40 basis points: 40 / 100 = 0.4, a change of 0.4 percentage point.

**Tax-equivalent yield** = municipal (tax-free) yield / (1 − the investor's federal tax bracket) [VERIFY: msrb_glossary_2013.txt (TAXABLE EQUIVALENT YIELD formula)].
<!-- calc: tax_equivalent_yield muni=3.6 rate=28 -> 5% -->
Example: a 3.6% municipal yield for an investor in a 28% bracket: 1 − 0.28 = 0.72, and 3.6 / 0.72 = 5, so 5%.

#### Investment company pricing

**Net asset value (NAV) per share** = (fund assets − fund liabilities) / shares outstanding.
<!-- calc: nav assets=52000000 liabilities=2000000 shares=4000000 -> $12.50 -->
Example: assets of $52,000,000 and liabilities of $2,000,000 leave $50,000,000, and 50,000,000 / 4,000,000 shares = 12.50, so NAV is $12.50.

**Public offering price (POP)** = NAV / (1 − sales charge as a percent of POP).
<!-- calc: pop nav=14.10 sc=6 -> $15.00 -->
Example: NAV of $14.10 with a 6% sales charge: 1 − 0.06 = 0.94, and 14.10 / 0.94 = 15, so POP is $15.00.

**Sales charge percent** = (POP − NAV) / POP. The charge is always stated as a percent of the offering price, not of NAV.
<!-- calc: sales_charge_pct pop=16.00 nav=15.20 -> 5% -->
Example: POP of $16.00 and NAV of $15.20 give a charge of $0.80, and 0.8 / 16 = 0.05, or 5%.

**Breakpoint savings** = purchase amount × (higher sales charge − lower sales charge).
<!-- calc: breakpoint_savings amount=60000 sc_hi=5.75 sc_lo=4.5 -> $750.00 -->
Example: a $60,000 purchase that qualifies for 4.5% instead of 5.75%: the difference is 1.25 points, and 60,000 x 0.0125 = 750, a saving of $750.00.

#### Options (one contract = 100 shares)

A standard equity option covers 100 shares, so per-share figures are multiplied by 100 for one contract [VERIFY: finra_investor_options.txt (contract equal to 100 shares)]. The examples use one contract with a $30 strike and a $2.50 premium.

| Position | Breakeven | Maximum gain | Maximum loss |
|---|---|---|---|
| Long call | Strike + premium | Unlimited | Premium paid |
| Short call | Strike + premium | Premium received | Unlimited |
| Long put | Strike − premium | (Strike − premium) × 100 | Premium paid |
| Short put | Strike − premium | Premium received | (Strike − premium) × 100 |

<!-- calc: option_breakeven kind=call strike=30 premium=2.50 -> $32.50 -->
- **Call breakeven:** 30 + 2.50 = $32.50 a share.
<!-- calc: option_breakeven kind=put strike=30 premium=2.50 -> $27.50 -->
- **Put breakeven:** 30 − 2.50 = $27.50 a share.
<!-- calc: option_max_loss kind=call position=long strike=30 premium=2.50 -> $250.00 -->
<!-- calc: option_max_gain kind=put position=short strike=30 premium=2.50 -> $250.00 -->
- **Premium for one contract:** 2.50 x 100 = 250, so a buyer's maximum loss and a writer's maximum gain are $250.00.
<!-- calc: option_max_gain kind=put position=long strike=30 premium=2.50 -> $2,750.00 -->
<!-- calc: option_max_loss kind=put position=short strike=30 premium=2.50 -> $2,750.00 -->
- **Long put maximum gain** (the stock falls to zero): 27.50 x 100 = 2,750, or $2,750.00. The same figure is a short put's maximum loss.
<!-- calc: option_max_gain kind=call position=long strike=30 premium=2.50 -> unlimited -->
<!-- calc: option_max_loss kind=call position=short strike=30 premium=2.50 -> unlimited -->
- **Long call maximum gain** and **short call maximum loss:** unlimited, because a stock price has no ceiling.

**Intrinsic value.** Call: market price − strike. Put: strike − market price. Never below zero; an option with none is out of the money (or at the money).
<!-- calc: intrinsic_value kind=call strike=30 market=34.50 -> $4.50 -->
<!-- calc: intrinsic_value kind=put strike=30 market=26 -> $4.00 -->
Example: a $30 call with the stock at $34.50 has $4.50 of intrinsic value; a $30 put with the stock at $26 has $4.00.

#### Equity

**Stock splits.** For a split of new:old shares, multiply the share count by new/old and divide the price and the cost basis per share by the same factor. The total value and the total basis do not change.
<!-- calc: split ratio=4:1 price=120 shares=50 basis=100 -> price=$30.00 shares=200 basis=$25.00 -->
Example (4-for-1): 50 shares at $120 with a $100 basis become 50 x 4 = 200 shares at 120 / 4 = 30, so $30.00 a share, with a basis of $25.00 a share.
<!-- calc: reverse_split ratio=1:5 price=2 shares=1000 basis=3 -> price=$10.00 shares=200 basis=$15.00 -->
Example (1-for-5 reverse split): 1,000 shares at $2 with a $3 basis become 1,000 / 5 = 200 shares at $10.00 a share, with a basis of $15.00 a share.

**Dividend yield** = annual dividends per share / current market price.
<!-- calc: dividend_yield dividend=1.50 price=60 -> 2.5% -->
Example: $1.50 a year on a $60 stock: 1.5 / 60 = 0.025, or 2.5%.

**Total return** = (ending price − beginning price + income received) / beginning price.
<!-- calc: total_return buy=20 sell=21 income=0.60 -> 8% -->
Example: bought at $20, sold at $21, with $0.60 of dividends: 1 + 0.60 = 1.60 of total gain, and 1.6 / 20 = 0.08, or 8%.

#### Convertible securities

**Conversion ratio** = par value / conversion price (the number of shares one bond converts into).
<!-- calc: conversion_ratio par=1000 conv_price=50 -> 20 -->
Example: a $1,000 bond convertible at $50: 1,000 / 50 = 20 shares.

**Parity price of the convertible** = stock price × conversion ratio.
<!-- calc: conversion_parity kind=convertible stock=56 ratio=20 -> $1,120.00 -->
Example: with the stock at $56 and a ratio of 20: 56 x 20 = 1,120, so parity is $1,120.00.

**Parity price of the stock** = convertible's price / conversion ratio.
<!-- calc: conversion_parity kind=stock convertible=960 ratio=20 -> $48.00 -->
Example: with the bond at $960 and a ratio of 20: 960 / 20 = 48, so parity is $48.00.

:::

# Glossary

Short working definitions, in this book's words. The chapter that teaches a term gives the full rule, its exceptions and how the exam tests it.

::: {.glossary}

**Accredited investor.** An investor that meets the SEC's wealth, income or institutional tests and may therefore buy in certain private offerings that are closed to the general public.

**Accrued interest.** Interest a bond has earned since its last payment date. The buyer pays it to the seller at settlement and gets it back with the next coupon.

**American depositary receipt (ADR).** A certificate, issued by a U.S. depositary bank and traded in U.S. dollars, that represents shares of a company based outside the United States.

**Ask (offer).** The price at which a dealer or market maker is willing to sell a security.

**Asset allocation.** Dividing a portfolio among broad asset classes, such as stocks, bonds and cash, to suit the investor's goals and time frame.

**At the money.** An option whose strike price equals the market price of the underlying.

**Balance sheet.** A financial statement showing what a company owns (assets), what it owes (liabilities) and the shareholders' equity left over, at one point in time.

**Basis point.** One hundredth of one percentage point. Yields and rate changes are usually quoted in basis points.


**Beneficial owner.** The person who enjoys the benefits of owning a security, even if it is registered in another name, such as the firm's street name.

**Best efforts underwriting.** An offering in which the underwriter sells what it can as the issuer's agent and returns any unsold securities; it does not buy the issue itself.

**Best execution.** A firm's duty to use reasonable diligence to get the most favorable terms reasonably available for a customer's order.

**Bid.** The price at which a dealer or market maker is willing to buy a security.

**Blue-sky laws.** The common name for state securities laws.

**Bond.** A debt security: the issuer borrows the principal and promises to pay interest and repay the face amount at maturity.

**Book-entry.** Ownership recorded electronically on the records of a clearing agency or the issuer, with no paper certificate.

**Breakpoint.** A purchase size at which a mutual fund's front-end sales charge drops to a lower rate.

**BrokerCheck.** FINRA's free public tool for looking up the background of firms and registered representatives.

**Broker-dealer.** A firm in the business of buying and selling securities for customers (as a broker) or for its own account (as a dealer).


**Business continuity plan.** A firm's written plan for keeping its business running, or meeting its obligations to customers, after a significant disruption.

**Business cycle.** The repeating pattern of expansion, peak, contraction and trough in overall economic activity.

**Call option.** A contract giving its holder the right to buy the underlying at the strike price until expiration.

**Callable bond.** A bond the issuer may redeem before maturity on terms set in the bond contract.

**Capital gain or loss.** The difference between what an asset sells for and its cost basis.

**Cash account.** A brokerage account in which the customer pays in full for every purchase; no money is borrowed from the firm.

**Certificate of deposit (CD).** A bank deposit that pays interest for a fixed term. Deposit insurance covers it within the limits that apply.

**Churning.** Excessive trading in a customer's account, out of proportion to its size and goals, done mainly to generate commissions.

**Clearing firm.** A broker-dealer that clears and settles trades and holds customer accounts, often for smaller introducing firms.

**Collateralized mortgage obligation (CMO).** A security that divides the cash flows from a pool of mortgages into classes (tranches) with different payment priorities.

**Commercial paper.** Short-term unsecured promissory notes that corporations issue to meet current cash needs.

**Common stock.** An ownership interest in a corporation, usually with voting rights and a residual claim on the company's assets.

**Confirmation.** The written notice a firm sends a customer giving the details of a completed trade.

**Continuing education (CE).** The training registered persons must complete to keep their registrations: annual content set by FINRA, plus the firm's own program.

**Conversion price.** The price per share at which a convertible security may be exchanged for common stock.

**Conversion ratio.** The number of common shares received when one convertible security is converted.

**Convertible security.** A bond or preferred stock that the holder may exchange for a set number of the issuer's common shares.

**Corporate bond.** A bond issued by a company rather than by a government.

**Correspondence.** Under FINRA's communications rule, a written or electronic message that reaches no more than 25 retail investors in a 30-calendar-day span. [VERIFY: finra_rule_2210.txt]

**Coupon.** A bond's stated annual interest rate, as a percent of par.

**Covered call.** A call written by someone who owns the underlying shares.

**Credit risk.** The risk that an issuer will not make its interest or principal payments on time or in full.

**Currency risk.** The risk that a change in exchange rates will reduce the value of an investment held in another currency.

**Currency Transaction Report (CTR).** A report a financial institution files with FinCEN on large cash transactions.

**Current yield.** A bond's annual interest divided by its current market price.

**Custodian.** The adult who manages an account held for a minor under the state's transfers-to-minors law.

**Customer identification program (CIP).** A firm's written procedures for verifying the identity of each person who opens an account.

**Day order.** An order that is canceled if it is not executed by the end of the trading day on which it was entered.

**Debenture.** An unsecured bond, backed only by the issuer's general credit.


**Deflation.** A broad, sustained fall in the general price level.

**Depository Trust Company (DTC).** The central securities depository that holds securities and records ownership changes by book entry.

**Derivative.** A contract whose value depends on the price of something else, such as a stock or an index.

**Direct participation program (DPP).** A business arrangement, often a limited partnership, that passes income, gains, losses and tax benefits through to its investors.

**Discount (bond).** The amount by which a bond's price is below its par value.

**Discount rate.** The interest rate the Federal Reserve charges banks that borrow from it at the discount window.

**Discretionary account.** An account in which the customer has given a representative written authority to decide which securities to trade, in what amounts, or whether to buy or sell.

**Diversification.** Spreading money across many investments so that a loss on one has less effect on the whole.

**Dividend.** A distribution of a company's earnings to its shareholders, declared by the board of directors.

**Dividend yield.** Annual dividends per share divided by the share price.

**Due diligence.** The investigation an underwriter or firm carries out to make sure the information about an offering is accurate and complete.

**Effective date.** The date a registration statement takes effect, after which the securities may be sold.

**Exchange-traded fund (ETF).** An investment company whose shares trade on an exchange throughout the day at market prices.

**Exchange-traded note (ETN).** An unsecured debt note whose return tracks an index; the holder depends on the credit of the issuer.

**Ex-dividend date.** The first day a stock trades without the right to the next dividend. Under T+1 settlement it is normally the record date itself.

**Exercise.** Using the right an option gives: buying the underlying (call) or selling it (put) at the strike price.


**Face value (par).** The principal a bond's issuer must repay at maturity. This book's examples use a $1,000 par. [VERIFY: msrb_glossary_2013.txt (PAR VALUE); sec_ib_corporate_bonds.txt (Face value $1,000)]

**Federal funds rate.** The rate banks charge one another for overnight loans of reserves; the Federal Reserve sets a target range for it.

**Federal Reserve.** The central bank of the United States, which conducts monetary policy and supervises parts of the banking system.

**FINRA.** The Financial Industry Regulatory Authority, the self-regulatory organization for broker-dealers in the United States, overseen by the SEC.

**Firm commitment underwriting.** An offering in which the underwriters buy the whole issue from the issuer and resell it, taking the risk of any shares left unsold.

**Form CRS.** The relationship summary a broker-dealer or investment adviser gives retail investors, describing its services, fees and conflicts in plain language.

**Form U4.** The registration application for an associated person, including detailed disclosure questions, kept current by amendment.

**Form U5.** The form a firm files when a registered person's association with it ends.

**Front-end load.** A sales charge deducted from the amount invested at the time of purchase.

**Front running.** Trading ahead of a block transaction that the trader knows is coming, to profit from its effect on price.

**General obligation (GO) bond.** A municipal bond backed by the full faith and credit and taxing power of the issuer.

**Good-'til-canceled (GTC) order.** An order that stays open until it is executed or the customer cancels it, subject to the firm's own time limits.

**Hedging.** Taking a position that offsets the risk of another position.

**High-yield bond.** A bond rated below investment grade, which pays more because its credit risk is higher.

**Hypothecation.** Pledging securities as collateral for a loan, as a margin customer does.

**Income statement.** A financial statement showing a company's revenue, expenses and profit or loss over a period.

**Inflation.** A broad, sustained rise in the general price level.

**Initial public offering (IPO).** A company's first sale of its stock to the public.

**Insider.** An officer, director or large holder of a company, or anyone else with material nonpublic information about it.

**Interest rate risk.** The risk that a bond's price will fall because market interest rates rise; it is larger for longer maturities.

**In the money.** A call whose strike price is below the market price, or a put whose strike price is above it.

**Intrinsic value.** How far an option is in the money, per share; zero for an option that is not.

**Introducing firm.** A broker-dealer that deals with customers but has another firm clear its trades and carry its accounts.

**Investment company.** A company, such as a mutual fund, that pools investors' money and invests it in securities.

**Investment grade.** A credit rating of BBB or Baa or higher, depending on the rating agency. [VERIFY: investor_gov_glossary_investment_grade_bond.txt]

**Joint account.** An account owned by two or more people. With rights of survivorship, a deceased owner's share passes to the survivors; as tenants in common, it passes to the owner's estate.

**Know your customer.** A firm's duty to use reasonable diligence to learn and keep current the essential facts about each customer.

**Leverage.** Using borrowed money or a derivative to control more exposure than one's own capital would buy.

**Limit order.** An order to buy at or below, or sell at or above, a stated price.

**Limited partnership.** A business with at least one general partner, who manages it and has unlimited liability, and limited partners, whose risk is limited to their investment.

**Liquidity.** How quickly an asset can be turned into cash at a price close to its value.

**Long position.** Owning a security, or holding an option.

**Maintenance requirement.** The minimum equity that must stay in a margin account after a purchase.

**Margin account.** An account in which the firm lends the customer part of the cost of a purchase, secured by the securities.

**Margin call.** A demand that a customer deposit cash or securities to meet a margin requirement.

**Market maker.** A dealer that stands ready to buy and sell a security for its own account, quoting both a bid and an ask.

**Market order.** An order to buy or sell at once at the best price available.

**Markup or markdown.** The amount a dealer adds to a price when selling to a customer, or subtracts when buying from one, in a principal trade.

**Material nonpublic information.** Information that has not been made public and that a reasonable investor would see as important to a decision to buy or sell.

**Money market fund.** A mutual fund that invests in short-term, high-quality debt and aims to keep a stable value.

**Monetary policy.** The Federal Reserve's actions on interest rates and the supply of money and credit, aimed at maximum employment and stable prices.

**Mortgage-backed security.** A security whose payments come from a pool of mortgage loans.

**MSRB.** The Municipal Securities Rulemaking Board, which writes rules for firms that deal in municipal securities and for municipal advisors.

**Municipal bond.** A bond issued by a state, a local government or one of their agencies.

**Municipal fund security.** An interest in a pool issued by a state or local government, such as a 529 savings plan or an ABLE program.

**Mutual fund (open-end fund).** An investment company that continuously sells new shares and redeems shares at net asset value.

**Net asset value (NAV).** A fund's assets minus its liabilities, divided by its shares outstanding.

**No-load fund.** A fund that has no front-end or deferred sales charge and keeps its yearly sales and service charges within FINRA's limit for using the label.

**Nominal yield.** A bond's coupon rate.

**Nonpublic personal information.** Under Regulation S-P, personally identifiable financial information about a consumer that is not publicly available.

**Official statement.** The disclosure document for a new issue of municipal securities.

**Option.** A contract that lets its holder buy or sell an underlying asset at a set price before a set date, without obliging the holder to act.

**Options Clearing Corporation (OCC).** The clearing agency that issues listed options and stands between the buyer and the seller of each contract.

**Options disclosure document.** The risk disclosure booklet that a customer must receive before an account is approved for options trading.

**Out of the money.** A call whose strike price is above the market price, or a put whose strike price is below it.

**Outside business activity.** Work a registered person does, for pay or the expectation of it, outside the relationship with the member firm.

**Over-the-counter (OTC).** Trading conducted dealer to dealer rather than on a registered exchange.

**Payment date.** The date a declared dividend is paid to the holders of record.

**Preemptive right.** A shareholder's right to buy new shares in proportion to existing holdings before they are offered to others.

**Preferred stock.** Stock that pays a stated dividend and ranks ahead of common stock for dividends and in liquidation, usually without voting rights.

**Premium (bond).** The amount by which a bond's price is above its par value.

**Premium (option).** The price an option buyer pays and the writer receives.

**Primary market.** The market in which issuers sell new securities to investors.

**Private placement.** A sale of securities that is exempt from SEC registration, usually to a limited group of investors.

**Private securities transaction.** A securities sale an associated person takes part in outside the regular course of the person's work for the firm (selling away).

**Prospectus.** The disclosure document that describes a registered offering and is given to investors.

**Proxy.** Written authority a shareholder gives someone else to vote the shares at a meeting.

**Public offering price (POP).** The price at which investors buy fund shares: net asset value plus any front-end sales charge.

**Put option.** A contract giving its holder the right to sell the underlying at the strike price until expiration.

**Qualified institutional buyer (QIB).** A large institution that may buy restricted securities in resales among institutions.

**Qualified plan.** An employer retirement plan that meets the Internal Revenue Code's standards for tax-favored treatment, such as a 401(k) plan.

**Record date.** The date on which a shareholder must be on the company's books to receive a declared dividend.

**Registered representative.** An associated person registered with FINRA to handle securities business for customers.

**Registration statement.** The disclosure filing an issuer makes with the SEC before a public offering.

**Regulation Best Interest.** The SEC rule requiring a broker-dealer to act in a retail customer's best interest when it recommends securities transactions or investment strategies.

**Regulation T.** The Federal Reserve Board rule that governs the credit broker-dealers may extend to customers to buy securities.

**Real estate investment trust (REIT).** A company that owns or finances income-producing real estate and pays most of its income to shareholders.

**Recession.** A significant, broad decline in economic activity lasting more than a few months.

**Required minimum distribution (RMD).** The amount that must be withdrawn each year from a tax-deferred retirement account once the owner reaches the required age.

**Restricted person.** Under FINRA's new issue rule, a person in or close to the securities industry who may not buy shares of an initial public offering of equity.

**Restricted security.** A security acquired in an unregistered sale, such as a private placement, that can be resold publicly only under an exemption.

**Retail communication.** Under FINRA's communications rule, written or electronic material that reaches more than 25 retail investors in a 30-calendar-day span. [VERIFY: finra_rule_2210.txt]

**Revenue bond.** A municipal bond repaid from the income of the project or facility it finances, such as tolls or water charges.

**Rights offering.** An offering of new shares to existing shareholders first, through rights that let them buy at a set price for a short time.

**Rollover.** Moving retirement savings from one plan or IRA to another without current tax, when the rules for doing so are followed.

**Roth IRA.** An individual retirement account funded with after-tax money, whose qualified withdrawals are tax-free.

**Sales charge (load).** The commission an investor pays to buy fund shares, either up front or on redemption.

**SEC.** The Securities and Exchange Commission, the federal agency that oversees the securities markets, their participants and the self-regulatory organizations.

**Secondary market.** The market in which investors trade securities that have already been issued.

**Self-regulatory organization (SRO).** A nongovernment body, such as FINRA, that writes and enforces rules for its members under SEC oversight.

**Settlement date.** The date a trade is completed: the buyer pays and the seller delivers.

**Shelf registration.** A registration that lets an issuer sell securities in stages over a period instead of all at once.

**Short position.** Having sold a borrowed security, or having written an option.

**Short sale.** Selling borrowed shares, expecting to buy them back later at a lower price.

**SIPC.** The Securities Investor Protection Corporation, which works to return customers' securities and cash when a member broker-dealer fails, within set limits.


**Stock split.** An increase in the number of a company's shares, with a matching cut in the price per share; a reverse split does the opposite.

**Stop order.** An order that becomes a market order once the stock trades at or through a stated price.

**Stop-limit order.** An order that becomes a limit order once the stock trades at or through a stated price.

**Strike price.** The price at which an option's holder may buy (call) or sell (put) the underlying.

**Structuring.** Breaking up cash transactions to avoid a currency reporting requirement. It is illegal even when the money is clean.

**Suitability.** The duty to have a reasonable basis for believing a recommendation fits the customer's investment profile.

**Surrender charge.** A fee an annuity issuer charges for withdrawals made during the early years of a contract.

**Suspicious Activity Report (SAR).** A confidential report a firm files with FinCEN on a transaction that may involve illegal activity.

**Syndicate.** The group of underwriters that together buy and distribute a new issue.

**Systematic risk.** Risk that affects the whole market and cannot be removed by diversifying.

**Tax-equivalent yield.** The taxable yield an investor would need to match a tax-free municipal yield after federal tax.

**Tender offer.** A public offer to buy a company's shares from its shareholders, usually at a stated price and for a limited time.


**Traditional IRA.** An individual retirement account whose contributions may be tax-deductible and whose earnings grow tax-deferred until withdrawn.

**12b-1 fee.** A yearly fee taken from a fund's assets to pay for distribution and, sometimes, shareholder services.

**Underwriter.** A broker-dealer that helps an issuer bring new securities to market and distributes them to investors.

**Uniform Transfers to Minors Act (UTMA) account.** An account holding property given to a minor, managed by a custodian until the minor reaches the age set by state law.

**Unsystematic risk.** Risk that belongs to one company or industry and can be reduced by diversifying.

**Variable annuity.** An insurance contract whose value and payments rise and fall with the subaccounts the owner chooses.


**Warrant.** A long-term right to buy an issuer's stock at a set price, usually above the market price when the warrant is issued.

**Yield curve.** A graph of yields on bonds of the same credit quality across different maturities; it is inverted when short-term yields exceed long-term yields.

**Yield to call (YTC).** The return to a buyer who holds a callable bond until it is called, counting coupons and the gain or loss to the call price.

**Yield to maturity (YTM).** The return to a buyer who holds a bond to maturity, counting every coupon plus the gain or loss between the price paid and par.

:::

# Rule Number Index

The rules this book teaches, with the topic each covers and the chapter where it is explained. The SIE content outline lists the rules it draws on section by section [VERIFY: _reference_only/finra_sie_content_outline_2025_10.txt]; this index covers those the chapters teach.

::: {.compact}

#### FINRA rules

| Rule | Topic | Chapter |
|---|---|---|
| 1122 | Misleading filings about membership or registration | 17 [VERIFY: finra_rule_1122.txt] |
| 1210 | Registration requirements, including the SIE and retake waiting periods | 1, 17 [VERIFY: finra_rule_1210.txt] |
| 1240 | Continuing education | 17 [VERIFY: finra_rule_1240.txt] |
| 2010 | Standards of commercial honor | 16 [VERIFY: finra_rule_2010.txt] |
| 2020 | Manipulative and fraudulent devices | 16 [VERIFY: finra_rule_2020.txt] |
| 2040 | Payments to unregistered persons | 16 [VERIFY: finra_rule_2040.txt] |
| 2090 | Know your customer | 13, 15 [VERIFY: finra_rule_2090.txt] |
| 2111 | Suitability | 15 [VERIFY: finra_rule_2111.txt] |
| 2150 | Improper use of customer funds; guarantees; sharing in accounts | 16 [VERIFY: finra_rule_2150.txt] |
| 2165 | Financial exploitation of specified adults | 16 [VERIFY: finra_rule_2165.txt] |
| 2210 | Communications with the public | 15 [VERIFY: finra_rule_2210.txt] |
| 2231 | Customer account statements | 14 [VERIFY: finra_rule_2231.txt] |
| 2241 | Research analysts and research reports | 15 [VERIFY: finra_rule_2241.txt] |
| 2266 | SIPC information for customers | 2 [VERIFY: finra_rule_2266.txt] |
| 2269 | Disclosing participation in a distribution | 3 [VERIFY: finra_rule_2269.txt] |
| 2310 | Direct participation programs | 10 [VERIFY: finra_rule_2310.txt] |
| 2341 | Investment company securities: sales charges | 9 [VERIFY: finra_rule_2341.txt] |
| 2360 | Options | 8, 13 [VERIFY: finra_rule_2360.txt] |
| 3110 | Supervision | 15 [VERIFY: finra_rule_3110.txt] |
| 3150 | Holding customer mail | 14 [VERIFY: finra_rule_3150.txt] |
| 3220 | Gifts to employees of others | 17 [VERIFY: finra_rule_3220.txt] |
| 3230 | Telemarketing | 15 [VERIFY: finra_rule_3230.txt] |
| 3240 | Borrowing from or lending to customers | 16 [VERIFY: finra_rule_3240.txt] |
| 3260 | Discretionary accounts | 13 [VERIFY: finra_rule_3260.txt] |
| 3270 | Outside business activities | 17 [VERIFY: finra_rule_3270.txt] |
| 3280 | Private securities transactions | 17 [VERIFY: finra_rule_3280.txt] |
| 3290 | Outside activities (new rule): approved September 15, 2026; effective date not announced as of October 2026; check finra.org | 17 [VERIFY: finra_weekly_2026_09_16.txt; finra_notices_2026_10_22.txt] |
| 3310 | Anti-money laundering compliance program | 14 [VERIFY: finra_rule_3310.txt] |
| 4210 | Margin requirements | 13 [VERIFY: finra_rule_4210.txt] |
| 4311 | Carrying agreements | 2 [VERIFY: finra_rule_4311.txt] |
| 4370 | Business continuity plans | 14 [VERIFY: finra_rule_4370.txt] |
| 4511 | Books and records: general requirements | 14 [VERIFY: finra_rule_4511.txt] |
| 4512 | Customer account information | 13 [VERIFY: finra_rule_4512.txt] |
| 4513 | Written customer complaints | 17 [VERIFY: finra_rule_4513.txt] |
| 4530 | Reporting requirements | 17 [VERIFY: finra_rule_4530.txt] |
| 5130 | Purchases of new equity issues | 16 [VERIFY: finra_rule_5130.txt] |
| 5210 | Publishing transactions and quotations | 16 [VERIFY: finra_rule_5210.txt] |
| 5220 | Offers at stated prices | 16 [VERIFY: finra_rule_5220.txt] |
| 5250 | Payments for market making | 2, 3 [VERIFY: finra_rule_5250.txt] |
| 5270 | Front running of block transactions | 16 [VERIFY: finra_rule_5270.txt] |
| 5320 | Trading ahead of customer orders | 16 [VERIFY: finra_rule_5320.txt] |
| 8210 | Providing information and testimony to FINRA | 16 [VERIFY: finra_rule_8210.txt] |
| 8310 | Sanctions | 16 [VERIFY: finra_rule_8310.txt] |
| 11840 | Rights and warrants | 5 [VERIFY: finra_rule_11840.txt] |

#### MSRB rules

| Rule | Topic | Chapter |
|---|---|---|
| D-12 | Municipal fund securities defined | 10 [VERIFY: msrb_rule_d_12.txt] |
| G-15 | Confirmations, clearance and settlement | 12 [VERIFY: msrb_rule_g_15.txt] |
| G-17 | Fair dealing | 10 [VERIFY: msrb_rule_g_17.txt] |
| G-20 | Gifts and non-cash compensation | 17 [VERIFY: msrb_rule_g_20.txt] |
| G-32 | Disclosures in primary offerings | 3 [VERIFY: msrb_rule_g_32.txt] |
| G-34 | CUSIP numbers and new issue information | 3 [VERIFY: msrb_rule_g_34.txt] |
| G-37 | Political contributions | 17 [VERIFY: msrb_rule_g_37.txt] |
| G-42 | Duties of municipal advisors | 2 [VERIFY: msrb_rule_g_42.txt] |
| G-45 | Reporting on municipal fund securities | 10 [VERIFY: msrb_rule_g_45.txt] |

#### SEC and Federal Reserve rules

| Rule | Topic | Chapter |
|---|---|---|
| Securities Act Rule 144 | Resales of restricted and control securities | 3 [VERIFY: ecfr_17cfr230_144.txt] |
| Securities Act Rule 144A | Resales to qualified institutional buyers | 2, 3 [VERIFY: ecfr_17cfr230_144a.txt] |
| Securities Act Rule 145 | Reclassifications and mergers | 3 [VERIFY: ecfr_17cfr230_145.txt] |
| Securities Act Rule 147 | Intrastate offerings | 3 [VERIFY: ecfr_17cfr230_147.txt] |
| Securities Act Rules 164 and 433 | Free writing prospectuses | 3 [VERIFY: ecfr_17cfr230_164.txt; ecfr_17cfr230_433.txt] |
| Securities Act Rule 415 | Shelf registration | 3 [VERIFY: ecfr_17cfr230_415.txt] |
| Securities Act Rule 431 | Summary prospectuses | 3 [VERIFY: ecfr_17cfr230_431.txt] |
| Regulation D (Rules 501 to 506) | Private offerings and accredited investors | 2, 3 [VERIFY: ecfr_17cfr230_501.txt; ecfr_17cfr230_506.txt] |
| Exchange Act Rule 9b-1 | Options disclosure document | 8 [VERIFY: ecfr_17cfr240_9b_1.txt] |
| Exchange Act Rule 10b-5 | Fraud in connection with buying or selling securities | 16 [VERIFY: ecfr_17cfr240_10b_5.txt] |
| Exchange Act Rules 10b5-1 and 10b5-2 | Insider trading; duties of trust or confidence | 16 [VERIFY: ecfr_17cfr240_10b5_1.txt; ecfr_17cfr240_10b5_2.txt] |
| Exchange Act Rule 10b-10 | Trade confirmations | 12, 14 [VERIFY: ecfr_17cfr240_10b_10.txt] |
| Exchange Act Rule 15c2-12 | Municipal securities disclosure | 7 [VERIFY: ecfr_17cfr240_15c2_12.txt] |
| Exchange Act Rule 15c3-3 | Customer protection: reserves and custody | 14 [VERIFY: ecfr_17cfr240_15c3_3.txt] |
| Exchange Act Rule 15c6-1 | Settlement cycle (T+1) | 12 [VERIFY: ecfr_17cfr240_15c6_1.txt] |
| Exchange Act Rule 15l-1 | Regulation Best Interest | 15 [VERIFY: ecfr_17cfr240_15l_1.txt] |
| Exchange Act Rules 17a-3 and 17a-4 | Records to make and how long to keep them | 14 [VERIFY: ecfr_17cfr240_17a_3.txt; ecfr_17cfr240_17a_4.txt] |
| Exchange Act Rule 17a-14 | Form CRS | 15 [VERIFY: ecfr_17cfr240_17a_14.txt] |
| Exchange Act Rule 17f-2 | Fingerprinting | 17 [VERIFY: ecfr_17cfr240_17f_2.txt] |
| Regulation S-P | Privacy and safeguarding of customer information | 14 [VERIFY: ecfr_17cfr248_subpart_a.txt] |
| Regulation SHO | Short sales | 12 [VERIFY: sec_regsho_key_points.txt] |
| Regulation T | Credit extended by broker-dealers | 13 [VERIFY: ecfr_12cfr220.txt] |

:::

# Sources

The rules, regulations and agency publications this book's facts were checked against. Every source is a regulator, a self-regulatory organization, a federal agency or the text of a federal law. Addresses were current when this book was checked in October 2026; agencies sometimes move pages.

::: {.sources}

<!-- SOURCES:BEGIN -->

#### FINRA rules, notices and guidance

- FINRA By-Laws, Article V, Section 2, Application for Registration (keeping Form U4 current). <https://www.finra.org/rules-guidance/rulebooks/corporate-organization/application-registration>
- FINRA By-Laws, Article V, Section 3, Notification by Member of Termination (Form U5). <https://www.finra.org/rules-guidance/rulebooks/corporate-organization/notification-member-corporation-and-associated>
- FINRA Form U4, Uniform Application for Securities Industry Registration or Transfer. <https://www.finra.org/sites/default/files/form-u4.pdf>
- FINRA Investing Basics, Asset Allocation and Diversification. <https://www.finra.org/investors/investing/investing-basics/asset-allocation-diversification>
- FINRA Investing Basics, Risk. <https://www.finra.org/investors/investing/investing-basics/risk>
- FINRA Investor Insights, Bond Yield and Return. <https://www.finra.org/investors/insights/bond-yield-return>
- FINRA Investor Insights, Options. <https://www.finra.org/investors/investing/investment-products/options>
- FINRA Investor Insights, Order Types. <https://www.finra.org/investors/investing/investment-products/stocks/order-types>
- FINRA Investor Insights, Plan Now to Smooth the Transfer of Your Brokerage Account Assets on Death. <https://www.finra.org/investors/insights/plan-ahead-transfer-your-brokerage-account-assets-death>
- FINRA Investor Insights, SPAC Warrants: 5 Tips to Avoid Missed Opportunities. <https://www.finra.org/investors/insights/spac-warrants-5-tips>
- FINRA Investor Insights, Understanding the New Intraday Margin Requirements. <https://www.finra.org/investors/insights/intraday-margin-requirements>
- FINRA Investor Insights, What a Corporate Bankruptcy Means for Shareholders (2021-11-16). <https://www.finra.org/investors/insights/what-corporate-bankruptcy-means-shareholders>
- FINRA Investor Insights: Bonds. <https://www.finra.org/investors/investing/investment-products/bonds>
- FINRA Investors, Stocks. <https://www.finra.org/investors/investing/investment-products/stocks>
- FINRA Key Topics weekly update, July 1, 2026 (exam retake waiting periods). <https://www.finra.org/compliance-tools/weekly-archive/07012026>
- FINRA Regulatory Notice 20-07, Supervising UTMA and UGMA Accounts. <https://www.finra.org/rules-guidance/notices/20-07>
- FINRA Regulatory Notice 25-09. <https://www.finra.org/sites/default/files/2025-08/regulatory-notice-25-09.pdf>
- FINRA Regulatory Notice 26-05, Gifts Rule amendments (Rule 3220). <https://www.finra.org/sites/default/files/2026-02/Regulatory-Notice-26-05.pdf>
- FINRA Regulatory Notice 26-10, Intraday margin standards replace the day trading margin requirements (Rule 4210). <https://www.finra.org/sites/default/files/2026-04/Regulatory-Notice-26-10.pdf>
- FINRA Rule 11140, Transactions in Securities Ex-Dividend, Ex-Rights or Ex-Warrants. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/11140>
- FINRA Rule 1122, Filing of Misleading Information as to Membership or Registration. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/1122>
- FINRA Rule 11840, Rights and Warrants. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/11840>
- FINRA Rule 1210, Registration Requirements. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/1210>
- FINRA Rule 1230, Associated Persons Exempt from Registration. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/1230>
- FINRA Rule 1240, Continuing Education Requirements. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/1240>
- FINRA Rule 2010, Standards of Commercial Honor and Principles of Trade. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2010>
- FINRA Rule 2020, Use of Manipulative, Deceptive or Other Fraudulent Devices. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2020>
- FINRA Rule 2040, Payments to Unregistered Persons. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2040>
- FINRA Rule 2090, Know Your Customer. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2090>
- FINRA Rule 2111, Suitability. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2111>
- FINRA Rule 2150, Improper Use of Customers' Securities or Funds; Prohibition Against Guarantees and Sharing in Accounts. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2150>
- FINRA Rule 2165, Financial Exploitation of Specified Adults. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2165>
- FINRA Rule 2210, Communications with the Public. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2210>
- FINRA Rule 2231, Customer Account Statements. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2231>
- FINRA Rule 2241, Research Analysts and Research Reports. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2241>
- FINRA Rule 2266, SIPC Information. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2266>
- FINRA Rule 2269, Disclosure of Participation or Interest in Primary or Secondary Distribution. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2269>
- FINRA Rule 2310, Direct Participation Programs. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2310>
- FINRA Rule 2341, Investment Company Securities. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2341>
- FINRA Rule 2360, Options. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/2360>
- FINRA Rule 3110, Supervision. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/3110>
- FINRA Rule 3150, Holding of Customer Mail. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/3150>
- FINRA Rule 3220, Influencing or Rewarding Employees of Others. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/3220>
- FINRA Rule 3230, Telemarketing. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/3230>
- FINRA Rule 3240, Borrowing From or Lending to Customers. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/3240>
- FINRA Rule 3260, Discretionary Accounts. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/3260>
- FINRA Rule 3270, Outside Business Activities of Registered Persons. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/3270>
- FINRA Rule 3280, Private Securities Transactions of an Associated Person. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/3280>
- FINRA Rule 3310, Anti-Money Laundering Compliance Program. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/3310>
- FINRA Rule 4210, Margin Requirements. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4210>
- FINRA Rule 4311, Carrying Agreements. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4311>
- FINRA Rule 4370, Business Continuity Plans and Emergency Contact Information. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4370>
- FINRA Rule 4511, General Requirements (books and records). <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4511>
- FINRA Rule 4512, Customer Account Information. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4512>
- FINRA Rule 4513, Records of Written Customer Complaints. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4513>
- FINRA Rule 4530, Reporting Requirements. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/4530>
- FINRA Rule 5130, Restrictions on the Purchase and Sale of Initial Equity Public Offerings. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/5130>
- FINRA Rule 5210, Publication of Transactions and Quotations. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/5210>
- FINRA Rule 5220, Offers at Stated Prices. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/5220>
- FINRA Rule 5250, Payments for Market Making. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/5250>
- FINRA Rule 5270, Front Running of Block Transactions. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/5270>
- FINRA Rule 5320, Prohibition Against Trading Ahead of Customer Orders. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/5320>
- FINRA Rule 8210, Provision of Information and Testimony and Inspection and Copying of Books. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/8210>
- FINRA Rule 8310, Sanctions for Violation of the Rules. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/8310>
- FINRA rule filing SR-FINRA-2026-014 (Rule 1210 waiting periods). <https://www.finra.org/sites/default/files/2026-06/SR-FINRA-2026-014.pdf>
- FINRA Sanction Guidelines. <https://www.finra.org/sites/default/files/Sanctions_Guidelines.pdf>
- FINRA weekly update, September 16, 2026 (Rule 3290 outside activities). <https://www.finra.org/compliance-tools/weekly-archive/09162026>
- FINRA, About FINRA. <https://www.finra.org/about>
- FINRA, Qualification Exams page. <https://www.finra.org/registration-exams-ce/qualification-exams>
- FINRA, Regulatory Notices listing (checked October 22, 2026). <https://www.finra.org/rules-guidance/notices>
- FINRA, Securities Industry Essentials (SIE) Exam page. <https://www.finra.org/registration-exams-ce/qualification-exams/securities-industry-essentials-exam>
- FINRA, SIE and Exam Restructuring FAQ. <https://www.finra.org/registration-exams-ce/qualification-exams/sie-and-exam-restructuring-faq>
- FINRA, Stock Splits. <https://www.finra.org/investors/investing/investment-products/stocks/stock-splits>
- NASD Notice to Members 05-18, Private Placements of Tenants-in-Common Interests. <https://www.finra.org/rules-guidance/notices/05-18>
- NASD Notice to Members 98-05, third market trading rules. <https://www.finra.org/rules-guidance/notices/98-05>

#### SEC rules and federal regulations

- 12 CFR Part 220, Regulation T. <https://www.ecfr.gov/current/title-12/part-220>
- 17 CFR 229.1101 (Regulation AB definitions). <https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-17?part=229&section=229.1101>
- 17 CFR 229.202, Regulation S-K Item 202, Description of registrant's securities. <https://www.ecfr.gov/current/title-17/section-229.202>
- 17 CFR 229.508, Regulation S-K Item 508 (plan of distribution). <https://www.ecfr.gov/current/title-17/section-229.508>
- 17 CFR 230.134, Rule 134, Communications not deemed a prospectus. <https://www.ecfr.gov/current/title-17/section-230.134>
- 17 CFR 230.144, Rule 144 (restricted and control securities). <https://www.ecfr.gov/current/title-17/section-230.144>
- 17 CFR 230.144A, Private resales of securities to institutions (qualified institutional buyer). <https://www.ecfr.gov/current/title-17/section-230.144A>
- 17 CFR 230.145, Rule 145, Reclassifications and mergers. <https://www.ecfr.gov/current/title-17/section-230.145>
- 17 CFR 230.147, Rule 147 (intrastate offers and sales). <https://www.ecfr.gov/current/title-17/section-230.147>
- 17 CFR 230.164, Rule 164 (post-filing free writing prospectuses). <https://www.ecfr.gov/current/title-17/section-230.164>
- 17 CFR 230.172, Rule 172 (delivery of prospectuses). <https://www.ecfr.gov/current/title-17/section-230.172>
- 17 CFR 230.415, Rule 415, Shelf registration. <https://www.ecfr.gov/current/title-17/section-230.415>
- 17 CFR 230.430, Rule 430 (prospectus before effective date). <https://www.ecfr.gov/current/title-17/section-230.430>
- 17 CFR 230.431, Rule 431 (summary prospectuses). <https://www.ecfr.gov/current/title-17/section-230.431>
- 17 CFR 230.433, Rule 433, Conditions for free writing prospectuses. <https://www.ecfr.gov/current/title-17/section-230.433>
- 17 CFR 230.501, Regulation D definitions (accredited investor). <https://www.ecfr.gov/current/title-17/section-230.501>
- 17 CFR 230.502, Regulation D general conditions. <https://www.ecfr.gov/current/title-17/section-230.502>
- 17 CFR 230.503, Form D filing. <https://www.ecfr.gov/current/title-17/section-230.503>
- 17 CFR 230.504, Regulation D small offerings exemption. <https://www.ecfr.gov/current/title-17/section-230.504>
- 17 CFR 230.506, Regulation D Rule 506 exemption. <https://www.ecfr.gov/current/title-17/section-230.506>
- 17 CFR 240.10b-10, Confirmation of transactions. <https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-17?part=240&section=240.10b-10>
- 17 CFR 240.10b-5, Employment of manipulative and deceptive devices. <https://www.ecfr.gov/current/title-17/section-240.10b-5>
- 17 CFR 240.10b5-1, Trading on the basis of material nonpublic information in insider trading cases. <https://www.ecfr.gov/current/title-17/section-240.10b5-1>
- 17 CFR 240.10b5-2, Duties of trust or confidence in misappropriation insider trading cases. <https://www.ecfr.gov/current/title-17/section-240.10b5-2>
- 17 CFR 240.15c2-12, Municipal securities disclosure (official statement). <https://www.ecfr.gov/current/title-17/section-240.15c2-12>
- 17 CFR 240.15c3-3, Customer protection: reserves and custody of securities. <https://www.ecfr.gov/current/title-17/section-240.15c3-3>
- 17 CFR 240.15c6-1, Settlement cycle (T+1). <https://www.ecfr.gov/current/title-17/section-240.15c6-1>
- 17 CFR 240.15l-1, Regulation Best Interest. <https://www.ecfr.gov/current/title-17/section-240.15l-1>
- 17 CFR 240.17a-14, Form CRS. <https://www.ecfr.gov/current/title-17/section-240.17a-14>
- 17 CFR 240.17a-3, Records to be made by brokers and dealers. <https://www.ecfr.gov/current/title-17/section-240.17a-3>
- 17 CFR 240.17a-4, Records to be preserved by brokers and dealers. <https://www.ecfr.gov/current/title-17/section-240.17a-4>
- 17 CFR 240.17f-2, Fingerprinting of securities industry personnel (eCFR). <https://www.ecfr.gov/current/title-17/section-240.17f-2>
- 17 CFR 240.3a1-1, Exemption from the definition of "Exchange" under Section 3(a)(1) of the Act. <https://www.ecfr.gov/current/title-17/section-240.3a1-1>
- 17 CFR 242.300, Regulation ATS definitions (alternative trading system). <https://www.ecfr.gov/current/title-17/section-242.300>
- 17 CFR 270.22c-1, Pricing of redeemable securities for distribution, redemption and repurchase (forward pricing). <https://www.ecfr.gov/current/title-17/section-270.22c-1>
- 17 CFR Part 248 Subpart A, Regulation S-P (privacy and safeguarding). <https://www.ecfr.gov/current/title-17/part-248/subpart-A>
- 31 CFR 1010.311, Currency transaction reports (filing obligations). <https://www.ecfr.gov/current/title-31/section-1010.311>
- 31 CFR 1023.220, Customer identification programs for broker-dealers. <https://www.ecfr.gov/current/title-31/section-1023.220>
- 31 CFR 1023.320, Suspicious activity reports by brokers or dealers. <https://www.ecfr.gov/current/title-31/section-1023.320>
- 31 CFR 501.603, Reports of blocked property. <https://www.ecfr.gov/current/title-31/section-501.603>
- 47 CFR 64.1200, Delivery restrictions (FCC telemarketing / do-not-call). <https://www.ecfr.gov/current/title-47/section-64.1200>
- Fund registration statement, mortgage-backed securities ETF (SEC EDGAR filing; issuer not named).
- Investor.gov glossary, Accrued Interest. <https://www.investor.gov/introduction-investing/investing-basics/glossary/accrued-interest>
- Investor.gov glossary, American Depositary Receipts (ADRs). <https://www.investor.gov/introduction-investing/investing-basics/glossary/american-depositary-receipts-adrs>
- Investor.gov glossary, Basis Point. <https://www.investor.gov/introduction-investing/investing-basics/glossary/basis-point>
- Investor.gov glossary, Bid Price/Ask Price. <https://www.investor.gov/introduction-investing/investing-basics/glossary/ask-price>
- Investor.gov glossary, Breakpoint Discounts or Sales Charge Discounts. <https://www.investor.gov/introduction-investing/investing-basics/glossary/breakpoint-discounts>
- Investor.gov glossary, Callable CDs. <https://www.investor.gov/introduction-investing/investing-basics/glossary/callable-cds>
- Investor.gov glossary, Callable or Redeemable Bonds. <https://www.investor.gov/introduction-investing/investing-basics/glossary/callable-or-redeemable-bonds>
- Investor.gov glossary, Certificate of Deposit. <https://www.investor.gov/introduction-investing/investing-basics/glossary/certificate-deposit>
- Investor.gov glossary, Churning. <https://www.investor.gov/introduction-investing/investing-basics/glossary/churning>
- Investor.gov glossary, Convertible Securities. <https://www.investor.gov/introduction-investing/investing-basics/glossary/convertible-securities>
- Investor.gov glossary, Credit Rating Agencies. <https://www.investor.gov/introduction-investing/investing-basics/glossary/credit-rating-agencies>
- Investor.gov glossary, Cumulative Voting. <https://www.investor.gov/introduction-investing/investing-basics/glossary/cumulative-voting>
- Investor.gov glossary, Current Yield. <https://www.investor.gov/introduction-investing/investing-basics/glossary/current-yield>
- Investor.gov glossary, Day Order. <https://www.investor.gov/introduction-investing/investing-basics/glossary/day-order>
- Investor.gov glossary, Debentures. <https://www.investor.gov/introduction-investing/investing-basics/glossary/debentures>
- Investor.gov glossary, Deferred Sales Charge. <https://www.investor.gov/introduction-investing/investing-basics/glossary/deferred-sales-charge>
- Investor.gov glossary, Discount. <https://www.investor.gov/introduction-investing/investing-basics/glossary/discount>
- Investor.gov glossary, Discount Note. <https://www.investor.gov/introduction-investing/investing-basics/glossary/discount-note>
- Investor.gov glossary, Distribution and/or Service (12b-1) Fees. <https://www.investor.gov/introduction-investing/investing-basics/glossary/distribution-andor-service-12b-1-fees>
- Investor.gov glossary, Diversification. <https://www.investor.gov/introduction-investing/investing-basics/glossary/diversification>
- Investor.gov glossary, Exchange-Traded Products (ETPs). <https://www.investor.gov/introduction-investing/investing-basics/glossary/exchange-traded-products-etps>
- Investor.gov glossary, Expense Ratio. <https://www.investor.gov/introduction-investing/investing-basics/glossary/expense-ratio>
- Investor.gov glossary, Front-End Load. <https://www.investor.gov/introduction-investing/investing-basics/glossary/front-end-load>
- Investor.gov glossary, High-yield Bond. <https://www.investor.gov/introduction-investing/investing-basics/glossary/high-yield-bond-or-junk-bond>
- Investor.gov glossary, Insider Trading. <https://www.investor.gov/introduction-investing/investing-basics/glossary/insider-trading>
- Investor.gov glossary, Investment-grade Bond. <https://www.investor.gov/introduction-investing/investing-basics/glossary/investment-grade-bond-or-high-grade-bond>
- Investor.gov glossary, Limit Orders. <https://www.investor.gov/introduction-investing/investing-basics/glossary/limit-orders>
- Investor.gov glossary, Market Manipulation. <https://www.investor.gov/introduction-investing/investing-basics/glossary/market-manipulation>
- Investor.gov glossary, Market Order. <https://www.investor.gov/introduction-investing/investing-basics/glossary/market-order>
- Investor.gov glossary, Mergers. <https://www.investor.gov/introduction-investing/investing-basics/glossary/mergers>
- Investor.gov glossary, Money Markets. <https://www.investor.gov/introduction-investing/investing-basics/glossary/money-markets>
- Investor.gov glossary, Mortgage-Backed Securities and Collateralized Mortgage Obligations. <https://www.investor.gov/introduction-investing/investing-basics/glossary/mortgage-backed-securities-and-collateralized>
- Investor.gov glossary, Mutual Fund Classes. <https://www.investor.gov/introduction-investing/investing-basics/glossary/mutual-fund-classes>
- Investor.gov glossary, Net Asset Value. <https://www.investor.gov/introduction-investing/investing-basics/glossary/net-asset-value>
- Investor.gov glossary, Premium. <https://www.investor.gov/introduction-investing/investing-basics/glossary/premium>
- Investor.gov glossary, Prepayment Risk. <https://www.investor.gov/introduction-investing/investing-basics/glossary/prepayment-risk>
- Investor.gov glossary, Primary Market. <https://www.investor.gov/introduction-investing/investing-basics/glossary/primary-market>
- Investor.gov glossary, Proxy Statements. <https://www.investor.gov/introduction-investing/investing-basics/glossary/proxy-statements>
- Investor.gov glossary, Quiet period. <https://www.investor.gov/introduction-investing/investing-basics/glossary/quiet-period>
- Investor.gov glossary, Rebalancing. <https://www.investor.gov/introduction-investing/investing-basics/glossary/rebalancing>
- Investor.gov glossary, Regulation D offerings. <https://www.investor.gov/introduction-investing/investing-basics/glossary/regulation-d-offerings>
- Investor.gov glossary, Reverse Stock Splits. <https://www.investor.gov/introduction-investing/investing-basics/glossary/reverse-stock-splits>
- Investor.gov glossary, Sales Charge or Sales Load. <https://www.investor.gov/introduction-investing/investing-basics/glossary/sales-charge-or-load>
- Investor.gov glossary, Secondary Market. <https://www.investor.gov/introduction-investing/investing-basics/glossary/secondary-market>
- Investor.gov glossary, Short Sales. <https://www.investor.gov/introduction-investing/investing-basics/glossary/short-sales>
- Investor.gov glossary, Stock Split. <https://www.investor.gov/introduction-investing/investing-basics/glossary/stock-split>
- Investor.gov glossary, Stop Order. <https://www.investor.gov/introduction-investing/investing-basics/glossary/stop-order>
- Investor.gov glossary, Surrender Charge. <https://www.investor.gov/introduction-investing/investing-basics/glossary/surrender-charge>
- Investor.gov glossary, Tender Offer. <https://www.investor.gov/introduction-investing/investing-basics/glossary/tender-offer>
- Investor.gov glossary, Treasury Securities. <https://www.investor.gov/introduction-investing/investing-basics/glossary/treasury-securities>
- Investor.gov glossary, Unit Investment Trusts (UITs). <https://www.investor.gov/introduction-investing/investing-basics/glossary/unit-investment-trusts-uits>
- Investor.gov glossary, Wrap Account. <https://www.investor.gov/introduction-investing/investing-basics/glossary/wrap-account>
- Investor.gov glossary, Zero Coupon Bond. <https://www.investor.gov/introduction-investing/investing-basics/glossary/zero-coupon-bond>
- Investor.gov Investor Bulletin, Characteristics of Mutual Funds and Exchange-Traded Funds. <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/characteristics-mutual-funds-exchange-traded-funds>
- Investor.gov Investor Bulletin, International Investing. <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/international-investing>
- Investor.gov Investor Bulletin, Mutual Fund and ETF Fees and Expenses. <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-20>
- Investor.gov Updated Investor Bulletin, Mutual Fund Classes. <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-61>
- Investor.gov, Asset Allocation and Diversification. <https://www.investor.gov/introduction-investing/getting-started/asset-allocation>
- Investor.gov, Blue Sky Laws. <https://www.investor.gov/introduction-investing/investing-basics/glossary/blue-sky-laws>
- Investor.gov, Bonds. <https://www.investor.gov/introduction-investing/investing-basics/investment-products/bonds-or-fixed-income-products/bonds>
- Investor.gov, Ex-Dividend Dates: When Are You Entitled to Stock and Cash Dividends. <https://www.investor.gov/introduction-investing/investing-basics/glossary/ex-dividend-dates-when-are-you-entitled-stock-and>
- Investor.gov, Exchange-Traded Funds (ETFs). <https://www.investor.gov/introduction-investing/investing-basics/investment-products/mutual-funds-and-exchange-traded-2>
- Investor.gov, Hedge Funds. <https://www.investor.gov/introduction-investing/investing-basics/investment-products/private-investment-funds/hedge-funds>
- Investor.gov, Investor Bulletin: Opening an Investment Advisory Account. <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-44>
- Investor.gov, Mutual Funds. <https://www.investor.gov/introduction-investing/investing-basics/investment-products/mutual-funds-and-exchange-traded-1>
- Investor.gov, Private Equity Funds. <https://www.investor.gov/introduction-investing/investing-basics/investment-products/private-investment-funds/private-equity>
- Investor.gov, Publicly Traded Closed-End Funds. <https://www.investor.gov/introduction-investing/investing-basics/investment-products/closed-end-funds/publicly-traded-closed-end-funds>
- Investor.gov, Pump and Dump Schemes. <https://www.investor.gov/protect-your-investments/fraud/types-fraud/pump-and-dump-schemes>
- Investor.gov, Real Estate Investment Trusts (REITs). <https://www.investor.gov/introduction-investing/investing-basics/investment-products/real-estate-investment-trusts-reits>
- Investor.gov, State Securities Regulators. <https://www.investor.gov/introduction-investing/investing-basics/glossary/state-securities-regulators>
- Investor.gov, Stocks. <https://www.investor.gov/introduction-investing/investing-basics/investment-products/stocks>
- Investor.gov, The Laws That Govern the Securities Industry. <https://www.investor.gov/introduction-investing/investing-basics/role-sec/laws-govern-securities-industry>
- Investor.gov, The Role of the SEC. <https://www.investor.gov/introduction-investing/investing-basics/role-sec>
- Investor.gov, Types of Orders. <https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders>
- Investor.gov, Updated Investor Bulletin: Exchange-Traded Funds (ETFs). <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-24>
- Investor.gov, Updated Investor Bulletin: Leveraged and Inverse ETFs. <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/sec-finra>
- Investor.gov, Variable Annuities. <https://www.investor.gov/introduction-investing/investing-basics/investment-products/insurance-products/variable-annuities>
- Investor.gov, What is Risk?. <https://www.investor.gov/introduction-investing/investing-basics/what-risk>
- Issuer certificate of designations, Series A Junior Participating Preferred Stock (SEC EDGAR filing; issuer not named).
- Issuer prospectus supplement, cumulative redeemable perpetual preferred shares (SEC EDGAR filing; issuer not named).
- Issuer prospectus supplement, fixed rate noncumulative perpetual preferred stock (SEC EDGAR filing; issuer not named).
- SEC Division of Trading and Markets, Clearing Agencies (registered clearing agencies). <https://www.sec.gov/about/divisions-offices/division-trading-markets/clearing-agencies>
- SEC Division of Trading and Markets, National Securities Exchanges (list of registered exchanges). <https://www.sec.gov/about/divisions-offices/division-trading-markets/national-securities-exchanges>
- SEC Division of Trading and Markets, Transfer Agents. <https://www.sec.gov/about/divisions-offices/division-trading-markets/transfer-agents>
- SEC EDGAR, mutual fund prospectus (Form 497), January 3, 2025 (SEC EDGAR filing; issuer not named).
- SEC EDGAR, Statement of Additional Information (Form 497) for a deferred variable annuity separate account, May 1, 2022 (SEC EDGAR filing; issuer not named).
- SEC fact sheet, Reducing Risk in Clearance and Settlement (Release 34-96930). <https://www.sec.gov/files/34-96930-fact-sheet_0.pdf>
- SEC fact sheet, Regulation S-P amendments (Release 34-100155). <https://www.sec.gov/files/34-100155-fact-sheet.pdf>
- SEC Form N-4. <https://www.sec.gov/files/formn-4.pdf>
- SEC Investor Bulletin, Hedge Funds (PDF). <https://www.sec.gov/investor/alerts/ib_hedgefunds.pdf>
- SEC Investor Bulletin, Municipal Bonds: Understanding Credit Risk. <https://www.sec.gov/investor/alerts/municipalbondsbulletin.pdf>
- SEC Investor Bulletin: Investing in an IPO (PDF). <https://www.sec.gov/files/ipo-investorbulletin.pdf>
- SEC notice of filing, SR-FINRA-2026-014 (Release 34-105885). <https://www.sec.gov/files/rules/sro/finra/2026/34-105885.pdf>
- SEC Office of Investor Education and Advocacy, Investor Bulletin: American Depositary Receipts (August 2012). <https://www.sec.gov/investor/alerts/adr-bulletin.pdf>
- SEC Office of Investor Education and Advocacy, Investor Bulletin: What Are Corporate Bonds?. <https://www.sec.gov/files/ib_corporatebonds.pdf>
- SEC Rule 9b-1, Options disclosure document (17 CFR 240.9b-1). <https://www.ecfr.gov/current/title-17/section-240.9b-1>
- SEC Spotlight on Proxy Matters, The Mechanics of Voting. <https://www.sec.gov/spotlight/proxymatters/voting_mechanics.shtml>
- SEC Staff Accounting Bulletin No. 99, Materiality (1999). <https://www.sec.gov/interps/account/sab99.htm>
- SEC Staff Report, Implications of the Growth of Hedge Funds (September 2003). <https://www.sec.gov/news/studies/hedgefunds0903.pdf>
- SEC, About the SEC. <https://www.sec.gov/about>
- SEC, Beginners' Guide to Financial Statements. <https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements>
- SEC, Budget and Performance. <https://www.sec.gov/about/budget-performance>
- SEC, Key Points About Regulation SHO. <https://www.sec.gov/investor/pubs/regsho.htm>
- SEC, Mission (About the SEC). <https://www.sec.gov/about/mission>
- SEC/Investor.gov, New "T+1" Settlement Cycle: What Investors Need to Know (Investor Bulletin). <https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/new-t1-settlement-cycle-what-investors-need-know-investor-bulletin>
- SEC: Rule 144 selling restricted and control securities. <https://www.sec.gov/about/reports-publications/investorpubsrule144>

#### Municipal Securities Rulemaking Board

- MSRB Glossary of Municipal Securities Terms, Third Edition (August 2013). <https://www.msrb.org/Glossary/Definition/GENERAL-OBLIGATION-BOND-GO>
- MSRB Notice 2026-04 (Rule G-20 gift limit). <https://www.msrb.org/sites/default/files/2026-05/MSRB%20Notice%202026-04.pdf>
- MSRB Rule D-12, Municipal Fund Security (with interpretive guidance). <https://www.msrb.org/Rules-and-Interpretations/MSRB-Rules/Definitional/Rule-D-12>
- MSRB Rule G-11, Primary Offering Practices. <https://www.msrb.org/Rules-and-Interpretations/MSRB-Rules/General/Rule-G-11>
- MSRB Rule G-15, Confirmation, Clearance, Settlement and Other Uniform Practice Requirements. <https://www.msrb.org/Rules-and-Interpretations/MSRB-Rules/General/Rule-G-15>
- MSRB Rule G-17, Conduct of Municipal Securities and Municipal Advisory Activities. <https://www.msrb.org/Rules-and-Interpretations/MSRB-Rules/General/Rule-G-17>
- MSRB Rule G-20, Gifts, Gratuities, Non-Cash Compensation and Expenses of Issuance. <https://www.msrb.org/Rules-and-Interpretations/MSRB-Rules/General/Rule-G-20>
- MSRB Rule G-32, Disclosures in connection with primary offerings. <https://www.msrb.org/Rules-and-Interpretations/MSRB-Rules/General/Rule-G-32>
- MSRB Rule G-34, CUSIP numbers, new issue and market information. <https://www.msrb.org/Rules-and-Interpretations/MSRB-Rules/General/Rule-G-34>
- MSRB Rule G-37, Political Contributions and Prohibitions on Municipal Securities Business. <https://www.msrb.org/Rules-and-Interpretations/MSRB-Rules/General/Rule-G-37>
- MSRB Rule G-42, Duties of Non-Solicitor Municipal Advisors. <https://www.msrb.org/Rules-and-Interpretations/MSRB-Rules/General/Rule-G-42>
- MSRB Rule G-45, Reporting of Information on Municipal Fund Securities. <https://www.msrb.org/Rules-and-Interpretations/MSRB-Rules/General/Rule-G-45>
- MSRB, 529 Plan Basics. <https://www.msrb.org/529-Plan-Basics>
- MSRB, About the Municipal Securities Rulemaking Board. <https://www.msrb.org/About-Municipal-Securities-Rulemaking-Board>
- MSRB, Customer Protection Obligations Relating to the Marketing of 529 College Savings Plans. <https://www.msrb.org/Customer-Protection-Obligations-Relating-Marketing-529-College-Savings-Plans>
- MSRB, Municipal Bond Basics. <https://www.msrb.org/Municipal-Bond-Basics>

#### Internal Revenue Service and U.S. Treasury

- IRS news release IR-2025-111, 401(k) limit increases to $24,500 for 2026, IRA limit increases to $7,500. <https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500>
- IRS Publication 575 (2025), Pension and Annuity Income. <https://www.irs.gov/publications/p575>
- IRS Publication 590-A, Contributions to Individual Retirement Arrangements (IRAs). <https://www.irs.gov/publications/p590a>
- IRS Publication 590-B, Distributions from Individual Retirement Arrangements (IRAs). <https://www.irs.gov/publications/p590b>
- IRS Publication 970 (2025), Tax Benefits for Education. <https://www.irs.gov/publications/p970>
- IRS Topic No. 404, Dividends. <https://www.irs.gov/taxtopics/tc404>
- IRS Topic No. 409, Capital Gains and Losses. <https://www.irs.gov/taxtopics/tc409>
- IRS Topic No. 703, Basis of Assets. <https://www.irs.gov/taxtopics/tc703>
- IRS, 401(k) Plan Overview. <https://www.irs.gov/retirement-plans/plan-participant-employee/401k-resource-guide-plan-participants-401k-plan-overview>
- IRS, 529 plans: Questions and answers. <https://www.irs.gov/newsroom/529-plans-questions-and-answers>
- IRS, ABLE accounts: tax benefit for people with disabilities. <https://www.irs.gov/government-entities/federal-state-local-governments/able-accounts-tax-benefit-for-people-with-disabilities>
- IRS, Abusive trust tax evasion schemes - Questions and answers. <https://www.irs.gov/businesses/small-businesses-self-employed/abusive-trust-tax-evasion-schemes-questions-and-answers>
- IRS, IRC 403(b) Tax-Sheltered Annuity Plans. <https://www.irs.gov/retirement-plans/irc-403b-tax-sheltered-annuity-plans>
- IRS, Retirement topics: IRA contribution limits. <https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-ira-contribution-limits>
- IRS, Retirement topics: Required minimum distributions (RMDs). <https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-required-minimum-distributions-rmds>
- IRS, The Agency, its Mission and Statutory Authority. <https://www.irs.gov/about-irs/the-agency-its-mission-and-statutory-authority>
- OFAC FAQ 91, What lists does OFAC maintain?. <https://ofac.treasury.gov/faqs/91>
- OFAC, Sanctions List Service. <https://ofac.treasury.gov/sanctions-list-service>
- TreasuryDirect, How Auctions Work. <https://www.treasurydirect.gov/auctions/how-auctions-work/>
- TreasuryDirect, STRIPS. <https://www.treasurydirect.gov/marketable-securities/strips/>
- TreasuryDirect, Treasury Bills. <https://www.treasurydirect.gov/marketable-securities/treasury-bills/>
- TreasuryDirect, Treasury Bonds. <https://www.treasurydirect.gov/marketable-securities/treasury-bonds/>
- TreasuryDirect, Treasury Inflation-Protected Securities (TIPS). <https://www.treasurydirect.gov/marketable-securities/tips/>
- TreasuryDirect, Treasury Notes. <https://www.treasurydirect.gov/marketable-securities/treasury-notes/>
- TreasuryDirect, Understanding Pricing and Interest Rates. <https://www.treasurydirect.gov/marketable-securities/understanding-pricing/>
- U.S. Department of the Treasury, Role of the Treasury. <https://home.treasury.gov/about/general-information/role-of-the-treasury>

#### Other federal and statutory sources

- 15 U.S.C. 77b, Securities Act Section 2, Definitions. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2A-subchapI-sec77b.htm>
- 15 U.S.C. 77c, Securities Act of 1933 Section 3 (exempted securities). <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2A-subchapI-sec77c.htm>
- 15 U.S.C. 77d, Securities Act of 1933 Section 4 (exempted transactions). <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2A-subchapI-sec77d.htm>
- 15 U.S.C. 77e, Securities Act of 1933 Section 5 (prohibitions before registration). <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2A-subchapI-sec77e.htm>
- 15 U.S.C. 77h, Securities Act of 1933 Section 8, Taking effect of registration statements. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2A-subchapI-sec77h.htm>
- 15 U.S.C. 77j, Securities Act of 1933 Section 10 (information required in prospectus). <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2A-subchapI-sec77j.htm>
- 15 U.S.C. 77ooo, Trust Indenture Act Section 315, Duties and responsibility of the trustee. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2A-subchapIII-sec77ooo.htm>
- 15 U.S.C. 77r, Securities Act of 1933 Section 18, Covered securities. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2A-subchapI-sec77r.htm>
- 15 U.S.C. 77w, Securities Act Section 23, Unlawful representations. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2A-subchapI-sec77w.htm>
- 15 U.S.C. 78c, Securities Exchange Act of 1934 Section 3. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2B-sec78c.htm>
- 15 U.S.C. 78ccc, SIPA Section 3, Securities Investor Protection Corporation (membership). <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2B-1-sec78ccc.htm>
- 15 U.S.C. 78ff, Penalties. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2B-sec78ff.htm>
- 15 U.S.C. 78i, Manipulation of security prices. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2B-sec78i.htm>
- 15 U.S.C. 78o, Registration and regulation of brokers and dealers. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2B-sec78o.htm>
- 15 U.S.C. 78o-4, Securities Exchange Act Section 15B, Municipal securities. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2B-sec78o-4.htm>
- 15 U.S.C. 78t-1, Liability to contemporaneous traders for insider trading. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2B-sec78t-1.htm>
- 15 U.S.C. 78u-1, Civil penalties for insider trading. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2B-sec78u-1.htm>
- 15 U.S.C. 80a-17, Investment Company Act Section 17, Transactions of certain affiliated persons and underwriters. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2D-subchapI-sec80a-17.htm>
- 15 U.S.C. 80a-22, Investment Company Act Section 22, Distribution, redemption, and repurchase of redeemable securities. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2D-subchapI-sec80a-22.htm>
- 15 U.S.C. 80a-4, Investment Company Act Section 4, Classification of investment companies. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2D-subchapI-sec80a-4.htm>
- 15 U.S.C. 80a-5, Investment Company Act Section 5, Subclassification of management companies. <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2D-subchapI-sec80a-5.htm>
- 15 U.S.C. 80b-2, Investment Advisers Act Section 202, Definitions (investment adviser). <https://www.govinfo.gov/content/pkg/USCODE-2023-title15/html/USCODE-2023-title15-chap2D-subchapII-sec80b-2.htm>
- 26 U.S.C. 103, Interest on State and local bonds. <https://www.govinfo.gov/content/pkg/USCODE-2023-title26/html/USCODE-2023-title26-subtitleA-chap1-subchapB-partIII-sec103.htm>
- 26 U.S.C. 857, Taxation of real estate investment trusts. <https://www.govinfo.gov/content/pkg/USCODE-2023-title26/html/USCODE-2023-title26-subtitleA-chap1-subchapM-partII-sec857.htm>
- BEA news release, Composite Indexes of Leading, Coincident, and Lagging Indicators. <https://fraser.stlouisfed.org/files/docs/publications/bea/newsreleases/bea_newsreleases_19800630.pdf>
- BEA, Glossary: National Income and Product Accounts. <https://www.bea.gov/resources/methodologies/nipa-handbook/pdf/glossary.pdf>
- BEA, U.S. international transactions. <https://www.bea.gov/data/intl-trade-investment/international-transactions>
- BEA, What to know about GDP. <https://www.bea.gov/resources/learning-center/what-to-know-gdp>
- BEA, What to know: Prices and inflation. <https://www.bea.gov/resources/learning-center/what-to-know-prices-inflation>
- Cleveland Fed, Consumer Price Data and Measures Explained. <https://www.clevelandfed.org/center-for-inflation-research/consumer-price-data>
- Dallas Fed, Are trade deficits good or bad, and can tariffs reduce them? (2025). <https://www.dallasfed.org/research/economics/2025/0904>
- FDIC, Understanding Deposit Insurance. <https://www.fdic.gov/resources/deposit-insurance/understanding-deposit-insurance>
- Federal Reserve Bank of New York, Repo and Reverse Repo Agreements. <https://www.newyorkfed.org/markets/domestic-market-operations/monetary-policy-implementation/repo-reverse-repo-agreements>
- Federal Reserve Bank of Richmond, Instruments of the Money Market, Ch. 1 The Money Market. <https://www.richmondfed.org/-/media/richmondfedorg/publications/research/special_reports/instruments_of_the_money_market/pdf/chapter_01.pdf>
- Federal Reserve Bank of Richmond, Instruments of the Money Market, Ch. 10 Bankers Acceptances. <https://www.richmondfed.org/-/media/richmondfedorg/publications/research/special_reports/instruments_of_the_money_market/pdf/chapter_10.pdf>
- Federal Reserve Bank of Richmond, Instruments of the Money Market, Ch. 4 Large Negotiable CDs. <https://www.richmondfed.org/-/media/richmondfedorg/publications/research/special_reports/instruments_of_the_money_market/pdf/chapter_04.pdf>
- Federal Reserve Board FAQ, What is the difference between monetary policy and fiscal policy. <https://www.federalreserve.gov/faqs/money_12855.htm>
- Federal Reserve Board, About Commercial Paper. <https://www.federalreserve.gov/releases/cp/about.htm>
- Federal Reserve Board, Designated Financial Market Utilities. <https://www.federalreserve.gov/paymentsystems/designated_fmu_about.htm>
- Federal Reserve Board, Federal Open Market Committee. <https://www.federalreserve.gov/monetarypolicy/fomc.htm>
- Federal Reserve Board, H.10 Foreign exchange rates release. <https://www.federalreserve.gov/releases/h10/current/>
- Federal Reserve Board, Open Market Operations. <https://www.federalreserve.gov/monetarypolicy/openmarket.htm>
- Federal Reserve Board, Reserve requirements. <https://www.federalreserve.gov/monetarypolicy/reservereq.htm>
- Federal Reserve Board, The discount rate (discount window). <https://www.federalreserve.gov/monetarypolicy/discountrate.htm>
- Federal Reserve Board, Who We Are (the Fed explained). <https://www.federalreserve.gov/aboutthefed/fedexplained/who-we-are.htm>
- Federal Reserve, Purposes and Functions, Section 3: Conducting Monetary Policy. <https://www.federalreserve.gov/aboutthefed/files/pf_3.pdf>
- FinCEN, Frequently Asked Questions Regarding the FinCEN Currency Transaction Report (CTR). <https://www.fincen.gov/resources/frequently-asked-questions-regarding-fincen-currency-transaction-report-ctr>
- FinCEN, History of Anti-Money Laundering Laws. <https://www.fincen.gov/history-anti-money-laundering-laws>
- FinCEN, SAR Frequently Asked Questions (October 2025). <https://www.fincen.gov/system/files/2025-10/SAR-FAQs-October-2025.pdf>
- FINRA, SIE Content Outline (2024 edition, superseded). <https://www.finra.org/sites/default/files/SIE_Content_Outline.pdf>
- FINRA, SIE Content Outline (October 2025). <https://www.finra.org/sites/default/files/2025-10/SIE_Content_Outline.pdf>
- FOMC Statement on Longer-Run Goals and Monetary Policy Strategy. <https://www.federalreserve.gov/monetarypolicy/files/FOMC_LongerRunGoals.pdf>
- Richmond Fed Econ Focus Q3 2024, Economic History: Milton Friedman, Dissenter. <https://www.richmondfed.org/publications/research/econ_focus/2024/q3_economic_history>
- Richmond Fed Economic Brief 26-07, Business Cycles (2026). <https://www.richmondfed.org/publications/research/economic_brief/2026/eb_26-07>
- SIPC, What SIPC Protects. <https://www.sipc.org/for-investors/what-sipc-protects>

<!-- SOURCES:END -->

:::

# Figure Credits {.runon}

<!-- FIGURE-CREDITS:BEGIN -->

Every figure in this book is an original illustration made for it by the author.

| Figure | Credit |
|---|---|
| F1. The regulator map | Original illustration by the author |
| F2. In the primary market the issuer raises money | Original illustration by the author |
| F3. How a syndicate and a selling group move a new issue from the issuer to investors | Original illustration by the author |
| F4. Order of payment when a corporation is liquidated, from secured creditors down to common stockholders | Original illustration by the author |
| F5. The price-yield seesaw | Original illustration by the author |
| F6. Where nominal yield, current yield, YTM and YTC sit for discount, par and premium bonds | Original illustration by the author |
| F7. Profit and loss at expiration for the four basic option positions | Original illustration by the author |
| F8. Dividend dates under T+1 | Original illustration by the author |
| F9. The three stages of money laundering | Original illustration by the author |
| F10. Filing deadlines for Form U4 amendments, Form U5 and Rule 4530 reports | Original illustration by the author |

<!-- FIGURE-CREDITS:END -->

# About the Author {.runon}

Elliot Mayfield is also the author of *PSI National Real Estate License Exam Prep*. This guide follows the same approach as that book: start from what the exam's publisher says it covers, check each fact against the rule or regulator that sets it, write every question fresh, and say plainly when a number is in the middle of changing. The goal is a book you can study from with confidence and then set aside once you have passed.
