# Chapter 13: Estate, Gift and International Information Returns

<!-- drafting-notes: Domain d6, 65 items: 6.1 estate tax x20 (Q1-Q20), 6.2 Forms 706 and 1041 x10 (Q21-Q30), 6.3 gift tax and GST x20 (Q31-Q50), 6.4 international information reporting x15 (Q51-Q65). Formats: 36 direct, 17 incomplete sentence, 12 EXCEPT or NOT. Drafted 2026-11-17 per WRITER-BRIEF.md. Every 2026 figure is read in tools/refcache (KEY-FACTS-2026 section 8; Rev. Proc. 2025-32 sections 2.14, 4.01 Table 5, 4.41, 4.42, 4.47, 4.51; IRC 2001, 2010, 2056, 2503, 2513, 6012, 6038D, 6072, 1411 on LII; 26 CFR 1.6038D-2; 31 CFR 1010.350; the IRS FBAR/8938 comparison page). Prior-year Pub 559 (2025), Pub 550 (2025) and the 2025 Form 1040 instructions supply rules only (gross estate contents, the 9-month Form 706 due date and Form 4768, the Form 709 due date, the five-year portability relief, Form 1041 extension and estimated tax, GST definitions, Forms 3520/5471/8865 purposes), never a 2026 number. Not cached, so not keyed: IRC 2031-2046 text (alternate valuation period, 2035 three-year rule detail, 2039, 2040, 2042), 6075 (706/709 due dates in the Code), the 2026 Form 706/709/1041/3520/5471/8865 instructions, the 2026 inflation-adjusted FBAR penalty amounts and the Form 3520 threshold for gifts from foreign individuals. Figure F6 (estate tax computation) is drawn and placed in the estate tax overview section. No fictional personal names are used; clients are described by role. -->

This chapter covers the returns that sit at the edges of an individual's tax life: the estate tax return a client's executor files after death, the income tax return the estate itself files while it is being settled, the gift tax return a client files after a large gift, and the foreign information returns that report accounts and interests outside the United States. These are transfer taxes and disclosure rules more than income tax rules, and the exam tests them mostly through thresholds, due dates and short computations. The rules here are what the exam expects for tax year 2026. They are exam practice, not advice for anyone's own return, so check the current instructions before you apply them to a real client.

Public Law 119-21 (the 2025 reconciliation act, commonly called the One, Big, Beautiful Bill Act) raised the basic exclusion amount for the estate and gift taxes to $15,000,000 for 2026, with inflation adjustments starting in 2027 [VERIFY: usc26_2010 ((c)(3)(A)-(B))] [VERIFY: rp_2025_32 (§2.14)]. Every estate and gift computation in this chapter uses that figure.

## How the federal estate tax works (6.1) {#ch13-estate-tax-overview}

The estate tax is a tax on the transfer of property at death. It is not a tax on the people who inherit. The Code imposes it on the taxable estate of every decedent who was a citizen or resident of the United States [VERIFY: usc26_2001 ((a))], and the executor (the personal representative) figures it and pays it out of the estate.

The computation runs in five steps:

1. **Gross estate.** Start with everything the decedent owned, or is treated as owning, at death.
2. **Taxable estate.** Subtract the allowed deductions: funeral expenses, debts, the marital deduction, the charitable deduction and state death taxes.
3. **Add adjusted taxable gifts.** These are the taxable gifts the decedent made after 1976 that are not already part of the gross estate [VERIFY: usc26_2001 ((b))].
4. **Tentative tax.** Apply the rate schedule to the total, then subtract the gift tax that would have been payable on those lifetime gifts [VERIFY: usc26_2001 ((b)(1)-(2))].
5. **Applicable credit.** Subtract the unified credit [VERIFY: usc26_2010 ((a))]. The credit can wipe out the tax but never creates a refund, because it cannot exceed the tax [VERIFY: usc26_2010 ((d))].

Why add lifetime gifts back in? The gift tax and the estate tax share one rate schedule and one exclusion. Adding the gifts puts the estate in the bracket it would have reached if everything had passed at death, and subtracting the gift tax already counted keeps the same dollars from being taxed twice.

**The rate schedule.** The schedule climbs from 18 percent on the first $10,000. For any amount above $1,000,000, the tentative tax is $345,800 plus 40 percent of the excess over $1,000,000 [VERIFY: usc26_2001 ((c))]. Because the 2026 exclusion is far above $1,000,000, every dollar that is actually taxed is taxed at 40 percent.

Figure F6 puts the five steps in one column, with the worked example from later in this chapter at the foot.

![Figure F6. The estate tax computation for a 2026 decedent, from the gross estate to the estate tax, with a worked example.](../figures/src/f06-estate-tax-computation.svg "Figure F6"){width=6.5in}

*Figure: original illustration by the author.*

## What goes into the gross estate (6.1) {#ch13-gross-estate}

The gross estate is broader than the probate estate. A beneficiary designation or a survivorship deed can keep an asset out of probate court, but it does not keep the asset out of the gross estate. The main pieces are these [VERIFY: p559 (Estate Tax: Gross estate)]:

- **Property the decedent owned** in whole or in part at death: cash, securities, real estate, business interests and personal effects.
- **Life insurance on the decedent's life** when the proceeds are payable to the estate, or when the decedent owned the policy, even if the proceeds go straight to an heir. A policy that someone else bought, owned and named as payee is outside the gross estate.
- **Annuities and retirement benefits** payable to the estate or to heirs. The Code's marital deduction rules refer to survivor annuities that are included in the gross estate [VERIFY: usc26_2056 ((b)(7)(C))], and a traditional IRA that names a child as beneficiary is counted the same way.
- **Certain transfers within 3 years before death.** Some property the decedent gave away during the last 3 years of life is pulled back in. A life insurance policy handed to a child shortly before death is the classic case, so check the current Form 706 instructions when a client's planning depends on it.

<!-- FACT-CHECK: IRAs and other retirement benefits payable to heirs are part of the gross estate | p559 (Estate Tax: Gross estate) lists certain annuities payable to heirs; usc26_2056 (b)(7)(C) refers to annuities included under section 2039 (not cached) -->
<!-- FACT-CHECK: a life insurance policy transferred within 3 years before death can be pulled back into the gross estate | p559 (Estate Tax: Gross estate) lists certain property transferred within 3 years; section 2035 itself not cached -->

**Jointly owned property.** How much of a joint asset counts depends on who the co-owners are:

- **Spouses as the only joint owners.** When a married couple holds property as tenants by the entirety, or as joint tenants with right of survivorship and no one else is on the title, one-half of the value is included in the first spouse's gross estate. It does not matter who paid [VERIFY: p559 (Qualified joint interest)].
- **Other joint owners**, such as a parent and child or two siblings. The decedent's share of the value follows the decedent's share of the purchase price [VERIFY: p559 (Joint interest)].

**Worked example.** Two sisters bought a lake lot for $80,000 as joint tenants with right of survivorship. The older sister paid $20,000 and the younger paid $60,000. The younger sister died in 2026, when the lot was worth $140,000. Her share of the price was 60,000 / 80,000 = 0.75, so her gross estate includes 0.75 x 140,000 = 105,000, or $105,000.

<!-- FACT-CHECK: for non-spouse joint tenants the included share follows the decedent's contribution to the price | p559 (Basis of Inherited Property: Joint interest example uses a 3/4 share based on payment); section 2040 not cached -->

**Valuation.** Property goes into the gross estate at its fair market value on the date of death. The executor may instead elect an alternate valuation date, or special-use valuation for qualifying farm or business real estate, and the heir's basis then follows the value the estate used [VERIFY: p559 (Basis of Inherited Property)] [VERIFY: usc26_1014 ((a)(1)-(3))]. The alternate valuation rules are in the Form 706 instructions; check them before you use the election. Special-use valuation has a dollar cap: for a decedent dying in 2026, the election cannot reduce the value of the qualified real property by more than $1,460,000 in total [VERIFY: rp_2025_32 (§4.41)].

## Deductions and the taxable estate (6.1) {#ch13-taxable-estate}

The taxable estate is the gross estate minus the allowed deductions [VERIFY: p559 (Estate Tax: Taxable estate)]:

- funeral costs the estate pays;
- debts owed by the decedent at death;
- the marital deduction;
- the charitable deduction for property passing to charity or to a government for public purposes;
- the state death tax deduction for estate, inheritance and similar taxes paid to a state because of the death.

Lifetime taxable gifts are never on this list. They are added to the taxable estate as adjusted taxable gifts, not subtracted.

**The marital deduction.** Property that passes from the decedent to a surviving spouse is deducted in full, to the extent it is included in the gross estate. There is no dollar cap [VERIFY: usc26_2056 ((a))]. Property "passes" to the spouse by will, by inheritance, by survivorship on joint property and as life insurance proceeds payable to the spouse, among other routes [VERIFY: usc26_2056 ((c))].

**The terminable interest rule.** A spouse's interest that ends on some later event, with the property then going to someone else, generally does not earn the deduction [VERIFY: usc26_2056 ((b)(1))]. A life estate for the spouse with the remainder to the decedent's children is the standard example. The rule exists because the marital deduction only defers tax: Congress wants property that escapes tax at the first death to be in a position to be taxed at the second. There are exceptions:

- a condition that the spouse survive by up to 6 months, or not die in a common disaster, does not spoil the deduction if the spouse does survive [VERIFY: usc26_2056 ((b)(3))];
- a life income interest paired with a power for the spouse alone to appoint the property qualifies [VERIFY: usc26_2056 ((b)(5))];
- **qualified terminable interest property (QTIP).** The spouse must be entitled to all the income for life, paid at least once a year, and no one may have a power to send the property to anyone else during the spouse's life. The executor elects QTIP treatment on the estate tax return, and the election cannot be revoked [VERIFY: usc26_2056 ((b)(7)(B))]. QTIP lets a client in a second marriage support the spouse for life and still choose who receives the remainder.

**A spouse who is not a U.S. citizen.** No marital deduction is allowed for property passing to a non-citizen spouse unless it passes in a qualified domestic trust (QDOT) [VERIFY: usc26_2056 ((d)(1)-(2))]. Property left outright can still qualify if it is transferred to a QDOT before the estate tax return is filed [VERIFY: usc26_2056 ((d)(2)(B))].

**Worked example.** A client died in 2026 with a gross estate of $19,000,000. Funeral expenses and debts were $250,000. He left $3,000,000 outright to his wife, a U.S. citizen, and $500,000 to a public charity. The taxable estate is 19,000,000 - 250,000 = 18,750,000, then 18,750,000 - 500,000 = 18,250,000 for the charity, then 18,250,000 - 3,000,000 = 15,250,000 for the marital deduction, or $15,250,000.

## The unified credit and the tax computation (6.1) {#ch13-unified-credit}

The applicable credit amount is the tentative tax that the rate schedule would produce on the applicable exclusion amount [VERIFY: usc26_2010 ((c)(1))]. The applicable exclusion amount is the basic exclusion amount plus, for a surviving spouse, any deceased spousal unused exclusion (DSUE) amount [VERIFY: usc26_2010 ((c)(2))]. For 2026 the basic exclusion amount is $15,000,000 [VERIFY: usc26_2010 ((c)(3)(A))].

Figure the 2026 credit from the rate schedule: 15,000,000 - 1,000,000 = 14,000,000, then 0.40 x 14,000,000 = 5,600,000, then 345,800 + 5,600,000 = 5,945,800. The applicable credit for a 2026 decedent with no DSUE amount is $5,945,800 [VERIFY: usc26_2001 ((c))]. The credit is reduced if the decedent used the old specific gift tax exemption on gifts made after September 8, 1976 [VERIFY: usc26_2010 ((b))]; few current estates have that.

**The shortcut.** When the taxable estate plus adjusted taxable gifts is above $15,000,000 and no gift tax was actually paid on the lifetime gifts, the estate tax equals 40 percent of the excess over $15,000,000. Continuing the worked example above (taxable estate $15,250,000, no lifetime taxable gifts): 15,250,000 - 15,000,000 = 250,000, and 0.40 x 250,000 = 100,000, so the estate owes $100,000.

