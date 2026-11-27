# Exam lane allocation (scaffold 2026-11-17; anchors filled 2026-11-17)

Three practice exams x six domains = **18 lanes**, 300 items. Each lane drafts
ONE domain of ONE exam, numbered in its final range (`qa/domain_mix.py`
SECTION_RANGE). §3 gives each lane its anchors (and, for shared anchors, its
fact slice); §4 says which lane owns each fact that
more than one chapter teaches. Chapter items' keyed facts are listed in
`exam-briefs/banned-targets-chapters.md`.

## 1. Lanes

| Lane | File | Questions | Domain | Items | Name pool |
|---|---|---|---|---|---|
| E1-d1 | `drafts/exam1-d1.md` | Q1-16 | d1 Preliminary Work with Taxpayer Data | 16 | A |
| E1-d2 | `drafts/exam1-d2.md` | Q17-36 | d2 Income and Assets | 20 | B |
| E1-d3 | `drafts/exam1-d3.md` | Q37-56 | d3 Deductions and Credits | 20 | C |
| E1-d4 | `drafts/exam1-d4.md` | Q57-74 | d4 Taxation | 18 | D-E |
| E1-d5 | `drafts/exam1-d5.md` | Q75-87 | d5 Advising the Individual Taxpayer | 13 | F |
| E1-d6 | `drafts/exam1-d6.md` | Q88-100 | d6 Specialized Returns for Individuals | 13 | G-H |
| E2-d1 | `drafts/exam2-d1.md` | Q1-16 | d1 | 16 | I |
| E2-d2 | `drafts/exam2-d2.md` | Q17-36 | d2 | 20 | J |
| E2-d3 | `drafts/exam2-d3.md` | Q37-56 | d3 | 20 | K |
| E2-d4 | `drafts/exam2-d4.md` | Q57-74 | d4 | 18 | L-M |
| E2-d5 | `drafts/exam2-d5.md` | Q75-87 | d5 | 13 | N |
| E2-d6 | `drafts/exam2-d6.md` | Q88-100 | d6 | 13 | O-P |
| E3-d1 | `drafts/exam3-d1.md` | Q1-16 | d1 | 16 | Q |
| E3-d2 | `drafts/exam3-d2.md` | Q17-36 | d2 | 20 | R |
| E3-d3 | `drafts/exam3-d3.md` | Q37-56 | d3 | 20 | S |
| E3-d4 | `drafts/exam3-d4.md` | Q57-74 | d4 | 18 | T-U |
| E3-d5 | `drafts/exam3-d5.md` | Q75-87 | d5 | 13 | V-W |
| E3-d6 | `drafts/exam3-d6.md` | Q88-100 | d6 | 13 | X-Z |

Merged by `tools/merge_exam.py --exam N` into `manuscript/14-…`, `15-…`, `16-…`.
Names are first-name initials; surnames free but distinctive; never a name from
the chapters or ITEM-FORMAT's reserved example.

## 2. Outline-code quotas per lane (same in all three exams)

PSI publishes no weights inside a domain, so these quotas are the book's
proposal: roughly proportional to the number of PSI outline lines under each
code (PLAN.md §3), at least 1 per code.

| Domain | Code quotas | Lane total |
|---|---|---|
| d1 | 1.1 2 · 1.2 2 · 1.3 2 · 1.4 2 · 1.5 3 · 1.6 2 · 1.7 1 · 1.8 1 · 1.9 1 | 16 |
| d2 | 2.1 2 · 2.2 2 · 2.3 2 · 2.4 1 · 2.5 1 · 2.6 3 · 2.7 1 · 2.8 2 · 2.9 2 · 2.10 2 · 2.11 2 | 20 |
| d3 | 3.1 2 · 3.2 2 · 3.3 3 · 3.4 3 · 3.5 1 · 3.6 3 · 3.7 2 · 3.8 2 · 3.9 2 | 20 |
| d4 | 4.1 3 · 4.2 3 · 4.3 2 · 4.4 1 · 4.5 4 · 4.6 2 · 4.7 3 | 18 |
| d5 | 5.1 2 · 5.2 3 · 5.3 2 · 5.4 2 · 5.5 2 · 5.6 2 | 13 |
| d6 | 6.1 4 · 6.2 2 · 6.3 4 · 6.4 3 | 13 |

Format quotas per lane: 16 → 10 direct / 4 incomplete / 2 except; 20 → 12 / 5
/ 3; 18 → 11 / 4 / 3; 13 → 8 / 3 / 2. Computation items: at least 4 per d2,
d3 and d4 lane, at least 2 per d1, d5 and d6 lane.

Temporary-law codes (3.4, and the SALT cap in 3.2): across the three exams,
key each of tips, overtime, car-loan interest and the senior deduction at least
once, and every such stem says "for 2026".

## 3. Anchor split (filled 2026-11-17, after Ch2-Ch13 approval)

All 144 teaching anchors in Ch2-Ch13 (143 with chapter items, plus
`ch08-schedule-1a-overview`, which has none) are dealt below. Where a code has at
least three anchors, each anchor belongs to exactly ONE lane. Where a code has
fewer (1.1, 1.2, 1.3, 1.6, 1.7, 1.8, 1.9, 2.4, 2.7, 3.2, 3.7, 3.8, 4.3, 4.4,
5.3, 5.6, 6.2), or where one anchor is too thin to carry a lane's quota alone
(2.1 fringe benefits, 4.2 AMT structure), the anchor is shared and each lane's
**slice** is written after "keys:". A lane keys ONLY the facts in its slice.
Facts that more than one chapter teaches are settled in §4 (ownership), and §4
overrides any slice.

How to read a line: `code` `anchor` heading, then keys / do-not-key notes.
"Key" means the fact your correct option states. A fact you do not own may
still appear in a stem as given information or as a wrong option's idea.
Never key a value that KEY-FACTS-2026 §10 or GAPS.md lists as not final (for
example the premium tax credit's 100-400 percent band and contribution
percentages, the EITC lookup-table amounts, the 529 K-12 cap's effective year,
the §68 IRS worksheet), or a value the chapters never print (the household
cash-wage threshold), and never print a pre-2026 dollar figure.

### E1-d1 (Q1-16)

- 1.1 `ch02-taxpayer-data` — keys: the IP PIN (six digits, IRS-issued, blocks any other return under that SSN, a return without the current PIN will not go through); the ITIN (requested on Form W-7, federal tax purposes only, no Social Security or work-status effect, may expire after 3 consecutive years off a return)
- 1.2 `ch02-residency` — keys: the green card and substantial presence tests make an alien a resident (either one is enough); a resident files Form 1040 and a nonresident files Form 1040-NR. Worldwide taxation belongs to E3-d1 (§4); the nonresident due date (June 15 with no wages subject to withholding, April 15 with them; OWNER, §4)
- 1.3 `ch02-filing-requirement` — keys: the single and head-of-household thresholds under and over 65; age raises the threshold but blindness does not; excluded home-sale gain and excluded foreign earned income are added back for the gross-income test
- 1.4 `ch02-head-of-household` Head of household (considered unmarried: spouse out of the home the last 6 months; more than half the cost of keeping up the home and what counts as upkeep; qualifying persons, including a dependent parent in her own home; an unrelated household member does not qualify)
- 1.5 `ch03-qualifying-relative` The qualifying relative (relationship list or all-year household member, the $5,300 gross income test, the over-half support test and its arithmetic, multiple support agreements: OWNER of all qualifying-relative limits, §4)
- 1.6 `ch03-return-flow` — keys: the order of the return (total income, adjustments, AGI, deductions, taxable income, tax, credits, payments); classifying an item as an adjustment to income or a deduction from AGI. Never key a dollar amount from this anchor
- 1.7 `ch03-fbar-8938` — keys: the FBAR trigger only: all foreign accounts added together exceed $10,000 on any day (the aggregation arithmetic). Due date, filing method, signature authority and penalties are E1-d6's; Form 8938 is E2-d1's and E2-d6's
- 1.8 `ch03-kiddie-tax` — keys: which children the kiddie tax reaches (under 18; 18 with earned income not over half of own support; full-time student 19-23 likewise; living parent; no joint return)
- 1.9 `ch03-premium-tax-credit` — keys: family size (the taxpayer, a spouse on a joint return and every dependent claimed; a non-dependent adult child is not counted)

