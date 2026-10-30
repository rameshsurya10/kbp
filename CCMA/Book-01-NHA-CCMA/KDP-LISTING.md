# KDP Listing: NHA CCMA Exam Study Guide 2027 (CCMA Book 1)

Prepared 2026-10-29. Nothing here has been entered in KDP. Every Approve and Publish click needs the user's go-ahead.

**Single source of truth for the three name fields:** `generate_book.py` (`TITLE`, `SUBTITLE`, `AUTHOR`). The interior title page (`output/CCMA2027-KDP.pdf`, page 1) prints them. The cover (`cover_wrap.py`) prints the title and a shortened subtitle with the same counts. After any change, rerun `qa/listing_consistency.py --final`.

Built interior, measured 2026-10-29: **398 pages** (`pdfinfo`), 612 × 792 pt (8.5 × 11 in), black ink.

---

## Book details (KDP fields)

| Field | Enter |
|---|---|
| Language | English |
| Title | `NHA CCMA Exam Study Guide 2027` |
| Subtitle | `900 Practice Questions, 2 Full-Length 150-Question Practice Exams and Plain-English Review for the Certified Clinical Medical Assistant Exam` |
| Series | none. Phlebotomy is a different exam; a series link can be added later if the NHA line grows. |
| Edition number | blank. The year is part of the title. |
| Author | `Leah` in the first-name box, `Brennan` in the last-name box |
| Other contributors | leave empty |
| Publisher | blank ("Independently published") |
| Primary marketplace | Amazon.com |

Title 30 characters + subtitle 139 = 169, under KDP's 200 combined.

---

## Description

Paste as plain text. **3,148 characters** (Python `len()`, newlines counted); KDP's cap is 4,000. No `<` or `>`, no "CCMA®", no "NHA®", no bare "CMA" and never "Certified Medical Assistant" (the AAMA's mark).

```
Get ready for the National Healthcareer Association® (NHA) Certified Clinical Medical Assistant (CCMA) exam with a study guide that teaches each topic in plain English and then tests it. The book follows NHA's published CCMA test plan, the exam version that went live in January 2024, and covers all seven of its domains: Foundational Knowledge and Basic Science; Anatomy and Physiology; Clinical Patient Care; Patient Care Coordination and Education; Administrative Assisting; Communication and Customer Service; and Medical Law and Ethics.

Fifteen review chapters each teach one part of the test plan and end with a question set, so you can check a topic the day you study it. Clinical Patient Care, more than half of the scored exam, gets eight chapters of its own: patient intake and vital signs, exam-room procedures, medication administration and injections, emergencies and records, infection control and safety, point-of-care and lab testing, phlebotomy, and EKG.

What you get:

- 900 practice questions, all printed in the book
- 600 chapter questions across the 15 review chapters
- 2 full-length practice exams of 150 questions each, split 15, 8, 84, 12, 12, 12 and 7 across the seven domains, the same counts as the scored part of the real exam
- A written explanation for every answer, covering why the keyed choice is right and where each of the other three choices goes wrong
- Each practice exam's answers and explanations in their own section after the exam, not mixed in with the questions
- Scoring worksheets that sort your misses by domain and point you to the chapters to review
- 10 original figures, including injection angles and sites, the order of draw, 12-lead EKG electrode placement and the parts of a normal EKG beat
- A Numbers to Know quick reference, 135 abbreviations with The Joint Commission's Do Not Use list, and a 250-term glossary
- Three study plans: six weeks, three weeks and ten days

Chapter 1 explains the exam from the candidate's side: 180 items, of which 150 are scored, a 3-hour limit, scaled scores from 200 to 500 with 390 to pass, the eligibility routes, testing options and a plan for test day. Fees and retake rules can change, so it tells you to confirm them on NHA's website before you register.

Nothing in the book needs a phone, an account or an internet connection. There are no QR codes, access codes or downloads.

Written for medical assisting students near the end of their program, for working medical assistants earning the credential, and for anyone retaking the exam. The book is a study aid. It does not replace a training program, supervised clinical practice or your workplace's written policies.

National Healthcareer Association® is a registered trademark of Assessment Technologies Institute, L.L.C. The names NHA and Certified Clinical Medical Assistant (CCMA) are used only to identify the exam this book helps you prepare for. The National Healthcareer Association is not affiliated with, and does not sponsor or endorse, this book. Every question was written for this book, and none is taken from the certification exam. Your result depends on your own preparation.
```

