import itertools
import numpy as np
PH = np.array([1, 1j, -1, -1j])

def stabilizer_dictionary(n):
    """Every n-qubit stabilizer state once, as a Gaussian-integer vector with
    entry 1 at the offset of its support (so distinct rows are distinct rays)."""
    vecs = []
    cols = list(range(n))
    for d in range(n + 1):
        for piv in itertools.combinations(cols, d):
            free_pos = [[c for c in cols if c not in piv and c > piv[i]] for i in range(d)]
            nfree = sum(len(f) for f in free_pos)
            nonpiv = [c for c in cols if c not in piv]
            for fbits in range(1 << nfree):
                basis = []
                k = 0
                for i in range(d):
                    bv = 1 << piv[i]
                    for c in free_pos[i]:
                        if (fbits >> k) & 1:
                            bv |= 1 << c
                        k += 1
                    basis.append(bv)
                for obits in range(1 << len(nonpiv)):
                    x0 = 0
                    for j, c in enumerate(nonpiv):
                        if (obits >> j) & 1:
                            x0 |= 1 << c
                    pts = []
                    for tt in range(1 << d):
                        x = x0
                        for i in range(d):
                            if (tt >> i) & 1:
                                x ^= basis[i]
                        pts.append(x)
                    pairs = list(itertools.combinations(range(d), 2))
                    for l in itertools.product(range(4), repeat=d):
                        for qb in range(1 << len(pairs)):
                            vec = np.zeros(1 << n, dtype=complex)
                            for tt, x in enumerate(pts):
                                e = sum(l[i] for i in range(d) if (tt >> i) & 1)
                                e += 2 * sum(1 for k2, (i, j) in enumerate(pairs)
                                             if (qb >> k2) & 1 and (tt >> i) & 1 and (tt >> j) & 1)
                                vec[x] = PH[e % 4]
                            vecs.append(vec)
    return np.array(vecs)


def canon_arrays(R):
    """Projective canonical form of the rows of a complex array with
    Gaussian-integer entries: multiply by the conjugate of the leading entry,
    divide by the gcd of all parts. Returns (re, im, has_nonzero)."""
    re = np.rint(R.real).astype(np.int64)
    im = np.rint(R.imag).astype(np.int64)
    nz = (re != 0) | (im != 0)
    has = nz.any(axis=1)
    lead = np.argmax(nz, axis=1)
    lr = re[np.arange(len(R)), lead]
    li = im[np.arange(len(R)), lead]
    r2 = re * lr[:, None] + im * li[:, None]
    i2 = im * lr[:, None] - re * li[:, None]
    g = np.gcd.reduce(np.concatenate([np.abs(r2), np.abs(i2)], axis=1), axis=1)
    g[g == 0] = 1
    return r2 // g[:, None], i2 // g[:, None], has


