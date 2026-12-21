"""Copy ChatGPT downloads (~/Downloads/<tracker-key>.png) into art/raw/, replacing placeholders.

A backup copy of every original goes to kbp/image-protein/. Only keys from ART-TRACKER are taken.

    python3 -m tools.import_downloads [SOURCE_DIR]
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

from PIL import Image

BOOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BOOK))
from tools.make_art_tracker import items  # noqa: E402
from tools.placeholders import RAW, is_placeholder  # noqa: E402

BACKUP = BOOK.parent.parent / "image-protein"
MIN_SIDE = 1000          # ChatGPT gives 1024 px on the short side; anything smaller is a bad download


def import_from(src: Path) -> tuple[list[str], list[str]]:
    BACKUP.mkdir(parents=True, exist_ok=True)
    copied, bad = [], []
    for it in items():
        f = src / it["file"]
        if not f.exists():
            continue
        try:
            with Image.open(f) as im:
                ok = min(im.size) >= MIN_SIDE
        except OSError:
            ok = False
        if not ok:
            bad.append(it["file"])
            continue
        shutil.copy2(f, BACKUP / it["file"])
        shutil.copy2(f, RAW / it["file"])
        copied.append(it["key"])
    return copied, bad


if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Downloads"
    copied, bad = import_from(src)
    left = [p.name for p in RAW.glob("*.png") if is_placeholder(p)]
    print(f"imported {len(copied)}; bad {bad or 'none'}; placeholders left {len(left)}")
