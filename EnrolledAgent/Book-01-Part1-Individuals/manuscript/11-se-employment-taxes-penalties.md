# Chapter 11: Self-Employment Tax, Employment Taxes and Penalties

<!-- drafting-notes: Domain d4, 44 items (4.5 x18: Q1-Q18, 4.6 x12: Q19-Q30, 4.7 x14: Q31-Q44), PLAN.md sections 3-4, figures none. Drafted 2026-11-17 per WRITER-BRIEF.md. 2026 figures: Social Security wage base $184,500 (p505, FINAL 2026), SE rates and the 0.9 percent tax (usc26_1401), 92.35 percent factor (usc26_1402 (a)(12); p505 Worksheet 2-3), $400 floor (usc26_1402 (b)(2)), estimated tax rules (usc26_6654; p505 2026 due dates), minimum late-filing addition $535 (rp_2025_32 section 4.52). NOT keyed: the 2026 household cash-wage threshold (no 2026 source cached; taught as "check the 2026 Schedule H instructions"); the section 6651 monthly late-filing and late-payment rates (only the 2025 Pub 17 is cached, a tier-2 source that never supplies a number); the section 6621 underpayment rate; the farm and nonfarm optional-method limits; first-time homebuyer credit repayment mechanics (section 36 not cached). Every SE-tax computation uses the 92.35 percent step and a result that does not sit on a half cent. -->

This chapter covers the taxes that ride along with the income tax: self-employment tax for people who work for themselves, the special Social Security rules for ministers and members of the military, the employment taxes an individual can owe as a worker or as a household employer, and the estimated tax penalty and other additions that follow a late or short payment. Most of these amounts end up in the "other taxes" part of Form 1040 and in the client's total tax. The rules here are what the exam expects for tax year 2026. They are exam practice, not advice for anyone's own return, so check the current instructions before you apply them to a real client.

## How self-employment tax works (4.5) {#ch11-se-tax-basics}

An employee and an employer split the cost of Social Security and Medicare. A self-employed person is both, so the Code charges a self-employment tax that roughly equals both halves. It has two parts [VERIFY: usc26_1401 ((a), (b)(1))]:

- **Social Security (old-age, survivors and disability insurance):** 12.4 percent of self-employment income, up to the yearly Social Security wage base.
- **Medicare (hospital insurance):** 2.9 percent of all self-employment income, with no cap.

Together that is 15.3 percent on earnings below the wage base. For 2026 the wage base is **$184,500** [VERIFY: p505 (Reminders, Social security tax)].

**Step 1: net profit to net earnings.** Start with the net profit from Schedule C or Schedule F, or a partner's share of partnership business income. Before you apply the rates, multiply that profit by 92.35 percent. The Code builds in a deduction equal to half of the combined 15.3 percent rate, or 7.65 percent, and 100 minus 7.65 leaves 92.35 [VERIFY: usc26_1402 ((a)(12))]. The 2026 estimated tax worksheet in Publication 505 uses the same 0.9235 factor [VERIFY: p505 (Worksheet 2-3, line 3)]. The result is *net earnings from self-employment*. Why the step exists: an employee never pays Social Security tax on the employer's half, so the self-employed person's base is trimmed by that half too.

**Step 2: the $400 floor.** If net earnings from self-employment for the year are less than $400, there is no self-employment tax at all [VERIFY: usc26_1402 ((b)(2))]. The test is on net earnings (after the 92.35 percent step), not on net profit. A client with exactly $400 or more of net earnings must file a return to report the tax, even when no income tax return would otherwise be required [VERIFY: usc26_6017].

**Step 3: apply the rates.** Multiply net earnings by 12.4 percent (up to the wage base) and by 2.9 percent (on everything), then add the two.

**Step 4: the deduction for half.** Your client deducts one-half of the self-employment tax, leaving out any Additional Medicare Tax (covered below) [VERIFY: usc26_164 ((f)(1))]. The deduction is an adjustment on Schedule 1, so it lowers adjusted gross income (AGI) [VERIFY: p505 (Worksheet 2-3, line 11)]. The Code treats it as a business deduction of the client's own trade or business [VERIFY: usc26_164 ((f)(2))].

**Worked example.** Your client, a self-employed graphic designer with no wages, has a 2026 Schedule C net profit of $90,000. Net earnings are 0.9235 x 90,000 = 83,115, below the wage base. The tax is 0.153 x 83,115 = 12,716.595, or $12,716.60 rounded to the cent. Her adjustment for half of it is $6,358.30.

**Married couples.** Self-employment tax is never figured on a couple's combined income, even on a joint return. Each spouse figures the tax on his or her own self-employment income, and the joint return shows the sum [VERIFY: usc26_6017]. A practical result: one spouse's business loss does not reduce the other spouse's self-employment tax. The loss still offsets the other spouse's income for the income tax.

## Wages and self-employment in the same year (4.5) {#ch11-se-tax-wages}

**The wage base is shared.** The 12.4 percent part applies only to self-employment income up to the wage base minus the wages the client earned as an employee in the same year [VERIFY: usc26_1402 ((b)(1))]. The 2026 Publication 505 worksheet does exactly this: it subtracts expected wages from the $184,500 limit and applies the 12.4 percent rate to the smaller of net earnings or what is left [VERIFY: p505 (Worksheet 2-3, lines 5-9)]. The 2.9 percent part still applies to every dollar of net earnings.

**Worked example.** Your client earns $120,000 of wages at his day job and has a $100,000 Schedule C net profit from consulting. Net earnings are 0.9235 x 100,000 = 92,350. The room left under the wage base is 184,500 - 120,000 = 64,500, so the Social Security part is 0.124 x 64,500 = 7,998. The Medicare part is 0.029 x 92,350 = 2,678.15. His self-employment tax is 7,998 + 2,678.15 = 10,676.15.

**A client above the wage base.** With no wages, the Social Security part stops at 0.124 x 184,500 = 22,878, however large the profit. The Medicare part keeps going.

**Additional Medicare Tax on self-employment income.** On top of the 2.9 percent, a 0.9 percent tax applies to self-employment income above a threshold: $250,000 on a joint return, $125,000 (half the joint amount) for married filing separately, and $200,000 for everyone else [VERIFY: usc26_1401 ((b)(2)(A))]. These thresholds are written in the Code and are not adjusted for inflation. Two rules make it work:

- **Wages use up the threshold first.** The threshold is reduced (not below zero) by the client's wages that were subject to the same tax [VERIFY: usc26_1401 ((b)(2)(B))].
- **A self-employment loss does not help.** Publication 505 combines Medicare wages and self-employment income to test the threshold, but tells you to ignore a self-employment loss for this purpose [VERIFY: p505 (Step 5, item 4)].

The Additional Medicare Tax is not part of the deduction for half of self-employment tax [VERIFY: usc26_164 ((f)(1))]. Chapter 10 covers the same 0.9 percent tax on wages and how employers withhold it.

**Worked example.** A single client has $150,000 of wages and $120,000 of net earnings from self-employment. The threshold left for self-employment income is 200,000 - 150,000 = 50,000. The excess is 120,000 - 50,000 = 70,000, and the Additional Medicare Tax is 0.009 x 70,000 = 630.

## What counts as net earnings from self-employment (4.5) {#ch11-net-earnings}

Net earnings start from the gross income of a trade or business the client carries on, minus that business's deductions, plus a partner's distributive share of a partnership's business income or loss [VERIFY: usc26_1402 ((a))]. Several items are carved out even when they flow through a business:

- **Rent from real estate**, along with rent for personal property leased together with it, unless the client is a real estate dealer [VERIFY: usc26_1402 ((a)(1))].
- **Dividends and interest on investment securities**, unless the client is a dealer in securities [VERIFY: usc26_1402 ((a)(2))].
- **Capital gains and losses**, and gain or loss on property that is not inventory or held for sale to customers, such as equipment the business sells [VERIFY: usc26_1402 ((a)(3))].
- **A limited partner's distributive share.** A limited partner is treated like an investor: the share of partnership income is excluded. Payments under section 707(c) that the partnership makes to the limited partner for services actually performed are still included [VERIFY: usc26_1402 ((a)(13))]. A general partner's share of ordinary business income is included.
- **Work as an employee.** Services performed as an employee are not a trade or business for this tax [VERIFY: usc26_1402 ((c)(2))]. Wages carry their own Social Security and Medicare withholding instead. (Ministers are the main exception; see the next section.)

A nonresident alien generally has no self-employment income, unless a Social Security agreement with another country says otherwise [VERIFY: usc26_1402 ((b))].

## Ministers, religious orders and church employees (4.5) {#ch11-clergy}

