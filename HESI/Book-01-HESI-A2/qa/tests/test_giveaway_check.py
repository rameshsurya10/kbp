"""Tests for qa/giveaway_check.py (book-agnostic form, HESI Task 2 fix round 0)."""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "giveaway_check.py"


def item(q, stem, opts, key, tag=None, extra=""):
    out = (f"**Q{q}.** {stem}\n\n" + "\n".join(f"{L}. {o}" for L, o in zip("ABCD", opts))
           + f"\n\n### Answer key\n**Q{q}: {key}** — rationale.\n{extra}\n")
    if tag:
        out += f"<!-- TAG: {tag} -->\n"
    return out + "\n"


def run(m):
    r = subprocess.run([sys.executable, str(TOOL), str(m)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def build(tmp_path, teaching, glossary="| bi- | two | biceps |", exam=True, ch_items=""):
    m = tmp_path / "m"
    m.mkdir()
    (m / "05-grammar.md").write_text("# Chapter 5\n\n" + teaching + "\n\n"
                                     + (ch_items or item(1, "x?", ["zqa", "zqb", "zqc", "zqd"], "A", "grammar")))
    (m / "99-back-matter.md").write_text("# Glossary of Medical Word Parts\n\n" + glossary + "\n\n# Figure Credits\n")
    if exam:
        ex = item(148, "Which term names a procedure with a lighted scope?",
                  ["appendectomy", "tracheotomy", "endoscopy", "gastritis"], "C", "vocab")
        ex += item(126, "Which word completes the sentence?", ["lay", "laid", "lie", "lain"], "C", "grammar")
        ex += item(141, "What does negligible mean?", ["long", "severe", "rare", "slight"], "D", "vocab")
        (m / "09-practice-exam.md").write_text(ex)
    return m


def test_clean_teaching_passes(tmp_path):
    rc, out = run(build(tmp_path, "Use *-scopy* for a visual examination, as in colonoscopy. *Lie* means to recline."))
    assert rc == 0, out


def test_exam_key_in_teaching_fails(tmp_path):
    rc, out = run(build(tmp_path, "The suffix -scopy, as in endoscopy."))
    assert rc == 1 and "Q148" in out


def test_exam_key_in_glossary_fails(tmp_path):
    rc, out = run(build(tmp_path, "plain text", glossary="| -scopy | visual examination | endoscopy |"))
    assert rc == 1


def test_stem_term_fails(tmp_path):
    rc, out = run(build(tmp_path, "A negligible cost is a small one."))
    assert rc == 1 and "negligible" in out


def test_rule_word_allowed(tmp_path):
    rc, _ = run(build(tmp_path, "*Lie* means to recline and takes no object."))
    assert rc == 0


def test_own_chapter_hit_is_advisory_warn(tmp_path):
    # controller ruling: a chapter's own item vs its own teaching = WARN, exit 0
    ch = item(3, "Which word means swollen?", ["edematous", "pallid", "febrile", "lucid"], "A", "vocab")
    rc, out = run(build(tmp_path, "Edematous tissue holds excess fluid.", ch_items=ch))
    assert rc == 0, out
    assert "WARN" in out and "05-grammar.md Q3" in out and "GIVEAWAY" not in out


def test_exam_hit_blocks_even_with_chapter_warn(tmp_path):
    # exam (09-) item vs teaching = blocking, exit 1, alongside an advisory WARN
    ch = item(3, "Which word means swollen?", ["edematous", "pallid", "febrile", "lucid"], "A", "vocab")
    rc, out = run(build(tmp_path, "Edematous tissue holds excess fluid. The suffix -scopy, as in endoscopy.", ch_items=ch))
    assert rc == 1
    assert "WARN" in out and "GIVEAWAY 09-practice-exam.md Q148" in out


def test_chapter_target_marker_warns(tmp_path):
    ch = item(4, "Which word fits the sentence?", ["calm", "anxious", "tired", "alert"], "B", "vocab",
              extra="<!-- TARGET: apprehensive -->")
    rc, out = run(build(tmp_path, "An apprehensive patient may ask many questions.", ch_items=ch))
    assert rc == 0 and "WARN" in out and "apprehensive" in out


def test_exam_target_marker_fails(tmp_path):
    m = build(tmp_path, "An apprehensive patient may ask many questions.")
    ex = m / "09-practice-exam.md"
    ex.write_text(ex.read_text() + item(150, "Which word fits the sentence?", ["calm", "anxious", "tired", "alert"],
                                        "B", "vocab", extra="<!-- TARGET: apprehensive -->"))
    rc, out = run(m)
    assert rc == 1 and "GIVEAWAY 09-practice-exam.md Q150" in out


def test_untargeted_tag_not_checked(tmp_path):
    # a science key naturally appears in its own teaching; only CHECK_TAGS items are probed
    ch = item(5, "Which organelle makes ATP?", ["ribosome", "mitochondrion", "nucleus", "vacuole"], "B", "bio")
    rc, out = run(build(tmp_path, "The mitochondrion makes most of the cell's ATP.", ch_items=ch))
    assert rc == 0, out


def test_missing_exam_file_does_not_crash(tmp_path):
    rc, out = run(build(tmp_path, "plain text", exam=False))
    assert rc == 0 and "0 exam test items" in out


def test_empty_manuscript_passes(tmp_path):
    m = tmp_path / "m"
    m.mkdir()
    (m / "01-exam-decoded.md").write_text("# Chapter 1\n\nNo items here.\n")
    rc, out = run(m)
    assert rc == 0 and "0 test items" in out
