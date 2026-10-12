"""r30_08_mechrun.py -- mechanism census for one level pickle: for every target with a
complete list, the mechanism (r30_08_mech) of every deep span (one decomposition per span);
for open targets, of the deep spans among the Type-P/witness decompositions.
Usage: python scripts/r30_08_mechrun.py LEVEL.pkl N [NPROC]
"""
import sys, os, pickle
from collections import Counter
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_08_lib import tvec, depth, span_key  # noqa: E402
from r30_08_mech import mech                   # noqa: E402
from r30_08_run import fmt                     # noqa: E402


def one(arg):
    dec, t = arg
    res = depth(dec[0], t)
    if res[2] == 0:
        return span_key(res[4], res[5]), (0, "integral", [])
    return span_key(res[4], res[5]), mech(dec[0], t)


if __name__ == "__main__":
    lvl, n = pickle.load(open(sys.argv[1], "rb")), int(sys.argv[2])
    pool = Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 4)
    for (m, S), d in sorted(lvl.items(), key=lambda z: (len(z[0][1]), sorted(z[0][1]))):
        if m != n or not S:
            continue
        decs = d.get("decs") or d.get("P") or [d["wit"]]
        kind = "complete" if d.get("decs") else ("typeP" if d.get("P") else "witness")
        t = tvec(n, S)
        sp = {}
        for key, val in pool.map(one, [(x, t) for x in decs], chunksize=8):
            sp.setdefault(key, val)
        cnt = Counter((v[0], v[1]) for v in sp.values())
        ex = sorted(set(str(v[2]) for v in sp.values() if v[0] > 0))[:3]
        print("n=%d S=%s chi=%s %s spans=%d mech=%s deep-term (|supp|,val) e.g. %s" % (
            n, fmt(S), d["lo"], kind, len(sp), sorted(cnt.items()), ex), flush=True)
