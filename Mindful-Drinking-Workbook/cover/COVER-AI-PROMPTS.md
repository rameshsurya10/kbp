# Cover AI Prompts — The Mindful Drinking Workbook

> **2026-05-22 — RESOLVED. The cover no longer uses a baked AI text image.**
>
> KDP rejected the v1 cover because the title/subtitle/author were baked into
> the AI-generated PNG too close to the trim edge — uncontrollable. The fix:
> the title, subtitle, and author are now **live HTML/CSS text** rendered by
> `generate_cover.py`, with their distance from the trim edge enforced by the
> layout (verified at 1.26in front / 0.64in spine / 0.73in back — KDP minimum
> is 0.375in). Only the eucalyptus line-art illustration comes from the AI
> render; it was extracted to `cover/eucalyptus.png` (transparent background).
>
> **Current workflow — to change the cover:**
> - Text/colour/layout changes → edit `generate_cover.py` (`TITLE_LINES`,
>   `SUBTITLE_LINES`, palette constants, `front_cover_css`).
> - New illustration → generate a botanical line-art image (see the
>   illustration-only prompt below), extract it to `cover/eucalyptus.png` on a
>   transparent background, re-run `python3 generate_cover.py`.
> - The full-cover v2 prompts further down are kept only as a fallback if you
>   ever want to return to a single baked image. They are NOT the current path.

## Illustration-only prompt (current path)

To regenerate just the botanical element, generate at ~1000×2400 px on a plain
solid background, then key out the background to transparency:

```
A single illustrated eucalyptus sprig in clean fine-line black ink, no fill,
no shading, no color, centered on a plain white background. Minimalist
botanical line drawing, elegant and simple, slender vertical stem with
paired rounded leaves. No text, no border, no shadow.
```

Then: crop tight to the artwork, make the white background transparent, save
as `cover/eucalyptus.png`, and run `python3 generate_cover.py`.

---

## Full-cover prompts (FALLBACK ONLY — not the current workflow)

Three ready-to-paste prompts, one per palette variant. Use any AI image generator
(DALL-E 3, Midjourney v6, Imagen, Stable Diffusion XL). Generate 4 variants per
prompt, then choose the best version of each and save as:

  - `cover/variant-A-sage.png`
  - `cover/variant-B-orange.png`
  - `cover/variant-C-navy.png`

Then pick a winner and copy it to `cover/cover-final.png`. Run `generate_cover.py`.

---

## v2 — safe-zone enforced (USE THESE)

### Output specs (apply to all v2 prompts)

| Spec | Value | Why |
|---|---|---|
| **Aspect ratio** | **6.125 : 9.25** (~0.6622) | Matches the front panel of the wrap PDF *exactly*. The v1 image was 5:8 (0.625) which caused `background-size: cover` to crop 0.275" off top and bottom. Mismatch is what pushed v1 text outside the trim. |
| **Pixel dimensions** | **1838 × 2775 minimum** (300 DPI). Prefer **2450 × 3700** (400 DPI) or **3675 × 5550** (600 DPI). | Higher DPI = sharper Amazon thumbnail. |
| **Inner safe zone** | **All text and key artwork must stay inside the inner 84% horizontal × 89% vertical** of the canvas | This guarantees the rendered KDP wrap will have >= 0.5" clearance from any page edge, which is 0.375" from trim + 0.125" bleed |
| **Decorative bleed band** | Outer 8% of width / 5.5% of height can have background color, soft texture, or extension of the eucalyptus illustration — but **no text and no important visual element** | This area gets trimmed by KDP and is purely for printer bleed |
| **No template guides, no placeholder text** | No dashed lines, no grid markers, no "title goes here" labels, no fake barcode | The v1 cover was also flagged for template guides on the spine — anything that looks like a registration mark or guide must be removed |

### Variant A v2 — Sage / Cream (recommended)

```
Minimalist book cover design, aspect ratio 6.125:9.25 (vertical), 1838 pixels
wide by 2775 pixels tall.

Background: warm cream (#F4EFE6) covering the entire canvas edge to edge.
No vignette, no border, no frame.

CRITICAL LAYOUT CONSTRAINT: All text and the central botanical illustration
must sit entirely inside the inner 84% of the width and inner 89% of the
height. The outer band (about 145 pixels on left and right, 150 pixels on
top and bottom) must contain ONLY the cream background — no text, no
illustration, no decoration. This margin is non-negotiable.

Composition (top to bottom, inside the safe zone):

- Top zone (around 18% from the top): in a refined display serif (Playfair
  Display style), large near-black (#2D2D2D) text reading "The Mindful
  Drinking Workbook" set on three centered lines: "The" / "Mindful
  Drinking" / "Workbook". Font size sized so the longest line reaches no
  more than 80% of canvas width.

- Middle zone (centered vertically, around 50% from the top): a single
  illustrated eucalyptus sprig in clean fine-line black ink (#2D2D2D),
  no fill, no shading, centered horizontally, occupying about 25% of
  the canvas height. Generous space around it.

- Lower-middle zone (around 78% from the top): in a smaller serif italic
  (Playfair Italic style), color sage green (#7A8B6F), the subtitle text
  "A 90-Day Plan to Reset Your" on one line and "Relationship With Alcohol"
  on the line below, both centered. Width should be at most 75% of canvas.

- Bottom zone (around 92% from the top, well inside the safe zone): in
  elegant sans-serif (Inter Medium style), small caps, color near-black
  (#2D2D2D), centered, the author name "Hannah Beckett". Must sit at
  least 150 pixels above the bottom edge.

Style cues: calm, intentional, slightly literary, like Catherine Gray's
"The Unexpected Joy of Being Sober" meets James Clear's "Atomic Habits"
typography. Generous negative space throughout.

Avoid: alcohol imagery, glassware, wine bottles, AA imagery, sunrises,
chains, neon colors, photographic women, motivational quotes, bestseller
badges, distressed textures, dashed registration lines, fake ISBN barcodes,
guide marks, any text or illustration in the outer 8% margin.
```

