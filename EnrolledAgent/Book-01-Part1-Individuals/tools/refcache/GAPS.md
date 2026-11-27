# Refcache gaps (EA Part 1, TY2026), 2026-11-17

Built by `tools/fetch_refcache.py` (honest User-Agent
`kbp-refcache/1.0 (study-guide source cache; honest client)`, plain curl, no
browser impersonation, no alternate headers, no mirrors). **119 index rows:
118 cached, 1 blocked.** Row IDs are stable (`index.json` `id`). Three Gate-0
files (R001-R003) were copied from the book-root `refcache/`, not refetched.

Host notes:
- **uscode.house.gov** was in a "temporary format" on 2026-11-17 and returned
  HTTP 404 for every section view (not a block). IRC text therefore comes from
  the **Cornell LII mirror** of the OLRC text (`usc26_*`), which already carries
  the P.L. 119-21 amendments (§224, §225, §530A, §163(h)(4), §164(b)(7) exist).
- **Statute text of P.L. 119-21** is cached whole from govinfo (`pl119_21`, R084).

## Blocked or not cached

| ID | Wanted | Why not | What covers it instead |
|---|---|---|---|
| R095 | SSA, Contribution and Benefit Base (2026 Social Security wage base) | HTTP 403 from ssa.gov (not retried another way) | `p505` (R104, 2026 FINAL) states the 2026 limit **$184,500** ("The annual limit is $184,500 in 2026", and worksheet line 5). Cite `p505` |

## Cached, but NOT a 2026 source (read the label before citing)

| ID | File | Problem | Rule |
|---|---|---|---|
| R113 | `i1040gi_2025_draft` | The irs-dft "draft" Form 1040 instructions were still the **TY2025** edition (dated Feb 25 2026) on 2026-11-17 | Never cite for a 2026 number. The 2026 instructions are a GAP until posted |
| R114 | `i1040sca_2025_draft` | Schedule A instructions draft is **TY2025** | Same. 2026 SALT numbers come from §164(b)(7) (R044) and the 2026 Schedule A draft (R112) |
| R111 | `f1040s1a_2026_draft` | Tax year not legible in the PDF text layer (large-font year is a graphic) | Its dollar figures match §§224, 225, 163(h)(4), 151(d)(5)(C) for 2026; cite the statute, use the form for line mechanics only |
| R096-R103, R105-R108, R116, R117 | Pub 17, 501, 596, 970, 590-A, 590-B, 969, 525 (final), 523, 550, 559, 555; Schedule 1-A (2025); 1040 instructions (2025) | **PRIOR-YEAR (2025, Pub 555 Rev. 12-2024)** editions; 2026 editions not posted | Use only for rules OBBBA did not change; never for a dollar figure, threshold or phase-out |
| R109, R110, R112, R115 | Pub 525 (2026), Form 1040 (2026), Schedule A (2026), Form 2441 instructions (2026) | **DRAFT — not for filing** | May confirm a statutory figure; status DRAFT-FORM until final. Re-fetch from irs-pdf when final (Dec 2026–Feb 2027) |
| R118 | `cfr31_1010_306` | (c) still says FBAR due **June 30**; the statute (P.L. 114-41) moved it to April 15 with an automatic extension to Oct 15 | Due date comes from `irs_fbar_compare` (R094: "Received by April 15 (6-month automatic extension to Oct 15)"); the $10,000 threshold from either |

## 2026 values still NOT final or NOT cached (do not key)

| Item | Status | Where it will come from |
|---|---|---|
| 2026 Form 1040 instructions, 2026 Schedule A/1-A instructions, 2026 Form 8812, 8863, 6251, 8959, 8960, 709, 706 instructions | not posted (only TY2025 drafts at irs-dft) | irs.gov/pub/irs-dft then irs-pdf, Dec 2026–Feb 2027 |
| 2026 EITC tables (full lookup table) | not posted | 2026 Form 1040 instructions. The parameters (max credit, phase-out points) ARE final in Rev. Proc. 2025-32 §4.06 |
| §68 "2/37" limit: the dollar figure at which the 37 % bracket begins is final (Rev. Proc. §4.01), but the IRS worksheet is not posted | mechanics from statute only (R024) | 2026 Schedule A instructions |
| Enhanced premium tax credit (ARPA/IRA) after 2025 | **UNVERIFIED** — no 2026 extension found; §36B(f)(2)(B) repayment cap removal IS final (Rev. Proc. §2.04) | 2026 Form 8962 instructions |
| §25D carryforward of unused credit into 2026 | statute ends the credit for expenditures after Dec 31 2025 (R012); carryforward mechanics not in a 2026 form yet | 2026 Form 5695 instructions |
| 1099-K threshold wording for 2026 forms | Pub 6079 (R003) line 1.3 states the 200 / $20,000 rule (OBBBA §70432); no 2026 1099-K instructions cached | 2026 General Instructions for Certain Information Returns |
| 2027–28 SEE window, tax-year sentence, Part 1 outline | not published (EXAM-FACTS §5) | PSI bulletin (R001 is the 2026–27 edition) |
| 2026 Social Security wage base from SSA | R095 blocked | `p505` (R104) covers it |
