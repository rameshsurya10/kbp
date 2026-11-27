# Chapter 3: Partnerships

<!-- drafting-notes: Domain d1, 50 items. Outline 1.4 flow-through, allocations, family partnerships, self-employment income and distributions (14: Q1-Q9, Q29-Q33); 1.6 formation, agreement and partner types (Q10-Q12) plus dispositions, retirement, death, section 754 and termination (Q34-Q40), 10 in all; 1.5 contributions, services, liabilities, outside basis, loss limit and partner-partnership dealings (16: Q13-Q28); 1.7 Form 1065 filing, due dates, the section 6698 penalty, the centralized audit regime and opt-out, the partnership representative, AARs and partnership debt discharge (10: Q41-Q50). Formats: 30 direct, 13 incomplete sentence, 7 EXCEPT. The only 2026 dollar figure keyed is the section 6698 amount of $260 per partner per month for returns required to be filed in 2027 (rp_2025_32 section 4.55). Prior-year sources (p541 Rev. December 2025, i1065 for 2025) supply rules only, never a number. Not keyed: the length of the Form 7004 extension (not stated in the cached text, so taught as "check the Form 7004 instructions"); the exact regulatory order of a distribution and a loss in the same year (hedged to the Schedule K-1 basis worksheet). Figure F2 (partner outside basis) was drawn by figures/build_svgs.py and placed in ch03-outside-basis on 2026-11-24. No fictional personal names; clients are described by role. -->

Chapter 2 sorted business owners into entity types. This chapter takes the most flexible of them, the partnership, and follows it from the day the partners sign the agreement to the day the last partner walks away. A partnership files a return but pays no income tax itself, so almost every question about it is really a question about a partner: how much income lands on the partner's return, what character it keeps, how much the partner's investment is worth for tax purposes, and what happens when cash or property comes back out. The chapter ends with the partnership's own duties: the Form 1065 due date, the late-filing penalty and the audit rules that now apply at the partnership level. The rules below are stated for tax year 2026 as the exam tests them; confirm them in the current instructions before you rely on them for a client.

## How a partnership is taxed: flow-through and separately stated items (1.4) {#ch03-flow-through}

**The partnership is a conduit.** A partnership as such owes no income tax. The partners pay tax on their shares, each in their own capacity [VERIFY: usc26_701]. The partnership's job is to measure the income, split it among the partners and tell each of them what their share is on Schedule K-1 (Form 1065).

**Taxed whether or not distributed.** A partner reports a distributive share of partnership income for the year even if the partnership keeps every dollar in the bank [VERIFY: usc26_702 ((a))]. Cash a partner takes out is a separate event, a distribution, covered later in this chapter. Your client who owns a quarter of a partnership that earns $100,000 and distributes nothing still reports $25,000. Why the rule works this way: the partnership is not a taxpayer, so if the partners were not taxed as the income is earned, nobody would be.

**Separately stated items.** Some items must reach each partner separately rather than being netted into one ordinary-income figure, because each partner may treat them differently on their own return. The Code's list covers short-term and long-term capital gains and losses, section 1231 gains and losses, charitable contributions, dividends that qualify for the lower rates, and foreign taxes, plus anything else the regulations require [VERIFY: usc26_702 ((a))]. Everything left over (sales, cost of goods sold, wages, rent, ordinary depreciation and the like) nets into ordinary business income or loss. A partner who has capital losses from other investments, for example, needs to see the partnership's capital gain on its own line to offset it.

**Deductions the partnership itself cannot take.** The partnership computes taxable income much like an individual, but certain deductions are not allowed at the partnership level: personal exemptions, foreign taxes, charitable contributions, the net operating loss deduction, the extra itemized deductions for individuals, and percentage depletion on oil and gas wells [VERIFY: usc26_703 ((a)(2))]. The charitable gift and the foreign tax are not lost; they pass through as separately stated items, and each partner deducts or credits them under that partner's own limits. Most elections affecting partnership income (depreciation methods, accounting methods) are made by the partnership, not by each partner [VERIFY: usc26_703 ((b))].

**Character is fixed at the partnership level.** An item keeps the character it had in the partnership's hands, as if the partner had realized it directly from the same source [VERIFY: usc26_702 ((b))]. Land the partnership held as an investment produces capital gain for every partner, even a partner who is a real estate dealer in his own business.

**Which year the partner reports it.** A partner includes the distributive share, and any guaranteed payments, for the partnership tax year that ends within or with the partner's own tax year [VERIFY: usc26_706 ((a))]. If a partnership's year ends March 31, 2026, a calendar-year partner reports that whole partnership year on the 2026 return.

## Distributive shares, special allocations and family partnerships (1.4) {#ch03-allocations}

**The agreement controls, within limits.** A partner's share of each item is set by the partnership agreement [VERIFY: usc26_704 ((a))]. The agreement may allocate items in a ratio different from the profit ratio, a special allocation, but the allocation must have substantial economic effect. If the agreement is silent, or an allocation lacks substantial economic effect, the share is set by the partner's interest in the partnership, judged on all the facts and circumstances [VERIFY: usc26_704 ((b))]. Why: an allocation that moves deductions to the partner in the highest bracket without moving the economic cost is a paper shift, and the Code ignores it.

**Contributed property with a built-in gain or loss.** When a partner contributes property worth more or less than its tax basis, the partnership must share the income, gain, loss and deduction from that property so the difference between basis and value at contribution is taken into account [VERIFY: usc26_704 ((c)(1)(A))]. In practice, the built-in gain on a contributed asset is charged to the partner who contributed it when the partnership sells it, and only the gain that arose after the contribution is shared by the profit ratio [VERIFY: p541 (Allocations to account for built-in gain or loss)].

Example: your client contributes land with an adjusted basis of $40,000 and a value of $70,000 to a partnership in which she has a one-third interest. Two years later the partnership sells the land for $76,000. The partnership's basis is still $40,000, so its gain is 76,000 - 40,000 = 36,000. The built-in gain was 70,000 - 40,000 = 30,000, all hers. The remaining 36,000 - 30,000 = 6,000 arose while the partnership held the land and is shared by the profit ratio, so her part of it is 6,000 / 3 = 2,000. She reports 30,000 + 2,000 = 32,000 of the gain.

A built-in **loss** works the other way: it can be used only in figuring the contributing partner's share; for the other partners the partnership's basis in the property is treated as its value at contribution [VERIFY: usc26_704 ((c)(1)(C))].

**Family partnerships.** Parents sometimes give a child an interest in the family business to move income to a lower bracket. The Code lets the child be taxed on the share, with two limits. When the interest is created by gift, the child's share is respected only after the partnership income is first reduced by reasonable pay for the services the donor performs, and the child's share of income from the donated capital cannot be proportionately larger than the donor's share from the donor's own capital [VERIFY: usc26_704 ((e)(1))]. These limits apply where capital is a material income-producing factor in the business [VERIFY: p541 (Gift of capital interest)]. An interest one family member buys from another is treated as a gift for this purpose, and "family" here means only a spouse, ancestors, lineal descendants and trusts for them [VERIFY: usc26_704 ((e)(2))].

Example: a father gives his adult son a 30 percent capital interest in a partnership whose income comes mainly from its equipment. The father works full time in the business and takes no salary; reasonable pay for his work is $50,000. The partnership earns $150,000. The son's share is figured after that pay: 150,000 - 50,000 = 100,000, and 0.3 x 100,000 = 30,000. The son reports $30,000, not 30 percent of the full $150,000.

## Self-employment income of partners (1.4) {#ch03-self-employment}

**General partners.** A general partner's distributive share of ordinary business income from the partnership's trade or business is net earnings from self-employment, whether or not it is distributed [VERIFY: usc26_1402 ((a))]. Guaranteed payments for services are also self-employment earnings, for general and limited partners alike [VERIFY: i1065 (Line 4c. Guaranteed payments)]. Portfolio-type income stays out even for a general partner: dividends and interest (unless earned in a dealer's or lender's business), rent from real estate (unless the partnership is a dealer or provides significant services to the occupants), and royalties outside a trade or business [VERIFY: i1065 (General partners)]. Capital gains on investment property are not self-employment earnings either.

**Limited partners.** A limited partner's distributive share, as such, is excluded from net earnings from self-employment. The one thing a limited partner does count is a guaranteed payment for services actually rendered to or for the partnership, to the extent it is pay for those services [VERIFY: usc26_1402 ((a)(13))]. Whether an LLC member or other owner counts as a "limited partner" for this rule depends on section 1402(a)(13), not on the label in the operating agreement [VERIFY: i1065 (Limited partners)].

Example: your client is a general partner in an engineering firm. Her K-1 shows ordinary business income of $70,000, a guaranteed payment for services of $40,000, interest income of $1,500 and a long-term capital gain of $3,000. Her self-employment earnings from the partnership are 70,000 + 40,000 = 110,000. The interest and the capital gain are separately stated and stay out of the self-employment figure. If she were a limited partner with the same K-1, only the $40,000 guaranteed payment would count.

### Practice set: flow-through, allocations and self-employment income (Q1-Q9)

**Q1.** A partnership uses a tax year that ends March 31, 2026. Your client, a partner who files on the calendar year, received no distributions during that partnership year. In which year does your client report the distributive share for the partnership year ended March 31, 2026?

A. On the 2025 return, because most of the partnership year fell within 2025
B. On the 2026 return, since the partnership year ends within that year
C. Split between the 2025 and 2026 returns by the number of months in each year
D. On the return for the year in which the partnership later distributes the cash

