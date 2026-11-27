# Chapter 10: QBI, NOLs, Business Credits and Book-Tax Reconciliation

<!-- drafting-notes: Domain d2, 34 items (2.6 x12 Q1-Q12, 2.7 x10 Q13-Q22, 2.10 x12 Q23-Q34), PLAN.md sections 3-4, no figures. Drafted 2026-11-24 per WRITER-BRIEF.md. 2026 figures read in tools/refcache: QBI thresholds and phase-in ends (rp_2025_32 section 4.26), $400 minimum and $1,000 floor (usc26_199a (i); pl119_21 section 70105), section 45R wage amount $34,100 (rp_2025_32 section 4.09), excess business loss threshold (rp_2025_32 section 4.31). Statutory rates and limits read in usc26_199a, 172, 38, 41, 44, 45r, 267, 702, 707. Schedule M-1/M-2/M-3 and K-1 reporting mechanics come from the 2025 Form 1065/1120/1120-S/8995 instructions as rule sources only: no 2025 dollar figure, filing threshold, line number or K-1 code is printed (the Schedule M-3 and Schedule L asset thresholds are taught as "check the 2026 instructions"). Part 1 (Ch8) taught the QBI deduction from the individual's side; this chapter teaches it from the pass-through entity's side with new scenarios. Ledger: sme/10-qbi-nol-credits-financial-records.md. -->

The three topics in this chapter look unrelated, but they share one habit of thought: a business's tax picture is assembled in layers. The entity figures its income and its credits; the owners finish the job on their own returns; and somewhere along the way the books kept for the business must be tied back to the numbers on the return. A preparer who knows which layer owns each step can answer most of these exam questions without a calculator.

Everything below states the rules as the exam tests them for tax year 2026. Use the examples to practice; before relying on any of it for a real client, read the current form instructions.

## The QBI deduction from the entity's side (2.6) {#ch10-qbi-entity-reporting}

Section 199A gives a deduction for qualified business income (QBI), and only **taxpayers other than corporations** can claim it [VERIFY: usc26_199a ((a))]. Individuals, and some trusts and estates, claim it. A C corporation never does; it already pays the flat 21 percent corporate rate [VERIFY: usc26_11 ((b))]. A partnership or S corporation does not claim it either: the deduction is figured by each owner, so the entity's job is to hand each owner the pieces [VERIFY: i1065 (Section 199A information)].

**What the entity reports.** On a statement attached to each owner's Schedule K-1, the partnership or S corporation reports, for each trade or business, the owner's share of [VERIFY: i1065 (Section 199A information)]:

- qualified items of income, gain, deduction and loss;
- W-2 wages properly allocable to QBI;
- the unadjusted basis immediately after acquisition (UBIA) of qualified property;
- whether the business is a specified service trade or business (SSTB).

The entity cannot finish the computation because it does not know the owner's taxable income, filing status or other businesses. That is the reason the deduction lives on the owner's return.

**What QBI is and is not.** QBI is the net amount of income, gain, deduction and loss that a qualified U.S. business produces [VERIFY: usc26_199a ((c)(1), (c)(3)(A))]. It leaves out [VERIFY: usc26_199a ((c)(3)(B), (c)(4))]:

- capital gains and losses, including section 1231 gain treated as capital gain;
- dividends, and interest that does not belong to the business's operations (an investment account, for instance);
- the owner's own pay from an S corporation (**reasonable compensation**);
- a partner's **guaranteed payments** for services (section 707(c)), which the partnership owes whether or not it has income.

The compensation rules follow from what those payments are. A guaranteed payment and an S corporation owner's wages are pay for the owner's labor, and section 199A is meant to reward business profits, not wages. The same wages the S corporation pays its owner-employee do count as **W-2 wages** of the business for the wage limit discussed next, because they are wages the business paid [VERIFY: usc26_199a ((b)(4)(A))].

**Worked example.** A partner's Schedule K-1 shows $90,000 of ordinary business income, a $30,000 guaranteed payment for services, $6,000 of net section 1231 gain that is treated as long-term capital gain, and $1,200 of interest on the partnership's investment account. Only the $90,000 is QBI.

**Qualified property and UBIA.** Qualified property is tangible, depreciable property the business holds at year-end and used during the year to produce QBI, whose depreciable period has not ended. The depreciable period runs from the placed-in-service date to the later of 10 years after that date or the last day of the last full year of the asset's MACRS recovery period [VERIFY: usc26_199a ((b)(6))]. UBIA is generally the asset's original cost basis, not reduced by depreciation. **Land is not qualified property**, because it is not depreciable.

## QBI limits, thresholds and the SSTB rule (2.6) {#ch10-qbi-limits}

**The basic amount.** For each qualified trade or business, the deductible amount starts at **20 percent of QBI** [VERIFY: usc26_199a ((b)(2)(A))]. The total deduction cannot exceed 20 percent of the owner's taxable income minus net capital gain [VERIFY: usc26_199a ((a)(2))].

**The 2026 thresholds.** Below the threshold, the wage and property limit does not apply at all. Above the end of the phase-in range it applies in full [VERIFY: usc26_199a ((b)(3))].

| Filing status (tax year 2026) | Threshold | End of phase-in range |
|---|---|---|
| Married filing jointly | $403,500 | $553,500 |
| Married filing separately | $201,775 | $276,775 |
| All other returns | $201,750 | $276,750 |

[VERIFY: rp_2025_32 (§4.26)]

The phase-in range is $150,000 wide for a joint return and $75,000 wide for everyone else [VERIFY: usc26_199a ((b)(3)(B)(i))].

**The W-2 wage and UBIA limit.** Above the range, the deductible amount for each business is the **lesser** of 20 percent of its QBI or the **greater** of [VERIFY: usc26_199a ((b)(2)(B))]:

- 50 percent of the business's W-2 wages, or
- 25 percent of its W-2 wages plus 2.5 percent of the UBIA of its qualified property.

The second test exists for capital-heavy businesses, such as a real estate partnership with a large building and few employees.

**Worked example.** A single partner has 2026 taxable income of $420,000. Her share of a manufacturing partnership's QBI is $250,000, of its W-2 wages $70,000 and of its UBIA $900,000. Twenty percent of QBI is 0.2 x 250,000 = 50,000. Fifty percent of wages is 0.5 x 70,000 = 35,000. The other test is 0.25 x 70,000 = 17,500 plus 0.025 x 900,000 = 22,500, for 40,000. The greater limit is $40,000, which is less than $50,000, so her deduction from this business is $40,000.

