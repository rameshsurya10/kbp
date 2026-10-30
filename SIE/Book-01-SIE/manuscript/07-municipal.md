<!-- drafting-notes
Chapter 7, SIE Task 9 (2026-10-22). Outline 2.1.2 (municipal part), section s2, 30 items.
Every VERIFY names a file in tools/refcache/. New primary sources fetched 2026-10-22
(listed in tools/refcache/_pending/07-municipal.json): msrb_glossary_2013 (MSRB glossary,
3rd ed.), msrb_municipal_bond_basics, sec_ib_muni_credit_risk, usc_26_103.
Written fresh: no rule text copied, no outline wording beyond short headings, no real
issuers, no fictional names (generic roles only). G-37 and G-20 appear at outline depth
only, with no figures; their numbers belong to Ch17. Municipal fund securities (529 plans,
LGIPs, ABLE accounts) belong to Ch10, risk taxonomy to Ch11, bond math basics to Ch6.
Ch2 owns the MSRB's rulemaker/examiner split and Ch3 owns G-32 delivery timing; the items
here are re-angled (EMMA, funding, Rule 15c2-12, the Tower limit) to avoid duplicates.
Tax brackets in the TEY items are hypothetical round numbers, not a tax table.
-->

# Chapter 7: Debt Securities II: Municipal Securities

This chapter covers the municipal part of outline topic 2.1.2: the bonds and notes that states, cities, counties, school districts and public authorities sell to pay for roads, schools, water systems and day-to-day operations. Chapter 6 gave you the general vocabulary of debt (par, coupon, yield, maturity, the price and rate seesaw); here you learn what makes a municipal security different. The exam asks four kinds of question about it: what backs the bond, how a new issue is disclosed and sold, who writes the rules, and how the tax treatment changes what the yield is worth to a particular investor. One calculation lives here, tax-equivalent yield, and it is worked in the text before you practice it.

## What a municipal security is (2.1.2) {#ch07-basics}

A municipal security is a bond, note or similar obligation sold by a state, by a local government such as a city, county or town, or by a public agency, authority or special district that one of them created. [VERIFY: msrb_glossary_2013.txt (MUNICIPAL SECURITIES)] The money pays for capital projects such as schools, highways and sewer systems, and sometimes for the issuer's ordinary running costs. The buyer is lending to the issuer in return for interest, usually paid twice a year, and the return of principal at maturity. [VERIFY: sec_ib_muni_credit_risk.txt (What are Municipal Bonds?)]

Three structural points set the municipal market apart:

- **Exempt from SEC registration.** The Securities Act of 1933 lists securities issued by a state or by a political subdivision of a state among its exempt securities, so a municipal issue has no registration statement and no prospectus. [VERIFY: usc_15_77c.txt (a)(2)] The antifraud provisions still reach the people who sell municipal securities; the exemption is from registration, not from honesty. [VERIFY: msrb_glossary_2013.txt (SECURITIES ACT OF 1933)]
- **No pre-sale filing by the issuer.** Exchange Act Section 15B bars both the SEC and the MSRB from requiring a municipal issuer to file documents with them before it sells its securities. [VERIFY: usc_15_78o_4.txt (d)(1)] That is why the market's disclosure rules, covered later in this chapter, are written for the dealers that underwrite and sell the bonds rather than for the issuers.
- **Denominations and maturities.** Fixed-rate municipal bonds are usually sold in minimum amounts of $5,000. [VERIFY: msrb_municipal_bond_basics.txt (Denominations)] An issue is often split into **serial bonds**, which mature in a series of consecutive years, and **term bonds**, which come due on one date and may be retired early through a sinking fund. [VERIFY: msrb_glossary_2013.txt (SERIAL BONDS; TERM BONDS)]

The label "municipal" says who issued the bond. It does not say what will repay it. That question, the bond's **security**, is the subject of the next four sections, and it is the first thing an investor should check. [VERIFY: msrb_municipal_bond_basics.txt (Security for the Bonds)]

### Practice set: municipal basics (Q1-Q3)

**Q1.** A state highway authority sells bonds to build a toll bridge. How does the Securities Act of 1933 treat this issue?

A. It needs an effective SEC registration statement before any sale
B. It is an exempt security, so no SEC registration is required
C. It is registered with the MSRB in place of the SEC
D. It may be sold once FINRA approves the offering terms

### Answer key
**Q1: B** — Correct: the 1933 Act exempts securities issued by a state, a political subdivision or a public instrumentality of a state, so a state authority's bonds need no registration statement [VERIFY: usc_15_77c.txt (a)(2)]. Why not the others: A applies the corporate registration process to an issuer the Act exempts; C turns the MSRB, a rulemaker for dealers, into a registration office it is not; D invents a FINRA approval of the issue's terms that no rule requires.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-basics -->

**Q2.** A county is preparing a new bond issue. Under Exchange Act Section 15B, what may the SEC or the MSRB require the county itself to file before the sale?

A. A registration statement for SEC review
B. The preliminary official statement, for MSRB approval
C. A notice of the coupon rate, for FINRA review
D. Nothing; neither may require the issuer to file before the sale

### Answer key
**Q2: D** — Correct: Section 15B states that neither the SEC nor the MSRB may require a municipal issuer, directly or through a purchaser, to file any document with them before the issuer sells its securities [VERIFY: usc_15_78o_4.txt (d)(1)]. Why not the others: A ignores that municipal securities are exempt from SEC registration; B makes the MSRB a pre-sale reviewer, which the statute forbids; C invents a FINRA filing that no rule places on a municipal issuer.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-basics -->

