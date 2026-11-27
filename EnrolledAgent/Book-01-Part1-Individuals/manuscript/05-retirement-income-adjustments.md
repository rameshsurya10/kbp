# Chapter 5: Retirement Income, Social Security and Adjustments to Income

<!-- drafting-notes: Drafted 2026-11-17 per WRITER-BRIEF.md. Domain d2, 38 items: 2.6 x18 (Q1-Q18), 2.7 x6 (Q19-Q24), 2.11 x14 (Q25-Q38). No figures. Every 2026 figure is read in tools/refcache (Notice 2025-67, IR-2025-111, Rev. Proc. 2025-19, Rev. Proc. 2025-32, IRC via LII). Rules that P.L. 119-21 did not change (RMD age, rollover timing, 6 percent excise tax, alimony transition) are taught from the 2025 Pubs 590-A, 590-B and 17 as rules only; no dollar figure comes from them. Ledger: sme/05-retirement-income-adjustments.md. -->

This chapter covers money coming out of retirement accounts, Social Security benefits, and the adjustments that reduce gross income to adjusted gross income (AGI). These topics carry a lot of arithmetic on the exam: a taxable share of a distribution, a phased-out deduction, a taxable slice of benefits. Every computation here uses tax year 2026 figures. Public Law 119-21 (the 2025 reconciliation act, commonly called the One, Big, Beautiful Bill Act) left most retirement rules alone, so the 2026 changes in this chapter are mainly inflation adjustments. As always, this is what the exam expects for tax year 2026; check the current instructions before applying it to a real return.

## How retirement distributions are taxed: Form 1099-R and IRA basis (2.6) {#ch05-distributions-basis}

A payer reports a distribution from an IRA, a pension, an annuity or an employer plan such as a 401(k) on Form 1099-R. The starting rule is simple: a distribution is taxable except for the part that returns money the owner already paid tax on. That already-taxed money is the owner's **basis**.

In a traditional IRA, basis comes from **nondeductible contributions**: money the client put in but could not, or chose not to, deduct. The client tracks that basis year after year on **Form 8606** [VERIFY: p590b (Are Distributions Taxable; Form 8606)]. Without Form 8606 there is no record of basis, and the IRS can treat every dollar that comes out as taxable.

Once an IRA holds basis, the client cannot pick which dollars come out first. Form 8606 applies a **pro-rata rule**: each distribution is part basis and part taxable, in the same ratio as total basis bears to the total value of all the client's traditional IRAs. "Total value" means the year-end value of all traditional, SEP and SIMPLE IRAs plus the distributions taken during the year [VERIFY: p590b (Figuring the Nontaxable and Taxable Amounts)]. Every traditional IRA the client owns counts, not just the one that paid out.

**Worked example.** Your client has $12,000 of basis from past nondeductible contributions. In 2026 she withdraws $6,000, and her traditional IRAs are worth $54,000 at year end. Total value is 54,000 + 6,000 = 60,000. The nontaxable ratio is 12,000 / 60,000 = 0.2, so 0.2 x 6,000 = 1,200 of the withdrawal is a tax-free return of basis. The taxable amount is 6,000 - 1,200 = 4,800. Her remaining basis carries forward to next year's Form 8606.

Distributions from a pension or annuity work the same way in spirit: any after-tax contributions the employee made are recovered tax-free over the payments, and the rest is taxable. Your client's employer plan or annuity issuer usually figures the taxable amount; check the current instructions for the method that applies. Foreign pensions bring their own questions (treaty rules and which country taxes the payment), so check the treaty and the current instructions before you report one.

## Roth IRAs: contributions, conversions and qualified distributions (2.6) {#ch05-roth}

A Roth IRA turns the traditional IRA around. Contributions are never deductible, but **qualified distributions** come out tax-free, earnings included. A distribution is qualified when two tests are both met [VERIFY: p590b (What Are Qualified Distributions?)]:

1. It comes after a **5-year period** measured from January 1 of the owner's first Roth contribution year.
2. It is made on or after the owner reaches **age 59½**, because the owner is disabled, to a beneficiary or estate after the owner's death, or for a first home (up to a **$10,000** lifetime limit).

**Who can contribute.** For 2026 the Roth contribution limit is the same $7,500 that applies to traditional IRAs, plus a $1,100 catch-up at age 50 or older, and it is one combined limit across both kinds of IRA [VERIFY: notice_2025_67 (219(b)(5)(A); 219(b)(5)(B)(ii))]. The Roth limit then phases out as modified AGI rises: for 2026 the range is **$153,000 to $168,000** for single filers and heads of household, **$242,000 to $252,000** for joint filers, and **$0 to $10,000** for a married person filing separately [VERIFY: notice_2025_67 (408A(c)(3))]. The single range is $15,000 wide and the joint range $10,000 wide, so divide the amount over the bottom of the range by that width.

**Worked example.** Your client, age 40, files jointly with modified AGI of $246,000. The excess over the bottom of the joint range is 246,000 - 242,000 = 4,000. The ratio is 4,000 / 10,000 = 0.4, so the limit drops by 0.4 x 7,500 = 3,000. She can put 7,500 - 3,000 = 4,500 into her Roth IRA for 2026.

**Ordering rules for a nonqualified distribution.** When a Roth distribution is not qualified, it still comes out in a fixed order: regular contributions first (always tax-free, since they were never deducted), then converted amounts, then earnings [VERIFY: p590b (Ordering Rules for Distributions)]. Only the earnings layer is taxable, and the 10 percent additional tax on early distributions (next sections) can apply to it. A client who withdraws less than her total contributions owes nothing.

**Conversions.** Any traditional IRA owner can convert to a Roth IRA by a 60-day rollover, a trustee-to-trustee transfer, or a same-trustee transfer [VERIFY: p590a (Conversions; Conversion methods)]. The taxable part of the converted amount (everything except basis) goes into income for the year of the conversion. The 10 percent additional tax does not apply to the conversion itself, but a converted amount withdrawn within five years can trigger it. A conversion made in 2018 or later can no longer be undone by recharacterization [VERIFY: p590a (No recharacterizations of conversions made in 2018 or later)].

## Rollovers and transfers (2.6) {#ch05-rollovers}

A **rollover** moves retirement money from one plan or IRA to another without tax. There are two ways to do it.

- **Direct rollover (trustee-to-trustee).** The money never passes through the client's hands. Nothing is withheld and nothing is taxed. A trustee-to-trustee transfer between IRAs is not a "rollover" for the once-a-year rule below.
- **Indirect (60-day) rollover.** The client receives a check and must deposit the amount in an eligible plan or IRA **within 60 days** of receiving it [VERIFY: p590a (Time Limit for Making a Rollover Contribution)]. Anything not redeposited in time is a taxable distribution.

**The 20 percent withholding trap.** When an eligible rollover distribution from an employer plan is paid to the client rather than moved directly, the plan must withhold **20 percent** for federal income tax [VERIFY: p590a (Withholding requirement)]. To roll over the full amount, the client must make up the withheld 20 percent from other funds within the 60 days. If she rolls over only the check she received, the withheld amount is a taxable distribution (and, if she is under 59½ with no exception, it also draws the 10 percent additional tax).

**Worked example.** A 401(k) pays your client a $30,000 distribution and withholds 0.2 x 30,000 = 6,000. She deposits the $24,000 check in an IRA within 60 days and does not add other money. The $6,000 that was withheld is taxable income; it also counts as federal tax withheld on her return.

**One IRA-to-IRA rollover per 12 months.** A client may make only one 60-day rollover from an IRA to another IRA in any 12-month period, counting all her IRAs together [VERIFY: p590a (Only one rollover in any 12-month period)]. A second 60-day IRA-to-IRA rollover in that window is a taxable distribution, and the redeposit can become an excess contribution. The limit does not apply to direct trustee-to-trustee transfers, to rollovers from an employer plan to an IRA, or to Roth conversions.

