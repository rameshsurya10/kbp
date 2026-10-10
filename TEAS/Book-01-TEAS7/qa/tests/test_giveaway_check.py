"""Tests for qa/giveaway_check.py."""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "giveaway_check.py"


def item(q, stem, opts, key):
    return (f"**Q{q}.** {stem}\n\n" + "\n".join(f"{L}. {o}" for L, o in zip("ABCD", opts))
            + f"\n\n### Answer key\n**Q{q}: {key}** — rationale.\n\n")


def build(tmp_path, teaching, glossary="| bi- | two | biceps |"):
    m = tmp_path / "m"
    m.mkdir()
    (m / "06-english.md").write_text("# Chapter 6\n\n" + teaching + "\n\n" + item(1, "x?", ["a", "b", "c", "d"], "A"))
    (m / "99-back-matter.md").write_text("# Glossary of Medical Word Parts\n\n" + glossary + "\n\n# Figure Credits\n")
    pt1 = item(148, "Which term names a procedure with a lighted scope?", ["appendectomy", "tracheotomy", "endoscopy", "gastritis"], "C")
    pt1 += item(126, "Which word completes the sentence?", ["lay", "laid", "lie", "lain"], "C")
    (m / "08-practice-test-1.md").write_text(pt1)
    (m / "09-practice-test-2.md").write_text(item(141, "What does negligible mean?", ["long", "severe", "rare", "slight"], "D"))
    r = subprocess.run([sys.executable, str(TOOL), str(m)], capture_output=True, text=True)
    return r.returncode, r.stdout


def test_clean_teaching_passes(tmp_path):
    rc, out = build(tmp_path, "Use *-scopy* for a visual examination, as in colonoscopy. *Lie* means to recline.")
    assert rc == 0, out


def test_key_word_in_teaching_fails(tmp_path):
    rc, out = build(tmp_path, "The suffix -scopy, as in endoscopy.")
    assert rc == 1 and "Q148" in out


def test_key_in_glossary_fails(tmp_path):
    rc, out = build(tmp_path, "plain text", glossary="| -scopy | visual examination | endoscopy |")
    assert rc == 1


def test_stem_term_fails(tmp_path):
    rc, out = build(tmp_path, "A negligible cost is a small one.")
    assert rc == 1 and "negligible" in out


def test_rule_word_allowed(tmp_path):
    rc, _ = build(tmp_path, "*Lie* means to recline and takes no object.")
    assert rc == 0
