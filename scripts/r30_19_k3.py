"""r30_19_k3.py -- route 19: independent exact search for three-ancilla 0/1 lifts in V through
phi = 1 of given vectors (atom values) of an L = 1 chain.  Walsh slices b_z, z in F_2^3 \\ 0, from the
parity tuple set filtered by B_z; every plane {u, v, u+v} must be a {0,1,2}-valued two-ancilla
lift in V (columns + 4-slice stabilizer tests); then 8-slice columns and stabilizer tests.
Usage: python scripts/r30_19_k3.py trial "c1;c2;..." (each c = comma-separated atom values)"""
import sys, os, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r30_19_lib as G
import r30_19_mitm as T_

PLANES = [(1, 2, 3), (1, 4, 5), (2, 4, 6), (3, 4, 7), (1, 6, 7), (2, 5, 7), (3, 5, 6)]
_PC = {}


def stab_piece(C, O, l, idxs):
    """is the state with slices r_l, O[l][idxs[0]], O[l][idxs[1]], ... (z = 0, 1, 2, ...) a stabilizer state?"""
    key = (l,) + idxs
    if key not in _PC:
        _PC[key] = G.is_stab(np.concatenate([C["R"][l]] + [O[l][0][j] for j in idxs]),
                             np.concatenate([np.zeros(C["NP"], np.int64)] + [O[l][1][j] for j in idxs]))
    return _PC[key]


def run(C, O, cv, cap=3):
    cr = np.array(cv); ci = np.zeros_like(cr)
    Xr, Xi = G.scaled_coords(C, cr, ci)
    pr, pi = G.point_vec(C, cr, ci)
    Pr = T_.prods(O, Xr, Xi)
    T = np.array(T_.parity_set(Pr, C["den"], pr, pi), dtype=np.int64).reshape(-1, C["M"])
    br, bi = T_.bvals(Pr, C["den"], T)
    c3 = T_.columns([0] * 8, 3, 1)
    c2 = T_.columns([0] * 4, 2, 2)
    NP = C["NP"]
    allow = [{col[1] for col in c3[(int(pr[p]), 0)]} for p in range(NP)]   # same for every z != 0
    ok = np.array([all((int(br[t, p]), int(bi[t, p])) in allow[p] for p in range(NP)) for t in range(len(T))], dtype=bool)
    S = np.nonzero(ok)[0]
    b = br[S]
    assert (bi[S] == 0).all()
    tab3 = np.zeros((NP, 17, 17, 17), dtype=bool)
    for p in range(NP):
        for col in c2[(int(pr[p]), 0)]:
            assert all(z[1] == 0 for z in col)
            tab3[p, col[1][0] + 8, col[2][0] + 8, col[3][0] + 8] = True
    tab2 = tab3.any(axis=3)
    b8, ar = b + 8, np.arange(NP)
    stab_cache = {}

    def stab4(i, j, k):
        key = (i, j, k)
        if key not in stab_cache:
            stab_cache[key] = all(stab_piece(C, O, l, tuple(int(T[S[q], l]) for q in key)) for l in range(C["M"]))
        return stab_cache[key]
    valid = {}
    for i in range(len(S)):
        okj = tab2[ar[None, :], b8[i][None, :], b8].all(axis=1)
        for j in np.nonzero(okj)[0]:
            Mk = tab3[ar, b8[i], b8[j]]                       # (NP, 17)
            okk = Mk[ar[None, :], b8].all(axis=1)
            for k in np.nonzero(okk)[0]:
                if stab4(i, int(j), int(k)):
                    valid.setdefault((i, int(j)), set()).add(int(k))
    ntrip = sum(len(v) for v in valid.values())
    partner = {}
    for (i, j) in valid:
        partner.setdefault(i, set()).add(j)
    lifts = []

    def ext(assign, z):
        if z == 8:
            cols_ok = all((cv_p,) + tuple((int(b[assign[q], p]), 0) for q in range(1, 8)) in c3[cv_p]
                          for p, cv_p in [(p, (int(pr[p]), 0)) for p in range(NP)])
            if cols_ok and all(stab_piece(C, O, l, tuple(int(T[S[assign[q]], l]) for q in range(1, 8)))
                               for l in range(C["M"])):
                lifts.append(dict(assign))
            return len(lifts) >= cap
        cs = None
        for pl in PLANES:                       # planes completed at z: intersect the valid thirds
            if max(pl) == z:
                a1, a2 = [q for q in pl if q != z]
                v = valid.get((assign[a1], assign[a2]), set())
                cs = set(v) if cs is None else cs & v
        if cs is None:                          # z = 1, 2, 4: free, but must pair with the earlier ones
            cs = set(range(len(S)))
            for q in assign:
                cs &= partner.get(assign[q], set())
        for cand in sorted(cs):
            assign[z] = cand
            if ext(assign, z + 1):
                return True
        assign.pop(z, None)
        return False
    ext({}, 1)
    return len(T), len(S), ntrip, lifts


if __name__ == "__main__":
    C = G.chain(int(sys.argv[1]))
    O = [G.options(C, l) for l in range(C["M"])]
    for s in sys.argv[2].split(";"):
        t0 = time.time()
        cv = [int(v) for v in s.split(",")]
        nT, nS, ntrip, lifts = run(C, O, cv)
        print("c=%s: |T|=%d |S_z|=%d valid ordered plane triples %d; 3-ancilla lifts in V found: %d %s (%.0fs)" % (
            cv, nT, nS, ntrip, len(lifts), lifts[:1], time.time() - t0), flush=True)
