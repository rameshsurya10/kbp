# Cover Brief — Haul Pass Book 1: CDL Hazmat Endorsement

**Trim:** 6 × 9 in · **Spine:** width set by final page count (~150–180 pp → ~0.4 in; compute from KDP cover calculator at build) · **Finish:** Matte · **Bleed:** full-wrap PDF.

---

## Design intent

A clean, **trustworthy, professional** cover that reads as a real reference — the opposite of the AI-factory clones' busy, badge-stuffed look. The buyer is anxious about the hardest endorsement test; the cover should signal *clear, accurate, no-nonsense*. Type-led (no stock photo of a generic truck — those read as cheap). Series-consistent so all six Haul Pass books share a shelf identity.

## Series template (applies to all six books)

- **Top banner:** "HAUL PASS" series wordmark, small, consistent placement and font across all books.
- **Dominant title block:** the endorsement name large and legible (here: **HAZMAT ENDORSEMENT**).
- **Subtitle strip:** "CDL Study Guide 2026 · 350+ Practice Questions · 3 Full-Length Tests".
- **Accent color = per endorsement.** Hazmat = **orange/red** (echoes the warning/placard palette without copying any actual placard or DOT diamond artwork). Air Brakes = blue; School Bus = yellow; Passenger = green; Tanker = teal; Doubles/Triples = slate.
- **Author name** bottom: "Wade Calloway" (provisional).
- **Background:** solid or subtle gradient in the accent color with a dark, high-contrast title band. Professional, flat, modern.

## Hazmat-specific visual

- A **stylized, original** hazard-diamond *motif* (geometric accent, clearly decorative — NOT a reproduction of a real DOT placard, hazard symbol, or class number, to avoid implying official material). Use it as a small design element, not the focal point.
- Orange-to-deep-red palette. High contrast white/black title text.

## Hard compliance rules (SERIES-COMPLIANCE §A/B)

- ❌ No "#1", "Bestseller", "Guaranteed Pass", star-rating graphics.
- ❌ No DMV / FMCSA / TSA / AAMVA / DOT logos, seals, or official-looking badges.
- ❌ No reproduction of an actual DOT placard, hazard label, or class diamond (decorative original motif only).
- ❌ No "Official" / "Endorsed" / "Approved" language.
- ✅ Live text only (no rasterized text that bot-scans can't read).
- ✅ Thumbnail-legible: title must be readable at Amazon search-thumbnail size.

## Back cover

- 2–3 short benefit bullets (teaches every topic; 350+ realistic questions; memory hooks + traps).
- One-line "who it's for."
- The non-affiliation disclaimer in small print.
- No author photo unless a consistent series choice is made.
- Optional: small "Book 1 in the Haul Pass CDL series" line.

### Paste-ready back-cover copy (Content Creator review, 2026-06-11)

```
PASS THE HARDEST CDL ENDORSEMENT — WITH A GUIDE THAT ACTUALLY TEACHES IT

You need 24 of 30 right. This guide gets you there.

•  Every tested topic in plain English — hazard classes, the Hazmat Table,
   shipping papers, placards, loading, driving rules, emergencies, and security.
•  350+ original practice questions, every answer explained so you learn why.
•  3 full-length tests built to match the real 30-question exam — plus
   memory hooks and a "most-missed traps" section for the questions people fail.

For first-time applicants, drivers retesting, and anyone who learns better
from clear explanations than from a wall of questions.

Book 1 in the Haul Pass CDL series.

[small print] This book is an independent study aid and is not affiliated with, endorsed by, or sponsored by any DMV, the FMCSA, the TSA, AAMVA, or any government agency. It does not guarantee any exam result. Always consult your state's official CDL manual for current requirements.
```

**Compliance note:** the headline word "hardest" describes the H *test* (30 Q / 24-to-pass is genuinely the toughest knowledge endorsement) — a factual descriptor, NOT a promotional superlative about *this book*. If zero-risk is preferred, swap the headline to "PASS THE HAZMAT ENDORSEMENT — WITH A GUIDE THAT ACTUALLY TEACHES IT."

## Build

Adapt `../../PTCB-Exam-Prep/generate_cover.py` to 6×9 wrap dimensions. Compute spine from final page count via KDP's cover template. Produce: full-wrap PDF (print) + front-only JPG (Kindle/thumbnail).
