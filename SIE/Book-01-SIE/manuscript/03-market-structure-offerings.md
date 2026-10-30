<!-- drafting-notes
Chapter 3, Market Structure and Offerings (SIE Task 6, 2026-10-13). 32 items, all s1
(outline 1.2.1 and 1.4). Figures F2 and F3 are placed here (placement lines from
figures/SOURCES.md). Accredited-investor thresholds are taught in Chapter 2; this
chapter only points to them. Generic roles are used instead of fictional issuer names.
Sources (tools/refcache): usc_15_77b/77c/77d/77e/77h/77j/77r/77w, ecfr_17cfr230_134/
144/144a/147/415/430/501/502/503/504/506, ecfr_17cfr229_508, ecfr_17cfr240_15c2_12,
ecfr_17cfr242_300, msrb_rule_g_11/g_32/g_34, msrb_529_customer_protection,
msrb_529_plan_basics, finra_notice_98_05, finra_rule_5250, investor_gov_primary_market,
investor_gov_secondary_market, investor_gov_blue_sky_laws, investor_gov_quiet_period,
investor_gov_reg_d, sec_ipo_investor_bulletin, sec_rule_144_fast_answer,
sec_tm_national_securities_exchanges. Hedged in print: the fourth market and
"secondary offering" (market usage, not rule definitions). Re-check at the Dec 7 lock week.
-->

# Chapter 3: Market Structure and Offerings

Chapter 2 introduced the people and organizations in the securities business. This chapter follows the money. First it maps the markets where securities change hands. Then it walks a new issue from the company that needs capital, through the firms that sell it, to the investors who buy it, and covers the filings, documents and exemptions that control each step.

## Primary and secondary markets (1.2.1) {#ch03-primary-secondary}

Every security begins life in the **primary market**. That is where an issuer, such as a corporation or a city, sells securities that did not exist before, and the issuer collects the money from that sale [VERIFY: investor_gov_primary_market.txt]. A company selling new shares to pay for a factory, or a school district selling bonds to build a gym, is raising capital in the primary market.

After that first sale, the securities belong to investors, who may sell them to other investors. Those later trades happen in the **secondary market**, the market for securities that already exist [VERIFY: investor_gov_secondary_market.txt]. The issuer is not a party to a secondary trade. When one investor sells shares to another, the seller gets the money, and the company whose name is on the shares gets nothing from that trade.

The two markets depend on each other. Investors are more willing to buy a new issue when they know they can sell it later, so a busy secondary market makes it easier for issuers to raise money in the primary market.

Figure F2 shows both markets side by side: money flows to the issuer only on the primary side.

![Figure F2. In the primary market the issuer raises money; in the secondary market investors trade with each other.](../figures/src/f02-primary-secondary-market.svg "Figure F2"){width=6.5in}

*Figure: original illustration by the author.*

### Practice set: primary and secondary markets (Q1-Q3)

**Q1.** A manufacturer issues brand-new shares in its first sale to outside investors, and the money from the sale goes to the company to build a new plant. In which market does this sale take place?

A. The fourth market
B. The primary market
C. The third market
D. The secondary market

### Answer key
**Q1: B** — Correct: a sale of newly issued securities in which the issuer collects the money is a primary-market sale [VERIFY: investor_gov_primary_market.txt]. Why not the others: A is direct trading between institutions in securities that already exist; C is over-the-counter trading in securities already listed on an exchange; D is where existing securities trade between investors, and the issuer collects nothing there.

<!-- TAG: s1 | OUTLINE: 1.2.1 | TEACH: ch03-primary-secondary -->

**Q2.** An investor sells 300 shares of a listed company's stock on an exchange, and another investor buys them. Who receives the money the buyer pays?

A. The investor who sold the shares
B. The exchange where the trade took place
C. The firms that underwrote the stock
D. The company that issued the shares

### Answer key
**Q2: A** — Correct: this is a secondary-market trade in existing shares, so the payment goes to the selling investor and the issuer is not a party [VERIFY: investor_gov_secondary_market.txt]. Why not the others: B treats the market as a party to the trade; an exchange brings buyer and seller together but does not receive the price; C mixes in the underwriters, whose role ended when the original offering was distributed; D confuses the trade with a primary-market sale; the issuer was paid only when it first sold the shares.

<!-- TAG: s1 | OUTLINE: 1.2.1 | TEACH: ch03-primary-secondary -->

**Q3.** Two years after its initial public offering, a company's stock has doubled in price through ordinary trading. What does the company receive directly from that rise?

A. Nothing, because the trades pay the selling investors
B. New capital equal to the gain on the shares it sold
C. A small share of each trade, paid through the exchange
D. A fee from each broker-dealer that makes a market in it

### Answer key
**Q3: A** — Correct: later trading takes place in the secondary market, where each sale pays the investor who sells, so the company receives nothing from the price change. Why not the others: B treats the IPO price as provisional; the issuer kept only what investors paid in the offering; C invents a payment; exchanges do not pass trade proceeds or fees to listed issuers; D has no basis; market makers earn the spread and pay issuers nothing, and Rule 5250 bars the reverse flow.

<!-- TAG: s1 | OUTLINE: 1.2.1 | TEACH: ch03-primary-secondary -->

## Where secondary trades happen (1.2.1) {#ch03-secondary-venues}

The outline names three kinds of secondary venue. Real trading mixes them, but the exam treats them as separate ideas.

