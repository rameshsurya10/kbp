"""
Insert B&W illustration references into the manuscript.

Places:
  - a chapter divider after each chapter's H1 (9 chapters)
  - infographic-alcohol-effects in Chapter 3 (two-phase brain section)
  - infographic-urge-curve   in Chapter 6 (what an urge is)
  - infographic-habit-loop   in Chapter 6 (urge surfing technique)
  - infographic-halt         in Chapter 6 (HALT technique)

Idempotent: if a reference is already present in a file, it is skipped,
so this can be re-run safely.

Usage:
    python3 tools/place_illustrations.py
"""

from pathlib import Path

MANUSCRIPT = Path(__file__).parent.parent / "manuscript"

# (filename, H1 text, divider basename)
CHAPTERS = [
    ("11-ch1-why-you-opened.md", "# Chapter 1: Why You Opened This Book", "ch1-divider"),
    ("12-ch2-mapping-your-drink.md", "# Chapter 2: Mapping Your Drink", "ch2-divider"),
    ("13-ch3-science-without-lecture.md", "# Chapter 3: The Science Without the Lecture", "ch3-divider"),
    ("21-ch4-first-seven-days.md", "# Chapter 4: Your First Seven Days Off", "ch4-divider"),
    ("22-ch5-mocktail-as-craft.md", "# Chapter 5: Mocktail as Craft", "ch5-divider"),
    ("23-ch6-riding-the-urge.md", "# Chapter 6: Riding the Urge", "ch6-divider"),
    ("31-ch7-navigating-social.md", "# Chapter 7: Navigating Social Worlds", "ch7-divider"),
    ("32-ch8-moderate-or-abstain.md", "# Chapter 8: Moderate or Abstain?", "ch8-divider"),
    ("33-ch9-future-default.md", "# Chapter 9: Your Future Default", "ch9-divider"),
]

# (filename, section header, infographic basename, width%)
INFOGRAPHICS = [
    ("13-ch3-science-without-lecture.md", "## The two-phase brain effect",
     "infographic-alcohol-effects", 80),
    ("23-ch6-riding-the-urge.md", "## What an urge actually is",
     "infographic-urge-curve", 90),
    ("23-ch6-riding-the-urge.md", "## Technique 1: Urge surfing",
     "infographic-habit-loop", 70),
    ("23-ch6-riding-the-urge.md", "## Technique 2: HALT — Hungry, Angry, Lonely, Tired",
     "infographic-halt", 70),
]


def insert_after(text: str, anchor: str, image_md: str) -> tuple:
    """Insert image_md two newlines after the line containing `anchor`.
    Returns (new_text, changed)."""
    if image_md in text:
        return text, False  # already placed
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.strip() == anchor.strip():
            lines.insert(i + 1, "")
            lines.insert(i + 2, image_md)
            return "\n".join(lines), True
    raise RuntimeError(f"Anchor not found: {anchor!r}")


def main() -> int:
    changed = 0

    for fname, h1, divider in CHAPTERS:
        path = MANUSCRIPT / fname
        text = path.read_text()
        img = f"![]({{}}/illustrations/{divider}.png){{{{width=55%}}}}".format("")
        img = f"![](illustrations/{divider}.png){{width=55%}}"
        new_text, did = insert_after(text, h1, img)
        if did:
            path.write_text(new_text)
            changed += 1
            print(f"  divider -> {fname}")
        else:
            print(f"  [skip] divider already in {fname}")

    for fname, header, info, width in INFOGRAPHICS:
        path = MANUSCRIPT / fname
        text = path.read_text()
        img = f"![](illustrations/{info}.png){{width={width}%}}"
        new_text, did = insert_after(text, header, img)
        if did:
            path.write_text(new_text)
            changed += 1
            print(f"  {info} -> {fname}")
        else:
            print(f"  [skip] {info} already in {fname}")

    print(f"Done. {changed} insertion(s).")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
