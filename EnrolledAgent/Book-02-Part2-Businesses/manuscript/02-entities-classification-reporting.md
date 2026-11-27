# Chapter 2: Business Entities, Classification, EINs, Tax Years and Information Reporting

<!-- drafting-notes: Domain d1, 40 items. Outline 1.1 entity types (14: Q1-Q14), 1.2 default classification and elections, EINs, tax years (14: Q15-Q28), 1.3 information returns and the not-for-profit (hobby) rules (12: Q29-Q40). Drafted 2026-11-24 per WRITER-BRIEF.md. Every 2026 figure is read in tools/refcache: usc26_11 (21 percent), usc26_6041 and pl119_21 section 70433 ($2,000 threshold for payments after 2025), usc26_6050w (e) ($20,000 and 200), rp_2025_32 section 4.57 ($340 and $60 per information return required to be filed in 2027), p15 2026 edition (Form W-4 timing, backup withholding rate). Prior-year publications (p334 2025, p541 Rev. 12-2025, p542 Rev. 1-2024, p538 Rev. 1-2022, p583 Rev. 12-2024, p225 2025, p527 2025) supply rules only, never a number; their pre-2026 dollar thresholds are not printed. GAP rows not keyed: i1099gi (not cached), the $130 middle tier of the section 6721 penalty (the Rev. Proc. prints an August 1, 2026 date for returns due in 2027, so no item uses that tier). No fictional personal names; clients are described by role. Figure F1 (entity classification) was drawn by figures/build_svgs.py and placed in ch02-check-the-box on 2026-11-24. -->

Before you can prepare a business return, you have to know which return the business files. That depends on what the business is for federal tax purposes, which is not always what its state paperwork says. This chapter starts with the menu of business forms: the sole proprietorship, the partnership, the C corporation, the S corporation, the limited liability company (LLC) and the tax-exempt organization. Then it covers how an entity gets its federal classification, by default or by election, how it gets an employer identification number (EIN) and which tax year it may use. It ends with the information returns every business files about the people it pays, and with the rules that decide whether an activity is a business at all or only a hobby. The exam tests all of this for tax year 2026.

## Sole proprietors, spouses and qualified joint ventures (1.1) {#ch02-sole-proprietors}

A **sole proprietor** is one individual who owns an unincorporated business alone [VERIFY: p334 (Sole proprietor)]. The business is not a separate taxpayer. Its profit or loss goes on Schedule C (Form 1040) with the owner's own return, and the owner figures self-employment tax on the net earnings on Schedule SE [VERIFY: p334 (Sole proprietor)]. A self-employed photographer, a lawn-care operator with two trucks and a bookkeeper working from home are all typical sole proprietors.

**Two spouses are two owners.** When spouses jointly own and run an unincorporated business and share its profits and losses, the default answer is that they are partners, whether or not they ever signed a partnership agreement, so the business files Form 1065 [VERIFY: p583 (Exception—Qualified joint venture)]. Two exceptions let a married couple skip the partnership return.

**The qualified joint venture (QJV) election.** Spouses can elect to treat the business as a QJV instead of a partnership when all of these are true: the spouses are the only members, each spouse materially participates, they file a joint return for the year, and the business is not owned through a partnership, an LLC or another entity formed under state law [VERIFY: p541 (Qualified Joint Venture Election)]. Under the election, income, gains, deductions and credits are divided between the spouses according to their interests, and each spouse reports a share as a sole proprietor, usually on a separate Schedule C [VERIFY: p541 (Qualified Joint Venture Election)]. Each spouse's share also counts separately for self-employment tax, which is the reason the election exists: both spouses build Social Security earnings without the work of a partnership return [VERIFY: p334 (Exception—qualified joint venture (QJV))].

<!-- FACT-CHECK: the QJV is unavailable when the business is held in the name of a state-law entity such as an LLC; each spouse's share of net earnings from self-employment follows the spouses' respective interests | p541 (Qualified Joint Venture Election) -->

A worked example. Spouses who file jointly co-own a catering business that is not an LLC; each works in it full time. One spouse holds 70 percent and the other 30 percent. Net profit for 2026 is $120,000. If they make the QJV election, the 70 percent spouse reports 0.7 x 120,000 = 84,000, and the 30 percent spouse reports 0.3 x 120,000 = 36,000, each on a separate Schedule C and Schedule SE.

**The community property exception.** Spouses who wholly own an unincorporated business as community property under state, foreign-country or U.S.-possession community property law may treat it either as a sole proprietorship or as a partnership [VERIFY: p583 (Exception—Community Income)]. This choice does not depend on the QJV tests.

**The single-member LLC.** An LLC is a state-law entity formed by filing articles of organization, and its members are not personally liable for its debts [VERIFY: p583 (Limited liability company)]. For income tax, a single-member LLC owned by an individual is generally disregarded, so the owner reports its business on Schedule C as if no LLC existed [VERIFY: p334 (Limited liability company (LLC))]. Two exceptions matter in practice. The disregarded LLC is treated as a separate entity for employment taxes, so it reports and pays the employment taxes on its employees' wages under its own EIN [VERIFY: p15 (Disregarded entities and qualified subchapter S subsidiaries)]. And the owner can change the default classification by election, as the next sections explain.

## Partnerships, corporations, LLCs and exempt organizations (1.1) {#ch02-entity-types}

**Partnerships.** The Code defines a partnership broadly: an unincorporated syndicate, group, pool, joint venture or similar organization through which a business or venture is carried on, provided it is not a corporation, a trust or an estate [VERIFY: usc26_7701 ((a)(2))]. A partnership files Form 1065, but it pays no income tax itself; its partners pay tax on their shares in their own capacities [VERIFY: usc26_701]. The partners can share income in ways that differ from their capital, take in any kind of owner (individuals, corporations, trusts, other partnerships, foreign persons) and borrow at the entity level. Chapter 3 covers partnerships in depth.

**C corporations.** For federal tax purposes the word corporation is wider than a business that filed articles of incorporation: it includes associations, joint-stock companies and insurance companies [VERIFY: usc26_7701 ((a)(3))]. A C corporation is a separate taxpayer. It files Form 1120 and pays tax on its own taxable income at a flat 21 percent rate [VERIFY: usc26_11 ((b))]. When it later pays dividends out of its earnings, the shareholders are taxed on them again, which is why the C corporation is described as a double-tax entity. A corporation's losses stay inside the corporation; they never flow to the shareholders' returns. Chapter 4 covers C corporations.

Some businesses are taxed as corporations no matter what their owners would prefer. Among them are a business organized under a federal or state statute that labels it a corporation, body corporate or body politic; a business that a state statute labels a joint-stock company or association; an insurer; certain banks; and a business that a state or local government owns outright [VERIFY: p542 (Business formed after 1996)]. These entities cannot use the election described later in this chapter to become partnerships.

<!-- FACT-CHECK: list of businesses formed after 1996 that are taxed as corporations (state-law corporation, joint-stock company, insurance company, certain banks, government-owned business) | p542 (Businesses Taxed as Corporations) -->

**S corporations.** An S corporation is a corporation under state law that has elected to have its income taxed to its shareholders. As a general rule the S corporation itself is not subject to income tax [VERIFY: usc26_1363 ((a))]. To make the election, a corporation must be a domestic corporation with no more than 100 shareholders, with only individuals, estates and certain trusts and exempt organizations as shareholders, with no nonresident alien shareholder and with only one class of stock [VERIFY: usc26_1361 ((b)(1))]. Those limits are the main trade-off against a partnership: a partnership can admit a corporation or a foreign investor and can give one owner a preferred share of profits, while an S corporation cannot. The S corporation files Form 1120-S. Chapter 5 covers S corporations.

