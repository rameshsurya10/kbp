"""Fit the user's approved cover image (output/Enrolled Agent Exam Part 1 Study Guide.png) to exact KDP geometry.

No redesign: the back, spine and front panels are cut from that image, scaled uniformly to 300 DPI,
widened at the fold side with the panel's own navy edge, and the spine cropped to the exact width
for PAGE_COUNT pages. The cover text is baked into the image; the COPY constants below transcribe it
(back + spine checked by OCR 2026-11-18) so qa/listing_consistency.py can audit it with ast.

KDP geometry (paperback, B&W, white paper, 8.5 x 11): spine = PAGE_COUNT x 0.002252 in; 0.125 in bleed.
"""
import json
from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
SRC = OUT / "Enrolled Agent Exam Part 1 Study Guide.png"

# ---- KDP geometry --------------------------------------------------------------------------
PAGE_COUNT = 359                       # pdfinfo output/EA1-2026-KDP.pdf (== generate_book.PAGE_COUNT)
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

# ---- source image layout (fake fold lines at x=712-713 and 798-799 are dropped) --------------
BACK, SPINE, FRONT = (0, 710), (714, 798), (800, 1536)
PAD_COL = {"back": 708, "front": 802}  # clean navy column used to widen each panel

# ---- printed copy (transcribed from the image) ----------------------------------------------
N_ITEMS = 800
EXAM_LEN = 100
N_EXAMS = 3
N_CHAPTER = 500
FRONT_LINES = ["UPDATED FOR TAX YEAR 2026", "ENROLLED AGENT (EA)", "EXAM PART 1 · STUDY GUIDE", "INDIVIDUALS",
               "3 Full-Length Practice Exams", "All 6 Content Areas", "Tax Year 2026 Law in Plain English",
               "800 PRACTICE QUESTIONS", "CLAIRE ASHBY"]
SPINE_TEXT = "ENROLLED AGENT EXAM PART 1 · INDIVIDUALS    CLAIRE ASHBY"
BACK_HEAD = ["SPECIAL ENROLLMENT EXAMINATION · PART 1", "LEARN THE RULES. THEN TEST YOURSELF."]
BACK_BODY = ("Part 1 of the Special Enrollment Examination covers individual taxation: 100 multiple-choice "
             "questions in 3.5 hours, delivered by PSI and scored on a scale of 200 to 800. This guide teaches "
             "tax year 2026 law in plain English, including the 2025 tax law changes and the new Schedule 1-A "
             "deductions, then puts every rule to work in original practice questions.")
INSIDE = ["800 practice questions, each with an explanation of every answer choice",
          "500 chapter questions across 12 plain-English review chapters",
          "3 full-length 100-question practice exams",
          "Scoring worksheets that break down each exam by content area",
          "All 6 content areas of the Part 1 outline in the PSI bulletin",
          "Tax year 2026 law, including the 2025 tax law changes"]
WHO = ("For first-time and returning candidates preparing for Part 1, and for tax preparers building "
       "toward the enrolled agent credential.")
# printed with typographic quotes; equal to CONVENTIONS section 6 once quotes are normalised
DISCLAIMER = ('This book is an independent study aid. It is not affiliated with, prepared by, sponsored by, or endorsed by the Internal Revenue Service, the U.S. Department of the Treasury, PSI Services LLC, or Prometric. "Enrolled Agent" and "Special Enrollment Examination (SEE)" are used only to identify the examination. The book contains no actual examination questions; all practice questions are original. Tax law is stated as of December 31, 2026 (tax year 2026); exam policies, fees and testing windows change, so confirm them in the current PSI Candidate Information Bulletin and at irs.gov before scheduling. This book is not tax or legal advice.')


def panel(src, scale, box, width, pad_side, pad_col):
    p = src.crop((box[0], 0, box[1], src.height))
    p = p.resize((round(p.width * scale), H), Image.LANCZOS)
    extra = width - p.width
    assert extra >= 0, (box, extra)
    edge = src.crop((pad_col, 0, pad_col + 1, src.height)).resize((max(extra, 1), H), Image.LANCZOS)
    out = Image.new("RGB", (width, H))
    if pad_side == "right":
        out.paste(p, (0, 0)); out.paste(edge, (p.width, 0))
    else:
        out.paste(edge, (0, 0)); out.paste(p, (extra, 0))
    return out, extra


def main():
    src = Image.open(SRC).convert("RGB")
    scale = H / src.height                                   # one uniform scale for every panel
    back, pb = panel(src, scale, BACK, SPINE_X0, "right", PAD_COL["back"])
    front, pf = panel(src, scale, FRONT, W - SPINE_X1, "left", PAD_COL["front"])
    sp = src.crop((SPINE[0], 0, SPINE[1], src.height))
    sp = sp.resize((round(sp.width * scale), H), Image.LANCZOS)
    cut = (sp.width - SW) // 2
    sp = sp.crop((cut, 0, cut + SW, H))
    wrap = Image.new("RGB", (W, H))
    wrap.paste(back, (0, 0)); wrap.paste(sp, (SPINE_X0, 0)); wrap.paste(front, (SPINE_X1, 0))
    wrap = wrap.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))

    wrap.save(OUT / "EA1-2026-Cover-Wrap-final.png", dpi=(DPI, DPI))
    wrap.save(OUT / "EA1-2026-Cover-Wrap-final.pdf", resolution=DPI)
    fr = wrap.crop((SPINE_X1, TRIM_Y0, FRONT_X1, TRIM_Y1))  # front, trimmed (no bleed)
    eb = fr.resize((round(fr.width * EBOOK_H / fr.height), EBOOK_H), Image.LANCZOS)
    eb.save(OUT / "EA1-2026-Cover-eBook-final.jpg", quality=95, dpi=(DPI, DPI))
    fr.resize((150, round(150 * fr.height / fr.width)), Image.LANCZOS).save(OUT / "EA1-2026-Cover-front-150-final.png")
    wrap.resize((W // 4, H // 4), Image.LANCZOS).save(OUT / "EA1-2026-Cover-Wrap-final-preview.png")
    print(json.dumps(dict(size=wrap.size, spine_px=SW, scale=round(scale, 3), eff_dpi=round(src.height / H_IN),
                          pad_back=pb, pad_front=pf, ebook=eb.size)))


if __name__ == "__main__":
    main()
