# SIE Book 1 — build progress (tracked; replaces the lost .superpowers ledger)

## 2026-10-22
- User: "finish that and publish" → upload AS SOON AS READY (Dec 7 hold reversed).
- Ledger dir `.superpowers/sdd/2026-10-13-sie-book1/` was lost in a restore; CONVENTIONS.md
  rebuilt as a real tracked file; WRITER-BRIEF.md written for parallel drafting.
- Baseline: Ch2–5 = 136 items, all per-file and whole-book gates PASS (exam stub expected FAIL).
- Dispatched (background, one writer per file); resume an interrupted one with SendMessage:
  | file | agent id |
  |---|---|
  | 06-debt-1 | abf200ddc9c721d93 |
  | 07-municipal | a1a605afb743b83c9 |
  | 08-options | a983d40b9946fbbd8 |
  | 09-packaged-products | a5b4ac1ffc2e14163 |
  | 10-other-products | a83ffa41fcaaeb709 |
  | 11-investment-risks | a5077ec37d7f166fa |
  | 12-trading-settlement | ad9d3ad01cc529184 |
  | 13-accounts | a5b37c23f8a29c71c |
  | 14-aml-records-privacy | a6d9a691950da04c9 |
  | 15-communications-best-interest | a1729371095d722d6 |
  | 16-prohibited-activities | a559668c419e4b22b |
  | 17-registration-conduct | ac35452d3608b5713 |
  | figures F9/F10 | a7d9add17e1c3cf7c |
- Source verifiers (sme ledgers + print fixes), same day:
  | file | agent id |
  |---|---|
  | 00+01 | abb386ff1254ce4b3 |
  | 02 | a8d1a1b41d39df933 |
  | 03 | a146e5e42a0c7fea3 |
  | 04 | a2ba2479df0f3ec8e |
  | 05 | ae72cae8d6aeea68a |
- New refcache rows land in `tools/refcache/_pending/*.json`; controller merges into index.json.

- Figures: F9/F10 already existed in build_svgs.py; F10 gained the Rule 4530(d) quarterly
  bar (sme/figures.md row 38). All 10 SVGs build, ≥7 pt, XML-valid; F10 PNG checked by eye — clean.

- Ch5 verified: 83 rows (78 Y, 3 CHANGED, 1 FIXED-CITE, 1 HEDGED), 0 open; gates pass.
  Publish-PDF grep needed for the HEDGED limited-liability sentence (l.23).
- Ch4 verified: 63 rows (59 Y, 2 FIXED-CITE, 2 CHANGED), 0 open; gates pass.
  Extra "; " inside some chapter "Why not" clauses (Q1,3,4,21-24) — harmless in chapters
  (fix_exam_sequence only runs on exams); left as is.
- Ch2 verified: 129 rows (123 Y, 5 CHANGED, 1 FETCHED-Y), 0 open; high-risk rows 13 (SIPC) and
  27 (accredited investor) = Y. One factually wrong distractor clause fixed (l.455). NASAA
  self-description weakly sourced (nasaa.org 403) → re-try fetch pre-upload.
- Ch3 verified: 92 rows (76 Y, 7 FIXED-CITE, 6 CHANGED, 2 FETCHED-Y, 2 HEDGED) 0 open; Rule 144
  high-risk rows 24-26 cleared. Controller cut the "OTC uses only 1%" sentence (l.550; current
  144(e)(1)(ii) counts quotation-system volume) → row 80 CHANGED. msrb_glossary_2013 index row
  is in _pending/07-municipal.json — must be merged.
- Ch0/1 verified: 44 rows 0 open. NEW FACT (controller-confirmed in cached SIE page + FAQ):
  shorter retake waits (15/60 days) start **January 19, 2027** (Reg Notice 26-18). Ch1 callout
  and EXAM-FACTS §5 updated (accepted). Title page has no ® (matches KDP title) — keep.
- high-risk row 18 (stray cell) fixed; merge_sme.py runs: 505 rows, 0 open; high-risk 12/37 cleared.
- Ch13 writer told: PDT/$25k replaced by intraday margin (eff. Jun 4, 2026; phase-in to Oct 20, 2027) — teach dated, no item keys on it.
- Ch15 DRAFTED: 24 items, all gates pass, 94 sme rows 0 open, new refcache finra_rule_3230.
  Keyed-longest 0% (book-level check later). Blind solve helper: scratchpad/blind.py.
