import generate_book as gb
from data.blocklist import BLOCKLIST
from tools.wordsearch import hidden, verify


def test_config_matches_spec():
    assert gb.AUTHOR and gb.YEAR == 2027 and gb.LIST_PRICE == 19.99
    assert gb.TITLE == "Large Print Bible Word Search for Adults, Volume 2"
    assert gb.SUBTITLE == ("100 New KJV Puzzles from Genesis to Revelation, "
                           "with Easy-to-Read Grids and Full Answers")
    assert gb.NAME == "BibleWS-Book2"
    assert gb.SEED not in (20270101, 20270315, 20270419)   # not the grids of any earlier word search book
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
    assert res["pdf"].stat().st_size > 10_000


def test_every_text_size_meets_kdp_large_print():
    """The title says Large Print; KDP's large-print bar is 16pt, so no text in the book may be smaller."""
    import re as _re

    import generate_book as gb
    sizes = [float(s) for s in _re.findall(r"font(?:-size)?:\s*(?:[\d.]+pt/)?([\d.]+)pt", gb.CSS)]
    sizes += [gb.GRID_FONT, gb.WORD_FONT, gb.TITLE_FONT, gb.ANSWER_FONT]
    assert sizes and min(sizes) >= 16, sorted(set(sizes))


def test_part_blurbs_name_the_books_each_part_really_covers():
    from tools.kjv import parse_reference
    for spec in gb.PARTS.values():
        first = parse_reference(gb.THEMES[spec.first].reference)[0]
        last = parse_reference(gb.THEMES[spec.last].reference)[0]
        assert spec.blurb.endswith(f"{first} to {last}."), (spec.blurb, first, last)


def test_title_page_sets_the_volume_on_its_own_line():
    html = gb.title_html()
    assert html == ("Large Print Bible Word Search for Adults"
                    "<span class='vol'>Volume 2</span>")
    assert ".vol" in gb.CSS and "display: block" in gb.CSS.split(".vol", 1)[1].split("}", 1)[0]
