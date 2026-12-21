from pathlib import Path

from PIL import Image

from tools.kindle_assets import kindle_markdown

SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 420" width="440" height="420">'
       '<rect x="10" y="10" width="200" height="300" fill="#f2cf6b"/></svg>')


def test_kindle_markdown_rasterizes_svg_and_shrinks_art(tmp_path):
    (tmp_path / "figures" / "jars").mkdir(parents=True)
    (tmp_path / "figures" / "jars" / "soup-jar.svg").write_text(SVG, encoding="utf-8")
    (tmp_path / "art" / "raw").mkdir(parents=True)
    Image.effect_noise((3072, 2048), 80).convert("RGB").save(tmp_path / "art" / "raw" / "jm-soup.png")
    md = "![](figures/jars/soup-jar.svg){width=100%}\n\n![](art/raw/jm-soup.png){width=100%}\n"
    out = kindle_markdown(md, tmp_path)
    assert "figures/jars/soup-jar.svg" not in out and "art/raw/jm-soup.png" not in out
    pngs = list((tmp_path / "output" / "kindle").glob("soup-jar.png"))
    jpgs = list((tmp_path / "output" / "kindle").glob("jm-soup.jpg"))
    assert pngs and jpgs
    assert jpgs[0].stat().st_size <= 100 * 1024     # halves the 70%-band delivery fee (user, 2026-12-01)
    with Image.open(jpgs[0]) as im:
        assert im.width <= 1000
    assert "output/kindle/soup-jar.png" in out and "output/kindle/jm-soup.jpg" in out
