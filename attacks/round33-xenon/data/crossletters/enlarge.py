"""Enlarged letter sets: Clifford K_A images and block-partition images.

K = S X = [[0, 1], [i, 0]] satisfies K |T> = w |T> for |T> = (|0> + w|1>)/sqrt 2,
so for any subset A of the qubits K_A = prod_{j in A} K_j maps a letter set L
whose span contains |T>^n to a letter set K_A(L) whose span contains
w^{|A|} |T>^n. K is Clifford, so K_A(L) consists of stabilizer states, and
the union over all A (mod global phase; K^2 = i I so the 2^n operators K_A
are distinct mod phase) is a candidate letter set for a decomposition with a
smaller support. Likewise any qubit permutation pi fixes |T>^n, so pi(L) is
another candidate letter set; the union over the block partitions of the n
qubits into two halves (the S_n-closure of the block dictionary) is the
second enlargement. The sets are written as npz files of unnormalized
T-frame vectors for rank_ilp.py --letters.

Usage (from the repository root):

    uv run --extra challenge python experiments/crossletters/enlarge.py --case 8 --set dict --closure K
    uv run --extra challenge python experiments/crossletters/enlarge.py --case 8 --set dict --closure P
    uv run --extra challenge python experiments/crossletters/enlarge.py --case 8 --set dict --closure KP
"""

from __future__ import annotations

import argparse
import itertools
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from census import CASES, perm_index_table, weight  # noqa: E402
from rank_ilp import load_census_letters  # noqa: E402

RESULTS = os.path.join(HERE, "results")


def apply_K(V, mask, n):
    """K_A on every row of V, A the qubits whose bit is set in `mask`
    (qubit j <-> bit n-1-j): (K_A v)[x] = i^{|x & A|} v[x xor A]."""
    size = 1 << n
    xs = np.arange(size)
    phase = 1j ** np.array([weight(int(x) & mask) for x in xs])
    return V[:, xs ^ mask] * phase[None, :]


def apply_perm(V, perm, n):
    """pi on every row of V: (pi v)[pi x] = v[x]."""
    tbl = perm_index_table(perm, n)
    out = np.empty_like(V)
    out[:, tbl] = V
    return out


def dedupe(V, names):
    keys = {}
    keep, kept_names = [], []
    for i in range(V.shape[0]):
        v = V[i]
        nz = np.flatnonzero(np.abs(v) > 1e-9)
        u = v / v[nz[0]]
        # + 0.0 folds -0.0 into 0.0 so that the byte key is canonical.
        key = (np.round(u, 6).view(np.float64) + 0.0).tobytes()
        if key in keys:
            continue
        keys[key] = i
        keep.append(i)
        kept_names.append(names[i])
    return V[keep], kept_names


def k_closure(V, names, n, subsets=None):
    masks = range(1 << n) if subsets is None else subsets
    blocks, bnames = [], []
    for mask in masks:
        blocks.append(apply_K(V, mask, n))
        bnames += [f"K[{mask:0{n}b}] {nm}" for nm in names]
    return dedupe(np.concatenate(blocks), bnames)


def half_partitions(n):
    """One qubit permutation per unordered partition of the n qubits into two
    halves, mapping the standard blocks onto that partition."""
    half = n // 2
    perms = []
    for A in itertools.combinations(range(1, n), half - 1):
        first = (0,) + A
        second = tuple(j for j in range(n) if j not in first)
        order = first + second
        # perm[j] = image of qubit j: block 1 (qubits 0..half-1) -> first
        perm = [0] * n
        for j, q in enumerate(order):
            perm[j] = q
        perms.append(perm)
    return perms


def p_closure(V, names, n):
    blocks, bnames = [], []
    for perm in half_partitions(n):
        blocks.append(apply_perm(V, perm, n))
        tag = "".join(str(p) for p in perm)
        bnames += [f"P[{tag}] {nm}" for nm in names]
    return dedupe(np.concatenate(blocks), bnames)


def span_dim(V):
    return int(np.linalg.matrix_rank(V, tol=1e-8))


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    ap.add_argument("--set", default="dict")
    ap.add_argument("--closure", default="K", help="K, P, or KP")
    ap.add_argument("--k-subsets", default="all",
                    help="'all', 'blocks' (A a union of whole blocks) or 'maxweight:W' (|A| <= W)")
    a = ap.parse_args(argv[1:])
    n, V, names = load_census_letters(a.case, a.set)
    t0 = time.time()
    print(f"case {a.case} set {a.set}: {V.shape[0]} letters, span dim {span_dim(V)}")
    subsets = None
    tag = a.closure
    if a.k_subsets == "blocks":
        blocks = CASES[a.case]["blocks"]
        bmasks = [sum(1 << (n - 1 - j) for j in blk) for blk in blocks]
        subsets = [0, bmasks[0], bmasks[1], bmasks[0] | bmasks[1]]
        tag += "b"
    elif a.k_subsets.startswith("maxweight:"):
        wmax = int(a.k_subsets.split(":")[1])
        subsets = [m for m in range(1 << n) if weight(m) <= wmax]
        tag += f"w{wmax}"
    if "P" in a.closure:
        V, names = p_closure(V, names, n)
        print(f"  partition closure: {V.shape[0]} letters, span dim {span_dim(V)} "
              f"({time.time() - t0:.1f}s)")
    if "K" in a.closure:
        V, names = k_closure(V, names, n, subsets)
        print(f"  K closure: {V.shape[0]} letters, span dim {span_dim(V)} "
              f"({time.time() - t0:.1f}s)")
    os.makedirs(RESULTS, exist_ok=True)
    path = os.path.join(RESULTS, f"letters_{a.case}_{a.set}{tag}.npz")
    np.savez_compressed(path, V=V, names=np.array(names))
    print(f"  written {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
