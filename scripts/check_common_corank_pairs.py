"""Common-corank problem (attacks/round2/16-dual-certificates.md, section (iii)) on the pairs family.

Pairs family on n = 2k qubits: B_S = (+)_{i in S} H, S subset of [k], H = [[0,1],[1,0]]; s = 2^k members.
It is a genuine representation of delta_0 (fs_n <= 2^{n/2}), so Proposition 2 must FAIL for every
subspace A and every symmetric P on A:   sum_S 2^{rk((B_S - P)|_A)} >= |A|.

We compute, exhaustively over all symmetric P (n <= 6) and all subspaces A (n <= 6):
  (a) max_P min_S corank(P - B_S)          [the common corank; trivial P = 0 gives 0, upper bound k]
  (b) min_P sum_S 2^{-corank(P - B_S)}      [anti-covering sum; must be >= 1; P = 0 gives (5/4)^k]
  (c) min over (A, P) of sum_S 2^{rk((B_S-P)|_A)} / |A|   [must be >= 1]
and a local search for n = 8, 10.

Sanity: delta_00 in span of two full-support quadratic phases with forms 0 and H (n = 2), tensored.

Also: the common-corank problem for ARBITRARY families at n = 4 (worst case over all pairs/triples)
and random full-rank families at n = 5, 6, versus the heuristic threshold t = floor(log2 s) + 1.

Run: uv run --with numpy python scripts/check_common_corank_pairs.py
"""
import itertools, math, sys, time
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_conjecture_Bpp import rank_f2_batch

rng = np.random.default_rng(2026)


# ---------------------------------------------------------------- helpers
def sym_index(n):
    return [(i, j) for i in range(n) for j in range(i, n)]


def sym_from_bits(bits, n):
    """bits: (N, n(n+1)/2) uint8 -> (N, n, n) symmetric matrices."""
    N = bits.shape[0]
    M = np.zeros((N, n, n), dtype=np.uint8)
    for c, (i, j) in enumerate(sym_index(n)):
        M[:, i, j] = bits[:, c]
        M[:, j, i] = bits[:, c]
    return M


def all_sym(n):
    m = n * (n + 1) // 2
    ints = np.arange(2 ** m, dtype=np.int64)
    bits = ((ints[:, None] >> np.arange(m)[None, :]) & 1).astype(np.uint8)
    return sym_from_bits(bits, n)


def pairs_family(k, n=None):
    n = n or 2 * k
    H = np.array([[0, 1], [1, 0]], dtype=np.uint8)
    fam = []
    for S in itertools.product([0, 1], repeat=k):
        B = np.zeros((n, n), dtype=np.uint8)
        for i, b in enumerate(S):
            if b:
                B[2 * i:2 * i + 2, 2 * i:2 * i + 2] = H
        fam.append(B)
    return np.array(fam)


def coranks_vs_family(P, fam, chunk=1 << 18):
    """P: (N,n,n), fam: (s,n,n) -> (N, s) coranks of P - B_j."""
    N, n, _ = P.shape
    out = np.zeros((N, fam.shape[0]), dtype=np.int8)
    for a in range(0, N, chunk):
        Pc = P[a:a + chunk]
        for j, B in enumerate(fam):
            out[a:a + chunk, j] = n - rank_f2_batch(Pc ^ B[None])
    return out


def report(cor, label):
    N, s = cor.shape
    n = None
    mn = cor.min(axis=1)
    wsum = (2.0 ** (-cor.astype(np.float64))).sum(axis=1)
    best_common = mn.max()
    best_sum = wsum.min()
    print(f"  {label}: #P = {N}, s = {s}")
    print(f"    max_P min_S corank = {best_common}   (#P attaining: {(mn == best_common).sum()})")
    print(f"    min_P sum_S 2^-corank = {best_sum:.6f}   (P = 0 gives {wsum[0]:.6f}; must be >= 1)")
    return best_common, best_sum, mn, wsum


# ---------------------------------------------------------------- subspaces
def rref_subspaces(n, d):
    """All d-dim subspaces of F_2^n as (d, n) RREF basis matrices."""
    out = []
    for pivots in itertools.combinations(range(n), d):
        free = [(r, c) for r in range(d) for c in range(n)
                if c > pivots[r] and c not in pivots]
        for bits in itertools.product([0, 1], repeat=len(free)):
            M = np.zeros((d, n), dtype=np.uint8)
            for r, p in enumerate(pivots):
                M[r, p] = 1
            for (r, c), b in zip(free, bits):
                M[r, c] = b
            out.append(M)
    return out


def restrict(fam, M):
    """fam: (s,n,n) -> (s,d,d) forms M B M^T over F_2."""
    return (np.einsum('ai,sij,bj->sab', M, fam, M) % 2).astype(np.uint8)


