"""
FORMAT-ONLY: take the user's finished cover image and fit it to KDP's exact
print spec. Does NOT change the design — only resizes to the required pixel
dimensions and exports the print PDF + a derived Kindle front.

Input : output/ChatGPT Image Jun 18, 2026, 06_28_21 PM.png  (user's wrap art)
Output: output/CDL-AirBrakes-Cover-Wrap-final.{png,pdf}  (3772 x 2775, 300 DPI)
        output/CDL-AirBrakes-Cover-eBook-final.jpg          (1600 x 2560 front)
"""
from pathlib import Path
from PIL import Image, ImageFilter

OUT = Path(__file__).parent / "output"
SRC = OUT / "ChatGPT Image Jun 20, 2026, 11_02_35 AM.png"

W, H = 3772, 2775  # 6x9, 144pp wrap @ 300 DPI

im = Image.open(SRC).convert("RGB")
# Resize to the exact canvas (preserves ALL content; ~4% horizontal fit, no crop).
wrap = im.resize((W, H), Image.LANCZOS)
wrap = wrap.filter(ImageFilter.UnsharpMask(radius=2.2, percent=110, threshold=2))
wrap.save(OUT / "CDL-AirBrakes-Cover-Wrap-final.png", "PNG", dpi=(300, 300))
wrap.save(OUT / "CDL-AirBrakes-Cover-Wrap-final.pdf", "PDF", resolution=300.0)
print(f"wrap  -> {wrap.size}  ({W/300:.3f} x {H/300:.3f} in @300dpi)")

# Kindle front: crop the front (right) panel of the wrap, fit to 1600x2560.
front = wrap.crop((int(W * 0.53), 0, W, H))
t = (1600, 2560)
s = max(t[0] / front.width, t[1] / front.height)
fr = front.resize((round(front.width * s), round(front.height * s)), Image.LANCZOS)
l = (fr.width - t[0]) // 2
tp = (fr.height - t[1]) // 2
fr.crop((l, tp, l + t[0], tp + t[1])).save(OUT / "CDL-AirBrakes-Cover-eBook-final.jpg", "JPEG", quality=92, dpi=(300, 300))
print("eBook -> (1600, 2560)")
