"""r29_22_prep.py -- input for r29_22_u4.c (case A3 of the base): the 36720 rays of 4 qubits,
the target a = u' (x) u' (bits 0,1 | 2,3), and representatives s1 of the orbits of the rays
meeting supp(a) under the monomial symmetry group H = G x| D of a, G = setwise stabiliser of
supp(a) in AGL(4,2) (order 72), D = {1, (-1)^{x0x1}, (-1)^{x2x3}, (-1)^{x0x1+x2x3}} (the
diagonal Clifford phases equal to 1 on supp(a)).  Also writes the ray permutations of H.
Usage: python scripts/r29_22_prep.py OUTFILE
"""
import sys, time
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab
from r28_03_n4 import full_agl, ray_keys, normalise


def group_perms(S, a):
    keys = ray_keys(S)
    order = np.argsort(keys)
    pts = set(int(x) for x in np.nonzero(np.abs(a) > 0.5)[0])
    G = [g for g in full_agl() if {g[x] for x in pts} == pts]
    xs = np.arange(16)
    b = lambda j: (xs >> j) & 1
    Ds = [np.ones(16), (-1.0) ** (b(0) * b(1)), (-1.0) ** (b(2) * b(3)),
          (-1.0) ** (b(0) * b(1) + b(2) * b(3))]
    perms = []
    for g in G:
        for d in Ds:
            new = np.zeros_like(S)
            new[:, list(g)] = S
            new = normalise(new * d[None, :])
            k = ray_keys(new)
            pos = np.searchsorted(keys[order], k)
            ids = order[pos]
            assert (keys[ids] == k).all()
            perms.append(ids)
    return perms, G, Ds


def orbit_labels(nrays, perms):
    labels = np.arange(nrays)
    while True:
        old = labels.copy()
        for P in perms:
            m = np.minimum(labels, labels[P])
            labels = np.minimum(m, labels)
            np.minimum.at(labels, P, m)
        labels = labels[labels]
        if (labels == old).all():
            return labels


if __name__ == '__main__':
    t0 = time.time()
    S = enum_stab(4)
    up = np.array([1, 1, 1, 0], complex)
    a = np.kron(up, up)
    perms, G, Ds = group_perms(S, a)
    labels = orbit_labels(len(S), perms)
    meets = (np.abs(S[:, np.abs(a) > 0.5]) > 0.5).any(axis=1)
    reps = [int(r) for r in np.nonzero((labels == np.arange(len(S))) & meets)[0]]
    print("rays", len(S), "|G|", len(G), "|H|", len(perms), "orbits", len(set(labels.tolist())),
          "s1 reps meeting supp", len(reps), "time %.1fs" % (time.time() - t0), flush=True)
    code = np.full(S.shape, -1, np.int64)
    for k, z in enumerate((1, 1j, -1, -1j)):
        code[np.abs(S - z) < 1e-9] = k
    with open(sys.argv[1], 'w') as f:
        f.write("%d %d %d\n" % (len(S), len(reps), len(perms)))
        for row in code:
            f.write(" ".join(str(int(c)) for c in row) + "\n")
        f.write(" ".join(str(int(round(z.real))) for z in a) + "\n")
        f.write(" ".join(str(r) for r in reps) + "\n")
        for P in perms:
            f.write(" ".join(str(int(i)) for i in P) + "\n")
    print("written", sys.argv[1], flush=True)
