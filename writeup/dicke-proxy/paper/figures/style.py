"""Shared style for every figure of the paper.

Every figure script imports this module, calls apply() once, builds its
figure at TEXT_WIDTH by one of the standard heights, labels panels with
panel_label(), and writes its output with save(). No script sets fonts,
colors, line widths, or marker sizes on its own.

Run a script with
    uv run --with matplotlib python <script>.py
from this directory; it writes <name>.pdf next to itself and <name>.png
for inspection.
"""

import os

import matplotlib as mpl
import matplotlib.pyplot as plt

# Canvas. The document is a 10 pt article with 1 in margins on US letter,
# so the text width is 6.5 in; every figure is generated at that width and
# included with width=\textwidth, so the type is never rescaled.
TEXT_WIDTH = 6.5
HEIGHT_STD = 2.4      # one row of panels
HEIGHT_TALL = 4.6     # one tall figure

# Type. Body text is 10 pt Palatino (mathpazo); captions are \small, 9 pt.
FONT_SIZE = 10
SMALL_SIZE = 9
FONT_FAMILY = ["Palatino", "TeX Gyre Pagella", "DejaVu Serif"]

# Marks.
MARKER_SIZE = 5       # points, data markers
VERTEX_RADIUS = 0.13  # data units, graph vertices in the graph figures
LINE_WIDTH = 0.8
EDGE_WIDTH = 0.7      # graph edges
RULE_WIDTH = 1.8      # emphasized outlines

# Colors: ink for text and ordinary edges, three categorical hues that
# stay distinct under color-vision deficiency, and a neutral fill.
INK = "#222222"
MUTED = "#9a9a9a"
LIGHT = "#e4e4e4"
BLUE = "#2a78d6"
ORANGE = "#eb6834"
AQUA = "#1baf7a"
TINT_ALPHA = 0.28     # fills of colored cells and hyperedges


def apply():
    """Set the rcParams shared by every figure."""
    mpl.rcParams.update({
        "font.family": "serif",
        "font.serif": FONT_FAMILY,
        "font.size": FONT_SIZE,
        "mathtext.fontset": "custom",
        "mathtext.rm": "Palatino",
        "mathtext.it": "Palatino:italic",
        "mathtext.bf": "Palatino:bold",
        "axes.labelsize": FONT_SIZE,
        "axes.titlesize": FONT_SIZE,
        "xtick.labelsize": SMALL_SIZE,
        "ytick.labelsize": SMALL_SIZE,
        "legend.fontsize": SMALL_SIZE,
        "legend.frameon": False,
        "axes.linewidth": LINE_WIDTH,
        "lines.linewidth": LINE_WIDTH,
        "lines.markersize": MARKER_SIZE,
        "text.color": INK,
        "axes.edgecolor": INK,
        "axes.labelcolor": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "pdf.fonttype": 42,
        "savefig.dpi": 200,
    })


def panel_label(ax, label):
    """Write a panel label such as '(a)' at the top left corner of an
    axes, in body size, the same way in every figure."""
    ax.annotate(label, xy=(0, 1), xycoords="axes fraction",
                xytext=(0, -2), textcoords="offset points",
                ha="left", va="top", fontsize=FONT_SIZE, color=INK)


def save(fig, name):
    """Write name.pdf (for the paper) and name.png (for inspection) next
    to this module."""
    here = os.path.dirname(os.path.abspath(__file__))
    fig.savefig(os.path.join(here, name + ".pdf"))
    fig.savefig(os.path.join(here, name + ".png"))
    plt.close(fig)
