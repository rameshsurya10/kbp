# Next Book Decision Memo (2026-10-28)

**Question:** which exam-prep or reference book should we build next for amazon.com?
**Data window:** all Amazon figures were pulled live on **2026-10-28**. I fetched amazon.com search results (Books, en_US, organic results only, sponsored slots skipped) through Playwright, then opened each product page and read its BSR, publication date, publisher, review count and paperback price. Every "accessed" date in this memo is 2026-10-28.

**Evidence tags**
- **[DATA]** observed directly today on Amazon or on an official site.
- **[REPORT]** a third-party claim.
- **[INFER]** my own estimate or judgement.

**Method notes**
- BSR is a single-day snapshot and can swing ±30–50% from day to day.
- "Indie" means independently published or a small series imprint (NS Publications, Newstone, Clinical Prep Academy behave as KDP series imprints).
- Trad and brand publishers are Mometrix, Sybex/Wiley, Packt, Kaplan, For Dummies, Saunders and TPB.

---

## 0. Most important finding, which applies to whichever book we pick

[DATA] **Neither of our two newest paperbacks has a Best Sellers Rank yet.** That means no recorded sale, and no reviews:
- NHA Phlebotomy ([B0HMQV1Z4S](https://www.amazon.com/dp/B0HMQV1Z4S)), live 16 days.
- PSI National Real Estate ([B0HKNL3WWL](https://www.amazon.com/dp/B0HKNL3WWL)), live 36 days.

Meanwhile, competing indies on the same shelves rank #34k–#45k with 124–264 reviews.

[INFER] On these shelves the limit is **discovery** (ads, reviews, search placement), not the niche or the quality of the book. A Clinical Prep Academy book launched Jan 2026 has 264 reviews. A Sept-29-2026 CCMA entrant already has 39, and a Sept-14 CMSRN entrant has 42. Fast-moving competitors build review velocity on purpose (ARC/review teams plus ads).

**Recommendation:** budget an Amazon Ads plus early-review launch plan for the next book (and backfill one for Phlebotomy). Without it, no niche choice below will produce the revenue estimated here.

---

## 1. Ranked comparison

| Rank | Candidate | Annual candidates (source) | Best indie entrant from the last ~12 months (BSR / pub date) | Shelf open? | Price band | Exam/outline change | Free primary sources suffice? | Main risk | Est. PB royalty | Est. monthly revenue at an achievable rank |
|---|---|---|---|---|---|---|---|---|---|---|
| **1** | **NHA CCMA** (Certified Clinical Medical Assistant) | **78,681 exams in 2024**; 233,190 active certs [DATA, NHA] | MED PREP **#34,519** (Mar 31 2026); Clinical Prep Academy **#44,889** (Jan 15 2026) [DATA] | **YES**: two 2026 indies under #45k | $24.90–29.99 (Mometrix $37.99 ranks #401k) | Test plan from the 2022 job analysis (150 scored + 30 pretest, 3 h). Free PDF [DATA]. No new version announced. | Yes: NHA test plan plus CDC/OSHA/FDA/CMS/NIH (MedlinePlus). Order-of-draw and phlebotomy material is already built for CPT. | Clinical accuracy (an SME pass is advised); price ceiling around $30 | ~$11–13 at $29.99–32.99 B&W [INFER] | **$500–1,300** at #40k–80k [INFER] |
| **2** | **NMLS SAFE MLO** national test | **39,089 tests in 2025** (25,159 first attempts, 52% pass); +8.2% YoY [DATA, VA SCC/NMLS report] | NS Publications **#67,245** (Mar 19 2026); Noah Reed #118k (Feb 2026) [DATA] | **PARTLY**: one indie near #60k; the rest are #115k+ | **$35.99–39.99** (premium holds) | Content outline is free on NMLS; no 2026–27 revision announced [DATA]. Test fee rises to $120 on Mar 1 2027 [REPORT] | **Yes**: federal law is public domain (RESPA/TILA/ECOA/SAFE Act, CFPB regs) | Low; one finance-math error is a reputational risk; no advice risk | ~$14–15 at $35.99 B&W 300pp [INFER, based on SIE's observed $14.42] | **$300–800** at #65k–120k [INFER] |
| **3** | **CompTIA Security+ SY0-801** | ~80k+ new certs/yr [INFER from CompTIA's 500k (2019) to 1M (~2025)] | No V8 indie under #200k yet (Walker Nova #216k, Oct 8 2026). V7 indie Shawn Walker is #40,947 (Aug 2025) [DATA] | **Resetting now**, but brand publishers are already in: Packt V8 **#28,578** (Sep 16 2026); Sybex and GCGA V8 on pre-order [DATA] | $29.95–39.97 | **CompTIA's official V8 page: "expected to launch on or around November 17, 2026"; full V8 objectives published** [DATA] | Yes: CompTIA objectives plus NIST SP/CSF, CISA (public domain) | Brand wall forming (Chapple, Gibson, Messer); trademark wording; new toolchain | ~$14 at $34.99 [INFER] | $0–1,500, high variance [INFER] |
| 4 | Medicare 2027 / turning-65 guide | ~4M+ Americans turn 65 a year ("Peak 65", 2024–27) [REPORT] | Eleanor Davis **#20,179** (Oct 4 2025); Marshall Ellison **#32,666** (May 21 2026) [DATA] | **YES**, but the winners are *Medicare + Social Security* combos | **$12.99–21.97** | Annual figures: 2027 Part B premium/deductible **not yet published by CMS** (expected Nov); Trustees projection $209.50 [REPORT] | Yes: CMS, SSA, Medicare.gov (public domain) | Advice-like content; needs a new edition every year; a flood of "for Beginners" clones; conflicts with our ≥$40 flagship pricing rule | ~$8–9.5 at $21.97 6×9 [INFER] | $400–1,400 at #25k–60k [INFER] |
| 5 | CMSRN Med-Surg | **4,845 takers (2025)** [REPORT] | Clinical Prep Academy **#47,068** (Jan 29 2026) [DATA] | Yes, but the pool is tiny | $29.90–40.54 | 2023 blueprint still current [REPORT, AMSN] | Mostly; clinical depth leans on paywalled texts | **Needs an RN SME**; clinical liability | ~$13 [INFER] | $200–600 [INFER] |

**Proposed alternatives (evidence-backed)**

| Alt | Candidate | Evidence | Verdict |
|---|---|---|---|
| A | **Series 65 (NASAA)**, a follow-on to SIE for the Elliot Mayfield finance line | NS Publications **#43,455** (Sep 10 2025, 364 reviews, $36.60). Indie Elvin Hanson **#100,433 three weeks after launch** (Oct 7 2026, $39.99). Kaplan has no BSR [DATA]. No official volume (NASAA/FINRA do not publish it) [REPORT] | **Strong #2/#3 contender**: premium $37–40 price holds, reuses SIE securities content (~40% overlap [INFER]), NASAA outline is free, statutes are public. Rank it alongside NMLS. Choose it if the user prefers the finance line and higher price. |
| B | **CMA (AAMA)**, new content outline effective **July 2027** | AAMA official: old outline "effective through June 2027", new one "effective beginning July 2027", PDF published [DATA]. Kaplan CMA/RMA #27,294 (2022); Newstone #148k; first "2027–2028" indie #232,520 (Sep 2026) [DATA] | **Queue for Q2 2027**: a dated shelf reset, a sibling of CCMA (the same manuscript covers ~70% [INFER]). Launch ~May 2027. |

**Rejected (evidence weak):** NHA CET/EKG (19,241 exams; best #125k), ExCPT (16,519 exams; best #131k), Series 63 (best #162k, a 2013 Mometrix book), Series 7 (Dummies #30k, all others #185k+), Life & Health national (best #153k, states fragment it), CNA ($19.99 price race; Mometrix #35k), NCLEX-PN (Saunders #11.9k, Kaplan; brand wall). [DATA, all 2026-10-28]

---

## 2. Recommendation

### #1: NHA CCMA Exam Study Guide (Leah Brennan line, B&W, launch early January 2027)

1. **It is the largest market we can credibly serve.** In 2024 NHA administered 78,681 CCMA exams, versus 57,457 CPT (the phlebotomy exam we just published). There are 233,190 active CCMA certifications. [DATA, [NHA 2024 pass rates PDF](https://www.nhanow.com/docs/default-source/annual-pass-rates/nha-annual-pass-rates.pdf)]
2. **The shelf passes the recency filter.** Two indie books launched in 2026 hold sub-#45k ranks today: MED PREP [B0GVYDBPDW](https://www.amazon.com/dp/B0GVYDBPDW) #34,519 (Mar 31 2026), and Clinical Prep Academy [B0GH77QDFS](https://www.amazon.com/dp/B0GH77QDFS) #44,889 (Jan 15 2026). The trade incumbent Mometrix is at #401,014. [DATA]
3. **We already have most of the toolchain.** The free NHA test plan allocates 12 items to phlebotomy, 6 to EKG and 15 to infection control. Our CPT book already covers order of draw, venipuncture and infection control. The NHA item format, author persona, cover style and cross-sell (CPT, PTCB) all carry over. [DATA test plan; INFER reuse]

**Conditions**
- **Price:** $29.99–32.99 B&W. Every ranking CCMA book is ≤$29.99, and the $37.99 Mometrix is at #401k, so the user's ≥$40 flagship rule does not fit this shelf. Get the user's OK.
- **SME:** a CMA/RN reviewer is advised (account posture).
- **Launch timing:** Clinical Prep Academy's Jan 15 2026 launch is still ranking, so copy it. MA programmes graduate in Dec and May/June. [INFER]
- **Launch budget:** ads and early reviews (see §0).

### Runner-up: NMLS SAFE MLO (Elliot Mayfield finance line)

- **Lowest-risk build:** content is public-domain federal law, there is no medical or advice exposure, one national test fits all states, and a premium $35.99–39.99 price holds.
- **Growing demand:** 39,089 tests in 2025, up 8.2%. [DATA, [VA SCC report on 2025 NMLS operations](https://rga.lis.virginia.gov/Published/2026/RD427/PDF)]
- **Smaller upside:** the best 2026 entrant ranks only #67,245.
- **Timing:** build it right after CCMA, or in parallel if capacity allows.
- **Swap option:** Series 65 can replace NMLS if the user wants the SIE follow-on at $39.99.

**Why not Security+ despite the version reset:** CompTIA has confirmed the Nov 17 2026 launch and published the V8 objectives [DATA, [CompTIA V8](https://www.comptia.org/en/certifications/security/v8/)]. But Packt's V8 book already ranks #28,578, and Sybex (Dec 15) and Get Certified Get Ahead (Nov 25) are on pre-order. No V8 indie ranks better than #216k yet. The reset shelf is being claimed by brand authors right now, and we would need a new subject toolchain. Revisit in Feb 2027 to see whether any V8 indie has broken #60k. [DATA + INFER]

---

## 3. Evidence tables per candidate (all Amazon rows [DATA], accessed 2026-10-28)

### 3.1 NHA CCMA — search "CCMA exam study guide" plus 2 variant queries

| ASIN | Title (short) | Publisher | Pub date | BSR (Books) | Reviews | PB price |
|---|---|---|---|---|---|---|
| [B0GVYDBPDW](https://www.amazon.com/dp/B0GVYDBPDW) | NHA CCMA Study Guide: 5,000+ ... | MED PREP (indie) | Mar 31 2026 | **34,519** | 136 | $29.99 |
| [1506278191](https://www.amazon.com/dp/1506278191) | Medical Assistant Exam Prep (CMA & RMA) | Kaplan (trad) | Apr 5 2022 | 27,294 | 2,736 | $25.50 |
| [B0GH77QDFS](https://www.amazon.com/dp/B0GH77QDFS) | NHA CCMA Exam Prep: All-in-One | Clinical Prep Academy (indie) | Jan 15 2026 | **44,889** | 264 | $29.99 |
| [1998805603](https://www.amazon.com/dp/1998805603) | NHA CCMA Study Guide 2026-2027 | Newstone (indie imprint) | Sep 18 2026 | 78,582 | 212 | $28.49 |
| [B0HLGLYW3Z](https://www.amazon.com/dp/B0HLGLYW3Z) | NHA CCMA Exam Prep ... | Lena Whitmore (indie) | Sep 29 2026 | 118,683 | 39 | $24.90 |
| [1516727088](https://www.amazon.com/dp/1516727088) | NHA CCMA Study Guide 2025-2026 | Mometrix (trad) | Mar 17 2025 | 401,014 | 96 | $37.99 |
| [B0FG85JH8G](https://www.amazon.com/dp/B0FG85JH8G) | NHA CCMA Exam Guide | indie | Jun 30 2025 | 653,213 | 90 | $26.99 |

**Official facts**
- 78,681 exams, 81.38% pass, 233,190 active certifications (CY2024; PDF revised 1/8/25) [DATA, [NHA pass rates](https://www.nhanow.com/docs/default-source/annual-pass-rates/nha-annual-pass-rates.pdf)].
- Free detailed test plan, "Based on The Results of a Job Analysis Completed in 2022": 150 scored + 30 pretest items, 3 hours. Domains: Foundational Knowledge & Basic Science 15, A&P 8, Clinical Patient Care 84 (Intake/Vitals 14, General Care 28, Infection Control 15, Testing/Lab 9, Phlebotomy 12, EKG 6), Care Coordination 12, Administrative 12, plus Communication and Law/Ethics [DATA, [CCMA test plan PDF](https://www.nhanow.com/docs/default-source/test-plans/nha_ccma_test_plan_2022.pdf); [NHA CCMA page](https://www.nhanow.com/certifications/clinical-medical-assistant)].
- No new CCMA version announced; a third-party page claims the current exam is "CCMA 3.0" (launched Jan 2024) [REPORT]. NHA refreshed CPT in Jan 2026, so a CCMA refresh in 2027–28 is plausible. Re-check nhanow.com before the build gate [INFER].

**Sources:** CDC (infection control, immunization schedules), OSHA Bloodborne Pathogens standard (29 CFR 1910.1030), FDA/DailyMed (medications), CMS/HHS (HIPAA, billing), MedlinePlus/NIH (vital-sign norms, A&P). All are free. CLSI order of draw was already handled in the CPT book.

**Risks**
- "NHA"/"CCMA" are NHA marks, so use them nominatively with a non-affiliation disclaimer, as every competitor does.
- Clinical errors would be account-damaging, so an SME review is advised.

**Seasonality [INFER]:** programme graduations in Dec and May–Jun. The Jan 15 launch precedent still ranks. Target **upload ~Jan 5–12 2027**.

### 3.2 NMLS SAFE MLO — search "NMLS SAFE MLO exam prep" and "NMLS study guide"

| ASIN | Title (short) | Publisher | Pub date | BSR | Reviews | PB price |
|---|---|---|---|---|---|---|
| [1806475707](https://www.amazon.com/dp/1806475707) | NMLS Study Guide: Structured Blueprint | NS Publications (indie imprint) | Mar 19 2026 | **67,245** | 276 | $35.99 |
| [1516722612](https://www.amazon.com/dp/1516722612) | NMLS Study Cards 2026-2027 | Mometrix | Nov 17 2022 | 91,939 | 128 | — |
| [151672996X](https://www.amazon.com/dp/151672996X) | NMLS Study Guide 2026-2027 | Mometrix | Oct 24 2025 | 115,660 | 58 | $39.99 |
| [B0GP5GWTBD](https://www.amazon.com/dp/B0GP5GWTBD) | NMLS Study Guide: One-Stop Resource | Noah Reed (indie) | Feb 18 2026 | 118,123 | 41 | $35.99 |
| [149446554X](https://www.amazon.com/dp/149446554X) | SAFE MLO National Exam Study Guide 2nd ed | CreateSpace (indie) | Dec 21 2013 | 180,478 | 1,033 | ~$35 |
| [B0GWR9X7CQ](https://www.amazon.com/dp/B0GWR9X7CQ) | NMLS Study Guide 2026 | Avery Marshall (indie) | Apr 9 2026 | 438,324 | 33 | $27.99 |
| [1637986300](https://www.amazon.com/dp/1637986300) | NMLS Study Guide 2026–2027 | Trivium | Feb 23 2026 | 1,003,339 | 25 | $24.99 |

**Official facts**
- 2025: 25,159 first-attempt tests (52% pass) and 13,930 subsequent attempts (37%). First-time tests +4.6% and overall tests +8.21% versus 2024 [DATA, [VA SCC RD427 (2026)](https://rga.lis.virginia.gov/Published/2026/RD427/PDF)].
- NMLS: first-time pass rate 53% as of Dec 31 2024 [DATA, [NMLS test performance](https://mortgage.nationwidelicensingsystem.org/knowledge/products/nmls/pubs/testingHbk/education/mlo_testing/mlo_test_faq/mlo_testing_hbk_testPerformanceData.html)].
- The content outline is the only study material NMLS publishes, and it is free. No revision date is shown [DATA, [NMLS testing](https://mortgage.nationwidelicensingsystem.org/profreq/testing/Pages/default.aspx)].
- Enrollment fee rises from $110 to $120 on Mar 1 2027 [REPORT, search snippet citing an NMLS fee proposal].

**Sources:** fully public domain. 12 CFR 1024/1026/1002, the SAFE Act, CFPB, HUD, FTC. **Risk:** low. Avoid wording that sounds like lending advice, and verify the calculator rules before drafting.

**Seasonality [INFER]:** hiring follows rate cuts and the spring purchase season. Launch Jan–Feb 2027.

### 3.3 CompTIA Security+ SY0-801 — search "CompTIA Security+ SY0-801" and "Security+ study guide"

| ASIN | Title (short) | Publisher | Pub date | BSR | Reviews | PB price |
|---|---|---|---|---|---|---|
| [1394211449](https://www.amazon.com/dp/1394211449) | Security+ Certification Kit SY0-701 | Sybex (trad) | Jan 11 2024 | **9,375** | 816 | $37.84 |
| [B0CM13W88J](https://www.amazon.com/dp/B0CM13W88J) | Get Certified Get Ahead SY0-701 | Certification Experts | Oct 26 2023 | 23,676 | 494 | $37.99 |
| [1808087550](https://www.amazon.com/dp/1808087550) | Security+ **SY0-801** Certification Guide | Packt (trad) | **Sep 16 2026** | **28,578** | 10 | $35.99 |
| [B0FL17B1H1](https://www.amazon.com/dp/B0FL17B1H1) | Security+ SY0-701 Study Guide | Shawn Walker (indie) | Aug 2 2025 | 40,947 | 173 | $29.97 |
| [1394434308](https://www.amazon.com/dp/1394434308) | Security+ Study Guide **SY0-801** | Sybex | **Dec 15 2026 (pre-order)** | 184,717 | — | $60.00 |
| [B0HMFWHSXQ](https://www.amazon.com/dp/B0HMFWHSXQ) | Security+ SY0-801 Study Guide V8 | Walker Nova (indie) | Oct 8 2026 | 216,228 | 10 | $39.97 |
| [B0HLLLS6JS](https://www.amazon.com/dp/B0HLLLS6JS) | Get Certified Get Ahead **SY0-801** | Gibson/Shelley | **Nov 25 2026 (pre-order)** | 425,866 | — | $37.97 |
| [B0HDZ1T1YX](https://www.amazon.com/dp/B0HDZ1T1YX) | Security+ Study Guide 2027 SY0-801 (draft-based) | Castmark (indie) | Aug 11 2026 | 1,327,723 | 5 | $29.95 |

**Official facts**
- CompTIA V8 page: "expected to launch on or around November 17, 2026". It links the full V8 objectives ("Preview the full Security+ V8 exam objectives") and gives V8 retirement as "Estimated 3 years after launch". SY0-701 retirement is not stated there [DATA, [CompTIA V8](https://www.comptia.org/en/certifications/security/v8/)].
- A third party says SY0-701 retires Jun 11 2027 [REPORT, [Dion Training](https://www.diontraining.com/blogs/news/comptia-security-sy0-801-what-we-know-about-the-new-exam)].
- Over 1M people have earned Security+ (500k in 2019) [REPORT, [CompTIA press release](https://www.comptia.org/en-za/about-us/news/press-releases/1-million-strong-How-CompTIA-Security-shapes-cybersecurity-skills-around-the-world/)].

**Sources:** objectives plus NIST SP 800-series/CSF 2.0 and CISA. All public, no figure licensing.

**Risks**
- "CompTIA" and "Security+" are trademarks; Packt uses ® marks.
- Strong brand authors are in place.
- This would be our first IT title, so a new persona and toolchain.

**Seasonality:** Jan New-Year career change, plus the V8 GA on Nov 17. The window for an indie is about now to Feb 2027.

### 3.4 Medicare 2027 — searches "Medicare 2027 guide", "Medicare guide 2026", "Medicare turning 65"

| ASIN | Title (short) | Publisher | Pub date | BSR | Reviews | PB price |
|---|---|---|---|---|---|---|
| [B0F2Z29LHK](https://www.amazon.com/dp/B0F2Z29LHK) | Medicare Mama's Guide to Medicare & Social Security | Sylvia Gordon JD (self) | Apr 9 2025 | **7,097** | 596 | $21.11 |
| [1394267967](https://www.amazon.com/dp/1394267967) | Medicare For Dummies | Wiley | Sep 24 2024 | 18,920 | 257 | $16.38 |
| [B0FTWS4GRT](https://www.amazon.com/dp/B0FTWS4GRT) | Medicare & Social Security Blueprint | Eleanor Davis (indie) | Oct 4 2025 | **20,179** | 74 | $21.97 |
| [B0H2JRYVBP](https://www.amazon.com/dp/B0H2JRYVBP) | The Medicare and Social Security Bible | Marshall Ellison (indie) | May 21 2026 | **32,666** | 47 | $21.97 |
| [B0H89NJM5K](https://www.amazon.com/dp/B0H89NJM5K) | Medicare 2027 Handbook for Beginners | indie | Jul 9 2026 | 86,758 | — | $12.99 |
| [B0GHFG5WB3](https://www.amazon.com/dp/B0GHFG5WB3) | Medicare 2026 for Beginners | indie | Jan 17 2026 | 98,308 | 11 | $18.90 |
| [B0H96QH51Y](https://www.amazon.com/dp/B0H96QH51Y) | Medicare 2027 For Beginners | indie | Jul 16 2026 | 105,583 | — | $12.99 |
| [B0H9FW28D5](https://www.amazon.com/dp/B0H9FW28D5) | Medicare & Social Security: Turning 65 | Christine Ames LLC | Jul 18 2026 | 115,683 | 19 | $19.99 |
| [B0HLVYP849](https://www.amazon.com/dp/B0HLVYP849) | Medicare 2027 Guide for Beginners | indie | Oct 3 2026 | 417,475 | — | $14.99 |

**Facts**
- CMS has not yet published the 2027 Part B premium or deductible. The Trustees projection is $209.50 premium and $292 deductible. The 2027 Part D deductible ($700) is final [REPORT, [Kiplinger](https://www.kiplinger.com/retirement/medicare/medicare-2027-how-much-premiums-are-set-to-rise), [ustax.tools](https://ustax.tools/medicare-costs-2027/)].
- About 11,200 people a day turn 65 in 2026 [REPORT].

**Risks**
- Advice-like content.
- Annual staleness.
- A flood of generic "for Beginners" clones (AIMM-scrutiny optics given our account posture).
- The $13–22 price conflicts with our pricing rule.

**Window:** after CMS publishes the 2027 figures (Nov), launch Dec–Jan for turning-65 buyers, then AEP Oct 2027.

### 3.5 CMSRN — search "CMSRN exam prep"

| ASIN | Title (short) | Publisher | Pub date | BSR | Reviews | PB price |
|---|---|---|---|---|---|---|
| [B0FCCWN9ZQ](https://www.amazon.com/dp/B0FCCWN9ZQ) | Med Surg Certification Exam Prep | Tara Ellsworth (indie) | Jun 5 2025 | **30,998** | 509 | $37.97 |
| [B0GKFPQ5CR](https://www.amazon.com/dp/B0GKFPQ5CR) | CMSRN Exam Prep: All-in-One | Clinical Prep Academy | Jan 29 2026 | **47,068** | 78 | $29.99 |
| [B0HJT2XHLK](https://www.amazon.com/dp/B0HJT2XHLK) | CMSRN Exam Prep | Evan Marston (indie) | Sep 14 2026 | 134,311 | 42 | $29.90 |
| [1637754647](https://www.amazon.com/dp/1637754647) | Med Surg Certification Review Book | TPB | Apr 5 2021 | 136,336 | 343 | $40.54 |
| [B0HMHN13R6](https://www.amazon.com/dp/B0HMHN13R6) | CMSRN Exam Prep | Caldren Voss (indie) | Oct 6 2026 | 143,503 | 47 | $29.90 |

**Facts**
- 4,845 takers in 2025 [REPORT, from the prior memo citing scienceinsights].
- AMSN/MSNCB still cite the 2023 blueprint; the job task analysis runs at least every 5 years [REPORT, [AMSN](https://amsn.org/Certification/TESTING-CMSRN)].
- An RN SME is required.

### 3.6 Alternatives and rejects (searches as named)

| Shelf | Top rows: BSR (pub date, publisher) | Volume |
|---|---|---|
| Series 65 | 43,455 (Sep 2025, NS); 100,433 (**Oct 7 2026, indie, $39.99, 23 reviews**); 763,949 (Aug 2025, indie); Kaplan no BSR | not published [REPORT] |
| Series 66 | 228,401 (Oct 10 2026, indie, $32.99) | — |
| Series 7 | 29,942 (Dummies, Jun 2025, $19.99); 185,144 Mometrix; 254,979 indie | — |
| Series 63 | 162,042 (Mometrix 2013); 337,534 (Sep 2026, indie) | — |
| CMA (AAMA) | Kaplan 27,294; Mometrix 91,931; TPB 100,390; Newstone 148,233; "2027–2028 new outline" indie 232,520 (Sep 7 2026) | new outline Jul 2027 [DATA, [AAMA](https://www.aama-ntl.org/certification/prepare)] |
| NHA CET (EKG) | 125,219 Mometrix; 174,473 indie (Jun 2026) | 19,241 exams [DATA, NHA] |
| ExCPT | 131,217 indie (Aug 2025); 151,071 Mometrix | 16,519 exams [DATA, NHA] |
| NHA CPT (our shelf) | 42,429 Clinical Prep (Jan 2026); **45,166 Clinical Bridge (Aug 3 2026, 38 reviews)**; 142,599 Newstone; **ours: no BSR** | 57,457 exams [DATA, NHA] |
| Life & Health | 153,803 (Jan 2026, indie, 94pp); 175,367 (Mar 2026) | state-specific |
| CNA | 34,960 Mometrix ($37.99); 69,186 indie ($19.99, Dec 2025); 78,078 indie (Jun 2026) | — |
| NCLEX-PN | Saunders 11,913; MS Publications 73,886; Kaplan 84,380 | brand wall |

The CPT row matters: an indie that launched Aug 3 2026 already sits at #45k with 38 reviews. That is direct proof that a new entrant in our exact NHA format can rank within ~3 months, and it suggests our book's zero-BSR problem is about launch execution [INFER].

---

## 4. Royalty and revenue assumptions [INFER]
- **Paperback royalty:** 60% × list price − print cost. Our observed figures are SIE $34.99 → $14.42 (B&W) and Phlebotomy $34.99 color → $10.27. **Print CCMA in B&W.**
- **Sales by rank, all formats combined (rough industry rule of thumb):** #30k ≈ 4–6/day; #60k ≈ 2–3/day; #100k ≈ 1/day; #200k ≈ 0.3/day.
- **Revenue ranges** assume about 60% paperback and 40% Kindle ($12.99 → ~$8.7), with our book reaching the median of the 2026 indie entrants on each shelf, which requires the §0 launch plan.

## 5. Next actions (for user approval)
1. Approve **CCMA** as the next build. Decide the price ($29.99 vs $32.99; this breaks the ≥$40 flagship rule) and the SME reviewer.
2. Build gate: re-check nhanow.com for any CCMA version or job-analysis notice (the NHA CPT precedent is Jan 2026).
3. Write a launch plan for CCMA and backfill Phlebotomy: Ads auto+manual on "nha ccma", "ccma study guide", etc., plus an early-reader review push.
4. Queue NMLS (or Series 65) next. Queue CMA (AAMA, July 2027 outline) for a May 2027 launch. Revisit Security+ V8 in Feb 2027.
