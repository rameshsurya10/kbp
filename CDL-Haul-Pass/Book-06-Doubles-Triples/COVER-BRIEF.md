# Cover Brief — Haul Pass Book 6: CDL Doubles & Triples (T) Endorsement

**Trim:** 6 × 9 in · **Spine:** set by page count (≈0.002252 in/page; recompute after build) · **Finish:** Matte · **Bleed:** full-wrap PDF.

## Design intent
Same clean, type-led series look as Books 1–5. **Accent color = violet / plum** (per series spec; distinct from Hazmat orange, Air Brakes blue, School Bus yellow, Passenger green, Tanker steel/silver). Built in code via `generate_cover.py` (CSS/SVG, vector, exact spine + reserved barcode zone) — KDP-safe by construction. This is the **active** cover for the elevated-scrutiny account; the photo-composite path (`compose_cover.py`) is a backup that needs a text-free doubles/triples truck photo (`cover/doubles-art.png`) — see `COVER-PROMPT.md`. *(Book 2's AI-photo cover was KDP-rejected, so the vector type-led route is the safe default.)*

## Series template (locked)
- Top banner "HAUL PASS"; dominant title block **DOUBLES & TRIPLES / ENDORSEMENT**; subtitle strip "CDL STUDY GUIDE 2026 · 250+ PRACTICE QUESTIONS · 3 FULL-LENGTH TESTS"; author bottom.
- **Glyph:** an original **three-linked-trailers** motif (three rounded rectangles joined by short hitch lines — evokes a tractor pulling a string of trailers / the crack-the-whip line), decorative only — distinct from the Hazmat diamond / Air Brakes gauge dial / School Bus octagon / Passenger rounded-square / Tanker end-cap ellipse.
- Violet field + light-lilac accents; dark charcoal title band; white text.

## Palette to set in `generate_cover.py` (replace the steel/silver hexes)
| Var (template name) | Role | Set to |
|---|---|---|
| `BLUE_HI` | primary field | `#7C6DA8` (violet) |
| `BLUE_MID` | mid field | `#5E5188` |
| `NAVY` | deep field | `#3E3560` |
| `NAVY_DK` | deepest field | `#272040` |
| `CHAR` | title band / spine / back panel | `#1A1726` (deep plum-charcoal) |
| `OFFWHITE` | body text | `#F4F2F8` |
| `ICE` | light accent (eyebrow, spine author, rules) | `#CdC4E2` → use `#CCC4E2` (light lilac) |
| `MUTED` | muted back-panel text | `#A39AB8` |

Also swap the identity constants: `TITLE_TOP = "DOUBLES &amp; TRIPLES"`, `TITLE_BOT = "ENDORSEMENT"`, `SPINE_TITLE = "HAUL PASS &middot; DOUBLES &amp; TRIPLES"`, and the output filenames to `CDL-Doubles-Cover-*`. Update the module docstring's color/glyph note. **Reduce `title_pt`** — "DOUBLES & TRIPLES" is the longest series title, so it will need a smaller point size than even "TANK VEHICLES"; check it fits the safe zone (and that the `&` renders).

## Back-cover copy (vetted, compliant — adapt the Book-5 layout)
- **Headline:** "Pass the doubles & triples test — with a guide that actually teaches it."
- **Lede:** "Two or three trailers change everything: the crack-the-whip that rolls the last trailer. Learn to control it."
- **What's inside:** every tested topic in plain English (crack-the-whip and rollover, trailer order, coupling and uncoupling the converter dolly, the combination inspection, and the air-brake check); 250+ original questions with explained answers; 3 full-length tests; memory hooks + most-missed traps.
- **Who it's for:** drivers pulling doubles or triples (LTL/freight, fuel jobbers, regional runs), drivers completing their endorsements, and anyone who learns better from clear explanations.
- **Series line:** "Book 6 in the Haul Pass CDL series — the book that completes the set."
- **Disclaimer:** the standard non-affiliation + no-guarantee text (verbatim from Book 5).

## Compliance (SERIES-COMPLIANCE §A/B)
- No "#1"/bestseller/stars/seals/agency logos; no banned superlatives; live text only; thumbnail-legible.

## Build
`python3 generate_cover.py` → `output/CDL-Doubles-Cover-Wrap.pdf` (print) + `output/CDL-Doubles-Cover-eBook.jpg` (1600×2560). Recompute spine (`PAGE_COUNT`) from the built interior before the final wrap.
</content>
