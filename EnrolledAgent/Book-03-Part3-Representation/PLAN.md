# PLAN — Enrolled Agent (EA) Exam Part 3 Study Guide: Representation, Practices and Procedures (EA3-2026, Book 3)

Scaffolded 2026-11-25. Pen name **Claire Ashby** (same as Part 1, EA1-2026, live 2026-11-18, and
Part 2, EA2-2026, submitted 2026-11-24; the shared pen name turns on the cross-book gates against
BOTH siblings in `qa/run_all.sh`). B&W interior, 8.5 x 11, US market, US spelling. Exam facts:
EXAM-FACTS.md (Gate 0 PASS with conditions; it is the authority). Pipeline cloned from
Book-02-Part2-Businesses (same item contract, QA gates, exam merge/sequence tools, build, TOC,
listing gate, edit_cover_wrap.py with the SHRINK / edge-pad / navy-feather fitting, and the latest
gate fixes: answer_check leading-digit numbers, source_overlap ignoring letter-free runs, the
707(c) "guaranteed payment" carve-out, the giveaway_check Key-Numbers heading). Tax-year 2026
procedure and penalty numbers: `tools/refcache/KEY-FACTS-2026-PROCEDURE.md`.

**User decisions (2026-11-25, same as Part 2):** Claire Ashby; 800 items = 500 chapter + 3 x 100
exams; paperback $39.99, Kindle $12.99; tax year 2026 law and procedure (same edition rule and
disclaimer as Parts 1-2); **no SME** (primary sources only: IRC, Circular 230 / 31 CFR Part 10,
Treasury regulations, the IRM, IRS publications, forms and instructions, Rev. Procs; every computed
answer script-checked); cover = the user generates the image from the brief in section 8, then
`edit_cover_wrap.py` fits it; **publish as soon as built**; a one-sentence series note (Parts 1 and
2 available); US spelling.

**Edition rule.** The book teaches **tax year 2026** law and procedure. Every dollar figure is the
2026 value from a FINAL source (indexed penalty amounts with the Rev. Proc.'s filing-year
condition); moving figures (interest rates, Collection Financial Standards, user fees) carry their
effective period; anything not final is a GAP and is never keyed.

## 1. Title, counts, format

| Field | Value |
|---|---|
| Title | Enrolled Agent (EA) Exam Part 3 Study Guide: Representation, Practices and Procedures |
| Subtitle | 800 Practice Questions, 3 Full-Length 100-Question Practice Exams and Tax Year 2026 Rules in Plain English |
| Title + subtitle | 85 + 106 = **191 characters** (KDP limit 200; asserted in `generate_book.py` and `qa/tests/test_exam_keys_after_exam.py`) |
| Subtitle note | The Part 2 pattern ("... and Plain-English Review of Tax Year 2026 <topic>") runs to 219-237 characters with this 85-character title, so the tail was shortened to "Tax Year 2026 Rules in Plain English", keeping the series' 800 / 3 Full-Length 100-Question / Tax Year 2026 elements. Alternative if the user prefers the Circular 230 keyword: "800 Practice Questions, 3 Full-Length Practice Exams and Circular 230 and Tax Year 2026 Rules in Plain English" (85 + 110 = 195; drops "100-Question") |
| Author | Claire Ashby (first name "Claire", last name "Ashby") |
| Slug | EA3-2026 |
| Items | **800** = 500 chapter items + 3 x 100-item practice exams |
| Exams | 3 x 100 items, the real exam's 85 scored weights (26/25/20/14) scaled to 100: **d1 31 / d2 29 / d3 24 / d4 16** (30.59 / 29.41 / 23.53 / 16.47, largest-remainder rounding: floors 30/29/23/16 = 98, the two largest remainders d1 .59 and d3 .53 take the last two), printed in domain order with "Section N" dividers (Q1-31, Q32-60, Q61-84, Q85-100). 3.5 hours each. Scores are practice estimates only, never converted to PSI's 200-800 scale |
| Interior | B&W, mirrored margins (Part 2 `kdp_style.css`, unchanged) |
| Page budget | ~340 pp; hard ceiling 450 (`generate_book.PAGE_COUNT_PLACEHOLDER` = 360 until the final build / `PAGE_CEILING`) |
| Price | **$39.99** paperback (print ≈ 1.00 + 0.017 x 360 = $7.12 → royalty ≈ $16.87 at the placeholder); Kindle **$12.99**, KDP Select |

