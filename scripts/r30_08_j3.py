"""r30_08_j3.py -- complete list of 3-term decompositions of t = t^(5)_S when chi(t) >= 3 is
proved and the coordinate slice a = t^(4)_A has chi(a) = 2 (route file Lemma 3.4).

Terms s_j = |0>u_j + |1>v_j.  Cases at the last qubit:
 (P) some u_j = 0: the other two u's form an optimal decomposition of a (chi(a) = 2):
     free_lift of the optimal list of a (r30_08_free).
 (I) all u_j nonzero and independent: a 3-term decomposition of a; all of them come from the
     exhaustive enumerator (r29_41_rank3.run, complete for 3 terms), each lifted by
     r29_22_lib.lift (v_j in {0} u mu_4 P u_j, sum c_j v_j = b).
 (Dp) all u_j nonzero, dependent: they lie in Sigma(V) for a rank-attaining 2-span V of a; for
     each triple of rays of Sigma(V) the coefficient vectors form a line c0 + lam k; all
     (1 + 4*16)^3 slice choices tested for b - sum c0_j v_j = lam sum k_j v_j, all c_j != 0.
Usage: python scripts/r30_08_j3.py BASE4.pkl S(j1,j2,..) OUT.pkl NPROC
"""
import sys, os, time, pickle, itertools
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_41_rank3 import run as rank3_run                       # noqa: E402
from r29_41_exact import solve                                  # noqa: E402
from r30_08_lib import (tvec, slices, from_fractions, normalise, dkey, check, lift,
                        depth)                                  # noqa: E402
from r30_08_free import free_lift, orbit_with_zero              # noqa: E402
from r29_22_lib import sigma_vectors                            # noqa: E402

_B = None


def _init(b):
    global _B
    _B = b


def cat(u, v, side):
    return np.concatenate([u, v] if side == 0 else [v, u])


def lift_one(dec):
    other, side = _B
    states, Dc, D = dec
    out = []
    for vs in lift(states, Dc, D, other):
        new = [cat(u, v, side) for u, v in zip(states, vs)]
        s2, c2 = normalise(new, Dc)
        out.append((s2, c2, D))
    return out


def dep_case(decs, a, other, side):
    """case Dp: triples of rays of Sigma(V), V a rank-attaining span of a (|Sigma(V)| >= 3)."""
    out = {}
    seen = set()
    for dec in decs:
        res = depth(dec[0], a)
        sig = sigma_vectors(res[4], res[5])
        key = frozenset(dkey(sig))
        if key in seen or len(sig) < 3:
            continue
        seen.add(key)
        for tri in itertools.combinations(sig, 3):
            c0 = solve([tri[0], tri[1]], a)            # particular solution, c0_3 = 0
            kk = solve([tri[0], tri[1]], -tri[2])      # tri_3 = -(k1 tri_1 + k2 tri_2)
            if c0 is None or kk is None:
                continue
            C0d = from_fractions(list(tri[:2]), c0)
            Kd = from_fractions(list(tri[:2]), kk)
            D0, Dk = C0d[2], Kd[2]
            C0 = list(C0d[1]) + [0j]                   # c0 = C0 / D0
            K = list(Kd[1]) + [complex(Dk)]            # kernel k = K / Dk (k_3 = 1)
            Os = [orbit_with_zero(u) for u in tri]
            for i0, i1 in itertools.product(range(len(Os[0])), range(len(Os[1]))):
                X = D0 * other - C0[0] * Os[0][i0] - C0[1] * Os[1][i1]   # (D0 * X)
                Y = K[0] * Os[0][i0] + K[1] * Os[1][i1] + K[2] * Os[2]   # (Dk * Y), rows
                Xr = np.broadcast_to(X, Y.shape)
                p = np.argmax(np.abs(Y), axis=1)
                Yp = Y[np.arange(len(Y)), p]
                Xp = Xr[np.arange(len(Y)), p]
                ok = (np.abs(Yp) > 0.5) & np.all(np.abs(Xr * Yp[:, None] - Y * Xp[:, None]) < 1e-6,
                                                  axis=1)
                for i2 in np.nonzero(ok)[0]:
                    lam = (Xp[i2] / Yp[i2]) * Dk / D0        # c = c0 + lam k
                    cs = [C0[j] / D0 + lam * K[j] / Dk for j in range(3)]
                    if min(abs(z) for z in cs) < 1e-9:
                        continue
                    vs = [Os[0][i0], Os[1][i1], Os[2][i2]]
                    new = [cat(u, v, side) for u, v in zip(tri, vs)]
                    out[dkey(normalise(new, cs)[0])] = (new, cs)
    return out


