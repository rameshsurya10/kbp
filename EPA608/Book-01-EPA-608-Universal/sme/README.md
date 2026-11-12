# sme/ — source-verification ledgers (EPA608 Book 1)

Scaffolded 2026-11-12. No rows yet: every ledger is written by the task that
drafts its manuscript file.

- `_TEMPLATE.md` — copy to `sme/<NN-file>.md` (same name as the manuscript
  file, 00-14 and 99) when that file's source verification starts; one row per
  `[VERIFY: …]` tag and per `<!-- FACT-CHECK: … -->` comment.
- `00-high-risk.md` — NOT created yet. The controller seeds it (section
  `## 1. High-risk seeded rows`, same row format) from EXAM-FACTS sections 3-7
  and tools/refcache/KEY-FACTS.md: leak-rate thresholds and which rule applies
  (40 CFR 82.157 = class I/II, 50 lb; 40 CFR 84.106 = HFC / GWP > 53, 15 lb,
  from Jan 1 2026), repair and verification-test days, inspection frequencies,
  the Table 1 evacuation levels (82.156), small-appliance recovery percentages,
  the 200-lb and 15-lb thresholds, Nov 15 1993 equipment dates, phaseout dates,
  the CAA civil-penalty figure (40 CFR 19.4, inflation-adjusted), recordkeeping
  years, the sales-restriction scope, exam facts (25/25/25/25, 70 percent,
  84 percent mail-in Type I, no time limit) and the 2027 question-bank change
  (SECONDARY: "reported by the certifying organizations"). Until it exists
  `tools/merge_sme.py` counts zero high-risk rows.
- `SME-PUNCHLIST.md` (book root) is generated: edit ledgers, then run
  `python3 tools/merge_sme.py` (`--check` exits 1 when stale).

Open codes `SME` and `ESCALATE` must be 0 at upload.
