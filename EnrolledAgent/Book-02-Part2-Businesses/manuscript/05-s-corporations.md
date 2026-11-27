# Chapter 5: S Corporations

<!-- drafting-notes: Domain d1, 36 items, all outline code 1.11 (PLAN.md sections 3-4). Drafted 2026-11-24 per WRITER-BRIEF.md. Sections: eligibility (Q1-Q7), election and filing (Q8-Q13), corporate-level computation and pass-through (Q14-Q19), shareholder stock and loan basis (Q20-Q27), distributions and the AAA (Q28-Q31), revocation, termination, entity-level taxes, debt discharge and the late-filing penalty (Q32-Q36). Formats: 22 direct, 9 incomplete sentence, 5 EXCEPT. Rules from the Code as cached (usc26_1361, 1362, 1363, 1366, 1367, 1368, 1374, 1375, 108, 11, 61, 162, 6699); the only 2026 dollar figure is the section 6699 late-filing amount from rp_2025_32 section 4.56 (returns required to be filed in 2027). Prior-year sources (i1120s 2025, p538, p551) supply rules only, never a number. GAP rows not keyed: none needed. The regulation that orders nondeductible expenses ahead of losses in the basis computation is not cached, so no item turns on that ordering. Figure F3 (stock and loan basis order) was drawn by figures/build_svgs.py and placed in ch05-shareholder-basis on 2026-11-24. No fictional personal names are used; clients are described by role. -->

Chapter 4 covered the regular C corporation, which pays its own tax at a flat rate and taxes its owners again when it pays dividends. An S corporation is a corporation that has chosen to be taxed in a different way. It keeps its state-law corporate shell, its limited liability and its shares, but for federal income tax purposes most of its income, losses, deductions and credits pass through to its shareholders, much as a partnership's items pass through to its partners. This chapter follows an S corporation through its life: who may own one, how the election is made, how the return is computed, how each shareholder tracks basis in stock and in loans, how distributions are taxed, and how the status ends. Along the way you meet the few taxes an S corporation can still owe at the entity level. The exam expects you to work all of it for tax year 2026.

## Who can be an S corporation (1.11) {#ch05-eligibility}

Only a **small business corporation** can elect S status. Despite the name, there is no size test based on income or assets. The Code defines the term by who owns the stock and what kind of stock it is [VERIFY: usc26_1361 ((b)(1))]. A small business corporation is a domestic corporation that is not an ineligible corporation and that meets four ownership and stock tests.

**Test 1: no more than 100 shareholders.** The corporation may not have more than 100 shareholders [VERIFY: usc26_1361 ((b)(1)(A))]. Two counting rules make the limit easier to meet:

- A husband and wife (and their estates) count as one shareholder, even when each spouse holds shares in a separate name [VERIFY: usc26_1361 ((c)(1)(A)(i))].
- Every **member of a family**, plus their estates, counts as one shareholder [VERIFY: usc26_1361 ((c)(1)(A)(ii))]. A family is a common ancestor, every lineal descendant of that ancestor, and the spouse or former spouse of the ancestor or of any of those descendants [VERIFY: usc26_1361 ((c)(1)(B)(i))]. The ancestor may sit no further back than 6 generations above the youngest shareholders, measured on the test date [VERIFY: usc26_1361 ((c)(1)(B)(ii))]. Adopted children, children placed for adoption and eligible foster children count as children by blood [VERIFY: usc26_1361 ((c)(1)(C))].

Example: your client's corporation has 91 unrelated individual shareholders. A grandfather, his daughter, her husband and three grandchildren also own shares. That family of six is one shareholder, so the count is 91 + 1 = 92, and the corporation is within the limit. The family rule is why a growing family business rarely trips the 100-shareholder test.

**Test 2: only permitted kinds of shareholders.** Every shareholder must be an individual, an estate, one of the trusts the Code permits, or a qualified exempt organization [VERIFY: usc26_1361 ((b)(1)(B))]. That list leaves out partnerships and corporations. The permitted trusts include a trust treated as wholly owned by a U.S. citizen or resident (a grantor trust), and an electing small business trust [VERIFY: usc26_1361 ((c)(2)(A))]. Two trusts get only a limited stay: a former grantor trust may hold the stock for the 2-year period that begins when the deemed owner dies, and a trust that receives stock under a will may hold it for the 2-year period that begins when the stock is transferred to it [VERIFY: usc26_1361 ((c)(2)(A)(ii)-(iii))]. After that window the trust needs another route, such as becoming an electing small business trust, or the election is at risk. A charity described in section 501(c)(3) that is exempt from tax, and a qualified retirement plan trust described in section 401(a), may also hold shares [VERIFY: usc26_1361 ((c)(6))].

**Test 3: no nonresident alien shareholders.** A single nonresident alien shareholder disqualifies the corporation [VERIFY: usc26_1361 ((b)(1)(C))].

**Test 4: one class of stock.** The corporation may not have more than one class of stock [VERIFY: usc26_1361 ((b)(1)(D))]. The test looks at economic rights. Differences in voting rights among common shares do not create a second class, so voting and nonvoting common stock is fine [VERIFY: usc26_1361 ((c)(4))]. **Straight debt** is also not a second class of stock: a written, unconditional promise to pay a sum certain, with an interest rate and payment dates that do not depend on profits or on the borrower's discretion, that cannot be converted into stock, and whose lender is an estate, a permitted trust, a regular commercial lender, or an individual who is not a nonresident alien [VERIFY: usc26_1361 ((c)(5))].

**Ineligible corporations.** Three kinds of domestic corporations can never be small business corporations, whoever owns them: a financial institution that uses the reserve method for bad debts, an insurance company taxed under subchapter L, and a DISC or former DISC [VERIFY: usc26_1361 ((b)(2))].

**Subsidiaries.** An S corporation may own all of the stock of a domestic corporation that is not ineligible and elect to treat it as a **qualified subchapter S subsidiary** (QSub) [VERIFY: usc26_1361 ((b)(3)(B))]. A QSub is not treated as a separate corporation. Everything it owns, owes, earns and deducts is treated as belonging to the parent S corporation [VERIFY: usc26_1361 ((b)(3)(A))]. So the parent reports everything on its single return, and there is no separate return or second layer of tax for the subsidiary.

### Practice set: eligibility (Q1-Q7)

**Q1.** Your client's corporation plans to elect S status. Which proposed shareholder would make it ineligible?

A. The estate of a shareholder who died during the year
B. A trust treated as wholly owned by a U.S. citizen grantor
C. A general partnership owned by two U.S. citizens
D. A charity described in section 501(c)(3) that is exempt from tax

### Answer key
**Q1: C** — Correct: a shareholder that is not an individual is allowed only if it is an estate, a permitted trust or a qualified exempt organization, and a partnership is none of these [VERIFY: usc26_1361 ((b)(1)(B))]. Why not the others: A overlooks that an estate is expressly allowed as a shareholder; B overlooks that a grantor trust owned by a U.S. citizen is a permitted trust; D overlooks that an exempt section 501(c)(3) organization is a permitted shareholder.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-eligibility -->

