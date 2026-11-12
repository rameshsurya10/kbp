# KDP Listing: CRCST Exam Study Guide 2027 (CRCST Book 1)

Prepared 2026-11-03. Nothing here has been entered in KDP. Every Approve and Publish click needs the user's go-ahead.

**Single source of truth for the name fields:** `generate_book.py` (`TITLE`, `SUBTITLE`, `AUTHOR`). The interior title page prints them; the cover (`cover_wrap.py`) prints the title and shortened subtitle lines with the same counts. After any change, rerun `qa/listing_consistency.py --final`.

Built interior, measured 2026-11-03: **352 pages** (`pdfinfo`), 612 × 792 pt (8.5 × 11 in), black ink.

---

## Book details (KDP fields)

| Field | Enter |
|---|---|
| Language | English |
| Title | `CRCST Exam Study Guide 2027` |
| Subtitle | `900 Practice Questions, 2 Full-Length Practice Exams and Plain-English Sterile Processing Review for the HSPA Certified Registered Central Service Technician Exam` |
| Series | none |
| Edition number | blank (the year is in the title) |
| Author | `Leah` in the first-name box, `Brennan` in the last-name box |
| Other contributors | leave empty |
| Publisher | blank ("Independently published") |
| Primary marketplace | Amazon.com |

Title 27 + subtitle 162 = 189 characters, under KDP's 200.

---

## Description

Paste as plain text. **3,542 characters** (Python `len()`, newlines counted); KDP's cap is 4,000. No `<` or `>`, no ® after CRCST or HSPA, no passing percentage, no "official".

```
Get ready for the Certified Registered Central Service Technician (CRCST) exam from the Healthcare Sterile Processing Association (HSPA) with a study guide that teaches sterile processing in plain English and then tests it. The book follows HSPA's published CRCST Exam Content Outline (revised November 2023) and covers all seven of its sections: Departmental Considerations; Cleaning, Decontamination and Disinfection; Preparation and Packaging; Sterilization Process; Sterile Storage, Transport and Inventory Management; Patient Care Equipment and Distribution; and Professional Development and Human Relation Skills.

Thirteen review chapters each teach one part of the outline and end with a question set, so you can check a topic the day you study it. The three heaviest sections, cleaning and disinfection, preparation and packaging, and sterilization, get eight chapters between them: microbiology and infection prevention, point-of-use and manual and mechanical cleaning, disinfection and the Spaulding classification, surgical instruments, assembly and packaging, steam sterilization, low-temperature sterilization, and monitoring, load release and recalls.

What you get:

- 900 practice questions, all printed in the book
- 600 chapter questions across the 13 review chapters
- 2 full-length practice exams of 150 questions each, split 22, 32, 32, 32, 13, 7 and 12 across the seven content sections, in proportion to the outline's section weights
- A written explanation for every answer, covering why the keyed choice is right and where each of the other three choices goes wrong
- Each practice exam's answers and explanations in their own section after the exam
- Scoring worksheets that sort your misses by section and point you to the chapters to review
- 11 original figures, including the one-way workflow from decontamination to sterile storage, the parts of a ring-handled instrument, envelope and square folds, a steam sterilizer, and storage shelf clearances
- A Numbers to Know quick reference, 86 abbreviations and a 259-term glossary
- Three study plans: six weeks, three weeks and ten days

Chapter 1 explains the exam from the candidate's side: 150 questions, of which 125 are scored and 25 are unscored pretest items, a 3-hour limit at a testing center, how the pass/fail decision is made, the 400 hours of hands-on experience, provisional certification and annual renewal. Fees and rules can change, so it tells you to confirm them with HSPA before you apply.

The teaching draws on free public sources such as the CDC's disinfection and sterilization guideline and OSHA's bloodborne pathogens and hazard communication rules, and it tells you to follow the manufacturer's instructions for use and your department's policy wherever practice varies.

Nothing in the book needs a phone, an account or an internet connection. There are no QR codes, access codes or downloads.

Written for sterile processing students, for working technicians earning the credential, and for anyone retaking the exam. The book is a study aid. It does not replace hands-on training, your department's written procedures or the instructions for the devices you process.

CRCST and HSPA are used only to identify the certification exam this book helps you prepare for. This book is independent and is not affiliated with, sponsored by, or endorsed by the Healthcare Sterile Processing Association (HSPA). Every question was written for this book, and none is taken from the certification exam. Your result depends on your own preparation.
```

