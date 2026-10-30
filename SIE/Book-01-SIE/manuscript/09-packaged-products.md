<!-- drafting-notes
Chapter 9, SIE Task 11 (drafted 2026-10-22). Outline 2.1.4 (packaged products), section s2, 45 items.
Every VERIFY names a file in tools/refcache/. Files first fetched 2026-10-22 for this chapter are
listed in tools/refcache/_pending/09-packaged-products.json (controller merges into index.json).
Written fresh: no outline wording beyond short headings, no rule or bulletin text copied, no person
names, no fictional names (generic roles only). No figure in this chapter.
Ownership: ETFs, REITs, hedge funds and 529 plans belong to Ch10; this chapter names ETFs only where
a cited source compares them with mutual funds, and no item keys on an ETF fact.
The variable annuity SAI on EDGAR (sec_edgar_va_sai_497.txt) is a feature-definition source only
(annuity units, assumed investment return); the issuer is never named in print.
12b-1 and sales-charge ceilings are printed only from FINRA Rule 2341 (finra_rule_2341.txt), which is
the rule's own primary text. The 13-month letter-of-intent window is printed only as one fund's
example (sec_edgar_mf_prospectus_loi_497.txt, issuer never named); the early-withdrawal 10% tax is from
IRS Publication 575 (2025), named with its year in print.
-->

# Chapter 9: Packaged Products

This chapter covers outline topic 2.1.4: products that pool many investors' money into one professionally assembled portfolio. Mutual funds, closed-end funds, unit investment trusts and variable annuities all do that, but they differ in how you buy in, how you get out, how the price is set and what you pay along the way. The exam tests those differences, the vocabulary of loads and share classes, and the discounts a customer is owed on a large purchase. Four short calculations live here: net asset value, public offering price, the sales charge as a percent, and breakpoint savings. Each is worked once in the text before you practice it. Exchange-traded funds, REITs, hedge funds and 529 plans are covered in Chapter 10.

## Investment companies under the 1940 Act (2.1.4) {#ch09-investment-companies}

The Investment Company Act of 1940 sorts investment companies into three principal classes. [VERIFY: usc_15_80a_4.txt (§80a-4, three principal classes)]

- **Face-amount certificate company.** Its business is issuing face-amount certificates of the installment type: the investor pays in over time and is promised a stated sum. [VERIFY: usc_15_80a_4.txt (§80a-4(1))] It is one of the three classes the exam expects you to name.
- **Unit investment trust (UIT).** It is organized under a trust indenture or a similar instrument, has no board of directors, and issues only redeemable securities, each an undivided interest in a unit of specified securities. [VERIFY: usc_15_80a_4.txt (§80a-4(2))]
- **Management company.** This is the catch-all: any investment company that is neither of the other two. [VERIFY: usc_15_80a_4.txt (§80a-4(3))]

Management companies are then split two ways. The first split is about getting out. An **open-end** company is one that offers or has outstanding a redeemable security it issued, meaning a holder can hand shares back to the fund for cash. A **closed-end** company is any management company that is not open-end. [VERIFY: usc_15_80a_5.txt (§80a-5(a)(1)-(2))] A mutual fund is the everyday name for an open-end company. [VERIFY: investor_gov_mutual_funds.txt (What are mutual funds?)]

The second split is about spreading risk. A **diversified** management company meets a three-number test, and the exam likes the numbers: [VERIFY: usc_15_80a_5.txt (§80a-5(b)(1))]

1. At least 75% of the value of total assets is in cash and cash items, government securities, securities of other investment companies, and other securities.
2. Within that 75%, holdings of any one issuer are limited to no more than 5% of the fund's total assets.
3. Also within that 75%, the fund may hold no more than 10% of any one issuer's outstanding voting securities.

A company that does not meet the test is **non-diversified**. [VERIFY: usc_15_80a_5.txt (§80a-5(b)(2))] The other 25% of assets is outside the test, so a diversified fund can still hold one large position there.

### Practice set: investment companies (Q1-Q5)

**Q1.** Into which three principal classes does the Investment Company Act of 1940 divide investment companies?

A. Open-end funds, closed-end funds and exchange-traded funds
B. Face-amount certificate companies, UITs and management companies
C. Mutual funds, hedge funds and real estate investment trusts (REITs)
D. Diversified, non-diversified and interval companies

### Answer key
**Q1: B** — Correct: the Act names three principal classes, face-amount certificate companies, unit investment trusts and management companies [VERIFY: usc_15_80a_4.txt (§80a-4, three principal classes)]. Why not the others: A lists the two subclasses of one class, management companies, plus a product that registers inside an existing class rather than forming its own; C mixes product labels, not statutory classes, and two of them are outside this chapter's scope; D gives the diversified split, which subdivides management companies only, plus a kind of closed-end fund.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-investment-companies -->

**Q2.** An investment company is organized under a trust indenture, has no board of directors, and issues only redeemable securities, each an undivided interest in a set group of securities. How does the Investment Company Act classify it?

A. As a closed-end management company
B. As a unit investment trust
C. As a face-amount certificate company
D. As an open-end management company

### Answer key
**Q2: B** — Correct: a trust with no board that issues only redeemable interests in a unit of specified securities is the Act's unit investment trust [VERIFY: usc_15_80a_4.txt (§80a-4(2))]. Why not the others: A is a management company, and a closed-end one by definition does not issue redeemable shares; C issues installment-type certificates promising a stated sum; D is a management company, the class the Act keeps for issuers that are neither UITs nor face-amount certificate companies.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-investment-companies -->

**Q3.** Which feature makes a management company an open-end company under the Act?

A. It offers for sale, or has outstanding, a redeemable security it issued
B. Its shares are listed on a national securities exchange
C. At least 75% of its total assets meet the Act's diversification test
D. It holds a fixed portfolio until a set termination date

### Answer key
**Q3: A** — Correct: the Act defines an open-end company by its redeemable securities, the ones a holder can return to the fund for cash [VERIFY: usc_15_80a_5.txt (§80a-5(a)(1))]. Why not the others: B describes how publicly traded closed-end fund shares change hands after their offering; C is the diversified test, a separate way of splitting management companies; D describes a unit investment trust.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-investment-companies -->

**Q4.** A management company wants to be classified as diversified. Within the 75% of its assets that the test measures, what is the largest share of any one issuer's outstanding voting securities it may hold?

A. 5%
B. 7.5%
C. 10%
D. 25%

### Answer key
**Q4: C** — Correct: inside the 75% portion, the fund may own no more than 10% of an issuer's outstanding voting securities, alongside the separate limit of 5% of its own total assets in that issuer [VERIFY: usc_15_80a_5.txt (§80a-5(b)(1))]. Why not the others: A is the limit measured against the fund's total assets, not against the issuer's voting shares; B multiplies the 10% limit by the 75% portion, which the test never does; D is the share of assets left outside the test.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-investment-companies -->

**Q5.** An investment company's business is issuing installment-type certificates that promise the holder a stated sum. Which class of investment company is it?

A. A unit investment trust
B. A non-diversified closed-end company
C. An open-end management company
D. A face-amount certificate company

### Answer key
**Q5: D** — Correct: issuing face-amount certificates of the installment type is what defines a face-amount certificate company [VERIFY: usc_15_80a_4.txt (§80a-4(1))]. Why not the others: A issues redeemable units in a set group of securities; B is a management company that neither issues redeemable shares nor meets the diversification test; C is a management company that issues redeemable shares.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-investment-companies -->

