# SME ledger: Chapter 5, Equity Securities (manuscript/05-equity.md)

Source verification 2026-10-22 against the primary texts cached in
`tools/refcache/`. One row per `[VERIFY: …]` tag (81) in file order, then the two
closed FACT-CHECK comments. Issuer EDGAR filings are feature-definition sources
only (drafting notes); no issuer is named in print. No row of
`sme/00-high-risk.md` section 1 is printed in this chapter (Rule 144 is a
one-sentence pointer to Ch3 with no figures).

Result codes: **Y** supported as printed · **FIXED-CITE** tag corrected ·
**FETCHED-Y** supported by a newly cached primary source · **CHANGED** printed
wording corrected · **HEDGED** hedged in print (dated / "check finra.org"),
hedge text grepped in the publish PDF · **SME** open, no primary source
settles it yet · **ESCALATE** open, waiting on a controller ruling ·
**N/A** moot, the claim is not printed.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | 05-equity.md:19 | stock = ownership in a corporation; also called equity | investor_gov_stocks.txt l.4 'gives stockholders a share of ownership in a company'; 'also are called equities' (https://www.investor.gov/introduction-investing/investing-basics/investment-products/stocks) | CHANGED | 'proportional claim on the company's assets and profits' not in source; reworded to 'makes you a part owner of the company' |
| 2 | 05-equity.md:19 | every publicly traded company issues common stock | finra_investor_stocks.txt l.48 'All publicly traded companies issue common stock.' (https://www.finra.org/investors/investing/investment-products/stocks) | Y |  |
| 3 | 05-equity.md:21 | gain via price rise and dividends from earnings | investor_gov_stocks.txt l.5-6 'Capital appreciation ... Dividend payments ... distributes some of its earnings' | Y |  |
| 4 | 05-equity.md:21 | board may pay, lower or stop common dividend | finra_investor_stocks.txt l.49 'may pay dividends, but it doesn't have to ... cut ... or eliminate it' | Y |  |
| 5 | 05-equity.md:23 | failed company: shares can be worthless, lose whole investment | finra_investor_bankruptcy_shareholders.txt l.43, l.46 'could result in loss of your entire investment' (https://www.finra.org/investors/insights/what-corporate-bankruptcy-means-shareholders) | Y | limited-liability sentence is the hedged FACT-CHECK row 82 |
| 6 | 05-equity.md:25 | share classes differ in price, dividends, votes; nontraded founder class with super votes | finra_investor_stocks.txt l.61-64 'own less than half of the total shares ... but control the outcome' | Y |  |
| 7 | 05-equity.md:41 | Q1 key: every public company issues common; preferred and classes optional | finra_investor_stocks.txt l.48, l.51 'Some companies also issue preferred stock', l.60 | Y |  |
| 8 | 05-equity.md:53 | Q2 key: common dividend not assured; board can cut or eliminate | finra_investor_stocks.txt l.49 'can cut the amount of the dividend or eliminate it altogether' | Y | why-not D: l.53 preferred paid first |
| 9 | 05-equity.md:65 | Q3 key: extra-vote class controls with under half the shares | finra_investor_stocks.txt l.62-64 'super voting power' | Y |  |
| 10 | 05-equity.md:71 | common stock votes at meetings, notably to elect the board | investor_gov_stocks.txt l.21 'entitles owners to vote at shareholder meetings'; investor_gov_cumulative_voting.txt l.2 'single nominee for the board of directors' | FIXED-CITE | board-election part added cumulative-voting glossary to the tag |
| 11 | 05-equity.md:73 | vote total = shares x seats being filled | investor_gov_cumulative_voting.txt l.2 'four directors and you hold 500 shares ... 2,000 votes total' (https://www.investor.gov/introduction-investing/investing-basics/glossary/cumulative-voting) | Y |  |
| 12 | 05-equity.md:76 | cumulative: stack all votes; helps minority holders win a seat | investor_gov_cumulative_voting.txt l.2 'helps strengthen the ability of minority shareholders to elect a director' | Y |  |
| 13 | 05-equity.md:78 | filings describe voting rights and board classification with cumulative voting | ecfr_17cfr229_202.txt (a)(1)(v)-(vi) l.39, l.44 'classification of the Board ... where cumulative voting is permitted' (https://www.ecfr.gov/current/title-17/section-229.202) | Y |  |
| 14 | 05-equity.md:82 | preferred stock usually has no vote | investor_gov_stocks.txt l.23 'usually don't have voting rights' | Y |  |
| 15 | 05-equity.md:94 | Q4 key: statutory, up to 600 votes per nominee | investor_gov_cumulative_voting.txt l.2 'maximum of 500 shares for each one candidate' | Y | calc 600 x 1 / 600 x 3 consistent |
| 16 | 05-equity.md:106 | Q5 key: cumulative strengthens minority holder's one seat | investor_gov_cumulative_voting.txt l.2 'minority shareholders to elect a director' | Y |  |
| 17 | 05-equity.md:118 | Q6 key: 250 x 4 = 1,000, all to one nominee | investor_gov_cumulative_voting.txt l.2 'could choose to vote all 2,000 votes for one candidate' | Y |  |
| 18 | 05-equity.md:130 | Q7 key: common stock carries the vote | investor_gov_stocks.txt l.21 'entitles owners to vote at shareholder meetings' | Y |  |
| 19 | 05-equity.md:136 | Ch 7 trustee liquidates by seniority; Ch 11 may reorganize, sale possible | finra_investor_bankruptcy_shareholders.txt l.50, l.57 'court-appointed trustee'; 'may undergo reorganization and continue to operate' | Y |  |
| 20 | 05-equity.md:138 | lenders before owners; secured before unsecured; preferred before common | finra_investor_bankruptcy_shareholders.txt l.51-56 (five-tier list); investor_gov_stocks.txt l.37 | Y |  |
| 21 | 05-equity.md:146 | subordinated debentures wait behind senior debt | sec_ib_corporate_bonds.txt l.97-101 'senior debentures will have a higher priority claim' (https://www.sec.gov/files/ib_corporatebonds.pdf) | Y |  |
| 22 | 05-equity.md:148 | common collects only what remains, maybe zero | investor_gov_stocks.txt l.37 'you get whatever is left, which may be nothing' | Y |  |
| 23 | 05-equity.md:150 | figure simplified; common is the residual claim | sec_ib_corporate_bonds.txt l.110-112 'some of whom may have equal or higher claims' | Y |  |
| 24 | 05-equity.md:162 | Q8 key: all debt incl. subordinated paid before preferred | finra_investor_bankruptcy_shareholders.txt l.52-55 (tiers 1-4) | Y |  |
| 25 | 05-equity.md:174 | Q9 key: secured, subordinated, preferred, common | finra_investor_bankruptcy_shareholders.txt l.52-56 | Y |  |
| 26 | 05-equity.md:186 | Q10 key: common last in line, collects remainder | investor_gov_stocks.txt l.37 'common stockholders are the last in line' | Y |  |
| 27 | 05-equity.md:198 | Q11 key: Ch 7, trustee sells assets, pays by seniority | finra_investor_bankruptcy_shareholders.txt l.50 'stops operating ... put up for sale by a court-appointed trustee' | Y |  |
| 28 | 05-equity.md:204 | preferred: fixed dividend like a coupon, paid before common | finra_investor_stocks.txt l.51-53 'usually guarantees a fixed dividend ... paid out before dividends on common' | Y |  |
| 29 | 05-equity.md:204 | ahead of common, behind bondholders; usually no vote | finra_investor_stocks.txt l.55 'lower on the list than bondholders'; investor_gov_stocks.txt l.23 | Y |  |
| 30 | 05-equity.md:204 | straight preferred falls little in slumps, rises little when common soars | finra_investor_stocks.txt l.54 'doesn't lose much value ... doesn't increase much either' | Y |  |
| 31 | 05-equity.md:206 | issuers warn higher market rates can lower preferred price | sec_edgar_cumulative_preferred_424b5.txt l.807-809 'higher market interest rates could cause the market price ... to decrease' | Y | issuer filing = feature-definition source only; issuer not named |
| 32 | 05-equity.md:208 | registration must state cumulative/noncumulative, convertible/redeemable | ecfr_17cfr229_202.txt Instruction 1.A l.279 'whether cumulative or non-cumulative ... if convertible or redeemable' | Y |  |
| 33 | 05-equity.md:212 | cumulative: arrears plus current dividend paid before common | sec_edgar_participating_preferred_cod.txt l.100-106 Section 4 'until all accrued and unpaid dividends ... paid in full' | Y | feature-definition source; no junior dividends while in arrears |
| 34 | 05-equity.md:218 | filings describe repurchase/redemption limits while in arrears | ecfr_17cfr229_202.txt (a)(3) l.79 'restriction on the repurchase or redemption ... while there is any arrearage' | Y |  |
| 35 | 05-equity.md:220 | issuer filings show cumulative, noncumulative, participating features | sec_edgar_cumulative_preferred_424b5.txt l.395 'accrue and are cumulative'; noncumulative_424b5 l.1162 'cease to accrue'; participating_cod l.60 'greater of' | Y | issuers not named in print |
| 36 | 05-equity.md:224 | redemption option is the issuer's; used after rates fall, reinvestment | sec_edgar_cumulative_preferred_424b5.txt l.850-851 'when prevailing interest rates have declined'; noncumulative_424b5 l.1208 'not be redeemable at the option of the holders' | Y |  |
| 37 | 05-equity.md:224 | callable issues pay higher rate to compensate call risk | investor_gov_callable_bonds.txt l.8 'often have a higher annual return to compensate' (https://www.investor.gov/introduction-investing/investing-basics/glossary/callable-or-redeemable-bonds) | Y | print attributes it to callable bonds and says 'generally described' |
| 38 | 05-equity.md:238 | Q12 key: cumulative, 5 x 3 = 15 before common | sec_edgar_cumulative_preferred_424b5.txt l.395; participating_cod l.100-106 Section 4; ecfr_17cfr229_202.txt Instr. 1.A | Y | arithmetic checked |
| 39 | 05-equity.md:250 | Q13 key: noncumulative missed dividend gone | sec_edgar_noncumulative_preferred_424b5.txt l.1162 'unpaid dividend will cease to accrue and cease to be payable' | Y |  |
| 40 | 05-equity.md:262 | Q14 key: call when rates fall | sec_edgar_cumulative_preferred_424b5.txt l.850; investor_gov_callable_bonds.txt l.8 'when current interest rates drop below' | Y |  |
| 41 | 05-equity.md:274 | Q15 key: reinvestment risk after call | sec_edgar_cumulative_preferred_424b5.txt l.851; sec_edgar_noncumulative_preferred_424b5.txt l.1222 'may not be able to reinvest the redemption proceeds' | Y |  |
| 42 | 05-equity.md:286 | Q16 key: fixed dividend first, little price growth | finra_investor_stocks.txt l.51-54 | Y |  |
| 43 | 05-equity.md:298 | Q17 key: participating = greater of fixed sum or multiple of common dividend | sec_edgar_participating_preferred_cod.txt l.60 'greater of (a) $10.00 or (b) ... one thousand (1,000) times' | Y |  |
| 44 | 05-equity.md:310 | Q18 key: rising rates lower straight preferred price | sec_edgar_cumulative_preferred_424b5.txt l.809 'could cause the market price ... to decrease' | Y |  |
| 45 | 05-equity.md:375 | convertible: holder usually decides; some issues give company the choice | investor_gov_convertible_securities.txt l.2 'In most cases, the holder ... In other cases, the company' (https://www.investor.gov/introduction-investing/investing-basics/glossary/convertible-securities) | Y |  |
| 46 | 05-equity.md:375 | conventional formula fixed; filing must give terms of conversion | investor_gov_convertible_securities.txt l.4 'conversion formula is generally fixed'; ecfr_17cfr229_202.txt (a)(1)(ii) 'terms of conversion' | Y |  |
| 47 | 05-equity.md:399 | conversion dilutes ownership and earnings per share | investor_gov_convertible_securities.txt l.4 'reduction in earnings per share and proportional ownership' | Y |  |
| 48 | 05-equity.md:411 | Q22 key: holder usually decides conversion | investor_gov_convertible_securities.txt l.2 | Y |  |
| 49 | 05-equity.md:464 | Q26 key: conversion dilutes existing holders | investor_gov_convertible_securities.txt l.4, l.12 'own proportionally less of the company' | Y |  |
| 50 | 05-equity.md:470 | right = privilege to holders of record to subscribe, usually pro rata | finra_rule_11840.txt (a) l.6 'offered to holders of record ... (usually on a pro rata basis)' (https://www.finra.org/rules-guidance/rulebooks/finra-rules/11840) | Y |  |
| 51 | 05-equity.md:472 | preemptive right varies; registrant must outline preemption rights | ecfr_17cfr229_202.txt (a)(1)(viii) l.54 'preemption rights'; investor_gov_convertible_securities.txt l.4 (dilution) | CHANGED | 'depends on the company's own documents' unsupported; reworded to 'varies from company to company, and a company registering its stock must outline any preemption rights in its filing' |
| 52 | 05-equity.md:474 | one right per share; trading unit 100 rights | finra_rule_11840.txt (c) l.14 'one right accruing to each share ... unit of trading in rights shall be 100' | Y |  |
| 53 | 05-equity.md:474 | offer sets subscription price and exercise period | ecfr_17cfr229_202.txt (c)(2) l.169 'The period during which and the price at which ... exercisable' | Y | below-market price already hedged in print ('often described', 'check each offer's terms') |
| 54 | 05-equity.md:482 | warrants usually valid for years (rights short-lived) | finra_rule_11840.txt (b) l.10 'usually valid for several years' | Y |  |
| 55 | 05-equity.md:494 | Q27 key: rights offering, pro rata to holders of record | finra_rule_11840.txt (a) l.6 | Y |  |
| 56 | 05-equity.md:506 | Q28 key: one right per share | finra_rule_11840.txt (c) l.14 | Y |  |
| 57 | 05-equity.md:518 | Q29 key: lapsed rights leave holder diluted | finra_rule_11840.txt (a); ecfr_17cfr229_202.txt (a)(1)(viii); investor_gov_convertible_securities.txt l.4 | Y |  |
| 58 | 05-equity.md:530 | Q30 key: rights trade; unit 100 rights | finra_rule_11840.txt (c) l.14 'transactions in rights ... unit of trading in rights shall be 100' | Y |  |
| 59 | 05-equity.md:536 | warrant: separate or attached, not only to holders, valid years | finra_rule_11840.txt (b) l.10 'issued separately or accompanying other securities ... not necessarily issued to stockholders' | Y |  |
| 60 | 05-equity.md:536 | exercise price often above market at issue | finra_investor_spac_warrants.txt l.10 'often a premium to the stock price at the time the warrant is issued' (https://www.finra.org/investors/insights/spac-warrants-5-tips) | Y |  |
| 61 | 05-equity.md:546 | issuer may redeem after notice; missed exercise leaves warrant near worthless | finra_investor_spac_warrants.txt l.22 'could expire nearly worthless ... if the investor does not exercise' | CHANGED | 'Many let the issuer redeem' overstated (source is SPAC-specific; terms 'vary greatly' l.12); changed to 'Some' |
| 62 | 05-equity.md:546 | filing states exercise price, period and other material terms | ecfr_17cfr229_202.txt (c)(2), (c)(5) l.169 'period during which and the price at which' | Y |  |
| 63 | 05-equity.md:558 | Q31 key: warrants usually valid for several years | finra_rule_11840.txt (b) l.10 | Y |  |
| 64 | 05-equity.md:570 | Q32 key: exercise price often at a premium at issue | finra_investor_spac_warrants.txt l.10 | Y |  |
| 65 | 05-equity.md:582 | Q33 key: unexercised redeemed warrant near worthless | finra_investor_spac_warrants.txt l.22, l.27 'will be void ... entitled to receive only the redemption price of $0.01' | Y |  |
| 66 | 05-equity.md:588 | U.S. depositary bank holds shares, issues ADRs; ratio 1, several or fraction | sec_adr_investor_bulletin.txt l.10-18 'one-for-one ... fraction of a share or multiple shares'; investor_gov_adrs.txt l.28 'U.S. depositary banks issue' (https://www.sec.gov/investor/alerts/adr-bulletin.pdf) | Y |  |
| 67 | 05-equity.md:588 | ADRs trade in dollars, U.S. settlement; can surrender for shares | sec_adr_investor_bulletin.txt l.5-8 'trade in U.S. dollars and clear through U.S. settlement systems'; l.27-28 'surrender' | Y |  |
| 68 | 05-equity.md:590 | ADR price follows home price adjusted for ratio | investor_gov_adrs.txt l.28 'corresponds to the price of the foreign stock in its home market, adjusted' | Y | currency sentence untagged and hedged ('generally expected') |
| 69 | 05-equity.md:592 | sponsored vs unsponsored programs | sec_adr_investor_bulletin.txt l.33-47 'set up without the cooperation ... initiated by a broker-dealer' | Y |  |
| 70 | 05-equity.md:593 | Level 1/2/3 features; only Level 1 may be unsponsored | sec_adr_investor_bulletin.txt l.74-89, l.43-45 'It is the only type of facility that may be unsponsored' | Y |  |
| 71 | 05-equity.md:594 | registered on Form F-6, deposit terms only | sec_adr_investor_bulletin.txt l.53-59 'always registered with the SEC on a Form F-6 ... no information about the non-U.S. company' | Y |  |
| 72 | 05-equity.md:595 | custody fee commonly taken from dividends | sec_adr_investor_bulletin.txt l.67-69 'subtract the amount of the fee from the gross dividends' | Y |  |
| 73 | 05-equity.md:597 | foreign issuers follow home-country disclosure; less comparable | sec_adr_investor_bulletin.txt l.107-111 'generally only required to disclose what is required in their home country' | Y |  |
| 74 | 05-equity.md:609 | Q34 key: U.S. depositary bank issues ADRs | sec_adr_investor_bulletin.txt l.20-24 'ADRs are created by a depositary bank'; investor_gov_adrs.txt l.28 | Y |  |
| 75 | 05-equity.md:609 | Q34 why-not D: DTC passes dividends, does not issue | sec_adr_investor_bulletin.txt l.74-75 'DTC allocates the net dividend to its users' | Y |  |
| 76 | 05-equity.md:621 | Q35 key: ADR can represent a fraction of a share | sec_adr_investor_bulletin.txt l.10-11; investor_gov_adrs.txt l.28 'or a fraction of a share' | Y |  |
| 77 | 05-equity.md:633 | Q36 key: custody fee subtracted from dividends | sec_adr_investor_bulletin.txt l.67-69 | Y |  |
| 78 | 05-equity.md:645 | Q37 key: unsponsored Level 1, OTC, no capital raising | sec_adr_investor_bulletin.txt l.74-78 'only type of facility that may be unsponsored' | Y |  |
| 79 | 05-equity.md:659 | Q38 key: Level 1 files only Form F-6 | sec_adr_investor_bulletin.txt l.78 'Form F-6 would be the only form required'; l.46 F-1/F-3/F-4 for capital | Y |  |
| 80 | 05-equity.md:671 | Q39 key: registration must state cumulative or noncumulative | ecfr_17cfr229_202.txt Instruction 1.A l.279 | Y |  |
| 81 | 05-equity.md:683 | Q40 key: most Ch 11 plans cancel old shares | finra_investor_bankruptcy_shareholders.txt l.70 'most reorganization plans ... cancel existing shares' | Y | why-not A: l.65 'especially uncommon' |
| 82 | 05-equity.md:29 | FACT-CHECK (c): limited liability, printed as general description | finra_investor_bankruptcy_shareholders.txt l.46 supports only loss of entire investment | HEDGED | print l.23 'generally described as stopping there' / 'usually called limited liability'; no item keys on it; grep hedge text in publish PDF |
| 83 | 05-equity.md:222 | FACT-CHECK (a): participating = greater of fixed amount or 1,000x common dividend | sec_edgar_participating_preferred_cod.txt l.60 'greater of (a) $10.00 or (b) ... one thousand (1,000) times' | Y | issuer not named in print |
