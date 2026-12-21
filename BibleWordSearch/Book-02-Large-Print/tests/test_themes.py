import re
from pathlib import Path

import pytest

from data.blocklist import BLOCKLIST
from data.themes import THEMES
from tools.kjv import KJV_PATH, book_rank, passage_words, phrase_in
from tools.wordsearch import hidden, substring_conflicts

BRITISH = re.compile(r"(?:HONOUR|COLOUR|ARMOUR|SAVIOUR|NEIGHBOUR|FAVOUR|LABOUR|SCEPTRE|SEPULCHRE)", re.I)
REFERENCE = re.compile(r"^(?:[1-3] )?[A-Z][a-z]+(?: (?:of )?[A-Z][a-z]+)* \d+(?:–\d+)?$")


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


def test_themes_run_in_bible_order_old_testament_first():
    ranks = [book_rank(t.reference) for t in THEMES]
    assert ranks == sorted(ranks), [t.title for t, r, n in zip(THEMES, ranks, ranks[1:]) if r > n]
    nt_start = next(i for i, r in enumerate(ranks) if r >= book_rank("Matthew 1"))
    assert 50 <= nt_start <= 60


# ---------------------------------------------------------------- every word is in the KJV passage
def test_kjv_text_is_present():
    assert KJV_PATH.exists(), f"public-domain KJV text missing: {KJV_PATH}"


@pytest.mark.parametrize("t", THEMES, ids=lambda t: t.title)
def test_every_word_appears_in_the_kjv_passage(t):
    text = passage_words(t.reference)
    missing = [w for w in t.words if not phrase_in(w, text)]
    assert missing == [], f"{t.reference}: {missing}"


# ---------------------------------------------------------------- Volume 2 is new, not a reshuffle of Volume 1
def _volume1_themes():
    import importlib.util
    path = Path(__file__).resolve().parents[2] / "Book-01-Large-Print" / "data" / "themes.py"
    spec = importlib.util.spec_from_file_location("bible_vol1_themes", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.THEMES


VOL1 = _volume1_themes()
MAX_SHARED_WITH_VOL1 = 5        # Bible names recur (DAVID, JESUS); a list may never be a near-copy
MIN_NEW_WORD_SHARE = 0.60


def test_no_title_or_passage_repeats_volume_1():
    assert [t.title for t in THEMES if t.title.lower() in {v.title.lower() for v in VOL1}] == []
    assert [t.reference for t in THEMES if t.reference in {v.reference for v in VOL1}] == []


def test_no_word_list_is_a_near_copy_of_a_volume_1_list():
    old = [(v.title, {hidden(w) for w in v.words}) for v in VOL1]
    heavy = [(t.title, o, len(s & so)) for t in THEMES for s in [{hidden(w) for w in t.words}]
             for o, so in old if len(s & so) > MAX_SHARED_WITH_VOL1]
    assert heavy == []


def test_most_words_are_new_to_the_series():
    vol1 = {hidden(w) for v in VOL1 for w in v.words}
    vol2 = {hidden(w) for t in THEMES for w in t.words}
    assert len(vol2 - vol1) / len(vol2) >= MIN_NEW_WORD_SHARE


def test_blocklist_is_uppercase_and_big_enough():
    assert len(BLOCKLIST) >= 40
    assert all(w.isalpha() and w.isupper() and len(w) >= 3 for w in BLOCKLIST)