**Inside the phase-in range.** Between the threshold and the end of the range, the limit comes in gradually. Work out how far into the range the owner's taxable income sits, as a fraction of the range's width. Then cut 20 percent of QBI by that fraction of the gap between 20 percent of QBI and the full limit [VERIFY: usc26_199a ((b)(3)(B)(ii)-(iii))].

**Specified service trades or businesses.** An SSTB is a business whose services fall in fields such as health, law, accounting, actuarial science, performing arts, consulting, athletics, financial services and brokerage services, or one whose principal asset is the reputation or skill of its owners or employees; investing, investment management and dealing in securities or commodities are on the list too [VERIFY: usc26_199a ((d)(2))] [VERIFY: i8995 (SSTBs excluded)]. The statute expressly takes **engineering and architecture** off the list it borrows, so those firms are not SSTBs [VERIFY: usc26_199a ((d)(2)(A))].

- Under the threshold, the SSTB label changes nothing.
- Inside the phase-in range, only an applicable percentage of the SSTB's QBI, W-2 wages and UBIA counts [VERIFY: usc26_199a ((d)(3))].
- **Past the end of the range, the owner gets nothing** from that SSTB.

The SSTB label is decided at the entity, but the consequence depends on each owner's taxable income. Two partners in the same law firm can have very different results.

**The $400 minimum.** Starting with tax years beginning after December 31, 2025, an owner with **$1,000 or more** of QBI from **active** qualified businesses (ones the owner **materially participates** in) is allowed no less than **$400** [VERIFY: usc26_199a ((i))] [VERIFY: pl119_21 (§70105)]. Both amounts are indexed for inflation only for years beginning after 2026 [VERIFY: rp_2025_32 (§2.12)]. A limited partner who does not materially participate cannot use the minimum.

**Losses.** If an owner's combined QBI for the year is negative, the net loss carries to the next year as a loss from a qualified business [VERIFY: usc26_199a ((c)(2))].

## Net operating losses (2.7) {#ch10-nol}

A net operating loss (NOL) arises when a taxpayer's deductions, as section 172 adjusts them, exceed its gross income for the year.

**Carryforward, not carryback.** An NOL that arose in a tax year beginning after 2017 is carried **forward to each later year with no time limit** [VERIFY: usc26_172 ((b)(1)(A)(ii)(II))]. There is generally **no carryback**. The main exception is a **farming loss**, which is carried back **2 years**, unless the taxpayer elects out on a timely filed return for the loss year [VERIFY: usc26_172 ((b)(1)(B))].

**The 80 percent limit.** For a tax year beginning after 2020, the deduction for NOLs from post-2017 years is limited to **80 percent** of taxable income figured without the NOL deduction itself and without the section 199A and section 250 deductions [VERIFY: usc26_172 ((a)(2))]. The unused part carries forward.

**Worked example.** A C corporation enters 2026 with a $300,000 NOL carryforward from 2024. Its 2026 taxable income before the NOL deduction is $250,000. The limit is 0.8 x 250,000 = 200,000, so it deducts $200,000, pays tax on $50,000, and carries 300,000 - 200,000 = 100,000 to 2027.

**Who owns the NOL.** Only a taxpayer that pays the income tax has an NOL. A **C corporation** computes and carries its own. A **partnership or S corporation does not**: its loss passes through on the Schedule K-1s, and each owner deducts it, subject to the owner's basis, at-risk and passive-activity limits [VERIFY: usc26_702 ((a)(8))]. Any NOL then arises on the owner's return. For an individual owner, business losses above the **2026 excess business loss threshold of $256,000 ($512,000 for a joint return)** are not deducted in the year; the excess is treated as part of the owner's NOL carryforward [VERIFY: rp_2025_32 (§4.31)].

## General business credits (2.7) {#ch10-business-credits}

Section 38 gathers dozens of business credits into one **general business credit**: the carryforwards brought into the year, the current year's credits and any carrybacks [VERIFY: usc26_38 ((a))]. The components include the research credit, the disabled access credit and the small employer health insurance credit [VERIFY: usc26_38 ((b))]. A credit reduces tax dollar for dollar, which makes it worth more than a deduction of the same amount.

**The tax-liability limit.** The general business credit for a year cannot exceed the taxpayer's net income tax minus the **greater** of [VERIFY: usc26_38 ((c)(1))]:

- the tentative minimum tax, or
- **25 percent** of the net regular tax liability above **$25,000**.

Unused credit is carried to other years; check the current Form 3800 instructions for the carryback and carryforward periods.

**Worked example.** A C corporation's net income tax and net regular tax liability are both $120,000, and it has no tentative minimum tax. The 25 percent figure is 120,000 - 25,000 = 95,000, then 0.25 x 95,000 = 23,750. Its general business credit is limited to 120,000 - 23,750 = 96,250 for 2026.

**Disabled access credit (section 44).** An **eligible small business** (prior-year gross receipts of $1,000,000 or less, or no more than 30 full-time employees in the prior year, and an election) gets a credit of **50 percent of eligible access expenditures above $250 but not above $10,250**, so the most it can be is $5,000 a year [VERIFY: usc26_44 ((a)-(b))]. Eligible costs are reasonable amounts spent to comply with the Americans with Disabilities Act: removing barriers, interpreters, readers, adapted equipment. Barrier removal in a facility first placed in service after the credit was enacted does not count, because new construction must be accessible anyway [VERIFY: usc26_44 ((c)(4))]. The credit amount cannot also be deducted or added to basis [VERIFY: usc26_44 ((d)(7))].

**Research credit (section 41).** The regular credit is **20 percent** of qualified research expenses (QREs) above a base amount [VERIFY: usc26_41 ((a)(1))]. Most businesses elect the **alternative simplified credit**: **14 percent** of QREs above **50 percent of the average QREs for the 3 prior years** [VERIFY: usc26_41 ((c)(4))]. QREs include wages for qualified services, supplies and certain computer-use costs, plus **65 percent** of amounts paid to outside contractors for research [VERIFY: usc26_41 ((b)(1)-(3))]. A qualified small business can elect to apply part of the credit against its employer payroll tax instead of income tax; check the current Form 6765 instructions for the limits [VERIFY: usc26_41 ((h))].

