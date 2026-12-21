import json

import pytest

from tools import kjv


@pytest.fixture
def tiny_bible(tmp_path):
    """A 66-book file in the same shape as the real one: list of books, each with chapters of verse strings."""
    books = [{"abbrev": f"b{i}", "chapters": [["filler"]]} for i in range(66)]
    books[0]["chapters"] = [["In the beginning God created the heaven and the earth."],
                            ["And they sewed fig leaves together, and made themselves {aprons}."],
                            ["The LORD'S burnt-offering upon the altar at Beth-el, in the days of C\u00e6sar.",
                             "Raiment of camel's hair; great hail stones. There are a few.",
                             "Called THE LORD. \u2026: Heb. Jehovah-shammah",
                             "God said, Let there be light."]]
    books[18]["chapters"] = [["Blessed is the man."]] * 18 + [["The LORD is my rock."]]
    path = tmp_path / "kjv.json"
    path.write_text("﻿" + json.dumps(books), encoding="utf-8")      # the real file starts with a BOM
    return kjv.load(path)


def test_parse_reference_handles_numbered_books_ranges_and_psalm():
    assert kjv.parse_reference("Genesis 2–3") == ("Genesis", 2, 3)
    assert kjv.parse_reference("1 Samuel 17") == ("1 Samuel", 17, 17)
    assert kjv.parse_reference("Psalm 19") == ("Psalms", 19, 19)
    assert kjv.parse_reference("Song of Solomon 2") == ("Song of Solomon", 2, 2)
    with pytest.raises(ValueError):
        kjv.parse_reference("Hezekiah 3")


def test_book_rank_follows_canon_and_treats_the_gospels_as_one_story():
    assert kjv.book_rank("Genesis 50") < kjv.book_rank("Exodus 1") < kjv.book_rank("Malachi 3")
    assert kjv.book_rank("Malachi 3") < kjv.book_rank("Matthew 1") < kjv.book_rank("Acts 1")
    assert kjv.book_rank("John 2") == kjv.book_rank("Matthew 5") == kjv.book_rank("Luke 1")


def test_passage_words_spans_the_chapter_range_and_strips_marks(tiny_bible):
    words = kjv.passage_words("Genesis 2–3", tiny_bible)
    assert "FIG" in words and "APRONS" in words and "LORD" in words and "CAMEL" in words
    assert "BEGINNING" not in words                                    # chapter 1 is outside the range
    assert [w for w in kjv.passage_words("Psalm 19", tiny_bible) if w != kjv.BREAK][-1] == "ROCK"


def test_phrase_in_needs_every_word_in_order_and_whole(tiny_bible):
    text = kjv.passage_words("Genesis 2–3", tiny_bible)
    assert kjv.phrase_in("FIG LEAVES", text)
    assert kjv.phrase_in("BURNT OFFERING", text)                       # hyphenated in the KJV
    assert not kjv.phrase_in("LEAVES FIG", text)
    assert not kjv.phrase_in("APRON", text)                            # no partial-word matches
    assert not kjv.phrase_in("ALTARS", text)


def test_a_reference_past_the_last_chapter_is_an_error(tiny_bible):
    with pytest.raises(ValueError):
        kjv.passage_words("Genesis 9", tiny_bible)


def test_old_spellings_match_the_names_as_printed(tiny_bible):
    """The KJV hyphenates many names (Beth-el) and uses the ae ligature (Caesar)."""
    text = kjv.passage_words("Genesis 3", tiny_bible)
    for word in ("BETHEL", "CAESAR", "CAMEL", "HAIL STONES", "BURNT OFFERING"):
        assert kjv.phrase_in(word, text), word


def test_no_false_passes(tiny_bible):
    """Each of these would put a word in a puzzle that the chapter does not contain."""
    text = kjv.passage_words("Genesis 3", tiny_bible)
    assert not kjv.phrase_in("HAILSTONES", text)          # two printed words never fuse into one
    assert not kjv.phrase_in("AREA", text)                # 'are a'
    assert not kjv.phrase_in("LORD GOD", text)            # across the end of a verse
    assert not kjv.phrase_in("HAIR GREAT", text)          # across a semicolon
    assert not kjv.phrase_in("BETH", text)                # half of a hyphenated name
    assert not kjv.phrase_in("JEHOVAHSHAMMAH", text)      # only in a translators' margin note
    assert not kjv.phrase_in("HEB", text)
