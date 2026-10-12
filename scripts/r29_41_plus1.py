"""Route 41 (round 29): 4-term decompositions of T = t^(n+1)_{3,j} of the shape
"lift of an optimal 3-term decomposition of one slice + one term supported on the other slice"
(upper bounds only; the case where all four terms meet both slices is not searched).

For D in L(c) (c = slice sigma of T, other slice d): find v_k in {0} u {mu P u_k} with
d - sum_k c_k v_k = c_4 s_4, s_4 a stabilizer state on n qubits (exact test r29_41_rank1).
Usage: uv run --with numpy python scripts/r29_41_plus1.py N J SIDE MAXHITS
  reads data/r29_41_lift_n{N}_mod{J'}.json or data/r29_41_rank3_n4_mod{J'}.json for the slice.
"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_41_lift import VAL, parse, tgt, orbit, DATA
from r29_41_rank1 import is_stab


def load(n, j):
    for fn in (f"{DATA}/r29_41_lift_n{n}_mod{j}.json", f"{DATA}/r29_41_rank3_n{n}_mod{j}.json"):
        if os.path.exists(fn):
            L = json.load(open(fn))
            return L["rank3"] if isinstance(L, dict) else L
    return None


def search(n, j, side, maxhits):
    jc = j if side == 0 else (j - 1) % 3          # slice used as base
    d = tgt(n, j - 1) if side == 0 else tgt(n, j)
    L = load(n, jc)
    hits = []
    for Di, D in enumerate(L):
        us = [VAL[np.array(s)] for s in D["states"]]
        cs = [parse(c) for c in D["coeffs"]]
        cz = [complex(float(c[0]), float(c[1])) for c in cs]
        V = [np.array([np.zeros(1 << n, complex)] + orbit(u, n)) * c for u, c in zip(us, cz)]
        for i0 in range(len(V[0])):
            for i1 in range(len(V[1])):
                R = (d - V[0][i0] - V[1][i1])[None, :] - V[2]
                A = np.abs(R)
                nzc = (A > 1e-9).sum(axis=1)
                mx = A.max(axis=1); mn = np.where(A > 1e-9, A, np.inf).min(axis=1)
                ok = (nzc > 0) & ((nzc & (nzc - 1)) == 0) & (np.abs(mx - mn) < 1e-9)
                for i2 in np.nonzero(ok)[0]:
                    if is_stab(R[i2]):
                        r4 = R[i2]; a = np.nonzero(np.abs(r4) > 1e-9)[0][0]
                        c4 = r4[a]
                        hits.append({"base": Di, "base_depth": D["depth"], "c4": [c4.real, c4.imag],
                                     "v": [int(i0), int(i1), int(i2)]})
                        print(f"hit: base {Di} (depth {D['depth']}), c4 = {c4:.4f}", flush=True)
                        if len(hits) >= maxhits:
                            return hits
    return hits


if __name__ == "__main__":
    n, j, side, mh = map(int, sys.argv[1:5])
    h = search(n, j, side, mh)
    print(f"T = t^({n+1})_(3,{j}), base side {side}: {len(h)} four-term decompositions found")
