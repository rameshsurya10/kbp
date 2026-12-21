"""Practice Exams 1 and 2 — 32 picture questions (16 per exam), Part B style.

Run from the book folder:  python3 img/examdrills.py
  -> images/diagrams/ex1-01.png ... ex1-16.png, ex2-01.png ... ex2-16.png
  -> images/diagrams/exam-drills-answers.json

The pictures are drawn by the chapter drill code (gauges, fillets, fitup, grooves, strips,
bends) so every exam picture looks like the tools the reader practised on. Those drill
functions name their files and corner tags after their chapter, so `exam_output()` points
the module's `save`/`tag` hooks at the exam name and the neutral "E1-01" tag for the one
call. Nothing in those files is edited.

Every value below is new: no exam picture repeats a chapter drill (checked at run time
against the chapter answer files). The PS-1 verdict for every drill is computed by the
chapter rule functions from the same constants, and asserted against the designed verdict.
"""
import json
import math
from contextlib import contextmanager
from fractions import Fraction as F

import bends
import fillets
import fitup
import gauges
import grooves
import strips
from style import OUT_DIR, save as style_save

ANSWERS_FILE = OUT_DIR / "exam-drills-answers.json"
CHAPTER_ANSWERS = "ch0[4-9]-*-answers.json"
THROAT_FACTOR = fillets.THROAT_FACTOR           # PS-1 6.7 concave rule (0.707)
US_ALLOW = fillets.US_ALLOW                     # PS-1 6.6(a) 1/16 in.
SCRATCH_ID = "exam"                             # chapter id used only inside the redirect


# ================================================================== output redirect
@contextmanager
def patched(mod, **attrs):
    """Temporarily replace module attributes; always restores them."""
    old = {k: getattr(mod, k) for k in attrs}
    for k, v in attrs.items():
        setattr(mod, k, v)
    try:
        yield
    finally:
        for k, v in old.items():
            setattr(mod, k, v)


def exam_output(mod, name, tag_text, **extra):
    """Make one chapter drill call write `name`.png with the neutral `tag_text`."""
    hooks = dict(extra)
    if hasattr(mod, "save"):
        hooks["save"] = lambda fig, _chapter_name: style_save(fig, name)
    if hasattr(mod, "_tag"):                          # fitup / grooves: _tag(name) -> text
        hooks["_tag"] = lambda _chapter_name: tag_text
    if hasattr(mod, "tag"):                           # gauges / fillets / drill_kit style
        orig = mod.tag
        hooks["tag"] = lambda target, _text, *a, **k: orig(target, tag_text, *a, **k)
    return patched(mod, **hooks)


def word(ok):
    return {True: "ACCEPT", False: "REJECT", None: "CONDITIONAL"}[ok]


def size_verdict(nominal, size):
    """PS-1 6.6 for a measured fillet size (smaller leg) against the nominal size."""
    under = nominal - size
    if under <= 0:
        return (f"ACCEPT - PS-1 6.6: size {fillets.frac(size)} in. >= nominal "
                f"{fillets.frac(nominal)} in. (oversize acceptable, 6.6(c))")
    if under <= US_ALLOW:
        return (f"CONDITIONAL - PS-1 6.6(a)/(b): {fillets.frac(under)} in. under nominal "
                f"{fillets.frac(nominal)} in.; acceptable only over <= 10% of the weld length "
                "and never within 2 in. of either end")
    return (f"REJECT - PS-1 6.6(a): size {fillets.frac(size)} in. is {fillets.frac(under)} in. "
            f"under nominal {fillets.frac(nominal)} in. (more than 1/16 in.)")


