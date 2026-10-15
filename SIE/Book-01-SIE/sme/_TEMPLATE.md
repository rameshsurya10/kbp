# SME ledger: <Chapter N, title> (manuscript/<NN-file>.md)

Copy this file to `sme/<NN-file>.md` (same name as the manuscript file) when
the chapter's source verification starts (Task 20, rolling from ~Nov 2). One
row per `[VERIFY: …]` tag and per `<!-- FACT-CHECK: … -->` comment, in file
order (FACT-CHECK rows last). Then run `python3 tools/merge_sme.py`.

Rules (CONVENTIONS section 4):
- **There is no hired SME.** A row is cleared from a PRIMARY source cached in
  `tools/refcache/` (FINRA, eCFR/SEC/Investor.gov, MSRB, IRS, and the extended
  primary list in CONVENTIONS section 4), or hedged in print, or the claim is
  cut. A secondary source (law firm, trade press, prep vendor, Wikipedia,
  Investopedia) **never** clears a row.
- Quote at most 15 words of the source per row; give the refcache file and line.
- Never print a key letter in this file (CONVENTIONS section 10).
- `SME` and `ESCALATE` are OPEN codes. **Both must be 0 at upload.**

Result codes: **Y** supported as printed · **FIXED-CITE** tag corrected ·
**FETCHED-Y** supported by a newly cached primary source · **CHANGED** printed
wording corrected · **HEDGED** hedged in print (dated / "check finra.org"),
hedge text grepped in the publish PDF · **SME** open, no primary source
settles it yet · **ESCALATE** open, waiting on a controller ruling ·
**N/A** moot, the claim is not printed.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | NN-file.md:LINE | claim as printed, ≤15 words | refcache_file.txt l.N 'quote ≤15 words' (https://primary.url) | Y |  |
