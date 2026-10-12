"""Route 05 (round 30): exact distances to Reed-Muller codes RM(d,6), d <= 4.

Points of F_2^6 are ints 0..63, a function is a 64-bit mask (python int).
RM(0..2,6): brute force over all codewords (RM(2,6) has 2^22 words).
RM(3,6): coset minimum weights by syndromes. The dual of RM(3,6) is RM(2,6), so the
syndrome of a mask is its vector of parities against the 22 monomials of degree <= 2.
Minimum weights <= 4 by enumeration of all sets of <= 4 points; weights 5..12 by
sumsets of syndrome sets, computed with a Walsh-Hadamard transform on 2^22 entries.
RM(4,6) is the extended Hamming code (covering radius 2): distance 0, 1 or 2 by parity.
"""
import itertools
import numpy as np
from r29_44_lib import rm_codewords, popcount64

N = 64
MONO2 = []
for k in range(3):
    for T in itertools.combinations(range(6), k):
        MONO2.append(sum(1 << p for p in range(N) if all((p >> t) & 1 for t in T)))
POS_SYN = [sum(((h >> p) & 1) << i for i, h in enumerate(MONO2)) for p in range(N)]


def syn(mask):
    s = 0
    for p in range(N):
        if (mask >> p) & 1:
            s ^= POS_SYN[p]
    return s


def wht(a):
    a = a.astype(np.float64).copy()
    h = 1
    while h < len(a):
        a = a.reshape(-1, 2, h)
        a = np.stack([a[:, 0, :] + a[:, 1, :], a[:, 0, :] - a[:, 1, :]], axis=1).reshape(-1)
        h *= 2
    return a


def coset_min_weights(wmax=12):
    """minw[s] = least weight of a vector with syndrome s (255 if > wmax)."""
    minw = np.full(1 << 22, 255, dtype=np.uint8)
    for w in range(5):
        for T in itertools.combinations(range(N), w):
            s = 0
            for p in T:
                s ^= POS_SYN[p]
            if minw[s] > w:
                minw[s] = w
    H4 = wht(minw <= 4)
    for w in range(5, wmax + 1):
        conv = wht(H4 * wht(minw <= w - 4)) / (1 << 22)
        minw[(conv > 0.5) & (minw > w)] = w
    return minw


class RM6:
    def __init__(self):
        self.words = [rm_codewords(6, d) for d in range(3)]
        self.minw = coset_min_weights()

    def dist(self, mask, d):
        if d >= 5:
            return 0
        if d == 4:
            return 0 if bin(mask).count("1") % 2 == 0 and self._deg(mask) <= 4 else None
        if d == 3:
            return int(self.minw[syn(mask)])
        w = self.words[d]
        f = np.array([mask], dtype=np.uint64)
        return int(popcount64(f[:, None] ^ w[None, :]).min())

    def _deg(self, mask):
        from r29_44_lib import anf_degree, mask_to_vec
        return anf_degree(mask_to_vec(mask, 6))

    def deg_eps(self, mask, eps):
        """Least d with dist(f, RM(d,6)) <= eps*64 (d <= 4 handled by d=3 radius check)."""
        thr = eps * N
        for d in range(4):
            if self.dist(mask, d) <= thr:
                return d
        return 4 if thr >= 2 else self._deg(mask)
