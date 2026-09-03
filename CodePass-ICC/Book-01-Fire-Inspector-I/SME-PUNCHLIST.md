# SME-PUNCHLIST.md — Exam-Fact Verification Punchlist

This is a **documented-verification punchlist**, not a finished fact sheet. Every row below must be confirmed against the actual current ICC Exam 66 program (exam.iccsafe.org / iccsafe.org candidate handbook) and, where applicable, `EXAM66-BOK-2024.txt`, before this book is published. The book itself asserts exam-configuration facts (format, timing, editions, eligibility, references) as documented at drafting time — it never asserts a passing score, and every fact below is tagged `[VERIFY]` inline in the manuscript pending this clearance pass.

Total rows: 35

## Task 21 correction pass — 2026-08-27

**17 of 35 rows now cleared (was 3). 18 remain `N`.**

Cleared this pass against ICC's official Exam 66 content outline and ICC's certification exam
catalog (verified 2026-08-27 by the task coordinator):

- **Exam shape:** 60 multiple-choice questions, 2-hour limit, open book — rows 4, 5, 6, 33.
- **Outline structure:** 28 named sub-topics; per-domain published weights of 18% / 47% / 17% / 17%,
  which sum to **99%**, a rounding artifact in ICC's own outline and not an error this book should
  "correct" — rows 17, 18, 19.
- **Permitted references:** 2024 IFC + 2024 IBC + IFSTA *Fire Inspection and Code Enforcement*,
  **9th edition** — the same three-document set as Exam 67, confirmed for both the 2021 and the 2024
  code-year configurations. Rows 2, 14 and 21 are upgraded from IFSTA-edition-only to full clearance;
  row 15 (the 2021-vs-2024 comparison sentence, corrected on 2026-08-25) is cleared with them.
- **Exam edition:** a 2024-code-year Exam 66 record exists in ICC's catalog — rows 1, 13.
- **Passing score:** ICC publishes none in citable form, so the book's refusal to state one is
  correct — rows 3, 12, 34.
