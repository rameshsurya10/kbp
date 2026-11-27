# KDP Listing: Enrolled Agent (EA) Exam Part 3 Study Guide: Representation, Practices and Procedures (EA Book 3)

Prepared 2026-11-26. User decisions: publish as soon as built, paperback **$39.99**, Kindle **$12.99**, pen name Claire Ashby, series note. User said "publish the 3" (2026-11-26); the cover image is still to come from the user, then the final cover is shown for OK before upload.

**Single source of truth for the name fields:** `generate_book.py` (`TITLE`, `SUBTITLE`, `AUTHOR`). The cover is the user's own image fitted by `edit_cover_wrap.py`. After any change, rerun `qa/listing_consistency.py --final`.

Built interior, measured 2026-11-26: **333 pages** (`pdfinfo`), 612 × 792 pt (8.5 × 11 in), black ink.

---

## Book details (KDP fields)

| Field | Enter |
|---|---|
| Language | English |
| Title | `Enrolled Agent (EA) Exam Part 3 Study Guide: Representation, Practices and Procedures` |
| Subtitle | `800 Practice Questions, 3 Full-Length 100-Question Practice Exams and Tax Year 2026 Rules in Plain English` |
| Series | none |
| Edition number | blank |
| Author | `Claire` in the first-name box, `Ashby` in the last-name box |
| Other contributors | leave empty |
| Publisher | blank ("Independently published") |
| Primary marketplace | Amazon.com |

Title 85 + subtitle 106 = 191 characters, under KDP's 200.

---

## Description

Paste as HTML via the editor (KDP counts the markup; keep the text under about 3,850). **3,665 characters** (Python `len()`).

```
Prepare for Part 3 of the IRS Special Enrollment Examination (SEE), Representation, Practices and Procedures, with a study guide that teaches the rules of practice before the IRS in plain English and then tests every rule in original practice questions. The book follows the Part 3 content outline in the PSI Candidate Information Bulletin, covering all four content areas: Practices and Procedures, Representation before the IRS, Specific Areas of Representation, and Filing Process.

Which edition is this? The book states the rules and penalty amounts that apply in tax year 2026. Each SEE testing window tests the law of one tax year, and the IRS's annual pattern points to tax year 2026 for the window that opens in spring 2027. If you sit Part 3 before then, check the tax year tested in the current PSI bulletin first.

Twelve review chapters do the teaching: who may practice before the IRS, enrollment, renewal and continuing education; practitioner duties under Circular 230; advertising, fees and the standards for advice and return positions; sanctions, fraud, accuracy penalties and return preparer penalties; powers of attorney, Form 2848 and Form 8821, and disclosure; building the case, from a client's finances to the weight of legal authority; statutes of limitations, deadlines, notices and taxpayer rights; collection, from installment agreements and offers in compromise to liens, levies and collection appeals; the trust fund recovery penalty, account adjustments, refund claims and penalty relief; audits and appeals; return accuracy, recordkeeping and data security; and IRS e-file.

What you get:

- 800 practice questions, all printed in the book
- 500 chapter questions in practice sets placed after the topics they test
- 3 full-length practice exams of 100 questions each, with 31 Practices and Procedures, 29 Representation before the IRS, 24 Specific Areas of Representation and 16 Filing Process questions, in the order and proportions of the exam's scored questions
- An explanation for every answer that shows why the keyed choice is right, names the rule behind it, and names the mistake in each of the other three choices
- Each practice exam's answers and explanations in their own section after the exam
- Scoring worksheets that split each exam into the four content areas and point you to the chapters to reread
- 6 original figures, a Key 2026 Procedure Numbers quick reference, 44 abbreviations and a 43-term glossary
- Three study plans: nine weeks, five weeks and sixteen days

Chapter 1 explains the exam from the candidate's side: scheduling with PSI, test center or remote testing, the 3.5-hour clock and the two scheduled breaks, the closed-book rules, the three question formats, scaled scoring from 200 to 800, retakes and the tax year each window tests.

Part 3 of a series: Part 1 covers Individuals and Part 2 covers Businesses.

Written for first-time and returning candidates preparing for Part 3, and for tax preparers building toward the enrolled agent credential.

This book is an independent study aid. It is not affiliated with, prepared by, sponsored by, or endorsed by the Internal Revenue Service, the U.S. Department of the Treasury, PSI Services LLC, or Prometric. "Enrolled Agent" and "Special Enrollment Examination (SEE)" are used only to identify the examination. The book contains no actual examination questions; all practice questions are original. Tax law is stated as of December 31, 2026 (tax year 2026); exam policies, fees and testing windows change, so confirm them in the current PSI Candidate Information Bulletin and at irs.gov before scheduling. This book is not tax or legal advice.
```

