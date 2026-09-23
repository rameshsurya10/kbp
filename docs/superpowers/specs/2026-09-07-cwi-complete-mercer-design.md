# CWI Complete (Ray Mercer) — design

**Created:** 2026-09-07
**Pen name:** Ray Mercer (NEW — deliberately separate from Cole Brandt / WeldPass)
**Title (draft):** CWI Exam Study Guide 2026–2027 for Structural & Pipe Welders —
Parts A, B & C Complete · AWS D1.1 + API 1104 · 750 Practice Items · 3 Simulated Exams
**Price:** Paperback $49.99 · Kindle $10.99 · KDP Select
**Project dir:** `CWI-Complete/`

## Why this book exists

Competitor evidence (2026-09-07): a single bundled CWI guide covering Parts A, B & C at
~$40 earns ~$76/month. Our equivalent coverage is split across 3 books costing $107.97
combined, and earns ~$0. The split fragments the sale and reads as incomplete on a
search results page.

**Constraint that forces curation:** A+B+C = 1,468 items / 200,563 words ≈ 912 pages.
**KDP's hard limit for B&W paperback is 828 pages.** A straight merge cannot be printed.
So this is a curated, restructured book — not a bundle. That is also what makes a separate
pen name defensible rather than duplicate content.

## Source status (all clean as of 2026-09-07)

| Source | Dir | Items | Words | VERIFY tags |
|---|---|---|---|---|
| Part A Fundamentals | `Book-01-Fundamentals/manuscript` | 495 | 56,833 | 0 in body (17 in comments) |
| Part B Practical | `Book-02-Practical/manuscript-publish` | 438 | 73,429 | 0 |
| Part C CodeNav | `Book-03-CodeNav/manuscript-publish` | 535 | 70,301 | 0 |

## Curation principle

Keep what a candidate **cannot get free elsewhere**: worked calculations, code-navigation
drills, the find-the-clause method, specimen scenarios, the sample spec book, the practice
clause set. Trim commodity fundamentals that every competing book already covers well.

## Target composition — 750 items / ~550–620 pages

| From | Chapter | Src | Keep |
|---|---|---|---|
| A | Inspector's job | 20 | 15 |
| A | Welding processes | 30 | 18 |
| A | Metallurgy & heat | 30 | 18 |
| A | Joints & symbols | 30 | 25 |
| A | Discontinuities & defects | 30 | 25 |
| A | Destructive testing | 25 | 14 |
| A | NDT | 30 | 25 |
| A | WPS/PQR qualification | 25 | 25 |
| A | Documents & records | 15 | 10 |
| A | **Fabrication math (worked calcs)** | 25 | **25** |
| A | Safety | 15 | 10 |
| | **Part A subtotal** | 495 | **210** |
| B | Inspection tools | 30 | 22 |
| B | Reading replicas | 35 | 28 |
| B | Dimensional measurement | 35 | 28 |
| B | Working the spec | 25 | 22 |
| B | Report forms | 25 | 18 |
| B | **Specimen scenarios** | 80 | **55** |
| B | Traps & timing | 20 | 12 |
| B | **Sample spec book** (asset) | — | keep |
| | **Part B subtotal** | 438 | **185** |
| C | Code anatomy | 30 | 22 |
| C | Tab & index | 25 | 22 |
| C | Tables & figures | 30 | 22 |
| C | **Find-the-clause method** | 25 | **25** |
| C | Which-code decision | 15 | 12 |
| C | D1.1 structure map | 35 | 26 |
| C | D1.1 lookups & traps | 40 | 30 |
| C | **D1.1 nav drills** | 55 | **40** |
| C | API 1104 structure map | 30 | 22 |
| C | API 1104 lookups & traps | 35 | 26 |
| C | **API 1104 nav drills** | 50 | **38** |
| C | **Practice clause set** (asset) | — | keep |
| | **Part C subtotal** | 535 | **285** |
| | **Teaching total** | | **680** |
| NEW | 3 simulated exams | — | **70 ea → 210** *(assembled from the 518-item reserve pool: the 3 Part-A practice exams, 3 Part-B sim exams, 2 Part-C sim exams, 8 mixed-review sets — none used in teaching chapters above)* |
| | **BOOK TOTAL** | | **~890 items** |

Dropped entirely: all 8 mixed-review sets as standalone chapters (their items feed the
reserve pool instead), 3 rapid-fire drills (replaced by one consolidated drill).

## Distinctness from the WeldPass books (required — different pen name)

1. **Different structure** — organised by exam-day workflow, not Part A / Part B / Part C order
2. **Different item set** — 680 of 1,468 teaching items, recombined across parts
3. **Fresh simulated exams** — assembled from the reserve pool, no exam reused as-is
4. **All front/back matter rewritten** — new intro, new study plan, new author bio
5. **Own cover design language** — must not read as a WeldPass title
6. **No cross-references** between Ray Mercer and Cole Brandt anywhere

## Build

Copy `strip_verify.py` + the patched `generate_book.py` (with `MANUSCRIPT_DIR_OVERRIDE`)
from `Book-03-CodeNav/`. Set the item invariant to this book's real counts before first
publish build. Recompute `PAGE_COUNT` in `compose_cover.py` from the final interior.

## Open / gated

- [ ] Page count must be re-measured after first full build; if >780, cut a further ~40 items
- [ ] Cover concept not yet designed
- [ ] KDP listing copy + 7 keywords + 3 categories not yet written
