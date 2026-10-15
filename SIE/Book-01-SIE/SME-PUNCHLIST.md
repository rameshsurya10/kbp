# Source-verification punch list (merged by tools/merge_sme.py)

Every factual claim in the book is checked against a primary source cached in `tools/refcache/`.
There is no hired SME reviewer: a row is cleared from a primary source, hedged in print, or cut.

- Each manuscript file has its own row-by-row ledger in `sme/`, one row per VERIFY tag and per FACT-CHECK comment.
- `sme/00-high-risk.md` section 1 holds the high-risk seeded rows (rule currency, dollar thresholds, exam counts).
- This file is generated: edit the ledgers, then run `python3 tools/merge_sme.py`.

Result codes:

| Code | Meaning |
|---|---|
| Y | supported as printed by the cited primary source |
| FIXED-CITE | tag corrected |
| FETCHED-Y | supported by a newly cached primary source |
| CHANGED | printed wording corrected |
| HEDGED | hedged in print (dated / 'check finra.org'); hedge text grepped in the publish PDF |
| SME | OPEN: no primary source settles it yet (must be 0 at upload: clear, hedge or cut) |
| ESCALATE | OPEN: waiting on a controller ruling |
| N/A | moot: the claim is not printed (comment only) |

## Summary by file

| file | rows | Y | FIXED-CITE | FETCHED-Y | CHANGED | HEDGED | SME | ESCALATE | N/A |
|---|---|---|---|---|---|---|---|---|---|
| **total** | **0** | **0** | **0** | **0** | **0** | **0** | **0** | **0** | **0** |

High-risk section: 37 high-risk rows, 0 cleared, 37 open. See `sme/00-high-risk.md`.

## Open rows (37; must be 0 at upload)

| file | ledger row | claim as printed | result |
|---|---|---|---|
| 00-high-risk | 1 | FINRA Rule 3220 gift limit $300 per person per year, effective Mar 30, 2026 | SME |
| 00-high-risk | 2 | Non-cash comp rules 2310/2320/2341/5110 aligned to $300 | SME |
| 00-high-risk | 3 | MSRB G-20 gift limit $300; operative Jun 1, 2026 (FINRA-member dealers), Dec 1, 2026 (municipal advisors, bank dealers) | SME |
| 00-high-risk | 4 | Rule 3290 approved Sept 15, 2026; effective date not yet announced; outline cites 3270/3280 | SME |
| 00-high-risk | 5 | SIE retake waits now 30 / 30 / 180 days (3rd+ failure within 2 years) | SME |
| 00-high-risk | 6 | Amended 15 / 15 / 60-day waits filed (SR-FINRA-2026-014) but not yet in effect | SME |
| 00-high-risk | 7 | Standard settlement T+1 (Rule 15c6-1), compliance May 28, 2024 | SME |
| 00-high-risk | 8 | T+1 exceptions (e.g. parties' express agreement; certain firm-commitment offerings; exempt securities) | SME |
| 00-high-risk | 9 | Under T+1 the ex-dividend date is the record date (same business day) | SME |
| 00-high-risk | 10 | IRA contribution limit $7,500 for tax year 2026 | SME |
| 00-high-risk | 11 | IRA catch-up (age 50+) $1,100 for tax year 2026 | SME |
| 00-high-risk | 12 | RMDs begin at age 73 | SME |
| 00-high-risk | 13 | SIPC protects up to $500,000 per customer, including up to $250,000 cash | SME |
| 00-high-risk | 14 | Currency transaction report for cash over $10,000 in one business day (aggregated) | SME |
| 00-high-risk | 15 | Broker-dealer SAR threshold $5,000 | SME |
| 00-high-risk | 16 | Reg T initial margin 50% | SME |
| 00-high-risk | 17 | FINRA margin minimums: $2,000 minimum equity; 25% maintenance on long positions | SME |
| 00-high-risk | 18 | Pattern day trader minimum equity $25,000 | ESCALATE |
| 00-high-risk | 19 | Record retention: 6 years / 3 years by record type; first 2 years easily accessible | SME |
| 00-high-risk | 20 | Written complaints and reportable events: 30 calendar days; quarterly complaint statistics | SME |
| 00-high-risk | 21 | MSRB G-37 de minimis $250 per election (contributor entitled to vote) | SME |
| 00-high-risk | 22 | 529 plan figures (qualified expenses, K-12 limit, gift-tax treatment of contributions) | SME |
| 00-high-risk | 23 | ABLE account figures (annual contribution limit, age-of-onset rule) | SME |
| 00-high-risk | 24 | Rule 144 holding period: 6 months (reporting issuer) / 1 year (non-reporting) | SME |
| 00-high-risk | 25 | Rule 144 volume limit: greater of 1% of outstanding or 4-week average weekly volume | SME |
| 00-high-risk | 26 | Form 144 notice: over 5,000 shares or $50,000 in 3 months | SME |
| 00-high-risk | 27 | Accredited investor: $1 million net worth excluding primary residence; $200,000 / $300,000 income | SME |
| 00-high-risk | 28 | Rule 5130 de minimis: restricted persons' beneficial interest ≤ 10% | SME |
| 00-high-risk | 29 | 80 items: 75 scored + 5 unscored pretest | SME |
| 00-high-risk | 30 | Time 1 hour 45 minutes (105 min) | SME |
| 00-high-risk | 31 | Passing score 70, scaled and equated (not 70% correct) | SME |
| 00-high-risk | 32 | Fee $100; age 18+; no sponsorship; test center or online; valid 4 years | SME |
| 00-high-risk | 33 | Reg S-P amendments: compliance Dec 3, 2025 (larger entities), Jun 3, 2026 (smaller) | SME |
| 00-high-risk | 34 | Rule 2165 temporary hold on disbursements: 15 business days, extendable by 10 | SME |
| 00-high-risk | 35 | CE Regulatory Element annually; Firm Element | SME |
| 00-high-risk | 36 | Form U4 amendments within 30 days; Form U5 within 30 days of termination | SME |
| 00-high-risk | 37 | Statutory disqualification: 10-year lookback for certain convictions (Exchange Act §3(a)(39)) | SME |
