import generate_book as gb


def test_running_header_is_this_books_title():
    css = gb.css_text()
    assert f'content: "{gb.TITLE}"' in css
    assert "High-Protein" not in css and "{{" not in css


def test_interior_palette_is_grayscale():
    import re
    for hexcode in re.findall(r"#([0-9a-fA-F]{6})\b", gb.css_text()):
        r, g, b = (int(hexcode[i:i + 2], 16) for i in (0, 2, 4))
        assert r == g == b, f"#{hexcode} is not gray"


KDP_TITLE_MAX = 200   # KDP: title + subtitle combined


def test_title_and_subtitle_fit_kdp_limit():
    assert len(gb.TITLE) + len(gb.SUBTITLE) <= KDP_TITLE_MAX
