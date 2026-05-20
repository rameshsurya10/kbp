"""
Restructure the color photos from a separate gallery into inline placement.

Moves:
  - hero photo (insert-page-01)        -> Chapter 5 opener, after the divider
  - 12 mocktail photos (02-13)         -> inline in Chapter 5, after each
                                          numbered recipe heading, captioned
  - 3 lifestyle photos (14, 15, 16)    -> appended to the 3 phase-opener pages,
                                          alongside the existing B&W line art

The separate gallery file (50-color-insert.md) is deleted by the caller; the
build script auto-skips it (50- prefix = optional).

Idempotent: re-running skips anything already inserted.

Usage:
    python3 tools/restructure_photos.py
"""

import re
from pathlib import Path

MANUSCRIPT = Path(__file__).parent.parent / "manuscript"
CH5 = MANUSCRIPT / "22-ch5-mocktail-as-craft.md"

# Recipe N (1-12) is photographed on insert-page-(N+1). Hero is insert-page-01.
RECIPE_HEADING = re.compile(r"^### (\d+)\. (.+)$")


def restructure_chapter5() -> int:
    text = CH5.read_text()
    if "insert-page-01.jpg" in text:
        print("  [skip] Chapter 5 photos already placed")
        return 0

    lines = text.split("\n")
    out = []
    inserted = 0
    for line in lines:
        out.append(line)

        # Hero photo right after the chapter divider.
        if "ch5-divider.png" in line:
            out.append("")
            out.append("![](illustrations/insert-page-01.jpg){width=75%}")
            inserted += 1
            continue

        # Mocktail photo right after each numbered recipe heading.
        m = RECIPE_HEADING.match(line)
        if m:
            recipe_n = int(m.group(1))
            name = m.group(2).strip()
            photo_n = recipe_n + 1  # recipe 1 -> page 02 ... recipe 12 -> page 13
            out.append("")
            out.append(
                f"![{name}](illustrations/insert-page-{photo_n:02d}.jpg){{width=70%}}"
            )
            inserted += 1

    CH5.write_text("\n".join(out))
    print(f"  Chapter 5: inserted hero + {inserted - 1} mocktail photos")
    return inserted


def append_phase_photo(filename: str, photo: str) -> None:
    path = MANUSCRIPT / filename
    text = path.read_text()
    ref = f"illustrations/{photo}"
    if ref in text:
        print(f"  [skip] {filename} already has {photo}")
        return
    text = text.rstrip() + f"\n\n![](illustrations/{photo}){{width=80%}}\n"
    path.write_text(text)
    print(f"  {filename}: appended {photo}")


def main() -> int:
    print("Restructuring Chapter 5...")
    restructure_chapter5()
    print("Appending lifestyle photos to phase openers...")
    append_phase_photo("10-phase-1-opener.md", "insert-page-14.jpg")
    append_phase_photo("20-phase-2-opener.md", "insert-page-15.jpg")
    append_phase_photo("30-phase-3-opener.md", "insert-page-16.jpg")
    print("Done.")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
