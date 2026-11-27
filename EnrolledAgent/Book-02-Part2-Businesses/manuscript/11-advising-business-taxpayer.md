# Chapter 11: Advising the Business Taxpayer

<!-- drafting-notes: Domain d2, 28 items (2.11 x14 Q1-Q14, 2.12 x14 Q15-Q28), PLAN.md sections 3-4, no figures. Drafted 2026-11-24 per WRITER-BRIEF.md. 2026 figures read in tools/refcache: late-return penalty amount $260 for returns required to be filed in 2027 (rp_2025_32 sections 4.55-4.56), information-return penalty tiers (rp_2025_32 section 4.57; its printed "August 1, 2026" date is not printed here), Form 1099 threshold $2,000 (usc26_6041 (a); pl119_21 section 70433), 1099-K thresholds (usc26_6050w (e)), standard mileage rate 72.5 cents and 35-cent depreciation component (notice_2026_10 sections 3-4), gross receipts test $32,000,000 (rp_2025_32 section 4.30), section 179 limits (rp_2025_32 section 4.24), QBI range ends (rp_2025_32 section 4.26), deposit rules (p15 2026). New primary sources cached 2026-11-24 and listed in tools/refcache/_pending/11-advising-business-taxpayer.json: usc26_4980h, usc26_6081, usc26_6038a, cfr26_1_6050i_1, cfr26_1_62_2 (usc26_6072 and usc26_6651 were cached by other lanes). ACA assessable-payment dollar amounts for 2026, the de minimis safe harbor amounts and the Schedule M-3 threshold are not cached and are not printed. Ledger: sme/11-advising-business-taxpayer.md. -->

The earlier chapters taught you how to prepare a business return. This one is about the conversations around it: "When is our return due if we extend?", "Do I have to send that contractor a form?", "Should we be an S corporation?", "Can we deduct the whole truck this year?" On the exam, advising questions describe a business owner's plan or problem and ask which duty applies, which choice gives the better result, or what the plan will cost in penalties.

Every recommendation here rests on a rule you can point to. The rules are stated as the exam tests them for tax year 2026; treat the scenarios as exam practice and read the current instructions before advising a real client.

## Filing deadlines and extensions for business returns (2.11) {#ch11-due-dates-extensions}

Each kind of business return has its own clock.

| Return | Calendar-year due date for tax year 2026 | Fiscal-year rule |
|---|---|---|
| Partnership (Form 1065) and S corporation (Form 1120-S) | March 15, 2027 | 15th day of the 3rd month after year-end |
| C corporation (Form 1120) | April 15, 2027 | 15th day of the 4th month after year-end |

[VERIFY: usc26_6072 ((a)-(b))]

The partnership and S corporation deadline comes a month earlier for a reason: their owners need the Schedules K-1 to file their own returns.

**Extensions.** A business requests more time on Form 7004. The general law caps a filing extension at **6 months** [VERIFY: usc26_6081 ((a))], and the instructions give partnerships and S corporations an automatic 6 months [VERIFY: i1065 (Extension of time to file)]. A C corporation also gets an automatic 6-month extension if it files the request and pays its properly estimated tax by the regular due date. A temporary rule that limited calendar-year C corporations to 5 months applied only to tax years **beginning before January 1, 2026** [VERIFY: usc26_6081 ((b))]; for a 2026 calendar-year C corporation, the extended due date is **October 15, 2027**. A calendar-year partnership or S corporation that extends must file by **September 15, 2027**.

**More time to file does not mean more time to pay.** Tax a C corporation owes is still due on the regular due date. Interest runs on any balance from that date, and a late-payment penalty can apply [VERIFY: i1120 (Late payment of tax)].

## Penalties for filing late (2.11) {#ch11-late-filing-penalties}

**Partnerships.** If a partnership files late (counting extensions) or files a return missing required information, it owes a penalty **for each month or part of a month** the failure continues, **up to 12 months**, multiplied by the **number of people who were partners at any time during the year** [VERIFY: usc26_6698 ((a)-(b))]. For returns required to be filed in **2027** (which includes calendar-year 2026 returns), the monthly amount is **$260 per partner** [VERIFY: rp_2025_32 (§4.55)]. The penalty is assessed against the partnership, and reasonable cause excuses it [VERIFY: usc26_6698 ((a), (c))].

**S corporations.** The same structure applies, **$260 per shareholder per month** for returns required to be filed in 2027, up to 12 months, counting everyone who was a shareholder during any part of the year [VERIFY: usc26_6699 ((a)-(b))] [VERIFY: rp_2025_32 (§4.56)].

**Worked example.** A calendar-year partnership with 5 partners does not extend its 2026 Form 1065 and files it on May 20, 2027, two full months and part of a third after the March 15 due date. The penalty is 5 x 260 = 1,300 per month, and 3 x 1,300 = 3,900.

**C corporations.** A C corporation that files late owes **5 percent** of the tax still unpaid for every month, or partial month, that the return is late, up to **25 percent** [VERIFY: usc26_6651 ((a)(1))]. Paying late adds **0.5 percent** a month, also capped at 25 percent [VERIFY: usc26_6651 ((a)(2))]. Because these penalties are figured on unpaid tax, a corporation that cannot file on time should still pay what it owes.

## Information returns the business must file (2.11) {#ch11-information-returns}

