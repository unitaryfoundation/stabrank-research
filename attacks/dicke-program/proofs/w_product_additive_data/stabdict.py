"""Complete dictionary of n-qubit stabilizer states (n <= 5) as normalized vectors.

A stabilizer state, after dividing by its first nonzero entry, has entries in
{0, 1, i, -1, -i}; we encode such a vector as a 3-bit-per-entry code (0 for zero,
1 + (phase exponent) for i^phase) split into two uint64 halves, and store the
sorted 64-bit hash of the pair together with the halves for exact re-checking.
Every state is generated exactly once: base point x0 = minimum of the flat,
direction space given by a reduced echelon basis, phase f(x0 + W y) = l.y + 2 y^T Q y
mod 4 with f(x0) = 0.
"""
import itertools
import numpy as np

TOL = 1e-9


def bits(n):
    return ((np.arange(1 << n)[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)


def linear_subspaces(n, d):
    """All d-dim linear subspaces of F_2^n as reduced-echelon basis lists (ints)."""
    if d == 0:
        yield []
        return
    for pivots in itertools.combinations(range(n), d):
        # basis vector j has bit pivots[j], zero at other pivots, free at non-pivot
        # positions above its own pivot (positions > pivots[j] that are not pivots).
        free = [[p for p in range(pj + 1, n) if p not in pivots] for pj in pivots]
        nfree = sum(len(f) for f in free)
        for mask in range(1 << nfree):
            basis = []
            k = 0
            for j, pj in enumerate(pivots):
                v = 1 << pj
                for p in free[j]:
                    if (mask >> k) & 1:
                        v |= 1 << p
                    k += 1
                basis.append(v)
            yield basis


def span_points(basis):
    d = len(basis)
    pts = np.zeros(1 << d, dtype=np.int64)
    for y in range(1 << d):
        x = 0
        for j in range(d):
            if (y >> j) & 1:
                x ^= basis[j]
        pts[y] = x
    return pts


def encode_codes(codes):
    """codes: (K, N) int array with entries in 0..4 (N <= 32). Returns (hi, lo) uint64."""
    K, N = codes.shape
    lo = np.zeros(K, dtype=np.uint64)
    hi = np.zeros(K, dtype=np.uint64)
    for j in range(N):
        col = codes[:, j].astype(np.uint64)
        if j < 16:
            lo |= col << np.uint64(3 * j)
        else:
            hi |= col << np.uint64(3 * (j - 16))
    return hi, lo


def hash_pair(hi, lo):
    return (hi * np.uint64(0x9E3779B97F4A7C15) + lo * np.uint64(0xC2B2AE3D27D4EB4F)) \
        + (hi ^ (lo >> np.uint64(7)))


class StabDict:
    def __init__(self, n):
        self.n = n
        N = 1 << n
        B = bits(n)
        his, los = [], []
        total = 0
        for d in range(n + 1):
            Y = bits(d)  # (2^d, d)
            pairs = list(itertools.combinations(range(d), 2))
            P = np.array([[Y[y, j] * Y[y, k] for (j, k) in pairs] for y in range(1 << d)],
                         dtype=np.int64).reshape(1 << d, len(pairs))
            # l in Z_4^d: enumerate as base-4 digits
            Lall = np.array(list(itertools.product(range(4), repeat=d)), dtype=np.int64) \
                .reshape(4 ** d, d)
            Qall = bits(len(pairs)) if pairs else np.zeros((1, 0), dtype=np.int64)
            lin = (Lall @ Y.T) % 4                      # (4^d, 2^d)
            quad = (2 * (Qall @ P.T)) % 4               # (2^{dd}, 2^d)
            f = ((lin[:, None, :] + quad[None, :, :]) % 4).astype(np.int8)
            f = f.reshape(-1, 1 << d)  # (4^d 2^dd, 2^d)
            for basis in linear_subspaces(n, d):
                pts = span_points(basis)
                # cosets: base points x0 minimal in coset
                seen = np.zeros(N, dtype=bool)
                for x0 in range(N):
                    if seen[x0]:
                        continue
                    coset = pts ^ x0
                    seen[coset] = True
                    codes = np.zeros((f.shape[0], N), dtype=np.int8)
                    codes[:, coset] = 1 + f
                    hi, lo = encode_codes(codes)
                    his.append(hi)
                    los.append(lo)
                    total += f.shape[0]
        hi = np.concatenate(his)
        lo = np.concatenate(los)
        h = hash_pair(hi, lo)
        order = np.argsort(h, kind="stable")
        self.h = h[order]
        self.hi = hi[order]
        self.lo = lo[order]
        self.size = total

    def normalize_codes(self, V):
        """V: (K, N) complex. Returns (codes (K, N) int, ok (K,) bool, zero (K,) bool).
        ok = all entries of V / first nonzero are in {0, +-1, +-i}."""
        K, N = V.shape
        mod = np.abs(V)
        nz = mod > TOL
        zero = ~nz.any(axis=1)
        first = np.argmax(nz, axis=1)
        piv = V[np.arange(K), first]
        piv = np.where(zero, 1.0, piv)
        W = V / piv[:, None]
        ang = np.angle(W)
        q = np.rint(ang / (np.pi / 2)).astype(np.int64) % 4
        pred = (1j) ** q
        ok = np.all((~nz) | (np.abs(W - pred) < 1e-7), axis=1)
        codes = np.where(nz, 1 + q, 0)
        return codes, ok, zero

    def is_stab_or_zero(self, V):
        """V: (K, N) complex. Boolean (K,): row is zero or a stabilizer ray."""
        codes, ok, zero = self.normalize_codes(V)
        hi, lo = encode_codes(codes)
        h = hash_pair(hi, lo)
        idx = np.searchsorted(self.h, h)
        idx = np.minimum(idx, len(self.h) - 1)
        # a hash may collide; scan forward over equal hashes (rare)
        found = np.zeros(len(h), dtype=bool)
        for off in range(4):
            j = np.minimum(idx + off, len(self.h) - 1)
            found |= (self.h[j] == h) & (self.hi[j] == hi) & (self.lo[j] == lo)
        return zero | (ok & found)

    def is_stab(self, V):
        codes, ok, zero = self.normalize_codes(V)
        return self.is_stab_or_zero(V) & ~zero


if __name__ == "__main__":
    import sys, time
    n = int(sys.argv[1])
    t0 = time.time()
    D = StabDict(n)
    expect = (2 ** n) * np.prod([2 ** j + 1 for j in range(1, n + 1)])
    print(f"n={n}: {D.size} states (expected {expect}), unique hashes "
          f"{len(np.unique(D.h))}, {time.time() - t0:.1f}s")
