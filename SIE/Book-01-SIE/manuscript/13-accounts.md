<!-- drafting-notes
Chapter 13, SIE Task 14 (drafted 2026-10-22). Outline 3.2.1 (account types) and 3.2.2
(registrations), section s3, 40 items. Every VERIFY names a file in tools/refcache/;
files fetched 2026-10-22 for this chapter are listed in tools/refcache/_pending/13-accounts.json.
Written fresh: short outline headings only, no rule text copied, generic roles only
(no fictional names). Rule currency: T+1 (15c6-1); IRA, 401(k) and RMD figures print
their tax year (2026, the latest IRS-published year as of October 22, 2026) plus a
check-irs.gov hedge; they are high-risk rows (sme/00-high-risk.md rows 10-12).
Day trading: controller ruling 2026-10-13 (high-risk row 18) = teach as in transition,
dated; no item keys on the old $25,000 figure or on the new standard's details.
529 and ABLE appear from the account angle only (owner, beneficiary, tax treatment at
outline depth); Ch10 owns product features. KYC (Rule 2090) is a pointer to Ch15.
-->

# Chapter 13: Customer Accounts and Registrations

Every trade starts with an account, and the exam expects you to know what kind of account a customer has, whose name is on it, and who is allowed to give orders in it. This chapter covers outline topics 3.2.1 and 3.2.2. The first half sorts accounts by what they let the customer do: pay in full or borrow, trade options, hand over discretion, pay by the trade or by the year, and save for school. The second half sorts accounts by who owns them: one person, two or more people, a business, a trust, an estate, a minor, or a retirement plan. Retirement accounts carry dollar limits and ages that the IRS sets and changes. Where a figure changes, this chapter names its tax year and tells you where to check it.

## Opening an account: what the firm records (3.2.1) {#ch13-opening}

FINRA Rule 4512 lists the account information a member firm must keep. For every account, the firm records: [VERIFY: finra_rule_4512.txt (a)(1)]

- the customer's name and residence, and whether the customer is of legal age;
- the registered person responsible for the account (not required for an institutional account);
- the signature of a partner, officer or manager showing that the firm accepted the account under its own policies;
- for a corporation, partnership or other entity, the names of the people allowed to act for it; and
- the name and contact details of a **trusted contact person**, who must be at least 18 years old (not required for an institutional account). [VERIFY: finra_rule_4512.txt (a)(1)(F)]

For an account that is not institutional, the firm also makes reasonable efforts, before the first trade settles, to get the customer's tax identification or Social Security number, occupation and employer, and whether the customer is associated with another FINRA member firm. [VERIFY: finra_rule_4512.txt (a)(2)]

The trusted contact is someone the firm may call about possible financial exploitation, or to confirm the customer's health, contact details or legal guardian. The firm tells the customer in writing that it may make that call. A customer who declines to name anyone does not lose the account: the firm may open it as long as it made reasonable efforts to get a name. [VERIFY: finra_rule_4512.txt (Supplementary Material .06(a)-(b))] The trusted contact is not a co-owner and cannot place trades. Chapter 16 covers the temporary holds a firm may place when it suspects exploitation of an older or vulnerable customer.

An **institutional account** under Rule 4512 belongs to a bank, savings and loan, insurance company, registered investment company, registered investment adviser, or any other person with total assets of at least $50 million. [VERIFY: finra_rule_4512.txt (c)(1)-(3)] Updated account information is kept for at least six years after each update, and the last version for at least six years after the account closes. [VERIFY: finra_rule_4512.txt (Supplementary Material .01)]

Rule 4512 is the record. The duty behind it is FINRA Rule 2090, Know Your Customer: the firm uses reasonable diligence, when it opens an account and for as long as it keeps it, to learn the essential facts about each customer and about the authority of anyone acting for that customer. [VERIFY: finra_rule_2090.txt] Chapter 15 covers Rule 2090 with the suitability and best-interest rules.

## Cash accounts (3.2.1) {#ch13-cash}

In a **cash account** the customer pays the full price of every purchase. The firm may buy for the customer when the money is already in the account, or when it accepts in good faith the customer's promise to pay in full promptly, without planning to sell first. [VERIFY: ecfr_12cfr220.txt (§ 220.8(a)(1))] Regulation T, the Federal Reserve Board's rule on credit extended by broker-dealers, sets the deadline.

- **Payment period.** Regulation T defines it as the number of business days in the standard settlement cycle plus two business days. [VERIFY: ecfr_12cfr220.txt (§ 220.2 Payment period)] The standard cycle is now T+1, so the payment period works out to three business days after the trade date. [VERIFY: ecfr_17cfr240_15c6_1.txt (a)] The firm must get full payment within one payment period. [VERIFY: ecfr_12cfr220.txt (§ 220.8(b)(1))]
- **If the customer does not pay.** The firm must promptly cancel or liquidate the unpaid purchase. It may choose to disregard an unpaid amount of $1,000 or less. [VERIFY: ecfr_12cfr220.txt (§ 220.8(b)(4) Cancellation; liquidation; minimum amount)] A firm may also apply to its examining authority to extend the period in exceptional circumstances. [VERIFY: ecfr_12cfr220.txt (§ 220.8(d) Extension of time periods)]
- **Freeriding and the 90-day freeze.** A customer who buys and then sells the same security before paying for it is using the sale to pay for the purchase. When that happens, the customer loses the right to delay payment past the trade date for 90 calendar days. [VERIFY: ecfr_12cfr220.txt (§ 220.8(c) 90 day freeze)] During the freeze, the money has to be in the account when the customer buys.

**Worked example.** A customer buys stock in a cash account on a Monday, and no holiday falls in the week. The trade settles Tuesday (T+1). The payment period is 1 + 2 = 3 business days, so Regulation T's deadline for full payment is Thursday.

<!-- FACT-CHECK: a Monday trade with no holiday that week settles Tuesday and the payment period ends Thursday | ecfr_12cfr220.txt (§ 220.2 Payment period) with ecfr_17cfr240_15c6_1.txt (a) -->

### Practice set: opening an account and cash accounts (Q1-Q6)

**Q1.** A broker-dealer opens a retail account for a new customer. Before the first trade settles, which fact must the firm make reasonable efforts to obtain under Rule 4512?

A. The customer's credit score from a consumer reporting agency
B. A list of the customer's accounts at other broker-dealers
C. Whether the customer is associated with another FINRA member firm
D. The customer's federal income tax returns for the past two years

### Answer key
**Q1: C** — Correct: for a non-institutional account, the firm makes reasonable efforts before the first settlement to learn the customer's tax ID, occupation and employer, and whether the customer is an associated person of another member [VERIFY: finra_rule_4512.txt (a)(2)(A)-(C)]. Why not the others: A names a credit report, which Rule 4512 does not list; B asks for outside account details that the rule does not require; D asks for tax returns when the rule asks only for the tax identification number.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-opening -->

**Q2.** A new customer declines to name a trusted contact person when opening an individual account. What may the firm do?

A. Open the account, having made reasonable efforts to obtain a name
B. Open the account but block purchases until a name is supplied
C. Name the customer's spouse as the trusted contact from its own records
D. Decline the account, because the trusted contact is a condition of opening it

