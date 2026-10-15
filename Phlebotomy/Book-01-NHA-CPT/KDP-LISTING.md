# KDP Listing: NHA Phlebotomy Exam Study Guide (Phlebotomy Book 1)

Prepared 2026-10-10 for plan Task 17 (Steps 1 and 2). Nothing here has been entered in KDP. Step 3 is the user's review of this file.

**Single source of truth for the three name fields:** `generate_book.py` (`TITLE`, `SUBTITLE`, `AUTHOR`, lines 49-54). `compose_cover.py` asserts its own `SUBTITLE` against the same string, and the interior title page (`output/NHACPT-KDP.pdf`, page 1) prints it. Edit one and you must edit all three, then rerun `qa/listing_consistency.py` (Step 2 below).

Built interior, measured 2026-10-10: **242 pages** (`pdfinfo`), 612 × 792 pt, which is 8.5 × 11 in.

---

## Book details (KDP fields)

| Field | Enter |
|---|---|
| Language | English |
| Title | `NHA Phlebotomy Exam Study Guide` |
| Subtitle | `Full-Color Review for the Certified Phlebotomy Technician (CPT) Exam, with 650 Practice Questions and 2 Full-Length Practice Exams` |
| Series | none. This book has no sibling in the phlebotomy line yet, and TEAS and HESI are different exams. |
| Edition number | blank. No year or edition appears on the cover or inside. |
| Author | `Leah` in the first-name box, `Brennan` in the last-name box |
| Other contributors (editor, illustrator) | leave empty |
| Publisher | blank, so the page reads "Independently published" |
| Primary marketplace | Amazon.com |

The subtitle is 130 characters. KDP allows 200 for title plus subtitle combined (31 + 130 = 161).

---

## Description

Paste it as plain text with no formatting. **3,122 characters** (Python `len()`, newlines counted). The KDP cap is 4,000. The text has **no `<` or `>` characters**. KDP rejects those as HTML tags, and escaping them does not help. It also has no "CPT®", no "NHA®" and no "CPT code". Every count is checked against the book in Step 2.

```
Get ready for the National Healthcareer Association® (NHA) Certified Phlebotomy Technician (CPT) exam with a study guide printed in full color. The book is organized around the five domains of NHA's current CPT test plan (introduced January 2026): Safety and Compliance, Patient Preparation, Routine Blood Collections, Special Collections, and Processing.

Chapters 2 through 8 each teach one area in plain language and end with a question set, so you can test a topic right after you study it. Chapter 2 builds the background that can surface anywhere on the test, from blood components and clotting to the veins of the arm and hand. Fourteen color figures show the order of draw, the common collection tubes by cap and additive, needle gauges, the bevel-up insertion angle, finger-stick and infant heel-stick sites, and the sequence for putting on and removing protective equipment.

What you get:

- 650 practice questions, all printed in the book
- 450 chapter questions: 30 on core knowledge, 109 on safety and compliance, 84 on patient preparation, 118 on routine blood collections, 50 on special collections and point-of-care testing, and 59 on specimen processing
- 2 full-length practice exams of 100 questions each, split across the five domains in the same proportions as the scored portion of the certification exam
- A written explanation for every one of the 650 answers, covering why the keyed choice works and where each of the three other choices goes wrong
- Practice exam answers grouped at the back, so the key is never on the page facing the questions
- A worksheet for scoring each practice exam by domain, so you can see which areas pull your total down
- A one-page tube and order-of-draw quick reference, plus a glossary of phlebotomy terms
- Three study schedules: a four-week plan, a two-week plan, and a one-weekend refresher

Chapter 1 explains the exam from the candidate's side: the number of items, the time limit, how the scaled score works, the eligibility routes, and what happens on test day. Fees and retake rules can change, so it tells you to confirm them on NHA's website before you register.

Nothing in the book needs a phone, an account, or an internet connection. There are no QR codes, access codes, downloads, or email sign-ups.

Written for students finishing a phlebotomy training program, for people who learned on the job and are now seeking the credential, and for anyone retaking the exam. The book is a study aid. It is not a substitute for a training program, supervised practice, or the written procedures at your workplace.

National Healthcareer Association® is a registered trademark of Assessment Technologies Institute, L.L.C. The names NHA and Certified Phlebotomy Technician (CPT) are used only to identify the certification exam this book helps you prepare for. This book is independent and is not affiliated with, sponsored by, or endorsed by the National Healthcareer Association or Assessment Technologies Institute, L.L.C. Each question was written for this book, and none is taken from the certification exam. Your result depends on your own preparation.
```

