<!-- drafting-notes
Front matter for PressurePass Book 2 (API 570 Piping Inspector). REQUIRED: three
disclaimers — (1) API non-affiliation, including a nominative-fair-use trademark statement
covering "API," "API 570," and the related API RP numbers (571, 574, 576, 577, 578); (2) ASME
+ ASM International non-affiliation (ASM International is named in the official BOK because
some BOK figures are reprinted with its permission — this book reprints none of those figures
and carries its own non-affiliation line for ASM International alongside ASME); (3) an
explicit statement that this book reproduces no text from any API or ASME publication in the
book's reference stack — no clause, no table row, no close paraphrase, anywhere in the
manuscript. Pen name "Cole Brandt" per series convention. Title/subtitle match
generate_book.py TITLE/SUBTITLE constants and KDP-LISTING.md.
[VERIFY] items on this page: the eligibility-ladder claim (readers must confirm current API
570 certification eligibility requirements directly with API) is flagged, matching
SME-PUNCHLIST.md row 3. The reference-stack edition list mirrors SME-PUNCHLIST.md row 6. The
8-week study-plan table maps to this book's own chapter list (CONTENT-OUTLINE.md) and carries
no exam-fact [VERIFY] of its own — it describes this book's structure, not a real-world exam
fact. No practice items appear in this file. Comment stripped at build.
-->

# API 570 Exam Prep 2026-2027

**Piping Inspector Certification Prep — 685 Practice Questions + 60 Rapid-Fire Flashcards, Calculation Workshop, Closed-Book & Open-Book Practice Exams**

**PressurePass Series · Book 2 of 3**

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
570," and the API RP designations referenced in this book (API RP 571, 574, 576, 577, and
578) are trademarks of the American Petroleum Institute. They are used in this book
solely to **identify** the certification exam and the reference publications this guide
prepares candidates for, under nominative fair use — such use implies no affiliation,
sponsorship, or endorsement by API.

**ASME and ASM International.** This book is likewise **not affiliated with, authorized
by, endorsed by, or sponsored by the American Society of Mechanical Engineers (ASME)** or
by **ASM International**. "ASME," the ASME Boiler and Pressure Vessel Code Section
designations (Section V and Section IX), "ASME B16.5," "ASME B31.3," and "ASME PCC-2" are
trademarks of ASME; "ASM International" is a trademark of ASM International. All are used
here only to identify the reference standards this guide teaches candidates to navigate.
No figure, table, or illustration attributed to ASM International, ASME, or API appears
anywhere in this book.

**No reproduced code text.** This book reproduces **no text** from API 570, API RP 571,
API RP 574, API RP 576, API RP 577, API RP 578, ASME BPVC Section V, ASME BPVC Section
IX, ASME B16.5, ASME B31.3, or ASME PCC-2 — not a clause, not a table entry, not a close
paraphrase, and not a figure. Every reference to a real paragraph, table, or article in
this book cites only its **location** and **topic**, explained in the author's own
original words with the author's own invented worked examples. Where this guide needs
realistic numbers for a calculation — an allowable stress, a thickness reading, a
flange rating, a pressure — those numbers are invented for teaching purposes on this
book's own Practice Piping Circuit File and Practice Flange Table, and are never presented
as a real value published in a B31.3 Appendix-A stress table, a B16.5 rating table, or any
other code table. For the actual text of any standard named in this book, obtain the
current official publication directly from API or ASME.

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

At the time of writing, the effective reference stack for API 570 spans eleven documents:
API 570 itself; API RP 571, RP 574, RP 576, RP 577, and RP 578; ASME BPVC Section V and
Section IX; ASME B16.5; ASME B31.3; and ASME PCC-2 — each pinned to a specific edition,
and in three cases (RP 571, RP 576, and Section V) to a specific subset of that document's
sections or articles [VERIFY]. Study the **current official editions** of every one of
these documents per your own exam window's Publications Effectivity Sheet, not the
edition list summarized here, which reflects the cycle in force when this book was
written.

This book is a **training supplement**, not a substitute for the official API 570 code,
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

This guide is built around the same model the real API 570 exam uses: a closed-book half
that rewards what you have genuinely learned, and an open-book half that rewards how fast
and accurately you can navigate a reference stack you did **not** memorize. Chapter 1 maps
that structure in full. Every teaching chapter after it ends with a drill and a complete
answer key so you can check your work immediately, and the book closes with two full-length
timed simulated exams and a rapid-fire recall drill.

