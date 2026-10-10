"""The Kindle DOCX must embed every figure, as raster images.

Task 13 found the DOCX shipping with 0 figures: pandoc resolved the
../figures/... paths against the cwd instead of output/. It also found SVGs
going in bare, because there was no rsvg-convert for a PNG fallback. This
builds a tiny fixture (one PNG and one SVG figure) through write_docx and
checks that both land in word/media as PNGs, and that the print contents
page (PDF page numbers) is left out of the reflowable DOCX.
"""
import shutil
import sys
import zipfile
from pathlib import Path

import pytest

BOOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BOOK))
import generate_book as gb  # noqa: E402

SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 60">'
       '<rect x="5" y="5" width="110" height="50" fill="#B03040"/></svg>')
PNG_1PX = bytes.fromhex(
    "89504e470d0a1a0a0000000d4948445200000001000000010806000000"
    "1f15c4890000000d49444154789c6360f8cf00000301010018dd8db00000"
    "000049454e44ae426082")


@pytest.mark.skipif(not (shutil.which("weasyprint") and shutil.which("pdftoppm")),
                    reason="weasyprint/pdftoppm not installed")
def test_docx_embeds_png_and_rasterized_svg(tmp_path, monkeypatch):
    out = tmp_path / "output"
    out.mkdir()
    figs = tmp_path / "figures"
    figs.mkdir()
    (figs / "chart.svg").write_text(SVG)
    (figs / "photo.png").write_bytes(PNG_1PX)
    monkeypatch.setattr(gb, "OUTPUT_DIR", out)
    monkeypatch.setattr(gb, "DOCX_FIG_DIR", out / "docx-figures")

    md = ('<div class="frontmatter">\n\n# Contents\n\n| | |\n|---|---:|\n'
          '| Chapter | 7 |\n\n</div>\n\n'
          "# Chapter\n\n![A chart](../figures/chart.svg)\n\n"
          "![A photo](../figures/photo.png)\n")
    docx = out / "t.docx"
    gb.write_docx(md, gb.find_pandoc(), docx)

    with zipfile.ZipFile(docx) as z:
        media = [n for n in z.namelist() if n.startswith("word/media/")]
        doc = z.read("word/document.xml").decode()
    assert len(media) == 2, media
    assert all(n.endswith(".png") for n in media), media   # no bare SVG
    assert doc.count("<pic:pic") == 2
    assert ">Contents<" not in doc          # print page-number TOC is dropped
