# Step 2 numerics: stress tests for nonclassical quadratic phases over F_2

**Verdict: 8/8 PASS. No counterexamples found.** Fixed seed 20260731 (offsets +1..+6 per test). Exact enumeration over all 2^n points throughout; canonical values handled as exact integers mod 4 (Q = alpha + k/4, k in Z_4), so Tests 3-4 are exact integer verifications, not floating-point ones. Total runtime ~10 s.

Scripts: `step2_lib.py`, `step2_tests1to4.py`, `step2_tests5to6.py`, `step2_test7_magic.py`, `step2_test8_cluster.py` (all in this scratchpad directory).

## Test 1 — Gauss bound: PASS
- Parameters: n = 6..12, 300 random Q per n (2100 trials).
- |E_z f_Q| <= 2^(-rho/2) held in all trials. Worst margin (bound - |S|): **-5.6e-17**, i.e. equality is attained exactly (machine precision); never exceeded beyond rounding.
- Ratio r = |E f_Q| * 2^(rho/2): max deviation from {0,1} was **4.4e-16**. Empirical distribution of round(r): {1: 1440, 0: 660}. So r is always in {0,1} — the Gauss sum either vanishes or saturates the bound exactly, consistent with Test 2.

## Test 2 — Exact Fourier sparsity: PASS
- Parameters: n in {6,8,10,12}, 300 trials each (1200), threshold 1e-9, normalization f_hat(a) = E_z f(z)(-1)^{<a,z>} (Parseval checked: worst |sum|f_hat|^2 - 1| = 4.4e-16).
- All three claims held in every trial:
  1. nnz(f_hat) = 2^rho exactly;
  2. every nonzero coefficient has modulus 2^(-rho/2), worst deviation **5.6e-17**;
  3. support is exactly one coset of rowspace(B) = (ker B)^perp (set equality of bitmasks after XOR by one support point).
- Off-support coefficients were exactly 0.0 in floating point (largest "zero" = 0.0e0) — the threshold 1e-9 is not doing any work.

