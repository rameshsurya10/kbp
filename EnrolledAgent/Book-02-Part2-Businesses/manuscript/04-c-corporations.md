# Chapter 4: C Corporations

<!-- drafting-notes: Domain d1, 50 items. Outline 1.10 forming a corporation, controlled groups and closely held corporations (16: Q1-Q16), 1.8 filing, due dates, penalties, estimated tax, accumulated earnings tax, minimum tax credit (14: Q17-Q30), 1.9 earnings and profits, distributions, dividends-received and charitable deductions, liquidations and redemptions (20: Q31-Q50). Formats: 30 direct, 12 incomplete sentence, 8 EXCEPT. Every 2026 figure read in tools/refcache: the 21 percent rate (usc26_11), the accumulated earnings tax (usc26_531, usc26_535), the dividends-received percentages (usc26_243), the 1 percent floor and 10 percent cap on corporate gifts (usc26_170 as amended by P.L. 119-21 section 70426), the minimum late-filing penalty for returns required to be filed in 2027 (rp_2025_32 section 4.52). Pub 542 (Rev. 1-2024) and the 2025 Form 1120 instructions supply rules only, never a number. Not keyed and not printed as figures: the length of the Form 7004 extension, the large-corporation taxable income threshold, the corporate alternative minimum tax threshold, the June 30 fiscal-year due-date exception (taught only as "check the 2026 instructions"). No figures in this chapter. No fictional personal names; clients are described by role. -->

Chapters 2 and 3 dealt with entities whose income flows through to the owners. A C corporation is different: it is a taxpayer in its own right. It files its own return, pays its own tax at a flat rate, and its owners pay a second tax when the profits come out as dividends. That two-level system explains almost every rule in this chapter. The Code lets owners move property into a corporation without tax, because nothing has really been cashed out. It then watches closely when value comes back out, because that is where the second tax lives. You will work through the life of a C corporation in that order: forming it, filing for it, and taking money and property out of it, all under tax year 2026 law.

## Forming a corporation under section 351 (1.10) {#ch04-section-351}

When owners transfer property to a corporation in exchange for its stock, they have swapped one asset for another. In principle that is a taxable exchange. Section 351 says otherwise: no gain or loss is recognized when property is transferred to a corporation solely for its stock and, right after the exchange, the transferors control the corporation [VERIFY: usc26_351 ((a))]. The reason is simple. An owner who incorporates a going business still holds the same economic investment, just in a new wrapper, so the Code defers the tax until the stock is sold.

**Control.** Section 351 borrows its control test from another part of the Code. In practice it means the transferors, as a group, must own at least 80 percent of the combined voting power of all voting stock and at least 80 percent of the shares of each class of nonvoting stock, measured immediately after the exchange [VERIFY: p542 (Control of a corporation)]. Three points follow:

- **The group counts together.** Several people who transfer property as part of the same plan are tested as one group, so two founders who each take 50 percent pass the test together [VERIFY: usc26_351 ((a))].
- **New or old corporation.** The rule works for a brand-new corporation and for one that has operated for years [VERIFY: p542 (Property Exchanged for Stock)].
- **Not every asset is "property".** Stock issued for services, for the corporation's own debt that is not evidenced by a security, or for interest that accrued on that debt while the transferor held it, is not issued for property [VERIFY: usc26_351 ((d))].

**Stock for services.** The services rule matters most in practice. Suppose your client contributes know-how and labor instead of assets. The shares she receives are pay for her work, so they are compensation income to her at their fair market value [VERIFY: usc26_61 ((a)(1))]. Worse, her shares do not count toward the 80 percent control test as shares received for property. Picture a founder who puts in equipment for 70 percent of the stock while a partner receives 30 percent for agreeing to run the business. The property transferors own only 70 percent, the control test fails, and the founder who contributed equipment is taxed on the full gain built into it [VERIFY: usc26_351 ((d)(1))].

**Investment companies.** Section 351 does not apply to a transfer of property to an investment company, a corporation that mostly holds cash, stock, securities and similar assets [VERIFY: usc26_351 ((e)(1))]. Without that rule, investors could pool appreciated securities in a new corporation and diversify without tax.

## Boot, liabilities and basis after a section 351 exchange (1.10) {#ch04-boot-liabilities-basis}

**Boot.** Transferors often take back something besides stock: cash, a note, a vehicle. Anything other than the stock the rule permits is called boot. Receiving boot does not blow up the whole exchange. Instead, the transferor recognizes gain, but no more than the cash plus the fair market value of the other property received [VERIFY: usc26_351 ((b)(1))]. A loss is never recognized in a section 351 exchange, even when boot is received [VERIFY: usc26_351 ((b)(2))].

Here is the two-step method:

1. Figure the **realized gain**: the fair market value of everything received, minus the adjusted basis of the property given up.
2. **Recognized gain** is the smaller of the realized gain and the boot.

Example: your client transfers a warehouse with an adjusted basis of $200,000 and a fair market value of $260,000 for stock worth $235,000 and $25,000 in cash. Realized gain is 260,000 - 200,000 = 60,000. The boot is $25,000, which is smaller, so she recognizes $25,000 of gain.

**The shareholder's basis in the stock.** The stock takes the basis of the property given up, decreased by the cash and the fair market value of other boot received, and increased by any gain recognized [VERIFY: usc26_358 ((a)(1))]. In the warehouse example: 200,000 - 25,000 = 175,000, and 175,000 + 25,000 = 200,000. Notice that the result preserves the $35,000 of gain she did not recognize: her stock is worth $235,000 but has a basis of $200,000. Boot other than cash takes its fair market value as its basis [VERIFY: usc26_358 ((a)(2))].

**The corporation's basis in the property.** The corporation steps into the transferor's shoes. Its basis in the property it receives is the transferor's basis, increased by any gain the transferor recognized [VERIFY: usc26_362 ((a)(1))]. In the warehouse example: 200,000 + 25,000 = 225,000. The cash paid out does not reduce the corporation's basis.

**Liabilities.** Owners often move property that carries a mortgage or bring business debts along with the business. Three rules control what happens:

- **The general rule (section 357(a)).** The corporation's assumption of a transferor's liability is not treated as money or other property, so it does not trigger gain [VERIFY: usc26_357 ((a))]. For the shareholder's stock basis, however, the assumed liability is treated as money received, so it reduces basis [VERIFY: usc26_358 ((d)(1))]. That makes sense: the shareholder has been relieved of a debt.
- **Tax avoidance (section 357(b)).** If the principal purpose of the assumption was to avoid tax, or was not a bona fide business purpose, the entire liability is treated as money received [VERIFY: usc26_357 ((b)(1))]. The classic case is an owner who borrows against an asset just before incorporating, spends the cash personally, and lets the corporation take over the loan.
- **Liabilities in excess of basis (section 357(c)).** If the total liabilities assumed exceed the total adjusted basis of the property transferred, the excess is gain [VERIFY: usc26_357 ((c)(1))]. Without this rule, the shareholder would end up with a negative stock basis. The excess-of-basis rule does not apply when the tax-avoidance rule already does [VERIFY: usc26_357 ((c)(2))].

Example: your client transfers a shop building with an adjusted basis of $90,000 and a fair market value of $250,000, subject to a $110,000 mortgage he took out years ago to buy it. The liability exceeds the basis by 110,000 - 90,000 = 20,000, so he recognizes $20,000 of gain even though he received no cash.

## Controlled groups and closely held corporations (1.10) {#ch04-controlled-closely-held}

Owners sometimes split one business among several corporations. The controlled group rules treat related corporations as one where the Code says so, so that splitting does not multiply tax benefits.

**Parent-subsidiary group.** A chain of corporations with a common parent is a controlled group when the parent owns at least 80 percent of the voting power or at least 80 percent of the value of at least one other member, and each other member is at least 80 percent owned (by vote or by value) by one or more other members of the group [VERIFY: usc26_1563 ((a)(1))]. Ownership by several members is added together. A parent that owns 70 percent of a company directly, while its own 80-percent subsidiary owns another 15 percent, brings that company into the group: 70 + 15 = 85 percent.

**Brother-sister group.** Two or more corporations form a brother-sister group when 5 or fewer individuals, estates or trusts own more than 50 percent of the voting power or more than 50 percent of the value of each corporation, counting each person's stock only to the extent it is identical across the corporations [VERIFY: usc26_1563 ((a)(2))]. "Identical" means you take each owner's smallest percentage across the corporations and add those up. If one owner holds 55 percent of one company and 20 percent of another, only 20 percent counts for her.

**Why membership matters.** The members of a controlled group report on Schedule O (Form 1120) how certain tax benefits are apportioned among them [VERIFY: p542 (Tax Rates)]. One benefit that is shared is the minimum accumulated earnings credit covered later in this chapter; the Code points to a separate limit on that credit for controlled corporations [VERIFY: usc26_535 ((c)(5))].

**Closely held corporations.** For the at-risk and passive activity rules, a C corporation is closely held if 5 or fewer individuals own, directly or indirectly, more than 50 percent of the value of its stock at some point in the second half of its tax year [VERIFY: p542 (Closely held corporations)]. The at-risk rules reach that definition through a cross-reference to the personal holding company stock test [VERIFY: usc26_465 ((a)(1)(B))]. Two consequences matter on the exam:

