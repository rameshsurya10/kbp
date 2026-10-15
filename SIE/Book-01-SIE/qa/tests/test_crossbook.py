# qa/tests/test_crossbook.py
"""Cross-book gates (cross_dupe --also, source_overlap --ref).

SIE compares against one related book, PSI Real Estate (plan "NO TEXT
REUSE"); these generic tests (cloned 2026-10-13) use fixture dirs: a
reference dir vs a `sie` dir, --also / --ref given more than once, a
multi-test reference file whose numbering restarts, and the silent-pass trap
(a reference dir that parses 0 items must FAIL, never pass by comparing
against nothing). The last test parses the real PSI manuscript. SIE Task 2
adds the PSI-format fixtures.
"""
import re, subprocess, sys, pathlib, textwrap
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

SIE_ITEM = """
**Q1.** A customer of a broker-dealer wants to buy shares of Harbor Ridge Corp. only if the price drops to a set level or lower. Which order should be entered?

A. A market order to buy
B. A buy limit order below the current price
C. A buy stop order above the current price
D. A sell stop order below the current price
### Answer key
**Q1: B** — A buy limit fills at the limit or better. Why not the others: A fills at any price; C triggers on a rise; D sells instead of buys.
"""


def test_crossbook_exact_copy_flagged(tmp_path):
    other = write(tmp_path / "sibling", "03-math.md", ITEM).parent
    mine = write(tmp_path / "sie", "02-regulators-participants.md", ITEM)
    r = dupe(mine, "--also", other)
    assert r.returncode == 1 and "03-math.md" in r.stdout


def test_crossbook_number_swap_flagged(tmp_path):
    other = write(tmp_path / "sibling", "03-math.md", ITEM).parent
    swapped = ITEM.replace("0.25 g", "0.5 g").replace("250 mg", "500 mg").replace("250 / 125 = 2", "500 / 125 = 4").replace("Q1: B", "Q1: D")
    mine = write(tmp_path / "sie", "02-regulators-participants.md", swapped)
    r = dupe(mine, "--also", other)
    assert r.returncode == 1


def test_crossbook_unrelated_passes(tmp_path):
    other = write(tmp_path / "sibling", "03-math.md", ITEM).parent
    mine = write(tmp_path / "sie", "02-regulators-participants.md", SIE_ITEM)
    r = dupe(mine, "--also", other)
    assert r.returncode == 0, r.stdout


def test_overlap_against_second_corpus(tmp_path):
    corpus = write(tmp_path / "refcache", "a.txt", "Unrelated reference text about something else entirely here.\n").parent
    ref = write(tmp_path / "sibling", "04-x.md", "A broker dealer that holds customer cash and securities must keep them separate from its own assets at all times.\n").parent
    mine = write(tmp_path / "sie", "02-core.md", "A broker dealer that holds customer cash and securities must keep them separate from its own assets at all times.\n")
    r = subprocess.run([sys.executable, str(QA / "source_overlap.py"), str(mine), "--corpus", str(corpus), "--ref", str(ref)], capture_output=True, text=True)
    assert r.returncode == 1


# ---- more than one reference dir, multi-test files, silent-pass trap -----

def test_also_twice_flags_copy_in_second_dir(tmp_path):
    first = write(tmp_path / "refa", "03-math.md", OTHER_ITEM).parent
    second = write(tmp_path / "refb", "part-06-math.md", ITEM).parent
    mine = write(tmp_path / "sie", "02-regulators-participants.md", ITEM)
    r = dupe(mine, "--also", first, "--also", second)
    assert r.returncode == 1 and "part-06-math.md" in r.stdout


def test_also_never_compares_sibling_with_sibling(tmp_path):
    # the two reference books share an exact copy; this book shares nothing -> PASS
    first = write(tmp_path / "refa", "03-math.md", ITEM).parent
    second = write(tmp_path / "refc", "02-math.md", ITEM).parent
    mine = write(tmp_path / "sie", "02-regulators-participants.md", SIE_ITEM)
    r = dupe(mine, "--also", first, "--also", second)
    assert r.returncode == 0, r.stdout