**Dual status.** A minister who works for a church is often an employee for income tax purposes. For Social Security and Medicare, though, the Code treats services a minister performs in the exercise of the ministry as a trade or business, even when the minister is an employee [VERIFY: usc26_1402 ((c)(2)(D), (c)(4))]. So the minister pays self-employment tax on ministry earnings through Schedule SE, unless an approved exemption is in effect. A religious-order member bound by a vow of poverty is outside these rules [VERIFY: usc26_1402 ((c), last sentence)].

**Housing counts.** A parsonage allowance or the rental value of a parsonage may be excluded from income tax, but it is included when you figure the minister's net earnings from self-employment [VERIFY: usc26_1402 ((a)(8))]. Housing provided after retirement, and retirement benefits from a church plan, are left out.

**Worked example.** A minister has a $50,000 salary and a $20,000 housing allowance in 2026 and no exemption. Her ministry earnings for this tax are 50,000 + 20,000 = 70,000. Net earnings are 0.9235 x 70,000 = 64,645, and the self-employment tax is 0.153 x 64,645 = 9,890.685, or $9,890.69.

**The exemption for ministers.** A minister, a member of a religious order without a vow of poverty, or a Christian Science practitioner can be exempted from self-employment tax on ministry earnings only if all of these are true [VERIFY: usc26_1402 ((e)(1))]:

- the person is opposed, by conscience or religious principle, to accepting public insurance (including Social Security and Medicare) for ministerial services;
- a minister has told the ordaining, commissioning or licensing body of that opposition; and
- the person files an application, and the IRS verifies that the person knows the grounds for the exemption [VERIFY: usc26_1402 ((e)(2))].

The application is due by the due date, including extensions, of the return for the **second** tax year in which the person has $400 or more of net earnings from self-employment, any part of it from ministerial services [VERIFY: usc26_1402 ((e)(3))]. Once approved, the exemption reaches back to the first such year, covers every later year, and **cannot be revoked** [VERIFY: usc26_1402 ((e)(4))]. It covers only ministerial earnings; other self-employment income stays taxable. The IRS form for this application is Form 4361 [VERIFY: i1040gi_2025_draft (Schedule 2, line 4)]; check the 2026 instructions for the current form.

**Members of certain religious sects.** A separate exemption is open to a member of a recognized religious sect whose established teachings oppose accepting private or public insurance benefits. The member must waive all Social Security and Medicare benefits, and the sect must have existed continuously since December 31, 1950 and must provide for its dependent members [VERIFY: usc26_1402 ((g)(1))]. The form is Form 4029 [VERIFY: i1040gi_2025_draft (Schedule 2, line 4)].

**Church employee income.** Some churches and qualified church-controlled organizations have chosen to be exempt from employer Social Security and Medicare taxes. Their nonminister employees (a church secretary, a custodian) then pay self-employment tax on that pay, called *church employee income* [VERIFY: usc26_1402 ((j)(4))]. Three special rules apply [VERIFY: usc26_1402 ((j)(1)-(2))]:

1. Church employee income is not reduced by any deduction.
2. It is kept separate from the employee's other self-employment income, so a loss from a side business cannot offset it.
3. The floor is $100 of net earnings instead of $400.

Because the 92.35 percent step still applies [VERIFY: usc26_1402 ((j)(3))], $100 of net earnings corresponds to 100 / 0.9235 = 108.28 of church employee income. That is why the return instructions use a $108.28 figure.

## Military pay and employment taxes (4.5) {#ch11-military}

Members of the armed forces are employees. Their basic pay is wages, not self-employment income, because service as an employee is not a trade or business for self-employment tax [VERIFY: usc26_1402 ((c)(2))]. Several military rules touch this chapter:

- **Differential wage payments.** Some civilian employers make up the gap between military pay and civilian pay for an employee called to active duty. For an employee on active duty for more than 30 days, those payments have income tax withheld but are not subject to Social Security or Medicare tax, and they are reported on Form W-2 [VERIFY: p505 (Chapter 1, Differential wage payments)].
- **Military retirement pay.** For income tax withholding it is handled like regular pay, although for other purposes the tax law handles it as a pension or annuity [VERIFY: p505 (Chapter 1, Military retirees)].
- **Combat zone pay.** Pay excluded from income for service in a combat zone is not earned income for the earned income credit unless the member elects to treat it as earned income [VERIFY: usc26_32 ((c)(2)(B)(vi))]. Compare both ways before making the election.
- **Missing in a combat zone.** The spouse of a member in missing status from combat-zone service may still elect a joint return for qualifying years [VERIFY: usc26_6013 ((f)(1))].

### Practice set: self-employment tax, clergy and military (Q1-Q18)

**Q1.** Your client, a single freelance photographer with no wages, has a 2026 Schedule C net profit of $64,000. What is her self-employment tax?

A. $4,521.46
B. $7,328.90
C. $7,936
D. $9,042.91

<!-- FORMAT: direct -->

### Answer key
**Q1: D** — Correct: net earnings are 0.9235 x 64,000 = 59,104 [VERIFY: usc26_1402 ((a)(12))], below the $184,500 wage base [VERIFY: p505 (Reminders, Social security tax)], so the full 15.3 percent applies [VERIFY: usc26_1401 ((a), (b)(1))]: 0.153 x 59,104 = 9,042.91. Why not the others: A applies only the 7.65 percent employee share, 0.0765 x 59,104 = 4,521.46; B leaves out the 2.9 percent Medicare part, 0.124 x 59,104 = 7,328.90; C skips both the 92.35 percent step and the Medicare part, 0.124 x 64,000 = 7,936.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-se-tax-basics -->

**Q2.** A self-employed tutor has a 2026 Schedule C net profit of $40,000 and no other earned income. What is his adjustment to income for the deductible part of his self-employment tax?

A. $2,290.28
B. $2,825.91
C. $3,060
D. $5,651.82

<!-- FORMAT: direct -->

### Answer key
**Q2: B** — Correct: net earnings are 0.9235 x 40,000 = 36,940 [VERIFY: usc26_1402 ((a)(12))], the tax is 0.153 x 36,940 = 5,651.82 [VERIFY: usc26_1401 ((a), (b)(1))], and he deducts one-half [VERIFY: usc26_164 ((f)(1))]: 5,651.82 / 2 = 2,825.91. Why not the others: A halves only the Social Security part, 0.124 x 36,940 = 4,580.56 and 4,580.56 / 2 = 2,290.28; C skips the 92.35 percent step, 0.153 x 40,000 = 6,120 and 6,120 / 2 = 3,060; D deducts the whole tax instead of half of it.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-se-tax-basics -->

**Q3.** For tax year 2026, no self-employment tax is due when a client's net earnings from self-employment for the year are less than

A. $400
B. $600
C. $1,000
D. $2,000

<!-- FORMAT: incomplete -->

### Answer key
**Q3: A** — Correct: self-employment income does not include net earnings for a year in which they are less than $400 [VERIFY: usc26_1402 ((b)(2))], and the same $400 level triggers the filing requirement for the tax [VERIFY: usc26_6017]. Why not the others: B is the old Form 1099-NEC reporting threshold for payments made before 2026, not a self-employment tax floor; C is the estimated tax penalty floor; D is the Form 1099-NEC threshold for payments made after 2025, which has nothing to do with whether the payee owes self-employment tax.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-se-tax-basics -->

**Q4.** Your client's only self-employment activity in 2026 was a small weekend business with a Schedule C net profit of $430, which gives net earnings from self-employment of $397.11. For 2026 she

A. owes self-employment tax figured on the full $430 of her net profit for the year
B. owes self-employment tax figured on her $397.11 of net earnings for the year
C. owes no self-employment tax, because her net earnings are under the floor
D. owes self-employment tax only if she also earned some wages during 2026

<!-- FORMAT: incomplete -->

### Answer key
**Q4: C** — Correct: the $400 floor is tested on net earnings from self-employment, which already reflect the 92.35 percent step, and her $397.11 is below it [VERIFY: usc26_1402 ((b)(2))]. Why not the others: A tests the floor against net profit instead of net earnings and also skips the 92.35 percent step; B figures the tax without first checking the floor; D invents a wage condition, while wages matter only to the wage base and the Additional Medicare Tax threshold.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-se-tax-basics -->

**Q5.** A married couple files a joint 2026 return. One spouse's catering business has a Schedule C net profit of $32,000. The other spouse's craft business has a Schedule C net loss of $8,000. Neither has wages. What self-employment tax goes on their joint return?

A. $3,391.09
B. $3,672
C. $4,521.46
D. $4,896

<!-- FORMAT: direct -->

### Answer key
**Q5: C** — Correct: on a joint return each spouse figures self-employment tax on his or her own income, so the loss cannot offset the profit [VERIFY: usc26_6017]; net earnings are 0.9235 x 32,000 = 29,552 [VERIFY: usc26_1402 ((a)(12))] and the tax is 0.153 x 29,552 = 4,521.46. Why not the others: A nets the loss against the profit first, 32,000 - 8,000 = 24,000, 0.9235 x 24,000 = 22,164 and 0.153 x 22,164 = 3,391.09; B nets the loss and also skips the 92.35 percent step, 0.153 x 24,000 = 3,672; D skips the 92.35 percent step, 0.153 x 32,000 = 4,896.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-se-tax-basics -->