**LLCs.** The LLC is a creature of state law, not of the Code. The federal tax rules sort an LLC into one of three boxes, a partnership, a corporation (association) or a disregarded entity, under the classification regulations [VERIFY: p583 (Limited liability company)]. So "LLC" never answers the question "which return?" on its own; you need the number of members and whether the LLC has made an election.

**Tax-exempt entities.** An organization described in section 501(c), such as a charity organized under section 501(c)(3), is exempt from income tax [VERIFY: usc26_501 ((a))], although it can still owe tax on unrelated business income [VERIFY: usc26_501 ((b))]. An exempt organization generally files an annual information return, which is the Form 990 series [VERIFY: usc26_6033 ((a)(1))]. Chapter 12 covers exempt organizations.

**A quick comparison.**

| Entity | Return | Who pays the income tax | Owner limits |
|---|---|---|---|
| Sole proprietorship | Schedule C with Form 1040 | the owner | one individual |
| Partnership (including a multi-member LLC by default) | Form 1065 | the partners | at least two owners of any kind |
| C corporation | Form 1120 | the corporation, then shareholders on dividends | none |
| S corporation | Form 1120-S | the shareholders, generally | 100 shareholders, eligible shareholders only, one class of stock |
| Exempt organization | Form 990 series | no income tax, except on unrelated business income | — |

### Practice set: entity types (Q1-Q14)

**Q1.** Your clients, a married couple who file jointly, own and run a landscaping business together. They hold title in their own names, not through an LLC or other state-law entity, they live in a state without community property laws, and both work in the business full time. Which reporting choice is available to them for 2026?

A. They must file Form 1065, because a business with two owners cannot report on Schedule C
B. One spouse reports the whole profit on one Schedule C, and the other spouse reports nothing
C. They must first organize the business as an LLC before they can stop filing a partnership return
D. They can elect to be a qualified joint venture and each report a share on a separate Schedule C

### Answer key
**Q1: D** — Correct: spouses who are the only owners, both materially participate, file jointly and do not hold the business in a state-law entity can elect qualified joint venture treatment and each report a share of the items as a sole proprietor [VERIFY: p541 (Qualified Joint Venture Election)]. Why not the others: A ignores the qualified joint venture election that lets spouses skip Form 1065; B puts everything on one spouse, but the election divides the items between the spouses by their interests; C has the rule backwards, because holding the business in an LLC is what takes the election away.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-sole-proprietors -->

**Q2.** A married couple filing jointly elect qualified joint venture treatment for a bakery they co-own and both run. One spouse holds a 60 percent interest and the other a 40 percent interest. The bakery's net profit for 2026 is $90,000. How much of the net profit does the 60 percent spouse take into account on his own Schedule C?

A. $36,000
B. $45,000
C. $54,000
D. $90,000

### Answer key
**Q2: C** — Correct: under the election each spouse takes the items in proportion to his or her interest, so 0.6 x 90,000 = 54,000 [VERIFY: p541 (Qualified Joint Venture Election)]. Why not the others: A is the 40 percent spouse's share, 0.4 x 90,000 = 36,000; B splits the profit equally instead of by the spouses' interests; D puts the whole profit on one spouse, which is the sole-owner result the election replaces.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-sole-proprietors -->

**Q3.** Spouses who wholly own an unincorporated business as community property under their state's community property law may treat the business as

A. either a sole proprietorship or a partnership
B. a corporation, even though neither spouse filed an election
C. a partnership, with no other choice
D. a trust that files Form 1041 each year

### Answer key
**Q3: A** — Correct: spouses who wholly own an unincorporated business as community property can choose to treat it as a sole proprietorship or as a partnership [VERIFY: p583 (Exception—Community Income)]. Why not the others: B invents automatic corporate status, when an unincorporated business is never a corporation without an election; C ignores the community property choice that the rules give these spouses; D treats a business as a trust, which is a different kind of taxpayer altogether.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-sole-proprietors -->

**Q4.** Your client is the only member of an LLC that has never filed an election, and the LLC pays wages to three employees. For employment tax purposes, the LLC is

A. ignored, so your client reports the employment taxes under her own Social Security number
B. treated as a partnership that must file Form 1065 for its payroll
C. required to elect corporate status before it may pay any wages
D. treated as a separate entity that reports and pays the taxes on its wages

### Answer key
**Q4: D** — Correct: a single-owner disregarded entity is treated as a separate entity for employment taxes, so it reports and pays those taxes on its employees' wages under its own EIN [VERIFY: p15 (Disregarded entities and qualified subchapter S subsidiaries)]. Why not the others: A applies the income tax treatment to employment taxes, where the disregarded LLC is not ignored; B treats a one-member LLC as a partnership, which needs at least two members; C invents an election requirement that the employment tax rules do not impose.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-sole-proprietors -->

**Q5.** All of the following describe a C corporation **EXCEPT**:

A. It pays tax on its own taxable income at a flat rate
B. It reports its income and deductions on Form 1120
C. Its dividends are taxed again when shareholders receive them
D. Its operating losses are passed through to its shareholders' returns

### Answer key
**Q5: D** — Correct: a C corporation is a separate taxpayer, so its losses stay inside the corporation and never appear on the shareholders' returns; the tax is imposed on the corporation at 21 percent of its taxable income [VERIFY: usc26_11 ((b))]. Why not the others: A is true, because the corporate rate is a single flat rate; B is true, because Form 1120 is the C corporation's return; C is true, because dividends paid from the corporation's earnings are taxed to the shareholders, which is the second layer of tax.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-entity-types -->

**Q6.** A calendar-year C corporation has 2026 taxable income of $380,000. During the year it also paid $100,000 of dividends to its shareholders. What is the corporation's 2026 regular income tax?

A. $58,800
B. $79,800
C. $100,800
D. $140,600

### Answer key
**Q6: B** — Correct: the corporate tax is a flat 21 percent of taxable income [VERIFY: usc26_11 ((b))], and dividends paid do not reduce it, so 0.21 x 380,000 = 79,800. Why not the others: A subtracts the dividends as if they were deductible, 380,000 - 100,000 = 280,000 and 0.21 x 280,000 = 58,800; C adds the dividends to the base, 380,000 + 100,000 = 480,000 and 0.21 x 480,000 = 100,800; D applies the 37 percent top individual rate, 0.37 x 380,000 = 140,600, instead of the corporate rate.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-entity-types -->

**Q7.** Your client and a nonresident alien investor are starting a new business. They want its income and losses taxed on the owners' returns, and they want the investor to receive a preferred share of profits before the rest is divided. Which arrangement fits those goals?

A. A corporation electing S status, with the investor holding nonvoting shares
B. A corporation electing S status, with the preferred share written into a side agreement
C. A C corporation, which is the flow-through form that permits a foreign owner
D. A two-member LLC that keeps its default classification as a partnership

### Answer key
**Q7: D** — Correct: a partnership can admit a foreign investor and give a partner a preferred share, and an S corporation cannot have a nonresident alien shareholder or more than one class of stock [VERIFY: usc26_1361 ((b)(1))]. Why not the others: A still fails because a nonresident alien may not hold any shares of an S corporation; B fails both the nonresident alien rule and the one-class-of-stock rule; C misdescribes a C corporation, which is taxed itself and does not pass income or losses through to its owners.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-entity-types -->

