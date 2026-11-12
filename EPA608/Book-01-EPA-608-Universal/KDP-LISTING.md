# KDP Listing: EPA 608 Universal Exam Study Guide 2027 (EPA608 Book 1)

Prepared 2026-11-12. Nothing here has been entered in KDP. Every Approve and Publish click needs the user's go-ahead.

**Single source of truth for the name fields:** `generate_book.py` (`TITLE`, `SUBTITLE`, `AUTHOR`). The interior title page prints them; the cover (`cover_wrap.py`, front = approved concept B from `cover_concepts.py`) prints the title and shortened subtitle lines with the same counts. After any change, rerun `qa/listing_consistency.py --final`.

Built interior, measured 2026-11-12: **307 pages** (`pdfinfo`), 612 × 792 pt (8.5 × 11 in), black ink.

Subtitle changed 2026-11-12: the earlier "Updated for the 2027 Question Bank" was dropped because it rested only on secondary sources (EXAM-FACTS §5). Neither the cover nor this listing makes a question-bank claim.

---

## Book details (KDP fields)

| Field | Enter |
|---|---|
| Language | English |
| Title | `EPA 608 Universal Exam Study Guide 2027` |
| Subtitle | `800 Practice Questions, 3 Full-Length Practice Exams and Plain-English Review of Core, Type I, Type II and Type III, Including A2L and A3 Refrigerants` |
| Series | none |
| Edition number | blank (the year is in the title) |
| Author | `Cole` in the first-name box, `Brandt` in the last-name box |
| Other contributors | leave empty |
| Publisher | blank ("Independently published") |
| Primary marketplace | Amazon.com |

Title 39 + subtitle 150 = 189 characters, under KDP's 200.

---

## Description

Paste as plain text. **3,752 characters** (Python `len()`, newlines counted); KDP's cap is 4,000. No `<` or `>`, no "official", no "EPA-approved", no passing percentage, no question-bank claim, no brand names.

```
Prepare for the EPA Section 608 technician certification exam at the Universal level with a study guide that teaches the material in plain English and then tests it. The book follows EPA's published Section 608 Test Topics for Core, Type I, Type II and Type III, so you can also use it for a single type certification.

Ten review chapters do the teaching. Core runs from ozone, climate and the law through the Section 608 rules on venting, sales, certification, reclaim and records; refrigerants, oils and blends, including the A2L and A3 refrigerants and their safety classes; the refrigeration cycle, pressure-temperature, gauges and leak detection; recovery, recycling, reclaim and evacuation; and safety, cylinders and shipping. Type I covers small appliances, Type II covers leak detection, leak repair, recovery, evacuation and safety for higher-pressure equipment, and Type III covers low-pressure systems and chillers.

Leak repair is now governed by two programs, and the book teaches both side by side: the Section 608 rule for appliances using CFCs and HCFCs from 50 pounds, and the newer rule for appliances using HFCs and other substitutes with a GWP above 53 from 15 pounds, which applies from January 1, 2026, with the exclusions the book explains, such as residential and light commercial air conditioning. Every leak-repair question names the refrigerant, so you learn to ask which refrigerant and which rule before you answer.

What you get:

- 800 practice questions, all printed in the book
- 500 chapter questions in short practice sets placed after the topics they test
- 3 full-length Universal practice exams of 100 questions each, with 25 Core, 25 Type I, 25 Type II and 25 Type III questions in that order
- An explanation for every answer that shows why the keyed choice is right and names the mistake in each of the other three choices
- Each practice exam's answers and explanations in their own section after the exam, labeled by section
- Scoring worksheets that split each exam into its four sections and point you to the chapters to reread
- 8 original figures, including the refrigeration cycle, a manifold gauge set, a recovery setup, a recovery cylinder and a low-pressure centrifugal chiller
- A Key Dates and Numbers page, 42 abbreviations and an 82-term glossary
- Three study plans: four weeks, two weeks and seven days

Chapter 1 explains the exam from the candidate's side: the four certification types, the 25-question sections, closed-book proctored testing, the two routes to Universal, choosing a certifying program, and what happens after the test. EPA sets no time limit, so the book prints none and tells you to ask your testing program.

The teaching was checked against public primary sources: 40 CFR Part 82 Subpart F, 40 CFR Part 84 Subpart C, the Clean Air Act and EPA's Section 608, HFC, SNAP and ozone pages. Regulatory numbers are printed with the source named. Every question was written for this book.

Nothing in the book needs a phone, an account or an internet connection. There are no QR codes, access codes or downloads.

Written for HVAC/R students, for technicians getting certified for Type I, Type II, Type III or Universal, and for anyone retaking the exam. The book is a study aid and is not legal advice. It does not replace hands-on training, your employer's procedures or the manufacturer's instructions for the equipment in front of you.

This book is an independent study guide. It is not affiliated with, sponsored by or endorsed by the U.S. Environmental Protection Agency or by any certifying program, and it contains no questions from the EPA test bank. Regulations change, so check the current rule in 40 CFR Part 82 and confirm exam details with your certifying program.
```

