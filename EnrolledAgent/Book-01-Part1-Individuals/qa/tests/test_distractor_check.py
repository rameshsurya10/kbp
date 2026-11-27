"""distractor_check.py uses this book's rationale label, "Why not the others"."""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "distractor_check.py"


def run(tmp_path, line):
    p = tmp_path / "05-x.md"
    p.write_text("**Q1.** Ratio?\n\nA. 1\nB. 2\nC. 3\nD. 4\n\n### Answer key\n" + line + "\n")
    return subprocess.run([sys.executable, str(TOOL), str(p)], capture_output=True, text=True).returncode


def test_house_label_passes(tmp_path):
    assert run(tmp_path, "**Q1: D** — 9 + 1 = 10 parts. Why not the others: A ...; B ...; C ...") == 0


def test_sibling_label_is_not_accepted(tmp_path):
    assert run(tmp_path, "**Q1: D** — 9 + 1 = 10 parts. Wrong paths: A ...; B ...; C ...") == 1