### Evidence for each claim

All checked on 2026-10-10 against `manuscript-publish/` and `output/NHACPT-KDP.pdf`.

| Claim in the description | Where it is true in the book |
|---|---|
| Five domains, organized around the current test plan (introduced January 2026) | PDF front matter "How this book is built": "follows the five content domains of NHA's current CPT test plan (introduced January 2026)". EXAM-FACTS §3: launched January 7, 2026. §5: domain names. |
| Full color, 14 figures (order of draw, tubes, gauges, bevel/angle, finger-stick, heel-stick, PPE sequence) | Figure Credits, PDF p242: F1 order of draw, F2 tubes by cap and additive, F13 needle gauges, F7 bevel up and 15-30°, F6 finger-stick site, F5 infant heel-stick, F10 donning and doffing, plus F3/F4 veins of arm and hand. 14 rows: 13 original, 1 Servier (modified). |
| Chapter 2 background: blood components, clotting, veins of arm and hand | Ch 2 "Core Knowledge" (PDF p10), with F3 antecubital veins, F4 hand veins and F12 hemostasis stages |
| 650 questions, all printed | `**Qn.**` stems: 450 in 02-08 plus 100 + 100 in 09/10. PDF stem count is 650 (Step 2). Front matter: "Every question is printed in this book." |
| 30 / 109 / 84 / 118 / 50 / 59 | Stems per file: 02 = 30, 03 = 109, 04 = 84, 05 + 06 = 58 + 60 = 118, 07 = 50, 08 = 59. `qa/domain_mix.py`: every chapter item carries its chapter's domain tag. |
| 2 × 100, same domain proportions as the scored portion | `qa/domain_mix.py manuscript-publish`: each exam is d1 26, d2 20, d3 28, d4 12, d5 14, matching EXAM-FACTS §5 (100 scored items) |
| Explanation for all 650 answers, covering every wrong option | 650/650 answer lines `**Qn: X**`; 650/650 contain "Why not the others" |
| Exam answers at the back | Front matter: "Their answers and explanations sit at the back of the book" |
| Score-by-domain worksheet, quick reference, glossary | Contents: Score-by-Domain Worksheet p233; Tube and Order-of-Draw Quick Reference p234; Glossary p235 |
| Four weeks / two weeks / one weekend | Front matter "Study plans" |
| Chapter 1 contents; confirm fees on NHA's site | Ch 1 "The Certification Exam Decoded"; copyright page: "Check nhanow.com before you register." |
| No phone, account, QR, downloads | Copyright page: "no downloads, links, access codes or email sign-ups, and nothing in it requires a phone or an account" |
| Study aid, not a substitute for training | Copyright page, same idea |
| Trademark paragraph | Verbatim from EXAM-FACTS §8 and spec §3 (USPTO Reg. 4707613) |

**Left out on purpose:** real or actual exam questions; anything official; a pass guarantee; any percent equivalent of the 390 scaled score; the exam fee; any NHA endorsement; any SME-reviewed or expert-reviewed claim (no outside SME pass has been done); superlatives; device or tube brand names; a year in the title.

---

## Keywords (7 boxes)

**Source.** amazon.com search-box autocomplete, books department, queried read-only on **2026-10-10**. Host `completion.amazon.com`, path `/api/2017/suggestions`, query parameters `client-info=amazon-search-ui`, `alias=stripbooks`, `site-variant=desktop`, `mid=ATVPDKIKX0DER`, `lop=en_US` and `prefix=` the text typed. The endpoint answered every request. It returns one suggestion per prefix. About 120 prefixes were tried:
- the bare stems "phlebotomy", "phlebotomy exam", "nha phlebotomy", "nha cpt", "phlebotomist", "certified phlebotomy technician" and "venipuncture";
- each of those stems followed by a single letter, a–z;
- longer phrases such as "phlebotomy certification exam" and "phlebotomy exam prep b".

