"""heart-cardiac-cycle.png -- Heart-physiology deck, "The cardiac cycle",
4 panel groups. Round 5: all build-added text enlarged to >= 8pt at the
placed width (canvas 2670 px / 6.9 in = 387 ppi; 7pt = 37.6 px em)."""
from PIL import Image, ImageDraw, ImageFont
from annotate import FONT_REG, FONT_BOLD

im = Image.open('ext/re_cardiac_trim.png').convert('RGB')
w, h = im.size
BODY, HEAD = 44, 46
CAP_H, KEY_H = 2 * (BODY + 10) + HEAD + 50, BODY + 60
canvas = Image.new('RGB', (w, h + CAP_H + KEY_H), (255, 255, 255))
canvas.paste(im, (0, 0))
d = ImageDraw.Draw(canvas)
font, bold = ImageFont.truetype(FONT_REG, BODY), ImageFont.truetype(FONT_BOLD, HEAD)
captions = [
    ("1. Atria fill", ["Blood returns from the body", "and lungs, filling the atria."]),
    ("2. AV valves open", ["Blood flows from the atria", "into the relaxed ventricles."]),
    ("3. Atria contract", ["Atrial systole tops off", "the ventricles."]),
    ("4. Ventricles contract", ["Semilunar valves open;", "blood is ejected."]),
]
pw = w / 4
for i, (head, body) in enumerate(captions):
    cx = pw * i + pw / 2
    assert max(d.textlength(t, font=font) for t in body) < pw - 20, head
    y = h + 20
    d.text((cx - d.textlength(head, font=bold) / 2, y), head, font=bold, fill=(26, 26, 26))
    y += HEAD + 14
    for line in body:
        d.text((cx - d.textlength(line, font=font) / 2, y), line, font=font, fill=(40, 40, 40))
        y += BODY + 10
ky = h + CAP_H + 10
x = 40
d.text((x, ky), "Key:", font=bold, fill=(26, 26, 26)); x += d.textlength("Key:", font=bold) + 40
for col, txt in (((200, 40, 30), "oxygen-rich blood"), ((60, 110, 170), "oxygen-poor blood")):
    d.line([x, ky + HEAD // 2 + 4, x + 80, ky + HEAD // 2 + 4], fill=col, width=12); x += 100
    d.text((x, ky), txt, font=font, fill=(26, 26, 26)); x += d.textlength(txt, font=font) + 80
canvas.save('final/heart-cardiac-cycle.png')
print('cardiac', canvas.size, 'body pt', BODY / (canvas.width / 6.9) * 72)