**Form 1099-NEC and Form 1099-MISC.** A business that pays someone $2,000 or more in a calendar year for services, rent and similar items in the course of its trade or business must file an information return. The 2025 reconciliation act, Public Law 119-21 (which many people call the One, Big, Beautiful Bill Act), set the $2,000 figure for payments made **after December 31, 2025**, and it is indexed for inflation for calendar years **after 2026** [VERIFY: usc26_6041 ((a))] [VERIFY: pl119_21 (§70433)]. "$2,000 or more" includes a payment of exactly $2,000. Check the current Form 1099 instructions for payees that are excepted, such as most corporations.

**Form 1099-K.** A payment network reports a payee only if the payee's gross payments for the year **exceed $20,000 and** its transactions **exceed 200** [VERIFY: usc26_6050w ((e))]. Both tests must be met. Whether or not a form arrives, the business reports all of its receipts.

**Penalties for information returns.** On information returns due in 2027, missing or incorrect filings cost **$340 per return**. It drops to **$60 per return** if the business files correctly within 30 days after the due date, and to **$130 per return** if it corrects later in the reduced-penalty window. Annual maximums depend on whether the business's average gross receipts exceed $5,000,000 [VERIFY: rp_2025_32 (§4.57)]. Intentional disregard carries a much larger penalty with no annual maximum.

**Form 8300.** A business that takes in **more than $10,000 in cash**, whether in a single transaction or in a set of related ones, must file Form 8300 [VERIFY: usc26_6050i ((a))]. It is due **by the 15th day after** the cash is received [VERIFY: cfr26_1_6050i_1 (Time, manner, and form of reporting)], and the business must also give the payer a written statement by **January 31** of the following year [VERIFY: usc26_6050i ((e))]. A wire transfer is not cash. Financial institutions report cash under other rules and are excepted [VERIFY: usc26_6050i ((c)(1))]. Breaking a payment into pieces to stay under the threshold is itself prohibited [VERIFY: usc26_6050i ((f))].

## International information returns (2.11) {#ch11-international-returns}

A domestic corporation that is **25 percent foreign-owned** (one foreign person owns at least 25 percent of the voting power or value of its stock at any time in the year) must report its transactions with foreign related parties and keep records supporting them [VERIFY: usc26_6038a ((a), (c)(1))]. The report is Form 5472, attached to the corporation's Form 1120 [VERIFY: i1120 (Form 5472)]. The penalty for failing to file or keep records is **$25,000 per tax year**, and another **$25,000 for each 30-day period** the failure goes on past the 90th day after the IRS sends notice [VERIFY: usc26_6038a ((d)(1)-(2))].

Other international forms apply to U.S. businesses with foreign interests, such as Form 5471 for interests in certain foreign corporations and the separate FinCEN report of foreign financial accounts. The exam expects you to recognize that these duties exist; check the current instructions for who files and when.

## Payment and deposit obligations (2.11) {#ch11-deposits}

**Employment taxes.** Withheld income tax and both halves of social security and Medicare tax are deposited electronically on a schedule set each year by the **lookback period**. For a Form 941 filer, the lookback period for 2026 is **July 1, 2024, through June 30, 2025** [VERIFY: p15 (Table 1)].

- Taxes of **$50,000 or less** in the lookback period: **monthly** depositor. Taxes on wages paid in a month are due by the **15th of the following month**.
- More than $50,000: **semiweekly** depositor. Wages paid Wednesday through Friday are deposited by the next Wednesday; wages paid Saturday through Tuesday, by the next Friday [VERIFY: p15 (Monthly Deposit Schedule; Semiweekly Deposit Schedule)].
- A new employer is a monthly depositor in its first calendar year, because its lookback liability is treated as zero [VERIFY: p15 (New employers)].
- **The $100,000 next-day rule:** if taxes of **$100,000 or more** accumulate on any day, deposit them by the **next business day**. A monthly depositor that hits this becomes a semiweekly depositor for the rest of the year and the following year [VERIFY: p15 ($100,000 Next-Day Deposit Rule)].

**Late deposits.** The failure-to-deposit penalty is **2 percent** if the deposit is no more than 5 days late, **5 percent** if 6 to 15 days late, and **10 percent** if more than 15 days late; it rises to **15 percent** if the tax is still unpaid 10 days after the first IRS notice [VERIFY: usc26_6656 ((b)(1))]. Employment tax records must be kept for **at least 4 years** [VERIFY: p15 (Recordkeeping)].

**Excise taxes.** A business that manufactures or sells certain products, such as fuel or heavy trucks, or that uses certain facilities may owe federal excise tax, generally reported quarterly on Form 720 [VERIFY: p334 (Form 720)]. Check the current Form 720 instructions for deposit rules.

## Records, mileage logs and accountable plans (2.12) {#ch11-records-accountable-plans}

**How long to keep records.** Hold on to the records behind a return until the IRS can no longer assess tax on it, generally 3 years after filing. Employment tax records need at least 4 years, and records for an asset stay until the assessment period closes for the year the business sells or otherwise disposes of it [VERIFY: p583 (How Long To Keep Records)].

**Keeping business money separate.** Commingling business and personal funds is the most common recordkeeping failure in small businesses. The advice is simple: open a separate business checking account, deposit every business receipt in it, pay business expenses from it, and record any owner draws or contributions as such [VERIFY: p583 (Business checkbook)]. When personal and business money share an account, the owner may be unable to prove which deposits are not income and which payments are business expenses.

**Vehicle records.** Deducting or reimbursing business mileage requires adequate records: a log or similar record made at or near the time showing the date, the miles, the destination and the business purpose of each trip [VERIFY: p463 (Adequate Records)]. The 2026 business standard mileage rate is **72.5 cents** per mile, of which **35 cents** is treated as depreciation and reduces the vehicle's basis [VERIFY: notice_2026_10 (§3, §4)].