**Q6.** Your client, a single consultant with no wages, has a 2026 Schedule C net profit of $220,000. What is her self-employment tax, before any Additional Medicare Tax?

A. $22,878
B. $25,193.08
C. $28,228.50
D. $28,769.93

<!-- FORMAT: direct -->

### Answer key
**Q6: D** — Correct: net earnings are 0.9235 x 220,000 = 203,170 [VERIFY: usc26_1402 ((a)(12))]. The Social Security part stops at the 2026 wage base of $184,500 [VERIFY: p505 (Reminders, Social security tax)]: 0.124 x 184,500 = 22,878. The Medicare part has no cap [VERIFY: usc26_1401 ((b)(1))]: 0.029 x 203,170 = 5,891.93. The total is 22,878 + 5,891.93 = 28,769.93. Why not the others: A leaves out the Medicare part entirely; B applies the 12.4 percent rate to all net earnings with no wage-base cap and leaves out the Medicare part, 0.124 x 203,170 = 25,193.08; C caps the Medicare part at the wage base too, 0.153 x 184,500 = 28,228.50.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-se-tax-wages -->

**Q7.** Your client earned $150,000 of wages in 2026, with Social Security tax withheld on all of it. She also has a $60,000 Schedule C net profit from a side business. What is her self-employment tax?

A. $5,278.50
B. $5,884.89
C. $6,018
D. $8,477.73

<!-- FORMAT: direct -->

### Answer key
**Q7: B** — Correct: net earnings are 0.9235 x 60,000 = 55,410 [VERIFY: usc26_1402 ((a)(12))]. Her wages use up part of the wage base [VERIFY: usc26_1402 ((b)(1))], leaving 184,500 - 150,000 = 34,500 [VERIFY: p505 (Worksheet 2-3, lines 5-9)], so the Social Security part is 0.124 x 34,500 = 4,278. The Medicare part is 0.029 x 55,410 = 1,606.89, and the total is 4,278 + 1,606.89 = 5,884.89. Why not the others: A caps the Medicare part at the remaining wage base as well, 0.153 x 34,500 = 5,278.50; C skips the 92.35 percent step for the Medicare part, 0.029 x 60,000 = 1,740 and 4,278 + 1,740 = 6,018; D ignores her wages and applies the full rate, 0.153 x 55,410 = 8,477.73.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-se-tax-wages -->

**Q8.** All of the following statements about a self-employed client's 2026 deduction for part of her self-employment tax are true **EXCEPT**:

A. It includes one-half of any Additional Medicare Tax on her self-employment income.
B. It is an adjustment on Schedule 1 that reduces her adjusted gross income.
C. It equals one-half of the regular tax figured at the 12.4 percent and 2.9 percent rates.
D. It is treated as a deduction attributable to her own trade or business.

<!-- FORMAT: except -->

### Answer key
**Q8: A** — Correct: the deduction is one-half of the self-employment taxes other than the 0.9 percent Additional Medicare Tax, so that tax adds nothing to it [VERIFY: usc26_164 ((f)(1))]. Why not the others: B is true, because the deduction is subtracted in figuring AGI [VERIFY: p505 (Worksheet 2-3, line 11)]; C is true, because the regular self-employment tax is the 12.4 percent and 2.9 percent parts; D is true, because the Code treats the deduction as attributable to the client's own trade or business [VERIFY: usc26_164 ((f)(2))].

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-se-tax-basics -->

**Q9.** Your client is single, has no wages, and has a 2026 Schedule C net profit of $300,000. What is his Additional Medicare Tax on self-employment income?

A. $693.45
B. $900
C. $2,234.45
D. $2,493.45

<!-- FORMAT: direct -->

### Answer key
**Q9: A** — Correct: net earnings are 0.9235 x 300,000 = 277,050 [VERIFY: usc26_1402 ((a)(12))]; the 0.9 percent tax applies above $200,000 for a single filer [VERIFY: usc26_1401 ((b)(2)(A))], so 277,050 - 200,000 = 77,050 and 0.009 x 77,050 = 693.45. Why not the others: B measures net profit instead of net earnings, 300,000 - 200,000 = 100,000 and 0.009 x 100,000 = 900; C applies the 2.9 percent regular Medicare rate to the excess instead of 0.9 percent, 0.029 x 77,050 = 2,234.45; D applies the rate to all net earnings with no threshold, 0.009 x 277,050 = 2,493.45.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-se-tax-wages -->

**Q10.** A single client has $150,000 of 2026 wages and a $140,000 Schedule C net profit. What is her Additional Medicare Tax on her self-employment income?

A. $263.61
B. $713.61
C. $810
D. $1,163.61

<!-- FORMAT: direct -->

### Answer key
**Q10: B** — Correct: net earnings are 0.9235 x 140,000 = 129,290 [VERIFY: usc26_1402 ((a)(12))]. The $200,000 single threshold is reduced by her wages [VERIFY: usc26_1401 ((b)(2)(A)-(B))], 200,000 - 150,000 = 50,000, so the excess is 129,290 - 50,000 = 79,290 and the tax is 0.009 x 79,290 = 713.61. Why not the others: A uses the $250,000 joint threshold, 250,000 - 150,000 = 100,000, 129,290 - 100,000 = 29,290 and 0.009 x 29,290 = 263.61; C skips the 92.35 percent step, 140,000 - 50,000 = 90,000 and 0.009 x 90,000 = 810; D ignores the threshold, 0.009 x 129,290 = 1,163.61.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-se-tax-wages -->

**Q11.** Which of the following is included in a client's 2026 net earnings from self-employment?

A. Dividends on stock she holds in a personal investment account
B. Rent from a duplex she owns as an investor, not as a real estate dealer
C. Her distributive share of ordinary business income as a general partner in a consulting firm
D. Her distributive share of partnership income as a limited partner who receives no payments for services

<!-- FORMAT: direct -->

### Answer key
**Q11: C** — Correct: a partner's distributive share of a partnership's business income is part of net earnings from self-employment [VERIFY: usc26_1402 ((a))], and a general partner is not covered by the limited-partner exclusion. Why not the others: A is excluded, because dividends count only for a dealer in securities [VERIFY: usc26_1402 ((a)(2))]; B is excluded, because rent from real estate counts only for a real estate dealer [VERIFY: usc26_1402 ((a)(1))]; D is excluded, because a limited partner's distributive share is left out [VERIFY: usc26_1402 ((a)(13))].

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-net-earnings -->

**Q12.** All of the following are left out of a client's net earnings from self-employment **EXCEPT**:

A. gain on the sale of a delivery van that her sole proprietorship had used in the business
B. interest on a corporate bond she holds in her personal investment account
C. wages she earns as an employee of an unrelated company during the year
D. section 707(c) payments to her as a limited partner for services she performs

<!-- FORMAT: except -->

### Answer key
**Q12: D** — Correct: the limited-partner exclusion does not reach section 707(c) payments for services the partner actually renders, so those payments are included [VERIFY: usc26_1402 ((a)(13))]. Why not the others: A is left out, because gain on business property that is not inventory or held for sale to customers is excluded [VERIFY: usc26_1402 ((a)(3))]; B is left out, because bond interest counts only for a securities dealer [VERIFY: usc26_1402 ((a)(2))]; C is left out, because work as an employee is not a trade or business for this tax [VERIFY: usc26_1402 ((c)(2))].

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-net-earnings -->

**Q13.** A minister employed by a church receives a 2026 salary of $48,000 and a $24,000 housing allowance that she properly excludes from income tax. She has no exemption from self-employment tax and no other earnings. What is her self-employment tax?

A. $5,086.64
B. $6,782.18
C. $7,344
D. $10,173.28

<!-- FORMAT: direct -->

### Answer key
**Q13: D** — Correct: ministry service is subject to self-employment tax even for an employed minister [VERIFY: usc26_1402 ((c)(2)(D), (c)(4))], and the housing allowance is included in net earnings even though it is excluded from income tax [VERIFY: usc26_1402 ((a)(8))]. Her ministry earnings are 48,000 + 24,000 = 72,000, net earnings are 0.9235 x 72,000 = 66,492, and the tax is 0.153 x 66,492 = 10,173.28. Why not the others: A applies only the 7.65 percent employee share, 0.0765 x 66,492 = 5,086.64; B leaves out the housing allowance, 0.9235 x 48,000 = 44,328 and 0.153 x 44,328 = 6,782.18; C leaves out the housing allowance and the 92.35 percent step, 0.153 x 48,000 = 7,344.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-clergy -->

**Q14.** A newly ordained minister is opposed, on religious principles, to accepting public insurance for her ministerial services, and she has told her ordaining church so. To be exempt from self-employment tax on her ministry earnings, she must file her application no later than

