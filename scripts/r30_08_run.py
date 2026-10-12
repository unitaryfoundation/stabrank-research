"""r30_08_run.py -- levels N0+1..NMAX for all symmetric targets t^(n)_S: exact chi and the
complete optimal list by the four slice lifts (route file Lemma 1.1, S0373(4)); otherwise an
interval [lo, hi] with an explicit witness (r30_08_ub); spans and depths of complete lists.
Usage: python scripts/r30_08_run.py BASE.pkl NMAX OUTPREFIX [NPROC]
Output: OUTPREFIX_n.pkl per level: {S: dict(lo, hi, decs, used, wit, spans)}.
"""
import sys, os, time, pickle, itertools
from collections import Counter
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_08_lib import tvec, slices, check, depth, span_key, xflip      # noqa: E402
from r30_08_lift import lift_target                                    # noqa: E402
from r30_08_ub import glue, pglue, comb, ones, nterms                  # noqa: E402


def subsets(n):
    for k in range(0, n + 2):
        for S in itertools.combinations(range(n + 1), k):
            yield frozenset(S)


def spaninfo(arg):
    dec, t = arg
    res = depth(dec[0], t)
    return span_key(res[4], res[5]), (res[0], res[1], res[2], tuple(res[3]))


def spans_of(decs, t, pool):
    sp = {}
    for key, val in pool.map(spaninfo, [(d, t) for d in decs], chunksize=4):
        sp.setdefault(key, val)
    return sp


def pdepth(d):
    """presented depth max(0, -min_j v(Dc_j / D)) of a decomposition."""
    if not d[0]:
        return 0
    from r26_04_amax import gval
    vD = gval((int(d[2]), 0))
    return max(0, -min(gval((int(round(c.real)), int(round(c.imag)))) - vD for c in d[1]))


def wkey(d):
    return (nterms(d), pdepth(d))


def witnesses(n, info, prev):
    """upper-bound witnesses at level n: glue, parity glue, then same-level fixpoint."""
    wit = {}
    full = frozenset(range(n + 1))
    for S in subsets(n):
        if not S:
            wit[S] = ([], [], 1)
            continue
        if info[S]["decs"]:
            wit[S] = min(info[S]["decs"], key=wkey)
            continue
        A, B, E, O = slices(n, S)
        c = [glue(prev[A], prev[B]), pglue(prev[E], prev[O], n)]
        wit[S] = min(c, key=wkey)
    changed = True
    while changed:
        changed = False
        for S in subsets(n):
            if not S or info[S]["decs"]:
                continue
            cands = [comb([(1, ones(n)), (-1, wit[full - S])])]
            rest = sorted(S)
            for k in range(1, len(rest)):
                for S1 in itertools.combinations(rest, k):
                    S1 = frozenset(S1)
                    if min(S1) == min(rest) and \
                            nterms(wit[S1]) + nterms(wit[S - S1]) < nterms(wit[S]) + 4:
                        cands.append(comb([(1, wit[S1]), (1, wit[S - S1])]))
            for T in subsets(n):
                if T and not (T & S) and \
                        nterms(wit[S | T]) + nterms(wit[T]) < nterms(wit[S]) + 4:
                    cands.append(comb([(1, wit[S | T]), (-1, wit[T])]))
            best = min(cands, key=wkey)
            if wkey(best) < wkey(wit[S]):
                wit[S] = best
                changed = True
    return wit


def fmt(S):
    return "{" + ",".join(str(j) for j in sorted(S)) + "}"


def report(n, S, d):
    if d["decs"] is not None:
        sp = d["spans"]
        es = [v[2] for v in sp.values()]
        prof = sorted(Counter((v[0], v[1], v[2]) for v in sp.values()).items())
        return ("n=%d S=%s chi=%d EXACT decs=%d spans=%d e_min=%d e_max=%d via=%s "
                "(|Sigma|,amax,e)=%s" % (n, fmt(S), d["lo"], len(d["decs"]), len(sp), min(es),
                                         max(es), "".join(d["used"]), prof))
    ws = d.get("witspan")
    return ("n=%d S=%s chi in [%d,%d] OPEN witness %s" % (n, fmt(S), d["lo"], d["hi"],
            "span (|Sigma|,amax,e,exps)=%s" % (ws,) if ws else "terms=%d" % nterms(d["wit"])))


if __name__ == "__main__":
    base, nmax, prefix = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    pool = Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 4)
    import r30_08_lift
    r30_08_lift.POOL = pool
    t0 = time.time()
    allinfo = pickle.load(open(base, "rb"))
    N0 = max(k[0] for k in allinfo)
    prevwit = {S: d["wit"] if "wit" in d else (min(d["decs"], key=wkey) if d["decs"]
                                                else ([], [], 1))
               for (m, S), d in allinfo.items() if m == N0}
    for n in range(N0 + 1, nmax + 1):
        lvl = {}
        for S in subsets(n):
            if S in lvl:
                continue
            if not S:
                lvl[S] = dict(lo=0, decs=[], used=[])
                continue
            lo, decs, used, ok = lift_target(n, S, allinfo)
            assert ok, ("slice cross-check failed", n, sorted(S))
            lvl[S] = dict(lo=lo, decs=decs, used=used)
            F = frozenset(n - j for j in S)
            if F != S:
                lvl[F] = dict(lo=lo, decs=[xflip(x, n) for x in decs] if decs else None,
                              used=used)
            print("  lifted n=%d S=%s lo=%d decs=%s %.0fs" % (n, fmt(S), lo,
                  len(decs) if decs else None, time.time() - t0), flush=True)
        for S in lvl:
            allinfo[(n, S)] = lvl[S]
        wit = witnesses(n, lvl, prevwit)
        for S in subsets(n):
            d = lvl[S]
            d["wit"] = wit[S]
            d["hi"] = d["lo"] if d["decs"] is not None else nterms(wit[S])
            if not S:
                continue
            t = tvec(n, S)
            check(wit[S], t)
            if d["decs"] is not None:
                for x in d["decs"]:
                    check(x, t)
                d["spans"] = spans_of(d["decs"], t, pool)
            elif d["hi"] == d["lo"]:
                d["witspan"] = spaninfo((wit[S], t))[1]
            print(report(n, S, d), flush=True)
        pickle.dump({(n, S): d for S, d in lvl.items()}, open("%s_%d.pkl" % (prefix, n), "wb"))
        print("level %d done %.0fs" % (n, time.time() - t0), flush=True)
        prevwit = wit
