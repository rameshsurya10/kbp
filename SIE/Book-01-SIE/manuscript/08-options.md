<!-- drafting-notes
Chapter 8, SIE Task 10 (2026-10-22). Outline 2.1.3 (options), section s2, 45 items.
Every VERIFY names a file in tools/refcache/. Two sources were fetched for this
chapter on 2026-10-22 and are listed in tools/refcache/_pending/08-options.json:
finra_rule_2360.txt and ecfr_17cfr240_9b_1.txt. Written fresh: no outline wording
beyond short headings, no rule text copied, no fictional names (generic roles only).
The ODD is named by its title only and never quoted. Figure F7 (option payoffs) is
placed here; its numbers ($50 strike, $3 premium) are the worked example below and
are not reused in any item. Premiums are stated per share throughout; one standard
contract covers 100 shares. Spreads and straddles are out of scope. Options account
opening is at outline depth only; Chapter 13 owns the account mechanics.
-->

# Chapter 8: Options

This chapter covers outline topic 2.1.3: listed options on stocks and indexes. An option is a contract, not a share, and almost every question the exam asks about one comes down to two facts: which side of the contract you are on, and where the stock price sits against the strike price. Once those two are clear, the rest follows: whether an option is in the money, what it is worth if exercised today, where a position breaks even, and the most it can make or lose. This is the most calculation-heavy chapter in the book, so each formula is worked once in the text, and Figure F7 shows all four basic positions on one page. The chapter closes with the paperwork side: the disclosure document every options customer receives, the clearing corporation that issues listed options, and how a firm approves an account for options trading.

## Calls, puts and the two sides of a contract (2.1.3) {#ch08-basics}

An option takes its value from something else, called the underlying asset, which is why options are classed as derivatives. The buyer of an option pays for a right but takes on no duty; the seller accepts a duty to buy or sell if the buyer chooses to use that right. [VERIFY: finra_investor_options.txt (Essentials)] The underlying can be a single stock, an exchange-traded fund, an index and more; the exam concentrates on stock and index options. [VERIFY: finra_investor_options.txt (Options by Underlying Asset)]

There are two types of option:

- A **call** gives its holder the right to buy the underlying at a set price by a set date. The seller of the call must sell at that price if the contract is assigned to them.
- A **put** gives its holder the right to sell the underlying at a set price by a set date. The seller of the put must buy at that price if assigned.

[VERIFY: finra_investor_options.txt (Calls; Puts)]

The buyer is the **holder** and is **long** the option. The seller is the **writer** and is **short** the option. [VERIFY: finra_investor_options.txt (Option Holder; Write)] That gives four basic positions:

| Position | Who you are | What you have |
|---|---|---|
| Long call | Holder of a call | The right to buy at the strike |
| Short call | Writer of a call | The duty to sell at the strike if assigned |
| Long put | Holder of a put | The right to sell at the strike |
| Short put | Writer of a put | The duty to buy at the strike if assigned |

A quick way to keep them straight: holders have rights, writers have obligations, and the holder decides whether the contract is ever used.

### The terms of a contract

Every listed option is defined by a few terms:

- **Strike price** (also called the exercise price): the price per share at which the holder may buy, for a call, or sell, for a put. [VERIFY: finra_rule_2360.txt (a)(13)]
- **Expiration date**: the last day the contract is valid. A holder who has not exercised or sold by then loses the premium, and the option is worth nothing. [VERIFY: finra_investor_options.txt (Expiration Date)] Traditional monthly contracts expire on the third Friday of the month; shorter weekly and daily contracts also exist. [VERIFY: finra_investor_options.txt (Monthly Options; Weekly Options)]
- **Premium**: the price the buyer pays and the writer receives. It is paid in full and never refunded, whatever later happens to the stock. [VERIFY: finra_investor_options.txt (Premium)]
- **Contract size**: a standard equity option covers 100 shares of the underlying. [VERIFY: finra_investor_options.txt (contract equal to 100 shares); finra_rule_2360.txt (a)(23)]

This book, like most option quotes, states premiums per share. To find the dollars that change hands, multiply by 100 for each contract.

**Worked example.** A call with a $30 strike is quoted at a premium of $1.20. One contract costs 1.20 x 100 = 120 dollars, and that $120 is also the most the buyer can lose.

<!-- calc: option_max_loss kind=call position=long strike=30 premium=1.20 -> $120.00 -->

### Opening and closing a position

You enter an option position with an **opening purchase** (you buy a call or put) or an **opening sale** (you write one). You leave it by doing the reverse with the same contract: a holder exits with a **closing sale**, and a writer exits with a **closing purchase**. [VERIFY: finra_investor_options.txt (Buying and Selling); finra_rule_2360.txt (a)(5), (a)(20)] Closing out is how most option positions end; exercise is the other way out.

### Why investors use options: hedging and speculation

Options offer **leverage**. One contract gives exposure to 100 shares for a premium that is small next to the price of those shares, so a modest move in the stock can mean a large percentage gain or loss on the option. [VERIFY: finra_investor_options.txt (leverage; one contract equates to 100 shares)] An investor who uses that leverage to bet on a price move is **speculating**.

Options can also manage risk and add income. [VERIFY: finra_investor_options.txt (helping investors manage risk to increasing income)] That use is **hedging**, and two patterns cover most exam questions:

- An investor who owns a stock and fears a drop can **buy a put**. The put fixes a price at which the shares can be sold until it expires, a floor under the position. This is often called a protective put.
- An investor who has sold a stock short and fears a rise can **buy a call**, which fixes the most the investor will have to pay to buy the shares back.

Writing a call against shares you own (a covered call, covered later in this chapter) is an income strategy rather than a hedge: it brings in premium but does little to protect the shares.

### Exercise and assignment

When a holder uses the right in the contract, the holder **exercises**: a call holder buys at the strike, and a put holder sells at the strike. The writer who is chosen to fulfill the contract is **assigned** and must sell (call writer) or buy (put writer) at the strike. [VERIFY: finra_investor_options.txt (Exercise; Assignment)] A writer of equity options can be assigned at any time before expiration, and the chance rises just before a stock's ex-dividend date. [VERIFY: finra_investor_options.txt (Assignment Risk; Dividend Risk)]

When an exercise reaches a firm whose customers wrote that option, the firm allocates it among those customers either first in, first out or by random selection, using a method it has explained to them in writing. [VERIFY: finra_rule_2360.txt (b)(23)(C)(i)]

