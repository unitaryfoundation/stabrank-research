"""r30_13_lift.py -- referee route 13: own slice-lemma lifts (S0373(4)) of the unions of layers
through the two coordinate slices and the two parity slices (route 08 Lemma 1.1, re-derived:
the slice sets are READ OFF the slice vectors and asserted to be unions of layers).
Usage: python scripts/r30_13_lift.py BASE4.pkl NMAX OUTPREFIX [ROUTE08LOG ...]
For each target: lo = max slice lower bound; every complete slice of rank lo is lifted and the
lifted lists must coincide (assert); empty lift => chi >= lo+1.  Lifting: v_j ranges over
{0} u {mu X^a Z^z u_j} (deduplicated Pauli orbit, r30_13_lib.pauli_orbit); matches found with a
complex-linear integer hash and verified exactly on the full vectors.
"""
import sys, os, time, pickle, itertools, re
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_13_lib import tvec, popc, make_dec, check, dkey, summary, pauli_orbit, is_symmetric  # noqa

from r30_13_lib import rkey  # noqa: E402
RNG = np.random.default_rng(13)
ORB = {}          # Pauli-orbit cache, keyed by the ray


def setof(v, m):
    pc = popc(m)
    assert np.all((v == 0) | (v == 1)), "slice not 0/1"
    S = set(int(w) for w in pc[v == 1])
    assert np.array_equal(v, tvec(m, S)), "slice is not a union of layers"
    return frozenset(S)


def ckey(z):
    return (np.rint(z.real).astype(np.int64) << 31) + np.rint(z.imag).astype(np.int64)


def lift(decs, other, side):
    N = len(other)
    w = RNG.integers(-2048, 2048, N) + 1j * RNG.integers(-2048, 2048, N)
    out = {}
    for st, Dc, D in decs:
        r = len(st)
        V = []
        for u in st:
            k = rkey(u)
            if k not in ORB:
                ORB[k] = np.concatenate([np.zeros((1, N)), pauli_orbit(u)])
            V.append(ORB[k])
        h = [Dc[j] * (V[j] @ w) for j in range(r)]
        T = D * (other @ w)
        if r == 1:
            cand = [(i,) for i in np.nonzero(ckey(h[0]) == ckey(T))[0]]
        else:
            grid = np.zeros([len(h[j]) for j in range(r - 1)], complex)
            for j in range(r - 1):
                shp = [1] * (r - 1)
                shp[j] = len(h[j])
                grid = grid + h[j].reshape(shp)
            need = ckey(T - grid)
            last = ckey(h[r - 1])
            hit = np.nonzero(np.isin(need, last))
            cand = []
            for idx in zip(*hit):
                k = ckey(T - grid[idx])
                for i in np.nonzero(last == k)[0]:
                    cand.append(tuple(int(a) for a in idx) + (int(i),))
        for c in cand:
            vs = [V[j][c[j]] for j in range(r)]
            if not np.array_equal(sum(Dc[j] * vs[j] for j in range(r)), D * other):
                continue
            new = [np.concatenate([u, v] if side == 0 else [v, u]) for u, v in zip(st, vs)]
            out[len(out)] = (new, Dc, D)
    return list(out.values())


def parity_perm(n):
    h = 1 << (n - 1)
    x = np.arange(1 << n)
    return (x & (h - 1)) | ((popc(n)[x] & 1) * h)


def lift_target(n, S, info):
    t = tvec(n, S)
    h = 1 << (n - 1)
    perm = parity_perm(n)
    tp = np.zeros_like(t)
    tp[perm] = t
    sl = []
    for nm, T, par in (("A", t, False), ("P", tp, True)):
        sl.append((nm + "0", setof(T[:h], n - 1), T[h:], 0, par))
        sl.append((nm + "1", setof(T[h:], n - 1), T[:h], 1, par))
    lo = max(info[(n - 1, X)][0] for _, X, _, _, _ in sl)
    res, used = [], []
    for nm, X, other, side, par in sl:
        r, decs = info[(n - 1, X)]
        if decs is None or r != lo or lo == 0:
            continue
        got = {}
        for new, Dc, D in lift(decs, other, side):
            st = [s[perm] for s in new] if par else new
            d = make_dec(st, t)
            assert d is not None and len(d[0]) == lo
            check(d, t)
            got.setdefault(dkey(d), d)
        res.append(got)
        used.append(nm)
    if not res:
        return lo, None, used
    ks = [set(g) for g in res]
    assert all(k == ks[0] for k in ks), ("slice cross-check failed", n, sorted(S), used)
    return (lo, list(res[0].values()), used) if ks[0] else (lo + 1, None, used)


def periodic(n, S):
    return all((j in S) == (j + 4 in S) for j in range(1, n - 4))


