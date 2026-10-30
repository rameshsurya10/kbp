# KDP Listing: SIE Exam Study Guide 2027 (SIE Book 1)

Written 2026-10-22 under plan Task 24, Steps 1-2. No field below has been typed into KDP yet; Step 3 is the user's read-through, About-the-author text included.

**Where title, subtitle and author live:** `generate_book.py` lines 49-54 (`TITLE`, `SUBTITLE`, `AUTHOR`) is the master copy. The cover script `compose_cover.py` repeats `SUBTITLE` word for word and page 1 of `output/SIE2027-KDP.pdf` prints it. Any wording change has to land in all three places, followed by a fresh run of `qa/listing_consistency.py` (Step 2).

Built interior, measured 2026-10-22: **328 pages** (`pdfinfo`), 612 × 792 pt, which is 8.5 × 11 in. `PAGE_COUNT` in `generate_book.py` and `compose_cover.py` is 328, and the final cover (style B) was built at that count on 2026-10-22 13:54.

---

## Book details (KDP fields)

| Field | Enter |
|---|---|
| Language | English |
| Title | `SIE Exam Study Guide 2027` |
| Subtitle | `750 Practice Questions, 2 Full-Length Practice Exams and Plain-English Review for the Securities Industry Essentials Exam` |
| Series | none. Elliot Mayfield's other book (PSI real estate) covers a different exam, so there is no series to join. |
| Edition number | blank. The year sits in the title; there is no edition statement inside. |
| Author | `Elliot` in the first-name box, `Mayfield` in the last-name box |
| Other contributors (editor, illustrator) | none |
| Publisher | leave empty (the product page then shows "Independently published") |
| Primary marketplace | Amazon.com |

The title is 25 characters and the subtitle is 121. KDP allows 200 for title plus subtitle combined (25 + 121 = 146). Neither field has a dollar figure, a superlative or the ® symbol.

---

## Description

Paste unformatted. **2,918 characters** by Python `len()` including line breaks, against KDP's 4,000 limit. **Zero `<` or `>`** appear, because KDP's editor treats bracketed text as an unsupported HTML tag and entity-escaping is undone on save; Reg BI therefore reads "SEC Rule 15l-1". It has **no dollar sign**: the account posture bars dollar figures from the description, so the gift limit is named by its rule and date instead of its amount (see the note under the evidence table). Every count is checked against the book in Step 2.

```
Prepare for the Securities Industry Essentials (SIE) exam with a study guide that follows FINRA's published content outline (October 2025). Every teaching heading carries the outline code it covers, so you can match each page to the outline line by line, and the chapter questions are weighted the way the scored exam is weighted.

Chapter 1 walks through the test itself: the 80 items you will see (75 scored plus 5 unscored pretest items), the 105-minute limit, what the scaled passing score of 70 means, who can sit for it, and the retake waiting periods. Chapters 2 through 17 then teach the four sections of the outline in order, in plain language, from the regulators and market participants to equity, debt and municipal securities, options, packaged products, accounts, trading and settlement, and registration and conduct rules.

What you get:

- 750 practice questions, every one printed in the book
- 600 chapter questions: 96 on capital markets, 264 on products and their risks, 186 on trading, customer accounts and prohibited activities, and 54 on the regulatory framework
- 2 full-length practice exams of 75 questions each, split 12, 33, 23 and 7 across the four sections, the same split as the scored exam
- An explanation for every answer, with a "Why not the others" note on each wrong choice
- Answer keys on a fresh page after each chapter and after each practice exam, so the key never faces the questions
- 10 original diagrams, including the regulator map, the price-yield seesaw, option profit and loss at expiration, and dividend dates under T+1
- Section-by-section score worksheets for both practice exams, a page of numbers to know, a formula sheet, a 180-term glossary and an index of the rule numbers the outline names
- Three study plans: six weeks, three weeks and ten days

Current to the rules in force as this edition went to press: T+1 settlement, the raised gift limit under FINRA Rule 3220 (effective March 30, 2026), the 80-item exam format, Regulation Best Interest (SEC Rule 15l-1) and Form CRS, and the shorter retake waiting periods FINRA has scheduled to start on January 19, 2027. Where a rule was in the middle of a change, the book prints the date it was checked and tells you where to confirm it.

You need no app, login or web link to use it: the book has no QR codes, access codes, downloadable extras or sign-up forms.

Who it is for: career changers, college students, new broker-dealer hires and repeat test-takers. This is an independent study aid for exam preparation only, and it does not provide investment, legal or tax advice.

SIE, Securities Industry Essentials and FINRA are registered trademarks of the Financial Industry Regulatory Authority, Inc. (FINRA), which is not affiliated with, and does not sponsor or endorse, this book. All 750 questions are original to this book, and none comes from the SIE itself. How you score depends on how you prepare.
```

