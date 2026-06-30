# GPT / DALL·E Image Prompt — Haul Pass Book 5 Cover (Tank Vehicles)

> **CRITICAL (KDP history):** Books 2 & 3 were rejected for AI images with baked-in text.
> The generated image MUST be **TEXT-FREE** — no words, letters, numbers, logos, placards,
> badges, or signage of any kind. Title/subtitle/author are added afterward by
> `generate_cover.py` (or a `compose_cover.py`). Generate ART ONLY.
>
> Target: vertical book-cover art, **2:3 portrait** (or 1024×1536 / 1600×2400+).
> Keep the **lower-middle third calm/uncluttered** (title band goes there) and the
> **bottom-right corner clear** (KDP overlays its barcode there).

---

## PRIMARY PROMPT — text-free stainless tanker (front cover)

```
A cinematic, photorealistic vertical book-cover photograph of a polished
stainless-steel liquid tanker truck on an open highway at golden hour, shot
three-quarter front from a low, heroic angle. The chrome-and-brushed-steel
cylindrical tank is the hero, catching cool silver and soft warm reflections;
shallow depth of field, clean asphalt and a soft blurred sky behind. Muted,
industrial color grade dominated by steel gray, gunmetal, and cool silver with
a faint warm rim light. Professional commercial transportation photography,
sharp detail on the tank barrel, dramatic but uncluttered composition with calm
negative space across the lower-middle and lower-right of the frame.
NO text, NO lettering, NO numbers, NO logos, NO brand names, NO placards or
hazmat diamonds, NO license plates, NO badges, NO watermarks, NO people.
Vertical 2:3 book-cover framing.
```

## AVOID / NEGATIVE list (paste if your tool supports it, or keep in the prompt)

```
text, words, letters, numbers, captions, title, typography, logo, brand name,
company name, placard, hazmat diamond, warning sign, road sign, license plate,
badge, emblem, sticker, watermark, signature, UI, frame, border, people, faces,
hands, cartoon, illustration, low quality, blurry tank, distorted truck,
extra wheels, melted metal
```

## STYLE / SPEC line
```
photorealistic · commercial product photography · steel/silver + gunmetal palette
· golden-hour rim light · low heroic angle · shallow DOF · 2:3 vertical · 4K detail
· clean negative space lower-middle and lower-right
```

---

## VARIANT A — studio/clean (more "designed", easier to composite on)
```
A clean studio-style photorealistic image of a polished stainless-steel tanker
trailer barrel against a smooth dark-charcoal-to-steel-gray gradient backdrop,
dramatic single soft key light raking across the brushed-metal cylinder to show
its curve and seams, subtle reflections, lots of calm empty space above and
below the tank. Industrial, premium, minimal. Steel gray and silver palette.
NO text, NO logos, NO numbers, NO placards, NO people, NO watermark.
Vertical 2:3 book-cover framing.
```

## VARIANT B — top-down highway (atmospheric)
```
A moody photorealistic aerial three-quarter view of a silver liquid tanker truck
on a wet highway curve at dawn, reflections of cool light on the polished tank,
fog and soft blue-gray tones, cinematic and quiet, with open uncluttered road
filling the lower half of the frame. Steel/silver and slate-blue palette.
NO text, NO lettering, NO logos, NO placards, NO people, NO watermark.
Vertical 2:3 book-cover framing.
```

---

## WORKFLOW after you generate the art
1. Generate at the **largest** size your tool allows; download as PNG.
2. Confirm it is **completely text-free** (zoom into the tank, mirrors, plates — regenerate if any lettering crept in).
3. Save the chosen art to `cover/` (e.g. `cover/tanker-art.png`).
4. Composite the title/subtitle/author **in code** so the lettering is crisp and KDP-safe
   (adapt the Book-2 `compose_cover.py` approach: text-free photo + live-text overlay,
   exact spine, reserved bottom-right barcode zone). Keep the steel/silver title band
   and "250+ PRACTICE QUESTIONS · 3 FULL-LENGTH TESTS" subtitle from `COVER-BRIEF.md`.
5. Recompute the **spine width** from the final interior page count before building the wrap.

> The current default for this book is the **vector type-led cover** already built by
> `generate_cover.py` (steel/silver, tank-end-cap glyph) — it is KDP-safe by construction.
> Use this photo route only if you want a photographic look like the rebuilt Book 2.
```
