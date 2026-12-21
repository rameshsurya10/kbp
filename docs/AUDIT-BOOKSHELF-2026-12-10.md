# KDP bookshelf audit: live paperback keywords and categories (2026-12-10)

This audit is read-only. It covers the 35 paperbacks on the KDP bookshelf, read from each "Edit Title Details" page. Nothing was changed or saved. Kindle editions have their own keyword sets and were not audited.

## 1. Compliance risks in LIVE metadata (fix first; the account is one strike from termination)

| Book | Live keyword | Problem |
|---|---|---|
| Everyday AI for Beginners | `self employment remote income streams` | "income" is the word family that got AI Money Moves blocked (2026-04-22). Posture rule 3: no income wording in metadata. |
| CDL Hazmat | ` pass first attempt test taking strategies` | Pass claim. Our copy rules ban pass claims. |
| CDL Air Brakes | `pass first attempt test taking strategies` | Same problem. |
| ICC Fire Inspector II | `fire inspection and code enforcement 9th` | This is the title of another publisher's book (IFSTA). KDP keyword rules forbid other books' titles. |
| ICC Fire Inspector II | `IFSTA fire inspection code enforcement` | Another publisher's brand plus its title. |
| ICC Fire Inspector II | `life safety code exam study` | "Life Safety Code" is an NFPA registered mark. Lower risk. |

## 2. Broken or wasted slots

- CDL Hazmat: the keyword ` H written knowledge prep trucking workbook` starts with a stray space and a lone "H".
- Stray leading or trailing spaces:
  - CDL Hazmat: 2 keywords
  - CDL Air Brakes: 1
  - CDL School Bus: 1
  - ICC Fire Inspector II: `fire prevention officer practice test` has trailing spaces
- ADHD Advantage has only **2 of 3** categories filled: ADHD, and Mood Disorders.

## 3. Off-target keywords: they bring the wrong browsers

- **SIE:** `finance career books financial advisor`, `municipal bonds book mutual funds options` and `anti money laundering books finra rules` pull general investing readers, not exam takers. The listing file already said to drop slots 5 and 6 first.
- **EPA 608:** `air conditioning and refrigeration` and `beginners reference for trade school students` are general HVAC, not the certification exam.
- **PSI Real Estate:** `home sales career certification book` is career browsing, not exam prep.
- **Everyday AI:** most slots target entrepreneurs and side hustles. Examples: `solopreneur entrepreneur home work` and `ecommerce printables templates shop`. They don't target AI beginners, and they sit close to the income framing that triggered the block.
- **High-Protein Cookbook:** `weeknight dinner`, `freezer meals`, `sheet pan dinners` and `family friendly dinners` are huge, flooded terms. None of them signals protein. Title words are excluded by the posture rule, but terms such as "macro friendly" or "gym meal prep" are still available.

## 4. What is NOT the problem

- **Missing exam names in keywords** (SIE, CCMA, CRCST, EPA 608, PTCB, etc.) is deliberate. Posture rule 1 says no keyword repeats a title or subtitle word, and Amazon indexes the title anyway. Buyers who search an exam name can still find the book.
- **Categories:** every exam book has at least one Test Preparation, Study Guides or Vocational Tests node. The best sellers (ICC I/II, CWI Complete) use the same kind of categories as the non-sellers.
- **Conclusion:** the metadata is not why the big-shelf books (TEAS, HESI, ASVAB, PSI Real Estate, SIE, CCMA, Phlebotomy, CRCST, EPA, EA) don't sell. They are findable by title. They lose at the conversion step: 0 reviews, no ads, and shelves owned by brand publishers.

## 5. Raw data

All 35 records (id, title, subtitle, 7 keywords, 3 category paths) are stored in the Chrome tab's localStorage key `__aud` on kdp.amazon.com. They stay there until the browser's storage is cleared.

Paperback IDs:

| ID | Book |
|---|---|
| 8VDX2KNQ67Y | CRCST |
| Y85RAXJMWD8 | High-Protein |
| 8KHTYNHEVT4 | Amish Pantry |
| 4B4HPEXNDZN | EA Part 3 |
| 8R8JJ32D46K | EA Part 2 |
| WDTBKCWYXZ7 | EA Part 1 |
| 2YET0V2PXHC | EPA 608 |
| M8KFAH4XWJJ | CCMA |
| 6GZSHB9R05A | SIE |
| CERY0NTQ5XH | Phlebotomy |
| GQKP9BTA13Z | CDL Doubles |
| 42FTCC027EB | HESI |
| MHXFV3YE22Q | TEAS |
| 49203S5V9HP | CWI Part A |
| WZD4CXSGS1X | CWI Part B |
| 4D0P3D9Q0J8 | Calm the Chaos |
| MC6RHA283YK | CWI Complete |
| AQKYNDB8YP8 | API 653 |
| 8X7Z0KBA7SA | API 510 |
| RG4P12EBH1T | ASVAB |
| YMFYDHV5N0M | Burrow & Bond |
| 801BZZBVGQM | PSI Real Estate |
| TXKQ5ZNZ7AF | CDL Air Brakes |
| WSAPWFAM4V6 | CDL Passenger |
| 4F7JXV836CK | PTCB |
| G18T7H6QKHK | CWI Part C |
| Y6XKRC0G0K6 | ICC Fire Inspector II |
| JSADP5EFJK7 | ICC Fire Inspector I |
| JQ9SCSWJPZT | API 570 |
| EFZXFE0QGXD | CDL Tanker |
| MEE9XECGHBJ | CDL School Bus |
| WTJMMDFFV54 | CDL Hazmat |
| GD07XXDMPSX | Mindful Drinking |
| ANG16B3PRXC | ADHD Advantage |
| EWQRTDXFGVS | Everyday AI |
