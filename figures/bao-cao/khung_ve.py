"""Shared drawing helpers for the report figures (matplotlib).

Figures are drawn at their printed size (full text width = 16 cm), so a font size
of 9 in the code is 9 pt on paper.
"""
from pathlib import Path
import shutil
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

plt.rcParams.update({"font.family": "Arial", "font.size": 9, "axes.unicode_minus": False})
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT_REPORT = ROOT / "report" / "figures" / "bao-cao"

BLUE, LBLUE = "#2F6FDB", "#DCE8FB"
ORANGE, LORANGE = "#D9641E", "#FCE3D3"
GREEN, LGREEN = "#2E8B5E", "#DDF0E6"
PURPLE, LPURPLE = "#5B4AA6", "#E9E6F5"
RED, LRED = "#8E2A3C", "#F6E1E5"
BROWN, LBROWN = "#8A6D1F", "#F6EFD9"
INK, GREY, LGREY = "#1E1B33", "#7C7F8C", "#F1F1F5"


def canvas(w_cm=16.0, h_cm=10.0):
    """Axes in centimetres, origin at the top left."""
    fig = plt.figure(figsize=(w_cm / 2.54, h_cm / 2.54))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w_cm)
    ax.set_ylim(h_cm, 0)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text="", fc="white", ec=INK, tc=INK, fs=9, bold=False,
        lw=1.0, r=0.12, ha="center", va="center", ls="-", z=2, spacing=1.15):
    ax.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r,
                                boxstyle=f"round,pad={r},rounding_size={r}",
                                fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))
    if text:
        tx = x + w / 2 if ha == "center" else x + 0.18
        ty = y + h / 2 if va == "center" else y + 0.15
        ax.text(tx, ty, text, ha=ha, va=va, fontsize=fs, color=tc, zorder=z + 1,
                fontweight="bold" if bold else "normal", linespacing=spacing)


def text(ax, x, y, s, fs=9, c=INK, bold=False, ha="left", va="center", it=False, **k):
    ax.text(x, y, s, fontsize=fs, color=c, ha=ha, va=va, zorder=6,
            fontweight="bold" if bold else "normal", fontstyle="italic" if it else "normal", **k)


def arrow(ax, x1, y1, x2, y2, c=INK, lw=1.2, ls="-", style="-|>", z=1, rad=0.0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), zorder=z,
                arrowprops=dict(arrowstyle=style, color=c, lw=lw, ls=ls, shrinkA=0, shrinkB=0,
                                mutation_scale=9, connectionstyle=f"arc3,rad={rad}"))


def line(ax, pts, c=INK, lw=1.1, ls="-", z=1):
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c, lw=lw, ls=ls, zorder=z)


def picture(ax, path, cx, cy, h, w_max=None):
    """Place an image centred at (cx, cy) with height h (cm)."""
    img = plt.imread(str(path))
    w = h * img.shape[1] / img.shape[0]
    if w_max and w > w_max:
        h, w = h * w_max / w, w_max
    ax.imshow(img, extent=(cx - w / 2, cx + w / 2, cy + h / 2, cy - h / 2), aspect="auto", zorder=5,
              interpolation="antialiased")


def save(fig, name):
    OUT_REPORT.mkdir(parents=True, exist_ok=True)
    fig.savefig(HERE / name, dpi=300, facecolor="white")
    plt.close(fig)
    shutil.copy2(HERE / name, OUT_REPORT / name)
    print(name)