**Worked example (alternative simplified credit).** A company's QREs were $300,000, $340,000 and $320,000 in the 3 prior years and $480,000 in 2026. The average is 960,000 / 3 = 320,000, and half of it is 0.5 x 320,000 = 160,000. The credit is 0.14 x 320,000 = 44,800 (because 480,000 - 160,000 = 320,000).

**Small employer health insurance credit (section 45R).** An eligible small employer that pays at least 50 percent of employee premiums for coverage bought through a Small Business Health Options Program exchange can claim **50 percent** of its premium contributions (**35 percent** for a tax-exempt employer), for a credit period of **2 consecutive tax years** [VERIFY: usc26_45r ((b), (d)(4), (e)(2))]. To be eligible, the employer must have **no more than 25 full-time equivalent employees (FTEs)** and average annual wages of no more than twice the indexed wage amount, which is **$34,100 for 2026**, so $68,200 [VERIFY: usc26_45r ((d)(1))] [VERIFY: rp_2025_32 (§4.09)]. The credit is reduced by:

- (FTEs - 10) / 15 of the credit, and
- (average wages - $34,100) / $34,100 of the credit [VERIFY: usc26_45r ((c))].

FTEs are total hours of service (up to 2,080 per employee) divided by 2,080, rounded down [VERIFY: usc26_45r ((d)(2))]. Owners are not counted as employees: a sole proprietor or partner, a more-than-2-percent S corporation shareholder, a more-than-5-percent owner, and their family members are all left out [VERIFY: usc26_45r ((e)(1))].

**Foreign tax credit (overview).** Income taxes a business pays to a foreign country can generally be claimed as a credit instead of a deduction. A partnership does not claim it; it states foreign taxes separately on the Schedule K-1 so each partner can choose credit or deduction on the partner's own return [VERIFY: usc26_702 ((a)(6))]. Check the current instructions for the forms and limitation rules.

## Pass-through reporting: what goes on the K-1 (2.10) {#ch10-pass-through-reporting}

A partnership or S corporation pays no income tax in the usual case; its owners do. The entity's return splits its results into two kinds of items:

- **Ordinary business income or loss**: everything that does not need special treatment, netted into one figure. Rent, wages, utilities, depreciation and most other operating expenses live here.
- **Separately stated items**: anything whose treatment can differ from one owner to the next. For a partnership these include short-term and long-term capital gains and losses, section 1231 gains and losses, charitable contributions, qualified dividends and foreign taxes [VERIFY: usc26_702 ((a)(1)-(7))]. Section 179 deductions, investment interest and tax-exempt income are stated separately too, because each owner applies a separate limit or rule to them [VERIFY: i1065 (Schedule K and K-1 items)].

**Character carries through.** Each separately stated item keeps the character it had at the entity, as if the owner realized it directly [VERIFY: usc26_702 ((b))]. Tax-exempt interest earned by the partnership is tax-exempt to the partners; a capital gain to the partnership is a capital gain to the partner.

**Nondeductible expenses.** Some expenses are real costs but never deductible, such as the disallowed half of business meals [VERIFY: usc26_274 ((n)(1))], fines and penalties, and political contributions. The entity does not deduct them, but it reports them to the owners because they **reduce each owner's basis** in the interest [VERIFY: i1065 (Nondeductible expenses)]. Tax-exempt income works the other way: not taxed, but it **increases** basis.

## Book-tax reconciliation: Schedules M-1, M-2 and M-3 (2.10) {#ch10-book-tax}

Businesses keep their books for owners, lenders and managers, under accounting rules that differ from tax law. The return asks the business to bridge the two.

**Schedule M-1** starts with **net income (loss) per books** and ends with income per the return. Think of it as four kinds of adjustment [VERIFY: i1120 (Schedule M-1)]:

| Add to book income | Subtract from book income |
|---|---|
| Federal income tax expense recorded on the books | Income on the books that is not taxable (tax-exempt interest) |
| Expenses on the books that are not deductible (the disallowed half of meals, fines, excess capital losses) | Deductions on the return not charged to book income (tax depreciation above book depreciation) |
| Income taxable this year that is not on the books (prepaid income taxed when received) | |

**Worked example.** A C corporation's books show net income of $200,000 after $42,000 of federal income tax expense. The books include $3,000 of nondeductible meals and $2,000 of tax-exempt interest, and tax depreciation is $15,000 more than book depreciation. Income per the return is 200,000 + 42,000 = 242,000, then 242,000 + 3,000 = 245,000, then 245,000 - 2,000 = 243,000, then 243,000 - 15,000 = 228,000.

**Schedule M-2** tracks the owners' side of the balance sheet. For a C corporation it is the analysis of **unappropriated retained earnings**: beginning balance, plus net income per books and other increases, minus distributions (cash, stock and property) and other decreases, equals the ending balance, which must agree with the balance sheet (Schedule L) [VERIFY: i1120 (Schedule L; Schedule M-1)]. For a partnership, Schedule M-2 reconciles the partners' capital accounts. For an S corporation, it tracks the accumulated adjustments account and the other equity accounts (Chapter 5).

**Schedule M-3** replaces Schedule M-1 for larger entities, measured by total assets at year-end. It starts from financial statement net income and asks for far more detail, separating permanent from temporary differences item by item. Smaller corporations can be excused from Schedules L, M-1 and M-2 entirely if their receipts and assets are small enough. The asset and receipts thresholds are set in the form instructions, so check the 2026 instructions for the current figures [VERIFY: i1120 (Schedule L; Schedule M-1)].

## Related parties and loans with owners (2.10) {#ch10-related-parties}

Owners and their businesses can deal with each other on terms strangers would never accept. Several rules stop those dealings from creating tax results the economics do not support.

**Losses between related persons (section 267(a)(1)).** No loss is allowed on a sale or exchange between related persons [VERIFY: usc26_267 ((a)(1))]. Related persons include [VERIFY: usc26_267 ((b))]:

- members of a family (brothers and sisters, spouse, ancestors and lineal descendants);
- an individual and a corporation in which the individual owns **more than 50 percent** in value of the stock, directly or indirectly;
- two corporations in the same controlled group;
- a corporation and a partnership when the same persons own more than 50 percent of each.

For partnerships, section 707(b) adds a parallel rule: no loss is allowed on a sale between a partnership and a partner owning **more than 50 percent** of its capital or profits, or between two partnerships with the same more-than-50-percent owners [VERIFY: usc26_707 ((b)(1))].

