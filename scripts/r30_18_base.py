"""r30_18_base.py -- complete lists of optimal decompositions of a target t on n <= 4 qubits.

Double-quotient enumerator of route 41 (r29_41_rank3.run, refereed in S1429), complete for
rank <= 3, with the symmetry group taken as the AGL(n,2)-stabilizer of t (r29_41_rank3 uses
all coordinate permutations, valid only for symmetric t).  Every candidate is re-solved exactly
(r29_41_exact.solve) and kept only with all coefficients nonzero.  chi <= 3 on <= 4 qubits
(S0589); the function raises if no decomposition with <= 3 terms is found.
"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r29_41_stab import stab_states                     # noqa: E402
from r29_41_rank3 import keys_of, canon                 # noqa: E402
from r29_41_exact import solve                          # noqa: E402
from r30_18_lib import stabilizer_group, normalise, check   # noqa: E402

_ST = {}


def states(n):
    if n not in _ST:
        S = stab_states(n)
        _ST[n] = (S, {k: i for i, k in enumerate(keys_of(S))})
    return _ST[n]


def state_maps(n, perms):
    S, idx = states(n)
    maps = []
    for p in perms:
        P = np.zeros_like(S)
        P[:, p] = S
        first = P[np.arange(len(P)), np.argmax(P != 0, axis=1)]
        maps.append(np.array([idx[k] for k in keys_of(P / first[:, None])]))
    return maps


def from_fr(sts, coeffs):
    from math import lcm
    D = 1
    for a, b in coeffs:
        D = lcm(D, a.denominator, b.denominator)
    Dc = [complex(int(a * D), int(b * D)) for a, b in coeffs]
    s2, c2 = normalise(list(sts), Dc)
    return (s2, c2, D)


def base_list(t, n, verbose=False):
    """(chi, complete list of optimal decompositions) for t on n <= 4 qubits."""
    S, idx = states(n)
    tn = t / t[int(np.argmax(np.abs(t) > 0.5))]
    k = keys_of(tn[None, :])[0]
    if k in idx:
        return 1, [([S[idx[k]]], [complex(t[int(np.argmax(np.abs(t) > 0.5))])], 1)]
    perms = stabilizer_group(t, n)
    maps = state_maps(n, perms)
    seen, reps = np.zeros(len(S), bool), []
    for a in range(len(S)):
        if not seen[a]:
            reps.append(a)
            for mp in maps:
                seen[mp[a]] = True
    rng = np.random.default_rng(1)
    hv = rng.integers(-2**62, 2**62, size=2 * (1 << n) + 1, dtype=np.int64)
    found2, found3 = set(), set()
    for a in reps:
        s1 = S[a]
        pq = next(((p, q) for p in range(1 << n) for q in range(p + 1, 1 << n)
                   if abs(s1[p] * t[q] - s1[q] * t[p]) > 0.5), None)
        if pq is None:
            continue
        p, q = pq
        d = s1[p] * t[q] - s1[q] * t[p]
        A = S[:, p] * t[q] - S[:, q] * t[p]
        B = s1[p] * S[:, q] - s1[q] * S[:, p]
        R = d * S - A[:, None] * s1[None, :] - B[:, None] * t[None, :]
        M, nz = canon(R)
        for b in np.nonzero(~nz)[0]:
            if b != a:
                found2.add(tuple(sorted((a, int(b)))))
        h = M @ hv
        live = np.nonzero(nz)[0]
        order = live[np.argsort(h[live], kind="stable")]
        hs = h[order]
        for grp in np.split(order, np.nonzero(np.diff(hs))[0] + 1):
            for i in range(len(grp)):
                for j in range(i + 1, len(grp)):
                    b, c = int(grp[i]), int(grp[j])
                    if a not in (b, c) and np.array_equal(M[b], M[c]):
                        found3.add(tuple(sorted((a, b, c))))
    for r, found in ((2, found2), (3, found3)):
        full = set()
        for Dd in found:
            for mp in maps:
                full.add(tuple(sorted(int(mp[i]) for i in Dd)))
        good = []
        for Dd in sorted(full):
            c = solve([S[i] for i in Dd], t)
            if c is not None and all(z[0] != 0 or z[1] != 0 for z in c):
                dec = from_fr([S[i] for i in Dd], c)
                assert check(dec, t)
                good.append(dec)
        if verbose:
            print("  |Stab|=%d reps=%d rank-%d decs=%d" % (len(perms), len(reps), r, len(good)))
        if good:
            return r, good
    raise AssertionError("no decomposition with <= 3 terms (contradicts S0589)")