- **At-risk limits.** A closely held C corporation can deduct losses from an activity only up to its amount at risk in that activity [VERIFY: p542 (At-Risk Limits)].
- **Passive activity limits, with a corporate twist.** A closely held C corporation is subject to the passive activity loss rules [VERIFY: usc26_469 ((a)(2)(B))]. But if it is not a personal service corporation, it may use a passive loss to offset its net active income [VERIFY: usc26_469 ((e)(2)(A))]. Net active income is taxable income figured without passive items and without portfolio income such as interest and dividends [VERIFY: usc26_469 ((e)(2)(B))]. So a family manufacturing company that owns a rental building can use the rental loss against its manufacturing profit, but not against its investment income. The corporation is treated as materially participating in an activity only if shareholders owning more than 50 percent of the stock by value materially participate [VERIFY: usc26_469 ((h)(4))].

### Practice set: forming a corporation (Q1-Q16)

**Q1.** For a transfer of property to a corporation to qualify under section 351, the transferors as a group must own, immediately after the exchange, stock with

A. more than 50 percent of the total value of all outstanding shares, counting every class
B. at least 80 percent of the total value of the stock, with voting and nonvoting shares added together
C. at least 80 percent of the voting power and 80 percent of the shares of each nonvoting class
D. at least 50 percent of the voting power plus at least 80 percent of the value of all classes combined

### Answer key
**Q1: C** — Correct: section 351 requires the transferors to be in control right after the exchange [VERIFY: usc26_351 ((a))], which means at least 80 percent of the combined voting power and at least 80 percent of the shares of each class of nonvoting stock [VERIFY: p542 (Control of a corporation)]. Why not the others: A uses a more-than-50-percent value test, which belongs to brother-sister controlled groups and not to section 351; B replaces the voting-power test and the class-by-class test with one combined value test; D cuts the voting-power threshold to 50 percent.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-section-351 -->

**Q2.** Your client, a sole proprietor, incorporates her business. She transfers land with an adjusted basis of $90,000 and a fair market value of $150,000 to a new corporation and receives all of its stock, worth $130,000, plus $20,000 in cash. How much gain does she recognize?

A. $20,000
B. $40,000
C. $60,000
D. $80,000

### Answer key
**Q2: A** — Correct: she owns all the stock, so the control test is met and only the boot can trigger gain [VERIFY: usc26_351 ((b)(1))]; the realized gain is 150,000 - 90,000 = 60,000, the cash is 150,000 - 130,000 = 20,000, and the recognized gain is the smaller of the two, so $20,000. Why not the others: B subtracts the cash from the realized gain (60,000 - 20,000 = 40,000) instead of using the cash as a cap on the gain; C recognizes the whole realized gain as if section 351 did not apply; D adds the cash to the realized gain (60,000 + 20,000 = 80,000).

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-boot-liabilities-basis -->

**Q3.** Two unrelated individuals form a corporation. One transfers equipment with an adjusted basis of $50,000 and a fair market value of $140,000 for 70 percent of the stock. The other receives the remaining 30 percent for agreeing to manage the business for its first two years and transfers nothing else. What is the result for the founder who transferred the equipment?

A. No gain, because the two founders together own all of the stock right after the exchange
B. No gain, because stock received for future management services counts as stock received for property
C. A gain of $27,000, the share of the built-in gain that shifted to the other founder
D. A gain of $90,000, because the property transferors own only 70 percent of the stock

### Answer key
**Q3: D** — Correct: stock issued for services is not issued for property [VERIFY: usc26_351 ((d)(1))], so only the equipment transferor counts toward control, and 70 percent falls short of the 80 percent test [VERIFY: p542 (Control of a corporation)]; the exchange is taxable, and the realized gain is 140,000 - 50,000 = 90,000. Why not the others: A counts the service provider's shares toward control, which the services rule does not allow; B treats services as property, which the Code expressly rejects; C taxes only a 30 percent slice of the gain (0.3 x 90,000 = 27,000), but a failed section 351 exchange is taxable in full.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-section-351 -->

**Q4.** When an individual receives stock in a newly formed corporation solely in exchange for services, the individual

A. defers the income until the stock is sold, because the transfer falls under section 351
B. has compensation income equal to the fair market value of the stock received
C. has no income yet but must take a zero basis in the shares received
D. reports capital gain equal to the value of the stock in the year it is received

### Answer key
**Q4: B** — Correct: services are not property for section 351 [VERIFY: usc26_351 ((d)(1))], so the nonrecognition rule does not reach these shares, and their value is pay for services that is included in gross income [VERIFY: usc26_61 ((a)(1))]. Why not the others: A extends section 351 to services, which the Code excludes; C invents a deferral with a zero basis that no rule provides; D treats pay for services as capital gain instead of ordinary compensation.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-section-351 -->

**Q5.** Your client transfers equipment with an adjusted basis of $100,000 and a fair market value of $110,000 to a corporation, and the exchange qualifies under section 351. He receives stock worth $90,000 and $20,000 in cash. What is his basis in the stock?

A. $80,000
B. $90,000
C. $100,000
D. $110,000

### Answer key
**Q5: B** — Correct: the realized gain is 110,000 - 100,000 = 10,000, and the whole 10,000 is recognized because the 20,000 of cash is larger [VERIFY: usc26_351 ((b)(1))]; stock basis starts at the equipment's basis less the cash, 100,000 - 20,000 = 80,000, and adds the recognized gain, 80,000 + 10,000 = 90,000 [VERIFY: usc26_358 ((a)(1))]. Why not the others: A subtracts the cash but leaves out the gain recognized; C carries over the equipment's basis with no adjustment for the cash or the gain; D uses the equipment's fair market value as if the exchange were fully taxable.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-boot-liabilities-basis -->

**Q6.** In an exchange that qualifies under section 351, your client transfers land with an adjusted basis of $50,000 and a fair market value of $80,000 and receives stock worth $70,000 plus $10,000 in cash. What is the corporation's basis in the land?

A. $40,000
B. $50,000
C. $60,000
D. $80,000

### Answer key
**Q6: C** — Correct: the corporation takes the transferor's basis increased by the gain the transferor recognized [VERIFY: usc26_362 ((a)(1))]; the realized gain is 80,000 - 50,000 = 30,000, the recognized gain is limited to the 10,000 of cash [VERIFY: usc26_351 ((b)(1))], and 50,000 + 10,000 = 60,000. Why not the others: A subtracts the cash (50,000 - 10,000 = 40,000), a shareholder-side adjustment that does not apply to the corporation's basis; B ignores the gain the transferor recognized; D gives the corporation a fair market value basis as if the exchange were fully taxable.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-boot-liabilities-basis -->

**Q7.** In a section 351 exchange, a transferor who receives a used truck from the corporation in addition to stock takes a basis in the truck equal to

A. the corporation's adjusted basis in the truck just before the exchange
B. the basis of the property given up, less the value of the stock received
C. zero, because the truck is boot and not stock in the corporation
D. its fair market value on the date of the exchange

### Answer key
**Q7: D** — Correct: other property received in the exchange takes its fair market value as its basis [VERIFY: usc26_358 ((a)(2))]. Why not the others: A carries over the corporation's basis, a rule that applies to property a corporation receives and not to property it hands out; B invents a leftover-basis allocation that the Code uses only for the stock; C confuses boot, which is taxable when received, with an asset that has no basis.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-boot-liabilities-basis -->

**Q8.** All of the following statements about section 351 are true **EXCEPT**:

A. It can apply to a transfer to a corporation that has been operating for many years
B. Several people who transfer property under the same plan are counted together for control
C. Stock received for the corporation's debt that is not evidenced by a security is not received for property
D. A transferor who receives cash along with stock may deduct a loss up to the amount of the cash

### Answer key
**Q8: D** — Correct: when boot is received, gain may be recognized, but no loss is recognized [VERIFY: usc26_351 ((b)(2))]. Why not the others: A is a true statement, since the rule applies whether the corporation is new or already operating [VERIFY: p542 (Property Exchanged for Stock)]; B is a true statement, because control is tested for the transferors as a group [VERIFY: usc26_351 ((a))]; C is a true statement under the rule for corporate debt not evidenced by a security [VERIFY: usc26_351 ((d)(2))].

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-section-351 -->

**Q9.** When a corporation assumes a transferor's ordinary business liability in a section 351 exchange, and the liability is less than the total adjusted basis of the property transferred, the assumption is generally

A. treated as cash received, so the transferor recognizes gain up to the amount of the liability
B. not treated as money for gain, though it reduces the transferor's basis in the stock
C. disregarded entirely, both for the gain and for the transferor's basis in the stock
D. treated as a contribution to capital that increases the transferor's basis in the stock

### Answer key
**Q9: B** — Correct: the assumption is not money or other property for purposes of gain [VERIFY: usc26_357 ((a))], but it is treated as money received when the shareholder figures the basis of the stock [VERIFY: usc26_358 ((d)(1))]. Why not the others: A applies the tax-avoidance rule to an ordinary business liability; C forgets the basis reduction that the assumption causes; D runs the basis adjustment in the wrong direction.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-boot-liabilities-basis -->

**Q10.** Your client transfers a building with an adjusted basis of $120,000 and a fair market value of $300,000 to a corporation in an exchange that qualifies under section 351. The corporation takes the building subject to a $160,000 mortgage that your client took out years ago to buy it, and issues your client stock worth $140,000. How much gain must your client recognize?

