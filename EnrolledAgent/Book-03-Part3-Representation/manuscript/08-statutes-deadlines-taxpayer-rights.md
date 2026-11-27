# Chapter 8: Statutes of Limitations, Deadlines, Notices and Taxpayer Rights

<!-- drafting-notes: Domain d2, 47 items (2.7 x20 Q1-Q20, 2.8 x13 Q21-Q33, 2.9 x14 Q34-Q47), PLAN.md sections 3-4. Drafted 2026-11-25 per WRITER-BRIEF.md. Sources read in tools/refcache: usc26_6501, usc26_6502, usc26_6503, usc26_6511, usc26_6513, usc26_6532, usc26_7502, usc26_7503, usc26_7508a, usc26_6213 ((a), (b), (g)), irm_25_6_1 (terms), irm_20_2_7 (20.2.7.8.5, notice list), p1035 (Rev. 9-2017: rules only; Form 872 itself is a refcache GAP, so no form-line detail and no number from Pub 1035 is keyed), usc26_7602 ((c)), usc5_552, irs_foia, usc26_7201, i8275 (Rev. 10-2024), usc26_7811, usc26_7803, irm_13_1_7, f911 (Rev. 6-2026), p1546, f14039 (Rev. 2-2026), irs_ip_pin (fetched 2026-11-25), irm_25_23_1, usc26_7452, usc26_7463, irm_4_10_7 (courts). Every date item states the dates it needs and carries a FACT-CHECK row with the python re-computation; no item relies on a weekend or holiday shift except the one that states the weekday. Figure F3 (three statutes on one timeline) placed 2026-11-25 at the end of the refund statute section (figures/SOURCES.md). No fictional names. -->

Deadlines decide more representation cases than arguments do. A strong position filed one day late is worthless; a weak case can end in the client's favor because the IRS ran out of time. This chapter covers the three statutes of limitations every representative tracks, the rules for counting deadlines, the notices that arrive after filing, the rules on third-party contacts and records requests, and the places a client can go when the normal process fails: the Taxpayer Advocate Service and the courts.

These are the rules as Part 3 tests them for tax year 2026. When a real client's dates are close, compute them twice and read the statute.

## The assessment statute (2.7) {#ch08-assessment-statute}

The IRS generally must **assess** a tax within **3 years after the return was filed**, on time or not [VERIFY: usc26_6501 ((a))]. Assessment is the formal recording of the liability; without a timely assessment the IRS cannot collect. The IRS's procedures call the last day the **Assessment Statute Expiration Date (ASED)** [VERIFY: irm_25_6_1 (25.6.1.1.5)].

**Early returns count from the due date.** An early return counts as filed on the due date itself [VERIFY: usc26_6501 ((b)(1))]. Quarterly employment tax returns for a year are treated as filed on April 15 of the next year if filed before then [VERIFY: usc26_6501 ((b)(2))].

**Late returns count from the actual filing date.** The three years run from the day the late return was filed, not from the due date [VERIFY: usc26_6501 ((a))].

**Worked example.** A client's 2024 Form 1040 was due April 15, 2025. He filed it, without an extension, on August 17, 2026. Three years after August 17, 2026 is August 17, 2029, so that is the ASED.

<!-- FACT-CHECK: late return filed August 17, 2026; ASED August 17, 2029 (a Friday) | usc26_6501 (a); python3 -c "import datetime as d; print(d.date(2029,8,17).strftime('%A'))" -->

**Six years for a large omission.** If the taxpayer leaves out of gross income an amount greater than **one-fourth of the gross income shown on the return**, the assessment window stretches to **6 years**; for a return showing $80,000 of gross income, that means an omission of more than 0.25 x 80,000 = 20,000 [VERIFY: usc26_6501 ((e)(1)(A))]. For a business, gross income here means gross receipts before subtracting cost of goods sold [VERIFY: usc26_6501 ((e)(1)(B))]. An omission over $5,000 tied to a specified foreign financial asset also triggers the 6-year period [VERIFY: usc26_6501 ((e)(1)(A))].

**No time limit.** The IRS may assess at any time if [VERIFY: usc26_6501 ((c)(1), (c)(2), (c)(3))]:

- the return was **false or fraudulent** with intent to evade tax;
- there was a **willful attempt** to evade a tax other than income, estate or gift tax; or
- **no return** was filed.

A substitute return the IRS prepares itself under section 6020(b) does **not** start the assessment period [VERIFY: usc26_6501 ((b)(3))]. Only the taxpayer's own return does, which is one reason to file delinquent returns for a client even when the IRS has already assessed.

**Amended returns near the deadline.** If, within the 60 days ending on the ASED, the IRS receives a signed document from the taxpayer showing additional income tax owed, the IRS has at least 60 days after receiving it to assess that additional amount [VERIFY: usc26_6501 ((c)(7))].

## Extending the assessment period by consent (2.7) {#ch08-consents}

When an examination is still open as the ASED approaches, the IRS will usually ask the client to agree to extend it. Section 6501(c)(4) allows this: if, **before the period expires**, both the IRS and the taxpayer consent **in writing** to a later assessment, the tax may be assessed any time before the agreed period ends, and further written extensions may be made before each extended period runs out [VERIFY: usc26_6501 ((c)(4)(A))]. Estate tax cannot be extended this way [VERIFY: usc26_6501 ((c)(4)(A))]. Each time it asks, the IRS must tell the taxpayer that she may **refuse**, or may **limit** the extension to certain issues or to a certain length of time [VERIFY: usc26_6501 ((c)(4)(B))].

Publication 1035, Extending the Tax Assessment Period, explains how the consent works in practice [VERIFY: p1035 (Background)]:

- A **fixed-date** consent extends the period to a specific date. An **open-ended** consent keeps it open until a notice from either side ends it. Pub 1035 names the form for each kind (for example, Form 872 for a fixed-date consent); check the current form before signing.
- A **restricted** consent limits further examination or appeal to specific issues. The IRS generally agrees to one only under conditions Pub 1035 lists, and the IRS prepares the restrictive language [VERIFY: p1035 (Restricted Consents)].
- Your client has three options: sign an unrestricted consent, **negotiate** the length or the issues covered, or **refuse** [VERIFY: p1035 (Your Available Options)]. If the client refuses, the IRS will generally move to assess, for income tax by issuing a notice of deficiency. **No penalty** is charged for refusing to sign [VERIFY: p1035 (Your Available Options)].

Why would a client sign? Extending the statute keeps the case in the examination and gives time to submit documents and to go to Appeals if the client disagrees; the IRS cannot offer an administrative appeal unless enough time remains on the statute [VERIFY: p1035 (Background)].

**The refund side of a consent.** If a consent is signed while the client can still claim a refund, the period to claim a refund does not end until **6 months after** the extended assessment period ends [VERIFY: usc26_6511 ((c)(1))].

## The collection statute (2.7) {#ch08-collection-statute}

Once a tax is assessed on time, the IRS may collect it by levy or court proceeding begun within **10 years after the assessment** [VERIFY: usc26_6502 ((a)(1))]. The IRS's procedures call the end of that period the **Collection Statute Expiration Date (CSED)** [VERIFY: irm_25_6_1 (25.6.1.1.5)]. Each assessment has its own CSED, so one year's balance can contain several.

The clock stops in many situations. Three you should know:

- **Notice of deficiency.** Once a notice of deficiency is mailed, the assessment and collection periods are suspended while the IRS is barred from assessing (the 90-day petition period, or until a Tax Court decision becomes final) **and for 60 days afterward** [VERIFY: usc26_6503 ((a)(1))].
- **Bankruptcy.** The periods are suspended while the bankruptcy bars the IRS from acting, plus 60 days for assessment and 6 months for collection [VERIFY: usc26_6503 ((h))].
- **Absence from the United States.** Collection is suspended while the taxpayer is continuously outside the United States for at least 6 months [VERIFY: usc26_6503 ((c))].

