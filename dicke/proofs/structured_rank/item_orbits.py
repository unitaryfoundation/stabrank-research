"""Orbit counts of the items of the item method under the full symmetry group
S_a x S_b, against the block permutations S_{a-1} x S_{b-1} of the compressed qubits
that g3b.py uses.

An item on the compressed m = a + b - 2 qubits is a Hermitian Pauli Q with nonzero
X-part and a sign eps. In the uncompressed picture the Paulis commuting with Z_L and Z_R
(X-part of even weight on each side) modulo <Z_L, Z_R> correspond to the Paulis on the
compressed qubits; since Z_L psi = Z_R psi = -psi, the item (Q Z_L, eps) equals the item
(Q, -eps). So the items are the classes of (u, v, eps), u even on each side and nonzero,
under (u, v, eps) ~ (u, v + 1_L, -eps) ~ (u, v + 1_R, -eps); there are 2 (2^m - 1) 2^m
of them, and S_a x S_b acts by permuting the bits of u and v. Orbits by union-find.
"""
import sys, itertools, math
import numpy as np
import sr


def perm_bits(x, pi):
    y = 0
    for i, j in enumerate(pi):
        if (x >> i) & 1:
            y |= 1 << j
    return y


def canon(u, v, eps, a, b):
    n = a + b
    oneL = (1 << a) - 1
    oneR = ((1 << b) - 1) << a
    cands = [(u, v, eps), (u, v ^ oneL, -eps), (u, v ^ oneR, -eps), (u, v ^ oneL ^ oneR, eps)]
    return min(cands)


def item_orbits(a, b):
    n = a + b
    N = 1 << n
    maskL = (1 << a) - 1
    items = {}
    for u in range(1, N):
        if sr.popcount(u & maskL) % 2 or sr.popcount(u >> a) % 2:
            continue
        for v in range(N):
            for eps in (1, -1):
                c = canon(u, v, eps, a, b)
                if c not in items:
                    items[c] = len(items)
    I = len(items)
    assert I == 2 * (2 ** (n - 2) - 1) * 2 ** (n - 2), I
    parent = list(range(I))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    gens = []
    # generators of S_a x S_b: adjacent transpositions
    for i in range(a - 1):
        pi = list(range(n)); pi[i], pi[i + 1] = pi[i + 1], pi[i]; gens.append(pi)
    for j in range(b - 1):
        pi = list(range(n)); pi[a + j], pi[a + j + 1] = pi[a + j + 1], pi[a + j]; gens.append(pi)
    for (u, v, eps), k in items.items():
        for pi in gens:
            c = canon(perm_bits(u, pi), perm_bits(v, pi), eps, a, b)
            r1, r2 = find(k), find(items[c])
            if r1 != r2:
                parent[r1] = r2
    full = len(set(find(k) for k in range(I)))
    # block permutations of the compressed qubits only: S_{a-1} x S_{b-1} acting on the
    # non-parity qubits (bits 1..a-1 and a+1..n-1), the group g3b uses
    parent = list(range(I))
    gens = []
    for i in range(1, a - 1):
        pi = list(range(n)); pi[i], pi[i + 1] = pi[i + 1], pi[i]; gens.append(pi)
    for j in range(1, b - 1):
        pi = list(range(n)); pi[a + j], pi[a + j + 1] = pi[a + j + 1], pi[a + j]; gens.append(pi)
    for (u, v, eps), k in items.items():
        for pi in gens:
            c = canon(perm_bits(u, pi), perm_bits(v, pi), eps, a, b)
            r1, r2 = find(k), find(items[c])
            if r1 != r2:
                parent[r1] = r2
    block = len(set(find(k) for k in range(I)))
    print(f"({a},{b}): {I} items; orbits under S_{a - 1} x S_{b - 1} (block permutations, g3b): {block}; "
          f"under the full S_{a} x S_{b}: {full}; saving factor {block / full:.2f}")
    return I, block, full


if __name__ == "__main__":
    for a, b in [(3, 3), (3, 4), (4, 4), (3, 5), (4, 5)]:
        item_orbits(a, b)