**Accountable plans.** When a business reimburses employees for expenses, the payments are excluded from wages only if the arrangement is an **accountable plan**, which has three requirements [VERIFY: cfr26_1_62_2 ((c)(2), (d)-(f))]:

1. **Business connection:** the expenses are deductible business expenses the employee paid or incurred while working for the employer.
2. **Substantiation:** the employee accounts for the expenses within a reasonable period.
3. **Return of excess:** the employee must return any amount above the substantiated expenses within a reasonable period.

Under the **fixed date method**, these periods are reasonable: an advance made within **30 days** before the expense, substantiation within **60 days** after it, and return of any excess within **120 days** after it [VERIFY: cfr26_1_62_2 ((g)(2)(i))].

Payments under a plan that fails these rules are a **nonaccountable plan**: they are wages, reported on Form W-2 and subject to withholding and employment taxes [VERIFY: cfr26_1_62_2 ((c)(3), (h)(2)(ii))]. A mileage allowance paid at a rate above the standard mileage rate is split: the part up to the amount deemed substantiated at the standard rate is excluded, and the excess is treated as paid under a nonaccountable plan [VERIFY: cfr26_1_62_2 ((h)(2)(i)(B))] [VERIFY: notice_2026_10 (§3)].

## Choosing and changing the business entity (2.12) {#ch11-entity-selection}

The entity choice drives how income is taxed, who pays self-employment tax, and whether losses reach the owners. The points the exam returns to:

| Feature | Sole proprietorship or partnership (including an LLC taxed as one) | S corporation | C corporation |
|---|---|---|---|
| Who pays income tax | The owners | The owners (with some entity-level taxes) | The corporation, at a flat 21 percent [VERIFY: usc26_11 ((b))] |
| Losses | Flow to the owners, subject to their limits | Flow to the shareholders, subject to their limits | Stay in the corporation as NOLs |
| QBI deduction | Available to owners | Available to shareholders | Not available [VERIFY: usc26_199a ((a))] |
| Second tax on profits | No | No, in general | Yes: dividends are taxed again to shareholders |
| Owner restrictions | Few | No more than 100 shareholders and **no nonresident alien shareholder**, among other limits [VERIFY: usc26_1361 ((b)(1))] | None |

An S corporation owner who works in the business must take **reasonable compensation** as wages; profit above that flows through without self-employment tax. A partnership or LLC can admit any kind of owner, including a foreign investor, and allocate income flexibly, but active members usually owe self-employment tax on their shares.

**Owners of a specified service business.** An owner of an SSTB whose taxable income passes the end of the phase-in range gets no QBI deduction from that business. For 2026 the range ends at **$553,500** for a joint return and **$276,750** for most other returns [VERIFY: rp_2025_32 (§4.26)]. Planning that lowers taxable income, such as deductible retirement plan contributions, can bring an owner back into the range and restore part of the deduction.

## The business life cycle and moving property in and out (2.12) {#ch11-life-cycle-transfers}

**Starting up.** Costs of investigating and creating a business before it opens are start-up costs. In the year the business begins, the owner may deduct up to **$5,000**, reduced by any start-up costs above **$50,000**, and amortize the rest over **180 months** starting with the month the business begins [VERIFY: usc26_195 ((b)(1))]. Organizational costs of a corporation follow a parallel rule [VERIFY: usc26_248 ((a))].

**Closing down.** If the business is completely disposed of before the 180 months end, the start-up costs not yet deducted can be deducted as a loss [VERIFY: usc26_195 ((b)(2))]. The entity files a final return, marks it final, and issues final Schedules K-1 if it is a pass-through.

**Moving property into the business.** An owner who contributes property to a partnership in exchange for an interest generally recognizes no gain or loss [VERIFY: usc26_721]. An owner who transfers property to a corporation also recognizes no gain if the transferors control the corporation right after the exchange [VERIFY: usc26_351 ((a))]; Chapter 4 covers the control test.

**Moving property out.** The two main entity types treat an appreciated asset leaving the business very differently:

- **C corporation:** a corporation that distributes appreciated property to a shareholder **recognizes gain as if it had sold the property** at its fair market value, and the shareholder is treated as receiving a distribution equal to that value [VERIFY: p542 (Gain from property distributions; Amount distributed)].
- **Partnership:** a partner who receives a distribution of property recognizes **no gain**, except to the extent **money** received exceeds the partner's basis in the interest [VERIFY: usc26_731 ((a)(1))].

An owner who plans to take a building out of a C corporation should hear about the corporate-level gain before the deed is signed.

## Accounting method and worker classification advice (2.12) {#ch11-methods-workers}

**Who can use the cash method.** A C corporation, or a partnership with a C corporation partner, may use the cash method only if it meets the **gross receipts test**: average annual gross receipts for the 3 prior tax years of **not more than $32,000,000** for 2026 [VERIFY: usc26_448 ((a)-(c))] [VERIFY: rp_2025_32 (§4.30)]. A tax shelter can never use it. A business that wants to change its overall method, or the treatment of a material item, generally needs IRS consent, requested on Form 3115 [VERIFY: i1120 (Change in accounting method)]. The change comes with an adjustment under section 481(a) so that no income or deduction is counted twice or dropped [VERIFY: usc26_481 ((a))].

