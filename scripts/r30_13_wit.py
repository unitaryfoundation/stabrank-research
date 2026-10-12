"""r30_13_wit.py -- referee route 13: exact check of route 08's upper-bound witnesses.
Usage: python scripts/r30_13_wit.py M_n.pkl n [S ...]
Reads route 08's level pickle {(n,S): dict(lo, hi, decs, wit, ...)}; for every target with
decs None and lo == hi (chi exact, list incomplete) and for every S given (as 0,3,6), checks the
witness with OWN code: every term a stabilizer state (own test: affine support + quadratic
phase), D t = sum Dc_j s_j exactly; prints terms, presented depth, all-terms-symmetric.
"""
import sys, os, pickle
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_13_lib import tvec, pdepth, is_symmetric  # noqa: E402


def is_stab(v):
    P = [int(x) for x in np.nonzero(np.abs(v) > 0.5)[0]]
    if not P or np.max(np.abs(np.abs(v[P]) - 1)) > 1e-12 or np.max(np.abs(np.delete(v, P)), initial=0) > 0:
        return False
    x0 = P[0]
    Dset = {p ^ x0 for p in P}
    if any((a ^ b) not in Dset for a in Dset for b in Dset):
        return False
    basis = []
    span = {0}
    for d in sorted(Dset):
        if d not in span:
            basis.append(d)
            span |= {s ^ d for s in span}
    f = v / v[x0]
    a = []
    for g in basis:
        z = f[x0 ^ g]
        k = [kk for kk in range(4) if abs(z - 1j ** kk) < 1e-9]
        if not k:
            return False
        a.append(k[0])
    Q = {}
    for j in range(len(basis)):
        for k in range(j + 1, len(basis)):
            z = f[x0 ^ basis[j] ^ basis[k]] / (1j ** (a[j] + a[k]))
            if abs(z - 1) < 1e-9:
                Q[(j, k)] = 0
            elif abs(z + 1) < 1e-9:
                Q[(j, k)] = 1
            else:
                return False
    for d in Dset:
        coords = solve_coords(d, basis)
        e = sum(a[j] for j in range(len(basis)) if coords[j]) + 2 * sum(
            Q[(j, k)] for (j, k) in Q if coords[j] and coords[k])
        if abs(f[x0 ^ d] - 1j ** (e % 4)) > 1e-9:
            return False
    return True


def solve_coords(d, basis):
    import itertools
    for c in itertools.product((0, 1), repeat=len(basis)):
        s = 0
        for b, g in zip(c, basis):
            if b:
                s ^= g
        if s == d:
            return c
    raise AssertionError


if __name__ == "__main__":
    lvl = pickle.load(open(sys.argv[1], "rb"))
    n = int(sys.argv[2])
    extra = [frozenset(int(a) for a in s.split(",")) for s in sys.argv[3:]]
    for (m, S), d in sorted(lvl.items(), key=lambda z: (len(z[0][1]), sorted(z[0][1]))):
        if m != n or not S or not ((d.get("decs") is None and d["lo"] == d["hi"]) or S in extra):
            continue
        st, Dc, D = d["wit"]
        t = tvec(n, S)
        ok = all(is_stab(s) for s in st)
        tot = sum(c * s for c, s in zip(Dc, st))
        ok = ok and np.array_equal(tot, D * t)
        sym = all(is_symmetric(s, n) for s in st)
        print("n=%d S=%s lo=%d hi=%d witness terms=%d exact=%s depth=%d allsym=%d" % (
            n, sorted(S), d["lo"], d["hi"], len(st), ok, pdepth(d["wit"]), sym), flush=True)
