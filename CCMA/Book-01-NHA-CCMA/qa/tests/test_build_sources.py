"""tools/build_sources.py: CCMA primary-source groups; a secondary/vendor URL
cited in a VERIFY tag stops the build (CONVENTIONS section 4)."""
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
    index(book, [{"file": "cdc_standard_precautions.txt",
                  "title": "CDC, Standard Precautions [copied from Phlebotomy Book 1 refcache]",
                  "url": "https://www.cdc.gov/x"},
                 {"file": "ecfr_45cfr164_524.txt", "title": "45 CFR 164.524", "url": "https://www.ecfr.gov/x"},
                 {"file": "medlineplus_pulse.txt", "title": "MedlinePlus, Pulse", "url": "https://medlineplus.gov/p"},
                 {"file": "cms_abn.txt", "title": "CMS, ABN", "url": "https://www.cms.gov/abn"}])
    (book / "manuscript" / "09-x.md").write_text(
        "Gloves [VERIFY: cdc_standard_precautions] and 30 days [VERIFY: ecfr_45cfr164_524] and [VERIFY: medlineplus_pulse].")
    block = bs.build_block()
    assert "#### Centers for Disease Control and Prevention and NIOSH" in block
    assert "#### Federal regulations (eCFR)" in block
    assert "#### National Institutes of Health and National Library of Medicine" in block
    assert "- CDC, Standard Precautions. <https://www.cdc.gov/x>" in block   # working note stripped
    assert "ABN" not in block                        # never cited, so never printed


def test_secondary_source_refused(book):
    index(book, [{"file": "wiki_bond.txt", "title": "Bond", "url": "https://en.wikipedia.org/wiki/Bond"}])
    (book / "manuscript" / "06-x.md").write_text("A bond [VERIFY: wiki_bond].")
    with pytest.raises(SystemExit):
        bs.build_block()
