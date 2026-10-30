<!-- drafting-notes
Practice Exam 2, half E2b (Q39-Q75), drafted 2026-10-22. Sections s1 6 / s2 16 / s3 11 / s4 4.
Every item keys on a fact taught under an E2b anchor (exam-briefs/lanes.md); the ANCHOR comment
before each TAG names it. Every VERIFY names a file already in tools/refcache/index.json; no new
refcache files. No fictional names (generic roles only). No in-transition rule is keyed (no Rule 3290
status, no FCC do-not-call timing, no retake periods, no PDT, no 2027 IRS figures).
R/A/N per item (R = recall, A = application, N = analysis):
Q39 A, Q40 A, Q41 R, Q42 N, Q43 A, Q44 A, Q45 A, Q46 N, Q47 A, Q48 A, Q49 A, Q50 A, Q51 A,
Q52 A, Q53 A, Q54 A, Q55 A, Q56 N, Q57 A, Q58 A, Q59 N, Q60 R, Q61 A, Q62 A, Q63 A, Q64 A,
Q65 A, Q66 A, Q67 A, Q68 R, Q69 A, Q70 A, Q71 A, Q72 N, Q73 A, Q74 A, Q75 A.
-->

**Q39.** An investor in the 22% federal tax bracket is weighing a municipal bond that yields 4.29% against taxable corporate bonds. What taxable yield would match the municipal bond's tax-equivalent yield for this investor?

A. 3.35%
B. 5.23%
C. 5.5%
D. 19.5%

### Answer key
**Q39: C** — Correct: the tax-equivalent yield divides the tax-free yield by one minus the bracket, so 1 - 0.22 = 0.78, and 4.29 / 0.78 = 5.50, which makes the match 5.5% [VERIFY: msrb_glossary_2013.txt (TAXABLE EQUIVALENT YIELD)]. Why not the others: A multiplies by 0.78, which gives what a taxable 4.29% bond keeps after tax rather than the taxable match; B multiplies by 1.22, adding the bracket instead of dividing by what is left after tax; D divides by the 0.22 bracket itself rather than by one minus the bracket.

<!-- calc: tax_equivalent_yield muni=4.29 rate=22 -> 5.50% -->
<!-- ANCHOR: ch07-tey -->
<!-- TAG: s2 | OUTLINE: 2.1.2 -->

**Q40.** A widowed customer's individual brokerage account carries a transfer-on-death designation naming her son. Her will, signed later, leaves all of her property to her daughter. When the customer dies, who receives the brokerage account?

A. The son, because the TOD designation controls over the will
B. The daughter, because the will was signed after the designation
C. The son and the daughter in equal shares, after probate
D. Her estate, which distributes the account under state law

### Answer key
**Q40: A** — Correct: a TOD designation supersedes a will, so the named beneficiary receives the account, and at death the designation can no longer be changed [VERIFY: finra_investor_transfer_on_death.txt (A TOD controls who inherits your assets; supersedes a will or trust)]. Why not the others: B gives the later will priority, but the account passes by the designation whatever the will says; C splits the account between both children, though the designation names one beneficiary; D sends the account through the estate, which is the step a TOD registration avoids.

<!-- ANCHOR: ch13-joint -->
<!-- TAG: s3 | OUTLINE: 3.2.2 -->

**Q41.** A customer holds a listed equity call option and asks exactly when the contract expires. For listed options, whose rules fix the expiration date and time?

A. The exchange where the customer first bought the option
B. The customer's own broker-dealer, in its account agreement
C. The SEC, through a separate rule for each options series
D. The Options Clearing Corporation

### Answer key
**Q41: D** — Correct: for a listed option, the expiration date and time come from OCC's rules, which set one expiration for every option on an underlying that shares an expiration month [VERIFY: finra_rule_4210.txt (definitions: expiration date)]. Why not the others: A names a trading venue, but expiration is set by the clearinghouse's rules; B gives one firm control over a standardized contract term; C credits the SEC with setting contract terms that OCC's rules fix.

<!-- ANCHOR: ch02-clearing -->
<!-- TAG: s1 | OUTLINE: 1.1.4 -->

**Q42.** In one account, a customer is short 1 call on a stock at a 60 strike and long 1 call on the same stock at a 55 strike, with the same expiration. The customer owns none of the stock. Under FINRA's options rule, how is the short call described?

A. Uncovered, because the customer holds no shares of the stock
B. Covered, because the long call's strike is at or below the short call's
C. Covered only if the long call's strike were above 60
D. Uncovered until the long call is exercised into shares

