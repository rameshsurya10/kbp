# Cover Production Spec — Book 2 (Air Brakes), photo direction at print spec

You chose the commercial **photo** cover. The ChatGPT drafts look great but are too low-res for print (1536px wide vs ~3772px needed) and have two text claims that must change. This sheet has the exact dimensions + the fixed, compliant copy. Build it in a layout tool (Canva KDP template / Photoshop / Affinity), not as a flat AI image.

---

## A. EXACT DIMENSIONS (6×9, 144-page interior, white paper)

### Paperback full wrap (one flattened PDF: back + spine + front)
| Spec | Value |
|---|---|
| Spine width | **0.3243 in** (144 × 0.002252) |
| Full cover (with bleed) | **12.574 in × 9.25 in** |
| At 300 DPI | **3772 × 2775 px** |
| Bleed | 0.125 in on all 4 outer edges |
| Back panel | left 6.125 in (incl. outer bleed) → px 0–1837 |
| Spine | middle 0.3243 in → px ~1837–1934 |
| Front panel | right 6.125 in (incl. outer bleed) → px ~1934–3772 |
| **Text safe margin** | keep all text ≥ 0.25 in inside the trim edges and ≥ 0.125 in off each spine fold |
| **Spine text** | only safe to print spine text at this width if the printer allows it (≥0.0625 in min); 0.32 in is fine. Center it. |
| **Barcode quiet zone** | leave a **2 in × 1.2 in blank/white area** at the **bottom-right of the BACK panel** (near the spine, ~0.25 in off the bottom/edges) — KDP prints the barcode there |

> If page count changes after any edit, **recompute the spine** (pages × 0.002252) and the full width.

### Kindle eBook front (separate image)
| Spec | Value |
|---|---|
| Size | **1600 × 2560 px** (aspect 0.625) |
| Min acceptable | 1000 px shortest side (the 1024×1536 draft is below ideal and slightly wrong aspect — regenerate at 1600×2560) |
| Format | JPG/TIFF, RGB, 300 DPI |

---

## B. FIXED, COMPLIANT COVER COPY (use exactly this — issues corrected)

**Two mandatory fixes from the drafts:**
- ❌ Remove **"diagrams"/"clear diagrams and illustrations"** everywhere — *the book has no diagrams; it's all text.* Advertising them is misleading + a KDP content-match risk.
- ❌ Remove **"Complete"** — it's a KDP banned promotional superlative.

### FRONT cover
- Series banner: **HAUL PASS**
- Title: **AIR BRAKES**
- Strip: **CDL STUDY GUIDE 2026**
- Sub-strip: **300+ Practice Questions · 3 Full-Length Tests**
- Author: **WADE CALLOWAY**
- (Optional badge bullets — compliant rewrites of the draft's four):
  - Plain-English system explanations
  - Easy-to-understand concepts *(was "clear diagrams & easy to understand")*
  - Real exam-focused content
  - Built to help you pass with confidence

### SPINE (top → bottom)
**HAUL PASS · AIR BRAKES** · CDL Study Guide 2026 · **WADE CALLOWAY**

### BACK cover (vetted, compliant — includes the required disclaimer)
```
PASS THE AIR BRAKES TEST — WITH A GUIDE THAT ACTUALLY TEACHES IT

Almost every CDL driver needs this test. Clear it and lose the "L" restriction.

Air brakes are a critical part of your CDL exam — and of real-world road safety.
This study guide breaks the whole air brake system into plain-English, easy-to-
understand lessons, then drills you with original, exam-realistic questions and
explained answers.

INSIDE YOU'LL FIND:
•  Plain-English explanations of the parts, the pressure numbers, the seven-step
   air-brake check, braking on long grades, and ABS
•  300+ original practice questions, every answer explained
•  3 full-length practice tests built to match the real exam
•  Memory hooks and a "most-missed traps" section
•  7-day, 14-day, and 30-day study plans

For first-time applicants, drivers retesting, and anyone who learns better from
clear explanations than from a wall of questions.

Book 2 in the Haul Pass CDL series.

[small print] This book is an independent study aid and is not affiliated with,
endorsed by, or sponsored by any DMV, the FMCSA, AAMVA, or any government agency.
It does not guarantee any exam result. Always consult your state's official CDL
manual for current requirements.
```

---

## C. HOW TO HIT 300 DPI (AI tools can't, alone)

1. **Generate the photographic background only** (the blue truck + mountains/road) as large as the tool allows — no text baked in.
2. **Assemble in a layout tool at the exact size above:**
   - **Canva:** "Custom size" or its KDP paperback template — enter trim 6×9 and 144 pages and it builds the full bleed+spine canvas; place the background image, then add the text from §B as **live text layers** (crisp at any zoom). Export as PDF (print quality) for the wrap, and a 1600×2560 PNG/JPG for the eBook front.
   - **Photoshop/Affinity:** new doc 3772×2775 px @ 300 DPI; drop in background; add text; mark the spine fold guides at px ~1837 and ~1934; keep the barcode zone clear.
3. **Proof:** export, then check the spine text sits within the 0.32″ band and nothing important is inside 0.25″ of the trim. Send it back and I'll review it against this spec.

> Keep the **truck-photo / series-consistency** decision in mind: live Book 1 is type-led, and a truck won't carry to the School Bus / Passenger books. If you go photo for the series, plan a non-truck photo concept for those.