Title rules (EXAM-FACTS section 10, 31 U.S.C. §333): the title leads with "Enrolled Agent (EA) Exam",
never "IRS"; "IRS" and "Special Enrollment Examination (SEE)" appear only descriptively; no seal,
eagle, Treasury-style emblem or IRS-blue roundel on the cover. Part 3 is about IRS procedure, so the
listing must also avoid "authorized" and "approved" (CONVENTIONS §6).

## 2. Item allocation

| Code | Domain (PSI p.17 wording) | Real exam (scored) | Exam items (each) | Chapter items |
|---|---|---|---|---|
| d1 | Practices and Procedures | 26 | 31 (Q1-31) | 153 (Ch2 36 + Ch3 38 + Ch4 36 + Ch5 43) |
| d2 | Representation before the IRS | 25 | 29 (Q32-60) | 147 (Ch6 50 + Ch7 50 + Ch8 47) |
| d3 | Specific Areas of Representation | 20 | 24 (Q61-84) | 118 (Ch9 46 + Ch10 36 + Ch11 36) |
| d4 | Filing Process | 14 | 16 (Q85-100) | 82 (Ch12 30 + Ch13 52) |
| | **Total** | **85** (+15 unscored) | **100** | **500** |

Chapter split = 500 x scored share with the same largest-remainder rounding (152.94 / 147.06 /
117.65 / 82.35 → floors 152/147/117/82 = 498; d1 .94 and d3 .65 round up → 153 / 147 / 118 / 82).
`qa/tests/test_domain_mix.py::test_exam_and_chapter_splits_are_largest_remainder_roundings_of_the_real_weights`
proves both splits. Book total 800 (`qa/domain_mix.py` BOOK_TOTAL; `strip_verify.py`
EXPECTED_TOTALS). Drafting lanes per exam = one per domain (`drafts/examN-d1.md` ... `-d4.md`),
each numbered in its final range (`domain_mix.SECTION_RANGE`). All three real item formats in every
chapter and every lane (ITEM-FORMAT §1a).

Keeping 12 teaching chapters (Ch2-Ch13) keeps the exam files at 14-/15-/16-, so every regex in the
cloned pipeline (TEACHING_CHAPTER_FILE, EXAM_KEYED_FILE, run_all globs) is unchanged.

## 3. Outline codes (book numbering of the PSI Part 3 content outline)

Source: `tools/refcache/psi_see_cib_12238.txt`, bulletin pp.38-42 (EXAM-FACTS section 6).
Codes are the book's grouping of PSI's lines; PSI's wording is never printed.
`qa/outline_coverage.py` OUTLINE_TOPICS is the authority (33 codes); every code maps to a cached
bulletin line in its own domain (`qa/tests/test_outline_coverage.py`).

