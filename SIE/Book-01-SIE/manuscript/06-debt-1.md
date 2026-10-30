<!-- drafting-notes
Chapter 6, SIE Task 8 (drafted 2026-10-22). Outline 2.1.2 (debt instruments) minus municipal
securities, which Chapter 7 owns. Section s2, 45 items, anchors ch06-*.
Every VERIFY names a file in tools/refcache/. New sources fetched 2026-10-22 are listed in
tools/refcache/_pending/06-debt-1.json. Written fresh: no rule or source text copied, no
person names, no fictional issuer names (generic roles only). Figures F5 (price-yield seesaw)
and F6 (yield ladder) are placed here with the SOURCES.md placement lines. The SEC EDGAR fund
filing cited for extension risk is a definition source only; the fund is never named in print.
Ownership: municipal securities -> Ch7; the full risk taxonomy -> Ch11 (one-line pointers
only); total return -> Ch12; conversion parity -> Ch5. The YTM formula is not taught
(direction only, per the plan).
-->

# Chapter 6: Debt Securities I

This chapter covers outline topic 2.1.2 for every kind of debt except municipal securities, which get their own chapter next. A bond is a loan with paperwork: you hand an issuer money, and the issuer promises interest along the way and your principal back at the end. Much of this topic grows from that one idea: how the vocabulary works (par, coupon, maturity, accrued interest), why prices and yields move in opposite directions, how four different yields line up for a bond bought below or above par, and what separates a Treasury bill from a Treasury bond, a mortgage-backed security from an asset-backed one, and commercial paper from a bankers' acceptance. Two short calculations live here, current yield and basis points; each is worked in the text before you practice it.

## Bond basics: par, coupon, maturity and accrued interest (2.1.2) {#ch06-basics}

Buying a bond means making a loan. The borrower, called the issuer, may be a corporation, a government agency, a state or city, or the U.S. Treasury. In return the issuer promises a stated rate of interest during the life of the bond and the return of your principal when the bond matures. [VERIFY: investor_gov_bonds.txt (What are bonds?)] A bondholder is a creditor, not an owner: you receive interest and principal and nothing more, however profitable the company becomes, but the company has a legal duty to pay you, which it does not owe its stockholders. [VERIFY: sec_ib_corporate_bonds.txt (What is a corporate bond?)]

Four terms describe every bond:

- **Par value** (face value) is the principal the issuer must repay at maturity. [VERIFY: msrb_glossary_2013.txt (PAR VALUE)] This chapter's examples, like the SEC's, use a $1,000 par. [VERIFY: sec_ib_corporate_bonds.txt (Face value $1,000)]
- **Coupon** (coupon rate) is the yearly interest rate, stated as a percent of par. It is set when the bond is issued and does not change over the bond's life. [VERIFY: finra_investor_bond_yield.txt (Coupon yield)] A $1,000 bond with a 4% coupon pays $40 a year; most bonds pay half of that every six months. [VERIFY: sec_ib_corporate_bonds.txt (Bond A: $40 per year, $20 every six months)]
- **Maturity** is the date the principal comes due. The SEC describes corporate maturities in three bands: under three years is short term, four to 10 years is medium term, and over 10 years is long term, and longer bonds usually pay higher rates because they carry more risk. [VERIFY: sec_ib_corporate_bonds.txt (classified according to their maturity)]
- **Price** is what the bond trades for today. Bond prices are quoted as a percent of face value, so a quote of 100 means par, 98 means $980 for a $1,000 bond, and 103 means $1,030. [VERIFY: finra_investor_bond_yield.txt ("trading at 100"; trades at 103 ($1,030)); msrb_glossary_2013.txt (DOLLAR PRICE)] A bond priced below par trades at a **discount**; one priced above par trades at a **premium**. [VERIFY: investor_gov_glossary_discount.txt; investor_gov_glossary_premium.txt]

**Accrued interest.** Interest builds up day by day, but it is paid only on the payment dates. Accrued interest is interest a security has earned that has not yet been paid out. [VERIFY: investor_gov_glossary_accrued_interest.txt] When a bond changes hands between payment dates, the buyer pays the seller the interest that has built up from the last payment date up to, but not including, the settlement date, on top of the agreed price. The buyer then collects the full next payment from the issuer, so each side ends up with the interest for the days it owned the bond. [VERIFY: msrb_glossary_2013.txt (ACCRUED INTEREST: paid to the seller by the purchaser)] Day counts differ by security type; a 360-day year of 30-day months is common, and some securities count actual days. [VERIFY: msrb_glossary_2013.txt (ACCRUED INTEREST: 360-day year; alternative day counting)] What you need here is the concept and who pays whom; this book does not drill day counts.

**Worked example.** A $1,000 bond with a 6% coupon pays 1,000 x 0.06 = 60 dollars a year. Paid semiannually, each payment is 60 / 2 = 30 dollars.

### Practice set: bond basics (Q1-Q5)

**Q1.** An investor buys a newly issued corporate bond. What is the investor's relationship to the issuer?

A. A part owner who shares in the company's profits
B. A holder of a privilege to buy the company's stock
C. A lender owed interest and the return of principal
D. A guarantor of the company's other debts

### Answer key
**Q1: C** — Correct: buying a bond is lending to the issuer, which promises interest during the bond's life and the principal at maturity [VERIFY: investor_gov_bonds.txt (What are bonds?); sec_ib_corporate_bonds.txt (What is a corporate bond?)]. Why not the others: A describes a stockholder, while a bondholder gets interest and principal however well the company does; B describes a warrant or right, not a debt claim; D reverses the roles, since the investor is owed money rather than standing behind anyone's debt.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-basics -->

**Q2.** Which amount is a bond's par value?

A. The price at which the bond last traded
B. The principal the issuer repays at maturity
C. The total of all interest paid over its life
D. The price at which the issuer may call it

### Answer key
**Q2: B** — Correct: par, or face value, is the principal amount that must be paid when the bond matures [VERIFY: msrb_glossary_2013.txt (PAR VALUE)]. Why not the others: A is the market price, which can sit above or below par; C adds up the coupons, which are figured on par but are not par itself; D is the call price, which is set in the bond contract and is often at or above par.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-basics -->

**Q3.** A $1,000 par bond has a 5% coupon and pays interest semiannually. How much is each interest payment?

A. $20
B. $25
C. $50
D. $100

### Answer key
**Q3: B** — Correct: the yearly interest is 1,000 x 0.05 = 50 dollars, and a semiannual payer splits it in two, 50 / 2 = 25, so each payment is $25 [VERIFY: sec_ib_corporate_bonds.txt (most bonds are paid semiannually)]. Why not the others: A halves $40, which is the yearly interest at a 4% rate, not 5%; C is the whole year's interest paid at once; D doubles the yearly interest instead of halving it.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-basics -->

**Q4.** A customer buys a corporate bond two months after its last interest payment date. How is the interest earned during those two months handled?

A. The seller pays it to the buyer at settlement
B. It is added to the bond's par value at maturity
C. The issuer pays it to the seller on the next payment date
D. The buyer pays it to the seller on top of the price

### Answer key
**Q4: D** — Correct: accrued interest from the last payment date up to settlement is paid by the buyer to the seller, and the buyer then collects the full next coupon from the issuer [VERIFY: msrb_glossary_2013.txt (ACCRUED INTEREST: paid to the seller by the purchaser)]. Why not the others: A reverses the direction of the payment; B invents an increase in par, which stays fixed; C has the issuer split the coupon, when the issuer pays the whole coupon to whoever holds the bond.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-basics -->

