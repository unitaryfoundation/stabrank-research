"""Explicit decompositions of top Dicke layers, verified as exact vector identities with
every term checked to be a stabilizer state (dicke_common.is_stabilizer).

Building blocks (all n): sieve_c = 1_{|x| = c mod 4} = (1/2)(1_{par c} + eps_c (-1)^{e_2} 1_{par c}),
rank 2; W_n = sum of ceil(n/2) Bell-pair terms; delta_0, delta_1.
usage: uv run --with numpy python scripts/dtop_constructions.py [nmax]
"""
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from dicke_common import is_stabilizer
from dtop_common import weights, log


def sieve_terms(n, c):
    w = weights(n)
    par = (w % 2 == c % 2).astype(np.complex128)
    e2 = ((w * (w - 1) // 2) % 2)
    sgn = (-1.0) ** e2
    # on parity c: e2 = 0 iff |x| = 0 (even) / 1 (odd) mod 4
    eps = 1.0 if c in (0, 1) else -1.0
    return [0.5 * par, 0.5 * eps * sgn * par]


def w_terms(n, flip=False):
    """W_n = sum over pairs (2j-1,2j) of (|01>+|10>) (x) |0..0>, last qubit alone if n odd."""
    w = weights(n)
    terms = []
    x = np.arange(2 ** n)
    for j in range(0, n, 2):
        if j + 1 < n:
            bit_a = (x >> (n - 1 - j)) & 1
            bit_b = (x >> (n - 2 - j)) & 1
            rest = w - bit_a - bit_b
            t = ((bit_a + bit_b == 1) & (rest == 0)).astype(np.complex128)
        else:
            t = ((x == 1 << (n - 1 - j))).astype(np.complex128)
        terms.append(t)
    if flip:
        terms = [t[::-1] for t in terms]  # X^{(x) n}: x -> complement
    return terms


def w_pair_ghz_terms(n):
    """1_{|x| in {1, n-1}} = sum over pairs (2j-1,2j) of (|01>+|10>) (x) GHZ(rest), n even: n/2 terms."""
    x = np.arange(2 ** n)
    w = weights(n)
    terms = []
    for j in range(0, n, 2):
        bit_a = (x >> (n - 1 - j)) & 1
        bit_b = (x >> (n - 2 - j)) & 1
        rest = w - bit_a - bit_b
        terms.append(((bit_a + bit_b == 1) & ((rest == 0) | (rest == n - 2))).astype(np.complex128))
    return terms


def layer_terms(n, k):
    """Best explicit decomposition of D^n_k via sieve minus tails (recursive on the tails)."""
    w = weights(n)
    if k == 0:
        return [(w == 0).astype(np.complex128)]
    if k == n:
        return [(w == n).astype(np.complex128)]
    if k == 1:
        return w_terms(n)
    if k == n - 1:
        return w_terms(n, flip=True)
    terms = sieve_terms(n, k % 4)
    tails = [kk for kk in range(k % 4, n + 1, 4) if kk != k]
    if n % 2 == 0 and sorted(tails) == [0, n]:
        return terms + [-((w == 0) | (w == n)).astype(np.complex128)]      # GHZ
    if n % 2 == 0 and sorted(tails) == [1, n - 1]:
        return terms + [-t for t in w_pair_ghz_terms(n)]                    # Bell (x) GHZ
    for kk in tails:
        if True:
            assert kk in (0, 1, n - 1, n), f"tail D^{n}_{kk} not cheap; no explicit construction here"
            terms += [-t for t in layer_terms(n, kk)]
    return terms


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    fh = open("attacks/round5-Dtop/logs/constructions.log", "a")
    for n in range(4, nmax + 1, 2):
        k = n // 2
        terms = layer_terms(n, k)
        # only layers 0,1,n-1,n as tails are cheap; the recursion above uses layer_terms for all tails
        v = sum(terms)
        target = (weights(n) == k).astype(np.complex128)
        res = np.linalg.norm(v - target)
        ok = all(is_stabilizer(t, n) for t in terms)
        log(f"D^{n}_{k}: {len(terms)} terms, residual {res:.1e}, all stabilizer: {ok}", fh)


if __name__ == "__main__":
    main()
