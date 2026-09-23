# Catalog audit — 21 live books + CWI Complete
**Date:** 2026-09-07 · **Method:** every built `*-KDP.pdf` and its source manuscript,
checked against every defect class found during the CWI Complete build.

---

## Severity 1 — Live books that admit they are incomplete

### PTCB Exam Prep ($24.96 PB / $9.99 Kindle · 302pp · live since 2026-06-09)
**32 pieces of editorial scaffolding are printed in the customer's book.**

| Page | Printed text |
|---|---|
| 223 | "**v1 MVP note:** Test 2 sample set follows; full 90-Q expansion in v2 edition." |
| 232 | "[A11–A60 **to be drafted in v2 expansion**. Drill Kit A continues drug-class drilling.]" |
| 234 | "[B11–B60 **to be drafted in v2 expansion**…]" |
| 235 | A full page headed "**v1 MVP Notes for v2 Expansion**" — states the book contains 150 of a target 570 questions |
| 273 | "**v1 Question-Count Reconciliation**" — internal accounting table |
| 274 | "**Audit Log (2026-06-02 — spot-check pass)**" — internal QA log listing answer-key errors |
| 285 | "**[BUILD:** back matter, 3 pages. Pages 1–2 contain the score-band plans…]" |
| 289 | "**[BUILD:** this is the INSIDE BACK COVER of the book. The final printed page.]" |

Also: 130 stems vs 90 keys in `part-07-practice-tests.md`; headings promise
Tests 2–5 at 90 questions each and two 60-question Drill Kits.

**This is the single largest account risk in the catalog.** A customer reporting
"the book says it is incomplete" is a quality complaint on an account that already
carries the April AIMM strike.

### 4 CDL books — printed placeholder promising content that does not exist
Air Brakes · Passenger · Tanker · Doubles & Triples each print:
> "To reach them, scan the code below. **[QR CODE PLACEHOLDER — companion audio +
> flashcards, wired at production]**"

and promise "companion audio" twice. Hazmat and School Bus are clean.

---

## Severity 2 — Draft tags and answer leaks still live

| Book | `[VERIFY]` in print | On an A–D answer option |
|---|---|---|
| CWI Part B Practical | 98 | **16 answer leaks** |
| CDL Doubles & Triples | 29 | 0 |
| PTCB | 10 | 0 |
| ~~CWI Part C~~ | ~~891~~ → **0 FIXED 2026-09-07** | ~~255~~ → 0 |

Root cause: the older `generate_book.py` (WeldPass, CDL, PTCB) hardcodes
`manuscript/` with no `MANUSCRIPT_DIR_OVERRIDE`, so a publish build *cannot* read a
cleaned directory. ASVAB / CodePass / PressurePass have the override and are all clean.

---

## Severity 3 — Advertised question counts the book does not deliver

Unique = duplicates removed (byte-identical stems repeated inside the same book).

| Book | Advertised on Amazon | Unique delivered | Short by |
|---|---|---|---|
| **CDL Passenger** | 250+ **Original** Practice Questions | **208** | **42 (17%)** |
| **CDL School Bus** | 250+ **Original** Practice Questions | **242** | 8 |
| **CWI Part C** | 600 Practice Items | **587** (522 + 65 cards) | 13 |
| **API 570** | 685 Practice Questions | **677** | 8 |
| **CDL Air Brakes** | 300+ **Original** Practice Questions | **299** | 1 |
| API 510 | 685 Q + 60 Flashcards | 684 + 60 | 1 |
| CDL Hazmat | 350+ Original | 387 | ✓ ok |
| CDL Tanker / Doubles | 250+ | 274 | ✓ ok |
| CWI Part A | 580 | 495 + 85 cards = 580 | ✓ ok |
| CWI Part B | Nearly 500 | 437 + 60 = 497 | ✓ ok |
| ICC I / ICC II / API 653 / ASVAB | as stated | as stated | ✓ ok |

The word **"Original"** in the CDL subtitles makes the shortfall worse: Passenger
repeats 64 questions verbatim between its teaching chapters and its review drills.

---

## Severity 4 — No table of contents (10 books)

ADHD Advantage (533pp) · AI Money Moves (431pp) · ICC Fire Inspector I (463pp) ·
ICC Fire Inspector II (517pp) · API 510 (482pp) · API 570 (530pp) · API 653 (510pp) ·
CWI Part A (276pp) · CWI Part C (323pp) · Mindful Drinking (163pp)

A 500-page reference book with no contents page is hard to use and reads as unfinished.
CWI Complete now has one (`build_toc.py`, two-pass with real page numbers) — that tool
is reusable for every book above.

---

## Clean books (no defects found)

ASVAB · Burrow & Bond · Calm the Chaos · CDL Hazmat · CDL School Bus* · Mindful
Drinking* · ICC Fire Inspector I* · API 653* · CWI Part A* · CWI Complete
(*except the TOC / count issues noted above)

---

## Recommended order of work

1. **PTCB** — strip all 32 scaffolding artifacts; decide whether to finish Tests 2–5
   and the Drill Kits or retitle/rescope the book. Highest account risk.
2. **CWI Part B** — 98 tags incl. 16 answer leaks; clean source already exists.
3. **CDL Doubles** — 29 tags.
4. **4 CDL books** — remove the QR placeholder and the companion-audio promise.
5. **CDL Passenger subtitle** — 208 unique against a "250+" claim; either add ~42
   questions or change the subtitle.
6. **TOCs** — apply `build_toc.py` to the 10 books lacking one.
