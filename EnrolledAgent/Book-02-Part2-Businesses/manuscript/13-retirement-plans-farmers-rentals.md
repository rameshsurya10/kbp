# Chapter 13: Retirement Plans, Farmers and Rental Property

<!-- drafting-notes: Domain d3, 54 items: 3.4 x20 (Q1-Q20), 3.5 x14 (Q21-Q34), 3.6 x20 (Q35-Q54). Formats: 32 direct, 14 incomplete sentence, 8 EXCEPT. Drafted 2026-11-24 per WRITER-BRIEF.md. Every 2026 retirement figure is read in Notice 2025-67 (notice_2025_67); the 2026 social security wage base in Pub 15 (2026). Statutory rules are read on LII: IRC 401, 402, 404, 408, 410, 414, 415, 416, 4975 (retirement); 126, 168, 451, 1033, 1231, 1301, 1401, 1402, 6654 (farmers); 168, 280A, 469 (rentals). 402, 410, 414, 416, 451, 1301, 6654, 126 and 1401 were newly cached 2026-11-24 (tools/refcache/_pending/13-retirement-plans-farmers-rentals.json). Prior-year Pubs 560, 225, 527 and 925 (2025 or older) supply rules only: the self-employed contribution-rate method, Form 5500-series reporting, crop shares and Form 4835, patronage dividends, the farm property classes, the weather-related livestock computation steps, advance rent and security deposits, repair days and the 7-day average-stay rule; never a 2026 number. Not keyed (not final or not cached): the Form 5500-EZ asset threshold, the Form 5500 due date, the farm optional SE method amounts, section 280F limits. Figure F6 (rental loss path) was drawn by figures/build_svgs.py and placed in ch13-passive-allowance on 2026-11-24. No fictional personal names are used; clients are described by role. -->

This chapter covers three groups of specialized taxpayers. The first is the employer that sponsors a retirement plan, including a self-employed owner who is both employer and participant. The second is the farmer, whose income, depreciation, disaster relief and estimated tax follow their own rules. The third is the owner of rental real estate, who has to sort out rental income, the residential or commercial label, personal use of a vacation home and the passive loss limits. The exam tests all three through short computations: the 2026 contribution limits, a SEP or SIMPLE contribution, the farmer's single estimated payment, the livestock postponement, the rental share of expenses and the $25,000 allowance. Every number below is the tax year 2026 value. The rules are exam practice, not advice for a real return, so check the current instructions before you apply them for a client.

## Qualified and nonqualified plans (3.4) {#ch13-plan-types}

A **qualified plan** meets the requirements of section 401(a): it is written, it exists for the exclusive benefit of employees and their beneficiaries, it does not discriminate in favor of highly compensated employees, and it respects the dollar limits [VERIFY: usc26_401 ((a))]. In exchange the employer deducts its contributions when it makes them, the trust's earnings grow tax-free, and employees pay tax only when they take distributions. Qualified plans come in two families:

- **Defined contribution plans** (profit-sharing plans, 401(k) plans, money purchase plans) give each participant an account. The benefit is whatever the account holds.
- **Defined benefit plans** promise a stated benefit at retirement, usually based on pay and years of service, and the employer funds whatever is needed to pay it.

A **nonqualified plan**, such as a deferred compensation agreement for executives, skips the qualification rules and can favor a few people. The trade-off is timing: the employer deducts deferred compensation only in the employer's tax year in which the amount is included in the employee's income [VERIFY: usc26_404 ((a)(5))]. The employer cannot deduct the promise years ahead of the employee's tax.

**Employer deduction limit.** An employer's yearly deduction for contributions to a profit-sharing or stock bonus plan is generally capped at 25 percent of the pay of the employees the plan covers, and any amount contributed above the cap carries over to later years [VERIFY: usc26_404 ((a)(3)(A))]. Only the first $360,000 of each employee's 2026 pay counts for this and the other percentage-of-pay rules [VERIFY: notice_2025_67 (401(a)(17), 404(l) limit)].

## Contribution limits for 2026 (3.4) {#ch13-plan-limits}

The 2026 cost-of-living figures [VERIFY: notice_2025_67]:

| Limit for 2026 | Amount |
|---|---|
| Employee salary deferrals (401(k), 403(b), governmental 457(b)) | $24,500 |
| Catch-up for participants age 50 or older (401(k) and similar plans) | $8,000 |
| Catch-up for participants who reach age 60, 61, 62 or 63 in 2026 (in place of the age-50 amount) | $11,250 |
| SIMPLE salary reduction (larger employers that do not elect the higher limit) | $17,000 |
| SIMPLE salary reduction (employers with 25 or fewer employees, or electing employers) | $18,100 |
| SIMPLE catch-up, age 50 or older / ages 60 to 63 | $4,000 / $5,250 |
| Annual additions to a defined contribution account | $72,000 |
| Annual benefit from a defined benefit plan | $290,000 |
| Compensation taken into account | $360,000 |
| Highly compensated employee pay threshold | $160,000 |
| Key employee (officer) pay threshold for top-heavy testing | $235,000 |

**How the limits fit together.** The elective deferral limit caps what an employee chooses to defer from pay. The annual additions limit caps everything added to one person's account in a year: deferrals, employer matches, profit-sharing contributions and forfeitures [VERIFY: usc26_415 ((c)(1))]. Catch-up contributions sit on top of the deferral limit. **Worked example:** a 52-year-old employee may defer 24,500 + 8,000 = 32,500, or $32,500, in 2026. A 61-year-old uses the larger catch-up instead: 24,500 + 11,250 = 35,750.

**Roth catch-up rule.** An employee whose 2025 FICA wages from the employer exceeded $150,000 must make 2026 catch-up contributions to a 401(k) or similar plan as Roth (after-tax) contributions [VERIFY: notice_2025_67 (414(v)(7)(A) threshold)]. The rule does not apply to SEP or SIMPLE IRA plans.

## SEP and SIMPLE plans for small employers (3.4) {#ch13-sep-simple}

**SEP (simplified employee pension).** The employer contributes to a traditional IRA for each eligible employee. No employee deferrals are allowed in a new SEP, and the same percentage of pay goes to every participant.

- **Who must be covered.** Every employee who is at least 21, has worked for the employer in at least 3 of the last 5 years, and was paid at least the yearly threshold, which is $800 for 2026 [VERIFY: usc26_408 ((k)(2))] [VERIFY: notice_2025_67 (408(k)(2)(C) threshold)]. The employer may use easier conditions but not stricter ones.
- **How much.** An employee may receive up to the lesser of 25 percent of compensation or the $72,000 annual additions limit, with only $360,000 of pay counted [VERIFY: usc26_402 ((h)(2))] [VERIFY: notice_2025_67].
- **When.** Contributions made by the due date of the employer's return, including extensions, count for that year [VERIFY: usc26_404 ((h)(1)(B))].

**Self-employed owners.** A sole proprietor or partner figures the contribution on net earnings from self-employment after subtracting the deduction for one-half of self-employment tax and the contribution itself. Because the contribution reduces the base it is figured on, Pub 560's rate worksheet turns the plan rate into a smaller rate for the owner: divide the plan rate by 1 plus the plan rate. For a 25 percent plan, 0.25 / 1.25 = 0.2, so the owner's rate is 20 percent [VERIFY: p560 (Rate Table for Self-Employed)]. **Worked example:** an owner with net earnings of $80,000 after the half-SE-tax deduction contributes 0.2 x 80,000 = 16,000, or $16,000.

**SIMPLE IRA.** A savings incentive match plan for employees lets employees defer pay into IRAs, with a required employer contribution.

- **Who may sponsor it.** An employer that had no more than 100 employees with at least $5,000 of compensation in the preceding year [VERIFY: usc26_408 ((p)(2)(C)(i))], and that maintains no other qualified plan for the same employees during the year [VERIFY: usc26_408 ((p)(2)(D))].
- **Deferral limit.** $17,000 for 2026, or $18,100 for an employer with 25 or fewer such employees or an employer that elects the higher limit [VERIFY: usc26_408 ((p)(2)(E))] [VERIFY: notice_2025_67 (408(p)(2)(E) limits)]. An electing employer with more than 25 employees must then match up to 4 percent instead of 3 percent.
- **Employer contribution.** Either a dollar-for-dollar match of each employee's deferrals up to 3 percent of pay (the employer may choose a rate as low as 1 percent in no more than 2 years out of 5) [VERIFY: usc26_408 ((p)(2)(C)(ii))], or a 2 percent nonelective contribution for every eligible employee paid at least $5,000, whether or not the employee defers [VERIFY: usc26_408 ((p)(2)(B))]. **Worked example:** an employee paid $75,000 defers $6,000. Under the 3 percent match, 0.03 x 75,000 = 2,250, so the match is $2,250 because the deferral is larger. Under the 2 percent option, the employer would put in 0.02 x 75,000 = 1,500.
- **Setup.** Pub 560 explains that a SIMPLE IRA plan is generally set up between January 1 and October 1 of the year it starts.

