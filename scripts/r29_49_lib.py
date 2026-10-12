"""r29_49_lib.py -- round 29 route 49 (referee of route 22): own stabilizer machinery.

Vectors are int8 'codes': -1 = zero entry, k in 0..3 = i^k.  Bit j of an index = qubit j.
Stabilizer states: tau * 1_F, F affine flat, tau(y) = i^{c.y + 2 q(y)} in affine coordinates
y of F (Dehaene-De Moor).  Rays are normalised so that the first nonzero entry is 1 (code 0).
Written independently of scripts/r29_22_*.py.
"""
import itertools
from fractions import Fraction as Fr
import numpy as np


def _is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _primes_1mod4(start, k):
    out, n = [], start - (start % 4) + 1
    while len(out) < k:
        n -= 4
        if _is_prime(n):
            out.append(n)
    return out


Q1, Q2 = _primes_1mod4(2 ** 31 - 2 ** 20, 2)     # two primes = 1 mod 4 below 2^31


def sqrt_m1(p):
    for g in range(2, 200):
        r = pow(g, (p - 1) // 4, p)
        if r * r % p == p - 1:
            return r
    raise ValueError(p)


J1, J2 = sqrt_m1(Q1), sqrt_m1(Q2)


def subspaces(n, d):
    """all d-dim subspaces of F_2^n as lists of d generator bitmasks (RREF, lead = top bit)."""
    for piv in itertools.combinations(range(n), d):
        frees = [[c for c in range(p) if c not in piv] for p in piv]
        for bits in itertools.product(*[range(2 ** len(f)) for f in frees]):
            rows = []
            for p, f, b in zip(piv, frees, bits):
                r = 1 << p
                for k, c in enumerate(f):
                    if (b >> k) & 1:
                        r |= 1 << c
                rows.append(r)
            yield piv, rows


def phase_table(d):
    """rows: all phase functions f(y) = c.y + 2 q(y) mod 4 on F_2^d (int8, shape (*, 2^d))."""
    ys = [[(y >> i) & 1 for i in range(d)] for y in range(2 ** d)]
    pairs = [(i, j) for i in range(d) for j in range(i, d)]
    out = []
    for c in range(2 ** d):
        for q in range(2 ** len(pairs)):
            f = []
            for y in ys:
                v = sum(((c >> i) & 1) * y[i] for i in range(d))
                v += 2 * sum(((q >> k) & 1) * y[i] * y[j] for k, (i, j) in enumerate(pairs))
                f.append(v % 4)
            out.append(f)
    return np.array(out, np.int8)


def normalise(codes):
    """normalise rows (2-d int8 array) so that the first nonzero entry has code 0."""
    codes = np.array(codes, np.int8, copy=True)
    nz = codes >= 0
    first = np.argmax(nz, axis=1)
    ph = codes[np.arange(len(codes)), first].astype(np.int16)
    out = np.where(nz, (codes.astype(np.int16) - ph[:, None]) % 4, -1)
    return out.astype(np.int8)


def stab_rays(n):
    """all stabilizer rays on n qubits, normalised, as an int8 array (count, 2^n)."""
    N = 2 ** n
    blocks = []
    for d in range(n + 1):
        F = phase_table(d)
        for piv, rows in subspaces(n, d):
            pts0 = [0]
            for g in rows:
                pts0 = pts0 + [p ^ g for p in pts0]     # pts0[y] = sum_i y_i g_i
            pts0 = np.array(pts0)
            nonpiv = [c for c in range(n) if c not in piv]
            for tb in range(2 ** len(nonpiv)):
                t = sum(1 << c for k, c in enumerate(nonpiv) if (tb >> k) & 1)
                blk = np.full((len(F), N), -1, np.int8)
                blk[:, pts0 ^ t] = F
                blocks.append(blk)
    rays = normalise(np.concatenate(blocks))
    assert len({r.tobytes() for r in rays}) == len(rays)
    return rays


def ray_index(rays):
    return {r.tobytes(): k for k, r in enumerate(rays)}


def modvals(codes, p, ip):
    """codes -> values mod p (int64), i -> ip."""
    tab = np.array([1, ip, p - 1, p - ip, 0], np.int64)   # index -1 -> last
    return tab[codes.astype(np.int64)]


def to_gauss(codes):
    """codes -> (re, im) int64 arrays."""
    re = np.array([1, 0, -1, 0, 0], np.int64)[codes.astype(np.int64)]
    im = np.array([0, 1, 0, -1, 0], np.int64)[codes.astype(np.int64)]
    return re, im


# ---- exact Gaussian rationals: tuples (Fr re, Fr im) ----
def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def ginv(a):
    n = a[0] * a[0] + a[1] * a[1]
    return (a[0] / n, -a[1] / n)


def gmodp(a, p, ip):
    """reduce a Gaussian rational modulo the prime (p, i - ip)."""
    re = a[0].numerator * pow(a[0].denominator, -1, p) % p
    im = a[1].numerator * pow(a[1].denominator, -1, p) % p
    return (re + ip * im) % p


def vpi(a):
    """valuation at varpi = 1 + i of a nonzero Gaussian rational: v_2 of its norm."""
    n = a[0] * a[0] + a[1] * a[1]
    num, den = n.numerator, n.denominator
    v = 0
    while num % 2 == 0:
        num //= 2
        v += 1
    while den % 2 == 0:
        den //= 2
        v -= 1
    return v


ONE, ZERO = (Fr(1), Fr(0)), (Fr(0), Fr(0))
CODEG = [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(-1), Fr(0)), (Fr(0), Fr(-1))]


def gvec(codes):
    return [ZERO if c < 0 else CODEG[c] for c in codes]


def solve_exact(cols, t):
    """cols: list of r vectors (lists of Gaussian rationals), t: vector.  Returns the exact
    coefficient list c with sum c_j cols_j = t, or None if t is not in the span or the
    columns are dependent."""
    r, N = len(cols), len(t)
    M = [[cols[j][x] for j in range(r)] + [t[x]] for x in range(N)]
    piv, row = [], 0
    for j in range(r + 1):
        k = next((i for i in range(row, N) if M[i][j] != ZERO), None)
        if k is None:
            continue
        if j == r:
            return None                     # inconsistent
        M[row], M[k] = M[k], M[row]
        iv = ginv(M[row][j])
        M[row] = [gmul(iv, e) for e in M[row]]
        for i in range(N):
            if i != row and M[i][j] != ZERO:
                f = M[i][j]
                M[i] = [gsub(e, gmul(f, g)) for e, g in zip(M[i], M[row])]
        piv.append(j)
        row += 1
    if len(piv) < r:
        return None                         # dependent columns
    return [M[i][r] for i in range(r)]


if __name__ == '__main__':
    for n in range(1, 5):
        print(n, len(stab_rays(n)))
    print('primes', Q1, Q2, J1, J2)
