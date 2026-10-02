"""R26: independent verification of R16's S(13) <= 54.

Nothing is taken from R16's pipeline except the raw kernels in data/r16_g5-5-3.npz.
The verdict uses NO floating point:
  1. expand each block-weight kernel to a full 2^13 vector (float, only to read structure off);
  2. certify each term is a stabilizer state with my own structural test, and in doing so
     extract its support flat A_l and its Z_4 phase exponent e_l exactly;
  3. REBUILD the 54 columns exactly over Z[i] as i^{e_l} on A_l (scalars are irrelevant to a
     span question), giving an 8192 x 54 Gaussian-integer matrix;
  4. for each Dicke layer D^13_k, k = 0..13, pick 54 rows on which the matrix is invertible
     (found mod p = 65537), solve the 54 x 54 system EXACTLY over Q(i) with Fractions, and
     verify the solution against all 8192 coordinates in exact arithmetic;
  5. control: a random 0/1 vector must fail.
"""
import itertools, sys, random
import numpy as np
from fractions import Fraction

P = 65537
IP = 256          # 256^2 = -1 mod 65537


def popcount(x):
    return bin(x).count("1")


# ----------------------------------------------------------- structural stabilizer certificate
def stab_structure(v, tol=1e-7):
    """Return (support list, {x: e mod 4}, dim) if v is a stabilizer state, else (None, reason)."""
    sup = [x for x in range(len(v)) if abs(v[x]) > tol]
    if not sup:
        return None, "zero vector"
    mods = np.array([abs(v[x]) for x in sup])
    if mods.max() - mods.min() > 1e-8 * mods.max():
        return None, "non-constant modulus"
    b = sup[0]
    basis = []
    for p in sup[1:]:
        u = p ^ b
        for w in basis:
            u = min(u, u ^ w)
        if u:
            basis.append(u); basis.sort(reverse=True)
    k = len(basis)
    if len(sup) != 1 << k:
        return None, "support not affine (size)"
    span = {b}
    for u in basis:
        span |= {s ^ u for s in span}
    if span != set(sup):
        return None, "support not affine"
    a0 = v[b]
    h = {}
    for x in sup:
        r = v[x] / a0
        t = int(np.argmin([abs(r - 1j ** t) for t in range(4)]))
        if abs(r - 1j ** t) > 1e-6:
            return None, "phase not a power of i"
        h[x] = t
    coord, inv = {}, {}
    for m in range(1 << k):
        x = b
        for i in range(k):
            if m >> i & 1:
                x ^= basis[i]
        coord[x] = m; inv[m] = x
    a = [h[inv[1 << i]] % 4 for i in range(k)]
    for x in sup:
        m = coord[x]
        idx = [i for i in range(k) if m >> i & 1]
        pred = sum(a[i] for i in idx) % 4
        for i, j in itertools.combinations(idx, 2):
            bij = (h[inv[(1 << i) | (1 << j)]] - a[i] - a[j]) % 4
            if bij not in (0, 2):
                return None, "pair phase not in 2Z"
            pred = (pred + bij) % 4
        if pred % 4 != h[x] % 4:
            return None, "phase degree > 2"
    return (sup, h, k), "ok"