A. $40,000
B. $140,000
C. $160,000
D. $180,000

### Answer key
**Q10: A** — Correct: when the liabilities assumed exceed the adjusted basis of the property transferred, the excess is gain [VERIFY: usc26_357 ((c)(1))], so 160,000 - 120,000 = 40,000. Why not the others: B treats the value of the stock received as gain; C treats the whole mortgage as money received, which happens only under the tax-avoidance rule and this was an old purchase-money loan; D recognizes the full realized gain (300,000 - 120,000 = 180,000) as if section 351 did not apply.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-boot-liabilities-basis -->

**Q11.** Two weeks before incorporating, your client borrowed $60,000 against equipment and used the money for a family vacation and personal debts. The new corporation assumes the loan when she transfers the equipment in an exchange that otherwise qualifies under section 351. How is the assumption treated?

A. Not as money, because a liability assumed in a section 351 exchange is not treated as boot
B. As gain only to the extent that the loan exceeds her adjusted basis in the equipment
C. As a reduction of the corporation's basis in the equipment, with no effect on her return
D. As money received, in the full amount of the liability, for purposes of section 351

### Answer key
**Q11: D** — Correct: when the principal purpose of the assumption was to avoid tax, or was not a bona fide business purpose, the whole liability is treated as money received [VERIFY: usc26_357 ((b)(1))]. Why not the others: A states the general rule but ignores its tax-avoidance exception; B applies the excess-of-basis rule, which does not apply when the tax-avoidance rule does [VERIFY: usc26_357 ((c)(2))]; C invents a corporate-side adjustment in place of the shareholder's boot.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-boot-liabilities-basis -->

**Q12.** Two unrelated individuals own all of the stock of two corporations, each with one class of voting stock. The first individual owns 60 percent of Corporation X and 30 percent of Corporation Y. The second owns 40 percent of X and 70 percent of Y. What is their combined identical ownership for the brother-sister controlled group test?

A. 30 percent
B. 40 percent
C. 70 percent
D. 100 percent

### Answer key
**Q12: C** — Correct: identical ownership counts each person's stock only to the extent it is the same in each corporation, so each owner's smaller holding counts [VERIFY: usc26_1563 ((a)(2))]: 30 + 40 = 70, which is more than 50 percent, so X and Y form a brother-sister group. Why not the others: A counts only the first individual's smaller holding; B counts only the second individual's smaller holding; D counts total ownership instead of identical ownership.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-controlled-closely-held -->

**Q13.** A parent corporation owns 85 percent of the voting stock of Sub A and 60 percent of the voting stock of Sub B. Sub A owns another 25 percent of Sub B's voting stock. Which corporations make up a parent-subsidiary controlled group?

A. The parent and Sub A only, because the parent owns less than 80 percent of Sub B directly
B. The parent together with Sub A and Sub B because members jointly hold 85 percent of Sub B
C. The parent and Sub B only, because the parent owns more than half of each company it holds
D. No group exists, because the parent and Sub A split the ownership of Sub B between them

### Answer key
**Q13: B** — Correct: the parent owns at least 80 percent of Sub A, and every other member must be at least 80 percent owned by one or more other group members [VERIFY: usc26_1563 ((a)(1))]; the parent and Sub A together hold 60 + 25 = 85 percent of Sub B. Why not the others: A tests Sub B against the parent's direct holding alone and ignores the chain rule; C applies a more-than-half test that belongs to brother-sister groups; D treats split ownership as fatal when the Code adds the members' holdings together.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-controlled-closely-held -->

**Q14.** All of the following are true of a controlled group of corporations **EXCEPT**:

A. Each member computes its own full minimum accumulated earnings credit as a separate company
B. Members report how certain tax benefits are apportioned among them on Schedule O (Form 1120)
C. A brother-sister group is tested by the stock owned by individuals, estates or trusts
D. A parent-subsidiary group can rest on 80 percent of value instead of voting power

### Answer key
**Q14: A** — Correct: the Code points to a separate limit on the minimum accumulated earnings credit for controlled corporations [VERIFY: usc26_535 ((c)(5))], so the members do not each claim a full stand-alone amount. Why not the others: B is a true statement, since group members complete Schedule O (Form 1120) [VERIFY: p542 (Tax Rates)]; C is a true statement, because the brother-sister test looks to 5 or fewer individuals, estates or trusts [VERIFY: usc26_1563 ((a)(2))]; D is a true statement, because the 80 percent test can be met by voting power or by value [VERIFY: usc26_1563 ((a)(1))].

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-controlled-closely-held -->

**Q15.** For the at-risk and passive activity rules, a C corporation is closely held if, at any time during the last half of its tax year,

A. more than 50 percent of its voting power is held by 10 or fewer shareholders of any kind
B. at least 80 percent of its stock is owned by one individual and that person's family members
C. more than 50 percent of the value of its stock is owned by 5 or fewer individuals
D. any single shareholder owns more than 50 percent of both its voting power and its value

### Answer key
**Q15: C** — Correct: the test is more than 50 percent of the value of the outstanding stock owned, directly or indirectly, by 5 or fewer individuals during the last half of the year [VERIFY: p542 (Closely held corporations)], reached through the personal holding company stock test [VERIFY: usc26_465 ((a)(1)(B))]. Why not the others: A swaps value for voting power and raises the number of owners to 10; B borrows the 80 percent control threshold from section 351; D requires a single majority owner, which the test does not.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-controlled-closely-held -->

**Q16.** Your client is a closely held C corporation that is not a personal service corporation. For 2026 it has $200,000 of net active income from its manufacturing business and a $50,000 passive loss from a rental building. How does the passive activity loss rule apply?

A. The loss is suspended in full until the corporation earns passive income
B. The loss is deductible only after the shareholders materially participate in the rental for 5 years
C. The loss passes through to the shareholders, who apply the limits on their own returns
D. The loss can offset the net active income, though not the corporation's portfolio income

### Answer key
**Q16: D** — Correct: a closely held C corporation that is not a personal service corporation may deduct a passive loss against its net active income [VERIFY: usc26_469 ((e)(2)(A))], which is figured without passive items and without portfolio income [VERIFY: usc26_469 ((e)(2)(B))]. Why not the others: A applies the general rule and skips the corporate exception; B invents a five-year participation requirement; C treats a C corporation as if it were a pass-through entity.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.10 | TEACH: ch04-controlled-closely-held -->

## Filing Form 1120: who, when and the penalties (1.8) {#ch04-filing-penalties}

**Who files.** Every domestic corporation that exists for any part of the year must file an income tax return, whether or not it has taxable income, unless it is exempt under section 501 [VERIFY: p542 (Who must file)]. A C corporation files Form 1120 [VERIFY: p542 (Which form to file)]. A dormant shell with no income still files.

**The tax.** A C corporation pays a flat 21 percent of its taxable income [VERIFY: usc26_11 ((b))]. There are no brackets to work through: taxable income of $410,000 produces 0.21 x 410,000 = 86,100 of tax. The rate is the same for a personal service corporation [VERIFY: p542 (Tax Rates)].

**When to file.** As a general rule, count four months from the close of the tax year; the return is due on the 15th day of that fourth month [VERIFY: i1120 (When To File)]. So a calendar-year corporation's 2026 Form 1120 must be in by April 15, 2027. For a fiscal year ending September 30, 2026, count four months forward (October, November, December, January): the return is due January 15, 2027. Two more cases use the same count:

- A **new corporation filing a short-period return** counts the four months from the close of the short period [VERIFY: i1120 (When To File)].
- A **corporation that dissolves** counts the four months from the date of dissolution [VERIFY: i1120 (When To File)]. A corporation that dissolves on May 10 counts June, July, August and September, so its final return is due September 15.

When the deadline lands on a weekend or a legal holiday, filing on the next business day is on time [VERIFY: i1120 (When To File)]. The instructions have long carried a special, earlier due date for a fiscal year ending June 30; check the 2026 Form 1120 instructions before you apply it to a 2026 fiscal year.

**Extensions.** Form 7004 gives an automatic extension of time to file when it is properly completed, filed by the regular due date, and the corporation pays any tax due [VERIFY: p542 (Extension of time to file)]. It extends only the time to file. It does not extend the time to pay: interest runs on any tax unpaid after the original due date, and penalties can apply [VERIFY: p542 (Extension of time to file)]. Check the current Form 7004 instructions for the length of the extension.

**Penalties for filing and paying late.**

- **Late filing.** The penalty is 5 percent of the tax still owed for every month (or fraction of one) the return is overdue, capped at 25 percent [VERIFY: p542 (Late filing of return)]. Any part of a month counts as a full month.
- **Late payment.** The penalty is one-half of 1 percent of the tax still owed for every month (or fraction of one) it stays unpaid, also capped at 25 percent [VERIFY: p542 (Late payment of tax)].
- **Overlap.** For any month both penalties apply, the late-filing penalty is reduced by the late-payment penalty [VERIFY: p542 (Late filing of return)].
- **Minimum penalty.** A calendar-year 2026 Form 1120 is a return due in 2027. If such a return arrives more than 60 days after its due date (extensions included), the late-filing penalty has a floor: the lesser of $535 and the full tax the return should show [VERIFY: rp_2025_32 (§4.52)].
- **Reasonable cause.** Neither penalty applies if the corporation shows the failure was due to reasonable cause [VERIFY: p542 (Late filing of return)].

