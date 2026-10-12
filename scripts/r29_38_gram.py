"""Route 38 (round 29): Gram-Smith checks and coefficient heights.

Exact arithmetic over Z[i] / Q(i) with Python ints and Fractions.
Gaussian integers are pairs (a, b) meaning a + b i.

Usage: uv run --with numpy python scripts/r29_38_gram.py MODE [args]
  MODE stab N        : count stabilizer vectors on N qubits
  MODE gram N M T    : T random bases of random M-dim spans on N qubits; check
                       2^l(B) * #nonsing <= det G <= prod 2^{d_l}
  MODE coef N T      : T random full stabilizer bases of C^{2^N}; coefficients
                       of e_0 and of 1_{weight 1}; report v, |b|^2, Odd(b)
"""
import sys, itertools, random
from fractions import Fraction as Fr


def gmul(x, y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def gadd(x, y):
    return (x[0]+y[0], x[1]+y[1])


def gsub(x, y):
    return (x[0]-y[0], x[1]-y[1])


def gconj(x):
    return (x[0], -x[1])


def gnorm(x):
    return x[0]*x[0]+x[1]*x[1]


def v2(m):
    """2-adic valuation of a nonzero rational (int or Fraction)."""
    m = Fr(m)
    num, den = abs(m.numerator), m.denominator
    c = 0
    while num % 2 == 0:
        num //= 2; c += 1
    while den % 2 == 0:
        den //= 2; c -= 1
    return c


def vpi(x):
    """varpi-adic valuation of a nonzero Gaussian rational x=(Fr,Fr): v_2(N x)."""
    return v2(Fr(x[0])**2+Fr(x[1])**2)


UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def stab_vectors(n):
    """All stabilizer vectors tau*1_A, entries in {0} U mu_4, first nonzero = 1."""
    D = 1 << n
    seen = set()
    out = []
    for d in range(n+1):
        for gens in itertools.combinations(range(1, D), d):
            # keep only independent generator sets in reduced echelon-ish form
            span = {0}
            ok = True
            for g in gens:
                if g in span:
                    ok = False; break
                span = span | {s ^ g for s in span}
            if not ok:
                continue
            for x0 in range(D):
                pts = [x0 ^ s for s in [0]]
                pts = []
                for u in range(1 << d):
                    x = x0
                    for j in range(d):
                        if (u >> j) & 1:
                            x ^= gens[j]
                    pts.append((u, x))
                for lin in itertools.product(range(4), repeat=d):
                    for qb in range(1 << (d*(d-1)//2)):
                        vec = [(0, 0)]*D
                        for u, x in pts:
                            e = sum(lin[j] for j in range(d) if (u >> j) & 1)
                            k = 0; q = 0
                            for a in range(d):
                                for b in range(a+1, d):
                                    if (qb >> k) & 1 and (u >> a) & 1 and (u >> b) & 1:
                                        q ^= 1
                                    k += 1
                            vec[x] = UNITS[(e + 2*q) % 4]
                        # normalise: first nonzero entry -> 1
                        f = next(c for c in vec if c != (0, 0))
                        inv = gconj(f)  # units: inverse = conjugate
                        vec = tuple(gmul(c, inv) for c in vec)
                        if vec not in seen:
                            seen.add(vec); out.append(vec)
    return out


def qdiv(x, y):
    """Gaussian rationals as (Fr, Fr): x / y."""
    nn = y[0]*y[0]+y[1]*y[1]
    t = gmul(x, gconj(y))
    return (Fr(t[0])/nn, Fr(t[1])/nn)


def det(mat):
    """Exact determinant of a square matrix over Q(i)."""
    a = [[(Fr(c[0]), Fr(c[1])) for c in row] for row in mat]
    m = len(a); d = (Fr(1), Fr(0))
    for c in range(m):
        p = next((r for r in range(c, m) if a[r][c] != (0, 0)), None)
        if p is None:
            return (Fr(0), Fr(0))
        if p != c:
            a[c], a[p] = a[p], a[c]; d = (-d[0], -d[1])
        d = gmul(d, a[c][c])
        for r in range(c+1, m):
            if a[r][c] != (0, 0):
                f = qdiv(a[r][c], a[c][c])
                a[r] = [gsub(a[r][j], gmul(f, a[c][j])) for j in range(m)]
    return d


def solve(mat, rhs):
    """Solve mat x = rhs over Q(i), mat square nonsingular (Cramer-free GE)."""
    m = len(mat)
    a = [[(Fr(c[0]), Fr(c[1])) for c in row] + [(Fr(rhs[i][0]), Fr(rhs[i][1]))]
         for i, row in enumerate(mat)]
    for c in range(m):
        p = next(r for r in range(c, m) if a[r][c] != (0, 0))
        a[c], a[p] = a[p], a[c]
        piv = a[c][c]
        a[c] = [qdiv(x, piv) for x in a[c]]
        for r in range(m):
            if r != c and a[r][c] != (0, 0):
                f = a[r][c]
                a[r] = [gsub(a[r][j], gmul(f, a[c][j])) for j in range(m+1)]
    return [a[i][m] for i in range(m)]


def odd(x):
    """Odd(b) = |b|^2 / 2^{v(b)} for a Gaussian rational b != 0."""
    nb = Fr(x[0])**2 + Fr(x[1])**2
    return nb / Fr(2)**v2(nb)


def gram(cols):
    """Hermitian Gram matrix G_lm = <s_l, s_m> of Gaussian-integer vectors."""
    M = len(cols)
    return [[(sum(gmul(gconj(cols[l][x]), cols[m][x])[0] for x in range(len(cols[0]))),
              sum(gmul(gconj(cols[l][x]), cols[m][x])[1] for x in range(len(cols[0]))))
             for m in range(M)] for l in range(M)]


def dims(cols):
    return [sum(1 for c in s if c != (0, 0)).bit_length()-1 for s in cols]


def minors(cols):
    """All M x M row minors of the coordinate matrix: list of (X, det)."""
    D, M = len(cols[0]), len(cols)
    out = []
    for X in itertools.combinations(range(D), M):
        dt = det([[cols[l][x] for l in range(M)] for x in X])
        out.append((X, dt))
    return out


def mode_gram(n, M, T, seed=1):
    import numpy as np
    rng = random.Random(seed)
    st = stab_vectors(n)
    worst_gap = None; done = 0; eq = 0
    while done < T:
        cols = rng.sample(st, M)
        mins = [(X, d) for X, d in minors(cols) if d != (0, 0)]
        if not mins:
            continue
        ell = min(vpi(d) for X, d in mins)
        G = gram(cols)
        dG = det(G)
        assert dG[1] == 0 and dG[0] > 0 and dG[0].denominator == 1
        dG = int(dG[0])
        cb = sum(int(Fr(d[0])**2 + Fr(d[1])**2) for X, d in mins)
        assert cb == dG, (cb, dG)                       # Cauchy-Binet
        assert v2(dG) >= ell                            # 2^ell | det G
        assert dG >= len(mins) * 2**ell                 # Cauchy-Binet + (F1)
        dl = dims(cols)
        assert dG <= 2**sum(dl)                         # Hadamard
        gap = sum(dl) - ell
        Gh = np.array([[complex(float(G[a][b][0]), float(G[a][b][1])) / 2**((dl[a]+dl[b])/2)
                        for b in range(M)] for a in range(M)])
        lam = float(np.linalg.eigvalsh(Gh)[0])
        if dG == 2**ell * len(mins):
            eq += 1
        if worst_gap is None or gap < worst_gap[0]:
            worst_gap = (gap, ell, dl, lam)
        done += 1
    print(f"gram n={n} M={M} trials={T}: all asserts passed; "
          f"equality 2^l*#nonsing = det G in {eq} trials; "
          f"min (sum d - l) = {worst_gap}")


def mode_coef(n, T, seed=2):
    rng = random.Random(seed)
    st = stab_vectors(n)
    D = 1 << n
    targets = {"e0": [(1, 0)] + [(0, 0)]*(D-1),
               "L1": [((1 if bin(x).count('1') == 1 else 0), 0) for x in range(D)]}
    best = {}
    done = 0
    while done < T:
        cols = rng.sample(st, D)
        S = [[cols[l][x] for l in range(D)] for x in range(D)]
        if det(S) == (0, 0):
            continue
        done += 1
        for name, t in targets.items():
            b = solve(S, t)
            for bl in b:
                if bl == (0, 0):
                    continue
                vb, nb, ob = vpi(bl), Fr(bl[0])**2 + Fr(bl[1])**2, odd(bl)
                key = (name, vb)
                if key not in best or nb > best[key][0]:
                    best[key] = (nb, ob, bl)
    for key in sorted(best):
        nb, ob, bl = best[key]
        print(f"target {key[0]} v(b)={key[1]:3d}: max |b|^2 = {nb} (Odd = {ob}), b = {bl[0]} + {bl[1]} i")


def mode_ones(n):
    """Check <1, s> = 0 or unit * varpi^j with j >= dim supp s, for all s."""
    st = stab_vectors(n)
    hist = {}
    for s in st:
        z = (sum(c[0] for c in s), sum(c[1] for c in s))
        d = dims([s])[0]
        if z == (0, 0):
            hist[(d, None)] = hist.get((d, None), 0) + 1
            continue
        nz = gnorm(z)
        assert nz & (nz - 1) == 0, (s, z)        # norm is a power of 2
        j = nz.bit_length() - 1                  # v_varpi(z) = v_2(N z)
        assert j >= d, (s, z, d)
        hist[(d, j)] = hist.get((d, j), 0) + 1
    print(f"ones n={n}: {len(st)} states, all asserts passed; (dim, v) counts:",
          sorted(hist.items(), key=lambda kv: (kv[0][0], -1 if kv[0][1] is None else kv[0][1])))


if __name__ == "__main__":
    md = sys.argv[1]
    if md == "ones":
        mode_ones(int(sys.argv[2]))
    if md == "stab":
        print(len(stab_vectors(int(sys.argv[2]))))
    elif md == "gram":
        mode_gram(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif md == "coef":
        mode_coef(int(sys.argv[2]), int(sys.argv[3]))
