# Cover Brief — Haul Pass Book 4: CDL Passenger (P) Endorsement

**Trim:** 6 × 9 in · **Spine:** set by page count (111 pp → ~0.25 in) · **Finish:** Matte · **Bleed:** full-wrap PDF.

## Design intent
Same clean, type-led series look as Books 1–4. **Accent color = green** (per series spec; distinct from Hazmat orange, Air Brakes blue, School Bus yellow). Built in code via `generate_cover.py` (CSS/SVG, vector, exact spine + reserved barcode zone) — KDP-safe by construction.

## Series template (locked)
- Top banner "HAUL PASS"; dominant title block **PASSENGER ENDORSEMENT** (smaller title size than other books because the words are longer); subtitle strip "CDL STUDY GUIDE 2026 · 250+ PRACTICE QUESTIONS · 3 FULL-LENGTH TESTS"; author bottom.
- **Glyph:** an original **rounded-square** motif (evokes a bus window/door), decorative only — distinct from the Hazmat diamond / Air Brakes gauge dial / School Bus octagon.
- Green field + light-green accents; dark title band; white text.

## Compliance (SERIES-COMPLIANCE §A/B)
- No "#1"/bestseller/stars/seals/agency logos; no banned superlatives; live text only; thumbnail-legible.

## Build
`python3 generate_cover.py` → `output/CDL-Passenger-Cover-Wrap.pdf` (print) + `output/CDL-Passenger-Cover-eBook.jpg` (1600×2560). Recompute spine if page count changes.

## Note
Built cover is the reliable default (matches the live type-led Books 1 & 3). If a photo cover is preferred later (like Book 2), generate a text-free background and composite with a reserved barcode zone + exact spine.
