# SME ledger: Practice Exam 2, lane E2-d2 (drafts/exam2-d2.md, Q36-Q79)

Rows per VERIFY tag and FACT-CHECK comment; `file:line` = `exam2-d2:Qn` (the controller rewrites it to the merged file's line). EA2-2026 has no SME: every row is closed from a cached primary source. Prior-year publications (p334/p538/p463/p551/p583/p925/p946 2025 or older; i1065/i1120/i3115 2025 or older) clear rules only, never a 2026 number. No key letters in this file.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | exam2-d2:Q36 | seller-imposed sales tax collected is in gross receipts | p334.txt l.2097 'Sales tax collected' (https://www.irs.gov/publications/p334) | Y | rule only; python: 120,000 + 8,400 = 128,400 ok |
| 2 | exam2-d2:Q37 | FIFO identification; newest units remain | p538.txt l.958-975 'Use the FIFO or LIFO method' (https://www.irs.gov/publications/p538) | Y | python: 100x15 + 50x12 = 2,100 ok |
| 3 | exam2-d2:Q38 | selling costs not capitalized under 263A | cfr26_1_263A_1.txt l.4578 'Selling and ... distribution costs' (https://www.law.cornell.edu/cfr/text/26/1.263A-1) | Y | rule |
| 4 | exam2-d2:Q39 | qualified nonrecourse financing at risk; seller loan excluded | usc26_465.txt l.134 'Qualified nonrecourse financing treated as amount at risk' | Y | python: 50,000 + 300,000 = 350,000 ok |
| 5 | exam2-d2:Q40 | NOL reduced first | usc26_108.txt l.94 'Any net operating loss for the taxable year of the discharge' | Y | |
| 6 | exam2-d2:Q40 | credits reduced 33⅓ cents per dollar | usc26_108.txt l.145 'shall be 33⅓ cents for each dollar excluded' | Y | python: (45,000-33,000)/3 = 4,000; 15,000-4,000 = 11,000 ok |
| 7 | exam2-d2:Q41 | child under 18: parent's sole prop or partnership of parents only | p15.txt l.1124-1128 'partnership in which each partner is a parent' (2026 Pub 15) | Y | |
| 8 | exam2-d2:Q42 | 2026 transit $340 and parking $340 monthly, separate | rp_2025_32.txt l.827, l.831 'amount for qualified parking is $340' | Y | python: 420 - 340 = 80 ok |
| 9 | exam2-d2:Q43 | 2% shareholder premiums: box 1 wages, not SS wages under a plan | p15b.txt l.282 'treat a 2% shareholder of an S corporation as an' (2026 Pub 15-B) | Y | python: 70,000 + 14,000 = 84,000 ok |
| 10 | exam2-d2:Q44 | self-rental net income nonpassive | p925.txt l.698 'Rental of property to nonpassive activities' | Y | rule only (2024 pub); python: 15,000 - 4,000 = 11,000 ok |
| 11 | exam2-d2:Q45 | employment over 1 year is indefinite | usc26_162.txt (a) 'if such period exceeds 1 year' | Y | |
| 12 | exam2-d2:Q45 | tax home = regular place of business | p463.txt l.158 'Tax Home' | Y | rule only |
| 13 | exam2-d2:Q46 | 2026 business rate 72.5 cents | notice_2026_10.txt l.98 'standard mileage rate ... for 2026 is 72.5' | Y | python: 11,200 x 0.725 = 8,120; + 415 = 8,535 ok |
| 14 | exam2-d2:Q47 | partly worthless debt deductible to extent charged off | usc26_166.txt l.13 'in an amount not in excess of the part charged off' | Y | python: 11,000 - 3,000 = 8,000 ok |
| 15 | exam2-d2:Q48 | 2026 FUTA 6.0% on first $7,000, credit to 5.4%, net 0.6% | p15.txt l.3069-3077 'For 2026, the FUTA tax rate is 6.0%' | Y | python: 0.006 x 19,500 = 117 ok |
| 16 | exam2-d2:Q49 | FUTA $500 or less carries to next quarter | p15.txt l.798 'If $500 or less, carry it over to the next' | Y | python: 410 + 230 = 640 ok |
| 17 | exam2-d2:Q50 | mid-quarter 40 percent test | usc26_168.txt l.205 '40 percent of the aggregate bases of property' | Y | |
| 18 | exam2-d2:Q50 | test basis reflects section 179 reduction | p946.txt l.2284-2287 'reflects the reduction in basis for amounts expensed under section 179' | Y | python: 20,000/80,000 = 25% ok |
| 19 | exam2-d2:Q51 | 179 limited to taxable income from active trades, carryforward | usc26_179.txt l.30 (b)(3) 'derived from the active conduct by the taxpayer of any trade' | Y | python: 50,000-14,000 = 36,000; 70,000-36,000 = 34,000 ok |
| 20 | exam2-d2:Q52 | order: 179, then bonus, then MACRS | p946.txt Chapter 3 Introduction (special depreciation allowance after 179) | Y | rule; 20% first-year 5-year rate from Table A-1 |
| 21 | exam2-d2:Q52 | election out by class | usc26_168.txt l.2632-2634 'with respect to any class of property ... irrevocable' | Y | python: 0.2x50,000 = 10,000; 40,000 + 120,000 = 160,000 ok |
| 22 | exam2-d2:Q53 | idle property still depreciated | p946.txt l.449 'if it is temporarily idle (not in use)' | Y | rule |
| 23 | exam2-d2:Q54 | listed property incl. entertainment/recreation/amusement type | usc26_280f.txt l.231 'generally used for purposes of entertainment, recreation, or amusement' | Y | |
| 24 | exam2-d2:Q55 | org costs: $5,000 less excess over $50,000; 180 months | usc26_248.txt l.27 'ratably over the 180-month period' | Y | statutory; python: 2,000 + 51,000x9/180 = 4,550 ok |
| 25 | exam2-d2:Q56 | impermissible method on 2+ consecutive returns is adopted | p946.txt l.836 'more consecutively filed tax returns' | Y | rule |
| 26 | exam2-d2:Q56 | change via Form 3115 | p946.txt l.853 'Changing Your Accounting Method' | Y | rule |
| 27 | exam2-d2:Q57 | routine maintenance safe harbor, more than once in 10 years | cfr26_1_263_a_3.txt l.80 'for routine maintenance' ((i)(1)) | Y | rule |
| 28 | exam2-d2:Q58 | depletion allowance (cost method per unit sold) | usc26_611.txt l.7 'there shall be allowed as a deduction ... a reasonable allowance for depletion' | Y | per-unit formula as taught in Ch8 ch08-depletion; reg 1.611-2 not cached; python: 490,000/140,000 = 3.5; x20,000 = 70,000 ok |
| 29 | exam2-d2:Q59 | capital gain and non-business interest excluded from QBI | usc26_199a.txt l.300, l.310 'Any interest income other than interest income which is properly allocable' | Y | |
| 30 | exam2-d2:Q59 | guaranteed payments excluded | usc26_199a.txt l.348 'any guaranteed payment described in section 707(c)' | Y | |
| 31 | exam2-d2:Q60 | W-2 / UBIA limit | usc26_199a.txt l.66-78 '50 percent of the W–2 wages ... plus 2.5 percent' | Y | python: max(45,000, 22,500+35,000) = 57,500 < 60,000 ok |
| 32 | exam2-d2:Q60 | 2026 joint threshold end $553,500 | rp_2025_32.txt l.959 'Married Individuals Filing Joint Returns $403,500 $553,500' | Y | |
| 33 | exam2-d2:Q61 | farming loss carried back 2 years | usc26_172.txt l.106 'carryback to each of the 2 taxable years preceding' | Y | |
| 34 | exam2-d2:Q61 | carryforward without limit | usc26_172.txt l.92 'to each taxable year following the taxable year of the loss' | Y | |
| 35 | exam2-d2:Q62 | 45R phaseout fractions (FTE over 10 / 15; wages over amount / amount) | usc26_45r.txt l.47 'in excess of 10 and the denominator of which is 15' | Y | |
| 36 | exam2-d2:Q62 | 2026 average-wage amount $34,100 | rp_2025_32.txt l.685 '§ 45R(d)(3)(B) is $34,100' | Y | python: 30,000 - 8,000 - 6,000 = 16,000 ok |
| 37 | exam2-d2:Q63 | allocate lump-sum price by relative FMV | p551.txt l.233 'Allocate the price among the various assets' / Land and Buildings | Y | rule; python: 0.75 x 900,000 = 675,000 ok |
| 38 | exam2-d2:Q64 | converted property: loss basis = lesser of FMV or adjusted basis | p551.txt 'Property Changed to Business or Rental Use' | Y | rule; python: 5,000-2,000-2,200 = -800 ok |
| 39 | exam2-d2:Q65 | 1231 gain ordinary to extent of non-recaptured 5-year losses | usc26_1231.txt l.201 'treated as ordinary income to the extent such gain does not exceed the non-' | Y | python: 4,000 + 19,000 = 23,000; 50,000 - 23,000 = 27,000 ok |
| 40 | exam2-d2:Q66 | 1250 recaptures only additional depreciation | usc26_1250.txt l.7 'Additional depreciation after' | Y | |
| 41 | exam2-d2:Q66 | unrecaptured section 1250 gain for individuals | usc26_1.txt l.625 'the unrecaptured section 1250 gain' (h)(6) | Y | python: 140,000/2 = 70,000 ok |
| 42 | exam2-d2:Q67 | like-kind basis: decreased by money, increased by gain | usc26_1031.txt l.47 (d) basis rule; (d) liabilities as money | Y | python: 320,000 - 60,000 + 60,000 = 320,000 ok |
| 43 | exam2-d2:Q68 | gain recognized only to extent proceeds exceed replacement cost | usc26_1033.txt l.19 'the gain shall be recognized only to the extent' | Y | python: 280,000 - 50,000 = 230,000 ok |
| 44 | exam2-d2:Q69 | FACT-CHECK: gross profit percentage test (no tax figure) | Ch6 ch06-financial-statements; p334 cost of goods sold | Y | python: 450,000x0.65 = 292,500; 324,000 - 292,500 = 31,500 ok |
| 45 | exam2-d2:Q70 | all events test for accrual income | usc26_451.txt l.42 'all the events have occurred which fix the right to receive' | Y | |
| 46 | exam2-d2:Q71 | automatic change: Form 3115 with return, copy to IRS | i3115.txt l.8 'Automatic change procedures' | Y | rule (Rev. Dec 2022 instructions) |
| 47 | exam2-d2:Q72 | basis up for tax-exempt income, down for nondeductible expenses | usc26_705.txt l.15 'income of the partnership exempt from tax'; (a)(2)(B) nondeductible | Y | python: 32,000 - 2,000 = 30,000 ok |
| 48 | exam2-d2:Q72 | nondeductible expenses reported to partners | i1065.txt l.1482 'Nondeductible expenses' | Y | rule |
| 49 | exam2-d2:Q73 | M-2 reconciles unappropriated retained earnings | i1120.txt l.633 'A reconciliation of retained earnings' / l.2107 Schedule M-2 | Y | rule; python: 520,000+96,000-40,000-15,000 = 561,000 ok |
| 50 | exam2-d2:Q74 | returns filed in 2027, >$5M receipts: $60 within 30 days, $130 later | rp_2025_32.txt l.1366-1372 'Corrected on or before 30 days after $60' | Y | August 1 date NOT printed (flagged in KEY-FACTS); python: 1,500 + 1,950 = 3,450 ok |
| 51 | exam2-d2:Q75 | Form 5471 for U.S. shareholders of foreign corporations | i1120.txt l.1531-1542 'the U.S. shareholder on Form(s) 5471' | Y | rule only |
| 52 | exam2-d2:Q76 | 1099-K: >$20,000 and >200 transactions | usc26_6050w.txt l.288 (e) 'exceeds $20,000' and 200 | Y | |
| 53 | exam2-d2:Q77 | asset records kept until limitation period for disposition year | p583.txt l.826 'When and how you disposed of the asset' / How Long To Keep Records | Y | rule |
| 54 | exam2-d2:Q78 | right to control how work is done = employee | p15.txt l.953 'you have the right to control what will be done and how it' | Y | |
| 55 | exam2-d2:Q79 | bonus election out by class, irrevocable; no deferral election | usc26_168.txt l.2632-2634 'Such election, once made, shall be irrevocable' | Y | |
