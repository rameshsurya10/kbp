"""Regenerate SME-PUNCHLIST.md from the per-file ledgers in sme/.

EA3-2026 (from EA2-2026 and EA1-2026, cloned 2026-11-17 from EPA608 Book 1, itself from CRCST/CCMA/SIE). An
SME spot-check by a credentialed EA or CPA (about 10 percent of items; EXAM-FACTS section 1) is
RECOMMENDED for the regulatory thresholds (PLAN.md section 6). Until
then the SIE rule applies: every row must be cleared against a primary source, hedged in
print (HEDGED: the hedge text was grepped in the publish PDF) or cut. Zero
rows may stay open (SME / ESCALATE) at upload.

Inputs:
  - sme/NN-*.md for NN in 00-16 and 99 (one per manuscript file): one table
    row per VERIFY tag / FACT-CHECK comment,
    "| # | file:line | claim | primary URL -> passage | result | note |".
  - sme/00-high-risk.md (the cross file): section 1 holds the high-risk seeded
    rows (EXAM-FACTS sections 3-10 and the CONVENTIONS section 9 currency list) in the same row format.
    A missing cross file counts as zero high-risk rows (scaffold state).

Output: SME-PUNCHLIST.md with the result-code key, a summary table by file,
the high-risk summary sentence, and every row (per-file or high-risk) whose
result is still open (claim cell copied verbatim). The script refuses to write
if a row carries a result code it does not know, so a typo cannot silently
drop a row.

Usage:
    python3 tools/merge_sme.py           # rewrite SME-PUNCHLIST.md
    python3 tools/merge_sme.py --check   # exit 1 if SME-PUNCHLIST.md is stale
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SME = ROOT / "sme"
OUT = ROOT / "SME-PUNCHLIST.md"
CROSS = SME / "00-high-risk.md"
CODES = [
    ("Y", "supported as printed by the cited primary source"),
    ("FIXED-CITE", "tag corrected"),
    ("FETCHED-Y", "supported by a newly cached primary source"),
    ("CHANGED", "printed wording corrected"),
    ("HEDGED", "hedged in print (dated 'as of' the cached regulation text / 'confirm with your certifying program' / 'follow the manufacturer instructions'); hedge text grepped in the publish PDF"),
    ("SME", "OPEN: no primary source settles it yet (must be 0 at upload: clear, hedge or cut)"),
    ("ESCALATE", "OPEN: waiting on a controller ruling"),
    ("N/A", "moot: the claim is not printed (comment only)"),
]
OPEN_CODES = {"SME", "ESCALATE"}
ROW = re.compile(r"^\| (\d+) \| ")
LEDGER_NAME = re.compile(r"^(0\d|1\d|99)-.*\.md$")


def ledger_files() -> list[Path]:
    return sorted(p for p in SME.glob("*.md")
                  if LEDGER_NAME.match(p.name) and p.resolve() != CROSS.resolve())


def parse_rows(path: Path, text: str) -> list[tuple[int, str, str]]:
    """(row number, claim, result) for every ledger row in `text`."""
    rows = []
    for line in text.splitlines():
        if not ROW.match(line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if len(cells) < 6:
            raise SystemExit(f"{path.name}: malformed row: {line[:80]}")
        if cells[-2] not in dict(CODES):
            raise SystemExit(f"{path.name} row {cells[0]}: unknown result code {cells[-2]!r}")
        rows.append((int(cells[0]), cells[2], cells[-2]))
    return rows


def parse_ledger(path: Path) -> list[tuple[int, str, str]]:
    return parse_rows(path, path.read_text(encoding="utf-8"))


def high_risk_rows() -> list[tuple[int, str, str]]:
    """Rows of section 1 ("## 1. ...") of the cross file ([] while it is absent or has no section 1)."""
    if not CROSS.is_file():
        return []
    text = CROSS.read_text(encoding="utf-8")
    if "## 1." not in text:
        return []
    sec1 = text.split("## 1.", 1)[1].split("\n## ", 1)[0]
    return parse_rows(CROSS, sec1)


def build() -> str:
    names = [c for c, _ in CODES]
    summary, open_rows, totals = [], [], {c: 0 for c in names}
    total_rows = 0
    for path in ledger_files():
        rows = parse_ledger(path)
        counts = {c: 0 for c in names}
        for num, claim, result in rows:
            counts[result] += 1
            if result in OPEN_CODES:
                open_rows.append(f"| {path.stem} | {num} | {claim} | {result} |")
        for c in names:
            totals[c] += counts[c]
        total_rows += len(rows)
        summary.append(f"| [{path.name}](sme/{path.name}) | {len(rows)} | "
                       + " | ".join(str(counts[c]) for c in names) + " |")
    hr = high_risk_rows()
    hr_open = [(n, claim, r) for n, claim, r in hr if r in OPEN_CODES]
    open_rows += [f"| {CROSS.stem} | {n} | {claim} | {r} |" for n, claim, r in hr_open]
    out = [
        "# Source-verification punch list (merged by tools/merge_sme.py)",
        "",
        "Every factual claim in the book is checked against a primary source cached in `tools/refcache/`.",
        "A row is cleared from a primary source, hedged in print, or cut; a recommended SME spot-check by a credentialed EA or CPA (user decision pending) reviews the high-risk rows (2026 thresholds, phase-outs, OBBBA provisions, computed answers).",
        "",
        "- Each manuscript file has its own row-by-row ledger in `sme/`, one row per VERIFY tag and per FACT-CHECK comment.",
        f"- `sme/{CROSS.name}` section 1 holds the high-risk seeded rows (leak-rate thresholds and which rule applies, evacuation levels, small-appliance percentages, dates, penalty, exam facts).",
        "- This file is generated: edit the ledgers, then run `python3 tools/merge_sme.py`.",
        "",
        "Result codes:",
        "",
        "| Code | Meaning |",
        "|---|---|",
        *[f"| {c} | {m} |" for c, m in CODES],
        "",
        "## Summary by file",
        "",
        "| file | rows | " + " | ".join(names) + " |",
        "|---|---|" + "---|" * len(names),
        *summary,
        f"| **total** | **{total_rows}** | " + " | ".join(f"**{totals[c]}**" for c in names) + " |",
        "",
        f"High-risk section: {len(hr)} high-risk rows, {len(hr) - len(hr_open)} cleared, "
        f"{len(hr_open)} open. See `sme/{CROSS.name}`.",
        "",
        f"## Open rows ({len(open_rows)}; must be 0 at upload)",
        "",
        "| file | ledger row | claim as printed | result |",
        "|---|---|---|---|",
        *open_rows,
    ]
    return "\n".join(out) + "\n"


def main() -> int:
    new = build()
    if "--check" in sys.argv:
        stale = not OUT.is_file() or OUT.read_text(encoding="utf-8") != new
        print("SME-PUNCHLIST.md: STALE" if stale else "SME-PUNCHLIST.md: up to date")
        return 1 if stale else 0
    OUT.write_text(new, encoding="utf-8")
    print(f"SME-PUNCHLIST.md: wrote {new.count(chr(10))} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