**Worker classification.** Whether a worker is an employee depends on the common-law test: whether the business has the right to direct both the result **and the way** the work gets done. That holds even when the business leaves the worker plenty of freedom; the question is whether it has the right to control the details [VERIFY: p15 (Employee status under common law)]. A business that treats an employee as a contractor can owe the income tax withholding, social security, Medicare and FUTA taxes it never paid. If the answer is unclear, the business can ask the IRS for a determination on **Form SS-8** [VERIFY: p15 (IRS help)].

## Timing, depreciation and NOL planning (2.12) {#ch11-timing-planning}

**Section 179 versus bonus depreciation.** For tax years beginning in 2026, a business may expense up to **$2,560,000** of section 179 property, reduced dollar for dollar once its section 179 property placed in service exceeds **$4,090,000** [VERIFY: rp_2025_32 (§4.24)]. The section 179 deduction cannot exceed the taxable income the business earns from actively running a trade or business; any excess carries forward [VERIFY: usc26_179 ((b)(3))]. **Bonus depreciation** of **100 percent** is available for qualified property acquired after January 19, 2025 [VERIFY: usc26_168 ((k)(1))] [VERIFY: pl119_21 (§70301)], and it has **no taxable-income limit**, so it can create or increase a loss. A business can elect out of bonus depreciation for a class of property when it would rather spread the deductions over later, higher-income years.

**Using an NOL wisely.** Because a post-2017 NOL can offset only 80 percent of taxable income [VERIFY: usc26_172 ((a)(2))], a business with large carryforwards will still pay some tax in a profitable year. Accelerating deductions into a year that already has an NOL deduction may do little; spreading them may do more.

**Timing income and deductions.** A cash-method business can defer income by billing later and accelerate deductions by paying expenses before year-end, as long as the payments are real and the expenses are ordinary and necessary. An accrual-method business cannot deduct an amount owed to a related cash-method payee until the payee includes it in income [VERIFY: usc26_267 ((a)(2))].

## The ACA employer rules (2.12) {#ch11-aca-employer}

Under section 4980H, an **applicable large employer (ALE)** may owe an assessable payment if it fails to offer affordable minimum essential coverage to its full-time employees and at least one of them receives a premium tax credit for exchange coverage [VERIFY: usc26_4980h ((a)-(b))].

- An employer is an ALE for a calendar year if its average workforce on business days was **50 or more full-time employees**, counting full-time equivalents, on business days in the **preceding** calendar year [VERIFY: usc26_4980h ((c)(2)(A))].
- A **full-time employee** averages at least **30 hours of service per week** [VERIFY: usc26_4980h ((c)(4)(A))].
- **Full-time equivalents** for a month are the total hours of the employees who are not full-time, divided by **120** [VERIFY: usc26_4980h ((c)(2)(E))].
- Related employers treated as a single employer are combined for the count, and an employer that tops 50 only because of seasonal workers for **120 days or fewer** is not an ALE [VERIFY: usc26_4980h ((c)(2)(B)-(C))].

The assessable payment amounts are indexed each year and are not deductible; check the current instructions for the 2026 amounts [VERIFY: usc26_4980h ((c)(5), (c)(7))].

**Worked example.** In 2025 an employer has 44 full-time employees each month, and its part-time staff work 960 hours a month in total. Full-time equivalents are 960 / 120 = 8, so it counts 44 + 8 = 52 employees and is an ALE for 2026.

### Practice set: filing, penalties and information returns (Q1-Q8)

**Q1.** A calendar-year S corporation that does not request an extension must file its 2026 Form 1120-S by

A. March 15, 2027
B. April 15, 2027
C. September 15, 2027
D. October 15, 2027

<!-- FORMAT: incomplete -->

### Answer key
**Q1: A** — Correct: calendar-year S corporation returns are due on the 15th day of March after the year ends [VERIFY: usc26_6072 ((b))]. Why not the others: B is the due date for a calendar-year C corporation; C is the S corporation's due date only with a 6-month extension; D is the extended due date for a calendar-year C corporation.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-due-dates-extensions -->

**Q2.** A calendar-year C corporation files Form 7004 on time for its 2026 return and pays its estimated balance by the regular due date. What is the extended due date of its 2026 Form 1120?

A. March 15, 2027
B. September 15, 2027
C. October 15, 2027
D. November 15, 2027

<!-- FORMAT: direct -->

### Answer key
**Q2: C** — Correct: a C corporation return is due April 15, 2027 [VERIFY: usc26_6072 ((a))], and a corporation gets an automatic 6-month extension; the shorter 5-month extension was limited to years that began before 2026 [VERIFY: usc26_6081 ((b))]. Why not the others: A is the unextended due date for partnerships and S corporations; B applies the 5-month limit that ended for years beginning in 2026; D gives more than the 6 months the law allows [VERIFY: usc26_6081 ((a))].

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-due-dates-extensions -->

**Q3.** A calendar-year C corporation extends its 2026 return, files it in July 2027 and pays the $18,000 balance due with the return. For that balance, the extension

A. Moves the payment due date to the extended filing date, so no interest is owed
B. Waives interest but not penalties
C. Converts the balance into an installment agreement
D. Extends only the time to file, so interest runs from April 15, 2027

<!-- FORMAT: incomplete -->

### Answer key
**Q3: D** — Correct: tax is due by the regular due date even when the filing date is extended, so interest runs from April 15, 2027, and a late-payment penalty can apply [VERIFY: i1120 (Late payment of tax)]. Why not the others: A treats an extension to file as an extension to pay; B reverses the rule, since interest is never waived just because a return was extended; C confuses an extension with a payment plan, which requires a separate request.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-due-dates-extensions -->