Example: a calendar-year corporation owes $10,000 of tax for 2026, files no extension, and files and pays on June 1, 2027. April 15 to June 1 is one full month plus part of a second, so two months count. The late-filing penalty starts at 0.05 x 2 = 0.1 of the tax, and 0.1 x 10,000 = 1,000. The late-payment penalty is 0.005 x 2 = 0.01 of the tax, and 0.01 x 10,000 = 100. The late-filing penalty is reduced to 1,000 - 100 = 900. The return is less than 60 days late, so the minimum penalty does not apply.

## Estimated tax for corporations (1.8) {#ch04-estimated-tax}

A corporation pays its income tax as it earns the income. It must make estimated tax installments if it expects its tax for the year, after credits, to be $500 or more [VERIFY: i1120 (Estimated Tax Payments, $500)]; check the 2026 instructions for that threshold before relying on it.

**Due dates.** Payments fall in the 4th, 6th, 9th and 12th months of the corporation's own year, on the 15th day of each [VERIFY: i1120 (Estimated Tax Payments)]. A calendar-year corporation therefore pays in April, June, September and December of the same year, each time on the 15th. Note the last one: unlike an individual, a corporation makes its fourth payment inside the tax year, not in January. A corporation whose year starts April 1 pays on July 15, September 15, December 15 and March 15.

**How much.** Each required installment is generally the smaller of two amounts [VERIFY: p542 (How to figure each required installment)]:

- **Current-year method:** 25 percent of the tax the corporation will show for the current year.
- **Prior-year method:** 25 percent of the tax shown on the prior year's return. This method is available only if the prior-year return covered a full 12 months and showed a positive tax [VERIFY: p542 (How to figure each required installment)].

A **large corporation**, as the Code defines that term by the corporation's taxable income in the 3 preceding years, may use the prior-year method for its first installment only [VERIFY: p542 (Large corporations)]. A corporation with seasonal income may lower some installments with the annualized income or adjusted seasonal installment methods [VERIFY: p542 (Annualized income installment method)].

**Underpayment penalty.** The penalty is figured separately for each installment period, so a corporation can owe for an early quarter even if a later payment catches up [VERIFY: p542 (Underpayment penalty)]. Form 2220 is used to figure it [VERIFY: p542 (Form 2220)]. A corporation that overpaid its estimated tax can ask for a quick refund on Form 4466, filed after the year ends but before the return [VERIFY: p542 (Quick refund of overpayments)].

## The accumulated earnings tax and the minimum tax credit (1.8) {#ch04-aet-minimum-tax}

**Why the accumulated earnings tax exists.** Because dividends are taxed to the shareholders, the owners of a profitable corporation may prefer to leave the earnings inside it. The accumulated earnings tax discourages that. It is a penalty tax of 20 percent of accumulated taxable income [VERIFY: usc26_531], charged in addition to the regular 21 percent tax.

**Reasonable needs.** A corporation may keep earnings for real business needs: specific, definite and feasible expansion plans, or the amount needed to redeem a deceased shareholder's stock to pay estate taxes and expenses [VERIFY: p542 (Accumulated Earnings Tax)]. An unreasonable accumulation is enough to impose the tax unless the corporation shows it did not accumulate the earnings to help shareholders avoid income tax [VERIFY: p542 (Accumulated Earnings Tax)].

**Accumulated taxable income.** Start with taxable income, make the adjustments the Code lists, then subtract the dividends paid deduction and the accumulated earnings credit [VERIFY: usc26_535 ((a))]. The main adjustments:

- **Deduct** federal income taxes accrued for the year [VERIFY: usc26_535 ((b)(1))].
- **Deduct** charitable contributions without the corporate percentage limit [VERIFY: usc26_535 ((b)(2))].
- **Disallow** the special corporate deductions such as the dividends-received deduction [VERIFY: usc26_535 ((b)(3))].
- **Disallow** the net operating loss deduction [VERIFY: usc26_535 ((b)(4))].

**The accumulated earnings credit.** At a minimum, the credit equals $250,000 minus the corporation's accumulated earnings and profits at the close of the preceding year [VERIFY: usc26_535 ((c)(2)(A))]. For a corporation whose principal function is services in health, law, engineering, architecture, accounting, actuarial science, performing arts or consulting, the figure is $150,000 instead [VERIFY: usc26_535 ((c)(2)(B))]. So a law firm corporation with $90,000 of accumulated earnings and profits at the end of 2025 has a minimum credit for 2026 of 150,000 - 90,000 = 60,000.

**The minimum tax credit.** A corporation that paid minimum tax in an earlier year may be able to claim a credit for it against its regular tax. The credit is figured on Form 8827 and entered among the corporation's credits on Form 1120 [VERIFY: i1120 (Line 5d)]. Separately, the corporate alternative minimum tax, based on the adjusted financial statement income of very large "applicable corporations", is figured on Form 4626 [VERIFY: p542 (Corporate Alternative Minimum Tax)]. The exam expects you to know which form does which job; the thresholds for the corporate alternative minimum tax are beyond this chapter, so check the current Form 4626 instructions if a client might be near them.

### Practice set: filing, penalties and special taxes (Q17-Q30)

**Q17.** A calendar-year C corporation with no extension must file its 2026 Form 1120 by

A. March 15, 2027
B. April 15, 2027
C. September 15, 2027
D. October 15, 2027

### Answer key
**Q17: B** — Correct: a corporation generally files by the 15th day of the 4th month after its tax year ends, which for a calendar year is April 15 [VERIFY: i1120 (When To File)]. Why not the others: A uses the 15th day of the 3rd month, the pattern for partnership and S corporation returns; C is a date that only an extension could reach, and the corporation filed none; D is also an extended date, not the original due date.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-filing-penalties -->

**Q18.** A C corporation uses a fiscal year ending September 30. Without an extension, when is its return for the year ending September 30, 2026, due?

A. November 15, 2026
B. December 15, 2026
C. January 15, 2027
D. February 15, 2027

### Answer key
**Q18: C** — Correct: count four months after the September 30 year end (October, November, December, January), so the return is due on the 15th day of the 4th month, January 15 [VERIFY: i1120 (When To File)]. Why not the others: A counts only two months; B counts three months, the pass-through pattern; D counts five months.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-filing-penalties -->

**Q19.** A calendar-year C corporation dissolved on August 20, 2026. Without an extension, by what date must it file its final Form 1120?

A. November 15, 2026
B. December 15, 2026
C. March 15, 2027
D. April 15, 2027

### Answer key
**Q19: B** — Correct: a dissolved corporation counts four months from the date it dissolved and files on the 15th day of that month [VERIFY: i1120 (When To File)], and counting September, October, November and December gives December 15. Why not the others: A counts only three months after dissolution; C uses the 3rd month after the calendar year end; D uses the normal calendar-year due date, which does not apply once the corporation has dissolved.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-filing-penalties -->

**Q20.** All of the following are true of Form 7004 for a C corporation **EXCEPT**:

A. It must generally be filed by the regular due date of the corporation's return
B. The extension of time to file is automatic when the form is properly completed and filed
C. Interest runs from the original due date on any tax not paid by that date
D. It postpones the time to pay the tax until the extended filing date

### Answer key
**Q20: D** — Correct: Form 7004 extends only the time to file, not the time to pay the tax [VERIFY: p542 (Extension of time to file)]. Why not the others: A is a true statement about when the form is due [VERIFY: i1120 (Extension of Time To File)]; B is a true statement, since the extension is granted when the form is properly completed and filed and the tax is paid [VERIFY: p542 (Extension of time to file)]; C is a true statement, because interest is figured from the original due date [VERIFY: p542 (Extension of time to file)].

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-filing-penalties -->

**Q21.** A calendar-year C corporation owed $40,000 of tax for 2026 and requested no extension. It filed the return and paid the full $40,000 on July 25, 2027, with no reasonable cause. Ignoring interest, what is the late-filing penalty after the reduction for the late-payment penalty for the same months?

A. $5,400
B. $6,000
C. $7,200
D. $8,000

### Answer key
**Q21: C** — Correct: April 15 to July 25 is three full months plus part of a fourth, and a part of a month counts as a month [VERIFY: p542 (Late filing of return)]; the late-filing rate is 0.05 x 4 = 0.2, and 0.2 x 40,000 = 8,000; the late-payment rate is 0.005 x 4 = 0.02, and 0.02 x 40,000 = 800 [VERIFY: p542 (Late payment of tax)]; the late-filing penalty is reduced by the late-payment penalty, 8,000 - 800 = 7,200, which is above the minimum penalty for a return required to be filed in 2027 [VERIFY: rp_2025_32 (§4.52)]. Why not the others: A counts only three months (0.15 x 40,000 = 6,000, and 6,000 - 600 = 5,400); B counts three months and also skips the reduction; D counts four months correctly but skips the reduction for the late-payment penalty.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-filing-penalties -->

**Q22.** A calendar-year C corporation's 2026 return showed $2,000 of tax. The corporation had no extension and filed the return on June 24, 2027, 70 days after the due date, without reasonable cause. Before any reduction for a late-payment penalty, what is the late-filing penalty?