## Nondiscrimination, coverage and reporting (3.4) {#ch13-nondiscrimination}

**Why the tests exist.** A qualified plan gets its tax benefits only if it serves rank-and-file employees too. Contributions or benefits may not discriminate in favor of highly compensated employees [VERIFY: usc26_401 ((a)(4))], and the plan must cover enough non-highly compensated employees.

**Highly compensated employee (HCE).** An employee is an HCE for 2026 if the employee owned more than 5 percent of the employer at any time in 2026 or 2025, or was paid more than the threshold amount in the preceding year [VERIFY: usc26_414 ((q)(1))]. The 2026 cost-of-living figure for that threshold is $160,000 [VERIFY: notice_2025_67 (414(q)(1)(B) threshold)]. Ownership alone is enough: a 6 percent owner paid a modest salary is still an HCE.

**Eligibility.** A qualified plan generally cannot make an employee wait past age 21 and one year of service (a 12-month period with at least 1,000 hours) before joining [VERIFY: usc26_410 ((a)(1), (a)(3))].

**Top-heavy plans.** A plan is top-heavy when more than 60 percent of its accounts or accrued benefits belong to key employees [VERIFY: usc26_416 ((g)(1))]. Key employees include officers paid more than $235,000 for 2026 [VERIFY: notice_2025_67 (416(i)(1)(A)(i) threshold)]. A top-heavy plan must give minimum contributions or benefits to the other participants.

**Reporting.** Qualified plans generally file an annual return/report in the Form 5500 series (Form 5500, 5500-SF or, for a one-participant plan, 5500-EZ), which reports the plan's assets, finances and operations; Pub 560 explains which form fits, and a small one-participant plan may be excused below an asset level (check the current Form 5500-EZ instructions) [VERIFY: p560 (Reporting Requirements)].

## Prohibited transactions (3.4) {#ch13-prohibited-transactions}

A plan's money must be used for the participants, not for the people who control or deal with the plan. A **prohibited transaction** is any direct or indirect dealing between a plan and a **disqualified person**, including a sale, exchange or lease of property, a loan or other extension of credit, furnishing goods, services or facilities, and any transfer or use of plan assets for a disqualified person's benefit [VERIFY: usc26_4975 ((c)(1))].

**Disqualified persons** include plan fiduciaries, people providing services to the plan, the employer, an owner of 50 percent or more of the employer, and family members of those people [VERIFY: usc26_4975 ((e)(2))]. "Family" means a spouse, ancestors, lineal descendants and the spouses of lineal descendants [VERIFY: usc26_4975 ((e)(6))]. A brother or sister is not on the list.

**The two-tier tax.** The disqualified person who takes part pays a first-tier tax of 15 percent of the amount involved for every year, or part year, until the taxable period ends [VERIFY: usc26_4975 ((a))]. When the problem is still uncorrected at the end of that period, a second-tier tax of 100 percent of the amount involved follows [VERIFY: usc26_4975 ((b))]. A fiduciary acting only as a fiduciary does not pay these taxes. **Worked example:** a plan lends $30,000 to the employer's majority owner, and the loan is repaid within the first year: 0.15 x 30,000 = 4,500, so the first-tier tax is $4,500.

### Practice set: retirement plans (Q1-Q20)

**Q1.** For 2026, the most an employee under age 50 may defer from pay into a 401(k) plan is

A. $17,000
B. $24,500
C. $32,500
D. $72,000

<!-- FORMAT: incomplete -->

### Answer key
**Q1: B** — Correct: the 2026 limit on elective deferrals under section 402(g)(1) is $24,500 [VERIFY: notice_2025_67 (402(g)(1) limit)]. Why not the others: A is the SIMPLE salary reduction limit for a larger employer; C adds the age-50 catch-up, which this employee is too young to use; D is the annual additions limit on all contributions to one account.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-plan-limits -->

**Q2.** A 52-year-old employee participates in her employer's 401(k) plan in 2026 and earns $140,000. What is the most she may defer, including catch-up contributions?

A. $24,500
B. $28,500
C. $32,500
D. $35,750

<!-- FORMAT: direct -->

### Answer key
**Q2: C** — Correct: the deferral limit plus the age-50 catch-up is 24,500 + 8,000 = 32,500 [VERIFY: notice_2025_67 (402(g)(1) and 414(v)(2)(B)(i) limits)]. Why not the others: A leaves out the age-50 catch-up she is entitled to; B adds the SIMPLE catch-up, 24,500 + 4,000 = 28,500; D uses the larger catch-up reserved for ages 60 to 63.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-plan-limits -->

**Q3.** Which of these retirement arrangements generally files an annual return/report in the Form 5500 series?

A. A nonqualified deferred compensation promise to one executive
B. A traditional IRA the employee opened on her own
C. A Roth IRA funded with after-tax money
D. A 401(k) plan covering 30 employees

<!-- FORMAT: direct -->

### Answer key
**Q3: D** — Correct: qualified plans such as a 401(k) generally file a Form 5500-series annual return/report showing the plan's assets and operations [VERIFY: p560 (Reporting Requirements)]. Why not the others: A is an unfunded promise, not a qualified plan trust that reports on the Form 5500 series; B is an individual account, and the trustee reports contributions to the IRS on its own forms; C is an individual account outside the employer plan rules.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-nondiscrimination -->

**Q4.** An employee who turns 62 in 2026 participates in a 401(k) plan and earned $95,000 in 2025 FICA wages. What is the most he may defer in 2026, including catch-up contributions?

A. $29,750
B. $32,500
C. $35,750
D. $72,000

<!-- FORMAT: direct -->

### Answer key
**Q4: C** — Correct: an employee who reaches age 60, 61, 62 or 63 in 2026 uses the larger catch-up in place of the age-50 amount, so 24,500 + 11,250 = 35,750 is his ceiling for the year [VERIFY: notice_2025_67 (414(v)(2)(E)(i) limit)]. Why not the others: A adds the SIMPLE catch-up for ages 60 to 63, 24,500 + 5,250 = 29,750; B uses the ordinary age-50 catch-up; D uses the annual additions limit, which caps total account additions, not deferrals.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-plan-limits -->

**Q5.** An employer with 40 employees paid at least $5,000 each maintains a SIMPLE IRA plan and has not elected the higher deferral limit. A 55-year-old employee wants to defer as much as possible in 2026. What is the maximum?

A. $17,000
B. $21,000
C. $22,100
D. $25,000

<!-- FORMAT: direct -->

### Answer key
**Q5: B** — Correct: the SIMPLE limit for a larger, non-electing employer is $17,000, and the SIMPLE catch-up for age 50 or older is $4,000, so 17,000 + 4,000 = 21,000 is the most this employee can put in [VERIFY: notice_2025_67 (408(p)(2)(E)(i)(III) and 414(v)(2)(B)(ii) limits)]. Why not the others: A leaves out the catch-up for a participant age 50 or older; C uses the $18,100 limit for small or electing employers, 18,100 + 4,000 = 22,100; D adds the 401(k) catch-up, 17,000 + 8,000 = 25,000, instead of the SIMPLE catch-up.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-sep-simple -->

**Q6.** An employer's SEP uses the most restrictive coverage rules the law allows. The employer may leave out of its 2026 SEP contribution all of the following employees **EXCEPT**:

A. a 20-year-old who has worked there for 3 years
B. a 40-year-old who has worked in 2 of the last 5 years
C. a 30-year-old in her fourth straight year, paid $5,000
D. a 35-year-old long-time part-timer paid $700 in 2026

<!-- FORMAT: except -->

### Answer key
**Q6: C** — Correct: a SEP must cover each employee who is at least 21, has worked in at least 3 of the last 5 years and is paid at least the 2026 threshold of $800 [VERIFY: usc26_408 ((k)(2))] [VERIFY: notice_2025_67 (408(k)(2)(C) threshold)]. This employee meets every test. Why not the others: A may be left out because the employee has not reached age 21; B may be left out because the employee has not worked in 3 of the last 5 years; D may be left out because the pay is under the $800 threshold for 2026.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-sep-simple -->

**Q7.** An employee paid $60,000 in 2026 defers $5,000 into her employer's SIMPLE IRA. The employer uses the standard matching formula with no reduced rate. What is the employer's matching contribution?

A. $1,200
B. $1,800
C. $3,000
D. $5,000

