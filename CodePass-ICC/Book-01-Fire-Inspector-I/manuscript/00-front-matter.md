<!-- drafting-notes
Front matter for CodePass Book 1 (ICC Fire Inspector I Exam Prep, Exam 66, 2024 edition —
FIRST book in the series). Replaces the Task 1 scaffold stub. Carries three disclaimers:
(1) ICC non-affiliation with a nominative-fair-use trademark statement covering "ICC,"
"International Fire Code," "IFC," "International Building Code," and "IBC"; (2) an IFSTA
non-affiliation statement covering "IFSTA" and "Fire Inspection and Code Enforcement";
(3) an explicit no-reproduced-text statement plus a confirm-current-edition/references/
passing-score-on-iccsafe.org notice. Pen name "Marcus Vance" per CONVENTIONS.md. Title/
series line match the book's identity in CONVENTIONS.md; generate_book.py's TITLE/SUBTITLE
constants were corrected at Task 14 (they previously read a placeholder "2026-2027" string
left over from the toolchain clone at Task 1) and now match this page's title/series line.

[VERIFY] items on this page (target edition, permitted-reference list, passing-score
non-disclosure) map to real facts in EXAM66-BOK-2024.txt Section 1-2. They will be
itemized into SME-PUNCHLIST.md at the book's final QA task per CONVENTIONS.md's
SME-PUNCHLIST workflow section; that file does not exist yet at this drafting stage. The
5-part structure overview and "how to use this book" beats describe this book's own
architecture (CONVENTIONS.md's book-architecture section), not a real-world exam fact, and
carry no [VERIFY] of their own. No practice items appear in this file (front matter is
outside the 745-item budget). Comment stripped at build.
-->

# ICC Fire Inspector I Exam Prep — 2024 Edition

**Exam 66 Certification Prep — Code Navigation, Practice Questions & 2 Simulated Exams**

**CodePass Series · Book 1**

Marcus Vance

\newpage

### Copyright

Copyright © 2026 Marcus Vance. All rights reserved.

No part of this book may be reproduced, distributed, or transmitted in any form or by any means, including photocopying, recording, or other electronic or mechanical methods, without the prior written permission of the publisher, except for brief quotations embodied in critical reviews and certain other noncommercial uses permitted by copyright law.

This publication is an independent study aid. It is not affiliated with, endorsed by, or sponsored by the International Code Council (ICC), the International Fire Service Training Association (IFSTA), or any of their affiliated organizations or committees.

\newpage

### Trademark, non-affiliation, and no-reproduced-text notice

**ICC.** This book is an independent study aid and is **not affiliated with, endorsed by, or sponsored by the International Code Council (ICC)**. "ICC," "International Fire Code," "IFC," "International Building Code," and "IBC" are trademarks or registered trademarks of the International Code Council. They are used in this book solely to **identify** the certification exam and the code publications this guide teaches candidates to navigate, under nominative fair use — such use implies no affiliation, sponsorship, or endorsement by ICC.

**IFSTA.** This book is likewise **not affiliated with, endorsed by, or sponsored by the International Fire Service Training Association (IFSTA)**. "IFSTA" and "Fire Inspection and Code Enforcement" are trademarks of IFSTA and are used here only to identify a reference publication this guide teaches candidates to navigate.

**No reproduced code text.** This book reproduces **no text, table, or figure** from the 2024 International Fire Code, the 2024 International Building Code, or IFSTA's *Fire Inspection and Code Enforcement*, 9th edition — not a sentence, not a close paraphrase, not a table row. Every reference to a real chapter, section, or provision in this book cites only its **location** and **topic**, explained in the author's own original words. Where a numeric example is useful — an occupant-load figure, a fire-flow duration, an egress width — this book invents a value for teaching purposes on its own practice scenarios; it never states an invented number as if it were a real published code value. For the actual text of any code or reference named in this book, obtain the current official publication directly from ICC or IFSTA.

All other trademarks appearing in this book are the property of their respective owners.

\newpage

### Important notice — please read before you study

This guide targets the **2024 edition** of Exam 66 [VERIFY], meaning the exam configuration that permits candidates to bring the **2024 International Fire Code**, the **2024 International Building Code**, and IFSTA's *Fire Inspection and Code Enforcement*, 9th edition, into the exam room [VERIFY]. ICC also tests Exam 66 against a 2021-edition reference set, which pairs that same IFSTA manual with the 2021 IFC and 2021 IBC instead — if your exam confirmation names a different edition than 2024, the code editions, and possibly the content emphasis, will differ from what this book teaches.

ICC controls the exam's structure, content outline, scheduling, permitted references, and passing score, and any of these can change without notice. **Before you schedule Exam 66, confirm directly at iccsafe.org**: the current exam edition, the current list of permitted references, and the current passing score — this book intentionally does not state a passing score, because ICC does not publish one in a form safe to repeat as fact [VERIFY].

This book is a **training supplement**, not a substitute for the official 2024 IFC, the official 2024 IBC, IFSTA's *Fire Inspection and Code Enforcement*, or direct guidance from ICC. It will not register you for the exam, confirm your eligibility, or replace field experience. Use it to build the code-navigation speed and applied judgment the exam rewards — then verify every scope, eligibility, and scheduling question directly with ICC.

Nothing in this book is legal advice, a fire-code interpretation, or a substitute for your jurisdiction's adopted code edition, your department's procedures, or a qualified fire official. The author and publisher accept no liability for how this material is used in the field.

\newpage

### How to use this book

This guide is built around the real shape of Exam 66: sixty multiple-choice questions, two hours, fully open book [VERIFY]. That means the skill this book trains above all others is not memorization — it is **fast, accurate navigation** of the 2024 IFC, the 2024 IBC, and the IFSTA manual under real time pressure. Chapter 1 maps that skill in full before you open a single reference document.

The book runs in five parts:

1. **Part 1 — The Exam Decoded.** What Exam 66 actually tests, the four scored domains and their weights, and this book's core open-book strategy: tabbing and indexing your three references, pacing sixty questions across two hours, and knowing when to look something up versus answer from memory.
2. **Part 2 — Core Knowledge by Code Location.** The four domains taught in plain, original language, each concept pointed to the chapter or section where it actually lives in the 2024 IFC, 2024 IBC, or IFSTA manual.
3. **Part 3 — Code Navigation Maps.** Timed find-the-section drills across all three references — the flagship skill this exam actually tests, and the part of this book no amount of general fire-code knowledge can substitute for.
4. **Part 4 — Practice Questions by Domain.** Hundreds of original multiple-choice questions woven through Part 2's chapters and gathered into mixed reviews, every answer key showing the lookup path rather than reprinted code text.
5. **Part 5 — Two Simulated Exams and Rapid-Fire Flashcards.** Two full, timed, open-book sixty-question simulated exams built to the same domain weighting as the real thing, plus a rapid-fire flashcard set for fast section-location recall in your last few days of study.

Every teaching section in Part 2 uses the same four beats, so you always know what kind of information you are reading:

- **what it is** — the concept in plain words.
- **where it lives** — which of the three references covers it, and roughly where.
- **on the test** — how the topic tends to show up in an Exam 66 question.
- **memory hook** — a short line to lock the concept in under time pressure.

Read Chapter 1 first regardless of your background — it is short, and the pacing math and tabbing system it teaches apply to every chapter that follows. After that, candidates with strong fire-code experience can move straight into Part 3's navigation drills for a speed check; candidates newer to the codes should work Part 2 in order first, so the navigation drills land on concepts already familiar.

\newpage
