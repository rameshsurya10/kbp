# SME ledger: <Chapter N, title> (manuscript/<NN-file>.md)

Copy this file to `sme/<NN-file>.md` (same name as the manuscript file) when
the chapter's source verification starts. One
row per `[VERIFY: …]` tag and per `<!-- FACT-CHECK: … -->` comment, in file
order (FACT-CHECK rows last). Then run `python3 tools/merge_sme.py`.

Rules (CONVENTIONS section 4):
- A row is cleared from a TIER-1 source cached in `tools/refcache/` (CDC,
  OSHA/eCFR, CMS, HHS, FDA, DEA via eCFR, NIH/NLM/MedlinePlus, NHA for exam
  facts; CONVENTIONS section 4), from a TIER-2 professional body with the
  attribution printed, or hedged in print, or the claim is cut. A prep vendor,
  consumer-health site, nursing blog or Wikipedia **never** clears a row. An
  advised clinical SME pass (user decision pending) reviews the HIGH-RISK rows.
- Quote at most 15 words of the source per row; give the refcache file and line.
- Never print a key letter in this file (CONVENTIONS section 10).
- `SME` and `ESCALATE` are OPEN codes. **Both must be 0 at upload.**

Result codes: **Y** supported as printed · **FIXED-CITE** tag corrected ·
**FETCHED-Y** supported by a newly cached primary source · **CHANGED** printed
wording corrected · **HEDGED** hedged in print (dated / "per your facility" / "check nhanow.com"),
hedge text grepped in the publish PDF · **SME** open, no primary source
settles it yet · **ESCALATE** open, waiting on a controller ruling ·
**N/A** moot, the claim is not printed.

| # | file:line | claim | primary URL → passage | result | note |
|---|---|---|---|---|---|
| 1 | NN-file.md:LINE | claim as printed, ≤15 words | refcache_file.txt l.N 'quote ≤15 words' (https://primary.url) | Y |  |