At expiration, a standardized equity option that is in the money is generally exercised automatically, so a call holder needs the money to pay for 100 shares per contract. An option that is out of the money simply expires. [VERIFY: finra_investor_options.txt (Options by Expiration; Expiration Risk)]

### Practice set: the basics (Q1-Q9)

**Q1.** Which describes what the buyer of a put option holds?

A. The right to sell the underlying at the strike until expiration
B. The right to buy the underlying at the strike price until expiration
C. The duty to buy the underlying at the strike if assigned
D. The duty to sell the underlying at the strike if assigned

### Answer key
**Q1: A** — Correct: a put conveys to its purchaser the right, but not the obligation, to sell the underlying at the strike price by the expiration date [VERIFY: finra_investor_options.txt (Puts; Put)]. Why not the others: B describes the holder of a call, not a put; C is the obligation of the put's writer, the other side of the contract; D is the call writer's obligation, and a buyer takes on no duty at all.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-basics -->

**Q2.** An investor opens a position by writing a call on a stock. Which describes the investor's position?

A. Long the call, holding the right to buy the stock at the strike
B. Short the call, with the right to sell the stock whenever the price suits
C. Long the call, and obliged to buy the stock at the strike if assigned
D. Short the call, and obliged to sell the stock at the strike if assigned

### Answer key
**Q2: D** — Correct: the writer of an option is short it and, in return for the premium, must sell the underlying at the strike price if the call is assigned [VERIFY: finra_investor_options.txt (Calls; Write)]. Why not the others: A describes the buyer of the call, who holds the right the writer sold; B turns the writer's obligation into a right, when the choice to exercise belongs to the holder; C mixes up both the side of the contract and the direction of the duty, which is a put writer's.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-basics -->

**Q3.** A customer pays a total of $250 to buy one call contract with a $45 strike price. Which statement about the $250 is accurate?

A. It is a deposit toward the strike price, returned if the call expires
B. It is the premium and is not refunded if the call goes unused
C. It is the commission the firm charges to open an options account
D. It is margin held at the OCC and released on the expiration date

### Answer key
**Q3: B** — Correct: the premium is the price the buyer pays and the writer receives, and it is a nonrefundable payment; per share it is 250 / 100 = 2.50 [VERIFY: finra_investor_options.txt (Premium; contract equal to 100 shares)]. Why not the others: A treats the premium as a refundable deposit, when it belongs to the writer once paid; C confuses the price of the contract with a brokerage charge; D invents a deposit at the clearing corporation, when the buyer simply pays the premium to acquire the call.

<!-- calc: option_max_loss kind=call position=long strike=45 premium=2.50 -> $250.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-basics -->

**Q4.** A customer bought a put last month and now wants to end the position before expiration without exercising it. Which transaction does that?

A. An opening purchase of the same put
B. A closing purchase of the same put
C. A closing sale of the same put
D. An opening sale of a call on the stock

### Answer key
**Q4: C** — Correct: an investor who bought an option exits with a closing sale of the same contract, while one who wrote an option exits with a closing purchase [VERIFY: finra_investor_options.txt (Buying and Selling); finra_rule_2360.txt (a)(5)]. Why not the others: A would add a second long put rather than end the first; B is how a writer exits, by buying back an option sold earlier; D creates a new short call and leaves the long put in place.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-basics -->

**Q5.** An investor owns shares of a stock and fears a decline over the next few months but does not want to sell yet. Which single option position hedges that risk?

A. Buy a put on the stock
B. Buy a call on the stock
C. Write a put on the stock
D. Write an uncovered call on a different stock

### Answer key
**Q5: A** — Correct: a put gives its holder the right to sell at the strike price until expiration, which puts a floor under the shares for the option's life, a way of using options to manage risk [VERIFY: finra_investor_options.txt (Puts; manage risk)]. Why not the others: B gains only if the stock rises, which adds to the bet the investor already has; C collects a premium but adds a duty to buy more shares if the price falls; D adds a new risk on another stock and does nothing for the shares the investor owns.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-basics -->

**Q6.** A speculator expects a stock to rise within two months. Why might the speculator buy calls instead of the shares?

A. Calls pay the stock's dividends at a higher rate than the shares do
B. Calls carry votes at the issuer's shareholder meetings
C. The premium buys exposure to 100 shares for much less than the shares cost
D. A call can be held without any expiration date while the stock keeps rising

### Answer key
**Q6: C** — Correct: options provide leverage: one contract covers 100 shares for a premium that is small next to the stock's price, which magnifies gains and losses alike [VERIFY: finra_investor_options.txt (leverage; one contract equates to 100 shares)]. Why not the others: A gives the call an income stream, when a call pays no dividends; B treats the holder as an owner, when the call is only a contract on the stock; D ignores that every option has an expiration date, after which an unused one is worthless.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-basics -->

**Q7.** An investor who wrote an equity call receives notice that the call has been assigned. What must the investor do?

A. Buy the shares at the strike price
B. Return the premium to the call's holder
C. Sell the shares at the strike price
D. Decide whether to honor the exercise

### Answer key
**Q7: C** — Correct: assignment obligates the writer of a call to sell the underlying security at the strike price [VERIFY: finra_investor_options.txt (Assignment)]. Why not the others: A is what an assigned put writer must do; B invents a refund, when the writer keeps the premium either way; D gives the writer a choice that belongs to the holder alone.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-basics -->

**Q8.** A standardized equity call with a $60 strike reaches its expiration with the stock at $62, and the holder has given the firm no instructions. What generally happens?

A. It expires worthless because the holder did not act
B. The writer may choose whether to deliver the shares
C. The OCC refunds the premium to the holder
D. It is exercised automatically because it is in the money

### Answer key
**Q8: D** — Correct: standardized equity options that are in the money at expiration are generally exercised automatically, and this call is 62 - 60 = 2 dollars in the money [VERIFY: finra_investor_options.txt (Options by Expiration)]. Why not the others: A assumes the holder must ask, when in-the-money equity options are generally exercised without instructions; B gives the writer a choice, when an assigned writer must perform; C invents a refund of a payment that is never returned.

<!-- calc: intrinsic_value kind=call strike=60 market=62 -> $2.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-basics -->

**Q9.** A put buyer's option is out of the money on its expiration date, and the buyer neither exercises nor sells it. What happens?

A. It expires, and the buyer loses the premium paid
B. It rolls into next month's put at the same strike
C. The writer must buy it back at its intrinsic value
D. It is exercised automatically because the buyer did nothing