**Q3.** A city's new bond issue is arranged so that a portion of the bonds matures in each of the next 15 years, with no sinking fund. How is this structure described?

A. Serial bonds
B. Term bonds
C. Bond anticipation notes
D. Moral obligation bonds

### Answer key
**Q3: A** — Correct: serial bonds come due in a run of successive years, with no required sinking fund [VERIFY: msrb_glossary_2013.txt (SERIAL BONDS)]. Why not the others: B describes bonds that come due on a single date, often with sinking fund payments before it; C are short-term notes repaid from a later bond sale, not a 15-year schedule; D describes a backup budget promise, which is a kind of security, not a maturity schedule.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-basics -->

## General obligation bonds (2.1.2) {#ch07-go}

A **general obligation (GO) bond** is repaid from the issuer's general funds rather than from one project. Most GO bonds are described as backed by the issuer's **full faith and credit**, and often by its power to tax. [VERIFY: msrb_glossary_2013.txt (GENERAL OBLIGATION BOND OR GO BOND)] Full faith and credit is a commitment to pay from all legally available money, including a good faith promise to use the issuer's powers to raise revenue. [VERIFY: msrb_glossary_2013.txt (FULL FAITH AND CREDIT)]

Where the money comes from depends on who issued the bond:

- **Local governments** (cities, counties, school districts) usually pay their GO bonds from **ad valorem taxes**, which are property taxes figured on the assessed value of real estate. [VERIFY: msrb_glossary_2013.txt (GENERAL OBLIGATION BOND OR GO BOND; AD VALOREM TAX)]
- **States** usually pay their GO bonds from money the state legislature appropriates. [VERIFY: msrb_glossary_2013.txt (GENERAL OBLIGATION BOND OR GO BOND)]

Taxing power is not always unlimited. An **unlimited tax** GO bond is payable from property taxes that the law does not cap in rate or amount. A **limited tax** GO bond is payable from property taxes that the law does cap. [VERIFY: msrb_glossary_2013.txt (UNLIMITED TAX BOND; LIMITED TAX GENERAL OBLIGATION BOND)] The SEC warns investors that "general obligation" can mean unlimited taxing authority for one issuer and limited or none for another, which is why it tells investors to read the official statement rather than rely on the label. [VERIFY: sec_ib_muni_credit_risk.txt (General obligation bonds)]

Two legal limits come with GO borrowing:

- **Voter approval.** A **bond referendum** lets voters approve or reject a proposed issue. GO bonds are the type that most often need one, and the requirement can come from a state constitution, a state law or a local ordinance. [VERIFY: msrb_glossary_2013.txt (BOND REFERENDUM)]
- **Debt limits.** A **debt limit** caps how much debt an issuer may have outstanding. It comes from a constitution, a statute or a bond contract and is often stated as a percentage of the assessed value of property in the issuer's area. [VERIFY: msrb_glossary_2013.txt (DEBT LIMIT)]

Because GO bonds lean on the taxpayers, an analyst looks at the tax base: the local economy, employment and income, the issuer's other debts and pension costs, and its audited financial statements. [VERIFY: sec_ib_muni_credit_risk.txt (Financial Condition of the Issuer or Other Obligor)]

### Practice set: general obligation bonds (Q4-Q7)

**Q4.** What stands behind a typical general obligation bond?

A. The revenues produced by the project the bonds financed
B. A nonbinding promise that a legislature will consider covering any shortfall
C. The issuer's full faith and credit, usually including its taxing power
D. Charges levied on the particular properties that benefit from the project

### Answer key
**Q4: C** — Correct: GO bonds are paid from the issuer's general funds and are usually said to carry its full faith and credit, often including the power to tax [VERIFY: msrb_glossary_2013.txt (GENERAL OBLIGATION BOND OR GO BOND)]. Why not the others: A describes a revenue bond, which looks to one project's income; B describes a moral obligation pledge, which binds no one; D describes a special assessment bond.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-go -->

**Q5.** A county plans a new general obligation issue to build a courthouse. Which step does state or local law most commonly require before such an issue?

A. A feasibility study proving the courthouse will earn enough to repay the bonds
B. A rate covenant pledging courthouse fees to the bondholders
C. Approval of the issue's terms by the MSRB
D. Approval by the county's voters in a bond referendum

### Answer key
**Q5: D** — Correct: a bond referendum, in which voters approve or reject the issue, is most commonly required for general obligation bonds [VERIFY: msrb_glossary_2013.txt (BOND REFERENDUM)]. Why not the others: A is the tool for a revenue bond, whose project must pay its own way; B is a revenue bond promise about user charges, not a GO requirement; C gives the MSRB a pre-sale approval role that federal law denies it.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-go -->

**Q6.** A state's constitution caps each city's outstanding debt at a stated percentage of the assessed value of property in the city. What is this cap called?

A. A rate covenant
B. A debt limit
C. A moral obligation
D. An ad valorem tax

### Answer key
**Q6: B** — Correct: a debt limit is the most an issuer may have outstanding under a constitution, statute or bond contract, and it is often expressed as a percentage of assessed valuation [VERIFY: msrb_glossary_2013.txt (DEBT LIMIT)]. Why not the others: A is a revenue bond promise to set charges high enough to cover debt service; C is a nonbinding promise to consider funding a shortfall; D is the property tax itself, not a cap on borrowing.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-go -->

**Q7.** A town's general obligation bonds are payable from property taxes, but state law caps the tax rate the town may levy for them. How are these bonds described?

A. Limited tax general obligation bonds
B. Unlimited tax general obligation bonds
C. Special assessment bonds
D. Special tax bonds

