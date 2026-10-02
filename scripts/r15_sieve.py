"""R15 (round 7).  Exhaustive sweep of the graph-sieve + merge family on A = V_even(p).

KEY REPARAMETRISATION (proved in attacks/round7/15-tiles.md, Prop. S1).  Every quadratic Q on the
flat A = V_even(p) is determined by its restriction to {0} u (A n W_2), and in closed form

    Q(x) = c_0 * (1 + |x|/2)  +  e_H(supp x)      (mod 2),      x in V_even(p),

where H is an arbitrary graph on [p] and e_H(S) = #{edges of H inside S}.  Then
T = {Q=1} has T n W_2 = E(H) exactly, for either value of c_0, and the junk is

    J = { S subset [p] : |S| even, |S| != 2, e_H(S) = 1 + c_0 (1 + |S|/2) }.

So the *whole* rank-2 sieve family on V_even(p) is indexed by (H, c_0): 2^{C(p,2)+1} choices.
The associated bilinear form is the adjacency matrix A_H, so |T| = 2^{p-2} or 2^{p-2} +- 2^{p-2-h}
with 2h = rank_{F2}(A_H restricted to V_even(p)).

This script enumerates every (H, c_0) for a given p, keeps those whose junk is small, and then
searches for merge flats (Lemma M, generalised: any number k of merge flats, fresh vertices
allowed) giving a tile of rank <= 2+k.

usage: uv run --with numpy python -u scripts/r15_sieve.py --p 7 --v 11 --jmax 12 --mine 17 --kmax 2
"""
import argparse, itertools, sys, time
import numpy as np
from r15_merge import best_merge_one, best_merge_two, popc