<!-- FORMAT: direct -->

### Answer key
**Q7: B** — Correct: the employer matches deferrals dollar for dollar up to 3 percent of pay, and 0.03 x 60,000 = 1,800 is less than the 5,000 deferred [VERIFY: usc26_408 ((p)(2)(C)(ii))]. Why not the others: A uses the 2 percent nonelective rate, 0.02 x 60,000 = 1,200; C matches the 5 percent deferral rate, 0.05 x 60,000 = 3,000, past the 3 percent cap; D matches every dollar deferred with no percentage-of-pay cap.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-sep-simple -->

**Q8.** An employer elects the 2 percent nonelective contribution for its SIMPLE IRA plan in 2026. An eligible employee paid $46,000 defers nothing. How much must the employer contribute for her?

A. $460
B. $820
C. $920
D. $1,380

<!-- FORMAT: direct -->

### Answer key
**Q8: C** — Correct: the nonelective contribution goes to every eligible employee paid at least $5,000, whether or not the employee defers, so 0.02 x 46,000 = 920 [VERIFY: usc26_408 ((p)(2)(B))]. Why not the others: A uses 1 percent, the lowest rate allowed for a reduced match, 0.01 x 46,000 = 460; B applies 2 percent only to pay above the $5,000 eligibility line, 46,000 - 5,000 = 41,000, then 0.02 x 41,000 = 820; D uses the 3 percent match rate, 0.03 x 46,000 = 1,380, which applies only to deferrals.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-sep-simple -->

**Q9.** For 2026, each of the following employers may sponsor a SIMPLE IRA plan **EXCEPT**:

A. a firm with 12 employees and no other plan
B. a firm with 95 employees paid $5,000 or more last year
C. a sole proprietor with 3 employees
D. one that also keeps a profit-sharing plan for the same staff

<!-- FORMAT: except -->

### Answer key
**Q9: D** — Correct: a SIMPLE IRA is available to an employer with no more than 100 employees paid at least $5,000 in the prior year [VERIFY: usc26_408 ((p)(2)(C)(i))], but not while it maintains another qualified plan for the same employees [VERIFY: usc26_408 ((p)(2)(D))]. Why not the others: A meets the size test and has no other plan; B is within the limit of 100 employees paid at least $5,000; C meets the size test, and self-employed owners may sponsor a SIMPLE IRA.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-sep-simple -->

**Q10.** A corporation contributes 25 percent of pay to each eligible employee's SEP-IRA for 2026. Its chief engineer was paid $400,000. What is the largest contribution it can make for her?

A. $72,000
B. $80,000
C. $90,000
D. $100,000

<!-- FORMAT: direct -->

### Answer key
**Q10: A** — Correct: only 360,000 of pay counts, and 0.25 x 360,000 = 90,000, but a SEP contribution cannot exceed the 2026 annual additions limit, which trims 18,000 from the formula amount, leaving 90,000 - 18,000 = 72,000 [VERIFY: usc26_402 ((h)(2))] [VERIFY: notice_2025_67 (415(c)(1)(A) limit)]. Why not the others: B uses the self-employed owner's 20 percent rate on full pay, 0.2 x 400,000 = 80,000, for an employee; C applies 25 percent to capped pay but skips the annual additions limit; D applies 25 percent to full pay, 0.25 x 400,000 = 100,000, ignoring both limits.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-sep-simple -->

**Q11.** A sole proprietor has a SEP with a 25 percent contribution rate. Her 2026 net earnings from self-employment, after the deduction for one-half of self-employment tax but before the SEP contribution, are $100,000. What is the most she may contribute for herself?

A. $18,470
B. $20,000
C. $24,500
D. $25,000

<!-- FORMAT: direct -->

### Answer key
**Q11: B** — Correct: the owner's rate is 0.25 / 1.25 = 0.2, and 0.2 x 100,000 = 20,000 [VERIFY: p560 (Rate Table for Self-Employed)]. Why not the others: A cuts earnings again by the 0.9235 factor already reflected in the half-SE-tax deduction: 0.9235 x 100,000 = 92,350, then 0.2 x 92,350 = 18,470; C uses the elective deferral limit, which does not apply to a SEP; D applies the plan's 25 percent rate without reducing it for the owner's own contribution.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-sep-simple -->

**Q12.** With respect to a company's 401(k) plan, all of the following are disqualified persons **EXCEPT**:

A. the company sponsoring the plan
B. the 60 percent owner's daughter
C. the 60 percent owner's brother
D. the plan's investment adviser

<!-- FORMAT: except -->

### Answer key
**Q12: C** — Correct: disqualified persons include the employer, fiduciaries, service providers, owners of 50 percent or more and their family, and family means a spouse, ancestors, lineal descendants and their spouses, which leaves out siblings [VERIFY: usc26_4975 ((e)(2), (e)(6))]. Why not the others: A is disqualified as the employer of covered employees; B is disqualified as a lineal descendant of a 50 percent owner; D is disqualified as a fiduciary or service provider.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-prohibited-transactions -->

**Q13.** In 2026 a profit-sharing plan sells a parcel of land worth $40,000 to the employer's 70 percent owner. The sale is corrected before the end of 2026, so the taxable period covers one year. What first-tier tax does the owner owe?

A. $6,000
B. $12,000
C. $40,000
D. $46,000

<!-- FORMAT: direct -->

### Answer key
**Q13: A** — Correct: the owner is a disqualified person and the sale is a prohibited transaction, so the first-tier tax is 0.15 x 40,000 = 6,000 for the one year in the taxable period [VERIFY: usc26_4975 ((a), (c)(1)(A))]. Why not the others: B charges the 15 percent tax for two years when the taxable period is one year; C applies the 100 percent second-tier tax, which applies only when the sale is not corrected; D adds both tiers, 6,000 + 40,000 = 46,000, although correction avoided the second tier.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-prohibited-transactions -->

**Q14.** All of the following are prohibited transactions between a qualified plan and the employer's 55 percent owner **EXCEPT**:

A. the owner's own salary deferrals into the plan
B. the plan's loan of $50,000 to the owner's company for equipment
C. the plan's purchase of an office building from the owner
D. the owner's use of a plan-owned condo for a vacation

<!-- FORMAT: except -->

### Answer key
**Q14: A** — Correct: a sale, a loan, furnishing goods or services and using plan assets for a disqualified person are prohibited [VERIFY: usc26_4975 ((c)(1))], while an owner-employee's deferrals into the plan are ordinary plan contributions. Why not the others: B is a prohibited extension of credit between a plan and a disqualified person; C is a prohibited sale between the plan and a disqualified person; D is a prohibited use of plan assets for a disqualified person's benefit.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-prohibited-transactions -->

**Q15.** For 2026, before any reduction, the largest annual benefit a defined benefit plan may provide is

A. $72,000
B. $160,000
C. $290,000
D. $360,000

<!-- FORMAT: incomplete -->

### Answer key
**Q15: C** — Correct: the 2026 dollar limit on the annual benefit under section 415(b)(1)(A) is $290,000 [VERIFY: notice_2025_67 (415(b)(1)(A) limit)]. Why not the others: A is the annual additions limit for defined contribution plans; B is the 2026 pay threshold for highly compensated employees; D is the 2026 limit on compensation taken into account.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-plan-limits -->

**Q16.** A calendar-year corporation's profit-sharing plan covers employees paid a total of $600,000 in 2026. The corporation contributes $170,000 for 2026. How much may it deduct for 2026?

A. $72,000
B. $120,000
C. $150,000
D. $170,000

<!-- FORMAT: direct -->

### Answer key
**Q16: C** — Correct: the deduction is limited to 25 percent of covered pay, 0.25 x 600,000 = 150,000, and the other 170,000 - 150,000 = 20,000 carries over [VERIFY: usc26_404 ((a)(3)(A))]. Why not the others: A applies one participant's annual additions limit to the whole plan; B uses 20 percent, 0.2 x 600,000 = 120,000, the self-employed owner's reduced rate; D deducts the full contribution and ignores the 25 percent limit.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-plan-types -->

**Q17.** Under a nonqualified deferred compensation plan, the employer deducts the deferred pay in

A. the year the deferral agreement is signed, at the promised amount
B. its tax year in which the employee includes the pay in income
C. the year the services are performed, if it accrues the liability
D. equal parts over the vesting period

<!-- FORMAT: incomplete -->

### Answer key
**Q17: B** — Correct: for a nonqualified plan, the employer's deduction waits for the employer tax year in which the amount is includible in the employee's gross income [VERIFY: usc26_404 ((a)(5))]. Why not the others: A deducts a bare promise before the employee is taxed; C applies the accrual rule that the deferred compensation rules override; D spreads the deduction on a schedule the Code does not provide.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-plan-types -->

