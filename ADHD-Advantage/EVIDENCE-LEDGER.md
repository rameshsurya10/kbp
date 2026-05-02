# EVIDENCE LEDGER — The ADHD Advantage Pre-Upload Verification

**Verifier role:** Final evidence gate. Verify every prior-specialist claim against direct file evidence.
**Date:** 2026-04-27
**Account state:** AI Money Moves BLOCKED 2026-04-22; one mistake on this upload could cascade.
**Methodology:** `pdftotext -layout` on built PDF, `grep -n` against markdown sources, Pillow pixel sampling on cover.
**Files inspected (with hashes available on request):**
- `ADHD-Advantage-KDP.pdf` (built artifact, 531 pages, 1,095,829 bytes)
- `ADHD-Advantage-Cover-eBook.jpg` (1600×2560 RGB, 265,036 bytes)
- `expanded-part1.md`, `expanded-part2.md`, `expanded-part3.md`, `expanded-part4.md`, `expanded-backmatter.md`
- `AMAZON-LISTING.md`, `generate_cover.py`
- Prior reports: `COMPLIANCE-AUDIT.md`, `PLATFORM-RISK-ANALYSIS.md`, `LEGAL-FINAL-CHECK.md`, `SKEPTIC-REVIEW.md`

---

## 1. PER-CLAIM VERIFICATION TABLE

| # | Source | Claim | Evidence | Verdict | Severity |
|---|--------|-------|----------|---------|----------|
| 1 | Skeptic | Built PDF missing legal disclaimers that exist in MD source | PDF page 2 has only short disclaimer; "I am not a licensed clinician", 988, Crisis Text Line, "Individual results vary", liability limit absent from copyright page (only present at end of book) | **VERIFIED** | **CRITICAL** |
| 2 | Skeptic | Cover-page hyphenation breaks "AD-VANTAGE" and "Over-whelm" | PDF page 1 literally renders `THE ADHD AD‐ / VANTAGE` and `Beat Over‐ / whelm,` | **VERIFIED** | **HIGH** |
| 3 | Skeptic | TOC missing page numbers for chapters 3, 7, 10, 11 | Confirmed in PDF TOC: 03, 07, 10, 11 lack page numbers; 3B has 85 (so the bug is "long titles wrapping" — page numbers fall off when title wraps) | **VERIFIED** | **HIGH** |
| 4 | Skeptic | Marcus is "software engineer" in parts 1-3 + backmatter, "software ARCHITECT" in part 4 | Confirmed at part1:975, part2:191, part3:241 (engineer); backmatter:39 (senior engineer); part4:214 (architect) | **VERIFIED** | **MEDIUM** |
| 5 | Skeptic | Part 1 line 113 says "the same plan I use with coaching clients" | Exact quote at expanded-part1.md:113 | **VERIFIED** | **MEDIUM** |
| 6 | Skeptic | Backmatter line 109 recommends Dale Archer's "ADHD Advantage" | expanded-backmatter.md:109 reads `**The ADHD Advantage by Dale Archer, M.D.**` | **VERIFIED** | **MEDIUM** |
| 7 | Skeptic | TOC entry "13 ADHD ENTREPRENEURS AND SIDE HUSTLERS" | PDF TOC line: `13   ADHD ENTREPRENEURS AND SIDE HUSTLERS         420` | **VERIFIED** | **HIGH (account context)** |
| 8 | Skeptic | "Cured" still appears at part4 line 1329 | grep finds `expanded-part4.md:226` ("I'm not cured") and `:1329` ("Not one day cured") | **PARTIAL** | **LOW** |
| 9 | Compliance Auditor | ISBN placeholders 978-X-XXXXXXX-XX-X visible on copyright page | PDF page 2 literal render: `ISBN: 978-X-XXXXXXX-XX-X (Paperback)` and `(eBook)` | **VERIFIED** | **HIGH** |
| 10 | Compliance Auditor | Cover-vs-listing subtitle drift ("Guide" vs "90-Day Plan") | Cover renders "AN ADULT'S GUIDE TO REWIRE FOCUS"; listing says "An Adult's 90-Day Plan to Rewire Focus" | **PARTIAL** | **MEDIUM** |
| 11 | Compliance Auditor | Keyword slots 1, 4, 7 contain "adhd" (which is in title) | Exact slot 1: `late diagnosed adult adhd women men newly`; slot 4: `adhd burnout overwhelm shutdown paralysis`; slot 7: `hyperfocus dopamine motivation adhd brain` | **VERIFIED** | **MEDIUM** |
| 12 | Compliance Auditor | Cover lacks 3-4px medium gray border for light background | Pillow shows ~248,244,235 cream to outermost edge; only thin 2px amber decorative line at offset 60px (RGB 224,191,172, NOT gray) | **VERIFIED** | **MEDIUM** |
| 13 | Legal Compliance | Ch 10 RSD chapter has NO crisis-resources callout | grep `988\|Crisis Text` against expanded-part3.md returns ZERO matches; chapter 10 spans lines 680–1153 with no 988/911/crisis-line callout box at top | **VERIFIED** | **HIGH** |
| 14 | Legal Compliance | "Real Story" case studies lack inline fictional disclosures | Part 1 Real Stories DO have inline disclosures (lines 292, 308, 646, 662, 989, 1007); Part 2/3/4 Real Stories DO NOT have inline disclosures (16+ instances rely only on blanket front-matter line 29) | **PARTIAL** | **MEDIUM** |
| 15 | Legal Compliance | No "Schedule II rules vary by state" disclaimer | Schedule II appears at part4:665 and :771; neither says "rules vary by state" — only `confirm with any telehealth platform...what their current...practice is in your state` | **VERIFIED** | **MEDIUM** |

