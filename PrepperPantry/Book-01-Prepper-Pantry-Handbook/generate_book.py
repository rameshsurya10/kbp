"""Build The Prepper Pantry Handbook (Plain Pantry Kitchen, Book 3).

    python3 generate_book.py --all      # PDF (KDP paperback interior) + Kindle DOCX
    python3 generate_book.py --pdf      # PDF only (HTML is ALWAYS rebuilt first)
    python3 generate_book.py --docx     # Kindle DOCX only

Every build first re-runs the recipe renderer and back-matter tool, so no
output is ever built from stale chapters (memory: feedback_build_tool_traps).
MANUSCRIPT_DIR_OVERRIDE=<dir> reads chapters from another folder.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
KBP_FONTS = PROJECT_ROOT.parent.parent / "fonts"
TEXT_WIDTH_IN = 8.5 - 0.75 - 0.5            # inside + outside margins (kdp_style.css)
MIN_DPI = 300
NAME = "PrepperPantry-Book1"
TITLE = "The Prepper Pantry Handbook"
SUBTITLE = ("A Step-by-Step Plan to Build a 3-Month to 1-Year Food Supply on a Grocery Budget, "
            "with Shelf-Life Charts, a Simple Rotation System and 100 Recipes from Your Stockpile")
AUTHOR = "Ruth Ann Harlow"
LIST_PRICE = 21.99
PRINT_FIXED, PRINT_PER_PAGE = 1.00, 0.017      # KDP black-and-white, large trim (memory: print cost)

CHAPTER_ORDER = [
    "00-front-matter.md",
    "00b-contents.md",
    "01-start-small.md",
    "02-how-much-to-store.md",
    "03-budget-build-plan.md",
    "04-water.md",
    "05-what-lasts.md",
    "06-containers-and-conditions.md",
    "07-shelf-life-chart.md",
    "08-can-safety.md",
    "09-rotation-system.md",
    "10-worksheets.md",
    "33-breakfast.md",
    "34-soups.md",
    "35-grains.md",
    "36-beans.md",
    "37-canned.md",
    "38-pasta.md",
    "39-breads.md",
    "40-sides.md",
    "90-at-a-glance.md",
    "95-index.md",
    "96-sources.md",
    "99-about.md",
]


class BuildError(Exception):
    pass


def css_text() -> str:
    """Fonts + kdp_style.css, with the running header filled from TITLE (never typed into the CSS)."""
    style = (PROJECT_ROOT / "kdp_style.css").read_text(encoding="utf-8").replace("{{RUNNING_TITLE}}", TITLE)
    return _font_css() + "\n" + style


def find_pandoc() -> str:
    p = shutil.which("pandoc")
    if not p:
        raise BuildError("pandoc not found on PATH")
    return p


def _font_css() -> str:
    faces = [("Playfair Display", "PlayfairDisplay.ttf", "normal"),
             ("Montserrat", "Montserrat.ttf", "normal"), ("Montserrat", "Montserrat-Bold.ttf", "bold")]
    return "\n".join(f'@font-face {{ font-family: "{f}"; font-weight: {w}; src: url("{(KBP_FONTS / fn).as_uri()}"); }}'
                     for f, fn, w in faces if (KBP_FONTS / fn).exists())


def image_dpi_check(html_path: Path, base: Path | None = None) -> list[str]:
    """Every <img> must exist; raster images must reach MIN_DPI at their printed width."""
    from PIL import Image
    base = base or html_path.parent
    problems = []
    for tag in re.findall(r"<img\b[^>]*>", html_path.read_text(encoding="utf-8")):
        src = re.search(r'src="([^"]+)"', tag).group(1)
        path = (base / src) if not src.startswith("/") else Path(src)
        if not path.exists():
            problems.append(f"missing image: {src}")
            continue
        if path.suffix.lower() == ".svg":
            continue
        m = re.search(r"width:\s*([\d.]+)%", tag)
        inches = TEXT_WIDTH_IN * (float(m.group(1)) / 100 if m else 1.0)
        with Image.open(path) as im:
            dpi = im.width / inches
        if dpi < MIN_DPI:
            problems.append(f"{src}: {im.width}px wide = {dpi:.0f} DPI at {inches:.2f} in (needs {MIN_DPI})")
    return problems


MAX_UPSCALE = 2.0      # past 2x a resize only hides a too-small source; let the DPI check fail instead
PRINT_ART_DIR = "output/print-art"
JPEG_QUALITY = 90      # 2x PNGs would be ~9 MB each (~850 MB PDF); JPEG q90 is ~1.6 MB


def print_art(html: str, book_dir: Path) -> str:
    """Point every art/raw/<x>.png at a print copy: JPEG, resized (Lanczos, ≤2x) to reach MIN_DPI.

    art/raw keeps the untouched originals; copies are rebuilt only when the original is newer."""
    from PIL import Image
    book_dir = Path(book_dir)
    out = book_dir / PRINT_ART_DIR
    out.mkdir(parents=True, exist_ok=True)

    def swap(tag_match: re.Match) -> str:
        tag = tag_match.group(0)
        src = re.search(r'src="(art/raw/[^"]+\.png)"', tag)
        if not src:
            return tag
        raw = book_dir / src.group(1)
        if not raw.exists():
            return tag                                     # image_dpi_check reports it as missing
        dst = out / (raw.stem + ".jpg")
        if not dst.exists() or dst.stat().st_mtime < raw.stat().st_mtime:
            m = re.search(r"width:\s*([\d.]+)%", tag)
            need = TEXT_WIDTH_IN * (float(m.group(1)) / 100 if m else 1.0) * MIN_DPI
            with Image.open(raw) as im:
                scale = min(MAX_UPSCALE, max(1.0, need / im.width))
                im = im.convert("RGB")
                if scale > 1.0:
                    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
                im.save(dst, "JPEG", quality=JPEG_QUALITY, optimize=True, dpi=(MIN_DPI, MIN_DPI))
        return tag.replace(src.group(1), f"{PRINT_ART_DIR}/{dst.name}")

    return re.sub(r"<img\b[^>]*>", swap, html)


def _combine(mdir: Path, order: list[str]) -> str:
    parts = []
    missing = [f for f in order if not (mdir / f).exists()]
    if missing:
        raise BuildError(f"missing chapter files in {mdir}: {missing}")
    for f in order:
        parts.append((mdir / f).read_text(encoding="utf-8").strip())
    return "\n\n".join(parts) + "\n"


def build(book_dir: Path = PROJECT_ROOT, formats: set[str] = frozenset({"pdf", "docx"}),
          order: list[str] | None = None, run_tools: bool = True) -> dict[str, Path]:
    book_dir = Path(book_dir).resolve()   # pandoc runs with cwd=output/, so paths must be absolute
    order = order or CHAPTER_ORDER
    if run_tools:
        sys.path.insert(0, str(PROJECT_ROOT))
        from tools import backmatter, render
        render.main(book_dir)
        backmatter.main(book_dir)
        # Hand-written chapters live in prose/ (intros named *-intro.md are pulled in by render).
        # Generated tables are filled in from data at build time, never typed by hand.
        from tools.how_much import table_md
        from tools.nutrition import load_nutrients
        from tools.shelf_chart import chart_md
        from tools.worksheets import sheets_md
        from tools.sources_list import sources_md
        from tools.diagrams import DIAGRAMS, build_all, image_md
        build_all()
        fills = {"{{TITLE}}": TITLE, "{{SUBTITLE}}": SUBTITLE,
                 "{{HOW_MUCH_TABLE}}": table_md(load_nutrients(book_dir / "data" / "nutrients.yaml")),
                 "{{SHELF_CHART}}": chart_md(),
                 "{{WORKSHEETS}}": sheets_md(),
                 "{{SOURCES_LIST}}": sources_md(),
                 **{f"{{{{DIAGRAM_{k.upper()}}}}}": image_md(k) for k in DIAGRAMS}}
        prose = book_dir / "prose"
        if prose.exists():
            for p in prose.glob("*.md"):
                if not p.name.endswith("-intro.md"):
                    text = p.read_text(encoding="utf-8")
                    for k, v in fills.items():
                        text = text.replace(k, v)
                    left = re.findall(r"\{\{[A-Z_]+\}\}", text)
                    if left:
                        raise BuildError(f"{p.name}: unfilled placeholders {left}")
                    (book_dir / "manuscript" / p.name).write_text(text, encoding="utf-8")
    override = os.environ.get("MANUSCRIPT_DIR_OVERRIDE")
    mdir = Path(override) if override else book_dir / "manuscript"
    out = book_dir / "output"
    out.mkdir(exist_ok=True)
    combined = out / f"{NAME}.md"
    combined.write_text(_combine(mdir, order), encoding="utf-8")

    css = out / "kdp_style.css"
    css.write_text(css_text(), encoding="utf-8")
    pandoc = find_pandoc()
    html = out / f"{NAME}.html"
    subprocess.run([pandoc, str(combined), "-f", "markdown", "-t", "html5", "--standalone",
                    "--metadata", "pagetitle=" + TITLE,
                    "--css", css.name, "-o", str(html)], check=True, cwd=out)
    result = {"html": html}
    if "pdf" in formats:
        html.write_text(print_art(html.read_text(encoding="utf-8"), book_dir), encoding="utf-8")
        problems = image_dpi_check(html, base=book_dir)
        if problems:
            raise BuildError("image check failed:\n" + "\n".join(problems))
        import weasyprint
        # Images are relative to the book dir; the stylesheet sits in output/ — inline it.
        page = html.read_text(encoding="utf-8").replace(
            f'<link rel="stylesheet" href="{css.name}" />', f"<style>{css.read_text(encoding='utf-8')}</style>")
        pdf = out / f"{NAME}-interior.pdf"
        weasyprint.HTML(string=page, base_url=str(book_dir) + "/").write_pdf(str(pdf))
        result["pdf"] = pdf
    if "docx" in formats:
        sys.path.insert(0, str(PROJECT_ROOT))
        from tools.kindle_assets import kindle_markdown
        kmd = out / f"{NAME}-kindle.md"
        kmd.write_text(kindle_markdown(combined.read_text(encoding="utf-8"), book_dir), encoding="utf-8")
        docx = out / f"{NAME}-Kindle.docx"
        subprocess.run([pandoc, str(kmd), "-o", str(docx), "--resource-path", str(book_dir),
                        "--toc", "--metadata", "title=" + TITLE], check=True)
        fixer = PROJECT_ROOT.parent.parent / "fix_docx_toc.py"   # pandoc ships an empty TOC field
        if fixer.exists():
            subprocess.run([sys.executable, str(fixer), str(docx)], check=True)
        result["docx"] = docx
    return result


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--pdf", action="store_true")
    g.add_argument("--docx", action="store_true")
    g.add_argument("--all", action="store_true")
    a = ap.parse_args()
    formats = {"pdf"} if a.pdf else {"docx"} if a.docx else {"pdf", "docx"}
    try:
        res = build(formats=formats)
    except BuildError as e:
        print(f"BUILD FAILED: {e}", file=sys.stderr)
        return 1
    for k, v in res.items():
        print(f"  {k}: {v}")
    if "pdf" in res:
        info = subprocess.run(["pdfinfo", str(res["pdf"])], capture_output=True, text=True).stdout
        pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
        cost = PRINT_FIXED + PRINT_PER_PAGE * pages
        print(f"  pages: {pages} · B&W 8.5x11 print ≈ ${cost:.2f} · royalty at ${LIST_PRICE} ≈ ${0.6 * LIST_PRICE - cost:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