### Answer key
**Q9: A** — Correct: a holder who does not exercise or close by expiration loses the premium, and the contract no longer has any value [VERIFY: finra_investor_options.txt (Expiration Date; Options by Expiration)]. Why not the others: B invents an automatic roll, when a contract simply ends at expiration; C ignores that an out-of-the-money option has no intrinsic value and the writer owes nothing; D applies automatic exercise, which generally covers in-the-money options, to one that is out of the money.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-basics -->

## In the money, out of the money and intrinsic value (2.1.3) {#ch08-moneyness}

"In the money" describes an option that would be worth something if it were exercised right now. The test runs in opposite directions for calls and puts:

| | Call | Put |
|---|---|---|
| In the money | Stock above the strike | Stock below the strike |
| At the money | Stock equal to the strike | Stock equal to the strike |
| Out of the money | Stock below the strike | Stock above the strike |

[VERIFY: finra_investor_options.txt (In-the-Money; At-the-Money; Out-of-the-Money)]

A short memory aid: calls want the stock up, puts want it down.

**Intrinsic value** is the amount by which an option is in the money. For a call it is the stock price minus the strike; for a put it is the strike minus the stock price. It cannot be negative: an at-the-money or out-of-the-money option has an intrinsic value of zero. [VERIFY: finra_investor_options.txt (Intrinsic Value; Out-of-the-Money)]

**Time value** is everything else in the premium, the amount buyers pay for the chance that the stock moves further before expiration. Time value shrinks as expiration approaches, which is called time decay. [VERIFY: finra_investor_options.txt (Time Value; Time Decay)]

Premium = intrinsic value + time value.

**Worked example.** A stock trades at $56. A call with a $50 strike trades at a premium of $8. The call is in the money, and its intrinsic value is 56 - 50 = 6 dollars. The rest of the premium, 8 - 6 = 2 dollars, is time value.

<!-- calc: intrinsic_value kind=call strike=50 market=56 -> $6.00 -->

A put on the same stock with the same $50 strike is out of the money, because the stock is above the strike, so its intrinsic value is zero and its whole premium is time value.

<!-- calc: intrinsic_value kind=put strike=50 market=56 -> $0.00 -->

Being in the money is not the same as making money. A buyer has paid a premium, so an in-the-money position shows a profit only once its intrinsic value is larger than the premium paid. [VERIFY: finra_investor_options.txt (In-the-Money: not profitable for the buyer until the difference is greater than the premium)] That is where the breakeven comes in.

### Practice set: moneyness and intrinsic value (Q10-Q17)

**Q10.** A put has a strike price of $35, and the stock trades at $31. Which describes the put?

A. Out of the money with no intrinsic value
B. At the money because the two prices are close
C. In the money with $31 of intrinsic value
D. In the money with $4 of intrinsic value

### Answer key
**Q10: D** — Correct: a put is in the money when the stock is below the strike, and its intrinsic value is the gap, 35 - 31 = 4 [VERIFY: finra_investor_options.txt (In-the-Money; Intrinsic Value)]. Why not the others: A applies the call test, when a put gains value as the stock falls below the strike; B uses closeness, when at the money means the stock price equals the strike; C takes the stock price as the intrinsic value instead of the gap between the two prices.

<!-- calc: intrinsic_value kind=put strike=35 market=31 -> $4.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-moneyness -->

**Q11.** A call has a strike price of $70, and the stock trades at $66. Which describes the call?

A. In the money because the stock is below the strike
B. At the money because it is within a few dollars
C. Out of the money with no intrinsic value
D. In the money with $4 of intrinsic value

### Answer key
**Q11: C** — Correct: a call is out of the money when the stock is below the strike, which leaves it no intrinsic value; here the stock is $4 under the strike [VERIFY: finra_investor_options.txt (Out-of-the-Money)]. Why not the others: A applies the put test to a call; B uses closeness instead of equality between the stock and the strike; D counts the gap in the wrong direction, when a call has intrinsic value only with the stock above the strike.

<!-- calc: intrinsic_value kind=call strike=70 market=66 -> $0.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-moneyness -->

**Q12.** A call with a $45 strike trades at a premium of $7 while the stock is at $50. What is the call's intrinsic value per share?

A. $2.00
B. $5.00
C. $7.00
D. $12.00

### Answer key
**Q12: B** — Correct: a call's intrinsic value is the amount by which the stock exceeds the strike, 50 - 45 = 5.00 [VERIFY: finra_investor_options.txt (Intrinsic Value)]. Why not the others: A is the time value, the part of the premium above intrinsic value, 7 - 5 = 2; C is the whole premium, which also includes time value; D adds the premium to the intrinsic value, 5 + 7 = 12.

<!-- calc: intrinsic_value kind=call strike=45 market=50 -> $5.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-moneyness -->

**Q13.** A put with a $30 strike trades at a premium of $4.50 while the stock is at $27. How much of the premium is time value?

A. $1.50
B. $3.00
C. $4.50
D. $7.50

### Answer key
**Q13: A** — Correct: intrinsic value is 30 - 27 = 3.00, and time value is whatever the premium holds beyond that, 4.50 - 3.00 = 1.50 [VERIFY: finra_investor_options.txt (Time Value; Intrinsic Value)]. Why not the others: B is the intrinsic value, not the time value; C is the whole premium; D adds the intrinsic value to the premium instead of subtracting it, 4.50 + 3.00 = 7.50.

<!-- calc: intrinsic_value kind=put strike=30 market=27 -> $3.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-moneyness -->

**Q14.** A call and a put on the same stock both have a $25 strike, and the stock closes at exactly $25. How are the two options described?

A. The call is in the money and the put is out of the money
B. Both are at the money, with no intrinsic value
C. Both are in the money by the amount of their premiums
D. The put is in the money and the call is out of the money

### Answer key
**Q14: B** — Correct: an option is at the money when the stock price equals the strike, and neither option is then in the money by any amount [VERIFY: finra_investor_options.txt (At-the-Money; Intrinsic Value)]. Why not the others: A needs the stock above the strike, which it is not; C confuses the premium with intrinsic value; D needs the stock below the strike, which it is not.

<!-- calc: intrinsic_value kind=call strike=25 market=25 -> $0.00 -->
<!-- calc: intrinsic_value kind=put strike=25 market=25 -> $0.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-moneyness -->

**Q15.** Which put option is in the money?