### Answer key
**Q1: B** — Correct: a partner includes the distributive share for the partnership tax year that ends within or with the partner's own tax year, and a year ending March 31, 2026 ends within the partner's 2026 calendar year [VERIFY: usc26_706 ((a))]. Why not the others: A counts months instead of applying the year-end rule; C invents a monthly proration that the Code does not use for a continuing partner; D ties the income to a distribution, but a partner is taxed on the share whether or not it is distributed.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-flow-through -->

**Q2.** A partnership computes its taxable income much as an individual does, except that the partnership itself

A. pays income tax at the corporate rate on any income it does not distribute
B. deducts a net operating loss carried forward from its own earlier years
C. cannot deduct its charitable contributions in arriving at ordinary income
D. deducts its partners' personal exemptions before splitting the income

### Answer key
**Q2: C** — Correct: the charitable contribution deduction is one of the deductions a partnership is not allowed; the gift passes through to the partners as a separately stated item instead [VERIFY: usc26_703 ((a)(2))]. Why not the others: A treats the partnership as a taxpayer, but partners rather than the partnership owe the income tax; B overlooks that the net operating loss deduction is also denied at the partnership level; D lists another deduction the partnership is barred from taking.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-flow-through -->

**Q3.** Your client has a 25 percent interest in a calendar-year partnership. For 2026 the partnership's ordinary business income, after deducting your client's $30,000 guaranteed payment for services, is $160,000. During the year your client also withdrew $50,000 of cash as a distribution. How much ordinary income from the partnership does your client report for 2026?

A. $70,000
B. $80,000
C. $90,000
D. $120,000

### Answer key
**Q3: A** — Correct: the distributive share is 0.25 x 160,000 = 40,000, taxed whether or not distributed [VERIFY: usc26_702 ((a))], and the guaranteed payment is ordinary income too, so 40,000 + 30,000 = 70,000 [VERIFY: usc26_707 ((c))]. Why not the others: B uses the cash withdrawn in place of the distributive share, 50,000 + 30,000 = 80,000; C swaps the guaranteed payment for the distribution, 40,000 + 50,000 = 90,000; D adds the distribution on top, 70,000 + 50,000 = 120,000, but a distribution is not a second layer of income.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-flow-through -->

**Q4.** Your client deals in real estate as a sole proprietor and also holds a 30 percent interest in a partnership. The partnership bought raw land as an investment and sold it at a gain after holding it for three years. How does your client treat the share of that gain?

A. As ordinary income, because your client is a real estate dealer in his own business
B. As ordinary income, because a partnership cannot hold land as a capital asset
C. As long-term capital gain, the character the gain had in the partnership's hands
D. As section 1231 gain, because partnership land is treated as business property

### Answer key
**Q4: C** — Correct: the character of a partner's share follows the partnership's own source, as though the partner had earned the item directly in the same way, so investment land held three years yields long-term capital gain [VERIFY: usc26_702 ((b))]. Why not the others: A applies the partner's own dealer status instead of the partnership's; B invents a bar on partnerships holding capital assets; D labels investment land as business property without any trade or business use.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-flow-through -->

**Q5.** A partnership had all of the following items for 2026. All of them must be stated separately on the partners' Schedules K-1 **EXCEPT**:

A. A net short-term capital gain on stock it held for four months
B. Foreign income taxes paid on its sales in another country
C. A cash donation to a qualified charity in its home town
D. Utility bills for the store it operates as its business

### Answer key
**Q5: D** — Correct: ordinary operating expenses such as utilities net into ordinary business income and are not on the separately stated list [VERIFY: usc26_702 ((a))]. Why not the others: A is a short-term capital gain, which the Code lists for separate statement; B is a foreign tax, which each partner treats under that partner's own credit rules; C is a charitable contribution, which the partnership cannot deduct and must pass through separately.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-flow-through -->

**Q6.** A two-partner partnership agreement allocates all depreciation to the partner in the higher tax bracket and shares everything else equally. The allocation does not have substantial economic effect. How is the depreciation allocated for tax purposes?

A. Entirely to the higher-bracket partner, because the written agreement governs
B. Equally between the two partners, as a fixed rule for any failed allocation
C. In whatever ratio the partnership chooses on a statement filed with Form 1065
D. By each partner's interest in the partnership, judged on all the facts

### Answer key
**Q6: D** — Correct: when an allocation lacks substantial economic effect, the partner's share is determined by the partner's interest in the partnership, taking into account all facts and circumstances [VERIFY: usc26_704 ((b))]. Why not the others: A follows the agreement even though the Code overrides an allocation without substantial economic effect; B invents an automatic equal split; C lets the partnership pick a ratio, which the facts-and-circumstances test does not allow.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-allocations -->

**Q7.** Your client contributed land worth $80,000, in which her adjusted basis was $30,000, to a partnership in exchange for a 25 percent interest. The partnership later sold the land for $90,000. The partnership agreement follows the general rule for contributed property and shares other gain by the profit ratio. How much of the partnership's gain is allocated to your client?

A. $50,000
B. $52,500
C. $57,500
D. $60,000

### Answer key
**Q7: B** — Correct: the partnership keeps your client's basis, so its gain is 90,000 - 30,000 = 60,000; the built-in gain at contribution, 80,000 - 30,000 = 50,000, goes to your client [VERIFY: usc26_704 ((c)(1)(A))]; the rest, 60,000 - 50,000 = 10,000, is shared, and 0.25 x 10,000 = 2,500, so 50,000 + 2,500 = 52,500. Why not the others: A gives your client the built-in gain but leaves out the 25 percent share of the gain that arose inside the partnership; C applies the other partners' 75 percent share to the post-contribution gain, 0.75 x 10,000 = 7,500 and 50,000 + 7,500 = 57,500; D charges the whole gain to your client, ignoring the part earned after the contribution.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-allocations -->

**Q8.** A mother gives her adult daughter a 40 percent capital interest in a family partnership in which capital is a material income-producing factor. The mother works full time for the partnership without pay; reasonable compensation for her services is $60,000. Partnership income for 2026 is $200,000. What is the largest share of that income the daughter can be taxed on as her distributive share?

A. $56,000
B. $80,000
C. $84,000
D. $140,000

### Answer key
**Q8: A** — Correct: a donee's share is respected only after reasonable compensation for the donor's services, so 200,000 - 60,000 = 140,000, and 0.4 x 140,000 = 56,000 [VERIFY: usc26_704 ((e)(1))]. Why not the others: B applies 40 percent to the full income, 0.4 x 200,000 = 80,000, skipping the donor's compensation; C uses the mother's 60 percent, 0.6 x 140,000 = 84,000; D gives the daughter all of the income left after the compensation.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-allocations -->

**Q9.** Your client is a general partner in a consulting partnership. Her 2026 Schedule K-1 shows ordinary business income of $48,000, a guaranteed payment for services of $36,000, interest income from a bank account of $2,000 and a long-term capital gain of $5,000. How much of these amounts is self-employment earnings from the partnership?

A. $36,000
B. $48,000
C. $84,000
D. $91,000

### Answer key
**Q9: C** — Correct: a general partner's share of ordinary business income and the guaranteed payment for services are both self-employment earnings [VERIFY: usc26_1402 ((a))], so 48,000 + 36,000 = 84,000, while the bank interest and the capital gain stay out [VERIFY: i1065 (General partners)]. Why not the others: A applies the limited partner rule, which counts only the guaranteed payment; B leaves out the guaranteed payment for services; D adds the interest and the capital gain, 84,000 + 2,000 = 86,000 and 86,000 + 5,000 = 91,000, although neither is earned in the trade or business.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-self-employment -->

## Forming a partnership: the agreement, general and limited partners, capital (1.6) {#ch03-formation}

**What a partnership is.** For tax purposes a partnership exists when two or more people or entities team up to run a business, each putting in cash, property, work or know-how and each expecting a cut of the profits and losses, with or without a signed agreement [VERIFY: i1065 (Definitions)]. Sharing expenses alone is not a partnership, and merely co-owning a rental building is not one either unless the owners provide services to the tenants [VERIFY: i1065 (A joint undertaking merely to share expenses)].

**The partnership agreement.** The agreement includes the original terms and any modifications. It may be oral or written. The partners may change it for a particular year after that year ends, up to the date the partnership return is due, not counting extensions. Where the agreement is silent, local law fills the gap [VERIFY: p541 (Partnership Agreement)]. Nothing requires the agreement to be filed with the IRS.

**General and limited partners.** A general partner is personally liable for partnership debts. A limited partner belongs to a partnership organized under a state's limited partnership statute, and that partner's personal exposure for partnership debts stops at what the partner has put in or promised to put in. A limited partnership has at least one general partner and one or more limited partners [VERIFY: i1065 (Limited Partner)]. A member of an LLC taxed as a partnership is not personally liable for the LLC's debts [VERIFY: i1065 (Limited Liability Company (LLC))]. The difference matters for self-employment tax (above) and for sharing partnership debt (below).

