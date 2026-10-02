import sys, glob, os
from stabtools import *
D = "/Users/vincent.russo/Projects/genesis/dicke/proofs/w_tensor_w_data"
for f, a, b in [("ww_3_3_r3_seed1.npz",3,3),("ww_4_4_r4_seed1.npz",4,4),("ww_3_6_r5_seed1.npz",3,6),("ww_4_6_r6_seed1.npz",4,6),("ww_5_5_r7.npz",5,5)]:
    print("=" * 70); print(f, a, b)
    terms = load_npz(os.path.join(D, f))
    # prune zero-coefficient terms
    T = [canonical(t) for t in terms]
    co = fit_coeffs_exact(T, target(a, b))
    if co is None:
        print("no exact fit"); continue
    keep = [k for k in range(len(T)) if co[k] != (0, 0)]
    describe([terms[k] for k in keep], a, b)