MULTI_TEST_FILE = """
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


def test_multi_test_file_parsed_including_restarted_numbering(tmp_path):
    # A reference book may put several tests in one file, each numbered from
    # Q1, keys as "**Q1: B**", plus drill items labelled A1/B1. All four must
    # parse; a parser keyed by number silently dropped the repeats.
    ref = write(tmp_path / "refb", "part-07-practice-tests.md", MULTI_TEST_FILE).parent
    mine = write(tmp_path / "sie", "02-regulators-participants.md", SIE_ITEM)
    r = dupe(mine, "--also", ref)
    assert r.returncode == 0, r.stdout
    assert "items: 4" in r.stdout, r.stdout


def test_second_test_copy_flagged(tmp_path):
    # the copy sits in the file's SECOND test (a restarted Q1) -- must still be found
    ref = write(tmp_path / "refb", "part-07-practice-tests.md", MULTI_TEST_FILE).parent
    mine = write(tmp_path / "sie", "02-regulators-participants.md", ITEM)
    r = dupe(mine, "--also", ref)
    assert r.returncode == 1 and "part-07-practice-tests.md#2:Q1" in r.stdout, r.stdout


def test_also_dir_with_zero_items_fails(tmp_path):
    # silent-pass trap: a reference dir that parses 0 items must FAIL loudly
    good = write(tmp_path / "refa", "03-math.md", OTHER_ITEM).parent
    empty = write(tmp_path / "refb", "part-01.md", "# No items in a parseable format\n\nQ1) text\n").parent
    mine = write(tmp_path / "sie", "02-regulators-participants.md", SIE_ITEM)
    r = dupe(mine, "--also", good, "--also", empty)
    assert r.returncode == 1 and "0 items" in r.stdout, r.stdout


def test_also_reports_count_per_dir(tmp_path):
    a = write(tmp_path / "refa", "03-math.md", OTHER_ITEM).parent
    b = write(tmp_path / "refb", "part-07.md", MULTI_TEST_FILE).parent
    mine = write(tmp_path / "sie", "02-regulators-participants.md", SIE_ITEM)
    r = dupe(mine, "--also", a, "--also", b)
    assert f"{a}: 1 items" in r.stdout and f"{b}: 4 items" in r.stdout, r.stdout


def test_help_does_not_crash():
    r = dupe("--help")
    assert r.returncode == 0 and "--also" in r.stdout


def test_overlap_ref_twice_flags_run_from_second(tmp_path):
    corpus = write(tmp_path / "refcache", "a.txt", "Unrelated reference text about something else entirely here.\n").parent
    a = write(tmp_path / "refa", "04-x.md", "Plain unrelated words that share nothing with the target line at all here.\n").parent
    b = write(tmp_path / "refc", "06-x.md", "When market interest rates rise the price of an outstanding fixed rate bond falls because its coupon now looks less attractive.\n").parent
    mine = write(tmp_path / "sie", "06-debt-1.md", "When market interest rates rise the price of an outstanding fixed rate bond falls because its coupon now looks less attractive.\n")
    r = subprocess.run([sys.executable, str(QA / "source_overlap.py"), str(mine), "--corpus", str(corpus),
                        "--ref", str(a), "--ref", str(b)], capture_output=True, text=True)
    assert r.returncode == 1 and f"ref {b}" in r.stdout and f"ref {a}" not in r.stdout, r.stdout


def test_overlap_empty_refcache_fails_closed(tmp_path):
    empty = tmp_path / "refcache"
    empty.mkdir()
    mine = write(tmp_path / "sie", "02-core.md", "Any line of text at all for this check here today.\n")
    r = subprocess.run([sys.executable, str(QA / "source_overlap.py"), str(mine), "--corpus", str(empty)],
                       capture_output=True, text=True)
    assert r.returncode != 0


PSI = QA.parents[2] / "RealEstate-PSI" / "Book-01-National" / "manuscript"


def test_real_psi_manuscript_parses_items(tmp_path):
    # the one cross-book reference on this account; run_all.sh points at it.
    # A path or format change that parses 0 items must fail here, not pass.
    assert PSI.is_dir(), f"PSI RE manuscript not found at {PSI}"
    mine = write(tmp_path / "sie", "02-x.md", SIE_ITEM)
    r = dupe(mine, "--also", PSI)
    m = re.search(rf"{re.escape(str(PSI))}: (\d+) items", r.stdout)
    assert m, r.stdout
    n = int(m.group(1))
    assert n > 1000, r.stdout


# ---- PSI-format items (SIE Task 2 Step 1) ----------------------------------
# PSI RE writes items as "**Q1.**" stems and "**Q1: C** —" keys with a
# "Wrong paths:" rationale; its reserve pool numbers items Q1000-Q2017 in 11
# topic blocks (359 items -- the plan's "718" was a misreading of that
# numbering; Task 2 ruling in CONVENTIONS).

PSI_STYLE_ITEM = """
**Q1.** A buyer's agent learns that the seller would accept a lower price. The agent represents only the buyer. What should the agent do with that information?

