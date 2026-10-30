<!-- drafting-notes
Chapter 5, SIE Task 7 (2026-10-13). Outline 2.1.1 (equity securities), section s2, 40 items.
Every VERIFY names a file in tools/refcache/ (fetched 2026-10-13). Written fresh:
no outline wording beyond short headings, no rule text copied, no person names,
no fictional issuer names (generic roles only). Figure F4 (order of liquidation)
is placed here; the SVG is drawn by Task 4 (figures/src/f04-liquidation-order.svg).
Rule 144 has one owner, Ch3 (controller ruling 2026-10-13): Ch5 prints only a
one-sentence pointer and no Rule 144 figures, and no Ch5 item keys on it.
Issuer EDGAR filings cited here are feature-definition sources only; issuers are
never named in print.
-->

# Chapter 5: Equity Securities

This chapter covers outline topic 2.1.1: the securities that make you a part owner of a company, and the securities that give you a way to become one. That means common stock, preferred stock, rights, warrants and American Depositary Receipts, plus the ideas the exam attaches to them: what ownership protects you from, who gets a vote, who is paid first when a company fails, and how a convertible is valued. Section 2 of the exam carries more weight than any other section, and equity is where most of its vocabulary starts. Two short calculations live here, dividend yield and conversion parity; each is worked once in the text before you practice it.

## Common stock: what an owner holds (2.1.1) {#ch05-common}

A share of stock is a slice of ownership in a corporation. Owning it makes you a part owner of the company, which is why stock is also called equity. [VERIFY: investor_gov_stocks.txt (What are stocks?)] Every publicly traded company issues common stock. [VERIFY: finra_investor_stocks.txt (Common Stock)]

A common stockholder can gain in two ways: the share price can rise, and the company can pay dividends out of its earnings. [VERIFY: investor_gov_stocks.txt (capital appreciation; dividend payments)] Neither is promised. The board of directors decides whether to pay a dividend on common stock at all, and it can lower the amount or stop paying one. [VERIFY: finra_investor_stocks.txt (Common Stock)] A dividend is not a debt the company owes you until the board declares it.

Ownership also caps your risk. If the company fails, your shares can become worthless, and you can lose everything you paid for them. [VERIFY: finra_investor_bankruptcy_shareholders.txt (loss of your entire investment)] Your loss is generally described as stopping there: the company's creditors look to the company's assets, not to its stockholders personally. That idea is usually called **limited liability**.

Not every common share is the same. Some companies issue two or more classes, usually labeled with letters, that differ in price, dividend policy or voting power. In a common dual-class design, one class trades publicly while the other, held by founders or management, does not trade and carries extra votes per share. That lets a small group control the outcome of shareholder votes while owning less than half the shares. [VERIFY: finra_investor_stocks.txt (Classes of Stock)]

