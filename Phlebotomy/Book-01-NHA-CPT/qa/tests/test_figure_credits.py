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

# These two tests run against the live manuscript: manuscript/99-back-matter.md
# (its FIGURE-CREDITS block) and the figures referenced in the chapters. At
# scaffold time (Task 1) neither exists, so they SKIP. Task 14 (back matter +
# figure audit) must DELETE this skip so that a missing back matter or an empty
# figure list fails instead of silently skipping (HESI Task 12 pattern).
_BACK_READY = (bfc.BACK.is_file() and bfc.BEGIN in bfc.BACK.read_text(encoding="utf-8")
               and bool(bfc.figures_in_book_order()))
live = pytest.mark.skipif(not _BACK_READY, reason="no back-matter credits block / no figures yet: re-enable in Task 14")


@live
def test_block_is_current():
    r = subprocess.run([sys.executable, str(TOOL), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_verbatim_servier_sentence():
    assert bfc.SERVIER_SENTENCE in bfc.build_block()


@live
def test_every_book_figure_listed_once_with_matching_source():
    block = bfc.build_block()
    sources = bfc.read_sources()
    figs = bfc.figures_in_book_order()
    rows = [l for l in block.splitlines() if l.startswith("| ") and "Figure |" not in l]
    assert len(rows) == len(figs) > 0
    for (label, name), row in zip(figs, rows):
        src = sources[name]
        if src["book"] == "Servier Medical Art":
            assert "Servier Medical Art, CC BY 4.0" in row
            assert row.rstrip(" |").endswith(", modified") == src["modified"]
        else:
            assert "Original illustration by the author" in row


def test_us_spelling():
    assert not re.search(r"lic" + r"ence", bfc.build_block(), re.I)   # UK spelling must not appear


def test_modified_flag_parsed(tmp_path, monkeypatch):
    p = tmp_path / "SOURCES.md"
    p.write_text("| file | book | figure number | url | license | modified |\n|---|---|---|---|---|---|\n"
                 "| a.png | Servier Medical Art | x | u | CC BY 4.0 | yes (labels) |\n"
                 "| b.svg | original | x | n/a | author | no |\n")
    monkeypatch.setattr(bfc, "SOURCES", p)
    rows = bfc.read_sources()
    assert rows["a.png"]["modified"] is True and rows["b.svg"]["modified"] is False
    assert bfc.source_text(rows["a.png"]).endswith(", modified")
    assert bfc.source_text(rows["b.svg"]) == "Original illustration by the author"
