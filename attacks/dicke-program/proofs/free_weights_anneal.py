"""Annealer for R_free(n, k): the least r such that the span of r stabilizer
states contains a vector supported exactly on the weight-k layer with every
layer coordinate nonzero.

State: an r-tuple of unit stabilizer states on n qubits, stored as complex
vectors.  Objective: 1 - lambda_max(P_L P_V P_L), where P_V is the projector
onto the span and P_L the projector onto the layer coordinates; it is zero
exactly when the span contains a nonzero layer-supported vector.  Moves are
random Clifford gates (H, S, CZ, CNOT, X, Z) applied to one term and, rarely,
a fresh random stabilizer state.  A numerical hit (objective below 1e-9) is
verified exactly: every term is canonicalized to Gaussian integers with the
public repository's to_witness.term_from_vector (read-only copy), the
intersection of the span with the layer subspace is computed over Q(i) by an
exact rational nullspace, and the coordinates of the layer on which every
vector of the intersection vanishes are listed.  A hit with no forced-zero
layer coordinate is a full-support hit; the script then writes an explicit
Gaussian-integer witness and re-checks it.

Usage: free_weights_anneal.py N K R SECONDS [SEED]
Writes JSON lines to free_weights_runs.jsonl (one per restart) and hits to
free_weights_hits.jsonl.  Numerics prove nothing; the exact check does.
"""
import json
import os
import sys
import time
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MU = float(os.environ.get("FW_MU", "0.3"))       # weight of the spread penalty
VC = os.environ.get(
    "STABRANK_VC",
    "/private/tmp/claude-501/-Users-vincent-russo-Projects-genesis-stabrank/"
    "bb73a0d2-4d61-4c23-89a3-1ac7c4c104f7/scratchpad/vc")
sys.path.insert(0, VC)
from to_witness import term_from_vector, NotStabilizer  # noqa: E402


# ------------------------------------------------------------ geometry ------

def popcount(a):
    return np.array([bin(int(x)).count("1") for x in a])


class Cube:
    def __init__(self, n, k):
        self.n, self.k, self.N = n, k, 1 << n
        idx = np.arange(self.N)
        w = popcount(idx)
        self.layer = np.flatnonzero(w == k)
        self.off = np.flatnonzero(w != k)
        self.bit0 = [np.flatnonzero((idx >> j) & 1 == 0) for j in range(n)]
        self.bit1 = [b | (1 << j) for j, b in enumerate(self.bit0)]
        self.cnot = {}
        for j in range(n):
            for l in range(n):
                if j != l:
                    self.cnot[(j, l)] = idx ^ (((idx >> j) & 1) << l)


def random_stabilizer(cube, rng):
    """Uniform-ish random stabilizer state: random flat and Z_4 quadratic phase."""
    n, N = cube.n, cube.N
    d = rng.integers(0, n + 1)
    while True:
        W = rng.integers(0, 2, size=(d, n))
        # rank check over F_2
        M = W.copy()
        rank = 0
        for c in range(n):
            piv = next((i for i in range(rank, d) if M[i, c]), None)
            if piv is None:
                continue
            M[[rank, piv]] = M[[piv, rank]]
            for i in range(d):
                if i != rank and M[i, c]:
                    M[i] ^= M[rank]
            rank += 1
        if rank == d:
            break
    x0 = rng.integers(0, 2, size=n)
    l = rng.integers(0, 4, size=d)
    Q = np.triu(rng.integers(0, 2, size=(d, d)), 1)
    v = np.zeros(N, dtype=complex)
    for t in range(1 << d):
        y = np.array([(t >> i) & 1 for i in range(d)])
        x = (x0 + y @ W) % 2
        pos = int(sum(int(b) << j for j, b in enumerate(x)))
        ph = int(y @ l) + 2 * int(y @ Q @ y)
        v[pos] += 1j ** (ph % 4)
    return v / np.linalg.norm(v)


def clifford_move(cube, v, rng):
    n = cube.n
    kind = rng.integers(0, 6)
    w = v.copy()
    if kind == 0:                                   # Hadamard
        j = rng.integers(0, n)
        a, b = w[cube.bit0[j]], w[cube.bit1[j]]
        w[cube.bit0[j]], w[cube.bit1[j]] = (a + b) / np.sqrt(2), (a - b) / np.sqrt(2)
    elif kind == 1:                                 # phase gate
        j = rng.integers(0, n)
        w[cube.bit1[j]] *= 1j
    elif kind == 2:                                 # CZ
        j, l = rng.choice(n, 2, replace=False)
        m = np.intersect1d(cube.bit1[j], cube.bit1[l])
        w[m] *= -1
    elif kind == 3:                                 # CNOT
        j, l = rng.choice(n, 2, replace=False)
        w = w[cube.cnot[(j, l)]]
    elif kind == 4:                                 # X
        j = rng.integers(0, n)
        a, b = w[cube.bit0[j]].copy(), w[cube.bit1[j]].copy()
        w[cube.bit0[j]], w[cube.bit1[j]] = b, a
    else:                                           # Z
        j = rng.integers(0, n)
        w[cube.bit1[j]] *= -1
    return w