Three reader paths through this book, depending on where you are starting from:

- **First-timer.** You are sitting the API 570 exam for the first time and want a full,
  structured pass through everything it covers. Start at Chapter 1 and work straight
  through in order — closed-book core, calculation bench, open-book navigation maps, then
  the simulated exams. The 8-week plan below is built for exactly this path.
- **Retaker.** You have sat the exam before and know which half cost you the most points.
  If it was the closed-book half, spend your first pass on Part 2 (Chapters 2–11) and the
  mixed reviews before circling back to the calculation bench and navigation maps. If it
  was the open-book half, move quickly through Part 2 as a refresher and spend the bulk of
  your remaining time in Part 4 (navigation maps) and the open-book simulated exam — that
  is where lookup speed, not raw knowledge, decides the outcome.
- **Calculation-weak.** If numbers are where you lose confidence, do not skip ahead to the
  calculation bench cold. Read Part 2 first so the underlying concepts — corrosion rate,
  weld joint quality factor, minimum required thickness — are familiar before you drill the
  math itself. Then slow down in Part 3 (Chapters 12 and 12b): work every station's worked
  example by hand before attempting the drill items, and redo any item you miss until the
  full formula → substitution → result path is automatic in **both** US customary and SI
  units.

Every teaching section in this book uses the same four beats:

- **what it is** — the concept in plain words.
- **why it matters** — what it costs you on the exam or in the field if you miss it.
- **on the test** — how the topic is typically framed on the API 570 exam.
- **memory hook** — a short line to lock it in.

Chapter 5 (damage mechanisms) uses an expanded version of this format built specifically
for mechanism-by-mechanism recall. Chapter 13 (navigation maps) and both simulated exams
use a timed find-the-location format instead of the standard drill — the skill being
trained there is lookup speed, not recall.

This is **Book 2 of the PressurePass series**. Book 1 (API 510, Pressure Vessel Inspector)
covers the vessel side of fixed-equipment inspection with the same format, and Book 3
(API 653, Aboveground Storage Tank Inspector) follows next for readers pursuing the
broader fixed-equipment inspection credential set.

\newpage

### An 8-week study plan

This plan assumes roughly one hour a day, six days a week, and is built for the
first-timer path above. Retakers and calculation-weak readers should compress or extend
individual weeks per the guidance in "How to use this book."

| Week | Focus | Chapters | Goal |
|---|---|---|---|
| 1 | Part 1 — the exam, decoded | Ch 1 | Understand the exam's shape: closed-book vs. open-book, the effectivity-sheet system, eligibility, scoring, and the B31.3 exclusion list as a study-scope tool |
| 2 | Part 2 — closed-book core, first pass | Ch 2–3 | API 570 scope, definitions, and roles; API 574 piping-component inspection practice — injection points, deadlegs, CUI, soil-to-air, CML placement |
| 3 | Part 2 — data, damage mechanisms | Ch 4, Mixed Review 1, Ch 5 | Data evaluation and records; the full set of tested API 571 piping damage mechanisms cold |
| 4 | Part 2 — relief devices, welding, WPS/PQR | Ch 6–8, Mixed Review 2 | Pressure-relieving device inspection, welding rules for piping inspectors, and the Section IX WPS/PQR/WPQ review workshop |
| 5 | Part 2 — NDE, materials, repairs | Ch 9–11, Mixed Review 3 | NDE methods across the seven tested ASME V articles, material verification, and the repair/alteration/rerating authority chain |
| 6 | Part 3 — calculation bench | Ch 12, Ch 12b | Every tested calculation station — corrosion rate through flange rating — worked in both unit systems, until the formula → substitution → result path is automatic |
| 7 | Part 4 — open-book navigation | Ch 13 | Build the map of where every reference document in the ten-document stack keeps its answers, and drill the find-the-paragraph skill against the clock |
| 8 | Part 5 — full-speed rehearsal | Sim 1 (closed-book), Sim 2 (open-book), Rapid-fire | Run both timed simulated exams under real conditions at least once each, then close with the rapid-fire drill the night before your exam |

**Memory hook for the whole book:** *know where it lives, know how to calculate it, then
prove both against the clock.*

\newpage
