"""Regenerate the original Wave 2 teaching figures (Python 3, matplotlib, numpy).

All figures use idealized or explicitly illustrative inputs from the lesson text.
Run from anywhere: python examples/power-wave-1/render.py
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch
import numpy as np

OUT = Path(__file__).resolve().parents[2] / "shared-assets"
BG = "#f5f7fa"
INK = "#182d41"
BLUE = "#126eae"
ORANGE = "#ad430c"
GREEN = "#147450"
PURPLE = "#69499f"
MUTED = "#4c6071"
GRID = "#d1dae2"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 18, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK, "text.color": INK,
    "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "axes.titleweight": "bold", "legend.frameon": False,
})

def chart(title, subtitle=None):
    fig, ax = plt.subplots(figsize=(8.2, 5.0), dpi=144)
    fig.subplots_adjust(left=.14, right=.95, top=.76 if subtitle else .82, bottom=.17)
    fig.text(.05, .94, title, fontsize=24, weight="bold", va="top")
    if subtitle:
        fig.text(.05, .85, subtitle, fontsize=15, color=MUTED, va="top")
    ax.grid(axis="y", color=GRID, linewidth=1.0, zorder=0)
    ax.set_axisbelow(True)
    return fig, ax

def diagram(title, subtitle=None):
    fig, ax = chart(title, subtitle)
    fig.subplots_adjust(left=.05, right=.95, top=.76 if subtitle else .82, bottom=.07)
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
    return fig, ax

def label(ax, x, y, text, *, size=18, color=INK, bold=False, ha="center", va="center"):
    ax.text(x, y, text, ha=ha, va=va, fontsize=size, color=color,
            weight="bold" if bold else "normal", zorder=5)

def wire(ax, points, color=INK, lw=2.7, style="-"):
    x, y = zip(*points)
    ax.plot(x, y, style, lw=lw, color=color, solid_capstyle="round", clip_on=False)

def arrow(ax, p, q, color=BLUE, width=3, style="-|>"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=18,
                                 color=color, lw=width, shrinkA=0, shrinkB=0))

def box(ax, x, y, w, h, text, color=BLUE, fill="#ffffff", size=17):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=.10",
                                facecolor=fill, edgecolor=color, linewidth=2.2, zorder=4))
    label(ax, x+w/2, y+h/2, text, size=size, color=color, bold=True)

def dot(ax, x, y, c=INK):
    ax.add_patch(Circle((x,y), .07, facecolor=c, edgecolor=c))

def save(fig, name):
    fig.savefig(OUT / f"wave2-{name}.png", dpi=144)
    plt.close(fig)
