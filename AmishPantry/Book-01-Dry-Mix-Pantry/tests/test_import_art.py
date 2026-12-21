from tools.import_art import ART_MAP
from tools.make_art_tracker import items


def test_every_mapped_id_is_a_tracker_id():
    ids = {i["key"] for i in items()}
    assert set(ART_MAP.values()) <= ids, set(ART_MAP.values()) - ids


def test_no_id_mapped_twice():
    assert len(set(ART_MAP.values())) == len(ART_MAP)