**Capital accounts are not tax basis.** Each partner has a capital account on the partnership's books, generally credited with the value of what the partner put in. The partner's tax basis in the interest is a separate number. A partner who contributes property worth $50,000 with an adjusted basis of $20,000 gets a $50,000 capital account but starts with a $20,000 basis; the book capital account plays no part in figuring basis [VERIFY: p541 (Book value of partner's interest)].

## Contributions of property and services (1.5) {#ch03-contributions}

**No gain or loss on a contribution.** Neither the partnership nor any partner recognizes gain or loss when property is contributed in exchange for a partnership interest [VERIFY: usc26_721 ((a))]. The rule applies at formation and later, whenever a partner adds property [VERIFY: p541 (Contribution of Property)]. Why: the partner has changed the form of the investment, not cashed it out.

One exception: gain is recognized on property transferred to a partnership that would be an **investment company** if it were incorporated [VERIFY: usc26_721 ((b))], generally a partnership with more than 80 percent of its asset value in money, stock and similar readily marketable investments [VERIFY: p541 (Contribution to partnership treated as investment company)]. The rule stops investors from pooling appreciated securities to diversify without tax.

**Basis on both sides.** The contributing partner's basis in the new interest is the money contributed plus the adjusted basis of the property, increased by any gain recognized under the investment-company exception [VERIFY: usc26_722]. The partnership takes the partner's adjusted basis in the property (plus any such gain) [VERIFY: usc26_723], and its holding period includes the partner's [VERIFY: p541 (Contribution of Property)]. Value plays no part on either side.

**Disguised sales.** If a partner contributes property and the partnership sends money or other property back, the two steps viewed together may be a sale rather than a contribution and a distribution [VERIFY: usc26_707 ((a)(2)(B))]. Transfers no more than 2 years apart start out treated as a sale, and the partner must show clear facts to the contrary; transfers further apart start out treated as not a sale [VERIFY: p541 (Disguised sales)].

**Services for an interest.** Services are not property, so the nonrecognition rule does not cover them.
- A **capital interest** is an interest that would pay its holder something if the partnership sold everything at fair market value and wound up the next day. A partner who receives a capital interest for services includes its fair market value in income once the interest is transferable or no longer subject to a substantial risk of forfeiture, and the value is treated as a guaranteed payment [VERIFY: p541 (Capital interest)].
- A **profits interest** is any interest that is not a capital interest. Receiving one for services to the partnership is generally not a taxable event, unless the profits interest relates to a substantially certain and predictable stream of income, the partner disposes of it within 2 years, or it is a limited interest in a publicly traded partnership [VERIFY: p541 (Profits interest)].

Example: in exchange for three years of design work, a new partner receives a 10 percent capital interest that is fully vested and worth $45,000. She reports $45,000 of ordinary income. If she had received only a 10 percent share of future profits, she would generally report nothing on receipt.

### Practice set: formation and contributions (Q10-Q17)

**Q10.** A limited partner in a partnership formed under a state limited partnership law is generally

A. personally liable for every debt of the partnership, like a general partner
B. liable for its debts only up to what the partner put in or must put in
C. required to manage the business, which is why the label "limited" applies
D. treated as an employee of the partnership for payroll tax purposes

### Answer key
**Q10: B** — Correct: a limited partner's personal liability for partnership debts is limited to the money or other property the partner contributed or is required to contribute [VERIFY: i1065 (Limited Partner)]. Why not the others: A describes a general partner, who is personally liable for partnership debts; C reverses the role, since "limited" refers to liability, not to a duty to manage; D treats a partner as an employee, which a partner acting as a partner is not.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.6 | TEACH: ch03-formation -->

**Q11.** Three friends form a partnership to run a bakery. All of the following statements about their partnership agreement are true **EXCEPT**:

A. The agreement may be oral rather than written
B. They may modify it for 2026 after the year ends, up to the return's unextended due date
C. Where the agreement is silent on a matter, local law supplies the term
D. The agreement has no effect for tax purposes unless it is attached to Form 1065

### Answer key
**Q11: D** — Correct: nothing requires a partnership agreement to be filed with the return; it may even be oral, and it still governs the partners' shares [VERIFY: p541 (Partnership Agreement)]. Why not the others: A is true, because the agreement may be oral or written; B is true, because partners may modify the agreement for a year until the return's due date, not counting extensions; C is true, because local law fills any gap the agreement leaves.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.6 | TEACH: ch03-formation -->

**Q12.** Two partners form an equal partnership. One contributes $40,000 of cash. The other contributes a vacant lot with an adjusted basis of $12,000 and a fair market value of $40,000, free of debt. Right after formation, what are the lot contributor's tax basis in her interest and the balance of her book capital account?

A. Basis $12,000; capital account $40,000
B. Basis $40,000; capital account $40,000
C. Basis $12,000; capital account $12,000
D. Basis $40,000; capital account of $12,000

### Answer key
**Q12: A** — Correct: her basis is the adjusted basis of the lot she contributed [VERIFY: usc26_722], while her book capital account is credited with the lot's value, and the book figure does not change her tax basis [VERIFY: p541 (Book value of partner's interest)]. Why not the others: B uses the lot's fair market value as her tax basis; C credits the capital account with tax basis instead of value; D swaps the two figures.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.6 | TEACH: ch03-formation -->

**Q13.** Your client contributes appreciated land, held for investment and free of debt, to an existing partnership that operates a landscaping business, in exchange for an additional partnership interest. The partnership is not an investment company. What gain do your client and the partnership recognize on the contribution?

A. Your client recognizes the land's appreciation as capital gain in the year of contribution
B. The partnership recognizes the appreciation when it records the land on its books
C. Your client recognizes gain only if the land's value exceeds her other partnership capital
D. Neither your client nor the partnership recognizes any gain on the contribution

### Answer key
**Q13: D** — Correct: no gain or loss is recognized to the partnership or any partner on a contribution of property in exchange for an interest [VERIFY: usc26_721 ((a))], and the rule applies to an existing partnership as well as at formation [VERIFY: p541 (Contribution of Property)]. Why not the others: A taxes the appreciation now, although the contribution is a nonrecognition event; B places the gain at the partnership level, which the same rule also excludes; C invents a capital comparison test that the Code does not contain.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-contributions -->

**Q14.** When a partner contributes a machine to a partnership in a transaction on which no gain is recognized, the partnership's basis in the machine is

A. its fair market value on the date of the contribution
B. the partner's adjusted basis in the machine when contributed
C. the amount credited to the partner's book capital account for the machine
D. the partner's original cost, before any depreciation the partner claimed

### Answer key
**Q14: B** — Correct: the partnership takes the contributing partner's adjusted basis in the property, increased only by any gain the partner recognized on the contribution [VERIFY: usc26_723]. Why not the others: A uses value, which plays no part in the partnership's basis; C uses the book capital account, which reflects value rather than tax basis; D ignores the depreciation that reduced the partner's adjusted basis.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-contributions -->

**Q15.** In exchange for services she performed in organizing a partnership's new product line, your client receives a fully vested 10 percent capital interest with a fair market value of $45,000. How does she treat the interest when she receives it?

A. She reports $45,000 of ordinary income, treated as a guaranteed payment
B. She reports nothing, because a partnership interest is received tax free
C. She reports $45,000 of long-term capital gain on receipt of the interest
D. She reports nothing now and reports $45,000 when she later sells the interest

### Answer key
**Q15: A** — Correct: services are not property, so a capital interest received for services is income at its fair market value once it is vested, and that value is treated as a guaranteed payment, which is ordinary income [VERIFY: p541 (Capital interest)]. Why not the others: B applies the contribution-of-property rule to services; C gives compensation the character of capital gain; D defers the income, which applies to some profits interests, not to a vested capital interest.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-contributions -->

**Q16.** A person receives a profits interest, not a capital interest, for providing services to a partnership in a partner capacity. The receipt is generally not a taxable event. All of the following situations take the receipt outside that general rule **EXCEPT**:

A. The profits interest gives the holder a share of profits for at least 3 years
B. The profits interest relates to a predictable income stream from a high-quality net lease
C. The holder disposes of the profits interest within 2 years after receiving it
D. The interest is a limited interest in a publicly traded partnership

### Answer key
**Q16: A** — Correct: a profits interest that simply shares future profits over several years is the ordinary case, and its receipt is generally not taxable [VERIFY: p541 (Profits interest)]. Why not the others: B describes a substantially certain and predictable income stream, one of the listed exceptions; C describes a disposition within 2 years, another listed exception; D describes a limited partnership interest in a publicly traded partnership, the third exception.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-contributions -->

**Q17.** A partner contributes a warehouse to a partnership, and 14 months later the partnership pays that partner a large sum of cash that does not depend on how the business performs. Viewed together, the two transfers are

A. a tax-free contribution followed by a separate tax-free distribution
B. presumed to be a sale unless the facts plainly point the other way
C. treated as a sale only if the partnership elects that treatment on Form 1065
D. a guaranteed payment for the use of the partner's capital

### Answer key
**Q17: B** — Correct: a contribution followed by a related transfer back to the partner can be recharacterized as a sale [VERIFY: usc26_707 ((a)(2)(B))], and when the two transfers fall within 2 years of each other the law treats them as a sale unless the facts plainly point the other way [VERIFY: p541 (Disguised sales)]. Why not the others: A ignores the disguised-sale rule that looks at the two transfers together; C makes sale treatment elective, which it is not; D mislabels a payment for property as a guaranteed payment, which is a payment for services or the use of capital measured without regard to income.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-contributions -->

## Liabilities and the partner's outside basis (1.5) {#ch03-outside-basis}

A partner's basis in the partnership interest, often called outside basis, is the running total that decides three things: how much loss the partner can deduct, whether a cash distribution is taxable, and the gain or loss when the interest is sold.

