import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]


def run(tmp_path, files):
    paths = []
    for name, md in files.items():
        p = tmp_path / name
        p.write_text(textwrap.dedent(md))
        paths.append(str(p))
    r = subprocess.run([sys.executable, str(QA / "cross_dupe.py"), *paths],
                       capture_output=True, text=True)
    return r.returncode, r.stdout


def item(n, stem, opts, key, rat="rationale text here."):
    lines = [f"**Q{n}.** {stem}", ""]
    lines += [f"{L}. {t}" for L, t in zip("ABCD", opts)]
    lines += ["", "### Answer key", f"**Q{n}: {key}** — {rat}", ""]
    return "\n".join(lines) + "\n"


SNAP = ["Codominance", "Complete dominance", "Incomplete dominance", "Sex-linked inheritance"]


# The exact I1 pair from the Task 9 review: a teaching-chapter item and a
# paraphrased mixed-review copy with the same four options (reshuffled) and
# the same keyed answer. Must be flagged even though the files differ and
# one of them is a mixed-review chapter.
def test_task9_i1_paraphrase_flagged(tmp_path):
    a = item(28, "Crossing a red-flowered snapdragon with a white-flowered snapdragon "
                 "produces offspring with pink flowers. Which inheritance pattern does this show?",
             SNAP, "C")
    b = item(13, "In a certain flower species, crossing a plant that has red flowers with a "
                 "plant that has white flowers produces offspring that all have pink flowers. "
                 "Which inheritance pattern does this show?",
             [SNAP[0], SNAP[1], SNAP[3], SNAP[2]], "D")
    rc, out = run(tmp_path, {"05-x.md": a, "07-mixed-review.md": b})
    assert rc == 1 and "same keyed answer" in out
    assert "05-x.md:Q28" in out and "07-mixed-review.md:Q13" in out


# An exact copy (same stem, options reshuffled) is flagged as EXACT.
def test_exact_copy_with_reshuffled_options_flagged(tmp_path):
    a = item(1, "Which organ produces bile?", ["Liver", "Pancreas", "Stomach", "Spleen"], "A")
    b = item(9, "Which organ produces bile?", ["Spleen", "Stomach", "Liver", "Pancreas"], "C")
    rc, out = run(tmp_path, {"04-x.md": a, "08-practice-test-1.md": b})
    assert rc == 1 and "EXACT" in out


# Two copies inside ONE file are also caught.
def test_duplicate_within_one_file_flagged(tmp_path):
    a = (item(1, "Which organ produces bile?", ["Liver", "Pancreas", "Stomach", "Spleen"], "A")
         + "\n" + item(2, "Which organ produces bile?", ["Liver", "Pancreas", "Stomach", "Spleen"], "A"))
    rc, out = run(tmp_path, {"04-x.md": a})
    assert rc == 1 and "EXACT" in out


# The Ch5 Q58/Q59 shape: same experiment, same four options, but one asks for
# the independent variable and the other for the dependent variable, so the
# keys differ. These are legitimately different items and must NOT be flagged.
def test_paired_items_with_different_answers_not_flagged(tmp_path):
    opts = ["The type of hand sanitizer used", "The number of bacterial colonies",
            "The temperature of the incubator", "The size of each dish"]
    a = (item(58, "What is the independent variable in the hand-sanitizer experiment?", opts, "A")
         + "\n" + item(59, "What is the dependent variable in the hand-sanitizer experiment?", opts, "B"))
    rc, out = run(tmp_path, {"05-x.md": a})
    assert rc == 0 and "0 finding(s)" in out


# Ordinary same-topic items (both about the same genetics concept, different
# facts and answers) must not be flagged.
def test_same_topic_different_items_not_flagged(tmp_path):
    a = item(26, "An organism has two identical alleles for a gene, such as BB. Which term describes this genotype?",
             ["Homozygous", "Heterozygous", "Recessive", "Codominant"], "A")
    b = item(13, "Glycolysis, the first stage of cellular respiration, takes place in which part of a human cell?",
             ["Nucleus", "Mitochondrial matrix", "Golgi apparatus", "Cytoplasm"], "D")
    rc, out = run(tmp_path, {"05-x.md": a, "07-mixed-review.md": b})
    assert rc == 0 and "0 finding(s)" in out


