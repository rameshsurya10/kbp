"""Tests for qa/source_overlap.py (refcache + sibling wording gate)."""
import pathlib
import subprocess
import sys

QA = pathlib.Path(__file__).resolve().parents[1]
TOOL = QA / "source_overlap.py"
REF = ("The respiratory rate is controlled by the respiratory center located within the "
       "medulla oblongata in the brain, which responds primarily to changes in carbon dioxide, "
       "oxygen, and pH levels in the blood. Tidal volume is the amount of air that normally "
       "enters the lungs during quiet breathing.")


def run(tmp_path, line, extra=()):
    corpus = tmp_path / "corpus"
    corpus.mkdir(exist_ok=True)
    (corpus / "ref.txt").write_text(REF)
    md = tmp_path / "ch.md"
    md.write_text("intro\n" + line + "\n")
    r = subprocess.run([sys.executable, str(TOOL), str(md), "--corpus", str(corpus), *extra],
                       capture_output=True, text=True)
    return r.returncode, r.stdout


def test_verbatim_copy_fails(tmp_path):
    rc, out = run(tmp_path, "Tidal volume is the amount of air that normally enters the lungs during quiet breathing.")
    assert rc == 1 and "ch.md:2" in out and "FAIL" in out


def test_punctuation_and_case_ignored(tmp_path):
    rc, _ = run(tmp_path, "TIDAL VOLUME -- is the amount of air, that normally enters the lungs; during quiet breathing!")
    assert rc == 1


def test_one_word_swap_still_caught(tmp_path):
    rc, out = run(tmp_path, "The respiratory rate is controlled by the respiratory center in the medulla oblongata, "
                            "which responds mainly to changes in carbon dioxide, oxygen, and pH in the blood.")
    assert rc == 1 and "FAIL" in out


def test_original_wording_passes(tmp_path):
    rc, out = run(tmp_path, "Tidal volume is the size of one ordinary relaxed breath in, roughly 500 mL for an adult.")
    assert rc == 0 and "RESULT: PASS" in out


def test_short_run_below_threshold_passes(tmp_path):
    # 8 shared words only: a common phrase, not a copied sentence.
    rc, _ = run(tmp_path, "Doctors check the amount of air that normally enters each hour.")
    assert rc == 0


def test_verify_tags_ignored(tmp_path):
    rc, _ = run(tmp_path, "[VERIFY: OpenStax A&P 2e 22.3] Tidal volume is one relaxed breath, about 500 mL.")
    assert rc == 0


def test_near_flag_lists_ten_word_runs(tmp_path):
    rc, out = run(tmp_path, "Note: the amount of air that normally enters the lungs during rest.", ("--near",))
    assert rc == 0 and "NEAR" in out


def test_missing_corpus_errors(tmp_path):
    md = tmp_path / "ch.md"
    md.write_text("x\n")
    r = subprocess.run([sys.executable, str(TOOL), str(md), "--corpus", str(tmp_path / "none")],
                       capture_output=True, text=True)
    assert r.returncode != 0


def test_mandated_servier_attribution_exempt_but_neighbors_checked(tmp_path):
    """The CONVENTIONS 9a sentence is printed verbatim in both sibling books;
    only that exact line is exempt from the --ref comparison."""
    sys.path.insert(0, str(QA))
    import source_overlap as so
    ref = tmp_path / "ref"
    ref.mkdir()
    other = ("Every figure in this volume was drawn from a slide deck and then reframed "
             "with added labels by the author of the guide.")
    (ref / "99.md").write_text(so.SERVIER_ATTRIBUTION + "\n\n" + other + "\n")
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "ref.txt").write_text(REF)
    md = tmp_path / "ch.md"
    md.write_text(so.SERVIER_ATTRIBUTION + "\n")
    r = subprocess.run([sys.executable, str(TOOL), str(md), "--corpus", str(corpus), "--ref", str(ref)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout
    md.write_text(other + "\n")
    r = subprocess.run([sys.executable, str(TOOL), str(md), "--corpus", str(corpus), "--ref", str(ref)], capture_output=True, text=True)
    assert r.returncode == 1 and "FAIL" in r.stdout


def test_citation_lines_exempt_only_inside_sources_block(tmp_path):
    """A generated "- Title. <URL>" line inside the SOURCES markers repeats the
    cached source's title and address by design and is exempt; the same text
    outside the markers, or prose inside them, is still checked."""
    cite = "- " + REF.split(". ")[0] + ". <https://example.org/a/b>"
    inside = "<!-- SOURCES:BEGIN -->\n" + cite + "\n<!-- SOURCES:END -->"
    rc, out = run(tmp_path, inside)
    assert rc == 0, out
    rc, out = run(tmp_path, cite)
    assert rc == 1 and "FAIL" in out
    prose = "<!-- SOURCES:BEGIN -->\n" + REF.split(". ")[0] + ".\n<!-- SOURCES:END -->"
    rc, out = run(tmp_path, prose)
    assert rc == 1 and "FAIL" in out