### Answer key
**Q42: B** — Correct: FINRA Rule 2360 treats a short call as covered when the same account holds, unit for unit, a long call of the same class whose exercise price is equal to or less than the short call's [VERIFY: finra_rule_2360.txt ((a)(10) Covered)]. Why not the others: A assumes only shares can cover a call, but a lower-strike long call also qualifies; C reverses the test, which asks for a long strike that is equal or lower; D waits for exercise, though the long call covers the position as it stands.

<!-- ANCHOR: ch08-covered -->
<!-- TAG: s2 | OUTLINE: 2.1.3 -->

**Q43.** A broker-dealer that carries retail accounts must schedule this year's independent test of its AML program. Its designated AML compliance officer offers to run the test personally. What does FINRA Rule 3310 allow?

A. The test may proceed if senior management approves the officer in writing
B. Neither the officer nor anyone reporting to the officer may conduct it
C. The officer may run it in alternate years, when no annual test is due
D. The officer may run it if an outside auditor reviews the results

### Answer key
**Q43: B** — Correct: independent testing may not be conducted by the designated AML compliance person, by a person who performs the functions being tested, or by anyone who reports to either of them [VERIFY: finra_rule_3310.txt (Supplementary Material .01(c))]. Why not the others: A borrows the senior-management approval that applies to the program itself, not to the choice of tester; C misreads the schedule, since a firm with customer accounts tests every calendar year and the officer is barred in any year; D offers an outside review as a cure, which the rule does not provide.

<!-- ANCHOR: ch14-program -->
<!-- TAG: s3 | OUTLINE: 3.2.3 -->

**Q44.** After six years of registration with a clean record, a representative left the industry 18 months ago. She elected nothing when her Form U5 was filed. Can she still join FINRA's continuing education program for maintaining her qualification?

A. No, because the election had to be made when the Form U5 was filed
B. No, because a qualification lapses one year after registration ends
C. Yes, within two years of termination, if she completes the CE that came due
D. Yes, at any time within the five years the program covers

### Answer key
**Q44: C** — Correct: a person may elect at the Form U5 submission or later, within two years from the termination, provided she completes within that window any continuing education that came due in the meantime [VERIFY: finra_rule_1240.txt ((c)(2))], and a representative qualification lapses after two years unregistered [VERIFY: finra_rule_1210.txt (.08)]. Why not the others: A treats the Form U5 filing as the sole window, but a later election within two years is allowed; B shortens the lapse, which comes after two years unregistered, not one; D stretches the election window to five years, which is how long the program can preserve the qualification, not how long she has to join.

<!-- ANCHOR: ch17-ce -->
<!-- TAG: s4 | OUTLINE: 4.1.1 -->

**Q45.** A customer is comparing a mutual fund with a privately offered hedge fund. Which statement about the hedge fund is accurate?

A. It need not offer daily redemption at NAV, but the antifraud rules still reach it
B. It must redeem its shares daily at NAV, just as a mutual fund does
C. It is exempt from the antifraud rules because it is not registered
D. Its manager owes no fiduciary duty to the fund or its investors

### Answer key
**Q45: A** — Correct: hedge funds escape the mutual fund protections that call for daily redemption and cap leverage, yet they face the same prohibitions against fraud as other market participants, and their managers owe the funds a fiduciary duty [VERIFY: investor_gov_hedge_funds.txt (What are hedge funds?)]. Why not the others: B applies the daily-redemption rule that hedge funds are not subject to; C confuses freedom from registration with freedom from the fraud rules; D denies the fiduciary duty the manager owes the fund.

<!-- ANCHOR: ch10-hedge -->
<!-- TAG: s2 | OUTLINE: 2.1.8 -->

**Q46.** A private company wants to raise $25 million in an offering that is not registered with the SEC. It plans to sell to 60 accredited investors and 12 investors who are not accredited, and it will not advertise or use any general solicitation. Which exemption fits this plan?

A. Rule 504 of Regulation D
B. Rule 506(c) of Regulation D
C. None, since buyers who are not accredited require SEC registration
D. Rule 506(b) of Regulation D

### Answer key
**Q46: D** — Correct: Rule 506(b) has no dollar cap and allows sales to any number of accredited investors plus no more than 35 purchasers who are not accredited, with no general solicitation [VERIFY: ecfr_17cfr230_506.txt ((b)(2)(i))] [VERIFY: ecfr_17cfr230_502.txt (general solicitation or general advertising)], while Rule 504 stops at $10 million in 12 months [VERIFY: ecfr_17cfr230_504.txt] and Rule 506(c) requires every purchaser to be accredited [VERIFY: ecfr_17cfr230_506.txt ((c))]. Why not the others: A caps the offering at $10 million, well below the $25 million planned; B demands that every buyer be accredited, and 12 here are not; C overlooks that Regulation D permits up to 35 buyers who are not accredited under Rule 506(b).