### Evidence for each claim

All checked on 2026-10-22 against `manuscript-publish/` and `output/SIE2027-KDP.pdf`.

| Claim in the description | Where it is true in the book |
|---|---|
| Follows FINRA's published content outline (October 2025) | Copyright page, verbatim: "Follows FINRA's published content outline (October 2025)." Source file `SIE_Content_Outline_2025-10.txt`. |
| Outline code on every teaching heading | Front matter "How to use this book": "Each chapter's headings carry the outline code they cover, such as (2.1.3)". `qa/outline_coverage.py`. |
| Chapter questions weighted like the scored exam | `qa/section_mix.py` allocation 96/264/186/54 = outline weights 16/44/31/9 % of 600 |
| 80 items (75 + 5 pretest), 105 minutes, scaled 70, eligibility, retake periods | Ch 1 table (lines 25-29), "What '70' means" (#ch01-scaled-score), "If you need a retake" (#ch01-retakes) |
| Chapters 2-17 teach the four sections in order | Contents; `qa/section_mix.py`: 02-04 = s1, 05-11 = s2, 12-16 = s3, 17 = s4 |
| 750 questions, all printed | `strip_verify.py --check-only`: stems 750, keys 750. Copyright page: "Every question is printed in this book: no downloads, links or sign-ups." PDF stem count 750 (Step 2). |
| 600 = 96 / 264 / 186 / 54 | `python3 qa/section_mix.py manuscript-publish --strict`: "s1 96/96 s2 264/264 s3 186/186 s4 54/54", RESULT PASS |
| 2 × 75, split 12 / 33 / 23 / 7 | Same run: both exams "s1 12/12 s2 33/33 s3 23/23 s4 7/7"; exam headings "(75 questions, 105 minutes)" |
| Explanation for every answer, "Why not the others" | 750 answer lines `**Qn: X**`; "Why not the others" appears 751 times (750 answers + 1 front-matter mention) |
| Keys on a fresh page | Front matter: "Every chapter ends with its answers on a fresh page"; exam intros: answers "start on a new page right after Q75" |
| 10 original diagrams, the four named | Figure Credits: F1 regulator map, F5 price-yield seesaw, F7 option P&L at expiration, F8 dividend dates under T+1; 10 rows, all "Original illustration by the author". DOCX media count 10. |
| Worksheets, numbers to know, formula sheet, 180-term glossary, rule-number index | Back-matter headings: Scoring Your Practice Exams, Numbers to Know, Formula Sheet, Glossary (180 bold entry terms), Rule Number Index |
| Three study plans | Front matter "Study plans": Six weeks; Three weeks; Ten days |
| T+1; Rule 3220 gift limit effective March 30, 2026; Reg BI (Rule 15l-1) and Form CRS; January 19, 2027 retake change | Ch 12 and F8 (T+1); Ch 16 "The gift limit" ("rose from $100 to $300 on March 30, 2026"); Ch 15 (Regulation Best Interest, SEC Rule 15l-1, line 254; Form CRS 11 mentions); Ch 1 retake box (Regulatory Notice 26-18) |
| Dated notes on changing rules | Front matter "Dates and changing rules"; copyright page "Where a figure was in the middle of a change ... gives the date" |
| No phone, account, QR, downloads | Copyright page: "no downloads, links or sign-ups" |
| Not investment, legal or tax advice | Copyright page, same sentence |
| Trademark paragraph | The front-matter disclaimer (EXAM-FACTS §8) with the ® marks removed, as on the Phlebotomy listing's approach of keeping ® out of metadata |

**Gift-limit wording (for the user):** the brief asked for "the $300 gift limit" in the description. The account posture (memory `project_kdp_account_context`, rule 3) bars dollar figures in the description, so the text says "the raised gift limit under FINRA Rule 3220 (effective March 30, 2026)". The amount is printed in Chapter 16. If you want the figure in the listing, the lowest-risk form is "the 300-dollar gift limit"; this file does not use it.

**Left out on purpose:** real or actual exam questions; anything official, approved or aligned; a pass guarantee or pass rate; any percent equivalent of the scaled 70; the exam fee; any FINRA endorsement; any SME-reviewed or expert-reviewed claim (no outside SME pass has been done); superlatives; competitor names (Kaplan, Achievable, "for Dummies"); the Series 7 as a selling point (the book is not Series 7 prep).

---

## Keywords (7 boxes)

**Rule applied:** no keyword repeats any word of the title **or** subtitle (account posture, memory `project_kdp_account_context` rule 1). Excluded words: sie, exam(s), study, guide, 2027, practice, questions, full-length, plain-english, review, securities, industry, essentials. The title and subtitle already index the book for those words.

**Source.** amazon.com search-box autocomplete, queried read-only on **2026-10-22**: `https://completion.amazon.com/api/2017/suggestions?mid=ATVPDKIKX0DER&alias=aps&prefix=<query>`. About 75 prefixes were tried. The endpoint answered every request with up to 10 suggestions.

| # | Keyword (box text) | Chars | Prefix typed → suggestions that support it (2026-10-22) |
|---|---|---|---|
| 1 | `finra licensing test book` | 25 | "finra" → *finra sie book*, *finra sie exam prep*; "finra sie t" → *finra sie test books* |
| 2 | `stock broker license test book` | 30 | "broker license" → *broker license test book*; "stock broker" → *stock broker books* |
| 3 | `finance career books financial advisor` | 38 | "finance career" → *finance career books*; "financial advisor book" → *financial advisor books* |
| 4 | `capital markets broker dealer book` | 34 | "capital markets" → *capital markets book*; "broker dealer" → *broker dealer* |
| 5 | `municipal bonds book mutual funds options` | 41 | "municipal bonds" → *municipal bonds book*; "mutual funds book" → *mutual funds books* |
| 6 | `anti money laundering books finra rules` | 39 | "anti money laundering book" → *anti money laundering books*; "finra" → *finra* |
| 7 | `stock brokerage book registered representative` | 46 | "stock broker" → *stock brokerage book*; "brokerage b" → *brokerage book*. "registered representative" returned no suggestion; it is the role title the exam leads to (Ch 1, line 91). |

Every phrase describes something the book contains: FINRA licensing-exam prep, broker-dealer and capital-markets structure (Ch 2-3), municipal bonds (Ch 7), options (Ch 8), mutual funds (Ch 9), anti-money laundering (Ch 14) and FINRA conduct rules (Ch 15-17).

**[VERIFY market — user runs Kaadugal Spy]:** autocomplete shows that people type these words, not how many buy. Run the Kaadugal Spy demand check on amazon.com (not .in) for each phrase before upload. Keywords 5 and 6 are topic terms that could also draw readers who want a general investing book; drop them first if Kaadugal shows weak demand.

**Suggestions seen and rejected:**
- **Title or subtitle words.** The strongest terms (*sie exam prep*, *sie study guide*, *securities industry essentials exam study guide*, *sie practice exams*, *securities license exam manual*) all repeat title or subtitle words.
- **Years.** *sie exam prep 2026-2027*, *sie exam prep 2027-2028*, *sie study guide 2026*, *finra sie exam prep 2026 2027*.
- **Competitor brands and titles.** *sie exam prep kaplan*, *finra sie exam prep achievable*, *sie exam for dummies*, *sie book for dummies*, *sie practice 500 questions* (a competitor's count), and *test prep books* (the name of a publisher).
- **Other exams.** *finra series 7*, *series 7 prep book*, *series 7 test prep*, *finra series 63/65*, *finra series 9 and 10 study guide*. The book is not prep for those exams; putting them in metadata would mislead.
- **Formats the book is not.** *sie exam flash cards*, *sie exam prep book audiobooks*, *sie study audio book*, *sie study notebook*, *series 7 cheat sheet*.
- **Merchandise and noise.** *stock broker costume*, *stock broker gifts*, *stock market license plate*, *finance license plate frame*, and the Spanish *fibra* completions that "finra e/p/t/l/r" returned.
- **No suggestion at all.** *finra test prep*, *finra license*, *securities licensing*, *stockbroker license*, *financial advisor license*, *regulation best interest*, *broker dealer regulation*, *wall street career*, *licensing exam*.

---

## Categories (3 per format, pending the KDP picker)

Proposed paths only; the browse picker is behind the user's KDP login, so none has been seen live. The plan's two choices lead each list. **Every line is "to confirm in KDP picker"**: at upload, take the nearest leaf that really exists and write the chosen path back into this section. Picker wording differs between the print and Kindle sides (TEAS and HESI lesson).

**Paperback:**
1. **Books › Business & Money › Investing › Securities** (plan). The SIE is the entry exam for the securities industry. *To confirm in KDP picker.*
2. **Books › Test Preparation › Professional** (plan; may appear as "Professional Certification" or "Professional Licensing"). *To confirm in KDP picker.*
3. **Books › Business & Money › Finance › Financial Services** (or "Business & Money › Careers › Financial Services" if offered). *To confirm in KDP picker.*

**Kindle:**
1. **Kindle eBooks › Business & Money › Investing › Securities.** *To confirm in KDP picker.*
2. **Kindle eBooks › Education & Teaching › Test Preparation › Professional** (Kindle path wording may differ). *To confirm in KDP picker.*
3. **Kindle eBooks › Business & Money › Finance** (closest financial-services or careers leaf). *To confirm in KDP picker.*

Do not choose a Real Estate path (that is the PSI book) or a personal-finance/how-to-invest path. This book is licensing-exam prep, not investment advice.

---

## Pricing and rights

| Item | Setting |
|---|---|
| Paperback list price (US) | **$34.99** |
| Paperback print cost | B&W, white paper, 8.5 × 11, 328 pp: 1.00 + 0.017 × 328 = 1.00 + 5.576 = **$6.58** |
| Paperback royalty (60%) | 0.60 × 34.99 − 6.576 = 20.994 − 6.576 = **$14.42** per copy. Confirm in KDP's calculator (B&W, 8.5 × 11, white); it may differ by a cent. |
| Expanded Distribution | **ON — user decision 2026-10-22.** At 40% it pays 0.40 × 34.99 − 6.576 = 13.996 − 6.576 = **$7.42** a copy (the plan's ≈ $6.20 assumed 400 pages). Phlebotomy shipped with it OFF (for color-print cost reasons that do not apply to a B&W book). |
| Other paperback marketplaces | KDP's automatic conversion from the US price (user may override). Australia stays in: the AU exclusion on Phlebotomy was a color-print limit. |
| Kindle list price | **$12.99** |
| Kindle royalty plan | **70%**. Royalty = 12.99 × 0.70 = 9.09 less a delivery fee set by the converted file size (DOCX 1.6 MB), so about $8.80-$8.95; KDP's page has the exact figure. Should 70% not be available at $12.99, halt and check with the user rather than changing the price. |
| KDP Select | **Yes, enroll** |
| Territories | Worldwide |
| Publishing rights | Copyright held by the author (own work) |

Plan budget was $13.19 royalty at 400 pp; the built book is 328 pp, so the royalty is higher, at $14.42.

---

## Paperback content settings

- ISBN: free KDP ISBN
- Ink: **Black & white**. Paper: **white**.
- Trim size: **8.5 × 11 in**
- Bleed setting: **No bleed**
- Cover finish: **Glossy** suits the saturated charcoal/electric-blue cover B (PSI RE used matte); user's call
- Manuscript: `output/SIE2027-KDP.pdf`, 328 pages
- Cover: your own print-ready PDF, `output/SIE2027-Cover-Wrap.pdf` (1295.28 × 810 pt = 17.99 × 11.25 in; `output/cover-audit-final.json`: dims_ok, 0 zone violations, 0 barcode-corner text hits). Do not use Cover Creator.
- Margins: mirrored, inside 0.875 in and outside 0.625 in (plan "Format and price"). For 328 pages KDP's minimum gutter is 0.625 in.

**Cover-size arithmetic at 328 pages** (re-enter it in KDP's cover calculator at upload; redo it if Task 22 changes the page count):
- Spine = 328 × 0.002252 = **0.739 in**
- Full width = 2 × 8.5 + 0.739 + 2 × 0.125 = **17.989 in**
- Height = 11 + 2 × 0.125 = **11.25 in**

## Kindle content settings

- Manuscript: **`output/SIE2027-Kindle.docx`**, the Word file, never a pandoc EPUB (several of those failed KDP conversion on PTCB and CDL), and never the `.docx.bak` next to it.
- TOC: checked 2026-10-22, the DOCX has 234 `w:hyperlink w:anchor` entries and 10 media files. Any DOCX rebuild needs `/fix_docx_toc.py` rerun afterwards.
- Kindle cover: `output/SIE2027-Cover-eBook.jpg`, 1600 × 2560 RGB
- DRM: leave KDP's default

---

## Files to upload

Paths relative to `SIE/Book-01-SIE/`. Measured 2026-10-22 (interior built 13:49, cover 13:54). **Re-measure if anything is rebuilt; the checksums will change.** Task 23's user OK on the final cover is still required before upload.

| Format | Slot | File | Size (bytes) | sha256 | Check before uploading |
|---|---|---|---|---|---|
| Paperback | Manuscript | `output/SIE2027-KDP.pdf` | 1,219,048 | `d3f1a48caf64607aa0e6b441d9948591aa49ee1331c298f055fa6b58b97a8261` | `pdfinfo`: 328 pages, 612 × 792 pt |
| Paperback | Cover | `output/SIE2027-Cover-Wrap.pdf` | 1,444,311 | `5108b64f7ba2a790c93216fed3b50e262a5aa240af20a3438ee4de79c0534264` | `pdfinfo` 1295.28 × 810 pt (17.99 × 11.25 in, spine 0.739 in); spine text ends 0.79-0.80 in from trimmed edges (audit) |
| Kindle | Manuscript | `output/SIE2027-Kindle.docx` | 1,616,844 | `e07d42961766e3c6d38f1e9100f3e44ac27c53eaf61a173ca16e994b06d1d22d` | DOCX, not EPUB; TOC links > 0; media = 10 |
| Kindle | Cover | `output/SIE2027-Cover-eBook.jpg` | 342,713 | `61a3dee36b5052960a65b6de68f43f87f859ae47d0080df1a16ac695a194d28f` | 1600 × 2560 RGB JPEG |

`output/` also holds `*-placeholder.*` cover files from Task 23 drafts. Never upload a file whose name contains `placeholder`.

---

## AI-generated content questionnaire

**Re-check every field: KDP prefills this form from the last book (Phlebotomy).** Treat the pre-selected answers as unknown. Click every answer afresh, separately for the **paperback and the Kindle**, then save, leave, come back and confirm nothing reverted (the PSI paperback did once).

KDP's guideline: material an AI tool produced is "AI-generated" **however heavily a person later edited it**; material a person wrote that AI merely polished or checked is "AI-assisted" and needs no disclosure. An untrue answer is a false declaration on a one-strike account, so answer Yes wherever AI produced the material.

| Question | Answer | Basis |
|---|---|---|
| Text: AI-generated? | **Yes** | Claude agents drafted the teaching chapters, all 750 questions and every explanation. The work was then verified against primary sources (FINRA, SEC, MSRB, IRS; SME-PUNCHLIST.md ledgers), blind-solved and edited. That is AI-generated text with human review, not merely AI-assisted. |
| Text: extent | **Entire work, with extensive editing** | Same answer as PSI RE, TEAS, HESI and Phlebotomy |
| Images: AI-generated? | **Yes** (recommended; user decides) | See below |
| Images: extent | **One or a few, with extensive editing** | The smallest extent KDP offers; matches Phlebotomy |
| Tool(s) | **Claude** (Anthropic) | The only AI tool used |
| Translations | **None** | Written in English; nothing translated |

How the image answer was derived:
- **Interior: 10 diagrams (F1-F10),** all original SVG line art drawn by code that Claude wrote (Figure Credits: "Original illustration by the author"). No stock or AI-rendered pictures are inside the book. Given the account's one-strike status, the safer reading counts code-drawn figures as AI-generated, giving "Yes, one or a few", the same call made on Phlebotomy.
- **Cover:** the approved cover is concept E (editorial split, user-approved 2026-10-22; `cover_editorial.py`, `output/cover-audit-final.json`). It contains **no photograph and no AI image**: every shape, line, dot and letter is drawn by code with licensed OFL fonts. Answer the images question for the cover accordingly.
- If the user judges code-drawn figures to be AI-assisted rather than AI-generated, the image answer becomes "No" (PSI RE answered "None" for images, but it had no code-drawn interior figures). **The user decides.**

Other questions on the form: Adult content: No. Low-content book: No. Large print: No.

---

## About the author (for user review)

Text = the "# About the Author" section of `manuscript/99-back-matter.md`. Paste it into Author Central (the Elliot Mayfield author page) if the user approves. It invents no credentials and names only the PSI book, which is true.

```
Elliot Mayfield is also the author of PSI National Real Estate License Exam Prep. This guide follows the same approach as that book: start from what the exam's publisher says it covers, check each fact against the rule or regulator that sets it, write every question fresh, and say plainly when a number is in the middle of changing. The goal is a book you can study from with confidence and then set aside once you have passed.
```

---

## Pre-publish checklist

No Approve or Publish click happens without the **user** saying so at that moment; nothing in this file stands in for that. Submit Tue-Thu in US business hours.

- [ ] **Right title, checked per row.** A bookshelf search for "exam" or "study guide" also matches other books. Take the paperback and Kindle IDs from the **same row**. On every setup page confirm the h1 or `#data-title` reads "SIE Exam Study Guide 2027" before uploading anything.
- [ ] **Uploaded filename check.** After each upload, the name KDP shows must begin with `SIE2027-` and must not contain `placeholder`.
- [ ] Name fields match the Book details table character for character. Series, edition and publisher left empty.
- [ ] Description pasted unformatted; search the editor for `<` and `>` and find zero. KDP reports this error on the Pricing page, but it is a Details-tab problem.
- [ ] 7 keywords entered as listed (each ≤ 50 characters), after the Kaadugal Spy check.
- [ ] Categories: three per format, picked live **in the picker**; record the real paths in the Categories section.
- [ ] **AI questionnaire**: every answer clicked again on each format per the table above; save, reopen, verify.
- [ ] Paperback: B&W, white, 8.5 × 11, no bleed; upload `output/SIE2027-KDP.pdf` and `output/SIE2027-Cover-Wrap.pdf`.
- [ ] **Read the "Uploaded on …" line after every upload**: timestamp changed, processing succeeded.
- [ ] **Print previewer: 0 issues** (gutter, spine between folds, barcode corner clear, 328 pages). Any warning: stop and report.
- [ ] **Approve auto-advances to Pricing.** Finalize every file first. **The user confirms the Approve click.**
- [ ] **Pricing page: click nothing, not even Save as Draft, until the user's Publish OK.** Then $34.99, royalty ≈ $14.42, Expanded Distribution ON (user, 2026-10-22).
- [ ] Kindle: upload `output/SIE2027-Kindle.docx` and `output/SIE2027-Cover-eBook.jpg` (main cover button; the second is for Japan). Read the "Uploaded on …" line.
- [ ] Kindle pricing: the no-click rule again. After the OK: $12.99, 70%, KDP Select; note KDP's delivery fee and the royalty it shows.
- [ ] **Publish is confirmed by the user per format, paperback and Kindle separately.** Then save IDs, ISBN, ASIN, print cost and both royalties to a new memory note `project_sie_book1.md`.

---

## Step 2: consistency check

Command, from the book root: `python3 qa/listing_consistency.py` (add `--final` at Task 25 to turn any PENDING into FAIL). It reads `generate_book.py`, `compose_cover.py` and `strip_verify.py` with `ast` (never executes them), takes the page count from `pdfinfo`, and exits 1 on any failure. Rerun after any change to the subtitle, cover copy, description, keywords or manuscript.

Adapted 2026-10-22 for this book: page count from `pdfinfo` instead of a hard-coded placeholder; description counts tied to `strip_verify.EXPECTED_TOTALS` and the 12/33/23/7 exam split; no dollar sign in the description; the allowed outline claim and the disclaimer line must be present; "Regulation Best Interest" exempt from the "best" ban; keyword table checked for title/subtitle words and lengths; back-cover copy accepts "2 full-length 75-question practice exams"; the PDF claims grep flags "official" only as a claim (the interior uses it for the MSRB "official statement" and Rule G-37 issuer officials).

Output, 2026-10-22:

```
== Name fields
  [ok] cover SUBTITLE == generate_book.SUBTITLE
  [ok] KDP-LISTING subtitle == generate_book.SUBTITLE
  [ok] KDP-LISTING title == generate_book.TITLE  (SIE Exam Study Guide 2027)
  [ok] no dollar figures in title/subtitle
  [ok] KDP-LISTING author == generate_book.AUTHOR  (Elliot Mayfield)
  [ok] PAGE_COUNT generate_book == compose_cover == pdfinfo 328  (generate_book 328, compose_cover 328)
== 750 and '2 full-length' on every surface
  [ok] subtitle: '750 Practice Questions' + '2 Full-Length Practice Exams'
  [ok] cover badge (compose_cover.BADGE)  (750 PRACTICE QUESTIONS)
  [ok] back cover WHAT'S INSIDE: 750 + 2 full-length x 75
  [ok] final cover files built  (both present)
  [ok] strip_verify EXPECTED_TOTALS == 750/750/0  ({'stems': 750, 'keys': 750, 'flash': 0})
== Description
  [ok] description block found
  [ok] description <= 4000 chars  (2918 chars)
  [ok] stated character count == len(description)  (stated 2918)
  [ok] description has 0 angle brackets  (< 0, > 0)
  [ok] description has no banned terms  (none)
  [ok] description has no dollar sign (account posture)
  [ok] description: allowed outline claim present
  [ok] description: disclaimer line present
  [ok] description: '750 practice questions' == strip_verify stems 750
  [ok] description: exam split '12, 33, 23 and 7' == EXAM_MIX
  [ok] description: '2 full-length practice exams of 75 questions each'
  [ok] description chapter breakdown == allocation  ([600, 96, 264, 186, 54])
  [ok] description breakdown sums: 600 + 2 x 75 = 750
== Keywords
  [ok] 7 keywords in the keyword table  (7)
  [ok] keyword 'finra licensing test book': no title/subtitle word, <= 50 chars, stated length right  (25 chars)
  [ok] keyword 'stock broker license test book': no title/subtitle word, <= 50 chars, stated length right  (30 chars)
  [ok] keyword 'finance career books financial advisor': no title/subtitle word, <= 50 chars, stated length right  (38 chars)
  [ok] keyword 'capital markets broker dealer book': no title/subtitle word, <= 50 chars, stated length right  (34 chars)
  [ok] keyword 'municipal bonds book mutual funds options': no title/subtitle word, <= 50 chars, stated length right  (41 chars)
  [ok] keyword 'anti money laundering books finra rules': no title/subtitle word, <= 50 chars, stated length right  (39 chars)
  [ok] keyword 'stock brokerage book registered representative': no title/subtitle word, <= 50 chars, stated length right  (46 chars)
== manuscript-publish stems
  [ok] 02-regulators-participants.md: 40 stems  (want 40)
  [ok] 03-market-structure-offerings.md: 32 stems  (want 32)
  [ok] 04-economic-factors.md: 24 stems  (want 24)
  [ok] 05-equity.md: 40 stems  (want 40)
  [ok] 06-debt-1.md: 45 stems  (want 45)
  [ok] 07-municipal.md: 30 stems  (want 30)
  [ok] 08-options.md: 45 stems  (want 45)
  [ok] 09-packaged-products.md: 45 stems  (want 45)
  [ok] 10-other-products.md: 34 stems  (want 34)
  [ok] 11-investment-risks.md: 25 stems  (want 25)
  [ok] 12-trading-settlement.md: 50 stems  (want 50)
  [ok] 13-accounts.md: 40 stems  (want 40)
  [ok] 14-aml-records-privacy.md: 32 stems  (want 32)
  [ok] 15-communications-best-interest.md: 24 stems  (want 24)
  [ok] 16-prohibited-activities.md: 40 stems  (want 40)
  [ok] 17-registration-conduct.md: 54 stems  (want 54)
  [ok] 18-practice-exam-1.md: 75 stems  (want 75)
  [ok] 18-practice-exam-1.md: heading says 75 questions
  [ok] 19-practice-exam-2.md: 75 stems  (want 75)
  [ok] 19-practice-exam-2.md: heading says 75 questions
  [ok] manuscript-publish total stems = 750  (want 750 = strip_verify 750)
== Built PDF
  [ok] KDP-LISTING states pdfinfo pages = 328  (328)
  [ok] PDF printed stems = 750  (want 750)
  [ok] PDF printed answer keys = 750  (want 750)
  [ok] PDF exam headings = 2 x ['75']
  [ok] PDF title page: 750 + 2 Full-Length
  [ok] PDF has no Smart SIE / FINRA-approved / official  (none)

listing_consistency: RESULT PASS
```

Copy independence (2026-10-22): `python3 qa/shared_runs.py 6` on the description alone gives one 6-word run against each prior listing and nothing longer: "2 full-length practice exams of" (Phlebotomy; the count phrase the gate requires), "this is an independent study aid" (PSI RE, same pen name) and "does not sponsor or endorse this" (HESI; trademark wording). Longer shared runs in the rest of this file are KDP field labels and house checklist rules, not customer-facing text.


## User decisions (2026-10-22)
- Cover: concept E editorial split APPROVED as is (exact files above).
- Paperback $34.99 (royalty $14.42); Kindle $12.99 70% KDP Select.
- Expanded Distribution: ON.
- Description: keep the $300 figure OUT.