- Ch7 DRAFTED: 30 items, all gates pass, 93 sme rows 0 open; MSRB glossary (2013, educational) used for definitions only. Queued for blind solve.
- Ch11 DRAFTED: 25 items, gates pass, 84 sme rows 0 open (1 HEDGED ADR/FX). Keyed-longest 4.3% — with Ch15 at 0%, check book-wide for an inverse 'never longest' tell at final QA (target ~15-30%).
- Blind solver dispatched for Ch2,3,4,5,15: a14eb081026a7fd0f.
- Ch8 DRAFTED: 45 items, 39 calc annotations, gates pass, 88 sme rows 0 open; new refcache finra_rule_2360, ecfr_17cfr240_9b_1. Short-put max loss printed net of premium (SIE convention; F7 matches).
- Ch9 DRAFTED: 45 items, gates pass, 129 sme rows 0 open, 20 new refcache. Follow-up sent: source LOI 13-month window + annuity 10% early-withdrawal tax (Pub 575 / 72(q)).
- Ch14 DRAFTED: 32 items, gates pass, 103 sme rows 0 open; Reg S-P dates Dec 3 2025 / Jun 3 2026; watch 10b-10 overlap with Ch12; duplicate pending row ecfr_17cfr240_10b_10.
- Ch6 DRAFTED: 45 items, F5+F6 placed, gates pass incl. giveaway, 128 sme rows all Y, 32 new refcache (3 uncited — drop at merge). finra.org 429 all session. Richmond Fed money-market chapters dated 1993: definitions only.
- Blind solver batch 2 (Ch7,8,11,14): ade9aff96e1631e07.
- Ch10 DRAFTED: 34 items, gates pass, 117 sme rows 0 open (6 HEDGED), 14 new refcache; no 529/ABLE dollar figures printed (point to irs.gov by tax year); REIT 90% cited to 26 USC 857.
- Ch13 DRAFTED: 40 items, gates pass, 131 sme rows 0 open (6 HEDGED); day trading dated per ruling; 2026 IRA/401k limits controller-checked vs IR-2025-111 (Q30/Q31 key on 2026 figures → if IRS publishes 2027 limits before upload, update; else re-upload interior after). finra_rule_2360 overwrite: all 27 ledger cites re-checked OK.
- Ch9 follow-up done: LOI 13 months printed as ONE fund's prospectus example (EDGAR 497; no primary rule states a window); annuity 10% early-withdrawal tax from IRS Pub 575 (2025). 131 sme rows 0 open.
- Blind solver batch 3 (Ch6,9,10,13): adf10145ab5580979.
- Ch12 DRAFTED: 50 items, F8 placed, 14 calc annots, gates pass, 127 sme rows 0 open, 22 new refcache; no markup % (Rule 2121 unfetched, 429). Whole-book cross_dupe 0 and intra_overlap 1.44% after Ch12 (10b-10 overlap w/ Ch14 OK).
- Ch16 DRAFTED: 40 items, gates pass, 122 sme rows 0 open (2 HEDGED), 21 new refcache; 2165 hold periods hedged; 'guarantee' only as Rule 2150 term. TODO at final QA: convert plain-text chapter cross-refs to links where anchors now exist.
- BLIND SOLVE batch 3 (Ch6/9/10/13): 164/164 agree; Ch9 Q10 flag rejected (Rule 2341(e) 'Selling Dividends' confirmed in cache). Solver R/A/N for this batch: ~33% R / 59% A / 8% N.
- BLIND SOLVE batch 2 (Ch7/8/11/14): 131/132 agree; Ch8 Q19 solver slip (book's 37.50 correct). Ch7 Q24 option D (FINRA fines — partly true via Dodd-Frank) replaced with a cleanly false option. All solver ratings were R (quick); A/N share to be judged on exams.
- BLIND SOLVE Ch2/3/4/5/15: 160/160 agree with keys. Fixes: Ch15 Q11 re-angled (FCC 64.1200(d)(3) = 10 business days vs FINRA 3230 = 30 days; teaching now gives both, hedged); Ch5 Q37 'set up' -> 'initiated' (SEC bulletin wording; solver's 'error' claim was wrong). Q14/Q38/Q22 already handled.
- PRE-UPLOAD RE-CHECK list (replaces the Dec 7 lock week, since upload is ASAP):
  FCC DNC 10-business-day rule + proposed repeal; 
  2% PCE goal; reserve requirements 0; primary credit rate = top of fed funds range;
  plus EXAM-FACTS §9 items (retake rule, Rule 3290 status, IRS limits year).
- Run merge_sme.py only after ALL verifiers finish (it rewrites SME-PUNCHLIST.md).

- Ch17 DRAFTED: 54 items, F10 placed, 150 sme rows 0 open (3 HEDGED: 3290 box, RegElement cycle, red flags). G-20 dates confirmed vs MSRB Notice 2026-04.
- **ALL 600 CHAPTER ITEMS DONE** (s1 96/s2 264/s3 186/s4 54 exact). run_all: only the exam stub fails. 1,780 sme rows 0 open.
- refcache: 152 pending rows merged → index.json = 338 sources; pending files archived to tools/refcache/_merged/2026-10-22/.
- Exams: exam-briefs/EXAM-BRIEF.md + lanes.md (each chapter anchor owned by one of 4 halves) + banned-targets-chapters.md.
  | half | agent |
  |---|---|
  | E1a drafts/exam1-a.md | a47deea8dd11b4967 |
  | E1b drafts/exam1-b.md | a4b2a36a6ce58100b |
  | E2a drafts/exam2-a.md | a1f52eab1a33895bb |
  | E2b drafts/exam2-b.md | a1245bf66d530ba7e |
- Blind solve Ch12/16/17: a8344d4eba0917062. High-risk ledger reconciliation: aafa093c83a82228a.
- Cover concepts A–D (Task 23 Step 1): a9ad3b43cf560bef4 → user must PICK, then final wrap after page count, then USER FINAL OK.
- BLIND SOLVE batch 4 (Ch12/16/17): 144/144 agree, no defects. **All 600 chapter items blind-solved: 600/600 agree after fixes.**
- High-risk ledger: 37/37 cleared (31 Y, 6 HEDGED: non-cash comp fig, 3290, RMD age, 529, ABLE, + Rule 3290 box); 0 ESCALATE.
- E2a DONE: 38 items, 89% A/N, all gates incl. giveaway pass; lane audit OK. Q13 GDP/GNP mirrors Ch4 Q21 (accepted: reverse reasoning).
- E1a DONE: 38 items, 82% A/N, all gates pass, lane audit OK; synonym check replaced 5 keys. Q23 relies on primary credit rate = top of FF range (already on pre-upload re-check).
- E2b DONE: 37 items, 92% A/N, lane audit OK; Q46 (Reg D 35 purchasers) kept as application angle vs Ch3 Q28.
- **EXAM 2 MERGED** → manuscript/19-practice-exam-2.md: 75, 12/33/23/7, seam fixed with 5 option-order swaps. tools/fix_exam_sequence.py now auto-freezes all-numeric items (first attempt would have broken Q70's ascending order) + --freeze flag. All exam gates + giveaway (0) + cross_dupe pass.
- COVER: 4 concepts built (cover_concepts.py; compare.png). **User PICKED B (charcoal/electric blue, skyline + professional, lime 750 seal) on 2026-10-22.** Pick ≠ approval: final wrap at real page count + back copy, then USER FINAL OK before upload.
- Exams merged: 18 (5 seam swaps) + 19; strict section_mix 750/750 PASS; giveaway 0. Exam 1 Q74 due-bill rationale reworded (Investor.gov sentence ambiguous on who receives the due bill).
- Running: blind solve Ex1 a1d51067063bb34ca, Ex2 a630c7e55ac638c81, exam SME ledgers a7ad991de46cfb493.
- Ex1 blind solve: 75/75 agree (solver's JSON had a 2-item transcription slip at Q63/64; its notes match the key). Strict rating R30/A36/N9 → A+N 60%. Q74 stem → '30% stock dividend' queued to exam SME agent.
- Back matter writer: a85b510401b6bf3a7.
- Ex2 blind solve: 75/75 agree; strict R21/A42/N12 → A+N 72%. Duplicates found: E2Q14≈E2Q57 (529 beneficiary change; cross-lane ch10/ch13), E1Q37≈E2Q67 (2341 income yield) → replace E2 Q57+Q67; Q66 Rule 1240 support check — all queued to exam SME agent. (Lesson: lanes don't stop duplicates when two chapters teach the same fact → run a cross-exam word-overlap scan after merge.)
- Exam SME ledgers done: book total 1,945 rows, 0 open; high-risk 37/37. Ex1 Q74 stem now 'three additional shares for every ten held' (+ finra_rule_11140); Q51 HEDGED ('can lose' — grep PDF). Ex2 Q57 → 529 no income limit / no home-state rule; Q67 → open-end shares fall = net redemptions; Q66 cite → Rule 1210.07. Controller solved both replacements: agree.
- refcache 340. **run_all.sh: ALL GATES PASS (rc 0)** with 750 items.
- Back matter done (scoring worksheets, numbers to know, formula sheet, 180-term glossary, 72-rule index, 320 sources, figure credits, About the Author); 151 sme rows Y. Front-matter 'About the author' retitled 'How this book was built' (dup removed). build_sources prints EDGAR filings without URL ('issuer not named').
- Exam intros added (105-min timer, separate sheet, 5 unscored on real exam).
- **PUBLISH BUILD 2026-10-22:** strip_verify PASS (750/750/0, keys byte-identical) → build_toc (27 entries, stable) → generate_book with MANUSCRIPT_DIR_OVERRIDE → output/SIE2027-KDP.pdf **328 pp** letter, 0 VERIFY, page_split 0, source_domain 0; SIE2027-Kindle.docx fix_docx_toc 214 entries, 0 VERIFY. Rendered + eyeballed p11, p113 (F7), p264 (key), p268 (exam): clean.
  REBUILD ORDER: strip_verify.py → (cd ..; build_toc.py SIE/Book-01-SIE --src manuscript-publish --include-back) → MANUSCRIPT_DIR_OVERRIDE=…/manuscript-publish generate_book.py → fix_docx_toc.py.
- Royalty at 328 pp: print $6.58 → $34.99 x 0.6 − 6.58 = $14.41.
- Final cover wrap (B): a77b918c82f0c48d9. KDP listing: a36c54a44e0089db1.
- Final wrap B built (ALL PASS) but USER CHOSE 'Change something' and sent reference cover/reference/user-style-ref-editorial-split.png (white top/navy bottom/maroon bar/spaced serif caps/dot grid/dot wave). Rebuilding as concept E (agent a77b918c82f0c48d9 resumed); B files to output/old-B/.
- KDP-LISTING.md drafted (listing_consistency PASS): desc 2,918 chars, 7 keywords w/ autocomplete evidence [VERIFY market], 3 cats/format, PB $34.99 → $14.42, Kindle $12.99. Open user decisions: price vs $40 rule, Expanded Distribution, $300 in description, AI questionnaire.
- **USER DECISIONS 2026-10-22:** cover concept E (editorial split) APPROVED as is; PB $34.99; Expanded Distribution ON; $300 kept out of description. KDP-LISTING.md updated (new cover sha256s; cover has no photo/AI image). listing_consistency --final PASS.
- PRE-UPLOAD RE-CHECK done 2026-10-22: IRS 2027 limits NOT yet announced (2026 dated figures stand); Rule 3290 no effective date (box correct); FCC 64.1200(d) 10 business days intact; Fed primary credit = top of range (Sept 16 2026 move: 3.75–4.00%, PCR 4.0%); book prints no Fed rate figures. 
- NEXT: KDP upload (paperback + Kindle) with user confirming each irreversible step; after IRS publishes 2027 limits (~Nov) → update Ch13/back matter + re-upload interior.
- **PAPERBACK SUBMITTED 2026-10-22 ~10:06 UTC** (user Publish OK): title ID 6GZSHB9R05A, ISBN 9798164363154 (free KDP), 328pp 8.5x11 B&W white, matte, cover E, $34.99 (royalty $14.42; ED ON $7.42), worldwide. Categories: Test Prep › Professional › Professional; Business & Money › Investing › Introduction; Business & Money › Job Hunting & Careers › Career Advancement & Professional Development (no 'Securities' leaf exists). AI: text entire/extensive, images one-or-few/extensive, translations none (prefill corrected). Previewer: 0 issues; 'non-printable markup removed' = internal hyperlinks only.
- **KINDLE SUBMITTED 2026-10-22 ~10:15 UTC** (user Publish OK): A11F9PEUGXHNEV, $12.99 70% → $8.93, KDP Select, DRM on, DOCX 'Uploaded on Oct 22 10:08 AM GMT, processing complete' (no spelling/image issues; 'Missing TOC' advisory only), accessibility = all images alt text. Bookshelf: BOTH FORMATS 'In review'.

## Next
1. Review each chapter as it lands (gates + blind solve of a keyless copy).
2. SME ledgers for Ch2–5 (330+ VERIFY tags) — not yet cleared.
3. Exams 1 & 2 (after chapters approved), back matter, cover, listing, upload.