### Answer key
**Q2: A** — Correct: the absence of a trusted contact does not stop a firm from opening or keeping an account, provided it made reasonable efforts to get one [VERIFY: finra_rule_4512.txt (Supplementary Material .06(b))]. Why not the others: B invents a trading block that the rule does not impose; C has the firm choose a contact the customer never named; D treats the trusted contact as mandatory when the rule allows the account to open without one.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-opening -->

**Q3.** A corporation opens a brokerage account. Beyond the information kept for every account, what must the firm record because the customer is a legal entity?

A. The corporation's most recent audited financial statements
B. The home addresses of each of the corporation's shareholders
C. The names of the corporation's outside auditors and lawyers
D. The names of the people authorized to transact business for it

### Answer key
**Q3: D** — Correct: when the customer is a corporation, partnership or other entity, the firm records the names of the persons authorized to transact business for it [VERIFY: finra_rule_4512.txt (a)(1)(E)]. Why not the others: A asks for financial statements, which Rule 4512 does not list; B reaches the owners, when the rule asks who may act for the entity; C names service providers who have no authority over the account.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-opening -->

**Q4.** A customer buys stock in a cash account on a Monday, and no holiday falls that week. Under Regulation T, by which day must the firm receive full payment?

A. Tuesday, the settlement date
B. Wednesday
C. Friday
D. Thursday

### Answer key
**Q4: D** — Correct: the payment period is the settlement cycle plus two business days, and under T+1 that is 1 + 2 = 3 business days after the Monday trade [VERIFY: ecfr_12cfr220.txt (§ 220.2 Payment period); ecfr_17cfr240_15c6_1.txt (a)]. Why not the others: A stops at settlement and leaves out Regulation T's two extra business days; B adds one extra day instead of two; C counts from the former T+2 cycle, which ended in 2024.

<!-- FACT-CHECK: a Monday trade with no holiday that week settles Tuesday and the payment period ends Thursday | ecfr_12cfr220.txt (§ 220.2 Payment period) with ecfr_17cfr240_15c6_1.txt (a) -->
<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-cash -->

**Q5.** In a cash account, a customer buys shares and sells them two days later, before paying for the purchase. What consequence does Regulation T attach to this?

A. For 90 calendar days, the customer loses the right to pay after the trade date
B. The account is converted to a margin account until the customer pays
C. The customer must keep $2,000 of equity in the account for one year
D. The firm must report the trade to FINRA as a manipulative transaction

### Answer key
**Q5: A** — Correct: selling a security that was not paid for withdraws the privilege of delaying payment beyond the trade date for 90 calendar days [VERIFY: ecfr_12cfr220.txt (§ 220.8(c) 90 day freeze)]. Why not the others: B invents a conversion to margin, which needs the customer's own margin agreement; C borrows FINRA's margin minimum, which has nothing to do with a cash-account freeze; D treats the sale as a reportable manipulation, when Regulation T's remedy is the freeze.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-cash -->

**Q6.** A cash-account customer has not paid for a purchase by the end of the payment period, and the firm has no extension. What must the firm do?

A. Lend the customer the purchase price and charge interest on it
B. Wait until the customer's next deposit and apply it to the purchase
C. Promptly cancel or liquidate the unpaid purchase
D. Move the position into the firm's own inventory account

### Answer key
**Q6: C** — Correct: when full payment is not received in time, the firm must promptly cancel or otherwise liquidate the transaction [VERIFY: ecfr_12cfr220.txt (§ 220.8(b)(4))]. Why not the others: A turns a cash account into a loan, which needs a margin account; B leaves the purchase unpaid past the deadline; D has the firm absorb the trade instead of canceling or selling it out.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-cash -->

## Margin accounts (3.2.1) {#ch13-margin}

In a **margin account** the firm lends the customer part of the purchase price, and the securities bought serve as collateral for the loan. Two sets of rules apply, and the stricter one wins.

- **Regulation T: initial margin.** For a margin equity security, the Federal Reserve Board sets the required margin at 50% of current market value. [VERIFY: ecfr_12cfr220.txt (§ 220.12(a) Supplement: margin requirements)] A customer buying $10,000 of stock must deposit at least half of it, and the firm may lend the rest. A margin call has to be met within one payment period. [VERIFY: ecfr_12cfr220.txt (§ 220.4 margin call within one payment period)]
- **FINRA Rule 4210: the $2,000 minimum.** For new transactions the customer must deposit at least the greater of the Regulation T amount, the maintenance amount, or equity of $2,000. There is one exception: the customer never has to deposit more cash than the cost of the purchase. [VERIFY: finra_rule_4210.txt (b)(1)-(4)]
- **FINRA Rule 4210: maintenance.** After the purchase, equity in the account must stay at or above 25% of the current market value of the margin securities held long. [VERIFY: finra_rule_4210.txt (c)(1)] Firms may set higher requirements of their own. [VERIFY: finra_investor_intraday_margin.txt (higher requirements)]

**Worked example.** A customer opens a new margin account and buys $3,000 of stock. Regulation T alone would require half of $3,000, or $1,500. Rule 4210 requires equity of at least $2,000, and $2,000 does not exceed the $3,000 cost, so the customer deposits $2,000. Had the purchase cost $1,600, the customer would deposit $1,600, because the deposit never has to exceed the cost.

**Day trading: a rule in transition.** For years, FINRA treated a customer who day traded often as a "pattern day trader" and required at least $25,000 of equity. FINRA Regulatory Notice 26-10 (April 20, 2026) replaced that whole framework with intraday margin standards: no trade-count designation and no $25,000 minimum; instead, the firm checks that equity covers the account's open positions during the trading day. The amendments took effect June 4, 2026, and firms may phase them in until October 20, 2027, so some firms still apply the old rules today. [VERIFY: finra_notice_26_10.txt (Summary; Effective Date; Phase-in Period)] [VERIFY: finra_investor_intraday_margin.txt] The exam outline was written before this change. As of October 2026, ask which standard a firm applies, and check finra.org for the current rule.

<!-- FACT-CHECK CLOSED: the PDT and $25,000 framework replaced effective June 4, 2026, phase-in to October 20, 2027 | finra_notice_26_10.txt l.7-38; controller ruling 2026-10-13, high-risk row 18; no item keys on either standard -->

### Practice set: margin accounts (Q7-Q10)

**Q7.** A customer buys $18,000 of a margin-eligible stock in a margin account. What is the smallest deposit Regulation T requires?

A. $4,500
B. $9,000
C. $13,500
D. $18,000

### Answer key
**Q7: B** — Correct: Regulation T's initial requirement for a margin equity security is 50% of market value, and 18,000 x 0.50 = 9,000, which is also above FINRA's $2,000 minimum [VERIFY: ecfr_12cfr220.txt (§ 220.12(a))]. Why not the others: A applies the 25% maintenance figure to a new purchase; C requires three quarters of the price, which no margin rule sets; D is full payment, which is how a cash account works.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-margin -->

