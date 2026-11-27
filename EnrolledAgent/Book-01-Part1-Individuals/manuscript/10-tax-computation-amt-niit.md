# Chapter 10: Computing the Tax: Rates, AMT, NIIT and IRD

<!-- drafting-notes: Domain d4, 44 items (4.1 x12 Q1-Q12, 4.2 x12 Q13-Q24, 4.3 x12 Q25-Q36, 4.4 x8 Q37-Q44), PLAN.md sections 3-4. Drafted 2026-11-17 per WRITER-BRIEF.md. Formats: 25 direct, 12 incomplete sentence, 7 EXCEPT or NOT. Every 2026 figure is read in tools/refcache (KEY-FACTS-2026 sections 1, 5 and 6): brackets, capital-gain bands and AMT figures from rp_2025_32 (FINAL); NIIT and Additional Medicare thresholds from usc26_1411, usc26_3101 and usc26_1401 (statutory) with p505 (2026 FINAL) for the withholding rule and the combined-threshold rule. Rules that P.L. 119-21 did not change (income in respect of a decedent, the estate-tax deduction on it, Form names) come from the prior-year Pub 559 and Pub 17 as rule sources only, never a number. Not keyed: the AMT exemption cap for a kiddie-tax child (rp_2025_32 section 4.11 and usc26_55 (d)(4)(A)(iii) read differently; left out), the minimum tax credit's deferral/exclusion split (section 53 is not cached; hedged in print), and the 2026 Tax Table (not published). F5 (AMT flow) is drawn and placed in the AMT structure section. No fictional personal names are used; clients are described by role. -->

Once income, adjustments and deductions are settled, you still have to turn taxable income into tax. This chapter covers that last stretch for an individual return: the 2026 rate schedules, the lower rates for qualified dividends and long-term capital gain, the kiddie tax inside the computation, the alternative minimum tax (AMT) and the credit it can leave behind, the two 2013-era surtaxes (the net investment income tax and the Additional Medicare Tax), and income in respect of a decedent. The rules are what the exam expects for tax year 2026. They are exam practice, not advice for anyone's own return, so check the current instructions before you apply them to a real client.

## The 2026 rate schedules (4.1) {#ch10-tax-brackets}

The regular income tax uses seven rates: 10, 12, 22, 24, 32, 35 and 37 percent. Public Law 119-21 (the 2025 reconciliation act, commonly called the One, Big, Beautiful Bill Act) made those rates permanent instead of letting them lapse after 2025 [VERIFY: rp_2025_32 (§2.01)]. What changes from year to year is where each bracket starts, because the brackets are indexed for inflation.

Each filing status has its own schedule. The table shows where each rate begins for 2026 and the tax already owed at that point [VERIFY: rp_2025_32 (§4.01, Tables 1-4)]:

| Rate | Married filing jointly and qualifying surviving spouse | Head of household | Single | Married filing separately |
|---|---|---|---|---|
| 10% | $0 | $0 | $0 | $0 |
| 12% | over $24,800 (tax $2,480) | over $17,700 (tax $1,770) | over $12,400 (tax $1,240) | over $12,400 (tax $1,240) |
| 22% | over $100,800 (tax $11,600) | over $67,450 (tax $7,740) | over $50,400 (tax $5,800) | over $50,400 (tax $5,800) |
| 24% | over $211,400 (tax $35,932) | over $105,700 (tax $16,155) | over $105,700 (tax $17,966) | over $105,700 (tax $17,966) |
| 32% | over $403,550 (tax $82,048) | over $201,750 (tax $39,207) | over $201,775 (tax $41,024) | over $201,775 (tax $41,024) |
| 35% | over $512,450 (tax $116,896) | over $256,200 (tax $56,631) | over $256,225 (tax $58,448) | over $256,225 (tax $58,448) |
| 37% | over $768,700 (tax $206,583.50) | over $640,600 (tax $191,171) | over $640,600 (tax $192,979.25) | over $384,350 (tax $103,291.75) |

Three patterns are worth memorizing. A qualifying surviving spouse uses the joint schedule. The separate-return schedule matches the single schedule until the top rate, which starts at exactly half the joint figure. And head of household sits between single and joint at the lower brackets, which is why that status is worth arguing for.

To use the schedule, find the row whose starting point your client's taxable income passes, take the tax already owed at that point, and add the row's rate times the excess. Only the dollars above each starting point are taxed at the higher rate.

**Worked example.** A single client has 2026 taxable income of $64,000. The income passes $50,400, so the computation is 64,000 - 50,400 = 13,600, then 0.22 x 13,600 = 2,992, and 5,800 + 2,992 = 8,792. The client's *marginal* rate (the rate on the next dollar) is 22 percent. The *average* rate is far lower: 8,792 / 64,000 = 0.1374, about 13.7 percent.

The IRS also prints a Tax Table in the Form 1040 instructions. The 2026 edition is not published yet, so this book computes every answer from the rate schedules above; check the 2026 instructions for the table itself.

## Qualified dividends and long-term capital gain (4.1) {#ch10-capital-gain-tax}

Net capital gain (net long-term gain over any net short-term loss) and qualified dividends are taxed at a maximum of 0, 15 or 20 percent [VERIFY: usc26_1 ((h)(1)(B)-(D); (h)(11))]. Which rate applies depends on how much *other* taxable income sits underneath the gain. For 2026 the 0 percent band ends at $98,900 for a joint return or qualifying surviving spouse, $66,200 for head of household, and $49,450 for single and separate filers; the 15 percent band ends at $613,700, $579,600, $545,500 and $306,850 respectively [VERIFY: rp_2025_32 (§4.03)].

Think of taxable income as a stack:

1. Ordinary income (taxable income minus the net capital gain and qualified dividends) goes on the bottom and is taxed with the regular schedule.
2. The gain and dividends go on top. The part that still fits under the 0 percent ceiling is taxed at 0 percent.
3. The next part, up to the 15 percent ceiling, is taxed at 15 percent.
4. Anything above that is taxed at 20 percent.

Two kinds of long-term gain carry higher caps. Unrecaptured section 1250 gain (the depreciation part of a gain on real property) is taxed at no more than 25 percent, and 28-percent rate gain (collectibles gain and the taxable part of section 1202 small business stock gain) at no more than 28 percent [VERIFY: usc26_1 ((h)(1)(E)-(F); (h)(4))]. Qualified dividends always belong to the 0/15/20 group.

**Worked example.** A married couple filing jointly has 2026 taxable income of $130,000, which includes $40,000 of long-term capital gain. Ordinary income is 130,000 - 40,000 = 90,000. Room left under the 0 percent ceiling is 98,900 - 90,000 = 8,900, so $8,900 of the gain is taxed at 0 percent. The rest, 40,000 - 8,900 = 31,100, is taxed at 15 percent: 0.15 x 31,100 = 4,665. Tax on the ordinary income is 90,000 - 24,800 = 65,200, then 0.12 x 65,200 = 7,824, and 2,480 + 7,824 = 10,304. Total tax is 10,304 + 4,665 = 14,969. Had the whole $130,000 been ordinary income, the tax would have been 130,000 - 100,800 = 29,200, then 0.22 x 29,200 = 6,424, and 11,600 + 6,424 = 18,024.

## The kiddie tax inside the computation (4.1) {#ch10-kiddie-tax-computation}

Chapter 3 covered which children the kiddie tax reaches. Here is how the tax itself is figured. The child's tax is the larger of the ordinary tax on the child's taxable income or a two-part figure: the tax on the child's taxable income *without* the net unearned income, plus the child's share of the *allocable parental tax* [VERIFY: usc26_1 ((g)(1))]. The allocable parental tax is the extra tax the parent would owe if the child's net unearned income were added to the parent's taxable income [VERIFY: usc26_1 ((g)(3)(A))]. In practice, when adding the child's income keeps the parent inside one bracket, the net unearned income is simply taxed at the parent's marginal rate.

For 2026 the protected amount is $1,350 plus another $1,350 for a child who does not itemize, so net unearned income is unearned income above $2,700 [VERIFY: rp_2025_32 (§4.02)]. A dependent child with only unearned income has a standard deduction of $1,350 [VERIFY: rp_2025_32 (§4.14(2))].