**With lifetime gifts.** Add the adjusted taxable gifts before you compare with the exclusion. A widow who died in 2026 with a taxable estate of $12,500,000 and $3,500,000 of post-1976 taxable gifts (no gift tax paid, gifted property not in the gross estate) has a tax base of 12,500,000 + 3,500,000 = 16,000,000. Then 16,000,000 - 15,000,000 = 1,000,000 and 0.40 x 1,000,000 = 400,000. The gifts used part of the exclusion during life, so they are not subtracted from the exclusion again.

**One more 2026 number.** An estate that qualifies to pay part of its estate tax in installments under section 6166 pays a reduced "2-percent" interest rate on the tax attributable to the first $1,940,000 for a 2026 decedent [VERIFY: rp_2025_32 (§4.51)]. Do not confuse that figure with the $1,460,000 special-use valuation cap.

## Portability: the deceased spousal unused exclusion (6.1) {#ch13-portability}

When everything passes to a surviving spouse, the marital deduction makes the first spouse's taxable estate small or zero, and most of the first spouse's exclusion would go unused. Portability lets the survivor keep it.

The DSUE amount is the smaller of two figures [VERIFY: usc26_2010 ((c)(4))]:

1. the basic exclusion amount; or
2. the deceased spouse's applicable exclusion amount minus the amount on which that spouse's tentative tax was figured (the taxable estate plus adjusted taxable gifts).

Only the **last** deceased spouse of the survivor counts [VERIFY: usc26_2010 ((c)(4))]. A client who outlives two spouses uses the DSUE amount of the second, not the larger of the two and not both.

**The election.** The executor of the deceased spouse's estate must compute the DSUE amount on an estate tax return and elect on it. The return must be filed on time (including extensions), and the election cannot be revoked [VERIFY: usc26_2010 ((c)(5)(A))]. The IRS may examine the first spouse's return to check the DSUE amount even after the normal assessment period for that return has closed [VERIFY: usc26_2010 ((c)(5)(B))].

**Worked example.** A husband died in 2026 with a taxable estate of $4,000,000 after the marital deduction and no lifetime taxable gifts. His executor timely files Form 706 and elects portability. The DSUE amount is 15,000,000 - 4,000,000 = 11,000,000, or $11,000,000, which is less than the basic exclusion. If his widow also died in 2026, her applicable exclusion would be 15,000,000 + 11,000,000 = 26,000,000.

### Practice set: the estate tax (Q1-Q20)

**Q1.** Your client's father, a U.S. citizen, died in 2026. He never made a taxable gift, made no gifts before 1977 and had no deceased spousal unused exclusion. What applicable credit amount (unified credit) can his estate claim against the estate tax?

A. $5,541,800
B. $5,945,800
C. $6,000,000
D. $6,345,800

<!-- FORMAT: direct -->

### Answer key
**Q1: B** — Correct: the applicable credit is the tentative tax on the $15,000,000 basic exclusion [VERIFY: usc26_2010 ((c)(1); (c)(3)(A))]. On the rate schedule an amount over $1,000,000 is taxed at $345,800 plus 40 percent of the excess [VERIFY: usc26_2001 ((c))], so 15,000,000 - 1,000,000 = 14,000,000, 0.40 x 14,000,000 = 5,600,000 and 345,800 + 5,600,000 = 5,945,800. Why not the others: A uses the credit for decedents who died in 2025, before the $15,000,000 basic exclusion took effect; C multiplies the whole exclusion by 40 percent, 0.40 x 15,000,000 = 6,000,000, ignoring the lower rates on the first $1,000,000; D adds the $345,800 base to 40 percent of the full exclusion, 345,800 + 6,000,000 = 6,345,800, without first subtracting the $1,000,000.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-unified-credit -->

**Q2.** Your client's mother, who was unmarried, died in 2026. Her gross estate is $18,300,000. Funeral expenses and the debts she owed at death total $800,000, and everything else passes to her two children. She made no taxable gifts during her life and had no deceased spousal unused exclusion. What federal estate tax does her estate owe after the applicable credit?

A. $925,000
B. $975,000
C. $1,000,000
D. $1,320,000

<!-- FORMAT: direct -->

### Answer key
**Q2: C** — Correct: the taxable estate is 18,300,000 - 800,000 = 17,500,000 [VERIFY: p559 (Estate Tax: Taxable estate)]. With no gift tax paid and a $15,000,000 basic exclusion [VERIFY: usc26_2010 ((c)(3)(A))], every dollar above the exclusion is taxed at 40 percent [VERIFY: usc26_2001 ((c))]: 17,500,000 - 15,000,000 = 2,500,000 and 0.40 x 2,500,000 = 1,000,000. Why not the others: A applies the 37 percent top income tax rate, 0.37 x 2,500,000 = 925,000; B applies the 39 percent rate from the $750,000 to $1,000,000 band of the schedule, 0.39 x 2,500,000 = 975,000; D skips the deductions and taxes the gross estate, 18,300,000 - 15,000,000 = 3,300,000 and 0.40 x 3,300,000 = 1,320,000.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-unified-credit -->

**Q3.** A widower died in 2026 with a taxable estate of $14,000,000. In 2019 he made taxable gifts, after annual exclusions, of $3,000,000; the applicable credit covered them, so no gift tax was paid, and the gifted property is not in his gross estate. His late wife's executor made no portability election. What estate tax is due after the applicable credit?

A. $680,000
B. $800,000
C. $1,200,000
D. $2,000,000

<!-- FORMAT: direct -->

### Answer key
**Q3: B** — Correct: post-1976 taxable gifts not in the gross estate are added to the taxable estate as adjusted taxable gifts [VERIFY: usc26_2001 ((b))]: 14,000,000 + 3,000,000 = 17,000,000. Then 17,000,000 - 15,000,000 = 2,000,000 over the basic exclusion [VERIFY: usc26_2010 ((c)(3)(A))], taxed at 40 percent [VERIFY: usc26_2001 ((c))]: 0.40 x 2,000,000 = 800,000. Why not the others: A applies the 34 percent rate from the lower part of the schedule, 0.34 x 2,000,000 = 680,000; C taxes the 2019 gifts themselves at 40 percent, 0.40 x 3,000,000 = 1,200,000, instead of the amount by which the whole base passes the exclusion; D adds the gifts to the base and also subtracts them from the exclusion, 15,000,000 - 3,000,000 = 12,000,000, 17,000,000 - 12,000,000 = 5,000,000 and 0.40 x 5,000,000 = 2,000,000.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-estate-tax-overview -->

**Q4.** Your client died in 2026. All of the following would be included in her gross estate **EXCEPT**:

A. proceeds of a policy on her life that she owned and that pays to her daughter
B. proceeds of a policy on her life that are payable to her estate
C. one-half of the value of the home she and her husband held as joint tenants with right of survivorship
D. proceeds of a policy on her life that her son has always owned and that pays to him

<!-- FORMAT: except -->

### Answer key
**Q4: D** — Correct: life insurance on the decedent's life counts in the gross estate when the proceeds are payable to the estate or when the decedent owned the policy [VERIFY: p559 (Estate Tax: Gross estate)], and a policy the son has always owned that pays to him meets neither test. Why not the others: A is included, because a policy the decedent owned counts even when the proceeds go straight to an heir; B is included, because proceeds payable to the estate are part of the gross estate; C is included, because half of a joint interest held only by spouses counts whoever paid for it.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-gross-estate -->

**Q5.** A married couple bought their home in 2009 for $600,000 as joint tenants with right of survivorship. They were the only owners, and the husband paid the entire price. He died in 2026, when the home was worth $900,000. What amount is included in his gross estate for the home?

A. $300,000
B. $450,000
C. $600,000
D. $900,000

<!-- FORMAT: direct -->

### Answer key
**Q5: B** — Correct: when spouses are the only joint owners, one-half of the value is included in the first spouse's gross estate no matter who paid [VERIFY: p559 (Qualified joint interest)], so 900,000 / 2 = 450,000. Why not the others: A takes one-half of the purchase price, 600,000 / 2 = 300,000, instead of one-half of the value at death; C uses the original cost instead of the value at death; D applies the contribution rule for joint owners who are not spouses and includes the whole value because he paid the whole price.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-gross-estate -->

**Q6.** Your client and her brother bought a cabin in 2015 for $120,000 as joint tenants with right of survivorship. The brother paid $90,000 of the price and your client paid $30,000. The brother died in 2026, when the cabin was worth $200,000. How much of the cabin's value is included in the brother's gross estate?

A. $90,000
B. $100,000
C. $150,000
D. $200,000

<!-- FORMAT: direct -->

### Answer key
**Q6: C** — Correct: for joint owners who are not spouses, the decedent's share of the value follows his share of the purchase price [VERIFY: p559 (Joint interest)]: 90,000 / 120,000 = 0.75 and 0.75 x 200,000 = 150,000. Why not the others: A includes the dollars he paid instead of his share of the value at death; B applies the one-half rule that is reserved for spouses who are the only joint owners, 200,000 / 2 = 100,000; D includes the whole cabin even though your client paid one-quarter of the price.

<!-- FACT-CHECK: non-spouse joint tenancy is included by the decedent's share of the price | p559 (Basis of Inherited Property: Joint interest example); section 2040 not cached -->
<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-gross-estate -->

**Q7.** A married client died in 2026 with a gross estate of $24,000,000. Funeral expenses and debts total $400,000. His will leaves $9,000,000 outright to his wife, a U.S. citizen, $1,000,000 to a public charity and the rest to his children. What is his taxable estate?

A. $13,600,000
B. $14,000,000
C. $14,600,000
D. $22,600,000

<!-- FORMAT: direct -->

### Answer key
**Q7: A** — Correct: subtract the funeral expenses and debts, the marital deduction for property passing to the spouse and the charitable deduction [VERIFY: p559 (Estate Tax: Taxable estate)] [VERIFY: usc26_2056 ((a))]: 24,000,000 - 400,000 = 23,600,000, 23,600,000 - 9,000,000 = 14,600,000 and 14,600,000 - 1,000,000 = 13,600,000. Why not the others: B leaves out the funeral expenses and debts, 24,000,000 - 9,000,000 = 15,000,000 and 15,000,000 - 1,000,000 = 14,000,000; C forgets the charitable deduction and stops at 14,600,000; D forgets the marital deduction, 23,600,000 - 1,000,000 = 22,600,000.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-taxable-estate -->

**Q8.** When a decedent's surviving spouse is not a U.S. citizen, property the decedent leaves to that spouse

A. qualifies for the unlimited marital deduction in the same way as property left to a citizen spouse
B. qualifies for a marital deduction capped at $194,000 for 2026
C. can earn the marital deduction if it passes to a qualified domestic trust
D. can never qualify for any estate tax deduction

<!-- FORMAT: incomplete -->

### Answer key
**Q8: C** — Correct: the marital deduction is denied when the surviving spouse is not a citizen, except for property passing to the spouse in a qualified domestic trust [VERIFY: usc26_2056 ((d)(1)-(2))]. Why not the others: A ignores the rule that bars the marital deduction for a non-citizen spouse unless a qualified domestic trust is used; B borrows the 2026 annual exclusion for gifts to a non-citizen spouse, which is a gift tax figure, not an estate tax cap; D overstates the rule, because property placed in a qualified domestic trust does qualify.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-taxable-estate -->

**Q9.** Your client's will creates a trust that pays all of its income to his wife at least once a year for her life, with the remainder going to his children from his first marriage. No one can redirect the property to anyone else during his wife's life. What must happen for the trust property to qualify for the estate tax marital deduction?

A. His executor must elect QTIP treatment on the estate tax return.
B. Nothing, because property left in trust for a spouse qualifies automatically.
C. His children must sign a consent like the one spouses sign to split gifts.
D. His executor must elect portability of his unused exclusion amount.

<!-- FORMAT: direct -->