**Q18.** A profit-sharing plan allocates 10 percent of each participant's pay. A vice president was paid $450,000 in 2026. What is the largest allocation the plan may make for him?

A. $24,500
B. $36,000
C. $45,000
D. $72,000

<!-- FORMAT: direct -->

### Answer key
**Q18: B** — Correct: only 360,000 of pay may be taken into account, so 0.1 x 360,000 = 36,000, which is under the 72,000 annual additions limit [VERIFY: notice_2025_67 (401(a)(17) limit)]. Why not the others: A applies the elective deferral limit to an employer allocation; C applies 10 percent to his full pay, 0.1 x 450,000 = 45,000, ignoring the compensation limit; D allocates the annual additions limit instead of the plan's 10 percent formula.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-plan-types -->

**Q19.** Which of these employees of a corporation is a highly compensated employee for 2026?

A. Paid $140,000 in 2025, owns no stock
B. Paid $95,000 in 2025, owns 4 percent
C. Paid $52,000 in 2025, owns 6 percent
D. Expects $170,000 in 2026, hired in 2026

<!-- FORMAT: direct -->

### Answer key
**Q19: C** — Correct: an employee who owned more than 5 percent of the employer at any time during the year or the preceding year is highly compensated whatever the pay [VERIFY: usc26_414 ((q)(1)(A))]. Why not the others: A falls below the $160,000 pay threshold and owns nothing; B owns no more than 5 percent and is paid less than the threshold; D tests pay in the preceding year, when this hire had no pay from the employer.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-nondiscrimination -->

**Q20.** A calendar-year sole proprietor who extends her 2026 return to October 15, 2027 can still make a deductible 2026 SEP contribution

A. only through the last day of her tax year
B. only through the original due date, despite the extension
C. as late as the extended due date of her return
D. at any time before she files the following year's return

<!-- FORMAT: incomplete -->

### Answer key
**Q20: C** — Correct: SEP contributions made by the due date of the return, including extensions, are treated as made for that year [VERIFY: usc26_404 ((h)(1)(B))]. Why not the others: A applies a year-end cutoff that the SEP rule does not use; B ignores the extension, which the rule counts; D stretches the deadline past the extended due date.

<!-- TAG: d3 | OUTLINE: 3.4 | TEACH: ch13-sep-simple -->

## Farm income on Schedule F (3.5) {#ch13-farm-income}

A farmer who operates a farm business reports its income and expenses on Schedule F (Form 1040). Pub 225 lists the income items the exam names most often (rules only; check the current edition for 2026 numbers):

- **Sales of produce and livestock raised or bought for sale.** Livestock held for draft, breeding, dairy or sporting purposes is different: when held long enough, its sale is a section 1231 gain or loss reported on Form 4797. Cattle and horses must be held 24 months or more, other livestock 12 months or more, and poultry never qualifies [VERIFY: usc26_1231 ((b)(3))].
- **Crop insurance proceeds and disaster payments** (deferral election below).
- **Agricultural program payments** from the government, generally reported on Form 1099-G.
- **Commodity Credit Corporation (CCC) loans.** A farmer may elect to report a CCC loan as income in the year received; Pub 225 explains how the election works.
- **Patronage dividends** from a farm cooperative, reported on Form 1099-PATR, are farm income when they relate to business purchases or sales. A patronage dividend on purchases of personal or family items, such as household goods, is not income; it reduces the cost of those items.
- **Cost-sharing conservation payments** under listed federal and state programs may be partly excluded from income [VERIFY: usc26_126 ((a))].

**Income averaging (Schedule J).** An individual in a farming or fishing business may elect to spread elected farm income back over the 3 prior tax years. The tax for the year is figured on taxable income minus elected farm income, plus the extra tax that would result from adding one-third of the elected farm income to each of the 3 prior years [VERIFY: usc26_1301 ((a))]. Elected farm income can include gain on property, other than land, regularly used in the farming business for a substantial period [VERIFY: usc26_1301 ((b)(1)(B))]. Estates and trusts cannot elect [VERIFY: usc26_1301 ((b)(2))]. **Worked example:** a grower elects $45,000 of farm income: 45,000 / 3 = 15,000 is added to each base year's taxable income to measure the extra tax.

## Disaster, drought and weather rules for farmers (3.5) {#ch13-farm-disaster}

**Crop insurance and disaster payments.** A cash-method farmer who receives insurance proceeds for crops destroyed or damaged, or federal disaster payments for crops lost or not planted, may elect to report them in the following tax year, if the farmer shows that under normal practice income from those crops would have been reported in the following year [VERIFY: usc26_451 ((f))].

**Weather-related sales of livestock.** When drought, flood or other weather conditions force a cash-method farmer whose principal business is farming to sell more livestock than usual, and the area is designated for federal assistance, the farmer may elect to report the income from the excess animals in the following year [VERIFY: usc26_451 ((g))]. Pub 225's steps: divide the year's total income from sales in that class of livestock by the number of animals sold, then multiply by the number of excess animals. **Worked example:** a sheep rancher normally sells 150 lambs, but drought forces the sale of 200 for $50,000. The price per head is 50,000 / 200 = 250. The excess is 200 - 150 = 50 head, and 50 x 250 = 12,500 can be postponed to the next year.

**Involuntary conversion of livestock.** Livestock (other than poultry) held for draft, breeding or dairy purposes and sold because of drought, flood or other weather conditions, beyond the number normally sold, is treated as involuntarily converted [VERIFY: usc26_1033 ((e)(1))]. The farmer can defer the gain by buying replacement livestock. The usual replacement period is 2 years after the year the gain is realized, and it becomes 4 years when the weather conditions lead to a federal assistance designation for the area [VERIFY: usc26_1033 ((e)(2))]. If buying similar livestock is not feasible because of the weather or environmental contamination, other farm property may be used [VERIFY: usc26_1033 ((f))]. Livestock destroyed or sold because of disease is also an involuntary conversion [VERIFY: usc26_1033 ((d))].

## Farm depreciation (3.5) {#ch13-farm-depreciation}

Farm property is depreciated under MACRS, with a few farm-specific rules:

- **New farm machinery and equipment** whose original use begins with the farmer after 2017 is 5-year property, but grain bins, cotton ginning assets, fences and other land improvements are left out of that rule [VERIFY: usc26_168 ((e)(3)(B)(vii))]. Pub 225's class table puts used farm machinery, grain bins and fences in the 7-year class and general-purpose farm buildings in the 20-year class [VERIFY: p225 (Table 7-1)].
- **Electing farming businesses.** A farm that elects out of the business interest limit must use the alternative depreciation system (ADS) for its property with a recovery period of 10 years or more, such as farm buildings [VERIFY: usc26_168 ((g)(1)(G))]. ADS uses straight-line rates over longer periods, so the election trades a larger interest deduction for slower depreciation.
- **Bonus depreciation and section 179** apply to farm property on the same terms as other business property (Chapter 8).

## Farm rental and Form 4835 (3.5) {#ch13-farm-rental}

A landowner who rents farmland can report the rent in three different places, and the choice follows the owner's role:

- **Cash rent** for farmland, with no participation in the farming, is ordinary rental income reported on Schedule E.
- **Crop-share rent** (a share of the crop or livestock in place of cash) received by a landowner who does not materially participate in running the farm is reported on Form 4835. Pub 225 notes the crop share is income when the landowner converts it to money or its equivalent.
- **A landowner who materially participates** in producing or managing the crop reports the income on Schedule F.

The line matters for self-employment tax. Rentals from real estate are excluded from net earnings from self-employment unless they are received under an arrangement that requires the owner's material participation in farm production and the owner does participate materially [VERIFY: usc26_1402 ((a)(1))]. So Form 4835 income carries no SE tax, and a materially participating landlord's Schedule F income does.

## Schedule SE and estimated tax for farmers (3.5) {#ch13-farm-tax}

**Self-employment tax.** Net farm profit is net earnings from self-employment. The SE tax rate is 12.4 percent for social security plus 2.9 percent for Medicare, 15.3 percent in all [VERIFY: usc26_1401 ((a)-(b))]. Before applying it, net earnings are reduced by 7.65 percent, half of the combined rate, so the farmer multiplies by 1 - 0.0765 = 0.9235 [VERIFY: usc26_1402 ((a)(12))]. Only the first $184,500 of 2026 net earnings bears the social security part, because that is the 2026 wage base [VERIFY: p15 (Social security and Medicare taxes for 2026)]. **Worked example:** a farmer with $40,000 of net farm profit has 0.9235 x 40,000 = 36,940 of net earnings, and SE tax of 0.153 x 36,940 = 5,651.82, or $5,651.82.