**Starting point.** Outside basis starts with the money and the adjusted basis of property the partner contributed [VERIFY: usc26_722], or with the basis rules for a purchased or inherited interest [VERIFY: usc26_705 ((a))].

**Increases.** Each year basis goes up by the partner's distributive share of partnership taxable income, of tax-exempt income, and of depletion deductions in excess of the depleted property's basis [VERIFY: usc26_705 ((a))]. Tax-exempt income increases basis so it is never taxed later when distributed.

**Decreases.** Basis goes down, but not below zero, by distributions and by the partner's share of partnership losses and of expenses that are neither deductible nor capital, such as fines or the nondeductible part of meals [VERIFY: usc26_705 ((a))].

**Liabilities count as money.** An increase in a partner's share of partnership liabilities, or the partner's assumption of a partnership liability, is treated as a contribution of money and raises basis. A decrease in the partner's share, or the partnership's assumption of the partner's own debt, is treated as a distribution of money and lowers basis [VERIFY: usc26_752 ((a))] [VERIFY: usc26_752 ((b))]. A debt secured by property is treated as a liability of the property's owner, up to the property's fair market value [VERIFY: usc26_752 ((c))]. Why debt is in basis: the partner can lose, or must repay, money the partnership borrowed, so the borrowed money is part of the partner's investment.

