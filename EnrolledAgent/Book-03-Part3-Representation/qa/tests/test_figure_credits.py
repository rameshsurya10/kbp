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

import pytest  # noqa: E402

# The live-manuscript tests below need manuscript/99-back-matter.md (its
# FIGURE-CREDITS block) and the figures placed in the chapters. EA3-2026
# SCAFFOLD (2026-11-24): no figure is drawn or placed yet, so the three live
# tests SKIP while the manuscript references zero figures. Delete this skip when
# F1-F6 are placed (PLAN.md section 6 step 5); from then a missing block FAILS.
NO_FIGURES_YET = pytest.mark.skipif(not bfc.figures_in_book_order(),
                                    reason="EA3-2026 scaffold: no figures placed yet (PLAN.md section 5)")


@NO_FIGURES_YET
def test_back_matter_has_credits_block_and_figures():
    assert bfc.BACK.is_file()
    text = bfc.BACK.read_text(encoding="utf-8")
    assert bfc.BEGIN in text and bfc.END in text
    assert bfc.figures_in_book_order()


@NO_FIGURES_YET
def test_block_is_current():
    r = subprocess.run([sys.executable, str(TOOL), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


@NO_FIGURES_YET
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
