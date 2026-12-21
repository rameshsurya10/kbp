"""KDP margin gate: no ink in the no-print zones of a no-bleed interior.

KDP (no bleed): top/bottom/outside >= 0.25 in; inside >= 0.5 in for 151-300 pages.
Pages are mirrored: odd = right-hand page (inside edge on the LEFT).
The previewer flagged the jar-label sheets (2026-12-01) for exactly this.

    python3 -m qa.margins output/AmishPantry-Book1-interior.pdf
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

DPI = 36                  # coarse is enough for a zone check, and fast on 241 colour pages
EDGE_IN = 0.25
INSIDE_IN = 0.5
INK = 235                 # any channel darker than this counts as ink (paper is white)


def _has_ink(im: Image.Image, box) -> bool:
    region = im.crop(box).convert("L")
    return region.getextrema()[0] < INK


def ink_outside_margins(pdf: Path) -> list[str]:
    problems = []
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", str(DPI), "-png", str(pdf), f"{tmp}/p"], check=True)
        for f in sorted(Path(tmp).glob("p-*.png")):
            n = int(f.stem.split("-")[-1])
            with Image.open(f) as im:
                w, h = im.size
                e, ins = round(EDGE_IN * DPI), round(INSIDE_IN * DPI)
                left, right = (ins, e) if n % 2 else (e, ins)
                zones = {"top": (0, 0, w, e), "bottom": (0, h - e, w, h),
                         "left": (0, 0, left, h), "right": (w - right, 0, w, h)}
                hit = [z for z, box in zones.items() if _has_ink(im, box)]
                if hit:
                    problems.append(f"page {n}: ink in the {'/'.join(hit)} no-print zone")
    return problems


if __name__ == "__main__":
    probs = ink_outside_margins(Path(sys.argv[1]))
    print("\n".join(probs) or "margins OK")
    sys.exit(1 if probs else 0)
