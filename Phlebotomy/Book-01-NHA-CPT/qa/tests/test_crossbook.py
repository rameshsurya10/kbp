# qa/tests/test_crossbook.py
"""Cross-book gates against the three sibling manuscripts (TEAS, HESI, PTCB).

The first four tests are HESI's, re-pointed (a sibling fixture dir vs a
`phleb` dir). The rest were added for this book (Task 2): --also / --ref given
more than once, the PTCB item formats, and the silent-pass trap (a sibling dir
that parses 0 items must FAIL, never pass by comparing against nothing).
"""
import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]


def write(d, name, txt):
    d.mkdir(parents=True, exist_ok=True); (d / name).write_text(textwrap.dedent(txt)); return d / name


def dupe(*args):
    r = subprocess.run([sys.executable, str(QA / "cross_dupe.py"), *map(str, args)],
                       capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r


ITEM = """
**Q1.** A nurse must give 0.25 g of a drug. The tablets are 125 mg each. How many tablets should be given?

A. 1
B. 2
C. 3
D. 4
### Answer key
**Q1: B** — 0.25 g = 250 mg; 250 / 125 = 2. Wrong paths: A uses 125 mg as the dose; C and D miscount.
"""

OTHER_ITEM = """
**Q1.** Which instrument measures blood pressure in a clinic?

A. Thermometer
B. Sphygmomanometer
C. Stethoscope alone
D. Otoscope
### Answer key
**Q1: B** — A sphygmomanometer measures blood pressure. Wrong paths: A measures temperature; C only listens; D views the ear.
"""

PHLEB_ITEM = """
**Q1.** A phlebotomist sees that a patient's identification band is missing before a routine draw. What should the phlebotomist do first?

A. Draw the sample and label it from the requisition
B. Ask the nurse to attach a band before collecting
C. Collect the sample and add the band afterward
D. Use the room number as the second identifier
### Answer key
**Q1: B** — Identity must be confirmed before collection. Wrong paths: A labels from paper alone; C collects before identifying; D uses a location, not an identifier.
"""


def test_crossbook_exact_copy_flagged(tmp_path):
    other = write(tmp_path / "sibling", "03-math.md", ITEM).parent
    mine = write(tmp_path / "phleb", "02-core-knowledge.md", ITEM)
    r = dupe(mine, "--also", other)
    assert r.returncode == 1 and "03-math.md" in r.stdout


def test_crossbook_number_swap_flagged(tmp_path):
    other = write(tmp_path / "sibling", "03-math.md", ITEM).parent
    swapped = ITEM.replace("0.25 g", "0.5 g").replace("250 mg", "500 mg").replace("250 / 125 = 2", "500 / 125 = 4").replace("Q1: B", "Q1: D")
    mine = write(tmp_path / "phleb", "02-core-knowledge.md", swapped)
    r = dupe(mine, "--also", other)
    assert r.returncode == 1


def test_crossbook_unrelated_passes(tmp_path):
    other = write(tmp_path / "sibling", "03-math.md", ITEM).parent
    mine = write(tmp_path / "phleb", "02-core-knowledge.md", PHLEB_ITEM)
    r = dupe(mine, "--also", other)
    assert r.returncode == 0, r.stdout


def test_overlap_against_second_corpus(tmp_path):
    corpus = write(tmp_path / "refcache", "a.txt", "Unrelated reference text about something else entirely here.\n").parent
    ref = write(tmp_path / "sibling", "04-x.md", "The left ventricle pumps oxygenated blood through the aorta to every tissue of the body at high pressure.\n").parent
    mine = write(tmp_path / "phleb", "02-core.md", "The left ventricle pumps oxygenated blood through the aorta to every tissue of the body at high pressure.\n")
    r = subprocess.run([sys.executable, str(QA / "source_overlap.py"), str(mine), "--corpus", str(corpus), "--ref", str(ref)], capture_output=True, text=True)
    assert r.returncode == 1


# ---- added for the three-sibling gate (Task 2) ---------------------------

def test_also_twice_flags_copy_in_second_dir(tmp_path):
    first = write(tmp_path / "teas", "03-math.md", OTHER_ITEM).parent
    second = write(tmp_path / "ptcb", "part-06-math.md", ITEM).parent
    mine = write(tmp_path / "phleb", "02-core-knowledge.md", ITEM)
    r = dupe(mine, "--also", first, "--also", second)
    assert r.returncode == 1 and "part-06-math.md" in r.stdout


def test_also_never_compares_sibling_with_sibling(tmp_path):
    # the two siblings share an exact copy; this book shares nothing -> PASS
    first = write(tmp_path / "teas", "03-math.md", ITEM).parent
    second = write(tmp_path / "hesi", "02-math.md", ITEM).parent
    mine = write(tmp_path / "phleb", "02-core-knowledge.md", PHLEB_ITEM)
    r = dupe(mine, "--also", first, "--also", second)
    assert r.returncode == 0, r.stdout


PTCB_TWO_TESTS = """
## Test 1 (2 Questions)

**Q1.** Which instrument measures blood pressure in a clinic?

A. Thermometer
B. Sphygmomanometer
C. Stethoscope alone
D. Otoscope

**Q2.** Which organ filters blood to form urine?

A. Liver
B. Spleen
C. Kidney
D. Pancreas

**Q1: B** — A sphygmomanometer measures blood pressure.
**Q2: C** — The kidney forms urine.

## Test 2 (1 Question)

**Q1.** A nurse must give 0.25 g of a drug. The tablets are 125 mg each. How many tablets should be given?

A. 1
B. 2
C. 3
D. 4

**Q1: B** — 0.25 g = 250 mg; 250 / 125 = 2.

## Drill Kit A

**A1.** Which suffix names a statin?

A. -pril
B. -sartan
C. -statin
D. -olol

**A1: C** — Statins end in -statin.
"""


def test_ptcb_format_parsed_including_restarted_numbering(tmp_path):
    # PTCB puts several tests in one file, each numbered from Q1, keys as
    # "**Q1: B**", plus drill-kit items labelled A1/B1. All four must parse;
    # the HESI parser (dict keyed by number) silently dropped the repeats.
    ptcb = write(tmp_path / "ptcb", "part-07-practice-tests.md", PTCB_TWO_TESTS).parent
    mine = write(tmp_path / "phleb", "02-core-knowledge.md", PHLEB_ITEM)
    r = dupe(mine, "--also", ptcb)
    assert r.returncode == 0, r.stdout
    assert "items: 4" in r.stdout, r.stdout


def test_ptcb_second_test_copy_flagged(tmp_path):
    # the copy sits in PTCB's SECOND test (a restarted Q1) -- must still be found
    ptcb = write(tmp_path / "ptcb", "part-07-practice-tests.md", PTCB_TWO_TESTS).parent
    mine = write(tmp_path / "phleb", "02-core-knowledge.md", ITEM)
    r = dupe(mine, "--also", ptcb)
    assert r.returncode == 1 and "part-07-practice-tests.md#2:Q1" in r.stdout, r.stdout


def test_also_dir_with_zero_items_fails(tmp_path):
    # silent-pass trap: a sibling that parses 0 items must FAIL loudly
    good = write(tmp_path / "teas", "03-math.md", OTHER_ITEM).parent
    empty = write(tmp_path / "ptcb", "part-01.md", "# No items in a parseable format\n\nQ1) text\n").parent
    mine = write(tmp_path / "phleb", "02-core-knowledge.md", PHLEB_ITEM)
    r = dupe(mine, "--also", good, "--also", empty)
    assert r.returncode == 1 and "0 items" in r.stdout, r.stdout


def test_also_reports_count_per_dir(tmp_path):
    a = write(tmp_path / "teas", "03-math.md", OTHER_ITEM).parent
    b = write(tmp_path / "ptcb", "part-07.md", PTCB_TWO_TESTS).parent
    mine = write(tmp_path / "phleb", "02-core-knowledge.md", PHLEB_ITEM)
    r = dupe(mine, "--also", a, "--also", b)
    assert f"{a}: 1 items" in r.stdout and f"{b}: 4 items" in r.stdout, r.stdout


def test_help_does_not_crash():
    r = dupe("--help")
    assert r.returncode == 0 and "--also" in r.stdout


def test_overlap_ref_twice_flags_run_from_second(tmp_path):
    corpus = write(tmp_path / "refcache", "a.txt", "Unrelated reference text about something else entirely here.\n").parent
    a = write(tmp_path / "teas", "04-x.md", "Plain unrelated words that share nothing with the target line at all here.\n").parent
    b = write(tmp_path / "hesi", "06-x.md", "A tourniquet left on too long changes several analytes because the blood becomes concentrated near the site.\n").parent
    mine = write(tmp_path / "phleb", "06-draw.md", "A tourniquet left on too long changes several analytes because the blood becomes concentrated near the site.\n")
    r = subprocess.run([sys.executable, str(QA / "source_overlap.py"), str(mine), "--corpus", str(corpus),
                        "--ref", str(a), "--ref", str(b)], capture_output=True, text=True)
    assert r.returncode == 1 and f"ref {b}" in r.stdout and f"ref {a}" not in r.stdout, r.stdout


def test_overlap_empty_refcache_fails_closed(tmp_path):
    empty = tmp_path / "refcache"
    empty.mkdir()
    mine = write(tmp_path / "phleb", "02-core.md", "Any line of text at all for this check here today.\n")
    r = subprocess.run([sys.executable, str(QA / "source_overlap.py"), str(mine), "--corpus", str(empty)],
                       capture_output=True, text=True)
    assert r.returncode != 0