A. $200
B. $300
C. $535
D. $835

### Answer key
**Q22: C** — Correct: the regular penalty counts April 15 to June 24 as three months, two full months and part of a third, so 0.05 x 3 = 0.15 and 0.15 x 2,000 = 300 [VERIFY: p542 (Late filing of return)]; but this return was due in 2027 and arrived more than 60 days late, so its penalty cannot fall below the lesser of $535 and the full tax the return should show [VERIFY: rp_2025_32 (§4.52)], and 535 is smaller than 2,000; the floor exceeds the regular amount by 535 - 300 = 235, so the penalty is 300 + 235 = 535. Why not the others: A counts only the two full months (0.1 x 2,000 = 200) and ignores the minimum; B stops at the regular computation and ignores the minimum; D adds the minimum to the regular amount (300 + 535 = 835) when the minimum is a floor, not an extra charge.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-filing-penalties -->

**Q23.** A C corporation's tax year runs from April 1, 2026, through March 31, 2027. When is its first required installment of estimated tax for that year due?

A. June 15, 2026
B. July 15, 2026
C. August 15, 2026
D. September 15, 2026

### Answer key
**Q23: B** — Correct: payments fall in the 4th, 6th, 9th and 12th months of the corporation's own year [VERIFY: i1120 (Estimated Tax Payments)], and the 4th month of a year that starts in April is July. Why not the others: A uses the 3rd month; C uses the 5th month, which is not an installment month; D is the second installment, due in the 6th month.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-estimated-tax -->

**Q24.** For a calendar-year C corporation, the four 2026 estimated tax installments are due on the 15th day of

A. March, June, September and December 2026
B. April, June and September 2026 and January 2027
C. April, June, September and December 2026
D. April, July and October 2026 and January 2027

### Answer key
**Q24: C** — Correct: the installments fall in the 4th, 6th, 9th and 12th months of the tax year [VERIFY: i1120 (Estimated Tax Payments)], which for a calendar year are April, June, September and December. Why not the others: A starts one month early, in the 3rd month; B ends with the January date that individuals use for their final payment; D spaces the payments evenly every three months, which is not the corporate schedule.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-estimated-tax -->

**Q25.** Your client, a calendar-year C corporation that is not a large corporation, filed a full 12-month 2025 return showing $84,000 of tax. It expects 2026 tax of $120,000. What is the smallest required installment it can pay on each 2026 due date and avoid an underpayment penalty?

A. $21,000
B. $25,500
C. $30,000
D. $42,000

### Answer key
**Q25: A** — Correct: each installment may be 25 percent of the prior year's tax when that return covered 12 months and showed a positive tax [VERIFY: p542 (How to figure each required installment)], so 0.25 x 84,000 = 21,000. Why not the others: B averages the two years (84,000 + 120,000 = 204,000, then 204,000 / 2 = 102,000, then 0.25 x 102,000 = 25,500), which no method allows; C uses 25 percent of the current year's tax (0.25 x 120,000 = 30,000), which is allowed but larger; D splits the prior-year tax into two payments (84,000 / 2 = 42,000) instead of four.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-estimated-tax -->

**Q26.** A corporation that meets the Code's definition of a large corporation may base on its prior-year tax

A. each of its four installments, as long as the prior-year return showed some tax
B. its first installment, and must use the current year's tax for the others
C. its third and fourth installments, once it can estimate the year's income reliably
D. none of its installments, so it must figure every one from the current year's tax

### Answer key
**Q26: B** — Correct: a large corporation can use the prior-year method to figure its first installment and no others [VERIFY: p542 (Large corporations)]. Why not the others: A ignores the large-corporation restriction; C reverses which installment the prior-year method can cover; D overstates the restriction, since the first installment may still use the prior year.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-estimated-tax -->

**Q27.** Your client is a C corporation whose principal function is consulting. Its accumulated earnings and profits at the end of 2025 were $110,000. What is its minimum accumulated earnings credit for 2026?

A. $40,000
B. $140,000
C. $150,000
D. $250,000

### Answer key
**Q27: A** — Correct: a corporation whose principal function is consulting uses $150,000 in place of $250,000 [VERIFY: usc26_535 ((c)(2)(B))], so the minimum credit is 150,000 - 110,000 = 40,000. Why not the others: B uses the general figure that consulting firms do not get (250,000 - 110,000 = 140,000); C ignores the accumulated earnings and profits already on hand; D uses the general figure and ignores the accumulated earnings and profits.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-aet-minimum-tax -->

**Q28.** For 2026 a C corporation subject to the accumulated earnings tax has taxable income, after the required adjustments, of $500,000. Its dividends paid deduction is $100,000 and its accumulated earnings credit is $100,000. What is its accumulated earnings tax?

A. $60,000
B. $63,000
C. $80,000
D. $100,000

### Answer key
**Q28: A** — Correct: accumulated taxable income is adjusted taxable income minus the dividends paid deduction and the accumulated earnings credit [VERIFY: usc26_535 ((a))], so 500,000 - 100,000 = 400,000 and 400,000 - 100,000 = 300,000; the tax is 20 percent [VERIFY: usc26_531], and 0.2 x 300,000 = 60,000. Why not the others: B applies the 21 percent regular rate (0.21 x 300,000 = 63,000); C subtracts only one of the two items (0.2 x 400,000 = 80,000); D subtracts neither item (0.2 x 500,000 = 100,000).

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-aet-minimum-tax -->

**Q29.** In figuring accumulated taxable income, all of the following adjustments to taxable income are made **EXCEPT**:

A. Federal income taxes accrued for the year are deducted
B. Charitable contributions are deducted without the corporate percentage limit
C. The dividends-received deduction is disallowed
D. The net operating loss deduction carried in from earlier years is allowed

### Answer key
**Q29: D** — Correct: the net operating loss deduction is not allowed in figuring accumulated taxable income [VERIFY: usc26_535 ((b)(4))]. Why not the others: A is a required adjustment [VERIFY: usc26_535 ((b)(1))]; B is a required adjustment [VERIFY: usc26_535 ((b)(2))]; C is a required adjustment, since the special corporate deductions are disallowed [VERIFY: usc26_535 ((b)(3))].

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-aet-minimum-tax -->

**Q30.** A C corporation that claims a credit for minimum tax it paid in an earlier year figures the credit on

A. Form 8827
B. Form 2220, along with any estimated tax penalty
C. Form 4466, as part of a quick refund request
D. Form 4626, the form that computes the current minimum tax

### Answer key
**Q30: A** — Correct: the credit for prior-year minimum tax comes from Form 8827 and is entered with the corporation's other credits [VERIFY: i1120 (Line 5d)]. Why not the others: B is the form for the underpayment of estimated tax [VERIFY: p542 (Form 2220)]; C requests a quick refund of overpaid estimated tax [VERIFY: p542 (Quick refund of overpayments)]; D determines whether the corporation owes the corporate alternative minimum tax for the current year and computes it [VERIFY: p542 (Corporate Alternative Minimum Tax)].

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.8 | TEACH: ch04-aet-minimum-tax -->

## Earnings and profits and the dividend ordering rules (1.9) {#ch04-earnings-profits}

**What earnings and profits measure.** Earnings and profits (E&P) is the Code's measure of a corporation's capacity to pay dividends. It starts from taxable income but moves closer to economic income. A few adjustments show the idea:

- **Depreciation** for E&P on tangible property is generally figured under the alternative depreciation system, a straight-line method, not the faster tax methods [VERIFY: usc26_312 ((k)(3)(A))].
- **Installment sales** are reported in full for E&P, as if the installment method were not used [VERIFY: usc26_312 ((n)(5))].
- **Distributions** reduce E&P by the money paid, the principal amount of the corporation's own obligations distributed, and the adjusted basis of other property distributed [VERIFY: usc26_312 ((a))].

**Current and accumulated E&P.** Current E&P is the E&P of this year, computed at year end without any reduction for distributions made during the year. Accumulated E&P is what is left over from earlier years. A distribution is a **dividend** to the extent it comes out of either one [VERIFY: usc26_316 ((a))]. Every distribution is treated as coming out of E&P to the extent there is any, and from the most recently accumulated E&P first [VERIFY: usc26_316 ((a))].

**The three tiers of a distribution.** Under section 301, a cash distribution to a shareholder falls into up to three layers [VERIFY: usc26_301 ((c))]:

1. **Dividend**, to the extent of E&P, included in gross income.
2. **Return of basis**, which reduces the shareholder's stock basis to zero tax-free.
3. **Gain** from the sale or exchange of property, for anything left after basis reaches zero [VERIFY: usc26_301 ((c)(3)(A))].

The corporation does not deduct the dividends it pays [VERIFY: p542 (Current year earnings and profits)].

**Allocating E&P among several distributions.** When distributions during the year exceed current E&P, the steps are [VERIFY: p542 (Used with current year earnings and profits)]:

1. Spread current E&P across all the year's distributions pro rata: divide current E&P by total distributions and apply that ratio to each one.
2. Apply accumulated E&P to the rest of each distribution in date order, first distribution first, until it is used up.
3. Anything left reduces stock basis, then becomes gain.