A. the extended due date of her return for the second year with $400 or more of net earnings, some from ministry
B. 90 days after the date of her ordination, no matter how much she earns from her ministry in that year
C. April 15 of the year after her ordination, with no extension of time allowed
D. the date she first applies for Social Security retirement or disability benefits of any kind

<!-- FORMAT: incomplete -->

### Answer key
**Q14: A** — Correct: the application is due by the due date, including extensions, of the return for the second tax year in which she has net earnings of $400 or more, any part of which came from ministerial services [VERIFY: usc26_1402 ((e)(3))]. Why not the others: B invents a 90-day window that the Code does not contain; C ties the deadline to the ordination year and forbids extensions, while the Code counts earnings years and includes extensions; D treats the exemption as something that can wait until benefits begin, while the deadline is fixed by her early earnings years.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-clergy -->

**Q15.** All of the following are true of a minister's approved exemption from self-employment tax **EXCEPT**:

A. It covers only her earnings from services she performs as a minister.
B. It applies from the first year she had $400 or more of net earnings with some from ministry.
C. She can revoke it later if she decides she wants Social Security coverage after all.
D. She must have told her ordaining body that she is opposed to public insurance.

<!-- FORMAT: except -->

### Answer key
**Q15: C** — Correct: an exemption received under this rule is irrevocable [VERIFY: usc26_1402 ((e)(4))]. Why not the others: A is true, because the exemption is from tax on services performed as a minister [VERIFY: usc26_1402 ((e)(1))]; B is true, because it takes effect for the first year with $400 or more of net earnings, part from ministry, and for all later years [VERIFY: usc26_1402 ((e)(4))]; D is true, because a minister must have told the body that ordained, commissioned or licensed her about the opposition [VERIFY: usc26_1402 ((e)(1))].

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-clergy -->

**Q16.** Your client works as a custodian for a church that has elected to be exempt from employer Social Security and Medicare taxes, and earns $5,000 of church employee income in 2026. He also has a $3,000 net loss from a small Schedule C business. What self-employment tax does he owe on the church employee income?

A. $282.59
B. $353.24
C. $572.57
D. $706.48

<!-- FORMAT: direct -->

### Answer key
**Q16: D** — Correct: church employee income is not reduced by any deduction and is kept apart from other self-employment income, so the Schedule C loss cannot offset it [VERIFY: usc26_1402 ((j)(1))]; the 92.35 percent step still applies [VERIFY: usc26_1402 ((j)(3))], so net earnings are 0.9235 x 5,000 = 4,617.50 and the tax is 0.153 x 4,617.50 = 706.48. Why not the others: A nets the loss first, 5,000 - 3,000 = 2,000, 0.9235 x 2,000 = 1,847 and 0.153 x 1,847 = 282.59; B applies only the 7.65 percent employee share, 0.0765 x 4,617.50 = 353.24; C leaves out the 2.9 percent Medicare part, 0.124 x 4,617.50 = 572.57.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-clergy -->

**Q17.** Your client, a reservist, was called to active duty for 120 days in 2026. His civilian employer paid him differential wage payments to make up the gap between his military pay and his civilian salary. Which federal taxes should the employer withhold from those payments?

A. Income tax, but no Social Security or Medicare tax
B. Social Security and Medicare tax, but no income tax
C. Income tax, Social Security tax and Medicare tax
D. No federal tax, because the payments are military pay

<!-- FORMAT: direct -->

### Answer key
**Q17: A** — Correct: for an employee on active duty for more than 30 days, differential wage payments are subject to income tax withholding but not to Social Security or Medicare tax [VERIFY: p505 (Chapter 1, Differential wage payments)]. Why not the others: B reverses the rule; C treats the payments as ordinary wages for every tax; D treats the employer's payments as if the military paid them, while they are reported on Form W-2 with income tax withheld.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-military -->

**Q18.** For federal income tax withholding, a retired service member's military retirement pay is treated

A. as self-employment income that is reported on Schedule SE
B. like regular pay, though it is a pension for other tax purposes
C. as income exempt from withholding unless the retiree asks for it
D. as a nonperiodic distribution from an individual retirement account

<!-- FORMAT: incomplete -->

### Answer key
**Q18: B** — Correct: for income tax withholding, military retirement pay is handled the way regular pay is, while other rules handle it as a pension or annuity [VERIFY: p505 (Chapter 1, Military retirees)]. Why not the others: A confuses retirement pay with business income, and past service as an employee is not a trade or business [VERIFY: usc26_1402 ((c)(2))]; C describes the elective withholding rule for household workers, not for military retirees; D treats the pay as an IRA payout, which it is not.

<!-- TAG: d4 | OUTLINE: 4.5 | TEACH: ch11-military -->

## Excess Social Security withholding (4.6) {#ch11-excess-social-security}

An employee pays Social Security tax of 6.2 percent and Medicare tax of 1.45 percent on wages, a combined 7.65 percent [VERIFY: usc26_3101 ((a), (b)(1))]. Each employer must withhold Social Security tax up to the annual limit, which is $184,500 for 2026 [VERIFY: p505 (Reminders, Social security tax)]. So the most Social Security tax any employee should pay for 2026 is 0.062 x 184,500 = 11,439.

Each employer applies the limit on its own, without knowing what other employers paid. A client who works for two or more employers in the same year and earns more than $184,500 in total can therefore have too much withheld. Publication 505 states the test directly: excess Social Security withholding arises for 2026 only when wages from two or more employers exceed $184,500 [VERIFY: p505 (Withholding, line 13)]. The excess is claimed on the return as a credit, like income tax withheld, and it counts as a payment when you check whether the client paid enough during the year [VERIFY: p505 (Withholding, line 13)].

**Worked example.** Your client worked for two employers in 2026 and earned $100,000 at each, with 6.2 percent withheld by each: 0.062 x 100,000 = 6,200, and 6,200 + 6,200 = 12,400 in total. The excess is 12,400 - 11,439 = 961, which she claims as a credit.

Three rules to remember:

- **Figure it per person.** On a joint return, each spouse's excess is figured separately, using only that spouse's wages [VERIFY: i1040gi_2025_draft (Excess Social Security and Tier 1 RRTA Tax Withheld)].
- **One employer's mistake is not a credit.** If a single employer withheld more than the yearly maximum, the client cannot claim the excess on the return. The employer should fix it, and if the employer does not, the client can file a refund claim on Form 843 [VERIFY: i1040gi_2025_draft (Excess Social Security and Tier 1 RRTA Tax Withheld)]. (These instructions are the 2025 edition; the rule is unchanged, and the 2026 dollar limit comes from Publication 505.)
- **Medicare has no limit.** There is never excess Medicare tax, because the 1.45 percent applies to all wages.

## Uncollected Social Security and Medicare tax (4.6) {#ch11-uncollected-tax}

Sometimes the employee's share of Social Security and Medicare tax is never withheld. The tax is still owed, and the employee pays it with the income tax return.

- **Tips not reported to the employer.** Your client must report all tips on the return, including tips never reported to the employer [VERIFY: p505 (Chapter 1, Tips not reported to your employer)]. The employee's share of Social Security and Medicare tax on those tips is figured on Form 4137 and added to the return [VERIFY: p505 (Total tax for 2025, line 12b, item 1)].
- **Reported tips the employer could not cover.** When pay is too small for the employer to withhold all of the tax due on pay plus reported tips, the employer withholds what it can, and the employee may have to pay the rest of the Social Security and Medicare tax when filing [VERIFY: p505 (Chapter 1, Not enough pay to cover taxes)]. The Form W-2 shows the uncollected amounts, and they are paid with the return as one of the other taxes [VERIFY: p505 (Total tax for 2025, line 12b, item 3f)]. The same treatment applies to uncollected tax on group-term life insurance a former employer provides.
- **A worker treated as a contractor.** A worker who performed services as an employee, not as an independent contractor, but whose employer withheld no Social Security or Medicare tax files Form 8919 with the return to figure the employee's share [VERIFY: p17_2025 (Chapter 5, Employee wages)].

**Worked example.** A server received $1,000 of cash tips in 2026 that she never reported to her employer. Her share is 0.062 x 1,000 = 62 of Social Security tax and 0.0145 x 1,000 = 14.50 of Medicare tax, a total of 62 + 14.50 = 76.50 [VERIFY: usc26_3101 ((a), (b)(1))]. She figures it on Form 4137. She does not pay the employer's share, and she does not use the self-employment tax method, because tips are wages, not business income.

<!-- FACT-CHECK: tips an employee receives are wages for Social Security and Medicare, so Form 4137 charges only the employee's 7.65 percent share | p505 (Chapter 1, Not enough pay to cover taxes; Total tax for 2025, line 12b, item 1) -->

## Household employees (4.6) {#ch11-household-employees}

