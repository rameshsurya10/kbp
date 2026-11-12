"""Exam tools (CRCST Book 1; ported 2026-11-03 from CCMA): tools/fix_exam_sequence.py,
tools/merge_exam.py and tools/banned_targets.py, tested together.

  - fix_exam_sequence (defaults --n 150 --fixed 75) clears a seeded repeated window at the
    seam by OPTION SWAPS ONLY: stems are hash-identical, every item keys the
    same option text, the fixed half is untouched, and the "Why not the
    others:" clauses are relabelled to the three non-key letters.
  - merge_exam refuses anything other than exactly 150 stems numbered 1..150 in
    order (short, long, duplicated, gapped or out of order), and writes nothing.
  - banned_targets prints each chapter item's stem and KEYED OPTION TEXT, never
    a key letter (CONVENTIONS: reports never print key letters).
(Consolidates Task 1's test_fix_exam_sequence.py, test_merge_exam.py and
test_banned_targets.py.)
"""
import hashlib
import pathlib
import random
import re
import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[2] / "tools"
sys.path.insert(0, str(TOOLS))
import fix_exam_sequence as fes  # noqa: E402
import merge_exam as me  # noqa: E402
import banned_targets as bt  # noqa: E402

# ---- fix_exam_sequence -----------------------------------------------------
FIX = TOOLS / "fix_exam_sequence.py"


def valid(seq, lo=36, hi=39):
    wins = [tuple(seq[i:i + 4]) for i in range(len(seq) - 3)]
    runs = any(seq[i] == seq[i + 1] == seq[i + 2] for i in range(len(seq) - 2))
    counts = all(lo <= seq.count(c) <= hi for c in "ABCD")
    return not runs and len(wins) == len(set(wins)) and counts


def good_sequence(n=150, seed=7):
    rng = random.Random(seed)
    while True:
        seq = []
        for _ in range(n):
            choices = [c for c in "ABCD"
                       if not (len(seq) >= 2 and seq[-1] == seq[-2] == c)
                       and (len(seq) < 3 or tuple(seq[-3:] + [c]) not in
                            {tuple(seq[i:i + 4]) for i in range(len(seq) - 3)})]
            if not choices:
                break
            seq.append(rng.choice(choices))
        if len(seq) == n and valid(seq):
            return seq


def item(q, key):
    opts = {c: f"option {c.lower()} of item {q}" for c in "ABCD"}
    others = "; ".join(f"{c} is wrong for item {q} reason {c}" for c in "ABCD" if c != key)
    return (f"**Q{q}.** Stem number {q}?\n\n"
            + "\n".join(f"{c}. {opts[c]}" for c in "ABCD")
            + f"\n\n### Answer key\n**Q{q}: {key}** — Correct: item {q} key. Why not the others: {others}.\n\n"
            "<!-- TAG: s3 | OUTLINE: 3.V.C -->\n")


def exam(keys):
    return "# Practice Exam 1\n\n## Practice Exam 1 (150 questions, 180 minutes)\n\n" + "\n".join(
        item(i + 1, k) for i, k in enumerate(keys))


def stems(text):
    return [l for l in text.split("\n") if l.startswith("**Q") and re.match(r"^\*\*Q\d+\.\*\*", l)]


def keyed_text(text):
    out = {}
    for m in re.finditer(r"^\*\*Q(\d+):\s*([A-D])\*\*", text, re.M):
        q, k = int(m.group(1)), m.group(2)
        out[q] = re.search(rf"^{k}\. (.*)$", text.split(f"**Q{q}.**")[1], re.M).group(1)
    return out


def test_defaults_are_crcst_values():
    a = fes.parse_args(["x.md"])
    assert (a.n, a.fixed, a.lo, a.hi) == (150, 75, 36, 39)
    a = fes.parse_args(["x.md", "--n", "100", "--fixed", "50", "--lo", "24", "--hi", "26"])
    assert (a.n, a.fixed, a.lo, a.hi) == (100, 50, 24, 26)


