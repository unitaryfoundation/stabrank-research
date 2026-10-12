"""r29_22_mkprod.py -- the product decompositions dec(w_k) x dec(w_l) of w_k (x) w_l in the bit
layout fac = [0]*k + [1]*l (first factor on the low bits), as a chain pickle (test input and
sanity check: every product must reappear in the complete lists).
Usage: python scripts/r29_22_mkprod.py K L OUT.pkl
"""
import sys, pickle
import numpy as np
sys.path.insert(0, 'scripts')
from r29_22_base import single_decs, make_dec, gq_div
from r29_22_lib import wvec

if __name__ == '__main__':
    k, l, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    sd = single_decs(max(k, l))
    decs = []
    for r1, c1, d1 in sd[k]:
        for r2, c2, d2 in sd[l]:
            st, co = [], []
            for x, cx in zip(r1, c1):
                for y, cy in zip(r2, c2):
                    st.append(np.kron(y, x))
                    co.append(gq_div(cx * cy, d1 * d2))
            decs.append(make_dec(st, co))
    fac = [0] * k + [1] * l
    t = wvec(fac)
    for rays, Dc, D in decs:
        tot = sum(c * s for c, s in zip(Dc, rays))
        assert np.allclose(tot, D * t)
    pickle.dump(dict(decs=decs, fac=fac), open(out, 'wb'))
    print("products", len(decs), "written", out)