An installment agreement can also extend collection if the taxpayer agreed in writing to a longer collection period when the agreement was made [VERIFY: usc26_6502 ((a)(2))]. Chapter 9 covers collection actions in detail.

## The refund statute (2.7) {#ch08-refund-statute}

A refund claim must be filed by whichever of these comes **later: 3 years after the return was filed, or 2 years after the tax was paid**. If no return was filed, the claim must be filed within 2 years from payment [VERIFY: usc26_6511 ((a))]. The IRS's procedures call the deadline the **Refund Statute Expiration Date (RSED)** [VERIFY: irm_25_6_1 (25.6.1.1.5)].

**How much can be refunded (the lookback).** Meeting the deadline is not enough; the amount is limited too [VERIFY: usc26_6511 ((b)(2))]:

- A claim made **inside the 3-year window** reaches back 3 years from the claim date, **plus any extension of time to file**.
- A claim made **once the 3-year window has closed**, but no more than 2 years after a payment, recovers just the tax paid during the **2 years that precede the claim**.

**When is tax "paid"?** Income tax withheld from wages and estimated tax payments are treated as paid on the return's due date, determined without extensions (April 15 for a calendar-year individual) [VERIFY: usc26_6513 ((b)(1), (b)(2))]. An early-filed return is deemed filed on its due date [VERIFY: usc26_6513 ((a))].

**Worked example.** A client extended her 2023 return and filed it on October 1, 2024, with $6,200 withheld. She files a refund claim on September 20, 2027, within three years of filing. Her lookback is 3 years plus the 6-month extension, reaching back to March 20, 2024. The withholding is treated as paid on April 15, 2024, inside the lookback, so all of it can be refunded if it was overpaid.

<!-- FACT-CHECK: claim September 20, 2027; 3 years + 6 months earlier = March 20, 2024; withholding deemed paid April 15, 2024 falls after it; 3-year claim deadline from October 1, 2024 filing = October 1, 2027 | usc26_6511 (a), (b)(2)(A); usc26_6513 (b)(1); python3 -c "import datetime as d; print(d.date(2024,4,15)>d.date(2024,3,20), d.date(2027,9,20)<d.date(2027,10,1))" -->

**After a disallowance.** If the IRS disallows a claim, the taxpayer may sue for a refund, but not until 6 months after filing the claim (unless the IRS decides sooner), and no later than 2 years after the IRS mails the notice of disallowance [VERIFY: usc26_6532 ((a)(1))].

Figure F3 draws the assessment, refund and collection statutes on a single timeline, counted in years from the filing of a timely return.

![Figure F3. The three statutes of limitations: 3 years to assess (6 for a large omission, no limit for fraud or no return), 3 years from filing or 2 years from payment to claim a refund, and 10 years from assessment to collect.](../figures/src/f03-three-statutes.svg "Figure F3"){width=6.5in}

*Figure: original illustration by the author.*

## Deadlines, mailing and weekends (2.7) {#ch08-timely-filing}

**Timely mailing is timely filing.** A return, claim or payment that arrives after its deadline is treated as delivered on the date of the U.S. Postal Service postmark, if it was mailed on time in a properly addressed, postage-prepaid envelope [VERIFY: usc26_7502 ((a))]. Registered mail is prima facie evidence of delivery, and the registration date is treated as the postmark date [VERIFY: usc26_7502 ((c)(1))]. Private delivery services count only if the IRS has designated the service [VERIFY: usc26_7502 ((f))]. Practical advice: send anything that starts or stops a clock by certified or registered mail, or a designated private service, and keep the receipt.

**Weekends and holidays.** When the last day for an act falls on a Saturday, Sunday or legal holiday, doing the act on the next business day (the next day that is not a weekend day or legal holiday) is on time [VERIFY: usc26_7503]. "Legal holiday" means a District of Columbia legal holiday, plus a statewide holiday where the filing office is located [VERIFY: usc26_7503].

**Disasters.** For taxpayers affected by a federally declared disaster, a significant fire or a terroristic or military action, the IRS may disregard a period of up to 1 year when deciding whether acts such as filing and paying were timely [VERIFY: usc26_7508a ((a))]. Check the IRS's announcement for the specific dates in each case.

**The Tax Court deadline.** A taxpayer has **90 days** after a notice of deficiency is mailed to petition the Tax Court (**150 days** when the notice goes to someone outside the United States) [VERIFY: usc26_6213 ((a))]. Calendar it the day the notice arrives.

## Math error and underreporter notices (2.7) {#ch08-post-filing-notices}

**Math error notices.** The IRS may assess additional tax resulting from a **mathematical or clerical error** without issuing a notice of deficiency [VERIFY: usc26_6213 ((b)(1))]. The term covers arithmetic errors, incorrect use of an IRS table and the other errors listed in the statute [VERIFY: usc26_6213 ((g)(2))]. Because a math error notice is not a notice of deficiency, it gives no right to petition the Tax Court [VERIFY: usc26_6213 ((b)(1))]. Instead, the taxpayer may file a request for abatement **within 60 days after the notice is sent**, and the IRS must then abate the assessment; if it still wants the tax, it must use the normal deficiency procedures [VERIFY: usc26_6213 ((b)(2)(A))]. No levy may be made while the abatement request period is open [VERIFY: usc26_6213 ((b)(2)(B))].

**Underreporter notices.** Third-party documents such as Forms W-2 and 1099 that do not match a return can lead the IRS to question it [VERIFY: p556 (Examination selection criteria)]. For many individual returns, the IRS's Automated Underreporter program raises the mismatch with a CP2000 notice. A CP2000 states the proposed liability and the basis for it [VERIFY: irm_20_2_7 (20.2.7.8.5)]. It is a proposal: the client may agree, or disagree and send documents by the date shown on the notice. If the issue is not resolved, the IRS can issue a notice of deficiency, which opens the 90-day Tax Court window. Chapter 11 covers how to answer one.

### Practice set: statutes of limitations and deadlines (Q1-Q20)

**Q1.** Your client's 2023 Form 1040 was due April 15, 2024. She filed it early, on February 12, 2024. No exception to the general rule applies. When does the period for assessing additional 2023 tax expire?

A. February 12, 2027
B. April 15, 2027
C. February 12, 2030
D. April 15, 2030

<!-- FORMAT: direct -->
<!-- FACT-CHECK: deemed filing date April 15, 2024 plus 3 years = April 15, 2027 (a Thursday) | usc26_6501 (a), (b)(1); python3 -c "import datetime as d; print(d.date(2027,4,15).strftime('%A'))" -->

### Answer key
**Q1: B** — Correct: an early return is treated as filed on its due date, April 15, 2024, and the assessment period runs 3 years from filing, so it closes on April 15, 2027 for this return [VERIFY: usc26_6501 ((a))] [VERIFY: usc26_6501 ((b)(1))]. Why not the others: A counts from the actual filing date, although an early return is treated as filed on the due date; C applies a 6-year period and also counts it from the early filing date; D applies the 6-year period for a large omission that the facts do not show.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-assessment-statute -->

**Q2.** A client's 2024 Form 1040 was due April 15, 2025. He did not request an extension and filed the return on August 17, 2026. No exception to the general rule applies. When does the assessment period expire?

A. April 15, 2028
B. August 17, 2029
C. April 15, 2031
D. August 17, 2032

<!-- FORMAT: direct -->
<!-- FACT-CHECK: late filing August 17, 2026 plus 3 years = August 17, 2029 | usc26_6501 (a); python3 -c "import datetime as d; print(d.date(2029,8,17))" -->

### Answer key
**Q2: B** — Correct: a late return starts its own 3-year clock on the day it is filed, so the August 17, 2026 filing sets an ASED of August 17, 2029 [VERIFY: usc26_6501 ((a))]. Why not the others: A counts from the due date, although a late return's period runs from the date it was filed; C applies a 6-year period measured from the due date; D applies the 6-year period for a large omission that the facts do not show.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-assessment-statute -->

