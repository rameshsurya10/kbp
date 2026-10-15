"""Generate the Sources list in manuscript/99-back-matter.md.

A source is listed only if the manuscript actually relies on it: its refcache
file name (tools/refcache/index.json "file", without .txt) must appear inside
at least one [VERIFY: ...] tag in manuscript/*.md. Rows fetched only as a
reference corpus or only for fact-checking, and never cited in a VERIFY tag,
are left out. Rows that share a URL are listed once.

Each listed row prints as "Title. URL" under a group heading (FINRA; SEC and
federal regulations; MSRB; IRS and Treasury; other federal and statutory
bodies). Only primary sources may be cited (plan "Accuracy"): a row whose URL
is a secondary or vendor domain (qa/source_domain_check.BRAND_RE) stops the
build. DISPLAY overrides the refcache title where the cache title carries
working notes (fetch method, facts quoted, etc.) that must not print. The block between the SOURCES:BEGIN and SOURCES:END markers is
rewritten; do not hand-edit it.

Usage:
    python3 tools/build_sources.py           # rewrite the block
    python3 tools/build_sources.py --check   # exit 1 if the block is stale
    python3 tools/build_sources.py --list    # print cited and uncited rows
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "manuscript"
INDEX = ROOT / "tools" / "refcache" / "index.json"
BACK = MANUSCRIPT / "99-back-matter.md"
BEGIN = "<!-- SOURCES:BEGIN -->"
END = "<!-- SOURCES:END -->"
VERIFY_RE = re.compile(r"\[VERIFY:[^\]]*\]")

# The secondary/vendor domain pattern is shared with the printed-text gate.
sys.path.insert(0, str(ROOT / "qa"))
from source_domain_check import BRAND_RE  # noqa: E402

# (heading, predicate on the refcache file stem), first match wins. Refcache
# file names start with the issuer (Task 2 Step 5).
GROUPS = [
    ("FINRA rules, notices and guidance", lambda s: s.startswith("finra_")),
    ("SEC rules and federal regulations",
     lambda s: s.startswith(("sec_", "ecfr_", "investor_gov_", "cfr_"))),
    ("Municipal Securities Rulemaking Board", lambda s: s.startswith("msrb_")),
    ("Internal Revenue Service and U.S. Treasury",
     lambda s: s.startswith(("irs_", "treasury_", "treasurydirect_", "ofac_"))),
    ("Other federal and statutory sources", lambda s: True),
]

# Print titles for rows whose cache title carries working notes.
DISPLAY: dict[str, str] = {}


def cited_text() -> str:
    tags = []
    for md in sorted(MANUSCRIPT.glob("*.md")):
        tags += VERIFY_RE.findall(md.read_text(encoding="utf-8"))
    return "\n".join(tags)


def clean_url(url: str) -> str:
    return url.split()[0]          # drop "(PDF: ...)" style notes after the address


def cited_rows() -> tuple[list[dict], list[dict]]:
    tags = cited_text()
    cited, uncited, seen = [], [], set()
    for row in json.loads(INDEX.read_text(encoding="utf-8")):
        stem = row["file"].removesuffix(".txt")
        if not re.search(rf"(?<![\w-]){re.escape(stem)}(?![\w-])", tags):
            uncited.append(row)
            continue
        url = clean_url(row["url"])
        if BRAND_RE.search(url):
            raise SystemExit(f"{stem}: secondary/vendor source cited in a VERIFY tag ({url}); "
                             "only primary sources clear a tag")
        if url in seen:
            continue
        seen.add(url)
        cited.append({"stem": stem, "title": DISPLAY.get(stem, row["title"]), "url": url})
    return cited, uncited


def group_of(stem: str) -> str:
    return next(name for name, test in GROUPS if test(stem))


def build_block() -> str:
    cited, _ = cited_rows()
    lines = [BEGIN, ""]
    for name, _test in GROUPS:
        rows = sorted((r for r in cited if group_of(r["stem"]) == name), key=lambda r: r["title"].lower())
        if not rows:
            continue
        lines += [f"#### {name}", ""]
        lines += [f"- {r['title']}. <{r['url']}>" for r in rows]
        lines.append("")
    lines.append(END)
    return "\n".join(lines)


def main() -> int:
    if "--list" in sys.argv:
        cited, uncited = cited_rows()
        print(f"cited ({len(cited)}):")
        for r in cited:
            print(f"  [{group_of(r['stem'])}] {r['title']}")
        print(f"not cited in any VERIFY tag ({len(uncited)}):")
        for r in uncited:
            print(f"  {r['file']}")
        return 0
    text = BACK.read_text(encoding="utf-8")
    start, stop = text.index(BEGIN), text.index(END) + len(END)
    new = text[:start] + build_block() + text[stop:]
    if "--check" in sys.argv:
        stale = new != text
        print("sources: STALE" if stale else "sources: up to date")
        return 1 if stale else 0
    BACK.write_text(new, encoding="utf-8")
    print(f"sources: wrote {len(cited_rows()[0])} entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