### Answer key
**Q9: A** — Correct: a life income interest is a terminable interest, but property in which the spouse has a qualifying income interest for life is treated as passing to the spouse when the executor elects it on the estate tax return, and the election is irrevocable [VERIFY: usc26_2056 ((b)(1); (b)(7)(B))]. Why not the others: B ignores the terminable interest rule, which denies the deduction when the spouse's interest ends and the property then goes to someone else; C borrows the gift-splitting consent, which plays no part in the estate tax marital deduction; D confuses the portability election, which moves unused exclusion to the spouse, with the QTIP election.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-taxable-estate -->

**Q10.** A husband died in 2026. His taxable estate was $6,000,000 after the marital deduction, he made no taxable gifts during life, and his executor timely filed Form 706 electing portability. What deceased spousal unused exclusion (DSUE) amount passes to his widow?

A. $3,600,000
B. $6,000,000
C. $9,000,000
D. $15,000,000

<!-- FORMAT: direct -->

### Answer key
**Q10: C** — Correct: the DSUE amount is the lesser of the basic exclusion or the deceased spouse's applicable exclusion minus the amount on which his tentative tax was figured [VERIFY: usc26_2010 ((c)(4))]: 15,000,000 - 6,000,000 = 9,000,000, which is less than the $15,000,000 basic exclusion [VERIFY: usc26_2010 ((c)(3)(A))]. Why not the others: A passes on the tax value of the unused exclusion, 0.40 x 9,000,000 = 3,600,000, instead of the exclusion amount itself; B passes on the exclusion his own estate used instead of the part he left unused; D passes the whole basic exclusion without subtracting the $6,000,000 his own estate used.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-portability -->

**Q11.** A widow died in December 2026 with a taxable estate of $21,000,000 and no lifetime taxable gifts. Her late husband's executor properly elected portability, giving her a DSUE amount of $4,500,000. What estate tax does her estate owe after the applicable credit?

A. $555,000
B. $600,000
C. $1,800,000
D. $2,400,000

<!-- FORMAT: direct -->

### Answer key
**Q11: B** — Correct: her applicable exclusion is the basic exclusion plus the DSUE amount [VERIFY: usc26_2010 ((c)(2))]: 15,000,000 + 4,500,000 = 19,500,000. Then 21,000,000 - 19,500,000 = 1,500,000, taxed at 40 percent [VERIFY: usc26_2001 ((c))]: 0.40 x 1,500,000 = 600,000. Why not the others: A applies the 37 percent income tax rate, 0.37 x 1,500,000 = 555,000; C applies the 40 percent rate to the DSUE amount, 0.40 x 4,500,000 = 1,800,000, as if the ported exclusion were itself taxed; D ignores the DSUE amount, 21,000,000 - 15,000,000 = 6,000,000 and 0.40 x 6,000,000 = 2,400,000.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-portability -->

**Q12.** A client's husband died in 2026. All of the following statements about the portability election for his estate are true **EXCEPT**:

A. The client makes the election on her own income tax return for the year of his death.
B. His executor makes the election on a timely filed estate tax return.
C. Once made, the election cannot be revoked.
D. The IRS may review his estate tax return for the DSUE amount after the usual assessment period ends.

<!-- FORMAT: except -->

### Answer key
**Q12: A** — Correct: the election belongs to the executor of the deceased spouse's estate and is made on that estate's Form 706, not on the survivor's income tax return [VERIFY: usc26_2010 ((c)(5)(A))]. Why not the others: B is true, because the Code requires the executor to compute the amount and elect it on a return filed on time; C is true, because the Code makes the election irrevocable; D is true, because the Code lets the IRS examine the first spouse's return for this purpose after the limitations period.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-portability -->

**Q13.** For a decedent dying in 2026, an executor's election of special-use valuation for qualified farm real estate can lower the value of that property by no more than

A. $1,000,000
B. $1,460,000
C. $1,940,000
D. $5,945,800

<!-- FORMAT: incomplete -->

### Answer key
**Q13: B** — Correct: for decedents dying in 2026, the aggregate decrease in value from special-use valuation is capped at $1,460,000 [VERIFY: rp_2025_32 (§4.41)]. Why not the others: A takes the point where the estate tax rate schedule reaches its top 40 percent rate; C uses the 2026 dollar amount for the 2-percent interest portion of estate tax paid in installments; D uses the 2026 applicable credit amount, which is a tax figure, not a cap on a valuation decrease.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-gross-estate -->

**Q14.** All of the following are subtracted from the gross estate in arriving at the taxable estate **EXCEPT**:

A. funeral expenses paid out of the estate
B. debts the decedent owed at death
C. taxable gifts the decedent made during life after 1976
D. estate or inheritance taxes paid to a state because of the death

<!-- FORMAT: except -->

### Answer key
**Q14: C** — Correct: lifetime taxable gifts are not deducted. Post-1976 taxable gifts not already in the gross estate are added to the taxable estate as adjusted taxable gifts before the tentative tax is figured [VERIFY: usc26_2001 ((b))] [VERIFY: p559 (Estate Tax: Taxable estate)]. Why not the others: A is a deduction listed for the taxable estate; B is a deduction listed for the taxable estate; D is the state death tax deduction.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-taxable-estate -->

**Q15.** On the estate and gift tax rate schedule, each dollar of the amount above $1,000,000 is taxed at

A. 35 percent
B. 37 percent
C. 39 percent
D. 40 percent

<!-- FORMAT: incomplete -->

### Answer key
**Q15: D** — Correct: above $1,000,000 the tentative tax is $345,800 plus 40 percent of the excess [VERIFY: usc26_2001 ((c))]. Why not the others: A uses the second-highest individual income tax rate; B uses the top individual income tax rate; C uses the rate for the band from $750,000 to $1,000,000.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-estate-tax-overview -->

**Q16.** In 2025 your client gave his daughter a life insurance policy on his own life, hoping to keep the proceeds out of his estate. He died in 2026. Which statement is correct?

A. The proceeds are excluded, because he no longer owned the policy on the day he died.
B. They may still be in his gross estate, since he gave the policy away within 3 years of death.
C. The proceeds are excluded, because life insurance is never part of a gross estate.
D. Only the premiums he paid on the policy during 2025 are included in his gross estate.

<!-- FORMAT: direct -->

### Answer key
**Q16: B** — Correct: the gross estate includes certain property the decedent transferred within 3 years before death [VERIFY: p559 (Estate Tax: Gross estate)], and a policy on the decedent's own life given away shortly before death is the standard example. Why not the others: A ignores the rule that pulls certain property given away within 3 years before death back into the gross estate; C overlooks that insurance the decedent owned or that is payable to the estate is counted; D invents a premiums-only rule that the estate tax does not have.

<!-- FACT-CHECK: a life insurance policy given away within 3 years before death can be included | p559 (Estate Tax: Gross estate) 'certain property ... transferred within 3 years'; section 2035 not cached, so the key is hedged with 'may' -->
<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-gross-estate -->

**Q17.** A client died in 2026. Which of the following is included in her gross estate?

A. Stock she gave her son in 2018 and reported on a gift tax return
B. A traditional IRA she owned at death that names her son as its beneficiary
C. Her son's own savings account, on which she was named as beneficiary
D. Tuition she paid directly to her grandson's college in 2025

<!-- FORMAT: direct -->

### Answer key
**Q17: B** — Correct: annuities and retirement benefits payable to heirs are counted, and a beneficiary designation avoids probate, not the gross estate [VERIFY: p559 (Estate Tax: Gross estate)] [VERIFY: usc26_2056 ((b)(7)(C))]. Why not the others: A is not in the gross estate, because a post-1976 taxable gift is added in the computation as an adjusted taxable gift instead; C belongs to the son, and she had no interest in it at her death; D was an excluded transfer during life and is not property she owned at death.

<!-- FACT-CHECK: a traditional IRA payable to a beneficiary is included in the gross estate | p559 (Estate Tax: Gross estate) certain annuities payable to heirs; section 2039 not cached -->
<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-gross-estate -->

**Q18.** A widow whose first husband died in 2021 and whose second husband died in 2026 can add to her own basic exclusion the DSUE amount of

A. both husbands, added together
B. whichever husband left the larger unused amount
C. her second husband, the last spouse to die before her
D. her first husband, because his estate made the election first

<!-- FORMAT: incomplete -->

### Answer key
**Q18: C** — Correct: the DSUE amount is measured by the last deceased spouse of the surviving spouse [VERIFY: usc26_2010 ((c)(4))], which is the second husband, provided his executor elected portability on a timely Form 706. Why not the others: A stacks two DSUE amounts, which the Code does not allow; B lets her choose, but the Code looks to the last deceased spouse; D uses the first spouse, when the Code looks to the last deceased spouse.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-portability -->

**Q19.** A husband died in 2026 and left everything to his wife, a U.S. citizen, so his taxable estate was zero. He had made no taxable gifts. His executor timely elected portability. What DSUE amount does his widow receive?

A. $5,945,800
B. $7,500,000
C. $15,000,000
D. $30,000,000

<!-- FORMAT: direct -->

### Answer key
**Q19: C** — Correct: the DSUE amount is the lesser of the basic exclusion or his applicable exclusion minus the amount taxed [VERIFY: usc26_2010 ((c)(4))]. Here 15,000,000 - 0 = 15,000,000, and the $15,000,000 basic exclusion [VERIFY: usc26_2010 ((c)(3)(A))] caps it at the same figure. Why not the others: A gives the applicable credit amount, which is a tax figure, not an exclusion; B passes only half of the exclusion, 15,000,000 / 2 = 7,500,000, though the whole unused amount passes; D adds the basic exclusion twice, 2 x 15,000,000 = 30,000,000, confusing her total applicable exclusion with the DSUE amount.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-portability -->

**Q20.** Unless the executor elects otherwise, at what value is property generally included in a decedent's gross estate?

A. Its fair market value on the date of death
B. The decedent's adjusted basis in the property
C. Its value on the date the will is admitted to probate
D. Its fair market value on the date an heir sells it

<!-- FORMAT: direct -->

### Answer key
**Q20: A** — Correct: property is valued at fair market value at death, with an alternate valuation date or special-use value only if the executor elects one [VERIFY: p559 (Basis of Inherited Property)] [VERIFY: usc26_1014 ((a)(1)-(3))], which is also why an heir's basis usually equals that value. Why not the others: B uses the income tax basis, which is not the estate tax value; C picks a court date that has no role in valuation; D uses a later sale date, which affects the heir's gain, not the estate's value.

<!-- TAG: d6 | OUTLINE: 6.1 | TEACH: ch13-gross-estate -->

## Form 706: who files and when (6.2) {#ch13-form-706}

**Who must file.** The executor files Form 706 when the gross estate plus adjusted taxable gifts (plus any old specific exemption) is more than the basic exclusion amount for the year of death [VERIFY: p559 (Filing an estate tax return)]. For a 2026 decedent that is $15,000,000 [VERIFY: usc26_2010 ((c)(3)(A))]. The test uses the **gross** estate, before the marital and charitable deductions, so an estate that will owe no tax may still have to file. An executor who wants to elect portability must file a complete, timely Form 706 whatever the size of the estate [VERIFY: p559 (Filing requirements)].

**When it is due.** Form 706 and payment of any estate tax are due 9 months after the date of death. Form 4768 requests an automatic 6-month extension of time to file [VERIFY: p559 (Filing requirements)]. Count the months from the date of death: a client who died on May 4, 2026 has an estate tax return due February 4, 2027.

<!-- FACT-CHECK: Form 706 and the tax are due 9 months after death; Form 4768 gives an automatic 6-month extension to file | p559 (Estate and Gift Taxes: Filing requirements); IRC 6075 not cached; prior-year rule P.L. 119-21 did not change -->

**Late portability elections.** An executor who had no filing requirement and missed the deadline may be able to use the IRS's simplified relief procedure (Rev. Proc. 2022-32) and file Form 706 to elect portability on or before the fifth anniversary of the death [VERIFY: p559 (Extension of time to elect portability)].

