# SME ledger: Front matter (manuscript/00-front-matter.md)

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
| 1 | 00-front-matter.md:49 | Ch1 covers 80 items, 105-minute limit, passing score 70, fee | _reference_only/finra_sie_content_outline_2025_10.txt l.51-53 '80 items' / '1 hour and 45 minutes'; finra_sie_exam_page.txt l.23-25 (https://www.finra.org/sites/default/files/2025-10/SIE_Content_Outline.pdf) | Y | high-risk #29, #30 |
| 2 | 00-front-matter.md:78 | Section 2 carries 33 of the 75 scored items | finra_sie_exam_page.txt l.87-89, l.98 '(2) Understanding Products and Their Risks 44% 33' / 'TOTAL 100% 75' (https://www.finra.org/registration-exams-ce/qualification-exams/securities-industry-essentials-exam) | Y |  |

FACT-CHECK comments in this file: none.

Verified 2026-10-22. Untagged counts also checked: l.52 practice-exam split 12/33/23/7 = exam page l.84-98; l.18/l.51 750 = 600 chapter + 2 x 75, 600 = CONVENTIONS §10 allocation sum. Disclaimer l.31 verbatim to EXAM-FACTS §8. Banned-claims grep (CONVENTIONS §3) clean.
