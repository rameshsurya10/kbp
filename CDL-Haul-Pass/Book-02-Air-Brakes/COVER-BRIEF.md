# Cover Brief — Haul Pass Book 2: CDL Air Brakes

**Trim:** 6 × 9 in · **Spine:** width set by final page count (**146 pp** white paper → compute exact via KDP calculator at build; ~0.33 in) · **Finish:** Matte · **Bleed:** full-wrap PDF.

---

## Design intent

Same clean, trustworthy, type-led look as Book 1 — a real reference, not an AI-factory badge-stuffed clone. The buyer is a working driver who just needs to clear this one test; the cover signals *clear, accurate, no-nonsense, focused*. No stock truck photo. Series-consistent so Books 1 and 2 share a shelf identity.

## Series template (applies to all six books — locked in Book 1)

- **Top banner:** "HAUL PASS" series wordmark, small, consistent placement/font.
- **Dominant title block:** the topic name large and legible — here **AIR BRAKES**.
- **Subtitle strip:** "CDL Study Guide 2026 · 300+ Practice Questions · 3 Full-Length Tests".
- **Accent color = per topic.** Air Brakes = **blue** (per series spec; calm, mechanical, distinct from Hazmat's orange/red). Dark high-contrast title band on a blue field/gradient.
- **Author name** bottom: "Wade Calloway".
- **Rule (from Book 1 marketing verdict):** "fixed skeleton, variable skin — accent color + one topic glyph per book, no photos, no badge clusters."

## Air-Brakes-specific visual

- A **stylized, original** glyph evoking air/pressure — a simple geometric **gauge dial** motif (a circle with a needle / tick marks) OR a clean air-line/diamond accent. Decorative only — NOT a reproduction of any real dashboard, brand gauge, or DOT artwork. Small design element, not the focal point.
- Blue palette (deep navy → mid blue gradient). High-contrast white/black title text.

## Hard compliance rules (SERIES-COMPLIANCE §A/B)

- ❌ No "#1", "Bestseller", "Guaranteed Pass", star-rating graphics.
- ❌ No DMV / FMCSA / AAMVA / DOT logos, seals, or official-looking badges.
- ❌ No reproduction of a real gauge brand, dashboard, or any agency artwork (decorative original motif only).
- ❌ No "Official" / "Endorsed" / "Approved" language.
- ✅ Live text only (no rasterized text bot-scans can't read).
- ✅ Thumbnail-legible: "AIR BRAKES" readable at Amazon search-thumbnail size.

## Back cover — paste-ready copy

```
PASS THE AIR BRAKES TEST — WITH A GUIDE THAT ACTUALLY TEACHES IT

Almost every CDL driver needs this test. Clear it and lose the "L" restriction.

•  Every tested topic in plain English — the parts of the system, the pressure
   numbers, the seven-step air-brake check, braking on long grades, and ABS.
•  300+ original practice questions, every answer explained so you learn why.
•  3 full-length tests built to match the real exam — plus memory hooks and a
   "most-missed traps" section for the numbers and steps people get wrong.

For first-time applicants, drivers retesting, and anyone who learns better
from clear explanations than from a wall of questions.

Book 2 in the Haul Pass CDL series.

[small print] This book is an independent study aid and is not affiliated with, endorsed by, or sponsored by any DMV, the FMCSA, AAMVA, or any government agency. It does not guarantee any exam result. Always consult your state's official CDL manual for current requirements.
```

## Build

Adapt `generate_cover.py` (copied from Book 1) to the blue palette + gauge glyph + Air Brakes text. Compute spine from 146 pp via KDP's cover template. Produce: full-wrap PDF (print) + front-only JPG 1600×2560 (Kindle/thumbnail). Fonts bundled in `cover/fonts/` (Anton + Oswald).
