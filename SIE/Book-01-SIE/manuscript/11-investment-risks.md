<!-- drafting-notes
Chapter 11, SIE Task 12 (2026-10-22). Outline 2.2 (investment risks and how to
manage them), section s2, 25 items. This chapter OWNS the risk taxonomy; product
chapters point here. Every VERIFY names a file in tools/refcache/ (new files
fetched 2026-10-22 are listed in tools/refcache/_pending/11-investment-risks.json).
Sources are investor.gov / sec.gov / finra.org investor-education pages only.
Written fresh: no source wording copied, no rule text, no real issuers, no
fictional names (generic roles only). No figure is placed in this chapter.
FINRA's risk page says asset allocation and diversification help manage both
market-wide and single-company risk; the chapter teaches the exam's narrower
point (diversifying among many stocks does not protect a portfolio from a
market-wide decline) using FINRA's own diversified-portfolio downturn example.
-->

# Chapter 11: Investment Risks and How to Manage Them

This chapter covers outline topic 2.2: the risks that come with owning securities, and the three ways the exam expects you to manage them. Every product in Section 2 carries some mix of these risks, so the other product chapters point here rather than repeat them. The exam rarely asks you to recite a definition. It describes an investor and a situation, then asks which risk is doing the damage, or which step would reduce it. Learn each risk as a cause and an effect: what happens in the world, and what it does to the investor's money. One short calculation on rebalancing and one on purchasing power appear here; each is worked once in the text first.

## What risk means, and capital risk (2.2) {#ch11-capital}

In investing, risk is the uncertainty about what an investment will be worth, including the chance of losing money on it. Investors who accept more risk generally expect a higher return in exchange. [VERIFY: investor_gov_what_is_risk.txt (What is Risk?)] FINRA describes the same trade-off and adds that no investment, not even a conservative one, is entirely free of risk. [VERIFY: finra_investor_risk.txt (Risk and Reward)]

**Capital risk** is the most basic one: the chance that you lose part or all of your original investment. A stock, a bond or a fund share can fall in price, and any of them can end up worthless. [VERIFY: finra_investor_risk.txt (can lose value, even their entire value)] Your willingness and ability to accept that loss is your **risk tolerance**. [VERIFY: investor_gov_asset_allocation.txt (Risk Tolerance)]

Two protections are often misread as covering capital risk, and neither does:

- **FDIC insurance** covers bank deposits, such as savings accounts and CDs. It does not cover securities or mutual funds, even when a bank sells them. [VERIFY: investor_gov_what_is_risk.txt (The FDIC insures deposits only)]
- **SIPC** steps in when a member brokerage firm fails and customer securities are missing. It does not protect against a drop in the market value of what you own. [VERIFY: investor_gov_what_is_risk.txt (not insured against loss in value; SIPC replaces missing securities)]

