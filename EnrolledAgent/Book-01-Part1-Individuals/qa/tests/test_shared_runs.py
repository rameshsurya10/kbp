"""qa/shared_runs.py reads a refcache of .txt files (recursively, incl.
_reference_only/) as well as a manuscript dir of .md files (SIE Task 2: the
plan runs shared_runs 7 against PSI RE AND the refcache)."""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "shared_runs.py"
RUN = "a member firm must keep the customer's written complaint on file for a set period"


def go(*args):
    r = subprocess.run([sys.executable, str(TOOL), *map(str, args)], capture_output=True, text=True)
    return r


def test_txt_refcache_is_read_recursively(tmp_path):
    ref = tmp_path / "refcache" / "_reference_only"
    ref.mkdir(parents=True)
    (ref / "outline.txt").write_text("https://x\tfetched 2026-10-13\n" + RUN + " under the rule.\n")
    mine = tmp_path / "14-aml-records-privacy.md"
    mine.write_text("Note that " + RUN + " in this chapter.\n")
    r = go(7, mine, tmp_path / "refcache")
    assert r.returncode == 0 and "1 runs >= 7" in r.stdout and "outline.txt" in r.stdout, r.stdout + r.stderr


def test_md_dir_still_works(tmp_path):
    ref = tmp_path / "psi"
    ref.mkdir()
    (ref / "06-agency.md").write_text(RUN + ".\n")
    mine = tmp_path / "x.md"
    mine.write_text(RUN + ".\n")
    r = go(7, mine, ref)
    assert "1 runs >= 7" in r.stdout, r.stdout + r.stderr


def test_empty_reference_dir_refuses(tmp_path):
    (tmp_path / "empty").mkdir()
    mine = tmp_path / "x.md"
    mine.write_text(RUN + ".\n")
    r = go(7, mine, tmp_path / "empty")
    assert r.returncode != 0 and "refusing" in (r.stdout + r.stderr)
