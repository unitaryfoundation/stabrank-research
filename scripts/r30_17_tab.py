#!/usr/bin/env python3
"""Round 30 route 17: tabulate the unions found by r30_17_enum.py.  For each union U: least K of a
connected exact 2-cover found, rho_2(1_U) (n = 4: exact BFS table over all 2^16 functions;
n >= 5: SAT, r30_17_lib.rho2_exact), pi(U) (exact DFS) and, at n = 4, the AGL(4,2) orbit.
Prints per K: number of unions, max rho_2, max rho_2 - (K-1), max pi, and the worst witnesses.
Usage: r30_17_tab.py N ENUMFILE"""
import sys
import numpy as np
import r30_17_lib as L


def bfs_table(n, FL):
    N = 1 << (1 << n)
    dist = np.full(N, 127, dtype=np.int8)
    dist[0] = 0
    flats = np.array([m for d in FL for m in FL[d]], dtype=np.int64)
    front, k = np.array([0], dtype=np.int64), 0
    while front.size:
        k += 1
        nxt = np.unique((front[:, None] ^ flats[None, :]).ravel())
        nxt = nxt[dist[nxt] == 127]
        dist[nxt] = k
        front = nxt
    return dist


def orbits_n4():
    """union-find of all subsets of F_2^4 under AGL(4,2) (translation e_0, transvection
    e_0 -> e_0 + e_1, cyclic coordinate shift)."""
    n, N = 4, 16
    maps = [lambda x: x ^ 1, lambda x: x ^ (((x >> 0) & 1) << 1),
            lambda x: ((x << 1) | (x >> (n - 1))) & (N - 1)]
    parent = np.arange(1 << N, dtype=np.int64)
    masks = np.arange(1 << N, dtype=np.int64)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for g in maps:
        perm = [g(x) for x in range(N)]
        img = np.zeros(1 << N, dtype=np.int64)
        for x in range(N):
            img |= ((masks >> x) & 1) << perm[x]
        for a in range(1 << N):
            ra, rb = find(a), find(int(img[a]))
            if ra != rb:
                parent[max(ra, rb)] = min(ra, rb)
    return [find(a) for a in range(1 << N)]


def main(argv):
    n, path = int(argv[0]), argv[1]
    FL = L.all_flats(n)
    rows = []
    from r30_17_enum import maxcut_beta
    for line in open(path):
        v = [int(t) for t in line.split()]
        if len(v) == 2 + v[1]:  # C format: U K pieces
            b, ne = maxcut_beta(v[2:])
            rows.append((v[0], v[1], b, ne, v[2:]))
        else:
            rows.append((v[0], v[1], v[2], v[3], v[4:]))
    dist = bfs_table(n, FL) if n <= 4 else None
    orb = orbits_n4() if n == 4 else None
    best = {}
    for U, K, b, ne, pcs in rows:
        key = orb[U] if orb is not None else U
        if key not in best or K < best[key][1]:
            best[key] = (U, K, b, ne, pcs)
    print("n=%d: %d unions, %d classes" % (n, len(rows), len(best)), flush=True)
    stats = {}
    for key, (U, K, b, ne, pcs) in sorted(best.items()):
        r = int(dist[U]) if dist is not None else L.rho2_exact(n, U, 10, 300)[0]
        p, ex = L.partition_number(U, FL)
        s = stats.setdefault(K, [0, 0, -99, 0, None])
        s[0] += 1
        s[1] = max(s[1], r)
        if r - (K - 1) > s[2]:
            s[2], s[4] = r - (K - 1), (U, b, ne, r, p, pcs)
        s[3] = max(s[3], p)
    for K in sorted(stats):
        c, mr, md, mp, w = stats[K]
        print("K=%d: classes %d  max rho_2 %d  max rho_2-(K-1) %d  max pi %d  worst %s" %
              (K, c, mr, md, mp, w), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
