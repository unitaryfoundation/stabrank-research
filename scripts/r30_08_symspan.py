"""r30_08_symspan.py -- lattice depth of every span of S_n-invariant stabilizer states.

The 18 symmetric rays on N qubits (round 15, Proposition 1): full cube i^{cw}(-1)^{d C(w,2)}
(8), even / odd weights (+-1)^{floor(w/2)} (2 + 2), GHZ {0,1^N} with (1, lam) (4), points 0
and 1^N (2).  For every linearly independent subset B (|B| <= 6) the span V = span(B) is
measured exactly by r29_22_lib.depth (Sigma(V) over ALL stabilizer rays of V, Smith form):
a_max(V), and e_min(V, t_S) for every union of layers t_S lying in V.
Usage: python scripts/r30_08_symspan.py N
"""
import sys, os, itertools
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_08_lib import popc, tvec, depth, span_key, normalise  # noqa: E402


def sym_rays(N):
    w = popc(N)
    out = []
    for c in range(4):
        for d in range(2):
            out.append((1j ** (c * w)) * ((-1.0) ** (d * (w * (w - 1) // 2))))
    for par in (0, 1):
        for sg in (0, 1):
            v = np.where(w % 2 == par, (-1.0) ** (sg * (w // 2)), 0).astype(complex)
            out.append(v)
    for lam in range(4):
        v = np.zeros(1 << N, complex)
        v[0], v[-1] = 1, 1j ** lam
        out.append(v)
    for x in (0, (1 << N) - 1):
        v = np.zeros(1 << N, complex)
        v[x] = 1
        out.append(v)
    return [normalise([v], [1])[0][0] for v in out]


if __name__ == "__main__":
    N = int(sys.argv[1])
    R = sym_rays(N)
    assert len(R) == 18
    targets = [frozenset(S) for k in range(1, N + 2)
               for S in itertools.combinations(range(N + 1), k)]
    T = {S: tvec(N, S) for S in targets}
    w = popc(N)
    rep = [int(np.argmax(w == j)) for j in range(N + 1)]       # one point per weight
    Rw = np.array([r[rep] for r in R])                          # weight profiles
    Tw = {S: t[rep] for S, t in T.items()}
    spans, worst = {}, Counter()
    for k in range(1, 7):
        for B in itertools.combinations(range(18), k):
            M = Rw[list(B)]
            if np.linalg.matrix_rank(M) < k:
                continue
            key = frozenset(i for i in range(18)
                            if np.linalg.matrix_rank(np.vstack([M, Rw[i]])) == k)
            if key in spans:
                continue
            res = depth([R[i] for i in B], np.zeros(1 << N))
            ins = []
            for S, tw in Tw.items():
                if np.linalg.matrix_rank(np.vstack([M, tw])) == k:
                    ins.append((S, depth([R[i] for i in B], T[S])[2]))
            spans[key] = (k, res[0], res[1], ins)
            worst[(k, res[1])] += 1
    print("N=%d symmetric spans: %d; (dim, a_max) counts: %s" % (N, len(spans),
          sorted(worst.items())), flush=True)
    emax = max((e for v in spans.values() for _, e in v[3]), default=0)
    print("N=%d max e_min(V, t_S) over symmetric spans containing a union of layers: %d"
          % (N, emax), flush=True)
    per = {}
    for v in spans.values():
        for S, e in v[3]:
            per.setdefault(S, []).append((v[0], e))
    if "--targets" in sys.argv:
        for S in sorted(per, key=lambda z: (len(z), sorted(z))):
            sig = min(k for k, _ in per[S])
            es = sorted(set(e for k, e in per[S] if k == sig))
            print("  S=%s symmetric rank %d, depths of the symmetric %d-spans %s" % (
                sorted(S), sig, sig, es), flush=True)
    if "--cmp" in sys.argv:          # compare with a level pickle of r30_08_run (same N)
        import pickle
        from collections import Counter as C2
        lvl = pickle.load(open(sys.argv[sys.argv.index("--cmp") + 1], "rb"))
        def isym(s):                                               # value depends on |x| only
            return all(np.allclose(s[w == j], s[w == j][0]) for j in range(N + 1))
        tally = C2()
        for (m, S), d in lvl.items():
            if m != N or not S:
                continue
            per_S = per.get(S)
            sig = min(k for k, _ in per_S) if per_S else None
            sdep = min(e for k, e in per_S if k == sig) if per_S else None
            if d.get("decs") is not None:
                allsym = all(isym(s) for dec in d["decs"] for s in dec[0])
                emin = min(v[2] for v in d["spans"].values())
                tally[("complete", sig is not None, d["lo"] == sig, allsym, emin == sdep
                       if sig is not None else emin)] += 1
            else:
                tally[("open", sig is not None, d["lo"], d["hi"], sig)] += 1
        for k, v in sorted(tally.items(), key=str):
            print("  cmp", k, v, flush=True)
    amax = max(v[2] for v in spans.values())
    deep = sorted(set(tuple(sorted(S)) for v in spans.values() for S, e in v[3] if e > 0))
    print("N=%d max a_max over all symmetric spans: %d; unions of layers with a deep symmetric "
          "span (%d): %s" % (N, amax, len(deep), deep), flush=True)
