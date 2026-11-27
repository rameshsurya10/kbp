# Source-verification punch list (merged by tools/merge_sme.py)

Every factual claim in the book is checked against a primary source cached in `tools/refcache/`.
A row is cleared from a primary source, hedged in print, or cut; a recommended SME spot-check by a credentialed EA or CPA (user decision pending) reviews the high-risk rows (2026 thresholds, phase-outs, OBBBA provisions, computed answers).

- Each manuscript file has its own row-by-row ledger in `sme/`, one row per VERIFY tag and per FACT-CHECK comment.
- `sme/00-high-risk.md` section 1 holds the high-risk seeded rows (leak-rate thresholds and which rule applies, evacuation levels, small-appliance percentages, dates, penalty, exam facts).
- This file is generated: edit the ledgers, then run `python3 tools/merge_sme.py`.

Result codes:

| Code | Meaning |
|---|---|
| Y | supported as printed by the cited primary source |
| FIXED-CITE | tag corrected |
| FETCHED-Y | supported by a newly cached primary source |
| CHANGED | printed wording corrected |
| HEDGED | hedged in print (dated 'as of' the cached regulation text / 'confirm with your certifying program' / 'follow the manufacturer instructions'); hedge text grepped in the publish PDF |
| SME | OPEN: no primary source settles it yet (must be 0 at upload: clear, hedge or cut) |
| ESCALATE | OPEN: waiting on a controller ruling |
| N/A | moot: the claim is not printed (comment only) |

## Summary by file

| file | rows | Y | FIXED-CITE | FETCHED-Y | CHANGED | HEDGED | SME | ESCALATE | N/A |
|---|---|---|---|---|---|---|---|---|---|
| [00-front-matter.md](sme/00-front-matter.md) | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [01-exam-decoded.md](sme/01-exam-decoded.md) | 62 | 62 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [02-entities-classification-reporting.md](sme/02-entities-classification-reporting.md) | 142 | 142 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [03-partnerships.md](sme/03-partnerships.md) | 186 | 184 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| [04-c-corporations.md](sme/04-c-corporations.md) | 210 | 209 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| [05-s-corporations.md](sme/05-s-corporations.md) | 134 | 118 | 0 | 0 | 0 | 16 | 0 | 0 | 0 |
| [06-business-income-accounting-methods.md](sme/06-business-income-accounting-methods.md) | 106 | 100 | 0 | 6 | 0 | 0 | 0 | 0 | 0 |
| [07-business-expenses-compensation.md](sme/07-business-expenses-compensation.md) | 128 | 124 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| [08-depreciation-capitalization.md](sme/08-depreciation-capitalization.md) | 135 | 108 | 0 | 27 | 0 | 0 | 0 | 0 | 0 |
| [09-business-assets-dispositions.md](sme/09-business-assets-dispositions.md) | 95 | 93 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| [10-qbi-nol-credits-financial-records.md](sme/10-qbi-nol-credits-financial-records.md) | 117 | 110 | 0 | 0 | 1 | 6 | 0 | 0 | 0 |
| [11-advising-business-taxpayer.md](sme/11-advising-business-taxpayer.md) | 118 | 90 | 0 | 24 | 0 | 4 | 0 | 0 | 0 |
| [12-trusts-estates-exempt-orgs.md](sme/12-trusts-estates-exempt-orgs.md) | 117 | 76 | 0 | 41 | 0 | 0 | 0 | 0 | 0 |
| [13-retirement-plans-farmers-rentals.md](sme/13-retirement-plans-farmers-rentals.md) | 137 | 114 | 0 | 23 | 0 | 0 | 0 | 0 | 0 |
| [14-practice-exam-1.md](sme/14-practice-exam-1.md) | 154 | 154 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [15-practice-exam-2.md](sme/15-practice-exam-2.md) | 159 | 159 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [16-practice-exam-3.md](sme/16-practice-exam-3.md) | 165 | 165 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **total** | **2172** | **2015** | **0** | **125** | **1** | **31** | **0** | **0** | **0** |

High-risk section: 65 high-risk rows, 65 cleared, 0 open. See `sme/00-high-risk.md`.

## Open rows (0; must be 0 at upload)

| file | ledger row | claim as printed | result |
|---|---|---|---|
