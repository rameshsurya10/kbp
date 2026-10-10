# R&D: what actually makes these books sell

Research date 2026-09-24. Evidence: KDP royalty statements (lifetime 18 Mar – 24
Sep), the Orders report, and live Amazon data pulled for 17 of the 23 titles.
Nothing here is assumed; every number was fetched.

---

## 1. The measurement that started it

For each title: overall Best Sellers Rank (Amazon assigns one only after a sale),
the category rank, review count, and whether the detail page carries A+ Content.

| Book | Overall BSR | Category rank | Reviews | A+ | Paperbacks sold |
|---|---|---|---|---|---|
| Mindful Drinking | 626,600 | Alcoholism Recovery #868 | 0 | **no** | 12 |
| PTCB | 1,264,073 | Pharmacy #373 | 0 | **no** | 4 |
| ICC Fire Inspector II | 1,108,916 | Firefighting & Prevention #309 | 0 | **no** | 1 |
| ICC Fire Inspector I | 1,816,793 | Firefighting & Prevention #477 | 0 | **no** | 2 |
| CDL School Bus | 2,000,365 | Driver's Education #869 | 0 | **no** | 8 |
| API 570 | 2,370,531 | Chemical Engineering #1,562 | 0 | **no** | 2 |
| CWI Part C | 2,988,561 | Metal Work #1,014 | 0 | **no** | 6 |
| CWI Part B | 3,084,163 | Testing Materials Eng #354 | 0 | **no** | 3 |
| CWI Part A | 3,978,311 | Metal Work #472 | 0 | **no** | 3 |
| CDL Passenger | 4,484,763 | Driver's Education #1,145 | 0 | **no** | 5 |
| CDL Air Brakes | 5,775,625 | Driver's Education #2,100 | 0 | **no** | 2 |
| Burrow & Bond | 5,808,250 | Rabbit Pet Care #322 | 0 | **no** | 2 |
| **ASVAB** | **none** | **none** | 0 | no | **0** |
| **API 510** | **none** | Industrial Manufacturing #2,350 | 0 | no | **0** |
| **API 653** | **none** | Industrial Quality Control #314 | 0 | no | **0** |
| **CWI Complete** | **none** | Industrial Quality Control #44 | 0 | no | **0** |
| **PSI Real Estate** | **none** | none | 0 | no | **0** (2 days old) |

## 2. Four findings

### Finding 1 — Not one book in the catalogue has A+ Content. All 17 checked: no.

A+ Content is the image-and-comparison-table block on a product page. It is free,
available on this account (the KDP Marketing page offers it), and Amazon's own
guidance puts the conversion lift in the 3–10% range. Every competitor beating us
on page 1 of the big categories uses it. **This is the largest untouched lever in
the account, and it costs nothing but work.**

### Finding 2 — Category depth predicts sales better than category prestige.

CWI Complete ranks **#44 in Industrial Quality Control** — the best category
placement in the catalogue — and has sold nothing. Meanwhile Mindful Drinking at
**#868 in Alcoholism Recovery** is the best seller.

The difference is that Alcoholism Recovery is a category real buyers browse;
Industrial Quality Control is a category almost nobody browses. Rank inside a
dead category buys nothing. Conversely CDL Air Brakes at **#2,100 in Driver's
Education** is too deep to be seen in a category that does have traffic.

**The target is a category specific enough that the book can reach roughly the
top 100, in a subject people actually browse.**

### Finding 3 — CORRECTED 2026-09-24: categories are NOT the problem.

My first pass claimed ten titles used only one of three category slots. That was
a measurement error - the regex captured only the first category per page. A
correct re-read shows **nearly every book already uses all three slots**:

- Mindful Drinking: Alcoholism Recovery, Personal Transformation Self-Help
- CDL School Bus / Air Brakes / Passenger: Driver's Education, Test Prep & Study Guides, Study Guides
- PTCB: Pharmacy, Pharmacies, Medical Test Preparation
- CWI A: Metal Work, Study Guides, Education Workbooks
- CWI B: Testing Materials Engineering, Materials Science, Test Prep
- CWI C: Metal Work, Test Prep, Education Workbooks
- ICC I: Firefighting & Prevention, Civil Service Test Guides, Test Flash Cards
- ICC II: Firefighting & Prevention, Professional Test Guides, Study Guides
- API 510 / 653 / CWI Complete: three each