A. A $40 strike put with the stock at $43
B. A $50 strike put with the stock at $46
C. A $35 strike put with the stock at $35
D. A $45 strike put with the stock at $49

### Answer key
**Q15: B** — Correct: a put is in the money when the stock trades below the strike, and this stock is $4 under its strike [VERIFY: finra_investor_options.txt (In-the-Money)]. Why not the others: A has the stock above the strike, which leaves a put out of the money; C is at the money, with no intrinsic value; D has the stock above the strike, which is the in-the-money test for a call.

<!-- calc: intrinsic_value kind=put strike=50 market=46 -> $4.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-moneyness -->

**Q16.** Which statement about an option's intrinsic value is accurate?

A. An out-of-the-money option has none, and it cannot fall below zero
B. It equals the full premium the option trades for
C. It grows as the option gets closer to its expiration
D. A call and a put with the same strike have the same amount

### Answer key
**Q16: A** — Correct: intrinsic value is the amount by which an option is in the money, so an out-of-the-money option has none [VERIFY: finra_investor_options.txt (Intrinsic Value; Out-of-the-Money)]. Why not the others: B leaves out time value, the part of the premium above intrinsic value; C describes the reverse of time decay, when intrinsic value depends on the stock price, not the calendar; D ignores that a stock price away from the strike puts only one of the two in the money.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-moneyness -->

**Q17.** A customer paid a premium of $6 for a call with a $50 strike. At expiration the stock is at $54. What is the customer's result per share?

A. $2 loss
B. $4 gain
C. $6 loss
D. $10 gain

### Answer key
**Q17: A** — Correct: the call is in the money by 54 - 50 = 4, but the customer paid 6, and 6 - 4 = 2, so the result is a $2 loss; a call buyer profits only above the breakeven of 50 + 6 = 56 [VERIFY: finra_investor_options.txt (In-the-Money: not profitable for the buyer until the difference is greater than the premium)]. Why not the others: B counts the intrinsic value as profit and forgets the premium paid; C treats the call as worthless, when it is in the money at expiration; D adds the premium to the intrinsic value instead of subtracting it.

<!-- calc: intrinsic_value kind=call strike=50 market=54 -> $4.00 -->
<!-- calc: option_breakeven kind=call strike=50 premium=6 -> $56.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-moneyness -->

## Breakeven, maximum gain and maximum loss (2.1.3) {#ch08-breakeven}

Every exam question about option profit and loss is a question about one of four positions held to expiration. Three numbers describe each one: where it breaks even, the most it can gain, and the most it can lose.

**Breakeven.** A call buyer makes money only if the stock rises above the strike by more than the premium paid, and a put buyer only if the stock falls below the strike by more than the premium. [VERIFY: finra_investor_options.txt (Buying and Selling: rises above or falls below the strike price by more than the premium paid)] So:

- Calls: breakeven = strike + premium.
- Puts: breakeven = strike - premium.

The buyer and the writer of the same contract share the same breakeven. One side's profit is the other side's loss.

**The limits.** FINRA states the two rules that anchor the table below: an option buyer's maximum loss is the premium paid, and an option writer's maximum profit is the premium received. [VERIFY: finra_investor_options.txt (premium paid is your maximum loss; premium you receive is your maximum profit)] The other two limits follow from how far a stock can move:

- A stock has no upper limit on its price. The writer of an uncovered call can therefore lose without limit, in theory, and the call buyer's gain has no ceiling. [VERIFY: finra_investor_options.txt (Uncovered Call)]
- A stock cannot fall below zero. The most a put can be worth is the full strike, which is why FINRA describes the uncovered put writer's maximum loss as the strike price. [VERIFY: finra_investor_options.txt (Uncovered Put)] After the premium the writer kept, the net worst case is the strike minus the premium, and the put buyer's maximum gain is the same figure. This book, like Figure F7, states that net figure.

| Position | Breakeven | Maximum gain | Maximum loss |
|---|---|---|---|
| Long call | Strike + premium | Unlimited | Premium |
| Short call (uncovered) | Strike + premium | Premium | Unlimited |
| Long put | Strike - premium | (Strike - premium) x 100 | Premium |
| Short put (uncovered) | Strike - premium | Premium | (Strike - premium) x 100 |

Dollar amounts are per contract: multiply a per-share figure by 100, and then by the number of contracts.

Figure F7 draws all four positions with the same contract: a $50 strike, a $3 premium and one contract held to expiration.

![Figure F7. Profit and loss at expiration for the four basic option positions, with breakeven, maximum gain and maximum loss.](../figures/src/f07-option-payoffs.svg "Figure F7"){width=6.5in}

*Figure: original illustration by the author.*

**Worked example (calls).** For the long call, the breakeven is 50 + 3 = 53 dollars. The buyer's maximum loss is the premium, 3 x 100 = 300 dollars, and the maximum gain is unlimited. The writer of that call has the mirror image: the same $53 breakeven, a maximum gain of $300, and a maximum loss that is unlimited.

<!-- calc: option_breakeven kind=call strike=50 premium=3 -> $53.00 -->
<!-- calc: option_max_loss kind=call position=long strike=50 premium=3 -> $300.00 -->
<!-- calc: option_max_gain kind=call position=long strike=50 premium=3 -> unlimited -->
<!-- calc: option_max_gain kind=call position=short strike=50 premium=3 -> $300.00 -->
<!-- calc: option_max_loss kind=call position=short strike=50 premium=3 -> unlimited -->

**Worked example (puts).** For the long put, the breakeven is 50 - 3 = 47 dollars. If the stock fell to zero, the holder could sell at $50 a share having paid $3, so the maximum gain is 47 x 100 = 4,700 dollars; the maximum loss is the $300 premium. The writer of that put breaks even at $47 too, can make at most $300, and can lose at most $4,700.

<!-- calc: option_breakeven kind=put strike=50 premium=3 -> $47.00 -->
<!-- calc: option_max_gain kind=put position=long strike=50 premium=3 -> $4,700.00 -->
<!-- calc: option_max_loss kind=put position=long strike=50 premium=3 -> $300.00 -->
<!-- calc: option_max_gain kind=put position=short strike=50 premium=3 -> $300.00 -->
<!-- calc: option_max_loss kind=put position=short strike=50 premium=3 -> $4,700.00 -->

Two shortcuts carry most of these questions. For a buyer, the maximum loss is the premium. For a writer, the maximum gain is the premium. The only position with no limit on its loss is the uncovered call writer.

### Practice set: breakeven, gain and loss (Q18-Q31)