### Evidence for each claim

Checked 2026-10-29 against `manuscript-publish/` and `output/CCMA2027-KDP.pdf`.

| Claim | Where it is true in the book |
|---|---|
| Follows NHA's published test plan; live January 2024; seven domains (names) | Ch 1 "Which version this book covers" and "The seven domains" table (domain names verbatim from the test plan) |
| 15 review chapters, each ending with questions; 8 for Clinical Patient Care | Chapters 2–16 = 15; Ch 1 table: 3A–3F taught in Ch 5–12 (8 chapters) |
| 900 / 600 / 2 × 150 | `strip_verify.py` EXPECTED_TOTALS 900/900/0; stems per file (Step 2) |
| Exam split 15/8/84/12/12/12/7 = scored counts | `qa/domain_mix.py --strict`: both exams at exact quotas; Ch 1 table |
| Explanation for every answer incl. every wrong option | 900/900 answer lines carry "Why not the others" |
| Exam answers after each exam | `generate_book.py` EXAM_KEYED_FILE: "Answers and Explanations: Practice Exam N" follows each exam |
| Scoring worksheets by domain → chapters | Back matter "Scoring" with the domain → chapter map (TOC p369) |
| 10 original figures (named ones) | Figure Credits F2, F3, F7, F8, F9 (all "Original illustration by the author") |
| Numbers to Know, 135 abbreviations + TJC Do Not Use, 250-term glossary | Back matter (TOC p371, p377, p381) |
| Six-week / three-week / ten-day plans | Front matter "Study plans" |
| Ch 1 facts (180/150, 3 h, 200–500, 390, eligibility, test day; confirm fees) | Ch 1 "The exam at a glance", "Who can sit", "A test-day plan"; fee row says "confirm on nhanow.com" |
| No phone/account/downloads | Front matter: "Every question is printed here. There is nothing to download, no access code and no account to create." |
| Study aid, not a substitute | Front matter disclaimer paragraph |
| Trademark lines | EXAM-FACTS §9 / copyright page wording |

**Left out on purpose:** "official", "real exam questions", pass guarantees, pass rates, the fee, any NHA endorsement, any expert-reviewed claim (no outside clinical review has been done), superlatives, the AAMA credential name.

---

## Keywords (7 boxes)

**Source.** amazon.com search-box autocomplete (books), read-only, **2026-10-29**: `completion.amazon.com/api/2017/suggestions`, `alias=stripbooks`, `mid=ATVPDKIKX0DER`; 142 prefixes (the stems "ccma", "ccma exam", "nha ccma", "clinical medical assistant", "medical assistant exam", "medical assistant certification" and others, plus a–z after five of them).

**House rule (gate):** no keyword repeats a title/subtitle word (Amazon already indexes those), so *nha ccma study guide*, *ccma practice test* and *ccma exam prep* (the top suggestions) are covered by the title and subtitle themselves.

| # | Keyword (box text) | Chars | Basis (prefix → suggestion) |
|---|---|---|---|
| 1 | `prep book with answer key and rationales` | 40 | "ccma w" → *ccma workbook with answer key*; "nha ccma e" → *nha ccma exam prep book* |
| 2 | `assisting certification test prep book` | 38 | "medical assisting" → *medical assisting …*; "medical assistant certification s" → *medical assistant certification study book* |
| 3 | `test workbook with explanations` | 31 | "ccma t" → *ccma triple nha test work book*; "ccma w" → *ccma workbook with answer key* |
| 4 | `ma certification book` | 21 | "medical assistant certification b" → *medical assistant certification book* |
| 5 | `quick reference numbers to know` | 31 | "ccma q" → *ccma quick reference*; "ccma r" → *ccma reference cards* |
| 6 | `ekg phlebotomy injections vital signs` | 37 | topic terms for Ch 7, 11, 12 and 5 (not a suggestion; describes content) |
| 7 | `allied health certification prep` | 32 | "medical assistant certification e" → *medical assistant certification exam book* (broader shelf term) |

