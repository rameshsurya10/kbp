# NHA Certified Clinical Medical Assistant (CCMA) — Exam Facts (Gate 0)

Researched 2026-10-28. Every fact below names its source.
Labels: **PRIMARY** = a document published by NHA or its owner, Assessment
Technologies Institute (ATI), or a USPTO record. **SECONDARY** = a third party.
**UNVERIFIED** = not confirmed from a primary source; the book must hedge it or
leave it out.

Chapter 1 and every sentence about scoring or logistics must trace to a row here.
Cached copies: `tools/refcache/` (line 1 = URL + fetch date; rows in `index.json`).

## 1. Gate 0 verdict

**PASS.** The exam version, item counts, time, domain and subdomain weights,
every task statement, the scaled passing score, eligibility, delivery options,
fee, retake policy, renewal and trademark status are all confirmed from primary
sources fetched 2026-10-28. **No new CCMA version is announced** (NHA's news
center was read back to 2023; the only announced refresh is the CET exam, Winter
2027/2028). The open items are minor and are listed in section 10. None of them
changes the book's architecture.

## 2. Primary sources used

| ID | Document | URL | How read / cache |
|---|---|---|---|
| S1 | NHA, "Test Plan for the CCMA Exam" — "150 Scored Items/30 Pretest Items", "Exam Time: 3 hours", "Based on The Results of a Job Analysis Completed in 2022" (PDF title "CCMA 2022 Test Plan - FINAL external", created 2022-05-06, 15 pp.) | https://www.nhanow.com/docs/default-source/test-plans/nha_ccma_test_plan_2022.pdf | curl + pdftotext 2026-10-28. Book folder: `CCMA_Test_Plan_2026-10-28.txt`; cache `tools/refcache/_reference_only/nha_ccma_test_plan_2022.txt` (reference only, never transcribed) |
| S2 | NHA Candidate Handbook, 43 pp., "Copyright ©2026 Assessment Technologies Institute, L.L.C. … Updated 10/05/2026" | https://www.nhanow.com/docs/default-source/test-plans/candidate_handbook.pdf?sfvrsn=523d64d7_39 (linked from S3) | curl + pdftotext 2026-10-28; `tools/refcache/nha_candidate_handbook_2026_10.txt` |
| S3 | NHA CCMA certification page | https://www.nhanow.com/certifications/clinical-medical-assistant | curl 2026-10-28; `tools/refcache/nha_ccma_page.txt`. Its "CCMA Test Plan — Download Free Plan" links S1. |
| S4 | NHA News Center, "Now Available: CCMA 3.0 Certification Exam & Study Materials" (posted May 2023) | https://info.nhanow.com/mediacenter/coming-soon-new-ccma-certification-exam-study-materials | curl 2026-10-28; `tools/refcache/nha_news_ccma_3_0.txt` |
| S5 | NHA News Center, "Updated CET Certification Exam & Study Materials Coming in 2027/28" (posted Sep 2026) — evidence of NHA's refresh cadence | https://info.nhanow.com/mediacenter/updated-cet-certification-exam-study-materials-coming | curl 2026-10-28; `tools/refcache/nha_news_cet_update_2027.txt` |
| S6 | NHA Store, shop listing page 3 | https://store.nhanow.com/shop.html?page=3 | Rendered in a browser 2026-10-28 (JS page) |
| S7 | NHA, "2024 Pass Rates for NHA Examinations" | https://www.nhanow.com/docs/default-source/annual-pass-rates/nha-annual-pass-rates.pdf | curl 2026-10-28; `tools/refcache/nha_annual_pass_rates.txt` |
| S8 | USPTO Trademark Search (tmsearch.uspto.gov) result records for "CCMA", "CERTIFIED CLINICAL MEDICAL ASSISTANT", "NATIONAL HEALTHCAREER ASSOCIATION" | https://tmsearch.uspto.gov/ | Queried 2026-10-28 in a browser. TSDR status pages returned HTTP 429 on 2026-10-28; Reg. 4707613 details are from the Phlebotomy Book 1 TSDR read of 2026-10-08 (Phlebotomy EXAM-FACTS S7). |
| S9 | NHA News Center listing, pages 1–6 (all CCMA/exam-update posts) | https://info.nhanow.com/mediacenter | curl 2026-10-28 (new-version check) |