Example: a corporation starts the year with accumulated E&P of $6,000, has current E&P of $18,000, and pays its sole shareholder $15,000 on April 1 and $15,000 on October 1. Total distributions are 15,000 + 15,000 = 30,000. The ratio is 18,000 / 30,000 = 0.6, so 0.6 x 15,000 = 9,000 of each distribution comes from current E&P. The April distribution then takes 15,000 - 9,000 = 6,000 of accumulated E&P, which uses it all up. The October distribution is a dividend of $9,000; its other $6,000 reduces basis.

**A current deficit.** When current E&P is negative, there is no current E&P to share. Prorate the deficit to the date of each distribution and subtract the share that has arisen by that date from accumulated E&P [VERIFY: p542 (Used without current year earnings and profits)]. **Current E&P with an accumulated deficit** works the other way round: a distribution out of the current year's E&P is a dividend no matter how large the deficit from earlier years [VERIFY: usc26_316 ((a)(2))]. The two pools are not netted.

## Property distributions and constructive dividends (1.9) {#ch04-property-constructive}

**The shareholder's side.** When a corporation distributes property other than cash, the amount of the distribution is the money plus the fair market value of the property [VERIFY: usc26_301 ((b)(1))], reduced (but not below zero) by any corporate liability the shareholder assumes and any liability the property is subject to [VERIFY: usc26_301 ((b)(2))]. The shareholder's basis in the property is its fair market value [VERIFY: usc26_301 ((d))].

**The corporation's side.** A corporation recognizes gain when it distributes property whose fair market value exceeds its adjusted basis, just as if it had sold the property [VERIFY: p542 (Gain from property distributions)]. Depreciable property can produce ordinary income from recapture [VERIFY: p542 (Gain from property distributions)]. A distribution of property that has fallen in value does not give the corporation a loss outside a liquidation; only gain is triggered [VERIFY: p542 (Money or Property Distributions)].

**The E&P side.** An appreciated-property distribution moves E&P twice. E&P first rises by the excess of fair market value over adjusted basis, and then falls by the property's fair market value instead of its basis [VERIFY: usc26_312 ((b))]. Liabilities attached to the property are taken into account as well [VERIFY: usc26_312 ((c))]. Example: land worth $70,000 with a basis of $25,000 raises E&P by 70,000 - 25,000 = 45,000 and then lowers it by $70,000, a net reduction of 70,000 - 45,000 = 25,000, before the tax on the gain.

**Constructive dividends.** A corporation does not have to call a payment a dividend for it to be one. Payments that shift value to a shareholder can be treated as distributions [VERIFY: p542 (Constructive Distributions)]:

- the corporation cancels a shareholder's debt to it without repayment;
- the corporation sells property to a shareholder for less than its fair market value;
- the corporation pays a shareholder rent that is unreasonably high, to the extent of the excess;
- the corporation pays a shareholder-employee a salary that is unreasonably high for the services performed, to the extent of the excess [VERIFY: p542 (Unreasonable salaries)];
- the corporation lends to a shareholder at no interest or below the applicable federal rate, as to the interest not charged.

The excess salary or rent loses its deduction at the corporate level and becomes a dividend to the shareholder, which is why the exam likes it: it creates two-level tax where the owners hoped for one.

## Special deductions: dividends received and charitable gifts (1.9) {#ch04-special-deductions}

**The dividends-received deduction.** Without relief, a dividend paid from one corporation to another would be taxed three times before reaching an individual. The dividends-received deduction (DRD) softens that. The percentage depends on how much of the paying domestic corporation the recipient owns:

| Recipient's ownership of the payer | Deduction |
|---|---|
| Less than 20 percent | 50 percent [VERIFY: usc26_243 ((a)(1))] |
| 20 percent or more, by vote and value | 65 percent [VERIFY: usc26_243 ((c)(1))] |
| Qualifying dividend from a member of the same affiliated group | 100 percent [VERIFY: usc26_243 ((a)(3))] |

The 20-percent test is measured by both vote and value [VERIFY: usc26_243 ((c)(2))].

**The taxable income limit.** The 50 or 65 percent deduction is generally capped at 50 or 65 percent of taxable income, figured without the DRD itself, the net operating loss deduction and capital loss carrybacks [VERIFY: p542 (Limit on deduction for dividends)]. The cap does not apply if taking the full deduction would create or increase a net operating loss [VERIFY: p542 (Effect of net operating loss)]. Work every DRD problem in this order:

1. Compute the full deduction: the percentage times the dividends.
2. Subtract it from taxable income before the DRD. If the result is a loss, the full deduction stands.
3. If the result is not a loss, the deduction is the smaller of the full deduction and the percentage times taxable income before the DRD.

Example: a corporation owns 5 percent of another company, receives $100,000 of dividends, and has a $20,000 operating loss, so its taxable income before the DRD is $80,000. The full deduction is 0.5 x 100,000 = 50,000. Then 80,000 - 50,000 = 30,000, which is not a loss, so the cap applies: 0.5 x 80,000 = 40,000, and the DRD is $40,000. The holding-period and extraordinary-dividend rules can also cut the deduction; check them when stock was held briefly.

**The charitable contribution deduction.** The 2025 reconciliation act, Public Law 119-21, which is commonly known as the One, Big, Beautiful Bill Act, put a new floor under corporate giving. It applies to tax years that begin after December 31, 2025 [VERIFY: pl119_21 (§70426)]. For 2026, a corporation's charitable contributions are allowed only to the extent they exceed 1 percent of its taxable income and do not exceed 10 percent of its taxable income [VERIFY: usc26_170 ((b)(2)(A))].

**Taxable income for the limit.** For these percentages, taxable income is computed without the charitable deduction itself, without the special corporate deductions such as the DRD (other than the deduction for organizational expenditures), and without any net operating loss or capital loss carried back to the year [VERIFY: usc26_170 ((b)(2)(D))].

Example: a corporation has taxable income for the limit of $400,000 and gives $15,000 in cash. The floor is 0.01 x 400,000 = 4,000 and the cap is 0.1 x 400,000 = 40,000. The gift is under the cap, so the deduction is 15,000 - 4,000 = 11,000.

**Carryforwards.** Contributions above the 10 percent cap carry forward to the next 5 years [VERIFY: usc26_170 ((d)(2)(B))]. In a carryforward year, that year's own contributions are applied first, then the carryovers [VERIFY: usc26_170 ((d)(2)(A))], oldest first [VERIFY: usc26_170 ((d)(2)(B))]. What the 1 percent floor disallows carries over only from a year in which total gifts also went past the 10 percent cap [VERIFY: usc26_170 ((d)(2)(C))]. In a year when total gifts stay under the cap, the part lost to the floor is simply gone.

**Timing for accrual-basis corporations.** An accrual-basis corporation can elect to deduct a contribution in the year its board of directors votes for it, if it pays the contribution by the 15th day of the 4th month after the year ends [VERIFY: usc26_170 ((a)(2))]. The election is made on that year's return.

### Practice set: E&P, distributions and special deductions (Q31-Q46)

**Q31.** In computing a C corporation's earnings and profits, depreciation on tangible property placed in service in 2026 is generally figured

A. exactly as on the tax return, including any bonus depreciation the corporation claimed
B. by the method used in the company's audited financial statements for the year
C. under the alternative depreciation system, which uses the straight-line method
D. by writing off the full cost in the year the property is placed in service

### Answer key
**Q31: C** — Correct: for tangible property under section 168, the E&P adjustment for depreciation is determined under the alternative depreciation system [VERIFY: usc26_312 ((k)(3)(A))], a straight-line method [VERIFY: usc26_312 ((k)(1))]. Why not the others: A carries the faster tax depreciation into E&P; B substitutes book depreciation, which E&P does not use; D expenses the cost, the opposite of the slower E&P method.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-earnings-profits -->

**Q32.** A C corporation has current earnings and profits of $30,000 and no accumulated earnings and profits. It distributes $50,000 in cash to its sole shareholder, whose stock basis is $12,000. How much capital gain does the shareholder report?

A. $8,000
B. $12,000
C. $20,000
D. $38,000

### Answer key
**Q32: A** — Correct: 30,000 is a dividend [VERIFY: usc26_316 ((a))]; the nondividend part is 50,000 - 30,000 = 20,000, which first reduces the 12,000 basis to zero, and the excess 20,000 - 12,000 = 8,000 is gain [VERIFY: usc26_301 ((c)(3)(A))]. Why not the others: B reports the tax-free return of basis as if it were gain; C treats the whole nondividend part as gain without first recovering basis; D subtracts only basis from the whole distribution (50,000 - 12,000 = 38,000) and ignores the dividend layer.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-earnings-profits -->

**Q33.** A calendar-year C corporation began 2026 with accumulated earnings and profits of $10,000 and had current earnings and profits of $24,000. It distributed $20,000 to its sole shareholder on June 30 and another $20,000 on December 31. How much of the December 31 distribution is a dividend?

A. $12,000
B. $14,000
C. $17,000
D. $20,000

