"""Gray stand-in images (tagged in PNG metadata) so the layout can be built before the art exists.

    python3 -m tools.placeholders          # create any missing art/raw/*.png from ART-TRACKER keys
    python3 -m tools.placeholders --check  # exit 1 while any placeholder remains (pre-upload gate)
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, PngImagePlugin

BOOK = Path(__file__).resolve().parent.parent
RAW = BOOK / "art" / "raw"
TAG = "placeholder"


def is_placeholder(p: Path) -> bool:
    with Image.open(p) as im:
        return im.info.get("kbp") == TAG


def make_missing(keys_shapes) -> int:
    RAW.mkdir(parents=True, exist_ok=True)
    n = 0
    for key, shape in keys_shapes:
        p = RAW / f"{key}.png"
        if p.exists():
            continue
        size = (1024, 1536) if shape.startswith("Portrait") else (1536, 1024)
        meta = PngImagePlugin.PngInfo()
        meta.add_text("kbp", TAG)
        Image.new("RGB", size, (214, 210, 200)).save(p, pnginfo=meta)
        n += 1
    return n


def remaining() -> list[str]:
    return sorted(p.name for p in RAW.glob("*.png") if is_placeholder(p))


if __name__ == "__main__":
    if "--check" in sys.argv:
        left = remaining()
        print(f"{len(left)} placeholder images remain" + (": " + ", ".join(left[:10]) if left else ""))
        sys.exit(1 if left else 0)
    sys.path.insert(0, str(BOOK))
    from tools.make_art_tracker import items
    print(f"created {make_missing([(i['key'], i['shape']) for i in items() if not i['key'].startswith('aplus')])} placeholders")