| # | Keyword (box text) | Chars | Prefix typed → suggestion returned (2026-10-10) |
|---|---|---|---|
| 1 | `nha phlebotomy practice test book` | 33 | "nha phlebotomy p" and "nha phlebotomy practice" → *nha phlebotomy practice test book* |
| 2 | `phlebotomy exam prep book` | 25 | "phlebotomy exam p" → *phlebotomy exam prep*; "phlebotomy exam prep b" → *phlebotomy exam prep book* |
| 3 | `phlebotomy certification exam prep study guide` | 46 | "phlebotomy certification e" and "phlebotomy certification exam" → *phlebotomy certification exam prep*; "phlebotomy certification s" → *phlebotomy certification study guide* |
| 4 | `certified phlebotomy technician study guide book` | 48 | "certified phlebotomy technician s" → *certified phlebotomy technician study guide*; "certified phlebotomy technician b" → *certified phlebotomy technician book* |
| 5 | `phlebotomy technician exam prep` | 31 | "phlebotomy technician e" and "phlebotomy technician exam" → *phlebotomy technician exam prep* |
| 6 | `phlebotomy order of draw study` | 30 | "phlebotomy o" and "phlebotomy order of draw" → *phlebotomy order of draw study* |
| 7 | `phlebotomy test prep book venipuncture` | 38 | "phlebotomy test" and "phlebotomy test prep" → *phlebotomy test prep book*; "phlebotomy v" → *phlebotomy venipuncture* |

Every phrase describes something the book contains: an exam-prep book with practice tests, and order-of-draw and venipuncture teaching (Ch 5 and Ch 6, F1, F7). "NHA" appears only next to "phlebotomy", to name the exam. The keywords have no "CPT" on its own, no "CPT codes", no ® symbol and no superlatives.

**Suggestions seen and rejected:**
- **Years.** *nha cpt exam study guide 2026*, *nha phlebotomy exam study guide 2026-2027*, *phlebotomy exam 2026* and *phlebotomy practice test 2026* were rejected because the book carries no year.
- **Author and title names.** *phlebotomy exam review by ruth mccall* (an author) and *phlebotomy essentials* (a textbook title) were rejected.
- **Edition strings.** *phlebotomy exam eighth edition*, *phlebotomy textbook 4th edition* and *phlebotomy workbook and procedures manual 6th edition* were rejected.
- **Other exams.** *phlebotomy study guide ascp* and *phlebotomy study guide mca* name other certifying bodies.
- **Brands, and a competitor's count.** *phlebotomy quick study* is a brand of laminated guides. *nha phlebotomy 2700 questions* repeats a competitor's count.
- **A competitor's title.** *certified phlebotomy technician cpt - practice tests + study guide* reads as a competitor's title and uses "CPT" on its own.
- **Formats the book is not.** *nha phlebotomy flash cards*, *phlebotomist study cards*, *phlebotomy order of draw card* and *cpt phlebotomy study guide audible* describe formats this book is not. *certified phlebotomy technician textbook* was also rejected, because this is a review guide.
- **Merchandise.** Results such as kits, tube racks, badges, pins, sweaters and bags are not books.

---

## Categories (3 per format): to confirm in the KDP picker

These paths are proposals. KDP's picker needs the user's login, and the amazon.com product pages of two phlebotomy competitors (B0GL4JFWJN, B0HCRHB6NW) returned no Best Sellers Rank data to a read-only fetch on 2026-10-10. So the paths below are Amazon-style browse paths chosen to fit the content. **Each one is "to confirm in KDP picker"**: pick the closest existing path at upload and record what was actually chosen here.

Picker lessons from TEAS and HESI:
- TEAS found the "Test Prep › Professional › Nursing" path was a duplicate of another path.
- "Medical School Guides" was missing from the picker.
- Wording on the print side and the Kindle side differs.

**Paperback:**
1. **Books › Medical Books › Allied Health Professions › Medical Technology.** Phlebotomy is a laboratory-collection role, and this is where clinical-lab and phlebotomy titles sit. *To confirm in KDP picker*: a narrower "Phlebotomy" leaf may exist. If so, take it.
2. **Books › Medical Books › Test Preparation & Review.** This is a certification-exam review for a health-care credential. *To confirm in KDP picker.*
3. **Education & Teaching › Test Preparation › Study Guides** (Books store). This is the generic study-guide shelf. *To confirm in KDP picker.*

**Kindle:**
1. **Kindle eBooks › Medical eBooks › Allied Health Professions › Medical Technology.** *To confirm in KDP picker.*
2. **Kindle eBooks › Medical eBooks › Test Preparation & Review.** *To confirm in KDP picker.*
3. **Kindle eBooks › Education & Teaching › Studying & Workbooks › Study Guides.** *To confirm in KDP picker.*

**Fallbacks, if a path above is missing:**
- Medical Books › Allied Health Professions › General.
- Test Preparation › Professional (or Certification), if the picker offers a non-nursing professional-certification leaf.

