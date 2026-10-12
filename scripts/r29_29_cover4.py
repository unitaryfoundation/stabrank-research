"""Round 29 route 29: full 2- and 3-covers of the base target of the (7,2) slice design
once every term is supported on even weight (S0316).  Base face x_1=x_2=x_3=0: the slice of a
term lies in E_4 (even strings of F_2^4) = F_2^3 (drop x_7), target D^4_2|E_4 = 1_{|y| in {1,2}}.
Exact arithmetic mod p = 65537 with i -> sqrt(-1): every rank decision is a vanishing test of
minors of size <= 4 of matrices with entries in {0, +-1, +-i}; such a minor d has N(d) <= 24^2
< p, and a Gaussian integer a + bi with a + b*sqrt(-1) = 0 mod p has p | a^2 + b^2, so the
decisions are exact.
usage: python r29_29_cover4.py
"""
import itertools
import numpy as np
from r29_29_lib import flats, states_on_flat, popc

P = 65537
I = pow(3, (P - 1) // 4, P)
assert I * I % P == P - 1
M = 3
UNIT = [1, I, P - 1, P - I]


def all_states():
    out = []
    for fm, a0, bas in flats(M):
        for q in states_on_flat(a0, bas):
            v = [0] * (1 << M)
            for p, e in q.items():
                v[p] = UNIT[e]
            out.append(v)
    return np.array(out, dtype=np.int64)


def rank_mod(rows):
    A = [list(map(int, r)) for r in rows]
    rk, col, n = 0, 0, len(A[0])
    for col in range(n):
        piv = next((r for r in range(rk, len(A)) if A[r][col] % P), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][col], P - 2, P)
        A[rk] = [x * inv % P for x in A[rk]]
        for r in range(len(A)):
            if r != rk and A[r][col] % P:
                f = A[r][col]
                A[r] = [(x - f * y) % P for x, y in zip(A[r], A[rk])]
        rk += 1
    return rk


def main():
    S = all_states()
    T = np.array([1 if popc(y) in (1, 2) else 0 for y in range(1 << M)], dtype=np.int64)
    n = len(S)
    print(f"states {n}", flush=True)
    two = []
    for a, b in itertools.combinations(range(n), 2):
        if rank_mod([S[a], S[b]]) == 2 and rank_mod([S[a], S[b], T]) == 2:
            # both coefficients nonzero: T not parallel to either state
            if rank_mod([S[a], T]) == 2 and rank_mod([S[b], T]) == 2:
                two.append((a, b))
    print(f"full 2-covers: {len(two)}", flush=True)
    span2T = {}
    three = 0
    for a, b in itertools.combinations(range(n), 2):
        if rank_mod([S[a], S[b], T]) < 3:
            continue
        Nr = annihilator([S[a], S[b], T])
        Z = (Nr @ S.T) % P
        for c in np.nonzero(~Z.any(axis=0))[0]:
            if c <= b:
                continue
            if rank_mod([S[a], S[c], T]) == 3 and rank_mod([S[b], S[c], T]) == 3:
                three += 1
    print(f"independent full 3-covers: {three}", flush=True)


def annihilator(rows):
    """Rows spanning {y : y . v = 0 for every v in rows} (mod P), as an int64 array."""
    A = [list(map(int, r)) for r in rows]
    n = len(A[0])
    piv, rk = [], 0
    for col in range(n):
        p = next((r for r in range(rk, len(A)) if A[r][col] % P), None)
        if p is None:
            continue
        A[rk], A[p] = A[p], A[rk]
        inv = pow(A[rk][col], P - 2, P)
        A[rk] = [x * inv % P for x in A[rk]]
        for r in range(len(A)):
            if r != rk and A[r][col] % P:
                f = A[r][col]
                A[r] = [(x - f * y) % P for x, y in zip(A[r], A[rk])]
        piv.append(col)
        rk += 1
    out = []
    for f in [c for c in range(n) if c not in piv]:
        y = [0] * n
        y[f] = 1
        for r, c in enumerate(piv):
            y[c] = (-A[r][f]) % P
        out.append(y)
    return np.array(out, dtype=np.int64)


if __name__ == "__main__":
    main()