**Q8.** As the Code defines it for federal tax purposes, the term corporation includes

A. any entity formed under state law, including partnerships and LLCs
B. associations, joint-stock companies and insurance companies
C. an entity that has filed Form 8832 to choose corporate status, and no other
D. a trust or an estate that carries on an active business

### Answer key
**Q8: B** — Correct: the Code's definition of a corporation includes associations, joint-stock companies and insurance companies [VERIFY: usc26_7701 ((a)(3))]. Why not the others: A sweeps in partnerships and LLCs, which the definitions keep separate from corporations; C ignores businesses that are corporations without any election, such as one incorporated under a state corporation statute; D confuses trusts and estates, which are their own kinds of taxpayers, with corporations.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-entity-types -->

**Q9.** Which of the following businesses formed in 2026 is taxed as a corporation and cannot use an entity classification election to be treated as a partnership?

A. A two-member LLC formed under a state LLC statute
B. A business incorporated under a state corporation statute
C. A limited partnership formed under a state partnership statute
D. A single-member LLC owned by a corporation

### Answer key
**Q9: B** — Correct: a business organized under a federal or state statute that labels it a corporation is taxed as a corporation and is not an entity that can elect its classification [VERIFY: p542 (Business formed after 1996)]. Why not the others: A is an eligible entity that is a partnership by default and may elect otherwise; C is an unincorporated eligible entity that can keep partnership status; D is an eligible entity that is disregarded by default and can elect to be an association.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-entity-types -->

**Q10.** A nonprofit corporation is recognized as exempt under section 501(c)(3). Which statement about its federal filing is generally correct?

A. It pays the flat corporate income tax on everything it earns
B. It passes its income through to its donors, who report it on their own returns
C. It files Form 1120-S because it cannot have shareholders
D. It files an annual return in the Form 990 series

### Answer key
**Q10: D** — Correct: an organization exempt under section 501(a) generally must file an annual information return [VERIFY: usc26_6033 ((a)(1))], which is the Form 990 series. Why not the others: A ignores the exemption, which removes the regular income tax except on unrelated business income; B treats donors like partners, but an exempt organization does not pass income through to anyone; C names the S corporation return, which has nothing to do with an exempt organization.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-entity-types -->

**Q11.** All of the following are true of a sole proprietorship **EXCEPT**:

A. The owner reports the business profit or loss on Schedule C
B. The owner figures self-employment tax on Schedule SE
C. The business is unincorporated and has one individual owner
D. The business files its own return and pays tax separately from the owner

### Answer key
**Q11: D** — Correct: a sole proprietorship is not a separate taxpayer; the owner reports the profit or loss on Schedule C with Form 1040 and figures self-employment tax on Schedule SE [VERIFY: p334 (Sole proprietor)]. Why not the others: A is true, because Schedule C is where the business income lands; B is true, because the owner pays self-employment tax on the net earnings; C is true, because that is the definition of a sole proprietor.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-sole-proprietors -->

**Q12.** Your client wants a C corporation as a co-owner of her new business, and she wants income and losses to flow through to the owners' returns. Which choice meets both goals?

A. A corporation electing S status, with the C corporation as one shareholder
B. A corporation electing S status, with the C corporation holding stock through a partnership
C. A two-member LLC classified as a partnership, with the C corporation as a member
D. A sole proprietorship that she and the C corporation own together

### Answer key
**Q12: C** — Correct: a partnership may have a corporation as a partner and still pass its items through to the owners, while an S corporation's shareholders must be individuals, estates or certain trusts and exempt organizations [VERIFY: usc26_1361 ((b)(1))]. Why not the others: A fails because a C corporation is not an eligible S corporation shareholder; B fails because a partnership is not an eligible S corporation shareholder either; D is impossible, since a sole proprietorship has only one individual owner.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-entity-types -->

**Q13.** Under the Code's definition, the term partnership includes

A. an unincorporated group, such as a pool or joint venture, that carries on a business and is not a corporation, trust or estate
B. any business that has two or more owners, including a business incorporated under a state corporation statute
C. an entity organized under a state partnership statute whose partners have each signed a written partnership agreement
D. a business whose owners have each accepted unlimited personal liability for the debts the business takes on

### Answer key
**Q13: A** — Correct: the Code treats as a partnership an unincorporated syndicate, group, pool, joint venture or similar organization carrying on a business or venture that is not a corporation, trust or estate [VERIFY: usc26_7701 ((a)(2))]. Why not the others: B pulls incorporated businesses into the definition, which expressly leaves corporations out; C adds a written-agreement requirement that the definition does not contain; D adds a liability test, but LLCs and limited partnerships with limited-liability owners are partnerships by default.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-entity-types -->

**Q14.** Spouses who file jointly formed a two-member LLC under state law to run their print shop, and both work in it full time. The LLC has filed no election, and they live in a state without community property laws. How is the business reported for 2026?

A. They may elect qualified joint venture status and each file a Schedule C
B. Each spouse files a Schedule C because the owners are married
C. The LLC files Form 1065 as a partnership
D. The LLC is a disregarded entity owned by the two of them together

### Answer key
**Q14: C** — Correct: a domestic eligible entity with two members that files no election is a partnership [VERIFY: cfr26_301_7701_3 ((b)(1)(i))], and the qualified joint venture election is not available for a business held in a state-law entity such as an LLC [VERIFY: p541 (Qualified Joint Venture Election)]. Why not the others: A ignores that holding the business in an LLC removes the qualified joint venture choice; B treats marriage alone as a reason to skip the partnership return; D gives a two-member entity the default that applies only to a single owner.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.1 | TEACH: ch02-sole-proprietors -->

## Default classification and the check-the-box election (1.2) {#ch02-check-the-box}

The classification regulations, often called the check-the-box rules, let most unincorporated businesses pick how they are taxed. They work in two steps: a default classification that applies when the entity does nothing, and an election on Form 8832, Entity Classification Election, when the owners want something else.

**Eligible entities.** Any business entity that is not automatically a corporation under the regulations is an **eligible entity** [VERIFY: cfr26_301_7701_3 ((a))]. An eligible entity with two or more members may elect to be an association (taxed as a corporation) or a partnership. An eligible entity with a single owner may elect to be an association or to be disregarded as separate from its owner [VERIFY: cfr26_301_7701_3 ((a))]. A business incorporated under state law, by contrast, is a corporation from the start and has nothing to elect.

**Domestic defaults.** If a domestic eligible entity files no election, it is a partnership when it has two or more members and a disregarded entity when it has one owner [VERIFY: cfr26_301_7701_3 ((b)(1))]. The default follows the head count, not the owners' liability: a domestic LLC whose members all have limited liability is still a partnership by default.

**Foreign defaults.** A foreign eligible entity's default turns on liability instead. It is a partnership when it has at least two members and one or more of them lacks limited liability; an association when each member enjoys limited liability; and a disregarded entity when its one owner lacks limited liability [VERIFY: cfr26_301_7701_3 ((b)(2)(i))].

Figure F1 puts the two steps together: whether an entity is a corporation from the start, its default classification if it is not, and the elections that can change that default.

![Figure F1. Classifying a business entity: corporations under state law, the default rules for domestic and foreign eligible entities, and the Form 8832 and Form 2553 elections.](../figures/src/f01-entity-classification.svg "Figure F1"){width=6.5in}

*Figure: original illustration by the author.*