def all3(n, a):
    """every 3-term decomposition of a (independent states, nonzero coefficients)."""
    Sts, maps, f2, f3 = rank3_run(n, a)
    full = set()
    for Dd in f3:
        for m in maps:
            full.add(tuple(sorted(int(m[i]) for i in Dd)))
    out = []
    for Dd in sorted(full):
        c = solve([Sts[i] for i in Dd], a)
        if c is not None and all(z != (0, 0) for z in c):
            out.append(from_fractions([Sts[i] for i in Dd], c))
    return out


def exact_dec(states, t):
    c = solve(states, t)
    assert c is not None and all(z != (0, 0) for z in c), "not a decomposition"
    d = from_fractions(states, c)
    s2, c2 = normalise(d[0], d[1])
    return (s2, c2, d[2])


if __name__ == "__main__":
    basef, S, side, outf = sys.argv[1], frozenset(int(z) for z in sys.argv[2].split(",")), \
        int(sys.argv[3]), sys.argv[4]
    npr = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    t0 = time.time()
    n = 5
    info = pickle.load(open(basef, "rb"))
    t = tvec(n, S)
    A, B, E, O = slices(n, S)
    X = (A, B, E, O)[side]
    T = t
    if side >= 2:                       # parity coordinates (route file Lemma 1.1(b))
        from r30_08_lib import parity_perm
        perm = parity_perm(n)
        T = np.zeros_like(t)
        T[perm] = t
    side_c = side % 2
    a, other = (T[:16], T[16:]) if side_c == 0 else (T[16:], T[:16])
    assert np.array_equal(a, tvec(4, X))
    assert info[(4, X)]["lo"] == 2 and info[(4, X)]["decs"], "slice must have chi = 2"
    L2 = info[(4, X)]["decs"]
    found, cnt = {}, {}
    P = {}
    for D in L2:
        P.update(free_lift(D, other, side_c))
    cnt["P"] = len(P)
    print("case P: %d  %.0fs" % (len(P), time.time() - t0), flush=True)
    L3 = all3(4, a)
    print("3-term decompositions of the slice: %d  %.0fs" % (len(L3), time.time() - t0),
          flush=True)
    with Pool(npr, initializer=_init, initargs=((other, side_c),)) as pl:
        res = pl.map(lift_one, L3, chunksize=64)
    I = [d for lst in res for d in lst]
    cnt["I"] = len(I)
    Dp = dep_case(L2, a, other, side_c)
    cnt["Dp"] = len(Dp)
    print("cases I: %d  Dp: %d  %.0fs" % (len(I), len(Dp), time.time() - t0), flush=True)
    for d in list(P.values()) + I + [(s, c, 1) for s, c in Dp.values()]:
        sts = d[0] if side < 2 else [s[perm] for s in d[0]]      # back to standard coords
        dec = exact_dec(sts, t)
        check(dec, t)
        found.setdefault(dkey(dec[0]), dec)
    print("S=%s side=%d: 3-term decompositions %d (P %d, I %d, Dp %d)  %.0fs" % (
        sorted(S), side, len(found), cnt["P"], cnt["I"], cnt["Dp"], time.time() - t0), flush=True)
    pickle.dump(dict(S=S, side=side, decs=list(found.values()), cnt=cnt), open(outf, "wb"))
