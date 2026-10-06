"""The symmetry group of the sliced rank-5 problem at D(7,2) acting on the
base covers (RANK5_DESIGN.md, section "Perlmutter route"; NOTES.md 8.16).

    python symmetry5.py [--write]      # computes the group, checks it, writes data/symmetry5_D72.npz

The admissible group G of 05b (Lemma basesym; order 384: the qubit
permutations of R, S^{(x)4}, K_4, complex conjugation) consists of the
maps g on the four base qubits R for which D_g (x) g is a symmetry of
delta_{7,2} with D_g DIAGONAL on the three sliced qubits S, so that g
acts on every slice. The larger group G' computed here allows a Pauli
twist per slice: a map

    C = sum_y |y><y| (x) lambda_y P^{|y|} g

with g a Clifford on R, P a Hermitian Pauli on R, and lambda a diagonal
Clifford phase pattern on S (lambda_111 free, the slice there is zero),
which is a Clifford unitary (a product of controlled-Paulis, a diagonal
Clifford on S, and g) and fixes delta_{7,2} = sum_y |y> (x) delta_{4,2-|y|}
exactly when

    g delta_{4,2} = mu_000 delta_{4,2},
    P g delta_{4,1} = mu_y delta_{4,1}   (|y| = 1),
    g |0000> = mu_y |0000>               (|y| = 2),

with lambda_y = 1/mu_y a Clifford pattern. Such a C maps every rank-5
decomposition of delta_{7,2} to one (C is Clifford, or kappa times one),
preserves the slice structure (the slice of Cs at y is lambda_y P^{|y|}
g s_y, so every F_j is preserved and later slices stay Pauli translates),
and acts on the base cover at 000 by g. One base cover per G'-orbit
therefore suffices for every item class whose items are base covers with
no hidden-flat data (classes A, B, C), and the orbit reduction of the
class-B list is sound. For the hidden classes the flats are preserved
pointwise, so the same holds for (cover, flats) items.

Which g qualify. A Clifford g on R fixing |0000> up to phase is a
diagonal Clifford times a linear permutation x -> Mx of the basis; g
must preserve the weight-2 strings up to phase, so M preserves the set
W_2 of weight-2 strings, which forces M = pi + parity(x) u (pi a qubit
permutation, u of even weight; 192 maps), and the diagonal phase
i^{l.x} (-1)^{q(x)} must be constant on W_2 (64 patterns). The twist P
must carry g delta_{4,1}, supported on u + W_1 with phases, back to
delta_{4,1}: P = X^u Z^a, possible exactly when the phases of g
delta_{4,1} are real multiples of one another; a is then determined up
to Z^{(x)4}. The brute-force enumeration below finds every such g,
checks the Clifford pattern of lambda, verifies that the resulting C is
a Clifford unitary (it conjugates the fourteen Pauli generators of the
seven-qubit Pauli group to Paulis) fixing delta_{7,2}, computes the
permutation of the 36,720-state dictionary induced by g, and closes the
set under composition. The result is written with the old group G for
comparison.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "verify_challenge"))
sys.path.insert(0, HERE)

import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402

DATA = os.path.join(HERE, "data")
N2 = 4
N1 = 3
XS = np.arange(1 << N2)
BITS = np.array([[(x >> (N2 - 1 - j)) & 1 for j in range(N2)] for x in XS])
WT = BITS.sum(1)
PAIRS = list(itertools.combinations(range(N2), 2))
W1 = [int(x) for x in XS if WT[x] == 1]
W2 = [int(x) for x in XS if WT[x] == 2]
E4 = [int(x) for x in XS if WT[x] % 2 == 0]


def diag_phases(l, q):
    e = (BITS @ np.array(l)) % 4
    s = sum(q[t] * BITS[:, a] * BITS[:, c] for t, (a, c) in enumerate(PAIRS)) % 2
    return (1j ** e) * ((-1.0) ** s)


def linear_map(pi, u):
    """x -> pi(x) + parity(x) u as an array over the 16 strings; bit j of x
    goes to position pi[j]."""
    out = np.zeros(1 << N2, dtype=int)
    for x in XS:
        y = 0
        for j in range(N2):
            if BITS[x, j]:
                y |= 1 << (N2 - 1 - pi[j])
        if WT[x] % 2:
            y ^= u
        out[x] = y
    return out


def matrix_of(pi, u, l, q):
    """The 16 x 16 unitary g = diag(l, q) o M(pi, u)."""
    M = linear_map(pi, u)
    ph = diag_phases(l, q)
    g = np.zeros((16, 16), dtype=complex)
    for x in XS:
        g[M[x], x] = ph[M[x]]
    return g


def pauli(u, a):
    """X^u Z^a on four qubits (u, a as 4-bit integers, bit 3 = qubit 0)."""
    P = np.zeros((16, 16), dtype=complex)
    for x in XS:
        P[x ^ u, x] = (-1.0) ** bin(x & a).count("1")
    return P


def targets():
    d42 = (WT == 2).astype(complex)
    d41 = (WT == 1).astype(complex)
    d40 = (WT == 0).astype(complex)
    return d40, d41, d42


def proportional(v, t):
    """mu with v = mu t, or None."""
    mu = np.vdot(t, v) / np.vdot(t, t)
    return mu if np.linalg.norm(v - mu * t) < 1e-9 else None


def lift(g, P):
    """(lambda pattern, C) for the twisted lift of g with twist P, or None.
    lambda_y = 1/mu_y on the seven points of weight <= 2, lambda_111 chosen
    so that the pattern is a diagonal Clifford on S, else None."""
    d40, d41, d42 = targets()
    lams = {}
    for y in range(8):
        w = bin(y).count("1")
        if w == 3:
            continue
        U = np.linalg.matrix_power(P, w) @ g
        t = (d42, d41, d40)[w]
        mu = proportional(U @ t, t)
        if mu is None or abs(abs(mu) - 1) > 1e-9:
            return None
        lams[y] = 1 / mu
    corr = dc._clifford_phase_pattern(lams, N1)
    if corr is None:
        return None
    l, q, gamma = corr
    full = {}
    for y in range(8):
        b = [(y >> (N1 - 1 - j)) & 1 for j in range(N1)]
        e = sum(l[j] * b[j] for j in range(N1)) % 4
        s = sum(q[t] * b[a] * b[c] for t, (a, c) in enumerate(itertools.combinations(range(N1), 2))) % 2
        full[y] = gamma * (1j ** e) * (-1) ** s
    C = np.zeros((128, 128), dtype=complex)
    for y in range(8):
        w = bin(y).count("1")
        U = full[y] * np.linalg.matrix_power(P, w) @ g
        C[y * 16:(y + 1) * 16, y * 16:(y + 1) * 16] = U
    return full, C


def pauli7(kind, j):
    """X_j or Z_j on seven qubits (qubit 0 most significant)."""
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Z = np.array([[1, 0], [0, -1]], dtype=complex)
    I = np.eye(2, dtype=complex)
    op = np.array([[1.0 + 0j]])
    for k in range(7):
        op = np.kron(op, (X if kind == "X" else Z) if k == j else I)
    return op


def is_pauli(A):
    """A is a nonzero scalar multiple of a Pauli matrix (one nonzero entry per
    row and column, entries of equal modulus, 4th-root ratios in a Pauli pattern)."""
    nz = np.abs(A) > 1e-9
    if not (nz.sum(1) == 1).all() or not (nz.sum(0) == 1).all():
        return False
    vals = A[nz]
    if np.ptp(np.abs(vals)) > 1e-9:
        return False
    cols = np.argmax(nz, axis=1)
    u = cols[0] ^ 0
    if not all((cols[x] ^ x) == u for x in range(128)):
        return False
    phase = vals / vals[0]
    # phases must be (-1)^{a.x} times a constant: check the pattern is a character
    sign = np.rint(phase.real).astype(int)
    if np.abs(phase - sign).max() > 1e-9:
        return False
    rows = np.argmax(nz, axis=0)   # row of each column
    s = np.array([sign[rows[x]] for x in range(128)])  # sign at column x
    for a in range(128):
        if all(s[x] == (-1) ** bin(x & a).count("1") * s[0] for x in range(128)):
            return True
    return False


def clifford_fixing_delta(C):
    """C conjugates every X_j, Z_j to a Pauli and fixes delta_{7,2} up to phase."""
    d72 = (dl.weights(7) == 2).astype(complex)
    v = C @ d72
    if proportional(v, d72) is None:
        return False
    Cd = C.conj().T
    for kind in "XZ":
        for j in range(7):
            if not is_pauli(C @ pauli7(kind, j) @ Cd):
                return False
    return True


def enumerate_group(verbose=True):
    """Every g with a twisted Clifford lift, as (pi, u, l, q, a, matrix, lambda)."""
    d40, d41, d42 = targets()
    diags = []
    for l in itertools.product(range(4), repeat=N2):
        for q in itertools.product(range(2), repeat=len(PAIRS)):
            ph = diag_phases(l, q)
            if np.allclose(ph[W2] / ph[W2[0]], 1):
                diags.append((l, q))
    found = []
    for pi in itertools.permutations(range(N2)):
        for u in E4:
            for l, q in diags:
                g = matrix_of(pi, u, l, q)
                v = g @ d41
                supp = np.flatnonzero(np.abs(v) > 1e-9)
                phs = v[supp] / v[supp[0]]
                if np.abs(phs.imag).max() > 1e-9:
                    continue
                # P = X^u Z^a with (-1)^{a.(u+e_j)} matching the signs of v on u + e_j
                signs = {int(x): int(np.rint(phs[k].real)) for k, x in enumerate(supp)}
                a_ok = None
                for a in range(16):
                    pat = [(-1) ** bin(x & a).count("1") for x in supp]
                    if all(pat[k] * pat[0] == signs[int(x)] for k, x in enumerate(supp)):
                        a_ok = a
                        break
                if a_ok is None:
                    continue
                P = pauli(u, a_ok)
                res = lift(g, P)
                if res is None:
                    continue
                found.append((pi, u, l, q, a_ok, g, res[0], res[1]))
    if verbose:
        print(f"  {len(diags)} diagonal patterns constant on W2; {len(found)} maps g with a twisted lift")
    return found


def close(gen_perms, N):
    """The group generated by the permutations, as an array (order x N)."""
    ident = np.arange(N, dtype=np.int32)
    seen = {ident.tobytes(): ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for h in frontier:
            for p in gen_perms:
                k = p[h].astype(np.int32)
                kb = k.tobytes()
                if kb not in seen:
                    seen[kb] = k
                    nxt.append(k)
        frontier = nxt
    return np.array(list(seen.values()), dtype=np.int32)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check-all", action="store_true", help="verify the Clifford property of every lift (slow)")
    a = ap.parse_args(argv[1:])
    t0 = time.time()
    found = enumerate_group()
    untwisted = sum(1 for f in found if f[1] == 0 and f[4] in (0, 15))
    print(f"  of which untwisted (u = 0, P in {{I, Z^4}}): {untwisted}; {time.time() - t0:.0f}s")
    geom = dc.Geometry(7, 2, 3)
    D = dl.load_dictionary(4)
    psi = dl.dicke(4, 2)
    index = dl.index_of(D)
    N = D.shape[1]
    # generators: maps added one at a time until every found map's permutation lies in the closure;
    # every generator's lift is verified to be a Clifford unitary fixing delta_{7,2}
    rng = np.random.default_rng(5)
    order = rng.permutation(len(found)).tolist()
    gens, gen_meta = [np.asarray(dl.symmetry_perms(psi, D, [(np.eye(16), True)], index)[0], dtype=np.int32)], ["conj"]
    Gp = close(gens, N)
    digest = lambda row: hashlib.sha1(np.ascontiguousarray(row, dtype=np.int32).tobytes()).digest()  # noqa: E731
    members = {digest(row) for row in Gp}
    checked = 0
    for n, i in enumerate(order):
        f = found[i]
        pm = np.asarray(dl.symmetry_perms(psi, D, [(f[5], False)], index)[0], dtype=np.int32)
        if digest(pm) in members:
            continue
        if not clifford_fixing_delta(f[7]):
            print(f"  generator {i} FAILS the Clifford check")
            return 1
        checked += 1
        gens.append(pm)
        gen_meta.append(f"pi={f[0]} u={f[1]:04b} l={f[2]} q={f[3]} a={f[4]:04b}")
        Gp = close(gens, N)
        members = {digest(row) for row in Gp}
        print(f"  generator {len(gens)}: closure order {len(Gp)} after {n + 1} of {len(found)} maps, {time.time() - t0:.0f}s", flush=True)
    # a sample of the remaining lifts verified too
    idx = list(range(len(found))) if a.check_all else sorted(set(rng.choice(len(found), 24, replace=False).tolist()))
    bad = [i for i in idx if not clifford_fixing_delta(found[i][7])]
    print(f"  Clifford lifts verified on {checked} generators and {len(idx)} sampled maps: {'all pass' if not bad else f'{len(bad)} FAIL'}")
    if bad:
        return 1
    E = dc.DickeCoverEnumerator(geom, 0, D=D)
    old = [np.asarray(p, dtype=np.int32) for p in E.info["perms"]]
    G0 = close(old, N)
    old_in_new = all(digest(row) in members for row in G0)
    roots = dl.orbit_roots([p for p in gens], N)[0]
    n_orb = len(np.unique(roots))
    print(f"  group on the dictionary: G (05b) order {len(G0)}, {E.info['orbits']} state orbits; "
          f"G' order {len(Gp)} from {len(gens)} generators, {n_orb} state orbits; G <= G': {old_in_new}; "
          f"{len(found)} maps g found (times 2 for conjugation = {2 * len(found)}); {time.time() - t0:.0f}s")
    if a.write:
        os.makedirs(DATA, exist_ok=True)
        path = os.path.join(DATA, "symmetry5_D72.npz")
        np.savez_compressed(path, G_generators=np.array(old), Gp_generators=np.array(gens),
                            Gp_generator_meta=np.array(gen_meta), G_order=len(G0), Gp_order=len(Gp),
                            state_orbits_G=E.info["orbits"], state_orbits_Gp=n_orb, n_maps=len(found))
        print(f"  wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