### Variant B v2 — Warm Cream / Burnt Orange

```
Minimalist book cover design, aspect ratio 6.125:9.25 (vertical), 1838 pixels
wide by 2775 pixels tall.

Background: warm cream (#F0E6D2) covering the entire canvas edge to edge.

CRITICAL LAYOUT CONSTRAINT: All text and illustration must stay inside the
inner 84% width and inner 89% height. The outer band (~145 px left/right,
~150 px top/bottom) is bleed-only — no text, no illustration. Non-negotiable.

Composition:

- A single horizontal accent line in burnt orange (#B85C38), about 3 pixels
  thick, at 33% from the top — but the line must NOT extend into the outer
  8% margins. It must start at the safe-zone left boundary and end at the
  safe-zone right boundary.

- Above the line: title "The Mindful Drinking Workbook" on three centered
  lines in Playfair Display style, large, near-black (#2D2D2D).

- Below the line, centered: a single fine-line rosemary sprig in burnt
  orange, occupying about 25% of canvas height.

- Around 78% from top: subtitle "A 90-Day Plan to Reset Your" / "Relationship
  With Alcohol" in burnt orange Playfair Italic, two centered lines.

- Around 92% from top: "Hannah Beckett" in Inter Medium, small caps,
  near-black, at least 150 pixels above bottom edge.

Style: literary, intentional, slightly bookish like a Mark Manson cover.

Avoid: alcohol imagery, AA imagery, neon colors, photographic people,
text in the outer 8% margin, dashed registration lines, fake ISBN barcodes.
```

### Variant C v2 — Deep Navy / Muted Gold

```
Minimalist book cover design, aspect ratio 6.125:9.25 (vertical), 1838 pixels
wide by 2775 pixels tall.

Background: deep navy (#1B2E4A) covering the entire canvas edge to edge.

CRITICAL LAYOUT CONSTRAINT: All text and illustration must stay inside the
inner 84% width and inner 89% height. The outer band (~145 px left/right,
~150 px top/bottom) is bleed-only — no text, no illustration. Non-negotiable.

Composition:

- Around 18% from top: title "The Mindful Drinking Workbook" on three
  centered lines, cream (#F4EFE6), Playfair Display, large.

- Centered vertically: a single fine-line olive branch in muted gold
  (#C9A66B), no fill, about 25% of canvas height.

- Around 78% from top: subtitle "A 90-Day Plan to Reset Your" / "Relationship
  With Alcohol" in muted gold Playfair Italic, two centered lines.

- Around 92% from top: "Hannah Beckett" in Inter Medium, small caps, cream,
  at least 150 pixels above bottom edge.

Style: premium, intentional, hardcover-memoir aesthetic.

Avoid: alcohol imagery, AA imagery, chains, photographic people, text in
the outer 8% margin, dashed registration lines, fake ISBN barcodes.
```

### QA checklist before saving to `cover/cover-final.png`

Open the generated image and verify all of these — if any is "no", regenerate:

- [ ] Aspect ratio measures 0.66 ± 0.005 (width ÷ height). Not 0.625 (5:8).
- [ ] All four corners of the canvas show only background color for the outer
      ~8% horizontally and ~5.5% vertically.
- [ ] No text touches or crosses an imaginary frame drawn 150 px in from any edge.
- [ ] Title is one cohesive 3-line block centered horizontally, with the longest
      line ending well short of the safe-zone boundary.
- [ ] Author name is at least 150 px above the bottom edge.
- [ ] No dashed lines, no grid marks, no boxes with "ISBN" / "Barcode" / "Title"
      / placeholder labels anywhere on the image.

After QA passes, save to `cover/cover-final.png` and run:

```
cd Mindful-Drinking-Workbook && python3 generate_cover.py
```

