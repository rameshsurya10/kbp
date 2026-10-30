<!-- drafting-notes
Chapter 12, SIE Task 13 (drafted 2026-10-22). Outline 3.1.1-3.1.4, section s3, 50 items.
Every VERIFY names a file in tools/refcache/ (new files this round are listed in
tools/refcache/_pending/12-trading-settlement.json). Written fresh: no outline wording
beyond short headings, no rule text copied, no fictional issuer names (generic roles
only). Figure F8 (dividend dates under T+1) is placed here. Stale-rule rule: the
string for the former two-day cycle appears in exactly one history sentence
(settlement section). The ITEM-FORMAT worked example (its issuer and numbers) is not
used anywhere in this chapter.
-->

# Chapter 12: Trading, Settlement and Corporate Actions

This chapter opens Section 3 of the exam, outline topic 3.1: what happens from the moment a customer places an order until the trade is settled, and what a company can later do to the shares the customer holds. You will learn the order types and where each one sits relative to the market, the difference between a firm acting as broker and as dealer, long and short positions, how returns and cost basis are measured, the dividend calendar under T+1 settlement, and the corporate actions the exam asks about: splits, reverse splits, tender offers, mergers and proxies. Three short calculations live here (total return, cost basis, and splits); each is worked once in the text before you practice it.

## Order types and time in force (3.1.1) {#ch12-orders}

An order tells the firm what to trade, in which direction (buy or sell), how many shares, and under what price condition. The exam leans on four price conditions.

- **Market order.** Buy or sell right away at whatever price is available now. Execution is all but assured as long as buyers and sellers exist, but the price is not: a market buy usually fills at or near the ask and a market sell at or near the bid, and the last trade you saw on a screen is not necessarily the price you get. [VERIFY: investor_gov_types_of_orders.txt (A market order); investor_gov_glossary_market_order.txt] If a customer does not say otherwise, the broker treats the order as a market order. [VERIFY: investor_gov_glossary_market_order.txt]
- **Limit order.** Buy or sell only at a stated price or better. A buy limit can fill only at the limit or lower; a sell limit only at the limit or higher. [VERIFY: investor_gov_types_of_orders.txt (A limit order); investor_gov_glossary_limit_orders.txt] The customer controls the price but gives up certainty: if the market never reaches the limit, nothing happens.
- **Stop order (stop-loss).** Dormant until the stock reaches the **stop price**; at that point it becomes a market order. [VERIFY: investor_gov_types_of_orders.txt (A stop order); investor_gov_glossary_stop_order.txt] Because it then executes at market, the fill can differ from the stop price, especially in a fast market, and a brief price swing can set it off. [VERIFY: investor_gov_glossary_stop_order.txt]
- **Stop-limit order.** Also waits for a stop price, but when the stop is reached it becomes a **limit** order instead of a market order. The customer keeps control of the price, at the cost that the order may never fill if the stock moves through the limit. [VERIFY: finra_investor_order_types.txt (Stop limit order; Limit Order)]

**Where each order sits.** Stops and limits are placed on opposite sides of the market for the same direction:

| Order | Usually entered | Typical purpose |
|---|---|---|
| Buy limit | At or below the current price | Buy only if the price comes down to you |
| Sell limit | At or above the current price | Sell only if the price comes up to you |
| Buy stop | Above the current price | Limit a loss or protect a gain on a short position |
| Sell stop | Below the current price | Limit a loss or protect a gain on stock you own |

The two stop rows come straight from the SEC's description of how investors use stops. [VERIFY: investor_gov_types_of_orders.txt (buy stop above; sell stop below)] A quick way to keep them apart: a stop is triggered by a move *against* you, so a sell stop sits under the market and a buy stop sits over it.

**How long an order lasts.** Unless the customer names a time frame, an order is a **day order**: it is good only for that trading day, and if it does not execute during regular hours it expires rather than rolling into after-hours trading or the next day. [VERIFY: investor_gov_glossary_day_order.txt] A **good-til-canceled (GTC)** order stays open across trading days until it is filled or the customer cancels it. [VERIFY: finra_investor_order_types.txt (Time Mandates)]

The outline also sorts orders by who started them. An order is **solicited** when it follows the representative's recommendation and **unsolicited** when the customer asks for it unprompted. An order is **discretionary** when the customer has given the representative authority to choose the security, amount or timing; Chapter 13 covers discretionary accounts.

### Practice set: orders (Q1-Q9)

**Q1.** A customer wants to buy 200 shares as soon as possible and will accept whatever price the market offers. Which order fits?

A. A market order to buy
B. A buy limit order below the current price
C. A buy stop order above the current price
D. A good-til-canceled sell limit order

### Answer key
**Q1: A** — Correct: a market order executes promptly at the price available, which fits a customer who puts speed ahead of price [VERIFY: investor_gov_types_of_orders.txt (A market order)]. Why not the others: B waits for the price to fall to the limit and may never fill; C does nothing until the price rises to the stop; D is an order to sell, not to buy.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-orders -->

**Q2.** A customer enters a sell limit order at $40. At which of these prices could the order be filled?

A. $39.50
B. $39.75
C. $39.90
D. $40.20

### Answer key
**Q2: D** — Correct: a sell limit can be filled only at the limit price or higher, and $40.20 is above $40 [VERIFY: investor_gov_types_of_orders.txt (A limit order)]. Why not the others: A is below the limit, which a sell limit refuses; B is also below the $40 floor the customer set; C misses the limit by 10 cents, so the order stays unfilled.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-orders -->

**Q3.** A customer bought shares at $50, and they now trade at $65. She wants to keep most of the gain if the price drops back toward $60, without watching the screen. Which order fits?

A. A buy stop at $60
B. A sell stop at $60
C. A buy limit at $60
D. A sell limit at $70

### Answer key
**Q3: B** — Correct: a sell stop is placed below the market to limit a loss or protect a gain on stock the customer owns, and it becomes a market order if the price falls to $60 [VERIFY: investor_gov_types_of_orders.txt (sell stop order)]. Why not the others: A is the tool for protecting a short position, not shares she owns; C would buy more shares at $60 instead of selling; D sells only if the price rises to $70, so it gives no protection on the way down.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-orders -->

**Q4.** What happens to a stop order once the stock reaches the stop price?

A. It becomes a market order
B. It becomes a limit order at the stop price
C. It is canceled and must be reentered
D. It must be filled exactly at the stop price

### Answer key
**Q4: A** — Correct: reaching the stop price turns a stop order into a market order [VERIFY: investor_gov_glossary_stop_order.txt]. Why not the others: B describes a stop-limit order; C invents a cancellation, when the stop price is what activates the order; D ignores that a market order can fill away from the stop price in a fast market.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-orders -->

**Q5.** An investor sold a stock short at $35. Which order would limit the loss if the stock starts to climb?

A. A sell stop below the current price
B. A buy limit below the current price
C. A sell limit above the current price
D. A buy stop above the current price

### Answer key
**Q5: D** — Correct: a buy stop sits above the market and is used to limit a loss or protect a profit on a short position, because buying the shares back closes the short [VERIFY: investor_gov_types_of_orders.txt (buy stop order)]. Why not the others: A would sell more shares and add to the short exposure; B buys only after the price falls, which is not the danger; C is another sell order and does nothing to close the position.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-orders -->

**Q6.** A customer enters a sell stop-limit order with a stop of $45 and a limit of $44.50. Bad news hits, and the stock drops straight from $46 to $43 and stays there. What is the likely result?

