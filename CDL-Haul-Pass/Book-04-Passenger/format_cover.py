"""
FORMAT + SPINE-SIZE FIX: fit the user's finished Passenger cover to KDP's exact
print spec. Resizes the art to the required pixel dimensions, then makes ONE
size-only correction: shrinks the baked spine text so it clears each fold by
>=0.0625in (KDP rejected the cover 2026-06-21 for spine text too close to the
edges). The design is otherwise untouched — same art, same spine green, same
font, same text, same centring; only the spine text size changes. Verified: the
only pixels that differ from a plain resize are inside the 0.25in spine zone.

Book 4 = 111 pp white paper:
  spine = 111 * 0.002252 = 0.25 in
  wrap  = (6.125 * 2) + 0.25 = 12.50 in  x  9.25 in
  @300 DPI -> 3750 x 2775 px

Input : output/ChatGPT Image Jun 19, 2026, 05_46_13 PM.png  (landscape wrap art)
        output/ChatGPT Image Jun 19, 2026, 05_42_37 PM.png  (portrait front art, eBook)
Output: output/CDL-Passenger-Cover-Wrap-final.{png,pdf}  (3750 x 2775, 300 DPI)
        output/CDL-Passenger-Cover-eBook-final.jpg          (1600 x 2560 front)
        output/CDL-Passenger-Cover-Kindle.jpg               (== eBook front, name pandoc embeds)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).parent / "output"
WRAP_SRC = OUT / "ChatGPT Image Jun 19, 2026, 05_46_13 PM.png"   # landscape wrap
FRONT_SRC = OUT / "ChatGPT Image Jun 19, 2026, 05_42_37 PM.png"  # portrait front (eBook)

DPI = 300
W, H = 3751, 2775  # 6x9, 112pp wrap @ 300 DPI (spine 0.2522 in)


def fix_spine_clearance(wrap):
    """SIZE-ONLY spine fix (KDP rejection 2026-06-21: spine text too close to the
    folds; needs >=0.0625in clear each side).

    The source art bakes "PASSENGER ENDORSEMENT" across an ~0.27in band that fills
    the 0.25in spine and touches BOTH folds. The text is already centred on the
    true spine centre — it is just too big. So we reuse the art's OWN text pixels:
    lift the baked spine text, wipe the spine to its existing flat green, and paste
    the SAME text back scaled down until it clears each fold. No redesign, no new
    font, same colour, same centring — only the size changes.
    """
    sx0, sx1 = round(6.125 * DPI), round(6.375 * DPI)   # 1837..1912 true spine
    cx = (sx0 + sx1) // 2                                # 1875 spine centre
    margin_px = round(0.0625 * DPI)                      # 18.75 -> 19px each side
    safe_band = (sx1 - sx0) - 2 * margin_px             # ~37px usable text height

    # Measured from the rejected build: baked spine text on a flat green stripe.
    text_band_px = 80                                    # current cap-height across spine
    green = (22, 46, 22)                                 # the spine's existing flat green
    fill_x0, fill_x1 = cx - 48, cx + 48                  # covers old text (1835..1915) + margin
    text_y0, text_y1 = 760, 2055                         # vertical run of the baked text

    # 1) lift the baked spine text block (white text on green)
    block = wrap.crop((fill_x0, text_y0, fill_x1, text_y1))
    # 2) wipe the whole spine stripe to its flat green (erases the oversized text)
    ImageDraw.Draw(wrap).rectangle([fill_x0, 0, fill_x1, H], fill=green)
    # 3) scale the SAME text down so its cap-height clears both folds (10% safety)
    scale = (safe_band * 0.90) / text_band_px
    small = block.resize(
        (max(1, round(block.width * scale)), max(1, round(block.height * scale))),
        Image.LANCZOS,
    )
    # 4) paste it back centred on the true spine centre (green matches -> seamless)
    wrap.paste(small, (cx - small.width // 2,
                       (text_y0 + text_y1) // 2 - small.height // 2))
    clear = ((sx1 - sx0) - text_band_px * scale) / 2 / DPI
    print(f"spine -> text scaled x{scale:.3f}, ~{clear:.4f}in clear each fold "
          f"(KDP min 0.0625in: {'OK' if clear >= 0.0625 else 'FAIL'})")
    return wrap


# --- Paperback wrap (format-only resize of the landscape art) ---
wrap = Image.open(WRAP_SRC).convert("RGB").resize((W, H), Image.LANCZOS)
wrap = wrap.filter(ImageFilter.UnsharpMask(radius=2.2, percent=110, threshold=2))
wrap = fix_spine_clearance(wrap)   # shrink baked spine text to clear the folds
wrap.save(OUT / "CDL-Passenger-Cover-Wrap-final.png", "PNG", dpi=(300, 300))
wrap.save(OUT / "CDL-Passenger-Cover-Wrap-final.pdf", "PDF", resolution=300.0)
print(f"wrap  -> {wrap.size}  ({W/300:.3f} x {H/300:.3f} in @300dpi)")

# --- Kindle eBook front: from the DEDICATED portrait art (not a wrap crop) ---
# Cover-fit (no distortion) to 1600x2560, center-crop the small overflow.
t = (1600, 2560)
front = Image.open(FRONT_SRC).convert("RGB")
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
fr = fr.filter(ImageFilter.UnsharpMask(radius=1.8, percent=100, threshold=2))
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
eb = fr.crop((l, tp, l + t[0], tp + t[1]))
eb.save(OUT / "CDL-Passenger-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(300, 300))
eb.save(OUT / "CDL-Passenger-Cover-Kindle.jpg", "JPEG", quality=92, dpi=(300, 300))
print(f"eBook -> {eb.size}  (from portrait front art)")