**Making the election.** The entity files Form 8832 [VERIFY: cfr26_301_7701_3 ((c)(1)(i))]. The form must be signed either by each member who is an owner when it is filed or by an officer, manager or member who has the power under local law or the entity's governing documents to make the election [VERIFY: cfr26_301_7701_3 ((c)(2)(i))]. The entity includes a copy of Form 8832 with the return it files for the election year; forgetting the copy does not void a valid election, but the party that left it off may be penalized [VERIFY: cfr26_301_7701_3 ((c)(1)(ii))].

**The effective date.** The election takes effect on the date the entity names on the form, or on the filing date if it names none. The chosen date cannot be more than 75 days before the filing date or more than 12 months after it [VERIFY: cfr26_301_7701_3 ((c)(1)(iii))]. A date chosen too early is moved up to 75 days before filing; a date chosen too far ahead is pulled back to 12 months after filing [VERIFY: cfr26_301_7701_3 ((c)(1)(iii))]. Example: an LLC files on June 15, 2026 and asks for January 1, 2026. Counting back 75 days from June 15 lands on April 1, 2026, so that is the effective date.

**The 60-month rule.** After an entity elects to change its classification, it generally cannot change again by election during the 60 months after the effective date of that election [VERIFY: cfr26_301_7701_3 ((c)(1)(iv))]. The IRS may allow an earlier change if more than 50 percent of the ownership interests are held by people who owned no interest on the earlier election's filing date or effective date [VERIFY: cfr26_301_7701_3 ((c)(1)(iv))]. Example: an LLC elected association status effective January 1, 2024. Sixty months is 60 / 12 = 5 years, so absent IRS permission its next elective change can take effect no earlier than January 1, 2029.

**The S election shortcut.** An eligible entity that timely elects S corporation status is treated as having also elected to be an association, as long as it meets the S corporation requirements on the effective date [VERIFY: cfr26_301_7701_3 ((c)(1)(v)(C))]. So an LLC that wants to be an S corporation files only Form 2553; it does not need a separate Form 8832. The S election itself must generally be made during the year before the year it is to take effect, or by the 15th day of the 3rd month of that year, and every shareholder must consent [VERIFY: usc26_1362 ((b)(1))]. Chapter 5 covers the details.

## Employer identification numbers (1.2) {#ch02-ein}

An **employer identification number** (EIN) is the IRS's taxpayer identification number for a business. It is issued to sole proprietors, partnerships, corporations and other entities in the format 00-0000000 [VERIFY: p583 (Getting a Taxpayer Identification Number (TIN))].

**Who needs one.** Partnerships, corporations and multi-member LLCs need an EIN to file their returns. A sole proprietor can generally use a Social Security number, but must also have an EIN if the business pays wages to one or more employees or files pension or excise tax returns [VERIFY: p334 (Employer identification number (EIN))]. A sole proprietor with no employees who files only Schedule C and Schedule SE does not need one.

**How to apply.** The business can apply online, where the number is issued at once after the information is validated, or by sending Form SS-4, Application for Employer Identification Number, by mail or fax [VERIFY: p583 (Applying for an EIN)]. If the number has not arrived when a return is due, the business files the return anyway and writes "Applied for" and the application date in the EIN space [VERIFY: p583 (When to apply)]. A business entity should have only one EIN; one that ends up with two asks the IRS which to use [VERIFY: p583 (More than one EIN)].

**When a new EIN is needed.** A business may need a new EIN when its form of organization or its ownership changes [VERIFY: p334 (New EIN)]. The usual exam case is a sole proprietor who incorporates: the new corporation is a different taxpayer and needs its own number.

