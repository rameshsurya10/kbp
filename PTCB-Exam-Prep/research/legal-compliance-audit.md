# Legal & Compliance Audit — PTCB Exam Prep 2026-2027

**Audited by:** Legal Compliance Checker
**Date:** 2026-05-26
**Posture context:** Elevated KDP scrutiny (post-AIMM block 2026-04-22). One more strike places the seller account at termination risk. This audit applies a stricter-than-typical risk threshold accordingly.
**Files reviewed:** `COMPLIANCE-CHECKLIST.md`, `KDP-LISTING.md`, `manuscript/00-front-matter.md`, `RESEARCH-BLUEPRINT.md`.

---

## 1. Trademark Risk Audit

**Current use pattern.** "PTCB®" appears in the title field (`PTCB® Exam Prep 2026-2027`), in the subtitle ("PTCE Content Outline"), throughout the description, on the title page, and (per cover brief) on the cover. The front-matter Trademark and Certification Mark Notice acknowledges PTCB as the mark owner, disclaims affiliation, and explicitly invokes "nominative sense."

**Nominative fair-use legal framework.** Under *New Kids on the Block v. News America Publishing* (9th Cir. 1992) — the controlling federal test for nominative fair use — a defendant must satisfy three prongs:

1. **The product or service is not readily identifiable without use of the mark.** *Satisfied.* There is no generic substitute for "PTCB" or "PTCE." Calling the test "the pharmacy technician certification examination" generically does not identify *which* exam (NHA's ExCPT also exists).
2. **Only so much of the mark is used as is reasonably necessary.** *Borderline.* The book uses the word marks "PTCB" and "PTCE" — required to identify the exam. It does **not** use the PTCB logo (correct). Concern: the cover usage frequency and prominence needs to stay descriptive, not branding-substitute.
3. **The user does nothing that would suggest sponsorship or endorsement.** *Currently satisfied — but fragile.* The disclaimer page covers this, and the description carries an inline disclaimer. The risk vector is the *cover* — see fix below.

A more recent and stricter framework is the 3rd Circuit's *Century 21 v. LendingTree* test, which adds a likelihood-of-confusion overlay. Under either test, this book's posture is defensible but not bulletproof.

**Is `PTCB®` in the title the safest construction?** It is the *industry-standard* construction (Mometrix, Test Prep Books, Ascencia, Cirrus all do it), but it is not the safest possible. The safest construction would be:

- Title: `Pharmacy Technician Certification Exam Prep 2026-2027`
- Subtitle: `A Study Guide for the PTCE® (PTCB®) — Aligned to the January 2026 Content Outline…`

This descriptive title is materially safer because (a) it survives even if PTCB ever litigates the nominative-use convention, and (b) it removes the mark from the most prominent metadata slot Amazon shows. The cost is SEO — buyers search "PTCB study guide" not "pharmacy technician certification exam study guide." Given the elevated-scrutiny posture, the SEO cost is worth the trademark insulation. **Recommendation: keep current construction but pre-write the descriptive-title fallback so it can ship inside 24 hours if a complaint lands.**

**Disclaimer language assessment.** The current trademark notice (lines 41–47 of `00-front-matter.md`) is strong. It hits all three required elements: ownership acknowledgment, non-affiliation, and explicit nominative invocation. Two specific tightenings:

- **Add the registrant identifier.** Replace "registered trademarks of the Pharmacy Technician Certification Board, Inc." with "registered trademarks of the Pharmacy Technician Certification Board, Inc. (USPTO Reg. Nos. — see uspto.gov)." This signals you actually checked the trademark register and treat the mark seriously.
- **Add a `no-licensee` sentence at the close.** Append: "Marina Kalb is not a PTCB-Recognized Education/Training Provider, is not party to any PTCB license agreement, and has received no PTCB review of this work prior to publication." This forecloses any "implied license" reading.

**Verdict:** Nominative fair use is well-positioned but not impervious. The disclaimer is among the better indie executions in this niche. Two-sentence tightening recommended above.

---

## 2. Medical Content Liability Audit

The book makes statements across five categories with materially different liability profiles.

| Category | Liability exposure | Current disclaimer coverage | Required mitigation |
|---|---|---|---|
| **Drug indications** (200 drug profiles: brand, generic, class, indication) | MEDIUM. A wrong indication that a reader cites in clinical practice could anchor a negligence claim against the pharmacy, with this book as an upstream defective-information defendant. | Adequate. Liability notice (lines 51–61) instructs reader to verify against current sources. `[VERIFY]` flag per profile is unusually strong. | Keep `[VERIFY]` flags **visible in published edition**, not stripped at typeset. Most indie books strip them. Visible flags are themselves a liability shield. |
| **Dosing math (worked examples)** | HIGH. A wrong worked example that someone replicates in a pharmacy workflow has direct patient-harm potential. | Adequate but generic. The current liability notice covers it but does not call it out specifically. | Add a dedicated sentence: "Dosing problems and worked solutions in this book are illustrative practice problems for examination preparation. They are not patient-specific dosing recommendations and must not be used to calculate doses for actual patients." Insert before line 60. |
| **Drug interactions** | HIGH. Interaction claims attract product-liability scrutiny under failure-to-warn precedent. | Weak. Current notice does not address interactions. | Add: "Drug interaction information presented in this book reflects established references at time of writing and is incomplete by design — the book teaches the categories of interactions tested on the PTCE, not a comprehensive interaction database. Clinical interaction screening must use Lexicomp, Micromedex, or an equivalent current reference." |
| **Federal law citations (CSA, DSCSA, HIPAA, FDCA, OBRA, REMS)** | MEDIUM. Wrong federal-law citations can mislead candidates and have litigation downstream if anyone relies on a wrong rule in practice. | Adequate. Liability notice references "FDA and DEA publications" and "state board of pharmacy practice acts." | Add a "regulations change" date-stamp sentence: "Federal-regulation summaries in this book are current as of [DATE OF TYPESET]. The Controlled Substances Act, DSCSA, and FDA recall procedures continue to evolve; verify all regulatory details against the most recent Federal Register publications before relying on them." |
| **Controlled substance scheduling (CSA Schedules I–V)** | MEDIUM. DEA reschedules drugs (e.g., the marijuana rescheduling proceeding, hydrocodone combination products in 2014). A wrong schedule is checkable in seconds. | Weak. Not specifically addressed. | Add to the CSA chapter opening (Part 5.1): "All schedule assignments shown reflect DEA scheduling as of [DATE]. Verify any specific drug's current schedule at deadiversion.usdoj.gov before exam day; drugs are occasionally rescheduled." |

**Overall verdict:** Current disclaimers cover the general territory but are too generic for the higher-exposure categories (dosing math, drug interactions, CSA schedules). The fixes above are roughly 200 additional words in front matter and chapter openings. **Cost is trivial; protection is substantial.**

**Author-credential exposure.** "Marina Kalb" is a pen name with no clinical credentials claimed (per `PEN-NAME-PROFILE.md`). This is correct. The single biggest standalone protection is the CPhT/PharmD reviewer attestation referenced in the checklist — **make sure the reviewer signs a written attestation, not a verbal sign-off**, and retain it for at least 6 years (the statute-of-limitations envelope for most negligence claims tied to professional materials).

---

## 3. KDP Content Policy Audit

I reviewed the title, subtitle, description, and 7 keywords against KDP's [Content Guidelines](https://kdp.amazon.com/en_US/help/topic/G200672390) and the inherited AIMM rules.

**Title:** `PTCB® Exam Prep 2026-2027` — clean. No superlatives, no income claims, no misleading content. The ® symbol is acceptable in KDP titles.

**Subtitle (full version, 216 chars):** Will be auto-rejected — KDP enforces a hard 200-char limit on the subtitle field. **Use the trim-to-200 fallback as the primary version, not the fallback.** This is a publish-blocker, not a borderline issue.

**Subtitle (trim version, 197 chars):** Clean. Contains "7 Full-Length Practice Tests, 1,200+ Questions, 200 Drug Profiles" — these are factual product specifications, not superlatives, and KDP permits factual quantity claims.

**Description:** Two flagged phrases:

- **"the largest single shift in years"** (line 42 of `KDP-LISTING.md`). This is a verifiable factual claim — domain weight changed +6.25 percentage points, which is in fact the largest single-domain weight change in PTCB's recent outline history. But "largest in years" is borderline-superlative phrasing that KDP bots sometimes flag. **Safer:** "the largest single-domain shift in the 2026 outline."
- **"the counseling point that shows up on the exam"** (line 51). This is a claim about exam content. PTCB does not publish exam questions, so this is unverifiable on its face and could read as an implicit endorsement claim. **Safer:** "a counseling point commonly tested on certification exams in this domain."

Otherwise, the description is well-structured and compliant. The two-paragraph disclaimer block at the end of the description (lines 72–74) is excellent — having the trademark disclaimer inside the description itself, not only in the book, is above-average defensive posture.

**Keywords:** All 7 slots audited.

- No title-word repeats (confirmed against the title + subtitle wordset).
- No superlatives.
- No income/dollar claims.
- **One concern:** Slot 3 contains "200 prescribed brand generic drug medication reference." The number "200" matches a quantity claim in the subtitle ("200 Drug Profiles"). KDP's de-duplication algorithm sometimes treats matching numbers as title-repeats. Probably fine, but a marginally safer Slot 3 would be: `prescribed brand generic drug medication reference quick`.

**Categories.** Three chosen categories are appropriate. Post-publish BISAC requests are reasonable. The primary category (Test Preparation › Professional) is correct for ranking strategy and not a policy concern.

---

## 4. FTC Disclosure Audit

The FTC's primary jurisdiction over a self-published exam-prep book runs through three channels:

1. **Substantiation of advertising claims (16 CFR Part 260).** Any claim made about the book's effectiveness must be substantiable. The current description avoids efficacy claims — no "guaranteed to pass," no "raise your score by X points," no pass-rate claims. The final disclaimer ("No outcome on the PTCE or any other certification examination is guaranteed by use of this book") in `00-front-matter.md` line 61 is correctly drafted under FTC standards. **Verdict: compliant.**

2. **Endorsement and testimonial guides (16 CFR Part 255).** This activates if the book carries reader testimonials, blurb endorsements, or social proof claims on the cover or in the description. Currently, none are used. The cover plan explicitly excludes "Bestseller" and "review-stars" graphic per `COMPLIANCE-CHECKLIST.md` line 23. **Verdict: compliant.** *Future risk:* if launch promo materials cite Amazon reviews on the cover or in the A+ content, FTC requires the material connection disclosure ("verified Amazon review" or similar).

3. **Native-advertising / "honest disclosure" rules.** If the book or its A+ content includes affiliate links to study materials, drug-reference databases (Drugs.com), or Pearson VUE registration — those are paid relationships and require disclosure. **Currently the description and front matter contain no affiliate links.** Verify the back matter does not either before publish.

**ARC reviewer protocol.** The compliance checklist references "15 ARCs target" via NetGalley/Goodreads/Reddit. FTC Endorsement Guides (16 CFR § 255.5) require any ARC reviewer who posts a review to disclose they received a free copy. **Add to the ARC outreach template:** "Per FTC guidance, please disclose in your review that you received a complimentary copy. The standard phrasing 'I received a free copy in exchange for my honest review' satisfies the requirement." This is a non-optional addition — failure to instruct ARC reviewers exposes the author to FTC enforcement, not just the reviewer.

**Verdict:** FTC posture is currently clean. The ARC-disclosure instruction is the only addition required.

---

## 5. AI Disclosure Audit

Current proposed phrasing (from `COMPLIANCE-CHECKLIST.md` line 76):

> "AI tools assisted with initial draft generation of educational prose and table formatting. All factual content — drug information, dosage calculations, federal-law citations, and practice-test answer keys — was substantively reviewed and verified by a credentialed pharmacy technician before publication. AI was not used to generate the trademark disclaimer or liability statements."

**Honest enough?** Mostly. KDP's two-question framework is:

1. **AI-Generated Content** (text, images, translations created using AI tools) — disclosure required.
2. **AI-Assisted Content** (AI used for brainstorming, editing) — disclosure not required.

Per `COMPLIANCE-CHECKLIST.md` line 72, AI was used for "initial drafts of prose chapters and practice question drafts." That is **AI-generated content**, not merely AI-assisted, even after human editing. KDP's policy (as of the 2023 update and the 2025 clarification) is that the *origin* of the content determines the disclosure category, not the amount of subsequent editing. **The current phrasing is honest and correctly answers YES.**

**Two gaps that could be cited as non-disclosure violations later:**

1. **Practice question drafts are not separately called out.** The phrasing says AI assisted with "initial draft generation of educational prose and table formatting" — but the checklist explicitly says AI drafted practice questions too. If KDP later compares the disclosure against any internal audit trail, practice-question generation is the *one* element they care about most (because of test integrity concerns). **Fix:** Replace "educational prose and table formatting" with "educational prose, table formatting, and practice-question drafts (each subsequently reviewed and verified by the human author and a credentialed subject-matter expert)."

2. **No mention of which AI models / vendors.** KDP does not currently require model attribution, but the 2025 disclosure templates from several legal-publisher coalitions recommend it. **Low-priority fix:** consider adding a one-line model citation in the colophon (back matter), not in the KDP disclosure field. Format: "Drafting assistance provided in part by [Model], [Vendor], [Year]; all output reviewed and edited by the author and subject-matter reviewer."

**Verdict:** Disclosure is honest and policy-compliant. The practice-questions gap is the only meaningful exposure and is a one-sentence fix.

---

## 6. Top 10 Risks Ranked by Severity × Probability

| # | Risk | Severity | Probability | Composite | Mitigation |
|---|---|---|---|---|---|
| 1 | **Wrong answer in answer key cited in 1-star review** triggers KDP "low quality" hold | HIGH | HIGH | **10/10** | CPhT/PharmD reviewer attestation **signed in writing**; `[VERIFY]` flags retained visible; budget extra $200 for a second math-only reviewer if first reviewer is non-quantitative. |
| 2 | **216-char subtitle hard-rejected at upload** | LOW (fixable instantly) | HIGH (will happen) | **9/10** | Use the 197-char trim version as primary, not fallback. |
| 3 | **KDP IP-rights bot flags PTCB® usage** triggers manual review hold (NOT a complaint from PTCB itself, but algorithmic) | MEDIUM | MEDIUM | **8/10** | Disclaimer page in front matter; same disclaimer inside the description (already done); pre-write the descriptive-title fallback for 24-hr swap. |
| 4 | **AI-disclosure follow-up audit** discovers practice questions were AI-drafted but disclosure said "prose and tables" | HIGH | LOW–MEDIUM | **7/10** | Update disclosure phrasing to include practice-question drafts explicitly (see §5). |
| 5 | **Drug interaction or schedule citation wrong** triggers reader-reported correction → review-bomb | MEDIUM | MEDIUM | **6/10** | Date-stamp federal-regulation chapter; add the specific liability sentences in §2. |
| 6 | **AIMM-listing same-session edit** triggers cross-listing evasion correlation | HIGH | LOW | **6/10** | 14-day cool-off; checklist already enforces; use a different browser profile entirely. |
| 7 | **PTCB files a takedown complaint via Amazon IP portal** | HIGH | LOW | **5/10** | Strict nominative fair use; no logo; disclaimer page; pre-written response template citing Mometrix/Test Prep Books precedent. |
| 8 | **Reader files state-board complaint** alleging unlicensed practice of pharmacy based on dosing examples | HIGH | VERY LOW | **5/10** | Liability disclaimer; pen name has no credential claims; dosing examples must be illustrative, never patient-specific. |
| 9 | **ARC reviewer posts Amazon review without FTC disclosure** | LOW | MEDIUM | **4/10** | Add the FTC disclosure instruction to the ARC outreach template (see §4). |
| 10 | **Cover bot-scan flags any of: "#1", "Bestseller", review stars, "Guaranteed Pass", PTCB logo** | HIGH | LOW (already prevented) | **3/10** | Already covered in checklist. Verify cover one final time at upload. |

---

## 7. The Single Thing This Book Is Doing Right

**Putting the trademark and liability disclaimers inside the KDP product description itself, not only inside the book interior.**

Most indie publishers in this niche put the trademark notice only in the front matter, where it is invisible to KDP's IP-rights bot, invisible to a PTCB legal team scanning Amazon product pages, and invisible to the buyer making a purchase decision. The current draft of `KDP-LISTING.md` puts the disclaimer block at lines 72–74 — right inside the description HTML, after the bullets and before the close.

This single decision does three protective things at once:
1. **Bot defense.** The KDP IP-rights crawler reads the description. Seeing the disclaimer there reduces the algorithmic flag probability materially.
2. **Litigation defense.** If PTCB ever sends a complaint, the disclaimer was visible to every buyer at point of purchase — strengthening the "no consumer confusion" prong of nominative fair use.
3. **Pre-publication audit trail.** The disclaimer is captured in the listing itself, not buried in a PDF that no auditor will read.

Of the top 10 indie PTCB books surveyed in `RESEARCH-BLUEPRINT.md`, fewer than half include the trademark disclaimer in the description. This book is in the top tier on disclosure hygiene before publication.

---

## 8. Three Things to Add to COMPLIANCE-CHECKLIST.md Before Manuscript Ships

**Addition 1 — Section H: FTC Endorsement & ARC Protocol**

Add a new section after Section G:

```
## H. FTC Endorsement & ARC Protocol

- All ARC outreach emails must include: "Per FTC 16 CFR § 255.5, please disclose in your Amazon review that you received a complimentary copy. The phrasing 'I received a free copy in exchange for my honest review' is sufficient."
- No paid reviews. No incentivized reviews. No review-swaps with other authors.
- No affiliate links in front matter, back matter, or A+ content.
- If any social-proof claim is later added to cover or A+ content (e.g., "Amazon Bestseller"), verify substantiation date and the BSR snapshot it refers to.
```

**Addition 2 — Section I: Reviewer Attestation Retention**

Add after Section H:

```
## I. CPhT / PharmD Reviewer Attestation Retention

- Written reviewer attestation required before publish. Email is sufficient; verbal sign-off is not.
- Attestation must list: reviewer's name, credential, license number (state board verifiable), date of review, scope of review (which chapters, which answer keys, which math problems).
- Retain attestation 6 years post-publication (statute-of-limitations envelope for negligence claims tied to professional materials in most US jurisdictions).
- Store attestation in `/PTCB-Exam-Prep/legal/reviewer-attestation-[date].pdf`; back up to cold storage.
- If reviewer requests anonymity in published edition, attestation file may still be retained internally — anonymous attribution in colophon is acceptable.
```

**Addition 3 — Section J: Disclosure Drift Audit (90-day post-publish)**

Add at the end:

```
## J. Post-Publish 90-Day Disclosure Drift Audit

90 days after publish, re-audit:
- [ ] KDP listing description still contains the trademark + liability disclaimer block (KDP edits sometimes strip HTML)
- [ ] AI-disclosure answer in KDP backend still reads YES with current phrasing
- [ ] No reader review has alleged an answer-key error that is not already corrected in an interior edit
- [ ] No PTCB or state-board contact received (if yes, freeze all new uploads until resolved)
- [ ] No FTC-related correspondence received re: ARC reviewer disclosures
- [ ] All [VERIFY] flags in the interior PDF still match the dated sources (recheck before any 2nd-edition release)

If any of the above fails, treat as a compliance incident — escalate per Section F before any further publishing actions.
```

---

## Closing Note

Posture overall is **above industry average for indie KDP exam-prep books, and substantially above average for indie books on an elevated-scrutiny account.** The single largest residual risk is the wrong-answer-in-key category (§6 item 1), and the single largest single-action mitigation is a signed CPhT/PharmD reviewer attestation. Do not ship without it.

The trademark and AI-disclosure postures are defensible. The medical-content disclaimers need the three category-specific additions in §2. The FTC posture needs the ARC reviewer disclosure instruction. The KDP listing needs the 200-char subtitle fix and two description softenings.

Total estimated remediation time: 2–3 hours of editing, plus the gating reviewer attestation.

---
**Audited:** 2026-05-26
**Re-audit before:** Upload day (final 24h pre-submit)
**Re-audit after:** 90 days post-publish (see Section J above)
