"""r28_03_verify.py -- independent re-checks for r28_03_lift.py (round 28 route 03, part 3).

(1) Positive controls for the lift machinery: for each 3-term decomposition of a4 = u'(x)u'
    build b = sum_j c_j mu_j P_j u_j with random mu_j, P_j (including zeros); the lift test
    must find it.  Also the trivial controls b = a4 (P = I) and b = i a4.
(2) The lift test for b4 = u'(x)delta_00 redone by explicit triple loops (no hashing).
(3) Brute force without symmetry: all 3-dim stabilizer spans containing a4 with s1 over ALL
    rays covering x0 = 0 (about 12 minutes); must give the same two spans.
Usage: python3 scripts/r28_03_verify.py [quick|full]
"""
import sys, time, itertools
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, exact_rank
from r28_03_spans import spans, gint
from r28_03_lift import pauli_orbit, coefficients, lifts, key_to_vec, vec_to_key
from r28_03_n4 import full_agl, ray_keys, ray_perm, orbit_reps

mode = sys.argv[1] if len(sys.argv) > 1 else 'quick'
t0 = time.time()
up = np.array([1, 1, 1, 0], complex)
d00 = np.array([1, 0, 0, 0], complex)
a4 = np.kron(up, up)
b4 = np.kron(d00, up)
S4 = enum_stab(4)
pts = [x for x in range(16) if a4[x] != 0]
keys = ray_keys(S4); order = np.argsort(keys)
G = full_agl()
stab = [g for g in G if {g[x] for x in pts} == set(pts)]
perms = [ray_perm(S4, keys, order, g) for g in stab]
meets = (np.abs(S4[:, pts]) > 0.5).any(axis=1)
reps, _ = orbit_reps(len(S4), perms, meets)
sp0 = spans(a4, S4, 3, s1_list=reps)
sp = {}
for sig in sp0:
    idx = np.array(sorted(sig))
    for P in perms:
        sp[frozenset(int(i) for i in P[idx])] = None
print("spans (symmetry):", len(sp), "time %.0fs" % (time.time() - t0), flush=True)
SYM = {0: '0', 1: '+', 1j: 'i', -1: '-', -1j: 'j'}
decs = []
for sig in sp:
    tri = tuple(sorted(sig))
    rows = [S4[i] for i in tri]
    assert exact_rank(rows) == 3
    D, Dc = coefficients(rows, a4)
    decs.append((tri, D, Dc))
    print("decomposition rays", tri, "D =", D, "D*c =", Dc)
    for r in rows:
        print("    ", "".join(SYM[complex(z)] for z in r))
# (1) positive controls
rng = np.random.default_rng(1)
for tri, D, Dc in decs:
    us = [S4[i] for i in tri]
    for trial in range(5):
        vs = []
        for u in us:
            O = pauli_orbit(u)
            k = rng.integers(-1, len(O))
            vs.append(np.zeros(16, complex) if k < 0 else key_to_vec(O[k]))
        b = sum(c * v for c, v in zip(Dc, vs)) / D
        sols = lifts(us, Dc, D, b)
        assert sols, "positive control failed"
    assert lifts(us, Dc, D, a4) and lifts(us, Dc, D, 1j * a4)
print("positive controls passed; orbit sizes", [len(pauli_orbit(S4[i])) for i in decs[0][0]], flush=True)
# (2) explicit triple loop for b4
for tri, D, Dc in decs:
    us = [S4[i] for i in tri]
    Os = [[np.zeros(16, complex)] + [key_to_vec(k) for k in pauli_orbit(u)] for u in us]
    target = D * b4
    hits = 0
    for v1 in Os[0]:
        p1 = Dc[0] * v1
        for v2 in Os[1]:
            p12 = p1 + Dc[1] * v2
            for v3 in Os[2]:
                if np.array_equal(p12 + Dc[2] * v3, target):
                    hits += 1
    print("explicit triple loop, decomposition", tri, ": lifts to u'(x)delta_00 =", hits, flush=True)
if mode == 'full':
    spf = spans(a4, S4, 3, verbose=True)
    print("brute force without symmetry: spans =", len(spf), "same set:", set(spf) == set(sp),
          "time %.0fs" % (time.time() - t0), flush=True)
print("done time %.0fs" % (time.time() - t0))
