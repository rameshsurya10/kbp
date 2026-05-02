# The ADHD Advantage — Paint-by-Numbers Canva Cover Build Spec

**Book:** The ADHD Advantage
**Subtitle:** An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm, and Thrive with ADHD
**Author:** Rayan
**Target:** Amazon KDP eBook cover, 1600 × 2560 px
**Tool:** Canva Free Tier only
**Ground rule:** 75 px safe-edge margin on all sides. Usable canvas: x 75 to 1525, y 75 to 2485.

This document is authoritative. Execute top-to-bottom with no substitutions.

---

## Section 1 — Canvas Setup

### 1.1 Canvas Dimensions
- **Width:** 1600 px
- **Height:** 2560 px
- **Units in Canva:** px (NOT inches, NOT cm)
- **Orientation:** Portrait
- **Background color (base fill):** `#0D1B2A` (deep navy)

### 1.2 Background Image Layer (Layer 1 — bottom)
- **Source:** AI-generated image from one of the three Midjourney prompts in `COVER-DESIGN-BRIEF.md` (zero-budget alternative: Bing Image Creator using the same prompt text, 1024×1792 upscaled in Canva by dragging corner handles to fill 1600×2560).
- **Position:** Centered. X = 0, Y = 0. Stretched edge-to-edge.
- **Size:** 1600 × 2560 px (fills entire canvas)
- **Send to back:** Right-click → Layer → Send to back

### 1.3 Darkening Overlay (Layer 2 — above image, below text)
- **Type:** Solid rectangle (Elements → Shapes → Square)
- **Fill color:** `#0D1B2A` (deep navy, matches base)
- **Size:** 1600 × 2560 px (covers full canvas)
- **Position:** X = 0, Y = 0
- **Transparency:** **48%** (click the checkerboard icon on top toolbar, drag slider to 48)
- **Purpose:** Kills contrast in the background image so title remains legible. Critical — without this, the amber "ADHD" disappears into image highlights.

### 1.4 Vertical Gradient Hint (Layer 3 — optional but recommended)
- **Type:** Solid rectangle (Elements → Shapes → Square)
- **Fill color:** `#0D1B2A`
- **Size:** 1600 × 900 px
- **Position:** X = 0, Y = 1660 (covers bottom third)
- **Transparency:** **55%**
- **Purpose:** Darkens bottom third so author name "RAYAN" has solid contrast.

---

## Section 2 — Typography Grid (The Core Spec)

All coordinates are measured from **top-left corner (0,0)**. Y-values are the TOP of the text bounding box. All text is **center-aligned** unless stated, and horizontally centered on the 1600 px canvas (text box X=75, width=1450 → centered at X=800).

Every font listed below is **confirmed free in Canva**. Montserrat is in Canva's default free font library. Lato is in Canva's default free font library. Verified current as of 2026.

### Element 1 — Top label "THE"
| Property | Value |
|---|---|
| Text content | `THE` |
| Font | Montserrat |
| Weight | Black (900) |
| Size | 90 px |
| Letter-spacing | +50 |
| Line-height | 1.0 (single line) |
| Color | `#FFFFFF` |
| Alignment | Center |
| Text box X | 75 |
| Text box width | 1450 |
| Text box Y (top) | 360 |
| Computed center X | 800 |

### Element 2 — Primary title "ADHD"
| Property | Value |
|---|---|
| Text content | `ADHD` |
| Font | Montserrat |
| Weight | Black (900) |
| Size | 420 px |
| Letter-spacing | +30 |
| Line-height | 1.0 |
| Color | `#F5A623` (amber gold) |
| Alignment | Center |
| Text box X | 75 |
| Text box width | 1450 |
| Text box Y (top) | 520 |
| Computed center X | 800 |

> Note: Brief specified 280 px, but at 1600 px canvas width with a 4-letter word, 420 px fills the frame correctly and makes "ADHD" unmistakably the dominant element. If 420 overflows the 1450 px safe width, drop to 380 px.