A. The order is filled at $43 as a market order
B. The order is filled at $45, the stop price
C. The order turns into a good-til-canceled buy order
D. The order becomes a limit order at $44.50 and may go unfilled

### Answer key
**Q6: D** — Correct: when the stop is reached a stop-limit becomes a limit order, and a sell limit at $44.50 cannot fill while the stock sits at $43 [VERIFY: finra_investor_order_types.txt (Stop limit order); investor_gov_types_of_orders.txt (A limit order)]. Why not the others: A is what a plain stop order would do; B treats the stop price as a promised fill price; C invents a change of direction and duration that no order type makes.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-orders -->

**Q7.** A customer enters a limit order without naming how long it should last, and it does not execute during regular trading hours. What happens to it?

A. It becomes a good-til-canceled order
B. It is filled at the closing price
C. It expires at the end of the trading day
D. It carries over into the after-hours trading session

### Answer key
**Q7: C** — Correct: an order with no stated time frame is a day order, which expires if it does not execute during that day's regular hours [VERIFY: investor_gov_glossary_day_order.txt]. Why not the others: A needs the customer to ask for good-til-canceled; B turns a limit order into a market order the customer never placed; D is ruled out, since an unfilled day order does not roll into after-hours trading.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-orders -->

**Q8.** Which statement correctly compares a market order with a limit order?

A. A market order sets the highest price the customer will pay
B. A limit order controls the price but may not be executed
C. A limit order is executed at once at the last-traded price
D. A market order fills at the last-traded price the customer saw

### Answer key
**Q8: B** — Correct: a limit order executes only at the limit or better, so the customer controls price but accepts that the order may never fill [VERIFY: investor_gov_types_of_orders.txt (A limit order)]. Why not the others: A describes a buy limit, not a market order; C gives a limit order the speed of a market order; D is the trap the SEC warns about, because the last trade is not necessarily the fill price.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-orders -->

**Q9.** A customer enters a buy limit order marked good-til-canceled. How long does the order stay open?

A. Until the close of that trading day
B. Until the next market open, when it becomes a market order
C. Until it is filled or the customer cancels it
D. Until the stock trades at the limit once, filled or not

### Answer key
**Q9: C** — Correct: a good-til-canceled order stays open from day to day until it executes or the customer cancels it [VERIFY: finra_investor_order_types.txt (Time Mandates)]. Why not the others: A describes a day order; B invents a conversion into a market order; D treats one touch of the limit price as ending the order, when an unfilled GTC order remains open.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-orders -->

## Bid, ask and trade capacity (3.1.1) {#ch12-capacity}

A quote has two sides. The **bid** is the highest price a buyer is willing to pay right now; the **ask** (also called the **offer**) is the lowest price a seller will accept. The bid is almost always below the ask, and the gap between them is the **spread**. [VERIFY: investor_gov_glossary_bid_ask.txt] That is why a market buy order fills near the ask and a market sell order near the bid. [VERIFY: investor_gov_types_of_orders.txt (A market order)]

**Worked example.** A stock is quoted 18.40 bid, 18.55 ask. A customer who buys at market should expect to pay about $18.55, a customer who sells at market should expect about $18.40, and the spread is 18.55 - 18.40 = 0.15, or 15 cents.

Firms that **make a market** in a stock stand ready to buy and sell it on a regular, continuous basis at the prices they publicly quote, even when no other buyer or seller is present. [VERIFY: sec_regsho_key_points.txt (market makers stand ready to buy and sell)]

**Capacity: broker or dealer.** Every customer trade is done in one of two capacities, and the exam expects you to match each to how the firm is paid.

| | Agency (broker) | Principal (dealer) |
|---|---|---|
| What the firm does | Arranges the trade between the customer and someone else | Buys from or sells to the customer for its own account |
| How the firm is paid | A commission | A markup (customer buys) or markdown (customer sells) built into the price |

The trade confirmation must tell the customer whether the firm acted as agent or as principal, and, for a principal trade, whether the firm is a market maker in the security. [VERIFY: ecfr_17cfr240_10b_10.txt (a)(2)] When the firm acted as agent, the confirmation discloses the remuneration it received from the customer. When a firm that is not a market maker buys a stock to fill a customer's buy order at the same time (a "riskless principal" trade), the confirmation shows the difference between the firm's price and the customer's price, which is the markup. [VERIFY: ecfr_17cfr240_10b_10.txt (a)(2)(i) agent remuneration; (a)(2)(ii) principal difference]

### Practice set: quotes and capacity (Q10-Q16)

**Q10.** A stock is quoted 20.10 bid, 20.25 ask. A customer places a market order to buy. At about what price should the customer expect to buy?

A. $20.10
B. $20.15
C. $20.18
D. $20.25

### Answer key
**Q10: D** — Correct: a market buy order generally executes at or near the ask, which is $20.25 [VERIFY: investor_gov_types_of_orders.txt (A market order)]. Why not the others: A is the bid, the price a market sell would receive; B is a midpoint-style guess that no order type promises; C rounds the midpoint between bid and ask, which is not where market buys fill.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-capacity -->

**Q11.** A stock is quoted 14.60 bid, 14.75 ask. What is the spread?

A. $0.05
B. $0.10
C. $0.15
D. $0.25

### Answer key
**Q11: C** — Correct: the spread is the ask minus the bid, 14.75 - 14.60 = 0.15, or 15 cents [VERIFY: investor_gov_glossary_bid_ask.txt]. Why not the others: A subtracts only the cents after 14.70; B drops 5 cents in the subtraction; D measures from 14.50 instead of the 14.60 bid, 14.75 - 14.50 = 0.25.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-capacity -->

**Q12.** A broker-dealer sells a customer 300 shares out of the firm's own inventory. In what capacity is the firm acting, and how is it paid?

A. As principal, through a markup in the price
B. As agent, through a commission
C. As agent, through a markup in the price
D. As principal, through a separate commission

### Answer key
**Q12: A** — Correct: selling from its own account makes the firm a dealer acting as principal, and a dealer's compensation is a markup built into the price [VERIFY: ecfr_17cfr240_10b_10.txt (a)(2) agent or principal]. Why not the others: B describes a broker that finds another party for the customer; C pairs the agency role with dealer pay; D pairs principal trading with broker pay.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-capacity -->

**Q13.** A customer asks her firm to buy 100 shares. The firm sends the order to an exchange, where it is matched with another investor's sell order, and charges the customer a fee for the service. What role did the firm play?

A. Agent, earning a commission
B. Principal, earning a markup
C. Market maker, earning the spread
D. Underwriter, earning a selling concession

### Answer key
**Q13: A** — Correct: the firm arranged a trade between its customer and another party, which is agency capacity, and the fee is a commission [VERIFY: ecfr_17cfr240_10b_10.txt (a)(2)(i) remuneration received as agent]. Why not the others: B would require the firm to sell from its own account; C would require the firm to quote and trade for its own account; D belongs to new-issue distribution, not a secondary-market order.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-capacity -->

**Q14.** Where must a broker-dealer tell a customer whether it acted as agent or as principal on a particular trade?

A. On the new account form
B. On the quarterly account statement
C. On the firm's relationship summary
D. On the trade confirmation

