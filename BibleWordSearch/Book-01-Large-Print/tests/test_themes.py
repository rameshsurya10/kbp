import re

import pytest

from data.blocklist import BLOCKLIST
from data.themes import THEMES
from tools.wordsearch import hidden, substring_conflicts

BRITISH = re.compile(r"(?:HONOUR|COLOUR|ARMOUR|SAVIOUR|NEIGHBOUR|FAVOUR|LABOUR|SCEPTRE|SEPULCHRE)", re.I)
REFERENCE = re.compile(r"^(?:[1-3] )?[A-Z][a-z]+(?: [A-Z][a-z]+)* \d+(?:–\d+)?$")


def test_one_hundred_unique_themes():
    assert len(THEMES) == 100
    assert len({t.title for t in THEMES}) == 100


@pytest.mark.parametrize("t", THEMES, ids=lambda t: t.title)
def test_theme_word_list_rules(t):
    assert 14 <= len(t.words) <= 18
    assert REFERENCE.match(t.reference), t.reference
    hid = [hidden(w) for w in t.words]
    assert len(set(hid)) == len(hid)
    for w, h in zip(t.words, hid):
        assert w == w.upper() and re.fullmatch(r"[A-Z]+(?: [A-Z]+)*", w), w
        assert 3 <= len(h) <= 12, w
        assert h not in BLOCKLIST
    assert substring_conflicts(hid) == []


def test_no_british_spellings_anywhere():
    for t in THEMES:
        assert not BRITISH.search(t.title + " " + " ".join(t.words)), t.title


def test_old_and_new_testament_split():
    nt_start = next(i for i, t in enumerate(THEMES) if t.reference.startswith(("Luke 1", "Matthew")))
    assert 52 <= nt_start <= 58


def test_blocklist_is_uppercase_and_big_enough():
    assert len(BLOCKLIST) >= 40
    assert all(w.isalpha() and w.isupper() and len(w) >= 3 for w in BLOCKLIST)