### Evidence for each claim

| Claim | Where it is true in the book |
|---|---|
| Follows the Part 3 content outline in the PSI bulletin | Ch1; EXAM-FACTS Part 3 outline (PSI pp.38-42) |
| Edition note | Disclaimer; Ch1 windows section |
| Twelve review chapters and topics | Chapters 2-13 titles |
| 800 / 500 / 3 × 100; split 31/29/24/16 | strip_verify 800/800/0; `qa/domain_mix.py`; exam intros |
| Explanations name the rule and each wrong choice's mistake | 800 keys with "Why not the others" |
| Answers after each exam | PDF check 2026-11-26: 0 keys in exam bodies, 100 after each |
| 6 figures; Key 2026 Procedure Numbers; 44 abbreviations; 43 glossary terms | Figure Credits F1-F6; back matter (counted 2026-11-26) |
| Study plans 9 weeks / 5 weeks / 16 days | Front matter Plans A/B/C |
| Series note | Front matter (PROGRESS 2026-11-25) |
| Disclaimer | CONVENTIONS.md §6, verbatim |

---

## Keywords (7 boxes)

| # | Keyword (box text) | Chars | Evidence / what it unlocks |
|---|---|---|---|
| 1 | `irs special enrollment examination` | 34 | Part 1 research (2026-11-18): "irs enrolled agent" → *irs enrolled agent exam study guide 2026-2027*; "special enrollment exam" → *special enrollment examination*. |
| 2 | `see prep book 2027 2028` | 23 | "see exam" → *see exam prep 2026*; "ea exam" → *ea exam prep 2026-2027*; "enrolled agent b" → *enrolled agent book*; "enrolled agent 2027" → *enrolled agent 2027 2028*. |
| 3 | `preparer certification textbook` | 31 | "tax preparer certification" → *tax preparer certification study guide*; "enrolled agent t" → *enrolled agent textbook*. |
| 4 | `circular 230 professional responsibility ethics` | 47 | Part 3 core topic: Circular 230 (31 CFR Part 10), practitioner ethics and professional responsibility (Ch2-Ch5). |
| 5 | `power of attorney form 2848 8821 caf` | 36 | Ch6 topics: Form 2848 power of attorney, Form 8821, the CAF. |
| 6 | `collection offer compromise installment lien levy` | 49 | Ch9 topics: collection options and enforcement (installment agreements, offers in compromise, liens, levies). |
| 7 | `audit appeals irm workbook course` | 33 | Ch11 topics (audits, appeals, IRM); "enrolled agent w" → *enrolled agent workbook*; "tax preparation course" → *tax preparation course 2026*. |

---

## Categories (3 per format)

**Paperback:** Books › Business & Money › Taxation › General; Books › Test Preparation › Professional › Professional; Books › Test Preparation › Study Guides & Workbooks › Study Guides.

**Kindle:** Kindle Books › Business & Money › Taxation (General or nearest); Kindle Books › Education & Teaching › Test Preparation › Graduate & Professional › Professional; Kindle Books › Education & Teaching › Studying & Workbooks › Study Guides. Record the exact labels.

---

## Pricing and rights