<!-- ANCHOR: ch03-reg-d -->
<!-- TAG: s1 | OUTLINE: 1.4 -->

**Q47.** A shareholder mails a signed proxy card voting for one slate of directors. A week later, before the election closes, she votes again online for a different slate. Which vote does the company record?

A. The online vote, the last one completed before the close
B. The mailed card, since a proxy once signed cannot be revoked
C. Neither of them, since two conflicting proxies cancel out
D. Both, with each one counted for half of her shares

### Answer key
**Q47: A** — Correct: a holder may change a vote before the election closes, and companies must record the last completed proxy [VERIFY: sec_proxy_voting_mechanics.txt (Can I change my vote after I have submitted it?)]. Why not the others: B treats the first proxy as irrevocable, but the vote may be changed before the close; C invents a cancellation rule, when the later proxy simply replaces the earlier one; D splits her shares between two instructions, but the company records one proxy, the last.

<!-- ANCHOR: ch12-corporate-actions -->
<!-- TAG: s3 | OUTLINE: 3.1.4 -->

**Q48.** A customer buys a Treasury STRIPS principal piece that matures in 12 years. She will receive no cash until maturity. How is the interest the STRIPS earns treated for federal income tax?

A. It is taxed only at maturity, when the cash finally arrives
B. It is tax-exempt, because Treasury securities are direct federal obligations
C. It must be reported in each year it is earned, even with no cash paid
D. It is taxed as a capital gain when the piece is sold or matures

### Answer key
**Q48: C** — Correct: interest earned on STRIPS must be reported in the year it is earned, and the holder's firm sends a Form 1099 each year [VERIFY: treasurydirect_strips.txt (Each STRIPS is subject to taxes)], and Treasury interest carries federal tax while escaping state and local tax [VERIFY: treasurydirect_notes.txt (Taxes)]. Why not the others: A defers the tax to maturity, which is when the cash arrives but not when the interest is taxed; B confuses federal backing with a federal tax exemption; D recasts yearly interest as a capital gain at the end.

<!-- ANCHOR: ch06-treasuries -->
<!-- TAG: s2 | OUTLINE: 2.1.2 -->

**Q49.** A corporation sells a new bond issue to institutional buyers who own none of its stock, and each bond comes with attached warrants. Which statement about those warrants is accurate?

A. They are void, since warrants may go only to existing stockholders
B. They are permitted, since warrants need not go to stockholders of record
C. They must be exercised within a subscription period of a few weeks
D. They give the bondholders a common stockholder's full voting rights at once

### Answer key
**Q49: B** — Correct: a warrant may be issued separately or attached to other securities such as bonds, and it is not necessarily issued to stockholders of record [VERIFY: finra_rule_11840.txt ((b) Definition, Warrants)]. Why not the others: A applies the pattern of a rights offering, which goes to existing holders, to warrants; C describes the short life of a right, not the multi-year life typical of a warrant; D gives a vote that a warrant holder lacks until exercising.

<!-- ANCHOR: ch05-warrants -->
<!-- TAG: s2 | OUTLINE: 2.1.1 -->

**Q50.** A participant leaving her job takes an eligible rollover distribution from her 401(k) plan as a check. The plan withholds 20% and pays her $40,000. To roll over the full distribution into an IRA within 60 days, how much must she deposit?

A. $32,000
B. $40,000
C. $48,000
D. $50,000

### Answer key
**Q50: D** — Correct: the payer withholds 20% of an eligible rollover distribution paid to the participant [VERIFY: irs_pub_590a.txt (the payer must withhold 20%)], so the $40,000 check is 80% of it and 40,000 / 0.80 = 50,000, and she may make up the withheld amount with funds from other sources [VERIFY: irs_pub_590a.txt (make up the amount withheld with funds from other sources)]. Why not the others: A withholds 20% a second time from the check; B rolls over the check alone, leaving the withheld part as a taxable distribution; C adds 20% of the check rather than restoring the full amount withheld.

<!-- ANCHOR: ch13-rollover -->
<!-- TAG: s3 | OUTLINE: 3.2.2 -->

**Q51.** A dealer selling a city's new bonds tells customers the city has never run a budget deficit, which the dealer knows is false. The dealer argues that municipal bonds are exempt securities under the Securities Act of 1933. Which response is accurate?

A. The exemption shields the dealer from every federal securities law that might apply
B. The statement can be addressed under MSRB rules alone, not federal law
C. The exemption is from registration, and antifraud provisions still reach the sale
D. The statement is allowed because municipal bonds need no prospectus

