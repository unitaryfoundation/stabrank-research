"""r30_08_lift.py -- slice-lemma lifts (S0373(4)) for symmetric targets, both slicings.

lift_slice(decs, other, side): decs = complete list of optimal decompositions of the slice on
side `side` (0 = |0> slice, 1 = |1> slice) of a target T = |0>T0 + |1>T1 (last qubit); returns
the complete list of decompositions of T with the same number of terms (S0373(4), and its
exchanged form for side 1), normalised and deduplicated, each re-verified exactly.
lift_target(n, S, lists): runs every applicable slice of route file Lemma 1.1.
"""
import numpy as np
from r30_08_lib import lift, tvec, slices, parity_perm, normalise, dkey, check


def _one(arg):
    (states, Dc, D), other, side = arg
    res = []
    for vs in lift(states, Dc, D, other):
        new = [np.concatenate([u, v] if side == 0 else [v, u]) for u, v in zip(states, vs)]
        s2, c2 = normalise(new, Dc)
        res.append((s2, c2, D))
    return res


POOL = None      # set by the driver to a multiprocessing.Pool for large lists


def lift_slice(decs, other, side):
    args = [(d, other, side) for d in decs]
    if POOL is not None and len(decs) > 8:
        res = POOL.map(_one, args, chunksize=4)
    else:
        res = [_one(a) for a in args]
    out = {}
    for lst in res:
        for d in lst:
            out.setdefault(dkey(d[0]), d)
    return out


def back(dec, perm):
    """states given in (y,p) coordinates -> standard coordinates: old[x] = new[perm[x]]."""
    states, Dc, D = dec
    s2, c2 = normalise([s[perm] for s in states], Dc)
    return (s2, c2, D)


def lift_target(n, S, info):
    """info[(n-1, S')] = dict(lo, hi, decs or None).  Returns (lo, decs or None, used, ok).
    decs is the complete optimal list when found.  `used` lists the slices lifted."""
    t = tvec(n, S)
    A, B, E, O = slices(n, S)
    names = (("A", A, 0, False), ("B", B, 1, False), ("E", E, 0, True), ("O", O, 1, True))
    lo = max(info[(n - 1, X)]["lo"] for _, X, _, _ in names)
    perm = parity_perm(n)
    tp = np.zeros_like(t)
    tp[perm] = t
    h = 1 << (n - 1)
    results, used = {}, []
    for nm, X, side, par in names:
        d = info[(n - 1, X)]
        if d["decs"] is None or d["lo"] != lo or lo == 0:
            continue
        T = tp if par else t
        other = T[h:] if side == 0 else T[:h]
        got = lift_slice(d["decs"], other, side)
        if par:
            got = dict((dkey(w[0]), w) for w in (back(v, perm) for v in got.values()))
        for v in got.values():
            check(v, t)
        results[nm] = got
        used.append(nm)
    if not results:
        return lo, None, used, True
    keysets = [set(r.keys()) for r in results.values()]
    ok = all(ks == keysets[0] for ks in keysets)
    first = next(iter(results.values()))
    if keysets[0]:
        return lo, list(first.values()), used, ok
    return lo + 1, None, used, ok
