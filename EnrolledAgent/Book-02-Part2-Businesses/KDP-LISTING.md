# KDP Listing: Enrolled Agent (EA) Exam Part 2 Study Guide: Businesses (EA Book 2)

Prepared 2026-11-24. User decisions (2026-11-24): publish as soon as built, paperback **$39.99**, Kindle **$12.99**, pen name Claire Ashby, series note in the description. Every upload step and the Publish click still need the user's go-ahead.

**Single source of truth for the name fields:** `generate_book.py` (`TITLE`, `SUBTITLE`, `AUTHOR`). The cover is the user's own image fitted to KDP by `edit_cover_wrap.py`; its printed copy is transcribed there. After any change, rerun `qa/listing_consistency.py --final`.

Built interior, measured 2026-11-24: **338 pages** (`pdfinfo`), 612 × 792 pt (8.5 × 11 in), black ink.

---

## Book details (KDP fields)

| Field | Enter |
|---|---|
| Language | English |
| Title | `Enrolled Agent (EA) Exam Part 2 Study Guide: Businesses` |
| Subtitle | `800 Practice Questions, 3 Full-Length 100-Question Practice Exams and Plain-English Review of Tax Year 2026 Business Tax Law` |
| Series | none (add later if a KDP series page is created for Parts 1-3) |
| Edition number | blank |
| Author | `Claire` in the first-name box, `Ashby` in the last-name box |
| Other contributors | leave empty |
| Publisher | blank ("Independently published") |
| Primary marketplace | Amazon.com |

Title 55 + subtitle 124 = 179 characters, under KDP's 200. Title leads with "Enrolled Agent (EA) Exam", never "IRS".

---

## Description

Paste as plain text (KDP counts the HTML markup too; keep the text under about 3,850). **3,847 characters** (Python `len()`). No `<` or `>`, no "official", no "IRS-approved", no passing score, no dollar figures.

```
Prepare for Part 2 of the IRS Special Enrollment Examination (SEE), Businesses, with a study guide that teaches tax year 2026 business tax law in plain English and then tests every rule in original practice questions. The book follows the Part 2 content outline in the PSI Candidate Information Bulletin, covering all three content areas: Business Entities and Considerations, Business Tax Preparation, and Specialized Returns and Taxpayers.

Which edition is this? The book states the law as of December 31, 2026. Each SEE testing window tests the law of one tax year, and the IRS's annual pattern points to tax year 2026 law for the window that opens in spring 2027. The window that runs through February 2027 tests 2025 law, so if you sit Part 2 before then, check the tax year tested in the current PSI bulletin first.

Twelve review chapters do the teaching: entity types, classification elections, EINs, tax years and information returns; partnerships, from contributions and outside basis to payments to partners and dispositions; C corporations, including section 351 transfers, earnings and profits and liquidations; S corporations, from eligibility to shareholder basis and termination; business income, cost of goods sold and accounting methods; expenses, compensation and employment taxes; depreciation, section 179, bonus depreciation and amortization; sales, exchanges and casualties of business assets; QBI, net operating losses, business credits and book-tax reconciliation; advising the business taxpayer; trusts, estates and exempt organizations; and retirement plans, farmers and rental property. The 2025 tax law changes are taught where they apply, with the 2026 numbers from the IRS's own revenue procedures.

What you get:

- 800 practice questions, all printed in the book
- 500 chapter questions in practice sets placed after the topics they test
- 3 full-length practice exams of 100 questions each, with 35 Business Entities and Considerations, 44 Business Tax Preparation and 21 Specialized Returns and Taxpayers questions, in the order and proportions of the exam's scored questions
- An explanation for every answer that shows why the keyed choice is right, names the rule behind it, and names the mistake in each of the other three choices
- Each practice exam's answers and explanations in their own section after the exam
- Scoring worksheets that split each exam into the three content areas and point you to the chapters to reread
- 6 original figures, a Key 2026 Business Numbers quick reference, 42 abbreviations and a 47-term glossary
- Three study plans: eight weeks, four weeks and two weeks

Chapter 1 explains the exam from the candidate's side: scheduling with PSI, test center or remote testing, the 3.5-hour clock and the two scheduled breaks, the closed-book rules and on-screen calculator, the three question formats, scaled scoring from 200 to 800, retakes and the tax year each window tests.

Part 2 of a series: Part 1 covers Individuals, and a Part 3 guide to Representation, Practices and Procedures is planned.

Written for first-time and returning candidates preparing for Part 2, and for tax preparers building toward the enrolled agent credential.

This book is an independent study aid. It is not affiliated with, prepared by, sponsored by, or endorsed by the Internal Revenue Service, the U.S. Department of the Treasury, PSI Services LLC, or Prometric. "Enrolled Agent" and "Special Enrollment Examination (SEE)" are used only to identify the examination. The book contains no actual examination questions; all practice questions are original. Tax law is stated as of December 31, 2026 (tax year 2026); exam policies, fees and testing windows change, so confirm them in the current PSI Candidate Information Bulletin and at irs.gov before scheduling. This book is not tax or legal advice.
```