# ----------------------------------------------------------- exact Q(i) linear algebra
class GQ:
    """Gaussian rational a + b i with Fraction a, b."""
    __slots__ = ("a", "b")
    def __init__(self, a=0, b=0):
        self.a = Fraction(a); self.b = Fraction(b)
    def __add__(s, o): return GQ(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return GQ(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return GQ(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    def inv(s):
        d = s.a * s.a + s.b * s.b
        return GQ(s.a / d, -s.b / d)
    def is_zero(s): return s.a == 0 and s.b == 0
    def __repr__(s): return "(%s+%si)" % (s.a, s.b)


IPOW = [GQ(1, 0), GQ(0, 1), GQ(-1, 0), GQ(0, -1)]


def solve_exact(rows, rhs, r):
    """Solve an r x r system exactly. rows: list of r lists of GQ; rhs: list of GQ."""
    M = [list(row) + [rhs[i]] for i, row in enumerate(rows)]
    for c in range(r):
        piv = None
        for i in range(c, r):
            if not M[i][c].is_zero():
                piv = i; break
        if piv is None:
            return None
        M[c], M[piv] = M[piv], M[c]
        iv = M[c][c].inv()
        M[c] = [x * iv for x in M[c]]
        for i in range(r):
            if i != c and not M[i][c].is_zero():
                f = M[i][c]
                M[i] = [M[i][j] - f * M[c][j] for j in range(r + 1)]
    return [M[i][r] for i in range(r)]


def main():
    fn = "attacks/round7/data/r16_g5-5-3.npz"
    d = np.load(fn, allow_pickle=True)
    K = d["K"]
    prof = tuple(int(t) for t in d["prof"])
    m = sum(prof)
    N = 1 << m
    dims = [b + 1 for b in prof]
    print("certificate %s : profile %s, m = %d, grid %s = %d, terms = %d"
          % (fn, prof, m, dims, int(np.prod(dims)), K.shape[0]))
    assert K.shape[1] == int(np.prod(dims)), (K.shape, dims)
    starts = np.cumsum([0] + list(prof))

    # --- block-grid reduction, checked: an S_{B_1}x...xS_{B_t}-invariant vector is a function of
    #     the block weights, and the number of x with a given weight profile is prod binom(b_j,n_j).
    cnt = {}
    idxof = np.zeros(N, dtype=np.int64)
    for x in range(N):
        ws = tuple(popcount((x >> starts[t]) & ((1 << prof[t]) - 1)) for t in range(len(prof)))
        j = 0
        for t in range(len(prof)):
            j = j * dims[t] + ws[t]
        idxof[x] = j
        cnt[ws] = cnt.get(ws, 0) + 1
    from math import comb
    ok = all(cnt[ws] == int(np.prod([comb(prof[t], ws[t]) for t in range(len(prof))]))
             for ws in cnt)
    print("  block-weight fibre sizes equal prod binom(b_j,n_j): %s   (so the isometry weight is"
          " sqrt of that; span questions are weight-independent)" % ok)

    vecs = [K[l][idxof] for l in range(K.shape[0])]
    r = len(vecs)

    # --- 2. structural stabilizer certificate
    cols = []
    bad = 0
    for l, v in enumerate(vecs):
        st, why = stab_structure(v)
        if st is None:
            bad += 1
            print("  term %d NOT STABILIZER: %s" % (l, why))
            continue
        sup, h, k = st
        col = [GQ(0, 0)] * N
        for x in sup:
            col[x] = IPOW[h[x] % 4]
        cols.append(col)
    print("  terms certified stabilizer: %d / %d  (non-stabilizer: %d)" % (len(cols), r, bad))
    if bad:
        return

    # --- 3. find 54 rows with an invertible minor, mod p
    A = np.zeros((N, r), dtype=np.int64)
    for l, col in enumerate(cols):
        for x in range(N):
            if not col[x].is_zero():
                e = 0 if col[x].a == 1 else (1 if col[x].b == 1 else (2 if col[x].a == -1 else 3))
                A[x, l] = pow(IP, e, P)
    M = A.copy() % P
    rowsel, rr = [], 0
    piv = {}
    work = M.copy()
    for x in range(N):
        row = work[x].copy()
        for c, pr in piv.items():
            if row[c] % P:
                row = (row - int(row[c]) * pr) % P
        nz = np.nonzero(row % P)[0]
        if len(nz):
            c = int(nz[0])
            inv = pow(int(row[c]), P - 2, P)
            piv[c] = (row * inv) % P
            rowsel.append(x)
            rr += 1
            if rr == r:
                break
    print("  rank over F_p = %d (need %d): %s" % (rr, r, "independent" if rr == r else "DEPENDENT"))
    if rr != r:
        return

    # --- 4. exact solve and full verification, for every Dicke layer
    sub = [[cols[l][x] for l in range(r)] for x in rowsel]
    worst = None
    for k in range(m + 1):
        rhs = [GQ(1, 0) if popcount(x) == k else GQ(0, 0) for x in rowsel]
        c = solve_exact(sub, rhs, r)
        if c is None:
            print("  layer k=%d : singular minor" % k)
            return
        okk = True
        for x in range(N):
            acc = GQ(0, 0)
            for l in range(r):
                if not cols[l][x].is_zero():
                    acc = acc + cols[l][x] * c[l]
            tgt = GQ(1, 0) if popcount(x) == k else GQ(0, 0)
            if not (acc - tgt).is_zero():
                okk = False
                break
        print("  Dicke layer k=%2d in the span, verified EXACTLY at all %d coordinates: %s"
              % (k, N, okk))
        if not okk:
            worst = k
    if worst is None:
        print("  ==> all %d Dicke layers lie in the span: Sym_%d is contained, S(%d) <= %d"
              % (m + 1, m, m, r))
        import math
        print("  ==> c_sym <= (1/%d) log2 %d = %.7f" % (m, r, math.log2(r) / m))

    # --- 5. control
    rng = random.Random(0)
    tgt = [GQ(rng.randint(0, 1), 0) for _ in range(N)]
    rhs = [tgt[x] for x in rowsel]
    c = solve_exact(sub, rhs, r)
    misses = 0
    for x in range(N):
        acc = GQ(0, 0)
        for l in range(r):
            if not cols[l][x].is_zero():
                acc = acc + cols[l][x] * c[l]
        if not (acc - tgt[x]).is_zero():
            misses += 1
    print("  control (random 0/1 vector): %d of %d coordinates NOT matched (must be > 0)"
          % (misses, N))


if __name__ == "__main__":
    main()
