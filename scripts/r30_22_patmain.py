#!/usr/bin/env python3
"""Round 30 route 22: driver for thin real cells (see r30_22_pat.py).
usage: r30_22_patmain.py r M extra trials seed [thr]
  random S (0 in S, |S| = M) and P (|P| = M + extra) in F_2^r with N_P of rank M;
  prints eps(P) distribution; for eps > thr (default 2*ceil(log2(M+1))) computes a_max of the
  holed span exactly and prints it.  Also hill-climbs P (swap one point) to raise eps."""
import sys
import random
import math
from collections import Counter
from r30_22_pat import eps, charmat, gamma_gens
from r30_22_lib import smith2


def amax_holed(P, S):
    N = charmat(P, S)
    G = gamma_gens(P, N)
    v = smith2([list(c) for c in zip(*G)]) if G else []
    return (2 * max(v) if v else 0), len(G), len(v)


def main():
    r, M, extra, trials, seed = map(int, sys.argv[1:6])
    thr = int(sys.argv[6]) if len(sys.argv) > 6 else 2 * math.ceil(math.log2(M + 1))
    rng = random.Random(seed)
    pts = list(range(1 << r))
    dist = Counter()
    hits = []
    for t in range(trials):
        S = [0] + rng.sample(pts[1:], M - 1)
        P = rng.sample(pts, M + extra)
        e, rk = eps(P, S)
        if rk < M:
            continue
        # hill climb: replace one point of P if eps does not drop
        for _ in range(40):
            k = rng.randrange(len(P))
            q = rng.choice([p for p in pts if p not in P])
            P2 = P[:k] + [q] + P[k + 1:]
            e2, rk2 = eps(P2, S)
            if rk2 == M and e2 >= e:
                P, e = P2, e2
        dist[e] += 1
        if e > thr:
            a, ng, rk3 = amax_holed(P, S)
            hits.append((e, a))
            print(f"HIT eps={e} amax={a} gens={ng} rank={rk3} S={S} P={sorted(P)}", flush=True)
    print(f"r={r} M={M} |P|={M+extra} thr={thr} eps-dist={sorted(dist.items())}")
    print(f"hits (eps, amax): {Counter(hits)}")


if __name__ == "__main__":
    main()