### Evidence for each claim

| Claim | Where it is true in the book |
|---|---|
| Follows the Part 2 content outline in the PSI bulletin (allowed claim) | Ch1; EXAM-FACTS Part 2 outline (PSI pp.34-38) |
| Edition note | Disclaimer; Ch1 windows section; EXAM-FACTS §5 |
| Twelve review chapters and topics | Chapters 2-13 titles |
| 800 / 500 / 3 × 100; split 35/44/21 in exam order and proportions | strip_verify 800/800/0; `qa/domain_mix.py`; exam intros |
| Explanations name the rule and the mistake in each other choice | 800 keys with "Why not the others" |
| Answers after each exam | PDF check 2026-11-24: 0 keys in exam bodies, 100 after each |
| Worksheets by content area | Back matter "Scoring Worksheets" |
| 6 figures; Key 2026 Business Numbers; 42 abbreviations; 47 glossary terms | Figure Credits F1-F6; back matter (counted 2026-11-24) |
| Study plans 8 / 4 / 2 weeks | Front matter Plans A/B/C |
| Series note | Front matter "The series" (user-approved 2026-11-24) |
| Disclaimer | CONVENTIONS.md §6, verbatim |

---

## Keywords (7 boxes)

Title + subtitle already index: enrolled, agent, ea, exam, part, 2, study, guide, businesses, 800, practice, questions, 3, full-length, 100-question, exams, plain-english, review, tax, year, 2026, business, law. Each box adds only new words; no content word repeats across boxes. Amazon autocomplete evidence from the Part 1 research (2026-11-18, read-only `completion.amazon.com`).

| # | Keyword (box text) | Chars | Evidence / what it unlocks |
|---|---|---|---|
| 1 | `irs special enrollment examination` | 34 | Part 1 research (2026-11-18): "irs enrolled agent" → *irs enrolled agent exam study guide 2026-2027*; "special enrollment exam" → *special enrollment examination*. None of the four words is in the title. |
| 2 | `see prep book 2027 2028` | 23 | "see exam" → *see exam prep 2026*; "ea exam" → *ea exam prep 2026-2027*; "enrolled agent b" → *enrolled agent book*; "enrolled agent 2027" → *enrolled agent 2027 2028* (the window this TY2026 edition targets). |
| 3 | `preparer certification textbook` | 31 | "tax preparer certification" → *tax preparer certification study guide*; "enrolled agent t" → *enrolled agent textbook*. |
| 4 | `partnership corporation s corp form 1065 1120` | 45 | Part 2 is entity taxation: partnership (Form 1065), C corporation (1120), S corporation (1120-S). Chapter-topic words; widens *partnership tax book*, *s corp tax*, *form 1120* searches. |
| 5 | `trusts estates fiduciary 1041 exempt organizations` | 50 | Ch12 topics: fiduciary returns (Form 1041), trusts and estates, exempt organizations. Long-tail *trust and estate tax book*. |
| 6 | `depreciation section 179 payroll withholding` | 44 | Ch7-Ch8 topics: depreciation, section 179, payroll and withholding. Long-tail *depreciation book*, *payroll tax book*. |
| 7 | `course training workbook professionals credential` | 49 | "tax preparation course" → *tax preparation course 2026*; "tax training" → *tax training for income tax professionals*; "enrolled agent w" → *enrolled agent workbook*; audience line (enrolled agent credential). |

---

## Categories (3 per format)

**Paperback:** Books › Business & Money › Taxation › Small Business; Books › Test Preparation › Professional › Professional; Books › Test Preparation › Study Guides & Workbooks › Study Guides.

**Kindle:** Kindle Books › Business & Money › Taxation (Small Business or nearest); Kindle Books › Education & Teaching › Test Preparation › Graduate & Professional › Professional; Kindle Books › Education & Teaching › Studying & Workbooks › Study Guides. Record the exact labels shown in the picker.

---

## Pricing and rights