Do not choose a Nursing path. This is not a nursing exam, and an unrelated placement would also mislead buyers.

---

## Pricing and rights

| Item | Setting |
|---|---|
| Paperback list price (US) | **$34.99** |
| Paperback print cost | Standard color, 8.5 × 11, 242 pp, using the formula that matched KDP on TEAS and HESI: 1.00 + 0.0402 × 242 = **$10.73** |
| Paperback royalty | 0.6 × 34.99 − 10.73 = 20.99 − 10.73 = **$10.27** per copy. KDP's own page may differ by a cent; read it there. |
| Expanded Distribution | **OFF**. At 40% it would pay about $3.27 a copy (13.996 − 10.728), and spec §8 rules it out for the color edition. |
| Australia (paperback) | **Excluded**. KDP does not offer standard-color paperbacks on Amazon.com.au. Leave the AU price unset. The Kindle edition still sells there. |
| Other paperback marketplaces | Let KDP set them from the US price, unless the user wants otherwise |
| Kindle list price | **$12.99** |
| Kindle royalty plan | **70%**. The royalty is $12.99 × 0.7 minus a delivery fee based on the converted file size; read the figure on KDP's page. If 70% is not offered at $12.99, stop and ask the user. Do not change the price. |
| KDP Select | **Enrolled** |
| Territories | Worldwide rights; all territories |
| Publishing rights | I own the copyright and hold the publishing rights |

Spec §8 estimated $9.34 at a planned 265 pages. The built book is 242 pages, so the royalty is now $10.27. That is still below the $12 HESI gate, a trade-off the user accepted when approving the spec at $34.99.

---

## Paperback content settings

- ISBN: free KDP ISBN
- Ink: **Standard color**. Paper: **white**.
- Trim size: **8.5 × 11 in**
- Cover finish: **Glossy**, which keeps the crimson and teal saturated
- Bleed setting: **No bleed**
- Manuscript: `output/NHACPT-KDP.pdf`, 242 pages
- Cover: your own print-ready PDF, `output/NHACPT-Cover-Wrap.pdf`. Do not use Cover Creator.
- Margins: mirrored, inside 0.875 in and outside 0.625 in (`kdp_style.css` lines 85-86). For a 242-page book, KDP's minimum gutter is 0.5 in.