Every phrase describes the book: answer explanations for all 900 items, scoring and test practice, a Numbers to Know page, and chapters on EKG (Ch 12), phlebotomy (Ch 11), injections (Ch 7) and vital signs (Ch 5).

**Seen and rejected:** merchandise (badge reels, stoles, patches, jackets, lapel pins, decor, kits, clothes, gifts, frames); other formats (flash cards, reference cards, pocket guide, textbook); years (*medical assistant exam prep 2026*); edition strings (*medical assisting 10th edition*); a likely brand/title (*ccma triple nha test work book* used only for the word "test workbook"); anything with "CMA" (AAMA mark).

---

## Categories (3 per format): to confirm in the KDP picker

These are proposals; pick the closest existing path in KDP's picker and write the actual choice here.

**Paperback:**
1. Books › Medical Books › Allied Health Professions › Medical Assistants (if no such leaf: Allied Health Professions › General)
2. Books › Medical Books › Test Preparation & Review
3. Books › Education & Teaching › Test Preparation › Study Guides

**Kindle:**
1. Kindle eBooks › Medical eBooks › Allied Health Professions (Medical Assistants leaf if offered)
2. Kindle eBooks › Medical eBooks › Test Preparation & Review
3. Kindle eBooks › Education & Teaching › Studying & Workbooks › Study Guides

Do not choose a Nursing or Phlebotomy-only path.

---

## Pricing and rights

| Item | Setting |
|---|---|
| Paperback list price (US) | **$36.99** (user chose "36" at the pricing page, 2026-10-29) |
| Print cost | **$7.77** as shown by KDP (large trim 8.5 × 11 B&W = 1.00 + 0.017 × 398; the 0.012 rate is for small trims only) |
| Paperback royalty | KDP page: **$14.43** per Amazon copy (60% × 36.99 − 7.77) |
| Expanded Distribution | **User decides.** At 40% it pays 13.20 − 5.78 = **$7.42** per copy sold through other stores and libraries (same as the "$7" seen on SIE). It does not lower the $14.02 Amazon royalty. SIE has it ON. |
| Other paperback marketplaces | KDP sets them from the US price |
| Kindle list price | **$12.99**, 70% royalty, **KDP Select enrolled** |
| Territories | Worldwide rights, all territories |

---

## Paperback content settings

- ISBN: free KDP ISBN
- Ink and paper: **Black and white interior, white paper**
- Trim: **8.5 × 11 in**; Bleed: **No bleed** (interior); Cover finish: **Glossy**
- Manuscript: `output/CCMA2027-KDP.pdf` (398 pages)
- Cover: own print-ready PDF `output/CCMA2027-Cover-Wrap.pdf`. Not Cover Creator.