### Answer key
**Q51: C** — Correct: municipal issuers are generally exempt from the Securities Act's registration and prospectus requirements, but certain antifraud provisions still apply [VERIFY: msrb_glossary_2013.txt (SECURITIES ACT OF 1933)]. Why not the others: A stretches an exemption from registration into an exemption from the whole body of federal law; B overlooks the federal antifraud provisions that reach the sale; D treats the absence of a prospectus as permission to mislead.

<!-- ANCHOR: ch07-basics -->
<!-- TAG: s2 | OUTLINE: 2.1.2 -->

**Q52.** The FOMC wants to put upward pressure on short-term interest rates through open market operations. Which action by the Fed's trading desk fits that goal?

A. Selling Treasury securities, which drains bank reserves
B. Leaving the Fed's securities holdings unchanged
C. Buying Treasury securities, which adds to bank reserves
D. Buying agency securities from dealers to support their prices

### Answer key
**Q52: A** — Correct: an open market sale reduces reserve balances and puts upward pressure on the federal funds rate, which is a tightening move [VERIFY: fed_pf_conducting_monetary_policy.txt (an open market sale would reduce reserve balances)]. Why not the others: B takes no action, so it adds no new pressure on rates; C is an easing move that pushes short-term rates down; D is another purchase, which adds reserves and eases.

<!-- ANCHOR: ch04-open-market -->
<!-- TAG: s1 | OUTLINE: 1.3.1 -->

**Q53.** A customer invested $20,000 in fund shares that carry a 4% contingent deferred charge in the year she redeems. When she redeems, the shares are worth $16,000. If the fund figures the charge in the typical way, how much does she pay?

A. $160
B. $640
C. $720
D. $800

### Answer key
**Q53: B** — Correct: a back-end load is typically figured on the lesser of the initial investment or the value at redemption, so 16,000 x 0.04 = 640 [VERIFY: investor_gov_mf_etf_fees_bulletin.txt (lesser of the value of the initial investment or the value of the investment at redemption)]. Why not the others: A applies 4% to the $4,000 decline instead of to the redemption value; C applies 4% to the midpoint of the two values, a method the typical calculation does not use; D charges on the $20,000 invested, the larger of the two values.

<!-- ANCHOR: ch09-share-classes -->
<!-- TAG: s2 | OUTLINE: 2.1.4 -->

**Q54.** A registered representative resigns from a broker-dealer in March 2026 and ends every connection with the firm. Under SEC Rule 17a-4, how long must the firm keep her employment application?

A. Until the firm itself goes out of business
B. For at least 6 years after she first filed the application
C. For 3 years after it was filed
D. For at least 3 years after her employment ended

### Answer key
**Q54: D** — Correct: the employment record for each associated person is kept until at least three years after the person's employment and any other connection with the firm has ended [VERIFY: ecfr_17cfr240_17a_4.txt ((e)(1))]. Why not the others: A is the life-of-the-firm period for organizing documents such as minute books; B borrows the six-year period for blotters and ledgers and starts it at the wrong event; C starts the three years at filing rather than at her departure.

<!-- ANCHOR: ch14-records -->
<!-- TAG: s3 | OUTLINE: 3.2.4 -->

**Q55.** A U.S. investor holds shares of a company in a foreign country. That country's government suddenly restricts how much money investors may move out of the country. What effect on the investor's holding is most likely?

A. None, since the shares still trade on their home exchange
B. A gain in value, since the capital must stay in the country
C. An effect on the company alone, not on outside shareholders
D. Lower value and less liquidity for the holding

### Answer key
**Q55: D** — Correct: foreign currency controls can restrict or delay moving money out of a country, which can affect both the value and the liquidity of an investment [VERIFY: investor_gov_international_investing.txt (Changes in currency exchange rates and currency controls)]. Why not the others: A assumes home-market trading leaves the money free to leave the country; B treats trapped capital as a benefit to the holder; C ignores that the controls also reach investors trying to move money out.

<!-- ANCHOR: ch11-currency-political -->
<!-- TAG: s2 | OUTLINE: 2.2 -->

**Q56.** A registered representative plans to help a friend's private company sell shares to investors away from her firm. She will receive no cash, but the company will give her rights to buy some of its shares later. How does FINRA Rule 3280 treat the plan?

A. It is a paid deal, so the firm must approve or disapprove it in writing
B. Without any cash pay, a notice and a written acknowledgment are enough
C. Rights to buy shares are not compensation, so the rule does not apply
D. No notice is due, since the company is not a customer of her firm

