"""Check S43340: no nonzero F in Sym^k(C^(2^n)) has R(T_b) F = -F when 0 < |b| < k.

R(M)|X> = |X M^T> on X in F_2^(n x k) (column a = slot a, an n-bit label).
T_b(x) = x + <b,x> b. We build an orthonormal basis B of Sym^k from multisets of
slot labels, the permutation R(T_b) as an index map, and print
dim{F in Sym^k : R F = -F} = dim ker(B^* (I+R)/2 B) (the matrix is PSD, and
c^* A c = ||(I+R)/2 B c||^2 because (I+R)/2 is an orthogonal projector).
For b = 1_[6] and k = 6 the space is nonzero (the sextic of S42201).
"""
import itertools
import sys

import numpy as np


def slot_labels_to_index(labels, n):
    idx = 0
    for lab in labels:
        idx = (idx << n) | lab
    return idx


def r_index_map(b, n, k):
    """perm[idx] = index of R(T_b)|idx>; slot a holds an n-bit label."""
    dim = 2 ** (n * k)
    perm = np.empty(dim, dtype=np.int64)
    bsupp = [a for a in range(k) if b[a]]
    for idx in range(dim):
        labels = [(idx >> (n * (k - 1 - a))) & (2 ** n - 1) for a in range(k)]
        # per qubit q: x = bits of the k labels; <b,x> = XOR of labels over supp(b)
        par = 0
        for a in bsupp:
            par ^= labels[a]
        new = [lab ^ par if b[a] else lab for a, lab in enumerate(labels)]
        perm[slot_labels_to_index(new, n)] = idx
    return perm


def sym_basis(n, k):
    dim = 2 ** (n * k)
    cols = []
    for ms in itertools.combinations_with_replacement(range(2 ** n), k):
        v = np.zeros(dim)
        for p in set(itertools.permutations(ms)):
            v[slot_labels_to_index(p, n)] = 1.0
        cols.append(v / np.linalg.norm(v))
    return np.array(cols).T


def minus_dim(n, k, b):
    B = sym_basis(n, k)
    perm = r_index_map(b, n, k)
    RB = B[perm, :]  # R|perm[j]> = |j>, so (R v)[j] = v[perm[j]]; R is an involution
    QB = (B + RB) / 2
    A = B.T @ QB
    ev = np.linalg.eigvalsh((A + A.T) / 2)
    return B.shape[1], int(np.sum(ev < 1e-9)), float(np.min(ev))


if __name__ == "__main__":
    # |b| = 6 = k is the sextic case (nonzero); |b| = 6 < k should give 0;
    # |b| = 2 is a slot swap (control, always 0); |b| = 4 < k as a further check.
    cases = [(1, 6), (1, 7), (1, 8), (1, 10), (2, 6), (2, 7), (2, 8)]
    for n, k in cases:
        for w in (6, 4, 2):
            b = [1] * w + [0] * (k - w)
            dsym, dneg, mn = minus_dim(n, k, b)
            print(f"n={n} k={k} |b|={w}: dim Sym^k={dsym}, "
                  f"dim{{F: RF=-F}}={dneg}, min eig={mn:.4f}")
            sys.stdout.flush()
