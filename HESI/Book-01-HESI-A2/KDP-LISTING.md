# KDP Listing: HESI A2 Study Guide (Book 1)

**Consistency rule:** the cover (`compose_cover.py`: `TITLE`, `SUBTITLE`, `AUTHOR`), the interior title page (`output/HESIA2-KDP.pdf` p1) and the KDP fields below all read **HESI A2 Study Guide · Full-Color Review, 800 Practice Questions & a Full-Length Practice Exam · Leah Brennan**. If one changes, change all three.

Checked 2026-10-05 against the built files: the PDF title page (pdftotext p1) and `compose_cover.py` lines 40-42 match character for character. The PDF is **296 pp** (`pdfinfo`), letter size (612 × 792 pt = 8.5 × 11 in).

---

## Title and subtitle (KDP fields)

- **Title:** `HESI A2 Study Guide`
- **Subtitle:** `Full-Color Review, 800 Practice Questions & a Full-Length Practice Exam`
- **Author:** Leah Brennan (first name `Leah`, last name `Brennan`)
- **Contributors:** none
- **Publisher:** leave blank (as TEAS did; KDP then shows "Independently published")
- **Series:** none. Do NOT link to the TEAS book as a series; it is a different exam.
- **Edition number:** leave blank. There is no edition year anywhere in the book or on the cover.
- **Language:** English
- **Primary marketplace:** Amazon.com

---

## Description (paste as plain text; NO angle brackets of any kind)

**2093 characters** (Python `len()` of the block below, newlines included; KDP limit 4,000). Contains no `<` or `>`. Written fresh: a 6-word-shingle comparison against the TEAS description finds overlap only inside the required trademark sentence ("which does not sponsor or endorse this product").

```
Prepare for the seven academic sections of the HESI A2 nursing admission exam with one full-color book: Mathematics, Reading Comprehension, Vocabulary and General Knowledge, Grammar, Biology, Chemistry, and Anatomy and Physiology.

Every chapter explains the core ideas in plain language and works through examples before you practice. Dosage math, unit conversions and 24-hour time are worked out by hand, so you are ready whether or not your program turns on the on-screen calculator. The science chapters use full-color medical illustrations to show cells, organs and body systems.

Inside this book:

- 800 original practice questions, all printed on the page
- 490 chapter questions: 85 each for Math, Reading, Vocabulary and Grammar, and 50 each for Biology, Chemistry, and Anatomy and Physiology
- A 310-question full-length practice exam that matches the official question count for each section (55 each in Math, Reading, Vocabulary and Grammar; 30 each in Biology, Chemistry, and A&P), with the recommended time for each section
- A worked explanation for every answer that also shows where each incorrect option goes wrong
- Medical illustrations from Servier Medical Art (CC BY 4.0, credited in the book) plus original diagrams
- A formula and conversion sheet and a vocabulary list for last-minute review
- Study plans for six weeks, two weeks, or a single weekend

Written for anyone applying to a nursing or health-science program that requires the HESI A2. Chapter 1 explains how the sections are sized, timed and reported, and why you should check with your own program: each school picks the sections you take and sets the score it requires.

There are no QR codes, logins, or online extras. Physics is not covered, so if your program lists a physics section, plan to study it from another source.

About this book: it is published independently. HESI® is a registered trademark of Elsevier Inc., which does not sponsor or endorse this product. Every question was written for this book; none is an item from a real HESI exam, and no study guide can promise a specific result.
```

Claim evidence (checked 2026-10-05 in `manuscript-publish/` and the built PDF):

| Claim | Evidence |
|---|---|
| Seven academic sections, Chapters 2-8 | PDF contents page: Ch 2 Mathematics ... Ch 8 Anatomy and Physiology |
| 800 questions | `**Qn.**` stems: 85+85+85+85+50+50+50 = 490 (Ch 2-8) + 310 (Ch 9) = 800 |
| 310-question exam at the official counts, with recommended times | `09-practice-exam.md` intro and section headings (55/55/55/55/30/30/30; "recommended time 50 minutes" etc.), matching EXAM-FACTS.md section 2 (Elsevier brochure) |
| Explanation for every answer, including wrong options | 800/800 answer-key lines, 800/800 contain "Wrong paths" |
| Calculator wording | Ch 1 "The calculator": "available for Mathematics when your program enables it" (EXAM-FACTS PRIMARY) |
| Dosage math, conversions, 24-hour time by hand | Ch 2 (dosage x5, 24-hour/military x14) and the back-matter sheet (Dosage and flow rate; Military time) |
| Servier art, CC BY 4.0, credited; original diagrams | Figure Credits p295: 18 Servier (modified) + 8 original figures |
| Formula and conversion sheet; vocabulary list | Contents: p293 and p294 |
| Study plans: six weeks / two weeks / weekend | front matter table headers "Six weeks | Two weeks | Weekend" |
| Each school picks sections and sets the score | Ch 1 "Your program chooses the sections", "How scoring is reported" |
| No QR codes, no online content | front matter: "Everything is printed here, and there are no QR codes." |
| Physics not covered | No physics chapter; EXAM-FACTS section 5 (physics not in any Elsevier document; excluded) |
| Trademark sentence | verbatim from EXAM-FACTS section 6 (USPTO Reg. 3424996, Elsevier Inc.) |

