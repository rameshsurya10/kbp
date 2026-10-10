#!/usr/bin/env python3
"""Callout labels for figure art: text + leader line + point dot, plus the
crosshair proof crops that verify every label endpoint.

Fixes over the round-3 version:
- The leader departs from the text edge NEAREST the point ('auto' anchor):
  text left of its point -> the leader leaves the text's RIGHT edge, text
  right of its point -> LEFT edge, text above/below -> bottom/top centre.
  The old code always used the left edge, so a label placed left of its
  point had its own leader drawn straight through it.
- All leaders are drawn FIRST and every text block (with its white halo)
  is painted on top, so no leader can ever strike through any label.
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

FONT_REG = "/usr/share/fonts/truetype/msttcorefonts/times.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/msttcorefonts/timesbd.ttf"
INK = (26, 26, 26)
LEADER = (60, 60, 60)
HALO_PAD = 5
LINE_GAP = 6
LEADER_WIDTH = 3
DOT_RADIUS = 6


def pad_canvas(im, left=0, right=0, top=0, bottom=0, bg=(255, 255, 255)):
    w, h = im.size
    new = Image.new('RGB', (w + left + right, h + top + bottom), bg)
    new.paste(im.convert('RGB'), (left, top))
    return new, (left, top)


def _text_box(draw, font, font_size, text, tx, ty):
    lines = text.split('\n')
    line_h = font_size + LINE_GAP
    w = max(draw.textlength(ln, font=font) for ln in lines)
    h = line_h * len(lines)
    return lines, line_h, w, h


def _leader_start(anchor, tx, ty, w, h, px, py):
    if anchor == 'auto':
        if px >= tx + w:
            anchor = 'right'
        elif px <= tx:
            anchor = 'left'
        elif py >= ty + h:
            anchor = 'bottom'
        else:
            anchor = 'top'
    if anchor == 'right':
        return tx + w + HALO_PAD, ty + h / 2
    if anchor == 'left':
        return tx - HALO_PAD, ty + h / 2
    if anchor == 'top':
        return tx + w / 2, ty - HALO_PAD
    return tx + w / 2, ty + h + HALO_PAD


def draw_labels(im, labels, font_size=34):
    """labels: list of dicts with keys
    text     label text ('\\n' for extra lines)
    point    (x, y) the structure being labelled, in im's coordinates
    text_xy  (x, y) top-left of the text block
    anchor   optional: 'auto' (default), 'left', 'right', 'top', 'bottom'
    Returns im (drawn in place)."""
    draw = ImageDraw.Draw(im)
    font = ImageFont.truetype(FONT_REG, font_size)
    boxes, leaders = [], []
    for lab in labels:
        tx, ty = lab['text_xy']
        lines, line_h, w, h = _text_box(draw, font, font_size, lab['text'], tx, ty)
        px, py = lab['point']
        lx, ly = _leader_start(lab.get('anchor', 'auto'), tx, ty, w, h, px, py)
        leaders.append((lx, ly, px, py))
        boxes.append((tx, ty, w, h, lines, line_h))
    # white casing under every leader/dot keeps them visible on dark art
    r = DOT_RADIUS
    for lx, ly, px, py in leaders:
        draw.line([lx, ly, px, py], fill=(255, 255, 255), width=LEADER_WIDTH + 4)
        draw.ellipse([px - r - 2, py - r - 2, px + r + 2, py + r + 2], fill=(255, 255, 255))
    for lx, ly, px, py in leaders:
        draw.line([lx, ly, px, py], fill=LEADER, width=LEADER_WIDTH)
        draw.ellipse([px - r, py - r, px + r, py + r], fill=LEADER)
    for tx, ty, w, h, lines, line_h in boxes:
        draw.rectangle([tx - HALO_PAD, ty - HALO_PAD, tx + w + HALO_PAD, ty + h + HALO_PAD],
                       fill=(255, 255, 255))
        for i, ln in enumerate(lines):
            draw.text((tx, ty + i * line_h), ln, font=font, fill=INK)
    return im


def draw_crosshair(draw, x, y, r=18, color=(255, 0, 255)):
    draw.line([x - r, y, x + r, y], fill=color, width=3)
    draw.line([x, y - r, x, y + r], fill=color, width=3)
    draw.ellipse([x - 7, y - 7, x + 7, y + 7], outline=color, width=2)


def proof_crop(im, x, y, out_path, half=150):
    """Crosshair at (x, y) on a copy of im, crop +-half px, save."""
    p = im.convert('RGB').copy()
    draw_crosshair(ImageDraw.Draw(p), x, y)
    box = (max(0, x - half), max(0, y - half), min(p.width, x + half), min(p.height, y + half))
    out_path = pathlib.Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    p.crop(box).save(out_path)
    return out_path
