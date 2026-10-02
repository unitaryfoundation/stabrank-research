"""Vectorized version of exclude.py (same logic, same certificates).
Usage: exclude2.py TARGET RANK   (RANK in {2, 3}); TARGET as in exclude.py."""
import sys, time, itertools
import numpy as np
from exclude import bits, target, is_stab_or_zero, support_size, check_symmetries, TOL

def popcount_table(N):
    return np.array([bin(x).count("1") for x in range(N)])

def sigma_apply_all_b(v, a, B, N, Hmat, pc):
    """(sigma_(a,b) v)(x) for all b: array [b, x]."""
    ab4 = pc[a & np.arange(N)] % 4                  # popcount(a & b) for each b
    ph = (1j) ** ab4                                 # [b]
    return ph[:, None] * Hmat * v[np.arange(N) ^ a][None, :]

def second_level_excluded(v, n, B, N, Hmat, pc):
    """True iff |supp v| > 2 and no (Q', eps') makes Pi' v zero or stabilizer."""
    if support_size(v) <= 2:
        return False
    for a in range(1, N):
        sig = sigma_apply_all_b(v, a, B, N, Hmat, pc)
        for e in (1, -1):
            W = (v[None, :] + e * sig) / 2           # [b, x]
            mod = np.abs(W)
            nz = mod > TOL
            k = nz.sum(1)
            zero = k == 0
            if zero.any():
                return False
            pow2 = (k & (k - 1)) == 0
            mx = np.where(nz, mod, 0).max(1)
            mn = np.where(nz, mod, np.inf).min(1)
            cand = np.flatnonzero(pow2 & (mx - mn < 1e-7))
            for b in cand:
                if is_stab_or_zero(W[b], n, B):
                    return False
    return True

def orbit_labels(n, N, info):
    """Orbit label (min index) of every (a, b, e), a != 0, under the symmetry group."""
    B = bits(n)
    pc = popcount_table(N)
    idx = lambda a, b, e: (a * N + b) * 2 + e
    perms = []
    def add_qubit_perm(p):
        table = np.zeros(N, dtype=np.int64)
        for x in range(N):
            y = 0
            for j in range(n):
                if (x >> j) & 1:
                    y |= 1 << p[j]
            table[x] = y
        A_, B_, E_ = np.meshgrid(np.arange(N), np.arange(N), np.arange(2), indexing="ij")
        perms.append(idx(table[A_], table[B_], E_).ravel())
    def add_diag(lin, quad):
        phi = ((B @ lin) + 2 * np.einsum('xj,jk,xk->x', B, quad, B)) % 4
        x = np.arange(N)
        c = np.zeros(N, dtype=np.int64)       # c(a): X^a -> X^a Z^{c(a)} under D
        f0 = np.zeros(N, dtype=np.int64)      # phi(a) - phi(0)
        for a in range(N):
            r = (phi[x ^ a] - phi - phi[a] + phi[0]) % 4
            assert np.all(r % 2 == 0)
            r2 = (r // 2) % 2
            ca = 0
            for j in range(n):
                if r2[1 << j]:
                    ca |= 1 << j
            assert np.all(r2 == ((B @ B[ca]) % 2))
            c[a] = ca
            f0[a] = (phi[a] - phi[0]) % 4
        A_, B_, E_ = np.meshgrid(np.arange(N), np.arange(N), np.arange(2), indexing="ij")
        ab = pc[A_ & B_]
        bp = B_ ^ c[A_]
        abp = pc[A_ & bp]
        # f(0) = ab + 2*(ab mod 2) + phi(a) - phi(0);  lambda = f(0) + abp  (mod 4), must be even
        lam = (ab + 2 * (ab % 2) + f0[A_] + abp) % 4
        assert np.all(lam % 2 == 0), "non-real scalar"
        E2 = np.where(lam == 0, E_, 1 - E_)
        perms.append(idx(A_, bp, E2).ravel())
    if info[0] == "ww":
        a, b = info[1], info[2]
        L, R = list(range(a)), list(range(a, a + b))
        for side in (L, R):
            for i in range(len(side) - 1):
                p = list(range(n)); p[side[i]], p[side[i + 1]] = p[side[i + 1]], p[side[i]]
                add_qubit_perm(p)
        if a == b:
            add_qubit_perm(R + L)
        for side in (L, R):
            for i, j in itertools.combinations(side, 2):
                Q = np.zeros((n, n), dtype=int); Q[i, j] = 1
                add_diag(np.zeros(n, dtype=int), Q)
            lin = np.zeros(n, dtype=int); lin[side] = 1
            add_diag(lin, np.zeros((n, n), dtype=int))
        for i in L:
            lin = np.zeros(n, dtype=int); lin[i] = 2
            Q = np.zeros((n, n), dtype=int); Q[i, R] = 1
            add_diag(lin, Q)
        for j in R:
            lin = np.zeros(n, dtype=int); lin[j] = 2
            Q = np.zeros((n, n), dtype=int); Q[L, j] = 1
            add_diag(lin, Q)
    else:
        for i in range(n - 1):
            p = list(range(n)); p[i], p[i + 1] = p[i + 1], p[i]
            add_qubit_perm(p)
        for i, j in itertools.combinations(range(n), 2):
            Q = np.zeros((n, n), dtype=int); Q[i, j] = 1
            add_diag(np.zeros(n, dtype=int), Q)
        add_diag(np.ones(n, dtype=int), np.zeros((n, n), dtype=int))
    label = np.arange(N * N * 2)
    while True:
        new = label.copy()
        for P in perms:
            new = np.minimum(new, new[P])
            new = np.minimum(new, new[np.argsort(P)])
        if np.array_equal(new, label):
            break
        label = new
    return label

def main():
    name, rank = sys.argv[1], int(sys.argv[2])
    v, n, info = target(name)
    N = 1 << n
    B = bits(n)
    pc = popcount_table(N)
    Hmat = 1 - 2 * ((B @ B.T) & 1)
    t0 = time.time()
    if rank == 2:
        ok = second_level_excluded(v, n, B, N, Hmat, pc)
        print(f"{name}: rank 2 excluded = {ok}  ({time.time() - t0:.1f}s)")
        return
    assert rank == 3
    if support_size(v) <= 3:
        print("support too small"); return
    check_symmetries(v, n, N, info)
    label = orbit_labels(n, N, info)
    states = np.arange(N * N * 2)
    a_of = states // (2 * N)
    mask = (a_of != 0) & (label == states)
    reps = states[mask]
    print(f"{name}: n={n}, {len(reps)} first-level orbit representatives of {(N-1)*N*2}; "
          f"orbits computed in {time.time() - t0:.0f}s", flush=True)
    bad = 0
    x = np.arange(N)
    for k, st in enumerate(reps):
        a = st // (2 * N); b = (st // 2) % N; e = st % 2
        ab4 = pc[a & b] % 4
        sig = (1j) ** ab4 * (1 - 2 * ((B @ B[b]) & 1)) * v[x ^ a]
        v1 = (v + (1 - 2 * e) * sig) / 2
        if not second_level_excluded(v1, n, B, N, Hmat, pc):
            bad += 1
            print(f"  NOT excluded at a={a:0{n}b} b={b:0{n}b} eps={'+-'[e]}", flush=True)
        if (k + 1) % 200 == 0:
            print(f"  {k + 1}/{len(reps)} done, {time.time() - t0:.0f}s", flush=True)
    print(f"{name}: rank 3 excluded = {bad == 0}; {bad} first-level cases survive; "
          f"{time.time() - t0:.0f}s", flush=True)

if __name__ == "__main__":
    main()
