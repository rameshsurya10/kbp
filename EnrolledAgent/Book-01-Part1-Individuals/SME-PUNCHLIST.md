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
| [01-exam-decoded.md](sme/01-exam-decoded.md) | 66 | 65 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| [02-taxpayer-data-filing-status.md](sme/02-taxpayer-data-filing-status.md) | 200 | 198 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| [03-dependents-other-filings.md](sme/03-dependents-other-filings.md) | 163 | 162 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| [04-income.md](sme/04-income.md) | 163 | 156 | 0 | 0 | 0 | 7 | 0 | 0 | 0 |
| [05-retirement-income-adjustments.md](sme/05-retirement-income-adjustments.md) | 122 | 119 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| [06-property-basis-gains.md](sme/06-property-basis-gains.md) | 108 | 108 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [07-standard-itemized-deductions.md](sme/07-standard-itemized-deductions.md) | 208 | 206 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| [08-schedule-1a-qbi.md](sme/08-schedule-1a-qbi.md) | 98 | 94 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| [09-credits.md](sme/09-credits.md) | 216 | 215 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| [10-tax-computation-amt-niit.md](sme/10-tax-computation-amt-niit.md) | 133 | 131 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| [11-se-employment-taxes-penalties.md](sme/11-se-employment-taxes-penalties.md) | 198 | 190 | 0 | 0 | 0 | 5 | 0 | 0 | 3 |
| [12-advising.md](sme/12-advising.md) | 215 | 214 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| [13-estate-gift-international.md](sme/13-estate-gift-international.md) | 220 | 218 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| **total** | **2117** | **2083** | **0** | **0** | **1** | **29** | **0** | **0** | **4** |

High-risk section: 0 high-risk rows, 0 cleared, 0 open. See `sme/00-high-risk.md`.

## Open rows (0; must be 0 at upload)

| file | ledger row | claim as printed | result |
|---|---|---|---|