**Q18.** An investor buys a call with a $65 strike for a premium of $4. What is the investor's breakeven price at expiration?

A. $61.00
B. $65.00
C. $69.00
D. $73.00

### Answer key
**Q18: C** — Correct: a call buyer breaks even when the stock rises above the strike by the premium paid, 65 + 4 = 69.00 [VERIFY: finra_investor_options.txt (Buying and Selling: rises above the strike price by more than the premium paid)]. Why not the others: A subtracts the premium, which is the breakeven method for a put; B ignores the premium the buyer must recover; D adds the premium twice, 65 + 4 + 4 = 73.

<!-- calc: option_breakeven kind=call strike=65 premium=4 -> $69.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q19.** An investor buys a put with a $40 strike for a premium of $2.50 when the stock trades at $38. What is the investor's breakeven price at expiration?

A. $35.50
B. $37.50
C. $40.00
D. $42.50

### Answer key
**Q19: B** — Correct: a put buyer breaks even when the stock falls below the strike by the premium paid, 40 - 2.50 = 37.50 [VERIFY: finra_investor_options.txt (Buying and Selling: falls below the strike price by more than the premium paid)]. Why not the others: A starts from the current stock price instead of the strike, 38 - 2.50 = 35.50; C ignores the premium the buyer must recover; D adds the premium, which is the method for a call.

<!-- calc: option_breakeven kind=put strike=40 premium=2.50 -> $37.50 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q20.** A customer buys 2 call contracts with an $80 strike at a premium of $3.20. What is the customer's maximum loss?

A. $320
B. $640
C. $8,000
D. Unlimited

### Answer key
**Q20: B** — Correct: a buyer can lose no more than the premium paid, 3.20 x 100 = 320 per contract, and 320 x 2 = 640 [VERIFY: finra_investor_options.txt (premium paid is your maximum loss)]. Why not the others: A counts one contract instead of two; C is the cost of exercising one contract, 80 x 100 = 8,000, which a buyer is never forced to pay; D is the risk of writing an uncovered call, not of buying one.

<!-- calc: option_max_loss kind=call position=long strike=80 premium=3.20 contracts=2 -> $640.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q21.** An investor buys one call with a $25 strike for a premium of $1.75. What is the investor's maximum gain?

A. $175
B. $2,325
C. $2,675
D. Unlimited

### Answer key
**Q21: D** — Correct: the buyer's gain mirrors the uncovered writer's loss, which FINRA describes as theoretically unlimited because a stock's price has no ceiling [VERIFY: finra_investor_options.txt (Uncovered Call)]. Why not the others: A is the premium, 1.75 x 100 = 175, which is the buyer's maximum loss; B applies the long put's maximum gain, the strike less the premium times 100, to a call; C multiplies the breakeven, 25 + 1.75 = 26.75, by 100 as if the stock could not rise past it.

<!-- calc: option_max_gain kind=call position=long strike=25 premium=1.75 -> unlimited -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q22.** An investor buys one put with a $30 strike for a premium of $2. What is the investor's maximum gain?

A. $200
B. $2,800
C. $3,000
D. Unlimited

### Answer key
**Q22: B** — Correct: a put is worth the most if the stock falls to zero; the holder could then sell at 30 having paid 2, so 30 - 2 = 28 and 28 x 100 = 2,800 [VERIFY: finra_investor_options.txt (Puts; Uncovered Put)]. Why not the others: A is the premium, the buyer's maximum loss; C uses the full strike and forgets the premium already paid; D describes a long call, when a stock cannot fall below zero and so a put's gain has a ceiling.

<!-- calc: option_max_gain kind=put position=long strike=30 premium=2 -> $2,800.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q23.** An investor writes one uncovered call with a $55 strike and receives a premium of $3.40. What is the investor's maximum gain?

A. $340
B. $5,160
C. $5,840
D. Unlimited

### Answer key
**Q23: A** — Correct: a writer's profit is capped at the premium received, 3.40 x 100 = 340 [VERIFY: finra_investor_options.txt (premium you receive is your maximum profit)]. Why not the others: B applies the put formula, the strike less the premium times 100, to a call writer; C multiplies the breakeven by 100, which is a price level, not a gain; D is the uncovered call writer's maximum loss, not the gain.

<!-- calc: option_max_gain kind=call position=short strike=55 premium=3.40 -> $340.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q24.** A customer writes one uncovered call with a $90 strike for a premium of $5. What is the customer's maximum loss?

A. $500
B. $8,500
C. $9,500
D. Unlimited

### Answer key
**Q24: D** — Correct: if assigned, the writer must deliver shares bought at whatever the market price has reached, and because a stock's price has no ceiling FINRA describes the loss as theoretically unlimited [VERIFY: finra_investor_options.txt (Uncovered Call)]. Why not the others: A is the premium, 5 x 100 = 500, which is the writer's maximum gain; B applies the uncovered put writer's formula to a call; C treats the breakeven, 90 + 5 = 95, times 100 as if it capped the stock's price.

<!-- calc: option_max_loss kind=call position=short strike=90 premium=5 -> unlimited -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q25.** A customer writes one uncovered put with a $45 strike for a premium of $3. Counting the premium received, what is the customer's maximum loss?

A. $300
B. $4,200
C. $4,800
D. Unlimited

### Answer key
**Q25: B** — Correct: the worst case is a stock that falls to zero: the writer must buy at 45 but keeps 3, so 45 - 3 = 42 and 42 x 100 = 4,200 [VERIFY: finra_investor_options.txt (Uncovered Put)]. Why not the others: A is the premium, the writer's maximum gain; C adds the premium instead of subtracting it; D is the uncovered call's risk, when a put writer's loss stops once the stock reaches zero.

<!-- calc: option_max_loss kind=put position=short strike=45 premium=3 -> $4,200.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q26.** Each of the four basic option positions uses a $40 strike and a $2 premium. Which two positions have the same breakeven price at expiration?

A. The long call and the short call (both at $42)
B. The long call and the long put (both at $40)
C. The short call and the short put (both at $38)
D. The long put and the short call (both at $42)

### Answer key
**Q26: A** — Correct: a buyer and a writer of the same contract share one breakeven, and for a call it is 40 + 2 = 42 [VERIFY: finra_investor_options.txt (Buying and Selling: rises above the strike price by more than the premium paid)]. Why not the others: B uses the strike as the breakeven and ignores the premium; C applies the put method to the call writer, whose breakeven is the strike plus the premium; D pairs a put, whose breakeven is the strike minus the premium, with a call.

