import os
import shutil
import subprocess
import time
from pathlib import Path

import pytest
from PIL import Image

import generate_book as gb

HERE = Path(__file__).parent
FIX = HERE / "fixtures" / "mini.yaml"


def _png(path: Path, w: int, h: int):
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (w, h), (240, 220, 180)).save(path)


@pytest.fixture()
def book(tmp_path):
    """A throwaway book dir: fixture recipes + the one jar-meal image it needs."""
    (tmp_path / "recipes").mkdir()
    shutil.copy(FIX, tmp_path / "recipes" / "mini.yaml")
    _png(tmp_path / "art" / "raw" / "jm-chicken-corn-soup.png", 2400, 1600)
    return tmp_path


ORDER = ["33-baking-mixes.md", "35-soup-bases.md", "39-jar-meals.md"]


def test_pdf_page_size(book):
    pdf = gb.build(book, formats={"pdf"}, order=ORDER)["pdf"]
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    assert "612 x 792 pts" in info


def test_html_rebuilt_every_time(book):
    gb.build(book, formats={"pdf"}, order=ORDER)
    start = time.time()
    time.sleep(0.05)
    out = gb.build(book, formats={"pdf"}, order=ORDER)
    assert out["html"].stat().st_mtime > start


def test_override_dir_used(book, monkeypatch, tmp_path_factory):
    alt = tmp_path_factory.mktemp("alt")
    (alt / "33-baking-mixes.md").write_text("# OVERRIDE MARKER\n", encoding="utf-8")
    monkeypatch.setenv("MANUSCRIPT_DIR_OVERRIDE", str(alt))
    out = gb.build(book, formats={"html"}, order=["33-baking-mixes.md"], run_tools=False)
    assert "OVERRIDE MARKER" in out["html"].read_text(encoding="utf-8")


def test_missing_chapter_is_an_error(book):
    with pytest.raises(gb.BuildError, match="no-such-chapter"):
        gb.build(book, formats={"html"}, order=["no-such-chapter.md"])


def test_image_dpi_check_flags_missing_and_low_res(book):
    _png(book / "art" / "raw" / "small.png", 900, 600)
    html = book / "t.html"
    html.write_text('<img src="art/raw/small.png" style="width:100%"><img src="art/raw/nope.png">'
                    '<img src="art/raw/jm-chicken-corn-soup.png" style="width:100%">', encoding="utf-8")
    problems = gb.image_dpi_check(html)
    assert len(problems) == 2
    assert any("small.png" in p and "dpi" in p.lower() for p in problems)
    assert any("nope.png" in p and "missing" in p.lower() for p in problems)


def test_missing_jar_meal_image_fails_build(book):
    (book / "art" / "raw" / "jm-chicken-corn-soup.png").unlink()
    with pytest.raises(gb.BuildError, match="jm-chicken-corn-soup.png"):
        gb.build(book, formats={"pdf"}, order=ORDER)


def test_prose_chapters_copied_into_manuscript(book):
    (book / "prose").mkdir()
    (book / "prose" / "01-plain-pantry-way.md").write_text("# The Plain Pantry Way\n\nPROSE MARKER\n", encoding="utf-8")
    out = gb.build(book, formats={"html"}, order=["01-plain-pantry-way.md", "33-baking-mixes.md"])
    assert "PROSE MARKER" in out["html"].read_text(encoding="utf-8")


def test_relative_book_dir_works(book, monkeypatch):
    monkeypatch.chdir(book.parent)
    out = gb.build(Path(book.name), formats={"html"}, order=["33-baking-mixes.md"])
    assert out["html"].exists()


def _img_html(src: str, pct: int = 100) -> str:
    return f'<p><img src="{src}" style="width:{pct}%" /></p>'


def test_print_art_upscales_to_300dpi_jpeg(tmp_path):
    _png(tmp_path / "art" / "raw" / "a.png", 1536, 1024)
    html = gb.print_art(_img_html("art/raw/a.png"), tmp_path)
    assert 'src="output/print-art/a.jpg"' in html
    with Image.open(tmp_path / "output" / "print-art" / "a.jpg") as im:
        assert im.format == "JPEG"
        assert im.width / gb.TEXT_WIDTH_IN >= gb.MIN_DPI      # 1536 px alone is only 212 DPI


def test_print_art_never_upscales_more_than_2x(tmp_path):
    # 500 px at full width needs 4.35x: refuse to hide that — leave it under 300 DPI so the check fails
    _png(tmp_path / "art" / "raw" / "tiny.png", 500, 300)
    gb.print_art(_img_html("art/raw/tiny.png"), tmp_path)
    with Image.open(tmp_path / "output" / "print-art" / "tiny.jpg") as im:
        assert im.width == 1000


def test_print_art_leaves_svg_alone(tmp_path):
    html = _img_html("figures/jars/x.svg")
    assert gb.print_art(html, tmp_path) == html
