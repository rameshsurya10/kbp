import re

import generate_book as gb
from data.blocklist import BLOCKLIST
from tools.wordsearch import hidden, verify

FORBIDDEN_TEXT = re.compile(r"\b(?:KJV|King James|Bible|Genesis|Revelation|scripture|verse|chapter|"
                            r"TODO|VERIFY|TBD|placeholder|lorem)\b", re.I)


def test_config_matches_spec():
    assert gb.TITLE == "Large Print Word Search for Adults, Volume 2"
    assert gb.SUBTITLE == "100 New Easy-to-Read Puzzles on Everyday Themes, with Big Letters and Full Answers"
    assert gb.AUTHOR == "Grace Whitfield" and gb.YEAR == 2027 and gb.LIST_PRICE == 19.99
    assert gb.NAME == "WordSearch-Book2"
    assert gb.SEED not in (20270101, 20270315)   # not the Bible book's or Volume 1's grids
    assert (gb.PRINT_FIXED, gb.PRINT_PER_PAGE) == (1.00, 0.017)
    assert gb.GRID_SIZE == 15 and gb.GRID_FONT >= 20 and gb.WORD_FONT >= 16 and gb.TITLE_FONT >= 22


def test_all_100_puzzles_pass_every_gate_and_are_reproducible():
    book = gb.make_puzzles()
    assert len(book) == 100
    for i, (part, theme, p) in enumerate(book):
        assert part == ("Gentle" if i < 50 else "Challenging")
        words = [hidden(w) for w in theme.words]
        assert verify(p, words, gb.PARTS[part].dirs, BLOCKLIST) == []
    again = gb.make_puzzles()
    assert [p.grid for *_, p in book] == [p.grid for *_, p in again]


def test_sample_build_passes_layout_gate(tmp_path, monkeypatch):
    monkeypatch.setattr(gb, "OUT_DIR", tmp_path)
    res = gb.build(sample=2)               # raises BuildError if any puzzle spills off its page
    assert res["pdf"].name == "WordSearch-Book2-Interior.pdf"
    assert res["pdf"].stat().st_size > 10_000


def test_book_text_has_no_bible_wording_or_placeholders():
    book = gb.make_puzzles(sample=1)
    text = re.sub(r"<[^>]+>", " ", gb.front_matter() + gb.how_to_html() + gb.contents_html(book)
                  + "".join(gb.section_page(part, 1, 2) for part in gb.PARTS)
                  + gb.puzzle_html(1, "Gentle", book[0][1], book[0][2]))
    assert not FORBIDDEN_TEXT.search(text), FORBIDDEN_TEXT.search(text).group()


def test_puzzle_page_shows_title_and_description():
    _, theme, p = gb.make_puzzles(sample=1)[0]
    html = gb.puzzle_html(1, "Gentle", theme, p)
    assert theme.title in html and theme.description in html
    assert "Read:" not in html


def test_contents_lists_every_section_under_its_part():
    html = gb.contents_html(gb.make_puzzles(sample=1))
    assert gb.make_puzzles(sample=1)[0][1].section in html


def test_every_text_size_meets_kdp_large_print():
    """The title says Large Print; KDP's large-print bar is 16pt, so no text in the book may be smaller."""
    sizes = [float(s) for s in re.findall(r"font(?:-size)?:\s*(?:[\d.]+pt/)?([\d.]+)pt", gb.CSS)]
    sizes += [gb.GRID_FONT, gb.WORD_FONT, gb.TITLE_FONT, gb.ANSWER_FONT]
    assert sizes and min(sizes) >= 16, sorted(set(sizes))
