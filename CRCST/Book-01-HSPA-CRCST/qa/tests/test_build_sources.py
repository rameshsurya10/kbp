"""tools/build_sources.py: CRCST primary-source groups; a secondary/vendor URL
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
    index(book, [{"file": "cdc_disinfection_sterilization.txt",
                  "title": "CDC, Guideline for Disinfection and Sterilization in Healthcare Facilities [browser fetch]",
                  "url": "https://www.cdc.gov/x"},
                 {"file": "ecfr_29cfr1910_1030.txt", "title": "29 CFR 1910.1030", "url": "https://www.ecfr.gov/x"},
                 {"file": "fda_reprocessing_guidance.txt", "title": "FDA, Reprocessing Medical Devices",
                  "url": "https://www.fda.gov/r"},
                 {"file": "cms_cop_infection_control.txt", "title": "CMS, Infection Control CoP",
                  "url": "https://www.cms.gov/cop"}])
    (book / "manuscript" / "09-x.md").write_text(
        "Steam [VERIFY: cdc_disinfection_sterilization] and gloves [VERIFY: ecfr_29cfr1910_1030] "
        "and IFU [VERIFY: fda_reprocessing_guidance].")
    block = bs.build_block()
    assert "#### Centers for Disease Control and Prevention, HICPAC and NIOSH" in block
    assert "#### Federal regulations (eCFR and Federal Register)" in block
    assert "#### Food and Drug Administration" in block
    assert ("- CDC, Guideline for Disinfection and Sterilization in Healthcare Facilities. "
            "<https://www.cdc.gov/x>") in block   # working note stripped
    assert "CoP" not in block                        # never cited, so never printed


def test_secondary_source_refused(book):
    index(book, [{"file": "wiki_bond.txt", "title": "Bond", "url": "https://en.wikipedia.org/wiki/Bond"}])
    (book / "manuscript" / "06-x.md").write_text("A bond [VERIFY: wiki_bond].")
    with pytest.raises(SystemExit):
        bs.build_block()
