"""Regenerate SME-PUNCHLIST.md from the per-file ledgers in sme/.

Inputs:
  - sme/02-*.md ... sme/10-*.md: one table row per VERIFY tag / FACT-CHECK
    comment, "| # | file:line | claim | source -> passage | result | note |".
  - sme/00-sme-care-and-rows.md: section 1 (the 19 SME-care facts; the last
    cell is the verdict) and section 2 (punch-list rows 1-66; the second cell
    is the new status).

Output: SME-PUNCHLIST.md with the result-code key, a summary table by file,
the SME-care / rows 1-66 sentence, and every per-file row whose result is SME
(claim cell copied verbatim). The script refuses to write if a ledger row
carries a result code it does not know, so a typo cannot silently drop a row.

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
CROSS = SME / "00-sme-care-and-rows.md"
CODES = [
    ("Y", "supported as printed"),
    ("FIXED-CITE", "tag corrected"),
    ("FETCHED-Y", "supported by a newly cached source"),
    ("CHANGED", "printed wording corrected"),
    ("SME", "no free source settles it; needs the human CPT/PBT reviewer"),
    ("ESCALATE", "resolved by the controller"),
    ("N/A", "moot: the claim is not printed (comment only)"),
]
ROW = re.compile(r"^\| (\d+) \| ")


def ledger_files() -> list[Path]:
    return sorted(p for p in SME.glob("[01][0-9]-*.md") if not p.name.startswith("00-"))


def parse_ledger(path: Path) -> list[tuple[int, str, str]]:
    """(row number, claim, result) for every ledger row."""
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not ROW.match(line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if len(cells) < 6:
            raise SystemExit(f"{path.name}: malformed row: {line[:80]}")
        rows.append((int(cells[0]), cells[2], cells[-2]))
    return rows


def cross_counts() -> tuple[int, int, int, int]:
    """(facts total, facts cleared, rows 1-66 cleared, rows 1-66 SME)."""
    text = CROSS.read_text(encoding="utf-8")
    sec1 = text.split("## 1.", 1)[1].split("\n## ", 1)[0]
    sec2 = text.split("## 2.", 1)[1].split("\n## ", 1)[0]
    facts = [l for l in sec1.splitlines() if ROW.match(l)]
    cleared = sum(1 for l in facts if "CLEARED" in l.strip().strip("|").split(" | ")[-1])
    status = [l.strip().strip("|").split(" | ")[1] for l in sec2.splitlines() if ROW.match(l)]
    sme = sum(1 for s in status if "SME" in s)
    return len(facts), cleared, len(status) - sme, sme


def build() -> str:
    names = [c for c, _ in CODES]
    summary, open_rows, totals = [], [], {c: 0 for c in names}
    total_rows = 0
    for path in ledger_files():
        rows = parse_ledger(path)
        counts = {c: 0 for c in names}
        for num, claim, result in rows:
            if result not in counts:
                raise SystemExit(f"{path.name} row {num}: unknown result code {result!r}")
            counts[result] += 1
            if result == "SME":
                open_rows.append(f"| {path.stem} | {num} | {claim} |")
        for c in names:
            totals[c] += counts[c]
        total_rows += len(rows)
        summary.append(f"| [{path.name}](sme/{path.name}) | {len(rows)} | "
                       + " | ".join(str(counts[c]) for c in names) + " |")
    nf, fc, rc, rs = cross_counts()
    facts = (f"The {nf} SME-care facts are all CLEARED, with two or more independent sources each."
             if fc == nf else f"Of the {nf} SME-care facts, {fc} are CLEARED.")
    out = [
        "# SME punch list (Task 14 Step 2, merged by tools/merge_sme.py)",
        "",
        "Every factual claim in the book was checked against a cached source in `tools/refcache/`.",
        "",
        "- Each manuscript file has its own row-by-row ledger in `sme/`, one row per VERIFY tag and per FACT-CHECK comment.",
        "- `sme/00-sme-care-and-rows.md` holds the 19 SME-care facts, the earlier punch-list rows 1-66 with updated status, and the figure audit.",
        "- The pre-merge punch list is kept in `sme/_history-punchlist-rows-1-66.md`.",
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
        f"{facts} Earlier rows 1-66: {rc} CLEARED and {rs} SME. See `sme/00-sme-care-and-rows.md`.",
        "",
        "## Open for the human SME reviewer (per-tag rows marked SME)",
        "",
        "| file | ledger row | claim as printed |",
        "|---|---|---|",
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
