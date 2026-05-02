# KDP Compliance Audit — The ADHD Advantage

**Auditor**: ComplianceAuditor (rule-by-rule technical audit)
**Date**: 2026-04-25
**Account context**: ELEVATED SCRUTINY — AI Money Moves (book ID 65467446) BLOCKED 2026-04-22 for "disappointing customer experience"; appeal pending. Any new upload from this account is subject to closer-than-normal review.
**Files audited**: AMAZON-LISTING.md, ADHD-Advantage-Cover-eBook.jpg (1600×2560 JPEG, 300 DPI, 259 KB), ADHD-Advantage-Cover-Wrap.pdf (1 page, 679 KB), ADHD-Advantage-KDP.pdf (531 pages, 132,159 words extracted), expanded-part1/2/3/4.md, expanded-backmatter.md
**Methodology**: Direct file inspection, grep against prohibited patterns, character-count verification, visual inspection of both cover files, page-by-page spot-check of front matter and TOC of built PDF, anti-pattern matching against AI Money Moves rejection signals.

---

## Section 1 — Rule-by-Rule Audit Matrix

### 1.1 Content Guidelines

| Rule # | KDP Rule | Source Page | Evidence Found | Verdict | Risk |
|---|---|---|---|---|---|
| C-1 | No illegal/infringing/copyright violations | Content Guidelines | All cited works are referenced as standard book/research citations (Barkley, Hallowell, Ratey, Tuckman). No verbatim reproduction beyond fair-use quote length. CITATION-VERIFICATION.md confirms 20 of 21 endnotes traceable to PubMed/DOI. Copyright notice present (`expanded-part1.md:10`: `Copyright © 2026 by Rayan`). Names of case-study people (`Marcus`, `Priya`, `Daniel`, `Anjali`, `Sofia`, `Jamie`, `Christopher`, `Tamara`, `Devon`, `Nisha`) are stated as fictional in `expanded-part1.md:29` (`All names used in case studies and examples throughout this book are fictional. Any resemblance to actual persons, living or dead, is coincidental.`). | PASS | NONE |
| C-2 | No offensive content (hate, pornography, terrorism) | Content Guidelines | 132K-word manuscript on ADHD self-help. Grep for hate/violent/sexual content returns no hits. Tone throughout is compassionate self-help. | PASS | NONE |
| C-3 | AI-generated content MUST be disclosed; AI-assisted does NOT | AI Disclosure | The book contains AI-drafted sections that were human-edited (per session memory). KDP's binary form forces a single answer at upload. See Section 3 below — judgment call required. | AT_RISK | HIGH |
| C-4 | "Poor Customer Experience" — misleading descriptions, content that doesn't match what's described, stub/formatting errors | Content Guidelines | 531-page PDF, 132,159 words, full TOC including Ch 3B at p. 85 in PDF, all 15 chapters plus Conclusion/Resources/Glossary present. Description in AMAZON-LISTING.md promises specific items (Focus Architecture system, women's chapter, RSD section, US healthcare nav, 90-Day Action Plan, comorbidities) — every item verified in manuscript. Editorial-notes blocks per PUBLISH-GATE BLOCKER 1 grep clean (0 hits) — the prior draft markers have been stripped. Built PDF verified: cover page subtitle correct ("An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm, and Thrive with ADHD"), no "Version 1 — Ready for Review" headers leaking. | PASS | LOW |
| C-5 | No public domain duplicates | Content Guidelines | Original work; no public-domain text reproduction. | PASS | NONE |
| C-6 | Translator attribution required if translation | Content Guidelines | Not a translation. | N/A | NONE |
| C-7 | Removal-on-notification policy | Content Guidelines | Not a content rule per se; risk-acknowledgment only. Account already under scrutiny means future notifications would be aggressively investigated. | N/A | NONE |

### 1.2 Metadata Guidelines (the gate that killed AI Money Moves)

| Rule # | KDP Rule | Evidence | Verdict | Risk |
|---|---|---|---|---|
| M-1 | Title + subtitle combined < 200 characters | Title: `The ADHD Advantage` (18 chars). Subtitle: `An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm, and Thrive with ADHD` (76 chars). Combined with separator: 96 chars. Well under 200. | PASS | NONE |
| M-2 | Title — no generic keyword repetition | Title is 3 words, no repetition. | PASS | NONE |
| M-3 | Title — no other titles/authors/trademarks | "ADHD" is a generic medical acronym (not a trademark); "Advantage" is a generic word. Note: there is an existing book "The ADHD Advantage" by Dale Archer, M.D. (2015). This is a same-title collision, not a trademark — KDP allows non-trademarked title matches, but it could reduce discoverability and create reader confusion. **Not a compliance violation per current KDP rules**, but worth flagging. | PASS (compliance) / AT_RISK (commercial) | LOW |
| M-4 | Title — no sales-rank claims ("bestselling", etc.) | Title contains none. | PASS | NONE |
| M-5 | Title — no promotional terms ("free", etc.) | Title contains none. | PASS | NONE |
| M-6 | Title — no placeholder/HTML/bundled language | Clean. | PASS | NONE |
| M-7 | Subtitle — same rules as title | Subtitle: "An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm, and Thrive with ADHD." No promotional terms, no "$X/month" income claims, no "Complete Guide", no year stamp, no "Free", no trademarks. The "90-Day Plan" promise is delivered concretely in Chapter 15 (verified `expanded-part4.md` and `pdftotext` output: "How the 90-Day Plan Works", "Managing Setbacks in the 90-Day Plan"). | PASS | NONE |
| M-8 | Keywords — no unrelated content / other authors / sales rank / promotional / misleading / HTML | All 7 slots reviewed: Slot 1 `late diagnosed adult adhd women men newly` (41) — relevant. Slot 2 `executive function dysfunction working memory` (45) — relevant. Slot 3 `rejection sensitive dysphoria RSD emotional` (43) — relevant; RSD content is in Ch 10 (`expanded-part3.md:362+ glossary entry`). Slot 4 `adhd burnout overwhelm shutdown paralysis` (41) — relevant. Slot 5 `neurodivergent neurodiversity audhd masking` (43) — relevant; Ch 3B covers masking. Slot 6 `time blindness task initiation procrastination` (46) — relevant; Ch 5 covers time blindness, Ch 4 covers task initiation. Slot 7 `hyperfocus dopamine motivation adhd brain` (41) — relevant; Ch 12 is hyperfocus. **No trademarks** (vs. AI Money Moves which had ChatGPT/Etsy/Canva/Midjourney), **no promotional terms**, **no other authors**, **no sales rank claims**, **no HTML**. | PASS | NONE |
| M-9 | Keywords — no repeated title words | Title words = "The", "ADHD", "Advantage". Slot 1 contains "adhd" (REPEATED), Slot 4 contains "adhd" (REPEATED), Slot 7 contains "adhd" (REPEATED). KDP's rule is fuzzy here — Amazon's documentation says avoid words "already in your title and subtitle" but `adhd` appears in subtitle ("Thrive with ADHD") AND in 3 keyword slots. **This is a real compliance gap.** Best practice for KDP rejection-sensitive accounts: remove "adhd" from at least slots 1, 4, and 7 since "ADHD" is in both title and subtitle. The overlap doesn't typically cause keyword rejection on its own (it's wasted indexing space), but for an account already on probation, **trim it to be safe**. | AT_RISK | MEDIUM |
| M-10 | Author name — no HTML, pen names allowed but must not impair buying decisions | Author: `Rayan` (single name). Pen names are explicitly allowed by KDP. Single mononym is unusual but not prohibited. **Note**: a single-name author with no clinical credentials writing on a medical condition (ADHD) creates a credibility cue that is harmless under KDP rules but could amplify "poor customer experience" complaints if reviewers question authority. The book's repeated "I am not a clinician" disclaimers are the legal shield for this. | PASS | LOW |
| M-11 | Description — no contact info | Grep clean. No email/phone/URL in description. | PASS | NONE |
| M-12 | Description — no reviews/quotes/testimonials | None present. | PASS | NONE |
| M-13 | Description — no requests for reviews | None present. | PASS | NONE |
| M-14 | Description — no advertisements | None present. | PASS | NONE |
| M-15 | Description — no time-sensitive info | "2026" not mentioned in description; no dates. | PASS | NONE |
| M-16 | Description — no prices/availability | None present. | PASS | NONE |
| M-17 | Description — no spoilers | N/A — non-fiction. | N/A | NONE |
| M-18 | Description — no keywords/tags | Description is prose, not keyword-stuffed. | PASS | NONE |
| M-19 | Description — promotional CTA "Scroll up and grab your copy today" | `AMAZON-LISTING.md:102, 131` contains: `Scroll up and grab your copy today. Your ADHD brain has been waiting for this.` Amazon's description rules prohibit "promotional language" (`free`, `bestselling`) but **direct CTAs like "scroll up and grab your copy" are extremely common in Amazon book descriptions and not flagged in current KDP guidelines as violations**. They are not "promotional" in the prohibited sense (which targets free/discount/bestseller claims). However, in a high-scrutiny review post AI Money Moves, an aggressive reviewer could flag this as borderline. Optional softening: replace with `If this resonates with you, this book is the next step.` | PASS (literal) / AT_RISK (review-defensive) | LOW |
| M-20 | Categories — relevant, no misleading placement | Primary: Health, Fitness & Dieting > Mental Health > ADHD. Secondary: Self-Help > Personal Transformation. Both directly match book content. | PASS | NONE |
| M-21 | Series field | Optional; not used. | N/A | NONE |