### Answer key
**Q33: B** — Correct: current E&P is shared pro rata, so 20,000 + 20,000 = 40,000, 24,000 / 40,000 = 0.6, and 0.6 x 20,000 = 12,000 of each distribution comes from current E&P [VERIFY: p542 (Used with current year earnings and profits)]; accumulated E&P goes in date order, so June takes 20,000 - 12,000 = 8,000, leaving 10,000 - 8,000 = 2,000 for December, and 12,000 + 2,000 = 14,000 [VERIFY: usc26_316 ((a))]. Why not the others: A counts only the current E&P share; C splits the year's total dividends evenly (24,000 + 10,000 = 34,000, then 34,000 / 2 = 17,000) instead of applying accumulated E&P in date order; D treats the whole December distribution as a dividend.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-earnings-profits -->

**Q34.** A calendar-year C corporation had accumulated earnings and profits of $50,000 on January 1, 2026. For 2026 it has a current deficit of $20,000 that arose evenly through the year, so exactly half had arisen by June 30. On June 30 it distributed $45,000 to its sole shareholder. How much of the distribution is a dividend?

A. $25,000
B. $30,000
C. $40,000
D. $45,000

### Answer key
**Q34: C** — Correct: with no current E&P, the deficit is prorated to the distribution date, 20,000 / 2 = 10,000, and the accumulated E&P available on June 30 is 50,000 - 10,000 = 40,000 [VERIFY: p542 (Used without current year earnings and profits)]. Why not the others: A subtracts the full-year deficit from the distribution itself (45,000 - 20,000 = 25,000); B charges the whole year's deficit against accumulated E&P by June 30 (50,000 - 20,000 = 30,000); D ignores the current deficit.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-earnings-profits -->

**Q35.** A C corporation has an accumulated deficit in earnings and profits of $60,000 from earlier years but current earnings and profits of $15,000 for 2026. It distributes $25,000 to its shareholders during 2026. How much of the distribution is a dividend?

A. No part of it, because the accumulated deficit more than offsets the current earnings
B. $10,000, the part of the distribution that is larger than the current earnings
C. $15,000, the amount of the current year's earnings and profits
D. $25,000, because a corporation's distributions are presumed to be dividends

### Answer key
**Q35: C** — Correct: a dividend includes any distribution out of the current year's E&P, whatever the accumulated balance [VERIFY: usc26_316 ((a)(2))], so the dividend equals current E&P and the rest is a return of basis. Why not the others: A nets the accumulated deficit against current earnings, which section 316 does not do; B labels the part beyond current earnings as the dividend, reversing the two layers; D ignores the E&P limit on dividend treatment.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-earnings-profits -->

**Q36.** A C corporation with ample earnings and profits distributes land to an individual shareholder. The land has a fair market value of $90,000 and an adjusted basis of $35,000, and the shareholder takes it subject to a $20,000 mortgage. What is the amount of the distribution to the shareholder?

A. $55,000
B. $70,000
C. $90,000
D. $110,000

### Answer key
**Q36: B** — Correct: the amount is the fair market value reduced by the liability the property is subject to [VERIFY: usc26_301 ((b)(2))], so 90,000 - 20,000 = 70,000. Why not the others: A uses the corporation's gain (90,000 - 35,000 = 55,000) instead of the shareholder's amount; C ignores the mortgage; D adds the mortgage instead of subtracting it (90,000 + 20,000 = 110,000).

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-property-constructive -->

**Q37.** A C corporation with current earnings and profits of $200,000 distributes land with a fair market value of $80,000 and an adjusted basis of $30,000 to a shareholder. The land carries no debt. Ignoring the income tax on the gain, by how much does the distribution reduce the corporation's earnings and profits overall?

A. $30,000
B. $50,000
C. $80,000
D. $130,000

### Answer key
**Q37: A** — Correct: E&P rises by the 80,000 - 30,000 = 50,000 excess of value over basis and then falls by the 80,000 fair market value [VERIFY: usc26_312 ((b))], a net reduction of 80,000 - 50,000 = 30,000. Why not the others: B uses only the gain; C counts the fair market value reduction but not the gain that offsets it; D adds the gain to the reduction (80,000 + 50,000 = 130,000) instead of netting it.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-property-constructive -->

**Q38.** When a C corporation distributes appreciated property, not in a liquidation, to an individual shareholder, all of the following are true **EXCEPT**:

A. The corporation recognizes gain as if it had sold the property at its fair market value
B. The corporation reduces its E&P by the property's adjusted basis and not its fair market value
C. The shareholder's basis in the property is its fair market value on the distribution date
D. The amount of the distribution is reduced by a liability that the shareholder assumes

### Answer key
**Q38: B** — Correct: for appreciated property, the E&P reduction uses fair market value in place of adjusted basis, after E&P is first increased by the built-in gain [VERIFY: usc26_312 ((b)(2))]. Why not the others: A is a true statement [VERIFY: p542 (Gain from property distributions)]; C is a true statement [VERIFY: usc26_301 ((d))]; D is a true statement [VERIFY: usc26_301 ((b)(2))].

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-property-constructive -->

**Q39.** Each of the following can be treated as a constructive distribution to a shareholder **EXCEPT**:

A. The corporation cancels a shareholder's debt to it without any repayment
B. The corporation pays a shareholder rent well above what a stranger would charge
C. The corporation sells a shareholder property for less than its fair market value
D. The corporation pays a shareholder-employee a reasonable salary for work performed

### Answer key
**Q39: D** — Correct: only the unreasonably high part of a shareholder-employee's salary can be recast as a distribution, so a reasonable salary for services actually performed stays deductible compensation [VERIFY: p542 (Unreasonable salaries)]. Why not the others: A is a listed constructive distribution [VERIFY: p542 (Corporation cancels shareholder's debt)]; B is a listed constructive distribution as to the excessive part [VERIFY: p542 (Unreasonable rents)]; C is a listed constructive distribution as to the bargain element [VERIFY: p542 (Transfers of property to shareholders for less than FMV)].

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-property-constructive -->

**Q40.** Your client, a C corporation, owns 30 percent of the stock, by vote and value, of a domestic corporation and receives a $100,000 dividend from it in 2026. Its taxable income is large enough that no limit applies. What is its dividends-received deduction?

A. $35,000
B. $50,000
C. $65,000
D. $100,000

### Answer key
**Q40: C** — Correct: a dividend from a 20-percent owned corporation qualifies for 65 percent [VERIFY: usc26_243 ((c)(1))], so 0.65 x 100,000 = 65,000. Why not the others: A is the taxable part left after the deduction (100,000 - 65,000 = 35,000); B uses the 50 percent rate for an owner of less than 20 percent [VERIFY: usc26_243 ((a)(1))]; D uses the 100 percent rate that only qualifying dividends from affiliated group members receive.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-special-deductions -->

**Q41.** A C corporation owns 10 percent of a domestic corporation and receives $200,000 of dividends from it in 2026. It also has a $30,000 loss from its own operations, so its taxable income before the dividends-received deduction is $170,000. What is its dividends-received deduction?

A. $85,000
B. $100,000
C. $110,500
D. $130,000

### Answer key
**Q41: A** — Correct: the full deduction is 50 percent [VERIFY: usc26_243 ((a)(1))], so 0.5 x 200,000 = 100,000; subtracting it leaves 170,000 - 100,000 = 70,000, not a loss, so the taxable income cap applies, and 0.5 x 170,000 = 85,000 [VERIFY: p542 (Limit on deduction for dividends)]. Why not the others: B takes the full deduction and skips the cap; C applies 65 percent to taxable income (0.65 x 170,000 = 110,500), a rate for 20-percent owners; D applies 65 percent to the dividends (0.65 x 200,000 = 130,000).

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-special-deductions -->

**Q42.** A C corporation owns 10 percent of a domestic corporation and receives $200,000 of dividends from it in 2026. Its own operations lose $120,000, so its taxable income before the dividends-received deduction is $80,000. What is its dividends-received deduction?

A. $40,000
B. $52,000
C. $80,000
D. $100,000

### Answer key
**Q42: D** — Correct: the full deduction is 0.5 x 200,000 = 100,000 [VERIFY: usc26_243 ((a)(1))], and because it exceeds taxable income before the deduction (100,000 - 80,000 = 20,000 of loss), the full deduction creates a net operating loss, so the taxable income cap does not apply [VERIFY: p542 (Effect of net operating loss)]. Why not the others: A applies the cap (0.5 x 80,000 = 40,000) that the net operating loss exception removes; B applies 65 percent to taxable income (0.65 x 80,000 = 52,000); C stops the deduction at taxable income, a limit the Code does not impose.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-special-deductions -->

**Q43.** A dividend that a C corporation receives from another member of its affiliated group, paid out of earnings and profits from years when both were members, qualifies for a dividends-received deduction of

A. 50 percent
B. 65 percent
C. 80 percent
D. 100 percent

### Answer key
**Q43: D** — Correct: qualifying dividends from a member of the same affiliated group are deductible in full [VERIFY: usc26_243 ((a)(3))]. Why not the others: A is the rate for an owner of less than 20 percent; B is the rate for a 20-percent owned corporation; C is not a rate the Code provides for dividends from a domestic corporation.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-special-deductions -->

**Q44.** For 2026 your client, a C corporation, has taxable income of $600,000 figured without its charitable contribution deduction and without its dividends-received deduction. That amount includes $100,000 of dividends that qualify for a $50,000 dividends-received deduction. It gave $30,000 in cash to qualified charities. What is its charitable contribution deduction?

A. $24,000
B. $24,500
C. $30,000
D. $54,000