**Worked example.** A 13-year-old's only 2026 income is $4,500 of interest. Taxable income is 4,500 - 1,350 = 3,150. The protected amount is 2 x 1,350 = 2,700, so net unearned income is 4,500 - 2,700 = 1,800. The remaining 3,150 - 1,800 = 1,350 is taxed at the child's own 10 percent: 0.10 x 1,350 = 135. The parents are in the 22 percent bracket and stay there with the child's income added, so the parental part is 0.22 x 1,800 = 396. The child's tax is 135 + 396 = 531.

### Practice set: the regular tax computation (Q1-Q12)

**Q1.** Your client files as single for 2026 and has taxable income of $85,000, none of it capital gain or qualified dividends. What is the client's regular income tax?

A. $9,704
B. $11,601
C. $13,412
D. $18,700

<!-- FORMAT: direct -->

### Answer key
**Q1: C** — Correct: the income passes the $50,400 start of the single 22 percent bracket, where $5,800 of tax has accrued [VERIFY: rp_2025_32 (§4.01, Table 3)], so 85,000 - 50,400 = 34,600, then 0.22 x 34,600 = 7,612, and 5,800 + 7,612 = 13,412. Why not the others: A uses the joint schedule, 85,000 - 24,800 = 60,200, 0.12 x 60,200 = 7,224 and 2,480 + 7,224 = 9,704, for a client who is single; B uses the head of household schedule, 85,000 - 67,450 = 17,550, 0.22 x 17,550 = 3,861 and 7,740 + 3,861 = 11,601, though the client does not file as head of household; D applies the marginal rate to every dollar, 0.22 x 85,000 = 18,700, instead of only to the dollars above the bracket start.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-tax-brackets -->

**Q2.** Your client qualifies as a qualifying surviving spouse for 2026. Taxable income is $150,000, all ordinary income. What is the regular income tax?

A. $22,424
B. $26,787
C. $28,598
D. $33,000

<!-- FORMAT: direct -->

### Answer key
**Q2: A** — Correct: a qualifying surviving spouse uses the joint schedule, where the 22 percent bracket starts at $100,800 with $11,600 of tax [VERIFY: rp_2025_32 (§4.01, Table 1)], so 150,000 - 100,800 = 49,200, then 0.22 x 49,200 = 10,824, and 11,600 + 10,824 = 22,424. Why not the others: B uses the head of household schedule, 150,000 - 105,700 = 44,300, 0.24 x 44,300 = 10,632 and 16,155 + 10,632 = 26,787, although a qualifying surviving spouse gets the joint rates; C uses the single schedule, 17,966 + 10,632 = 28,598, as if the surviving-spouse status had ended; D taxes the whole income at 22 percent, 0.22 x 150,000 = 33,000, ignoring the lower brackets beneath.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-tax-brackets -->

**Q3.** A married couple filing jointly has 2026 taxable income of $250,000 of wages and interest. What is their regular income tax?

A. $44,424
B. $45,196
C. $56,456
D. $60,000

<!-- FORMAT: direct -->

### Answer key
**Q3: B** — Correct: on the joint schedule the 24 percent bracket starts at $211,400 with $35,932 of tax [VERIFY: rp_2025_32 (§4.01, Table 1)], so 250,000 - 211,400 = 38,600, then 0.24 x 38,600 = 9,264, and 35,932 + 9,264 = 45,196. Why not the others: A stays in the 22 percent row past its ceiling, 250,000 - 100,800 = 149,200, 0.22 x 149,200 = 32,824 and 11,600 + 32,824 = 44,424; C uses the single schedule, 250,000 - 201,775 = 48,225, 0.32 x 48,225 = 15,432 and 41,024 + 15,432 = 56,456, for a couple filing jointly; D applies the 24 percent marginal rate to every dollar, 0.24 x 250,000 = 60,000.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-tax-brackets -->

**Q4.** Your client files as head of household for 2026 with taxable income of $120,000, all ordinary income. What is the regular income tax?

A. $15,824
B. $19,301
C. $19,587
D. $21,398

<!-- FORMAT: direct -->

### Answer key
**Q4: C** — Correct: on the head of household schedule the 24 percent bracket starts at $105,700 with $16,155 of tax [VERIFY: rp_2025_32 (§4.01, Table 2)], so 120,000 - 105,700 = 14,300, then 0.24 x 14,300 = 3,432, and 16,155 + 3,432 = 19,587. Why not the others: A uses the joint schedule, 120,000 - 100,800 = 19,200, 0.22 x 19,200 = 4,224 and 11,600 + 4,224 = 15,824; B keeps the 22 percent rate past the $105,700 ceiling, 120,000 - 67,450 = 52,550, 0.22 x 52,550 = 11,561 and 7,740 + 11,561 = 19,301; D starts from the single schedule's $17,966 at $105,700, 17,966 + 3,432 = 21,398, though the client qualifies as head of household.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-tax-brackets -->

**Q5.** A married couple filing jointly has 2026 taxable income of $210,000, all ordinary income. The couple's marginal tax rate is

A. 16.96 percent
B. 22 percent
C. 24 percent
D. 32 percent

<!-- FORMAT: incomplete -->

### Answer key
**Q5: B** — Correct: on the joint schedule the 22 percent rate covers taxable income over $100,800 up to $211,400, and $210,000 falls inside that range, so the next dollar is taxed at 22 percent [VERIFY: rp_2025_32 (§4.01, Table 1)]. Why not the others: A is the couple's average rate, total tax divided by taxable income, not the rate on the next dollar; C treats the 24 percent bracket as already reached, though it begins only above $211,400 on a joint return; D reads the single schedule, where 32 percent starts at $201,775, for a couple filing jointly.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-tax-brackets -->

**Q6.** For 2026, the 37 percent rate for a married individual filing a separate return applies to taxable income over

A. $201,775
B. $256,225
C. $384,350
D. $768,700

<!-- FORMAT: incomplete -->

### Answer key
**Q6: C** — Correct: the separate-return schedule reaches 37 percent at $384,350, half of the joint starting point, 768,700 / 2 = 384,350 [VERIFY: rp_2025_32 (§4.01, Table 4)]. Why not the others: A is where the 32 percent rate begins on the separate and single schedules; B is where the 35 percent rate begins on those schedules; D is the joint starting point for 37 percent, which a separate filer reaches at half that income.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-tax-brackets -->

**Q7.** For 2026, a married couple filing jointly pays a 0 percent rate on qualified dividends to the extent their total taxable income does not exceed

A. $49,450
B. $66,200
C. $98,900
D. $100,800

<!-- FORMAT: incomplete -->

### Answer key
**Q7: C** — Correct: the 0 percent band for a joint return or qualifying surviving spouse ends at $98,900 of taxable income for 2026 [VERIFY: rp_2025_32 (§4.03)]. Why not the others: A is the 0 percent ceiling for single and separate filers; B is the 0 percent ceiling for head of household; D is where the 22 percent ordinary bracket starts on the joint schedule, a different figure from the capital gain band.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-capital-gain-tax -->

**Q8.** A single client has 2026 taxable income of $71,450, which includes $30,000 of long-term capital gain from stock held three years. She has no other capital transactions and no qualified dividends. How much tax applies to the $30,000 gain?

A. $3,300
B. $4,400
C. $4,500
D. $5,705

<!-- FORMAT: direct -->

### Answer key
**Q8: A** — Correct: ordinary income is 71,450 - 30,000 = 41,450, which leaves 49,450 - 41,450 = 8,000 of the single 0 percent band [VERIFY: rp_2025_32 (§4.03)], so 8,000 of the gain is taxed at 0 percent and 30,000 - 8,000 = 22,000 at 15 percent [VERIFY: usc26_1 ((h)(1)(B)-(C))], and 0.15 x 22,000 = 3,300. Why not the others: B charges 20 percent above the 0 percent band, 0.20 x 22,000 = 4,400, though 20 percent starts only above $545,500 for a single filer; C ignores the 0 percent band and taxes the whole gain at 15 percent, 0.15 x 30,000 = 4,500; D taxes the gain at ordinary rates, 10,431 - 4,726 = 5,705, the difference between the schedule tax on 71,450 and on 41,450.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-capital-gain-tax -->

