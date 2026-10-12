"""r30_08_merge.py -- merge Type-P results (r30_08_jump) and complete jump lists (r30_08_j3)
into a level pickle, so that the next level can lift from them.
Rules: a nonempty complete j3 list makes the target EXACT (chi = 3, its list complete); an
empty one raises lo to 4.  A nonempty Type-P list proves chi = lo (lo is a proved lower bound)
and becomes the witness; the list is kept as 'P' (partial: Type F not enumerated).
Usage: python scripts/r30_08_merge.py LEVEL.pkl N OUT.pkl [JUMP.pkl] [J3.pkl ...] [--np K]
"""
import sys, os, pickle
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_08_lib import tvec, check, xflip, dkey          # noqa: E402
from r30_08_run import spans_of, report, fmt            # noqa: E402

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    levf, n, outf = args[0], int(args[1]), args[2]
    lvl = pickle.load(open(levf, "rb"))
    pool = Pool(4)
    for f in args[3:]:
        dat = pickle.load(open(f, "rb"))
        if "decs" in dat and "S" in dat:                       # one j3 result
            S = dat["S"]
            pairs = [(S, dat["decs"])]
            F = frozenset(n - j for j in S)
            if F != S:
                pairs.append((F, [xflip(x, n) for x in dat["decs"]]))
            for T, decs in pairs:
                d = lvl[(n, T)]
                if d["decs"] is not None:                     # already merged (other side)
                    assert set(map(lambda x: dkey(x[0]), decs)) == \
                        set(map(lambda x: dkey(x[0]), d["decs"])), "j3 side mismatch"
                    print("j3 cross-check OK", fmt(T), flush=True)
                    continue
                if d["lo"] == 4 and not decs:
                    print("j3 cross-check OK (empty)", fmt(T), flush=True)
                    continue
                assert d["decs"] is None and d["lo"] == 3 and (d["lo"] == 3 or not decs), \
                    (fmt(T), d["lo"])
                t = tvec(n, T)
                for x in decs:
                    check(x, t)
                if decs:
                    d["decs"], d["hi"], d["used"] = decs, 3, ["J3"]
                    d["spans"] = spans_of(decs, t, pool)
                    d["wit"] = decs[0]
                else:
                    d["lo"] = 4
                print("j3", report(n, T, d), flush=True)
        else:                                                    # Type-P results
            for S, r in dat.items():
                d = lvl[(n, S)]
                if d["decs"] is not None or not r["P"]:
                    continue
                t = tvec(n, S)
                for x in r["P"]:
                    check(x, t)
                assert len(r["P"][0][0]) == d["lo"]
                best = min(r["Pspans"].values(), key=lambda v: v[2])
                d["P"], d["Pspans"], d["cover"] = r["P"], r["Pspans"], r["cover"]
                d["hi"], d["wit"] = d["lo"], r["P"][0]
                d["witspan"] = best
                print("P   n=%d S=%s chi=%d (Type P) e_min<=%d" % (n, fmt(S), d["lo"], best[2]),
                      flush=True)
    pickle.dump(lvl, open(outf, "wb"))
    print("wrote", outf, flush=True)