### E1-d2 (Q17-36)

- 2.1 `ch04-fringe-benefits` — keys: qualified transportation fringes ($340 a month for transit and vanpool combined and a separate $340 for parking, excess is wages); meals on the premises for the employer's convenience; lodging only as a condition of employment on the premises; the section 132 categories (no-additional-cost, discount, working condition, de minimis)
- 2.2 `ch04-dividends` Dividends and fund distributions (qualified-dividend holding period: more than 60 days in the 121-day window; capital gain distributions always long-term; nondividend distributions cut basis, then gain; constructive dividends). Do NOT key the 0 percent band (E2-d4)
- 2.3 `ch04-gambling` Gambling winnings (taxable with or without Form W-2G, other income on Schedule 1). The 90 percent loss deduction belongs to E3-d3 (§4)
- 2.3 `ch04-canceled-debt` Canceled debt (Form 1099-C, the insolvency computation at fair market value, Form 982, the main-home exclusion's end for 2026 workouts, student loans discharged for death or disability)
- 2.4 `ch04-foreign-income` — keys: who qualifies for the foreign earned income exclusion (foreign tax home plus bona fide residence for an entire tax year or 330 full days in 12 consecutive months); what is foreign earned income (not a pension, not U.S. government pay). OWNER of FEIE qualification (§4)
- 2.5 `ch04-information-returns` — keys: the Form 1099-K rule (more than 200 transactions AND more than $20,000; OWNER, §4); a wrong Form 1099 is fixed by a corrected form from the payer. The $2,000 Form 1099-NEC trigger and "income is taxable without a form" belong to E1-d5
- 2.6 `ch05-distributions-basis` IRA basis and Form 8606 (the pro-rata nontaxable share, basis tracking)
- 2.6 `ch05-early-distributions` The 10 percent additional tax and its IRA exceptions (education, first home, birth or adoption, disability and the others the section lists). Do NOT key the separation-from-service-at-55 rule (E1-d5)
- 2.7 `ch05-social-security` — keys: provisional income (modified AGI plus half the benefits, tax-exempt interest included) and the taxable amount for single, head of household and other non-joint filers ($25,000 / $34,000)
- 2.8 `ch06-gift-basis` Property received as a gift (carryover basis, the lower-value rule for losses, the no-gain-no-loss zone). OWNER of gift-basis computations (§4)
- 2.9 `ch06-holding-period` — keys: the holding-period count (day after the trade date through the sale's trade date; settlement date irrelevant; more than 1 year). OWNER of holding-period counting (§4); capital-asset classification belongs to E1-d5
- 2.9 `ch06-capital-netting` Netting gains and losses, the $3,000 / $1,500 limit and the carryover with its character. OWNER of capital-loss limit and carryover arithmetic (§4)
- 2.10 `ch06-home-sale` — keys: the ownership and use tests (2 of the 5 years, not the same 2 years, not continuous); $250,000 / $500,000 and the joint-return conditions (either owns, both use); nonqualified use after 2008; Form 1099-S. The reduced exclusion, the once-every-2-years rule and the surviving-spouse window belong to E3-d5 (§4)
- 2.11 `ch05-ira-deduction` Deductible traditional IRA contributions (2026 $7,500 limit and $1,100 catch-up, the active-participant phase-outs, the spousal IRA, what counts as compensation, the April 15 deadline that an extension does not move). OWNER of the IRA contribution limit (§4)

### E1-d3 (Q37-56)

- 3.1 `ch07-aged-blind` Additional amounts for age 65 and blindness ($1,650 married or surviving spouse, $2,050 unmarried; OWNER, §4)
- 3.2 `ch07-medical` — keys: the 7.5 percent floor arithmetic, insurance reimbursements in the same year subtracted first; what counts (prescribed drugs and insulin, after-tax premiums including Medicare Part B and D, eyeglasses, hearing aids) and what does not (nonprescription items, vitamins, pretax-cafeteria premiums)
- 3.2 `ch07-salt` — keys: the 2026 joint-return phase-down ($40,400 reduced by 30 percent of modified AGI over $505,000, not below $10,000); the stem says "for 2026"
- 3.3 `ch07-mortgage-interest` Home mortgage interest (acquisition debt and the $750,000 / $375,000 limit with proration, pre-December 16, 2017 debt, home equity tracing, points on a refinance spread over the loan, qualified residences: main home plus one, mortgage insurance premiums)
- 3.3 `ch07-casualty` Casualty and theft losses (declared-disaster requirement for personal-use property, $100 per casualty and 10 percent of AGI, timely insurance claim, year of discovery for theft)
- 3.4 `ch08-tips` No tax on tips (qualified tips, listed tipped occupations, $25,000 cap, phase-out, self-employed tips limited to net income)
- 3.4 `ch08-schedule-1a-overview` Where the Schedule 1-A deductions fit — keys: they are not itemized deductions and are taken with the standard deduction; they do not reduce AGI; they apply for 2025 through 2028 only; the SSN requirement. The joint-return requirement belongs to E3-d5 (§4)
- 3.5 `ch08-qbi-basics` — keys: the 20 percent computation below the threshold, limited to 20 percent of taxable income minus net capital gain (taxable income figured before the QBI deduction); the deduction does not reduce AGI. What is excluded from QBI belongs to E2-d2 (§4)
- 3.6 `ch09-child-tax-credit` The child tax credit and the credit for other dependents ($2,200 per child under 17 with a valid SSN, $500 for other dependents, $50 per $1,000 rounded up above $400,000 / $200,000). OWNER of the CTC and ODC amounts (§4)
- 3.7 `ch09-eitc-eligibility` — keys: the no-qualifying-child tests (U.S. home over half the year, age 25 through 64, not a dependent); the $12,200 investment-income cliff and what counts toward it
- 3.8 `ch09-education-credits` — keys: the AOTC computation (100 percent of the first $2,000 plus 25 percent of the next $2,000); the AOTC student tests (half-time in one period, first 4 years, no more than 4 prior claims, no felony drug conviction); required course materials count for the AOTC
- 3.9 `ch09-savers-credit` The saver's credit (rate tiers by AGI and filing status, who is ineligible: under 18, full-time student, someone's dependent; employer-plan participation does not bar it)

### E1-d4 (Q57-74)

- 4.1 `ch10-tax-brackets` The 2026 rate schedules (ordinary tax for every filing status, marginal rate, the 37 percent start on a separate return, P.L. 119-21 made the seven rates permanent). OWNER of all ordinary-bracket computations (§4)
- 4.2 `ch10-amt-structure` — keys: the 2026 exemption amounts and the 50-cents-per-dollar phase-out (thresholds and the AMTI at which the exemption is gone)
- 4.3 `ch10-niit` — keys: 3.8 percent of the smaller of net investment income or MAGI over the threshold; the unindexed thresholds by filing status (qualifying surviving spouse $250,000). What is and is not net investment income belongs to E3-d4
- 4.4 `ch10-ird` — keys: what is IRD (final pay or commissions paid after death, uncollected fees of a cash-method decedent, accrued savings-bond interest not elected onto the final return, an untaxed IRA balance) and what is not (an heir's own gain on inherited stock)
- 4.5 `ch11-se-tax-basics` How self-employment tax works (92.35 percent, 12.4 + 2.9 percent, the $400 floor for the tax, each spouse figured separately, the one-half deduction excludes Additional Medicare Tax; OWNER of the half-SE-tax arithmetic, §4)
- 4.5 `ch11-military` Military pay and employment taxes (differential wage payments: income tax only; military retirement pay withheld on like wages)
- 4.6 `ch11-household-employees` Household employees (who is one; Schedule H with Form 1040, not Schedule SE; income tax withheld only by agreement; the 7.65 percent employee share). Never key the cash-wage threshold amount (not printed in the book or cached)
- 4.7 `ch11-underpayment-penalty` — keys: filing and paying in full by January 31, 2027 replaces the fourth installment (March 1, 2027 for a farmer or fisherman); the amended-estimate worksheet percentages (50 / 75 / 100); how the penalty is figured (underpayment rate, per installment, until paid or April 15, earliest installment first, a refund does not erase it); the waivers. Installment due dates, withholding-treated-as-even and the annualized method belong to d5 lanes (§4)

### E1-d5 (Q75-87)

- 5.1 `ch12-reporting-obligations` Information returns the client must file (the $2,000 Form 1099-NEC trigger for business payments made after 2025, personal payments never trigger it, the same trigger for backup withholding; income is reportable with or without a form: OWNER of both, §4). The Form 1099-K rule belongs to E1-d2
- 5.2 `ch12-character-timing` Character and timing (capital vs ordinary property: OWNER of the capital-asset classification, §4; harvesting gain into the 0 percent band and the room arithmetic; deferring a sale into January; harvesting losses). Do NOT key holding-period counting (E1-d2), the band amounts themselves (E2-d4) or the 28 / 25 percent rates (E2-d2)
- 5.3 `ch12-529-plans` — keys: a distribution is tax free up to the beneficiary's qualified expenses (K-12 tuition is a qualified category); a nonqualified distribution taxes only the uncovered share of the earnings, plus the 10 percent additional tax. Never key the K-12 dollar cap: its effective year is on the KEY-FACTS-2026 §10 GAP list (item 7)
- 5.4 `ch12-retirement-planning` Retirement planning (2026 deferral limit $24,500, catch-up $8,000 and $11,250 at ages 60-63: OWNER, §4; the separation-from-service-at-55 exception for plans but not IRAs: OWNER, §4; substantially equal periodic payments; the annuity exclusion ratio; beneficiaries who may use life-expectancy payments: OWNER, §4). The IRA limit (E1-d2) and the Roth phase-out (E2-d2) are not keyed here
- 5.5 `ch12-innocent-injured` Innocent spouse and injured spouse (Form 8857 and its three kinds of relief, the 2-year election window after collection begins, Form 8379 for a joint refund taken for one spouse's debt, joint and several liability on a joint return: OWNER of all of these, §4)
- 5.6 `ch12-amended-refunds` — keys: the refund-claim deadline (later of 3 years from filing or 2 years from payment; a return filed early is treated as filed on the due date) and the look-back limits on the amount refundable. OWNER of the refund-claim deadline (§4)

### E1-d6 (Q88-100)

- 6.1 `ch13-gross-estate` What goes into the gross estate (life insurance the decedent owned or held incidents of ownership in; the 3-year rule for a policy given away; joint tenancy with a spouse at one-half and with others by contribution; an IRA owned at death; date-of-death value unless alternate valuation is elected; special-use valuation and its $1,460,000 cap). OWNER of life insurance and IRAs in the gross estate (§4)
- 6.2 `ch13-form-706` — keys: who must file (gross estate plus adjusted taxable gifts above $15,000,000; the gross, not the taxable, estate) and the due date (9 months after death, counted from the date of death)
- 6.3 `ch13-annual-exclusion` The annual exclusion ($19,000 per donee for present interests, no exclusion for a future interest, the gift-in-trust-for-a-minor rule (spendable before 21, passes at 21; no income-payout requirement), $194,000 to a spouse who is not a U.S. citizen). OWNER of both amounts (§4)
- 6.3 `ch13-gst-tax` The generation-skipping transfer tax (skip persons, the three kinds of generation-skipping transfer, the GST exemption and the 40 percent rate)
- 6.4 `ch13-fbar` The FBAR (who is a U.S. person, financial interest including through an entity more than 50 percent owned, signature authority, 25 or more accounts, filed electronically with FinCEN by April 15 with an automatic extension to October 15 and not attached to Form 1040, penalties outside the income tax). OWNER of every FBAR fact except the $10,000 aggregation trigger (§4)

### E2-d1 (Q1-16)

- 1.1 `ch02-taxpayer-data` — keys: a person reaches an age the day before the birthday (a January 1 birthday); blindness is tested on the last day of the year or the date of death; marital status is fixed on the last day of the year (a December 31 wedding)
- 1.2 `ch02-residency` — keys: the election to treat a nonresident spouse as a resident (both elect, treated as a resident for the entire year, continues until ended, never again after it ends, no head of household on the strength of it); the once-only election for the year a nonresident becomes a resident
- 1.3 `ch02-filing-requirement` — keys: the joint and qualifying-surviving-spouse thresholds (one or both 65 or older) and the conditions for using the joint threshold; the dependent's filing rule (unearned income over $1,350, or gross income over the dependent's own standard deduction); $400 of net self-employment earnings requires a return (OWNER of the filing rule, §4)
- 1.4 `ch02-marital-status` Marital status and the five filing statuses (married or unmarried on the last day of the year, interlocutory decree, common-law marriage, a spouse who died during the year, the survivor who remarries). The dollar effect of a status (standard deduction and bracket arithmetic) belongs to E3-d3 and E1-d4
- 1.4 `ch02-qualifying-surviving-spouse` Qualifying surviving spouse (death in either of the 2 prior years, no remarriage, could have filed jointly, a son, daughter, stepson or stepdaughter in the home all year, not a foster child; the year-by-year timeline). OWNER of QSS eligibility (§4)
- 1.5 `ch03-qualifying-child` The qualifying child (relationship, age under 19 or student under 24 and younger than the taxpayer, permanently disabled any age, the 5-month student rule, over half the year in the home with birth and temporary absences counted, did not provide over half of own support)
- 1.6 `ch03-credits-payments` — keys: which credits can and cannot create a refund (refundable vs nonrefundable as a classification; the dependent care credit is nonrefundable for 2026); what counts as a payment (withholding, estimated payments including a prior-year overpayment applied: OWNER, §4; tax paid with an extension request; refundable credits). The refundable dollar portions belong to E3-d3 (§4)
- 1.7 `ch03-fbar-8938` — keys: the Form 8938 thresholds for a taxpayer living in the United States ($50,000 at year end or $75,000 on any day; $100,000 / $150,000 on a joint return), and that either test alone triggers the form. Living-abroad thresholds belong to E2-d6; FBAR-vs-8938 comparisons to E3-d6
- 1.8 `ch03-kiddie-tax` — keys: the parent's Form 8814 election (only interest and dividends, gross income more than $1,350 and less than $13,500, no estimated or backup withholding; the parent adds income above $2,700 and 10 percent of up to $1,350)
- 1.9 `ch03-premium-tax-credit` — keys: household income (MAGI adds excluded foreign income, tax-exempt interest and untaxed Social Security; a dependent's MAGI counts only if the dependent must file)

### E2-d2 (Q17-36)

- 2.1 `ch04-wages-compensation` Wages, tips and other pay (salary, bonuses including gift-card bonuses, commissions, severance and unused vacation pay; tips and overtime stay in wages and gross income: OWNER, §4)
- 2.1 `ch04-fringe-benefits` — keys: dependent care assistance ($7,500, or $3,750 on a married person's separate return, limited by earned income; excess is wages: OWNER, §4); educational assistance ($5,250 a year, student-loan payments included, one shared cap); health FSA ($3,400 salary reductions, $680 carryover). Do NOT key the adoption assistance amount (E3-d3, §4)
- 2.2 `ch04-interest-income` Interest income (Treasury interest and IRS refund interest taxable, state and local bond interest exempt but reported, bank premiums, below-market loans as a pattern, the savings-bond education exclusion with its age-24 and post-1989 conditions and the 2026 phase-out)
- 2.3 `ch04-scholarships-other` Scholarships, gifts, damages and disaster relief (degree candidate; tuition, required fees, books and equipment excluded; room, board and pay for required services taxable; gifts and inheritances are not income: OWNER, §4; physical-injury damages vs punitive or emotional-distress damages; qualified disaster relief)
- 2.4 `ch04-foreign-income` — keys: the daily proration of the $132,900 exclusion for a partial year; the stacking rule (other income is taxed at the rates that would apply with the excluded income included); after a revocation, no new election until the sixth year
- 2.5 `ch04-pass-through-k1` Schedule K-1 income and basis (distributive share taxed whether or not distributed, the basis limit on losses and its carryover, S corporation stock plus debt basis; what is left out of QBI: capital gains, dividends, non-business interest, reasonable compensation, section 707(c) payments; qualified PTP income as its own 20 percent component: OWNER of QBI inclusions, §4)
- 2.6 `ch05-roth` Roth IRAs (qualified distributions: 5 years plus age 59½, death, disability or first home; ordering rules with contributions first; conversions taxable and not recharacterizable; the 2026 contribution phase-out: OWNER, §4)
- 2.6 `ch05-rollovers` Rollovers and transfers (60 days, 20 percent mandatory withholding on a plan payout and making it up, one IRA-to-IRA rollover per 12 months, trustee-to-trustee transfers not limited)
- 2.7 `ch05-social-security` — keys: the joint thresholds ($32,000 / $44,000) and the full 85 percent arithmetic above the adjusted base; the $0 base for married filing separately while living together
- 2.8 `ch06-inherited-basis` Inherited property (date-of-death value, inherited property is long-term, appreciated property given to a decedent within 1 year and coming back to the donor keeps the decedent's basis). OWNER of inherited-basis computations (§4)
- 2.9 `ch06-capital-gain-rates` — keys: which long-term gains have higher maximum rates (25 percent unrecaptured section 1250 gain, 28 percent collectibles: OWNER, §4). The 0 / 15 / 20 percent band amounts and stacking belong to E2-d4
- 2.9 `ch06-wash-sales-bad-debts` Wash sales and nonbusiness bad debts (30 days before or after, disallowed loss added to the new shares' basis; nonbusiness bad debt is short-term and only when wholly worthless)
- 2.10 `ch06-depreciation-recapture` Depreciation recapture (depreciation after May 6, 1997 on a home is not excluded and is taxed at up to 25 percent; section 1245 recapture is ordinary)
- 2.10 `ch06-installment-sales` Installment sales (gross profit ratio, gain reported as payments come in)
- 2.11 `ch05-hsa` Health savings accounts (2026 self-only and family limits, the 55 catch-up, Medicare month proration, the 20 percent additional tax on nonqualified withdrawals, no deduction for someone else's dependent)

### E2-d3 (Q37-56)

- 3.1 `ch07-dependent-standard` The standard deduction for a dependent (greater of $1,350 or earned income plus $450, never above the regular amount; OWNER of the formula, §4)
- 3.1 `ch07-section-68` The overall limit on itemized deductions (figured after every other limit; the 2/37 mechanics from the statute only, never the unposted IRS worksheet)
- 3.2 `ch07-medical` — keys: whose expenses count (the loosened dependent tests: a parent over the gross-income limit still counts; a child of divorced parents counts for the parent who pays); long-term care premium limits by age for 2026 (OWNER, §4); medical mileage at 20.5 cents plus parking and tolls
- 3.2 `ch07-salt` — keys: the married-filing-separately cap and phase-down (threshold $252,500, reduce the $40,400 by 30 percent of the excess, then halve; $20,200 cap: OWNER, §4); the stem says "for 2026"
- 3.3 `ch07-charity` Charitable contributions (written acknowledgment for $250 or more, appraisal and Form 8283 for property over $5,000, AGI-percentage limits and the 5-year carryforward: OWNER, §4; the 2026 0.5 percent-of-AGI floor for itemizers; the $1,000 / $2,000 deduction for non-itemizers: OWNER, §4; services are not deductible)
- 3.4 `ch08-overtime` No tax on overtime (only the FLSA premium part, $12,500 / $25,000 cap, phase-out)
- 3.4 `ch08-car-loan-interest` Car-loan interest (new personal-use vehicle, first lien, loan after 2024, final assembly in the United States, VIN on the return, $10,000 cap, phase-out above $100,000 / $200,000, refinancing)
- 3.5 `ch08-qbi-limits` Above the threshold (the W-2 wage and property limit, specified service businesses, the phase-in range)
- 3.6 `ch09-dependent-care-credit` The child and dependent care credit (qualifying person, $3,000 / $6,000 expense limits, earned-income limit of the lower earner, the 2026 rate schedule, overnight camp excluded, payments to the client's own dependent or under-19 child never count; the custodial parent keeps the credit; expenses reduced by excluded employer benefits)
- 3.7 `ch09-eitc-due-diligence` — keys: preparer due diligence (Form 8867 covers the EITC, CTC/ACTC/ODC, AOTC and head of household, not the dependent care credit; $665 per failure with no maximum, owed by the preparer)
- 3.7 `ch09-eitc-eligibility` — keys: the 2026 maximum credit and the phase-out-begins / no-credit amounts by number of children (Rev. Proc. 2025-32 §4.06 only; never a lookup-table amount)
- 3.8 `ch09-education-credits` — keys: the phase-out arithmetic for both credits ($80,000-$90,000; $160,000-$180,000 joint; not indexed). OWNER of the phase-out (§4)
- 3.9 `ch09-foreign-tax-credit` The foreign tax credit (credit or itemized deduction, nonrefundable, no credit or deduction for tax on excluded income: OWNER, §4)
- 3.9 `ch09-energy-other-credits` Energy credits that ended after 2025 (clean vehicle acquired after September 30, 2025, the P.L. 119-21 terminations) and other credits

### E2-d4 (Q57-74)

- 4.1 `ch10-capital-gain-tax` Qualified dividends and long-term capital gain (the 2026 0 / 15 / 20 percent band amounts and the stacking computation: OWNER, §4). The 28 / 25 percent classification belongs to E2-d2
- 4.2 `ch10-amt-adjustments` AMT adjustments and preference items (state and local taxes and the standard deduction not allowed, home acquisition interest kept, private activity bond interest, the ISO spread as an adjustment and the higher AMT basis: OWNER of the ISO AMT adjustment, §4)
- 4.3 `ch10-additional-medicare-tax` — keys: the thresholds (qualifying surviving spouse uses $200,000), joint wages combined, the employer withholds above $200,000 whatever the filing status, not on investment income. OWNER of all Additional Medicare Tax facts, including those taught in ch11 (§4)
- 4.4 `ch10-ird` — keys: who reports IRD and when (the estate or the beneficiary who collects it, in the year received); character carries over; no basis step-up; selling or giving away the right (greater of price or value)
- 4.5 `ch11-se-tax-wages` Wages and self-employment in the same year (the $184,500 Social Security base reduced by wages: OWNER of the 2026 wage base, §4; Additional Medicare Tax on self-employment income with the threshold cut by wages)
- 4.5 `ch11-net-earnings` What counts as net earnings from self-employment (general partner's share in; limited partner's share out except section 707(c) payments for services; rents, dividends and interest out)
- 4.6 `ch11-excess-social-security` Excess Social Security withholding (two or more employers above the base, figured per spouse, a single employer's over-withholding goes back through the employer or Form 843)
- 4.7 `ch11-estimated-tax` — keys: the required annual payment (smaller of 90 percent of the 2026 tax or 100 percent of the 2025 tax from a 12-month return); no penalty under $1,000; no penalty after a full year with no 2025 liability (a refund is not no liability); farmers and fishermen (two-thirds of gross income in either year, 66⅔ percent, no 110 percent rule, one installment). The 110 percent rule belongs to E2-d5

### E2-d5 (Q75-87)

- 5.1 `ch12-records-perjury` Records, limitation periods and penalties of perjury (3 / 6 / 7 years and no limit; property records until the period for the year of disposition ends; the taxpayer's and the preparer's declarations; both spouses sign a joint return)
- 5.2 `ch12-carryovers` Carryovers (NOLs carried forward without a time limit and no carryback; a negative QBI year reduces next year's QBI: OWNER, §4; a decedent's unused NOL and capital loss end on the final return: OWNER, §4). Capital-loss arithmetic (E1-d2) and Form 8801 (E3-d4) are not keyed here
- 5.3 `ch12-529-plans` — keys: the 5-year election for front-loaded gifts (5 x $19,000 = $95,000 with no other gifts to that beneficiary; OWNER, §4); the 529-to-Roth rollover requirements (account 15 years old, contributions older than 5 years, trustee to trustee, annual IRA limit, $35,000 lifetime)
- 5.4 `ch12-gift-vs-inheritance` Gift or inheritance (the planning comparison: hold appreciated property until death for the step-up, sell loss property and give the cash, the gain difference between gifting and bequeathing). The basis computations themselves (E1-d2, E2-d2), the exclusion amounts (E1-d6, E2-d6) and life insurance (E3-d5) are not keyed here
- 5.5 `ch12-marriage-community` Marriage, common-law marriage and community property (community property states, splitting community income on separate returns: OWNER, §4)
- 5.5 `ch12-divorce` Divorce (alimony under pre-2019 and post-2018 instruments: OWNER, §4; child support never deductible or taxable; section 1041 transfers: no gain or loss, carryover basis)
- 5.6 `ch12-estimated-tax` — keys: the 110 percent prior-year rule for 2025 AGI over $150,000 ($75,000 married filing separately; OWNER, §4); withholding is treated as paid evenly on the four due dates, so raising late-year withholding fixes earlier shortfalls (OWNER, §4)

### E2-d6 (Q88-100)

- 6.1 `ch13-taxable-estate` Deductions and the taxable estate (funeral expenses, debts, the marital deduction, QDOT for a non-citizen spouse, QTIP election, charitable deduction, state death taxes; lifetime gifts are not a deduction)
- 6.1 `ch13-unified-credit` The unified credit and the tax computation (2026 basic exclusion $15,000,000 and applicable credit $5,945,800: OWNER, §4; the 40 percent shortcut; adjusted taxable gifts added before comparing with the exclusion)
- 6.2 `ch13-form-1041` — keys: who must file Form 1041 ($600 or more of gross income, a trust with any taxable income, any nonresident alien beneficiary); the tax year choice and due date (15th day of the fourth month); Form 7004 gives five and a half months to file, no time to pay
- 6.3 `ch13-gift-tax-basics` Gift tax basics (what a gift is, bargain sales and below-market loans, the donor pays, the recipient has no tax; tuition and medical care paid directly are not gifts: OWNER, §4; gifts to a citizen spouse, political organizations and charities)
- 6.3 `ch13-form-709` Form 709 and the shared credit (who must file, due April 15, 2027 for 2026 gifts and extended by an income tax extension: OWNER, §4; one credit for both taxes)
- 6.4 `ch13-form-8938` — keys: the living-abroad thresholds; penalties ($10,000, plus $10,000 per 30 days after the 90-day notice, up to $50,000 more); a foreign country's disclosure penalty is not reasonable cause; no return required means no Form 8938. The domestic thresholds belong to E2-d1

### E3-d1 (Q1-16)

- 1.1 `ch02-taxpayer-data` — keys: the prior-year return's comparison job (an income source that disappears needs a question before filing); a standard deduction never carries to another year; confirming identity and safeguarding taxpayer data. Do NOT key carryover amounts (E1-d2, E2-d3) or the applied overpayment (E2-d1)
- 1.2 `ch02-residency` — keys: the nonresident alien's limits (zero standard deduction: OWNER, §4; no head of household if a nonresident at any time; the $400 self-employment filing rule does not reach nonresidents); no joint return when either spouse was a nonresident at any time without an election; with no election the U.S. spouse is treated as unmarried for head of household
- 1.3 `ch02-due-dates` — keys: April 15, 2027 and the weekend or holiday shift; fiscal-year returns; Form 4868 to October 15, 2027; the 2-month automatic extension for a taxpayer abroad and the further 4 months; the decedent's final return (who files, due when the decedent's return would have been due); the surviving spouse's joint return and the executor's 1-year disaffirmance. Interest from April 15 belongs to E3-d4, the nonresident's June 15 date to E1-d1
- 1.4 `ch02-mfj-mfs` Joint or separate returns (a joint return reports both spouses' income even if one has none; changing separate to joint within 3 years of the original due date and the events that cut it off; no change from joint to separate after the due date except by a decedent's representative: OWNER of the switching rules, §4). Joint and several liability (E1-d5), the zero standard deduction when the other spouse itemizes (E3-d3) and MFS limits taught elsewhere are not keyed here
- 1.5 `ch03-dependent-tests` The three gatekeeping rules (a dependent taxpayer has no dependents; the joint return test and its refund-only exception; citizen, national or resident of the U.S., Canada or Mexico, with the adopted-child exception)
- 1.5 `ch03-tiebreakers` When two taxpayers can claim the same child (parent over nonparent, longer residence then higher AGI, a nonparent with higher AGI than every parent; the divorced-parent rule, nights, Form 8332 and what the release moves vs what the custodial parent keeps: OWNER, §4)
- 1.6 `ch03-return-flow` — keys: a U.S. citizen's or resident's worldwide income belongs in gross income (fees for work on a short trip abroad); the AGI and taxable-income arithmetic for a simple return, keying the result, never the deduction amount
- 1.7 `ch03-other-filings` — keys: federally declared disaster relief (extra time to file, pay or amend under the IRS relief announcement for that disaster); Form 2555 vs Form 1116 as the forms foreign income calls for. Form 8862, Schedule H, Forms 1099, 709 and 8379 / 8857 are owned elsewhere (§4)
- 1.8 `ch03-kiddie-tax` — keys: whose rate applies (the joint return, the custodial parent if unmarried, the parent with the greater taxable income if married filing separately); the parent's TIN on the child's return; Form 8615 is filed with the child's return. The net-unearned-income arithmetic belongs to E3-d4 (§4)
- 1.9 `ch03-premium-tax-credit` — keys: who can claim the credit (a married taxpayer generally only on a joint return; a person claimable as a dependent cannot); Forms 1095-A and 8962. Repayment of excess advance credit belongs to E3-d3 (§4)

### E3-d2 (Q17-36)

- 2.1 `ch04-constructive-receipt` — keys (2.1 slice): pay made available without restriction is income that year (a paycheck ready on December 31); a real restriction (an unapproved bonus, a check that cannot be issued until January) defers it
- 2.2 `ch04-constructive-receipt` — keys (2.2 slice): interest credited to an account is income when credited; a fund or REIT dividend declared in October, November or December, payable to holders of record in that month and paid in January, is received December 31
- 2.3 `ch04-other-income` Other income (renting personal property not as a business: Schedule 1 income and expenses above the line; hobby income with no deduction; illegal income, prizes; royalties on Schedule E vs Schedule C; the tax benefit rule for state refunds; combat pay; an NOL carryforward on Schedule 1). Do NOT key barter (E3-d5) or alimony (E2-d5)
- 2.4 `ch04-foreign-income` — keys: the foreign housing exclusion (base 16 percent of the exclusion amount, general cap 30 percent, figured daily) and the housing deduction for the self-employed
- 2.4 `ch04-foreign-reporting` — keys: a gift from a foreign person is not income but can still bring a reporting duty; Schedule B, Part III asks about foreign accounts and foreign trusts. Form 3520 and its threshold, and Forms 5471 and 8865, belong to E3-d6 (§4)
- 2.5 `ch04-passive-activities` Passive activities (material participation, passive losses only against passive income, the Form 8582 carryforward, the real estate professional's half-of-services and 750-hour tests)
- 2.6 `ch05-rmds-qcds` Required minimum distributions, QCDs and inherited accounts (RMDs from age 73, the first one by April 1 of the next year: OWNER, §4; the 10-year rule for a beneficiary who is not an eligible designated beneficiary: OWNER, §4; QCD eligibility at 70½, trustee to charity, the 2026 $111,000 limit: OWNER, §4). Who may use life-expectancy payments belongs to E1-d5; QCD planning to E3-d5
- 2.6 `ch05-excess-loans` Excess contributions, prohibited transactions and plan loans (the 6 percent tax each year until corrected, a prohibited transaction ends IRA status as of January 1, the plan-loan limit with its highest-balance reduction)
- 2.7 `ch05-social-security` — keys: what counts as a benefit (tier 1 railroad retirement yes, tier 2 taxed like a pension, SSI never, workers' compensation that offsets benefits counts); the lump-sum election for an earlier year; repayments subtracted from the year's benefits
- 2.8 `ch06-cost-basis` Cost basis and adjusted basis (purchase price plus includible settlement costs, improvements add, depreciation subtracts)
- 2.8 `ch06-stock-basis` Stock splits, stock dividends and identifying shares (split and nontaxable stock dividend basis spread over all shares with the old holding period; a taxable stock dividend takes fair market value; adequately identified shares vs first bought first sold; average basis for fund shares)
- 2.9 `ch06-digital-assets-options` Digital assets and employee stock options (digital asset received as pay: basis equals income reported, later gain or loss; ISO and ESPP regular-tax treatment, holding periods for a qualifying disposition). The ISO AMT adjustment belongs to E2-d4 (§4)
- 2.9 `ch06-investor-trader` Investors, traders, mark-to-market and section 1256 contracts (trader factors, the mark-to-market election, 60 / 40 treatment)
- 2.10 `ch06-like-kind` Like-kind exchanges (real property only, held for business or investment; boot and recognized gain; basis of the property received)
- 2.10 `ch06-form-1099a` Foreclosures, abandonments and Form 1099-A (a disposition plus possible canceled-debt income; 1099-A vs 1099-C, 1099-S and 1099-B; no loss on a personal home)
- 2.11 `ch05-student-loan` Student loan interest ($2,500 limit, the 2026 phase-outs, no deduction for a dependent). The married-filing-separately bar belongs to E3-d5 (§4)
- 2.11 `ch05-se-adjustments` — keys: retirement plans for the self-employed (2026 annual additions $72,000, compensation cap $360,000, SIMPLE deferral $17,000); the self-employed health insurance deduction (limited to the business's net earnings, not for months of eligibility for a subsidized employer plan). The half-SE-tax arithmetic (E1-d4) and the $24,500 deferral limit (E1-d5) are not keyed here
- 2.11 `ch05-other-adjustments` Other adjustments (moving expenses only for active-duty military under a permanent change-of-station order and intelligence-community members; educator expenses $350 each; reservist travel over 100 miles, CD early-withdrawal penalty and the other write-ins). Alimony belongs to E2-d5

### E3-d3 (Q37-56)

- 3.1 `ch07-standard-vs-itemize` Standard deduction or itemizing (the 2026 base amounts by filing status: OWNER, §4; on a separate return, if one spouse itemizes the other's standard deduction is zero: OWNER, §4; who else has a zero standard deduction; comparing the two totals). The nonresident alien's zero belongs to E3-d1
- 3.2 `ch07-medical` — keys: expenses count in the year paid; the cosmetic-surgery rule and its exceptions; hospital meals and lodging, addiction treatment and a weight-loss program for a diagnosed disease count; funeral costs, life insurance and the Medicare tax withheld from wages do not
- 3.2 `ch07-salt` — keys: which taxes count (state, local and foreign income tax, real property tax, the ad valorem part of a car registration fee; the sales-tax election instead of income tax, never both) and which never do (federal taxes, service charges, foreign real property tax); taxes paid in a business or rental fall outside the cap. Never key a cap amount for a year after 2026
- 3.3 `ch07-investment-interest` Investment interest (limited to net investment income, carryforward, loans for tax-exempt bonds out, the election to treat qualified dividends or capital gain as investment income)
- 3.3 `ch07-other-itemized` Gambling losses and other itemized deductions (90 percent of wagering losses, then limited to winnings: OWNER, §4; unreimbursed employee expenses and tax preparation fees not deductible)
- 3.3 `ch07-1040nr` Itemized deductions on Form 1040-NR (a nonresident itemizes; state and local income tax and gifts to U.S. charities; the two standard-deduction exceptions; Schedule 1-A open to 1040-NR filers who qualify)
- 3.4 `ch08-senior-deduction` The senior deduction ($6,000 for each spouse 65 or older with a valid SSN, the 6 percent phase-out over $75,000 / $150,000, separate from the additional standard deduction: OWNER, §4). The joint-return requirement belongs to E3-d5
- 3.5 `ch08-qbi-minimum` The $400 minimum (at least $1,000 of QBI from active businesses with material participation). The negative-QBI carryforward belongs to E2-d5 (§4)
- 3.6 `ch09-additional-child-tax-credit` The additional child tax credit (up to $1,700 per child refundable, 15 percent of earned income over $2,500: OWNER of the refundable amount, §4)
- 3.6 `ch09-adoption-credit` The adoption credit ($17,670, the special-needs rule, timing for domestic adoptions, a spouse's child excluded, refundable up to $5,120: OWNER of the adoption dollar amounts, including the employer-assistance exclusion figure, §4)
- 3.7 `ch09-eitc-eligibility` — keys: the separated-spouse exception for a married person filing separately; how the EITC qualifying child differs (no support test, U.S. home, a married child only if a dependent); SSNs by the due date; what is and is not earned income (pensions out, the combat-pay election)
- 3.7 `ch09-eitc-due-diligence` — keys: disallowance (after an ordinary denial attach Form 8862: OWNER, §4; reckless or intentional disregard 2 years; fraud 10 years; Form 8862 again after a ban ends)
- 3.8 `ch09-education-credits` — keys: the lifetime learning credit (20 percent of up to $10,000 per return, nonrefundable, no year limit, job-skills courses); 40 percent of the AOTC is refundable, except for a kiddie-tax child (OWNER, §4); qualified expenses (activity fees out; reduced by tax-free scholarships, not by gifts; January-March prepayment counts in the year paid); the school's EIN and the 2026 SSN requirement
- 3.9 `ch09-premium-tax-credit-reconciliation` The premium tax credit at reconciliation (net credit is refundable; excess advance credit is repaid in full for 2026 with no cap and never carried forward: OWNER, §4)

### E3-d4 (Q57-74)

- 4.1 `ch10-kiddie-tax-computation` The kiddie tax inside the computation (net unearned income = unearned income minus $2,700, not above taxable income; the child's own-rate slice plus the parental slice; the larger-of rule: OWNER of all kiddie-tax arithmetic and the $2,700 / $1,350 amounts, §4)
- 4.2 `ch10-amt-structure` — keys: the five steps; the AMT is the excess of tentative minimum tax over regular tax; 26 / 28 percent with the 2026 breakpoint ($244,500, $122,250 separate) and the $4,890 shortcut; qualified dividends and long-term gain keep their 0 / 15 / 20 percent rates inside the AMT; Form 6251
- 4.2 `ch10-minimum-tax-credit` The minimum tax credit (Form 8801: OWNER, §4; timing items vs exclusion items; it reduces tax and is not refundable; the unused credit carries forward and is checked on a decedent's final return)
- 4.3 `ch10-niit` — keys: what is net investment income (interest, dividends, rents, passive income, the taxable part of a gain including gain above a section 121 exclusion and gain on personal-use property) and what is not (wages, self-employment income, retirement-plan and IRA distributions, tax-exempt interest, Social Security); nonresident aliens are outside the tax
- 4.4 `ch10-ird-estate-tax-deduction` The deduction for estate tax on IRD (qualifying estate tax with and without the net IRD, the recipient's share, an itemized deduction in the year the IRD is included, deductions in respect of a decedent)
- 4.5 `ch11-clergy` Ministers and church employees (self-employment tax on salary plus housing allowance, the exemption application deadline and that an approved exemption cannot be revoked, the church-employee rule for an electing church)
- 4.6 `ch11-uncollected-tax` Uncollected Social Security and Medicare tax (paid with Form 1040 when tips outrun the paychecks, Form 4137 for unreported tips, Form 8919 for a worker treated as a contractor, the employer's share is never added)
- 4.7 `ch11-late-filing-interest` Late filing, late payment, interest and other taxes (the 2026-return minimum late-filing penalty, smaller of $535 or 100 percent of the tax; failure-to-pay is smaller, so file on time; an extension to file is not an extension to pay and interest runs from April 15: OWNER, §4; other taxes on the return such as recapture)

### E3-d5 (Q75-87)

- 5.1 `ch12-barter-cash` Barter, cash and income without a form (barter at fair market value, barter-exchange credits taxed when credited: OWNER of barter, §4; cash income still reported)
- 5.2 `ch12-home-sale-planning` Planning around section 121 (once every 2 years; the reduced exclusion for a job move, health or an unforeseen event, and that the fraction reduces the limit, not the gain; the surviving spouse's 2-year window at $500,000: OWNER of all three, §4)
- 5.3 `ch12-education-credits` — keys: the family-plan coordination rules (only the person who claims the student as a dependent may claim the credit, and the student's own payments are treated as paid by that person; one credit per student per year; choosing the LLC for graduate school or job-skills courses; the same expenses cannot also make a 529 distribution tax-free: OWNER, §4). Credit amounts and phase-outs belong to d3 lanes
- 5.4 `ch12-estate-tools` Trusts, family partnerships, charity and long-term care (trust income reaches 37 percent quickly; family partnerships need real capital ownership; a QCD counts toward the RMD, is not deductible and lowers AGI, so it suits a non-itemizer: OWNER of QCD planning, §4; life insurance proceeds excluded from the beneficiary's income and the transfer-for-value exception: OWNER, §4). The LTC premium limits (E2-d3), the kiddie-tax amounts (E3-d4) and the trust rate schedule (E3-d6) are not keyed here
- 5.5 `ch12-mfj-mfs-tradeoffs` Joint or separate returns: the trade-offs (what separate filing takes away: education credits, student loan interest, the dependent care credit, the tips, overtime and senior deductions: OWNER of every married-filing-separately bar, §4). The halved SALT cap (E2-d3), the $1,500 capital loss (E1-d2) and the zero standard deduction (E3-d3) are not keyed here
- 5.6 `ch12-estimated-tax` — keys: the 2026 installment due dates (OWNER, §4); the annualized income installment method for income that arrives late in the year (OWNER, §4)
- 5.6 `ch12-amended-refunds` — keys: Form 1040-X and what it shows; a deadline on a weekend or legal holiday moves to the next business day; the period is suspended during financial disability

### E3-d6 (Q88-100)

- 6.1 `ch13-estate-tax-overview` How the federal estate tax works (a tax on the transfer, paid by the executor; the five steps; why adjusted taxable gifts are added back and gift tax subtracted; the rate schedule, $345,800 plus 40 percent over $1,000,000)
- 6.1 `ch13-portability` Portability (the DSUE amount, the last deceased spouse rule, a timely complete Form 706 filed by the executor, the DSUE arithmetic)
- 6.2 `ch13-form-706` — keys: Form 4768 for the 6-month extension; the late portability election by the fifth anniversary of death (Rev. Proc. 2022-32); Form 8971 and Schedule A within 30 days, not needed for a portability-only return
- 6.2 `ch13-form-1041` — keys: no estimated tax for years ending less than 2 years after death; the 2026 estate and trust rate schedule (OWNER, §4); the estate's net investment income tax over $16,000 (OWNER, §4); the decedent's medical expenses go on Form 706 or, by election within 1 year, on the final Form 1040, never Form 1041
- 6.3 `ch13-gift-splitting` Gift-splitting (both spouses citizens or residents and married, consent covering all gifts of the year, Form 709 still required, joint and several gift tax liability, $38,000 per donee)
- 6.4 `ch13-fbar-vs-8938` FBAR and Form 8938 side by side (what only one of them covers: foreign stock held directly on Form 8938 only, signature authority on the FBAR only; filing one never satisfies the other: OWNER, §4)
- 6.4 `ch13-other-foreign-forms` Forms 3520, 5471 and 8865 (gifts from foreign corporations and partnerships over $20,573 and the separate foreign-individual threshold, foreign trust creation and transfers, foreign corporations, foreign partnerships: OWNER of all three forms, §4)

## 4. Shared-fact ownership (overrides the slices above)

These facts are taught in more than one chapter. Only the OWNER lane may key
them; any other lane may use them in a stem as given information or a
distractor but never as the answer. Owners are spread so no two exams, and no
two lanes of one exam, key the same fact.

| Fact | Taught in | Owner lane |
|---|---|---|
| Capital-loss limit ($3,000 / $1,500), netting and carryover arithmetic, character kept | ch02, ch06, ch12 | E1-d2 (`ch06-capital-netting`) |
| Holding-period counting (trade date + 1 through sale trade date) | ch06, ch12 | E1-d2 (`ch06-holding-period`) |
| Capital vs ordinary asset classification | ch06, ch12 | E1-d5 (`ch12-character-timing`) |
| 0 / 15 / 20 percent band amounts and stacking computation | ch04, ch06, ch10, ch12 | E2-d4 (`ch10-capital-gain-tax`); 0 percent harvesting room as advice: E1-d5 |
| 28 percent collectibles and 25 percent unrecaptured 1250 gain | ch06, ch10, ch12 | E2-d2 |
| Ordinary bracket computations, marginal rate, MFS 37 percent start | ch02, ch10 | E1-d4 |
| Base standard deduction by filing status | ch02, ch03, ch07 | E3-d3 |
| Additional standard deduction for age or blindness ($1,650 / $2,050) | ch02, ch03, ch07 | E1-d3 |
| Dependent's standard deduction ($1,350 or earned + $450) | ch02, ch03, ch07 | E2-d3 |
| MFS: other spouse itemizes, so zero standard deduction | ch02, ch07, ch12 | E3-d3 |
| Nonresident alien's zero standard deduction | ch02, ch07 | E3-d1 |
| Nonresident alien's June 15 / April 15 due date | ch02 (two anchors) | E1-d1 |
| Gross-income filing thresholds | ch02, ch03 | E1-d1 (single, HoH) / E2-d1 (joint, QSS, dependents, $400 SE) |
| No SE tax below $400 of net earnings | ch02, ch11 | E1-d4 (the $400 filing rule is E2-d1's) |
| Extension to file is not to pay; interest from April 15 | ch02, ch11 | E3-d4 |
| Refund-claim deadline (3 years / 2 years) and look-back | ch02, ch12 | E1-d5 |
| Switching MFS to MFJ and MFJ to MFS | ch02, ch12 | E3-d1 |
| Joint and several liability on a joint return | ch02, ch12 | E1-d5 |
| Every married-filing-separately bar (education credits, student loan, dependent care, tips, overtime, senior) | ch05, ch08, ch09, ch12 | E3-d5 |
| MFS SALT cap ($20,200) and phase-down | ch07, ch12 | E2-d3 |
| Qualifying-relative $5,300 gross income, support, multiple support | ch02, ch03, ch07 | E1-d1 (the medical-expense loosening is E2-d3's) |
| Qualifying surviving spouse eligibility and timeline | ch02, ch07 | E2-d1 |
| Form 8332 and what the custodial parent keeps | ch03, ch09 | E3-d1 |
| Worldwide income of citizens and resident aliens is gross income | ch02, ch03, ch04 | E3-d1 |
| Gifts and inheritances are not income | ch02, ch03, ch04, ch12, ch13 | E2-d2 |
| Prior-year overpayment applied as an estimated payment | ch02, ch03 | E2-d1 |
| CTC and ODC amounts and phase-out | ch03, ch09 | E1-d3 |
| Refundable portions: ACTC $1,700 / adoption $5,120 / AOTC 40 percent | ch03, ch09, ch12 | E3-d3 (E2-d1 keys only refundable-or-not) |
| Adoption $17,670 (credit and employer-assistance exclusion) | ch04, ch09 | E3-d3 |
| Dependent care assistance exclusion ($7,500 / $3,750) | ch04, ch09 | E2-d2 (the credit-side reduction is E2-d3's) |
| Tips and overtime stay in wages | ch04, ch08 | E2-d2 (the deductions: tips E1-d3, overtime E2-d3) |
| Schedule 1-A: not itemized, no AGI effect, 2025-2028 only, SSN | ch03, ch08 | E1-d3 |
| Senior deduction amount and phase-out | ch03, ch08, ch12 | E3-d3 |
| Non-itemizer charitable deduction; 5-year charitable carryforward | ch02, ch03, ch07 | E2-d3 |
| Gambling winnings taxable / 90 percent loss rule | ch04, ch07 | E1-d2 / E3-d3 |
| Alimony (pre-2019 vs post-2018 instruments) | ch03, ch04, ch05, ch12 | E2-d5 |
| Barter income | ch04, ch12 | E3-d5 |
| FEIE qualification tests / proration / housing | ch02, ch03, ch04 | E1-d2 / E2-d2 / E3-d2 (excluded income added back for the filing test: E1-d1) |
| No foreign tax credit or deduction on excluded income | ch04, ch09 | E2-d3 |
| Forms 3520, 5471, 8865 and the $20,573 threshold | ch04, ch13 | E3-d6 |
| FBAR $10,000 aggregate trigger | ch03, ch13 | E1-d1 |
| Every other FBAR fact (due date, FinCEN, signature authority, financial interest, penalties) | ch03, ch13 | E1-d6 |
| Form 8938 domestic thresholds / abroad thresholds and penalties | ch03, ch13 | E2-d1 / E2-d6 |
| FBAR vs 8938 comparisons; one never satisfies the other | ch03, ch13 | E3-d6 |
| Form 709 filing triggers and due date | ch03, ch13 | E2-d6 |
| Annual exclusion $19,000; non-citizen spouse $194,000 | ch03, ch12, ch13 | E1-d6 |
| Tuition and medical care paid directly are not gifts | ch03, ch12, ch13 | E2-d6 |
| Basic exclusion $15,000,000; applicable credit | ch12, ch13 | E2-d6 |
| 529 five-year election ($95,000) | ch12, ch13 | E2-d5 |
| 529 and education credits: no double benefit | ch09, ch12 | E3-d5 |
| Education credits: AOTC computation and student tests / phase-out / LLC and expense rules | ch09, ch12 | E1-d3 / E2-d3 / E3-d3 |
| Education credits: dependent claims, student's payments treated as paid by the parent | ch09, ch12 | E3-d5 |
| Form 1099-NEC $2,000 trigger; income taxable without a form | ch03, ch04, ch12 | E1-d5 |
| Form 1099-K (200 transactions and $20,000) | ch03, ch04, ch12 | E1-d2 |
| Injured spouse (Form 8379) and innocent spouse (Form 8857) | ch03, ch12 | E1-d5 |
| Form 8862 and the EITC 2-year / 10-year bans | ch03, ch09 | E3-d3 |
| Household employment: Schedule H, not Schedule SE | ch03, ch11 | E1-d4 |
| Kiddie tax: who it reaches / Form 8814 / whose rate | ch03 | E1-d1 / E2-d1 / E3-d1 |
| Kiddie tax arithmetic and the $2,700 / $1,350 amounts | ch03, ch10, ch12 | E3-d4 |
| Premium tax credit repayment (no cap for 2026) | ch03, ch09 | E3-d3 |
| QBI: what is excluded from QBI; PTP component | ch04, ch08 | E2-d2 |
| QBI 20 percent computation and taxable-income limit | ch08 | E1-d3 |
| Negative QBI carryforward | ch08, ch12 | E2-d5 |
| QCD eligibility, direct transfer, $111,000 limit | ch05, ch12 | E3-d2 |
| QCD counts toward the RMD and lowers AGI (planning) | ch12 | E3-d5 |
| RMD starting age and required beginning date; 10-year rule | ch05, ch12 | E3-d2 |
| Eligible designated beneficiaries (life-expectancy payments) | ch05, ch12 | E1-d5 |
| Separation from service at 55 (plans, not IRAs) | ch05, ch12 | E1-d5 |
| IRA limit $7,500 + $1,100; spousal IRA | ch05, ch12 | E1-d2 |
| Roth contribution phase-out | ch05, ch12 | E2-d2 |
| 401(k) deferral $24,500 and catch-ups | ch05, ch12 | E1-d5 |
| Home sale: ownership and use tests, $250,000 / $500,000 | ch06, ch12 | E1-d2 |
| Home sale: reduced exclusion, once every 2 years, surviving spouse window | ch06, ch12 | E3-d5 |
| Home sale gain in net investment income | ch10 | E3-d4 |
| Gift basis / inherited basis computations | ch06, ch12 | E1-d2 / E2-d2 |
| Gift-or-inheritance planning comparison | ch06, ch12 | E2-d5 |
| Life insurance proceeds excluded from income | ch12 | E3-d5 |
| Life insurance and IRAs in the gross estate | ch12, ch13 | E1-d6 |
| ISO: regular-tax treatment / AMT adjustment and AMT basis / Form 8801 | ch06, ch10, ch12 | E3-d2 / E2-d4 / E3-d4 |
| Decedent's unused NOL and capital loss end on the final return | ch12 | E2-d5 |
| Half-SE-tax deduction arithmetic, 92.35 and 15.3 percent | ch05, ch11 | E1-d4 |
| 2026 Social Security wage base ($184,500) | ch05, ch11 | E2-d4 |
| Additional Medicare Tax (wages and self-employment income) | ch10, ch11 | E2-d4 |
| NIIT computation and thresholds / NII inclusions | ch10 | E1-d4 / E3-d4 |
| Estate and trust rate schedule; estate NIIT over $16,000 | ch12, ch13 | E3-d6 |
| Estimated tax: required annual payment, $1,000, no prior liability, farmers | ch11, ch12 | E2-d4 |
| Estimated tax: 110 percent rule; withholding treated as paid evenly | ch11, ch12 | E2-d5 |
| Estimated tax: installment due dates; annualized method | ch11, ch12 | E3-d5 |
| Estimated tax: January 31 / March 1 rule, worksheet, penalty computation, waivers | ch11 | E1-d4 |
| LTC premium limits by age | ch07, ch12 | E2-d3 |
| Community property income split | ch02, ch12 | E2-d5 |

**Name pools and lanes do not change these rules.** Before you finish, search
the other lanes' anchor lists above for each of your keys: if the fact is
listed under another lane, re-key the item on a fact in your own slice.
