"""Source-domain gate (EA3-2026, from EA2-2026 and EA1-2026; cloned 2026-11-17 from EPA608 Book 1, itself
from CRCST/CCMA/SIE, where it replaced the Phlebotomy brand_domain_check.py).

A secondary source (Wikipedia, a tax blog or personal-finance site, a prep
vendor or competitor, a paid tax service) never clears a tag, so none may print
in the Sources list or anywhere else, and the book never makes the banned
claims of EXAM-FACTS section 10 / CONVENTIONS section 3: "official" or
"IRS-approved" study material, "actual / real / recalled exam questions", a
"guarantee", IRS or Treasury seal / emblem language, and never the obsolete
Prometric score scale (40-130, pass 105). "IRS", "Enrolled Agent" and "Special
Enrollment Examination (SEE)" are ALLOWED as descriptive exam identifiers. This
gate scans case-insensitively in every printed manuscript file, including the
generated Sources list in the back matter, and in a built PDF's text when one
is given. The list mirrors CONVENTIONS section 5; add a name to BRAND_RE and to
CONVENTIONS together.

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
    # encyclopedias, flashcard sites, tax blogs and personal-finance sites (never a source row)
    r"wikipedia", r"\bquizlet\b", r"\bstudy\.com\b", r"\bchegg\b", r"\binvestopedia\b", r"\bnerdwallet\b",
    r"\bkiplinger\b", r"\bbankrate\b", r"\bturbotax\b", r"\bh\s?&\s?r\s+block\b", r"\btaxact\b",
    r"\bthe\s+tax\s+adviser\b", r"\bforbes\.com\b",
    # paid tax services (CONVENTIONS section 4: never used)
    r"\bCCH\b", r"\bcheckpoint\s+(?:RIA|edge)\b", r"\btax\s+notes\b", r"\bbloomberg\s+tax\b",
    # EA prep vendors and shelf competitors (EXAM-FACTS section 11; never cited, never named)
    r"\bHOCK\b", r"\bpasskey\b", r"\bgleim\b", r"\bfast\s+forward\s+academy\b", r"\bsurgent\b",
    r"\blambers\b", r"\bbecker\b", r"\bNATP\b",
    # generic exam-prep vendors (never cited, never named)
    r"\bmometrix\b", r"\bkaplan", r"\bnewstone\b",
    r"test\s+prep\s+books", r"\btpb\s+publishing\b", r"\bapex\s+test\s+prep\b", r"\bpractice\s*test\s*geeks\b",
    r"\bunion\s+test\s+prep\b", r"\bsmart\s+edition\b", r"\bascencia\b", r"for\s+dummies",
    # claim misuse (EXAM-FACTS section 10; 31 U.S.C. 333)
    r"\b(?:IRS|treasury|PSI)[- ](?:approved|endorsed|authorized|sanctioned|certified)\b",
    r"\b(?:approved|endorsed|authorized|sponsored)\s+by\s+the\s+(?:IRS|internal\s+revenue\s+service|treasury)\b",
    r"\bofficial\s+(?:IRS\s+|SEE\s+|EA\s+|enrolled\s+agent\s+)?(?:study|guide|prep|practice|review|book|materials?|questions?|exam\s+questions)\b",
    r"\bofficially\s+(?:approved|endorsed|recognized)\b",
    r"\b(?:real|actual|recalled|leaked|live)\s+(?:IRS\s+|SEE\s+|EA\s+)?(?:exam|test)\s+questions\b",
    r"\bguarantee[ds]?\b(?!\s+payments?\b)", r"\b(?:IRS|treasury)\s+(?:seal|emblem|logo|eagle)\b",
    # the obsolete Prometric score scale (EXAM-FACTS sections 1, 4): never printed
    r"\b40\s*(?:-|\u2013|to)\s*130\b", r"\bpassing\s+score\s+(?:of|is)\s+105\b",
]), re.I)
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
NEGATION_RE = re.compile(r"\b(?:not|never|nor|neither)\b", re.I)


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
                # a negated claim ("is not affiliated with ... or endorsed by the IRS",
                # the mandated CONVENTIONS section 6 disclaimer) is the opposite of a claim
                if NEGATION_RE.search(line[max(0, m.start() - 80):m.start()]):
                    continue
                hits += 1
                print(f"SOURCE {name}:{n}: {m.group(0)!r} in: {line.strip()[:120]}")
    print(f"source_domain_check: {hits} finding(s)   gate 0")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