### Evidence for each claim

| Claim | Where it is true in the book |
|---|---|
| Universal level; usable for a single type | Front matter "How to use this book" |
| Follows EPA's published Section 608 Test Topics (allowed claim, CONVENTIONS §6) | Copyright page ("organized around the topic list EPA publishes"); Ch1; `qa/outline_coverage.py` (24 outline codes) |
| Ten review chapters; Core/Type I/II/III chapter topics | Chapters 2-11 titles (Ch2-7 Core, Ch8 Type I, Ch9-10 Type II, Ch11 Type III) |
| A2L and A3 refrigerants and safety classes | Ch4 "Refrigerants, Oils, Blends and the New A2L/A3 Refrigerants"; F2 |
| Two leak-repair programs: 82.157 CFC/HCFC from 50 lb; 84.106 HFC/GWP above 53 from 15 lb, from Jan 1 2026, exclusions incl. residential/light commercial AC | Ch9 "Which leak-repair rule covers the appliance" table; Ch11; front matter "Two leak-repair programs" |
| Every leak-repair question names the refrigerant | Front matter "Two leak-repair programs"; Ch9 drafting rule |
| 800 / 500 / 3 × 100; 25/25/25/25 in section order | strip_verify 800/800/0; `qa/domain_mix.py`; exam headings "Section 1: Core (Questions 1-25)" ... |
| Explanation for every answer choice | 800/800 answer lines carry "Why not the others" |
| Answers after each exam, labeled by section | generate_book moves exam keys after each exam (pdftotext check: 0 keys in exam bodies, 100 after each "Answers and Explanations") |
| Scoring worksheets by section, reread table | Back matter "Scoring Worksheets" |
| 8 original figures (named ones = F3, F4, F5, F6, F8) | Figure Credits F1-F8 |
| Key Dates and Numbers; 42 abbreviations; 82 glossary terms | Back matter (counted 2026-11-12) |
| Study plans: four weeks, two weeks, seven days | Front matter "Study plans" Plans A/B/C |
| Ch1 contents; no time limit set by EPA | Ch1 sections "at a glance", "four certification types", "Two routes to Universal", "Closed book, proctored, and the clock", "Choosing a certifying program", "After the test" |
| Primary sources named | Front matter "Sources and method"; Sources section |
| No phone/downloads; not legal advice; written for this book | Copyright page |
| Disclaimer | CONVENTIONS.md §6, verbatim |

**Left out on purpose:** "official", "EPA-approved", "actual/real exam questions", the revised question bank (Ch1 reports it only as reported by the certifying organizations; the listing leaves it out), any passing percentage (70 / 84 percent appear only inside the book), fees, the pending May 2026 transport-refrigeration proposal, superlatives, brand names.

---

## Keywords (7 boxes)

**Source.** amazon.com search-box autocomplete, read-only, 2026-11-12 (second, wider pass): `completion.amazon.com/api/2017/suggestions`, `mid=ATVPDKIKX0DER`, `alias=stripbooks` (books) and `alias=aps` (all departments, intent only). 477 prefix calls, 0 errors, 0 blocks. Full log summary: appendix "Keyword research 2026-11-12" below.

**How the 7 were chosen.** KDP indexes title + subtitle + the 7 boxes together, and a search matches when every query word is somewhere in that set. Title/subtitle already index: epa, 608, universal, exam(s), study, guide, 2027, 800, practice, questions, 3, full-length, plain-English, review, core, type, I, II, III, A2L, A3, refrigerants. So each box carries only NEW words, and no content word repeats across boxes (a repeat adds no new match). The buyer phrases then match by combination, e.g. *hvac exam prep* = hvac (box 1) + exam (title) + prep (box 2); *epa 608 refrigerant certification study guide* = title + refrigerant (box 2) + certification (box 1); *section 608 certification exam* = section (box 6) + title + box 1; *epa 608 type 2 study guide* = title + 2 (box 6).