### Answer key
**Q56: A** — Correct: selling compensation includes securities or rights to acquire securities, so this is a transaction for compensation, and the firm must state in writing whether it approves or disapproves her participation [VERIFY: finra_rule_3280.txt ((e)(2) Selling compensation)] [VERIFY: finra_rule_3280.txt ((c)(1))]. Why not the others: B applies the track for deals with no compensation, which this one does not qualify for; C reads the share rights as outside the definition, which names them; D looks at the company's ties to the firm, but the rule turns on her taking part in a securities transaction away from the firm.

<!-- ANCHOR: ch17-outside -->
<!-- TAG: s4 | OUTLINE: 4.2.2 -->

**Q57.** The beneficiary of a 529 savings account wins a full scholarship. The account owner wants the money to go toward the education of the beneficiary's younger brother instead. What is the federal tax result of naming the brother as the new beneficiary?

A. The earnings are taxed as income and also draw a 10% additional tax
B. None, since the brother is a member of the beneficiary's family
C. The owner must withdraw the balance and open a new account
D. Gift tax is due on the full balance at the time of the change

### Answer key
**Q57: B** — Correct: changing the designated beneficiary to another member of the family has no tax consequences [VERIFY: irs_529_plans_qa.txt (Can I change the beneficiary of a 529 plan I have set up?)]. Why not the others: A applies the treatment of a withdrawal for nonqualified use, but no money leaves the plan; C adds a withdrawal the change does not require; D attaches a tax to a family beneficiary change, which the IRS says carries none.

<!-- ANCHOR: ch10-529 -->
<!-- TAG: s2 | OUTLINE: 2.1.5 -->

**Q58.** A prospect, whose home phone is listed on the national do-not-call registry, emailed a firm five weeks ago asking about its municipal bond funds. She has no account and has signed no consent to be called. May a representative now call her about those funds?

A. Yes, because her inquiry within three months gives the firm a business relationship
B. No, because a number on the national registry may be called with signed written consent alone
C. No, since a business relationship requires an open account
D. Yes, as long as the call comes within a week of her inquiry

### Answer key
**Q58: A** — Correct: a person who asked the firm about one of its products or services in the three months before the call has an established business relationship with it, and that relationship lets the firm call a registry number [VERIFY: finra_rule_3230.txt ((m)(12)(C) three months)] [VERIFY: finra_rule_3230.txt ((b)(1) established business relationship exception)]. Why not the others: B treats written consent as the sole way past the registry, but the business relationship is a separate exception; C limits the relationship to account holders, though a recent inquiry also counts; D invents a one-week window, when the rule allows three months.

<!-- ANCHOR: ch15-telemarketing -->
<!-- TAG: s3 | OUTLINE: 3.2.5 -->

**Q59.** In a Treasury note auction, Treasury accepts competitive bids from the lowest yield upward. The accepted bids run from 4.10% to 4.15%, and a bid at 4.20% is rejected. What yield does a successful bidder who bid 4.10% receive?

A. 4.1%
B. 4.12%
C. 4.15%
D. 4.2%

### Answer key
**Q59: C** — Correct: every successful bidder receives the same rate or yield as the highest accepted bid, which here is 4.15% [VERIFY: treasurydirect_how_auctions_work.txt (All successful bidders get the same rate, yield, or discount margin as the highest accepted bid)]. Why not the others: A pays each bidder its own bid, which is not how the auction prices; B uses an average of the accepted bids rather than the highest; D is the rejected bid, which sat above the cutoff.

<!-- ANCHOR: ch06-treasuries -->
<!-- TAG: s2 | OUTLINE: 2.1.2 -->

**Q60.** An economist wants a measure that moves at about the same time as overall economic activity, so it shows where the economy stands now rather than where it is headed. Which of these is commonly classed that way?

A. Employees on nonfarm payrolls
B. New orders for manufactured goods
C. Average duration of unemployment
D. Average weekly hours in manufacturing

### Answer key
**Q60: A** — Correct: payroll employment is one of the commonly cited coincident indicators, which track activity as it happens [VERIFY: bea_composite_indexes_1980.txt (Table 3, coincident indicators: employees on nonagricultural payrolls)]. Why not the others: B is a leading indicator that tends to turn before the economy; C is a lagging indicator that moves after the turn; D is the factory workweek, which is also a leading indicator.

<!-- ANCHOR: ch04-indicators -->
<!-- TAG: s1 | OUTLINE: 1.3.2 -->

**Q61.** A state transportation agency sells short-term obligations that mature in 90 days. A bank line of credit backs them, and the agency plans to repay each maturing batch by selling new paper. What are these obligations?

A. Bond anticipation notes
B. Tax and revenue anticipation notes
C. Grant anticipation notes
D. Municipal commercial paper

