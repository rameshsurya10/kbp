# KDP Listing — CodePass Book 2: ICC Fire Inspector II Exam Prep

## Title / Subtitle

- **Title:** ICC Fire Inspector II Exam Prep
- **Subtitle:** 2024 Edition — Exam 67 Scenario Evaluation, 450 Practice Questions & 2 Simulated Exams

## Author / Series / Format / Pricing

- **Author:** Marcus Vance
- **Series:** CodePass, Book 2
- **Trim:** 6 × 9 in · **517 pages** (publish edition, annotation tags stripped)
- **Price:** $39.99 paperback / $10.99 Kindle
- **References taught by location:** 2024 IFC, 2024 IBC, and IFSTA *Fire Inspection and Code Enforcement*, **9th edition**

## Book Description (HTML — paste into KDP description field)

```html
<h4>Fire Inspector I asks you to identify. Fire Inspector II asks you to judge.</h4>

<p>That single verb is the whole exam. ICC's own scope separates the two certifications by what the inspector is expected to do: Inspector I identifies a condition against a requirement. Inspector II <b>evaluates</b> — witnesses acceptance testing of fire protection systems, compares an approved plan against what was actually installed, and decides whether the deviation standing in front of them needs correction or is an acceptable field adjustment.</p>

<p>Most study material never makes that turn. It re-teaches Inspector I content and hopes the harder question never comes. <b>CodePass: ICC Fire Inspector II Exam Prep</b> is built the other way round: <b>every practice item in this book is a scenario with a defect in it.</b> A building, an installation, a set of field observations — and a judgment to make. Not one item can be answered by looking a number up.</p>

<h4>What's Inside</h4>
<ul>
<li><b>450 practice questions</b> — 350 domain practice items plus two full simulated exams, every one a scenario, all fully explained</li>
<li><b>2 timed simulated exams</b> — 50 questions each, 2 hours, open book: the real Exam 67 length and format, not a padded approximation</li>
<li><b>A flagship acceptance-testing chapter</b> — a repeatable <b>six-pass plan-vs-installed comparison procedure</b> you can run on any drawing set, plus a <b>four-question test</b> for deciding whether a deviation demands correction or is a defensible field adjustment</li>
<li><b>A calculation workshop</b> — occupant load, fire flow, and height and area limits worked step by step, each station closing with a <b>"Wrong paths"</b> breakdown of the specific miscalculations that produce the wrong answer</li>
<li><b>60 rapid-fire flashcards</b> — evaluation triggers and section locations, weighted to the exam's four domains (20% / 36% / 22% / 22%)</li>
<li><b>A 15-building practice case file</b> — one shared property portfolio you re-inspect chapter after chapter, the way a real jurisdiction's caseload actually behaves</li>
</ul>
<p><b>510 practice items in total</b>, in 517 pages.</p>

<h4>Coming from Book 1?</h4>
<p>CodePass Book 1 covers Exam 66 (Fire Inspector I). This is the sequel, and the two exams overlap heavily — most of Exam 67's sub-topics also appear on Exam 66. <b>This book does not re-teach that shared ground at identification depth.</b> It takes the same subject matter — egress, construction type, occupancies, regulated materials — and works it at evaluation depth: what a defective installation looks like in the field, what the acceptance test is supposed to demonstrate, and how to write the finding. If you passed Exam 66 with Book 1, start here rather than starting over.</p>

<h4>Exam 67 at a glance</h4>
<p>50 multiple-choice questions · 2 hours · open book · references the 2024 code edition. Confirm the current exam edition, question count, time limit, and passing score at iccsafe.org before you sit — ICC sets those, not this book.</p>
<p>ICC's exam catalog lists Fire Inspector I certification as a prerequisite for Fire Inspector II — confirm your current eligibility at iccsafe.org before you register.</p>

<h4>Who This Is For</h4>
<p>Fire inspectors advancing from Fire Inspector I, plus fire marshals, plans examiners, and code enforcement officers who already know where a provision lives and now have to decide whether the building complies.</p>

<p><i>This is an independent study aid. It is not affiliated with, endorsed by, or sponsored by the International Code Council (ICC) or IFSTA. It reproduces no code text and teaches by section location only. Always confirm the current exam edition and passing score at iccsafe.org before you sit for the exam.</i></p>
```

## SEO Keywords (7 phrases, ≤50 characters each)

Amazon already indexes every word in the title and subtitle, so none of these repeat
"ICC", "Fire Inspector II", "Exam 67", "2024", "practice questions", or "simulated exams" —
each slot buys a term the listing does not otherwise carry.