Print cost, large trim B&W: 1.00 + 0.017 × 333 = **$6.66** (read KDP's figure).

| Item | Setting |
|---|---|
| Paperback | **$39.99**: royalty ≈ **$17.33**; Expanded Distribution ≈ **$9.34** |
| Expanded Distribution | ON |
| Kindle | **$12.99**, 70%, KDP Select |
| Territories | Worldwide |

## Paperback content settings

- Free KDP ISBN; B&W white; 8.5 × 11; no bleed; glossy.
- Manuscript `output/EA3-2026-KDP.pdf` (333 pages). Cover `output/EA3-2026-Cover-Wrap-final.pdf` (barcode box unchecked).

## Kindle content settings

- Manuscript `output/EA3-2026-Kindle.docx` (171 TOC entries) — DOCX, read the "Uploaded on..." stamp. Cover `output/EA3-2026-Cover-eBook-final.jpg`. DRM yes. Accessibility: figures carry alt text → "All informative images include alternative text".

## AI-generated content questionnaire

| Question | Answer |
|---|---|
| Text | Yes — Entire work, extensive editing — Claude |
| Images | Yes — one or a few, extensive editing — ChatGPT / Claude |
| Translations | None |

## Pre-publish checklist

- [x] Final cover shown at full size + 150 px; user OK.
- [x] Right title row; h1 = Part 3 title; filenames start `EA3-2026-`.
- [x] Description, 7 keywords, categories recorded.
- [x] AI questionnaire re-checked after save, both formats.
- [x] Previewer 0 issues; Kindle stamp read.

---

## KDP state (submitted 2026-11-26)

**Status: both formats In review** (bookshelf checked 2026-11-26 10:20 UTC). Kindle is linked to the paperback (created with "+ Create Kindle eBook" from the Part 3 row).

| | Paperback | Kindle |
|---|---|---|
| KDP title ID | `4B4HPEXNDZN` | `A387MWL95MVD98` |
| ISBN | 9798146075235 (free KDP, Independently published) | none |
| Price | $39.99 USD (Amazon.com primary, worldwide; other marketplaces auto-based) | $12.99 USD, 70%, KDP Select ON, worldwide |
| KDP figures | print cost **$6.66**; royalty **$17.33** (60%); Expanded Distribution ON, **$9.34** (40%) | file 1.43 MB, delivery **$0.21**; royalty **$8.95** |
| Submitted | 2026-11-26 ~10:13 UTC | 2026-11-26 ~10:20 UTC |

Paperback settings: B&W white paper, 8.5 x 11 in, no bleed, glossy, own cover PDF `EA3-2026-Cover-Wrap-final.pdf` (barcode box unchecked; KDP adds barcode, previewer shows it clear of text). Previewer: 333 pp, no errors; only the advisory "removed non-printable markup" on pp. 324-332. Approve returned to the Content page (no auto-advance).
Kindle settings: DRM yes; DOCX `EA3-2026-Kindle.docx` "Uploaded on November 26, 2026 10:15 AM GMT. File processing complete. Manuscript check complete."; quality check "no spelling errors or image issues"; usual advisory "Missing Table of Contents"; cover `EA3-2026-Cover-eBook-final.jpg` ("Cover uploaded successfully!"); accessibility "All informative images include alternative text" (all 6 DOCX figures carry descr alt text, checked). No "fix highlighted errors" prompt.

Categories (exact labels):
- Paperback: Books › Business & Money › Taxation › General; Books › Test Preparation › Professional › Professional; Books › Test Preparation › Study Guides & Workbooks › Study Guides.
- Kindle: Kindle Books › Business & Money › Taxation › General; Kindle Books › Education & Teaching › Test Preparation › Graduate & Professional › Professional; Kindle Books › Education & Teaching › Studying & Workbooks › Study Guides.

Description 3,665 chars (KDP counter: 237 remaining); 7 keywords as listed above; copyright own; sexually explicit No; release now.
AI questionnaire (both, re-read after save): Yes; Texts = Entire work, extensive editing (Claude); Images = One or a few, extensive editing (ChatGPT, Claude); Translations = None.
