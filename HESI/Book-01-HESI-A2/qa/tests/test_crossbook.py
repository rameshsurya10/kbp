# qa/tests/test_crossbook.py
import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]

def write(d, name, txt):
    d.mkdir(parents=True, exist_ok=True); (d / name).write_text(textwrap.dedent(txt)); return d / name

ITEM = """
**Q1.** A nurse must give 0.25 g of a drug. The tablets are 125 mg each. How many tablets should be given?

A. 1
B. 2
C. 3
D. 4
### Answer key
**Q1: B** — 0.25 g = 250 mg; 250 / 125 = 2. Wrong paths: A uses 125 mg as the dose; C and D miscount.
"""

def test_crossbook_exact_copy_flagged(tmp_path):
    other = write(tmp_path / "teas", "03-math.md", ITEM).parent
    mine = write(tmp_path / "hesi", "02-math.md", ITEM)
    r = subprocess.run([sys.executable, str(QA / "cross_dupe.py"), str(mine), "--also", str(other)], capture_output=True, text=True)
    assert r.returncode == 1 and "03-math.md" in r.stdout

def test_crossbook_number_swap_flagged(tmp_path):
    other = write(tmp_path / "teas", "03-math.md", ITEM).parent
    swapped = ITEM.replace("0.25 g", "0.5 g").replace("250 mg", "500 mg").replace("250 / 125 = 2", "500 / 125 = 4").replace("Q1: B", "Q1: D")
    mine = write(tmp_path / "hesi", "02-math.md", swapped)
    r = subprocess.run([sys.executable, str(QA / "cross_dupe.py"), str(mine), "--also", str(other)], capture_output=True, text=True)
    assert r.returncode == 1

def test_crossbook_unrelated_passes(tmp_path):
    other = write(tmp_path / "teas", "03-math.md", ITEM).parent
    mine = write(tmp_path / "hesi", "02-math.md", """
    **Q1.** Convert 1430 in military time to standard time.

    A. 1:30 a.m.
    B. 2:30 p.m.
    C. 4:30 p.m.
    D. 2:30 a.m.
    ### Answer key
    **Q1: B** — 1430 - 1200 = 230, so 2:30 p.m. Wrong paths: A misreads the hour; C adds two hours; D keeps a.m.
    """)
    r = subprocess.run([sys.executable, str(QA / "cross_dupe.py"), str(mine), "--also", str(other)], capture_output=True, text=True)
    assert r.returncode == 0

def test_overlap_against_second_corpus(tmp_path):
    ref = write(tmp_path / "teas", "04-x.md", "The left ventricle pumps oxygenated blood through the aorta to every tissue of the body at high pressure.\n").parent
    mine = write(tmp_path / "hesi", "08-ap.md", "The left ventricle pumps oxygenated blood through the aorta to every tissue of the body at high pressure.\n")
    r = subprocess.run([sys.executable, str(QA / "source_overlap.py"), str(mine), "--ref", str(ref)], capture_output=True, text=True)
    assert r.returncode == 1
