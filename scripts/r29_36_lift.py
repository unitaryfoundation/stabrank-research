#!/usr/bin/env python3
"""Round 29 route 36: search one-ancilla lossless 0/1 lifts of vectors of the rigid span V4
(S0940, 4 qubits, basis 1, (-1)^q1, (-1)^q2, (-1)^(q1+q2), cells = atoms, a_max = 4).

A lift of c = sum_l beta_l s_l is t~ = |0> a + |1> b with t~ = sum_l (beta_l/sigma_l) s~_l,
s~_l = |0> u_l + |1> v_l a stabilizer state with u_l + phi1 v_l = sigma_l s_l (so that the
contraction with phi = (1, phi1) maps t~ to c).  For a full-support real s_l the options are
(S0373 slice structure; route file Section 3):
  slice0: u = s, v = 0, sigma = 1;   slice1: u = 0, v = s/phi1, sigma = 1;
  graph split by an affine hyperplane {lam = 0}: u = s 1_{lam=0}, v = s 1_{lam=1}/phi1, sigma = 1;
  doubled: u = s, v = s/phi1, sigma = 2;
  phase pair: u = s i^f, v = s i^(1-f)/phi1, f affine 0/1, sigma = 1 + i.
We need a in {0,1}^16 and b = (c - a)/phi1 in {0,1}^16 (b is then automatic).
Dyadic Gaussian values: float arithmetic is exact here.
Usage: python scripts/r29_36_lift.py VALUES   (VALUES = range of cell values tried, e.g. 2)
"""
import sys, itertools
import numpy as np

N = 4
X = np.array(list(itertools.product([0, 1], repeat=N)))          # 16 x 4, x0 first
x0, x1, x2, x3 = X.T
q1 = (x0 * x1 + x0 * x2 + x1 * x2) % 2
q2 = (x0 + x0 * x1 + x1 * x3) % 2
S = np.array([np.ones(16), (-1.0) ** q1, (-1.0) ** q2, (-1.0) ** (q1 + q2)])  # pieces
CELL = 2 * q1 + q2                                               # cell index 0..3
H = np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]], dtype=float)


def affine_functions():
    out = []
    for w in itertools.product([0, 1], repeat=N):
        for b in (0, 1):
            out.append(((X @ np.array(w)) + b) % 2)
    return out                                                   # 32 functions incl. constants


AFF = affine_functions()


def options(s, phi1):
    """list of (u, v, sigma) for the full-support piece s."""
    ops = [(s.copy(), 0 * s, 1.0), (0 * s, s / phi1, 1.0), (s.copy(), s / phi1, 2.0)]
    for lam in AFF:
        if lam.min() == lam.max():
            continue
        ops.append((s * (lam == 0), s * (lam == 1) / phi1, 1.0))
    for f in AFF:
        ops.append((s * (1j ** f), s * (1j ** (1 - f)) / phi1, 1 + 1j))
    return ops


def search(c_cells, phi1):
    c = np.array([c_cells[k] for k in CELL], dtype=complex)
    beta = (H @ np.array(c_cells, dtype=complex)) / 4.0           # H is symmetric, H H = 4 I
    assert np.allclose(beta @ S, c)
    opts = [options(S[l], phi1) for l in range(4)]
    P = [[beta[l] / sg * u for (u, v, sg) in opts[l]] for l in range(4)]
    A12 = np.array([p + q for p in P[0] for q in P[1]])
    A34 = np.array([p + q for p in P[2] for q in P[3]])
    hits = []
    for i in range(A12.shape[0]):
        a = A12[i][None, :] + A34
        ok_a = np.all((np.abs(a) < 1e-9) | (np.abs(a - 1) < 1e-9), axis=1)
        if not ok_a.any():
            continue
        bb = (c[None, :] - a) / phi1
        ok_b = np.all((np.abs(bb) < 1e-9) | (np.abs(bb - 1) < 1e-9), axis=1)
        for j in np.nonzero(ok_a & ok_b)[0]:
            hits.append((i, j))
    return hits, beta


def depth(beta):
    """-min v_varpi(beta_l); beta_l Gaussian dyadic.  v(2) = 2, v(1+i) = 1."""
    best = 0
    for z in beta:
        if abs(z) < 1e-12:
            continue
        v = 0
        while abs(z.real - round(z.real)) > 1e-9 or abs(z.imag - round(z.imag)) > 1e-9:
            z = z * (1 + 1j); v -= 1
        zr, zi = int(round(z.real)), int(round(z.imag))
        while (zr + zi) % 2 == 0 and (zr, zi) != (0, 0):
            zr, zi = (zr + zi) // 2, (zi - zr) // 2; v += 1   # divide by 1+i
        best = max(best, -v)
    return best


VALSETS = {1: [0, 1, 2], -1: [-1, 0, 1], 1j: [0, 1, 1j, 1 + 1j], -1j: [0, 1, -1j, 1 - 1j]}

if __name__ == "__main__":
    mind = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for phi1, vals in VALSETS.items():
        tried = found = 0
        for cc in itertools.product(vals, repeat=4):
            beta = (H @ np.array(cc, dtype=complex)) / 4.0
            d = depth(beta)
            if d < mind:
                continue
            tried += 1
            hits, _ = search(cc, phi1)
            if hits:
                found += 1
                print("LIFT phi1=%s c=%s depth=%d hits=%d first=%s" % (phi1, cc, d, len(hits), hits[0]),
                      flush=True)
        print("phi1=%s: %d vectors of depth >= %d tried, %d liftable" % (phi1, tried, mind, found),
              flush=True)
