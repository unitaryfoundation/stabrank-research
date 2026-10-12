"""r30_19_test.py -- route 19 validation: is_stab counts on 1..3 qubits (expect 24, 240, 4320 =
4 x 6, 60, 1080 rays) and the V-cap-{0..4} histogram of the chains (route 47/50: 6104, 1854)."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r30_19_lib as G
import r30_19_mitm as T_
import r29_50_dp as dp
import r29_50_dec as dec

V5 = [(0, 0)] + G.MU
for n in (1, 2, 3):
    cnt = 0
    for tup in itertools.product(range(5), repeat=1 << n):
        re = np.array([V5[t][0] for t in tup]); im = np.array([V5[t][1] for t in tup])
        cnt += G.is_stab(re, im)
    print("n=%d stabilizer vectors with {0} u mu_4 entries: %d" % (n, cnt), flush=True)
for trial in (1, 2):
    C = G.chain(trial)
    cols = T_.columns([0, 0, 0, 0], 2)
    cr, ci, sa = dp.enumerate_V(C["atoms"], C["L"], C["w"], sorted(cols))
    e = dp.depths(cr, ci, C["rows"], C["Ninv"], C["den"])
    ub = dec.bounds(cr, ci, sa, C["L"])
    h = {}
    for a, b in zip(e.tolist(), ub.tolist()):
        h[(a, b)] = h.get((a, b), 0) + 1
    print("trial %d: |V cap {0..4}| = %d, den %d, (depth, UB) hist %s" % (trial, len(e), C["den"], sorted(h.items())))
    print("  B_z sets (phi=1):", {c0: sorted({col[1] for col in v}) for c0, v in sorted(cols.items())})
