"""
Insert a blank line before every Markdown list that lacks one.

Pandoc (and CommonMark) require a blank line before a list. Without it, the
list items are absorbed into the preceding paragraph as lazy continuation
text and render as a run-on line instead of a bulleted/numbered list.

Chapter 5's recipes were written with **Ingredients** / **Method** / **Notes**
headers immediately followed by list items and no blank line — so the lists
rendered as run-on paragraphs. This fixes that.

Idempotent: a list already preceded by a blank line is left alone.

Usage:
    python3 tools/fix_list_spacing.py
"""

import re
from pathlib import Path

MANUSCRIPT = Path(__file__).parent.parent / "manuscript"
LIST_ITEM = re.compile(r"^\s*([-*+]|\d+\.)\s")


def fix_file(path: Path) -> int:
    lines = path.read_text().split("\n")
    out = []
    fixes = 0
    for i, line in enumerate(lines):
        is_list = LIST_ITEM.match(line)
        if is_list and i > 0:
            prev = lines[i - 1]
            # A list needs a blank line before its first item. If the previous
            # line is non-blank text (not itself a list item), insert one.
            if prev.strip() and not LIST_ITEM.match(prev):
                out.append("")
                fixes += 1
        out.append(line)
    if fixes:
        path.write_text("\n".join(out))
    return fixes


def main() -> int:
    total = 0
    for path in sorted(MANUSCRIPT.glob("*.md")):
        n = fix_file(path)
        if n:
            print(f"  {path.name}: inserted {n} blank line(s) before lists")
        total += n
    print(f"Done. {total} fix(es).")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