# ================================================================== drill builders
# Each builder draws one picture and returns {"shows", "reading", "ps1", "notes"}.
def b_fillet_gauge(name, tg, legs, blades, nominal, kind="convex", throat=None):
    spec = {"id": SCRATCH_ID, "kind": kind, "legs": legs, "blades": blades}
    if throat is not None:
        spec["throat"] = throat
    with exam_output(gauges, name, tg, FG_DRILLS=[spec]):
        gauges.fillet_drills()
    rec = gauges.ANSWERS.pop(f"ch05-fg-{SCRATCH_ID}.png")
    if kind == "convex":
        ps1 = size_verdict(nominal, min(legs))
    else:
        need = THROAT_FACTOR * float(nominal)
        ok = throat >= need
        ps1 = (f"{word(ok)} - PS-1 6.7 concave rule: actual throat {throat:.4f} in. vs 0.707 x "
               f"{fillets.frac(nominal)} = {need:.4f} in."
               + (" (exactly at the limit)" if abs(throat - need) < 1e-3 else ""))
    notes = (f"Question must state the nominal (drawing) size: {fillets.frac(nominal)} in. "
             + rec["notes"])
    return {"shows": "fillet weld gauge on a T-joint: " + rec["shows"],
            "reading": rec["reading"], "ps1": ps1, "notes": notes}


def _fillets_call(fn, prefix, name, tg, *args):
    with exam_output(fillets, name, tg):
        ok = fn(99, *args)
    rec = fillets.ANSWERS.pop(f"ch06-{prefix}-99.png")
    rec["ps1"] = f"{word(ok)} - {rec['ps1']}"
    return rec, ok


def b_convexity(name, tg, w, c):
    rec, _ = _fillets_call(fillets.drill_convexity, "cx", name, tg, w, c)
    rec["notes"] += " Nothing for the question to state: W and C are both read."
    return rec


def b_size_t(name, tg, nominal, a, b):
    rec, _ = _fillets_call(fillets.drill_size_t, "sz", name, tg, nominal, a, b)
    rec["ps1"] = size_verdict(nominal, min(a, b))
    rec["notes"] += f" Nominal {fillets.frac(nominal)} in. is printed in the picture."
    return rec


def b_size_concave(name, tg, nominal, legs, thr):
    rec, _ = _fillets_call(fillets.drill_size_concave, "sz", name, tg, nominal, legs, thr)
    rec["notes"] += (f" Nominal {fillets.frac(nominal)} in. and the measured legs are printed "
                     "in the picture (legs at or over nominal are the trap).")
    return rec


def b_undercut_section(name, tg, depth):
    rec, _ = _fillets_call(fillets.drill_undercut_section, "uc", name, tg, depth)
    rec["notes"] += " No length is needed: over 1/16 in. rejects at any length."
    return rec


def b_undercut_strip(name, tg, length, segs, note):
    rec, _ = _fillets_call(fillets.drill_undercut_strip, "uc", name, tg, length, segs)
    rec["notes"] += " " + note
    return rec


def b_undersize_strip(name, tg, length, zones, note):
    rec, _ = _fillets_call(fillets.drill_undersize_strip, "us", name, tg, length, zones)
    rec["notes"] += " " + note
    return rec


def b_bridge_cam_undercut(name, tg, n32):
    spec = {"id": SCRATCH_ID, "mode": "undercut", "n32": n32}
    with exam_output(gauges, name, tg, BC_DRILLS=[spec]):
        gauges.bridge_cam_drills()
    rec = gauges.ANSWERS.pop(f"ch05-bc-{SCRATCH_ID}.png")
    rec["notes"] += " No length is needed: over 1/16 in. rejects at any length."
    return rec


def b_taper_root(name, tg, n32, wps):
    spec = {"id": SCRATCH_ID, "mode": "root", "n32": n32, "wps": wps}
    with exam_output(gauges, name, tg, HL_DRILLS=[spec]):
        gauges.hilo_drills()
    rec = gauges.ANSWERS.pop(f"ch05-hl-{SCRATCH_ID}.png")
    rec["notes"] += f" WPS root opening {gauges.frac(wps)} in. is printed in the picture."
    return rec


def b_caliper(name, tg, unit, value, win):
    spec = {"id": SCRATCH_ID, "unit": unit, "value": value, "win": win}
    with exam_output(gauges, name, tg, CAL_DRILLS=[spec]):
        gauges.caliper_drills()
    return gauges.ANSWERS.pop(f"ch05-cal-{SCRATCH_ID}.png")


