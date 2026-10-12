#!/usr/bin/env python3
"""Round 30 route 17: best column bound over ALL F_2-subspaces L of dimension D <= 4 for a
dual-hyperoval union U in F_2^{2e}: rho_2(1_U) <= sum over cosets c+L of rho_2(1_{U cap (c+L)}),
the sections read in F_2^D through a basis of L, rho_2 on F_2^D from the exact BFS table
(r30_17_tab.bfs_table).  Prints the best value, the number of L attaining it, and a histogram.
Usage: r30_17_cols.py E NAME P0 D"""
import sys
import numpy as np
import r30_17_lib as L
import r30_17_hyper as Hy
from r30_17_tab import bfs_table


def main(argv):
    e, name, i0, D = int(argv[0]), argv[1], int(argv[2]), int(argv[3])
    n = 2 * e
    f = Hy.opoly(e, name)
    assert Hy.is_opoly(f, e)
    U = L.check_exact_cover(Hy.cover(f, e, i0))
    Ub = np.array([(U >> x) & 1 for x in range(1 << n)], dtype=np.int64)
    table = bfs_table(D, L.all_flats(D)).astype(np.int64)
    xs = np.arange(1 << n, dtype=np.int64)
    pw = 1 << np.arange(1 << D, dtype=np.int64)
    best, nbest, hist = None, 0, {}
    for rows in L.subspaces(n, D):
        off = np.array(L.span(rows), dtype=np.int64)  # off[g] = sum of rows i with bit i of g
        key = np.min(xs[:, None] ^ off[None, :], axis=1)
        reps = np.unique(key)
        secs = Ub[reps[:, None] ^ off[None, :]]
        tot = int(table[secs @ pw].sum())
        hist[tot] = hist.get(tot, 0) + 1
        if best is None or tot < best:
            best, nbest = tot, 1
        elif tot == best:
            nbest += 1
    print("e=%d %s P0=%d K=%d D=%d: best column bound %d (attained by %d subspaces); histogram %s"
          % (e, name, i0, (1 << e) + 1, D, best, nbest, sorted(hist.items())[:8]), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
