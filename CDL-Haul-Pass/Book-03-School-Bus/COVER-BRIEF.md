# Cover Brief — Haul Pass Book 3: CDL School Bus (S) Endorsement

**Trim:** 6 × 9 in · **Spine:** set by final page count (compute via KDP calculator at build) · **Finish:** Matte · **Bleed:** full-wrap PDF.

---

## Design intent
Same clean, trustworthy, type-led look as Books 1–2 — a real reference, not an AI-factory clone. The buyer is often a district-hired driver or career changer with child-safety on their mind; the cover signals *clear, accurate, serious, focused*. No stock photo of a bus. Series-consistent so all books share a shelf identity.

## Series template (locked across all six books)
- **Top banner:** "HAUL PASS" series wordmark, small, consistent placement/font.
- **Dominant title block:** the topic name large and legible — here **SCHOOL BUS**.
- **Subtitle strip:** "CDL STUDY GUIDE 2026 · 250+ PRACTICE QUESTIONS · 3 FULL-LENGTH TESTS".
- **Accent color = per topic.** School Bus = **yellow/amber** (the universal school-bus color), rendered as a deep golden-amber field with bright school-bus-yellow accents so white text + the dark title band stay legible. (Hazmat = orange/red, Air Brakes = blue.)
- **Author name** bottom: "Wade Calloway".
- **Rule:** "fixed skeleton, variable skin — accent color + one topic glyph per book, no photos, no badge clusters."

## School-Bus-specific visual
- A **stylized, original octagon outline** (evoking the bus's stop arm / a stop sign's geometry) as the decorative glyph — thin yellow outline, no fill, **no "STOP" text**, clearly a design accent, NOT a reproduction of a real sign. Analogous to the Hazmat empty-diamond and Air Brakes gauge-dial motifs.
- Deep golden-amber palette with bright-yellow accents; high-contrast white/dark title text on the dark band.

## Hard compliance rules (SERIES-COMPLIANCE §A/B)
- ❌ No "#1", "Bestseller", "Guaranteed Pass", star-rating graphics.
- ❌ No DMV/FMCSA/AAMVA/DOT/school-district logos, seals, or official-looking badges.
- ❌ No reproduction of a real stop sign, stop arm, or agency artwork (decorative original octagon only — no text in it).
- ❌ No "Official"/"Endorsed"/"Approved" language.
- ✅ Live text only. ✅ Thumbnail-legible: "SCHOOL BUS" readable at search-thumbnail size.

## Back cover — paste-ready copy
```
PASS THE SCHOOL BUS ENDORSEMENT — WITH A GUIDE THAT ACTUALLY TEACHES IT

The S test is about one thing: keeping children safe. This guide gets you ready.

•  Every tested topic in plain English — danger zones and mirrors, loading and
   unloading, railroad crossings, evacuation, student management, and special safety.
•  250+ original practice questions, every answer explained so you learn why.
•  3 full-length tests built to match the real exam — plus memory hooks and a
   "most-missed traps" section for the procedures people get wrong.

For district-hired drivers, career changers, and first-time applicants — and
anyone who learns better from clear explanations than from a wall of questions.

You'll also need the Passenger (P) endorsement — this book explains how they fit.

Book 3 in the Haul Pass CDL series.

[small print] This book is an independent study aid and is not affiliated with, endorsed by, or sponsored by any DMV, the FMCSA, AAMVA, any school district, or any government agency. It does not guarantee any exam result. Always consult your state's official CDL manual for current requirements.
```

## Build
Adapt `generate_cover.py` (copied from Book 2) to the golden-amber palette + octagon glyph + School Bus text. Compute spine from final page count. Produce: full-wrap PDF (print) + front-only JPG 1600×2560 (Kindle/thumbnail). Fonts bundled in `cover/fonts/` (Anton + Oswald).
