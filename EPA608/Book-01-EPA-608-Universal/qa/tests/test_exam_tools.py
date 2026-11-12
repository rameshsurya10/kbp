"""Exam tools (EPA608 Book 1; ported 2026-11-12 from CRCST): tools/fix_exam_sequence.py,
tools/merge_exam.py and tools/banned_targets.py, tested together.

  - fix_exam_sequence (defaults --n 100 --fixed 25 --lo 24 --hi 26) clears a seeded
    repeated window by OPTION SWAPS ONLY: stems are hash-identical, every item keys
    the same option text, the fixed Core lane (Q1-25) is untouched, and the "Why
    not the others:" clauses are relabelled to the three non-key letters.
  - merge_exam joins the four section lanes (core Q1-25, t1 Q26-50, t2 Q51-75,
    t3 Q76-100), writes the h1, the one exam heading and the four section
    dividers, and refuses anything other than exactly 100 stems numbered 1..100
    in order (short, long, duplicated, gapped or out of order), writing nothing.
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


def valid(seq, lo=24, hi=26):
    wins = [tuple(seq[i:i + 4]) for i in range(len(seq) - 3)]
    runs = any(seq[i] == seq[i + 1] == seq[i + 2] for i in range(len(seq) - 2))
    counts = all(lo <= seq.count(c) <= hi for c in "ABCD")
    return not runs and len(wins) == len(set(wins)) and counts


def good_sequence(n=100, seed=7):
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
        seed += 1000
        rng = random.Random(seed)


def item(q, key):
    opts = {c: f"option {c.lower()} of item {q}" for c in "ABCD"}
    others = "; ".join(f"{c} is wrong for item {q} reason {c}" for c in "ABCD" if c != key)
    return (f"**Q{q}.** Stem number {q}?\n\n"
            + "\n".join(f"{c}. {opts[c]}" for c in "ABCD")
            + f"\n\n### Answer key\n**Q{q}: {key}** — Correct: item {q} key. Why not the others: {others}.\n\n"
            "<!-- TAG: t2 | OUTLINE: II.3 -->\n")


def exam(keys):
    return "# Universal Practice Exam 1\n\n## Universal Practice Exam 1 (100 questions)\n\n" + "\n".join(
        item(i + 1, k) for i, k in enumerate(keys))


def stems(text):
    return [l for l in text.split("\n") if l.startswith("**Q") and re.match(r"^\*\*Q\d+\.\*\*", l)]


def keyed_text(text):
    out = {}
    for m in re.finditer(r"^\*\*Q(\d+):\s*([A-D])\*\*", text, re.M):
        q, k = int(m.group(1)), m.group(2)
        out[q] = re.search(rf"^{k}\. (.*)$", text.split(f"**Q{q}.**")[1], re.M).group(1)
    return out


def test_defaults_are_epa608_values():
    a = fes.parse_args(["x.md"])
    assert (a.n, a.fixed, a.lo, a.hi) == (100, 25, 24, 26)
    a = fes.parse_args(["x.md", "--n", "150", "--fixed", "75", "--lo", "36", "--hi", "39"])
    assert (a.n, a.fixed, a.lo, a.hi) == (150, 75, 36, 39)


def test_seeded_seam_window_cleared_by_swaps_only(tmp_path):
    keys = good_sequence()
    keys[60:64] = keys[0:4]                      # repeat Q1-4's window inside the free lanes
    assert not valid(keys)
    p = tmp_path / "13-practice-exam-2.md"
    p.write_text(exam(keys))
    before = p.read_text()
    r = subprocess.run([sys.executable, str(FIX), str(p), "--apply"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and "Traceback" not in r.stderr, r.stdout + r.stderr
    after = p.read_text()
    new_keys = [k for _, k in sorted((int(q), k) for q, k in
                                      re.findall(r"^\*\*Q(\d+):\s*([A-D])\*\*", after, re.M))]
    assert valid(new_keys)
    assert new_keys[:25] == keys[:25]           # the fixed Core lane is untouched
    # stems hash-identical, and every item still keys the same option TEXT
    h = lambda t: hashlib.sha256("\n".join(stems(t)).encode()).hexdigest()
    assert h(before) == h(after)
    assert keyed_text(before) == keyed_text(after)
    # "Why not the others" clauses name exactly the three non-key letters, sorted
    for m in re.finditer(r"^\*\*Q(\d+):\s*([A-D])\*\*.*Why not the others: (.*)\.$", after, re.M):
        letters = [c[0] for c in m.group(3).split("; ")]
        assert letters == sorted(set("ABCD") - {m.group(2)}), m.group(0)


def test_already_valid_needs_no_change(tmp_path):
    p = tmp_path / "12-practice-exam-1.md"
    p.write_text(exam(good_sequence(seed=3)))
    r = subprocess.run([sys.executable, str(FIX), str(p)], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and r.stdout.startswith("0 change"), r.stdout + r.stderr


def test_all_numeric_items_are_frozen(tmp_path):
    """An item whose four options are numbers with a unit keeps its key letter (ITEM-FORMAT 1b)."""
    text = exam(good_sequence(seed=5))
    text = re.sub(r"^([A-D])\. option [a-d] of item 90$", lambda m: f"{m.group(1)}. {' ABCD'.index(m.group(1)) * 5} lb",
                  text, flags=re.M)
    assert fes.numeric_items(text) == {90}
    for units in ("500 microns", "10 inches of Hg", "25 mm Hg absolute", "130 °F", "15 lb", "200 pounds",
                  "30 days", "3 years", "20%", "10 percent", "0 psig", "355 psia"):
        assert fes.NUMERIC_OPT.match(units), units
    assert not fes.NUMERIC_OPT.match("liquid first, then vapor")


# ---- merge_exam ------------------------------------------------------------
MERGE = TOOLS / "merge_exam.py"
LANES = {"core": (1, 25, "C.6"), "t1": (26, 50, "I.2"), "t2": (51, 75, "II.4"), "t3": (76, 100, "III.5")}


def lane(name, first=None, last=None, heading=True):
    lo, hi, code = LANES[name]
    first, last = first or lo, last or hi
    out = ["<!-- drafting-notes: lane draft, exam task -->", ""]
    if heading:
        out += ["# Universal Practice Exam draft", "", "## Lane (25 questions)", "", "### Draft section", ""]
    for i in range(first, last + 1):
        out += [f"**Q{i}.** Stem {i}?", "", "A. a", "B. b", "C. c", "D. d", "",
                "### Answer key", f"**Q{i}: A** — rationale.", "", f"<!-- TAG: {name} | OUTLINE: {code} -->", ""]
    return "\n".join(out)


def merge(tmp_path, exam, lanes=None, **override):
    d = tmp_path / "drafts"
    d.mkdir()
    texts = lanes or {k: lane(k) for k in LANES}
    texts.update(override)
    for k, t in texts.items():
        if t is not None:
            (d / f"exam{exam}-{k}.md").write_text(t)
    out = tmp_path / "out.md"
    r = subprocess.run([sys.executable, str(MERGE), "--exam", str(exam), "--drafts", str(d), "--out", str(out)],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr, (out.read_text() if out.exists() else "")


def test_merge_exam_1(tmp_path):
    rc, out, text = merge(tmp_path, 1)
    assert rc == 0, out
    assert len(re.findall(r"^# ", text, re.M)) == 1 and text.startswith("# Universal Practice Exam 1\n")
    assert re.findall(r"^## .*$", text, re.M) == ["## Universal Practice Exam 1 (100 questions)"]
    assert re.findall(r"^### Section.*$", text, re.M) == [
        "### Section 1: Core (Questions 1-25)", "### Section 2: Type I (Questions 26-50)",
        "### Section 3: Type II (Questions 51-75)", "### Section 4: Type III (Questions 76-100)"]
    assert "### Draft section" not in text and "## Lane" not in text   # draft headings stripped
    stems = [int(n) for n in re.findall(r"^\*\*Q(\d+)\.\*\*", text, re.M)]
    assert stems == list(range(1, 101))
    assert "lane draft, exam task" not in text          # the drafts' own notes are stripped


def test_merged_exam_passes_exam_sections_structure(tmp_path):
    rc, out, text = merge(tmp_path, 3)
    assert rc == 0, out
    p = tmp_path / "14-practice-exam-3.md"
    p.write_text(text)
    r = subprocess.run([sys.executable, str(TOOLS.parent / "qa" / "exam_sections.py"), str(p)],
                       capture_output=True, text=True)
    # every key is A in the fixture, so only the sequence gate may fail -- never the structure
    assert "section dividers" not in r.stdout and "h1" not in r.stdout and "heading" not in r.stdout, r.stdout
    assert "items 100/100" in r.stdout, r.stdout


def test_merge_exam_2_heading(tmp_path):
    rc, out, text = merge(tmp_path, 2, {k: lane(k, heading=False) for k in LANES})
    assert rc == 0, out
    assert "## Universal Practice Exam 2 (100 questions)" in text


def test_lane_must_be_numbered_in_its_range(tmp_path):
    rc, out, _ = merge(tmp_path, 1, t1=lane("t1", 1, 25))
    assert rc == 1, out


def test_wrong_total_fails(tmp_path):
    rc, out, _ = merge(tmp_path, 1, t3=lane("t3", 76, 99))
    assert rc == 1, out


def test_missing_lane_fails(tmp_path):
    rc, out, text = merge(tmp_path, 1, t2=None)
    assert rc != 0 and text == "", out


def test_default_output_names():
    assert me.OUT_NAME == {1: "12-practice-exam-1.md", 2: "13-practice-exam-2.md", 3: "14-practice-exam-3.md"}
    assert me.ITEMS == 100 and not hasattr(me, "MINUTES")


def test_tag_counts_reported_by_section(tmp_path):
    rc, out, _ = merge(tmp_path, 1)
    assert rc == 0 and "'core': 25" in out and "'t3': 25" in out, out


def test_duplicate_numbers_rejected(tmp_path):
    # 100 stems, but Q50 twice and no Q51
    rc, out, _ = merge(tmp_path, 1, t2=lane("t2", 50, 74))
    assert rc == 1, out


def test_gap_rejected(tmp_path):
    rc, out, _ = merge(tmp_path, 1, t3=lane("t3", 77, 101))
    assert rc == 1, out


def test_out_of_order_rejected(tmp_path):
    rc, out, _ = merge(tmp_path, 2, core=lane("t1"), t1=lane("core"))
    assert rc == 1, out


def test_refusal_writes_nothing(tmp_path):
    rc, out, text = merge(tmp_path, 1, t3=lane("t3", 76, 99))
    assert rc == 1 and text == "", out


# ---- banned_targets --------------------------------------------------------

def test_banned_prefixes():
    assert bt.CHAPTERS == [f"{n:02d}" for n in range(2, 12)]
    assert bt.EXAMS == ["12", "13", "14"]


def chapter_item(q, key, texts):
    opts = "\n".join(f"{L}. {t}" for L, t in zip("ABCD", texts))
    return (f"**Q{q}.** Which recovery step fits scenario {q}?\n\n{opts}\n\n### Answer key\n"
            f"**Q{q}: {key}** — Correct: reason. Why not the others: the rest are wrong.\n\n"
            f"<!-- TAG: t2 | OUTLINE: II.3 | TEACH: ch10-liquid-first -->\n\n")


def banned(tmp_path, *extra):
    m = tmp_path / "manuscript"
    m.mkdir()
    texts = ["recover liquid first", "chill the recovery cylinder", "heat the system", "wait for a pressure rise"]
    (m / "10-type-ii-recovery-safety.md").write_text(
        "# Chapter 10\n\n" + "".join(chapter_item(q, k, texts) for q, k in enumerate("ABCDCB", 1)))
    (m / "12-practice-exam-1.md").write_text("# Universal Practice Exam 1\n\n" + chapter_item(1, "D", texts))
    r = subprocess.run([sys.executable, str(TOOLS / "banned_targets.py"), "--manuscript", str(m), *extra],
                       capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def test_banned_targets_prints_keyed_text_not_letters(tmp_path):
    rc, out = banned(tmp_path)
    assert rc == 0, out
    assert "6 items" in out and "heat the system" in out and "chill the recovery cylinder" in out
    assert not re.search(r"\*\*Q\d+:\s*[A-D]\*\*", out), out           # no key line
    assert not re.search(r"(?<![\w-])[A-D](?![\w-])", out), out          # no bare letter anywhere
    assert "12-practice-exam-1.md" not in out                            # exams only with --exams


def test_banned_targets_with_exams(tmp_path):
    rc, out = banned(tmp_path, "--exams")
    assert rc == 0 and "12-practice-exam-1.md" in out and "wait for a pressure rise" in out, out
    assert not re.search(r"(?<![\w-])[A-D](?![\w-])", out), out
