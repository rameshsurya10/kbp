"""Tests for qa/giveaway_check.py, re-pointed to the phlebotomy book (Task 2).

Calibration ruling (Task 2, see the module docstring): every item in this book
is a knowledge item, so a domain item's key phrase ("median cubital vein",
"light blue") is NOT probed on its own -- it must appear in the teaching that
explains it (on HESI, key-only probing of the knowledge sections flagged 27 of
90 correct exam items). What IS probed for every domain:
  - SCENARIO: an exam stem that shares a run of >= SCENARIO_RUN words with a
    chapter teaching paragraph, rationale or chapter item, where that same
    source unit also contains the exam key -> BLOCKING (GIVEAWAY);
    the run without the key -> advisory WARN (scenario echo, hand check);
  - TARGET terms declared in the item (<!-- TARGET: ... -->);
  - untagged items get the full TEAS/HESI probe set (key, stem term).
Chapter items vs their own chapter stay ADVISORY (WARN, exit 0).
Both exam files (09-, 10-) are probed.
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "giveaway_check.py"


def item(q, stem, opts, key, tag=None, extra="", rat="rationale."):
    out = (f"**Q{q}.** {stem}\n\n" + "\n".join(f"{L}. {o}" for L, o in zip("ABCD", opts))
           + f"\n\n### Answer key\n**Q{q}: {key}** — {rat}\n{extra}\n")
    if tag:
        out += f"<!-- TAG: {tag} -->\n"
    return out + "\n"


def run(m):
    r = subprocess.run([sys.executable, str(TOOL), str(m)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


VEIN_OPTS = ["Basilic vein", "Median cubital vein", "Cephalic vein", "Radial artery"]
SCENARIO = ("An outpatient with well-filled antecubital veins in the H-shaped pattern needs a routine "
            "draw. Which vein should the phlebotomist select first?")


def build(tmp_path, teaching, ch_items="", exam=None, exam2=None, glossary="| Term | Meaning |"):
    m = tmp_path / "m"
    m.mkdir()
    (m / "04-patient-preparation.md").write_text(
        "# Chapter 4\n\n" + teaching + "\n\n"
        + (ch_items or item(1, "Which tube cap is drawn first?", ["w", "x", "y", "z"], "A", "d2")))
    (m / "99-back-matter.md").write_text("# Glossary\n\n" + glossary + "\n\n# Figure Credits\n")
    if exam is not None:
        (m / "09-practice-exam-1.md").write_text(exam)
    if exam2 is not None:
        (m / "10-practice-exam-2.md").write_text(exam2)
    return m


def test_domain_key_in_teaching_is_not_a_giveaway(tmp_path):
    # the calibration point: a knowledge key must be taught
    ex = item(7, "Which antecubital vein is usually the first choice for venipuncture?", VEIN_OPTS, "B", "d2")
    rc, out = run(build(tmp_path, "The median cubital vein is usually the first choice.", exam=ex))
    assert rc == 0, out


def test_exam_scenario_and_key_in_teaching_example_blocks(tmp_path):
    teach = ("Worked example. " + SCENARIO + " The answer is the median cubital vein, because it is "
             "large, well anchored and away from nerves.")
    ex = item(12, SCENARIO, VEIN_OPTS, "B", "d2")
    rc, out = run(build(tmp_path, teach, exam=ex))
    assert rc == 1 and "GIVEAWAY 09-practice-exam-1.md Q12" in out and "scenario" in out, out


def test_exam_scenario_and_key_in_chapter_rationale_blocks(tmp_path):
    ch = item(3, "Which vein is preferred?", VEIN_OPTS, "B", "d2",
              rat=SCENARIO + " Median cubital vein is the right choice here.")
    ex = item(40, SCENARIO, VEIN_OPTS, "B", "d2")
    rc, out = run(build(tmp_path, "Plain teaching about vein selection.", ch_items=ch, exam=ex))
    assert rc == 1 and "GIVEAWAY 09-practice-exam-1.md Q40" in out, out


def test_exam_reusing_a_chapter_item_scenario_with_same_key_blocks(tmp_path):
    ch = item(3, SCENARIO, VEIN_OPTS, "B", "d2")
    ex = item(41, SCENARIO, VEIN_OPTS, "B", "d2")
    rc, out = run(build(tmp_path, "Plain teaching about vein selection.", ch_items=ch, exam=ex))
    assert rc == 1 and "Q41" in out, out


def test_scenario_echo_without_key_is_advisory(tmp_path):
    teach = "Worked example. " + SCENARIO + " Think about which vessel is largest and best anchored."
    ex = item(13, SCENARIO, VEIN_OPTS, "B", "d2")
    rc, out = run(build(tmp_path, teach, exam=ex))
    assert rc == 0 and "WARN" in out and "Q13" in out, out


def test_stock_stem_phrase_alone_is_not_a_scenario(tmp_path):
    teach = "Ask yourself: what should the phlebotomist do first? Then act."
    ex = item(14, "A patient says she feels faint during the draw. What should the phlebotomist do first?",
              ["Remove the tourniquet and needle", "Finish the draw quickly", "Offer water", "Leave to get help"],
              "A", "d3")
    rc, out = run(build(tmp_path, teach, exam=ex))
    assert rc == 0 and "Q14" not in out, out


def test_second_exam_file_is_probed(tmp_path):
    teach = "Worked example. " + SCENARIO + " The answer is the median cubital vein."
    ex2 = item(5, SCENARIO, VEIN_OPTS, "B", "d2")
    rc, out = run(build(tmp_path, teach, exam2=ex2))
    assert rc == 1 and "GIVEAWAY 10-practice-exam-2.md Q5" in out, out


def test_exam_target_marker_fails(tmp_path):
    ex = item(150, "What does the term hemoconcentration describe?",
              ["a", "b", "c", "d"], "B", "d5", extra="<!-- TARGET: hemoconcentration -->")
    rc, out = run(build(tmp_path, "Hemoconcentration is an increase in cell concentration.", exam=ex))
    assert rc == 1 and "GIVEAWAY 09-practice-exam-1.md Q150" in out, out


def test_exam_key_in_glossary_for_untagged_item_fails(tmp_path):
    ex = item(9, "Which term names a small red spot on the skin?",
              ["hematoma", "petechiae", "edema", "syncope"], "B")   # untagged: full probe set
    rc, out = run(build(tmp_path, "plain text", exam=ex, glossary="| petechiae | small red spots |"))
    assert rc == 1, out


def test_chapter_target_marker_is_advisory(tmp_path):
    ch = item(4, "Which term fits?", ["calm", "anxious", "tired", "alert"], "B", "d2",
              extra="<!-- TARGET: apprehensive -->")
    rc, out = run(build(tmp_path, "An apprehensive patient may ask many questions.", ch_items=ch))
    assert rc == 0 and "WARN" in out and "apprehensive" in out, out


def test_missing_exam_files_do_not_crash(tmp_path):
    rc, out = run(build(tmp_path, "plain text"))
    assert rc == 0 and "0 exam test items" in out, out


def test_empty_manuscript_passes(tmp_path):
    m = tmp_path / "m"
    m.mkdir()
    (m / "01-exam-decoded.md").write_text("# Chapter 1\n\nNo items here.\n")
    rc, out = run(m)
    assert rc == 0 and "0 test items" in out


def test_quick_reference_scenario_with_key_is_a_giveaway(tmp_path):
    """Task 14 fix: the back-matter quick reference is in the exam haystack."""
    ex = item(12, "A requisition lists a lithium level and the tray holds only green heparin tubes. "
              "Which tube is used?", ["Lithium heparin", "Sodium heparin tube", "Gray fluoride", "Lavender EDTA"],
              "B", "d3")
    m = build(tmp_path, "plain teaching text", exam=ex)
    qr = ("# Tube and Order-of-Draw Quick Reference\n\n"
          "A requisition lists a lithium level and the tray holds only green heparin tubes: "
          "use the sodium heparin tube.\n\n")
    back = m / "99-back-matter.md"
    back.write_text(qr + back.read_text())
    rc, out = run(m)
    assert rc == 1 and "quick reference" in out, out


def test_quick_reference_without_key_passes(tmp_path):
    ex = item(13, "Which tube is drawn last in the venipuncture order?",
              ["Gray", "Light blue", "Gold", "Green"], "A", "d3")
    m = build(tmp_path, "plain teaching text", exam=ex)
    back = m / "99-back-matter.md"
    back.write_text("# Tube and Order-of-Draw Quick Reference\n\nRead the label, not the cap.\n\n" + back.read_text())
    rc, out = run(m)
    assert rc == 0, out