**Basis consistency.** An executor required to file Form 706 must also file Form 8971 with the IRS and give each listed beneficiary a Schedule A showing the estate tax value of the property, within 30 days after the earlier of the return's due date (with extensions) or its filing date. An executor who files only to elect portability or a GST allocation does not need Form 8971 [VERIFY: p559 (Consistent Basis Reporting Requirement)].

## Form 1041: the estate's income tax return (6.2) {#ch13-form-1041}

While an estate is being settled it is a separate income tax taxpayer. It earns interest, dividends, rent and gains on the decedent's assets, and the personal representative reports that income on Form 1041. The decedent's own final Form 1040 is a different return covering income up to the date of death.

**Who must file Form 1041** [VERIFY: usc26_6012 ((a)(3)-(5))]:

- an estate with gross income of $600 or more for its tax year;
- a trust with any taxable income, or with gross income of $600 or more;
- any estate or trust that has a nonresident alien beneficiary, whatever its income.

The estate test looks at gross income, not taxable income, so an estate that distributes all its income still files once gross income reaches $600.

**Tax year and due date.** The personal representative picks the estate's tax year on its first return: a calendar year, or a fiscal year that ends on the last day of a month and is no longer than 12 months [VERIFY: p559 (Accounting period)]. Form 1041 is due on the 15th day of the fourth month after the tax year ends, which is April 15 for a calendar year [VERIFY: usc26_6072 ((a))]. Form 7004 gives an automatic extension of five and a half months to file, but no extension to pay [VERIFY: p559 (Extension of time to file)].

**Estimated tax.** An estate does not pay estimated tax for its tax years that end less than 2 years after the date of death. For tax years ending 2 or more years after death it pays estimated tax much as an individual does [VERIFY: p559 (Estimated tax)]. The breathing room exists because the personal representative needs time to gather the assets.

**Rates.** Estates and trusts reach the top rate quickly. For 2026 the schedule is 10 percent up to $3,300; $330 plus 24 percent of the excess up to $11,700; $2,346 plus 35 percent of the excess up to $16,000; and $3,851 plus 37 percent of the excess over $16,000 [VERIFY: rp_2025_32 (§4.01 Table 5)]. For an estate with taxable income of $25,000: 25,000 - 16,000 = 9,000, then 0.37 x 9,000 = 3,330, then 3,851 + 3,330 = 7,181, so the tax is $7,181.

**Net investment income tax.** An estate or trust owes 3.8 percent of the smaller of its undistributed net investment income or its adjusted gross income above the dollar amount where its top bracket begins [VERIFY: usc26_1411 ((a)(2))], which is $16,000 for 2026 [VERIFY: rp_2025_32 (§4.01 Table 5)]. That threshold is a small fraction of the $200,000 single threshold, which is one reason estates often distribute income to beneficiaries in lower brackets.

**A deduction trap.** Medical expenses of the decedent that the estate pays are not deductible on Form 1041. They are deducted on Form 706, or, if paid within 1 year after death, the personal representative can elect to deduct them on the decedent's final Form 1040 instead [VERIFY: p559 (Medical and dental expenses of a decedent)].

### Practice set: Forms 706 and 1041 (Q21-Q30)

**Q21.** Your client's father died on March 10, 2026, leaving a gross estate of $16,400,000. Without an extension, when are Form 706 and payment of any estate tax due?

A. September 10, 2026
B. March 10, 2027
C. April 15, 2027
D. December 10, 2026

<!-- FORMAT: direct -->

### Answer key
**Q21: D** — Correct: Form 706 and the tax are due 9 months after the date of death [VERIFY: p559 (Filing requirements)], and 9 months after March 10, 2026 is December 10, 2026. A return is required because the gross estate is above the $15,000,000 basic exclusion [VERIFY: usc26_2010 ((c)(3)(A))]. Why not the others: A allows only 6 months, which is the length of the extension, not of the original filing period; B allows a full year after the death; C uses the April 15 due date of an individual income tax return or a calendar-year Form 1041.

<!-- TAG: d6 | OUTLINE: 6.2 | TEACH: ch13-form-706 -->

**Q22.** A widow died in 2026, leaving everything to her children. Her gross estate is $14,200,000, and her post-1976 taxable gifts that are not included in the gross estate total $1,100,000. She had no DSUE amount. Must her executor file Form 706?

A. Yes: her gross estate plus her adjusted taxable gifts tops the basic exclusion
B. No, because her gross estate by itself is below the $15,000,000 basic exclusion for 2026
C. No, because a return is needed only when the estate will actually owe estate tax
D. Only if her children ask the IRS for an estate tax closing letter after she dies

<!-- FORMAT: direct -->

### Answer key
**Q22: A** — Correct: a return is required when the gross estate plus adjusted taxable gifts exceeds the basic exclusion for the year of death [VERIFY: p559 (Filing an estate tax return)]. Her total is 14,200,000 + 1,100,000 = 15,300,000, which is above the $15,000,000 basic exclusion for 2026 [VERIFY: usc26_2010 ((c)(3)(A))]. Why not the others: B leaves out the adjusted taxable gifts, which count toward the filing threshold; C confuses owing tax with the filing requirement, which is measured on the gross estate plus adjusted taxable gifts; D invents a request-based rule, when the filing test depends on the size of the estate and the gifts.

<!-- TAG: d6 | OUTLINE: 6.2 | TEACH: ch13-form-706 -->

**Q23.** To get an automatic 6-month extension of time to file Form 706, the executor files

A. Form 4868 with the decedent's final return
B. Form 7004
C. Form 4768
D. Form 8892

<!-- FORMAT: incomplete -->

### Answer key
**Q23: C** — Correct: Form 4768 is the application for an extension of time to file the estate tax return and to pay the estate tax [VERIFY: p559 (Filing requirements)]. Why not the others: A extends the decedent's final Form 1040, not the estate tax return; B extends Form 1041 and other business returns, not Form 706; D extends the gift tax return for a donor who has no income tax extension.

<!-- TAG: d6 | OUTLINE: 6.2 | TEACH: ch13-form-706 -->

**Q24.** A husband died on February 20, 2026, leaving his $3,000,000 estate to his wife. His estate has no filing requirement, but his executor wants to elect portability and missed the normal deadline. Under the IRS's simplified relief procedure, what is the latest date the executor can file Form 706 to make the election?

A. November 20, 2026
B. May 20, 2027
C. February 20, 2028
D. February 20, 2031

<!-- FORMAT: direct -->

### Answer key
**Q24: D** — Correct: an executor who was not otherwise required to file may use the simplified method to file on or before the fifth anniversary of the death [VERIFY: p559 (Extension of time to elect portability)], which is February 20, 2031. Why not the others: A is the normal 9-month due date, which has already passed; B is the normal due date plus the 6-month extension; C allows only 2 years after the death.

<!-- TAG: d6 | OUTLINE: 6.2 | TEACH: ch13-form-706 -->

**Q25.** All of the following estates must file Form 1041 for their 2026 tax year **EXCEPT** an estate with

A. exactly $600 of gross income and only U.S. citizen beneficiaries
B. $350 of gross income and one nonresident alien beneficiary
C. $1,800 of gross income, all of it distributed to the beneficiaries
D. $590 of gross income and only U.S. citizen beneficiaries

<!-- FORMAT: except -->

### Answer key
**Q25: D** — Correct: an estate must file when its gross income is $600 or more, or when any beneficiary is a nonresident alien [VERIFY: usc26_6012 ((a)(3); (a)(5))], and $590 of gross income with no nonresident alien beneficiary meets neither test. Why not the others: A must file, because the threshold is gross income of $600 or more; B must file, because a nonresident alien beneficiary requires a return whatever the income; C must file, because the test is gross income, not taxable income after distributions.

<!-- TAG: d6 | OUTLINE: 6.2 | TEACH: ch13-form-1041 -->

**Q26.** An estate's personal representative chose a fiscal year ending June 30, 2026, for the estate's first Form 1041. Without an extension, when is that return due?

A. October 15, 2026
B. September 15, 2026
C. January 15, 2027
D. April 15, 2027

<!-- FORMAT: direct -->

### Answer key
**Q26: A** — Correct: a fiscal-year return of an estate is due on the 15th day of the fourth month after the year ends [VERIFY: usc26_6072 ((a))], and the fourth month after June 2026 is October 2026, so the due date is October 15, 2026. Why not the others: B uses the 15th day of the third month, the rule for partnership and S corporation returns; C confuses the return with an estimated tax installment date; D assumes a calendar-year return.

<!-- TAG: d6 | OUTLINE: 6.2 | TEACH: ch13-form-1041 -->

**Q27.** When the personal representative files Form 7004 for an estate's Form 1041, the estate receives

A. an automatic 6-month extension of time both to file the return and to pay the tax
B. an automatic five-and-a-half-month extension to file, with no extra time to pay
C. an extension only if every beneficiary signs the request
D. an extension of the estate's Form 706 due date as well as the Form 1041 due date

<!-- FORMAT: incomplete -->

### Answer key
**Q27: B** — Correct: Form 7004 gives an automatic extension of five and a half months to file Form 1041, and the tax must still be paid by the regular due date [VERIFY: p559 (Extension of time to file)]. Why not the others: A adds an extension of time to pay, which Form 7004 does not give, and uses the wrong length; C adds a beneficiary-consent rule that does not exist, because the extension is automatic; D mixes in the estate tax return, which uses Form 4768.

<!-- TAG: d6 | OUTLINE: 6.2 | TEACH: ch13-form-1041 -->

**Q28.** A decedent died on June 15, 2026. The estate uses a fiscal year ending June 30. Assuming it expects to owe enough tax, for which tax year must the estate first make estimated tax payments?

A. The tax year ending June 30, 2027
B. The tax year ending December 31, 2026
C. The tax year ending June 30, 2028
D. None, because estates never make estimated tax payments

<!-- FORMAT: direct -->

### Answer key
**Q28: C** — Correct: an estate pays estimated tax only for tax years ending 2 or more years after the date of death [VERIFY: p559 (Estimated tax)]. June 30, 2028 is the first year-end at least 2 years after June 15, 2026. Why not the others: A starts too early, because that year ends only about one year after the death; B uses a calendar year the estate did not choose; D overlooks that estates pay estimated tax like individuals once a tax year ends 2 or more years after the death.

<!-- TAG: d6 | OUTLINE: 6.2 | TEACH: ch13-form-1041 -->

**Q29.** An estate has 2026 taxable income of $20,000 after its distribution deduction. Using the 2026 rate schedule for estates and trusts, what is its regular income tax?

A. $2,152
B. $5,251
C. $5,331
D. $7,400

<!-- FORMAT: direct -->

### Answer key
**Q29: C** — Correct: estates and trusts pay $3,851 plus 37 percent of taxable income over $16,000 [VERIFY: rp_2025_32 (§4.01 Table 5)]: 20,000 - 16,000 = 4,000, 0.37 x 4,000 = 1,480 and 3,851 + 1,480 = 5,331. Why not the others: A uses the single individual schedule, 20,000 - 12,400 = 7,600, 0.12 x 7,600 = 912 and 1,240 + 912 = 2,152; B stays in the 35 percent bracket, 20,000 - 11,700 = 8,300, 0.35 x 8,300 = 2,905 and 2,346 + 2,905 = 5,251; D applies 37 percent to all of it, 0.37 x 20,000 = 7,400.

<!-- TAG: d6 | OUTLINE: 6.2 | TEACH: ch13-form-1041 -->

**Q30.** An estate's 2026 adjusted gross income for net investment income tax purposes is $40,000, and its undistributed net investment income is $30,000. What net investment income tax does the estate owe?

A. $532
B. $912
C. $1,140
D. $1,520

<!-- FORMAT: direct -->

### Answer key
**Q30: B** — Correct: the tax is 3.8 percent of the smaller of undistributed net investment income or AGI above the start of the top bracket [VERIFY: usc26_1411 ((a)(2))], which is $16,000 for 2026 [VERIFY: rp_2025_32 (§4.01 Table 5)]: 40,000 - 16,000 = 24,000, which is less than 30,000, and 0.038 x 24,000 = 912. Why not the others: A subtracts the threshold from the investment income instead of from AGI, 30,000 - 16,000 = 14,000 and 0.038 x 14,000 = 532; C taxes all the undistributed investment income, 0.038 x 30,000 = 1,140; D taxes the whole AGI, 0.038 x 40,000 = 1,520.