# ---------------------------------------------------------------- local search
def local_search(fam, n, restarts=40, steps=4000):
    m = n * (n + 1) // 2
    best = (-1, np.inf, None)
    for r in range(restarts):
        bits = rng.integers(0, 2, size=m, dtype=np.uint8) if r else np.zeros(m, dtype=np.uint8)
        P = sym_from_bits(bits[None], n)
        cor = coranks_vs_family(P, fam)[0]
        cur = (cor.min(), (2.0 ** (-cor.astype(float))).sum())
        for _ in range(steps):
            c = rng.integers(m)
            nb = bits.copy(); nb[c] ^= 1
            cor2 = coranks_vs_family(sym_from_bits(nb[None], n), fam)[0]
            new = (cor2.min(), (2.0 ** (-cor2.astype(float))).sum())
            # accept if not worse in (min corank up, weighted sum down); small random acceptance
            if (new[0] > cur[0]) or (new[0] == cur[0] and new[1] <= cur[1]) or rng.random() < 0.02:
                bits, cur = nb, new
        if (cur[0] > best[0]) or (cur[0] == best[0] and cur[1] < best[1]):
            best = (cur[0], cur[1], bits.copy())
    return best


# ---------------------------------------------------------------- delta_0 sanity
def z4_phase_table(m, q, n):
    """i^{m.x + 2 q(x)} on {0,1}^n; q(x) = sum_{i<j} Q_ij x_i x_j, Q upper triangular bits."""
    X = np.array(list(itertools.product([0, 1], repeat=n)))
    a = X @ m
    for i in range(n):
        for j in range(i + 1, n):
            a = a + 2 * q[i, j] * X[:, i] * X[:, j]
    return 1j ** (a % 4)


def delta0_in_pairs_span():
    n = 2
    q0 = np.zeros((2, 2), dtype=int)
    qH = np.array([[0, 1], [0, 0]])
    delta = np.array([1, 0, 0, 0], dtype=complex)
    found = []
    for m0 in itertools.product(range(4), repeat=2):
        for mH in itertools.product(range(4), repeat=2):
            A = np.stack([z4_phase_table(np.array(m0), q0, n), z4_phase_table(np.array(mH), qH, n)], axis=1)
            c, res, rk, _ = np.linalg.lstsq(A, delta, rcond=None)
            if np.linalg.norm(A @ c - delta) < 1e-12:
                found.append((m0, mH, np.round(c, 4)))
    return found


