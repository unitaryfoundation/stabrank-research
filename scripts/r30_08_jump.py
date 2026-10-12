"""r30_08_jump.py -- Type-P search at the open targets of one level (route file Section 3.2).

For every open target t = t^(n)_S (no complete list; chi(t) >= lo proved by empty lifts) and
every slice X in {A, B, E, O} with chi(X) = lo - 1 and a complete list, free_lift finds ALL
lo-term decompositions whose other lo - 1 terms restrict to an optimal decomposition of X and
whose extra term lies in the opposite slice.  For X = A (resp. B) these are exactly the
lo-term decompositions with a term inside {x_n = 1} (resp. {x_n = 0}) (route file Lemma 3.2).
Usage: python scripts/r30_08_jump.py PREV.pkl LEVEL.pkl N OUT.pkl [NPROC]
"""
import sys, os, time, pickle
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_08_lib import tvec, slices, parity_perm, check, dkey, xflip   # noqa: E402
from r30_08_free import free_lift                                     # noqa: E402
from r30_08_lift import back                                          # noqa: E402
from r30_08_run import spans_of, fmt                                  # noqa: E402
from r30_08_dep import dep_case                                       # noqa: E402
from r30_08_lib import from_fractions, normalise                      # noqa: E402
from r29_41_exact import solve                                        # noqa: E402

_ARGS = None


def _init(a):
    global _ARGS
    _ARGS = a


def work(D):
    other, side = _ARGS
    return list(free_lift(D, other, side).values())


def typeP(n, S, prev, lo, pool):
    t = tvec(n, S)
    A, B, E, O = slices(n, S)
    perm = parity_perm(n)
    tp = np.zeros_like(t)
    tp[perm] = t
    h = 1 << (n - 1)
    found, cover = {}, []
    for nm, X, side, par in (("A", A, 0, False), ("B", B, 1, False),
                             ("E", E, 0, True), ("O", O, 1, True)):
        d = prev[X]
        if d["decs"] is None or d["lo"] != lo - 1 or lo - 1 == 0:
            continue
        T = tp if par else t
        other = T[h:] if side == 0 else T[:h]
        with Pool(pool, initializer=_init, initargs=((other, side),)) as pl:
            res = pl.map(work, d["decs"], chunksize=1)
        cnt = 0
        for lst in res:
            for dec in lst:
                if par:
                    dec = back(dec, perm)
                check(dec, t)
                found.setdefault(dkey(dec[0]), dec)
                cnt += 1
        a = T[:h] if side == 0 else T[h:]
        dp = dep_case(d["decs"], a, other, side) if "nodp" not in sys.argv else {}
        for sts in dp.values():
            if par:
                sts = [s[perm] for s in sts]
            c = solve(sts, t)
            assert c is not None and all(z != (0, 0) for z in c)
            dec = from_fractions(sts, c)
            dec = tuple(normalise(dec[0], dec[1])) + (dec[2],)
            check(dec, t)
            found.setdefault(dkey(dec[0]), dec)
        cover.append("%s:%d+Dp%d" % (nm, cnt, len(dp)))
    return found, cover


if __name__ == "__main__":
    prevf, levf, n, outf = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    npr = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    t0 = time.time()
    prev = {S: d for (m, S), d in pickle.load(open(prevf, "rb")).items() if m == n - 1}
    lvl = {S: d for (m, S), d in pickle.load(open(levf, "rb")).items() if m == n}
    out = {}
    only = None
    if len(sys.argv) > 6 and sys.argv[6] not in ("nodp", "all"):   # target list "j1,j2;..."
        only = set(frozenset(int(z) for z in s.split(",")) for s in sys.argv[6].split(";"))
    if True:
        for S in sorted(lvl, key=lambda z: (len(z), sorted(z))):
            d = lvl[S]
            if not S or d["decs"] is not None or S in out:
                continue
            if only is not None and S not in only:
                continue
            found, cover = typeP(n, S, prev, d["lo"], npr)
            decs = list(found.values())
            spans = {}
            if decs:
                with Pool(npr) as sp:                 # one pool at a time: <= npr + 1 processes
                    spans = spans_of(decs, tvec(n, S), sp)
            es = sorted(set(v[2] for v in spans.values()))
            out[S] = dict(lo=d["lo"], P=decs, Pspans=spans, cover=cover)
            F = frozenset(n - j for j in S)
            if F != S:
                sw = {"A": "B", "B": "A", "E": "O" if n % 2 else "E", "O": "E" if n % 2 else "O"}
                out[F] = dict(lo=d["lo"], P=[xflip(x, n) for x in decs], Pspans=spans,
                              cover=[sw[c[0]] + c[1:] for c in cover])
            print("n=%d S=%s lo=%d typeP decs=%d spans=%d depths=%s cover=%s wit=%d %.0fs"
                  % (n, fmt(S), d["lo"], len(decs), len(spans), es, cover,
                     len(d["wit"][0]), time.time() - t0), flush=True)
            pickle.dump(out, open(outf, "wb"))          # incremental
    pickle.dump(out, open(outf, "wb"))
    print("wrote", outf, flush=True)