### 1.3 Cover Guidelines

| Rule # | KDP Rule | Evidence | Verdict | Risk |
|---|---|---|---|---|
| CV-1 | JPEG or TIFF (eBook) | `ADHD-Advantage-Cover-eBook.jpg` is JFIF JPEG. | PASS | NONE |
| CV-2 | Ideal 2560h × 1600w | File metadata: `1600x2560`. Exactly meets ideal. | PASS | NONE |
| CV-3 | Aspect ratio ≥ 1.6:1 | 2560 ÷ 1600 = 1.6. Meets minimum exactly. | PASS | NONE |
| CV-4 | 72 DPI minimum, 300 PPI recommended | File metadata: `density 300x300`. Exceeds recommendation. | PASS | NONE |
| CV-5 | RGB color space | Standard JPEG with `components 3` — RGB. (No CMYK profile flag.) | PASS | NONE |
| CV-6 | Max 50 MB | eBook cover: 0.26 MB. Wrap PDF: 0.68 MB. Both far under limit. | PASS | NONE |
| CV-7 | White/light backgrounds need 3-4 px medium gray border | Cover background: cream/off-white (light cream `#F4ECE0` approx). Inspecting eBook cover image: there IS a thin terracotta-orange decorative inner-rectangle border, but no medium-gray border at the outer edge as KDP specifies for light covers. **This is a real compliance gap.** KDP's stated reason: covers blend into white storefront backgrounds. The terracotta inner frame doesn't satisfy the rule because the outer pixels are still the cream background that blends with Amazon's white surfaces. **Fix**: add a 3–4 pixel medium-gray (#888888 or similar) outermost border to both eBook JPEG and Wrap PDF. This will not be a hard rejection, but it triggers a "your cover may be hard to see" warning during upload, which on a flagged account could attract review attention. | AT_RISK | MEDIUM |
| CV-8 | Cover text accurately reflects content | eBook cover text: "The ADHD Advantage / 90-DAY PLAN / An Adult's Guide to Rewire Focus, Beat Overwhelm, and Thrive with ADHD / by Rayan". **Discrepancy**: cover says "An Adult's **Guide** to Rewire Focus..." but KDP metadata subtitle says "An Adult's **90-Day Plan** to Rewire Focus...". The "90-DAY PLAN" appears as a standalone tagline above the subtitle on the cover, but the literal subtitle text on the cover differs from the listing subtitle. **This is a cover-vs-metadata mismatch.** KDP's policy: cover text must "accurately reflect content" — this is technically still accurate (book IS a guide AND a 90-day plan), but a reviewer could interpret this as the cover and listing not matching. **Fix recommended**: either (a) update cover layout so the subtitle line reads exactly "An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm, and Thrive with ADHD" matching the metadata, or (b) accept that "Guide" and "90-DAY PLAN" together convey the same idea and rely on KDP's tolerance for cover/metadata variation. For a flagged account, fix it. | AT_RISK | MEDIUM |
| CV-9 | No customer reviews on cover | None. | PASS | NONE |
| CV-10 | No "Free" on cover | None. | PASS | NONE |
| CV-11 | No prices on cover | None. | PASS | NONE |
| CV-12 | No promotional language on cover | eBook cover text reviewed in full: clean. Wrap (paperback) back-cover text: "The ADHD Advantage is a practical, compassionate, step-by-step system for adults who are newly diagnosed, self-identified, or simply exhausted by systems never built for how they think. Inside this book is a complete 90-day plan to rebuild focus, beat overwhelm, and work with the brain you actually have — not the one the world keeps asking you to pretend to have. — A dedicated chapter for women readers. — Strategies for Rejection Sensitive Dysphoria. — US healthcare navigation for adults. — A concrete 90-day action plan. *Written by Rayan — lived experience, no gatekeeping.*" No promotional terms, no prices, no reviews, no "bestseller". Phrase "no gatekeeping" is colloquial but not promotional in KDP's sense. | PASS | NONE |
| CV-13 | Wrap PDF — paperback dimensions valid | PDF page count: 1, page size sufficient for 531-page book trim. Spine width visible in mockup; readable spine title "THE ADHD ADVANTAGE" with author "RAYAN" at base. Wrap dimensions 4074×2775 per task brief — KDP cover calculator dependent on trim size and page count; not independently verifiable here. | PASS (assumed correctly calculated) | LOW |