A. Keep it from the buyer to stay neutral
B. Share it with the buyer, the agent's principal
C. Tell the seller's agent first
D. Ask the broker to decide for both parties

**Q1: C** — Wrong paths: A — neutrality is not the duty owed; B — fine; D — the broker does not decide.
"""


def psi_reserve_item(n=1000):
    """The real PSI reserve-pool item Qn (stem through key line), verbatim."""
    text = (PSI / "20-reserve-pool.md").read_text(encoding="utf-8")
    start = text.index(f"**Q{n}.**")
    key = text.index(f"**Q{n}:", start)
    return text[start:text.index("\n", key)] + "\n"


def test_psi_format_item_copied_into_sie_is_flagged(tmp_path):
    ref = write(tmp_path / "psi", "06-agency.md", PSI_STYLE_ITEM).parent
    mine = write(tmp_path / "sie", "15-communications-best-interest.md", PSI_STYLE_ITEM)
    r = dupe(mine, "--also", ref)
    assert r.returncode == 1 and "06-agency.md" in r.stdout, r.stdout


def test_real_psi_reserve_item_copied_into_sie_is_flagged(tmp_path):
    mine = write(tmp_path / "sie", "16-prohibited-activities.md", psi_reserve_item(1000))
    r = dupe(mine, "--also", PSI)
    assert r.returncode == 1 and "20-reserve-pool.md" in r.stdout, r.stdout


def test_psi_reserve_pool_file_parses_every_item(tmp_path):
    only = tmp_path / "psi-pool"
    only.mkdir()
    (only / "20-reserve-pool.md").write_text((PSI / "20-reserve-pool.md").read_text(encoding="utf-8"))
    mine = write(tmp_path / "sie", "02-x.md", SIE_ITEM)
    r = dupe(mine, "--also", only)
    assert r.returncode == 0, r.stdout
    assert f"{only}: 359 items" in r.stdout, r.stdout


def test_psi_parse_count_by_file_group():
    # chapters 02-12 = 1,000; reserve pool = 359; 4 mock exams = 320 -> 1,679
    sys.path.insert(0, str(QA))
    import cross_dupe as cd
    counts = {}
    for f in sorted(PSI.glob("*.md")):
        counts[f.name] = len(cd.parse_items(f.read_text(encoding="utf-8")))
    chapters = sum(n for k, n in counts.items() if k[:2].isdigit() and 2 <= int(k[:2]) <= 12)
    mocks = sum(n for k, n in counts.items() if k[:2] in ("30", "31", "32", "33"))
    assert (chapters, counts["20-reserve-pool.md"], mocks) == (1000, 359, 320), counts
