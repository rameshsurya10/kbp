# Cover Design Direction — PTCB® Exam Prep 2026-2027

**Author of critique:** UI Designer (design-system + KDP-cover lens)
**Date:** 2026-05-26
**Companion to:** `COVER-BRIEF.md`, `COMPLIANCE-CHECKLIST.md`, `RESEARCH-BLUEPRINT.md`
**Account context:** Elevated scrutiny posture — every design choice is also a risk-management choice.

---

## 1. Critique of the Current Spec

The current brief is a B+ in concept and a C+ in execution. It's compliance-safe and category-appropriate, but several visual decisions will weaken the cover specifically at the place buyers see it first: the **160-pixel-tall Amazon thumbnail**.

### What works

- **Type-only direction is the right strategic call.** Mometrix uses illustrated badges and it cheapens them; Ascencia is type-driven and reads as the more "credible textbook." For an elevated-scrutiny account in healthcare, restraint is a moat, not a limitation.
- **Deep teal `#1F4E5F` is well-chosen.** It sits visibly distinct from Mometrix-cyan, Ascencia-navy, and Test Prep Books warm-cream. On an Amazon results grid, it will *not* color-blend with the top 5 BSR thumbnails. That's a real differentiation win.
- **Brick red `#B5483A` as a year-badge accent** is the strongest single move in the brief. Year currency is the #1 buying signal in this niche (per Pain Point #1 in the research), and a single high-contrast accent draws the eye exactly where you need it.
- **Warm off-white `#F4EFE6` instead of stark white** signals "textbook, not paperback novel." Subtle and correct.
- **Banning gradients, metallics, drop shadows, illustrations** — all defensible. Each thing you don't add is a thing that can't fail the bot-scan or trigger "low-quality" review.

### What's risky

1. **Title hierarchy is unclear at thumbnail scale.** The brief specifies "PTCB®" on one line and "EXAM PREP" on another, both at 96–110pt. At 160px thumbnail height, two stacked oversized lines + a year badge + a 4-line subtitle + a 4-line spec ladder + author name = **six competing focal regions**. Buyers will see noise, not message. The current brief is designed for the 8.5×11 print cover and forgets the Amazon listing image is the actual point of sale.

2. **"Inter Display Semibold" is the wrong weight for the title.** Semibold (600) on Inter at 100pt on a deep-teal background will look thin and digital — closer to a SaaS landing page than a textbook. Title weight on academic test-prep covers is consistently 700–900 (Ascencia uses near-black weight, Cirrus uses bold serif). Recommend bumping to **Inter Black (900)** or **Manrope ExtraBold (800)** for the title only, then dropping back to Semibold for the subtitle. This also helps thumbnail legibility.

3. **The spec ladder ("7 Full-Length Tests / 1,200+ Questions / 200 Drug Profiles / DSCSA Federal Law") on the front cover is a visual liability.** It's correct *content-wise* — these are the spec lines buyers filter on — but boxing them on the front competes with the title and clutters the thumbnail. Two of the four lines (DSCSA Federal Law, drug profiles) are illegible below 200px and will look like gray smudges. Move 2 of them to the back cover; keep at most 2 on the front, large, as the "spec proof" beneath the year badge.

4. **The year badge as a rectangle is generic.** Every indie 2026-2027 book on KDP right now is doing the same brick/red/orange rectangle. Test Prep Books does it. Ascencia does it. Hartwell and Hudson (indie competitors in research, slots 8 and 9) do it. To differentiate, change the **shape, not the color**. See Direction B below.

5. **No visual hook in the upper-left quadrant.** F-pattern eye-tracking research on Amazon thumbnails is consistent: buyers scan upper-left → upper-right → diagonal down. The current brief places PTCB® at the top-left, but nothing visually anchors that quadrant — no rule line, no color block, no graphic counterweight. The eye slides past.

6. **Author name placement (bottom-right) is fine but the weight (Inter Medium 28pt) is too quiet.** For a pen name with no review base, the author name reads as background. That's fine for an established author. For Marina Kalb (no prior books, no Author Central yet), the cover should treat the author name as a **signature, not an afterthought** — slightly bolder, slightly more weight, even if smaller. Compare: Test Prep Books prints author names at near-equal authority to the subtitle.