**Q8.** Which body sets the initial margin percentage that Regulation T requires on a stock purchase?

A. FINRA, through its Rule 4210
B. The SEC, through its net capital rule
C. Each clearing firm, through its own house policy
D. The Federal Reserve Board

### Answer key
**Q8: D** — Correct: Regulation T is the Federal Reserve Board's rule on credit by broker-dealers, and its supplement sets the 50% initial requirement [VERIFY: ecfr_12cfr220.txt (§ 220.12)]. Why not the others: A sets the $2,000 minimum and maintenance margin, not Regulation T's percentage; B confuses margin credit with a firm's own capital requirements; C describes house requirements, which may be stricter but do not set the federal figure.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-margin -->

**Q9.** A customer opens a new margin account and buys $3,000 of stock. What is the smallest deposit that satisfies both Regulation T and FINRA Rule 4210?

A. $750
B. $1,500
C. $2,000
D. $3,000

### Answer key
**Q9: C** — Correct: Regulation T alone would require half of 3,000, or 1,500, but Rule 4210 requires equity of at least $2,000, and that amount is below the purchase cost [VERIFY: finra_rule_4210.txt (b)(4)]. Why not the others: A applies the 25% maintenance level to a new purchase; B stops at Regulation T and ignores FINRA's $2,000 floor; D requires full payment, which a margin account does not.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-margin -->

**Q10.** What does FINRA Rule 4210's maintenance requirement for a long margin position measure?

A. Whether the deposit equaled half the purchase price on the trade date
B. Whether equity stays at least 25% of the securities' current market value
C. Whether the loan balance is under the firm's own lending limit for the customer
D. Whether the customer made a margin deposit within one payment period

### Answer key
**Q10: B** — Correct: maintenance margin is equity of at least 25% of the current market value of the margin securities held long, checked after the purchase as prices move [VERIFY: finra_rule_4210.txt (c)(1)]. Why not the others: A is Regulation T's initial requirement, which applies when the position is opened; C describes a firm's credit limit, not the maintenance test; D is Regulation T's deadline for meeting a margin call.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-margin -->

## Options accounts (3.2.1) {#ch13-options}

A customer cannot trade listed options just because the account is open. FINRA Rule 2360 adds three steps. [VERIFY: finra_rule_2360.txt (b)(16) Opening of Accounts]

1. **Disclosure.** The firm furnishes the options disclosure document before it accepts an options order or approves the account. [VERIFY: finra_rule_2360.txt (b)(16)(A)]
2. **Diligence and approval.** The firm gathers the customer's investment objectives, employment, income, net worth, liquid net worth, marital status, dependents, age and investment experience. Then a branch office manager or an options-qualified principal approves or disapproves the account in writing. If the branch manager is not options-qualified, an options principal must act on the approval within ten business days. [VERIFY: finra_rule_2360.txt (b)(16)(B)]
3. **Agreement.** Within 15 days after approval, the firm obtains the customer's written agreement to follow FINRA's options rules. For a customer who is a natural person, the firm also sends the background and financial information on file for the customer to verify within 15 days after approval. [VERIFY: finra_rule_2360.txt (b)(16)(C) Verification; (D) Account Agreement]

So the order is: disclosure document, then approval, then the signed agreement. Because the agreement is due within 15 days after approval, it is not one of the conditions the rule sets for accepting the first order; those are the disclosure document and the approval. Chapter 8 covers options themselves.

## Discretionary authority (3.2.1) {#ch13-discretion}

An account is **discretionary** when the customer lets a registered person decide which security to buy or sell, or how many shares, without asking first. In a **non-discretionary** account the customer approves each of those choices. FINRA Rule 3260 sets the conditions. [VERIFY: finra_rule_3260.txt (b)]

- The customer gives prior written authorization naming the individual or individuals who may exercise discretion, and the firm accepts the account in writing.
- The firm, or a person it designates, approves each discretionary order promptly in writing and reviews discretionary accounts often enough to catch trades that are excessive in size or frequency for the customer's situation. [VERIFY: finra_rule_3260.txt (a), (c)]
- Rule 4512 adds a recordkeeping step: the firm keeps the dated signature of each associated person allowed to exercise discretion in the account. [VERIFY: finra_rule_4512.txt (a)(3)]

**Time and price only.** When the customer names the security, the side (buy or sell) and the amount, and leaves only the time or price to the registered person, that is not discretion under these rules. Such authority lasts only until the end of the business day it was given, unless the customer authorizes a longer period in writing. [VERIFY: finra_rule_3260.txt (d)]

A trading authorization or power of attorney given to someone other than the registered person (a relative, for example) is a separate document. Under Rule 2090 the firm must know the authority of each person who acts for a customer. [VERIFY: finra_rule_2090.txt]

### Practice set: options accounts and discretion (Q11-Q15)

**Q11.** A firm is opening an account for a customer who wants to buy listed calls. Before it may accept that first options order, what must have happened?

A. The customer has received the options disclosure document and the account is approved for options
B. The customer has returned a signed options agreement and passed a firm knowledge test
C. The firm has received FINRA's approval of the customer's options application
D. The customer has deposited at least $2,000 in a margin account

### Answer key
**Q11: A** — Correct: an options order may not be accepted unless the customer has been furnished the disclosure document and the account has been approved for options trading [VERIFY: finra_rule_2360.txt (b)(16)(A)]. Why not the others: B moves the written agreement ahead of the first trade, when the firm has 15 days after approval to obtain it, and adds a test the rule does not require; C gives FINRA a role in approving individual accounts, which the firm's own principal performs; D borrows the margin minimum, which a customer buying calls does not need.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-options -->

**Q12.** A branch office manager who is not options-qualified approves a customer's options account. What else does Rule 2360 require?

A. A second branch manager must countersign the approval the same day
B. An options principal must approve or disapprove it within ten business days
C. The customer must sign the options agreement before any trade is placed
D. The firm must file the approval with FINRA within 15 days

### Answer key
**Q12: B** — Correct: when the approving branch manager is not an options principal, the approval goes to an options-qualified principal for approval or disapproval within ten business days [VERIFY: finra_rule_2360.txt (b)(16)(B)]. Why not the others: A adds a second manager instead of the qualified principal the rule calls for; C moves the agreement ahead of trading, when it is due within 15 days after approval; D invents a filing with FINRA that the rule does not require.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-options -->

**Q13.** A registered representative wants to choose which stocks to buy for a customer, and in what amounts, without calling the customer first. What does FINRA Rule 3260 require before the representative may do this?

A. An oral approval from the customer, noted in the account file the same day
B. The customer's prior written authorization, and the firm's written acceptance of the account
C. A branch manager's approval of each trade after it settles
D. A letter from the customer's attorney confirming the customer's capacity

### Answer key
**Q13: B** — Correct: discretion over the security or the amount needs the customer's prior written authorization naming the person, and the firm must accept the account in writing [VERIFY: finra_rule_3260.txt (b)]. Why not the others: A relies on an oral grant, when the rule requires a written one; C reviews trades after the fact instead of authorizing the account first; D adds a legal letter that the rule does not ask for.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-discretion -->