**Q2.** For the 100-shareholder limit, a married couple who each hold shares of the same S corporation in their own separate names are counted as

A. two shareholders, because each spouse holds the shares in a separate name
B. one shareholder
C. two shareholders unless they file a joint income tax return for the year
D. one shareholder, but only when they hold the shares as joint tenants

### Answer key
**Q2: B** — Correct: a husband and wife (and their estates) are treated as one shareholder for the 100-shareholder count, however the shares are titled [VERIFY: usc26_1361 ((c)(1)(A)(i))]. Why not the others: A counts by the name on the certificate, which the spousal rule overrides; C ties the count to the couple's filing status, a condition the rule does not contain; D adds a joint-tenancy requirement the rule does not impose.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-eligibility -->

**Q3.** A corporation has 96 unrelated individual shareholders who are U.S. citizens. Also owning shares are a grandmother, her two sons, the wife of one son, and four grandchildren (the sons' children). No one has made any trust or other election. How many shareholders does the corporation have for the 100-shareholder limit?

A. 97
B. 99
C. 103
D. 104

### Answer key
**Q3: A** — Correct: the grandmother is the common ancestor, and her sons, grandchildren and a son's spouse are all members of her family, so the eight family members count as one shareholder [VERIFY: usc26_1361 ((c)(1)(B)(i))], giving 96 + 1 = 97. Why not the others: B counts one shareholder per generation, 96 + 3 = 99, which the family rule does not do; C treats only the married son and his wife as one, 96 + 7 = 103, and ignores the wider family rule; D counts every person separately, 96 + 8 = 104.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-eligibility -->

**Q4.** A corporation issues voting common shares to its founders and nonvoting common shares to its employees; every share has identical rights to distributions and liquidation proceeds. For the S corporation stock test, the corporation is treated as having

A. two classes of stock, so it cannot elect S status
B. two classes of stock unless the employees are related to the founders
C. one class of stock only if the nonvoting shares are under 20 percent of the total
D. one class of stock

### Answer key
**Q4: D** — Correct: differences in voting rights among shares of common stock do not by themselves create a second class of stock [VERIFY: usc26_1361 ((c)(4))]. Why not the others: A treats the voting difference as a second class, which the Code expressly disregards; B invents a family-relationship condition; C invents a percentage cap that does not appear in the rule.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-eligibility -->

**Q5.** All of the following would keep a domestic corporation from being a small business corporation that may elect S status **EXCEPT**:

A. Owing straight debt at a fixed rate to a U.S. citizen
B. A single shareholder who is a nonresident alien
C. Being an insurance company that is taxed under subchapter L
D. Having a C corporation among its shareholders

### Answer key
**Q5: A** — Correct: straight debt, a fixed-rate unconditional note that is not convertible and is held by an individual who is not a nonresident alien, is not treated as a second class of stock [VERIFY: usc26_1361 ((c)(5))]. Why not the others: B is disqualifying because no shareholder may be a nonresident alien; C is disqualifying because an insurance company taxed under subchapter L is an ineligible corporation; D is disqualifying because a corporation is not a permitted kind of shareholder.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-eligibility -->

**Q6.** Your client's S corporation owns all of the stock of a domestic operating company that is not an ineligible corporation, and it makes the election to treat that company as a qualified subchapter S subsidiary. How are the subsidiary's items handled?

A. The subsidiary files its own Form 1120-S and issues its own K-1s
B. Its assets, liabilities and items are treated as the parent S corporation's own
C. The subsidiary files Form 1120 and pays the corporate tax on its income
D. Its income passes to the parent's shareholders on separate K-1s issued by the subsidiary

### Answer key
**Q6: B** — Correct: a qualified subchapter S subsidiary is not treated as a separate corporation, and all of its assets, liabilities and items are treated as those of the parent S corporation [VERIFY: usc26_1361 ((b)(3)(A))]. Why not the others: A treats the subsidiary as a separate S corporation, which the election prevents; C taxes it as a C corporation, ignoring the election; D keeps the subsidiary as a separate reporting entity when its items belong on the parent's return.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-eligibility -->

**Q7.** A shareholder of an S corporation leaves her shares to a trust under her will. The trust is not a grantor trust and makes no other trust election. For how long may the trust hold the shares without endangering the S election, counted from the day the stock is transferred to it?

A. 2 years
B. 4 years
C. 5 years
D. 6 years

### Answer key
**Q7: A** — Correct: a trust that receives stock under the terms of a will may hold the shares for 2 years, counted from the day the stock passes to it [VERIFY: usc26_1361 ((c)(2)(A)(ii)-(iii))]. Why not the others: B uses a period the Code does not set for this trust; C borrows the 5-year waiting period that applies to a new election after a termination; D borrows the 6-generation limit from the family rule.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-eligibility -->

## Making the election and filing the return (1.11) {#ch05-election}

A small business corporation becomes an S corporation by filing **Form 2553**, Election by a Small Business Corporation [VERIFY: i1120s (Who Must File)].

**Consent.** The election is valid only if every person who is a shareholder on the day the election is made consents to it [VERIFY: usc26_1362 ((a)(2))]. One holdout blocks it.

**Timing.** For a given tax year, the election may be made at any time during the year before, or during the year itself on or before the 15th day of its 3rd month [VERIFY: usc26_1362 ((b)(1))]. For a calendar-year corporation that is March 15. For a corporation whose tax year begins July 1, the 3rd month is September, so the deadline is September 15. Three timing traps follow:

- **Too late for this year.** An election made after the 15th day of the 3rd month (and by the same day of the following year) is treated as made for the following tax year [VERIFY: usc26_1362 ((b)(3))]. A calendar-year corporation that files in May therefore starts its S status the next January 1.
- **A bad early-year day.** Even when the election is made within the first 2½ months, it is pushed to the following tax year if, on any earlier day of the year, the corporation did not meet the small business corporation tests, or someone who held stock earlier in the year and before the election did not consent [VERIFY: usc26_1362 ((b)(2))]. That is why a shareholder who sold out in January must still sign if the election is to reach back to January 1.
- **Relief for a late election.** If the election is late, or was never made, and the IRS finds reasonable cause for the failure, it may treat the election as timely for the year [VERIFY: usc26_1362 ((b)(5))]. The Form 2553 instructions describe the relief procedure.

Once effective, the election stays in force for that year and every later year until it is terminated [VERIFY: usc26_1362 ((c))]. It is not renewed each year.

**Tax year.** An S corporation must use a permitted tax year: the calendar year, a year elected under section 444, a 52-53-week year tied to one of those, or another year for which it shows a business purpose [VERIFY: p538 (S Corporation)]. A corporation that is electing S status and prefers a fiscal year asks for it on Form 2553, not on Form 1128 [VERIFY: p538 (S Corporation)]; confirm the procedure in the current Form 2553 instructions.

**The return.** The S corporation files **Form 1120-S** on or before day 15 of the third month after its year closes [VERIFY: i1120s (When To File)]. For a calendar-year 2026 return that is March 15, 2027, a Monday. Form 7004 asks for an automatic filing extension, and it has to be filed by the regular due date [VERIFY: i1120s (Extension of Time To File)]. Check the 2026 Form 1120-S instructions for the due date and the extension period before you rely on them. Each shareholder receives a Schedule K-1 (Form 1120-S) showing that shareholder's share of the corporation's items.

### Practice set: election and filing (Q8-Q13)

**Q8.** A corporation uses a fiscal tax year that begins July 1. It wants S status for its tax year beginning July 1, 2027, and every shareholder will consent. Absent any relief, what is the last day it can file Form 2553 for that year?

A. August 15, 2027
B. September 15, 2027
C. October 15, 2027
D. June 30, 2028

### Answer key
**Q8: B** — Correct: an election for a tax year may be made during that year on or before the 15th day of its 3rd month [VERIFY: usc26_1362 ((b)(1))], and for a year beginning July 1 the 3rd month is September, so the deadline is September 15, 2027. Why not the others: A counts only to the 2nd month; C counts to the 4th month, which is the C corporation filing pattern rather than the election window; D treats any day of the tax year, through its last day, as timely.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-election -->

**Q9.** A calendar-year corporation files Form 2553 on March 1, 2027, asking for S status beginning January 1, 2027. Every current shareholder signs. A former shareholder who sold all her shares on January 20, 2027 did not consent. The corporation met every eligibility test all year. What is the effect of the election?

A. It is valid for 2027 because only shareholders on the day of the election must consent
B. It is void, and the corporation must file a new Form 2553 to elect at all
C. It is valid for 2027 once the former shareholder reports her share of income
D. It is treated as made for 2028

### Answer key
**Q9: D** — Correct: when an election is made within the first 2½ months but a person who held stock earlier in that year, before the election, did not consent, the election is treated as made for the following tax year [VERIFY: usc26_1362 ((b)(2))]. Why not the others: A applies only the day-of-election consent rule and misses the earlier-holder rule that controls retroactive elections; B treats the defect as voiding the election when the Code only pushes it to the next year; C invents a cure through income reporting that the Code does not provide.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-election -->

**Q10.** All of the following statements about an S election made on Form 2553 are true **EXCEPT**:

A. Every person who is a shareholder on the day the election is made must consent to it
B. The corporation must file a new Form 2553 each year to keep its S status
C. The IRS may treat a late election as timely when there was reasonable cause for the delay
D. An election made after the 2½-month window is treated as made for the following tax year

### Answer key
**Q10: B** — Correct: this statement is false, because an election stays in effect for the year it is made for and all later years until it is terminated [VERIFY: usc26_1362 ((c))]. Why not the others: A is true because the consent of every shareholder on the election day is required; C is true because the IRS may treat a late election as timely for reasonable cause; D is true because a late election in the year is pushed to the next tax year.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-election -->

**Q11.** A newly formed corporation is electing S status and wants a fiscal year instead of the calendar year. On which form does it ask for that tax year?

A. Form 1128
B. Form 2553
C. Form 7004
D. A request for a private letter ruling

### Answer key
**Q11: B** — Correct: a corporation electing S status that wants a non-calendar tax year requests it on Form 2553, the same form that makes the election [VERIFY: p538 (S Corporation)]. Why not the others: A is the general application to adopt or change a tax year, which the electing S corporation does not use; C is the form for an automatic filing extension; D is not the route, because the electing corporation requests its tax year on the election form itself.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-election -->

**Q12.** A calendar-year corporation that has always been eligible files Form 2553, with every shareholder's consent, on May 3, 2027. It does not ask for late-election relief. The election is treated as made for

A. tax year 2027, effective retroactively to January 1, 2027
B. tax year 2027, effective from May 3, 2027
C. no tax year until the corporation files a new election
D. tax year 2028

### Answer key
**Q12: D** — Correct: an election made after the 15th day of the 3rd month of the year, and no later than that day of the next year, is treated as made for the following tax year [VERIFY: usc26_1362 ((b)(3))]. Why not the others: A ignores that the 2½-month window had closed; B invents a mid-year start date the Code does not allow for a late election; C treats the election as void when the Code carries it forward to the next year.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-election -->

**Q13.** A calendar-year S corporation does not file an extension. By what date must it file its Form 1120-S for tax year 2026?

A. January 31, 2027
B. March 15, 2027
C. April 15, 2027
D. June 15, 2027

### Answer key
**Q13: B** — Correct: an S corporation's return is due on day 15 of the third month following its year end [VERIFY: i1120s (When To File)], which is March 15, 2027 for a calendar 2026 year. Why not the others: A uses the January deadline that applies to furnishing wage statements, not to the corporation's own return; C uses the 4th-month date that applies to a calendar-year C corporation; D uses a corporate estimated-tax installment date rather than a return due date.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-election -->

## How the S corporation computes and passes through its items (1.11) {#ch05-pass-through}

**No corporate income tax, as a rule.** An S corporation generally does not pay the income taxes of chapter 1 [VERIFY: usc26_1363 ((a))]. The exceptions are the built-in gains tax and the excess passive income tax, covered at the end of this chapter, plus the LIFO recapture described below.

**Taxable income is figured like an individual's, with changes.** The corporation computes its taxable income the way an individual would, except that items needing separate treatment are stated separately, the deductions a partnership may not take are also denied to the S corporation, and the amortization of organizational expenditures under section 248 is allowed [VERIFY: usc26_1363 ((b))]. The denied deductions are the same list partnerships face: personal exemptions, foreign taxes claimed as a deduction, charitable contributions, the net operating loss deduction, the additional itemized deductions for individuals, and oil and gas depletion [VERIFY: usc26_703 ((a)(2))]. Charitable gifts therefore do not reduce the corporation's ordinary income; they go to the shareholders as a separately stated item, and each shareholder applies the individual limits.

**Separately stated versus nonseparately computed.** Each shareholder takes into account a pro rata share of two kinds of amounts [VERIFY: usc26_1366 ((a)(1))]:

- **Separately stated items**: any income item (tax-exempt income counts), loss, deduction or credit that could change some shareholder's tax if handled on its own. Common examples on Schedule K are net capital gains and losses, section 1231 gains and losses, interest and dividend income, rental real estate income, charitable contributions and the section 179 deduction [VERIFY: i1120s (Schedule K and Schedule K-1)].
- **Nonseparately computed income or loss** (ordinary business income on the K-1): gross income minus allowable deductions, leaving out every separately stated item [VERIFY: usc26_1366 ((a)(2))].

The character of each item passes through as if the shareholder had realized it directly from the corporation's source [VERIFY: usc26_1366 ((b))]. A long-term capital gain stays a long-term capital gain; municipal bond interest stays tax-exempt.

Example: your client's S corporation, which was never a C corporation, has 2026 gross receipts of $900,000, cost of goods sold of $400,000, salaries of $250,000 (including a reasonable salary to its owner), rent of $40,000, a $10,000 charitable contribution, a $15,000 long-term capital gain, and a $5,000 fine paid to a state agency. Ordinary business income is 900,000 - 400,000 = 500,000, then 500,000 - 250,000 = 250,000, then 250,000 - 40,000 = 210,000. The charitable gift and the capital gain are separately stated. The fine is not deductible at all, because fines paid to a government for violating a law are disallowed [VERIFY: usc26_162 ((f)(1))]; it is a nondeductible expense that still reduces the shareholders' stock basis, as the next section explains.

**Pro rata share when ownership changes.** As the Form 1120-S instructions describe it (check the current edition), each shareholder's share is generally figured day by day: the corporation's item is spread equally over the days of its year, and each shareholder takes the shares owned on each day [VERIFY: i1120s (Item G)]. If an S corporation earns $146,000 of ordinary income in 2026 (365 days) and a shareholder owned 40 percent for the first 73 days and then sold, the daily amount is 146,000 / 365 = 400, the amount for her days is 400 x 73 = 29,200, and her share is 29,200 x 0.4 = 11,680.

**Who makes the elections.** Elections that affect how the corporation's items are computed, such as the accounting method, depreciation methods or the section 179 election, are made by the corporation [VERIFY: usc26_1363 ((c)(1))]. Two elections are made by each shareholder separately: the election for mining exploration expenditures and the choice to take a credit for foreign taxes under section 901 [VERIFY: usc26_1363 ((c)(2))].

**Reasonable compensation.** A shareholder who works for the corporation as an officer is an employee. Under the Form 1120-S instructions (check the current edition), whatever the payments to that officer are called, they count as wages up to the amount that is reasonable pay for the work [VERIFY: i1120s (Line 7. Compensation of Officers)]. The wages are deductible by the corporation and subject to employment taxes. Paying an active owner only distributions does not avoid wage treatment.

**LIFO recapture.** A C corporation that used the LIFO inventory method in its last C year before the S election must include in that last C year's income the amount by which its inventory valued under FIFO exceeds its LIFO value [VERIFY: usc26_1363 ((d)(1), (d)(3))]. The extra tax is paid in 4 equal installments [VERIFY: usc26_1363 ((d)(2)(A))].

### Practice set: computing and passing through items (Q14-Q19)

**Q14.** All of the following are reported to S corporation shareholders as separately stated items **EXCEPT**:

A. Charitable contributions the corporation made in cash
B. A net long-term capital gain from selling investment land
C. Salaries paid to employees who own no stock
D. A section 179 expense deduction the corporation elected

### Answer key
**Q14: C** — Correct: salaries paid to employees who are not shareholders are ordinary deductions that enter the nonseparately computed income or loss [VERIFY: usc26_1366 ((a)(2))]. Why not the others: A is separately stated because the corporation may not deduct charitable contributions itself; B is separately stated because a capital gain's treatment can change a shareholder's tax; D is separately stated because the section 179 deduction is reported to shareholders on its own Schedule K line.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-pass-through -->

**Q15.** An S corporation that was never a C corporation reports for 2026: gross receipts $760,000, cost of goods sold $310,000, salaries $220,000 (including reasonable pay to its sole shareholder), rent $36,000, a cash charitable contribution $8,000, a long-term capital gain $12,000, and a $3,000 penalty paid to a state agency for a safety violation. What is its ordinary business income (nonseparately computed income)?

A. $183,000
B. $186,000
C. $191,000
D. $194,000

### Answer key
**Q15: D** — Correct: ordinary income leaves out separately stated items and nondeductible fines, so 760,000 - 310,000 = 450,000, then 450,000 - 220,000 = 230,000, then 230,000 - 36,000 = 194,000 [VERIFY: usc26_1366 ((a)(2))]; the charitable gift and the capital gain are separately stated, and the penalty is not deductible [VERIFY: usc26_162 ((f)(1))]. Why not the others: A subtracts both the charitable gift and the penalty, 194,000 - 8,000 = 186,000 and 186,000 - 3,000 = 183,000; B subtracts the charitable gift, 194,000 - 8,000 = 186,000, which belongs on the K-1 instead; C subtracts the nondeductible penalty, 194,000 - 3,000 = 191,000.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-pass-through -->

**Q16.** A calendar-year S corporation has 2026 ordinary business income of $219,000. The year has 365 days. A shareholder owned 40 percent of the stock for the first 73 days of the year and then sold all of it. The corporation makes no election to close its books. What is the selling shareholder's share of the ordinary income?

A. $17,520
B. $43,800
C. $70,080
D. $87,600

### Answer key
**Q16: A** — Correct: the income is spread per day, 219,000 / 365 = 600, the amount for the days she held stock is 600 x 73 = 43,800, and her 40 percent share of that is 43,800 x 0.4 = 17,520 [VERIFY: i1120s (Item G)]. Why not the others: B stops at the income for her days and forgets to apply her 40 percent ownership; C applies 40 percent to the days after she sold, 600 x 292 = 175,200 and 175,200 x 0.4 = 70,080; D gives her 40 percent of the full year, 219,000 x 0.4 = 87,600, ignoring the sale.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-pass-through -->

**Q17.** When an S corporation pays the shareholder who runs it as its officer only distributions and no salary, those payments

A. escape employment taxes because a shareholder cannot be an employee of the corporation
B. create a second class of stock that ends the S election
C. count as wages up to the amount that is reasonable pay for the services
D. become deductible by the corporation as pay but still reduce the AAA as distributions

### Answer key
**Q17: C** — Correct: whatever they are called, payments to an officer count as wages up to the amount that is reasonable pay for the officer's work [VERIFY: i1120s (Line 7. Compensation of Officers)]. Why not the others: A wrongly assumes an owner who works as an officer cannot be an employee; B confuses pay practices with the one-class-of-stock test, which looks at share rights; D mixes the two treatments, making a distribution deductible while still treating it as a distribution.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-pass-through -->

**Q18.** Which of the following elections is made by each shareholder separately rather than by the S corporation?

A. The corporation's overall method of accounting
B. The election to expense property under section 179
C. Taking a credit for taxes paid to a foreign country
D. The depreciation method for the corporation's equipment

### Answer key
**Q18: C** — Correct: the choice to credit foreign taxes under section 901 is one of the two elections each shareholder makes separately [VERIFY: usc26_1363 ((c)(2))]. Why not the others: A is an election affecting the computation of the corporation's items, so the corporation makes it; B is likewise made by the corporation, not the shareholders; D is a computation election made at the corporate level.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-pass-through -->

**Q19.** An S corporation earns $8,000 of interest on state municipal bonds that is exempt from federal tax. For a 50 percent shareholder, the share of this interest

A. keeps its tax-exempt character and increases stock basis
B. becomes ordinary income because an S corporation cannot hold exempt income
C. is excluded and has no effect on the shareholder's return or stock basis
D. keeps its tax-exempt character but leaves the shareholder's stock basis unchanged

### Answer key
**Q19: A** — Correct: tax-exempt income is a separately stated item whose character passes through as realized from the corporation's source [VERIFY: usc26_1366 ((b))], and income items, including tax-exempt income, increase stock basis [VERIFY: usc26_1367 ((a)(1)(A))]. Why not the others: B ignores the rule that character passes through unchanged; C overlooks that exempt income is still reported and still raises basis; D gets the character right but misses the basis increase, which would later turn the exempt income into taxable gain.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-pass-through -->

## The shareholder's stock basis and loan basis (1.11) {#ch05-shareholder-basis}

An S corporation shareholder tracks two bases: basis in the **stock**, and basis in any **loans the shareholder has made to the corporation**. Together they decide how much loss the shareholder can deduct and whether a distribution is taxable. The corporation reports the items; the limits are applied at the shareholder level [VERIFY: i1120s (Line 1. Ordinary Business Income (Loss))].

**Starting stock basis.** Stock bought for cash starts at its cost. Stock received for services is compensation: the shareholder includes its fair market value in gross income [VERIFY: usc26_61 ((a)(1))], and the amount included becomes the stock's basis [VERIFY: p551 (Property Received for Services)]; Publication 551 explains this rule, so check its current edition. Stock issued for services is not treated as issued for property in a tax-free corporate formation [VERIFY: usc26_351 ((d)(1))]. Example: your client receives shares worth $30,000 for designing a new S corporation's systems and buys more shares for $10,000 in cash. He has $30,000 of compensation income, and his stock basis is 30,000 + 10,000 = 40,000.

**Increases.** Each year stock basis goes up by the shareholder's share of separately stated income items (including tax-exempt income), nonseparately computed income, and the excess of depletion deductions over the basis of the depletable property [VERIFY: usc26_1367 ((a)(1))].

**Decreases.** Stock basis goes down, but never below zero, by distributions that were not taxable to the shareholder, separately stated loss and deduction items, any nonseparately computed loss, the corporation's nondeductible expenses that are not capital expenditures (the fine in the earlier example), and certain oil and gas depletion [VERIFY: usc26_1367 ((a)(2))].

**Distributions come before losses.** The loss limit is measured on stock basis after the year's income increases and after the year's nontaxable distributions [VERIFY: usc26_1366 ((d)(1)(A))]. So a year's distributions use up basis first, and losses get only what is left. Distributions are likewise tested against basis that already includes the year's income [VERIFY: usc26_1368 ((d))].

**The loss limit.** A shareholder's losses and deductions for the year cannot exceed the sum of stock basis and the basis of any debt the corporation owes to the shareholder [VERIFY: usc26_1366 ((d)(1))]. Notice the words: the debt must be owed **to the shareholder**. When the shareholder only co-signs a bank's loan to the corporation, the corporation owes the bank, not the shareholder, so co-signing adds no loan basis while the corporation keeps paying the bank.

<!-- FACT-CHECK: only indebtedness of the S corporation to the shareholder counts toward the loss limit, so co-signing a third-party loan adds no debt basis | usc26_1366 ((d)(1)(B)) -->

**Disallowed losses carry forward.** A loss blocked by the basis limit moves to the next year, as if the corporation had incurred it again then, for that same shareholder, and it keeps carrying forward with no time limit until basis is available [VERIFY: usc26_1366 ((d)(2)(A))].

**Loan basis absorbs the excess, then is restored.** Once stock basis is zero, the remaining losses and deductions for the year reduce the basis of the shareholder's loans to the corporation, but not below zero [VERIFY: usc26_1367 ((b)(2)(A))]. In a later year, any **net increase** (income items minus that year's nontaxable distributions and other decreases) first restores the loan basis that was reduced, and only then increases stock basis [VERIFY: usc26_1367 ((b)(2)(B))].

