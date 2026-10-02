"""Exact stabilizer fidelity of layer targets by enumeration of all affine
flats of F_2^n, n <= 8.

For a 0/1 target t (indicator of a set Lambda) the stabilizer fidelity is
    F(t) = max_A 2^{-dim A} |A cap Lambda|^2 / |Lambda|,
the maximum over affine flats A: the indicator of A is a stabilizer state
with constant phase, and a phase can only lower |sum_{x in A cap Lambda}
conj(s(x))|.  The script enumerates every linear subspace V by reduced row
echelon form, counts |(x + V) cap Lambda| for every coset at once, and
records for each target the maximizing (dim, count).

Targets: the Dicke layers delta_{n,k} for all k, and the bipartite layer
delta_{a,1} (x) delta_{b,1} for a + b = n.  Output: JSON to
layer_fidelity.json with exact fractions F * |Lambda| = max 2^{-d} c^2, and a
markdown table on stdout.  Exact computation (integer arithmetic on counts).

Usage: layer_fidelity.py NMAX
"""
import itertools
import json
import os
import sys
import time
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def subspaces(n):
    """Yield every linear subspace of F_2^n as an int array of its points."""
    for d in range(n + 1):
        for piv in itertools.combinations(range(n), d):
            free = [(i, c) for i, p in enumerate(piv) for c in range(p + 1, n) if c not in piv]
            for bits in itertools.product((0, 1), repeat=len(free)):
                rows = [1 << p for p in piv]
                for (i, c), b in zip(free, bits):
                    if b:
                        rows[i] |= 1 << c
                pts = np.array([0], dtype=np.int64)
                for b in rows:
                    pts = np.concatenate([pts, pts ^ b])
                yield d, pts


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    results = {}
    for n in range(2, nmax + 1):
        N = 1 << n
        x = np.arange(N, dtype=np.int64)
        w = np.array([bin(i).count("1") for i in range(N)])
        targets = {}
        for k in range(n + 1):
            targets[f"dicke_{n}_{k}"] = (w == k).astype(np.int64)
        for a in range(1, n):
            b = n - a
            lo = x & ((1 << a) - 1)
            hi = x >> a
            wl = np.array([bin(int(i)).count("1") for i in lo])
            wh = np.array([bin(int(i)).count("1") for i in hi])
            targets[f"bip_{a}_{b}"] = ((wl == 1) & (wh == 1)).astype(np.int64)
        best = {name: (0, Fraction(0)) for name in targets}      # (d, count) with max 2^-d c^2
        bestval = {name: Fraction(-1) for name in targets}
        t0 = time.time()
        count = 0
        for d, pts in subspaces(n):
            count += 1
            idx = x[:, None] ^ pts[None, :]
            for name, L in targets.items():
                c = int(L[idx].sum(axis=1).max())
                val = Fraction(c * c, 1 << d)
                if val > bestval[name]:
                    bestval[name] = val
                    best[name] = (d, c)
        for name in targets:
            size = int(targets[name].sum())
            d, c = best[name]
            results[name] = dict(n=n, size=size, dim=d, count=c,
                                 F_times_size=str(bestval[name]),
                                 F=str(bestval[name] / size) if size else None,
                                 F_float=float(bestval[name] / size) if size else None)
        print(f"n={n}: {count} subspaces, {time.time() - t0:.1f}s", flush=True)
    with open(os.path.join(HERE, "layer_fidelity.json"), "w") as f:
        json.dump(results, f, indent=1)
    print("| target | |Lambda| | maximizing dim | count | F |Lambda| | F |")
    print("|---|---|---|---|---|---|")
    for name, r in results.items():
        if r["size"] and (name.startswith("dicke") and 0 < int(name.split("_")[2]) <= r["n"] // 2 or name.startswith("bip")):
            print(f"| {name} | {r['size']} | {r['dim']} | {r['count']} | {r['F_times_size']} | {r['F']} |")


if __name__ == "__main__":
    main()
