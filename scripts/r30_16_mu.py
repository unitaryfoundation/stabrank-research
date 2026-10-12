"""r30_16_mu.py -- round 30 route 16: multiplicities of layer decompositions.

For a decomposition t = sum_l b_l s_l (s_l = tau_l 1_{A_l}) report
  mu   = max_x #{l : x in A_l}            mu_L  = same over layer points (t = 1_{Lambda_k})
  mu_d = max_x #{l : x in A_l, v(b_l)<0}  mu_dL = same over layer points
  hd2  = #points with > 2 deep pieces, h2 = #points with > 2 pieces, e = presented depth.
Usage:
  r30_16_mu.py wit [CELL ...]          witnesses of r29_06_layer (LAPTOP ONLY, prints numbers)
  r30_16_mu.py pkl LEVEL.pkl N [all]   route 08 level pickle; single layers, or all t_S summary
"""
import os, sys, pickle
from fractions import Fraction
from math import lcm
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def vgauss(a, b):
    """varpi-adic valuation of the nonzero Gaussian integer a + b i."""
    assert a or b
    v = 0
    while (a - b) % 2 == 0:
        a, b = (a + b) // 2, (b - a) // 2
        v += 1
    return v


def v2(m):
    return (m & -m).bit_length() - 1


def vfrac(re, im):
    D = lcm(re.denominator, im.denominator)
    return vgauss(int(re * D), int(im * D)) - 2 * v2(D)


def stats(supps, vals, layer):
    S = np.array(supps, dtype=np.int64)
    deep = np.array([v < 0 for v in vals])
    cnt = S.sum(axis=0)
    dc = S[deep].sum(axis=0) if deep.any() else np.zeros(S.shape[1], dtype=np.int64)
    mx = lambda a, m: int(a[m].max()) if m.any() else 0
    allm = np.ones(S.shape[1], dtype=bool)
    return dict(M=len(vals), nd=int(deep.sum()), e=max([0] + [-v for v in vals]),
                mu=mx(cnt, allm), muL=mx(cnt, layer), mud=mx(dc, allm), mudL=mx(dc, layer),
                h2=int((cnt > 2).sum()), hd2=int((dc > 2).sum()))


def fmt(d):
    return "M=%(M)d deep=%(nd)d e=%(e)d mu=%(mu)d muL=%(muL)d mu_d=%(mud)d mu_dL=%(mudL)d " \
           "#(mult>2)=%(h2)d #(deep mult>2)=%(hd2)d" % d


def run_wit(names):
    import r29_06_layer as R
    names = names or (R.ORDER + ["D92", "D102"])
    for nm in names:
        k, path = R.CELLS[nm]
        path = os.path.join(R.ROOT, path)
        n, terms, coeffs = (R.parse_json if path.endswith(".json") else R.parse_lean)(path)
        states = [R.term_vector(n, *t) for t in terms]
        R.validate(n, k, states, coeffs)
        pc = np.array([bin(x).count("1") for x in range(1 << n)])
        d = stats([s >= 0 for s in states], [vfrac(a, b) for a, b in coeffs], pc == k)
        print("%-6s n=%d k=%d %s dims=%s" % (nm, n, k, fmt(d), sorted(t[0] for t in terms)),
              flush=True)
        vals = [vfrac(a, b) for a, b in coeffs]
        S = np.array([s >= 0 for s in states], dtype=np.int64)
        dp = [j for j, v in enumerate(vals) if v < 0]
        dc = S[dp].sum(axis=0) if dp else np.zeros(1 << n, dtype=np.int64)
        print("    deep-count histogram (all pts)", dict(Counter(dc.tolist())),
              " on layer", dict(Counter(dc[pc == k].tolist())),
              " weights of pts with deep count>2:", sorted(Counter(pc[dc > 2].tolist()).items()),
              " deep vals/dims:", [(vals[j], terms[j][0]) for j in dp], flush=True)


def dec_stats(dec, n, layer):
    states, Dc, D = dec
    vals = [vgauss(int(round(c.real)), int(round(c.imag))) - 2 * v2(D) for c in Dc]
    return stats([np.abs(s) > 0.5 for s in states], vals, layer)


def entries(lvl, n):
    for key, d in lvl.items():
        if isinstance(key, tuple) and len(key) == 2 and isinstance(key[0], int):
            if key[0] != n:
                continue
            S = key[1]
        else:
            S = key
        yield frozenset(S), d


def run_pkl(fn, n, mode):
    lvl = pickle.load(open(fn, "rb"))
    pc = np.array([bin(x).count("1") for x in range(1 << n)])
    agg = Counter()
    for S, d in sorted(entries(lvl, n), key=lambda z: (len(z[0]), sorted(z[0]))):
        decs = d.get("decs") or []
        comp = bool(decs)
        if not comp:
            if d.get("wit") is None:
                continue
            decs = [d["wit"]]
        mask = np.isin(pc, sorted(S))
        decs = [dec for dec in decs if len(dec[0]) > 0 and len(dec[0][0]) == 1 << n]
        if not decs:
            print("n=%d S=%s: no usable decomposition (skipped)" % (n, sorted(S)))
            continue
        sts = [dec_stats(dec, n, mask) for dec in decs]
        if mode == "layers" and len(S) != 1:
            continue
        if mode.startswith("S="):
            if S != frozenset(int(z) for z in mode[2:].split(",")):
                continue
            mode_eff = "layers"
        else:
            mode_eff = mode
        if mode_eff == "layers":
            mode = "layers"
        key = lambda f: (min(s[f] for s in sts), max(s[f] for s in sts))
        if mode == "layers":
            print("n=%d S=%s complete=%s ndecs=%d chi=%d e[min,max]=%s mu=%s muL=%s mu_d=%s "
                  "mu_dL=%s" % (n, sorted(S), comp, len(sts), sts[0]["M"], key("e"), key("mu"),
                                key("muL"), key("mud"), key("mudL")), flush=True)
            hist = Counter((s["e"], s["mu"], s["mud"]) for s in sts)
            print("    (e, mu, mu_d) histogram:", dict(sorted(hist.items())), flush=True)
        else:
            for s in sts:
                agg[(comp, s["e"], s["mud"], s["mu"])] += 1
                if s["mud"] >= 3:
                    agg[("mu_d>=3 at", tuple(sorted(S)), s["e"], s["mud"], s["hd2"])] += 1
            emin = min(s["e"] for s in sts)
            agg[("target", comp, emin, min(s["mud"] for s in sts if s["e"] == emin))] += 1
    if mode != "layers":
        for k_, v in sorted(agg.items(), key=str):
            print(k_, v)


if __name__ == "__main__":
    if sys.argv[1] == "wit":
        run_wit(sys.argv[2:])
    else:
        run_pkl(sys.argv[2], int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else "layers")