- **Exchanges.** A national securities exchange is registered with the SEC and lists the securities that trade on it [VERIFY: sec_tm_national_securities_exchanges.txt; usc_15_77r.txt (b)(1)(A)]. Exchanges once ran mostly on a physical trading floor; today most of their matching is electronic, but the exam may still call an exchange a "physical" or "listed" market.
- **The over-the-counter (OTC) market.** OTC trading happens away from an exchange, through a network of broker-dealers. Many of those dealers act as market makers: they stand ready to buy at a quoted bid and sell at a quoted offer, and they profit from the gap between the two. The Exchange Act defines a market maker as a dealer that holds itself out as willing to buy and sell a security for itself on a regular basis [VERIFY: usc_15_78c.txt (a)(38); msrb_glossary_2013.txt (OVER-THE-COUNTER MARKET)]. FINRA Rule 5250 bars a member firm from accepting payment from an issuer for making a market in the issuer's stock [VERIFY: finra_rule_5250.txt].
- **Electronic venues.** Some systems bring buyers and sellers together by computer without registering as an exchange. Under the SEC's Regulation ATS, such a system is an **alternative trading system (ATS)** [VERIFY: ecfr_17cfr242_300.txt (a); ecfr_17cfr240_3a1_1.txt (a)(2)].

### Practice set: secondary-market venues (Q4-Q5)

**Q4.** Which statement describes the over-the-counter (OTC) market?

A. Issuers sell newly created securities and keep the money raised from investors
B. Large institutions trade blocks directly with each other, with no broker-dealer
C. Orders meet on the floor of a registered national exchange in a single auction
D. Dealers trade off-exchange, often with market makers quoting bids and offers

### Answer key
**Q4: D** — Correct: OTC trading runs through a network of broker-dealers rather than an exchange, and market makers stand ready to buy at their bid and sell at their offer [VERIFY: usc_15_78c.txt (a)(38); msrb_glossary_2013.txt (OVER-THE-COUNTER MARKET)]. Why not the others: A describes the primary market, not a trading venue for existing securities; B describes the fourth market, where no dealer stands between the two institutions; C describes exchange trading, the opposite of trading over the counter.

<!-- TAG: s1 | OUTLINE: 1.2.1 | TEACH: ch03-secondary-venues -->

**Q5.** A computer system brings together buyers' and sellers' orders for stocks, but it is not registered as a national securities exchange. Under SEC rules, what is this system?

A. A clearing agency
B. An alternative trading system (ATS)
C. A self-regulatory organization (SRO)
D. A transfer agent

### Answer key
**Q5: B** — Correct: Regulation ATS defines an alternative trading system as a system that brings buyers and sellers of securities together without being an exchange [VERIFY: ecfr_17cfr242_300.txt (a); ecfr_17cfr240_3a1_1.txt (a)(2)]. Why not the others: A names the firm that settles trades after they are made, not one that matches orders; C names a rule-writing body such as FINRA; a matching system does not become an SRO by matching orders; D names the firm that keeps an issuer's record of owners, not a trading venue.

<!-- TAG: s1 | OUTLINE: 1.2.1 | TEACH: ch03-secondary-venues -->

## The third and fourth markets (1.2.1) {#ch03-third-fourth}

Two more labels describe who is trading and where:

- **The third market** is OTC trading in securities that are listed on an exchange. A broker-dealer trading an exchange-listed stock away from that exchange is trading in the third market [VERIFY: finra_notice_98_05.txt].
- **The fourth market** is commonly described as trading directly between large institutions, such as pension funds and mutual funds, without a broker-dealer standing in the middle.

<!-- FACT-CHECK: fourth market = institutions trading directly, no broker-dealer | no primary definition found (finra.org, sec.gov, investor.gov, Fed searched 2026-10-13); outline-named: _reference_only/finra_sie_content_outline_2024.txt l.105; ruling path (b), HEDGED in print -->

"Third market" appears in FINRA's own notices. "Fourth market" is an industry label rather than a term defined in any rule, so expect the exam to test it only in this plain sense: institutions dealing with each other directly.

| Market | What trades | Who is on each side |
|---|---|---|
| Primary | a new issue | the issuer (through underwriters) and investors |
| Secondary | existing securities | investors, through broker-dealers and markets |
| Third | exchange-listed securities, traded OTC | broker-dealers off the exchange |
| Fourth | large blocks of securities | institutions dealing with each other directly |

### Practice set: third and fourth markets (Q6-Q7)

**Q6.** A pension fund sells a large block of an exchange-listed stock directly to a mutual fund, with no broker-dealer acting between them. In which market did this trade occur?

A. The third market
B. The primary market
C. The fourth market
D. The exchange market

### Answer key
**Q6: C** — Correct: trading directly between institutions with no broker-dealer in the middle is how the fourth market is commonly described. Why not the others: A needs a broker-dealer trading the listed stock over the counter; here no dealer took part; B involves the issuer selling new securities; neither fund is the issuer; D requires the order to execute on the exchange itself, which this trade avoided.

<!-- FACT-CHECK: fourth market definition | no primary definition found; outline-named _reference_only/finra_sie_content_outline_2024.txt l.105; ruling path (b), HEDGED in teaching -->
<!-- TAG: s1 | OUTLINE: 1.2.1 | TEACH: ch03-third-fourth -->

**Q7.** A broker-dealer buys shares of an exchange-listed stock from a customer and resells them over the counter, without sending either order to the exchange. Which market is this?

A. The third market
B. The municipal market
C. The primary market
D. The fourth market

### Answer key
**Q7: A** — Correct: over-the-counter trading in a security listed on an exchange is third-market trading [VERIFY: finra_notice_98_05.txt]. Why not the others: B covers state and local government debt, not a corporate stock listed on an exchange; C is where an issuer sells new securities; these shares were already outstanding; D requires institutions dealing directly with each other, not a broker-dealer trading with a customer.

