<!-- drafting-notes
Front matter for PressurePass Book 3 (API 653 Aboveground Storage Tank Inspector, FINAL book in
the series). REQUIRED: three disclaimers — (1) API/ASME/ASM International non-affiliation,
including a nominative-fair-use trademark statement covering "API," "API 653," "API 650," and the
related API RP numbers (571, 575, 576, 577, 651, 652); (2) an explicit no-reproduced-text
statement — this book reproduces no clause, table row, figure, or close paraphrase from any
document in the reference stack; (3) a study-current-editions-per-effectivity-sheet notice. Pen
name "Cole Brandt" per series convention (shared with Books 1-2 and the WeldPass CWI series).
Title/subtitle match generate_book.py TITLE/SUBTITLE constants and KDP-LISTING.md.

Per PP653-DRAFTING-CONVENTIONS.md, this book carries NO ASME PCC-2, B16.5, B31.3, or ASME
Section VIII disclaimer language because none of those documents are in this book's reference
stack at all (API 653 + API 650 handle repair/alteration/reconstruction internally) -- naming
them here would be misleading. ASM International is named because the official BOK states some
of its exam figures are reprinted with ASM International's permission; this book reprints none
of those figures and carries its own non-affiliation line for ASM International alongside API
and ASME.

[VERIFY] items on this page map to SME-PUNCHLIST.md: row 3 (eligibility ladder), row 6
(reference-stack edition list / ten-document stack). The 8-week study-plan table maps to this
book's own chapter list (CONTENT-OUTLINE.md CHAPTER_ORDER) and carries no exam-fact [VERIFY] of
its own -- it describes this book's structure, not a real-world exam fact. No practice items
appear in this file (front matter is out of the 745-item budget per CONTENT-OUTLINE.md). Comment
stripped at build.
-->

# API 653 Exam Prep 2026-2027

**Aboveground Storage Tank Inspector Certification Prep — 685 Practice Questions, Calculation Workshop & 2 Simulated Exams**

**PressurePass Series · Book 3 of 3 (FINAL)**

Cole Brandt

\newpage

### Copyright

Copyright © 2026 Cole Brandt. All rights reserved.

No part of this book may be reproduced, distributed, or transmitted in any form or by
any means, including photocopying, recording, or other electronic or mechanical methods,
without the prior written permission of the publisher, except for brief quotations
embodied in critical reviews and certain other noncommercial uses permitted by copyright
law.

This publication is an independent study aid. It is not affiliated with, authorized by,
endorsed by, or sponsored by the American Petroleum Institute (API), the American Society
of Mechanical Engineers (ASME), or ASM International.

\newpage

### Trademark and non-affiliation notice

**API.** This book is an independent study aid and is **not affiliated with, authorized
by, endorsed by, or sponsored by the American Petroleum Institute (API)**. "API," "API
653," "API 650," and the API RP designations referenced in this book (API RP 571, 575,
576, 577, 651, and 652) are trademarks of the American Petroleum Institute. They are used
in this book solely to **identify** the certification exam and the reference publications
this guide prepares candidates for, under nominative fair use — such use implies no
affiliation, sponsorship, or endorsement by API.

**ASME and ASM International.** This book is likewise **not affiliated with, authorized
by, endorsed by, or sponsored by the American Society of Mechanical Engineers (ASME)** or
by **ASM International**. "ASME" and the ASME Boiler and Pressure Vessel Code Section
designations referenced in this book (Section V and Section IX) are trademarks of ASME;
"ASM International" is a trademark of ASM International. All are used here only to
identify the reference standards this guide teaches candidates to navigate. No figure,
table, or illustration attributed to ASM International, ASME, or API appears anywhere in
this book.

**No reproduced code text.** This book reproduces **no text** from API 653, API 650, API
RP 571, API RP 575, API RP 576, API RP 577, API RP 651, API RP 652, ASME BPVC Section V,
or ASME BPVC Section IX — not a clause, not a table entry, not a close paraphrase, and not
a figure. Every reference to a real paragraph, table, annex, or article in this book cites
only its **location** and **topic**, explained in the author's own original words with the
author's own invented worked examples. Where this guide needs realistic numbers for a
calculation — an allowable stress, a shell-course thickness reading, a settlement
elevation, a joint-efficiency selection — those numbers are invented for teaching purposes
on this book's own Practice Tank File, and are never presented as a real value published
in an API 653 joint-efficiency table, an API 650 allowable-stress table, or any other code
table. For the actual text of any standard named in this book, obtain the current official
publication directly from API or ASME.

All other trademarks appearing in this book are the property of their respective owners.

\newpage

### Important notice — please read before you study

This guide targets the exam cycle current at the time of writing. Here is how the system
works: API locks down exactly which version of every reference document each exam window
is tested against, and it publishes that lock-down as the Publications Effectivity Sheet
on the API ICP website. Because API revises its documents on its own schedule, the
version in force can change from one exam window to the next. **Before you study a single
reference number in this book, pull up the effectivity sheet for your own exam window and
confirm which document versions apply to your sitting.** A code paragraph can move, a
table can be renumbered, or a topic can shift in or out of scope between document
versions, and this book cannot track that in real time after publication.

At the time of writing, the effective reference stack for API 653 spans ten documents: API
653 itself; API Standard 650; API RP 571, RP 575, RP 576, RP 577, RP 651, and RP 652; and
ASME BPVC Section V and Section IX — each pinned to a specific edition, and in several
cases (RP 571, RP 576, RP 651, and Section V) to a specific subset of that document's
sections or articles [VERIFY]. Study the **current official editions** of every one of
these documents per your own exam window's Publications Effectivity Sheet, not the
edition list summarized here, which reflects the cycle in force when this book was
written.

