#!/usr/bin/env python3
"""Round 28 route 01: EVERY real single-flat family of M = 6 phases on the flat F_2^n (n = 4 or 5)
whose realised pattern set P = Phi(F_2^n), Phi = (q_1..q_5), has L_V/L_B-exponent >= 6 (so could have
a_max >= 6 > 2 log2 6), with the exact a_max of each.  Method: the deep pattern sets (921, as in
r26_04_real_M6.py) are taken up to column permutation; for each, three coordinates on which P is
injective are chosen, q_a runs over AGL(n,2)-orbit representatives (the symmetry group preserves
a_max), q_b over all quadratics, q_c vectorised over all quadratics; the image must equal the
projection of P, and then q_d, q_e are determined pointwise by P and tested for quadraticity.
Usage: python scripts/r28_01_realM6_thin.py n [procs]
"""
import itertools, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r26_04_amax import smith_exponents, sigma_and_amax

n = int(sys.argv[1]); N = 1 << n; t0 = time.time(); M = 6; ALL = range(32)
def expo(P):
    cols = [[(1, 0)] * len(P)] + [[((-1) ** ((p >> j) & 1), 0) for p in P] for j in range(5)]
    ex = smith_exponents(cols); return ex[-1] if len(ex) == M else None
seen, frontier = set(), []
for rows in itertools.combinations(range(1, 32), 5):
    P = frozenset((0,) + rows); e = expo(sorted(P))
    if e is not None and e >= 6: seen.add(P); frontier.append(P)
while frontier:
    new = []
    for P in frontier:
        for r in ALL:
            if r not in P:
                Q = P | {r}
                if Q not in seen:
                    e = expo(sorted(Q))
                    if e is not None and e >= 6: seen.add(Q); new.append(Q)
    frontier = new
def canon(P):
    return min(tuple(sorted(sum(((p >> j) & 1) << perm[j] for j in range(5)) for p in P)) for perm in itertools.permutations(range(5)))
reps = sorted({canon(P) for P in seen})
print("deep pattern sets %d, classes up to column permutation %d (%.0fs)" % (len(seen), len(reps), time.time() - t0), flush=True)
# quadratics without constant term on F_2^n as truth tables (bit x = q(x))
mons = [sum(((x >> j) & 1) << x for x in range(N)) for j in range(n)] + \
       [sum((((x >> j) & (x >> l)) & 1) << x for x in range(N)) for j in range(n) for l in range(j + 1, n)]
import functools
quads = sorted({functools.reduce(lambda u, w: u ^ w, (m for k, m in enumerate(mons) if (c >> k) & 1), 0) for c in range(1, 1 << len(mons))})
assert len(quads) == (1 << len(mons)) - 1
qset = set(quads); Q = np.array(quads, dtype=np.int64)
bits = [((Q >> x) & 1) for x in range(N)]                       # bits[x][k] = q_k(x)
def tt(expr): return sum(expr(x) << x for x in range(N))
b = lambda x, j: (x >> j) & 1
orbit_reps = [tt(lambda x: b(x, 0)), tt(lambda x: b(x, 0) & b(x, 1)), tt(lambda x: (b(x, 0) & b(x, 1)) ^ b(x, 2)),
              tt(lambda x: (b(x, 0) & b(x, 1)) ^ (b(x, 2) & b(x, 3)))]