**Q3.** A client's return reported gross income of $96,000. An examiner finds that she left out $26,500 of gross income, with no fraud. Which assessment period applies to that return?

A. 3 years after the return was filed, because no fraud is involved
B. 10 years after the return was filed, because the omission is substantial
C. 6 years after the return was filed
D. No time limit, because income was left off the return

<!-- FORMAT: direct -->

### Answer key
**Q3: C** — Correct: a quarter of 96,000 is 24,000, and the $26,500 omitted is more than that, so the 6-year period applies [VERIFY: usc26_6501 ((e)(1)(A))]. Why not the others: A overlooks the extended period for an omission above the 25 percent threshold; B borrows the length of the collection period; D treats an omission without fraud as if it were a false return.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-assessment-statute -->

**Q4.** The IRS may assess tax at any time, with no period of limitations, in each of the following cases **EXCEPT** when

A. the taxpayer filed a false return with intent to evade tax
B. the taxpayer never filed a return for the year
C. the taxpayer willfully attempted to evade an excise tax
D. the return omitted over 25 percent of stated gross income

<!-- FORMAT: except -->

### Answer key
**Q4: D** — Correct: a large omission extends the assessment period to 6 years, not indefinitely; false or fraudulent returns, willful evasion of other taxes and failure to file leave the period open [VERIFY: usc26_6501 ((e)(1)(A))] [VERIFY: usc26_6501 ((c)(1), (c)(2), (c)(3))]. Why not the others: A overlooks the unlimited period for false or fraudulent returns; B overlooks the unlimited period when no return is filed; C overlooks the unlimited period for willful evasion of taxes other than income, estate and gift tax.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-assessment-statute -->

**Q5.** A client never filed his 2020 return. The IRS prepared a substitute return for him under section 6020(b) and assessed tax. When did the assessment period for 2020 begin to run?

A. When the IRS prepared the substitute return
B. When the 2020 return was originally due
C. When the IRS assessed the tax shown on the substitute return it prepared
D. It has not begun; an IRS-prepared substitute does not start it

<!-- FORMAT: direct -->

### Answer key
**Q5: D** — Correct: a return executed by the IRS under section 6020(b) does not start the period of limitations, and when no return is filed the tax may be assessed at any time [VERIFY: usc26_6501 ((b)(3))] [VERIFY: usc26_6501 ((c)(3))]. Why not the others: A treats the IRS's own return as if it were the taxpayer's filing; B starts the period without any return filed by the taxpayer; C confuses the assessment with the filing that starts the clock.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-assessment-statute -->

**Q6.** The assessment period for a client's return ends April 15, 2027. On March 1, 2027, the IRS receives his signed amended return showing additional income tax owed. By what date must the IRS assess that additional amount?

A. April 15, 2027
B. April 30, 2027
C. June 14, 2027
D. April 15, 2030

<!-- FORMAT: direct -->
<!-- FACT-CHECK: March 1, 2027 is 45 days before April 15, 2027; March 1 + 60 days = April 30, 2027; April 15 + 60 days = June 14, 2027 | usc26_6501 (c)(7); python3 -c "import datetime as d; print((d.date(2027,4,15)-d.date(2027,3,1)).days, d.date(2027,3,1)+d.timedelta(60), d.date(2027,4,15)+d.timedelta(60))" -->

### Answer key
**Q6: B** — Correct: March 1, 2027 falls within the 60 days ending April 15, 2027, so the period for the additional amount does not end before 60 days after receipt, which makes April 30, 2027 the new last day for that amount [VERIFY: usc26_6501 ((c)(7))]. Why not the others: A keeps the original deadline and ignores the 60-day rule for late amended returns; C counts 60 days from the original deadline instead of from receipt; D restarts a full 3-year period after the original deadline.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-assessment-statute -->

**Q7.** The assessment period for a client's return ends April 15, 2027. The client signs a consent to extend it on April 9, 2027, but the IRS does not sign until April 20, 2027. Is the extension effective?

A. Yes, because the taxpayer signed before the period expired
B. Yes, because a consent becomes effective when the IRS receives it
C. No, because consents must be signed at least 30 days before the period ends
D. No, because both signatures had to come before expiration

<!-- FORMAT: direct -->
<!-- FACT-CHECK: IRS signature April 20, 2027 is after the April 15, 2027 expiration | usc26_6501 (c)(4)(A); python3 -c "import datetime as d; print(d.date(2027,4,20)>d.date(2027,4,15))" -->

### Answer key
**Q7: D** — Correct: the statute applies where, before the expiration of the period, both the IRS and the taxpayer have consented in writing, and the IRS's signature came after the April 15, 2027 expiration had passed [VERIFY: usc26_6501 ((c)(4)(A))]. Why not the others: A ignores that the IRS's signature must also come before expiration; B replaces the statute's timing rule with a receipt rule; C invents a 30-day lead time the statute does not contain.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-consents -->

**Q8.** Each time the IRS asks a taxpayer to extend the assessment period, the statute requires it to notify the taxpayer of the right to

A. have the extension reviewed by the Tax Court before signing
B. refuse or limit the extension
C. a reduced penalty in exchange for signing
D. extend the collection period instead of the assessment period

<!-- FORMAT: incomplete -->

### Answer key
**Q8: B** — Correct: every request for a consent must come with notice that the taxpayer may say no, or may agree only for certain issues or a certain length of time [VERIFY: usc26_6501 ((c)(4)(B))]. Why not the others: A invents a court review the statute does not provide; C invents an incentive that the law does not offer; D misstates the choice the notice describes.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-consents -->

**Q9.** Under Publication 1035, what is the difference between a fixed-date consent and an open-ended consent?

A. A fixed-date consent ends on a stated date, and an open-ended consent stays open until a notice from either side ends it
B. A fixed-date consent covers income tax, and an open-ended consent covers estate tax
C. A fixed-date consent limits the issues, and an open-ended consent covers every issue
D. A fixed-date consent is signed by the taxpayer alone, and an open-ended consent by both sides

<!-- FORMAT: direct -->

### Answer key
**Q9: A** — Correct: Pub 1035 describes a fixed-date consent as setting a specific expiration date and an open-ended consent as extending the period until notice from the taxpayer or the IRS ends it [VERIFY: p1035 (Background)] [VERIFY: usc26_6501 ((c)(4)(A))]. Why not the others: B misses that the estate tax cannot be extended by consent at all; C describes a restricted consent, not the difference in duration; D ignores that every consent needs both signatures.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-consents -->

**Q10.** An examiner asks your client to sign a consent extending the assessment period. The client does not want to sign. What happens if she refuses?

A. The IRS will move to assess, and no penalty applies
B. The IRS assesses a penalty for failing to cooperate with the examination
C. The examination is closed with no change because the IRS has run out of time
D. The assessment period is extended automatically by 1 year

<!-- FORMAT: direct -->

### Answer key
**Q10: A** — Correct: if the taxpayer refuses, the IRS will take steps to assess, beginning with a notice of deficiency, and under no circumstances is a penalty charged for not signing the consent [VERIFY: p1035 (Your Available Options)]. Why not the others: B invents a penalty that Pub 1035 says is never charged; C assumes the IRS will let the period lapse instead of acting; D invents an automatic extension the statute does not provide.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-consents -->

**Q11.** A client signed a consent extending the assessment period while she could still file a refund claim. Measured from the end of the extended assessment period, her time to file a refund claim now ends no earlier than

A. 30 days
B. 60 days
C. 90 days
D. 6 months

<!-- FORMAT: incomplete -->

### Answer key
**Q11: D** — Correct: when a consent is made within the refund claim period, the time to claim a refund does not expire before 6 months after the extended assessment period ends [VERIFY: usc26_6511 ((c)(1))]. Why not the others: A shortens the period the statute adds; B borrows the 60-day rule for amended returns near the deadline; C borrows the Tax Court petition period.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-consents -->