A client who hires someone to work in or around the client's home can become an employer. A household worker is an employee who does household work in a private home (or in a local college club or a local fraternity or sorority chapter) [VERIFY: p505 (Chapter 1, Household workers)]. Typical household workers include babysitters, nannies, housekeepers, cooks, private nurses, health aides, drivers and yard workers [VERIFY: p17_2025 (Chapter 5, Household workers)].

**Employee or not?** The question is control. If your client controls both the tasks and the way they are carried out, the worker is probably a household employee. A nanny who comes to the client's home is generally a household employee; a daycare center is not [VERIFY: i2441_2026_draft (Line 1d)]. A business that sends its own workers and controls their methods (a lawn-care company, a plumbing contractor) is not the client's employee.

**What the employer files.** A household employer reports household employment taxes on Schedule H, filed with Form 1040, and the tax is added to the client's total tax [VERIFY: i2441_2026_draft (Line 1d)]. The worker's share of Social Security and Medicare tax is 7.65 percent of covered wages (6.2 percent plus 1.45 percent) [VERIFY: usc26_3101 ((a), (b)(1))]. Whether a household worker's wages are covered at all depends on a yearly cash-wage threshold that is adjusted each year; check the 2026 Schedule H instructions for that amount. Schedule H is not Schedule SE: the employer is paying employment tax on someone else's wages, not self-employment tax on the client's own business.

**Estimated tax.** Household employment taxes are paid with the return, so a client may need to cover them during the year. Include them when figuring 2026 estimated tax if the client has income tax withheld from wages, pensions or other income, or would have to make estimated payments even without them [VERIFY: p505 (Household Employers)].

**Income tax withholding for the worker.** Income tax withholding from a household worker's pay is voluntary. It happens only if the worker asks for it and the employer agrees [VERIFY: p505 (Chapter 1, Household workers)]. Without it, the worker may need to make estimated tax payments.

### Practice set: excess withholding, uncollected tax and household employees (Q19-Q30)

**Q19.** Your client worked for two unrelated employers in 2026. One paid her $110,000 of wages and the other $95,000, and each withheld Social Security tax at 6.2 percent of the wages it paid. What excess Social Security tax can she claim as a credit on her 2026 return?

A. $1,271
B. $1,568.25
C. $2,542
D. $5,890

<!-- FORMAT: direct -->

### Answer key
**Q19: A** — Correct: total withholding is 0.062 x 110,000 = 6,820 plus 0.062 x 95,000 = 5,890, and 6,820 + 5,890 = 12,710 [VERIFY: usc26_3101 ((a))]. The 2026 maximum is 0.062 x 184,500 = 11,439 [VERIFY: p505 (Reminders, Social security tax)], so the excess is 12,710 - 11,439 = 1,271. Why not the others: B applies the 7.65 percent combined rate to the wages over the base, 205,000 - 184,500 = 20,500 and 0.0765 x 20,500 = 1,568.25, but Medicare tax has no limit; C applies the 12.4 percent self-employment rate to the wages over the base, 0.124 x 20,500 = 2,542; D treats all of the second employer's withholding as excess, 0.062 x 95,000 = 5,890, though only the amount above the 2026 maximum is excess.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-excess-social-security -->

**Q20.** Your client worked for one employer all of 2026 and earned $200,000. Because of a payroll error, the employer withheld Social Security tax on all $200,000. To recover the tax withheld on wages above $184,500, she

A. claims the excess as a credit for excess Social Security tax on her 2026 return
B. deducts the excess as a tax paid on Schedule A if she itemizes
C. claims the excess as an adjustment to income on Schedule 1
D. asks the employer to repay it, or files Form 843 if it will not

<!-- FORMAT: incomplete -->

### Answer key
**Q20: D** — Correct: when a single employer withholds more than the yearly maximum, the employee cannot claim the excess on the return; the employer should adjust it, and if it does not, the employee can file a refund claim on Form 843 [VERIFY: i1040gi_2025_draft (Excess Social Security and Tier 1 RRTA Tax Withheld)]. Why not the others: A applies the credit that is available only when two or more employers together withheld too much [VERIFY: p505 (Withholding, line 13)]; B treats an overwithheld payroll tax as a deductible tax, which it is not; C invents an adjustment to income that does not exist for this error.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-excess-social-security -->

**Q21.** A married couple files jointly for 2026. One spouse worked for two employers, earning $120,000 at one and $100,000 at the other, with Social Security tax withheld at 6.2 percent by each. The other spouse earned $40,000 from one employer, also with 6.2 percent withheld. What excess Social Security tax can they claim on the joint return?

A. $2,201
B. $4,402
C. $4,681
D. $6,200

<!-- FORMAT: direct -->

### Answer key
**Q21: A** — Correct: the excess is figured separately for each spouse [VERIFY: i1040gi_2025_draft (Excess Social Security and Tier 1 RRTA Tax Withheld)]. The first spouse had 0.062 x 120,000 = 7,440 plus 0.062 x 100,000 = 6,200 withheld, and 7,440 + 6,200 = 13,640; the 2026 maximum is 0.062 x 184,500 = 11,439 [VERIFY: p505 (Reminders, Social security tax)], so the excess is 13,640 - 11,439 = 2,201. The other spouse has no excess. Why not the others: B applies the 12.4 percent self-employment rate to the wages over the base, 220,000 - 184,500 = 35,500 and 0.124 x 35,500 = 4,402; C adds the other spouse's 0.062 x 40,000 = 2,480 into one pool, 13,640 + 2,480 = 16,120 and 16,120 - 11,439 = 4,681; D treats all of the second employer's withholding as excess, 0.062 x 100,000 = 6,200, though only the amount above the 2026 maximum is excess.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-excess-social-security -->

**Q22.** For 2026, a client can have excess Social Security tax withholding to claim as a credit on the return only if

A. any one employer withheld Social Security tax on more than $184,500 of wages
B. his wages from two or more employers together exceed $184,500
C. his wages and net earnings from self-employment together exceed $200,000
D. the Medicare tax withheld from his wages is more than the Medicare tax he owes

<!-- FORMAT: incomplete -->

### Answer key
**Q22: B** — Correct: for 2026, excess Social Security withholding arises only when wages from two or more employers exceed $184,500 [VERIFY: p505 (Withholding, line 13)]. Why not the others: A describes a single employer's overwithholding, which the employer must correct and which is not a credit on the return [VERIFY: i1040gi_2025_draft (Excess Social Security and Tier 1 RRTA Tax Withheld)]; C mixes in self-employment income and the Additional Medicare Tax threshold, neither of which creates excess withholding; D describes Medicare overwithholding, but the Medicare tax has no wage limit, so there is no excess Medicare tax credit [VERIFY: usc26_3101 ((b)(1))].

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-excess-social-security -->

**Q23.** A server reported all of her 2026 tips to her employer, but her paychecks were too small for the employer to withhold all of the Social Security and Medicare tax due on those tips. Her Form W-2 shows the uncollected amounts. She

A. reports the tips again on Form 4137 and figures a second tax on them there
B. owes nothing more, because the employer failed to withhold the tax
C. pays the uncollected tax with her Form 1040 as one of the other taxes
D. figures the uncollected tax on Form 8919 as a misclassified worker

<!-- FORMAT: incomplete -->

### Answer key
**Q23: C** — Correct: when pay is too small to cover the tax on pay plus reported tips, the employee may have to pay the Social Security and Medicare tax the employer could not withhold when she files [VERIFY: p505 (Chapter 1, Not enough pay to cover taxes)], and uncollected tax on tips is one of the other taxes on the return [VERIFY: p505 (Total tax for 2025, line 12b, item 3f)]. Why not the others: A uses the form for tips never reported to the employer, while these tips were reported; B assumes the tax disappears when the employer cannot withhold it; D uses the form for a worker treated as a contractor, which she was not.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-uncollected-tax -->

**Q24.** During 2026 a bartender received $2,400 of cash tips that he never reported to his employer. All of the tips are subject to Social Security and Medicare tax, and his total wages are far below the wage base. What tax does he owe on these tips on Form 4137?

A. $148.80
B. $183.60
C. $339.11
D. $367.20

<!-- FORMAT: direct -->

### Answer key
**Q24: B** — Correct: he owes the employee's share on the unreported tips, figured on Form 4137 [VERIFY: p505 (Total tax for 2025, line 12b, item 1)]: 0.062 x 2,400 = 148.80 of Social Security tax and 0.0145 x 2,400 = 34.80 of Medicare tax [VERIFY: usc26_3101 ((a), (b)(1))], so 148.80 + 34.80 = 183.60. Why not the others: A leaves out the Medicare tax; C treats the tips as self-employment income, 0.9235 x 2,400 = 2,216.40 and 0.153 x 2,216.40 = 339.11; D charges both the employee's and the employer's shares, 0.153 x 2,400 = 367.20.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-uncollected-tax -->

