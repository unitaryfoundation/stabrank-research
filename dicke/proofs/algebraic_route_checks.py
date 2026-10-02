"""Numerical sanity checks for proofs/algebraic_route.tex.

Everything here is data or a sanity check; nothing is a proof. Run with
the stabrank .venv (numpy). Sections:

  1. enumerate all n-qubit stabilizer states (n = 3, 4), dedup up to scalar;
  2. dual certificates: for a tuple T of stabilizer states, do the stabilizer
     states orthogonal to T span the orthogonal complement of T, and does a
     stabilizer certificate exist for delta_{n,2} whenever it is not in
     span(T)?  (all singles at n = 3, 4; all pairs at n = 3; sampled pairs
     at n = 4);
  3. Gowers U^2 and U^3 norms of the layer indicators and of stabilizer
     states, against the closed forms in the note;
  4. Fourier support of delta_{n,k} (Krawtchouk zeros);
  5. non-orthogonality fraction of a fixed vector against all stabilizer
     states (the 2-design lower bound 1/2);
  6. the F_2 flat rank rho_2 of the layer indicator at n = 4, 5.
"""
import itertools
import sys
import time

import numpy as np

rng = np.random.default_rng(20260930)


def rref_subspaces(n, d):
    """All d-dimensional linear subspaces of F_2^n as lists of basis vectors
    (row-reduced echelon form over the pivot columns)."""
    for pivots in itertools.combinations(range(n), d):
        free = [[c for c in range(p + 1, n) if c not in pivots] for p in pivots]
        nfree = sum(len(f) for f in free)
        for bits in itertools.product((0, 1), repeat=nfree):
            rows = []
            t = 0
            for i, p in enumerate(pivots):
                v = 1 << p
                for c in free[i]:
                    if bits[t]:
                        v |= 1 << c
                    t += 1
                rows.append(v)
            yield rows


def span(rows):
    s = [0]
    for v in rows:
        s = s + [x ^ v for x in s]
    return s