---

## 2. DIRECT QUOTES FOR EACH VERIFIED CLAIM

### Claim 1 (CRITICAL) — Built PDF strips expanded disclaimer

**Markdown source `expanded-part1.md` lines 14–27 contains:**
> Line 16: "This book is for general educational and informational purposes only. It is not medical advice... **The author is not a licensed physician, psychiatrist, psychologist, or other licensed clinician.**"
>
> Line 22: "**Individual results vary.** Strategies that work for one person may not work for another. **No outcome is guaranteed.** **To the fullest extent permitted by law, the author and publisher disclaim any liability** for loss, injury, or damage..."
>
> Line 25: "**988 Suicide & Crisis Lifeline** (US) — call or text 988"
> Line 26: "**Crisis Text Line** — text HOME to 741741..."

**PDF page 2 (copyright page) actually contains ONLY:**
> "The information in this book is for educational purposes only and does not constitute medical advice. ADHD is a medical condition that should be diagnosed and treated by qualified healthcare professionals. The strategies described in this book are intended to complement, not replace, professional medical care.
>
> All names used in case studies are fictional. Any resemblance to actual persons is coincidental.
>
> Printed in the United States of America
>
> ISBN: 978-X-XXXXXXX-XX-X (Paperback)
> ISBN: 978-X-XXXXXXX-XX-X (eBook)
>
> First Edition: 2026"

**Where the expanded disclaimer DOES appear in the PDF:** lines 18,978–18,994 of extracted text — i.e. **at the very end of the book** (backmatter), AFTER the conclusion. A KDP reviewer using "Look Inside" sees the front matter, not the backmatter. **The legal scaffolding LEGAL-FINAL-CHECK certified as PRESENT is in fact missing from the customer-visible front of the book.**

This confirms `generate_book.py` is using a hardcoded short copyright page rather than reading from `expanded-part1.md`. **This is the single highest-stakes finding in the ledger.**

---

### Claim 2 — Cover-page hyphenation

**PDF page 1, exact rendering (with `pdftotext -layout`):**
```
THE ADHD AD‐
  VANTAGE

An Adult's 90-Day Plan to Rewire Focus, Beat Over‐
                     whelm,
             and Thrive with ADHD


                 BY RAYAN
```

The Unicode soft hyphen (U+2010) `‐` is breaking "ADVANTAGE" and "Overwhelm" mid-word. This is the FIRST internal page a KDP reviewer or "Look Inside" customer sees.

---

### Claim 3 — TOC missing page numbers