**Q9.** A married couple filing jointly has 2026 taxable income of $120,000, which includes $20,000 of qualified dividends. They have no capital gains. What is their total income tax?

A. $11,504
B. $14,504
C. $15,824
D. $19,712

<!-- FORMAT: direct -->

### Answer key
**Q9: B** — Correct: ordinary income is 120,000 - 20,000 = 100,000, which already passes the $98,900 joint ceiling for 0 percent [VERIFY: rp_2025_32 (§4.03)], so all the dividends are taxed at 15 percent, 0.15 x 20,000 = 3,000; the ordinary tax is 100,000 - 24,800 = 75,200, 0.12 x 75,200 = 9,024 and 2,480 + 9,024 = 11,504 [VERIFY: rp_2025_32 (§4.01, Table 1)], so the total is 11,504 + 3,000 = 14,504. Why not the others: A taxes the dividends at 0 percent, though no room is left under the $98,900 ceiling; C taxes the dividends as ordinary income, 120,000 - 100,800 = 19,200, 0.22 x 19,200 = 4,224 and 11,600 + 4,224 = 15,824; D figures the ordinary part on the single schedule, 100,000 - 50,400 = 49,600, 0.22 x 49,600 = 10,912, 5,800 + 10,912 = 16,712 and 16,712 + 3,000 = 19,712.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-capital-gain-tax -->

**Q10.** Your client is in the 37 percent bracket for 2026. Each of the following long-term gains could be taxed at a maximum rate above 20 percent **EXCEPT**:

A. gain on gold coins held as a collection for six years
B. unrecaptured section 1250 gain on a rental building sale
C. the taxable part of a gain on section 1202 small business stock
D. qualified dividends paid by a domestic corporation

<!-- FORMAT: except -->

### Answer key
**Q10: D** — Correct: qualified dividends are added to adjusted net capital gain and taxed at no more than 20 percent [VERIFY: usc26_1 ((h)(3)(B); (h)(11))], while collectibles gain and section 1202 gain make up 28-percent rate gain [VERIFY: usc26_1 ((h)(4))]. Why not the others: A is collectibles gain, part of 28-percent rate gain with a 28 percent cap; B is taxed at up to 25 percent, the cap for the depreciation part of a real property gain; C is section 1202 gain, which the Code also places in 28-percent rate gain.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-capital-gain-tax -->

**Q11.** A 15-year-old dependent's only 2026 income is $6,000 of bank interest. She does not itemize. Her parents file jointly, and adding her net unearned income keeps them inside the 24 percent bracket. What is her 2026 income tax?

A. $465
B. $792
C. $927
D. $1,116

<!-- FORMAT: direct -->

### Answer key
**Q11: C** — Correct: her taxable income is 6,000 - 1,350 = 4,650 and her net unearned income is 6,000 - 2,700 = 3,300 [VERIFY: rp_2025_32 (§4.02; §4.14(2))]; the other 4,650 - 3,300 = 1,350 is taxed at her own rate, 0.10 x 1,350 = 135, and the net unearned income at the parents' rate, 0.24 x 3,300 = 792 [VERIFY: usc26_1 ((g)(1); (g)(3)(A))], so 135 + 792 = 927. Why not the others: A taxes all her taxable income at her own 10 percent rate, 0.10 x 4,650 = 465, as if the kiddie tax did not apply; B reports only the parental part and drops the tax on the $1,350 taxed at her own rate; D taxes all her taxable income at the parents' rate, 0.24 x 4,650 = 1,116, without leaving the protected $1,350 at her rate.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-kiddie-tax-computation -->

**Q12.** Under Public Law 119-21, the seven individual income tax rates in effect for 2026 were

A. extended through 2028, when the earlier rates come back
B. replaced by five rates with a top rate of 35 percent
C. made permanent, but with the top rate raised to 39.6 percent
D. made permanent, keeping the 10 to 37 percent rate structure

<!-- FORMAT: incomplete -->

### Answer key
**Q12: D** — Correct: section 70101 of the 2025 law made the rate tables that applied for 2018 through 2025 permanent, so the 10, 12, 22, 24, 32, 35 and 37 percent rates continue [VERIFY: rp_2025_32 (§2.01)]. Why not the others: A confuses the rates with the temporary deductions for tips, overtime, car-loan interest and seniors, which do end after 2028; B invents a five-rate structure that the law does not contain; C restores the pre-2018 top rate, which the permanent extension did not bring back.

<!-- TAG: d4 | OUTLINE: 4.1 | TEACH: ch10-tax-brackets -->

## How the alternative minimum tax works (4.2) {#ch10-amt-structure}

The AMT is a second, parallel income tax. It exists so that a client who uses enough special deductions and exclusions still pays a minimum amount. Your client owes AMT only when the *tentative minimum tax* is larger than the regular tax, and then only the difference [VERIFY: usc26_55 ((a))]. The IRS form is Form 6251 [VERIFY: p17_2025 (Alternative Minimum Tax (AMT))].

The computation runs in five steps:

1. Start with regular taxable income.
2. Add back the AMT *adjustments* and *tax preference items* (next section). The result is alternative minimum taxable income, or AMTI [VERIFY: usc26_55 ((b)(1)(D))].
3. Subtract the exemption amount, after any phase-out. The result is the *taxable excess* [VERIFY: usc26_55 ((b)(1)(B))].
4. Tax the taxable excess at 26 percent up to a breakpoint and 28 percent above it [VERIFY: usc26_55 ((b)(1)(A))]. Net capital gain and qualified dividends keep their 0, 15 and 20 percent maximum rates inside the AMT [VERIFY: usc26_55 ((b)(3))].
5. Compare the result (the tentative minimum tax) with the regular tax. Any excess is the AMT.

Figure F5 lays out the five steps with the 2026 exemption, phase-out and rate figures beside them.

![Figure F5. The 2026 AMT computation, from regular taxable income to the AMT.](../figures/src/f05-amt-flow.svg "Figure F5"){width=6.5in}

*Figure: original illustration by the author.*

The 2026 figures [VERIFY: rp_2025_32 (§4.10)]:

| | Joint return or qualifying surviving spouse | Single and head of household | Married filing separately |
|---|---|---|---|
| Exemption | $140,200 | $90,100 | $70,100 |
| Phase-out begins at AMTI of | $1,000,000 | $500,000 | $500,000 |
| Exemption fully gone at AMTI of | $1,280,400 | $680,200 | $640,200 |
| 28% rate starts at taxable excess of | $244,500 | $244,500 | $122,250 |

**The phase-out.** Starting in 2026 the exemption shrinks by 50 cents for each dollar of AMTI over the threshold; through 2025 it shrank by 25 cents [VERIFY: pl119_21 (§70107(c)-(d))]. That is why the single exemption disappears $180,200 above its threshold: 2 x 90,100 = 180,200. The $1,000,000 joint threshold is not indexed for inflation for any year before 2027 [VERIFY: rp_2025_32 (§2.07)].

**A shortcut for the 28 percent zone.** Because the first $244,500 is taxed at 26 percent instead of 28, the tentative minimum tax on a taxable excess above the breakpoint equals 28 percent of the excess minus $4,890 (0.02 x 244,500 = 4,890).

**Worked example (no phase-out).** A single client has AMTI of $150,000 and a regular tax of $13,000. The taxable excess is 150,000 - 90,100 = 59,900. The tentative minimum tax is 0.26 x 59,900 = 15,574. The AMT is 15,574 - 13,000 = 2,574.

**Worked example (phase-out and 28 percent).** A married couple filing jointly has AMTI of $1,080,000. The AMTI over the threshold is 1,080,000 - 1,000,000 = 80,000, so the exemption drops by 0.5 x 80,000 = 40,000, to 140,200 - 40,000 = 100,200. The taxable excess is 1,080,000 - 100,200 = 979,800. The tax is 0.26 x 244,500 = 63,570 on the first slice, plus 979,800 - 244,500 = 735,300 at 28 percent, 0.28 x 735,300 = 205,884, for 63,570 + 205,884 = 269,454. The shortcut agrees: 0.28 x 979,800 = 274,344, and 274,344 - 4,890 = 269,454.

## AMT adjustments and preference items (4.2) {#ch10-amt-adjustments}

The add-backs a Part 1 candidate meets most often:

