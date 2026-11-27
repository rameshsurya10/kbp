# Exam lane allocation (EA3-2026; anchors dealt 2026-11-25 after Ch2-Ch13 passed their gates)

Three practice exams x four domains = **12 lanes**, 300 items. Each lane is ONE domain of
ONE exam, numbered in its final range (`qa/domain_mix.py` SECTION_RANGE: d1 Q1-31, d2 Q32-60,
d3 Q61-84, d4 Q85-100) and saved as `drafts/examN-dK.md`. Because Part 3's 33 outline codes
are spread thinly over 113 teaching anchors, the 12 lanes are drafted by **7 code-group writers**
(§1): each writer drafts its code group for ALL THREE exams, so the writer who keys a fact in
Exam 1 is the same writer who must keep Exams 2 and 3 off it. Each writer saves one part file per
exam (`drafts/parts/examN-dK-GX.md`); the controller concatenates the parts of a lane, in number
order, into `drafts/examN-dK.md` and runs the lane gates on it.

## 1. Lanes and code-group writers

| Lane | File | Questions | Domain | Items | Parts (writer: questions) |
|---|---|---|---|---|---|
| E1-d1 / E2-d1 / E3-d1 | `drafts/exam{1,2,3}-d1.md` | Q1-31 | d1 Practices and Procedures | 31 | G1: Q1-16 · G2: Q17-31 |
| E1-d2 / E2-d2 / E3-d2 | `drafts/exam{1,2,3}-d2.md` | Q32-60 | d2 Representation before the IRS | 29 | G3: Q32-44 · G4: Q45-60 |
| E1-d3 / E2-d3 / E3-d3 | `drafts/exam{1,2,3}-d3.md` | Q61-84 | d3 Specific Areas of Representation | 24 | G5: Q61-71 · G6: Q72-84 |
| E1-d4 / E2-d4 / E3-d4 | `drafts/exam{1,2,3}-d4.md` | Q85-100 | d4 Filing Process | 16 | G7: Q85-100 |

| Writer | Domain | Codes | Questions (every exam) | Items per exam | Formats per exam (direct / incomplete / except) | Name pool (first-name initial) |
|---|---|---|---|---|---|---|
| G1 | d1 | 1.1-1.4 | Q1-16 | 16 | 10 / 4 / 2 | A-C |
| G2 | d1 | 1.5-1.9 | Q17-31 | 15 | 8 / 4 / 3 | D-F |
| G3 | d2 | 2.1-2.4 | Q32-44 | 13 | 8 / 3 / 2 | G-I |
| G4 | d2 | 2.5-2.9 | Q45-60 | 16 | 10 / 4 / 2 | J-L |
| G5 | d3 | 3.1-3.4 | Q61-71 | 11 | 6 / 3 / 2 | M-O |
| G6 | d3 | 3.5-3.9 | Q72-84 | 13 | 8 / 3 / 2 | P-R |
| G7 | d4 | 4.1-4.6 | Q85-100 | 16 | 10 / 4 / 2 | S-W |

Lane totals: d1 31 → 18 / 8 / 5; d2 29 → 18 / 7 / 4; d3 24 → 14 / 6 / 4; d4 16 → 10 / 4 / 2
(60 / 25 / 15 percent by largest remainder).