**PDF TOC, exact rendering:**
```
01   WHAT ADHD ACTUALLY IS (AND WHAT IT ISN'T)        14
02   THE ADHD BRAIN SCIENCE MADE SIMPLE              38
03   YOUR ADHD PROFILE—FINDING YOUR STRENGTHS AND CHALLENGES        ← NO PAGE NUMBER
3B   IF YOU'RE A WOMAN READING THIS                   85
04   WHY WILLPOWER DOESN'T WORK FOR ADHD (AND WHAT DOES)         151
05   THE TIME BLINDNESS FIX                          174
06   BUILDING YOUR FOCUS ENVIRONMENT                 195
07   THE ADHD TASK SYSTEM—GETTING THINGS DONE WITHOUT BURNOUT        ← NO PAGE NUMBER
08   ADHD AT WORK—THRIVING IN ANY JOB                286
09   THE ADHD MORNING ROUTINE THAT ACTUALLY STICKS         308
10   EMOTIONAL REGULATION—RSD, OVERWHELM, AND THE DYSREGULATED        ← NO PAGE NUMBER
11   ADHD AND RELATIONSHIPS—COMMUNICATION AND CONNECTION        ← NO PAGE NUMBER
12   HYPERFOCUS—YOUR SECRET WEAPON                 399
13   ADHD ENTREPRENEURS AND SIDE HUSTLERS         420
14   MEDICATION, THERAPY, AND TOOLS—WHAT ACTUALLY HELPS         444
15   YOUR 90-DAY ADHD RESET PLAN                   473
```

**Pattern:** chapter titles that wrap to two lines lose the trailing page number. Confirmed for **4 chapters: 03, 07, 10, 11**. Skeptic claim was exact.

---

### Claim 4 — Marcus job continuity failure

| Location | Quote | Job |
|---|---|---|
| `expanded-part1.md:975` | "**Marcus, 32, software engineer.** Marcus was diagnosed a year ago, at 31..." | software engineer |
| `expanded-part2.md:191` | "Marcus is a 32-year-old **software engineer** who was diagnosed with ADHD a year ago, at 31..." | software engineer |
| `expanded-part3.md:241` | "Marcus had been a **software engineer** for seven years when his manager put him on a performance improvement plan." | software engineer |
| `expanded-part4.md:214` | "Marcus, a 32-year-old **software architect**, had been diagnosed with ADHD a year earlier, at 31..." | **software architect** |
| `expanded-backmatter.md:39` | "Marcus is **thirty-three** now. He is still at the same software company, **still a senior engineer**..." | senior engineer (and aged up) |

5/5 claim points confirmed. The Part 2 and Part 4 framings are nearly identical sentence skeletons with only the job title differing — exactly as Skeptic described.

---

### Claim 5 — "Coaching clients" line

**`expanded-part1.md:113` exact quote:**
> "This book is a system. A practical, specific, real-world system built for how your brain actually works — not how you wish it worked, not how your productivity app assumes it works, but how it genuinely, biologically, neurologically functions. Chapter 15 distills the whole system into a 90-day plan — three 30-day phases, week-by-week, **the same plan I use with coaching clients** — that you can start executing against tomorrow."

This contradicts the front matter (line 16) which states "**The author is not a licensed physician, psychiatrist, psychologist, or other licensed clinician.**" Coaching is non-clinical, but the line implies a paying coaching practice nowhere else evidenced.

---

### Claim 6 — Dale Archer same-title recommendation

**`expanded-backmatter.md:109` exact quote:**
> "**The ADHD Advantage by Dale Archer, M.D.**
> Focuses specifically on the entrepreneurial, high-performance, and professional advantages of ADHD characteristics. Excellent complement to this book; particularly strong on case studies of successful ADHD entrepreneurs and professionals."

Identical title. Recommended by an MD. In the same book's resources list. Reader confusion vector confirmed.

---

### Claim 7 — "SIDE HUSTLERS" in TOC

**PDF TOC line 13 exact rendering:**
> `13   ADHD ENTREPRENEURS AND SIDE HUSTLERS         420`

**Body chapter heading at `expanded-part4.md:324`:**
> `## CHAPTER 13: ADHD ENTREPRENEURS AND SIDE HUSTLERS`

Given AI Money Moves was BLOCKED in the same niche (side hustles), this is a textual collision a reviewer scanning the flagged account's history will spot.

---

### Claim 8 — "Cured" status

`grep -n -i "cured" expanded-part4.md` returns:
- **Line 226:** `"I'm not cured," Marcus said after three months of this approach. "I still lose time to rabbit holes..."`
- **Line 1329:** `That is the frame. You are an adult running a system for an ADHD brain. Not forever in crisis. Not forever in rehab. Not one day cured. Just — an adult, running a system...`

