#!/usr/bin/env python3
"""Round 29 route 30: the explicit decompositions of S1060 (Theorem 1.2) and S1061 (Lemma 2.1)
built from a Chain (r29_30_lib) and a 0/1 vector t (dict point -> 0/1), checked exactly:
every term is coef * (stabilizer state) (r26_04_amax.is_stabilizer) and the terms sum to t."""
from fractions import Fraction as Fr
from r26_04_amax import is_stabilizer
from r29_30_lib import is_flat


def val(ch, t, i, S, k=None):
    k = ch.B[i]['k'] if k is None else k
    vs = {t.get(ch.enc(x, k), 0) for x in S}
    assert len(vs) == 1, "t not constant on a cell"
    return vs.pop()


def ind(ch, i, S, sg=1):
    return {ch.enc(x, ch.B[i]['k']): sg for x in S}


def one_Y(ch, i, which, coef):
    """coef * 1_Y, Y = Z or N of block i: one term if Y is a flat, else (1_T +- eps w)/2."""
    b = ch.B[i]
    Y = ch.Z(i) if which == 'Z' else ch.N(i)
    if not Y or coef == 0:
        return []
    if is_flat(Y):
        return [(coef, ind(ch, i, Y))]
    s = b['eps'] * (1 if which == 'Z' else -1)
    return [(coef * Fr(1, 2), ind(ch, i, b['T'])),
            (coef * Fr(1, 2), {ch.enc(x, b['k']): s * b['w'][x] for x in b['T']})]


def edges(ch, t, beta):
    out = []
    for i, b in enumerate(ch.B):
        if b['parent'] is None:
            if beta[i]:
                out.append((beta[i], ind(ch, i, b['T'])))
            continue
        p = b['parent']
        a = val(ch, t, p, b['F']) - beta[p]
        if a == 0 and beta[i] == 0:
            continue
        u = a if a else beta[i]
        d = {ch.enc(x, ch.B[p]['k']): a // u for x in b['F']} if a else {}
        if beta[i]:
            d.update({ch.enc(x, b['k']): beta[i] // u for x in b['T']})
        out.append((u, d))
    return out


def cells(ch, t, i):
    N, Z = ch.N(i), ch.Z(i)
    n = val(ch, t, i, N) if N else None
    z = val(ch, t, i, Z) if (Z and ch.B[i]['k'] == ch.L) else None
    return n, z


def theorem(ch, t):
    """S1060 scheme; returns (terms, predicted bound beta0 + E + sum c_b)."""
    beta, res, cs = {}, [], 0
    for i, b in enumerate(ch.B):
        n, z = cells(ch, t, i)
        if b['k'] < ch.L:
            beta[i] = n if n is not None else 0
            continue
        if n is None or z is None or z == n:
            beta[i] = n if n is not None else z
            continue
        Z, N = ch.Z(i), ch.N(i)
        if is_flat(Z):
            beta[i] = n; res += one_Y(ch, i, 'Z', z - n); cs += 1
        elif is_flat(N):
            beta[i] = z; res += one_Y(ch, i, 'N', n - z); cs += 1
        else:
            beta[i] = n; res += one_Y(ch, i, 'Z', z - n); cs += 2
    roots = sum(1 for b in ch.B if b['parent'] is None)
    return edges(ch, t, beta) + res, roots + (len(ch.B) - roots) + cs


def lemma(ch, t, bsp):
    """S1061 scheme for spine constants bsp (dict non-leaf block -> 0/1); returns (terms, RHS)."""
    beta, res, rhs = dict(bsp), [], 0
    cN = lambda S: 0 if not S else (1 if is_flat(S) else 2)
    for i, b in enumerate(ch.B):
        n, z = cells(ch, t, i)
        if b['k'] < ch.L:
            if n is not None and n != beta[i]:
                res += one_Y(ch, i, 'N', n - beta[i])
            rhs += 1 - (cN(ch.N(i)) if (n is not None and n != beta[i]) else 0)
            continue
        if n is None or z is None or z == n:
            beta[i] = n if n is not None else z; rhs += 1
            continue
        Y, Yc = ('Z', 'N') if z == 1 else ('N', 'Z')
        SY = ch.Z(i) if Y == 'Z' else ch.N(i)
        SYc = ch.N(i) if Y == 'Z' else ch.Z(i)
        g = val(ch, t, b['parent'], b['F'])
        D = int(not is_flat(SY) and not is_flat(SYc))
        rhs -= D * int(g != beta[b['parent']])
        if is_flat(SY) or not is_flat(SYc):
            beta[i] = 0; res += one_Y(ch, i, Y, 1)
        else:
            beta[i] = 1; res += one_Y(ch, i, Yc, -1)
    return edges(ch, t, beta) + res, rhs


def verify(ch, t, terms):
    """exact: every term a stabilizer state, sum == t on all points."""
    acc = {}
    for c, d in terms:
        sup = sorted(d)
        code = {p: (0 if d[p] == 1 else 2) for p in sup}
        assert set(d.values()) <= {1, -1}
        if not is_stabilizer(sup, code):
            return False
        for p, v in d.items():
            acc[p] = acc.get(p, 0) + Fr(c) * v
    pts = set(acc) | set(t)
    return all(acc.get(p, 0) == t.get(p, 0) for p in pts)