# Two different questions that happen to share a keyed answer (a common
# value like "12", or a common term) must not be flagged when the text differs.
def test_shared_answer_but_different_question_not_flagged(tmp_path):
    a = item(20, "A jacket priced at $80 is discounted 15%. What is the discount amount?",
             ["8", "12", "15", "68"], "B")
    b = item(33, "A sodium atom has an atomic number of 11 and a mass number of 23. How many neutrons does it have?",
             ["11", "12", "23", "34"], "B")
    rc, out = run(tmp_path, {"03-x.md": a, "05-x.md": b})
    assert rc == 0 and "0 finding(s)" in out


# A heavy copy whose key letter AND keyed text were changed is still caught
# by the any-key ceiling.
def test_heavy_copy_with_changed_key_flagged(tmp_path):
    stem = ("A nurse records fluid intake of 2.75 L, 1.4 L, and 0.85 L across three shifts. "
            "What is the total intake, in liters?")
    a = item(11, stem, ["4.5", "4.9", "5", "5.2"], "C")
    b = item(4, stem, ["4.5", "4.9", "5", "5.3"], "D")
    rc, out = run(tmp_path, {"03-x.md": a, "09-practice-test-2.md": b})
    assert rc == 1 and "NEAR" in out


# A gate that fingerprints nothing is not a gate.
def test_empty_input_fails(tmp_path):
    rc, out = run(tmp_path, {"00-front-matter.md": "# Front matter\n\nNo items here.\n"})
    assert rc == 1 and "items fingerprinted : 0" in out


# ---------------------------------------------------------------------------
# Fix round 2 (task-9-rereview.md): number-swap copies.
#
# The reviewer's adversarial probe built 4 variants of 3 real chapter items
# (03-math Q34 pump rate, 03-math Q11 fluid intake, 02-reading Q94 nutrition
# label): (a) options reordered, (b) stem reworded with the same answer,
# (c) a different quantity asked (a legitimately different item), and (d) the
# same stem with the numbers changed and the options recomputed. The (d)
# pump-rate copy scored fingerprint Jaccard 0.4706 and slipped under the 0.50
# ceiling. The probe files did not survive the scratchpad, so the three sets
# are rebuilt here from the originals exactly as the re-review describes them.
# ---------------------------------------------------------------------------
PROBES = {
    "pump": {
        "orig": (34, "A pump delivers medication at a rate of 125 mL per hour. How many mL are delivered in 3.5 hours?",
                 ["375", "406.25", "425", "437.5"], "D"),
        "a": (101, "A pump delivers medication at a rate of 125 mL per hour. How many mL are delivered in 3.5 hours?",
              ["437.5", "375", "425", "406.25"], "A"),
        "b": (102, "An infusion pump runs at 125 mL per hour for 3.5 hours. What total volume does it deliver, in mL?",
              ["375", "406.25", "425", "437.5"], "D"),
        "c": (103, "A pump delivers medication at a rate of 125 mL per hour. How many hours does it take to deliver 500 mL?",
              ["3", "3.5", "4", "4.5"], "C"),
        "d": (104, "A pump delivers medication at a rate of 175 mL per hour. How many mL are delivered in 3.5 hours?",
              ["525", "568.75", "595", "612.5"], "D"),
    },
    "fluid": {
        "orig": (11, "A nurse records fluid intake of 2.75 L, 1.4 L, and 0.85 L across three shifts. What is the total intake, in liters?",
                 ["5", "5.1", "5.15", "17.6"], "A"),
        "a": (105, "A nurse records fluid intake of 2.75 L, 1.4 L, and 0.85 L across three shifts. What is the total intake, in liters?",
              ["17.6", "5.15", "5", "5.1"], "C"),
        "b": (106, "Across three shifts, a nurse charts fluid intakes of 2.75 L, 1.4 L, and 0.85 L. How many liters is that in total?",
              ["5", "5.1", "5.15", "17.6"], "A"),
        "c": (107, "A nurse records fluid intake of 2.75 L, 1.4 L, and 0.85 L across three shifts. What is the average intake per shift, in liters?",
              ["1.5", "1.67", "1.72", "5"], "B"),
        "d": (108, "A nurse records fluid intake of 3.75 L, 1.4 L, and 0.85 L across three shifts. What is the total intake, in liters?",
              ["6", "6.1", "6.15", "18.6"], "A"),
    },
    "label": {
        "orig": (94, "According to the label, how many grams of dietary fiber are in one bar?",
                 ["1.5 g", "9 g", "4 g", "29 g"], "C"),
        "a": (109, "According to the label, how many grams of dietary fiber are in one bar?",
              ["4 g", "29 g", "1.5 g", "9 g"], "A"),
        "b": (110, "How many grams of dietary fiber does one bar contain, according to the label?",
              ["1.5 g", "9 g", "4 g", "29 g"], "C"),
        "c": (111, "According to the label, how many grams of sugars are in one bar?",
              ["1.5 g", "9 g", "4 g", "29 g"], "B"),
        # A clean number-swap of a table lookup: the identical stem over a
        # table whose values were changed, so every option is a new number.
        "d": (112, "According to the label, how many grams of dietary fiber are in one bar?",
              ["2 g", "7 g", "3 g", "31 g"], "C"),
    },
}