| Code | Domain | Topic group (PSI lines it groups; bulletin page) |
|---|---|---|
| 1.1 | d1 | What practice before the IRS is; categories of practitioners and the extent of their practice rights (p.38) |
| 1.2 | d1 | Requirements for enrolled agents; continuing education; enrollment cycle and renewal; PTIN requirements (p.38) |
| 1.3 | d1 | Information to be furnished to the IRS; omission or error; due diligence; refund check negotiation; prompt disposition; returning client records (p.38) |
| 1.4 | d1 | Former IRS employees and disbarred or suspended persons; conflict of interest; supervisory responsibilities (p.38) |
| 1.5 | d1 | Advertising, solicitation and fee information; contingent and unconscionable fees (p.38) |
| 1.6 | d1 | Written advice, covered opinions (history), tax return positions, preparing returns (p.38) |
| 1.7 | d1 | Sanctionable acts; incompetence and disreputable conduct; OPR sanctions; frivolous submissions (p.38) |
| 1.8 | d1 | Fraudulent transactions (badges of fraud); taxpayer penalties: negligence, substantial understatement, overvaluation (p.39) |
| 1.9 | d1 | Preparer penalties and duties: assessment and appeal, copy to taxpayer, signing and identifying numbers, copies or lists of returns, section 6060 employee records, due diligence penalties (p.39) |
| 2.1 | d2 | Power of attorney: purpose, authority granted, signature authority (assessment extensions, closing agreements), limits on signing returns, durable and other alternate forms (p.39) |
| 2.2 | d2 | Form 2848 completion; Form 2848 vs Form 8821; changing, dropping or withdrawing representatives; the CAF number (p.39) |
| 2.3 | d2 | Client privacy and consent to disclose; conference and practice requirements (Publication 216) (p.39) |
| 2.4 | d2 | Building the case: issues, criminal exposure, competence and time, conflicts in representation, IRS transcripts and e-Services (p.39) |
| 2.5 | d2 | Taxpayer financial situation: ability to pay, financial health, third-party research, bankruptcy discharge, Collection Financial Standards (pp.39-40) |
| 2.6 | d2 | Supporting documentation; legal authority and its weight (Code, regulations, rulings, procedures, case law, PLRs, IRM, treaties, authoritative vs non-authoritative) (p.40) |
| 2.7 | d2 | Statute of limitations; post-filing correspondence (math error, underreporter); deadlines and timeliness (p.40) |
| 2.8 | d2 | Third-party correspondence; FOIA requests; tax avoidance vs evasion; return disclosure statements (p.40) |
| 2.9 | d2 | Taxpayer Advocate Service; identity theft; judicial levels beyond EA representation (p.40) |
| 3.1 | d3 | Extension of time to pay (Form 1127); installment agreements; offers in compromise; currently not collectible (pp.40-41) |
| 3.2 | d3 | Collection notices and the Notice of Federal Tax Lien; levy and seizure; collection summons; collection statute; passport revocation (p.41) |
| 3.3 | d3 | Collection Appeals Program; collection due process (lien, levy, Form 12153) (pp.40-41) |
| 3.4 | d3 | Trust fund recovery penalty (p.41) |
| 3.5 | d3 | Account adjustments (abatements, refund offsets); audit reconsideration; representing a decedent (p.41) |
| 3.6 | d3 | Amended returns and claims for refund (Form 1040-X, Form 843) and the statute of limitations (p.41) |
| 3.7 | d3 | Penalty and interest abatement: penalties subject to abatement, bases, interest recalculation, procedures (p.41) |
| 3.8 | d3 | Audits: IRS authority, section 7525, substantiation, time and place, steps, RAR and 30-day letter, CP2000 and correspondence audits, options, burden of proof (p.41) |
| 3.9 | d3 | Appeals: right to appeal, protests, the EA at the conference, settlement, the 90-day letter (p.41) |
| 4.1 | d4 | Accuracy: reliance on software, miscalculations and duplicate entries (p.42) |
| 4.2 | d4 | Record retention; data security (electronic, systems, paper) (p.42) |
| 4.3 | d4 | E-file provider application (e-Services, EFIN); e-file mandate and exceptions (Form 8948) (p.42) |
| 4.4 | d4 | ERO definition and responsibilities; advertising standards (p.42) |
| 4.5 | d4 | Levels of infractions; continuing in the program; EFIN revocation appeals (p.42) |
| 4.6 | d4 | E-file authorization (Forms 8879, 8453); rejected returns, client notice, IP PIN (p.42) |

**Overlap with Parts 1 and 2 by design:** penalties, refund claims, recordkeeping and preparer due
diligence also touch Parts 1 and 2. Part 3 teaches them from the representation side, with new
scenarios and wording; the cross-book gates (`run_all.sh`: cross_dupe --also and source_overlap
--ref against BOTH `../Book-01-Part1-Individuals/manuscript-publish` and
`../Book-02-Part2-Businesses/manuscript-publish`) must stay at 0.

