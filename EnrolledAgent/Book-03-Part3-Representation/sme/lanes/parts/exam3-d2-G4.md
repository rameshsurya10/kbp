# SME ledger: Exam 3, d2 lane part G4 (drafts/parts/exam3-d2-G4.md, Q45-Q60)

Rows: one per VERIFY tag and per FACT-CHECK comment, in item order. Result codes per sme/_TEMPLATE.md; no key letters printed. Every quote re-read in the cached refcache file on 2026-11-25; computations re-run in python (note column).

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | exam3-d2:Q45 | telephone, cell phone and internet are already inside the housing and utilities standard; car owned outright g | irm_5_15_1.txt l.1634 'collection, cable television, internet services, telephone and cell phone.' | Y | python: 867 + 90 = 957, ok; 957 + 310 = 1,267, ok; 1,267 + 1,650 = 2,917, ok; 2,917 + 260 = 3,177, ok; 3,177 + 980 = 4,157, ok; 5,400 - 4,157 = 1,243 ok; 1,820 - 1,650 = 170 ok; 1,243 - 170 = 1,073 ok; 1,243 - 160 = 1,083 ok; 867 - 700 = 167 ok; 1,243 + 167 = 1,410. ok |
| 2 | exam3-d2:Q45 | telephone, cell phone and internet are already inside the housing and utilities standard; car owned outright g | irs_cfs.txt l.53 'taxpayer has a car, but no car payment, only the operating costs portion of' | Y |  |
| 3 | exam3-d2:Q46 | the financial analysis points to full payment from available assets when equity covers the balance | irm_5_15_1.txt l.727 'If an asset is identified that can be used to full pay or make' | Y |  |
| 4 | exam3-d2:Q46 | the financial analysis points to full payment from available assets when equity covers the balance | irm_5_15_1.txt l.344 'expectation for a taxpayer to utilize equity in assets toward satisfying a liability prior' | Y |  |
| 5 | exam3-d2:Q47 | the collection period is suspended during the bankruptcy bar plus 6 months | usc26_6503.txt l.88 'for collection, 6 months thereafter.' | Y |  |
| 6 | exam3-d2:Q48 | a temporary regulation takes effect when published | irm_4_10_7.txt l.901 'final regulations. Temporary regulations are effective when published by the Office of the Federal' | Y |  |
| 7 | exam3-d2:Q49 | a technical advice memorandum binds the IRS for the taxpayer it concerns | irm_4_10_7.txt l.1627 'conjunction with an ongoing examination. TAMs are binding on the IRS in relation to' | Y |  |
| 8 | exam3-d2:Q50 | records must be kept available for IRS inspection (1.6001-1(e)) | cfr26_1_6001_1.txt l.194 'be kept at all times available for inspection by authorized internal revenue' | Y |  |
| 9 | exam3-d2:Q51 | omission over $5,000 tied to a specified foreign financial asset triggers 6 years even below the 25 percent te | usc26_6501.txt l.234 'is in excess of $5,000,' | Y | python: 0.25 x 150,000 = 37,500 ok |
| 10 | exam3-d2:Q51 | omission over $5,000 tied to a specified foreign financial asset triggers 6 years even below the 25 percent te | usc26_6501.txt l.62 'In the case of a false or fraudulent' | Y |  |
| 11 | exam3-d2:Q52 | an installment agreement extends collection only if a longer period was agreed in writing when it was made | usc26_6502.txt l.15 'there is an installment agreement between the taxpayer and the Secretary, prior to the' | Y |  |
| 12 | exam3-d2:Q53 | 3-year lookback from the claim date for a claim filed within 3 years of a late return (amount) | usc26_6511.txt l.21 'the tax paid within the period, immediately preceding the filing of the claim, equal' | Y | python: 4,900 - 4,000 = 900, ok; 2,500 - 900 = 1,600, ok |
| 13 | exam3-d2:Q53 | 3-year lookback from the claim date for a claim filed within 3 years of a late return (amount) | usc26_6513.txt l.17 'recipient of the income, be deemed to have been paid by him on the' | Y |  |
| 14 | exam3-d2:Q53 | return filed June 3, 2025 + 3 years = June 3, 2028, claim May 26, 2028 is earlier; lookback = May 26, 2025; withholding deemed paid April 15, 2024 (be | usc26_6511 (a), (b)(2)(A); usc26_6513 (b)(1) (date rule; re-computed) | Y | python: True True |
| 15 | exam3-d2:Q54 | no levy while the 60-day math error abatement period is open | usc26_6213.txt l.56 'period in which such assessment may be abated under this paragraph.' | Y |  |
| 16 | exam3-d2:Q54 | no levy while the 60-day math error abatement period is open | usc26_6213.txt l.23 'Assessments arising out of mathematical or clerical errors' | Y |  |
| 17 | exam3-d2:Q55 | disclosure does not rescue a frivolous position (EXCEPT) | i8275.txt l.38 'the return position has a reasonable basis. It can also be Example. Generally, you' | Y |  |
| 18 | exam3-d2:Q55 | disclosure does not rescue a frivolous position (EXCEPT) | i8275.txt l.49 '• Negligence. an amended return. See Regulations sections 1.6662-4(f)' | Y |  |
| 19 | exam3-d2:Q56 | no advance notice where notice may involve reprisal against any person | usc26_7602.txt l.57 'or such notice may involve reprisal against any person; or' | Y |  |
| 20 | exam3-d2:Q56 | no advance notice where notice may involve reprisal against any person | usc26_7602.txt l.38 'the taxpayer not later than 45 days before the beginning of such period.' | Y |  |
| 21 | exam3-d2:Q57 | a FOIA request must reasonably describe the records and follow the agency's rules; no stated reason required ( | usc5_552.txt l.143 'request for records which (i) reasonably describes such records and (ii) is made in' | Y |  |
| 22 | exam3-d2:Q57 | a FOIA request must reasonably describe the records and follow the agency's rules; no stated reason required ( | irs_foia.txt l.2 'Information Act, or FOIA, gives any person the right to access federal agency records' | Y |  |
| 23 | exam3-d2:Q58 | an immediate threat of adverse action is an economic burden case (criteria 1-4) | irm_13_1_7.txt l.275 'The taxpayer is facing an immediate threat of adverse action.' | Y |  |
| 24 | exam3-d2:Q58 | an immediate threat of adverse action is an economic burden case (criteria 1-4) | irm_13_1_7.txt l.290 'The taxpayer has not received a response or resolution to the problem or inquiry' | Y |  |
| 25 | exam3-d2:Q58 | an immediate threat of adverse action is an economic burden case (criteria 1-4) | usc26_7811.txt l.56 'to release property of the taxpayer levied upon, or' | Y |  |
| 26 | exam3-d2:Q59 | the current year's IP PIN is used on every return filed during the year, including prior-year returns | irs_ip_pin.txt l.56 'tax returns during the year including prior year returns.' | Y |  |
| 27 | exam3-d2:Q60 | a regular Tax Court decision may be appealed by either side to a court of appeals | irm_4_10_7.txt l.1392 'Either the taxpayer or the government may appeal decisions of the Tax Court (except' | Y |  |
| 28 | exam3-d2:Q60 | a regular Tax Court decision may be appealed by either side to a court of appeals | irm_4_10_7.txt l.1429 'a petition for a "writ of certiorari." If the Supreme Court accepts the petition,' | Y |  |
| 29 | exam3-d2:Q60 | a regular Tax Court decision may be appealed by either side to a court of appeals | usc26_7463.txt l.27 'are conducted under this section shall not be reviewed in any other court and' | Y |  |