<!-- TAG: s1 | OUTLINE: 1.2.1 | TEACH: ch03-third-fourth -->

## Who brings a new issue to market (1.4) {#ch03-underwriting-roles}

A company that wants to raise money rarely sells its securities to the public itself. It hires an **investment bank** to act as **underwriter**. The underwriter manages the offering for the issuer, recommends an offering price, and sells the securities [VERIFY: sec_ipo_investor_bulletin.txt].

A large issue is usually too big for one firm, so several underwriters join together in an **underwriting syndicate**. The syndicate buys the securities from the issuer and distributes them [VERIFY: msrb_rule_g_11.txt]. One firm, the **managing underwriter** (also called the syndicate manager), leads the deal: it negotiates with the issuer, keeps the order book and allocates the securities among the members [VERIFY: msrb_rule_g_11.txt].

To reach more investors, the manager may add a **selling group**. Selling-group dealers help distribute the issue, but they are not members of the syndicate [VERIFY: msrb_rule_g_11.txt]. A syndicate member shares the underwriting commitment; a selling-group dealer only sells.

A municipal issuer may also hire a **municipal advisor** (Chapter 2). On a bond deal the advisor sits on the issuer's side of the table; the underwriters are the firms that buy and resell the bonds.

Figure F3 traces a new issue from the issuer, through the syndicate and the selling group, to investors.

![Figure F3. How a syndicate and a selling group move a new issue from the issuer to investors.](../figures/src/f03-underwriting-syndicate.svg "Figure F3"){width=6.5in}

*Figure: original illustration by the author.*

### Practice set: underwriting roles (Q8-Q10)

**Q8.** In a syndicated offering, which firm deals with the issuer for the whole group, runs the book of orders and decides how much each member gets?

A. A selling-group dealer
B. The issuer's transfer agent
C. A syndicate member with the smallest share
D. The managing underwriter

### Answer key
**Q8: D** — Correct: the syndicate manager leads the deal for the syndicate, including the order book and allocations [VERIFY: msrb_rule_g_11.txt]. Why not the others: A only helps distribute the issue and is not a member of the syndicate it would be allocating to; B records who owns the securities after the sale and plays no part in allocating them; C is a participant that buys its share of the issue, not the firm that runs the deal.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-underwriting-roles -->

**Q9.** How does a dealer in a selling group differ from a member of the underwriting syndicate?

A. It leads the offering and allocates the securities among the members
B. It buys the whole issue from the issuer before any member can resell
C. It advises the issuer on the deal's terms and never sells to investors
D. It helps sell the issue but bears none of the risk of buying it

### Answer key
**Q9: D** — Correct: selling-group dealers assist in distributing the issue but are not syndicate members, so they do not share the syndicate's commitment to the issuer [VERIFY: msrb_rule_g_11.txt]. Why not the others: A describes the managing underwriter, not a selling-group dealer; B describes the syndicate's firm-commitment purchase, which a selling-group dealer does not make; C describes an advisory role; selling to investors is the whole job of a selling-group dealer.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-underwriting-roles -->

**Q10.** A private company decides to raise money by selling stock to the public for the first time. Which firm would normally help it choose the timing, recommend a price and organize the sale?

A. A clearing corporation such as DTCC
B. An investment bank acting as underwriter
C. The SEC's staff reviewing the filing
D. The stock's future transfer agent

### Answer key
**Q10: B** — Correct: the underwriter, an investment bank, helps the issuer plan the offering, recommends the price and runs the sale [VERIFY: sec_ipo_investor_bulletin.txt]. Why not the others: A settles trades after the fact and plays no part in planning or pricing an issue; C confuses disclosure review with deal work; the SEC does not price or sell an issue; D keeps ownership records once shares exist; it does not plan or sell the offering.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-underwriting-roles -->

## Firm commitment and best efforts (1.4) {#ch03-firm-best-efforts}

The underwriting agreement says who carries the risk if investors do not buy the whole issue. SEC disclosure rules sort the arrangements into two types [VERIFY: ecfr_17cfr229_508.txt]:

- **Firm commitment.** The underwriters agree to buy the entire issue from the issuer and resell it. They act as **principals**. If part of the issue does not sell, the underwriters own it, so the issuer gets its money either way.
- **Best efforts.** The underwriters agree only to try to sell the issue, and they pay for only what they manage to sell to the public. They act as the issuer's **agents**. Unsold securities stay with the issuer.

Some best-efforts deals add a condition, such as canceling the whole offering if a minimum amount is not sold. The idea to hold on to is simple: in a firm commitment the underwriter bears the risk of unsold securities, and in a best-efforts deal the issuer does.

### Practice set: firm commitment and best efforts (Q11-Q13)

**Q11.** Under which arrangement do the underwriters purchase all of the securities from the issuer and absorb the loss on any they cannot resell?

A. Firm commitment
B. Shelf registration
C. Best efforts
D. Private placement

### Answer key
**Q11: A** — Correct: in a firm commitment the underwriters commit to buy the whole issue whether or not they can resell it, so any unsold securities are theirs [VERIFY: ecfr_17cfr229_508.txt]. Why not the others: B is a way of registering securities for later sale, not an underwriting commitment; C obliges the underwriters to pay only for what they sell, so the issuer keeps the unsold securities; D is a sale exempt from registration and says nothing about who bears unsold securities.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-firm-best-efforts -->

**Q12.** An offering is underwritten on a best-efforts basis with no minimum-sale condition. By the end of the offering period, 70% of the shares have been sold. What happens to the other 30%?