Every teaching heading carries its code(s) and an anchor `{#chNN-name}`:
`## Completing Form 2848 (2.2) {#ch06-form-2848}`.

## 4. Chapter plan (12 teaching chapters + 3 exams + front/back matter)

| File | Ch | Title | Domain | Items | Outline codes (items per code, guide) | Figures |
|---|---|---|---|---|---|---|
| 00-front-matter.md | — | Title, copyright + disclaimer, series note, how to use, study plans, sources and method | — | 0 | — | — |
| 01-exam-decoded.md | 1 | The EA Exam Part 3 Decoded (EXAM-FACTS only) | — | 0 | — | — |
| 02-practice-before-the-irs.md | 2 | Practice Before the IRS: Who May Practice, Enrollment, Renewal and PTINs | d1 | 36 | 1.1 16, 1.2 20 | F1 |
| 03-practitioner-duties.md | 3 | Practitioner Duties under Circular 230 | d1 | 38 | 1.3 22, 1.4 16 | — |
| 04-advertising-fees-standards.md | 4 | Advertising, Fees and Standards for Advice and Return Positions | d1 | 36 | 1.5 16, 1.6 20 | — |
| 05-sanctions-preparer-penalties.md | 5 | Sanctions, Fraud, Accuracy Penalties and Return Preparer Penalties | d1 | 43 | 1.7 16, 1.8 11, 1.9 16 | — |
| 06-powers-of-attorney-disclosure.md | 6 | Powers of Attorney, Tax Information Authorizations and Disclosure | d2 | 50 | 2.1 18, 2.2 18, 2.3 14 | F2 |
| 07-building-the-case.md | 7 | Building the Case: Issues, Finances, Documentation and Legal Authority | d2 | 50 | 2.4 14, 2.5 18, 2.6 18 | — |
| 08-statutes-deadlines-taxpayer-rights.md | 8 | Statutes of Limitations, Deadlines, Notices and Taxpayer Rights | d2 | 47 | 2.7 20, 2.8 13, 2.9 14 | F3 |
| 09-collection.md | 9 | Collection: Payment Options, Liens, Levies and Collection Appeals | d3 | 46 | 3.1 18, 3.2 16, 3.3 12 | F4 |
| 10-tfrp-refunds-abatement.md | 10 | Trust Fund Recovery Penalty, Account Adjustments, Refund Claims and Abatement | d3 | 36 | 3.4 8, 3.5 8, 3.6 10, 3.7 10 | — |
| 11-audits-appeals.md | 11 | Audits and Appeals | d3 | 36 | 3.8 22, 3.9 14 | F5 |
| 12-accuracy-records-security.md | 12 | Return Accuracy, Recordkeeping and Data Security | d4 | 30 | 4.1 12, 4.2 18 | — |
| 13-irs-e-file.md | 13 | IRS e-File: Providers, EROs, Compliance and Signatures | d4 | 52 | 4.3 14, 4.4 14, 4.5 12, 4.6 12 | F6 |
| 14-practice-exam-1.md | — | Practice Exam 1 (100 Q: 31/29/24/16) | all | 100 | — | — |
| 15-practice-exam-2.md | — | Practice Exam 2 | all | 100 | — | — |
| 16-practice-exam-3.md | — | Practice Exam 3 | all | 100 | — | — |
| 99-back-matter.md | — | Scoring worksheets, Key 2026 Procedure Numbers, abbreviations, glossary, sources, figure credits | — | 0 | — | — |

Totals: d1 153, d2 147, d3 118, d4 82 = 500 chapter; 800 overall. The per-code split is a writer
guide (domain_mix gates only the per-file domain count); no code may be left with zero items.
Innocent spouse relief (Pub 971, section 6015) has no outline line of its own: it is taught where
the outline touches it (conflicts of interest in joint-filer representation, 2.4; account
adjustments, 3.5) and never gets more than a handful of items. The 18 manuscript files exist as
stubs (heading + drafting-notes comment naming domain, count, codes and main cached sources).

## 5. Figures (original SVG, code-drawn; planned, not drawn)