# ----------------------------------------------------------- objective ------

def span_layer(cube, terms):
    """Orthonormal basis Q of the span, the layer rows QL, and the top
    eigenvalue of P_L P_V P_L with its layer eigenvector."""
    S = np.stack(terms, axis=1)
    Q, _ = np.linalg.qr(S)
    QL = Q[cube.layer]
    U, s, Vh = np.linalg.svd(QL, full_matrices=False)
    v = QL @ Vh[0].conj()
    return Q, QL, s[0] ** 2, v


def residual(Q, t):
    """1 - ||P_V t||^2 for a unit target t (moving weighted layer vector)."""
    c = Q.conj().T @ t
    return max(0.0, 1.0 - float(np.vdot(c, c).real))


W_LO, W_HI = 0.25, 4.0


def weight_move(w, rng):
    w = w.copy()
    for _ in range(rng.integers(1, 4)):
        x = rng.integers(0, len(w))
        w[x] *= np.exp(1j * rng.uniform(0, 2 * np.pi)) * np.exp(rng.normal(0, 0.4))
    a = np.abs(w)
    w = w / a.max()
    a = np.abs(w)
    w[a < W_LO] *= W_LO / a[a < W_LO]
    return w


# --------------------------------------------------------- exact check ------

def gauss_int_vector(v, n):
    """Canonicalize a numerical stabilizer state to a Gaussian-integer vector
    (entries in {0, +-1, +-i}) through the public term parametrization."""
    term = term_from_vector(v, 2, n)
    k = term["k"]
    x0, W, Q, l = term["x0"], term["W"], term["Q"], term["l"]
    out = [0] * (1 << n)
    for idx in range(1 << k):
        y = [(idx >> r) & 1 for r in range(k)]
        x = [(x0[c] + sum(y[r] * W[r][c] for r in range(k))) % 2 for c in range(n)]
        pos = 0
        for c in range(n):
            pos = pos * 2 + x[c]
        q = sum(Q[i][j] * y[i] * y[j] for i in range(k) for j in range(i, k))
        lin = sum(l[i] * y[i] for i in range(k))
        out[pos] = (1j ** (lin % 4)) * ((-1) ** (q % 2))
    return term, [complex(z) for z in out]


def rational_nullspace(rows, ncols):
    """Nullspace over Q of an integer matrix given as a list of rows."""
    M = [[Fraction(x) for x in r] for r in rows]
    pivots = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        pivots.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fcol in free:
        vec = [Fraction(0)] * ncols
        vec[fcol] = Fraction(1)
        for i, pc in enumerate(pivots):
            vec[pc] = -M[i][fcol]
        basis.append(vec)
    return basis


def exact_intersection(cube, terms):
    """Exact intersection of span(terms) with the layer subspace over Q(i).

    Returns (canonical terms, complex dimension, forced-zero layer coordinates,
    an explicit Gaussian-integer witness or None)."""
    n, r = cube.n, len(terms)
    canon = [gauss_int_vector(t, n) for t in terms]
    S = np.array([c[1] for c in canon]).T            # N x r, Gaussian integers
    # the verifier's index convention (qubit 1 most significant) is used for S;
    # the layer is convention independent
    P = np.rint(S.real).astype(int)
    Qm = np.rint(S.imag).astype(int)
    rows = []
    for x in cube.off:
        rows.append(list(P[x]) + list(-Qm[x]))       # real part of (S c)(x)
        rows.append(list(Qm[x]) + list(P[x]))        # imaginary part
    basis = rational_nullspace(rows, 2 * r)
    dim_real = len(basis)
    assert dim_real % 2 == 0
    # complex basis vectors c = a + i b
    cvecs = [[complex(float(b[i]), float(b[r + i])) for i in range(r)] for b in basis]
    forced = []
    for x in cube.layer:
        vals = [sum(S[x, i] * c[i] for i in range(r)) for c in cvecs]
        if all(abs(v) < 1e-9 for v in vals):
            forced.append(int(x))
    witness = None
    off_set = set(cube.off.tolist())
    if dim_real and not forced:
        rng = np.random.default_rng(0)
        for _ in range(200):
            coef = rng.integers(-3, 4, size=len(basis))
            comb = [sum(int(a) * b[i] for a, b in zip(coef, basis)) for i in range(2 * r)]
            # exact evaluation of sum_i (a_i + i b_i) S_i at every point
            vec = []
            ok = True
            for x in range(cube.N):
                re = sum(comb[i] * int(P[x, i]) - comb[r + i] * int(Qm[x, i]) for i in range(r))
                im = sum(comb[i] * int(Qm[x, i]) + comb[r + i] * int(P[x, i]) for i in range(r))
                vec.append((re, im))
                if x in off_set and (re != 0 or im != 0):
                    ok = False
                    break
            if not ok:
                continue
            if all(vec[x] != (0, 0) for x in cube.layer):
                witness = dict(coefficients=[(str(comb[i]), str(comb[r + i])) for i in range(r)],
                               layer_values={format(int(x), f"0{n}b"): (str(vec[x][0]), str(vec[x][1]))
                                             for x in cube.layer})
                break
    return [c[0] for c in canon], dim_real // 2, forced, witness


