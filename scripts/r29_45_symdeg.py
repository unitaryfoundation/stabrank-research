"""Route 45: brute-force F2 degrees of t_{3,r} and maj_n from the full truth table (no Lucas).

Usage: uv run --with numpy python scripts/r29_45_symdeg.py NMAX
For each n <= NMAX: ANF by the binary Moebius transform of the 2^n truth table, degree = max
weight of a monomial with odd coefficient.  Compared with S1482(a):
deg t_{3,r} = max{k <= n : k != -r mod 3}, and deg maj_n >= 2^floor(log2 n) (also printed
exactly).  Also S1480's counting threshold: the largest d with sum_{i<=d} C(n,i) < (1-H(eps)) 2^n.
"""
import sys
import math
import numpy as np


def anf_deg(v, n, pop):
    a = v.astype(np.uint8).copy()
    for k in range(n):
        b = a.reshape(-1, 2, 2 ** k)
        b[:, 1, :] ^= b[:, 0, :]
    idx = np.nonzero(a)[0]
    return int(pop[idx].max()) if len(idx) else -1


NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20
bad = 0
for n in range(2, NMAX + 1):
    pts = np.arange(2 ** n)
    pop = np.zeros(2 ** n, dtype=np.int64)
    for k in range(n):
        pop += (pts >> k) & 1
    d3 = [anf_deg(pop % 3 == r, n, pop) for r in range(3)]
    pred = [max(k for k in range(n + 1) if k % 3 != (-r) % 3) for r in range(3)]
    dm = anf_deg(2 * pop >= n, n, pop)
    lo = 2 ** int(math.floor(math.log2(n)))
    ok = d3 == pred and dm >= lo
    bad += not ok
    print(f"n={n:2d} deg t3={d3} predicted={pred} deg maj={dm} >= {lo}: {ok}")
print("mismatches:", bad)


def H(e):
    return -e * math.log2(e) - (1 - e) * math.log2(1 - e)


for eps in (1 / 8, 1 / 4, 0.45):
    out = []
    for n in (16, 64, 256, 1024, 4096):
        tot, s, d = 2 ** n, 0, -1
        lim = int((1 - H(eps)) * 10 ** 15) * tot // 10 ** 15
        while s + math.comb(n, d + 1) < lim:
            d += 1
            s += math.comb(n, d)
        out.append(f"n={n}: d*={d}, (n/2-d*)/sqrt(n)={(n / 2 - d) / math.sqrt(n):.3f}")
    print(f"eps={eps}: " + "; ".join(out))
