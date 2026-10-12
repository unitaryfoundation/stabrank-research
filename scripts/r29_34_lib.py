"""Round 29 route 34 (referee of route 31): exact helpers.
Vectors are dicts point -> Gaussian integer (re, im) (exact Python ints); zero entries omitted.
Stabilizer test: support an affine flat, all values w[x] = i^k w[x0], phase a Clifford phase
(r26_04_amax.is_stabilizer, route 26's checker, independent of route 31's r29_31_lib)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import is_stabilizer

UN = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def gm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def vadd(*vs):
    out = {}
    for v in vs:
        for x, c in v.items():
            s = out.get(x, (0, 0))
            s = (s[0] + c[0], s[1] + c[1])
            if s == (0, 0):
                out.pop(x, None)
            else:
                out[x] = s
    return out


def vscale(v, c):
    return {x: gm(c, e) for x, e in v.items()}


def ind(P, c=(1, 0)):
    return {x: c for x in P}


def is_stab_mult(w):
    """w nonzero and a scalar multiple of a stabilizer state (exact)."""
    sup = sorted(w)
    if not sup:
        return False
    x0 = sup[0]
    z = {}
    for x in sup:
        k = next((k for k in range(4) if gm(UN[k], w[x0]) == w[x]), None)
        if k is None:
            return False
        z[x] = k
    return is_stabilizer(sup, z)


def span_of(diffs):
    S = {0}
    for d in diffs:
        if d not in S:
            S = S | {s ^ d for s in S}
    return frozenset(S)


def is_flat(P):
    P = list(P)
    if not P:
        return False
    D = span_of([p ^ P[0] for p in P])
    return len(D) == len(P) and {P[0] ^ d for d in D} == set(P)


def all_flats(m):
    """all affine flats of F_2^m, as frozensets (own enumeration: subspaces, then cosets)."""
    subs, frontier = {frozenset({0})}, [frozenset({0})]
    while frontier:
        new = []
        for U in frontier:
            for v in range(1, 1 << m):
                if v not in U:
                    W = frozenset(U | {u ^ v for u in U})
                    if W not in subs:
                        subs.add(W); new.append(W)
        frontier = new
    fl = set()
    for U in subs:
        for c in range(1 << m):
            fl.add(frozenset(u ^ c for u in U))
    return fl


def anf_degree(A, S):
    """F_2-degree of 1_S restricted to the flat A, in affine coordinates of A."""
    A = sorted(A)
    x0 = A[0]
    gens, D = [], {0}
    for p in A:
        if p ^ x0 not in D:
            gens.append(p ^ x0); D = D | {d ^ (p ^ x0) for d in D}
    d = len(gens)
    f = []
    for y in range(1 << d):
        x = x0
        for j in range(d):
            if (y >> j) & 1:
                x ^= gens[j]
        f.append(1 if x in S else 0)
    for j in range(d):
        for y in range(1 << d):
            if (y >> j) & 1:
                f[y] ^= f[y ^ (1 << j)]
    return max([bin(y).count("1") for y in range(1 << d) if f[y]] + [-1])


def rank2_witness(S, FL):
    """for a 0/1 vector 1_S (S not a flat): a witness of chi(1_S) = 2 over C, or None.
    Shapes (route 34 re-derivation of S0180 for 0/1 targets over C): S = A sym-diff B for flats
    A, B (covers both N and X), or S strictly inside a flat A with deg_A(1_S) <= 2."""
    S = frozenset(S)
    for A in FL:
        if frozenset(A ^ S) in FL:
            return ("symdiff", len(A), len(A ^ S))
        if S < A and anf_degree(A, S) <= 2:
            return ("sameflat", len(A))
    return None


def two_term(v, FL):
    """explicit <= 2-term decomposition of a 0/1 vector v (dict) as a list of vectors, or None."""
    if not v:
        return []
    if is_stab_mult(v):
        return [v]
    for A in FL:
        for c in ((1, 0), (-1, 0)):
            r = vadd(v, ind(A, (-c[0], -c[1])))
            if r and is_stab_mult(r):
                return [ind(A, c), r]
    return None


def three_term_flat_lines(S, FL):
    """1_S = 1_P + sum of 2-point lines, P a 2-flat inside S, if |S \\ P| = 4; else None."""
    S = frozenset(S)
    for P in FL:
        if len(P) == 4 and P <= S and len(S - P) == 4:
            R = sorted(S - P)
            return [ind(P), ind(R[:2]), ind(R[2:])]
    return None
