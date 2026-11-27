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
