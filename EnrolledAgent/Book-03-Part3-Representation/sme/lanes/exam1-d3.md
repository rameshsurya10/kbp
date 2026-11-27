# SME ledger: Practice Exam 1, lane d3, writer G5 (drafts/parts/exam1-d3-G5.md, Q61-Q71)

Rows follow sme/_TEMPLATE.md. EA3-2026 has no SME: every row is closed from a cached primary source. `file:line` uses the lane form examN-dK:Qn (the controller rewrites it after the merge). No key letters.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | exam1-d3:Q61 | key line cites [irs_payment_plans (Am I eligible to apply online for a payment plan?)] | irs_payment_plans.txt l.179 'Short-term payment plan: You owe less than $100,000 in combined tax, penalties and' | Y | python: 61,000 + 9,800 = 70,800; 70,800 + 6,400 = 77,200 ok (under 100,000) |
| 2 | exam1-d3:Q61 | key line cites [irs_payment_plans (What are payment plan costs and fees?)] | irs_payment_plans.txt l.76 'Apply online: $0 setup fee' | Y | python: 61,000 + 9,800 = 70,800; 70,800 + 6,400 = 77,200 ok (under 100,000) |
| 3 | exam1-d3:Q62 | key line cites [usc26_6159 ((d))] | usc26_6159.txt l.100 'the Secretary shall review the agreement at least once every 2 years.' | Y |  |
| 4 | exam1-d3:Q63 | key line cites [f656b (Form 433-A (OIC), Section 3)] | f656b.txt l.531 'Total value of vehicles listed from attachment [current market value X .8 minus' | Y | python: 0.8 x 22,000 = 17,600; 17,600 - 9,000 = 8,600; 380 x 24 = 9,120; 8,600 + 9,120 = 17,720 ok |
| 5 | exam1-d3:Q63 | key line cites [f656b (Form 433-A (OIC), minimum offer)] | f656b.txt l.742 'you will pay your offer in 6 to 24 months, multiply "Remaining Monthly' | Y | python: 0.8 x 22,000 = 17,600; 17,600 - 9,000 = 8,600; 380 x 24 = 9,120; 8,600 + 9,120 = 17,720 ok |
| 6 | exam1-d3:Q64 | key line cites [f656b (Other Important Facts)] | f656b.txt l.147 'and payment obligations through the fifth year after your offer is accepted. Failure' | Y |  |
| 7 | exam1-d3:Q64 | key line cites [irs_oic (If your application is accepted)] | irs_oic.txt l.33 'making payments until the offer amount is paid in full.' | Y |  |
| 8 | exam1-d3:Q64 | key line cites [f656b (Your Tax Refunds)] | f656b.txt l.93 'Your Tax Refunds The IRS may keep any tax refund, including interest, for' | Y |  |
| 9 | exam1-d3:Q65 | key line cites [usc26_6331 ((a))] | usc26_6331.txt l.7 'tax neglects or refuses to pay the same within 10 days after notice' | Y |  |
| 10 | exam1-d3:Q65 | key line cites [usc26_6331 ((d)(2))] | usc26_6331.txt l.82 'no less than 30 days before the day of the' | Y |  |
| 11 | exam1-d3:Q65 | key line cites [usc26_6330 ((a)(2))] | usc26_6330.txt l.26 'not less than 30 days before the day of the first levy with' | Y |  |
| 12 | exam1-d3:Q65 | dates: March 2, 2026 plus 10 days is March 12, 2026 (a Thursday); python datetime checked | usc26_6331 (a) | Y | dates re-computed with python datetime |
| 13 | exam1-d3:Q66 | key line cites [rp_2025_32 (section 4.48)] | rp_2025_32.txt l.1210 'contract price with the owner is not more than $10,010.' | Y |  |
| 14 | exam1-d3:Q66 | key line cites [usc26_6321 (text)] | usc26_6321.txt l.2 'lien in favor of the United States upon all property and rights to' | Y |  |
| 15 | exam1-d3:Q67 | key line cites [usc26_7605 ((a))] | usc26_7605.txt l.5 'for appearance before the Secretary shall not be less than 10 days from' | Y |  |
| 16 | exam1-d3:Q67 | dates: February 24, 2026 plus 10 days is March 6, 2026 (Friday); plus 21 days is March 17, plus 30 days is Mar | usc26_7605 (a) | Y | dates re-computed with python datetime |
| 17 | exam1-d3:Q68 | key line cites [usc26_6330 ((b)(2))] | usc26_6330.txt l.78 'A person shall be entitled to only one hearing under this section with' | Y |  |
| 18 | exam1-d3:Q69 | key line cites [usc26_6330 ((c)(3)(C))] | usc26_6330.txt l.134 'the person that any collection action be no more intrusive than necessary.' | Y |  |
| 19 | exam1-d3:Q70 | key line cites [irm_5_7_4 (5.7.4.3.1)] | irm_5_7_4.txt l.1024 'Non-trust fund portion of tax (employer's share of FICA, or the non-trust fund' | Y | python: 9,600 + 3,825 = 13,425; 3,825 - 3,000 = 825 ok |
| 20 | exam1-d3:Q70 | key line cites [irm_5_7_4 (5.7.4.3.1)] | irm_5_7_4.txt l.1024 'Non-trust fund portion of tax (employer's share of FICA, or the non-trust fund' | Y | python: 9,600 + 3,825 = 13,425; 3,825 - 3,000 = 825 ok |
| 21 | exam1-d3:Q70 | key line cites [usc26_6672 ((a))] | usc26_6672.txt l.15 'penalties provided by law, be liable to a penalty equal to the total' | Y | python: 9,600 + 3,825 = 13,425; 3,825 - 3,000 = 825 ok |
| 22 | exam1-d3:Q71 | key line cites [usc26_6672 ((e))] | usc26_6672.txt l.146 'is solely serving in an honorary capacity,' | Y |  |
| 23 | exam1-d3:Q71 | key line cites [irm_5_7_3 (5.7.3.4.1)] | irm_5_7_3.txt l.762 'Authority to determine which creditors will or will not be paid' | Y |  |
# SME ledger: Practice Exam 1, lane d3, writer G6 (drafts/parts/exam1-d3-G6.md, Q72-Q84)

