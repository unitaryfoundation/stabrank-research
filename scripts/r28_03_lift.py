"""r28_03_lift.py -- round 28 route 03, part 3: chi(u (x) u) on 6 qubits by the slice lemma S0373.

u  = 1_{|y|<=1} on 3 qubits, u' = 1_{00,10,01} on 2 qubits.  Index convention of r26_01_stab:
bit j of the index = qubit j; a (x) b on qubits [a | b] is np.kron(b, a); the sliced qubit is
the highest bit, so |0> a + |1> b = concatenate([a, b]).

Stage 1.  a4 = u' (x) u' (4 qubits, chi = 3 by S0374/S0375 computations), b4 = u' (x) delta_00.
          t5 = [a4 | b4] = u' (x) u (u on bits 2,3,4).  By S0373(4): chi(t5) = 3 iff some
          optimal decomposition a4 = sum c_j u_j lifts: b4 = sum c_j mu_j P_j u_j, mu_j in
          {0} u mu_4, P_j Pauli.  We list ALL 3-term decompositions of a4 (all 3-dim
          stabilizer spans containing a4, all independent triples of their rays) and test
          every lift exactly.  Output: the complete list of 3-term decompositions of t5.
Stage 2.  t6 = [t5 | b5], b5 = delta_00 (x) u = u (x) u (first u on bits 0,1,5).  If stage 1
          found decompositions, chi(t6) = 3 iff one of them lifts to b5; otherwise chi(t5) = 4
          and chi(t6) >= 4 by restriction (S0378), hence = 4 (product decomposition).
All arithmetic is exact on Gaussian integers (small ints in complex128, verified by
Python-int elimination); coefficients are cleared by the determinant.

Usage: python3 scripts/r28_03_lift.py
"""
import sys, time, itertools
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, exact_rank
from r28_03_spans import spans, exact_det, exact_adjugate, gint
from r28_03_n4 import full_agl, ray_keys, ray_perm, orbit_reps


_SIGNS = {}


def pauli_orbit(w):
    """All distinct vectors mu X^alpha Z^z w (exact), as an int array (count, 2N)."""
    N = len(w)
    n = N.bit_length() - 1
    xs = np.arange(N)
    if N not in _SIGNS:
        _SIGNS[N] = np.array([[(-1) ** bin(z & x).count('1') for x in range(N)] for z in range(N)])
    signs = _SIGNS[N]
    out = set()
    for alpha in range(N):
        perm = xs ^ alpha
        for z in range(N):
            v = np.zeros(N, complex)
            v[perm] = signs[z] * w      # (X^alpha Z^z w)[x ^ alpha] = (-1)^{z.x} w[x]
            for mu in (1, 1j, -1, -1j):
                key = tuple(gint(c) for c in mu * v)
                out.add(key)
    arr = np.array([[c for p in key for c in p] for key in sorted(out)], dtype=np.int64)
    return arr  # rows: re/im interleaved


def vec_to_key(v):
    return np.array([c for z in v for c in gint(z)], dtype=np.int64)


def coefficients(basis, a):
    """exact coefficients of a in the independent rows `basis`, as (D, [D*c_j]) Gaussian ints."""
    B = np.array(basis)
    k, N = B.shape
    for P in itertools.combinations(range(N), k):
        Mx = B[:, P]
        D = exact_det(Mx)
        if D != 0:
            adj = exact_adjugate(Mx)
            Dc = a[list(P)] @ adj         # D * c
            assert np.allclose(Dc @ B, D * a)
            return D, [complex(round(z.real), round(z.imag)) for z in Dc]
    raise ValueError


def lifts(us, Dc, D, b):
    """All (v_1,...,v_r) with v_j in {0} u PauliOrbit(u_j) and sum Dc_j v_j = D b (exact)."""
    r = len(us)
    orbits = []
    for u in us:
        O = pauli_orbit(u)
        O = np.concatenate([np.zeros((1, O.shape[1]), np.int64), O])
        orbits.append(O)
    N = len(b)

    def scale(O, c):  # multiply int-encoded vectors by Gaussian integer c
        re, im = O[:, 0::2], O[:, 1::2]
        cr, ci = int(round(c.real)), int(round(c.imag))
        out = np.empty_like(O)
        out[:, 0::2] = cr * re - ci * im
        out[:, 1::2] = cr * im + ci * re
        return out

    scaled = [scale(O, c) for O, c in zip(orbits, Dc)]
    target = vec_to_key(D * b)
    sols = []
    if r == 3:
        A = scaled[0][:, None, :] + scaled[1][None, :, :]
        A = A.reshape(-1, 2 * N)
        rng = np.random.default_rng(7)
        wts = rng.integers(1, 2 ** 40, size=2 * N, dtype=np.int64)
        hA = A @ wts
        order = np.argsort(hA)
        hs = hA[order]
        for k3 in range(len(scaled[2])):
            need = target - scaled[2][k3]
            h = int(need @ wts)
            lo = np.searchsorted(hs, h, 'left')
            hi = np.searchsorted(hs, h, 'right')
            for pos in order[lo:hi]:
                if (A[pos] == need).all():
                    k1, k2 = divmod(int(pos), len(scaled[1]))
                    sols.append((orbits[0][k1], orbits[1][k2], orbits[2][k3]))
    else:
        raise NotImplementedError
    return sols


