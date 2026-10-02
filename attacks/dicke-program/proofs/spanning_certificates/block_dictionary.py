"""Private block-symmetric stabilizer dictionary; numerical search is not proof."""
from itertools import product
import numpy as np


def weight_rows(profile):
    return list(product(*(range(b + 1) for b in profile)))


def values_on_weights(profile, term, rows=None):
    rows = weight_rows(profile) if rows is None else rows
    out = []
    for w in rows:
        modes = term.get('modes', ['free'] * len(profile))
        if any(mode == 'tied' and w[j] not in (0, profile[j])
               for j, mode in enumerate(modes)):
            out.append(0)
            continue
        z = [w[j] if mode == 'free' else w[j] // profile[j]
             for j, mode in enumerate(modes)]
        allowed = all(f == -1 or w[j] == f * profile[j]
                      for j, f in enumerate(term['freeze']))
        allowed &= all(sum(z[j] for j in range(len(profile))
                           if mask >> j & 1) % 2 == rhs
                       for mask, rhs in term['parity_equations'])
        if not allowed:
            out.append(0)
            continue
        exponent = sum(a * z + 2 * c * (z * (z - 1) // 2)
                       for a, c, z in zip(term['linear'], term['quadratic'], z))
        exponent += sum(2 * e * z[j] * z[k] for j, k, e in term['cross'])
        out.append((1, 1j, -1, -1j)[exponent % 4])
    return np.array(out, dtype=complex)


def dictionary(profile):
    """All stated phases, block freezes, and affine block-parity conditions.

    This is a search dictionary, not a claim that every invariant stabilizer
    is included. Terms are intrinsically stabilizer states, and the independent
    verifier also checks their expanded affine support and quadratic phase.
    """
    t = len(profile)
    if t != 2:
        raise ValueError('initial exhaustive dictionary supports two blocks')
    # All nonempty affine subsets of F_2^2, represented by equations.
    constraints = [[]]
    constraints += [[[mask, rhs]] for mask in range(1, 4) for rhs in (0, 1)]
    constraints += [[[1, x], [2, y]] for x, y in product((0, 1), repeat=2)]
    rows = weight_rows(profile)
    seen, terms, vectors = set(), [], []
    for modes in product(('free', 'tied'), repeat=t):
        for eq in constraints:
            for linear in product(range(4), repeat=t):
                for quad in product((0, 1), repeat=t):
                    for cross in (0, 1):
                        term = dict(freeze=[-1] * t, modes=list(modes), parity_equations=eq,
                                    linear=list(linear), quadratic=list(quad),
                                    cross=[[0, 1, cross]])
                        v = values_on_weights(profile, term, rows)
                        nz = np.flatnonzero(v)
                        if not len(nz):
                            continue
                        canonical = v / v[nz[0]]
                        key = tuple((int(z.real), int(z.imag)) for z in canonical)
                        if key in seen:
                            continue
                        seen.add(key)
                        # Keep the original phase: the certificate solves for it.
                        terms.append(term)
                        vectors.append(v)
    return np.array(vectors).T, terms, rows
