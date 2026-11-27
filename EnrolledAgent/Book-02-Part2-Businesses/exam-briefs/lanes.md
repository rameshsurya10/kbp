# Exam lane allocation (EA2-2026; anchors dealt 2026-11-24 after Ch2-Ch13 approval)

Three practice exams x three domains = **9 lanes**, 300 items. Each lane drafts ONE
domain of ONE exam, numbered in its final range (`qa/domain_mix.py` SECTION_RANGE).
§2 gives the outline-code quotas, §3 each lane's anchors and fact slices, §4 which
lane owns each fact that more than one chapter teaches. Chapter items' keyed facts
are in `exam-briefs/banned-targets-chapters.md`.

## 1. Lanes

| Lane | File | Questions | Domain | Items | Name pool (first-name initial) |
|---|---|---|---|---|---|
| E1-d1 | `drafts/exam1-d1.md` | Q1-35 | d1 Business Entities and Considerations | 35 | A-C |
| E1-d2 | `drafts/exam1-d2.md` | Q36-79 | d2 Business Tax Preparation | 44 | D-F |
| E1-d3 | `drafts/exam1-d3.md` | Q80-100 | d3 Specialized Returns and Taxpayers | 21 | G-H |
| E2-d1 | `drafts/exam2-d1.md` | Q1-35 | d1 | 35 | I-K |
| E2-d2 | `drafts/exam2-d2.md` | Q36-79 | d2 | 44 | L-N |
| E2-d3 | `drafts/exam2-d3.md` | Q80-100 | d3 | 21 | O-P |
| E3-d1 | `drafts/exam3-d1.md` | Q1-35 | d1 | 35 | Q-S |
| E3-d2 | `drafts/exam3-d2.md` | Q36-79 | d2 | 44 | T-V |
| E3-d3 | `drafts/exam3-d3.md` | Q80-100 | d3 | 21 | W-Z |

