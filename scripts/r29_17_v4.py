#!/usr/bin/env python3
"""Round 29 route 17 (referee of round 28 route 01): exact checks for S0546 and S0544(d).
uv run --with numpy python scripts/r29_17_v4.py
Own enumeration of all stabilizer states (flats x Clifford phases), own integer Smith form by
determinantal divisors; sigma_and_amax of scripts/r26_04_amax.py only as a cross-check."""
import itertools, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax, make_state  # noqa: E402


def span(vs):
    S = {0}
    for v in vs:
        S |= {s ^ v for s in S}
    return S


def all_states(n):
    """every unnormalised stabilizer state once (value 1 at the least point of its support)."""
    flats = set()
    for k in range(n + 1):
        for vs in itertools.combinations(range(1, 1 << n), k):
            L = span(vs)
            if len(L) == 1 << k:
                flats |= {frozenset(b ^ l for l in L) for b in range(1 << n)}
    out = []
    for F in flats:
        b, basis = min(F), []
        for x in sorted(F):
            if (x ^ b) not in span(basis):
                basis.append(x ^ b)
        k, pairs = len(basis), list(itertools.combinations(range(len(basis)), 2))
        for a in itertools.product(range(4), repeat=k):
            for B in itertools.product(range(2), repeat=len(pairs)):
                s = [-1] * (1 << n)
                for y in range(1 << k):
                    x, z = b, 0
                    for j in range(k):
                        if y >> j & 1:
                            x ^= basis[j]
                            z += a[j]
                    z += 2 * sum(Bv for (j, l), Bv in zip(pairs, B) if y >> j & 1 and y >> l & 1)
                    s[x] = z % 4
                out.append(tuple(s))
    return out


def det(M):
    """exact integer determinant (Bareiss)."""
    M, n, sign, prev = [list(r) for r in M], len(M), 1, 1
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c]), None)
        if p is None:
            return 0
        if p != c:
            M[c], M[p], sign = M[p], M[c], -sign
        for r in range(c + 1, n):
            for j in range(c + 1, n):
                M[r][j] = (M[r][j] * M[c][c] - M[r][c] * M[c][j]) // prev
        prev = M[c][c]
    return sign * M[n - 1][n - 1]


def smith_v2(N):
    """2-adic exponents of the invariant factors d_k = D_k / D_{k-1} (D_k = gcd of k-minors)."""
    K, M, D = len(N), len(N[0]), [1]
    for k in range(1, M + 1):
        g = 0
        for R in itertools.combinations(range(K), k):
            for C in itertools.combinations(range(M), k):
                g = math.gcd(g, det([[N[r][c] for c in C] for r in R]))
        D.append(g)
    return [((D[k] & -D[k]).bit_length() - (D[k - 1] & -D[k - 1]).bit_length()) for k in range(1, M + 1)]


if __name__ == "__main__":
    b = lambda x, j: x >> j & 1
    q1 = lambda x: (b(x, 0) * b(x, 1) + b(x, 0) * b(x, 2) + b(x, 1) * b(x, 2)) % 2
    q2 = lambda x: (b(x, 0) + b(x, 0) * b(x, 1) + b(x, 1) * b(x, 3)) % 2
    cell = [2 * q1(x) + q2(x) for x in range(16)]
    print("V4 cell sizes (q1,q2)=00,01,10,11:", [cell.count(c) for c in range(4)])
    st = all_states(4)
    print("4-qubit stabilizer states:", len(st), "distinct:", len(set(st)))
    rays = [s for s in st if all(len({s[x] for x in range(16) if cell[x] == c}) == 1 for c in range(4))]
    print("cell-constant states (= rays of V4, since V4 = all cell-constant functions):", len(rays))
    for s in rays:
        print("   ", "".join(str(v) for v in s))
    N = [[(-1) ** ((s1 * (c >> 1) + s2 * (c & 1)) % 2) for s1 in (0, 1) for s2 in (0, 1)] for c in range(4)]
    print("V4 atom-value matrix Smith, varpi-exponents:", [2 * e for e in smith_v2(N)])
    V4 = [make_state(4, lambda x: True, lambda x, s1=s1, s2=s2: 2 * (s1 * q1(x) + s2 * q2(x)))
          for s1 in (0, 1) for s2 in (0, 1)]
    r = sigma_and_amax(V4)
    print("sigma_and_amax(V4): exps", r["exps"], "|Sigma|", r["nsigma"], "K", r["K"])
    NJ = [[1] * 6] + [[1 if c in (0, j) else -1 for c in range(6)] for j in range(1, 6)]
    print("J-2I pattern N_P varpi-exponents:", [2 * e for e in smith_v2(NJ)], "det", det(NJ))
