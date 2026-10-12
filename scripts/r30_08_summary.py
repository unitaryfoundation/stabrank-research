"""r30_08_summary.py -- census of one level pickle (optionally merged with Type-P results).
Prints: complete cells by chi with e_min / e_max over all spans; exact-chi cells without a
complete list (lo = hi) with the witness-span depth; open intervals; the e_min = 2 list.
Usage: python scripts/r30_08_summary.py LEVEL.pkl N
"""
import sys, os, pickle
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_08_run import fmt  # noqa: E402

if __name__ == "__main__":
    lvl, n = pickle.load(open(sys.argv[1], "rb")), int(sys.argv[2])
    comp, exact, opn, deep = Counter(), Counter(), Counter(), []
    emax_all = 0
    for (m, S), d in sorted(lvl.items(), key=lambda z: (len(z[0][1]), sorted(z[0][1]))):
        if m != n or not S:
            continue
        if d.get("decs") is not None:
            es = [v[2] for v in d["spans"].values()]
            comp[(d["lo"], min(es), max(es))] += 1
            emax_all = max(emax_all, max(es))
            if min(es) > 0:
                deep.append((fmt(S), d["lo"], len(d["decs"]), len(d["spans"])))
        elif d["lo"] == d["hi"]:
            exact[(d["lo"], d["witspan"][2])] += 1
            if d["witspan"][2] > 0:
                deep.append((fmt(S), d["lo"], "witness-only", d["witspan"][2]))
        else:
            opn[(d["lo"], d["hi"])] += 1
    tot = sum(comp.values()) + sum(exact.values()) + sum(opn.values())
    print("n=%d targets %d" % (n, tot))
    print("complete lists (chi, e_min, max_V e): %s" % sorted(comp.items()))
    print("exact chi, list incomplete (chi, witness depth): %s" % sorted(exact.items()))
    print("open intervals (lo, hi): %s" % sorted(opn.items()))
    print("max depth over all spans of complete cells: %d" % emax_all)
    print("cells with e_min > 0 or only deep witnesses (%d):" % len(deep))
    for x in deep:
        print("   ", x)
