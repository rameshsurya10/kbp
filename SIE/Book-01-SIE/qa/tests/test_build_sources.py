"""tools/build_sources.py: SIE primary-source groups; a secondary/vendor URL
cited in a VERIFY tag stops the build (plan "Accuracy")."""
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
    index(book, [{"file": "finra_3220.txt", "title": "FINRA Rule 3220", "url": "https://www.finra.org/r/3220"},
                 {"file": "ecfr_240_15c6_1.txt", "title": "17 CFR 240.15c6-1", "url": "https://www.ecfr.gov/x"},
                 {"file": "finra_2210.txt", "title": "FINRA Rule 2210", "url": "https://www.finra.org/r/2210"}])
    (book / "manuscript" / "12-x.md").write_text("T+1 [VERIFY: ecfr_240_15c6_1] and $300 [VERIFY: finra_3220].")
    block = bs.build_block()
    assert "#### FINRA rules, notices and guidance" in block
    assert "#### SEC rules and federal regulations" in block
    assert "2210" not in block                       # never cited, so never printed


def test_secondary_source_refused(book):
    index(book, [{"file": "wiki_bond.txt", "title": "Bond", "url": "https://en.wikipedia.org/wiki/Bond"}])
    (book / "manuscript" / "06-x.md").write_text("A bond [VERIFY: wiki_bond].")
    with pytest.raises(SystemExit):
        bs.build_block()