**Q14.** A customer tells a representative: "Buy 400 shares of the stock we discussed today, and use your judgment on when and at what price." No written authorization is on file. How is this order treated?

A. As discretion over the security, which needs written authorization before it is entered
B. As an unsolicited order that the firm must mark as a market order
C. As time-and-price discretion, which is valid through the end of that business day
D. As a standing instruction that the representative may repeat each day until canceled

### Answer key
**Q14: C** — Correct: the customer chose the security, the side and the amount, leaving only time and price, which is not discretion under Rule 3260; that authority lasts only until the end of the business day it was given [VERIFY: finra_rule_3260.txt (d)]. Why not the others: A ignores that the customer named the security and the amount; B confuses who chose the trade with the order type; D stretches a one-day authority into a standing one without the written authorization a longer period needs.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-discretion -->

**Q15.** For a discretionary account, which record does Rule 4512 add to the information kept for every account?

A. A copy of the customer's will or trust document
B. The customer's annual written approval of the account's performance
C. The dated signature of each associated person authorized to exercise discretion
D. A list of every security the customer has forbidden the representative to buy

### Answer key
**Q15: C** — Correct: for discretionary accounts the firm keeps a record of the dated signature of each named associated person authorized to exercise discretion [VERIFY: finra_rule_4512.txt (a)(3)]. Why not the others: A asks for estate documents that have nothing to do with discretion; B invents an annual performance sign-off; D describes a restriction list, which is a handling instruction rather than the record the rule names.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-discretion -->

## Fee-based and commission accounts (3.2.1) {#ch13-fees}

Customers pay for accounts in two main ways.

- **Commission (transaction-based).** The customer pays a commission when a particular transaction happens, such as buying a security. [VERIFY: investor_gov_ib_opening_advisory_account.txt (Commissions)] No trades, no commissions.
- **Fee-based (asset-based).** The customer pays a fee figured on the value of the assets in the account. That fee keeps running whether or not the account trades. [VERIFY: investor_gov_ib_opening_advisory_account.txt (Client fees)]

A **wrap account** bundles management, brokerage and administrative costs into one fee, generally a percentage of the account's total market value. [VERIFY: investor_gov_wrap_account.txt]

Neither model is better in general. The question is fit. A customer who trades rarely may pay more in a fee-based account than in commissions, because the fee is charged even in quiet years. A customer who trades often may pay less under one asset-based fee than under a commission on every trade. The firm's relationship summary and the adviser's brochure explain how fees are charged and the conflicts each model creates. [VERIFY: investor_gov_ib_opening_advisory_account.txt (relationship summary; brochure)] Chapter 15 covers Form CRS and the best-interest standard.

## Educational accounts (3.2.1) {#ch13-education}

Chapter 10 covers 529 plans and ABLE accounts as products. Here the questions are about the account itself: who owns it, who benefits, and how it is taxed at outline depth.

- **529 plan.** The person who opens and funds the account controls the money until it is withdrawn, and each account has one designated beneficiary, usually the future student. [VERIFY: irs_529_plans_qa.txt (Who controls the funds; one designated beneficiary)] The owner may change the beneficiary to another member of the beneficiary's family without tax consequences. [VERIFY: irs_529_plans_qa.txt (change the beneficiary)] Contributions are not deductible on the federal return, and earnings are not subject to federal tax when spent on the beneficiary's qualified education expenses. [VERIFY: irs_529_plans_qa.txt (main advantage)] Anyone may open one for anyone, including themselves, regardless of state of residence. [VERIFY: msrb_529_plan_basics.txt (Who Can Participate)]
- **ABLE account.** The designated beneficiary is an eligible person with a disability, and distributions are tax-free when used for qualified disability expenses. A 529 account may be rolled into an ABLE account for the same beneficiary or a family member, in limited amounts. [VERIFY: irs_able_accounts.txt]
- **Coverdell education savings account.** An older education account, formerly called an education IRA. [VERIFY: irs_pub_590a.txt (Coverdell education savings accounts (ESAs) (formerly called education IRAs))] The exam may name it; this book does not test its limits.

### Practice set: fees and educational accounts (Q16-Q19)

**Q16.** A customer's account charges one annual fee, based on the account's market value, that covers management, trade execution and administration. What kind of account is this?

A. A wrap account
B. A commission account
C. A discretionary cash account
D. A margin account

### Answer key
**Q16: A** — Correct: a wrap account covers management, brokerage and administrative costs with one wrapped fee, generally based on the account's total market value [VERIFY: investor_gov_wrap_account.txt]. Why not the others: B charges per transaction rather than on account value; C describes who makes trading decisions and how purchases are paid for, not how the customer is billed; D describes borrowing to buy securities, not a fee arrangement.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-fees -->

**Q17.** A retired customer makes two or three trades a year and plans to hold them for a long time. A representative proposes moving the customer into an asset-based fee account. What fact matters most to whether that fits?

A. Asset-based fees are set by FINRA, so they cost the same as commissions over time
B. Commissions are charged on the account's value, so they rise with the market
C. A fee-based account lets the customer skip the firm's relationship summary
D. The fee would be charged each year even though the customer rarely trades

### Answer key
**Q17: D** — Correct: an asset-based fee keeps running whether or not the account trades, so a customer who trades rarely may pay more than under commissions [VERIFY: investor_gov_ib_opening_advisory_account.txt (Client fees; Commissions)]. Why not the others: A treats fees as regulator-set and equal to commissions, when firms set them and the cost depends on trading activity; B swaps the two models, since commissions follow transactions, not account value; C removes a disclosure that applies to the relationship either way.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-fees -->

**Q18.** A grandparent opens and funds a 529 savings account, naming a grandchild as the beneficiary. Who controls the money in the account?

A. The grandchild, once the grandchild turns 18
B. The state that sponsors the plan, until the grandchild enrolls in school
C. The grandparent, who opened the account, until the money is withdrawn
D. The grandchild's parents, as the grandchild's legal guardians

### Answer key
**Q18: C** — Correct: whoever purchases the 529 plan controls the funds until they are withdrawn; the beneficiary is the student the account is meant to serve [VERIFY: irs_529_plans_qa.txt (Who controls the funds)]. Why not the others: A treats the 529 like a custodial account that passes to the minor at a set age; B gives the state sponsor ownership of an account it only operates; D gives control to people who are neither owner nor beneficiary.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-education -->

**Q19.** Who is the designated beneficiary of an ABLE account, and how are its distributions treated when spent for their intended purpose?

A. A child under 18; distributions are taxed as the child's ordinary income
B. A student; distributions are tax-free when used for college tuition
C. Any family member of the owner; distributions are tax-free after age 59½
D. An eligible person with a disability; distributions are tax-free for qualified disability expenses

### Answer key
**Q19: D** — Correct: ABLE accounts are for eligible people with disabilities, and distributions are tax-free when used for qualified disability expenses [VERIFY: irs_able_accounts.txt]. Why not the others: A confuses an ABLE account with a custodial account for a minor; B describes a 529 plan's beneficiary and purpose; C borrows an IRA age rule that has nothing to do with ABLE accounts.

