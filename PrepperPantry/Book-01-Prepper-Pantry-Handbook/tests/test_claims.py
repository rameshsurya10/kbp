"""Every quoted claim must appear word-for-word in its saved source page."""
import re
from pathlib import Path

import yaml

BOOK = Path(__file__).resolve().parent.parent
REG = yaml.safe_load((BOOK / "research" / "CLAIMS.yaml").read_text(encoding="utf-8"))


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("’", "'")).strip()


def test_every_claim_source_is_listed_and_saved():
    for cid, c in REG["claims"].items():
        assert c["source"] in REG["sources"], cid
        assert (BOOK / "research" / "sources" / f"{c['source']}.txt").exists(), cid


def test_every_quote_is_verbatim_in_its_source():
    missing = []
    for cid, c in REG["claims"].items():
        text = _norm((BOOK / "research" / "sources" / f"{c['source']}.txt").read_text(encoding="utf-8"))
        if _norm(c["quote"]) not in text:
            missing.append(cid)
    assert missing == []