<!-- TAG: d6 | OUTLINE: 6.2 | TEACH: ch13-form-1041 -->

## Gift tax basics (6.3) {#ch13-gift-tax-basics}

A gift is any transfer made for less than full value in return, whether of money or property, of the right to use property, or of the right to the income it produces. A sale to a family member below market value, and a loan with no interest or below-market interest, can both be gifts [VERIFY: p559 (Gift Tax)]. The donor owes any gift tax. The person who receives a gift owes no gift tax on it [VERIFY: p559 (Person receiving the gift or bequest)], and the gift is not income to the recipient [VERIFY: usc26_102 ((a))]. The donor gets no income tax deduction for a gift unless it is a charitable contribution [VERIFY: p559 (No income tax deduction)].

Taxable gifts for a year are the total gifts made during the calendar year, less the exclusions and the deductions for gifts to a spouse and to charity [VERIFY: usc26_2503 ((a))].

**Transfers that are not taxable gifts:**

- **Tuition paid directly** to an educational organization for someone else, and **medical care paid directly** to the provider. These are not treated as gifts at all, so they do not use any of the annual exclusion [VERIFY: usc26_2503 ((e))]. A check written to the grandchild, who then pays the school, does not qualify.
- Gifts to a spouse who is a U.S. citizen, gifts to a political organization for its use, gifts to charities and gifts to certain exempt organizations described in sections 501(c)(4), (5) and (6) [VERIFY: p559 (Gift Tax)].

**Worked example.** Your client sells a rental duplex worth $410,000 to her nephew for $260,000. She has made a gift of 410,000 - 260,000 = 150,000, or $150,000.

## The annual exclusion (6.3) {#ch13-annual-exclusion}

For 2026, the first $19,000 of gifts to each person is excluded from taxable gifts [VERIFY: rp_2025_32 (§4.42(1))]. The exclusion applies separately to every donee, so a client can give $19,000 each to any number of people. The exclusion covers only **present interests**; a gift of a future interest gets no exclusion at all [VERIFY: usc26_2503 ((b)(1))]. A future interest is one the recipient cannot use, possess or enjoy until some later time, such as an interest in a trust that pays nothing to the beneficiary until she reaches a stated age [VERIFY: p559 (Annual exclusion)].

**Worked example.** In 2026 a client gives each of his three grandchildren $25,000 in cash. Each gift is 25,000 - 19,000 = 6,000 over the exclusion, and 3 x 6,000 = 18,000, so his taxable gifts are $18,000. He must file Form 709, though the applicable credit will absorb the tax.

**Gifts in trust for a minor.** A gift to a person under 21 is not treated as a future interest if the property and its income may be spent by or for the minor before age 21, whatever is left passes to the minor at 21, and the property goes to the minor's estate (or as the minor appoints under a general power) if the minor dies first [VERIFY: usc26_2503 ((c))]. Nothing in that rule requires the trustee to pay out the income each year.

**A spouse who is not a U.S. citizen.** Gifts to a citizen spouse are not taxable gifts. Gifts to a non-citizen spouse get a larger annual exclusion instead of an unlimited deduction: for 2026, the first $194,000 of present-interest gifts to that spouse is excluded [VERIFY: rp_2025_32 (§4.42(2))].

## Gift-splitting (6.3) {#ch13-gift-splitting}

A married couple may treat a gift that either of them makes to a third person as made one-half by each spouse [VERIFY: usc26_2513 ((a)(1))]. The requirements:

- each spouse is a U.S. citizen or resident when the gift is made;
- they are married at the time of the gift, and the donor spouse does not remarry during the rest of the calendar year;
- both spouses consent, and the consent covers every gift either of them made to third persons during the year while they were married [VERIFY: usc26_2513 ((a)(2))].

It does not matter which spouse owned the property. With splitting, each spouse applies an annual exclusion to half the gift, so in 2026 a couple can give one person 2 x 19,000 = 38,000, or $38,000, without a taxable gift. Both spouses must file gift tax returns to show the election, even when each half is under the exclusion [VERIFY: p559 (Gift splitting)].

**Worked example.** In 2026 a wife gives her nephew $50,000, and she and her husband split their gifts for the year. Each is treated as giving 50,000 / 2 = 25,000, and each has a taxable gift of 25,000 - 19,000 = 6,000.

**Timing and the catch.** The consent is generally signified after the year ends and no later than April 15 of the following year; if neither spouse has filed a gift tax return by then, it can be given until the first return is filed, but never after a notice of deficiency for the year has been sent [VERIFY: usc26_2513 ((b)(2))]. Consent can be revoked only until that April 15 [VERIFY: usc26_2513 ((c))]. The catch: once the spouses consent, each is liable for the entire gift tax of both spouses for that year, jointly and severally [VERIFY: usc26_2513 ((d))].

## Form 709 and the shared credit (6.3) {#ch13-form-709}

**When a return is required.** A donor generally files Form 709 for a year in which the donor [VERIFY: p559 (Filing a gift tax return)]:

- gave more than the annual exclusion to any one person other than the donor's spouse;
- split gifts with a spouse;
- gave anyone other than the spouse a gift of a future interest, of any size;
- gave the spouse an interest that will end on some future event.

No return is needed for gifts to political organizations for their use or for tuition and medical payments made directly. Certain outright gifts to charity also need no return [VERIFY: p559 (Filing a gift tax return)].

**When it is due.** Form 709 is generally due April 15 of the year after the gift. An extension of the donor's income tax return (Form 4868) also extends the gift tax return; otherwise Form 8892 requests an extension [VERIFY: p559 (Filing requirements)]. The gift-splitting consent deadline in the Code uses the same April 15 date [VERIFY: usc26_2513 ((b)(2)(A))].

<!-- FACT-CHECK: Form 709 due April 15 after the gift year; Form 4868 extends it; Form 8892 otherwise | p559 (Estate and Gift Taxes: Filing requirements); IRC 6075(b) not cached; prior-year rule unchanged -->

**One credit, two taxes.** The basic exclusion amount supports both the estate tax credit and the gift tax credit [VERIFY: rp_2025_32 (§2.14)]. Credit used against gift tax in one year reduces what is left for later gifts and for the estate [VERIFY: p559 (Applicable credit amount)]. That is why a client who gives away millions during life often pays no gift tax at the time: the gifts simply use up exclusion that would otherwise shelter the estate.

**Worked example.** In 2026 a client who had never made a taxable gift gives her daughter $1,519,000. The taxable gift is 1,519,000 - 19,000 = 1,500,000. No gift tax is paid, because the credit covers it, but 15,000,000 - 1,500,000 = 13,500,000 of her basic exclusion remains for later gifts or her estate. At her death the $1,500,000 comes back into the estate computation as an adjusted taxable gift.

## The generation-skipping transfer tax (6.3) {#ch13-gst-tax}

The generation-skipping transfer (GST) tax applies on top of the gift or estate tax when property moves to a **skip person**: someone two or more generations below the transferor. A grandchild is the usual skip person [VERIFY: p559 (Generation-Skipping Transfer Tax)]. Without it, a wealthy family could skip a generation of estate tax by leaving property straight to grandchildren.

A GST takes one of three forms [VERIFY: p559 (Generation-Skipping Transfer Tax)]:

- a **direct skip**, a transfer during life or at death that is subject to gift or estate tax and goes straight to a skip person;
- a **taxable distribution**, a distribution from a trust to a skip person that is not a direct skip;
- a **taxable termination**, the end of an interest in a trust after which the property belongs to skip persons.

Each individual has a GST exemption of $15,000,000 for 2026 [VERIFY: rp_2025_32 (§2.14)]. The tax base is the amount passing to the skip person minus any exemption allocated to that transfer, and the rate is the top gift and estate tax rate [VERIFY: p559 (Generation-Skipping Transfer Tax)], which is 40 percent [VERIFY: usc26_2001 ((c))]. Lifetime transfers are reported on Form 709 and transfers at death on Form 706.

**Worked example.** A grandfather makes an $18,000,000 direct-skip gift to his granddaughter in 2026 and allocates his whole exemption to it. He has already used his 2026 annual exclusion for her on an earlier gift, so no part of this transfer is a nontaxable gift. Ignoring the gift tax itself, the GST tax base is 18,000,000 - 15,000,000 = 3,000,000, and the GST tax is 0.40 x 3,000,000 = 1,200,000, or $1,200,000. <!-- FACT-CHECK: a direct skip covered by the annual exclusion is a nontaxable gift and drops out of the GST base, so the example and Q46 stipulate the exclusion is already used | IRC 2642(c) and the Form 709 instructions not cached; the stem removes the issue, no keyed number rests on it -->

### Practice set: the gift tax and the GST tax (Q31-Q50)

**Q31.** For gifts made in 2026, the gift tax annual exclusion for present-interest gifts to each donee other than a non-citizen spouse is

A. $15,000
B. $18,000
C. $19,000
D. $38,000

<!-- FORMAT: incomplete -->

### Answer key
**Q31: C** — Correct: the first $19,000 of present-interest gifts to any person in 2026 is excluded [VERIFY: rp_2025_32 (§4.42(1))] [VERIFY: usc26_2503 ((b))]. Why not the others: A uses the amount that applied from 2018 through 2021; B uses the 2024 amount; D doubles the exclusion, which is the effect of gift-splitting by a married couple, not the amount for one donor.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-annual-exclusion -->

**Q32.** In 2026 your client, who is married, gave $50,000 in cash to her son, $12,000 to her niece and $25,000 to her husband, a U.S. citizen. She also paid $30,000 of her grandson's tuition directly to his university. She and her husband do not elect gift-splitting. What are her 2026 taxable gifts?

A. $31,000
B. $37,000
C. $42,000
D. $50,000

<!-- FORMAT: direct -->

### Answer key
**Q32: A** — Correct: only the gift to her son exceeds the $19,000 annual exclusion [VERIFY: rp_2025_32 (§4.42(1))]: 50,000 - 19,000 = 31,000. Tuition paid directly to a school is not a gift [VERIFY: usc26_2503 ((e))], gifts to a citizen spouse are not taxable gifts [VERIFY: p559 (Gift Tax)], and $12,000 to the niece is under the exclusion. Why not the others: B taxes the gift to her citizen husband above the annual exclusion, 25,000 - 19,000 = 6,000 and 31,000 + 6,000 = 37,000; C treats the direct tuition payment as a gift, 30,000 - 19,000 = 11,000 and 31,000 + 11,000 = 42,000; D forgets the annual exclusion on the gift to her son.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gift-tax-basics -->

**Q33.** A $15,000 gift to an irrevocable trust from which the beneficiary, age 25, cannot receive anything until she turns 35

A. gets no annual exclusion, because it is a gift of a future interest
B. qualifies for the annual exclusion, because $15,000 is below $19,000
C. is not a gift at all until the beneficiary turns 35
D. qualifies for the annual exclusion, because the beneficiary is over 21

<!-- FORMAT: incomplete -->

### Answer key
**Q33: A** — Correct: the exclusion applies to gifts other than gifts of future interests [VERIFY: usc26_2503 ((b)(1))], and a gift whose use or enjoyment begins at a later date is a future interest [VERIFY: p559 (Annual exclusion)]. Why not the others: B ignores that the exclusion covers present-interest gifts and not future interests; C treats the delayed enjoyment as delaying the gift itself, when it only makes the gift a future interest; D misreads the under-21 trust rule, which helps gifts to minors and requires the property to pass at 21.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-annual-exclusion -->

**Q34.** A grandfather sets up a trust for his 8-year-old granddaughter and wants his gifts to it treated as present-interest gifts under the special rule for minors. All of the following are conditions of that rule **EXCEPT**:

A. The property and its income may be spent by or for her before she turns 21.
B. Whatever is left must pass to her when she turns 21.
C. If she dies before 21, the property must go to her estate or as she appoints under a general power.
D. The trustee must pay out all trust income to the granddaughter every year.

