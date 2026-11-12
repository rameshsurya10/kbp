"""Generate the Sources list in manuscript/99-back-matter.md.

A source is listed only if the manuscript actually relies on it: its refcache
file name (tools/refcache/index.json "file", without .txt) must appear inside
at least one [VERIFY: ...] tag in manuscript/*.md. Rows fetched only as a
reference corpus or only for fact-checking, and never cited in a VERIFY tag,
are left out. Rows that share a URL are listed once.

Each listed row prints as "Title. URL" under a group heading (federal
regulations; EPA Section 608, HFC/AIM Act, SNAP and ozone pages; OSHA; NIOSH;
DOT/PHMSA; standards bodies such as ASHRAE, AHRI and UL, named only, never
quoted). EPA608 Book 1, ported 2026-11-12 from CRCST Book 1.
Only primary sources may be cited (CONVENTIONS section 4): a row whose URL
is a secondary or vendor domain (qa/source_domain_check.BRAND_RE) stops the
build. A trailing "[...]" working note in a refcache title (fetch method,
"copied from" provenance) is dropped automatically; DISPLAY overrides a
title outright where more must change. The block between the SOURCES:BEGIN and SOURCES:END markers is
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
# file names start with the issuer (tools/fetch_refcache.py).
GROUPS = [
    ("Federal regulations (Code of Federal Regulations and Federal Register)",
     lambda s: s.startswith(("cfr40_", "cfr29_", "cfr49_", "ecfr_", "fr_"))),
    ("Environmental Protection Agency: Section 608", lambda s: s.startswith("epa608_")),
    ("Environmental Protection Agency: HFCs and the AIM Act", lambda s: s.startswith("hfc_")),
    ("Environmental Protection Agency: SNAP program", lambda s: s.startswith("snap_")),
    ("Environmental Protection Agency: ozone layer and ODS phaseout", lambda s: s.startswith(("oz_", "ods_", "epa_"))),
    ("Occupational Safety and Health Administration", lambda s: s.startswith("osha_")),
    ("National Institute for Occupational Safety and Health", lambda s: s.startswith(("niosh_", "cdc_"))),
    ("Department of Transportation (PHMSA)", lambda s: s.startswith(("phmsa_", "dot_"))),
    ("Standards bodies (named only, never quoted)", lambda s: s.startswith(("ashrae_", "ahri_", "ul_", "iso_"))),
    ("Other sources", lambda s: True),
]

NOTE_RE = re.compile(r"\s*\[[^\]]*\]\s*$")

# Print titles for rows whose cache title needs more than the automatic
# "[...]" note strip. Empty until the back matter is written.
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
        cited.append({"stem": stem, "title": DISPLAY.get(stem, NOTE_RE.sub("", row["title"])), "url": url})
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