**Collecting the payee's number.** A business that will file an information return about a payee needs that payee's taxpayer identification number. It asks for it on Form W-9, Request for Taxpayer Identification Number and Certification [VERIFY: p583 (Payee's Identification Number)].

## Choosing and changing the tax year (1.2) {#ch02-tax-year}

A **tax year** is the annual accounting period for figuring taxable income. It is either a calendar year, which ends on December 31, or a fiscal year, which is any 12-month period that closes on the final day of a month other than December [VERIFY: usc26_441 ((d))] [VERIFY: usc26_441 ((e))]. A taxpayer may also elect a 52-53-week year that always ends on the same day of the week, either the last such day in a month or the such day nearest the end of a month [VERIFY: usc26_441 ((f)(1))]. A taxpayer that keeps no books, or has no annual accounting period, must use the calendar year [VERIFY: usc26_441 ((g))].

**Adopting a year.** A new taxpayer without a required year adopts its tax year by filing its first income tax return on that year. Applying for an EIN, filing an extension request or paying estimated tax does not adopt a year [VERIFY: p538 (Accounting Periods)].

<!-- FACT-CHECK: a tax year is adopted by filing the first income tax return using it, not by filing Form SS-4, an extension request, or paying estimated taxes | p538 (Accounting Periods) -->

**Partnerships: the required tax year.** A partnership's year is set by its partners, in this order [VERIFY: usc26_706 ((b)(1)(B))]:

1. **Majority interest year.** If one or more partners who share the same tax year together own more than 50 percent of partnership profits and capital, the partnership uses that year [VERIFY: usc26_706 ((b)(4)(A)(i))].
2. **Principal partners' year.** If there is no majority interest year, the partnership uses the year of all of its principal partners, meaning partners who each hold 5 percent or more of profits or capital [VERIFY: usc26_706 ((b)(3))].
3. **Least aggregate deferral.** If neither test produces a year, the regulations generally require the year that defers the smallest total amount of the partners' income, called the least aggregate deferral year [VERIFY: p538 (Least aggregate deferral of income)].

<!-- FACT-CHECK: the least aggregate deferral method (months of deferral times profits interest, summed for each candidate year; the lowest total wins) | p538 (Least aggregate deferral of income) -->

To run the least-aggregate-deferral test, take each partner's year in turn as the candidate. For each other partner, count the months from the end of the candidate year forward to the end of that partner's year, multiply by the partner's profits interest and add the results. The candidate with the lowest total wins [VERIFY: p538 (Least aggregate deferral of income)]. Example: three principal partners hold 45 percent (calendar year), 45 percent (year ending March 31) and 10 percent (year ending September 30). Test December 31: the March 31 partner defers 3 months, 0.45 x 3 = 1.35; the September 30 partner defers 9 months, 0.1 x 9 = 0.9; the total is 1.35 + 0.9 = 2.25. Test March 31: 0.45 x 9 = 4.05 and 0.1 x 6 = 0.6, a total of 4.05 + 0.6 = 4.65. Test September 30: 0.45 x 3 = 1.35 and 0.45 x 6 = 2.7, a total of 1.35 + 2.7 = 4.05. The calendar year has the lowest total, so the partnership uses it.

A partnership may use a different year if it shows a business purpose, and deferring income to the partners never counts as a business purpose [VERIFY: usc26_706 ((b)(1)(C))].

**S corporations and personal service corporations.** An S corporation must use a permitted year: the calendar year, a year elected under section 444, a 52-53-week year tied to one of those, or another year for which it shows a business purpose [VERIFY: p538 (S Corporation)]. A personal service corporation must use the calendar year unless it shows a business purpose for a different period, and again deferral of income to the owners is not a business purpose [VERIFY: usc26_441 ((i)(1))].

**The section 444 election.** A partnership, S corporation or personal service corporation can elect under section 444, on Form 8716, to use a year other than its required year [VERIFY: p538 (Section 444 Election)]. The deferral period of an adopted or changed year is generally limited to 3 months, and a partnership or S corporation that makes the election must make required payments, while a personal service corporation must make required distributions [VERIFY: p538 (Section 444 Election)].

<!-- FACT-CHECK: section 444 election made on Form 8716; deferral limits; required payments (partnership, S corporation) and required distributions (PSC) | p538 (Section 444 Election) -->

**Changing a year.** A taxpayer that wants to change its tax year generally asks for IRS approval on Form 1128, and a change produces a short tax year covering the months between the old year and the new one [VERIFY: p538 (Change in Tax Year)]. An electing S corporation that wants a year other than the calendar year asks on Form 2553 instead of Form 1128 [VERIFY: p538 (S Corporation)].

### Practice set: classification, EINs and tax years (Q15-Q28)

**Q15.** Absent any election, a domestic LLC with three members, all of whom have limited liability under state law, is classified for federal tax purposes as

A. a corporation, because its members are not personally liable
B. a disregarded entity owned by its largest member
C. a partnership, because it has two or more members
D. an association, until it files Form 2553

### Answer key
**Q15: C** — Correct: a domestic eligible entity with two or more members is a partnership by default [VERIFY: cfr26_301_7701_3 ((b)(1)(i))], whatever the members' liability. Why not the others: A applies the limited-liability test that governs foreign entities, not domestic ones; B gives a multi-member entity the default reserved for a single owner; D confuses Form 2553, the S election, with the default rules, which need no filing at all.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-check-the-box -->

**Q16.** A foreign eligible entity has two members, and under the law of the country where it was organized both members have limited liability. It files no election. How is it classified?

A. As an association taxable as a corporation by default
B. As a partnership, because it has two members
C. As a disregarded entity of its larger member
D. As a foreign trust that files no U.S. return

### Answer key
**Q16: A** — Correct: a foreign eligible entity whose members all have limited liability is an association by default [VERIFY: cfr26_301_7701_3 ((b)(2)(i))]. Why not the others: B applies the domestic head-count default, but a foreign entity is a partnership by default only if at least one member lacks limited liability; C gives a two-member entity the single-owner default; D invents a trust classification that the default rules never assign.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-check-the-box -->

**Q17.** A two-member LLC files Form 8832 on June 29, 2026, electing to be classified as an association, and enters January 15, 2026 as the effective date. On what date does the election take effect?

A. January 15, 2026
B. April 15, 2026
C. June 29, 2026
D. June 29, 2027

### Answer key
**Q17: B** — Correct: the effective date cannot be more than 75 days before the filing date, and a date chosen earlier than that takes effect 75 days before filing [VERIFY: cfr26_301_7701_3 ((c)(1)(iii))]; counting back, 29 days in June leave 75 - 29 = 46, the 31 days of May leave 46 - 31 = 15, and 15 days back from the end of April's 30 days is 30 - 15 = 15, so the election takes effect on April 15, 2026. Why not the others: A accepts a requested date that is more than 75 days before filing; C uses the filing date, which applies only when no effective date is entered; D confuses the 12-month limit on dates after filing with the rule for dates before filing.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-check-the-box -->

**Q18.** An LLC elected on Form 8832 to be classified as an association effective July 1, 2025. Its ownership has not changed since, and it has not asked the IRS for permission to change early. How long after July 1, 2025 must it wait before another elective change of classification can take effect?

A. 24 months
B. 36 months
C. 60 months
D. 120 months

### Answer key
**Q18: C** — Correct: after an elective change, the entity cannot change again by election during the 60 months after the election's effective date [VERIFY: cfr26_301_7701_3 ((c)(1)(iv))]; that is 12 x 5 = 60 months, or five full years, so the next change can take effect no earlier than July 1, 2030. Why not the others: A treats the waiting period as two years; B treats it as three years; D doubles the 60-month period.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-check-the-box -->

**Q19.** An LLC with three members wants to file Form 8832. The form may be signed by any of the following **EXCEPT**:

A. Each of the three members, signing as owners when the form is filed
B. A manager who has the power to make the election under the operating agreement
C. A member who has that power under local law or the operating agreement
D. The paid preparer who will sign the LLC's next Form 1065

### Answer key
**Q19: D** — Correct: Form 8832 must be signed by each member who is an owner when it is filed, or by an officer, manager or member who has the power to make the election under local law or the entity's documents [VERIFY: cfr26_301_7701_3 ((c)(2)(i))]; a paid preparer is none of those. Why not the others: A is permitted, because every owner may sign; B is permitted, because a manager with that power may sign; C is permitted, because a member with that power may sign for the entity.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-check-the-box -->

**Q20.** A two-member LLC that has never filed Form 8832 wants to be taxed as an S corporation starting in 2027. It meets every S corporation requirement. What must it file?

A. Form 8832 to become an association first, and then Form 2553 in a later tax year
B. A timely Form 2553, which also counts as an election to be an association
C. Form 8832 by itself, checking a box for S corporation status
D. Its first S corporation return, which serves as both elections

### Answer key
**Q20: B** — Correct: an eligible entity that timely elects S status is treated as having elected to be an association, so no separate Form 8832 is needed [VERIFY: cfr26_301_7701_3 ((c)(1)(v)(C))]. Why not the others: A adds a filing and a year's delay that the deemed election makes unnecessary; C misdescribes Form 8832, which chooses among association, partnership and disregarded status and does not make an S election; D treats a tax return as an election, when the S election is made on Form 2553 with every shareholder's consent.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-check-the-box -->

**Q21.** An LLC made a valid election on Form 8832 effective for 2026 but did not attach a copy to its 2026 return. As a result, the election

A. stays valid, but penalties may apply for leaving off the copy
B. is void, and the LLC keeps its default classification
C. is treated as made for the following year instead
D. stays valid if each member attaches a copy to a personal return

### Answer key
**Q21: A** — Correct: failing to attach the copy does not invalidate an otherwise valid election, but the party that failed to attach it may be subject to penalties [VERIFY: cfr26_301_7701_3 ((c)(1)(ii))]. Why not the others: B treats the attachment as a condition of the election, which the rules say it is not; C borrows a late-filing rule from the S election that does not apply here; D invents a duty for members, when the copy goes with the entity's own return if it files one.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-check-the-box -->

**Q22.** A sole proprietor must have an EIN in each of the following situations **EXCEPT** when she

A. hires her first employee and begins paying wages
B. must file an excise tax return for her business
C. must file a return for the retirement plan she sponsors for herself
D. has no employees and files no pension or excise returns

### Answer key
**Q22: D** — Correct: a sole proprietor needs an EIN if she pays wages to an employee or files pension or excise tax returns [VERIFY: p334 (Employer identification number (EIN))]; a sole proprietor with none of those can use her Social Security number. Why not the others: A triggers the requirement, because paying wages calls for an EIN; B triggers it, because excise tax returns call for an EIN; C triggers it, because pension returns call for an EIN.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-ein -->

**Q23.** A new partnership applied for an EIN by mailing Form SS-4, but the number has not arrived by the due date of its first Form 1065. What should the partnership do?

A. Wait to file until the IRS assigns the number, since no penalty runs in the meantime
B. Enter the managing partner's Social Security number in place of an EIN
C. File on time and write "Applied for" and the application date in the EIN space
D. File Form 8832 to obtain a temporary EIN for the first year

### Answer key
**Q23: C** — Correct: a business that has not received its EIN by the time a return is due files anyway and writes "Applied for" and the date it applied in the EIN space [VERIFY: p583 (When to apply)]. Why not the others: A lets a filing deadline pass, which can bring a late-filing penalty; B substitutes a Social Security number, which a business should not use in place of an EIN; D misdescribes Form 8832, which is a classification election and issues no number.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-ein -->

**Q24.** Your client ran a sole proprietorship with employees under its own EIN. In 2026 she incorporates the business, and the new corporation will take over the employees. Which statement about the EIN is correct?

A. The corporation keeps the proprietorship's EIN, because the employees did not change
B. The corporation uses your client's Social Security number until its first return is filed
C. The corporation generally needs a new EIN because the form of the business changed
D. The corporation must file Form 8832 before the IRS will assign it any number

### Answer key
**Q24: C** — Correct: a business may need a new EIN when its form of organization changes [VERIFY: p334 (New EIN)], and a corporation is a different taxpayer from the individual who ran the proprietorship. Why not the others: A ties the number to the workforce, when it belongs to the taxpayer; B puts an individual's Social Security number on a corporation's filings; D treats Form 8832 as a step in getting an EIN, but a state-law corporation has no classification to elect.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-ein -->

**Q25.** A partnership has four partners. Three individuals who each own 20 percent of profits and capital use the calendar year; a corporation that owns the other 40 percent uses a year ending June 30. The partnership has no business purpose for any other year and makes no section 444 election. What tax year must it use?

A. A year ending June 30, the year of its largest single partner
B. The calendar year as the majority interest year
C. Whichever year produces the least aggregate deferral
D. Any year it chooses on its first Form 1065

### Answer key
**Q25: B** — Correct: partners with the same year who together hold more than 50 percent of profits and capital set the majority interest year [VERIFY: usc26_706 ((b)(4)(A)(i))]; the calendar-year partners hold 20 + 20 + 20 = 60 percent, which is more than half. Why not the others: A looks at the largest single partner instead of the combined interest of partners who share a year; C skips to the third test, which applies only when the first two produce no year; D ignores that a partnership's year is set by reference to its partners.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-tax-year -->

**Q26.** A partnership has three principal partners and no majority interest year. Partner one holds 40 percent and uses the calendar year, partner two holds 40 percent and uses a year ending September 30, and partner three holds 20 percent and uses a year ending June 30. Applying the least aggregate deferral test, what is the aggregate deferral (profits interest times months of deferral, summed) for the tax year the partnership must adopt?

A. 1.2 months
B. 3 months
C. 3.6 months
D. 4.8 months

### Answer key
**Q26: B** — Correct: the candidate with the lowest total wins [VERIFY: p538 (Least aggregate deferral of income)]; for a September 30 year, the calendar-year partner defers 3 months, 0.4 x 3 = 1.2, and the June 30 partner defers 9 months, 0.2 x 9 = 1.8, so 1.2 + 1.8 = 3, which is lower than the June 30 total of 3.6 and the December 31 total of 4.8. Why not the others: A counts only the calendar-year partner's deferral and leaves out the June 30 partner; C is the June 30 candidate, 0.4 x 6 = 2.4 and 0.4 x 3 = 1.2, which is higher than the winning total; D is the December 31 candidate, 0.4 x 9 = 3.6 and 0.2 x 6 = 1.2, the highest of the three.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-tax-year -->

**Q27.** A personal service corporation that makes no section 444 election and elects no 52-53-week year must use

A. a fiscal year that ends in the month its owners prefer for their own planning
B. the same fiscal year as the largest client it serves under contract
C. the calendar year, unless it shows a business purpose for another year
D. any year it adopts on its first return, whether or not its owners use it

### Answer key
**Q27: C** — Correct: a personal service corporation's tax year is the calendar year unless it establishes a business purpose for a different period, and deferring income to its owners is not a business purpose [VERIFY: usc26_441 ((i)(1))]. Why not the others: A treats the owners' preference, which is a deferral motive, as enough; B ties the year to a client, which has no bearing on the rule; D gives a personal service corporation the free choice that a corporation without a required year would have.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-tax-year -->

**Q28.** A new C corporation that is not a personal service corporation wants a fiscal year ending June 30. All of the following statements about adopting that year are true **EXCEPT**:

A. Applying for its EIN on Form SS-4 by itself adopts the June 30 year
B. It adopts the year by filing its first income tax return using that year
C. Filing an extension request does not, by itself, adopt a tax year
D. Paying estimated tax on a June 30 schedule does not adopt the year

### Answer key
**Q28: A** — Correct: a taxpayer adopts a tax year by filing its first income tax return using that year, and filing Form SS-4 for an EIN does not adopt a year [VERIFY: p538 (Accounting Periods)]. Why not the others: B is true, because the first return is what adopts the year; C is true, because an extension request does not adopt a year; D is true, because paying estimated tax does not adopt a year either.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.2 | TEACH: ch02-tax-year -->

## Information returns: Forms W-4, W-2 and the 1099 series (1.3) {#ch02-information-returns}

An information return tells the IRS what a business paid someone, so the IRS can match it against the payee's own return. The business also gives the payee a copy.

**Employees: Forms W-4 and W-2.** Each new employee fills out Form W-4 so the employer knows how much income tax to withhold [VERIFY: p15 (W-4 request)]. A Form W-4 from an earlier year stays in effect until the employee gives a new one [VERIFY: p15 (Effective date of Form W-4)]. When an employee hands in a replacement, the employer must start using it no later than the start of the first pay period that ends 30 or more days after the form comes in [VERIFY: p15 (Effective date of Form W-4)]. A form that has been altered, such as one with the certification language crossed out, is invalid; the employer tells the employee, asks for a new one and meanwhile withholds as before under the last valid form, or, if there is none, as if the employee had checked Single or Married filing separately and made no other entries [VERIFY: p15 (Invalid Forms W-4)].

<!-- FACT-CHECK: invalid Form W-4 handling: use the earlier valid form; if none, withhold as Single or Married filing separately with no other entries | p15 (Invalid Forms W-4) -->

After the year ends, the employer reports each employee's wages and withholding on Form W-2. The employer furnishes Form W-2 to each employee and files Copy A with the Social Security Administration by January 31 of the following year [VERIFY: p15 (By January 31)]. When a deadline lands on a weekend or a legal holiday, it moves to the next business day [VERIFY: p15 (Calendar)].

**Nonemployees: Form 1099-NEC and Form 1099-MISC.** A business that pays someone who is not its employee for services generally reports the payments on Form 1099-NEC. Starting with payments made after 2025, the business reports once its payments to that person for the calendar year reach $2,000 [VERIFY: usc26_6041 ((a))]. The higher figure was set by Public Law 119-21, a reconciliation act passed in 2025 and widely referred to as the One, Big, Beautiful Bill Act (P.L. 119-21 from here on) [VERIFY: pl119_21 (§70433)]. The same threshold now governs reporting of payments for services [VERIFY: usc26_6041a ((a)(2))]. The threshold is indexed for inflation for calendar years after 2026 [VERIFY: usc26_6041 ((h))], so check the current figure for later years. Rents and other fixed or determinable payments made in the course of a trade or business use the same $2,000 test and are generally reported on Form 1099-MISC [VERIFY: usc26_6041 ((a))]. Count all of a payee's payments for the year together: two invoices of $1,500 and $700 make 1,500 + 700 = 2,200, which crosses the line.

The business must give the payee a statement by January 31 of the following year [VERIFY: usc26_6041 ((d))], and Form 1099-NEC is also filed with the IRS by January 31 [VERIFY: p15 (By January 31)].

**Getting the payee's number and backup withholding.** Before paying a contractor, ask for a completed Form W-9. If a payee will not provide a taxpayer identification number, the payer may have to withhold part of each reportable payment as backup withholding [VERIFY: p583 (Payee's Identification Number)]. For 2026 the backup withholding rate is 24 percent [VERIFY: p15 (Backup withholding)].