### Answer key
**Q61: D** — Correct: municipal commercial paper is short-term paper usually backed by a bank line of credit, maturing within 270 days and typically retired with the proceeds of fresh paper, a practice known as a roll over [VERIFY: msrb_glossary_2013.txt (NOTE: Commercial paper)]. Why not the others: A is repaid from a later long-term bond sale; B is repaid from taxes and other revenues due later; C is repaid from expected grant money.

<!-- ANCHOR: ch07-notes -->
<!-- TAG: s2 | OUTLINE: 2.1.2 -->

**Q62.** A promoter plans to buy a stock heavily and spread favorable stories about it to drive the price up, then sell. Which security would be the easiest target for this scheme?

A. A large company's stock that trades millions of shares a day
B. A Treasury bond held mostly by institutions
C. A low-priced microcap stock that trades thinly
D. A broad index fund listed on a major exchange

### Answer key
**Q62: C** — Correct: microcap stocks are more susceptible to manipulation, because a small amount of buying or talk can move a thinly traded, low-priced share [VERIFY: investor_gov_market_manipulation.txt (Microcap stocks are more susceptible)]. Why not the others: A has so much daily volume that a promoter's buying barely moves it; B is a government security priced in a deep market; D holds many companies, so one promoter cannot move it much.

<!-- ANCHOR: ch16-manipulation -->
<!-- TAG: s3 | OUTLINE: 3.3.1 -->

**Q63.** A customer phones a dealer and, without any recommendation from the dealer, asks to buy an interest in a 529 savings plan. Does MSRB Rule G-17's fair-dealing obligation apply to the sale?

A. No, since the fair-dealing rule reaches recommended trades and nothing more
B. Yes, it covers each dealer sale of such an interest, recommended or not
C. No, since 529 plans answer to the IRS rather than to the MSRB
D. Yes, but just when the plan is sponsored by another state

### Answer key
**Q63: B** — Correct: the MSRB applies G-17's basic fair-dealing obligation to any dealer sale of an interest in a 529 college savings plan, whether or not the transaction was recommended [VERIFY: msrb_529_customer_protection.txt (Basic Customer Protection Obligation; regardless of whether the transaction has been recommended)]. Why not the others: A limits the rule to recommended trades, which the MSRB says it is not; C overlooks that dealers selling these plan interests answer to MSRB rules; D confuses the separate out-of-state disclosure duty with the reach of G-17.

<!-- ANCHOR: ch10-529 -->
<!-- TAG: s2 | OUTLINE: 2.1.5 -->

**Q64.** A preferred stock carries a $50 liquidation preference and a dividend rate of 6% per year, paid quarterly. How much does each quarterly dividend pay per share?

A. $0.75
B. $1.50
C. $3.00
D. $6.00

### Answer key
**Q64: A** — Correct: the rate is stated on the liquidation preference [VERIFY: sec_edgar_cumulative_preferred_424b5.txt (dividend rate per annum per $25.00 of liquidation preference)], so the yearly dividend is 50 x 0.06 = 3, and a quarterly payer splits it four ways [VERIFY: sec_edgar_cumulative_preferred_424b5.txt (We will pay quarterly dividends)], so 3 / 4 = 0.75 a share. Why not the others: B divides the yearly dividend by two, as if it were paid semiannually; C is the full year's dividend; D applies 6% to a $100 base instead of the $50 preference.

<!-- ANCHOR: ch05-preferred -->
<!-- TAG: s2 | OUTLINE: 2.1.1 -->

**Q65.** A customer closed her brokerage account two years ago. The firm still holds her old account records but has no continuing relationship with her. Under Regulation S-P, must the firm keep sending her its annual privacy notice?

A. Yes, for as long as the firm keeps any of her nonpublic personal information
B. Yes, for six years after the account closed
C. No, because the annual notice is not required for a former customer
D. No, but only after she sends a written opt-out request

### Answer key
**Q65: C** — Correct: the annual notice goes to customers while the relationship lasts, and a firm is not required to send one to a former customer, which an individual becomes when the brokerage account closes [VERIFY: ecfr_17cfr248_subpart_a.txt (248.5(b)(1) Termination of customer relationship)]. Why not the others: A ties the notice to record keeping rather than to the customer relationship; B borrows a record-retention period that has nothing to do with privacy notices; D makes an opt-out the trigger, but opt-outs govern sharing with nonaffiliated third parties, not the annual notice.

<!-- ANCHOR: ch14-privacy -->
<!-- TAG: s3 | OUTLINE: 3.2.4 -->

**Q66.** A registered representative has not completed this year's Regulatory Element content, and the deadline has passed. She now wants to add a new registration category with her firm. What applies?