The script will produce a corrected wrap PDF at
`output/Mindful-Drinking-Workbook-Cover-Wrap.pdf`. Visually QA that file at
100% zoom in a PDF viewer — verify no text extends into the outer 0.125" of
either the front or back panel, the spine has NO dashed guide borders, and
the back cover has NO "ISBN Barcode" placeholder.

---

## v1 — original prompts (DO NOT USE — kept for reference only)

## Universal style notes (apply to ALL three prompts)

- Output aspect ratio: 2:3 (matches 6×9 trim)
- Output size: at least 2000 × 3000 px
- Style: minimalist book cover design, clean serif typography, generous white space
- Avoid: alcohol imagery, glassware, wine bottles, AA imagery, sunrise-of-rebirth, chains, neon colors, photographic women, motivational quotes, "bestseller" badges, distressed textures, stock-photo aesthetic
- Negative prompt (for tools that accept one): "alcohol, wine glass, bottle, cocktail, AA, chains, sunrise, neon, instagram, motivational quote, badge, distressed, grunge, photographic person, watermark"

---

## Variant A — Sage / Cream (recommended primary)

```
Minimalist book cover design, 2:3 aspect ratio. Soft sage green background
(#7A8B6F), with a vertical cream-colored panel (#F4EFE6) covering the
center-top three quarters of the cover. On the cream panel: a single
illustrated eucalyptus sprig in clean fine-line black ink, centered, taking
about one quarter of the cover height. Above the eucalyptus, in a refined
display serif (Playfair Display style), large near-black text reading
"The Mindful Drinking Workbook" set on three lines, centered. Below the
eucalyptus, in smaller cream-on-sage serif italic, the subtitle "A 90-Day
Plan to Reset Your Relationship With Alcohol" on two lines. At the bottom
of the cover, in elegant sans-serif (Inter style), the author name
"Hannah Beckett" in small caps. Calm, intentional, slightly literary
aesthetic, like a Catherine Gray book paired with Atomic Habits typography.
Generous negative space. No alcohol imagery, no glassware.
```

---

## Variant B — Warm Cream / Burnt Orange

```
Minimalist book cover design, 2:3 aspect ratio. Warm cream background
(#F0E6D2) covering the entire cover. A single horizontal accent line
in burnt orange (#B85C38) crosses the cover at one third from the top,
about 2 pixels thick. On the upper portion, in a refined display serif
(Playfair Display style), large near-black text reading "The Mindful
Drinking Workbook" on three lines, centered. Below the orange line,
centered, an illustrated single rosemary sprig in fine-line burnt orange.
Below that, the subtitle "A 90-Day Plan to Reset Your Relationship With
Alcohol" in burnt orange serif italic, two lines. At the bottom in
elegant sans-serif, the author name "Hannah Beckett" in small caps,
black. Literary, intentional, slightly bookish like a Mark Manson cover.
Generous negative space. No alcohol imagery.
```

---

## Variant C — Deep Navy / Muted Gold

```
Minimalist book cover design, 2:3 aspect ratio. Deep navy background
(#1B2E4A) covering the entire cover. Centered, a single illustrated
olive branch in fine-line muted gold (#C9A66B), about one quarter of
the cover height. Above the olive branch, in a refined cream-colored
display serif (Playfair Display style), the title "The Mindful Drinking
Workbook" set on three lines, large, centered. Below the olive branch,
in smaller muted gold serif italic, the subtitle "A 90-Day Plan to
Reset Your Relationship With Alcohol" on two lines. At the bottom
in elegant cream-colored sans-serif, the author name "Hannah Beckett"
in small caps. Premium, intentional aesthetic like a hardcover memoir.
Generous negative space. No alcohol imagery, no glassware, no AA
imagery, no chains.
```

---

## Iteration tips

If the first batch doesn't land:

- **Title rendering is wrong** — most AI image tools struggle with multi-line typography. Generate the cover WITHOUT title text first, then overlay typography in Canva, Figma, or Affinity Designer. Keep the AI for the background + botanical element only.
- **Botanical too detailed** — add "extremely simple, minimal, single-line, no shading" to the prompt
- **Sage looks neon/yellow-green** — add "muted dusty sage, like a Farrow & Ball paint color, not vivid"
- **Cream looks white** — add "warm off-white cream, like aged paper, not bright white"
- **Composition busy** — add "very generous negative space, symmetric, minimalist"

## Test before locking

Once you have 3 finalists, drop them all into a single Figma frame at
**250 × 400 pixels** (Amazon thumbnail size). The one that's still
readable AND distinctive at that size wins. Anything that needs you
to zoom in to read the title loses, regardless of how good it looks
at full size.

## Backup workflow (if AI struggles with the typography)

1. Generate AI background + botanical only (omit the typography from the prompt)
2. Save as `cover/cover-background.png`
3. Open in Canva (free)
4. Use the "Book Cover - 6x9" template
5. Add typography manually in Playfair Display (title) + Playfair Italic (subtitle) + Inter (author)
6. Export at 2400 × 3600 px
7. Save as `cover/cover-final.png`
