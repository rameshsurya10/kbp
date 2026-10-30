"""Source-domain gate (ported 2026-10-28 from SIE Book 1, where it replaced the
Phlebotomy brand_domain_check.py).

A secondary source (Wikipedia, a consumer health site, a nursing or
prep blog, a prep vendor or competitor) never clears a tag, so none may print in the Sources
list or anywhere else, and no other company's mark (e.g. the AAMA's "CMA"
credential presented as ours) may print anywhere. This gate scans case-insensitively in every printed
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
    # encyclopedias and consumer-health / explainer sites
    r"wikipedia", r"healthline", r"webmd", r"verywell", r"medicalnewstoday", r"\bnurseslabs\b",
    r"\bregisterednursern\b", r"\bquizlet\b", r"\bstudy\.com\b", r"\bchegg\b",
    # trademark misuse (EXAM-FACTS section 9): never brand the CCMA as the AAMA's credential
    r"CCMA\s*®", r"NHA\s*®", r"certified\s+medical\s+assistant\s*\(\s*CCMA\s*\)",
    # CCMA prep vendors and competitors on the shelf (docs/next-book-research-2026-10-28.md) -- never cited, never named
    r"\bmometrix\b", r"\bkaplan", r"\bnewstone\b", r"med\s+prep\b", r"clinical\s+prep\s+academy",
    r"test\s+prep\s+books", r"\btpb\s+publishing\b", r"\bapex\s+test\s+prep\b", r"\bpractice\s*test\s*geeks\b",
    r"\bunion\s+test\s+prep\b", r"\bsmart\s+edition\b", r"\bascencia\b", r"for\s+dummies",
    r"\bgocert\b", r"\bmedical\s+assistant\s+test\s+prep\b",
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
