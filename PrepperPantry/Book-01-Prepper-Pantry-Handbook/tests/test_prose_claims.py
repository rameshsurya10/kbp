"""Prose guards: no banned claim words, and every long quotation is word-for-word in a saved source."""
import re
from pathlib import Path

from qa.claims import check_claims

BOOK = Path(__file__).resolve().parent.parent
PROSE = sorted((BOOK / "prose").glob("*.md"))
SOURCES = BOOK / "research" / "sources"
MIN_QUOTE = 40  # shorter quoted spans are labels/terms, not citations


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("’", "'").replace("“", '"').replace("”", '"')).strip()


def _corpus() -> str:
    return " ".join(_norm(p.read_text(encoding="utf-8")) for p in SOURCES.glob("*.txt")).lower()


def _quotes(text: str) -> list[str]:
    return re.findall(r'"([^"]+)"', _norm(text))


def _sourced(q: str, corpus: str) -> bool:
    return q.rstrip(".,;:!").lower() in corpus


def test_prose_has_no_banned_claims():
    """Our own words only: a verified agency quote may say 'best' (e.g. FSIS on temperature)."""
    corpus, probs = _corpus(), []
    for f in PROSE:
        text = _norm(f.read_text(encoding="utf-8"))
        for q in _quotes(text):
            if _sourced(q, corpus):
                text = text.replace(f'"{q}"', '""')
        probs += check_claims(text, f.name)
    assert probs == []


def test_every_long_quote_in_prose_is_in_a_source():
    corpus, missing = _corpus(), []
    for f in PROSE:
        for q in _quotes(f.read_text(encoding="utf-8")):
            if len(q) >= MIN_QUOTE and not _sourced(q, corpus):
                missing.append(f"{f.name}: {q[:80]}")
    assert missing == []