<!-- TAG: s3 | OUTLINE: 3.2.1 | TEACH: ch13-education -->

## Individual, joint and transfer-on-death registrations (3.2.2) {#ch13-joint}

The registration is the name, or names, in which the account is held. It decides who may give instructions and what happens to the assets when an owner dies.

- **Individual.** One owner, who alone gives instructions unless the owner has signed a trading authorization or power of attorney for someone else.
- **Joint tenants with right of survivorship (JTWROS).** Each owner has an equal right to the assets. When one owner dies, the account passes to the surviving owner or owners outside probate. [VERIFY: finra_investor_transfer_on_death.txt (joint tenants with rights of survivorship)]
- **Tenants in common (TIC).** Each owner holds an individual interest in the account and may leave that portion to a beneficiary. When one owner dies, the survivors have no right of survivorship to that portion; it passes under the deceased owner's will or estate, often through probate, while the survivors keep access to their own share. [VERIFY: finra_investor_transfer_on_death.txt (Tenants in Common)]
- **Tenants by the entirety.** Similar to JTWROS, but available only to married couples in certain states. [VERIFY: finra_investor_transfer_on_death.txt (Tenants in the Entirety)]
- **Transfer on death (TOD).** An individual owner names one or more beneficiaries who receive the account at the owner's death, generally without probate. The owner keeps control during life and may change or cancel the designation; at death the designation can no longer be changed, and it overrides a will. [VERIFY: finra_investor_transfer_on_death.txt (Is a TOD Plan Right for You?; Caution)]

For any joint account, the firm records each owner and learns the authority of each person who acts on the account. [VERIFY: finra_rule_2090.txt]

## Business, trust and estate registrations (3.2.2) {#ch13-entity}

When the owner is not a person, the firm needs to know who speaks for it. Rule 4512 requires the names of the people authorized to transact business for a corporation, partnership or other entity, and Rule 2090 requires the firm to know the authority of each person acting for the customer. [VERIFY: finra_rule_4512.txt (a)(1)(E)] [VERIFY: finra_rule_2090.txt (Supplementary Material .01)]

- **Corporate account.** The corporation's own documents, commonly a board resolution, name the officers who may trade for it. The officers act for the corporation; the account is not theirs personally.
- **Partnership account.** The partnership's agreement or a similar document shows which partners may act for the partnership.
- **Trust account.** A trustee acts for the trust under the trust document. A **revocable** trust may be changed or ended by the person who created it. An **irrevocable** trust, by its terms, cannot be modified, amended or revoked. [VERIFY: irs_abusive_trust_qa.txt (Q: What are irrevocable/revocable trusts?)]
- **Estate account.** When an individual account has no TOD designation, the assets pass under the owner's will or other transfer documents, and the executor of the estate deals with the firm. Probate is the state court's review and settlement of the estate before property is distributed. [VERIFY: finra_investor_transfer_on_death.txt (executor of your estate; Probate is the state court review)]

Large entities may also be **institutional accounts** under Rule 4512, which drops some retail requirements such as the trusted contact. [VERIFY: finra_rule_4512.txt (c)(3); (a)(1)(F)]

### Practice set: registrations (Q20-Q26)

**Q20.** Two siblings share a JTWROS account. One sibling dies. What happens to the account?

A. It is frozen until a court divides it between the estate and the survivor
B. Half goes to the deceased sibling's heirs through probate
C. It passes to the surviving sibling without going through probate
D. It is closed and its assets are paid to the deceased sibling's estate

### Answer key
**Q20: C** — Correct: in a JTWROS account each owner has an equal right to the assets, and the account passes to the survivor without probate [VERIFY: finra_investor_transfer_on_death.txt (joint tenants with rights of survivorship)]. Why not the others: A sends a survivorship account through a court process it is designed to avoid; B describes tenants in common, where each owner's share passes separately; D treats the whole account as estate property, ignoring the survivor's right.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-joint -->

**Q21.** Three business partners hold a brokerage account as tenants in common. One of them dies. Where does that partner's share go?

A. To the other two owners, in equal parts
B. To the firm, until a new owner is added
C. To the surviving owner who placed the most trades
D. Under the deceased partner's will or estate plan

### Answer key
**Q21: D** — Correct: tenants in common hold separate shares, so the survivors have no right of survivorship to a deceased owner's portion, which passes to that owner's own beneficiaries [VERIFY: finra_investor_transfer_on_death.txt (Tenants in Common)]. Why not the others: A describes survivorship, which a TIC registration does not provide; B gives the firm an ownership claim it never has; C invents a rule based on trading activity.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-joint -->

**Q22.** A widowed customer holds an individual account and wants it to go to her daughter at her death without probate, while keeping full control during her life. Which registration fits?

A. Joint tenants with right of survivorship with the daughter
B. Individual with a transfer-on-death beneficiary designation
C. A custodial account naming the daughter as the minor
D. Tenants in common with the daughter

### Answer key
**Q22: B** — Correct: with a TOD designation the owner keeps control during life, and the account generally passes to the named beneficiary at death without probate [VERIFY: finra_investor_transfer_on_death.txt (Is a TOD Plan Right for You?)]. Why not the others: A avoids probate but makes the daughter a co-owner now, so the customer gives up sole control; C is for a minor's benefit, and the gift to the minor is irrevocable; D gives the daughter a present share and passes the mother's share through her estate.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-joint -->

**Q23.** A married couple registers their brokerage account JTWROS. What does each owner hold?

A. An equal right to the account's assets
B. A share set by how much each one deposited
C. A right to the assets only after the other owner dies
D. A right to trade, while the account's ownership stays with the first-named owner

### Answer key
**Q23: A** — Correct: in a JTWROS account each owner has an equal right to the assets [VERIFY: finra_investor_transfer_on_death.txt (joint tenants with rights of survivorship)]. Why not the others: B describes separate, possibly unequal shares, which is how tenants in common works; C describes a TOD beneficiary, who has no right until the owner dies; D splits trading from ownership, which a joint registration does not do.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-joint -->

**Q24.** A person calls a firm to place orders in an account registered to a family trust. What does the firm need to confirm first?

A. That the caller is named as the trustee with authority to act for the trust
B. That the caller is a beneficiary of the trust over age 18
C. That the trust has paid its income tax for the prior year
D. That the caller holds a power of attorney from the trust's beneficiaries

### Answer key
**Q24: A** — Correct: a trust account is run by its trustee, and the firm must know the authority of each person acting on a customer's behalf [VERIFY: finra_rule_2090.txt (Supplementary Material .01)]. Why not the others: B confuses who benefits from the trust with who may act for it; C checks a tax matter that says nothing about the caller's authority; D looks to the beneficiaries, when authority over trust assets comes from the trust document.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-entity -->

**Q25.** What distinguishes an irrevocable trust from a revocable trust?

A. An irrevocable trust is created by a will, while a revocable trust is created during life
B. An irrevocable trust may hold only cash, while a revocable trust may hold securities
C. An irrevocable trust is managed by a court rather than a trustee
D. By its terms, an irrevocable trust cannot be modified, amended or revoked