Chapter 2 gives the coverage limits in [SIPC and the FDIC](#ch02-sipc-fdic). For this chapter, the point is simpler: when a security loses value because the market or the issuer disappoints, no insurance program makes the investor whole.

### Practice set: capital risk (Q1-Q2)

**Q1.** Which description fits capital risk?

A. The chance that rising prices shrink what an investment's income can buy
B. The chance of losing part or all of the money originally invested
C. The chance that an investor cannot sell quickly at a fair price
D. The chance that an issuer repays a bond before its maturity date

### Answer key
**Q1: B** — Correct: capital risk is the possibility of losing some or all of the original investment, and stocks, bonds and funds can lose their entire value [VERIFY: finra_investor_risk.txt (can lose value, even their entire value)]. Why not the others: A describes inflation, or purchasing-power, risk; C describes liquidity risk; D describes call or prepayment risk.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-capital -->

**Q2.** A customer buys shares of a stock mutual fund through the brokerage arm of her bank. The fund later loses a third of its value in a market decline. Which statement is accurate?

A. FDIC insurance covers the loss because the fund was bought through a bank
B. SIPC repays the loss because the shares are held at a member firm
C. Neither FDIC insurance nor SIPC covers a drop in market value
D. The bank must buy the shares back at the customer's purchase price

### Answer key
**Q2: C** — Correct: the FDIC insures deposits and not securities or mutual funds, and SIPC replaces missing securities when a member firm fails but does not cover a loss in value [VERIFY: investor_gov_what_is_risk.txt (FDIC insures deposits only; not insured against loss in value)]. Why not the others: A treats a fund sold at a bank as a deposit, which it is not; B confuses a firm failure, which SIPC addresses, with a market loss, which it does not; D invents a repurchase promise that a bank does not make on securities it sells.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-capital -->

## Credit risk, or default risk (2.2) {#ch11-credit}

When you buy a bond, you lend money to the issuer. **Credit risk**, also called **default risk**, is the chance that the issuer fails to make its interest or principal payments on time. [VERIFY: investor_gov_bonds.txt (Credit risk); sec_ib_corporate_bonds.txt (Credit or default risk)] It is the risk the bondholder takes on the borrower's ability to pay.

Credit rating agencies estimate that ability and grade bonds accordingly. They review ratings over time and may lower or raise one when conditions change. [VERIFY: sec_ib_corporate_bonds.txt (Credit ratings try to estimate the relative credit risk)] A downgrade tells the market that default looks more likely, so the bond's price tends to fall.

The bond's own contract also works against credit risk. A corporate bond's indenture often contains **covenants**, promises such as a cap on how much more the company may borrow or a requirement to keep certain financial ratios. Breaking a covenant can itself be a default, and a trustee watches for violations on the bondholders' behalf. [VERIFY: sec_ib_corporate_bonds.txt (indenture covenants designed to limit credit risk; trustee)]

Credit risk is not limited to bonds. Investor.gov makes the same point about annuities: what you receive depends on the insurance company that issued the contract staying financially sound. [VERIFY: investor_gov_what_is_risk.txt (Business Risk: financial strength of the insurance company)]

### Practice set: credit risk (Q3-Q4)

**Q3.** A rating agency lowers its rating on a company's bonds after the company reports shrinking cash flow and heavy new borrowing. Which risk has increased for the bondholders?

A. Reinvestment risk
B. Credit (default) risk
C. Currency (exchange-rate) risk
D. Prepayment risk

### Answer key
**Q3: B** — Correct: a rating estimates the issuer's ability to pay, so a downgrade signals a greater chance of a missed interest or principal payment [VERIFY: sec_ib_corporate_bonds.txt (Credit ratings; credit or default risk)]. Why not the others: A concerns the rate at which future cash can be reinvested, not the issuer's ability to pay; C concerns exchange-rate moves on foreign investments; D concerns principal coming back early, which a weakening borrower is unlikely to do.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-credit -->

**Q4.** Which term in a corporate bond's indenture is designed to reduce the bondholders' credit risk?

A. A call provision letting the issuer redeem the bonds early
B. A coupon rate set below current market rates
C. A covenant limiting how much more the issuer may borrow
D. A maturity date set thirty years after issue

### Answer key
**Q4: C** — Correct: covenants such as a limit on additional borrowing are written into the indenture to restrain credit risk, and a breach can be a default [VERIFY: sec_ib_corporate_bonds.txt (covenants designed to limit credit risk)]. Why not the others: A serves the issuer and adds call risk for the holder; B lowers the holder's income and does nothing for the issuer's ability to pay; D lengthens the time the holder is exposed to the issuer.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-credit -->

## Interest-rate risk and reinvestment risk (2.2) {#ch11-rates}

**Interest-rate risk** is the effect of changing market rates on a bond's price. When rates rise, new bonds pay more than older ones, so an older, lower-paying bond must be sold at a discount to attract a buyer. When rates fall, the older bond becomes more valuable. Price and market rates move in opposite directions. [VERIFY: investor_gov_bonds.txt (Interest rate risk)] This risk applies to every bond, U.S. Treasury bonds included, because it comes from the market, not from the issuer. [VERIFY: sec_ib_corporate_bonds.txt (common to all bonds, even U.S. Treasury bonds)]

Two features make a bond more sensitive to rate changes:

- **Longer maturity.** More time remains for rates to move, so long bonds generally carry more interest-rate risk than shorter bonds of similar credit quality. That is one reason long bonds usually pay higher rates. [VERIFY: sec_ib_corporate_bonds.txt (longer maturities generally present greater interest rate risk)]
- **Lower coupon.** Between two bonds that are alike except for the coupon, the lower-coupon bond's price falls by a larger percentage when rates rise. [VERIFY: sec_ib_corporate_bonds.txt (lower coupon rate more sensitive)]

Interest-rate risk matters only if you sell before maturity. A bond held to maturity still repays its face value plus the interest owed; the price swings in between do not change that. [VERIFY: investor_gov_bonds.txt (If bonds are held to maturity the investor will receive the face value)]

**Reinvestment risk** is the other side of falling rates. The interest you collect, and the principal you get back when a bond matures, may have to be reinvested at lower rates than before. FINRA notes that yield-to-maturity figures generally assume each payment is reinvested at the same rate, which rarely happens because rates keep moving. [VERIFY: finra_investor_bond_yield.txt (computations of YTM generally make that assumption; reinvestment at the same rate virtually impossible)] An investor who keeps rolling short-term instruments trades one risk for the other: short maturities limit price swings, but each renewal happens at whatever rate the market then offers.

<!-- FACT-CHECK: short maturities limit price risk but renew at the then-current rate (the reinvestment trade-off) | sec_ib_corporate_bonds.txt (longer maturity = more rate risk) + investor_gov_glossary_prepayment_risk.txt (reinvest at lower prevailing rates); derived pairing, no item keys on wording beyond the definitions -->

### Practice set: interest-rate and reinvestment risk (Q5-Q8)

**Q5.** An investor bought a 4% corporate bond at its face value. Market interest rates have since risen well above 4%, and the investor now needs to sell the bond before it matures. What is the most likely result?

A. The bond's coupon resets upward to match the new market rates
B. The issuer must repurchase the bond at its face value
C. The bond sells for less than its face value
D. The bond sells for more than its face value

### Answer key
**Q5: C** — Correct: newer bonds now pay more, so an older, lower-coupon bond sold before maturity must be priced at a discount to attract a buyer [VERIFY: investor_gov_bonds.txt (Interest rate risk)]. Why not the others: A treats a fixed coupon as if it floated with the market; B invents a repurchase duty that a fixed-rate bond does not carry; D is the effect of falling rates, not rising ones.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-rates -->

**Q6.** Four bonds have the same credit quality. Which one carries the most interest-rate risk?

A. A twenty-five-year bond with a 2% coupon
B. A two-year bond with a 2% coupon
C. A twenty-five-year bond with a 6% coupon
D. A two-year bond with a 6% coupon

### Answer key
**Q6: A** — Correct: a longer maturity and a lower coupon each make a bond's price more sensitive to rate changes, and this bond has both [VERIFY: sec_ib_corporate_bonds.txt (longer maturities; lower coupon rate more sensitive)]. Why not the others: B has the low coupon but a short maturity that limits the price swing; C has the long maturity but the higher coupon cushions it; D has neither feature and is the least sensitive of the four.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-rates -->

**Q7.** A customer buys a ten-year U.S. Treasury note, planning to hold it until it matures. Two years later, market rates have risen and the note's price has fallen. Which statement is accurate?

A. Treasury securities carry no interest-rate risk, so the price cannot have fallen
B. If held to maturity, the note still repays its face value plus the interest due
C. The government will pay the customer the difference if the note is sold at a loss
D. The note's interest rate will be raised to restore its price

### Answer key
**Q7: B** — Correct: price swings matter to a holder who sells early, but a bond held to maturity still pays its face value plus interest [VERIFY: investor_gov_bonds.txt (held to maturity, face value plus interest)]. Why not the others: A is false because interest-rate risk applies even to Treasury bonds [VERIFY: sec_ib_corporate_bonds.txt (even U.S. Treasury bonds)]; C invents a government make-whole payment on a market loss; D treats the fixed rate as if it adjusts to support the price.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-rates -->

**Q8.** A retiree lives on interest from a ladder of one-year bank CDs. Over the past three years, market rates have fallen steadily, and each CD that matures is renewed at a lower rate. Which risk is the retiree experiencing?

A. Liquidity risk
B. Reinvestment risk
C. Credit (default) risk
D. Currency risk

### Answer key
**Q8: B** — Correct: each maturing CD returns principal that must be put back to work at the lower rates now available, which is reinvestment risk [VERIFY: investor_gov_glossary_prepayment_risk.txt (reinvest at lower prevailing rates); finra_investor_bond_yield.txt (reinvestment at the same rate virtually impossible)]. Why not the others: A concerns trouble selling, but these CDs simply mature on schedule; C concerns a missed payment by the issuer, which has not happened; D concerns exchange rates, which play no part in a domestic CD.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-rates -->

## Call risk and prepayment risk (2.2) {#ch11-prepayment}

Some bonds let the issuer pay them off early. An issuer tends to **call** a bond when market rates fall below the bond's rate, because it can then borrow again more cheaply, much as a homeowner refinances a mortgage. [VERIFY: investor_gov_callable_bonds.txt; investor_gov_bonds.txt (Call risk)] The timing works against the holder: the call comes just when the bond has become more valuable to keep, and the cash comes back when only lower rates are on offer. [VERIFY: sec_ib_corporate_bonds.txt (Call risk; unable to reinvest at a comparable interest rate)] To make up for that, callable bonds often pay a higher return than comparable bonds that cannot be called. [VERIFY: investor_gov_callable_bonds.txt (higher annual return to compensate)]

**Prepayment risk** is the same problem in a different product. It is the chance that principal is repaid sooner than scheduled, leaving the investor to reinvest at lower prevailing rates. [VERIFY: investor_gov_glossary_prepayment_risk.txt] It is the central risk of **mortgage-backed securities**. Their payments come from a pool of home loans, and homeowners tend to refinance when rates fall. The resulting early principal reaches investors exactly when reinvestment choices look worst. [VERIFY: investor_gov_glossary_mbs_cmo.txt (prepayments, typically because homeowners refinance when interest rates fall)] Chapter 6 covers how these securities are built; here, remember the pattern: falling rates speed up repayment.

Call risk and prepayment risk are both forms of reinvestment risk triggered by falling rates. The difference is who repays: an issuer exercising a call, or thousands of borrowers paying off their mortgages.

### Practice set: call and prepayment risk (Q9-Q11)

**Q9.** Why do callable bonds often offer a higher return than otherwise similar bonds that cannot be called?

A. Callable bonds are always secured by specific assets of the issuer
B. Issuers are required to call their bonds whenever market rates rise
C. The investor bears the risk of early repayment when rates are low
D. The call feature protects the investor if market rates rise

### Answer key
**Q9: C** — Correct: an issuer tends to call when rates have fallen, leaving the holder to reinvest at less attractive rates, and the higher return compensates for that risk [VERIFY: investor_gov_callable_bonds.txt (higher annual return to compensate)]. Why not the others: A confuses the call feature with collateral, which is a separate term of the bond; B reverses the trigger, since calls tend to follow falling rates; D gives the investor a protection that the call feature does not provide, because the option belongs to the issuer.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-prepayment -->

**Q10.** An investor holds a mortgage-backed security. Mortgage rates fall sharply, and many homeowners in the pool refinance their loans. What is the most likely effect on the investor?

A. The security's maturity is extended by the length of the new loans
B. Payments to the investor stop until the new loans are pooled
C. The security's interest rate rises to match the refinanced loans
D. Principal comes back early and must be reinvested at lower rates

### Answer key
**Q10: D** — Correct: refinancing pays off the old loans, so principal returns ahead of schedule just when reinvestment rates are low [VERIFY: investor_gov_glossary_mbs_cmo.txt (prepayments when homeowners refinance)]. Why not the others: A has the effect backward, because prepayments shorten the life of the investment; B invents a pause, when the paid-off principal flows through to investors; C has the direction wrong, since refinanced loans carry lower rates, not higher ones.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-prepayment -->

**Q11.** Which holding exposes an investor most directly to prepayment risk?

A. A mortgage-backed pass-through certificate
B. Common stock of a large homebuilding company
C. A noncallable U.S. Treasury note
D. An insured savings account at a bank

### Answer key
**Q11: A** — Correct: a mortgage pass-through gives the holder a share of the principal and interest paid on the pool, so homeowner refinancing returns principal early [VERIFY: investor_gov_glossary_mbs_cmo.txt (pass-through participation certificates; prepayments)]. Why not the others: B is an ownership stake with no principal to repay; C cannot be redeemed early, so its principal returns on schedule at maturity; D is a deposit with no scheduled principal to prepay.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-prepayment -->

## Inflation risk, or purchasing-power risk (2.2) {#ch11-inflation}

Inflation is a general rise in prices. As prices rise, each dollar buys less, so **inflation risk**, also called **purchasing-power risk**, is the chance that an investment's payments will not keep up. It bears hardest on investors who receive a fixed rate of interest. [VERIFY: investor_gov_bonds.txt (Inflation risk); sec_ib_corporate_bonds.txt (Inflation risk: decline in purchasing power)] Investor.gov names it as the main concern for people who hold cash equivalents, and FINRA points out that even insured CDs carry it: they may not earn enough to keep pace with the cost of living. [VERIFY: investor_gov_what_is_risk.txt (Inflation Risk: cash equivalents); finra_investor_risk.txt (CDs come with inflation risk)]

The investors most exposed are those who play it safest for the longest: a long-lived retiree who keeps everything in savings accounts, CDs and long-term fixed-rate bonds. One product built to address the risk is the **Treasury Inflation-Protected Security (TIPS)**, whose principal is adjusted for changes in the Consumer Price Index. [VERIFY: investor_gov_bonds.txt (TIPS: principal adjusted based on changes in the Consumer Price Index)] Chapter 6 covers TIPS with the other Treasury securities.

**Worked example (purchasing power).** A saver puts $10,000 in a one-year CD that pays 2%. Over the year, the prices of the goods the saver buys rise 3%.

- The CD grows to 10,000 x 1.02 = 10,200 dollars.
- The same goods now cost 10,000 x 1.03 = 10,300 dollars.
- The saver ends the year 10,300 - 10,200 = 100 dollars short of what the original $10,000 could buy.

The account balance rose, yet its purchasing power fell. That gap is inflation risk.

<!-- FACT-CHECK: worked example is arithmetic on the investor.gov inflation definition (prices rise, each dollar buys less) | investor_gov_bonds.txt (Inflation risk); no rule figure involved -->

### Practice set: inflation risk (Q12-Q14)

**Q12.** A 62-year-old customer expects to live another 30 years. Worried about losing money, she keeps all of her savings in insured bank CDs and a savings account. Which risk is her plan most exposed to?

A. Credit risk from the bank failing to repay her deposits
B. Call risk from the bank redeeming her CDs early
C. Currency risk from changes in the dollar's exchange rate
D. Inflation risk from rising prices eroding her savings

### Answer key
**Q12: D** — Correct: over a long retirement, low fixed returns on CDs and savings may not keep pace with rising prices, which is purchasing-power risk, and FINRA notes that insured CDs carry it [VERIFY: finra_investor_risk.txt (CDs come with inflation risk); investor_gov_what_is_risk.txt (Inflation Risk)]. Why not the others: A overlooks that her deposits are insured, which addresses the bank's ability to repay; B names a risk of callable bonds, not of her stated holdings; C concerns foreign investments, and she holds only domestic dollar deposits.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-inflation -->

**Q13.** A customer wants a government security whose value is designed to keep up with rising consumer prices. Which security fits?

A. A thirty-year fixed-rate general obligation municipal bond
B. A long-term fixed-rate corporate bond
C. A bank savings account
D. Treasury Inflation-Protected Securities (TIPS)

### Answer key
**Q13: D** — Correct: the principal of TIPS is adjusted for changes in the Consumer Price Index, so it is built to address inflation risk [VERIFY: investor_gov_bonds.txt (TIPS)]. Why not the others: A pays a fixed rate for decades, which is the position most exposed to inflation; B is fixed-rate debt as well, and it is not a government security; C is a bank deposit, not a government security, and its low rate may trail inflation.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-inflation -->

**Q14.** A customer puts $20,000 into a one-year CD that pays 3%. Over the same year, the prices of the goods she buys rise 5%. At year end, how far short is her CD balance of the amount needed to buy what $20,000 bought at the start?

A. $400
B. $600
C. $1,000
D. $1,600

### Answer key
**Q14: A** — Correct: the CD grows to 20,000 x 1.03 = 20,600 dollars, the same goods now cost 20,000 x 1.05 = 21,000 dollars, and 21,000 - 20,600 = 400 dollars is the shortfall in purchasing power [VERIFY: investor_gov_bonds.txt (Inflation reduces purchasing power)]. Why not the others: B is the interest the CD earned, not the gap; C is the rise in the cost of the goods, ignoring the interest earned; D adds the interest to the price rise, 600 + 1,000 = 1,600, when the interest offsets part of it.

<!-- FACT-CHECK: purchasing-power arithmetic on the inflation definition | investor_gov_bonds.txt (Inflation risk) -->
<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-inflation -->

## Liquidity risk (2.2) {#ch11-liquidity}

**Liquidity** is how easily you can turn an investment into cash when you choose. **Liquidity risk** is the chance that you cannot find a buyer when you want to sell, or can sell only at a price below the investment's true worth. [VERIFY: investor_gov_what_is_risk.txt (Liquidity Risk); sec_ib_corporate_bonds.txt (Liquidity risk)] It is about the market for the security, not about the issuer's health: a sound company's bond can still be hard to sell.

Signs of higher liquidity risk:

- **Infrequent trading.** A bond that trades often and in large volume is generally easier to sell than one that rarely trades. Bonds not traded on an exchange may have to be sold through a broker, and bond prices are less widely published than stock prices. [VERIFY: sec_ib_corporate_bonds.txt (traded frequently and at high volumes; pricing transparency)]
- **Complex products.** More complicated investments can be harder to exit. [VERIFY: investor_gov_what_is_risk.txt (more complicated investment products)]
- **Penalties for getting out early.** A product that charges for early withdrawal, such as a CD, carries a liquidity cost. [VERIFY: investor_gov_what_is_risk.txt (penalty for early withdrawal such as a CD)]

Smaller foreign markets add their own version: lower trading volume, shorter trading hours, or limits on what foreign investors may buy can all make a buyer harder to find. [VERIFY: investor_gov_international_investing.txt (Different levels of liquidity)]

### Practice set: liquidity risk (Q15-Q16)

**Q15.** A customer owns a corporate bond from a small, financially sound issuer. The bond rarely trades. When the customer needs cash quickly, the only bids are well below what the bond's rate and credit quality would justify. Which risk does this show?

A. Credit risk
B. Interest-rate risk
C. Liquidity risk
D. Call risk

### Answer key
**Q15: C** — Correct: the customer cannot sell at a price that reflects the bond's true value because few buyers trade it, which is liquidity risk [VERIFY: sec_ib_corporate_bonds.txt (Liquidity risk)]. Why not the others: A concerns the issuer's ability to pay, and the issuer is described as sound; B concerns a price change caused by market rates, which the stem does not mention; D concerns the issuer repaying early, which has not happened.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-liquidity -->

**Q16.** Which holding most likely carries the greatest liquidity risk?

A. Shares of a large company listed on a national securities exchange
B. A corporate bond that trades frequently and in high volume
C. Shares of an exchange-traded fund with heavy daily trading volume
D. A rarely traded bond of a small issuer, not exchange-listed

### Answer key
**Q16: D** — Correct: a bond that rarely trades and is not on an exchange may have to be sold through a broker with limited price information, so a fair-price buyer is harder to find [VERIFY: sec_ib_corporate_bonds.txt (traded frequently and at high volumes may have stronger liquidity)]. Why not the others: A trades on an exchange where buyers are readily found; B has the frequent, high-volume trading that the SEC links to stronger liquidity; C trades heavily on an exchange every day.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-liquidity -->

## Currency risk and political risk (2.2) {#ch11-currency-political}

**Currency risk**, or **exchange-rate risk**, affects any investment priced in another currency. Your return in dollars depends on two things: how the investment does in its home market, and how the foreign currency moves against the dollar. A foreign holding can rise in its home market and still lose value once it is converted back into dollars. [VERIFY: investor_gov_international_investing.txt (Changes in currency exchange rates)] Chapter 4 shows the mechanics in [Exchange rates](#ch04-exchange-rates); ADRs, covered in Chapter 5, trade in U.S. dollars [VERIFY: sec_adr_investor_bulletin.txt (ADRs trade in U.S. dollars)], but because the shares behind them are priced in a foreign currency, exchange-rate moves are generally expected to reach their dollar value as well. Some countries also impose **currency controls** that restrict or delay moving money out, which can hurt both value and liquidity. [VERIFY: investor_gov_international_investing.txt (foreign currency controls)]

**Political risk** is the chance that government action or instability changes what an investment is worth. FINRA lists it with currency risk as a hazard of owning international investments, because events inside a country can affect your holding there. [VERIFY: finra_investor_risk.txt (political risk and currency risk)] Political, economic and social conditions abroad can be hard for an individual investor to assess. [VERIFY: investor_gov_international_investing.txt (Political, economic and social events)]

The same idea applies at home as **legislative** or **regulatory risk**: a new law, regulation, tax or lawsuit by the government can squeeze the profits of a company or a whole industry, and with them the value of its securities. [VERIFY: finra_investor_stocks.txt (Legislative or Regulatory Risk)]

<!-- FACT-CHECK: ADR dollar value generally expected to reflect exchange-rate moves | hedged in print ("generally expected"); no cached source states it for ADRs directly; no item keys on it (same hedge as Ch5 ch05-adrs) -->

### Practice set: currency and political risk (Q17-Q19)

**Q17.** A U.S. investor buys shares of a company based in Japan. Over the year, the shares rise 8% in yen on the Tokyo market, yet the investor's holding is worth less in dollars than she paid. Which risk explains the result?

A. Currency (exchange-rate) risk
B. Political or regulatory risk
C. Liquidity risk
D. Interest-rate and reinvestment risk

### Answer key
**Q17: A** — Correct: a foreign investment can gain in its home market and still lose value in dollars when the exchange rate moves against the investor [VERIFY: investor_gov_international_investing.txt (Changes in currency exchange rates)]. Why not the others: B concerns government action, and the stem describes none; C concerns trouble selling, and the shares trade on a major market; D concerns rate changes and reinvesting cash flows at lower rates, which play no part here.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-currency-political -->

**Q18.** After a sudden change of government, a foreign country announces heavy new taxes on companies owned by foreign investors. Shares of those companies fall sharply. Which risk is this most directly?

A. Political risk
B. Credit risk
C. Inflation risk
D. Prepayment risk

### Answer key
**Q18: A** — Correct: a change in government and the new rules it imposes are events within a country that affect investments there, which FINRA calls political risk [VERIFY: finra_investor_risk.txt (political risk)]. Why not the others: B concerns an issuer missing debt payments, and these are shares; C concerns rising prices eroding purchasing power; D concerns principal on debt being repaid early.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-currency-political -->

**Q19.** Congress passes a law that imposes a new tax on every company in one industry. Stocks across that industry decline the next day. Which risk does this illustrate?

A. Call and prepayment risk
B. Currency (exchange-rate) risk
C. Legislative or regulatory risk
D. Interest-rate and reinvestment risk

### Answer key
**Q19: C** — Correct: government action such as a new law or tax that constrains a company or an industry is legislative or regulatory risk [VERIFY: finra_investor_stocks.txt (Legislative or Regulatory Risk)]. Why not the others: A concerns early repayment of debt principal; B concerns exchange-rate moves, and this is a domestic event; D concerns market rate changes and reinvesting at lower rates, not a new tax on one industry.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-currency-political -->

## Systematic and non-systematic risk (2.2) {#ch11-systematic}

Every risk in this chapter falls into one of two families, sorted by how widely it strikes.

**Systematic risk**, usually called **market risk**, affects the economy or the market as a whole. Rising interest rates, a recession, inflation or political shocks can pull down most securities at once, whatever their individual merits. [VERIFY: finra_investor_risk.txt (market risk; systemic risk affecting the economy as a whole); finra_investor_stocks.txt (stock market as a whole is likely to drop)] Owning more stocks does not escape it. FINRA's own example is an investor whose broadly diversified stock portfolio still loses a fifth of its value in a market downturn. [VERIFY: finra_investor_risk.txt (broadly diversified stock portfolio loses 20 percent during a market downturn)] A stock's **beta** compares its price swings with the market's; a beta above 1.0 means it moves more than the market does. [VERIFY: finra_investor_stocks.txt (beta above 1.0 more volatile than the overall market)]

**Non-systematic risk** affects a small part of the economy, often one company or one industry. [VERIFY: finra_investor_risk.txt (non-systemic risk: a small part of the economy, or even a single company)] It includes **business risk**, such as a failed product, a bad merger or a company that goes bankrupt, [VERIFY: investor_gov_what_is_risk.txt (Business Risk); finra_investor_risk.txt (business risk)] and **concentration risk**, the extra exposure of holding too much in one stock. [VERIFY: finra_investor_risk.txt (concentration risk)]

The exam's key contrast: spreading money across many companies and industries reduces non-systematic risk, because one company's bad news is offset by others. It does not protect a portfolio when the whole market falls.

### Practice set: systematic and non-systematic risk (Q20-Q21)

**Q20.** An investor holds 50 stocks spread across many industries. During a recession, the broad stock market falls about 25%, and her portfolio falls by about the same amount. Which risk did her diversification fail to reduce?

A. Business (non-systematic) risk
B. Market (systematic) risk
C. Liquidity risk
D. Credit risk

### Answer key
**Q20: B** — Correct: a decline that hits the whole market affects most stocks at once, and a broadly diversified stock portfolio can still lose value in a downturn [VERIFY: finra_investor_risk.txt (broadly diversified stock portfolio loses value in a market downturn)]. Why not the others: A is the company-level risk that holding 50 stocks across industries does reduce; C concerns trouble selling, which the stem does not describe; D concerns a borrower missing payments, not falling share prices.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-systematic -->

**Q21.** Which event is an example of non-systematic risk?

A. The Federal Reserve raises interest rates and most stock indexes decline
B. A recession lowers sales and share prices across most industries
C. One company recalls its main product and its stock falls while the market is flat
D. A jump in inflation reduces the purchasing power of fixed payments throughout the economy

### Answer key
**Q21: C** — Correct: a problem confined to one company, such as a recalled product, is business risk, which affects a small part of the economy rather than the market as a whole [VERIFY: finra_investor_risk.txt (non-systemic risk); investor_gov_what_is_risk.txt (factors inside the company, such as a faulty product)]. Why not the others: A is a market-wide rate shock, a systematic risk; B describes an economy-wide downturn; D describes inflation that touches fixed payments throughout the economy.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-systematic -->

## Managing risk: diversification, rebalancing and hedging (2.2) {#ch11-mitigation}

You cannot eliminate investment risk, but three strategies on the outline help manage it. [VERIFY: finra_investor_risk.txt (Managing Risk: You cannot eliminate investment risk)]

**Diversification** means spreading money among different investments so that a loss in one may be offset by gains in others. [VERIFY: investor_gov_glossary_diversification.txt] It works at two levels: across asset classes, such as stocks, bonds and cash, and within each class, by holding many companies in different sectors, or bonds from different issuers with different terms. [VERIFY: investor_gov_asset_allocation.txt (What is diversification?); finra_investor_asset_allocation_diversification.txt (Defining Diversification)] Mutual funds and ETFs make it easier, but a fund focused on one industry is not diversified by itself, and two funds that own the same stocks add little. [VERIFY: investor_gov_asset_allocation.txt (narrowly focused funds); finra_investor_asset_allocation_diversification.txt (two mutual funds in the same subclass)] Diversification is the main tool against non-systematic risk.

**Rebalancing** brings a portfolio back to its original asset allocation after some holdings have grown faster than others. [VERIFY: investor_gov_glossary_rebalancing.txt] Left alone, a portfolio drifts, and its risk level drifts with it. Rebalancing usually means selling some of what has risen, buying more of what has lagged, or directing new money to the lagging class. Some investors rebalance on a calendar schedule, others when an asset class moves past a set percentage. [VERIFY: investor_gov_asset_allocation.txt (Rebalancing); finra_investor_asset_allocation_diversification.txt (Role of Rebalancing)] Selling in a taxable account can create capital gains tax, and trades can carry fees. [VERIFY: finra_investor_asset_allocation_diversification.txt (sales charges; capital gains taxes)]

**Worked example (rebalancing).** An investor's target is 60% stocks and 40% bonds. After a rally, the account holds $70,000 in stocks and $30,000 in bonds, so stocks have drifted to 70% of the $100,000 total.

- The stock target is 100,000 x 0.60 = 60,000 dollars.
- To get back to target by selling stock and buying bonds, the investor sells 70,000 - 60,000 = 10,000 dollars of stock.
- Bonds then hold 30,000 + 10,000 = 40,000 dollars, which is 40% of the total.

**Hedging** means taking a position meant to offset a possible loss on another investment. [VERIFY: finra_investor_risk.txt (Hedging: buying a security to offset a potential loss)] The exam's standard example uses options: an investor who owns a stock and fears a decline can buy a put, which gives the right to sell the stock at the strike price, so losses below that price are offset. [VERIFY: finra_investor_options.txt (put options: the holder obtains the right to sell)] Chapter 8 covers options in full. Hedging has a price. It typically adds cost that eats into returns, and it often involves complex or higher-risk tools such as options or short selling. [VERIFY: finra_investor_risk.txt (hedging typically adds to costs; options; short selling)]

<!-- FACT-CHECK: a long put offsets a long stock position's losses below the strike | finra_investor_options.txt (put = right to sell at the strike) + finra_investor_risk.txt (hedging offsets a potential loss); options detail is owned by Ch8 -->

### Practice set: managing risk (Q22-Q25)

**Q22.** A customer began with a portfolio of 60% stocks and 40% bonds. After a strong year for stocks, the account holds $90,000 in stocks and $30,000 in bonds. How much stock must she sell, moving the proceeds to bonds, to restore her 60/40 allocation?

A. $13,500
B. $18,000
C. $30,000
D. $36,000

### Answer key
**Q22: B** — Correct: the total is 90,000 + 30,000 = 120,000 dollars, the stock target is 120,000 x 0.60 = 72,000 dollars, and 90,000 - 72,000 = 18,000 dollars of stock must be sold [VERIFY: investor_gov_glossary_rebalancing.txt]. Why not the others: A applies the 15-point overweight to the stock holding alone, 90,000 x 0.15 = 13,500, instead of to the whole portfolio; C cuts stocks back to an assumed $60,000 starting amount, ignoring that the portfolio has grown; D sells 40% of the stock holding, 90,000 x 0.40 = 36,000, which overshoots the target.

<!-- FACT-CHECK: rebalancing arithmetic (target share of the current total) | investor_gov_asset_allocation.txt (Rebalancing: 60% rising to 80% example) -->
<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-mitigation -->

**Q23.** A customer owns 500 shares of a stock that has risen sharply. She expects a possible short-term decline but does not want to sell the shares. Which strategy hedges her position?

A. Buying call options on the same stock
B. Selling put options on the same stock
C. Buying 500 more shares if the price dips
D. Buying put options on the same stock

### Answer key
**Q23: D** — Correct: a put gives the right to sell the stock at the strike price, so it offsets losses on the shares if the price falls, which is the purpose of a hedge [VERIFY: finra_investor_options.txt (put options: right to sell); finra_investor_risk.txt (Hedging)]. Why not the others: A profits from a rise, adding to her bet that the stock goes up instead of offsetting a decline; B obliges her to buy more shares if the price falls, deepening her exposure; C adds to the position she wants to protect.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-mitigation -->

**Q24.** An investor wants to reduce the risk that problems at a single company will badly damage his portfolio. Which action addresses that risk most directly?

A. Moving his money into the one stock with the strongest recent results
B. Buying two mutual funds that hold mostly the same stocks
C. Investing everything in a fund focused on one industry
D. Spreading his money across many companies in different industries

### Answer key
**Q24: D** — Correct: holding many companies in different sectors means one company's trouble may be offset by others, which reduces non-systematic risk [VERIFY: investor_gov_asset_allocation.txt (What is diversification?)]. Why not the others: A concentrates the portfolio in a single stock and raises concentration risk; B adds little because funds that own the same holdings do not diversify each other [VERIFY: finra_investor_asset_allocation_diversification.txt (two mutual funds in the same subclass)]; C leaves the portfolio tied to the fortunes of one industry.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-mitigation -->

**Q25.** Which statement about hedging is accurate?

A. It can offset a possible loss but usually adds cost
B. It removes any need to diversify the rest of a portfolio
C. It reduces risk without any added cost to the investor
D. It is used mainly by investors who own a single bond to maturity

### Answer key
**Q25: A** — Correct: a hedge is a position taken to offset a potential loss on another investment, and it typically adds cost that eats into returns [VERIFY: finra_investor_risk.txt (Hedging; add to the costs of your investment)]. Why not the others: B treats one tool as a substitute for another, when FINRA presents hedging as an added way to manage risk beyond allocation and diversification; C ignores the cost that FINRA says hedging usually adds; D describes an investor who already receives face value at maturity and has little price risk to offset.

<!-- TAG: s2 | OUTLINE: 2.2 | TEACH: ch11-mitigation -->