### 1.4 AI Content Disclosure

| Rule # | KDP Rule | Evidence | Verdict | Risk |
|---|---|---|---|---|
| AI-1 | "AI-generated" text MUST be disclosed at upload (post Sept 2023) | The book is described in INTEGRATION-LOG.md and editorial artifacts as a 4-phase editorial pass with substantial AI-drafted content that was then human-edited. KDP's distinction: AI-GENERATED = AI created the text → MUST disclose. AI-ASSISTED = editing/refining/brainstorming → NO disclosure required. The dividing line for "drafted by AI then edited by human" is not crisply defined in KDP's published policy. | AT_RISK | CRITICAL |
| AI-2 | "AI-assisted" — editing/refining/brainstorming → no disclosure | If the human editor's involvement was substantial (rewriting voice, adding original lived-experience anecdotes, fact-checking, restructuring), KDP's "AI-assisted" category may apply. If the AI generated the prose and the human only polished, KDP's "AI-generated" requirement applies. | See Section 3 | CRITICAL |

### 1.5 Manuscript Build Quality (avoiding C-4 "Poor Customer Experience")

| Rule # | KDP-Adjacent Quality | Evidence | Verdict | Risk |
|---|---|---|---|---|
| Q-1 | TOC matches actual chapters | Built PDF TOC verified: includes Ch 3B "If You're a Woman Reading This" at p. 85. PUBLISH-GATE BLOCKER 3 (Ch 3B missing from TOC) appears RESOLVED. | PASS | NONE |
| Q-2 | Subtitle on cover page matches listing subtitle | Built PDF page 1 (verified via Read tool image): subtitle is "An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm, and Thrive with ADHD" — matches AMAZON-LISTING.md subtitle. PUBLISH-GATE BLOCKER 2 (old subtitle hardcoded) appears RESOLVED. | PASS | NONE |
| Q-3 | Editorial-notes blocks stripped from shipped PDF | Grep of expanded-* files for "Editorial Notes / Next Review Questions / Version 1 - Ready for Review" returns 0 hits across all 5 files. Built PDF pdftotext: no leaked editorial-marker headings observed. PUBLISH-GATE BLOCKER 1 appears RESOLVED. | PASS | NONE |
| Q-4 | ISBN placeholders in front matter | Built PDF front matter still shows `ISBN: 978-X-XXXXXXX-XX-X (Paperback)` and `ISBN: 978-X-XXXXXXX-XX-X (eBook)`. **These placeholders WILL print as visible text on the copyright page if not replaced.** KDP auto-assigns ISBNs only if the user does not provide one and only for the relevant format — but the placeholder text "978-X-XXXXXXX-XX-X" is bizarre to readers and will draw "is this a real book?" reactions. **This is a Poor Customer Experience risk.** | FAIL | HIGH |
| Q-5 | Crisis resources ("988", Crisis Text Line) present | Built PDF: 988 mentioned 3 times across the book (Ch 1 callout, back-matter resource section). The expanded copyright-page extended disclaimer (lines 14-29 of expanded-part1.md including Veterans Crisis Line, Trevor Project, SAMHSA, full liability disclaimer) was NOT carried into the built PDF — front matter shows only a brief educational/medical disclaimer. The back-matter disclaimer at expanded-backmatter.md:407+ DOES make it into the PDF. Liability coverage is adequate but reduced from intended. | PASS (literal compliance) / AT_RISK (regression from intended) | LOW |
| Q-6 | Fictional case study disclosure visible to readers | Built PDF copyright page: `All names used in case studies are fictional. Any resemblance to actual persons is coincidental.` Present. Multiple chapter case studies (Marcus, Priya, Daniel, Sofia, Anjali, Nisha, Jamie, Christopher, Tamara, Devon) headed "### Real Story:" — reader-facing language "Real Story" combined with "fictional names / composite" disclosure once at front and once at expanded-part1.md:292 ("*Name and identifying details are fictional. The pattern is composite and real.*"). The "Real Story" framing is a slight tension — these are presented as drawn from real patterns/composite cases, not literal real people. The disclosure is adequate but a hostile reader could complain. | PASS | LOW |
| Q-7 | Specific medication names with disclaimers | Ch 14 names Adderall, Vyvanse, Dexedrine, Ritalin, Concerta, Focalin, Strattera, Wellbutrin, Intuniv, Kapvay, Qelbree. Each is contextualized as Schedule II / clinically prescribed, with explicit pre-section disclaimer (`expanded-part4.md:643`) instructing reader to consult clinician. KDP allows medication discussion in non-clinician self-help; this is well-handled. | PASS | LOW |
| Q-8 | Two different "Sofia" characters | NARRATIVE-AUDIT flagged: Sofia 26 (Ch 5) vs. Sofia 29 (Ch 13). Continuity glitch, not a KDP violation but a reader-confusion vector that, on a flagged account, could feed a "poor customer experience" complaint. | PASS (compliance) / AT_RISK (review) | LOW |
| Q-9 | Marcus age 32 → 33 across book | Conclusion has Marcus at 33 after Ch 3 introduces him at 32. Explained as time passage but visible inconsistency. | PASS | LOW |