## 3. Exam version

| Fact | Value | Source |
|---|---|---|
| Current exam version | **CCMA 3.0**, launched **January 10, 2024** ("the new CCMA exam will be available January 10, 2024, with minimal impact to exam topics and content areas") | PRIMARY S4 |
| Basis | Job analysis completed in **2022**; this is the plan NHA links as the current "CCMA Test Plan" on 2026-10-28 | PRIMARY S1 (title page), S3 (link) |
| Matching NHA prep | New CCMA study materials released August 10, 2023 | PRIMARY S4 |
| Transition rule (history) | A candidate who failed within 30 days before a launch must retest on the new exam | PRIMARY S4 (same wording in S5 for CET) |
| Newer version announced? | **None.** No newer CCMA test plan is linked from S3; NHA's news center (S9, pages 1–6, back to 2023) has no CCMA update after S4. The only announced refresh is **CET**: study materials Fall 2027, exam Winter 2027/2028 (S5). NHA refreshed CPT January 7, 2026 (Phlebotomy EXAM-FACTS). | PRIMARY S3, S5, S9 |
| Third-party claims of a "2026 CCMA refresh" | Found only on spam/prep pages; no NHA source. **Do not print.** | SECONDARY (rejected) |

Book wording: "the CCMA exam version introduced January 10, 2024 (test plan based on NHA's 2022 job analysis)". Do NOT print "CCMA 3.0" as a product name in marketing; in Ch1 it may be mentioned once as NHA's own label.

