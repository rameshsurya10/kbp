"""Shared helpers: step badges and wrapped caption columns."""
from PIL import ImageFont
from annotate import FONT_REG, FONT_BOLD


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def badge(draw, cx, cy, n, fill, R=28, size=34):
    f = ImageFont.truetype(FONT_BOLD, size)
    draw.ellipse([cx - R, cy - R, cx + R, cy + R], fill=fill, outline=(20, 20, 20), width=2)
    t = str(n)
    draw.text((cx - draw.textlength(t, font=f) / 2, cy - size * 0.55), t, font=f, fill=(255, 255, 255))


def caption_block(draw, x, y, width, head, body, head_size, body_size):
    """Bold heading + wrapped body; returns the y below the block."""
    hb = ImageFont.truetype(FONT_BOLD, head_size)
    fb = ImageFont.truetype(FONT_REG, body_size)
    for ln in wrap(draw, head, hb, width):
        draw.text((x, y), ln, font=hb, fill=(26, 26, 26)); y += head_size + 8
    for ln in wrap(draw, body, fb, width):
        draw.text((x, y), ln, font=fb, fill=(40, 40, 40)); y += body_size + 8
    return y
