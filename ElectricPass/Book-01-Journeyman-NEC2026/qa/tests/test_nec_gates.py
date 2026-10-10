import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]

def run(script, text, tmp_path, name="05-x.md", *flags):
    p = tmp_path / name
    p.write_text(textwrap.dedent(text))
    r = subprocess.run([sys.executable, str(QA / script), *flags, str(p)], capture_output=True, text=True)
    return r.returncode, r.stdout

def test_untagged_value_in_rationale_flagged(tmp_path):
    rc, out = run("nec_tag_check.py", """
    **Q1.** What is the minimum size?
    A. 14 AWG
    B. 12 AWG
    C. 10 AWG
    D. 8 AWG
    **Answer: B.** Table 310.16 gives 25 amperes for this conductor.
    """, tmp_path)
    assert rc == 1 and "05-x.md:7" in out

def test_tagged_value_passes(tmp_path):
    rc, _ = run("nec_tag_check.py", """
    **Answer: B.** Table 310.16 gives 25 amperes. [VERIFY: 2026 NEC Table 310.16]
    """, tmp_path)
    assert rc == 0

def test_prose_without_nec_location_passes(tmp_path):
    rc, _ = run("nec_tag_check.py", "Ohm's law says 240 V / 20 A = 12 ohms.\n", tmp_path)
    assert rc == 0

def test_legacy_220_outside_ch2_flagged(tmp_path):
    rc, out = run("nec_tag_check.py", "See 220.12 for lighting load. [VERIFY: 2026 NEC 220.12]\n", tmp_path, "05-x.md", "--legacy")
    assert rc == 1 and "legacy" in out

def test_legacy_220_inside_ch2_allowed(tmp_path):
    rc, _ = run("nec_tag_check.py", "In 2023 this was 220.12. [VERIFY: 2026 NEC 120.x]\n", tmp_path, "02-what-moved-2026.md", "--legacy")
    assert rc == 0

def test_ampacity_table_flagged(tmp_path):
    rc, out = run("table_guard.py", """
    | Size (AWG) | 60°C | 75°C | 90°C |
    |---|---|---|---|
    | 14 | 15 | 20 | 25 |
    """, tmp_path)
    assert rc == 1 and "NEC-shaped" in out

def test_practice_dwelling_table_passes(tmp_path):
    rc, _ = run("table_guard.py", """
    | Practice Dwelling item | Value |
    |---|---|
    | Floor area | 2,400 ft² |
    """, tmp_path)
    assert rc == 0

# Fix Round 1 Tests

def test_conduit_fill_table_flagged(tmp_path):
    """table_guard must flag conduit-fill style headers with fill%, trade size, area in sq in."""
    rc, out = run("table_guard.py", """
    | Trade size | Area (in²) | 40% fill |
    |---|---|---|
    | 1/2 | 0.196 | 0.078 |
    """, tmp_path)
    assert rc == 1 and "NEC-shaped" in out

def test_wire_size_temp_table_flagged(tmp_path):
    """table_guard must flag wire size + temperature rating tables."""
    rc, out = run("table_guard.py", """
    | Wire size | 75 °C rating |
    |---|---|
    | 10 | 30 |
    """, tmp_path)
    assert rc == 1 and "NEC-shaped" in out

def test_fahrenheit_temp_table_flagged(tmp_path):
    """table_guard must flag tables with °F temperatures + size words."""
    rc, out = run("table_guard.py", """
    | Conductor size | 167 °F rating |
    |---|---|
    | 8 AWG | 50 |
    """, tmp_path)
    assert rc == 1 and "NEC-shaped" in out

def test_practice_dwelling_appliance_passes(tmp_path):
    """Practice Dwelling tables must still pass."""
    rc, _ = run("table_guard.py", """
    | Practice Dwelling appliance | Nameplate VA |
    |---|---|
    | Refrigerator | 600 |
    """, tmp_path)
    assert rc == 0

def test_plural_articles_flagged(tmp_path):
    """nec_tag_check must flag plural 'Articles' listing multiple."""
    rc, out = run("nec_tag_check.py", """
    Per Articles 210 and 215, branch circuits must comply.
    """, tmp_path)
    assert rc == 1 and "05-x.md:2" in out

def test_chapter9_table1_flagged(tmp_path):
    """nec_tag_check must flag 'Chapter 9, Table 1' (single-digit table)."""
    rc, out = run("nec_tag_check.py", """
    Refer to Chapter 9, Table 1 for conduit fill percentages.
    """, tmp_path)
    assert rc == 1 and "05-x.md:2" in out