**The buyer's later gain.** The disallowed loss is not wasted. If the related buyer later sells the property at a gain, the buyer recognizes gain only to the extent it exceeds the loss that was disallowed to the seller [VERIFY: usc26_267 ((d)(1))]. The offset can reduce the buyer's gain to zero but cannot create a loss.

**Worked example.** A shareholder who owns 65 percent of a corporation sells it equipment for $40,000; her basis was $55,000. Her 55,000 - 40,000 = 15,000 loss is disallowed. Two years later the corporation sells the equipment to an outsider for $58,000 (ignore depreciation). Its gain is 58,000 - 40,000 = 18,000, but only 18,000 - 15,000 = 3,000 is recognized.

**Matching expenses to income (section 267(a)(2)).** An accrual-method business cannot deduct an amount owed to a related cash-method payee until the day the payee includes it in income [VERIFY: usc26_267 ((a)(2))]. A year-end bonus or interest accrued to a controlling shareholder is deducted when it is paid.

**Loans between owners and their businesses.** A loan is respected only if it is real debt: a note, interest, a repayment schedule and actual repayment. The common exam traps:

- **Below-market loans to shareholders.** If a corporation lends to a shareholder at no interest or below the applicable federal rate, the interest it did not charge may be treated as a **distribution** to the shareholder [VERIFY: p542 (Below-market loans)].
- **Canceled shareholder debt.** If a corporation cancels a shareholder's debt without repayment, the canceled amount is treated as a **distribution** to the shareholder [VERIFY: p542 (Corporation cancels shareholder's debt)].
- **Loans from owners.** When an owner lends money to the business, the business's repayment of principal is not income to the owner, but interest it pays is income to the owner and generally deductible to the business. An S corporation reports the debt it owes directly to each shareholder at the start and end of the year, and the balance-sheet line for loans from shareholders should reconcile to those amounts [VERIFY: i1120s (Item I)].

### Practice set: the QBI deduction (Q1-Q12)

**Q1.** A client asks which of her business entities can take a section 199A deduction on its own return. Which entity can claim the deduction?

A. A C corporation that manufactures furniture and pays the 21 percent rate
B. A partnership that operates three restaurants and files Form 1065
C. An S corporation that runs a trucking business and files Form 1120-S
D. None of them; the owners claim it on their own returns

<!-- FORMAT: direct -->

### Answer key
**Q1: D** — Correct: section 199A allows the deduction to taxpayers other than corporations [VERIFY: usc26_199a ((a))], and a partnership or S corporation only reports the pieces while each owner figures the deduction [VERIFY: i1065 (Section 199A information)]. Why not the others: A is a corporation, which the statute leaves out; B is a pass-through that reports QBI information to its partners but does not claim the deduction; C is also a pass-through that reports to its shareholders rather than claiming the deduction itself.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-entity-reporting -->

**Q2.** A partner's 2026 Schedule K-1 from a qualified business shows $120,000 of ordinary business income, a $40,000 guaranteed payment for services (a fixed amount paid whatever the profits), $15,000 of net section 1231 gain that is treated as long-term capital gain, and $3,000 of interest on the partnership's investment account. What is the partner's QBI from the partnership?

A. $120,000
B. $135,000
C. $160,000
D. $178,000

<!-- FORMAT: direct -->

### Answer key
**Q2: A** — Correct: guaranteed payments for services, capital gains and investment interest are not QBI [VERIFY: usc26_199a ((c)(3)(B), (c)(4)(B))]; the excluded items total 40,000 + 15,000 = 55,000 and 55,000 + 3,000 = 58,000, and 178,000 - 58,000 = 120,000 leaves only the ordinary business income. Why not the others: B adds the capital-gain part of section 1231 gain, 120,000 + 15,000 = 135,000; C adds the guaranteed payment, 120,000 + 40,000 = 160,000; D adds every item on the K-1, 160,000 + 15,000 = 175,000 and 175,000 + 3,000 = 178,000.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-entity-reporting -->

**Q3.** The sole shareholder of an S corporation draws a reasonable salary reported on Form W-2. For the section 199A computation, the salary is

A. QBI to the shareholder and W-2 wages of the corporation's business
B. Not QBI to the shareholder, but still W-2 wages of the corporation's business
C. Not QBI to the shareholder and not W-2 wages of the corporation's business
D. QBI to the shareholder, but not W-2 wages because the payee is an owner

<!-- FORMAT: incomplete -->

### Answer key
**Q3: B** — Correct: reasonable compensation from an S corporation is excluded from QBI [VERIFY: usc26_199a ((c)(4)(A))], but wages the business pays to any employee, including the owner, are W-2 wages for the wage limit [VERIFY: usc26_199a ((b)(4)(A))]. Why not the others: A treats owner wages as business profit; C drops the salary from the wage limit although the business paid it as wages; D reverses both rules.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-entity-reporting -->

**Q4.** Your client files as single and has 2026 taxable income of $365,000, with no net capital gain. The statement attached to her K-1 from a machine-shop partnership allocates to her $240,000 of QBI, $90,000 of W-2 wages and $500,000 of UBIA of qualified property. What is her QBI deduction from the partnership?

A. $22,500
B. $35,000
C. $45,000
D. $48,000

<!-- FORMAT: direct -->

### Answer key
**Q4: C** — Correct: $365,000 is above $276,750, where the 2026 single range ends [VERIFY: rp_2025_32 (§4.26)], so the whole limit applies [VERIFY: usc26_199a ((b)(2))]: 0.2 x 240,000 = 48,000; half of wages is 0.5 x 90,000 = 45,000; the alternative is 0.25 x 90,000 = 22,500 plus 0.025 x 500,000 = 12,500, or 22,500 + 12,500 = 35,000; the larger limit, 45,000, is below 48,000 and becomes the deduction. Why not the others: A keeps only the 25 percent of wages and drops the UBIA piece; B picks the wage-and-UBIA test though the half-of-wages test is larger; D skips the limit that applies above the range.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-limits -->

**Q5.** Your client, a single filer with 2026 taxable income of $310,000 and no net capital gain, owns an interest in a partnership that leases warehouses as a qualified business. The partnership's statement allocates to her $160,000 of QBI, $8,000 of W-2 wages and $1,000,000 of UBIA. What QBI deduction does she get from the partnership?

