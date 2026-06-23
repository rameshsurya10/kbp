# Cover Brief — Haul Pass Book 5: CDL Tank Vehicles (N) Endorsement

**Trim:** 6 × 9 in · **Spine:** set by page count (≈0.002252 in/page; recompute after build) · **Finish:** Matte · **Bleed:** full-wrap PDF.

## Design intent
Same clean, type-led series look as Books 1–4. **Accent color = steel / silver-gray** (per series spec; distinct from Hazmat orange, Air Brakes blue, School Bus yellow, Passenger green). On-theme: evokes a stainless tank trailer. Built in code via `generate_cover.py` (CSS/SVG, vector, exact spine + reserved barcode zone) — KDP-safe by construction.

## Series template (locked)
- Top banner "HAUL PASS"; dominant title block **TANK VEHICLES / ENDORSEMENT**; subtitle strip "CDL STUDY GUIDE 2026 · 250+ PRACTICE QUESTIONS · 3 FULL-LENGTH TESTS"; author bottom.
- **Glyph:** an original **horizontal-cylinder / ellipse** motif (evokes a tank-trailer end-cap), decorative only — distinct from the Hazmat diamond / Air Brakes gauge dial / School Bus octagon / Passenger rounded-square.
- Steel-gray field + light-silver accents; dark charcoal title band; white text.

## Palette to set in `generate_cover.py` (replace the green/template hexes)
| Var (template name) | Role | Set to |
|---|---|---|
| `BLUE_HI` | primary field | `#7E8A93` (steel gray) |
| `BLUE_MID` | mid field | `#5C666E` |
| `NAVY` | deep field | `#3A424A` |
| `NAVY_DK` | deepest field | `#23292E` |
| `CHAR` | title band / spine / back panel | `#181C20` (charcoal) |
| `OFFWHITE` | body text | `#F2F5F7` |
| `ICE` | light accent (eyebrow, spine author, rules) | `#C7D0D6` (light silver) |
| `MUTED` | muted back-panel text | `#9AA4AC` |

Also swap the identity constants: `TITLE_TOP = "TANK VEHICLES"`, `TITLE_BOT = "ENDORSEMENT"`, `SPINE_TITLE = "HAUL PASS &middot; TANK VEHICLES"`, and the output filenames to `CDL-Tanker-Cover-*`. Update the module docstring's color/glyph note. Reduce `title_pt` slightly if "TANK VEHICLES" overflows the safe zone.

## Compliance (SERIES-COMPLIANCE §A/B)
- No "#1"/bestseller/stars/seals/agency logos; no banned superlatives; live text only; thumbnail-legible.

## Build
`python3 generate_cover.py` → `output/CDL-Tanker-Cover-Wrap.pdf` (print) + `output/CDL-Tanker-Cover-eBook.jpg` (1600×2560). Recompute spine if page count changes.

## Note
Built cover is the reliable default (matches the live type-led Books 1, 3 & 4). If a photo cover is preferred later (like Book 2), generate a text-free background and composite with a reserved barcode zone + exact spine — but Book 2's photo cover was KDP-rejected, so the vector type-led route is the safe default for this elevated-scrutiny account.
