# KDP Listing — ASVAB Study Guide

Interior: 431 pages, 6x9, 800 practice items, with a full table of contents. Cover spine 0.9706 in.
Every claim below is checkable against the manuscript. Nothing here may state or imply that the
book contains real ASVAB questions, guarantee a score or enlistment outcome, or suggest any
Department of Defense endorsement.

---

## Title and subtitle

**Title:** ASVAB Study Guide

**Subtitle:** Complete Prep for All Ten Subtests — 800 Practice Questions with Detailed Explanations

Every phrase in that subtitle appears on the cover (COMPLETE PREP · ALL TEN SUBTESTS,
800 PRACTICE QUESTIONS, DETAILED EXPLANATIONS). KDP asks that the title match the
cover, and a subtitle naming things the cover never says invites a review.

**Author:** Dean Whitaker
**Series:** none. Do NOT enrol this title in a KDP series — it covers all ten
subtests, so there is no Book 2 to point at, and "Book 1 of an ordered series"
tells a buyer the coverage is partial when the selling point is that it is complete.

---

## Description (paste as HTML into KDP)

```html
<h2>Every math answer in this book is machine-checked.</h2>
<p>Not reviewed. Not proofread. <b>Checked by script.</b> All 343 stated computations in this
book were evaluated automatically and compared against the keyed answer, and every one of them
agrees. If a worked solution says 246 / 12 = 20.5, that arithmetic has been run.</p>
<p>Most study guides cannot tell you that. This one can, and it is the reason to trust the
800 questions that follow.</p>
<h2>The AFQT decides whether you can enlist. The other six subtests decide the job.</h2>
<p>The ASVAB is ten subtests. Four of them &mdash; Arithmetic Reasoning, Mathematics Knowledge,
Paragraph Comprehension and Word Knowledge &mdash; combine into the AFQT, the score that gates
eligibility. The remaining six shape which roles open to you afterwards. This book covers all
ten and deliberately weights its practice toward the four that decide whether you get in.</p>
<h2>What is inside</h2>
<ul>
<li><b>800 practice questions</b> &mdash; a 60-item diagnostic, 420 organised by subtest, and
two full 160-item practice tests.</li>
<li><b>Every wrong option explained.</b> Each distractor names the specific mistake that
produces it, so a wrong answer tells you which habit to fix.</li>
<li><b>All ten subtests</b> &mdash; verbal, mathematics, science and technical, and spatial
reasoning, each with its own teaching chapter before the drills.</li>
<li><b>Both test formats explained</b> &mdash; the adaptive computer version and the paper
form, with their real question counts, time limits and the differences that matter.</li>
<li><b>A 200-word vocabulary list and a formula card</b> for the last week before test day.</li>
</ul>
<h2>Written to be honest about what it is</h2>
<p>This is an independent, unofficial study aid. It is not affiliated with, endorsed by, or
sponsored by the U.S. Department of Defense or any branch of the Armed Forces, and it contains
no actual ASVAB questions &mdash; every item was written for this book. No study guide can
guarantee you a score.</p>
<p>The book also tells you where to find the free official practice the testing program itself
publishes, because you should use that too.</p>
```

Character count: run `wc -m` on the block before pasting. KDP's description limit is 4,000
characters including the HTML tags.

---

## 7 keywords

Amazon already indexes every word in the title and subtitle, so none of these repeat "ASVAB",
"study guide", "practice questions" or the subtest names that appear there.

| # | Keyword phrase | Chars |
|---|---|---|
| 1 | picat at home test version | 26 |
| 2 | armed forces vocational aptitude battery | 40 |
| 3 | meps military entrance processing station | 41 |
| 4 | afqt score and line scores explained | 36 |
| 5 | computer adaptive cat exam preparation | 38 |
| 6 | arithmetic reasoning word knowledge drills | 42 |
| 7 | mechanical comprehension electronics auto shop | 46 |

These replace an earlier set that was INVENTED PHRASING rather than search language —
"afqt score improvement workbook", "enlistment testing program review" and similar. Nobody
types those. Every phrase above is either a real term buyers search or a subtest name, and
every one is backed by content actually in the book, checked before use:
PiCAT 7 mentions, line scores 15, CAT-ASVAB 12, MEPS 4, Career Exploration Program 3.
"Retake" was considered and REJECTED — the book never covers retake policy (0 mentions),
so a retake keyword would pull in buyers the book does not serve.

---

## 3 categories

**Paperback**
1. Books › Education & Teaching › Test Preparation › Military
2. Books › Education & Teaching › Studying & Workbooks › Study Guides
3. Books › Education & Teaching › Schools & Teaching › Education Theory › Testing & Measurement

**Kindle** (the Kindle tree is a different taxonomy — do not reuse the paperback paths)
1. Kindle eBooks › Education & Teaching › Test Preparation › Military
2. Kindle eBooks › Education & Teaching › Studying & Workbooks › Study Guides
3. Kindle eBooks › Education & Teaching › Test Preparation › General

---

## Pricing

| | Price | Print cost | Royalty rate | Royalty per copy |
|---|---|---|---|---|
| Paperback | $46.99 | $6.17 | 60% | **$22.02** |
| Kindle | $9.99 | — | **70%** | **$6.99** |

Print cost = $1.00 + 431 x $0.012 = $6.17.

**Select the 70% royalty band for Kindle, not 35%.** At $9.99 that is $6.99 versus $3.50.
The 70% band requires the price to sit between $2.99 and $9.99 inclusive.

**Flag for your decision — the paperback price.** The spec set $46.99 on the basis that four
top titles hold that point, but that was written before the interior was measured and I have
not re-verified it against the current shelf. The ASVAB category is crowded with $20-$35
titles from Kaplan, Barron's, Trivium and Mometrix, and $46.99 sits above all of them. The
book is longer than most of them at 431 pages, which supports a premium, but not necessarily
that premium. Royalty at other points, same print cost:

| Price | Royalty |
|---|---|
| $46.99 | $22.02 |
| $39.99 | $17.82 |
| $34.99 | $14.82 |
| $29.99 | $11.82 |
| $24.99 | $8.82 |

Check three or four competing titles before committing. Dropping to $34.99 costs $7.20 a copy
and may well more than double the units.

---

## Upload checklist

**Paperback**
- [ ] Trim size **6 x 9 in**, white paper, black-and-white interior, **bleed: no**
- [ ] Interior: `output/ASVAB-StudyGuide-KDP.pdf` — 431 pages, 0 blank pages, TOC on p.4
- [ ] Cover: `output/ASVAB-StudyGuide-Cover-Wrap-final.pdf` — 3967 x 2775 px, 13.2233 x 9.25 in
- [ ] Confirm the previewer reports **431 pages**; if it differs, the spine is wrong — rerun
      `compose_cover.py` with the corrected `PAGE_COUNT` before proceeding
- [ ] Leave the bottom-right of the back cover clear — KDP overlays its own barcode there
- [ ] Price $46.99 (or your revised figure), 60% royalty, Expanded Distribution as you prefer

**Kindle**
- [ ] Interior: `output/ASVAB-StudyGuide-Kindle.epub`
- [ ] Cover: `output/ASVAB-StudyGuide-Cover-eBook-final.jpg` — 1600 x 2560 px
- [ ] Price $9.99 and **select the 70% royalty band**
- [ ] Use the Kindle category paths above, not the paperback ones

**Both**
- [ ] Description pasted as HTML, verified under 4,000 characters
- [ ] All 7 keyword slots filled
- [ ] Do not tick "This book contains actual exam questions" or any similar affirmation