def probe_pair(tmp_path, probe, variant):
    n, stem, opts, key = PROBES[probe]["orig"]
    vn, vstem, vopts, vkey = PROBES[probe][variant]
    return run(tmp_path, {"03-orig.md": item(n, stem, opts, key),
                          "08-practice-test-1.md": item(vn, vstem, vopts, vkey)})


import pytest


@pytest.mark.parametrize("probe", ["pump", "fluid", "label"])
@pytest.mark.parametrize("variant", ["a", "b", "d"])
def test_probe_copies_flagged(tmp_path, probe, variant):
    rc, out = probe_pair(tmp_path, probe, variant)
    assert rc == 1 and "DUPLICATE" in out, out


@pytest.mark.parametrize("probe", ["pump", "fluid", "label"])
def test_probe_different_quantity_not_flagged(tmp_path, probe):
    rc, out = probe_pair(tmp_path, probe, "c")
    assert rc == 0 and "0 finding(s)" in out, out


# The (d) number-swaps are caught by the NEW masked-stem rule specifically,
# and the report says so, so a reviewer can tell which rule fired.
@pytest.mark.parametrize("probe", ["pump", "fluid", "label"])
def test_number_swap_reported_as_such(tmp_path, probe):
    rc, out = probe_pair(tmp_path, probe, "d")
    assert rc == 1 and "number-swap" in out, out


# Regression guards for the two classes the masked-stem rule flagged on the
# real book before its extra conditions were added (72 false pairs).
# 1. A generic stem frame whose content lives in the passage and options.
#    The stem is long enough (8 non-number words) to pass the scenario floor,
#    so only the masked-options condition keeps this pair from being flagged.
def test_generic_stem_with_different_sentences_not_flagged(tmp_path):
    a = (item(1, "What is the primary purpose of this passage?",
              ["To persuade staff to support a new visiting policy", "To describe the history of the hospital",
               "To explain how to file a complaint", "To compare two nursing schools"], "A")
         + "\n" + item(2, "What is the primary purpose of this passage?",
              ["To entertain readers with a story about a night shift", "To instruct patients on taking medicine",
               "To argue against a proposed bus route", "To report the results of a survey"], "C"))
    rc, out = run(tmp_path, {"02-x.md": a})
    assert rc == 0 and "0 finding(s)" in out, out


# 2. Bare arithmetic drills: the numbers ARE the question, so two drills with
#    different numbers are different items even though they mask identically.
def test_bare_drills_with_different_numbers_not_flagged(tmp_path):
    a = (item(1, "What is 3/8 + 1/4?", ["0.33 (1/3)", "0.5 (1/2)", "0.625 (5/8)", "0.875 (7/8)"], "C")
         + "\n" + item(2, "What is 5/6 - 1/3?", ["0.5 (1/2)", "0.67 (2/3)", "1.17 (7/6)", "1.33 (4/3)"], "A")
         + "\n" + item(3, "Find the mean of: 12, 18, 15, 21, 19.", ["15", "17", "18", "19"], "B")
         + "\n" + item(4, "Find the mean of: 76, 84, 91, 88, 79, 82.", ["80", "82", "83.33", "85"], "C"))
    rc, out = run(tmp_path, {"03-x.md": a})
    assert rc == 0 and "0 finding(s)" in out, out


# The SAME NUMBERS AND ANSWER rule on its own: a heavily reworded copy that
# kept every number and the answer (the rebuilt pump (b) scores only 0.16 on
# the fingerprint Jaccard) is still caught, and the report names the rule.
def test_reworded_copy_with_same_numbers_reported(tmp_path):
    rc, out = probe_pair(tmp_path, "pump", "b")
    assert rc == 1 and "SAME NUMBERS AND ANSWER" in out, out