**Q12.** The IRS assessed a client's 2024 income tax on June 16, 2026. No event has suspended or extended the collection period. When does the collection statute expire?

A. June 16, 2029
B. June 16, 2032
C. June 16, 2036
D. December 16, 2036

<!-- FORMAT: direct -->
<!-- FACT-CHECK: assessment June 16, 2026 plus 10 years = June 16, 2036 | usc26_6502 (a)(1); python3 -c "import datetime as d; print(d.date(2036,6,16).strftime('%A'))" -->

### Answer key
**Q12: C** — Correct: the IRS may collect by levy or court proceeding begun within 10 years after assessment, and 10 years after June 16, 2026 is June 16, 2036, absent any suspension [VERIFY: usc26_6502 ((a)(1))]. Why not the others: A applies the 3-year assessment period to collection; B applies the 6-year period for large omissions to collection; D adds a 6-month suspension that applies only after a bankruptcy case.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-collection-statute -->

**Q13.** The IRS mails a client a notice of deficiency. She does not petition the Tax Court. For how many days in total is the running of the assessment period suspended as a result of the notice?

A. 60 days
B. 90 days
C. 150 days
D. 240 days

<!-- FORMAT: direct -->

### Answer key
**Q13: C** — Correct: the period is suspended while the IRS is barred from assessing, the 90-day petition period [VERIFY: usc26_6213 ((a))], and for 60 days afterward [VERIFY: usc26_6503 ((a)(1))], so 90 + 60 = 150 days in all. Why not the others: A counts only the extra period that follows the bar on assessment; B counts only the petition period during which assessment is barred; D borrows the 240-day window from the bankruptcy priority rules.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-collection-statute -->

**Q14.** A client extended her 2023 return, filed it on October 1, 2024, and had $6,200 withheld. She files a refund claim on September 20, 2027. Is the withholding within the amount she can recover?

A. No, because the withholding was actually paid during 2023
B. No, because only tax paid within the 2 years before the claim can ever be recovered
C. Yes, because withholding can be refunded at any time
D. Yes, because it is treated as paid on April 15, 2024, inside the lookback

<!-- FORMAT: direct -->
<!-- FACT-CHECK: September 20, 2027 less 3 years and 6 months = March 20, 2024; April 15, 2024 is later | usc26_6511 (b)(2)(A); python3 -c "import datetime as d; print(d.date(2024,4,15)>d.date(2024,3,20))" -->

### Answer key
**Q14: D** — Correct: a claim filed within 3 years of filing recovers tax paid within 3 years plus the extension period before the claim, reaching back to March 20, 2024, and her withholding counts as paid on April 15, 2024, inside that reach [VERIFY: usc26_6511 ((b)(2)(A))] [VERIFY: usc26_6513 ((b)(1))]. Why not the others: A overlooks that withholding counts as paid on the return's due date; B applies the 2-year limit to a claim filed within the 3-year period; C ignores that every claim is subject to a deadline and a lookback.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-refund-statute -->

**Q15.** A client extended her 2024 return and filed it on October 6, 2025. Her only payments were wage withholding. She later realizes she overpaid. By what date must she file a refund claim for 2024?

A. April 15, 2027
B. April 15, 2028
C. October 6, 2028
D. April 6, 2029

<!-- FORMAT: direct -->
<!-- FACT-CHECK: filed October 6, 2025 plus 3 years = October 6, 2028 (a Friday); 2-year date from deemed payment April 15, 2025 = April 15, 2027 is earlier | usc26_6511 (a); usc26_6513 (b)(1); python3 -c "import datetime as d; print(d.date(2028,10,6).strftime('%A'), d.date(2027,4,15)<d.date(2028,10,6))" -->

### Answer key
**Q15: C** — Correct: the claim deadline is the later of 3 years after filing or 2 years after payment, and 3 years after the October 6, 2025 filing is October 6, 2028, a Friday [VERIFY: usc26_6511 ((a))] [VERIFY: usc26_6513 ((b)(1))]. Why not the others: A uses a 2-year period running from the deemed April 15, 2025 payment; B measures 3 years from the original due date instead of from filing; D tacks the 6-month extension onto the 3-year period from filing.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-refund-statute -->

**Q16.** A client timely filed his 2023 return on April 15, 2024, with $4,000 of withholding. On June 1, 2026, he paid an additional $1,500 assessed after an examination. On October 1, 2027, he files a refund claim showing a $3,000 overpayment for 2023. What is the most that can be refunded?

A. $1,500
B. $3,000
C. $4,000
D. $5,500

<!-- FORMAT: direct -->
<!-- FACT-CHECK: 3-year deadline from April 15, 2024 = April 15, 2027, before the October 1, 2027 claim; 2-year window = October 1, 2025 to October 1, 2027 contains June 1, 2026 but not April 15, 2024 | usc26_6511 (a), (b)(2)(B); python3 -c "import datetime as d; print(d.date(2027,4,15)<d.date(2027,10,1), d.date(2025,10,1)<d.date(2026,6,1), d.date(2024,4,15)<d.date(2025,10,1))" -->

### Answer key
**Q16: A** — Correct: the claim came after the 3-year period from filing but within 2 years of the June 1, 2026 payment, so only tax paid in the 2 years before October 1, 2027 counts; of the 4,000 + 1,500 = 5,500 paid, only 5,500 - 4,000 = 1,500 falls in that window [VERIFY: usc26_6511 ((a))] [VERIFY: usc26_6511 ((b)(2)(B))] [VERIFY: usc26_6513 ((b)(1))]. Why not the others: B refunds the full overpayment without applying the 2-year lookback; C refunds withholding treated as paid on April 15, 2024, outside the lookback; D refunds every payment for the year, 4,000 + 1,500 = 5,500, ignoring both limits.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-refund-statute -->

**Q17.** A client mails a refund claim by U.S. mail in a properly addressed, postage-paid envelope postmarked on the last day of the refund period. The IRS receives it four days later. Is the claim timely?

A. No, because a claim is filed only when the IRS receives it
B. Yes, provided it went by registered mail
C. No, because the timely-mailing rule applies to returns but not to refund claims
D. Yes, because the postmark date is treated as the date of delivery

<!-- FORMAT: direct -->

### Answer key
**Q17: D** — Correct: a claim delivered by U.S. mail after the deadline is treated as delivered on the postmark date if the postmark falls within the period and the envelope was properly addressed with postage prepaid [VERIFY: usc26_7502 ((a))]. Why not the others: A ignores the timely-mailing rule for documents that arrive after the deadline; B treats registered mail as required, when it only provides evidence of delivery; C overlooks that the rule covers claims as well as returns.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-timely-filing -->

**Q18.** The last day for a client to file a refund claim falls on a Saturday. The following Monday is not a legal holiday. When must the claim be filed to be timely?

A. By the preceding Friday, because the IRS is closed on the deadline
B. By Saturday, because weekend deadlines are not extended
C. By the following Monday
D. Within 10 days after the Saturday

<!-- FORMAT: direct -->

### Answer key
**Q18: C** — Correct: a deadline that lands on a weekend day or legal holiday rolls forward to the next day that is neither, here the Monday [VERIFY: usc26_7503]. Why not the others: A moves the deadline earlier instead of later; B ignores the statute that moves weekend deadlines forward; D invents a grace period the statute does not contain.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-timely-filing -->

**Q19.** After receiving a math error notice, a taxpayer may request abatement of the resulting assessment, counting from the date the notice is sent, within

A. 30 days
B. 60 days
C. 90 days
D. 120 days

<!-- FORMAT: incomplete -->

