"""Barrier for low-rank dual certificates (attacks/round2/18-certificate-barrier.md).

A proof that psi is not in span(S), S a set of s stabilizer states, is a dual certificate: W with
W _|_ S and <W,psi> != 0.  "Coefficient-free" methods are those whose W is a stabilizer state (rank 1)
or has small stabilizer rank r.

Lemma (2-design): for every nonzero W in C^D, Pr_s[<W,s> = 0] <= (D-1)/(2D) < 1/2 over uniform stabilizer s.
Theorem: for s >= (1/2+o(1)) r n^2 there are s stabilizer states with no nonzero rank-<=r vector orthogonal
to all of them, so rank-r certificates cannot prove chi(psi) > s for any psi.

This script, for n <= 4 (all N_n stabilizer states enumerated):
  1. checks the lemma (max over stabilizer W, T^n, W_n, random W of the orthogonal fraction);
  2. random families: first s at which a family with S^perp containing no stabilizer state appears;
  3. greedy families: upper bounds on s*(n) = min |S| with S^perp ∩ Stab = {}, and on the target-specific
     thresholds s_T(n) (no stabilizer W _|_ S with <W,T^n> != 0) and s_0(n) (S = full-support quadratic phases,
     no stabilizer W _|_ S with W(0) != 0), compared with chi(T^n) and fs_n;
  4. exact s*(n) for n <= 3 (sizes <= 3, WLOG s_1 = |0^n> by Clifford transitivity), and for the target T^n
     an exhaustive check over all pairs (no WLOG available: T^n is not Clifford-invariant).

Run: uv run --with numpy python scripts/check_certificate_barrier.py
"""
import itertools, math, sys, time
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from check_common_corank_pairs import rref_subspaces

rng = np.random.default_rng(7)
I4 = np.array([1, 1j, -1, -1j])


def stabilizer_states(n):
    """All 2^n prod (2^j+1) stabilizer states as rows (complex64), normalised, one representative per ray."""
    D = 2 ** n
    out = []
    for d in range(n + 1):
        for M in (rref_subspaces(n, d) if d > 0 else [np.zeros((0, n), dtype=np.uint8)]):
            pivots = [int(np.argmax(M[r])) for r in range(d)]
            nonpiv = [c for c in range(n) if c not in pivots]
            Y = np.array(list(itertools.product([0, 1], repeat=d)), dtype=np.uint8) if d else np.zeros((1, 0), np.uint8)
            X = (Y @ M) % 2 if d else np.zeros((1, n), np.uint8)
            # all (ell in Z4^d, q strictly upper) phase exponents on the 2^d points, vectorised
            ells = np.array(list(itertools.product(range(4), repeat=d)), dtype=np.int64) if d else np.zeros((1, 0), np.int64)
            pairs = [(i, j) for i in range(d) for j in range(i + 1, d)]
            qs = np.array(list(itertools.product([0, 1], repeat=len(pairs))), dtype=np.int64) if pairs else np.zeros((1, 0), np.int64)
            YY = np.stack([Y[:, i] * Y[:, j] for (i, j) in pairs], axis=1) if pairs else np.zeros((Y.shape[0], 0), np.int64)
            lin = ells @ Y.T.astype(np.int64)            # (4^d, 2^d)
            quad = 2 * (qs @ YY.T)                        # (2^m, 2^d)
            expo = (lin[:, None, :] + quad[None, :, :]) % 4  # (4^d, 2^m, 2^d)
            expo = expo.reshape(-1, Y.shape[0])
            # WLOG exponent at y = 0 is 0 (global phase): ell, q give expo[...,0] = 0 already.
            for a_bits in itertools.product([0, 1], repeat=len(nonpiv)):
                a = np.zeros(n, dtype=np.uint8); a[nonpiv] = a_bits
                Xa = (X + a) % 2
                idx = Xa @ (1 << np.arange(n - 1, -1, -1))
                V = np.zeros((expo.shape[0], D), dtype=np.complex64)
                V[:, idx] = I4[expo] / math.sqrt(2 ** d)
                out.append(V)
    S = np.concatenate(out)
    return S