**Verdict — PARTIAL:** Skeptic's claim is technically TRUE (the word "cured" appears at line 1329), but the SEMANTIC claim that this is a problematic "cure" implication is REFUTED. The line 1329 usage is "**Not one day cured**" — i.e., the author is *denying* that ADHD gets cured. This is consistent with the disclaimer architecture, not in violation of it. Line 226's "I'm not cured" was the actual issue and Legal Compliance fix was correctly targeted there. Line 1329 should NOT be changed without breaking the rhetorical structure of the conclusion.

---

### Claim 9 — ISBN placeholders

**PDF page 2 exact text:**
> ISBN: 978-X-XXXXXXX-XX-X (Paperback)
> ISBN: 978-X-XXXXXXX-XX-X (eBook)

Source: `expanded-part1.md:33-34` ("ISBN: 978-X-XXXXXXX-XX-X (Paperback) / ISBN: 978-X-XXXXXXX-XX-X (eBook)").
The placeholder pattern propagated unchanged into the shipped artifact. A "Look Inside" reader sees draft markers in the literal worst spot.

---

### Claim 10 — Cover-vs-listing subtitle drift

**Cover (rendered by `generate_cover.py:127-131`):**
> "· 90-DAY PLAN ·"
>
> "AN ADULT'S **GUIDE** TO REWIRE FOCUS,
> BEAT OVERWHELM,
> AND THRIVE WITH ADHD"

**Listing `AMAZON-LISTING.md:7`:**
> "An Adult's **90-Day Plan** to Rewire Focus, Beat Overwhelm, and Thrive with ADHD"

**PDF title page (page 1):**
> "An Adult's **90-Day Plan** to Rewire Focus, Beat Overwhelm, and Thrive with ADHD" (rendered with hyphenation breaks per Claim 2)

**Verdict — PARTIAL:** The drift is real, but it is mitigated by the cover ALSO showing "· 90-DAY PLAN ·" as a tagline above the subtitle. So the cover does communicate the 90-day plan concept — it just uses "GUIDE" as the noun in the formal subtitle line. Still, the formal subtitle word differs (Guide vs Plan), and Amazon's metadata-vs-cover consistency check could flag it. **Compliance Auditor's claim is verified in spirit but the cover does carry the "90-DAY PLAN" tagline so the drift is partial, not absolute.**

---

### Claim 11 — Keyword slots contain "adhd"

**`AMAZON-LISTING.md:18-26` exact slots:**
```
Slot 1: late diagnosed adult adhd women men newly       ← contains "adhd"
Slot 2: executive function dysfunction working memory
Slot 3: rejection sensitive dysphoria RSD emotional
Slot 4: adhd burnout overwhelm shutdown paralysis       ← contains "adhd" + "overwhelm" (in subtitle!)
Slot 5: neurodivergent neurodiversity audhd masking
Slot 6: time blindness task initiation procrastination
Slot 7: hyperfocus dopamine motivation adhd brain       ← contains "adhd"
```

Title is "The ADHD Advantage" → KDP backend keyword convention is **do not repeat words from title/subtitle** because Amazon already indexes those. Slots 1, 4, 7 violate this convention. Slot 4 additionally contains "overwhelm" which appears in the subtitle ("Beat Overwhelm"). The line above the table at `AMAZON-LISTING.md:16` literally says "No trademarks, no promotional language ('free', 'bestseller'), **no words repeated from title/subtitle**" — so the listing **self-contradicts** its own stated rule.

---

### Claim 12 — Cover border

**Pillow pixel sampling on `ADHD-Advantage-Cover-eBook.jpg` (1600×2560):**
```
offset=  0px  RGB ≈ (246, 242, 233)  ← cream
offset=  1px  RGB ≈ (248, 244, 235)  ← cream
offset=  5px  RGB ≈ (248, 244, 235)  ← cream
offset= 50px  RGB ≈ (249, 245, 236)  ← cream
offset= 60px  RGB ≈ (224, 191, 172)  ← thin amber line (1-2px)
offset= 65px  RGB ≈ (248, 244, 235)  ← cream
offset=100px  RGB ≈ (247, 243, 234)  ← cream
```

**Cover spec from `generate_cover.py:84-87`:**
```python
draw.rectangle(
    [frame_inset, frame_inset, W - frame_inset, H - frame_inset],
    outline=AMBER + (80,), width=2
)
```

