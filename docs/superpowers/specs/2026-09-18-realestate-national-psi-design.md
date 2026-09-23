# Design — National Real Estate License Exam Prep (PSI) · Book 1

**Date:** 2026-09-18
**Status:** DESIGN — Gate 0 RESOLVED 2026-09-18; ready for build approval
**Decision driver:** live amazon.com scan 2026-09-18 (see Market Evidence)

---

## 1. Why this niche

Chosen over ASVAB and US Citizenship after a live shelf scan on 2026-09-18.

| Niche | Results | Page-1 publishers | Price band | Verdict |
|---|---|---|---|---|
| ASVAB | 403 | For Dummies, Kaplan, Barron's, Mometrix (trade) | $23–30 | REJECT — brand wall, 2,000+ review moats |
| US Citizenship | 616 | 100% indie | $12–29 | HOLD — saturated clones; 100-vs-128 question churn makes it edition-volatile |
| **Real estate license** | 1,000+ | **100% indie** | **$28–30** | **SELECT** |

**The decisive signal — recency of ranking entrants.** On the real estate shelf,
`Christian Ploof — PSI National Real Estate Exam Prep Study Guide, 1440 practice questions`
published **2026-09-01** and ranks page 1 at 4.8*. `Mark Farrell` published 2026-06-24 and
also ranks. A shelf where a three-week-old book ranks is still open. On the ASVAB shelf,
page 1 is 2018–2025 titles with thousands of reviews.

**Market size.** ~250k–400k new US licensees/year vs ~3,000 CWI candidates/year — two orders
of magnitude above every niche currently in this catalog. See
[[project_kdp_catalog_live_state]] for why market size is the binding constraint.

**Segmentation multiplier is native to the exam.** Unlike our Part A/B/C split, this market is
*already* divided the way buyers divide themselves: one PSI **national** portion plus a
**state-specific** portion. That gives a national core plus per-state editions off one
manuscript — the structure decoded in [[project_competitor_playbook_mccabe]], applied to a
market 100x larger.

## 2. Product shape

- **Book 1 (this spec):** National/PSI portion — the shared core.
- **Books 2+ (later, same core):** Texas, Florida, California, Georgia state editions.
  California alone ~60k candidates/year.
- Trim 6x9, target 300–380pp, paperback **$28.99** (category cluster is $28–30;
  royalty ~$13–15/unit), Kindle $9.99 on the 70% band.
- New pen name (not Cole Brandt / Dean Whitaker / Ray Mercer — keep verticals separate).

## 3. Content architecture — VERIFIED WEIGHTINGS

Chapter sizing is NOT a guess. It follows PSI's published National Portion Content Outline,
extracted from a primary-source PSI candidate bulletin on 2026-09-18
(`proctor2.psionline.com/programs/Instructions/163.pdf`, Colorado edition).

**National portion = 80 scored questions.** Outline weightings:

| # | Topic | Weight | Items of 80 |
|---|---|---|---|
| 1 | **Contracts** | **19%** | ~15 |
| 2 | Agency | 13% | ~10 |
| 3 | Practice of Real Estate | 12% | ~10 |
| 4 | Property Ownership | 10% | ~8 |
| 5 | Financing | 9% | ~7 |
| 6 | Valuation | 8% | ~6 |
| 7 | Property Disclosures | 7% | ~6 |
| 8 | Transfer of Title | 6% | ~5 |
| 9 | Real Estate Calculations | 6% | ~5 |
| 10 | Land Use Controls | 5% | ~4 |
| 11 | Property Management | 5% | ~4 |

**CORRECTION to the first draft of this spec.** It called Real Estate Calculations "the
highest-yield chapter." That was wrong — calculations are **6%**. **Contracts at 19% is the
single largest topic**, more than three times calculations. Chapter length, item counts and
the marketing copy all follow this table, not intuition.

**Item target:** 1,000+ explained items + 4 timed full-length mock exams, allocated across
chapters in proportion to the weightings above. The ranking competitor advertises 1,440
questions; put the count in the subtitle per the long-tail title formula.

## 4. GATE 0 — RESOLVED 2026-09-18

Verified against the PSI candidate bulletin (primary source) plus psiexams.com.

| # | Fact | Status | Finding |
|---|---|---|---|
| 1 | National portion question count | **VERIFIED** | **80 scored questions** |
| 2 | Passing score | **STATE-VARIABLE** | Colorado = **60/80 correct (75%)**. Secondary sources report 56/80 (70%) elsewhere. **Never state a universal passing score** — write it as set by each state. |
| 3 | Salesperson vs broker | **STATE-VARIABLE** | Colorado has **no salesperson licence** — broker is entry level. Structure differs by state; do not assume a two-tier ladder. |
| 4 | Which states use PSI | **VERIFIED** | PSI holds **29 real-estate contracts**, incl. California, Colorado, Georgia, Illinois, New Jersey. **Texas and Florida use Pearson VUE, NOT PSI.** |
| 5 | National content outline weightings | **VERIFIED** | See table in §3. |
| 6 | Calculator policy | **VERIFIED — and it is a differentiator** | **Handheld calculators are PROHIBITED.** At a test centre you get **scratch paper and a pencil**; for **online remote proctored exams candidates are NOT allowed scratch paper at all.** |
| 7 | Retake policy / fees | **VERIFIED** | Portions may be passed on separate dates; a passing score on either portion **expires after 1 year**. Colorado fees: **$44.95 first sitting, $42.50 retake** (state-specific). |

### Design consequences

1. **Time limits and passing scores are state-variable** — the national core book must
   present them as "set by your state," with a lookup table, never as one number. Getting
   this wrong is the kind of factual defect that has cost rework before
   ([[project_asvab_book1]] — the "197 minutes" trap).
2. **The calculations chapter must teach paper-free method.** No calculator, and online
   candidates get no scratch paper. Every calculation taught needs a mental or
   minimal-writing route. No competitor scanned is addressing this — it is the book's
   sharpest differentiator and belongs on the back cover.
3. **Contracts (19%) gets the longest chapter and the largest item bank.**

### CORRECTED state-edition order

The original suggestion (Texas -> Florida -> California -> Georgia) was **wrong**: Texas and
Florida are Pearson VUE jurisdictions and cannot take a PSI-targeted state edition.

Corrected, PSI states only: **California -> Georgia -> Illinois -> New Jersey -> Colorado.**
California is both the largest PSI jurisdiction and a confirmed PSI client.

**Copyright-safe model:** reproduce NO PSI exam text and NO state statute text. Teach the
concept, cite the statute/section by number, write all items original. Same model as the
WeldPass/PressurePass lines.

## 5. Compliance constraints

- Never claim these are real exam questions.
- Never guarantee a pass, score, or licensure outcome.
- No implied PSI or state-commission endorsement.
- These bind the KDP listing and back-cover copy, not just the manuscript.
- Account is under elevated scrutiny ([[project_kdp_account_context]]) — quality bar is
  non-negotiable; see [[project_catalog_audit_defects]] for the defects that must not recur.

## 6. Build tooling

Reuse the existing pipeline: `generate_book.py` (with MANUSCRIPT_DIR_OVERRIDE set — see
[[feedback_build_tool_traps]]), `build_toc.py`, `compose_cover.py` for a live-text cover over
a text-free stock photo ([[feedback_kdp_cover_method]]). Do NOT use `format_cover.py`.
Render and LOOK at the cover; geometry checks miss unreadable covers
([[feedback_kbp_build_traps]]).

## 7. Open questions for the user

1. Pen name for the real estate line.
2. Confirm state-edition order (suggest: Texas -> Florida -> California -> Georgia by
   licensee volume).