7. **The subtitle is too long.** Four lines ("A Pharmacy Technician / Certification Study Guide / Aligned to the New PTCE / Content Outline (January 2026)") is print-cover thinking, not thumbnail thinking. Compress to **two lines, max**. The detail belongs in the Amazon listing copy, not the cover.

8. **Missing: a visual signal of "current edition."** Beyond the year badge, nothing on the cover says "this is the new version." Top competitors (Ascencia 9th, Test Prep Books 11th) put the edition number in their visual hierarchy. We're 1st edition under a new pen name, which is fine — but consider replacing edition language with a **"NEW: 2026 PTCE Outline" ribbon or rule** that does the work without claiming authority we don't have.

### What's missing

- **Bleed-safe-zone diagram.** The brief gives wrap dimensions but no internal safe-zone math. KDP rejects covers where text falls in the 0.125" bleed or within the 0.25" inside-margin. Spec it.
- **Spine width recalculation rule.** Brief mentions "recalc if page count differs from 380" but doesn't give the formula. Add: `spine_width_inches = page_count × 0.00225` for B&W white paper. Cream paper is 0.0025.
- **Dark mode / Kindle Paperwhite preview test.** Kindle e-ink renders teal as muddy mid-gray. Test the front cover in grayscale before approving — if the title disappears against the background in B&W, the contrast ratio is wrong.
- **Print-test plan.** No mention of a KDP physical proof copy before publish. For a paperback in elevated-scrutiny posture, this is non-negotiable.

---

## 2. Three Alternative Cover Directions

Each direction is compliance-safe (passes the cover-scan checklist) and category-appropriate. They differ in *aesthetic posture*.

---

### Direction A — "Clinical Monograph"

**Mood:** Authoritative · Restrained · Pharmacy-grade
**Posture:** Lean even harder into the academic-textbook idiom. This is the safest direction and the closest cousin to the current brief, but with hierarchy and shape decisions sharpened.

**Palette**
- Primary: `#1F4E5F` (deep teal — keep)
- Secondary: `#F4EFE6` (warm off-white — keep)
- Accent: `#A8392C` (slightly deeper brick — reads more "medical reference book," less "indie KDP")

**Typography stack** (all Google Fonts)
- Title: **Manrope ExtraBold (800)** — geometric, modern, reads as confident at 200px scale
- Subtitle: **Manrope Medium (500)**
- Year + spec lines: **Inter Black (900)** for the year, **Inter Semibold (600)** for spec lines
- Author: **Manrope Semibold (600)**

**Hero element on front:** Text-only. Single horizontal rule (1.5pt, off-white) dividing the upper third (title block) from the lower two-thirds (subtitle + year badge + 2-line spec proof + author). The rule does the work of an illustration without being one.

**ASCII sketch**
```
┌────────────────────────────────────┐
│                                    │ <- 1" top margin
│                                    │
│   PTCB®                            │ <- Manrope ExtraBold, 120pt
│   EXAM PREP                        │    off-white on teal
│                                    │
│  ─────────────────────────────     │ <- horizontal rule, 1.5pt
│                                    │
│   A Pharmacy Technician            │ <- 22pt Manrope Medium
│   Certification Study Guide        │    (2 lines only)
│                                    │
│        ┌───────────────┐           │
│        │  2026 — 2027  │           │ <- brick badge, 36pt Black
│        └───────────────┘           │
│                                    │
│   1,200+ Practice Questions        │ <- 2 spec lines only
│   Aligned to the 2026 PTCE Outline │
│                                    │
│                                    │
│                     MARINA KALB    │ <- 30pt Manrope Semibold
│                                    │
└────────────────────────────────────┘
```

**Key risk to flag:** Direction A is *very* close to Ascencia's aesthetic. On an Amazon results grid where Ascencia sits at slot 2 BSR, color/composition similarity could read as derivative. Mitigation: lean on the teal (Ascencia is navy) and the Manrope geometry (Ascencia uses a humanist sans like Source Sans). The differentiation is real but narrow.

