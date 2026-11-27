# KEY-FACTS-2026-BUSINESS — tax-year 2026 business numbers for writers (EA Part 2)

Compiled 2026-11-24 from the cached text in this folder (fetched 2026-11-24 by
`tools/fetch_refcache.py`; `index.json` gives each file's URL and row id). Every value
below was **read in the cached file named in the Source column**, not recalled. Writers
still cite the file in `[VERIFY: <file stem> (<section or paragraph>)]` and re-read the
passage before keying an item.

Status: **FINAL** = statute (as amended by P.L. 119-21), Rev. Proc., Notice, or a final
2026 publication; **STATUTORY** = written in the Code, not inflation-indexed;
**GAP** = not final or not cached → **never key** (section 9).

**Never use a pre-2026 figure.** Prior-year publications and instructions (most cached
pubs are 2025 or older editions; see section 8) explain rules only and never clear a
number alone.

## 0. P.L. 119-21 business provisions — effective dates (read in `pl119_21`)

| Provision | Code | P.L. 119-21 | Effective (as the act states it) | Status |
|---|---|---|---|---|
| 100% bonus depreciation made permanent | §168(k) | §70301 | property **acquired after January 19, 2025** (§70301 effective-date subsection); §168(k)(10) lets a taxpayer elect 40% (60% for longer-production property) for the first taxable year ending after Jan 19 2025 | FINAL |
| Domestic research or experimental expenditures deducted | §174A (new) | §70302 | amounts paid or incurred in taxable years beginning **after December 31, 2024** | FINAL |
| §163(j) adjusted taxable income again adds back depreciation, amortization, depletion | §163(j)(8) | §70303 | taxable years beginning **after December 31, 2024** | FINAL |
| §179 dollar limits raised ($2,500,000 / $4,000,000 base, indexed) | §179(b) | §70306 | property placed in service in taxable years beginning **after December 31, 2024** | FINAL |
| QBI deduction permanent; $400 minimum deduction for active QBI | §199A(i) | §70105 | taxable years beginning **after December 31, 2025**; the $400 and $1,000 amounts are indexed for years beginning **after 2026** | FINAL |
| 1% floor on corporate charitable contributions | §170(b)(2) | §70426 | taxable years beginning **after December 31, 2025** | FINAL |
| Form 1099 threshold raised to $2,000 (§6041(a)) | §6041 | §70433 | payments made **after December 31, 2025**; indexed for calendar years **after 2026** (§6041 indexing paragraph) | FINAL |
| 1099-K third-party network threshold back to $20,000 **and** 200 transactions | §6050W(e) | §70432 | as if included in ARPA §9674 (i.e., the lower threshold never took effect) | FINAL |

## 1. Rates

| Fact | 2026 value | Source (file, paragraph) | Status |
|---|---|---|---|
| C corporation income tax rate | **21%** of taxable income (flat) | `usc26_11` (b) | STATUTORY |
| Estates and trusts rate schedule (2026) | 10% to $3,300; $330 + 24% over $3,300 to $11,700; $2,346 + 35% over $11,700 to $16,000; $3,851 + 37% over $16,000 | `rp_2025_32` §4.01 Table 5 | FINAL |
| Estates and trusts: 0% / 15% / 20% capital gain breakpoints | $3,300 / $16,250 | `rp_2025_32` §4.03 (line 557 of the cached text) | FINAL |
| Accumulated earnings tax rate | **20%** of accumulated taxable income | `usc26_531` | STATUTORY |
| Accumulated earnings credit (minimum) | $250,000 less accumulated E&P; **$150,000** for listed personal-service corporations | `usc26_535` (c)(2)(A)-(B) | STATUTORY |
| Built-in gains tax recognition period | the **5-year period** beginning with the first day of the first S corporation year | `usc26_1374` (d)(7) | STATUTORY |
| S corporation passive investment income | tax and termination tests use **25%** of gross receipts (with accumulated E&P) | `usc26_1375` (a); `usc26_1362` (d)(3) | STATUTORY |
| Dividends-received deduction | **50%** generally; **65%** if 20%-owned (§243(c)); **100%** for qualifying dividends (affiliated group, SBIC) | `usc26_243` (a), (c) | STATUTORY |

## 2. Depreciation, expensing, capitalization

| Fact | 2026 value | Source | Status |
|---|---|---|---|
| §179 maximum (taxable years beginning in 2026) | **$2,560,000** | `rp_2025_32` §4.24 | FINAL |
| §179 phase-out threshold | reduced dollar for dollar once §179 property placed in service in 2026 exceeds **$4,090,000** | `rp_2025_32` §4.24 | FINAL |
| §179 sport utility vehicle cost cap | **$32,000** | `rp_2025_32` §4.24 | FINAL |
| Bonus depreciation | **100%** for qualified property acquired after Jan 19 2025 (section 0) | `usc26_168` (k)(1), (k)(10); `pl119_21` §70301 | FINAL |
| Start-up and organizational costs | up to **$5,000** each deducted in the first year, reduced by costs over **$50,000**; rest amortized over 180 months | `usc26_195` (b)(1); `usc26_248` (a) | STATUTORY |
| Standard mileage rate, business, 2026 | **72.5 cents** per mile | `notice_2026_10` §3 | FINAL |
| Depreciation component of the business rate, 2026 (basis reduction) | **35 cents** per mile | `notice_2026_10` §4 | FINAL |
| Maximum standard automobile cost (FAVR), 2026 | **$61,700** | `notice_2026_10` §5 | FINAL |
| Meals | deduction limited to **50%** of the cost (exceptions in §274(n)(2)) | `usc26_274` (n)(1) | STATUTORY |
| §280F luxury-auto depreciation caps for 2026 | **GAP** (section 9) | — | GAP |

## 3. Business interest, losses, accounting methods

| Fact | 2026 value | Source | Status |
|---|---|---|---|
| §163(j) limit | business interest income + **30%** of adjusted taxable income + floor plan interest; ATI adds back depreciation, amortization, depletion (section 0) | `usc26_163` (j)(1), (j)(8) | FINAL |
| Gross receipts test (§448(c); also the small-business exemption for §163(j), §263A, §471 inventory) | average annual gross receipts for the prior 3 years **not over $32,000,000** | `rp_2025_32` §4.30 | FINAL |
| Excess business loss threshold (§461(l)) | **$256,000** (**$512,000** joint) | `rp_2025_32` §4.31 | FINAL |
| Passive rental $25,000 allowance | reduced by 50% of adjusted gross income (computed as §469(i)(3) directs) over **$100,000**, so it is gone at $150,000 | `usc26_469` (i)(2)-(3) | STATUTORY |

## 4. QBI (§199A), credits

| Fact | 2026 value | Source | Status |
|---|---|---|---|
| QBI deduction rate | **20%** | `usc26_199a` (a), (b) | STATUTORY |
| QBI threshold / end of phase-in range | joint **$403,500 / $553,500**; married filing separately **$201,775 / $276,775**; all others **$201,750 / $276,750** | `rp_2025_32` §4.26 | FINAL |
| QBI minimum deduction | **$400** for an applicable taxpayer with at least $1,000 of active QBI (amounts indexed after 2026) | `usc26_199a` (i); `pl119_21` §70105 | FINAL |
| Small employer health insurance credit (§45R) | 50% (35% for tax-exempt employers) of premiums; average-wage amount for 2026 **$34,100** | `usc26_45r` (b); `rp_2025_32` §4.09 | FINAL |
| Disabled access credit (§44) | 50% of eligible access expenditures **over $250 but not over $10,250** | `usc26_44` (a) | STATUTORY |
| Corporate charitable deduction | allowed only above **1%** of taxable income and up to **10%** of taxable income (section 0) | `usc26_170` (b)(2) | FINAL |

## 5. Employment taxes and information reporting

| Fact | 2026 value | Source | Status |
|---|---|---|---|
| Social security tax rate | **6.2%** employee and **6.2%** employer | `usc26_3101` (a); `usc26_3111` (a); `p15` (2026) | FINAL |
| Social security wage base, 2026 | **$184,500** | `p15` (2026, "Social security and Medicare taxes for 2026") | FINAL |
| Medicare tax rate | **1.45%** each, no wage base; Additional Medicare Tax **0.9%** (employee only) | `usc26_3101` (b); `p15` (2026) | FINAL |
| FUTA | rate **6.0%** on the first **$7,000** of wages; credit up to **5.4%** | `p15` (2026, "Figuring FUTA tax") | FINAL |
| Form 1099 threshold (§6041(a)) | payments of **$2,000 or more** in a calendar year (payments after Dec 31 2025) | `usc26_6041` (a); `pl119_21` §70433 | FINAL |
| Form 1099-K third-party network threshold | report only if payments **exceed $20,000 and** transactions **exceed 200** | `usc26_6050w` (e) | FINAL |
| Form 8300 | cash received in a trade or business of **more than $10,000** | `usc26_6050i` (a) | STATUTORY |
| Qualified transportation fringe, 2026 | transit/vanpool **$340**/month; parking **$340**/month | `rp_2025_32` §4.16 | FINAL |

## 6. Retirement plans (2026, Notice 2025-67)

| Fact | 2026 value | Source | Status |
|---|---|---|---|
| Defined contribution annual additions (§415(c)(1)(A)) | **$72,000** | `notice_2025_67` | FINAL |
| Elective deferrals (§402(g)(1)) | **$24,500** | `notice_2025_67` | FINAL |
| Catch-up, age 50+ (non-SIMPLE) | **$8,000**; ages 60-63: **$11,250** | `notice_2025_67` | FINAL |
| SIMPLE deferral (§408(p)(2)(E)(i)(III)) | **$17,000** ($18,100 for the plans in (I)/(II)); SIMPLE catch-up 50+ **$4,000**; ages 60-63 **$5,250** | `notice_2025_67` | FINAL |
| Compensation limit (§§401(a)(17), 404(l), 408(k)(3)(C)) | **$360,000** | `notice_2025_67` | FINAL |
| SEP participation compensation threshold (§408(k)(2)(C)) | **$800** | `notice_2025_67` | FINAL |
| Highly compensated employee threshold (§414(q)(1)(B)) | **$160,000** | `notice_2025_67` | FINAL |
| Key employee threshold (§416(i)(1)(A)(i)) | **$235,000** | `notice_2025_67` | FINAL |
| Roth catch-up wage threshold (prior-year FICA wages, §414(v)(7)(A)) | **$150,000** | `notice_2025_67` | FINAL |

## 7. Trusts, estates, exempt organizations, penalties

| Fact | 2026 value | Source | Status |
|---|---|---|---|
| Qualified disability trust exemption (§642(b)(2)(C)(i)) | **$5,300** | `rp_2025_32` §4.35 | FINAL |
| Late partnership return (§6698), returns required to be filed in 2027 | **$260** per partner per month (statutory month cap applies) | `rp_2025_32` §4.55 | FINAL |
| Late S corporation return (§6699), returns required to be filed in 2027 | **$260** per shareholder per month | `rp_2025_32` §4.56 | FINAL |
| Information-return penalty (§6721), returns required to be filed in 2027 | **$340** per return (general); **$60** if corrected within 30 days; **$130** if corrected later (Rev. Proc. prints "on or before August 1, 2026" for this tier — check the date before printing it); calendar-year maximums by gross-receipts tier in the table | `rp_2025_32` §4.57 | FINAL (date flagged) |
| Exempt organization late Form 990 (§6652(c)(1)(A)), returns required to be filed in 2027 | **$25**/day, max lesser of **$13,000** or 5% of gross receipts; **$130**/day, max **$66,500** if gross receipts exceed **$1,339,500** | `rp_2025_32` §4.53 | FINAL |

## 8. Edition years of the cached explanatory sources (rules only, never a 2026 number)

Final 2026 editions: **Pub 15 (2026)**, **Pub 15-B (2026)**, **Form 941 instructions (Rev. March 2026)**.
Prior-year or older: Pubs 334, 544, 547, 560, 225, 527, 946, 587 (2025); 541, 551 (Rev. Dec 2025);
463 (for 2025 returns); 925 (2024); 542 (Rev. Jan 2024); 583 (Rev. Dec 2024); 557 (Rev. Jan 2025);
538 (Rev. Jan 2022); 598 (Rev. Mar 2021); instructions for 1065, 1120, 1120-S, 1041, 4562, 990, 8995 (2025);
3115 (Rev. Dec 2022). Re-fetch the 2026 editions in Jan–Feb 2027 (PLAN §6 step 8).

## 9. GAPs — never key

| Item | Why |
|---|---|
| §280F 2026 depreciation caps for passenger automobiles | set by a 2026 Rev. Proc. that is not cached; teach the rule and "check the 2026 limits" only |
| Social Security wage base from SSA | `ssa_cbb` HTTP 403 (blocked, not retried); the 2026 value is cleared from **Pub 15 (2026)** instead (section 5) |
| General Instructions for Certain Information Returns (`i1099gi`) | HTTP 404 on 2026-11-24; the $2,000 and 1099-K thresholds are cleared from the statute (section 5) |
| De minimis safe harbor amounts (tangible property regs, §1.263(a)-1(f)) | the regulation is not cached |
| Form 990-N / 990-EZ filing thresholds | set by revenue procedure, not cached; only the 2025 Form 990 instructions are cached (prior-year) |
| 2026 business form line numbers (1065, 1120, 1120-S, 1041, 4562) | only 2025 instructions cached; no 2026 line numbers until the 2026 forms are final |
| Any 2026-enacted business legislation | no sweep run yet (EXAM-FACTS §12) |
