"""r30_18_run.py -- table of chi(F o g) for block compositions (route 18, S1486).

Usage: python scripts/r30_18_run.py FAMILY [NPROC]
  A2: g = AND_2 (m=2), k=2 all F (mod input permutations) depending on both inputs (4 qubits)
  A3: g = AND_2, k=3 (6 qubits);  B: m=3, g in {AND_3, P3 (3 points), Q (maj_3)}, k=2 (6 qubits)
  C: m=4, k=2, g with chi(g), chi(1-g) >= 3 (8 qubits);  A4: g = AND_2, k=4 (8 qubits)
Each line: F (truth table, LSB = z=0), g, chi(F), chi(g), chi(1-g), chi^pm, [lo, hi], product.
"""
import sys, os, time, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_18_lib import comp, tab, check                     # noqa: E402
from r30_18_wit import witnesses                             # noqa: E402
import r30_18_eng as E                                       # noqa: E402

T0 = time.time()


def log(s):
    print("%7.0fs %s" % (time.time() - T0, s), flush=True)


def depends_all(F, k):
    return all(any(F[z] != F[z ^ (1 << j)] for z in range(1 << k)) for j in range(k))


def perm_classes(k):
    reps, seen = [], set()
    for bits in range(1 << (1 << k)):
        F = tuple((bits >> z) & 1 for z in range(1 << k))
        if not depends_all(F, k) or F in seen:
            continue
        reps.append(F)
        for p in itertools.permutations(range(k)):
            seen.add(tuple(F[sum(((z >> j) & 1) << p[j] for j in range(k))] for z in range(1 << k)))
    return reps


def chi_small(v):
    if not np.any(v):
        return 0
    return E.info(np.asarray(v, dtype=np.complex128))["lo"]


def declist(v, m):
    v = np.asarray(v, dtype=np.complex128)
    if not np.any(v):
        return ([], [], 1)
    if m == 0:
        return ([np.ones(1, np.complex128)], [complex(v[0])], 1)
    return E.info(v)["wit"]


def run_one(F, k, g, m, name):
    t = comp(F, k, g, m)
    best = None
    for nt, dec in witnesses(F, [g] * k, declist):
        if best is None or nt < len(best[0]):
            best = dec
    assert check(best, t), "structural witness wrong"
    res = E.info(t, extra_wit=best)
    cF = chi_small(np.array(F)) if k <= 4 else None
    cg, cgc = chi_small(g), chi_small(1 - np.asarray(g))
    pm = min(cg, cgc)
    log("F=%s g=%s k=%d m=%d chiF=%s chig=%d chigc=%d chipm=%d chi(Fog) in [%d,%d]%s "
        "prod=%s max=%s" % ("".join(map(str, F)), name, k, m, cF, cg, cgc, pm, res["lo"],
                            res["hi"], " EXACT decs=%d" % len(res["decs"]) if res["decs"] else "",
                            cF * pm if cF else None, max(cF, pm) if cF else None))
    return res


GS = {"AND2": (tab(lambda z: z[0] & z[1], 2), 2), "AND3": (tab(lambda z: z[0] & z[1] & z[2], 3), 3),
      "P3": (np.array([0, 1, 1, 1, 0, 0, 0, 0]), 3), "Q": (tab(lambda z: int(sum(z) >= 2), 3), 3)}

if __name__ == "__main__":
    jobs = []
    for fam in sys.argv[1].split(","):
        if fam == "V":       # validation against route 08 (S1761): W_5, D^5_2, t_{3,0}, sieve
            pc = np.array([bin(x).count("1") for x in range(32)])
            for nm, S in (("W5", {1}), ("D52", {2}), ("t30", {0, 3}), ("sieve", {1, 5})):
                r = E.info(np.isin(pc, sorted(S)).astype(np.complex128))
                log("validate %s lo=%d hi=%d decs=%s (route 08: W5 3/197, D52 2/1, t30 3/1, "
                    "sieve 2/36)" % (nm, r["lo"], r["hi"], len(r["decs"]) if r["decs"] else None))
        elif fam in ("A2", "A3", "A4"):
            k = int(fam[1])
            jobs += [(F, k, "AND2") for F in perm_classes(k)]
        elif fam == "B":
            jobs += [(F, 2, gn) for gn in ("AND3", "P3", "Q") for F in perm_classes(2)]
        else:
            raise SystemExit("unknown family " + fam)
    log("%d jobs" % len(jobs))
    for F, k, gn in jobs:
        g, m = GS[gn]
        run_one(F, k, g, m, gn)
    E.save_base()
    log("done")