**Cover-size arithmetic** (re-enter in KDP's cover calculator at upload): spine = 398 × 0.002252 = **0.896 in**; full width = 2 × 8.5 + 0.896 + 0.25 = **18.146 in**; height **11.25 in**. The wrap PDF reads 1306.8 × 810.24 pt (18.15 × 11.253 in, one pixel of rounding). `cover_wrap.py` refuses to build if its PAGE_COUNT differs from the interior PDF; `output/cover-audit.json` shows 0 violations (text safe zones, spine text 0.10 in from folds and 0.375 in from trim, barcode corner clear).

## Kindle content settings

- Manuscript: **`output/CCMA2027-Kindle.docx`** (not EPUB). TOC fixed: 240 `w:hyperlink w:anchor` entries, no empty `TOC \o` field. Do not upload the `.docx.bak`.
- Cover: `output/CCMA2027-Cover-eBook.jpg`, 1600 × 2560
- DRM: KDP default

---

## Files to upload

| Format | Slot | File | Check |
|---|---|---|---|
| Paperback | Manuscript | `output/CCMA2027-KDP.pdf` | 398 pages, 612 × 792 pt |
| Paperback | Cover | `output/CCMA2027-Cover-Wrap.pdf` | 1306.8 × 810.24 pt |
| Kindle | Manuscript | `output/CCMA2027-Kindle.docx` | DOCX, not EPUB |
| Kindle | Cover | `output/CCMA2027-Cover-eBook.jpg` | 1600 × 2560 RGB JPEG |

---

## AI-generated content questionnaire

**KDP prefills this from the previous title (SIE).** Re-select every answer on the paperback AND the Kindle; save, reopen, re-check.

| Question | Answer | Basis |
|---|---|---|
| Text AI-generated? | **Yes** | Claude agents drafted chapters, all 900 questions and explanations; then blind-solved, source-checked and edited |
| Text extent | **Entire work, with extensive editing** | same as SIE / Phlebotomy |
| Images AI-generated? | **Yes** | 10 interior figures are SVG drawn by code Claude wrote (safer reading, as on prior books) |
| Images extent | **One or a few, with extensive editing** | smallest extent offered |
| Tool | **Claude** (Anthropic) | |
| Translation | **None** | |

Cover: a real Pexels photograph (photo 7723510, Pexels License, `cover/front-art-CLIP-SOURCE.txt`), not AI; all cover type, shapes, icons and the clipboard checklist are drawn by code. Adult content: No. Low-content: No. Large print: No.

---

## Pre-publish checklist

- [ ] Right title per bookshelf row; every setup page's h1 reads "NHA CCMA Exam Study Guide 2027" before uploading.
- [ ] Uploaded filenames begin with `CCMA2027-`.
- [ ] Name fields character for character; series, edition, publisher empty.
- [ ] Description pasted unformatted; zero `<` / `>` in the editor.
- [ ] 7 keywords; 3 categories per format chosen in the picker and written back here.
- [ ] AI questionnaire redone for both formats (not the SIE prefill).
- [ ] Paperback: B&W, white, 8.5 × 11, no bleed, glossy; upload PDF + wrap; read the "Uploaded on…" line.
- [ ] Print previewer: 0 issues; spine centred; barcode corner clear; 398 pages. Any warning → stop.
- [ ] **Approve auto-advances**: upload all final files first; the user confirms the Approve click.
- [ ] **Pricing page: click nothing (not even Save as Draft) until the user's Publish OK.** Then $32.99, royalty ≈ $14.02, Expanded Distribution per the user's answer.
- [ ] Kindle: DOCX + eBook JPG (main cover button, not the Japan one); previewer: TOC links, tables, figures.
- [ ] Kindle pricing: same no-click rule; $12.99, 70%, KDP Select.
- [ ] **User confirms each Publish click, one format at a time.** Then record IDs, ISBN, ASIN, print cost, royalties in memory.

---

## Step 2: consistency check

`python3 qa/listing_consistency.py --final` from the book root. Output from 2026-10-29:

```
== Prerequisites
== Name fields
  [ok] cover front subtitle states the KDP subtitle's counts  (900 practice questions 2 full-length 150-question practice exams plain-english review)
  [ok] KDP-LISTING subtitle == generate_book.SUBTITLE
  [ok] KDP-LISTING title == generate_book.TITLE  (NHA CCMA Exam Study Guide 2027)
  [ok] no dollar figures in title/subtitle
  [ok] KDP-LISTING author == generate_book.AUTHOR  (Leah Brennan)
  [ok] PAGE_COUNT generate_book == cover_wrap == pdfinfo 398  (generate_book 398, cover_wrap 398)
== 900 and '2 full-length' on every surface
  [ok] subtitle: '900 Practice Questions' + '2 Full-Length Practice Exams'
  [ok] cover badge/seal count (cover_concepts.N_ITEMS)  ({'N_ITEMS': 900, 'EXAM_LEN': 150})
  [ok] back cover: 900 + 600 chapter + 2 full-length x 150
  [ok] front clipboard checklist count  (900 Practice Questions)
  [ok] final cover files built  (both present)
  [ok] strip_verify EXPECTED_TOTALS == 900/900/0  ({'stems': 900, 'keys': 900, 'flash': 0})
== Description
  [ok] description block found
  [ok] description <= 4000 chars  (3148 chars)
  [ok] stated character count == len(description)  (stated 3148)
  [ok] description has 0 angle brackets  (< 0, > 0)
  [ok] description has no banned terms  (none)
  [ok] description has no dollar sign (account posture)
  [ok] description: allowed test-plan claim present
  [ok] description: disclaimer line present
  [ok] description: '900 practice questions' == strip_verify stems 900
  [ok] description: exam split '15, 8, 84, 12, 12, 12 and 7' == EXAM_MIX
  [ok] description: '2 full-length practice exams of 150 questions each'
  [ok] description: '600 chapter questions'
  [ok] allocation sums: 600 + 2 x 150 = 900
== Keywords
  [ok] 7 keywords in the keyword table  (7)
  [ok] keyword 'prep book with answer key and rationales': no title/subtitle word, <= 50 chars, stated length right  (40 chars)
  [ok] keyword 'assisting certification test prep book': no title/subtitle word, <= 50 chars, stated length right  (38 chars)
  [ok] keyword 'test workbook with explanations': no title/subtitle word, <= 50 chars, stated length right  (31 chars)
  [ok] keyword 'ma certification book': no title/subtitle word, <= 50 chars, stated length right  (21 chars)
  [ok] keyword 'quick reference numbers to know': no title/subtitle word, <= 50 chars, stated length right  (31 chars)
  [ok] keyword 'ekg phlebotomy injections vital signs': no title/subtitle word, <= 50 chars, stated length right  (37 chars)
  [ok] keyword 'allied health certification prep': no title/subtitle word, <= 50 chars, stated length right  (32 chars)
== manuscript-publish stems
  [ok] 02-health-care-systems-terminology.md: 30 stems  (want 30)
  [ok] 03-pharmacology-nutrition-psychology.md: 30 stems  (want 30)
  [ok] 04-anatomy-physiology-disease.md: 32 stems  (want 32)
  [ok] 05-intake-vital-signs.md: 56 stems  (want 56)
  [ok] 06-exam-room-procedures.md: 40 stems  (want 40)
  [ok] 07-medication-administration.md: 44 stems  (want 44)
  [ok] 08-emergencies-orders-ehr.md: 28 stems  (want 28)
  [ok] 09-infection-control-safety.md: 60 stems  (want 60)
  [ok] 10-poct-laboratory.md: 36 stems  (want 36)
  [ok] 11-phlebotomy.md: 48 stems  (want 48)
  [ok] 12-ekg.md: 24 stems  (want 24)
  [ok] 13-care-coordination-education.md: 48 stems  (want 48)
  [ok] 14-administrative-assisting.md: 48 stems  (want 48)
  [ok] 15-communication-customer-service.md: 48 stems  (want 48)
  [ok] 16-law-ethics.md: 28 stems  (want 28)
  [ok] 17-practice-exam-1.md: 150 stems  (want 150)
  [ok] 17-practice-exam-1.md: heading says 150 questions
  [ok] 18-practice-exam-2.md: 150 stems  (want 150)
  [ok] 18-practice-exam-2.md: heading says 150 questions
  [ok] manuscript-publish total stems = 900  (want 900 = strip_verify 900)
== Built PDF
  [ok] KDP-LISTING states pdfinfo pages = 398  (398)
  [ok] PDF printed stems = 900  (want 900)
  [ok] PDF printed answer keys = 900  (want 900)
  [ok] PDF exam headings = 2 x ['150']
  [ok] PDF title page: 900 + 2 Full-Length
  [ok] PDF has no NHA-approved / official / CCMA® / NHA®  (none)

listing_consistency: RESULT PASS
```