A. The SEC cancels the whole offering and orders every buyer refunded
B. The underwriter must buy them for its own account at the offering price
C. The selling group must buy them at a discount and hold them to resell
D. The issuer keeps them unsold, and the underwriter need not buy them

### Answer key
**Q12: D** — Correct: in a best-efforts deal the underwriters pay for only the securities they sell to the public, so the shortfall stays with the issuer [VERIFY: ecfr_17cfr229_508.txt]. Why not the others: A invents an SEC role; only an agreed minimum condition, which this deal lacks, would cancel it; B describes a firm commitment, which this offering is not; C gives the selling group a commitment it never has; it only helps distribute.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-firm-best-efforts -->

**Q13.** An underwriter sells an issue as the issuer's agent and is paid only on the shares it actually places with investors. Which description fits?

A. A best-efforts offering, with the underwriter acting as agent
B. A firm-commitment offering, with the underwriter acting as agent
C. A firm-commitment offering, with the underwriter acting as principal
D. A best-efforts offering, with the underwriter acting as principal

### Answer key
**Q13: A** — Correct: an underwriter that pays for only what it sells is acting as the issuer's agent in a best-efforts arrangement [VERIFY: ecfr_17cfr229_508.txt]. Why not the others: B pairs a firm commitment with an agency role; a firm commitment makes the underwriter a principal; C would have the underwriter buy the whole issue, which this one does not; D pairs best efforts with a principal role; an underwriter that buys nothing is an agent.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-firm-best-efforts -->

## Public and private offerings (1.4) {#ch03-offering-types}

A **public offering** is registered with the SEC and can be sold to anyone. A **private offering**, or private placement, goes only to a restricted set of purchasers and relies on an exemption from registration; Regulation D, covered below, is the usual route.

Public offerings come in three common forms:

- **Initial public offering (IPO).** A company whose shares have never traded publicly sells shares to the public for the first time.
- **Follow-on offering.** As the term is commonly used, a company that is already public sells additional new shares to raise more capital. The money goes to the company, and existing holders own a smaller percentage of it.
- **Secondary offering.** Existing holders, such as founders or early investors, sell shares they already own in a registered offering. The money goes to those selling holders, not to the company. A prospectus names them as selling shareholders [VERIFY: sec_ipo_investor_bulletin.txt].

Take care with the word "secondary" here. A secondary *offering* is a registered sale by existing holders. The secondary *market* is ordinary trading between investors. In everyday market talk, "secondary offering" is also used loosely for any offering after the IPO, but the exam keeps the two apart: a follow-on raises money for the company, and a secondary offering raises money for the selling holders.

### Practice set: types of offerings (Q14-Q15)

**Q14.** In a registered offering, a company's founder sells 2 million shares she already owns, and the company sells no new shares. Which statement is correct?

A. The founder receives the money, and it is an initial public offering
B. The founder receives the money, and it is a secondary offering
C. The company receives the money, and it is a secondary offering
D. The company receives the money, and it is a follow-on offering

### Answer key
**Q14: B** — Correct: existing holders selling their own shares in a registered offering is a secondary offering, and the selling holders receive the money [VERIFY: sec_ipo_investor_bulletin.txt]. Why not the others: A names the right recipient but the wrong type; an IPO is the company's first public sale of its own shares; C names the right offering type but sends the money to the company, which sold nothing; D would require the company to sell new shares, and it sold none.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-offering-types -->

**Q15.** Which offering is sold to a limited group of buyers under an exemption, rather than registered for sale to the public?

A. A shelf takedown
B. A follow-on offering
C. An initial public offering
D. A private placement

### Answer key
**Q15: D** — Correct: a private placement is an unregistered sale to a limited group of buyers relying on an exemption, usually Regulation D [VERIFY: investor_gov_reg_d.txt]. Why not the others: A sells securities that were registered in advance under Rule 415, so it is a registered sale; B is a registered public sale of new shares by a company that is already public; C is registered with the SEC and sold to the general public.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-offering-types -->

## Registration and the cooling-off period (1.4) {#ch03-registration}

The Securities Act of 1933 is the law for new issues. Unless an exemption applies, a security may not be sold until the issuer's SEC registration statement is in effect [VERIFY: usc_15_77e.txt]. The registration statement carries the information the Act requires, and the prospectus is the part that investors receive [VERIFY: usc_15_77j.txt].

A registered offering moves through three stages:

1. **Pre-filing.** The issuer and its underwriters prepare the registration statement. Generally, no offers may be made yet [VERIFY: usc_15_77e.txt].
2. **The cooling-off period.** This runs from filing until the registration statement becomes effective. Absent an earlier date chosen by the SEC, registration becomes effective on the twentieth day after filing, and an amendment starts that count again [VERIFY: usc_15_77h.txt]. During this period firms may take indications of interest. A customer's interest is not a purchase: it can be withdrawn at any time before the sale is confirmed after the effective date [VERIFY: ecfr_17cfr230_134.txt]. Firms may also hand out a **preliminary prospectus**. That document leaves out the final offering price and is often called a "red herring" [VERIFY: ecfr_17cfr230_430.txt]. A limited announcement that gives only basic facts about the offering, often called a tombstone, is also allowed [VERIFY: ecfr_17cfr230_134.txt]. No sales may be made, and no payment taken, until the registration is effective [VERIFY: usc_15_77e.txt (a); ecfr_17cfr230_134.txt (d)].
3. **Effective date and after.** Sales may now be confirmed. Buyers receive the **final prospectus**, which includes the price.

The communication limits around filing are often called the quiet period. The term is not defined in the securities laws, but it covers at least the time from filing until the SEC staff declares the registration effective [VERIFY: investor_gov_quiet_period.txt].

