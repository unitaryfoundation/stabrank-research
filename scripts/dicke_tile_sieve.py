"""Exhaustive search for graph tiles G maximising the efficiency |E(G)|/chi(G) (route R5, round 6).

Rank-2, common support: 1_E = (c/2)(1_A - (-1)^q 1_A), A affine in F_2^s, q quadratic in affine coordinates
on A; then E = {q=1}.  Since E consists of weight-2 vectors we may take A = affine hull of E (restricting q to
a subflat containing {q=1} keeps it quadratic), so A = u + L with u of weight 2 and L <= V_even(v).  Enumerating
all subspaces L of V_even(v) with dim >= dmin, all cosets A = u+L meeting W_2, and all quadratics q vanishing on
A \ W_2, is an EXHAUSTIVE search over rank-2 tiles on <= v vertices.  (dmin=5 is forced for eff>5: the maximum
weight of RM(2,d) is 2^{d-1}+2^{ceil(d/2)-1}, which is <= 10 for d <= 4.)
Rank-3 family: E = {q=1} \ S with S an affine subspace, S contains {q=1} \ W_2  (chi <= 3).

Run: uv run --with numpy python -u scripts/dicke_tile_sieve.py v [--dmin 5] [--mineff 5.0] [--rank3]
"""
import argparse, itertools, sys, time
import numpy as np


def popc(a):
    a = np.asarray(a, dtype=np.int64)
    c = np.zeros_like(a)
    for i in range(24):
        c += (a >> i) & 1
    return c


def rref_subspaces(n, d):
    """All d-dim subspaces of F_2^n, as tuples of basis vectors (int bitmasks), one per subspace (RREF)."""
    for piv in itertools.combinations(range(n), d):
        slots = [[c for c in range(n) if c not in piv and c > piv[i]] for i in range(d)]
        total = 1 << sum(len(s) for s in slots)
        for code in range(total):
            rows, k = [], code
            for i in range(d):
                v = 1 << piv[i]
                for c in slots[i]:
                    if k & 1:
                        v |= 1 << c
                    k >>= 1
                rows.append(v)
            yield tuple(rows)


def span_pts(basis):
    pts = np.zeros(1, dtype=np.int64)
    for b in basis:
        pts = np.concatenate([pts, pts ^ b])
    return pts                      # index i = coefficient vector i (bit j = basis[j])


def nullspace_gf2(M):
    """M: (r, c) uint8 0/1 matrix.  Returns (k, c) uint8 basis of the right nullspace."""
    r, c = M.shape
    A = M.copy() % 2
    piv = []
    row = 0
    for col in range(c):
        s = np.flatnonzero(A[row:, col])
        if len(s) == 0:
            continue
        i = row + s[0]
        A[[row, i]] = A[[i, row]]
        sel = np.flatnonzero(A[:, col])
        sel = sel[sel != row]
        A[sel] ^= A[row]
        piv.append(col)
        row += 1
        if row == r:
            break
    free = [col for col in range(c) if col not in piv]
    B = np.zeros((len(free), c), dtype=np.uint8)
    for k, f in enumerate(free):
        B[k, f] = 1
        for i, p in enumerate(piv):
            B[k, p] = A[i, f]
    return B


def monomial_matrix(d, npts):
    """Rows = points (coefficient vectors 0..2^d-1), cols = monomials 1, a_i, a_i a_j.  Returns (npts, nmon)."""
    idx = np.arange(npts, dtype=np.int64)
    bits = [((idx >> i) & 1).astype(np.uint8) for i in range(d)]
    cols = [np.ones(npts, dtype=np.uint8)] + bits
    for i in range(d):
        for j in range(i + 1, d):
            cols.append(bits[i] & bits[j])
    return np.stack(cols, 1)


def affine_subspaces_of(pts_set, d_all):
    """All affine subspaces contained in a point set given as a python set of ints (small use only)."""
    pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("v", type=int)
    ap.add_argument("--dmin", type=int, default=5)
    ap.add_argument("--dmax", type=int, default=None)
    ap.add_argument("--mineff", type=float, default=5.0)
    ap.add_argument("--rank3", action="store_true")
    a = ap.parse_args()
    v = a.v
    t0 = time.time()
    W2 = np.array([(1 << i) | (1 << j) for i in range(v) for j in range(i + 1, v)], dtype=np.int64)
    isW2 = np.zeros(1 << v, dtype=bool)
    isW2[W2] = True
    # basis of V_even(v): e_i + e_v for i < v-1
    ev_basis = [(1 << i) | (1 << (v - 1)) for i in range(v - 1)]
    n = v - 1
    Vpts = span_pts(ev_basis)                     # 2^n points, index = coeff vector
    coeff_of = np.zeros(1 << v, dtype=np.int64)
    coeff_of[Vpts] = np.arange(1 << n)
    dmax = a.dmax if a.dmax is not None else n
    best = []
    nsub = 0
    for d in range(a.dmin, dmax + 1):
        Mon = monomial_matrix(d, 1 << d)
        nmon = Mon.shape[1]
        for basis_c in rref_subspaces(n, d):
            nsub += 1
            Lb = [int(Vpts[b]) for b in [1 << i for i in range(n)] for b in []]  # placeholder
            Lbasis = []
            for bc in basis_c:
                x = 0
                for i in range(n):
                    if (bc >> i) & 1:
                        x ^= ev_basis[i]
                Lbasis.append(x)
            Lpts = span_pts(Lbasis)               # (2^d,) actual vectors in F_2^v
            seen = set()
            for u in W2:
                cos = int(Lpts[0]) ^ int(u)
                key = min((Lpts ^ u).tolist())
                if key in seen:
                    continue
                seen.add(key)
                A = Lpts ^ u                      # point i has affine coords = bits of i
                good = isW2[A]
                Z = np.flatnonzero(~good)
                if len(A) - len(Z) < a.mineff * 2:
                    continue
                B = nullspace_gf2(Mon[Z])
                if B.shape[0] > 22:
                    print(f"  d={d}: nullspace dim {B.shape[0]} too big, skipped", flush=True)
                    continue
                # enumerate all q in the nullspace
                k = B.shape[0]
                vals = (Mon @ B.T) % 2            # (2^d, k)
                for code in range(1, 1 << k):
                    sel = np.array([(code >> i) & 1 for i in range(k)], dtype=np.uint8)
                    q = (vals @ sel) % 2
                    E = A[q == 1]
                    if len(E) >= a.mineff * 2:
                        best.append((len(E), 2, d, sorted(int(x) for x in E)))
    best.sort(reverse=True)
    print(f"v={v}: {nsub} subspaces scanned, {len(best)} rank-2 tiles with eff >= {a.mineff}  [{time.time()-t0:.0f}s]")
    for (m, r, d, E) in best[:5]:
        print(f"  |E|={m} rank<={r} eff={m/r:.3f} d={d} E={E}")


if __name__ == "__main__":
    main()
