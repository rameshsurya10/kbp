# Cover AI Prompts — Burrow & Bond

## Primary Prompt (Midjourney / DALL-E / Imagen / Flux)

```
Editorial book cover photograph, single domestic Holland Lop rabbit sitting upright alert, clearly visible eyes, soft natural lighting, warm cream background (#F4EFE6), shallow depth of field, professional pet photography, magazine quality, high resolution, no text, centered composition with negative space at top and bottom for title and author text overlay, no cage, no human hands, indoor home setting suggested but background unfocused, 300 DPI, photographic style not illustrated --ar 6:9 --style raw
```

## Aspect Ratio

- **Paperback front:** 6:9 portrait (KDP standard)
- **Full wraparound (paperback):** generate front separately, then composite with back cover and spine in design tool
- **Kindle eBook:** 1600 × 2560 pixels (also 5:8 portrait, close enough to 6:9)

## Variations to Generate

Generate three or four variations and pick the strongest. Try:

1. **Holland Lop variant** (folded ears) — softer, friendlier feel
2. **Mini Rex variant** (short fur, alert ears) — clean, clinical-but-warm
3. **Netherland Dwarf variant** (small body, very upright ears) — energetic
4. **Lionhead variant** (mane-like fur around face) — distinctive

## Negative Prompt (What to Exclude)

```
cage, hutch, wire bars, hands holding, child, multiple rabbits, illustrated, cartoon, drawing, watercolor, painted, sketched, text, logo, watermark, pastel pink, neon, busy background, cluttered, dark, gloomy, oversaturated, distorted face, deformed eyes
```

## Post-Generation Workflow

1. **Pick the strongest variation.** Look for: clear eye contact, sharp focus on rabbit, appropriate background, no anatomical glitches.
2. **Color-correct background** to exact `#F4EFE6` if it drifted. Photoshop / GIMP / Affinity Photo can do this in one curves adjustment.
3. **Verify rabbit's eyes are clear and well-lit.** The cover sells on the eye contact — if the eyes are dim, soft, or distorted, generate again or pick a different variation.
4. **Check for AI artifacts.** Common rabbit AI artifacts: extra paws, mismatched ears, distorted fur in tight whorls, inhuman-looking irises. Reject any image with visible artifacts.
5. **Add title/subtitle/author text overlay** using the design specs in `COVER-DESIGN-BRIEF.md`.
6. **Export at 300 DPI for print** (paperback front), and **1600 × 2560 JPG for Kindle**.

## Backup Strategy: Stock Photo Source

If AI generation isn't producing acceptable results:

- **Unsplash** ([unsplash.com](https://unsplash.com)) — free for commercial use. Search "domestic rabbit", "house rabbit", "holland lop", "lop ear rabbit". Photographers like Satyabrata Sm and Chris Slupski have rabbit photos that work well as covers.
- **Pexels** ([pexels.com](https://pexels.com)) — free for commercial use. Similar quality.
- **Pixabay** ([pixabay.com](https://pixabay.com)) — free for commercial use, broader selection.
- **Shutterstock / Adobe Stock** — paid, higher quality if budget allows ($30–$80 per image with extended license).

For stock photos, attribution is generally optional but recommended. Document the source and license in the cover folder.

## KDP AI Disclosure

If the cover uses AI-generated content (the rabbit image), KDP submission must answer "Yes" to the AI-content question with this calibrated explanation:

> "AI-generated cover image, hand-curated, color-corrected, and composited with title typography. Manuscript is human-written."

If the cover uses stock photography only (no AI), the AI disclosure can answer "No" for the cover specifically. The book content question is separate; if any part of the manuscript was AI-assisted, that question should still be "Yes."

## Iteration Plan

1. Generate 3–4 variations using the primary prompt.
2. Review each against the design brief checklist (eye contact, background, no artifacts, no cage).
3. Pick the strongest. If none are strong enough, refine the prompt and generate another batch.
4. Color-correct, add typography, export final files.
5. Save final files as `cover-final-front.png` (paperback), `cover-full-wraparound.png` (paperback full), `cover-kindle.jpg` (eBook).

If you go through three rounds of generation and nothing is acceptable, switch to stock photography. The book ships either way.
