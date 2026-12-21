import re
from itertools import combinations

import pytest

from data.banned import BANNED
from data.blocklist import BLOCKLIST
from data.themes import SECTIONS, THEMES
from tools.wordsearch import hidden, substring_conflicts

# British spellings and British-only words that must never reach a US-market book.
BRITISH = re.compile(
    r"(?:COLOUR|FAVOUR|HONOUR|NEIGHBOUR|HARBOUR|FLAVOUR|LABOUR|HUMOUR|ARMOUR|PARLOUR|ODOUR|RUMOUR|VAPOUR|"
    r"CENTRE|THEATRE|METRE|LITRE|FIBRE|JEWELLERY|TYRE|PYJAMAS|ALUMINIUM|AEROPLANE|CHEQUE|KERB|PLOUGH|MOULD|"
    r"GREY|CATALOGUE|DIALOGUE|OMELETTE|COSY|MITRE|SABRE|SCEPTRE|STOREY|TRAVELLER|JEWELLER|WOOLLEN|"
    r"LORRY|PETROL|NAPPY|CRISPS|ROUNDABOUT|CAR PARK|POSTCODE|FORTNIGHT|HOLIDAYMAKER)", re.I)
MAX_SHARED_WORDS = 3          # two themes may share a few words, never a near-copy of the list
DESCRIPTION_MAX = 52          # one 16pt italic line across the text block


def test_one_hundred_unique_themes():
    assert len(THEMES) == 100
    assert len({t.title for t in THEMES}) == 100
    assert len({t.title.lower() for t in THEMES}) == 100


def test_ten_sections_of_ten_in_book_order():
    assert len(SECTIONS) == 10
    assert len({name for name, _ in SECTIONS}) == 10
    flat = [t for _, themes in SECTIONS for t in themes]
    assert tuple(flat) == THEMES
    for name, themes in SECTIONS:
        assert len(themes) == 10, name
        assert all(t.section == name for t in themes)


def test_sections_do_not_straddle_the_part_break():
    """Part 1 is themes 0-49, Part 2 is 50-99: each section sits wholly inside one part."""
    for name, _ in SECTIONS:
        idx = [i for i, t in enumerate(THEMES) if t.section == name]
        assert (max(idx) < 50) or (min(idx) >= 50), name


@pytest.mark.parametrize("t", THEMES, ids=lambda t: t.title)
def test_theme_word_list_rules(t):
    assert 14 <= len(t.words) <= 18
    hid = [hidden(w) for w in t.words]
    assert len(set(hid)) == len(hid)
    for w, h in zip(t.words, hid):
        assert w == w.upper() and re.fullmatch(r"[A-Z]+(?: [A-Z]+)*", w), w
        assert 3 <= len(h) <= 12, w
        assert h not in BLOCKLIST
    assert substring_conflicts(hid) == []


@pytest.mark.parametrize("t", THEMES, ids=lambda t: t.title)
def test_theme_has_a_short_one_line_description(t):
    assert t.description and len(t.description) <= DESCRIPTION_MAX, t.description
    assert t.description[0].isupper() and not t.description.endswith((".", "!", "?"))
    assert not re.search(r"TODO|VERIFY|TBD|PLACEHOLDER|XXX", t.description, re.I)


def test_no_word_longer_than_twelve_letters():
    too_long = [w for t in THEMES for w in t.words if len(hidden(w)) > 12]
    assert too_long == []


def test_no_british_spellings_anywhere():
    for t in THEMES:
        text = " ".join([t.title, t.description, t.section, *t.words])
        assert not BRITISH.search(text), (t.title, BRITISH.search(text).group())


def test_no_brand_trademark_person_or_sensitive_word_appears():
    """Brands, trademarks, real people, religion, politics, medicine: none in any word, title or description."""
    hits = []
    for t in THEMES:
        for w in t.words:
            h = hidden(w)
            hits += [(t.title, w, b) for b in BANNED if h == b or (len(b) >= 6 and b in h)]
        prose = re.sub(r"[^A-Z]+", " ", f"{t.title} {t.description} {t.section}".upper()).split()
        squashed = "".join(prose)
        hits += [(t.title, "title/description", b) for b in BANNED if b in prose or (len(b) >= 6 and b in squashed)]
    assert hits == []


def test_banned_list_covers_the_obvious_trademarks():
    for b in ("COCACOLA", "LEGO", "MONOPOLY", "SCRABBLE", "BARBIE", "ELVIS", "FRISBEE", "VELCRO", "POPSICLE"):
        assert b in BANNED
    assert all(b.isalpha() and b.isupper() for b in BANNED)


def test_no_near_duplicate_word_lists():
    sets = [(t.title, {hidden(w) for w in t.words}) for t in THEMES]
    heavy = [(a, b, len(sa & sb)) for (a, sa), (b, sb) in combinations(sets, 2) if len(sa & sb) > MAX_SHARED_WORDS]
    assert heavy == []


def test_blocklist_is_uppercase_and_big_enough():
    assert len(BLOCKLIST) >= 40
    assert all(w.isalpha() and w.isupper() and len(w) >= 3 for w in BLOCKLIST)


# ---------------------------------------------------------------- Volume 2 must be new, not a reshuffle of Volume 1
def _volume1_themes():
    import importlib.util
    from pathlib import Path
    path = Path(__file__).resolve().parents[2] / "Book-01-Large-Print" / "data" / "themes.py"
    spec = importlib.util.spec_from_file_location("vol1_themes", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.THEMES


VOL1 = _volume1_themes()
MAX_SHARED_WITH_VOL1 = 4      # a few common words may recur; a list may never be a near-copy


def test_no_title_or_section_repeats_volume_1():
    vol1_titles = {t.title.lower() for t in VOL1}
    vol1_sections = {t.section.lower() for t in VOL1}
    assert [t.title for t in THEMES if t.title.lower() in vol1_titles] == []
    assert sorted({t.section for t in THEMES if t.section.lower() in vol1_sections}) == []


def test_no_word_list_is_a_near_copy_of_a_volume_1_list():
    old = [(t.title, {hidden(w) for w in t.words}) for t in VOL1]
    heavy = [(t.title, o, len(s & so)) for t in THEMES for s in [{hidden(w) for w in t.words}]
             for o, so in old if len(s & so) > MAX_SHARED_WITH_VOL1]
    assert heavy == []


def test_most_words_are_new_to_the_series():
    vol1_words = {hidden(w) for t in VOL1 for w in t.words}
    vol2_words = {hidden(w) for t in THEMES for w in t.words}
    assert len(vol2_words - vol1_words) / len(vol2_words) >= 0.75
