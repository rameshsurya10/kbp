"""Fit the user's cover image (cover/Enrolled Agent Part 3 Exam Guide.png) to exact KDP geometry.

Image received 2026-11-26 (1536 x 1024, burgundy accent). Panel columns measured; the image tool
garbled one word of the back-cover disclaimer ("theoiigh"), so DISC_BOX is painted over with the
background colour and the CONVENTIONS section 6 disclaimer is re-typeset at full resolution.

No redesign: the back, spine and front panels are cut from that image, scaled uniformly (SHRINK x full
height, because the source prints text near its edges), padded with the panel's own edge pixels, and
the spine fitted to the exact width
for PAGE_COUNT pages. The cover text is baked into the image; the COPY constants below transcribe it
so qa/listing_consistency.py can audit it with ast.

KDP geometry (paperback, B&W, white paper, 8.5 x 11): spine = PAGE_COUNT x 0.002252 in; 0.125 in bleed.
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
SRC = ROOT / "cover" / "Enrolled Agent Part 3 Exam Guide.png"   # user-generated 2026-11-26 (1536 x 1024)

# ---- KDP geometry --------------------------------------------------------------------------
PAGE_COUNT = 333                       # pdfinfo output/EA3-2026-KDP.pdf, final build 2026-11-26 (== generate_book.PAGE_COUNT)
DPI = 300
TRIM_W_IN, TRIM_H_IN, BLEED_IN = 8.5, 11.0, 0.125
IN_PER_PAGE = 0.002252                 # KDP white paper, black ink
SPINE_IN = PAGE_COUNT * IN_PER_PAGE
W_IN = 2 * TRIM_W_IN + SPINE_IN + 2 * BLEED_IN
H_IN = TRIM_H_IN + 2 * BLEED_IN


def px(inches):
    return round(inches * DPI)


W, H = px(W_IN), px(H_IN)
BACK_X0 = px(BLEED_IN)
SPINE_X0 = px(BLEED_IN + TRIM_W_IN)
SPINE_X1 = px(BLEED_IN + TRIM_W_IN + SPINE_IN)
FRONT_X1 = px(BLEED_IN + 2 * TRIM_W_IN + SPINE_IN)
TRIM_Y0, TRIM_Y1 = px(BLEED_IN), px(BLEED_IN + TRIM_H_IN)
SW = SPINE_X1 - SPINE_X0
EBOOK_H = 2560

# ---- source image layout (measured on the Part 3 image, 2026-11-26) ----------------------------
BACK, SPINE, FRONT = (0, 724), (733, 806), (806, 1536)   # burgundy spine band x=733-805 (no fake fold lines)
# The source prints text close to its edges, so every panel is scaled SHRINK x full height and the
# gap is filled by replicating the panel's own edge pixels (navy / teal band). OUTER_PAD = px kept on
# the outer (trim) side; the rest of the width goes to the fold side.
SHRINK = 0.88                              # source prints text near its edges
OUTER_PAD = {"back": 100, "front": 244}   # front artwork centred on the front trim
# Front rows of the source holding the photo (y=494-926). Edge-replicating them would streak the photo
# into the fold-side gap, so there the gap is filled with the cover's navy and feathered into the photo.
PHOTO_ROWS = (536, 918)                    # front photo rows (desk, form, pen)
KEEP_ROWS = (916, 940)                     # burgundy rule under the photo: extended to the spine edge
NAVY_FILL = (2, 13, 40)                    # the image's navy
FEATHER = 40
# Back-cover disclaimer re-typeset (source px): box painted with DISC_FILL, text wrapped to DISC_W.
DISC_BOX = (36, 750, 640, 938)
DISC_W = 560
DISC_FILL = (2, 13, 42)
DISC_INK = (236, 238, 242)
DISC_FONT = ROOT / "cover" / "fonts" / "Montserrat-Medium.ttf"

# ---- printed copy (transcribed; back + spine OCR-verified 2026-11-26; disclaimer re-typeset from DISCLAIMER)
N_ITEMS = 800
EXAM_LEN = 100
N_EXAMS = 3
N_CHAPTER = 500
FRONT_LINES = ["UPDATED FOR TAX YEAR 2026", "ENROLLED AGENT (EA)", "EXAM PART 3 · STUDY GUIDE",
               "REPRESENTATION, PRACTICES AND PROCEDURES",
               "3 Full-Length Practice Exams", "All 4 Content Areas", "Tax Year 2026 Rules in Plain English",
               "800 PRACTICE QUESTIONS", "CLAIRE ASHBY"]
SPINE_TEXT = "ENROLLED AGENT EXAM PART 3 · REPRESENTATION    CLAIRE ASHBY"
BACK_HEAD = ["SPECIAL ENROLLMENT EXAMINATION · PART 3", "LEARN THE RULES. THEN TEST YOURSELF."]
BACK_BODY = ("Part 3 of the Special Enrollment Examination covers representation, practices and procedures: "
             "100 multiple-choice questions in 3.5 hours, delivered by PSI and scored on a scale of 200 to 800. "
             "This guide teaches Circular 230, powers of attorney, collection, examinations and appeals, "
             "penalties and e-file under tax year 2026 rules in plain English, then puts every rule to work "
             "in original practice questions.")
INSIDE = ["800 practice questions, each with an explanation of every answer choice",
          "500 chapter questions across 12 plain-English review chapters",
          "3 full-length 100-question practice exams",
          "Scoring worksheets that break down each exam by content area",
          "All 4 content areas of the Part 3 outline in the PSI bulletin",
          "Tax year 2026 rules, penalty amounts and procedures"]
WHO = ("For first-time and returning candidates preparing for Part 3, and for tax preparers building "
       "toward the enrolled agent credential.")
# printed with typographic quotes; equal to CONVENTIONS section 6 once quotes are normalised
DISCLAIMER = ('This book is an independent study aid. It is not affiliated with, prepared by, sponsored by, or endorsed by the Internal Revenue Service, the U.S. Department of the Treasury, PSI Services LLC, or Prometric. "Enrolled Agent" and "Special Enrollment Examination (SEE)" are used only to identify the examination. The book contains no actual examination questions; all practice questions are original. Tax law is stated as of December 31, 2026 (tax year 2026); exam policies, fees and testing windows change, so confirm them in the current PSI Candidate Information Bulletin and at irs.gov before scheduling. This book is not tax or legal advice.')


def fit(img, width, height, left):
    """Place img in a width x height canvas at x=left, centred vertically; fill the rest by edge replication."""
    a = np.asarray(img)
    top = (height - a.shape[0]) // 2
    right = width - left - a.shape[1]
    assert min(top, left, right) >= 0, (img.size, width, height, left)
    a = np.pad(a, ((top, height - a.shape[0] - top), (left, right), (0, 0)), mode="edge")
    return Image.fromarray(a)


def panel(src, scale, box, width, outer_side):
    p = src.crop((box[0], 0, box[1], src.height))
    p = p.resize((round(p.width * scale), round(src.height * scale)), Image.LANCZOS)
    left = OUTER_PAD[outer_side] if outer_side == "back" else width - p.width - OUTER_PAD[outer_side]
    out = fit(p, width, H, left)
    top = (H - p.height) // 2
    a = np.asarray(out).astype(float)
    x = np.arange(width)
    navy = np.array(NAVY_FILL)[None, None, :]
    if outer_side == "front":
        # Fold side (left of the artwork): navy for every row except the burgundy rule under the photo,
        # so the big ribbon and the photo do not streak toward the spine. Outer side: navy on photo rows.
        ramp_l = np.clip((x - (left - 1)) / FEATHER, 0, 1)[None, :, None]
        ramp_r = np.clip(((left + p.width) - x) / FEATHER, 0, 1)[None, :, None]
        k0, k1 = top + round(KEEP_ROWS[0] * scale), top + round(KEEP_ROWS[1] * scale)
        for y0, y1 in ((0, k0), (k1, H)):
            a[y0:y1] = a[y0:y1] * ramp_l + navy * (1 - ramp_l)
        y0, y1 = top + round(PHOTO_ROWS[0] * scale), top + round(PHOTO_ROWS[1] * scale)
        a[y0:y1] = a[y0:y1] * ramp_r + navy * (1 - ramp_r)
    else:
        # Back: navy on the fold side (the source's last columns carry the spine's maroon glow).
        ramp_r = np.clip(((left + p.width) - x) / FEATHER, 0, 1)[None, :, None]
        a[:] = a * ramp_r + navy * (1 - ramp_r)
    out = Image.fromarray(a.astype("uint8"))
    return out, width - p.width


def retypeset_disclaimer(back, scale):
    """Paint over the image's garbled disclaimer and set DISCLAIMER (typographic quotes) in its place."""
    top = (H - round(1024 * scale)) // 2
    X = lambda x: OUTER_PAD["back"] + round(x * scale)
    Y = lambda y: top + round(y * scale)
    d = ImageDraw.Draw(back)
    d.rectangle((X(DISC_BOX[0]), Y(DISC_BOX[1]), X(DISC_BOX[2]), Y(DISC_BOX[3])), fill=DISC_FILL)
    text = DISCLAIMER.replace(' "', ' \u201c').replace('" ', '\u201d ')
    width, size = X(DISC_BOX[0] + DISC_W) - X(DISC_BOX[0] + 10), 34
    while True:
        font = ImageFont.truetype(str(DISC_FONT), size)
        lines, cur = [], ""
        for w in text.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= width: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
        lh = round(size * 1.32)
        if lh * len(lines) <= Y(DISC_BOX[3]) - Y(DISC_BOX[1]) - 20: break
        size -= 1
    y = Y(DISC_BOX[1]) + 10
    for ln in lines:
        d.text((X(DISC_BOX[0] + 10), y), ln, font=font, fill=DISC_INK); y += lh
    return size, len(lines)