Merged by `tools/merge_exam.py --exam N` into `manuscript/14-…`, `15-…`, `16-…`.
Names: roles first; a business name is generic and descriptive ("a two-partner
landscaping LLC"); a person's first name starts with your pool's letters, surname
distinctive; never a name used in `manuscript/` or ITEM-FORMAT's reserved example
(grep the chapters before using one). No name is reused across lanes.

## 2. Quotas per lane (same in all three exams)

PSI publishes no weights inside a domain, so the code quotas are the book's proposal:
the chapter allocation per code (PLAN.md §4) scaled to the lane by largest remainder.
Every one of the 29 codes is tested in every exam.

| Domain | Code quotas | Lane total |
|---|---|---|
| d1 | 1.1 3 · 1.2 3 · 1.3 2 · 1.4 3 · 1.5 3 · 1.6 2 · 1.7 2 · 1.8 3 · 1.9 4 · 1.10 3 · 1.11 7 | 35 |
| d2 | 2.1 5 · 2.2 3 · 2.3 4 · 2.4 2 · 2.5 9 · 2.6 2 · 2.7 2 · 2.8 6 · 2.9 3 · 2.10 2 · 2.11 3 · 2.12 3 | 44 |
| d3 | 3.1 3 · 3.2 3 · 3.3 4 · 3.4 4 · 3.5 3 · 3.6 4 | 21 |

Formats per lane: 35 → 21 direct / 9 incomplete / 5 except; 44 → 26 / 11 / 7;
21 → 13 / 5 / 3. Computations: at least 8 (d1), 14 (d2), 6 (d3). Keys: 35 → 9/9/9/8,
44 → 11 each, 21 → 5/5/5/6 (letters in any assignment).

## 3. Anchor split

Every teaching anchor in Ch2-Ch13 (102 anchors) is dealt below. Most anchors are
shared across the three exams with a **fact slice** after "keys:"; a lane keys ONLY
the facts in its slice. Slices name the fact family, not the answer: pick your own
scenario, numbers and angle, and stay off every banned chapter target. **If your
slice names a fact the chapter does not actually teach, key another fact from the
same anchor that no other lane's slice names, and say so in your report.** §4
overrides any slice.

### E1-d1 (Q1-35)

- 1.1 `ch02-sole-proprietors` — keys: the qualified joint venture election (spouses only, both materially participate, joint return, each files own Schedule C and SE)
- 1.1 `ch02-entity-types` — keys: what makes an entity a corporation for tax purposes (incorporated under a state statute, per se corporations, associations); exempt organizations as entities (1 item each, 2 items total for these two anchors plus 1 more from either)
- 1.2 `ch02-check-the-box` — keys: default classification of a domestic single-owner LLC (disregarded) and of a multi-owner LLC (partnership); the Form 8832 effective-date window (no more than 75 days before, 12 months after filing)
- 1.2 `ch02-ein` — keys: when a sole proprietor needs an EIN (employees, excise or pension returns)
- 1.2 `ch02-tax-year` — keys: the partnership required year (majority interest, then principal partners, then least aggregate deferral)
- 1.3 `ch02-information-returns` — keys: Form W-4 (who completes it, when it takes effect) and the January 31 furnishing/filing date for Forms W-2 and 1099-NEC
- 1.3 `ch02-hobby-rules` — keys: the profit presumption arithmetic (3 of 5 years; 2 of 7 for horses) applied to a new fact pattern
- 1.4 `ch03-flow-through` — keys: which items are separately stated vs in ordinary business income
- 1.4 `ch03-self-employment` — keys: a general partner's net earnings from self-employment (distributive share plus guaranteed payments) vs a limited partner's (guaranteed payments for services only)
- 1.4 `ch03-distributions` — keys: a current cash distribution above outside basis (gain = excess; basis to zero); marketable securities as cash only if taught
- 1.5 `ch03-contributions` — keys: §721 nonrecognition and the partnership's carryover basis and tacked holding period in contributed property
- 1.5 `ch03-outside-basis` — keys: OWNER of the formation basis arithmetic (cash + adjusted basis of property + share of liabilities, minus other partners' assumption of the contributor's debt)
- 1.5 `ch03-partner-dealings` — keys: guaranteed payments: partnership deducts, partner includes in the partner's year in which the partnership year ends
- 1.6 `ch03-formation` — keys: general vs limited partner liability and management
- 1.6 `ch03-dispositions` — keys: sale of an interest: capital gain or loss, except the part for unrealized receivables and inventory (ordinary)
- 1.7 `ch03-filing-audit` — keys: Form 1065 due date (15th day of 3rd month) and the 6-month Form 7004 extension; OWNER of the §6698 late-partnership-return penalty computation ($260 x partners x months, 12-month cap)
- 1.8 `ch04-filing-penalties` — keys: the late-filing penalty computation (5 percent per month or part, 25 percent cap) on a C corporation's unpaid tax
- 1.8 `ch04-estimated-tax` — keys: the four installment due dates for a calendar-year corporation (and the $500 no-estimate threshold if taught)
- 1.8 `ch04-aet-minimum-tax` — keys: the accumulated earnings tax at 20 percent of accumulated taxable income (computation)
- 1.9 `ch04-earnings-profits` — keys: dividend sourcing: current E&P first, then accumulated E&P, then return of basis, then gain (computation)
- 1.9 `ch04-property-constructive` — keys: distribution of appreciated property: corporation's gain (FMV over basis) and the shareholder's dividend (FMV less any liability assumed)
- 1.9 `ch04-special-deductions` — keys: the 50 percent dividends-received deduction for a less-than-20-percent owner (computation)
- 1.9 `ch04-liquidations-redemptions` — keys: shareholder gain on a complete liquidation (FMV received minus stock basis)
- 1.10 `ch04-section-351` — keys: the 80 percent control test (transferors of property; service-only transferors do not count toward control)
- 1.10 `ch04-boot-liabilities-basis` — keys: gain recognized = lesser of realized gain or boot (computation)
- 1.10 `ch04-controlled-closely-held` — keys: brother-sister controlled group tests (5 or fewer; more-than-50 percent identical ownership) applied to a new ownership table
- 1.11 `ch05-eligibility` — keys: shareholder count (100; family members counted as one)
- 1.11 `ch05-election` — keys: election timing (by the 15th day of the 3rd month to be effective for the current year; later = next year)
- 1.11 `ch05-pass-through` — keys: separately stated items vs nonseparately computed income
- 1.11 `ch05-shareholder-basis` — keys: OWNER of the stock-basis ordering computation (increases, then distributions, then losses and deductions)
- 1.11 `ch05-distributions` — keys: no accumulated E&P: tax free to stock basis, excess as gain (computation)
- 1.11 `ch05-termination` — keys: revocation (more than half of the shares consent; effective date rules)
- 1.11 `ch05-entity-taxes` — keys: the built-in gains tax and its 5-year recognition period

### E1-d2 (Q36-79)

- 2.1 `ch06-gross-receipts` — keys: barter and other noncash receipts at fair market value; what is not gross receipts (loan proceeds are banned: use another non-income receipt)
- 2.1 `ch06-cogs` — keys: OWNER of the cost-of-goods-sold computation (beginning inventory + purchases + direct labor + other costs - ending inventory)
- 2.1 `ch06-unicap` — keys: who is exempt from §263A (the $32,000,000 gross receipts test for 2026)
- 2.1 `ch06-at-risk` — keys: OWNER of the at-risk amount computation and the loss allowed for the year
- 2.1 `ch06-business-cod` — keys: the insolvency exclusion computation (excluded up to the insolvency amount)
- 2.2 `ch07-compensation` — keys (2 items): reasonable compensation of a C corporation officer (excess treated as a dividend; deductibility); bonuses accrued at year-end and paid within 2½ months (if taught)
- 2.2 `ch07-fringe-benefits` — keys (1 item): de minimis fringes
- 2.3 `ch07-rent` — keys: advance rent and lease-acquisition costs deducted over the lease term
- 2.3 `ch07-travel-meals-gifts` — keys: OWNER of the 50 percent meal limit computation and the business gift limit per recipient
- 2.3 `ch07-interest` — keys: OWNER of the §163(j) computation (business interest income + 30 percent of adjusted taxable income; disallowed carryforward)
- 2.3 `ch07-home-office` — keys: the simplified method (rate per square foot, 300-square-foot cap) computation
- 2.4 `ch07-employment-taxes` — keys (2 items): OWNER of FICA computations (6.2 percent to the $184,500 wage base, 1.45 percent, employer match) and the employee-only 0.9 percent Additional Medicare Tax over $200,000 of wages
- 2.5 `ch08-macrs` — keys: GDS personal property (3/5/7-year classes, 200 percent DB, half-year convention) computation
- 2.5 `ch08-section-179` — keys: OWNER of the $2,560,000 limit and the $4,090,000 phase-out computation
- 2.5 `ch08-bonus` — keys: what qualifies (recovery period of 20 years or less; used property from an unrelated seller) and the "acquired after January 19, 2025" condition
- 2.5 `ch08-depreciation-basics` — keys: when depreciation begins (placed in service, ready and available) and what cannot be depreciated (land, inventory)
- 2.5 `ch08-listed-property` — keys: the more-than-50-percent qualified business use test and its consequences (ADS, no §179 or bonus)
- 2.5 `ch08-amortization` — keys: OWNER of the start-up cost computation ($5,000 less the excess over $50,000; the rest over 180 months)
- 2.5 `ch08-depletion` — keys: percentage depletion and its limits (computation if the chapter teaches the limit)
- 2.5 `ch08-repair-regs` — keys: betterment, adaptation, restoration (improvements) vs repairs
- 2.5 `ch08-recapture` — keys: §179 recapture when business use of §179 property drops to 50 percent or less (sale recapture is ch09's)
- 2.6 `ch10-qbi-entity-reporting` — keys: what the entity reports on the K-1 (QBI, W-2 wages, UBIA); a C corporation's income is not QBI
- 2.6 `ch10-qbi-limits` — keys: below-threshold computation: 20 percent of QBI, capped at 20 percent of taxable income less net capital gain
- 2.7 `ch10-nol` — keys: the 80 percent-of-taxable-income limit on post-2017 NOL carryforwards (computation)
- 2.7 `ch10-business-credits` — keys: the disabled access credit computation (50 percent of expenditures over $250 up to $10,250)
- 2.8 `ch09-basis-business-assets` — keys: cost basis of purchased equipment (price + sales tax + freight + installation; not later repairs)
- 2.8 `ch09-gain-loss-dispositions` — keys: amount realized includes liabilities the buyer assumes (computation)
- 2.8 `ch09-section-1231` — keys: the annual netting result (net gain = long-term capital gain, net loss = ordinary loss), no lookback
- 2.8 `ch09-recapture` — keys: OWNER of the §1245 computation (ordinary income = lesser of gain or depreciation taken)
- 2.8 `ch09-like-kind` — keys: recognized gain = lesser of realized gain or boot received (computation); real property only after 2017
- 2.8 `ch09-involuntary-conversions` — keys: the replacement periods (2 years; 3 years for condemned business or investment real property)
- 2.9 `ch06-financial-statements` — keys: balance sheet relationships (assets = liabilities + equity; retained earnings roll-forward)
- 2.9 `ch06-accounting-methods` — keys: who may use the cash method (C corporations and partnerships with a C corporation partner under the $32,000,000 test; tax shelters never)
- 2.9 `ch06-method-changes` — keys: the §481(a) adjustment (positive spread over 4 years; negative taken in full in the year of change)
- 2.10 `ch10-book-tax` — keys: OWNER of the Schedule M-1 computation (book income to taxable income)
- 2.10 `ch10-related-parties` — keys: §267 loss disallowance between related parties and the later gain reduction
- 2.11 `ch11-due-dates-extensions` — keys: the extended due dates by return type (1065, 1120-S, 1120)
- 2.11 `ch11-information-returns` — keys: OWNER of Form 8300 (more than $10,000 cash, related transactions, 15 days)
- 2.11 `ch11-deposits` — keys: the failure-to-deposit penalty tiers (§6656) or the small-liability pay-with-return rule, whichever the chapter teaches
- 2.12 `ch11-records-accountable-plans` — keys: accountable-plan requirements (business connection, substantiation within a reasonable time, return of excess) and the consequence of failing them
- 2.12 `ch11-entity-selection` — keys: C corporation vs pass-through tradeoffs (double tax at 21 percent plus dividends; losses stay in the corporation). Do NOT key the QBI computation
- 2.12 `ch11-aca-employer` — keys: the applicable large employer count (full-time + full-time equivalents, hours / 120) applied to new facts

### E1-d3 (Q80-100)

- 3.1 `ch12-fiduciary-taxpayers` — keys: OWNER of the 2026 estates-and-trusts rate schedule computation
- 3.1 `ch12-trust-types` — keys: simple vs complex trust definitions; a revocable grantor trust's income taxed to the grantor
- 3.1 `ch12-dni` — keys: the DNI computation (capital gains allocated to principal excluded; fees charged to principal still deducted)
- 3.2 `ch12-corpus-vs-income` — keys: capital gains and principal receipts vs income receipts under the governing instrument / state law
- 3.2 `ch12-k1-character` — keys: character flows pro rata (the beneficiary's share of tax-exempt interest computed)
- 3.2 `ch12-1041-filing` — keys: who must file Form 1041 (estate: $600 gross income; trust: any taxable income or $600 gross income or a nonresident alien beneficiary)
- 3.3 `ch12-501c-qualification` — keys: public charity vs private foundation (public support)
- 3.3 `ch12-exemption-application` — keys: the 27-month rule for retroactive recognition on Form 1023
- 3.3 `ch12-form-990` — keys: the Form 990-series due date (15th day of the 5th month) and the automatic extension
- 3.3 `ch12-ubti` — keys: what is an unrelated trade or business (trade or business, regularly carried on, not substantially related)
- 3.4 `ch13-plan-limits` — keys: OWNER of the §415(c) $72,000 and §402(g) $24,500 limits and the age-50 catch-up $8,000
- 3.4 `ch13-sep-simple` — keys: SEP contributions for common-law employees (25 percent of compensation, $360,000 compensation cap) computation
- 3.4 `ch13-prohibited-transactions` — keys: who is a disqualified person
- 3.4 `ch13-plan-types` — keys: defined benefit vs defined contribution features
- 3.5 `ch13-farm-income` — keys: sale of raised livestock held for draft, breeding or dairy (§1231 holding periods) vs ordinary farm income
- 3.5 `ch13-farm-depreciation` — keys: recovery classes and methods for farm machinery and equipment
- 3.5 `ch13-farm-tax` — keys: OWNER of the farmer estimated-tax rule (two-thirds gross income test; one payment by January 15 or file and pay by March 1)
- 3.6 `ch13-rental-income` — keys: advance rent and security deposits (when each is income)
- 3.6 `ch13-rental-property-types` — keys: residential (80 percent dwelling-unit test, 27.5 years) vs nonresidential (39 years)
- 3.6 `ch13-vacation-homes` — keys: the personal-use test (more than the greater of 14 days or 10 percent of fair-rental days)
- 3.6 `ch13-passive-allowance` — keys: OWNER of the $25,000 phase-out computation (50 percent of modified AGI over $100,000)

### E2-d1 (Q1-35)

- 1.1 `ch02-sole-proprietors` — keys: a disregarded single-member LLC: income tax as a sole proprietor, employment taxes on its own wages, owner's self-employment tax
- 1.1 `ch02-entity-types` — keys (2 items): per se corporations and associations; double taxation vs flow-through by entity type
- 1.2 `ch02-check-the-box` — keys: the 60-month limit after an elective change; a foreign entity's default classification by limited liability
- 1.2 `ch02-ein` — keys: when a new EIN is needed (incorporating, becoming a partnership) vs not (name or location change)
- 1.2 `ch02-tax-year` — keys: S corporation and personal service corporation required years; the §444 election (if taught)
- 1.3 `ch02-information-returns` — keys: OWNER of the $2,000 Form 1099-NEC/1099-MISC trigger for payments after 2025 (who must file, for what)
- 1.3 `ch02-hobby-rules` — keys: the factors that show a profit motive; tax result of a hobby (income included, expenses not deductible) as the chapter teaches it
- 1.4 `ch03-allocations` — keys: substantial economic effect / partner's interest; family partnership capital as a material income-producing factor
- 1.4 `ch03-flow-through` — keys: OWNER of the timing rule (partner includes items for the partnership year ending within the partner's year)
- 1.4 `ch03-distributions` — keys: basis of distributed property in a current distribution (lesser of the partnership's basis or the partner's outside basis less cash)
- 1.5 `ch03-contributions` — keys: contributed property subject to a liability that exceeds basis (deemed distribution, gain)
- 1.5 `ch03-outside-basis` — keys: the annual ordering of outside basis adjustments and a loss limited to basis (excess carried forward)
- 1.5 `ch03-partner-dealings` — keys: §707(b) losses between a partnership and a more-than-50-percent partner disallowed
- 1.6 `ch03-formation` — keys: capital accounts vs tax basis; when the partnership agreement may be modified (by the return's due date)
- 1.6 `ch03-dispositions` — keys: death of a partner (year closes for the deceased partner; successor's share) and the §754 election's effect
- 1.7 `ch03-filing-audit` — keys (2 items): the centralized audit regime (partnership representative's authority and qualifications) and the opt-out (100 or fewer statements, eligible partners, election on a timely return)
- 1.8 `ch04-filing-penalties` — keys: the late-payment penalty (0.5 percent per month) and how it interacts with the late-filing penalty in the same month
- 1.8 `ch04-estimated-tax` — keys: the large-corporation rule (prior-year safe harbor only for the first installment); required annual payment computation
- 1.8 `ch04-aet-minimum-tax` — keys: the minimum accumulated earnings credit ($250,000, or $150,000 for listed service corporations) less accumulated E&P (computation); Form 8827 is banned
- 1.9 `ch04-earnings-profits` — keys: OWNER of current-E&P adjustments (add tax-exempt income, subtract federal income tax, ADS depreciation difference) computation
- 1.9 `ch04-property-constructive` — keys: constructive dividends (personal use of corporate property, bargain sales, unreasonable pay)
- 1.9 `ch04-special-deductions` — keys: OWNER of the corporate charitable deduction computation (1 percent floor, 10 percent ceiling, 5-year carryforward)
- 1.9 `ch04-liquidations-redemptions` — keys: redemption tests (complete termination; substantially disproportionate 80 percent / 50 percent) computation
- 1.10 `ch04-section-351` — keys: services for stock (compensation income at FMV; the service provider not counted unless also transfers property)
- 1.10 `ch04-boot-liabilities-basis` — keys: §357(c) liabilities in excess of basis (gain = excess) computation
- 1.10 `ch04-controlled-closely-held` — keys: parent-subsidiary controlled group (80 percent) and what members share
- 1.11 `ch05-eligibility` — keys: eligible shareholders (estates, grantor trusts, QSSTs and ESBTs; not partnerships, corporations or nonresident aliens)
- 1.11 `ch05-election` — keys: shareholder consents (every person who is a shareholder on the election date, and earlier-year shareholders when retroactive)
- 1.11 `ch05-pass-through` — keys: OWNER of the per-share, per-day allocation computation when stock changes hands
- 1.11 `ch05-shareholder-basis` — keys: loan basis (losses beyond stock basis reduce debt basis; later income restores debt basis first)
- 1.11 `ch05-distributions` — keys: OWNER of the with-accumulated-E&P ordering (AAA, then E&P as dividend, then basis) computation
- 1.11 `ch05-termination` — keys: termination by an ineligible shareholder (effective on the day it happens; short years)
- 1.11 `ch05-entity-taxes` — keys: the excess passive investment income tax (25 percent of gross receipts with accumulated E&P) and the 3-year termination rule

### E2-d2 (Q36-79)

- 2.1 `ch06-gross-receipts` — keys: sales tax collected and recoveries of previously deducted items (tax-benefit rule) on new facts
- 2.1 `ch06-cogs` — keys: inventory valuation (cost; lower of cost or market; FIFO/LIFO identification)
- 2.1 `ch06-unicap` — keys: which costs are capitalized (direct plus allocable indirect production costs) and which are not (selling, advertising)
- 2.1 `ch06-at-risk` — keys: qualified nonrecourse financing for real property counts as at risk; other nonrecourse debt does not
- 2.1 `ch06-business-cod` — keys: the order of tax-attribute reduction after an excluded discharge
- 2.2 `ch07-compensation` — keys (1 item): family employees (sole proprietor's child under 18: no FICA; under 21: no FUTA; spouse employee)
- 2.2 `ch07-fringe-benefits` — keys (2 items): OWNER of the qualified transportation fringe ($340 a month) and the 2-percent S corporation shareholder's health insurance (wages, not FICA if paid under a plan)
- 2.3 `ch07-rent` — keys: OWNER of the self-rental recharacterization (rent from property used in the taxpayer's own active business is nonpassive)
- 2.3 `ch07-travel-meals-gifts` — keys: tax home and the temporary vs indefinite (more than 1 year) assignment rule
- 2.3 `ch07-vehicles` — keys: OWNER of the 72.5-cents standard mileage computation for 2026 (business miles only; parking and tolls added)
- 2.3 `ch07-insurance-taxes-bad-debts` — keys: business bad debts (specific charge-off; a cash-method taxpayer cannot deduct unpaid fees never included in income)
- 2.4 `ch07-employment-taxes` — keys (2 items): OWNER of FUTA (6.0 percent on the first $7,000, up to 5.4 percent credit, net 0.6 percent computation; Form 940)
- 2.5 `ch08-macrs` — keys: the mid-quarter convention test (more than 40 percent of the year's depreciable basis in the last quarter) and its effect
- 2.5 `ch08-section-179` — keys: the business-income limit and carryforward; the limits applied at both the partnership and the partner level
- 2.5 `ch08-bonus` — keys: OWNER of the cost-recovery ordering computation (§179 first, then bonus on the rest, then MACRS)
- 2.5 `ch08-depreciation-basics` — keys: "allowed or allowable" reduces basis; idle property still depreciates
- 2.5 `ch08-listed-property` — keys: what is and is not listed property (passenger automobiles; computers excluded)
- 2.5 `ch08-amortization` — keys: organizational costs (§248) and §197 intangibles (15 years)
- 2.5 `ch08-correcting-errors` — keys: an impermissible method used for two or more years is changed on Form 3115 with a §481(a) adjustment
- 2.5 `ch08-repair-regs` — keys: the routine maintenance safe harbor (recurring, expected more than once in the class life / 10 years for buildings)
- 2.5 `ch08-depletion` — keys: OWNER of the cost depletion computation (adjusted basis / total units x units sold)
- 2.6 `ch10-qbi-entity-reporting` — keys: guaranteed payments and an S corporation shareholder's wages are not QBI
- 2.6 `ch10-qbi-limits` — keys: OWNER of the above-range W-2 wage / UBIA limit computation (greater of 50 percent of W-2 wages or 25 percent plus 2.5 percent of UBIA)
- 2.7 `ch10-nol` — keys: no carryback (except farming losses, 2 years) and indefinite carryforward
- 2.7 `ch10-business-credits` — keys: OWNER of the small employer health insurance credit rules (fewer than 25 FTEs, average wage limit $34,100 for 2026 phase-out, 50 percent rate)
- 2.8 `ch09-basis-business-assets` — keys: lump-sum purchase allocation by relative fair market value / §1060 classes (computation)
- 2.8 `ch09-converted-property` — keys: OWNER of converted-property basis (lesser of FMV or adjusted basis at conversion for depreciation and loss)
- 2.8 `ch09-section-1231` — keys: OWNER of the 5-year lookback (net §1231 gain recharacterized as ordinary to the extent of unrecaptured §1231 losses) computation
- 2.8 `ch09-recapture` — keys: OWNER of §1250 / §291 recapture on real property (unrecaptured §1250 gain for individuals; 20 percent for C corporations, if taught)
- 2.8 `ch09-like-kind` — keys: OWNER of the replacement-property basis computation (deferred gain carried over)
- 2.8 `ch09-involuntary-conversions` — keys: OWNER of the recognized-gain computation when proceeds are not fully reinvested
- 2.9 `ch06-financial-statements` — keys: income statement and year-to-year comparison (gross profit percentage) computation
- 2.9 `ch06-accounting-methods` — keys: accrual method: the all-events test and economic performance; advance payments (one-year deferral)
- 2.9 `ch06-method-changes` — keys: automatic vs non-automatic consent (Form 3115 filing and copy rules)
- 2.10 `ch10-pass-through-reporting` — keys: separately stated items and nondeductible expenses on the K-1 (effect on basis)
- 2.10 `ch10-book-tax` — keys: Schedule M-2 / M-3 (who files M-3: $10 million of total assets, if taught)
- 2.11 `ch11-late-filing-penalties` — keys: the §6721 information-return penalty per return ($340 general; $60 if corrected within 30 days; $130 corrected later; do NOT print the "August 1" date) computation
- 2.11 `ch11-international-returns` — keys: which international information return fits which foreign relationship (Forms 5471, 5472, 8865 as the chapter teaches them)
- 2.11 `ch11-information-returns` — keys: OWNER of the Form 1099-K threshold (more than $20,000 AND more than 200 transactions)
- 2.12 `ch11-records-accountable-plans` — keys: record retention periods (3 years general, 4 years employment tax, asset records until the limitation period for the year of disposition)
- 2.12 `ch11-methods-workers` — keys: worker classification (behavioral, financial, relationship factors; Form SS-8)
- 2.12 `ch11-timing-planning` — keys: OWNER of §179 vs bonus planning (§179 limited by taxable income; bonus can create a loss)

### E2-d3 (Q80-100)

- 3.1 `ch12-trust-types` — keys: the exemption amounts by fiduciary type ($600 estate, $300 simple trust, $100 complex trust; qualified disability trust $5,300) where the chapter teaches them
- 3.1 `ch12-distribution-deduction` — keys: OWNER of the distribution-deduction computation (lesser of distributions or DNI, less tax-exempt share)
- 3.1 `ch12-fiduciary-deductions` — keys: trustee and tax-preparation fees and costs unique to a trust; the charitable deduction with no percentage limit
- 3.2 `ch12-corpus-vs-income` — keys: depreciation and extraordinary receipts allocated between income and principal
- 3.2 `ch12-k1-character` — keys: OWNER of the tier system (first-tier required income, then second-tier pro rata)
- 3.2 `ch12-1041-filing` — keys: OWNER of the Form 1041 due date (15th day of the 4th month) and extension; estates may choose a fiscal year, trusts generally calendar
- 3.3 `ch12-501c-qualification` — keys: the political campaign bar and lobbying ("no substantial part")
- 3.3 `ch12-exemption-application` — keys: Form 1024 (or 1024-A) for non-501(c)(3) organizations; who need not apply (churches)
- 3.3 `ch12-form-990` — keys: OWNER of the §6652(c) late-return penalty computation ($25 a day, cap lesser of $13,000 or 5 percent of gross receipts; $130 a day / $66,500 over $1,339,500)
- 3.3 `ch12-ubti` — keys: the UBTI exceptions (volunteer labor, donated goods, convenience) and modifications (dividends, interest, rents from real property)
- 3.4 `ch13-sep-simple` — keys: OWNER of the self-employed SEP computation (net SE earnings less half SE tax, times the plan rate)
- 3.4 `ch13-nondiscrimination` — keys: the highly compensated employee definition ($160,000 lookback, 5-percent owner)
- 3.4 `ch13-plan-types` — keys: nonqualified deferred compensation (employer deducts when the employee includes)
- 3.4 `ch13-plan-limits` — keys: the $360,000 compensation limit in a contribution computation
- 3.5 `ch13-farm-disaster` — keys: drought-related livestock sales (1-year deferral; 4-year replacement for involuntary conversion)
- 3.5 `ch13-farm-rental` — keys: Form 4835 for a landowner who does not materially participate (no SE tax)
- 3.5 `ch13-farm-income` — keys: crop insurance proceeds deferral election and patronage dividends
- 3.6 `ch13-rental-income` — keys: repairs vs improvements and expenses paid by the tenant
- 3.6 `ch13-passive-allowance` — keys: active participation (10 percent ownership, management decisions) and the married-filing-separately rule
- 3.6 `ch13-real-estate-professional` — keys: OWNER of the two tests (more than half of personal services and more than 750 hours in real property trades in which the taxpayer materially participates)
- 3.6 `ch13-vacation-homes` — keys: rented fewer than 15 days (income excluded, no rental expenses)

### E3-d1 (Q1-35)

- 1.1 `ch02-sole-proprietors` — keys: spouses in a community-property state; Schedule C reporting and self-employment tax of a sole proprietor
- 1.1 `ch02-entity-types` — keys (2 items): what is (and is not) a partnership (joint venture vs mere co-ownership or expense sharing); tax-exempt entities and associations other than per se corporations
- 1.2 `ch02-check-the-box` — keys: late-election relief and who signs Form 8832 (as the chapter teaches)
- 1.2 `ch02-ein` — keys: how and where an EIN is obtained (online, Form SS-4; responsible party)
- 1.2 `ch02-tax-year` — keys: 52-53 week years, changing a tax year (Form 1128) and short-period returns
- 1.3 `ch02-information-returns` — keys: OWNER of backup withholding (24 percent) and TIN solicitation (Form W-9)
- 1.3 `ch02-hobby-rules` — keys: the Form 5213 postponement election and the activities it covers
- 1.4 `ch03-distributions` — keys: liquidating distributions (loss only when only cash, unrealized receivables and inventory are received)
- 1.4 `ch03-self-employment` — keys: items excluded from a partner's self-employment earnings (rental income, dividends, capital gains)
- 1.4 `ch03-allocations` — keys: §704(c) built-in gain allocated to the contributing partner; varying interests during the year
- 1.5 `ch03-contributions` — keys: services for a capital interest (ordinary income at value) vs a profits interest
- 1.5 `ch03-outside-basis` — keys: recourse vs nonrecourse liability shares; a decrease in a partner's liability share as a deemed distribution
- 1.5 `ch03-partner-dealings` — keys: a guaranteed payment that creates or increases a partnership loss (partner reports both); sales between a partnership and a more-than-50-percent partner producing ordinary gain
- 1.6 `ch03-formation` — keys: written or oral agreements; the LLC/LP partner roles not keyed by E1
- 1.6 `ch03-dispositions` — keys: technical termination concepts as taught (business no longer carried on; final return due date) and retirement payments (§736)
- 1.7 `ch03-filing-audit` — keys (2 items): partnership cancellation of debt (reported by the partnership, exclusions applied at the partner level) and administrative adjustment requests / push-out as taught
- 1.8 `ch04-filing-penalties` — keys: OWNER of who must file Form 1120 and its regular due date (15th day of the 4th month; fiscal-year rule as the chapter states it)
- 1.8 `ch04-estimated-tax` — keys: the underpayment penalty (Form 2220) and the annualized / seasonal methods if taught
- 1.8 `ch04-aet-minimum-tax` — keys: reasonable needs of the business and the minimum tax credit carryforward concept (not Form 8827's number)
- 1.9 `ch04-earnings-profits` — keys: distributions in excess of E&P (return of capital, then capital gain) when current E&P is negative and accumulated E&P is positive
- 1.9 `ch04-property-constructive` — keys: distribution of loss property (no loss recognized by the corporation)
- 1.9 `ch04-special-deductions` — keys: the 65 percent deduction for a 20-percent-or-more owner and the taxable-income limitation (and its NOL exception) computation
- 1.9 `ch04-liquidations-redemptions` — keys: the corporation's gain or loss in a complete liquidation; §332 subsidiary liquidation (80 percent parent)
- 1.10 `ch04-section-351` — keys: the corporation's basis in property received (§362: transferor's basis plus gain recognized)
- 1.10 `ch04-boot-liabilities-basis` — keys: OWNER of the shareholder's stock basis computation after a §351 exchange (property basis + gain - boot - liabilities)
- 1.10 `ch04-controlled-closely-held` — keys: personal service corporations and personal holding company concepts as taught (not the closely-held definition, which is banned)
- 1.11 `ch05-eligibility` — keys: one class of stock (differences in voting rights allowed) and qualified subchapter S subsidiaries
- 1.11 `ch05-election` — keys: Form 1120-S due date and extension; late-election relief as taught
- 1.11 `ch05-pass-through` — keys: OWNER of shareholder-employee reasonable wages and how S corporation wages vs distributions are treated (do not key the 2-percent shareholder health insurance, E2-d2's)
- 1.11 `ch05-shareholder-basis` — keys: suspended losses carried forward and basis built from a contribution of property or cash
- 1.11 `ch05-distributions` — keys: the AAA (adjusted for losses; distributions cannot make it negative) and the election to distribute E&P first
- 1.11 `ch05-termination` — keys: the 5-year wait to re-elect and inadvertent-termination relief
- 1.11 `ch05-entity-taxes` — keys: OWNER of the §6699 late S corporation return penalty computation ($260 x shareholders x months, 12-month cap); S corporation debt discharge tested at the corporate level

### E3-d2 (Q36-79)

- 2.1 `ch06-gross-receipts` — keys: damages, insurance for lost profits, lease cancellation payments and other income items the chapter lists
- 2.1 `ch06-cogs` — keys: the small-business inventory exception (non-incidental materials and supplies or books method) under the $32,000,000 test, applied to new facts
- 2.1 `ch06-unicap` — keys: producers vs resellers; which taxpayers fall under §263A
- 2.1 `ch06-at-risk` — keys: suspended at-risk losses carried forward; recapture when the at-risk amount falls below zero
- 2.1 `ch06-business-cod` — keys: qualified real property business indebtedness (not for C corporations) and the purchase-price reduction rule on new facts
- 2.2 `ch07-compensation` — keys (2 items): statutory employees (who, and which taxes apply); deduction timing for compensation to related cash-method persons only if not E1's
- 2.2 `ch07-fringe-benefits` — keys (1 item): working condition fringe and no-additional-cost or qualified employee discount
- 2.3 `ch07-vehicles` — keys: actual expenses vs standard mileage switching rules; the 35-cents-per-mile depreciation component reducing basis (computation)
- 2.3 `ch07-interest` — keys: who is exempt from §163(j) (the $32,000,000 test; tax shelters never) and floor plan financing
- 2.3 `ch07-insurance-taxes-bad-debts` — keys: deductible taxes vs nondeductible fines and penalties; insurance premiums
- 2.3 `ch07-home-office` — keys: regular and exclusive use, principal place of business, the gross-income limit and the day-care / inventory storage exceptions
- 2.4 `ch07-employment-taxes` — keys (2 items): OWNER of deposit schedules (lookback period, $50,000 monthly vs semiweekly, $100,000 next-day rule) and Form 941 quarterly due dates
- 2.5 `ch08-macrs` — keys (2 items): real property (27.5 / 39 years, straight line, mid-month) computation; when ADS is required as the chapter teaches
- 2.5 `ch08-section-179` — keys: eligible vs ineligible §179 property and the $32,000 SUV cap
- 2.5 `ch08-bonus` — keys: electing out of bonus by class (effect on later years; no income limit on bonus)
- 2.5 `ch08-listed-property` — keys: OWNER of excess-depreciation recapture when listed-property business use falls to 50 percent or less
- 2.5 `ch08-amortization` — keys: §174A domestic research or experimental expenditures (deducted for years beginning after 2024) vs foreign research (15 years)
- 2.5 `ch08-correcting-errors` — keys: a one-year error is fixed by amended return; what is NOT a method change
- 2.5 `ch08-repair-regs` — keys: the unit of property and building systems (no de minimis dollar amounts: GAP)
- 2.5 `ch08-depletion` — keys: who may take percentage depletion and when the larger of cost or percentage applies (no computation already in E1/E2)
- 2.6 `ch10-qbi-entity-reporting` — keys: what is QBI (not investment income, not capital gains); the $400 minimum deduction for 2026 (at least $1,000 of active QBI)
- 2.6 `ch10-qbi-limits` — keys: OWNER of the SSTB rule (applicable-percentage phase-in computation inside $201,750-$276,750 or $403,500-$553,500; no QBI above the range)
- 2.7 `ch10-nol` — keys: pass-through losses are not entity NOLs; the excess business loss threshold ($256,000 / $512,000) turning into an NOL carryforward
- 2.7 `ch10-business-credits` — keys: the general business credit carryback (1 year) and carryforward (20 years); research credit or foreign tax credit overview as taught
- 2.8 `ch09-basis-business-assets` — keys: self-constructed assets (labor, materials, capitalized costs)
- 2.8 `ch09-gain-loss-dispositions` — keys: holding period of 1 year or less (ordinary gain or loss); allocation on the sale of a business
- 2.8 `ch09-section-1231` — keys: what is §1231 property (held more than 1 year; livestock 12 / 24 months; not inventory)
- 2.8 `ch09-recapture` — keys: dispositions that do or do not trigger recapture (gift, death, installment sale recapture in the year of sale)
- 2.8 `ch09-like-kind` — keys: OWNER of the 45-day identification and 180-day exchange deadlines, the related-party 2-year rule and Form 8824
- 2.8 `ch09-involuntary-conversions` — keys: condemned real property's like-kind replacement standard and business casualty losses (adjusted basis rule)
- 2.9 `ch06-financial-statements` — keys: business activity (NAICS) codes; the depreciation link between the balance sheet and the income statement
- 2.9 `ch06-accounting-methods` — keys: hybrid methods and the 12-month rule for prepaid expenses
- 2.9 `ch06-method-changes` — keys: what is and is not a change in method (error corrections are not); the year of change
- 2.10 `ch10-related-parties` — keys: §267(a)(2) accrued expenses owed to a related cash-method party (deduction deferred until paid); owner loans as debt vs equity
- 2.10 `ch10-pass-through-reporting` — keys: guaranteed payments and tax-exempt income on the K-1 (character kept)
- 2.11 `ch11-due-dates-extensions` — keys: an extension of time to file is not an extension to pay (interest and the late-payment penalty from the original date)
- 2.11 `ch11-information-returns` — keys: corrected information returns and the payee statement rules as taught (not Form 8300, 1099-K or the $2,000 trigger)
- 2.11 `ch11-international-returns` — keys: Form 5472 for a 25-percent foreign-owned U.S. corporation (a different fact pattern from the chapter item)
- 2.12 `ch11-entity-selection` — keys: commingling and owner-salary planning in an S corporation as the chapter teaches
- 2.12 `ch11-life-cycle-transfers` — keys: moving property into or out of the business (corporate distribution of appreciated property; closing the business)
- 2.12 `ch11-methods-workers` — keys: accounting-method advice (cash method eligibility for a growing business) on new facts

### E3-d3 (Q80-100)

- 3.1 `ch12-trust-types` — keys: foreign trusts and abusive or fraudulent trust arrangements as taught
- 3.1 `ch12-distribution-deduction` — keys: OWNER of the 65-day election
- 3.1 `ch12-dni` — keys: tax-exempt interest in DNI and the deduction reduced by it (computation)
- 3.2 `ch12-corpus-vs-income` — keys: fees and expenses split between income and principal
- 3.2 `ch12-k1-character` — keys: the beneficiary's year of inclusion (trust year ending within the beneficiary's year) and the K-1 separately stated items
- 3.2 `ch12-1041-filing` — keys: Form 1041 penalties and estimated tax (estates exempt for the first 2 years) as taught
- 3.3 `ch12-501c-qualification` — keys: types other than 501(c)(3) (501(c)(4), (c)(6), (c)(7) and others as taught)
- 3.3 `ch12-exemption-application` — keys: Form 1023 basics not E1's (who files, what it establishes)
- 3.3 `ch12-form-990` — keys: automatic revocation after 3 consecutive years of not filing and which returns fit which organizations (no 990-N / 990-EZ dollar thresholds: GAP)
- 3.3 `ch12-ubti` — keys: OWNER of the UBTI computation ($1,000 specific deduction; Form 990-T filing at $1,000 of gross income; corporate vs trust rates) and debt-financed income
- 3.4 `ch13-sep-simple` — keys: OWNER of SIMPLE IRA rules (100-employee limit, 3 percent match or 2 percent nonelective, $17,000 deferral and catch-ups, 25 percent additional tax in the first 2 years)
- 3.4 `ch13-plan-limits` — keys: the ages 60-63 catch-up ($11,250) and the Roth catch-up wage threshold ($150,000) as taught
- 3.4 `ch13-nondiscrimination` — keys: coverage and reporting (Form 5500 series) and key employees ($235,000)
- 3.4 `ch13-prohibited-transactions` — keys: OWNER of the §4975 excise taxes (15 percent first tier, 100 percent second tier) computation
- 3.5 `ch13-farm-tax` — keys: Schedule J income averaging and the farm optional method for Schedule SE as taught
- 3.5 `ch13-farm-income` — keys: agricultural program and conservation payments; Commodity Credit Corporation loans as taught
- 3.5 `ch13-farm-depreciation` — keys: single-purpose agricultural structures vs general-purpose farm buildings
- 3.6 `ch13-vacation-homes` — keys: OWNER of the expense allocation computation (rental days / total days of use)
- 3.6 `ch13-passive-allowance` — keys: suspended passive losses freed on a fully taxable disposition to an unrelated party
- 3.6 `ch13-real-estate-professional` — keys: material participation in each rental unless the aggregation election; how spouses meet the tests
- 3.6 `ch13-rental-income` — keys: property rented below fair rental value to a relative / not for profit (as taught)

## 4. Fact ownership (overrides any slice)

| Fact | Taught in | Owner lane |
|---|---|---|
| Form 1065 due date and 7004 extension; §6698 penalty | ch03, ch11 | E1-d1 |
| Extended due dates by return type | ch11, ch03, ch04, ch05 | E1-d2 |
| Extension to file is not to pay | ch04, ch11 | E3-d2 |
| Form 1120 regular due date and who files | ch04, ch11 | E3-d1 |
| §6699 S corporation late-return penalty | ch05, ch11 | E3-d1 |
| §6721 information-return penalty | ch11 | E2-d2 |
| W-2 / 1099-NEC January 31 date | ch02, ch11 | E1-d1 |
| $2,000 Form 1099 trigger | ch02, ch11 | E2-d1 |
| Form 1099-K $20,000 and 200 | ch02, ch11 | E2-d2 |
| Backup withholding 24 percent | ch02, ch11 | E3-d1 |
| Form 8300 | ch11 | E1-d2 |
| FICA rates and $184,500 base; Additional Medicare Tax | ch07, ch11 | E1-d2 |
| FUTA | ch07, ch11 | E2-d2 |
| Deposit schedules and 941 due dates | ch07, ch11 | E3-d2 |
| FTD penalty / small-liability rule | ch11 | E1-d2 |
| Partner SE earnings | ch03 | E1-d1 (exclusions: E3-d1) |
| S corporation shareholder-employee reasonable wages | ch05, ch07, ch11 | E3-d1 |
| C corporation officer reasonable compensation | ch07 | E1-d2 |
| 2-percent shareholder health insurance | ch05, ch07 | E2-d2 |
| §179 at the partnership / S corporation level | ch03, ch05, ch08 | E2-d2 |
| Separately stated items (partnership) / (S corporation) | ch03, ch05, ch10 | E1-d1 (d2 lanes key only the K-1 basis effect, E2-d2) |
| Business COD insolvency computation | ch03, ch05, ch06 | E1-d2 |
| Partnership COD at the partner level | ch03 | E3-d1 |
| S corporation COD at the corporate level | ch05 | E3-d1 |
| Sale recapture §1245 / §1250 | ch08, ch09 | E1-d2 / E2-d2 (ch08-recapture keys business-use recapture only) |
| Corporate charitable deduction | ch04 | E2-d1 |
| QBI computations | ch10, ch11 | E1-d2 (below threshold) / E2-d2 (W-2/UBIA) / E3-d2 (SSTB, $400 minimum) |
| NOL 80 percent limit | ch04, ch10, ch11 | E1-d2 |
| Excess business loss | ch10, ch13 | E3-d2 |
| §163(j) computation / small-business exemption | ch07 | E1-d2 / E3-d2 |
| $32,000,000 gross receipts test applied to cash method | ch06, ch11 | E1-d2 (ch06) / E3-d2 (ch11 advice angle) |
| Passive $25,000 phase-out | ch13 | E1-d3 |
| Self-rental | ch07, ch13 | E2-d2 |
| Real estate professional tests | ch13 | E2-d3 (aggregation and spouses: E3-d3) |
| Trust rate schedule computation | ch12 | E1-d3 |
| UBTI tax computation | ch12 | E3-d3 |
| Retirement plan limits $72,000 / $24,500 / $8,000 | ch13 | E1-d3 |
| SEP self-employed computation | ch13 | E2-d3 |
| SIMPLE rules | ch13 | E3-d3 |
| Farmer estimated tax | ch13 | E1-d3 |
| Start-up / organizational costs | ch08, ch11 | E1-d2 / E2-d2 |

**Name pools and lanes do not change these rules.** Before you finish, search the
other lanes' slices above for each of your keys: if the fact is listed under another
lane, re-key the item on a fact in your own slice.
