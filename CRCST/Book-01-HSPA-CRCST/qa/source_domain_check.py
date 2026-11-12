"""Source-domain gate (CRCST Book 1; ported 2026-11-03 from CCMA Book 1, itself
from SIE Book 1, where it replaced the Phlebotomy brand_domain_check.py).

A secondary source (Wikipedia, a consumer health site, a nursing or
prep blog, a prep vendor or competitor) never clears a tag, so none may print in the Sources
list or anywhere else, and no mark may be misused: CRCST, HSPA and IAHCSMM never
carry a (R) symbol (EXAM-FACTS section 9; registration unconfirmed), and the book
never calls itself or its content "HSPA-approved" or "official". This gate scans case-insensitively in every printed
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
    # trademark / claim misuse (EXAM-FACTS section 9): no (R) on CRCST, HSPA or IAHCSMM, no endorsement claims
    r"CRCST\s*®", r"HSPA\s*®", r"IAHCSMM\s*®", r"HSPA-approved", r"IAHCSMM-approved",
    r"\bofficial\s+(?:CRCST|HSPA|IAHCSMM)\b", r"\b(?:real|actual)\s+exam\s+questions\b",
    # generic exam-prep vendors and competitors (never cited, never named); add CRCST-specific
    # shelf competitors here and in CONVENTIONS section 5 together once the listing research names them
    r"\bmometrix\b", r"\bkaplan", r"\bnewstone\b",
    r"test\s+prep\s+books", r"\btpb\s+publishing\b", r"\bapex\s+test\s+prep\b", r"\bpractice\s*test\s*geeks\b",
    r"\bunion\s+test\s+prep\b", r"\bsmart\s+edition\b", r"\bascencia\b", r"for\s+dummies",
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
