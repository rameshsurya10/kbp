# SME ledger: Exam 2, d2 lane part G4 (drafts/parts/exam2-d2-G4.md, Q45-Q60)

Rows: one per VERIFY tag and per FACT-CHECK comment, in item order. Result codes per sme/_TEMPLATE.md; no key letters printed. Every quote re-read in the cached refcache file on 2026-11-25; computations re-run in python (note column).

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | exam2-d2:Q45 | household with no vehicle: full public transportation standard regardless of actual fares; full national stand | irs_cfs.txt l.53 'taxpayer has a car, but no car payment, only the operating costs portion of' | Y | python: 2 x 90 = 180 ok; 1,558 + 180 = 1,738, ok; 1,738 + 244 = 1,982, ok; 1,982 + 1,500 = 3,482, ok; 3,482 + 640 = 4,122, ok; 4,800 - 4,122 = 678 ok; 1,760 - 1,500 = 260 ok; 678 - 120 = 558 ok; 244 - 120 = 124 ok; 678 + 124 = 802. ok |
| 2 | exam2-d2:Q45 | household with no vehicle: full public transportation standard regardless of actual fares; full national stand | irs_cfs_national.txt l.17 'monthly for their family size, without questioning the amounts they actually spend. If the' | Y |  |
| 3 | exam2-d2:Q46 | a submitted collection information statement should not hold information more than 6 months old | irm_5_15_1.txt l.763 'a taxpayer should reflect information no older than the prior six months. If during' | Y |  |
| 4 | exam2-d2:Q47 | taxes the debtor was required to collect or withhold are priority claims | usc11_507.txt l.133 'a tax required to be collected or withheld and for which the debtor is' | Y |  |
| 5 | exam2-d2:Q47 | taxes the debtor was required to collect or withhold are priority claims | usc11_523.txt l.21 '507(a)(8)' | Y |  |
| 6 | exam2-d2:Q47 | taxes the debtor was required to collect or withhold are priority claims | p908.txt l.1075 'The automatic stay. When the debtor files a petition with freeze the refund until' | Y |  |
| 7 | exam2-d2:Q48 | announcements published in the IRB may be relied on like revenue rulings and procedures | irm_4_10_7.txt l.1026 'procedural nature is needed quickly. Announcements can be relied on to the same extent' | Y |  |
| 8 | exam2-d2:Q49 | the Joint Committee's General Explanation (Blue Book) counts as authority for substantial authority | cfr26_1_6662_4.txt l.1532 'one of a bill's managers; General Explanations of' | Y |  |
| 9 | exam2-d2:Q50 | 26 CFR 601.507: representative's declaration under penalty of perjury; taxpayer's if the representative cannot | cfr26_601_507.txt l.8 'or incidental character, over a declaration (signed under penalty of perjury) that the' | Y |  |
| 10 | exam2-d2:Q51 | a quarterly employment tax return filed before April 15 of the next year is treated as filed on April 15 (date | usc26_6501.txt l.32 'calendar year is filed before April 15 of the succeeding calendar year, such' | Y |  |
| 11 | exam2-d2:Q51 | a quarterly employment tax return filed before April 15 of the next year is treated as filed on April 15 (date | usc26_6501.txt l.5 'tax imposed by this title shall be assessed within 3 years after the' | Y |  |
| 12 | exam2-d2:Q51 | Q2 2026 Form 941 filed July 31, 2026 is before April 15, 2027, so deemed filed April 15, 2027; +3 years = April 15, 2030 (a Monday) | usc26_6501 (b)(2), (a) (date rule; re-computed) | Y | python: True Monday |
| 13 | exam2-d2:Q52 | estate tax cannot be extended by consent under 6501(c)(4) (EXCEPT) | usc26_6501.txt l.84 'tax imposed by this title, except the estate tax provided in chapter 11, both' | Y |  |
| 14 | exam2-d2:Q53 | claim deadline when a payment comes well after filing: the payment-based date wins (date) | usc26_6511.txt l.5 'be filed by the taxpayer within 3 years from the time the return was' | Y |  |
| 15 | exam2-d2:Q53 | filed April 15, 2024 + 3 years = April 15, 2027; paid March 3, 2026 + 2 years = March 3, 2028 (a Friday); later = March 3, 2028 | usc26_6511 (a) (date rule; re-computed) | Y | python: 2028-03-03 Friday |
| 16 | exam2-d2:Q54 | disaster relief: the IRS may disregard a period of up to 1 year | usc26_7508a.txt l.8 'the Secretary may specify a period of up to 1 year that may be' | Y |  |
| 17 | exam2-d2:Q55 | Form 8275 disclosure does not avoid the substantial valuation misstatement penalty | i8275.txt l.49 '• Negligence. an amended return. See Regulations sections 1.6662-4(f)' | Y |  |
| 18 | exam2-d2:Q55 | Form 8275 disclosure does not avoid the substantial valuation misstatement penalty | i8275.txt l.38 'the return position has a reasonable basis. It can also be Example. Generally, you' | Y |  |
| 19 | exam2-d2:Q56 | no advance notice is needed for a contact the taxpayer agreed to | usc26_7602.txt l.57 'or such notice may involve reprisal against any person; or' | Y |  |
| 20 | exam2-d2:Q56 | no advance notice is needed for a contact the taxpayer agreed to | usc26_7602.txt l.38 'the taxpayer not later than 45 days before the beginning of such period.' | Y |  |
| 21 | exam2-d2:Q57 | a power of attorney for a FOIA request is a specific-use authorization not recorded on the CAF | i2848.txt l.416 '• Freedom of Information Act (FOIA) requests. your representative, or (2) an agent (a' | Y |  |
| 22 | exam2-d2:Q57 | a power of attorney for a FOIA request is a specific-use authorization not recorded on the CAF | irs_foia.txt l.2 'Information Act, or FOIA, gives any person the right to access federal agency records' | Y |  |
| 23 | exam2-d2:Q58 | a promised reply that never came is a systemic burden case (criteria 5-7) | irm_13_1_7.txt l.290 'The taxpayer has not received a response or resolution to the problem or inquiry' | Y |  |
| 24 | exam2-d2:Q58 | a promised reply that never came is a systemic burden case (criteria 5-7) | irm_13_1_7.txt l.275 'The taxpayer is facing an immediate threat of adverse action.' | Y |  |
| 25 | exam2-d2:Q59 | Form 14039 is not used when a parent or guardian misused a dependent's identity (EXCEPT) | f14039.txt l.20 'form if dependent’s identity was misused by a parent or guardian in filing taxes,' | Y |  |
| 26 | exam2-d2:Q59 | Form 14039 is not used when a parent or guardian misused a dependent's identity (EXCEPT) | irm_25_23_1.txt l.579 'thief uses the victim’s SSN to file a false federal income tax return to' | Y |  |
| 27 | exam2-d2:Q59 | Form 14039 is not used when a parent or guardian misused a dependent's identity (EXCEPT) | f14039.txt l.5 'for victims of identity theft. To avoid delays do not use this form if' | Y |  |
| 28 | exam2-d2:Q60 | small tax case eligibility is tested per year ($50,000 for any one year) | usc26_7463.txt l.8 '$50,000 for any one taxable year, in the case of the taxes imposed by' | Y | python: 38,000 + 47,500 = 85,500, ok |
| 29 | exam2-d2:Q60 | small tax case eligibility is tested per year ($50,000 for any one year) | usc26_7463.txt l.27 'are conducted under this section shall not be reviewed in any other court and' | Y |  |