**Payment cards and payment apps: Form 1099-K.** A payment settlement entity reports payment card transactions and third-party network transactions on Form 1099-K [VERIFY: usc26_6050w ((a))]. For third-party network transactions, such as payments a seller receives through an online payment network, the settlement organization must report only if the payee received more than $20,000 for the year **and** had more than 200 such transactions [VERIFY: usc26_6050w ((e))]. P.L. 119-21 restored those two tests as if the lower threshold enacted in 2021 had never taken effect [VERIFY: pl119_21 (§70432)]. Payment card transactions have no such de minimis exception. And whether or not a Form 1099-K is issued, the seller's income is still taxable.

**The penalty for missing or wrong information returns.** For an information return required to be filed in 2027, which covers 2026 payments, the general penalty is $340 per return, reduced to $60 per return if the failure is corrected within 30 days after the required filing date [VERIFY: rp_2025_32 (§4.57)]. Calendar-year maximums apply and depend on whether the filer's average annual gross receipts exceed $5,000,000 [VERIFY: rp_2025_32 (§4.57)]. A middle tier applies to failures corrected later in the year; check the current Rev. Proc. for its date before using it. Example: a small business files 5 Forms 1099-NEC two weeks late and never files 2 others. The penalty is 5 x 60 = 300 plus 2 x 340 = 680, so 300 + 680 = 980.

