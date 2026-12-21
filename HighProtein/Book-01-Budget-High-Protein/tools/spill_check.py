"""Report recipes whose text runs onto a second page (a page with no 'Serves' right after a recipe page)."""
import re
import subprocess
import sys


def spills(pdf: str) -> list[int]:
    txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, check=True).stdout
    pages = txt.split("\f")
    out = []
    for i in range(1, len(pages)):
        prev, cur = pages[i - 1], pages[i]
        lines = [l for l in cur.splitlines() if l.strip()]
        if "Serves" in prev and "Serves" not in cur and len(lines) > 2 and not re.search(r"^\s*(Breakfasts|Bowls|Chicken|Beef|Fish|Beans|Slow|Snacks|Recipes at a Glance)", "\n".join(lines[:3]), re.M):
            out.append(i + 1)
    return out


if __name__ == "__main__":
    s = spills(sys.argv[1])
    print(f"{len(s)} spill pages: {s}")
    sys.exit(1 if s else 0)