A. She may add the category, since the deficiency concerns only her existing registration
B. She may add it if a principal of her firm approves in writing
C. She may add it, but her Firm Element training doubles
D. She may not register in another category until the deficiency is cleared

### Answer key
**Q66: D** — Correct: a person with a continuing education deficiency may not be registered in another registration category, at the same firm or another, until the deficiency is satisfied [VERIFY: finra_rule_1210.txt (.07)]. Why not the others: A treats the deficiency as limited to the current registration, but it blocks new categories as well; B gives the firm a power to override that the rule does not grant; C invents a training penalty in place of the bar.

<!-- ANCHOR: ch17-ce -->
<!-- TAG: s4 | OUTLINE: 4.1.1 -->

**Q67.** A representative's sales presentation for a mutual fund adds the fund's long-term capital gains distributions to its dividends and calls the total the fund's income yield. How does FINRA Rule 2341 treat this?

A. It is prohibited, since capital gains may not be shown as income yield
B. It is permitted if the gains were paid out within the past year
C. It is permitted for a fund that charges no front-end load
D. It is permitted as long as the same page also lists the fund's current NAV

### Answer key
**Q67: A** — Correct: Rule 2341 forbids a member to present a fund's long-term capital gains distributions as income yield, or to suggest they should be treated that way [VERIFY: finra_rule_2341.txt ((e) Selling Dividends)]. Why not the others: B adds a timing condition the rule does not contain; C ties the bar to the load, but the rule applies to fund recommendations generally; D treats a NAV disclosure as a cure for the misleading yield figure.

<!-- ANCHOR: ch09-open-end -->
<!-- TAG: s2 | OUTLINE: 2.1.4 -->

**Q68.** A news report says inflation is running above the Federal Reserve's longer-run goal of 2 percent. Which price measure does the Fed use to state that goal?

A. The consumer price index for urban households
B. The price index for personal consumption expenditures
C. The core consumer price index, leaving out food and energy
D. The producer price index for finished goods

### Answer key
**Q68: B** — Correct: the FOMC states its longer-run goal as 2 percent yearly inflation in the PCE price index, the index of prices for what households consume [VERIFY: fed_fomc_longer_run_goals.txt (statement on longer-run goals: PCE price index)]. Why not the others: A is the BLS consumer price index, a different and narrower measure; C removes food and energy from the CPI, which is not the measure the goal names; D tracks prices producers receive rather than consumer prices.

<!-- ANCHOR: ch04-indicators -->
<!-- TAG: s1 | OUTLINE: 1.3.2 -->

**Q69.** A representative forgot to time-stamp a customer's order. After the stock moves, he writes an earlier time on the order ticket so it looks as if the order came in before the move. The customer lost nothing. How should this be viewed?

A. Acceptable, since the time he wrote down is within minutes of the real one
B. Acceptable if the customer later confirms the order in writing
C. Falsifying the firm's records, which FINRA treats as serious misconduct
D. A problem only if the customer lost money on the trade

### Answer key
**Q69: C** — Correct: altering a record such as an order ticket makes the firm's books false, and FINRA treats falsification of records as serious misconduct with its own sanction guideline [VERIFY: finra_sanction_guidelines.txt (Forgery, Unauthorized Use of Signatures, or Falsification of Records)] [VERIFY: finra_rule_4511.txt ((a))]. Why not the others: A excuses a false entry because the gap is small; B lets a later confirmation cure a record that was changed after the fact; D makes customer harm the test, when the false record is itself the violation.

<!-- ANCHOR: ch16-records -->
<!-- TAG: s3 | OUTLINE: 3.3.3 -->

**Q70.** A bond with a $1,000 par value pays $22.50 of interest every six months and trades at $1,125. What is its current yield?

A. 2%
B. 4%
C. 4.5%
D. 5.06%

### Answer key
**Q70: B** — Correct: current yield divides the yearly interest by the market price, so the yearly interest is 22.50 x 2 = 45, and 45 / 1,125 x 100 = 4.00, which makes the current yield 4% [VERIFY: finra_investor_bond_yield.txt (Current yield)]. Why not the others: A divides one semiannual payment by the price; C divides the interest by par, which gives the nominal yield; D multiplies the 4.5% coupon by the price ratio instead of dividing by the price.

<!-- calc: current_yield coupon=45 price=1125 -> 4.00% -->
<!-- ANCHOR: ch06-yields -->
<!-- TAG: s2 | OUTLINE: 2.1.2 -->

**Q71.** A registered representative wants to borrow $15,000 from a customer who has been her close friend since college, long before the customer opened an account. Her firm's written procedures permit such loans. What must happen before she takes the loan?