- **Taxes.** State and local taxes claimed as itemized deductions (income or sales tax plus property tax) are not allowed for the AMT [VERIFY: usc26_56 ((b)(1)(A)(ii))]. A refund of those taxes is then left out of AMTI [VERIFY: usc26_56 ((b)(1)(C))].
- **Standard deduction.** It is not allowed for the AMT, and the overall limit on itemized deductions in section 68 does not apply there either [VERIFY: usc26_56 ((b)(1)(D)-(E))]. The 2025 edition of Pub 17 also lists the new senior deduction among the add-backs [VERIFY: p17_2025 (Adjustments and tax preference items)]; confirm the treatment in the 2026 Form 6251 instructions.
- **Miscellaneous itemized deductions** are disallowed for the AMT [VERIFY: usc26_56 ((b)(1)(A)(i))]. They are also gone for the regular tax, so this rarely matters now.
- **Home mortgage interest** on debt that financed buying, building or substantially improving the client's home (qualified housing interest) stays deductible for the AMT [VERIFY: usc26_56 ((b)(1)(B)(i); (e)(1))].
- **Incentive stock options (ISOs).** For the AMT the favorable regular-tax treatment is switched off, so the spread between the stock's value and the option price is an adjustment in the year the client's rights become transferable or no longer at risk of forfeiture, unless the shares are sold in that same year. The client's AMT basis in the shares rises by the adjustment [VERIFY: usc26_56 ((b)(3))] [VERIFY: p525 (Alternative minimum tax (AMT))].
- **Private activity bond interest.** Interest on specified private activity bonds is tax-exempt for the regular tax but is a preference item for the AMT [VERIFY: usc26_57 ((a)(5)(A), (C))].
- **Other preferences** include depletion beyond the property's adjusted basis and, for older small business stock covered by the statute's 2010 cutoff, 7 percent of the gain excluded under section 1202 [VERIFY: usc26_57 ((a)(1); (a)(7))].

**Worked example (ISO).** In 2026 your client exercises an ISO for 500 shares at an option price of $20 when the shares are worth $48, and keeps the shares past year-end. The spread is 48 - 20 = 28 per share, and 500 x 28 = 14,000 is the 2026 AMT adjustment. Her regular-tax basis is 500 x 20 = 10,000, but her AMT basis is 500 x 48 = 24,000, so a later sale produces a smaller AMT gain than regular gain.

## The minimum tax credit (4.2) {#ch10-minimum-tax-credit}

A client who paid AMT in an earlier year can sometimes recover part of it in a later year through the credit for prior-year minimum tax, figured on Form 8801 [VERIFY: p505 (Table 1-2. Tax Credits for 2026)]. The credit is not a refundable payment: Pub 505 lists it with the credits that reduce tax, not with the refundable credits subtracted later [VERIFY: p505 (Table 1-2. Tax Credits for 2026)]. Any amount not used can carry forward, which is why the preparer of a decedent's final return checks for an unused credit [VERIFY: p559 (Form 8801)].

Not every dollar of past AMT creates a credit. Broadly, AMT caused by items that only shift the timing of income (the ISO adjustment is the classic case) can come back later as a credit, while AMT caused by items that the AMT simply never allows (the standard deduction, state and local taxes) does not. The Form 8801 instructions control the split, so check the current instructions before you advise a client on it.

<!-- FACT-CHECK: minimum tax credit arises from timing (deferral) items, not from exclusion items such as the standard deduction or taxes | usc26_53 not cached; hedged in print to the Form 8801 instructions, not keyed -->

### Practice set: the alternative minimum tax (Q13-Q24)

**Q13.** A single client claims the 2026 standard deduction of $16,100 and has regular taxable income of $180,000. She also received $5,000 of tax-exempt interest on specified private activity bonds. She has no other AMT adjustments or preferences. What is her alternative minimum taxable income?

A. $111,000
B. $185,000
C. $196,100
D. $201,100

<!-- FORMAT: direct -->

### Answer key
**Q13: D** — Correct: the standard deduction is added back [VERIFY: usc26_56 ((b)(1)(D))] and private activity bond interest is a preference item [VERIFY: usc26_57 ((a)(5)(A))], so AMTI is 180,000 + 16,100 + 5,000 = 201,100. Why not the others: A subtracts the single exemption, 201,100 - 90,100 = 111,000, which gives the taxable excess, a later step than AMTI; B adds the bond interest but forgets that the standard deduction is not allowed for the AMT; C adds back the standard deduction but leaves out the private activity bond interest.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-amt-adjustments -->

**Q14.** A single client has 2026 alternative minimum taxable income of $560,000. What is her AMT exemption after the phase-out?

A. $60,100
B. $75,100
C. $90,100
D. $140,200

<!-- FORMAT: direct -->

### Answer key
**Q14: A** — Correct: AMTI over the single threshold is 560,000 - 500,000 = 60,000, the exemption falls by 50 cents per dollar, 0.5 x 60,000 = 30,000 [VERIFY: rp_2025_32 (§4.10)] [VERIFY: pl119_21 (§70107(c)-(d))], and 90,100 - 30,000 = 60,100. Why not the others: B uses the 25 percent reduction rate that applied through 2025, 0.25 x 60,000 = 15,000 and 90,100 - 15,000 = 75,100; C ignores the phase-out, which starts at $500,000 for a single filer; D uses the joint exemption, which applies only to a joint return or a qualifying surviving spouse.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-amt-structure -->

**Q15.** A married couple filing jointly has 2026 alternative minimum taxable income of $1,100,000. What is their AMT exemption after the phase-out?

A. $40,200
B. $90,200
C. $115,200
D. $140,200

<!-- FORMAT: direct -->

### Answer key
**Q15: B** — Correct: AMTI over the $1,000,000 joint threshold is 1,100,000 - 1,000,000 = 100,000, and the exemption falls by half of that, 0.5 x 100,000 = 50,000 [VERIFY: rp_2025_32 (§4.10)] [VERIFY: pl119_21 (§70107(c)-(d))], so 140,200 - 50,000 = 90,200. Why not the others: A reduces the exemption dollar for dollar, 140,200 - 100,000 = 40,200, instead of by 50 cents per dollar; C uses the 25 percent rate that applied through 2025, 0.25 x 100,000 = 25,000 and 140,200 - 25,000 = 115,200; D ignores the phase-out, which the couple's AMTI has passed.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-amt-structure -->

**Q16.** Your client is married and files a separate 2026 return. Her alternative minimum taxable income is $600,000. What is her AMT exemption after the phase-out?

A. $20,100
B. $40,100
C. $45,100
D. $70,100

<!-- FORMAT: direct -->

### Answer key
**Q16: A** — Correct: the separate-return exemption is $70,100 and its phase-out starts at $500,000 [VERIFY: rp_2025_32 (§4.10)], so 600,000 - 500,000 = 100,000, then 0.5 x 100,000 = 50,000, and 70,100 - 50,000 = 20,100. Why not the others: B starts from the single exemption, 90,100 - 50,000 = 40,100, for a married client filing separately; C uses the 25 percent rate that applied through 2025, 0.25 x 100,000 = 25,000 and 70,100 - 25,000 = 45,100; D ignores the phase-out entirely.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-amt-structure -->

**Q17.** For 2026, a single filer's AMT exemption is completely phased out once alternative minimum taxable income reaches

A. $500,000
B. $590,100
C. $680,200
D. $860,400

<!-- FORMAT: incomplete -->

### Answer key
**Q17: C** — Correct: at 50 cents per dollar, the $90,100 exemption lasts for 2 x 90,100 = 180,200 of AMTI above the $500,000 threshold, and 500,000 + 180,200 = 680,200 [VERIFY: rp_2025_32 (§4.10)]. Why not the others: A is where the phase-out begins, not where it ends; B reduces the exemption dollar for dollar, 500,000 + 90,100 = 590,100; D uses the 25 percent rate that applied through 2025, 4 x 90,100 = 360,400 and 500,000 + 360,400 = 860,400.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-amt-structure -->

**Q18.** A single client has 2026 alternative minimum taxable income of $200,000, mostly because of a large ISO adjustment. His regular tax is $21,398. He has no capital gains or qualified dividends. How much AMT does he owe?