**Q25.** Your client worked all of 2026 as a full-time receptionist. The business treated her as an independent contractor, sent her a Form 1099-NEC and withheld nothing, but she performed her services as an employee. Which form does she file with her return to figure her share of Social Security and Medicare tax on that pay?

A. Form 8919
B. Schedule SE
C. Form 4137
D. Schedule H

<!-- FORMAT: direct -->

### Answer key
**Q25: A** — Correct: a worker who performed services as an employee, not as an independent contractor, and whose employer did not withhold Social Security and Medicare tax files Form 8919 with the return [VERIFY: p17_2025 (Chapter 5, Employee wages)]. Why not the others: B figures self-employment tax for a business owner, which charges her both halves of the tax; C covers tips not reported to an employer; D is the household employer's schedule, not a worker's form.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-uncollected-tax -->

**Q26.** Which of the following workers is most likely your client's household employee?

A. A lawn-care company that sends a different crew each week and decides how the work is done
B. A daycare center where your client drops off her son each workday
C. A self-employed plumber who comes to the house once to repair a leaking pipe
D. A nanny who cares for the children in your client's home as your client directs

<!-- FORMAT: direct -->

### Answer key
**Q26: D** — Correct: a worker is probably a household employee when the client controls both the tasks and the way they are carried out, and a nanny in the client's home is the standard example [VERIFY: i2441_2026_draft (Line 1d)]. Why not the others: A is a business that controls its own crews and methods; B is a daycare center, which is not a household employee [VERIFY: i2441_2026_draft (Line 1d)]; C is an independent contractor who sets his own methods for a one-time job.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-household-employees -->

**Q27.** All of the following are true for a client who has a household employee in 2026 **EXCEPT**:

A. The household employment taxes are figured on Schedule H and filed with Form 1040.
B. The client may need to include household employment taxes when figuring estimated tax.
C. The household employment taxes are figured on the client's Schedule SE.
D. The worker's share of Social Security and Medicare tax is 7.65 percent of covered wages.

<!-- FORMAT: except -->

### Answer key
**Q27: C** — Correct: household employment taxes go on Schedule H, not Schedule SE, which is only for self-employment tax on the client's own business income [VERIFY: i2441_2026_draft (Line 1d)]. Why not the others: A is true, because Schedule H is filed with the client's Form 1040; B is true, because household employment taxes belong in the estimated tax figures when the client has withholding or would owe estimated tax anyway [VERIFY: p505 (Household Employers)]; D is true, because the employee's share is 6.2 percent plus 1.45 percent [VERIFY: usc26_3101 ((a), (b)(1))].

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-household-employees -->

**Q28.** A household worker who wants federal income tax withheld from her 2026 pay

A. must have it withheld once her cash wages pass the yearly threshold
B. can have it withheld only if both she and her employer agree to it
C. cannot have it withheld, because household pay is exempt from withholding
D. must pay estimated tax, because her employer is not allowed to withhold

<!-- FORMAT: incomplete -->

### Answer key
**Q28: B** — Correct: income tax is withheld from a household worker's pay only if the worker wants it withheld and the employer agrees [VERIFY: p505 (Chapter 1, Household workers)]. Why not the others: A confuses the cash-wage threshold for Social Security and Medicare tax with income tax withholding, which stays voluntary; C overstates the rule, because voluntary withholding is allowed; D ignores voluntary withholding, while estimated tax is needed only when not enough is withheld.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-household-employees -->

**Q29.** Your client employs a nanny in her home and pays her $30,000 of cash wages in 2026, which is above the 2026 household cash-wage threshold. What is the nanny's own share of Social Security and Medicare tax on those wages?

A. $435
B. $1,860
C. $2,119.43
D. $2,295

<!-- FORMAT: direct -->

### Answer key
**Q29: D** — Correct: the employee's share is 6.2 percent for Social Security and 1.45 percent for Medicare [VERIFY: usc26_3101 ((a), (b)(1))]: 0.062 x 30,000 = 1,860 and 0.0145 x 30,000 = 435, so 1,860 + 435 = 2,295. Why not the others: A counts only the Medicare tax; B counts only the Social Security tax; C applies the self-employment 92.35 percent step to wages, 0.9235 x 30,000 = 27,705 and 0.0765 x 27,705 = 2,119.43, but household wages are not self-employment income.

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-household-employees -->

**Q30.** All of the following can be added to a client's 2026 Form 1040 as employment-related taxes **EXCEPT**:

A. uncollected Social Security and Medicare tax on tips she reported to her employer
B. the employer's share of Social Security and Medicare tax on her own wages
C. household employment taxes from Schedule H for a nanny she employs
D. Social Security and Medicare tax on tips she never reported, from Form 4137

<!-- FORMAT: except -->

### Answer key
**Q30: B** — Correct: the employer pays its own share of the tax on her wages; only the employee's share falls on her, and it is withheld from her pay [VERIFY: usc26_3101 ((a), (b)(1))]. Why not the others: A is added to the return as uncollected tax [VERIFY: p505 (Total tax for 2025, line 12b, item 3f)]; C is added, because household employment taxes are part of the client's total tax [VERIFY: i2441_2026_draft (Line 1d)]; D is added, because tax on unreported tips is figured on Form 4137 [VERIFY: p505 (Total tax for 2025, line 12b, item 1)].

<!-- TAG: d4 | OUTLINE: 4.6 | TEACH: ch11-uncollected-tax -->

## Estimated tax: who must pay and how much (4.7) {#ch11-estimated-tax}

Income tax is collected during the year, as income is earned. Wages have withholding; self-employment income, investment income, rent and gains usually do not. Estimated tax covers the gap, and it pays both income tax and self-employment tax [VERIFY: p505 (Chapter 2, Introduction)]. If a client pays too little through withholding and estimated payments, the IRS adds a penalty for underpayment of estimated tax [VERIFY: usc26_6654 ((a))].

**The safe harbors.** The client's *required annual payment* is the smaller of [VERIFY: usc26_6654 ((d)(1)(B))]:

1. 90 percent of the tax shown on the 2026 return; or
2. the full tax shown on the 2025 return (100 percent), but only if the 2025 return covered 12 months and was actually filed.

**Higher-income clients.** If AGI on the 2025 return was more than $150,000, the prior-year figure is 110 percent instead of 100 percent. For a client who files a separate return as a married person for 2026, the AGI line is $75,000 [VERIFY: usc26_6654 ((d)(1)(C))]. These dollar amounts are written in the Code and are not adjusted for inflation. Publication 505 for 2026 applies them the same way [VERIFY: p505 (Higher Income Taxpayers)].

**Worked example.** A single client's 2025 return showed AGI of $175,000 and total tax of $30,000. She expects 2026 tax of $36,000. Option 1 is 0.9 x 36,000 = 32,400. Option 2 is 1.1 x 30,000 = 33,000, because her 2025 AGI was above $150,000. Her required annual payment is the smaller, $32,400, and each of the four required installments is 25 percent of it [VERIFY: usc26_6654 ((d)(1)(A))]: 0.25 x 32,400 = 8,100.

**Two complete exceptions.** No penalty applies at all when:

- **the tax is small:** the 2026 tax shown on the return, minus withholding, is less than $1,000 [VERIFY: usc26_6654 ((e)(1))]; or
- **there was no tax last year:** the client had no tax liability for 2025, the 2025 tax year was a full 12 months, and the client was a U.S. citizen or resident for all of 2025 [VERIFY: usc26_6654 ((e)(2))]. A refund does not mean no liability; a client who owed tax but had more withheld still had a liability.

**Farmers and fishermen.** A client is a farmer or fisherman for this purpose if at least two-thirds (66⅔ percent) of total gross income came from farming or fishing in the current year or in the prior year's return [VERIFY: usc26_6654 ((i)(2))]. Such a client substitutes 66⅔ percent for 90 percent, the 110 percent rule does not apply, and there is only one required installment, due January 15 of the next year [VERIFY: usc26_6654 ((i)(1))]. Publication 505 shows the same rule for 2026 [VERIFY: p505 (Farming and Fishing)].

## Installments, due dates and the underpayment penalty (4.7) {#ch11-underpayment-penalty}

**Due dates.** There are four required installments [VERIFY: usc26_6654 ((c)(1)-(2))]. For a calendar-year client and tax year 2026 they are due April 15, 2026; June 15, 2026; September 15, 2026; and January 15, 2027 [VERIFY: p505 (Table 2-1 and payment period table)]. A due date that falls on a Saturday, Sunday or legal holiday moves to the next business day [VERIFY: p505 (Saturday, Sunday, holiday rule)].

**Skipping the January payment.** A client who files the 2026 return by January 31, 2027 and pays all the tax due with it has no penalty for the fourth installment [VERIFY: usc26_6654 ((h))]. Penalties for any earlier short installments still apply. For a farmer or fisherman the date is March 1, 2027: filing and paying in full by then replaces the single January 15 installment [VERIFY: usc26_6654 ((i)(1)(D))] [VERIFY: p505 (Farming and Fishing)].

