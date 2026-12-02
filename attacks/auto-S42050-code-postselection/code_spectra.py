"""Which single-qubit power states P_lambda^{(x) l} arise from T^{(x) m} by postselection on a stabilizer code?

usage: code_spectra.py m k        (k = m - l generators)

By the normal form of README.md#01-normal-form, m_l(lambda) <= m iff for some stabilizer group S with k = m - l independent
signed generators, the decoded state of psi = Pi_S T^{(x) m} is Clifford-equivalent to P_lambda^{(x) l}. The squared
Pauli spectrum is a Clifford invariant; the squared Pauli expectations of psi over all 4^m Paulis are 2^k copies of the
logical spectrum plus zeros. We test whether the logical spectrum equals that of a product {1,a,b,c}^{(x) l}
(a,b,c = squared Bloch components) and report every (a,b,c) found.

Symmetry: T^{(x) m} is invariant up to phase under qubit permutations and under K = (X+Y)/sqrt2 on any qubit
(X <-> Y, Z -> -Z). So a generator column (the k Paulis on one qubit) can be taken up to X <-> Y, and the columns up to
order; all 2^k sign patterns are enumerated.
"""
import sys
import itertools
import numpy as np

m, k = int(sys.argv[1]), int(sys.argv[2])
l = m - k
N = 2 ** m
w8 = np.exp(1j * np.pi / 4)
T1 = np.array([1, w8]) / np.sqrt(2)
Tm = T1
for _ in range(m - 1):
    Tm = np.kron(Tm, T1)                         # index x, qubit 0 = most significant bit
P1 = {"I": (0, 0), "X": (1, 0), "Y": (1, 1), "Z": (0, 1)}
# column class representatives up to X <-> Y on that qubit (a column is a k-tuple of single-qubit Paulis)
cols = []
for c in itertools.product("IXYZ", repeat=k):
    swapped = tuple({"X": "Y", "Y": "X"}.get(p, p) for p in c)
    if min(c, swapped) == c:
        cols.append(c)
xs = np.arange(N)
pc = np.array([bin(v).count("1") for v in range(N)])


def pauli_bits(word):                            # word = string over IXYZ of length m
    a = b = 0
    for p in word:
        xa, zb = P1[p]
        a, b = 2 * a + xa, 2 * b + zb
    return a, b


def apply(a, b, v):                              # Hermitian Pauli i^{|a&b|} X^a Z^b
    out = np.empty_like(v)
    out[xs ^ a] = (1j ** pc[a & b]) * (1 - 2 * (pc[xs & b] % 2)) * v
    return out


def wht(M):                                      # Walsh-Hadamard along axis 1
    M = M.copy()
    h = 1
    while h < N:
        M = M.reshape(M.shape[0], -1, 2, h)
        M = np.concatenate([M[:, :, 0, :] + M[:, :, 1, :], M[:, :, 0, :] - M[:, :, 1, :]], axis=2)
        M = M.reshape(M.shape[0], N)
        h *= 2
    return M


def nonzero_spectrum(psi):
    F = np.conj(psi[xs[None, :] ^ xs[:, None]]) * psi[None, :]   # row a: conj(psi(x^a)) psi(x)
    E = np.abs(wht(F)) ** 2 / np.vdot(psi, psi).real ** 2
    v = np.sort(E[E > 1e-9])
    return v


def product_spectrum(r):
    prod = np.array([1.0])
    for _ in range(l):
        prod = np.outer(prod, np.concatenate([[1.0], r])).ravel()
    return np.sort(prod)


KNOWN = {"stab": np.array([0.0, 0.0, 1.0]), "T-type": np.array([0.0, 0.5, 0.5])}
KNOWN_SPEC = {name: product_spectrum(r) for name, r in KNOWN.items()}
min_rejected = [np.inf]                          # smallest residual among rejected codes (the gap)