Names: roles first ("your client", "the responsible officer", "a two-partner firm"). A person's
first name starts with the writer's pool letters, surname distinctive; never a name that appears
in `manuscript/`, ITEM-FORMAT's reserved example, or Parts 1 and 2 (`../Book-01-Part1-Individuals/
manuscript-publish`, `../Book-02-Part2-Businesses/manuscript-publish`); grep all three before using
one. No name is reused across the three exams.

## 2. Outline-code quotas (same in all three exams)

PSI publishes no weights inside a domain, so the quotas are the chapter allocation per code
(the TAG counts in Ch2-Ch13) scaled to the lane by largest remainder. **All 33 codes are tested in
every exam.**

| Domain | Code quotas per exam | Lane total |
|---|---|---|
| d1 | 1.1 4 · 1.2 4 · 1.3 5 · 1.4 3 · 1.5 3 · 1.6 4 · 1.7 3 · 1.8 2 · 1.9 3 | 31 |
| d2 | 2.1 4 · 2.2 3 · 2.3 3 · 2.4 3 · 2.5 3 · 2.6 3 · 2.7 4 · 2.8 3 · 2.9 3 | 29 |
| d3 | 3.1 4 · 3.2 3 · 3.3 2 · 3.4 2 · 3.5 2 · 3.6 2 · 3.7 2 · 3.8 4 · 3.9 3 | 24 |
| d4 | 4.1 2 · 4.2 4 · 4.3 3 · 4.4 3 · 4.5 2 · 4.6 2 | 16 |

## 3. Anchor split (items per anchor per exam)

Each code's 3 x quota items are dealt over its teaching anchors in proportion to the chapter's
items per anchor, every anchor at least once across the three exams. **An item keys a fact taught
under the anchor it names** (`<!-- ANCHOR: ... -->`). Where an anchor appears in more than one
exam, each exam keys a **different fact** from it (the code-group writer picks the facts and lists
them in each part file's drafting-notes comment, so the split is auditable). §4 overrides any
choice. A fact a writer does not own may appear in a stem as given information or as the idea
behind a wrong option, but never as the key.

### G1 (d1, codes 1.1-1.4, Q1-16)

| Code | Exam 1 | Exam 2 | Exam 3 |
|---|---|---|---|
| 1.1 | `ch02-who-may-practice` 2 · `ch02-what-is-practice` 1 · `ch02-afsp` 1 | `ch02-who-may-practice` 1 · `ch02-what-is-practice` 1 · `ch02-afsp` 1 · `ch02-limited-practice` 1 | `ch02-who-may-practice` 1 · `ch02-what-is-practice` 1 · `ch02-afsp` 1 · `ch02-limited-practice` 1 |
| 1.2 | `ch02-continuing-education` 2 · `ch02-becoming-ea` 1 · `ch02-renewal` 1 | `ch02-continuing-education` 1 · `ch02-becoming-ea` 1 · `ch02-renewal` 1 · `ch02-ptin` 1 | `ch02-continuing-education` 1 · `ch02-becoming-ea` 1 · `ch02-renewal` 1 · `ch02-ptin` 1 |
| 1.3 | `ch03-information-to-irs` 1 · `ch03-client-omission` 1 · `ch03-client-records` 1 · `ch03-due-diligence` 1 · `ch03-prompt-disposition` 1 | `ch03-information-to-irs` 1 · `ch03-client-omission` 1 · `ch03-client-records` 1 · `ch03-due-diligence` 1 · `ch03-refund-checks` 1 | `ch03-information-to-irs` 1 · `ch03-client-omission` 1 · `ch03-client-records` 1 · `ch03-prompt-disposition` 1 · `ch03-refund-checks` 1 |
| 1.4 | `ch03-disbarred-assistance` 1 · `ch03-former-employees` 1 · `ch03-supervision` 1 | `ch03-disbarred-assistance` 1 · `ch03-conflicts` 1 · `ch03-supervision` 1 | `ch03-former-employees` 1 · `ch03-conflicts` 1 · `ch03-notaries` 1 |

### G2 (d1, codes 1.5-1.9, Q17-31)

| Code | Exam 1 | Exam 2 | Exam 3 |
|---|---|---|---|
| 1.5 | `ch04-contingent-fees` 2 · `ch04-advertising` 1 | `ch04-contingent-fees` 1 · `ch04-advertising` 1 · `ch04-fee-information` 1 | `ch04-contingent-fees` 1 · `ch04-advertising` 1 · `ch04-fee-information` 1 |
| 1.6 | `ch04-return-positions` 2 · `ch04-best-practices-competence` 1 · `ch04-penalty-advice-reliance` 1 | `ch04-return-positions` 1 · `ch04-best-practices-competence` 1 · `ch04-penalty-advice-reliance` 1 · `ch04-written-advice` 1 | `ch04-return-positions` 1 · `ch04-best-practices-competence` 1 · `ch04-penalty-advice-reliance` 1 · `ch04-written-advice` 1 |
| 1.7 | `ch05-opr-sanctions` 1 · `ch05-disreputable-conduct` 1 · `ch05-opr-proceedings` 1 | `ch05-opr-sanctions` 1 · `ch05-disreputable-conduct` 1 · `ch05-expedited-suspension` 1 | `ch05-opr-sanctions` 1 · `ch05-opr-proceedings` 1 · `ch05-frivolous` 1 |
| 1.8 | `ch05-fraud` 1 · `ch05-accuracy-penalty` 1 | `ch05-fraud` 1 · `ch05-accuracy-penalty` 1 | `ch05-fraud` 1 · `ch05-aiding-abetting` 1 |
| 1.9 | `ch05-understatement-penalties` 1 · `ch05-preparer-penalty-procedure` 1 · `ch05-due-diligence-6695g` 1 | `ch05-understatement-penalties` 1 · `ch05-preparer-duties-6695` 1 · `ch05-due-diligence-6695g` 1 | `ch05-preparer-penalty-procedure` 1 · `ch05-preparer-duties-6695` 1 · `ch05-disclosure-injunctions` 1 |

### G3 (d2, codes 2.1-2.4, Q32-44)

| Code | Exam 1 | Exam 2 | Exam 3 |
|---|---|---|---|
| 2.1 | `ch06-poa-basics` 2 · `ch06-signing-returns` 1 · `ch06-durable-nonirs` 1 | `ch06-poa-basics` 1 · `ch06-signing-returns` 2 · `ch06-durable-nonirs` 1 | `ch06-poa-basics` 1 · `ch06-signing-returns` 1 · `ch06-durable-nonirs` 2 |
| 2.2 | `ch06-form-2848` 1 · `ch06-2848-vs-8821` 1 · `ch06-caf` 1 | `ch06-form-2848` 1 · `ch06-2848-vs-8821` 1 · `ch06-revoke-withdraw` 1 | `ch06-form-2848` 1 · `ch06-caf` 1 · `ch06-revoke-withdraw` 1 |
| 2.3 | `ch06-privacy-consent` 2 · `ch06-conference-practice` 1 | `ch06-privacy-consent` 2 · `ch06-conference-practice` 1 | `ch06-privacy-consent` 2 · `ch06-conference-practice` 1 |
| 2.4 | `ch07-intake` 2 · `ch07-conflicts` 1 | `ch07-intake` 1 · `ch07-conflicts` 1 · `ch07-criminal-exposure` 1 | `ch07-intake` 1 · `ch07-conflicts` 1 · `ch07-criminal-exposure` 1 |

### G4 (d2, codes 2.5-2.9, Q45-60)

| Code | Exam 1 | Exam 2 | Exam 3 |
|---|---|---|---|
| 2.5 | `ch07-ability-to-pay` 2 · `ch07-assets-equity` 1 | `ch07-ability-to-pay` 2 · `ch07-bankruptcy` 1 | `ch07-ability-to-pay` 1 · `ch07-assets-equity` 1 · `ch07-bankruptcy` 1 |
| 2.6 | `ch07-legal-authority` 2 · `ch07-documentation` 1 | `ch07-legal-authority` 2 · `ch07-documentation` 1 | `ch07-legal-authority` 2 · `ch07-documentation` 1 |
| 2.7 | `ch08-assessment-statute` 1 · `ch08-consents` 1 · `ch08-collection-statute` 1 · `ch08-timely-filing` 1 | `ch08-assessment-statute` 1 · `ch08-consents` 1 · `ch08-refund-statute` 1 · `ch08-timely-filing` 1 | `ch08-assessment-statute` 1 · `ch08-collection-statute` 1 · `ch08-refund-statute` 1 · `ch08-post-filing-notices` 1 |
| 2.8 | `ch08-avoidance-evasion` 2 · `ch08-third-party-contacts` 1 | `ch08-avoidance-evasion` 1 · `ch08-third-party-contacts` 1 · `ch08-foia` 1 | `ch08-avoidance-evasion` 1 · `ch08-third-party-contacts` 1 · `ch08-foia` 1 |
| 2.9 | `ch08-tas` 1 · `ch08-identity-theft` 1 · `ch08-courts` 1 | `ch08-tas` 1 · `ch08-identity-theft` 1 · `ch08-courts` 1 | `ch08-tas` 1 · `ch08-identity-theft` 1 · `ch08-courts` 1 |

### G5 (d3, codes 3.1-3.4, Q61-71)

| Code | Exam 1 | Exam 2 | Exam 3 |
|---|---|---|---|
| 3.1 | `ch09-installment` 2 · `ch09-oic` 2 | `ch09-installment` 2 · `ch09-oic` 1 · `ch09-cnc` 1 | `ch09-installment` 2 · `ch09-oic` 1 · `ch09-cnc` 1 |
| 3.2 | `ch09-notices` 1 · `ch09-lien` 1 · `ch09-summons` 1 | `ch09-notices` 1 · `ch09-levy` 1 · `ch09-csed` 1 | `ch09-lien` 1 · `ch09-levy` 1 · `ch09-passport` 1 |
| 3.3 | `ch09-cdp` 2 | `ch09-cdp` 1 · `ch09-cap` 1 | `ch09-cdp` 1 · `ch09-cap` 1 |
| 3.4 | `ch10-tfrp` 2 | `ch10-tfrp` 2 | `ch10-tfrp` 2 |

### G6 (d3, codes 3.5-3.9, Q72-84)

| Code | Exam 1 | Exam 2 | Exam 3 |
|---|---|---|---|
| 3.5 | `ch10-adjustments` 1 · `ch10-audit-recon` 1 | `ch10-adjustments` 1 · `ch10-decedent` 1 | `ch10-audit-recon` 1 · `ch10-decedent` 1 |
| 3.6 | `ch10-refund-claims` 2 | `ch10-refund-claims` 2 | `ch10-refund-claims` 2 |
| 3.7 | `ch10-penalty-relief` 2 | `ch10-penalty-relief` 1 · `ch10-interest` 1 | `ch10-penalty-relief` 1 · `ch10-interest` 1 |
| 3.8 | `ch11-interviews` 1 · `ch11-authority` 1 · `ch11-exam-process` 1 · `ch11-rar` 1 | `ch11-interviews` 1 · `ch11-authority` 1 · `ch11-burden` 1 · `ch11-rar` 1 | `ch11-interviews` 1 · `ch11-exam-process` 1 · `ch11-burden` 1 · `ch11-cp2000` 1 |
| 3.9 | `ch11-appeals` 3 | `ch11-appeals` 2 · `ch11-90-day` 1 | `ch11-appeals` 2 · `ch11-90-day` 1 |

### G7 (d4, codes 4.1-4.6, Q85-100)

| Code | Exam 1 | Exam 2 | Exam 3 |
|---|---|---|---|
| 4.1 | `ch12-software-review` 2 | `ch12-software-review` 1 · `ch12-miscalculations` 1 | `ch12-software-review` 1 · `ch12-miscalculations` 1 |
| 4.2 | `ch12-taxpayer-records` 1 · `ch12-preparer-records` 1 · `ch12-safeguards-rule` 1 · `ch12-data-theft` 1 | `ch12-taxpayer-records` 1 · `ch12-preparer-records` 1 · `ch12-safeguards-rule` 1 · `ch12-disclosure-limits` 1 | `ch12-taxpayer-records` 1 · `ch12-preparer-records` 1 · `ch12-data-theft` 1 · `ch12-disclosure-limits` 1 |
| 4.3 | `ch13-application-efin` 1 · `ch13-efin-protection` 1 · `ch13-efile-mandate` 1 | `ch13-application-efin` 1 · `ch13-efin-protection` 1 · `ch13-efile-mandate` 1 | `ch13-application-efin` 1 · `ch13-efin-protection` 1 · `ch13-provider-roles` 1 |
| 4.4 | `ch13-ero-duties` 2 · `ch13-advertising` 1 | `ch13-ero-duties` 1 · `ch13-advertising` 1 · `ch13-refunds-products` 1 | `ch13-ero-duties` 1 · `ch13-advertising` 1 · `ch13-refunds-products` 1 |
| 4.5 | `ch13-infractions` 2 | `ch13-infractions` 1 · `ch13-admin-review` 1 | `ch13-infractions` 1 · `ch13-admin-review` 1 |
| 4.6 | `ch13-signatures` 1 · `ch13-form-8453` 1 | `ch13-signatures` 1 · `ch13-rejects-ip-pin` 1 | `ch13-form-8453` 1 · `ch13-rejects-ip-pin` 1 |

## 4. Fact ownership across chapters (overrides §3)

Several facts are taught in more than one chapter. Only the owner anchor keys them; any other
anchor tests its own angle.

| Fact | Taught in | Owner anchor (writer) | Others key instead |
|---|---|---|---|
| Refund lookback (3 years from filing / 2 years from payment, the amount limit) | ch08, ch10 | `ch08-refund-statute` (G4) | `ch10-refund-claims` (G6): which form, what a claim must contain, where and how it is filed, protective or other claims as taught |
| Collection statute: 10 years from assessment (the basic date) | ch08, ch09 | `ch08-collection-statute` (G4) | `ch09-csed` (G5): what suspends or extends the CSED during collection alternatives as ch09 teaches |
| Math error notices and the abatement request | ch08 (and mentions elsewhere) | `ch08-post-filing-notices` (G4) | — |
| CP2000 / underreporter as a correspondence process | ch08, ch11 | `ch11-cp2000` (G6) | `ch08-post-filing-notices` keys math error only |
| Circular 230 §10.29 conflict rules (informed consent confirmed in writing, retention) | ch03, ch07 | `ch03-conflicts` (G1) | `ch07-conflicts` (G3): applying the conflict to a representation (joint filers, innocent spouse, business partners) |
| §6713 / §7216 disclosure penalties and preparer injunctions | ch05, ch06, ch12, ch13 | `ch05-disclosure-injunctions` (G2) | `ch06-privacy-consent` (G3): the consent itself (form, content, who signs); `ch12-disclosure-limits` (G7): what may be shared inside the firm or with processors as ch12 teaches |
| §6695 per-return amounts ($65, $665) and the §6060 return | ch05, ch12 | `ch05-preparer-duties-6695` / `ch05-due-diligence-6695g` (G2) | `ch12-preparer-records` (G7): retention periods and what must be kept |
| Endorsing or negotiating a client's refund check | ch03, ch05 | `ch03-refund-checks` (G1): the Circular 230 §10.31 rule and what is allowed | `ch05-preparer-duties-6695` (G2) owns the §6695(f) $665 amount |
| Specified-preparer e-file mandate (10 or fewer) and Form 8948 | ch13 | `ch13-efile-mandate` (G7) | — |
| Circular 230 §10.30 advertising | ch04 | `ch04-advertising` (G2) | `ch13-advertising` (G7): Pub 3112 e-file advertising standards only |
| §10.22 diligence as to accuracy | ch03 | `ch03-due-diligence` (G1) | `ch05-due-diligence-6695g` (G2): the §6695(g) credit/HOH due diligence |
| Reasonable cause for the accuracy-related penalty (§6664(c)) | ch05 | `ch05-accuracy-penalty` (G2) | `ch10-penalty-relief` (G6): first-time abate, reasonable cause for filing/paying penalties, AEP only as the cached page states |
| Failure-to-file / failure-to-pay computations (§6651) | ch09, ch10 | `ch10-penalty-relief` or `ch10-interest` (G6) when ch10 teaches the computation | `ch09-*` (G5) do not key §6651 arithmetic |
| Tax Court petition window (90 / 150 days) | ch08, ch11 | `ch11-90-day` (G6) | `ch08-courts` (G4): which court, prepayment, who may represent, small case procedure as ch08 teaches |
| Identity theft affidavit (Form 14039) and IDTVA | ch08, ch13 | `ch08-identity-theft` (G4) | `ch13-rejects-ip-pin` (G7): the IP PIN in e-file rejects |
| Ability to pay: monthly disposable income from Form 433-A and allowances | ch07, ch09 | `ch07-ability-to-pay` (G4) | `ch09-oic` (G5): RCP formula, offer payment terms and fees; `ch09-installment` (G5): plan types, thresholds and fees |
| Innocent spouse relief | ch06, ch07, ch09 | `ch07-conflicts` (G3) only as a conflict fact | no lane keys the section 6015 relief rules themselves |
| Appeals in collection (CDP, CAP) | ch09, ch11 | `ch09-cdp`, `ch09-cap` (G5) | `ch11-appeals` (G6): examination appeals only |
| Appeals small-case threshold ($25,000) | ch11 | not keyed (not a KEY-FACTS row yet) | — |

**Never key a GAP row** (KEY-FACTS-2026-PROCEDURE §8): Form 872 line detail, 2027 CFS, any 2027
interest rate, Circular 230 amendments after the fetch, numbers from old publication revisions,
AEP details beyond the cached page, the §6721 "August 1, 2026" date, 2027-28 exam-window facts.