**Withholding is spread evenly.** Income tax withheld from wages is treated as paid in four equal parts on the four due dates, no matter when it was actually withheld, unless the client shows the actual dates [VERIFY: usc26_6654 ((g)(1))]. That is why a client who falls behind on estimated payments can often fix the problem late in the year by raising withholding: December withholding counts toward April. An extra estimated payment in December counts only from the day it is paid.

**Uneven income.** A client whose income arrives late in the year can use the *annualized income installment method*. Each required installment can be lowered to the tax on income annualized through that period, using 22.5, 45, 67.5 and 90 percent of the annualized tax for the four installments [VERIFY: usc26_6654 ((d)(2)(B)-(C))]. A client who uses this method attaches Form 2210 to the return [VERIFY: p505 (Annualized Income Installment Method)].

**A change during the year.** When expected tax changes after some payments, Publication 505's amended-estimate worksheet multiplies the new estimate by 50 percent if the next payment is due June 15, 75 percent if September 15, or 100 percent if January 15, and subtracts payments already made [VERIFY: p505 (Worksheet 2-12)]. For example, a client who paid $2,000 in April and revises her 2026 estimate to $10,000 before June 15 owes 0.5 x 10,000 = 5,000, minus 2,000, or $3,000 by June 15.

**How the penalty is figured.** The penalty works like interest. It is the underpayment rate set under section 6621, applied to the amount by which each installment fell short, for the period from that installment's due date until it is paid or until April 15 of the next year, whichever is earlier [VERIFY: usc26_6654 ((a), (b))]. Each installment is checked on its own, so a client can owe a penalty for an early quarter even if the return shows a refund [VERIFY: p505 (When To Pay Estimated Tax)]. Payments are applied to the earliest unpaid installment first [VERIFY: usc26_6654 ((b)(3))].

**Waivers.** The IRS can waive the penalty [VERIFY: usc26_6654 ((e)(3))]:

- when a casualty, disaster or other unusual circumstance would make the penalty inequitable; or
- for a client who retired after reaching age 62, or became disabled, in 2026 or 2025, if the underpayment was due to reasonable cause and not willful neglect.

## Late filing, late payment, interest and other taxes (4.7) {#ch11-late-filing-interest}

The 2026 return of a calendar-year individual is due April 15, 2027 [VERIFY: usc26_6072 ((a))]. Separate additions apply when a return is filed late or tax is paid late.

- **Late filing.** The failure-to-file penalty is a percentage of the unpaid tax for every month, or fraction of a month, that the return is late, up to a cap, and it is waived for reasonable cause rather than willful neglect [VERIFY: p17_2025 (Penalties, Filing late)]. The exam can ask about the minimum: for a return required to be filed in 2027 (a 2026 return) that is filed more than 60 days late, the penalty is at least the smaller of **$535** or 100 percent of the tax required to be shown on the return [VERIFY: rp_2025_32 (§4.52)].
- **Late payment.** The failure-to-pay penalty is a much smaller monthly percentage of unpaid tax, also capped [VERIFY: p17_2025 (Penalties, Paying tax late)]. Because the late-filing penalty is the larger one, a client who cannot pay should still file on time. Check the current Form 1040 instructions for the monthly rates.
- **Interest.** An extension of time to file is not an extension of time to pay. Tax not paid by the regular due date, April 15 for most clients, bears interest from that date until it is paid, and interest is also charged on some penalties [VERIFY: p17_2025 (Chapter 1, Extensions; Interest on penalties)].

**Worked example.** Your client's 2026 return shows $300 of tax required to be shown, none of it paid, and she files it in September 2027 without an extension. Because the return is more than 60 days late, the failure-to-file penalty is at least the smaller of $535 or $300, which is $300.

**Other taxes on the return.** Besides income tax and self-employment tax, a client's total tax can include household employment taxes, uncollected Social Security and Medicare tax on tips or group-term life insurance, the additional tax on early retirement-plan distributions, and recapture of a federal mortgage subsidy [VERIFY: p505 (Step 5, Other taxes)]. A client who received a homebuyer credit or a federal mortgage subsidy may also owe part or all of it back as an added tax (recapture) [VERIFY: p523 (Paying Back Credits and Subsidies)]. These amounts are part of the total tax used to test the estimated tax safe harbors.

### Practice set: estimated tax and penalties (Q31-Q44)

**Q31.** A single client's 2025 return showed AGI of $160,000 and total tax of $38,000. She expects her 2026 total tax to be $42,000. None of her income is from farming or fishing. What is her 2026 required annual payment to avoid the estimated tax penalty?

A. $28,000
B. $34,200
C. $37,800
D. $41,800

<!-- FORMAT: direct -->

### Answer key
**Q31: C** — Correct: the required annual payment is the smaller of 90 percent of the 2026 tax or the prior-year amount [VERIFY: usc26_6654 ((d)(1)(B))], and because her 2025 AGI was over $150,000 the prior-year amount is 110 percent [VERIFY: usc26_6654 ((d)(1)(C))]. Here 0.9 x 42,000 = 37,800 and 1.1 x 38,000 = 41,800, so the smaller is 37,800. Why not the others: A applies the farmer rule of two-thirds, 42,000 / 3 = 14,000 and 2 x 14,000 = 28,000, though none of her income is from farming; B takes 90 percent of the prior-year tax, 0.9 x 38,000 = 34,200, a figure the rule never uses; D picks the 110 percent prior-year amount even though the current-year amount is smaller.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-estimated-tax -->

**Q32.** Your client will file as married filing separately for 2026. Her 2025 return showed AGI of $90,000 and total tax of $12,000. She expects her 2026 total tax to be $15,000. What is her 2026 required annual payment?

A. $12,000
B. $13,200
C. $13,500
D. $15,000

<!-- FORMAT: direct -->

### Answer key
**Q32: B** — Correct: for a married client filing separately, the 110 percent prior-year rule starts at 2025 AGI above $75,000 [VERIFY: usc26_6654 ((d)(1)(C))], so the prior-year amount is 1.1 x 12,000 = 13,200; 90 percent of the current-year tax is 0.9 x 15,000 = 13,500 [VERIFY: usc26_6654 ((d)(1)(B))], and the smaller is 13,200. Why not the others: A uses 100 percent of the prior-year tax by applying the $150,000 line that applies to other filers; C picks the 90 percent current-year amount, which is the larger of the two; D uses 100 percent of the current-year tax, which no safe harbor requires.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-estimated-tax -->

**Q33.** For tax year 2026, no penalty for underpayment of estimated tax applies if the tax shown on the return, reduced by income tax withheld, is less than

A. $400
B. $500
C. $600
D. $1,000

<!-- FORMAT: incomplete -->

### Answer key
**Q33: D** — Correct: no addition to tax applies when the tax shown on the return, reduced by withholding credits, is less than $1,000 [VERIFY: usc26_6654 ((e)(1))]. Why not the others: A is the self-employment tax floor for net earnings; B is the civil penalty for a Form W-4 statement made with no reasonable basis; C is the old Form 1099-NEC reporting threshold for payments made before 2026.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-estimated-tax -->

**Q34.** Which of the following clients owes no penalty for underpayment of 2026 estimated tax, however little she paid during 2026?

A. A client whose 2025 return showed a $3,000 refund after $9,000 of withholding
B. A client who was a nonresident alien for part of 2025 and owed no 2025 tax
C. A client whose 2025 return covered a short tax year and showed no tax due
D. A U.S. citizen all of 2025 whose 12-month 2025 return showed no tax liability

<!-- FORMAT: direct -->

### Answer key
**Q34: D** — Correct: no penalty applies when the prior year was a 12-month year, the client had no tax liability for it, and the client was a U.S. citizen or resident for all of it [VERIFY: usc26_6654 ((e)(2))]. Why not the others: A confuses a refund with having no liability, and this client still had a 2025 tax liability; B fails the requirement to be a citizen or resident for the whole prior year; C fails the requirement that the prior year cover 12 months.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-estimated-tax -->

**Q35.** Your client's 2026 gross income is $150,000, of which $96,000 is from farming. On her 2025 return, half of her gross income was from farming. Her 2025 AGI was $170,000 and her 2025 total tax was $26,000, and she expects 2026 total tax of $30,000. What is her 2026 required annual payment?

A. $20,000
B. $26,000
C. $27,000
D. $28,600

<!-- FORMAT: direct -->