## Open-end funds (mutual funds) (2.1.4) {#ch09-open-end}

A mutual fund pools money from many investors and invests it in stocks, bonds, money market instruments or a mix, under an SEC-registered investment adviser. Each share is a proportional slice of the portfolio and of whatever it gains or loses. [VERIFY: investor_gov_mutual_funds.txt (What are mutual funds?)]

**How you buy and sell.** You do not trade mutual fund shares with other investors on an exchange. You buy them from the fund (directly or through a broker or adviser), and when you want out, you sell them back to the fund. That sale is a **redemption**. [VERIFY: investor_gov_mutual_funds.txt (How do I buy and sell mutual funds?)] Because the fund keeps issuing new shares to buyers and redeeming shares from sellers, the number of shares outstanding changes every day. [VERIFY: investor_gov_nav.txt (shares held by investors also changes daily)]

**Forward pricing.** A fund may sell or redeem its shares only at a price based on the net asset value **next computed after** it receives the order. [VERIFY: ecfr_17cfr270_22c_1.txt ((a) next computed after receipt)] The fund must compute that value at least once a day, Monday through Friday, at the time or times its board sets. [VERIFY: ecfr_17cfr270_22c_1.txt ((b) no less frequently than once daily)] Most funds price after the major exchanges close. [VERIFY: investor_gov_nav.txt (typically after the major U.S. exchanges close)] The practical result: an order placed at mid-morning is filled at that day's closing value, so the buyer does not know the exact price when placing the order. [VERIFY: investor_gov_mf_etf_characteristics.txt (How they are priced: you will not know the exact price)] Using yesterday's price for today's order, often called backward pricing, is what the rule prevents.

**Getting paid.** The Act bars a registered fund from suspending redemptions or delaying payment for more than **seven days** after shares are tendered, except in listed situations such as an NYSE closing other than a normal weekend or holiday. [VERIFY: usc_15_80a_22.txt (§80a-22(e) seven days; NYSE closed)]

**How investors earn.** A fund can pay you in three ways: dividends from the income its holdings earn, capital gains distributions when it sells holdings at a profit (net of losses, usually at year end), and a rise in its NAV. Funds usually let you take distributions in cash or reinvest them in more shares. [VERIFY: investor_gov_mutual_funds.txt (How do I earn money from mutual funds?)]

**Risk.** Mutual funds are not insured or backed by the FDIC or any other government agency, and you can lose money, including money you invested. [VERIFY: investor_gov_mutual_funds.txt (What are the risks: not insured by the FDIC)] That holds even when the shares are bought at a bank branch.

**Selling dividends.** FINRA Rule 2341 bars a representative from saying or implying that buying fund shares just before an ex-dividend date is an advantage, unless there are specific, clearly described tax or other advantages to that customer. The same rule bars presenting capital gains distributions as part of a fund's income yield. [VERIFY: finra_rule_2341.txt ((e) Selling Dividends)]

### Practice set: open-end funds (Q6-Q11)

**Q6.** A customer wants to sell her mutual fund shares. Who normally buys them from her?

A. Another investor, matched on a stock exchange
B. The fund, which redeems them at NAV-based prices
C. A market maker posting a negotiated bid price on the exchange
D. The fund's custodian, at the prior day's close

### Answer key
**Q6: B** — Correct: mutual fund shares are redeemable, so the holder sells them back to the fund at the next calculated NAV, less any fees charged on redemption [VERIFY: investor_gov_mutual_funds.txt (How do I buy and sell mutual funds?)]. Why not the others: A describes how exchange-listed shares change hands, not a redemption; C also describes exchange trading, which mutual fund shares do not use; D names the bank that holds the fund's assets and uses yesterday's price, which forward pricing forbids.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-open-end -->

**Q7.** A customer's order to buy shares of an open-end fund reaches the fund in the late morning. The fund computes its net asset value once a day, after the market close. At what price is the order filled?

A. The value the fund computed at the previous day's close
B. The value the fund computes after the close that same day
C. The market value of the portfolio at the moment the order arrived
D. The average of the previous and the current day's values

### Answer key
**Q7: B** — Correct: forward pricing requires the fund to use the net asset value next computed after it receives the order, which here is that afternoon's value [VERIFY: ecfr_17cfr270_22c_1.txt ((a) next computed after receipt)]. Why not the others: A is backward pricing, using a value computed before the order arrived; C assumes intraday pricing, which a fund that prices once a day does not do; D invents a blended price that the rule does not allow.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-open-end -->

**Q8.** A customer tenders mutual fund shares for redemption on an ordinary trading day. Absent a listed exception such as an NYSE closing, the Investment Company Act bars the fund from delaying payment for more than how long?

A. 3 business days
B. 5 business days
C. 7 days
D. 10 business days

### Answer key
**Q8: C** — Correct: a registered fund may not postpone payment on a tendered redeemable security for more than seven days, outside the exceptions the Act lists [VERIFY: usc_15_80a_22.txt (§80a-22(e) seven days; NYSE closed)]. Why not the others: A is shorter than the Act's limit, which is stated in days, not business days; B is also shorter than the limit and uses business days; D runs past the seven-day limit.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-open-end -->

**Q9.** A customer buys shares of a money market mutual fund at a branch of her bank and assumes they carry FDIC insurance. Which response is accurate?

A. Mutual fund shares are not FDIC-insured and can lose value
B. They are insured up to the standard deposit limit
C. They are insured because a bank sold them
D. They are covered by the FDIC only if the fund holds Treasury bills

### Answer key
**Q9: A** — Correct: mutual funds are not insured or backed by the FDIC or any government agency, and an investor can lose money in them [VERIFY: investor_gov_mutual_funds.txt (What are the risks: not insured by the FDIC)]. Why not the others: B treats fund shares as if they were bank deposits; C confuses where a product is sold with what it is; D invents insurance that depends on the fund's holdings.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-open-end -->

**Q10.** A representative urges a customer to buy fund shares right before the fund's ex-dividend date so the customer can "get the dividend." No special tax or other benefit applies to this customer. What is wrong with the pitch?

A. Mutual funds do not pay dividends, only capital gains distributions
B. The customer must hold the shares for a year before any distribution
C. The fund must first obtain the customer's written consent to the dividend
D. It is a sales practice that FINRA's investment company rule prohibits

### Answer key
**Q10: D** — Correct: FINRA Rule 2341 bars stating or implying that buying shortly before an ex-dividend date is an advantage, unless specific, clearly described advantages apply to the buyer [VERIFY: finra_rule_2341.txt ((e) Selling Dividends)]. Why not the others: A is false, because funds pass portfolio income to holders as dividends; B invents a holding period for distributions; C invents a consent step that no rule requires.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-open-end -->

**Q11.** A mutual fund sells portfolio securities that have risen in value. What does the fund typically do with the net gains?

A. It distributes them to shareholders, who can usually reinvest them
B. It keeps them inside the portfolio for good, so the NAV alone reflects them
C. It pays them to the investment adviser as a performance fee
D. It uses them to buy back its own shares

### Answer key
**Q11: A** — Correct: a fund distributes realized capital gains, net of losses, to its investors, usually at year end, and typically offers to reinvest them in more shares [VERIFY: investor_gov_mutual_funds.txt (How do I earn money from mutual funds?)]. Why not the others: B ignores the capital gains distribution that funds make; C confuses gains that belong to shareholders with the adviser's management fee; D confuses distributions with redemptions, which happen only when holders ask.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-open-end -->