Deliberately absent: "real/actual exam questions", any pass or score guarantee, any universal cutoff figure, any Elsevier endorsement, any SME/nurse/expert-reviewed claim, any year or edition claim.

---

## 7 keywords (KDP backend)

Source: amazon.com search autocomplete, `https://completion.amazon.com/api/2017/suggestions?alias=stripbooks&prefix=...&mid=ATVPDKIKX0DER&lop=en_US&site-variant=desktop&client-info=amazon-search-ui`, queried read-only on 2026-10-05 for 60 prefixes (the brief's list plus single-letter continuations of "hesi a2 "). Rules applied, as for TEAS:

- no brand or competitor names (Kaplan, McGraw Hill, Pocket Prep, Mometrix, Smart Edition) and no "Elsevier";
- no titles of Elsevier's own review book ("admission assessment exam review, 6th ed" was suggested and rejected);
- no years ("2026-2027", "2027-2028" were suggested and rejected: the book carries no year);
- nothing the book lacks or other exams it does not cover ("coloring book", "pocket prep", "nln pax-rn, psb-rn, teas" rejected);
- each box 50 characters or fewer; title words ("study guide", "full-color") not repeated.

| # | Keyword | Chars | Autocomplete evidence (prefix → suggestion) |
|---|---|---|---|
| 1 | `hesi a2 practice test question book` | 35 | "hesi a2 practice" → *hesi a2 practice question book*; "hesi practice" → *hesi practice test* |
| 2 | `hesi exam practice entrance exam study book` | 43 | "hesi exam" → *hesi exam practice*; "hesi entrance exam s" → *hesi entrance exam study book* |
| 3 | `hesi a2 test prep book and workbook` | 34 | "hesi a2 t" → *hesi a2 test prep book*; "hesi a2 w" → *hesi a2 workbook* |
| 4 | `hesi a2 vocabulary and grammar review` | 36 | "hesi a2 vocab" / "hesi a2 v" → *hesi a2 vocabulary*; "hesi a2 grammar" → *hesi a2 grammar* |
| 5 | `hesi a2 math and reading english` | 31 | "hesi a2 math" → *hesi a2 math*; "hesi a2 read" / "hesi a2 r" → *hesi a2 reading english* |
| 6 | `hesi a2 anatomy and physiology biology chemistry` | 48 | "hesi a2 anatomy" → *hesi a2 anatomy and physiology* ("hesi a2 bio" and "hesi a2 chem" returned no suggestion; the words are added because the book has those chapters) |
| 7 | `hesi a2 nursing entrance exam book` | 34 | "hesi a2 e" → *hesi a2 entrance exam book*; "hesi a2 n" → *hesi a2 nursing book*; "nursing entrance exam b" → *nursing entrance exam book* |

Not used, but available if the user wants a swap: *hesi a2 full color* ("hesi a2 full") and *hesi study guide color* ("hesi study") are true of the book, but "full-color" is already in the subtitle. *nursing school entrance exam prep book* is TEAS's keyword #2; it is kept off HESI so the two books do not compete for the same phrase.

---

## 3 categories (to verify in the picker at upload)

KDP's picker needs the user's login, so these are **proposals to verify in the picker at upload**. A live amazon.com search page for HESI books could not be read from here (the page returned no product data), so the proposals follow the paths TEAS actually used on 2026-09-30 (from project_teas_book1.md), which serve the same buyer. Whether HESI shares TEAS's categories is the user's call.

Known picker traps from TEAS: "Test Prep › Professional › Nursing" turned out to be a duplicate path, and "Medical School Guides" was not available in the picker. Do not plan around either.

**Paperback, primary 3:**
1. **Medical › Nursing › Reviews & Study Guides.** The core fit for a nursing-admission exam book (TEAS slot 1).
2. **Study Aids › Test Prep › College Entrance** (picker wording may be "Test Prep › College Entrance"). The HESI A2 is an entrance exam for nursing programs (TEAS slot 2).
3. **Study Aids › Study Guides & Workbooks › Study Guides.** (TEAS slot 3.)

**Alternates (2):**
- A. **Medical › Nursing › Test Preparation & Review**, if the picker offers it for print (TEAS used this path on the Kindle side).
- B. **Medical › Anatomy** or **Medical › Allied Health Services › General**, only if the user prefers a science or allied-health shelf over a third test-prep slot.

**Kindle (TEAS's Kindle paths, for reference):** Medical eBooks › Nursing › Test Preparation & Review; Test Prep › College & University › College Entrance; Studying & Workbooks › Study Guides.

---

## Pricing

| Format | List price | Royalty |
|---|---|---|
| Paperback | **$41.99** | 60% of list minus print cost. Print cost (standard colour, 8.5 × 11, US rate used for TEAS: $1.00 + $0.0402/page) = 1.00 + 0.0402 × 296 = **$12.90**. Royalty = 0.6 × 41.99 − 12.90 = 25.19 − 12.90 = **$12.29**. (The same formula gave $12.57 for TEAS's 289 pp; KDP showed $12.58, so allow ±1 cent.) Confirm on KDP's Pricing page. |
| Paperback, Expanded Distribution | same list price | 40% of list minus print cost = 16.80 − 12.90 ≈ **$3.90**/copy |
| Kindle eBook | **$12.99** | **70%** band, as TEAS received at $12.99 (TEAS royalty $8.66 after a $0.62 delivery fee on 4.13 MB). KDP Select: **YES**. The HESI DOCX is 8.7 MB before conversion; read the actual converted size, delivery fee and royalty on KDP's page. If KDP does not offer 70% at this price, stop and ask the user before changing the price. |

**Expanded Distribution: ON, as TEAS did,** provided the minimum list price allows it. Expected minimum with Expanded ON is about print cost / 0.4 = 12.90 / 0.4 ≈ $32.25, which is below $41.99. **If KDP's Pricing page shows a minimum above $41.99 with Expanded ON, turn Expanded OFF; do not raise the price.**

**AU paperback: EXCLUDED.** KDP reports "Standard color paperbacks are currently not available in Amazon.com.au" (seen on TEAS). Set no AU paperback price and accept that the paperback does not list in AU. The Kindle edition still sells in AU.

---

## Paperback settings

- ISBN: free KDP ISBN
- Print options: **Standard color** ink, **white** paper
- Trim: **8.5 × 11 in**
- Bleed: **No bleed**
- Cover finish: **Glossy**, as TEAS (keeps the royal blue and gold saturated); matte is acceptable if the user prefers
- Pages: **296** (`pdfinfo output/HESIA2-KDP.pdf`)
- Cover: upload your own print-ready PDF (not Cover Creator)

### Cover-calculator check

KDP cover calculator, inputs: paperback, 8.5 × 11, standard colour, white paper, 296 pages.

- Spine = 296 × 0.002252 in = **0.6666 in**
- Full cover width = 0.125 + 8.5 + 0.6666 + 8.5 + 0.125 = **17.917 in**; height = 0.125 + 11 + 0.125 = **11.25 in**
- Built file `output/HESIA2-Cover-Wrap-P.pdf`: `pdfinfo` page size 1290 × 810 pt = **17.917 × 11.250 in**. Matches.
- Re-enter the numbers in KDP's own calculator at upload and compare before uploading.

## Kindle settings

- DRM: leave the default (TEAS: on)
- Kindle manuscript: **DOCX**. Do NOT upload an EPUB; KDP silently fails to convert some pandoc EPUBs.
- Kindle cover: upload the JPG

---

## Files to upload

Paths are relative to `HESI/Book-01-HESI-A2/`.

| Asset | Path | Spec / check |
|---|---|---|
| Paperback interior | `output/HESIA2-KDP.pdf` | 296 pp, 8.5 × 11 |
| Paperback cover | `output/HESIA2-Cover-Wrap-P.pdf` | 17.917 × 11.250 in, spine 0.6666 in |
| Kindle manuscript | `output/HESIA2-Kindle.docx` | DOCX, NOT EPUB. 8.7 MB. Checked 2026-10-05: 108 `w:hyperlink w:anchor` TOC entries and no leftover empty `TOC \o` field, so `fix_docx_toc.py` has been applied. If the DOCX is ever rebuilt, run `/fix_docx_toc.py` again. |
| Kindle cover | `output/HESIA2-Cover-eBook-P.jpg` | 1600 × 2560 |

---

## AI-content questionnaire: answer it FRESH on BOTH formats (KDP pre-fills it from the previous title)

KDP's definition (Content Guidelines, https://kdp.amazon.com/en_US/help/topic/G200672390, quoted in the TEAS listing): content "created by an AI-based tool" is AI-generated "even if you applied substantial edits afterwards"; AI-assisted content (you created it, AI only edited or checked it) does not need disclosing.

- **Text: YES, AI-generated.** Extent: **the entire work, with extensive editing.** Tool: **Claude** (Anthropic). Chapters, all 800 items and all explanations were drafted by Claude agents, then blind-solved, fact-checked and edited.
- **Images: YES, AI-generated, at the SMALLEST extent option ("one or a few").** Tool: **Claude.** This copies TEAS's actual answer (project_teas_book1.md: "images = one or a few; tool Claude"; TEAS listing: "disclose at the SMALLEST extent option"). Reasoning, same as TEAS:
  - 18 interior figures are Servier Medical Art (human-made, CC BY 4.0, credited p295): **not AI**.
  - 8 interior figures ("Original illustration by the author", p295) are SVG **drawn by code that Claude wrote**; the cover art (S-curve, gold ribbon, medallion) and type are drawn by code; no photo. On a one-strike account the conservative reading treats the code-drawn figures as covered by a YES at the smallest extent.
  - If the user decides code-drawn diagrams are AI-assisted rather than AI-generated, the answer changes to "No" for images. That is the user's call; the default here is TEAS's YES / "one or a few".
- **Translations: None.**
- **KDP prefills these answers from the last book you published** (TEAS). The prefill may happen to match, but do not accept it unread: re-select every answer on the paperback AND the Kindle, save, then re-open and confirm it held (the paperback reverted once on a previous book).

Other form answers: Adult content No · Low-content No · Large print No · Publishing rights: I own the copyright.

---

## Pre-publish checklist

Every Approve and every Publish click is the **user's** to confirm. Nothing below authorises a publish on its own.

- [ ] **Confirm the title ID per row.** Bookshelf search can return other books that merely mention "nursing" or "entrance exam" (TEAS will match). Take the paperback and Kindle IDs from the SAME row, then confirm the page heading reads "HESI A2 Study Guide" before uploading anything.
- [ ] Title, subtitle and author typed exactly as above. Publisher blank. No series. Edition blank.
- [ ] Description pasted as plain text. Search it for `<` and `>`: there must be none (KDP's error for these appears on the Pricing page but names the Details tab).
- [ ] Keywords entered as above (7 boxes, each 50 characters or fewer).
- [ ] Categories chosen **in the picker** and recorded here once confirmed.
- [ ] **AI questionnaire re-answered fresh on BOTH formats** (text: entire work, extensive editing; images: one or a few; tool: Claude; translations: none), saved, re-opened and re-checked. Do not trust the prefill.
- [ ] Paperback: standard colour, white paper, 8.5 × 11, no bleed, glossy. Upload `output/HESIA2-KDP.pdf` and `output/HESIA2-Cover-Wrap-P.pdf`.
- [ ] After every upload, **read the "Uploaded on …" stamp**: the date/time must be new and the line must say processing/check complete (not "We couldn't convert"). Check the filename shown is a `HESIA2-` file, which also proves you are on the right title. A cancelled file chooser silently keeps the old file.
- [ ] **Gutter check:** in the print previewer, look for any "Insufficient gutter" or margin warning. KDP's minimum gutter for 151-300 pages is 0.5 in; the interior already uses mirrored margins (`kdp_style.css` lines 76-77: inside 0.875 in, outside 0.625 in), the layout that passed on the 512-page real-estate book, so it should clear with room to spare. If KDP still flags the gutter, stop and report; do not approve.
- [ ] **Launch the previewer and check every page:** spine text centred between the fold guides, barcode area bottom-right of the back left clear, 296 pages, figures in colour, no warnings.
- [ ] **Approve AUTO-ADVANCES.** Clicking Approve in the print previewer can move the title on to Pricing and on towards review by itself. Finalise and upload every file BEFORE Approve. Never approve "to have a look". After Approve, re-check the bookshelf status. **The user confirms the Approve click.**
- [ ] Pricing: paperback **$41.99**; royalty should read about **$12.29**; Expanded Distribution ON only if its minimum price is at or below $41.99; AU paperback left unset/excluded.
- [ ] Kindle: upload `output/HESIA2-Kindle.docx` (NOT the EPUB) and `output/HESIA2-Cover-eBook-P.jpg`. Read the "Uploaded on …" stamp. Check the Kindle previewer: figures, TOC links, tables.
- [ ] **"Missing Table of Contents" notice on the Kindle side is ADVISORY.** It appears even with the fixed DOCX (108 working TOC links); it does not block publishing. Do not chase it.
- [ ] Kindle pricing **$12.99**, 70%, KDP Select enrolled. Read the delivery fee and royalty.
- [ ] **Final confirmation from the user before clicking Publish on each format.**
