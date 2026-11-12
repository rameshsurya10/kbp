"""tools/build_sources.py: EPA608 primary-source groups (regulations, EPA 608 / HFC /
SNAP / ozone pages, OSHA, NIOSH, DOT); a secondary/vendor URL cited in a VERIFY
tag stops the build (CONVENTIONS section 4)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import build_sources as bs  # noqa: E402


@pytest.fixture
def book(tmp_path, monkeypatch):
    m = tmp_path / "manuscript"
    m.mkdir()
    monkeypatch.setattr(bs, "MANUSCRIPT", m)
    monkeypatch.setattr(bs, "INDEX", tmp_path / "index.json")
    return tmp_path


def index(book, rows):
    (book / "index.json").write_text(json.dumps(rows))


def test_cited_rows_grouped(book):
    index(book, [{"file": "cfr40_82_157.txt",
                  "title": "40 CFR 82.157 Appliance maintenance and leak repair (Cornell LII) [honest-UA fetch]",
                  "url": "https://www.law.cornell.edu/cfr/text/40/82.157"},
                 {"file": "epa608_test_topics.txt", "title": "EPA, Section 608 Test Topics",
                  "url": "https://www.epa.gov/section608/test-topics"},
                 {"file": "hfc_err_fact_sheet_leak_repair_2026.txt", "title": "EPA, ER&R rule fact sheet: Leak Repair",
                  "url": "https://www.epa.gov/system/files/x.pdf"},
                 {"file": "snap_refrigerant_safety.txt", "title": "EPA SNAP, Refrigerant Safety",
                  "url": "https://www.epa.gov/snap/refrigerant-safety"}])
    (book / "manuscript" / "09-x.md").write_text(
        "Leak rate [VERIFY: cfr40_82_157 (c)(2)] and topics [VERIFY: epa608_test_topics (Type 2)] "
        "and 15 lb [VERIFY: hfc_err_fact_sheet_leak_repair_2026 (p. 1)].")
    block = bs.build_block()
    assert "#### Federal regulations (Code of Federal Regulations and Federal Register)" in block
    assert "#### Environmental Protection Agency: Section 608" in block
    assert "#### Environmental Protection Agency: HFCs and the AIM Act" in block
    assert ("- 40 CFR 82.157 Appliance maintenance and leak repair (Cornell LII). "
            "<https://www.law.cornell.edu/cfr/text/40/82.157>") in block   # working note stripped
    assert "Refrigerant Safety" not in block          # never cited, so never printed


def test_secondary_source_refused(book):
    index(book, [{"file": "wiki_bond.txt", "title": "Bond", "url": "https://en.wikipedia.org/wiki/Bond"}])
    (book / "manuscript" / "06-x.md").write_text("A bond [VERIFY: wiki_bond].")
    with pytest.raises(SystemExit):
        bs.build_block()