### Answer key
**Q7: A** — Correct: a limited tax GO bond is payable from ad valorem taxes that the law limits in rate or amount [VERIFY: msrb_glossary_2013.txt (LIMITED TAX GENERAL OBLIGATION BOND)]. Why not the others: B describes property taxes with no legal cap on rate or amount; C is paid from charges on the parcels that benefit from an improvement; D is paid from designated taxes other than property taxes.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-go -->

## Revenue bonds (2.1.2) {#ch07-revenue}

A **revenue bond** is repaid from one identified stream of revenue: tolls on a road or bridge, fees from an airport, charges for water, sewer or electricity, or the income of a public college or hospital. [VERIFY: msrb_municipal_bond_basics.txt (Revenue Bonds)] Only the revenue named in the bond contract has to be used to pay the bondholders, and revenue bonds generally need no voter approval before they are issued. [VERIFY: msrb_glossary_2013.txt (REVENUE BOND)] Debt meant to be repaid entirely from pledged revenues is also called **self-supporting** debt. [VERIFY: msrb_glossary_2013.txt (SELF-SUPPORTING DEBT)]

Because the project has to pay its own way, revenue bond analysis looks at the project:

- **Feasibility study.** Before the sale, a report estimates demand for the project and projects whether its revenues will cover debt service. [VERIFY: msrb_glossary_2013.txt (FEASIBILITY STUDY)] The SEC notes that the official statement for a financing of a speculative project usually includes one. [VERIFY: sec_ib_muni_credit_risk.txt (Purpose of the Financing)]
- **Covenants.** The bond contract carries the issuer's promises. The most familiar is the **rate covenant**, a promise to set fees high enough to produce the pledged revenues; others include keeping the project insured and maintained. [VERIFY: msrb_glossary_2013.txt (COVENANT or BOND COVENANT)]

Some revenue bonds are **conduit** financings. A government body issues the bonds on behalf of a third party, such as a nonprofit hospital, a private college or an affordable housing developer, and that borrower, the **obligor**, is the one responsible for paying the bonds. The issuer lends its name but does not promise to pay. [VERIFY: msrb_municipal_bond_basics.txt (private activity bonds; conduit issuer)] In some conduit deals, bondholders have no claim against anyone else if the borrower stops paying. [VERIFY: sec_ib_muni_credit_risk.txt (Non-Recourse Financings)]

| | General obligation bond | Revenue bond |
|---|---|---|
| Paid from | Issuer's general funds; usually property taxes (local) or appropriations (state) | One pledged revenue source |
| Voter approval | Most commonly required | Generally not required |
| Key analysis | Tax base and the issuer's finances | The project's revenues (feasibility study, covenants) |

[VERIFY: msrb_glossary_2013.txt (GENERAL OBLIGATION BOND OR GO BOND; REVENUE BOND; BOND REFERENDUM)]

### Practice set: revenue bonds (Q8-Q11)

**Q8.** A city airport authority issues revenue bonds to build a new terminal. If the bonds run into trouble, where must the bondholders look for payment?

A. The city's general fund and its power to levy property taxes
B. A property tax levied countywide for the terminal
C. The airport revenues pledged in the bond contract
D. The federal government, which backs airport bonds

### Answer key
**Q8: C** — Correct: a revenue bond is payable from the specific revenue named in the bond contract, here the airport's pledged revenues [VERIFY: msrb_glossary_2013.txt (REVENUE BOND)]. Why not the others: A describes the backing of a general obligation bond; B describes a tax-backed bond that this issue is not; D invents a federal guarantee that municipal revenue bonds do not carry.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-revenue -->

**Q9.** A city council wants to finance a parking garage without holding an election. Which kind of bond is generally issued without voter approval?

A. An unlimited tax general obligation bond
B. A revenue bond backed by garage fees
C. A limited tax general obligation bond
D. A full faith and credit bond of the city

### Answer key
**Q9: B** — Correct: revenue bonds are paid from a pledged revenue source and generally need no voter approval before issuance [VERIFY: msrb_glossary_2013.txt (REVENUE BOND)]. Why not the others: A is a general obligation bond, the type for which a referendum is most commonly required; C is still a general obligation bond, whatever cap applies to its tax; D pledges the city's full faith and credit, which is the general obligation pledge.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-revenue -->

**Q10.** Before a toll road authority sells revenue bonds, which report would show whether expected traffic and toll income can cover debt service?

A. A feasibility study
B. A bond referendum
C. A debt limit calculation
D. A notice of sale

### Answer key
**Q10: A** — Correct: a feasibility study analyzes demand for a project and projects its revenues to show whether debt service can be met from them [VERIFY: msrb_glossary_2013.txt (FEASIBILITY STUDY)]. Why not the others: B is a vote on whether a GO issue may proceed, not a revenue forecast; C measures the issuer's total debt against a legal cap; D invites underwriters to bid on the bonds and says nothing about toll income.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-revenue -->

**Q11.** In a water system's revenue bond contract, the issuer promises to set water charges high enough to produce the revenues pledged to the bondholders. What is this promise?

A. A moral obligation
B. A full faith and credit pledge
C. A debt limit
D. A rate covenant

### Answer key
**Q11: D** — Correct: a rate covenant is the bond contract promise to charge fees sufficient to provide the pledged revenues [VERIFY: msrb_glossary_2013.txt (COVENANT or BOND COVENANT)]. Why not the others: A is a nonbinding promise to consider budgeting for a shortfall; B is the general obligation pledge of all legally available funds; C is a legal cap on how much the issuer may borrow.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-revenue -->