The cover has only a 2px amber decorative line inset 60px from the edge. **No medium gray outermost border** at any position. RGB (224, 191, 172) is a warm amber/peach — chroma is far from gray. Compliance Auditor's claim that the cover lacks the recommended 3-4px medium gray border is correct. (Note: light cream cover on Amazon white background can blend visually without an outer dark frame — this was Compliance Auditor's exact concern.)

---

### Claim 13 — Ch 10 RSD has no crisis-resources callout

`grep -n "988\|Crisis Text" expanded-part3.md` → **0 matches.**

Chapter 10 in `expanded-part3.md` spans lines **680–1152**. The chapter opens at line 680 with the heading, then prose about emotional dysregulation. The word "crisis" appears 8 times within Ch 10 (lines 801, 861, 871...) but only as metaphor ("interpersonal crisis", "RSD crisis protocol"). **There is no boxed "If you are in crisis: call 988" callout** at the top of the chapter that discusses RSD spikes, suicidal ideation territory, and self-harm-adjacent emotional content.

For a chapter that explicitly covers a feeling described as "almost impossible to inhabit" (`part3.md:769`) and includes language about "she hates you, you are about to be fired, the friendship is over" (`part3.md:793`), the absence of a crisis-line callout is a real omission. Legal Compliance was right.

---

### Claim 14 — Real Story inline disclosures

**Part 1 (HAS inline disclosures):**
- Line 292: `*Name and identifying details are fictional. The pattern is composite and real.*`
- Line 308: `*Name and identifying details are fictional.*`
- Line 646: `*Name and identifying details are fictional.*`
- Line 662: `*Name and identifying details are fictional.*`
- Line 989: `*Name and identifying details are fictional.*`
- Line 1007: `*Name and identifying details are fictional.*`

**Part 2 (DOES NOT have inline disclosures):**
- Line 189 "Real Story: Marcus" — straight to prose, no fictional disclosure
- Line 531 "Real Story: Darius" — straight to prose, no fictional disclosure
- Line 547 "Real Story: Sofia" — straight to prose, no fictional disclosure
- Line 900 "Real Story: Jamie" — straight to prose, no fictional disclosure
- Line 914 "Real Story: Christopher" — straight to prose, no fictional disclosure
- Line 1246 "Real Story: Tamara" — straight to prose, no fictional disclosure
- Line 1266 "Real Story: Devon" — straight to prose, no fictional disclosure

**Part 3 (DOES NOT have inline disclosures):**
- Lines 239, 257, 1075, 1089, 1595, 1617 — all open straight to prose

**Part 4 (DOES NOT have inline disclosures):**
- Lines 212, 230, 520 — all open straight to prose

**Verdict — PARTIAL:** Legal Compliance's claim is mostly TRUE — 13 of 19 Real Stories (parts 2/3/4) lack inline disclosures. Part 1's first 6 do have them. The book relies on the front-matter blanket line (`expanded-part1.md:29`: "All names used in case studies and examples throughout this book are fictional...") for the rest. Whether this is sufficient is a judgment call — but Legal Compliance's observation that the inline pattern is inconsistent is verified.

---

### Claim 15 — Schedule II state-variation disclaimer

**Schedule II appears 2× in `expanded-part4.md`:**

Line 665:
> "stimulants are Schedule II controlled substances, which reflects their abuse potential in contexts of non-medical use. For adults with genuine ADHD who take stimulants as prescribed, the dynamic is different..."

Line 771:
> "DEA flexibilities issued during the COVID-19 public health emergency temporarily allowed prescribing Schedule II controlled substances via telehealth without a prior in-person exam... confirm with any telehealth platform... what their current controlled-substance prescribing practice is **in your state**, and what will happen if rules tighten mid-treatment."

Line 771 mentions "your state" but in the context of telehealth platform practices, NOT a "Schedule II rules vary by state" disclaimer. **Verdict VERIFIED** — there is no general "controlled substance regulations vary by state" disclaimer of the kind a healthcare-content compliance review would request. The closest analog is `CH14-HEALTHCARE-NAVIGATION.md:31` which mentions PMHNP scope-of-practice variation, but that's about clinician licensure, not Schedule II rules.

---

## 3. NEW ISSUES FOUND DURING VERIFICATION (NOT IN PRIOR REPORTS)

### NEW-1 — Ch 3 ("YOUR ADHD PROFILE") page number is missing AND so is the Part Two header in TOC

