"""r30_19_bz.py -- route 19: check S1680's phi = 1 formula B_z(c0) = {b = c0 mod 2, |b| <= min(c0, 2^k - c0)}
for every z != 0 and k = 1..4, and the integer-entry (plane-quotient) analogue for entries {0..e}."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r30_19_mitm as T_

for k, e in [(1, 1), (2, 1), (3, 1), (4, 1), (2, 2), (2, 4)]:
    cols = T_.columns([0] * (1 << k), k, e)
    top = e * (1 << k)
    bad = 0
    for c0, cs in cols.items():
        assert c0[1] == 0
        c = c0[0]
        lim = min(c, top - c)
        want = {(b, 0) for b in range(-lim, lim + 1) if (b - c) % 2 == 0}
        for z in range(1, 1 << k):
            bad += {col[z] for col in cs} != want
    print("k=%d entries 0..%d: values 0..%d, B_z formula mismatches: %d" % (k, e, top, bad))
