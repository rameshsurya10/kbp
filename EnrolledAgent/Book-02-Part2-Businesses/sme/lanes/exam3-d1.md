# SME ledger: Practice Exam 3, lane d1 (drafts/exam3-d1.md, Q1-35)

Rows in file order, one per VERIFY tag. `file:line` = `exam3-d1:Qn` (controller rewrites to the merged line). EA2-2026 has no SME: every row closes from a cached primary source. No key letters printed. Python checks: every stated computation re-run (answer_check / calc_check PASS).

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | exam3-d1:Q1 | community-property spouses may treat business as sole proprietorship or partnership | p583.txt l.172 'community property laws ... either a partner-' | Y | QJV tests not required |
| 2 | exam3-d1:Q2 | partnership includes syndicate, group, pool, joint venture carrying on business | usc26_7701.txt l.21 'includes a syndicate, group, pool, joint venture' | Y | |
| 3 | exam3-d1:Q2 | mere expense sharing is not a partnership | i1065.txt l.150 'A joint undertaking merely to share expenses isn't a' | Y | 2025 instr., rule only |
| 4 | exam3-d1:Q3 | 501(c) organization exempt from income tax | usc26_501.txt l.7 'shall be exempt from taxation under this subtitle' | Y | |
| 5 | exam3-d1:Q3 | exemption subject to unrelated business income tax | usc26_501.txt l.12 'shall be subject to tax to the extent provided in parts II, III' | Y | |
| 6 | exam3-d1:Q4 | Form 8832 signed by each member or an officer/manager/member with authority | cfr26_301_7701_3.txt l.543 'must be signed by—' (c)(2)(i) | Y | |
| 7 | exam3-d1:Q5 | online application issues EIN immediately; SS-4 by mail or fax | p583.txt l.253 'you can get an EIN immediately. If you apply by fax' | Y | |
| 8 | exam3-d1:Q6 | taxpayer with no books uses calendar year | usc26_441.txt l.149 'the taxpayer keeps no books;' ((g)) | Y | |
| 9 | exam3-d1:Q7 | 2026 backup withholding rate 24 percent | p15.txt l.571 'Backup withholding. You must generally withhold 24%' | Y | Pub 15 (2026) FINAL; python: 0.24 x 3,500 = 840 ok |
| 10 | exam3-d1:Q8 | horse activity: postponed to close of 6th year after start | usc26_183.txt l.41 (e)(1) 'if the taxpayer so elects, not be made before the close' | Y | python: 2024 + 6 = 2030 ok |
| 11 | exam3-d1:Q9 | liquidating distribution: outside basis less money to property | usc26_732.txt (b) 'basis ... reduced by any money distributed' | Y | python: 50,000 - 12,000 = 38,000; 38,000 - 9,000 = 29,000 ok |
| 12 | exam3-d1:Q9 | basis allocated first to receivables and inventory | usc26_732.txt (c) 'unrealized receivables and inventory items' | Y | |
| 13 | exam3-d1:Q9 | loss only when only money, receivables, inventory received | usc26_731.txt l.15 'no property other than that described in subparagraph (A) or (B)' | Y | |
| 14 | exam3-d1:Q10 | rentals from real estate excluded from partner SE | i1065.txt l.3365 'Rentals from real estate, except rentals of real estate held' | Y | 2025 instr., rule only |
| 15 | exam3-d1:Q10 | distributive share counts whether or not distributed | usc26_1402.txt l.10 'his distributive share (whether or not distributed)' | Y | |
| 16 | exam3-d1:Q11 | built-in loss taken into account only for contributing partner | usc26_704.txt l.47 (c)(1)(C) 'built-in loss' | Y | python: 70,000 - 44,000 = 26,000; 26,000 - 20,000 = 6,000; 6,000 / 2 = 3,000; 20,000 + 3,000 = 23,000 ok |
| 17 | exam3-d1:Q12 | capital interest for services taxed when transferable or no SRF; guaranteed payment | p541.txt l.852 'The capital interest transferred as compensation for' | Y | |
| 18 | exam3-d1:Q13 | contributor's basis = money plus property basis | usc26_722.txt l.2 'shall be the amount of such money' | Y | |
| 19 | exam3-d1:Q13 | increase in liability share = contribution of money | usc26_752.txt l.5 'Any increase in a partner's share of the liabilities' | Y | |
| 20 | exam3-d1:Q13 | nonrecourse liabilities shared by profit shares; LP no recourse share | p541.txt l.1021/1052 'bear the economic risk of loss ... nonrecourse liability' | Y | python: 0.25 x 40,000 = 10,000; 30,000 + 10,000 = 40,000 ok |
| 21 | exam3-d1:Q14 | >50% partner sale of non-capital asset = ordinary gain | usc26_707.txt l.71 'property other than a capital asset' | Y | |
| 22 | exam3-d1:Q14 | family attribution includes brothers and sisters | p541.txt l.722 '"family" includes only brothers, sisters,' | Y | |
| 23 | exam3-d1:Q15 | partnership: persons join to carry on business, share profits | i1065.txt l.135 'who join to carry on a trade or business' | Y | |
| 24 | exam3-d1:Q15 | agreement may be oral or written | p541.txt l.304 'modifications can be oral or written.' | Y | |
| 25 | exam3-d1:Q16 | retiring partner remains partner until interest fully paid | p541.txt l.486 'Retirement or Death' section | Y | |
| 26 | exam3-d1:Q17 | partnership COD exclusions applied at partner level | usc26_108.txt l.315 'Certain provisions to be applied at partner level' | Y | python: 90,000 / 3 = 30,000 ok |
| 27 | exam3-d1:Q18 | basis-reduction election under §108(b)(5) made by each partner | usc26_703.txt l.47 'subsection (b)(5) or (c)(3) of section 108' | Y | |
| 28 | exam3-d1:Q18 | exclusions applied at partner level | usc26_108.txt l.315 (d)(6) | Y | |
| 29 | exam3-d1:Q19 | every domestic corporation files unless exempt | p542.txt l.317 'Who must file. Unless exempt under section 501' | Y | Pub 542 Rev. Jan 2024, rule only |
| 30 | exam3-d1:Q19 | Form 1120 due 15th day of 4th month | i1120.txt l.269 '15th day of the 4th month after the end of its tax year' | Y | FY 11/30/2026 → 3/15/2027 (Monday, not a holiday) |
| 31 | exam3-d1:Q20 | underpayment penalty figured per installment | p542.txt l.420 'to see if an underpayment penalty may apply' | Y | |
| 32 | exam3-d1:Q20 | Form 2220 figures the penalty | p542.txt l.436 'Form 2220. Use Form 2220, Underpayment of Esti-' | Y | |
| 33 | exam3-d1:Q21 | specific, definite, feasible plans = reasonable need | p542.txt l.1076 'Specific, definite, and feasible plans for use of the' | Y | |
| 34 | exam3-d1:Q22 | current deficit prorated to distribution date | p542.txt l.1252-1257 'prorate the negative balance to the date of each' | Y | python: 30,000 - 9,000 = 21,000 ok |
| 35 | exam3-d1:Q22 | distributions out of E&P to the extent thereof | usc26_316.txt l.20 'every distribution is made out of earnings and profits' | Y | |
| 36 | exam3-d1:Q22 | excess over E&P reduces basis, then gain | usc26_301.txt (c)(2)-(3) | Y | python: 40,000 - 21,000 = 19,000; 19,000 - 12,000 = 7,000 ok |
| 37 | exam3-d1:Q23 | no loss on non-liquidating distribution | p542.txt l.1069-1070 'generally does not recognize a gain or loss on the distributions' | Y | |
| 38 | exam3-d1:Q23 | shareholder basis = FMV | usc26_301.txt l.85 'shall be the fair market value of such' | Y | |
| 39 | exam3-d1:Q24 | 65 percent DRD for 20-percent owner | usc26_243.txt l.120 'substituting "65 percent" for "50 percent"' | Y | |
| 40 | exam3-d1:Q24 | taxable-income limit and NOL exception | p542.txt l.691 'Limit on deduction for dividends. The total deduction' | Y | python: 0.65 x 120,000 = 78,000; 0.65 x 90,000 = 58,500 ok |
| 41 | exam3-d1:Q25 | liquidating corporation recognizes gain or loss | usc26_336.txt l.5 'gain or loss shall be recognized to a liquidating corporation' | Y | python: 50,000 - 15,000 = 35,000 ok |
| 42 | exam3-d1:Q26 | assumed liability not money | usc26_357.txt l.18 'shall not be treated as money or other property' | Y | |
| 43 | exam3-d1:Q26 | corporation's basis = transferor's + gain | usc26_362.txt l.14 'increased in the amount of gain recognized to the transferor' | Y | |
| 44 | exam3-d1:Q27 | gain limited to cash + FMV of other property | usc26_351.txt l.22 'the fair market value of such other property received' | Y | |
| 45 | exam3-d1:Q27 | liability not boot for gain | usc26_357.txt l.18 | Y | |
| 46 | exam3-d1:Q27 | stock basis decreased by boot, increased by gain | usc26_358.txt l.21 'decreased by—' | Y | python: 200,000 - 120,000 = 80,000; 120,000 - 10,000 = 110,000; 110,000 - 30,000 = 80,000; 80,000 + 10,000 = 90,000 ok |
| 47 | exam3-d1:Q27 | assumed liability treated as money for stock basis | usc26_358.txt l.83 'be treated as money received by the taxpayer' | Y | |
| 48 | exam3-d1:Q28 | closely held C corp and PSC subject to §469 | usc26_469.txt l.34-40 'closely held C corporation ... personal service corporation' | Y | |
| 49 | exam3-d1:Q28 | net-active-income offset only for non-PSC closely held | usc26_469.txt l.291 'net active income' (e)(2)(A) | Y | |
| 50 | exam3-d1:Q29 | insurance company under subchapter L ineligible | usc26_1361.txt l.66 'an insurance company subject to tax under subchapter L' | Y | |
| 51 | exam3-d1:Q30 | Form 1120-S due 15th day of 3rd month | i1120s.txt (When To File) '15th day of the 3rd month' | Y | 2025 instr., rule only; FY 9/30/2026 → 12/15/2026 (Tuesday) |
| 52 | exam3-d1:Q31 | officer payments are wages up to reasonable compensation | i1120s.txt l.1295 'Compensation of Officers' | Y | python: 90,000 - 20,000 = 70,000 ok |
| 53 | exam3-d1:Q32 | disallowed loss treated as incurred next year | usc26_1366.txt l.62 'shall be treated as incurred' (d)(2)(A) | Y | python: 6,000 + 3,000 = 9,000; 10,000 - 9,000 = 1,000 ok; contribution raising basis is general cost-basis rule |
| 54 | exam3-d1:Q32 | basis increased by income items | usc26_1367.txt l.11 'the items of income described in subparagraph (A)' | Y | |
| 55 | exam3-d1:Q33 | net negative adjustment disregarded for distributions | usc26_1368.txt l.104 'net negative adjustment' (e)(1)(C) | Y | |
| 56 | exam3-d1:Q33 | distribution up to AAA treated as no-AE&P distribution | usc26_1368.txt l.28 'Accumulated adjustments account' (c)(1) | Y | |
| 57 | exam3-d1:Q34 | no re-election before 5th tax year after termination year | usc26_1362.txt l.421 (g) 'such election has been terminated' | Y | python: 2026 + 5 = 2031 ok |
| 58 | exam3-d1:Q35 | each month or fraction, max 12 | usc26_6699.txt l.24 'for each month (or fraction thereof)' | Y | |
| 59 | exam3-d1:Q35 | persons who were shareholders during any part of year | usc26_6699.txt l.38 'who were shareholders in the S corporation during any part' | Y | |
| 60 | exam3-d1:Q35 | $260 for returns required to be filed in 2027 | rp_2025_32.txt l.1349 '§ 6699(b)(1) is $260.' | Y | §4.56 FINAL; python: 260 x 7 = 1,820; 1,820 x 5 = 9,100 ok |