While verifying TOC, I noticed Ch 3 has no page number, AND between Ch 3 and Ch 3B the part header "PART ONE: UNDERSTANDING YOUR ADHD BRAIN" appeared above Ch 1 (line 88 of TOC). But there is **no clear visual separator between Ch 3B (page 85) and the next part header "PART TWO: THE FOCUS SYSTEM"**. The TOC structure works but is layout-fragile — three of the missing-page-number chapters (3, 7, 10, 11) are precisely the chapters with the longest titles (32, 33, 34, 32 chars + dash + subtitle clause). The bug is: when the chapter title wraps in the TOC layout, the right-aligned page number gets pushed off-line. This is a `generate_book.py` layout bug, not just isolated typos.

### NEW-2 — Cover script subtitle is hardcoded inconsistent with PDF title page

`generate_cover.py:127-131` hardcodes:
```python
subtitle_lines = [
    "AN ADULT'S GUIDE TO REWIRE FOCUS,",
    "BEAT OVERWHELM,",
    "AND THRIVE WITH ADHD",
]
```

But the PDF title page renders "An Adult's **90-Day Plan** to Rewire Focus...". So the **cover script and book script disagree about the subtitle**. Both files exist in the same folder, both reference the same book, but they hardcode different copy. This is a process bug — there is no single source of truth for the subtitle. (The "· 90-DAY PLAN ·" tagline above the subtitle on the cover partially papers over this, but the discrepancy is structural.)

### NEW-3 — Author publisher mark "R" colophon implies a publisher that does not exist

`generate_cover.py:148-157` draws a small "R" inside an amber circle on the bottom-right of the cover, and the same on the wrap. Convention: this is the publisher imprint mark. There is no publisher — Rayan is self-publishing through KDP. **The mark creates a false implication of a small press.** A skeptical reader Googles it, finds nothing, files a 1-star review about a fake publisher. Skeptic mentioned this in passing (Reason 5 line 98). I want to formally promote it: **the colophon should be removed, OR the inside cover should disclose "Independently published by Rayan."** No prior specialist made this an explicit fix item.

### NEW-4 — Cover Wrap subtitle does NOT include "90-DAY PLAN" tagline at all

Reviewing `generate_cover.py:244-255` (paperback wrap), the wrap front cover includes the same "· 90-DAY PLAN ·" tagline at y=1500. **Good — tagline IS present on the wrap.** This issue is null. (Removing this from the new issues list — keeping for transparency that I checked.)

### NEW-5 — Built PDF page count is 531 pages, copyright 2026

`pdfinfo` confirms 531 pages and copyright year 2026 — consistent with cover script's spine width calculation (`generate_cover.py:411` "Spine width: 1.33" (for 531 pages cream B&W)"). No drift.

### NEW-6 — Two different "Marcus" stories in part3 vs other parts

`expanded-part3.md:239` introduces a Real Story headed "**The Engineer Who Stopped Fighting His Brain**" with a 7-year-tenure software engineer Marcus on a PIP. This is a *different* episode-arc from `expanded-part2.md:191` (also Marcus, also software engineer, but no PIP mentioned). Reader following Marcus across the book sees: same age, same diagnosis story, but different stakes (no-PIP in P2 → PIP in P3 → senior engineer in backmatter). Combined with Skeptic's Marcus-architect issue, **Marcus's narrative arc has 3 distinct contradictions across 5 mentions**, not 1 as Skeptic framed.

### NEW-7 — PDF text says "BY RAYAN" on title page, AMAZON-LISTING.md author field says "Rayan"

PDF page 1 renders `BY RAYAN` (uppercase). AMAZON-LISTING.md:10 says `Rayan`. Cover script renders `RAYAN` (uppercase) on cover. KDP requires the author name field to **exactly match** the cover/title-page rendering. Capitalization is forgiven on Amazon's side, but consistency between cover, title page, and listing is a quality signal. Minor but noted — KDP listing author field should be entered as "Rayan" (sentence case) to match how it'd appear in the customer-facing listing.

### NEW-8 — `manuscript-*.md` files (older) coexist with `expanded-*.md` files (newer)

The folder contains both:
- `manuscript-part1.md` (2026-04-14, 50,738 bytes)
- `expanded-part1.md` (2026-04-21, 239,770 bytes)

