# Chapter 12: Trusts, Estates and Exempt Organizations

<!-- drafting-notes: Domain d3, 52 items: 3.1 x18 (Q1-Q18), 3.2 x14 (Q19-Q32), 3.3 x20 (Q33-Q52). Formats: 31 direct, 13 incomplete sentence, 8 EXCEPT. Drafted 2026-11-24 per WRITER-BRIEF.md. Every 2026 figure is read in tools/refcache: Rev. Proc. 2025-32 sections 4.01 Table 5, 4.03, 4.35 and 4.53; IRC 641-645, 651, 652, 661-663, 671, 501, 508, 509, 511-513, 6012, 6033, 6072, 6651, 6654 on LII (6012, 644, 645, 652, 662, 663, 508, 509, 6072, 6651 newly cached 2026-11-24, listed in tools/refcache/_pending/12-trusts-estates-exempt-orgs.json). The 2025 Form 1041 and Form 990 instructions and Pubs 557 and 598 supply rules only (optional grantor-trust filing methods, abusive trust arrangements, Form 7004 and Form 8868 extensions, which application form each type of organization uses), never a number. GAP, not keyed: the Form 990-N and Form 990-EZ thresholds, the Form 1023-EZ eligibility amounts, the length of the Form 7004 and Form 8868 extensions, 2026 form line numbers. Figure F5 (DNI flow) was drawn by figures/build_svgs.py and placed in ch12-distribution-deduction on 2026-11-24. No fictional personal names are used; clients are described by role. -->

