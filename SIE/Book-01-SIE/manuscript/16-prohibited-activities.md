<!-- drafting-notes
Chapter 16, SIE Task 16 (drafted 2026-10-22). Outline 3.3.1-3.3.3 (prohibited activities), section s3, 40 items.
Every VERIFY names a file in tools/refcache/; files fetched 2026-10-22 are listed in
tools/refcache/_pending/16-prohibited-activities.json for the controller to merge.
Written fresh: no rule text copied (paraphrase, cite by number), generic roles only,
no fictional names. Ownership: Reg BI and suitability belong to Ch15 (this chapter
uses Rule 2111's quantitative test only as the churning yardstick); OBAs, private
securities transactions (Rule 3280 detail) and gifts belong to Ch17, so selling away
gets a one-paragraph pointer here and no item keys on Rule 3280's procedure.
Statutory penalty figures are printed only where the cached U.S. Code text states
them; the controlling-person dollar figure is not printed (it is inflation-adjusted).
-->

# Chapter 16: Prohibited Activities

This chapter covers outline topic 3.3: the conduct that regulators treat as off limits for a firm and the people who work there. It falls into three groups. The first is market manipulation, meaning trades, orders and statements meant to give a false picture of price or demand. The second is insider trading. The third is a longer list of other abuses: buying hot IPOs you are barred from, guaranteeing a customer against loss, sharing in a customer's account, borrowing from customers, exploiting older customers, letting unregistered people do registered work, and falsifying records. Most questions in this area are scenarios. The skill being tested is recognizing what kind of misconduct you are looking at. One short calculation appears, and it is worked in the text first.

## What market manipulation is (3.3.1) {#ch16-manipulation}

Market manipulation is any effort to push the supply of, or demand for, a security away from where honest trading would put it, so the price or the apparent activity is artificial. The SEC lists three broad techniques: spreading false or misleading information about a company, trading in a series meant to make a security look more active than it is, and rigging quotes, prices or trades to fake demand. [VERIFY: investor_gov_market_manipulation.txt (techniques)] Thinly traded, low-priced stocks are the easiest targets, because a small amount of buying or talk moves them. [VERIFY: investor_gov_market_manipulation.txt (Microcap stocks are more susceptible)]

Three layers of rules apply, and the exam may name any of them:

- **Exchange Act Section 9** lists manipulative practices by name, including trades with no change in owner, matched orders, trading to raise or depress a price so others will buy or sell, and spreading word that a price will move because of someone's market operations. [VERIFY: usc_15_78i.txt (78i(a)(1)-(5))]
- **Exchange Act Section 10(b) and SEC Rule 10b-5** reach any scheme to defraud, any untrue statement or misleading omission of a material fact, and any practice that operates as a fraud, in connection with buying or selling a security. [VERIFY: ecfr_17cfr240_10b_5.txt ((a)-(c))]
- **FINRA Rule 2020** bars a member from effecting a trade or inducing a purchase or sale through any manipulative, deceptive or fraudulent device. [VERIFY: finra_rule_2020.txt] FINRA Rule 2010 sits behind all of it, requiring high standards of commercial honor. [VERIFY: finra_rule_2010.txt]

**Market rumors.** Starting or passing along a false rumor to move a price is manipulation by information rather than by trading. Section 9 makes it unlawful for a broker or dealer to induce trades with a statement it knows, or has reason to believe, is false or misleading about a material fact. [VERIFY: usc_15_78i.txt (78i(a)(4))] For the exam, a representative who hears an unconfirmed story about a company should not repeat it to customers as a reason to trade.

## Manipulative trading patterns (3.3.1) {#ch16-patterns}

Each of these patterns has a name the exam expects you to match to a description.

**Wash trades.** A trade that changes nothing about who owns the security, such as buying and selling the same stock between two accounts you control, creates the look of activity without any real transfer. Section 9 bars it when the purpose is a false appearance of active trading. [VERIFY: usc_15_78i.txt (78i(a)(1)(A) no change in beneficial ownership)]

**Matched orders.** Two or more people agree in advance that one will enter a buy order and the other a sell order of about the same size, at about the same time and price. The trades print, but the activity was arranged. [VERIFY: usc_15_78i.txt (78i(a)(1)(B)-(C) substantially the same size, time and price)]

**Marking the close and marking the open.** A trader places buy or sell orders at or just before the closing bell to set the day's closing price, or right at the opening to set the first price of the day. Closing prices value portfolios, fund shares and account statements, so moving the close can inflate reported values or trigger other orders. Trading at the close or open for that purpose fits Section 9's ban on a series of trades that raise or depress a price to get others to trade. [VERIFY: usc_15_78i.txt (78i(a)(2) raising or depressing the price)]

<!-- FACT-CHECK: marking the close/open described as trading at the close or open to set the price, an instance of Section 9(a)(2) | usc_15_78i.txt 78i(a)(2); investor_gov_market_manipulation.txt (rigging prices) -->

**Pump and dump.** Promoters first hype a stock with false or misleading claims, often online and often hinting at "inside" news. Once the price is up, they sell their own shares into the buying. When the hype stops, the price usually falls and late buyers lose money. [VERIFY: investor_gov_pump_and_dump.txt (two parts, dumping shares)]

**Spoofing and layering.** A trader enters orders, often several at stepped prices on one side of the market, intending to cancel them before they execute. The orders make supply or demand look different, other traders react, and the spoofer trades on the other side at the better price, then cancels. FINRA's rules on quoting and trading treat this pattern as disruptive and prohibited. [VERIFY: finra_rule_5210.txt (Supplementary Material .03)]

**Freeriding.** In a cash account a customer must pay for a purchase. A customer who buys and then sells the same security before paying for it, using the sale proceeds to cover the cost, is freeriding. Under Regulation T, if a security is sold before it was paid for in full, the firm must withdraw the account's privilege of delayed payment for 90 calendar days: for that period the customer has to pay in full before any purchase. That penalty is often called a 90-day freeze. [VERIFY: ecfr_12cfr220.txt (220.8(c) 90 day freeze)]

### Practice set: manipulation (Q1-Q8)

**Q1.** Which description fits market manipulation as the SEC uses the term?

A. A firm's decision to stop making a market in a thinly traded stock
B. An analyst's downgrade that causes a stock's price to fall sharply
C. Conduct that artificially affects the supply of or demand for a security
D. A large investor's sale of a position that is fully reported to the market

### Answer key
**Q1: C** — Correct: manipulation is an artificial effect on supply or demand, through false information, trading designed to look active, or rigged quotes and trades [VERIFY: investor_gov_market_manipulation.txt]. Why not the others: A is a business choice about quoting, not an effort to fake price or demand; B is a real opinion moving the price, which is ordinary market reaction; D is genuine selling that is disclosed, so nothing about the activity is false.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-manipulation -->

**Q2.** An investor controls two brokerage accounts and buys a stock in one while selling the same number of shares in the other, so the trades show up on the tape. What is this practice called?

A. Matched orders
B. Marking the close
C. A wash trade
D. Front running

### Answer key
**Q2: C** — Correct: trades that produce no change in who owns the shares, entered to make the stock look active, are wash trades [VERIFY: usc_15_78i.txt (78i(a)(1)(A))]. Why not the others: A needs a second, separate party who agreed in advance to take the other side; B is about setting the day's last price, which the stem never mentions; D is trading ahead of a customer's large order.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-patterns -->

**Q3.** Two traders at different firms agree that one will enter an order to sell 20,000 shares of a small stock at 2:15 p.m. while the other enters an order to buy 20,000 shares at the same price. What does this describe?

A. Matched orders
B. Freeriding
C. Spoofing
D. A pump and dump

### Answer key
**Q3: A** — Correct: buy and sell orders of about the same size, time and price, entered by agreement, are matched orders [VERIFY: usc_15_78i.txt (78i(a)(1)(B)-(C))]. Why not the others: B is selling a security in a cash account before paying for it; C uses orders that are meant to be canceled, while these orders are meant to execute; D needs a hype campaign followed by selling into it.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-patterns -->

**Q4.** A group posts messages on several stock forums claiming a tiny company is about to sign a huge contract. The price triples in a week, and the posters then sell all of their shares. Which scheme is this?

A. Marking the open
B. A pump and dump
C. A wash trade
D. Backing away

### Answer key
**Q4: B** — Correct: hype with false or misleading claims raises the price, and the promoters then sell their own shares into the demand [VERIFY: investor_gov_pump_and_dump.txt]. Why not the others: A sets the first price of the day with trades at the opening, not through a promotion campaign; C involves no change in ownership, while here the promoters sell to new buyers; D is a market maker refusing to honor its quote.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-patterns -->

**Q5.** In the last two minutes of trading on the final day of a quarter, a portfolio manager places a series of small buy orders in a stock the fund holds, at rising prices. The fund's quarter-end value is based on closing prices. What is the likely violation?

A. Marking the close
B. Selling dividends
C. Matched orders
D. Trading ahead of a customer order

### Answer key
**Q5: A** — Correct: trades placed at the close to push up the closing price, and with it the reported value of holdings, are marking the close, a form of trading to raise a price [VERIFY: usc_15_78i.txt (78i(a)(2))]. Why not the others: B is a sales-practice abuse in fund recommendations, not a trading pattern; C needs a second party trading against the manager by prior arrangement; D needs a held customer order that the trader jumps ahead of.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-patterns -->

**Q6.** A trader enters several large sell orders at prices just above the market, intending to cancel them, so other traders think heavy selling is coming. When the price dips, the trader buys and then cancels the sell orders. What is this practice?

A. A wash trade
B. Spoofing (layering)
C. Freeriding
D. Marking the open

### Answer key
**Q6: B** — Correct: orders placed with the intent to cancel them before execution, to mislead others about supply or demand, are spoofing; stacking them at several prices is called layering [VERIFY: finra_rule_5210.txt (Supplementary Material .03)]. Why not the others: A is a trade with no change in owner, while here the orders never execute; C is a cash-account payment problem; D is about the first trades of the day.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-patterns -->

**Q7.** A registered representative reads an unverified post claiming that a company's chief executive is about to be arrested, and calls customers urging them to sell before the news spreads. What is the main problem?

A. The representative failed to place the trades in a discretionary account
B. The representative needed a principal's approval before making the calls
C. The representative should have waited for the next business day to call
D. Repeating an unconfirmed rumor to induce trades can be manipulation

### Answer key
**Q7: D** — Correct: spreading false or misleading information to move trading is a manipulation technique, and Section 9 bars inducing trades with statements a broker has reason to believe are false or misleading [VERIFY: investor_gov_market_manipulation.txt; usc_15_78i.txt (78i(a)(4))]. Why not the others: A changes who decides the trade, not whether the reason given is honest; B treats the issue as a missing approval, when no approval makes a false rumor acceptable; C suggests a timing fix for conduct that is improper at any hour.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-manipulation -->

**Q8.** A customer buys a stock in a cash account and sells it two days later, before paying for the purchase, planning to pay out of the sale proceeds. What does Regulation T require the firm to do?

A. Convert the account to a margin account at once
B. Freeze the account for 90 calendar days, requiring payment in full before purchases
C. Cancel the sale and return the shares to the seller
D. Report the customer to the SEC as a suspected insider

### Answer key
**Q8: B** — Correct: a security sold before it was paid for in full triggers a 90-day withdrawal of delayed payment, so for 90 calendar days the customer must pay before buying [VERIFY: ecfr_12cfr220.txt (220.8(c) 90 day freeze)]. Why not the others: A invents an automatic account conversion that Regulation T does not provide; C reverses a completed sale, which the rule does not require; D treats a payment violation as insider trading, which involves nonpublic information.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-patterns -->

## Front running, trading ahead and backing away (3.3.1) {#ch16-front-running}

**Front running.** A firm or a person at a firm learns that a block trade is about to happen and trades first, in the same security or in a related instrument such as an option, to profit when the block moves the price. FINRA Rule 5270 bars trading while holding material, nonpublic market information about an imminent block until the information is public or stale. [VERIFY: finra_rule_5270.txt ((a))] The ban covers the person's own accounts, accounts the person manages with discretion, and customers who are tipped off about the block. [VERIFY: finra_rule_5270.txt ((b))] A related instrument includes an option or other derivative whose value tracks the security. [VERIFY: finra_rule_5270.txt ((c))] A trade of 10,000 shares or more is generally treated as a block, although a smaller trade can be one too. [VERIFY: finra_rule_5270.txt (Supplementary Material .03)]

**Trading ahead of a customer order.** A firm holding a customer's order may not trade for its own account at a price that would satisfy that order and leave the customer's order waiting. If it does trade at that price, it must fill the customer's order at the same price or better. [VERIFY: finra_rule_5320.txt ((a))] Front running is about information on a coming block; trading ahead is about an order the firm already holds.

**Backing away.** A market maker's quote is a promise to trade. A firm that offers to buy or sell at a stated price must be prepared to trade at that price under the conditions it stated. Refusing to honor the quote when someone tries to trade against it is called backing away. [VERIFY: finra_rule_5220.txt]

## Excessive and unauthorized trading (3.3.1, 3.3.3) {#ch16-churning}

**Churning (excessive trading).** A broker earns money on each trade. When a broker trades a customer's account heavily, without regard for the customer's goals and mainly to generate commissions, the practice is called churning. [VERIFY: investor_gov_churning.txt] FINRA measures it through the quantitative part of its suitability rule: a series of recommended trades must not be excessive when taken together, even if each trade looks suitable alone. No single test decides it; turnover rate, the cost-equity ratio and in-and-out trading are the usual factors. [VERIFY: finra_rule_2111.txt (Supplementary Material .05(c))] Chapter 15 covers the rest of suitability and Regulation Best Interest.

**Unauthorized trading.** A trade the customer did not authorize, in an account where the representative has no written discretion, is unauthorized trading. Regulators list it as a red flag that often travels with churning. [VERIFY: investor_gov_churning.txt (Unauthorized Trading)] It is a deceptive practice whatever the trade's result: a profitable unauthorized trade is still unauthorized.

### Practice set: front running and churning (Q9-Q14)

**Q9.** An institutional customer tells a firm's trader it will sell 60,000 shares of a stock within the hour. Before the order reaches the market, the trader buys put options on that stock for his own account. Which rule does this conduct violate?

A. FINRA Rule 5270, front running of block transactions
B. FINRA Rule 5130, restrictions on buying new issues
C. FINRA Rule 2165, financial exploitation of specified adults
D. FINRA Rule 3240, borrowing from or lending to customers

### Answer key
**Q9: A** — Correct: trading an option on the security while holding nonpublic information about an imminent block is front running, and the rule reaches related instruments such as options [VERIFY: finra_rule_5270.txt ((a), (c))]. Why not the others: B governs who may buy initial public offerings; C protects older and impaired customers from exploitation; D governs personal loans with customers.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-front-running -->

**Q10.** Under FINRA Rule 5270's guidance, a trade of at least how many shares is generally treated as a block transaction?

A. 5,000
B. 10,000
C. 15,000
D. 25,000

### Answer key
**Q10: B** — Correct: a trade of 10,000 shares or more is generally deemed a block, though a smaller trade can still be one [VERIFY: finra_rule_5270.txt (Supplementary Material .03)]. Why not the others: A is half the guideline; C adds half again to the guideline; D is two and a half times the guideline.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-front-running -->

**Q11.** A firm holds a customer's limit order to buy 500 shares at $20. The firm then buys 500 shares for its own inventory at $20 and leaves the customer's order unfilled. What has the firm done?

A. Marked the open
B. Traded ahead of a customer order
C. Executed a wash trade
D. Backed away from its quote

### Answer key
**Q11: B** — Correct: a firm holding a customer order may not trade for itself at a price that would fill the order unless it fills the customer at the same price or better [VERIFY: finra_rule_5320.txt ((a))]. Why not the others: A sets an opening price, and nothing here involves the open; C needs a trade with no change in owner; D is refusing to honor the firm's own quote to another party.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-front-running -->

**Q12.** A market maker displays a quote to sell a stock at $14.10. When another dealer tries to buy 100 shares at that price, the market maker refuses and raises its offer. What is this called?

A. Spoofing
B. Freeriding
C. Backing away
D. Front running

### Answer key
**Q12: C** — Correct: a firm that offers to trade at a stated price must be ready to trade there, and refusing to honor the quote is backing away [VERIFY: finra_rule_5220.txt]. Why not the others: A involves orders meant to be canceled to fool others, not a refusal to fill a real quote; B is a customer selling before paying in a cash account; D is trading ahead of a known block.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-front-running -->

**Q13.** A FINRA examiner suspects a representative has churned a customer's account. Which facts would most strongly support that finding?

A. The customer signed a new account form and received a privacy notice
B. Every trade in the account was a long-term buy-and-hold position
C. The account holds only one security, bought on the customer's own instructions
D. A high turnover rate, a high cost-equity ratio and frequent in-and-out trades

### Answer key
**Q13: D** — Correct: churning is judged under the quantitative suitability obligation, where turnover rate, cost-equity ratio and in-and-out trading are the usual factors [VERIFY: finra_rule_2111.txt (Supplementary Material .05(c))]. Why not the others: A describes routine account opening, which says nothing about trading volume; B describes low trading, the opposite of churning; C is a single unsolicited purchase, which generates almost no commissions.

<!-- TAG: s3 | OUTLINE: 3.3.1 | TEACH: ch16-churning -->

**Q14.** A representative buys a stock in a customer's nondiscretionary account without speaking to the customer, expecting good news. The stock rises 12% and the customer is pleased. How should this trade be classified?

A. As permitted, because the customer did not lose money
B. As permitted, because the customer approved it after the fact
C. As unauthorized trading, a prohibited practice
D. As front running, because the representative acted on news

### Answer key
**Q14: C** — Correct: a trade the customer did not authorize in an account without written discretion is unauthorized trading, a red flag regulators list, whatever the result [VERIFY: investor_gov_churning.txt (Unauthorized Trading)]. Why not the others: A judges the trade by its outcome, when the problem is the missing authorization; B treats later approval as curing a trade that was entered without permission; D needs knowledge of a pending block order, which the stem does not give.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-churning -->

## Insider trading: the definition (3.3.2) {#ch16-insider}

Illegal insider trading means trading a security while relying on **material, nonpublic information** that the trader owes someone a duty to keep confidential, so the trade breaks that trust. It also covers passing that information to someone else ("tipping"), trading by the person tipped, and trading by someone who misappropriated the information. [VERIFY: investor_gov_insider_trading.txt] The SEC brings these cases under Section 10(b) and Rule 10b-5. [VERIFY: ecfr_17cfr240_10b5_1.txt ((a))]

Each word in the phrase has a job:

- **Material.** Information is material if there is a substantial likelihood that a reasonable investor would consider it important, for example because it would change the total mix of information available. [VERIFY: sec_sab_99.txt (substantial likelihood that a reasonable person would consider it important)] Typical examples are an unannounced merger, an earnings surprise, a lost major customer or a regulatory action. Size alone does not decide it.
- **Nonpublic.** The information has not been released to the market in a way investors can act on, such as a press release or a public filing.
- **On the basis of.** Under SEC Rule 10b5-1, a person trades on the basis of the information if the person was **aware** of it when trading. Proving that the information was the reason for the trade is not required. [VERIFY: ecfr_17cfr240_10b5_1.txt ((b) awareness)]

Brokerage firms must protect such information too. Every broker-dealer must keep and enforce written policies and procedures reasonably designed to prevent misuse of material, nonpublic information by the firm or its people. [VERIFY: usc_15_78o.txt (78o(g))] The common tool is an **information barrier** (often called a firewall): investment banking, which learns about deals, is walled off from research, sales and trading, and the firm keeps watch and restricted lists of securities whose trading it monitors or limits. The barrier is how a firm shows it met its duty; the specific design is up to the firm.

<!-- FACT-CHECK: information barrier, watch list and restricted list described as common tools for meeting the 15(g) duty; printed as "common tool", design up to the firm | usc_15_78o.txt 78o(g) (policies and procedures reasonably designed) -->

## Who is liable: insiders, tippers, tippees and misappropriators (3.3.2) {#ch16-tippers}

The exam asks you to identify the parties.

- **Insiders.** Officers, directors and employees who trade their company's stock after learning confidential developments. [VERIFY: investor_gov_insider_trading.txt (corporate officers, directors, and employees)]
- **Tippers and tippees.** A tipper passes the information on; a tippee receives it and trades. Friends, relatives and business associates who trade on a tip have been charged, and so have the insiders who gave it. The tipper is liable even without trading. [VERIFY: investor_gov_insider_trading.txt (tipping, trading by the person tipped)]
- **Temporary insiders and misappropriators.** Outsiders who learn the information through work for the company, such as lawyers, bankers, brokers and printers, and anyone who takes confidential information from an employer, family member or friend and trades on it. [VERIFY: investor_gov_insider_trading.txt (law, banking, brokerage and printing firms, misappropriated)]

**Duties of trust inside families and friendships.** SEC Rule 10b5-2 lists situations in which a duty of trust or confidence exists for the misappropriation theory: when a person agrees to keep information confidential; when two people have a history or practice of sharing confidences; and when a person receives the information from a **spouse, parent, child or sibling**. In the family case the recipient may show that no duty existed, because there was no expectation of confidentiality. [VERIFY: ecfr_17cfr240_10b5_2.txt ((b)(1)-(3))]

## Insider trading penalties (3.3.2) {#ch16-penalties}

Penalties come from three directions.

- **SEC civil penalty.** A court may order a person who traded on, or tipped, inside information to pay a civil penalty of up to **three times** the profit gained or loss avoided. [VERIFY: usc_15_78u_1.txt ((a)(2) three times the profit gained or loss avoided)] A person who controlled the violator, such as an employer, can also face a penalty if it knew or recklessly ignored the risk and failed to take steps to prevent it, or failed to keep the required policies. [VERIFY: usc_15_78u_1.txt ((b)(1) controlling persons)] These civil penalties were added to the Exchange Act as Section 21A in 1988. [VERIFY: usc_15_78u_1.txt (source credit: Pub. L. 100-704, Nov. 19, 1988)]
- **Criminal penalties.** A willful violation of the Exchange Act can bring a fine of up to **$5,000,000** and up to **20 years** in prison for an individual, and a fine of up to **$25,000,000** for a firm or other entity. [VERIFY: usc_15_78ff.txt ((a))] Prison is imposed through a criminal case, not by the SEC or FINRA.
- **Private suits.** Investors who traded at about the same time on the other side of an insider's trade may sue the insider. [VERIFY: usc_15_78t_1.txt ((a) contemporaneous traders)]

FINRA adds its own sanctions for a firm or person that violates its rules, including censure, fines, suspension, expulsion of a firm and a bar that ends a person's association with any member. [VERIFY: finra_rule_8310.txt ((a))]

**Worked example.** An insider sells shares the day before bad news is released and avoids a loss of $30,000. The largest civil penalty a court may order is three times that amount: 30,000 x 3 = 90,000, or $90,000. The penalty is not the only remedy: the SEC and the Attorney General may bring their other actions in addition to it. [VERIFY: usc_15_78u_1.txt ((d)(3) remedy not exclusive)]

### Practice set: insider trading (Q15-Q24)

**Q15.** Which trade is illegal insider trading as the SEC describes it?

A. An investor buys a stock after reading the company's earnings press release
B. An analyst sells after building a forecast from public filings and store visits
C. A shareholder sells after the company publicly announces a recall
D. A company director buys shares after learning of a merger the board has not announced

### Answer key
**Q15: D** — Correct: trading while in possession of material, nonpublic information, in breach of a duty owed to the company and its shareholders, is illegal insider trading [VERIFY: investor_gov_insider_trading.txt; ecfr_17cfr240_10b5_1.txt ((a))]. Why not the others: A trades on information already released to the public; B builds a view from public sources and the analyst's own legwork; C trades after the news was announced.

<!-- TAG: s3 | OUTLINE: 3.3.2 | TEACH: ch16-insider -->

**Q16.** Under the standard the SEC uses, when is a piece of information material?

A. When it concerns a company with more than $1 billion in assets
B. When it has been reviewed and approved by the company's auditors
C. When it has already appeared in a public SEC filing
D. When a reasonable investor would likely consider it important

### Answer key
**Q16: D** — Correct: information is material if there is a substantial likelihood that a reasonable investor would consider it important [VERIFY: sec_sab_99.txt (substantial likelihood that a reasonable person would consider it important)]. Why not the others: A invents a size cutoff, when importance to an investor decides materiality; B confuses audited information with important information; C describes public information, which goes to whether it is nonpublic, not whether it is material.

<!-- TAG: s3 | OUTLINE: 3.3.2 | TEACH: ch16-insider -->

**Q17.** A company's chief financial officer tells a college friend over dinner that next week's earnings will badly miss forecasts. The friend sells her shares the next morning; the officer does not trade. Who may be liable for insider trading?

A. Only the friend, because she made the trade
B. Both the officer as tipper and the friend as tippee
C. Only the officer, because the friend owed the company no duty
D. Neither, because the officer received nothing for the tip

### Answer key
**Q17: B** — Correct: insider trading includes tipping as well as trading by the person tipped, so the officer who passed the information and the friend who traded on it may both be liable [VERIFY: investor_gov_insider_trading.txt (tipping, trading by the person tipped)]. Why not the others: A ignores that tipping is itself a violation even when the tipper does not trade; C ignores that the tippee who trades is charged too; D treats the missing payment as a defense, when the SEC brings cases against tippers and their friends and family.

<!-- TAG: s3 | OUTLINE: 3.3.2 | TEACH: ch16-tippers -->

**Q18.** An employee of a financial printing firm sets the type for a tender offer document and buys the target company's stock before the offer is announced. The employee has no relationship with the target. Which theory most directly reaches this trade?

A. Front running, because the employee traded before a block
B. Churning, because the employee traded for profit
C. Misappropriation, because the employee used information taken from work
D. Backing away, because the employee knew the price would change

### Answer key
**Q18: C** — Correct: an outsider who uses confidential information obtained through work, such as an employee of a printing firm, can be liable for misappropriating it [VERIFY: investor_gov_insider_trading.txt (law, banking, brokerage and printing firms, misappropriated)]. Why not the others: A applies to information about a block trade, not a tender offer; B is excessive trading in a customer's account; D is a market maker refusing to honor a quote.

<!-- TAG: s3 | OUTLINE: 3.3.2 | TEACH: ch16-tippers -->

**Q19.** Under SEC Rule 10b5-2, receiving material nonpublic information from which person creates a duty of trust or confidence, unless the recipient shows there was no expectation of confidentiality?

A. A neighbor met once at a community event
B. A stranger overheard in an airport lounge
C. A coworker at an unrelated company with no history of sharing confidences
D. The recipient's sibling

### Answer key
**Q19: D** — Correct: Rule 10b5-2 lists information received from a spouse, parent, child or sibling as creating a duty, subject to the recipient showing no confidentiality was expected [VERIFY: ecfr_17cfr240_10b5_2.txt ((b)(3))]. Why not the others: A has no agreement or pattern of shared confidences; B has no relationship of any kind; C rules out the history of sharing confidences that would create a duty.

<!-- TAG: s3 | OUTLINE: 3.3.2 | TEACH: ch16-tippers -->

**Q20.** A vice president learns of an unannounced product failure and sells shares the same day. She argues she sold to pay for a house, not because of the news. Under SEC Rule 10b5-1, how is her trade treated?

A. As lawful, because her reason was personal
B. As lawful, because the news was not yet final
C. As a matter for FINRA only, because she is not a broker
D. As trading on the basis of the information, because she was aware of it

### Answer key
**Q20: D** — Correct: a trade is on the basis of material nonpublic information if the person was aware of it when trading, whatever other reason the person gives [VERIFY: ecfr_17cfr240_10b5_1.txt ((b))]. Why not the others: A substitutes her stated motive for the awareness test; B adds a finality requirement the rule does not have; C misplaces the issue, since insider trading is an Exchange Act violation the SEC pursues against anyone.

<!-- TAG: s3 | OUTLINE: 3.3.2 | TEACH: ch16-insider -->

**Q21.** An individual is convicted of a willful violation of the Securities Exchange Act of 1934 for insider trading. What are the statute's maximum criminal penalties for an individual?

A. A $5,000,000 fine and 20 years in prison
B. A $10,000,000 fine and 20 years in prison
C. A $25,000,000 fine and 25 years in prison
D. A $30,000,000 fine and 30 years in prison

### Answer key
**Q21: A** — Correct: an individual faces a fine of up to $5,000,000, up to 20 years in prison, or both [VERIFY: usc_15_78ff.txt ((a))]. Why not the others: B doubles the individual fine; C uses the $25,000,000 ceiling that applies to an entity, which cannot be imprisoned; D overstates both the fine and the prison term.

<!-- TAG: s3 | OUTLINE: 3.3.2 | TEACH: ch16-penalties -->

**Q22.** An insider uses material nonpublic information to buy shares and makes a profit of $45,000. What is the largest civil penalty a court may order under the Exchange Act's insider trading penalty section?

A. $45,000
B. $90,000
C. $135,000
D. $180,000

### Answer key
**Q22: C** — Correct: the civil penalty may be up to three times the profit gained, and 45,000 x 3 = 135,000, or $135,000 [VERIFY: usc_15_78u_1.txt ((a)(2))]. Why not the others: A is the profit itself, with no multiple; B uses a multiple of two; D multiplies the profit by four.

<!-- TAG: s3 | OUTLINE: 3.3.2 | TEACH: ch16-penalties -->

**Q23.** A broker-dealer's investment bankers are advising a company on a merger that has not been announced. Which practice helps the firm meet its legal duty to prevent misuse of that information?

A. Letting research analysts attend the bankers' deal meetings
B. Keeping an information barrier between investment banking and sales and trading
C. Telling the firm's largest customers about the deal in confidence
D. Recommending the company's stock before the announcement

### Answer key
**Q23: B** — Correct: every broker-dealer must keep written policies reasonably designed to prevent misuse of material nonpublic information, and separating the deal team from sales and trading is the common way to do it [VERIFY: usc_15_78o.txt (78o(g))]. Why not the others: A moves the information toward the people who publish views on the stock; C is tipping customers; D trades on the deal information through recommendations.

<!-- TAG: s3 | OUTLINE: 3.3.2 | TEACH: ch16-tippers -->

**Q24.** Which consequence of insider trading can be imposed only through a criminal prosecution, rather than by FINRA or in an SEC civil action?

A. A bar from associating with any FINRA member
B. A prison sentence
C. A fine paid to FINRA
D. Expulsion of a firm from FINRA membership

### Answer key
**Q24: B** — Correct: imprisonment of up to 20 years is a criminal penalty for a willful violation [VERIFY: usc_15_78ff.txt ((a))]. Why not the others: A is a FINRA sanction for an individual [VERIFY: finra_rule_8310.txt ((a))]; C is also a FINRA sanction; D is FINRA's sanction against a member firm.

<!-- TAG: s3 | OUTLINE: 3.3.2 | TEACH: ch16-penalties -->

## Initial public offerings: Rule 5130 (3.3.3) {#ch16-ipo}

Hot IPOs often trade up on the first day, so FINRA keeps industry insiders from taking those shares ahead of the public. Under Rule 5130 a member may not sell a **new issue** to any account that a **restricted person** owns part of or benefits from economically, and a member or associated person may not buy a new issue for an account in which it has a beneficial interest. [VERIFY: finra_rule_5130.txt ((a)(1)-(2))] A new issue is an initial public offering of an equity security; the rule excludes many offerings, such as offerings of convertible or preferred securities, registered investment companies and real estate investment trusts. [VERIFY: finra_rule_5130.txt ((i)(9))]

**Restricted persons** include:

- broker-dealers, and the officers, directors, employees and associated persons of a broker-dealer; [VERIFY: finra_rule_5130.txt ((i)(10)(A)-(B))]
- finders and fiduciaries of the managing underwriter for that offering, such as its attorneys and accountants; [VERIFY: finra_rule_5130.txt ((i)(10)(C))]
- portfolio managers who buy and sell securities for a bank, insurance company, investment company, investment adviser or similar account; [VERIFY: finra_rule_5130.txt ((i)(10)(D))]
- certain owners of a broker-dealer; [VERIFY: finra_rule_5130.txt ((i)(10)(E))]
- certain **immediate family members** of the people above, for broker-dealer personnel when the restricted person supports or is supported by the relative, works at the firm selling the issue, or can control how the issue is allocated. [VERIFY: finra_rule_5130.txt ((i)(10)(B)(iii))]

Immediate family means parents, in-laws (mother-, father-, brother-, sister-, son- and daughter-in-law), a spouse, brothers and sisters, children, and anyone else the person materially supports. Grandparents, aunts, uncles and cousins are not on that list. [VERIFY: finra_rule_5130.txt ((i)(5))] Material support means supplying, directly or indirectly, over 25% of someone's income for the previous calendar year. Relatives on the immediate family list who share a home are presumed to support one another. [VERIFY: finra_rule_5130.txt ((i)(8))]

Two practical rules follow. First, an account is exempt when restricted persons together hold no more than **10%** of its beneficial interest (the de minimis exemption). [VERIFY: finra_rule_5130.txt ((c)(4))] Second, before selling a new issue to an account, the firm must have obtained, within the prior **12 months**, a representation that the account is eligible, and it keeps those records for at least three years after its last new-issue sale to the account. [VERIFY: finra_rule_5130.txt ((b))]

### Practice set: IPO restrictions (Q25-Q27)

**Q25.** A broker-dealer is underwriting an initial public offering of common stock. Assuming none of these people is otherwise restricted, which one may buy shares of the new issue?

A. A registered representative employed by a different broker-dealer
B. The spouse of a representative at the underwriting firm, living in the same household
C. A portfolio manager who trades for an insurance company
D. The grandmother of a representative, who receives no support from him

### Answer key
**Q25: D** — Correct: a grandparent is not an immediate family member under Rule 5130, and she is not supported by the representative, so she is not a restricted person [VERIFY: finra_rule_5130.txt ((i)(5), (i)(10)(B)(iii))]. Why not the others: A is an associated person of a broker-dealer, restricted whichever firm employs him; B is an immediate family member in the same household, treated as materially supported; C is a portfolio manager for an insurance company, a restricted category.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-ipo -->

**Q26.** An investment partnership wants to buy a new issue. Some of its partners are restricted persons. Under Rule 5130's de minimis exemption, what is the largest combined beneficial interest restricted persons may hold for the account still to qualify?

A. 3%
B. 5%
C. 8%
D. 10%

### Answer key
**Q26: D** — Correct: the exemption applies when restricted persons' beneficial interests do not exceed 10% of the account in total [VERIFY: finra_rule_5130.txt ((c)(4))]. Why not the others: A is less than a third of the threshold; B is half of the threshold; C stops short of the 10% the rule allows.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-ipo -->

**Q27.** Before selling a new issue to a customer's account, a member must have obtained a representation of the account's eligibility within what period before the sale?

A. 12 months
B. 18 months
C. 24 months
D. 36 months

### Answer key
**Q27: A** — Correct: the eligibility representation must have been obtained within the 12 months before the sale [VERIFY: finra_rule_5130.txt ((b))]. Why not the others: B adds six months to the window; C doubles the window; D is the three-year period for keeping the eligibility records, not the representation window.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-ipo -->

## Customer funds: guarantees, sharing, borrowing and lending (3.3.3) {#ch16-customer-funds}

**Improper use.** A firm or its people may not make improper use of a customer's securities or funds. [VERIFY: finra_rule_2150.txt ((a))] On the exam this means using one customer's money for another customer, for the firm or for yourself: covering a shortfall elsewhere, paying personal bills, or moving money without authority. MSRB Rule G-25 carries the same idea for municipal securities.

**No guarantees against loss.** No firm or associated person may guarantee a customer against loss in a securities transaction or account. [VERIFY: finra_rule_2150.txt ((b))] A promise to make up a customer's losses is prohibited even if it is never called on. Two narrow points: a guarantee that an issuer builds into a security for all its holders is not covered, and a **firm** (not an individual representative) may decide after the fact to reimburse a customer's loss or correct a genuine error, reporting the payment as required. [VERIFY: finra_rule_2150.txt (Supplementary Material .01-.02)]

**Sharing in a customer's account.** An associated person may share in the profits or losses of a customer's account only if:

1. the employing firm gives prior written authorization;
2. the customer gives prior written authorization; and
3. the person shares only in direct proportion to the money he or she contributed to the account. [VERIFY: finra_rule_2150.txt ((c)(1)(A))]

Accounts of the person's immediate family are exempt from the direct-proportion limit, though not from the written authorizations. [VERIFY: finra_rule_2150.txt ((c)(1)(B))] The firm keeps the authorizations for at least six years after the account closes. [VERIFY: finra_rule_2150.txt (Supplementary Material .03)]

**Worked example.** A representative and a customer open a joint account with the needed approvals. The representative puts in $12,000 and the customer puts in $36,000, so the account starts with $48,000. The representative may share in gains and losses only in proportion to that contribution: 12,000 / 48,000 x 100 = 25, so 25% of the profits or losses.

**Borrowing from or lending to customers.** A registered person may not borrow money from or lend money to a customer unless the firm has written procedures allowing it and the arrangement fits one of five cases: the customer is an immediate family member; the customer is a lender, such as a bank, acting in its normal lending business; both are registered persons at the same firm; the loan rests on a personal relationship outside the brokerage relationship; or it rests on an outside business relationship. [VERIFY: finra_rule_3240.txt ((a))] For the last three cases the representative must notify the firm first and the firm must approve in writing in advance; firm procedures may waive notice for family loans and for loans from a lending institution on the terms it offers the general public. [VERIFY: finra_rule_3240.txt ((b))] A representative borrowing from a customer met only through the brokerage relationship has none of these bases.

## Misrepresentations, omissions and selling dividends (3.3.3) {#ch16-misrep}

Rule 10b-5 makes it unlawful to make an untrue statement of a material fact, or to leave out a material fact that is needed to keep what was said from being misleading, in connection with buying or selling a security. [VERIFY: ecfr_17cfr240_10b_5.txt ((b))] An omission can deceive as well as a false statement: describing a fund's past returns while leaving out that it lost a third of its value last year misleads the customer.

**Selling dividends.** When recommending investment company shares, a member may not suggest that buying shortly before an ex-dividend date is an advantage to the buyer, unless there is a specific, clearly described tax or other benefit. [VERIFY: finra_rule_2341.txt ((e) Selling Dividends)] A share's price may fall by about the amount of a significant dividend on the ex-dividend date, so buying just before it creates no value: the buyer simply receives part of the purchase price back as a distribution. [VERIFY: investor_gov_ex_dividend.txt (price may fall by that amount on the ex-dividend date)] The same rule says a fund's long-term capital gains distributions may not be presented as part of its income yield. [VERIFY: finra_rule_2341.txt ((e))]

### Practice set: customer funds and misstatements (Q28-Q33)

**Q28.** A customer is nervous about a stock purchase. The representative says, "If this goes down, I'll cover the loss myself." What has the representative done?

A. Made a guarantee against loss, which is prohibited
B. Created a discretionary account by oral agreement
C. Offered an after-the-fact reimbursement that is permitted
D. Formed a sharing arrangement that only needs the customer's consent

### Answer key
**Q28: A** — Correct: no associated person may guarantee a customer against loss in a securities transaction, whether or not the promise is ever used [VERIFY: finra_rule_2150.txt ((b))]. Why not the others: B confuses a loss promise with trading authority, which needs written authorization; C describes something only the firm may do, after the fact, and never a representative's advance promise; D is wrong twice, since sharing needs the firm's written approval too and a loss promise is not proportional sharing.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-customer-funds -->

**Q29.** With written approval from her firm and the customer, a representative opens a joint account with a customer who is not a relative. She contributes $15,000 and the customer contributes $60,000. In what share may she take part in the account's profits and losses?

A. 15%
B. 18%
C. 20%
D. 50%

### Answer key
**Q29: C** — Correct: she may share only in direct proportion to her contribution; the account holds 15,000 + 60,000 = 75,000, and 15,000 / 75,000 x 100 = 20, so her share is 20% [VERIFY: finra_rule_2150.txt ((c)(1)(A)(iii))]. Why not the others: A reads the dollar figure in thousands as a percent; B is not a ratio of any two figures in the stem; D splits evenly, which only an immediate family account could do without regard to contributions.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-customer-funds -->

**Q30.** A representative tells a customer to buy shares of a mutual fund this week because the fund goes ex-dividend next week, "so you get the dividend right away." There is no specific tax or other benefit to the customer. What is this practice called?

A. Selling dividends
B. Marking the close
C. Trading ahead of a customer order
D. Freeriding

### Answer key
**Q30: A** — Correct: implying that buying fund shares just before an ex-dividend date is an advantage, without a specific described benefit, is selling dividends, which FINRA prohibits [VERIFY: finra_rule_2341.txt ((e))]. Why not the others: B is trading at the end of the day to set a closing price; C is a firm trading for itself ahead of an order it holds; D is selling before paying for a purchase in a cash account.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-misrep -->

**Q31.** Under FINRA Rule 3240, assuming the firm's written procedures allow it, which loan between a registered representative and a customer can be permitted?

A. A loan from a customer that is a bank, made in its ordinary lending business
B. A loan from a customer the representative knows only through the account
C. A loan to a customer to help meet a margin call, with no outside relationship
D. A loan from a customer who is a registered person at a different firm

### Answer key
**Q31: A** — Correct: a customer that is a lending institution acting in the ordinary course of its business is one of the permitted cases [VERIFY: finra_rule_3240.txt ((a)(2)(B))]. Why not the others: B has only the brokerage relationship, which is not a permitted basis; C has no family, lender, same-firm, personal or business relationship to rest on; D misreads the registered-person case, which covers only two registered persons of the same member.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-customer-funds -->

**Q32.** A representative tells a customer that a bond fund "has paid steady income for ten years," which is true, but does not mention that the fund lost 30% of its value last year. Which concept does this most clearly illustrate?

A. Churning, because the fund was recommended
B. An omission of a material fact that makes the statement misleading
C. Backing away, because the representative did not quote a price
D. A guarantee against loss, because income was described

### Answer key
**Q32: B** — Correct: leaving out a material fact needed to keep a true statement from misleading is prohibited under Rule 10b-5 [VERIFY: ecfr_17cfr240_10b_5.txt ((b))]. Why not the others: A needs excessive trading, not a single description of a fund; C is a market maker's refusal to honor a quote; D needs a promise to cover losses, which the representative never made.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-misrep -->

**Q33.** A representative moves $8,000 from a customer's cash balance into another customer's account to meet that customer's margin call, planning to move it back the following week. Neither customer authorized the transfer. What is the violation?

A. Freeriding under Regulation T
B. Sharing in a customer's account
C. Improper use of customer funds
D. Selling away

### Answer key
**Q33: C** — Correct: using one customer's money to cover another customer's obligations is improper use of customer funds, whatever the plan to repay [VERIFY: finra_rule_2150.txt ((a))]. Why not the others: A is a customer selling before paying in a cash account; B is a representative taking part in an account's profits or losses; D is selling securities outside the firm.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-customer-funds -->

## Financial exploitation of specified adults (3.3.3) {#ch16-seniors}

FINRA Rule 2165 protects a **specified adult**: anyone age 65 or older, or an adult of 18 or more who, the firm reasonably believes, cannot look after their own interests because of a physical or mental impairment. [VERIFY: finra_rule_2165.txt ((a)(1))] **Financial exploitation** means taking, withholding or using the person's funds or securities wrongfully or without authority, or using deception, intimidation or undue influence, including through a power of attorney or guardianship, to gain control of or convert the person's assets. [VERIFY: finra_rule_2165.txt ((a)(4))]

When a firm reasonably believes exploitation has happened, is happening, was attempted or will be attempted, it may put a **temporary hold** on money or securities leaving the account, or on a trade in it. [VERIFY: finra_rule_2165.txt ((b)(1))] The firm must then:

- notify, orally or in writing, all parties authorized on the account (other than anyone suspected) and the trusted contact person, within **2 business days** of placing the hold; and
- begin an internal review at once. [VERIFY: finra_rule_2165.txt ((b)(1)(B)-(C))]

The hold expires within **15 business days** unless a regulator or court ends or extends it. If the internal review supports the firm's belief, the firm may extend it by up to 10 more business days, and by up to 30 more business days after it has reported the matter to a state regulator, agency or court. [VERIFY: finra_rule_2165.txt ((b)(2)-(4))] As of October 2026 these are the periods in the rule; check finra.org for later amendments. Only a person in a supervisory, compliance or legal role, named by title in the firm's procedures, may place or extend a hold. [VERIFY: finra_rule_2165.txt ((c)(2))]

The rule permits a hold; it does not require one. The trusted contact person and the account information that goes with it are covered in Chapter 13.

### Practice set: specified adults (Q34-Q35)

**Q34.** Under FINRA Rule 2165, a customer with no impairment becomes a specified adult at what age?

A. 55
B. 60
C. 65
D. 70

### Answer key
**Q34: C** — Correct: a natural person age 65 or older is a specified adult, as is a person age 18 or older with an impairment the firm reasonably believes leaves the person unable to protect his or her interests [VERIFY: finra_rule_2165.txt ((a)(1))]. Why not the others: A sets the age ten years too low; B sets it five years too low; D sets it five years too high.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-seniors -->

**Q35.** A firm places a temporary hold on a disbursement from a 79-year-old customer's account because it suspects a new "caregiver" is exploiting her. If no extension applies and no regulator or court acts, the hold expires no later than how many business days after it was first placed?

A. 5
B. 10
C. 12
D. 15

### Answer key
**Q35: D** — Correct: the initial hold expires no later than 15 business days after it was placed, unless a regulator or court ends or extends it, or the firm extends it under the rule [VERIFY: finra_rule_2165.txt ((b)(2))]. Why not the others: A is not a period in the rule; B is the length of the firm's first extension, not the initial hold; C is not a period in the rule.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-seniors -->

## Unregistered persons and selling away (3.3.3) {#ch16-unregistered}

Each person engaged in a member's investment banking or securities business must be registered with FINRA in the category that fits the person's duties. [VERIFY: finra_rule_1210.txt (each person engaged in the investment banking or securities business)] In practice an unregistered employee, such as a sales assistant, may handle clerical and administrative work but may not solicit customers or accept their orders; a customer who calls with an order is passed to a registered person. Chapter 17 covers which functions need which registration.

<!-- FACT-CHECK: unregistered assistant may not solicit or take orders; framed as a consequence of Rule 1210's requirement that persons engaged in the securities business be registered | finra_rule_1210.txt l.4; confirm whether Ch17 cites a more specific primary source -->

**Paying unregistered persons.** Under FINRA Rule 2040, a member or associated person may not pay commissions or other transaction-based compensation to anyone who would have to be registered as a broker-dealer because of that payment and the activity behind it, and may not pay a registered person except in compliance with the securities laws and FINRA rules. [VERIFY: finra_rule_2040.txt ((a))] Two exceptions come up on the exam:

- **Retiring representatives.** A firm may keep paying a retired representative's commissions on accounts of his or her continuing customers if a bona fide written contract, made while the person was still registered, bars the retiree from soliciting new business, opening accounts or servicing the accounts. [VERIFY: finra_rule_2040.txt ((b))]
- **Foreign finders.** A firm may pay a nonregistered foreign finder who refers foreign customers, if the conditions in the rule are met, including written disclosure to the customers. [VERIFY: finra_rule_2040.txt ((c))]

**Selling away.** A representative who sells securities to customers outside the firm, without telling it, is "selling away." Before taking part in any private securities transaction, an associated person must give the firm written notice describing the transaction and the person's role. [VERIFY: finra_rule_3280.txt ((b))] Chapter 17 covers the approval process and the related rule on outside business activities.

## Records, signatures and regulatory requests (3.3.3) {#ch16-records}

Firms must make and keep the books and records the FINRA rules and the Exchange Act require. Records with no other specified period are kept for at least **six years**. [VERIFY: finra_rule_4511.txt ((a)-(b))] Making a record false defeats the purpose, and FINRA treats forgery, falsifying records and the unauthorized use of signatures as serious misconduct. [VERIFY: finra_sanction_guidelines.txt (Forgery, Unauthorized Use of Signatures, or Falsification of Records)] Common examples:

- **Backdating or altering** a record, such as changing the time on an order ticket or the date on an account form.
- **Signatures of convenience.** Signing a customer's name, or reusing or altering a signed form, even when the customer agreed or the trade was authorized. FINRA still sanctions it; customer approval and an authorized trade only reduce the sanction, and one factor it weighs is whether the customer saw the document before the signature went on it. [VERIFY: finra_sanction_guidelines.txt (Forgery, Unauthorized Use of Signatures, mitigating factors)]


**Responding to regulators.** Under FINRA Rule 8210, FINRA staff may require a member or associated person to provide information orally, in writing or electronically, to testify, and to make books and records available for inspection, in an investigation or examination. [VERIFY: finra_rule_8210.txt ((a))] Failing to provide the information is a violation in itself. [VERIFY: finra_rule_8210.txt ((c) requirement to comply)] FINRA's guidelines treat no response at all, or an untruthful or incomplete one, as serious enough that a bar is the standard sanction for an individual. [VERIFY: finra_sanction_guidelines.txt (Failure to Respond, a bar is standard)]


### Practice set: registration, records and requests (Q36-Q40)

**Q36.** Which payment by a member firm is permitted under FINRA Rule 2040?

A. Continuing commissions to a retired representative under a contract signed while registered that bars soliciting new business
B. A referral commission on each trade to an unregistered local accountant who steers clients to the firm
C. A share of commissions to a representative's unregistered spouse who answers customer calls
D. Transaction-based fees to a former representative whose registration lapsed and who still services accounts

### Answer key
**Q36: A** — Correct: a firm may pay a retiring representative continuing commissions under a bona fide contract made while registered that bars soliciting new business, opening accounts or servicing them [VERIFY: finra_rule_2040.txt ((b))]. Why not the others: B pays transaction-based compensation to an unregistered person for bringing in business; C shares commissions with an unregistered person; D pays someone who is still servicing accounts, which the retirement exception rules out.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-unregistered -->

**Q37.** A representative's unregistered sales assistant takes a call from a customer who wants to buy 300 shares of a stock right away. The representative is out of the office. What should the assistant do?

A. Pass the order to a registered person rather than accept it
B. Enter the order and have the representative initial the ticket later
C. Enter the order because the customer, not the assistant, chose the stock
D. Recommend a limit order instead and then enter it

### Answer key
**Q37: A** — Correct: accepting customer orders is part of the securities business, so the person who takes the order must be registered, and an unregistered assistant hands it off [VERIFY: finra_rule_1210.txt (each person engaged in the investment banking or securities business)]. Why not the others: B lets an unregistered person accept the order and uses a later signature to cover it; C treats an unsolicited order as something anyone may accept; D adds a recommendation, a second registered function, to the first.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-unregistered -->

**Q38.** A customer who travels often signs several blank account forms and asks the representative to fill them in later "so I don't hold things up." The representative later completes and submits them. How should this be viewed?

A. As acceptable, because the customer requested it
B. As acceptable, if the representative keeps copies for six years
C. As acceptable, once a principal signs the completed forms
D. As improper use of signatures that makes the firm's records false

### Answer key
**Q38: D** — Correct: using pre-signed forms, even at the customer's request, puts a signature on a document the customer never saw in final form, which FINRA sanctions as unauthorized use of signatures [VERIFY: finra_sanction_guidelines.txt (Forgery, Unauthorized Use of Signatures, mitigating factors)]. Why not the others: A treats customer consent as a cure, when it only reduces the sanction; B confuses keeping records with making them accurately; C adds a principal's signature, which does not make the customer's signature genuine.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-records -->

**Q39.** Under FINRA Rule 4511, a FINRA-required record for which no other rule sets a retention period must be kept for at least how many years?

A. 3
B. 4
C. 6
D. 10

### Answer key
**Q39: C** — Correct: books and records with no specified period are preserved for at least six years [VERIFY: finra_rule_4511.txt ((b))]. Why not the others: A is half the default period; B falls two years short; D overstates the default by four years.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-records -->

**Q40.** FINRA staff examining a firm send a registered representative a written request under Rule 8210 for copies of her emails with a customer. She decides not to respond because she believes she did nothing wrong. What is the result?

A. Nothing, because Rule 8210 requests are voluntary for individuals
B. Her failure to respond is itself a violation that FINRA can sanction
C. Nothing, until the SEC issues a subpoena for the same emails
D. Only the firm can be sanctioned, because the request concerns its records

### Answer key
**Q40: B** — Correct: Rule 8210 lets FINRA require associated persons to provide information and documents, and refusing is a separate violation that can lead to sanctions up to a bar [VERIFY: finra_rule_8210.txt ((c) requirement to comply); finra_sanction_guidelines.txt (Failure to Respond, a bar is standard)]. Why not the others: A treats a FINRA requirement as optional; C says only a court-style subpoena can compel her, when FINRA's own rule does; D ignores that the rule applies to associated persons as well as firms.

<!-- TAG: s3 | OUTLINE: 3.3.3 | TEACH: ch16-records -->