These are two versions of the same content. If `generate_book.py` accidentally pulls from `manuscript-*.md` instead of `expanded-*.md`, the disclaimer regression becomes much more dangerous (it could explain why front-matter is short — perhaps the build script reads the older shorter manuscript). **A focused look at `generate_book.py`'s file-input list is required before next build.** Compliance-Audit and Skeptic both noted the disclaimer regression but did not pin it to source-file selection in the build pipeline.

---

## 4. CROSS-CLAIM CONTRADICTIONS

### Contradiction A — Legal Compliance vs. Skeptic on disclaimer presence

- **LEGAL-FINAL-CHECK** certifies "5-layer legal defense PRESENT" with line citations into `expanded-part1.md` and `expanded-backmatter.md`.
- **SKEPTIC-REVIEW** counters that "Layers 1, 2, 3, and 5 are partially missing from the built PDF front matter."
- **Evidence verdict:** Skeptic is correct. The disclaimers exist in markdown source but do not all appear in PDF front matter — they only appear at the end of the book. Legal Compliance audited the source, not the artifact. **For a flagged account, only the artifact matters.**

### Contradiction B — Compliance Auditor LOW vs. Skeptic MEDIUM on Marcus continuity

- **COMPLIANCE-AUDIT** Q-8/Q-9 graded Marcus job inconsistency as "LOW reader-confusion."
- **SKEPTIC-REVIEW** counters that this is "MEDIUM and an AI-fingerprint."
- **Evidence verdict:** Skeptic is correct. 5/5 Marcus mentions confirmed; 3 distinct narrative arcs found (NEW-6); the structural template + job rotation across chapters is precisely the AI-confabulation pattern KDP automation scans for. **MEDIUM is the correct severity** for a flagged account.

### Contradiction C — Compliance Auditor PASS on disclaimer regression

- **COMPLIANCE-AUDIT** Q-5 graded disclaimer regression as "PASS (literal compliance) / AT_RISK (regression)."
- **SKEPTIC-REVIEW** marks this as a misclassification and the highest-stakes finding.
- **Evidence verdict:** Skeptic is correct. The regression is FAIL on a flagged account. PASS is the wrong grade given LEGAL-FINAL-CHECK's "upper quartile" claim explicitly hinges on the missing layers being present.

### Contradiction D — Platform Risk 75% recovery odds vs. Skeptic

- **PLATFORM-RISK-ANALYSIS** estimates 75% recovery odds.
- **SKEPTIC-REVIEW** estimates the unfavorable bucket is closer to 25–30% (i.e., recovery odds 70–75%).
- **Evidence verdict:** Cannot be verified without the AIMM appeal outcome. The 75% figure is based on a probability scenario tree (40% best + 35% expected + 15% bad metadata = 90% favorable, 10% unfavorable) that does NOT incorporate the PDF artifact issues uncovered in Skeptic's review. If the artifact issues are factored in, the favorable bucket should be re-weighted DOWN. Verdict: **UNVERIFIABLE in absolute terms (depends on Amazon's reviewer pool); but Platform Risk's 75% is internally optimistic given the artifact-vs-source diff.**

### Contradiction E — Compliance Auditor M-9 keywords vs. listing self-statement

The listing at line 16 states: "No trademarks, no promotional language, **no words repeated from title/subtitle**." Yet slots 1, 4, 7 contain "adhd" (in title) and slot 4 contains "overwhelm" (in subtitle). The listing **contradicts itself**. Compliance Auditor flagged the keyword issue but did not call out that the listing's own preamble already promised the correction. **This makes the fix mandatory rather than optional — leaving it as-is exposes the listing's stated rule.**

---

## 5. FINAL EVIDENCE-BASED ASSESSMENT

### Evidence-backed percentage

| Verdict | Count | % |
|---|---|---|
| ✅ VERIFIED | 11 | 73% |
| ⚠️ PARTIAL (verified in spirit, qualified on details) | 3 | 20% |
| ❌ REFUTED | 0 | 0% |
| 🟡 UNVERIFIABLE | 0 | 0% |
| Sub-total verified-or-partial | **14 / 15** | **93%** |
| Sub-total fully fantasy | 1 (Claim 8 line 1329 specific characterization) | 7% |

**Of the 15 critical claims, 14 are evidence-backed (11 fully + 3 partially).** The prior specialists, particularly Skeptic, did real verification work. The one weakness was Claim 8 (the line 1329 "cured" issue) — a substring match without semantic context. Line 1329 says "**Not** one day cured" — which is the *opposite* of the claim that it perpetuates a "cure" narrative.