## Hobby or business: the not-for-profit rules (1.3) {#ch02-hobby-rules}

An activity that is not engaged in for profit is a **hobby**, and section 183 limits its deductions. The rule applies to individuals and S corporations [VERIFY: usc26_183 ((a))]; the IRS applies it to partnerships, estates and trusts as well, but not to C corporations [VERIFY: p225 (Not-for-Profit Farming)].

**Is it a business?** All the facts count, and no single factor decides the question. The factors the IRS weighs include whether the activity is run in a businesslike manner, the time and effort put in, whether the owner depends on the income, whether losses come from circumstances beyond the owner's control or are normal for a start-up, whether methods are changed to improve profits, the owner's and advisors' knowledge, past success in similar activities and whether the activity makes a profit in some years [VERIFY: p225 (Not-for-Profit Farming)].

<!-- FACT-CHECK: profit-motive factors (businesslike manner, time and effort, dependence on income, losses beyond control or start-up, changed methods, expertise, past success, occasional profits) | p225 (Not-for-Profit Farming) -->

**The presumption.** An activity is presumed to be engaged in for profit for a year if its gross income exceeded its deductions in 3 or more of the 5 consecutive tax years ending with that year [VERIFY: usc26_183 ((d))]. For an activity that consists mainly of breeding, training, showing or racing horses, the test is 2 of 7 years [VERIFY: usc26_183 ((d))]. The presumption shifts the burden: the IRS can still show the activity is a hobby, but it has to prove it.

**Postponing the test.** A taxpayer starting a new activity can elect to delay the presumption determination until the close of the fourth tax year after the year the activity began (the sixth for horse activities) [VERIFY: usc26_183 ((e)(1))]. The election is made on Form 5213, generally within 3 years of the original due date of the first activity year's return, or 60 days after a written IRS notice proposing to disallow the deductions arrives, if that is sooner [VERIFY: p527 (Postponing decision)]. The price of the election is a longer period for the IRS to assess tax: the assessment period for the years covered stays open until at least 2 years after the original due date of the return for the final year of the 5-year (or 7-year) window [VERIFY: usc26_183 ((e)(4))]. Example: an activity that began in 2025 gets a determination no earlier than the close of 2025 + 4 = 2029.

**What a hobby does to the return in 2026.** The hobby's gross income is taxable. The expenses of carrying on the activity are not deductible, even by a taxpayer who itemizes [VERIFY: p225 (Not-for-Profit Farming)], because they are miscellaneous itemized deductions, and P.L. 119-21 made their suspension permanent for tax years beginning after 2017 [VERIFY: pl119_21 (§70110)]. So a hobby with $4,000 of income and $5,500 of expenses adds the full $4,000 to income, and the $5,500 is lost; there is no offsetting loss.

<!-- FACT-CHECK: an individual's not-for-profit activity expenses cannot be deducted even by itemizers; the hobby income is still reported | p225 (Not-for-Profit Farming) -->

### Practice set: information returns and the hobby rules (Q29-Q40)

**Q29.** For services performed for its trade or business, a business must generally file Form 1099-NEC for a nonemployee it paid in calendar year 2026 if the payments to that person for the year total at least

A. $2,000
B. $5,000
C. $10,000
D. $20,000

### Answer key
**Q29: A** — Correct: a payer reports nonemployee pay once a person's total for the calendar year reaches $2,000, a figure that took effect for payments made after 2025 [VERIFY: usc26_6041 ((a))] [VERIFY: pl119_21 (§70433)]. Why not the others: B is the direct-sales threshold for consumer products sold for resale, a different reporting rule; C is the cash amount that, when exceeded, triggers Form 8300, not Form 1099-NEC; D is the dollar test a payment network applies before issuing Form 1099-K.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-information-returns -->

**Q30.** In 2026 your client's business paid four unincorporated independent contractors for services: the first received $1,200 in March and $900 in October; the second received a single payment of $1,950; the third received a single payment of $2,000; and the fourth received $1,400 in May and $500 in November. Each gave a valid Form W-9, and none had tax withheld. How many Forms 1099-NEC must your client file for 2026?

A. 1
B. 2
C. 3
D. 4

### Answer key
**Q30: B** — Correct: payments to each person are added for the year and reported when they total $2,000 or more [VERIFY: usc26_6041 ((a))]; the first contractor received 1,200 + 900 = 2,100 and the third received exactly 2,000, while the fourth received 1,400 + 500 = 1,900 and the second 1,950, so the count is 1 + 1 = 2. Why not the others: A counts only the single $2,000 payment and forgets to add the first contractor's two payments together; C treats the second contractor's $1,950 as reportable even though it is below the threshold; D files for every contractor regardless of the amount paid.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-information-returns -->

**Q31.** A small business with average annual gross receipts well under $5,000,000 had to file 12 Forms 1099-NEC for 2026. It filed 9 of them 20 days after the required filing date and never filed the other 3, with no reasonable cause. Using the 2026 per-return amounts for returns required to be filed in 2027, what is its information return penalty?

A. $720
B. $1,560
C. $3,240
D. $4,080

### Answer key
**Q31: B** — Correct: returns corrected within 30 days cost $60 each and returns never filed cost the general $340 each [VERIFY: rp_2025_32 (§4.57)], so 9 x 60 = 540 and 3 x 340 = 1,020, and 540 + 1,020 = 1,560. Why not the others: A charges the $60 rate on all twelve returns, 12 x 60 = 720, ignoring that three were never filed; C swaps the two rates, 9 x 340 = 3,060 and 3 x 60 = 180, for 3,060 + 180 = 3,240; D charges the general rate on all twelve, 12 x 340 = 4,080, ignoring the reduction for the nine filed within 30 days.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-information-returns -->

**Q32.** An employer must furnish Forms W-2 to its employees, and file Copy A with the Social Security Administration, by

A. January 31 of the following year
B. February 15 of the following year
C. February 28 of the following year
D. March 31 of the following year