### Evidence for each claim

| Claim | Where it is true in the book |
|---|---|
| Follows the outline (revised Nov 2023); seven section names | Ch 1 "Which outline this book follows" + section table; EXAM-FACTS §4 (S1 verbatim names) |
| 13 review chapters, each ending with questions; 8 chapters for sections 2–4 | Chapters 2–14; PLAN §3 (Ch4–11 = s2, s3, s4) |
| 900 / 600 / 2 × 150; split 22/32/32/32/13/7/12 | strip_verify 900/900/0; `qa/domain_mix.py` exact quotas |
| Explanation for every answer choice | 900/900 answer lines carry "Why not the others" |
| Answers after each exam; scoring worksheets | generate_book EXAM_KEYED_FILE; back matter "Scoring Your Practice Exams" |
| 11 figures (named) | Figure Credits F1, F5, F6, F8, F11 |
| Numbers to Know, 86 abbreviations, 259 glossary terms | Back matter |
| Study plans | Front matter "Study plans" |
| Ch 1 facts (150/125/25, 3 h, testing center, 400 h, provisional, renewal) | Ch 1 tables; EXAM-FACTS §3, §5, §6 |
| Free public sources; IFU and department policy | Sources section; chapter hedges |
| No phone/downloads; study aid | Copyright page |
| Disclaimer | EXAM-FACTS §9 verbatim |

**Left out on purpose:** "official", "real exam questions", pass guarantees, any passing percentage, the fee amount, HSPA endorsement, HSPA's paid manual, expert-review claims, superlatives.

---

## Keywords (7 boxes)

**Source.** amazon.com search-box autocomplete (books), read-only, 2026-11-03: `completion.amazon.com/api/2017/suggestions`, `alias=stripbooks`, `mid=ATVPDKIKX0DER`; ~120 prefixes (stems "crcst", "crcst exam", "sterile processing", "sterile processing technician", "central service", "hspa" and a–z after four of them). Top book suggestions — *crcst exam prep 2026-2027*, *crcst study guide 2026-2027*, *crcst practice test*, *sterile processing exam prep hspa*, *sterile processing technician exam study guide* — are covered by the title and subtitle words themselves (gate rule: keywords repeat no title/subtitle word).

| # | Keyword (box text) | Chars | Basis |
|---|---|---|---|
| 1 | `spd tech certification prep book` | 32 | "sterile processing technician b" → *sterile processing technician book*; "sterile processing e" → *sterile processing exam prep hspa* (SPD = sterile processing department) |
| 2 | `surgical instrument identification and care` | 43 | "crcst i" → *crcst instruments*; "sterile processing technician i" → *…instrument flashcards* (Ch7 teaches instrument ID, inspection, care) |
| 3 | `decontamination and sterilization test prep` | 43 | "sterile processing exam" → *sterile processing exam prep* (topic words for Ch4–6, Ch9–11) |
| 4 | `steam sterilization and autoclave basics` | 40 | topic phrase for Ch9 (steam sterilizers, cycles; CDC autoclave job aid cited) |
| 5 | `medical device reprocessing certification` | 41 | topic phrase; FDA's term for the work (cached FDA reprocessing pages) |
| 6 | `instrument tray assembly and packaging` | 38 | topic phrase for Ch8 (assembly, packaging, indicators, labeling) |
| 7 | `infection prevention handbook for spd` | 37 | "crcst h" → *crcst handbook*; "sterile processing technician h" → *…handbook* (Ch4 infection prevention) |

