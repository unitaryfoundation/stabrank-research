"""The three edge sets of the second-layer section: the sixteen-edge tile
of Theorem thm:tile16, the thirty-six-edge weight-three tile of
Theorem thm:layerconst (identity eq:tile36), and K_{3,3}, whose edge
indicator is W_3 tensor W_3 (identity eq:w3w3)."""

import math

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

import style

style.apply()


def vertex(ax, xy, label):
    ax.add_patch(Circle(xy, style.VERTEX_RADIUS, facecolor="white",
                        edgecolor=style.INK, linewidth=style.LINE_WIDTH,
                        zorder=3))
    ax.text(xy[0], xy[1], str(label), ha="center", va="center",
            fontsize=style.SMALL_SIZE, color=style.INK, zorder=4)


def edge(ax, p, q, color=style.INK, width=style.EDGE_WIDTH, zorder=1):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=color, linewidth=width,
            solid_capstyle="round", zorder=zorder)


def polygon_positions(count, radius=1.0, start_deg=0.0):
    return [(radius * math.cos(math.radians(start_deg + 360 * i / count)),
             radius * math.sin(math.radians(start_deg + 360 * i / count)))
            for i in range(count)]


XLIM = (-1.3, 2.25)
YLIM = (-1.75, 1.45)


def frame(ax, note):
    ax.set_xlim(*XLIM)
    ax.set_ylim(*YLIM)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(0.5, 0.0, note, transform=ax.transAxes, ha="center",
            va="bottom", fontsize=style.SMALL_SIZE, color=style.INK)


def tile16(ax):
    # K_6 on {2, ..., 7} on a hexagon, vertex 7 at the right, vertex 1
    # pendant to 7.
    pos = {}
    for i, xy in zip([7, 2, 3, 4, 5, 6], polygon_positions(6)):
        pos[i] = xy
    pos[1] = (1.9, 0.0)
    for i in range(2, 8):
        for j in range(i + 1, 8):
            edge(ax, pos[i], pos[j])
    edge(ax, pos[1], pos[7], color=style.ORANGE, width=style.RULE_WIDTH,
         zorder=2)
    for i, xy in pos.items():
        vertex(ax, xy, i)
    frame(ax, "16 edges, rank 3")


def tile36(ax):
    # K_7^{(3)} on {1, ..., 7}: every triple is an edge; the skeleton K_7
    # is drawn in gray. The one extra triple {1, 2, 8} is the shaded
    # triangle.
    pos = {}
    for i, xy in zip(range(1, 8),
                     polygon_positions(7, start_deg=-360 / 14)):
        pos[i] = xy
    pos[8] = (1.9, 0.0)
    for i in range(1, 8):
        for j in range(i + 1, 8):
            edge(ax, pos[i], pos[j], color=style.MUTED)
    tri = Polygon([pos[1], pos[2], pos[8]], closed=True,
                  facecolor=style.ORANGE, alpha=style.TINT_ALPHA,
                  edgecolor="none", zorder=2)
    ax.add_patch(tri)
    for p, q in [(1, 2), (2, 8), (8, 1)]:
        edge(ax, pos[p], pos[q], color=style.ORANGE,
             width=style.RULE_WIDTH, zorder=2)
    for i, xy in pos.items():
        vertex(ax, xy, i)
    frame(ax, "36 edges, rank 3")


def k33(ax):
    # Centered in the common frame: x from -0.3 to 1.3, y from -1.15 to
    # 0.85.
    left = {i: (-0.3, 0.85 - (i - 1)) for i in (1, 2, 3)}
    right = {j: (1.3, 0.85 - (j - 4)) for j in (4, 5, 6)}
    for i, p in left.items():
        for j, q in right.items():
            edge(ax, p, q)
    for i, xy in left.items():
        vertex(ax, xy, i)
    for j, xy in right.items():
        vertex(ax, xy, j)
    ax.text(-0.3, 1.25, "$L$", ha="center", va="center",
            fontsize=style.SMALL_SIZE, color=style.INK)
    ax.text(1.3, 1.25, "$R$", ha="center", va="center",
            fontsize=style.SMALL_SIZE, color=style.INK)
    frame(ax, "9 edges, rank 3")


fig, axes = plt.subplots(1, 3, figsize=(style.TEXT_WIDTH, style.HEIGHT_STD))
tile16(axes[0])
tile36(axes[1])
k33(axes[2])
for ax, label in zip(axes, ["(a)", "(b)", "(c)"]):
    style.panel_label(ax, label)
fig.subplots_adjust(left=0.0, right=1.0, bottom=0.0, top=1.0, wspace=0.05)
style.save(fig, "tiles")