| # | Keyword (box text) | Chars | Evidence (prefix → suggestion; [A] = all-departments) and what it unlocks |
|---|---|---|---|
| 1 | `hvac certification book` | 23 | "hvac certification " → *hvac certification book*; "hvac certification b" → *hvac certification book*; "hvac certification e" → *hvac certification exam*; "hvac certification study" → *hvac certification study book*; [A] *hvac certification book epa test*, *hvac certification study guide*; "hvac b" → *hvac books*; "hvac exam" → *hvac exam prep*. Strongest book-intent stem outside the title. |
| 2 | `refrigerant technician test prep` | 32 | "epa 608 test" → *epa 608 test prep*; "hvac test prep" → *hvac test prep book*; "hvac prep" → *hvac prep book*; "epa 608 r" → *epa 608 refrigerant certification study guide*; "refrigerant technician" → *refrigerant technician handbook*; "technician certification" → *technician certification for refrigerants*; [A] "a2l refrigerant b" → *a2l refrigerant book*; "hvac technician b" → *hvac technician book*. |
| 3 | `air conditioning and refrigeration` | 34 | "air conditioning and r" → *air conditioning and refrigeration books* (exact book suggestion); [A] *air conditioning and refrigeration*; "hvac books r" → *hvac books refrigeration*; "refrigeration book" → *commercial refrigeration book*. |
| 4 | `hvacr apprentice training handbook` | 34 | "hvacr" → *hvacr book* (`hvacr` is its own token, not matched by `hvac`); "hvac apprentice " → *hvac apprentice book*; "hvac training book" → *hvac training book*; "hvac books t" → *hvac books training*; [A] *hvac technician training books*, *hvac apprentice workbook*; "epa 608 h" → *epa 608 handbook*; "refrigerant technician " → *refrigerant technician handbook*. |
| 5 | `beginners reference for trade school students` | 45 | "hvac beginners" → *hvac beginners book*; "hvac for beginners" → *hvac for beginners book*; [A] *hvac books for beginners*; "hvac reference" → *hvac reference book 2026*; "hvac school book" → *hvac school book*; "hvac student" → *hvac student*; "trade exam" → *trade exam*. Honest: the book teaches from the basics in plain English for HVAC/R students (description "Written for HVAC/R students..."). |
| 6 | `section 1 2 certified tech` | 26 | "section 608" → *section 608 certification exam preparatory manual...* (buyers type "section 608"; `section` is NOT a title word); "epa 608 type" / "epa 608 t" → *epa 608 type 2 study guide*; [A] *epa 608 type 1 license test* (the title says Type I / Type II in roman numerals, so the digits 1 and 2 are new; 3 is already in the subtitle); "hvac certified" → *hvac certified*; "hvac tech book" → *hvac tech book*. |
| 7 | `recovery evacuation leak detection chiller safety` | 49 | Chapter-topic words (Ch5-7, Ch9-11). [A] "refrigerant recovery" → *refrigerant recovery* plus 9 recovery-equipment suggestions (high volume, mostly tool shoppers); "chiller book" → *chiller book*; "leak detection" → *leak detection dye syringe*; "hvac safety" → [A] *hvac safety*. Weakest box by book intent; it widens long-tail matches such as *refrigerant recovery book* and *chiller book*. |

**What changed vs the earlier 7 (and why).**

| Earlier box | Now | Reason |
|---|---|---|
| `hvac certification book` | kept (box 1) | Still the strongest non-title book phrase. |
| `hvac test prep book` | → box 2 `refrigerant technician test prep` | `hvac` and `book` repeated box 1 (no new match); `refrigerant` (singular) and `technician` add the *refrigerant certification* / *technician certification* searches. |
| `air conditioning and refrigeration books` | → box 3 without `books` | `book`/`books` already in box 1; 6 characters freed. |
| `hvac apprentice training book` | → box 4 `hvacr apprentice training handbook` | `hvac`/`book` were repeats; `hvacr` is a separate token with a book suggestion; `handbook` matches *epa 608 handbook*, *refrigerant technician handbook*. |
| `hvac reference handbook for beginners` | → box 5 `beginners reference for trade school students` | `hvac` repeat dropped; adds `school`, `students`, `trade`. |
| `technician certification for refrigerant handling` | → box 6 `section 1 2 certified tech` | `technician`/`certification`/`refrigerant` now sit in boxes 1-2; the old box missed the two biggest gaps found this pass: `section` (all "section 608 ..." searches) and the digits for "type 1"/"type 2" searches. |
| `refrigerant recovery recycling and reclaim` | → box 7 `recovery evacuation leak detection chiller safety` | `refrigerant` repeat dropped; `recycling`/`reclaim` showed no search evidence; `chiller`, `leak detection`, `safety`, `evacuation` are chapter topics with some evidence. |

