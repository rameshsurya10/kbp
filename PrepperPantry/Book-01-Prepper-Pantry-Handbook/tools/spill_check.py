"""Report recipes whose text runs onto a second page (a page with no 'Serves' right after a recipe page).

    python3 -m tools.spill_check output/<book>-interior.pdf
"""
import re
import subprocess
import sys

from tools.schema import CHAPTERS

# Pages that may legitimately follow a recipe page: chapter openers and the back matter.
HEADINGS = [*CHAPTERS.values(), "Recipes at a Glance", "Index", "Sources"]
_HEADING = re.compile(r"^\s*(" + "|".join(re.escape(h) for h in HEADINGS) + r")\s*$", re.M)


def spill_pages(pages: list[str]) -> list[int]:
    out = []
    for i in range(1, len(pages)):
        prev, cur = pages[i - 1], pages[i]
        lines = [line for line in cur.splitlines() if line.strip()]
        if "Serves" in prev and "Serves" not in cur and len(lines) > 2 and not _HEADING.search("\n".join(lines[:3])):
            out.append(i + 1)
    return out


def spills(pdf: str) -> list[int]:
    txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, check=True).stdout
    return spill_pages(txt.split("\f"))


if __name__ == "__main__":
    s = spills(sys.argv[1])
    print(f"{len(s)} spill pages: {s}")
    sys.exit(1 if s else 0)
