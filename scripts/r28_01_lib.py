#!/usr/bin/env python3
"""Round 28 route 01: helpers around the exact routine sigma_and_amax (scripts/r26_04_amax.py).

States are int arrays of length 2^n: -1 off the support, k in Z4 for the value i^k.
all_states(n) streams every stabilizer state of n qubits once up to global phase
(n=3: 1080, n=4: 36720, n=5: 2423520) as (flat, phase) data; state_of builds the array.
"""
import itertools, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax, make_state, tensor, popcount, bit, e2  # noqa: F401


def rref_subspaces(n, k):
    """all k-dim linear subspaces of F_2^n as lists of k basis vectors in reduced echelon form
    (pivot bits descending); yields (basis, pivot_mask)."""
    for pivots in itertools.combinations(range(n - 1, -1, -1), k):
        pmask = sum(1 << p for p in pivots)
        free = [[j for j in range(p) if not (pmask >> j) & 1] for p in pivots]
        nfree = sum(len(f) for f in free)
        for bits in range(1 << nfree):
            basis, c = [], 0
            for p, f in zip(pivots, free):
                v = 1 << p
                for j in f:
                    if (bits >> c) & 1:
                        v |= 1 << j
                    c += 1
                basis.append(v)
            yield basis, pmask


def all_flats(n):
    """every affine flat of F_2^n once: (offset b with zero pivot bits, basis)."""
    for k in range(n + 1):
        for basis, pmask in rref_subspaces(n, k):
            nonpiv = [j for j in range(n) if not (pmask >> j) & 1]
            for bits in range(1 << len(nonpiv)):
                b = 0
                for c, j in enumerate(nonpiv):
                    if (bits >> c) & 1:
                        b |= 1 << j
                yield b, basis


def state_of(n, b, basis, a, B):
    """tau 1_A with A = b + span(basis), exponent sum a_j y_j + 2 sum B_jl y_j y_l (Z4)."""
    k = len(basis)
    s = np.full(1 << n, -1, dtype=np.int64)
    pairs = list(itertools.combinations(range(k), 2))
    for y in range(1 << k):
        x, z = b, 0
        for j in range(k):
            if (y >> j) & 1:
                x ^= basis[j]
                z += a[j]
        for (j, l), bjl in zip(pairs, B):
            if bjl and (y >> j) & 1 and (y >> l) & 1:
                z += 2
        s[x] = z % 4
    return s


def all_states(n, flats=None):
    """stream (b, basis, a, B) for every stabilizer state up to phase (a[0..k-1] in Z4, B bits)."""
    for b, basis in (flats if flats is not None else all_flats(n)):
        k = len(basis)
        for a in itertools.product(range(4), repeat=k):
            for B in itertools.product(range(2), repeat=k * (k - 1) // 2):
                yield b, basis, a, B


def evaluate(states):
    """exact (amax, exps, nsigma, K) or None if dependent / rank-deficient."""
    try:
        r = sigma_and_amax(states)
    except ValueError:
        return None
    if r["amax"] is None:
        return None
    return r["amax"], r["exps"], r["nsigma"], r["K"]


if __name__ == "__main__":
    for n in (2, 3, 4):
        print("n=%d states=%d" % (n, sum(1 for _ in all_states(n))))