def route_log(files):
    """route 08 census lines -> {(n, S): (lo, decs, spans, emin, emax) or (lo, None...)}."""
    out = {}
    pe = re.compile(r"^n=(\d+) S=\{([\d,]*)\} chi=(\d+) EXACT decs=(\d+) spans=(\d+) "
                    r"e_min=(\d+) e_max=(\d+)")
    po = re.compile(r"^n=(\d+) S=\{([\d,]*)\} chi in \[(\d+),(\d+)\]")
    for f in files:
        for line in open(f):
            m = pe.match(line)
            if m:
                S = frozenset(int(a) for a in m.group(2).split(",") if a)
                out[(int(m.group(1)), S)] = tuple(int(m.group(k)) for k in (3, 4, 5, 6, 7))
                continue
            m = po.match(line)
            if m:
                S = frozenset(int(a) for a in m.group(2).split(",") if a)
                out[(int(m.group(1)), S)] = (int(m.group(3)), None, None, None, None)
    return out


INFO = {}
NPROC = int(os.environ.get("R13_NPROC", "1"))


def work(arg):
    n, S = arg
    lo, decs, used = lift_target(n, S, INFO)
    if decs is None:
        return lo, None, used, None, None
    t = tvec(n, S)
    return (lo, decs, used, summary(decs, t),
            all(is_symmetric(s, n) for d in decs for s in d[0]))


if __name__ == "__main__":
    base, nmax, prefix = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    if nmax == 0:
        base = sys.argv[3]
    if ":" in prefix:                             # OUTPREFIX:NPROC
        prefix, NPROC = prefix.split(":")[0], int(prefix.split(":")[1])
    ref = route_log(sys.argv[4:])
    t0 = time.time()
    B = pickle.load(open(base, "rb"))
    N0 = 4 if any(isinstance(S, tuple) for S in B) else max(max(S) for S in B if S)
    info = {(N0, frozenset()): (0, [])}           # resume from any own level pickle
    for S, v in B.items():
        if isinstance(S, tuple):                 # route 08 base format {(4, S): dict}
            if S[0] != 4:
                continue
            S, v = S[1], (v["lo"], [(list(d[0]), list(d[1]), d[2]) for d in v["decs"]])
        if S:
            info[(N0, S)] = v
    if nmax == 0:                                 # cmpbase: MY.pkl ROUTE.pkl
        mine = pickle.load(open(sys.argv[1], "rb"))
        same = sum(1 for S, (r, d) in mine.items() if info[(4, S)][0] == r and
                   {dkey(x) for x in d} == {dkey(x) for x in info[(4, S)][1]})
        print("base lists identical (ray sets) for %d of %d targets" % (same, len(mine)))
        sys.exit(0)
    from multiprocessing import get_context
    for n in range(N0 + 1, nmax + 1):
        info[(n, frozenset())] = (0, [])
        agree = differ = 0
        INFO.clear()
        INFO.update(info)
        Ss = [frozenset(S) for k in range(1, n + 2) for S in itertools.combinations(range(n + 1), k)]
        with get_context("fork").Pool(NPROC) as pool:
            res = pool.map(work, [(n, S) for S in Ss], chunksize=1)
        for S, (lo, decs, used, smry, sym) in zip(Ss, res):
            if True:
                info[(n, S)] = (lo, decs)
                if decs is not None:
                    nd, ns, emin, emax, prof = smry
                    mine = (lo, nd, ns, emin, emax)
                    print("n=%d S=%s chi=%d decs=%d spans=%d e_min=%d e_max=%d via=%s per=%d "
                          "allsym=%d sig=%s" % (n, sorted(S), lo, nd, ns, emin, emax,
                          "".join(used), periodic(n, S), sym, sorted(set(prof))), flush=True)
                else:
                    mine = (lo, None, None, None, None)
                    print("n=%d S=%s chi>=%d open per=%d" % (n, sorted(S), lo, periodic(n, S)),
                          flush=True)
                if (n, S) in ref:
                    if ref[(n, S)] == mine:
                        agree += 1
                    else:
                        differ += 1
                        print("  DIFFER route08=%s mine=%s" % (ref[(n, S)], mine), flush=True)
        cnt = {}
        for (m, S), (lo, decs) in info.items():
            if m == n and S:
                cnt[(lo, decs is not None)] = cnt.get((lo, decs is not None), 0) + 1
        print("level %d: (lo, complete) counts %s; vs route 08 log: agree %d differ %d; %.0fs"
              % (n, sorted(cnt.items()), agree, differ, time.time() - t0), flush=True)
        pickle.dump({S: v for (m, S), v in info.items() if m == n},
                    open("%s_%d.pkl" % (prefix, n), "wb"))

