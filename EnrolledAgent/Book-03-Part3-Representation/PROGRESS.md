# PROGRESS — EA3-2026 (Enrolled Agent Exam Part 3 Study Guide: Representation, Practices and Procedures)

## 2026-11-25 — Scaffold + sources + plan (no drafting; awaiting user approval)

User decisions (2026-11-25, same as Part 2): Claire Ashby; 800 items (500 chapter + 3 x 100 exams);
paperback $39.99 / Kindle $12.99; tax year 2026 law and procedure (same edition rule and disclaimer as
Parts 1-2); no SME (primary sources only, every computed answer script-checked); cover = user-generated
image fitted by `edit_cover_wrap.py`; publish as soon as built; one-sentence series note (Parts 1 and 2
available); US spelling.

**Pipeline cloned from Book-02-Part2-Businesses and re-keyed** (Book-01 and Book-02 files untouched; read only):
- `generate_book.py`: title "Enrolled Agent (EA) Exam Part 3 Study Guide: Representation, Practices and
  Procedures" (85 chars); subtitle "800 Practice Questions, 3 Full-Length 100-Question Practice Exams and Tax
  Year 2026 Rules in Plain English" (106; total 191, asserted <= 200). The Part 2 subtitle pattern ran to
  219-237 chars with this title, so the tail was shortened (PLAN §1 gives a 195-char Circular 230
  alternative). Slug EA3-2026; PAGE_COUNT = placeholder 360; 18 planned files; exam key labels for the
  4 Part 3 domains.
- `qa/domain_mix.py`: 4 domains, real scored 26/25/20/14; exams 31/29/24/16 (Q1-31, Q32-60, Q61-84,
  Q85-100; largest-remainder rounding); chapters Ch2-5 d1 153, Ch6-8 d2 147, Ch9-11 d3 118, Ch12-13 d4 82
  (= 500; 800 total). New test proves both splits are the largest-remainder roundings of 26/25/20/14.
- `qa/outline_coverage.py`: 33 Part 3 outline codes (1.1-1.9, 2.1-2.9, 3.1-3.9, 4.1-4.6) from the PSI
  bulletin pp.38-42; the test maps every code to a cached bulletin line in its own domain (passes).