## Special types: special tax, special assessment, moral obligation, double-barreled, taxable (2.1.2) {#ch07-special}

Several bond types sit between a pure GO bond and a pure revenue bond. For each, ask the same question: what money pays the bondholder?

| Type | What pays the bondholder |
|---|---|
| **Special tax bond** | A named tax, or several, that is not a property tax: a sales, fuel, cigarette or business license tax, for example [VERIFY: msrb_glossary_2013.txt (SPECIAL TAX BOND)] |
| **Special assessment bond** | Charges levied on the particular properties that gain from a public improvement, such as new sidewalks or sewer lines for one neighborhood [VERIFY: msrb_glossary_2013.txt (SPECIAL ASSESSMENT; SPECIAL ASSESSMENT BOND)] |
| **Moral obligation bond** | Its own primary source, plus a nonbinding promise that any shortfall will go into a budget request; the legislature may fund it but is not legally required to [VERIFY: msrb_glossary_2013.txt (MORAL OBLIGATION BOND)] |
| **Double-barreled bond** | A named revenue source that is not a property tax, backed up by the issuer's full faith and credit or its taxing power [VERIFY: msrb_glossary_2013.txt (DOUBLE-BARRELED BOND)] |

Two contrasts catch candidates. A special tax bond and a limited tax GO bond both rest on a tax, but the special tax bond's tax is a designated non-property tax, while the limited tax GO bond rests on a capped property tax. And a moral obligation bond's backup is a promise the legislature may break, while a double-barreled bond's backup is the issuer's binding full faith and credit.

**Taxable municipal securities.** Not every municipal security pays tax-free interest. An issuer sells taxable bonds when a financing's purpose does not meet the federal tax code's purpose or public use tests. [VERIFY: msrb_municipal_bond_basics.txt (Tax Status)] Build America Bonds, created by the American Recovery and Reinvestment Act of 2009, were a taxable kind of municipal bond, and the window for issuing them closed on December 31, 2010. [VERIFY: msrb_glossary_2013.txt (BUILD AMERICA BONDS (BABs))] An issue sold as tax-exempt can also become taxable later if the issuer breaks a federal tax requirement, such as the arbitrage rules. [VERIFY: msrb_glossary_2013.txt (TAXABLE MUNICIPAL SECURITY)]

### Practice set: special types (Q12-Q15)

**Q12.** A town installs new sidewalks and streetlights in one neighborhood and charges the cost to the lots that gain from them. Bonds are repaid from those charges. What kind of bond is this?

A. A special tax bond
B. A double-barreled bond
C. A special assessment bond
D. A moral obligation bond

### Answer key
**Q12: C** — Correct: a special assessment bond is paid from charges levied on the properties that receive a special benefit from a public improvement [VERIFY: msrb_glossary_2013.txt (SPECIAL ASSESSMENT; SPECIAL ASSESSMENT BOND)]. Why not the others: A is paid from a designated tax, such as a sales or fuel tax, collected regardless of any benefit to a parcel; B adds the issuer's full faith and credit behind a revenue source; D adds a nonbinding budget promise behind a primary source.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-special -->

**Q13.** A county issues bonds to expand its convention center and pledges the revenue from a tax on hotel room rentals to repay them. What kind of bond is this?

A. A special tax bond
B. A special assessment bond
C. An unlimited tax general obligation bond
D. A bond anticipation note

### Answer key
**Q13: A** — Correct: a special tax bond rests on a named tax that is not a property tax, and a levy on hotel rooms is that kind of tax [VERIFY: msrb_glossary_2013.txt (SPECIAL TAX BOND)]. Why not the others: B is paid from charges on parcels that benefit from an improvement; C pledges uncapped property taxes and the issuer's general credit; D is a short-term note repaid from a later bond sale.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-special -->

**Q14.** A state housing agency's bonds are paid from mortgage payments. As a backup, the state has promised to put any shortfall into a budget request, but the legislature is not legally bound to fund it. What kind of bond is this?

A. A double-barreled bond
B. A moral obligation bond
C. A general obligation bond of the state
D. A special assessment bond

### Answer key
**Q14: B** — Correct: a moral obligation bond adds to its primary source a nonbinding promise to include any shortfall in a budget recommendation, which the legislature may or may not fund [VERIFY: msrb_glossary_2013.txt (MORAL OBLIGATION BOND)]. Why not the others: A backs a revenue source with the issuer's binding full faith and credit; C would make the state legally liable from its general funds; D is paid from charges on benefited properties.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-special -->

**Q15.** Which description fits a double-barreled municipal bond?

A. Two different issuers each owe half of the debt service
B. Interest is paid twice as often as on a regular bond
C. Interest is exempt from both federal and state income tax
D. A specific revenue source plus the issuer's full faith and credit

### Answer key
**Q15: D** — Correct: a double-barreled bond has two layers of security: a named non-property-tax revenue source first, and the issuer's full faith and credit or taxing power behind it [VERIFY: msrb_glossary_2013.txt (DOUBLE-BARRELED BOND)]. Why not the others: A invents a split between two issuers; B confuses the two sources of security with payment frequency; C describes a "double exempt" bond, which is a tax label, not a source of security.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-special -->

## Short-term municipal notes (2.1.2) {#ch07-notes}

A municipal **note** is a short-term promise to repay principal and interest, usually from a revenue the issuer expects to receive soon. Most notes come due within about a year, though some run longer. [VERIFY: msrb_glossary_2013.txt (NOTE)] The name tells you what the issuer is waiting for:

- **Tax anticipation note (TAN):** repaid from taxes due later, such as property taxes that fall due on a fixed date each year.
- **Revenue anticipation note (RAN):** repaid from other revenues due later.
- **Tax and revenue anticipation note (TRAN):** repaid from both.
- **Bond anticipation note (BAN):** usually issued for a capital project and repaid from the proceeds of a long-term bond sale. [VERIFY: msrb_glossary_2013.txt (NOTE: BANs, RANs, TANs, TRANs)]

Two cousins round out the list. A **grant anticipation note** is repaid from expected grant money, usually federal. **Municipal commercial paper** matures within 270 days, is usually backed by a bank line of credit, and is often paid off by selling new paper, which is called rolling it over. [VERIFY: msrb_glossary_2013.txt (NOTE: Commercial paper; Grant anticipation notes)] Chapter 6 covers commercial paper and other money market instruments in general.

Notes solve a timing problem. A school district pays salaries every month, but its property taxes may arrive in one or two lump sums; a TAN or RAN bridges the gap. A county that has approved a long-term bond program may start building before the bonds are sold; a BAN bridges that gap.

### Practice set: municipal notes (Q16-Q18)

**Q16.** A county will sell long-term bonds next year to pay for a new jail but wants to start construction now. It issues short-term notes that will be paid off from the proceeds of the bond sale. What are these notes?

A. Tax anticipation notes
B. Revenue anticipation notes
C. Bond anticipation notes
D. Grant anticipation notes

### Answer key
**Q16: C** — Correct: bond anticipation notes are usually issued for capital projects and repaid from the proceeds of a later long-term bond issue [VERIFY: msrb_glossary_2013.txt (NOTE: Bond anticipation notes)]. Why not the others: A is repaid from tax receipts expected later; B is repaid from other expected revenues; D is repaid from grant money the issuer expects to receive.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-notes -->

**Q17.** A school district must meet payroll from September onward, but most of its property tax receipts arrive the following spring. Which short-term obligation fits this need?

A. A bond anticipation note
B. A term revenue bond
C. A moral obligation bond
D. A tax anticipation note

### Answer key
**Q17: D** — Correct: a tax anticipation note is issued against future tax receipts, such as property taxes due at a set time of year [VERIFY: msrb_glossary_2013.txt (NOTE: Tax anticipation notes)]. Why not the others: A is repaid from a future bond sale, which is not the district's gap here; B is a long-term bond, not a short-term bridge; C is a long-term bond type with a nonbinding budget backup.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-notes -->

**Q18.** What maturity is usual for a municipal note?

A. About a year or less
B. Five to ten years
C. Ten to twenty years
D. Twenty to thirty years

### Answer key
**Q18: A** — Correct: most municipal notes come due within about a year, though some run longer [VERIFY: msrb_glossary_2013.txt (NOTE)]. Why not the others: B describes an intermediate-term bond, not a short-term note; C describes a long-term bond maturity; D describes a long-term term bond.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-notes -->

## The official statement and Rule 15c2-12 (2.1.2) {#ch07-official-statement}

A corporate offering is disclosed in a prospectus filed with the SEC. A municipal offering is disclosed in an **official statement (OS)**, which the issuer prepares or has prepared for it. Expect it to explain what the money is for, which revenues or taxes will repay the bonds, and how healthy the finances and local economy behind them are. [VERIFY: msrb_glossary_2013.txt (OFFICIAL STATEMENT (OS))] Before the final version is ready, investors may see a **preliminary official statement**; its face carries a notice, usually in red, that it is not an offer, which is why it is nicknamed a "red herring." [VERIFY: msrb_glossary_2013.txt (PRELIMINARY OFFICIAL STATEMENT (POS))] The SEC points investors to the OS's risk factor section and its financial appendix. [VERIFY: sec_ib_muni_credit_risk.txt (Where should I look for information)]

Because federal law keeps the SEC and the MSRB from making issuers file before a sale, the SEC regulates municipal disclosure through the dealers. **SEC Rule 15c2-12** applies to a dealer acting as underwriter in a primary offering of $1,000,000 or more. [VERIFY: ecfr_17cfr240_15c2_12.txt (a)] At outline depth, the underwriter must:

- obtain and review an official statement that the issuer deems final before it bids for, buys, offers or sells the securities [VERIFY: ecfr_17cfr240_15c2_12.txt (b)(1)];
- arrange to receive copies of the final official statement in time to send them to customers who ask [VERIFY: ecfr_17cfr240_15c2_12.txt (b)(3), (b)(4)];
- reasonably determine that the issuer or obligated person has agreed in writing to give the MSRB **continuing disclosure**: annual financial information and notices of listed events, filed electronically. [VERIFY: ecfr_17cfr240_15c2_12.txt (b)(5)(i)]

Some offerings in large denominations are exempt, such as those sold to a small number of sophisticated buyers. [VERIFY: ecfr_17cfr240_15c2_12.txt (d)(1)] The separate MSRB rule on when a dealer must deliver the OS to a buying customer is covered in Chapter 3.

**How the bonds are sold.** An issuer chooses one of two methods. In a **competitive sale**, the issuer publishes a notice of sale, underwriters or syndicates submit firm bids, and the bonds go to the bid with the lowest interest cost under the notice's terms. In a **negotiated sale**, the issuer picks an underwriter or syndicate in advance and negotiates the interest rate, call features and price with it. [VERIFY: msrb_glossary_2013.txt (COMPETITIVE SALE; NEGOTIATED SALE)] Chapter 3 explains syndicates and selling groups.

### Practice set: disclosure and sale (Q19-Q22)