**Rejected:** merchandise (shirts, badges, pins, mugs, decor, socks, cupcake toppers), flash-card and kit formats, *crest* toothpaste noise, *sterile processing leadership book set* and *central service technical manual* (HSPA's own paid titles), "kids book".

---

## Categories (3 per format): pick in the KDP picker

**Paperback:** Medical Books › Allied Health Professions › (Medical Technology or General Allied Health Services); Test Preparation › Professional › Medical; Test Preparation › Study Guides & Workbooks › Study Guides.

**Kindle:** Medical eBooks › Allied Health Professions › (Medical Technology or General); Education & Teaching › Test Preparation › Graduate & Professional › Professional; Education & Teaching › Studying & Workbooks › Study Guides.

---

## Pricing and rights

| Item | Setting |
|---|---|
| Paperback list price (US) | **$39.99** proposed — **user decides** |
| Print cost | Large trim B&W: 1.00 + 0.017 × 352 = **$6.98** (read KDP's figure on the page) |
| Paperback royalty | 0.6 × 39.99 − 6.98 = **$17.01** per Amazon copy |
| Expanded Distribution | ON as on CCMA/SIE: 0.4 × 39.99 − 6.98 = **$9.02** per copy |
| Kindle | **$12.99**, 70%, KDP Select |
| Territories | Worldwide |

---

## Paperback content settings

- ISBN: free KDP ISBN. Ink/paper: black and white, white. Trim 8.5 × 11. No bleed. Glossy.
- Manuscript: `output/CRCST2027-KDP.pdf` (352 pages). Cover: `output/CRCST2027-Cover-Wrap.pdf` (own PDF, not Cover Creator).
- Spine = 352 × 0.002252 = **0.793 in**; full width = 2 × 8.5 + 0.793 + 0.25 = **18.043 in**; height **11.25 in**.

## Kindle content settings

- Manuscript: `output/CRCST2027-Kindle.docx` (not EPUB; 179 TOC links; not the `.bak`). Cover: `output/CRCST2027-Cover-eBook.jpg`. DRM: yes.
- Accessibility: all 11 figures carry alt text in the DOCX → "All informative images include alternative text".

## AI-generated content questionnaire (both formats; KDP prefills from the last book and reverts — recheck after save)

| Question | Answer |
|---|---|
| Text | Yes — Entire work, with extensive editing — tool: Claude |
| Images | Yes — One or a few AI-generated images, with extensive editing — tool: Claude (11 code-drawn SVG figures) |
| Translations | None |

Cover: real Pexels photograph (7585315, `cover/front-art-TRAY-SOURCE.txt`), not AI; type and shapes drawn by code.

## Pre-publish checklist

- [ ] Right title row; page h1 reads "CRCST Exam Study Guide 2027"; uploaded filenames start `CRCST2027-`.
- [ ] Description pasted; zero `<`/`>`; 7 keywords; 3 categories per format recorded here.
- [ ] AI questionnaire set and re-checked after save on BOTH formats.
- [ ] Print previewer: 0 issues; spine centred; barcode corner clear.
- [ ] Pricing pages: no clicks before the user's Publish OK.

---

## Step 2: consistency check

`python3 qa/listing_consistency.py --final`, 2026-11-03:

```
== Prerequisites
== Name fields
  [ok] cover front subtitle states the KDP subtitle's counts  (900 practice questions 2 full-length 150-question practice exams plain-english review)
  [ok] KDP-LISTING subtitle == generate_book.SUBTITLE
  [ok] KDP-LISTING title == generate_book.TITLE  (CRCST Exam Study Guide 2027)
  [ok] no dollar figures in title/subtitle
  [ok] KDP-LISTING author == generate_book.AUTHOR  (Leah Brennan)
  [ok] PAGE_COUNT generate_book == cover_wrap == pdfinfo 352  (generate_book 352, cover_wrap 352)
== 900 and '2 full-length' on every surface
  [ok] subtitle: '900 Practice Questions' + '2 Full-Length Practice Exams'
  [ok] cover badge/seal count (cover_concepts.N_ITEMS)  ({'N_ITEMS': 900, 'EXAM_LEN': 150})
  [ok] back cover: 900 + 600 chapter + 2 full-length x 150
  [ok] front clipboard checklist count  (900 Practice Questions)
  [ok] final cover files built  (both present)
  [ok] strip_verify EXPECTED_TOTALS == 900/900/0  ({'stems': 900, 'keys': 900, 'flash': 0})
== Description
  [ok] description block found
  [ok] description <= 4000 chars  (3542 chars)
  [ok] stated character count == len(description)  (stated 3542)
  [ok] description has 0 angle brackets  (< 0, > 0)
  [ok] description has no banned terms (outside the mandated disclaimer)  (none)
  [ok] description has no dollar sign (account posture)
  [ok] description: allowed content-outline claim present
  [ok] description: EXAM-FACTS section 9 disclaimer present verbatim
  [ok] description: '900 practice questions' == strip_verify stems 900
  [ok] description: exam split '22, 32, 32, 32, 13, 7 and 12' == EXAM_MIX
  [ok] description: '2 full-length practice exams of 150 questions each'
  [ok] description: '600 chapter questions'
  [ok] allocation sums: 600 + 2 x 150 = 900
== Keywords
  [ok] 7 keywords in the keyword table  (7)
  [ok] keyword 'spd tech certification prep book': no title/subtitle word, <= 50 chars, stated length right  (32 chars)
  [ok] keyword 'surgical instrument identification and care': no title/subtitle word, <= 50 chars, stated length right  (43 chars)
  [ok] keyword 'decontamination and sterilization test prep': no title/subtitle word, <= 50 chars, stated length right  (43 chars)
  [ok] keyword 'steam sterilization and autoclave basics': no title/subtitle word, <= 50 chars, stated length right  (40 chars)
  [ok] keyword 'medical device reprocessing certification': no title/subtitle word, <= 50 chars, stated length right  (41 chars)
  [ok] keyword 'instrument tray assembly and packaging': no title/subtitle word, <= 50 chars, stated length right  (38 chars)
  [ok] keyword 'infection prevention handbook for spd': no title/subtitle word, <= 50 chars, stated length right  (37 chars)
== manuscript-publish stems
  [ok] 02-department-workflow-safety.md: 45 stems  (want 45)
  [ok] 03-standards-records-quality.md: 45 stems  (want 45)
  [ok] 04-microbiology-infection-prevention.md: 42 stems  (want 42)
  [ok] 05-cleaning-decontamination.md: 54 stems  (want 54)
  [ok] 06-disinfection.md: 30 stems  (want 30)
  [ok] 07-instruments-inspection.md: 54 stems  (want 54)
  [ok] 08-assembly-packaging-labeling.md: 72 stems  (want 72)
  [ok] 09-steam-sterilization.md: 54 stems  (want 54)
  [ok] 10-low-temperature-sterilization.md: 30 stems  (want 30)
  [ok] 11-monitoring-release-recalls.md: 42 stems  (want 42)
  [ok] 12-storage-distribution-inventory.md: 54 stems  (want 54)
  [ok] 13-patient-care-equipment.md: 30 stems  (want 30)
  [ok] 14-communication-professional.md: 48 stems  (want 48)
  [ok] 15-practice-exam-1.md: 150 stems  (want 150)
  [ok] 15-practice-exam-1.md: heading says 150 questions
  [ok] 16-practice-exam-2.md: 150 stems  (want 150)
  [ok] 16-practice-exam-2.md: heading says 150 questions
  [ok] manuscript-publish total stems = 900  (want 900 = strip_verify 900)
== Built PDF
  [ok] KDP-LISTING states pdfinfo pages = 352  (352)
  [ok] PDF printed stems = 900  (want 900)
  [ok] PDF printed answer keys = 900  (want 900)
  [ok] PDF exam headings = 2 x ['150']
  [ok] PDF title page: 900 + 2 Full-Length
  [ok] PDF prints the EXAM-FACTS section 9 disclaimer verbatim
  [ok] PDF has no HSPA-approved / official / real exam questions / CRCST® / HSPA® / pass %  (none)

listing_consistency: RESULT PASS
```
