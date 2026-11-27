# KDP Listing: Enrolled Agent (EA) Exam Part 1 Study Guide: Individuals (EA Book 1)

Prepared 2026-11-18. **User decision 2026-11-18: publish live now** (re-confirmed after being told the current window, through Feb 28 2027, tests 2025 law), paperback **$39.99**, Kindle **$12.99**. Every Approve and Publish click still needs the user's go-ahead on the page.

**Single source of truth for the name fields:** `generate_book.py` (`TITLE`, `SUBTITLE`, `AUTHOR`). The cover is the user's own image fitted to KDP by `edit_cover_wrap.py`; its printed copy is transcribed there. After any change, rerun `qa/listing_consistency.py --final`.

Built interior, measured 2026-11-17: **359 pages** (`pdfinfo`), 612 × 792 pt (8.5 × 11 in), black ink.

---

## Book details (KDP fields)

| Field | Enter |
|---|---|
| Language | English |
| Title | `Enrolled Agent (EA) Exam Part 1 Study Guide: Individuals` |
| Subtitle | `800 Practice Questions, 3 Full-Length 100-Question Practice Exams and Plain-English Review of Tax Year 2026 Individual Tax Law` |
| Series | none |
| Edition number | blank (the tax year is in the subtitle) |
| Author | `Claire` in the first-name box, `Ashby` in the last-name box |
| Other contributors | leave empty |
| Publisher | blank ("Independently published") |
| Primary marketplace | Amazon.com |

Title 56 + subtitle 126 = 182 characters, under KDP's 200. Title leads with "Enrolled Agent (EA) Exam", never "IRS" (31 U.S.C. §333, EXAM-FACTS §10).

---

## Description

Paste as plain text. **3,834 characters** (Python `len()`, newlines counted); KDP's cap is 4,000 and KDP counts the HTML markup too (this text = about 3,970 with tags). No `<` or `>`, no "official", no "IRS-approved", no passing score or percentage, no dollar figures.

```
Prepare for Part 1 of the IRS Special Enrollment Examination (SEE), Individuals, with a study guide that teaches tax year 2026 law in plain English and then tests every rule in original practice questions. The book follows the Part 1 content outline in the PSI Candidate Information Bulletin, covering all six content areas: Preliminary Work with Taxpayer Data, Income and Assets, Deductions and Credits, Taxation, Advising the Individual Taxpayer, and Specialized Returns for Individuals.

Which edition is this? The book states the law as of December 31, 2026. Each SEE testing window tests the law of one tax year, and the IRS's annual pattern points to tax year 2026 law for the window that opens in spring 2027. The window that runs through February 2027 tests 2025 law, so if you sit Part 1 before then, check the tax year tested in the current PSI bulletin first.

Twelve review chapters do the teaching: taxpayer data, residency, filing requirements and filing status; dependents and other filings; wages, investment income and other income; retirement income, Social Security and adjustments; basis, capital gains and dispositions; the standard deduction and itemized deductions; the new Schedule 1-A deductions for tips, overtime, car-loan interest and seniors, and the QBI deduction; tax credits; computing the tax, including the AMT, the net investment income tax and IRD; self-employment tax, employment taxes and penalties; advising the individual taxpayer; and estate, gift and international information returns. The 2025 tax law changes are taught where they apply, with the 2026 numbers from the IRS's own revenue procedures.

What you get:

- 800 practice questions, all printed in the book
- 500 chapter questions in practice sets placed after the topics they test
- 3 full-length practice exams of 100 questions each, with 16 Preliminary Work with Taxpayer Data, 20 Income and Assets, 20 Deductions and Credits, 18 Taxation, 13 Advising the Individual Taxpayer and 13 Specialized Returns for Individuals questions, in the order and proportions of the exam's scored questions
- An explanation for every answer that shows why the keyed choice is right, names the rule behind it, and names the mistake in each of the other three choices
- Every calculation worked step by step, so you can find the exact step where your own arithmetic went off course
- Each practice exam's answers and explanations in their own section after the exam
- Scoring worksheets that split each exam into the six content areas and point you to the chapters to reread
- 6 original figures, a Key 2026 Numbers quick reference, 67 abbreviations and a 75-term glossary
- Three study plans: eight weeks, four weeks and two weeks

Chapter 1 explains the exam from the candidate's side: the PTIN, scheduling with PSI, test center or remote testing, the 3.5-hour clock and the two scheduled breaks, the closed-book rules and on-screen calculator, the three question formats, scaled scoring from 200 to 800, retakes, testing windows and the tax year each one tests.

Written for first-time and returning candidates preparing for Part 1, and for tax preparers building toward the enrolled agent credential.

This book is an independent study aid. It is not affiliated with, prepared by, sponsored by, or endorsed by the Internal Revenue Service, the U.S. Department of the Treasury, PSI Services LLC, or Prometric. "Enrolled Agent" and "Special Enrollment Examination (SEE)" are used only to identify the examination. The book contains no actual examination questions; all practice questions are original. Tax law is stated as of December 31, 2026 (tax year 2026); exam policies, fees and testing windows change, so confirm them in the current PSI Candidate Information Bulletin and at irs.gov before scheduling. This book is not tax or legal advice.
```