def T_state(n):
    t = np.array([1, np.exp(1j * np.pi / 4)]) / math.sqrt(2)
    v = np.array([1.0 + 0j])
    for _ in range(n):
        v = np.kron(v, t)
    return v.astype(np.complex64)


def W_state(n):
    v = np.zeros(2 ** n, dtype=np.complex64)
    for i in range(n):
        v[1 << i] = 1 / math.sqrt(n)
    return v


def orth_matrix(Stab, fam, tol=1e-5):
    """(N, s) boolean: <W, s_j> == 0."""
    return np.abs(Stab.conj() @ fam.T) < tol


def full_support_phases(n):
    X = np.array(list(itertools.product([0, 1], repeat=n)), dtype=np.int64)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    out = []
    for ell in itertools.product(range(4), repeat=n):
        if ell[0] != 0 and False:
            pass
        lin = X @ np.array(ell)
        for q in itertools.product([0, 1], repeat=len(pairs)):
            e = lin.copy()
            for b, (i, j) in zip(q, pairs):
                if b:
                    e = e + 2 * X[:, i] * X[:, j]
            out.append(I4[e % 4] / math.sqrt(2 ** n))
    return np.array(out, dtype=np.complex64)


def greedy(Stab, cands, alive, label, max_steps=40):
    """Pick candidates greedily to minimise the number of surviving certificates. alive: bool over Stab rows."""
    chosen = []
    alive = alive.copy()
    for step in range(max_steps):
        if not alive.any():
            break
        O = orth_matrix(Stab[alive], cands)  # (n_alive, n_cand)
        counts = O.sum(axis=0)
        j = int(np.argmin(counts))
        chosen.append(j)
        alive[np.nonzero(alive)[0]] = O[:, j]
        print(f"    {label}: step {step + 1}: chose candidate {j}, survivors {int(alive.sum())}")
    return chosen, alive