**Re-check gate:** before upload (target Jan 5–12, 2027) and at each reprint, re-read S3 and the news center for a new CCMA test plan. If one is announced, stop and re-plan (a CET-style "coming in" post gives about a year's notice).

## 4. Format, time, scoring

| Fact | Value | Source |
|---|---|---|
| Items | **150 scored + 30 pretest = 180** | PRIMARY S1 ("150 Scored Items/30 Pretest Items") |
| Time | **3 hours** | PRIMARY S1 ("Exam Time: 3 hours") |
| Pretest items | Unmarked and unscored ("You are not aware which questions are scored … the pretest questions do not affect your score") | PRIMARY S2, "Time Limits and Number of Questions for Exams" |
| Item type | "All NHA exams are multiple choice exams, administered under proctored testing conditions." Computer-based. | PRIMARY S2, "Testing Format" |
| Options per item | Not stated | **UNVERIFIED**; the book uses 4 options (A–D) as house style and must not claim this matches the exam |
| Scoring | Scaled. "Scaled scores range from **200 to 500** and require that you meet a scaled passing score of **390** or higher" | PRIMARY S2, "How an NHA exam is scored"; S7 ("390/500") |
| What 390 means | Form-equated scaled score, NOT a percentage. **Never convert 390 to a percent.** | PRIMARY S2 |
| Cut-score method | Modified Angoff | PRIMARY S2, "About Cut Scores" |
| Score report | Pass/fail plus per-domain band: Above / Near / Below the passing standard; "N/A" for a content area with 5 or fewer questions | PRIMARY S2, "Score Reports" |
| When results arrive | At the institution: preliminary report immediately. At PSI (center or LRP): within 48 hours. S3 adds: NHA posts online CCMA results to the account "within two days of scoring". | PRIMARY S2, S3 |
| Calculator | A built-in exam calculator may be used as needed; personal calculators and the computer's own calculator are prohibited | PRIMARY S2, "Security at Authorized Locations and Test Sites" |
| Scratch materials | Institution: 2 sheets of scratch paper + writing instrument (returned). PSI center: whiteboard, marker, eraser (returned). LRP: digital whiteboard. | PRIMARY S2, same section |
| ID | Current government-issued photo ID | PRIMARY S2 |
| National pass rate (2024) | 78,681 CCMA exams administered in 2024; **81.38%** passing; 233,190 active CCMA certifications (Dec 31, 2024) | PRIMARY S7. **Print rule:** Ch1 may cite it once, dated and attributed ("NHA reported…for 2024"). Never in the title, subtitle, cover, listing or any claim about this book. |

## 5. Content domains (PRIMARY S1)

| Code | Domain / subdomain | Scored items | % of 150 |
|---|---|---|---|
| d1 | 1. Foundational Knowledge and Basic Science | 15 | 10.0 |
| d2 | 2. Anatomy and Physiology | 8 | 5.3 |
| | 3. Clinical Patient Care (sum of 3A–3F) | **84** | 56.0 |
| d3a | 3A. Patient Intake and Vitals | 14 | 9.3 |
| d3b | 3B. General Patient Care | 28 | 18.7 |
| d3c | 3C. Infection Control and Safety | 15 | 10.0 |
| d3d | 3D. Point of Care Testing and Laboratory Procedures | 9 | 6.0 |
| d3e | 3E. Phlebotomy | 12 | 8.0 |
| d3f | 3F. EKG and Cardiovascular Testing | 6 | 4.0 |
| d4 | 4. Patient Care Coordination and Education | 12 | 8.0 |
| d5 | 5. Administrative Assisting | 12 | 8.0 |
| d6 | 6. Communication and Customer Service | 12 | 8.0 |
| d7 | 7. Medical Law and Ethics | 7 | 4.7 |
| | **Total** | **150** | 100 |

Check: 15 + 8 + (14+28+15+9+12+6) + 12 + 12 + 12 + 7 = 150. ✔ The 12 codes are the
`TAG` domain codes (CONVENTIONS §10); `qa/domain_mix.py` enforces them.

## 6. Task statements (codes for `OUTLINE:`; paraphrased, never print)

Domain 1 has no task statements: its knowledge areas are lettered A–E. The book
uses **1A–1E** as their outline codes. Domains 2–7 use NHA's task codes. 127 codes
in all (the list `qa/outline_coverage.py` holds). Knowledge statements k1–k222
are summarized per chapter in PLAN.md.

- **1A** health care systems and settings (MA scope, provider credentials, licensure vs certification, delivery and payment models, telehealth) (k1–k8) · **1B** medical terminology, TJC "Do Not Use" list, word building, directional terms (k9–k13) · **1C** basic pharmacology: classes, schedules, side vs adverse effects, measurements and dosage math, forms, look-alike/sound-alike, routes, pharmacokinetics, rights, storage/disposal, FDA and drug references (k14–k24) · **1D** nutrition (k25–k28) · **1E** psychology: development, mental health signs, stressors, disability, defense mechanisms, grief (k29–k34)
- **2A** body structures and organ systems (k35–k38) · **2B** pathophysiology and disease processes (k39–k42)
- **3A1–3A7** safety in the clinical setting; identify patient; clinical intake and purpose of visit; measure vital signs; convert vital-sign measurements; anthropometrics; identify/document/report abnormal signs (k43–k58)
- **3B1–3B21** prep exam room; sterile field; prep patient and educate; assist with general and specialty exams; nonparenteral meds; parenteral (non-IV) meds; injection logs; staple/suture removal; ear/eye irrigation; first aid and wound care; emergencies; minor and traumatic injury; surgical interventions; discharge instructions; e-prescriptions and refills (phone/fax/email); DME; documentation; EMR/EHR basics; EMR/EHR updates (quality measures, alerts); CPOE; telehealth screenings (k59–k91)
- **3C1–3C9** standard/universal precautions; infectious-disease regulations; PPE donning/doffing; hand hygiene; disinfection/sanitization; sterilization; aseptic technique; OSHA biohazard disposal; post-exposure (k92–k110)
- **3D1–3D9** nonblood specimens; CLIA-waived testing; recognize/report lab values; match and label specimen; process/handle/transport; vision and hearing; allergy testing; spirometry/PFT; testing errors (k111–k121)
- **3E1–3E15** prep patient; verify order; select supplies; site accessibility by age/condition; prep site; order of draw; venipuncture; capillary puncture; post-procedure care; handle samples; process specimens; match and label; out-of-range results; prep for reference lab; distribute results (k122–k146)
- **3F1–3F7** prep for EKG/ambulatory monitoring; leads and electrode placement; perform EKG; recognize abnormal/emergent rhythms vs artifact; assist ambulatory monitoring (stress, Holter, event); transmit results; equipment function and storage (k147–k157)
- **4A–4J** pre-visit record review; preventive documentation; screening timelines; community resources; coordination for continuity; patient compliance; team-based care (PCMH, ACO); transitions of care; telehealth education; communicable-disease education (k158–k169)
- **5A–5V** scheduling; appointment type; urgency triage; flow sheets/superbill; insurance eligibility; check-in/out; confirm codes; prior authorization; billing documentation; compliance of documentation; charge reconciliation; billing; denials and appeals; records management; mail and faxes; referrals; call follow-up; data entry; safety evaluations; inventory; patient portals; telehealth tech support (k170–k192)
- **6A–6M** cultural diversity; stereotypes and bias; adapt communication by audience; special considerations (pediatric, geriatric, sensory, cognitive); by visit type; clarify and relay; telephone with HIPAA; written/business correspondence; difficult service situations; conflict and complaints; crucial conversations; teamwork; professionalism (k193–k213)
- **7A–7G** legal/regulatory compliance; consent; codes of ethics; advance directives; privacy/confidentiality; reportable violations; unbiased care (k214–k222)

**Copyright rule:** the test plan is © ATI/NHA. The book may name the 7 domains,
6 subdomains and their item counts (facts). It must not reproduce the task or
knowledge lists verbatim or near-verbatim. Chapter organization is the book's own.

## 7. Eligibility (PRIMARY S2 pp. 6–8; S3)

1. **Step 1:** high school diploma or equivalent (GED or state-recognized equivalency) — or scheduled to earn one within 18 months (Provisional Certification, below).
2. **Step 2:** one pathway.
   - **Pathway 1, Training, within the past 5 years:** (a) training program from an accredited or state-recognized institution or provider; (b) DOL-registered apprenticeship; (c) U.S. military medical services training; (d) Employer Training Program route (coursework done; 180 days to finish on-the-job training before a certificate number issues); (e) Pre-Externship route (coursework done; 90 days to finish the externship).
   - **Pathway 2, Work experience:** 1 year of supervised work in the last 3 years, OR 2 years in the last 5 years, in the field. **California residents (CCMA, Pathway 2):** at least 2 years of medical-assistant work in the 5 years immediately before the exam date.
3. **Step 3:** CCMA has **no** program-specific procedure count (Step 3 applies only to CPT and CET).

**Provisional Certification:** for a candidate scheduled to graduate from high school/GED: may test and receive it up to **18 months** before graduation; it expires **18 months after the exam date** (S2 pp.9–10, "Provisional Certification"); cannot be renewed or reinstated; must be converted after graduating. **Conflict:** S2 "Recertification" says provisional certifications are "valid for only one (1) year". The book prints the 18-month rule from the dedicated section only if needed and otherwise says "see NHA's handbook for the provisional-certification time limit". (Same conflict was logged for CPT.)

## 8. Fee, delivery, retakes, renewal

| Fact | Value | Source |
|---|---|---|
| Exam fee (individual, NHA store list price) | **$169** (listed as "Certified Medical Assistant (CCMA) Exam Application $169") | PRIMARY S6, rendered 2026-10-28. The handbook says only that fees are on the website. **Book wording:** "$169 at NHA's store as of October 2026; check nhanow.com, since fees change and schools may bundle a different price." |
| NHA prep price points (context only, never printed) | Practice tests from $54; study guide from $74; bundle from $99 | PRIMARY S6 |
| Delivery | "at your school, a PSI testing center near you, or through live remote proctoring" | PRIMARY S3; S2 (PSI in person; LRP — "NHA may engage several LRP providers, including PSI … the LRP provider will be selected for you") |
| Retakes | After a fail, wait **30 days**. **3 attempts**, at least 30 days apart. After a third failure, wait **1 year** before each further attempt. Full fee for every retake. | PRIMARY S2, "Retaking the Exam" |
| Renewal | Valid **2 years**; **10 CE credits** per 2-year cycle (2 hours = 1 credit); one-month grace period; reinstatement within 1 year of expiry needs **15 CE credits** + fees | PRIMARY S2, "Recertification", "Reinstatement"; S3 |
| California CCMA holders who train other MAs | **60 CE hours every 5 years** | PRIMARY S2 |
| Recert fee | "$8 per month" (marketing line on S3) | PRIMARY S3. Print "see nhanow.com", not the figure. |
| Accreditation | NHA certification programs accredited by **NCCA** | PRIMARY S2 cover page; S3 |

## 9. Trademark and credential naming

- **NATIONAL HEALTHCAREER ASSOCIATION: REGISTERED.** Serial 86347494, US Reg. **4707613**, LIVE/REGISTERED, owner **Assessment Technologies Institute, L.L.C.**, classes 041 and 042 (PRIMARY S8 search 2026-10-28; registration detail and Jul 13, 2024 renewal from the 2026-10-08 TSDR read). ATI's composite "NHA NATIONAL HEALTHCAREER ASSOCIATION" (85012401) and an earlier word mark (85012400) are DEAD/CANCELLED.
- **"NHA" alone:** no live ATI registration (Phlebotomy check 2026-10-08). **Rule:** treat NHA as NHA's name; **never print "NHA®".**
- **"CCMA": NOT registered.** ATI's application, Serial **86711009** (IC 016/041, "a certification examination…"), is **DEAD/ABANDONED**. Other "CCMA" filings (Center for Case Management 75525344; National Contract Management Association 90461576; ALTA conference marks) are dead and unrelated (PRIMARY S8). **Rule: never print "CCMA®"**; spell out "Certified Clinical Medical Assistant (CCMA)" on first use in front matter and Ch1.
- **"CERTIFIED CLINICAL MEDICAL ASSISTANT": NOT registered.** NHA's application, Serial 78261450, is DEAD/ABANDONED (S8).
- **"CERTIFIED MEDICAL ASSISTANT" IS A LIVE REGISTERED MARK of the American Association of Medical Assistants** (Serial 75943006, LIVE/REGISTERED, US class B, medical assistant services) (S8). **Rules:**
  - Never call the CCMA a "Certified Medical Assistant" or "CMA" (NHA's own store page mislabels it; do not copy that).
  - Never use "CMA" or "Certified Medical Assistant" in the title, subtitle, keywords, categories or cover.
  - If the book mentions the AAMA's credential at all (e.g., Ch1 "other MA credentials"), name it once, nominatively, as "the CMA (AAMA)", with no claim that this book prepares for it.
- **Disclaimer (verbatim, for the copyright page, Ch1 and back cover):**

> National Healthcareer Association® is a registered trademark of Assessment Technologies Institute, L.L.C. The names NHA and Certified Clinical Medical Assistant (CCMA) are used only to identify the certification exam this book helps you prepare for. This book is independent and is not affiliated with, sponsored by, or endorsed by the National Healthcareer Association or Assessment Technologies Institute, L.L.C.

## 10. UNVERIFIED / open (the book must not state these as fact)

- Number of answer options per item (4 is house style only).
- Item types other than single-best-answer multiple choice (S2 says only "multiple choice").
- Any percent-correct equivalent of 390. **Never state one.**
- Exact NHA-required order-of-draw wording (CLSI GP41 is proprietary and not read; same approach as the CPT book: teach the commonly published sequence, verified against free sources, and attribute it to CLSI).
- Provisional Certification validity (18 months vs one year; S2 conflicts).
- Whether a school's bundled fee differs from $169 (school-specific).
- How the 30 pretest items are distributed across domains (not published).
- Time per item is NOT a published fact; "about 1 minute per item (180 items in 180 minutes)" is arithmetic and may be printed as such.
