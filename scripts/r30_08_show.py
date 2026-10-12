"""r30_08_show.py -- print the decompositions / spans of one target from a level pickle.
Usage: python scripts/r30_08_show.py LEVEL.pkl N j1,j2,... [MAXDECS]
Each term: support size, support points, values (i-exponents), coefficient Dc/D."""
import sys, os, pickle
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_08_lib import depth, tvec  # noqa: E402

if __name__ == "__main__":
    fn, n = sys.argv[1], int(sys.argv[2])
    S = frozenset(int(z) for z in sys.argv[3].split(","))
    mx = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    lvl = pickle.load(open(fn, "rb"))
    d = lvl[(n, S)] if (n, S) in lvl else lvl[S]
    decs = d["decs"] if d.get("decs") else [d["wit"]]
    print("lo", d.get("lo"), "hi", d.get("hi"), "decs", len(decs))
    t = tvec(n, S)
    for dec in decs[:mx]:
        states, Dc, D = dec
        res = depth(states, t)
        print("decomposition: |Sigma|=%d amax=%d e=%d exps=%s D=%d" % (res[0], res[1], res[2],
              res[3], D))
        for s, c in zip(states, Dc):
            pts = [int(x) for x in np.nonzero(np.abs(s) > 0.5)[0]]
            ph = [int(round(np.angle(s[x]) / (np.pi / 2))) % 4 for x in pts]
            wts = sorted(bin(x).count("1") for x in pts)
            print("   coef %s/%d  |supp|=%d weights=%s pts=%s phases=%s" % (
                c, D, len(pts), wts, pts[:32], ph[:32]))