Rows per sme/_TEMPLATE.md. Every row cleared from the cached tier-1 text in tools/refcache/ (no SME). Key letters are never printed here.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | exam1-d3:Q72 | VERIFY i843 (Do not use Form 843 when you must use a different tax form) | i843.txt l.13 'do not use Form 843 to amend a previously filed income ... return' | Y |  |
| 2 | exam1-d3:Q72 | VERIFY usc26_6402 ((d)) | usc26_6402.txt l.213 'past-due, legally enforceable debt' owed to a federal agency reduces the overpayment | Y |  |
| 3 | exam1-d3:Q73 | VERIFY irm_4_13_1 (4.13.1.2) | irm_4_13_1.txt l.704 'additional tax was assessed and remains unpaid'; 'contests a substitute for return ... original delinquent return' | Y |  |
| 4 | exam1-d3:Q73 | VERIFY irm_4_13_1 (4.13.1.2.1) | irm_4_13_1.txt l.735 'There was an IRS computational or processing error in assessing the tax' | Y |  |
| 5 | exam1-d3:Q74 | VERIFY usc26_6511 ((d)(1)) | usc26_6511.txt l.76 '7 years from the date prescribed by law for filing the return' | Y |  |
| 6 | exam1-d3:Q75 | VERIFY i843 (Do not use Form 843 when you must use a different tax form) | i843.txt l.13 'do not use Form 843 to amend a previously filed income ... return' | Y |  |
| 7 | exam1-d3:Q75 | VERIFY i843 (Purpose of Form) | i843.txt l.53-64 'abatement or refund ... Trust Fund Recovery Penalty'; 'interest due to IRS error or delay'; reasonable cause bullet | Y |  |
| 8 | exam1-d3:Q76 | VERIFY usc26_6651 ((a)(1)) | usc26_6651.txt l.8 '5 percent ... each additional month or fraction thereof ... not exceeding 25 percent' | Y | python: 5*0.05*10000=2500; 5*0.005*10000=250; 2500-250=2250; distractors 2100, 2500, 4000 ok |
| 9 | exam1-d3:Q76 | VERIFY usc26_6651 ((c)(1)) | usc26_6651.txt l.42 '(a)(1) ... reduced by the amount of the addition under paragraph (2)' | Y | python: 5*0.05*10000=2500; 5*0.005*10000=250; 2500-250=2250; distractors 2100, 2500, 4000 ok |
| 10 | exam1-d3:Q76 | VERIFY rp_2025_32 (section 4.52) | rp_2025_32.txt l.1244 'will not be less than the lesser of $535 or 100 percent' (returns required to be filed in 2027) | Y | python: 5*0.05*10000=2500; 5*0.005*10000=250; 2500-250=2250; distractors 2100, 2500, 4000 ok |
| 11 | exam1-d3:Q77 | VERIFY irs_fta (First Time Abate (FTA)) | irs_fta.txt l.29 'must contact the IRS ... don't need to specify FTA ... or provide supporting documents' | Y |  |
| 12 | exam1-d3:Q77 | VERIFY irs_fta (Comparing FTA and AEP) | irs_fta.txt l.101-107 'Taxpayers must contact the IRS to request relief' | Y |  |
| 13 | exam1-d3:Q78 | VERIFY usc26_7521 ((c)) | usc26_7521.txt l.63 'with the consent of the immediate supervisor ... may notify the taxpayer directly' | Y |  |
| 14 | exam1-d3:Q79 | VERIFY usc26_7605 ((a)) | usc26_7605.txt l.5 'time and place ... fixed by the Secretary and ... reasonable under the circumstances' | Y |  |
| 15 | exam1-d3:Q80 | VERIFY p3498 (How to Stop Interest from Accumulating) | p3498.txt l.153-155 'advanced payment ... or an IRC 6603 deposit ... Interest will stop accumulating' | Y |  |
| 16 | exam1-d3:Q81 | VERIFY p3498 (Unagreed) | p3498.txt l.204-223 30-day letter explains appeal rights; 'If you don't respond to the 30-day letter' | Y |  |
| 17 | exam1-d3:Q81 | VERIFY usc26_6213 ((a)) | usc26_6213.txt l.5-7 'within 90 days ... (not counting Saturday, Sunday, or a legal holiday ...)' | Y |  |
| 18 | exam1-d3:Q82 | VERIFY p3498 (Formal Written Protest) | p3498.txt l.325-327, l.367 'generally 30 days from the date of the letter'; 'We will send your protest and case to Appeals'; representative personal knowledge statements | Y |  |
| 19 | exam1-d3:Q83 | VERIFY usc26_7430 ((b)(1)) | usc26_7430.txt l.37 'has exhausted the administrative remedies available ... within the Internal Revenue Service' | Y |  |
| 20 | exam1-d3:Q84 | VERIFY p3498 (How To Appeal a Decision) | p3498.txt l.304, l.333 'conferences by telephone, video, or in-person'; 'only on moral, religious, political' | Y |  |
| 21 | exam1-d3:Q84 | VERIFY p5 (The Appeals Conference) | p5.txt l.246 'Appeals conferences are held in an informal manner' | Y |  |
| 22 | exam1-d3:Q74 | FACT-CHECK (date): 2023 return due April 15, 2024; 7 years later = April 15, 2031, a Tuesday; distractors: 2 years = April 15, 2026, 3 years = April 15, 2027, 10 years = April 15, 2034 | usc26_6511 (d)(1) | Y | re-computed: python3 -c "import datetime as d; x=d.date(2024,4,15).replace(year=2031); print(x, x.strftime('%A'))" gives 2031-04-15 Tuesday |
| 23 | exam1-d3:Q76 | FACT-CHECK (date): Due April 15, 2027; filed November 20, 2027 = 219 days late, 7 full months plus a fraction = 8 months for section 6651; the 25 percent failure-to-file cap is reached in month 5 | usc26_6651 (a)(1), (a)(2), (c)(1); rp_2025_32 section 4.52 | Y | re-computed: python3 -c "import datetime as d; print((d.date(2027,11,20)-d.date(2027,4,15)).days, d.date(2027,11,15) < d.date(2027,11,20))" gives 219 True |
