"""r30_18_eng.py -- exact rank by slice lifts (S0373(4)) for 0/1 targets on <= 8 qubits.

info(t) = dict(lo, hi, decs, wit): lo <= chi(t) <= hi; decs = complete list of optimal
decompositions when known (then lo = hi = chi).  n <= 4: exhaustive (r30_18_base, cached per
AGL class).  n >= 5: for every qubit q, slices a (x_q = 0), b (x_q = 1); lo = max slice lo;
if some slice has exact rank lo with a complete list, its lifts (r29_22_lib.lift; exact
re-verification) are the complete list of t when nonempty (S0373(4), exchanged form for b);
if every such lift is empty and one exists, chi(t) >= lo + 1.  hi from verified witnesses.
"""
import sys, os, pickle
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_22_lib import lift                                   # noqa: E402
from r30_18_lib import canon, move_dec, normalise, check, act  # noqa: E402
from r30_18_base import base_list                             # noqa: E402

MEMO, BASE = {}, {}
BASEFILE = ("attacks/round30-structure/logs/r30_18_base.pkl"
            if os.path.isdir("attacks/round30-structure/logs") else "logs/r30_18_base.pkl")
if os.path.exists(BASEFILE):
    BASE.update(pickle.load(open(BASEFILE, "rb")))


def save_base():
    pickle.dump(BASE, open(BASEFILE, "wb"))


def nq(t):
    return int(len(t)).bit_length() - 1


def key(t):
    return np.rint(t.real).astype(np.int8).tobytes() + np.rint(t.imag).astype(np.int8).tobytes()


def base_info(t, n):
    """complete list for n <= 4 through the AGL-canonical representative (0/1 targets)."""
    if not np.any(t):
        return dict(lo=0, hi=0, decs=[([], [], 1)], wit=([], [], 1))
    ck, p = canon(t, n)
    if (n, ck) not in BASE:
        c = act(p, t)
        BASE[(n, ck)] = base_list(c, n)
        save_base()
    r, decs = BASE[(n, ck)]
    inv = np.argsort(p)
    out = [move_dec(d, inv) for d in decs]
    assert all(check(d, t) for d in out)
    return dict(lo=r, hi=r, decs=out, wit=out[0])


def qperm(n, q):
    """perm[x] = index of x after moving qubit q to the top position."""
    x = np.arange(1 << n)
    low = x & ((1 << q) - 1)
    high = x >> (q + 1)
    return low | (high << q) | (((x >> q) & 1) << (n - 1))


def glue(da, db):
    """|0> a + |1> b on the top qubit from decompositions of a and b."""
    from math import lcm
    (sa, ca, Da), (sb, cb, Db) = da, db
    D = lcm(Da, Db)
    S = [np.concatenate([s, np.zeros_like(s)]) for s in sa] + \
        [np.concatenate([np.zeros_like(s), s]) for s in sb]
    C = [c * (D // Da) for c in ca] + [c * (D // Db) for c in cb]
    return (S, C, D)


def lifts(decs, other, side):
    out = {}
    for (states, Dc, D) in decs:
        for vs in lift(states, Dc, D, other):
            new = [np.concatenate([u, v] if side == 0 else [v, u]) for u, v in zip(states, vs)]
            s2, c2 = normalise(new, Dc)
            out.setdefault(b"".join(sorted(key(s) for s in s2)), (s2, c2, D))
    return list(out.values())


def info(t, extra_wit=None, log=None, cross=True):
    """lo, hi, decs (complete list or None), wit (verified witness of hi terms)."""
    t = np.asarray(t, dtype=np.complex128)
    n = nq(t)
    kk = key(t)
    if kk in MEMO:
        return MEMO[kk]
    if n <= 4:
        res = base_info(t, n)
        MEMO[kk] = res
        return res
    h = 1 << (n - 1)
    slices = []
    for q in range(n):
        perm = qperm(n, q)
        tp = np.zeros_like(t)
        tp[perm] = t
        a, b = tp[:h], tp[h:]
        slices.append((q, perm, tp, info(a), info(b)))
    lo = max(max(ia["lo"], ib["lo"]) for _, _, _, ia, ib in slices)
    wit, decs, tried = None, None, 0
    for q, perm, tp, ia, ib in slices:
        g = glue(ia["wit"], ib["wit"])
        if wit is None or len(g[0]) < len(wit[0]):
            wit = ([s[perm] for s in g[0]], g[1], g[2])
    if extra_wit is not None and len(extra_wit[0]) < len(wit[0]):
        wit = extra_wit
    for q, perm, tp, ia, ib in slices:
        for side, isl, other in ((0, ia, tp[h:]), (1, ib, tp[:h])):
            if isl["decs"] is None or isl["lo"] != lo or lo == 0:
                continue
            got = lifts(isl["decs"], other, side)
            tried += 1
            got = [normalise([s[perm] for s in d[0]], d[1]) + (d[2],) for d in got]
            got = [(d[0], d[1], d[2]) for d in got]
            for d in got:
                assert check(d, t)
            if decs is None:
                decs = got
            elif cross:
                k1 = set(b"".join(sorted(key(s) for s in d[0])) for d in decs)
                k2 = set(b"".join(sorted(key(s) for s in d[0])) for d in got)
                assert k1 == k2, ("slice cross-check failed", n, q, side)
            if not cross and decs:
                break
        if not cross and decs:
            break
    if lo == 0:
        res = dict(lo=0, hi=0, decs=[([], [], 1)], wit=([], [], 1))
    elif decs:
        res = dict(lo=lo, hi=lo, decs=decs, wit=decs[0])
    else:
        lo2 = lo + 1 if tried else lo
        assert check(wit, t)
        res = dict(lo=lo2, hi=len(wit[0]), decs=None, wit=wit)
        if res["hi"] == lo2 == lo:
            res["hi"] = lo2
    if log:
        log("n=%d lo=%d hi=%d decs=%s tried=%d" % (n, res["lo"], res["hi"],
            len(decs) if decs else None, tried))
    MEMO[kk] = res
    return res