<!-- calc: option_breakeven kind=call strike=40 premium=2 -> $42.00 -->
<!-- calc: option_breakeven kind=put strike=40 premium=2 -> $38.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q27.** A customer writes 3 uncovered puts with a $60 strike, receiving a premium of $2.25 on each. What is the customer's maximum gain?

A. $225
B. $675
C. $17,325
D. Unlimited

### Answer key
**Q27: B** — Correct: a writer's profit is limited to the premium received, 2.25 x 100 = 225 per contract, and 225 x 3 = 675 [VERIFY: finra_investor_options.txt (premium you receive is your maximum profit)]. Why not the others: A counts only one of the three contracts; C is the writer's maximum loss on the three contracts, the strike less the premium times 300; D has no basis, since a writer's profit cannot exceed the premium.

<!-- calc: option_max_gain kind=put position=short strike=60 premium=2.25 contracts=3 -> $675.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q28.** A customer writes a call with a $20 strike for a premium of $1.50 while the stock is at $19. What is the customer's breakeven at expiration?

A. $18.50
B. $20.00
C. $20.50
D. $21.50

### Answer key
**Q28: D** — Correct: the writer of a call shares the buyer's breakeven, the strike plus the premium, 20 + 1.50 = 21.50; above that price the writer starts to lose money [VERIFY: finra_investor_options.txt (Buying and Selling: rises above the strike price by more than the premium paid)]. Why not the others: A subtracts the premium, which is the method for a put; B ignores the premium the writer received; C starts from the current stock price, 19 + 1.50 = 20.50.

<!-- calc: option_breakeven kind=call strike=20 premium=1.50 -> $21.50 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q29.** An investor writes a put with a $75 strike for a premium of $4.25 while the stock trades at $73. What is the investor's breakeven at expiration?

A. $68.75
B. $70.75
C. $75.00
D. $79.25

### Answer key
**Q29: B** — Correct: a put writer breaks even at the strike minus the premium, 75 - 4.25 = 70.75, the same point as the put's buyer [VERIFY: finra_investor_options.txt (Buying and Selling: falls below the strike price by more than the premium paid)]. Why not the others: A starts from the current stock price, 73 - 4.25 = 68.75; C ignores the premium; D adds the premium, which is the method for a call.

<!-- calc: option_breakeven kind=put strike=75 premium=4.25 -> $70.75 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q30.** Which of the four basic option positions exposes an investor to a loss with no theoretical limit?

A. Buying a call on the stock
B. Buying a put on the stock
C. Writing a put without being short the stock
D. Writing a call without owning the stock

### Answer key
**Q30: D** — Correct: the writer of an uncovered call may have to buy shares at any price to deliver them at the strike, so FINRA describes the maximum loss as theoretically unlimited [VERIFY: finra_investor_options.txt (Uncovered Call)]. Why not the others: A risks only the premium paid; B also risks only the premium paid; C has a large but finite loss, since the stock cannot fall below zero.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

**Q31.** An investor buys one put with a $15 strike for a premium of $0.80. At expiration the stock is at $11, and the investor closes the put for its intrinsic value. What is the investor's profit?

A. $320
B. $400
C. $480
D. $1,420

### Answer key
**Q31: A** — Correct: the put is worth 15 - 11 = 4 per share, the investor paid 0.80, so 4 - 0.80 = 3.20 per share, and 3.20 x 100 = 320 [VERIFY: finra_investor_options.txt (Intrinsic Value; premium paid is your maximum loss)]. Why not the others: B counts the intrinsic value as profit without subtracting the premium; C adds the premium instead of subtracting it; D multiplies the breakeven, 15 - 0.80 = 14.20, by 100, which is the put's gain only if the stock fell to zero.

<!-- calc: intrinsic_value kind=put strike=15 market=11 -> $4.00 -->
<!-- calc: option_breakeven kind=put strike=15 premium=0.80 -> $14.20 -->

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-breakeven -->

## Covered and uncovered positions (2.1.3) {#ch08-covered}

Whether a written option is covered depends on what else the writer holds.

- **Covered call.** The writer owns the underlying stock. The premium is income, and the risk is giving up the stock's gains above the strike, because the shares will be called away at the strike if the call is exercised. [VERIFY: finra_investor_options.txt (Covered Call)] FINRA's options rule also counts a short call as covered in a few other cases, such as when the same account holds a long call on the same stock with an equal or lower strike. [VERIFY: finra_rule_2360.txt (a)(10)]
- **Uncovered (naked) call.** The writer does not own the stock. If assigned, the writer must buy the shares in the market at whatever price they have reached and deliver them at the strike, so the possible loss has no ceiling. [VERIFY: finra_investor_options.txt (Uncovered Call)]
- **Covered put.** The writer is short the underlying stock. The premium is income, but if the stock falls the writer can be assigned and must buy shares at the strike, giving up the gain the short position would otherwise have made. [VERIFY: finra_investor_options.txt (Covered Put)]
- **Uncovered (naked) put.** The writer is not short the stock. If assigned, the writer must buy the shares at the strike however low the market price has gone. [VERIFY: finra_investor_options.txt (Uncovered Put)]

A covered call does little for the shares on the way down. If the stock falls, the writer still owns it and bears the loss; the premium kept offsets only part of the drop. Protection against a fall comes from owning a put, not from writing a call.

Because uncovered writing carries the largest risks, firms set separate standards for approving it, as the last section of this chapter explains.

### Practice set: covered and uncovered (Q32-Q36)

**Q32.** An investor owns enough shares of a stock to deliver on every call she writes on it. How are those short calls described?

A. Covered calls
B. Uncovered (naked) calls
C. Covered puts
D. Long calls

### Answer key
**Q32: A** — Correct: a call written while the writer owns the underlying stock is a covered call [VERIFY: finra_investor_options.txt (Covered Call); finra_rule_2360.txt (a)(10)]. Why not the others: B describes calls written without owning the stock; C pairs a short put with a short stock position, not with owned shares; D describes buying calls, while this investor wrote them.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-covered -->

**Q33.** What does an investor accept in exchange for the premium when writing a covered call?

A. An unlimited loss if the stock rises sharply
B. Losing the right to receive dividends on the shares while the call is open
C. Giving up the stock's gains above the strike if the call is assigned
D. A duty to buy more shares if the stock falls below the strike

