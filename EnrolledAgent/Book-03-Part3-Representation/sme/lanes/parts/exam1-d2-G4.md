# SME ledger: Exam 1, d2 lane part G4 (drafts/parts/exam1-d2-G4.md, Q45-Q60)

Rows: one per VERIFY tag and per FACT-CHECK comment, in item order. Result codes per sme/_TEMPLATE.md; no key letters printed. Every quote re-read in the cached refcache file on 2026-11-25; computations re-run in python (note column).

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | exam1-d2:Q45 | monthly disposable income where actual national-standard and housing spending exceed the standards and court-o | irs_cfs.txt l.11 'spent, or the local standard, whichever is less.' | Y | python: 867 + 90 = 957, ok; 957 + 280 = 1,237, ok; 1,237 + 1,980 = 3,217, ok; 3,217 + 610 = 3,827, ok; 3,827 + 330 = 4,157, ok; 4,157 + 1,150 = 5,307, ok; 5,307 + 450 = 5,757, ok; 6,100 - 5,757 = 343 ok; 2,240 - 1,980 = 260 ok; 343 + 450 = 793. ok |
| 2 | exam1-d2:Q45 | monthly disposable income where actual national-standard and housing spending exceed the standards and court-o | irm_5_15_1.txt l.1221 'Court Ordered Payments' | Y |  |
| 3 | exam1-d2:Q46 | a business uses Form 433-B as its collection information statement | irm_5_15_1.txt l.743 'Form 433-B, Collection Information Statement for Businesses' | Y |  |
| 4 | exam1-d2:Q47 | forced sale value = reduction of up to 25 percent of FMV for a sale not made by a willing seller | irm_5_15_1.txt l.2941 'be reduced by an amount not to exceed 25% to get the FSV of' | Y |  |
| 5 | exam1-d2:Q48 | "acquiescence" in an Action on Decision: the IRS will follow the holding for same controlling facts | irm_4_10_7.txt l.1301 'acquiescence' | Y |  |
| 6 | exam1-d2:Q49 | "superseded" means the new ruling restates the old one's substance | irm_4_10_7.txt l.1125 'situation where the new ruling does nothing more than restate the substance and situation' | Y |  |
| 7 | exam1-d2:Q50 | wage earner's records: only enough to let the IRS determine the correct tax on wages (1.6001-1(b)) | cfr26_1_6001_1.txt l.67 'includes salaries, wages, or similar' | Y |  |
| 8 | exam1-d2:Q51 | 25 percent omission test for a business uses gross receipts before cost of goods sold (computation) | usc26_6501.txt l.250 ') prior to diminution by the cost of such sales or services;' | Y | python: 0.25 x 300,000 = 75,000, ok; 300,000 - 180,000 = 120,000 ok; 0.25 x 120,000 = 30,000, ok |
| 9 | exam1-d2:Q51 | 25 percent omission test for a business uses gross receipts before cost of goods sold (computation) | usc26_6501.txt l.5 'tax imposed by this title shall be assessed within 3 years after the' | Y |  |
| 10 | exam1-d2:Q52 | restricted consent: limits to issues; IRS drafts the restrictive language (EXCEPT) | p1035.txt l.34 'Because of these restrictions, the Service identifies the consent. Once the original date under' | Y |  |
| 11 | exam1-d2:Q52 | restricted consent: limits to issues; IRS drafts the restrictive language (EXCEPT) | p1035.txt l.112 '● Refuse to sign the consent –Taxes other Refuse to sign the consent –' | Y |  |
| 12 | exam1-d2:Q53 | continuous absence from the U.S. of at least 6 months suspends the collection period | usc26_6503.txt l.23 'of absence is for a continuous period of at least 6 months. If the' | Y |  |
| 13 | exam1-d2:Q54 | private delivery service counts only if designated (EXCEPT) | usc26_7502.txt l.134 'designated delivery service' | Y |  |
| 14 | exam1-d2:Q54 | private delivery service counts only if designated (EXCEPT) | usc26_7502.txt l.12 'date of the United States postmark stamped on the cover in which such return,' | Y |  |
| 15 | exam1-d2:Q55 | section 7201 maximum fine and prison term for an individual | usc26_7201.txt l.4 'be fined not more than $100,000 ($500,000 in the case of a corporation), or' | Y |  |
| 16 | exam1-d2:Q56 | pass-through item disclosed on the entity's return; if not, the partner may disclose | i8275.txt l.11 'For items attributable to a pass-through entity,' | Y |  |
| 17 | exam1-d2:Q56 | pass-through item disclosed on the entity's return; if not, the partner may disclose | i8275.txt l.129 'disclose with a timely filed original return (determined with' | Y |  |
| 18 | exam1-d2:Q57 | earliest start of a contact period 45 days after the notice (date) | usc26_7602.txt l.38 'the taxpayer not later than 45 days before the beginning of such period.' | Y |  |
| 19 | exam1-d2:Q57 | notice March 17, 2027 + 45 days = May 1, 2027; +30 = April 16; +60 = May 16; +90 = June 15 | usc26_7602 (c)(1) (date rule; re-computed) | Y | python: [datetime.date(2027, 4, 16), datetime.date(2027, 5, 1), datetime.date(2027, 5, 16), datetime.date(2027, 6, 15)] |
| 20 | exam1-d2:Q58 | signing Form 911 consents to TAS third-party contacts without the 7602(c) notice | f911.txt l.51 'third parties, I understand that I will not receive' | Y |  |
| 21 | exam1-d2:Q59 | income-related identity theft (someone working under the victim's SSN) | irm_25_23_1.txt l.260 'other personal information has been used to obtain or maintain employment. Their SSN may' | Y |  |
| 22 | exam1-d2:Q59 | income-related identity theft (someone working under the victim's SSN) | f14039.txt l.20 'form if dependent’s identity was misused by a parent or guardian in filing taxes,' | Y |  |
| 23 | exam1-d2:Q60 | appeals from the Court of Federal Claims go to the Federal Circuit | irm_4_10_7.txt l.1417 'was established in October 1982 to hear appeals of decisions of the United States' | Y |  |
| 24 | exam1-d2:Q60 | appeals from the Court of Federal Claims go to the Federal Circuit | irm_4_10_7.txt l.1392 'Either the taxpayer or the government may appeal decisions of the Tax Court (except' | Y |  |
| 25 | exam1-d2:Q60 | appeals from the Court of Federal Claims go to the Federal Circuit | irm_4_10_7.txt l.1429 'a petition for a "writ of certiorari." If the Supreme Court accepts the petition,' | Y |  |