- **Row 28** (the IFC's dedicated fire apparatus access chapter) cleared against the live
  2024 IFC Ch. 5 section map read on codes.iccsafe.org.

**Deliberately left `N`:** every IFSTA content claim (rows 23, 26 — the 9th edition itself has still
never been consulted, only its title and edition confirmed); scheduling, PRONTO/Pearson VUE, exam
access window, minimum age, and code-cycle claims (rows 7-11, 16, 20, 31, 32, 35); and the
chapter-content claims in rows 24, 25, 27, 29, 30. **Row 27 is a known problem, not just an
unverified one:** it says the IFC's fire-protection-systems chapter carries a referenced ITM standard
for each of several system types *including emergency/standby power*. Table 901.6.1 of the 2024 IFC
lists no such entry — emergency and standby power ITM lives in IFC Ch. 12, Sec. 1203. The sentence
is defensible only via Sec. 913.5.2, which references NFPA 110 for fire-pump generator sets alone.
Flag for SME rewording.


## Task 18 correction pass — 2026-08-25

**3 of 35 rows cleared (rows 2, 14, 21 — IFSTA edition only). 32 remain `N`.** This punchlist covers Exam 66 *program* facts (format, timing,
eligibility, permitted references, published weights). The 2026-08-25 pass verified two things that touch this list:

1. **IFSTA edition corrected 8th → 9th.** ICC's exam catalog names *Fire Inspection and Code
   Enforcement*, **9th edition** for Exam 66 (both the 2021 and 2024 code-year records); the
   string "8th edition" appears nowhere in the catalog payload. Book 1 had shipped telling
   candidates to carry the 8th into an open-book exam. Rows 2, 14 and 21 are cleared **for the
   IFSTA edition only** — their remaining assertions are untouched.
2. 2024 IFC / 2024 IBC Chapter 1 section numbering (see `SME-PUNCHLIST-LOCATIONS.md`).

**RESOLVED in fix round 1:** `01-exam-decoded.md`, `00-front-matter.md` and `99-back-matter.md` all
claimed the 2021-edition exam "does not include IFSTA at all". ICC's catalog shows IFSTA listed
against the 2021 **and** 2024 code-year records for both Exam 66 and Exam 67 — the two configurations
differ by code edition only. All three sentences were corrected on 2026-08-25. See
`.superpowers/sdd/BOOK1-CORRECTIONS.md` Defect 3.


| # | Claim | Where it appears (file) | Source to check | Cleared (Y/N) |
|---|-------|--------------------------|------------------|---------------|
| 1 | This guide targets the **2024 edition** of Exam 66 [VERIFY], meaning the exam configuration that permits candidates to | 00-front-matter.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: ICC's exam catalog carries a 2024-code-year Exam 66 record (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). |
| 2 | , meaning the exam configuration that permits candidates to bring the **2024 International Fire Code**, the **2024 International Building Code**, and IFSTA's *Fire Inspection and Code Enforcement*, 9th edition, into the exam room [VERIFY]. | 00-front-matter.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: permitted references for the 2024-code-year Exam 66 = 2024 IFC + 2024 IBC + IFSTA Fire Inspection and Code Enforcement 9th ed. (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). Supersedes the earlier IFSTA-edition-only clearance. |
| 3 | 6, confirm directly at iccsafe.org**: the current exam edition, the current list of permitted references, and the current passing score — this book intentionally does not state a passing score, because ICC does not publish one in a form ... | 00-front-matter.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: ICC publishes no passing score for Exam 66 in any citable form (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27); the book's refusal to state one is correct. |
| 4 | This guide is built around the real shape of Exam 66: sixty multiple-choice questions, two hours, fully open book [VERIFY]. | 00-front-matter.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: 60 multiple-choice questions, 2-hour limit, open book (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). |
| 5 | - **60 multiple-choice questions, answered inside a 2-hour time limit** [VERIFY]. - **Fully open book** [VERIFY] — you are expected to have | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: 60 multiple-choice questions inside a 2-hour limit (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). |
| 6 | . - **Fully open book** [VERIFY] — you are expected to have your permitted references availa | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: open book confirmed (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). |
| 7 | — you are expected to have your permitted references available and to use them. - **On-demand scheduling, year-round, with no fixed testing windows** [VERIFY]. | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 8 | You can sit Exam 66 through PRONTO remote proctoring, available 24/7 and schedulable as little as roughly 90 minutes ahead [VERIFY], or through Pearson VUE by appointment at a physical test c | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 9 | , or through Pearson VUE by appointment at a physical test center [VERIFY]. | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 10 | Whichever path you choose, once you purchase the exam your access is valid for one year [VERIFY] — confirm the exact reference-delivery format (physical boo | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 11 | xact reference-delivery format (physical books versus an on-screen copy) for your chosen testing method directly with ICC before exam day, since this book's source material does not pin that detail down. - **Minimum age 18, no prior work... | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 12 | This is an entry-level credential; nothing about eligibility gatekeeps candidates by years on the job. - **Passing score:** ICC does not publish a passing score for this exam in a form this book can safely repeat as fact [VERIFY]. | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: ICC publishes no passing score for Exam 66 (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). |
| 13 | This book is built for the **2024 edition** of Exam 66 [VERIFY]. | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: a 2024-code-year Exam 66 configuration exists in ICC's catalog (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). |
| 14 | The permitted references for that edition are the **2024 International Fire Code (IFC)**, the **2024 International Building Code (IBC)**, and **IFSTA's *Fire Inspection and Code Enforcement*, 9th edition** [VERIFY] — three documents, thr... | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: 2024 IFC + 2024 IBC + IFSTA 9th ed. confirmed as the permitted reference set (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). Supersedes the earlier IFSTA-edition-only clearance. |
| 15 | Don't confuse this configuration with the 2021-edition exam, which draws only on the 2021 IFC and 2021 IBC and does not include IFSTA in its reference list at all [VERIFY]. | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: the sentence was corrected on 2026-08-25 and the corrected claim is confirmed — all four catalog records (Exam 66 and 67 x 2021 and 2024 code years) list IFSTA 9th ed.; the two configurations differ by code edition only (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). The claim text in this row is the pre-correction wording. |
| 16 | ICC's code publication cycle runs 2021, then 2024, then 2027, with no 2026 edition in between [VERIFY], which gives the 2024 target roughly two to three years of | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 17 | Exam 66's content outline groups every tested question into one of four domains, broken further into 28 named sub-topics [VERIFY], with a published weight showing roughly how much of the ex | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: 28 named sub-topics counted from ICC's Exam 66 content outline (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). |
| 18 | , with a published weight showing roughly how much of the exam each domain occupies [VERIFY]: | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: ICC's Exam 66 outline publishes a percentage weight per domain (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). |
| 19 | These four weights add up to 99%, not 100% — that is ICC's own published outline, produced by rounding each of the 28 sub-topics individually, and it is not an error this book "corrects" [VERIFY]. | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: the four Exam 66 domain weights are 18/47/17/17 = 99%, a rounding artifact in ICC's own outline, not a book error (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). |
| 20 | - Confirm your test format — PRONTO remote proctoring or a Pearson VUE test center — and review the current check-in requirements for that format at iccsafe.org before appointment day [VERIFY]. - Confirm your three references are still t... | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 21 | . - Confirm your three references are still the current permitted set for your scheduled exam edition: 2024 IFC, 2024 IBC, IFSTA 9th ed. [VERIFY] — and confirm the exact reference-delivery format (your own | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: 2024 IFC, 2024 IBC, IFSTA 9th ed. confirmed as the current permitted set for the 2024-code-year exam (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). Supersedes the earlier IFSTA-edition-only clearance. |
| 22 | not a head full of last-minute new material. - Walk in already knowing your pacing checkpoints from Section 1.4 — decide your Pass 1 / Pass 2 split before the clock starts, not while it's running. - Remember there is no published passing... | 01-exam-decoded.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 23 | pection and Code Enforcement*, 9th ed., devotes coverage to inspector communication practice — how to conduct a closing conference, how to phrase a finding so a non-code-fluent listener understands it, and how to communicate with multipl... | 02-domain01-admin.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 24 | , and several technical chapters separately call out specific hazardous operations or system installations as permit-required activities in their own right [VERIFY]. | 02-domain01-admin.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 25 | , and specific technical chapters — for example, those governing fire protection systems — separately require construction documents to be submitted for the systems they cover [VERIFY]. | 02-domain01-admin.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 26 | of complaint intake and investigation practice supplies the procedural detail: verifying before acting, documenting an unfounded complaint just as carefully as a confirmed one, and applying the same standard regardless of the complainant... | 02-domain01-admin.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 27 | and incorporates nationally recognized testing standards by reference for each system type — water-based systems, fire alarm, portable extinguishers, fire pumps, emergency/standby power, and clean-agent suppression each have their own re... | 03-domain02-fire-safety-a.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 28 | a dedicated fire apparatus access chapter to road width, turning radius, vertical clearance, marking, obstruction, and dead-end/turnaround requirements, along with premises identification (address numbering) and locked-gate/key-box provi... | 04-domain02-fire-safety-b.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: 2024 IFC Ch. 5 (Fire Service Features) read live on codes.iccsafe.org — Sec. 503 fire apparatus access roads (503.2.1 dimensions, 503.2.4 turning radius, 503.2.5 dead ends, 503.2.7 grade, 503.3 marking, 503.4 obstruction, 503.5/503.6 gates), Sec. 505 premises identification, Sec. 506 key boxes. |
| 29 | ency-plan applicability to specific occupancy groups and hazard conditions (high-rise height thresholds, certain assembly/educational/institutional uses, high-hazard operations) addressed across several occupancy-specific chapters rather... | 04-domain02-fire-safety-b.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 30 | ; high-piled combustible storage has its own dedicated chapter covering pile arrangement, aisle access, and commodity classification [VERIFY]. | 06-domain04-regulated-materials.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 31 | - **Registration and eligibility confirmed.** Exam 66 has a minimum age of 18 and no work-experience requirement, and your exam access runs for a set window from the date of purchase — confirm your own window is still active [VERIFY]. - ... | 99-back-matter.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 32 | . - **Scheduling method confirmed.** Exam 66 is on-demand and year-round, available either through PRONTO remote proctoring or by appointment at a Pearson VUE test center — confirm which method you booked and what it requires of you on t... | 99-back-matter.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
| 33 | This is an open-book exam; a reference you can't navigate quickly is nearly as costly as one you left at home [VERIFY]. - **Passing score confirmed at the source.** This book int | 99-back-matter.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: open book confirmed (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). |
| 34 | . - **Passing score confirmed at the source.** This book intentionally never states a passing score, because ICC does not publish one in a form safe to repeat as fact — confirm the current passing score directly at iccsafe.org before exa... | 99-back-matter.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | Y — 2026-08-27: ICC publishes no passing score for Exam 66 (ICC official Exam 66 content outline + ICC certification exam catalog, verified 2026-08-27). |
| 35 | . - **ID and logistics confirmed.** Confirm the identification and any other requirements your scheduling confirmation specifies, along with your reporting time and location, directly through your scheduling method [VERIFY]. | 99-back-matter.md | EXAM66-BOK-2024.txt + iccsafe.org candidate handbook (current Exam 66 configuration) | N |