if n >= 5: orbit_reps.append(tt(lambda x: (b(x, 0) & b(x, 1)) ^ (b(x, 2) & b(x, 3)) ^ b(x, 4)))
def process_class(P):
    hist, hits, deep_fams = {}, 0, []
    def record(fam):
        r = sigma_and_amax([np.array([2 * ((q >> x) & 1) for x in range(N)], dtype=np.int64) for q in fam])
        key = (len(P), r["amax"], tuple(r["exps"]), r["nsigma"]); hist[key] = hist.get(key, 0) + 1
        if r["amax"] >= 5: deep_fams.append((r["amax"], fam))
    inj = next(((a, bb, c) for a, bb, c in itertools.combinations(range(5), 3)
                if len({(p >> a) & 1 | ((p >> bb) & 1) << 1 | ((p >> c) & 1) << 2 for p in P}) == len(P)), None)
    if inj is None:   # fall back to an injective 4-projection (a, bb, c, d): level 3 by inclusion, level 4 by equality
        a, bb, c, d = next((t for t in itertools.combinations(range(5), 4)
                            if len({sum(((p >> t[i]) & 1) << i for i in range(4)) for p in P}) == len(P)))
        e = [j for j in range(5) if j not in (a, bb, c, d)][0]
        code4 = {sum(((p >> t) & 1) << i for i, t in enumerate((a, bb, c, d))): p for p in P}
        target4 = sum(1 << v for v in code4); target3 = sum(1 << (v & 7) for v in code4)
        for qa in orbit_reps:
            for qb in quads:
                if qb == qa: continue
                mask = np.zeros(len(quads), dtype=np.int64)
                for x in range(N):
                    mask |= np.int64(1) << ((((qa >> x) & 1) | ((qb >> x) & 1) << 1) | (bits[x] << 2))
                for k in np.nonzero((mask & ~np.int64(target3)) == 0)[0]:
                    qc = quads[k]
                    if qc in (qa, qb): continue
                    mask4 = np.zeros(len(quads), dtype=np.int64)
                    for x in range(N):
                        mask4 |= np.int64(1) << ((((qa >> x) & 1) | ((qb >> x) & 1) << 1 | ((qc >> x) & 1) << 2) | (bits[x] << 3))
                    for k4 in np.nonzero(mask4 == target4)[0]:
                        qd = quads[k4]
                        if qd in (qa, qb, qc): continue
                        qe = 0
                        for x in range(N):
                            p = code4[((qa >> x) & 1) | ((qb >> x) & 1) << 1 | ((qc >> x) & 1) << 2 | ((qd >> x) & 1) << 3]
                            qe |= ((p >> e) & 1) << x
                        if qe in qset and len({qa, qb, qc, qd, qe}) == 5:
                            record([0, qa, qb, qc, qd, qe]); hits += 1
        return P, hits, hist, deep_fams, "4-projection"
    a, bb, c = inj; others = [j for j in range(5) if j not in inj]
    code = {(p >> a) & 1 | ((p >> bb) & 1) << 1 | ((p >> c) & 1) << 2: p for p in P}
    target = sum(1 << v for v in code)
    for qa in orbit_reps:
        for qb in quads:
            if qb == qa: continue
            mask = np.zeros(len(quads), dtype=np.int64)
            for x in range(N):
                mask |= np.int64(1) << ((((qa >> x) & 1) | ((qb >> x) & 1) << 1) | (bits[x] << 2))
            for k in np.nonzero(mask == target)[0]:
                qc = quads[k]
                if qc in (qa, qb): continue
                rest = [0, 0]
                for x in range(N):
                    p = code[((qa >> x) & 1) | ((qb >> x) & 1) << 1 | ((qc >> x) & 1) << 2]
                    for i, j in enumerate(others): rest[i] |= ((p >> j) & 1) << x
                if all(r in qset for r in rest) and len({qa, qb, qc, rest[0], rest[1]}) == 5:
                    record([0, qa, qb, qc, rest[0], rest[1]]); hits += 1
    return P, hits, hist, deep_fams, "3-projection"


if __name__ == "__main__":
    import multiprocessing
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    hist, total_hits = {}, 0
    with multiprocessing.get_context("fork").Pool(procs) as pool:
        for P, hits, h, deep_fams, kind in pool.imap_unordered(process_class, reps):
            total_hits += hits
            for k, v in h.items(): hist[k] = hist.get(k, 0) + v
            for am, fam in deep_fams: print("   DEEP REALISATION a_max=%d fam=%s" % (am, fam), flush=True)
            print("   class %s (%s): %d realisations (%.0fs)" % ([format(p, "05b") for p in P], kind, hits, time.time() - t0), flush=True)
    for k in sorted(hist): print("   |P|=%d a_max=%s exps=%s |Sigma|=%d : %d" % (k[0], k[1], list(k[2]), k[3], hist[k]))
    print("n=%d total realisations %d, max a_max %s, done %.0fs" % (n, total_hits, max((k[1] for k in hist), default=None), time.time() - t0))