**Q4.** On March 10, 2027, the managing partner of a calendar-year partnership with 9 partners tells you the 2026 Form 1065 will not be ready until early August. If the partnership files Form 7004 by March 15 and then files by the extended due date, it owes no late-filing penalty. If it skips the extension and files on August 3, 2027, with no reasonable cause, what penalty will it owe?

A. $9,360
B. $11,700
C. $14,040
D. $28,080

<!-- FORMAT: direct -->

### Answer key
**Q4: B** — Correct: without an extension the return is late from March 15, 2027, and August 3 falls in the 5th month or part of a month [VERIFY: usc26_6698 ((a))]; at $260 per partner per month for returns required to be filed in 2027 [VERIFY: rp_2025_32 (§4.55)], 9 x 260 = 2,340 a month and 5 x 2,340 = 11,700, a cost the timely extension avoids [VERIFY: usc26_6081 ((a))]. Why not the others: A drops the partial fifth month, 4 x 2,340 = 9,360; C counts 6 months, 6 x 2,340 = 14,040, as if the penalty ran to the extended due date; D charges the 12-month maximum, 12 x 2,340 = 28,080, although the return was filed in the 5th month.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-late-filing-penalties -->

**Q5.** A calendar-year S corporation had the same 6 shareholders throughout 2026. It extended its 2026 Form 1120-S on time to September 15, 2027, but a dispute among the owners delayed filing until November 2, 2028. There is no reasonable cause. The owners ask what the late-filing penalty will be. What do you tell them?

A. $18,720
B. $20,280
C. $21,840
D. $31,200

<!-- FORMAT: direct -->

### Answer key
**Q5: A** — Correct: lateness is measured from the extended due date, and November 2, 2028, falls in the 14th month after September 15, 2027, but the penalty stops at 12 months [VERIFY: usc26_6699 ((a))]; at $260 per shareholder per month for returns required to be filed in 2027 [VERIFY: rp_2025_32 (§4.56)], 6 x 260 = 1,560 and 12 x 1,560 = 18,720. Why not the others: B counts only the 13 full months and ignores the cap, 13 x 1,560 = 20,280; C counts all 14 months and ignores the cap, 14 x 1,560 = 21,840; D measures from the original March 15 due date and ignores the cap, 20 x 1,560 = 31,200.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-late-filing-penalties -->

**Q6.** In the course of its business in 2026, an S corporation paid three unincorporated contractors for services: $1,900 to a designer, $2,000 to a carpenter and $7,500 to a consultant. How many Forms 1099-NEC must it file for these payments?

A. None
B. One
C. Two
D. Three

<!-- FORMAT: direct -->

### Answer key
**Q6: C** — Correct: the trigger for 2026 business payments, made after the December 31, 2025 change, is $2,000 or more [VERIFY: usc26_6041 ((a))] [VERIFY: pl119_21 (§70433)], which reaches the $2,000 carpenter and the $7,500 consultant but not the $1,900 designer. Why not the others: A ignores that payments at or above the threshold must be reported; B treats the threshold as more than $2,000 and drops the payment of exactly $2,000; D reports the $1,900 payment, which is below the threshold.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-information-returns -->

**Q7.** For 2026, a payment network must file Form 1099-K for a business payee only if the payee's

A. Gross payments exceed $20,000 or its transactions exceed 200
B. Gross payments exceed $20,000, with no transaction count required
C. Account receives any card or app payments during the year
D. Gross payments exceed $20,000 and its transactions exceed 200

<!-- FORMAT: incomplete -->

### Answer key
**Q7: D** — Correct: a third-party network reports a payee only when both tests are met, more than $20,000 of payments and more than 200 transactions [VERIFY: usc26_6050w ((e))]. Why not the others: A turns the two-part test into an either-or test; B drops the transaction test, which must also be met; C ignores both thresholds.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-information-returns -->

**Q8.** A small business files 25 required Forms 1099-NEC late but files all of them correctly within 30 days after the due date in 2027. Intentional disregard does not apply. The penalty for each return is

A. $60
B. $130
C. $260
D. $340

<!-- FORMAT: incomplete -->

### Answer key
**Q8: A** — Correct: for returns required to be filed in 2027, a failure corrected within 30 days after the due date costs $60 per return [VERIFY: rp_2025_32 (§4.57)]. Why not the others: B is the amount for a correction made after the 30-day window but still within the reduced-penalty period; C borrows the per-partner monthly amount for a late partnership return; D is the general penalty for a failure that is not corrected in time.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-information-returns -->

### Practice set: cash, international and deposit duties (Q9-Q14)

**Q9.** A furniture store organized as a C corporation receives $12,500 in cash from one customer for a dining set on March 3, 2026. All of the following are correct about the store's duties **EXCEPT**:

A. It must file Form 8300 by the 15th day after receiving the cash
B. It must give the customer a written statement by January 31, 2027
C. It must count cashier's checks and money orders as cash in some situations
D. It need not report because the customer bought a household item

<!-- FORMAT: except -->

### Answer key
**Q9: D** — Correct: the duty rests on the business receiving more than $10,000 in cash in its trade or business; what the customer buys does not matter [VERIFY: usc26_6050i ((a))]. Why not the others: A states the 15-day deadline in the regulations [VERIFY: cfr26_1_6050i_1 (Time, manner, and form of reporting)]; B states the written-statement deadline [VERIFY: usc26_6050i ((e))]; C reflects that certain monetary instruments count as cash [VERIFY: p583 (Form 8300)].

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-information-returns -->

