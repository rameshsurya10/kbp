"""Tests for qa/brand_domain_check.py (Task 14 fix I1)."""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "brand_domain_check.py"


def run(tmp_path, text):
    p = tmp_path / "99-x.md"
    p.write_text(text)
    return subprocess.run([sys.executable, str(TOOL), str(p)], capture_output=True, text=True)


def test_brand_domain_in_url_fails(tmp_path):
    r = run(tmp_path, "- A poster. <https://www.biomerieux.com/x/bact-alert/y.pdf>\n")
    assert r.returncode == 1 and "BRAND" in r.stdout


def test_case_insensitive_and_bd_domain(tmp_path):
    assert run(tmp_path, "see https://www.BD.com/en-us\n").returncode == 1
    assert run(tmp_path, "https://www.gbo.com/flyer.pdf\n").returncode == 1


def test_generic_text_passes(tmp_path):
    r = run(tmp_path, "Blood cultures look for bacteria. A tube manufacturer's flyer.\n")
    assert r.returncode == 0, r.stdout


def test_html_comment_ignored(tmp_path):
    assert run(tmp_path, "<!-- source: gbo.com flyer -->\nplain text\n").returncode == 0