**Rejected (with the reason).** `type 1 type 2 type 3` (`type` is already indexed and fails the gate's no-title-word rule; the digits are in box 6); `universal certification test` (`universal` is already a title word; `certification` and `test` are in boxes 1-2, so the phrase already matches); *2026 / 2026-2027* (competitor year tags; the book's own year is 2027, already in the title); *flash cards*, *audiobook*, *notebook*, *cards* (formats the book is not); *en español*, *spanish*, *gia de estudio* (the book is English); *nate*, *hvac books nate certified*, *nccer*, *hvacr level 1/2* (another credential / a publisher's program); *esco*, *preparatory manual*, *manual 10*, *10th edition* (a certifying organization's own product); *hvac for dummies*, *modern refrigeration and air conditioning*, *refrigeration and air conditioning technology* (other publishers' titles); *hvac journeyman*, *hvac license(ing) study guide*, *license test* (state licensing is a different exam; `license` would mislead); *clean air act book* (real book suggestion, but law-reader intent and it would repeat `air`); *hvac study guide for universal certification in pennsylvania/florida* (state-specific); *epa certified* [A] (wood stoves); every merchandise/tool suggestion (gauges, vacuum pumps, tape, coil cleaner, A2L adapters, R-454B/R-32 kits, shirts, stickers, gifts); brand names (Freon, Milwaukee, Yellow Jacket, Bambu).

---

## Categories (3 per format): pick in the KDP picker

**Decision 2026-11-12: keep the 3 set on the paperback draft.** Public evidence on where competing EPA 608 books rank could not be read (Amazon search page 503, eReaderIQ 403; web search found no readable "Best Sellers in Heating, Ventilation & Air Conditioning" page and no competitor BSR/category lines; see appendix). The choice therefore rests on fit: EPA 608 guides are sold to HVAC/R technicians (competitor subtitles say "HVAC Technicians", "Refrigerant Handling", "HVAC Safety"), so the HVAC node is the subject match; Vocational Tests is the exact test-prep node for a trade certification; Study Guides is the broad study-aid node. No alternative node offered by the picker fits better, so nothing is swapped.

**Paperback (as verified in the KDP picker 2026-11-12):**
1. Books › Engineering & Transportation › Engineering › Construction › Heating, Ventilation & Air Conditioning
2. Books › Test Preparation › Professional › Vocational Tests
3. Books › Test Preparation › Study Guides & Workbooks › Study Guides

**Kindle (closest equivalents; NOT yet verified in the eBook picker — confirm the exact labels when the eBook draft is created and record them here):**
1. Kindle Store › Kindle eBooks › Engineering & Transportation › Engineering › Construction › Heating, Ventilation & Air Conditioning (if the eBook picker lacks it: Engineering & Transportation › Engineering › Mechanical)
2. Kindle Store › Kindle eBooks › Education & Teaching › Test Preparation › Professional › Vocational Tests (or the nearest Professional / Vocational node)
3. Kindle Store › Kindle eBooks › Education & Teaching › Studying & Workbooks › Study Guides (or Test Preparation › Study Guides)

**Re-check after launch:** once the book has a BSR, open its product page and read which categories Amazon actually placed it in; if one of the three is missing or a mismatched node appears, ask KDP Support to adjust (no "best seller" category gaming — only nodes the book honestly fits).

**Other launch discoverability (honest, low effort).**
- Description opening line: keep it. "Prepare for the EPA Section 608 technician certification exam at the Universal level..." already carries the searcher's words (*Section 608*, *technician certification*, *exam*, *Universal*) and states the job in one sentence.
- A+ Content (3-4 modules, no prose baked into images, per the A+ traps note): (1) "What's inside" — 800 questions = 500 chapter + 3 × 100 exams, split 25/25/25/25; (2) a two-page spread of the leak-repair "which rule applies" comparison (82.157 CFC/HCFC vs 84.106 HFC) as an image with alt text; (3) one original figure (refrigeration cycle or recovery setup) with caption; (4) the 4-week / 2-week / 7-day study plans. Add only after the book is live (A+ needs the ASIN).
- Look Inside: the TOC and Chapter 1 are the first pages buyers see; they already show the four sections and the two routes to Universal.
- Kindle: KDP Select on (Kindle Unlimited readers in trade test prep), as planned.

---

## Pricing and rights

Print cost, large trim B&W: 1.00 + 0.017 × 307 = **$6.22** (read KDP's own figure on the page).

| List price (US) | Royalty, Amazon (0.6 × price − print) | Expanded Distribution (0.4 × price − print) |
|---|---|---|
| $34.99 | 0.6 × 34.99 − 6.22 = **$14.77** | 0.4 × 34.99 − 6.22 = **$7.78** |
| $39.99 | 0.6 × 39.99 − 6.22 = **$17.77** | 0.4 × 39.99 − 6.22 = **$9.78** |

| Item | Setting |
|---|---|
| Paperback list price | **user decides** between $34.99 and $39.99 (PLAN §7; the PSI book set a "flagship not below $40" rule, CCMA/Phlebotomy went lower) |
| Expanded Distribution | ON as on CCMA/SIE/CRCST |
| Kindle | **$12.99**, 70%, KDP Select: 0.7 × 12.99 = **$9.09** before the delivery fee (KDP shows the exact figure) |
| Territories | Worldwide |

---

## Paperback content settings

- ISBN: free KDP ISBN. Ink/paper: black and white, white. Trim 8.5 × 11. No bleed (interior). Glossy cover.
- Manuscript: `output/EPA608-2027-KDP.pdf` (307 pages). Cover: `output/EPA608-2027-Cover-Wrap.pdf` (own PDF, not Cover Creator).
- Spine = 307 × 0.002252 = **0.691 in** (207 px); full width = 2 × 8.5 + 0.691 + 0.25 = **17.941 in** (rendered 5383 × 3376 px at 300 DPI = 17.943 × 11.253 in); height **11.25 in**. `output/cover-audit.json`: 0 violations; spine ink 0.177 / 0.170 in from the folds, 0.520 / 0.507 in from trimmed top/bottom; barcode corner plain background, no white box.

## Kindle content settings

- Manuscript: `output/EPA608-2027-Kindle.docx` (not EPUB; 142 TOC entries written by fix_docx_toc.py; no `.bak` left). Cover: `output/EPA608-2027-Cover-eBook.jpg` (1600 × 2560). DRM: yes.
- Accessibility: all 8 figures carry alt text in the DOCX → "All informative images include alternative text".

## AI-generated content questionnaire (both formats; KDP prefills from the last book and reverts — recheck after save)

| Question | Answer |
|---|---|
| Text | Yes — Entire work, with extensive editing — tool: Claude |
| Images | Yes — One or a few AI-generated images, with extensive editing — tool: Claude (the 8 code-drawn SVG figures F1-F8) |
| Translations | None |

Cover: real Pexels photograph (6471912, `cover/front-art-GAUGE-SOURCE.txt`), not AI; type and shapes drawn by code.

## Pre-publish checklist

- [ ] User has picked the paperback price ($34.99 or $39.99).
- [ ] Right title row; page h1 reads "EPA 608 Universal Exam Study Guide 2027"; uploaded filenames start `EPA608-2027-`.
- [ ] Subtitle pasted exactly as above (no "2027 Question Bank").
- [ ] Description pasted; zero `<`/`>`; 7 keywords; 3 categories per format recorded here.
- [ ] AI questionnaire set and re-checked after save on BOTH formats.
- [ ] Print previewer: 0 issues; spine centred; barcode corner clear.
- [ ] Kindle: DOCX uploaded and the "Uploaded on..." stamp read (EPUBs have failed before).
- [ ] SME pass on the regulatory thresholds (PLAN §7) — recommended before publish.
- [ ] Pricing pages: no clicks before the user's Publish OK.

---

## Step 2: consistency check

`python3 qa/listing_consistency.py --final`, 2026-11-12 (rerun after the keyword update; the gate now also rejects a content word repeated across keyword boxes):

```
== Prerequisites
== Name fields
  [ok] cover front (badge + foot band) states the KDP subtitle's counts  (badge 800; 3 full-length 100-question universal practice exams core · type i · type ii · type iii covers a2l & a3 refrigerants)
  [ok] KDP-LISTING subtitle == generate_book.SUBTITLE
  [ok] KDP-LISTING title == generate_book.TITLE  (EPA 608 Universal Exam Study Guide 2027)
  [ok] no dollar figures in title/subtitle
  [ok] KDP-LISTING author == generate_book.AUTHOR  (Cole Brandt)
  [ok] PAGE_COUNT generate_book == cover_wrap == pdfinfo 307  (generate_book 307, cover_wrap 307)
== 800 and '3 full-length' on every surface
  [ok] subtitle: '800 Practice Questions' + '3 Full-Length Practice Exams'
  [ok] cover badge/seal count (cover_concepts.N_ITEMS)  ({'N_ITEMS': 800, 'EXAM_LEN': 100})
  [ok] back cover: 800 + 500 chapter + 3 full-length x 100
  [ok] cover feature checklist count  (800 Practice Questions)
  [ok] cover copy has no banned claims / question-bank claim  (none)
  [ok] back-cover disclaimer == CONVENTIONS section 6, verbatim
  [ok] subtitle makes no question-bank claim
  [ok] final cover files built  (both present)
  [ok] strip_verify EXPECTED_TOTALS == 800/800/0  ({'stems': 800, 'keys': 800, 'flash': 0})
== Description
  [ok] description block found
  [ok] description <= 4000 chars  (3752 chars)
  [ok] stated character count == len(description)  (stated 3752)
  [ok] description has 0 angle brackets  (< 0, > 0)
  [ok] description has no banned terms (outside the mandated disclaimer)  (none)
  [ok] description has no dollar sign (account posture)
  [ok] description: allowed test-topics claim present
  [ok] description: CONVENTIONS section 6 disclaimer present verbatim
  [ok] description: revised question bank only as reported by the certifying organizations
  [ok] description: '800 practice questions' == strip_verify stems 800
  [ok] description: exam split '25 Core, 25 Type I, 25 Type II and 25 Type III questions' == EXAM_MIX
  [ok] description: '3 full-length Universal practice exams of 100 questions each'
  [ok] description: '500 chapter questions'
  [ok] allocation sums: 500 + 3 x 100 = 800
== Keywords
  [ok] 7 keywords in the keyword table  (7)
  [ok] keyword 'hvac certification book': no title/subtitle word, <= 50 chars, stated length right  (23 chars)
  [ok] keyword 'refrigerant technician test prep': no title/subtitle word, <= 50 chars, stated length right  (32 chars)
  [ok] keyword 'air conditioning and refrigeration': no title/subtitle word, <= 50 chars, stated length right  (34 chars)
  [ok] keyword 'hvacr apprentice training handbook': no title/subtitle word, <= 50 chars, stated length right  (34 chars)
  [ok] keyword 'beginners reference for trade school students': no title/subtitle word, <= 50 chars, stated length right  (45 chars)
  [ok] keyword 'section 1 2 certified tech': no title/subtitle word, <= 50 chars, stated length right  (26 chars)
  [ok] keyword 'recovery evacuation leak detection chiller safety': no title/subtitle word, <= 50 chars, stated length right  (49 chars)
  [ok] no content word repeated across keyword boxes  (none)
== manuscript-publish stems
  [ok] 02-ozone-climate-law.md: 40 stems  (want 40)
  [ok] 03-section-608-rules.md: 40 stems  (want 40)
  [ok] 04-refrigerants-oils-a2l.md: 40 stems  (want 40)
  [ok] 05-cycle-gauges-leaks.md: 30 stems  (want 30)
  [ok] 06-recovery-evacuation.md: 25 stems  (want 25)
  [ok] 07-safety-cylinders-shipping.md: 25 stems  (want 25)
  [ok] 08-type-i-small-appliances.md: 80 stems  (want 80)
  [ok] 09-type-ii-leaks-repair.md: 70 stems  (want 70)
  [ok] 10-type-ii-recovery-safety.md: 70 stems  (want 70)
  [ok] 11-type-iii-low-pressure.md: 80 stems  (want 80)
  [ok] 12-practice-exam-1.md: 100 stems  (want 100)
  [ok] 12-practice-exam-1.md: heading says 100 questions
  [ok] 13-practice-exam-2.md: 100 stems  (want 100)
  [ok] 13-practice-exam-2.md: heading says 100 questions
  [ok] 14-practice-exam-3.md: 100 stems  (want 100)
  [ok] 14-practice-exam-3.md: heading says 100 questions
  [ok] manuscript-publish total stems = 800  (want 800 = strip_verify 800)
== Built PDF
  [ok] KDP-LISTING states pdfinfo pages = 307  (307)
  [ok] PDF printed stems = 800  (want 800)
  [ok] PDF printed answer keys = 800  (want 800)
  [ok] PDF exam headings = 3 x ['100']
  [ok] PDF title page: 800 + 3 Full-Length
  [ok] PDF prints the CONVENTIONS section 6 disclaimer verbatim
  [ok] PDF has no EPA-approved study material / official guide / actual exam questions claims  (none)

listing_consistency: RESULT PASS
```

---

## Appendix: Keyword research 2026-11-12

**Method.** Read-only GETs to `https://completion.amazon.com/api/2017/suggestions?mid=ATVPDKIKX0DER&alias=<alias>&prefix=<prefix>&limit=11`, default client headers, 0.4 s between calls, no login, no cookies. 477 calls (403 `stripbooks`, 74 `aps`), 0 errors, 0 bot checks; 346 prefixes returned at least one suggestion, 432 distinct suggestions. Prefix set: "epa 608" (+ space, + a-z, + study guide / practice / book / test / type / type 1-3 / universal / certification / refrigerant / exam / flash / core / manual / handbook / hvac / prep / workbook / small / q), "608 ", "608 study/cert/certification/certified", "section 608", "epa", "epa certification", "epa type 1/2/3", "universal epa", "epa universal", "universal certification", "epa license/card/exam/test/prep/study guide/certified", "refrigerant" (+ a-z, certification, handling, recovery, technician, book, guide, safety, license), "refrigeration" (+ and air / book / technician / certification / cycle / mechanic), "hvac" (+ a-z), "hvacr" (+ a-z), "hvac books" (+ a-z), "hvac certification" (+ a-z subset, study, exam, test), "hvac exam" (+ letters), "hvac study" (+ letters), "hvac test/test prep/prep/practice/training/apprentice/technician/journeyman/license/licensing/spanish/reference/handbook/textbook/workbook/beginners/student/school/tech/safety/code/refrigerant/epa", "a2l", "a2l refrigerant/training/book/certification", "r-454b", "r454b", "r-32", "r32", "r410a", "recovery", "core exam", "nate", "type 1 type 2", "type 2 certification", "air conditioning", "air conditioning and r(efrigeration)", "ac technician/certification", "technician certification", "certification exam/test", "trade school/exam", "clean air act", "ozone", "leak detection/repair", "evacuation", "chiller", "low pressure", "small appliance", "heat pump", "freon" (brand check only).

**Book-intent suggestions found (`stripbooks` unless marked [A] = all departments):**

- EPA 608 stem: *epa 608 study guide*; *epa 608 study guide 2025-2026*; *epa 608 universal study guide*; *epa 608 practice test*; *epa 608 test prep*; *epa 608 exam prep*; *epa 608 type 2 study guide*; *epa 608 type 1 license test*; *epa 608 refrigerant certification study guide*; *epa 608 certification study guide*; *epa 608 handbook*; *epa 608 manual 10*; *epa 608 audiobook*; *epa 608 cards* / *flash cards*; *epa 608 notebook*; *epa 608 book in spanish*; *epa 608 gia de estudio*; *epa 608 esco*; *epa 608 hvac flash cards*. [A] adds *epa 608 study guide 2026 2027*, *epa 608 universal certification study guide*, *epa 608 universal study guide 2026 2027*, *epa 608 certification exam prep*, *epa 608 exam study guide*, *epa 608 practice exams*, *epa 608 test questions*, *epa 608 universal certification book*, *epa 608 universal reference manual*, *epa 608 study book*, *epa 608 preparatory manual*, *epa 608 for dummies*, *epa 608 en español*.
- Section / EPA stems: *section 608 certification exam preparatory manual 10th edition* (a certifying organization's product); *608 study guide*; *608 certificate*; *epa certification study guide*; [A] *epa certification book*, *epa certification part 608 training*; *universal epa study guide*; *epa 608 universal certification study guide* (from "universal certification"); *epa study guide 2026-2027*; [A] *epa test book*, *epa test 608 booklet*, *epa exam study guide*. "epa type 1/2/3", "type 1 certification", "refrigerant certification", "608 certification", "a2l certification", "epa 608 core", "epa 608 type 3" returned nothing.
- HVAC stem: *hvac books*; *hvac certification book*; *hvac certification exam*; *hvac certification study book*; *hvac exam prep*; *hvac exam book*; *hvac test prep book*; *hvac prep book*; *hvac study book*; *hvac study guide*; *hvac study epa 608*; *hvac study cards*; *hvac epa 608 study guide*; *hvac training book*; *hvac books training*; *hvac technician book*; *hvac technician training books*; *hvac tech book*; *hvac school book*; *hvac apprentice book*; *hvac beginners book*; *hvac for beginners book*; *hvac reference book 2026*; *hvac handbook*; *hvac textbook*; *hvac workbook 2026*; *hvac fundamentals*; *hvac books refrigeration*; *hvac books electrical*; *hvac books nate certified*; *hvac books in spanish*; *hvac journeyman books for test*; *hvac licensing study guide*; *hvac license study guide*; *hvac for dummies*. [A] adds *hvac certification study guide 2026*, *hvac certification book epa test*, *hvac study guide 2026-2027*, *hvac study guide for universal certification in pennsylvania*, *hvac books for beginners*, *hvac apprentice workbook*, *hvac exam test prep samuel*.
- HVACR / refrigeration stems: *hvacr book*; *hvacr level 2 6th edition*; *hvacr nccer*; *hvacr wiring & schematics handbook*; [A] *hvacr level 1 book*, *hvacr electrical troubleshooting manual*; *air conditioning and refrigeration books*; [A] *air conditioning and refrigeration troubleshooting handbook*; *modern refrigeration and air conditioning*; *refrigeration and air conditioning technology 10th edition book*; *commercial refrigeration book*; *refrigerant technician handbook*; *technician certification for refrigerants*; *refrigerant book*; *refrigerant guide*; *chiller book*; *heat pump book*; *clean air act book* ([A] *clean air act handbook*); *a2l book*; [A] *a2l refrigerant book*.
- Merchandise only (no book intent): "refrigerant" (+ most letters), "a2l", "r-454b"/"r454b", "r-32"/"r32", "r410a", "recovery", "leak detection", "evacuation", "hvac" + most letters, "hvac test", "hvac technician", "hvac training" [A], "hvac safety", "refrigerant handling", "refrigerant recovery" [A], "epa certified" [A], "608 " [A] (bearings, shoes). "nate" returns *Nate the Great*; "freon" returns unrelated "french" items; "hvac spanish", "a2l training", "refrigerant license", "epa license" return nothing.

**Competitor titles/subtitles (ordinary web search, 2026-11-12; Amazon pages themselves not read).** Phrases competitors target: "EPA 608 Study Guide 2026-2027: Complete EPA Section 608 Certification Exam Review with Step-by-Step Content Explanation, 13 Full-Length Practice Tests (2,000+ Questions) and Test-Taking Strategies"; "EPA 608 Certification Study Guide 2026-2027: Complete Guide to EPA 608 Exam Prep, Refrigerant Handling, and HVAC Safety"; "EPA 608 Universal Exam Prep: Study Guide and 400 Practice Questions for the Section 608 Universal Certification (Unofficial)"; "EPA 608 Study Guide: Complete Exam Preparation and Review for HVAC Technicians, Including Practice..."; "EPA 608 Exam Study Guide - Ultimate Preparatory Manual To Get Your Certification - HVAC Technician Study Guide"; "EPA 608 Type II Exam Prep 2026-2027"; "EPA 608 Study Guide for Busy People"; "The Complete EPA 608 Certification Study Guide"; plus the certifying organization's "Section 608 Certification Exam Preparatory Manual" (9th / 10th edition). Shared vocabulary: *Section 608*, *Certification*, *Exam Prep/Review*, *HVAC Technician(s)*, *Refrigerant Handling*, *Practice Tests*, *2026-2027*. Our title/subtitle + boxes now cover every one of those words except the year range and the superlatives ("Ultimate", "Complete" claims), which stay out on purpose.

**Blocked / unreadable (recorded, not worked around):** `amazon.com/s?k=epa+608+study+guide&i=stripbooks` → HTTP 503; `ereaderiq.com/dp/B0FVT1V29J` → HTTP 403. No Amazon Best Sellers category page was readable through search, so competitor category placement is unverified.