### Are any specialists making claims they cannot support?

- **Legal-Final-Check:** YES. Certified the 5-layer defense PRESENT based on source-file inspection, not artifact verification. Adjustment needed: re-certify against rebuilt PDF only.
- **Compliance-Auditor:** PARTIAL. Q-5 disclaimer regression and Q-8/Q-9 continuity glitches were graded too low. Other claims (TOC alignment, ISBN placeholders, keywords, cover border) were verified accurately.
- **Platform-Risk-Analysis:** OPTIMISTIC. The 75% recovery odds doesn't factor in the artifact issues. Adjust to 60–70% if artifact issues unfixed; 75–80% if all 9 P1 fixes shipped.
- **Skeptic-Review:** STRONGEST. 14 of 15 claims verified or partially verified. Line 1329 was the only substring-match weakness. Otherwise rigorous.

### Final upload recommendation (evidence-based)

**DO NOT UPLOAD UNTIL:**

1. **CRITICAL — Claim 1:** Rebuild PDF so expanded disclaimer (with "I am not a licensed clinician", 988, Crisis Text Line, "Individual results vary", liability cap) appears on copyright page (page 2), NOT only at end of book. Verify by `pdftotext` extraction.
2. **HIGH — Claim 2:** Disable soft-hyphenation on PDF title page so "ADVANTAGE" and "Overwhelm" render unbroken.
3. **HIGH — Claim 3:** Repair TOC layout so all 4 wrapped-title chapters (3, 7, 10, 11) get their page numbers.
4. **HIGH — Claim 9:** Strip ISBN placeholders from front matter — replace with real KDP-assigned ISBNs (post-upload) or omit lines entirely.
5. **HIGH (account-context) — Claim 7:** Rename Ch 13 to drop "SIDE HUSTLERS" given AIMM-blocked niche overlap.
6. **HIGH — Claim 13:** Add 988/Crisis Text Line callout box at top of Ch 10.
7. **MEDIUM — Claim 4 / NEW-6:** Reconcile Marcus job (engineer vs architect) and arc across 5 mentions.
8. **MEDIUM — Claim 5:** Remove or reframe "the same plan I use with coaching clients" line.
9. **MEDIUM — Claim 6:** Remove Dale Archer same-title book from resources list.
10. **MEDIUM — Claim 11:** Strip "adhd" from keyword slots 1, 4, 7 (listing self-contradicts current state).
11. **MEDIUM — Claim 12:** Add 3-4px medium gray outermost border to cover.
12. **MEDIUM — Claim 14:** Add inline `*Name and identifying details are fictional*` line under each Real Story in parts 2, 3, 4 (13 instances).
13. **MEDIUM — Claim 15:** Add "Schedule II controlled-substance regulations vary by state — verify current rules with your prescriber and state board" disclaimer near part4:665.
14. **MEDIUM — Claim 10:** Reconcile cover subtitle "Guide" with listing subtitle "90-Day Plan" — pick one and ship that everywhere.
15. **MEDIUM — NEW-2:** Make subtitle a single-source variable used by both `generate_book.py` and `generate_cover.py`.
16. **LOW — NEW-3:** Remove "R" colophon from cover OR add "Independently published by Rayan" to copyright page.
17. **LOW — Claim 8:** Leave line 1329 as-is. The "Not one day cured" rhetorical structure is consistent with disclaimer architecture.

**Re-verification trigger:** After fixes 1-15 applied, re-run this Evidence Ledger end-to-end against the rebuilt PDF. Item 1 (front-matter disclaimer rebuild) is the SINGLE most critical fix — verify by:
```bash
pdftotext -layout -f 2 -l 4 ADHD-Advantage-KDP.pdf - | \
  grep -E "988|Crisis Text|licensed clinician|Individual results vary"
```
Should return matches in the page 2-4 range, not only the page 510+ range.

---

**Verifier:** EvidenceQA Reality-Check Agent
**Verification date:** 2026-04-27
**Total claims audited:** 15
**Evidence-backed (verified or partial):** 14 / 15 (93%)
**Critical findings unaddressed by prior specialists:** 1 (Claim 1 disclaimer regression — Skeptic surfaced, Legal-Final-Check missed)
**Re-test required:** YES — after items 1–15 applied to a rebuilt artifact, NOT to source markdown alone.