A. $7,176
B. $9,374
C. $28,574
D. $30,602

<!-- FORMAT: direct -->

### Answer key
**Q18: A** — Correct: AMTI is below the $500,000 phase-out threshold, so the full $90,100 exemption applies [VERIFY: rp_2025_32 (§4.10)]; the taxable excess is 200,000 - 90,100 = 109,900, all below the 28 percent breakpoint, so the tentative minimum tax is 0.26 x 109,900 = 28,574 [VERIFY: usc26_55 ((b)(1)(A))], and the AMT is the excess over regular tax [VERIFY: usc26_55 ((a))], 28,574 - 21,398 = 7,176. Why not the others: B taxes the whole excess at 28 percent, 0.28 x 109,900 = 30,772 and 30,772 - 21,398 = 9,374, though 28 percent starts only above $244,500 of taxable excess; C reports the full tentative minimum tax instead of its excess over the regular tax; D skips the exemption, 0.26 x 200,000 = 52,000 and 52,000 - 21,398 = 30,602.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-amt-structure -->

**Q19.** A married couple filing jointly has 2026 alternative minimum taxable income of $600,000 and no capital gains or qualified dividends. Their tentative minimum tax is

A. $119,548
B. $123,854
C. $128,744
D. $137,882

<!-- FORMAT: incomplete -->

### Answer key
**Q19: B** — Correct: AMTI is below the $1,000,000 joint threshold, so the full $140,200 exemption applies and the taxable excess is 600,000 - 140,200 = 459,800 [VERIFY: rp_2025_32 (§4.10)]; the first slice is 0.26 x 244,500 = 63,570, the rest is 459,800 - 244,500 = 215,300 at 28 percent, 0.28 x 215,300 = 60,284 [VERIFY: usc26_55 ((b)(1)(A))], and 63,570 + 60,284 = 123,854. Why not the others: A taxes the whole excess at 26 percent, 0.26 x 459,800 = 119,548; C taxes the whole excess at 28 percent, 0.28 x 459,800 = 128,744; D uses the single exemption, 600,000 - 90,100 = 509,900, 509,900 - 244,500 = 265,400, 0.28 x 265,400 = 74,312 and 63,570 + 74,312 = 137,882.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-amt-structure -->

**Q20.** In figuring a 2026 alternative minimum taxable income for an individual who itemizes, each of the following is added back or adjusted **EXCEPT**:

A. interest on the mortgage the client took out to buy her main home
B. state income and local property taxes claimed on Schedule A
C. the spread on an ISO exercised in 2026 with shares kept at year-end
D. tax-exempt interest from specified private activity bonds

<!-- FORMAT: except -->

### Answer key
**Q20: A** — Correct: interest on debt that financed buying, building or substantially improving the client's residence is qualified housing interest and stays deductible for the AMT [VERIFY: usc26_56 ((b)(1)(B)(i); (e)(1))], unlike state and local taxes, which are not allowed for the AMT [VERIFY: usc26_56 ((b)(1)(A)(ii))]. Why not the others: B is wrong because state and local taxes are not allowed for the AMT; C is wrong because the ISO spread is an AMT adjustment in the exercise year when the shares are not sold that year; D is wrong because that interest is a tax preference item.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-amt-adjustments -->

**Q21.** In 2026 your client exercises an incentive stock option for 1,000 shares at an option price of $15 per share. The shares are worth $52 each on the exercise date, her rights in them are immediately transferable, and she still holds them at the end of 2026. She sells them in 2027 for $60 each. What is her 2026 AMT adjustment from the exercise?

A. $15,000
B. $37,000
C. $45,000
D. $52,000

<!-- FORMAT: direct -->

### Answer key
**Q21: B** — Correct: for the AMT the regular-tax ISO rule does not apply, so the spread at exercise is an adjustment in the year the shares become transferable [VERIFY: usc26_56 ((b)(3))] [VERIFY: p525 (Alternative minimum tax (AMT))]: 52 - 15 = 37 per share and 1,000 x 37 = 37,000. Why not the others: A is what she paid for the shares, 1,000 x 15 = 15,000, not the spread; C measures the spread with the 2027 sale price, 1,000 x 45 = 45,000, which belongs to a later year; D uses the full value of the shares, 1,000 x 52 = 52,000, without subtracting the option price.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-amt-adjustments -->

**Q22.** Your client paid AMT on his 2025 return because of an ISO exercise. On his 2026 return he wants to claim the credit for prior-year minimum tax. Which form figures that credit?

A. Form 6251
B. Form 8960
C. Form 8801
D. Form 8959

<!-- FORMAT: direct -->

### Answer key
**Q22: C** — Correct: the credit for prior-year minimum tax, for a client who paid AMT in an earlier year, is figured on Form 8801 [VERIFY: p505 (Table 1-2. Tax Credits for 2026)]. Why not the others: A figures the current year's AMT, not the credit for an earlier year's AMT; B figures the net investment income tax; D figures the Additional Medicare Tax.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-minimum-tax-credit -->

**Q23.** For 2026, the alternative minimum tax an individual reports on the return is

A. the full tentative minimum tax, added on top of the regular tax
B. the regular tax minus the tentative minimum tax, if positive
C. 26 percent of alternative minimum taxable income
D. how much the tentative minimum tax exceeds the regular tax

<!-- FORMAT: incomplete -->

### Answer key
**Q23: D** — Correct: the AMT is imposed only on the amount by which the tentative minimum tax exceeds the regular tax [VERIFY: usc26_55 ((a))]. Why not the others: A adds the whole tentative minimum tax, which would tax the same income twice; B reverses the comparison, so it would charge clients whose regular tax is already the higher figure; C skips the exemption and the comparison with the regular tax.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-amt-structure -->

**Q24.** Each of the following statements about the 2026 AMT computation for an individual is true **EXCEPT**:

A. qualified dividends keep their 0, 15 and 20 percent maximum rates
B. the exemption shrinks by 50 cents for each dollar over the threshold
C. interest on specified private activity bonds is a preference item
D. long-term capital gain is taxed at 26 or 28 percent like other AMTI

<!-- FORMAT: except -->

### Answer key
**Q24: D** — Correct: the AMT keeps the capital gain rate structure, so net capital gain is not pushed into the 26 and 28 percent rates [VERIFY: usc26_55 ((b)(3))]. The other three statements are true: the 50-cent phase-out applies from 2026 [VERIFY: pl119_21 (§70107(c)-(d))], and private activity bond interest is a preference item [VERIFY: usc26_57 ((a)(5)(A))]. Why not the others: A is a true statement, because qualified dividends are part of adjusted net capital gain in that rate structure; B is true for 2026 under the 2025 law, which doubled the old 25 cent rate; C is true because that interest is listed as an item of tax preference.

<!-- TAG: d4 | OUTLINE: 4.2 | TEACH: ch10-amt-structure -->

## The net investment income tax (4.3) {#ch10-niit}

The net investment income tax (NIIT) is a 3.8 percent tax on the *smaller* of two amounts: the client's net investment income, or the amount by which modified adjusted gross income (MAGI) exceeds a threshold [VERIFY: usc26_1411 ((a)(1))]. It is figured on Form 8960 [VERIFY: p17_2025 (Net investment income tax. See Form 8960)].

The thresholds are written into the Code and are not indexed for inflation [VERIFY: usc26_1411 ((b))]:

| Filing status | NIIT threshold |
|---|---|
| Married filing jointly; qualifying surviving spouse | $250,000 |
| Married filing separately | $125,000 |
| Single; head of household | $200,000 |

For this tax, MAGI is adjusted gross income plus any foreign earned income excluded under section 911 (net of the deductions disallowed with it) [VERIFY: usc26_1411 ((d))]. Nonresident aliens are outside the tax [VERIFY: usc26_1411 ((e)(1))].

**What counts as net investment income.** Interest, dividends, annuities, royalties and rents (unless earned in the ordinary course of an active business), income from a passive business or from trading financial instruments, and net gain on selling property not held in an active business, all reduced by the deductions properly allocable to them [VERIFY: usc26_1411 ((c)(1)-(2))]. A gain counts only to the extent it is included in taxable income, so the part of a home-sale gain excluded under section 121 is left out.