**Cover-size arithmetic** (re-enter it in KDP's cover calculator at upload):
- Spine = 242 × 0.002252 = **0.545 in**
- Full width = 2 × 8.5 + 0.545 + 2 × 0.125 = **17.795 in**
- Height = 11 + 2 × 0.125 = **11.25 in**
- The wrap PDF should report about 1281.2 × 810 pt in `pdfinfo`. `compose_cover.py` refuses to build if `PAGE_COUNT` (242) differs from the interior PDF.

## Kindle content settings

- Manuscript: **`output/NHACPT-Kindle.docx`**. Upload the DOCX and **not** an EPUB. KDP has failed to convert several pandoc EPUBs.
- TOC fix already applied. Checked 2026-10-10: the DOCX has 106 `w:hyperlink w:anchor` entries and no empty `TOC \o` field. Any DOCX rebuild needs `/fix_docx_toc.py` rerun afterwards.
- Kindle cover: `output/NHACPT-Cover-eBook.jpg`, 1600 × 2560 (`compose_cover.EBOOK_PX`)
- DRM: leave KDP's default

---

## Files to upload

The paths are relative to `Phlebotomy/Book-01-NHA-CPT/`. The cover files were built 2026-10-10 at PAGE_COUNT 242 (cover C1, wrap audit ALL PASS).

| Format | Slot | File | Check before uploading |
|---|---|---|---|
| Paperback | Manuscript | `output/NHACPT-KDP.pdf` | `pdfinfo`: 242 pages, 612 × 792 pt |
| Paperback | Cover | `output/NHACPT-Cover-Wrap.pdf` | `pdfinfo` about 1281.2 × 810 pt (17.795 × 11.25 in), and the spine text sits between the folds |
| Kindle | Manuscript | `output/NHACPT-Kindle.docx` | DOCX, not EPUB. 3.3 MB. Upload this file and not the `.docx.bak` beside it. |
| Kindle | Cover | `output/NHACPT-Cover-eBook.jpg` | 1600 × 2560 RGB JPEG |

---

## AI-generated content questionnaire

**KDP fills this form in from the previous title (HESI).** Do not accept the prefill. Select each answer again on the **paperback and on the Kindle**. Save, reopen the page, and check that every field kept its value. Once before, the paperback reverted after saving.

Under KDP's Content Guidelines, anything an AI tool created counts as AI-generated **even after substantial human editing**. Content that a human created and AI only edited or checked counts as AI-assisted and is not disclosed.

| Question | Answer | Basis |
|---|---|---|
| Text: AI-generated? | **Yes** | Claude agents drafted the chapters, all 650 questions and every explanation. The work was then blind-solved, fact-checked against cited sources and edited. |
| Text: extent | **Entire work, with extensive editing** | The same as TEAS and HESI |
| Images: AI-generated? | **Yes** | See below |
| Images: extent | **One or a few, with extensive editing** | This is the smallest extent KDP offers. It matches the TEAS and HESI answers. |
| Tool(s) | **Claude** (Anthropic) | the only AI tool used |
| Translations | **None** | The book was written in English; nothing was translated. |

How the image answer was derived:
- **Interior figures, 14 in total** (Figure Credits, PDF p242):
  - 13 are original SVG figures drawn by code that Claude wrote (F1-F10 and F12-F14).
  - One, F11 (capillary network and vein valve), is a **Servier Medical Art** drawing (CC BY 4.0). It was made by a person and not by AI, and it is credited as modified because the labels and layout were changed.
  - Given the account's one-strike status, the safer reading counts code-drawn figures as AI-generated, which gives "Yes, one or a few".
- **Cover:**
  - The cover photo is a **real Pexels photograph** (photo 8460346, Los Muertos Crew; Pexels License; `cover/front-art-C1-SOURCE.txt`). It is not AI-generated.
  - All of the cover's type, bands and badge are drawn by code.
  - If the user picks a different photo, read that photo's `-SOURCE.txt` and confirm that it is a real photograph too.
- If the user judges that code-drawn figures count as AI-assisted, not AI-generated, the image answer becomes "No". **The user decides.** Until then, keep "Yes, one or a few", the answer TEAS and HESI gave.

Other questions on the form: Adult content: No. Low-content book: No. Large print: No.

---

## Pre-publish checklist

Each Approve and Publish click needs the **user's** go-ahead. This file does not authorize either one.

- [ ] **Right title, checked per row.** A bookshelf search for "phlebotomy" or "NHA" can also match other books whose metadata mentions those words. Take the paperback ID and the Kindle ID from the **same row**. On every setup page, confirm that the h1 or `#data-title` reads "NHA Phlebotomy Exam Study Guide" before uploading anything.
- [ ] **Uploaded filename check.** After each upload, the name KDP shows must begin with `NHACPT-`. A file with any other prefix means you are on the wrong title.
- [ ] Name fields match the Book details table character for character. Series, edition and publisher left empty.
- [ ] Description: paste it unformatted, then search the editor for `<` and `>` and find zero. KDP reports this error on the Pricing page, but it is a problem on the Details tab.
- [ ] 7 keywords entered as listed, each 50 characters or fewer.
- [ ] 3 categories chosen **in the picker** for each format, with the chosen paths written into this file.
- [ ] **AI questionnaire redone separately for paperback and Kindle**, using the table above (text: the whole book, extensively edited; images: the smallest extent, extensively edited; tool Claude; no translation). Save, reopen and re-check.
- [ ] Paperback setup per the content-settings section, then upload `output/NHACPT-KDP.pdf` and `output/NHACPT-Cover-Wrap.pdf`.
- [ ] **Read the "Uploaded on …" line after every upload.** Confirm the timestamp changed and the line reports successful processing, not "We couldn't convert". If a file chooser is cancelled, the old file stays without any message.
- [ ] **Print previewer: 0 issues.** Check the gutter and margins, the spine text centered between the fold lines, the barcode corner (bottom right of the back cover) free of text, 242 pages, and the figures in color. If any warning appears, stop and report it. Do not approve.
- [ ] **Approve moves on by itself.** Clicking Approve in the previewer can carry the title on to Pricing and toward review. Upload every final file before Approve, and never approve just to look around. **The user confirms the Approve click.** Afterwards, recheck the bookshelf status.
- [ ] **Pricing page: click nothing, not even Save as Draft, until the user gives the Publish OK.** Then set $34.99, check that the royalty reads about $10.27, turn Expanded Distribution OFF, and leave AU unset.
- [ ] Kindle: upload `output/NHACPT-Kindle.docx` (not an EPUB) and `output/NHACPT-Cover-eBook.jpg` with the main cover button. The second cover button belongs to the Japan marketplace. Read the "Uploaded on …" line: processing complete, manuscript check complete.
- [ ] Kindle previewer: figures in color, TOC links working, tables readable. A "Missing Table of Contents" notice is advisory only and still shows when the DOCX has a working TOC.
- [ ] Kindle pricing page: the same rule applies, no clicks before the Publish OK. Then set $12.99, 70%, KDP Select. Read the delivery fee and royalty.
- [ ] **The user confirms each Publish click, one format at a time.**
- [ ] Afterwards, record the title IDs, ISBN, ASIN, print cost and royalties in memory.

---

## Step 2: consistency check

Command: `python3 qa/listing_consistency.py`, run from the book root. Output from 2026-10-10:

The script parses the cover scripts with `ast` and does not run them. It exits 1 on any mismatch. Rerun it after any change to the subtitle, the cover, the description or the manuscript.

```
== Name fields
  [ok] cover SUBTITLE == generate_book.SUBTITLE
  [ok] KDP-LISTING subtitle == generate_book.SUBTITLE
  [ok] KDP-LISTING title == generate_book.TITLE  (NHA Phlebotomy Exam Study Guide)
  [ok] KDP-LISTING author == generate_book.AUTHOR  (Leah Brennan)
  [ok] PAGE_COUNT generate_book == compose_cover == 242
== 650 and '2 full-length' on every surface
  [ok] subtitle (generate_book/KDP field): '650 Practice Questions' + '2 Full-Length Practice Exams'
  [ok] cover_concepts SUB2_LINES: '650 Practice Questions' + '2 Full-Length Practice Exams'
  [ok] compose_cover_v2 SUB2_LINES: '650 Practice Questions' + '2 Full-Length Practice Exams'
  [ok] cover badge C1 (cover_concepts.BADGE)  (650 PRACTICE QUESTIONS)
  [ok] cover badge v2 (compose_cover_v2.BADGE_NUM)  (650)
  [ok] cover exam callout v2  (+ 2 FULL-LENGTH 100-QUESTION PRACTICE EXAMS)
  [ok] back cover WHAT'S INSIDE: 650 + 2 full-length x 100
== Description
  [ok] description block found
  [ok] description <= 4000 chars  (3122 chars)
  [ok] stated character count == len(description)  (stated 3122)
  [ok] description has 0 angle brackets  (< 0, > 0)
  [ok] description has no banned terms  (none)
  [ok] description: '650 practice questions'
  [ok] description: '2 full-length practice exams of 100 questions each'
  [ok] description chapter breakdown == manuscript  ([450, 30, 109, 84, 118, 50, 59])
  [ok] description breakdown sums: 450 + 2 x 100 = 650
  [ok] description: Fourteen figures
== manuscript-publish stems
  [ok] 02-core-knowledge.md: 30 stems  (want 30)
  [ok] 03-safety-and-compliance.md: 109 stems  (want 109)
  [ok] 04-patient-preparation.md: 84 stems  (want 84)
  [ok] 05-equipment-tubes-order.md: 58 stems  (want 58)
  [ok] 06-draw-capillary-complications.md: 60 stems  (want 60)
  [ok] 07-special-collections-poct.md: 50 stems  (want 50)
  [ok] 08-processing.md: 59 stems  (want 59)
  [ok] 09-practice-exam-1.md: 100 stems  (want 100)
  [ok] 09-practice-exam-1.md: heading says 100 questions
  [ok] 10-practice-exam-2.md: 100 stems  (want 100)
  [ok] 10-practice-exam-2.md: heading says 100 questions
  [ok] manuscript-publish total stems = 650  (want 650)
== Built PDF
  [ok] pdfinfo pages = 242  (want 242)
  [ok] PDF printed stems = 650  (want 650)
  [ok] PDF printed answer keys = 650  (want 650)
  [ok] PDF exam headings = 2 x ['100']
  [ok] PDF title page: 650 + 2 Full-Length
  [ok] PDF has no CPT®/NHA®/CPT code  (none)

listing_consistency: RESULT PASS
```

**Copy-independence check (2026-10-10):** `python3 qa/shared_runs.py 7 KDP-LISTING.md REF` gives **0 runs of 7 or more words** against the HESI listing and **0** against the TEAS listing. The whole file was scanned, not only the description.