### Answer key
**Q19: B** — Correct: a taxpayer may file a request for abatement within 60 days after the math error notice is sent, and the IRS must then abate the assessment [VERIFY: usc26_6213 ((b)(2)(A))]. Why not the others: A shortens the period the statute allows; C borrows the Tax Court petition period that applies to a notice of deficiency; D doubles the period the statute allows.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-post-filing-notices -->

**Q20.** A client received a math error notice increasing her tax. She wants to take the dispute straight to the Tax Court. What should you tell her?

A. She may petition the Tax Court within 90 days of the notice
B. She must first pay the tax and then petition the Tax Court
C. She may petition the Tax Court only if the error involved an IRS table
D. It gives no Tax Court petition right; it is not a deficiency notice

<!-- FORMAT: direct -->

### Answer key
**Q20: D** — Correct: a math error notice is not treated as a notice of deficiency, and the taxpayer has no right to file a Tax Court petition based on it; her remedy is a timely abatement request [VERIFY: usc26_6213 ((b)(1))] [VERIFY: usc26_6213 ((b)(2)(A))]. Why not the others: A treats the math error notice as a notice of deficiency; B mixes up refund litigation with the Tax Court's prepayment forum; C invents a distinction among kinds of math errors.

<!-- TAG: d2 | OUTLINE: 2.7 | TEACH: ch08-post-filing-notices -->

## Third-party contacts (2.8) {#ch08-third-party-contacts}

During an examination or collection case, IRS employees often want to talk to people other than your client: banks, employers, customers, neighbors. Section 7602(c) controls this. An IRS employee may contact a third party about determining or collecting a taxpayer's liability only during a period, **not longer than 1 year**, stated in a notice that tells the taxpayer such contacts are intended, and the notice generally must be given **at least 45 days before** that period begins [VERIFY: usc26_7602 ((c)(1))]. The IRS must periodically give the taxpayer a record of the people it contacted, and must also give it on request [VERIFY: usc26_7602 ((c)(2))].

No advance notice is required [VERIFY: usc26_7602 ((c)(3))]:

- for a contact the taxpayer has agreed to;
- if the IRS determines for good cause that notice would jeopardize collection or may lead to reprisal against any person; or
- for a contact concerning a pending criminal investigation.

Representation tip: if a client wants to limit third-party contacts, the best tool is to provide the information the IRS needs before it goes looking.

## Freedom of Information Act requests (2.8) {#ch08-foia}

FOIA (the Freedom of Information Act, codified at 5 U.S.C. 552) gives any person the right to request federal agency records [VERIFY: irs_foia]. A request must reasonably describe the records and follow the agency's published rules on time, place, fees and procedure [VERIFY: usc5_552 ((a)(3)(A))]. The agency must decide whether to comply within **20 days, not counting Saturdays, Sundays and legal public holidays**, and tell the requester its decision and reasons [VERIFY: usc5_552 ((a)(6)(A)(i))].

FOIA does not reach everything. Records specifically exempted from disclosure by another statute are excluded [VERIFY: usc5_552 ((b)(3))], which is why another taxpayer's return information stays confidential under section 6103 [VERIFY: usc26_6103 ((a))]. Representatives use FOIA to obtain a client's administrative file, such as an examiner's workpapers. But if you are already working with an IRS employee on an open case, the IRS says you can simply ask that employee for information from the file [VERIFY: irs_foia]. A power of attorney for a FOIA request is a specific-use authorization not recorded on the CAF [VERIFY: i2848 (Line 4)].

## Tax avoidance, tax evasion and disclosure statements (2.8) {#ch08-avoidance-evasion}

**Avoidance vs evasion.** Arranging affairs within the law to owe less tax, such as choosing a filing method, timing a sale or claiming every credit the law allows, is **tax avoidance**, and it is lawful. **Tax evasion** is a willful attempt to evade or defeat a tax or its payment, and it is a felony punishable by a fine of up to $100,000 ($500,000 for a corporation), up to 5 years in prison, or both [VERIFY: usc26_7201]. The dividing line is willfulness and deceit: concealing income, keeping false books, or hiding assets from collection. Part 3 expects you to tell the two apart and to know that advising evasion exposes the practitioner as well.

**Disclosure statements.** When a client takes a position that is reasonable but uncertain, disclosure can protect against some penalties. Form 8275, Disclosure Statement, is used by taxpayers and preparers to disclose items or positions not otherwise adequately disclosed on the return, to avoid parts of the accuracy-related penalty and certain preparer penalties [VERIFY: i8275 (Purpose of Form)]. Key rules:

- Adequate disclosure plus a **reasonable basis** generally avoids the **disregard of rules** and **substantial understatement** portions of the accuracy-related penalty for items that are not tax shelter items [VERIFY: i8275 (Accuracy-Related Penalty)].
- Disclosure does **not** avoid the penalty for negligence, for any substantial or gross valuation misstatement, or for other listed kinds of misconduct [VERIFY: i8275 (Purpose of Form)].
- A position **contrary to a regulation** is disclosed on **Form 8275-R**, not Form 8275 [VERIFY: i8275 (Purpose of Form)].
- File the form **with the original return**; carryover and carryback items are disclosed in the year they originate, but recurring items such as depreciation must be disclosed each year [VERIFY: i8275 (How To File)].
- Items from a pass-through entity should be disclosed on the entity's return; if the entity does not, the partner or shareholder can [VERIFY: i8275 (General Instructions)].

A disclosure statement does not make a frivolous position acceptable; it works only for a position with at least a reasonable basis.

### Practice set: third-party contacts, FOIA, avoidance and disclosure (Q21-Q33)

**Q21.** Before contacting third parties about a taxpayer's liability, the IRS generally must give the taxpayer notice of the contact period, measured back from the start of that period, at least

A. 10 days
B. 30 days
C. 45 days
D. 60 days

<!-- FORMAT: incomplete -->

### Answer key
**Q21: C** — Correct: the taxpayer generally must receive the notice 45 days or more before the contact period starts [VERIFY: usc26_7602 ((c)(1))]. Why not the others: A shortens the notice period the statute requires; B uses a common IRS response period instead of the statutory notice period; D adds 15 days the statute does not require.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-third-party-contacts -->

**Q22.** Under section 7602(c), the contact period stated in a third-party contact notice may not be longer than

A. 90 days, after which a new notice is required
B. 6 months, unless the taxpayer agrees in writing to more
C. 1 year, although later notices may cover further periods
D. the remaining assessment period for the year under examination

<!-- FORMAT: incomplete -->

### Answer key
**Q22: C** — Correct: contacts may occur only during a period not greater than 1 year specified in the notice, and later notices may cover further periods that together run past a year [VERIFY: usc26_7602 ((c)(1))]. Why not the others: A invents a 90-day cap the statute does not contain; B invents both the cap and the consent condition; D ties the contact period to a statute it has no connection with.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-third-party-contacts -->

**Q23.** The advance notice requirement for third-party contacts does not apply in each of the following situations **EXCEPT**:

A. the examiner wants to verify bank balances in a civil audit
B. the taxpayer has agreed to the contact
C. the IRS determines for good cause that notice would jeopardize collection
D. the contact concerns a pending criminal investigation

<!-- FORMAT: except -->

### Answer key
**Q23: A** — Correct: a routine civil contact with a bank is exactly the kind of contact the notice rule covers; the exceptions are contacts the taxpayer agreed to, cases where notice would jeopardize collection or invite reprisal, and pending criminal investigations [VERIFY: usc26_7602 ((c)(3))]. Why not the others: B overlooks the exception for contacts the taxpayer agrees to; C overlooks the jeopardy exception; D overlooks the exception for pending criminal investigations.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-third-party-contacts -->

**Q24.** A client in an examination wants to know which third parties the IRS has already contacted about her case. What does the statute provide?

A. The IRS must provide a record of the persons contacted periodically and also when she requests it
B. The IRS need not disclose its contacts until the examination closes
C. She must file a FOIA request to get the list
D. The IRS must disclose its contacts with her employer and no one else