### Evidence for each claim

| Claim | Where it is true in the book |
|---|---|
| Follows the Part 1 content outline in the PSI bulletin (allowed claim) | Ch1 "The six content areas of Part 1"; EXAM-FACTS S1 |
| Edition note: law as of Dec 31 2026; spring-2027 window by the IRS's annual pattern; current window tests 2025 law | Disclaimer; Ch1 "Testing windows and the tax year tested"; EXAM-FACTS §5 |
| Twelve review chapters and their topics | Chapters 2-13 titles |
| Schedule 1-A tips, overtime, car-loan interest, seniors; QBI | Ch8; Ch1 note on P.L. 119-21 |
| 800 / 500 / 3 × 100; split 16/20/20/18/13/13 in exam order and proportions | strip_verify 800/800/0; `qa/domain_mix.py`; exam intro paragraphs |
| Explanation names the rule and the mistake in each other choice | Front matter "How the explanations work"; 800 answer lines carry "Why not the others" |
| Calculations worked step by step | Front matter "How the questions are written" |
| Answers after each exam | "Answers and Explanations: Practice Exam N" sections |
| Scoring worksheets by content area with reread table | Back matter "Scoring Worksheets" |
| 6 figures; Key 2026 Numbers; 67 abbreviations; 75 glossary terms | Figure Credits F1-F6; back matter (counted 2026-11-18) |
| Study plans eight / four / two weeks | Front matter "Study plans" A/B/C |
| Ch1 contents | Ch1 section headings |
| All questions original | Front matter "Sources and method"; disclaimer |
| Disclaimer | CONVENTIONS.md §6, verbatim |

**Left out on purpose:** "official", "IRS-approved", "actual/recalled questions", the 500 passing score, pass rates, fees, superlatives, competitor names.

---

## Keywords (7 boxes)

**Source.** amazon.com autocomplete, read-only, 2026-11-18: `completion.amazon.com/api/2017/suggestions`, `mid=ATVPDKIKX0DER`, `alias=stripbooks`, 120 prefixes, 0 errors, no login. Title + subtitle already index: enrolled, agent, ea, exam, part, 1, study, guide, individuals, 800, practice, questions, 3, full-length, 100-question, exams, plain-english, review, tax, year, 2026, individual, law. Each box adds only new words; no content word repeats across boxes.