### Answer key
**Q32: A** — Correct: Forms W-2 go to employees, and Copy A goes to the Social Security Administration, by January 31 of the year after the wages were paid [VERIFY: p15 (By January 31)]. Why not the others: B is the date by which some Forms 1099, not Form W-2, may be furnished to payees; C is the paper-filing date for Forms 1099 other than Form 1099-NEC; D is the electronic-filing date for those other Forms 1099, not the Form W-2 deadline.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-information-returns -->

**Q33.** An employee whose old Form W-4 is on file hands her employer a replacement 2026 Form W-4. At the latest, the employer must start using the new form with the first pay period that ends how many days after the form comes in?

A. 10 days
B. 15 days
C. 30 days
D. 45 days

### Answer key
**Q33: C** — Correct: when an employee replaces an existing Form W-4, the employer must begin using it no later than the start of the first pay period that ends 30 or more days after the form comes in [VERIFY: p15 (Effective date of Form W-4)]. Why not the others: A shortens the period to 10 days, which the rule does not require; B shortens it to 15 days, also shorter than the rule allows; D stretches it to 45 days, later than the rule permits.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-information-returns -->

**Q34.** An employee who has a valid Form W-4 on file gives the employer a new Form W-4 on which she has crossed out the statement certifying that the form is correct. What should the employer do?

A. Treat it as invalid, ask for a new one and keep using the earlier valid form
B. Use the new form as submitted, because an employee may change her withholding at any time
C. Stop withholding income tax until the employee provides a corrected form
D. Withhold at the backup withholding rate until the employee provides a corrected form

### Answer key
**Q34: A** — Correct: removing the certification language makes a Form W-4 invalid; the employer tells the employee, asks for a valid form and meanwhile withholds as it did under the earlier valid Form W-4 [VERIFY: p15 (Invalid Forms W-4)]. Why not the others: B honors a form that the alteration has made invalid; C stops withholding altogether, which the rules never permit for an invalid form; D applies backup withholding, which is for nonemployee payments when a payee's number is missing, not for wages.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-information-returns -->

**Q35.** In 2026 your client, who sells handmade jewelry, received $26,000 through an online third-party payment network in 150 separate transactions. She accepted no payment cards. Which statement is correct?

A. The network must issue her a Form 1099-K, because her payments exceeded $20,000
B. No Form 1099-K is required, but she must still report the income
C. The network must issue a Form 1099-K, because her payments were at least $2,000
D. She reports nothing unless a Form 1099-K is issued to her

### Answer key
**Q35: B** — Correct: a third-party settlement organization must report only if the payee received more than $20,000 and had more than 200 such transactions [VERIFY: usc26_6050w ((e))]; 150 transactions fail the second test, but the sales are taxable income either way. Why not the others: A applies only the dollar test and skips the transaction-count test; C uses the Form 1099-NEC threshold, which does not govern Form 1099-K; D treats the information return as the source of the tax, when income is taxable whether or not it is reported to the IRS.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-information-returns -->

**Q36.** A new independent contractor refuses to give your client a taxpayer identification number on Form W-9, and your client expects to pay her $5,000 for services in 2026. Your client should

A. withhold 24 percent of each payment as backup withholding
B. stop paying her until she provides the number
C. treat her as an employee and withhold under the Form W-4 rules
D. pay her in full and skip the Form 1099-NEC, since there is no number to report

### Answer key
**Q36: A** — Correct: a payer whose payee does not provide a taxpayer identification number may have to withhold part of each reportable payment as backup withholding [VERIFY: p583 (Payee's Identification Number)], and the 2026 backup withholding rate is 24 percent [VERIFY: p15 (Backup withholding)]. Why not the others: B invents a duty to stop payment, which the rules do not impose; C turns a contractor into an employee because of a missing number, when worker status depends on the relationship, not on the paperwork; D drops the information return, which is still required, and ignores backup withholding.

<!-- FORMAT: incomplete -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-information-returns -->

**Q37.** Your client has bred and shown horses since 2020. Gross income exceeded deductions in 2021 and 2025 and fell short in 2020, 2022, 2023, 2024 and 2026. For 2026, does the profit presumption of section 183 apply?

A. No, because gross income exceeded deductions in fewer than 3 of the last 5 years
B. No, because the activity had a loss in 2026 itself
C. No, because horse activities do not qualify for the presumption
D. Yes, because 2 of the 7 years ending with 2026 were profit years

### Answer key
**Q37: D** — Correct: for an activity consisting mainly of breeding, training, showing or racing horses, the presumption uses 2 profit years out of the 7 consecutive years ending with the current year [VERIFY: usc26_183 ((d))]; the years 2020 through 2026 include 2021 and 2025, which is 2 of 7. Why not the others: A applies the general 3-of-5 test that the horse rule replaces; B adds a requirement that the current year itself be profitable, which the presumption does not have; C reverses the special horse rule, which gives these activities a longer window rather than none.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-hobby-rules -->

**Q38.** The not-for-profit activity rules of section 183 do **NOT** apply to

A. a regular C corporation
B. an individual
C. an S corporation
D. a partnership

### Answer key
**Q38: A** — Correct: section 183 is written for individuals and S corporations [VERIFY: usc26_183 ((a))], and the IRS also applies the not-for-profit limits to partnerships, estates and trusts, but not to corporations other than S corporations [VERIFY: p225 (Not-for-Profit Farming)]. Why not the others: B is covered, because individuals are named in the statute; C is covered, because S corporations are named in the statute as well; D is covered, because the limits reach partnerships too.

<!-- FORMAT: except -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-hobby-rules -->

**Q39.** Your client, a single individual, makes pottery as a hobby that is not engaged in for profit. In 2026 the pottery activity brought in $6,500 of gross income and had $8,200 of expenses. Her adjusted gross income before counting the pottery is $70,000. What is her 2026 adjusted gross income?

A. $61,800
B. $68,300
C. $70,000
D. $76,500

### Answer key
**Q39: D** — Correct: hobby gross income is taxable, and hobby expenses cannot be deducted even by a taxpayer who itemizes [VERIFY: p225 (Not-for-Profit Farming)] [VERIFY: pl119_21 (§70110)], so 70,000 + 6,500 = 76,500. Why not the others: A deducts the expenses and leaves out the income, 70,000 - 8,200 = 61,800; B treats the activity as a business with a deductible loss, 6,500 - 8,200 = -1,700 and 70,000 - 1,700 = 68,300; C lets the expenses wipe out the income, a result the permanent suspension of these deductions no longer allows.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-hobby-rules -->

**Q40.** Your client began a dog-breeding activity in 2026, its first year, and expects losses at first. She is considering Form 5213. Which statement about that election is correct?

A. It must be filed with her 2026 return, or it is lost for good
B. It makes the activity a business for each year it is in effect
C. It delays the profit-presumption determination until the close of 2030
D. It lets her deduct the losses without limit while the test is postponed

### Answer key
**Q40: C** — Correct: the election postpones the determination until the close of the fourth tax year after the year the activity began [VERIFY: usc26_183 ((e)(1))], so 2026 + 4 = 2030, and in exchange the IRS's time to assess tax for those years is extended [VERIFY: usc26_183 ((e)(4))]. Why not the others: A sets the wrong deadline, since Form 5213 is generally due within 3 years after the first year's return due date or within 60 days of an IRS notice if earlier; B confuses a postponement with a decision, because the activity can still fail the presumption; D misstates the effect, which delays the determination but does not unlock the deductions.

<!-- FORMAT: direct -->
<!-- TAG: d1 | OUTLINE: 1.3 | TEACH: ch02-hobby-rules -->