---

## Section 2 — Anti-Pattern Check (AI Money Moves Lessons)

| AI Money Moves trigger | Pattern present in ADHD Advantage? | Evidence |
|---|---|---|
| Subtitle income claims ("$1,000-$5,000/Month", "$X/month", "$X to $Y") | NO | ADHD Advantage subtitle is health-outcome framing, not income. Grep across all manuscript files returns 0 hits for `$.*month` style patterns in title/subtitle/description. |
| "Side Hustles" in title or subtitle | NO in title/subtitle/description. **Used in body chapter (Ch 13: "ADHD Entrepreneurs and Side Hustlers")** | Body usage is contextual to ADHD-friendly work models, not a sales pitch or get-rich-quick framing. The Ch 13 content emphasizes risk management, sustainable scoping, and explicitly warns against overcommitment. The phrase appears 14 times in expanded-part4.md (chapter content) and is appropriately contextualized. NOT a metadata/cover trigger; LOW risk. |
| "Playbook for [year]" pattern | NO | No year stamp anywhere in title/subtitle/description/cover. |
| "Free AI Tools" or any "free [X]" promise | NO in title/subtitle/description/cover | "Free" appears in body text only in legitimate factual contexts ("Cold Turkey Blocker — Free version available", "Focusmate is free or low-cost") — these are accurate product descriptions, not promotional book hooks. ADDITUDEMAG.com is described as having "both free and paid content". None of these are KDP-prohibited because they describe third-party products, not the book itself. |
| "Complete beginners are turning..." pattern | NO | Description language is empathetic ("you have read the articles, you have tried the planners") not aspirational/income transformation. |
| Trademark stuffing in keywords (ChatGPT, Etsy, Canva, Midjourney) | NO | Zero trademarks in any of the 7 keyword slots. Verified character-by-character: all 7 slots are descriptive non-branded terms (clinical/lay ADHD vocabulary). |
| Promotional language in cover ("free", "bestselling") | NO | Cover front and back inspected visually; clean. |
| Sales-rank claims | NO | Description, title, subtitle, cover — all clean. |