A. Nothing more, since a friendship that predates the account is an approved basis
B. The customer must sign a promissory note that is filed with FINRA
C. Her branch manager must be told within 30 days after the loan
D. She notifies the firm, which must approve it in writing in advance

### Answer key
**Q71: D** — Correct: a loan based on a personal relationship outside the brokerage relationship is a permitted category [VERIFY: finra_rule_3240.txt ((a)(2)(D))], but the registered person must notify the firm beforehand and the firm must pre-approve it in writing [VERIFY: finra_rule_3240.txt ((b)(1) pre-approve in writing)]. Why not the others: A stops at the permitted category and skips the notice and approval that category requires; B sends paperwork to FINRA, which the rule does not call for; C lets the representative report the loan afterward, when the firm must approve it beforehand.

<!-- ANCHOR: ch16-customer-funds -->
<!-- TAG: s3 | OUTLINE: 3.3.3 -->

**Q72.** Market rates fall steadily after a customer buys a fixed-rate bond. Why may her realized return fall short of the yield to maturity she was quoted at purchase?

A. The bond's fixed coupon rate is reset lower each time market rates fall
B. Coupons may be reinvested at lower rates than the quoted yield assumed
C. The issuer may reduce the face value it repays when rates fall
D. Falling rates push the bond's price below par before it matures

### Answer key
**Q72: B** — Correct: computations of yield to maturity usually take for granted that every coupon earns the same rate when reinvested, an outcome moving rates seldom allow, so reinvesting at lower rates leaves the realized return below the quoted figure, which is reinvestment risk [VERIFY: finra_investor_bond_yield.txt (computations of YTM generally make that assumption)]. Why not the others: A gives a fixed-rate bond a floating coupon; C invents a cut in the face value, which the issuer repays in full; D reverses the price effect, since falling rates raise bond prices.

<!-- ANCHOR: ch11-rates -->
<!-- TAG: s2 | OUTLINE: 2.2 -->

**Q73.** A clearing firm carries an introducing firm's customer accounts under a fully disclosed agreement. The introducing firm would like to produce and mail the account statements itself. Under FINRA Rule 4311, what does this require?

A. Only a clause in the carrying agreement signed by both firms
B. Written consent from each customer whose statements it would begin sending
C. The carrying firm's authorization, with FINRA's prior written approval
D. Nothing, since sending statements is the introducing firm's job

### Answer key
**Q73: C** — Correct: a fully disclosed carrying agreement must give the carrying firm the job of preparing and sending statements, and the carrying firm may authorize the introducing firm to do it on its behalf with FINRA's prior written approval [VERIFY: finra_rule_4311.txt ((c)(2))]. Why not the others: A leaves out the FINRA approval the rule demands; B substitutes customer consent for that approval; D reverses the default, which assigns statements to the carrying firm.

<!-- ANCHOR: ch02-broker-dealers -->
<!-- TAG: s1 | OUTLINE: 1.1.4 -->

**Q74.** An investor buys a stock at $25 a share, collects $1.25 a share in dividends, and sells a year later at $28. Leaving out commissions and taxes, what total return did the position earn?

A. 5%
B. 12%
C. 15.18%
D. 17%

### Answer key
**Q74: D** — Correct: total return adds the price change to the income and divides by the starting value, so 28 - 25 + 1.25 = 4.25, and 4.25 / 25 x 100 = 17.00, which makes the total return 17% [VERIFY: finra_investor_bond_yield.txt (To figure total return)]. Why not the others: A counts the dividends alone, which is a dividend yield; B counts the price change alone; C divides by the $28 sale price instead of the $25 starting value.

<!-- calc: total_return buy=25 sell=28 income=1.25 -> 17.00% -->
<!-- ANCHOR: ch12-returns -->
<!-- TAG: s3 | OUTLINE: 3.1.2 -->

**Q75.** An operations clerk at a broker-dealer holds no registration. An acquaintance asks him to help sell shares in a private real estate venture to outside investors for a fee. Does FINRA Rule 3280 apply to him?

A. Yes, since associated persons fall under it whether or not they are registered
B. No, since the rule covers registered representatives alone
C. No, since an interest in a real estate venture is never a security
D. Yes, but just when the sales take place on the firm's premises

### Answer key
**Q75: A** — Correct: no person associated with a member may take part in any manner in a private securities transaction except as Rule 3280 allows, so the rule reaches unregistered associated persons too [VERIFY: finra_rule_3280.txt ((a) Applicability)]. Why not the others: B limits the rule to registered persons, though it applies to everyone associated with a member; C treats shares in a private venture as something other than securities; D adds a location test the rule does not contain.

<!-- ANCHOR: ch17-outside -->
<!-- TAG: s4 | OUTLINE: 4.2.2 -->