Example: your client lent his S corporation $25,000. Losses in earlier years took his stock basis to zero and his loan basis down to $16,000, a reduction of 25,000 - 16,000 = 9,000. In 2026 his share of income is $14,000 and he receives no distributions. The first $9,000 restores his loan basis to $25,000, and the rest, 14,000 - 9,000 = 5,000, becomes his stock basis.

**A worked loss year.** A shareholder starts 2026 with stock basis of $18,000 and no loans. His share of items is a $3,000 long-term capital gain, $2,000 of tax-exempt interest, a $12,000 ordinary loss, and a $15,000 cash distribution.

1. Add the income items: 18,000 + 3,000 = 21,000, and 21,000 + 2,000 = 23,000.
2. Subtract the distribution: 23,000 - 15,000 = 8,000. The distribution is less than basis, so it is tax-free.
3. Apply the loss: only $8,000 of the $12,000 loss is deductible; stock basis falls to zero, and the other 12,000 - 8,000 = 4,000 carries forward.

Figure F3 shows the same yearly order for stock basis and loan basis, using this worked loss year.

![Figure F3. An S corporation shareholder's stock basis and loan basis: income first, then nontaxable distributions, then losses against stock basis and loan basis, with any excess carried forward.](../figures/src/f03-s-corp-shareholder-basis.svg "Figure F3"){width=6.5in}

*Figure: original illustration by the author.*

### Practice set: stock and loan basis (Q20-Q27)

**Q20.** Your client helps organize a new S corporation. In 2026 she receives shares worth $40,000 for her organizing services and buys additional shares for $15,000 in cash. What are her 2026 compensation income from the stock and her total stock basis?

A. No income and a $15,000 basis
B. $40,000 of income and only a $15,000 basis
C. $40,000 of income and a $55,000 basis
D. $55,000 of income and a $55,000 basis

### Answer key
**Q20: C** — Correct: stock received for services is compensation income at its value [VERIFY: usc26_61 ((a)(1))], the amount included becomes basis [VERIFY: p551 (Property Received for Services)], and the cash shares add their cost, so 40,000 + 15,000 = 55,000. Why not the others: A treats the services stock as a tax-free formation, but stock issued for services is not issued for property; B taxes the services stock but leaves it with no basis, so the same value would be taxed twice; D also taxes the cash purchase, which is a nontaxable investment of her own money.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-shareholder-basis -->

**Q21.** At the start of 2026 an S corporation shareholder has stock basis of $12,000. She has lent the corporation $20,000 directly, and she has also co-signed a $15,000 bank loan to the corporation, which the corporation is paying on schedule. Her 2026 share of the ordinary loss is $50,000, and there are no other items or distributions. Under the basis limit, what part of that loss is deductible on her 2026 return?

A. $12,000
B. $27,000
C. $32,000
D. $47,000

### Answer key
**Q21: C** — Correct: the limit is stock basis plus the basis of debt the corporation owes to her [VERIFY: usc26_1366 ((d)(1))], so 12,000 + 20,000 = 32,000, and the remaining 50,000 - 32,000 = 18,000 carries forward. Why not the others: A stops at stock basis and leaves out her direct loan; B counts the co-signed loan instead of the direct loan, 12,000 + 15,000 = 27,000, though a co-signed bank loan is not debt owed to her; D counts both the direct loan and the co-signed loan, 32,000 + 15,000 = 47,000.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-shareholder-basis -->

**Q22.** A loss that exceeds an S corporation shareholder's combined stock and loan basis for the year

A. is lost permanently once the year closes
B. moves to the next year as if the corporation incurred it then, for that same shareholder
C. is carried back two years and then forward as a net operating loss of the corporation itself
D. is reallocated to the other shareholders in proportion to their stock basis

### Answer key
**Q22: B** — Correct: a loss blocked by the basis limit moves to the next year as if the corporation incurred it again then for that same shareholder, with no time limit [VERIFY: usc26_1366 ((d)(2)(A))]. Why not the others: A ignores the indefinite carryforward; C turns a shareholder-level suspended loss into a corporate net operating loss, which an S corporation's pass-through items are not; D moves the loss to other owners, but it stays with the shareholder whose basis was short.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-shareholder-basis -->

**Q23.** A shareholder lent her S corporation $30,000. Losses in earlier years reduced her stock basis to zero and her loan basis to $18,000. For 2026 her share of ordinary income is $20,000; there are no distributions and no other items. What is her stock basis at the end of 2026?

A. $8,000
B. $12,000
C. $20,000
D. $32,000

### Answer key
**Q23: A** — Correct: a later year's net increase first restores the reduced loan basis [VERIFY: usc26_1367 ((b)(2)(B))]; the reduction was 30,000 - 18,000 = 12,000, so the stock gets only 20,000 - 12,000 = 8,000. Why not the others: B reverses the order, putting the 12,000 restoration amount into stock and the remaining 8,000 into the loan; C ignores the restoration rule and adds all the income to stock; D double counts, 20,000 + 12,000 = 32,000, by adding the restoration amount to the stock as well as the loan.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-shareholder-basis -->

**Q24.** A shareholder starts 2026 with S corporation stock basis of $25,000 and has no loans to the corporation. Her 2026 share of items is a $4,000 long-term capital gain, $1,000 of tax-exempt interest, an $18,000 cash distribution and a $20,000 ordinary loss. What amount of the ordinary loss is deductible on her 2026 return?

A. $7,000
B. $11,000
C. $12,000
D. $20,000

### Answer key
**Q24: C** — Correct: basis rises for both income items, 25,000 + 4,000 = 29,000 and 29,000 + 1,000 = 30,000 [VERIFY: usc26_1367 ((a)(1))], then falls for the distribution before the loss is tested, 30,000 - 18,000 = 12,000 [VERIFY: usc26_1366 ((d)(1)(A))], so 12,000 of the loss is deductible. Why not the others: A skips both income increases, 25,000 - 18,000 = 7,000; B leaves out the tax-exempt interest, 29,000 - 18,000 = 11,000, though exempt income also raises basis; D applies the loss before the distribution, which reverses the statutory order.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-shareholder-basis -->

**Q25.** All of the following increase an S corporation shareholder's stock basis **EXCEPT**:

A. The shareholder's share of ordinary business income
B. The shareholder's share of tax-exempt interest income
C. The excess of depletion deductions over the basis of the depleted property
D. A cash distribution that was not taxable to the shareholder

### Answer key
**Q25: D** — Correct: a distribution that is not includible in the shareholder's income reduces stock basis rather than increasing it [VERIFY: usc26_1367 ((a)(2)(A))]. Why not the others: A increases basis as nonseparately computed income; B increases basis because separately stated income includes tax-exempt income; C increases basis as the excess of depletion over the property's basis.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-shareholder-basis -->

**Q26.** An S corporation that was never a C corporation and has no earnings and profits distributes $15,000 of cash to a shareholder in 2026. Her stock basis at the start of 2026 was $2,000, and her share of the corporation's 2026 ordinary income is $4,000. There are no other items. How much gain does the distribution cause her to report?

A. $4,000
B. $9,000
C. $13,000
D. $15,000

### Answer key
**Q26: B** — Correct: the year's income raises basis before the distribution is tested [VERIFY: usc26_1368 ((d))], so 2,000 + 4,000 = 6,000 of the cash is tax-free, and the excess, 15,000 - 6,000 = 9,000, is taxed as gain, as though she had sold property [VERIFY: usc26_1368 ((b)(2))]. Why not the others: A reports only the year's ordinary income share and treats the whole distribution as tax-free; C tests the distribution against the opening basis alone, 15,000 - 2,000 = 13,000, ignoring the year's income; D taxes the entire distribution as if the corporation had earnings and profits.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-shareholder-basis -->

**Q27.** After an S corporation shareholder's stock basis has been reduced to zero for the year, the remaining share of losses and deductions

A. is deducted by the shareholder as a nonbusiness bad debt on the loan
B. is subtracted from stock basis, creating a negative stock basis to restore later
C. reduces the corporation's accumulated adjustments account but not the shareholder's basis
D. reduces the basis of the shareholder's loans to the corporation, but not below zero

### Answer key
**Q27: D** — Correct: once stock basis is used up, the rest of the year's losses and deductions cut the shareholder's loan basis, stopping at zero [VERIFY: usc26_1367 ((b)(2)(A))]. Why not the others: A treats a basis reduction as a worthless debt, which it is not; B creates negative stock basis, but stock basis cannot go below zero; C confuses the corporate AAA with the shareholder's own basis, which is the measure the loss limit uses.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-shareholder-basis -->

## Distributions and the accumulated adjustments account (1.11) {#ch05-distributions}

How a distribution is taxed depends on whether the S corporation has **accumulated earnings and profits** (AE&P). An S corporation has AE&P generally only when it was once a C corporation and still holds undistributed C-year earnings [VERIFY: i1120s (Distributions)].

**No AE&P.** A distribution is tax-free up to the shareholder's adjusted stock basis, and anything above basis is taxed as gain, as though the shareholder had sold property [VERIFY: usc26_1368 ((b))]. For stock held as a capital asset, that gain is capital gain.

**With AE&P.** The distribution is applied in layers [VERIFY: usc26_1368 ((c))]:

1. The part that does not exceed the **accumulated adjustments account** (AAA) is treated like a distribution from a corporation with no AE&P: tax-free up to stock basis, gain after that.
2. The next part is a **dividend** to the extent of AE&P.
3. Anything left is again tax-free up to the remaining stock basis, then gain.

The **AAA** is a corporate account, not a shareholder account. It measures the corporation's undistributed income from its S years and is adjusted much like stock basis, with two differences: it ignores tax-exempt income and related expenses, and it **can go below zero** because of losses [VERIFY: usc26_1368 ((e)(1)(A))]. Its balance is zero when the first S year opens [VERIFY: i1120s (Column (a). Accumulated Adjustments Account)]. For deciding how much of the year's distributions come from AAA, a net loss for the year is disregarded, so a loss year does not shrink the AAA available to that year's distributions [VERIFY: usc26_1368 ((e)(1)(C))]. When distributions exceed the year-end AAA, the AAA is spread among the distributions in proportion to their sizes [VERIFY: usc26_1368 ((c))].

Example: your client's S corporation has AAA of $24,000 at the end of 2026, before distributions, and AE&P of $10,000 left from its C years. It distributes $40,000 to its sole shareholder, whose stock basis is $60,000. The first $24,000 is tax-free and reduces basis. That leaves 40,000 - 24,000 = 16,000, but only $10,000 of it can be a dividend, because that is all the AE&P there is. The last 16,000 - 10,000 = 6,000 is again tax-free against the remaining stock basis.

**Electing to distribute E&P first.** An S corporation may elect to skip the AAA layer for all of a year's distributions, so that they come out of AE&P first, but only with the consent of every shareholder who receives a distribution during that year [VERIFY: usc26_1368 ((e)(3))]. A corporation might do this to clear out its AE&P, which matters for the passive income rules at the end of this chapter.

### Practice set: distributions (Q28-Q31)

**Q28.** For an S corporation that has no accumulated earnings and profits, a cash distribution to a shareholder is

A. a dividend to the extent of the corporation's income for the current year
B. ordinary income in full, because the shareholder already reports the year's income
C. tax-free only to the extent of the shareholder's share of the current year's income
D. tax-free up to stock basis, with any excess treated as sale gain

### Answer key
**Q28: D** — Correct: with no AE&P, a distribution is excluded from income up to the adjusted basis of the stock, and the part above basis is taxed as gain on a deemed sale of property [VERIFY: usc26_1368 ((b))]. Why not the others: A applies the dividend rule, which needs earnings and profits that this corporation does not have; B taxes the distribution again after the income was already taxed when earned; C measures the tax-free amount by the year's income instead of by stock basis.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-distributions -->

**Q29.** An S corporation has an accumulated adjustments account of $30,000 at the end of 2026 (before distributions) and accumulated earnings and profits of $20,000 from its C corporation years. It has made no election about distribution order. It distributes $45,000 in cash to its sole shareholder, whose stock basis before the distribution is $50,000. How much of the distribution is a dividend?

A. $15,000
B. $20,000
C. $25,000
D. $45,000

### Answer key
**Q29: A** — Correct: the first layer, up to the AAA, is tax-free against basis, and the next layer is a dividend to the extent of AE&P [VERIFY: usc26_1368 ((c))], so 45,000 - 30,000 = 15,000 is a dividend, which is less than the 20,000 of AE&P. Why not the others: B treats the AE&P layer as coming first, which requires an election with shareholder consent; C subtracts the AE&P instead of the AAA, 45,000 - 20,000 = 25,000; D taxes the whole distribution as a dividend and skips the AAA layer.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-distributions -->

**Q30.** All of the following statements about an S corporation's accumulated adjustments account are true **EXCEPT**:

A. It is kept separately for each shareholder, the same way stock basis is
B. It is not increased by the corporation's tax-exempt income
C. It can have a negative balance because of losses
D. Its balance is zero on the first day of the corporation's first S corporation year

### Answer key
**Q30: A** — Correct: this statement is false, because the AAA is an account of the S corporation itself, not a per-shareholder record [VERIFY: usc26_1368 ((e)(1)(A))]. Why not the others: B is true because the AAA makes no adjustment for tax-exempt income; C is true because the not-below-zero limit that protects stock basis is disregarded for the AAA; D is true because the AAA starts at zero when the S period begins.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-distributions -->

**Q31.** An S corporation with accumulated earnings and profits wants its 2026 distributions to come out of those earnings before its accumulated adjustments account. What does it need to make that election?

A. Advance approval from the IRS on Form 3115
B. The consent of every shareholder who receives a distribution that year
C. The consent of shareholders holding more than half of the shares
D. Nothing, because the order switches automatically whenever AE&P exceeds the AAA

### Answer key
**Q31: B** — Correct: the election to have distributions come out of earnings and profits first requires the consent of all affected shareholders, meaning every shareholder who receives a distribution during the year [VERIFY: usc26_1368 ((e)(3))]. Why not the others: A uses the accounting-method change form, which has nothing to do with distribution order; C borrows the more-than-half rule that governs revoking the S election; D invents an automatic switch the Code does not provide.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-distributions -->

## Revocation, termination and reinstatement (1.11) {#ch05-termination}

An S election ends in one of three ways.

1. **Revocation.** Shareholders holding **more than half** of the shares on the day the revocation is made can revoke the election [VERIFY: usc26_1362 ((d)(1)(B))]. A revocation filed within the first 2½ months of the year (by day 15 of its third month) reaches back to the first day of that year; a later one starts with the next year [VERIFY: usc26_1362 ((d)(1)(C))]. The revocation may instead name a future date, on or after the day it is made, and then it takes effect on that date [VERIFY: usc26_1362 ((d)(1)(D))].

2. **Ceasing to be a small business corporation.** If the corporation breaks an eligibility test (for example, a partnership buys shares, or a second class of stock is issued), the election ends on the date of that event [VERIFY: usc26_1362 ((d)(2))].

3. **Too much passive investment income.** The election ends if, in 3 tax years in a row, the corporation has AE&P at year end and more than 25 percent of its gross receipts are **passive investment income** [VERIFY: usc26_1362 ((d)(3)(A)(i))]. Passive investment income means gross receipts from royalties, rents, dividends, interest and annuities [VERIFY: usc26_1362 ((d)(3)(C)(i))]. Only years in which the corporation was an S corporation count, and the termination starts with the tax year that follows the third year [VERIFY: usc26_1362 ((d)(3)(A)(ii)-(iii))]. A corporation with no AE&P can never lose its status this way.

**The termination year.** When a termination takes effect partway through a year, the year splits into an S short year and a C short year, and the items are generally divided between them day by day unless the corporation elects to use its books [VERIFY: usc26_1362 ((e)(1)-(3))].

**Inadvertent terminations.** If an election was ineffective, or ended, because of an eligibility failure or missing consents, the IRS may treat the corporation as continuing to be an S corporation when it decides the failure was inadvertent, the problem was corrected within a reasonable time after it was discovered, and the corporation and its shareholders agree to the adjustments the IRS requires [VERIFY: usc26_1362 ((f))].

**Reinstatement waiting period.** After a termination, the corporation (and any successor) cannot make a new S election before its 5th tax year beginning after the first tax year the termination was effective, unless the IRS consents [VERIFY: usc26_1362 ((g))].

## Entity-level taxes, debt discharge and the late-filing penalty (1.11) {#ch05-entity-taxes}

**Built-in gains tax.** A C corporation that converts to S status can still owe corporate tax on appreciation it built up as a C corporation. If, during the **recognition period**, it recognizes a net built-in gain, it pays tax at the highest rate in section 11(b) [VERIFY: usc26_1374 ((a), (b)(1))]. That rate is 21 percent [VERIFY: usc26_11 ((b))]. The recognition period runs for 5 years, starting when the corporation's first S year begins [VERIFY: usc26_1374 ((d)(7))]. A recognized built-in gain is limited to the asset's appreciation at the start of the first S year, its fair market value then minus its adjusted basis then [VERIFY: usc26_1374 ((d)(3))]. A corporation that has been an S corporation for every year of its life does not owe this tax [VERIFY: usc26_1374 ((c)(1))]. The tax paid is treated as a loss passed through to the shareholders [VERIFY: usc26_1366 ((f)(2))].

Example: a calendar-year C corporation becomes an S corporation on January 1, 2026. On that date it holds a warehouse lot with a fair market value of $150,000 and an adjusted basis of $90,000. It sells the lot later in 2026 for $175,000. The built-in part is 150,000 - 90,000 = 60,000, and the tax is 0.21 x 60,000 = 12,600 (assuming taxable income and the corporation's overall built-in gain are large enough). The other 175,000 - 150,000 = 25,000 of gain arose after the conversion and simply passes through.

**Excess passive income tax.** An S corporation that has AE&P at year end and passive investment income above 25 percent of gross receipts pays a tax, at the highest section 11(b) rate, on its **excess net passive income** [VERIFY: usc26_1375 ((a))]. That is the year's net passive income multiplied by a fraction: passive investment income in excess of 25 percent of gross receipts, over total passive investment income [VERIFY: usc26_1375 ((b)(1)(A))]. The same conditions, kept up for 3 years in a row, end the election, as covered earlier.

**Debt discharge.** When an S corporation's debt is canceled, the exclusions for bankruptcy and insolvency are applied at the **corporate level** [VERIFY: usc26_108 ((d)(7)(A))]. That means the corporation's own insolvency is tested, not each shareholder's, and an amount the corporation excludes does not pass through to the shareholders as income, so it does not raise their stock basis.

**Late-filing penalty.** An S corporation that files late (counting extensions), or files without required information, owes a penalty for each month or fraction of a month the failure continues, for up to 12 months, unless it shows reasonable cause [VERIFY: usc26_6699 ((a))]. The monthly amount is a dollar figure multiplied by the number of persons who held shares at any point in the year [VERIFY: usc26_6699 ((b))]. For a return due to be filed during 2027, such as a calendar-year 2026 Form 1120-S, the dollar figure is $260 [VERIFY: rp_2025_32 (§4.56)]. The penalty is assessed against the corporation [VERIFY: usc26_6699 ((c))].

### Practice set: termination, entity-level taxes and penalties (Q32-Q36)

**Q32.** Shareholders holding 60 percent of a calendar-year S corporation's shares sign and file a revocation of the S election on February 10, 2027. The revocation states that it is to take effect on July 1, 2027. When is the revocation effective?

A. The first day of the corporation's 2027 tax year
B. The day the revocation was filed
C. The last day of the 2½-month window
D. The date the revocation specifies

### Answer key
**Q32: D** — Correct: shareholders holding more than half of the shares may revoke [VERIFY: usc26_1362 ((d)(1)(B))], and a revocation that names a date on or after the day it is made takes effect on that date [VERIFY: usc26_1362 ((d)(1)(D))]. Why not the others: A applies the default rule for a revocation made within the first 2½ months, which a stated prospective date overrides; B uses the day the revocation was filed rather than the date it specifies; C treats the close of the 2½-month window as the effective date, though that is only a filing deadline.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-termination -->

**Q33.** A calendar-year corporation has been an S corporation since 2020 and still has accumulated earnings and profits from its earlier C corporation years. In each of 2024, 2025 and 2026, more than 25 percent of its gross receipts were rents and interest that count as passive investment income, and it had accumulated earnings and profits at the end of each year. On what date does its S election terminate?

A. The first day of 2026
B. The last day of 2026
C. The first day of 2027
D. The first day of 2028

### Answer key
**Q33: C** — Correct: the election ends after 3 consecutive S years with year-end AE&P and passive investment income above 25 percent of gross receipts [VERIFY: usc26_1362 ((d)(3)(A)(i))], effective as the next tax year after the third year opens [VERIFY: usc26_1362 ((d)(3)(A)(ii)-(iii))], which is January 1, 2027. Why not the others: A ends the election during the third year itself; B ends it on the last day of the third year rather than at the start of the next year; D waits an extra year that the rule does not require.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-termination -->

**Q34.** A calendar-year C corporation elected S status effective January 1, 2025. On that date it owned land with a fair market value of $200,000 and an adjusted basis of $120,000. It sold the land in 2026 for $230,000. Its taxable income and its overall net unrealized built-in gain are large enough that neither limits the tax, and it has no carryforwards. The corporation's 2026 built-in gains tax on the sale is

A. $6,300
B. $12,000
C. $16,800
D. $23,100

### Answer key
**Q34: C** — Correct: the sale falls within the 5-year recognition period [VERIFY: usc26_1374 ((d)(7))], the recognized built-in gain is limited to the appreciation at conversion, 200,000 - 120,000 = 80,000 [VERIFY: usc26_1374 ((d)(3))], and the tax is at the 21 percent corporate rate [VERIFY: usc26_11 ((b))], so 0.21 x 80,000 = 16,800. Why not the others: A taxes only the appreciation after conversion, 230,000 - 200,000 = 30,000 and 0.21 x 30,000 = 6,300, which is the part that is not built-in; B applies a 15 percent rate, 0.15 x 80,000 = 12,000, instead of the highest corporate rate; D taxes the entire gain, 230,000 - 120,000 = 110,000 and 0.21 x 110,000 = 23,100, ignoring the limit to built-in appreciation.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-entity-taxes -->

**Q35.** An insolvent S corporation has $60,000 of business debt canceled in 2026, and the whole amount qualifies for the insolvency exclusion. Its shareholders are each solvent. How is the canceled debt treated?

A. Insolvency is tested for the corporation, and the excluded amount does not raise stock basis
B. Each shareholder tests his or her own insolvency, so the solvent shareholders must report the income
C. The excluded amount passes through as tax-exempt income and increases each shareholder's stock basis
D. The shareholders report it as ordinary income because an S corporation cannot exclude canceled debt

### Answer key
**Q35: A** — Correct: for an S corporation the bankruptcy and insolvency exclusions are applied at the corporate level, and an excluded amount is not taken into account by the shareholders under the pass-through rules [VERIFY: usc26_108 ((d)(7)(A))]. Why not the others: B applies the partner-level rule used for partnerships; C passes the excluded amount through as exempt income, which the corporate-level rule specifically prevents; D denies the exclusion altogether, when the corporation itself may use it.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-entity-taxes -->

**Q36.** A calendar-year S corporation's 2026 Form 1120-S was due March 15, 2027. It filed no extension and filed the return 2 months and 10 days late, with no reasonable cause. Three people held shares at the end of 2026, and a fourth person had owned shares until she sold them in June 2026. What is the late-filing penalty?

A. $1,560
B. $2,080
C. $2,340
D. $3,120

### Answer key
**Q36: D** — Correct: a fraction of a month counts as a month, so the failure ran 3 months [VERIFY: usc26_6699 ((a))], and every person who was a shareholder at any time in the year counts [VERIFY: usc26_6699 ((b))], so 260 x 4 = 1,040 per month [VERIFY: rp_2025_32 (§4.56)] and 1,040 x 3 = 3,120. Why not the others: A makes both errors, counting only year-end shareholders and only full months, 260 x 3 = 780 and 780 x 2 = 1,560; B drops the partial month, 1,040 x 2 = 2,080; C counts only the 3 year-end shareholders, 780 x 3 = 2,340.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.11 | TEACH: ch05-entity-taxes -->