This book is a **training supplement**, not a substitute for the official API 653 code,
the reference publications it draws on, or direct guidance from API. It will not enroll
you in the exam, confirm your eligibility, or replace hands-on field experience. Use it to
build the navigation speed, calculation fluency, and applied judgment the real exam
rewards — then verify every scope and eligibility question directly with API before you
register [VERIFY].

Nothing in this book is engineering advice, an inspection procedure, or a substitute for a
qualified Authorized Inspection Agency, your employer's procedures, or the governing code
edition in force at your facility. The author and publisher accept no liability for how
this material is used in the field. Every safety-critical or regulatory decision should be
verified against the current code edition and a qualified professional.

\newpage

### How to use this book

This guide is built around the same model the real API 653 exam uses: a closed-book half
that rewards what you have genuinely learned, and an open-book half that rewards how fast
and accurately you can navigate a reference stack you did **not** memorize. Chapter 1 maps
that structure in full. Every teaching chapter after it ends with a drill and a complete
answer key so you can check your work immediately, and the book closes with two full-length
timed simulated exams and a rapid-fire recall drill.

Three reader paths through this book, depending on where you are starting from:

- **First-timer.** You are sitting the API 653 exam for the first time and want a full,
  structured pass through everything it covers. Start at Chapter 1 and work straight
  through in order — closed-book core, calculation bench, open-book navigation maps, then
  the simulated exams. The 8-week plan below is built for exactly this path.
- **Retaker.** You have sat the exam before and know which half cost you the most points.
  If it was the closed-book half, spend your first pass on Part 2 (Chapters 2 through 10
  plus their mixed reviews) before circling back to the calculation bench and navigation
  maps. If it was the open-book half, move quickly through Part 2 as a refresher and spend
  the bulk of your remaining time in Part 4 (navigation maps) and the open-book simulated
  exam — that is where lookup speed, not raw knowledge, decides the outcome.
- **Calculation-weak.** If numbers are where you lose confidence, do not skip ahead to the
  calculation bench cold. Read Part 2 first so the underlying concepts — corrosion rate,
  joint efficiency, minimum shell thickness — are familiar before you drill the math
  itself. Then slow down in Part 3 (Chapters 12 and 12b): work every station's worked
  example by hand before attempting the drill items, and redo any item you miss until the
  full formula → substitution → result path is automatic in **both** US customary and SI
  units — remembering that a few tables in this reference stack are single-unit and must
  be read exactly as the question presents them.

Every teaching section in this book uses the same four beats:

- **what it is** — the concept in plain words.
- **why it matters** — what it costs you on the exam or in the field if you miss it.
- **on the test** — how the topic is typically framed on the API 653 exam.
- **memory hook** — a short line to lock it in.

Chapter 5 (damage mechanisms) uses an expanded version of this format built specifically
for mechanism-by-mechanism recall. Chapter 13 (navigation maps) and both simulated exams
use a timed find-the-location format instead of the standard drill — the skill being
trained there is lookup speed, not recall.

This is **Book 3 of 3 in the PressurePass series**, and the final entry. Book 1 (API 510,
Pressure Vessel Inspector) and Book 2 (API 570, Piping Inspector) cover the vessel and
piping sides of fixed-equipment inspection with the same format; together with this book's
aboveground-storage-tank coverage, the three-book set spans the full fixed-equipment
inspection credential family.

\newpage

### An 8-week study plan

This plan assumes roughly one hour a day, six days a week, and is built for the
first-timer path above. Retakers and calculation-weak readers should compress or extend
individual weeks per the guidance in "How to use this book."

| Week | Focus | Chapters | Goal |
|---|---|---|---|
| 1 | Part 1 — the exam, decoded | Ch 1 | Understand the exam's shape: closed-book vs. open-book, the effectivity-sheet system, eligibility, scoring, and the API 650/RP 651 exclusion lists as study-scope tools |
| 2 | Part 2 — closed-book core, first pass | Ch 2–2b | API 653 scope, definitions, inspection types and intervals, suitability-for-service; repair, alteration, reconstruction, and rerating authority |
| 3 | Part 2 — inspection practice and records | Ch 3–4, Mixed Review 1 | API 575 aboveground-tank inspection practice — floor, shell, roof, and appurtenance evaluation; data evaluation and record-keeping |
| 4 | Part 2 — damage mechanisms, cathodic protection, linings | Ch 5–7 | The full set of tested API 571 tank damage mechanisms cold; API RP 651 cathodic protection; API RP 652 bottom linings |
| 5 | Part 2 — relief devices, welding, WPS/PQR, NDE | Ch 8–10, Mixed Reviews 2–3 | Relief-device inspection and welding rules for tanks; the Section IX WPS/PQR/WPQ review workshop; NDE methods across the four tested ASME V articles |
| 6 | Part 3 — calculation bench | Ch 12–12b | Every tested calculation station — corrosion rate through settlement evaluation and existing-shell minimum thickness — worked in both unit systems |
| 7 | Part 4 — open-book navigation | Ch 13 | Build the map of where every reference document in the ten-document stack keeps its answers, and drill the find-the-paragraph skill against the clock |
| 8 | Part 5 — full-speed rehearsal | Sim 1 (closed-book), Sim 2 (open-book), Rapid-fire | Run both timed simulated exams under real conditions at least once each, then close with the rapid-fire drill the night before your exam |

**Memory hook for the whole book:** *know where it lives, know how to calculate it, then
prove both against the clock.*

\newpage