One more rule matters on the exam. An effective registration does not mean the SEC has approved the security or found the prospectus accurate, and Section 23 of the Act makes it unlawful to tell a customer that it does [VERIFY: usc_15_77w.txt]. The SEC reviews disclosure. It does not judge whether an investment is good.

### Practice set: registration and the cooling-off period (Q16-Q18)

**Q16.** Under Section 8(a) of the Securities Act, unless the SEC sets an earlier date, a registration statement becomes effective on which day after it is filed?

A. The 10th day
B. The 15th day
C. The 20th day
D. The 30th day

### Answer key
**Q16: C** — Correct: Section 8(a) makes a registration statement effective on the twentieth day after filing unless the SEC sets an earlier date [VERIFY: usc_15_77h.txt]. Why not the others: A is half the statutory period; B is shorter than the period the Act sets; D is longer than the period the Act sets.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-registration -->

**Q17.** During the cooling-off period of a registered offering, which of these may a registered representative do?

A. Give an interested customer a preliminary prospectus that omits the price
B. Accept the customer's payment so the shares are reserved for the customer
C. Confirm a sale to the customer once the customer signs an order form
D. Send a letter telling the customer the shares should rise after the offering

### Answer key
**Q17: A** — Correct: a preliminary prospectus that leaves out the offering price may be used before the registration is effective [VERIFY: ecfr_17cfr230_430.txt]. Why not the others: B breaks the ban on taking payment before the registration is effective; C is a sale, and no sale may be made until the registration is effective; D is a sales pitch the cooling-off rules do not allow, and it predicts performance.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-registration -->

**Q18.** A registration statement has just been declared effective. A representative tells a customer, "The SEC has approved this stock, so the risks are low." What is wrong with this statement?

A. An effective registration is not SEC approval, and claiming it is unlawful
B. Only the timing, because SEC approval comes when the shares start trading
C. Only the source, because state regulators rather than the SEC approve stocks
D. Nothing, because effectiveness means the SEC checked the issuer's business

### Answer key
**Q18: A** — Correct: Section 23 of the Securities Act makes it unlawful to represent that an effective registration means the SEC has found the filing accurate or approved the security [VERIFY: usc_15_77w.txt]. Why not the others: B assumes approval arrives later; the SEC never approves securities at any stage; C moves the false approval claim to the states; the problem is the claim of approval itself; D repeats the error; the SEC reviews disclosure and does not vouch for the business.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-registration -->

## Shelf registration (1.4) {#ch03-shelf}

An issuer that expects to raise money more than once can register a quantity of securities in advance and sell portions later, when it needs capital or when market conditions suit it. This is **shelf registration**, under SEC Rule 415 [VERIFY: ecfr_17cfr230_415.txt]. The securities sit "on the shelf" until the issuer takes some down.

For the common types of shelf offering, Rule 415 allows sales for up to three years after the registration statement first becomes effective; after that the issuer files a new registration statement [VERIFY: ecfr_17cfr230_415.txt]. The benefit is speed: once the shelf is effective, the issuer can sell quickly without starting a full registration each time.

### Practice set: shelf registration (Q19-Q20)

**Q19.** A large company files with the SEC now to cover $2 billion of debt securities, planning to sell portions over time whenever it needs money. What is this approach called?

A. A Rule 144 sale
B. An intrastate offering
C. A Regulation D offering
D. Shelf registration

### Answer key
**Q19: D** — Correct: registering securities in advance and selling them in portions later is shelf registration under Rule 415 [VERIFY: ecfr_17cfr230_415.txt]. Why not the others: A covers resales of restricted and control securities, not an issuer's own registered sales; B is an exemption for sales within one state, not a registration held for later use; C is an unregistered private placement, not a registration for later sales.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-shelf -->

**Q20.** For the common types of shelf offering covered by Rule 415(a)(5), for up to how long after the registration statement first becomes effective may the securities be sold?

A. One year
B. Two years
C. Three years
D. Five years

### Answer key
**Q20: C** — Correct: Rule 415(a)(5) allows those shelf securities to be sold for up to three years after the initial effective date [VERIFY: ecfr_17cfr230_415.txt]. Why not the others: A is a third of the period the rule allows; B is shorter than the period the rule allows; D is longer than the period the rule allows before a new registration is needed.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-shelf -->

## Offering documents and delivery (1.4) {#ch03-offering-documents}

Each kind of new issue has its own disclosure document:

| Offering | Document | Rule source |
|---|---|---|
| Registered corporate offering, mutual fund shares | **Prospectus** | Securities Act of 1933 [VERIFY: usc_15_77j.txt] |
| New municipal bonds or notes | **Official statement** | SEC Rule 15c2-12 and MSRB Rule G-32 [VERIFY: ecfr_17cfr240_15c2_12.txt] |
| Municipal fund securities, such as a 529 savings plan | **Program disclosure document** (also called a plan disclosure document) | MSRB [VERIFY: msrb_529_plan_basics.txt] |

Municipal securities are exempt from SEC registration, so they have no prospectus. Their offering document is the official statement. Under MSRB Rule G-32, a dealer selling a new municipal issue must deliver the official statement no later than the day the customer's trade settles [VERIFY: msrb_rule_g_32.txt].

A 529 savings plan is a municipal fund security. The MSRB treats its program disclosure document as the plan's official statement [VERIFY: msrb_529_customer_protection.txt]. It explains what the plan invests in, what it charges and how it is taxed.

### Practice set: offering documents (Q21-Q23)

