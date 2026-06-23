# Cover Brief — PTCB Exam Prep 2026-2027

**Trim:** 8.5 × 11 paperback + Kindle thumbnail (1600 × 2560)
**Page count for spine calc:** 380 pp = spine ~0.855" (380 × 0.00225 white paper B&W)
**Cover wrap dimensions:** 17.605 × 11.25 inches (front + spine + back + 0.125" bleed each side)

---

## Design philosophy

Healthcare-academic restrained. Not flashy. Not "passing tips!" energy. Look like the book you'd buy on a recommendation from a pharmacist, not the book you'd buy because the cover yelled at you. Mometrix and Ascencia both lean clinical-blue and clean typography; Test Prep Books leans warmer. We sit between — credible enough for working pharmacists, approachable enough for first-time candidates.

## Palette

Primary: **Deep teal** — `#1F4E5F` (clinical, calm, distinct from competitor blues)
Secondary: **Warm off-white** — `#F4EFE6` (paper-like; not stark white)
Accent: **Brick red** — `#B5483A` (for "2026-2027" badge — signals currency without aggression)
Ink: **Charcoal** — `#1A1A1A` (body type, not pure black)

**No bright primary colors. No gradients. No metallics. No drop shadows on text.**

## Typography

Title (PTCB® Exam Prep): **Inter Display Semibold** (or Manrope Bold), 96–110 pt
Subtitle: Inter Regular, 18–22 pt
Year badge ("2026-2027"): Inter Black, 36 pt, in brick-red panel
Author name: Inter Medium, 28 pt
Spine: Inter Semibold, rotated 90°

**No serifs** (Test Prep Books uses serif; we differentiate). **No decorative fonts.**

## Front-cover layout (12 zones)

```
┌──────────────────────────────────┐
│                                  │ <- top margin (1")
│   PTCB®                          │ <- huge, deep teal
│   EXAM PREP                      │
│                                  │
│   ┌──────────┐                   │
│   │2026-2027 │                   │ <- brick-red badge, white text
│   └──────────┘                   │
│                                  │
│  A Pharmacy Technician           │
│  Certification Study Guide       │ <- subtitle, 18 pt
│  Aligned to the New PTCE         │
│  Content Outline (January 2026)  │
│                                  │
│  ┌─────────────────────────┐     │
│  │ 7 Full-Length Tests     │     │ <- spec ladder, in box
│  │ 1,200+ Questions        │     │
│  │ 200 Drug Profiles       │     │
│  │ DSCSA Federal Law       │     │
│  └─────────────────────────┘     │
│                                  │
│                  MARINA KALB     │ <- bottom right
│                                  │
└──────────────────────────────────┘
```

**No illustrations on front.** No stethoscopes, no pill bottles, no clipboard mockups. Type-only covers signal academic credibility. Mometrix has illustration; Ascencia does not. We don't.

## Back-cover layout

```
┌──────────────────────────────────┐
│                                  │
│  THE PTCE OUTLINE JUST CHANGED.  │ <- hook headline
│  YOUR STUDY GUIDE SHOULD TOO.    │
│                                  │
│  On January 6, 2026, the PTCB    │ <- 4 short paragraphs
│  updated the PTCE content        │
│  outline. Federal Requirements   │
│  grew from 12.5% to 18.75% —     │
│  the largest single shift in     │
│  years.                          │
│                                  │
│  ✓ 7 full-length practice tests  │ <- bulleted specs
│  ✓ 1,200+ questions with         │
│    rationales                    │
│  ✓ 200 prescribed drug profiles  │
│  ✓ DSCSA-aligned federal law     │
│  ✓ USP <797> + <800> + math      │
│                                  │
│  ┌────────────┐                  │
│  │ Author     │  Marina Kalb     │ <- author bio block
│  │ photo      │  writes practical│
│  │ (optional, │  study guides... │
│  │ small)     │                  │
│  └────────────┘                  │
│                                  │
│              ISBN | Barcode      │
└──────────────────────────────────┘
```

**No "#1", "Best", "Pass Guaranteed", or review-stars graphic.** These trigger cover-scan rejection on a flagged account.
**No PTCB logo.** Use the wordmark "PTCB®" only.
**No author photo** if uncertain about pen-name visual; text-only bio is fine.

## Spine

Vertical text reading top-to-bottom:
```
PTCB® EXAM PREP 2026-2027 · MARINA KALB
```
Same teal background, off-white text. No graphic elements.

## Kindle thumbnail (1600 × 2560)

Front-cover design only. Title visible at thumbnail size (~100 px tall) — that's why title type stays huge. Test at 100 × 160 px scale: "PTCB EXAM PREP 2026-2027" must still be legible.

## Files needed

1. `cover/cover-wrap.html` — HTML/CSS for wraparound (front + spine + back), rendered via weasyprint
2. `cover/cover-kindle.html` — front-only, rendered for Kindle JPG export
3. `cover/cover-style.css` — palette variables, type stack, layout grid
4. Optional: `cover/author-photo.png` — stock or AI-generated, 200 × 250 px

## AI cover prompt (NOT for use — text-only cover preferred)

If user later changes mind and wants an illustration element:

```
Minimalist healthcare-academic book cover. Deep teal (#1F4E5F)
background. Single small graphic element in upper-right: an
abstract line-art representation of a pill capsule, rendered in
warm off-white at ~15% canvas size, with deliberate negative
space. Type-driven design. No realistic medical imagery. No
photographs. No people. No logos. No promotional badges.
Composition: 70% empty for typography to be added in post.
Style: editorial textbook cover, not motivational poster.
```

**Recommendation: skip the illustration. Type-only is more credible in this niche.**

## Compliance audit on cover

- [ ] No "#1", "Bestseller", "Best Guide" anywhere
- [ ] No "Guaranteed Pass", "Pass on First Try", outcome claims
- [ ] No review-stars graphic, no Amazon best-seller badge
- [ ] No PTCB logo (only the wordmark PTCB® in title type)
- [ ] No endorsement language ("PTCB-approved", "PTCB-trusted")
- [ ] ® symbol present on PTCB usage
- [ ] All claims on cover match interior content
- [ ] Page count on spine matches printed page count
- [ ] ISBN matches KDP-assigned ISBN
- [ ] Spine width recalculated if final page count differs from 380

## Build approach

Reuse Calm-the-Chaos cover pipeline:
1. Copy `Calm-the-Chaos/generate_cover.py` → `PTCB-Exam-Prep/generate_cover.py`
2. Edit dimensions for 8.5×11 + page count
3. Replace HTML/CSS content per this brief
4. Run `python generate_cover.py` → outputs `cover-wrap.pdf` + `cover-kindle.jpg`
5. KDP-validate spine width once interior page count finalizes

---

## Interior Navigation Spec (added 2026-05-30 per Deep R&D Usability Patterns)

The interior is where exam-prep books are won or lost. These three features add zero per-unit cost and materially differentiate the book from competitors. Source: `research/deep-rd-usability-patterns.md` §1.

### 1. Position-based black page-edge bars (solves the Saunders color-tab problem in B&W)

Every page carries a 0.25" black band at one of 7 vertical positions on the outer page edge, indicating which Part of the book the reader is in. Position 1 (top) = Part 1; position 7 (bottom) = Part 7; back matter unbanded.

```
Page edge (outer):
┌─┐
│■│  ← Part 1 — position 1 (top)
│ │
│ │
│ │
│ │
│ │
│ │
└─┘

┌─┐
│ │
│ │
│■│  ← Part 3 — position 3
│ │
│ │
│ │
│ │
└─┘
```

When the book is closed and the reader views the outer edge from above, the bars create a visible "where am I" map at <3-second navigation speed. Same UX as Saunders NCLEX color tabs but zero color premium, zero IP risk.

**Implementation:** CSS in `kdp_style.css`:
```css
@page :first { /* part 1 */ background-position-y: 5%; }
@page :nth(n+13) { /* part 2 */ background-position-y: 20%; }
/* etc — 7 positions calibrated to body region of each Part */
```

Estimated work: 2 hours of CSS development. 0 pages added.

### 2. Running domain breadcrumb footer

Every body page footer reads in three columns:

```
Part 5 · Federal Requirements (18.75%)                                                  Section 5.3 — DSCSA                                                                    p. 178
```

This tells the reader at a glance: which domain they're in, which sub-chapter, and which page. Combined with the page-edge bars, the reader can return to any section in <5 seconds without consulting the TOC. Source: `research/deep-rd-usability-patterns.md` §3.

**Implementation:** Pandoc/weasyprint `@page` footer template. 0 pages added.

### 3. "If you have 30 minutes" Part-opener callout

Every Part opens with a 3-line callout above the main heading:

```
┌──────────────────────────────────────────────────────────────┐
│ IF YOU HAVE 30 MINUTES — Read 5.1 + 5.3 (the DSCSA shift)    │
│ IF YOU HAVE 1 HOUR — Add 5.4 (Recalls) + the chapter Qs      │
│ IF YOU HAVE A DAY — Read the full Part end-to-end            │
└──────────────────────────────────────────────────────────────┘
```

This serves Workflow Architect's "Mode Switcher" finding — readers using the book in cram mode vs. read-and-learn mode get explicit guidance per Part. Source: `research/deep-rd-candidate-journey.md` §3.

**Implementation:** Standard Markdown blockquote with CSS box styling. ~7 Part openers × ~0.15 page each = ~1 page added across the book.

---

## Typography Spec (added 2026-05-30 per Deep R&D Usability Patterns)

The Mometrix 8pt drug-name italic is the most-complained-about typography in the category. We avoid this with explicit three-weight discipline. Source: `research/deep-rd-usability-patterns.md` §2.

| Element | Font | Size | Weight | Notes |
|---|---|---|---|---|
| Body | Source Serif Pro | 11pt | Regular | 14.5pt leading |
| Headings (H1) | Inter Display | 28pt | Semibold | Part openers |
| Headings (H2) | Inter Display | 20pt | Semibold | Section numbers (5.3 etc) |
| Headings (H3) | Inter Display | 14pt | Medium | Sub-section names |
| **Drug brand names** | **Source Serif Pro** | **11pt** | **Small Caps** | **Three-weight system** |
| **Drug generic names** | **Source Serif Pro** | **11pt** | **Italic** | **Three-weight system** |
| **Drug class labels** | **Inter** | **10pt** | **Regular** | **Three-weight system** |
| Practice questions | Source Serif Pro | 11pt | Regular | Q numbers in 11pt Inter Semibold |
| Rationales | Source Serif Pro | 10pt | Regular | Indented; chapter back-ref at 9pt |
| Common Trap sidebars | Inter | 10pt | Regular | In gray-box callouts |
| Math worked steps | Source Code Pro | 10pt | Regular | Monospace for unit clarity |
| Page-edge bars | n/a | n/a | n/a | 0.25" wide × 1.5" tall, black |
| Footer breadcrumb | Inter | 8pt | Regular | Three-column |

### Margins

| Margin | Size |
|---|---|
| Gutter (inner) | 1.0" — wide enough for marginal notes by the reader |
| Outside | 0.875" — generous; reader can hold the book without thumb covering content |
| Top | 0.75" |
| Bottom | 0.875" — accommodates breadcrumb footer |

### Color discipline (B&W interior)

Use only four tints of gray to avoid Premium Color upgrade:

- **#1A1A1A** — body text (charcoal, not pure black for less retinal fatigue)
- **#666666** — secondary text (rationales, captions)
- **#CCCCCC** — table borders, Common Trap sidebar borders
- **#F5F5F5** — Common Trap sidebar background, Drug-card backgrounds

---

## Two Anti-Patterns to Write Into the Style Guide (per Deep R&D)

1. **Answer keys must follow each chapter-end Q block** — never consolidated 200 pages later. The reader needs to confirm answers within the same chapter, in the same study session. Source: `research/deep-rd-usability-patterns.md` §3.

2. **Tables must repeat headers on page break** — CSS rule `thead { display: table-header-group; }`. The single most-complained-about formatting issue in competitor exam-prep books (especially Mometrix).

---

## Kindle Build (Distinct From Print)

Per `research/deep-rd-usability-patterns.md` §4: Kindle exam-prep books are notoriously bad. Reviews of competitor Kindle versions run ~0.7 stars below paperback. This is a real differentiator.

Two genuinely different interior builds, sharing the source manuscript:

### Print build
- Two-column drug cards (Section 2.9)
- Page-edge position bars
- Marginal Common Trap callouts
- Breadcrumb footer

### Kindle build
- Single-column inline-label drug profiles (no multicol grid)
- Live external links to FDA, DEA, ptcb.org primary sources (Auditable Source Margin becomes clickable)
- Optional audio companion link in front matter
- "Part X" breadcrumb in chapter header instead of page footer
- Tables converted to definition lists where possible (better Kindle reflow)

Build pipeline: source Markdown → pandoc to two separate outputs (print PDF via weasyprint, Kindle EPUB via pandoc native). 1 additional CSS file (`kindle_style.css`) and 1 additional build script (`generate_kindle.py`).
