# sme/ — source-verification ledgers (CRCST Book 1)

Scaffolded 2026-11-03. No rows yet: every ledger is written by the task that
drafts its manuscript file.

- `_TEMPLATE.md` — copy to `sme/<NN-file>.md` (same name as the manuscript
  file, 00-16 and 99) when that file's source verification starts; one row per
  `[VERIFY: …]` tag and per `<!-- FACT-CHECK: … -->` comment.
- `00-high-risk.md` — NOT created yet. The controller seeds it (section
  `## 1. High-risk seeded rows`, same row format) from EXAM-FACTS sections 3-10
  and the CONVENTIONS section 9 currency list: sterilization temperatures and
  exposure times, Bowie-Dick/DART and biological-indicator frequencies,
  environmental ranges, storage clearances, event-related shelf life, OSHA
  eyewash/EO values, exam facts (150/125/25, 3 hours, no passing percentage,
  $140 fee dated January 2026, 400 hours, renewal 12 CE / $50). Until it exists
  `tools/merge_sme.py` counts zero high-risk rows.
- `SME-PUNCHLIST.md` (book root) is generated: edit ledgers, then run
  `python3 tools/merge_sme.py` (`--check` exits 1 when stale).

Open codes `SME` and `ESCALATE` must be 0 at upload.
