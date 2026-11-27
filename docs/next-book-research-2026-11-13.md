# Next-Book Decision Memo: which study guides will actually sell (2026-11-13)

**Question:** after CRCST and EPA 608, which 3–4 books should we build next to maximise royalties on amazon.com?

**Scope:** this memo updates the 2026-10-28 scans (`next-book-research-2026-10-28.md`, `niche-scan-trades-2026-10-28.md`, `niche-scan-health-finance-2026-10-28.md`, `next-books-roadmap-2026-10-28.md`). It refreshes the shelves already on the roadmap and adds about 40 shelves that had not been scanned before. The biggest new finding is the **NCEES FE exam family**.

**Evidence tags:**
- **[DATA]**: observed live on amazon.com or an official site on 2026-11-13.
- **[REPORT]**: a third-party claim.
- **[INFER]**: our own estimate or judgement.

---

## 0. Method

1. **Amazon data [DATA].** I searched amazon.com Books (`i=stripbooks`, en_US) for 56 queries. For each query I took the top 6 organic results, skipping sponsored slots, and opened each product page. From each page I read:
   - BSR (#N in Books, or the Kindle Store rank when the book has no print rank)
   - publication date
   - publisher
   - rating count
   - the first listed paperback price
2. **Access.** Pages were fetched as ordinary page loads in a browser session on amazon.com. There were no captchas, 403s or 503s, and no login.
3. **Limits.**
   - The price parser sometimes picked up a Kindle or other-format price. Prices marked "~" should be re-checked on the page.
   - "r" means ratings, not written reviews.
   - BSR is a one-day snapshot and swings ±30–50%. At our volumes it swings by 1M or more between sales.
4. **Autocomplete.** The amazon.com autocomplete endpoint (`completion.amazon.com/api/2017/suggestions`, alias=stripbooks) returned only one suggestion per prefix from this machine, so it was **not useful as a depth signal**. One data point: "fire plans examiner" returned **no** suggestion, while "icc fire" returns "icc fire inspector 1".
5. **Primary sources.** Candidate volumes come from certifying bodies where possible (NCEES via NSPE; earlier NHA/NBSTSA/NMLS data from the 10-28 memos). Exam format comes from ncees.org.
6. **Calibration.** We compare everything against what actually earns money for us.
   - Our ICC Fire Inspector I sits around **#300k–550k** and still earns **~$60/month**, because it sells ~3 paperbacks a month at ~$20 royalty.
   - Fire Inspector II (B0HGWWZ8T3) is at **#502,463** today. CWI Complete earns $67/month while sitting around #1.2M.
   - So a **$40–50 professional book on a thin shelf can earn without ranking well**.
   - Big consumer shelves (TEAS, HESI, PSI RE, ASVAB, Phlebotomy, SIE) earn about $0 even when indies rank there, because our launches have no ads or reviews.
   - **The sweet spot is therefore:** professional buyers, a $35–50 price that holds, brand incumbents that are **stale**, and at least one **2025–26 indie ranking under ~#150k** to prove an unknown can sell.

---

## 1. Ranked top 10

Each criterion is scored 1–5, where 5 is best. For source risk, 5 means the lowest risk. The total is out of 30.

| # | Candidate | Demand (best page-1 BSR) | Openness (recent indie on p1) | Price | Candidates/yr | Source risk | Fit | **Total** |
|---|---|---|---|---|---|---|---|---|
| **1** | **NCEES FE Civil** | 4: PPI #53,998 (2017); FP Institute **#88,153 (Jul 5 2026)** | 4: FP Inst 2026 #88k (121r); indie Aug 2026 #329,815 at $49.70 | 4: $34.95–49.70 | **5: 26,502 attempts (16,639 first-time + 9,863 repeat), 2025** | 4: the FE Reference Handbook is free (MyNCEES); content is non-proprietary engineering | 4: an open-reference exam, which is our navigation model; a 7-discipline series | **25** |
| **2** | **IRS Enrolled Agent (SEE)** Parts 1–3 + Complete | 4: HOCK Pt1 #39,747 (May 27 2026); Apex #55,139 (May 15 2026) | 4: indie #117,571 (Jan 5 2026, 109r) | 4: $34.97–36.80 (HOCK cut from ~$68) | 3: not published; ~10–20k part-attempts [INFER] | 5: public-domain tax law | 4: maps to the CWI A/B/C/Complete model | **24** |
| **3** | **NCEES FE Mechanical** | 4: PPI #45,364 (2014); FP Inst **#94,649 (Mar 8 2026)** | 4: FP Inst 2026 (130r); Learnova #130,728 (2024, $48.57) | 4: $34.95–48.57 | 4: 13,672 attempts (11,552 + 2,120) | 4 | 4: shares ~35% of its core with Civil [INFER] | **24** |
| 4 | NMLS SAFE MLO | 4: Mometrix #55,045 (Oct 2025); NS #89,007 (Mar 2026) | 3: newest indie (May 2026, $39.99) has no BSR; the Oct-28 indie #118k has slid out | 4: $35.99–43.08 | 4: 39,089 tests (2025) | 5: federal law | 3: new line; SIE (same persona) earns ~$0 | **23** |
| 5 | **ICC Fire Plans Examiner (F3)** | 1: no dedicated prep book; 29 results; no autocomplete | 5: empty shelf | 5: $49.99 holds for our CodePass line | 1: not published, small | 4: 2024 IFC/IBC free to read; NFPA by location only | 5: reuses the FI I/II pipeline; completes the fire trio | **21** |
| 6 | NCEES FE Electrical & Computer | 4: indie #36,304 (2020, 397r); FP Inst #108,015 (Jun 2026) | 4: Apex #127,245 (**Sep 5 2026**, 100r) | 3: $29.99–37.89 | 3: 7,902 attempts | 4 | 3: power/electronics is a new domain for us | **21** |
| 7 | ASE A1–A9 (car) / T1–T8 (truck) | 4: Motor Age #48,774 (2018); indie #62,711 (Aug 2025) | 4: indie #190,243 (Jul 2026); T1–T8 indie #121,245 (Aug 2026) | 3: $29.99–38.95 | 4: ~220k ASE-certified professionals, 5-year recert [REPORT, undated ASE boilerplate] | 3: no public-domain body text; needs original diagrams | 2: new vertical; T-series cross-sells weakly to CDL | **20** |
| 8 | Series 65 (NASAA) | 4: NS #40,806 (Sep 2025, 369r) | 3: indie #190,189 (Oct 28 2026); indie #522,272 (Oct 7 2026) | 4: $29.90–34.99 | 2: not published | 5 | 2: SIE sibling, but SIE earns ~$0 | **20** |
| 9 | USCG Captain OUPV / 100-ton | 4: indie **#59,041 (Jun 8 2026)** | 4: indie #209,995 (Jul 2026) | 3: ~$27.99–29.99 | 2: not published | 4: COLREGS, 46 CFR, NOAA charts | 3: new line; chart art needed | **20** |
| 10 | CST surgical technologist (NBSTSA) | 3: LANGE #71,116 (2021); Cengage #103,064 (2024, $57.60) | 3: indie #211,476 (Apr 2026); the Sep 2026 indie was #94k on 10-28 | 4: $29.99–44.95 | 4: 12,117 examinees (2025) [REPORT] | 3 | 2: clinical; needs an SME | **19** |

Just outside the top 10:
- **FAA A&P.** ASA's 2027 General guide ranks #39,034 but sells at $19.95; the indie Oral & Practical book is #2,030,239 at $41.99. Price ceiling is the problem.
- **FE Environmental.** Indie #163,511 (Aug 25 2026), 3,635 attempts, priced $25.99–44.99.
- **FE Other Disciplines.** PPI #118k–137k (2014), indies at $25.93.

---

## 2. Top 5: the evidence

### #1: NCEES FE Civil (new engineering line; flagship)

**Demand and openness**

| ASIN | Publisher | Pub date | BSR | Ratings | Price |
|---|---|---|---|---|---|
| 1591265290 | PPI Civil Review | Jun 2017 | #53,998 | 761 | $34.95 |
| 106819815X | FP Institute | **Jul 5 2026** | **#88,153** | 121 | $34.95 |
| 1591265304 | PPI Civil Practice | Jun 2017 | #98,416 | 318 | $34.95 |
| B0HCZ7LJWM | indie | Aug 4 2026 | #329,815 | 31 | **$49.70** |

All rows [DATA].

**The family is open across disciplines:**
- FP Institute has 2026 books on Civil, Mechanical and E&C, each with 118–130 ratings within months.
- Apex launched FE E&C on Sep 5 2026; it ranks #127k.
- FE Environmental has an indie at #163k (Aug 25 2026).
- **The trade incumbent (PPI/Kaplan) is 2014–2017 vintage**, with no CBT-era refresh on page 1. That is exactly the "stale brand" pattern.

**Exam facts [DATA, ncees.org/exams/fe-exam]**
- 110 questions in 5 h 20 min (a 6 h appointment).
- Computer-based and year-round at Pearson VUE.

**Volume**
- [REPORT, NSPE PE Magazine Issue 1 2026]: **57,902 people took the FE exam in FY2024-25**, up 9% from 53,213.
- [REPORT, Achievable citing the NCEES 2025 pass-rate file]: FE Civil had 16,639 first-time takers (61% pass) and 9,863 repeat takers (32%).
- The repeat pool is large. Candidates who fail once tend to buy a better book.

**Why it fits us**
- During the exam, candidates get **only the searchable NCEES FE Reference Handbook PDF**. Passing is largely a **handbook-navigation skill**, which is the same teaching model as our ICC code-navigation and API/CWI body-of-knowledge books.
- The handbook is free to anyone with a MyNCEES account.
- The rest of the content is non-proprietary engineering: statics, mechanics of materials, hydraulics, soils, surveying, engineering economics, ethics.

**Price and royalty [INFER]**
- Price at **$44.99**. The page already holds $49.70 (indie) and $48.57 (Learnova on FE Mechanical).
- At ~450 pp, 8.5×11, B&W: print cost = $1 + 0.017 × 450 = $8.65, so royalty = 0.6 × 44.99 − 8.65 ≈ **$18.34**.
- At our FI I-type rank (#300k–500k, ~3–5 sales/month) that is about $55–90 a month.
- At FP Institute's rank (#88k, ~1–2 sales/day) it would be $500+ a month, but only with a launch push.

**Risks**
- **Calculation correctness.** Every numeric answer must be reproduced by script.
- **Review-velocity competitors.** FP Institute and Apex reach 100+ ratings fast, the same pattern as Clinical Prep Academy on CCMA.
- **An NCEES content review is underway.** In Jan 2026 NCEES recruited engineers for an FE knowledge content review [REPORT, Purdue list relay]. No spec change is announced on ncees.org or in the 2026–27 member-board memos. A future change would reset the shelf, and could also date our book.
- **Pen name.** We need a new engineering persona.

**Cross-sell [INFER]**
- Inside the family: Civil → Mechanical → E&C → Environmental/Other.
- Many CWI and API candidates are engineers, so a modest link exists to the inspection books.

### #2: IRS Enrolled Agent (SEE), Part 1 first, then Parts 3 and 2, then a Complete omnibus

| Book | Publisher | Pub date | BSR | Ratings | Price |
|---|---|---|---|---|---|
| HOCK Part 1 | HOCK | May 27 2026 | #39,747 | 21 | $34.97 |
| Apex all-parts | Apex | May 15 2026 | #55,139 | 163 | $36.60 |
| HOCK Part 2 | HOCK | — | #63,611 | — | — |
| HOCK Part 3 | HOCK | — | #96,740 | — | — |
| indie | indie | Jan 5 2026 | #117,571 | 109 | $36.80 |
| indie | indie | Sep 2025 | #321,590 | — | — |

All rows [DATA].

- **This is the strongest finance shelf.** All the top books are 2025–26 (the exam resets every year), and the content is public-domain tax law (IRC, IRS publications, Circular 230).
- **Pricing has changed since Oct 28.** HOCK's per-part price appears to have dropped from ~$68 to $34.97 (~, re-check; it may be a format swatch). **A per-part price of $39.99 is now the top of the band, not the middle.** A Complete edition at $49.99 is still differentiated.
- **Timing [INFER]:**
  - Each new SEE window opens around May 1 and tests the prior tax year.
  - Build Jan–Apr 2027 for the 2027–28 window (tax year 2026).
  - Confirm the window dates in the Prometric SEE bulletin.
- **Fit:** the Part 1/2/3 + Complete split mirrors CWI A/B/C/Complete, which is our #1 earner family.

### #3: NCEES FE Mechanical (Book 2 of the FE line)

| ASIN | Publisher | Pub date | BSR | Ratings | Price |
|---|---|---|---|---|---|
| — | PPI Review | 2014 | #45,364 | — | — |
| 1068198117 | FP Institute | **Mar 8 2026** | **#94,649** | 130 | $34.95 |
| 1802669981 | Learnova | 2024 | #130,728 | 274 | **$48.57** |
| — | PPI Practice | — | #206,381 | — | — |
| — | indie | Apr 2025 | #518,809 | 187 | — |

All rows [DATA].

- **Volume:** 11,552 first-time takers (69% pass) and 2,120 repeat takers [REPORT, Achievable/NCEES 2025].
- **Shared content with Civil [INFER]:** roughly 35–40% (mathematics, probability and statistics, ethics, engineering economics, statics, dynamics, mechanics of materials, fluids). Book 2 therefore costs about 60% of Book 1.
- **Price:** $44.99.

### #4: NMLS SAFE MLO (held from the roadmap; the evidence is weaker than on 10-28)

| Book | Pub date | BSR | Ratings | Price |
|---|---|---|---|---|
| Mometrix | Oct 24 2025 | #55,045 | 60 | $35.99 |
| NS Publications | Mar 19 2026 | #89,007 | 281 | $43.08 |
| Mometrix cards | — | #166,523 | — | — |
| indie | May 15 2026 | none | — | $39.99 |
| indie | Oct 1 2026 | none | — | $22.55 |

All rows [DATA].

- **What changed since Oct 28:** the Feb 2026 indie (Noah Reed, #118k then) has dropped off page 1, and **no 2026 indie now ranks**.
- **Volume:** 39,089 tests in 2025, up 8.2% [DATA from the 10-28 memo, VA SCC RD427].
- **Assessment [INFER]:** still a low-risk, public-domain build at $39.99. But openness has weakened, and our finance line (SIE) has not sold, so it ranks below FE and EA.

### #5: ICC Fire Plans Examiner (F3), the cheap, proven-pattern sibling

- **Empty shelf.** "icc fire plans examiner" returns 29 results and no dedicated F3 prep book [DATA]. Page 1 shows:
  - our own FI II (B0HGWWZ8T3, #502,463) and FI I Kindle (B0HF77MH1C, #527,307 Kindle)
  - a competing FI I book with 100 questions (B0HFW3FV72, Aug 20 2026, #552,755, $29.95)
  - IFSTA's *Plans Examiner for Fire and Emergency Services* ($82.98, no BSR)
  - an audio-first B3 book (no BSR)
- **Exam facts:** 60 questions, 3.5 h, open book, 2024 IFC + IBC [DATA from the 10-28 memo: ICC F3 outline]. Fire protection systems are 35% and egress is 25%.
- **Demand is the weak point.** There is no autocomplete suggestion for "fire plans examiner", and ICC does not publish candidate volumes.
- **Why it still makes the list:**
  - It is our **only top-10 build with a proven revenue pattern**: ICC FI I earns ~$60/month on an equally thin shelf, and FI II ~$8/month.
  - Build cost is about half a new vertical, because the hazmat, egress and Chapter 9 content can be reused.
- **Expected revenue [INFER]:** about the FI II level, $8–25 a month, plus a lift to FI I and FI II from the "fire trio" cross-links.

---

## 3. Rejected (and why). All rows [DATA], 2026-11-13, unless tagged

| Candidate | Evidence | Reason |
|---|---|---|
| ICC B1 / B2 / P1 / P2 / M1 / M2 / E2 / R5 / Permit Tech | B1 best #162,505 at **$18**; B2 2026 indies #436k–1.45M (and a new 2027-28 entrant Nov 12 2026); P1/M1 #2.1M+ Kindle or no BSR; M2 #953k at $44.99; Permit Tech 5 indies #1.3M–4.3M or no BSR | Saturated by 2026 indies (Parker Hollis-style weekly series) with no sales signal |
| ICC Special Inspector (reinforced concrete, steel and bolting, masonry, spray-applied fireproofing) | Only ICC/ACI/MIA reference manuals ($43–91, mostly no BSR); one S1 indie (Oct 6 2026, no BSR) | No demand signal; ACI 318 and AISC 360/RCSC are paywalled |
| ICC Property Maintenance & Housing | Code book IPMC 2024 #110,776, but no prep book in the top 6 | The code sells to landlords and practitioners, with no exam-demand proof. **Watchlist:** a possible 3rd ICC sibling after F3 |
| API 571 / 580 / 577 / 936 / 1169 | 571 guide #3.4M Kindle; 580 books no BSR or #3.4M; 1169 four indies #1.0M–3.7M; 936 #1.4M–7.2M | Tiny or dead shelves. Our own API 653 had never sold as of 10-28 |
| AWS SCWI / CWE / CWS | No dedicated SCWI book; bundled "CWI & SCWI" books have no BSR | No market |
| AMPP CIP 1/2 | 8 results total, #1.0M–2.4M, $24.99 | Tiny, and the SSPC/AMPP standards are paywalled |
| ASNT NDT L2/L3 | #601k–3.4M; ASNT's own guides at $89–146 | Tiny and paywalled |
| ASQ CQE / CQI / CQA / CQT | ASQ Press owns page 1: CQE handbook #138,542 ($60), CQE study guide #168,647, CQA handbook #92,505. Every indie is #494k or worse | Publisher wall (the certifying body's own books). CQA handbook demand is noted, but an indie CQA (Sep 2026) is only #211k at $10.99 |
| Six Sigma Green Belt | Council #47,906 (2018, 721r); 2026 indie #356k at $29.99 | Generic, $30 ceiling, many certifying bodies |
| NATE | #422k–2.1M | Weak |
| EPA 609 | #1.5M–6M | No demand (EPA 608 sells; 609 does not) |
| OSHA 30 | #314k–2.3M | Not a real exam; the course provides the material |
| NCCCO Mobile Crane | Now #229k–1.6M (the Feb 2026 indie slid from #114k to #496k) | Weaker than on 10-28; ASME B30.5 paywalled |
| Backflow tester | 5 results, #333k–2.3M | Tiny and state/ASSE-split |
| Certified Energy Manager | Mometrix 2013 #225k; indies #1.8M+ | Weak |
| Home inspector (NHIE) | #130k–134k at $25.99–27.99 | Price compression and crowded |
| FAA Part 107 | Bolton #11.6k, ASA #18k, $23 | Consumer pricing; brand-held |
| PMP | Ramdayal #6,020 (2021, 2,937r); RMC 12th ed. #23k; 2026 indies #108k (cheat sheets $21.99) to #1.6M | Brand wall, PMBOK copyright and PMI trademark exposure |
| Security+ SY0-801 | Packt #22,946; Sybex V8 out Jan 5 2027; V8 indie #207k | Brand authors claimed the reset (as predicted 10-28) |
| CPA | Dummies #107k; indie FAR #138k at $34.85 | Course-driven (Becker/UWorld); 4 sections, heavy and fast-changing |
| CFP | Coventry workbook #208k at $15.99; indies #524k+ | Weak; CFP Board marks |
| Series 7 | Dummies #32,758 at $24.99; the rest #143k+ | $25 ceiling |
| P&C / adjuster / notary / appraiser | P&C indie #177k at $26.99 (state-split); notary $13–17; appraiser Mometrix 2013 #413k | Low price or state fragmentation |
| RHIT / CBCS / CPC / MLT / DANB / NREMT | RHIT indie #299k; CBCS #686k+; CPC needs paywalled CPT (rejected before); MLT #510k+; DANB Mometrix #348k; NREMT ~$20–24 | Weak, paywalled or price-capped |
| ASE (kept at #7, not top 5) | Strong demand, but no public-domain source text, diagram-heavy, $30–36 | Revisit after the FE line, as a Haul Pass-adjacent T1–T8 truck book |

---

## 4. Recommended build order

| Order | Book | Price (PB / Kindle) | Why now | Target launch [INFER] |
|---|---|---|---|---|
| **1** | **FE Civil Exam Prep: Reference-Handbook Navigation + 600 Exam-Style Problems** (new engineering pen name) | $44.99 / $12.99 | Largest professional pool we can serve (26.5k attempts/yr); stale brand incumbent; recent indies rank; matches our open-reference teaching model | Build Dec 2026–Feb 2027; **live by ~Feb 15 2027**, ahead of spring-semester seniors (most take the FE in their final year) |
| **2** | **ICC Fire Plans Examiner (F3)**, Marcus Vance / CodePass | $49.99 / $12.99 | Cheapest build; proven ICC earning pattern; completes the fire trio. **Fill-in work** in parallel with or between FE drafting passes | Dec 2026–Jan 2027 |
| **3** | **Enrolled Agent Part 1: Individuals (TY2026)**, then Part 3, then Part 2, then the Complete | Parts $39.99; Complete $49.99 | Annual reset, so every competitor re-edits too; public-domain law; the CWI-style 3+1 family | Build Feb–Apr 2027; live before the ~May 1 2027 window |
| **4** | **FE Mechanical** (reuses the Civil core) | $44.99 / $12.99 | 13.7k attempts; same stale-PPI, open-indie pattern | Apr–May 2027 |
| Alternates | NMLS SAFE MLO; FE Electrical & Computer; ASE T1–T8 | — | Use these if FE Gate 0 fails or the user prefers a non-engineering line | — |

**Change versus the 10-28 roadmap**
- FE Civil enters at #1. It was never scanned before, and it beats every roadmap item on volume × price × openness.
- NMLS drops behind EA: no 2026 indie ranks any more.
- FAA A&P drops: ASA holds the $20 ceiling.
- ICC Fire Plans Examiner stays, as a cheap parallel build.

**Applies to every pick:** the 10-28 memo's main finding still holds. On any shelf where rivals collect 100+ ratings in weeks (FE has that pattern), an **ads plus early-review launch plan** decides whether the book sells. Budget it with the build.

---

## 5. Gate 0 for #1 (FE Civil): verify before drafting

1. **Exam specification.** Download the current FE Civil exam specifications from ncees.org. Record:
   - the knowledge areas and their question ranges
   - the spec effective date
   - 110 questions / 5 h 20 min (already confirmed on the main FE page, [DATA])
2. **Spec-change risk.** Check ncees.org, the latest member-board "exam changes" memo and NCEES news for any FE spec revision coming out of the Jan 2026 knowledge content review. If a change is dated within 12 months, time the edition to it. That would turn the risk into the catalyst.
3. **Handbook access and version.** The user creates a free MyNCEES account; we must not log in on their behalf. They download the current FE Reference Handbook (reported as 10.5; one listing says 10.6; [REPORT]) and the errata. **Never use the unofficial mirrors found in search.**
4. **Copyright line.**
   - Teach where to find things in the handbook by section name and search term.
   - Equations and engineering facts are fine to state in our own words and notation.
   - **Do not reproduce handbook pages, tables, figures or layout.**
   - Use "NCEES" and "FE" nominatively, with a non-affiliation disclaimer.
5. **Volume confirmation.** Confirm 16,639 first-time and 9,863 repeat (2025) from the NCEES pass-rate source itself. The current figures are a third-party relay.
6. **Accuracy plan.**
   - Every numeric problem is generated and checked by script, recording the inputs, the handbook section used and the computed answer.
   - Line up a PE reviewer for a spot-check of about 10%. This matters because of our account posture: one more strike ends the account.
7. **Shelf re-pull on the day of the decision.** FP Institute (106819815X) and the $49.70 indie (B0HCZ7LJWM): confirm they still rank, and confirm the $44.99 price against page 1.
8. **Persona.** Choose a new engineering pen name and verify zero Amazon author results. Keep it apart from Cole Brandt, Ray Mercer and Marcus Vance, and well clear of the colleague's Raymond T. McCabe.
9. **US spelling.** State it in the brief and grep the built PDF (lesson from PSI RE).

---

## 6. Blocked or unverified

- **No access problems.** No page bot-checked, 403'd, 503'd or showed a captcha.
- **Autocomplete was useless as a signal.** It returned only one suggestion per prefix.
- **Unpublished volumes:** ICC F3, Series 65, USCG OUPV, EA per part, ASE annual tests.
- **FE volumes** are [REPORT] (Achievable relaying the NCEES 2025 file, and NSPE for the 57,902 total).
- **The HOCK EA price drop** ($34.97) may be a format swatch. Re-check it on the page.
- **CST:** the Sep 2026 indie (B0HHMD2YX6, #94k on 10-28) did not appear in today's top 6, so it was not re-measured.