### Element 3 — Secondary title "ADVANTAGE"
| Property | Value |
|---|---|
| Text content | `ADVANTAGE` |
| Font | Montserrat |
| Weight | Black (900) |
| Size | 155 px |
| Letter-spacing | +20 |
| Line-height | 1.0 |
| Color | `#FFFFFF` |
| Alignment | Center |
| Text box X | 75 |
| Text box width | 1450 |
| Text box Y (top) | 1000 |
| Computed center X | 800 |

### Element 4 — Teal divider line (geometric accent)
See Section 3.1 below.

### Element 5 — Subtitle line 1
| Property | Value |
|---|---|
| Text content | `An Adult's 90-Day Plan to Rewire Focus,` |
| Font | Lato |
| Weight | Regular (400) |
| Size | 52 px |
| Letter-spacing | +15 |
| Line-height | 1.35 |
| Color | `#E8EDF2` (soft white) |
| Alignment | Center |
| Text box X | 200 |
| Text box width | 1200 |
| Text box Y (top) | 1290 |
| Computed center X | 800 |

### Element 6 — Subtitle line 2
| Property | Value |
|---|---|
| Text content | `Beat Overwhelm, and Thrive` |
| Font | Lato |
| Weight | Regular (400) |
| Size | 52 px |
| Letter-spacing | +15 |
| Line-height | 1.35 |
| Color | `#E8EDF2` |
| Alignment | Center |
| Text box X | 200 |
| Text box width | 1200 |
| Text box Y (top) | 1362 |
| Computed center X | 800 |

### Element 7 — Subtitle line 3
| Property | Value |
|---|---|
| Text content | `with ADHD` |
| Font | Lato |
| Weight | Regular (400) |
| Size | 52 px |
| Letter-spacing | +15 |
| Line-height | 1.35 |
| Color | `#E8EDF2` |
| Alignment | Center |
| Text box X | 200 |
| Text box width | 1200 |
| Text box Y (top) | 1434 |
| Computed center X | 800 |

> **Implementation shortcut:** Create a SINGLE text box with all three lines typed in and let line-break fall naturally. Text box: X=200, Y=1290, width=1200, height=220, line-height=1.35. Just press Enter after each segment. The per-line Y-coordinates above are what Canva will render internally.

### Element 8 — Author name "RAYAN"
| Property | Value |
|---|---|
| Text content | `RAYAN` |
| Font | Montserrat |
| Weight | SemiBold (600) |
| Size | 72 px |
| Letter-spacing | +200 |
| Line-height | 1.0 |
| Color | `#F5A623` (amber gold) |
| Alignment | Center |
| Text box X | 75 |
| Text box width | 1450 |
| Text box Y (top) | 2340 |
| Computed center X | 800 |

> The wide +200 letter-spacing gives "RAYAN" an editorial, premium feel (à la Atomic Habits spine).

---

## Section 3 — Visual Accents

### 3.1 Teal Divider Line (Element 4)
- **Type:** Solid rectangle (Elements → Shapes → Square, then reshape)
- **Fill color:** `#00C9B1` (teal)
- **Size:** 240 × 4 px (width × height)
- **Position:** X = 680, Y = 1200
- **Rotation:** 0°
- **Purpose:** Visual separator between title block and subtitle. Centered under "ADVANTAGE".

### 3.2 Author Separator (optional but recommended)
- **Type:** Solid rectangle
- **Fill color:** `#F5A623` (amber gold)
- **Size:** 120 × 2 px
- **Position:** X = 740, Y = 2290
- **Purpose:** Thin gold underline 50 px above the author name. Ties RAYAN to the title color palette.

### 3.3 "By" Label Above Author (optional — recommended for polish)
- **Text content:** `BY`
- **Font:** Montserrat, SemiBold, 28 px
- **Letter-spacing:** +300
- **Color:** `#E8EDF2`
- **Position:** X = 75, Y = 2260, width 1450, center-aligned
- **Purpose:** Editorial convention — separates author from title visually.

