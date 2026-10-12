"""Route 41 (round 29): exact test whether a vector is a scalar multiple of a stabilizer state.

is_stab(v): support S must be an affine flat a + U (|S| = 2^k, U closed under XOR), all
entries of v/v[a] in mu_4, and the phase i^g on U (g: U -> Z_4, g(0) = 0) of the form
sum_j l_j y_j + 2 h(y) with l in {0,1}^k and h of F_2-degree <= 2 (y = coordinates of U in
a basis).  This is the Dehaene-De Moor normal form used in r29_41_stab.py.
"""
import numpy as np


def _basis(U):
    B, span = [], {0}
    for u in U:
        if u not in span:
            B.append(u)
            span |= {s ^ u for s in span}
    return B, span


def is_stab(v, tol=1e-9):
    S = [x for x in range(len(v)) if abs(v[x]) > tol]
    k = len(S).bit_length() - 1
    if not S or len(S) != 1 << k:
        return False
    a = S[0]
    U = [x ^ a for x in S]
    B, span = _basis(U)
    if len(B) != k or span != set(U):
        return False
    ph = [v[a ^ 0]] and None
    g = {}
    for y in range(1 << k):
        x = a
        for j in range(k):
            if (y >> j) & 1:
                x ^= B[j]
        r = v[x] / v[a]
        e = int(np.argmin(np.abs(np.array([1, 1j, -1, -1j]) - r)))
        if abs(np.array([1, 1j, -1, -1j])[e] - r) > 1e-7:
            return False
        g[y] = e
    l = [g[1 << j] % 2 for j in range(k)]
    h = []
    for y in range(1 << k):
        d = (g[y] - sum(l[j] * ((y >> j) & 1) for j in range(k))) % 4
        if d % 2:
            return False
        h.append(d // 2)
    # Moebius transform: ANF of h, all monomials of degree <= 2
    anf = h[:]
    for j in range(k):
        for y in range(1 << k):
            if (y >> j) & 1:
                anf[y] ^= anf[y ^ (1 << j)]
    return all(c == 0 or bin(y).count("1") <= 2 for y, c in enumerate(anf))


if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from r29_41_stab import stab_states
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    S = stab_states(n)
    assert all(is_stab(s) for s in S), "false negative"
    rng = np.random.default_rng(0)
    vals = np.array([0, 1, 1j, -1, -1j])
    rnd = [vals[rng.integers(0, 5, size=1 << n)] for _ in range(20000)]
    keys = {tuple(np.round(s, 6)) for s in S}
    bad = 0
    for v in rnd:
        nz = np.nonzero(v)[0]
        if len(nz) == 0:
            continue
        w = v / v[nz[0]]
        if is_stab(v) != (tuple(np.round(w, 6)) in keys):
            bad += 1
    print(f"n={n}: {len(S)} states all accepted; random mismatches {bad}")