---

### Direction B — "Editorial Reference"

**Mood:** Considered · Confident · Reference-shelf
**Posture:** Move *up-market* — from "test prep" toward "professional reference book." Inspired by Wiley clinical handbooks and the Sanford Guide series. This is the highest-perceived-value direction.

**Palette**
- Primary: `#264653` (deeper, more graphite teal — less Caribbean, more clinical)
- Secondary: `#E9E2D3` (slightly warmer off-white, sand-paper textured feel)
- Accent: `#C44536` (terracotta-red, more saturated than brick — used sparingly, on year only)

**Typography stack** (all Google Fonts / free)
- Title: **IBM Plex Sans Bold (700)** — used by IBM Press, MIT Press, reads as institutional
- Subtitle: **IBM Plex Sans Medium (500)**
- Year: **IBM Plex Mono Bold (700)** — monospace year is the visual hook, signals "data, precision, currency"
- Author: **IBM Plex Sans Semibold (600)**

**Hero element on front:** **Vertical rule + monospace year date**. The visual hook is the year set in monospace (looks like a software version number — `2026-2027`) inside a tall narrow vertical accent bar on the left edge. This is a unique-on-shelf visual move; no competitor in the niche uses monospace.

**ASCII sketch**
```
┌────────────────────────────────────┐
│ ┃                                  │ <- vertical accent bar
│ ┃                                  │    (terracotta, 0.4" wide,
│ ┃  PTCB®                           │     runs full height)
│ ┃  EXAM PREP                       │ <- IBM Plex Bold, 110pt
│ ┃                                  │    off-white on graphite teal
│ ┃                                  │
│ ┃  A Pharmacy Technician           │
│ ┃  Certification Study Guide       │ <- 2 lines only
│ ┃                                  │
│ ┃                                  │
│ ┃   2026-2027                      │ <- IBM Plex Mono Bold, 48pt
│ ┃                                  │    terracotta text on teal
│ ┃                                  │
│ ┃   1,200+ Questions               │
│ ┃   2026 PTCE Outline              │
│ ┃                                  │
│ ┃                                  │
│ ┃                     MARINA KALB  │
│ ┃                                  │
└────────────────────────────────────┘
```

**Key risk to flag:** Monospace year is a strong differentiator but to a less-design-literate buyer could read as "technical/coding book" rather than "pharmacy textbook." A/B test in the Kindle thumbnail before committing. If buyers in the niche don't read the cue, fall back to Direction A.

---

### Direction C — "Botanical Pharmacopoeia"

**Mood:** Warm · Considered · Apothecary-modern
**Posture:** Hybrid — *one* very small illustration element, executed as a minimal line drawing. This is the riskiest direction and the most differentiated. It moves the cover from "test prep" toward "professional book that happens to teach test material." Reference: covers of *Goodman & Gilman's Pharmacological Basis of Therapeutics* (12th ed) or the apothecary-style covers used by Materia Medica reissues.

**Palette**
- Primary: `#2D5043` (forest-pharmacy green — distinct from every competitor in the niche)
- Secondary: `#F0E9D6` (cream parchment)
- Accent: `#B5483A` (keep the brick from the original brief, for the year)

**Typography stack** (all Google Fonts)
- Title: **Fraunces Semibold (600)** — modern serif with optical variant, dignified but warm
- Subtitle: **Inter Medium (500)** — sans-serif counterpoint to the serif title
- Year: **Inter Black (900)**
- Author: **Fraunces Medium (500)** with small-caps treatment

**Hero element on front:** Single small line-art illustration of a **mortar and pestle** OR a **eucalyptus sprig** (already in your asset library — `Mindful-Drinking-Workbook/cover/eucalyptus.png` can be repurposed), placed at ~12% canvas size, upper-right. Line-art only, single color (cream on green). The illustration is decorative restraint, not promotional.

**Why a serif on a "no-serif" brief:** The brief bans serifs because Test Prep Books uses them. Fraunces is *categorically* a different serif from Test Prep Books' Caslon-style — it has modern proportions, variable optical sizing, and a contemporary feel. This is differentiation through type history, not avoidance.

