"""Source-domain gate (SIE plan "Gates"; renamed from brand_domain_check.py
in SIE Task 2).

A secondary source (Wikipedia, Investopedia, a law firm, trade press, a prep
vendor or competitor) never clears a tag, so none may print in the Sources
list or anywhere else, and no other company's mark (e.g. "Smart SIE") may
print anywhere. This gate scans case-insensitively in every printed
manuscript file, including the generated Sources list in the back matter, and
in a built PDF's text when one is given. The list mirrors CONVENTIONS section
5; add a name to BRAND_RE and to CONVENTIONS together. (The separate
real-issuer grep list in CONVENTIONS section 6 is a reviewer grep, not this
gate: names such as "Apple" are ordinary words.)

HTML comments are skipped in .md files (they never print); everything else,
including [VERIFY ...] tags in the tagged build, is scanned.

Usage:
    python3 qa/source_domain_check.py manuscript/*.md [output/BOOK.pdf ...]
Exit 1 on any hit.
"""
import re
import subprocess
import sys
from pathlib import Path

BRAND_RE = re.compile(r"|".join([
    # encyclopedias and explainer sites
    r"wikipedia", r"investopedia",
    # another company's registered mark (EXAM-FACTS section 8)
    r"smart\s*sie",
    # SIE prep vendors and competitors on the shelf (spec section 1) -- never cited, never named
    r"\bkaplan", r"for\s+dummies", r"\bachievable\b", r"\bexamfx\b", r"securities\s+training\s+corp",
    r"\bstcusa\b", r"\bknopman\b", r"pass\s*perfect", r"solomon\s+exam", r"series\s*7\s*guru",
    r"test\s+prep\s+books", r"\bmometrix\b", r"\bns\s+publications\b", r"milestone\s+edsuccess",
    r"northgate\s+test\s+prep", r"\bexamcore\b", r"test\s+ace\s+academy",
    # secondary domains seen during research (law firms, trade press, AARP)
    r"davispolk\.com", r"morganlewis\.com", r"willkie\.com", r"aarp\.org",
]), re.I)
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)


def text_of(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        return subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True,
                              check=True).stdout
    return COMMENT_RE.sub(lambda m: "\n" * m.group(0).count("\n"), path.read_text(encoding="utf-8"))


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    hits = 0
    for name in argv:
        for n, line in enumerate(text_of(Path(name)).splitlines(), 1):
            for m in BRAND_RE.finditer(line):
                hits += 1
                print(f"SOURCE {name}:{n}: {m.group(0)!r} in: {line.strip()[:120]}")
    print(f"source_domain_check: {hits} finding(s)   gate 0")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