**Verdict on anti-patterns**: ADHD Advantage **does not exhibit the AI Money Moves trigger profile**. The metadata is structured around clinical ADHD vocabulary, not money/promotion. Side hustle content is in chapter body where it's contextually appropriate, not in metadata.

---

## Section 3 — Edge Cases & Judgment Calls

### 3.1 AI Content Disclosure — what to select at upload

**Context**: The book has AI-drafted sections that were human-edited. KDP's binary upload form forces a choice.

**Reasoning**:
- KDP's published distinction (post-Sept 2023): "AI-generated" = AI created the text/images/translations and you are uploading it. "AI-assisted" = AI was used for editing, refining, or brainstorming, but the underlying creative work is yours.
- The phrase "AI-drafted then human-edited" sits in the gray zone. The conservative reading: if AI produced the first-draft prose that survives in the final book, that is "AI-generated" and must be disclosed.
- Since the user's account is already under elevated scrutiny, **the conservative path is the correct one**. Disclosing is allowed and does not block publication; failing to disclose AI-generated content and being later detected creates a **second compliance violation** on a flagged account, which is far worse than disclosing.

**Recommendation**: At upload, select **"Yes, contains AI-generated content"** for text, and provide the brief explanation field (e.g., "AI-assisted drafting with substantial human editorial revision, fact-checking, and original lived-experience anecdotes incorporated by the author"). KDP does NOT publish a list or label books based on this; it is a back-end attestation Amazon uses for policy enforcement. Disclosing does not hurt sales or visibility. Hiding it on a flagged account could be lethal.

