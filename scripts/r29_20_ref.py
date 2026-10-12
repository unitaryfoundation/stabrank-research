#!/usr/bin/env python3
"""Round 29 route 20: independent exact check of route 16 (S0921, S0924) on the explicit
two-strand chain of S0662: m = L+3, q_0 = x0 x1 + x2, F^0_1 = {x0=x2=0}, F^0_2 = {x0=1, x2=x1},
all translates c = 0, H^k_a = T^k_a cap {x_{k+2} = 0}, signs e^k_a (all +1, or random).
Sigma(V) = the M = 4L+2 pieces and u'^k_a - B^k_a, 1 <= k <= L-1 (S0663, refereed); cross-checked
against r29_02_rays.sigma_amax_rays.  Enumerates every 0/1 atom vector of V exactly, computes
e_min(V,t) exactly (Z_(2)-echelon of Sigma, S0101) and an exact blockwise upper bound UB(t) on
chi(t) (least number of real cell-constant stabilizer states per block, exact rank tests).
Usage: uv run --with numpy python scripts/r29_20_ref.py L one|rand seed [cross]
"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from r29_20_lib import is_real_stab, echelon_Z2, coords, depth, rank, atoms, min_span_count


def bit(x, i):
    return (x >> i) & 1


def build(L, signs, rng):
    m = L + 3
    r = max(1, math.ceil(math.log2(L + 1)))
    enc = lambda x, k: x | (k << m)
    G = range(1 << m)
    P = {}                                    # name -> dict point -> value
    blocks = [("G0", 0, [enc(x, 0) for x in G])]
    P["u0"] = {enc(x, 0): 1 for x in G}
    P["u'0"] = {enc(x, 0): (-1) ** ((bit(x, 0) * bit(x, 1) + bit(x, 2)) & 1) for x in G}
    F = [[x for x in G if bit(x, 0) == 0 and bit(x, 2) == 0],
         [x for x in G if bit(x, 0) == 1 and bit(x, 2) == bit(x, 1)]]
    eps = [1, 1]
    extra = []
    for k in range(L):                        # B^k_a, then level k+1 block T = F (c = 0)
        for a in range(2):
            e = 1 if signs == "one" else rng.choice((1, -1))
            P["B%d_%d" % (k, a)] = {**{enc(x, k): eps[a] for x in F[a]},
                                    **{enc(x, k + 1): e for x in F[a]}}
            T = F[a]
            blocks.append(("T%d_%d" % (k + 1, a), k + 1, [enc(x, k + 1) for x in T]))
            H = [x for x in T if bit(x, k + 3) == 0]
            P["u'%d_%d" % (k + 1, a)] = {enc(x, k + 1): (e if bit(x, k + 3) == 0 else -e) for x in T}
            if k + 1 < L:
                extra.append(("u'%d_%d" % (k + 1, a), "B%d_%d" % (k + 1, a)))
            F[a], eps[a] = H, e
    N = 1 << (m + r)
    return m, N, P, blocks, extra


def vec_of(d, N):
    return [d.get(p, 0) for p in range(N)]


def solve(cols, y):
    """exact coefficients c with sum c_i cols_i = y (cols independent, y in their span)."""
    s = len(cols)
    A = [[Fr(cols[i][j]) for i in range(s)] + [Fr(y[j])] for j in range(len(y))]
    piv, rk = [], 0
    for c in range(s):
        pr = next(i for i in range(rk, len(A)) if A[i][c] != 0)
        A[rk], A[pr] = A[pr], A[rk]
        A[rk] = [a / A[rk][c] for a in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[rk])]
        rk += 1
    return [A[i][s] for i in range(s)]


def main(argv):
    L, signs, seed = int(argv[0]), argv[1], int(argv[2])
    m, N, P, blocks, extra = build(L, signs, random.Random(seed))
    names = list(P)
    M = len(names)
    at = atoms([P[x] for x in names], N)
    K = len(at)
    rowof = lambda d: [d.get(A[0], 0) for A in at]
    for d in P.values():                      # atom-constancy of the pieces
        assert all(len({d.get(p, 0) for p in A}) == 1 for A in at)
    sigma = [P[x] for x in names] + [{p: P[a].get(p, 0) - P[b].get(p, 0)
                                       for p in set(P[a]) | set(P[b])
                                       if P[a].get(p, 0) != P[b].get(p, 0)} for a, b in extra]
    assert all(is_real_stab(s) for s in sigma), "Sigma element not a stabilizer state"
    dimV = rank([rowof(d) for d in sigma])
    print("L=%d signs=%s m=%d n=%d M=%d dimV=%d atoms K=%d |Sigma| (S0663) = %d" %
          (L, signs, m, (N - 1).bit_length(), M, dimV, K, len(sigma)), flush=True)
    assert dimV == M
    basis = echelon_Z2([rowof(d) for d in sigma])
    if len(argv) > 3 and argv[3] == "cross":
        import numpy as np
        from r29_02_rays import sigma_amax_rays
        enc = lambda d: np.array([-1 if d.get(p, 0) == 0 else (0 if d[p] == 1 else 2)
                                  for p in range(N)], dtype=np.int64)
        res = sigma_amax_rays([enc(P[x]) for x in names], return_sigma=True)
        print("cross-check r29_02_rays: |Sigma| =", res["nsigma"], "a_max =", res["amax"])
    # cells of each block, candidate stabilizer states per block (real, cell-constant)
    import itertools
    binfo = []
    for nm, lev, pts in blocks:
        cells = [A for A in at if A[0] in set(pts)]
        assert sum(len(A) for A in cells) == len(pts)
        cands = []
        for pat in itertools.product((0, 1, -1), repeat=len(cells)):
            nz = [v for v in pat if v]
            if not nz or nz[0] != 1:
                continue
            d = {p: v for A, v in zip(cells, pat) if v for p in A}
            if is_real_stab(d):
                cands.append(list(pat))
        binfo.append((nm, lev, cells, cands))
    hist, rows = {}, []
    for mask in range(1, 1 << K):
        t = [(mask >> j) & 1 for j in range(K)]
        e = depth(basis, t)
        if e is None:
            continue
        ub, dec = 0, []
        for nm, lev, cells, cands in binfo:
            y = [t[at.index(A)] for A in cells]
            s, comb = min_span_count(y, cands, len(cells) + 1)
            ub += s
            if s:
                cs = solve([cands[i] for i in comb], y)
                dec += [(nm, [cands[i] for i in comb][j], cs[j]) for j in range(s)]
        rows.append((mask, e, ub, dec))
        hist[e] = max(hist.get(e, 0), ub)
    print("0/1 vectors in V: %d; depth -> max UB: %s; max UB = %d (claimed 2L+2 = %d; "
          "S0921 bound 2L+2 for 0/1); max depth = %d (a_max 2L+2 = %d)" %
          (len(rows), dict(sorted(hist.items())), max(r[2] for r in rows), 2 * L + 2,
           max(r[1] for r in rows), 2 * L + 2), flush=True)
    deep = [r for r in rows if r[1] == 2 * L + 2]
    mask, e, ub, dec = max(deep, key=lambda r: r[2])
    tot = {}                                  # full-length exact verification of one deep t
    for nm, pat, c in dec:
        cells = next(b[2] for b in binfo if b[0] == nm)
        for A, v in zip(cells, pat):
            for p in A:
                tot[p] = tot.get(p, 0) + c * v
    tvec = {p: 1 for j, A in enumerate(at) if (mask >> j) & 1 for p in A}
    ok = all(tot.get(p, 0) == tvec.get(p, 0) for p in range(N))
    print("deep example: atoms %s, e_min(V,t) = %d, %d terms (< M = %d), exact sum check %s" %
          ([j for j in range(K) if (mask >> j) & 1], e, len(dec), M, ok))
    for nm, pat, c in dec:
        print("   %s * stab on block %s with cell values %s" % (c, nm, pat))


if __name__ == "__main__":
    main(sys.argv[1:])