### Answer key
**Q33: C** — Correct: covered call writing earns premium income at the risk of losing the shares' upside, because they must be sold at the strike if the call is exercised [VERIFY: finra_investor_options.txt (Covered Call)]. Why not the others: A describes an uncovered call, when the owned shares can be delivered on assignment; B invents a forfeit, when the investor still owns the shares until assignment; D is the obligation of a put writer, not a call writer.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-covered -->

**Q34.** Under FINRA's investor guidance, which position is a covered put?

A. Writing a put while owning the underlying stock
B. Buying a put while owning the underlying stock
C. Writing a put while short the underlying stock
D. Writing a call while short the underlying stock

### Answer key
**Q34: C** — Correct: a covered put is a put written by an investor who is short the underlying stock [VERIFY: finra_investor_options.txt (Covered Put)]. Why not the others: A pairs the put with a long stock position, which adds to the loss if the stock falls; B is a protective put, a hedge that is bought rather than written; D is a short call against a short stock position, which leaves the investor exposed if the stock rises.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-covered -->

**Q35.** Why must a customer who writes uncovered puts be able to pay for the underlying shares?

A. The customer must buy the shares as soon as the put is written
B. Assignment would force a purchase at the strike, even after a steep drop
C. The OCC makes every put writer buy the shares on the expiration date
D. If assigned, the customer must deliver shares the customer does not own

### Answer key
**Q35: B** — Correct: an assigned uncovered put writer must buy the shares at the strike however far the market price has fallen [VERIFY: finra_investor_options.txt (Uncovered Put)]. Why not the others: A treats writing the put as a stock purchase, when the duty arises only on assignment; C makes a purchase automatic for all writers, when only an assigned put writer must buy; D describes the uncovered call writer's position.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-covered -->

**Q36.** An investor who owns a stock writes a covered call on it. The stock then falls sharply, and the call expires unexercised. Which describes the investor's position?

A. The loss on the shares is reduced only by the premium received
B. The OCC reimburses the call writer for the stock's decline
C. The call's strike price sets a floor under the value of the shares
D. The loss is unlimited because a call was written against the shares

### Answer key
**Q36: A** — Correct: a written call protects nothing on the way down; the investor keeps the premium, which offsets only part of the drop in the shares [VERIFY: finra_investor_options.txt (Covered Call; premium you receive is your maximum profit)]. Why not the others: B gives the clearing corporation a role in covering market losses, which it does not play; C describes the protection of a long put, which a short call does not give; D confuses a covered call with an uncovered one, and a falling price hurts the shares, not the short call.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-covered -->

## Exercise style, underlying and settlement (2.1.3) {#ch08-styles}

**American or European.** The style decides when a holder may exercise:

- An **American-style** option may be exercised at any time from purchase until the expiration date. U.S. equity options are American style. [VERIFY: finra_investor_options.txt (American-Style Contract; Equity Options)]
- A **European-style** option may be exercised only during a period on its expiration date. Some U.S. index options are European style. [VERIFY: finra_investor_options.txt (European-Style Contract)]

The labels name an exercise style, not a location: plenty of options listed in the United States are European style.

**Equity or index.** The underlying decides what changes hands on exercise:

| | Equity options | Index options |
|---|---|---|
| Underlying | Shares of a stock or ETF | The value of an index |
| On exercise | Shares are bought or sold at the strike | A cash payment is made |
| Usual style | American | Generally European |

[VERIFY: finra_investor_options.txt (Equity Options; Index Options)]

An index call does not deliver the stocks in the index. FINRA's options rule defines an index call as a right to receive a dollar equivalent of the index, and FINRA's investor guidance describes index options as cash-settled. [VERIFY: finra_rule_2360.txt (a)(2); finra_investor_options.txt (Index Options)] An option on an exchange-traded fund that tracks an index is an equity option, settled in fund shares, even though it follows the same index.

### Practice set: style and settlement (Q37-Q40)

**Q37.** A customer holds an American-style equity call. When may the customer exercise it?

A. Only during a set period on the expiration date
B. Only after the stock has risen above the breakeven
C. At any time from purchase until the expiration date
D. Only on dates the writer agrees to in advance

### Answer key
**Q37: C** — Correct: an American-style contract may be exercised at any time between purchase and expiration, and U.S. equity options are American style [VERIFY: finra_investor_options.txt (American-Style Contract)]. Why not the others: A describes European-style exercise; B invents a price condition, when the holder may exercise whenever the contract allows; D gives the writer a say over exercise, which belongs to the holder.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-styles -->

**Q38.** Which statement describes a European-style option?

A. It can be exercised on any business day before it expires
B. It is traded only on exchanges outside the United States
C. It settles by delivering shares of a foreign company's stock
D. It can be exercised only during a period on its expiration date

### Answer key
**Q38: D** — Correct: European style limits exercise to a period on the expiration date, and some U.S. index options use it [VERIFY: finra_investor_options.txt (European-Style Contract)]. Why not the others: A describes American-style exercise; B reads the label as a place, when it names an exercise style that some U.S. index options use; C confuses exercise style with what is delivered on exercise.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-styles -->

**Q39.** A customer exercises an in-the-money call on a broad stock index. What does the customer receive?

A. Shares of every stock in the index
B. Shares of a fund that tracks the index
C. A new option on the index at a lower strike
D. A cash payment based on the value of the index

### Answer key
**Q39: D** — Correct: index options are cash-settled, so exercise produces a cash payment rather than delivery of securities [VERIFY: finra_investor_options.txt (Index Options); finra_rule_2360.txt (a)(2)]. Why not the others: A treats an index option like an equity option, which settles in shares; B describes exercising an option on an ETF, which is an equity option; C invents a roll, when exercise ends the contract.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-styles -->

**Q40.** How do standard equity options generally differ from broad index options?

A. Equity options settle in cash; index options deliver stock
B. Only index options may be exercised before expiration
C. Equity options deliver shares; index options settle in cash
D. Equity options are not cleared by the OCC, while index options are

### Answer key
**Q40: C** — Correct: exercising an equity option means buying or selling the underlying shares, while index options are cash-settled [VERIFY: finra_investor_options.txt (Equity Options; Index Options)]. Why not the others: A reverses the two settlement methods; B reverses the exercise styles, since U.S. equity options are the American-style ones; D denies OCC's role in listed equity options, which it issues as well.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-styles -->

## The ODD, the OCC and options accounts (2.1.3) {#ch08-odd-occ}

