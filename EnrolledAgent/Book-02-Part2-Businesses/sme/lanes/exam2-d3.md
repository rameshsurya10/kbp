# SME ledger: Practice Exam 2, lane E2-d3 (drafts/exam2-d3.md, Q80-Q100)

One row per VERIFY tag in the lane, in file order. `file:line` = `exam2-d3:Qn` (the controller rewrites it to the merged file's line). No key letters. EA2-2026 has no SME: every row closes from a cached primary source.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | exam2-d3:Q80 | a charitable payment makes the trust complex | usc26_651.txt l.12 'do not provide that any amounts are to be paid ... for the purposes specified in section 642(c)' | Y |  |
| 2 | exam2-d3:Q80 | complex trust deducts $100 | usc26_642.txt l.21 'a trust shall be allowed a deduction of $100.' | Y |  |
| 3 | exam2-d3:Q81 | distribution deduction capped at DNI | usc26_661.txt (a) 'shall not exceed the distributable net income' | Y | python: 9,000/45,000 = 0.2; 0.2 x 45,000 = 9,000; 45,000 - 9,000 = 36,000 ok |
| 4 | exam2-d3:Q81 | tax-exempt share not deductible | usc26_661.txt l.38 'which is not included in the gross income of the estate or trust.' | Y | distractors 48,000 and 51,000 rechecked |
| 5 | exam2-d3:Q82 | charitable deduction only from gross income under the instrument | usc26_642.txt l.116 'any amount of the gross income ... pursuant to the terms of the governing instrument' | Y | python: 6,000 + 0 = 6,000 ok |
| 6 | exam2-d3:Q83 | gains allocated to corpus stay out of DNI; liquidating distributions to principal | usc26_643.txt l.26 'gains ... shall be excluded to the extent that such gains are allocated to corpus' | Y | income/principal split per instrument and state law, taught ch12-corpus-vs-income; python: 18,000 + 7,000 = 25,000 ok |
| 7 | exam2-d3:Q84 | first-tier required income takes DNI first, pro rata | usc26_662.txt (a)(1) 'amount of income for the taxable year required to be distributed currently' | Y | python: 15,000 + 10,000 = 25,000; 0.6 x 20,000 = 12,000 ok |
| 8 | exam2-d3:Q85 | fiscal-year 1041 due 15th day of 4th month | usc26_6072.txt l.5 'on or before the 15th day of the fourth month following the close of the fiscal year' | Y | April 30 year-end -> August 15, 2026 |
| 9 | exam2-d3:Q85 | estates may use a fiscal year; trusts calendar | usc26_644.txt l.7 'year of any trust shall be the calendar year.' | Y |  |
| 10 | exam2-d3:Q86 | no substantial part lobbying | usc26_501.txt l.48 'no substantial part of the activities of which is ... attempting, to influence legislation' | Y |  |
| 11 | exam2-d3:Q87 | 501(c)(4) applies on Form 1024-A | p557.txt l.367-369 'File Form 1024-A if' | Y | Pub 557 Rev. Jan 2025 (rule only, no number) |
| 12 | exam2-d3:Q88 | $25/day, lesser of $13,000 or 5%; $130/$66,500 over $1,339,500 | rp_2025_32.txt l.1258-1264 '$25 Lesser of $13,000 or' / 'exceeding $1,339,500' | Y | python: 560 x 25 = 14,000; 0.05 x 900,000 = 45,000; 560 x 130 = 72,800 ok |
| 13 | exam2-d3:Q89 | personal-property rent excluded only with real property, incidental | usc26_512.txt l.230 'leased with such real property, if the rents attributable to such personal property are an incidental amount' | Y |  |
| 14 | exam2-d3:Q89 | dividends excluded from UBTI | usc26_512.txt (b)(1) 'all dividends, interest, payments with respect to securities loans' | Y |  |
| 15 | exam2-d3:Q89 | volunteer and donated-goods exceptions | usc26_513.txt (a)(1)-(3) 'performed for the organization without compensation' | Y |  |
| 16 | exam2-d3:Q90 | self-employed rate = plan rate / (1 + plan rate) | p560.txt l.1908 'use either the Rate Table for Self-Employed' | Y | Pub 560 (2025) rule only; python: 110,000 - 7,771 = 102,229; 0.25/1.25 = 0.2; 0.2 x 102,229 = 20,445.8 ok; stem's $7,771 = 110,000 x 0.9235 x 0.153 / 2 = 7,771.25 rounded |
| 17 | exam2-d3:Q90 | annual additions limit $72,000 | notice_2025_67.txt l.30 'increased in 2026 ... to $72,000.' | Y |  |
| 18 | exam2-d3:Q91 | HCE: 5-percent owner this or preceding year, or pay over threshold in preceding year | usc26_414.txt l.1584-1587 'was a 5-percent owner at any time during the year or the preceding year' | Y |  |
| 19 | exam2-d3:Q91 | 2026 HCE threshold $160,000 | notice_2025_67.txt l.82 'section 414(q)(1)(B) remains $160,000.' | Y | options kept far from the threshold |
| 20 | exam2-d3:Q92 | NQDC deducted when includible by employee | usc26_404.txt l.161 'in the taxable year in which an amount attributable to the contribution is includible' | Y |  |
| 21 | exam2-d3:Q93 | profit-sharing deduction 25% of covered pay | usc26_404.txt l.112 '25 percent of the compensation otherwise paid or accrued' | Y | python: 360,000 + 80,000 = 440,000; 0.25 x 440,000 = 110,000 ok |
| 22 | exam2-d3:Q93 | compensation limit $360,000 | notice_2025_67.txt l.89 'from $350,000 to $360,000' | Y | prior-year figure not printed |
| 23 | exam2-d3:Q94 | weather-forced excess livestock sales are involuntary conversions | usc26_1033.txt (e)(1) 'drought, flood, or other weather-related conditions' | Y |  |
| 24 | exam2-d3:Q94 | ordinary replacement period 2 years | usc26_1033.txt l.41 '2 years after the close of the first taxable year' | Y |  |
| 25 | exam2-d3:Q94 | 4 years only with federal designation | usc26_1033.txt l.176 'designated as eligible for assistance by the Federal Government' | Y |  |
| 26 | exam2-d3:Q95 | materially participating crop-share landlord: SE income | usc26_1402.txt (a)(1) 'material participation by the owner or tenant' | Y | Schedule F placement taught ch13-farm-rental |
| 27 | exam2-d3:Q96 | crop insurance deferral conditions, no designation | usc26_451.txt l.249 'a taxpayer reporting on the cash receipts and disbursements method' | Y |  |
| 28 | exam2-d3:Q96 | designation is a condition of the livestock rule | usc26_451.txt (g) 'designated as eligible for assistance by the Federal Government' | Y |  |
| 29 | exam2-d3:Q97 | tenant-paid expenses are rent and deductible; repairs vs improvements | p527.txt l.266 'Expenses paid by tenant. If your tenant pays any of' | Y | Pub 527 (2025) rule only; python: 2,600 + 900 = 3,500; 900 + 11,000 = 11,900 ok |
| 30 | exam2-d3:Q98 | less than 10 percent: no active participation | usc26_469.txt l.660 'is less than 10 percent (by value) of all interests' | Y |  |
| 31 | exam2-d3:Q99 | employee hours count only for a 5-percent owner | usc26_469.txt l.181 'shall not be treated as performed in real property trades' | Y |  |
| 32 | exam2-d3:Q99 | more than half and more than 750 hours | usc26_469.txt l.156 'more than 750 hours of services' | Y | python: 1,600 + 700 = 2,300; 700 / 2,300 = 0.3043 ok |
| 33 | exam2-d3:Q100 | residence rented fewer than 15 days: exclude rent, no deductions | usc26_280a.txt l.362 'is actually rented for less than 15 days' | Y |  |
| 34 | exam2-d3:Q100 | residence test: greater of 14 days or 10 percent | usc26_280a.txt l.141-145 '14 days, or 10 percent of the number of days' | Y |  |