**Who is a farmer for estimated tax.** An individual qualifies if gross income from farming is at least 66⅔ percent of total gross income for the current year or for the prior year as shown on that year's return [VERIFY: usc26_6654 ((i)(2))]. Gross income, not net profit, is compared.

**The farmer's estimated tax rules** [VERIFY: usc26_6654 ((i)(1))]:

1. A single installment is required, and it is payable by **January 15** after the tax year closes (January 15, 2027 for tax year 2026).
2. The required amount is the lesser of 66⅔ percent of the current year's tax or 100 percent of the prior year's tax; the 110 percent rule for higher-income individuals does not apply.
3. A farmer who files the return and pays all the tax by **March 1** of the following year owes no estimated tax penalty, even with no installment.

**Worked example.** A farmer's 2026 tax is $27,000 and his 2025 tax was $21,000. Two-thirds of the 2026 tax is 27,000 / 3 = 9,000, then 9,000 x 2 = 18,000, which is less than $21,000, so the single installment due January 15, 2027 is $18,000.

### Practice set: farmers (Q21-Q34)

**Q21.** A rancher's 2026 gross income is $90,000, of which $63,000 is gross income from farming, and the rancher makes no special filing choice. When is the rancher's only required estimated tax installment for 2026 due?

A. January 15, 2027
B. April 15, 2026
C. September 15, 2026
D. June 15, 2026

<!-- FORMAT: direct -->

### Answer key
**Q21: A** — Correct: farming income is 70 percent of gross income, at least 66⅔ percent, so the rancher is a farmer for estimated tax, with a single required installment payable by January 15 of the next year [VERIFY: usc26_6654 ((i)(1)-(2))]. Why not the others: B applies the first of four regular installments to someone who qualifies for the farmer rule; C applies a regular third-quarter installment date; D applies the second of the regular installment dates.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-tax -->

**Q22.** A qualifying farmer's 2026 tax is $24,000. His 2025 tax was $19,500, and his 2025 adjusted gross income was $210,000. What is his required estimated tax installment for 2026?

A. $16,000
B. $19,500
C. $21,450
D. $21,600

<!-- FORMAT: direct -->

### Answer key
**Q22: A** — Correct: the required amount is the lesser of 66⅔ percent of the current tax or 100 percent of the prior year's tax, with no 110 percent rule for farmers: 24,000 / 3 = 8,000, then 8,000 x 2 = 16,000, which is less than 19,500 [VERIFY: usc26_6654 ((i)(1)(C))]. Why not the others: B uses the prior-year tax although two-thirds of the current tax is lower; C applies the 110 percent rule for higher-income individuals, 1.1 x 19,500 = 21,450, which farmers do not use; D applies the 90 percent rule for other individuals, 0.9 x 24,000 = 21,600.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-tax -->

**Q23.** A qualifying farmer made no estimated tax payment for 2026. The farmer can still avoid an estimated tax penalty by

A. paying, by April 15, 2027, 90 percent of the tax
B. requesting an extension to October 15, 2027
C. paying the tax with the return by April 15, 2027
D. filing and paying in full by March 1, 2027

<!-- FORMAT: incomplete -->

### Answer key
**Q23: D** — Correct: a farmer who files and pays the whole tax by March 1 of the following year is treated as having made the single required installment on time [VERIFY: usc26_6654 ((i)(1)(D))]. Why not the others: A applies a general rule to a farmer, whose relief date is March 1; B extends the filing date but not the estimated tax deadline; C misses the March 1 date that the farmer rule requires.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-tax -->

**Q24.** A grain farmer elects income averaging on Schedule J for 2026 and designates $36,000 as elected farm income. How much is added to each base year's taxable income to figure the tax on that income?

A. $9,000
B. $12,000
C. $18,000
D. $36,000

<!-- FORMAT: direct -->

### Answer key
**Q24: B** — Correct: one-third of elected farm income is added to each of the 3 prior years: 36,000 / 3 = 12,000 [VERIFY: usc26_1301 ((a)(2))]. Why not the others: A spreads the income over 4 years, 36,000 / 4 = 9,000; C spreads the income over only 2 years, 36,000 / 2 = 18,000; D adds the whole amount to every base year.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-income -->

**Q25.** An individual farmer may include all of the following in elected farm income on Schedule J **EXCEPT**:

A. net profit from selling the year's corn crop
B. gain on selling a tractor used for many years
C. profit from selling feeder cattle raised for sale
D. gain on selling the farmland itself

<!-- FORMAT: except -->

### Answer key
**Q25: D** — Correct: elected farm income is taxable income from the farming business, including gain on property other than land regularly used in the business for a substantial period [VERIFY: usc26_1301 ((b)(1))]. Why not the others: A is income attributable to the farming business; B is gain on property, other than land, regularly used in farming; C is income attributable to the farming business.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-income -->

**Q26.** A cash-method farmer who usually sells each year's soybeans in the following January receives crop insurance proceeds in October 2026 after hail destroys the crop. The farmer

A. may elect to report the proceeds in 2027
B. must report the proceeds in 2026, the year received
C. may spread the proceeds over 2026 through 2028
D. excludes the proceeds as a disaster payment

<!-- FORMAT: incomplete -->

### Answer key
**Q26: A** — Correct: a cash-method farmer may elect to include crop insurance proceeds in the year after the damage if income from the crop would normally have been reported in that later year [VERIFY: usc26_451 ((f))]. Why not the others: B overlooks the deferral election for crop insurance; C invents a three-year spread the deferral rule does not allow; D treats taxable crop insurance proceeds as tax-free.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-disaster -->

**Q27.** Because of a drought in a federally designated area, a cash-method rancher whose principal business is farming sells 260 feeder calves in 2026 instead of the usual 200, for total proceeds of $156,000. How much income may the rancher elect to postpone to 2027?

A. $36,000
B. $46,800
C. $120,000
D. $156,000

<!-- FORMAT: direct -->

### Answer key
**Q27: A** — Correct: the price per head is 156,000 / 260 = 600, the excess is 260 - 200 = 60 head, and 60 x 600 = 36,000 [VERIFY: usc26_451 ((g))] [VERIFY: p225 (Weather-related sales of livestock)]. Why not the others: B divides by the usual number sold, 156,000 / 200 = 780, then 60 x 780 = 46,800; C postpones the income from the 200 head that would have been sold anyway; D postpones all of the year's livestock income instead of the excess only.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-disaster -->

**Q28.** A dairy farmer sells part of the breeding herd because of drought in an area designated for federal assistance and treats the sale as an involuntary conversion. The period for buying replacement livestock is

A. 1 year
B. 2 years
C. 3 years
D. 4 years

<!-- FORMAT: incomplete -->

### Answer key
**Q28: D** — Correct: for livestock sold because of weather conditions that lead to a federal assistance designation, the replacement period of 2 years is extended to 4 years [VERIFY: usc26_1033 ((e)(2))]. Why not the others: A confuses the replacement period with the one-year income deferral for weather-related sales; B uses the ordinary replacement period without the drought extension; C uses the period for condemned business or investment real property.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-disaster -->

**Q29.** Which of the following 2026 sales of livestock held for breeding qualifies for section 1231 treatment?

A. Dairy cows held 20 months
B. Laying hens held 18 months
C. Breeding horses held 22 months
D. Breeding hogs held 14 months

<!-- FORMAT: direct -->

### Answer key
**Q29: D** — Correct: livestock held for breeding qualifies when cattle and horses are held 24 months or more and other livestock 12 months or more, and poultry never qualifies [VERIFY: usc26_1231 ((b)(3))]. Why not the others: A falls short of the 24 months required for cattle; B is poultry, which section 1231 leaves out; C falls short of the 24 months required for horses.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-income -->

**Q30.** A new combine whose original use begins with the farmer in 2026 is depreciated under MACRS as

A. 3-year property
B. 5-year property
C. 7-year property
D. 10-year property

<!-- FORMAT: incomplete -->

### Answer key
**Q30: B** — Correct: new farm machinery or equipment whose original use begins with the taxpayer after 2017 is 5-year property [VERIFY: usc26_168 ((e)(3)(B)(vii))]. Why not the others: A uses a shorter class than the Code gives farm machinery; C uses the class for used farm machinery, grain bins and fences; D uses the alternative depreciation period instead of the regular class.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-depreciation -->

**Q31.** A farming business elected out of the business interest limit. In 2026 it places these assets in service. Which one must it depreciate under the alternative depreciation system because of that election?

A. A new tractor
B. A computer for the farm office
C. A general-purpose machine shed
D. A new fence around a pasture