def product_match(logical):
    """logical: sorted nonzero logical spectrum (length <= 4^l).

    Returns None (not a product) or (class name, (a,b,c)). Residuals compare the FULL sorted spectra of length 4^l,
    zeros included; sorting is 1-Lipschitz in the sup norm and a product spectrum is l-Lipschitz in (a,b,c), so a true
    product whose (a,b,c) is recovered to within 1e-4 has residual below l*1e-4 < 1e-2 (the candidate threshold).
    Candidates are then confirmed exactly against the known classes (residual < 1e-9) or reported as NEW."""
    s1, s2, s3 = logical.sum(), (logical ** 2).sum(), (logical ** 3).sum()
    if abs(s1 - 2 ** l) > 1e-6 or len(logical) > 4 ** l:
        raise ValueError(f"logical spectrum sums to {s1} with {len(logical)} entries, expected {2 ** l}")
    full = np.sort(np.concatenate([np.zeros(4 ** l - len(logical)), logical]))
    for name, spec in KNOWN_SPEC.items():        # exact confirmation of the known classes
        if np.max(np.abs(spec - full)) < 1e-9:
            return name, tuple(float(x) for x in KNOWN[name])
    if l == 1:                                   # the spectrum is {1,a,b,c} itself
        return "NEW", tuple(float(x) for x in np.round(full[:3], 6))
    p2, p3 = s2 ** (1 / l) - 1, s3 ** (1 / l) - 1
    e2 = (1 - p2) / 2
    e3 = (p3 - p2 + e2) / 3
    r = np.roots([1, -1, e2, -e3])
    if np.max(np.abs(r.imag)) > 1e-3:
        min_rejected[0] = min(min_rejected[0], 1.0)   # far from any real (a,b,c)
        return None
    r = np.clip(np.sort(r.real), 0, 1)
    res = np.max(np.abs(product_spectrum(r) - full))
    if res >= 1e-2:
        min_rejected[0] = min(min_rejected[0], res)
        return None
    # candidate: a true product contains a, b, c themselves in its spectrum (one factor a, the others 1) and
    # a + b + c = 1, so search all such triples of spectrum values exactly (no root finding)
    vals = np.unique(np.round(full, 12))
    for i, x in enumerate(vals):
        for j in range(i, len(vals)):
            z = 1 - x - vals[j]
            if z < vals[j] - 1e-12:
                break
            if np.min(np.abs(vals - z)) < 1e-9:
                trip = np.array([x, vals[j], z])
                if np.max(np.abs(product_spectrum(trip) - full)) < 1e-9:
                    return "NEW", tuple(float(t) for t in np.round(trip, 6))
    return f"NEAR(res={res:.1e}, no exact triple)", tuple(float(x) for x in np.round(r, 6))


def commute(c1, c2):
    return sum(1 for p, q in zip(c1, c2) if p != "I" and q != "I" and p != q) % 2 == 0


found, ncodes, nzero = {}, 0, 0
for multiset in itertools.combinations_with_replacement(cols, m):
    gens = ["".join(col[i] for col in multiset) for i in range(k)]
    if any(not commute(gens[i], gens[j]) for i in range(k) for j in range(i)):
        continue
    bits = [pauli_bits(g) for g in gens]
    vecs = np.array([[(a >> t) & 1 for t in range(m)] + [(b >> t) & 1 for t in range(m)] for a, b in bits]) % 2
    rank, M = 0, vecs.copy()                     # rank over F2
    for col in range(2 * m):
        piv = [r for r in range(rank, k) if M[r, col]]
        if piv:
            M[[rank, piv[0]]] = M[[piv[0], rank]]
            for r in range(k):
                if r != rank and M[r, col]:
                    M[r] ^= M[rank]
            rank += 1
    if rank < k:
        continue
    for signs in itertools.product((1, -1), repeat=k):
        psi = Tm.copy()
        for (a, b), s in zip(bits, signs):
            psi = (psi + s * apply(a, b, psi)) / 2
        ncodes += 1
        if np.vdot(psi, psi).real < 1e-12:
            nzero += 1
            continue
        logical = nonzero_spectrum(psi)[:: 2 ** k]
        match = product_match(logical)
        if match is not None:
            found.setdefault(match, []).append((gens, signs))
print(f"m={m} k={k} l={l}: {ncodes} signed generator arrays (up to symmetry), {nzero} annihilate T^m")
if l >= 2:
    print(f"  smallest full-spectrum residual among rejected arrays: {min_rejected[0]:.3e} (candidate threshold 1e-2)")
for cls, abc in sorted(found, key=lambda t: t[1]):
    a, b, c = abc
    lam = (np.sqrt(a) + 1j * np.sqrt(b)) / (1 + np.sqrt(c))
    gens, signs = found[(cls, abc)][0]
    print(f"  {cls:6s} (a,b,c)={abc}  e.g. lambda={lam:.6f}  arrays={len(found[(cls, abc)])}  witness {gens} {signs}")