**What does not count.** Wages and self-employment income; distributions from qualified retirement plans, 403(b) and 457(b) plans and traditional and Roth IRAs [VERIFY: usc26_1411 ((c)(5))]; and items already taken into account for self-employment tax [VERIFY: usc26_1411 ((c)(6))]. Tax-exempt interest and Social Security benefits are not on the statute's list either.

**Worked example.** A single client has MAGI of $230,000, including $50,000 of interest, dividends and capital gain. MAGI exceeds the threshold by 230,000 - 200,000 = 30,000, which is smaller than the $50,000 of net investment income, so the tax is 0.038 x 30,000 = 1,140.

## The Additional Medicare Tax (4.3) {#ch10-additional-medicare-tax}

The Additional Medicare Tax is 0.9 percent of wages above a threshold [VERIFY: usc26_3101 ((b)(2))] and 0.9 percent of self-employment income above the same threshold [VERIFY: usc26_1401 ((b)(2)(A))]. Railroad retirement (RRTA) compensation is covered too, compared with the threshold on its own [VERIFY: p505 (Additional Medicare Tax)]. It is figured on Form 8959 [VERIFY: p17_2025 (Additional Medicare tax. See Form 8959)].

The thresholds look like the NIIT thresholds with one trap: a qualifying surviving spouse uses $200,000 here, not $250,000 [VERIFY: p505 (Additional Medicare Tax; Threshold Amount chart)]. For 2026:

| Filing status | Additional Medicare Tax threshold |
|---|---|
| Married filing jointly | $250,000 |
| Married filing separately | $125,000 |
| Single; head of household; qualifying surviving spouse | $200,000 |

Four mechanics come up on the exam:

1. **Joint returns combine both spouses.** The couple's combined wages are compared with the $250,000 threshold [VERIFY: usc26_3101 ((b)(2)(A))].
2. **Employers withhold on a flat $200,000.** An employer must withhold the 0.9 percent on wages it pays an employee above $200,000 in 2026, whatever filing status the employee will use [VERIFY: p505 (in excess of $200,000 in 2026)]. Withholding is a payment toward the tax figured on the return, so it can be too much or too little.
3. **Wages reduce the self-employment threshold.** When a client has both, the self-employment threshold is cut by the client's wages, but not below zero [VERIFY: usc26_1401 ((b)(2)(B))]. A self-employment loss does not reduce wages for this tax [VERIFY: p505 (self-employment loss should not be considered)].
4. **No deduction.** The one-half-of-self-employment-tax deduction leaves the Additional Medicare Tax out (Chapter 5).

**Worked example.** A married couple filing jointly earns wages of $210,000 (one spouse) and $90,000 (the other). Combined wages exceed the threshold by 210,000 + 90,000 - 250,000 = 50,000, so the tax is 0.009 x 50,000 = 450. The first spouse's employer withholds on the wages above $200,000: 0.009 x 10,000 = 90. The couple pays the rest with the return.

**Worked example (wages plus self-employment).** A single client has wages of $180,000 and self-employment income of $60,000. The threshold for the self-employment income is 200,000 - 180,000 = 20,000, so 60,000 - 20,000 = 40,000 is subject to the tax: 0.009 x 40,000 = 360.

### Practice set: NIIT and the Additional Medicare Tax (Q25-Q36)

**Q25.** A single client has 2026 modified adjusted gross income of $260,000, which includes $45,000 of net investment income. What is her net investment income tax?

A. $380
B. $1,305
C. $1,710
D. $2,280

<!-- FORMAT: direct -->

### Answer key
**Q25: C** — Correct: MAGI exceeds the $200,000 single threshold by 260,000 - 200,000 = 60,000 [VERIFY: usc26_1411 ((b)(3))], the smaller of that excess and her $45,000 of net investment income is 45,000, and 0.038 x 45,000 = 1,710 [VERIFY: usc26_1411 ((a)(1))]. Why not the others: A uses the $250,000 joint threshold, 0.038 x 10,000 = 380, for a single filer; B applies the 2.9 percent Medicare rate, 0.029 x 45,000 = 1,305, instead of 3.8 percent; D taxes the MAGI excess, 0.038 x 60,000 = 2,280, though the tax applies to the smaller of the two amounts.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-niit -->

**Q26.** A married couple filing jointly has 2026 modified adjusted gross income of $290,000, including $70,000 of dividends and capital gains. What is their net investment income tax?

A. $1,160
B. $1,520
C. $2,660
D. $3,420

<!-- FORMAT: direct -->

### Answer key
**Q26: B** — Correct: MAGI exceeds the $250,000 joint threshold by 290,000 - 250,000 = 40,000 [VERIFY: usc26_1411 ((b)(1))], which is smaller than the $70,000 of net investment income, so the tax is 0.038 x 40,000 = 1,520 [VERIFY: usc26_1411 ((a)(1))]. Why not the others: A applies the 2.9 percent Medicare rate, 0.029 x 40,000 = 1,160, instead of 3.8 percent; C taxes all the investment income, 0.038 x 70,000 = 2,660, though the smaller MAGI excess controls; D uses the $200,000 single threshold, 0.038 x 90,000 = 3,420, for a joint return.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-niit -->

**Q27.** For a client whose MAGI is above the threshold, all of the following are included in 2026 net investment income **EXCEPT**:

A. interest on a bank certificate of deposit
B. dividends on shares held in a taxable brokerage account
C. royalties from a book the client wrote years ago
D. a taxable distribution from the client's traditional IRA

<!-- FORMAT: except -->

### Answer key
**Q27: D** — Correct: distributions from IRAs and qualified retirement plans are excluded from net investment income [VERIFY: usc26_1411 ((c)(5))], while interest, dividends and royalties are on the statute's list [VERIFY: usc26_1411 ((c)(1))]. Why not the others: A is wrong because interest is on the statute's list of investment income; B is wrong because dividends are on the same list; C is wrong because royalties are listed too when they do not come from an active trade or business.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-niit -->

**Q28.** Which of the following items received by a high-income client in 2026 is part of net investment income?

A. wages from the client's salaried job
B. net earnings from a sole proprietorship the client runs full time
C. a distribution from the client's employer's 401(k) plan
D. gain on selling a vacation cabin held for personal use

<!-- FORMAT: direct -->

### Answer key
**Q28: D** — Correct: net gain from disposing of property not held in an active trade or business is investment income, and a personal vacation cabin is such property [VERIFY: usc26_1411 ((c)(1)(A)(iii))], whereas income from an active business is left out [VERIFY: usc26_1411 ((c)(6))]. Why not the others: A is wrong because wages are not on the list of investment income and are reached by the Additional Medicare Tax instead; B is wrong because income from an active business the client runs is not investment income; C is wrong because qualified plan distributions are excluded.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-niit -->

**Q29.** A married couple filing jointly sold their main home in 2026 for a $640,000 gain and meet the ownership and use tests for the $500,000 exclusion. Their 2026 MAGI, including the taxable part of the gain, is $400,000. They have no other investment income. What is their net investment income tax?

A. $1,350
B. $5,320
C. $5,700
D. $24,320

<!-- FORMAT: direct -->

### Answer key
**Q29: B** — Correct: only the taxable part of the gain counts, 640,000 - 500,000 = 140,000 [VERIFY: usc26_121 ((b)(2))] [VERIFY: usc26_1411 ((c)(1)(A)(iii))]; MAGI exceeds the joint threshold by 400,000 - 250,000 = 150,000 [VERIFY: usc26_1411 ((b)(1))], the smaller amount is 140,000, and 0.038 x 140,000 = 5,320. Why not the others: A applies the 0.9 percent Additional Medicare rate, 0.009 x 150,000 = 1,350; C taxes the MAGI excess, 0.038 x 150,000 = 5,700, as if the excluded gain were investment income that made the excess the smaller figure; D taxes the whole gain, 0.038 x 640,000 = 24,320, ignoring both the exclusion and the threshold.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-niit -->

**Q30.** For 2026, the net investment income tax threshold for a qualifying surviving spouse is modified adjusted gross income of

A. $125,000
B. $200,000
C. $250,000
D. $300,000

<!-- FORMAT: incomplete -->