## Test 3 — Additivity / carry rule: PASS
- Parameters: n in {6,8,10,12}, 300 random pairs each (1200); all comparisons exact (integer k mod 4 at all 2^n points).
- Canonical addition with carry rule alpha''=alpha+alpha', m''=m XOR m', d''=d XOR d', **l''=l XOR l' XOR (d AND d')** reproduced the pointwise sum Q+Q' exactly at every point in every trial.
- Independently, canonical parameters recovered from the pointwise sum by finite differences (alpha from Q(0); d,l from Q(e_a); m from second differences) matched the carry-rule prediction, and B(Q+Q') = B(Q)+B(Q') over F_2 in all trials.

## Test 4 — Pseudometric: PASS
- Parameters: n in {6,8,10,12}, 300 random triples each (1200). Differences computed pointwise and refit to canonical form (fit always succeeded — differences of nonclassical quadratics are again nonclassical quadratics; also B(Q-Q') = B(Q)+B(Q') verified every time).
- rho(Q-Q'') <= rho(Q-Q') + rho(Q'-Q'') always. Minimum slack observed: **1** (the inequality was never tight with equality in 1200 random triples; for generic full-rank B's the LHS saturates near min(n, ...) while the RHS is ~2n-ish, so tightness requires structured inputs — not a red flag).

## Test 5 — Approximate Parseval / rigidity: PASS
- Parameters: (n,R,N) = (10,6,5) and (12,8,8); 25 greedily built R-separated systems each (pairwise rho(Q_i - Q_j) >= R verified by construction), 10 random complex c per system, plus 2 structured c.
- (10,6,5), eps = (N-1)2^(-R/2) = 0.5: max |‖f‖² - ‖c‖²| / (eps ‖c‖²) = **0.158**; max Gram off-diagonal 0.0884 (per-pair bound 2^(-3)=0.125); max |lambda-1| = 0.121 <= eps (ratio 0.24); min Gram eigenvalue 0.879; numerical rank always N=5.
- (12,8,8), eps = 0.4375: max ratio **0.097**; max off-diagonal 0.0442 (bound 0.0625); max |lambda-1| = 0.083 (ratio 0.19); min eigenvalue 0.928; rank always 8.
- Bound comfortably satisfied; the Gershgorin-type factor (N-1) is quite loose in practice (random signs cancel).

## Test 6 — Uncertainty / support lower bound: PASS
- Same systems and c draws as Test 5 (plus all-ones and z=0-phase-aligned structured c).
- Pr_z[|f| > 1e-9] >= ‖c‖²/(2‖c‖₁²) always. Max (lower bound)/(observed support): **0.188** at (10,6,5), **0.109** at (12,8,8) — the bound is loose by a factor >= ~5, mainly because random superpositions are nonzero a.e.: min observed support fraction was 1.000 (n=10) and 0.922 (n=12). No c we tried (random or structured) got close to saturating; making it tight would need coefficient vectors engineered against a specific system.

## Test 7 — Magic phase P_T(z) = |z|/8: PASS (bound holds; not tight)
- Bound: max_Q |<e(P_T), e(Q)>| <= (3/4)^(n/4).
- **Exhaustive** check over ALL nonclassical degree-<=2 Q for n = 1..4: true max = cos(pi/8)^n = 0.9239, 0.8536, 0.7886, 0.7286, each strictly below the bound 0.9306, 0.8660, 0.8059, 0.7500. Maximizers are product-form (m = 0; e.g. Q = 0, and d-flips per variable tie since q_a in {0, 1/4} both give per-variable factor cos(pi/8)).
- n = 8..12: 5000 random Q per n gave max 0.204, 0.149, 0.089, 0.070, 0.045 (random Q have high rho, hence tiny correlation). Greedy local search (25 restarts including Q=0 and product starts, single-bit flips over m, l, d; classical d=0 family and full family separately): best found = **cos(pi/8)^n exactly** at every n (0.5308, 0.4904, 0.4531, 0.4186, 0.3867), attained at Q = 0 / product-form Q; ratio to bound 0.944, 0.937, 0.930, 0.923, 0.917.
- Two observations for the paper: (i) the bound (3/4)^{n/4} = 0.93060^n appears NOT tight — everything found matches cos(pi/8)^n = 0.92388^n, consistent with multiplicativity of stabilizer fidelity for T-states; if a matching lower bound is claimed anywhere, it should be cos(pi/8)^n, not (3/4)^{n/4}. (ii) Methodological caution: naive hill-climbing from random starts got stuck at local maxima as low as 0.24 (n=8) — far below Q=0; the structured starts were essential. Q = 0 is itself a strict local max (all single flips non-increasing).

## Test 8 — Cluster decomposition sanity: PASS
- Parameters: n = 12, 200 trials. Two clusters of 3 phases: Q_i = Q*_l + delta_i with B(delta_i) = u u^T (+ v v^T), so within-cluster rho <= 2 (max observed 2, one delta = 0 per cluster); centers separated by rho(Q*_1 - Q*_2) >= 10, giving across-pair rho >= 6 (min observed 8). Random complex c.
- (a) Exact decomposition f = sum_l e(Q*_l) g_l with g_l = sum_i c_i e(delta_i): max pointwise error **7.9e-15** over all trials.
- (b) Sparsity: nnz(g_hat_l) <= sum_i 2^{rho(Q_i - Q*_l)} always; min slack **0**, i.e. the bound is attained exactly (supports of the three delta-spectra can be disjoint), so the sparsity bound is sharp as stated.
- (c) Cross-cluster bound |<e(Q*_1)g_1, e(Q*_2)g_2>| <= ‖g_hat_1‖₁ ‖g_hat_2‖₁ 2^(-R/2): holds with R = rho(Q*_1 - Q*_2) (max ratio to bound 0.254). Informationally it also held with R = min across-pair rho (max ratio 0.156), but note the provable form uses rho(Q*_1 - Q*_2) (each cross term is a linear-character twist of e(Q*_1 - Q*_2), and linear twists don't change B); rho(Q*_1 - Q*_2) can be as small as R_across - 4 in general, so the paper should state which R it means.

## Caveats
- All floating-point checks used tolerance 1e-12 for bound violations and 1e-9 for support thresholds; no threshold tuning was needed (observed deviations are at machine precision, ~1e-16).
- Trials exceed the requested 200 per test everywhere (300 per n for Tests 1-4). Runtime was not a constraint (~10 s total), so no test was downsized.
- Tests 3-4 compare canonical values as exact integers mod 4, so those PASSes are exact, not approximate.
