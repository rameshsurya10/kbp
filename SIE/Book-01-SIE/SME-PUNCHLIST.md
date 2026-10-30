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
| [00-front-matter.md](sme/00-front-matter.md) | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [01-sie-decoded.md](sme/01-sie-decoded.md) | 42 | 36 | 0 | 0 | 6 | 0 | 0 | 0 | 0 |
| [02-regulators-participants.md](sme/02-regulators-participants.md) | 129 | 123 | 0 | 1 | 5 | 0 | 0 | 0 | 0 |
| [03-market-structure-offerings.md](sme/03-market-structure-offerings.md) | 92 | 76 | 6 | 2 | 6 | 2 | 0 | 0 | 0 |
| [04-economic-factors.md](sme/04-economic-factors.md) | 63 | 59 | 2 | 0 | 2 | 0 | 0 | 0 | 0 |
| [05-equity.md](sme/05-equity.md) | 83 | 78 | 1 | 0 | 3 | 1 | 0 | 0 | 0 |
| [06-debt-1.md](sme/06-debt-1.md) | 128 | 128 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [07-municipal.md](sme/07-municipal.md) | 93 | 19 | 0 | 74 | 0 | 0 | 0 | 0 | 0 |
| [08-options.md](sme/08-options.md) | 88 | 66 | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| [09-packaged-products.md](sme/09-packaged-products.md) | 131 | 22 | 0 | 109 | 0 | 0 | 0 | 0 | 0 |
| [10-other-products.md](sme/10-other-products.md) | 117 | 44 | 0 | 67 | 0 | 6 | 0 | 0 | 0 |
| [11-investment-risks.md](sme/11-investment-risks.md) | 84 | 36 | 0 | 47 | 0 | 1 | 0 | 0 | 0 |
| [12-trading-settlement.md](sme/12-trading-settlement.md) | 127 | 42 | 0 | 85 | 0 | 0 | 0 | 0 | 0 |
| [13-accounts.md](sme/13-accounts.md) | 131 | 92 | 0 | 33 | 0 | 6 | 0 | 0 | 0 |
| [14-aml-records-privacy.md](sme/14-aml-records-privacy.md) | 103 | 71 | 0 | 32 | 0 | 0 | 0 | 0 | 0 |
| [15-communications-best-interest.md](sme/15-communications-best-interest.md) | 95 | 73 | 0 | 20 | 1 | 1 | 0 | 0 | 0 |
| [16-prohibited-activities.md](sme/16-prohibited-activities.md) | 122 | 47 | 0 | 73 | 0 | 2 | 0 | 0 | 0 |
| [17-registration-conduct.md](sme/17-registration-conduct.md) | 150 | 123 | 0 | 24 | 0 | 3 | 0 | 0 | 0 |
| [18-practice-exam-1.md](sme/18-practice-exam-1.md) | 78 | 75 | 0 | 0 | 2 | 1 | 0 | 0 | 0 |
| [19-practice-exam-2.md](sme/19-practice-exam-2.md) | 87 | 86 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| [99-back-matter.md](sme/99-back-matter.md) | 151 | 151 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **total** | **2096** | **1449** | **10** | **589** | **25** | **23** | **0** | **0** | **0** |

High-risk section: 37 high-risk rows, 37 cleared, 0 open. See `sme/00-high-risk.md`.

## Open rows (0; must be 0 at upload)

| file | ledger row | claim as printed | result |
|---|---|---|---|
