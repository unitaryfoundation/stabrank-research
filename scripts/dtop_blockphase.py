"""The block-phase family of stabilizer states: products over a set partition of [m], with CZ-type couplings
between blocks and optional global parity restriction.  Strictly contains the 2-block symmetric-product
dictionary of round 5 and adds entangled (coupled) states.

For a partition [m] = B_1 u ... u B_t put n_p(x) = |x_{B_p}|.  A member is
    i^{phi(x)} 1_{supp},   phi = sum_p alpha_p n_p + 2 sum_p gamma_p C(n_p,2) + 2 sum_{p<q} beta_pq n_p n_q,
    supp = {x : x_{B_p} in A_p for all p} (n {|x| = c mod 2}),   A_p in {full, even, odd, {0}, {1^{B_p}}},
with alpha_p in Z_4, gamma_p, beta_pq in {0,1}.  Each n_p is linear and each C(n_p,2), n_p n_q is a quadratic
form in x, so phi is in RM(1) + 2 RM(2) and every member IS a stabilizer state (verified by dicke_common.
is_stabilizer on a random sample).  Streaming: yields (V, params) chunks.
"""
import itertools
import numpy as np

I4 = np.array([1, 1j, -1, -1j])


def blocks_of(m, tmax=2):
    """Set partitions of [m] into at most tmax blocks, as tuples of tuples (canonical: sorted by min)."""
    qs = list(range(m))
    out = [((tuple(qs),))[0:1]]
    out = [(tuple(qs),)]
    if tmax >= 2:
        for r in range(1, m // 2 + 1):
            for B in itertools.combinations(qs[1:], r - 1):
                B1 = (qs[0],) + B
                B2 = tuple(q for q in qs if q not in B1)
                if len(B2) == 0:
                    continue
                out.append((B1, B2))
        for r in range(1, m):                      # blocks not containing qubit 0 as first block
            pass
    if tmax >= 3:
        seen = set()
        for r1 in range(1, m - 1):
            for B1 in itertools.combinations(qs[1:], r1 - 1):
                A = (qs[0],) + B1
                rest = [q for q in qs if q not in A]
                for r2 in range(1, len(rest)):
                    for B2 in itertools.combinations(rest, r2):
                        B3 = tuple(q for q in rest if q not in B2)
                        key = tuple(sorted([A, B2, B3]))
                        if key in seen:
                            continue
                        seen.add(key)
                        out.append((A, B2, B3))
    return out


def block_counts(m, part):
    x = np.arange(1 << m)
    return [sum(((x >> q) & 1) for q in B).astype(np.int64) for B in part]


def supports(m, part, ns):
    """Yield (mask, label) for the allowed supports of this partition."""
    D = 1 << m
    opts = []
    for p, B in enumerate(part):
        n = ns[p]
        loc = [(np.ones(D, bool), "F"), (n % 2 == 0, "e"), (n % 2 == 1, "o"),
               (n == 0, "0"), (n == len(B), "1")]
        opts.append(loc)
    tot = ns[0].copy()
    for n in ns[1:]:
        tot = tot + n
    for combo in itertools.product(*opts):
        msk = combo[0][0]
        for c in combo[1:]:
            msk = msk & c[0]
        lab = "".join(c[1] for c in combo)
        if msk.sum() == 0:
            continue
        yield msk, lab
        if all(c[1] == "F" for c in combo) and len(part) > 1:
            yield msk & (tot % 2 == 0), lab + "E"
            yield msk & (tot % 2 == 1), lab + "O"


def iter_family(m, tmax=2, chunk=8192):
    D = 1 << m
    rows, pars = [], []
    for part in blocks_of(m, tmax):
        ns = block_counts(m, part)
        t = len(part)
        quad = [(n * (n - 1) // 2) % 2 for n in ns]
        cross = [(ns[p] * ns[q]) % 2 for p in range(t) for q in range(p + 1, t)]
        for msk, lab in supports(m, part, ns):
            idx = np.flatnonzero(msk)
            for alpha in itertools.product(range(4), repeat=t):
                for gam in itertools.product(range(2), repeat=t):
                    for bet in itertools.product(range(2), repeat=len(cross)):
                        ph = np.zeros(D, np.int64)
                        for p in range(t):
                            ph += alpha[p] * ns[p] + 2 * gam[p] * quad[p]
                        for c, b in zip(cross, bet):
                            ph += 2 * b * c
                        v = np.zeros(D, np.complex128)
                        v[idx] = I4[ph[idx] % 4]
                        rows.append(v / np.sqrt(len(idx)))
                        pars.append((part, lab, alpha, gam, bet))
                        if len(rows) == chunk:
                            yield np.stack(rows), pars
                            rows, pars = [], []
    if rows:
        yield np.stack(rows), pars