**ASCII sketch**
```
┌────────────────────────────────────┐
│                            ❦       │ <- tiny line-art element
│                                    │    (mortar/pestle or sprig)
│   PTCB®                            │
│   Exam Prep                        │ <- Fraunces Semibold, 100pt
│                                    │    cream on forest green
│   2026 — 2027                      │ <- Inter Black, 42pt brick
│                                    │
│   A Pharmacy Technician            │
│   Certification Study Guide        │
│                                    │
│                                    │
│   1,200+ Questions                 │
│   Aligned to the 2026 PTCE Outline │
│                                    │
│                                    │
│                                    │
│                     Marina Kalb    │ <- Fraunces Medium small-caps
│                                    │
└────────────────────────────────────┘
```

**Key risk to flag:** Any illustration — even a tiny abstract one — introduces ambiguity into the bot-scan and risks "appears to be a medical practitioner / claims medical authority" interpretation. The mortar-and-pestle motif is visually safe (no human figures, no PTCB logo, no badges), but for an elevated-scrutiny account this is the direction that introduces the most surface area for rejection. Also: a serif title breaks the brief's "no serif" rule. Only choose Direction C if user wants real visual differentiation and accepts a marginally higher rejection-retry risk.

---

## 3. Kindle Thumbnail Test — 100×160 px Survival Rules

At Amazon's thumbnail size (~100×160 px in search grid, ~200×320 on product page), the cover has roughly **1.2 seconds** to register before the eye moves on. Three non-negotiable rules:

### Rule 1 — Title type must occupy ≥35% of canvas height
The two-line "PTCB® / EXAM PREP" block must fill at least 35% of the total cover height. On a 1600×2560 cover, that's a minimum **896 px tall title block**. Below this, the title becomes unreadable at thumbnail. The current brief at 96–110pt is borderline; bump to **130–150pt** for the title on the master file.

### Rule 2 — Maximum 4 text elements visible on the front (not 6)
At 160px, the human eye can resolve only 3–4 distinct text regions before it gives up and moves to the next thumbnail. The four allowed elements:
1. **Title** (PTCB® EXAM PREP) — dominant
2. **Year badge** (2026-2027) — high-contrast accent
3. **One subtitle line** (compressed to a single line, max 40 characters)
4. **Author name** (small but visible)

Spec ladders (1,200+ questions, etc.) cannot survive thumbnail scale. They belong on the back cover and in the Amazon listing bullets, not on the front. If buyers can't see them, they're decoration — and decoration that clutters the title is a net loss.

