# SME ledger: Practice Exam 3, lane E3-d3 (drafts/exam3-d3.md, Q80-Q100)

One row per VERIFY tag and FACT-CHECK comment (FACT-CHECK rows last). `file:line` is `exam3-d3:Qn`; the controller rewrites it to the merged file's line. Format per `sme/_TEMPLATE.md`. No SME: every row cleared from a cached source. No key letters.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | exam3-d3:Q80 | owner who keeps control: abusive trust disregarded | i1041.txt l.188 'no meaningful change in the taxpayer's control over or benefit' (https://www.irs.gov/pub/irs-pdf/i1041.pdf) | Y | 2025 instructions, rule only, no number |
| 2 | exam3-d3:Q81 | payment within first 65 days may count as prior-year | usc26_663.txt l.33 'within the first 65 days of any taxable year' (https://www.law.cornell.edu/uscode/text/26/663) | Y | python: 31 + 28 = 59; 65 - 59 = 6 -> March 6, 2027 ok |
| 3 | exam3-d3:Q82 | fee share allocable to tax-exempt interest not deductible | usc26_643.txt l.55 'reduced by any amounts which would be deductible ... but for ... section 265' (https://www.law.cornell.edu/uscode/text/26/643) | Y | python: 9,000/36,000 = 0.25; 0.25 x 4,000 = 1,000; 4,000 - 1,000 = 3,000 ok |
| 4 | exam3-d3:Q83 | instrument's allocation fixes fiduciary accounting income | usc26_643.txt (b) 'income ... determined under the terms of the governing instrument' (https://www.law.cornell.edu/uscode/text/26/643) | Y |  |
| 5 | exam3-d3:Q84 | gain allocated to principal, not distributed, stays out of DNI | usc26_643.txt l.26 'Gains ... shall be excluded to the extent ... allocated to corpus' | Y |  |
| 6 | exam3-d3:Q85 | estate and residuary revocable trust excused for years ending < 2 years after death | usc26_6654.txt l.552 'ending before the date 2 years after the date of the decedent's death' | Y | death 2025-09-20; 2-year mark 2027-09-20 |
| 7 | exam3-d3:Q86 | labor organizations are 501(c)(5) | usc26_501.txt l.62 'Labor, agricultural, or horticultural organizations' | Y |  |
| 8 | exam3-d3:Q87 | 501(c)(3) status requires notice that it is applying | usc26_508.txt l.14 'unless it has given notice ... that it is applying for recognition' | Y |  |
| 9 | exam3-d3:Q88 | exempt org return due 15th day of 5th month | usc26_6072.txt l.36 '15th day of the 5th month following the close of the taxable year' | Y | 2028 return due May 15, 2029 |
| 10 | exam3-d3:Q88 | 3 consecutive years of non-filing revokes exemption at third due date | usc26_6033.txt l.514 'fails to file ... for 3 consecutive years' | Y |  |
| 11 | exam3-d3:Q89 | each unrelated business's UBTI not less than zero | usc26_512.txt l.200 'shall not be less than zero' | Y |  |
| 12 | exam3-d3:Q89 | dividends excluded from UBTI | usc26_512.txt l.148 'amounts in respect of dividends, interest' | Y |  |
| 13 | exam3-d3:Q89 | $1,000 specific deduction | usc26_512.txt l.316 'there shall be allowed a specific deduction of $1,000' | Y | python: 26,000 + 18,000 = 44,000; 44,000 - 1,000 = 43,000; 0.21 x 43,000 = 9,030 ok |
| 14 | exam3-d3:Q89 | exempt corporation taxed under section 11 | usc26_511.txt l.10 'a tax computed as provided in section 11' | Y |  |
| 15 | exam3-d3:Q89 | corporate rate 21 percent | usc26_11.txt l.10 'shall be 21 percent of taxable income' | Y | STATUTORY |
| 16 | exam3-d3:Q90 | SIMPLE match dollar for dollar up to 3 percent of pay | usc26_408.txt l.1821 (p)(2)(C)(ii) 'applicable percentage' means 3 percent | Y | python: 0.03 x 120,000 = 3,600 > 2,000 deferral -> match 2,000 ok |
| 17 | exam3-d3:Q91 | Roth catch-up wage threshold $150,000 | notice_2025_67.txt l.52-56 'Roth catch-up wage threshold ... increased ... to $150,000' (https://www.irs.gov/pub/irs-drop/n-25-67.pdf) | Y | FINAL; python: 168,000 - 150,000 = 18,000 ok |
| 18 | exam3-d3:Q92 | key employee officer threshold $235,000 | notice_2025_67.txt l.85 'key employee ... increased from $230,000 to $235,000' | Y | prior-year figure not printed |
| 19 | exam3-d3:Q92 | top-heavy when key employees hold more than 60 percent | usc26_416.txt l.273 'exceeds 60 percent of the present value' | Y | python: 1,200,000/2,000,000 = 0.6, not > 0.6 ok |
| 20 | exam3-d3:Q93 | family includes lineal descendants (disqualified person) | usc26_4975.txt l.935 'spouse, ancestor, lineal descendant' | Y | 80 percent owner >= 50 percent |
| 21 | exam3-d3:Q93 | second-tier tax 100 percent of amount involved | usc26_4975.txt l.28 'a tax equal to 100 percent of the amount involved' | Y | python: 1 x 60,000 = 60,000 ok |
| 22 | exam3-d3:Q94 | estates and trusts cannot elect income averaging | usc26_1301.txt l.66 'The term "individual" shall not include any estate or trust.' | Y |  |
| 23 | exam3-d3:Q95 | pledged-crop loan may be reported as income when received | p225.txt l.1224 'you can treat the loan as if it were a sale of the crop' (https://www.irs.gov/pub/irs-pdf/p225.pdf) | Y | 2025 pub, rule only, no number |
| 24 | exam3-d3:Q96 | farm buildings 20-year GDS | p225.txt l.4750 Table 7-1 'Farm buildings ... 20 ... 25' | Y | 2025 pub, class rule only; single-purpose structures 10 (l.4741) |
| 25 | exam3-d3:Q97 | rental expenses limited by rental days / days used | usc26_280a.txt l.300 'number of days ... rented at a fair rental bears to the total number of days' | Y | python: 60/75 = 0.8; 0.8 x 6,000 = 4,800 ok |
| 26 | exam3-d3:Q97 | full-time repair day is not personal use | p527.txt l.1900 'working substantially full time repairing ... isn't counted as a day of personal use' | Y | 2025 pub, rule only |
| 27 | exam3-d3:Q98 | entire interest, fully taxable, unrelated party frees losses | usc26_469.txt l.408 'Fully taxable transaction' (g)(1) | Y |  |
| 28 | exam3-d3:Q99 | REP must materially participate in each rental or elect to aggregate | usc26_469.txt l.144 'may elect to treat all interests in rental real estate as one activity' | Y |  |
| 29 | exam3-d3:Q100 | not-for-profit deductions limited to gross income | usc26_183.txt l.19 'only to the extent that the gross income derived from such activity ... exceeds' | Y | python: 9,500 - 3,500 = 6,000 ok |
| 30 | exam3-d3:Q83 | fee charged to principal still deductible in full by the trust (FACT-CHECK) | i1041.txt l.1889 'Line 12—Fiduciary Fees' (deductible fees of the trust) | Y | rule only; no tax-exempt income in the stem |
| 31 | exam3-d3:Q84 | distributed income keeps its character (FACT-CHECK) | usc26_662.txt l.55 'same proportion of each class of items' | Y |  |
