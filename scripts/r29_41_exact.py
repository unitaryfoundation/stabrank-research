"""Route 41 (round 29): exact Gaussian-rational linear algebra for small decompositions.

G = (Fraction re, Fraction im).  solve(cols, t) returns the unique coefficient list c with
sum c_j cols_j = t (cols independent) or None; verification is exact on every coordinate.
"""
from fractions import Fraction as Fr


def g(z):
    return (Fr(int(round(z.real))), Fr(int(round(z.imag))))


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def div(a, b):
    n = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / n, (a[1] * b[0] - a[0] * b[1]) / n)


ZERO = (Fr(0), Fr(0))


def solve(cols, t):
    """cols: list of r complex vectors (Gaussian integer entries); t: complex vector."""
    r, N = len(cols), len(t)
    rows = [[g(cols[j][x]) for j in range(r)] + [g(t[x])] for x in range(N)]
    piv_rows, R = [], [row[:] for row in rows]
    used = set()
    for j in range(r):
        p = next((x for x in range(N) if x not in used and R[x][j] != ZERO), None)
        if p is None:
            return None                      # dependent columns
        used.add(p)
        piv_rows.append(p)
        for x in range(N):
            if x != p and R[x][j] != ZERO:
                f = div(R[x][j], R[p][j])
                R[x] = [sub(R[x][k], mul(f, R[p][k])) for k in range(r + 1)]
    for x in range(N):
        if x not in used and R[x][r] != ZERO:
            return None                      # t not in the span
    c = [div(R[piv_rows[j]][r], R[piv_rows[j]][j]) for j in range(r)]
    for x in range(N):                       # independent exact check
        s = ZERO
        for j in range(r):
            s = add(s, mul(c[j], g(cols[j][x])))
        if s != g(t[x]):
            return None
    return c


def vpi(c):
    nrm = c[0] * c[0] + c[1] * c[1]
    num, den, v = nrm.numerator, nrm.denominator, 0
    while num % 2 == 0:
        num //= 2; v += 1
    while den % 2 == 0:
        den //= 2; v -= 1
    return v


def depth(coeffs):
    return max(0, -min(vpi(c) for c in coeffs))


def cstr(c):
    return f"{c[0]}+{c[1]}i"
