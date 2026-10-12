"""Route 44 (round 29): helpers for approximate F2-degree vs stabilizer rank.

Points of F_2^n are integers p in [0, 2^n), coordinate k is (p >> k) & 1.
A subset S of F_2^n is a bitmask (python int) or a 0/1 numpy vector.
"""
import itertools
import numpy as np


def monomial_table(n, d):
    """Rows = evaluations of all monomials of degree <= d (0/1 vectors)."""
    pts = np.arange(2 ** n)
    rows = []
    for k in range(d + 1):
        for T in itertools.combinations(range(n), k):
            v = np.ones(2 ** n, dtype=np.uint8)
            for t in T:
                v &= ((pts >> t) & 1).astype(np.uint8)
            rows.append(v)
    return np.array(rows, dtype=np.uint8)


def rm_codewords(n, d):
    """All codewords of RM(d, n) as an array of uint64 masks (n <= 5 only)."""
    M = monomial_table(n, d)
    masks = [int(sum(int(b) << i for i, b in enumerate(row))) for row in M]
    words = np.zeros(1, dtype=np.uint64)
    for m in masks:
        words = np.concatenate([words, words ^ np.uint64(m)])
    return words


_POP16 = np.array([bin(i).count("1") for i in range(1 << 16)], dtype=np.uint8)


def popcount64(a):
    a = a.astype(np.uint64)
    s = np.zeros(a.shape, dtype=np.int64)
    for sh in (0, 16, 32, 48):
        s += _POP16[((a >> np.uint64(sh)) & np.uint64(0xFFFF)).astype(np.int64)]
    return s


def dist_to_rm(fmasks, words, chunk=4096):
    """Minimum Hamming distance of each mask in fmasks to the code `words`."""
    fm = np.asarray(fmasks, dtype=np.uint64)
    out = np.full(len(fm), 1 << 30, dtype=np.int64)
    for a in range(0, len(words), chunk):
        w = words[a:a + chunk]
        d = popcount64(fm[:, None] ^ w[None, :]).min(axis=1)
        out = np.minimum(out, d)
    return out


def anf_degree(vec):
    """Exact F2-degree of a 0/1 vector of length 2^n (Moebius transform)."""
    a = np.array(vec, dtype=np.uint8) & 1
    N = len(a)
    n = N.bit_length() - 1
    h = 1
    while h < N:
        for i in range(0, N, 2 * h):
            a[i + h:i + 2 * h] ^= a[i:i + h]
        h *= 2
    deg = -1
    for p in range(N):
        if a[p]:
            deg = max(deg, bin(p).count("1"))
    return deg


def mask_to_vec(m, n):
    return np.array([(m >> p) & 1 for p in range(2 ** n)], dtype=np.uint8)


def vec_to_mask(v):
    return int(sum(int(b) << i for i, b in enumerate(v)))