This chapter covers two kinds of taxpayer that do not fit the business molds of the earlier chapters. The first is the fiduciary taxpayer: a decedent's estate or a trust, whose trustee or executor files Form 1041 and decides how much of the year's income is taxed to the entity and how much to the beneficiaries. The second is the exempt organization: a charity, social club or trade association that pays no income tax on its mission income but still files annual returns and pays tax on profits from unrelated businesses. On the exam these topics come mostly as short computations (distributable net income, the distribution deduction, the tax on a trust's retained income, the tax on unrelated business income) and as rule questions on filing, due dates and penalties. Everything here is stated for tax year 2026. It is exam practice, not advice for a real return, so check the current instructions before you rely on it for a client.

## How estates and trusts are taxed (3.1) {#ch12-fiduciary-taxpayers}

A decedent's estate comes into being at death. The executor gathers the decedent's property, pays the debts and expenses, and passes what remains to the heirs, and while that work goes on the property keeps earning interest, dividends and rent. A trust is created when a grantor transfers property to a trustee, who holds and invests it for one or more beneficiaries under a written trust instrument. Unless a trust is a grantor trust (explained below), both the estate and the trust are separate income taxpayers, and the fiduciary (the executor or trustee) reports their income on Form 1041 [VERIFY: usc26_641 ((a))].

A fiduciary entity works as a conduit. Income the fiduciary keeps is taxed to the estate or trust. Income it pays out, or is required to pay out, is moved to the beneficiaries: the entity takes a distribution deduction and each beneficiary includes a matching amount in gross income [VERIFY: usc26_661 ((a))] [VERIFY: usc26_662 ((a))]. The point of the two matching rules is that each dollar of income is taxed once, either to the entity or to the person who receives it.

The rate schedule shows why distributions matter. These are the 2026 brackets for estates and trusts [VERIFY: rp_2025_32 (§4.01 Table 5)]:

| Taxable income | Tax |
|---|---|
| $3,300 or less | 10 percent of taxable income |
| Over $3,300, up to $11,700 | $330 + 24 percent of the amount above $3,300 |
| Over $11,700, up to $16,000 | $2,346 + 35 percent of the amount above $11,700 |
| Over $16,000 | $3,851 + 37 percent of the amount above $16,000 |

An individual reaches 37 percent only at a far higher income, so income kept inside a trust usually costs more tax than the same income paid to a beneficiary. Qualified dividends and net capital gain keep their preferential rates; for 2026 the 0 percent rate covers such income up to $3,300 of a trust's taxable income and the 15 percent rate runs up to $16,250 [VERIFY: rp_2025_32 (§4.03)].

**Worked example.** A complex trust keeps all its income in 2026 and has ordinary taxable income of $9,500. The excess over the first bracket is 9,500 - 3,300 = 6,200. The tax on that slice is 0.24 x 6,200 = 1,488, and the total is 330 + 1,488 = 1,818, so the trust owes $1,818.

## Simple, complex and grantor trusts (3.1) {#ch12-trust-types}

**Simple trust.** A trust is simple for a year when three things are true: its instrument requires it to distribute all of its income currently, it makes no payment or set-aside for charity, and it distributes no principal during the year [VERIFY: usc26_651 ((a))]. A simple trust deducts $300 in place of a personal exemption [VERIFY: usc26_642 ((b)(2)(B))].

**Complex trust.** Every other non-grantor trust is complex: one that may accumulate income, that pays principal to a beneficiary, or that gives to charity. A complex trust deducts $100 [VERIFY: usc26_642 ((b)(2)(A))]. The label is decided year by year. A trust whose instrument requires all income to go out is still complex in any year in which the trustee also distributes principal, because the simple-trust rule stops applying in a year when amounts other than current income are paid [VERIFY: usc26_651 ((a))].

**Estates and disability trusts.** A decedent's estate deducts $600 [VERIFY: usc26_642 ((b)(1))]. A qualified disability trust, a trust set up for a disabled beneficiary that meets the Code's definition, deducts a larger amount, $5,300 for taxable years beginning in 2026 [VERIFY: rp_2025_32 (§4.35)].

**Grantor trust.** When the grantor keeps certain powers over or interests in the trust (sections 671 through 679 list them), the grantor is treated as the owner of that portion, and its income, deductions and credits go on the grantor's own return as if the trust did not exist [VERIFY: usc26_671]. The most common example is a revocable living trust: the grantor can take the property back at any time, so the grantor is taxed on all of its income during life. A trust can be irrevocable and still be a grantor trust if the grantor keeps one of the listed powers. The Form 1041 instructions allow certain grantor trusts to use optional reporting methods, such as giving the grantor's identifying number to payers, instead of filing a full return each year (check the current instructions for the conditions).

**Foreign trust.** A foreign trust computes its distributable net income with its foreign-source income included and without the treaty exclusions for income from US sources [VERIFY: usc26_643 ((a)(6))]. United States persons who create, fund or receive distributions from a foreign trust also face separate information-return rules, which sit outside this chapter.

**Abusive trust arrangements.** Promoters sell arrangements, such as so-called business trusts, equipment trusts or family residence trusts, that claim to shift a client's business or personal income into a chain of trusts and turn personal costs into deductions. The IRS position, set out in the Form 1041 instructions, is that when the original owner keeps effective control over the property and its benefits, the arrangement is disregarded: the owner is taxed on the income, household and personal costs paid through the trust are not deductible, and participants and promoters can face civil or criminal penalties. A legitimate trust always leaves someone taxable on the income: the trust, the beneficiaries or the grantor.

## Fiduciary accounting income and distributable net income (3.1) {#ch12-dni}

Two different measures of "income" drive a trust return, and the exam tests whether you can keep them apart.

**Fiduciary accounting income** (FAI) is income as the trust instrument and state law define it [VERIFY: usc26_643 ((b))]. It decides what an income beneficiary is entitled to. Under most instruments, interest, dividends and net rents belong to income, while gains on the sale of trust assets are added to principal (also called corpus) and held for the remainder beneficiaries. Administration costs such as trustee fees may be charged to income, to principal, or split between them.

**Distributable net income** (DNI) is a tax measure. Start with the trust's taxable income and make these changes [VERIFY: usc26_643 ((a)(1)-(5))]:

1. Add back the distribution deduction; DNI is figured before it.
2. Add back the deduction in place of the personal exemption.
3. Leave out capital gains that are allocated to principal and are not paid, credited or required to be distributed to a beneficiary, or set aside for charity; capital losses generally stay out too.
4. For a simple trust, leave out extraordinary dividends and taxable stock dividends that the trustee in good faith allocates to principal.
5. Add tax-exempt interest, reduced by the expenses allocable to it, which are not deductible.

DNI does three jobs. It caps the distribution deduction, it caps what beneficiaries must include in income, and it fixes the character of what they receive: each distribution carries a proportionate slice of each type of income that makes up DNI.

**Worked example.** A simple trust has taxable interest of $20,000, tax-exempt interest of $10,000 and a $6,000 capital gain that the instrument allocates to principal. The trustee's $3,000 fee is charged to income. One-third of the fee relates to the tax-exempt interest, because 10,000 / 30,000 = 0.3333, so 3,000 / 3 = 1,000 of the fee is not deductible and the deductible part is 3,000 - 1,000 = 2,000. DNI leaves out the gain and adds the tax-exempt interest net of its share of the fee: 20,000 - 2,000 = 18,000 of taxable income items, plus 10,000 - 1,000 = 9,000 of net tax-exempt interest, for DNI of 18,000 + 9,000 = 27,000. Fiduciary accounting income is the same $27,000 (all interest, less the full fee), so the trustee must distribute $27,000.

## The distribution deduction and the 65-day election (3.1) {#ch12-distribution-deduction}

**Simple trust.** The deduction is the income the trust must distribute currently, but no more than DNI, and DNI for this purpose leaves out tax-exempt income and its allocable expenses [VERIFY: usc26_651 ((b))]. In the worked example above, the trust must distribute $27,000, but $9,000 of DNI is net tax-exempt interest, so the deduction is 27,000 - 9,000 = 18,000. Its taxable income is then the $6,000 gain less the $300 exemption: 6,000 - 300 = 5,700, taxed at capital gain rates.

**Complex trust or estate.** The deduction is the income required to be distributed currently plus any other amounts properly paid, credited or required to be distributed, again capped at DNI [VERIFY: usc26_661 ((a))]. The part of the distribution treated as tax-exempt income is not deductible [VERIFY: usc26_661 ((c))]. The tax-exempt share is figured in proportion to DNI. **Worked example:** a complex trust has DNI of $50,000, of which $15,000 is net tax-exempt interest, and it distributes $20,000. The tax-exempt fraction is 15,000 / 50,000 = 0.3, so 0.3 x 20,000 = 6,000 of the distribution is tax-exempt, and the deduction is 20,000 - 6,000 = 14,000. When a trust distributes more than its DNI, the excess comes out of principal; it is neither deductible to the trust nor taxable to the beneficiary.

**What is not a distribution.** A bequest of a fixed dollar amount or of a particular asset, paid in one payment or in no more than 3 installments under the instrument, does not carry out DNI [VERIFY: usc26_663 ((a)(1))]. An amount that can be paid only from income does not count as such a specific sum. Amounts that qualify for the charitable deduction are handled under the charitable rule, not as distributions [VERIFY: usc26_663 ((a)(2))].

**The 65-day election.** The executor or trustee can choose to treat an amount paid or credited within the first 65 days of a tax year as if it had been paid on the last day of the year before [VERIFY: usc26_663 ((b))]. The election lets a trustee look at the finished year's numbers in January and February and still move income out of the compressed trust brackets for that year. It is made year by year on the return.

Figure F5 sets fiduciary accounting income beside DNI and traces DNI to the trust's distribution deduction and to each beneficiary's Schedule K-1, using the simple-trust example above.

![Figure F5. Fiduciary accounting income and distributable net income (DNI): the three jobs DNI does, the trust's distribution deduction and what each beneficiary reports.](../figures/src/f05-dni-flow.svg "Figure F5"){width=6.5in}

*Figure: original illustration by the author.*

## Deductions, losses and the trust's final year (3.1) {#ch12-fiduciary-deductions}

**Charitable deduction.** An estate or trust deducts any amount of its gross income that the governing instrument directs it to pay for a charitable purpose, and the deduction is not limited to a percentage of income the way an individual's is [VERIFY: usc26_642 ((c)(1))]. An estate may also deduct amounts of gross income permanently set aside for charity under the will. The payment must come from gross income; a gift of principal under the instrument does not produce the deduction.

**Administration costs.** Trustee and executor fees, tax-return preparation and similar costs of running the entity are deductible, except the share that relates to tax-exempt income, as the DNI example showed.

**Losses and the final year.** A trust's capital losses stay at the trust level while it runs. When the estate or trust ends, any unused net operating loss carryover or capital loss carryover, and any excess of deductions over gross income in the final year (not counting the exemption or the charitable deduction), passes to the beneficiaries who succeed to the property [VERIFY: usc26_642 ((h))]. The beneficiaries claim those items on their own returns, so the deductions are not wasted when the entity closes.

### Practice set: trust types, DNI and the distribution deduction (Q1-Q18)

**Q1.** A trust whose instrument requires all of its income to be paid out each year, that makes no charitable payments, and that distributes no principal during 2026 is treated for 2026 as

A. a simple trust
B. a complex trust
C. a grantor trust
D. a qualified revocable trust

<!-- FORMAT: incomplete -->

### Answer key
**Q1: A** — Correct: a trust that must distribute all income currently, has no charitable payments or set-asides and pays out no principal in the year meets every condition of the simple-trust rule [VERIFY: usc26_651 ((a))]. Why not the others: B would apply only if the trust accumulated income, paid principal or gave to charity; C requires the grantor to keep a power or interest that makes the grantor the owner, which the facts do not show; D describes a trust the decedent could revoke whose trustee joins in the estate election, not a living trust's yearly label.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-trust-types -->

**Q2.** An irrevocable trust may accumulate income at the trustee's discretion. It is not a grantor trust or a disability trust. What deduction does it take in place of a personal exemption on its 2026 Form 1041?

A. $100
B. $300
C. $600
D. $1,000

<!-- FORMAT: direct -->

### Answer key
**Q2: A** — Correct: a trust that is not required to distribute all its income currently is a complex trust and deducts $100 [VERIFY: usc26_642 ((b)(2)(A))]. Why not the others: B is the amount for a trust required to distribute all of its income currently; C is the amount for a decedent's estate; D borrows the specific deduction that exempt organizations take against unrelated business taxable income.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-trust-types -->

**Q3.** For taxable years beginning in 2026, the fiduciary return that deducts $5,300 in place of a personal exemption is the return of

A. a decedent's estate in its first tax year
B. a qualified disability trust
C. a simple trust with one income beneficiary
D. a complex trust that gives to charity

<!-- FORMAT: incomplete -->

### Answer key
**Q3: B** — Correct: a qualified disability trust deducts an amount tied to the individual exemption amount, which is $5,300 for taxable years beginning in 2026 [VERIFY: rp_2025_32 (§4.35)]. Why not the others: A is limited to the $600 deduction allowed to every estate; C deducts $300 because it must distribute all income currently; D deducts $100 and claims its charitable payments separately.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-trust-types -->

**Q4.** Your client set up a revocable living trust in 2024 and transferred her brokerage account to it. She can take the property back at any time. Who is taxed on the trust's 2026 dividends?

A. The trust, at the 2026 rates for estates and trusts
B. The remainder beneficiaries named in the trust
C. The trust, with a distribution deduction for amounts she withdraws
D. Your client, on her own return, as the trust's owner

<!-- FORMAT: direct -->

### Answer key
**Q4: D** — Correct: a grantor who keeps the power to revoke is treated as the owner of the trust, so its income, deductions and credits are reported as hers [VERIFY: usc26_671]. Why not the others: A treats a revocable trust as a separate taxpayer even though the grantor is the owner for income tax purposes; B taxes people whose interest does not begin until her death; C applies the conduit rules that govern only non-grantor trusts.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-trust-types -->

**Q5.** A business owner moved his consulting firm and his family home into a chain of trusts sold by a promoter. He serves as the trusts' manager, the trustee follows his instructions, and the trusts pay his household bills and claim them as business expenses. How does the IRS treat the arrangement?

A. It respects each trust as a complex trust taxed on income it keeps
B. It allows the deductions but taxes the trusts at the compressed rates
C. It treats the trusts as grantor trusts and allows the household costs
D. It ignores the trusts and taxes him on the income

<!-- FORMAT: direct -->

### Answer key
**Q5: D** — Correct: the Form 1041 instructions describe such arrangements as abusive: when the owner keeps effective control over the property and its benefits, the trusts are ignored, the owner is taxed on the income, personal and household costs paid through the trusts are not deductible, and penalties can apply to participants and promoters [VERIFY: i1041 (Abusive Trust Arrangements)]. Why not the others: A accepts the trusts' form even though the owner keeps control of the property and its income; B treats household bills as deductible when a trust cannot turn personal costs into business expenses; C names a grantor-trust result but still allows deductions the arrangement cannot create.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-trust-types -->

**Q6.** A complex trust has 2026 taxable interest of $14,000, ordinary dividends of $6,000, tax-exempt interest of $5,000 and a $9,000 capital gain allocated to principal and not distributed. It paid a $2,500 trustee fee, of which $500 is allocable to the tax-exempt interest. What is its distributable net income?

A. $18,000
B. $22,500
C. $23,000
D. $31,500

<!-- FORMAT: direct -->

### Answer key
**Q6: B** — Correct: taxable income items are 14,000 + 6,000 = 20,000, less the deductible fee of 2,500 - 500 = 2,000, giving 20,000 - 2,000 = 18,000. Net tax-exempt interest is 5,000 - 500 = 4,500, and DNI is 18,000 + 4,500 = 22,500. The gain allocated to principal stays out [VERIFY: usc26_643 ((a)(3), (a)(5))]. Why not the others: A leaves out the net tax-exempt interest that DNI includes; C adds all 5,000 of tax-exempt interest without the 500 of fee allocable to it, which keeps the full fee deduction as well; D adds the 9,000 capital gain that is allocated to principal and not distributed, as in 22,500 + 9,000 = 31,500.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-dni -->

**Q7.** In figuring a trust's distributable net income, all of the following changes to taxable income are made **EXCEPT**:

A. adding back the trustee's fee charged to principal
B. adding back the distribution deduction
C. adding back the deduction in place of an exemption
D. adding net tax-exempt interest

<!-- FORMAT: except -->

### Answer key
**Q7: A** — Correct: DNI adds back the distribution deduction and the exemption, leaves out undistributed capital gains allocated to principal, and adds net tax-exempt interest, but deductible administration costs stay deducted wherever they are charged for accounting purposes [VERIFY: usc26_643 ((a)(1)-(5))]. Why not the others: B is a required change, since DNI is figured before the deduction it limits; C is a required change named in the definition of DNI; D is a required change, since tax-exempt interest less its allocable costs is part of DNI.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-dni -->

**Q8.** A simple trust has fiduciary accounting income and distributable net income of $30,000 each for 2026. Of its DNI, $6,000 is tax-exempt interest net of allocable expenses. It distributes the $30,000 as required. What is its distribution deduction?

A. $23,700
B. $24,000
C. $29,700
D. $30,000

<!-- FORMAT: direct -->

### Answer key
**Q8: B** — Correct: the deduction is the income required to be distributed, capped at DNI and figured without tax-exempt items, so 30,000 - 6,000 = 24,000 is the amount the trust deducts [VERIFY: usc26_651 ((b))]. Why not the others: A takes the $300 exemption out as well, though the exemption is its own deduction outside the distribution deduction; C subtracts the $300 exemption but leaves the tax-exempt interest in the deduction; D deducts the tax-exempt part of the distribution, which the trust never included in income.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-distribution-deduction -->

**Q9.** A complex trust has 2026 DNI of $60,000, of which $12,000 is net tax-exempt interest. The trustee makes discretionary distributions totaling $40,000. What is the trust's distribution deduction?

A. $28,000
B. $32,000
C. $40,000
D. $48,000

<!-- FORMAT: direct -->

### Answer key
**Q9: B** — Correct: the tax-exempt fraction of DNI is 12,000 / 60,000 = 0.2, so 0.2 x 40,000 = 8,000 of the distribution is tax-exempt and not deductible, and the deduction is 40,000 - 8,000 = 32,000 [VERIFY: usc26_661 ((a), (c))]. Why not the others: A subtracts all 12,000 of net tax-exempt interest instead of the share carried out by the distribution; C deducts the full distribution, including its tax-exempt portion; D uses DNI less the tax-exempt interest, 60,000 - 12,000 = 48,000, which exceeds the amount actually distributed.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-distribution-deduction -->

**Q10.** A complex trust has 2026 DNI of $20,000, all of it taxable income. The trustee distributes $32,000 to the beneficiary, including some principal. What is the trust's distribution deduction?

A. $12,000
B. $19,900
C. $20,000
D. $32,000

<!-- FORMAT: direct -->

### Answer key
**Q10: C** — Correct: of the 32,000 paid, 32,000 - 20,000 = 12,000 exceeds DNI and is a tax-free distribution of principal, so the deduction is capped at 32,000 - 12,000 = 20,000 [VERIFY: usc26_661 ((a))]. Why not the others: A deducts only the part of the payment that came out of principal; B subtracts the $100 exemption from DNI, although DNI is figured without the exemption; D deducts the whole payment even though the deduction cannot exceed DNI.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-distribution-deduction -->

**Q11.** A complex trust on the calendar year pays its beneficiary $4,000 on February 20, 2027. To treat that payment as a 2026 distribution, the trustee

A. amends the trust instrument before the year ends
B. files an extension request for the trust's return
C. waits for the beneficiary to report it on the beneficiary's own return
D. makes the 65-day election on the trust's 2026 return

<!-- FORMAT: incomplete -->

### Answer key
**Q11: D** — Correct: an amount paid within the first 65 days of a tax year may be treated as paid on the last day of the prior year if the fiduciary elects, and February 20 is within the first 65 days of 2027 [VERIFY: usc26_663 ((b))]. Why not the others: A confuses the election with a change in the trust terms, which the timing rule does not require; B extends only the time to file and does not move a distribution between years; C puts the choice with the beneficiary, but the election belongs to the fiduciary.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-distribution-deduction -->

**Q12.** A decedent's will leaves her nephew a specific bequest of $25,000 in cash. The executor pays it in one payment in 2026, a year in which the estate has $18,000 of DNI. How does the payment affect the estate's Form 1041?

A. It gives the estate an $18,000 deduction, capped at DNI
B. It carries out no DNI and yields no deduction
C. It gives the estate a $25,000 deduction for the full payment
D. It is a first-tier distribution taxed to the nephew

<!-- FORMAT: direct -->

### Answer key
**Q12: B** — Correct: a bequest of a specific sum of money paid at once or in no more than 3 installments is excluded from the distribution rules, so it is neither deducted by the estate nor taxed to the nephew [VERIFY: usc26_663 ((a)(1))]. Why not the others: A treats a specific cash bequest as a distribution that carries out DNI; C deducts a specific bequest and also ignores the DNI cap; D treats the bequest as income required to be distributed currently.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-distribution-deduction -->

**Q13.** A complex trust keeps all of its income in 2026 and has ordinary taxable income of $14,400, with no qualified dividends or capital gains. What is its regular income tax?

A. $2,994
B. $3,024
C. $3,291
D. $5,328

<!-- FORMAT: direct -->

### Answer key
**Q13: C** — Correct: the income is in the 35 percent bracket: 14,400 - 11,700 = 2,700, then 0.35 x 2,700 = 945, then 2,346 + 945 = 3,291 [VERIFY: rp_2025_32 (§4.01 Table 5)]. Why not the others: A stays in the 24 percent bracket: 14,400 - 3,300 = 11,100, then 0.24 x 11,100 = 2,664, then 330 + 2,664 = 2,994; B applies the flat corporate rate, 0.21 x 14,400 = 3,024, which trusts do not use; D applies the top 37 percent rate to every dollar, 0.37 x 14,400 = 5,328.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-fiduciary-taxpayers -->

**Q14.** A trust instrument directs the trustee to pay one-half of each year's gross income to a local food bank, a 501(c)(3) organization. In 2026 the trust pays the food bank $18,000 out of $36,000 of gross income. How much may the trust deduct for the payment?

A. $18,000, with no percentage limit
B. $10,800, the individual limit of 30 percent of income
C. Nothing, because a trust cannot deduct gifts to charity
D. $18,000 as a distribution deduction carrying out DNI

<!-- FORMAT: direct -->

### Answer key
**Q14: A** — Correct: an estate or trust deducts amounts of gross income paid for a charitable purpose under the governing instrument, without the percentage limits that apply to individuals [VERIFY: usc26_642 ((c)(1))]. Why not the others: B applies an individual's percentage limit that the fiduciary charitable deduction does not use; C ignores the fiduciary charitable deduction for payments directed by the instrument; D treats a charitable payment as a distribution, which the Code excludes from the distribution rules.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-fiduciary-deductions -->

**Q15.** A trust ends in 2026 with $7,000 more in deductions than gross income in its final year, not counting the exemption or any charitable deduction. That excess

A. is lost because the trust has no later year
B. goes to the beneficiaries taking the property
C. is carried back to the trust's prior two returns
D. passes to the grantor as a capital loss

<!-- FORMAT: incomplete -->

### Answer key
**Q15: B** — Correct: on termination, excess deductions of the final year, and any unused loss carryovers, are allowed to the beneficiaries succeeding to the property [VERIFY: usc26_642 ((h))]. Why not the others: A overlooks the rule that moves final-year excess deductions to the beneficiaries; C invents a carryback the termination rule does not provide; D sends the items to the grantor of a non-grantor trust and changes their character.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-fiduciary-deductions -->

**Q16.** During the grantor's life, all of the following are generally true of a revocable living trust **EXCEPT**:

A. The grantor reports its income on the grantor's own return
B. The grantor can take back the property
C. It pays tax at the compressed rates for trusts
D. Its deductions are claimed by the grantor

<!-- FORMAT: except -->

### Answer key
**Q16: C** — Correct: a revocable trust is a grantor trust, so its income is taxed to the grantor at the grantor's own rates, not to the trust at the 2026 trust rates [VERIFY: usc26_671]. Why not the others: A is true, because the grantor is treated as the owner of the trust; B is true by definition of a revocable trust; D is true, because deductions follow income to the owner of a grantor trust.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-trust-types -->

**Q17.** In figuring the distributable net income of a foreign trust, the trustee

A. excludes all income from sources outside the United States
B. includes its gross income from sources outside the United States
C. uses only the income actually paid to US beneficiaries
D. applies the treaty exemptions to its US-source income

<!-- FORMAT: incomplete -->

### Answer key
**Q17: B** — Correct: the DNI of a foreign trust includes foreign-source gross income, reduced by expenses allocable to it, and US-source income is figured without treaty exclusions [VERIFY: usc26_643 ((a)(6))]. Why not the others: A reverses the rule, which adds foreign-source income into DNI; C confuses DNI with the amount distributed; D applies treaty relief that the DNI rule for foreign trusts disregards.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-trust-types -->

**Q18.** A trust's instrument requires all income to be paid out each year. In 2026 the trustee pays out all the income and, with the beneficiaries' consent, also distributes $20,000 of principal for a medical bill. How is the trust treated for 2026?

A. As a simple trust, with a $300 deduction in place of an exemption
B. As a simple trust this year and a complex trust from 2027
C. As a grantor trust, because the beneficiaries consented
D. As a complex trust, with a $100 deduction in place of an exemption

<!-- FORMAT: direct -->

### Answer key
**Q18: D** — Correct: the simple-trust rule does not apply in a year in which amounts other than current income are distributed, so the trust is complex for 2026 [VERIFY: usc26_651 ((a))] and deducts $100 [VERIFY: usc26_642 ((b)(2)(A))]. Why not the others: A ignores the principal distribution that ends simple-trust status for the year; B applies the change to the following year instead of the year of the principal distribution; C treats beneficiary consent as a retained grantor power.

<!-- TAG: d3 | OUTLINE: 3.1 | TEACH: ch12-trust-types -->

## Income versus principal: allocating receipts and expenses (3.2) {#ch12-corpus-vs-income}

Every receipt and every expense of a trust lands either in income or in principal. The trust instrument controls first, and state law fills the gaps. The allocation matters for two reasons: it decides what the income beneficiary must be paid, and it decides which items stay in the trust to be taxed there.

Common allocations under most instruments:

- **To income:** interest, ordinary dividends, net rents and other regular investment returns.
- **To principal:** proceeds from selling trust assets and the gains on those sales, and extraordinary or liquidating distributions on stock the trust owns.
- **Split or as directed:** trustee fees and other administration costs; many instruments charge part to each.

**Worked example.** A simple trust earns $24,000 of interest and pays a $4,000 trustee fee that the instrument charges half to income and half to principal. The share charged to income is 4,000 / 2 = 2,000, so fiduciary accounting income is 24,000 - 2,000 = 22,000. That $22,000 is what the income beneficiary must receive. The tax deduction for the fee is still the full $4,000, because the trust paid it, whichever account it was charged to.

**Capital gains and the remainder beneficiary.** A gain that the instrument adds to principal and that the trustee does not distribute stays out of DNI, so the trust itself pays tax on it [VERIFY: usc26_643 ((a)(3))]. The remainder beneficiaries benefit later, when they receive the principal.

## The tier system and character on Schedule K-1 (3.2) {#ch12-k1-character}

**Tiers.** When a complex trust or an estate makes more than one kind of distribution, DNI is shared in two tiers [VERIFY: usc26_662 ((a)(1)-(2))]:

- **First tier:** income that must be distributed currently. These beneficiaries take DNI first, in proportion to the income each must receive.
- **Second tier:** every other amount paid, credited or required to be distributed, such as discretionary payments and principal. These beneficiaries share whatever DNI the first tier did not use, in proportion to the amounts they received.

**Worked example.** A complex trust has DNI of $36,000. It must pay its income beneficiary $16,000, and the trustee also makes discretionary payments of $15,000 to one grandchild and $5,000 to another. The first tier uses $16,000, leaving 36,000 - 16,000 = 20,000. The second-tier payments total 15,000 + 5,000 = 20,000, which exactly uses the rest, so each grandchild includes the full amount received. Had the remaining DNI been smaller, each second-tier beneficiary would include a proportionate share of it.

**Character.** A distribution keeps the character it had in the trust. It is treated as made up of the same proportion of each class of income that makes up DNI, unless the instrument specifically allocates different classes to different beneficiaries [VERIFY: usc26_662 ((b))] [VERIFY: usc26_652 ((b))]. Tax-exempt interest stays tax-exempt to the beneficiary, and qualified dividends stay qualified dividends.

**Schedule K-1 (Form 1041).** The fiduciary gives each beneficiary a Schedule K-1 (Form 1041) showing that beneficiary's share of each type of income, any final-year deductions and carryovers, and the credits that pass through. The beneficiary reports those items on the beneficiary's own return.

**Timing.** A beneficiary includes the trust's items in the beneficiary's tax year in which the trust's tax year ends [VERIFY: usc26_662 ((c))]. For example, an estate with a fiscal year ending January 31, 2027 passes its income to a calendar-year beneficiary for the beneficiary's 2027 return.

## Filing Form 1041: who files, when, and penalties (3.2) {#ch12-1041-filing}

**Who must file.** The fiduciary files Form 1041 for 2026 when any of these is true [VERIFY: usc26_6012 ((a)(3)-(5))]:

- an estate has gross income of $600 or more for the year;
- a trust has any taxable income, or gross income of $600 or more even if its taxable income is zero;
- the estate or trust has a beneficiary who is a nonresident alien, whatever its income.

**Tax year.** A trust must use the calendar year; exempt trusts and certain charitable trusts are excepted [VERIFY: usc26_644 ((a)-(b))]. An estate may choose a fiscal year, which often lets the executor defer when beneficiaries report income. The executor of an estate and the trustee of a qualified revocable trust (a trust the decedent could revoke) can jointly elect to treat the trust as part of the estate, so it may use the estate's fiscal year and file one return. The election is due by the due date, with extensions, of the estate's first Form 1041, cannot be revoked, and generally lasts until 2 years after death when no estate tax return is required [VERIFY: usc26_645 ((b)(2), (c))].

**Due date.** Form 1041 must be filed by the 15th day of the fourth month after year-end [VERIFY: usc26_6072 ((a))]. A calendar-year 2026 return is due April 15, 2027. An estate whose fiscal year ends July 31, 2026 files by November 15, 2026. Form 7004 gives an automatic extension of time to file, not to pay; check the current instructions for its length.

**Estimated tax.** Trusts generally pay estimated tax as individuals do. An estate, and a grantor's revocable trust that receives the residue of the estate, is excused for each tax year that ends less than 2 years after the death [VERIFY: usc26_6654 ((l)(2))]. The breathing room fits the executor's first two years of collecting assets and settling debts.

**Penalties.** A late Form 1041 draws an addition of 5 percent of the net tax due for each month or part of a month, up to 25 percent [VERIFY: usc26_6651 ((a)(1))]. Late payment draws 0.5 percent a month or part of a month, also up to 25 percent [VERIFY: usc26_6651 ((a)(2))]. For any month in which both apply, the late-filing addition is reduced by the late-payment addition [VERIFY: usc26_6651 ((c)(1))]. **Worked example:** a trust owes $5,000 that it has not paid and files its return 1 month and 12 days late, which counts as 2 months. The late-filing rate is 0.05 x 2 = 0.1, or 0.1 x 5,000 = 500. The late-payment amount is 0.005 x 2 = 0.01, or 0.01 x 5,000 = 50. The late-filing addition after the reduction is 500 - 50 = 450, and the total of both is 450 + 50 = 500.

### Practice set: allocations, Schedule K-1 and filing Form 1041 (Q19-Q32)

**Q19.** All of the following fiduciary taxpayers must use the calendar year as their tax year **EXCEPT**:

A. a complex trust created under a will
B. a simple trust created during the grantor's life
C. a qualified disability trust
D. a decedent's estate

<!-- FORMAT: except -->

### Answer key
**Q19: D** — Correct: a trust must use the calendar year, apart from exempt and certain charitable trusts [VERIFY: usc26_644 ((a)-(b))], while an estate may choose a fiscal year on its first return. Why not the others: A is a trust, so it must use the calendar year; B is a trust, so it must use the calendar year; C is a trust, so the larger exemption does not change the calendar-year rule.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-1041-filing -->

**Q20.** The executor of an estate and the trustee of the decedent's revocable trust want the trust treated as part of the estate. The election to do so

A. is due by the due date, with extensions, of the estate's first return
B. may be made in any later year while the estate remains open
C. may be revoked once the probate court closes the estate
D. is made by the beneficiaries on their own returns

<!-- FORMAT: incomplete -->

### Answer key
**Q20: A** — Correct: the election is made by both fiduciaries no later than the due date, including extensions, of the estate's first income tax return, and once made it cannot be revoked [VERIFY: usc26_645 ((c))]. Why not the others: B ignores the deadline tied to the estate's first return; C treats an irrevocable election as revocable; D gives the choice to the beneficiaries instead of the executor and trustee.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-1041-filing -->

**Q21.** Each of the following must file Form 1041 for 2026 **EXCEPT**:

A. a trust with gross income of $700 and no taxable income
B. a trust with gross income of $400 and taxable income of $20
C. an estate with gross income of $200 and a nonresident alien beneficiary
D. an estate with gross income of $540

<!-- FORMAT: except -->

### Answer key
**Q21: D** — Correct: an estate files when its gross income is $600 or more or it has a nonresident alien beneficiary, and a trust files when it has any taxable income or gross income of $600 or more [VERIFY: usc26_6012 ((a)(3)-(5))]. An estate with $540 of gross income and no nonresident alien beneficiary is under every test. Why not the others: A files, since $700 of gross income meets the trust test even with zero taxable income; B files, since a trust with even a small amount of taxable income is required to; C files, since a nonresident alien beneficiary triggers the return at any income level.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-1041-filing -->

**Q22.** An executor chose a fiscal year ending September 30, 2026, for the estate and requests no extension. By what date must the estate's Form 1041 for that year be filed?

A. December 15, 2026
B. January 15, 2027
C. February 15, 2027
D. March 15, 2027

<!-- FORMAT: direct -->

### Answer key
**Q22: B** — Correct: Form 1041 must be filed by the 15th day of the fourth month after year-end [VERIFY: usc26_6072 ((a))], and the fourth month after September is January. Why not the others: A counts only three months after the year ends, which is the partnership rule; C counts five months, which is the rule for exempt organizations; D borrows the March 15 date that calendar-year partnerships and S corporations use.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-1041-filing -->

**Q23.** A client died on March 10, 2025. Her estate uses a fiscal year ending February 28. Must the estate make estimated tax payments for its tax year ending February 28, 2027?

A. Yes, because estates pay estimated tax like trusts
B. Yes, because the relief covers only the estate's first tax year
C. No, because estates never pay estimated tax
D. No, because that year ends less than 2 years after the death

<!-- FORMAT: direct -->

### Answer key
**Q23: D** — Correct: an estate owes no estimated tax for a tax year that ends less than 2 years after the death [VERIFY: usc26_6654 ((l)(2))], and February 28, 2027 is before March 10, 2027. Why not the others: A ignores the two-year relief for estates; B shortens a relief period that runs to 2 years after death; C turns a two-year relief into a permanent exemption.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-1041-filing -->

**Q24.** A calendar-year trust owes $6,000 of 2026 tax and pays none of it when due. It files its 2026 return 2 months and 10 days late and pays the tax with the return. What is the late-filing addition after the reduction for the late-payment addition?

A. $600
B. $810
C. $900
D. $1,500

<!-- FORMAT: direct -->

### Answer key
**Q24: B** — Correct: the late period counts as 3 months, so the late-filing rate is 0.05 x 3 = 0.15, or 0.15 x 6,000 = 900. The late-payment addition is 0.005 x 3 = 0.015, or 0.015 x 6,000 = 90, and the late-filing addition is reduced by it, so 900 - 90 = 810 [VERIFY: usc26_6651 ((a)(1)-(2), (c)(1))]. Why not the others: A drops the part month and skips the reduction, 0.05 x 2 = 0.1, then 0.1 x 6,000 = 600; C skips the reduction for the late-payment addition for the same months; D applies the 25 percent maximum, which takes 5 months to reach.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-1041-filing -->

**Q25.** A complex trust has 2026 DNI of $30,000. It must pay its income beneficiary $18,000, and the trustee also makes discretionary payments of $20,000 to one grandchild and $10,000 to another. How much must the grandchild who received $20,000 include in income?

A. $8,000
B. $12,000
C. $12,500
D. $20,000

<!-- FORMAT: direct -->

### Answer key
**Q25: A** — Correct: the first tier uses 18,000 of DNI, leaving 30,000 - 18,000 = 12,000. Second-tier payments total 20,000 + 10,000 = 30,000, and 12,000 / 30,000 = 0.4, so 0.4 x 20,000 = 8,000 is this grandchild's taxable share [VERIFY: usc26_662 ((a)(2))]. Why not the others: B hands this grandchild the whole of the DNI left after the first tier; C ignores the tiers and prorates DNI over all payments: 18,000 + 20,000 + 10,000 = 48,000, then 30,000 / 48,000 = 0.625, then 0.625 x 20,000 = 12,500; D taxes the full payment without the DNI cap.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-k1-character -->

**Q26.** A trust's 2026 DNI of $50,000 consists of $35,000 of taxable interest and $15,000 of qualified dividends, and the instrument does not assign classes of income to particular beneficiaries. The trustee pays $20,000 to the only beneficiary. How much interest income belongs on that beneficiary's Schedule K-1 (Form 1041)?

A. $6,000
B. $10,000
C. $14,000
D. $20,000

<!-- FORMAT: direct -->

### Answer key
**Q26: C** — Correct: each class of income is carried out in proportion to its share of DNI, and the payment is 20,000 / 50,000 = 0.4 of DNI, so the interest carried out is 0.4 x 35,000 = 14,000 [VERIFY: usc26_662 ((b))]. Why not the others: A reports the qualified-dividend share, 0.4 x 15,000 = 6,000, in place of the interest share; B splits the payment half and half between the two classes instead of by their weight in DNI; D labels the whole payment as interest and forgets the dividends inside DNI.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-k1-character -->

**Q27.** When a trust distributes income that includes municipal bond interest, the part of the distribution allocable to that interest is reported to the beneficiary as

A. ordinary income, since distributions lose their character
B. tax-exempt interest, keeping its character
C. a return of principal
D. taxable interest, since exemption ends at the trust

<!-- FORMAT: incomplete -->

### Answer key
**Q27: B** — Correct: amounts distributed keep the character they had in the trust, in proportion to the classes of income in DNI [VERIFY: usc26_662 ((b))]. Why not the others: A ignores the rule that distributions keep their character; C confuses income in DNI with a distribution of principal; D taxes an item the trust passed through as tax-exempt.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-k1-character -->

**Q28.** A complex trust's instrument adds capital gains to principal. In 2026 the trustee sells stock for a $15,000 gain and distributes only the year's interest to the income beneficiary. Who is taxed on the gain?

A. The income beneficiary, because the trust sold the stock in 2026
B. The trust, because the gain stays in principal and out of DNI
C. The remainder beneficiaries, in the year of sale
D. No one until the principal is distributed

<!-- FORMAT: direct -->

### Answer key
**Q28: B** — Correct: capital gains allocated to principal and not paid, credited or required to be distributed are left out of DNI [VERIFY: usc26_643 ((a)(3))], so the trust reports and pays tax on the gain. Why not the others: A treats a principal gain as income the beneficiary must receive; C taxes beneficiaries who receive nothing until the trust ends; D defers tax that the trust owes in the year of the sale.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-corpus-vs-income -->

**Q29.** Under a typical trust instrument and state law, all of the following receipts are allocated to income **EXCEPT**:

A. interest on a savings account
B. ordinary cash dividends on stock
C. net rent from a leased storefront
D. proceeds from selling a rental building

<!-- FORMAT: except -->

### Answer key
**Q29: D** — Correct: regular returns such as interest, ordinary dividends and net rents belong to income, while proceeds and gains from selling trust assets are added to principal [VERIFY: usc26_643 ((b))]. Why not the others: A is a regular investment return that belongs to income; B is a regular investment return that belongs to income; C is a regular return that belongs to income.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-corpus-vs-income -->

**Q30.** An estate's fiscal year ends January 31, 2027. Its sole beneficiary is a calendar-year individual. In which year does the beneficiary report the income the estate distributed during that fiscal year?

A. 2025
B. 2026
C. 2027
D. 2028

<!-- FORMAT: direct -->

### Answer key
**Q30: C** — Correct: a beneficiary includes amounts for the estate's tax year that ends within or with the beneficiary's tax year [VERIFY: usc26_662 ((c))], and January 31, 2027 falls in the beneficiary's 2027 year. Why not the others: A reaches back before the estate's fiscal year began; B uses the year in which most payments were made instead of the year the estate's tax year ends; D pushes the income a year past the beneficiary year in which the estate's year ends.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-k1-character -->

**Q31.** A simple trust earns $24,000 of interest in 2026 and pays a $4,000 trustee fee. The instrument charges half of the fee to income and half to principal. What fiduciary accounting income must the trustee distribute?

A. $20,000
B. $21,700
C. $22,000
D. $24,000

<!-- FORMAT: direct -->

### Answer key
**Q31: C** — Correct: the share charged to income is 4,000 / 2 = 2,000, so accounting income is 24,000 - 2,000 = 22,000 [VERIFY: usc26_643 ((b))]. Why not the others: A charges the whole fee to income although half goes to principal; B also subtracts the $300 exemption, which is a tax item and not an accounting charge; D charges none of the fee to income.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-corpus-vs-income -->

**Q32.** When an estate's required income distributions and its discretionary distributions together exceed its DNI, DNI is shared

A. equally among all beneficiaries, whatever they received
B. in proportion to every distribution, with no priority
C. first by the beneficiaries who received principal
D. first to required income, then pro rata among the rest

<!-- FORMAT: incomplete -->

### Answer key
**Q32: D** — Correct: income required to be distributed currently takes DNI first, and other amounts share the DNI that remains in proportion to the amounts paid [VERIFY: usc26_662 ((a)(1)-(2))]. Why not the others: A ignores both the tiers and the amounts received; B skips the first-tier priority for required income; C reverses the order of the two tiers.

<!-- TAG: d3 | OUTLINE: 3.2 | TEACH: ch12-k1-character -->

## Qualifying for exemption under section 501(c) (3.3) {#ch12-501c-qualification}

Section 501(a) exempts from income tax the organizations listed in section 501(c), each defined by its purpose. The ones the exam names most often:

- **501(c)(3):** charities and groups with religious, educational, scientific or literary aims, plus groups that test for public safety, foster amateur sports competition or prevent cruelty to children or animals.
- **501(c)(4):** civic leagues and social welfare organizations.
- **501(c)(5):** labor, agricultural and horticultural organizations.
- **501(c)(6):** trade associations and other business leagues, such as a chamber of commerce or a local board of realtors.
- **501(c)(7):** social and recreational clubs.

**The 501(c)(3) conditions.** A charity must meet all of these [VERIFY: usc26_501 ((c)(3))]:

1. It is **organized and operated exclusively** for one or more exempt purposes.
2. **No private inurement:** none of its net earnings benefit a private shareholder or individual.
3. **Limited lobbying:** no substantial part of its activity is attempting to influence legislation.
4. **No campaigning:** it does not participate or intervene in any political campaign for or against a candidate for public office. This last rule is absolute; there is no "insubstantial" allowance.

**Public charity or private foundation.** Every 501(c)(3) organization is a private foundation unless it falls in a section 509(a) group: churches, schools, hospitals and organizations that receive broad public support, supporting organizations tied to such charities, and certain testing organizations [VERIFY: usc26_509 ((a))]. A charity funded mostly by one family or one company is typically a private foundation. A 501(c)(3) organization is also presumed to be a private foundation unless it notifies the IRS that it is not [VERIFY: usc26_508 ((b))]. The distinction matters because private foundations face extra excise taxes and file a different annual return.

## Applying for recognition: Forms 1023 and 1024 (3.3) {#ch12-exemption-application}

**The notice rule for charities.** An organization formed after October 9, 1969 is not treated as a 501(c)(3) organization unless it notifies the IRS that it is applying for recognition, and it is not treated as one for any period before a late notice [VERIFY: usc26_508 ((a))]. The notice is the application: Form 1023, or the shorter Form 1023-EZ for small organizations that meet its eligibility test (check the current instructions for the dollar limits). Pub 557 explains that both are filed electronically with a user fee, and that a charity that applies within the time the regulations allow receives recognition back to the date it was formed.

**Who need not apply.** Churches, their integrated auxiliaries and conventions or associations of churches are excused, and so is a charity that is not a private foundation and whose gross receipts are normally not more than $5,000 a year [VERIFY: usc26_508 ((c)(1))]. They may still apply, and many do, so that donors can confirm their status.

**Other 501(c) organizations.** Most organizations seeking exemption under a paragraph other than 501(c)(3), such as a 501(c)(6) trade association or a 501(c)(7) social club, apply on Form 1024, filed electronically. Pub 557 directs 501(c)(4) social welfare organizations to Form 1024-A.

## Annual returns and penalties: the Form 990 series (3.3) {#ch12-form-990}

**Who files.** Every exempt organization files an annual information return unless an exception applies [VERIFY: usc26_6033 ((a)(1))]. Churches, their integrated auxiliaries and conventions or associations of churches are excused by statute [VERIFY: usc26_6033 ((a)(3)(A))]. The return depends on the organization:

- **Form 990:** the full return for larger organizations.
- **Form 990-EZ:** a shorter return for mid-sized organizations.
- **Form 990-N:** an electronic notice for the smallest organizations.
- **Form 990-PF:** every private foundation, whatever its size.
- **Form 990-T:** the separate return that reports unrelated business income and the tax on it.

The gross-receipts and asset limits that decide between Forms 990, 990-EZ and 990-N are set administratively and change; check the current Form 990 instructions rather than memorizing a number.

**Due date.** An exempt organization's return is due on the 15th day of the fifth month after its year ends [VERIFY: usc26_6072 ((e))]. A calendar-year 2026 return is due May 15, 2027; a year ending June 30, 2026 is due November 15, 2026. Form 8868 requests an automatic extension; check the current instructions for its length.

**Automatic revocation.** An organization that fails to file a required return or notice for 3 consecutive years loses its exemption automatically on the due date of the third return [VERIFY: usc26_6033 ((j)(1))]. It must apply again to be reinstated, and the IRS publishes a list of revoked organizations.

**Late-filing penalty.** For returns required to be filed in 2027 (that is, most 2026 returns), an organization that files late owes $25 a day, up to the lesser of $13,000 or 5 percent of its gross receipts for the year. An organization whose gross receipts exceed $1,339,500 owes $130 a day, up to $66,500 [VERIFY: rp_2025_32 (§4.53)]. Lateness is counted from the due date including any extension [VERIFY: usc26_6652 ((c)(1)(A))]. A separate penalty of $10 a day, up to $6,500, falls on a responsible manager who does not file after the IRS demands the return [VERIFY: rp_2025_32 (§4.53)]. **Worked example:** an organization with gross receipts of $160,000 files 80 days late. The daily amount is 80 x 25 = 2,000. The cap is the lesser of $13,000 and 0.05 x 160,000 = 8,000, so the cap is $8,000, and the penalty is $2,000 because it is under the cap.

## Unrelated business taxable income (3.3) {#ch12-ubti}

An exempt organization pays regular income tax on its unrelated business taxable income (UBTI). The tax exists so that a charity running an ordinary commercial business does not undercut taxable competitors.

**The three-part test.** Income is from an unrelated trade or business when the activity is (1) a trade or business, (2) regularly carried on, and (3) not substantially related to the organization's exempt purpose; the organization's need for money, or its use of the profits for its mission, does not make an activity related [VERIFY: usc26_513 ((a))]. A once-a-year fundraiser is usually not "regularly carried on"; a year-round commercial operation is.

**Three statutory exceptions** [VERIFY: usc26_513 ((a)(1)-(3))]:

- a business in which substantially all the work is done by unpaid volunteers;
- for a 501(c)(3) organization, a business run mainly as a convenience to its members, students, patients, officers or employees (such as a hospital's cafeteria for staff and patients);
- selling merchandise substantially all of which was donated, such as a charity's thrift shop.

**Passive income excluded.** Dividends, interest, annuities and royalties are excluded from UBTI, with their related deductions [VERIFY: usc26_512 ((b)(1)-(2))]. Rents from real property are excluded, along with rent from personal property leased with the real property when that rent is incidental. If more than 50 percent of the rent under a lease is for the personal property, the personal-property rent is not excluded [VERIFY: usc26_512 ((b)(3))]. (Income from debt-financed property can come back into UBTI under separate rules not covered here.)

**Computing UBTI.** Each unrelated trade or business is computed separately, a loss in one cannot reduce the income of another, and each business's UBTI is not less than zero [VERIFY: usc26_512 ((a)(6))]. The organization then subtracts a specific deduction of $1,000 from the total [VERIFY: usc26_512 ((b)(12))].

**The tax and the return.** An exempt corporation pays tax on UBTI at the corporate rate in section 11, a flat 21 percent [VERIFY: usc26_511 ((a)(1))] [VERIFY: usc26_11 ((b))]. An exempt trust instead pays at the rates for trusts [VERIFY: usc26_511 ((b))]. UBTI and the tax are reported on Form 990-T, which is due on the 15th day of the fifth month after the year ends for an exempt corporation [VERIFY: usc26_6072 ((e))].

**Worked example.** A museum runs two unrelated businesses in 2026: a commercial parking garage open to the public, with net income of $42,000, and a catering service, with a net loss of $9,000. The garage's UBTI is $42,000 and the catering service's is zero, not a loss. Total UBTI is 42,000 - 1,000 = 41,000 after the specific deduction, and the tax is 0.21 x 41,000 = 8,610, or $8,610.

### Practice set: exempt organizations and unrelated business income (Q33-Q52)

**Q33.** To qualify under section 501(c)(3), an organization must meet all of the following conditions **EXCEPT**:

A. None of its net earnings benefit a private individual
B. It does not intervene in any candidate's political campaign
C. It gets one-third of its support from the public
D. It is organized and operated exclusively for exempt purposes

<!-- FORMAT: except -->

### Answer key
**Q33: C** — Correct: a 501(c)(3) organization must be organized and operated exclusively for exempt purposes, avoid private inurement, keep lobbying insubstantial and stay out of political campaigns [VERIFY: usc26_501 ((c)(3))]. Public support affects whether it is a public charity or a private foundation, not whether it is exempt [VERIFY: usc26_509 ((a))]. Why not the others: A is a required condition, the bar on private inurement; B is a required condition and is absolute; D is the basic organizational and operational requirement.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-501c-qualification -->

**Q34.** A 501(c)(3) literacy charity's board publishes a newsletter article in October 2026 urging readers to vote for a named candidate for governor. How does the Code treat this activity?

A. It is allowed if campaign activity is insubstantial
B. It is allowed because a newsletter is educational
C. It violates the absolute bar on campaign intervention
D. It counts only toward the limit on lobbying

<!-- FORMAT: direct -->

### Answer key
**Q34: C** — Correct: a 501(c)(3) organization may not participate or intervene, including by publishing statements, in any campaign for or against a candidate for public office, and there is no allowance for a small amount [VERIFY: usc26_501 ((c)(3))]. Why not the others: A applies the substantial-part test that governs lobbying, not campaign activity; B treats a candidate endorsement as an educational activity; D confuses intervening in a campaign with attempting to influence legislation.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-501c-qualification -->

**Q35.** A not-for-profit association of independent hardware retailers works to improve business conditions in that trade. No earnings benefit any member. Under which paragraph of section 501(c) is it most likely exempt?

A. Section 501(c)(3), as a charitable organization
B. Section 501(c)(6), as a business league
C. Section 501(c)(4), as a social welfare organization
D. Section 501(c)(7), as a social club

<!-- FORMAT: direct -->

### Answer key
**Q35: B** — Correct: business leagues, chambers of commerce and similar trade associations that are not organized for profit and have no private inurement are described in section 501(c)(6) [VERIFY: usc26_501 ((c)(6))]. Why not the others: A treats a trade association that serves its members' business interests as a charity; C places a group that serves one line of business in the social welfare category; D treats a business group as one organized for pleasure and recreation.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-501c-qualification -->

**Q36.** A newly formed country club organized for its members' recreation, seeking recognition under section 501(c)(7), applies on

A. Form 1023
B. Form 990-T
C. Form 1024
D. Form 1041

<!-- FORMAT: incomplete -->

### Answer key
**Q36: C** — Correct: organizations seeking exemption under a paragraph other than 501(c)(3), such as a 501(c)(7) social club, generally apply on Form 1024, filed electronically [VERIFY: p557 (Form 1024)]. Why not the others: A is the application for 501(c)(3) organizations; B reports unrelated business income and is not an application; D is the income tax return of an estate or trust.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-exemption-application -->

**Q37.** Which of the following new organizations must notify the IRS by applying for recognition in order to be treated as a 501(c)(3) organization?

A. A newly formed church
B. The integrated auxiliary of a church
C. A garden charity whose receipts are normally about $3,000
D. A food bank that expects about $90,000 of gifts a year

<!-- FORMAT: direct -->

### Answer key
**Q37: D** — Correct: an organization formed after October 9, 1969 must give notice to be treated as a 501(c)(3) organization [VERIFY: usc26_508 ((a))], and the exceptions cover churches and their integrated auxiliaries and charities that are not private foundations with gross receipts normally of not more than $5,000 [VERIFY: usc26_508 ((c)(1))]. Why not the others: A is excused from the notice rule as a church; B is excused from the notice rule along with the church; C is a small charity excused because its gross receipts are normally not more than $5,000.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-exemption-application -->

**Q38.** A 501(c)(3) organization that never notifies the IRS that it is not a private foundation is

A. presumed to be a public charity
B. treated as a social welfare organization
C. presumed to be a private foundation
D. treated as taxable until it reapplies

<!-- FORMAT: incomplete -->

### Answer key
**Q38: C** — Correct: a 501(c)(3) organization is presumed to be a private foundation unless it notifies the IRS that it is not one [VERIFY: usc26_508 ((b))]. Why not the others: A reverses the statutory presumption; B moves the organization into another paragraph of section 501(c); D confuses the private foundation presumption with loss of exemption.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-501c-qualification -->

**Q39.** A 501(c)(3) organization is funded entirely by gifts from one family. It is not a church, school, hospital or supporting organization, and its assets are small. Which annual return does it file for 2026?

A. Form 990-PF
B. Form 990-N
C. Form 990-EZ
D. Form 990-T

<!-- FORMAT: direct -->

### Answer key
**Q39: A** — Correct: a 501(c)(3) organization that is not in a section 509(a) group is a private foundation [VERIFY: usc26_509 ((a))], and every private foundation files Form 990-PF whatever its size [VERIFY: i990 (Who Must File)]. Why not the others: B is a notice for small organizations that are not private foundations; C is a short return for mid-sized organizations that are not private foundations; D reports only unrelated business income.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-form-990 -->

**Q40.** An exempt organization's tax year ends June 30, 2026. Without an extension, when is its annual information return due?

A. September 15, 2026
B. October 15, 2026
C. November 15, 2026
D. May 15, 2027

<!-- FORMAT: direct -->

### Answer key
**Q40: C** — Correct: an exempt organization's return is due on the 15th day of the fifth month after its year ends [VERIFY: usc26_6072 ((e))], and the fifth month after June is November. Why not the others: A counts three months, the rule for partnerships and S corporations; B counts four months, the rule for individuals, estates and trusts; D applies the calendar-year due date to a fiscal-year organization.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-form-990 -->

**Q41.** An exempt organization that fails to file a required annual return or notice for three consecutive years

A. is treated as having its exemption revoked
B. pays a penalty but keeps its exemption
C. loses exemption only after an audit and hearing
D. is converted to a private foundation

<!-- FORMAT: incomplete -->

### Answer key
**Q41: A** — Correct: exempt status is treated as revoked automatically, on and after the due date of the third return or notice not filed [VERIFY: usc26_6033 ((j)(1))]. Why not the others: B leaves out the automatic revocation; C requires an exam step the automatic rule does not need; D confuses revocation with the private foundation presumption.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-form-990 -->

**Q42.** An exempt organization with 2026 gross receipts of $200,000 files its 2026 Form 990 (due in 2027) 160 days late without reasonable cause. What is the late-filing penalty?

A. $4,000
B. $10,000
C. $13,000
D. $20,800

<!-- FORMAT: direct -->

### Answer key
**Q42: A** — Correct: the daily amount is 160 x 25 = 4,000, and the cap is the lesser of $13,000 or 0.05 x 200,000 = 10,000, so the full 4,000 applies [VERIFY: rp_2025_32 (§4.53)]. Why not the others: B charges the 5 percent of gross receipts cap instead of the smaller daily total; C charges the dollar cap instead of the smaller daily total; D uses the $130 daily amount, 160 x 130 = 20,800, which applies only when gross receipts exceed $1,339,500.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-form-990 -->

**Q43.** A small charity reported gross receipts of $100,000 for 2026. Its Form 990 for that year, which had to be filed in 2027, reached the IRS 280 days after the due date, and the charity cannot show reasonable cause. How much does the charity owe for filing late?

A. $2,800
B. $5,000
C. $7,000
D. $13,000

<!-- FORMAT: direct -->

### Answer key
**Q43: B** — Correct: the daily total would be 280 x 25 = 7,000, but the cap is the lesser of $13,000 or 0.05 x 100,000 = 5,000, so the penalty is 5,000 [VERIFY: rp_2025_32 (§4.53)]. Why not the others: A uses the $10 daily amount for managers, 280 x 10 = 2,800; C ignores the 5 percent of gross receipts cap; D uses the dollar cap although 5 percent of gross receipts is lower.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-form-990 -->

**Q44.** An exempt organization with 2026 gross receipts of $2,400,000 obtains a valid extension for its 2026 Form 990. It files the return 120 days after the extended due date, which is 200 days after the original due date, and has no reasonable cause. What is the late-filing penalty?

A. $6,500
B. $13,000
C. $15,600
D. $26,000

<!-- FORMAT: direct -->

### Answer key
**Q44: C** — Correct: gross receipts exceed $1,339,500, so the daily amount is $130, and lateness is counted from the extended due date, so 120 x 130 = 15,600, under the $66,500 cap [VERIFY: rp_2025_32 (§4.53)] [VERIFY: usc26_6652 ((c)(1)(A))]. Why not the others: A uses the $6,500 maximum that applies to a responsible manager, not to the organization; B uses the cap for organizations with gross receipts of $1,339,500 or less; D counts from the original due date, 200 x 130 = 26,000, although the extension was valid.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-form-990 -->

**Q45.** All of the following exempt organizations must file an annual Form 990-series return or notice **EXCEPT**:

A. a church
B. a private foundation with $8,000 of assets
C. a 501(c)(6) trade association
D. a 501(c)(7) social club

<!-- FORMAT: except -->

### Answer key
**Q45: A** — Correct: churches, their integrated auxiliaries and conventions or associations of churches are excused from the annual return requirement by statute [VERIFY: usc26_6033 ((a)(3)(A))]. Why not the others: B must file Form 990-PF whatever its size; C has no statutory exception from the annual return; D has no statutory exception from the annual return.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-form-990 -->

**Q46.** An exempt organization reports its unrelated business taxable income and the tax on it on

A. Form 990-PF
B. Form 1120
C. Form 1024
D. Form 990-T

<!-- FORMAT: incomplete -->

### Answer key
**Q46: D** — Correct: UBTI and the tax on it are reported on Form 990-T, separately from the annual information return [VERIFY: i990 (Who Must File)]. Why not the others: A is the annual return of a private foundation; B is the return of a taxable domestic corporation; C is an application for exemption.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-ubti -->

**Q47.** Which activity of a 501(c)(3) animal shelter most likely produces unrelated business taxable income?

A. A car wash open to the public year-round, run by paid staff
B. A thrift shop selling clothing donated by supporters
C. A yearly bake sale staffed entirely by volunteers
D. Dividends on stocks the shelter holds

<!-- FORMAT: direct -->

### Answer key
**Q47: A** — Correct: an activity that is a trade or business, regularly carried on and not substantially related to the exempt purpose is an unrelated trade or business, and using the profits for the mission does not change that [VERIFY: usc26_513 ((a))]. Why not the others: B falls in the exception for selling donated merchandise; C is neither regularly carried on nor outside the volunteer-labor exception; D is passive investment income excluded from UBTI.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-ubti -->

**Q48.** All of the following are excluded in figuring an exempt organization's unrelated business taxable income **EXCEPT**:

A. rent under a lease in which 70 percent of the rent is for equipment
B. royalties from licensing the organization's name
C. interest on a certificate of deposit
D. rent from leasing office space in its building

<!-- FORMAT: except -->

### Answer key
**Q48: A** — Correct: rents from personal property leased with real property are excluded only when incidental, and the exclusion is lost when more than 50 percent of the rent is for the personal property [VERIFY: usc26_512 ((b)(3))]. Dividends, interest and royalties are excluded [VERIFY: usc26_512 ((b)(1)-(2))]. Why not the others: B are excluded with their related deductions; C is excluded passive income; D is rent from real property, which is excluded.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-ubti -->

**Q49.** An exempt hospital runs two unrelated businesses in 2026: a public fitness center with net income of $30,000 and a print shop with a net loss of $12,000. What is its unrelated business taxable income after the specific deduction?

A. $17,000
B. $18,000
C. $29,000
D. $30,000

<!-- FORMAT: direct -->

### Answer key
**Q49: C** — Correct: each business is computed separately and a loss business counts as zero, so the total is 30,000, and after the specific deduction it is 30,000 - 1,000 = 29,000 [VERIFY: usc26_512 ((a)(6), (b)(12))]. Why not the others: A nets the loss against the other business: 30,000 - 12,000 = 18,000, then 18,000 - 1,000 = 17,000; B nets the loss and also skips the specific deduction; D skips the $1,000 specific deduction.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-ubti -->

**Q50.** An exempt organization formed as a corporation has $49,000 of net income from one unrelated business in 2026, before the specific deduction. What is its tax on unrelated business taxable income?

A. $10,080
B. $10,290
C. $15,691
D. $17,760

<!-- FORMAT: direct -->

### Answer key
**Q50: A** — Correct: UBTI is 49,000 - 1,000 = 48,000, and an exempt corporation pays the section 11 rate, so 0.21 x 48,000 = 10,080 [VERIFY: usc26_511 ((a)(1))] [VERIFY: usc26_11 ((b))]. Why not the others: B skips the specific deduction, 0.21 x 49,000 = 10,290; C uses the trust schedule: 48,000 - 16,000 = 32,000, then 0.37 x 32,000 = 11,840, then 3,851 + 11,840 = 15,691; D applies a flat 37 percent, 0.37 x 48,000 = 17,760.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-ubti -->

**Q51.** A charitable organization formed as a trust, rather than a corporation, pays tax on its unrelated business taxable income

A. at the flat corporate rate of 21 percent
B. at no rate, since trusts are exempt from the tax
C. at the individual rates of its trustee
D. at the rates that apply to trusts

<!-- FORMAT: incomplete -->

### Answer key
**Q51: D** — Correct: an exempt trust pays the tax on its UBTI at the rates for trusts, while an exempt corporation uses the corporate rate [VERIFY: usc26_511 ((b))]. Why not the others: A applies the rule for exempt corporations to a trust; B ignores the tax on charitable trusts' unrelated income; C taxes the trustee instead of the trust.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-ubti -->

**Q52.** A 501(c)(3) hospital operates a cafeteria used mainly by its patients, nurses and doctors. How is the cafeteria's profit treated?

A. It is UBTI because food service is commercial
B. It is excluded only if volunteers run it
C. It is UBTI unless the food was donated
D. It is excluded under the convenience exception

<!-- FORMAT: direct -->

### Answer key
**Q52: D** — Correct: for a 501(c)(3) organization, a business run mainly as a convenience to its members, patients, officers or employees is not an unrelated trade or business [VERIFY: usc26_513 ((a)(2))]. Why not the others: A ignores the convenience exception for patients and staff; B applies the volunteer-labor exception instead of the convenience one; C applies the donated-merchandise exception, which concerns goods for resale.

<!-- TAG: d3 | OUTLINE: 3.3 | TEACH: ch12-ubti -->