### Answer key
**Q14: D** — Correct: SEC Rule 10b-10 requires the written confirmation of each transaction to state whether the firm acted as agent or principal [VERIFY: ecfr_17cfr240_10b_10.txt (a)(2)]. Why not the others: A is completed when the account opens, before any trade exists; B summarizes holdings over a period, not the capacity of each trade; C describes the firm's services and conflicts in general, not how a given trade was done.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-capacity -->

**Q15.** A customer sells shares to a dealer, which buys them for its own inventory. How is the dealer compensated?

A. By a markdown, which lowers the price the customer receives
B. By a markup, which raises the price the customer receives for the shares
C. By a commission added on top of the sale price
D. By a distribution fee taken from fund assets

### Answer key
**Q15: A** — Correct: when a dealer buys from a customer as principal, its compensation is a markdown taken out of the price the customer is paid [VERIFY: ecfr_17cfr240_10b_10.txt (a)(2)(ii) difference between the dealer's price and the customer's price]. Why not the others: B gets the direction backward, since a markup applies when the customer buys; C is agency pay, which does not fit a principal trade; D is a mutual fund charge with no place in a stock trade.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-capacity -->

**Q16.** What does a firm that makes a market in a stock do?

A. Acts only as agent, matching customers with each other
B. Buys the stock only when its own customers want to sell
C. Stands ready to buy and sell continuously at prices it quotes
D. Sets the single price at which every trade in the stock must take place

### Answer key
**Q16: C** — Correct: a market maker stands ready to buy and sell a security on a regular, continuous basis at its publicly quoted prices [VERIFY: sec_regsho_key_points.txt (market makers stand ready to buy and sell)]. Why not the others: A describes a broker, while a market maker trades for its own account; B leaves out the selling side and the duty to quote both ways; D overstates the role, since other firms and investors also set prices through their own orders.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-capacity -->

## Long and short positions (3.1.1) {#ch12-long-short}

A **long** position means you own the security. You gain if the price rises and lose if it falls, and the most you can lose is what you paid. [VERIFY: sec_regsho_key_points.txt (risk limited to the amount invested)] An investor who expects prices to rise is **bullish**.

A **short** position runs the other way. To sell short, you borrow shares, usually from your brokerage firm, and sell them at today's price. If the price falls, you buy the same number of shares back for less and return them, keeping the difference minus costs. [VERIFY: finra_investor_stocks.txt (Short Selling); investor_gov_glossary_short_sales.txt] A short seller expects the price to fall, which makes the position **bearish**. [VERIFY: sec_regsho_key_points.txt (short sellers believe the price will fall)]

**Worked example.** An investor sells 100 borrowed shares short at $48 and later buys them back at $41. Before commissions and interest, the gain is 48 - 41 = 7 dollars a share, and 7 x 100 = 700 dollars in all.

What makes shorting riskier than owning:

- **No ceiling on the loss.** A stock can keep rising, so the potential loss on a short sale is described as unlimited. [VERIFY: sec_regsho_key_points.txt (possibility of unlimited losses)]
- **It is done on credit.** A short sale needs a margin account, the firm charges interest on the borrowed shares, and the short seller must pay the lender any dividend the stock pays while the position is open. [VERIFY: finra_investor_stocks.txt (Short Selling); sec_regsho_key_points.txt (pay the dividend to the lender)]

**Regulation SHO.** Before accepting a short sale order in an equity security, a broker-dealer must have reasonable grounds to believe the shares can be borrowed in time for delivery, and it must make and document that **locate** before the trade. [VERIFY: sec_regsho_key_points.txt (Locate Requirement)] In a **naked** short sale, the seller has not borrowed or arranged to borrow the shares in time to deliver them, so delivery fails on the settlement date. [VERIFY: sec_regsho_key_points.txt (II. Naked Short Sales)] Selling short without a locate breaks Regulation SHO, except for market makers doing bona fide market making, who still face its close-out rules. [VERIFY: sec_regsho_key_points.txt (Is all naked short selling abusive or illegal?)] Margin requirements for short sales are in Chapter 13.

### Practice set: long and short (Q17-Q22)

**Q17.** An investor who owns no shares of a company expects its stock price to fall and wants to profit from the drop. Which strategy matches that view?

A. Buy the stock and hold it long
B. Place a buy limit order below the market
C. Place a sell stop order below the market
D. Borrow the shares and sell them short

### Answer key
**Q17: D** — Correct: a short seller borrows shares, sells them now, and hopes to buy them back cheaper, which is a way to profit from a falling price [VERIFY: finra_investor_stocks.txt (Short Selling)]. Why not the others: A is a bullish position that loses money if the price falls; B only buys if the price drops, which still leaves the investor long; C is a protective order for shares the investor already owns, and this investor owns none.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-long-short -->

**Q18.** What is the maximum potential loss on a short sale of common stock?

A. The proceeds received when the shares were sold
B. The margin deposit the customer put up
C. Unlimited, because the price can keep rising
D. Zero, once the firm has located the shares

### Answer key
**Q18: C** — Correct: there is no cap on how high a stock can rise, so a short seller's possible loss is unlimited [VERIFY: sec_regsho_key_points.txt (possibility of unlimited losses)]. Why not the others: A caps the loss at the sale proceeds, which a rising price can exceed; B confuses the collateral with the risk; D treats the locate, a delivery safeguard, as if it removed market risk.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-long-short -->

**Q19.** An investor sells a stock short at $60 a share and later buys it back at $45. Ignoring commissions and interest, what is the gain per share?

A. $10
B. $15
C. $45
D. $60

### Answer key
**Q19: B** — Correct: a short seller gains the drop from the sale price to the buyback price, 60 - 45 = 15, or $15 a share [VERIFY: sec_regsho_key_points.txt (profits on the difference)]. Why not the others: A understates the drop by $5; C is the buyback price, not the gain; D is the original sale price, which the investor must spend most of to buy the shares back.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-long-short -->

**Q20.** A customer buys 300 shares at $25 in a cash account. What is the most the customer can lose on this position?

A. The $7,500 paid for the shares
B. Half of the purchase price
C. An unlimited amount
D. Nothing until the shares are sold

### Answer key
**Q20: A** — Correct: a long position's risk is limited to the amount invested, 300 x 25 = 7,500, or $7,500 [VERIFY: sec_regsho_key_points.txt (risk limited to the amount invested)]. Why not the others: B borrows the idea of a margin loan, which a cash account does not use; C is the short seller's risk, not the buyer's; D confuses when a loss is taxed with whether it exists.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-long-short -->

**Q21.** Under Regulation SHO, what must a broker-dealer do before it effects a customer's short sale of an equity security?

A. Buy the shares for its own inventory
B. Obtain the issuer's written consent
C. Have reasonable grounds to believe the shares can be borrowed
D. Collect the full sale price from the customer in cash beforehand

### Answer key
**Q21: C** — Correct: the locate requirement says the firm must have reasonable grounds to believe the security can be borrowed and delivered when due, and must document that before the sale [VERIFY: sec_regsho_key_points.txt (Locate Requirement)]. Why not the others: A confuses a locate with owning the stock; B gives the issuer a role it does not have in short sales; D reverses the cash flow, since the short seller receives the sale proceeds.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-long-short -->

**Q22.** Which describes a "naked" short sale?

A. A short sale entered in a cash account
B. A short sale where no borrowing was arranged in time for delivery
C. A sale of shares the seller owns in paper certificate form
D. A short sale by a market maker that has already located the shares