def parity32(a):
    a = a ^ (a >> np.uint32(16))
    a = a ^ (a >> np.uint32(8))
    a = a ^ (a >> np.uint32(4))
    a = a ^ (a >> np.uint32(2))
    a = a ^ (a >> np.uint32(1))
    return (a & np.uint32(1)).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--p", type=int, default=7)
    ap.add_argument("--v", type=int, default=11, help="total qubits (fresh vertices for merges)")
    ap.add_argument("--jmax", type=int, default=12)
    ap.add_argument("--mine", type=int, default=17)
    ap.add_argument("--kmax", type=int, default=2, help="max number of merge flats")
    ap.add_argument("--hmin", type=int, default=0)
    ap.add_argument("--chunk", type=int, default=1 << 19)
    a = ap.parse_args()
    p, v = a.p, a.v
    edges = [(i, j) for i in range(p) for j in range(i + 1, p)]
    m = len(edges)
    assert m <= 31
    # even subsets of [p] that are NOT weight 2 (the possible junk positions)
    junkpos = [S for S in range(1 << p) if popc(S) % 2 == 0 and popc(S) != 2]
    Pmask = np.array([sum(1 << t for t, (i, j) in enumerate(edges)
                          if ((S >> i) & 1) and ((S >> j) & 1)) for S in junkpos], dtype=np.uint32)
    # Q(x) = c0*(1+|x|/2) + e_H(x);  junk at S  <=>  e_H(S) xor offs[S] == 1
    offs = {c0: np.array([(c0 * (1 + popc(S) // 2)) % 2 for S in junkpos], dtype=np.uint8)
            for c0 in (0, 1)}
    hmin = max(a.hmin, a.mine - 10 * a.kmax)
    print(f"p={p}: {m} edge slots, {1<<m} graphs, {len(junkpos)} junk positions, "
          f"keep |H|>={hmin}, |J|<={a.jmax}", flush=True)
    W2set = set(int((1 << i) | (1 << j)) for i in range(v) for j in range(i + 1, v))
    t0 = time.time()
    survivors = []
    total = 1 << m
    for c0 in (0, 1):
        off = offs[c0]
        for lo in range(0, total, a.chunk):
            hi = min(total, lo + a.chunk)
            Harr = np.arange(lo, hi, dtype=np.uint32)
            hw = np.zeros(hi - lo, dtype=np.int16)
            tmp = Harr.copy()
            for _ in range(m):
                hw += (tmp & np.uint32(1)).astype(np.int16)
                tmp >>= np.uint32(1)
            keep = hw >= hmin
            if not keep.any():
                continue
            Hk = Harr[keep]
            jc = np.zeros(len(Hk), dtype=np.int16)
            for t in range(len(junkpos)):
                jc += (parity32(Hk & Pmask[t]) ^ off[t]).astype(np.int16)
            good = np.flatnonzero(jc <= a.jmax)
            for gi in good:
                survivors.append((int(Hk[gi]), c0, int(hw[keep][gi]), int(jc[gi])))
    print(f"  {len(survivors)} (H,c0) survive the prune  [{time.time()-t0:.0f}s]", flush=True)
    # merge search
    best = []
    for (Hm, c0, nh, nj) in survivors:
        Hedges = [edges[t] for t in range(m) if (Hm >> t) & 1]
        E1 = set((1 << i) | (1 << j) for (i, j) in Hedges)
        off = offs[c0]
        Jpts = []
        for t, S in enumerate(junkpos):
            par = bin(Hm & int(Pmask[t])).count("1") % 2
            if par ^ int(off[t]) == 1:
                Jpts.append(S)
        Tset = set(Jpts) | E1
        if not Jpts:
            if nh >= a.mine:
                best.append((nh, 2, nh, 0, 0, Hedges, []))
            continue
        r1 = best_merge_one(Jpts, Tset, W2set)
        if r1 is not None:
            tot = nh + r1[0]
            if tot >= a.mine:
                best.append((tot, 3, nh, len(Jpts), r1[0], Hedges, r1[2]))
        if a.kmax >= 2:
            r2 = best_merge_two(Jpts, Tset, W2set)
            if r2 is not None:
                tot = nh + r2[0]
                if tot >= a.mine:
                    best.append((tot, 4, nh, len(Jpts), r2[0], Hedges,
                                 r2[1][2] + r2[2][2]))
    best.sort(key=lambda t: (-(t[0] / t[1]), -t[0]))
    print(f"  {len(best)} tiles with |E| >= {a.mine}", flush=True)
    for t in best[:15]:
        print(f"  |E|={t[0]} rank<={t[1]} eff={t[0]/t[1]:.4f}  |E1|={t[2]} |J|={t[3]} bonus={t[4]}",
              flush=True)
        print(f"      H={t[5]}", flush=True)
        print(f"      fresh={[[i for i in range(v) if (x>>i)&1] for x in t[6]]}", flush=True)
    if not best:
        # report the best efficiency seen at all, for calibration
        print("  (none) — recomputing best efficiency over all survivors", flush=True)
        rec = []
        for (Hm, c0, nh, nj) in survivors[:20000]:
            Hedges = [edges[t] for t in range(m) if (Hm >> t) & 1]
            E1 = set((1 << i) | (1 << j) for (i, j) in Hedges)
            Jpts = []
            off = offs[c0]
            for t, S in enumerate(junkpos):
                par = bin(Hm & int(Pmask[t])).count("1") % 2
                if par ^ int(off[t]) == 1:
                    Jpts.append(S)
            Tset = set(Jpts) | E1
            if not Jpts:
                rec.append((nh / 2, nh, 2, Hedges))
                continue
            r1 = best_merge_one(Jpts, Tset, W2set)
            if r1 is not None:
                rec.append(((nh + r1[0]) / 3, nh + r1[0], 3, Hedges))
        rec.sort(key=lambda t: -t[0])
        for t in rec[:8]:
            print(f"   eff={t[0]:.4f} |E|={t[1]} rank={t[2]} H={t[3]}", flush=True)
    print(f"DONE [{time.time()-t0:.0f}s]", flush=True)


if __name__ == "__main__":
    main()