**Q10.** A car dealership organized as an S corporation receives the following payments in 2026. Which one requires Form 8300?

A. A $15,000 wire transfer from the buyer's bank for a used truck
B. Exactly $10,000 in currency for a motorcycle, paid at delivery
C. $7,000 and then $4,500 in currency for the same car
D. A $9,800 personal check for a boat, paid at the closing

<!-- FORMAT: direct -->

### Answer key
**Q10: C** — Correct: related transactions are combined, and the two currency payments total $11,500, more than $10,000 [VERIFY: usc26_6050i ((a))]. Why not the others: A is a wire transfer, which is not cash; B is not more than $10,000, and the rule reaches only amounts above that figure; D is a personal check below the threshold, which is not cash in any event.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-information-returns -->

**Q11.** A domestic C corporation is 30 percent owned by a foreign corporation and 70 percent by U.S. citizens. In 2026 it buys inventory from its foreign shareholder. Which reporting duty does this create?

A. None, because U.S. persons own a majority of the stock
B. Form 5472, filed with its Form 1120
C. Form 8300 for each payment to the foreign shareholder
D. Form 1099-NEC to the foreign shareholder for the purchase price

<!-- FORMAT: direct -->

### Answer key
**Q11: B** — Correct: a domestic corporation that is at least 25 percent foreign-owned must report its transactions with foreign related parties [VERIFY: usc26_6038a ((a), (c)(1))], which it does on Form 5472 filed with its return [VERIFY: i1120 (Form 5472)]. Why not the others: A uses a majority test, but the trigger is 25 percent ownership by one foreign person; C applies a form for cash the business receives, not payments it makes; D applies a form for payments for services, not inventory purchases.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-international-returns -->

**Q12.** An employer files Form 941. Its taxes reported for the quarters from July 1, 2024, through June 30, 2025, totaled $48,500. When must it deposit the employment taxes on wages it pays in March 2026?

A. By March 31, 2026, because deposits are due by month-end
B. By the Wednesday or Friday after each payday, as a semiweekly depositor
C. With its first-quarter Form 941, due April 30, 2026
D. By April 15, 2026, as a monthly depositor

<!-- FORMAT: direct -->

### Answer key
**Q12: D** — Correct: the 2026 lookback period runs from July 1, 2024, through June 30, 2025, and $50,000 or less in that period makes the employer a monthly depositor, which deposits a month's taxes by the 15th of the next month [VERIFY: p15 (Table 1; Monthly Deposit Schedule)]. Why not the others: A invents a month-end deadline; B applies the semiweekly schedule, which starts above $50,000; C treats deposits as payable with the quarterly return, which the deposit rules do not allow.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-deposits -->

**Q13.** A monthly-schedule employer runs a large bonus payroll on Friday, November 13, 2026, and accumulates $104,000 of employment taxes that day. What is the result?

A. It deposits by December 15, 2026, under its normal monthly schedule
B. It deposits by Wednesday, November 18, 2026, under the semiweekly schedule
C. Deposit by the next business day; semiweekly through 2027
D. It pays the tax with its fourth-quarter Form 941

<!-- FORMAT: direct -->

### Answer key
**Q13: C** — Correct: taxes of $100,000 or more accumulated on one day must be deposited by the next business day, and a monthly depositor that hits the threshold becomes a semiweekly depositor for the rest of the year and the following year [VERIFY: p15 ($100,000 Next-Day Deposit Rule)]. Why not the others: A ignores the next-day rule; B uses the semiweekly deadline instead of the next-day deadline; D ignores both the deposit requirement and the next-day rule.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-deposits -->

**Q14.** An employer makes a required $60,000 employment tax deposit 4 days late. Reasonable cause does not apply and no IRS notice has been issued. What is the failure-to-deposit penalty?

A. $1,200
B. $3,000
C. $6,000
D. $9,000

<!-- FORMAT: direct -->

### Answer key
**Q14: A** — Correct: a deposit no more than 5 days late carries a 2 percent penalty [VERIFY: usc26_6656 ((b)(1)(A))], so 0.02 x 60,000 = 1,200. Why not the others: B applies the 5 percent rate for 6 to 15 days, 0.05 x 60,000 = 3,000; C applies the 10 percent rate for more than 15 days, 0.1 x 60,000 = 6,000; D applies the 15 percent rate that follows an unpaid IRS notice, 0.15 x 60,000 = 9,000.

<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch11-deposits -->

### Practice set: records, entity choice and planning (Q15-Q28)

**Q15.** An S corporation reimburses employees for business travel. All of the following are requirements for the reimbursements to be paid under an accountable plan **EXCEPT**:

A. The expenses must have a business connection to the employee's work
B. Employees must substantiate the expenses within a reasonable period
C. Employees must return any excess amount within a reasonable period
D. The reimbursements must go through payroll with withholding

<!-- FORMAT: except -->

### Answer key
**Q15: D** — Correct: payments under an accountable plan are excluded from wages, so they are not run through payroll with withholding; withholding applies to nonaccountable plans [VERIFY: cfr26_1_62_2 ((c)(2), (h)(2))]. Why not the others: A is the business-connection requirement; B is the substantiation requirement; C is the return-of-excess requirement, all three of which an accountable plan must meet [VERIFY: cfr26_1_62_2 ((d)-(f))].

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-records-accountable-plans -->

**Q16.** Under the fixed date method for an accountable plan, an employee substantiates an expense within a reasonable period if the employee accounts for it within

A. 30 days
B. 60 days
C. 120 days
D. 180 days

