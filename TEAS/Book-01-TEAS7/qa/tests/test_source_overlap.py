"""Tests for qa/source_overlap.py (OpenStax wording gate)."""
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