def b_rule(name, tg, feature, start, length, spec_len=None):
    spec = {"id": SCRATCH_ID, "feature": feature, "start": start, "length": length}
    with exam_output(gauges, name, tg, RULE_DRILLS=[spec]):
        gauges.rule_drills()
    rec = gauges.ANSWERS.pop(f"ch05-rule-{SCRATCH_ID}.png")
    rec["notes"] = "How to read: " + rec["notes"] + "."
    if feature == "segment":
        ok = length >= spec_len
        rec["ps1"] = (f"{word(ok)} - PS-1 6.13: measured {gauges.frac(length)} in. vs specified "
                      f"segment length {gauges.frac(spec_len)} in.")
        rec["notes"] += (f" Question must state the specified segment length: "
                         f"{gauges.frac(spec_len)} in.")
    elif feature == "face":
        rec["ps1"] = "n/a - " + rec["ps1"]
        rec["notes"] += " Use to ask for W and/or the 6.7 convexity limit that W sets."
    return rec


def b_groove_face(name, tg, h):
    with exam_output(grooves, name, tg):
        grooves.drill_face(name, h)
    reading = (f"face reinforcement = {grooves.frac(h)} in." if h > 0 else
               f"weld face {grooves.frac(-h)} in. below the plate surface (underfill)")
    return {"shows": "plate groove weld in section (3/8 in. plates); rule with 1/32 in. "
                     "graduations, zero at the plate surface",
            "reading": reading, "ps1": grooves.face_verdict(h),
            "notes": "Face (6.8) question only; the small root bead is not measured and PS-1 "
                     "has no plate-root rule."}


def b_pipe_conc(name, tg, c, cap):
    with exam_output(grooves, name, tg):
        grooves.drill_conc(name, c, cap)
    T = grooves.T
    total = T + cap - c
    return {"shows": "pipe groove weld, longitudinal section, ID at the bottom, root concavity; "
                     "rule zero at the ID, projection lines from the top of the concavity and "
                     "the top of the cap",
            "reading": f"concavity = {grooves.frac(c)} in.; top of cap reads "
                       f"{grooves.frac(T + cap)} in.; weld thickness = {grooves.frac(T + cap)} "
                       f"- {grooves.frac(c)} = {grooves.frac(total)} in.; wall "
                       f"{grooves.frac(T)} in.",
            "ps1": grooves.conc_verdict(c, cap),
            "notes": "Wall thickness 3/8 in. is printed in the picture. Ask for the concavity, "
                     "the weld thickness, or the 6.9(b) verdict."}


def b_angle(name, tg, a_l, a_r):
    with exam_output(fitup, name, tg):
        fitup.drill_angle(name, a_l, a_r)
    return {"shows": "WPS-01 single-V fit-up with backing; arc scale (1° graduations, 0° = "
                     "vertical) centered where the extended bevel faces meet",
            "reading": f"left bevel {a_l}°, right bevel {a_r}°; groove angle {a_l + a_r}°",
            "ps1": fitup.angle_verdict(a_l + a_r),
            "notes": "Question must say the joint is to WPS-01 (Exhibit B-1, 45° groove). "
                     "Groove angle = sum of the two bevel readings."}


def b_fillet_gap(name, tg, gap, leg):
    with exam_output(fitup, name, tg):
        fitup.drill_fillet(name, gap, leg)
    return {"shows": f"T-joint fit-up before welding, {fitup.frac(leg)} in. fillet required both "
                     "sides (printed); rule with 1/32 in. graduations, zero on the base plate",
            "reading": f"root gap = {fitup.frac(gap)} in.",
            "ps1": fitup.gap_verdict(gap, leg),
            "notes": "Ask for the gap, the 4.3 action, or the leg size now required."}


def b_offset(name, tg, t1, t2, off):
    with exam_output(fitup, name, tg):
        fitup.drill_offset(name, t1, t2, off)
    return {"shows": f"butt joint fit-up, {fitup.frac(t1)} in. and {fitup.frac(t2)} in. plates "
                     "(labeled), lower surfaces offset; rule 1/32 in. graduations",
            "reading": f"offset = {fitup.frac(off)} in. ({off:.4g} in.)",
            "ps1": fitup.offset_verdict(t1, t2, off),
            "notes": "Plate thicknesses are printed. 10% of the thinner plate governs when it "
                     "is smaller than 1/8 in."}


