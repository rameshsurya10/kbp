# IRS Special Enrollment Examination (SEE), Part 3: Representation, Practices and Procedures — Exam Facts (Gate 0)

Compiled 2026-11-25 for EA3-2026 from the Part 2 Gate 0 file (Book-02-Part2-Businesses/EXAM-FACTS.md, 2026-11-24),
itself from Part 1's (Book-01-Part1-Individuals/EXAM-FACTS.md, researched 2026-11-17). Sections 2–5, 10 and 11 are the
shared exam facts, carried over unchanged except for Part 3 wording; sections 1, 6–9 and 12 are new for Part 3. Every
fact names its source.
Labels: **PRIMARY** = irs.gov, the IRS's exam contractor (PSI), the Federal Register / IRB, or the U.S. Code.
**SECONDARY** = a third party. **UNVERIFIED** = not confirmed from a primary source; hedge it or leave it out.

Chapter 1 and every sentence about format, scoring, logistics, tax-year coverage or volume must trace to a row here.
Cached copies: `refcache/` (PSI bulletin and Rev. Proc. 2025-32 PDFs + `pdftotext -layout` .txt);
writer refcache: `tools/refcache/` (index.json; the 2026 procedure and penalty numbers are in
`tools/refcache/KEY-FACTS-2026-PROCEDURE.md`).

No account was created. Nothing behind a login was opened.

> **Prometric no longer runs the SEE.** Effective **March 1, 2026**, PSI Services LLC develops and administers it (S2, S3).
> Scores are **200–800 with 500 to pass** (S1 p.43, S3). The old Prometric 40–130 / 105 scale is obsolete: never print it.

## 1. Gate 0 verdict (Part 3)

**PASS with conditions** (user decisions 2026-11-25, same as Part 2: Claire Ashby; 800 items; $39.99 / $12.99; TY2026
law and procedure; no SME; publish as soon as built; one-sentence series note naming Parts 1 and 2 as available).

Confirmed from primary sources (S1):
- Part 3 = **SEE3: Representation, Practices and Procedures**, 100 multiple-choice questions (85 scored + 15 unscored), 3.5 h, same rules as every part (section 3)
- Part 3 scored domains (S1 p.17): **Practices and Procedures 26, Representation before the IRS 25, Specific Areas of Representation 20, Filing Process 14** (= 85)
- the full Part 3 content outline (S1 pp.38–42; section 6)
- the current window July 1, 2026 – Feb 28, 2027 tests law through Dec 31, 2025 and tells candidates to ignore "penalty amounts after December 31, 2025" (section 5)

Conditions:
1. **Publish gate is the same as Parts 1 and 2:** the 2027–28 window and its tax-year sentence are not published (section 5).
   The user decided on 2026-11-25 to publish Part 3 as soon as it is built, with the same edition note as Parts 1 and 2.
2. **Outline drift:** re-map chapters against the next bulletin's Part 3 outline at the next refresh.
3. **31 U.S.C. §333** (section 10). Part 3 is the IRS-procedure part, so the risk of implying IRS endorsement is highest here:
   never "IRS-approved", "authorized by the IRS" or "official" about the book (CONVENTIONS section 3).
4. **No SME (user, 2026-11-25):** every rule is checked against the primary sources in `tools/refcache/` (IRC, 31 CFR Part 10,
   Treasury regulations, the IRM, IRS publications, forms and instructions, Rev. Procs), every computed answer (penalties,
   interest, statute dates, CSED arithmetic) is script-checked (qa/answer_check.py, calc_check.py), and anything not final is
   a GAP that is never keyed.
5. **2026 numbers:** read only from FINAL sources; see GAPs in KEY-FACTS-2026-PROCEDURE.md and section 12. Many Part 3 figures
   move during the year (quarterly interest rates, Collection Financial Standards, user fees): each is printed with its
   effective date or period, never as a timeless constant.

## 2. Sources