**Q19.** Which statement correctly contrasts a municipal official statement with a corporate prospectus?

A. The official statement is reviewed and declared effective by the SEC
B. The official statement is a summary that leaves out how the bonds will be repaid
C. The official statement is prepared by or for an issuer whose securities are exempt from SEC registration
D. The official statement is filed with FINRA for approval before the sale

### Answer key
**Q19: C** — Correct: the official statement is the issuer's disclosure document for a municipal primary offering, and municipal securities are exempt from SEC registration, so nothing is declared effective [VERIFY: msrb_glossary_2013.txt (OFFICIAL STATEMENT (OS)); usc_15_77c.txt (a)(2)]. Why not the others: A borrows the effectiveness step of a registered corporate offering; B is backward, since an official statement typically explains how the securities will be repaid; D invents a FINRA approval of the issuer's document.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-official-statement -->

**Q20.** SEC Rule 15c2-12 sets requirements for official statements and continuing disclosure. On whom does the rule place those requirements directly?

A. The state or local government that issues the bonds
B. The broker-dealer acting as underwriter in the offering
C. The MSRB, which posts the documents it receives
D. The customers who buy the bonds in the offering

### Answer key
**Q20: B** — Correct: Rule 15c2-12 makes it unlawful for a dealer to act as underwriter in a covered offering unless the dealer meets the rule's requirements [VERIFY: ecfr_17cfr240_15c2_12.txt (a)]. Why not the others: A ignores that Section 15B keeps the SEC from requiring issuers to file before a sale, which is why the rule works through dealers [VERIFY: usc_15_78o_4.txt (d)(1)]; C makes the receiving body the regulated party; D puts a disclosure duty on investors, who are the people the rule protects.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-official-statement -->

**Q21.** An underwriter is bringing a $40 million municipal issue covered by Rule 15c2-12. To whom must the issuer have agreed to send annual financial information and notices of listed events?

A. The SEC's EDGAR system
B. FINRA's BrokerCheck system
C. The MSRB
D. The state securities regulator

### Answer key
**Q21: C** — Correct: before selling, the underwriter must reasonably determine that the issuer or obligated person has agreed in writing to provide annual financial information and event notices to the MSRB in electronic form [VERIFY: ecfr_17cfr240_15c2_12.txt (b)(5)(i)]. Why not the others: A is the SEC's filing system for registered issuers, which municipal issuers are not; B is FINRA's tool for checking firms and brokers, not issuer disclosure; D plays no part in the continuing disclosure undertaking.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-official-statement -->

**Q22.** A city publishes a notice of sale for a bond issue, collects firm bids from several syndicates, and awards the bonds to the bid with the lowest interest cost. How is this issue being sold?

A. By competitive sale
B. By negotiated sale
C. By private placement
D. By a rights offering

### Answer key
**Q22: A** — Correct: in a competitive sale, underwriters submit firm bids under a notice of sale and the issuer awards the bonds to the bid with the lowest interest cost [VERIFY: msrb_glossary_2013.txt (COMPETITIVE SALE)]. Why not the others: B is a sale to an underwriter the issuer picks in advance and negotiates with; C sells to a few buyers without a public bidding process; D offers new shares to existing stockholders, which is an equity method.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-official-statement -->

## The MSRB and EMMA (2.1.2) {#ch07-msrb}

Congress established the **Municipal Securities Rulemaking Board (MSRB)** in 1975 as a private self-regulatory organization for the municipal market. [VERIFY: msrb_about.txt] Chapter 2 places it among the regulators. For this chapter, four facts matter:

- **It writes rules** for broker-dealers, bank dealers and municipal advisors in the municipal market. [VERIFY: msrb_about.txt (Market Regulation)]
- **It does not enforce them.** Enforcement rests with the SEC, FINRA and the federal bank regulators. [VERIFY: msrb_about.txt (MSRB's Rules Are Enforced by the SEC, FINRA, and Bank Regulators)]
- **It is paid for by the industry.** The MSRB receives no federal appropriations; its money comes mainly from fees paid by the firms it regulates. [VERIFY: msrb_about.txt (MSRB Is Funded by the Industry It Regulates)]
- **It runs EMMA.** The **Electronic Municipal Market Access** website is the MSRB's designated home for municipal documents and trade data, and anyone can use it free of charge. [VERIFY: msrb_about.txt (Market Transparency)] EMMA is where official statements for new issues and continuing disclosures for outstanding issues are posted, and the SEC tells investors to look there first. [VERIFY: msrb_glossary_2013.txt (ELECTRONIC MUNICIPAL MARKET ACCESS (EMMA®) SYSTEM); sec_ib_muni_credit_risk.txt (Where should I look for information)]

Two MSRB conduct rules appear in the outline for this market. **Rule G-37** restricts a dealer's municipal securities business with an issuer after certain political contributions to the issuer's officials, and **Rule G-20** limits gifts given in relation to municipal securities business. [VERIFY: msrb_rule_g_37.txt; msrb_rule_g_20.txt] Their dollar limits and time periods are taught in Chapter 17.

Municipal fund securities, such as 529 college savings plans, local government investment pools and ABLE accounts, are municipal securities too; Chapter 10 covers them. The risks of owning municipal bonds (credit, interest rate, call, liquidity and others) are compared with other products in Chapter 11.

### Practice set: the MSRB and EMMA (Q23-Q24)

**Q23.** A customer owns a county's revenue bonds and wants to read the official statement and the county's latest annual financial filing. Where are these documents posted for free public access?

A. On the SEC's EDGAR system
B. On FINRA's BrokerCheck site
C. On the website of the bond's rating agency
D. On EMMA, which the MSRB operates

### Answer key
**Q23: D** — Correct: the MSRB's EMMA website is the designated repository for official statements and continuing disclosures, free to the public [VERIFY: msrb_about.txt (Market Transparency); msrb_glossary_2013.txt (ELECTRONIC MUNICIPAL MARKET ACCESS (EMMA®) SYSTEM)]. Why not the others: A holds filings of SEC-registered issuers, which municipal issuers are not; B reports on firms and registered persons, not on issuers' bonds; C publishes the agency's own opinion of credit, not the issuer's disclosure documents.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-msrb -->

**Q24.** How is the MSRB's work mainly paid for?

A. By an annual federal appropriation from Congress
B. By fees paid by the dealers and municipal advisors it regulates
C. By a tax on the interest that municipal bonds pay
D. By interest earned on municipal bonds it issues itself

### Answer key
**Q24: B** — Correct: the MSRB gets no money from Congress or taxpayers; its budget comes mostly from fees charged to the dealers and advisors under its rules [VERIFY: msrb_about.txt (MSRB Is Funded by the Industry It Regulates)]. Why not the others: A is the funding model of a federal agency, which the MSRB is not; C invents a federal levy on municipal interest; D treats the MSRB as an issuer, but it writes rules for the firms that deal in municipal securities and issues no bonds of its own.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-msrb -->

## Taxes on municipal interest (2.1.2) {#ch07-tax}

**Federal.** Section 103 of the Internal Revenue Code excludes interest on state and local bonds from gross income. [VERIFY: usc_26_103.txt (a)] The exclusion has exceptions written into the same section, including private activity bonds that are not qualified bonds and arbitrage bonds. [VERIFY: usc_26_103.txt (b)] Interest on most qualified private activity bonds is still subject to the alternative minimum tax, and those "AMT bonds" tend to yield more for that reason. [VERIFY: msrb_glossary_2013.txt (PRIVATE ACTIVITY BOND (PAB)); msrb_municipal_bond_basics.txt (Tax Status)]

**State and local.** State treatment depends on where the investor lives. Interest on a municipal bond may also be free of state and local tax when the investor lives in the state that issued it, or when the bond was issued by a U.S. territory such as Puerto Rico. [VERIFY: sec_ib_muni_credit_risk.txt (Generally, the interest on municipal bonds is exempt from federal income tax)] The state break generally goes to investors who live in the state that issued the bond, with some exceptions; check the bond's official statement and the investor's own state rules. [VERIFY: msrb_municipal_bond_basics.txt (Tax Status)] Interest that escapes both federal and state income tax is called **double exempt**; if it also escapes local taxes, it is **triple exempt**. [VERIFY: msrb_glossary_2013.txt (TAX-EXEMPT BOND)]

**Why it matters for price.** Because of the tax benefit, tax-exempt municipal bonds usually pay a lower interest rate than taxable bonds such as corporates and even Treasuries. [VERIFY: msrb_municipal_bond_basics.txt (Tax Status)] The exam tests the reverse side of that point: the higher an investor's tax bracket, the more a tax-free yield is worth to that investor. The next section turns that idea into a number.

### Practice set: taxes on municipal interest (Q25-Q27)

**Q25.** A customer lives in one state and buys tax-exempt general obligation bonds issued by a city in a different state. Which treatment of the interest is most likely?

A. Exempt from her home state's income tax, because it is exempt from federal tax
B. Subject to income tax in the issuing city's state, where she does not live
C. Free of federal income tax, but possibly taxed by her home state
D. Taxed federally, but exempt from her home state's income tax

### Answer key
**Q25: C** — Correct: the federal exclusion covers state and local bond interest generally, but a state exemption usually requires the buyer to live in the issuing state, so her own state may tax this interest [VERIFY: usc_26_103.txt (a); msrb_municipal_bond_basics.txt (Tax Status)]. Why not the others: A assumes the state follows the federal exclusion, when the state exemption depends on residence; B looks to the issuer's state, when the state exemption question turns on the state where the investor lives; D reverses the two levels of tax.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-tax -->

**Q26.** A customer who lives in a state buys a bond issued by a U.S. territory such as Puerto Rico. How may the interest be treated?

A. Taxed federally, because the issuer is not a state
B. Exempt from federal tax but taxed by every state
C. Taxed at the alternative minimum tax rate in place of the regular rate
D. Exempt from federal tax and possibly from her state and local taxes too

### Answer key
**Q26: D** — Correct: the SEC notes that municipal bond interest is generally free of federal income tax and may also be free of state and local taxes when the bond was issued by a U.S. territory such as Puerto Rico [VERIFY: sec_ib_muni_credit_risk.txt (Generally, the interest on municipal bonds is exempt from federal income tax)]. Why not the others: A ignores that territory bonds share the federal exemption; B ignores the state and local exemption that territory bonds may carry; C confuses territory bonds with private activity bonds, which are the ones that can trigger the alternative minimum tax.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-tax -->

**Q27.** Which of these municipal securities pays interest that the federal income tax treats as taxable income?

A. A Build America Bond issued under the 2009 recovery act
B. A city general obligation bond issued to build schools
C. A school district's tax anticipation note
D. A water authority's revenue bond issued for its public system

### Answer key
**Q27: A** — Correct: Build America Bonds, authorized by the 2009 recovery act and issued until the end of 2010, were taxable municipal bonds [VERIFY: msrb_glossary_2013.txt (BUILD AMERICA BONDS (BABs))]. Why not the others: B is a governmental bond for a public purpose, the standard case for the federal exclusion; C is a governmental note whose interest falls under the same exclusion; D finances a public system rather than a private user, so it is not the taxable kind of issue.

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-tax -->

## Tax-equivalent yield (2.1.2) {#ch07-tey}

A tax-free yield and a taxable yield cannot be compared directly. The **tax-equivalent yield** is the yield a taxable bond would have to pay to leave the investor with the same after-tax return as a tax-exempt bond. [VERIFY: msrb_glossary_2013.txt (TAXABLE EQUIVALENT YIELD)] The formula uses the investor's marginal federal tax bracket:

Tax-equivalent yield = tax-free yield / (1 - tax bracket) [VERIFY: msrb_glossary_2013.txt (TAXABLE EQUIVALENT YIELD formula)]

Three habits keep the arithmetic straight:

1. Turn the bracket into a decimal and subtract it from 1. A 32% bracket leaves 1 - 0.32 = 0.68 of each taxable dollar.
2. Divide the tax-free yield by that number. Dividing makes the result bigger, as it should: a taxable bond must pay more to match.
3. To run it backward, from a taxable yield to its after-tax equal, multiply instead.

**Worked example (forward).** A municipal bond yields 3.4%, and the investor is in a 32% bracket. 1 - 0.32 = 0.68, and 3.4 / 0.68 = 5, so the tax-equivalent yield is 5%. A taxable bond would need to yield more than 5% to beat this municipal for this investor.

<!-- calc: tax_equivalent_yield muni=3.4 rate=32 -> 5% -->

**Worked example (backward).** A corporate bond yields 5.5%, and the investor is in a 24% bracket. The investor keeps 5.5 x 0.76 = 4.18, so the after-tax yield is 4.18%. A municipal bond yielding more than 4.18% would leave this investor ahead.

<!-- calc: tax_equivalent_yield muni=4.18 rate=24 -> 5.5% -->

The glossary formula can also fold in state and local tax where it applies. [VERIFY: msrb_glossary_2013.txt (TAXABLE EQUIVALENT YIELD)] On the exam, expect the federal bracket alone unless the question gives you more.

### Practice set: tax-equivalent yield (Q28-Q30)

**Q28.** An investor in a 35% federal bracket is choosing between a municipal bond yielding 3.9% and a corporate bond yielding 5.8%. Using tax-equivalent yield, which bond leaves the investor ahead, and why?

A. The corporate bond because its stated yield is higher
B. The municipal bond because its tax-equivalent yield is 6%
C. The corporate bond because its after-tax yield is 3.77%
D. The municipal bond because its tax-equivalent yield is 11.14%

### Answer key
**Q28: B** — Correct: 1 - 0.35 = 0.65, and 3.9 / 0.65 = 6, so the municipal bond's tax-equivalent yield is 6%, above the corporate's 5.8% [VERIFY: msrb_glossary_2013.txt (TAXABLE EQUIVALENT YIELD formula)]. Why not the others: A compares a taxable yield with a tax-free one without adjusting for tax; C computes the corporate's after-tax yield correctly, 5.8 x 0.65 = 3.77, but 3.77% is below the municipal's 3.9%, so it points to the wrong bond; D works 3.9 / 0.35 = 11.14, dividing by the tax rate itself where the formula divides by 1 minus the rate, and so overstates what a taxable bond would need to pay.

<!-- calc: tax_equivalent_yield muni=3.9 rate=35 -> 6% -->

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-tey -->

**Q29.** An investor in a 30% federal bracket owns a taxable bond yielding 6.4%. What yield on a tax-exempt municipal bond would give this investor the same after-tax return?

A. 4.48%
B. 8.32%
C. 9.14%
D. 21.33%

### Answer key
**Q29: A** — Correct: run the formula backward; the investor keeps 1 - 0.30 = 0.70 of taxable interest, and 6.4 x 0.70 = 4.48, so a 4.48% tax-free yield matches [VERIFY: msrb_glossary_2013.txt (TAXABLE EQUIVALENT YIELD formula)]. Why not the others: B adds the tax on top, 6.4 x 1.3 = 8.32, when the tax should come off; C runs the formula forward on the taxable yield, 6.4 / 0.70 = 9.14; D works 6.4 / 0.30 = 21.33, dividing by the tax rate itself, and it also runs the formula in the wrong direction for a taxable-to-tax-free question.

<!-- calc: tax_equivalent_yield muni=4.48 rate=30 -> 6.4% -->

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-tey -->

**Q30.** A municipal bond yields 3.15%. What is its tax-equivalent yield for an investor in a 30% federal bracket?

A. 2.21%
B. 4.1%
C. 4.5%
D. 10.5%

### Answer key
**Q30: C** — Correct: 1 - 0.30 = 0.70, and 3.15 / 0.70 = 4.5, so the tax-equivalent yield is 4.5% [VERIFY: msrb_glossary_2013.txt (TAXABLE EQUIVALENT YIELD formula)]. Why not the others: A multiplies by 1 minus the rate, 3.15 x 0.70 = 2.205, which shrinks the yield instead of grossing it up; B multiplies by 1 plus the rate, 3.15 x 1.3 = 4.095, which only approximates the gross-up and falls short of it; D works 3.15 / 0.30 = 10.5, dividing by the tax rate itself where the formula divides by 1 minus the rate, which inflates the answer more than twofold.

<!-- calc: tax_equivalent_yield muni=3.15 rate=30 -> 4.5% -->

<!-- TAG: s2 | OUTLINE: 2.1.2 | TEACH: ch07-tey -->
