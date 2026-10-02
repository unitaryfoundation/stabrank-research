import numpy as np
from stabdict import StabDict
from rank3 import Rank3, gvec
D = StabDict(4); R = Rank3(4, D)
v0 = np.kron(gvec(2), gvec(2))
decs = R.search(v0, verbose=False, stop_at_first=False)
uniq = {}
for item in decs:
    terms = item[2]
    key = tuple(sorted(R._vkey(t) for t in terms))
    uniq.setdefault(key, terms)
for k, terms in uniq.items():
    print("decomposition:")
    for t in terms:
        nz = np.flatnonzero(np.abs(t) > 1e-9)
        print("   supp", [format(x, '04b') for x in nz], "values", np.round(t[nz], 3).tolist())
