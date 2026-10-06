"""The Pascal triangle of stabilizer ranks chi(D(n, k)) for n <= 9.

Values: Theorem thm:W for k = 1 and k = n - 1 (chi(W_n) = ceil(n/2)),
Table tab:values for 4 <= n <= 8, Corollary cor:propagate and
Theorem thm:tight (every cell with k >= 2 and n - k >= 5 has rank at
least 5) and the exactly verified nine-qubit witnesses (upper bounds 8,
8, 6 at k = 2, 3, 4) for n = 9, and the symmetry chi(D(n, k)) = chi(D(n, n - k)).
The cells of rank 1 (k = 0, k = n, and the Bell state D(2, 1)) are
stabilizer states. A heavy outline marks
the cells at which the slice inequality of Corollary cor:pascal is
strict, that is, the rank exceeds the rank of both parent cells."""

import math

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch

import style

style.apply()

N_MAX = 9

# (lower, upper) per cell with 1 <= k <= n/2; None for no upper bound.
HALF = {
    (1, 1): (1, 1),
    (2, 1): (1, 1),
    (3, 1): (2, 2),
    (4, 1): (2, 2), (4, 2): (2, 2),
    (5, 1): (3, 3), (5, 2): (2, 2),
    (6, 1): (3, 3), (6, 2): (3, 3), (6, 3): (2, 2),
    (7, 1): (4, 4), (7, 2): (5, 6), (7, 3): (3, 3),
    (8, 1): (4, 4), (8, 2): (5, 6), (8, 3): (5, 6), (8, 4): (3, 3),
    (9, 1): (5, 5), (9, 2): (5, 8), (9, 3): (5, 8), (9, 4): (5, 6),
}


def bounds(n, k):
    if k == 0 or k == n:
        return (1, 1)
    k = min(k, n - k)
    return HALF[(n, k)]


def status(n, k):
    lo, hi = bounds(n, k)
    if (lo, hi) == (1, 1):
        return "stabilizer"
    if hi is None:
        return "lower"
    if lo == hi:
        return "exact"
    return "within" if hi - lo == 1 else "range"


def text(n, k):
    lo, hi = bounds(n, k)
    if hi is None:
        return r"$\geq$" + str(lo)
    if lo == hi:
        return str(lo)
    if hi - lo == 1:
        return f"{lo} or {hi}"
    return f"{lo} to {hi}"


def strict(n, k):
    """True when the rank of (n, k) is known to exceed both parents."""
    if k == 0 or k == n or n == 1:
        return False
    lo, _ = bounds(n, k)
    parents = [bounds(n - 1, k), bounds(n - 1, k - 1)]
    if any(hi is None for _, hi in parents):
        return False
    return lo > max(hi for _, hi in parents)


FILL = {
    "stabilizer": (style.LIGHT, 1.0),
    "exact": (style.BLUE, style.TINT_ALPHA),
    "within": (style.ORANGE, style.TINT_ALPHA),
    "lower": (style.AQUA, style.TINT_ALPHA),
    "range": (style.AQUA, style.TINT_ALPHA),
}

PITCH_X = 1.0
PITCH_Y = 0.78
CELL_W = 0.88
CELL_H = 0.62

fig, ax = plt.subplots(figsize=(style.TEXT_WIDTH, style.HEIGHT_TALL))

for n in range(1, N_MAX + 1):
    y = -n * PITCH_Y
    ax.text(-N_MAX / 2 * PITCH_X - 0.75, y, f"$n = {n}$", ha="right",
            va="center", fontsize=style.SMALL_SIZE, color=style.INK)
    for k in range(0, n + 1):
        x = (k - n / 2) * PITCH_X
        color, alpha = FILL[status(n, k)]
        lw = style.RULE_WIDTH if strict(n, k) else style.LINE_WIDTH
        ec = style.INK if strict(n, k) else style.MUTED
        ax.add_patch(FancyBboxPatch(
            (x - CELL_W / 2, y - CELL_H / 2), CELL_W, CELL_H,
            boxstyle="round,pad=0,rounding_size=0.08",
            facecolor=color, alpha=alpha, edgecolor="none", zorder=1))
        ax.add_patch(FancyBboxPatch(
            (x - CELL_W / 2, y - CELL_H / 2), CELL_W, CELL_H,
            boxstyle="round,pad=0,rounding_size=0.08",
            facecolor="none", edgecolor=ec, linewidth=lw, zorder=2))
        ax.text(x, y, text(n, k), ha="center", va="center",
                fontsize=style.SMALL_SIZE, color=style.INK, zorder=3)

# Column labels under the last row.
for k in range(0, N_MAX + 1):
    x = (k - N_MAX / 2) * PITCH_X
    ax.text(x, -(N_MAX + 1) * PITCH_Y + 0.22, f"$k = {k}$", ha="center",
            va="center", fontsize=style.SMALL_SIZE, color=style.INK)

handles = [
    Patch(facecolor=style.BLUE, alpha=style.TINT_ALPHA, edgecolor=style.MUTED,
          linewidth=style.LINE_WIDTH, label="exact"),
    Patch(facecolor=style.ORANGE, alpha=style.TINT_ALPHA,
          edgecolor=style.MUTED, linewidth=style.LINE_WIDTH,
          label="within one"),
    Patch(facecolor=style.AQUA, alpha=style.TINT_ALPHA, edgecolor=style.MUTED,
          linewidth=style.LINE_WIDTH, label="bounds only"),
    Patch(facecolor=style.LIGHT, edgecolor=style.MUTED,
          linewidth=style.LINE_WIDTH, label="stabilizer state"),
    Patch(facecolor="white", edgecolor=style.INK, linewidth=style.RULE_WIDTH,
          label="exceeds both parents"),
]
ax.legend(handles=handles, loc="upper right", bbox_to_anchor=(1.0, 1.0),
          handlelength=1.6, handleheight=1.1, labelspacing=0.5)

ax.set_xlim(-N_MAX / 2 * PITCH_X - 1.9, N_MAX / 2 * PITCH_X + 0.7)
ax.set_ylim(-(N_MAX + 1) * PITCH_Y - 0.05, -PITCH_Y + 0.5)
ax.set_aspect("equal")
ax.axis("off")
fig.subplots_adjust(left=0.0, right=1.0, bottom=0.0, top=1.0)
style.save(fig, "pascal")