### Rule 3 — Title-to-background contrast ratio must hit ≥7:1 (WCAG AAA)
For deep teal `#1F4E5F` with off-white `#F4EFE6` text, the contrast ratio calculates to ~8.4:1 — passes AAA. **But verify in grayscale**: Kindle Paperwhite and B&W search-result thumbnails render teal as a mid-gray (around #4A4A4A grayscale equivalent). Test in grayscale; if the title flattens to gray-on-gray, lighten the off-white toward `#FFFFFF` or darken the teal toward `#0F3344` until the B&W contrast also hits ≥7:1.

**Bonus rule (4):** Year badge must use a color with a hue ≥120° from the primary on the color wheel. Brick `#B5483A` against teal `#1F4E5F` is ~180° opposition — perfect contrast for the badge to pop on thumbnail. Do not let the year badge use a tint or analog of the teal.

---

## 4. Spine Design Spec (0.855" width)

At 380 pages × 0.00225 = **0.855 inches** = 61.5 px at 72dpi, or 257 px at 300dpi print resolution. This is a narrow spine. Every typographic decision is constrained by this width.

### Layout

```
TOP                                                    BOTTOM
┌──┐
│  │  ← 0.25" safe zone (top)
│  │
│  │  ┌──────────────────────────────────┐
│  │  │ PTCB® EXAM PREP   ·   2026-2027  │  ← rotated 90° clockwise
│  │  │                                  │     (reads top-to-bottom
│  │  │                                  │      when book stands
│  │  │            MARINA KALB           │      spine-out)
│  │  └──────────────────────────────────┘
│  │
│  │  ← 0.25" safe zone (bottom)
└──┘
```

### Spec

| Element | Value |
|---|---|
| Spine width | 0.855" (recalculate if page count changes: `pages × 0.00225` for B&W white paper) |
| Background | Solid `#1F4E5F` (deep teal — matches front and back) |
| Text rotation | 90° clockwise (top-to-bottom when book is shelved vertically — KDP standard) |
| Title type | "PTCB® EXAM PREP" — **Manrope Bold (700), 22pt**, off-white `#F4EFE6` |
| Year separator | Middle dot ` · ` between title and year (not a hyphen — visually cleaner at small size) |
| Year type | "2026-2027" — **Manrope Bold (700), 22pt**, brick red `#B5483A` |
| Author name | "MARINA KALB" — **Manrope Semibold (600), 16pt**, off-white, near bottom of spine |
| Safe zones | 0.25" from top and bottom edges (no text in this zone) |
| Color separations | Single-line layout, no rules or graphic elements — keeps it scannable when shelved |

**Why monochrome teal spine:** A spine that switches color from the front cover looks budget. Keep the same teal field across front + spine + back; the only color shift on the spine is the brick red on the year, which acts as a visual ID stripe.

**Avoid:** Two-line spine layouts at this width (text shrinks below readable). Decorative rules. Author photo on spine. Series-number/edition-number markers (not relevant for a 1st edition under a new pen name).

---

## 5. Back-Cover Layout — 12-Zone Grid

The back cover is 8.5×11 minus 0.125" bleed on each side = **8.25" × 10.75" live area**. The 12-zone grid divides this into a 3-column × 4-row structure with explicit purpose per zone.

```
┌──────────┬──────────┬──────────┐
│   Z1     │   Z2     │   Z3     │  Row 1 — Hook headline (Z1+Z2+Z3 merged)
├──────────┼──────────┼──────────┤
│   Z4     │   Z5     │   Z6     │  Row 2 — "Why this edition" paragraph (Z4+Z5+Z6 merged)
├──────────┼──────────┼──────────┤
│   Z7     │   Z8     │   Z9     │  Row 3 — Specs block (Z7+Z8) + Author bio (Z9)
├──────────┼──────────┼──────────┤
│   Z10    │   Z11    │   Z12    │  Row 4 — Publisher + ISBN + Barcode (Z10+Z11+Z12)
└──────────┴──────────┴──────────┘
```

### Zone-by-zone spec

| Zone | Purpose | Size (approx) | Constraints |
|---|---|---|---|
| **Z1+Z2+Z3** (Row 1 spanning) | Hook headline — "The PTCE Outline Just Changed. Your Study Guide Should Too." | Full-width × 1.8" tall | Manrope ExtraBold 32pt, off-white on teal. Two lines max. No question marks (looks promotional). No bold/underline accents. |
| **Z4+Z5+Z6** (Row 2 spanning) | Three-paragraph context block. Para 1: what changed (DSCSA growth). Para 2: what's in the book (1,200+ Qs, 200 drugs, 7 tests). Para 3: who it's for (first-time candidates + retakes). | Full-width × 3.2" tall | Manrope Medium 14pt, line-height 1.45. Off-white on teal. Indent each paragraph 0.25". No bullets in prose — keep paragraphs prose. |
| **Z7+Z8** (2/3 of Row 3) | Bulleted spec list — 5 lines. Move the spec ladder *here* from the front cover. | 5.5" × 2.4" | Use ✓ glyph (not ●, not ★). Manrope Semibold 13pt, line-height 1.5. Each bullet ≤ 50 characters. **5 specs max**: 7 practice tests / 1,200+ Qs with rationales / 200 drug profiles / DSCSA-aligned federal law / USP <797> + <800> + math. |
| **Z9** (1/3 of Row 3) | Author bio block — text only, no photo. | 2.5" × 2.4" | Manrope Medium 11pt. "MARINA KALB writes practical study guides for healthcare and certification candidates. She lives in [generic US region]." 3 lines, no credential claims (per compliance: no CPhT/PharmD assertions). |
| **Z10** (bottom-left) | Publisher info — text only, no logo. | 2.75" × 1.0" | Inter Regular 9pt. "Independently published" + "Printed in the United States". No publisher branding (pen name has no imprint). |
| **Z11** (bottom-center) | Category line — "Pharmacy Technician Certification / Test Preparation" | 2.75" × 1.0" | Inter Medium 9pt. This is the BISAC category text, mirrors what's in the KDP metadata. Helps libraries shelve correctly. |
| **Z12** (bottom-right) | ISBN + barcode. | 2.75" × 1.0" | Standard EAN-13 barcode, 1.5" wide × 1" tall. White background under barcode (scanner requirement — do NOT keep teal here). ISBN-13 number printed above barcode in Inter Regular 8pt. |

### Critical back-cover compliance rules
- **No review-stars graphic** anywhere in Z1–Z12
- **No "endorsed by", "recommended by", "official"** anywhere in any zone
- **No author photo** in Z9 (per brief; reduces visual liability for pen name)
- **No promotional badges** in Z1–Z6 ("Best!" / "#1" / "New!")
- **Barcode white background** is mandatory — bot-scanners reject covers where barcode contrast fails

### Visual hierarchy reading flow
Eye should travel Z1 (hook) → Z4 (context) → Z7 (specs proof) → Z9 (author trust) → Z12 (ISBN, last). This is the standard back-cover F-pattern for academic/reference books.

---

## 6. A+ Content Module Visual Direction (Post-Publish)

A+ Content modules appear below the product description on the Amazon listing page (post-publish only). They are 970×600px each, support up to 5 modules per ASIN. Three module mockup ideas:

### Module 1 — "What Changed in 2026" comparison table

**Layout intent:** Two-column side-by-side comparison of old vs new PTCE domain weights. Visually anchors the book's main selling point (2026 outline alignment).

**Palette:** Same as cover — `#1F4E5F` background block on left half, `#F4EFE6` background block on right half, accent `#B5483A` for the "NEW" markers on changed rows.

```
┌──────────────────────┬──────────────────────┐
│  PTCE 2024-2025       │   PTCE 2026          │
│  (off-white on teal)  │   (charcoal on cream)│
│                       │                      │
│  Medications     40%  │   Medications  35%   │
│  Patient Safety  26%  │   Patient Sfty 24%   │
│  Order Entry     21%  │   Order Entry  22%   │
│  Federal Reqs    13%  │   Federal Reqs 19% ▲ │ <- brick accent on ▲
└──────────────────────┴──────────────────────┘
```

**Rules:**
- No PTCB logo (per compliance)
- Percentages are public information; cite source in caption ("Source: PTCB PTCE Content Outline, Jan 2026")
- No "Pass guaranteed" or outcome claims

### Module 2 — "Inside the Book" spread visual

**Layout intent:** Show one realistic-looking interior page preview to give buyers a sense of layout quality (a big driver of Kindle-formatting complaints per pain point #5).

**Palette:** Same teal header strip `#1F4E5F`, cream page background `#F4EFE6`, charcoal body type `#1A1A1A`, brick accents `#B5483A` for callouts.

```
┌────────────────────────────────────────────┐
│ TEAL HEADER STRIP — "CHAPTER 4: DSCSA"     │
├────────────────────────────────────────────┤
│                                            │
│   [Cropped screenshot of a real interior   │
│    page — drug profile or practice         │
│    question with rationale — rendered as   │
│    a slightly-tilted page mockup, like a   │
│    bookstore preview]                      │
│                                            │
│   Caption: "Every practice question        │
│   includes a full rationale, not just an   │
│   answer letter."                          │
│                                            │
└────────────────────────────────────────────┘
```

**Rules:**
- Use real content from the manuscript — don't mock up fake content
- Page mockup at slight 5° tilt (book/paper feel without being skeuomorphic)
- No "click to enlarge" type promotional language

### Module 3 — "Built for the Working Candidate" three-column trust block

**Layout intent:** Three short trust signals across the bottom of the listing — "What's in the book / Who it's for / How it's verified."

**Palette:** Cream `#F4EFE6` background, teal `#1F4E5F` icons, charcoal `#1A1A1A` body text. Minimal — module 3 is a quiet closer, not a sales pitch.

```
┌─────────────┬─────────────┬─────────────┐
│   [icon]    │   [icon]    │   [icon]    │
│             │             │             │
│  1,200+     │  Working    │  Reviewed   │
│  Questions  │  Candidates │  by CPhT    │
│             │             │             │
│  with full  │  + first-   │  + PharmD   │
│  rationales │  timers     │  team       │
└─────────────┴─────────────┴─────────────┘
```

**Rules:**
- Icons must be abstract line-art (NOT realistic medical icons — no pills, no caduceus, no white coats)
- "Reviewed by CPhT + PharmD team" requires the reviewer attestation to actually exist (per compliance C.7)
- No specific numbers (test scores, pass rates) — those are outcome claims

---

## 7. Five-Competitor Cover Analysis

Detailed lessons from each cover-design move in the top-5 competitor set.

### Mometrix Secrets — *PTCB Exam Study Guide 2025-2026 (8th Ed)*

**What works:**
- Strong brand recognition through their orange/blue Mometrix color scheme — readers know Mometrix at thumbnail
- "Secrets" sub-brand carries 20+ years of test-prep equity
- Large title type fills upper 2/3 — survives thumbnail

**What doesn't:**
- Cluttered front cover with multiple badges ("Includes Mometrix Online Study Guide", "Practice Tests", "+ Bonus Materials")
- Orange + blue is high-saturation and reads as "value-tier" not "premium reference"
- Front-cover illustration of a pill bottle looks dated and stocky

**Lesson for our cover:** Brand equity is doing the heavy lifting for Mometrix. We don't have brand equity, so we cannot afford the visual clutter — restraint is mandatory. We *can* steal the lesson that title type must dominate the upper region.

### Ascencia (Trivium) — *PTCB Exam Study Guide 2026-2027 (9th Ed)*

**What works:**
- Navy + white + single accent (yellow band) — clean, scannable at thumbnail
- Title set in confident sans-serif extrabold, fills ~40% of front cover
- "9th Edition" badge top-right signals authority without claiming it
- Sub-spec ("7 Practice Tests, Drug Quick References, Math Review") sits in a colored band at the bottom, doesn't compete with title

**What doesn't:**
- Navy is the most-used color in the category — Ascencia disappears in a sea of similar navy thumbnails
- Yellow accent band reads as "study-guide" trope, slightly cheapens the cover

**Lesson for our cover:** This is the closest analog to our target aesthetic. **Steal the layout discipline (title dominant, accent band at bottom, badge top-right) but pick a different primary color** — which is exactly what the brief does with teal. Confirms the strategy.

### Test Prep Books — *PTCB Exam Study Guide 2026-2027 (11th Ed)*

**What works:**
- Warm cream + dark green palette differentiates from the navy crowd
- Serif title type signals "textbook" more strongly than sans-serifs do
- "11th Edition" in title visible from across the screen — buyers see longevity = trust

**What doesn't:**
- Cover-edge bordering and box-stacking reads as 2010-era ebook design
- Serif at thumbnail size flattens and loses character — wide serifs don't survive at 100px width
- "Includes Practice Test Questions and Detailed Answer Explanations" subtitle is too long and renders as gray smudge at thumbnail

**Lesson for our cover:** Confirms the brief's "no serif" rule — serifs lose at thumbnail. But also: warm cream + dark green is *less* common than navy + white, and that color differentiation alone gets Test Prep Books eye-attention. We use teal + cream for similar reasons.

### Cirrus — *PTCB Exam Study Guide* (multi-edition family)

**What works:**
- Cirrus uses a single visual identity (royal-blue + white + small accent triangle) across their entire test-prep line — buyers recognize the publisher instantly
- Title type set very large, only 3 lines on the entire front cover

**What doesn't:**
- Royal blue is generic and competes directly with Ascencia navy on shelf
- The accent-triangle motif is now associated with budget test-prep on KDP (lots of indies copy it)

**Lesson for our cover:** Strong visual identity beats per-cover novelty. **We need to pick a system (teal + cream + brick accent) and stick with it across any future Marina Kalb books in this niche.** That's a future-pen-name-launch lesson, not just a cover lesson.

### Caldwell/Bennett — indie KDP *PTCB Study Guide 2025-2026* (slot 6 BSR, 200–400 reviews)

**What works:**
- Bold sans-serif title in white over a deep blue field — survives thumbnail beautifully
- Author names printed at near-equal authority to the subtitle — humanizes the cover, breaks the "anonymous publisher" pattern
- "2025-2026" badge integrated into the title block, not floated separately — visual unity
- The cover **doesn't try to look like a legacy publisher** — and that authenticity is part of why it competes in slot 6 against books with 5× the marketing spend

**What doesn't:**
- Cover lacks a single visual hook beyond title — at thumbnail, looks like any of 50 similar indie covers
- "350+ Questions" line is too small to read at thumbnail — buyer has to click in to learn the spec
- Underline accents under the year are an indie-tell (legacy publishers don't underline)

**Lesson for our cover:** **Indie covers win on author-name visibility and on clean spec integration.** Steal: integrate "2026-2027" tightly into the title block instead of floating it as a separate badge (closer to Direction B's approach). Avoid: underlines, drop shadows, and rule-line accents that read as Word doc.

### Cross-competitor pattern observations

| Pattern | Frequency | Should we follow? |
|---|---|---|
| Title takes ≥35% of canvas height | 5/5 | YES — non-negotiable |
| Year-edition badge in contrasting accent color | 5/5 | YES — and use brick, not yellow/red, to differentiate |
| Illustration on front cover | 1/5 (Mometrix only) | NO — confirms type-only brief |
| Serif title type | 1/5 (Test Prep Books) | NO — confirms sans-serif brief |
| Spec ladder on front cover | 3/5 | PARTIAL — keep 1–2 spec lines, move rest to back |
| Author photo on front | 0/5 | NO — confirms text-only author brief |
| Publisher logo on front | 4/5 | N/A — we have no imprint |
| Review-stars or "bestseller" graphic | 0/5 | NO — also compliance-required |

The five-competitor analysis confirms the brief's direction is correct in macro choices. The improvements above are micro: hierarchy, weight, badge shape, thumbnail survival.

---

## Summary — Top 5 Concrete Changes to the Brief

If the user only adopts five things from this document, adopt these:

1. **Title weight up to Black/ExtraBold (700–900), not Semibold (600)** — survives thumbnail, looks textbook not SaaS
2. **Move spec ladder off the front cover** — keep at most 2 spec lines on front (1,200+ Qs and 2026 PTCE alignment); push the rest to back-cover Z7+Z8
3. **Compress subtitle to 2 lines max** — current 4-line subtitle is print-cover thinking
4. **Test all color choices in grayscale before finalizing** — Kindle Paperwhite and B&W search thumbnails are where covers actually die
5. **Pick Direction A (Clinical Monograph) for production** — closest to current brief, lowest risk, highest thumbnail survival. Reserve Direction B (Editorial Reference) as a Plan B if user wants more differentiation; reserve Direction C (Botanical Pharmacopoeia) only if user explicitly wants illustration risk

---

**Design system files this brief will produce:**
- `cover/cover-style.css` — design tokens (palette + type stack + spacing scale)
- `cover/cover-wrap.html` — wraparound layout (front + spine + back)
- `cover/cover-kindle.html` — front-only Kindle thumbnail render
- `cover/back-grid.css` — 12-zone back-cover grid system
- `cover/a-plus-modules/` — A+ Content module templates (post-publish)

**Handoff readiness:** The brief + this critique together give enough specification for a developer (or `generate_cover.py` adaptation from Calm-the-Chaos / Mindful-Drinking-Workbook pipelines) to produce the cover wrap PDF without further design clarification, assuming Direction A is chosen.
