"""
Compose the Air Brakes paperback wrap: place text + UI onto the text-free
photographic background, at exact KDP print spec (144pp → 3772x2775, 0.32in
spine), with the barcode corner reserved. Compliant copy only.

Output: output/CDL-AirBrakes-Cover-Wrap-final.png + .pdf  (3772 x 2775, 300 DPI)
        output/CDL-AirBrakes-Cover-eBook-final.jpg          (1600 x 2560 front)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).parent
OUT = ROOT / "output"
FONTS = ROOT / "cover" / "fonts"
BG = ROOT / "cover" / "ChatGPT Image Jun 18, 2026, 05_42_26 PM.png"

CHAR = (14, 24, 37)
OFFWHITE = (238, 243, 249)
ICE = (127, 179, 230)
AMBER = (240, 200, 90)

W, H = 3772, 2775
BLEED = 37
SPINE_L, SPINE_R = 1837, 1934
FRONT_CX = (SPINE_R + (W - BLEED)) // 2
BACK_L, BACK_R = BLEED, SPINE_L

def font(name, size): return ImageFont.truetype(str(FONTS / name), size)
def tw(d, s, f): b = d.textbbox((0, 0), s, font=f); return b[2] - b[0]

def centered(d, cx, y, s, f, fill, ls=0):
    if ls:
        widths = [tw(d, ch, f) + ls for ch in s]; total = sum(widths) - ls; x = cx - total // 2
        for ch, w in zip(s, widths): d.text((x, y), ch, font=f, fill=fill); x += w
    else:
        d.text((cx - tw(d, s, f) // 2, y), s, font=f, fill=fill)

def wrap_lines(d, s, f, maxw):
    out, line = [], ""
    for word in s.split():
        t = (line + " " + word).strip()
        if tw(d, t, f) <= maxw: line = t
        else:
            if line: out.append(line)
            line = word
    if line: out.append(line)
    return out

# ---- background: cover-fit to exact wrap canvas ----
src = Image.open(BG).convert("RGB")
scale = max(W / src.width, H / src.height)
rs = src.resize((round(src.width * scale), round(src.height * scale)), Image.LANCZOS)
left = (rs.width - W) // 2; top = (rs.height - H) // 2
bg = rs.crop((left, top, left + W, top + H))
# Sharpen the upscaled photo (best achievable without an AI upscaler installed).
bg = bg.filter(ImageFilter.UnsharpMask(radius=2.4, percent=120, threshold=2))
img = bg.convert("RGBA")

overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(overlay)

# =================== SPINE band (dark, for legibility) ===================
d.rectangle([SPINE_L, 0, SPINE_R, H], fill=CHAR + (255,))

# =================== FRONT (right panel) ===================
d.rectangle([SPINE_R, 300, W, 1410], fill=CHAR + (238,))
f_ban = font("Oswald.ttf", 74); bw = tw(d, "HAUL PASS", f_ban)
centered(d, FRONT_CX, 350, "HAUL PASS", f_ban, ICE, ls=14)
d.line([FRONT_CX - bw//2 - 240, 394, FRONT_CX - bw//2 - 130, 394], fill=ICE, width=5)
d.line([FRONT_CX + bw//2 + 150, 394, FRONT_CX + bw//2 + 260, 394], fill=ICE, width=5)
f_title = font("Anton-Regular.ttf", 270)
centered(d, FRONT_CX, 470, "AIR", f_title, OFFWHITE)
centered(d, FRONT_CX, 740, "BRAKES", f_title, OFFWHITE)
d.line([FRONT_CX - 600, 1075, FRONT_CX + 600, 1075], fill=AMBER, width=6)
centered(d, FRONT_CX, 1103, "CDL STUDY GUIDE 2026", font("Oswald.ttf", 64), OFFWHITE, ls=6)
centered(d, FRONT_CX, 1205, "300+ PRACTICE QUESTIONS  ·  3 FULL-LENGTH TESTS", font("Oswald.ttf", 44), ICE, ls=2)
# author plate
auth_y = H - 360
d.rectangle([SPINE_R, auth_y, W, auth_y + 150], fill=CHAR + (230,))
centered(d, FRONT_CX, auth_y + 32, "WADE CALLOWAY", font("Oswald.ttf", 78), OFFWHITE, ls=12)

# =================== SPINE text ===================
stxt = "HAUL PASS  ·  AIR BRAKES  ·  WADE CALLOWAY"
f_spine = font("Oswald.ttf", 44)
tmp = Image.new("RGBA", (1500, 90), (0, 0, 0, 0)); td = ImageDraw.Draw(tmp)
td.text((0, 0), stxt, font=f_spine, fill=OFFWHITE)
tb = td.textbbox((0, 0), stxt, font=f_spine); tmp = tmp.crop(tb).rotate(90, expand=True)
overlay.alpha_composite(tmp, (SPINE_L + (SPINE_R - SPINE_L - tmp.width)//2, (H - tmp.height)//2))

# =================== BACK (left panel) ===================
bx0, bx1 = BACK_L + 70, BACK_R - 70
d.rounded_rectangle([bx0, 240, bx1, H - 470], 24, fill=CHAR + (232,))
tx, ty = bx0 + 70, 310; maxw = bx1 - bx0 - 140
for ln in wrap_lines(d, "PASS THE AIR BRAKES TEST — WITH A GUIDE THAT ACTUALLY TEACHES IT", font("Oswald.ttf", 62), maxw):
    d.text((tx, ty), ln, font=font("Oswald.ttf", 62), fill=OFFWHITE); ty += 74
ty += 18
for ln in wrap_lines(d, "Almost every CDL driver needs this test. Clear it and lose the “L” restriction.", font("Oswald.ttf", 40), maxw):
    d.text((tx, ty), ln, font=font("Oswald.ttf", 40), fill=ICE); ty += 50
ty += 24
body = ("This study guide breaks the whole air brake system into plain-English, easy-to-understand "
        "lessons, then drills you with original, exam-realistic questions and explained answers.")
for ln in wrap_lines(d, body, font("Oswald.ttf", 36), maxw):
    d.text((tx, ty), ln, font=font("Oswald.ttf", 36), fill=OFFWHITE); ty += 46
ty += 30
d.text((tx, ty), "INSIDE YOU'LL FIND:", font=font("Oswald.ttf", 40), fill=AMBER); ty += 64
bullets = [
    "Plain-English explanations of the parts, the numbers,",
    "  the seven-step check, braking on grades, and ABS",
    "300+ original practice questions, every answer explained",
    "3 full-length practice tests that match the real exam",
    "Memory hooks, most-missed traps, and 7/14/30-day plans",
]
fb = font("Oswald.ttf", 36)
for b in bullets:
    if b.startswith("  "):
        d.text((tx + 44, ty), b.strip(), font=fb, fill=OFFWHITE)
    else:
        d.ellipse([tx, ty + 16, tx + 14, ty + 30], fill=ICE)
        d.text((tx + 40, ty), b, font=fb, fill=OFFWHITE)
    ty += 50
ty += 26
d.text((tx, ty), "Book 2 in the Haul Pass CDL series.", font=font("Oswald.ttf", 38), fill=ICE); ty += 64
disc = ("This book is an independent study aid and is not affiliated with, endorsed by, or sponsored by "
        "any DMV, the FMCSA, AAMVA, or any government agency. It does not guarantee any exam result. "
        "Always consult your state's official CDL manual for current requirements.")
for ln in wrap_lines(d, disc, font("Oswald.ttf", 24), maxw - 680):
    d.text((tx, ty), ln, font=font("Oswald.ttf", 24), fill=(170, 185, 200)); ty += 32

# Barcode quiet zone: white, bottom-RIGHT of back panel (next to spine)
bc_w, bc_h = 600, 360
bc_x1, bc_y1 = BACK_R - 75, H - BLEED - 75
d.rectangle([bc_x1 - bc_w, bc_y1 - bc_h, bc_x1, bc_y1], fill=(255, 255, 255, 255))

# ---- composite + save ----
final = Image.alpha_composite(img, overlay).convert("RGB")
final.save(OUT / "CDL-AirBrakes-Cover-Wrap-final.png", "PNG", dpi=(300, 300))
final.save(OUT / "CDL-AirBrakes-Cover-Wrap-final.pdf", "PDF", resolution=300.0)
print("wrap:", final.size)

# eBook front (crop right panel → 1600x2560)
front = final.crop((SPINE_R, 0, W, H)); t = (1600, 2560)
s = max(t[0]/front.width, t[1]/front.height)
fr = front.resize((round(front.width*s), round(front.height*s)), Image.LANCZOS)
l = (fr.width - t[0])//2; tp = (fr.height - t[1])//2
fr.crop((l, tp, l+t[0], tp+t[1])).save(OUT / "CDL-AirBrakes-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(300, 300))
print("eBook: 1600x2560")