### Answer key
**Q35: C** — Correct: farming is 96,000 / 150,000 x 100 = 64 percent of her 2026 gross income, and 50 percent for 2025, so she does not reach the two-thirds test in either year and is not a farmer for this rule [VERIFY: usc26_6654 ((i)(2))]. The general rule applies [VERIFY: usc26_6654 ((d)(1)(B)-(C))]: 0.9 x 30,000 = 27,000 and, with 2025 AGI over $150,000, 1.1 x 26,000 = 28,600, so the smaller is 27,000. Why not the others: A applies the farmer two-thirds rule, 30,000 / 3 = 10,000 and 2 x 10,000 = 20,000, though she fails the test; B uses 100 percent of the 2025 tax, ignoring the 110 percent rule for 2025 AGI over $150,000; D picks the 110 percent prior-year amount, which is the larger of the two.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-estimated-tax -->

**Q36.** Your client, a calendar-year taxpayer, pays her 2026 estimated tax in four installments. When is the third installment due?

A. June 15, 2026
B. September 15, 2026
C. September 30, 2026
D. January 15, 2027

<!-- FORMAT: direct -->

### Answer key
**Q36: B** — Correct: the third required installment is due September 15 [VERIFY: usc26_6654 ((c)(2))], which is September 15, 2026 for tax year 2026 [VERIFY: p505 (Table 2-1 and payment period table)]. Why not the others: A is the second installment; C uses the last day of the third calendar quarter instead of the 15th of the month; D is the fourth installment.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-underpayment-penalty -->

**Q37.** A calendar-year client qualifies as a farmer for estimated tax purposes. She made no estimated payments for 2026. She avoids the underpayment penalty entirely if she files her 2026 return and pays all the tax due by

A. January 15, 2027
B. January 31, 2027
C. March 1, 2027
D. April 15, 2027

<!-- FORMAT: incomplete -->

### Answer key
**Q37: C** — Correct: for a farmer or fisherman, filing the return and paying the tax in full by March 1 takes the place of the single installment due January 15 [VERIFY: usc26_6654 ((i)(1)(D))], so the date for tax year 2026 is March 1, 2027 [VERIFY: p505 (Farming and Fishing)]. Why not the others: A is the farmer's installment due date, which matters only if she pays estimated tax instead of filing early; B is the file-and-pay date for clients who are not farmers or fishermen; D is the regular return due date, which is too late to avoid the penalty.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-underpayment-penalty -->

**Q38.** A calendar-year client who is not a farmer or fisherman made the first three 2026 estimated tax payments on time but skipped the fourth. She owes no penalty for the fourth installment if she files her 2026 return and pays all the tax due by

A. January 31, 2027
B. February 15, 2027
C. March 15, 2027
D. April 15, 2027

<!-- FORMAT: incomplete -->

### Answer key
**Q38: A** — Correct: filing the return and paying in full on or before January 31 of the following year removes any penalty for the fourth installment [VERIFY: usc26_6654 ((h))]. Why not the others: B is a date that the estimated tax rules do not use for this relief; C is also not a relief date, and the farmer and fisherman file-and-pay date is March 1; D is the regular due date of the return, and by then the fourth installment is already late.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-underpayment-penalty -->

**Q39.** Your client made no estimated tax payments for 2026. In December 2026 she had her employer withhold $20,000 of federal income tax from a year-end bonus, and that was her only withholding for the year. She does not elect to use the actual withholding dates. How much of the withholding is treated as paid on the first installment due date, April 15, 2026?

A. $1,666.67
B. $4,500
C. $5,000
D. $20,000

<!-- FORMAT: direct -->

### Answer key
**Q39: C** — Correct: unless the client shows the actual dates, withholding is treated as paid in equal parts on each of the four due dates [VERIFY: usc26_6654 ((g)(1))], so 20,000 / 4 = 5,000 is treated as paid on April 15, 2026. Why not the others: A spreads the withholding over twelve months and counts only one, 20,000 / 12 = 1,666.67; B confuses the amount treated as paid with a required installment figured from a different annual payment; D credits the whole amount to the first due date instead of one-fourth.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-underpayment-penalty -->

**Q40.** Your client paid $1,500 of 2026 estimated tax on April 15 and $1,500 on June 15, 2026. In July she sold property at a large gain and revised her total 2026 estimated tax to $12,000. Using the Amended Estimated Tax Worksheet in Publication 505 (Worksheet 2-12), how much should she pay by September 15, 2026?

A. $3,000
B. $4,500
C. $6,000
D. $9,000

<!-- FORMAT: direct -->

### Answer key
**Q40: C** — Correct: for a next payment due September 15, the amended estimate is multiplied by 75 percent and earlier payments are subtracted [VERIFY: p505 (Worksheet 2-12)]: 0.75 x 12,000 = 9,000, payments so far are 1,500 + 1,500 = 3,000, and 9,000 - 3,000 = 6,000. Why not the others: A pays one-fourth of the new estimate, 0.25 x 12,000 = 3,000, leaving the earlier quarters short; B spreads the remaining balance evenly over the last two installments, 12,000 - 3,000 = 9,000 and 9,000 / 2 = 4,500, but the worksheet front-loads the catch-up into the next payment and leaves only the rest for January 15, 2027, 12,000 - 9,000 = 3,000; D forgets to subtract the $3,000 already paid.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-underpayment-penalty -->

**Q41.** All of the following can relieve a client of the penalty for underpaying 2026 estimated tax **EXCEPT**:

A. a casualty or disaster that would make the penalty inequitable
B. receiving a refund of $2,000 when the 2026 return is filed
C. retiring after reaching age 62 in 2026, with reasonable cause for the shortfall
D. becoming disabled in 2025, with reasonable cause for the shortfall

<!-- FORMAT: except -->

### Answer key
**Q41: B** — Correct: each installment is tested on its own, so a client can owe the penalty for an early period even if the return shows a refund [VERIFY: p505 (When To Pay Estimated Tax)]. Why not the others: A is a waiver ground for casualty, disaster or other unusual circumstances [VERIFY: usc26_6654 ((e)(3)(A))]; C is a waiver ground for a client who retired after reaching age 62 in the tax year or the year before, with reasonable cause [VERIFY: usc26_6654 ((e)(3)(B))]; D is a waiver ground for a client who became disabled in the tax year or the year before, with reasonable cause [VERIFY: usc26_6654 ((e)(3)(B))].

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-underpayment-penalty -->

**Q42.** The penalty for underpayment of 2026 estimated tax is figured

A. as one flat percentage of the total tax shown on the 2026 return, whenever paid
B. only for the fourth installment, since earlier shortfalls can be made up later in the year
C. only on the balance still unpaid when the 2026 return is filed in 2027
D. per installment, at the underpayment rate, for as long as each shortfall stayed unpaid

<!-- FORMAT: incomplete -->

### Answer key
**Q42: D** — Correct: the addition is the section 6621 underpayment rate applied to the amount of each installment's shortfall for the period from its due date until it is paid or until April 15 of the next year [VERIFY: usc26_6654 ((a), (b))]. Why not the others: A ignores how long each shortfall lasted; B overlooks that payments are applied to the earliest unpaid installment and each installment is tested separately [VERIFY: usc26_6654 ((b)(3))]; C ignores shortfalls in earlier quarters that were made up later in the year.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-underpayment-penalty -->

**Q43.** Your client's 2026 return shows $460 of tax required to be shown, none of it paid. He files the return 90 days after its due date with no extension and no reasonable cause. Under the minimum-penalty rule, the failure-to-file penalty is at least

A. $460
B. $525
C. $535
D. $995

<!-- FORMAT: incomplete -->

### Answer key
**Q43: A** — Correct: for a return required to be filed in 2027 that is more than 60 days late, the penalty is not less than the smaller of $535 or 100 percent of the tax required to be shown [VERIFY: rp_2025_32 (§4.52)], and $460 is smaller than $535. Why not the others: B is the minimum for returns due in 2026 (tax year 2025), not the 2026 return; C takes the dollar floor without comparing it with 100 percent of the tax; D adds the $535 floor to the tax instead of taking the smaller of the two.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-late-filing-interest -->

**Q44.** Your client gets an automatic extension of time to file her 2026 return, then files it and pays the $4,000 balance due in August 2027. Interest on the unpaid tax

A. runs from the regular April 15, 2027 due date until the date she pays
B. runs only from the extended due date until the date she pays the balance
C. is not charged, because the extension made both her return and payment timely
D. starts only after the IRS sends her a bill for the balance she owes

<!-- FORMAT: incomplete -->

### Answer key
**Q44: A** — Correct: the 2026 return is due April 15, 2027 [VERIFY: usc26_6072 ((a))], and tax not paid by the regular due date bears interest even when the client has an extension of time to file [VERIFY: p17_2025 (Chapter 1, Extensions; Interest on penalties)]. Why not the others: B treats the filing extension as a payment extension; C confuses a timely filed return with timely payment; D describes the grace period for a bill the IRS figures for the client, which does not apply to tax she figured herself.

<!-- TAG: d4 | OUTLINE: 4.7 | TEACH: ch11-late-filing-interest -->
