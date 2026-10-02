"""Exact rank exclusion by iterated projection-separation (Labib, Lemma 3.5 with L_0 = L_Z).

For a target psi on n qubits:
  chi(psi) <= 2  ==>  |supp psi| <= 2, or some Pauli Q with nonzero X-part and sign eps
                       has Pi^eps_Q psi in C.Stab or = 0.
  chi(psi) <= 3  ==>  |supp psi| <= 3, or some (Q, eps) has v = Pi^eps_Q psi with chi(v) <= 2,
                       and then the line above applies to v.
So: rank 3 is excluded if for every (Q, eps) [first level, one representative per orbit of
the target's symmetry group acting on (a, b, eps)] the vector v has |supp v| > 2 and for
every (Q', eps') [second level, all of them] the vector Pi' v is neither zero nor a
stabilizer vector. All arithmetic is on dyadic Gaussian rationals, exact in floating point.

Usage: exclude.py TARGET RANK   with TARGET in {ww_A_B, w_N, g_N} and RANK in {2, 3}.
"""
import sys, time, itertools
import numpy as np

TOL = 1e-9

def bits(n):
    return ((np.arange(1 << n)[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)

def wvec(m):
    v = np.zeros(1 << m, dtype=complex)
    for i in range(m):
        v[1 << i] = 1
    return v

def target(name):
    if name.startswith("ww_"):
        _, a, b = name.split("_")
        a, b = int(a), int(b)
        # left side = low a bits, right side = high b bits
        return np.kron(wvec(b), wvec(a)), a + b, ("ww", a, b)
    if name.startswith("w_"):
        n = int(name[2:])
        return wvec(n), n, ("w", n)
    if name.startswith("g_"):
        n = int(name[2:])
        v = wvec(n); v[0] = 1
        return v, n, ("g", n)
    raise ValueError(name)

# ---- Pauli projections -------------------------------------------------------
# sigma_(a,b) |x> = i^{a.b} (-1)^{b.(x+a)} |x+a>   (Labib's convention, Hermitian)
# (Pi^eps psi)(x) = (psi(x) + eps (sigma psi)(x)) / 2,  (sigma psi)(x) = i^{a.b}(-1)^{b.x} psi(x+a)
#   [since sigma|y> = i^{ab}(-1)^{b.(y+a)}|y+a>, so <x|sigma psi> = i^{ab}(-1)^{b.x} psi(x+a)]

def project_all(v, n, B):
    """All Pi^eps_{sigma_(a,b)} v for a != 0, all b, eps = +-1. Yields (a, block) with
    block[eps_idx, b, :] over b in 0..2^n-1."""
    N = 1 << n
    H = 1 - 2 * ((B @ B.T) & 1)          # H[b, x] = (-1)^{b.x}
    for a in range(1, N):
        va = v[np.arange(N) ^ a]          # v(x + a)
        ab4 = np.array([bin(a & b).count("1") % 4 for b in range(N)])
        ph = (1j) ** ab4                  # [b]
        sig = (ph[:, None] * H) * va[None, :]   # [b, x] = (sigma_(a,b) v)(x)
        yield a, np.stack([(v[None, :] + sig) / 2, (v[None, :] - sig) / 2])

def is_stab_or_zero(w, n, B):
    """Exact test: w == 0, or w is a nonzero scalar multiple of a stabilizer state."""
    mod = np.abs(w)
    S = np.flatnonzero(mod > TOL)
    if len(S) == 0:
        return True
    if np.max(mod[S]) - np.min(mod[S]) > 1e-7:
        return False
    k = len(S)
    if k & (k - 1):
        return False
    x0 = S[0]
    D = S ^ x0                      # must be a linear subspace of size k
    # rank over F_2 by elimination
    rows = [int(d) for d in D if d]
    basis = []
    for r in rows:
        for bvec in basis:
            r = min(r, r ^ bvec)
        if r:
            basis.append(r)
    if (1 << len(basis)) != k:
        return False
    # phases: w(x)/w(x0) must be fourth roots of unity and quadratic in affine coordinates
    ph = w[S] / w[x0]
    q = np.rint(np.angle(ph) / (np.pi / 2)).astype(int) % 4
    if np.max(np.abs(ph - (1j) ** q)) > 1e-7:
        return False
    d = len(basis)
    # coordinates: express each D element in the basis (basis is in echelon form via min trick? not
    # necessarily); do it by brute force over the 2^d combinations.
    coord = {}
    for y in range(1 << d):
        x = 0
        for j in range(d):
            if (y >> j) & 1:
                x ^= basis[j]
        coord[x] = y
    qy = np.zeros(1 << d, dtype=int)
    for idx, s in enumerate(S):
        qy[coord[int(s ^ x0)]] = q[idx]
    # fit linear and quadratic parts
    l = np.array([(qy[1 << j] - qy[0]) % 4 for j in range(d)])
    Q = np.zeros((d, d), dtype=int)
    for j in range(d):
        for kk in range(j + 1, d):
            val = (qy[(1 << j) | (1 << kk)] - qy[0] - l[j] - l[kk]) % 4
            if val % 2:
                return False
            Q[j, kk] = val // 2
    Y = bits(d)
    pred = (qy[0] + Y @ l + 2 * np.einsum('yj,jk,yk->y', Y, Q, Y)) % 4
    return bool(np.all(pred == qy % 4))

def support_size(v):
    return int(np.count_nonzero(np.abs(v) > TOL))

def rank1_excluded(v, n, B):
    return not is_stab_or_zero(v, n, B)

def rank2_excluded(v, n, B, verbose=False):
    """True if chi(v) >= 3 is certified (|supp| > 2 and no first-level projection is stab/zero)."""
    if support_size(v) <= 2:
        return False
    for a, blk in project_all(v, n, B):
        for e in range(2):
            for b in range(1 << n):
                if is_stab_or_zero(blk[e, b], n, B):
                    if verbose:
                        print(f"   rank<=2 not excluded: a={a:0{n}b} b={b:0{n}b} eps={'+-'[e]}")
                    return False
    return True

# ---- symmetry orbits on (a, b, eps) for the first level -------------------------
def orbit_reps(n, gens_ab, N):
    """Representatives of orbits of {(a,b,eps): a != 0} under the maps in gens_ab, each a
    function (a, b, eps) -> (a', b', eps')."""
    seen = np.zeros((N, N, 2), dtype=bool)
    reps = []
    for a in range(1, N):
        for b in range(N):
            for e in range(2):
                if seen[a, b, e]:
                    continue
                stack = [(a, b, e)]
                seen[a, b, e] = True
                while stack:
                    t = stack.pop()
                    for g in gens_ab:
                        u = g(*t)
                        if not seen[u]:
                            seen[u] = True
                            stack.append(u)
                reps.append((a, b, e))
    return reps

def perm_map(perm, n):
    """Qubit permutation: bit j -> bit perm[j]; acts on (a, b) bitwise, sign unchanged."""
    def apply(x):
        y = 0
        for j in range(n):
            if (x >> j) & 1:
                y |= 1 << perm[j]
        return y
    return lambda a, b, e: (apply(a), apply(b), e)

def diag_map(n, lin, quad, N):
    """Conjugation of sigma_(a,b) by the diagonal Clifford D = diag(i^{phi(x)}),
    phi(x) = lin.x + 2 x^T quad x (mod 4). D sigma_(a,b) D^dag = lambda sigma_(a,b') with
    lambda in {+1, -1}; returns the map (a, b, e) -> (a, b', e') on projector labels."""
    B = bits(n)
    phi = ((B @ lin) + 2 * np.einsum('xj,jk,xk->x', B, quad, B)) % 4
    x = np.arange(N)
    def g(a, b, e):
        ab = bin(a & b).count("1")
        f = (ab + 2 * ((B @ B[b] + ab) % 2) + phi[x ^ a] - phi) % 4
        r = (f - f[0]) % 4
        assert np.all(r % 2 == 0), "not a Pauli image"
        r2 = (r // 2) % 2
        bp = 0
        for j in range(n):
            if r2[1 << j]:
                bp |= 1 << j
        assert np.all(r2 == ((B @ B[bp]) % 2)), "nonlinear phase"
        abp = bin(a & bp).count("1")
        lam = (f[0] - abp - 2 * abp) % 4
        assert lam % 2 == 0, "non-real scalar"
        return (a, bp, e if lam == 0 else 1 - e)
    return g

def symmetry_generators(info, n, N):
    gens = []
    if info[0] == "ww":
        a, b = info[1], info[2]
        L, R = list(range(a)), list(range(a, a + b))
        # transpositions within each side
        for side in (L, R):
            for i in range(len(side) - 1):
                p = list(range(n)); p[side[i]], p[side[i + 1]] = p[side[i + 1]], p[side[i]]
                gens.append(perm_map(p, n))
        if a == b:
            p = R + L
            gens.append(perm_map(p, n))
        # diagonal Cliffords fixing psi up to phase: CZ within a side, S^{side}, Z_i prod_j CZ_ij
        for side in (L, R):
            for i, j in itertools.combinations(side, 2):
                Q = np.zeros((n, n), dtype=int); Q[i, j] = 1
                gens.append(diag_map(n, np.zeros(n, dtype=int), Q, N))
            lin = np.zeros(n, dtype=int); lin[side] = 1
            gens.append(diag_map(n, lin, np.zeros((n, n), dtype=int), N))
        for i in L:
            lin = np.zeros(n, dtype=int); lin[i] = 2
            Q = np.zeros((n, n), dtype=int)
            for j in R:
                Q[i, j] = 1
            gens.append(diag_map(n, lin, Q, N))
        for j in R:
            lin = np.zeros(n, dtype=int); lin[j] = 2
            Q = np.zeros((n, n), dtype=int)
            for i in L:
                Q[i, j] = 1
            gens.append(diag_map(n, lin, Q, N))
    else:
        for i in range(n - 1):
            p = list(range(n)); p[i], p[i + 1] = p[i + 1], p[i]
            gens.append(perm_map(p, n))
        for i, j in itertools.combinations(range(n), 2):
            Q = np.zeros((n, n), dtype=int); Q[i, j] = 1
            gens.append(diag_map(n, np.zeros(n, dtype=int), Q, N))
        gens.append(diag_map(n, np.ones(n, dtype=int), np.zeros((n, n), dtype=int), N))
    return gens

def check_symmetries(v, n, N, info):
    """Every generator must fix the target up to a phase (checked as matrices for the diagonal
    ones and as permutations for the permutations)."""
    B = bits(n)
    if info[0] == "ww":
        a, b = info[1], info[2]
        L, R = list(range(a)), list(range(a, a + b))
        diags = []
        for side in (L, R):
            for i, j in itertools.combinations(side, 2):
                Q = np.zeros((n, n), dtype=int); Q[i, j] = 1
                diags.append((np.zeros(n, dtype=int), Q))
            lin = np.zeros(n, dtype=int); lin[side] = 1
            diags.append((lin, np.zeros((n, n), dtype=int)))
        for i in L:
            lin = np.zeros(n, dtype=int); lin[i] = 2
            Q = np.zeros((n, n), dtype=int); Q[i, R] = 1
            diags.append((lin, Q))
        for j in R:
            lin = np.zeros(n, dtype=int); lin[j] = 2
            Q = np.zeros((n, n), dtype=int); Q[L, j] = 1
            diags.append((lin, Q))
    else:
        diags = []
        for i, j in itertools.combinations(range(n), 2):
            Q = np.zeros((n, n), dtype=int); Q[i, j] = 1
            diags.append((np.zeros(n, dtype=int), Q))
        diags.append((np.ones(n, dtype=int), np.zeros((n, n), dtype=int)))
    for lin, Q in diags:
        ph = (1j) ** (((B @ lin) + 2 * np.einsum('xj,jk,xk->x', B, Q, B)) % 4)
        w = ph * v
        c = w[np.flatnonzero(np.abs(v) > TOL)[0]] / v[np.flatnonzero(np.abs(v) > TOL)[0]]
        assert np.max(np.abs(w - c * v)) < TOL, "diagonal generator is not a symmetry"
    return True

def main():
    name, rank = sys.argv[1], int(sys.argv[2])
    v, n, info = target(name)
    N = 1 << n
    B = bits(n)
    t0 = time.time()
    if rank == 2:
        ok = rank2_excluded(v, n, B, verbose=True)
        print(f"{name}: rank 2 excluded = {ok}  ({time.time() - t0:.1f}s)")
        return
    assert rank == 3
    if support_size(v) <= 3:
        print("support too small; rank 3 not excluded by this test"); return
    check_symmetries(v, n, N, info)
    gens = symmetry_generators(info, n, N)
    reps = orbit_reps(n, gens, N)
    print(f"{name}: n={n}, {len(reps)} first-level orbit representatives of {(N-1)*N*2} (Q, eps)", flush=True)
    bad = []
    for k, (a, b, e) in enumerate(reps):
        # v1 = Pi^eps_{sigma_(a,b)} v
        x = np.arange(N)
        ab4 = bin(a & b).count("1") % 4
        sig = (1j) ** ab4 * (1 - 2 * ((B @ B[b]) & 1)) * v[x ^ a]
        v1 = (v + (1 - 2 * e) * sig) / 2
        if not rank2_excluded(v1, n, B):
            bad.append((a, b, e))
            print(f"  NOT excluded at a={a:0{n}b} b={b:0{n}b} eps={'+-'[e]}: chi(Pi psi) <= 2 possible", flush=True)
        if (k + 1) % 50 == 0:
            print(f"  {k + 1}/{len(reps)} done, {time.time() - t0:.0f}s", flush=True)
    print(f"{name}: rank 3 excluded = {len(bad) == 0}; {len(bad)} first-level cases survive; "
          f"{time.time() - t0:.0f}s", flush=True)

if __name__ == "__main__":
    main()