## The 10 percent additional tax on early distributions (2.6) {#ch05-early-distributions}

The Code adds a tax equal to **10 percent** of the taxable part of any IRA or qualified plan payout received before age 59½ [VERIFY: usc26_72 ((t)(1); (t)(2)(A)(i))]. The tax exists to discourage spending retirement savings early. It is figured on Form 5329 and is on top of regular income tax. It applies only to the taxable part, so a return of basis or of Roth contributions escapes it.

Common exceptions (the 10 percent tax does not apply) [VERIFY: usc26_72 ((t)(2)(A)-(I))]:

| Exception | IRAs | Employer plans |
|---|---|---|
| Owner reaches age 59½; death (paid to the beneficiary); disability | Yes | Yes |
| Series of substantially equal periodic payments over life or life expectancy | Yes | Yes, after separation from service |
| Separation from service in or after the year the employee turns 55 | No | Yes |
| Payments to an alternate payee under a qualified domestic relations order (QDRO) | No | Yes |
| Unreimbursed medical expenses above the 7.5% of AGI floor | Yes | Yes |
| Health insurance premiums while unemployed (12 consecutive weeks of unemployment compensation) | Yes | No |
| Qualified higher education expenses (taxpayer, spouse, child or grandchild) | Yes | No |
| First home, $10,000 lifetime limit, used within 120 days | Yes | No |
| Birth or adoption, up to $5,000 per child, within 1 year | Yes | Yes |
| IRS levy on the account | Yes | Yes |

The age-55 and QDRO exceptions are written for employer plans only; the statute expressly withholds them from IRAs [VERIFY: usc26_72 ((t)(3)(A))]. The education, first-home and health-insurance exceptions run the other way: IRAs only. The first-home amount must be used within **120 days**, and the **$10,000** is a lifetime limit [VERIFY: usc26_72 ((t)(8)(A)-(B))]. The birth-or-adoption exception covers up to **$5,000** per birth or adoption, taken during the year after the birth or the finalized adoption [VERIFY: usc26_72 ((t)(2)(H)(ii)-(iii))]. Newer exceptions include an emergency personal expense distribution capped at $1,000 [VERIFY: usc26_72 ((t)(2)(I))] and a distribution to a domestic abuse victim, which for 2026 is limited to the lesser of $10,500 or half the vested balance [VERIFY: notice_2025_67 (72(t)(2)(K)(ii)(I))].

**Worked example.** Your client is 41 and takes $12,000 from her traditional IRA (no basis). Her AGI is $60,000 and she paid $6,500 of unreimbursed medical bills. The medical floor is 0.075 x 60,000 = 4,500 [VERIFY: usc26_213 ((a))], so the medical exception covers 6,500 - 4,500 = 2,000. The additional tax applies to 12,000 - 2,000 = 10,000, and 0.1 x 10,000 = 1,000. The whole $12,000 is still ordinary income; the exception removes only the extra 10 percent tax.

## Required minimum distributions, QCDs and inherited accounts (2.6) {#ch05-rmds-qcds}

Tax deferral cannot last forever. An owner of a traditional IRA must begin **required minimum distributions (RMDs)** for the year she reaches **age 73**, the age that applies for tax years 2023 and later [VERIFY: p590b (Age 73 for tax years 2023 and later)]. The first RMD may wait until **April 1 of the following year** (the required beginning date); every later RMD is due by **December 31** of its own year [VERIFY: p590b (When Must You Withdraw Assets?)]. A client who delays the first one therefore takes two RMDs in the same calendar year. Employer plans can have a different start date for an employee who is still working there; check the plan's rules and the current instructions. A Roth IRA owner may leave the money in the account for life, so Roth IRAs need no RMDs while the owner is alive [VERIFY: p590b (What Is a Roth IRA?)].

Each year's RMD is the prior December 31 account balance divided by the life-expectancy factor in the IRS tables. If the client takes less than required, she owes an excise tax of **25 percent** of the shortfall, reduced to **10 percent** if she corrects it within the correction window [VERIFY: p590b (Tax on excess accumulations; Reduced additional tax rate)].

**Qualified charitable distributions (QCDs).** An IRA owner who is at least **age 70½** may have the IRA trustee send money directly to an eligible charity. The transfer is excluded from income (and no charitable deduction is allowed for it), and it counts toward the year's RMD. It cannot come from an ongoing SEP or SIMPLE IRA [VERIFY: p590b (Qualified charitable distributions (QCDs))]. For 2026 the annual exclusion is **$111,000** per IRA owner, plus a one-time election of up to **$55,000** to certain split-interest entities [VERIFY: notice_2025_67 (408(d)(8)(A); 408(d)(8)(F)(i)(II))]. Any amount over the limit is a regular taxable distribution. A check made out to the owner is not a QCD, even if she then gives the money away.

**Worked example.** Your client, age 78, has her IRA trustee send $120,000 directly to a public charity in 2026. The first $111,000 is excluded. The rest, 120,000 - 111,000 = 9,000, is taxable, and she may treat it as a charitable gift on Schedule A if she itemizes.