A. $25,000
B. $27,000
C. $29,000
D. $32,000

<!-- FORMAT: direct -->

### Answer key
**Q5: B** — Correct: she is past the end of the single range [VERIFY: rp_2025_32 (§4.26)]; 0.2 x 160,000 = 32,000; half of wages is 0.5 x 8,000 = 4,000; the capital test is 0.25 x 8,000 = 2,000 plus 0.025 x 1,000,000 = 25,000, so 2,000 + 25,000 = 27,000, the larger limit and less than 32,000 [VERIFY: usc26_199a ((b)(2)(B))]. Why not the others: A keeps the UBIA piece but leaves out the 25 percent of wages; C joins half of wages to the UBIA piece, 4,000 + 25,000 = 29,000, a combination the statute does not offer; D skips the limit that binds above the range.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-limits -->

**Q6.** A partnership is figuring the UBIA of qualified property to report to its partners for 2026. All of the following count toward UBIA **EXCEPT**:

A. A delivery truck placed in service in 2024
B. Machinery placed in service in 2019 with a 7-year recovery period
C. Shelving bought in 2026 and used in the business at year-end
D. The land under the partnership's warehouse

<!-- FORMAT: except -->

### Answer key
**Q6: D** — Correct: qualified property must be tangible property of a character subject to depreciation, and land is not depreciable [VERIFY: usc26_199a ((b)(6)(A))]. Why not the others: A is depreciable property still in its depreciable period; B is still inside its depreciable period, which runs at least 10 years from 2019 [VERIFY: usc26_199a ((b)(6)(B))]; C is depreciable property held and used at year-end.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-entity-reporting -->

**Q7.** Spouses filing a joint 2026 return report taxable income of $523,500, none of it net capital gain. One spouse owns an S corporation, not an SSTB, whose K-1 statement shows $200,000 of QBI, $70,000 of W-2 wages and no qualified property. What QBI deduction do they get from the S corporation?

A. $36,000
B. $39,000
C. $40,000
D. $44,000

<!-- FORMAT: direct -->

### Answer key
**Q7: A** — Correct: they are inside the 2026 joint phase-in range [VERIFY: rp_2025_32 (§4.26)]; 0.2 x 200,000 = 40,000 and 0.5 x 70,000 = 35,000, a gap of 40,000 - 35,000 = 5,000; their income passes the threshold by 523,500 - 403,500 = 120,000, and 120,000 / 150,000 = 0.8, so the cut is 0.8 x 5,000 = 4,000 and the deduction is 40,000 - 4,000 = 36,000 [VERIFY: usc26_199a ((b)(3)(B))]. Why not the others: B multiplies the gap by the part of the range not yet used, 0.2 x 5,000 = 1,000 and 40,000 - 1,000 = 39,000; C leaves out the phase-in entirely; D adds the cut instead of subtracting it, 40,000 + 4,000 = 44,000.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-limits -->

**Q8.** A partner in a law firm files a joint return with 2026 taxable income of $600,000. The firm reports $250,000 of QBI and ample W-2 wages for him. His QBI deduction from the firm is

A. $50,000, because the firm pays enough wages to avoid the limit
B. A prorated amount, because his income is inside the phase-in range
C. $50,000 reduced by 20 percent of his income above the threshold
D. Zero, because an SSTB yields nothing above the joint range

<!-- FORMAT: incomplete -->

### Answer key
**Q8: D** — Correct: a law practice is an SSTB [VERIFY: usc26_199a ((d)(2))], and his income is above the $553,500 end of the 2026 joint range [VERIFY: rp_2025_32 (§4.26)], so none of the firm's QBI counts [VERIFY: usc26_199a ((d)(3))]. Why not the others: A treats the business as if it were not an SSTB, where wages would matter; B places $600,000 inside a range that ends at $553,500; C invents a reduction formula the statute does not use.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-limits -->

**Q9.** All of the following are specified service trades or businesses for the QBI deduction **EXCEPT**:

A. A medical practice
B. An architecture firm
C. A financial advisory firm
D. A consulting practice

<!-- FORMAT: except -->

### Answer key
**Q9: B** — Correct: section 199A borrows its list of service fields but strikes engineering and architecture from it [VERIFY: usc26_199a ((d)(2)(A))]. Why not the others: A is in the field of health [VERIFY: i8995 (SSTBs excluded)]; C performs financial services; D performs consulting, which is also on the list.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-limits -->

**Q10.** For tax year 2026, the QBI threshold amount for a married couple filing a joint return is

A. $201,750
B. $276,750
C. $403,500
D. $553,500

<!-- FORMAT: incomplete -->

### Answer key
**Q10: C** — Correct: the joint-return threshold for tax years beginning in 2026 is $403,500 [VERIFY: rp_2025_32 (§4.26)]. Why not the others: A is the figure for single and other returns, not the joint one; B marks where the single phase-in range ends; D marks where the joint phase-in range ends.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-limits -->

**Q11.** A limited partner who does not materially participate in the partnership's business receives $1,900 of QBI for 2026. He has no other QBI, and his taxable income is well above $1,900 but below the threshold. His QBI deduction is

A. $380, because the minimum applies only to active businesses
B. $400, because the minimum replaces any smaller computed deduction
C. $1,000, because the floor for the minimum becomes his deduction
D. $1,900, because his income is below the threshold

<!-- FORMAT: incomplete -->

### Answer key
**Q11: A** — Correct: a passive owner cannot use the $400 floor, which is reserved for owners whose active businesses (material participation) produce at least $1,000 of QBI [VERIFY: usc26_199a ((i))], so he gets the regular amount, 0.2 x 1,900 = 380. Why not the others: B applies the minimum to a passive owner; C confuses the $1,000 QBI floor with the deduction; D treats all of the QBI as deductible instead of 20 percent of it.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-limits -->

**Q12.** A partnership that runs a qualified business is preparing its 2026 Schedule K-1s. All of the following must be reported to each partner for the QBI deduction **EXCEPT**:

A. The partner's share of qualified items of income, gain, deduction and loss
B. The partner's share of W-2 wages allocable to QBI
C. The partner's taxable income for the QBI threshold test
D. The partner's share of UBIA of qualified property

<!-- FORMAT: except -->

