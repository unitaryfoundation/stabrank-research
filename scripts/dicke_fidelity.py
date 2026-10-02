"""F1 check: stabilizer fidelity of the Dicke state D^n_2 = 1_{|x|=2} on F_2^n (unnormalised).

For a stabilizer state s = 2^{-d/2} i^{phi} 1_A (A affine of dim d), |<s|D>|^2 / C(n,2) <= |A cap W2|^2 2^{-d} / C(n,2),
and replacing A by the affine hull A' of A cap W2 (dim d' <= d) keeps the overlap and increases 2^{-d}.  Hence
F(D^n_2) = max over affine hulls A of subsets of W2 of  max_phi |sum_{x in A cap W2} i^{phi(x)}|^2 2^{-dim A} / C(n,2),
phi ranging over stabilizer phases on A (RM(1,d) + 2 RM(2,d)).  The phase maximum is computed exactly by
enumerating the restrictions of RM(1,d) and RM(2,d) to the point set S = A cap W2 (a subspace of F_2^S).

Also reports, per dimension d, the maximum number of weight-2 points in an affine subspace of dimension d.

Run: uv run --with numpy python scripts/dicke_fidelity.py nmax
"""
import sys, itertools, time
from fractions import Fraction
import numpy as np


def popcount(x):
    return bin(x).count("1")


def hull_extend(pts_mask, n, D, p):
    """affine hull of A cup {p}, A given as a boolean array of size D (nonempty), p not in A: A cup (A + a + p)."""
    a = int(np.flatnonzero(pts_mask)[0])
    idx = np.flatnonzero(pts_mask)
    new = np.zeros(D, dtype=bool)
    new[idx] = True
    new[idx ^ (a ^ p)] = True
    return new


def gf2_row_space(M):
    """rows spanning the row space (RREF basis) of a 0/1 matrix over GF(2)."""
    M = M.copy() % 2
    r = 0
    rows, cols = M.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c]:
                piv = i
                break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        for i in range(rows):
            if i != r and M[i, c]:
                M[i] ^= M[r]
        r += 1
        if r == rows:
            break
    return M[:r]


def max_phase_sum_sq(S, A_pts, n, weights=None):
    """max over stabilizer phases on A of |sum_{x in S} i^{phi(x)}|^2, S subset of A (lists of ints)."""
    # local coordinates on A: basis of the direction space
    a0 = A_pts[0]
    dirs = [x ^ a0 for x in A_pts[1:]]
    basis = []
    span = {0}
    for v in dirs:
        if v not in span:
            basis.append(v)
            span = span | {s ^ v for s in span}
    d = len(basis)
    # coordinates of the S points
    coord = {}
    for bits in range(1 << d):
        v = 0
        for i in range(d):
            if (bits >> i) & 1:
                v ^= basis[i]
        coord[v ^ a0] = bits
    Z = np.array([[(coord[x] >> i) & 1 for i in range(d)] for x in S], dtype=np.uint8)   # (|S|, d)
    F1 = np.concatenate([np.ones((len(S), 1), np.uint8), Z], axis=1)
    quad = [Z[:, i] * Z[:, j] for i, j in itertools.combinations(range(d), 2)]
    F2 = np.concatenate([F1] + ([np.stack(quad, axis=1)] if quad else []), axis=1)
    U1 = gf2_row_space(F1.T.copy())        # restrictions of RM(1,d) to S: row space of F1^T
    U2 = gf2_row_space(F2.T.copy())        # restrictions of RM(2,d) to S
    def all_combos(U):
        k = U.shape[0]
        if k == 0:
            return np.zeros((1, len(S)), np.uint8)
        c = ((np.arange(1 << k)[:, None] >> np.arange(k)[None, :]) & 1).astype(np.uint8)
        return (c @ U) % 2
    A1 = all_combos(U1).astype(np.int64)          # (n1, |S|) first digits
    A2 = all_combos(U2).astype(np.int64)          # (n2, |S|) second digits
    best = 0.0
    W2 = (1 - 2 * A2).astype(np.float64)          # (-1)^Q
    wt = np.ones(len(S)) if weights is None else np.asarray(weights, dtype=np.complex128)
    for a in A1:
        w = (1j) ** a * wt                         # i^alpha times target amplitude
        vals = W2 @ w                              # (n2,)
        best = max(best, float(np.max(np.abs(vals)) ** 2))
    return best


