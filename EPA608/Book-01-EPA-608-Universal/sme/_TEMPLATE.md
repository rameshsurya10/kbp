# SME ledger: <Chapter N, title> (manuscript/<NN-file>.md)

Copy this file to `sme/<NN-file>.md` (same name as the manuscript file) when
the chapter's source verification starts. One
row per `[VERIFY: …]` tag and per `<!-- FACT-CHECK: … -->` comment, in file
order (FACT-CHECK rows last). Then run `python3 tools/merge_sme.py`.

Rules (CONVENTIONS section 4):
- A row is cleared from a TIER-1 source cached in `tools/refcache/` (40 CFR
  Part 82 Subpart F and Part 84 Subpart C on Cornell LII, 42 U.S.C. Title VI,
  EPA Section 608 / HFC / SNAP / ozone pages, OSHA and DOT regulation text), or
  hedged in print, or the claim is cut. ASHRAE 15/34, AHRI 700 and UL
  60335-2-40 are named only and never clear a value on their own. A prep
  vendor, a certifying program's study material, a trade blog or Wikipedia
  **never** clears a row. A recommended SME pass by a certified HVAC/R
  technician (user decision pending) reviews the HIGH-RISK rows.
- Quote at most 15 words of the source per row; give the refcache file and line.
- Never print a key letter in this file (CONVENTIONS section 10).
- `SME` and `ESCALATE` are OPEN codes. **Both must be 0 at upload.**

Result codes: **Y** supported as printed · **FIXED-CITE** tag corrected ·
**FETCHED-Y** supported by a newly cached primary source · **CHANGED** printed
wording corrected · **HEDGED** hedged in print (dated "as of" the cached regulation / "confirm with your certifying program" / "follow the manufacturer's instructions"),
hedge text grepped in the publish PDF · **SME** open, no primary source
settles it yet · **ESCALATE** open, waiting on a controller ruling ·
**N/A** moot, the claim is not printed.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | NN-file.md:LINE | claim as printed, ≤15 words | refcache_file.txt l.N 'quote ≤15 words' (https://primary.url) | Y |  |