# ================================================================ main
if __name__ == '__main__':
    t0 = time.time()
    print("=== Sanity: delta_00 in span of phases with forms 0 and H on 2 qubits ===")
    sols = delta0_in_pairs_span()
    print(f"  {len(sols)} solutions; e.g. linear parts {sols[0][0]}, {sols[0][1]}, coefficients {sols[0][2]}")
    print("  (tensoring gives delta_0 = sum over S of the 2^{n/2} pairs-family phases; forms B_S)")

    print("\n=== Full pairs family, A = F_2^n, exhaustive over symmetric P ===")
    results = {}
    for k in (1, 2, 3):
        n = 2 * k
        fam = pairs_family(k)
        P = all_sym(n)
        cor = coranks_vs_family(P, fam)
        bc, bs, mn, wsum = report(cor, f"n = {n}, k = {k}")
        print(f"    upper bound on common corank from S = empty, [k]: k = {k};  (5/4)^k = {1.25 ** k:.6f}")
        # show one optimal P for the common corank and its corank profile
        idx = int(np.argmax(mn))
        prof = cor[idx]
        print(f"    a P with min corank {mn[idx]}: corank profile over S (lex order) = {prof.tolist()}")
        print(P[idx])
        # and joint: among P with max common corank, smallest weighted sum
        sel = np.nonzero(mn == bc)[0]
        j = sel[np.argmin(wsum[sel])]
        print(f"    among those, min weighted sum = {wsum[j]:.6f}; profile {cor[j].tolist()}")
        results[n] = (bc, bs)
        print(f"    [{time.time() - t0:.1f}s]")

    print("\n=== Full pairs family, all subspaces A (n <= 6): min over (A,P) of sum_S 2^rk((B_S-P)|_A) / |A| ===")
    for k in (1, 2, 3):
        n = 2 * k
        fam = pairs_family(k)
        worst = (np.inf, None, None)
        for d in range(1, n + 1):
            subs = rref_subspaces(n, d)
            Pd = all_sym(d)
            best_d = np.inf
            for M in subs:
                C = restrict(fam, M)
                rk = d - coranks_vs_family(Pd, C).astype(np.int64)  # ranks
                val = (2.0 ** rk).sum(axis=1).min() / 2 ** d
                if val < best_d:
                    best_d = val
                if val < worst[0]:
                    worst = (val, d, M)
            print(f"  n = {n}: dim A = {d}: #subspaces {len(subs):5d}, min ratio = {best_d:.6f}")
        print(f"  n = {n}: overall min ratio = {worst[0]:.6f} at dim A = {worst[1]}  (must be >= 1)   [{time.time() - t0:.1f}s]")

    print("\n=== Full pairs family, local search (heuristic) for n = 8, 10 ===")
    for k in (4, 5):
        n = 2 * k
        fam = pairs_family(k)
        bc, bs, bits = local_search(fam, n, restarts=20 if k == 4 else 8, steps=3000 if k == 4 else 1500)
        print(f"  n = {n}: best common corank found = {bc} (upper bound {k}); best weighted sum = {bs:.6f} "
              f"(P = 0 gives {1.25 ** k:.6f})   [{time.time() - t0:.1f}s]")

    print("\n=== Pairs subfamily on 2k coordinates embedded in n > 2k qubits ===")
    print("  P = 0 gives corank >= n - 2k for every S (all B_S have rank <= 2k), so the")
    print("  heuristic target t = k+1 is met trivially once n >= 3k+1; not a hard instance.")
    for (k, n) in ((2, 6), (2, 7)):
        fam = pairs_family(k, n)
        P = all_sym(n) if n <= 6 else None
        if P is not None:
            cor = coranks_vs_family(P, fam)
            mn = cor.min(axis=1)
            print(f"  k = {k}, n = {n}: max_P min_S corank = {mn.max()}  (P = 0: {n - 2 * k}; heuristic t = {k + 1})")

    print("\n=== Common-corank problem for ARBITRARY families, exhaustive at n = 4 ===")
    n = 4
    P = all_sym(n)
    N = P.shape[0]
    # corank function f(M) for all symmetric M; D[P, B] = f(P xor B). Index P xor B via bit ints.
    m = n * (n + 1) // 2
    ints = np.arange(N)
    f = n - rank_f2_batch(P)
    # pairs (0, B): max_P min(f(P), f(P^B))
    worst2 = 99
    for b in range(N):
        val = np.minimum(f, f[ints ^ b]).max()
        worst2 = min(worst2, val)
    print(f"  n = 4, s = 2: worst case over all pairs of max common corank = {worst2}  (heuristic t = 2)")
    # triples (0, B2, B3)
    worst3 = 99
    fx = f[ints[:, None] ^ ints[None, :]]  # (P, B) -> f(P^B), 1024x1024
    for b2 in range(N):
        v = np.minimum(f[:, None], fx[:, [b2]])  # (P,1)
        vals = np.minimum(v, fx).max(axis=0)  # over P, for each b3
        worst3 = min(worst3, vals.min())
    print(f"  n = 4, s = 3: worst case over all triples of max common corank = {worst3}  (heuristic t = 2)")
    # s = 4 (0,B2,B3,B4): sample randomly
    worst4 = 99
    for _ in range(20000):
        b = rng.integers(0, N, size=3)
        v = np.minimum.reduce([f, fx[:, b[0]], fx[:, b[1]], fx[:, b[2]]]).max()
        worst4 = min(worst4, v)
    print(f"  n = 4, s = 4: worst case over 20000 random 4-families = {worst4}  (heuristic t = 3; codim count 4*6=24 > 10, so no prediction)")
    print(f"  [{time.time() - t0:.1f}s]")

    print("\n=== Random full-rank symmetric families at n = 5, 6, exhaustive over P ===")
    for n in (5, 6):
        P = all_sym(n)
        f_all = n - rank_f2_batch(P)
        full = P[f_all == 0]
        ints = np.arange(P.shape[0])
        # need bit-int of a matrix: recompute from upper-triangular entries
        idx = sym_index(n)
        def to_int(M):
            return int(sum(int(M[i, j]) << c for c, (i, j) in enumerate(idx)))
        for s in (2, 3, 4, 6, 8):
            t = int(math.floor(math.log2(s))) + 1
            worst = 99
            trials = 60 if n == 5 else 25
            for _ in range(trials):
                sel = full[rng.choice(full.shape[0], size=s, replace=False)]
                bints = [to_int(B) for B in sel]
                v = np.minimum.reduce([f_all[ints ^ b] for b in bints]).max()
                worst = min(worst, v)
            pred = "yes" if s * t * (t + 1) // 2 < n * (n + 1) // 2 else "no"
            print(f"  n = {n}, s = {s}: min over {trials} random families of max common corank = {worst};  t = {t}, dimension count predicts: {pred}")
        print(f"  [{time.time() - t0:.1f}s]")