<!-- FORMAT: except -->

### Answer key
**Q34: D** — Correct: the rule requires that the property and income may be used for the child before 21, pass to the child at 21, and go to the child's estate or appointees if the child dies first [VERIFY: usc26_2503 ((c))], and it does not require yearly income payouts. Why not the others: A describes a real condition of the minor's-trust rule; B describes a real condition, the transfer at age 21; C describes a real condition covering her death before 21.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-annual-exclusion -->

**Q35.** In 2026 your client gave $250,000 in cash to his wife, who is not a U.S. citizen. He made no other gifts to her that year. What is the taxable gift?

A. $56,000
B. $60,000
C. $231,000
D. $250,000

<!-- FORMAT: direct -->

### Answer key
**Q35: A** — Correct: for 2026 the first $194,000 of present-interest gifts to a spouse who is not a citizen is excluded [VERIFY: rp_2025_32 (§4.42(2))]: 250,000 - 194,000 = 56,000. Why not the others: B uses the 2025 amount of $190,000, 250,000 - 190,000 = 60,000; C applies the ordinary $19,000 exclusion, 250,000 - 19,000 = 231,000; D treats the whole gift as taxable and ignores the special exclusion for a non-citizen spouse.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-annual-exclusion -->

**Q36.** In 2026 a husband gave $70,000 to his daughter. He and his wife, both U.S. citizens, consent to split all gifts made that year, and the wife made no gifts of her own. What is the husband's taxable gift to the daughter?

A. $16,000
B. $25,500
C. $32,000
D. $51,000

<!-- FORMAT: direct -->

### Answer key
**Q36: A** — Correct: with gift-splitting each spouse is treated as giving half [VERIFY: usc26_2513 ((a)(1))]: 70,000 / 2 = 35,000, and each half gets its own $19,000 exclusion [VERIFY: rp_2025_32 (§4.42(1))], so 35,000 - 19,000 = 16,000. Why not the others: B takes one exclusion off the whole gift and then splits it, 70,000 - 19,000 = 51,000 and 51,000 / 2 = 25,500; C reports the couple's combined taxable gifts, 2 x 16,000 = 32,000, as the husband's; D ignores the split, 70,000 - 19,000 = 51,000.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gift-splitting -->

**Q37.** All of the following are requirements for a married couple to split their 2026 gifts to third parties **EXCEPT**:

A. Each spouse is a U.S. citizen or resident when the gift is made.
B. Both spouses consent to split every gift either one made during the year while married.
C. They are married when the gift is made, and the donor does not remarry later that year.
D. Each spouse must have contributed to the property given away.

<!-- FORMAT: except -->

### Answer key
**Q37: D** — Correct: the Code treats the gift as made half by each spouse whichever spouse owned the property, provided both are citizens or residents, both consent for all gifts of the year, and they meet the marriage test [VERIFY: usc26_2513 ((a)(1)-(2))]. Why not the others: A is a requirement, because both spouses must be citizens or residents at the time of the gift; B is a requirement, because the consent must cover all such gifts for the year; C is a requirement, because the Code defines the spouse by marriage at the gift and no remarriage that year.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gift-splitting -->

**Q38.** When a married couple elects gift-splitting for a $30,000 gift to their nephew, so that each half is under the annual exclusion,

A. no gift tax return is needed, because neither half is a taxable gift
B. the spouse who wrote the check files a return and the other spouse files nothing
C. they report the election on their joint Form 1040
D. they still must file gift tax returns to show the election

<!-- FORMAT: incomplete -->

### Answer key
**Q38: D** — Correct: spouses who split a gift must each file a gift tax return, even when each half is under the annual exclusion [VERIFY: p559 (Gift splitting)]. Why not the others: A forgets that splitting a gift is itself a reason to file; B misses that each spouse must file when a gift is split; C puts the election on the income tax return, when it belongs on the gift tax return.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gift-splitting -->

**Q39.** Once a married couple consents to gift-splitting for a calendar year, each spouse's liability for the entire gift tax of both spouses for that year is

A. joint and several
B. limited to the tax on the gifts that spouse personally made
C. limited to one-half of the couple's combined gift tax
D. transferred to the people who received the gifts

<!-- FORMAT: incomplete -->

### Answer key
**Q39: A** — Correct: when the consent is given, each spouse's liability for the entire gift tax for the year is joint and several [VERIFY: usc26_2513 ((d))]. Why not the others: B ignores the joint and several liability that comes with the consent; C splits the liability, when the Code makes each spouse liable for all of it; D shifts the tax to recipients, who generally owe no gift tax.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gift-splitting -->

**Q40.** In 2026 a grandmother gave her grandson $25,000 in cash. She also paid $45,000 of his tuition directly to his university and $8,000 of his hospital bill directly to the hospital. What is her 2026 taxable gift to him?

A. $6,000
B. $14,000
C. $25,000
D. $33,000

<!-- FORMAT: direct -->

### Answer key
**Q40: A** — Correct: tuition paid directly to an educational organization and medical care paid directly to the provider are not gifts [VERIFY: usc26_2503 ((e))], so only the cash counts: 25,000 - 19,000 = 6,000 [VERIFY: rp_2025_32 (§4.42(1))]. Why not the others: B treats the hospital payment as a gift, 25,000 + 8,000 = 33,000 and 33,000 - 19,000 = 14,000; C forgets the $19,000 annual exclusion on the cash; D adds the hospital payment and forgets the annual exclusion, 25,000 + 8,000 = 33,000.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gift-tax-basics -->

**Q41.** For gifts made in 2026, Form 709 is generally due

A. within 9 months after the date of the gift, the same period an estate tax return uses
B. March 15, 2027, with no extension available
C. April 15, 2027, and extending the donor's 2026 income tax return also extends it
D. with the donor's estate tax return after death

<!-- FORMAT: incomplete -->

### Answer key
**Q41: C** — Correct: Form 709 is generally filed by April 15 of the year after the gift, and an extension of the donor's income tax return also extends it, with Form 8892 as the separate extension request [VERIFY: p559 (Filing requirements)]. Why not the others: A borrows the 9-month period that applies to the estate tax return; B uses a partnership-style due date and ignores the extensions that exist; D postpones the report until death, when lifetime gifts are reported for the year they are made.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-form-709 -->

**Q42.** All of the following would require an unmarried donor to file a 2026 Form 709 **EXCEPT**:

A. a $9,000 gift to a trust that pays nothing to the beneficiary for 10 years
B. a $60,000 contribution to a political organization for its use
C. a $24,000 cash gift to a friend
D. a $40,000 gift of stock to a daughter that the applicable credit fully covers

<!-- FORMAT: except -->

### Answer key
**Q42: B** — Correct: gifts to political organizations for their use are not taxable gifts and need no return [VERIFY: p559 (Filing a gift tax return)]. Why not the others: A is a future-interest gift, which needs a return whatever its size; C exceeds the $19,000 annual exclusion for one donee; D needs a return even though the credit means no tax is paid.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-form-709 -->

**Q43.** In 2026 your client, who had never made a taxable gift, gave her son $2,019,000 in cash. She made no other gifts, and her husband did not split the gift. How much of her basic exclusion remains for later gifts or her estate?

A. $5,500,000
B. $12,981,000
C. $13,000,000
D. $15,000,000

<!-- FORMAT: direct -->

### Answer key
**Q43: C** — Correct: the taxable gift is 2,019,000 - 19,000 = 2,000,000 [VERIFY: rp_2025_32 (§4.42(1))]. The gift and estate taxes draw on one $15,000,000 basic exclusion [VERIFY: rp_2025_32 (§2.14)], so 15,000,000 - 2,000,000 = 13,000,000 remains. Why not the others: A halves the exclusion as if a married couple shared one, 15,000,000 / 2 = 7,500,000 and 7,500,000 - 2,000,000 = 5,500,000, though each spouse has a full basic exclusion of her or his own; B forgets the annual exclusion, 15,000,000 - 2,019,000 = 12,981,000; D assumes a gift covered by the credit leaves the exclusion untouched.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-form-709 -->

**Q44.** Which statement describes how the applicable credit works for the gift tax and the estate tax?

A. The gift tax and the estate tax each have a separate $15,000,000 exclusion.
B. Credit used on lifetime gifts is restored in full at death.
C. The credit applies only to the gift tax, and the estate tax has no credit of its own.
D. One credit serves both taxes, so credit used on lifetime gifts is gone at death.

<!-- FORMAT: direct -->

### Answer key
**Q44: D** — Correct: the basic exclusion feeds both the estate tax credit and the gift tax credit [VERIFY: rp_2025_32 (§2.14)], and credit used against gift tax in one year reduces the credit left for later gifts or the estate [VERIFY: p559 (Applicable credit amount)]. Why not the others: A doubles the exclusion, when the same basic exclusion supports both credits; B invents a restoration rule, when lifetime use reduces what is left; C overlooks the estate tax credit allowed to every decedent's estate.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-form-709 -->

**Q45.** For the generation-skipping transfer tax, a skip person includes

A. the donor's spouse
B. the donor's adult son
C. the donor's younger brother
D. the donor's grandchild

<!-- FORMAT: incomplete -->

### Answer key
**Q45: D** — Correct: a skip person belongs to a generation two or more below the donor, and a grandchild is the usual example [VERIFY: p559 (Generation-Skipping Transfer Tax)]. Why not the others: A is in the donor's own generation; B is one generation below the donor, not two; C is a sibling in the donor's generation.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gst-tax -->

**Q46.** In 2026 a widow who still has her full GST exemption makes a $16,250,000 direct-skip gift to her grandson and allocates her entire exemption to it. She already used her 2026 annual exclusion for him on an earlier gift. Ignoring the gift tax itself, what GST tax results?

A. $462,500
B. $500,000
C. $1,000,000
D. $1,250,000

<!-- FORMAT: direct -->

### Answer key
**Q46: B** — Correct: her annual exclusion for him is already used, so no part of the transfer is a nontaxable gift and the whole $16,250,000 is exposed to GST tax. The 2026 GST exemption is $15,000,000 [VERIFY: rp_2025_32 (§2.14)], and the GST tax is figured on the transfer after the exemption at the maximum estate and gift tax rate [VERIFY: p559 (Generation-Skipping Transfer Tax)] of 40 percent [VERIFY: usc26_2001 ((c))]: 16,250,000 - 15,000,000 = 1,250,000 and 0.40 x 1,250,000 = 500,000. Why not the others: A uses the 37 percent top income tax rate, 0.37 x 1,250,000 = 462,500; C adds a gift tax figured the same way, 2 x 500,000 = 1,000,000, though the question sets the gift tax aside; D stops at the amount above the exemption and never applies the rate.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gst-tax -->

**Q47.** All of the following are types of generation-skipping transfers **EXCEPT**:

A. an outright gift from a grandmother to her daughter
B. a direct skip, such as a gift from a grandmother straight to her grandson
C. a taxable distribution from a trust to the grandmother's grandson
D. a taxable termination, when a trust interest ends and the property passes to the grandson

<!-- FORMAT: except -->

### Answer key
**Q47: A** — Correct: the three forms are the direct skip, the taxable distribution and the taxable termination, and each involves a skip person [VERIFY: p559 (Generation-Skipping Transfer Tax)]. A daughter is one generation below her mother, so a gift to her is not a generation-skipping transfer. Why not the others: B describes a direct skip, one of the three forms; C describes a taxable distribution, one of the three forms; D describes a taxable termination, one of the three forms.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gst-tax -->

**Q48.** When your client sells her vacation home to her son for $200,000 while it is worth $350,000,

A. she has made no gift, because the son paid something for the home
B. the son reports $150,000 of income
C. she has made a $350,000 gift
D. she has made a gift equal to the $150,000 difference

<!-- FORMAT: incomplete -->