**The Options Clearing Corporation.** Listed options are issued by The Options Clearing Corporation (OCC). FINRA's options rule defines an OCC-issued call on common stock as the right to buy the shares from OCC, and an OCC-issued put as the right to sell them to OCC. [VERIFY: finra_rule_2360.txt (a)(2), (a)(28)] OCC is also the central counterparty for U.S. listed options and is registered with the SEC as a clearing agency. [VERIFY: fed_designated_fmus.txt] Because OCC stands between every holder and every writer, a holder never has to find, or rely on, the investor who wrote the contract. Chapter 2 places OCC among the market's clearing agencies in [Depositories and clearing corporations](#ch02-clearing).

Listed options are **standardized**: their expiration dates and strike prices are limited to set terms, which is what lets one holder's contract offset another writer's. [VERIFY: ecfr_17cfr240_9b_1.txt (a)(4)]

**The options disclosure document (ODD).** Its title is *Characteristics and Risks of Standardized Options*. It is prepared by the options markets and filed with the SEC under SEC Rule 9b-1, and it explains how buying, writing and exercising work, the risks, costs and margin, the tax treatment, and who issues the options. [VERIFY: ecfr_17cfr240_9b_1.txt (a)(3); finra_rule_2360.txt (a)(12)] Two timing rules matter:

- Under FINRA Rule 2360, a firm must deliver the current ODD to a customer at or before the time the customer's account is approved for trading OCC-issued options. [VERIFY: finra_rule_2360.txt (b)(11)(A)(i)]
- Under SEC Rule 9b-1, a firm may not accept a customer's options order, or approve the account for options, until it has furnished the document. [VERIFY: ecfr_17cfr240_9b_1.txt (d)(1)]

When the ODD is amended, a customer who already has it receives the amendment no later than the confirmation of a trade in the options it affects. [VERIFY: finra_rule_2360.txt (b)(11)(A)(i)]

**Approving an options account.** Options trading needs specific approval from the firm, often granted at levels, because some strategies carry far more risk than others. [VERIFY: finra_investor_options.txt (approval for a specific level of options trading)] Before approving, the firm gathers the essential facts about the customer, including financial situation and investment objectives, and a branch office manager or a Registered Options Principal approves or disapproves the account in writing. [VERIFY: finra_rule_2360.txt (b)(16)(B)] Uncovered writing gets stricter treatment: the firm sets specific approval standards and minimum net equity requirements, and a customer approved for it receives a special written statement describing those risks at or before the first uncovered short option. [VERIFY: finra_rule_2360.txt (b)(16)(E)] Chapter 13 covers how an options account is opened and supervised, including the customer's signed options agreement.

### Practice set: the ODD, the OCC and accounts (Q41-Q45)

**Q41.** Under FINRA's options rule, when must a firm deliver the options disclosure document to a new options customer?

A. With the confirmation of the customer's first options trade
B. Only if the customer asks for a copy in writing
C. Before the customer's first uncovered write, and not otherwise
D. At or before the time the account is approved for options trading

### Answer key
**Q41: D** — Correct: the current ODD must be delivered at or before approval of the account for trading OCC-issued options, and SEC Rule 9b-1 bars accepting an options order or approving the account until it has been furnished [VERIFY: finra_rule_2360.txt (b)(11)(A)(i); ecfr_17cfr240_9b_1.txt (d)(1)]. Why not the others: A is too late, since the document must be furnished before the account is approved; B makes delivery optional, when the rule requires it; C describes the special statement for uncovered writers.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-odd-occ -->

**Q42.** A firm is opening an options account for a customer. Which document must the customer receive about the risks of standardized options?

A. The exchange's daily list of option prices
B. A prospectus for each stock that underlies the options
C. Characteristics and Risks of Standardized Options
D. The firm's Form CRS relationship summary

### Answer key
**Q42: C** — Correct: the options disclosure document, titled Characteristics and Risks of Standardized Options, must be furnished to options customers [VERIFY: finra_rule_2360.txt (b)(11)(A)(i); finra_investor_options.txt (Characteristics and Risks of Standardized Options)]. Why not the others: A lists quotes, not the risks of trading; B confuses the issuer of the stock with the issuer of the options; D is a separate disclosure about the firm's services, not the options risk document.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-odd-occ -->

**Q43.** Under FINRA's options rule, when the holder of a listed call on common stock exercises it, from whom does the holder have the right to buy the shares?

A. The investor who originally wrote the call
B. The exchange where the call was bought
C. The Options Clearing Corporation
D. The company that issued the underlying stock

### Answer key
**Q43: C** — Correct: FINRA's rule defines an OCC-issued call on common stock as the right to buy the shares from OCC, which also acts as the central counterparty for listed options [VERIFY: finra_rule_2360.txt (a)(2); fed_designated_fmus.txt]. Why not the others: A assumes a direct link between holder and writer, which OCC removes; B is the marketplace for the trade, not a party to the contract; D confuses the issuer of the stock with the issuer of the option.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-odd-occ -->

**Q44.** Before a customer may place a first options order, which step must the firm complete?

A. Register the customer directly with the OCC as an approved options holder
B. Have the customer pass a FINRA qualification exam on options
C. Obtain the exchange's written consent for each options class the customer trades
D. Approve the account for options after learning the customer's finances

### Answer key
**Q44: D** — Correct: a firm may not accept an options order until it has furnished the ODD and approved the account, after due diligence on the customer's financial situation and investment objectives [VERIFY: finra_rule_2360.txt (b)(16)(A), (b)(16)(B)]. Why not the others: A invents a customer registration with the clearing corporation; B applies a registered person's exam requirement to a customer; C invents an exchange approval, when the firm itself approves the account.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-odd-occ -->

**Q45.** A firm approves a customer's account for writing uncovered options. What must the customer receive at or before the first uncovered short option?

A. A refund of any premiums received on earlier covered writes
B. A second copy of the prospectus of each underlying stock
C. A special written statement describing the risks of uncovered writing
D. A letter from the OCC accepting the customer as a writer

### Answer key
**Q45: C** — Correct: customers approved for uncovered writing must receive a special written statement on its risks at or before their first uncovered short option [VERIFY: finra_rule_2360.txt (b)(16)(E)(v); finra_rule_2360.txt (b)(11)(A)(ii)]. Why not the others: A invents a refund that has nothing to do with account approval; B confuses stock prospectuses with options disclosure; D gives the clearing corporation an approval role that belongs to the firm.

<!-- TAG: s2 | OUTLINE: 2.1.3 | TEACH: ch08-odd-occ -->