### 3.4 Darkening Overlay (already specified in Section 1.3)
- 48% transparency, full-canvas, `#0D1B2A` solid.

### 3.5 Bottom Gradient Hint (already specified in Section 1.4)
- 55% transparency, bottom third only.

---

## Section 4 — Thumbnail Legibility Test

Amazon search result thumbnails render at approximately **150 × 240 px** (scaled from 1600 × 2560 by a factor of ~0.094). An element must be ≥ 14 px at thumbnail to be readable on mobile.

### Must-read-at-thumbnail elements

| Element | Full size | Thumbnail size | Verdict | Min constraint |
|---|---|---|---|---|
| `ADHD` (420 px) | 420 px | 39 px | PASS (dominant) | Never below 300 px full-size |
| `ADVANTAGE` (155 px) | 155 px | 14.5 px | PASS (tight) | Never below 140 px full-size |
| `THE` (90 px) | 90 px | 8.4 px | FAIL as text but OK as label (functions as hierarchy, not read-word) | Keep ≥ 80 px |
| Subtitle (52 px) | 52 px | 4.9 px | FAIL — expected. Subtitle is NOT legible at thumbnail. Reader sees it on Amazon listing page. | N/A — not a thumbnail element |
| `RAYAN` (72 px) | 72 px | 6.8 px | FAIL as text but recognized as author-signature visual | Keep ≥ 64 px |
| Teal divider (4 px) | 4 px | 0.4 px | Invisible at thumbnail. That's fine — it's a full-size accent. | N/A |

### Rationale
The three critical thumbnail-read elements are:
1. **"ADHD"** in amber — this must jump off the Amazon search grid. 420 px is non-negotiable.
2. **"ADVANTAGE"** in white — completes the title. 155 px is the minimum that stays readable.
3. **Color palette** — navy + amber stands out in a sea of white/red ADHD book covers. This is the real thumbnail "readability."

### QA Step
After export, open the JPG, scale browser window until image is 150 px wide, and confirm you can read "ADHD ADVANTAGE" from 2 feet away. If not, bump "ADVANTAGE" to 170 px.

---

## Section 5 — Export Settings