<!-- FORMAT: incomplete -->

### Answer key
**Q16: B** — Correct: under the fixed date method, substantiation within 60 days after the expense is paid or incurred is treated as reasonable [VERIFY: cfr26_1_62_2 ((g)(2)(i))]. Why not the others: A is the window for an advance before the expense; C is the window for returning excess amounts; D is not a period the fixed date method uses.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-records-accountable-plans -->

**Q17.** A calendar-year S corporation expects $150,000 of taxable income from its business in 2026 before cost recovery. In May 2026 it buys and places in service $400,000 of new equipment that qualifies for both section 179 and bonus depreciation. The owners want the largest possible 2026 deduction, even if it creates a loss. What should you advise?

A. Elect section 179 for the full $400,000, because section 179 has no income limit
B. Elect out of bonus depreciation and use regular MACRS for the largest deduction
C. Defer placing the equipment in service until 2027 to get a larger deduction
D. Claim bonus depreciation, which can create a loss

<!-- FORMAT: direct -->

### Answer key
**Q17: D** — Correct: 100 percent bonus depreciation applies to qualified property acquired after January 19, 2025 [VERIFY: usc26_168 ((k)(1))] [VERIFY: pl119_21 (§70301)] and is not limited by taxable income, while section 179 cannot exceed taxable income from the active business [VERIFY: usc26_179 ((b)(3))]. Why not the others: A ignores the business-income limit on section 179, which would cap it at $150,000 this year; B gives up the full first-year write-off for smaller annual deductions; C moves the deduction to a later year instead of increasing it now.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-timing-planning -->

**Q18.** An employer reimburses an employee 80 cents per mile for 3,400 substantiated business miles driven in 2026, and the employee does not have to return any excess. How much of the reimbursement must be treated as wages?

A. $255
B. $1,530
C. $2,465
D. $2,720

<!-- FORMAT: direct -->

### Answer key
**Q18: A** — Correct: the allowance is 0.8 x 3,400 = 2,720; the amount deemed substantiated at the 2026 standard rate is 0.725 x 3,400 = 2,465 [VERIFY: notice_2026_10 (§3)]; the excess, 2,720 - 2,465 = 255, is treated as paid under a nonaccountable plan [VERIFY: cfr26_1_62_2 ((h)(2)(i)(B))]. Why not the others: B treats only the 35-cent depreciation component as substantiated, 0.35 x 3,400 = 1,190 and 2,720 - 1,190 = 1,530; C is the excluded part, not the wages; D treats the whole allowance as wages although the miles were substantiated.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-records-accountable-plans -->

**Q19.** A business owner asks how long she must keep her company's employment tax records. What is the minimum period?

A. 2 years
B. 3 years
C. 4 years
D. 7 years

<!-- FORMAT: direct -->

### Answer key
**Q19: C** — Correct: employment tax records must be kept for at least 4 years [VERIFY: p15 (Recordkeeping)]. Why not the others: A is shorter than any record-retention period the IRS gives; B is the general period for income tax records, not employment tax records [VERIFY: p583 (How Long To Keep Records)]; D is the period for claims involving worthless securities or bad debts.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-records-accountable-plans -->

**Q20.** A new LLC owner runs every business receipt and expense through her personal checking account. All of the following are sound recordkeeping advice **EXCEPT**:

A. Open a separate business checking account
B. Keep one shared account and sort it out at tax time
C. Record money she takes out as an owner draw, not an expense
D. Deposit every business receipt in the business account

<!-- FORMAT: except -->

### Answer key
**Q20: B** — Correct: mixing personal and business funds makes it hard to prove which deposits are not income and which payments are business expenses, which is why the IRS recommends a separate business account [VERIFY: p583 (Business checkbook)]. Why not the others: A is the first step the IRS suggests for a new business; C separates owner withdrawals from deductible expenses; D keeps a complete record of receipts.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-records-accountable-plans -->

**Q21.** Two U.S. founders and an investor who is a nonresident alien will form a business that expects losses for its first three years. They want those losses on their own returns and only one level of tax on profits. Which entity should you suggest?

A. An S corporation
B. A C corporation
C. An LLC taxed as a partnership
D. A sole proprietorship owned by one founder

<!-- FORMAT: direct -->

### Answer key
**Q21: C** — Correct: an LLC taxed as a partnership passes losses to its members and taxes profits once at the owner level, and it can admit a foreign investor; an S corporation cannot have a nonresident alien shareholder [VERIFY: usc26_1361 ((b)(1))]. Why not the others: A fails because of the nonresident alien investor; B keeps losses inside the corporation and taxes profits twice; D cannot have three owners.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-entity-selection -->

**Q22.** A client is weighing a C corporation for her growing business. All of the following are true of operating as a C corporation in 2026 **EXCEPT**:

A. The owners can claim the QBI deduction on the corporation's profits
B. The corporation pays a flat 21 percent income tax
C. Dividends from after-tax profits are taxed again to shareholders
D. Operating losses stay in the corporation as NOL carryforwards

<!-- FORMAT: except -->

### Answer key
**Q22: A** — Correct: the QBI deduction is not available for income earned by a C corporation [VERIFY: usc26_199a ((a))]. Why not the others: B states the flat corporate rate [VERIFY: usc26_11 ((b))]; C describes the second level of tax on distributed profits; D reflects that a C corporation computes and carries its own NOLs [VERIFY: usc26_172 ((b)(1)(A))].

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-entity-selection -->

