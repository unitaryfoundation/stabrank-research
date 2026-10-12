"""r30_08_cmp.py -- compare the complete optimal lists of two level pickles (same n) target by
target: equal sets of decompositions (as sets of normalised rays) wherever both are complete.
Usage: python scripts/r30_08_cmp.py A.pkl B.pkl N
"""
import sys, os, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_08_lib import dkey  # noqa: E402

if __name__ == "__main__":
    A, B, n = pickle.load(open(sys.argv[1], "rb")), pickle.load(open(sys.argv[2], "rb")), \
        int(sys.argv[3])
    same = diff = only = 0
    for key, da in A.items():
        if key[0] != n or not key[1] or key not in B:
            continue
        db = B[key]
        if da.get("decs") is None or db.get("decs") is None:
            only += 1
            print("not both complete:", sorted(key[1]), "lo", da["lo"], db["lo"])
            continue
        ka = set(dkey(d[0]) for d in da["decs"])
        kb = set(dkey(d[0]) for d in db["decs"])
        if ka == kb and da["lo"] == db["lo"]:
            same += 1
        else:
            diff += 1
            print("DIFFERENT:", sorted(key[1]), len(ka), len(kb), da["lo"], db["lo"])
    print("equal %d  different %d  not comparable %d" % (same, diff, only))