### Answer key
**Q25: D** — Correct: the IRS describes an irrevocable trust as one that, by its terms, cannot be modified, amended or revoked, while a revocable trust may be revoked [VERIFY: irs_abusive_trust_qa.txt (Q: What are irrevocable/revocable trusts?)]. Why not the others: A describes a testamentary trust, and a trust made during life can still be irrevocable; B invents a limit on what the trust may hold; C replaces the trustee with a court, which is not what either label means.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-entity -->

**Q26.** A corporation with total assets of $80 million opens an account. Under Rule 4512, which requirement does not apply to it?

A. Recording the names of the people authorized to act for it
B. Recording the partner's or officer's signature accepting the account
C. Recording the customer's name and residence
D. Obtaining the name of a trusted contact person

### Answer key
**Q26: D** — Correct: a person with total assets of at least $50 million is an institutional account, and the trusted contact requirement does not apply to institutional accounts [VERIFY: finra_rule_4512.txt (c)(3); (a)(1)(F)]. Why not the others: A applies to every entity account, institutional or not; B is the firm's acceptance record, required for every account; C is basic information required for every account.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-entity -->

## Custodial accounts: UTMA and UGMA (3.2.2) {#ch13-custodial}

A **custodial account** holds assets for a minor under a state's Uniform Transfers to Minors Act (UTMA) or Uniform Gifts to Minors Act (UGMA). [VERIFY: finra_notice_20_07.txt (UTMA/UGMA)]

- **The parties.** The donor appoints a custodian, designates a minor as beneficiary and deposits the assets; the arrangement FINRA describes is one custodian acting for one minor. A parent who makes the gift may also serve as custodian. [VERIFY: finra_notice_20_07.txt (donor appoints a custodian, designates a minor beneficiary; parent may be the custodian)]
- **The gift is irrevocable.** Once assets go into the account they belong to the minor; the donor cannot take them back. [VERIFY: finra_notice_20_07.txt (irrevocable transfer from the donor to the beneficiary)]
- **The custodian's role.** The custodian manages the assets, including placing trades and making withdrawals, for the beneficiary's benefit. [VERIFY: finra_notice_20_07.txt (custodian is responsible for managing the assets)]
- **When it ends.** The custodianship ends when the minor reaches the age set by state law, usually the age of majority or an alternate age in the statute. After that, the custodian generally has no authority over the assets unless the custodianship was extended or a separate grant (a power of attorney, for example) gives it. FINRA expects firms to supervise for this date; one practice it describes is retitling the account, or opening a new one, in the former minor's name. [VERIFY: finra_notice_20_07.txt (termination; does not have authority; retitling)]

Because the age varies by state, the exam does not expect you to know a specific termination age; it expects you to know that state law sets it.

### Practice set: custodial accounts (Q27-Q29)

**Q27.** An aunt deposits shares into a UTMA account for her nephew. A year later she wants the shares back. What applies?

A. She may take them back if the custodian agrees in writing
B. She may not, because a gift to a custodial account is irrevocable
C. She may take them back once her nephew turns 18
D. She may take them back if the shares have lost value since the gift

### Answer key
**Q27: B** — Correct: funding a UTMA or UGMA account is an irrevocable transfer to the minor [VERIFY: finra_notice_20_07.txt (irrevocable transfer from the donor to the beneficiary)]. Why not the others: A lets a custodian undo a gift that belongs to the minor; C gets the timing backward, because at the termination age the assets go to the former minor, not back to the donor; D ties ownership to performance, which has no effect on whose property it is.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-custodial -->

**Q28.** A custodial account's beneficiary reaches the age at which the state's statute ends the custodianship. What should the firm expect to do?

A. Retitle the account in the beneficiary's name, or open a new account for the beneficiary
B. Keep taking the custodian's instructions until the custodian resigns
C. Transfer the assets back to the person who made the gift
D. Convert the account into a 529 plan for the beneficiary

### Answer key
**Q28: A** — Correct: after termination the custodian generally has no authority over the assets, and FINRA describes retitling the account, or opening a new one in the beneficiary's name, as part of supervising that change [VERIFY: finra_notice_20_07.txt (termination; retitling)]. Why not the others: B leaves a former custodian in control after the authority has ended; C returns property that belongs to the beneficiary; D invents a conversion into a different kind of account.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-custodial -->

**Q29.** Who manages the assets in an UGMA account while the beneficiary is a minor?

A. The minor, with the parents' written consent on each trade
B. The registered representative, under automatic discretionary authority
C. The firm's trust department, until the account terminates
D. The custodian, for the minor's benefit

### Answer key
**Q29: D** — Correct: the custodian manages the account's assets, including executing transactions, for the beneficiary until the custodianship ends [VERIFY: finra_notice_20_07.txt (custodian is responsible for managing the assets)]. Why not the others: A puts a minor in charge of trading; B invents discretion that would need written authorization under Rule 3260; C hands control to the firm, which holds the account but does not act as custodian unless named.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-custodial -->

## Traditional and Roth IRAs (3.2.2) {#ch13-ira}

An individual retirement arrangement (IRA) is a personal savings plan with tax advantages. [VERIFY: irs_pub_590b.txt (An IRA is a personal savings plan)] The two kinds the exam stresses are traditional and Roth.

| | Traditional IRA | Roth IRA |
|---|---|---|
| Contributions | May be deductible; the deduction can shrink if the owner or spouse has a workplace plan | Never deductible |
| Growth | Tax-deferred | Tax-free if the distribution is qualified |
| Owner's RMDs | Yes, from the required beginning date | None while the owner is alive |