**Q23.** A sole proprietor began operating a bakery in 2024 and has $30,000 of start-up costs still unamortized when she sells the entire business in 2026. The unamortized start-up costs are

A. Lost, because amortization stops when the business ends
B. Deductible as a loss in 2026, the year of the sale
C. Added to the buyer's basis in the business assets
D. Carried forward and amortized over the rest of the 180 months

<!-- FORMAT: incomplete -->

### Answer key
**Q23: B** — Correct: when a trade or business is completely disposed of before the 180-month period ends, the deferred start-up costs can be deducted as a loss [VERIFY: usc26_195 ((b)(2))]. Why not the others: A ignores the disposition rule; C moves the seller's costs to the buyer, who takes a cost basis in what it buys; D keeps amortizing costs for a business she no longer owns.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-life-cycle-transfers -->

**Q24.** A client is the sole shareholder of a C corporation. She wants the corporation to distribute to her a building worth $500,000 with an adjusted basis of $320,000. What should you tell her about the corporation's tax result?

A. The corporation recognizes no gain because the building goes to its owner
B. The corporation recognizes gain only if the building is later sold by the shareholder
C. The corporation deducts the building's fair market value as a dividend paid
D. It recognizes gain as if it sold the building at fair market value

<!-- FORMAT: direct -->

### Answer key
**Q24: D** — Correct: a corporation that distributes property worth more than its adjusted basis recognizes gain as if it had sold the property [VERIFY: p542 (Gain from property distributions)], here a gain of 500,000 - 320,000 = 180,000. Why not the others: A applies the partnership rule to a corporation; B delays the corporation's gain to a later sale by someone else; C treats a dividend as deductible, which a corporation's distributions are not.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-life-cycle-transfers -->

**Q25.** A married partner in a medical practice organized as a partnership files jointly. His 2026 taxable income before the QBI deduction is $560,000, and his only QBI is from the practice. Which step could restore part of his QBI deduction?

A. Converting more of his share of profits into section 707(c) payments for his services
B. Bringing taxable income under $553,500, for example with a bigger retirement contribution
C. Electing on the partnership return to treat the medical practice as a non-SSTB
D. Moving the practice into a C corporation and claiming the deduction at that level

<!-- FORMAT: direct -->

### Answer key
**Q25: B** — Correct: a medical practice is an SSTB [VERIFY: usc26_199a ((d)(2))], and an owner past the $553,500 end of the 2026 joint range gets nothing from it [VERIFY: rp_2025_32 (§4.26)]; bringing taxable income back inside the range restores an applicable percentage [VERIFY: usc26_199a ((d)(3))]. Why not the others: A removes income from QBI, because payments for a partner's services are excluded [VERIFY: usc26_199a ((c)(4))]; C invents an election, since SSTB status follows the nature of the services; D moves the income to a taxpayer that cannot claim the deduction at all.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-entity-selection -->

**Q26.** A calendar-year C corporation that is not a tax shelter had gross receipts of $29,500,000 in 2023, $33,500,000 in 2024 and $35,500,000 in 2025. It asks whether it can use the cash method for 2026. What do you tell it?

A. Yes, because each year's receipts stayed near the limit
B. Yes, because C corporations may always choose the cash method
C. No; the average for its prior three years is over this year's limit
D. No, because only its most recent year's receipts are tested

<!-- FORMAT: direct -->

### Answer key
**Q26: C** — Correct: the receipts total 29,500,000 + 33,500,000 = 63,000,000 and 63,000,000 + 35,500,000 = 98,500,000; the average is 98,500,000 / 3 = 32,833,333.33, which is more than the $32,000,000 gross receipts test for 2026 [VERIFY: rp_2025_32 (§4.30)], so the corporation may not use the cash method [VERIFY: usc26_448 ((a), (c))]. Why not the others: A judges the years one by one instead of averaging them; B ignores that a C corporation needs to meet the gross receipts test; D tests one year instead of the 3-year average.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-methods-workers -->

**Q27.** A business that is unsure whether a worker should be treated as an employee or an independent contractor can ask the IRS for a determination by filing

A. Form W-9
B. Form SS-8
C. Form SS-4
D. A letter to the Social Security Administration

<!-- FORMAT: incomplete -->

### Answer key
**Q27: B** — Correct: a business that wants the IRS to decide whether a worker is an employee files Form SS-8 [VERIFY: p15 (IRS help)]. Why not the others: A is the form a business uses to collect a payee's taxpayer identification number; C is the application for an employer identification number; D sends the question to the wrong agency, since the IRS makes this determination.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-methods-workers -->

**Q28.** In each month of 2025, an employer had 42 full-time employees, and its part-time employees worked a total of 1,200 hours. Is it an applicable large employer for 2026?

A. Yes; 42 full-time employees plus 10 equivalents is at least 50
B. No, because part-time hours do not count toward the 50-employee test
C. No, because it has fewer than 50 full-time employees on its payroll
D. Yes, because any employer with more than 25 employees is covered

<!-- FORMAT: direct -->

### Answer key
**Q28: A** — Correct: full-time equivalents are the part-time hours divided by 120, so 1,200 / 120 = 10, and 42 + 10 = 52, an average of at least 50 in the prior year [VERIFY: usc26_4980h ((c)(2)(A), (c)(2)(E))]. Why not the others: B ignores the full-time-equivalent rule; C counts only full-time employees; D borrows the 25-employee figure from the small employer health credit, which has nothing to do with the large-employer test.

<!-- TAG: d2 | OUTLINE: 2.12 | TEACH: ch11-aca-employer -->