### Answer key
**Q22: B** — Correct: a naked short seller has neither borrowed the shares nor lined up a borrow before delivery is due, so the trade fails to settle [VERIFY: sec_regsho_key_points.txt (II. Naked Short Sales)]. Why not the others: A names the wrong account, since short sales require a margin account; C is a long sale, which can fail for processing reasons but is not short selling; D describes a short sale with a locate in hand, the opposite of naked.

<!-- TAG: s3 | OUTLINE: 3.1.1 | TEACH: ch12-long-short -->

## Investment returns (3.1.2) {#ch12-returns}

An investment can pay you in several ways, and the exam expects you to name each one.

- **Interest** from bonds and other debt.
- **Dividends** from stock. Most dividends are paid in cash, but a company can also pay one in additional shares, called a **stock dividend**. [VERIFY: irs_topic_404.txt (most dividends are paid in cash)]
- **Capital gains or losses.** A gain or loss is **realized** when you sell: it is the difference between what the sale brings in and your adjusted basis. [VERIFY: irs_topic_409.txt] While you still hold the position, a price change is only an **unrealized** (paper) gain or loss.
- **Return of capital.** A distribution that gives back part of your own investment is not a dividend. It lowers your adjusted cost basis instead of being taxed as a dividend. [VERIFY: irs_topic_404.txt (Return of capital)]

**Qualified versus nonqualified dividends.** Every taxable dividend is ordinary income. A **qualified** dividend is an ordinary dividend that is taxed at the lower capital gain rates; the payer identifies which dividends are qualified on Form 1099-DIV. [VERIFY: irs_topic_404.txt (Qualified Dividends)] A dividend that does not meet that test (nonqualified) is taxed at ordinary income rates.

