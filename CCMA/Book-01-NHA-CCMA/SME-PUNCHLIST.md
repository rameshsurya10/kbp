# Source-verification punch list (merged by tools/merge_sme.py)

Every factual claim in the book is checked against a primary source cached in `tools/refcache/`.
A row is cleared from a primary source, hedged in print, or cut; a clinical SME pass is advised for the high-risk rows (user decision pending).

- Each manuscript file has its own row-by-row ledger in `sme/`, one row per VERIFY tag and per FACT-CHECK comment.
- `sme/00-high-risk.md` section 1 holds the high-risk seeded rows (clinical values, schedules, regulatory day counts, exam facts).
- This file is generated: edit the ledgers, then run `python3 tools/merge_sme.py`.

Result codes:

| Code | Meaning |
|---|---|
| Y | supported as printed by the cited primary source |
| FIXED-CITE | tag corrected |
| FETCHED-Y | supported by a newly cached primary source |
| CHANGED | printed wording corrected |
| HEDGED | hedged in print (dated / 'check nhanow.com' or the cited agency); hedge text grepped in the publish PDF |
| SME | OPEN: no primary source settles it yet (must be 0 at upload: clear, hedge or cut) |
| ESCALATE | OPEN: waiting on a controller ruling |
| N/A | moot: the claim is not printed (comment only) |

## Summary by file

| file | rows | Y | FIXED-CITE | FETCHED-Y | CHANGED | HEDGED | SME | ESCALATE | N/A |
|---|---|---|---|---|---|---|---|---|---|
| [00-front-matter.md](sme/00-front-matter.md) | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [01-exam-decoded.md](sme/01-exam-decoded.md) | 54 | 51 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| [02-health-care-systems-terminology.md](sme/02-health-care-systems-terminology.md) | 73 | 71 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| [03-pharmacology-nutrition-psychology.md](sme/03-pharmacology-nutrition-psychology.md) | 124 | 122 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| [04-anatomy-physiology-disease.md](sme/04-anatomy-physiology-disease.md) | 132 | 18 | 0 | 114 | 0 | 0 | 0 | 0 | 0 |
| [05-intake-vital-signs.md](sme/05-intake-vital-signs.md) | 150 | 123 | 0 | 2 | 0 | 25 | 0 | 0 | 0 |
| [06-exam-room-procedures.md](sme/06-exam-room-procedures.md) | 117 | 115 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| [07-medication-administration.md](sme/07-medication-administration.md) | 177 | 104 | 0 | 69 | 0 | 4 | 0 | 0 | 0 |
| [08-emergencies-orders-ehr.md](sme/08-emergencies-orders-ehr.md) | 96 | 52 | 0 | 37 | 0 | 7 | 0 | 0 | 0 |
| [09-infection-control-safety.md](sme/09-infection-control-safety.md) | 196 | 179 | 0 | 10 | 0 | 7 | 0 | 0 | 0 |
| [10-poct-laboratory.md](sme/10-poct-laboratory.md) | 130 | 68 | 0 | 62 | 0 | 0 | 0 | 0 | 0 |
| [11-phlebotomy.md](sme/11-phlebotomy.md) | 151 | 56 | 0 | 74 | 0 | 21 | 0 | 0 | 0 |
| [12-ekg.md](sme/12-ekg.md) | 80 | 32 | 0 | 40 | 0 | 8 | 0 | 0 | 0 |
| [13-care-coordination-education.md](sme/13-care-coordination-education.md) | 96 | 90 | 0 | 0 | 0 | 6 | 0 | 0 | 0 |
| [14-administrative-assisting.md](sme/14-administrative-assisting.md) | 75 | 73 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| [15-communication-customer-service.md](sme/15-communication-customer-service.md) | 25 | 15 | 0 | 9 | 0 | 1 | 0 | 0 | 0 |
| [16-law-ethics.md](sme/16-law-ethics.md) | 91 | 45 | 0 | 32 | 0 | 14 | 0 | 0 | 0 |
| **total** | **1769** | **1216** | **0** | **449** | **0** | **104** | **0** | **0** | **0** |

High-risk section: 25 high-risk rows, 25 cleared, 0 open. See `sme/00-high-risk.md`.

## Open rows (0; must be 0 at upload)

| file | ledger row | claim as printed | result |
|---|---|---|---|
