from pathlib import Path

from PIL import Image, ImageDraw

from qa.margins import ink_outside_margins


def _pdf(path: Path, draw_at=None):
    """One 8.5x11 page at 72 dpi; optional black box at (x0, y0, x1, y1) in inches."""
    im = Image.new("RGB", (612, 792), "white")
    if draw_at:
        ImageDraw.Draw(im).rectangle([v * 72 for v in draw_at], fill="black")
    im.save(path, resolution=72)
    return path


def test_clean_page_passes(tmp_path):
    assert ink_outside_margins(_pdf(tmp_path / "ok.pdf", (1, 1, 7, 9))) == []


def test_ink_in_bottom_margin_is_flagged(tmp_path):
    # KDP: nothing within 0.25 in of the bottom trim — this box runs to 0.1 in
    probs = ink_outside_margins(_pdf(tmp_path / "bad.pdf", (1, 10.2, 2.5, 10.9)))
    assert probs and "page 1" in probs[0]


def test_centred_page_number_is_allowed(tmp_path):
    assert ink_outside_margins(_pdf(tmp_path / "folio.pdf", (4.1, 10.5, 4.4, 10.65))) == []


def test_ink_in_inside_margin_is_flagged(tmp_path):
    # page 1 is a right-hand page: its inside (spine) edge is the LEFT; KDP wants 0.5 in there at 241 pp
    assert ink_outside_margins(_pdf(tmp_path / "gutter.pdf", (0.3, 3, 1, 4)))
