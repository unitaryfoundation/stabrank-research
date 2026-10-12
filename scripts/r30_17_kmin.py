#!/usr/bin/env python3
"""Round 30 route 17: complete small-n table, n = 4.  For every subset U of F_2^4 up to AGL(4,2)
(union-find orbits, r30_17_tab.orbits_n4): K_min(U) = least size of a multiset of flats inside U
covering every point of U exactly twice (complete DFS with branch and bound; such covers always
exist, e.g. a flat partition taken twice), rho_2(1_U) (exact BFS table) and pi(U) (exact).
Prints the distribution and every class with rho_2(1_U) >= K_min(U) - 1.  Usage: r30_17_kmin.py"""
import r30_17_lib as L
from r30_17_tab import bfs_table, orbits_n4


def kmin(U, flats, ub, nodes=None):
    """least K (<= ub); with a node budget returns (value, exact?)."""
    inside = [m for m in flats if m & U == m]
    big = max(bin(m).count("1") for m in inside)
    best, cnt = [ub], [0]

    def rec(n2, n1, k):
        cnt[0] += 1
        if nodes is not None and cnt[0] > nodes:
            return
        if not n2 and not n1:
            best[0] = min(best[0], k)
            return
        if k + -(-(2 * bin(n2).count("1") + bin(n1).count("1")) // big) >= best[0]:
            return
        live = n1 | n2
        x = (live & -live).bit_length() - 1
        for m in inside:
            if (m >> x) & 1 and m & live == m:
                rec(n2 & ~m, (n1 & ~m) | (n2 & m), k + 1)
    rec(U, 0, 0)
    if nodes is None:
        return best[0]
    return best[0], cnt[0] <= nodes


def main5(n, repsfile):
    """n = 5 (or any n <= 6) from a file of orbit representatives (r30_17_orb5.py)."""
    FL = L.all_flats(n)
    flats = sorted((m for d in FL for m in FL[d]), key=lambda m: -bin(m).count("1"))
    reps = [int(v) for v in open(repsfile).read().split()]
    print("n=%d: %d classes" % (n, len(reps)), flush=True)
    hist = {}
    for U in reps:
        if U == 0:
            continue
        p, pex = L.partition_number(U, FL, nodes=300000)
        K, kex = kmin(U, flats, 2 * p, nodes=300000)
        r, st = L.rho2_exact(n, U, 10, 300)
        hist[(K, r)] = hist.get((K, r), 0) + 1
        flag = "  <-- rho_2 >= K_min - 1" if r is not None and r >= K - 1 else ""
        print("U=%d |U|=%d K_min=%d%s rho_2=%s pi=%d%s%s" % (
            U, bin(U).count("1"), K, "" if kex else "(ub)", r, p, "" if pex else "(ub)", flag),
            flush=True)
    for key in sorted(hist, key=str):
        print("  K_min=%s rho_2=%s: %d classes" % (key[0], key[1], hist[key]), flush=True)


def main():
    n = 4
    FL = L.all_flats(n)
    flats = sorted((m for d in FL for m in FL[d]), key=lambda m: -bin(m).count("1"))
    dist = bfs_table(n, FL)
    orb = orbits_n4()
    reps = sorted(set(orb))
    print("n=4: %d AGL(4,2) classes of subsets" % len(reps), flush=True)
    hist, worst = {}, []
    for U in reps:
        if U == 0:
            continue
        p, _ = L.partition_number(U, FL)
        K = kmin(U, flats, 2 * p)
        r = int(dist[U])
        hist[(K, r)] = hist.get((K, r), 0) + 1
        if r >= K - 1 or p >= K:
            worst.append((U, bin(U).count("1"), K, r, p))
    for key in sorted(hist):
        print("  K_min=%d rho_2=%d: %d classes" % (key[0], key[1], hist[key]), flush=True)
    print("classes with rho_2 >= K_min - 1 or pi >= K_min (U, |U|, K_min, rho_2, pi):", flush=True)
    for w in worst:
        print("  ", w, flush=True)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 2:
        main5(int(sys.argv[1]), sys.argv[2])
    else:
        main()
