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
