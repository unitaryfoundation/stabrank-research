"""r30_08_vtp.py -- validate Type-P searches against an exhaustive list (n = 4).
For each target: (1) every Type-P decomposition is in the exhaustive list; (2) the S_n-closure
of the Type-P set contains every exhaustive decomposition that has a term inside a hyperplane
{x_k = c} for a side c whose slice was searched (c = 1 via slice A, c = 0 via slice B), or a
term inside a parity hyperplane {p = c} (c = 1 via E, c = 0 via O).
Usage: python scripts/r30_08_vtp.py EXH.pkl JUMP.pkl N
"""
import sys, os, pickle, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_08_lib import dkey, normalise, popc  # noqa: E402


def permute(dec, n, p):
    xs = np.arange(1 << n)
    img = sum(((xs >> k) & 1) << p[k] for k in range(n))
    out = []
    for s in dec[0]:
        v = np.zeros_like(s)
        v[img] = s
        out.append(v)
    return normalise(out, dec[1])[0]


def has_pure(dec, n, sides):
    pc = popc(n) & 1
    for s in dec[0]:
        pts = np.nonzero(np.abs(s) > 0.5)[0]
        for k in range(n):
            vals = set(((pts >> k) & 1).tolist())
            if len(vals) == 1 and ("A" if vals == {1} else "B") in sides:
                return True
        pv = set(pc[pts].tolist())
        if len(pv) == 1 and ("E" if pv == {1} else "O") in sides:
            return True
    return False


if __name__ == "__main__":
    E, J, n = pickle.load(open(sys.argv[1], "rb")), pickle.load(open(sys.argv[2], "rb")), \
        int(sys.argv[3])
    for S, r in J.items():
        ex = E[(n, S)]
        if ex["lo"] != r["lo"]:
            print(sorted(S), "rank differs", ex["lo"], r["lo"])
            continue
        exk = {dkey(d[0]): d for d in ex["decs"]}
        P = [dkey(d[0]) for d in r["P"]]
        ok1 = all(k in exk for k in P)
        clos = set()
        for d in r["P"]:
            for p in itertools.permutations(range(n)):
                clos.add(dkey(permute(d, n, p)))
        sides = set(c.split(":")[0] for c in r["cover"])
        need = [k for k, d in exk.items() if has_pure(d, n, sides)]
        ok2 = all(k in clos for k in need)
        print(sorted(S), "chi", ex["lo"], "exhaustive", len(exk), "typeP", len(P),
              "closure", len(clos), "needed", len(need), "subset", ok1, "complete", ok2)