- Exam tools (`merge_exam` 4 lanes, `fix_exam_sequence` default --fixed 31, `domain_lookup`,
  `exam_sections` 4 dividers), page-split and listing gates repointed to EA3-2026 ("Part 3 content
  outline" claim, 31/29/24/16 split); `giveaway_check` also probes "Key 2026 Procedure Numbers";
  `build_sources` groups `irm_*` rows as "Internal Revenue Manual".
- `edit_cover_wrap.py`: points at the not-yet-generated `cover/Enrolled Agent Exam Part 3 Study Guide.png`
  (exits with a clear message); PAGE_COUNT placeholder 360; Part 3 copy constants (PLAN §8 wording) and the
  Part 2-measured layout constants marked TODO-COVER; outputs EA3-2026-*.
- **Cross-book gates against BOTH siblings:** `qa/run_all.sh` defines PART1 + PART2 (`manuscript-publish`),
  fails if either is missing, and runs `cross_dupe --also` and `source_overlap --ref` (files 02-16) once
  per sibling. New `qa/tests/test_crossbook_siblings.py`: wiring checks + proof against the REAL sibling
  folders (each holds 800 items) that an item or a sentence copied from Part 1 or Part 2 is flagged.
- Docs adapted: CONVENTIONS.md (Part 3 voice, claims incl. the "IRS-approved / authorized by the IRS"
  wording traps, TAX-YEAR rule with Rev. Proc. filing-year conditions and dated moving figures, IRM =
  procedure only, date-arithmetic FACT-CHECK rule, allocation table, both-sibling NO SIBLING REUSE),
  ITEM-FORMAT.md (d1-d4, 33 codes, new worked example: section 6694(a) preparer penalty, reserved name
  "Thaddeus Okonkwo-Reyes"), WRITER-BRIEF.md, sme/_TEMPLATE.md (no-SME rule, date rows), qa/README.md.
- 18 manuscript stubs (heading + drafting-notes comment with domain, count, codes, main cached sources);
  back matter stub with DOMAIN-LOOKUP (placeholders written), Key 2026 Procedure Numbers, SOURCES and
  FIGURE-CREDITS blocks. figures/: empty `design-widths.json` and `SOURCES.md` registries (F1-F6 planned).

**Sources:** `tools/fetch_refcache.py` re-written for Part 3; `tools/refcache/` = 299 rows, **298 cached**:
89 IRC sections + 31 U.S.C. §330, 5 U.S.C. §552, 11 U.S.C. §§507, 523 (LII); 31 CFR Part 10 = Circular 230,
all 60 sections (LII, current) + Pub 230 (Rev. 6-2014); 36 Treasury regulation sections (incl. 601.501-509)
+ 16 CFR 314.4; Rev. Procs 2025-32, 2014-42, 2012-18; 20 irs.gov pages; 32 IRM sections; 19 publications;
33 forms and instructions; the PSI bulletin. First run: 9 rows failed; 5 were my content check (IRC
§§6203, 6321, 7206, 7207, 7503 have no "(a)" on LII; check corrected to their subject words) and 3 were
wrong irs.gov URLs (HTTP 404; corrected to the pages' real addresses: e-file provider, first-time abate,
reasonable cause). **1 GAP row remains: `f872` (Form 872) HTTP 404**, recorded, not worked around. No 403,
bot check or redirect loop was met.
`tools/refcache/KEY-FACTS-2026-PROCEDURE.md`: every value read in the cached text: Rev. Proc. 2025-32
§§4.48-4.61 with filing-year conditions (min. failure-to-file $535 for returns due in 2027; §6695(a)-(e)
$65 / $33,000 max; §6695(f),(g) $665; §6698/6699 $260; §6721 $340/$60; levy exemptions $11,980/$5,990;
passport $66,000; §7430 $260/hour), statutory rates and time limits, EA/CE facts (72 hours incl. 6
ethics per cycle, 16 incl. 2 per year), fees (Form 23 and 8554 $140, PTIN $18.75, OIC $205, IA setup
fees), 2026 quarterly interest rates, Collection Financial Standards effective June 29, 2026, and a GAP
section. New-program flag: the cached IRS penalty-relief page says **Automatic Exemption from Penalty
(AEP) "begins summer 2026"** (DATED row; teach only what the page states).

**EXAM-FACTS.md** for Part 3: shared sections 2-5, 10, 11 carried over; new Gate 0 (Part 3, PASS with
conditions), section 6 Part 3 outline with bulletin pages (pp.38-42), sections 7-9 and 12.
**PLAN.md**: sections 1-8 incl. title/subtitle choice, allocation, outline-code map, chapter plan, figures,
build sequence, open decisions and the cover brief (section 8).

**Gate results (scaffold, 0 items):**
- `python3 -m pytest qa/tests`: **328 passed, 3 skipped** (the figure-credit LIVE tests skip until a figure
  is placed). Re-keyed to Part 3: test_domain_mix (+1 new rounding test), test_domain_lookup,
  test_exam_sections, test_exam_keys_after_exam, test_exam_tools, test_outline_coverage (new Part 3 PSI
  line map), test_page_split_check; new test_crossbook_siblings (8 tests).
- `bash qa/run_all.sh`: **ALL GATES PASS (7 PENDING: scaffold, 0 items)**: intra_overlap, cross_dupe
  (this book + vs Part 1 + vs Part 2), answer_check, distractor_check, calc_check PENDING until the first
  item; exams PENDING; listing PENDING (no PDF / KDP-LISTING.md). source_overlap ran 3 times (refcache,
  --ref Part 1, --ref Part 2): 0 runs.
- `strip_verify.py`: FAILS as expected at the scaffold (expects 800/800/0, has 0); the stub copies it
  wrote to manuscript-publish/ were removed. `generate_book.py --clean` builds the stub book (output
  cleaned afterwards).
- `tools/domain_lookup.py --check`: placeholder blocks (expected until the exams exist).
  `tools/build_sources.py --check` and `tools/build_figure_credits.py --check`: up to date (0 entries).
- Worked example (ITEM-FORMAT §3) run in a scratch manuscript: measure, answer_check, distractor_check,
  calc_check (1 true `x` step), outline_coverage, domain_mix, source_overlap (refcache + both siblings),
  cross_dupe vs both siblings, source_domain_check, absolutes, punct/outlier/padding tells: all PASS. The
  first wording shared a 12-word run with Part 1 ("... Why not the others: A applies the $1,000 ...") and
  was reworded: the sibling gate works.

**Next (needs user approval of this scaffold):** PLAN §7 decisions (subtitle, 31/29/24/16, chapter map,
series-note sentence); then seed `sme/00-high-risk.md` and start the Ch2-Ch13 writers (WRITER-BRIEF.md).

## 2026-11-25 — User approvals; chapter drafting started
- User approved: subtitle "800 Practice Questions, 3 Full-Length 100-Question Practice Exams and Tax Year 2026 Rules in Plain English" (191 chars with title); exam split 31/29/24/16; 12-chapter map in PLAN §2; start writing.
- Controller defaults (not escalated): series note = "This book is Part 3 of a three-book series for the Special Enrollment Examination: Part 1 (Individuals) and Part 2 (Businesses) are available now."; wording rule confirmed — write "qualified continuing education provider" and "accepted into IRS e-file", never "IRS-approved"/"authorized by the IRS" (descriptive "authorized representative" stays allowed in chapter prose only where it is the Form 2848 term, never as a claim about the book); Form 872 stays GAP — teach extensions from IRC 6501(c)(4) and Pub 1035.
- Lanes: d1 Ch2-5 (153), d2 Ch6-8 (147), d3 Ch9-11 (118), d4 Ch12-13 (82).

## 2026-11-25 — Lane d4 (Ch12-13) done
- Ch12 30 items, Ch13 52; all per-file gates + both sibling gates pass; ledgers 116 + 212 rows, all Y.
- New source irs_keep_records (fetched via fetch_refcache's own functions, honest UA) — merge from _pending at the finishing step and add to the fetch tool's list.
- Open for finishing step: F6 placement (Ch13); recheck Ch12 7216/6713 items + Ch13 Q28 against Ch5/Ch6 once those lanes are final; cross_dupe currently shows hits between in-progress Ch02/Ch05 and Ch03/Ch07 (other lanes).

## 2026-11-25 — Lane d1 (Ch2-5) done
- Ch2 36, Ch3 38, Ch4 36, Ch5 43 (153, d1 complete); all per-file + sibling gates pass; ledgers all Y.
- Cross-lane fixes by the d1 lane: Ch3 Q34 rewritten (was same as Ch7 Q12), Ch2 Q3 re-angled (was same as Ch5 Q1).
- Note for finishing: EXAM-FACTS row S5 (former IRS employees) summarizes the experience test differently from 31 CFR 10.4(d); the book follows the CFR text — correct EXAM-FACTS S5 at the finishing step. Badges of fraud taught from IRM 25.6.1 as IRS procedure. F1 (Ch2) to draw.

## 2026-11-25 — Lane d2 (Ch6-8) done
- Ch6 50, Ch7 50, Ch8 47 (147, d2 complete); all per-file + sibling gates pass; ledgers 208/143/167 rows all Y.
- Controller fix: restored the IRC 7525 statutory term "federally authorized tax practitioner" in Ch7 (the lane had invented "federally regulated"); statutory terms are never reworded to dodge a word list. Ch7 gates re-run: PASS. The listing BANNED "authorized" applies to the KDP description only.
- Open for finishing: F2 (Ch6), F3 (Ch8) placement; run merge_sme.py.

## 2026-11-25 — Lane d3 (Ch9-11) done — ALL 500 CHAPTER ITEMS DRAFTED
- Ch9 46, Ch10 36, Ch11 36 (118, d3 complete); all per-file + sibling gates pass; ledgers 245/202/164 rows all Y. domain_mix d1 153 / d2 147 / d3 118 / d4 82.
- Controller fix: Ch11 §7525 paragraph now names the statutory term "federally authorized tax practitioner" (lane had paraphrased it away); gates re-run PASS.
- For finishing: add the $25,000 Appeals small-case threshold (Pub 3498 Rev. 5-2025, Form 12203) as a KEY-FACTS row if confirmed; F4 (Ch9), F5 (Ch11).

## 2026-11-26 — Finishing agent done (resumed after session stop)
- Ch1, 00-front-matter (series sentence, 3 study plans), 99-back-matter (Key 2026 Procedure Numbers = FINAL + STATUTORY rows, 45 abbreviations, 44 glossary terms, 212 sources, credits); figures F1-F6 drawn/placed/credited; ledgers shifted for placements.
- refcache R300 irs_keep_records merged and added to fetch list; sme/00-high-risk.md 131 rows all Y; merge_sme 2,080 rows 0 open.
- EXAM-FACTS S5 corrected to 31 CFR 10.4(d); $25,000 Appeals small-case threshold confirmed (p3498 Rev. 5-2025, f12203) → KEY-FACTS §7 DATED (not on Key Numbers page). Controller: EXAM-FACTS "IRS-approved CE providers" note reworded.
- pytest 331 pass. run_all: only outlier_tell fails (5 exam items) → sent to the exam agent with a request to confirm script-recomputed exam dates.
- After exams: domain_lookup --write, build_sources if exam tags change, build.

## 2026-11-26 — Exam agent stopped twice; controller finishing the exam step
- State found: exams 14-16 merged (300 items), run_all ALL GATES PASS (outlier_tell 0 — the 5 outlier items were fixed before the stop), intros present. Missing: no evidence of blind solves; no sme/14-16 ledgers (419 VERIFY + 30 FACT-CHECK).
- Controller: stripped keys with tools/blind.py strip → 3 independent blind solvers (read only the stripped files; web limited to irs.gov/ecfr/LII) + 1 ledger agent for sme/14-16. Next: blind.py grade, fix disagreements, domain_lookup --write, build.

## 2026-11-26 — Blind solves + exam ledgers done; fix pass started
- Independent blind solves on keyless copies: Exam 1 100/100, Exam 2 99/100 (Q45 public-transportation allowance), Exam 3 100/100; 17 solver flags (flags1-3.md in scratchpad/ea3blind).
- Exam ledgers sme/14-16 written: 449 rows, 445 Y, 4 ESCALATE (E2 l.950 Q67 CNC vs CSED source; E3 Q27 fraud definition source; E3 Q81 CP2000 "payer data"; E3 Q94 two-ID guidance is p1345 not p3112). merge_sme up to date.
- Leak found: "as cached" printed in Exam 1 Q61 and Ch9 Q6.
- Fix pass (one agent): Q45 + Q46, all real flags, 4 ESCALATE rows, internal-jargon sweep + new permanent qa check, ledgers updated, independent re-solve of edited items.

## 2026-11-26 — Fix pass done; BOOK BUILT (333 pp)
- Fix pass: Exam 2 Q45 key confirmed correct (irs_cfs_transport l.21 + IRM 5.15.1: no-vehicle taxpayers get the full public-transportation standard) — tag moved; Q46 stem names IRM 5.15.1 submission rule. Real flags fixed: E1 Q82, E3 Q7/Q19/Q40/Q54/Q67; others verified as not defects. 4 ESCALATE rows closed (E2 Q67 option re-angled to installment agreement per 6331(k)/IRM 5.1.19; E3 Q27 fraud definition → irm_20_1_1; E3 Q81 + Ch11 Q21 sourced to new irs_cp2000 (R301); E3 Q94 → p1345 two-ID wording). Independent re-solve of 13 edited items: 13/13.
- Jargon: "as cached" removed (E1 Q61, Ch9 Q6); Sources list printed "edition year read from the cached text" on 48 titles → tools/build_sources.py strips it. NEW permanent gate qa/internal_jargon.py (in run_all.sh, 27 tests).
- Controller: sme/11 row 165 no longer quotes the key letter; domain_lookup --write; run_all ALL GATES PASS; pytest 359.
- Build: strip_verify PASSED; 333 pp; DOCX 171 TOC entries; PDF check 800 stems / 800 keys / 0 VERIFY / 0 "cached" / 0 UK spellings; each exam's 100 keys print after the exam. PAGE_COUNT = 333 in generate_book.py + edit_cover_wrap.py.
- CROSS-BOOK DEFECT FOUND: the LIVE/in-review Part 1 PDF prints "cached" 4x and Part 2 18x (sources list + a few prose sentences). Needs a reword + rebuild + interior re-upload — awaiting user decision.
- Waiting on: user's cover image → edit_cover_wrap.py; then KDP-LISTING.md + listing gate; then user OK to publish.

## 2026-11-26 — Listing written; waiting only on the cover
- User: "publish the 3"; chose to make the cover image themselves (save as cover/Enrolled Agent Exam Part 3 Study Guide.png).
- KDP-LISTING.md written: description 3,665 chars (series note), 7 keywords, categories (Taxation › General; Test Prep › Professional; Study Guides), $39.99 / $12.99. listing_consistency: PASS with 1 PENDING (cover files).
- Next: fit cover (edit_cover_wrap.py; re-measure panels; OCR back + spine), show final wrap for OK, listing --final, KDP upload.

## 2026-11-26 — Cover fitted; READY TO UPLOAD (awaiting user OK on the final cover)
- User image cover/Enrolled Agent Part 3 Exam Guide.png (1536x1024, burgundy). The image tool garbled the disclaimer ("theoiigh"): edit_cover_wrap.py now paints DISC_BOX and re-typesets DISCLAIMER (Montserrat Medium, typographic quotes) at full resolution.
- Layout: BACK (0,724), SPINE band (733,806), FRONT (806,1536); SHRINK 0.88; front artwork centred; navy (feathered) fold-side fills on back and front (no maroon spill, no ribbon streak), photo rows navy-framed, burgundy rule under the photo kept.
- Checks: no white text in any 0.375 in band; barcode zone clear; spine 0.75 in (224 px), text 0.26/0.28 in from folds; back + spine OCR == copy; TODO-COVER markers removed.
- listing_consistency --final PASS; run_all ALL GATES PASS; pytest 359.

## 2026-11-26 — PUBLISHED on KDP, both formats In review
- User approved the final cover and said publish both formats.
- Paperback `4B4HPEXNDZN`, ISBN 9798146075235, $39.99 (KDP print $6.66, royalty $17.33, Expanded Distribution ON $9.34), glossy 8.5x11 B&W, previewer 333 pp no errors (non-printable markup advisory pp. 324-332). Submitted ~10:13 UTC.
- Kindle `A387MWL95MVD98` linked, $12.99 70% KDP Select (1.43 MB, delivery $0.21, royalty $8.95), DOCX stamp 10:15 AM GMT processing + manuscript check complete, 0 spelling/image issues, accessibility = all images have alt text. Submitted ~10:20 UTC.
- Categories: Taxation › General; Test Prep › Professional › Professional; Study Guides (Kindle equivalents in KDP-LISTING.md). Full record: KDP-LISTING.md "KDP state".
- Next: confirm live (~72 h), A+ content for Parts 1-3, then EA Complete.
