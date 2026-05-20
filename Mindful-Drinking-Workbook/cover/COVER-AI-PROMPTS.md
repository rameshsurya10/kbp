# Cover AI Prompts — The Mindful Drinking Workbook

Three ready-to-paste prompts, one per palette variant. Use any AI image generator
(DALL-E 3, Midjourney v6, Imagen, Stable Diffusion XL). Generate 4 variants per
prompt, then choose the best version of each and save as:

  - `cover/variant-A-sage.png`
  - `cover/variant-B-orange.png`
  - `cover/variant-C-navy.png`

Then pick a winner and copy it to `cover/cover-final.png`. Run `generate_cover.py`.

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