def stab_fidelity(psi, n, subs=None):
    """Exact stabilizer fidelity max_s |<s|psi>|^2 / |psi|^2 over ALL stabilizer states on n qubits (n <= 7)."""
    sys.path.insert(0, __file__.rsplit('/', 1)[0])
    from wstate_common import affine_subspaces
    subs = affine_subspaces(n) if subs is None else subs
    psi = np.asarray(psi, dtype=np.complex128)
    nrm = float(np.vdot(psi, psi).real)
    absv = np.abs(psi)
    best = 0.0
    for A in sorted(subs, key=lambda A: -A.d):
        pts = [int(y) for y in A.pts]
        S = [y for y in pts if absv[y] > 1e-12]
        if not S:
            continue
        if absv[S].sum() ** 2 / (1 << A.d) <= best + 1e-12:
            continue
        v = max_phase_sum_sq(S, pts, n, weights=np.conj(psi[S])) / (1 << A.d)
        best = max(best, v)
    return best / nrm


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    for n in range(4, nmax + 1):
        t0 = time.time()
        D = 1 << n
        W2 = [x for x in range(D) if popcount(x) == 2]
        W2set = set(W2)
        # BFS over affine hulls of subsets of W2, keyed by packed bytes
        level = {}
        for p in W2:
            m = np.zeros(D, dtype=bool)
            m[p] = True
            level[np.packbits(m).tobytes()] = m
        maxcount = {}
        bestF = {}     # d -> (max phase-sum-sq * 2^-d, |S|, example)
        d = 0
        total = 0
        while level:
            total += len(level)
            for key, m in level.items():
                S = [x for x in np.flatnonzero(m) if x in W2set]
                maxcount[d] = max(maxcount.get(d, 0), len(S))
            # fidelity for this dimension: only hulls whose |S| is within reach of the bound
            cand = sorted(level.values(), key=lambda m: -sum(1 for x in np.flatnonzero(m) if x in W2set))
            bd = None
            for m in cand:
                pts = [int(x) for x in np.flatnonzero(m)]
                S = [x for x in pts if x in W2set]
                if bd is not None and len(S) ** 2 <= bd[0] * (1 << d) + 1e-9:
                    break
                v = max_phase_sum_sq(S, pts, n) / (1 << d)
                if bd is None or v > bd[0] + 1e-9:
                    bd = (v, len(S), pts)
            bestF[d] = bd
            nxt = {}
            for key, m in level.items():
                for p in W2:
                    if not m[p]:
                        new = hull_extend(m, n, D, p)
                        k2 = np.packbits(new).tobytes()
                        if k2 not in nxt:
                            nxt[k2] = new
            level = nxt
            d += 1
        C = n * (n - 1) // 2
        print(f"n={n}: {total} affine hulls of weight-2 subsets  [{time.time()-t0:.1f}s]")
        print("  d : max #weight-2 points in a d-dim affine subspace ; bound C(d+1,2) ; max_phi |sum|^2 2^-d ; |S| at max")
        Fbest = 0
        for dd in sorted(maxcount):
            b = bestF[dd]
            print(f"  {dd} : {maxcount[dd]:3d} ; {(dd+1)*dd//2 if dd>=2 else 2 if dd==1 else 1:3d} ; {b[0]:.4f} ; {b[1]}")
            Fbest = max(Fbest, b[0])
        print(f"  F(D^{n}_2) = {Fbest:.6f} = {Fraction(Fbest).limit_denominator(4096)}  ;  225/(32 C(n,2)) = {225/(32*C):.6f}"
              f"  ;  F*C(n,2) = {Fbest*C:.6f} = {Fraction(Fbest*C).limit_denominator(4096)}", flush=True)


if __name__ == "__main__":
    main()
