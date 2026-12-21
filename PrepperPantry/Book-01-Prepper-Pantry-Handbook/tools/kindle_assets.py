"""Kindle-only image handling (spec §3 Kindle row): pandoc's DOCX writer cannot embed
SVG here (no rsvg), and full-size print art would inflate the 70%-band delivery fee.

kindle_markdown(md, book_dir) rewrites image references to Kindle copies in output/kindle/:
  figures/jars/<id>.svg → <id>.png   (drawn with weasyprint, rasterized with pdftoppm)
  art/raw/<key>.png, art/diagrams/<key>.png → <key>.jpg  (≤ 1000 px wide, JPEG, ≤ 100 KB)
and drops print page numbers (contents page, glance Page column, index page refs).
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

from PIL import Image

MAX_W = 1000                 # plenty for a phone or Kindle screen
MAX_BYTES = 100 * 1024       # ~$0.15/MB delivery fee on every 70%-band sale
WIDTHS = (MAX_W, 900, 800, 700, 600)
QUALITIES = (85, 78, 70, 62, 55)


def _svg_to_png(svg: Path, png: Path) -> None:
    import weasyprint
    pdf = png.with_suffix(".pdf")
    weasyprint.HTML(string=f'<html><body style="margin:0"><img src="{svg.as_uri()}" style="width:4in"></body></html>'
                    ).write_pdf(str(pdf), stylesheets=[weasyprint.CSS(string="@page{size:4.2in 4.2in;margin:0.1in}")])
    subprocess.run(["pdftoppm", "-r", "220", "-png", "-singlefile", str(pdf), str(png.with_suffix(""))], check=True)
    pdf.unlink()


def _shrink(src: Path, jpg: Path) -> None:
    """Largest width, then highest quality, that fits MAX_BYTES (quality drops before width)."""
    with Image.open(src) as im:
        im = im.convert("RGB")
        for w in WIDTHS:
            sized = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if im.width > w else im
            for q in QUALITIES:
                sized.save(jpg, "JPEG", quality=q, optimize=True)
                if jpg.stat().st_size <= MAX_BYTES:
                    return


def kindle_markdown(md: str, book_dir: Path) -> str:
    book_dir = Path(book_dir)
    out = book_dir / "output" / "kindle"
    out.mkdir(parents=True, exist_ok=True)

    def svg(m):
        src = book_dir / m.group(1)
        dst = out / (Path(m.group(1)).stem + ".png")
        if src.exists():
            _svg_to_png(src, dst)
        return f"](output/kindle/{dst.name})"

    def art(m):
        src = book_dir / m.group(1)
        dst = out / (Path(m.group(1)).stem + ".jpg")
        if src.exists():
            _shrink(src, dst)
        return f"](output/kindle/{dst.name})"

    md = re.sub(r"\]\((figures/jars/[^)]+\.svg)\)", svg, md)
    md = re.sub(r"\]\((art/(?:raw|diagrams)/[^)]+\.png)\)", art, md)
    return _drop_page_numbers(md)


def _section(md: str, title: str) -> re.Match | None:
    """The '# <title>' section up to the next top-level heading."""
    return re.search(rf"^# {re.escape(title)}\b.*?(?=^# |\Z)", md, re.M | re.S)


def _drop_page_numbers(md: str) -> str:
    """Print page numbers mean nothing on a reflowable Kindle (it builds its own contents)."""
    toc = _section(md, "Contents")
    if toc:
        md = md[:toc.start()] + md[toc.end():]
    glance = _section(md, "Recipes at a Glance")
    if glance:
        body = re.sub(r"^(\|.*?)\|[^|\n]*\|[ \t]*$", r"\1|", glance.group(0), flags=re.M)
        md = md[:glance.start()] + body + md[glance.end():]
    index = _section(md, "Index")
    if index:
        body = re.sub(r"^(\s*- .+?), \d+[ \t]*$", r"\1", index.group(0), flags=re.M)
        md = md[:index.start()] + body + md[index.end():]
    return md