# ---------------------------------------------------------------- main ------

def main():
    n, k, r, seconds = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    rng = np.random.default_rng(seed)
    cube = Cube(n, k)
    m = len(cube.layer)
    t_end = time.time() + seconds
    runlog = open(os.path.join(HERE, "free_weights_runs.jsonl"), "a")
    hitlog = open(os.path.join(HERE, "free_weights_hits.jsonl"), "a")
    restart = 0
    seen_hits = set()
    full_hits = 0

    def target(w):
        t = np.zeros(cube.N, dtype=complex)
        t[cube.layer] = w
        return t / np.linalg.norm(t)

    while time.time() < t_end:
        restart += 1
        terms = [random_stabilizer(cube, rng) for _ in range(r)]
        if rng.random() < 0.5:
            w = np.ones(m, dtype=complex)
        else:
            w = weight_move(np.exp(1j * rng.uniform(0, 2 * np.pi, m)), rng)
        Q, QL, sig, v = span_layer(cube, terms)
        cost = residual(Q, target(w))
        best = cost
        T, Tmin, alpha = 0.05, 1e-4, 0.9995
        it = stale = 0
        t0 = time.time()
        partial = 0
        while time.time() < t_end and stale < 80000:
            it += 1
            u = rng.random()
            if u < 0.80:                                   # Clifford move on a term
                i = rng.integers(0, r)
                new = clifford_move(cube, terms[i], rng)
                if rng.random() < 0.5:
                    new = clifford_move(cube, new, rng)
                cand, w2 = terms[:i] + [new] + terms[i + 1:], w
            elif u < 0.82:                                 # fresh random term
                i = rng.integers(0, r)
                cand, w2 = terms[:i] + [random_stabilizer(cube, rng)] + terms[i + 1:], w
            elif u < 0.97:                                 # move the weights
                cand, w2 = terms, weight_move(w, rng)
            else:                                          # snap the weights to the span
                a = np.abs(v)
                if a.max() > 0 and a.min() >= W_LO * a.max():
                    cand, w2 = terms, v / a.max()
                else:
                    continue
            if cand is terms:
                Q2, QL2, sig2, v2 = Q, QL, sig, v
            else:
                Q2, QL2, sig2, v2 = span_layer(cube, cand)
            c2 = residual(Q2, target(w2))
            if c2 <= cost or rng.random() < np.exp(-(c2 - cost) / T):
                terms, w, Q, QL, sig, v, cost = cand, w2, Q2, QL2, sig2, v2, c2
                if cost < best - 1e-12:
                    best, stale = cost, 0
                else:
                    stale += 1
            else:
                stale += 1
            if it % 50 == 0:
                T = max(Tmin, T * alpha)
            if cost < 1e-9 or (1 - sig) < 1e-10:
                key = tuple(sorted(tuple(np.round(np.abs(t), 6)) for t in terms))
                if key not in seen_hits:
                    seen_hits.add(key)
                    try:
                        canon, dim, forced, witness = exact_intersection(cube, terms)
                    except NotStabilizer as exc:
                        canon, dim, forced, witness = None, None, ["not-stabilizer: " + str(exc)], None
                    rec = dict(n=n, k=k, r=r, seed=seed, restart=restart, it=it,
                               residual=float(cost), one_minus_sigma=float(1 - sig),
                               intersection_dim=dim,
                               forced_zero_layer_coords=len(forced) if dim is not None else forced,
                               full_support=bool(dim and not forced),
                               dims=[c["k"] for c in canon] if canon else None,
                               terms=canon, witness=witness)
                    hitlog.write(json.dumps(rec) + "\n")
                    hitlog.flush()
                    if rec["full_support"]:
                        full_hits += 1
                        print(f"FULL-SUPPORT HIT n={n} k={k} r={r} restart={restart} it={it} "
                              f"dims={rec['dims']} dim K={dim}", flush=True)
                        break
                    partial += 1
        runlog.write(json.dumps(dict(n=n, k=k, r=r, seed=seed, restart=restart, iterations=it,
                                     secs=round(time.time() - t0, 1), best_residual=float(best),
                                     final_residual=float(cost), final_one_minus_sigma=float(1 - sig),
                                     partial_hits=partial)) + "\n")
        runlog.flush()
        if full_hits:
            break
    print(f"done n={n} k={k} r={r} seed={seed}: restarts={restart} full_hits={full_hits}", flush=True)


if __name__ == "__main__":
    main()
