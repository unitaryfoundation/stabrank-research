"""R15 (round 7): exhaustive sweep of rank-(2+k) sieve+merge tiles inside the weight-K layer.

A = the parity flat {x in F_2^p : |x| = K mod 2} (dimension d = p-1, so p <= 7 for a full sweep),
Q = an arbitrary quadratic on A (all 2^{1+d+C(d,2)} of them), T = {Q=1},
E_1 = T n W_K, J = T \\ W_K, then merge flats S_i (fresh vertices allowed) as in Lemma M.

usage: uv run --with numpy python -u scripts/r15_klayer.py --p 7 --K 3 --v 11 --jmax 10 --mine 37
"""
import argparse, time
import numpy as np
from r15_merge import (flat_points, monomials, best_merge_one, best_merge_two, popc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--p", type=int, default=7)
    ap.add_argument("--K", type=int, default=3)
    ap.add_argument("--v", type=int, default=11)
    ap.add_argument("--jmax", type=int, default=10)
    ap.add_argument("--mine", type=int, default=37)
    ap.add_argument("--kmax", type=int, default=1)
    ap.add_argument("--chunk", type=int, default=1 << 16)
    ap.add_argument("--mono", action="store_true",
                    help="only purely-quadratic Q = e_G (no constant/linear part): 2^C(d,2) codes")
    a = ap.parse_args()
    p, K, v = a.p, a.K, a.v
    # parity flat: base = e_0 if K odd else 0 ; directions e_i + e_{p-1}
    base = 1 if (K % 2) else 0
    if K % 2:
        base = (1 << 0)
        basis = [(1 << i) ^ (1 << 0) for i in range(1, p)]
        # this is {x : |x| odd}? use base e_0 and directions e_i+e_0 -> all odd-weight? no:
        basis = [((1 << i) | (1 << (p - 1))) for i in range(p - 1)]
    else:
        basis = [((1 << i) | (1 << (p - 1))) for i in range(p - 1)]
        base = 0
    if K % 2:
        base = (1 << (p - 1))
    d = len(basis)
    pts = flat_points(base, basis)
    assert len(set(int(x) for x in pts)) == (1 << d)
    par = set(popc(int(x)) % 2 for x in pts)
    assert par == {K % 2}, par
    Mon = monomials(d)
    N = Mon.shape[1]
    pc = np.array([popc(int(x)) for x in pts])
    Widx = np.flatnonzero(pc == K)
    Zidx = np.flatnonzero(pc != K)
    WKset = set()
    for c in range(1 << v):
        if popc(c) == K:
            WKset.add(c)
    print(f"p={p} K={K}: dim A={d}, |A|={1<<d}, |A n W_K|={len(Widx)}, "
          f"{1<<N} quadratics, |W_K| in F_2^{v} = {len(WKset)}", flush=True)
    t0 = time.time()
    best = []
    shift = (1 + d) if a.mono else 0
    total = 1 << (N - shift)
    print(f"enumerating {total} quadratics (mono={a.mono})", flush=True)
    for lo in range(0, total, a.chunk):
        hi = min(total, lo + a.chunk)
        codes = np.arange(lo, hi, dtype=np.int64) << shift
        sel = ((codes[:, None] >> np.arange(N)[None, :]) & 1).astype(np.uint8)
        vals = (sel @ Mon.T) % 2                      # (chunk, 2^d)
        nE1 = vals[:, Widx].sum(axis=1)
        nJ = vals[:, Zidx].sum(axis=1)
        good = np.flatnonzero((nJ <= a.jmax) & (nE1 + 10 * a.kmax >= a.mine))
        for gi in good:
            val = vals[gi]
            E1 = [int(pts[t]) for t in Widx if val[t]]
            Jp = [int(pts[t]) for t in Zidx if val[t]]
            Tset = set(E1) | set(Jp)
            if not Jp:
                if len(E1) >= a.mine:
                    best.append((len(E1), 2, len(E1), 0, 0, E1, []))
                continue
            r1 = best_merge_one(Jp, Tset, WKset)
            if r1 is not None and len(E1) + r1[0] >= a.mine:
                best.append((len(E1) + r1[0], 3, len(E1), len(Jp), r1[0], E1, r1[2]))
            if a.kmax >= 2 and len(Jp) <= 12:
                r2 = best_merge_two(Jp, Tset, WKset)
                if r2 is not None and len(E1) + r2[0] >= a.mine:
                    best.append((len(E1) + r2[0], 4, len(E1), len(Jp), r2[0], E1,
                                 r2[1][2] + r2[2][2]))
    best.sort(key=lambda t: (-(t[0] / t[1]), -t[0]))
    print(f"{len(best)} tiles with |E| >= {a.mine}  [{time.time()-t0:.0f}s]", flush=True)
    seen = set()
    for t in best:
        key = (t[0], t[1])
        if key in seen:
            continue
        seen.add(key)
        print(f"  |E|={t[0]} rank<={t[1]} eff={t[0]/t[1]:.4f} |E1|={t[2]} |J|={t[3]} bonus={t[4]}",
              flush=True)
        print(f"     E1={[[i for i in range(v) if (x>>i)&1] for x in t[5]][:40]}", flush=True)
        print(f"     fresh={[[i for i in range(v) if (x>>i)&1] for x in t[6]]}", flush=True)
        if len(seen) >= 8:
            break
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