if __name__ == '__main__':
    t0 = time.time()
    for n in (1, 2, 3, 4):
        D = 2 ** n
        Stab = stabilizer_states(n)
        N = Stab.shape[0]
        expected = 2 ** n * math.prod(2 ** j + 1 for j in range(1, n + 1))
        print(f"\n================ n = {n}: {N} stabilizer states (expected {expected}), log2 N = {math.log2(N):.2f}, "
              f"n^2/2 = {n * n / 2}   [{time.time() - t0:.1f}s]")
        assert N == expected
        # sanity: distinct rays
        G = np.abs(Stab.conj() @ Stab.T)
        assert (np.abs(np.diag(G) - 1) < 1e-5).all()
        assert ((G > 1 - 1e-5).sum(axis=1) == 1).all(), "duplicate rays"

        # ---- 1. lemma
        bound = (D - 1) / (2 * D)
        O_ss = G < 1e-5  # orthogonality among stabilizer states
        frac_stab = O_ss.mean(axis=1)
        T = T_state(n); Wn = W_state(n)
        fr_T = (np.abs(Stab.conj() @ T) < 1e-5).mean()
        fr_W = (np.abs(Stab.conj() @ Wn) < 1e-5).mean()
        R = rng.normal(size=(50, D)) + 1j * rng.normal(size=(50, D))
        fr_R = (np.abs(Stab.conj() @ R.T) < 1e-5).mean(axis=0).max()
        print(f"  Lemma: Pr_s[<W,s>=0] <= (D-1)/(2D) = {bound:.4f}.  max over stabilizer W: {frac_stab.max():.4f}; "
              f"T^n: {fr_T:.4f}; W_n: {fr_W:.4f}; random W: {fr_R:.4f}")
        assert frac_stab.max() <= bound + 1e-9 and fr_T <= bound and fr_W <= bound

        # ---- 2. random families
        print("  Random families of s uniform stabilizer states (200 trials each): fraction with S^perp ∩ Stab = {} / "
              "with no stabilizer W _|_ S, <W,T^n> != 0")
        aliveT0 = np.abs(Stab.conj() @ T) > 1e-5
        first_any, first_T = None, None
        for s in range(1, 2 * n * n + 3):
            hits_any = hits_T = 0
            for _ in range(200):
                fam = Stab[rng.choice(N, size=s, replace=False)]
                O = orth_matrix(Stab, fam)
                surv = O.all(axis=1)
                hits_any += int(not surv.any())
                hits_T += int(not (surv & aliveT0).any())
            if hits_any and first_any is None:
                first_any = s
            if hits_T and first_T is None:
                first_T = s
            if s <= 3 or hits_any or hits_T:
                print(f"    s = {s:2d}: {hits_any / 200:.3f} / {hits_T / 200:.3f}")
            if hits_any == 200:
                break
        print(f"  first s with a certificate-free random family: any-target {first_any}, target T^n {first_T}")

        # ---- 3. greedy
        print("  Greedy families:")
        ch, _ = greedy(Stab, Stab, np.ones(N, dtype=bool), "s*(n) [S^perp avoids all stabilizer states]")
        print(f"  => s*({n}) <= {len(ch)}")
        chT, _ = greedy(Stab, Stab, aliveT0, "s_T(n) [no W _|_ S with <W,T^n> != 0]")
        # check T^n not in span of the chosen family
        fam = Stab[chT]
        c, res, rk, _ = np.linalg.lstsq(fam.T, T, rcond=None)
        dist = np.linalg.norm(fam.T @ c - T)
        chi_known = {1: 2, 2: 2, 3: 3, 4: 4, 5: 6, 6: 7}
        print(f"  => s_T({n}) <= {len(chT)}; T^n in span of that family? dist = {dist:.2e}; known chi(T^{n}) = {chi_known[n]}")
        if n >= 2:
            FS = full_support_phases(n)
            alive0 = np.abs(Stab[:, 0]) > 1e-5
            ch0, _ = greedy(Stab, FS, alive0, "s_0(n) [full-support phases; no W _|_ S with W(0) != 0]")
            fam0 = FS[ch0]
            delta = np.zeros(D, dtype=np.complex64); delta[0] = 1
            c, res, rk, _ = np.linalg.lstsq(fam0.T, delta, rcond=None)
            dist0 = np.linalg.norm(fam0.T @ c - delta)
            fs_known = {2: 2, 3: 4, 4: 4}
            print(f"  => s_0({n}) <= {len(ch0)}; delta_0 in span? dist = {dist0:.2e}; known fs_{n} = {fs_known[n]}")

        # ---- 4. exact thresholds for sizes <= 3 (n <= 3).  Any-target: WLOG s_1 = |0^n> (Clifford transitivity).
        #         T-target: the WLOG is invalid (T^n is not Clifford-invariant); exhaustive over all pairs only.
        if n <= 3:
            i0 = int(np.argmax(np.abs(Stab[:, 0]) > 1 - 1e-5))
            R0 = O_ss[:, i0]
            print(f"  Exact any-target (WLOG s_1 = |0^n>): survivors after 1 state: {int(R0.sum())}")
            best2 = (R0[:, None] & O_ss).sum(axis=0).min()
            Of = O_ss.astype(np.float32)
            best3 = 10 ** 9
            for j2 in range(N):
                R2 = R0 & O_ss[:, j2]
                best3 = min(best3, int((R2.astype(np.float32) @ Of).min()))
            print(f"    size 2: min survivors = {best2};  size 3: min survivors = {best3}")
            print(f"    => s*({n}) = {'2' if best2 == 0 else ('3' if best3 == 0 else '>= 4')}")
            # T-target, all pairs
            RT = aliveT0.astype(np.float32)
            bestT2 = 10 ** 9
            for j1 in range(N):
                R1 = (aliveT0 & O_ss[:, j1]).astype(np.float32)
                bestT2 = min(bestT2, int((R1 @ Of).min()))
            print(f"  Exact T-target over all pairs: min survivors = {bestT2} "
                  f"(every pair has a T-certificate: {bestT2 > 0}; chi(T^{n}) = {chi_known[n]})")
        print(f"  [{time.time() - t0:.1f}s]")
