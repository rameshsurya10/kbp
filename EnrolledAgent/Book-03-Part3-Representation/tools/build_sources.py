"""Generate the Sources list in manuscript/99-back-matter.md.

A source is listed only if the manuscript actually relies on it: its refcache
file name (tools/refcache/index.json "file", without .txt) must appear inside
at least one [VERIFY: ...] tag in manuscript/*.md. Rows fetched only as a
reference corpus or only for fact-checking, and never cited in a VERIFY tag,
are left out. Rows that share a URL are listed once.

Each listed row prints as "Title. URL" under a group heading (Internal
Revenue Code; public law; regulations; revenue procedures and notices; IRS
publications; IRS forms and instructions; Internal Revenue Manual; irs.gov pages; other federal
agencies; the exam administrator's bulletin). EA3-2026 (from EA2-2026 and EA1-2026, cloned 2026-11-17 from
the EPA608 Book 1 tool.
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
    ("Internal Revenue Code (Title 26, United States Code)", lambda s: s.startswith("usc26_")),
    ("Public law", lambda s: s.startswith(("pl119_", "pl_"))),
    ("Regulations (Code of Federal Regulations)", lambda s: s.startswith(("cfr26_", "cfr31_", "cfr_"))),
    ("Revenue procedures, notices and announcements", lambda s: s.startswith(("rp_", "notice_", "irb_", "td_"))),
    ("IRS publications", lambda s: re.match(r"p\d", s) is not None),
    ("IRS forms and instructions", lambda s: re.match(r"[fi]\d", s) is not None),
    ("Internal Revenue Manual", lambda s: s.startswith("irm_")),      # EA3-2026: Part 3 cites IRM sections
    ("IRS web pages and news releases", lambda s: s.startswith(("irs_", "ir_"))),
    ("Other federal agencies", lambda s: s.startswith(("ssa_", "fincen_", "treas_"))),
    ("Exam administrator", lambda s: s.startswith("psi_")),
    ("Other sources", lambda s: True),
]

NOTE_RE = re.compile(r"\s*\[[^\]]*\]\s*$")
# Fetch-time working notes in refcache titles that must never print (they name
# the internal cache): " - edition/revision read from the cached text" and
# "(title as listed; section heading read in the cached text)". Added
# 2026-11-26 after the internal-jargon sweep (qa/internal_jargon.py).
CACHE_NOTE_RE = re.compile(r"\s*(?:-\s*(?:edition|revision)(?: year)? read from the cached text"
                           r"|\(title as listed; section heading read in the cached text\))")


def display_title(stem: str, title: str) -> str:
    """The printed title: a DISPLAY override, else the cache title without working notes."""
    if stem in DISPLAY:
        return DISPLAY[stem]
    return CACHE_NOTE_RE.sub("", NOTE_RE.sub("", title)).strip()

# Print titles for rows whose cache title needs more than the automatic
# "[...]" note strip: the cache titles carry working labels (FINAL,
# PRIOR-YEAR, DRAFT, fetch notes) that the reader does not need. Written at
# the final-build task, 2026-11-17. A 2025 publication is cited for rules
# that did not change, never for a 2026 dollar figure (CONVENTIONS section 4a).
_PRIOR = " (2025 edition; cited for rules that are unchanged for 2026)"
DISPLAY: dict[str, str] = {
    "rp_2025_32": "Rev. Proc. 2025-32, 2026 inflation adjustments, reflecting P.L. 119-21",
    "rp_2025_19": "Rev. Proc. 2025-19, 2026 HSA and HDHP limits",
    "notice_2026_10": "Notice 2026-10, 2026 standard mileage rates",
    "notice_2025_67": "Notice 2025-67, 2026 retirement-plan cost-of-living limits",
    "pl119_21": "Public Law 119-21, 139 Stat. 72 (July 4, 2025), the 2025 reconciliation act",
    "p6079": "IRS Publication 6079 (Rev. 5-2026), Annual Federal Tax Refresher (AFTR) Course Outline, for preparation of 2026 individual returns",
    "p505": "IRS Publication 505, Tax Withholding and Estimated Tax (2026)",
    "p17_2025": "IRS Publication 17, Your Federal Income Tax" + _PRIOR,
    "p501": "IRS Publication 501, Dependents, Standard Deduction, and Filing Information" + _PRIOR,
    "p523": "IRS Publication 523, Selling Your Home" + _PRIOR,
    "p525": "IRS Publication 525, Taxable and Nontaxable Income" + _PRIOR,
    "p550": "IRS Publication 550, Investment Income and Expenses" + _PRIOR,
    "p555": "IRS Publication 555, Community Property (Rev. 2024; cited for rules that are unchanged for 2026)",
    "p559": "IRS Publication 559, Survivors, Executors, and Administrators" + _PRIOR,
    "p590a": "IRS Publication 590-A, Contributions to Individual Retirement Arrangements (IRAs)" + _PRIOR,
    "p590b": "IRS Publication 590-B, Distributions from Individual Retirement Arrangements (IRAs)" + _PRIOR,
    "p596": "IRS Publication 596, Earned Income Credit" + _PRIOR,
    "p970": "IRS Publication 970, Tax Benefits for Education" + _PRIOR,
    "f1040_2026_draft": "IRS Form 1040 (2026), draft",
    "f1040s1a_2026_draft": "IRS Schedule 1-A (Form 1040), Additional Deductions, draft",
    "f1040sa_2026_draft": "IRS Schedule A (Form 1040), Itemized Deductions (2026), draft",
    "i1040gi": "IRS Instructions for Form 1040 (2025); cited for rules that are unchanged for 2026",
    "i1040gi_2025_draft": "IRS Instructions for Form 1040, draft (2025 version; cited for rules that are unchanged for 2026)",
    "i1040sca_2025_draft": "IRS Instructions for Schedule A, draft (2025 version; cited for rules that are unchanged for 2026)",
    "i2441_2026_draft": "IRS Instructions for Form 2441 (2026), Child and Dependent Care Expenses, draft",
}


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
        cited.append({"stem": stem, "title": display_title(stem, row["title"]), "url": url})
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