### Answer key
**Q12: C** — Correct: the partnership reports the partner's share of QBI items, W-2 wages and UBIA so the partner can figure the deduction, but the partner's own taxable income is figured on the partner's return [VERIFY: i1065 (Section 199A information)]. Why not the others: A is the partner's share of the QBI items themselves, which the partnership must report; B is the share of W-2 wages that feeds the wage limit; D is the share of UBIA that feeds the property part of the limit.

<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch10-qbi-entity-reporting -->

### Practice set: NOLs and business credits (Q13-Q22)

**Q13.** A calendar-year C corporation has a $450,000 NOL carryforward from 2023. Its 2026 taxable income before the NOL deduction is $500,000. What is its 2026 NOL deduction?

A. $360,000
B. $400,000
C. $450,000
D. $500,000

<!-- FORMAT: direct -->

### Answer key
**Q13: B** — Correct: a post-2017 NOL can offset only 80 percent of taxable income before the NOL deduction [VERIFY: usc26_172 ((a)(2))], so 0.8 x 500,000 = 400,000, and the other 50,000 carries forward. Why not the others: A applies 80 percent to the carryforward instead of to taxable income, 0.8 x 450,000 = 360,000; C deducts the whole carryforward and ignores the 80 percent limit; D wipes out all taxable income, which the limit does not allow.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch10-nol -->

**Q14.** A calendar-year C corporation that operates a software business has an NOL for 2026. How can it use the loss?

A. Carry it back 2 years, then forward for up to 20 years
B. Carry it back 5 years, then forward with no time limit
C. Carry it forward indefinitely, with no carryback
D. Carry it forward 20 years, with no carryback allowed

<!-- FORMAT: direct -->

### Answer key
**Q14: C** — Correct: an NOL from a tax year beginning after 2017 is carried forward to each later year with no time limit, and a nonfarming business has no carryback [VERIFY: usc26_172 ((b)(1)(A))]. Why not the others: A applies the 2-year carryback, which is for farming losses [VERIFY: usc26_172 ((b)(1)(B))]; B applies the 5-year carryback that covered only losses from 2018 through 2020 [VERIFY: usc26_172 ((b)(1)(D))]; D applies the 20-year limit that governs only losses from years beginning before 2018.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch10-nol -->

**Q15.** A calendar-year partnership has a $90,000 operating loss for 2026. The loss

A. Becomes the partnership's own NOL carryforward to 2027
B. Is suspended until the partnership has taxable income
C. Can be carried back 2 years by the partnership for a refund
D. Flows through to the partners, who apply their own limits to it

<!-- FORMAT: incomplete -->

### Answer key
**Q15: D** — Correct: a partnership's ordinary loss flows to the partners on their Schedule K-1s [VERIFY: usc26_702 ((a)(8))], and each partner deducts it subject to basis, at-risk and passive limits, so any NOL arises on a partner's return. Why not the others: A treats the partnership as a taxpayer with its own NOL; B invents an entity-level suspension; C applies a carryback that neither a partnership nor a nonfarming business has.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch10-nol -->

**Q16.** For 2026 a C corporation has net income tax and net regular tax liability of $180,000 each, after any other credits, and no tentative minimum tax. Its current-year general business credits total $200,000. What is the most general business credit it can use in 2026?

A. $141,250
B. $155,000
C. $180,000
D. $200,000

<!-- FORMAT: direct -->

### Answer key
**Q16: A** — Correct: the credit cannot exceed net income tax minus 25 percent of net regular tax liability above $25,000 [VERIFY: usc26_38 ((c)(1))]; 180,000 - 25,000 = 155,000, then 0.25 x 155,000 = 38,750, and 180,000 - 38,750 = 141,250. Why not the others: B subtracts only the $25,000; C ignores the limit and lets credits wipe out the whole tax; D allows every credit earned this year, which can exceed both the limit and the tax itself.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch10-business-credits -->

**Q17.** An eligible small business elects the disabled access credit for 2026 and spends $12,000 on qualifying barrier removal in its 1985 building. What is its credit?

A. $5,000
B. $5,875
C. $6,000
D. $10,000

<!-- FORMAT: direct -->

### Answer key
**Q17: A** — Correct: the credit is 50 percent of eligible expenditures above $250 and not above $10,250 [VERIFY: usc26_44 ((a))], so 10,250 - 250 = 10,000 and 0.5 x 10,000 = 5,000. Why not the others: B ignores the $10,250 ceiling, 12,000 - 250 = 11,750 and 0.5 x 11,750 = 5,875; C ignores both the floor and the ceiling, 0.5 x 12,000 = 6,000; D drops the 50 percent rate.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch10-business-credits -->

**Q18.** An eligible small business is choosing projects for the disabled access credit. All of the following can be eligible access expenditures **EXCEPT**:

A. Hiring a qualified sign-language interpreter for customer meetings
B. Widening doorways in the company's older storefront
C. Buying equipment adapted for an employee with a visual impairment
D. Building ramps into a new store placed in service in 2026

<!-- FORMAT: except -->

### Answer key
**Q18: D** — Correct: barrier removal in a facility first placed in service after the credit was enacted is not an eligible access expenditure [VERIFY: usc26_44 ((c)(4))]. Why not the others: A provides an effective method for people with hearing impairments; B removes a physical barrier in an existing building; C acquires adapted equipment, all of which the credit covers [VERIFY: usc26_44 ((c)(2))].

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch10-business-credits -->

**Q19.** A corporation elects the alternative simplified research credit for 2026. Its qualified research expenses are $500,000 for 2026, and their average for the 3 prior years is $400,000. What is the credit?

A. $14,000
B. $28,000
C. $42,000
D. $60,000

<!-- FORMAT: direct -->

### Answer key
**Q19: C** — Correct: the credit is 14 percent of QREs above 50 percent of the 3-year average [VERIFY: usc26_41 ((c)(4))]; 0.5 x 400,000 = 200,000, 500,000 - 200,000 = 300,000, and 0.14 x 300,000 = 42,000. Why not the others: A subtracts the full average instead of half of it, 500,000 - 400,000 = 100,000 and 0.14 x 100,000 = 14,000; B applies 14 percent to the base instead of the excess, 0.14 x 200,000 = 28,000; D uses the 20 percent regular-credit rate on the excess, 0.2 x 300,000 = 60,000.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch10-business-credits -->

**Q20.** A company pays an outside laboratory, not its employee, to perform qualified research. The amount it can count as a qualified research expense is