def main():
    if not SRC.is_file():
        raise SystemExit(f"edit_cover_wrap: {SRC.name} not generated yet (cover step, PLAN.md section 8)")
    src = Image.open(SRC).convert("RGB")
    scale = SHRINK * H / src.height                          # one uniform scale for every panel
    back, pb = panel(src, scale, BACK, SPINE_X0, "back")
    disc_font_px, disc_lines = retypeset_disclaimer(back, scale)
    front, pf = panel(src, scale, FRONT, W - SPINE_X1, "front")
    sp = src.crop((SPINE[0], 0, SPINE[1], src.height))
    sp = sp.resize((round(sp.width * scale), round(src.height * scale)), Image.LANCZOS)
    if sp.width > SW:
        cut = (sp.width - SW) // 2
        sp = sp.crop((cut, 0, cut + SW, sp.height))
    sp = fit(sp, SW, H, (SW - sp.width) // 2)
    wrap = Image.new("RGB", (W, H))
    wrap.paste(back, (0, 0)); wrap.paste(sp, (SPINE_X0, 0)); wrap.paste(front, (SPINE_X1, 0))
    wrap = wrap.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))

    wrap.save(OUT / "EA3-2026-Cover-Wrap-final.png", dpi=(DPI, DPI))
    wrap.save(OUT / "EA3-2026-Cover-Wrap-final.pdf", resolution=DPI)
    fr = wrap.crop((SPINE_X1, TRIM_Y0, FRONT_X1, TRIM_Y1))  # front, trimmed (no bleed)
    eb = fr.resize((round(fr.width * EBOOK_H / fr.height), EBOOK_H), Image.LANCZOS)
    eb.save(OUT / "EA3-2026-Cover-eBook-final.jpg", quality=95, dpi=(DPI, DPI))
    fr.resize((150, round(150 * fr.height / fr.width)), Image.LANCZOS).save(OUT / "EA3-2026-Cover-front-150-final.png")
    wrap.resize((W // 4, H // 4), Image.LANCZOS).save(OUT / "EA3-2026-Cover-Wrap-final-preview.png")
    print(json.dumps(dict(size=wrap.size, spine_px=SW, scale=round(scale, 3), eff_dpi=round(src.height / H_IN),
                          pad_back=pb, pad_front=pf, ebook=eb.size)))


if __name__ == "__main__":
    main()