Numbered by first reference (`qa/fig_order_check.py`). Design width 6.5 in. No form or notice
facsimiles; dates and amounts only from FINAL KEY-FACTS-2026-PROCEDURE rows; nothing reused from a
Part 1 or Part 2 figure. `figures/` holds empty `design-widths.json` and `SOURCES.md` registries;
the figure step re-creates `build_svgs.py` from the Part 2 tooling.

| Print | File | Ch | Shows |
|---|---|---|---|
| F1 | f01-practice-rights.svg | 2 | Who may practice and how far: attorneys, CPAs, EAs (unlimited); enrolled actuaries and retirement plan agents (limited); AFSP record holders and other preparers (limited to returns they prepared, as the cached Rev. Proc. and Circular 230 state) |
| F2 | f02-2848-vs-8821.svg | 6 | Form 2848 vs Form 8821: who can be named, what each lets the designee do (receive information, represent, sign agreements), CAF recording |
| F3 | f03-three-statutes.svg | 8 | The assessment, refund and collection statutes on one timeline (filing → assessment window; refund lookback; collection window from assessment) |
| F4 | f04-collection-appeals.svg | 9 | Notice of lien / intent to levy → CDP request window → Appeals hearing → Tax Court; CAP as the faster alternative with no court review |
| F5 | f05-exam-to-tax-court.svg | 11 | Examination → revenue agent report and 30-day letter → protest and Appeals → 90-day letter → Tax Court petition |
| F6 | f06-efile-signature-flow.svg | 13 | Form 8879 signature → ERO transmits → acknowledgment → reject resolution (client notice, correction, IP PIN) |

## 6. Build sequence (tasks)

1. **Scaffold** (done 2026-11-25): Part 2 tooling cloned and re-keyed to 4 domains / 33 codes;
   cross-book gates against BOTH siblings; pytest + run_all on the stub manuscript (PROGRESS.md).
2. **Sources** (done 2026-11-25): `tools/refcache/` Part 3 corpus (`tools/fetch_refcache.py`;
   `index.json`: IRC procedure sections, 31 CFR Part 10 every section + Pub 230, Treasury regs incl.
   601.501-509, FTC Safeguards Rule, Rev. Procs 2025-32 / 2014-42 / 2012-18, 19 publications, 34 forms
   and instructions, 32 IRM sections, 20 irs.gov pages); `KEY-FACTS-2026-PROCEDURE.md` with GAPs.
3. **Seed `sme/00-high-risk.md`** from KEY-FACTS-2026-PROCEDURE (every 2026 penalty amount with its
   filing-year condition, statutory amounts and time limits, fees, CE and enrollment facts, exam facts).
4. **Ch2-Ch13 in parallel** (one writer per file, WRITER-BRIEF.md) with `sme/NN-file.md` ledgers
   cleared from cached primary sources (no SME); controller re-computes every date row; blind solve
   per chapter; cross-book gates against Parts 1 AND 2 at 0. Suggested lanes: A = Ch2-5 (d1),
   B = Ch6-8 (d2), C = Ch9-11 (d3), D = Ch12-13 (d4).
5. **Figures F1-F6**, then placement.
6. **Ch1 + front + back matter** (series note: one sentence, Parts 1 and 2 available; Key 2026
   Procedure Numbers from FINAL rows only; the CONVENTIONS §6 disclaimer verbatim).
7. **Exams:** `exam-briefs/lanes.md` anchor split once chapters are approved, 12 parallel lanes
   (3 exams x 4 domains), `tools/merge_exam.py`, `tools/fix_exam_sequence.py` (d1 Q1-31 fixed),
   cross-exam overlap scan, blind solves.
8. **Refresh before upload:** re-fetch the moving sources (quarterly interest page, Collection
   Financial Standards, IA/OIC pages, IRM sections, Pubs 1345/3112) and run the Circular 230 /
   procedure legislation sweep (EXAM-FACTS section 12); close or hedge any changed row.
