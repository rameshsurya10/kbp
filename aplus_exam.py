"""A+ Content images for exam-prep books, built from each book's own files.

Per book this writes to <book>/aplus/:
  m1-header.jpg   970x600 header: cover photo + keyword headline + book mockup
  m2-teach.jpg    300x300 crop of a teaching page
  m2-drill.jpg    300x300 crop of that chapter's drill
  m2-key.jpg      300x300 crop of that chapter's answer key
  m3-exam.jpg     300x300 crop of a simulated-exam page
  _contact.jpg    preview strip of all of the above

Usage: python3 aplus_exam.py [book ...]   (no args = every book in EXAM_BOOKS)
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image, ImageDraw

from aplus_images import (JPEG_QUALITY, SCALE, book_mockup, contact_sheet, cover_fit, fit_text,
                          page_square, size)

ROOT = Path(__file__).resolve().parent
PANEL = "#0e141b"          # near-black, matches the dark industrial covers
TEXT = "#ffffff"
SUBTEXT = "#c9d3dd"


@dataclass(frozen=True)
class ExamBook:
    folder: str
    pdf: str
    cover: str
    art: str | None            # None = no photo; header uses a flat brand-colour panel
    headline: str
    sub: str
    accent: str
    art_focus_y: float
    pages: dict[str, int] = field(default_factory=dict)  # teach / drill / key / exam
    panel: str = PANEL

    @property
    def dir(self) -> Path:
        return ROOT / self.folder


STEEL, AMBER = "#7fb3e0", "#e3a33b"
# The three EA books share Part 1's licensed calculator photo (Pexels 209224).
EA_ART = "cover/front-art-B.jpg"
EA_ART_FROM_SIBLING = f"Book-01-Part1-Individuals/{EA_ART}"

EXAM_BOOKS: dict[str, ExamBook] = {
    "cwi-a": ExamBook(
        "WeldPass-CWI/Book-01-Fundamentals", "output/CWI-PartA-Fundamentals-KDP.pdf",
        "output/CWI-PartA-Fundamentals-Cover-eBook-final.jpg", "cover/front-art.png",
        "CWI Exam Prep: Part A Fundamentals", "580 PRACTICE ITEMS  ·  3 FULL PRACTICE EXAMS",
        STEEL, 0.62, {"teach": 95, "drill": 106, "key": 112, "exam": 218}),
    "cwi-b": ExamBook(
        "WeldPass-CWI/Book-02-Practical", "output/CWI-PartB-Practical-KDP.pdf",
        "output/CWI-PartB-Practical-Cover-eBook-final.jpg", "cover/front-art.png",
        "CWI Exam Prep: Part B Practical", "NEARLY 500 PRACTICE ITEMS  ·  3 SIMULATED EXAMS",
        STEEL, 0.62, {"teach": 67, "drill": 79, "key": 89, "exam": 224}),
    "cwi-c": ExamBook(
        "WeldPass-CWI/Book-03-CodeNav", "output/CWI-PartC-CodeNav-KDP.pdf",
        "output/CWI-PartC-CodeNav-Cover-eBook-final.jpg", "cover/front-art.png",
        "CWI Part C Code Book Navigation", "AWS D1.1  ·  API 1104  ·  600 PRACTICE ITEMS",
        AMBER, 0.66, {"teach": 153, "drill": 161, "key": 173, "exam": 302}),
    "cwi-complete": ExamBook(
        "CWI-Complete", "output/CWI-Complete-Mercer-KDP.pdf",
        "output/CWI-Complete-Mercer-Cover-eBook-final.jpg", "cover/front-art.jpg",
        "CWI Exam Prep: Parts A, B & C Complete", "890 PRACTICE ITEMS  ·  3 SIMULATED EXAMS  ·  AWS D1.1 & API 1104",
        AMBER, 0.33, {"teach": 73, "drill": 84, "key": 89, "exam": 497}),
    "icc-fi1": ExamBook(
        "CodePass-ICC/Book-01-Fire-Inspector-I", "output/CodePass-FireInspectorI-KDP.pdf",
        "output/CodePass-FireInspectorI-Cover-eBook-final.jpg", "cover/front-art.png",
        "ICC Fire Inspector I Exam 66 Prep", "685 PRACTICE QUESTIONS  ·  70 NAVIGATION DRILLS",
        AMBER, 0.45, {"teach": 63, "drill": 68, "key": 101, "exam": 372}),
    "icc-fi2": ExamBook(
        "CodePass-ICC/Book-02-Fire-Inspector-II", "output/CodePass-FireInspectorII-KDP.pdf",
        "output/CodePass-FireInspectorII-Cover-eBook-final.jpg", "cover/front-art.png",
        "ICC Fire Inspector II Exam 67 Prep", "450 SCENARIO QUESTIONS  ·  2 SIMULATED EXAMS",
        AMBER, 0.55, {"teach": 194, "drill": 200, "key": 233, "exam": 409}),
    "api510": ExamBook(
        "PressurePass-API/Book-01-Vessels", "output/API510-Inspector-KDP.pdf",
        "output/API510-Inspector-Cover-eBook-final.jpg", "cover/front-art.png",
        "API 510 Pressure Vessel Inspector Exam Prep", "685 PRACTICE QUESTIONS  ·  CALCULATION WORKSHOP",
        AMBER, 0.55, {"teach": 97, "drill": 117, "key": 129, "exam": 392}),
    "api570": ExamBook(
        "PressurePass-API/Book-02-Piping", "output/API570-Inspector-KDP.pdf",
        "output/API570-Inspector-Cover-eBook-final.jpg", "cover/front-art.png",
        "API 570 Piping Inspector Exam Prep", "CALCULATION WORKSHOP  ·  2 SIMULATED EXAMS",
        AMBER, 0.6, {"teach": 102, "drill": 122, "key": 135, "exam": 442}),
    "api653": ExamBook(
        "PressurePass-API/Book-03-Tanks", "output/API653-Inspector-KDP.pdf",
        "output/API653-Inspector-Cover-eBook-final.jpg", "cover/front-art.png",
        "API 653 Storage Tank Inspector Exam Prep", "685 PRACTICE QUESTIONS  ·  2 SIMULATED EXAMS",
        AMBER, 0.6, {"teach": 124, "drill": 142, "key": 52, "exam": 405}),
    "ea1": ExamBook(
        "EnrolledAgent/Book-01-Part1-Individuals", "output/EA1-2026-KDP.pdf",
        "output/EA1-2026-Cover-eBook-final.jpg", EA_ART,
        "Enrolled Agent Exam Part 1: Individuals", "800 PRACTICE QUESTIONS  ·  3 FULL-LENGTH PRACTICE EXAMS",
        "#e5535b", 0.5, {"teach": 16, "drill": 20, "key": 32, "exam": 248}),
    "ea2": ExamBook(
        "EnrolledAgent/Book-02-Part2-Businesses", "output/EA2-2026-KDP.pdf",
        "output/EA2-2026-Cover-eBook-final.jpg", f"../{EA_ART_FROM_SIBLING}",
        "Enrolled Agent Exam Part 2: Businesses", "800 PRACTICE QUESTIONS  ·  3 FULL-LENGTH PRACTICE EXAMS",
        "#2bb3a0", 0.5, {"teach": 16, "drill": 19, "key": 30, "exam": 233}),
    "ea3": ExamBook(
        "EnrolledAgent/Book-03-Part3-Representation", "output/EA3-2026-KDP.pdf",
        "output/EA3-2026-Cover-eBook-final.jpg", f"../{EA_ART_FROM_SIBLING}",
        "Enrolled Agent Exam Part 3: Representation", "800 PRACTICE QUESTIONS  ·  3 FULL-LENGTH PRACTICE EXAMS",
        "#e0606d", 0.5, {"teach": 34, "drill": 37, "key": 46, "exam": 230}),
    "sie": ExamBook(
        "SIE/Book-01-SIE", "output/SIE2027-KDP.pdf",
        "output/SIE2027-Cover-eBook.jpg", "cover/front-art-D.jpg",
        "SIE Exam Study Guide 2027", "750 PRACTICE QUESTIONS  ·  2 FULL-LENGTH PRACTICE EXAMS",
        "#d06a6a", 0.45, {"teach": 30, "drill": 31, "key": 43, "exam": 268}),
    "teas": ExamBook(
        "TEAS/Book-01-TEAS7", "output/TEAS7-KDP.pdf",
        "output/TEAS7-Cover-eBook-final.jpg", None,
        "ATI TEAS 7 Study Guide", "800 PRACTICE QUESTIONS  ·  2 FULL-LENGTH PRACTICE TESTS",
        "#e8892f", 0.5, {"teach": 100, "drill": 101, "key": 104, "exam": 192}, panel="#123f3b"),
    "hesi": ExamBook(
        "HESI/Book-01-HESI-A2", "output/HESIA2-KDP.pdf",
        "output/HESIA2-Cover-eBook-P.jpg", None,
        "HESI A2 Study Guide", "800 PRACTICE QUESTIONS  ·  FULL-LENGTH PRACTICE EXAM",
        "#f2c12e", 0.5, {"teach": 194, "drill": 207, "key": 210, "exam": 214}, panel="#0d2f73"),
    "ccma": ExamBook(
        "CCMA/Book-01-NHA-CCMA", "output/CCMA2027-KDP.pdf",
        "output/CCMA2027-Cover-eBook.jpg", "cover/front-art-CLIP.jpg",
        "NHA CCMA Exam Study Guide 2027", "900 PRACTICE QUESTIONS  ·  2 FULL-LENGTH PRACTICE EXAMS",
        "#f07a5a", 0.5, {"teach": 185, "drill": 186, "key": 198, "exam": 295}),
    "phlebotomy": ExamBook(
        "Phlebotomy/Book-01-NHA-CPT", "output/NHACPT-KDP.pdf",
        "output/NHACPT-Cover-eBook.jpg", "cover/front-art-C1.jpg",
        "NHA Phlebotomy (CPT) Exam Study Guide", "650 PRACTICE QUESTIONS  ·  2 FULL-LENGTH PRACTICE EXAMS",
        "#e0605a", 0.45, {"teach": 101, "drill": 106, "key": 114, "exam": 182}),
    "crcst": ExamBook(
        "CRCST/Book-01-HSPA-CRCST", "output/CRCST2027-KDP.pdf",
        "output/CRCST2027-Cover-eBook.jpg", "cover/front-art-TRAY.jpg",
        "CRCST Exam Study Guide 2027", "900 PRACTICE QUESTIONS  ·  2 FULL-LENGTH PRACTICE EXAMS",
        "#f2c230", 0.5, {"teach": 113, "drill": 114, "key": 121, "exam": 256}),
    "epa608": ExamBook(
        "EPA608/Book-01-EPA-608-Universal", "output/EPA608-2027-KDP.pdf",
        "output/EPA608-2027-Cover-eBook.jpg", "cover/front-art-GAUGE.jpg",
        "EPA 608 Universal Exam Study Guide 2027", "800 PRACTICE QUESTIONS  ·  3 FULL-LENGTH PRACTICE EXAMS",
        "#f2c230", 0.55, {"teach": 65, "drill": 72, "key": 76, "exam": 208}),
    "asvab": ExamBook(
        "ASVAB/Book-01-Full-ASVAB", "output/ASVAB-StudyGuide-KDP.pdf",
        "output/ASVAB-StudyGuide-Cover-eBook-final.jpg", "cover/front-art.png",
        "ASVAB Study Guide", "800 PRACTICE QUESTIONS  ·  ALL TEN SUBTESTS  ·  2 PRACTICE TESTS",
        "#f2a43a", 0.45, {"teach": 245, "drill": 247, "key": 262, "exam": 287}),
    "psi-re": ExamBook(
        "RealEstate-PSI/Book-01-National", "output/RealEstate-National-KDP.pdf",
        "output/RealEstate-National-Cover-eBook-final.jpg", "cover/front-art.png",
        "PSI National Real Estate License Exam Prep", "1,000+ PRACTICE QUESTIONS  ·  4 TIMED MOCK EXAMS",
        "#c8a24a", 0.5, {"teach": 185, "drill": 191, "key": 223, "exam": 421}),
    "ptcb": ExamBook(
        "PTCB-Exam-Prep", "output/PTCB-Exam-Prep-KDP.pdf",
        "output/PTCB-Exam-Prep-Cover-Kindle.jpg", None,
        "PTCB Exam Prep 2026-2027", "1,000+ QUESTIONS  ·  5 FULL-LENGTH PRACTICE TESTS",
        "#5fb3a8", 0.5, {"teach": 205, "drill": 210, "key": 219, "exam": 225}),
    "cdl-hazmat": ExamBook(
        "CDL-Haul-Pass/Book-01-Hazmat", "output/CDL-Hazmat-KDP.pdf",
        "output/CDL-Hazmat-Cover-eBook-final.jpg", "cover/front-art.png",
        "CDL Hazmat Endorsement Study Guide 2026", "350+ PRACTICE QUESTIONS  ·  3 FULL-LENGTH TESTS",
        "#f09a34", 0.55, {"teach": 37, "drill": 39, "key": 42, "exam": 158}),
    "cdl-airbrakes": ExamBook(
        "CDL-Haul-Pass/Book-02-Air-Brakes", "output/CDL-AirBrakes-KDP.pdf",
        "output/CDL-AirBrakes-Cover-eBook-final.jpg", "cover/ChatGPT Image Jun 18, 2026, 05_42_26 PM.png",
        "CDL Air Brakes Study Guide 2026", "300+ PRACTICE QUESTIONS  ·  3 FULL-LENGTH TESTS",
        AMBER, 0.55, {"teach": 46, "drill": 49, "key": 105, "exam": 102}),
    "cdl-schoolbus": ExamBook(
        "CDL-Haul-Pass/Book-03-School-Bus", "output/CDL-SchoolBus-KDP.pdf",
        "output/CDL-SchoolBus-Cover-eBook-final.jpg", "cover/school-bus.png",
        "CDL School Bus Endorsement Study Guide 2026", "250+ PRACTICE QUESTIONS  ·  3 FULL-LENGTH TESTS",
        "#f2c230", 0.5, {"teach": 39, "drill": 41, "key": 81, "exam": 78}),
    "cdl-passenger": ExamBook(
        "CDL-Haul-Pass/Book-04-Passenger", "output/CDL-Passenger-KDP.pdf",
        "output/CDL-Passenger-Cover-eBook-final.jpg", "cover/front-art.png",
        "CDL Passenger Endorsement Study Guide 2026", "250+ PRACTICE QUESTIONS  ·  3 FULL-LENGTH TESTS",
        STEEL, 0.5, {"teach": 30, "drill": 32, "key": 35, "exam": 74}),
    "cdl-tanker": ExamBook(
        "CDL-Haul-Pass/Book-05-Tanker", "output/CDL-Tanker-KDP.pdf",
        "output/CDL-Tanker-Cover-eBook-final.jpg", "cover/tanker-art.png",
        "CDL Tank Vehicles Endorsement Study Guide 2026", "250+ PRACTICE QUESTIONS  ·  3 FULL-LENGTH TESTS",
        "#8fd0e8", 0.5, {"teach": 30, "drill": 33, "key": 36, "exam": 79}),
    "cdl-doubles": ExamBook(
        "CDL-Haul-Pass/Book-06-Doubles-Triples", "output/CDL-Doubles-KDP.pdf",
        "output/CDL-Doubles-Cover-eBook-final.jpg", "cover/doubles-art.png",
        "CDL Doubles and Triples Endorsement Study Guide 2026", "250+ PRACTICE QUESTIONS  ·  3 FULL-LENGTH TESTS",
        "#b89ce0", 0.5, {"teach": 23, "drill": 26, "key": 29, "exam": 89}),
    # Non-exam books reuse the same layout: the four page keys are simply the four tile pages.
    # Pages are picked to show no prices, URLs or income figures (A+ image rules).
    "calm": ExamBook(
        "Calm-the-Chaos", "output/Calm-the-Chaos-KDP.pdf",
        "output/Calm-the-Chaos-Cover-eBook.jpg", "aplus/header-art.png",
        "The ADHD Cleaning Workbook for Women", "30-DAY HOME RESET  ·  15 REUSABLE WORKSHEETS",
        "#f2a679", 0.5, {"teach": 120, "drill": 124, "key": 106, "exam": 130}, panel="#1f2d44"),
    "adhd": ExamBook(
        "ADHD-Advantage", "ADHD-Advantage-KDP.pdf",
        "ADHD-Advantage-Cover-eBook.jpg", None,
        "An Adult's 90-Day Plan for Living with ADHD", "15 CHAPTERS  ·  END-OF-CHAPTER WORKSHEETS",
        "#e09a72", 0.5, {"teach": 176, "drill": 193, "key": 307, "exam": 496}, panel="#3a2a24"),
    "burrow": ExamBook(
        "Burrow-and-Bond", "output/Burrow-and-Bond-KDP.pdf",
        "cover/cover-final-front.jpg", None,
        "The House Rabbit Book for First-Time Owners", "INDOOR CARE  ·  ENRICHMENT  ·  BONDING  ·  FREE-ROAM",
        "#dcb98e", 0.5, {"teach": 50, "drill": 60, "key": 70, "exam": 75}, panel="#3b2b20"),
    "everyday-ai": ExamBook(
        "AI-Money-Moves", "Everyday-AI-KDP.pdf",
        "Everyday-AI-Cover-eBook.jpg", None,
        "Everyday AI for Beginners", "PROMPT FRAMEWORKS  ·  READY-TO-USE PROMPT TEMPLATES",
        "#9fc6e8", 0.5, {"teach": 31, "drill": 191, "key": 212, "exam": 22}, panel="#17191e"),
}


def dark_fade(scene: Image.Image, frac: float, panel: str = PANEL) -> Image.Image:
    """Solid dark panel on the left fading into the photo (keeps white text legible)."""
    w, h = scene.size
    mask = Image.new("L", scene.size, 0)
    md = ImageDraw.Draw(mask)
    solid, ramp = int(w * frac * 0.80), int(w * frac * 0.55)
    md.rectangle([0, 0, solid, h], fill=250)
    for x in range(ramp):
        md.line([(solid + x, 0), (solid + x, h)], fill=int(250 * (1 - x / ramp) ** 1.4))
    return Image.composite(Image.new("RGB", scene.size, panel), scene, mask)


def header(book: ExamBook) -> Image.Image:
    w, h = target = size("header")
    frac = 0.52
    if book.art is None:
        im = Image.new("RGB", target, book.panel)
    else:
        scene = cover_fit(Image.open(book.dir / book.art).convert("RGB"), target, book.art_focus_y)
        im = dark_fade(scene, frac, book.panel)
    d = ImageDraw.Draw(im)
    x0, text_w = int(w * 0.045), int(w * frac * 0.82)
    fnt, lines = fit_text(d, book.headline, "Montserrat-Bold.ttf", text_w, 2, int(h * 0.075))
    if fnt.size < h * 0.055:
        fnt, lines = fit_text(d, book.headline, "Montserrat-Bold.ttf", text_w, 3, int(h * 0.075))
    y = int(h * 0.07)
    for ln in lines:
        d.text((x0, y), ln, font=fnt, fill=TEXT)
        y += int(fnt.size * 1.18)
    y += int(h * 0.015)
    d.rectangle([x0, y, x0 + int(w * 0.08), y + max(4, h // 150)], fill=book.accent)
    y += int(h * 0.035)
    sfnt, slines = fit_text(d, book.sub, "Montserrat-Bold.ttf", text_w, 2, int(h * 0.030))
    for ln in slines:
        d.text((x0, y), ln, font=sfnt, fill=book.accent)
        y += int(sfnt.size * 1.45)
    if book.art is None:   # no photo: a large cover on the right fills the empty half
        big = book_mockup(book.dir / book.cover, int(h * 0.92))
        im.paste(big, (int(w * 0.74) - big.width // 2, (h - big.height) // 2), big)
    else:
        mock = book_mockup(book.dir / book.cover, int(h - y - h * 0.03))
        im.paste(mock, (x0 - mock.height // 14, y - mock.height // 30), mock)
    return im


def build(book: ExamBook) -> dict[str, Image.Image]:
    pdf = book.dir / book.pdf
    sq = size("square")
    images = {"m1-header": header(book)}
    for key in ("teach", "drill", "key"):
        images[f"m2-{key}"] = page_square(pdf, book.pages[key], sq)
    images["m3-exam"] = page_square(pdf, book.pages["exam"], sq)
    return images


def main(names: list[str]) -> None:
    for name in names or list(EXAM_BOOKS):
        book = EXAM_BOOKS[name]
        out = book.dir / "aplus"
        out.mkdir(exist_ok=True)
        images = build(book)
        for key, im in images.items():
            im.convert("RGB").save(out / f"{key}.jpg", quality=JPEG_QUALITY)
        contact_sheet(images).save(out / "_contact.jpg", quality=80)
        print(f"{name}: {len(images)} images at {SCALE}x -> {out}")


if __name__ == "__main__":
    unknown = set(sys.argv[1:]) - EXAM_BOOKS.keys()
    if unknown:
        sys.exit(f"unknown book(s): {', '.join(sorted(unknown))}; choose from {', '.join(EXAM_BOOKS)}")
    main(sys.argv[1:])