### Answer key
**Q30: C** — Correct: the NIIT threshold for a surviving spouse is the same as for a joint return, $250,000 [VERIFY: usc26_1411 ((b)(1))] [VERIFY: p505 (Net Investment Income Tax; Qualifying surviving spouse)]. Why not the others: A is the threshold for a married person filing separately; B is the Additional Medicare Tax threshold for a qualifying surviving spouse, which differs from the NIIT figure; D is the joint threshold for the tips and overtime deductions, a different provision.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-niit -->

**Q31.** A single client earns 2026 wages of $260,000 from one employer and has no self-employment income. What is her Additional Medicare Tax?

A. $540
B. $1,215
C. $2,280
D. $2,340

<!-- FORMAT: direct -->

### Answer key
**Q31: A** — Correct: wages exceed the $200,000 single threshold by 260,000 - 200,000 = 60,000 [VERIFY: usc26_3101 ((b)(2)(C))], and 0.009 x 60,000 = 540. Why not the others: B uses the $125,000 separate-return threshold, 260,000 - 125,000 = 135,000 and 0.009 x 135,000 = 1,215; C applies the 3.8 percent NIIT rate, 0.038 x 60,000 = 2,280, to wages; D taxes every dollar of wages, 0.009 x 260,000 = 2,340, ignoring the threshold.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-additional-medicare-tax -->

**Q32.** A married couple files jointly for 2026. One spouse earns wages of $190,000 and the other earns wages of $150,000, each from a different employer. Neither has self-employment income. What is their Additional Medicare Tax?

A. $810
B. $1,260
C. $3,060
D. $3,420

<!-- FORMAT: direct -->

### Answer key
**Q32: A** — Correct: a joint return compares the couple's combined wages, 190,000 + 150,000 = 340,000, with the $250,000 joint threshold [VERIFY: usc26_3101 ((b)(2)(A))], so 340,000 - 250,000 = 90,000 and 0.009 x 90,000 = 810; neither employer withheld any, because each paid less than $200,000. Why not the others: B uses the $200,000 threshold for single filers, 340,000 - 200,000 = 140,000 and 0.009 x 140,000 = 1,260; C taxes all the wages, 0.009 x 340,000 = 3,060; D applies the 3.8 percent NIIT rate to the excess, 0.038 x 90,000 = 3,420.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-additional-medicare-tax -->

**Q33.** An employer must begin withholding the 0.9 percent Additional Medicare Tax from an employee's 2026 wages once the wages it pays that employee exceed

A. $125,000, if the employee will file a separate return
B. $250,000, if the employee is married and will file jointly
C. $200,000 for a single employee and $250,000 for a married one
D. $200,000, whatever filing status the employee will use

<!-- FORMAT: incomplete -->

### Answer key
**Q33: D** — Correct: the employer withholds the 0.9 percent on wages it pays above $200,000 in 2026 and does not look at the employee's filing status [VERIFY: p505 (in excess of $200,000 in 2026)]. Why not the others: A applies the separate-return liability threshold to the employer's withholding duty; B applies the joint liability threshold, which matters on the return, not for withholding; C mixes the two rules, though the employer uses one figure for every employee.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-additional-medicare-tax -->

**Q34.** A single client has 2026 wages of $150,000. Her net earnings from self-employment, already figured on Schedule SE after the 92.35 percent step, are $120,000. What is her Additional Medicare Tax?

A. $630
B. $1,080
C. $1,305
D. $2,660

<!-- FORMAT: direct -->

### Answer key
**Q34: A** — Correct: her wages are below $200,000, so none of them is taxed, but they reduce the self-employment threshold [VERIFY: usc26_1401 ((b)(2)(A)(iii), (B))] to 200,000 - 150,000 = 50,000, leaving 120,000 - 50,000 = 70,000 of self-employment income taxed, and 0.009 x 70,000 = 630; the $120,000 is already the post-92.35 percent figure [VERIFY: usc26_1402 ((a)(12))], so it is not reduced again. Why not the others: B taxes all the self-employment income, 0.009 x 120,000 = 1,080, as if the threshold had been used up; C uses the $125,000 separate-return threshold, 150,000 - 125,000 = 25,000 of wages plus all 120,000 of self-employment income, 25,000 + 120,000 = 145,000 and 0.009 x 145,000 = 1,305; D applies the 3.8 percent NIIT rate, 0.038 x 70,000 = 2,660.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-additional-medicare-tax -->

**Q35.** The 0.9 percent Additional Medicare Tax can apply to each of the following **EXCEPT**:

A. wages above the threshold for the client's filing status
B. qualified dividends and long-term capital gains
C. self-employment income above the threshold
D. railroad retirement (RRTA) compensation above the threshold

<!-- FORMAT: except -->

### Answer key
**Q35: B** — Correct: the Additional Medicare Tax reaches Medicare wages, RRTA compensation and self-employment income [VERIFY: p505 (Additional Medicare Tax)]; investment income is reached instead by the 3.8 percent NIIT [VERIFY: usc26_1411 ((a)(1))]. Why not the others: A is wrong because wages above the threshold are the main target of the tax; C is wrong because the tax applies to self-employment income too; D is wrong because RRTA compensation is covered and compared with the threshold on its own.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-additional-medicare-tax -->

**Q36.** Which of the following individuals is **NOT** subject to the net investment income tax, however large his or her investment income?

A. a U.S. citizen who lives and works abroad
B. a resident alien who holds a green card
C. a married individual who files a separate return
D. a nonresident alien

<!-- FORMAT: except -->

### Answer key
**Q36: D** — Correct: the NIIT does not apply to a nonresident alien [VERIFY: usc26_1411 ((e)(1))], and for everyone else excluded foreign earned income is added back to MAGI [VERIFY: usc26_1411 ((d))]. Why not the others: A is wrong because a citizen abroad is still covered, and an excluded foreign earned income amount is even added back to MAGI; B is wrong because a resident alien is taxed like a citizen; C is wrong because a separate filer is covered, with the lower $125,000 threshold.

<!-- TAG: d4 | OUTLINE: 4.3 | TEACH: ch10-niit -->

## Income in respect of a decedent (4.4) {#ch10-ird}

Income in respect of a decedent (IRD) is income the decedent was entitled to but that did not belong on the final return under the decedent's accounting method [VERIFY: p559 (Income in Respect of a Decedent)]. For a cash-method individual, that means income earned before death and collected after it. The Code lists IRD as an item of gross income [VERIFY: usc26_61 ((a)(13))].

Common examples [VERIFY: p559 (Specific Types of Income in Respect of a Decedent)]:

- wages, bonuses or commissions earned before death and paid afterward;
- the gain on a sale the decedent made before death but was not paid for;
- remaining installment payments on an installment sale the decedent made;
- interest on Series EE or I savings bonds that accrued before death and was not reported, unless the executor elects to put it on the final return;
- a traditional IRA or similar account, to the extent of the decedent's untaxed balance.

**Who reports it.** IRD is taxed to whoever receives it: the estate if the estate collects it, or the beneficiary who inherits the right and collects it, in the year received [VERIFY: p559 (How To Report)].

**Character carries over.** IRD keeps the character it would have had to the decedent. A gain that would have been capital gain to the decedent is capital gain to the recipient [VERIFY: p559 (Character of income)].

**No step-up.** A right to IRD does not take a date-of-death basis [VERIFY: usc26_1014 ((c))]. That is the point of the rule: income the decedent earned but was never taxed on is still taxed once.

**Selling or giving away the right.** A recipient who transfers the right to IRD must include the larger of the sale price and the right's fair market value; a gift of the right triggers income equal to its fair market value [VERIFY: p559 (Transfer of right to income)].

**Worked example.** A cash-method client sold investment land she had owned for years for $90,000, payable in 30 days. Her basis was $70,000. She died before the buyer paid, and her estate collected the $90,000. The estate reports 90,000 - 70,000 = 20,000 of IRD, and it is long-term capital gain, just as it would have been to her.

## The deduction for estate tax on IRD (4.4) {#ch10-ird-estate-tax-deduction}

IRD can be taxed twice: once in the estate tax (it is part of the gross estate) and again as income to the recipient. To soften that, the recipient may deduct the estate tax attributable to the IRD [VERIFY: p559 (Estate Tax Deduction)]. Three points:

1. **The estate tax that qualifies** is the actual estate tax (after credits) minus the estate tax figured without the net value of the IRD. Net value is IRD minus deductions in respect of a decedent [VERIFY: p559 (Deductible estate tax)].
2. **The recipient's share** is the estate tax value of the IRD the recipient includes in income, divided by the estate tax value of all IRD, times the qualifying estate tax [VERIFY: p559 (Recipient's deductible part)].
3. **How it is claimed.** An individual takes it as an itemized deduction, in the same year the IRD is included in income [VERIFY: p559 (Estate Tax Deduction)]. An estate claims it on Form 1041.

Deductions in respect of a decedent (business expenses, interest or taxes the decedent owed but did not pay) work the same way in reverse: the estate or the heir who pays them deducts them [VERIFY: p559 (Deductions in Respect of a Decedent)].

**Worked example.** The estate tax after credits was $90,000. Without the net IRD it would have been $72,000, so 90,000 - 72,000 = 18,000 qualifies. The estate held $60,000 of IRD in all, and your client collected $45,000 of it. Her share is 45,000 / 60,000 = 0.75, and 0.75 x 18,000 = 13,500 is her itemized deduction for the year she reports the $45,000.

### Practice set: income in respect of a decedent (Q37-Q44)

**Q37.** Which of the following is income in respect of a decedent?

A. life insurance proceeds paid to the decedent's daughter
B. a final paycheck for work done before death but paid after it
C. interest a CD earns in the months after the owner's death
D. the date-of-death value of stock the decedent owned

<!-- FORMAT: direct -->

### Answer key
**Q37: B** — Correct: wages earned before death and paid after it are IRD, taxable to whoever receives them [VERIFY: p559 (Wages)]. Why not the others: A is wrong because life insurance paid by reason of death is generally excluded from income; C is wrong because interest that accrues after death is ordinary income to the new owner, not IRD; D is wrong because stock owned at death is property that takes a date-of-death basis, not a right to income.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch10-ird -->

**Q38.** A self-employed consultant who used the cash method died in March 2026 with $18,000 of fees billed but not yet collected. His estate collected $6,000 of the fees in 2026 and then distributed the right to the remaining $12,000 to his son, who collected it in 2027. The $12,000 is reported

A. on the consultant's final 2026 Form 1040
B. on the estate's 2026 income tax return, Form 1041
C. split equally between the estate and the son for 2027
D. by the son, in his income for 2027

<!-- FORMAT: incomplete -->

### Answer key
**Q38: D** — Correct: when the estate passes the right to IRD to a beneficiary who then collects it, the beneficiary reports it in the year received [VERIFY: p559 (How To Report)]. Why not the others: A is wrong because uncollected fees of a cash-method taxpayer are not includible on the final return; B is wrong because the estate reports only the $6,000 it collected itself; C is wrong because no rule splits IRD by halves between the estate and an heir.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch10-ird -->

**Q39.** Your client's father, a cash-method taxpayer, sold investment land he had held for 10 years for $60,000, payable 30 days later. His basis was $35,000. He died before the buyer paid, and his estate collected the $60,000. The estate reports

A. nothing, because the land's basis steps up to its $60,000 value at death
B. $25,000 of ordinary income
C. $25,000 of long-term capital gain
D. $60,000 of ordinary income

<!-- FORMAT: direct -->

### Answer key
**Q39: C** — Correct: the IRD is the gain the father would have had, 60,000 - 35,000 = 25,000, and it keeps the character it would have had to him, long-term capital gain [VERIFY: p559 (Character of income)], and a right to IRD gets no date-of-death basis [VERIFY: usc26_1014 ((c))]. Why not the others: A gives the right to income a date-of-death basis, which the Code denies for IRD; B gets the amount right but drops the capital character; D ignores the father's basis and also drops the character.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch10-ird -->

**Q40.** A decedent's estate tax after credits was $150,000. Without the $100,000 net value of the estate's IRD, the estate tax would have been $130,000. Your client, a beneficiary, received IRD with an estate tax value of $40,000 and includes it in his 2026 income. What deduction for estate tax can he claim?

A. $8,000
B. $20,000
C. $52,000
D. $60,000

<!-- FORMAT: direct -->

### Answer key
**Q40: A** — Correct: the qualifying estate tax is 150,000 - 130,000 = 20,000 [VERIFY: p559 (Deductible estate tax)], his share is 40,000 / 100,000 = 0.4 [VERIFY: p559 (Recipient's deductible part)], and 0.4 x 20,000 = 8,000. Why not the others: B gives him the whole qualifying estate tax, though he received only part of the IRD; C applies his share to the estate tax figured without the IRD, 0.4 x 130,000 = 52,000; D applies his share to the total estate tax, 0.4 x 150,000 = 60,000, instead of only the tax caused by the IRD.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch10-ird-estate-tax-deduction -->

**Q41.** An individual beneficiary who includes IRD in income claims the deduction for the federal estate tax attributable to that income

A. as an above-the-line adjustment on Schedule 1
B. as a nonrefundable credit against income tax
C. only if the estate itself owed no estate tax
D. as an itemized deduction, in the year the IRD is included

<!-- FORMAT: incomplete -->

### Answer key
**Q41: D** — Correct: an individual can take the deduction only as an itemized deduction, and only for the same year the IRD is included in income [VERIFY: p559 (Estate Tax Deduction)]. Why not the others: A treats it as an adjustment to income, which it is not; B turns a deduction into a credit; C reverses the rule, since the deduction exists only because the estate paid estate tax on the IRD.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch10-ird-estate-tax-deduction -->

**Q42.** A cash-method decedent bought Series EE savings bonds for $2,000 and never reported the interest. At death $900 of interest had accrued, and the executor did not elect to report it on the final return. The decedent's daughter inherited the bonds and cashed them in 2026 for $3,500. How much interest does she report?

A. $600
B. $900
C. $1,500
D. $3,500

<!-- FORMAT: direct -->

### Answer key
**Q42: C** — Correct: without the executor's election, the interest accrued before death is IRD and all interest before and after death is income to the transferee [VERIFY: p559 (U.S. savings bonds acquired from decedent)], so she reports 3,500 - 2,000 = 1,500. Why not the others: A reports only the interest earned after death, 1,500 - 900 = 600, which would be right only if the executor had made the election; B reports only the interest accrued before death; D includes the decedent's $2,000 cost, which is a return of his investment, not interest.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch10-ird -->

**Q43.** All of the following are income in respect of a decedent **EXCEPT**:

A. the decedent's traditional IRA balance paid to a beneficiary
B. gain an heir realizes selling stock the decedent owned at death
C. savings bond interest accrued before death, with no election made
D. an installment payment on a sale the decedent made before death

<!-- FORMAT: except -->

### Answer key
**Q43: B** — Correct: stock owned at death is property, not a right to income, and it takes a basis equal to its value at death, so the heir's later gain is the heir's own capital gain [VERIFY: usc26_1014 ((a)(1))], while an inherited traditional IRA is IRD up to the decedent's taxable balance [VERIFY: p559 (Inherited individual retirement arrangements (IRAs))]. Why not the others: A is wrong because an inherited traditional IRA is taxed to the beneficiary as IRD up to the decedent's taxable balance; C is wrong because unreported pre-death bond interest is IRD when no election is made; D is wrong because installment payments on the decedent's own sale are IRD to the recipient.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch10-ird -->

**Q44.** A beneficiary who sells her right to collect an item of IRD to an unrelated buyer must include in income

A. the greater of the price received or the right's fair market value
B. only the price she receives, since a sale is a separate transaction
C. nothing, because inherited rights take a stepped-up basis
D. the price she receives minus the right's value at the date of death

<!-- FORMAT: incomplete -->

### Answer key
**Q44: A** — Correct: transferring a right to IRD makes the transferor include the greater of what is received or the right's fair market value [VERIFY: p559 (Transfer of right to income)], and the right has no stepped-up basis [VERIFY: usc26_1014 ((c))]. Why not the others: B ignores the fair market value floor when the price is lower; C gives the right a stepped-up basis, which IRD does not get; D subtracts a date-of-death value as if the right had a stepped-up basis.

<!-- TAG: d4 | OUTLINE: 4.4 | TEACH: ch10-ird -->
