# NEC 2026 Location Map (Gate 0)

**Status: BLOCKED — partial. Only article-level rows are verified.**

Date: 2026-09-28. Source: NFPA 70-2026 free-access viewer,
https://link.nfpa.org/free-access/publications/70/2026 (1005 pages).

## Why this is partial

The free-access viewer shows each code page as an **image**. The page contains no
text layer (it has a background-image page and a blank overlay). The only
machine-readable text is the left-hand table of contents, which lists articles
but not sections. Under the NFPA view-only terms, the only way to read a page
body is a screenshot, and every Playwright screenshot is written to disk. Saving
screenshots is not allowed. An in-memory OCR attempt was refused by the
permission system. So every row that needs a section number, table number,
part title or numeric value is still **N** until a person reads it on screen.

## Rules for drafters

- Cite a location **only if** its row says `verified = Y`.
- Every **N** row stays a `[VERIFY: ...]` tag in the manuscript. Do not write
  the location in as fact.
- The "2023 location" column is **2023 (not verified in viewer)**. It comes from
  memory and may be wrong. Chapter 2 is the only chapter that may use it, and
  only with the "(2023)" label.
- Viewer page numbers are the page positions in the NFPA viewer, not the
  printed page numbers of the code book.

## Map

| # | topic | 2026 location | 2023 location — 2023 (not verified in viewer) | verified (Y/N) | evidence |
|---|---|---|---|---|---|
| 1 | Home of branch-circuit, feeder and service load calculations | **Article 120** (Chapter 1), viewer p. 81 | Article 220 | **Y** | viewed chapter TOC (Chapter 1 article list, Article 120 entry and its title) in NFPA 70-2026 free viewer, 2026-09-28 |
| 2 | Dwelling general lighting load section | NOT CONFIRMED (inside Art. 120) | 220.41 (dwelling general lighting) with 220.14(J) for outlets included | N | page body is image-only; section numbers not readable without saving a screenshot |
| 3 | Dwelling general lighting **unit load value** | NOT CONFIRMED (expected 2 VA/ft², unverified) | 3 VA/ft² | **N** | same as row 2. **STOP-condition anchor, not confirmed** |
| 4 | Small-appliance and laundry circuit loads | NOT CONFIRMED | 220.52(A) small-appliance 1500 VA per circuit; 220.52(B) laundry 1500 VA | N | same as row 2 |
| 5 | Standard calculation method (feeders/services) | NOT CONFIRMED | Art. 220 Part III (220.40 onward); lighting demand factors Table 220.45 | N | same as row 2 |
| 6 | Optional dwelling calculation method | NOT CONFIRMED | Art. 220 Part IV, 220.82 (dwelling unit) | N | same as row 2 |
| 7 | Article 310 (Conductors for General Wiring) exists | Article 310, viewer p. 220 | Article 310 | Y | viewed chapter TOC (Chapter 3 article list, Article 310 entry) in NFPA 70-2026 free viewer, 2026-09-28 |
| 8 | Ampacity table | NOT CONFIRMED (expected Table 310.16) | Table 310.16 | N | table body is image-only |
| 9 | Ampacity adjustment (more than 3 current-carrying conductors) | NOT CONFIRMED | 310.15(C)(1) | N | image-only |
| 10 | Ampacity ambient-temperature correction | NOT CONFIRMED | 310.15(B)(1) (Table 310.15(B)(1)(1)) | N | image-only |
| 11 | Chapter 9 Tables exist | Chapter 9 — Tables (TOC entry) | Chapter 9 | Y | viewed chapter TOC (Chapter 9 Tables entry) in NFPA 70-2026 free viewer, 2026-09-28 |
| 12 | Conduit-fill tables inside Chapter 9 | NOT CONFIRMED (expected Tables 1, 4, 5, 8 and Informative Annex C) | Ch. 9 Table 1 (fill %), Table 4 (raceway area), Table 5 (conductor area), Table 8 (conductor properties); Informative Annex C | N | image-only. Informative Annex C appears in the TOC as conduit/tubing/cable-tray fill tables for same-size conductors (article-level evidence only) |
| 13 | Article 314 (boxes, conduit bodies) exists | Article 314, viewer p. 238 | Article 314 | Y | viewed chapter TOC (Chapter 3 article list, Article 314 entry) in NFPA 70-2026 free viewer, 2026-09-28 |
| 14 | Box-fill section | NOT CONFIRMED (expected 314.16) | 314.16; Table 314.16(A) and 314.16(B) | N | image-only |
| 15 | Article 250 (Grounding and Bonding) exists | Article 250, viewer p. 140 | Article 250 | Y | viewed chapter TOC (Chapter 2 article list, Article 250 entry) in NFPA 70-2026 free viewer, 2026-09-28 |
| 16 | Article 250 part structure | NOT CONFIRMED | Parts I General; II System Grounding; III Grounding Electrode System and Grounding Electrode Conductor; IV Enclosure, Raceway and Service Cable Connections; V Bonding; VI Equipment Grounding and Equipment Grounding Conductors; VII Methods of Equipment Grounding; VIII Direct-Current Systems; IX Instruments, Meters and Relays; X Grounding of Systems and Circuits over 1000 V | N | part headings are inside image pages. Note: the 2026 TOC has a separate Article 270 for grounding and bonding of systems over 1000 V, so a 2023-style Part X is probably gone. This is an inference, not verified |
| 17 | Article 430 (Motors) exists | Article 430, viewer p. 388 | Article 430 | Y | viewed chapter TOC (Chapter 4 article list, Article 430 entry) in NFPA 70-2026 free viewer, 2026-09-28 |
| 18 | Motor full-load current tables | NOT CONFIRMED (expected Tables 430.248 single-phase / 430.250 three-phase) | Table 430.248 (1-ph), Table 430.250 (3-ph) | N | image-only |
| 19 | Branch-circuit short-circuit and ground-fault protection table | NOT CONFIRMED (expected Table 430.52) | Table 430.52 | N | image-only |
| 20 | Class-circuit article numbers present in 2026 | Art. 206 Non-Power-Limited Remote-Control and Signaling Circuits (Chapter 2, viewer p. 96); Articles 724 (p. 760), 725 (p. 762), 726 (p. 762) in Chapter 7, each titled "Class …" | Art. 724 Class 1; Art. 725 Class 2 and Class 3; Art. 726 Class 4 (fault-managed power) | Y | viewed chapter TOC (Chapter 2 and Chapter 7 article lists) in NFPA 70-2026 free viewer, 2026-09-28. The TOC cuts the 724/725/726 titles off after "Class" |
| 21 | Which class number lives in which of 206 / 724 / 725 / 726 | NOT CONFIRMED | see row 20 | N | the TOC truncates the titles, and the article scope pages are image-only |
| 22 | Other article-level renumbering visible in the 2026 TOC | Art. 130 Energy Management Systems (Ch. 1, p. 92); Arts. 245, 265, 266, 267, 268, 270 (over-1000 V overcurrent, branch circuits, feeders, outside circuits, services, grounding/bonding); Art. 305 (wiring-methods general, over 1000 V); Art. 315 (medium-voltage conductors and cable); Art. 495 (equipment over 1000 V); Art. 750 now Grounding and Bonding of Limited-Energy Systems; Art. 742 Overvoltage Protection of Limited-Energy Systems | Energy management was Art. 750; MV conductors were Art. 311; over-1000 V equipment was Art. 490; over-1000 V rules were Parts inside 210/215/225/230/240/250/300 | Y (2026 side only) | viewed chapter TOC (Chapters 1, 2, 3, 4, 7 article lists) in NFPA 70-2026 free viewer, 2026-09-28 |
| 23 | Front-matter "what's new" / renumbering notice | NOT CONFIRMED | n/a | N | front matter ("Important Notices", etc.) is image-only; no readable renumbering notice |

**Count: 8 Y / 15 N.**

## Anchor results

- **Article 120 is the home of load calculations: CONFIRMED (Y).**
- **Dwelling general lighting unit load: NOT CONFIRMED (N).** This meets the brief's
  STOP condition. Chapters 2 and 13 must not rely on "2 VA/ft²" until someone
  reads it on screen.

## How to clear the N rows

A person opens the viewer, goes to each viewer page listed above (Art. 120 at
p. 81, Art. 250 at p. 140, Art. 310 at p. 220, Art. 314 at p. 238, Art. 430 at
p. 388, Arts. 724–726 at pp. 760–762, then Chapter 9), reads the value on
screen, and fills in the row with the evidence line
"viewed <location> in NFPA 70-2026 free viewer, <date>".
