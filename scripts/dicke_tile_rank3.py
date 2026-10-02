"""Rank-3 tiles: E = ({q=1} \\ S_+) u S_-, from  1_E = 1_{q=1} - eps(-1)^psi 1_S  (route R5, round 6).

Structure (derived in the report): a decomposition  1_E = (1/2)(1_A - (-1)^q 1_A) - eps (-1)^psi 1_S  with values
in {0,1} and support in W_2 forces, with T = {q=1} and S = S_+ u S_- the level sets of psi on S,
  S_+ = S n T,  S_- = S \\ T subset W_2,  T \\ S subset W_2,  E = (T \\ S_+) u S_- ,
and 1_{S_+} must have degree <= 2 as a function on the flat S.  So: enumerate the flat A = u + L (L <= V_even(v),
dim >= dmin), enumerate flats S <= A of small dimension, solve for all quadratics q on A vanishing on
Z \\ S  (Z = A \\ W_2), and test the conditions.  chi(E) <= 3, efficiency |E|/3.

Run: uv run --with numpy python -u scripts/dicke_tile_rank3.py v [--dmin 5] [--sdim 4] [--mine 16]
"""
import argparse, itertools, time
import numpy as np
from dicke_tile_sieve import rref_subspaces, span_pts, nullspace_gf2, monomial_matrix


def deg_le2(indicator, d):
    """indicator: 0/1 array of length 2^d indexed by affine coordinate vector.  Moebius transform, degree <= 2?"""
    f = indicator.astype(np.uint8).copy()
    for i in range(d):
        step = 1 << i
        idx = np.arange(1 << d)
        hi = idx[(idx >> i) & 1 == 1]
        f[hi] ^= f[hi ^ step]
    supp = np.flatnonzero(f)
    if len(supp) == 0:
        return True
    w = np.zeros(len(supp), dtype=np.int64)
    for i in range(d):
        w += (supp >> i) & 1
    return w.max() <= 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("v", type=int)
    ap.add_argument("--dmin", type=int, default=5)
    ap.add_argument("--dmax", type=int, default=None)
    ap.add_argument("--sdim", type=int, default=4)
    ap.add_argument("--mine", type=int, default=16)
    ap.add_argument("--rank", type=int, default=3)
    a = ap.parse_args()
    v, t0 = a.v, time.time()
    W2 = np.array([(1 << i) | (1 << j) for i in range(v) for j in range(i + 1, v)], dtype=np.int64)
    isW2 = np.zeros(1 << v, dtype=bool); isW2[W2] = True
    ev_basis = [(1 << i) | (1 << (v - 1)) for i in range(v - 1)]
    n = v - 1
    dmax = a.dmax if a.dmax is not None else n
    best = {}
    nA = 0
    for d in range(a.dmin, dmax + 1):
        Mon = monomial_matrix(d, 1 << d)
        for basis_c in rref_subspaces(n, d):
            Lbasis = []
            for bc in basis_c:
                x = 0
                for i in range(n):
                    if (bc >> i) & 1:
                        x ^= ev_basis[i]
                Lbasis.append(x)
            Lpts = span_pts(Lbasis)
            seen = set()
            for u in W2:
                A = Lpts ^ int(u)
                key = int(A.min())
                if key in seen:
                    continue
                seen.add(key)
                if isW2[A].sum() < a.mine:
                    continue
                nA += 1
                Zi = np.flatnonzero(~isW2[A])          # affine-coordinate indices of A \ W_2
                Zset = set(Zi.tolist())
                # enumerate flats S <= A of dim 0..sdim, as coordinate index sets
                for sd in range(0, a.sdim + 1):
                    for sb in rref_subspaces(d, sd):
                        Spts0 = span_pts(list(sb))
                        for off in range(1 << d):
                            Sidx = Spts0 ^ off
                            if int(Sidx.min()) != off:
                                continue
                            rest = np.array(sorted(Zset - set(Sidx.tolist())), dtype=np.int64)
                            if len(rest) == 0:
                                continue
                            B = nullspace_gf2(Mon[rest])
                            k = B.shape[0]
                            if k == 0 or k > 20:
                                continue
                            vals = (Mon @ B.T) % 2
                            for code in range(1, 1 << k):
                                sel = np.array([(code >> i) & 1 for i in range(k)], dtype=np.uint8)
                                q = (vals @ sel) % 2
                                T = q == 1
                                inS = np.zeros(1 << d, bool); inS[Sidx] = True
                                if (T & ~inS & ~isW2[A]).any():
                                    continue
                                if (~T & inS & ~isW2[A]).any():
                                    continue
                                Sp = T[Sidx]
                                if sd > 0 and not deg_le2(Sp.astype(np.uint8), sd):
                                    continue
                                Emask = (T & ~inS) | (~T & inS)
                                E = A[Emask]
                                if len(E) >= a.mine:
                                    best.setdefault(len(E), (d, sd, sorted(int(x) for x in E)))
    print(f"v={v}: {nA} flats A examined; rank-3 tiles found with |E| >= {a.mine}: "
          f"{sorted(best, reverse=True)[:6]}  [{time.time()-t0:.0f}s]")
    for m in sorted(best, reverse=True)[:3]:
        d, sd, E = best[m]
        print(f"  |E|={m} eff={m/3:.3f} dimA={d} dimS={sd} E={E}")


if __name__ == "__main__":
    main()