| # | Keyword (box text) | Chars | Evidence (prefix → suggestion) |
|---|---|---|---|
| 1 | `irs special enrollment examination` | 34 | "irs enrolled agent" → *irs enrolled agent exam study guide 2026-2027*; "irs ea" → *irs ea exam study guide*; "special enrollment exam" → *special enrollment examination*. Buyers name the exam by its IRS name; none of these four words is in the title. |
| 2 | `see prep book 2027 2028` | 23 | "see exam" → *see exam prep 2026*; "ea exam" → *ea exam prep 2026-2027*; "enrolled agent b" → *enrolled agent book*; "enrolled agent 2027" → *enrolled agent 2027 2028*. 2027-2028 is the window this TY2026 edition is written for. |
| 3 | `preparer certification textbook` | 31 | "tax preparer certification" → *tax preparer certification study guide*; "tax preparer study" → *tax preparer study books*; "enrolled agent t" → *enrolled agent textbook*. (`tax` is a subtitle word, so it is already indexed.) |
| 4 | `federal income taxation form 1040` | 33 | "federal taxation" → *federal taxation 2027*; "income tax book" → *income tax book*; "form 1040" → *form 1040*. Part 1 is individual (Form 1040) taxation. |
| 5 | `course training workbook` | 24 | "tax preparation course" → *tax preparation course 2026*; "tax training" → *tax training for income tax professionals*; "tax preparer w" → *tax preparer workbook*; "enrolled agent w" → *enrolled agent workbook*. |
| 6 | `preparation professionals credential` | 36 | "tax preparation book" → *tax preparation book*; "tax training" → *...income tax professionals*; the description's audience line ("building toward the enrolled agent credential"). |
| 7 | `deductions credits capital gains amt qbi` | 40 | Chapter-topic words (Ch7-Ch10). Widens long-tail matches such as *capital gains tax book*, *tax credits book*, *AMT*. Weakest box by direct evidence. |

**Rejected.** *test bank* (reads as a question-bank claim); *flashcards*, *mug*, *cup*, *license frame*, *gifts* (formats/merch the book is not); *hock*, *gleim*, *fastforward academy* (competitor brands); *cpa reg* (a different exam); *afsp* (a different IRS program); *quick study* (a laminated-guide brand).

---

## Categories (3 per format): pick in the KDP picker, record the exact labels here

**Paperback (proposed; confirm labels in the picker):**
1. Books › Business & Money › Taxation (Personal or the nearest individual-tax node)
2. Books › Test Preparation › Professional (nearest professional-certification node)
3. Books › Test Preparation › Study Guides & Workbooks › Study Guides

**Kindle (closest equivalents):**
1. Kindle eBooks › Business & Money › Taxation
2. Kindle eBooks › Education & Teaching › Test Preparation › Professional
3. Kindle eBooks › Education & Teaching › Studying & Workbooks › Study Guides

---

## Pricing and rights