**How the debt is shared.** A recourse liability is shared by the partners who bear the economic risk of loss on it. A limited partner, who has no obligation to contribute more, generally has no share of recourse debt unless the limited partner personally backs it or made the loan. A nonrecourse liability, one no partner is personally at risk for, is generally shared in proportion to profit shares [VERIFY: p541 (Partner's share of nonrecourse liabilities)].

**Property subject to a mortgage.** When a partner contributes mortgaged property, the partnership takes over the debt. The partner's basis is reduced by the part of the debt the other partners assume, because that relief is a deemed distribution of money. If the relief is more than the partner's basis, the excess is gain from the sale of a partnership interest [VERIFY: p541 (Partner's liabilities assumed by partnership)].

Example: for a 20 percent interest, your client contributes a building with an adjusted basis of $60,000 subject to a $30,000 mortgage the partnership assumes. The other partners take on 0.8 x 30,000 = 24,000 of the debt, so her basis is 60,000 - 24,000 = 36,000. Had her basis in the building been only $15,000, the relief would exceed it: 24,000 - 15,000 = 9,000 of gain, and her basis would be zero.

**The loss limit.** A partner deducts a distributive share of partnership loss only up to the adjusted basis of the interest at the end of the partnership year. Any excess carries forward and is deductible at the end of a later year in which basis is restored [VERIFY: usc26_704 ((d)(1))] [VERIFY: usc26_704 ((d)(2))]. In practice you add the year's increases first, then subtract the decreases, and the loss uses whatever basis is left. When a year has both a distribution and a loss, the regulations set the exact order; follow the basis worksheet in the Partner's Instructions for Schedule K-1 [VERIFY: p541 (Adjusted Basis)]. The basis limit is only the first gate: the at-risk and passive activity rules can still hold back a loss that basis allows.

Figure F2 lays out a year of outside-basis adjustments in the order used above, with a short worked example.

![Figure F2. A partner's outside basis for the year: starting basis, increases, liability changes and decreases, then the share of loss limited to the basis left.](../figures/src/f02-partner-outside-basis.svg "Figure F2"){width=6.5in}

*Figure: original illustration by the author.*

<!-- FACT-CHECK: the regulations, not the cached statute, fix the order of a distribution and a loss in the same year; the book points readers to the K-1 basis worksheet rather than stating the order | p541 (Tip: There is a worksheet for adjusting the basis of a partner's interest) -->

## Guaranteed payments and other partner–partnership dealings (1.5) {#ch03-partner-dealings}

**Dealing as an outsider.** When a partner deals with the partnership other than in the capacity of a partner (renting it a building, lending it money, selling it equipment), the transaction is treated as if it occurred between the partnership and a stranger [VERIFY: usc26_707 ((a)(1))].

**Guaranteed payments.** A payment to a partner for services or for the use of capital, fixed without regard to the partnership's income, is a guaranteed payment. It is treated as paid to a nonpartner for two purposes only: the partner includes it in gross income, and the partnership deducts it as a business expense (unless it must be capitalized) [VERIFY: usc26_707 ((c))]. For every other purpose it is part of the partner's distributive share of ordinary income. So it is self-employment income, it is not subject to income tax withholding, and the partner reports it for the partner's tax year in which the partnership year ends [VERIFY: p541 (Guaranteed Payments)].

Three exam patterns:
- **A minimum payment.** If a partner is promised a percentage of income but not less than a fixed amount, the guaranteed payment is only the amount by which the minimum exceeds the partner's percentage share figured before the minimum is applied [VERIFY: p541 (Minimum payment)]. Example: a 40 percent partner is promised at least $60,000, and partnership income before the minimum is applied is $100,000. Her share is 0.4 x 100,000 = 40,000, so the guaranteed payment is 60,000 - 40,000 = 20,000, and she reports $60,000 in all.
- **A payment that creates a loss.** If guaranteed payments push the partnership into a loss, the partner still reports the full guaranteed payment as ordinary income and separately takes a share of the loss, subject to the basis limit [VERIFY: p541 (Payments resulting in loss)].
- **Health insurance.** Premiums the partnership pays for a partner's health coverage, for services as a partner, are guaranteed payments: the partnership deducts them and the partner includes them in income, then may claim the self-employed health insurance deduction if eligible [VERIFY: p541 (Self-employed health insurance premiums)].

**Related-party sales.** Two rules apply when a partner who holds more than half of the capital or profits, directly or through attribution, deals with the partnership (or when two partnerships have more than 50 percent common ownership):
- A **loss** on a sale or exchange of property between them is not deductible [VERIFY: usc26_707 ((b)(1))]. If the buyer later sells the property at a gain, the gain is taxed only to the extent it exceeds the loss that was disallowed [VERIFY: p541 (Losses)].
- A **gain** on a sale of property that is not a capital asset in the buyer's hands (inventory, receivables, depreciable or real property used in a business) is ordinary income [VERIFY: usc26_707 ((b)(2))].

Ownership for the 50 percent test includes interests owned through entities and by family members (brothers, sisters, spouse, ancestors and lineal descendants) [VERIFY: p541 (More than 50% ownership)].

### Practice set: outside basis and partner dealings (Q18-Q28)

**Q18.** At the start of 2026 your client's basis in her partnership interest was $40,000. For 2026 her Schedule K-1 shows a $25,000 share of ordinary business income and a $2,000 share of tax-exempt interest. Her share of partnership liabilities rose by $10,000, she received $30,000 of cash distributions, and her share of nondeductible penalties paid by the partnership was $1,000. Assuming no other items, what is her basis at the end of 2026?

A. $36,000
B. $44,000
C. $46,000
D. $76,000

### Answer key
**Q18: C** — Correct: increases first, 40,000 + 25,000 + 2,000 + 10,000 = 77,000, counting tax-exempt income [VERIFY: usc26_705 ((a))] and the liability increase as a contribution of money [VERIFY: usc26_752 ((a))]; then 77,000 - 30,000 = 47,000 for the distributions and 47,000 - 1,000 = 46,000 for the nondeductible expense. Why not the others: A leaves out the liability increase, 46,000 - 10,000 = 36,000; B leaves out the tax-exempt interest, 46,000 - 2,000 = 44,000; D forgets to subtract the distributions, 46,000 + 30,000 = 76,000.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-outside-basis -->

**Q19.** For a 25 percent interest in a new partnership, your client contributes land with an adjusted basis of $50,000 subject to a $20,000 mortgage, which the partnership assumes. What is your client's basis in the partnership interest?

A. $35,000
B. $45,000
C. $50,000
D. $70,000

### Answer key
**Q19: A** — Correct: the other partners assume 0.75 x 20,000 = 15,000 of the debt, which is a deemed distribution of money to your client [VERIFY: usc26_752 ((b))], so 50,000 - 15,000 = 35,000 [VERIFY: p541 (Partner's liabilities assumed by partnership)]. Why not the others: B subtracts only her own 25 percent share of the debt, 0.25 x 20,000 = 5,000 and 50,000 - 5,000 = 45,000, which is backward; C ignores the liability shift altogether; D adds the mortgage to basis, 50,000 + 20,000 = 70,000, instead of treating the relief as a distribution.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-outside-basis -->

**Q20.** For a 25 percent interest in a partnership, your client contributes equipment with an adjusted basis of $8,000 subject to a $20,000 loan, which the partnership assumes. What are the tax results to your client?

A. No gain, and a negative basis of $7,000 that is restored by later income
B. No gain, and a basis of $8,000 equal to the equipment's adjusted basis
C. Gain of $12,000, and a basis of zero in the partnership interest
D. Gain of $7,000, and a basis of zero in the partnership interest

### Answer key
**Q20: D** — Correct: the debt the other partners assume is 0.75 x 20,000 = 15,000, a deemed distribution of money [VERIFY: usc26_752 ((b))]; it exceeds her basis by 15,000 - 8,000 = 7,000, which is gain from the sale of a partnership interest, and basis cannot go below zero [VERIFY: p541 (Partner's liabilities assumed by partnership)]. Why not the others: A allows a negative basis, which the Code does not permit; B ignores the liability relief entirely; C treats the whole loan as relief, 20,000 - 8,000 = 12,000, forgetting that she keeps a 25 percent share of it.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-outside-basis -->

**Q21.** Your client's basis in her partnership interest at the start of 2026 was $9,000. For 2026 her share of tax-exempt interest is $1,000, her share of partnership liabilities increased by $2,000, she received no distributions, and her share of the partnership's ordinary loss is $20,000. How much of the loss may she deduct for 2026 under the basis limit?

A. $8,000
B. $9,000
C. $12,000
D. $20,000

### Answer key
**Q21: C** — Correct: basis is first increased by the tax-exempt income and the liability increase, 9,000 + 1,000 = 10,000 and 10,000 + 2,000 = 12,000 [VERIFY: usc26_705 ((a))], and the loss is allowed only up to that year-end basis [VERIFY: usc26_704 ((d)(1))]. Why not the others: A gives the amount that is suspended, 20,000 - 12,000 = 8,000, rather than the amount allowed; B stops at the opening basis and skips the year's increases; D allows the full loss with no basis limit.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-outside-basis -->

**Q22.** A limited partner who has not personally backed any partnership debt and has not lent money to the partnership generally includes in outside basis

A. an equal per-partner share of every partnership liability
B. a share of the partnership's recourse debt based on profit shares
C. a share of nonrecourse debt, generally by profit shares
D. no share of any partnership liability while the partnership is solvent

### Answer key
**Q22: C** — Correct: a nonrecourse liability is generally shared in proportion to profit shares, while a limited partner with no obligation to contribute more generally has no share of recourse liabilities [VERIFY: p541 (Partner's share of nonrecourse liabilities)]. Why not the others: A invents a per-head split that the sharing rules do not use; B gives the limited partner recourse debt that belongs to the partners bearing the economic risk of loss; D denies the nonrecourse share that the limited partner does receive.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-outside-basis -->

**Q23.** Under a partnership agreement, your client receives 30 percent of partnership income but not less than $50,000 a year. For 2026 the partnership's net income before taking any guaranteed payment into account is $120,000. What is the amount of the guaranteed payment the partnership deducts for your client?

A. $14,000
B. $36,000
C. $50,000
D. $86,000

### Answer key
**Q23: A** — Correct: her percentage share before the minimum is applied is 0.3 x 120,000 = 36,000, and the guaranteed payment is only the shortfall, 50,000 - 36,000 = 14,000 [VERIFY: p541 (Minimum payment)]. Why not the others: B is her ordinary distributive share, not the fixed part; C treats the whole minimum as a guaranteed payment; D adds the minimum on top of the share, 36,000 + 50,000 = 86,000, paying her twice.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-partner-dealings -->

**Q24.** Your client, a 50 percent partner, receives a $60,000 guaranteed payment for services in 2026. After deducting it, the partnership has an ordinary loss of $40,000. Your client has ample basis. How does your client report these items?

A. Ordinary income of $60,000 and no part of the partnership's loss
B. Net ordinary income of $40,000 after netting her share of the loss
C. Ordinary income of $60,000 plus a separate $20,000 share of the loss
D. No income, since the payment itself caused the partnership's loss

### Answer key
**Q24: C** — Correct: a partner reports the full guaranteed payment as ordinary income and separately takes a share of the partnership loss, here 0.5 x 40,000 = 20,000, subject to basis [VERIFY: p541 (Payments resulting in loss)]. Why not the others: A drops her share of the loss, which still passes through; B nets the two, 60,000 - 20,000 = 40,000, when they are reported as separate items; D cancels the guaranteed payment, which stays income regardless of the loss it creates.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-partner-dealings -->

**Q25.** A general partner receives a fixed monthly payment for managing the partnership's business, set without regard to partnership income. All of the following statements about the payment are true **EXCEPT**:

A. The partnership deducts it as a business expense unless it must be capitalized
B. The partnership withholds federal income tax from it as it would from wages
C. The partner treats it as net earnings from self-employment
D. The partner includes it for the tax year in which the partnership's year ends

### Answer key
**Q25: B** — Correct: no income tax is withheld from guaranteed payments, because outside gross income and the deduction they are treated as the partner's distributive share rather than as wages [VERIFY: p541 (Guaranteed Payments)]. Why not the others: A is true, since the Code treats the payment as made to a nonpartner for the deduction [VERIFY: usc26_707 ((c))]; C is true, since guaranteed payments for services are self-employment earnings; D is true, since the partner reports them in the tax year in which the partnership year ends.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-partner-dealings -->

**Q26.** Your client owns 60 percent of the capital and profits of a partnership. She sells land she held for investment to the partnership for its fair market value, which is $20,000 less than her adjusted basis. How is the loss treated?

A. The loss is not deductible because she owns more than half of the partnership
B. The loss is deductible as a capital loss, since the land was investment property
C. The loss is deductible but must be spread over the partnership's holding period
D. The loss is deductible only if the partnership pays her in cash rather than with a note

### Answer key
**Q26: A** — Correct: when the seller owns more than half of the partnership's capital or profits, counting interests owned directly or through attribution, a loss on a sale of property to the partnership is not deductible [VERIFY: usc26_707 ((b)(1))]. Why not the others: B ignores the related-party disallowance; C invents a spreading rule for a loss that is simply denied; D makes the result turn on the form of payment, which the rule does not consider.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-partner-dealings -->

**Q27.** A partner who owns 70 percent of a partnership's capital sells the partnership a delivery truck at a gain, and the partnership will use the truck in its business. The partner's gain on the sale is

A. ordinary income, because the truck is not a capital asset in the partnership's hands
B. long-term capital gain, if the partner held the truck for more than one year
C. not recognized, because sales between a partner and the partnership are tax free
D. deferred until the partnership sells or otherwise disposes of the truck

### Answer key
**Q27: A** — Correct: gain on a sale between a partnership and a more-than-50-percent partner of property that is not a capital asset in the buyer's hands, such as depreciable business property, is ordinary income [VERIFY: usc26_707 ((b)(2))]. Why not the others: B applies the usual holding-period rule that the related-party rule overrides; C treats the sale as a contribution, but a sale for value is a taxable transaction; D invents a deferral that applies to neither related-party gains nor losses.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-partner-dealings -->

**Q28.** When a partnership pays the premiums for a partner's health insurance for services as a partner and does not treat them as a reduction of the partner's distributions, the premiums are

A. a nondeductible distribution that lowers the partner's outside basis
B. a tax-free fringe benefit, the same as for the partnership's employees
C. deductible by the partnership and excluded from the partner's income
D. guaranteed payments, deducted by it and taxed to the partner

### Answer key
**Q28: D** — Correct: premiums a partnership pays for a partner's health coverage, for services as a partner, are guaranteed payments, so the partnership deducts them and the partner includes them in gross income [VERIFY: p541 (Self-employed health insurance premiums)]. Why not the others: A describes the result only when the partnership accounts for the premiums as a reduction in distributions; B treats a partner as an employee, which a partner is not for this purpose; C gives the partnership a deduction and the partner an exclusion, a pairing the rule does not allow.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.5 | TEACH: ch03-partner-dealings -->

## Distributions (1.4) {#ch03-distributions}

A distribution is cash or property the partnership hands a partner: a draw against current earnings, a payout of earlier profits, a partial liquidation of the interest, or the final payout when the partnership liquidates [VERIFY: p541 (Partnership Distributions)]. A draw taken in anticipation of the year's earnings is treated as received on the last day of the partnership's tax year [VERIFY: p541 (Partnership Distributions)]. The guiding idea: a distribution is a return of the partner's investment, so it is tax free until it exceeds outside basis.

**The partner.** A partner recognizes gain on a distribution only to the extent money received exceeds the outside basis immediately before the distribution [VERIFY: usc26_731 ((a)(1))]. Remember that a decrease in the partner's share of liabilities counts as money [VERIFY: usc26_752 ((b))]. **Marketable securities** are generally treated as money at their fair market value [VERIFY: usc26_731 ((c))], unless the partner contributed them or an investment partnership distributes them to an eligible partner [VERIFY: p541 (Marketable securities treated as money)]. Any gain recognized is treated as gain from the sale of the partnership interest, so it is generally capital gain [VERIFY: usc26_731 ((a))].

**The partnership.** The partnership recognizes no gain or loss on distributing property or money [VERIFY: usc26_731 ((b))].

**Property in a current (non-liquidating) distribution.** The partner takes the partnership's adjusted basis in the property, but no more than the partner's outside basis minus any cash handed over in the same distribution [VERIFY: usc26_732 ((a)(1))] [VERIFY: usc26_732 ((a)(2))]. Outside basis then drops by the money and the basis the partner takes in the property [VERIFY: p541 (Effect on partner's basis)].

Example: outside basis is $25,000. The partnership distributes $10,000 of cash and a parcel of land with a partnership basis of $18,000. The cash is tax free because it is less than basis. The land's basis is capped at 25,000 - 10,000 = 15,000, and outside basis falls to zero.

**Liquidating distributions.** When the distribution ends the partner's interest, the partner's remaining outside basis, less money received, becomes the total basis of the property received [VERIFY: usc26_732 ((b))]. Basis goes first to unrealized receivables and inventory, up to the partnership's own basis in them, and then to other property [VERIFY: usc26_732 ((c))]. A **loss** is recognized only in a liquidation in which the partner receives nothing but money, unrealized receivables and inventory, and only to the extent outside basis exceeds the money plus the partner's basis in those receivables and inventory [VERIFY: usc26_731 ((a)(2))].

Example: outside basis is $40,000. In liquidation, the partner receives $15,000 of cash and inventory with a partnership basis of $10,000, nothing else. The inventory keeps its $10,000 basis. The loss is outside basis less the cash and the inventory basis: 15,000 + 10,000 = 25,000, and 40,000 - 25,000 = 15,000, a capital loss of $15,000. Had the partner also received a piece of equipment, no loss would be recognized; the leftover basis would go to the equipment.

**Seven-year rules for contributed property.** Suppose a partner contributes property with a built-in gain or loss and, inside 7 years, the partnership hands that property to a **different** partner. The contributor is then taxed on the built-in amount, measured as though the partnership had sold the property for its value on the distribution date [VERIFY: usc26_704 ((c)(1)(B))]. A related rule taxes a partner who contributed appreciated property within 7 years and then receives other property in a distribution [VERIFY: p541 (Net precontribution gain)]. Both rules stop partners from using the partnership to swap appreciated property tax free.

**Distributions treated as sales.** A distribution that changes a partner's share of the partnership's unrealized receivables or substantially appreciated inventory (worth more than 120 percent of its basis) is treated in part as a sale between the partner and the partnership [VERIFY: usc26_751 ((b))]. The exam mainly tests that the rule exists and what the "hot assets" are; they are defined in the next section.

### Practice set: distributions (Q29-Q33)

**Q29.** Your client's outside basis is $50,000 when the partnership liquidates his entire interest by distributing $20,000 of cash and inventory with a partnership basis of $18,000. Nothing else is distributed. What are the results to your client?

A. No loss, and the inventory takes a basis of $30,000
B. Capital loss of $12,000, and the inventory takes a basis of $18,000
C. Ordinary loss of $12,000, and the inventory takes a basis of $18,000
D. Capital loss of $30,000, and the inventory takes a basis of zero

### Answer key
**Q29: B** — Correct: inventory takes no more than the partnership's basis in it [VERIFY: usc26_732 ((c))], and because only money and inventory were distributed, a loss is recognized for the basis left over, 20,000 + 18,000 = 38,000 and 50,000 - 38,000 = 12,000 [VERIFY: usc26_731 ((a)(2))]; the loss is treated as from the sale of the partnership interest, a capital loss. Why not the others: A pushes the leftover basis, 50,000 - 20,000 = 30,000, into the inventory, which is capped at the partnership's basis; C gets the amount right but treats the loss as ordinary; D ignores the inventory's carryover basis and deducts all basis not covered by cash.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-distributions -->

**Q30.** All of the following statements about partnership distributions are true **EXCEPT**:

A. A decrease in a partner's share of partnership liabilities is treated as a distribution of money
B. Marketable securities a partner did not contribute are generally treated as money at their value
C. The partnership recognizes no gain when it distributes appreciated property to a partner
D. A current distribution of land is taxed to the extent its value exceeds outside basis

### Answer key
**Q30: D** — Correct: in a current distribution a partner recognizes gain only when money exceeds outside basis; land is property, and its basis is instead capped at outside basis less money received [VERIFY: usc26_731 ((a)(1))] [VERIFY: usc26_732 ((a)(2))]. Why not the others: A is true, since a drop in a liability share is a deemed distribution of money; B is true, since marketable securities are generally treated as money at fair market value; C is true, since a partnership recognizes no gain or loss on distributing property.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-distributions -->

**Q31.** Your client's outside basis is $20,000. In a current distribution that does not end his interest, the partnership gives him $12,000 of cash and land with a partnership basis of $14,000 and a fair market value of $25,000. What is your client's basis in the land?

A. $8,000
B. $14,000
C. $20,000
D. $25,000

### Answer key
**Q31: A** — Correct: the land's basis is the partnership's basis, but not more than outside basis reduced by the money in the same distribution, 20,000 - 12,000 = 8,000 [VERIFY: usc26_732 ((a)(2))]. Why not the others: B uses the partnership's basis without applying the cap; C uses the full outside basis without first subtracting the cash; D uses fair market value, which plays no part in a distributee's basis.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-distributions -->

**Q32.** Your client's outside basis is $15,000. During 2026 she receives a cash distribution of $17,000, and her share of partnership liabilities drops by $6,000 because the partnership paid down a loan. What gain does she recognize?

A. $2,000
B. $6,000
C. $8,000
D. $23,000

### Answer key
**Q32: C** — Correct: the drop in her liability share is a deemed distribution of money [VERIFY: usc26_752 ((b))], so money received is 17,000 + 6,000 = 23,000, and gain is the excess over basis, 23,000 - 15,000 = 8,000 [VERIFY: usc26_731 ((a)(1))]. Why not the others: A counts only the cash, 17,000 - 15,000 = 2,000; B reports just the drop in the debt share; D treats all the money as gain without subtracting her basis.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-distributions -->

**Q33.** Four years ago one partner contributed land with a built-in gain to a partnership. If the partnership now distributes that land to a different partner, the contributing partner

A. has no tax result, because a partnership distribution is tax free to every partner
B. recognizes the built-in gain as if the land had been sold at its current value
C. recognizes gain only if the receiving partner sells the land within 2 years
D. must amend the return for the year the land was originally contributed

### Answer key
**Q33: B** — Correct: if the partnership hands contributed property to another partner within 7 years, the partner who contributed it is taxed on the built-in gain, measured as though the partnership had sold the land for its value on the distribution date [VERIFY: usc26_704 ((c)(1)(B))]. Why not the others: A ignores the 7-year rule for contributed property; C invents a resale test the rule does not contain; D reopens the contribution year, but the gain is recognized when the distribution happens.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.4 | TEACH: ch03-distributions -->

## Selling an interest, retirement, death and termination (1.6) {#ch03-dispositions}

**Selling an interest.** A partner who sells an interest recognizes gain or loss, and it is capital gain or loss, except as the hot-asset rule below provides [VERIFY: usc26_741]. Gain or loss is the amount realized minus outside basis. If the buyer takes over the seller's share of partnership liabilities, that relief is part of the amount realized [VERIFY: usc26_752 ((d))] [VERIFY: p541 (Sale, Exchange, or Other Transfer)]. Basis is figured as of the date of sale, after the seller's share of income or loss up to that date [VERIFY: p541 (When determined)].

Example: your client sells her one-quarter interest for $70,000 of cash. Her share of partnership debt is $20,000, so the amount realized is 70,000 + 20,000 = 90,000. Her outside basis, which includes the $20,000 of debt, is $65,000. Her gain is 90,000 - 65,000 = 25,000.

**Hot assets.** The part of the amount realized that is attributable to the partnership's unrealized receivables or inventory items is treated as received for property other than a capital asset, so it produces ordinary income [VERIFY: usc26_751 ((a))]. Unrealized receivables are rights to payment for goods or services not yet included in income under the partnership's accounting method, such as a cash-method firm's accounts receivable, and they also include potential depreciation recapture [VERIFY: usc26_751 ((c))]. Inventory items include stock in trade and other property that would not be a capital asset or section 1231 property if sold [VERIFY: usc26_751 ((d))]. Why: a partner should not turn the ordinary income built into receivables and inventory into capital gain just by selling the interest instead of waiting for the partnership to collect. To size the ordinary part, imagine the partnership sold every asset for its fair market value just before the sale and ask how much ordinary income that sale would have passed to the selling partner; the rest of the gain is capital [VERIFY: p541 (Determining gain or loss)].

**The partnership year when a partner leaves.** A partnership's tax year does not close because a partner dies, a new partner enters, or a partner sells or liquidates an interest [VERIFY: usc26_706 ((c)(1))]. It does close, but only for the partner, when that partner's **entire** interest ends, whether by sale, death, liquidation or otherwise [VERIFY: usc26_706 ((c)(2)(A))]. A partner who sells only part of an interest does not have a closing [VERIFY: usc26_706 ((c)(2)(B))].

**Retiring partners and deceased partners.** Payments by the partnership to a retiring partner, or to the successor of a deceased partner, for the entire interest fall into two groups [VERIFY: p541 (Liquidation at Partner's Retirement or Death)]:
- Payments for the partner's interest in **partnership property** are distributions, taxed under the distribution rules above.
- **Other payments** are treated as a distributive share of income if measured by partnership income, or as guaranteed payments if not. This group includes payments for a share of unrealized receivables and for goodwill (unless the agreement provides for a goodwill payment), but only when capital is not a material income-producing factor for the partnership and the departing partner was a general partner.

Until the interest is fully paid out, the retiring partner (or the deceased partner's successor) keeps partner status for tax purposes [VERIFY: p541 (Liquidation at Partner's Retirement or Death)]. Note that a partner's death does not by itself end the partnership.

**The section 754 election.** A partnership's basis in its assets is normally untouched when an interest changes hands. If the partnership files a section 754 election, it adjusts the basis of its property when it distributes property and when an interest is transferred by sale or exchange or on a partner's death. The election applies to all such distributions and transfers in the year filed and in all later years, and it may be revoked only as the regulations allow [VERIFY: usc26_754] [VERIFY: p541 (Partnership election to adjust basis of partnership property)]. Why it matters: a buyer who paid full value for an interest would otherwise share in gain the seller already paid tax on.

**Termination.** A partnership ends for tax purposes only when it stops all operations and none of its partners keeps any part of the business going as a partnership. Its tax year then ends on the day it finishes winding up, and the short-year Form 1065 is due on the 15th day of the third month after that day [VERIFY: p541 (Terminating a Partnership)]. Converting a partnership into an LLC taxed as a partnership does not terminate it, and the LLC keeps the partnership's taxpayer identification number [VERIFY: p541 (Conversion of partnership into LLC)].

### Practice set: dispositions (Q34-Q40)

**Q34.** Your client sells her entire interest in a cash-method service partnership for $75,000. Her outside basis at the date of sale is $45,000. A hypothetical sale of all partnership assets at fair market value just before her sale would have passed $12,000 of ordinary income from the firm's unrealized receivables through to her. How much of her gain is capital gain?

A. $12,000
B. $18,000
C. $30,000
D. $42,000

### Answer key
**Q34: B** — Correct: her total gain is 75,000 - 45,000 = 30,000 [VERIFY: usc26_741]; the part attributable to unrealized receivables is ordinary income [VERIFY: usc26_751 ((a))], so the capital gain is 30,000 - 12,000 = 18,000. Why not the others: A gives the ordinary-income portion instead of the capital portion; C treats the whole gain as capital, ignoring the hot-asset rule; D adds the receivables income on top of the full gain, 30,000 + 12,000 = 42,000, counting it twice.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.6 | TEACH: ch03-dispositions -->

**Q35.** When a partner sells his entire interest in a calendar-year partnership on June 30, 2026, the partnership's tax year

A. closes for that partner on the date of the sale but continues for the other partners
B. closes for every partner, and a short-year Form 1065 is required for all of them
C. continues for everyone, including the seller, until December 31, 2026
D. closes for that partner only if more than half of the total interests are sold

### Answer key
**Q35: A** — Correct: the partnership's year closes with respect to a partner whose entire interest terminates, by sale or otherwise [VERIFY: usc26_706 ((c)(2)(A))], while the sale of an interest does not close the year for the partnership as a whole [VERIFY: usc26_706 ((c)(1))]. Why not the others: B closes the year for everyone, which a sale of one interest does not do; C ignores the closing that applies to a partner who leaves entirely; D invents a majority-sale test that does not exist for this rule.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.6 | TEACH: ch03-dispositions -->

**Q36.** A general partner in a four-partner calendar-year partnership dies on May 10, 2026. The surviving partners continue the business. Which statement is correct?

A. The partnership terminates, and a final Form 1065 is due for the period ending May 10
B. The year closes on May 10 for the deceased partner, and the partnership goes on
C. The partnership's year closes for all partners on May 10, and a new partnership begins
D. The deceased partner's share for all of 2026 goes on the estate's first fiduciary return

### Answer key
**Q36: B** — Correct: a partner's death does not close the partnership's year, but the year closes with respect to the partner whose entire interest ends, including by death [VERIFY: usc26_706 ((c)(2)(A))]; the partnership continues because the remaining partners carry on the business [VERIFY: p541 (Terminating a Partnership)]. Why not the others: A treats the death as a termination although the business continues in partnership; C closes the year for everyone, which death does not do [VERIFY: usc26_706 ((c)(1))]; D sends the decedent's pre-death share to the estate, when the closing assigns it to the decedent's own final period.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.6 | TEACH: ch03-dispositions -->

**Q37.** A general partner retires from an accounting partnership in which capital is not a material income-producing factor. The partnership agreement says nothing about goodwill. The partnership pays the retiring partner for her share of the firm's unrealized receivables with fixed payments not measured by partnership income. How are those payments treated?

A. As distributions in exchange for her interest in partnership property
B. As guaranteed payments, which are ordinary income to her
C. As proceeds from the sale of a capital asset
D. As a tax-free return of her capital account

### Answer key
**Q37: B** — Correct: for a general partner in a partnership where capital is not a material income-producing factor, payments for unrealized receivables are not treated as made for partnership property; when they are not based on partnership income they are guaranteed payments, reported as ordinary income [VERIFY: p541 (Liquidation at Partner's Retirement or Death)]. Why not the others: A treats the receivables as partnership property, which the rule excludes in this setting; C gives the payments capital character although they replace ordinary income; D treats them as a return of capital, but receivables have no basis in a service firm's hands.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.6 | TEACH: ch03-dispositions -->

**Q38.** A partnership files a section 754 election with its 2026 return after one partner sells her interest. All of the following statements about the election are true **EXCEPT**:

A. It adjusts the basis of partnership property after a transfer of an interest
B. It also applies to distributions of property by the partnership
C. It applies to the year filed and to all later years until properly revoked
D. It applies only to the one transfer the partnership chooses to list with it

### Answer key
**Q38: D** — Correct: a section 754 election applies to all distributions of property and all transfers of interests in the year filed and every later year; the partnership cannot limit it to a single transaction [VERIFY: usc26_754]. Why not the others: A is true, since the election adjusts partnership property basis on a transfer of an interest; B is true, since it also covers distributions; C is true, since it continues for later years and may be revoked only as the regulations allow.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.6 | TEACH: ch03-dispositions -->

**Q39.** Your client sells her one-third interest in a partnership for $60,000 of cash. The partnership has total liabilities of $75,000, and her share is $25,000; the buyer takes over that share. What is your client's amount realized?

A. $35,000
B. $60,000
C. $85,000
D. $135,000

### Answer key
**Q39: C** — Correct: relief from her share of partnership liabilities is part of the amount realized [VERIFY: usc26_752 ((d))], so 60,000 + 25,000 = 85,000 [VERIFY: p541 (Sale, Exchange, or Other Transfer)]. Why not the others: A subtracts the debt instead of adding it, 60,000 - 25,000 = 35,000; B counts only the cash; D adds the partnership's total debt, 60,000 + 75,000 = 135,000, rather than her one-third share.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.6 | TEACH: ch03-dispositions -->

**Q40.** A calendar-year partnership sells its last assets and finishes winding up its affairs on August 20, 2026, and no partner continues any part of the business in a partnership. The partnership's final Form 1065 is due

A. by March 15, 2027, the regular date for a calendar-year return
B. by November 15, 2026, the 15th day of the 3rd month after termination
C. by September 20, 2026, one month after the date of termination
D. by December 31, 2026, the end of the partnership's normal tax year

### Answer key
**Q40: B** — Correct: the year of a terminated partnership closes on the day winding up is finished, and its short-year return is due on the 15th day of the third month after that day, which is November 15, 2026 [VERIFY: p541 (Terminating a Partnership)]. Why not the others: A keeps the calendar-year due date although the year ended early; C invents a one-month deadline; D treats December 31 as a due date, which is only where the normal year would have ended.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.6 | TEACH: ch03-dispositions -->

## Filing, penalties and the centralized audit regime (1.7) {#ch03-filing-audit}

**Who files.** Every partnership must file a return for each tax year showing its gross income, deductions and each partner's distributive share [VERIFY: usc26_6031 ((a))]. A partnership that has no income and pays or incurs no deductible expenses or creditable items for a year is not considered to be carrying on a business and does not have to file for that year [VERIFY: p541 (Partnership Return (Form 1065))]. A member must sign the return of an LLC taxed as a partnership [VERIFY: p541 (Partnership Return (Form 1065))]. Partnerships with more than 100 partners must file electronically [VERIFY: i1065 (Partnerships with more than 100 partners)].

**Schedules K-1.** The partnership must give each person who was a partner at any time during the year a Schedule K-1 no later than the date the partnership return is required to be filed [VERIFY: usc26_6031 ((b))] [VERIFY: i1065 (Schedule K-1 must be provided to each partner)].

**Due date and extension.** A domestic partnership files Form 1065 by the 15th day of the 3rd month after its tax year ends; for a calendar-year partnership that is March 15 [VERIFY: i1065 (When To File)]. A due date on a weekend or legal holiday moves to the next business day. For more time, the partnership files Form 7004 by the regular due date [VERIFY: i1065 (Extension of Time To File)]; check the Form 7004 instructions for the length of the extension. Example: a partnership whose year ends June 30, 2026 files by September 15, 2026.

**The late-filing penalty.** A partnership that files late (counting any extension) or files a return missing required information owes a penalty for every month the failure lasts, with a partial month counted as a full one, for at most 12 months, unless reasonable cause excuses it [VERIFY: usc26_6698 ((a))]. The monthly amount is a dollar figure multiplied by the number of persons who were partners at any time during the year, and it is assessed against the partnership [VERIFY: usc26_6698 ((b))]. For returns required to be filed in 2027 (which includes a calendar-year 2026 Form 1065), the dollar figure is $260 per partner per month [VERIFY: rp_2025_32 (§4.55)].

Example: a calendar-year partnership with 6 partners files its 2026 return 2 months and 5 days late with no extension and no reasonable cause. The 5 extra days count as a full month, so the failure lasts 3 months. The monthly penalty is 260 x 6 = 1,560, and the total is 1,560 x 3 = 4,680.

**The centralized audit regime.** Under the rules enacted by the Bipartisan Budget Act of 2015, for partnership tax years beginning after 2017, adjustments to partnership-related items are determined, and any resulting tax, penalty or addition to tax is assessed and collected, at the partnership level [VERIFY: usc26_6221 ((a))] [VERIFY: p541 (Bipartisan Budget Act of 2015 (BBA))]. Why: auditing one partnership return is simpler than chasing every partner.

**Electing out.** A partnership may elect out of the regime for a year if it is required to furnish 100 or fewer Schedules K-1 and every partner is an individual, a C corporation, a foreign entity that would be a C corporation if domestic, an S corporation, or the estate of a deceased partner [VERIFY: usc26_6221 ((b)(1))]. When an S corporation is a partner, the K-1s the S corporation must issue to its own shareholders count toward the 100 [VERIFY: p541 (Electing Out of the Centralized Partnership Audit Regime)]. A partnership with a partnership, a trust, a disregarded entity, a nominee or the estate of anyone other than a deceased partner among its partners cannot elect out. The election is made each year on a timely filed return (including extensions) on Schedule B-2, discloses each partner's name and taxpayer identification number, cannot be revoked without IRS consent, and the partnership must notify each partner within 30 days after making it [VERIFY: p541 (An annual election out of the centralized partnership audit regime)].

**The partnership representative.** A partnership in the regime must designate, on its Form 1065 for each year, a partnership representative: a partner or other person with a substantial presence in the United States. The representative has the sole authority to act for the partnership under the regime, and the partnership and all its partners are bound by the representative's actions. If the representative is an entity, the partnership must also appoint a designated individual, who also needs a substantial presence in the United States [VERIFY: i1065 (Designated Partnership Representative (PR))].

**Correcting a filed return.** A partnership in the regime does not file an ordinary amended return. To change a partnership-related item it files an administrative adjustment request (AAR), electronically on Form 8082 with a Form 1065 or on Form 1065-X [VERIFY: p541 (Administrative Adjustment Request)].

**Partnership debt discharge.** When a partnership's debt is canceled, the income is included in the partners' distributive shares, and the exclusions for bankruptcy, insolvency and other relief are applied at the partner level [VERIFY: usc26_108 ((d)(6))]. So the insolvency exclusion turns on each partner's own insolvency, not the partnership's. The election to reduce basis of depreciable property in place of excluding the income is made by each partner separately [VERIFY: usc26_703 ((b))].

### Practice set: filing and audits (Q41-Q50)

**Q41.** A partnership required to file Form 1065 must furnish each partner's Schedule K-1

A. by January 31 of the year after the partnership's tax year ends
B. within 30 days after the partner asks for it in writing
C. only after the IRS has accepted the partnership's return
D. no later than the date the partnership return is due

### Answer key
**Q41: D** — Correct: each person who was a partner during the year must receive the Schedule K-1 information on or before the day the partnership return is required to be filed [VERIFY: usc26_6031 ((b))]. Why not the others: A borrows the January 31 deadline used for other information returns; B makes the duty depend on a request, which the rule does not; C ties the deadline to IRS acceptance rather than to the return's due date.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.7 | TEACH: ch03-filing-audit -->

**Q42.** A calendar-year partnership had 4 partners throughout 2026. It filed no extension and filed its 2026 Form 1065 three months and ten days after the due date. It has no reasonable cause. What is the late-filing penalty?

A. $1,040
B. $3,120
C. $4,160
D. $12,480

### Answer key
**Q42: C** — Correct: for a return due in 2027 the figure is $260 per partner per month [VERIFY: rp_2025_32 (§4.55)], and a part of a month counts as a month, so the failure lasts 4 months [VERIFY: usc26_6698 ((a))]; 260 x 4 = 1,040 per month and 1,040 x 4 = 4,160. Why not the others: A charges a single month; B drops the partial fourth month, 1,040 x 3 = 3,120; D charges the 12-month maximum, 1,040 x 12 = 12,480, although the failure ran only 4 months.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.7 | TEACH: ch03-filing-audit -->

**Q43.** A partnership that issues 30 Schedules K-1 for 2026 wants to elect out of the centralized partnership audit regime. All of the following kinds of partners permit the election **EXCEPT**:

A. An individual who is a U.S. citizen
B. A C corporation
C. The estate of a deceased partner
D. A trust holding the interest

### Answer key
**Q43: D** — Correct: the election out is available only if every partner is an individual, a C corporation, an eligible foreign entity, an S corporation or the estate of a deceased partner, so a trust partner bars it [VERIFY: usc26_6221 ((b)(1))]. Why not the others: A is an individual, an eligible partner; B is a C corporation, also eligible; C is the estate of a deceased partner, which the list specifically includes.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.7 | TEACH: ch03-filing-audit -->

**Q44.** A domestic partnership has a tax year that ends June 30, 2026. Without an extension, its Form 1065 for that year is due

A. July 15, 2026
B. August 15, 2026
C. September 15, 2026
D. October 15, 2026

### Answer key
**Q44: C** — Correct: a domestic partnership files by the 15th day of the 3rd month after its tax year ends, and the 3rd month after June is September [VERIFY: i1065 (When To File)]. Why not the others: A counts only one month; B counts two months; D counts four months, which is not the partnership rule.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.7 | TEACH: ch03-filing-audit -->

**Q45.** A calendar-year partnership needs more time to file its 2026 return. What must it do to get an extension?

A. Send each partner a written notice of the extension by March 15
B. File Form 7004 by the return's regular due date
C. File Form 7004 by the extended due date it wants to use
D. Pay an estimated income tax equal to its prior-year liability

### Answer key
**Q45: B** — Correct: a partnership requests an extension by filing Form 7004 no later than the regular due date of its return [VERIFY: i1065 (Extension of Time To File)]. Why not the others: A substitutes notice to partners, which does not extend the filing date; C files the request too late, since it is due by the original due date; D invents a payment requirement, but a partnership owes no income tax to pay.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.7 | TEACH: ch03-filing-audit -->

**Q46.** A partnership has 40 partners who are individuals and one partner that is an S corporation with 70 shareholders. The S corporation's year ends with the partnership's year. Can the partnership elect out of the centralized audit regime for 2026?

A. No, because the S corporation's 70 shareholder statements count too
B. Yes, because it issues only 41 Schedules K-1 of its own
C. Yes, because an S corporation is an eligible partner regardless of its size
D. No, because no partnership with an S corporation partner may elect out

### Answer key
**Q46: A** — Correct: the 100-statement test counts the partnership's own Schedules K-1 plus the K-1s any S corporation partner must issue to its shareholders, which here is well over 100 [VERIFY: usc26_6221 ((b)(1))] [VERIFY: p541 (Electing Out of the Centralized Partnership Audit Regime)]. Why not the others: B counts only the partnership's own statements; C treats S corporation status as enough without applying the shareholder count; D bars all partnerships with an S corporation partner, but such a partner is eligible when the count stays at 100 or fewer.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.7 | TEACH: ch03-filing-audit -->

**Q47.** A partnership subject to the centralized audit regime designates a corporation as its partnership representative. What else must the partnership do?

A. Have every partner sign a consent to the designation
B. Name a partner who owns more than 50 percent of the capital
C. Obtain IRS approval of the corporation before the return is filed
D. Appoint an individual with a substantial U.S. presence to act for it

### Answer key
**Q47: D** — Correct: an entity serving as partnership representative needs a designated individual named by the partnership to act for it, and that person must also have a substantial presence in the United States [VERIFY: i1065 (Designated Partnership Representative (PR))]. Why not the others: A adds a consent requirement, but the partners are bound by the representative without signing anything; B invents an ownership test, since the representative need not even be a partner; C requires advance IRS approval, which the designation on Form 1065 does not need.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.7 | TEACH: ch03-filing-audit -->

**Q48.** A partnership subject to the centralized audit regime discovers an error in its filed 2025 return. To change a partnership-related item, the partnership files

A. an amended Form 1065 marked "amended" and new Schedules K-1
B. amended individual returns for each partner instead of a partnership filing
C. Form 7004, which reopens the return for corrections
D. an administrative adjustment request, such as Form 1065-X

### Answer key
**Q48: D** — Correct: a partnership in the centralized regime does not file an ordinary amended return; it files an administrative adjustment request, electronically on Form 8082 with a Form 1065 or on Form 1065-X [VERIFY: p541 (Administrative Adjustment Request)]. Why not the others: A describes the ordinary amended return the regime replaces; B shifts the filing to the partners, which is not the partnership's correction method; C confuses the extension form with a correction.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.7 | TEACH: ch03-filing-audit -->

**Q49.** A lender cancels $90,000 of a partnership's debt in 2026. The partnership was insolvent at the time, but your client, a one-third partner, was solvent. How is your client's share of the canceled debt treated?

A. It is included in her income, because the insolvency test is applied to her
B. It is excluded, because the partnership was insolvent when the debt was canceled
C. It is excluded only if the partnership elects to reduce the basis of its assets
D. It is taxed to the partnership itself, which pays the tax on the canceled debt

### Answer key
**Q49: A** — Correct: for a partnership, the debt discharge exclusions, including insolvency, are applied at the partner level, so a solvent partner includes her share [VERIFY: usc26_108 ((d)(6))]. Why not the others: B applies the insolvency test to the partnership, which the rule does not do; C has the partnership make an election that each partner makes separately [VERIFY: usc26_703 ((b))]; D taxes the partnership, which owes no income tax.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.7 | TEACH: ch03-filing-audit -->

**Q50.** A partnership with 12 individual partners elects out of the centralized audit regime on its timely filed 2026 return. Which further step does the election require?

A. Filing a separate election statement with the IRS before the year begins
B. Obtaining written consent from every partner before the return is filed
C. Notifying each partner of the election within 30 days after making it
D. Renewing the election only once every three years

### Answer key
**Q50: C** — Correct: after electing out, the partnership has 30 days to tell every partner about the election [VERIFY: p541 (An annual election out of the centralized partnership audit regime)]. Why not the others: A puts the election in advance, but it is made with the timely filed return for the year [VERIFY: usc26_6221 ((b)(1))]; B adds a consent requirement the rules do not impose; D treats it as a multi-year election, but it is made annually.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.7 | TEACH: ch03-filing-audit -->