<!-- FORMAT: direct -->

### Answer key
**Q31: C** — Correct: an electing farming business must use ADS for property with a recovery period of 10 years or more [VERIFY: usc26_168 ((g)(1)(G))], and a general-purpose farm building is 20-year property [VERIFY: p225 (Table 7-1)]. Why not the others: A is 5-year property, under the 10-year line; B is 5-year property, under the 10-year line; D is 7-year property, under the 10-year line.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-depreciation -->

**Q32.** A retired landowner rents farmland to a tenant for one-third of the crop and takes no part in running the farm. The landowner reports the crop-share rent on

A. Form 4835, with no self-employment tax
B. Schedule F, subject to self-employment tax
C. Schedule C, as income from a trade or business
D. Form 4797, as a sale of business property

<!-- FORMAT: incomplete -->

### Answer key
**Q32: A** — Correct: crop-share rent received by a landowner who does not materially participate goes on Form 4835 [VERIFY: p225 (Rents (Including Crop Shares))], and real estate rentals without material participation are not self-employment income [VERIFY: usc26_1402 ((a)(1))]. Why not the others: B treats the landowner as materially participating; C puts farm rent on the form for nonfarm sole proprietorships; D treats rent as proceeds from selling property.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-rental -->

**Q33.** A farmer has $60,000 of net farm profit for 2026 and no other earnings. What is his self-employment tax?

A. $4,238.87
B. $6,870.84
C. $8,477.73
D. $9,180.00

<!-- FORMAT: direct -->

### Answer key
**Q33: C** — Correct: net earnings are reduced by 7.65 percent, so 0.9235 x 60,000 = 55,410, and the 15.3 percent rate gives 0.153 x 55,410 = 8,477.73 [VERIFY: usc26_1402 ((a)(12))] [VERIFY: usc26_1401 ((a)-(b))]. Why not the others: A shows only the half of the tax that is deductible, 8,477.73 / 2 = 4,238.865, which rounds to 4,238.87; B drops the Medicare part and uses 0.124 x 55,410 = 6,870.84; D skips the 0.9235 reduction, 0.153 x 60,000 = 9,180.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-tax -->

**Q34.** A farmer received the following in 2026. All of them are farm income **EXCEPT**:

A. a co-op refund on household appliance purchases
B. a cash patronage dividend on feed and seed purchases
C. crop insurance proceeds reported in the year received
D. an agricultural program payment reported on Form 1099-G

<!-- FORMAT: except -->

### Answer key
**Q34: A** — Correct: patronage dividends are farm income when they relate to farm purchases or sales, but a dividend on purchases of personal or family items reduces their cost instead [VERIFY: p225 (Patronage Dividends)]. Why not the others: B relates to deductible farm purchases, so it is farm income; C is farm income when no deferral election is made; D is farm income from a government program.

<!-- TAG: d3 | OUTLINE: 3.5 | TEACH: ch13-farm-income -->

## Rental income and expenses (3.6) {#ch13-rental-income}

**What counts as rental income.** Pub 527 lists the items (rules only):

- **Advance rent** is income in the year received, whatever period it covers and whatever accounting method the landlord uses. Last month's rent collected at signing is advance rent.
- **Security deposits** are not income when received if the landlord must return them at the end of the lease. A deposit the landlord keeps because the tenant broke the lease or damaged the unit becomes income in the year it is kept. A "deposit" that will be applied as the final month's rent is advance rent from the start.
- **A payment to cancel a lease** is rental income in the year received.
- **Expenses the tenant pays for the landlord**, such as the landlord's property tax or a repair bill, are rental income, and the landlord may deduct them as rental expenses.
- **Property or services received instead of rent** are income at fair market value. If a tenant who is a painter paints a unit in place of a month's rent, the landlord includes the fair rental value and may deduct the same amount as a repair expense.

**Repairs or improvements.** A repair keeps property in ordinary working condition (fixing a leak, replacing a broken window pane, repainting) and is deducted in the year paid. An improvement adds value, adapts the property to a new use or restores it (a new roof, a room addition, replacing the whole heating system) and is capitalized and depreciated over the property's recovery period.

**Property not rented for profit.** When a client rents property with no profit motive, such as a cabin rented to a friend at a token rent, the rental income is still reported in full [VERIFY: usc26_183 ((b))]. The rental expenses fall under the not-for-profit (hobby) rules of Chapter 2: for an individual in 2026 they are miscellaneous itemized deductions, which are not deductible even by a taxpayer who itemizes [VERIFY: pl119_21 (§70110)]. Only an expense that is deductible anyway, such as qualified mortgage interest or real estate taxes on Schedule A, survives. There is never a rental loss.

## Residential versus commercial rental property (3.6) {#ch13-rental-property-types}

The label decides the recovery period. A building is **residential rental property** for a year if 80 percent or more of its gross rental income is rent from dwelling units [VERIFY: usc26_168 ((e)(2)(A))]. Residential rental property is recovered over 27.5 years and nonresidential real property over 39 years, both straight-line [VERIFY: usc26_168 ((c))] [VERIFY: usc26_168 ((b)(3))]. Under ADS the periods are 30 years and 40 years [VERIFY: usc26_168 ((g)(2)(C))].

**Worked example.** A three-story building rents its upper floors as apartments for $90,000 a year and its ground floor to a bakery for $30,000. Total rent is 90,000 + 30,000 = 120,000, and the dwelling-unit share is 90,000 / 120,000 = 0.75, or 75 percent. That is under 80 percent, so the building is nonresidential real property, recovered over 39 years. Land is never depreciated; only the building's cost is recovered.

## Vacation homes and mixed personal use (3.6) {#ch13-vacation-homes}

**Is it a residence?** A dwelling unit counts as the owner's residence for the year if personal-use days exceed the greater of 14 days or 10 percent of the days it is rented at a fair rental [VERIFY: usc26_280a ((d)(1))]. A day rented at a fair price but used personally does not count as a fair-rental day.

**What counts as a personal-use day.** A day the owner, a family member or a co-owner uses the unit; a day it is used by anyone at less than a fair rental; and a day it is swapped under a reciprocal arrangement. A family member's use is not personal if the family member rents it at a fair rental as a main home. Pub 527 adds that a day the owner spends working substantially full time on repairs and maintenance is not a personal-use day, even if family members are there.

**Rented fewer than 15 days.** If the unit is used as a residence and rented for fewer than 15 days in the year, the rent is left out of income and no rental expenses are deducted [VERIFY: usc26_280a ((g))].

**Dividing expenses.** When the unit has any personal use, rental expenses are limited to the share of expenses that rental days bear to total days of use (rental days plus personal days) [VERIFY: usc26_280a ((e)(1))]. **Worked example:** a lake cottage is rented 90 days at a fair rental and used personally 30 days, with $6,000 of utilities and upkeep. Total use is 90 + 30 = 120 days, the rental share is 90 / 120 = 0.75, and 0.75 x 6,000 = 4,500, or $4,500, is rental expense.

**Deduction cap for a residence.** If the unit is also the owner's residence under the test above, rental deductions other than those allowed anyway (such as mortgage interest and taxes) cannot exceed the gross rental income, and the excess carries forward [VERIFY: usc26_280a ((c)(5))]. A unit that is not a residence can show a rental loss, subject to the passive loss rules below.

## Passive loss limits and the $25,000 allowance (3.6) {#ch13-passive-allowance}

A rental activity is generally passive, so its losses offset only passive income [VERIFY: usc26_469 ((c)(2))]. Pub 925 explains that some activities are not treated as rentals at all, such as property where the average customer stay is 7 days or less; those are tested like other businesses.

**The $25,000 allowance.** An individual who **actively participates** in a rental real estate activity may deduct up to $25,000 a year of losses from it against nonpassive income [VERIFY: usc26_469 ((i)(1)-(2))]. Active participation is a lower bar than material participation: approving tenants, setting rents and approving repairs is enough, even through a manager. It fails if the client and spouse own less than 10 percent of the activity, and a limited partner's interest does not qualify [VERIFY: usc26_469 ((i)(6))].

**Phase-out.** The allowance shrinks by 50 percent of the amount by which modified adjusted gross income exceeds $100,000, so it is gone at $150,000 [VERIFY: usc26_469 ((i)(3))]. The Code sets these three figures itself, and they do not change with inflation. A married client filing separately who lived apart from the spouse all year uses $12,500 with a $50,000 starting point; one who lived with the spouse at any time during the year gets no allowance [VERIFY: usc26_469 ((i)(5))]. **Worked example:** a single landlord with modified AGI of $130,000 has a rental loss of $14,000. The reduction is 130,000 - 100,000 = 30,000, then 0.5 x 30,000 = 15,000, so the allowance is 25,000 - 15,000 = 10,000. She deducts $10,000 and carries the other 14,000 - 10,000 = 4,000 forward as a suspended loss.