### Answer key
**Q48: D** — Correct: a sale for less than full value can be a gift [VERIFY: p559 (Gift Tax)], and the gift is 350,000 - 200,000 = 150,000, which is above the annual exclusion. Why not the others: A ignores that a sale for less than full value can be a gift; B taxes the recipient, who has no income from a gift; C treats the whole value as a gift and ignores the price the son paid.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gift-tax-basics -->

**Q49.** Your client's aunt gave her $100,000 in cash in 2026. What federal tax consequences does your client, the recipient, have?

A. She must report the $100,000 as other income on Schedule 1 of her return.
B. She owes gift tax on the $81,000 above the annual exclusion.
C. None, because the gift is not her income and any gift tax falls on her aunt alone.
D. She must file Form 709 herself to report the gift she received from her aunt.

<!-- FORMAT: direct -->

### Answer key
**Q49: C** — Correct: gross income excludes property received by gift [VERIFY: usc26_102 ((a))], and the person who receives a gift generally owes no gift tax [VERIFY: p559 (Person receiving the gift or bequest)]. Why not the others: A taxes the gift as income, which the Code excludes from gross income; B puts the gift tax on the recipient instead of the donor; D has the recipient file the donor's return.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gift-tax-basics -->

**Q50.** For gifts made in 2026, how much can a married couple who elect gift-splitting give one person without making a taxable gift?

A. $19,000
B. $30,000
C. $36,000
D. $38,000

<!-- FORMAT: direct -->

### Answer key
**Q50: D** — Correct: each spouse is treated as making half the gift and applies a $19,000 exclusion to it [VERIFY: usc26_2513 ((a)(1))] [VERIFY: rp_2025_32 (§4.42(1))]: 2 x 19,000 = 38,000. Why not the others: A gives the one-donor exclusion and forgets that splitting doubles it; B doubles the $15,000 exclusion from 2018 through 2021, 2 x 15,000 = 30,000; C doubles the 2024 exclusion, 2 x 18,000 = 36,000.

<!-- TAG: d6 | OUTLINE: 6.3 | TEACH: ch13-gift-splitting -->

## The FBAR (6.4) {#ch13-fbar}

Chapter 3 introduced the two foreign reports as triggers. This section covers what each one requires and what happens when a client misses one.

The FBAR is FinCEN Form 114, the Report of Foreign Bank and Financial Accounts. It is a Bank Secrecy Act report, not a tax form.

**Who files.** A United States person means a U.S. citizen, a resident alien and an entity (corporation, partnership, trust, limited liability company) formed under U.S. law [VERIFY: cfr31_1010_350 ((b))]. Estates are covered too [VERIFY: irs_fbar_compare (Who must file?)]. The duty comes from either of two links to a bank, securities or other financial account located in a foreign country: a **financial interest** in it, or **signature or other authority** over it [VERIFY: cfr31_1010_350 ((a))].

- **Financial interest** includes accounts in the person's own name, accounts held by an agent or nominee for the person, accounts owned by a corporation or partnership in which the person owns more than 50 percent, and accounts of certain trusts [VERIFY: cfr31_1010_350 ((e)(2))].
- **Signature authority** is the power to direct the disposition of the money in the account by communicating with the institution [VERIFY: cfr31_1010_350 ((f)(1))]. An employee who can sign on a private employer's foreign account files even with no ownership. The exceptions cover officers and employees of regulated banks and securities firms, and of companies with listed securities, who have no financial interest in the account [VERIFY: cfr31_1010_350 ((f)(2))].

**The threshold.** The FBAR is required when the combined value of all the person's foreign financial accounts is more than $10,000 at any time during the calendar year [VERIFY: irs_fbar_compare (Reporting threshold)]. Add the balances on the same day; every account is then reported, including small ones.

**What counts as a foreign account.** Location decides it. A U.S. bank's branch abroad holds a reportable foreign account, while a foreign bank's branch inside the United States does not. Foreign real estate, foreign currency and other property held directly are not accounts [VERIFY: irs_fbar_compare (Types of foreign assets)].

**Filing.** The FBAR is filed electronically through FinCEN's BSA E-Filing System, never with the income tax return. It must be received by April 15 after the calendar year, with an automatic 6-month extension to October 15 [VERIFY: irs_fbar_compare (When due?; Where to file?)]. The published regulation text still shows an older June 30 date [VERIFY: cfr31_1010_306 ((c))]; that date no longer applies. Maximum values come from the periodic statements and are converted to dollars at the end-of-year exchange rate [VERIFY: irs_fbar_compare (How are maximum account or asset values determined)]. A person with a financial interest in, or signature authority over, 25 or more foreign accounts may give only the number of accounts and basic information, and supply details when asked [VERIFY: cfr31_1010_350 ((g)(1)-(2))].

**Penalties.** FBAR civil penalties are adjusted for inflation every year, willful violations carry much larger penalties than non-willful ones, and criminal penalties may also apply [VERIFY: irs_fbar_compare (Penalties)]. The 2026 inflation-adjusted amounts are not in this book's sources, so check FinCEN's current figures before you quote a number to a client.

## Form 8938 (6.4) {#ch13-form-8938}

Form 8938, Statement of Specified Foreign Financial Assets, comes from the Internal Revenue Code (section 6038D) and is attached to the income tax return. An individual who holds an interest in specified foreign financial assets reports them when their total value is above $50,000, or a higher amount the regulations set [VERIFY: usc26_6038d ((a))].

**Specified foreign financial assets** are financial accounts at foreign financial institutions, plus the following when not held in an account at a financial institution: stock or securities issued by a non-U.S. person, financial instruments or contracts with a non-U.S. issuer or counterparty, and interests in foreign entities [VERIFY: usc26_6038d ((b))].

**Thresholds** [VERIFY: cfr26_1_6038d_2 ((a)(1)-(4))]:

| Filer | Last day of the year more than | Any time during the year more than |
|---|---|---|
| Unmarried or married filing separately, living in the United States | $50,000 | $75,000 |
| Married filing jointly, living in the United States | $100,000 | $150,000 |
| Unmarried or married filing separately, living abroad | $200,000 | $300,000 |
| Married filing jointly, living abroad | $400,000 | $600,000 |

Either test triggers the form. "Living abroad" means the client is a qualified individual under the foreign earned income exclusion rules: a tax home in a foreign country plus either bona fide residence abroad for an uninterrupted period that includes a full tax year, or presence abroad for at least 330 full days in any 12 consecutive months [VERIFY: usc26_911 ((d)(1))]. A married couple filing jointly files one Form 8938 covering both spouses' assets [VERIFY: cfr26_1_6038d_2 ((a)(2))].

**When no form is due.** A client who is not required to file an income tax return for the year does not file Form 8938 for that year [VERIFY: cfr26_1_6038d_2 ((a)(7)(i))]. A client who must file reports the assets even if they produced no taxable income [VERIFY: cfr26_1_6038d_2 ((a)(8))].

**Penalties** [VERIFY: usc26_6038d ((d))]:

- $10,000 for failing to furnish the information;
- if the failure continues more than 90 days after the IRS mails a notice, another $10,000 for each 30-day period, or fraction of one, during which it continues after those 90 days;
- the continuation penalty is capped at $50,000, so the most for one failure is 10,000 + 50,000 = 60,000, or $60,000 [VERIFY: irs_fbar_compare (Penalties)].

No penalty applies if the failure was due to reasonable cause and not willful neglect, but a foreign country's penalty for disclosing the information is expressly not reasonable cause [VERIFY: usc26_6038d ((g))]. If the IRS shows that a client has foreign assets and the client does not show their value, the assets are presumed to be worth more than the $50,000 threshold for penalty purposes [VERIFY: usc26_6038d ((e))].

**Worked example.** A client ignored an IRS notice about a missing Form 8938, and the failure continued 45 days past the 90-day period. Count the continuation periods: 45 / 30 = 1.5 -> rounds up to 2, then 2 x 10,000 = 20,000. The total penalty is 10,000 + 20,000 = 30,000, or $30,000.

## FBAR and Form 8938 side by side (6.4) {#ch13-fbar-vs-8938}

Filing one report never satisfies the other, and the exam likes the differences [VERIFY: irs_fbar_compare (Who must file?; Reporting threshold; When due?; Where to file?; Types of foreign assets)]:

| Point | FBAR (FinCEN Form 114) | Form 8938 |
|---|---|---|
| Law | Bank Secrecy Act (Title 31) | Internal Revenue Code section 6038D |
| Filed with | FinCEN, electronically | The IRS, attached to the income tax return |
| Who | U.S. persons, including citizens, resident aliens, entities, trusts and estates | Specified individuals (citizens, resident aliens, certain nonresident aliens) and specified domestic entities |
| Threshold | More than $10,000 combined at any time | $50,000 to $600,000, by filing status and residence |
| Due | April 15, automatic extension to October 15 | With the return, including extensions |
| Signature authority only | Reported | Not reported unless the client also has an interest |
| Foreign branch of a U.S. bank | Reported | Not reported |
| Foreign stock held outside an account | Not reported | Reported |
| Foreign partnership interest | Not reported | Reported |
| Foreign mutual fund | Reported | Reported |
| Foreign real estate held directly | Not reported | Not reported |

## Forms 3520, 5471 and 8865 (6.4) {#ch13-other-foreign-forms}

Three more information returns round out the international reporting the exam names. Each carries its own penalties, and an understatement of tax tied to an asset that should have been disclosed on one of them can draw a larger accuracy-related penalty [VERIFY: p550 (Undisclosed foreign financial asset understatement)].

- **Form 3520** reports a client's creation of a foreign trust or transfer of money or property to one, distributions received from a foreign trust, and the receipt of large gifts or bequests from foreign persons [VERIFY: p550 (Undisclosed foreign financial asset understatement)] [VERIFY: i1040gi (Foreign accounts and trusts)]. For 2026, amounts a U.S. person treats as gifts from foreign corporations or foreign partnerships must be reported once the year's total is more than $20,573 [VERIFY: rp_2025_32 (§4.47)]. Gifts and bequests from foreign individuals and foreign estates have a much higher reporting threshold; take it from the current Form 3520 instructions [VERIFY: i1040gi (Gifts and bequests)].
- **Form 5471** is the information return a U.S. person files about certain foreign corporations, for example as a shareholder, officer or director of one [VERIFY: p550 (Undisclosed foreign financial asset understatement)].
- **Form 8865** reports a U.S. person's dealings with certain foreign partnerships. It covers control of a foreign partnership, certain transfers to one, and the acquisition, disposition or substantial change of an interest in one [VERIFY: p550 (Undisclosed foreign financial asset understatement)].

Which category of filer a client falls into, and when each form is due, depends on the form's own instructions. The 2026 instructions for these forms are not yet posted, so check the current ones before you advise a client. A client who reports a foreign trust or account also answers the foreign account and trust questions in Part III of Schedule B [VERIFY: i1040gi (Foreign accounts and trusts)].

<!-- FACT-CHECK: due dates and filer categories for Forms 3520, 5471 and 8865 are taught only as "check the current instructions" | no 2026 form instructions cached; not keyed -->

### Practice set: international information returns (Q51-Q65)

**Q51.** Which of the following U.S. persons must file an FBAR for 2026?

A. A bookkeeper who can sign on her private employer's $40,000 account in Mexico
B. A citizen whose only foreign asset is a vacation condo in Portugal that he owns directly
C. A citizen with $60,000 in an account at a U.S. branch of a foreign bank
D. A resident alien who keeps $30,000 of euro bills in a safe at home

<!-- FORMAT: direct -->

### Answer key
**Q51: A** — Correct: a U.S. person with signature or other authority over a foreign financial account files even without a financial interest in it [VERIFY: cfr31_1010_350 ((a); (f)(1))], once the accounts exceed $10,000 in total at any time [VERIFY: irs_fbar_compare (Reporting threshold)]. The signer exceptions cover employees of regulated financial institutions and listed companies, not a private employer [VERIFY: cfr31_1010_350 ((f)(2))]. Why not the others: B holds foreign real estate directly, which is not a financial account; C uses a U.S. branch of a foreign bank, which is not an account in a foreign country; D holds foreign currency directly, not in a financial account.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-fbar -->