Print cost, large trim B&W: 1.00 + 0.017 × 338 = **$6.75** (read KDP's figure on the page).

| Item | Setting |
|---|---|
| Paperback list price | **$39.99**: royalty 0.6 × 39.99 − 6.75 = **$17.24**; Expanded Distribution 0.4 × 39.99 − 6.75 = **$9.25** |
| Expanded Distribution | ON |
| Kindle | **$12.99**, 70%, KDP Select |
| Territories | Worldwide |

## Paperback content settings

- Free KDP ISBN; B&W, white paper; 8.5 × 11; no bleed; glossy.
- Manuscript `output/EA2-2026-KDP.pdf` (338 pages). Cover `output/EA2-2026-Cover-Wrap-final.pdf` (own PDF; barcode box unchecked).
- Spine = 338 × 0.002252 = **0.7612 in** (228 px); full size 18.0112 × 11.25 in = 5403 × 3375 px at 300 DPI. Spine text 0.27 in from the folds, 0.97 / 1.81 in from trimmed ends; no text in any 0.375 in band; barcode corner plain.

## Kindle content settings

- Manuscript `output/EA2-2026-Kindle.docx` (173 TOC entries via fix_docx_toc.py) — DOCX, not EPUB; read the "Uploaded on..." stamp. Cover `output/EA2-2026-Cover-eBook-final.jpg` (1978 × 2560). DRM yes. Figures carry alt text.

## AI-generated content questionnaire (both formats; recheck after save)

| Question | Answer |
|---|---|
| Text | Yes — Entire work, with extensive editing — Claude |
| Images | Yes — cover (user-generated AI image, fitted by code) + 6 code-drawn figures — extensive editing — ChatGPT / Claude |
| Translations | None |

## Pre-publish checklist

- [x] Price: $39.99 / $12.99.
- [x] Right title row; h1 reads the Part 2 title; filenames start `EA2-2026-`.
- [x] Description, 7 keywords, 3 categories per format recorded.
- [x] AI questionnaire re-checked after save, both formats.
- [x] Print previewer 0 issues (only the "removed non-printable markup" advisory, pp. 331-337); spine centred; barcode corner clear.
- [x] Kindle "Uploaded on..." stamp read.
- [x] User's explicit OK before any Publish click (2026-11-24: "publish both formats now").

---

## KDP state (submitted 2026-11-24)

**Status: both formats In review** (bookshelf checked 2026-11-24 12:16 UTC). Kindle is linked to the paperback (created from the Part 2 row).

| | Paperback | Kindle |
|---|---|---|
| KDP title ID | `8R8JJ32D46K` | `A1FZOX0QFVNSXE` |
| ISBN | 9798145564365 (free KDP, Independently published) | none |
| Price | $39.99 USD (Amazon.com primary, worldwide) | $12.99 USD, 70%, KDP Select ON, worldwide |
| KDP figures | print cost **$6.75**; royalty **$17.25** (60%); Expanded Distribution ON, **$9.25** (40%) | delivery **$0.23** (file 1.51 MB); royalty **$8.93** |
| Submitted | 2026-11-24 ~12:09 UTC | 2026-11-24 ~12:16 UTC |

Paperback settings: B&W white paper, 8.5 x 11 in, no bleed, glossy, own cover PDF (barcode box unchecked; KDP adds barcode). Previewer: 338 pp, no errors; advisory "removed non-printable markup" on pp. 331-337.
Kindle settings: DRM yes; DOCX "Uploaded on November 24, 2026 12:11 PM GMT. File processing complete. Manuscript check complete."; spelling/image check clean; KDP shows the advisory "Missing Table of Contents" (known: stays even with a populated TOC); accessibility left at the default "I don't know".

Categories (exact labels):
- Paperback: Books › Business & Money › Taxation › Small Business; Books › Test Preparation › Professional › Professional; Books › Test Preparation › Study Guides & Workbooks › Study Guides.
- Kindle: Kindle Books › Business & Money › Taxation › Small Business; Kindle Books › Education & Teaching › Test Preparation › Graduate & Professional › Professional; Kindle Books › Education & Teaching › Studying & Workbooks › Study Guides.

AI questionnaire (both): Yes; Texts = Entire work, extensive editing (Claude); Images = One or a few, extensive editing (ChatGPT, Claude); Translations = None.

### Interior re-upload 2026-11-26
Both formats were LIVE before this update (bookshelf 2026-11-26). Replaced the interior files only (internal-jargon fix; page count unchanged, covers untouched).
- Paperback `8R8JJ32D46K`: manuscript replaced with `output/EA2-2026-KDP.pdf` ("uploaded successfully"); previewer 338 pp, no issues, same advisory "removed non-printable markup" on pp. 331-337; Approved; pricing unchanged ($39.99, print $6.75, royalty $17.25, ED $9.25, worldwide); Published ~09:35 UTC.
- Kindle `A1FZOX0QFVNSXE`: manuscript replaced with `output/EA2-2026-Kindle.docx` ("Uploaded on November 26, 2026 09:36 AM GMT. File processing complete. Manuscript check complete."; 0 spelling/image issues; usual "Missing Table of Contents" advisory); cover kept; DRM yes; accessibility still the original "I don't know"; pricing unchanged ($12.99, 70%, 1.51 MB, Select ON, worldwide); Published ~09:39 UTC.
- AI questionnaire re-read after upload on both: unchanged. "Confirm answers" boxes ticked.
- Bookshelf after publish: **both formats "Live — Updates in review"**.