Some stock cannot be sold freely at all: shares held by company insiders and shares bought in private sales face resale limits, which Chapter 3 covers in [Rule 144 and Rule 144A at a glance](#ch03-rule-144).

<!-- FACT-CHECK CLOSED (c) hedged: limited liability printed as a general description ("generally described", "usually called"); the cached sources support only the loss of the whole investment (finra_investor_bankruptcy_shareholders.txt); no item keys on it (Q1 retargeted in the Ch5 fix round). -->

### Practice set: common stock (Q1-Q3)

**Q1.** Which statement is true of every publicly traded company?

A. It pays a dividend on its common stock each year
B. It has issued preferred stock
C. It has more than one class of common stock
D. It has issued common stock

### Answer key
**Q1: D** — Correct: common stock is issued by every company whose shares trade publicly; preferred stock and extra share classes are optional [VERIFY: finra_investor_stocks.txt (Common Stock)]. Why not the others: A treats the common dividend as required, when the company may pay none; B describes something only some companies also issue; C describes the dual-class design that only certain companies use.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-common -->

**Q2.** Which statement about dividends on common stock is accurate?

A. Once one has been paid, it may not be cut without a shareholder vote
B. The board may pay, reduce or stop them
C. They must stay at the rate set when the stock was issued, like a bond's coupon
D. They are paid before any dividend on the same company's preferred stock

### Answer key
**Q2: B** — Correct: a company does not have to pay a common dividend, and if it does, the amount is not assured; the board can cut it or eliminate it [VERIFY: finra_investor_stocks.txt (Common Stock)]. Why not the others: A invents a shareholder vote, when the board alone can cut or eliminate the dividend; C describes a fixed rate set at issue, which is how preferred stock works, not common; D reverses the order, because preferred dividends are paid before common dividends.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-common -->

**Q3.** An issuer has two classes of common stock. Its Class B shares are held by the founders, do not trade, and carry ten votes each. What does this structure make possible?

A. The founders can control votes while owning a minority of shares
B. Class B holders are paid ahead of the issuer's bondholders in a liquidation
C. The public Class A holders give up any right to receive dividends
D. The issuer no longer has to file periodic reports with the SEC

### Answer key
**Q3: A** — Correct: when one class carries extra votes per share, its holders can own less than half of the shares and still decide shareholder votes [VERIFY: finra_investor_stocks.txt (Classes of Stock)]. Why not the others: B confuses voting power with liquidation priority, where every stockholder still ranks behind creditors; C overstates the difference, since classes may differ in dividend policy but a second class does not strip the first of dividends; D mixes share classes with reporting duties, which follow the company's public status, not its voting design.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-common -->

## Voting rights (2.1.1) {#ch05-voting}

Common stock normally comes with the right to vote at shareholder meetings, most visibly to elect the board of directors. [VERIFY: investor_gov_stocks.txt (Common stock entitles owners to vote); investor_gov_cumulative_voting.txt (votes for nominees for the board of directors)] The usual starting point is one vote per share for each matter or seat. You can also vote by proxy instead of attending; Chapter 12 covers proxies.

When several board seats are filled at once, the company's rules decide how you may spread your votes. Your vote total is simple: the number of shares you own times the number of seats being filled. What differs is where you may place those votes. [VERIFY: investor_gov_cumulative_voting.txt]

- **Statutory (regular) voting.** You may cast up to one vote per share for each nominee, and no more than that for any one of them.
- **Cumulative voting.** You may pile your whole total on a single nominee or divide it any way you like. Because a smaller holder can concentrate votes on one candidate, cumulative voting makes it easier for minority holders to win a board seat. [VERIFY: investor_gov_cumulative_voting.txt]

A company's SEC filings describe which system its shares use, including how a staggered board interacts with cumulative voting where that system applies. [VERIFY: ecfr_17cfr229_202.txt (a)(1) voting rights; classification of the board]

**Worked example.** You own 400 shares, and three director seats are open. Your total is 400 x 3 = 1,200 votes. Under statutory voting, no nominee can receive more than 400 of your votes. Under cumulative voting, you could give all 1,200 to one nominee.

Preferred stock usually has no vote. [VERIFY: investor_gov_stocks.txt (Preferred stockholders usually don't have voting rights)]

### Practice set: voting (Q4-Q7)

**Q4.** A shareholder owns 600 shares. Three directors are being elected, and the company uses statutory voting. Which describes how the shareholder may vote?

A. 1,800 votes for one nominee, or any split of 1,800 votes
B. 200 votes for each nominee, and no more
C. Up to 600 votes for each of the three nominees
D. 600 votes in all, spread across the nominees

### Answer key
**Q4: C** — Correct: statutory voting allows one vote per share for each seat, so the shareholder may give each nominee up to 600 x 1 = 600 votes [VERIFY: investor_gov_cumulative_voting.txt]. Why not the others: A is cumulative voting, which lets the full 600 x 3 = 1,800 votes go to one nominee; B divides the shares among the seats, which neither system requires; D caps the whole ballot at the share count, when each seat gets its own vote per share.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-voting -->

**Q5.** Which shareholder gains the most from a company's use of cumulative voting?

A. A majority holder who wants to fill every open board seat
B. A minority holder who wants to elect one director
C. A holder who plans to vote by proxy rather than in person
D. A holder of preferred stock that carries no vote

### Answer key
**Q5: B** — Correct: cumulative voting lets a holder stack all votes on a single nominee, which strengthens a minority holder's ability to win one seat [VERIFY: investor_gov_cumulative_voting.txt]. Why not the others: A already controls every seat under statutory voting, so cumulative voting works against that holder, not for them; C confuses how a vote is delivered with how it may be allocated; D has no votes to allocate under either system.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-voting -->

**Q6.** A holder of 250 shares votes in an election for four board seats. The company uses cumulative voting. Which allocation is permitted?

A. All 1,000 votes for a single nominee
B. 1,000 votes for each of the four nominees
C. No more than 250 votes for any one nominee
D. 250 votes for one nominee, with the other 750 forfeited

### Answer key
**Q6: A** — Correct: the holder's total is 250 x 4 = 1,000 votes, and cumulative voting allows all of them to go to one nominee [VERIFY: investor_gov_cumulative_voting.txt]. Why not the others: B multiplies the total again and casts four times the votes the holder owns; C is the statutory cap, which cumulative voting removes; D wrongly says unused votes are lost when the holder may place them on other nominees.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-voting -->

**Q7.** An investor wants a say in electing an issuer's board of directors. Which holding normally gives that right?

A. A warrant to buy the issuer's common stock
B. A bond issued by the issuer
C. The issuer's common stock
D. The issuer's nonconvertible preferred stock

### Answer key
**Q7: C** — Correct: common stock entitles its owners to vote at shareholder meetings, including in director elections [VERIFY: investor_gov_stocks.txt (Common stock entitles owners to vote)]. Why not the others: A is only a privilege to buy shares later, and the holder has no vote until exercising it; B makes the investor a lender, not an owner; D usually carries no voting rights.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-voting -->

## Order of liquidation (2.1.1) {#ch05-liquidation}

When a company fails, two kinds of bankruptcy filing come up on the exam. In a **Chapter 7** filing the company stops operating, a court-appointed trustee sells its assets, and the money is paid out by seniority. In a **Chapter 11** filing the company may reorganize and keep running, although its business can still be sold. [VERIFY: finra_investor_bankruptcy_shareholders.txt (Chapter 7 vs. Chapter 11)]

Seniority works from the top down. Lenders come before owners, secured lenders before unsecured ones, and among owners, preferred before common. [VERIFY: finra_investor_bankruptcy_shareholders.txt (Who Gets Paid First); investor_gov_stocks.txt (bondholders paid first, then preferred)] Figure F4 shows the five tiers.

![Figure F4. Order of payment when a corporation is liquidated, from secured creditors down to common stockholders.](../figures/src/f04-liquidation-order.svg "Figure F4"){width=6.5in}

*Figure: original illustration by the author.*

1. Secured bondholders, who can look to the collateral pledged to them.
2. Unsecured bondholders (senior debentures).
3. Subordinated (junior) debentures, which wait until senior debt is satisfied. [VERIFY: sec_ib_corporate_bonds.txt (secured, senior unsecured, junior unsecured)]
4. Preferred stock.
5. Common stock, which collects only what remains, and that may be zero. [VERIFY: investor_gov_stocks.txt (common stockholders are the last in line)]

The figure is simplified (see its note); for the exam, the tier order is what matters: common stock is the **residual** claim, the last in line for both income and assets. [VERIFY: sec_ib_corporate_bonds.txt (other creditors may have equal or higher claims)]

### Practice set: liquidation (Q8-Q11)

**Q8.** An issuer is liquidated under Chapter 7. Which group is paid before its preferred stockholders?

A. Holders of the issuer's subordinated debentures
B. Holders of the issuer's common stock
C. Holders of its Class B common shares with extra votes
D. Holders of common shares bought in its last rights offering

### Answer key
**Q8: A** — Correct: subordinated debt ranks behind senior debt but is still debt, and every class of debt is paid before preferred stock [VERIFY: finra_investor_bankruptcy_shareholders.txt (Who Gets Paid First)]. Why not the others: B ranks last, behind preferred; C is still common stock, since extra votes do not move a class up the payment order; D is common stock too, however recently it was bought.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-liquidation -->

**Q9.** Which list puts these claims in the order they are paid in a liquidation, first to last?

A. Secured bonds, preferred stock, subordinated debentures, common stock
B. Preferred stock, secured bonds, subordinated debentures, common stock
C. Subordinated debentures, secured bonds, preferred stock, common stock
D. Secured bonds, subordinated debentures, preferred stock, common stock

### Answer key
**Q9: D** — Correct: secured debt comes first, junior debt follows the other debt, and preferred stock is paid before common stock [VERIFY: finra_investor_bankruptcy_shareholders.txt (Who Gets Paid First)]. Why not the others: A puts an equity claim ahead of a debt claim; B puts owners ahead of a secured lender; C puts junior debt ahead of debt that is backed by collateral.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-liquidation -->

**Q10.** Why is common stock called a residual claim on a company?

A. Its dividends are fixed when the shares are first issued
B. It ranks immediately behind secured debt in a liquidation
C. Its holders may claim specific assets pledged to them
D. Its holders are paid only from what is left over

### Answer key
**Q10: D** — Correct: common stockholders are last in line and collect only what remains once bondholders and preferred holders are paid, and that may be zero [VERIFY: investor_gov_stocks.txt (common stockholders are the last in line)]. Why not the others: A describes preferred stock's fixed dividend; B skips the unsecured debt, junior debt and preferred stock that rank between them; C describes a secured creditor's claim on collateral.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-liquidation -->

**Q11.** A company shuts down, and a trustee named by the court liquidates its property and pays creditors by rank. Which event is this?

A. A Chapter 11 reorganization
B. A Chapter 7 bankruptcy
C. A tender offer for the company's preferred stock
D. A voluntary delisting from a national exchange

### Answer key
**Q11: B** — Correct: in a Chapter 7 filing the company stops operating and a trustee sells its assets, paying out by seniority [VERIFY: finra_investor_bankruptcy_shareholders.txt (Chapter 7 vs. Chapter 11)]. Why not the others: A lets the company reorganize and keep operating; C is an offer to buy securities, not a court-run sale of assets; D removes a listing but does not wind up the business.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-liquidation -->

## Preferred stock and its features (2.1.1) {#ch05-preferred}

Preferred stock sits between bonds and common stock. It usually pays a fixed dividend, much like a bond's coupon, and that dividend is paid before any dividend on common stock. [VERIFY: finra_investor_stocks.txt (Preferred Stock)] It ranks ahead of common stock in a liquidation but behind the bondholders, and it usually carries no vote. [VERIFY: finra_investor_stocks.txt (Preferred Stock); investor_gov_stocks.txt (Preferred)] The price trade-off is the mirror of common stock: a straight preferred tends not to fall much when stocks slump, and it tends not to rise much when the common soars. [VERIFY: finra_investor_stocks.txt (Preferred Stock)]

The fixed dividend is typically stated as a rate on the share's par or liquidation amount. A $100-par preferred with a 6% rate pays 100 x 0.06 = 6 dollars a year per share. Because the payment is fixed, issuers themselves warn that higher market interest rates can push a preferred's market price down, since buyers then want a higher dividend yield. [VERIFY: sec_edgar_cumulative_preferred_424b5.txt (risk factor: market interest rates)] Chapter 6 shows the same seesaw for bonds.

An issuer's registration filings must say whether its preferred dividend is cumulative or noncumulative and whether the shares are convertible or redeemable. [VERIFY: ecfr_17cfr229_202.txt (Instruction: rate of dividends, whether cumulative or non-cumulative; convertible or redeemable)] Those are the features the exam tests:

| Feature | What it means for the holder |
|---|---|
| **Cumulative** | A skipped dividend is not lost. It builds up as an arrearage, and the arrearage plus the current preferred dividend must be paid before common stockholders receive anything. [VERIFY: sec_edgar_participating_preferred_cod.txt (Section 4, Certain Restrictions)] |
| **Noncumulative** | A skipped dividend is gone for good. |
| **Participating** | The dividend can rise with the common dividend. One issuer's terms, for example, pay the greater of a fixed amount or a set multiple of each dividend paid per common share. |
| **Callable (redeemable)** | The issuer may buy the shares back at a set call price, often after a stated date. |
| **Convertible** | The holder may exchange each share for a set number of common shares (see [Convertible securities and parity](#ch05-convertible)). |

Filings must also describe any limit on repurchasing or redeeming preferred shares while dividends are in arrears. [VERIFY: ecfr_17cfr229_202.txt (a)(3) arrearage in the payment of dividends]

Issuers' own filings show these features in use: a cumulative issue whose dividends accrue from issuance and whose holders are paid ahead of common holders in a liquidation, a noncumulative issue under which an undeclared dividend never accrues, and a participating issue whose dividend is the greater of a fixed amount or a multiple of the common dividend. [VERIFY: sec_edgar_cumulative_preferred_424b5.txt; sec_edgar_noncumulative_preferred_424b5.txt; sec_edgar_participating_preferred_cod.txt]

<!-- FACT-CHECK CLOSED (a) cleared: participating feature sourced to an issuer certificate of designations on EDGAR (sec_edgar_participating_preferred_cod.txt, dividend = greater of a fixed amount or 1,000x the common dividend per share); issuer not named in print. -->

**Why issuers call.** The redemption option belongs to the issuer, not the holder. Issuers say they may use it after market rates fall, leaving the holder to reinvest the cash at lower yields. [VERIFY: sec_edgar_cumulative_preferred_424b5.txt (optional redemption risk factor); sec_edgar_noncumulative_preferred_424b5.txt (not redeemable at the option of the holders)] Investor.gov gives the same reasoning for callable bonds, which is why callable issues are generally described as paying a higher rate to make up for that risk. [VERIFY: investor_gov_callable_bonds.txt]

**Worked example (cumulative arrears).** A 4% cumulative preferred has a $100 par, so its yearly dividend is 100 x 0.04 = 4 dollars. The board skipped last year's payment. Before it may pay any common dividend this year, it must pay the 4-dollar arrearage plus this year's 4 dollars: 4 x 2 = 8 dollars per preferred share. Had the issue been noncumulative, only this year's 4 dollars would come first.

### Practice set: preferred stock (Q12-Q18)

**Q12.** A 5% cumulative preferred stock with a $100 par value has paid no dividend for the past two years. The board now wants to declare a common dividend. How much per share must the preferred holders receive first, including this year's payment?

A. $5
B. $10
C. $15
D. $20

### Answer key
**Q12: C** — Correct: each year's dividend is 100 x 0.05 = 5 dollars, and a cumulative issue must be paid both missed years plus the current year, 5 x 3 = 15 dollars, before any common dividend [VERIFY: sec_edgar_cumulative_preferred_424b5.txt (dividends accrue and are cumulative); sec_edgar_participating_preferred_cod.txt (Section 4: no junior dividends while dividends are in arrears); ecfr_17cfr229_202.txt (whether cumulative or non-cumulative)]. Why not the others: A pays only the current year, which is the noncumulative result; B pays the two years of arrears but leaves out the current year; D counts the current year twice.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-preferred -->

**Q13.** An issuer skips a dividend on its noncumulative preferred stock. What happens to that missed payment?

A. It is lost, and the holders have no claim to it later
B. It accrues and must be paid before any common dividend
C. It converts into common shares on the next record date
D. It is added to the par value of each preferred share

### Answer key
**Q13: A** — Correct: a noncumulative issue does not carry missed dividends forward, so a skipped payment is gone for good [VERIFY: sec_edgar_noncumulative_preferred_424b5.txt (no dividend deemed to accrue if not declared)]. Why not the others: B describes cumulative preferred, where arrears build up; C invents a conversion that only a convertible issue's own terms could provide, and not for dividends; D invents an adjustment to par that no standard preferred feature makes.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-preferred -->

**Q14.** Under which condition is an issuer most likely to call its callable preferred stock?

A. Market rates have fallen below the rate the preferred pays
B. The issuer's common stock has dropped sharply in price
C. The preferred holders have voted to replace the board
D. Market rates have risen well above the preferred's rate

### Answer key
**Q14: A** — Correct: when rates fall, the issuer can retire the higher-paying issue and replace it with cheaper financing, the same reason issuers call bonds [VERIFY: sec_edgar_cumulative_preferred_424b5.txt (optional redemption when prevailing interest rates have declined); investor_gov_callable_bonds.txt]. Why not the others: B has no bearing on the cost of the preferred dividend; C is unlikely, because preferred stock usually carries no vote; D makes the existing issue cheap to keep, so a call would raise the issuer's costs.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-preferred -->

**Q15.** A customer's callable preferred stock is called. Which risk does the customer now face?

A. Losing voting control of the issuer
B. Receiving common stock in place of cash
C. Ranking behind common holders until the call is paid
D. Reinvesting the proceeds at lower prevailing rates

### Answer key
**Q15: D** — Correct: calls usually follow a drop in rates, so the holder gets cash back just when new issues pay less, which is reinvestment risk [VERIFY: sec_edgar_cumulative_preferred_424b5.txt (optional redemption risk factor); sec_edgar_noncumulative_preferred_424b5.txt (reinvest the redemption proceeds)]. Why not the others: A assumes a voting stake that preferred holders usually lack; B describes a conversion, which is the holder's choice under a convertible feature, not a call; C reverses the ranking, since preferred stays ahead of common.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-preferred -->

**Q16.** Compared with the same issuer's common stock, its straight (nonconvertible) preferred stock usually offers which trade-off?

A. More votes per share, but a lower place in a liquidation
B. A larger share of any growth, but no stated dividend
C. A fixed dividend paid first, but little share in price growth
D. Protection from creditors' claims, but no dividend at all

### Answer key
**Q16: C** — Correct: preferred usually pays a fixed dividend ahead of common, and its price tends not to rise much even when the common soars [VERIFY: finra_investor_stocks.txt (Preferred Stock)]. Why not the others: A reverses both points, since preferred usually has no vote and ranks ahead of common; B describes common stock; D is wrong twice, because preferred ranks behind creditors and does carry a dividend.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-preferred -->

**Q17.** Under its terms, a preferred issue pays each quarter whichever is larger: a stated dollar sum, or a fixed multiple of the per-share common dividend. Which feature does this describe?

A. Cumulative
B. Callable
C. Convertible
D. Participating

### Answer key
**Q17: D** — Correct: a participating feature lets the preferred dividend rise with the common dividend, as in an issuer's terms that pay the greater of a fixed amount or a multiple of the common dividend [VERIFY: sec_edgar_participating_preferred_cod.txt]. Why not the others: A only carries missed dividends forward and adds nothing above the stated amount; B is the issuer's right to buy the shares back; C is the holder's right to exchange the shares for common stock.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-preferred -->

**Q18.** An income investor holds a straight preferred stock with a fixed dividend. Which event would most likely lower its market price?

A. A drop in market interest rates
B. A cut in the issuer's common dividend
C. A rise in the issuer's common share price
D. A rise in market interest rates

### Answer key
**Q18: D** — Correct: a fixed payment is worth less to buyers when new issues pay more, so a straight preferred, like a bond, tends to fall in price as rates rise [VERIFY: sec_edgar_cumulative_preferred_424b5.txt (higher market interest rates could cause the market price to decrease)]. Why not the others: A works the other way and tends to lift the price; B affects common holders, while the preferred's fixed dividend still ranks first; C matters for a convertible issue, not a straight one.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-preferred -->

## Dividend yield (2.1.1) {#ch05-dividend-yield}

Dividend yield tells you how much a year of dividends pays compared with what the stock costs today. Add up one year's dividends, divide by the current market price, and multiply by 100 for a percent. Two traps catch candidates. First, a company that pays quarterly pays four times a year, so a single payment must be multiplied by 4. Second, the yield uses today's price, not the price you once paid.

**Worked example (common).** A stock pays $0.45 a quarter and trades at $30. The annual dividend is 4 x 0.45 = 1.80. Then 1.80 / 30 x 100 = 6.00, so the dividend yield is 6.00%.

<!-- calc: dividend_yield dividend=1.80 price=30 -> 6.00% -->

**Worked example (preferred).** A $100-par preferred with a 6% rate pays 6 dollars a year. If it trades at $75, then 6 / 75 x 100 = 8.00, so its dividend yield is 8.00%. When the price is below par, the yield is above the stated rate; when the price is above par, the yield is below it.

<!-- calc: dividend_yield dividend=6 price=75 -> 8.00% -->

Because the price sits in the denominator, a falling price with an unchanged dividend raises the yield, and a rising price lowers it.

### Practice set: dividend yield (Q19-Q21)

**Q19.** A stock's annual dividend stays at $1.80 while its market price falls from $45 to $36. What happens to its dividend yield?

A. It rises from 4% to 5%
B. It falls from 5% to 4%
C. It stays at 4%, because the dividend did not change
D. It falls from 4% to 3.2%

### Answer key
**Q19: A** — Correct: before the drop, 1.80 / 45 x 100 = 4, and after it, 1.80 / 36 x 100 = 5, so the yield rises from 4% to 5%. Why not the others: B has the direction backward, since a lower price with the same dividend cannot lower the yield; C ignores that the yield is measured against the current price; D scales the old yield down by the price change instead of dividing by the new price.

<!-- calc: dividend_yield dividend=1.80 price=45 -> 4% -->
<!-- calc: dividend_yield dividend=1.80 price=36 -> 5% -->

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-dividend-yield -->

**Q20.** A common stock pays a dividend of $0.60 every quarter and trades at $48. What is its dividend yield?

A. 1.25%
B. 2.4%
C. 2.5%
D. 5%

### Answer key
**Q20: D** — Correct: the annual dividend is 4 x 0.60 = 2.40, and 2.40 / 48 x 100 = 5, so the yield is 5%. Why not the others: A uses one quarter's payment instead of the year's; B reads the annual dividend in dollars as if it were a percent; C counts two payments a year, as if the stock paid semiannually.

<!-- calc: dividend_yield dividend=2.40 price=48 -> 5% -->

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-dividend-yield -->

**Q21.** A customer bought a stock years ago at $25. It now trades at $40 and pays an annual dividend of $2.00. What is the stock's current dividend yield?

A. 2%
B. 5%
C. 8%
D. 20%

### Answer key
**Q21: B** — Correct: dividend yield uses today's price, so 2.00 / 40 x 100 = 5, and the yield is 5%. Why not the others: A reads the dollar dividend as a percent; C divides by the customer's old purchase price instead of the current price; D divides the price by the dividend.

<!-- calc: dividend_yield dividend=2.00 price=40 -> 5% -->

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-dividend-yield -->

## Convertible securities and parity (2.1.1) {#ch05-convertible}

Most convertibles are bonds or preferred shares that the owner may swap for a different security of the same company, typically its common shares. Usually the investor who owns the convertible chooses whether and when to swap; a few issues give the company that choice. [VERIFY: investor_gov_convertible_securities.txt] In a conventional convertible the formula is fixed when the security is issued, and the filing must spell out the terms of conversion. [VERIFY: investor_gov_convertible_securities.txt; ecfr_17cfr229_202.txt (terms of conversion)]

Two numbers describe a fixed formula:

- **Conversion price:** the price per common share at which the par value converts.
- **Conversion ratio:** how many common shares one convertible buys. Ratio = par / conversion price.

**Parity** means the convertible and the common shares it converts into are worth the same. Work it in either direction:

- Parity price of the common = market price of the convertible / conversion ratio.
- Parity price of the convertible = market price of the common x conversion ratio.

**Worked example.** A preferred with a $100 par converts at $25, so its ratio is 100 / 25 = 4 shares.

<!-- calc: conversion_ratio par=100 conv_price=25 -> 4 -->

If the preferred trades at $112, the common is at parity at 112 / 4 = 28.00 dollars.

<!-- calc: conversion_parity kind=stock convertible=112 ratio=4 -> $28.00 -->

If the common trades at $30 instead, the preferred's parity price is 30 x 4 = 120.00 dollars. A holder whose preferred is quoted at $112 could convert into stock worth $120, so the convertible is trading below parity.

<!-- calc: conversion_parity kind=convertible stock=30 ratio=4 -> $120.00 -->

Conversion adds common shares. Existing common holders then own a smaller percentage of the company and a smaller share of each dollar of earnings, an effect called **dilution**. [VERIFY: investor_gov_convertible_securities.txt (dilution)]

### Practice set: convertibles (Q22-Q26)

**Q22.** In a conventional convertible preferred issue, who usually decides whether and when the shares are converted?

A. The issuer's board, at each dividend date
B. The holder of the convertible shares
C. The depositary bank holding the shares
D. The underwriter that sold the issue

### Answer key
**Q22: B** — Correct: in most convertibles the holder chooses whether and when to convert, although some issues give the company that right [VERIFY: investor_gov_convertible_securities.txt]. Why not the others: A states the exception as if it were the rule and ties it to dividend dates; C confuses a convertible with a depositary receipt arrangement; D has no role once the offering is sold.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-convertible -->

**Q23.** A convertible preferred stock has a $100 par value and a conversion price of $20. The preferred trades at $120, and the common trades at $25. What is the conversion ratio?

A. 4 shares
B. 4.8 shares
C. 5 shares
D. 6 shares

### Answer key
**Q23: C** — Correct: the ratio is par divided by the fixed conversion price, 100 / 20 = 5, so each preferred share converts into 5 common shares. Why not the others: A divides par by the common's market price, 100 / 25 = 4; B divides the preferred's market price by the common's, 120 / 25 = 4.8; D puts the preferred's market price in place of par, 120 / 20 = 6, though the ratio is fixed by the par value and conversion price written into the issue's terms.

<!-- calc: conversion_ratio par=100 conv_price=20 -> 5 -->

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-convertible -->

**Q24.** A convertible preferred stock with a $100 par value converts into 2 common shares and trades at $116. What is the parity price of the common stock?

A. $50.00
B. $58.00
C. $116.00
D. $232.00

### Answer key
**Q24: B** — Correct: the common's parity price is the convertible's market price divided by the ratio, 116 / 2 = 58.00, or $58.00. Why not the others: A divides the $100 par instead of the market price, 100 / 2 = 50; C is the convertible's own price, not the price of one common share; D multiplies by the ratio, 116 x 2 = 232, which is the method for a convertible's parity price, not the stock's.

<!-- calc: conversion_parity kind=stock convertible=116 ratio=2 -> $58.00 -->

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-convertible -->

**Q25.** A convertible preferred stock converts into 4 common shares. The common trades at $32 and the preferred at $121. What is the preferred's parity price?

A. $30.25
B. $121.00
C. $128.00
D. $484.00

### Answer key
**Q25: C** — Correct: the convertible's parity price is the common price times the ratio, 32 x 4 = 128.00, or $128.00, which is above the $121 the preferred trades at. Why not the others: A divides the preferred's price by the ratio, which is the common's parity price; B is the preferred's market price, not its parity; D multiplies the preferred's own price by the ratio.

<!-- calc: conversion_parity kind=convertible stock=32 ratio=4 -> $128.00 -->
<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-convertible -->

**Q26.** Holders convert a large block of an issuer's convertible preferred stock into common stock. What is the main effect on the issuer's existing common stockholders?

A. Their dividends become cumulative
B. Their shares are called at par
C. Their percentage ownership is diluted
D. Their voting changes from statutory to cumulative

### Answer key
**Q26: C** — Correct: conversion adds common shares, so each existing holder owns a smaller percentage of the company, which is dilution [VERIFY: investor_gov_convertible_securities.txt (dilution)]. Why not the others: A borrows a preferred dividend feature that common stock does not carry; B describes an issuer's call, which conversion does not trigger; D confuses a change in share count with the company's voting system.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-convertible -->

## Rights (2.1.1) {#ch05-rights}

A **right**, or subscription right, is an offer made to holders of record of a security to buy more securities, usually in proportion to what they already own. The new securities are often more of the same class, but they can be a different class or even another issuer's securities. [VERIFY: finra_rule_11840.txt (a)] A company that offers new shares this way is making a **rights offering**.

Rights protect a holder's percentage of ownership. Some companies give stockholders a **preemptive right** to buy new shares before outsiders do, so their stake is not diluted; whether that right exists varies from company to company, and a company registering its stock must outline any preemption rights in its filing. [VERIFY: ecfr_17cfr229_202.txt (a)(1) preemption rights; investor_gov_convertible_securities.txt (dilution)]

Unless the terms say otherwise, one right accrues for each share held, and rights trade in units of 100 rights. [VERIFY: finra_rule_11840.txt (c)] Each offer sets a subscription price and a limited period in which the rights can be used. [VERIFY: ecfr_17cfr229_202.txt (c) warrants and rights] The issuer sets that price. It is often described as being set below the market price, which would give a right its value, but check each offer's terms rather than assuming it.

A holder who receives rights has three choices:

- **Exercise** them, paying the subscription price for the new shares.
- **Sell** them, because rights trade in the market during the offer.
- **Let them lapse**, in which case the new shares go to others and the holder's percentage of the company shrinks.

Rights generally last only for the offer's subscription period. Warrants, the next topic, usually stay valid for years. [VERIFY: finra_rule_11840.txt (b)]

### Practice set: rights (Q27-Q30)

**Q27.** An issuer offers its existing common stockholders the chance to buy newly issued shares in proportion to the shares they already hold. What is this called?

A. A rights offering
B. A warrant issue
C. A stock split
D. An ADR program

### Answer key
**Q27: A** — Correct: rights are offered to holders of record to subscribe for more securities, usually pro rata to their holdings [VERIFY: finra_rule_11840.txt (a)]. Why not the others: B creates a long-dated purchase privilege that need not go to existing holders; C changes the number of shares without selling any new ones for cash; D packages a foreign company's shares for U.S. trading.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-rights -->

**Q28.** An issuer announces a rights offering, and the terms do not set a different basis. On what basis are the rights issued to stockholders?

A. One right per holder of record
B. One right for each 100 shares held
C. One right for each share held
D. One right for each dollar of market value held

### Answer key
**Q28: C** — Correct: unless the terms say otherwise, one right accrues to each share of stock outstanding [VERIFY: finra_rule_11840.txt (c)]. Why not the others: A ignores the size of each holding, which defeats the pro rata purpose of rights; B confuses the grant with the standard trading unit of 100 rights; D ties the grant to market value instead of the share count.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-rights -->

**Q29.** A stockholder receives rights in a rights offering but neither exercises nor sells them before they expire. What is the result?

A. The issuer buys the rights back at the subscription price
B. The rights convert automatically into warrants
C. The holder's share of the company is diluted
D. The holder's existing shares are canceled

### Answer key
**Q29: C** — Correct: the new shares go to others, so the holder owns the same number of shares out of a larger total, which is the dilution rights are meant to prevent [VERIFY: finra_rule_11840.txt (a); ecfr_17cfr229_202.txt (a)(1) preemption rights; investor_gov_convertible_securities.txt (dilution)]. Why not the others: A invents a buyback, since unused rights simply lapse; B invents an automatic exchange into a different instrument; D confuses lapsed rights with the shares the holder already owns, which are untouched.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-rights -->

**Q30.** A stockholder who receives rights does not want to buy more shares. Which choice lets the stockholder capture some value from the rights?

A. Sell the rights in the market before the offer ends
B. Ask the issuer to redeem the rights for cash at par
C. Exchange the rights for the issuer's preferred stock
D. Convert the rights into American Depositary Receipts

### Answer key
**Q30: A** — Correct: rights trade during the offer, so a holder who will not subscribe can sell them; Rule 11840 even sets the standard trading unit at 100 rights [VERIFY: finra_rule_11840.txt (c)]. Why not the others: B invents a cash redemption of rights by the issuer; C invents an exchange into a different class; D mixes rights with depositary receipts, which represent foreign shares.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-rights -->

## Warrants (2.1.1) {#ch05-warrants}

A **warrant** is a privilege to buy securities, usually common stock, at a set price. It can be issued on its own or attached to another security such as a bond or a preferred share, and unlike a right it does not have to go to existing stockholders. A warrant usually stays valid for several years. [VERIFY: finra_rule_11840.txt (b)] When a warrant is first issued, its exercise price is often above the stock's market price at that time. [VERIFY: finra_investor_spac_warrants.txt]

| | Rights | Warrants |
|---|---|---|
| Who receives them | Holders of record, usually pro rata | Anyone; often attached to a bond or preferred, or sold alone |
| Typical life | A short subscription period | Usually several years |
| Exercise price at issue | Set in the offer; often described as below market | Often above market |

A warrant holder is generally not yet a stockholder and so has no vote or dividend until exercising. Exercise typically adds new shares, which can dilute existing holders much as conversions do.

Read a warrant's terms closely. Some let the issuer redeem the warrants after giving notice. A holder who misses the notice and does not exercise in time can be left with a warrant worth almost nothing. [VERIFY: finra_investor_spac_warrants.txt] The filing must state the exercise price, the exercise period and the other material terms. [VERIFY: ecfr_17cfr229_202.txt (c) warrants and rights]

### Practice set: warrants (Q31-Q33)

**Q31.** Which feature most often separates warrants from rights?

A. Warrants go only to current stockholders in proportion to their holdings
B. Warrants usually remain valid for several years
C. Warrants carry votes at shareholder meetings
D. Warrants usually pay a fixed dividend until they are exercised

### Answer key
**Q31: B** — Correct: a warrant is usually valid for several years, while a right lasts only for its offer period [VERIFY: finra_rule_11840.txt (b)]. Why not the others: A describes rights, which go to holders of record; C gives a vote to an instrument that is only a privilege to buy shares; D gives an income stream to an instrument that pays none.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-warrants -->

**Q32.** When a warrant is first issued, where is its exercise price most often set?

A. Below the stock's market price, so it has value at once
B. Above the stock's market price at that time
C. At the par value of the underlying stock
D. At the price of the bond it is attached to

### Answer key
**Q32: B** — Correct: a warrant's exercise price is often set at a premium to the stock's price when the warrant is issued [VERIFY: finra_investor_spac_warrants.txt]. Why not the others: A would hand the holder value on day one, which is not where warrant prices usually start; C ties the price to par, which says nothing about where the stock trades; D confuses the warrant's exercise price with the price of the security it came with.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-warrants -->

**Q33.** A warrant's terms let the issuer redeem it after giving notice. A holder misses the notice and does not exercise within the period allowed. What is the likely result?

A. The warrant converts into common stock at its exercise price
B. FINRA may extend the exercise period for retail holders
C. The issuer will usually pay the holder the stock's market value in cash
D. The warrant is left with little or no value

### Answer key
**Q33: D** — Correct: once the redemption period passes, an unexercised warrant can be left nearly worthless [VERIFY: finra_investor_spac_warrants.txt]. Why not the others: A treats exercise as automatic, when the holder must act and pay; B gives FINRA a role in the issuer's warrant terms that it does not play; C gives the holder the stock's full value without paying the exercise price.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-warrants -->

## American Depositary Receipts (2.1.1) {#ch05-adrs}

An **American Depositary Receipt (ADR)** lets a U.S. investor own a non-U.S. company without buying shares abroad. A U.S. depositary bank holds the foreign shares and issues the ADRs. One ADR can stand for one foreign share, several shares, or a fraction of a share; the ratio lets the ADR trade at a price that looks like a typical U.S. share price. [VERIFY: sec_adr_investor_bulletin.txt; investor_gov_adrs.txt] ADRs trade in U.S. dollars and settle through the U.S. clearing system, so the holder avoids dealing in a foreign currency directly, and a holder can surrender ADRs to receive the underlying foreign shares. [VERIFY: sec_adr_investor_bulletin.txt]

The ADR's price follows the foreign share's price in its home market, adjusted for the ratio. [VERIFY: investor_gov_adrs.txt] Because that home price is set in another currency, exchange-rate moves are generally expected to affect the ADR's dollar value too; Chapter 11 treats this as currency risk.

- **Sponsored or unsponsored.** In a sponsored program the foreign company contracts with the depositary bank for record keeping, shareholder mailings and dividend payments. An unsponsored program is set up without the company's cooperation, often by a broker-dealer that wants a U.S. trading market. [VERIFY: sec_adr_investor_bulletin.txt]
- **Levels.** Level 1 gives a trading presence only, cannot raise capital, trades only over the counter, and is the only level that may be unsponsored. Level 2 lists on a U.S. exchange but still cannot raise capital. Level 3 can also raise capital for the foreign company. [VERIFY: sec_adr_investor_bulletin.txt]
- **Registration.** ADR programs offered for public trading are registered with the SEC on Form F-6, which covers only the deposit terms, not the foreign company's business. [VERIFY: sec_adr_investor_bulletin.txt]
- **Fees.** The depositary bank charges custody fees, commonly taken out of the dividends before they reach holders. [VERIFY: sec_adr_investor_bulletin.txt]

Foreign companies follow their home country's disclosure rules for most purposes, so the information available can be thinner or harder to compare than a U.S. issuer's. [VERIFY: sec_adr_investor_bulletin.txt]

### Practice set: ADRs (Q34-Q37)

**Q34.** Who issues American Depositary Receipts?

A. The foreign company, selling directly to U.S. investors
B. A U.S. depositary bank that holds the foreign shares
C. The U.S. exchange that lists the foreign company
D. The Depository Trust Company, which settles ADR trades

### Answer key
**Q34: B** — Correct: a U.S. depositary bank holds the foreign shares, or has its custodian hold them, and issues the ADRs against them [VERIFY: sec_adr_investor_bulletin.txt; investor_gov_adrs.txt]. Why not the others: A skips the depositary bank that creates the receipts; C lists and trades securities but does not issue them; D passes dividends to its participants but does not issue the receipts [VERIFY: sec_adr_investor_bulletin.txt].

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-adrs -->

**Q35.** Which statement about an ADR is accurate?

A. An ADR must stand for at least one whole foreign share
B. ADRs can be quoted and settled in the foreign currency
C. ADRs trade on the foreign company's home exchange rather than in the U.S.
D. An ADR can represent a fraction of a foreign share

### Answer key
**Q35: D** — Correct: an ADR may represent one share, several shares, or only part of one foreign share [VERIFY: sec_adr_investor_bulletin.txt; investor_gov_adrs.txt]. Why not the others: A rules out the fractional ratios the SEC bulletin describes; B is backward, since ADRs trade in U.S. dollars and settle through U.S. systems; C ignores that ADRs trade in the U.S., on an exchange or over the counter.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-adrs -->

**Q36.** How does a depositary bank commonly collect its custody fee from ADR holders?

A. By billing the foreign company's home-country regulator
B. By charging a sales load when the ADRs are first bought
C. By reducing the number of foreign shares each ADR represents
D. By subtracting it from the dividends paid to holders

### Answer key
**Q36: D** — Correct: a common practice is for the depositary bank to subtract its custody fee from the gross dividend before paying holders [VERIFY: sec_adr_investor_bulletin.txt]. Why not the others: A sends the bill to a regulator that has no part in the deposit agreement; B borrows a mutual fund charge that ADRs do not carry; C invents a change to the ADR ratio as a way of paying fees.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-adrs -->

**Q37.** An ADR program trades only over the counter, cannot be used to raise capital, and was initiated by a broker-dealer without the foreign company's cooperation. Which kind of program is it?

A. An unsponsored Level 1 program
B. A sponsored Level 2 program
C. A sponsored Level 3 program
D. An unsponsored Level 3 program

### Answer key
**Q37: A** — Correct: Level 1 gives only an over-the-counter trading presence with no capital raising, and it is the only level that may be unsponsored [VERIFY: sec_adr_investor_bulletin.txt]. Why not the others: B lists on an exchange and needs the company's cooperation; C can raise capital; D combines capital raising with an unsponsored program, which is not allowed above Level 1.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-adrs -->

### Practice set: mixed review (Q38-Q40)

**Q38.** A depositary bank sets up a Level 1 ADR program so the foreign company's shares can trade over the counter in the U.S. On which SEC form is the program registered?

A. Form F-1
B. Form F-6
C. Form F-3
D. Form F-4

### Answer key
**Q38: B** — Correct: a Level 1 program files only Form F-6, which covers the terms of the deposit agreement rather than the foreign company's business [VERIFY: sec_adr_investor_bulletin.txt]. Why not the others: A is a form a foreign company files to register securities it offers to raise capital, as in a Level 3 program, not the deposit registration; C is another of the capital-raising forms the SEC bulletin lists; D is the third capital-raising form the bulletin lists, not the form that registers the deposit terms.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-adrs -->

**Q39.** When an issuer registers preferred stock, which fact must its description of the shares state?

A. Whether the dividend is cumulative or noncumulative
B. The names of the largest expected preferred holders
C. A forecast of dividends for the next five years
D. Which broker-dealers will make a market in the shares

### Answer key
**Q39: A** — Correct: the description of registered shares must give the dividend rate and say whether it is cumulative or noncumulative, along with any conversion or redemption feature [VERIFY: ecfr_17cfr229_202.txt (Instruction: whether cumulative or non-cumulative)]. Why not the others: B asks for holder names that a description of the security's terms does not cover; C asks for a projection, when the rule describes terms, not forecasts; D asks about trading arrangements that are not terms of the shares.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-preferred -->

**Q40.** A company emerges from Chapter 11 under a reorganization plan. What most often happens to its old common shares?

A. They are exchanged one for one for shares of the new company
B. They are converted into the reorganized company's new bonds
C. They are canceled under the plan
D. They keep trading with their full rights restored

### Answer key
**Q40: C** — Correct: most reorganization plans cancel the existing shares, and only the new shares issued by the reorganized company have value [VERIFY: finra_investor_bankruptcy_shareholders.txt (Trading After Bankruptcy)]. Why not the others: A describes an exchange that FINRA calls especially uncommon; B invents a conversion into debt for the lowest-ranking claim; D assumes old shares regain value, which FINRA says is most often the opposite of what happens.

<!-- TAG: s2 | OUTLINE: 2.1.1 | TEACH: ch05-liquidation -->
