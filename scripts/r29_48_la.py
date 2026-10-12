"""Route 48: exact linear algebra over K, Smith exponents over the DVR O_(pi), stabilizer codes.
A stabilizer state is a code list: -1 off the support, k in Z/4 meaning i^k (unnormalised tau 1_A)."""
from r29_48_lib import *


def kvec(code):
    return [ZERO if c < 0 else IPOW[c % 4] for c in code]


def solve(cols, target):
    """coefficients c (list of K) with sum c_j cols[j] = target, or None; cols independent assumed checked."""
    M = len(cols); N = len(target)
    A = [[cols[j][x] for j in range(M)] + [target[x]] for x in range(N)]
    piv = []; r = 0
    for c in range(M):
        p = next((i for i in range(r, N) if not iszero(A[i][c])), None)
        if p is None:
            return "dependent"
        A[r], A[p] = A[p], A[r]
        iv = inv(A[r][c]); A[r] = [mul(iv, z) for z in A[r]]
        for i in range(N):
            if i != r and not iszero(A[i][c]):
                f = A[i][c]; A[i] = [sub(z, mul(f, y)) for z, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    if any(not iszero(A[i][M]) for i in range(r, N)):
        return None
    return [A[i][M] for i in range(M)]


def smith_vpi(cols):
    """pi-adic elementary divisors of the O_(pi)-module spanned by cols (DVR elimination)."""
    A = [list(c) for c in cols]  # each column a list of K entries
    out = []
    while A:
        best = None
        for j, c in enumerate(A):
            for x, z in enumerate(c):
                v = vpi(z)
                if v < INF and (best is None or v < best[0]):
                    best = (v, j, x)
        if best is None:
            out += [INF] * len(A); break
        v, j, x = best
        pc = A.pop(j); iv = inv(pc[x])
        for k in range(len(A)):
            if not iszero(A[k][x]):
                f = mul(A[k][x], iv)  # valuation >= 0
                A[k] = [sub(a, mul(f, b)) for a, b in zip(A[k], pc)]
        # row x is now zero in the remaining columns, so the row operations clearing the pivot
        # column do not touch them: the pivot contributes the divisor pi^v.
        out.append(v)
    return sorted(out)


def is_flat(S):
    S = set(S); x0 = min(S); L = {x ^ x0 for x in S}
    if len(S) & (len(S) - 1):
        return False
    return all((a ^ b) in L for a in L for b in L)


def is_stab(code):
    """exact test: support an affine flat, phase i^{l(y)} (-1)^{q(y)} in flat coordinates."""
    S = [x for x, c in enumerate(code) if c >= 0]
    if not S or not is_flat(S):
        return False
    x0 = S[0]; basis = []; span = {0}
    for x in S:
        d = x ^ x0
        if d not in span:
            basis.append(d); span |= {s ^ d for s in span}
    k = len(basis); g = {}
    for y in range(1 << k):
        x = x0
        for j in range(k):
            if y >> j & 1:
                x ^= basis[j]
        g[y] = (code[x] - code[x0]) % 4
    lin = [g[1 << j] for j in range(k)]
    h = {y: (g[y] - sum(lin[j] for j in range(k) if y >> j & 1)) % 4 for y in g}
    if any(v % 2 for v in h.values()):
        return False
    q = {(a, b): h[(1 << a) | (1 << b)] // 2 for a in range(k) for b in range(a + 1, k)}
    for y in g:
        bits = [j for j in range(k) if y >> j & 1]
        if (sum(q[(a, b)] for ai, a in enumerate(bits) for b in bits[ai + 1:]) % 2) * 2 != h[y]:
            return False
    return True