def key_to_vec(key):
    return key[0::2] + 1j * key[1::2]


if __name__ == '__main__':
    t0 = time.time()
    up = np.array([1, 1, 1, 0], complex)
    u = np.zeros(8, complex); u[[0, 1, 2, 4]] = 1
    d00 = np.array([1, 0, 0, 0], complex)
    a4 = np.kron(up, up)                      # u' (x) u'
    b4 = np.kron(d00, up)                     # u' (bits 0,1) (x) delta_00 (bits 2,3)
    t5 = np.concatenate([a4, b4])
    # check t5 = u' (x) u with u on bits 2,3,4
    assert np.array_equal(t5, np.kron(u, up))
    S4 = enum_stab(4)
    print("4-qubit rays:", len(S4), "time %.0fs" % (time.time() - t0), flush=True)
    # stage 1: all 3-dim stabilizer spans containing a4.  Symmetry: the setwise stabiliser G of
    # supp(a4) in AGL(4,2) fixes a4; s1 runs over G-orbit representatives of the rays meeting
    # supp(a4), and the spans found are then expanded to their full G-orbits (b4 is not G-invariant).
    pts = [x for x in range(16) if a4[x] != 0]
    keys = ray_keys(S4)
    order = np.argsort(keys)
    G = full_agl()
    stab = [g for g in G if {g[x] for x in pts} == set(pts)]
    perms = [ray_perm(S4, keys, order, g) for g in stab]
    meets = (np.abs(S4[:, pts]) > 0.5).any(axis=1)
    reps, norb = orbit_reps(len(S4), perms, meets)
    print("|Stab(supp a4)| =", len(stab), "ray orbits", norb, "s1 reps", len(reps), flush=True)
    sp0 = spans(a4, S4, 3, s1_list=reps, verbose=True)
    sp = {}
    for sig in sp0:
        idx = np.array(sorted(sig))
        for P in perms:
            sp[frozenset(int(i) for i in P[idx])] = None
    print("3-dim spans containing u'(x)u': %d up to symmetry, %d after orbit expansion" % (len(sp0), len(sp)),
          "time %.0fs" % (time.time() - t0), flush=True)
    from collections import Counter
    print("  |Sigma(V)| distribution:", sorted(Counter(len(s) for s in sp).items()), flush=True)
    decs = []
    for sig in sp:
        idx = sorted(sig)
        for tri in itertools.combinations(idx, 3):
            rows = [S4[i] for i in tri]
            if exact_rank(rows) == 3:
                D, Dc = coefficients(rows, a4)
                decs.append((tri, D, Dc))
    print("3-term decompositions of u'(x)u':", len(decs), "time %.0fs" % (time.time() - t0), flush=True)
    dec5 = []
    for tri, D, Dc in decs:
        us = [S4[i] for i in tri]
        for sol in lifts(us, Dc, D, b4):
            vs = [key_to_vec(k) for k in sol]
            s5 = [np.concatenate([uu, vv]) for uu, vv in zip(us, vs)]
            # verify: sum (Dc_j/D) s5_j = t5
            tot = sum(c * s for c, s in zip(Dc, s5))
            assert np.allclose(tot, D * t5)
            dec5.append((tri, D, Dc, s5))
    print("STAGE 1: 3-term decompositions of u'(x)u (5 qubits):", len(dec5),
          "time %.0fs" % (time.time() - t0), flush=True)
    for tri, D, Dc, s5 in dec5[:20]:
        print("   tri", tri, "D", D, "D*c", Dc)
        for s in s5:
            print("     ", "".join(str(int(abs(z))) if z == 0 else {1: '+', 1j: 'i', -1: '-', -1j: 'j'}[complex(z)] for z in s))
    if not dec5:
        print("RESULT: chi(u'(x)u) = 4, hence chi(u(x)u) = 4 (S0378 restriction + product bound)", flush=True)
        sys.exit(0)
    # stage 2
    b5 = np.kron(u, d00)                      # delta_00 on bits 0,1 ; u on bits 2,3,4
    t6 = np.concatenate([t5, b5])
    for x in range(64):
        w1 = ((x >> 0) & 1) + ((x >> 1) & 1) + ((x >> 5) & 1)
        w2 = ((x >> 2) & 1) + ((x >> 3) & 1) + ((x >> 4) & 1)
        assert t6[x] == (1 if (w1 <= 1 and w2 <= 1) else 0)   # t6 = u (bits 0,1,5) (x) u (bits 2,3,4)
    found6 = 0
    for tri, D, Dc, s5 in dec5:
        sols = lifts(s5, Dc, D, b5)
        if sols:
            found6 += len(sols)
            print("  6-qubit lift found from", tri, flush=True)
    print("STAGE 2: 3-term decompositions of u(x)u (6 qubits):", found6,
          "time %.0fs" % (time.time() - t0), flush=True)
    print("RESULT:", "chi(u(x)u) = 3" if found6 else "chi(u(x)u) = 4 (no lift; S0373(4))", flush=True)