**Inherited accounts.** A surviving spouse may treat an inherited IRA as her own. Most other individual beneficiaries who inherit after 2019 fall under the **10-year rule**: the account must be emptied by December 31 of the tenth year after the year the owner died [VERIFY: p590b (10-year rule)]. **Eligible designated beneficiaries** (the surviving spouse, the owner's minor child until majority, a disabled or chronically ill person, and anyone at most 10 years younger than the owner) may instead stretch distributions over a life expectancy [VERIFY: p590b (Eligible designated beneficiaries)]. If death came on or after the owner's required beginning date, a beneficiary under the 10-year rule also takes annual RMDs during the 10 years. Distributions to any beneficiary escape the 10 percent additional tax because they are made after the owner's death.

## Excess contributions, prohibited transactions and plan loans (2.6) {#ch05-excess-loans}

**Excess contributions.** Putting more into an IRA than the year's limit creates an excess contribution. The client owes a **6 percent** excise tax on the excess for each year it stays in the account at year end. She avoids the tax by taking out the excess, with its earnings, before her extended filing deadline; the earnings are taxable [VERIFY: p590a (Excess Contributions; 6% tax)]. The 6 percent tax is reported on Form 5329.

**Prohibited transactions.** An IRA owner, her family members and her fiduciary cannot deal with the IRA for their own benefit. Prohibited dealings include a loan from the IRA to its owner, a sale of the owner's property to the IRA, pledging the account as collateral, and buying property for personal use with IRA money [VERIFY: p590b (Prohibited Transactions)]. The penalty is severe: the account ceases to qualify as an IRA from January 1 of the year of the transaction, and the owner is treated as receiving all of its assets at their fair market value on that date [VERIFY: p590b (Effect on an IRA account; Effect on you or your beneficiary)]. If she owns several IRAs, only the one involved loses its status. (Pledging part of an IRA as security is treated as a distribution of the pledged part.)

**Plan loans.** A loan from an employer plan is normally a taxable distribution. It is not one if all outstanding plan loans stay within the lesser of [VERIFY: usc26_72 ((p)(2)(A))]:

- **$50,000**, reduced by the excess of the highest outstanding loan balance during the 1-year period ending the day before the new loan over the balance on the day of the new loan, or
- the greater of **one-half** of the vested account balance or **$10,000**.

The loan must also be repaid within **5 years** (longer for a loan used to buy the employee's main home), with substantially level payments at least quarterly [VERIFY: usc26_72 ((p)(2)(B)-(C))]. IRAs cannot make loans at all; borrowing from an IRA is a prohibited transaction.

**Worked example.** Your client's vested 401(k) balance is $90,000 and she has no earlier loans. One-half of her balance is 90,000 / 2 = 45,000, which is less than $50,000, so she can borrow up to $45,000 without a taxable distribution.

### Practice set: retirement distributions (Q1-Q18)

**Q1.** Your client, age 63, has $25,000 of basis in her traditional IRA from nondeductible contributions. In 2026 she withdraws $20,000. At the end of 2026 her traditional IRAs are worth $80,000, and she made no conversions or other distributions. How much of the $20,000 is taxable?

A. $5,000
B. $13,750
C. $15,000
D. $20,000

### Answer key
**Q1: C** — Correct: under the Form 8606 pro-rata rule the total value is the year-end balance plus the distribution, 80,000 + 20,000 = 100,000, the nontaxable ratio is 25,000 / 100,000 = 0.25, so 0.25 x 20,000 = 5,000 is a return of basis and 20,000 - 5,000 = 15,000 is taxable [VERIFY: p590b (Figuring the Nontaxable and Taxable Amounts)]. Why not the others: A reports the nontaxable return of basis instead of the taxable part; B leaves the distribution out of the denominator, 25,000 / 80,000 = 0.3125 and 0.3125 x 20,000 = 6,250, giving 20,000 - 6,250 = 13,750; D ignores the basis and treats the whole withdrawal as taxable.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-distributions-basis -->

**Q2.** A Roth IRA payout that comes once the 5-year clock from the owner's first Roth contribution year has run is a qualified, tax-free distribution if, among other possibilities, the owner

A. has reached age 55 and separated from her employer
B. has held each converted amount for at least two years
C. has reached the age at which required distributions begin
D. has reached age 59½

### Answer key
**Q2: D** — Correct: a qualified Roth distribution must follow the 5-year period and be made at or after age 59½, on disability, after death, or for a first home within the $10,000 lifetime limit [VERIFY: p590b (What Are Qualified Distributions?)]. Why not the others: A borrows the age-55 separation exception, which applies to the 10 percent tax on employer plans and has nothing to do with Roth qualification; B invents a 2-year holding test, which is a SIMPLE IRA idea and not a Roth rule; C ties qualification to RMD age, but Roth owners need no RMDs and qualify earlier at 59½.

<!-- FORMAT: incomplete -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-roth -->

**Q3.** Your client, age 45, opened a Roth IRA in 2019 and has contributed a total of $30,000. She has made no conversions. Just before a 2026 withdrawal, the account was worth $52,000. She withdraws $40,000 for a vacation home down payment; no exception applies. How much of the withdrawal is included in her gross income?

A. $10,000
B. $11,000
C. $22,000
D. $40,000

### Answer key
**Q3: A** — Correct: a nonqualified Roth distribution comes out of regular contributions first, tax-free, then earnings, so only 40,000 - 30,000 = 10,000 of earnings is included in income (and it also draws the 10 percent additional tax) [VERIFY: p590b (Ordering Rules for Distributions)]. Why not the others: B adds the additional tax, 0.1 x 10,000 = 1,000, to income, 10,000 + 1,000 = 11,000, but that tax is not income; C treats all the account's earnings, 52,000 - 30,000 = 22,000, as withdrawn when only 10,000 of earnings came out; D taxes the whole withdrawal and ignores the tax-free return of contributions.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-roth -->

**Q4.** Your client converts $40,000 from his traditional IRA to a Roth IRA in 2026. All of the following statements about the conversion are true **EXCEPT**:

A. The taxable part of the converted amount is included in his income for 2026, the year of the conversion.
B. The 10 percent additional tax does not apply to the conversion itself.
C. No income limit prevents a traditional IRA owner from converting.
D. He can undo the conversion by recharacterizing it before October 15, 2027.

### Answer key
**Q4: D** — Correct: conversions made in 2018 or later cannot be recharacterized, so the 2026 conversion cannot be undone [VERIFY: p590a (No recharacterizations of conversions made in 2018 or later)]. Why not the others: A is true because the taxable part of a conversion is income for the conversion year; B is true because the conversion itself is not hit by the 10 percent additional tax, though a withdrawal of it within five years can be; C is true because the Roth phase-out applies to contributions, not to conversions.

<!-- FORMAT: except -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-roth -->

**Q5.** Your client, age 52, leaves her job in 2026 and asks her 401(k) plan to pay her entire $50,000 balance to her. The plan withholds the required federal income tax. Within 60 days she deposits the check she received into a traditional IRA, but adds no other money. How much of the distribution is included in her 2026 income?

A. $8,000
B. $10,000
C. $11,000
D. $40,000

### Answer key
**Q5: B** — Correct: the plan must withhold 20 percent of an eligible rollover distribution paid to the employee, 0.2 x 50,000 = 10,000, so her check was 50,000 - 10,000 = 40,000, and only that amount was rolled over, leaving 10,000 as taxable income [VERIFY: p590a (Withholding requirement; Time Limit for Making a Rollover Contribution)]. Why not the others: A takes 20 percent of the amount rolled over, 0.2 x 40,000 = 8,000, instead of 20 percent of the distribution; C adds the 10 percent additional tax of 1,000 to income, but that tax is a separate charge, not income; D treats the rolled-over amount as taxable when it is the withheld amount that was never redeposited.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-rollovers -->

**Q6.** In March 2026 your client, age 61, completed a 60-day rollover from one traditional IRA to another. In August 2026 she takes $15,000 from a different traditional IRA and deposits it in a third IRA 30 days later. The August distribution

A. is tax-free because she redeposited the full amount inside the 60-day window
B. is tax-free because the once-a-year limit applies to each IRA separately
C. is tax-free if she reports it as a trustee-to-trustee transfer
D. is taxable because the one-rollover-per-12-months limit was already used

### Answer key
**Q6: D** — Correct: a client may make one 60-day IRA-to-IRA rollover in any 12-month period, counting all her IRAs together, so the March rollover used it up and the August amount is a taxable distribution [VERIFY: p590a (Only one rollover in any 12-month period)]. Why not the others: A meets the 60-day test but ignores the separate once-a-year limit; B misstates the limit, which aggregates all of a client's IRAs; C relabels a check paid to the client, which is not a trustee-to-trustee transfer.

<!-- FORMAT: incomplete -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-rollovers -->

**Q7.** Your client, age 50, withdraws $30,000 from her traditional IRA in 2026 (no basis). She uses $8,000 of it to pay qualified higher education expenses for her son at an eligible college. No other exception applies. What is her 10 percent additional tax?

A. $800
B. $2,200
C. $3,000
D. $4,400

### Answer key
**Q7: B** — Correct: the education exception covers IRA money spent on the owner's child's qualified higher education expenses, so 30,000 - 8,000 = 22,000 is subject to the tax and 0.1 x 22,000 = 2,200 [VERIFY: usc26_72 ((t)(1); (t)(2)(E); (t)(7)(A))]. Why not the others: A taxes the exempt education amount, 0.1 x 8,000 = 800, instead of the rest; C applies no exception, 0.1 x 30,000 = 3,000, as if a child's tuition did not qualify; D uses the 20 percent HSA rate, 0.2 x 22,000 = 4,400, instead of 10 percent.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-early-distributions -->

**Q8.** Each of the following 2026 distributions from a traditional IRA to an owner under age 59½ avoids the 10 percent additional tax **EXCEPT** a distribution

A. used within 120 days to buy a first home, within the $10,000 lifetime limit
B. paid as one of a series of substantially equal periodic payments over her life expectancy
C. made to an owner who left her job in the year she turned 56
D. made to the beneficiary after the owner's death

### Answer key
**Q8: C** — Correct: the separation-from-service-at-55 exception is written for employer plans and expressly does not apply to IRAs, so the IRA distribution still draws the 10 percent tax [VERIFY: usc26_72 ((t)(2)(A)(v); (t)(3)(A))]. Why not the others: A is a listed IRA exception for first-home costs up to $10,000; B is the substantially equal periodic payments exception, available to IRAs; D is the exception for amounts paid to a beneficiary after death.

<!-- FORMAT: except -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-early-distributions -->

**Q9.** Your client, age 34, takes $7,000 from his 401(k) in 2026, four months after his daughter is born. No other exception applies and the full amount is taxable. What is his 10 percent additional tax?

A. $200
B. $500
C. $700
D. $1,400

### Answer key
**Q9: A** — Correct: the birth-or-adoption exception covers up to $5,000 per child taken within a year of the birth, so 7,000 - 5,000 = 2,000 remains subject to the tax and 0.1 x 2,000 = 200 [VERIFY: usc26_72 ((t)(2)(H)(ii)-(iii))]. Why not the others: B taxes the exempt part, 0.1 x 5,000 = 500, instead of the excess; C ignores the exception, 0.1 x 7,000 = 700; D uses a 20 percent rate, 0.2 x 7,000 = 1,400, and also ignores the exception.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-early-distributions -->

**Q10.** Your client's vested 401(k) balance is $140,000. Her highest outstanding plan-loan balance during the year before today was $30,000, and today her outstanding balance is $20,000. What is the largest new loan she can take today without it being treated as a distribution?

A. $20,000
B. $30,000
C. $40,000
D. $50,000

### Answer key
**Q10: A** — Correct: the $50,000 cap is reduced by the drop in her balance, 30,000 - 20,000 = 10,000, so 50,000 - 10,000 = 40,000, which is less than half her vested balance, 140,000 / 2 = 70,000, and the new loan plus her existing balance must fit inside 40,000, so 40,000 - 20,000 = 20,000 [VERIFY: usc26_72 ((p)(2)(A))]. Why not the others: B subtracts her current balance from 50,000, 50,000 - 20,000 = 30,000, but skips the reduction for her higher balance during the past year; C finds the reduced cap of 40,000 but forgets that her existing $20,000 loan counts against it; D applies the $50,000 cap with neither adjustment.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-excess-loans -->

**Q11.** Your client's father died in 2026 at age 68, before his required beginning date, leaving his traditional IRA to your client, age 40, who is not disabled or chronically ill. Unless she is otherwise an eligible designated beneficiary, your client must

A. take the entire balance within 60 days to avoid the 10 percent additional tax
B. start annual distributions over her own life expectancy next year
C. roll the account into her own IRA and wait until she reaches age 73
D. empty the account by December 31 of the tenth year after the year of death

### Answer key
**Q11: D** — Correct: a designated beneficiary who is not an eligible designated beneficiary falls under the 10-year rule and must empty the inherited account by the end of the tenth year after the year of death [VERIFY: p590b (10-year rule)]. Why not the others: A invents a 60-day deadline, and distributions after death already escape the 10 percent tax; B describes the life-expectancy method reserved for eligible designated beneficiaries; C describes the surviving-spouse option, which a child cannot use.

<!-- FORMAT: incomplete -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-rmds-qcds -->

**Q12.** Your client, who is retired, reaches age 73 in 2026 and owns a traditional IRA. She waits until the latest date allowed to take her first required minimum distribution, the one for 2026. By what date must she take her required minimum distribution for 2027?

A. December 31, 2026
B. April 15, 2027
C. October 15, 2027
D. December 31, 2027

### Answer key
**Q12: D** — Correct: the first RMD may wait until April 1 of the year after she turns 73, but each later RMD, including the one for 2027, is due by December 31 of its own year, so she takes two in 2027 [VERIFY: p590b (Age 73 for tax years 2023 and later; When Must You Withdraw Assets?)]. Why not the others: A is the normal deadline for a 2026 RMD, which she was allowed to delay; B uses the return due date, which has no role in RMD timing; C uses the extended return due date, which also does not govern RMDs.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-rmds-qcds -->

**Q13.** Your client, age 75, has no basis in her traditional IRA. In 2026 she directs the IRA trustee to send $115,000 straight to a public charity and also withdraws $15,000 for herself. How much of the $130,000 is included in her gross income?

A. $4,000
B. $15,000
C. $19,000
D. $22,000

### Answer key
**Q13: C** — Correct: the 2026 QCD exclusion is $111,000 [VERIFY: notice_2025_67 (408(d)(8)(A))], so of the total 115,000 + 15,000 = 130,000, the taxable part is 130,000 - 111,000 = 19,000. Why not the others: A counts only the charity transfer above the limit, 115,000 - 111,000 = 4,000, and forgets the $15,000 she kept; B taxes only the amount she kept and treats the whole charity transfer as excluded; D uses the 2025 limit of $108,000, 130,000 - 108,000 = 22,000.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-rmds-qcds -->

**Q14.** To be excluded from income as a qualified charitable distribution, a 2026 transfer from a traditional IRA must be made

A. by an owner who has reached age 73, the age at which RMDs begin
B. from an ongoing SEP IRA that still receives employer contributions
C. by the IRA trustee directly to an eligible charity, once the owner is 70½
D. by a check payable to the owner, who signs it over to the charity within 60 days

### Answer key
**Q14: C** — Correct: a QCD is a transfer made directly by the IRA trustee to an eligible charity, by an owner who is at least age 70½ when it is made [VERIFY: p590b (Qualified charitable distributions (QCDs))]. Why not the others: A confuses the QCD age of 70½ with the RMD age of 73; B names an ongoing SEP IRA, which cannot make a QCD; D routes the money through the owner, so it is a taxable distribution followed by a gift.

<!-- FORMAT: incomplete -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-rmds-qcds -->

**Q15.** Your client, age 52, has $60,000 of wages and contributes $10,000 to her traditional IRA for 2026. She does not withdraw any excess by the due date of her return, including extensions. What excise tax does she owe on the excess for 2026?

A. $84
B. $120
C. $140
D. $150

### Answer key
**Q15: A** — Correct: her 2026 limit is 7,500 + 1,100 = 8,600 [VERIFY: notice_2025_67 (219(b)(5)(A); 219(b)(5)(B)(ii))], the excess is 10,000 - 8,600 = 1,400, and the 6 percent excise tax is 0.06 x 1,400 = 84 [VERIFY: p590a (Excess Contributions; 6% tax)]. Why not the others: B uses the 2025 limits of $7,000 and $1,000, 7,000 + 1,000 = 8,000, so 10,000 - 8,000 = 2,000 and 0.06 x 2,000 = 120; C applies the 10 percent early-distribution rate, 0.1 x 1,400 = 140; D forgets the catch-up for age 50, 10,000 - 7,500 = 2,500 and 0.06 x 2,500 = 150.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-excess-loans -->

**Q16.** In May 2026 your client sells a rental lot he owns personally to his self-directed traditional IRA, his only IRA. What is the tax result?

A. Only the price the IRA paid him is taxable, and the IRA otherwise continues.
B. A 6 percent excise tax is charged on the IRA's full balance for every year the lot remains in the account.
C. The IRA keeps its status if he buys the lot back within 60 days.
D. The account loses IRA status as of January 1, 2026, and is treated as fully distributed then.

### Answer key
**Q16: D** — Correct: selling property to one's own IRA is a prohibited transaction, so the account loses IRA status retroactive to January 1 of that year and its assets are treated as distributed at fair market value on that date [VERIFY: p590b (Prohibited Transactions; Effect on an IRA account)]. Why not the others: A treats the sale as an ordinary purchase, but the penalty reaches the whole account, not just the price; B applies the 6 percent excess-contribution tax, which is a different rule; C invents a 60-day cure that does not exist for prohibited transactions.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-excess-loans -->

**Q17.** Your client, age 35, is single with 2026 modified AGI of $160,500. What is the most she can contribute to a Roth IRA for 2026?

A. $2,250
B. $3,750
C. $5,625
D. $7,500

### Answer key
**Q17: B** — Correct: the 2026 single phase-out runs from $153,000 to $168,000 [VERIFY: notice_2025_67 (408A(c)(3))], so 160,500 - 153,000 = 7,500, then 7,500 / 15,000 = 0.5, the reduction is 0.5 x 7,500 = 3,750, and the limit is 7,500 - 3,750 = 3,750. Why not the others: A uses the 2025 range ending at $165,000, 165,000 - 160,500 = 4,500 and 4,500 / 15,000 = 0.3, so 0.3 x 7,500 = 2,250; C divides by a $10,000 width, 168,000 - 160,500 = 7,500 and 7,500 / 10,000 = 0.75, so 0.75 x 7,500 = 5,625; D applies the joint range, which starts at $242,000, to a single filer.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-roth -->

**Q18.** A client who made nondeductible contributions to a traditional IRA tracks her basis, and figures the nontaxable part of a later distribution, on

A. Form 8606
B. Form 5329
C. Form 8889
D. Schedule B

### Answer key
**Q18: A** — Correct: Form 8606 records nondeductible contributions and applies the pro-rata rule to later distributions [VERIFY: p590b (Are Distributions Taxable; Form 8606)]. Why not the others: B is the form for the 10 percent additional tax and the 6 percent excise tax, not for basis; C is the HSA form; D reports interest and dividends and has no place for IRA basis.

<!-- FORMAT: incomplete -->
<!-- TAG: d2 | OUTLINE: 2.6 | TEACH: ch05-distributions-basis -->

## Social Security and railroad retirement benefits (2.7) {#ch05-social-security}

Social Security benefits are partly taxable for clients with enough other income, and fully tax-free for those below a threshold. The same rules cover the **tier 1** part of railroad retirement benefits, which stands in for Social Security [VERIFY: usc26_86 ((d)(1); (d)(4))]. The tier 2 part of railroad retirement is taxed like a private pension instead. **Supplemental Security Income (SSI) is not taxable** and is not a Social Security benefit for this test [VERIFY: p17_2025 (Chapter 7, SSI payments aren't taxable)]. If a client's Social Security was reduced because she received workers' compensation, the workers' compensation equal to that reduction is treated as a Social Security benefit [VERIFY: usc26_86 ((d)(3))].

**Step 1: provisional income.** Add the client's modified AGI and one-half of her benefits. Modified AGI here is AGI figured without the benefits themselves, plus tax-exempt interest and certain excluded foreign and other income added back [VERIFY: usc26_86 ((b)(1)-(2))].

**Step 2: compare with the two thresholds.** These are written in the Code and are not adjusted for inflation [VERIFY: usc26_86 ((c)(1)-(2))]:

| Filing status | Base amount | Adjusted base amount |
|---|---|---|
| Married filing jointly | $32,000 | $44,000 |
| Married filing separately and lived with spouse at any time in the year | $0 | $0 |
| All others (single, head of household, qualifying surviving spouse, MFS living apart all year) | $25,000 | $34,000 |

**Step 3: the taxable amount.** Below the base amount, nothing is taxable. Between the base and the adjusted base, the taxable amount is the lesser of half the benefits or half the excess over the base amount. Above the adjusted base amount, it is the lesser of (a) 85% of the excess over the adjusted base, plus the smaller of the step-two figure or one-half of the gap between the two thresholds, or (b) **85%** of the benefits [VERIFY: usc26_86 ((a)(1)-(2))]. No more than 85 percent of benefits is ever taxable.

**Worked example.** Your clients file jointly, receive $30,000 of benefits and have $40,000 of other income, none of it tax-exempt. Half the benefits is 30,000 / 2 = 15,000, so provisional income is 40,000 + 15,000 = 55,000. The excess over the adjusted base is 55,000 - 44,000 = 11,000, and 0.85 x 11,000 = 9,350. The excess over the base is 55,000 - 32,000 = 23,000, and 23,000 / 2 = 11,500, but that tier is capped at half the gap between the thresholds: 44,000 - 32,000 = 12,000, and 12,000 / 2 = 6,000. The sum is 9,350 + 6,000 = 15,350. The overall cap is 0.85 x 30,000 = 25,500, so $15,350 is taxable.

**Repayments and lump sums.** If a client repays benefits during the year, the benefits used in the computation are reduced by the repayment, even if the repaid benefits came from an earlier year [VERIFY: usc26_86 ((d)(2)(A))]. A lump-sum payment received in 2026 that covers earlier years is reported in 2026, but the client may elect to limit the taxable amount to what those benefits would have added in the earlier years [VERIFY: usc26_86 ((e)(1)); p17_2025 (Lump-sum election)]. She does not amend the earlier returns.

### Practice set: Social Security benefits (Q19-Q24)

**Q19.** Your client is single, age 68, and in 2026 receives $20,000 of Social Security benefits, a $17,000 taxable pension and $3,000 of tax-exempt municipal bond interest. How much of her benefits is taxable?

A. $1,000
B. $2,500
C. $4,250
D. $5,000

### Answer key
**Q19: B** — Correct: half the benefits is 20,000 / 2 = 10,000, modified AGI including tax-exempt interest is 17,000 + 3,000 = 20,000, provisional income is 20,000 + 10,000 = 30,000, the excess over the single base amount is 30,000 - 25,000 = 5,000, which is below the $34,000 adjusted base, so the taxable amount is 5,000 / 2 = 2,500 (less than half the benefits) [VERIFY: usc26_86 ((a)(1); (b)(2); (c)(1))]. Why not the others: A leaves out the tax-exempt interest, 17,000 + 10,000 = 27,000 and 27,000 - 25,000 = 2,000, so 2,000 / 2 = 1,000; C applies 85 percent below the adjusted base, 0.85 x 5,000 = 4,250; D taxes the whole excess over the base instead of half of it.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch05-social-security -->

**Q20.** Your client is single and in 2026 receives $24,000 of Social Security benefits, $24,000 of taxable pension and interest income and $2,000 of tax-exempt interest. How much of his benefits is taxable?

A. $3,400
B. $4,500
C. $6,500
D. $7,900

### Answer key
**Q20: D** — Correct: modified AGI is 24,000 + 2,000 = 26,000, half the benefits is 24,000 / 2 = 12,000, provisional income is 26,000 + 12,000 = 38,000, the excess over the adjusted base is 38,000 - 34,000 = 4,000 and 0.85 x 4,000 = 3,400, the first-tier amount is capped at half the gap between thresholds, 34,000 - 25,000 = 9,000 and 9,000 / 2 = 4,500, so the taxable amount is 3,400 + 4,500 = 7,900, below the cap of 0.85 x 24,000 = 20,400 [VERIFY: usc26_86 ((a)(2); (c)(1)-(2))]. Why not the others: A stops at the 85 percent tier and omits the 4,500 first-tier amount; B keeps the first-tier amount and drops the 85 percent tier; C applies only the 50 percent formula, 38,000 - 25,000 = 13,000 and 13,000 / 2 = 6,500, ignoring the adjusted base amount.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch05-social-security -->

**Q21.** For a married client who files a separate 2026 return and lived with her spouse at some time during the year, the base amount used to test her Social Security benefits for taxation is

A. $0
B. $25,000
C. $32,000
D. $34,000

### Answer key
**Q21: A** — Correct: the base amount is zero for a married person who files separately and does not live apart from the spouse for the entire year [VERIFY: usc26_86 ((c)(1)(C))]. Why not the others: B is the base amount for single filers and for a separate filer who lived apart all year; C is the joint-return base amount; D is the adjusted base amount for single filers, not a base amount.

<!-- FORMAT: incomplete -->
<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch05-social-security -->

**Q22.** All of the following are treated as Social Security benefits when you figure the taxable amount for 2026 **EXCEPT**:

A. monthly retirement benefits paid under the Social Security Act
B. tier 1 railroad retirement benefits
C. workers' compensation that caused a reduction in the client's Social Security benefit
D. Supplemental Security Income (SSI) payments

### Answer key
**Q22: D** — Correct: SSI payments are not taxable and are not Social Security benefits for this computation [VERIFY: p17_2025 (Chapter 7, SSI payments aren't taxable)]. Why not the others: A is the core monthly benefit the rules cover; B is included because tier 1 railroad retirement stands in for Social Security; C is included to the extent the workers' compensation replaced the reduced benefit.

<!-- FORMAT: except -->
<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch05-social-security -->

**Q23.** In 2026 your client receives a lump-sum Social Security payment that includes benefits for 2024. How does she handle the 2024 portion?

A. She files an amended 2024 return and reports that part of the payment on it.
B. She excludes that part because it relates to an earlier tax year.
C. She reports it for 2026 but may elect to figure it using 2024 income.
D. She spreads the whole payment evenly over the 2024, 2025 and 2026 returns.

### Answer key
**Q23: C** — Correct: the payment is reported in the year received, and the lump-sum election can limit the taxable amount to what the prior-year portion would have added for 2024, with no amended return [VERIFY: usc26_86 ((e)(1)); p17_2025 (Lump-sum election)]. Why not the others: A amends the earlier return, which the election does not require; B excludes benefits that remain potentially taxable in the year received; D invents a 3-year averaging rule.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch05-social-security -->

**Q24.** Your client received $18,000 of Social Security benefits in 2026. During 2026 she also repaid $3,000 of benefits that were overpaid to her in 2025. What benefit amount does she use when she figures her 2026 taxable benefits?

A. $7,500
B. $12,000
C. $15,000
D. $18,000

### Answer key
**Q24: C** — Correct: benefits received in the year are reduced by repayments made in the year, even for benefits received earlier, so 18,000 - 3,000 = 15,000 [VERIFY: usc26_86 ((d)(2)(A))]. Why not the others: A uses half the net benefits, 15,000 / 2 = 7,500, which is the figure added to modified AGI, not the benefit amount; B subtracts the repayment twice, 18,000 - 3,000 - 3,000 = 12,000; D ignores the repayment because it relates to 2025.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch05-social-security -->

## Deductible contributions to a traditional IRA (2.11) {#ch05-ira-deduction}

The IRA deduction is an adjustment to income: the client takes it whether or not she itemizes. For 2026 the most anyone can contribute to IRAs is **$7,500**, plus a **$1,100** catch-up for a client who is 50 or older by year end [VERIFY: notice_2025_67 (219(b)(5)(A); 219(b)(5)(B)(ii))]. The limit is also capped at the client's **compensation** for the year [VERIFY: usc26_219 ((b)(1))].

**Compensation** includes wages, salaries, tips, commissions, net earnings from self-employment and taxable amounts paid to aid graduate or postdoctoral study. It does not include pensions, annuities, deferred compensation, interest or dividends [VERIFY: usc26_219 ((f)(1))].

**Spousal IRA.** On a joint return, a spouse with little or no compensation may use the couple's combined compensation, so each spouse can contribute up to the full limit as long as their joint compensation covers both contributions [VERIFY: usc26_219 ((c)(1)-(2))]. A couple under 50 with enough wages can therefore put 2 x 7,500 = 15,000 into IRAs for 2026.

**Deadline.** A contribution made by the return due date, **without** extensions, can count for the prior year [VERIFY: usc26_219 ((f)(3))]. For 2026 that is April 15, 2027 [VERIFY: usc26_6072 ((a))]. An extension of time to file does not extend the contribution deadline.

**The active-participant phase-out.** Anyone with compensation may contribute, but the deduction phases out when the client or spouse is an **active participant** in an employer plan such as a 401(k), 403(b), SEP or SIMPLE [VERIFY: usc26_219 ((g)(1); (g)(5))]. The 2026 ranges of modified AGI are [VERIFY: notice_2025_67 (219(g)(2)(A); 219(g)(3)(B); 219(g)(7)(A))]:

| Situation | Phase-out range | Width |
|---|---|---|
| Single or head of household, covered by a plan | $81,000 to $91,000 | $10,000 |
| Joint return, the contributing spouse is covered | $129,000 to $149,000 | $20,000 |
| Joint return, the contributing spouse is not covered but the other spouse is | $242,000 to $252,000 | $10,000 |
| Married filing separately, either spouse covered | $0 to $10,000 | $10,000 |

If neither spouse is covered, the full contribution is deductible at any income. The reduction is the limit times the excess of modified AGI over the bottom of the range, divided by the width. The Code rounds and sets a floor: the reduction is rounded to the next lower multiple of $10, and a deduction that is not fully phased out is never less than **$200** [VERIFY: usc26_219 ((g)(2)(B)-(C))]. A married couple who file separately and live apart all year are treated as unmarried for this rule [VERIFY: usc26_219 ((g)(4))].

**Worked example.** Your client is covered by a 401(k) and files jointly with modified AGI of $139,000; her husband is not covered. For her own IRA, the excess is 139,000 - 129,000 = 10,000, the ratio is 10,000 / 20,000 = 0.5, and the reduction is 0.5 x 7,500 = 3,750, so she can deduct 7,500 - 3,750 = 3,750. Her husband uses the $242,000 to $252,000 range, so his full $7,500 is deductible. Any nondeductible part may still be contributed and becomes basis on Form 8606.

## Health savings accounts (2.11) {#ch05-hsa}

A health savings account (HSA) pairs with a **high deductible health plan (HDHP)**. Contributions the client makes are an adjustment to income; contributions through an employer's cafeteria plan are excluded from wages instead (and are not deducted again). For 2026 [VERIFY: rp_2025_19 (§2.01)]:

| Item | Self-only | Family |
|---|---|---|
| Contribution limit | $4,400 | $8,750 |
| HDHP minimum annual deductible | $1,700 | $3,400 |
| HDHP maximum out-of-pocket | $8,500 | $17,000 |

A client who is **55 or older** by year end may add **$1,000** [VERIFY: usc26_223 ((b)(3))]. The limit is figured month by month: one-twelfth of the annual amount for each month in which the client is eligible as of that month's first day [VERIFY: usc26_223 ((b)(1)-(2))]. Three rules shrink or shift that limit:

- **Medicare.** The limit is zero starting with the first month the client is entitled to Medicare [VERIFY: usc26_223 ((b)(7))].
- **Dependents.** A person who can be claimed as someone else's dependent gets no HSA deduction [VERIFY: usc26_223 ((b)(6))].
- **Married couples.** If either spouse has family coverage, both are treated as having family coverage, and the family limit (before catch-ups) is split between them equally unless they agree otherwise [VERIFY: usc26_223 ((b)(5))]. Each spouse's catch-up goes only into that spouse's own HSA.

**Last-month rule.** A client who is eligible on December 1 is treated as eligible for the whole year, but must stay eligible through a testing period or the extra contributions come back into income with a 10 percent additional tax [VERIFY: usc26_223 ((b)(8))].

**Distributions.** Money used for qualified medical expenses comes out tax-free. A nonqualified distribution is income and also draws a **20 percent** additional tax, unless the account holder is disabled, has died, or has reached Medicare age [VERIFY: usc26_223 ((f)(2); (f)(4)(A)-(C))].

**Worked example.** Your client, age 57, has self-only HDHP coverage for all of 2026. His limit is 4,400 + 1,000 = 5,400. If his employer contributes $1,000 through payroll, he can deduct up to 5,400 - 1,000 = 4,400 of his own contributions.

## Student loan interest (2.11) {#ch05-student-loan}

A client may deduct up to **$2,500** a year of interest paid on a qualified education loan [VERIFY: usc26_221 ((b)(1))]. For 2026 the deduction phases out between modified AGI of **$85,000 and $100,000** ($15,000 wide), or **$175,000 and $205,000** on a joint return ($30,000 wide) [VERIFY: rp_2025_32 (§4.29)]. Apply the phase-out to the allowable amount (actual interest, but no more than $2,500). No deduction is allowed to a client who can be claimed as someone else's dependent [VERIFY: usc26_221 ((c))], and a married client must file jointly to claim it [VERIFY: usc26_221 ((e)(2))].

**Worked example.** Your clients file jointly with modified AGI of $190,000 and paid $2,800 of student loan interest. The allowable amount starts at $2,500. The excess is 190,000 - 175,000 = 15,000, the ratio is 15,000 / 30,000 = 0.5, and the reduction is 0.5 x 2,500 = 1,250, so they deduct 2,500 - 1,250 = 1,250.

## Self-employment adjustments (2.11) {#ch05-se-adjustments}

Self-employed clients get three adjustments that employees do not.

**One-half of self-employment tax.** The client deducts half of the self-employment tax figured on Schedule SE, leaving out the Additional Medicare Tax [VERIFY: usc26_164 ((f)(1))]. SE tax is 15.3 percent (12.4 percent Social Security plus 2.9 percent Medicare) [VERIFY: usc26_1401 ((a); (b)(1))] of net earnings, which are 92.35 percent of net profit [VERIFY: usc26_1402 ((a)(12))]. For 2026 the Social Security part stops at the $184,500 wage base [VERIFY: p505 (The annual limit is $184,500 in 2026)].

**Worked example.** Net profit is $120,000. Net earnings are 0.9235 x 120,000 = 110,820, below the wage base. SE tax is 0.153 x 110,820 = 16,955.46, and the adjustment is 16,955.46 / 2 = 8,477.73.

**Retirement plans for the self-employed.** Contributions to a SEP, SIMPLE IRA or solo 401(k) for the owner are adjustments to income [VERIFY: usc26_62 ((a)(6))]. For 2026 the overall annual additions limit for defined contribution plans is $72,000, the compensation that can be counted is capped at $360,000, the elective deferral limit is $24,500, and the SIMPLE deferral limit is $17,000 [VERIFY: notice_2025_67 (415(c)(1)(A); 401(a)(17); 402(g)(1); 408(p)(2)(E)(i)(III))]. The owner's own contribution rate is figured on net earnings after the half-SE-tax deduction; check the current instructions for the rate worksheet.

**Self-employed health insurance.** A self-employed client may deduct health insurance premiums for herself, her spouse and dependents as an adjustment, limited to the business's net earnings and not for months when she could join a subsidized employer plan. Check the 2026 instructions for the worksheet before computing it.

## Alimony, military moving, educator expenses and other adjustments (2.11) {#ch05-other-adjustments}

**Alimony.** When the divorce or separation agreement was signed **before 2019**, alimony under it remains deductible by the payer (and taxable to the recipient). Alimony under an instrument executed after 2018, or an older one modified to say the new rule applies, is neither deductible nor taxable [VERIFY: p17_2025 (Chapter 8, alimony under agreements executed after 2018)]. Child support is never deductible.

**Moving expenses.** P.L. 119-21 made permanent the suspension of the moving-expense deduction for most people. Two groups can still deduct: active-duty Armed Forces members relocating under a military order for a permanent change of station, and, for moves after December 31, 2025, members of the intelligence community who relocate for a change of assignment [VERIFY: notice_2026_10 (§3); pl119_21 (§70113)]. For 2026 such a move may use 20.5 cents per mile for driving [VERIFY: notice_2026_10 (§3)].

**Educator expenses.** An eligible educator (a teacher, instructor, counselor, principal or aide in kindergarten through grade 12) may deduct up to **$350** for 2026 of unreimbursed classroom supplies, equipment and professional development [VERIFY: rp_2025_32 (§4.12)]. On a joint return where both spouses are educators, each has a separate $350 limit.

**Other adjustments.** The list in the Code also includes certain business expenses of Armed Forces reservists who travel more than 100 miles from home, of state and local government employees paid on a fee basis and of qualified performing artists; the penalty on early withdrawal of savings from a certificate of deposit; jury duty pay given back to an employer; and attorney fees in certain discrimination and whistleblower cases (the "write-in" adjustments) [VERIFY: usc26_62 ((a)(2)(B)-(E); (a)(9); (a)(13); (a)(20)-(21))].

### Practice set: adjustments to income (Q25-Q38)

**Q25.** Your client, age 40, is single and is covered by her employer's 401(k). Her 2026 modified AGI is $85,000 and she contributes $7,500 to a traditional IRA. How much can she deduct?

A. $3,000
B. $4,500
C. $6,000
D. $7,500

### Answer key
**Q25: B** — Correct: the 2026 single range for a covered participant is $81,000 to $91,000 [VERIFY: notice_2025_67 (219(g)(2)(A))], so 85,000 - 81,000 = 4,000, then 4,000 / 10,000 = 0.4, the reduction is 0.4 x 7,500 = 3,000, and the deduction is 7,500 - 3,000 = 4,500. Why not the others: A reports the reduction instead of the deduction left after it; C divides by the joint-return width, 4,000 / 20,000 = 0.2 and 0.2 x 7,500 = 1,500, so 7,500 - 1,500 = 6,000; D ignores her plan coverage.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-ira-deduction -->

**Q26.** Your clients file jointly with 2026 modified AGI of $248,000. The wife is covered by a 401(k); the husband, age 45, is not covered by any plan and contributes $7,500 to his traditional IRA. How much of his contribution is deductible?

A. $3,000
B. $4,500
C. $5,250
D. $7,500

### Answer key
**Q26: A** — Correct: a non-covered spouse married to a covered spouse uses the 2026 range of $242,000 to $252,000 [VERIFY: notice_2025_67 (219(g)(7)(A))], so 248,000 - 242,000 = 6,000, then 6,000 / 10,000 = 0.6, the reduction is 0.6 x 7,500 = 4,500, and the deduction is 7,500 - 4,500 = 3,000. Why not the others: B reports the reduction instead of the deduction; C divides by a $20,000 width, 6,000 / 20,000 = 0.3 and 0.3 x 7,500 = 2,250, so 7,500 - 2,250 = 5,250, but this range is $10,000 wide; D treats him as unaffected because he is not covered, ignoring his wife's coverage.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-ira-deduction -->

**Q27.** A married couple filing jointly for 2026 has $90,000 of wages, all earned by one spouse. Both spouses are under age 50 and neither spouse participates in an employer retirement plan. The total IRA contributions they can deduct for 2026 is

A. $7,500
B. $14,000
C. $15,000
D. $17,200

### Answer key
**Q27: C** — Correct: the spousal IRA rule lets the spouse with no compensation use the couple's combined wages, so each spouse may deduct the $7,500 limit [VERIFY: usc26_219 ((c)(1)); notice_2025_67 (219(b)(5)(A))], and 2 x 7,500 = 15,000. Why not the others: A allows a contribution only for the spouse with wages; B uses the 2025 limit, 2 x 7,000 = 14,000; D adds the $1,100 catch-up for spouses who are not yet 50, 2 x 8,600 = 17,200.

<!-- FORMAT: incomplete -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-ira-deduction -->

**Q28.** All of the following count as compensation that supports a 2026 IRA contribution **EXCEPT**:

A. wages reported on Form W-2
B. net earnings from self-employment
C. a taxable stipend paid to aid graduate study
D. pension and annuity payments

### Answer key
**Q28: D** — Correct: compensation for IRA purposes excludes amounts received as a pension or annuity [VERIFY: usc26_219 ((f)(1))]. Why not the others: A is compensation because wages are the basic case; B is compensation because earned income from self-employment counts; C is compensation because the Code includes taxable amounts paid to aid graduate study.

<!-- FORMAT: except -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-ira-deduction -->

**Q29.** Your client files Form 4868 and gets an extension to file her 2026 return. What is the latest date she can make a traditional IRA contribution that counts for 2026?

A. December 31, 2026
B. April 15, 2027
C. October 15, 2027
D. December 31, 2027

### Answer key
**Q29: B** — Correct: a contribution counts for 2026 if made by the return due date not including extensions [VERIFY: usc26_219 ((f)(3))], which is April 15, 2027 for a calendar-year individual [VERIFY: usc26_6072 ((a))]. Why not the others: A ends the window at year end, but contributions may be made after the year closes; C uses the extended due date, which the rule excludes; D gives a date in the following year that has no role in IRA timing.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-ira-deduction -->

**Q30.** Your client, age 56, has family HDHP coverage for all of 2026. His wife, age 50, has no HSA and will make no HSA contributions. What is the most he can contribute and deduct to his own HSA for 2026?

A. $5,400
B. $8,750
C. $9,750
D. $10,750

### Answer key
**Q30: C** — Correct: the 2026 family limit is $8,750 [VERIFY: rp_2025_19 (§2.01)] and his age-55 catch-up is $1,000 [VERIFY: usc26_223 ((b)(3))], and because his wife takes none of the family limit he can use all of it, 8,750 + 1,000 = 9,750. Why not the others: A uses the self-only limit, 4,400 + 1,000 = 5,400, though his coverage is family; B forgets his catch-up contribution; D adds a second catch-up for his wife, 9,750 + 1,000 = 10,750, though she is under 55 and a catch-up goes only into the account holder's own HSA.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-hsa -->

**Q31.** Your client has self-only HDHP coverage and turns 65 in 2026. Her Medicare Part A coverage begins July 1, 2026, so she is an eligible individual for January through June only. What is the most she can contribute and deduct to her HSA for 2026?

A. $2,200
B. $2,700
C. $4,400
D. $5,400

### Answer key
**Q31: B** — Correct: her annual limit with the catch-up is 4,400 + 1,000 = 5,400 [VERIFY: rp_2025_19 (§2.01); usc26_223 ((b)(3))], the monthly limit is 5,400 / 12 = 450, and for six eligible months 450 x 6 = 2,700, because the limit is zero once Medicare begins [VERIFY: usc26_223 ((b)(2); (b)(7))]. Why not the others: A prorates but drops the catch-up, 4,400 x 6 = 26,400 and 26,400 / 12 = 2,200; C allows the full self-only limit despite Medicare; D allows the full year with the catch-up, ignoring the Medicare months.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-hsa -->

**Q32.** Your client, age 48, takes $2,000 from her HSA in 2026 to pay for a vacation. She is not disabled. Besides including the $2,000 in income, she owes an additional tax of

A. $120
B. $200
C. $400
D. $500

### Answer key
**Q32: C** — Correct: an HSA distribution not used for qualified medical expenses draws a 20 percent additional tax [VERIFY: usc26_223 ((f)(4)(A))], so 0.2 x 2,000 = 400. Why not the others: A uses the 6 percent excess-contribution rate, 0.06 x 2,000 = 120; B uses the 10 percent IRA early-distribution rate, 0.1 x 2,000 = 200; D uses the 25 percent RMD excise rate, 0.25 x 2,000 = 500.

<!-- FORMAT: incomplete -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-hsa -->

**Q33.** Your client can make a deductible HSA contribution for 2026 in each of the following situations **EXCEPT** when he

A. has self-only coverage under a qualifying HDHP with a $1,800 deductible
B. is 58 and adds the $1,000 catch-up contribution
C. first enrolls in an HDHP in December and uses the last-month rule
D. can be claimed as a dependent on his parents' return

### Answer key
**Q33: D** — Correct: no HSA deduction is allowed to someone who can be claimed as another taxpayer's dependent [VERIFY: usc26_223 ((b)(6))]. Why not the others: A qualifies because $1,800 is above the $1,700 self-only minimum deductible for 2026 [VERIFY: rp_2025_19 (§2.01)]; B qualifies because the catch-up applies at 55 or older; C qualifies because the last-month rule treats a December 1 enrollee as eligible all year, subject to the testing period.

<!-- FORMAT: except -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-hsa -->

**Q34.** Your client is single with 2026 modified AGI of $92,500. She paid $3,000 of interest on a qualified student loan. What is her student loan interest deduction?

A. $1,250
B. $1,500
C. $1,875
D. $2,500

### Answer key
**Q34: A** — Correct: the deduction starts at the $2,500 cap and the 2026 single phase-out runs from $85,000 to $100,000 [VERIFY: rp_2025_32 (§4.29); usc26_221 ((b)(1))], so 92,500 - 85,000 = 7,500, then 7,500 / 15,000 = 0.5, the reduction is 0.5 x 2,500 = 1,250, and 2,500 - 1,250 = 1,250. Why not the others: B phases out the actual interest instead of the capped amount, 0.5 x 3,000 = 1,500 and 3,000 - 1,500 = 1,500; C divides by the joint width, 7,500 / 30,000 = 0.25 and 0.25 x 2,500 = 625, so 2,500 - 625 = 1,875; D ignores the phase-out.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-student-loan -->

**Q35.** Which of these 2026 payments can your client deduct as alimony?

A. Cash alimony under a 2016 divorce decree that has never been modified
B. Cash alimony under a divorce decree executed in 2021
C. Child support under a 2016 divorce decree
D. Alimony under a 2017 decree modified in 2023 to adopt the post-2018 rules

### Answer key
**Q35: A** — Correct: alimony paid under an instrument executed before 2019 and not modified to adopt the new rules stays deductible by the payer [VERIFY: p17_2025 (Chapter 8, alimony under agreements executed after 2018)]. Why not the others: B falls under the post-2018 rule, so it is neither deductible nor taxable; C is child support, which is never deductible; D lost the deduction when the modification expressly adopted the post-2018 treatment.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-other-adjustments -->

**Q36.** Your client, a sole proprietor, has 2026 net profit of $80,000 and no wages. What is her adjustment for one-half of self-employment tax?

A. $2,825.91
B. $4,580.56
C. $5,651.82
D. $11,303.64

### Answer key
**Q36: C** — Correct: net earnings are 0.9235 x 80,000 = 73,880 [VERIFY: usc26_1402 ((a)(12))], SE tax at 15.3 percent is 0.153 x 73,880 = 11,303.64 [VERIFY: usc26_1401 ((a); (b)(1))], and the adjustment is half of it, 11,303.64 / 2 = 5,651.82 [VERIFY: usc26_164 ((f)(1))]. Why not the others: A halves the adjustment a second time, 5,651.82 / 2 = 2,825.91; B leaves out the Medicare part, 0.124 x 73,880 = 9,161.12 and 9,161.12 / 2 = 4,580.56; D deducts the whole SE tax instead of one-half.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-se-adjustments -->

**Q37.** Which client may deduct moving expenses on a 2026 return?

A. A civilian employee who relocates 300 miles for a new job with her current employer
B. An active-duty service member who moves under a permanent change-of-station order
C. A self-employed consultant who moves her business to another state
D. A retiree who moves to be closer to her grandchildren

### Answer key
**Q37: B** — Correct: the moving-expense deduction remains for active-duty Armed Forces members moving under a military order for a permanent change of station (and, from 2026, certain intelligence-community employees) [VERIFY: notice_2026_10 (§3); pl119_21 (§70113)]. Why not the others: A is a civilian employee move, for which P.L. 119-21 made the suspension permanent; C is a self-employed move, also covered by the suspension; D is a personal move with no employment connection at all.

<!-- FORMAT: direct -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-other-adjustments -->

**Q38.** A full-time fourth-grade teacher who spent $520 of her own money on classroom supplies in 2026 and was not reimbursed may deduct as an adjustment to income up to

A. $250
B. $350
C. $520
D. $700

### Answer key
**Q38: B** — Correct: the 2026 educator expense limit is $350 per eligible educator [VERIFY: rp_2025_32 (§4.12)]. Why not the others: A is the unindexed $250 written in the Code before the inflation adjustment; C allows everything she spent as an adjustment, ignoring the limit (from 2026 the $170 above the limit can instead go on Schedule A as an itemized deduction, but not as an adjustment) [VERIFY: pl119_21 (§70110)]; D doubles the limit to $700, a total that applies only when two educators file jointly.

<!-- FORMAT: incomplete -->
<!-- TAG: d2 | OUTLINE: 2.11 | TEACH: ch05-other-adjustments -->