def b_strip(name, tg, dr):
    with exam_output(strips, name, tg):
        _, rec = strips.drill(dict(dr, id=SCRATCH_ID))
    return rec


def b_bend(name, tg, openings, note):
    with exam_output(bends, name, tg):
        _, rec = bends.drill({"id": SCRATCH_ID, "open": openings, "note": note})
    return rec


# ================================================================== the two exams
# (builder, args, designed verdict word at the start of "ps1")
P, OP = strips.P, bends.Op
EXAM = {
    "ex1": [
        (b_fillet_gauge, ((F(3, 8), F(1, 4)), [F(3, 8)], F(3, 8)), "REJECT"),
        (b_fillet_gauge, ((F(3, 8), F(3, 8)), [F(5, 16)], F(5, 16), "concave",
                          0.3125 / math.sqrt(2)), "ACCEPT"),
        (b_size_t, (F(3, 8), F(7, 16), F(3, 8)), "ACCEPT"),
        (b_convexity, (F(5, 8), F(1, 8)), "ACCEPT"),
        (b_convexity, (F(5, 16), F(3, 32)), "REJECT"),
        (b_undercut_section, (F(1, 8),), "REJECT"),
        (b_undercut_strip, (F(20), [(F(2), F(5, 2), F(1, 16)), (F(6), F(8), F(1, 32)),
                                    (F(23, 2), F(12), F(1, 16)), (F(15), F(16), F(1, 16))],
                            "Sliding-window trap: the first 12 in. holds exactly 1 in. (looks "
                            "acceptable) but the window from 8 to 20 in. holds 1-1/2 in."),
         "REJECT"),
        (b_undersize_strip, (F(22), [(F(5), F(13, 2), F(1, 16)), (F(14), F(29, 2), F(1, 16))],
                             "Question must state the nominal size is the drawing size and "
                             "that these are the only undersize zones."), "ACCEPT"),
        (b_groove_face, (7 / 32,), "REJECT"),
        (b_pipe_conc, (1 / 16, 1 / 16), "ACCEPT"),
        (b_angle, (18, 21), "REJECT"),
        (b_fillet_gap, (5 / 32, 3 / 8), "ACCEPT ONLY WITH LARGER WELD"),
        (b_strip, ({"kind": "pores", "weld": "fillet", "length": 5,
                    "pores": [P("0.75", "1/16"), P("2.25", "3/32"), P("2.625", "3/32"),
                              P("3.0", "1/16"), P("2.5", strips.TINY), P("2.75", strips.TINY),
                              P("4.25", strips.TINY)],
                    "note": "Exactly at the limit: the 1 in. from 2-1/4 to 3-1/4 in. holds "
                            "1/4 in.; the 1/64 in. pores are not counted (6.5(b))."},),
         "ACCEPT"),
        (b_bend, ([OP(2.45, 1.2, "1/8"), OP(2.95, 1.05, "1/8", "v"), OP(2.7, 0.6, "1/16"),
                   OP(3.05, 0.3, "1/32"), OP(2.4, 0.75, "1/32"),
                   OP(2.6, bends.SPEC_W, "3/16", "v", "corner")],
                  "1/32-1/8 in. openings total exactly 3/8 in. (7.2(b) rejects only MORE than "
                  "3/8 in.); the plain corner crack is judged by 7.2(c) and not added."),
         "ACCEPT"),
        (b_caliper, ("in", 0.647, (3, 4)), "n/a"),
        (b_rule, ("segment", F(1), F(31, 16), F(2)), "REJECT"),
    ],
    "ex2": [
        (b_fillet_gauge, ((F(1, 4), F(1, 4)), [F(3, 16), F(1, 4), F(5, 16)], F(1, 4)),
         "ACCEPT"),
        (b_size_concave, (F(1, 4), F(5, 16), F(5, 32)), "REJECT"),
        (b_size_t, (F(3, 8), F(5, 16), F(1, 2)), "CONDITIONAL"),
        (b_convexity, (F(15, 16), F(3, 16)), "ACCEPT"),
        (b_convexity, (F(9, 16), F(5, 32)), "REJECT"),
        (b_bridge_cam_undercut, (5,), "REJECT"),
        (b_undercut_strip, (F(12), [(F(1), F(7, 4), F(1, 16)), (F(4), F(7), F(1, 32)),
                                    (F(9), F(37, 4), F(1, 16))],
                            "At the limit: 3/4 + 1/4 = 1 in. of over-1/32 undercut; the 3 in. "
                            "run at 1/32 in. is allowed at any length."), "ACCEPT"),
        (b_undersize_strip, (F(15), [(F(6), F(13, 2), F(1, 16)),
                                     (F(51, 4), F(53, 4), F(1, 16))],
                             "Trap: total 1 in. is within 10% (1-1/2 in.), but the second zone "
                             "ends at 13-1/4 in., inside the last 2 in. (13 to 15 in.)."),
         "REJECT"),
        (b_groove_face, (1 / 16,), "ACCEPT"),
        (b_pipe_conc, (1 / 32, 0.0), "REJECT"),
        (b_taper_root, (10, F(1, 4)), "ACCEPT"),
        (b_offset, (1.0, 1.25, 3 / 32), "ACCEPT"),
        (b_strip, ({"kind": "pores", "weld": "fillet", "length": 13,
                    "pores": [P(1, "1/8"), P(3, "1/8"), P(5.5, "3/32"), P(8, "1/8"),
                              P(12.5, "1/8")],
                    "note": "Sliding-window trap: the first 12 in. (0-12) holds 15/32 in. "
                            "(looks acceptable) but the 12 in. from 1 to 13 in. holds 19/32 in."},),
         "REJECT"),
        (b_bend, ([OP(2.9, bends.SPEC_W, "7/32", "v", "slag"), OP(2.55, 0.6, "3/32")],
                  "Trap: the corner crack starts at slag, so 7.2(c) sends it to 7.2(a); "
                  "7/32 in. is over 1/8 in."), "REJECT"),
        (b_caliper, ("mm", 33.45, (3, 4)), "n/a"),
        (b_rule, ("face", F(2), F(3, 4)), "n/a"),
    ],
}


