# sme/ — source-verification ledgers (EA1-2026)

Scaffolded 2026-11-17 (cloned from EPA608 Book 1). No rows yet: every ledger is
written by the task that drafts its manuscript file.

- `_TEMPLATE.md` — copy to `sme/<NN-file>.md` (same name as the manuscript
  file, 00-16 and 99) when that file's source verification starts; one row per
  `[VERIFY: …]` tag and per `<!-- FACT-CHECK: … -->` comment.
- `00-high-risk.md` — NOT created yet. The controller seeds it (section
  `## 1. High-risk seeded rows`, same row format) from EXAM-FACTS sections 3-7
  and `tools/refcache/KEY-FACTS-2026.md`: every 2026 dollar threshold and
  phase-out (brackets, standard deduction, senior/tips/overtime/car-loan
  deductions, SALT cap and phase-down, CTC/ACTC, EITC, education, care and
  adoption credits, AMT, kiddie tax, NIIT, SS wage base, retirement/HSA limits,
  gift/estate exclusions, QBI), the P.L. 119-21 effective years (2025-2028
  temporary deductions vs permanent changes), the terminated energy credits,
  the 1099-NEC $2,000 threshold, exam facts (PSI since March 1 2026; 100 Q = 85
  scored + 15 unscored; 200-800 scale, 500 passes; $317; never the old
  Prometric scale) and the TY2026 publish gate (EXAM-FACTS section 5). Until it
  exists `tools/merge_sme.py` counts zero high-risk rows.
- `SME-PUNCHLIST.md` (book root) is generated: edit ledgers, then run
  `python3 tools/merge_sme.py` (`--check` exits 1 when stale).

Open codes `SME` and `ESCALATE` must be 0 at upload.