def test_table_1_after_chapter9_flagged(tmp_path):
    """nec_tag_check must flag 'Table 1' or 'Table 8' after 'Chapter 9'."""
    rc, out = run("nec_tag_check.py", """
    Chapter 9, Table 8 lists conduit dimensions.
    """, tmp_path)
    assert rc == 1 and "05-x.md:2" in out

def test_legacy_220_inside_verify_tag_flagged(tmp_path):
    """--legacy must flag 220.xx even inside VERIFY tags outside Chapter 2."""
    rc, out = run("nec_tag_check.py", """
    Load calculation reference. [VERIFY: 2026 NEC 220.82]
    """, tmp_path, "05-x.md", "--legacy")
    assert rc == 1 and "legacy" in out

def test_legacy_bare_article220_flagged(tmp_path):
    """--legacy must flag bare 'Article 220' outside Chapter 2."""
    rc, out = run("nec_tag_check.py", """
    Article 220 covers load calculations.
    """, tmp_path, "05-x.md", "--legacy")
    assert rc == 1 and "legacy" in out

def test_arithmetic_loads_not_flagged(tmp_path):
    """nec_tag_check must NOT flag arithmetic like '137.5 A', '240.0 V', '115.2 amperes'."""
    rc, _ = run("nec_tag_check.py", """
    Load = 137.5 A
    Voltage is 240.0 V
    The result is 115.2 amperes
    3 x 125.5 = 376.5
    """, tmp_path)
    assert rc == 0

def test_real_citations_still_flagged(tmp_path):
    """Actual NEC citations must still be flagged without tags."""
    rc, out = run("nec_tag_check.py", """
    250.66 requires bonding.
    Per 310.15(B)(1) use this method.
    Section 430.52 covers overload protection.
    """, tmp_path)
    assert rc == 1 and "05-x.md:2" in out

# Fix Round 2 Tests — Per-line citation validation

import pytest

@pytest.mark.parametrize("prose_line", [
    "Bond the equipment per 250.66 to the grounding electrode system.",
    "For box fill calculations, see 314.16 for box fill.",
    "Section 430.52 covers overload protection sizing.",
    "Use 310.15(B)(1) for ambient temperature correction.",
    "Overcurrent protection is required in 210.8(A) for this receptacle.",
    "The exception applies here (see 240.4(D)).",
    "250.122 requires an equipment grounding conductor.",
])
def test_prose_citation_must_be_flagged(tmp_path, prose_line):
    """Each bare NEC citation in prose must be flagged when untagged."""
    rc, _ = run("nec_tag_check.py", prose_line + "\n", tmp_path)
    assert rc == 1, f"Untagged citation in '{prose_line}' was not flagged"

@pytest.mark.parametrize("arithmetic_line", [
    "Load = 137.5 A",
    "240.0 V",
    "the result is 115.2 amperes",
    "3 x 125.5 = 376.5",
    "2,400 ft² x 3 VA = 7,200 VA",
])
def test_arithmetic_must_not_be_flagged(tmp_path, arithmetic_line):
    """Arithmetic expressions must not be flagged."""
    rc, _ = run("nec_tag_check.py", arithmetic_line + "\n", tmp_path)
    assert rc == 0, f"Arithmetic in '{arithmetic_line}' was incorrectly flagged"

# Fix Round 3 Tests — Comma-adjacent citations (regression from Round 2)

@pytest.mark.parametrize("comma_cited_line", [
    "At 120 V, 230.79 sets the minimum.",
    "Great, 230.79 applies here.",
    "Sizing per 250.66, the GEC is 4 AWG.",
])
def test_comma_adjacent_citation_must_be_flagged(tmp_path, comma_cited_line):
    """Citations following commas must be flagged (comma is just punctuation, not arithmetic)."""
    rc, _ = run("nec_tag_check.py", comma_cited_line + "\n", tmp_path)
    assert rc == 1, f"Citation after comma in '{comma_cited_line}' was not flagged"

@pytest.mark.parametrize("new_arithmetic_line", [
    "8,000 VA / 240 V = 33.3 A",
    "Total 125.0% of FLC",
])
def test_new_arithmetic_must_not_be_flagged(tmp_path, new_arithmetic_line):
    """Additional arithmetic expressions must not be flagged."""
    rc, _ = run("nec_tag_check.py", new_arithmetic_line + "\n", tmp_path)
    assert rc == 0, f"Arithmetic in '{new_arithmetic_line}' was incorrectly flagged"