<!-- FORMAT: direct -->

### Answer key
**Q24: A** — Correct: the IRS must periodically provide the taxpayer a record of persons contacted about the determination or collection of the liability, and must also provide it on request [VERIFY: usc26_7602 ((c)(2))]. Why not the others: B ignores the periodic and on-request record the statute requires; C overlooks the direct right to the record under section 7602(c); D narrows the record to one kind of contact.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-third-party-contacts -->

**Q25.** Under the Freedom of Information Act, after receiving a proper request an agency must decide whether to comply, not counting Saturdays, Sundays and legal public holidays, within

A. 10 days
B. 20 days
C. 30 days
D. 60 days

<!-- FORMAT: incomplete -->

### Answer key
**Q25: B** — Correct: the agency has 20 days, weekends and legal public holidays not counted, to decide whether it will comply and to tell the requester [VERIFY: usc5_552 ((a)(6)(A)(i))]. Why not the others: A halves the period the statute allows; C uses a period that counts every calendar day; D borrows the abatement request period for math errors.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-foia -->

**Q26.** A representative files a FOIA request for "all IRS records about my client's neighbor, who referred him to me." Why will the IRS withhold the neighbor's return information?

A. Statutes like section 6103 exempt it from FOIA
B. FOIA requests may be made only by the taxpayer the records concern
C. The request was not made on Form 8821
D. FOIA reaches records created in the last three years and no older

<!-- FORMAT: direct -->

### Answer key
**Q26: A** — Correct: FOIA does not apply to matters specifically exempted from disclosure by statute [VERIFY: usc5_552 ((b)(3))], and returns and return information are confidential under section 6103 [VERIFY: usc26_6103 ((a))]. Why not the others: B misstates FOIA, which lets any person make a request; C confuses an information authorization with a FOIA request; D invents a time limit the statute does not contain.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-foia -->

**Q27.** You are working with a revenue agent on a client's open examination and want a copy of a third-party document in the file. According to the IRS, what is the simplest route?

A. File a FOIA request with the IRS Disclosure Office before asking anyone
B. Subpoena the document through the Tax Court
C. Ask the revenue agent for the information directly
D. File Form 8821 naming yourself to receive the document

<!-- FORMAT: direct -->

### Answer key
**Q27: C** — Correct: the IRS's FOIA page says that when you are already dealing with an IRS employee on an open case, you may ask that employee for material in the file [VERIFY: irs_foia]. Why not the others: A skips the routine access the IRS describes for open cases; B uses a court process that does not apply to an administrative examination; D adds an authorization that gives no right to the examiner's file.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-foia -->

**Q28.** Which arrangement is tax avoidance rather than tax evasion?

A. Depositing business receipts in a relative's account so they are not reported
B. Recording personal expenses in the business books as supplies
C. Transferring assets to a nominee to keep the IRS from levying them
D. Delaying the sale of appreciated stock until the next year to defer the gain

<!-- FORMAT: direct -->

### Answer key
**Q28: D** — Correct: arranging affairs within the law, such as timing a sale, is avoidance, while evasion is a willful attempt to evade or defeat a tax or its payment, a felony [VERIFY: usc26_7201]. Why not the others: A describes concealment of income, a willful act of evasion; B describes false books, a willful act of evasion; C describes hiding assets from collection, which evades payment.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-avoidance-evasion -->

**Q29.** Form 8275 is used to disclose a return position that is

A. contrary to a Treasury regulation
B. frivolous, so the taxpayer is protected from every penalty
C. already shown in full on a schedule or form designed to report it
D. not otherwise adequately disclosed, to avoid certain penalties

<!-- FORMAT: incomplete -->

### Answer key
**Q29: D** — Correct: Form 8275 is used to disclose items or positions, except those contrary to a regulation, that are not otherwise adequately disclosed on the return, to avoid certain penalties [VERIFY: i8275 (Purpose of Form)]. Why not the others: A describes a position disclosed on Form 8275-R instead; B ignores that disclosure protects only a position with a reasonable basis; C describes an item that needs no separate disclosure.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-avoidance-evasion -->

**Q30.** Adequate disclosure on Form 8275 of a position with a reasonable basis can avoid each of the following, for an item that is not a tax shelter item, **EXCEPT** the

A. negligence portion of the accuracy-related penalty
B. substantial understatement portion of the accuracy-related penalty
C. disregard of rules portion of the accuracy-related penalty
D. preparer penalty for an understatement due to an unreasonable position

<!-- FORMAT: except -->

### Answer key
**Q30: A** — Correct: the accuracy-related penalty for negligence cannot be avoided by disclosure on Form 8275, while the disregard of rules and substantial understatement portions, and the preparer penalty for unreasonable positions, can be [VERIFY: i8275 (Purpose of Form)] [VERIFY: i8275 (Accuracy-Related Penalty)]. Why not the others: B overlooks that disclosure can avoid the substantial understatement portion; C overlooks that disclosure can avoid the disregard of rules portion; D overlooks that preparers also use Form 8275 to avoid that penalty.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-avoidance-evasion -->

**Q31.** A client wants to take a position on his 2026 return that is contrary to a Treasury regulation, as a good-faith challenge to the regulation. Which form discloses it?

A. Form 8275-R
B. Form 8275
C. Form 8886
D. Form 8948

<!-- FORMAT: direct -->

### Answer key
**Q31: A** — Correct: a position taken contrary to a regulation is disclosed on Form 8275-R, Regulation Disclosure Statement, instead of Form 8275 [VERIFY: i8275 (Purpose of Form)]. Why not the others: B is the general disclosure statement, which excludes positions contrary to a regulation; C is the reportable transaction disclosure, not the form for challenging a regulation; D is the preparer's statement explaining a paper filing, not a disclosure statement.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-avoidance-evasion -->

**Q32.** Under the Form 8275 instructions, each of the following statements about filing the form is accurate **EXCEPT**:

A. The form is filed with the original return
B. Depreciation needs disclosure only in its first year
C. A carryover item is disclosed for the year in which it originated
D. Items from a pass-through entity should be disclosed on the entity's return

<!-- FORMAT: except -->

### Answer key
**Q32: B** — Correct: a recurring item such as depreciation has to be disclosed again in every year it appears [VERIFY: i8275 (How To File)] [VERIFY: i8275 (General Instructions)]. Why not the others: A is accurate, since the instructions say to file it with the original return; C is accurate under the carryover rule; D is accurate under the pass-through rule.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-avoidance-evasion -->

**Q33.** The element that most clearly separates tax evasion under section 7201 from lawful tax avoidance is

A. the size of the tax savings the taxpayer obtains
B. the use of a paid tax professional to plan the whole transaction
C. the IRS's later disallowance of the position
D. a willful attempt to evade or defeat the tax or its payment

<!-- FORMAT: incomplete -->

### Answer key
**Q33: D** — Correct: section 7201 is aimed at a willful attempt, by any means, to evade or defeat a tax or its payment, an intent that lawful avoidance lacks [VERIFY: usc26_7201]. Why not the others: A treats the dollar amount, not the conduct, as the dividing line; B treats professional help as a sign of evasion; C confuses a lost position with a crime.

<!-- TAG: d2 | OUTLINE: 2.8 | TEACH: ch08-avoidance-evasion -->

## The Taxpayer Advocate Service (2.9) {#ch08-tas}

Inside the IRS, the **Taxpayer Advocate Service (TAS)** operates as an independent unit. It helps taxpayers, and their representatives, fix problems that normal IRS channels have not fixed, and it proposes administrative and legislative changes [VERIFY: p1546]. It is led by the National Taxpayer Advocate [VERIFY: usc26_7803 ((c))].

**Taxpayer Assistance Orders.** When a taxpayer applies, the National Taxpayer Advocate can issue a Taxpayer Assistance Order (TAO) if the way the IRS is administering the law is causing, or is about to cause, the taxpayer a **significant hardship** [VERIFY: usc26_7811 ((a)(1))]. Significant hardship includes [VERIFY: usc26_7811 ((a)(2))]:

- an immediate threat of adverse action;
- account problems that go unresolved for **more than 30 days**;
- significant costs, such as professional fees, if no relief is given;
- irreparable injury, or lasting harm, if no relief is given.

A TAO may require the IRS to release levied property or to stop, take or refrain from an action under the collection, bankruptcy or examination provisions [VERIFY: usc26_7811 ((b))]. Limitation periods for the affected action are suspended from the date of the application until the Advocate decides, plus any period the order specifies [VERIFY: usc26_7811 ((d))].

**How to ask.** The application is Form 911, which serves both as a request for TAS help and as the application for a Taxpayer Assistance Order [VERIFY: f911 (title)]. A representative with a Form 2848 can file it for the client. By signing, the taxpayer agrees that TAS may contact third parties and will not receive the section 7602(c) notice of those contacts [VERIFY: f911 (Section I)].

The IRS's procedures list nine TAS case criteria. Criteria 1 through 4 cover economic burden, such as an immediate threat of adverse action; criteria 5 through 7 cover systemic burden, such as a problem left more than 30 days past the normal response time, or a promised reply that never came [VERIFY: irm_13_1_7 (13.1.7.3.1)] [VERIFY: irm_13_1_7 (13.1.7.3.2)]. TAS is a safety net, not a substitute for an appeal: use it when the system fails, not when you simply disagree with the result.

## Identity theft (2.9) {#ch08-identity-theft}

Tax-related identity theft shows up in a few ways. In **refund-related** theft, a thief files a false return with the victim's SSN to get a refund, often before the victim files. In **income-related** theft, someone works under the victim's SSN, so the victim appears to have unreported income [VERIFY: irm_25_23_1 (25.23.1.3.1)]. Businesses can be victims too [VERIFY: irm_25_23_1 (25.23.1.3.1)].

**Form 14039.** A victim reports tax-related identity theft on Form 14039, Identity Theft Affidavit (revised February 2026), which can be filed on paper or online [VERIFY: f14039 (instructions)]. Do not file a second Form 14039 for the same incident, because it causes delays [VERIFY: f14039 (instructions)]. Form 14039 is not used when a parent or guardian misused a dependent's identity in filing taxes; the form states that this is not identity theft [VERIFY: f14039 (Section A)].

**The Identity Protection PIN.** An IP PIN is a **six-digit** number known only to the taxpayer and the IRS that prevents anyone else from filing a return with the taxpayer's SSN or ITIN [VERIFY: irs_ip_pin]. Anyone with an SSN or ITIN who can verify his or her identity may enroll, as can parents for dependents [VERIFY: irs_ip_pin]. Key facts:

- Each IP PIN works for **one calendar year**, and the IRS issues a fresh number every year [VERIFY: irs_ip_pin].
- It must be used on every federal return filed during the year, including prior-year returns [VERIFY: irs_ip_pin].
- A missing or incorrect IP PIN causes an e-filed return to be rejected and a paper return to be delayed [VERIFY: irs_ip_pin].
- The IRS never asks for an IP PIN by phone, email or text; such requests are scams [VERIFY: irs_ip_pin].

As of November 2026, the IRS's page notes that its online IP PIN tool is offline for maintenance until mid-January 2027; check the page for alternatives such as Form 15227 or an in-person appointment [VERIFY: irs_ip_pin].

## Beyond the IRS: the courts (2.9) {#ch08-courts}

An enrolled agent's practice rights stop at the IRS's door. Representation in court follows each court's own admission rules [VERIFY: cfr26_601_509]. Know the forums so you can tell a client where the case could go and when to bring in counsel.

**The United States Tax Court.** The Tax Court hears cases **before** the tax is paid. The taxpayer petitions within **90 days** after a notice of deficiency is mailed (**150 days** for a notice sent abroad) [VERIFY: usc26_6213 ((a))]. Non-attorneys can be admitted to practice before the Tax Court; the statute says no qualified person may be denied admission for not belonging to a profession [VERIFY: usc26_7452]. An enrolled agent who has not been admitted by the court cannot represent a client there.

**Small tax cases.** If the deficiency in dispute (or claimed overpayment) does not exceed **$50,000** for any one year, the taxpayer may elect, with the court's agreement, to use the small tax case procedures [VERIFY: usc26_7463 ((a))]. The decision cannot be appealed by either side and is not precedent for any other case [VERIFY: usc26_7463 ((b))].

**Refund suits.** A taxpayer who pays first and files a refund claim may sue in a federal **district court** or in the **Court of Federal Claims**, no sooner than 6 months after filing the claim (unless the IRS decides first) and within 2 years after the IRS mails a notice of disallowance [VERIFY: usc26_6532 ((a)(1))] [VERIFY: irm_4_10_7 (4.10.7.2.8.3)].

**Appeals.** Decisions of the Tax Court and district courts go to the U.S. Courts of Appeals for the regional circuits; appeals from the Court of Federal Claims are heard by the Federal Circuit. The Supreme Court reviews cases at its discretion, through a petition for a writ of certiorari, and accepts few tax cases [VERIFY: irm_4_10_7 (4.10.7.2.8.4)] [VERIFY: irm_4_10_7 (4.10.7.2.8.5)] [VERIFY: irm_4_10_7 (4.10.7.2.8.6)].

### Practice set: the Taxpayer Advocate Service, identity theft and the courts (Q34-Q47)

**Q34.** A client asks what the Taxpayer Advocate Service is. Which description is accurate?

A. An office of the Tax Court that hears small cases without a petition
B. A unit of the Office of Professional Responsibility that disciplines IRS employees
C. A private nonprofit that represents low-income taxpayers for a fee
D. An independent unit inside the IRS that helps fix problems normal IRS channels have not fixed

<!-- FORMAT: direct -->

### Answer key
**Q34: D** — Correct: Pub 1546 describes TAS as an independent unit inside the IRS that helps taxpayers fix problems with the IRS and proposes administrative and legislative changes [VERIFY: p1546]. Why not the others: A places TAS in the wrong branch of government; B confuses TAS with the office that oversees practitioners; C confuses TAS with independent clinics outside the IRS.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-tas -->

**Q35.** Under section 7811, a significant hardship that can support a Taxpayer Assistance Order includes each of the following **EXCEPT**:

A. a disagreement with the examiner's interpretation of a Code section
B. an immediate threat of adverse action
C. significant costs, such as professional fees, if no relief is given
D. irreparable injury, or lasting harm, if no relief is given

<!-- FORMAT: except -->

### Answer key
**Q35: A** — Correct: the statute's examples are an immediate threat of adverse action, a delay of more than 30 days, significant costs and irreparable injury; a disagreement over the law is a matter for Appeals or the courts [VERIFY: usc26_7811 ((a)(2))]. Why not the others: B overlooks the first example of hardship in the statute; C overlooks the statute's significant-cost example; D overlooks the statute's irreparable-injury example.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-tas -->

**Q36.** One kind of significant hardship listed in section 7811 is a delay in resolving a taxpayer's account problems of more than

A. 15 days
B. 30 days
C. 45 days
D. 60 days

<!-- FORMAT: incomplete -->

### Answer key
**Q36: B** — Correct: the statute counts an account problem left unresolved for longer than 30 days as a significant hardship [VERIFY: usc26_7811 ((a)(2))]. Why not the others: A halves the delay the statute names; C borrows the advance notice period for third-party contacts; D borrows the abatement request period for math errors.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-tas -->

**Q37.** A revenue officer has levied a client's bank account, and the client cannot pay rent. A Taxpayer Assistance Order is issued. What can it require?

A. That the IRS abate the underlying tax
B. Release of the levied property, within a set time
C. That the revenue officer who issued the levy be disciplined
D. That the Tax Court review the levy