**Q21.** A dealer is selling bonds from a new issue by a city's water authority. Which disclosure document goes to the buyers?

A. A notice on Form D
B. A notice on Form 144
C. The official statement
D. A prospectus filed with the SEC

### Answer key
**Q21: C** — Correct: a new municipal issue is disclosed in an official statement, which the dealer delivers under MSRB Rule G-32 [VERIFY: msrb_rule_g_32.txt]. Why not the others: A is the Regulation D notice for private placements, not a municipal disclosure document; B is the notice an affiliate files before selling under Rule 144; D applies to registered offerings; municipal securities are exempt from SEC registration.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-offering-documents -->

**Q22.** A customer is investing in a state's 529 college savings plan through a broker-dealer. Which document describes the plan's investment options, fees and tax features?

A. The plan's Form D notice
B. A tombstone announcement
C. A preliminary prospectus
D. The program disclosure document

### Answer key
**Q22: D** — Correct: a 529 savings plan describes itself in a program disclosure document, which the MSRB treats as the plan's official statement [VERIFY: msrb_529_customer_protection.txt]. Why not the others: A is the Regulation D notice for private placements, which a 529 plan is not; B only announces basic facts about an offering and does not describe a plan's options or fees; C is a registered offering's document before effectiveness; a 529 plan is a municipal fund security.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-offering-documents -->

**Q23.** Under MSRB Rule G-32, by when must a dealer selling a new municipal issue deliver the official statement to the customer?

A. Before the customer places an order
B. By the end of the trade date
C. No later than settlement of the trade
D. Within 90 days after settlement

### Answer key
**Q23: C** — Correct: Rule G-32 sets settlement of the trade as the latest point for getting the official statement to the customer [VERIFY: msrb_rule_g_32.txt]. Why not the others: A sets a deadline earlier than the rule requires; B sets the trade date as the deadline, which is earlier than the rule requires; D allows delivery after settlement, which is later than the rule permits.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-offering-documents -->

## Prospectus delivery and other offering rules (1.4) {#ch03-offering-rules}

The outline lists several more rules for new issues. Each needs only a short note.

- **Delivering the final prospectus.** Under Section 5(b) of the Securities Act, a security sold in a registered offering must be accompanied or preceded by a final prospectus that meets Section 10 [VERIFY: usc_15_77e.txt]. For most registered offerings, SEC Rule 172 treats that duty as met once the registration is effective and the final prospectus has been filed with the SEC, where buyers can read it; this is often called "access equals delivery" [VERIFY: ecfr_17cfr230_172.txt].
- **Summary prospectus (Rule 431).** When the registration form allows it, an issuer may use a summary prospectus, a shortened version of the registration information. It must tell readers where they can get the complete prospectus [VERIFY: ecfr_17cfr230_431.txt]. Mutual funds use a different summary format (Chapter 9).
- **Free writing prospectus (Rules 164 and 433).** Once the registration statement is filed, the issuer and the underwriters may use written offering material other than the prospectus itself, such as a term sheet or slides, known as a free writing prospectus [VERIFY: ecfr_17cfr230_164.txt]. It must meet Rule 433's conditions, including a legend telling readers where to find the full prospectus [VERIFY: ecfr_17cfr230_433.txt].
- **Mergers and reclassifications (Rule 145).** When a merger, consolidation, reclassification or transfer of assets is put to a shareholder vote and the deal would give the holders new or different securities, Rule 145 treats the vote as an offer and sale of those securities. The Securities Act's registration rules then apply unless an exemption covers the deal [VERIFY: ecfr_17cfr230_145.txt].
- **Disclosing the firm's own interest (FINRA Rule 2269).** A firm acting as broker for a customer in a security whose primary or secondary distribution the firm is taking part in, or in which it has a financial interest, must tell the customer so in writing at or before completion of the trade [VERIFY: finra_rule_2269.txt].
- **CUSIP numbers (MSRB Rule G-34).** The underwriter of a new municipal issue, or the municipal advisor in a competitive sale, must apply for CUSIP numbers, the standard identifiers assigned to the new bonds [VERIFY: msrb_rule_g_34.txt].

### Practice set: delivery and offering rules (Q24-Q25)

**Q24.** A company's shareholders are asked to vote on a merger in which their shares would be exchanged for newly issued shares of the acquiring company. How does SEC Rule 145 treat the acquirer's shares in this exchange?

A. As a corporate event outside the Securities Act entirely
B. As an offer and sale of securities, so registration rules apply
C. As exempt securities, because holders vote rather than pay cash
D. As a private placement that Regulation D exempts automatically

### Answer key
**Q24: B** — Correct: Rule 145 treats a shareholder vote on a merger that delivers new securities as an offer and sale of those securities, so the Securities Act's registration requirements apply unless an exemption covers it [VERIFY: ecfr_17cfr230_145.txt]. Why not the others: A ignores Rule 145, which brings these exchanges within the Act; C treats the vote as a reason for exemption; Rule 145 treats the vote itself as the investment decision; D invents an automatic exemption; Regulation D has its own conditions and is not triggered by a merger vote.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-offering-rules -->

**Q25.** A broker-dealer is in the selling group for a new stock issue and, acting as broker, buys shares of that issue for a customer. Under FINRA Rule 2269, what must the firm do?

A. Obtain the issuer's written consent before accepting the order
B. Notify the customer in writing by completion of the trade
C. Tell the customer by phone within 30 days after the trade settles
D. Nothing beyond normal practice, because the issue is registered

