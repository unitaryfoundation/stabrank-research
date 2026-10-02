"""Rank-3 graph tiles of "sieve + merged junk" type (route R5, round 6).  Generalises the record tile T1.

Family: A = u + L a flat (L <= V_even(v)), Q quadratic on A with {Q=1} = E_1 u J where E_1 = A n W_2 (all the
weight-2 points of A) and J = the junk, {Q=1} \\ W_2.  Third term: a stabilizer state on a flat S with J <= S,
S \\ J <= W_2 \\ E_1, and 1_J of degree <= 2 on S (so that (+1 on S\\J, -1 on J) is a stabilizer phase).  Then
    1_{E_1 u (S\\J)} = (1/2) 1_A - (1/2)(-1)^Q 1_A + [ 1_{S\\J} - 1_J ],   chi <= 3,
and S is NOT required to lie inside A (this is what the earlier script missed).  |E| = |E_1| + |S| - |J|.
Min weight of RM(2,k) is 2^{k-2}, so dim S <= 2 + log2|J|: |J|=1 gives |E_2| <= 3, |J|=2 gives |E_2| <= 6.

usage: uv run --with numpy python -u scripts/dicke_tile_merge.py v [--dmin 4] [--jmax 2] [--mine 16]
"""
import argparse, itertools, time
import numpy as np
from dicke_tile_sieve import rref_subspaces, span_pts, nullspace_gf2, monomial_matrix


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("v", type=int)
    ap.add_argument("--dmin", type=int, default=4)
    ap.add_argument("--dmax", type=int, default=None)
    ap.add_argument("--jmax", type=int, default=2)
    ap.add_argument("--mine", type=int, default=16)
    a = ap.parse_args()
    v, t0 = a.v, time.time()
    W2 = np.array([(1 << i) | (1 << j) for i in range(v) for j in range(i + 1, v)], dtype=np.int64)
    isW2 = np.zeros(1 << v, dtype=bool); isW2[W2] = True
    ev = [(1 << i) | (1 << (v - 1)) for i in range(v - 1)]
    n = v - 1
    dmax = a.dmax if a.dmax is not None else n
    best = []
    for d in range(a.dmin, dmax + 1):
        Mon = monomial_matrix(d, 1 << d)
        for bc in rref_subspaces(n, d):
            Lb = []
            for c in bc:
                x = 0
                for i in range(n):
                    if (c >> i) & 1:
                        x ^= ev[i]
                Lb.append(x)
            Lp = span_pts(Lb)
            seen = set()
            for u in W2:
                A = Lp ^ int(u)
                key = int(A.min())
                if key in seen:
                    continue
                seen.add(key)
                Yi = np.flatnonzero(isW2[A]); Zi = np.flatnonzero(~isW2[A])
                nE1 = len(Yi)
                if nE1 + 3 * a.jmax < a.mine:
                    continue
                for jsz in range(0, a.jmax + 1):
                    for Jc in itertools.combinations(range(len(Zi)), jsz):
                        Jidx = np.array([Zi[t] for t in Jc], dtype=np.int64)
                        Jset = set(Jidx.tolist())
                        rest = np.array([z for z in Zi if z not in Jset], dtype=np.int64)
                        rows = Mon[rest] if len(rest) else np.zeros((0, Mon.shape[1]), np.uint8)
                        rhs = np.zeros(len(rest), np.uint8)
                        if jsz:
                            rows = np.concatenate([rows, Mon[Jidx]])
                            rhs = np.concatenate([rhs, np.ones(jsz, np.uint8)])
                        Aug = np.concatenate([rows, rhs[:, None]], 1)
                        B = nullspace_gf2(Aug)
                        part = None
                        hom = []
                        for r in B:
                            if r[-1] == 1 and part is None:
                                part = r[:-1]
                            elif r[-1] == 0:
                                hom.append(r[:-1])
                        if jsz and part is None:
                            continue
                        if jsz == 0:
                            part = np.zeros(Mon.shape[1], np.uint8)
                        k = len(hom)
                        if k > 18:
                            continue
                        H = np.stack(hom) if k else np.zeros((0, Mon.shape[1]), np.uint8)
                        base = (Mon @ part) % 2
                        hv = (Mon @ H.T) % 2 if k else None
                        for code in range(1 << k):
                            q = base.copy()
                            if k:
                                sel = np.array([(code >> t) & 1 for t in range(k)], dtype=np.uint8)
                                q = (q + (hv @ sel)) % 2
                            Tm = q == 1
                            E1pts = A[Tm & isW2[A]]
                            nE1 = len(E1pts)
                            if nE1 + 3 * max(jsz, 1) < a.mine:
                                continue
                            E1 = set(int(x) for x in E1pts)
                            cand = [int(x) for x in W2 if int(x) not in E1]
                            bonus, Sbest = 0, []
                            if jsz == 0:
                                bonus, Sbest = 0, []
                            elif jsz == 1:
                                j = int(A[Jidx[0]]); cs = set(cand)
                                if cand:
                                    bonus, Sbest = 1, [cand[0]]
                                for ia in range(len(cand)):
                                    for ib in range(ia + 1, len(cand)):
                                        c = j ^ cand[ia] ^ cand[ib]
                                        if c in cs and c != cand[ia] and c != cand[ib]:
                                            bonus, Sbest = 3, [cand[ia], cand[ib], c]
                                            break
                                    if bonus == 3:
                                        break
                            else:
                                j1, j2 = int(A[Jidx[0]]), int(A[Jidx[1]]); cs = set(cand)
                                for ia in range(len(cand)):
                                    b2 = j1 ^ j2 ^ cand[ia]
                                    if b2 in cs and b2 != cand[ia]:
                                        bonus, Sbest = 2, [cand[ia], b2]
                                        break
                                for ia in range(len(cand)):          # dim-3 flat S: bonus 6
                                    for ib in range(ia + 1, len(cand)):
                                        aa, bb = cand[ia], cand[ib]
                                        g2, g3 = j1 ^ aa, j1 ^ bb
                                        pts = [j1 ^ g2, j2 ^ g2, j1 ^ g3, j2 ^ g3,
                                               j1 ^ g2 ^ g3, j2 ^ g2 ^ g3]
                                        if len(set(pts)) == 6 and all(x in cs for x in pts):
                                            bonus, Sbest = 6, pts
                                            break
                                    if bonus == 6:
                                        break
                            tot = nE1 + bonus
                            if tot >= a.mine:
                                best.append((tot, nE1, jsz, bonus, d, sorted(E1), Sbest))
    best.sort(key=lambda t: -t[0])
    print(f"v={v}: {len(best)} rank-3 merge tiles with |E| >= {a.mine}; best |E| = "
          f"{best[0][0] if best else None}  [{time.time()-t0:.0f}s]")
    for t in best[:3]:
        print(f"  |E|={t[0]} eff={t[0]/3:.4f} (|E1|={t[1]}, |J|={t[2]}, bonus={t[3]}, dimA={t[4]}) "
              f"E1={t[5]} E2={t[6]}")


if __name__ == "__main__":
    main()
