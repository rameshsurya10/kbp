"""Tests for tools/build_figure_credits.py (the back-matter credits page)."""
import importlib.util
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
TOOL = ROOT / "tools" / "build_figure_credits.py"
spec = importlib.util.spec_from_file_location("bfc", TOOL)
bfc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bfc)

import pytest

# The live-manuscript tests below need manuscript/99-back-matter.md (its
# FIGURE-CREDITS block) and figures referenced in the chapters. Neither exists
# at the SIE scaffold (Task 1), so they are SKIPPED explicitly and must be
# re-enabled (the skip marker deleted) in Task 20, when the back matter is
# written. A missing back matter must then FAIL, not skip.
# EPA608 figures task (2026-11-12): figures f01-f08 are drawn and placed and the
# back matter carries the FIGURE-CREDITS block, so the live tests run again. A
# missing back matter or credits block must FAIL, not skip.
LIVE = lambda f: f  # noqa: E731


@LIVE
def test_back_matter_has_credits_block_and_figures():
    assert bfc.BACK.is_file()
    text = bfc.BACK.read_text(encoding="utf-8")
    assert bfc.BEGIN in text and bfc.END in text
    assert bfc.figures_in_book_order()


@LIVE
def test_block_is_current():
    r = subprocess.run([sys.executable, str(TOOL), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


@LIVE
def test_every_book_figure_listed_once_as_original():
    block = bfc.build_block()
    figs = bfc.figures_in_book_order()
    rows = [l for l in block.splitlines() if l.startswith("| ") and "Figure |" not in l]
    assert len(rows) == len(figs) > 0
    assert all("Original illustration by the author" in r for r in rows)


def test_us_spelling(tmp_path, monkeypatch):
    src = tmp_path / "SOURCES.md"
    src.write_text("| file | book | figure number | url | license | modified |\n|---|---|---|---|---|---|\n")
    monkeypatch.setattr(bfc, "SOURCES", src)
    monkeypatch.setattr(bfc, "MANUSCRIPT", tmp_path)
    assert not re.search(r"lic" + r"ence", bfc.build_block(), re.I)   # UK spelling must not appear


def test_only_original_sources_accepted(tmp_path, monkeypatch):
    p = tmp_path / "SOURCES.md"
    p.write_text("| file | book | figure number | url | license | modified |\n|---|---|---|---|---|---|\n"
                 "| a.png | Some Stock Library | x | u | CC BY 4.0 | yes (labels) |\n"
                 "| b.svg | original | x | n/a | author | no |\n")
    monkeypatch.setattr(bfc, "SOURCES", p)
    rows = bfc.read_sources()
    assert bfc.source_text(rows["b.svg"]) == "Original illustration by the author"
    with pytest.raises(ValueError):
        bfc.source_text(rows["a.png"])
