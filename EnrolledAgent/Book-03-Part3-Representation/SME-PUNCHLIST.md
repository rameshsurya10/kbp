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
| [00-front-matter.md](sme/00-front-matter.md) | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [01-exam-decoded.md](sme/01-exam-decoded.md) | 66 | 66 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [02-practice-before-the-irs.md](sme/02-practice-before-the-irs.md) | 170 | 170 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [03-practitioner-duties.md](sme/03-practitioner-duties.md) | 80 | 80 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [04-advertising-fees-standards.md](sme/04-advertising-fees-standards.md) | 111 | 111 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [05-sanctions-preparer-penalties.md](sme/05-sanctions-preparer-penalties.md) | 188 | 188 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [06-powers-of-attorney-disclosure.md](sme/06-powers-of-attorney-disclosure.md) | 208 | 208 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [07-building-the-case.md](sme/07-building-the-case.md) | 143 | 143 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [08-statutes-deadlines-taxpayer-rights.md](sme/08-statutes-deadlines-taxpayer-rights.md) | 167 | 167 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [09-collection.md](sme/09-collection.md) | 245 | 245 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [10-tfrp-refunds-abatement.md](sme/10-tfrp-refunds-abatement.md) | 202 | 202 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [11-audits-appeals.md](sme/11-audits-appeals.md) | 166 | 164 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| [12-accuracy-records-security.md](sme/12-accuracy-records-security.md) | 116 | 116 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [13-irs-e-file.md](sme/13-irs-e-file.md) | 212 | 212 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [14-practice-exam-1.md](sme/14-practice-exam-1.md) | 147 | 146 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| [15-practice-exam-2.md](sme/15-practice-exam-2.md) | 158 | 155 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| [16-practice-exam-3.md](sme/16-practice-exam-3.md) | 151 | 144 | 0 | 1 | 6 | 0 | 0 | 0 | 0 |
| **total** | **2538** | **2525** | **0** | **3** | **10** | **0** | **0** | **0** | **0** |

High-risk section: 131 high-risk rows, 131 cleared, 0 open. See `sme/00-high-risk.md`.

## Open rows (0; must be 0 at upload)

| file | ledger row | claim as printed | result |
|---|---|---|---|