Print cost, large trim B&W: 1.00 + 0.017 × 359 = **$7.10** (read KDP's own figure on the page).

| Item | Setting |
|---|---|
| Paperback list price | **$39.99** (user, 2026-11-18): royalty 0.6 × 39.99 − 7.10 = **$16.89**; Expanded Distribution 0.4 × 39.99 − 7.10 = **$8.90** |
| Expanded Distribution | ON (as on CCMA/SIE/CRCST/EPA 608) |
| Kindle | **$12.99**, 70%, KDP Select: 0.7 × 12.99 = **$9.09** before the delivery fee |
| Territories | Worldwide |

---

## Paperback content settings

- ISBN: free KDP ISBN. Ink/paper: black and white, white. Trim 8.5 × 11. No bleed (interior). Glossy cover.
- Manuscript: `output/EA1-2026-KDP.pdf` (359 pages). Cover: `output/EA1-2026-Cover-Wrap-final.pdf` (own PDF, not Cover Creator).
- Spine = 359 × 0.002252 = **0.8085 in** (242 px); full size 18.0585 × 11.25 in = 5418 × 3375 px at 300 DPI. Spine text 0.26 in from the folds, 0.45 / 1.03 in from trimmed top/bottom; all front/back text ≥ 0.375 in from trim; barcode corner plain background, no white box.

## Kindle content settings

- Manuscript: `output/EA1-2026-Kindle.docx` (TOC filled by fix_docx_toc.py). Cover: `output/EA1-2026-Cover-eBook-final.jpg` (1978 × 2560). DRM: yes.
- Accessibility: figures carry alt text in the DOCX.

## AI-generated content questionnaire (both formats; KDP prefills from the last book — recheck after save)

| Question | Answer |
|---|---|
| Text | Yes — Entire work, with extensive editing — tool: Claude |
| Images | Yes — the cover (user-generated AI image, fitted by code) and the 6 code-drawn figures — with extensive editing — tool: ChatGPT / Claude |
| Translations | None |

## Pre-publish checklist

- [x] Paperback price picked: $39.99.
- [x] Right title row; page h1 reads the EA title; uploaded filenames start `EA1-2026-`.
- [x] Subtitle pasted exactly as above.
- [x] Description pasted; zero `<`/`>`; 7 keywords; 3 categories per format recorded here.
- [x] AI questionnaire set and re-checked after save on BOTH formats.
- [x] Print previewer: 0 issues; spine centred; barcode corner clear.
- [x] Kindle: DOCX uploaded and the "Uploaded on..." stamp read.
- [x] Pricing pages: user gave Publish OK (2026-11-18) before any pricing click.

---

## KDP state (2026-11-18)

Both formats **SUBMITTED, In review** (bookshelf, ~10:02 GMT / 15:32 IST). Live in up to 72 h.

| | Paperback | Kindle eBook |
|---|---|---|
| KDP title ID | `WDTBKCWYXZ7` | `A22JRMLMFVN94A` (linked to the paperback) |
| ISBN | 9798143786455 (free KDP ISBN, Independently published) | none |
| Files | `output/EA1-2026-KDP.pdf` (359 pp) + `output/EA1-2026-Cover-Wrap-final.pdf` (own cover, barcode box unchecked → KDP adds barcode) | `output/EA1-2026-Kindle.docx` ("Uploaded on November 18, 2026 09:55 AM GMT. File processing complete") + `output/EA1-2026-Cover-eBook-final.jpg`; 1.51 MB after conversion |
| Print setup | 8.5 × 11, B&W white, no bleed, glossy | DRM on; accessibility: all informative images have alt text |
| Price | $39.99 USD (other marketplaces converted) | $12.99 USD, 70%, KDP Select enrolled, worldwide |
| KDP figures | printing $7.10; royalty 60% = **$16.89**; Expanded Distribution ON, 40% = **$8.89** | delivery $0.23; royalty **$8.93** |
| Categories | Books › Business & Money › Taxation › Personal; Books › Test Preparation › Professional › Professional; Books › Test Preparation › Study Guides & Workbooks › Study Guides | Kindle Books › Business & Money › Taxation › Personal; Kindle Books › Education & Teaching › Test Preparation › Graduate & Professional › Professional; Kindle Books › Education & Teaching › Studying & Workbooks › Study Guides |
| AI questionnaire | Texts: Entire work, extensive editing (Claude); Images: One or a few, extensive editing (ChatGPT, Claude); Translations: None | same |
| Previewer | 0 issues (HasErrors=false); advisory only: KDP removed non-printable markup (hyperlinks) on pp. 354-358 — pages checked, render fine; KDP barcode sits in the reserved back corner | 0 spelling / 0 image issues; manuscript check shows the standard "Missing Table of Contents" advisory although the DOCX carries 204 TOC links and the previewer shows a TOC |

Territories: worldwide (both). Description: 3,967 chars counted by KDP including HTML.

### Interior re-upload 2026-11-26
Replaced the interior files only (internal-jargon fix; page count unchanged, covers untouched). Both formats were LIVE beforehand.
- Paperback `WDTBKCWYXZ7`: manuscript replaced with `output/EA1-2026-KDP.pdf` ("uploaded successfully"); previewer 359 pp, no issues, same advisory "removed non-printable markup" on pp. 354-358; Approved; pricing unchanged ($39.99, print $7.10, royalty $16.89, ED $8.89, worldwide); Published ~09:28 UTC.
- Kindle `A22JRMLMFVN94A`: manuscript replaced with `output/EA1-2026-Kindle.docx` ("Uploaded on November 26, 2026 09:28 AM GMT. File processing complete. Manuscript check complete."; 0 spelling/image issues; usual "Missing Table of Contents" advisory); cover kept; DRM yes; pricing unchanged ($12.99, 70%, $8.93, Select ON, worldwide); Published ~09:33 UTC.
- AI questionnaire re-read after upload on both: unchanged (Texts entire/extensive, Claude; Images one-or-few/extensive, ChatGPT+Claude; Translations none). "Confirm answers" boxes ticked.
- Bookshelf after publish: **both formats "Live — Updates in review"**.