**Q5.** A $1,000 par corporate bond is quoted at 97. What is its dollar price?

A. $903
B. $970
C. $1,000
D. $1,097

### Answer key
**Q5: B** — Correct: bond quotes are a percent of face value, so 1,000 x 0.97 = 970, a price of $970 [VERIFY: finra_investor_bond_yield.txt ("trading at 100," meaning 100 percent of its face value)]. Why not the others: A subtracts 97 dollars from par instead of reading 97 as a percent; C ignores the quote and assumes the bond trades at par; D adds 97 dollars to par.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-basics -->

## Why prices and yields move in opposite directions (2.1.2) {#ch06-price-yield}

Once a bond is issued, its coupon is locked. Market interest rates are not. If rates on new bonds rise above your coupon, buyers will pay you less for your bond, because they can get more from a new one. If rates fall below your coupon, your bond pays more than anything new, and its price rises. The SEC compares this to the two ends of a seesaw: rates up, price down; rates down, price up. [VERIFY: sec_ib_corporate_bonds.txt (opposing ends of a seesaw)] Yield moves with market rates and against price, so a falling price means a rising yield for a new buyer, and the reverse. [VERIFY: finra_investor_bond_yield.txt (Price and yield are inversely related)] Figure F5 shows both cases.

![Figure F5. The price-yield seesaw: an existing bond's price and its yield move in opposite directions.](../figures/src/f05-price-yield-seesaw.svg "Figure F5"){width=6.5in}

*Figure: original illustration by the author.*

The same logic explains where a bond trades. A bond whose coupon is above current market rates will likely trade at a premium; one whose coupon is below market rates will likely trade at a discount. [VERIFY: sec_ib_corporate_bonds.txt (If the coupon rate is higher than market interest rates ... premium)] Price swings matter only if you sell. Held to maturity, the bond still pays its stated interest and its face value, unless the issuer defaults. [VERIFY: sec_ib_corporate_bonds.txt (if you hold the bond until maturity)]

Not every bond swings the same amount. Two features make a bond's price more sensitive to a change in rates:

- **A longer maturity.** More years remain for rates to change, so long bonds move more than short bonds of similar credit quality. [VERIFY: sec_ib_corporate_bonds.txt (Interest rate risk: longer maturities)]
- **A lower coupon.** Of two otherwise identical bonds, the one with the lower coupon falls by a larger percentage when rates rise. [VERIFY: sec_ib_corporate_bonds.txt (lower coupon rate ... more sensitive)]

A **zero-coupon bond** takes the low-coupon effect to its limit. It pays no interest along the way; you buy it at a deep discount and collect face value at maturity, and because nothing is paid until then, its price moves more than other bonds' prices. [VERIFY: investor_gov_glossary_zero_coupon_bond.txt] A **floating-rate bond** sits at the other end: its interest resets periodically to follow a benchmark rate, so its payments adjust to market rates instead of fighting them. [VERIFY: sec_ib_corporate_bonds.txt (floating rates that are reset periodically)] The risk that rising rates push prices down is called interest rate risk; Chapter 11 sets it beside the other investment risks.

### Practice set: price and yield (Q6-Q9)

**Q6.** A customer owns a fixed-rate corporate bond. A year later, rates on comparable new bonds are well above the bond's coupon. What has most likely happened to the bond's market price?

A. It has risen above the price the customer paid
B. It is unchanged, because the coupon is fixed
C. It has fallen
D. It has moved to exactly par

### Answer key
**Q6: C** — Correct: when market rates rise above an existing bond's fixed coupon, the bond must compete with new issues paying more, so its price falls [VERIFY: sec_ib_corporate_bonds.txt (When interest rates go up, the price of the bond goes down)]. Why not the others: A describes what happens when rates fall; B confuses the fixed coupon with a fixed price, when the price is exactly what adjusts; D ties the price to par, which a bond trades at only when its coupon matches market rates.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-price-yield -->

**Q7.** Four corporate bonds have the same credit quality. If market rates rise, which bond's price will most likely fall by the largest percentage?

A. A short-term bond with a high coupon
B. A short-term bond with a low coupon
C. A long-term bond with a low coupon
D. A long-term bond with a high coupon

### Answer key
**Q7: C** — Correct: a longer maturity and a lower coupon each make a bond more sensitive to rate changes, and this bond has both [VERIFY: sec_ib_corporate_bonds.txt (Interest rate risk: longer maturities; lower coupon rate more sensitive)]. Why not the others: A has the short maturity and the high coupon, the least sensitive mix; B has the low coupon but only a short time left for rates to work on; D has the long maturity but a higher coupon that cushions the price move.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-price-yield -->

**Q8.** An outstanding bond's coupon is higher than the rates on comparable new bonds. Where is the bond most likely to trade?

A. Above par, at a premium
B. Below par, at a discount
C. At par, because the coupon is fixed
D. At its call price, whatever the market does

### Answer key
**Q8: A** — Correct: a bond paying more than new issues is worth more to buyers, so it is likely to trade at a premium [VERIFY: sec_ib_corporate_bonds.txt (If the coupon rate is higher than market interest rates ... premium)]. Why not the others: B describes a bond whose coupon is below market rates; C assumes a fixed coupon fixes the price, when the price is what adjusts; D treats the call price as a market price, when it only matters if the issuer redeems.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-price-yield -->

**Q9.** Which bond's market price generally swings the most when interest rates change?

A. A floating-rate bond whose coupon resets every six months
B. A zero-coupon bond bought at a deep discount
C. A bond paying a high fixed coupon twice a year
D. A short-dated bond that matures in a few months

### Answer key
**Q9: B** — Correct: a zero-coupon bond pays nothing until maturity, so its price fluctuates more than that of other bonds [VERIFY: investor_gov_glossary_zero_coupon_bond.txt]. Why not the others: A resets its payments to market rates, which damps its price swings; C has a high coupon, which makes a bond less sensitive to rate changes, not more; D has so little time left that a rate change barely moves its price.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-price-yield -->

## Nominal yield, current yield and basis points (2.1.2) {#ch06-yields}

"Yield" means the return on the money you put into a bond, and you will meet four versions of it. [VERIFY: finra_investor_bond_yield.txt (several definitions ... coupon yield, current yield, yield-to-maturity, yield-to-call)] Two are simple enough to calculate on the exam.

**Nominal yield** is the coupon rate under another name: the yearly interest divided by par. It is fixed at issue and ignores what you paid for the bond. [VERIFY: msrb_glossary_2013.txt (COUPON OR COUPON RATE: "nominal interest rate"; does not take into account any discount or premium)]

Nominal yield = annual interest / par x 100.

**Current yield** divides the same yearly interest by the bond's current market price. Because the price changes, the current yield changes with it. [VERIFY: finra_investor_bond_yield.txt (Current yield); investor_gov_glossary_current_yield.txt]

Current yield = annual interest / current market price x 100.

**Worked example (discount).** A $1,000 bond with a 6% coupon pays $60 a year and trades at $750. Its nominal yield is 60 / 1,000 x 100 = 6, or 6%. Its current yield is 60 / 750 x 100 = 8, or 8%. The lower price pushes the current yield above the coupon.

<!-- calc: nominal_yield interest=60 par=1000 -> 6% -->
<!-- calc: current_yield coupon=60 price=750 -> 8% -->

**Worked example (premium).** The same bond trading at $1,250 has a current yield of 60 / 1,250 x 100 = 4.8, or 4.80%, below its 6% coupon.

<!-- calc: current_yield coupon=60 price=1250 -> 4.80% -->

Two traps. First, the numerator is the yearly dollar interest, not one semiannual payment. Second, current yield uses today's price, not par and not the price you once paid. The MSRB's own example runs the same way: a 5% bond bought at $800 has a current yield of 6.25%, and the same bond bought at $1,200 has one near 4.1%. [VERIFY: msrb_glossary_2013.txt (CURRENT YIELD)]

**Basis points.** Yields move in small steps, so the market counts them in basis points. One basis point is one one-hundredth of one percentage point, 0.01%, so 100 basis points make 1 percentage point. [VERIFY: investor_gov_glossary_basis_point.txt; msrb_glossary_2013.txt (BASIS POINT)] A yield that moves from 3.00% to 3.01% has risen one basis point.

**Worked example.** A yield climbs from 4.20% to 4.65%. The change is 4.65 - 4.20 = 0.45 percentage points, and 0.45 x 100 = 45, so the yield rose 45 basis points.

<!-- calc: basis_points pct=0.45 -> 45bp -->

<!-- calc: basis_points bp=125 -> 1.25% -->

To convert the other way, divide by 100. For 125 basis points, 125 / 100 = 1.25, so the move is 1.25 percentage points.

### Practice set: nominal yield, current yield and basis points (Q10-Q15)

**Q10.** How much is one basis point?

A. One-tenth of one percentage point
B. One-hundredth of one percentage point
C. One percent of the par value of a bond
D. One dollar for each $1,000 of par

### Answer key
**Q10: B** — Correct: a basis point is 0.01 of a percentage point, so 100 basis points make 1 percentage point [VERIFY: investor_gov_glossary_basis_point.txt; msrb_glossary_2013.txt (BASIS POINT)]. Why not the others: A is ten basis points; C confuses a unit of yield with a slice of the bond's principal; D measures dollars per bond, which is a price amount, not a unit of yield.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-yields -->

**Q11.** A bond's yield is 4.60%. It then declines by 35 basis points. What is the new yield?

A. 4.25%
B. 4.565%
C. 4.95%
D. 8.1%

### Answer key
**Q11: A** — Correct: 35 basis points is 35 / 100 = 0.35 percentage points, and 4.60 - 0.35 = 4.25, so the new yield is 4.25% [VERIFY: investor_gov_glossary_basis_point.txt]. Why not the others: B treats 35 basis points as 0.035 percentage points, one decimal place too small; C adds the change when the yield declined; D reads 35 basis points as 3.5 percentage points and also adds it.

<!-- calc: basis_points bp=35 -> 0.35% -->

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-yields -->

**Q12.** A $1,000 par bond pays $45 of interest a year and trades at $900. What is its nominal yield?

A. 4.05%
B. 4.5%
C. 4.74%
D. 5%

### Answer key
**Q12: B** — Correct: nominal yield compares the yearly interest with par, 45 / 1,000 x 100 = 4.5, so the nominal yield is 4.5% whatever the market price [VERIFY: msrb_glossary_2013.txt (COUPON OR COUPON RATE: does not take into account any discount or premium)]. Why not the others: A multiplies the coupon by the price as a fraction of par, 4.5 x 0.9 = 4.05; C divides by the average of price and par, 45 / 950 x 100 = 4.74; D is the current yield, 45 / 900 x 100 = 5, which uses the market price.

<!-- calc: nominal_yield interest=45 par=1000 -> 4.5% -->
<!-- calc: current_yield coupon=45 price=900 -> 5% -->

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-yields -->

**Q13.** Which yield measure is set when a bond is issued and stays the same for the bond's whole life?

A. Current yield
B. Yield to maturity
C. Yield to call
D. Nominal yield

### Answer key
**Q13: D** — Correct: the nominal yield is the coupon rate, set at issue and unchanged over the bond's life [VERIFY: finra_investor_bond_yield.txt (Coupon yield ... does not change during the lifespan of the bond)]. Why not the others: A changes whenever the market price changes; B depends on the price a buyer pays, so it differs from buyer to buyer; C also depends on the purchase price, and on the call date and call price as well.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-yields -->

**Q14.** A $1,000 par bond with a 4% coupon trades at $800. What is its current yield?

A. 3.2%
B. 4%
C. 4.44%
D. 5%

### Answer key
**Q14: D** — Correct: the bond pays 1,000 x 0.04 = 40 dollars a year, and 40 / 800 x 100 = 5, so the current yield is 5% [VERIFY: investor_gov_glossary_current_yield.txt]. Why not the others: A multiplies the coupon by the price as a fraction of par, 4 x 0.8 = 3.2; B is the nominal yield, which divides by par instead of price; C divides by the average of price and par, 40 / 900 x 100 = 4.44.

<!-- calc: current_yield coupon=40 price=800 -> 5% -->

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-yields -->

**Q15.** A bond's market price rises while its coupon stays the same. What happens to its current yield?

A. It rises along with the price
B. It falls
C. It stays equal to the coupon rate
D. It becomes equal to the yield to call

### Answer key
**Q15: B** — Correct: the price is the divisor in current yield, so the same yearly interest divided by a higher price gives a lower yield [VERIFY: finra_investor_bond_yield.txt (If the price goes up ... the current yield will fall)]. Why not the others: A has the direction backward; C describes the nominal yield, which ignores price; D links two measures that answer different questions and need not match.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-yields -->

## Yield to maturity, yield to call and the yield ladder (2.1.2) {#ch06-yield-ladder}

**Yield to maturity (YTM)** is the overall annual return to a buyer who pays today's price and holds the bond to maturity. It counts every coupon plus the gain or loss between the price paid and the par value received at the end. [VERIFY: finra_investor_bond_yield.txt (Yield to maturity (YTM)); msrb_glossary_2013.txt (YIELD TO MATURITY: takes into account the amount of the premium or discount)] It is the standard yardstick for comparing bonds. [VERIFY: sec_ib_corporate_bonds.txt (Yield to maturity is a widely used measure to compare bonds)]

**Yield to call (YTC)** is figured the same way, except that it assumes the issuer calls the bond on its first call date and pays the call price instead of par at maturity. [VERIFY: finra_investor_bond_yield.txt (Yield to call (YTC)); msrb_glossary_2013.txt (YIELD TO CALL)] **Yield to worst** is the lower of the two, the most conservative figure for a callable bond. [VERIFY: finra_investor_bond_yield.txt (Yield to worst (YTW))]

This book does not compute YTM or YTC; what you need is how the four yields line up. Start from one fact: a discount bond's YTM is above its coupon, and a premium bond's YTM is below it. The SEC's own table shows it, with a 4% bond priced at 90 yielding 5.31% to maturity and the same bond priced at 110 yielding 2.84%. [VERIFY: sec_ib_corporate_bonds.txt (Bond A, Bond B, Bond C table)] Treasury states the same rule from the other side: when the YTM is greater than the interest rate, the price is below par; when it is less, the price is above par. [VERIFY: treasurydirect_understanding_pricing.txt (Bonds and Notes)]

Then reason through the rest:

- **Discount bond.** The buyer gets the coupon plus the climb from the price paid up to par. Current yield beats the coupon because the price is low. YTM beats current yield because it also counts that climb. YTC is highest, because a call at par hands over the same gain sooner, in fewer years.
- **Par bond.** No gain or loss to spread, so all four yields equal the coupon.
- **Premium bond.** Everything reverses. The buyer loses the premium by maturity, so current yield sits below the coupon, YTM below current yield, and YTC lowest of all, because the premium is lost over fewer years.

<!-- FACT-CHECK: discount bond ordering nominal < CY < YTM < YTC and premium ordering YTC < YTM < CY < nominal (call at par) | msrb_glossary_2013.txt YIELD TO CALL and YIELD TO MATURITY (premium or discount and time value); CURRENT YIELD examples; CUSHION BOND (premium bonds priced to the call show a lower yield to call); sec_ib_corporate_bonds.txt Bond B/Bond C table -->

Figure F6 puts the three cases side by side.

![Figure F6. Where nominal yield, current yield, YTM and YTC sit for discount, par and premium bonds.](../figures/src/f06-yield-ladder.svg "Figure F6"){width=6.5in}

*Figure: original illustration by the author.*

A memory hook: write the list nominal, current, YTM, YTC. For a **discount** bond, it runs from lowest to highest. For a **premium** bond, it runs from highest to lowest.

<!-- calc: ytm_ytc_rank price=920 par=1000 -> nominal<cy<ytm<ytc -->
<!-- calc: ytm_ytc_rank price=1080 par=1000 -> ytc<ytm<cy<nominal -->

### Practice set: the yield ladder (Q16-Q20)

**Q16.** A bond callable at par trades at a discount. Which list orders its yields from lowest to highest?

A. Yield to call, yield to maturity, current yield, then nominal yield
B. Nominal yield, yield to maturity, current yield, yield to call
C. Current yield, nominal yield, yield to maturity, yield to call
D. Nominal yield, current yield, yield to maturity, yield to call

### Answer key
**Q16: D** — Correct: below par, the coupon is the lowest yield, current yield is higher, YTM adds the climb to par, and YTC earns that climb in the fewest years [VERIFY: sec_ib_corporate_bonds.txt (Bond B: discount, YTM above coupon); msrb_glossary_2013.txt (YIELD TO CALL; CURRENT YIELD)]. Why not the others: A is the premium-bond order; B puts YTM below current yield, ignoring the gain from the discount; C puts current yield below the coupon, which happens only when the price is above par.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-yield-ladder -->

**Q17.** A 5% corporate bond, callable at par, trades at $1,080. Which of its yields is the lowest?

A. Its nominal yield
B. Its current yield
C. Its yield to call
D. Its yield to maturity

### Answer key
**Q17: C** — Correct: a premium bond loses its premium by the time it is redeemed, and a call at par makes that loss land in fewer years, so YTC is the lowest yield [VERIFY: msrb_glossary_2013.txt (YIELD TO CALL; CUSHION BOND)]. Why not the others: A is the highest yield on a premium bond, since the coupon ignores the premium paid; B sits below the coupon but above both yields that count the premium's loss; D spreads the premium's loss over more years than YTC does, so it is higher.

<!-- calc: ytm_ytc_rank price=1080 par=1000 -> ytc<ytm<cy<nominal -->

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-yield-ladder -->

**Q18.** A Treasury note's yield to maturity is higher than its interest rate. Where is the note priced?

A. Above par
B. At par
C. At its auction price plus accrued interest
D. Below par

### Answer key
**Q18: D** — Correct: when the yield to maturity is greater than the interest rate, the price is less than par value [VERIFY: treasurydirect_understanding_pricing.txt (Bonds and Notes)]. Why not the others: A is the case when the yield to maturity is below the interest rate; B requires the two rates to be equal; C mixes in an auction-day price and accrued interest, neither of which decides whether the note sits above or below par.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-yield-ladder -->

**Q19.** A bond trades exactly at par. How do its nominal yield, current yield and yield to maturity compare?

A. The nominal yield is the highest of the three
B. All three are equal
C. The yield to maturity is the highest of the three
D. The current yield is the lowest of the three

### Answer key
**Q19: B** — Correct: at par there is no discount to earn and no premium to lose, so the coupon, current yield and YTM are the same [VERIFY: sec_ib_corporate_bonds.txt (Bond A: 4.00% yield to maturity because it is not trading at either a premium or a discount)]. Why not the others: A describes a premium bond; C describes a discount bond; D fits a premium bond too, since current yield falls below the coupon only when the price is above par.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-yield-ladder -->

**Q20.** A customer is weighing a callable bond and wants the most conservative estimate of the return it could deliver. Which figure should the customer look at?

A. The current yield
B. The yield to worst
C. The nominal yield
D. The higher of the yield to maturity and the yield to call

### Answer key
**Q20: B** — Correct: yield to worst is whichever of YTM and YTC is lower, the most conservative potential return on a callable bond [VERIFY: finra_investor_bond_yield.txt (Yield to worst (YTW))]. Why not the others: A ignores the gain or loss at redemption and the chance of a call; C ignores the price paid altogether; D picks the more optimistic of the two figures, the opposite of conservative.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-yield-ladder -->

## Call and put features (2.1.2) {#ch06-call-put}

A **callable** bond lets the issuer pay it off before maturity. On a call, the issuer pays the call price, usually face value and sometimes a premium above it, plus accrued interest, and the interest then stops. [VERIFY: investor_gov_callable_bonds.txt (call price together with accrued interest)] The call price is written into the bond contract and is generally at or above par. [VERIFY: msrb_glossary_2013.txt (CALL PRICE)]

Issuers call when rates drop below the bond's coupon: like a homeowner refinancing a mortgage, they retire the expensive debt and borrow again more cheaply. That is good for the issuer and bad for you, because you get your money back just when new bonds pay less. Callable bonds therefore often pay a higher return than noncallable ones to make up for that risk. [VERIFY: investor_gov_callable_bonds.txt (higher annual return to compensate); sec_ib_corporate_bonds.txt (Call risk)] Chapter 11 files this under reinvestment and call risk.

Calls come in three main types. [VERIFY: investor_gov_callable_bonds.txt (three primary types of call features)]

| Type | What it does |
|---|---|
| Optional redemption | The issuer may redeem at its choice, often only after a set number of years. |
| Sinking fund redemption | The issuer must retire part or all of the issue on a fixed schedule. |
| Extraordinary redemption | The issuer may redeem early if a stated event occurs, such as the destruction of the project the bonds paid for. |

**Call protection** is the period, or the terms, that keep the issuer from calling early. If the issuer may not call a bond during its first ten years, the bond has ten years of call protection (a ten-year no-call); some bonds instead require a premium call price for an early call. [VERIFY: msrb_glossary_2013.txt (CALL PROTECTION)]

A **put** feature, also called a tender option, works the other way around. It gives the **bondholder** the right to make the issuer, or an agent acting for it, buy the bond back, usually at par, on set dates or after set events. [VERIFY: msrb_glossary_2013.txt (TENDER OPTION BOND: "put bonds" ... usually at par)] A call protects the issuer when rates fall; a put protects the holder, who can hand the bond back at par instead of selling it at a low price when rates rise.

Bonds can also be **convertible**: the holder may swap the bond for a set number of the issuer's common shares. Chapter 5 works the conversion ratio and parity in [Convertible securities and parity](#ch05-convertible).

### Practice set: call and put features (Q21-Q24)

**Q21.** An issuer has a callable 7% bond outstanding. Rates on comparable new bonds have since dropped to 5%. What is the issuer most likely to do?

A. Keep paying 7% until the bond matures
B. Raise the coupon to keep investors from selling
C. Call the bonds and refinance at the lower rate
D. Convert the bonds into its common stock

### Answer key
**Q21: C** — Correct: when current rates drop below a bond's coupon, the issuer can save money by calling the bond and issuing new debt at the lower rate [VERIFY: investor_gov_callable_bonds.txt (call when current interest rates drop)]. Why not the others: A passes up the saving the call feature exists to capture; B would raise the issuer's cost for no reason, and a coupon is fixed by the bond's terms; D treats conversion as the issuer's tool, when in a conventional convertible the holder usually decides.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-call-put -->

**Q22.** What risk does the holder of a callable bond face that the holder of an otherwise identical noncallable bond does not?

A. Getting principal back early, when new bonds pay less
B. Losing interest that has accrued since the last payment
C. Having the bond converted into stock without consent
D. Being paid behind the issuer's stockholders in a default

### Answer key
**Q22: A** — Correct: an issuer usually calls after rates fall, so the holder often has to reinvest the money at a lower, less attractive rate [VERIFY: investor_gov_callable_bonds.txt (reinvesting the money at a lower rate); sec_ib_corporate_bonds.txt (Call risk)]. Why not the others: B is wrong because a call pays accrued interest along with the call price; C describes a conversion, which is a different feature from a call; D reverses the order of payment, since bondholders rank ahead of stockholders.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-call-put -->

**Q23.** The terms of a bond say the issuer may not redeem it during the first ten years after issuance. What is this feature called?

A. Call protection
B. A sinking fund
C. A put option
D. An extraordinary redemption

### Answer key
**Q23: A** — Correct: limits on an issuer's right to call bonds for a period after issuance are call protection, as in a ten-year no-call [VERIFY: msrb_glossary_2013.txt (CALL PROTECTION)]. Why not the others: B requires the issuer to retire bonds on a schedule, the opposite of a ban; C is a right of the holder, not a limit on the issuer; D allows an early call when a stated event occurs.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-call-put -->

**Q24.** Which feature gives a bondholder the right to sell the bond back to the issuer, usually at par, on set dates?

A. A call feature
B. A sinking fund
C. A conversion feature
D. A put option

### Answer key
**Q24: D** — Correct: a put, or tender, option gives the holder the right to sell the bond back to the issuer or its agent, usually at par, on set dates or events [VERIFY: msrb_glossary_2013.txt (TENDER OPTION BOND)]. Why not the others: A is the issuer's right to redeem, not the holder's; B is the issuer's duty to retire bonds on a schedule; C swaps the bond for stock rather than returning it for cash.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-call-put -->

## Credit ratings (2.1.2) {#ch06-ratings}

The biggest worry for most bondholders is that the issuer will not pay on time. Credit rating agencies give their opinion of that risk by assigning a grade to a borrower's bonds, and they review and may change the grade as conditions change. [VERIFY: investor_gov_glossary_credit_rating_agencies.txt; sec_ib_corporate_bonds.txt (Credit rating agencies periodically review their bond ratings)]

Ratings split bonds into two groups:

- **Investment grade.** Bonds judged less likely to default. On the two common letter scales, that means BBB or higher on one, Baa or higher on the other. They tend to be issued at lower yields. [VERIFY: investor_gov_glossary_investment_grade_bond.txt]
- **Non-investment grade**, also called high-yield, speculative or junk bonds. Rated BB or lower (Ba or lower on the other scale), they generally pay higher rates to make up for greater credit risk. [VERIFY: investor_gov_glossary_high_yield_bond.txt; sec_ib_corporate_bonds.txt (non-investment grade bonds ... higher interest rates)]

A rating speaks to credit risk. It does not measure interest rate risk, which even U.S. Treasury bonds carry. [VERIFY: sec_ib_corporate_bonds.txt (interest rate risk, which is common to all bonds, even U.S. Treasury bonds)]

### Practice set: ratings (Q25-Q26)

**Q25.** On the rating scale that runs AAA, AA, A, BBB, BB and lower, which is the lowest rating that is still investment grade?

A. A
B. BB
C. BBB
D. B

### Answer key
**Q25: C** — Correct: investment-grade bonds are those rated BBB or above on that scale, or Baa or above on the other common scale [VERIFY: investor_gov_glossary_investment_grade_bond.txt]. Why not the others: A is investment grade but sits two steps above the lowest such rating; B is the top of the high-yield range; D is further down the high-yield range.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-ratings -->

**Q26.** Compared with investment-grade bonds, what do high-yield corporate bonds generally offer investors?

A. Higher interest rates to make up for higher default risk
B. Lower interest rates because they trade more often
C. A federal guarantee of principal if the issuer fails
D. A claim ahead of secured bonds in a bankruptcy

### Answer key
**Q26: A** — Correct: high-yield bonds carry lower ratings and higher credit risk, so they generally offer higher interest rates in return [VERIFY: investor_gov_glossary_high_yield_bond.txt; sec_ib_corporate_bonds.txt (non-investment grade bonds ... higher interest rates)]. Why not the others: B gets the rate direction wrong and invents a liquidity edge; C gives a corporate bond a government backing that no rating supplies; D confuses a bond's rating with its rank among creditors, which its terms decide.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-ratings -->

## U.S. Treasury securities (2.1.2) {#ch06-treasuries}

The Treasury Department issues Treasury securities, and the U.S. government's full faith and credit stands behind them, which is why they are treated as among the safest investments. Their interest is subject to federal income tax but exempt from state and local income taxes. [VERIFY: investor_gov_glossary_treasury_securities.txt; treasurydirect_notes.txt (Taxes)] Safe from default is not the same as safe from price changes: a Treasury bond sold before maturity still rises and falls with rates.

| Security | Term | How it pays |
|---|---|---|
| Treasury bill | 4 to 52 weeks [VERIFY: treasurydirect_bills.txt (four weeks to 52 weeks)] | Sold at a discount or at par; you receive face value at maturity, and the difference is your interest. [VERIFY: treasurydirect_bills.txt (Interest rate; Interest paid: When the bill matures)] |
| Treasury note | 2, 3, 5, 7 or 10 years [VERIFY: treasurydirect_notes.txt (Matures in)] | Fixed rate, paid every six months. [VERIFY: treasurydirect_notes.txt (Interest paid)] |
| Treasury bond | 20 or 30 years [VERIFY: treasurydirect_bonds.txt (Matures in)] | Fixed rate, paid every six months. [VERIFY: treasurydirect_bonds.txt (Interest paid)] |
| TIPS | 5, 10 or 30 years [VERIFY: treasurydirect_tips.txt (Matures in)] | Fixed rate, paid every six months on a principal that is adjusted for inflation. [VERIFY: treasurydirect_tips.txt] |

**Treasury bills** are the government's short-term money market paper. Because a bill pays no coupon, its whole return is the gap between the discounted price you pay and the face value you collect at maturity. [VERIFY: treasurydirect_understanding_pricing.txt (Bills)]

**TIPS** (Treasury Inflation-Protected Securities) protect against inflation through the principal. The principal rises with inflation, as measured by a version of the Consumer Price Index, and falls with deflation. The interest rate stays fixed, but it is paid on the adjusted principal, so the payments rise and fall too. At maturity you receive the adjusted principal or the original principal, whichever is greater. [VERIFY: treasurydirect_tips.txt (How TIPS protects you against inflation)] Any increase in principal during a year can add to that year's federal tax. [VERIFY: treasurydirect_tips.txt (Taxes)]

**STRIPS** (Separate Trading of Registered Interest and Principal of Securities) are made by separating a note, bond or TIPS into its parts. Each interest payment and the principal payment becomes its own zero-coupon security with one payment at its own maturity date. A bond with 10 years left, for example, becomes 21 separate securities: the principal plus 20 semiannual interest payments. Bills and floating rate notes cannot be stripped. STRIPS are bought, held and sold only through a financial institution, broker or dealer, not directly from Treasury. [VERIFY: treasurydirect_strips.txt (only through a financial institution; zero-coupon pieces)] The interest a STRIPS earns must be reported for tax in the year it is earned, even though no cash arrives until maturity. [VERIFY: treasurydirect_strips.txt (Each STRIPS is subject to taxes)]

**Auctions.** Treasury sells new securities at auction, and every auction is open to the public. [VERIFY: treasurydirect_how_auctions_work.txt (All auctions are open to the public)] There are two kinds of bids: [VERIFY: treasurydirect_how_auctions_work.txt (How do I bid?)]

- A **noncompetitive** bid agrees to accept whatever rate or yield the auction sets, up to $10 million per auction. Treasury fills these bids first.
- A **competitive** bid names the rate or yield the bidder will accept, up to 35% of the offering, and must go through a bank, broker or dealer.

Treasury accepts competitive bids from the lowest rate upward until the offering is filled, and every successful bidder receives the same rate as the highest accepted bid. [VERIFY: treasurydirect_how_auctions_work.txt (We hold the auction)] The minimum purchase is $100. [VERIFY: treasurydirect_notes.txt (Minimum purchase)]

### Practice set: Treasury securities (Q27-Q33)

**Q27.** How does an investor earn a return on a Treasury bill?

A. From a fixed coupon paid every six months
B. By paying less than face value and receiving face value at maturity
C. From a principal amount that rises and falls with the Consumer Price Index
D. From monthly payments of interest and principal

### Answer key
**Q27: B** — Correct: bills are sold at a discount or at par, and the difference between the price paid and the face value received at maturity is the interest [VERIFY: treasurydirect_bills.txt (Interest rate: "interest" is the difference)]. Why not the others: A describes Treasury notes and bonds; C describes TIPS; D describes a mortgage-backed pass-through, not a Treasury.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-treasuries -->

**Q28.** A customer wants a Treasury security with a 7-year term and a fixed rate paid every six months. Which security fits?

A. A Treasury note
B. A Treasury bill
C. A Treasury bond
D. TIPS

### Answer key
**Q28: A** — Correct: notes are sold in 2, 3, 5, 7 and 10-year terms and pay a fixed rate every six months [VERIFY: treasurydirect_notes.txt]. Why not the others: B lasts 52 weeks at most and pays no coupon; C is sold only in 20 and 30-year terms; D comes in 5, 10 and 30-year terms and pays on an inflation-adjusted principal.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-treasuries -->

**Q29.** Inflation raises the adjusted principal of a customer's TIPS. What happens to the customer's semiannual interest payment?

A. It stays the same, because the interest rate is fixed
B. It falls, because the real interest rate drops
C. It rises, since the fixed rate applies to more principal
D. It stops until the TIPS matures

### Answer key
**Q29: C** — Correct: the TIPS rate is fixed, but interest is paid on the adjusted principal, so a higher principal means a larger payment [VERIFY: treasurydirect_tips.txt (Because we pay interest on the adjusted principal)]. Why not the others: A ignores that the rate is applied to a changing principal; B invents a change in the rate, which is fixed at auction; D confuses TIPS with a zero-coupon security, while TIPS pay every six months.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-treasuries -->

**Q30.** Deflation over a TIPS's life leaves its adjusted principal below the original amount when it matures. What does the holder receive?

A. The lower, deflation-adjusted principal
B. Nothing until the price index recovers
C. The adjusted principal minus a deflation penalty
D. The original principal

### Answer key
**Q30: D** — Correct: at maturity a TIPS pays the greater of the adjusted principal and the original principal, so the holder never gets less than the original amount [VERIFY: treasurydirect_tips.txt (You never get less than the original principal)]. Why not the others: A is the result the TIPS terms rule out at maturity; B invents a delay that the terms do not allow; C invents a penalty and still pays less than the original amount.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-treasuries -->

**Q31.** Which statement about Treasury STRIPS is accurate?

A. Treasury bills are the most common security stripped
B. Each separated piece is a zero-coupon security with one payment
C. They can be bought directly from Treasury through TreasuryDirect
D. They pay interest every six months until maturity

### Answer key
**Q31: B** — Correct: stripping turns each interest payment and the principal into separate zero-coupon securities, each paying once when it matures [VERIFY: treasurydirect_strips.txt]. Why not the others: A is wrong because bills and floating rate notes cannot be stripped; C is wrong because STRIPS are held only through a financial institution, broker or dealer; D describes the original note or bond, not the stripped pieces.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-treasuries -->

**Q32.** How is the interest on a Treasury note taxed?

A. Exempt from both federal and state income tax
B. Taxed by the state but exempt from federal income tax
C. Exempt from all income tax if held to maturity
D. Taxed federally but exempt from state and local tax

### Answer key
**Q32: D** — Correct: Treasury interest is subject to federal income tax and exempt from state and local income taxes [VERIFY: treasurydirect_notes.txt (Taxes); investor_gov_glossary_treasury_securities.txt]. Why not the others: A adds a federal exemption that Treasuries do not have; B reverses which government taxes the interest; C invents a holding-period exemption.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-treasuries -->

**Q33.** A customer places a noncompetitive bid in a Treasury note auction. Which statement describes the bid?

A. It names the lowest yield the customer will accept
B. It may be for up to 35% of the offering amount
C. It is filled only after every competitive bid is filled
D. It accepts the auction's yield, up to $10 million

### Answer key
**Q33: D** — Correct: a noncompetitive bidder agrees to take the rate or yield set at the auction, with a maximum of $10 million per auction [VERIFY: treasurydirect_how_auctions_work.txt (Non-competitive Bidding)]. Why not the others: A describes a competitive bid, which names a rate; B is the limit for a competitive bid; C reverses the order, since Treasury accepts the noncompetitive bids first [VERIFY: treasurydirect_how_auctions_work.txt (We hold the auction)].

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-treasuries -->

## Agency, mortgage-backed and asset-backed securities (2.1.2) {#ch06-agency-mbs}

**Mortgage-backed securities (MBS)** give investors a claim on the cash flows from a pool of mortgage loans, most often on homes. Loans are bought from lenders, gathered into a pool, and securities are issued against the borrowers' payments of principal and interest, a process called securitization. [VERIFY: investor_gov_glossary_mbs_cmo.txt (securitization)]

Most MBS come from three issuers, and who stands behind each one matters: [VERIFY: investor_gov_glossary_mbs_cmo.txt (Ginnie Mae; Fannie Mae and Freddie Mac)]

- **Ginnie Mae** (Government National Mortgage Association) is a U.S. government agency. The U.S. government's full faith and credit stands behind its guarantee of timely payment.
- **Fannie Mae** and **Freddie Mac** are government-sponsored enterprises. They provide guarantees of their own and have special authority to borrow from the Treasury, but the government's full faith and credit does not stand behind them.
- Banks, brokerage firms and homebuilders also issue **private-label** MBS, with no agency behind them.

**Pass-throughs and CMOs.** The basic MBS is a pass-through certificate: each holder gets a pro rata share of all the principal and interest the homeowners pay. A **collateralized mortgage obligation (CMO)** carves the same pool's cash flows into several classes, called **tranches**, and pays them in a set order of priority. Each tranche can have its own principal, coupon, prepayment risk and maturity, which lets one pool serve investors with different goals. [VERIFY: investor_gov_glossary_mbs_cmo.txt (pass-through; tranches)]

**Prepayment and extension risk.** Homeowners can pay off their mortgages early, and they tend to do it when rates fall and refinancing gets cheaper. The MBS holder then gets principal back just when reinvesting it pays less. That is **prepayment risk**. [VERIFY: investor_gov_glossary_mbs_cmo.txt (prepayments); investor_gov_glossary_prepayment_risk.txt] When rates rise, the opposite happens: homeowners pay off more slowly than expected, the security stays outstanding longer, and its value falls. That is **extension risk**. [VERIFY: sec_edgar_mbs_etf_485bpos.txt (Extension Risk)] Either way, the holder of an MBS cannot know exactly when the principal will come back. Chapter 11 places both risks in the full list of investment risks.

**Asset-backed securities (ABS)** use the same idea with other kinds of debt. An ABS is paid mainly from the cash flows of a pool of receivables or other financial assets that turn into cash within a limited time. [VERIFY: ecfr_17cfr229_1101.txt ((c)(1) Asset-backed security)] Typical pools hold loans such as installment sale contracts or credit card receivables; a mortgage-backed security is the version backed by mortgages. [VERIFY: sec_edgar_mbs_etf_485bpos.txt (Asset-backed securities are bonds that are backed by a pool of assets)]

### Practice set: agency, mortgage-backed and asset-backed securities (Q34-Q38)

**Q34.** For which issuer's mortgage-backed securities does the U.S. government itself stand behind the payment guarantee?

A. Fannie Mae
B. Freddie Mac
C. Ginnie Mae
D. A bank issuing private-label MBS

### Answer key
**Q34: C** — Correct: Ginnie Mae is a U.S. government agency, and the government's full faith and credit stands behind its guarantee of timely payment [VERIFY: investor_gov_glossary_mbs_cmo.txt (Ginnie Mae; Fannie Mae and Freddie Mac)]. Why not the others: A is a government-sponsored enterprise with authority to borrow from the Treasury but without a full faith and credit backing; B has the same status as A; D has no government guarantee behind it.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-agency-mbs -->

**Q35.** Mortgage rates fall sharply, and many homeowners refinance. Which risk does this create for a holder of a mortgage-backed pass-through?

A. Extension risk
B. Price loss from rising interest rates
C. Prepayment risk
D. Currency risk

### Answer key
**Q35: C** — Correct: falling rates bring early payoffs, returning principal when the holder can only reinvest at lower rates, which is prepayment risk [VERIFY: investor_gov_glossary_mbs_cmo.txt (prepayments); investor_gov_glossary_prepayment_risk.txt]. Why not the others: A is the risk when rates rise and payoffs slow down; B is the danger when rates climb, while in this case rates fell; D concerns foreign currency moves, not U.S. mortgage payoffs.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-agency-mbs -->

**Q36.** Interest rates rise, and homeowners whose loans back a CMO tranche pay off their mortgages more slowly than expected. What happens to the tranche?

A. Its expected life lengthens and its value tends to fall
B. Its expected life shortens and principal comes back early
C. Nothing changes, because tranche maturities are fixed
D. It converts into a basic pass-through certificate

### Answer key
**Q36: A** — Correct: slower payoffs in a rising-rate market keep the security outstanding longer than expected and push its value down, which is extension risk [VERIFY: sec_edgar_mbs_etf_485bpos.txt (Extension Risk)]. Why not the others: B describes prepayment risk, which comes with falling rates; C ignores that homeowners' payoff speed drives when a tranche is repaid; D invents a change in structure that rate moves do not cause.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-agency-mbs -->

**Q37.** What most distinguishes a collateralized mortgage obligation from a basic mortgage pass-through?

A. The CMO is backed by a single large mortgage loan
B. The CMO pays a fixed coupon guaranteed by the Treasury
C. The pass-through divides cash flows among several tranches by priority
D. The CMO splits the pool's cash flows into tranches paid in order

### Answer key
**Q37: D** — Correct: a CMO distributes the pool's principal and interest to different classes, or tranches, according to a priority of payments [VERIFY: investor_gov_glossary_mbs_cmo.txt (pass-through; tranches)]. Why not the others: A describes a single loan, while both structures rest on pools of loans; B invents a Treasury guarantee; C reverses the two, since a pass-through gives every holder a pro rata share.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-agency-mbs -->

**Q38.** A trust holds a pool of credit card receivables and issues securities that are paid from the collections on those receivables. What has the trust issued?

A. Mortgage-backed securities
B. Collateralized mortgage obligations
C. Asset-backed securities
D. Debentures

### Answer key
**Q38: C** — Correct: securities paid mainly from the cash flows of a pool of receivables are asset-backed securities, and credit card receivables are a common pool [VERIFY: ecfr_17cfr229_1101.txt ((c)(1) Asset-backed security); sec_edgar_mbs_etf_485bpos.txt (credit card receivables)]. Why not the others: A requires a pool of mortgage loans; B is a tranched mortgage structure, so it needs mortgages too; D is an unsecured corporate bond backed by the issuer's general credit, not by a pool of assets.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-agency-mbs -->

## Corporate bonds (2.1.2) {#ch06-corporate}

Companies sell bonds to buy equipment, fund research, refinance debt, pay for acquisitions and more. [VERIFY: sec_ib_corporate_bonds.txt (Companies use the proceeds from bond sales)] The bond contract is called the **indenture**. It often contains **covenants** that limit credit risk, such as caps on new borrowing, and a **trustee** watches the company's compliance and acts for the bondholders if a covenant is broken. [VERIFY: sec_ib_corporate_bonds.txt (indenture; covenants; bond trustee)]

What a bondholder can claim in a default depends on the kind of bond: [VERIFY: sec_ib_corporate_bonds.txt (secured bond; debentures; senior or junior)]

- **Secured bonds** are backed by specific collateral such as property or equipment. If the company defaults, holders have a legal right to foreclose on that collateral.
- **Debentures** are unsecured. No collateral is pledged; they rest on the company's general credit and have a general claim on its assets and cash flows. [VERIFY: investor_gov_glossary_debentures.txt]
- **Senior** debentures are paid ahead of **junior (subordinated)** debentures. Chapter 5 shows the full payment order in [Order of liquidation](#ch05-liquidation).

Corporate bonds can also be zero-coupon. A buyer might pay $800 for a five-year zero with a $1,000 face value; the $200 difference, called original issue discount, is the interest. Investors generally must pay tax each year on a prorated share of that interest before they receive it. [VERIFY: sec_ib_corporate_bonds.txt (zero-coupon bonds; original issue discount, of $200)] A **convertible** corporate bond can be exchanged for the issuer's common stock; its math is in Chapter 5.

Corporate bonds sold to the public must be registered with the SEC. [VERIFY: investor_gov_bonds.txt (Avoiding fraud)]

### Practice set: corporate bonds (Q39-Q41)

**Q39.** A corporation issues a bond with no collateral pledged, backed only by its general credit. What is this bond called?

A. A secured bond
B. A collateralized mortgage obligation
C. An asset-backed security
D. A debenture

### Answer key
**Q39: D** — Correct: an unsecured bond backed only by the company's general credit is a debenture [VERIFY: investor_gov_glossary_debentures.txt; sec_ib_corporate_bonds.txt (unsecured and may be called debentures)]. Why not the others: A has specific collateral pledged to it; B is backed by a pool of mortgages; C is paid from a pool of receivables rather than the company's general credit.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-corporate -->

**Q40.** A company defaults on its bonds. Which bondholders have a legal right to foreclose on specific property pledged to them?

A. Holders of secured bonds
B. Holders of senior debentures
C. Holders of subordinated debentures
D. Holders of convertible debentures

### Answer key
**Q40: A** — Correct: a secured bond has specific collateral pledged, and on a default its holders can foreclose on that collateral [VERIFY: sec_ib_corporate_bonds.txt (secured bond ... foreclose on the collateral)]. Why not the others: B has a higher claim than junior debt but no pledged property; C ranks behind senior debentures and has no collateral either; D adds a conversion right but is still unsecured.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-corporate -->

**Q41.** An investor pays $750 for a newly issued 10-year zero-coupon corporate bond with a $1,000 face value. Which statement is accurate?

A. The $250 is interest, generally taxed yearly as it accrues
B. The bond pays interest every six months, like other corporate bonds
C. The investor receives $750 back when the bond matures
D. No tax can be due on the bond until it matures

### Answer key
**Q41: A** — Correct: a zero pays no coupons, so the gap between the $750 price and the $1,000 face value is the interest, and investors generally owe tax on a prorated share of it each year [VERIFY: sec_ib_corporate_bonds.txt (zero-coupon bonds; generally must pay taxes each year)]. Why not the others: B describes a coupon bond; C returns the purchase price instead of the $1,000 face value; D ignores the yearly tax on interest that has accrued but not been paid.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-corporate -->

## Money market instruments (2.1.2) {#ch06-money-market}

The **money market** is the market for short-term debt, borrowing and lending for a year or less. Its instruments are generally safe as to principal, and because they mature quickly, their prices move little when rates change. [VERIFY: investor_gov_glossary_money_markets.txt; richmondfed_imm_ch01_money_market.txt (periods of a year or less; high degree of safety of principal)] The exam names these instruments:

- **Treasury bills**, covered above: the government's short-term, discount securities.
- **Commercial paper (CP)**: short-term promissory notes issued mainly by corporations to raise cash for current needs, often as a cheaper alternative to bank loans. Maturities run up to 270 days and average about 30 days. CP with a maturity of 270 days or less does not have to be registered with the SEC. [VERIFY: fed_commercial_paper_about.txt (About Commercial Paper); usc_15_77c.txt ((a)(3) maturity not exceeding nine months)]
- **Bankers' acceptances (BAs)**: a time draft that a bank has accepted, which makes it the bank's own unconditional obligation. BAs arise most often from financing imports and exports; the bank pays out less than face value up front, and the holder collects face value at maturity. [VERIFY: richmondfed_imm_ch10_bankers_acceptances.txt (A bankers acceptance ... time draft drawn on and accepted by a bank; international trade)]
- **Certificates of deposit (CDs)**: a bank or credit union holds a fixed sum for a fixed period and pays interest. A CD at a federally insured bank is insured up to $250,000 per depositor, per insured bank, for each ownership category. [VERIFY: investor_gov_glossary_certificate_deposit.txt; fdic_understanding_deposit_insurance.txt ($250,000 per depositor, per FDIC-insured bank)] A **negotiable** CD can be sold to another party, who can resell it; a nonnegotiable CD generally must be held by the depositor until it matures. [VERIFY: richmondfed_imm_ch04_large_cds.txt (Negotiable CDs can be sold by depositors to other parties)] Some CDs are callable by the bank, but not by the holder. [VERIFY: investor_gov_glossary_callable_cds.txt]
- **Repurchase agreements (repos)**: one party sells securities and agrees to buy them back at a later date. Economically, a repo works like a loan backed by the securities as collateral; in a **reverse repo**, the roles are reversed. [VERIFY: nyfed_repo_reverse_repo.txt]

Like a Treasury bill, many money market instruments pay no coupon. They are issued at a discount, and the investor's return is the difference between the discounted price and the face value received at maturity. [VERIFY: investor_gov_glossary_discount_note.txt]

### Practice set: money market instruments (Q42-Q45)

**Q42.** Commercial paper is exempt from SEC registration if its maturity does not exceed how many days?

A. 90
B. 180
C. 270
D. 360

### Answer key
**Q42: C** — Correct: commercial paper is exempt from registration when its maturity is 270 days or less, the nine-month limit in the Securities Act exemption [VERIFY: fed_commercial_paper_about.txt (CP is exempt from SEC registration if its maturity does not exceed 270 days); usc_15_77c.txt ((a)(3))]. Why not the others: A is about the length of a 13-week Treasury bill, not the CP limit; B is about six months, the length of a 26-week bill; D stretches the limit to roughly a full year, past the nine-month cap.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-money-market -->

**Q43.** Which money market instrument most often arises from financing imports and exports?

A. Commercial paper
B. A bankers' acceptance
C. A repurchase agreement
D. A negotiable certificate of deposit

### Answer key
**Q43: B** — Correct: a bankers' acceptance is a time draft accepted by a bank, and acceptances arise most often in international trade [VERIFY: richmondfed_imm_ch10_bankers_acceptances.txt (Acceptances arise most often in connection with international trade)]. Why not the others: A is a corporation's own short-term note for its current cash needs; C is a sale of securities with an agreement to buy them back; D is a bank time deposit that can be resold, not a trade draft.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-money-market -->

**Q44.** A dealer sells Treasury securities to a counterparty and agrees to repurchase them the next day. What does this transaction most resemble economically?

A. A short-term loan secured by the securities
B. An outright sale with no further obligation on either side
C. An unsecured promissory note
D. A time deposit placed with a bank

### Answer key
**Q44: A** — Correct: a repo is economically similar to a loan with the securities serving as collateral [VERIFY: nyfed_repo_reverse_repo.txt]. Why not the others: B ignores the agreement to buy the securities back; C leaves out the securities that back the deal; D is a CD, which places money with a bank rather than trading securities.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-money-market -->

**Q45.** What lets the holder of a negotiable CD raise cash before the CD matures without asking the bank to end the deposit early?

A. The CD can be sold to another investor
B. The bank must redeem it on demand at face value
C. The FDIC buys back insured CDs at par
D. The holder can call the CD at any time

### Answer key
**Q45: A** — Correct: a negotiable CD can be sold by the depositor to another party, who can resell it, while a nonnegotiable CD generally must be held to maturity [VERIFY: richmondfed_imm_ch04_large_cds.txt (Negotiable CDs can be sold by depositors to other parties)]. Why not the others: B invents a duty to redeem on demand that a time deposit does not carry; C confuses deposit insurance, which covers a bank failure, with a buyback; D reverses the call right, which on a callable CD belongs to the bank [VERIFY: investor_gov_glossary_callable_cds.txt].

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch06-money-market -->
