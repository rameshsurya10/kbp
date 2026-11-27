"""Tests for tools/merge_sme.py (SIE plan Task 1 Step 4).

Ported from SIE via CCMA, CRCST and EPA608 (EA1-2026: SME spot-check by an EA/CPA recommended, user decision pending): every row is cleared from a
primary source, hedged in print (HEDGED) or cut, and 0 rows may stay open at
upload. Ledgers are sme/NN-*.md for NN in 00-19 and 99 (this book uses 00-16, 99); sme/00-high-risk.md is
the cross file whose section 1 holds the high-risk seeded rows.
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import merge_sme as ms  # noqa: E402

HEAD = "| # | file:line | claim | primary URL -> passage | result | note |\n|---|---|---|---|---|---|\n"


def ledger(*rows):
    return HEAD + "".join(f"| {i} | f.md:{i} | claim {i} | https://www.finra.org/x -> p | {r} | |\n"
                          for i, r in enumerate(rows, 1))


@pytest.fixture
def sme(tmp_path, monkeypatch):
    d = tmp_path / "sme"
    d.mkdir()
    (d / "00-high-risk.md").write_text("# High-risk rows\n\n## 1. High-risk seeded rows\n\n"
                                       + ledger("Y", "HEDGED", "SME") + "\n## 2. Notes\n\nnone\n")
    (d / "_TEMPLATE.md").write_text(HEAD)
    monkeypatch.setattr(ms, "SME", d)
    monkeypatch.setattr(ms, "CROSS", d / "00-high-risk.md")
    return d


def test_ledger_prefixes_00_to_19_and_99(sme):
    for name in ("00-front-matter.md", "02-regulators-participants.md", "17-registration-conduct.md",
                 "19-practice-exam-2.md", "99-back-matter.md", "20-stray.md", "98-x.md"):
        (sme / name).write_text(ledger("Y"))
    names = [p.name for p in ms.ledger_files()]
    assert names == ["00-front-matter.md", "02-regulators-participants.md", "17-registration-conduct.md",
                     "19-practice-exam-2.md", "99-back-matter.md"]
    assert "00-high-risk.md" not in names and "_TEMPLATE.md" not in names


def test_hedged_is_a_known_code(sme):
    (sme / "05-equity.md").write_text(ledger("HEDGED", "Y", "CHANGED"))
    out = ms.build()
    assert "| HEDGED |" in out
    assert "05-equity.md" in out


def test_unknown_code_refuses(sme):
    (sme / "05-equity.md").write_text(ledger("MAYBE"))
    with pytest.raises(SystemExit):
        ms.build()


def test_open_rows_listed_with_high_risk_section(sme):
    (sme / "08-options.md").write_text(ledger("Y", "SME"))
    out = ms.build()
    assert "| 08-options | 2 | claim 2 |" in out
    # the high-risk section-1 summary counts its rows and its open rows
    assert "3 high-risk rows" in out and "1 open" in out
    assert "must be 0 at upload" in out


def test_missing_cross_file_counts_zero_high_risk_rows(sme):
    (sme / "00-high-risk.md").unlink()
    (sme / "02-department-workflow-safety.md").write_text(ledger("Y"))
    out = ms.build()
    assert "0 high-risk rows" in out and "## Open rows (0;" in out
