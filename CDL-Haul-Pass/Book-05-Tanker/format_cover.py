"""
FORMAT-ONLY: fit the user's finished Passenger cover to KDP's exact print spec.
Does NOT change the design — resizes to required pixel dimensions and exports
the print wrap PDF + a derived Kindle front.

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
from PIL import Image, ImageFilter

OUT = Path(__file__).parent / "output"
WRAP_SRC = OUT / "ChatGPT Image Jun 19, 2026, 05_46_13 PM.png"   # landscape wrap
FRONT_SRC = OUT / "ChatGPT Image Jun 19, 2026, 05_42_37 PM.png"  # portrait front (eBook)

W, H = 3750, 2775  # 6x9, 111pp wrap @ 300 DPI (spine 0.25 in)

# --- Paperback wrap (format-only resize of the landscape art) ---
wrap = Image.open(WRAP_SRC).convert("RGB").resize((W, H), Image.LANCZOS)
wrap = wrap.filter(ImageFilter.UnsharpMask(radius=2.2, percent=110, threshold=2))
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