### Answer key
**Q25: B** — Correct: Rule 2269 requires a firm acting as broker in a security whose distribution it is taking part in to give the customer written notice of that participation at or before completing the transaction [VERIFY: finra_rule_2269.txt]. Why not the others: A invents a consent requirement; the duty runs to the customer, not the issuer; C allows oral notice after the trade; the rule calls for written notice by completion of the trade; D treats SEC registration as satisfying a separate FINRA disclosure duty that it does not cover.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-offering-rules -->

## Exempt securities and exempt transactions (1.4) {#ch03-exemptions}

Not every sale needs SEC registration. The Securities Act gives two kinds of relief.

**Exempt securities** never need registration, because of what they are or who issued them. Section 3 of the Act lists them [VERIFY: usc_15_77c.txt]. The ones the exam likes:

- U.S. government securities, including those the government backs, and municipal securities from states, cities, counties and other local governments;
- securities a bank issues, or that a bank has promised to pay;
- short-term notes such as commercial paper that mature within nine months of issuance [VERIFY: usc_15_77c.txt];
- insurance policies and annuity contracts issued by an insurer that a state insurance regulator supervises [VERIFY: usc_15_77c.txt]. Variable annuities are treated differently (Chapter 9).

**Exempt transactions** are sales that need no registration because of how they are made, even though the security itself is not exempt. Section 4 of the Act exempts, among others, an issuer's sale that does not involve a public offering [VERIFY: usc_15_77d.txt]. Regulation D builds on that exemption.

One more exemption turns on geography. An issue sold entirely within one state, to residents of the state where the issuer is based and does business, is exempt [VERIFY: usc_15_77c.txt]. SEC Rule 147 sets the conditions, including a six-month period during which buyers may resell only to residents of that state [VERIFY: ecfr_17cfr230_147.txt]. An intrastate offering still has to satisfy that state's own securities law.

### Practice set: exemptions (Q26-Q27)

**Q26.** Which of these securities needs no Securities Act registration because of what it is?

A. A bond issued by a county to build a jail
B. A 20-year corporate bond sold to investors nationwide
C. Common stock sold to the public in a company's IPO
D. Shares of a newly launched open-end mutual fund

### Answer key
**Q26: A** — Correct: municipal securities from states and local governments are exempt securities under Section 3 of the Act [VERIFY: usc_15_77c.txt]. Why not the others: B is a non-exempt corporate security that needs registration for a public sale; C is a non-exempt corporate security that must be registered before a public sale; D are investment company shares, which are registered with the SEC.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-exemptions -->

**Q27.** Under Section 3(a)(3) of the Securities Act, short-term notes such as commercial paper are exempt from registration when their maturity at issuance does not exceed which limit?

A. 90 days
B. Six months
C. Nine months
D. One year

### Answer key
**Q27: C** — Correct: Section 3(a)(3) exempts notes arising from current transactions with a maturity at issuance of no more than nine months [VERIFY: usc_15_77c.txt]. Why not the others: A is a third of the limit in the statute; B is shorter than the limit in the statute; D is longer than the limit in the statute.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-exemptions -->

## Regulation D private placements (1.4) {#ch03-reg-d}

Regulation D lets issuers raise money without registering the offering with the SEC, provided they meet its conditions [VERIFY: investor_gov_reg_d.txt]. Chapter 2 defines the **accredited investor**, the buyer Regulation D is built around. Three rules matter here:

- **Rule 504** allows offerings of up to $10 million in a 12-month period [VERIFY: ecfr_17cfr230_504.txt].
- **Rule 506(b)** has no dollar cap. It allows sales to any number of accredited investors and to no more than 35 purchasers who are not accredited [VERIFY: ecfr_17cfr230_506.txt (b)(2)(i); ecfr_17cfr230_501.txt (e)(1)(iv)]. The issuer may not use general solicitation or general advertising to find buyers [VERIFY: ecfr_17cfr230_502.txt].
- **Rule 506(c)** permits general solicitation, such as advertising on a website. In exchange, every purchaser must be an accredited investor, and the issuer must take reasonable steps to verify that status [VERIFY: ecfr_17cfr230_506.txt].

An issuer relying on Regulation D has 15 calendar days from its first sale to file a short notice with the SEC on Form D [VERIFY: ecfr_17cfr230_503.txt]. Form D is a notice, not a registration statement.

### Practice set: Regulation D (Q28-Q29)

**Q28.** In an offering under Rule 506(b) of Regulation D, how many purchasers who are not accredited investors may the issuer sell to?

A. None
B. No more than 25
C. No more than 35
D. Any number, if each gets a prospectus

### Answer key
**Q28: C** — Correct: Rule 506(b) limits an offering to no more than 35 purchasers who are not accredited investors [VERIFY: ecfr_17cfr230_506.txt (b)(2)(i); ecfr_17cfr230_501.txt (e)(1)(iv)]. Why not the others: A describes Rule 506(c), where every purchaser must be accredited; B understates the number the rule allows; D turns a private placement into a public offering; Regulation D sales use no registered prospectus.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-reg-d -->

**Q29.** An issuer wants to advertise its private offering on its website and still avoid SEC registration. Under Regulation D, which approach permits this?

A. Form D, if it is filed before the website goes live
B. Rule 147, if the website names the issuer's home state
C. Rule 506(b), if the issuer files Form D before the first sale
D. Rule 506(c), if every buyer is accredited and the issuer verifies it

### Answer key
**Q29: D** — Correct: Rule 506(c) allows general solicitation provided all purchasers are accredited investors and the issuer takes reasonable steps to verify that status [VERIFY: ecfr_17cfr230_506.txt]. Why not the others: A is only a notice filed after the first sale; it does not permit advertising; B is the intrastate exemption, and a public website reaches buyers in every state; C keeps the ban on general solicitation, and filing Form D early does not lift it.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-reg-d -->

