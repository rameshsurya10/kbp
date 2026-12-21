"""Shared drawing style for all code-drawn diagrams (B&W print, 300 DPI)."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon  # noqa: E402

OUT_DIR = Path(__file__).resolve().parent.parent / "images" / "diagrams"
DPI = 300
LINE = 1.4
METAL_HATCH = "////"
WELD_FILL = "#9a9a9a"  # mid grey reads as weld metal in B&W print
FONT = {"family": "DejaVu Sans", "size": 10}
TITLE_SIZE = 11

plt.rcParams.update({"font.family": FONT["family"], "font.size": FONT["size"]})


def metal(ax, pts, hatch=METAL_HATCH):
    """Draw a base-metal cross-section polygon."""
    ax.add_patch(Polygon(pts, closed=True, facecolor="white", edgecolor="black",
                         hatch=hatch, linewidth=LINE))


def weld(ax, pts):
    """Draw a weld-metal polygon."""
    ax.add_patch(Polygon(pts, closed=True, facecolor=WELD_FILL, edgecolor="black",
                         linewidth=LINE))


def callout(ax, text, xy, xytext, ha="center"):
    """Label with a thin leader arrow."""
    ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va="center",
                arrowprops={"arrowstyle": "-|>", "lw": 0.9, "color": "black", "fc": "black",
                            "shrinkA": 2, "shrinkB": 2})


def clean(ax):
    ax.set_aspect("equal")
    ax.axis("off")


def save(fig, name):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"{name}.png"
    fig.savefig(path, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def dim(ax, a, b):
    """Two-headed dimension arrow between points a and b."""
    ax.annotate("", xy=a, xytext=b,
                arrowprops={"arrowstyle": "<|-|>", "lw": 0.9, "color": "black", "fc": "black"})