**Estates.** For an estate's tax years ending less than 2 years after death, the allowance continues for rental activities in which the decedent actively participated [VERIFY: usc26_469 ((i)(4))].

**Release of suspended losses.** When the client disposes of the entire interest in the activity in a fully taxable transaction with an unrelated party, all of its suspended losses become deductible that year [VERIFY: usc26_469 ((g)(1))].

Figure F6 follows a rental loss through these tests in order, including the real estate professional test explained next.

![Figure F6. The path of a rental real estate loss: the personal-use test, the real estate professional test, active participation and the $25,000 allowance, and the passive loss result.](../figures/src/f06-rental-passive-loss.svg "Figure F6"){width=6.5in}

*Figure: original illustration by the author.*

## Real estate professionals (3.6) {#ch13-real-estate-professional}

A real estate professional can take rental real estate out of the automatic passive rule. A client qualifies for the year only if both tests are met [VERIFY: usc26_469 ((c)(7)(B))]:

1. **More than half** of the personal services the client performs in all trades or businesses during the year are in real property trades or businesses in which the client materially participates; and
2. The client performs **more than 750 hours** of services in those real property trades or businesses.

Real property trades or businesses include development, construction, acquisition, rental, management, leasing and brokerage [VERIFY: usc26_469 ((c)(7)(C))]. Hours as an employee count only if the client owns more than 5 percent of the employer.