def test_seeded_seam_window_cleared_by_swaps_only(tmp_path):
    keys = good_sequence()
    keys[80:84] = keys[0:4]                      # repeat Q1-4's window inside the free half
    assert not valid(keys)
    p = tmp_path / "16-practice-exam-2.md"
    p.write_text(exam(keys))
    before = p.read_text()
    r = subprocess.run([sys.executable, str(FIX), str(p), "--apply"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and "Traceback" not in r.stderr, r.stdout + r.stderr
    after = p.read_text()
    new_keys = [k for _, k in sorted((int(q), k) for q, k in
                                      re.findall(r"^\*\*Q(\d+):\s*([A-D])\*\*", after, re.M))]
    assert valid(new_keys)
    assert new_keys[:75] == keys[:75]           # the fixed half is untouched
    # stems hash-identical, and every item still keys the same option TEXT
    h = lambda t: hashlib.sha256("\n".join(stems(t)).encode()).hexdigest()
    assert h(before) == h(after)
    assert keyed_text(before) == keyed_text(after)
    # "Why not the others" clauses name exactly the three non-key letters, sorted
    for m in re.finditer(r"^\*\*Q(\d+):\s*([A-D])\*\*.*Why not the others: (.*)\.$", after, re.M):
        letters = [c[0] for c in m.group(3).split("; ")]
        assert letters == sorted(set("ABCD") - {m.group(2)}), m.group(0)


def test_already_valid_needs_no_change(tmp_path):
    p = tmp_path / "15-practice-exam-1.md"
    p.write_text(exam(good_sequence(seed=3)))
    r = subprocess.run([sys.executable, str(FIX), str(p)], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and r.stdout.startswith("0 change"), r.stdout + r.stderr


def test_all_numeric_items_are_frozen(tmp_path):
    """An item whose four options are numbers with a unit keeps its key letter (ITEM-FORMAT 1b)."""
    text = exam(good_sequence(seed=5))
    text = re.sub(r"^([A-D])\. option [a-d] of item 90$", lambda m: f"{m.group(1)}. {' ABCD'.index(m.group(1)) * 0.5} mL",
                  text, flags=re.M)
    assert fes.numeric_items(text) == {90}
    for units in ("270 °F", "132 °C", "4 minutes", "25 lb", "18 inches", "35%", "27 psi", "10 air changes per hour"):
        assert fes.NUMERIC_OPT.match(units), units
    assert not fes.NUMERIC_OPT.match("gravity displacement")


# ---- merge_exam ------------------------------------------------------------
MERGE = TOOLS / "merge_exam.py"


def half(first, last, heading=True):
    out = ["<!-- drafting-notes: part draft, Task 18 -->", ""]
    if heading:
        out += ["# Practice Exam draft", "", "## Part (75 questions)", ""]
    for i in range(first, last + 1):
        out += [f"**Q{i}.** Stem {i}?", "", "A. a", "B. b", "C. c", "D. d", "",
                "### Answer key", f"**Q{i}: A** — rationale.", "", "<!-- TAG: s3 | OUTLINE: 3.V.C -->", ""]
    return "\n".join(out)


def merge(tmp_path, exam, a, b):
    d = tmp_path / "drafts"
    d.mkdir()
    (d / f"exam{exam}-a.md").write_text(a)
    (d / f"exam{exam}-b.md").write_text(b)
    out = tmp_path / "out.md"
    r = subprocess.run([sys.executable, str(MERGE), "--exam", str(exam), "--drafts", str(d), "--out", str(out)],
                       capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout, (out.read_text() if out.exists() else "")


def test_merge_exam_1(tmp_path):
    rc, out, text = merge(tmp_path, 1, half(1, 75), half(76, 150))
    assert rc == 0, out
    assert len(re.findall(r"^# ", text, re.M)) == 1 and text.startswith("# Practice Exam 1\n")
    assert re.findall(r"^## .*$", text, re.M) == ["## Practice Exam 1 (150 questions, 180 minutes)"]
    stems = [int(n) for n in re.findall(r"^\*\*Q(\d+)\.\*\*", text, re.M)]
    assert stems == list(range(1, 151))
    assert "part draft, Task 18" not in text          # the drafts' own notes are stripped


def test_merge_exam_2_heading(tmp_path):
    rc, out, text = merge(tmp_path, 2, half(1, 75, heading=False), half(76, 150, heading=False))
    assert rc == 0, out
    assert "## Practice Exam 2 (150 questions, 180 minutes)" in text


def test_part_b_must_continue_numbering(tmp_path):
    rc, out, _ = merge(tmp_path, 1, half(1, 75), half(1, 75))
    assert rc == 1, out


def test_wrong_total_fails(tmp_path):
    rc, out, _ = merge(tmp_path, 1, half(1, 75), half(76, 149))
    assert rc == 1, out


def test_75_items_rejected(tmp_path):
    rc, out, _ = merge(tmp_path, 1, half(1, 38), half(39, 75))
    assert rc == 1, out


def test_default_output_names():
    assert me.OUT_NAME == {1: "15-practice-exam-1.md", 2: "16-practice-exam-2.md"}
    assert me.ITEMS == 150 and me.MINUTES == 180


def test_tag_counts_reported_by_section(tmp_path):
    rc, out, _ = merge(tmp_path, 1, half(1, 75), half(76, 150))
    assert rc == 0 and "'s3': 150" in out, out


def test_duplicate_numbers_rejected(tmp_path):
    # 1..75 then 75..149: 150 stems, but Q75 twice and no Q150
    rc, out, _ = merge(tmp_path, 1, half(1, 75), half(75, 149))
    assert rc == 1, out


def test_gap_rejected(tmp_path):
    rc, out, _ = merge(tmp_path, 1, half(1, 75), half(77, 151))
    assert rc == 1, out


def test_out_of_order_rejected(tmp_path):
    rc, out, _ = merge(tmp_path, 2, half(76, 150), half(1, 75))
    assert rc == 1, out


def test_refusal_writes_nothing(tmp_path):
    rc, out, text = merge(tmp_path, 1, half(1, 75), half(76, 149))
    assert rc == 1 and text == "", out


# ---- banned_targets --------------------------------------------------------

def test_banned_prefixes():
    assert bt.CHAPTERS == [f"{n:02d}" for n in range(2, 15)]
    assert bt.EXAMS == ["15", "16"]


def chapter_item(q, key, texts):
    opts = "\n".join(f"{L}. {t}" for L, t in zip("ABCD", texts))
    return (f"**Q{q}.** Which cycle fits scenario {q}?\n\n{opts}\n\n### Answer key\n"
            f"**Q{q}: {key}** — Correct: reason. Why not the others: the rest are wrong.\n\n"
            f"<!-- TAG: s4 | OUTLINE: 4.IV.E | TEACH: ch09-cycle-types -->\n\n")


def banned(tmp_path, *extra):
    m = tmp_path / "manuscript"
    m.mkdir()
    texts = ["gravity displacement cycle", "dynamic air removal cycle", "extended cycle", "immediate use cycle"]
    (m / "09-steam-sterilization.md").write_text(
        "# Chapter 9\n\n" + "".join(chapter_item(q, k, texts) for q, k in enumerate("ABCDCB", 1)))
    (m / "15-practice-exam-1.md").write_text("# Practice Exam 1\n\n" + chapter_item(1, "D", texts))
    r = subprocess.run([sys.executable, str(TOOLS / "banned_targets.py"), "--manuscript", str(m), *extra],
                       capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def test_banned_targets_prints_keyed_text_not_letters(tmp_path):
    rc, out = banned(tmp_path)
    assert rc == 0, out
    assert "6 items" in out and "extended cycle" in out and "dynamic air removal cycle" in out
    assert not re.search(r"\*\*Q\d+:\s*[A-D]\*\*", out), out           # no key line
    assert not re.search(r"(?<![\w-])[A-D](?![\w-])", out), out          # no bare letter anywhere
    assert "15-practice-exam-1.md" not in out                            # exams only with --exams


def test_banned_targets_with_exams(tmp_path):
    rc, out = banned(tmp_path, "--exams")
    assert rc == 0 and "15-practice-exam-1.md" in out and "immediate use cycle" in out, out
    assert not re.search(r"(?<![\w-])[A-D](?![\w-])", out), out