**The only genuine gaps:** Burrow & Bond shows a single category (Rabbit Pet
Care), and ASVAB shows none at all because it has never sold - a book with no
sales displays no rank block, which is not the same as having no categories.

The category placement question that remains is qualitative, not structural:
CWI Complete's best rank (#44) is in Industrial Quality Control, a category with
little browse traffic, while Mindful Drinking's #868 in Alcoholism Recovery - a
category people actually browse - outsells it 12 to 0. Rank in a dead category
buys nothing. But there are no empty slots to fill, so this is a lower-value
lever than I first wrote.

### Finding 4 — "No overall BSR" is the cleanest possible failure signal.

Amazon assigns an overall rank at the first sale and never removes it. ASVAB and
PSI Real Estate have none — literally zero sales since launch. API 510, API 653
and CWI Complete carry a category rank from their Kindle editions but no overall
paperback rank, which matches the royalty data exactly (Kindles sell, paperbacks
never have).

This gives a free daily health check: **a live book with no overall BSR has never
sold a single copy, whatever else the dashboard suggests.**

---

## 3. What we already know does NOT work

- **Free promotion days.** Calm the Chaos gave away 65 copies, Everyday AI 40.
  Result: zero sales, zero reviews, zero pages read afterwards.
- **More books.** 23 launches, the same outcome each time.
- **Long-tail-only keywords.** Seven slots of invented phrases nobody types
  ("picat at home test version", "mawp joint efficiency formulas"). Fixed 24 Sep
  for five titles using Amazon's own autocomplete.
- **Premium pricing without proof.** Being the most expensive book on a page while
  carrying no reviews. Corrected on five titles.

---

## 4. The experiments, in priority order

### E1 — A+ Content on the three best sellers (free, ~1 day)
Mindful Drinking, CDL School Bus, CWI Part C. Build one reusable template:
what's inside, who it's for, a sample-question image, a comparison table across
the series. **Measure:** units per week for 3 weeks before vs after, same price,
no other change.
**Decision rule:** if any of the three shows a lift, roll out catalogue-wide.

### E2 — Category re-placement (free, ~2 hours)
For each title, find every category where competitors with similar sales sit in
the top 100, and fill all three slots. Specifically reconsider: CWI Complete
(out of Industrial Quality Control), Air Brakes (too deep in Driver's Education),
API 510 (Industrial Manufacturing is not where inspectors browse).
**Measure:** category rank movement and whether an unranked book acquires a BSR.

### E3 — First review acquisition (free, ongoing)
An honest review request page in the back of every book as it is re-uploaded —
already scheduled with tonight's seven re-uploads. **Measure:** first review
across the catalogue. This is the gate on everything else.

### E4 — Price elasticity (running)
API 510 and 653 at $34.99 (from $41.99/$39.99), ASVAB $34.99, CWI Complete
$44.99, PSI $34.99. **Measure at 30 days:** paperback units. This isolates price
because keywords changed on the same day — accept the confound, or stagger the
next round.

### E5 — The year-in-title question (needs a decision)
Every page-1 competitor in ASVAB, CWI and real estate carries "2026-2027" in the
title; three of our titles do not. KDP locks titles 72 hours after publication,
so this means republishing as a new edition — expensive, and worth testing on one
book only after E1–E3 report.

---

## 5. Task plan

1. Build the A+ Content template; apply to Mindful Drinking. Verify it renders.
2. Apply to School Bus and CWI Part C.
3. Categories: only Burrow & Bond needs slots filled (see corrected Finding 3).
   Everything else already uses all three - deprioritised.
4. Add the review-request page to each book as part of tonight's re-uploads.
5. Fix the last count overclaims: CWI Part A (4 short of 580), API 510 (5 short
   of 685), plus the cosmetic duplicates in CWI B, CWI Complete and Hazmat.
6. Set the 30-day measurement: BSR presence, units per title, first review.

**What success looks like at 30 days:** at least one review in the account, at
least one previously-unranked book carrying a BSR, and the API price test giving
a clear yes/no on paperback demand.