### 3.2 "Poor Customer Experience" risk for a 132K-word lived-experience book by a non-clinician

**Risk profile**:
- The book is substantive (132,159 words is well above the threshold for "stub content" complaints).
- The author admits non-clinician status repeatedly ("I am not a clinician", verified in 4 separate locations: front matter, Introduction Note to Reader, Ch 14 medication-section preamble, back-matter repeated disclaimer).
- Citations are real and traceable per CITATION-VERIFICATION.md.
- The "90-Day Plan" promise IS delivered concretely in Chapter 15.
- Description matches manuscript content (women's chapter, RSD section, US healthcare nav, comorbidities — all verified present).

**Residual risk**: A single hostile reader could file a "poor customer experience" complaint based on:
- (a) Non-clinician author writing a book that includes detailed medication discussion (Ch 14). This is legally and KDP-compliantly handled, but a complaint is still possible.
- (b) "Real Story" framing of fictional composite cases. The disclaimer is present but not adjacent to each story.
- (c) Two characters named Sofia (Ch 5 vs. Ch 13) with different ages — minor but visible.
- (d) Marcus age 32 → 33 across the book.

**Mitigation strength**: Strong. The book has redundant legal disclaimers, real citations, and substantive content. The probability of a successful "poor customer experience" complaint that survives Amazon review is LOW. The probability that one is FILED is moderate given the topic (mental health is a complaint-magnet category).

### 3.3 Mental health content with medication mentions and self-help framing

**KDP allows** non-clinician self-help books to discuss medication. The book's handling is conservative and well-disclaimered:
- Ch 14 opens with an explicit pre-section disclaimer saying not to make medication decisions based on the book.
- Specific medications are described in clinical/scientific context, not in "this is what worked for me, you should take it" terms.
- Crisis resources (988, Crisis Text Line, Veterans Crisis Line, Trevor Project, SAMHSA) appear in the back matter.
- The book repeatedly directs readers to qualified prescribing clinicians.

**No KDP violation found** in the medication content. The risk here is liability (which the author/publisher disclaims) not KDP compliance.

### 3.4 RSD framing as non-DSM diagnosis

The book treats Rejection Sensitive Dysphoria (RSD) as a cornerstone concept (Ch 10) while acknowledging in the glossary entry (`expanded-backmatter.md:362`) that RSD is "not a recognized DSM-5-TR diagnosis" and that the "99% of adults with ADHD" claim is "a clinical impression rather than an epidemiological finding." This epistemic-honesty caveat is genuine compliance protection.

**No KDP violation**. Risk is academic-clinician 2-star reviews, not removal.

---

## Section 4 — Account Health Risk Assessment

**Context**:
- AI Money Moves Kindle eBook is BLOCKED as of 2026-04-22 (3 days ago).
- Paperback for AI Money Moves still in review.
- Appeal email drafted but not yet resolved.
- Account has not received a strike beyond the AI Money Moves block (per session memory).

**Question 1: Is uploading ADHD Advantage NOW safe?**

**Risk if upload now (today, 2026-04-25)**:
- Amazon's content review systems likely flag accounts with active blocks or pending appeals for closer review of subsequent uploads. This is industry-standard fraud/abuse detection — a publisher with a fresh BLOCKED book attempting another upload three days later draws attention.
- ADHD Advantage's metadata is materially clean (anti-pattern check above) and content is substantive, but it will be reviewed under heightened scrutiny.
- The borderline items in this audit (Q-4 ISBN placeholders, CV-7 missing gray border, CV-8 cover/metadata subtitle drift, M-9 keyword "adhd" repetition) are individually small but collectively give a reviewer a list of nits to flag. Each one becomes a reason for the reviewer to delay or escalate.

**Risk if upload after AI Money Moves resolution**:
- Successful appeal → account returns to baseline scrutiny. ADHD Advantage upload reviewed normally.
- Denied appeal → account remains flagged but stable; risk of NEW upload triggering full account review is lower than the risk of uploading WHILE an appeal is in motion (Amazon may interpret a new upload during appeal as evasion of the active investigation).

**Question 2: Could a second upload trigger additional account scrutiny?**

**Yes**, plausibly. Amazon's seller and KDP enforcement teams are known to escalate accounts with pattern signals (multiple uploads, content changes during active investigation). A second book upload during an active appeal is not prohibited, but it is a flag.

**Question 3: Recommended timing**

**WAIT** for AI Money Moves appeal resolution before uploading ADHD Advantage. Specifically:
1. Allow appeal to resolve (typically 5-15 business days; AI Money Moves rejection was 2026-04-22, so appeal could resolve any time between now and ~2026-05-13).
2. While waiting, **fix the items in Section 5 below** that are within the user's control.
3. Once appeal resolves (either way), upload ADHD Advantage with all fixes applied. The "appeal resolved" state — even if denied — gives Amazon's systems a closed state to evaluate ADHD Advantage against, rather than treating it as concurrent with an open dispute.

**Exception**: If the user has independent reason to believe the appeal will take 4+ weeks AND ADHD Advantage launch timing matters commercially, an upload now is acceptable provided ALL Section 5 fixes are applied first. The audit's strong preference is still to wait.

---

## Section 5 — Final Audit Verdict

### Overall Verdict: **NEEDS WORK**

The book is **substantively compliant** and **does NOT exhibit the AI Money Moves rejection pattern**. The metadata is clinical, the description is honest, the cover is clean, the manuscript is substantive (132K words). The PUBLISH-GATE blockers from 4 days ago appear to be RESOLVED in the current built PDF.

However, on a flagged account, **the small items matter**. The following are real compliance gaps or compliance-adjacent quality issues that should be fixed before uploading.

### Action List (priority order)

**MUST-FIX before upload (CRITICAL or HIGH risk)**

1. **[Q-4 — HIGH] Replace ISBN placeholders in front matter.**
   - Current state: `ISBN: 978-X-XXXXXXX-XX-X (Paperback)` and `ISBN: 978-X-XXXXXXX-XX-X (eBook)` are visible on the copyright page of the built PDF.
   - Fix: Either populate with real ISBNs (KDP-assigned or self-purchased) before generating final PDF/DOCX, OR remove the ISBN lines entirely from front matter and let KDP imprint the assigned ISBN at the back of the book.
   - File to edit: `expanded-part1.md:33-34` and rebuild PDF/DOCX.

2. **[AI-1 / AI-2 — CRITICAL] Decide AI disclosure answer at upload.**
   - Recommendation per Section 3.1: select **"Yes, contains AI-generated content"** with a short explanation noting substantial human editorial work. Conservative disclosure on a flagged account is the correct call.

**SHOULD-FIX before upload (MEDIUM risk)**

3. **[CV-7 — MEDIUM] Add 3-4 px medium-gray border to cover.**
   - Current: light cream background blends with Amazon's white storefront.
   - Fix: regenerate eBook JPEG and Wrap PDF with outermost 3-4 px medium-gray (#888888) border per KDP cover guideline.
   - Files to edit: `generate_cover.py` (add border step before export), regenerate `ADHD-Advantage-Cover-eBook.jpg` and `ADHD-Advantage-Cover-Wrap.pdf`.

4. **[CV-8 — MEDIUM] Reconcile cover subtitle with listing subtitle.**
   - Current cover: `An Adult's GUIDE to Rewire Focus, Beat Overwhelm, and Thrive with ADHD` (with "90-DAY PLAN" as separate decorative tagline).
   - Listing subtitle: `An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm, and Thrive with ADHD`.
   - Fix: change cover subtitle line to match listing exactly: `An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm, and Thrive with ADHD` (drop the separate "90-DAY PLAN" tagline OR keep it AND update the line below to match listing). Both eBook cover and Wrap need the change.

5. **[M-9 — MEDIUM] Trim repeated `adhd` from keyword slots.**
   - Current: slots 1, 4, 7 all contain `adhd`. The word appears in title and subtitle. KDP's published guidance: do not repeat title/subtitle words in keywords (wasted indexing).
   - Fix proposals:
     - Slot 1: `late diagnosed adult women men newly` (35 chars, removes `adhd`)
     - Slot 4: `burnout overwhelm shutdown paralysis stuck` (41 chars, removes `adhd`)
     - Slot 7: `hyperfocus dopamine motivation flow brain` (40 chars, removes `adhd`)
   - File to edit: `AMAZON-LISTING.md:19, 22, 25` (Slots 1, 4, 7).

**NICE-TO-HAVE before upload (LOW risk, judgment calls)**

6. **[M-19 — LOW] Soften the description CTA.**
   - Current: `Scroll up and grab your copy today. Your ADHD brain has been waiting for this.`
   - Optional softer version: `If this resonates with you, this book is the next step.`
   - Not required for compliance; defensive on a flagged account.

7. **[Q-8 / Q-9 — LOW] Fix or accept narrative continuity glitches.**
   - Two Sofias (Ch 5 / Ch 13). Marcus 32 → 33. Already accepted by NARRATIVE-AUDIT as ignorable.

### Account Timing Recommendation

**WAIT for AI Money Moves appeal resolution before uploading ADHD Advantage.** Reasoning per Section 4. While waiting, fix the items above.

If the user must upload now, items 1, 2, 3, 4, 5 above are mandatory. Item 6 is recommended.

### Confidence statement

If items 1-5 are fixed AND the user waits for AI Money Moves appeal resolution, ADHD Advantage upload is **GO with high confidence**.

If items 1-5 are NOT fixed, ADHD Advantage upload is **NEEDS WORK** — material gaps remain that, on a high-scrutiny account, can stack up to a Customer Experience or metadata flag even though no individual item is alone fatal.

If the user uploads NOW with items 1-5 unfixed during an active AI Money Moves appeal, the audit verdict is **NO-GO** — too many small risk vectors against an already-elevated scrutiny baseline.

---

**Audit complete. Upload decision belongs to the author. The compliance gaps are real but tractable.**
