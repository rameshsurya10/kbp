"""Merge the reviewed exam drafts into manuscript/09-practice-exam.md.

Usage: python3 tools/merge_exam.py [OUT_PATH]   (default manuscript/09-practice-exam.md)
Drafts (in order): drafts/exam-A1-math-reading.md, exam-A2-vocab-grammar.md,
exam-B-science.md, then exam-scoring-guide.md. Normalizes section headers to
"(N questions, recommended time M minutes)" and the per-section "answers follow
each item" note (keys are relocated to the end of the exam at build time).
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFTS = ["exam-A1-math-reading.md", "exam-A2-vocab-grammar.md", "exam-B-science.md"]
HEAD = """# Chapter 9: Full-Length Practice Exam

This practice exam mirrors the seven HESI A2 academic sections, at the official item counts: 55 questions each in Mathematics, Reading Comprehension, Vocabulary and General Knowledge, and Grammar, and 30 questions each in Biology, Chemistry, and Anatomy and Physiology, 310 questions in all. The time given for each section is Elsevier's recommended time. Your program decides which sections you actually take, so time yourself on those sections first.

Work each section in one sitting, without notes, and mark your answers on a separate sheet. The answer key and a full explanation for every question come after the scoring guide at the end of this chapter.
"""

def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "manuscript" / "09-practice-exam.md"
    parts = [HEAD]
    for name in DRAFTS:
        t = (ROOT / "drafts" / name).read_text(encoding="utf-8")
        t = re.sub(r"<!--\s*drafting-notes.*?-->\s*", "", t, flags=re.S | re.I)
        t = re.sub(r"^(## .+?) \((\d+) questions, (\d+) minutes\)$",
                   r"\1 (\2 questions, recommended time \3 minutes)", t, flags=re.M)
        t = t.replace("Answers and explanations follow each item.",
                      "Answers and explanations are at the end of the chapter.")
        parts.append(t.strip() + "\n")
    parts.append("\\newpage\n\n" + (ROOT / "drafts" / "exam-scoring-guide.md").read_text(encoding="utf-8").strip() + "\n")
    text = "\n\n".join(parts)
    n = len(re.findall(r"^\*\*Q\d+\.\*\*", text, re.M))
    tags = {k: len(re.findall(rf"<!--\s*TAG:\s*{k}\s*-->", text)) for k in ("math", "reading", "vocab", "grammar", "bio", "chem", "ap")}
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out}: {n} stems, tags {tags}")
    return 0 if n == 310 else 1

if __name__ == "__main__":
    sys.exit(main())