def stabilizer_states(n):
    """All stabilizer states on n qubits as vectors in C^{2^n}, entries in
    {0, +-1, +-i}, first nonzero entry 1; deduplicated."""
    seen = {}
    for d in range(n + 1):
        for rows in rref_subspaces(n, d):
            V = span(rows)
            Vset = set(V)
            cosets = []
            covered = set()
            for x0 in range(1 << n):
                if x0 in covered:
                    continue
                cosets.append(x0)
                covered |= {x0 ^ v for v in V}
            # points of the coset in coordinates y in F_2^d
            ys = list(itertools.product((0, 1), repeat=d))
            for x0 in cosets:
                pts = []
                for y in ys:
                    x = x0
                    for j in range(d):
                        if y[j]:
                            x ^= rows[j]
                    pts.append(x)
                for qbits in itertools.product((0, 1), repeat=d * (d - 1) // 2):
                    for l in itertools.product(range(4), repeat=d):
                        vec = np.zeros(1 << n, dtype=complex)
                        for y, x in zip(ys, pts):
                            r = sum(l[j] * y[j] for j in range(d))
                            t = 0
                            for a in range(d):
                                for b in range(a + 1, d):
                                    if qbits[t] and y[a] and y[b]:
                                        r += 2
                                    t += 1
                            vec[x] = 1j ** (r % 4)
                        nz = np.flatnonzero(vec)
                        vec = vec / vec[nz[0]]
                        key = tuple(np.round(vec.real).astype(int)) + tuple(
                            np.round(vec.imag).astype(int))
                        if key not in seen:
                            seen[key] = (vec, d)
    vecs = np.array([v for v, _ in seen.values()])
    dims = np.array([d for _, d in seen.values()])
    return vecs, dims


def layer(n, k):
    v = np.zeros(1 << n, dtype=complex)
    for x in range(1 << n):
        if bin(x).count("1") == k:
            v[x] = 1
    return v


def rank_of(M, tol=1e-8):
    if M.shape[0] == 0:
        return 0
    return int(np.linalg.matrix_rank(M, tol=tol))


def dual_certificate_tests(n, S, dims):
    N = 1 << n
    delta = layer(n, 2)
    Sc = S.conj()
    G = None
    if S.shape[0] <= 2000:
        G = S.conj() @ S.T  # G[i,j] = <s_i, s_j>
    ov_delta = Sc @ delta  # <s_i, delta>
    print(f"n={n}: {S.shape[0]} stabilizer states")
    # singles
    fail_span = 0
    fail_cert = 0
    checked = 0
    for i in range(S.shape[0]):
        if G is not None:
            mask = np.abs(G[i]) < 1e-9
        else:
            mask = np.abs(Sc @ S[i]) < 1e-9
        Q = S[mask]
        rk = rank_of(Q.conj().T @ Q)
        if rk != N - 1:
            fail_span += 1
        # certificate for delta: some tau perp s_i with <tau,delta> != 0
        # (delta is never a multiple of a single stabilizer state for n>=3)
        if not np.any(np.abs(ov_delta[mask]) > 1e-9):
            fail_cert += 1
        checked += 1
    print(f"  singles: {checked} checked, span failures {fail_span}, "
          f"certificate failures {fail_cert}")
    # pairs
    if G is not None:
        pairs = itertools.combinations(range(S.shape[0]), 2)
        total = S.shape[0] * (S.shape[0] - 1) // 2
    else:
        total = 20000
        pairs = ((int(a), int(b)) for a, b in
                 rng.integers(0, S.shape[0], size=(total, 2)) )
    fail_span = fail_cert = checked = notinspan = 0
    t0 = time.time()
    for (i, j) in pairs:
        if i == j:
            continue
        if G is not None:
            mask = (np.abs(G[i]) < 1e-9) & (np.abs(G[j]) < 1e-9)
            gij = G[i, j]
        else:
            oi = Sc @ S[i]
            oj = Sc @ S[j]
            mask = (np.abs(oi) < 1e-9) & (np.abs(oj) < 1e-9)
            gij = oi[j]
        # dimension of span(s_i, s_j)
        dimT = 1 if abs(abs(gij) ** 2 - (S[i].conj() @ S[i]).real *
                        (S[j].conj() @ S[j]).real) < 1e-9 else 2
        Q = S[mask]
        rk = rank_of(Q.conj().T @ Q)
        if rk != N - dimT:
            fail_span += 1
        # is delta in span(s_i, s_j)?
        A = np.stack([S[i], S[j]], axis=1)
        coef, res, _, _ = np.linalg.lstsq(A, delta, rcond=None)
        inspan = np.linalg.norm(A @ coef - delta) < 1e-8
        if not inspan:
            notinspan += 1
            if not np.any(np.abs(ov_delta[mask]) > 1e-9):
                fail_cert += 1
        checked += 1
    print(f"  pairs: {checked} checked ({'all' if G is not None else 'sampled'}), "
          f"span failures {fail_span}, delta not in span for {notinspan}, "
          f"certificate failures {fail_cert}  [{time.time()-t0:.1f}s]")


def gowers_u2(f):
    n = int(np.log2(f.size))
    # Walsh-Hadamard transform
    F = f.astype(complex).copy()
    h = 1
    while h < F.size:
        F = F.reshape(-1, 2, h)
        a, b = F[:, 0, :].copy(), F[:, 1, :].copy()
        F[:, 0, :] = a + b
        F[:, 1, :] = a - b
        F = F.reshape(-1)
        h *= 2
    F = F / f.size
    return float(np.sum(np.abs(F) ** 4))  # ||f||_{U2}^4


def gowers_u3(f):
    N = f.size
    tot = 0.0
    idx = np.arange(N)
    for h in range(N):
        g = f[idx ^ h] * f.conj()
        tot += gowers_u2(g)
    return tot / N  # ||f||_{U3}^8


def gowers_section():
    print("Gowers norms (unnormalized indicators, expectation-normalized norms)")
    for n in range(3, 9):
        d1 = layer(n, 1)
        d2 = layer(n, 2)
        u2_1 = gowers_u2(d1)
        u3_1 = gowers_u3(d1)
        u2_2 = gowers_u2(d2)
        u3_2 = gowers_u3(d2)
        print(f"  n={n}: 2^(3n)*U2(d1)^4={u2_1*2**(3*n):.6f} (formula 3n^2-2n={3*n*n-2*n}), "
              f"2^(4n)*U3(d1)^8={u3_1*2**(4*n):.6f} (formula n(7n-6)={n*(7*n-6)}), "
              f"2^(4n)*U3(d2)^8={u3_2*2**(4*n):.6f}, 2^(3n)*U2(d2)^4={u2_2*2**(3*n):.6f}")


def fourier_support_section():
    print("Fourier support of delta_{n,k}")
    for n in range(3, 13):
        row = []
        for k in range(1, 4):
            # Krawtchouk K_k(j) = sum_i (-1)^i C(j,i) C(n-j,k-i)
            from math import comb
            zeros = 0
            for j in range(n + 1):
                K = sum((-1) ** i * comb(j, i) * comb(n - j, k - i)
                        for i in range(k + 1))
                if K == 0:
                    zeros += comb(n, j)
            row.append(f"k={k}: missing {zeros} of {1<<n}")
        print(f"  n={n}: " + "; ".join(row))


def design_section(n, S):
    print(f"non-orthogonality fractions at n={n}")
    Sc = S.conj()
    for trial in range(3):
        tau = rng.normal(size=1 << n) + 1j * rng.normal(size=1 << n)
        frac = np.mean(np.abs(Sc @ tau) > 1e-9)
        print(f"  random tau: fraction of stabilizer states not orthogonal = {frac:.4f}")
    # stabilizer tau: distribution of the fraction
    fr = []
    for i in rng.integers(0, S.shape[0], size=200):
        fr.append(np.mean(np.abs(Sc @ S[i]) > 1e-9))
    print(f"  stabilizer tau (200 samples): min {min(fr):.4f}, mean {np.mean(fr):.4f}, max {max(fr):.4f}")
    d = layer(n, 2)
    print(f"  delta_(n,2): fraction {np.mean(np.abs(Sc @ d) > 1e-9):.4f}")
    p = np.zeros(1 << n, dtype=complex); p[3] = 1
    print(f"  point mass of weight 2: fraction {np.mean(np.abs(Sc @ p) > 1e-9):.4f}")


def flats_as_ints(n):
    out = set()
    for d in range(n + 1):
        for rows in rref_subspaces(n, d):
            V = span(rows)
            covered = set()
            for x0 in range(1 << n):
                if x0 in covered:
                    continue
                pts = [x0 ^ v for v in V]
                covered |= set(pts)
                m = 0
                for x in pts:
                    m |= 1 << x
                out.add(m)
    return sorted(out)


def rho2_section():
    print("F_2 flat rank of the layer indicator 1[|x|=2]")
    for n in (3, 4, 5):
        flats = flats_as_ints(n)
        tgt = 0
        for x in range(1 << n):
            if bin(x).count("1") == 2:
                tgt |= 1 << x
        fset = set(flats)
        if tgt in fset:
            print(f"  n={n}: rho_2 = 1"); continue
        pairs = {}
        for a, b in itertools.combinations(flats, 2):
            pairs.setdefault(a ^ b, (a, b))
        if tgt in pairs:
            print(f"  n={n}: rho_2 = 2 ({len(flats)} flats)"); continue
        found = None
        for a in flats:
            if (tgt ^ a) in pairs:
                found = (a,) + pairs[tgt ^ a]; break
        if found:
            print(f"  n={n}: rho_2 = 3 ({len(flats)} flats)"); continue
        found = None
        for a, b in itertools.combinations(flats, 2):
            if (tgt ^ a ^ b) in pairs:
                found = (a, b) + pairs[tgt ^ a ^ b]; break
        if found:
            print(f"  n={n}: rho_2 = 4 ({len(flats)} flats)")
        else:
            print(f"  n={n}: rho_2 >= 5 ({len(flats)} flats)")


if __name__ == "__main__":
    which = sys.argv[1:] or ["all"]
    t0 = time.time()
    if "all" in which or "fourier" in which:
        fourier_support_section()
    if "all" in which or "gowers" in which:
        gowers_section()
    if "all" in which or "rho2" in which:
        rho2_section()
    states = {}
    for n in (3, 4):
        if "all" in which or f"n{n}" in which:
            S, dims = stabilizer_states(n)
            states[n] = (S, dims)
            print(f"n={n}: {S.shape[0]} states (expected {2**n*np.prod([2**j+1 for j in range(1,n+1)])}); "
                  f"dimension histogram {np.bincount(dims).tolist()}  [{time.time()-t0:.1f}s]")
            # check U3 of a few stabilizer states = 2^{4(d-n)}
            for i in rng.integers(0, S.shape[0], size=3):
                print(f"  U3(s)^8 * 2^(4(n-d)) = {gowers_u3(S[i]) * 2**(4*(n-dims[i])):.6f} (d={dims[i]})")
            design_section(n, S)
            dual_certificate_tests(n, S, dims)
    print(f"done in {time.time()-t0:.1f}s")


def f2rank(M):
    M = [row[:] for row in M]
    r = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]:
                M[i] = [a ^ b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def u2_phase_rank_section(n, S, dims):
    """Check ||s||_{U^2}^4 = 2^{3(d-n) - rho} with rho the rank of the
    symmetric F_2 form B defined by the second differences of the phase,
    2B(h,h') = q(y+h+h') - q(y+h) - q(y+h') + q(y); B need not be
    alternating, so rho may be odd."""
    bad = odd = 0
    for s, d in zip(S, dims):
        supp = [x for x in range(1 << n) if abs(s[x]) > 1e-9]
        x0 = supp[0]
        basis, spanset = [], {0}
        for v in (x ^ x0 for x in supp):
            if v not in spanset:
                basis.append(v)
                spanset |= {u ^ v for u in spanset}
        B = []
        for h in basis:
            row = []
            for hp in basis:
                val = s[x0] * np.conj(s[x0 ^ h]) * np.conj(s[x0 ^ hp]) * s[x0 ^ h ^ hp]
                assert abs(val - 1) < 1e-9 or abs(val + 1) < 1e-9
                row.append(0 if abs(val - 1) < 1e-9 else 1)
            B.append(row)
        rho = f2rank(B) if basis else 0
        odd += rho % 2
        if abs(gowers_u2(s) - 2.0 ** (3 * (d - n) - rho)) > 1e-9:
            bad += 1
    print(f"n={n}: U2 phase-rank formula mismatches {bad}, odd-rank states {odd} of {len(S)}")


if __name__ == "__main__" and ("all" in (sys.argv[1:] or ["all"]) or "u2" in sys.argv[1:]):
    for n in (2, 3, 4):
        S, dims = stabilizer_states(n)
        u2_phase_rank_section(n, S, dims)