9. **Final QA + build:** `run_all.sh`, pytest, `domain_mix --strict`, `exam_sections --strict`,
   `strip_verify.py --build`, TOC, DOCX TOC fix, US-spelling grep of the PDF, claim-form grep
   (`IRS-approved|authorized by the IRS`); set PAGE_COUNT in generate_book.py and edit_cover_wrap.py.
10. **Cover** (section 8): brief → user generates the image → `edit_cover_wrap.py` (re-measure
    panels, OCR-check back + spine, replace every TODO-COVER constant) → show the finished wrap at
    full size and 150 px → explicit OK.
11. **Listing** (`KDP-LISTING.md`, `qa/listing_consistency.py --final`; description avoids
    "authorized"/"approved") → KDP upload with the user's OK at each step (user decision: publish
    as soon as built).

## 7. Open decisions (user)

1. **Subtitle:** the shortened tail "Tax Year 2026 Rules in Plain English" (191 chars) or the
   Circular 230 variant (195 chars, drops "100-Question")? Section 1.
2. **Exam split:** 31/29/24/16 (largest remainder) is proposed; confirm.
3. **Chapter map:** 12 chapters as in section 4 (keeps exam files 14-16); confirm or adjust.
4. **Series note wording:** one sentence naming Parts 1 and 2 as available (no Part 3 self-mention
   needed); confirm the exact sentence at step 6.
5. **"EA Complete" later:** Parts 1-3 combined (the CWI Complete pattern). Out of scope; roadmap.

## 8. Cover brief (for the user's image tool; same template as Parts 1 and 2)

Ask the user to generate it with the Part 1 and Part 2 covers attached as the style reference, so
the series matches. Required wording (all of it is also in `edit_cover_wrap.py` as TODO-COVER
constants; update those to match what the image actually prints):

- **Front:** UPDATED FOR TAX YEAR 2026 · ENROLLED AGENT (EA) · EXAM PART 3 · STUDY GUIDE ·
  REPRESENTATION, PRACTICES AND PROCEDURES · 3 Full-Length Practice Exams / All 4 Content Areas /
  Tax Year 2026 Rules in Plain English · circle badge "800 PRACTICE QUESTIONS" · CLAIRE ASHBY
- **Spine:** ENROLLED AGENT EXAM PART 3 · REPRESENTATION — CLAIRE ASHBY
- **Back:** SPECIAL ENROLLMENT EXAMINATION · PART 3 / LEARN THE RULES. THEN TEST YOURSELF. /
  body: "Part 3 of the Special Enrollment Examination covers representation, practices and
  procedures: 100 multiple-choice questions in 3.5 hours, delivered by PSI and scored on a scale of
  200 to 800. This guide teaches Circular 230, powers of attorney, collection, examinations and
  appeals, penalties and e-file under tax year 2026 rules in plain English, then puts every rule to
  work in original practice questions." / "INSIDE THIS BOOK" checklist: 800 practice questions,
  each with an explanation of every answer choice · 500 chapter questions across 12 plain-English
  review chapters · 3 full-length 100-question practice exams · Scoring worksheets that break down
  each exam by content area · All 4 content areas of the Part 3 outline in the PSI bulletin · Tax
  year 2026 rules, penalty amounts and procedures / audience line: "For first-time and returning
  candidates preparing for Part 3, and for tax preparers building toward the enrolled agent
  credential." / the CONVENTIONS §6 disclaimer verbatim, small print at the foot.
- **Rules:** a different accent color or photo from Parts 1 and 2 is fine (suggestion: a
  professional across a desk from a client reviewing papers, or a close-up of a pen over a signed
  document; no government buildings, flags, the Capitol or anything that reads as an IRS office),
  but the same layout; no IRS seal, eagle or emblem; nothing in the bottom-right 2.0 x 1.2 in of the
  back (KDP barcode); keep text well inside the edges (Part 2's image needed SHRINK 0.88 because its
  text ran close to the edges). The image is fitted by code, so the user's tool may export any
  size; the larger the better.
- The spine width depends on the final page count; `edit_cover_wrap.py` crops the spine to it, so
  the image's spine text must sit centered with room on both sides. Save the image as
  `cover/Enrolled Agent Exam Part 3 Study Guide.png`.
