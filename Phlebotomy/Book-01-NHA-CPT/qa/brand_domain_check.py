"""Brand-domain gate (Task 14 fix I1; CONVENTIONS section 5).

The book names no device, tube or culture-bottle maker. The case-sensitive
section-5 brand grep misses brand names that only appear inside a URL (a
maker's own web domain, a product path), so this gate scans for them
case-insensitively in every printed manuscript file, including the generated
Sources list in the back matter, and in a built PDF's text when one is given.

HTML comments are skipped in .md files (they never print); everything else,
including [VERIFY ...] tags in the tagged build, is scanned.

Usage:
    python3 qa/brand_domain_check.py manuscript/*.md [output/BOOK.pdf ...]
Exit 1 on any hit.
"""
import re
import subprocess
import sys
from pathlib import Path

BRAND_RE = re.compile(
    r"biomerieux|bact-?alert|bactec|gbo\.com|greiner|bd\.com|becton|vacutainer|microtainer|sarstedt|monoject",
    re.I)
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
                print(f"BRAND {name}:{n}: {m.group(0)!r} in: {line.strip()[:120]}")
    print(f"brand_domain_check: {hits} finding(s)   gate 0")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