A. 35 percent of the payment
B. 50 percent of the payment
C. 65 percent of the payment
D. 100 percent of the payment

<!-- FORMAT: incomplete -->

### Answer key
**Q20: C** — Correct: contract research expenses are 65 percent of amounts paid to a person other than an employee for qualified research [VERIFY: usc26_41 ((b)(3)(A))]. Why not the others: A is the part of the payment that the rule leaves out; B confuses the contract rule with the 50 percent base in the simplified credit; D treats contract research like in-house wages, which count in full.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch10-business-credits -->

**Q21.** A taxable small employer qualifies for the section 45R credit in 2026. It has 16 full-time equivalent employees, average annual wages below $34,100, and pays $60,000 of qualifying premiums that do not exceed the benchmark amount. What is its credit?

A. $12,000
B. $18,000
C. $21,000
D. $30,000

<!-- FORMAT: direct -->

### Answer key
**Q21: B** — Correct: the credit starts at 50 percent of premiums, 0.5 x 60,000 = 30,000 [VERIFY: usc26_45r ((b))]; it is reduced by the FTEs above 10 over 15, so 16 - 10 = 6, 6 / 15 = 0.4 and 0.4 x 30,000 = 12,000 [VERIFY: usc26_45r ((c)(1))]; average wages are below $34,100, so there is no wage reduction [VERIFY: rp_2025_32 (§4.09)], and 30,000 - 12,000 = 18,000. Why not the others: A is the reduction, not the credit; C uses the 35 percent rate for tax-exempt employers, 0.35 x 60,000 = 21,000; D ignores the FTE phase-out.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch10-business-credits -->

**Q22.** An S corporation is counting employees and wages for the small employer health insurance credit. Which worker is counted?

A. A 40 percent shareholder who works full time in the business
B. The adult son of the majority shareholder, who works as a sales clerk
C. A 10 percent shareholder who manages the warehouse
D. A part-time cashier unrelated to any owner

<!-- FORMAT: direct -->

### Answer key
**Q22: D** — Correct: owners and their relatives are left out of the count, but an ordinary unrelated employee, full or part time, is counted [VERIFY: usc26_45r ((e)(1))]. Why not the others: A is a more-than-2-percent shareholder of an S corporation, who is excluded; B is a relative of an excluded owner, who is also excluded; C is likewise a more-than-2-percent shareholder.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch10-business-credits -->

### Practice set: pass-through reporting, reconciliation and related parties (Q23-Q34)

**Q23.** A partnership is preparing its 2026 Form 1065. All of the following are stated separately on the partners' Schedules K-1 rather than netted into ordinary business income **EXCEPT**:

A. Charitable contributions the partnership made
B. Net section 1231 gain from selling equipment
C. Rent the partnership paid for its office
D. Income taxes paid to a foreign country

<!-- FORMAT: except -->

### Answer key
**Q23: C** — Correct: ordinary operating expenses such as office rent are netted into ordinary business income [VERIFY: usc26_702 ((a)(8))]. Why not the others: A is stated separately because each partner applies its own charitable limits [VERIFY: usc26_702 ((a)(4))]; B is stated separately so each partner can net it with other section 1231 items [VERIFY: usc26_702 ((a)(3))]; D is stated separately so each partner can choose a credit or a deduction [VERIFY: usc26_702 ((a)(6))].

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-pass-through-reporting -->

**Q24.** A partnership spent $8,000 on business meals in 2026, of which $4,000 is not deductible, and paid a $1,500 fine for a safety violation. How do these nondeductible amounts affect the partners?

A. They are deducted by the partners on their own returns instead of by the partnership
B. They are ignored on the K-1 because no one can deduct them
C. They are added to the partners' basis because the partnership paid them with after-tax money
D. They reduce each partner's basis, though no one can deduct them

<!-- FORMAT: direct -->

### Answer key
**Q24: D** — Correct: the disallowed half of meals and fines are not deductible [VERIFY: usc26_274 ((n)(1))], but the partnership reports them as nondeductible expenses because they reduce each partner's basis [VERIFY: i1065 (Nondeductible expenses)]. Why not the others: A moves a nondeductible amount to the partners, who cannot deduct it either; B ignores the basis effect, which is why the amounts are reported; C reverses the basis effect, since spending reduces basis.

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-pass-through-reporting -->

**Q25.** A partnership earns $6,000 of interest on municipal bonds that is exempt from federal tax. On each partner's return, the partner's share of that interest is

A. Tax-exempt, because the item keeps its character
B. Taxable as ordinary income but added to the partner's basis
C. Taxable, because partnership income is ordinary income to the partners
D. Treated as a payment for the partner's services

<!-- FORMAT: incomplete -->

### Answer key
**Q25: A** — Correct: the character of a separately stated item is determined as if the partner realized it directly from the source [VERIFY: usc26_702 ((b))], so tax-exempt interest stays tax-exempt to the partners. Why not the others: B taxes income the partnership never had to report as taxable; C ignores the character rule; D confuses an allocated share of income with a payment for services.

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-pass-through-reporting -->

**Q26.** A C corporation's 2026 books show net income of $300,000 after $63,000 of federal income tax expense. The books also include $4,000 of nondeductible meals and $5,000 of tax-exempt interest income, and tax depreciation exceeds book depreciation by $20,000. What is its taxable income before any NOL or special deductions?

A. $279,000
B. $342,000
C. $352,000
D. $382,000

<!-- FORMAT: direct -->

### Answer key
**Q26: B** — Correct: add back the tax expense and the nondeductible meals, subtract the tax-exempt income and the extra tax depreciation [VERIFY: i1120 (Schedule M-1)]: 300,000 + 63,000 = 363,000, 363,000 + 4,000 = 367,000, 367,000 - 5,000 = 362,000, and 362,000 - 20,000 = 342,000. Why not the others: A forgets to add back the federal income tax, 300,000 + 4,000 = 304,000, 304,000 - 5,000 = 299,000 and 299,000 - 20,000 = 279,000; C adds the tax-exempt interest instead of subtracting it, 367,000 + 5,000 = 372,000 and 372,000 - 20,000 = 352,000; D adds the depreciation difference instead of subtracting it, 362,000 + 20,000 = 382,000.

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-book-tax -->

**Q27.** On a corporation's Schedule M-1, federal income tax expense recorded on the books is