[VERIFY: irs_ira_contribution_limits.txt (Deducting your IRA contribution)] [VERIFY: irs_pub_590a.txt (What Is a Roth IRA? can't deduct contributions)] [VERIFY: irs_rmd_topic.txt (not required to take withdrawals from Roth IRAs)]

**Contribution limits, tax year 2026.** Total contributions to all of a person's traditional and Roth IRAs for 2026 may not exceed $7,500, or $8,600 for someone age 50 or older, or the person's taxable compensation for the year if that is less. [VERIFY: irs_ira_contribution_limits.txt (For 2026)] The extra $1,100 is the age-50 catch-up, which is now indexed for inflation. [VERIFY: irs_ir_2025_111_2026_limits.txt (IRA catch-up $1,100)] For 2025 the limits were $7,000 and $8,000. [VERIFY: irs_ira_contribution_limits.txt (For 2025 and 2024)] These are the figures the IRS had published as of October 2026; the IRS usually announces the next year's limits late in the year, so check irs.gov for 2027. [VERIFY: irs_ir_2025_111_2026_limits.txt (IR-2025-111, Nov. 13, 2025)]

- **Compensation.** Contributions require taxable compensation, such as wages or self-employment income. A spouse with no compensation may contribute based on the couple's joint return. [VERIFY: irs_ira_contribution_limits.txt (Spousal IRAs)]
- **No age limit.** Since 2020 there is no maximum age for regular contributions to a traditional or Roth IRA. [VERIFY: irs_ira_contribution_limits.txt (IRA contributions after age 70½)]
- **Deadline.** Contributions for a year can be made until the due date of that year's return, not counting extensions; for most people, contributions for 2025 were due by April 15, 2026. [VERIFY: irs_pub_590a.txt (Contributions must be made by due date)]
- **Excess contributions** are taxed at 6% a year for as long as they stay in the IRA. [VERIFY: irs_ira_contribution_limits.txt (Tax on excess IRA contributions)]
- **Roth income limits.** The right to contribute to a Roth IRA phases out above income levels the IRS resets each year. [VERIFY: irs_ir_2025_111_2026_limits.txt (Roth IRA income phase-out range)]

**Distributions.** A traditional IRA withdrawal before age 59½ generally carries a 10% additional tax on top of income tax, unless an exception applies. [VERIFY: irs_pub_590b.txt (Age 59½ Rule; 10% additional tax)] A Roth IRA distribution is qualified, and tax-free, when it comes after the five-year period that starts with the first year a Roth contribution was made and the owner is 59½ or older, disabled, deceased (paid to a beneficiary or the estate), or using the first-home exception. [VERIFY: irs_pub_590b.txt (What Are Qualified Distributions?)]

## Rollovers and transfers (3.2.2) {#ch13-rollover}

Money moves between retirement accounts in two ways, and the exam tests the difference.

- **Trustee-to-trustee transfer (direct).** The money goes straight from one IRA custodian to another, or from an employer plan to an IRA as a direct rollover. There is no limit on how many direct transfers a person makes between IRAs, and no tax is withheld on a direct rollover from an employer plan. [VERIFY: irs_pub_590a.txt (trustee-to-trustee transfers between IRAs aren't limited)] [VERIFY: irs_pub_590a.txt (direct rollover option: no tax is withheld)]
- **Rollover (indirect).** The money is paid to the owner, who must deposit it in the new account by the 60th day after receiving it to keep it tax-free. Miss the 60 days without a waiver, and the deposit is treated as a regular contribution. [VERIFY: irs_pub_590a.txt (by the 60th day; regular contribution, not a rollover)] A person may make only one IRA-to-IRA rollover in any one-year period, counting all of the person's IRAs together. [VERIFY: irs_pub_590a.txt (only one rollover from an IRA to another in any 1-year period)]
- **Withholding on employer plan payouts.** When an eligible rollover distribution from an employer plan is paid to the participant rather than directly to an IRA, the payer must withhold 20%. To roll over the full amount, the participant must make up the withheld 20% from other funds. [VERIFY: irs_pub_590a.txt (Withholding requirement: payer must withhold 20%)]

### Practice set: IRAs and rollovers (Q30-Q36)

**Q30.** A 52-year-old with $90,000 of wages wants to make the largest IRA contribution allowed for tax year 2026. How much may she contribute in total to her traditional and Roth IRAs?

A. $7,000
B. $7,500
C. $8,600
D. $32,500

### Answer key
**Q30: C** — Correct: for 2026 the IRA limit is $7,500 plus a $1,100 catch-up at age 50 or older, and 7,500 + 1,100 = 8,600 [VERIFY: irs_ira_contribution_limits.txt (For 2026); irs_ir_2025_111_2026_limits.txt]. Why not the others: A is the 2025 limit for someone under 50; B leaves out the catch-up she qualifies for at 52; D is the 2026 total for a 401(k) participant 50 or older, not an IRA limit.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-ira -->

**Q31.** A 22-year-old student earned $4,000 in wages in 2026 and has no other income. What is the most he may contribute to an IRA for tax year 2026?

A. $4,000
B. $7,000
C. $7,500
D. $8,600

### Answer key
**Q31: A** — Correct: the 2026 limit is $7,500 or the person's taxable compensation for the year, whichever is less, so his $4,000 of wages caps the contribution [VERIFY: irs_ira_contribution_limits.txt (For 2026; If less, your taxable compensation)]. Why not the others: B is the 2025 dollar limit and ignores the compensation cap; C applies the 2026 dollar limit without the compensation cap; D adds a catch-up that only people 50 or older receive.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-ira -->

**Q32.** Which statement correctly compares a traditional IRA with a Roth IRA?

A. Both allow a deduction for contributions, but only a Roth IRA grows tax-deferred
B. Roth IRA contributions are not deductible, but qualified Roth distributions are tax-free
C. Traditional IRA distributions are tax-free after age 59½, and Roth distributions are taxed
D. Roth IRA contributions are deductible, and traditional IRA distributions are tax-free

### Answer key
**Q32: B** — Correct: unlike a traditional IRA, a Roth IRA gives no deduction for contributions, but qualified distributions come out tax-free [VERIFY: irs_pub_590a.txt (What Is a Roth IRA? can't deduct contributions; qualified distributions tax free)]. Why not the others: A grants a Roth deduction that does not exist and gives tax deferral to the wrong account; C reverses the two accounts' treatment of withdrawals; D swaps the two accounts' features.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-ira -->

**Q33.** A 50-year-old opened her first Roth IRA eight years ago. She withdraws some of its earnings to remodel a kitchen. Why is this not a qualified distribution?

A. The five-year period has not yet passed since her first Roth contribution
B. Roth IRAs allow withdrawals only of contributions, never of earnings
C. She is under 59½, and none of the other qualifying events applies
D. She has not yet reached her required beginning date

### Answer key
**Q33: C** — Correct: a qualified Roth distribution needs both the five-year period and a qualifying event, such as reaching 59½, disability, death or a first-home purchase; she meets the first but not the second [VERIFY: irs_pub_590b.txt (What Are Qualified Distributions?)]. Why not the others: A ignores that eight years is past the five-year period; B forbids earnings withdrawals that the rules allow, though they may be taxed; D brings in an RMD concept that does not apply to a Roth owner.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-ira -->

**Q34.** A customer takes a check for the full balance of one traditional IRA, meaning to deposit it in a traditional IRA at another firm. To keep the move tax-free, by when must she complete the deposit?

A. By the 60th day after she receives the distribution
B. By the end of the calendar year in which she received it
C. By the due date of her tax return, including extensions
D. Within 30 days, or the full amount is taxed and penalized

### Answer key
**Q34: A** — Correct: a rollover contribution must generally be made by the 60th day after the day the distribution is received [VERIFY: irs_pub_590a.txt (by the 60th day after the day you receive the distribution)]. Why not the others: B stretches the window to year-end; C borrows the deadline for regular contributions and adds extensions; D shortens the window to half of what the rule allows.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-rollover -->

**Q35.** In March a customer completed a 60-day rollover from one of his traditional IRAs to another. In June he wants to move a second traditional IRA to a new firm. How can he do it without breaking the rollover limit?

A. By a trustee-to-trustee transfer, which is not limited in number
B. By another 60-day rollover, because the limit applies to each IRA separately
C. By waiting until January, when the limit resets with the calendar year
D. By converting the account to a Roth IRA and then rolling it back

### Answer key
**Q35: A** — Correct: only one IRA-to-IRA rollover is allowed in any one-year period across all of a person's IRAs, but trustee-to-trustee transfers are not limited [VERIFY: irs_pub_590a.txt (only one rollover ... in any 1-year period; trustee-to-trustee transfers between IRAs aren't limited)]. Why not the others: B counts the limit per account, when all IRAs are counted together; C resets the limit on the calendar, when it runs for one year from the earlier rollover; D proposes a round trip that the rules do not use as a way around the limit.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-rollover -->

**Q36.** A worker leaving her job asks her 401(k) plan to send her a check for her vested balance, which she plans to roll into an IRA. What must the plan do?

A. Pay the full balance, because she intends to roll it over
B. Withhold 20% of the eligible rollover distribution
C. Withhold 10% as an early-distribution penalty
D. Send the money to an IRA, because a check to her is not allowed

### Answer key
**Q36: B** — Correct: when an eligible rollover distribution is paid to the participant instead of directly to an IRA, the payer must withhold 20%, even if she plans to roll it over [VERIFY: irs_pub_590a.txt (Withholding requirement)]. Why not the others: A ignores that intent to roll over does not stop the withholding; C confuses withholding with the separate 10% additional tax on early distributions; D rules out a payment to the participant, which is allowed but triggers withholding.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-rollover -->

## Employer plans: 401(k) and 403(b) (3.2.2) {#ch13-plans}

A **qualified plan** meets the Internal Revenue Code's standards for tax-favored status. A 401(k) plan is one: employees elect to have part of their pay contributed through payroll, and those elective deferrals and their earnings are not subject to federal income tax until distributed. [VERIFY: irs_401k_overview.txt (qualified; elective deferrals not subject to federal income taxes until distributed)] Elective deferrals are always fully vested. Many plans also let employees make Roth deferrals, which are taxed now and follow Roth-style rules later. [VERIFY: irs_401k_overview.txt (always 100% vested; Roth elective deferrals)]

A **403(b) plan** (a tax-sheltered annuity) is the nonprofit-sector cousin of the 401(k): the employers that may sponsor one are public schools and colleges, churches, and charities exempt from tax under section 501(c)(3). [VERIFY: irs_403b_plans.txt]

For tax year 2026, the elective deferral limit for 401(k), 403(b) and governmental 457 plans is $24,500, and participants 50 or older may generally add an $8,000 catch-up. [VERIFY: irs_ir_2025_111_2026_limits.txt (401(k) $24,500; catch-up $8,000)] As with the IRA figures, check irs.gov for later years.

## Required minimum distributions (3.2.2) {#ch13-rmd}

Tax-deferred money cannot stay in an account forever. Owners of traditional, SEP and SIMPLE IRAs, and participants in 401(k), 403(b) and similar plans, generally must begin **required minimum distributions (RMDs)** at age 73. [VERIFY: irs_rmd_topic.txt (when you reach age 73)] The age is 73 for tax years 2023 and later; it was 72 for 2020 through 2022 and 70½ before that. [VERIFY: irs_pub_590b.txt (Age 73 for tax years 2023 and later)] Congress has changed this age more than once, so check irs.gov before relying on it.

- **First RMD.** From an IRA, by April 1 of the year after the year the owner reaches 73. From an employer plan, generally by April 1 after the later of turning 73 or retiring, if the plan allows the delay. [VERIFY: irs_rmd_topic.txt (Required beginning date for your first RMD)]
- **Later RMDs.** By December 31 of each year. Delaying the first one to April 1 means two distributions in that year. [VERIFY: irs_rmd_topic.txt (Date for receiving subsequent required minimum distributions)]
- **Amount.** The prior year-end balance divided by a distribution period from the IRS life expectancy tables. [VERIFY: irs_rmd_topic.txt (Calculating the required minimum distribution)]
- **Roth IRAs.** No RMDs while the owner is alive; beneficiaries do take them. [VERIFY: irs_rmd_topic.txt (not required to take withdrawals from Roth IRAs)]
- **Missing an RMD.** A 25% excise tax applies to the amount not taken, reduced to 10% if corrected within two years. [VERIFY: irs_rmd_topic.txt (25% excise tax; 10% if withdrawn within 2 years)] An RMD cannot be rolled over. [VERIFY: irs_pub_590b.txt (You can never make a rollover contribution of a required minimum distribution)]

### Practice set: employer plans and RMDs (Q37-Q40)

**Q37.** A 35-year-old employee wants to make the largest elective deferral to her 401(k) plan allowed for tax year 2026. What is the limit?

A. $7,500
B. $8,000
C. $24,500
D. $32,500

### Answer key
**Q37: C** — Correct: the IRS set the 2026 elective deferral limit for 401(k), 403(b) and governmental 457 plans at $24,500 [VERIFY: irs_ir_2025_111_2026_limits.txt (increased to $24,500)]. Why not the others: A is the 2026 IRA limit, not a 401(k) limit; B is the 2026 catch-up amount alone, which she is too young to use; D adds the age-50 catch-up to the base limit, and she is 35.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-plans -->

**Q38.** Which employer may offer its employees a 403(b) plan?

A. A privately held manufacturing corporation
B. A sole proprietor with no employees
C. A publicly traded bank holding company
D. A public school district

### Answer key
**Q38: D** — Correct: the IRS lists public schools, colleges and universities, along with certain charities exempt under section 501(c)(3), as the employers that may sponsor a 403(b) [VERIFY: irs_403b_plans.txt (Eligible employers)]. Why not the others: A is a for-profit business, which would use a 401(k) instead; B has no employees to cover and is not an eligible employer type; C is a for-profit company, outside the 403(b) employer list.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-plans -->

**Q39.** An IRA owner turned 73 in 2026. By what date must she take her first required minimum distribution?

A. December 31, 2026
B. April 1, 2027
C. April 15, 2027
D. December 31, 2027

### Answer key
**Q39: B** — Correct: the first RMD from an IRA is due by April 1 of the year after the owner reaches 73 [VERIFY: irs_rmd_topic.txt (April 1 of the year following the calendar year in which you reach age 73)]. Why not the others: A is the date she may choose to take it early, not the deadline; C borrows the tax-filing date, which has nothing to do with RMDs; D is the deadline for her second RMD, the one for 2027.

<!-- FACT-CHECK: first RMD for an owner who reaches 73 in 2026 is due April 1, 2027 | irs_rmd_topic.txt l.37 and the John example l.56 -->
<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-rmd -->

**Q40.** A 76-year-old customer holds both a traditional IRA and a Roth IRA that he opened himself. Which account requires him to take minimum distributions this year?

A. Both accounts, because he is past 73
B. The traditional IRA, but not the Roth IRA
C. The Roth IRA, but not the traditional IRA
D. Neither account, because RMDs apply only to employer plans

### Answer key
**Q40: B** — Correct: RMDs apply to traditional IRAs from age 73, but a Roth IRA owner is not required to take withdrawals while alive [VERIFY: irs_rmd_topic.txt (not required to take withdrawals from Roth IRAs)]. Why not the others: A applies RMDs to a Roth owner, which the rules do not; C reverses which account is exempt; D leaves out IRAs, which the RMD rules name first.

<!-- TAG: s3 | OUTLINE: 3.2.2 | TEACH: ch13-rmd -->