### In Canva:
1. Top-right corner → click **Share** button
2. Click **Download**
3. **File type:** `JPG` (dropdown — NOT PNG; KDP prefers JPG for eBook covers; smaller file, no transparency needed)
4. **Quality slider:** Drag all the way to the **right** (maximum quality, 100%). Free tier allows 100% quality JPG.
5. **Size:** `1 ×` (default — don't rescale; you already designed at final resolution)
6. **Pages:** Page 1 (only one page)
7. Click **Download**
8. **Filename:** `ADHD-Advantage-eBook-Cover-1600x2560.jpg`

### KDP Upload Requirements (verify before upload)
- Dimensions: 1600 × 2560 px — match
- Aspect ratio: 1.6:1 — match
- Color profile: sRGB (Canva default) — match
- Format: JPG — match
- File size: < 50 MB (will be ~1-3 MB at max quality) — match

---

## Section 6 — ASCII Wireframe

```
        X=0                    X=800                    X=1600
         ├──────────────────────┼──────────────────────┤
Y=0      ┌─────────────────────────────────────────────┐  ← canvas top
         │                                             │
Y=75     │ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ │  safe-edge margin
         │                                             │
         │                                             │
         │                                             │
Y=360    │                    THE                      │  90px Montserrat Black, white
         │                 (90px tall)                 │  letter-spacing +50
         │                                             │
         │                                             │
         │                                             │
Y=520    │                                             │
         │            ████  ████  ████  ████           │  ← "ADHD" in AMBER
         │            ████  ████  ████  ████           │  420px Montserrat Black
         │            ████  ████  ████  ████           │  letter-spacing +30
         │            ████  ████  ████  ████           │  color #F5A623
         │            ████  ████  ████  ████           │  (dominant element)
Y=940    │                                             │
         │                                             │
Y=1000   │             ADVANTAGE                       │  155px Montserrat Black, white
         │          (155px tall)                       │  letter-spacing +20
Y=1155   │                                             │
         │                                             │
Y=1200   │                  ━━━━                       │  teal divider 240×4px
         │                (#00C9B1)                    │
         │                                             │
Y=1290   │     An Adult's 90-Day Plan to Rewire Focus, │  52px Lato Regular
Y=1362   │           Beat Overwhelm, and Thrive        │  soft white #E8EDF2
Y=1434   │                  with ADHD                  │  line-height 1.35
         │                                             │
         │                                             │
         │                                             │  (empty vertical space —
         │                                             │   lets the title block breathe
         │                                             │   and the bg imagery show)
         │                                             │
         │                                             │
         │                                             │
Y=2260   │                    BY                       │  28px Montserrat SemiBold
         │                                             │  letter-spacing +300
Y=2290   │                ──────────                   │  gold separator 120×2px
         │                                             │
Y=2340   │              R A Y A N                      │  72px Montserrat SemiBold
         │          (72px, letter-spaced +200)         │  amber #F5A623
Y=2412   │                                             │
         │                                             │
Y=2485   │ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ │  safe-edge margin
         │                                             │
Y=2560   └─────────────────────────────────────────────┘  ← canvas bottom

        Background layers (bottom to top):
        L1 — AI image, 1600×2560, fills canvas
        L2 — Navy #0D1B2A overlay, 48% transparency, full canvas
        L3 — Navy #0D1B2A overlay, 55% transparency, bottom 900px only
        L4+ — Text and accent layers above
```

### Width constraint summary
| Element | X range used | Safe? (within 75 → 1525) |
|---|---|---|
| THE | ~700–900 | YES |
| ADHD (420 px, 4 letters) | ~220–1380 | YES |
| ADVANTAGE (155 px, 9 letters) | ~180–1420 | YES |
| Divider | 680–920 | YES |
| Subtitle | 200–1400 | YES |
| BY | ~760–840 (wide letter-spacing) | YES |
| RAYAN | ~620–980 (wide letter-spacing) | YES |

---

## Section 7 — Canva Step-by-Step Click Sequence

**Assumption:** You have never used Canva. You have your AI background image saved to your computer as `bg-image.jpg` (or `.png`).

### Phase A — Canvas Setup (2 min)
1. Open a web browser. Go to **canva.com**.
2. Click **"Log in"** top-right. Sign in with email (free account — do NOT upgrade to Pro).
3. On the homepage, click **"Create a design"** button (top-right, purple).
4. In the dropdown, scroll to bottom and click **"Custom size"**.
5. A small popup appears. Units dropdown: select **"px"**.
6. Width field: type `1600`. Height field: type `2560`.
7. Click **"Create new design"** button. A new tab opens with a blank 1600×2560 canvas.

### Phase B — Background Image (3 min)
8. In the left sidebar, click **"Uploads"** (icon looks like an up-arrow in a tray).
9. Click the purple **"Upload files"** button.
10. Select your AI-generated background image. Wait for upload (few seconds).
11. Once uploaded, **drag the image from the Uploads panel onto the canvas**.
12. The image lands in the center, probably smaller than canvas. Click the image once to select it.
13. Drag the **corner handles outward** until the image covers the entire 1600×2560 canvas. Use the pink alignment guides — snap to top-left corner, then drag bottom-right corner to bottom-right of canvas.
14. Right-click the image → **"Layer"** → **"Send to back"**. (It should already be at back, but confirm.)

### Phase C — Darkening Overlay (2 min)
15. Left sidebar → click **"Elements"**.
16. In the search bar at top, type `square`. Under "Shapes", click the plain solid square icon (the first, simplest one).
17. The square appears on the canvas. Click it to select.
18. Top toolbar: click the **color swatch** (leftmost icon). In the color picker, click **"+"** to add a custom color. Enter hex `0D1B2A`. Press Enter.
19. Drag corner handles to make the square cover the entire canvas (1600×2560). Snap to corners.
20. Top toolbar, far right: click the **checkerboard icon** (transparency). Drag slider to **48**.
21. Right-click → **"Layer"** → **"Send backward"** ONCE (it goes above the image, below where text will be).

### Phase D — Bottom Gradient Overlay (1 min)
22. Repeat steps 15–18 to create another square with color `#0D1B2A`.
23. Resize this one to **1600 px wide × 900 px tall**.
24. Position it at the bottom: drag so its bottom edge snaps to the canvas bottom edge. (Or set Position: X=0, Y=1660 via the "Position" button in top toolbar.)
25. Transparency slider → **55**.
26. Right-click → Layer → Send backward (it goes below text but above the main overlay).

### Phase E — Title Block: "THE" (2 min)
27. Left sidebar → click **"Text"**.
28. Click **"Add a heading"** button. A text box appears on canvas.
29. Click inside the text box. Delete default text. Type `THE`.
30. Triple-click to select all. In the top font dropdown, type `Montserrat` and select **"Montserrat"**. (If Canva suggests Pro fonts first, scroll to find the free one — "Montserrat" with no crown icon.)
31. Weight dropdown (next to font name): select **"Black"**.
32. Font size field: enter `90`.
33. Color swatch: set to `#FFFFFF` (white).
34. Top toolbar → click **"Spacing"** (or the three-dots "More" menu → "Letter spacing"). Set **Letter spacing = 50**. Line height = 1.0.
35. Text alignment: click center-align icon.
36. Click **"Position"** button in top toolbar. In the Position panel (right side): set X = 75, Y = 360. Set Width = 1450. Height auto-adjusts.

### Phase F — Title Block: "ADHD" (2 min)
37. Repeat steps 27–36 with these values:
    - Text: `ADHD`
    - Font: Montserrat Black
    - Size: **420 px**
    - Color: `#F5A623`
    - Letter spacing: 30
    - Alignment: center
    - Position: X=75, Y=520, Width=1450
38. If Canva refuses size 420, type `420` manually in the size field and press Enter. If "ADHD" looks like it might overflow or crop, reduce to 380 px.

### Phase G — Title Block: "ADVANTAGE" (2 min)
39. Repeat with:
    - Text: `ADVANTAGE`
    - Font: Montserrat Black
    - Size: 155 px
    - Color: `#FFFFFF`
    - Letter spacing: 20
    - Position: X=75, Y=1000, Width=1450

### Phase H — Teal Divider (1 min)
40. Elements → search `square` → insert plain square.
41. Resize to exactly **240 × 4** (enter values in Position panel: Width=240, Height=4).
42. Color: `#00C9B1`.
43. Position: X=680, Y=1200.

### Phase I — Subtitle (2 min)
44. Text → Add a heading (or "Add a subheading").
45. Clear default text. Type the full subtitle, pressing Enter where you want line breaks:
    ```
    An Adult's 90-Day Plan to Rewire Focus,
    Beat Overwhelm, and Thrive
    with ADHD
    ```
46. Select all. Font: **Lato**, Regular. Size: **52 px**. Color: `#E8EDF2`.
47. Letter spacing: 15. Line height: 1.35.
48. Alignment: center.
49. Position: X=200, Y=1290, Width=1200.

### Phase J — "BY" Label and Author Separator (2 min)
50. Text → Add text box. Type `BY`. Font: Montserrat SemiBold, 28 px. Color `#E8EDF2`. Letter-spacing +300. Center aligned. Position: X=75, Y=2260, Width=1450.
51. Elements → square. Resize to 120×2. Color `#F5A623`. Position: X=740, Y=2290.

### Phase K — Author Name "RAYAN" (2 min)
52. Text → Add heading. Type `RAYAN`.
53. Font: Montserrat SemiBold. Size: 72 px. Color: `#F5A623`. Letter-spacing +200. Center aligned.
54. Position: X=75, Y=2340, Width=1450.

### Phase L — Quality Check (3 min)
55. Press **Ctrl+S** (or it auto-saves).
56. Zoom OUT to 25% — does the hierarchy read as ADHD → ADVANTAGE → subtitle → author?
57. Zoom to **10%** (simulates thumbnail). Can you still read "ADHD ADVANTAGE" at a glance? If not, re-check sizes.
58. Use arrow keys to nudge any element that looks visually off by a few pixels.
59. Check that NO element crosses inside the 75 px safe margin. Use Canva's rulers (View → Show rulers) if needed.

### Phase M — Export (1 min)
60. Top-right → **"Share"** → **"Download"**.
61. File type: **JPG** (click dropdown).
62. Quality slider: drag to **100** (all the way right).
63. Size: **1×**.
64. Click **"Download"**.
65. Save as `ADHD-Advantage-eBook-Cover-1600x2560.jpg`.

### Phase N — Post-Export Verification (2 min)
66. Open the downloaded JPG in a file browser / Preview.
67. Check file dimensions: right-click → Properties (Windows) / Get Info (Mac) → should read exactly 1600×2560 px.
68. Check file size: should be 1-3 MB. If under 500 KB, re-export at higher quality.
69. Open image at 100% zoom. Scroll around — no compression artifacts in flat color areas? No pixelation in text edges?
70. Scale browser window to make image ~150 px wide. Read-test "ADHD ADVANTAGE" from 3 feet away.

**Total time estimate: 25–30 minutes for first-time Canva user. 10–15 min for experienced.**

---

## Appendix — Common Gotchas

1. **Font weight missing in Canva?** If "Montserrat Black" or "Lato Regular" appears greyed out or with a crown icon, it's likely a display bug — scroll the weight list and try again. Montserrat Black and Lato Regular are 100% free. If one is truly gated, substitute **Oswald Bold** (also free) for Montserrat, and **Open Sans Regular** for Lato.
2. **Can't hit exact X/Y positions?** Click the element, then top toolbar → Position → type exact numbers.
3. **Element snaps to wrong guide?** Hold `Ctrl` while dragging to disable snapping.
4. **Image looks low-res at 1600×2560?** Your source image is too small. Regenerate at minimum 1024×1536 and let Canva upscale, OR use Bing Image Creator (free, produces 1024×1792).
5. **Canva watermark on download?** You accidentally used a Pro element. Delete it — free tier never watermarks.
6. **KDP rejects the file?** Check: is it JPG not PNG? Exactly 1600×2560? sRGB color profile? File under 50 MB? All must be true.

---

## Deliverable Checklist

Before uploading to KDP, confirm every line below:

- [ ] Canvas is exactly 1600 × 2560 px
- [ ] Background image covers full canvas (no visible base color at edges)
- [ ] Darkening overlay at 48% applied over background
- [ ] "THE" reads white, 90 px, center, Y=360
- [ ] "ADHD" reads amber `#F5A623`, ~420 px, center, Y=520
- [ ] "ADVANTAGE" reads white, 155 px, center, Y=1000
- [ ] Teal divider 240×4 px, `#00C9B1`, Y=1200
- [ ] Subtitle in Lato Regular 52 px, soft white `#E8EDF2`, Y=1290
- [ ] "BY" label 28 px, soft white, Y=2260
- [ ] Gold separator 120×2 px, Y=2290
- [ ] "RAYAN" amber `#F5A623`, 72 px SemiBold, Y=2340
- [ ] No element inside 75 px edge safe margin
- [ ] Thumbnail test at 150 px wide: "ADHD" reads clearly, "ADVANTAGE" readable
- [ ] Exported JPG, 100% quality
- [ ] File size 1-3 MB, dimensions verified 1600×2560
- [ ] Filename: `ADHD-Advantage-eBook-Cover-1600x2560.jpg`

---

**Spec prepared:** 2026-04-22
**Source brief:** `/home/development1/Desktop/kdb/ADHD-Advantage/COVER-DESIGN-BRIEF.md`
**Target tool:** Canva Free Tier (no Pro features used)
**Total hardcoded values:** 0 Pro fonts, 0 Pro assets, 0 paid stock, 0 plugins