| # | Phrase | Chars | Term it adds |
|---|--------|-------|--------------|
| 1 | `fire code certification study guide` | 35 | "certification", "study guide" |
| 2 | `IFC IBC code enforcement test book` | 34 | the two code acronyms + "code enforcement" |
| 3 | `acceptance testing fire protection systems` | 42 | the flagship-chapter subject |
| 4 | `IFSTA fire inspection 9th edition prep` | 38 | the third reference + its edition |
| 5 | `fire marshal promotional exam study` | 35 | the promotional-exam buyer |
| 6 | `plans examiner and building inspector book` | 42 | adjacent certification titles |
| 7 | `fire prevention officer practice test` | 37 | the job title used outside the US fire service |

Plain list for pasting into the seven KDP keyword fields:

1. `fire code certification study guide`
2. `IFC IBC code enforcement test book`
3. `acceptance testing fire protection systems`
4. `IFSTA fire inspection 9th edition prep`
5. `fire marshal promotional exam study`
6. `plans examiner and building inspector book`
7. `fire prevention officer practice test`

**Demand note (checked 2026-08-25):** Amazon search volume for "fire inspector 2" / "fire inspector ii"
is essentially nil. Do **not** write listing copy that implies this is a popular search term. The traffic
model for this book is (a) the CodePass series page, reached from Book 1, and (b) the small number of
candidates searching specifically for Exam 67 material. The description above is written to convert
that reader, not to chase volume that isn't there.

## Suggested KDP Categories

1. Books > Engineering & Transportation > Engineering > Construction > Fire Science
2. Books > Test Preparation > Professional & Technical Licenses
3. Books > Engineering & Transportation > Engineering > Civil & Environmental > Fire Science

(Best-fit paths under KDP's Nonfiction browse categories; confirm the exact category codes are still
valid in KDP's category picker at upload time — KDP periodically renames and restructures these.)

## Before You Upload — Checklist

### ⚠️ BUILD WARNING — read before rebuilding anything

`generate_book.py` **defaults to `manuscript/`, which still contains `[VERIFY]` annotation tags.**
Building the default way produces a **519-page** PDF with every internal annotation tag printed in it.
That file must never be uploaded. A publish build MUST be run as:

```bash
MANUSCRIPT_DIR_OVERRIDE="$PWD/manuscript-publish" python3 generate_book.py
```

The shipped interior (**517 pages**) was built that way. If the interior is ever rebuilt, **re-check the
page count**, and if it moved, update `PAGE_COUNT` in `compose_cover.py` and re-run
`python3 compose_cover.py` — the spine width is derived from it. Do **not** run `format_cover.py`;
it does not exist in this book and must not be created. `compose_cover.py` is the entire cover pipeline.

### Files to upload

- [ ] **Paperback interior** → `output/CodePass-FireInspectorII-KDP.pdf` — confirm it is **517 pages** and contains no `[VERIFY]` text
- [ ] **Paperback cover** → `output/CodePass-FireInspectorII-Cover-Wrap-final.pdf` — 13.417 × 9.250 in wrap, spine 1.1643 in (349 px) at 517 pp
- [ ] **Kindle cover** → `output/CodePass-FireInspectorII-Cover-eBook-final.jpg` — 1600 × 2560
- [ ] **Kindle manuscript** → `output/CodePass-FireInspectorII-Kindle.epub` (or `output/CodePass-FireInspectorII-Kindle.docx`)

### Gates that must clear first

- [ ] **SME punchlists cleared** — `SME-PUNCHLIST.md` and `SME-PUNCHLIST-LOCATIONS.md` at the book root list outstanding items needing subject-matter-expert sign-off. Do not upload until they are resolved.
- [ ] **No passing score anywhere** in the listing, the cover, or the interior — ICC does not publish one. Every mention points the reader to iccsafe.org.
- [ ] **IFSTA reference is the 9th edition** in every location it appears — never the 8th.
- [ ] Series metadata set to **CodePass, Book 2**, matching Book 1's series name exactly so both appear on one series page.
- [ ] Category picker still offers equivalent paths to the three above; pick the closest match if renamed.
- [ ] Each of the seven keyword phrases is ≤50 characters in the actual KDP field.

## Standard Disclaimer (also printed in the book and on the back cover)

> This is an independent study aid. It is not affiliated with, endorsed by, or sponsored by the
> International Code Council (ICC) or IFSTA. It reproduces no code text, table, or figure, and teaches
> by section location and topic only. Confirm the current exam edition and passing score at iccsafe.org.