**Q52.** All of the following statements about the FBAR for calendar year 2026 are true **EXCEPT**:

A. It is attached to the client's 2026 Form 1040.
B. It is filed electronically through FinCEN's BSA E-Filing System.
C. Account values are converted to U.S. dollars at the end-of-year exchange rate.
D. A filer with a financial interest in 25 or more foreign accounts may list just the number of accounts and basic information.

<!-- FORMAT: except -->

### Answer key
**Q52: A** — Correct: the FBAR goes to FinCEN and is not filed with a federal tax return [VERIFY: irs_fbar_compare (Where to file?)], while Form 8938 is the report that is attached to the return. Why not the others: B states the actual filing method; C states the actual conversion rule; D states the actual rule for 25 or more accounts.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-fbar -->

**Q53.** A married couple files a joint 2026 return. Both are U.S. citizens who were bona fide residents of Germany for all of 2026, with their tax home there. Their specified foreign financial assets were worth $450,000 on December 31, 2026, and $520,000 at their highest during the year. What is their Form 8938 obligation?

A. They need not file, because the highest value never passed $600,000.
B. They must attach Form 8938, because their year-end value is more than $400,000.
C. They need not file, because taxpayers living abroad are exempt from Form 8938.
D. They must file Form 8938 with FinCEN instead of with their return.

<!-- FORMAT: direct -->

### Answer key
**Q53: B** — Correct: joint filers who are qualified individuals living abroad must file when their assets top $400,000 at year-end or $600,000 at any time [VERIFY: cfr26_1_6038d_2 ((a)(4))], and a full tax year of bona fide foreign residence with a foreign tax home makes them qualified individuals [VERIFY: usc26_911 ((d)(1))]. Why not the others: A looks only at the any-time test, when the year-end test alone triggers the form; C invents an exemption, when living abroad only raises the thresholds; D sends the form to FinCEN, when Form 8938 is attached to the income tax return.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-form-8938 -->

**Q54.** Your client was required to file Form 8938 for 2026 and did not. The IRS mailed a notice, and the failure continued for 75 days after the 90-day period following the notice ended. What is the total section 6038D penalty, before any reasonable cause relief?

A. $30,000
B. $35,000
C. $40,000
D. $60,000

<!-- FORMAT: direct -->

### Answer key
**Q54: C** — Correct: the penalty is $10,000, plus $10,000 for each 30-day period or fraction of one after the 90 days [VERIFY: usc26_6038d ((d)(1)-(2))]: 75 / 30 = 2.5 -> rounds up to 3, 3 x 10,000 = 30,000 and 10,000 + 30,000 = 40,000. Why not the others: A drops the partial period, 2 x 10,000 = 20,000 and 10,000 + 20,000 = 30,000; B charges for 2.5 periods, 2.5 x 10,000 = 25,000 and 10,000 + 25,000 = 35,000; D counts from the notice date, 90 + 75 = 165 and 165 / 30 = 5.5 -> rounds up to 6, so 6 x 10,000 = 60,000, which the cap cuts to 50,000, and 10,000 + 50,000 = 60,000.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-form-8938 -->

**Q55.** Counting the initial penalty and the largest possible continuation penalty, the most a client can owe under section 6038D for one failure to file Form 8938 is

A. $50,000
B. $60,000
C. $70,000
D. $100,000

<!-- FORMAT: incomplete -->

### Answer key
**Q55: B** — Correct: the $10,000 initial penalty plus continuation penalties capped at $50,000 [VERIFY: usc26_6038d ((d)(1)-(2))] gives 10,000 + 50,000 = 60,000 [VERIFY: irs_fbar_compare (Penalties)]. Why not the others: A counts only the capped continuation penalty and leaves out the initial $10,000; C adds the initial penalty a second time, 60,000 + 10,000 = 70,000; D borrows the $100,000 figure from the older willful FBAR penalty.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-form-8938 -->

**Q56.** Your client, a U.S. citizen living in the United States, meets both reporting thresholds. Which of her assets is reportable on Form 8938 but **NOT** on the FBAR?

A. An account at a foreign branch of a U.S. bank where she keeps savings
B. Foreign company shares she holds directly, outside any account
C. A rental house in Spain that she holds in her own name
D. Shares of a foreign mutual fund held in a foreign brokerage account

<!-- FORMAT: except -->

### Answer key
**Q56: B** — Correct: foreign stock or securities held outside a financial account are specified foreign financial assets for Form 8938 [VERIFY: usc26_6038d ((b)(2)(A))] but are not FBAR accounts [VERIFY: irs_fbar_compare (Types of foreign assets)]. Why not the others: A is reportable on the FBAR but not on Form 8938; C is reportable on neither form; D is reportable on both forms.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-fbar-vs-8938 -->

**Q57.** Your client, a single U.S. citizen living in Ohio, held foreign accounts worth $90,000 at the end of 2026, but her income was so low that she is not required to file a 2026 income tax return. What does she owe for Form 8938?

A. She must file a 2026 return solely so that she can attach Form 8938 to it.
B. She must mail Form 8938 to the IRS by itself by April 15, 2027.
C. She must file Form 8938 because her accounts topped $10,000.
D. None, since she has no required return, though the FBAR rules still apply to her.

<!-- FORMAT: direct -->

### Answer key
**Q57: D** — Correct: a specified person who is not required to file an annual return need not file Form 8938 for that year [VERIFY: cfr26_1_6038d_2 ((a)(7)(i))], and because her accounts are above $10,000, the FBAR still applies [VERIFY: irs_fbar_compare (Reporting threshold)]. Why not the others: A ignores the rule that no Form 8938 is due for a year with no required return; B treats Form 8938 as a stand-alone filing, when it travels with a required return; C borrows the FBAR threshold.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-form-8938 -->

**Q58.** All of the following describe Form 8938 rather than the FBAR **EXCEPT**:

A. It is attached to the income tax return and is due with it, including any extensions.
B. Its thresholds depend on filing status and on whether the client lives abroad.
C. It covers a foreign account the client can sign on but has no financial interest in.
D. It can cover a foreign partnership interest held directly.

<!-- FORMAT: except -->

### Answer key
**Q58: C** — Correct: signature authority alone triggers the FBAR, while Form 8938 reaches such an account only if the client also has an interest in it [VERIFY: irs_fbar_compare (Types of foreign assets)]. Why not the others: A describes Form 8938, which travels with the return; B describes Form 8938's sliding thresholds; D describes Form 8938, which reaches foreign partnership interests.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-fbar-vs-8938 -->

**Q59.** A U.S. citizen who owns 60 percent of the shares of a U.S. corporation that holds an $80,000 bank account in Canada

A. has no FBAR duty, because the corporation owns the account
B. has a financial interest in that account for FBAR reporting purposes
C. reports the account only if she can personally sign on it
D. must file Form 8938 instead of the FBAR to report that account

<!-- FORMAT: incomplete -->

### Answer key
**Q59: B** — Correct: a U.S. person has a financial interest in an account owned by a corporation in which the person owns more than 50 percent of the vote or value [VERIFY: cfr31_1010_350 ((e)(2)(ii))]. Why not the others: A ignores the rule that ownership of more than 50 percent of a corporation is a financial interest in its accounts; C treats signature authority as the only route, when her ownership is itself a financial interest; D swaps the forms, when the account is an FBAR item for her.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-fbar -->

**Q60.** A U.S. person with a financial interest in 30 foreign financial accounts

A. must file a separate FBAR for each account
B. is exempt from the FBAR, because the accounts go on Form 8938 instead
C. must list each account's full details on Schedule B of the income tax return
D. may list just the account count and basic facts, giving details on request

<!-- FORMAT: incomplete -->

### Answer key
**Q60: D** — Correct: a person with a financial interest in 25 or more foreign accounts may give the number of accounts and certain basic information, supplying details when asked [VERIFY: cfr31_1010_350 ((g)(1))]. Why not the others: A invents one report per account; B swaps the forms, when the FBAR still applies; C puts FBAR details on the income tax return.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-fbar -->

**Q61.** For 2026, a U.S. person who receives amounts treated as gifts from foreign corporations or foreign partnerships must report them on Form 3520 once the year's total exceeds

A. $10,000
B. $19,000
C. $20,116
D. $20,573

<!-- FORMAT: incomplete -->

### Answer key
**Q61: D** — Correct: for tax years beginning in 2026 the reporting threshold for these gifts is $20,573 [VERIFY: rp_2025_32 (§4.47)], and Form 3520 is the return that reports large foreign gifts [VERIFY: i1040gi (Gifts and bequests)]. Why not the others: A uses the FBAR threshold; B uses the 2026 gift tax annual exclusion; C uses the 2025 threshold.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-other-foreign-forms -->

**Q62.** Your client, a U.S. citizen, acquired a 40 percent interest in a foreign partnership in 2026. Which information return is designed for U.S. persons' interests in, and changes in ownership of, foreign partnerships?

A. Form 8865
B. Form 5471
C. Form 3520
D. Form 2555 attached to Form 1040

<!-- FORMAT: direct -->

### Answer key
**Q62: A** — Correct: Form 8865 reports a U.S. person's dealings with certain foreign partnerships, including acquisitions, dispositions and substantial changes in ownership [VERIFY: p550 (Undisclosed foreign financial asset understatement)]. Check the current Form 8865 instructions for the client's filer category. Why not the others: B covers certain foreign corporations, not partnerships; C covers foreign trusts and large foreign gifts; D claims the foreign earned income exclusion.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-other-foreign-forms -->

**Q63.** Your client, a U.S. citizen, created a trust in a foreign country in 2026 and transferred $500,000 to it. Which form reports the creation of the trust and the transfer?

A. Form 5471
B. Form 8865
C. Form 8938 attached to the return
D. Form 3520

<!-- FORMAT: direct -->

### Answer key
**Q63: D** — Correct: the creation of, or a transfer of money or property to, certain foreign trusts is reported on Form 3520 [VERIFY: p550 (Undisclosed foreign financial asset understatement)] [VERIFY: i1040gi (Foreign accounts and trusts)]. Why not the others: A covers certain foreign corporations, not trusts; B covers certain foreign partnerships; C reports specified foreign financial assets in general and is not the return for creating or funding a foreign trust.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-other-foreign-forms -->

**Q64.** All of the following statements about FBAR penalties are true **EXCEPT**:

A. The civil penalty amounts are adjusted for inflation each year.
B. A willful violation can draw a much larger civil penalty than a non-willful violation.
C. Criminal penalties may also apply.
D. The penalty is figured on Schedule 2 of Form 1040 and paid with the income tax.

<!-- FORMAT: except -->

### Answer key
**Q64: D** — Correct: FBAR penalties are separate from the income tax return: the civil amounts are adjusted annually for inflation, willful failures draw larger penalties and criminal penalties may apply [VERIFY: irs_fbar_compare (Penalties)]. Why not the others: A is true, because the civil amounts are indexed annually; B is true, because willful failures carry larger penalties; C is true, because criminal penalties are available on top of the civil ones.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-fbar -->

**Q65.** Your client did not file a required Form 8938 because the foreign bank holding her account warned that the country's privacy law punishes disclosure of account information. Does that warning give her reasonable cause to avoid the section 6038D penalty?

A. Yes, because a foreign law that bars disclosure is automatically reasonable cause
B. No, because the Code says a foreign country's disclosure penalty is not reasonable cause
C. Yes, but only if her assets stayed below $75,000 at all times
D. No, because section 6038D has no reasonable cause exception at all

<!-- FORMAT: direct -->

### Answer key
**Q65: B** — Correct: the Code allows reasonable cause relief but states that a foreign jurisdiction's penalty for disclosing the information is not reasonable cause [VERIFY: usc26_6038d ((g))]. Why not the others: A reverses the Code, which says such a foreign penalty is not reasonable cause; C mixes in the filing threshold, which decides whether she had to file, not whether she had reasonable cause; D overstates the rule, because reasonable cause relief exists but the foreign-law excuse does not qualify.

<!-- TAG: d6 | OUTLINE: 6.4 | TEACH: ch13-form-8938 -->