## Rule 144 and Rule 144A at a glance (1.4) {#ch03-rule-144}

Rule 144 sets the conditions for selling two kinds of stock into the public market without registration [VERIFY: sec_rule_144_fast_answer.txt]:

- **Restricted securities** were bought in an unregistered sale, such as a private placement.
- **Control securities** are held by an **affiliate** of the issuer, such as an officer, a director or a large holder, even if those shares were bought in the open market.

The main conditions, at outline depth:

- **Holding period for restricted securities.** When the issuer has been subject to SEC reporting requirements for at least 90 days, the minimum is six months; when it has not, the minimum is one year [VERIFY: ecfr_17cfr230_144.txt].
- **Volume limit for affiliates.** In any three months, an affiliate may sell no more than the greater of 1% of the shares of that class outstanding or the average weekly reported trading volume over the four calendar weeks before the notice of sale [VERIFY: ecfr_17cfr230_144.txt (e)(1)(i)-(ii)].
- **Control securities have no holding period** when the affiliate bought them in the open market, because the holding period applies only to restricted securities. The affiliate's sales still count against the volume limit, whether or not the shares are restricted [VERIFY: ecfr_17cfr230_144.txt].
- **Non-affiliates.** A seller who is not an affiliate, and has not been one in the three months before the sale, faces fewer conditions. Once a full year has passed since the restricted shares were acquired, such a seller can resell without the rule's remaining conditions [VERIFY: ecfr_17cfr230_144.txt].
- **Other conditions for affiliates.** Current public information about the issuer must be available, sales must be handled as routine brokerage trades with no more than a normal commission and no soliciting of buyers, and the volume limit applies for as long as the person is an affiliate [VERIFY: sec_rule_144_fast_answer.txt].
- **Notice on Form 144.** An affiliate files a notice when the planned sales in three months exceed 5,000 shares or $50,000 [VERIFY: ecfr_17cfr230_144.txt].

**Rule 144A** is separate. It lets restricted securities be resold to **qualified institutional buyers (QIBs)**, the large institutions defined in Chapter 2 [VERIFY: ecfr_17cfr230_144a.txt]. Sales under Rule 144A stay among institutions; they do not reach the retail public.

A worked example of the volume limit: an officer of an exchange-listed company wants to sell. The company has 8,000,000 shares outstanding, and in the four weeks before the sale the stock traded an average of 95,000 shares a week. One percent of the shares outstanding is 8,000,000 x 0.01 = 80,000 shares. The weekly-volume test gives 95,000 shares, which is larger, so the most the affiliate may sell in three months is 95,000 shares.

### Practice set: Rule 144 (Q30-Q31)

**Q30.** An investor bought restricted stock in a private placement from an issuer that has been an SEC reporting company for several years. Under Rule 144, what is the minimum holding period before the investor may resell the shares publicly?

A. Three months
B. Six months
C. One year
D. Two years

### Answer key
**Q30: B** — Correct: for an issuer that has been a reporting company for at least 90 days, Rule 144 requires a holding period of at least six months [VERIFY: ecfr_17cfr230_144.txt]. Why not the others: A is the length of the Rule 144 volume period, not the holding period; C applies when the issuer is not a reporting company, which this one is; D is longer than either holding period in the rule.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-rule-144 -->

**Q31.** A director of a listed company wants to sell shares under Rule 144. The company has 12,000,000 shares outstanding, and the stock's average weekly volume over the last four calendar weeks is 90,000 shares. What is the most the director may sell in a three-month period?

A. 90,000 shares
B. 120,000 shares
C. 210,000 shares
D. 360,000 shares

### Answer key
**Q31: B** — Correct: an affiliate may sell the greater of 1% of the shares outstanding or the four-week average weekly volume; 12,000,000 x 0.01 = 120,000, which is more than 90,000 [VERIFY: ecfr_17cfr230_144.txt]. Why not the others: A uses the weekly-volume test, but the rule takes the greater of the two tests; C adds the two tests together instead of taking the greater one; D multiplies the weekly volume by four weeks instead of using the average.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-rule-144 -->

## Blue-sky laws (1.4) {#ch03-blue-sky}

Federal registration is only half of the picture. Every state has its own securities law, known as its **blue-sky law**. Most require an offering to be registered in the state, and the firms and agents selling it to be registered there too, before sales are made to the state's residents [VERIFY: investor_gov_blue_sky_laws.txt]. The state securities regulator enforces these laws (Chapter 2).

Federal law limits the states' role for some securities. Section 18 of the Securities Act calls them **covered securities**; they include stocks listed on a national securities exchange, and states may not require those to be registered [VERIFY: usc_15_77r.txt]. For an unlisted offering, the issuer must look at each state where it plans to sell.

### Practice set: blue-sky laws (Q32)

**Q32.** Under Section 18 of the Securities Act, which of these is a covered security, so that a state may not require it to be registered?

A. Stock sold only to residents of one state under Rule 147
B. Unlisted stock sold to the public in a registered offering
C. Common stock listed on a national securities exchange
D. Unlisted bonds of a company that has no listed securities

### Answer key
**Q32: C** — Correct: Section 18 makes stocks listed on a national securities exchange covered securities, which states may not require to be registered [VERIFY: usc_15_77r.txt]. Why not the others: A relies on the intrastate exemption, which Section 18 leaves to state law; B is not listed on an exchange, so the states where it is sold may require registration; D are neither listed nor senior to a listed security, so states may require registration.

<!-- TAG: s1 | OUTLINE: 1.4 | TEACH: ch03-blue-sky -->
