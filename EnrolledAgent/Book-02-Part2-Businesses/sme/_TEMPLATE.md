# SME ledger: <Chapter N, title> (manuscript/<NN-file>.md)

Copy this file to `sme/<NN-file>.md` (same name as the manuscript file) when
the chapter's source verification starts. One
row per `[VERIFY: …]` tag and per `<!-- FACT-CHECK: … -->` comment, in file
order (FACT-CHECK rows last). Then run `python3 tools/merge_sme.py`.

Rules (CONVENTIONS section 4):
- A row is cleared from a TIER-1 source cached in `tools/refcache/` (the
  Internal Revenue Code via Cornell LII, P.L. 119-21, Rev. Procs and Notices,
  final 2026 IRS publications, forms and instructions, irs.gov pages), or
  hedged in print, or the claim is cut. A 2026 DRAFT form or a prior-year
  publication clears only a rule that the statute or a final 2026 source
  confirms is unchanged; it never clears a 2026 dollar figure alone. A prep
  vendor, a paid tax service, a tax blog or Wikipedia **never** clears a row.
  EA2-2026 has NO SME (user, 2026-11-24): every row must close from a cached
  primary source, be hedged in print, or be cut.
- Every computed answer is re-run by `qa/calc_check.py` / `qa/answer_check.py`
  (the arithmetic is printed in the rationale); record the computation here.
- Quote at most 15 words of the source per row; give the refcache file and line.
- Never print a key letter in this file (CONVENTIONS section 10).
- `SME` and `ESCALATE` are OPEN codes. **Both must be 0 at upload.**

Result codes: **Y** supported as printed · **FIXED-CITE** tag corrected ·
**FETCHED-Y** supported by a newly cached primary source · **CHANGED** printed
wording corrected · **HEDGED** hedged in print (dated "for tax year 2026" / "check the current instructions" / "confirm in the current PSI bulletin"),
hedge text grepped in the publish PDF · **SME** open, no primary source
settles it yet · **ESCALATE** open, waiting on a controller ruling ·
**N/A** moot, the claim is not printed.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | NN-file.md:LINE | claim as printed, ≤15 words | refcache_file.txt l.N 'quote ≤15 words' (https://primary.url) | Y |  |