<!-- FORMAT: direct -->

### Answer key
**Q37: B** — Correct: a TAO may require the IRS, within a specified time, to release levied property or to cease, take or refrain from an action under the collection, bankruptcy or examination provisions [VERIFY: usc26_7811 ((b))]. Why not the others: A gives a TAO a power over the liability the statute does not grant; C confuses an order about the case with personnel action; D invents a referral to the court the statute does not provide.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-tas -->

**Q38.** Which form does a representative file to request Taxpayer Advocate Service help and apply for a Taxpayer Assistance Order?

A. Form 2848
B. Form 8821
C. Form 9423
D. Form 911

<!-- FORMAT: direct -->

### Answer key
**Q38: D** — Correct: Form 911 is both the request for TAS help and the application for a Taxpayer Assistance Order [VERIFY: f911 (title)]. Why not the others: A names the representative but does not ask TAS for help; B lets a designee receive information and asks TAS for nothing; C requests an appeal under the Collection Appeals Program.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-tas -->

**Q39.** While a client's application for a Taxpayer Assistance Order is pending, any period of limitation for the action involved is

A. unaffected, because TAS has no power over statutes of limitations
B. extended automatically by 1 year
C. suspended if the IRS agrees in writing, and otherwise unaffected
D. suspended until the Advocate decides the application

<!-- FORMAT: incomplete -->

### Answer key
**Q39: D** — Correct: the running of any period of limitation for the action is suspended from the date of the application to the date of the decision, and for any period the order specifies [VERIFY: usc26_7811 ((d))]. Why not the others: A overlooks the statute's suspension rule; B invents a fixed extension the statute does not contain; C adds a consent the statute does not require.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-tas -->

**Q40.** A client tries to e-file her return and it is rejected because a return using her SSN was already filed. She did not file it. What type of identity theft does this describe?

A. Income-related identity theft
B. Refund-related identity theft
C. Business-related identity theft
D. A dependent claimed by a relative

<!-- FORMAT: direct -->

### Answer key
**Q40: B** — Correct: refund-related identity theft occurs when the thief uses the victim's SSN to file a false return to obtain a refund, often before the victim files [VERIFY: irm_25_23_1 (25.23.1.3.1)]. Why not the others: A describes someone working under her SSN, which shows up as unreported income; C describes misuse of a business's identifying information; D describes a dependency dispute, which is not identity theft.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-identity-theft -->

**Q41.** A client filed Form 14039 last month for a fraudulent return filed under her SSN. She asks whether she should send another one to speed things up. What should you tell her?

A. No, because a second Form 14039 for the same incident causes delays
B. Yes, because the IRS acts only after receiving two affidavits
C. Yes, and it should go by fax this time
D. No, because she must use Form 911 for any further identity theft contact

<!-- FORMAT: direct -->

### Answer key
**Q41: A** — Correct: the form instructs victims not to use it if they have already filed a Form 14039 for the incident, to avoid delays [VERIFY: f14039 (instructions)]. Why not the others: B invents a two-affidavit rule; C treats the method of filing as the issue when a second form is not needed; D confuses the TAS application with the identity theft affidavit.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-identity-theft -->

**Q42.** An Identity Protection PIN issued to a taxpayer

A. is a nine-digit number that stays the same for life
B. is a five-digit number the taxpayer chooses for the e-file signature
C. is a six-digit number valid for one calendar year
D. is valid until the taxpayer's identity theft case is closed

<!-- FORMAT: incomplete -->

### Answer key
**Q42: C** — Correct: the IRS describes the IP PIN as a six-digit number that works for one calendar year, after which a new number replaces it [VERIFY: irs_ip_pin]. Why not the others: A confuses the IP PIN with an SSN; B confuses the IP PIN with a self-select signature PIN; D ignores that a new IP PIN is generated each year.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-identity-theft -->

**Q43.** According to the IRS, each of the following statements about the Identity Protection PIN is accurate **EXCEPT**:

A. A missing or incorrect IP PIN causes an e-filed return to be rejected
B. A taxpayer may keep using last year's IP PIN on this year's e-filed return
C. The IP PIN must also be used on a prior-year return filed during the year
D. The IRS will not call, email or text a taxpayer to ask for the IP PIN

<!-- FORMAT: except -->

### Answer key
**Q43: B** — Correct: an IP PIN works for one calendar year and a new number replaces it each year, so last year's number is no longer valid and would cause a rejection [VERIFY: irs_ip_pin]. Why not the others: A is accurate, since the IRS says a wrong or missing IP PIN gets an e-filed return rejected; C is accurate, since the IP PIN applies to every federal return filed that year; D is accurate, since the IRS says such requests are scams.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-identity-theft -->

**Q44.** A taxpayer living in the United States who receives a notice of deficiency may petition the Tax Court, counting from the date the notice is mailed, within

A. 30 days
B. 60 days
C. 90 days
D. 150 days

<!-- FORMAT: incomplete -->

### Answer key
**Q44: C** — Correct: the petition window is 90 days from mailing, stretched to 150 days only for a notice sent to someone outside the United States [VERIFY: usc26_6213 ((a))]. Why not the others: A borrows the response period commonly given by an examination report; B borrows the abatement request period for math errors; D applies the period for a notice addressed to a person outside the United States.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-courts -->

**Q45.** A client's case is tried under the Tax Court's small tax case procedures, and she loses. What are her options?

A. Appeal to the U.S. Court of Appeals for her circuit within 90 days
B. Ask the Supreme Court for review by certiorari
C. No appeal is available to either side
D. Refile the case as a regular Tax Court case

<!-- FORMAT: direct -->

### Answer key
**Q45: C** — Correct: a decision entered in a small tax case is not reviewed in any other court and is not precedent for any other case [VERIFY: usc26_7463 ((b))]. Why not the others: A ignores that small case decisions are not reviewable; B ignores that no other court may review the decision; D invents a second trial the procedures do not allow.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-courts -->

**Q46.** An enrolled agent has represented a client through Appeals and wants to continue in the Tax Court after the client petitions. What must the enrolled agent have?

A. Admission to practice before the Tax Court under the court's rules
B. Nothing more, because enrollment includes the right to practice in the Tax Court
C. A law degree, because only attorneys may appear in the Tax Court
D. A new Form 2848 filed with the Tax Court

<!-- FORMAT: direct -->

### Answer key
**Q46: A** — Correct: the Tax Court has its own rules on admission to practice, no qualified person may be denied admission for not being a member of a profession, and a power of attorney is not what governs representation in a docketed case [VERIFY: usc26_7452] [VERIFY: cfr26_601_509]. Why not the others: B extends IRS practice rights to a court with its own admission rules; C ignores that the statute bars excluding qualified non-attorneys; D treats an IRS authorization as if it governed court practice.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-courts -->

**Q47.** A client paid a disputed tax and filed a refund claim. Each of the following statements about a refund suit in a federal district court or the Court of Federal Claims is accurate **EXCEPT**:

A. The suit generally cannot start until 6 months after the claim is filed, unless the IRS decides sooner
B. The suit must be filed within 2 years after the IRS mails a notice of disallowance
C. The suit must be filed within 90 days after the tax is paid
D. The client must pay the tax before suing in these courts

<!-- FORMAT: except -->

### Answer key
**Q47: C** — Correct: no 90-day rule applies to refund suits; that period belongs to Tax Court petitions after a notice of deficiency, while a refund suit waits 6 months after the claim and must be filed within 2 years after a notice of disallowance [VERIFY: usc26_6532 ((a)(1))] [VERIFY: irm_4_10_7 (4.10.7.2.8.3)]. Why not the others: A is accurate under the 6-month waiting rule; B is accurate under the 2-year rule for refund suits; D is accurate, since these courts hear tax cases after payment and a claim.

<!-- TAG: d2 | OUTLINE: 2.9 | TEACH: ch08-courts -->