**Joint returns.** One spouse must meet both tests alone; spouses cannot add their hours together to qualify [VERIFY: usc26_469 ((c)(7)(B))]. (A spouse's work does count when testing material participation in a particular rental.)

**After qualifying.** Qualifying is only the first step. The client must also materially participate in each rental activity, or elect to treat all rental real estate interests as one activity, before the losses become nonpassive [VERIFY: usc26_469 ((c)(7)(A))]. **Worked example:** a client works 1,000 hours as a salaried nurse and 900 hours managing her own apartment buildings. Her total is 1,000 + 900 = 1,900 hours, and her real estate share is 900 / 1,900 = 0.4737, below one-half, so she is not a real estate professional even though she passes the 750-hour test.

### Practice set: rental property (Q35-Q54)

**Q35.** Each client below materially participates in the real estate businesses described. Which client qualifies as a real estate professional for 2026?

A. A teacher with 1,000 teaching hours and 800 rental hours
B. A landlord with 700 rental hours and no other work
C. A spouse with 500 hours whose partner adds 400 more
D. A broker with 900 real estate hours and 700 hours at a side job

<!-- FORMAT: direct -->

### Answer key
**Q35: D** — Correct: the client must spend more than half of all working hours, and more than 750 hours, in real property businesses in which the client materially participates [VERIFY: usc26_469 ((c)(7)(B))]. The broker's 900 hours are more than half of 1,600 and more than 750. Why not the others: A fails the more-than-half test because teaching hours are larger; B fails the more-than-750-hours test; C combines spouses' hours, which the test does not allow.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-real-estate-professional -->

**Q36.** On a joint return, the real estate professional tests are met only if

A. the spouses' combined hours meet both tests
B. one spouse alone meets both of the tests
C. each spouse meets both of the tests
D. one spouse meets the 750-hour test and the other the half test

<!-- FORMAT: incomplete -->

### Answer key
**Q36: B** — Correct: for a joint return, either spouse must separately satisfy the more-than-half and more-than-750-hours tests [VERIFY: usc26_469 ((c)(7)(B))]. Why not the others: A adds the spouses' hours together, which the rule forbids; C requires both spouses to qualify when one is enough; D splits the two tests between spouses.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-real-estate-professional -->

**Q37.** A single client actively participates in a rental house that produces an $18,000 loss in 2026. Her modified adjusted gross income is $120,000, and she has no passive income. How much of the loss may she deduct?

A. $5,000
B. $15,000
C. $18,000
D. $25,000

<!-- FORMAT: direct -->

### Answer key
**Q37: B** — Correct: the reduction is 120,000 - 100,000 = 20,000, then 0.5 x 20,000 = 10,000, so the allowance is 25,000 - 10,000 = 15,000 [VERIFY: usc26_469 ((i)(2)-(3))]. Why not the others: A subtracts the full excess, 25,000 - 20,000 = 5,000, instead of 50 percent of it; C allows the whole loss without the phase-out; D allows the full allowance, which exceeds both the reduced limit and the loss.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-passive-allowance -->

**Q38.** A married couple filing jointly actively participates in a rental duplex that produces a $9,000 loss in 2026. Their modified adjusted gross income is $140,000, and they have no passive income. How much of the loss is suspended and carried forward?

A. $4,000
B. $4,500
C. $5,000
D. $9,000

<!-- FORMAT: direct -->

### Answer key
**Q38: A** — Correct: the reduction is 140,000 - 100,000 = 40,000, then 0.5 x 40,000 = 20,000, so the allowance is 25,000 - 20,000 = 5,000, and 9,000 - 5,000 = 4,000 is suspended [VERIFY: usc26_469 ((i)(3))]. Why not the others: B applies the 50 percent phase-out rate to the loss itself, 0.5 x 9,000 = 4,500; C reports the allowed amount instead of the suspended amount; D suspends the whole loss as if any income above $100,000 ended the allowance.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-passive-allowance -->

**Q39.** A married client files separately for 2026 and lived apart from his spouse all year. He actively participates in a rental condo, and his modified adjusted gross income is $64,000. What is his maximum special allowance for rental losses?

A. $5,500
B. $12,500
C. $18,000
D. $25,000

<!-- FORMAT: direct -->

### Answer key
**Q39: A** — Correct: a separate filer who lived apart all year uses $12,500 with a $50,000 starting point: 64,000 - 50,000 = 14,000, then 0.5 x 14,000 = 7,000, and 12,500 - 7,000 = 5,500 remains as his allowance [VERIFY: usc26_469 ((i)(5))]. Why not the others: B uses the separate-filer amount but skips its phase-out starting at $50,000; C starts from the $25,000 amount, 25,000 - 7,000 = 18,000, instead of $12,500; D applies the unmarried amount and threshold to a separate filer.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-passive-allowance -->

**Q40.** All of the following clients may use the special $25,000 allowance for 2026 rental losses, subject to the income phase-out, **EXCEPT**:

A. a single owner who approves tenants through a manager
B. a separate filer who lived with the spouse until June
C. a married couple filing jointly who own the building together
D. an unmarried investor who owns 15 percent and sets the rents

<!-- FORMAT: except -->

### Answer key
**Q40: B** — Correct: a married client filing separately who lived with the spouse at any time during the year gets no allowance [VERIFY: usc26_469 ((i)(5)(B))], while active participation with at least a 10 percent interest qualifies [VERIFY: usc26_469 ((i)(6))]. Why not the others: A actively participates by making management decisions through an agent; C owns well over 10 percent and actively participates; D owns at least 10 percent and actively participates.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-passive-allowance -->

**Q41.** A client who holds an interest in a rental real estate partnership solely as a limited partner

A. actively participates if the interest is at least 10 percent
B. qualifies for the allowance if the partnership hires a manager
C. materially participates by contributing capital
D. is generally not treated as actively participating

<!-- FORMAT: incomplete -->

### Answer key
**Q41: D** — Correct: except as regulations provide, an interest as a limited partner is not treated as one in which the taxpayer actively participates [VERIFY: usc26_469 ((i)(6)(C))]. Why not the others: A applies the ownership test, which does not cure a limited partner's status; B treats a hired manager as the limited partner's own participation; C confuses investing money with participation in management.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-passive-allowance -->

**Q42.** A building's 2026 gross rents are 70 percent from apartments and 30 percent from street-level shops. Over what recovery period is the building depreciated under the general depreciation system?

A. 15 years
B. 27.5 years
C. 39 years
D. 40 years

<!-- FORMAT: direct -->

### Answer key
**Q42: C** — Correct: a building is residential rental property only if 80 percent or more of gross rents come from dwelling units [VERIFY: usc26_168 ((e)(2)(A))], and 70 percent is less, so it is nonresidential real property recovered over 39 years [VERIFY: usc26_168 ((c))]. Why not the others: A uses a period for land improvements and certain building improvements; B treats the building as residential although dwelling rents are under 80 percent; D uses the alternative depreciation system period instead of the general one.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-rental-property-types -->

**Q43.** A building's 2026 rents are $82,000 from apartments and $18,000 from a ground-floor office. How is the building classified for depreciation?

A. Nonresidential real property
B. Residential rental property
C. Mixed-use property split between two classes
D. Qualified improvement property

<!-- FORMAT: direct -->

### Answer key
**Q43: B** — Correct: dwelling-unit rents are 82,000 / 100,000 = 0.82 of the total, at least 80 percent, so the building is residential rental property [VERIFY: usc26_168 ((e)(2)(A))]. Why not the others: A applies the commercial label although dwelling rents reach 80 percent; C divides one building between classes when the Code applies a single test to the whole; D uses a class for interior improvements to nonresidential buildings.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-rental-property-types -->

**Q44.** A client rents her beach condo at a fair rental for 180 days in 2026 and uses it personally for 20 days. How is the condo treated?

A. As a residence whose rental deductions cannot exceed rental income
B. As a rental property that can show a passive loss
C. As a personal residence with no rental income to report
D. As a rental property because rental days exceed personal days

<!-- FORMAT: direct -->

### Answer key
**Q44: A** — Correct: personal use of 20 days exceeds the greater of 14 days or 0.1 x 180 = 18 days, so the condo is a residence [VERIFY: usc26_280a ((d)(1))], and its rental deductions are limited to the rental income [VERIFY: usc26_280a ((c)(5))]. Why not the others: B compares personal use with 14 days alone and misses the 10 percent alternative; C applies the fewer-than-15-days rule to a unit rented for 180 days; D uses a majority test that the residence rule does not use.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-vacation-homes -->

**Q45.** A client uses a mountain cabin as a residence and rents it for 12 days during a 2026 festival for $3,600. The client

A. reports the rent and deducts a share of expenses
B. leaves out the rent and deducts no rental expenses
C. reports the rent with no deductions
D. deducts expenses up to the rent but reports none of it

<!-- FORMAT: incomplete -->

### Answer key
**Q45: B** — Correct: when a residence is rented for fewer than 15 days in the year, the rent is not included in income and no rental deductions are allowed [VERIFY: usc26_280a ((g))]. Why not the others: A applies the allocation rules to a rental under 15 days; C taxes income that the short-rental rule leaves out; D allows deductions the short-rental rule denies.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-vacation-homes -->

**Q46.** A client rents a lake house at a fair rental for 120 days in 2026 and uses it personally for 30 days. It is vacant the rest of the year. Utilities, insurance and repairs total $10,000. How much of that is a rental expense?

A. $2,000
B. $3,288
C. $8,000
D. $10,000

<!-- FORMAT: direct -->

### Answer key
**Q46: C** — Correct: total days of use are 120 + 30 = 150, the rental share is 120 / 150 = 0.8, and 0.8 x 10,000 = 8,000 [VERIFY: usc26_280a ((e)(1))]. Why not the others: A reports the personal-use share instead of the rental share; B divides by the days in the year instead of days of use: 120 / 365 = 0.3288, then 0.3288 x 10,000 = 3,288; D deducts all of the costs despite the personal use.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-vacation-homes -->

**Q47.** For a client's vacation rental, all of the following count as personal-use days **EXCEPT**:

A. a day the owner spends at the unit on vacation
B. a day the owner's sister rents it at half price
C. a day a friend stays free of charge
D. a day spent working full time on repairs

<!-- FORMAT: except -->

### Answer key
**Q47: D** — Correct: use by the owner or a family member, or by anyone at less than a fair rental, counts as personal use [VERIFY: usc26_280a ((d)(2))], but Pub 527 explains that a day spent working substantially full time on repairs and maintenance does not [VERIFY: p527 (Days used for repairs and maintenance)]. Why not the others: A is personal use by the owner; B is use by a family member at less than a fair rental; C is use by someone paying less than a fair rental.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-vacation-homes -->

**Q48.** In December 2026 a cash-method landlord signs a one-year lease starting January 1, 2027 and collects the first month's rent of $1,500, the last month's rent of $1,500 and a refundable $2,400 security deposit. How much is 2026 rental income?

A. $1,500
B. $3,000
C. $3,900
D. $5,400

<!-- FORMAT: direct -->

### Answer key
**Q48: B** — Correct: advance rent is income when received, so 1,500 + 1,500 = 3,000, while a security deposit the landlord must return is not income [VERIFY: p527 (Advance rent; Security deposits)]. Why not the others: A reports only the first month's rent and defers the last month's advance rent; C adds the deposit and leaves out the last month's rent, 1,500 + 2,400 = 3,900; D includes the refundable security deposit.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-rental-income -->

**Q49.** When a landlord keeps a tenant's security deposit at the end of a lease to pay for damage the tenant caused, the deposit

A. becomes rental income in the year it is kept
B. was income in the year the landlord received it
C. is never income because it pays for repairs
D. is a capital gain on the rental property

<!-- FORMAT: incomplete -->

### Answer key
**Q49: A** — Correct: a refundable deposit is not income when received but becomes income in the year the landlord keeps it [VERIFY: p527 (Security deposits)]. Why not the others: B taxes a deposit that was refundable when received; C ignores that the kept deposit is income even though the repair may be deductible; D treats rent-related income as gain on a sale.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-rental-income -->

**Q50.** A tenant pays a landlord $6,000 in 2026 to end a lease early. How does the landlord treat the payment?

A. As a capital gain on giving up the lease
B. As a reduction of the property's basis
C. As income spread over the lease's remaining term
D. As rental income in 2026

<!-- FORMAT: direct -->

### Answer key
**Q50: D** — Correct: an amount a tenant pays to cancel a lease is rental income in the year received [VERIFY: p527 (Canceling a lease)]. Why not the others: A treats a lease cancellation payment as a sale of property; B uses a basis adjustment instead of income; C spreads income that is taxed when received.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-rental-income -->

**Q51.** A landlord lets a tenant who is a painter skip one month's rent of $1,200 in exchange for repainting the unit's interior, work with a fair value of $1,200. How does the landlord report it?

A. Nothing, since no cash changed hands
B. Rental income of $1,200, with the painting capitalized
C. A $1,200 repair expense with no rental income
D. Rental income of $1,200 and a repair expense of $1,200

<!-- FORMAT: direct -->

### Answer key
**Q51: D** — Correct: services received in place of rent are rental income at fair market value, and the painting is a deductible repair [VERIFY: p527 (Property or services)]. Why not the others: A ignores that services received instead of rent are income; B capitalizes routine repainting that keeps the unit in working order; C deducts the work without reporting the rent it replaced.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-rental-income -->

**Q52.** Which of these 2026 costs on a residential rental must be capitalized and depreciated rather than deducted as a repair?

A. Replacing the entire roof
B. Patching a leak in one section of the roof
C. Repainting a unit between tenants
D. Replacing a broken window pane

<!-- FORMAT: direct -->

### Answer key
**Q52: A** — Correct: an expense that adds value, adapts property to a new use or restores it, such as a new roof, is an improvement that is capitalized and recovered over the property's recovery period [VERIFY: p527 (Improvements)]. Why not the others: B is a repair that keeps the roof in working order; C is routine maintenance deducted as a repair; D is a repair that restores ordinary condition.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-rental-income -->

**Q53.** A client rents a spare cottage to a friend for a token rent with no intention of making a profit. How are the rent and expenses handled?

A. The rent is excluded because the friend pays little
B. The rent is reported and the full loss is passive
C. The rent and expenses are both ignored
D. The rent is reported, and the rental expenses are not deductible

<!-- FORMAT: direct -->

### Answer key
**Q53: D** — Correct: rental income from property not rented for profit is still reported, and the rental expenses are miscellaneous itemized deductions under the not-for-profit rules, which are not deductible in 2026 even for an itemizer [VERIFY: pl119_21 (§70110)]. Why not the others: A treats low rent as making the income tax-free; B lets a not-for-profit rental generate a passive loss; C applies the fewer-than-15-days rule to a year-long rental.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-rental-income -->

**Q54.** A client sells her entire interest in a rental house to an unrelated buyer in a fully taxable sale. Her suspended passive losses from the house

A. remain suspended until she has other passive income
B. are added to the basis of her next rental
C. are lost because the activity has ended
D. become fully deductible in the year of sale

<!-- FORMAT: incomplete -->

### Answer key
**Q54: D** — Correct: when a taxpayer disposes of the entire interest in a passive activity in a fully taxable transaction with an unrelated party, its suspended losses are allowed [VERIFY: usc26_469 ((g)(1))]. Why not the others: A ignores the release on a full taxable disposition; B carries losses into a new property, which the rule does not do; C denies losses that the disposition rule frees.

<!-- TAG: d3 | OUTLINE: 3.6 | TEACH: ch13-passive-allowance -->