| ID | Document | URL | Status / cache |
|---|---|---|---|
| S1 | PSI, *Candidate Information Bulletin: IRS Enrolled Agent Special Enrollment Examination*, **REVISED October 9, 2026**, 48 pp. (PDF created 2026-08-28) | https://test-takers.psigov.us/api/content/bulletin/12238 | PRIMARY (IRS contractor; linked from S2/S3), `refcache/PSI-IRS-SEE-CIB-12238.{pdf,txt}` |
| S2 | IRS, "Become an enrolled agent" (last reviewed 05-May-2026) | https://www.irs.gov/tax-professionals/enrolled-agents/become-an-enrolled-agent | PRIMARY |
| S3 | IRS, "Enrolled agents: Frequently asked questions" (last reviewed 26-Oct-2026) | https://www.irs.gov/tax-professionals/enrolled-agents/enrolled-agents-frequently-asked-questions | PRIMARY |
| S4 | IRS, "Enrolled agent news" (last reviewed 29-Sep-2026) | https://www.irs.gov/tax-professionals/enrolled-agent-news | PRIMARY |
| S5 | IRS, "Enrolled agent information for former IRS employees" (06-Sep-2026) | https://www.irs.gov/tax-professionals/enrolled-agents/enrolled-agent-information-for-former-irs-employees | PRIMARY |
| S6 | IRS, "Sample Special Enrollment Examination questions and answers" (17-Mar-2026) | https://www.irs.gov/tax-professionals/enrolled-agents/sample-special-enrollment-examination-questions-and-answers | PRIMARY |
| S7 | **T.D. 10045**, Enrolled Agent SEE user fee (interim final rule, 91 FR 20899; IRB 2026-21, May 18 2026); companion REG-108706-25 | https://www.irs.gov/irb/2026-21_IRB | PRIMARY |
| S8 | IRS, "Tax Professional Management Office federal tax return preparer statistics" (data as of 11/1/2026; page 16-Nov-2026) | https://www.irs.gov/tax-professionals/return-preparer-office-federal-tax-return-preparer-statistics | PRIMARY |
| L1 | **Rev. Proc. 2025-32** (2026 inflation adjustments, reflecting P.L. 119-21; law as of Oct 9, 2025) | https://www.irs.gov/pub/irs-drop/rp-25-32.pdf | PRIMARY, `refcache/rp-25-32.{pdf,txt}` |
| L2 | IRS, "Working Families Tax Cuts: individuals and workers" (IRS's current name for its OBBBA pages; 27-Aug-2026) | https://www.irs.gov/newsroom/one-big-beautiful-bill-provisions-individuals-and-workers | PRIMARY |
| L3 | IRS **Publication 6079 (Rev. 5-2026)**, AFTR Course Outline "For Preparation of 2026 Individual 1040 Tax Returns" (an IRS list of every 2026 change, with OBBBA section numbers) | https://www.irs.gov/pub/irs-pdf/p6079.pdf | PRIMARY, `refcache/p6079.{pdf,txt}` |
| L4 | IRS, IR-2025-111 "401(k) limit increases to $24,500 for 2026, IRA limit increases to $7,500" (Nov 13 2025) | https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500 | PRIMARY (search summary of the page) |
| L5 | Rev. Proc. 2025-19 (2026 HSA/HDHP limits) | https://www.irs.gov/pub/irs-drop/rp-25-19.pdf | PRIMARY (search summary) |
| L6 | IRS FAQs on §§25C/25D/25E/30C/30D/45L/45W/179D under P.L. 119-21 | https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-obbb | PRIMARY (search summary) |
| L7 | IRS, "Child Tax Credit" page; IR-2026-135 (Nov 10 2026, non-itemizer charitable deduction); VITA Link & Learn courseware (SALT $40,400) | https://www.irs.gov/credits-deductions/individuals/child-tax-credit ; https://www.irs.gov/newsroom/irs-reminder-permanent-charitable-contribution-deduction-begins-for-returns-filed-next-year-for-taxpayers-who-do-not-itemize | PRIMARY (search summaries) |
| U1 | 31 U.S.C. §333 (misuse of Treasury names), LII mirror | https://www.law.cornell.edu/uscode/text/31/333 | PRIMARY |
| X1 | Gleim, "Enrolled agent exam pass rate" (table 2020-21 → 2024-25) | https://www.gleim.com/enrolled-agent-review/enrolled-agent-exam-pass-rate/ | SECONDARY (does not cite its source) |
| X2 | Becker, "Is the enrolled agent exam difficult" (same 2024-25 figures, attributed to the IRS's contracted test center) | https://becker.com/blog/ea/is-the-enrolled-agent-exam-difficult | SECONDARY (search summary) |

**Blocked or unusable (recorded, not circumvented):**
- Prometric "Results Reported for Special Enrollment Examinations" PDF (https://www.prometric.com/sites/default/files/ResultsReportedforSpecialEnrollmentExaminations.pdf): **redirect loop** with both curl and WebFetch.
- PSI test-taker portal (https://test-takers.psigov.us/irs): **JavaScript-only**, so no readable content.
- An older irs.gov SEE URL (`/enrolled-agent-special-enrollment-examination`) returns **404**.

## 3. Format, time, delivery (S1, S3)

| Fact | Value | Source |
|---|---|---|
| Parts | Part 1 Individuals (SEE1); Part 2 Businesses (SEE2); Part 3 Representation, Practices and Procedures (SEE3) | S1 p.17, S3 |
| Questions | **100 per part = 85 scored + 15 unscored ("experimental")**, distributed throughout and not identified | S1 pp.17, 29; S3 |
| Time | **3.5 hours** per part; appointment **4 hours** (tutorial + survey + two 10-minute breaks) | S1 pp.8, 17; S3 |
| Breaks | Two optional scheduled 10-minute breaks: after Q1–34 and after Q35–67 (final section Q68–100). Once you acknowledge a section, **you cannot return to it.** If you are not back within 10 minutes, the clock restarts. Test centers allow unscheduled breaks (clock runs); **remote testing allows none** | S1 pp.20–21 |
| Item type | Multiple choice, **4 options, single best answer**. Three formats: direct question; incomplete sentence; "all of the following EXCEPT" | S1 p.28 |
| "Best answer" rule | PSI's example: if the true date (April 16, a holiday shift) is not offered, pick April 15, "the single best answer". Teach this explicitly | S1 p.28 |
| Book/reference | **Closed book**; no notes or devices, including during breaks | S1 p.19 |
| Calculator | **On-screen calculator only**; personal calculators not permitted | S1 p.19 |
| Scratch paper | Test center: paper and pencil provided, collected at the end. **Remote: no paper; electronic whiteboard only** | S1 p.19 |
| Delivery | Computer-based at PSI test centers (more than 550 in the U.S., S4) or **remote online proctoring (candidates physically in the U.S. only)** | S1 p.10, S3, S4 |
| International | No in-person testing abroad; remote-only, and **currently suspended** ("A new start date has not yet been determined") | S1 p.10, S3, S4 |
| Remote rules | PSI Secure Browser; webcam and desktop recorded; one monitor; no phones, watches, calculators or notes; clear water bottle only; military ID not accepted | S1 pp.24–26, App. I; S3 |
| Arrival | Test centers: arrive 30 min early; 30 or more minutes late = no test and the fee is forfeited | S1 pp.12, 19 |

## 4. Registration, fees, scoring, retakes, enrollment

| Fact | Value | Source |
|---|---|---|
| PTIN | **Required to schedule.** Online in about 15 minutes, or Form W-12 on paper (about 6 weeks); renew annually by Dec 31 | S1 p.8; S2 |
| Fee | **$317 per part**, paid by card when scheduling; generally non-refundable and non-transferable | S1 p.12, S3 |
| Fee breakdown | $251 PSI contractor fee (May 2026–Feb 2027; stays $251 through Feb 2029, then $211 for May 2029–Feb 2030) **+ $66 IRS user fee** (cut from $99 by T.D. 10045, effective for registrations on or after **April 20, 2026**). The previous Prometric contractor fee was $168 | S7 |
| Cancel/reschedule | Free with at least 48 h notice; within 48 h the fee is forfeited. Appointments must be booked at least 24 h ahead | S1 pp.8, 12; S3 |
| Order | Parts in any order, on any days | S1 p.8 |
| Attempts | **Up to 4 per part per testing window.** After 4 fails, wait for the next window. Wait 24 h before rescheduling the same part | S1 pp.8, 12, 43; S3 |
| Scale | **Scaled 200–800; passing = 500.** Set by the IRS after a scoring study | S1 p.43; S3 |
| Score report | Pass/fail on screen, plus an e-mailed report. **A pass shows "passing", not a score**, plus diagnostics. A fail shows a scaled score of 200–499 plus diagnostics | S1 pp.42–43; S3 |
| Carryover | A passed part is credited for **3 years from the date passed**. PSI's worked example: Part 1 passed Nov 15 2025 → the remaining parts are due by Nov 15 2028. Domestic parts expiring May 1–Jun 30 2026 got 2 extra months; international candidates get extra time | S1 p.43; S2; S3 |
| Old Prometric scale (40–130, pass 105) | **Obsolete since the PSI transition. Do not print.** Prometric-era figures not re-verified (Prometric PDF blocked) | — |
| Enrollment | **Form 23** within **1 year** of passing the third part; **$140** via Pay.gov; about 60 days (90–120 for former IRS employees). Score reports need not be attached | S1 p.45; S3 |
| Suitability | Tax-compliance check plus a criminal background check (Circular 230 §§10.5(d)(1), 10.51) | S2, S3 |
| Former IRS employees | May be enrolled **without the SEE** (31 CFR 10.4(d), as cached in `tools/refcache/cfr31_10_4.txt`): a minimum of **5 years continuous** IRS employment regularly applying and interpreting the Code and regulations on income, estate, gift, employment or excise taxes ((d)(5)); **or**, as the equivalent, an **aggregate of 10 or more years** in positions applying and interpreting the Code, **at least 3 of them within the 5 years before the date of application** ((d)(7)); application within **3 years of the date of separation** ((d)(4)), on an IRS form (Form 23); the IRS office reports on the applicant's work ((d)(2)). Enrollment may be unlimited or limited to the specialty or IRS unit the former work qualifies the applicant for ((d)(3)). *Corrected 2026-11-25 (finishing step): the earlier summary of S5 ("3 of them within the 5 years before separation") did not match the CFR text; the CFR wins.* | cfr31_10_4 (d); S5 |
| After enrollment | Renew every 3 years; **72 CE hours per cycle, at least 16 per year, including 2 hours of ethics per year**; qualified CE providers (IRS term: "IRS-approved continuing education providers"; never printed as a claim) | S2, S3 |
| Accommodations | Requested via the PSI portal with a form and medical documentation; 3–5 business-day review | S1 p.13 |
| Sample questions | IRS posts sample questions for each part (PDF/HTML), "written based on tax law through December 31, 2025" | S6 |

## 5. Testing windows and tax law covered

| Window | Dates | Law tested | Status |
|---|---|---|---|
| 2025–26 (Prometric) | May 1 2025 – Feb 28 2026 | law through Dec 31 2024 (TY2024) | SECONDARY (HOCK listing "May 1, 2025-February 28, 2026 Testing Cycle"); the TY2024 tie is UNVERIFIED |
| **Current: 2026–27 (PSI's first)** | **July 1, 2026 – Feb 28, 2027** (U.S. only; the usual May 1 start slipped to July 1 with the vendor change) | Code, CFR, forms and publications "**as amended through December 31, 2025**". "Unless otherwise stated, all questions relate to the **calendar year 2025**." Ignore "any legislation, court decisions, or penalty amounts after December 31, 2025" | **PRIMARY** (S1 p.15, S3, S4) |
| **Next: 2027–28** | presumably **May 1, 2027 – Feb 29, 2028** (2028 is a leap year) | presumably law through **Dec 31, 2026 (TY2026)** | **UNVERIFIED.** No IRS or PSI publication as of 2026-11-17. Pattern from S3 ("generally offered May 1 through the end of February"; March–April blackout "while the examination is updated") |

- **Blackout:** no testing in **March and April** each year (S1 p.8, S3).
- **When the next bulletin appears:** under Prometric, the new bulletin was usually posted in early spring, before the May 1 open [SECONDARY/UNVERIFIED, from memory, not re-checked]. PSI's first bulletin PDF was **created Aug 28 2026 and revised Oct 9 2026**, which is *after* that window opened on July 1. So PSI may post the 2027–28 bulletin late. **Do not assume it will exist before April 2027.**
- **2026 precedent:** the IRS moved the window start from May 1 to July 1 in 2026. Another slip in 2027 is possible.

### Edition decision (recommendation)

- **Do not build a TY2025 edition.** The current window has only about 3 months left (it closes Feb 28 2027). Every 2025-law book is now in its last cycle, and HOCK already holds the 2026-27 shelf (S1; HOCK listing).
- **Build the TY2026 edition**, branded by tax year rather than by window dates until those dates are published. For example: "Enrolled Agent Exam Part 3: Representation, Practices and Procedures — for exams testing Tax Year 2026 law (2027–2028 testing window)". Use the window dates only after the IRS/PSI publishes them.
- **Drafting can start now (Dec 2026).** For Part 3 the indexed 2026 amounts (penalties, passport threshold, fee awards) are final in Rev. Proc. 2025-32 and the statutory ones in the Code (KEY-FACTS-2026-PROCEDURE.md). 2026 forms and publications appear as drafts in Oct–Dec and final in Dec–Feb.
- **Earliest sensible publication: about mid-April 2027**, after the 2026 forms and instructions are final.
- **Hard gate before publishing:** confirm three things, in order of preference from the new PSI bulletin, IRS FAQ/news, or IRS sample questions marked "through December 31, 2026":
  1. the 2027–28 window dates
  2. the tax-year sentence
  3. the Part 3 outline
  
  If the bulletin is not out by the target date, publish with tax-year wording only ("tests law through Dec 31, 2026, per the IRS's annual pattern; confirm in the current PSI bulletin"), then update the listing when the bulletin posts.
- **Legislation watch:** any law enacted in 2026 that changes TY2026 rules would land in the TY2026 exam (the test uses law "as amended through Dec 31" of that year). Re-check congress.gov, the Federal Register (Circular 230 amendments) and IRS news in January 2027 for procedure, practice and penalty changes too. The Part 1 sweep (2026-11-17) found no 2026-enacted individual-tax law; no procedure or Circular 230 sweep has been run yet, so treat it as UNVERIFIED (section 12).

## 6. Part 3 content outline (S1 p.17 domain counts; S1 pp.38–42 topic lines)

The book groups PSI's lines into 33 outline codes (PLAN.md section 3; `qa/outline_coverage.py` OUTLINE_TOPICS;
`qa/tests/test_outline_coverage.py` proves every code maps to a line of the cached bulletin in its own domain).
The PSI wording below is for planning only: **it is never printed in the book** (the bulletin is not a government work).
Page = the bulletin's printed page number (the outline heading reads "Special Enrollment Examination: Part 3 / Examination
Content Outline" and starts at the foot of p.38).

| Domain (scored Qs) | PSI topic lines (S1) | Book codes |
|---|---|---|
| **1. Practices and Procedures (26)** | p.38 *Practice before the IRS*: what constitutes practice before the IRS; categories of individuals who may practice and extent of practice privileges | 1.1 |
| | p.38 requirements for enrolled agents; continuing education requirements; enrollment cycle and renewal; PTIN requirements | 1.2 |
| | p.38 information to be furnished to the IRS; omission or error on return, document, or affidavit; due diligence requirements; rules for refund check negotiation; rules for prompt disposition of matters before the IRS; rules for returning a client's records and documents | 1.3 |
| | p.38 rules for employing or accepting assistance from former IRS employees or disbarred/suspended persons; conflict of interest; practitioner supervisory responsibilities | 1.4 |
| | p.38 rules for restrictions on advertising, solicitation and fee information; rules regarding fees (e.g., contingent, unconscionable) | 1.5 |
| | p.38 standards for written advice, covered opinions, tax return positions and preparing returns | 1.6 |
| | p.38 sanctionable acts; incompetence and disreputable conduct; sanctions imposed by the Office of Professional Responsibility; frivolous submissions (returns and documents) | 1.7 |
| | p.39 fraudulent transactions (e.g., badges of fraud); *Rules and penalties*: types of penalties (e.g., negligence, substantial understatement, overvaluation) | 1.8 |
| | p.39 assessment and appeal procedures for preparer penalties; furnishing a copy of a return to a taxpayer; signing returns and furnishing identifying numbers; keeping copies or lists of returns prepared; employees engaged or employed during a return period (e.g., IRC section 6060); preparer due diligence penalties | 1.9 |
| **2. Representation before the IRS (25)** | p.39 *Power of attorney*: purpose of power of attorney; signature authority (e.g., extension of assessment period, closing agreement); authority granted by taxpayer; limitations on signing tax returns on behalf of taxpayer; alternate forms of power of attorney (durable) | 2.1 |
| | p.39 proper completion of power of attorney (Form 2848); distinctions between Form 2848 and tax information authorization (Form 8821); requirements when changing or dropping representatives or withdrawal of representative; purpose of a Centralized Authorization File (CAF) number | 2.2 |
| | p.39 rules for client privacy and consent to disclose; conference and practice requirements (Publication 216) | 2.3 |
| | p.39 *Building the taxpayer's case – preliminary work*: identification of tax issue(s) with supporting details; potential for criminal aspects; competence, expertise, and time to handle issue; conflict of interest in regards to representation; transcripts from IRS (e.g., access to and use of e-services) | 2.4 |
| | pp.39–40 *Taxpayer financial situation*: taxpayer's ability to pay the tax (e.g., installment agreements, offer in compromise, currently not collectible); general financial health (e.g., bankruptcy, lawsuits, garnishments, cash flow, assets, and insolvency); third-party research (e.g., property assessment for taxes, asset values, state and local tax information); discharge of the tax liability in bankruptcy; IRS Collection Financial Standards | 2.5 |
| | p.40 *Supporting documentation*: financial documents and expense records; legal documents; prior and subsequent tax returns; other substantive and contemporaneous documentation (e.g., corporate minutes); business entity supporting documents. *Legal authority and references*: Code and income tax regulations; revenue rulings and revenue procedures; case law; IRS forms, instructions, and publications; private letter ruling; Internal Revenue Manual; authoritative versus non-authoritative source material; tax treaties | 2.6 |
| | p.40 *Related issues*: statute of limitations; post-filing correspondence (e.g., math error notices, under-reporting notices); deadlines and timeliness requirements | 2.7 |
| | p.40 third-party correspondence (e.g., witness communications, employment records); Freedom of Information Act (FOIA) requests; tax avoidance vs tax evasion; tax return disclosure statements | 2.8 |
| | p.40 Taxpayer Advocate Service (e.g., criteria for requesting assistance); taxpayer identity theft; judicial levels of representation beyond the scope of EA representation | 2.9 |
| **3. Specific Areas of Representation (20)** | pp.40–41 *Representing a taxpayer in the collection process*: extension of time to pay (e.g., Form 1127); installment agreements; offer in compromise; currently not collectible (e.g., reasons and reactivation) | 3.1 |
| | p.41 collection notice and Notice of Federal Tax Lien; levy and seizure of taxpayer's property; IRS collection summons (e.g., purposes); collections statute of limitations; passport revocation | 3.2 |
| | pp.40–41 collection appeals program (e.g., denial of installment agreements, discharge applications); collection appeals and due process (e.g., lien, levy, and Form 12153) | 3.3 |
| | p.41 trust fund recovery penalty | 3.4 |
| | p.41 adjustments to the taxpayer's account (e.g., abatements and refund offsets); requesting an audit reconsideration (e.g., documents and forms); representing a decedent | 3.5 |
| | p.41 amended returns and claims for refund (e.g., Form 1040X, Form 843, effect on statute of limitations) | 3.6 |
| | p.41 *Penalties and/or interest abatement*: penalties subject to abatement; basis for having penalties abated or refunded; basis for having interest abated or refunded; interest recalculation; procedures for requesting abatement | 3.7 |
| | p.41 *Representing a taxpayer in audits/examinations*: IRS authority to investigate; limited practitioner privilege (e.g., IRC section 7525); verification and substantiation of entries on the return; IRS authority to fix time and place of investigation; steps in the process (e.g., initial meeting, submission of IRS requested information); interpretation and analysis of revenue agent report (RAR) (e.g., 30-day letter); interpretation and analysis of CP-2000 notice and correspondence audits; explanations of taxpayer options (e.g., agree or appeal); taxpayer's burden of proof | 3.8 |
| | p.41 *Representing a taxpayer before appeals*: right to appeal Revenue Agent findings; request for appeals consideration (e.g., preparation, elements contained); enrolled agent appearance at appeals conference; settlement function of the appeals process; issuance of 90-day letter | 3.9 |
| **4. Filing Process (14)** | p.42 *Accuracy*: reliance on software (e.g., review of results); miscalculations and recognition of duplicate entries | 4.1 |
| | p.42 *Record maintenance*: length of time to retain returns and records; data security (e.g., electronic, systems, paper) | 4.2 |
| | p.42 *Electronic filing*: application process to be an e-file provider (e.g., e-services, EFIN); e-file mandate and exceptions (Form 8948) | 4.3 |
| | p.42 advertising standards; definition and responsibilities of an ERO | 4.4 |
| | p.42 levels of infractions; compliance requirements to continue in program; EFIN revocation appeal process | 4.5 |
| | p.42 e-file authorization and supporting documentation (e.g., Form 8879 and Form 8453); rejected returns and resolution (e.g., client notification, IP PIN) | 4.6 |

**Practice-exam blueprint:** 100-item practice exams = the 85 scored weights scaled to 100: **d1 31 / d2 29 / d3 24 / d4 16**
(26/85 = 30.59, 25/85 = 29.41, 20/85 = 23.53, 14/85 = 16.47; largest-remainder rounding: the floors 30/29/23/16 sum to 98
and the two largest remainders, d1 .59 and d3 .53, take the last two), printed in domain order (Q1–31, Q32–60, Q61–84,
Q85–100). Practice only; never converted to the 200–800 scale. The same rounding splits the 500 chapter items
153 / 147 / 118 / 82 (`qa/tests/test_domain_mix.py` proves both).

**Overlap with Parts 1 and 2 (S1 pp.29–38):** penalties (failure to file and pay, accuracy-related, information-return and
trust-fund penalties), the statute of limitations on refunds, recordkeeping and preparer due diligence touch Parts 1 and 2's
outlines too. Part 3 teaches them from the representation and procedure side; no Part 1 or Part 2 item or sentence is reused
(qa/run_all.sh runs cross_dupe --also and source_overlap --ref against BOTH siblings).

## 7. Law and procedure content for TY2026

All 2026 procedure, practice and penalty figures live in `tools/refcache/KEY-FACTS-2026-PROCEDURE.md`, each read from a cached
FINAL source and marked FINAL / STATUTORY / GAP. Main sources: the Internal Revenue Code (procedure and administration
sections), 31 CFR Part 10 (Circular 230, current eCFR text via LII), Treasury regulations (26 CFR 1.6694 to 1.6695, 301.7216,
601.501 to 601.509), Rev. Proc. 2025-32 (2026 penalty amounts and other indexed figures), IRS publications (1, 5, 216, 556, 594,
947, 971, 1345, 1660, 3112, 4557 ...), forms and instructions (2848, 8821, 656-B, 433-A, 433-F, 12153, 843, 911 ...), and the
Internal Revenue Manual (procedure, not law: the IRM states IRS practice and is cited as such). Writers never key a GAP value.

Circular 230 note: the cached text is the current 31 CFR Part 10 as served by LII (eCFR) on the fetch date, plus the IRS's
printed edition (Pub 230, Rev. 6-2014). Any amendment adopted before the publish date is checked in the Federal Register
sweep (section 12).

## 8. Market and volume

| Fact | Value | Source |
|---|---|---|
| SEE parts taken per year | FY2022 27,313; FY2023 29,797; FY2024 29,584; projected average 28,898/yr | S7 (T.D. 10045) — PRIMARY |
| Part 3 share | Prometric reported SEE1 test-takers number "nearly twice" those for SEE2 or SEE3, so Part 3 is roughly a quarter of attempts (about 7,000/yr) | SECONDARY (Part 1 Gate 0 note); the ≈7k figure is [INFER] |
| Pass rates, Part 3 | Not re-checked for this file (the Part 2 table came from X1/X2). If ever used: **SECONDARY** only; never presented as IRS statistics, never printed as a target | — |

## 9. Free primary sources for Part 3 (cached in `tools/refcache/`, see index.json and PLAN.md section 6)

| Source | Use |
|---|---|
| Internal Revenue Code (LII mirror): §§6001, 6011, 6015, 6020, 6060, 6061, 6065, 6072, 6081, 6103, 6107, 6109, 6151, 6159, 6161, 6201–6213, 6303, 6306, 6320–6343, 6401, 6402, 6404, 6501–6532, 6601, 6611, 6621, 6651, 6654, 6662–6676, 6694–6702, 6713, 7121–7123, 7201–7216, 7345, 7407, 7430, 7452, 7463, 7491, 7502, 7503, 7508A, 7521, 7525, 7602–7609, 7623, 7701, 7803, 7811 | the statute |
| 31 U.S.C. §330; 5 U.S.C. §552 (FOIA); 11 U.S.C. §§507, 523 | practice authority; FOIA; bankruptcy priority and discharge of taxes |
| 31 CFR Part 10 (Circular 230), every section, plus Pub 230 (Rev. 6-2014) | practice before the IRS, duties, sanctions, OPR procedure |
| 26 CFR 1.6012-1, 1.6109-2, 301.6011-7, 1.6107-1, 1.6060-1, 1.6694-1 to -4, 1.6695-1, -2, 301.7701-15, 301.7216-1 to -3, 301.6103(c)-1, 1.6662-3, -4, 1.6664-4, 301.6159-1, 301.7122-1, 301.6320-1, 301.6330-1, 301.6402-2, 301.6404-2, 301.6651-1, 1.6001-1, 601.501–601.509; 16 CFR 314.4 (FTC Safeguards Rule) | regulations |
| Rev. Proc. 2025-32; Rev. Proc. 2014-42 (AFSP); Rev. Proc. 2012-18 (ex parte) | 2026 amounts; limited practice rights; Appeals independence |
| Pubs 1, 5, 216, 556, 594, 783, 908, 947, 971, 1035, 1345, 1546, 1660, 3112, 3498, 3498-A, 4557, 5027, 5708 | topic depth (edition recorded per file; an older edition explains unchanged rules only) |
| Forms and instructions 2848, 8821, 56, 656-B, 433-A, 433-F, 9465, 1127, 12153, 9423, 12203, 843, 1040-X, 1310, 872, 911, 14039, 8857, 8275, 8948, 8879, 8453, 8867, 23, 8554 | form mechanics |
| IRM 1.2.1, 3.42.10, 4.10.4, 4.10.7, 4.10.8, 4.13.1, 5.1.12, 5.1.19, 5.6.1, 5.7.3, 5.7.4, 5.8.1, 5.8.4, 5.9.1, 5.11.1, 5.12.1, 5.14.1, 5.15.1, 5.16.1, 5.19.1, 8.6.1, 8.7.1, 8.22.4, 8.24.1, 13.1.7, 20.1.1, 20.2.7, 21.3.7, 21.5.3, 25.6.1, 25.23.1, 25.25.1 | IRS procedure (cited as IRS practice, not law) |
| irs.gov pages: EA, PTIN, AFSP, e-file provider, e-Services, Collection Financial Standards (5 pages), passport, quarterly interest rates, first-time abate, reasonable cause, payment plans, offer in compromise, IP PIN, Taxpayer Bill of Rights, FOIA | current program detail with the page's own date |

## 10. Naming, trademarks, and the 31 U.S.C. §333 rule

- **31 U.S.C. §333** (U1) bars using the names of Treasury "subdivisions" (this covers the **Internal Revenue Service / IRS**) and their abbreviations, plus Treasury symbols and emblems or imitations of them, "in connection with … any advertisement, solicitation, business activity, or product" **in a manner that could reasonably be read as conveying the false impression** that it is approved, endorsed, sponsored or authorized by Treasury.
- §333(b): the violation is judged **"without regard to any use of a disclaimer"**. A disclaimer alone is not a defense.
- Penalties: civil up to $5,000 per use; criminal for knowing violations.
- **Book rules:**
  - No IRS logo, eagle or seal.
  - No Treasury-style emblems.
  - No government-look trade dress (IRS blue plus a seal-like roundel).
  - No "official", "IRS-approved" or "authorized".
  - Do not lead the title with "IRS"; lead with "Enrolled Agent (EA) Exam".
  - Use "IRS" and "Special Enrollment Examination (SEE)" in the subtitle and description **descriptively**, to identify the exam.
  - Competitors routinely put "IRS" in titles [SECONDARY]. That does not make it safe for an account under elevated scrutiny, so keep it out of the leading words.
- "Enrolled Agent" is a regulatory status (Circular 230). Use it descriptively. Never imply the author is an EA unless true.
- "PSI" and "Prometric" are companies (marks not checked). Mention PSI only as the exam administrator and Prometric only historically. No logos.
- PSI states that "the IRS takes examination security … seriously" and that candidates sign an **NDA** (S1 pp.11, 19). So **never solicit, use or claim "recalled" or "actual" exam questions.**

**Draft disclaimer (copyright page + description):**
> This book is an independent study aid. It is not affiliated with, prepared by, sponsored by, or endorsed by the Internal Revenue Service, the U.S. Department of the Treasury, PSI Services LLC, or Prometric. "Enrolled Agent" and "Special Enrollment Examination (SEE)" are used only to identify the examination. The book contains no actual examination questions; all practice questions are original. Tax law is stated as of December 31, 2026 (tax year 2026); exam policies, fees and testing windows change, so confirm them in the current PSI Candidate Information Bulletin and at irs.gov before scheduling. This book is not tax or legal advice.

## 11. Competitor note

| Publisher | Product | Current edition / tax year | Source |
|---|---|---|---|
| HOCK International (ex-PassKey) | Part 1/2/3 print guides (Part 3 guides from the same publishers) | "**July 1, 2026 – February 28, 2027 Testing Cycle**" (TY2025); listed at $67.89 in one search; $34.97 in our 11-13 scan (#39,747, May 27 2026) | SECONDARY (search); docs/next-book-research-2026-11-13.md [DATA] |
| Apex Test Prep | all-parts book | May 15 2026 (#55,139, 163 ratings, $36.60); presumably TY2025 | 11-13 memo [DATA] |
| Indies | various; one Jan 5 2026 (#117,571, $36.80); a "2026–2027" visual guide at $34.97; Arun Kumar Singh "1000+ MCQs" (Pothi) | mostly TY2025 | 11-13 memo; SECONDARY |
| Gleim | EA Review course plus test bank / digital book (NATP member benefit) | site still shows **2025** EA Review editions; Gleim says the 2026 cycle includes OBBBA provisions for TY2025 | SECONDARY |
| Fast Forward Academy, Surgent, Lambers, Becker | online courses (no trade print book seen on page 1) | not determined | SECONDARY (course roundups only) |

**Read:** every incumbent print book is TY2025 and dies on Feb 28 2027. Nobody can have a verified TY2026 / 2027–28 book before the forms are final, so **the TY2026 slot opens for everyone in spring 2027.** The race is being on the shelf by early May 2027.

## 12. Open items / gaps

1. **2027–28 window dates and tax-year sentence**: not published (publish gate, section 5; user chose to publish when built).
2. **2027–28 Part 3 outline**: may change; re-diff against section 6.
3. **2026 GAPs**: see the GAP rows in `tools/refcache/KEY-FACTS-2026-PROCEDURE.md` (figures not in a cached FINAL source, and the
   refcache fetch GAP rows in index.json).
4. **Moving figures**: quarterly interest rates, Collection Financial Standards (revised each spring), IRS user fees
   (installment agreements, OIC application fee, PTIN, enrollment) and e-file program details change during the year;
   print each with its effective period and re-read at the Jan–Feb 2027 refresh.
5. **Circular 230 and procedure legislation sweep**: not run yet. Check the Federal Register (31 CFR Part 10 amendments),
   congress.gov (Title 26 subtitle F changes) and IRS news in Jan 2027 and again at upload.
6. **Part 3 pass rates and volume**: SECONDARY / INFER only (section 8).
7. US spelling throughout; grep the built PDF.