## Closed-end funds (2.1.4) {#ch09-closed-end}

A closed-end fund also pools investors' money under an SEC-registered adviser, and it is registered with and regulated by the SEC. [VERIFY: investor_gov_publicly_traded_cefs.txt (like other investment companies)] What makes it different is the exit door.

- **A fixed offering, then exchange trading.** A publicly traded closed-end fund sells its shares in a public offering. After that, the shares trade on a national securities exchange at market prices. [VERIFY: investor_gov_publicly_traded_cefs.txt (sell their shares in a public offering; trade on exchanges)]
- **No duty to redeem.** Unlike a mutual fund, it does not have to buy shares back from holders. [VERIFY: investor_gov_publicly_traded_cefs.txt (not required to buy back shares)] To get out, a holder sells to another investor through a broker.
- **Premium or discount.** Supply and demand set the market price, so it can sit above or below the value of the fund's underlying holdings. [VERIFY: investor_gov_publicly_traded_cefs.txt (market price may be greater or less)] Trading above the per-share NAV is a **premium**; trading below it is a **discount**. [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (premium: market price higher than NAV; discount: lower)]
- **No daily NAV duty.** Because its shares generally are not redeemable, a closed-end fund is not under the every-business-day NAV requirement that applies to mutual funds and UITs. [VERIFY: investor_gov_nav.txt (closed-end fund is not subject to this requirement)]
- **Flexibility.** Its managers may hold less liquid assets, and some funds pay distributions on a set schedule under a managed distribution policy, which is predictable but not assured. [VERIFY: investor_gov_publicly_traded_cefs.txt (less liquid assets; managed distribution policy)]

| | Open-end (mutual fund) | Closed-end (publicly traded) |
|---|---|---|
| Shares offered | Continuously, as buyers arrive | In a public offering; afterward, holders trade on an exchange |
| How you buy | From the fund, at the next computed NAV plus any load | On an exchange, at the market price |
| How you sell | Redeem to the fund at the next computed NAV, less any fees | Sell on the exchange to another investor |
| Price set by | The fund's NAV calculation | Supply and demand (premium or discount to NAV) |

### Practice set: closed-end funds (Q12-Q15)

**Q12.** After its offering is complete, how does an investor usually buy shares of a publicly traded closed-end fund?

A. From the fund itself, at the next NAV it computes after the order
B. From the fund's sponsor, which redeems and resells units on request
C. Through a letter of intent signed with the fund's underwriter
D. On an exchange, at a market price that can differ from NAV

### Answer key
**Q12: D** — Correct: after its public offering, a closed-end fund's shares trade on a national securities exchange at market prices, which may be above or below the value of its holdings [VERIFY: investor_gov_publicly_traded_cefs.txt (sell their shares in a public offering; trade on exchanges)]. Why not the others: A describes buying mutual fund shares; B describes a unit investment trust sponsor's secondary market; C is a breakpoint tool for front-end load funds, not a way to buy listed shares.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-closed-end -->

**Q13.** A closed-end fund's holdings, less its liabilities, work out to $20 a share. Its shares trade on an exchange at $18. Which describes the shares?

A. They trade at a premium to the fund's per-share value
B. They trade at a discount to the fund's per-share value
C. The fund must buy shares back from holders at $20
D. Holders may redeem shares with the fund at $20

### Answer key
**Q13: B** — Correct: a market price below the per-share NAV is a discount, here 20 - 18 = 2 dollars a share, and a closed-end fund's price can sit below its holdings' value [VERIFY: investor_gov_publicly_traded_cefs.txt (market price may be greater or less); investor_gov_mf_etf_fees_bulletin.txt (premium: market price higher than NAV; discount: lower)]. Why not the others: A is the reverse case, a market price above the per-share value; C invents a buyback duty that closed-end funds do not have; D treats the shares as redeemable, which is the mutual fund model.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-closed-end -->

**Q14.** Which feature sets a publicly traded closed-end fund apart from a mutual fund?

A. It is not required to buy back shares from its holders
B. Its portfolio is managed by an investment adviser registered with the SEC
C. It pools money from many investors
D. It is registered with the SEC

### Answer key
**Q14: A** — Correct: unlike a mutual fund, a closed-end fund does not have to repurchase shares from its holders, who sell on an exchange instead [VERIFY: investor_gov_publicly_traded_cefs.txt (not required to buy back shares)]. Why not the others: B is shared by both, since both use SEC-registered advisers; C is the pooling feature every investment company has; D is also shared, because both register with the SEC.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-closed-end -->

**Q15.** Which of these is not required to compute its net asset value every business day?

A. A closed-end fund whose shares are not redeemable
B. A mutual fund that sells shares continuously
C. A unit investment trust with redeemable units
D. A money market fund holding short-term debt securities

### Answer key
**Q15: A** — Correct: mutual funds and UITs generally must compute NAV at least once every business day, but a closed-end fund, whose shares generally are not redeemable, is not under that requirement [VERIFY: investor_gov_nav.txt (closed-end fund is not subject to this requirement)]. Why not the others: B is an open-end fund, which prices daily so it can sell and redeem at the next computed value; C issues redeemable units, so the daily duty applies to it; D is a kind of mutual fund and prices daily like one.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-closed-end -->

## Unit investment trusts (2.1.4) {#ch09-uits}

A UIT is the third basic type of investment company, next to open-end and closed-end funds. [VERIFY: investor_gov_uits.txt (one of three basic types)] It borrows a feature from each of them.

- **Like a closed-end fund,** it typically makes a one-time public offering of a fixed number of units. [VERIFY: investor_gov_uits.txt (one-time public offering of a fixed number of units)]
- **Like a mutual fund,** its units are typically redeemable: the trust buys units back at about their NAV. Many sponsors also keep a secondary market where units trade at market prices. [VERIFY: investor_gov_uits.txt (redeemable units; sponsors maintain a secondary market)]

Three more features set it apart:

1. **A fixed portfolio.** It buys a set group of securities and holds them with little or no change; it does not actively trade. The holdings are listed in the prospectus. [VERIFY: investor_gov_uits.txt (does not actively trade; relatively fixed portfolio)]
2. **No management.** It has no board of directors, no corporate officers and no investment adviser during the life of the trust. [VERIFY: investor_gov_uits.txt (no board of directors, officers, or adviser); usc_15_80a_4.txt (§80a-4(2))]
3. **A set end date.** It terminates on a date fixed when it is created (for a bond UIT, often tied to the bonds' maturities). Then any remaining securities are sold and the cash is paid out to holders. [VERIFY: investor_gov_uits.txt (terminate and dissolve on a specified date)]

### Practice set: unit investment trusts (Q16-Q18)

**Q16.** Which describes how a unit investment trust handles its portfolio?

A. An adviser trades actively, aiming to beat an index
B. A board of directors approves each purchase and sale
C. It buys a set group of securities and holds them with little change
D. It invests new money continuously in whatever the adviser selects

### Answer key
**Q16: C** — Correct: a UIT buys a relatively fixed portfolio and holds it with little or no change for the life of the trust [VERIFY: investor_gov_uits.txt (does not actively trade; relatively fixed portfolio)]. Why not the others: A describes an actively managed fund, and a UIT has no adviser; B gives the trust a board, which the Act's definition rules out; D describes a mutual fund that keeps selling shares under an adviser's direction.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-uits -->

**Q17.** An investor holds UIT units and wants cash before the trust's termination date. Which statement is accurate?

A. The units cannot be sold until the trust ends
B. The units must be sold on a stock exchange, the way closed-end fund shares are
C. The trust redeems units at about NAV; a sponsor may also make a market
D. The investor must find a private buyer and pay a surrender charge

### Answer key
**Q17: C** — Correct: UIT units are typically redeemable at about their NAV, and many sponsors also keep a secondary market in the units [VERIFY: investor_gov_uits.txt (redeemable units; sponsors maintain a secondary market)]. Why not the others: A ignores redemption, which lets a holder leave early; B applies the closed-end model to redeemable units; D borrows a variable annuity charge and ignores redemption.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-uits -->

**Q18.** What happens when a unit investment trust reaches the termination date set at its creation?

A. It converts into an open-end fund
B. Its board votes on whether to extend it
C. Its units convert into shares of a new trust chosen by the sponsor's adviser
D. Any remaining securities are sold and the proceeds paid to holders

### Answer key
**Q18: D** — Correct: on its set termination date a UIT dissolves, sells whatever securities remain and pays the proceeds to its investors [VERIFY: investor_gov_uits.txt (terminate and dissolve on a specified date)]. Why not the others: A invents a conversion into a different class of investment company; B gives the trust a board, which a UIT does not have; C invents an automatic rollover and an adviser the trust does not have.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-uits -->

## NAV, public offering price and the sales charge (2.1.4) {#ch09-nav-pop}

**Net asset value.** An investment company's NAV is its total assets minus its total liabilities. NAV per share is that figure divided by the number of shares outstanding. Both change daily, because holdings change in value and shares are issued and redeemed. [VERIFY: investor_gov_nav.txt (total assets minus total liabilities; per share NAV)]

**Worked example (NAV).** A fund holds securities and cash worth $412 million and owes $12 million. Investors hold 25 million shares. Then 412 - 12 = 400, and 400 / 25 = 16.00, so NAV per share is $16.00.

<!-- calc: nav assets=412000000 liabilities=12000000 shares=25000000 -> $16.00 -->

**What buyers pay and sellers get.** A mutual fund buyer pays the per-share NAV plus any fee charged at purchase, such as a front-end sales load. A seller receives the per-share NAV minus any fee charged at redemption, such as a deferred sales load or a redemption fee. [VERIFY: investor_gov_nav.txt (price paid: NAV plus fees; price received: NAV minus fees)]

**Sales charge (load).** A sales charge, or load, is a fee paid when buying shares (front-end) or redeeming them (back-end), much like a commission. [VERIFY: investor_gov_sales_charge.txt] A front-end load is taken out of the money you invest, so less of it buys shares. [VERIFY: investor_gov_front_end_load.txt] FINRA Rule 2341 treats a front-end sales charge as part of the **public offering price (POP)**, the price set out in the fund's prospectus. [VERIFY: finra_rule_2341.txt ((b)(6) public offering price; (b)(8)(C) front-end sales charge)] So:

- POP = NAV + the sales charge per share.
- The sales charge percent is figured on the POP, not on the NAV: (POP - NAV) / POP x 100. [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (front-end load: percentage of the sales price)]
- To find the POP from the NAV, divide the NAV by (1 minus the sales charge rate).

**Worked example (POP).** The NAV is $19.00 and the front-end load is 5% of the POP. Then 19.00 / 0.95 = 20.00, so the POP is $20.00, and the load is 20.00 - 19.00 = 1.00 dollar a share.

<!-- calc: pop nav=19.00 sc=5 -> $20.00 -->

**Worked example (sales charge percent).** A fund's POP is $25.00 and its NAV is $23.50. The charge is 25.00 - 23.50 = 1.50, and 1.50 / 25.00 x 100 = 6, so the sales charge is 6% of the POP. Dividing by the NAV instead (1.50 / 23.50 x 100 = 6.38) overstates it.

<!-- calc: sales_charge_pct pop=25.00 nav=23.50 -> 6% -->

**The FINRA ceiling.** For a fund with no asset-based sales charge, the front-end and deferred sales charges together may not exceed **8.5% of the offering price**. Lower ceilings apply when the fund does not offer rights of accumulation on the rule's terms (8.0%) or pays a service fee (7.25%). [VERIFY: finra_rule_2341.txt ((d)(1)(A) 8.5%; (d)(1)(B)(ii) 8.0%; (d)(1)(D) 7.25%)]

**Net transactions.** A purchase "at net" is made at the NAV with no sales charge added. That happens with a no-load fund, which charges no sales load at all, though it may still charge other fees. [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (No-Load Mutual Funds)] It also happens when a fund waives the front-end load on Class A shares for certain investors, such as those buying through an advisory account. [VERIFY: investor_gov_mf_classes_bulletin.txt (Class A: load waived for advisory accounts)] Either way, forward pricing still applies: the trade fills at the next computed NAV. [VERIFY: ecfr_17cfr270_22c_1.txt ((a) next computed after receipt)]

### Practice set: NAV, POP and sales charges (Q19-Q25)

**Q19.** A mutual fund holds securities and cash worth $86 million and has liabilities of $2 million. Investors own 6 million shares. What is the fund's NAV per share?

A. $12.33
B. $13.67
C. $14.00
D. $14.33

### Answer key
**Q19: C** — Correct: NAV is assets minus liabilities, 86 - 2 = 84, and per share it is 84 / 6 = 14.00, or $14.00 [VERIFY: investor_gov_nav.txt (total assets minus total liabilities; per share NAV)]. Why not the others: A divides first, 86 / 6 = 14.33, then subtracts the $2 million as if it were $2 a share; B subtracts the liabilities twice, 82 / 6 = 13.67; D ignores the liabilities, 86 / 6 = 14.33.

<!-- calc: nav assets=86000000 liabilities=2000000 shares=6000000 -> $14.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-nav-pop -->

**Q20.** A fund's NAV is $23.75, and its Class A shares carry a 5% front-end sales charge figured as a percent of the public offering price. What is the POP?

A. $22.56
B. $23.75
C. $24.94
D. $25.00

### Answer key
**Q20: D** — Correct: the charge is a percent of the POP, so POP = NAV / (1 - 0.05), and 23.75 / 0.95 = 25.00, or $25.00 [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (front-end load: percentage of the sales price)]. Why not the others: A subtracts the load from the NAV, 23.75 x 0.95 = 22.56; B is the NAV with no load added; C adds 5% of the NAV, 23.75 x 1.05 = 24.94, which figures the charge on the wrong base.

<!-- calc: pop nav=23.75 sc=5 -> $25.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-nav-pop -->

**Q21.** A customer buys Class A shares of a fund that has a front-end load. Which price does the customer pay per share?

A. The NAV, with the load billed separately later
B. The NAV less the load
C. The POP, which is NAV plus the sales charge
D. The fund's closing price on an exchange

### Answer key
**Q21: C** — Correct: a front-end sales charge is included in the public offering price, so the buyer pays NAV plus the charge [VERIFY: finra_rule_2341.txt ((b)(6) public offering price; (b)(8)(C) front-end sales charge)]. Why not the others: A treats a front-end load as a later bill, when it comes out of the purchase money; B subtracts the load, which is how a deferred charge or redemption fee affects a seller; D prices fund shares like listed stock.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-nav-pop -->

**Q22.** A fund's shares have a public offering price of $80.00 and a NAV of $76.00. What is the sales charge as a percent of the POP?

A. 4%
B. 5%
C. 5.26%
D. 8.5%

### Answer key
**Q22: B** — Correct: the charge is 80.00 - 76.00 = 4.00, and 4.00 / 80.00 x 100 = 5, so the sales charge is 5% of the POP [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (front-end load: percentage of the sales price)]. Why not the others: A reads the $4.00 dollar charge as a percent; C divides by the NAV, 4.00 / 76.00 x 100 = 5.26, instead of the POP; D is FINRA's ceiling on sales charges, not this fund's charge.

<!-- calc: sales_charge_pct pop=80.00 nav=76.00 -> 5% -->

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-nav-pop -->

**Q23.** Under FINRA Rule 2341, a fund with no asset-based sales charge may impose front-end and deferred sales charges that together reach no more than what percent of the offering price?

A. 6.25%
B. 7.25%
C. 8%
D. 8.5%

### Answer key
**Q23: D** — Correct: aggregate front-end and deferred sales charges for such a fund may not exceed 8.5% of the offering price [VERIFY: finra_rule_2341.txt ((d)(1)(A) 8.5%; (d)(1)(B)(ii) 8.0%; (d)(1)(D) 7.25%)]. Why not the others: A is a reduced charge in the rule's quantity-discount schedule for larger purchases, not the overall ceiling; B is the lower ceiling for a fund that also pays a service fee; C is the ceiling when rights of accumulation are not offered on the rule's terms.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-nav-pop -->

**Q24.** A fund's public offering price is $30.00, and its front-end sales charge is 4% of the POP. What is the fund's NAV?

A. $28.80
B. $28.85
C. $30.00
D. $31.20

### Answer key
**Q24: A** — Correct: the charge is 4% of the POP, so NAV = 30.00 x 0.96 = 28.80, or $28.80, and 28.80 / 0.96 = 30.00 brings back the POP [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (front-end load: percentage of the sales price)]. Why not the others: B treats the charge as a percent of NAV, 30.00 / 1.04 = 28.85; C is the POP itself, ignoring the load; D adds the load to the POP, 30.00 x 1.04 = 31.20.

<!-- calc: pop nav=28.80 sc=4 -> $30.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-nav-pop -->

**Q25.** An investor buys Class A shares in an investment advisory account, and the fund waives its front-end load for such accounts. Which price applies?

A. The next computed NAV, with no front-end load
B. The POP, with the load refunded at year end
C. The prior day's NAV plus the load
D. The last price at which the shares traded on an exchange

### Answer key
**Q25: A** — Correct: with the load waived, the purchase is made at net, at the NAV next computed after the order arrives [VERIFY: investor_gov_mf_classes_bulletin.txt (Class A: load waived for advisory accounts); ecfr_17cfr270_22c_1.txt ((a) next computed after receipt)]. Why not the others: B charges a load the fund has waived and invents a refund; C both adds the waived load and uses backward pricing; D prices mutual fund shares as if they were listed stock.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-nav-pop -->

## Share classes, fees and disclosures (2.1.4) {#ch09-share-classes}

Many funds sell several **classes** of shares. Every class owns the same portfolio and follows the same objective, but each has its own fees, so each earns a different return. [VERIFY: investor_gov_mutual_fund_classes.txt] The exam's three classic classes:

| Class | Sales charge | Ongoing 12b-1 fee | Typical fit |
|---|---|---|---|
| **A** | Front-end load, which breakpoints can reduce; sometimes waived | Lower than the other load classes | Larger amounts, longer holds |
| **B** | No front-end load; a contingent deferred sales charge (CDSC) on redemption | Higher | Now rarely offered |
| **C** | Usually a CDSC for a short period, often about a year | Higher | Shorter holds |

[VERIFY: investor_gov_mf_classes_bulletin.txt (Class A, Class C, Class B)] Because Class C's higher yearly fee keeps running, a long-term holder can end up paying more in C than in A. [VERIFY: investor_gov_mf_classes_bulletin.txt (Class C: paying more if held a long time)]

**Back-end loads.** A deferred (back-end) sales charge is paid when you redeem, not when you buy, so all of your money goes to work at the start. [VERIFY: investor_gov_deferred_sales_charge.txt; investor_gov_mf_etf_fees_bulletin.txt (back-end, or deferred, sales load)] Funds usually figure it on the lesser of what you put in or what the shares are worth at redemption. The most common kind is the **CDSC**, which shrinks the longer you hold and can reach zero; the prospectus gives the schedule. A fund with a CDSC typically also charges a 12b-1 fee. [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (Contingent deferred sales load)] When a customer buys shares with a deferred charge, the confirmation must carry a legend on its front warning that a sales charge may apply on sale and pointing to the prospectus. [VERIFY: finra_rule_2341.txt ((n) Disclosure of Deferred Sales Charges)]

**12b-1 fees.** Named for the SEC rule that permits them, 12b-1 fees come out of fund assets under a plan the fund has adopted. They pay for distribution (compensating the brokers who sell shares, advertising, printing and mailing prospectuses and sales literature) and sometimes for shareholder services. [VERIFY: investor_gov_12b1_fees.txt] FINRA Rule 2341 caps the asset-based sales charge at 0.75% of average annual net assets a year and service fees at 0.25%. [VERIFY: finra_rule_2341.txt ((d)(2)(E)(i) .75 of 1%; (d)(5) .25 of 1%)]

**"No-load" is a defined term.** A representative may not call a fund "no-load" or say it has "no sales charge" if it has a front-end or deferred sales charge, or if its yearly charges against net assets for sales expenses and service fees exceed 0.25% of average net assets. [VERIFY: finra_rule_2341.txt ((d)(4) no load)] A true no-load fund can still charge purchase, redemption, exchange and account fees, none of which is a sales load. [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (No-Load Mutual Funds)]

**Who gets the money.** Sales loads and 12b-1 fees generally compensate the selling professional. [VERIFY: investor_gov_mf_classes_bulletin.txt (sales loads and 12b-1 fees compensate the financial professional)] A **redemption fee** and a **purchase fee** are paid to the fund itself, not to a broker. [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (redemption fee paid directly to the fund; purchase fee paid to the fund)]

**The prospectus and the expense ratio.** Every fund's prospectus carries a standardized fee table with two parts: shareholder fees (loads and transaction fees) and annual fund operating expenses (management fees, 12b-1 fees and other expenses). [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (The Prospectus Fee Table)] Total annual operating expenses, stated as a percent of average net assets, is the **expense ratio**. [VERIFY: investor_gov_expense_ratio.txt] Funds also send shareholder reports twice a year. [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (shareholder reports twice a year)] Before recommending a class, a representative should be able to explain why that class fits the customer's amount and time horizon.

### Practice set: share classes and costs (Q26-Q32)

**Q26.** A customer plans to invest a large sum in one fund and hold it for many years. Comparing that fund's Class A and Class C shares, which statement generally holds?

A. Class C is cheaper because it has no front-end load
B. The two classes own different portfolios, so their returns differ by design
C. Class A shares carry the higher ongoing 12b-1 fee
D. Class C's higher yearly 12b-1 fee can make it costlier over a long hold

### Answer key
**Q26: D** — Correct: Class C generally carries a higher 12b-1 fee than other load classes, so a long holding period can cost more than Class A's one-time load, which a large purchase may also reduce [VERIFY: investor_gov_mf_classes_bulletin.txt (Class C: paying more if held a long time)]. Why not the others: A looks only at the purchase and ignores the yearly fee; B is wrong because every class owns the same portfolio; C reverses the classes, since Class A's 12b-1 fee is generally the lower one.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-share-classes -->

**Q27.** A customer's fund shares carry a contingent deferred sales charge. When does the customer pay it?

A. At purchase, before any shares are bought
B. Every year, as part of the expense ratio
C. Whenever the fund's NAV falls below the purchase price
D. On a redemption within the period the prospectus sets

### Answer key
**Q27: D** — Correct: a CDSC is paid on redemption, and it shrinks the longer the shares are held, possibly to zero, on the schedule in the prospectus [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (Contingent deferred sales load)]. Why not the others: A describes a front-end load; B describes the ongoing operating expenses, such as the 12b-1 fee; C ties the charge to performance, when it depends on how long the shares are held.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-share-classes -->

**Q28.** What do a mutual fund's 12b-1 fees pay for?

A. The adviser's management of the portfolio, under its advisory contract
B. Marketing and selling the fund's shares, paid from fund assets
C. Brokerage commissions on the fund's own portfolio trades
D. A sales charge collected when the customer buys shares

### Answer key
**Q28: B** — Correct: a 12b-1 plan lets the fund use its own assets for distribution, such as paying brokers and printing sales material, and at times for shareholder services [VERIFY: investor_gov_12b1_fees.txt]. Why not the others: A is the management fee, a separate line in the fee table; C is a trading cost the fund pays outside the 12b-1 plan; D is a front-end load, which is charged on the purchase rather than out of fund assets.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-share-classes -->

**Q29.** A fund charges no front-end or deferred load, but its yearly 12b-1 and service fees total 0.5% of average net assets. Under FINRA Rule 2341, may a representative describe it as "no-load"?

A. Yes, because it charges no front-end or back-end load
B. Yes, as long as the 12b-1 plan is described in the prospectus
C. No, because a fund with a 12b-1 plan must be sold as Class C
D. No, because those charges are above the rule's 0.25% limit

### Answer key
**Q29: D** — Correct: the rule bars the "no-load" label for a fund whose yearly charges against net assets for sales expenses and service fees exceed 0.25% of average net assets [VERIFY: finra_rule_2341.txt ((d)(4) no load)]. Why not the others: A looks only at front-end and deferred charges and ignores the asset-based test; B treats disclosure as a cure, when the label itself is barred; C invents a link between 12b-1 plans and one share class.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-share-classes -->

**Q30.** A fund's prospectus fee table lists management fees, 12b-1 fees and other expenses. What is their total, stated as a percent of average net assets, called?

A. The sales load
B. The breakpoint
C. The redemption fee
D. The expense ratio

### Answer key
**Q30: D** — Correct: total annual fund operating expenses, expressed as a percent of average net assets, is the expense ratio [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (The Prospectus Fee Table); investor_gov_expense_ratio.txt]. Why not the others: A is a shareholder fee charged on a purchase or redemption, not an operating expense; B is a purchase size that earns a lower load; C is a shareholder fee paid when selling shares back.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-share-classes -->

**Q31.** Which charge is paid to the mutual fund itself rather than to compensate a selling broker?

A. A front-end sales load
B. A contingent deferred sales charge
C. A redemption fee
D. A 12b-1 distribution fee

### Answer key
**Q31: C** — Correct: a redemption fee covers the fund's costs of a redemption and is paid directly to the fund, not to a broker [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (redemption fee paid directly to the fund; purchase fee paid to the fund)]. Why not the others: A compensates the selling broker, much like a commission; B is a back-end load, which funds generally use to pay brokers; D comes out of fund assets to pay for distribution, including paying brokers.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-share-classes -->

**Q32.** A customer buys shares of a fund that imposes a deferred sales charge on redemption. Under FINRA Rule 2341, what must the trade confirmation include?

A. A legend warning of a possible charge on sale
B. A copy of the fund's full statutory prospectus
C. The representative's commission on the trade in dollars
D. A customer-signed acknowledgment of the fund's 12b-1 plan

### Answer key
**Q32: A** — Correct: the confirmation must carry, on its front, a legend saying a sales charge may apply on selling and referring the customer to the prospectus [VERIFY: finra_rule_2341.txt ((n) Disclosure of Deferred Sales Charges)]. Why not the others: B confuses prospectus delivery with the confirmation's required legend; C names a disclosure this rule does not add; D invents a signature requirement.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-share-classes -->

## Breakpoints, rights of accumulation and letters of intent (2.1.4) {#ch09-breakpoints}

**Breakpoints.** Many front-end load funds cut the load for larger purchases. The purchase amounts that earn a lower rate are **breakpoints**. A fund does not have to offer them, but if it does, it must disclose them, and brokers must apply them. [VERIFY: investor_gov_breakpoint_discounts.txt] The prospectus may call them **sales charge discounts**. [VERIFY: investor_gov_breakpoint_discounts.txt; investor_gov_mf_etf_fees_bulletin.txt (sales charge discounts)]

**Breakpoint selling** is recommending an amount just below a breakpoint so the customer pays the higher load and the firm earns more. A firm may not do it. [VERIFY: investor_gov_breakpoint_discounts.txt]

**Rights of accumulation (ROA).** A new purchase can be combined with shares already owned to reach a breakpoint. FINRA Rule 2341 defines ROA as a reducing scale of charges based on what the customer already holds plus what is being bought, and the holdings may be measured at current value, at total purchase cost, or at the higher of the two. [VERIFY: finra_rule_2341.txt ((b)(7) rights of accumulation)] Funds often count holdings in other funds of the same family, and some count a whole household's accounts; each fund sets its own formula. [VERIFY: investor_gov_breakpoint_discounts.txt; investor_gov_mf_classes_bulletin.txt (rights of accumulation: same fund family)]

**Letter of intent (LOI).** An investor who cannot reach a breakpoint with one purchase can sign a letter of intent pledging to buy enough over a period the fund sets. The lower load applies to purchases under the letter. If the investor falls short, the fund may charge the higher load after the fact and may redeem shares from the account to collect it. [VERIFY: investor_gov_breakpoint_discounts.txt] The window is set in each fund's prospectus; one fund's prospectus on file with the SEC, for example, gives the investor 13 months to complete the purchases. [VERIFY: sec_edgar_mf_prospectus_loi_497.txt (Letter of Intent: within a period of 13 months)] Because eligibility rules differ by fund, the prospectus and the fund are where the details live. [VERIFY: investor_gov_breakpoint_discounts.txt]

**Worked example (breakpoint savings).** A fund charges 5.5% on purchases under $25,000 and 4.75% from $25,000 to $49,999. A customer invests $30,000. The rate difference is 5.5 - 4.75 = 0.75 points, and 30,000 x 0.0075 = 225.00, so reaching the breakpoint saves the customer $225.00 in sales charges.

<!-- calc: breakpoint_savings amount=30000 sc_hi=5.5 sc_lo=4.75 -> $225.00 -->

### Practice set: breakpoints (Q33-Q38)

**Q33.** A customer asks to invest an amount slightly below a fund's next breakpoint. The representative knows this but says nothing and processes the order, earning a higher commission. What has the representative done?

A. Nothing improper, since funds are not required to offer breakpoints
B. Properly avoided the need for a letter of intent
C. Saved the customer money by keeping the order smaller
D. Engaged in breakpoint selling, which is not allowed

### Answer key
**Q33: D** — Correct: a firm may not sell fund shares in an amount just below a breakpoint to earn a higher commission, and once a fund offers breakpoints, brokers must apply them [VERIFY: investor_gov_breakpoint_discounts.txt]. Why not the others: A mixes up a fund's choice to offer breakpoints with a broker's duty once they exist; B treats a letter of intent as something to avoid, when it is a tool to reach the discount; C ignores that a slightly larger order would lower the load on the whole purchase.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-breakpoints -->

**Q34.** A customer's new fund purchase falls short of the next breakpoint on its own, but crosses it when added to shares of the same fund the customer already owns. The fund offers rights of accumulation. Which statement is accurate?

A. The lower load applies only if the customer signs a letter of intent
B. Rights of accumulation let the existing shares count toward the breakpoint
C. Existing holdings never count; only the new purchase amount is measured
D. The customer must redeem the old shares and buy them back

### Answer key
**Q34: B** — Correct: rights of accumulation set the charge on the new purchase by counting shares already owned plus the shares being bought [VERIFY: finra_rule_2341.txt ((b)(7) rights of accumulation)]. Why not the others: A confuses ROA with a letter of intent, which pledges future purchases; C describes a fund with no ROA, the opposite of this fund; D invents a redemption step that would create new charges.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-breakpoints -->

**Q35.** A fund charges a 5% front-end load on purchases under $25,000 and 4.25% on purchases from $25,000 to $49,999. A customer invests $40,000. How much does the breakpoint save the customer compared with paying the 5% rate?

A. $112.50
B. $187.50
C. $300.00
D. $400.00

### Answer key
**Q35: C** — Correct: the rate falls by 5 - 4.25 = 0.75 points on the whole purchase, and 40,000 x 0.0075 = 300.00, so the saving is $300.00 [VERIFY: investor_gov_breakpoint_discounts.txt]. Why not the others: A applies the discount only to the 15,000 above the breakpoint, 15,000 x 0.0075 = 112.50; B applies it only to the 25,000 breakpoint amount, 25,000 x 0.0075 = 187.50; D rounds the rate gap up to a full point, 40,000 x 0.01 = 400.00.

<!-- calc: breakpoint_savings amount=40000 sc_hi=5 sc_lo=4.25 -> $300.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-breakpoints -->

**Q36.** A customer signs a letter of intent to reach a fund's breakpoint through purchases over the coming months but stops short. What may the fund do?

A. Collect the higher load after the fact, redeeming shares if needed
B. Nothing, since the letter binds the fund but not the customer
C. Cancel each purchase made under the letter and refund the original cost
D. Report the customer to FINRA for breach of contract

### Answer key
**Q36: A** — Correct: falling short of a letter of intent can bring retroactive charges that undo the discount, and the fund may redeem shares from the account to recover them [VERIFY: investor_gov_breakpoint_discounts.txt]. Why not the others: B overlooks the retroactive charge the customer accepts by signing; C invents a cancellation remedy; D treats an unmet pledge as a regulatory matter, when it is settled by the fund's charge.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-breakpoints -->

**Q37.** Which statement about breakpoint eligibility is accurate?

A. Each fund sets its own rules, which may count a household's holdings
B. FINRA publishes a single breakpoint schedule that every fund is required to use
C. Funds must offer breakpoints on all of their share classes
D. Breakpoints apply only to back-end loads

### Answer key
**Q37: A** — Correct: each fund company sets its own formula for breakpoint eligibility, and some look at total investments across a household's accounts [VERIFY: investor_gov_breakpoint_discounts.txt]. Why not the others: B is wrong because funds set their own breakpoints and are not even required to offer them; C overstates the duty, since offering breakpoints is the fund's choice; D reverses the idea, because breakpoints reduce front-end loads.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-breakpoints -->

**Q38.** Where would a customer look to find a fund's breakpoint amounts?

A. Only on the customer's trade confirmation
B. In the firm's BrokerCheck report
C. In the prospectus, often under sales charge discounts
D. On the year-end tax reporting form the fund mails each customer

### Answer key
**Q38: C** — Correct: breakpoint information appears in the prospectus, including its fee table, where breakpoints may be called sales charge discounts [VERIFY: investor_gov_breakpoint_discounts.txt; investor_gov_mf_etf_fees_bulletin.txt (sales charge discounts)]. Why not the others: A confuses a record of one trade with the fund's disclosure document; B is a record of a firm's or representative's background, not fund pricing; D is a tax document, not where a fund discloses its loads.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-breakpoints -->

## Variable annuities (2.1.4) {#ch09-variable-annuities}

A variable annuity is a contract with an insurance company that works as an investment account. The contract's value rises and falls with the investment options the owner picks, usually mutual fund portfolios offered inside the contract (often called subaccounts). It also carries insurance features: the option to turn the account into a stream of payments, and a death benefit. [VERIFY: investor_gov_variable_annuities.txt (What is a variable annuity?)] The owner can lose money, including the original investment. [VERIFY: investor_gov_variable_annuities.txt (Can I lose money)] Variable annuities are regulated by the SEC and by state insurance regulators. [VERIFY: investor_gov_variable_annuities.txt (regulated by state insurance commissions, as well as by the SEC)]

**The separate account.** The owner's money in the variable options sits in a **separate account** of the insurer. Its gains and losses reflect only its own investments, not the rest of the insurer's business, and its assets may not be used to pay the insurer's other debts. [VERIFY: sec_form_n4.txt (Item 6(b) Registered Separate Account)] That is why the investment risk falls on the owner. Promises the insurer makes, such as death benefits and annuity payments, rest on the insurer's financial strength. [VERIFY: investor_gov_variable_annuities.txt (Insurance company risk)] Like a mutual fund, a registered separate account prices purchase payments at the value next computed. [VERIFY: ecfr_17cfr270_22c_1.txt (registered separate account: next computed)]

**Two phases, two kinds of units.**

1. **Accumulation phase.** The owner makes one payment or a series of payments, and the money may grow tax-deferred. [VERIFY: investor_gov_variable_annuities.txt (Accumulation phase)] Each payment buys **accumulation units** at the unit value next determined after the payment arrives. [VERIFY: sec_form_n4.txt (Item 11(b)(1)-(3) accumulation unit value next determined)]
2. **Payout (annuitization) phase.** The owner turns the account into periodic payments, for a set period or for life. [VERIFY: investor_gov_variable_annuities.txt (Payout phase)] For variable payments, the account converts into a number of **annuity units** that, in one issuer's contract, stays fixed unless the owner moves money between options. Each payment is that number of units times the current annuity unit value. [VERIFY: sec_edgar_va_sai_497.txt (number of annuity units remains fixed)]

**Assumed investment return (AIR).** The AIR is the benchmark a variable payout is measured against, and the prospectus must explain its effect. [VERIFY: sec_form_n4.txt (Item 9(d) effect of assumed investment return)] If the separate account's actual net return equals the AIR, the payment stays the same; above it, the payment rises; below it, the payment falls. [VERIFY: sec_edgar_va_sai_497.txt (actual net investment return vs assumed investment return)] A higher AIR starts payments higher but makes them rise more slowly or fall faster; a lower AIR does the reverse. [VERIFY: sec_edgar_va_sai_497.txt (higher assumed return: higher start, slower increase)]

**Costs.** The usual charges are a mortality and expense (M&E) risk charge, administration fees, the underlying funds' own expenses, and charges for optional riders. [VERIFY: investor_gov_variable_annuities.txt (What will I pay)] A **surrender charge** applies if the owner withdraws money within a set period after a purchase payment, and it usually shrinks year by year until it ends. [VERIFY: investor_gov_variable_annuities.txt (Surrender charge); investor_gov_surrender_charge.txt] Swapping one annuity for another can trigger a surrender charge on the old contract and start a new surrender period on the new one. [VERIFY: investor_gov_variable_annuities.txt (exchange: surrender charge and new surrender period)] A **free look** period, usually 10 to 30 days, lets a new owner cancel without a surrender charge. [VERIFY: investor_gov_variable_annuities.txt (Free look period: usually 10 to 30 days)]

**Death benefit.** A common standard benefit pays the beneficiary the greater of the account value or a minimum the contract promises, such as total purchase payments minus withdrawals. [VERIFY: investor_gov_variable_annuities.txt (Death benefit: the greater of)]

**Taxes.** Earnings are not taxed until money comes out as a withdrawal, an income payment or a death benefit. The gains are then taxed at ordinary income rates, not capital gains rates. Holding a variable annuity inside an IRA or 401(k) adds no further tax advantage. [VERIFY: investor_gov_variable_annuities.txt (What are the tax consequences)] Taking money out early can also cost more: under IRS Publication 575 (2025 edition), the taxable part of most distributions from a nonqualified annuity contract taken before age 59½ carries an additional 10% tax, with exceptions such as distributions made on or after the owner's death or because of disability. [VERIFY: irs_pub_575.txt (2025, Tax on Early Distributions; General exceptions)] Tax deferral is why the product is aimed at long-term goals, not short-term ones. [VERIFY: investor_gov_variable_annuities.txt (designed for long-term goals; not suitable for short-term goals)]

### Practice set: variable annuities (Q39-Q45)

**Q39.** Where does an insurer hold the money a variable annuity owner puts into the contract's investment options?

A. In the insurer's general account, mixed with its other assets
B. In a separate account whose results reflect only its own investments
C. In a bank deposit account insured by the FDIC
D. In a unit investment trust whose units the owner may sell on an exchange

### Answer key
**Q39: B** — Correct: the variable options are held in a separate account whose gains and losses reflect its own investments, and its assets may not pay the insurer's other debts [VERIFY: sec_form_n4.txt (Item 6(b) Registered Separate Account)]. Why not the others: A describes the insurer's own pool of assets, which a separate account is kept apart from; C treats an investment contract as a bank deposit; D confuses the separate account with a listed trust the owner can trade.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-variable-annuities -->

**Q40.** During the accumulation phase, how are a variable annuity owner's purchase payments credited?

A. As annuity units, which stay fixed in number
B. As shares of the insurance company's common stock
C. As accumulation units, at the unit value next determined
D. As fixed dollar balances that earn an interest rate the insurer promises

### Answer key
**Q40: C** — Correct: purchase payments are credited as accumulation units, priced at the accumulation unit value next determined after the payment is received [VERIFY: sec_form_n4.txt (Item 11(b)(1)-(3) accumulation unit value next determined)]. Why not the others: A describes the payout phase; B makes the owner a stockholder of the insurer, which a contract owner is not; D describes a fixed option, not the variable account.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-variable-annuities -->

**Q41.** In the payout phase, a variable annuity's separate account earns a net return above the contract's assumed investment return. What happens to the next variable payment?

A. It increases
B. It decreases
C. It stays the same, because the AIR fixes it
D. It is replaced by a fixed payment

### Answer key
**Q41: A** — Correct: when the actual net return exceeds the AIR, the variable payment rises; it holds steady only when the return equals the AIR [VERIFY: sec_edgar_va_sai_497.txt (actual net investment return vs assumed investment return)]. Why not the others: B is what happens when the return falls short of the AIR; C treats the AIR as a promised payment level, when it is only the benchmark; D invents a switch from variable to fixed payments.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-variable-annuities -->

**Q42.** A variable annuity owner annuitizes, and the account is converted into annuity units. With no transfers between options, which is accurate during the payout period?

A. The unit count changes each month, while the unit value is fixed
B. Both the unit count and the unit value are fixed for life
C. The unit count is fixed, while the unit value varies
D. The unit value is set by the AIR alone and never changes

### Answer key
**Q42: C** — Correct: the number of annuity units stays fixed, and each payment equals that number times the current annuity unit value, which moves with the account's results [VERIFY: sec_edgar_va_sai_497.txt (number of annuity units remains fixed)]. Why not the others: A reverses which part is fixed; B describes a fixed annuity's level payment, not a variable one; D ignores that investment results move the unit value.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-variable-annuities -->

**Q43.** A customer bought a variable annuity two years ago and now wants to withdraw a large part of its value. Which contract charge is the customer most likely to face?

A. A front-end sales load deducted from the original premium again
B. A redemption fee paid to the underlying fund's adviser
C. A surrender charge
D. A retroactive charge under a letter of intent

### Answer key
**Q43: C** — Correct: a surrender charge applies to withdrawals within the surrender period after a purchase payment, and it is typically highest in the early years [VERIFY: investor_gov_variable_annuities.txt (Surrender charge); investor_gov_surrender_charge.txt]. Why not the others: A charges a purchase load a second time, which no contract does on a withdrawal; B names a mutual fund fee and the wrong payee, since redemption fees go to the fund; D belongs to breakpoint pledges on mutual funds.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-variable-annuities -->

**Q44.** A variable annuity owner dies during the accumulation phase. The owner paid in $90,000 and took no withdrawals, and the account is now worth $70,000. The contract's death benefit is the greater of the account value or purchase payments minus withdrawals. What does the beneficiary receive?

A. $70,000
B. $90,000
C. $110,000
D. $160,000

### Answer key
**Q44: B** — Correct: purchase payments minus withdrawals is 90,000 - 0 = 90,000, which is greater than the 70,000 account value, so the beneficiary receives $90,000 [VERIFY: investor_gov_variable_annuities.txt (Death benefit: the greater of)]. Why not the others: A pays the account value, the lesser of the two amounts; C adds the 20,000 shortfall on top of the promised minimum, 90,000 + 20,000 = 110,000; D adds the two amounts together, 90,000 + 70,000 = 160,000, when the benefit is the greater of them.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-variable-annuities -->

**Q45.** How are the earnings inside a variable annuity taxed?

A. Each year as they are earned, at capital gains rates
B. When withdrawn or paid out, as ordinary income
C. Not at all, because annuity gains are tax-free
D. At purchase, as part of the premium

### Answer key
**Q45: B** — Correct: earnings are tax-deferred until a withdrawal, income payment or death benefit, and the gains are then taxed at ordinary income rates [VERIFY: investor_gov_variable_annuities.txt (What are the tax consequences)]. Why not the others: A ignores the tax deferral and uses the wrong rate; C confuses deferral with exemption; D taxes money before it has earned anything.

<!-- TAG: s2 | OUTLINE: 2.1.4 | TEACH: ch09-variable-annuities -->