A. Subtracted from book income, because it reduces cash
B. Ignored, because it appears on neither the books nor the return
C. Reported only on Schedule M-2, not on Schedule M-1
D. Added back, because it is not deductible

<!-- FORMAT: incomplete -->

### Answer key
**Q27: D** — Correct: federal income tax is an expense on the books but not a deduction on the return, so Schedule M-1 adds it back [VERIFY: i1120 (Schedule M-1)]. Why not the others: A reverses the adjustment; B ignores that the expense is on the books; C confuses the reconciliation of income with the analysis of retained earnings.

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-book-tax -->

**Q28.** A C corporation's unappropriated retained earnings were $410,000 at the start of 2026. Net income per books for the year was $150,000. It paid $60,000 of cash dividends and distributed property with a book value of $25,000. What is its ending balance on Schedule M-2?

A. $475,000
B. $500,000
C. $535,000
D. $560,000

<!-- FORMAT: direct -->

### Answer key
**Q28: A** — Correct: start with the beginning balance, add book net income and subtract all distributions, cash and property [VERIFY: i1120 (Schedule L; Schedule M-1)]: 410,000 + 150,000 = 560,000, 560,000 - 60,000 = 500,000, and 500,000 - 25,000 = 475,000. Why not the others: B leaves out the property distribution; C leaves out the cash dividends, 560,000 - 25,000 = 535,000; D leaves out every distribution.

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-book-tax -->

**Q29.** Compared with Schedule M-1, Schedule M-3

A. Is filed by every corporation with employees, whatever its asset size
B. Applies to larger entities and starts from financial statement income
C. Replaces the balance sheet, so the corporation skips Schedule L
D. Reconciles retained earnings instead of taxable income

<!-- FORMAT: incomplete -->

### Answer key
**Q29: B** — Correct: Schedule M-3 is required instead of Schedule M-1 for corporations with total assets at or above the threshold in the instructions, and it reconciles financial statement income in far more detail [VERIFY: i1120 (Schedule L; Schedule M-1)]. Why not the others: A ties the schedule to employees instead of to total assets; C confuses the reconciliation with the balance sheet, which is still required; D describes Schedule M-2.

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-book-tax -->

**Q30.** A corporation sells land to its 80 percent shareholder for $70,000; its adjusted basis was $100,000. Three years later the shareholder sells the land to an unrelated buyer for $115,000. How much gain does the shareholder recognize?

A. $15,000
B. $30,000
C. $45,000
D. $75,000

<!-- FORMAT: direct -->

### Answer key
**Q30: A** — Correct: the corporation's 100,000 - 70,000 = 30,000 loss is disallowed because the shareholder owns more than 50 percent [VERIFY: usc26_267 ((a)(1), (b)(2))]; his gain of 115,000 - 70,000 = 45,000 is recognized only to the extent it exceeds that loss [VERIFY: usc26_267 ((d)(1))], so 45,000 - 30,000 = 15,000. Why not the others: B reports the disallowed loss itself as his gain; C ignores the offset for the disallowed loss; D adds the disallowed loss to his gain, 45,000 + 30,000 = 75,000.

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-related-parties -->

**Q31.** An accrual-method C corporation accrues a $50,000 bonus on December 20, 2026, for its president, who owns 55 percent of its stock and uses the cash method. The bonus is paid on February 10, 2027. When can the corporation deduct it?

A. In 2026, because the liability was fixed by year-end
B. Half in each year
C. In 2027, the year the president includes it in income
D. Never, because payments to controlling shareholders are not deductible

<!-- FORMAT: direct -->

### Answer key
**Q31: C** — Correct: an accrual-method payer cannot deduct an amount owed to a related cash-method payee until the payee includes it in income [VERIFY: usc26_267 ((a)(2))], and a more-than-50-percent shareholder is related [VERIFY: usc26_267 ((b)(2))]. Why not the others: A applies the normal accrual rule that the related-party matching rule overrides; B invents a split; D denies a deduction for reasonable compensation that is only delayed, not lost.

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-related-parties -->

**Q32.** A C corporation lends its majority shareholder $200,000 interest-free. How may the interest the corporation did not charge be treated?

A. As a nontaxable gift between related parties
B. As a distribution to the shareholder
C. As a deductible expense of the corporation
D. As a capital contribution by the shareholder

<!-- FORMAT: direct -->

### Answer key
**Q32: B** — Correct: when a corporation lends to a shareholder at no interest or below the applicable federal rate, the interest it gave up can be recast as a distribution to that owner [VERIFY: p542 (Below-market loans)]. Why not the others: A ignores that the benefit flows from the corporation to its shareholder because of the shareholder's stock; C treats a benefit to an owner as a business expense; D reverses the direction of the transfer.

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-related-parties -->

**Q33.** A C corporation cancels a $30,000 loan it made to a shareholder, who never repaid any of it. The canceled amount is generally treated as

A. A distribution to the shareholder
B. A bad-debt deduction for the corporation
C. A capital contribution to the corporation
D. Wages paid to the shareholder

<!-- FORMAT: incomplete -->

### Answer key
**Q33: A** — Correct: when a corporation cancels a shareholder's debt without repayment, the forgiven balance counts as a distribution to that owner [VERIFY: p542 (Corporation cancels shareholder's debt)]. Why not the others: B treats a voluntary cancellation in favor of an owner as a business bad debt; C reverses the direction of the transfer; D labels the amount compensation without any services behind it.

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-related-parties -->

**Q34.** A loss on a sale between each of the following pairs is disallowed under the related-party rules **EXCEPT** a sale between

A. A brother and his sister
B. A corporation and an individual who owns 60 percent of its stock
C. A corporation and a 40 percent owner with no related shareholders
D. A partnership and a partner who owns 55 percent of its capital

<!-- FORMAT: except -->

### Answer key
**Q34: C** — Correct: an individual and a corporation are related only if the individual owns more than 50 percent in value of the stock [VERIFY: usc26_267 ((b)(2))], so a 40 percent owner with no attributed shares is not related. Why not the others: A is a family relationship [VERIFY: usc26_267 ((b)(1))]; B meets the more-than-50-percent test; D is covered by the partnership rule for a more-than-50-percent partner [VERIFY: usc26_707 ((b)(1))].

<!-- TAG: d2 | OUTLINE: 2.10 | TEACH: ch10-related-parties -->
