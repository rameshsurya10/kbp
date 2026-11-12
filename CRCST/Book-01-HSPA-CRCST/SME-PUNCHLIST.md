# Source-verification punch list (merged by tools/merge_sme.py)

Every factual claim in the book is checked against a primary source cached in `tools/refcache/`.
A row is cleared from a primary source, hedged in print, or cut; an optional SME pass by a practising CRCST (user decision pending) reviews the high-risk rows.

- Each manuscript file has its own row-by-row ledger in `sme/`, one row per VERIFY tag and per FACT-CHECK comment.
- `sme/00-high-risk.md` section 1 holds the high-risk seeded rows (temperatures, exposure times, test frequencies, storage clearances, exam facts).
- This file is generated: edit the ledgers, then run `python3 tools/merge_sme.py`.

Result codes:

| Code | Meaning |
|---|---|
| Y | supported as printed by the cited primary source |
| FIXED-CITE | tag corrected |
| FETCHED-Y | supported by a newly cached primary source |
| CHANGED | printed wording corrected |
| HEDGED | hedged in print (dated / 'check myhspa.org', 'follow the IFU' or the cited agency); hedge text grepped in the publish PDF |
| SME | OPEN: no primary source settles it yet (must be 0 at upload: clear, hedge or cut) |
| ESCALATE | OPEN: waiting on a controller ruling |
| N/A | moot: the claim is not printed (comment only) |

## Summary by file

| file | rows | Y | FIXED-CITE | FETCHED-Y | CHANGED | HEDGED | SME | ESCALATE | N/A |
|---|---|---|---|---|---|---|---|---|---|
| [00-front-matter.md](sme/00-front-matter.md) | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [01-exam-decoded.md](sme/01-exam-decoded.md) | 66 | 63 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| [02-department-workflow-safety.md](sme/02-department-workflow-safety.md) | 141 | 119 | 0 | 16 | 0 | 6 | 0 | 0 | 0 |
| [03-standards-records-quality.md](sme/03-standards-records-quality.md) | 132 | 132 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [04-microbiology-infection-prevention.md](sme/04-microbiology-infection-prevention.md) | 123 | 112 | 0 | 6 | 0 | 5 | 0 | 0 | 0 |
| [05-cleaning-decontamination.md](sme/05-cleaning-decontamination.md) | 143 | 103 | 0 | 20 | 0 | 20 | 0 | 0 | 0 |
| [06-disinfection.md](sme/06-disinfection.md) | 118 | 116 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| [07-instruments-inspection.md](sme/07-instruments-inspection.md) | 89 | 63 | 0 | 17 | 0 | 9 | 0 | 0 | 0 |
| [08-assembly-packaging-labeling.md](sme/08-assembly-packaging-labeling.md) | 158 | 134 | 0 | 0 | 0 | 24 | 0 | 0 | 0 |
| [09-steam-sterilization.md](sme/09-steam-sterilization.md) | 166 | 128 | 0 | 19 | 0 | 19 | 0 | 0 | 0 |
| [10-low-temperature-sterilization.md](sme/10-low-temperature-sterilization.md) | 109 | 109 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| [11-monitoring-release-recalls.md](sme/11-monitoring-release-recalls.md) | 132 | 125 | 0 | 0 | 0 | 7 | 0 | 0 | 0 |
| [12-storage-distribution-inventory.md](sme/12-storage-distribution-inventory.md) | 126 | 61 | 0 | 57 | 0 | 8 | 0 | 0 | 0 |
| [13-patient-care-equipment.md](sme/13-patient-care-equipment.md) | 61 | 31 | 0 | 24 | 0 | 6 | 0 | 0 | 0 |
| [14-communication-professional.md](sme/14-communication-professional.md) | 88 | 55 | 0 | 33 | 0 | 0 | 0 | 0 | 0 |
| **total** | **1657** | **1356** | **0** | **192** | **0** | **109** | **0** | **0** | **0** |

High-risk section: 0 high-risk rows, 0 cleared, 0 open. See `sme/00-high-risk.md`.

## Open rows (0; must be 0 at upload)

| file | ledger row | claim as printed | result |
|---|---|---|---|