# ================================================================== checks
def check_traps():
    """The designed traps must really behave as described in the notes."""
    length, segs = EXAM["ex1"][6][1][:2]
    mid = [(s, e) for s, e, d in segs if fillets.UC_FREE < d <= fillets.UC_LIMITED]
    first = sum(max(F(0), min(e, F(12)) - s) for s, e in mid)
    assert first == 1 and fillets.max_window(mid, length) == F(3, 2)
    pores = EXAM["ex2"][12][1][0]["pores"]
    counted = [(x, d) for x, d in pores if d >= strips.SMALL_PORE]
    assert sum(d for x, d in counted if x <= 12) == F(15, 32)
    assert strips._windows(pores, F(12), "center") == F(19, 32)
    assert strips._windows(EXAM["ex1"][12][1][0]["pores"], F(1), "center") == F(1, 4)


def check_new(answers):
    """No exam drill may repeat a chapter drill (same picture description and reading)."""
    seen = {}
    for path in OUT_DIR.glob(CHAPTER_ANSWERS):
        for k, v in json.loads(path.read_text()).items():
            seen[(v["shows"], v["reading"])] = k
    dup = {k: seen[(v["shows"], v["reading"])] for k, v in answers.items()
           if (v["shows"], v["reading"]) in seen}
    assert not dup, f"exam drills repeat chapter drills: {dup}"


def main():
    answers = {}
    for exam, rows in EXAM.items():
        for i, (builder, args, expected) in enumerate(rows, start=1):
            name, tg = f"{exam}-{i:02d}", f"E{exam[-1]}-{i:02d}"
            rec = builder(name, tg, *args)
            verdict = rec["ps1"].upper()
            assert verdict.startswith(expected.upper()), f"{name}: {rec['ps1']!r} != {expected}"
            answers[f"{name}.png"] = rec
    check_traps()
    check_new(answers)
    ANSWERS_FILE.write_text(json.dumps(answers, indent=2, ensure_ascii=False) + "\n")
    print(f"ok: {len(answers)} exam drills, answers -> {ANSWERS_FILE}")


if __name__ == "__main__":
    main()