### Answer key
**Q44: A** — Correct: for the limit, taxable income is figured without the charitable deduction and without the dividends-received deduction [VERIFY: usc26_170 ((b)(2)(D))]; the floor is 0.01 x 600,000 = 6,000 and the cap is 0.1 x 600,000 = 60,000 [VERIFY: usc26_170 ((b)(2)(A))]; the gift is under the cap, so the deduction is 30,000 - 6,000 = 24,000. Why not the others: B computes the floor after the dividends-received deduction (600,000 - 50,000 = 550,000, then 0.01 x 550,000 = 5,500, then 30,000 - 5,500 = 24,500); C ignores the 1 percent floor that applies for tax years beginning after 2025 [VERIFY: pl119_21 (§70426)]; D deducts the cap less the floor (60,000 - 6,000 = 54,000), which is more than was given.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-special-deductions -->

**Q45.** All of the following statements about a C corporation's 2026 charitable contributions are true **EXCEPT**:

A. Contributions above the 10 percent cap can be carried forward to each of the next 5 tax years
B. In a later year, that year's own contributions are applied before any amounts carried in
C. Amounts lost to the 1 percent floor carry forward even when gifts stay under the cap
D. Carryovers from several years are used up on a first-in, first-out basis

### Answer key
**Q45: C** — Correct: what the 1 percent floor disallows carries over only from a year in which total gifts also went past the 10 percent cap [VERIFY: usc26_170 ((d)(2)(C))]. Why not the others: A is a true statement [VERIFY: usc26_170 ((d)(2)(B))]; B is a true statement [VERIFY: usc26_170 ((d)(2)(A))]; D is a true statement, since carryovers are treated as allowed first in, first out [VERIFY: usc26_170 ((d)(2)(B))].

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-special-deductions -->

**Q46.** An accrual-basis, calendar-year C corporation's board of directors voted in December 2026 to give $25,000 to a qualified charity. To elect to deduct it on the 2026 return, the corporation must pay it no later than

A. December 31, 2026
B. April 15, 2027
C. September 15, 2027
D. October 15, 2027

### Answer key
**Q46: B** — Correct: an accrual-basis corporation may treat a gift its board voted for as paid in the year of the vote if it pays by the 15th day of the 4th month after the year ends [VERIFY: usc26_170 ((a)(2))]. Why not the others: A applies the cash-method rule that the gift must be paid within the year; C allows extra months that the Code does not give; D ties the deadline to an extended return due date, which the rule does not use.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-special-deductions -->

## Liquidations and redemptions (1.9) {#ch04-liquidations-redemptions}

**Complete liquidation, shareholder side.** When a corporation liquidates, a shareholder treats what it receives as full payment in exchange for the stock [VERIFY: usc26_331 ((a))]. Section 301 does not apply [VERIFY: usc26_331 ((b))]. So the shareholder has gain or loss equal to the cash plus the fair market value of property received, minus the stock basis, usually capital gain or loss. Example: a shareholder with a stock basis of $45,000 receives $20,000 in cash and equipment worth $75,000. The amount realized is 20,000 + 75,000 = 95,000, and the gain is 95,000 - 45,000 = 50,000.

**Complete liquidation, corporate side.** The liquidating corporation recognizes gain or loss on property it distributes as if it had sold the property to the shareholder at fair market value [VERIFY: usc26_336 ((a))]. If the property is subject to a liability, or the shareholder assumes one, the fair market value is treated as not less than the liability [VERIFY: usc26_336 ((b))]. Losses are restricted on some distributions to related persons and on property contributed shortly before liquidation [VERIFY: usc26_336 ((d)(1))]. A liquidation therefore produces the full two-level tax: once at the corporation, once at the shareholder.

**Redemptions.** A redemption is a corporation buying back its own stock from a shareholder. The question is whether the shareholder has really sold something (exchange treatment: recover basis, capital gain) or just taken cash while keeping the same stake (section 301 distribution: a dividend to the extent of E&P). A redemption is treated as an exchange if it meets one of these tests [VERIFY: usc26_302 ((a))]:

- **Not essentially equivalent to a dividend**, a facts-and-circumstances test [VERIFY: usc26_302 ((b)(1))].
- **Substantially disproportionate.** Right after the redemption the shareholder must own less than 50 percent of the total voting power [VERIFY: usc26_302 ((b)(2)(B))], and the shareholder's share of the voting stock afterward must be less than 80 percent of the share before; the same 80 percent test applies to common stock [VERIFY: usc26_302 ((b)(2)(C))].
- **Complete termination** of the shareholder's interest [VERIFY: usc26_302 ((b)(3))].
- **Partial liquidation**, for a shareholder that is not a corporation [VERIFY: usc26_302 ((b)(4))].

Stock owned by family members and related entities is counted as owned by the shareholder under the constructive ownership rules [VERIFY: usc26_302 ((c)(1))]. For a complete termination, the family attribution rules can be waived if three conditions are met: right after the distribution the shareholder has no interest in the corporation other than as a creditor (not even as officer, director or employee); the shareholder acquires no such interest, other than by bequest or inheritance, within 10 years; and the shareholder files an agreement to notify the IRS of any such acquisition [VERIFY: usc26_302 ((c)(2)(A))].

Example: a corporation has 500 shares of voting common stock, its only class, and an unrelated shareholder owns 150. Before a redemption she owns 150 / 500 x 100 = 30 percent. If the corporation redeems 100 of her shares, she owns 50 of 400 remaining shares: 50 / 400 x 100 = 12.5 percent. That is under 50 percent, and 80 percent of her earlier share is 0.8 x 30 = 24 percent, so 12.5 percent passes. She has an exchange. A redemption that fails every test is a section 301 distribution, a dividend to the extent of E&P.

### Practice set: liquidations and redemptions (Q47-Q50)

**Q47.** In a complete liquidation, a shareholder whose stock basis is $60,000 receives $30,000 in cash and land worth $100,000. How much gain does the shareholder recognize?

A. $40,000
B. $70,000
C. $100,000
D. $130,000

### Answer key
**Q47: B** — Correct: liquidating distributions are treated as full payment in exchange for the stock [VERIFY: usc26_331 ((a))], so the amount realized is 30,000 + 100,000 = 130,000 and the gain is 130,000 - 60,000 = 70,000. Why not the others: A measures gain on the land alone (100,000 - 60,000 = 40,000) and leaves out the cash; C treats the land's value as the gain; D treats everything received as gain without subtracting the stock basis.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-liquidations-redemptions -->

**Q48.** In a complete liquidation, a C corporation distributes land with an adjusted basis of $40,000 and a fair market value of $100,000 to its shareholder. The land is subject to a $120,000 mortgage that the shareholder takes over. How much gain does the corporation recognize?

A. $20,000
B. $60,000
C. $80,000
D. $120,000

### Answer key
**Q48: C** — Correct: the corporation recognizes gain as if it sold the land at fair market value [VERIFY: usc26_336 ((a))], and that value is treated as not less than the 120,000 liability [VERIFY: usc26_336 ((b))], so 120,000 - 40,000 = 80,000. Why not the others: A uses only the excess of the mortgage over the land's value (120,000 - 100,000 = 20,000); B uses the actual value (100,000 - 40,000 = 60,000) and skips the liability floor; D treats the whole mortgage as gain without subtracting the adjusted basis.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-liquidations-redemptions -->

**Q49.** A C corporation has 1,000 shares of voting common stock outstanding, its only class. Your client, who is unrelated to the other shareholders, owns 400 shares. The corporation redeems 200 of her shares. How is the redemption treated?

A. As an exchange because the redemption is substantially disproportionate
B. As a dividend distribution because she still owns some of the corporation's stock
C. As an exchange but solely because it completely terminates her interest
D. As a dividend distribution because she owned more than 20 percent before the redemption

### Answer key
**Q49: A** — Correct: before the redemption she owns 400 / 1,000 x 100 = 40 percent, and afterward 200 / 800 x 100 = 25 percent, which is below 50 percent [VERIFY: usc26_302 ((b)(2)(B))]; 80 percent of her earlier share is 0.8 x 40 = 32, and 25 is less than 32, so the redemption is substantially disproportionate [VERIFY: usc26_302 ((b)(2)(C))]. Why not the others: B assumes that any continuing ownership makes a redemption a dividend, ignoring the substantially disproportionate test; C relies on a complete termination, but she still owns 200 shares; D invents a 20 percent ownership bar that section 302 does not contain.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-liquidations-redemptions -->

**Q50.** For a complete redemption of a shareholder's stock to qualify as a termination of interest with the family attribution rules waived, all of the following are required **EXCEPT**:

A. Right after the distribution, the shareholder keeps no interest in the corporation other than as a creditor
B. The shareholder acquires no such interest, other than by bequest or inheritance, within 10 years
C. The shareholder files an agreement to notify the IRS of any such acquisition
D. The corporation has no accumulated earnings and profits on the redemption date

### Answer key
**Q50: D** — Correct: the waiver conditions concern the shareholder's continuing ties to the corporation, not its earnings and profits [VERIFY: usc26_302 ((c)(2)(A))], so no E&P condition applies. Why not the others: A is a required condition, which bars even an interest as officer, director or employee; B is a required condition, with a 10-year look-forward; C is a required condition, the filed notification agreement.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.9 | TEACH: ch04-liquidations-redemptions -->