**Yield versus total return.** Yield measures income against price. Dividend yield was worked in [Chapter 5](#ch05-dividend-yield), and current yield, yield to maturity and yield to call for bonds are in Chapter 6. **Total return** adds the price change to the income. FINRA's bond guidance builds it from the ending value plus all income, less taxes and costs, minus what you started with, then divides by the starting value and multiplies by 100. [VERIFY: finra_investor_bond_yield.txt (To figure total return)] The examples in this book leave out taxes and costs so the arithmetic stays visible.

**Worked example (total return).** You buy a stock at $50, collect $1.50 in dividends, and sell at $54. The gain plus income is 54 - 50 + 1.50 = 5.50, and 5.50 / 50 x 100 = 11.00, so the total return is 11.00%. Current yield or dividend yield alone would have missed the $4 price gain.

<!-- calc: total_return buy=50 sell=54 income=1.50 -> 11.00% -->

**Basis points.** Rates and yields are often compared in basis points. One basis point is one one-hundredth of a percentage point, so a full percentage point is 100 basis points and 8 percent is 800. [VERIFY: investor_gov_glossary_basis_point.txt] A yield that moves from 4.20% to 4.45% has risen 25 basis points.

<!-- calc: basis_points pct=0.25 -> 25bp -->

**Benchmarks.** A return means little on its own. Investors compare a portfolio's return with a **benchmark**, usually a market index made up of securities like the ones in the portfolio, to see whether it did better or worse than that slice of the market.

## Cost basis and holding period (3.1.2) {#ch12-cost-basis}

Your **cost basis** is, in most cases, what the asset cost you. For stocks and bonds that means the purchase price plus extra costs such as commissions and transfer fees. [VERIFY: irs_topic_703.txt] Certain events during ownership raise or lower it, producing an **adjusted basis**. [VERIFY: irs_topic_703.txt] When you sell, the gain or loss is the amount realized minus that adjusted basis. [VERIFY: irs_topic_409.txt]

**Worked example (basis).** You buy 100 shares at $30 and pay a $15 commission. Your basis is 100 x 30 = 3,000, and 3,000 + 15 = 3,015 dollars, or $30.15 a share.

The **holding period** decides whether a gain or loss is long-term or short-term. Hold the asset more than one year and it is long-term; hold it one year or less and it is short-term. Count from the day after you bought it through the day you sold it. [VERIFY: irs_topic_409.txt (Short-term or long-term)] Short-term gains on stock are taxed at ordinary income rates, not the lower long-term rate. [VERIFY: finra_investor_stocks.txt (sell a stock that you haven't held for a year)]

A split changes your basis per share but not your total basis; the [corporate actions section](#ch12-corporate-actions) works that example.

### Practice set: returns and basis (Q23-Q32)

**Q23.** An investor buys a stock at $40, receives $2 in dividends while holding it, and sells it at $46. Ignoring taxes and costs, what is the total return?

A. 5%
B. 15%
C. 17.39%
D. 20%

### Answer key
**Q23: D** — Correct: total return counts both the price change and the income, 46 - 40 + 2 = 8, and 8 / 40 x 100 = 20, so the total return is 20% [VERIFY: finra_investor_bond_yield.txt (To figure total return)]. Why not the others: A counts only the dividend, 2 / 40 x 100 = 5; B counts only the price gain, 6 / 40 x 100 = 15; C divides by the selling price instead of the starting value.

<!-- calc: total_return buy=40 sell=46 income=2 -> 20% -->

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-returns -->

**Q24.** A customer bought shares at $30. They now trade at $45, and the customer has not sold any. How is the $15 per-share increase described?

A. A realized gain that must be reported as taxable income this year
B. A short-term capital loss
C. An unrealized gain that becomes a capital gain only when sold
D. A return of capital that lowers the cost basis

### Answer key
**Q24: C** — Correct: a capital gain arises when the asset is sold, so a price rise on shares still held is an unrealized gain [VERIFY: irs_topic_409.txt]. Why not the others: A treats a paper gain as if the shares had been sold; B calls a price rise a loss; D describes a distribution from the company, not a change in market price.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-returns -->

**Q25.** A customer buys 200 shares at $50 a share and pays a $20 commission. What is the customer's cost basis for the position?

A. $9,980
B. $10,000
C. $10,020
D. $10,040

### Answer key
**Q25: C** — Correct: basis is the purchase price plus costs such as commissions, so 200 x 50 = 10,000, and 10,000 + 20 = 10,020, or $10,020 [VERIFY: irs_topic_703.txt]. Why not the others: A subtracts the commission instead of adding it; B leaves the commission out; D adds the commission twice.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-cost-basis -->

**Q26.** An investor sells stock eight months after buying it, at a gain. How is the gain classified?

A. Long-term, because it was held more than six months
B. Short-term, because it was held one year or less
C. Long-term, because stock gains are always long-term
D. Not yet taxable, because it is still unrealized

### Answer key
**Q26: B** — Correct: an asset held one year or less produces a short-term gain or loss, and only a holding period of more than one year makes it long-term [VERIFY: irs_topic_409.txt (Short-term or long-term)]. Why not the others: A uses a six-month line that the tax rule does not use; C ignores the holding period, which applies to stock like any capital asset; D overlooks the sale, which is what realizes the gain.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-cost-basis -->

**Q27.** What is a qualified dividend?

A. A dividend that is free of federal income tax
B. An ordinary dividend that is taxed at the lower capital gain rates
C. A dividend that is taxed as interest income
D. A distribution that reduces the investor's cost basis

### Answer key
**Q27: B** — Correct: qualified dividends are ordinary dividends that qualify for the lower capital gain rates, and the payer identifies them on Form 1099-DIV [VERIFY: irs_topic_404.txt (Qualified Dividends)]. Why not the others: A confuses a lower rate with no tax at all; C mixes dividends up with interest income; D describes a return of capital, which is not a dividend.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-returns -->

**Q28.** A company that has no current or accumulated earnings makes a distribution to its shareholders. It qualifies as a return of capital. What is the effect on a shareholder?

A. It is taxed as a qualified dividend
B. It is added to the shareholder's cost basis
C. It is taxed as ordinary income in the year received
D. It reduces the shareholder's adjusted cost basis

### Answer key
**Q28: D** — Correct: a return of capital gives back part of the investment and reduces the adjusted cost basis of the stock [VERIFY: irs_topic_404.txt (Return of capital)]. Why not the others: A treats it as a dividend, which a return of capital is not; B moves basis in the wrong direction; C taxes it as income, when it first lowers basis instead.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-returns -->

**Q29.** Which amount equals one basis point?

A. One one-hundredth of a percentage point
B. One tenth of a percentage point
C. One full percentage point
D. One one-thousandth of a percentage point

### Answer key
**Q29: A** — Correct: a basis point is one one-hundredth of a percentage point, so 100 basis points make one percentage point [VERIFY: investor_gov_glossary_basis_point.txt]. Why not the others: B is ten basis points; C is 100 basis points; D is a tenth of a basis point.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-returns -->

**Q30.** Which measure of an investment's performance includes both the income received and the change in price?

A. Total return
B. Current yield
C. Dividend yield
D. Nominal yield

### Answer key
**Q30: A** — Correct: total return starts from the ending value, adds all income received, and compares the result with what was invested, so it captures price change and income together [VERIFY: finra_investor_bond_yield.txt (To figure total return)]. Why not the others: B compares a bond's annual interest with its price and ignores any later gain or loss; C compares annual dividends with price in the same way; D is simply the coupon rate set at issue.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-returns -->

**Q31.** A company distributes additional shares of its own stock to its shareholders instead of paying cash. What is this distribution called?

A. A return of capital
B. A capital gain distribution
C. A rights offering
D. A stock dividend

### Answer key
**Q31: D** — Correct: a dividend paid in additional shares rather than cash is a stock dividend [VERIFY: investor_gov_ex_dividend.txt (dividend in the form of stock rather than cash); irs_topic_404.txt]. Why not the others: A gives back part of the investment, usually in cash; B is a payout of gains by a fund or REIT; C sells new shares to holders for a price, rather than handing them out.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-returns -->

**Q32.** During the year a customer's account earned $300 of bond interest and $200 of dividends. Shares the customer still holds rose $1,000 in value, and shares sold during the year produced a $500 gain. How much is realized capital gain?

A. $300
B. $500
C. $1,000
D. $1,500

### Answer key
**Q32: B** — Correct: of the 1,500 dollars of stock gains, only the part from shares actually sold is realized, 1,500 - 1,000 = 500, or $500 [VERIFY: irs_topic_409.txt]. Why not the others: A is interest income, not a capital gain; C is the unrealized gain on shares still held; D adds the unrealized gain to the realized one, 1,000 + 500 = 1,500.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-returns -->

## Dividend dates under T+1 (3.1.2) {#ch12-dividend-dates}

Four dates control who receives a dividend.

1. **Declaration date.** The board announces the dividend, its amount, the record date and the payable date. [VERIFY: investor_gov_ex_dividend.txt (Example 1)]
2. **Record date.** You must be on the company's books as a shareholder on this date to receive the dividend. The same date also tells the company who gets proxy materials and reports. [VERIFY: investor_gov_ex_dividend.txt]
3. **Ex-dividend date (ex-date).** Set under stock exchange rules, not by the company. Buy on the ex-date or later and the seller keeps the dividend; buy before it and you get the dividend. [VERIFY: investor_gov_ex_dividend.txt]
4. **Payable date.** The dividend is paid.

Why does the ex-date land where it does? Your purchase puts you on the books only when it settles. Under T+1, a trade settles one business day after the trade date, so a buyer must trade **before** the record date for the purchase to settle by it. [VERIFY: sec_t1_investor_bulletin.txt (settle in one business day)] The result is the rule to memorize: **the ex-date is normally the record date itself**, or the business day before it if the record date is not a business day. [VERIFY: investor_gov_ex_dividend.txt (usually set as the record date or one business day before)] Figure F8 shows the timeline.

![Figure F8. Dividend dates under T+1: the ex-date is normally the record date itself, so a buyer must trade before it to get the dividend.](../figures/src/f08-dividend-dates-t1.svg "Figure F8"){width=6.5in}

*Figure: original illustration by the author.*

**Worked example.** A dividend has a record date of Tuesday, November 9, 2027 (assume no market holiday that week or the next). The ex-date is that same Tuesday, so the last day to buy and still get the dividend is Monday, November 8. Had the record date fallen on Saturday, November 13, the ex-date would move back to Friday, November 12.

<!-- calc: ex_date_t1 record=2027-11-09 -> 2027-11-09 -->
<!-- calc: ex_date_t1 record=2027-11-13 -> 2027-11-12 -->
<!-- FACT-CHECK: Nov 8, 9, 12 and 13, 2027 fall on Mon, Tue, Fri and Sat; the no-holiday condition is stated in print as an assumption | Python datetime check 2026-10-22; investor_gov_ex_dividend.txt l.6 -->

Two exceptions to know:

- **Large dividends.** When a dividend equals 25% or more of the stock's value, the ex-date is deferred until one business day after the dividend is paid. [VERIFY: investor_gov_ex_dividend.txt (Special Dividends)]
- **Stock dividends.** For a dividend paid in shares, the ex-date usually comes one business day after the new shares are paid out. A holder who sells before then must deliver the new shares to the buyer, and the seller's broker gives the seller an IOU called a **due bill**. [VERIFY: investor_gov_ex_dividend.txt (stock dividend; due bill)]

On the ex-date, a stock with a significant dividend may open lower by about the amount of the dividend, because buyers from that day on no longer receive it. [VERIFY: investor_gov_ex_dividend.txt (Special Dividends)]

### Practice set: dividend dates (Q33-Q37)

**Q33.** A company sets a record date of Wednesday, June 9, 2027 for its next dividend. No market holiday falls that week. Under T+1 settlement, what is the ex-dividend date?

A. Friday, June 4, 2027
B. Monday, June 7, 2027
C. Tuesday, June 8, 2027
D. Wednesday, June 9, 2027

### Answer key
**Q33: D** — Correct: with T+1 settlement the ex-date for a cash dividend is normally the record date itself when that date is a business day, so it falls on Wednesday, June 9, 2027 [VERIFY: investor_gov_ex_dividend.txt (usually set as the record date)]. Why not the others: A counts back three business days, a rule from an older settlement cycle; B counts back two business days; C is the last day to buy and still receive the dividend, not the ex-date.

<!-- calc: ex_date_t1 record=2027-06-09 -> 2027-06-09 -->
<!-- FACT-CHECK: June 4, 7, 8 and 9, 2027 are Fri, Mon, Tue and Wed; the no-holiday condition is stated in the stem | Python datetime check 2026-10-22 -->

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-dividend-dates -->

**Q34.** A dividend's record date falls on Sunday, September 12, 2027. No market holiday falls that week. What is the ex-dividend date?

A. Thursday, September 9, 2027
B. Friday, September 10, 2027
C. Monday, September 13, 2027
D. Tuesday, September 14, 2027

### Answer key
**Q34: B** — Correct: when the record date is not a business day, the ex-date is set one business day before it, which is Friday, September 10, 2027 [VERIFY: investor_gov_ex_dividend.txt (one business day before if the record date is not a business day)]. Why not the others: A counts back two business days; C moves forward to the next business day instead of back; D moves forward two business days.

<!-- calc: ex_date_t1 record=2027-09-12 -> 2027-09-10 -->
<!-- FACT-CHECK: Sept 9, 10, 12, 13 and 14, 2027 are Thu, Fri, Sun, Mon and Tue; the no-holiday condition is stated in the stem | Python datetime check 2026-10-22 -->

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-dividend-dates -->

**Q35.** An investor buys a stock on its ex-dividend date. Who receives the upcoming dividend?

A. The buyer, because the trade happened before the payable date
B. The seller, because the buyer bought on the ex-date
C. Each of them, half and half
D. Neither of them, because the company cancels it

### Answer key
**Q35: B** — Correct: a buyer who purchases on or after the ex-dividend date does not get the next dividend; the seller does [VERIFY: investor_gov_ex_dividend.txt]. Why not the others: A keys on the payable date, when ownership is fixed by the record date; C invents a split of the payment; D invents a cancellation, since a declared dividend is still paid to the holder of record.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-dividend-dates -->

**Q36.** For a cash dividend on a stock under T+1 settlement, which list puts the dividend dates in order from first to last?

A. Record date, declaration date, ex-date, payable date
B. Ex-date, declaration date, record date, payable date
C. Declaration date, payable date, record date, then the ex-date last
D. Declaration date, ex-date and record date together, payable date

### Answer key
**Q36: D** — Correct: the board declares first, the ex-date normally falls on the record date under T+1, and payment comes last [VERIFY: investor_gov_ex_dividend.txt (Example 1); sec_t1_investor_bulletin.txt]. Why not the others: A sets the record date before the dividend has even been declared; B puts the ex-date before the declaration; C pays the dividend before anyone knows who is entitled to it.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-dividend-dates -->

**Q37.** A company declares a special cash dividend equal to about a third of its stock's value. How is the ex-dividend date set?

A. On the record date, as for a regular dividend
B. One business day before the record date
C. Two business days before the record date
D. One business day after the dividend is paid

### Answer key
**Q37: D** — Correct: when a dividend is 25% or more of the stock's value, the ex-date is deferred until one business day after payment [VERIFY: investor_gov_ex_dividend.txt (Special Dividends)]. Why not the others: A applies the normal rule, which a dividend this large does not follow; B is the weekend-record-date adjustment; C is a count from an older settlement cycle.

<!-- TAG: s3 | OUTLINE: 3.1.2 | TEACH: ch12-dividend-dates -->

## Trade settlement (3.1.3) {#ch12-settlement}

**Settlement** is the moment the securities move to the buyer's account and the cash moves to the seller's. The trade date is called **T**, and the settlement cycle is counted in business days after it. [VERIFY: sec_t1_investor_bulletin.txt (What is Settlement?)]

**The standard cycle is T+1.** SEC Rule 15c6-1 bars a broker-dealer from entering into a contract that settles later than the first business day after the trade date, unless the parties expressly agree otherwise when they trade. [VERIFY: ecfr_17cfr240_15c6_1.txt (a)] The compliance date for T+1 was May 28, 2024. [VERIFY: sec_t1_fact_sheet.txt (compliance date May 28, 2024)] From 2017 until that date the standard cycle was two business days, T+2. [VERIFY: sec_t1_investor_bulletin.txt (Since 2017)] A sale on Monday now settles on Tuesday. [VERIFY: sec_t1_investor_bulletin.txt (What Will Change?)]

T+1 applies to the trades the old cycle covered: stocks, bonds, municipal securities, ETFs, certain mutual funds and limited partnerships that trade on an exchange. [VERIFY: sec_t1_investor_bulletin.txt (Which Securities)] A few points from the rule itself:

- **Outside Rule 15c6-1's text.** Exempted securities, government securities, municipal securities, commercial paper, bankers' acceptances and commercial bills are excluded from the rule's paragraph (a). [VERIFY: ecfr_17cfr240_15c6_1.txt (a)] Municipal trades get their own rule: MSRB Rule G-15 sets regular-way settlement on the first business day after the trade date. [VERIFY: msrb_rule_g_15.txt (b)(ii)(B)]
- **Other exclusions.** Limited partnership interests that are not exchange-listed or quoted, and security-based swaps, are outside the T+1 requirement. [VERIFY: ecfr_17cfr240_15c6_1.txt (b)]
- **Late-priced new issues.** Securities in a firm-commitment offering priced after 4:30 p.m. Eastern time may settle as late as the second business day after the trade, unless the parties agree otherwise. [VERIFY: ecfr_17cfr240_15c6_1.txt (c); sec_t1_fact_sheet.txt (priced after 4:30 p.m.)]
- **Agreed dates.** The parties may set a different settlement date if they expressly agree to it at the time of the trade. [VERIFY: ecfr_17cfr240_15c6_1.txt (a)]

**Cash settlement.** A trade done "for cash" settles on the trade date itself. MSRB Rule G-15, for example, sets a cash transaction's settlement date as the trade date and a regular-way transaction's as the next business day. [VERIFY: msrb_rule_g_15.txt (b)(ii)(A)-(B)]

**Physical versus book-entry.** Securities can also move by **book entry**: ownership changes by a bookkeeping entry on the records of a registered clearing agency or the issuer, with no paper certificate issued or delivered. [VERIFY: msrb_rule_g_15.txt (c) Book-Entry Form] **Physical** delivery uses a certificate. Transfer agents record ownership changes and cancel and issue certificates. [VERIFY: sec_transfer_agents.txt] Paper is slower: processing a certificate can delay delivery and cause a failure to deliver, and under T+1 a customer holding a certificate may need to get it to the firm sooner than before. [VERIFY: sec_regsho_key_points.txt (physical certificate rather than book-entry form); sec_t1_investor_bulletin.txt (securities certificate)]

### Practice set: settlement (Q38-Q43)

**Q38.** A customer buys shares in a regular-way trade on a Friday. No market holiday falls on that Friday or the following Monday or Tuesday. When does the trade settle?

A. Friday, the trade date
B. Saturday, the next calendar day
C. Monday, the next business day
D. Tuesday, two business days later

### Answer key
**Q38: C** — Correct: standard settlement is the first business day after the trade date, and the business day after a Friday is Monday [VERIFY: ecfr_17cfr240_15c6_1.txt (a)]. Why not the others: A is same-day settlement, which applies to a cash trade; B counts a calendar day, but settlement counts business days; D is the old two-day cycle that ended in May 2024.

<!-- FACT-CHECK: stem assumes no market holiday on the Friday, Monday or Tuesday | scenario fact, no calendar date given -->

<!-- TAG: s3 | OUTLINE: 3.1.3 | TEACH: ch12-settlement -->

**Q39.** Which rule sets the standard settlement cycle for most broker-dealer trades in stocks and corporate bonds?

A. FINRA Rule 4210
B. MSRB Rule G-37
C. SEC Rule 15c6-1
D. Regulation T

### Answer key
**Q39: C** — Correct: SEC Rule 15c6-1 bars broker-dealers from settling later than the first business day after the trade unless the parties expressly agree otherwise [VERIFY: ecfr_17cfr240_15c6_1.txt (a)]. Why not the others: A is FINRA's margin rule; B limits municipal dealers' political contributions; D governs the credit firms may extend to customers, not the settlement cycle.

<!-- TAG: s3 | OUTLINE: 3.1.3 | TEACH: ch12-settlement -->

**Q40.** A customer buys a municipal bond in a trade marked for cash settlement. When does the trade settle?

A. On the trade date
B. On the first business day after the trade date
C. On the second business day after the trade date
D. When the customer's check clears

### Answer key
**Q40: A** — Correct: under MSRB Rule G-15, a cash transaction settles on the trade date itself [VERIFY: msrb_rule_g_15.txt (b)(ii)(A)]. Why not the others: B is regular-way settlement; C is the outer date allowed for certain late-priced new issues, not a cash trade; D ties settlement to how the customer pays rather than to the trade's terms.

<!-- TAG: s3 | OUTLINE: 3.1.3 | TEACH: ch12-settlement -->

**Q41.** An issuer sells stock to an underwriter in a firm-commitment offering, and the deal is priced at 6 p.m. Eastern time. Absent a different agreement, what is the latest settlement date Rule 15c6-1 allows for this sale?

A. The trade date
B. The first business day after the trade
C. The second business day after the trade
D. The fifth business day after the trade date

### Answer key
**Q41: C** — Correct: firm-commitment offerings priced after 4:30 p.m. Eastern time may settle as late as the second business day after the trade unless the parties agree otherwise [VERIFY: ecfr_17cfr240_15c6_1.txt (c)]. Why not the others: A is same-day settlement, which the rule does not require; B is the standard cycle, which this exception extends; D is a length the rule never sets.

<!-- TAG: s3 | OUTLINE: 3.1.3 | TEACH: ch12-settlement -->

**Q42.** Under Rule 15c6-1, which settlement arrangement for a stock trade is permitted?

A. A later date that both parties expressly agree to when the trade is made
B. A later date the firm picks after the trade, without the customer's agreement
C. A routine three-business-day cycle for all of a firm's retail trades
D. A settlement date left open until the customer decides to pay

### Answer key
**Q42: A** — Correct: the rule allows a settlement date later than T+1 only when the parties expressly agree to it at the time of the transaction [VERIFY: ecfr_17cfr240_15c6_1.txt (a)]. Why not the others: B lacks the agreement made at the time of the trade; C replaces the standard cycle across the board, which the rule forbids; D sets no date at all.

<!-- TAG: s3 | OUTLINE: 3.1.3 | TEACH: ch12-settlement -->

**Q43.** What does it mean for a security to be held in book-entry form?

A. The owner keeps a paper certificate in a safe-deposit box
B. Ownership is transferred by a bookkeeping entry, with no certificate issued
C. The issuer mails a new certificate to each buyer after every trade
D. The security can be sold only on the issuer's own books, never through a broker

### Answer key
**Q43: B** — Correct: a book-entry security moves by bookkeeping entry on the records of a registered clearing agency or the issuer, without issuing or delivering a certificate [VERIFY: msrb_rule_g_15.txt (c) Book-Entry Form]. Why not the others: A describes physical certificate ownership; C describes certificate delivery, the opposite of book entry; D invents a ban on trading through a broker that book entry does not impose.

<!-- TAG: s3 | OUTLINE: 3.1.3 | TEACH: ch12-settlement -->

## Corporate actions (3.1.4) {#ch12-corporate-actions}

A corporate action is a step the company takes that changes the shares its investors hold or offers them a choice. The exam tests what each one does to share count, price, value and basis, and what the holder has to do.

**Stock splits.** A forward split increases the number of shares without changing shareholders' equity. A 2-for-1 split doubles your shares and halves the price; your total value stays the same, the split does not dilute your ownership, and the dividend per share falls in the same proportion. [VERIFY: investor_gov_glossary_stock_split.txt] Splits are decided by the board, and the common forms are 2-for-1, 3-for-2 and 3-for-1. [VERIFY: finra_investor_stock_splits.txt] Your **total** cost basis does not change, so the basis **per share** falls by the split ratio.

**Worked example (forward split).** You own 100 shares trading at $90 with a cost basis of $72 a share ($7,200 in all). After a 3-for-2 split you own 100 x 3 / 2 = 150 shares, the price is about 90 x 2 / 3 = 60.00 dollars, and the basis is 72 x 2 / 3 = 48.00 dollars a share. Check: 150 x 48 = 7,200, the same total basis.

<!-- calc: split ratio=3:2 price=90 shares=100 basis=72 -> price=$60.00 shares=150 basis=$48.00 -->

**Reverse splits.** A reverse split converts each share into a fraction of a share. In a 1-for-10 reverse split, every 10 shares become 1, the price rises about tenfold, and the total value is unchanged. [VERIFY: investor_gov_reverse_stock_splits.txt; finra_investor_stock_splits.txt (Reverse Splits)] A company may do it to raise a low share price, for instance to keep meeting an exchange's minimum bid price, and holders left with a fraction of a share may be cashed out for it. [VERIFY: investor_gov_reverse_stock_splits.txt] State law and the company's charter and bylaws generally decide whether shareholders must approve; if a vote is needed, the company files a proxy statement. [VERIFY: investor_gov_reverse_stock_splits.txt] FINRA does not approve reverse splits, but it processes corporate actions for companies traded over the counter, which must notify FINRA 10 days before the record or effective date. [VERIFY: finra_investor_stock_splits.txt (The Role of Regulators)]

**Worked example (reverse split).** You own 800 shares at $1.50 with a basis of $2 a share. After a 1-for-4 reverse split you own 800 / 4 = 200 shares at about 1.50 x 4 = 6.00 dollars, and your basis is 2 x 4 = 8.00 dollars a share.

<!-- calc: reverse_split ratio=1:4 price=1.50 shares=800 basis=2 -> price=$6.00 shares=200 basis=$8.00 -->

**Buybacks and tender offers.** A **tender offer** is a broad solicitation by a company or an outside bidder to buy a substantial percentage of a company's securities. When the company is buying back its own securities, it is an **issuer tender offer**; when an outsider is buying, it is a **third-party** tender offer. [VERIFY: investor_gov_tender_offer.txt] What the exam asks about:

- The offer is open for a limited time, its terms are fixed, and the price is usually a premium to the market. Each holder decides whether to tender. [VERIFY: investor_gov_tender_offer.txt]
- The offer may require a minimum number of shares to be tendered before the bidder must buy any. [VERIFY: investor_gov_tender_offer.txt]
- Holders are protected by **withdrawal rights** (they may pull tendered shares back during set periods), by the rule that the offer is open to all holders of the class, and by the **best price** rule (every tendering holder gets the same price). [VERIFY: investor_gov_tender_offer.txt]
- Bidders file a Schedule TO with the SEC and must give holders notice of the offer. [VERIFY: investor_gov_tender_offer.txt]

Rights offerings, another corporate action that gives holders a deadline, are in [Chapter 5](#ch05-rights).

**Mergers and acquisitions.** A merger combines two or more companies into one. Whether shareholders must approve is a matter of state law; typically holders of a majority of the target's outstanding shares must approve, and the acquirer's shareholders may also have to vote in some cases. [VERIFY: investor_gov_glossary_mergers.txt] Holders of a reporting company receive a proxy statement, an information statement, or a combined proxy statement and prospectus on Form S-4 when acquirer shares are part of the price. A holder who thinks the price is unfair may have **appraisal (dissenters') rights** under state law, which are lost if the procedures are not followed exactly. [VERIFY: investor_gov_glossary_mergers.txt] Options on a stock that splits or merges are adjusted under the options market's rules; Chapter 8 covers options.

**Proxies.** A **proxy** is a written authorization that lets someone else vote your shares as you instruct, so you can vote without attending the meeting; most shareholders vote this way. [VERIFY: sec_proxy_voting_mechanics.txt (What is a proxy?)] The company sets a **record date**, and owners on that date may vote. [VERIFY: sec_proxy_voting_mechanics.txt (How do I know when to vote?)] Before the meeting, holders receive a **proxy statement** that says when and where the meeting is and describes the matters to be voted on. [VERIFY: investor_gov_glossary_proxy_statements.txt] A registered owner votes by mail on a proxy card; a beneficial owner whose shares are held by a broker uses a voting instruction form; many companies also allow phone and internet voting. A holder can change a vote before the election closes, and the company counts the last completed proxy. [VERIFY: sec_proxy_voting_mechanics.txt (mechanics of voting; Can I change my vote?)]

### Practice set: corporate actions and proxies (Q44-Q50)

**Q44.** A customer owns 150 shares trading at $80, with a cost basis of $60 a share. The company completes a 2-for-1 stock split. What does the customer hold afterward?

A. 150 shares at $160, with a basis of $120 a share
B. 300 shares at $40, with a basis of $30 a share
C. 300 shares at $40, with a basis of $60 a share
D. 75 shares at $160, with a basis of $120 a share

### Answer key
**Q44: B** — Correct: a 2-for-1 split doubles the shares, 150 x 2 = 300, and halves the price, 80 / 2 = 40, and the per-share basis, 60 / 2 = 30, so total value and total basis are unchanged [VERIFY: investor_gov_glossary_stock_split.txt; irs_topic_703.txt]. Why not the others: A doubles the price instead of the shares; C splits the shares but leaves the per-share basis unchanged, which would double the total basis; D treats a forward split as a reverse split.

<!-- calc: split ratio=2:1 price=80 shares=150 basis=60 -> price=$40.00 shares=300 basis=$30.00 -->

<!-- TAG: s3 | OUTLINE: 3.1.4 | TEACH: ch12-corporate-actions -->

**Q45.** A customer owns 900 shares trading at $4, with a cost basis of $5 a share. The company completes a 1-for-3 reverse stock split. What does the customer hold afterward?

A. 300 shares at $4 each
B. 900 shares at $12 each
C. 300 shares at $12 each
D. 450 shares at $8 each

### Answer key
**Q45: C** — Correct: a 1-for-3 reverse split turns every 3 shares into 1, 900 / 3 = 300, and the price rises by the same factor, 4 x 3 = 12, so the position is still worth 900 x 4 = 3,600 dollars; the per-share basis rises to 5 x 3 = 15 dollars [VERIFY: investor_gov_reverse_stock_splits.txt]. Why not the others: A cuts the share count but leaves the price alone, destroying two thirds of the value; B raises the price but leaves the share count alone, tripling the value; D uses a 1-for-2 ratio instead of 1-for-3.

<!-- calc: reverse_split ratio=1:3 price=4 shares=900 basis=5 -> price=$12.00 shares=300 basis=$15.00 -->

<!-- TAG: s3 | OUTLINE: 3.1.4 | TEACH: ch12-corporate-actions -->

**Q46.** A customer owns 200 shares trading at $60, with a cost basis of $45 a share. The company completes a 3-for-2 stock split. What is the customer's cost basis per share afterward?

A. $22.50
B. $30
C. $45
D. $67.50

### Answer key
**Q46: B** — Correct: the total basis stays at 200 x 45 = 9,000, the shares rise to 200 x 3 / 2 = 300, and 9,000 / 300 = 30, or $30 a share [VERIFY: investor_gov_glossary_stock_split.txt; irs_topic_703.txt]. Why not the others: A divides the basis by 2, as if the split were 2-for-1; C leaves the per-share basis unchanged, which would raise the total basis; D multiplies the basis by 1.5 instead of dividing.

<!-- calc: split ratio=3:2 price=60 shares=200 basis=45 -> price=$40.00 shares=300 basis=$30.00 -->

<!-- TAG: s3 | OUTLINE: 3.1.4 | TEACH: ch12-corporate-actions -->

**Q47.** An outside company announces that for the next several weeks it will buy shares from any holder of a target company at a fixed price above the current market. What is this?

A. A third-party tender offer
B. A rights offering
C. A reverse stock split
D. A proxy solicitation

### Answer key
**Q47: A** — Correct: a broad offer by an outside bidder to buy a company's securities at a fixed price, usually at a premium and for a limited time, is a third-party tender offer [VERIFY: investor_gov_tender_offer.txt]. Why not the others: B lets existing holders buy new shares from the issuer; C changes the share count without anyone buying shares; D asks holders for their votes, not their shares.

<!-- TAG: s3 | OUTLINE: 3.1.4 | TEACH: ch12-corporate-actions -->

**Q48.** A shareholder tenders her shares in a tender offer and then changes her mind while the offer is still open. Which protection lets her take the shares back?

A. Appraisal rights
B. Withdrawal rights
C. Preemptive rights
D. The best price rule

### Answer key
**Q48: B** — Correct: tender offer rules give holders withdrawal rights, the right to withdraw tendered securities within certain periods [VERIFY: investor_gov_tender_offer.txt]. Why not the others: A lets a holder who objects to a merger seek a court-set value under state law; C lets holders keep their percentage when new shares are sold; D makes the bidder pay every tendering holder the same price but does not return shares.

<!-- TAG: s3 | OUTLINE: 3.1.4 | TEACH: ch12-corporate-actions -->

**Q49.** Two public companies agree to merge. Typically, whose approval is needed, and what sets that requirement?

A. A majority of the target's outstanding shares, under state law
B. The SEC, which must approve the merger terms
C. FINRA, which reviews the price paid to holders
D. Every shareholder of both companies, under federal law

### Answer key
**Q49: A** — Correct: state law decides whether a merger needs a shareholder vote, and typically a majority of the target's outstanding shares must approve [VERIFY: investor_gov_glossary_mergers.txt]. Why not the others: B treats SEC disclosure filings as merger approval; C gives FINRA a role in deciding a merger that it does not have; D demands unanimity, when a majority vote is the typical requirement and state law, not federal law, sets it.

<!-- TAG: s3 | OUTLINE: 3.1.4 | TEACH: ch12-corporate-actions -->

**Q50.** A shareholder of record cannot attend the company's annual meeting but wants her shares voted for two board nominees. What lets her do that?

A. Asking the transfer agent to hold her shares until the meeting ends
B. Selling her shares before the record date
C. Signing a proxy card that instructs another person how to vote her shares
D. Tendering her shares to the company before the meeting

### Answer key
**Q50: C** — Correct: a proxy is a written authorization for someone else to vote a holder's shares as she instructs, so she can vote without attending [VERIFY: sec_proxy_voting_mechanics.txt (What is a proxy?)]. Why not the others: A has nothing to do with voting; B gives up the right to vote, since only owners on the record date may vote; D sells the shares instead of voting them.

<!-- TAG: s3 | OUTLINE: 3.1.4 | TEACH: ch12-corporate-actions -->
