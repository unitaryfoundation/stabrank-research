# Exact quadratic-phase decompositions: research program

**DECISION 2026-07-31 (supersedes the original framing below):** Problem 6.1 of the Quantum
paper is dropped as the research target and removed from the tex note entirely. Critical
assessment: its main consumer (stabilizer rank) is already served to quadratic (MT24), the
frank-vs-rank route is provably capped at quadratic (our calibration), it has no second
consumer, and the exact regime is fragile. The two objectives going forward:

1. **Certificate lemma / exact structure theory at degree two** (interesting as additive
   combinatorics in its own right; concrete milestone: first super-linear bound for AND
   against quadratic phases — n²/4 via any quadratic sparsity-vs-rank statement; MT24's
   method provably cannot touch AND).
2. **The clustered regime** (unbounded stakes: all exponential-type lower bounds — QUP,
   post-quadratic stabilizer rank — live here by Thm 8 of the note; atomic case =
   anti-correlation of e(P_T) against a single twisted-linear object e(Q)g).

Historical program notes below (§1–§4c) retained for reference; "Problem 6.1" framing in
them is obsolete.

---

*Working notes, 2026-07-31. Synthesized from a deep-read of Sanyal (ToC 2019) + TWXZ (FOCS 2013)
and a literature sweep through July 2026. Detailed agent reports: `sanyal-notes.md`,
`literature-sweep.md` (session scratchpad copies; key content reproduced here).*

## 1. Status of the landscape (what is and isn't known)

- **Exact stabilizer rank of |T⟩^⊗n is already Ω̃(n²)** — Mehraban–Tahmasbi (STOC 2024,
  arXiv:2305.10277), Theorem 1.1: χ_δ(|T⟩^⊗m) = Ω(m²/polylog m) for all 0 < δ < 1, and the
  δ = 0 case holds for any (qubit) magic state. Probabilistic proof (Haar concentration +
  magic-state teleportation + LKS18 Clifford/T trading); no structural content.
- **MT Theorem 1.4** resolves Williams's super-linear-for-P question: the mod-8 indicator
  M(x) = 1{|x| ≡ 0 mod 8} needs Ω̃(n²) terms in any (even constant-ℓ₂²-error) decomposition
  into quadratic phases. Equivalently: for P_T = |x|/8, frank₃(e(P_T)) = Ω̃(n²) = Ω̃(rank₃(P_T)²).
  So Problem 6.1's quadratic strengthening is **true for the motivating family** — evidence, and
  no counterexample to the general statement exists anywhere.
- **Nobody has attempted a higher-order Sanyal.** Citation sweep of Sanyal's paper: all citing
  work stays in linear Fourier analysis; my Quantum 2022 paper is the only one posing the
  higher-order question.
- **QUP for AND**: still open, still n/2 (Lovett/Williams via Chevalley–Warning); provably
  untouchable by stabilizer-rank methods (AND has stabilizer rank 1).
- **Ceiling of this framework**: rank₃(P) ≤ n always, so frank₃ ≥ rank₃² can never give more
  than n². Matches PSV §1.5: techniques that work for arbitrary Γ(q₁,…,q_r) cap at what the
  rank-comparison allows. Super-quadratic requires leaving this framework.
- **What a general d = 3 Sanyal theorem would still buy** (i.e., why do it although the qubit
  quadratic bound is known):
  1. **Qudit magic states, p = 3 and p > 3**: MT's method is qubit/T-orbit-specific (uses
     |⟨0|T⟩| = |⟨1|T⟩| and the Clifford orbit of T). A structural frank₃ ≥ rank₃² over F_p +
     my Prop. 4.2/3.10 (rank₃ of the qudit magic cubic = Ω(n)) ⇒ **first quadratic exact
     bounds for qudit magic states** — a genuinely new theorem.
  2. A structural/explicit proof of the qubit n² (currently only counting).
  3. Quadratic bounds for *every* explicit cubic phase function (Williams-model lower bounds
     for a whole class of functions in P, not one family).
  4. With my Section 5 machinery (Claim 5.1 replacement pending), quadratic bounds for
     full-space stabilizer decompositions in all prime dimensions.
- **Exact-vs-approximate caution** (Lovitz–Steffan, Quantum 2022): there are product states with
  exponential exact rank but O(1) approximate rank. Exact sparsity is fragile in general; a d = 3
  Sanyal analogue must genuinely use exactness (or the polynomial-phase structure), not norms alone.

## 2. Anatomy of Sanyal's proof (d = 2)

Two independent components:

**(A) Certificate lemma** (TWXZ Lemma 30 + ‖f̂‖₁ ≤ √s): sparsity s ⟹ f constant on an affine
subspace of codimension O(√s). Proof: greedy "folding" (restricting to χ_β = b merges Fourier
coefficient pairs along cosets of {0,β}); Parseval boosts the top coefficient, the ±-balance
identity f·f = 1 (autocorrelation) forces ℓ₁ decay. **This is the sole supplier of the √.**

**(B) Amortized NADT procedure**: repeatedly pick the sparsest-heavy leaf, pay O(√s⁽ⁱ⁾) parity
queries (via A), destroy ≥ s⁽ⁱ⁾/2 spectral classes (rigidity: a constant restriction forces
coefficients to pair up mod the queried span); a Gur–Tamuz uncertainty principle keeps leaves
sparse-rich (s⁽ⁱ⁾ ≥ ℓ²/s); telescoping harmonic sum ⟹ dim = O(√s log s).

Audit result: Boolean-valuedness is never really used (unimodularity suffices — μ₈ values are
fine, up to a fixable complex-alignment loss in folding). Coefficient granularity is never used.
What is used constantly: **orthonormality/Parseval/uniqueness of the expansion**, the **group
structure** of the spectrum, **exact equidistribution** of independent parities.

## 3. What transfers to quadratic phases, what breaks

Setting: dictionary = {e(Q)}, Q nonclassical of degree ≤ 2 (these form an abelian group under
addition — multiplicative bookkeeping survives). frank₃ = min #terms; rank₃(P) = min r with
P = Γ(Q₁,…,Q_r).

**Transfers wholesale:** the NAQDT ("non-adaptive quadratic decision tree") = rank₃ equivalence
(easier than d = 2 — it's definitional, no uniqueness needed); coset/class bookkeeping mod the
queried subgroup; monotonicity of frank₃ under affine restriction; the entire amortization
arithmetic of (B).

**Three load-bearing walls, all rooted in non-orthogonality / non-uniqueness:**

- **W1 (uncertainty principle).** Is a nonzero k-term quadratic-phase combination nonzero on
  ≥ 1/poly(k) of the points? Open. (Gur–Tamuz's proof needs "multiply by the heaviest character"
  — meaningless without unique coefficients.)
- **W2 (rigidity/merging).** "Restriction constant ⟹ classes pair up" is **false** in general:
  Gauss-sum identities give constant functions k-term quadratic-phase decompositions with no two
  phases congruent mod a given subgroup. Plausibly true when all pairwise rank(Q_i − Q_j) are
  large (then the Gram matrix is 2^{−R/2}k-close to identity ⟹ approximate Parseval + rigidity).
- **W3 (certificate lemma, the √-supplier).** "frank₃ = k ⟹ P constant on a common level set of
  O(√k) quadratics." The O(k) version is trivial (restrict to a common level set of all the Q_i).
  The √k version needs an ℓ₁-type bound on minimal decompositions — blocked by exactly the same
  non-orthogonality.

**Single identified crux:** W1–W3 all become (approximately) true if the decomposition is
*regular* — pairwise rank(Q_i − Q_j) ≥ C log k. Known regularization has superpolynomial cost.
So the key new lemma to aim for:

> **Crux Lemma (minimality ⟹ structure).** In a minimal (or near-minimal) exact quadratic-phase
> decomposition, low-rank pairs can be eliminated at polynomial cost — i.e., wlog the phase
> differences Q_i − Q_j are either *low*-rank in a controlled cluster sense (see §4) or have
> rank ≥ C log k.

## 4. Proposed attack: two-scale (cluster) bookkeeping

The merging identity that makes clusters natural: if Q_i − Q_j = q + ℓ with rank(q) = ρ (small),
then e(Q_j) = e(Q_i)·e(q + ℓ), and e(q + ℓ) is a function of ρ linear forms, hence has Fourier
sparsity ≤ 2^ρ over *characters*. So

  c_i e(Q_i) + c_j e(Q_j) = Σ_{≤ 2^ρ terms} c' e(Q_i + linear).

⟹ **Cluster the terms by quadratic part modulo low-rank**: within a cluster, all phases share a
quadratic part up to (low-rank quadratic + linear) — the cluster behaves like a *linear* Fourier
object twisted by one quadratic phase, where Sanyal/TWXZ applies verbatim. Across clusters,
pairwise differences have high rank — Gauss sums make the clusters quasi-orthogonal, restoring
approximate Parseval/rigidity/equidistribution at scale 2^{−R/2}·k.

This mirrors the factor/σ-algebra decompositions of higher-order Fourier analysis, but in an
*exact-sparsity* regime that appears untouched in the literature.

Plan, in order:

1. **Calibration (low risk, do first).** Build a d = 3 "address-function analogue": explicit P
   with rank₃(P) = r and frank₃(e(P)) = Õ(r²). Confirms the conjecture's shape (quadratic is the
   right target — it's tight at d = 2 via the address function), stress-tests definitions
   (nonclassical vs classical dictionary!), and is a small publishable observation. Candidate:
   quadratic-addressed address function, or a tensor-power construction interpolating |x|/8.
2. **Cluster structure lemma.** Formalize the clustering; show every exact decomposition can be
   rewritten (poly cost) as few quasi-orthogonal clusters, each a character-sum twisted by one
   quadratic phase. This is the Crux Lemma in constructive form.
3. **W3 via clusters.** Run TWXZ folding *within* clusters (legal: linear objects) and Gauss-sum
   quasi-orthogonality *across* clusters to prove the certificate lemma, first with any o(k)
   bound, then √k. Even "frank₃ = k ⟹ constant on a common level set of o(k) quadratics" is new
   and, fed into the amortization, likely already gives a super-linear frank₃ vs rank₃ bound.
4. **Approximate-uncertainty (W1) for regular families** via equidistribution of high-rank
   quadratic tuples (Green–Tao / Kaufman–Lovett; losses are now polynomial post-Milićević /
   Cohen–Moshkovitz / Janzer).
5. **Assemble** Sanyal's amortization with the ε-versions of Prop 3.2 / Lemmas 3.3–3.4.
6. **Separately (my Section 5 bottleneck):** replace Claim 5.1 to handle affine-subspace-supported
   stabilizer states past r = n/2 — iterative peeling by codimension, where low-dim H_i are
   killed by cheap restrictions (Lemma 3.11 cost p each) and high-dim H_i enter the frank
   machinery. Needed to convert frank₃ ≥ rank₃² into stabilizer-rank statements beyond the
   full-space dictionary.

Fallback targets if the program stalls: (i) the p > 3 case first — the magic cubic is *classical*
there, so classical bias-rank tools (Haramaty–Shpilka etc.) apply and MT gives nothing; (ii) prove
the certificate lemma only for decompositions arising from stabilizer states (extra structure:
affine supports, Z₄-valued forms); (iii) exact-regime algebraic route: Chevalley–Warning + Williams's
poly-time point counting on quadrics (SOSA 2018) — the only tools that have ever produced *exact*
bounds in this model, and the existing n/2 proof visibly factors through rank₃, inviting a
refinement that separates frank from rank.

## 4b. RESULT (2026-07-31): the calibration theorem — step 1 of the plan is done

**Construction (quadratic address function).** r = 2^t, blocks y^{(i)} ∈ F₂^{2k} (disjoint),
q_i = standard rank-2k symplectic quadratic on block i, F(x,y) = (−1)^{q_x(y)}, n = t + 2kr.

**Theorem (proved, gap-free; write-up in `calibration-lower-bound.md`).**
min(r, k/2) ≤ rank₃(F) ≤ r + t, where rank₃ = HHL Definition 7.1 with d = 3 (cite, don't
reprove). With k = 2r: rank₃(F) = r + O(log r) = Θ(√n), while frank₃(F) ≤ r² (explicit
classical-phase decomposition, `calibration-upper-bound.md`). Since F = e(P), P = ι(q_x(y)):
**any universal bound frank₃ ≥ g(rank₃) has g(ρ) ≤ (ρ + log ρ)² — quadratic is the ceiling
for Problem 6.1 at d = 3**, matching Sanyal's tight shape at d = 2.

Proof skeleton that worked: (i) Tao–Ziegler canonical form at p=2, d=2 — depth-1 terms are
per-coordinate (d_a/4)|z_a|; (ii) fiber restriction: pure-y quadratic parts M_j and depth-1
vectors d_j are x-independent; (iii) per-fiber ℤ₄-character expansion of Γ (extension-by-zero
à la Lemma 3.13) gives α(x') with correlation ≥ 4^{−s}; (iv) twisted Gauss sum: squaring shows
the i^{e_i|y_i|} twists contribute exactly a diagonal form Diag(D(ε)), only parities ε = α mod 2
survive ⟹ rank(B_{q_{x'}} + Φ(ε(x'))) ≤ 4s with Φ **F₂-linear and fiber-independent**;
(v) dependency argument: s+1 vectors ε(x') ∈ F₂^s are dependent, Φ cancels, disjoint-block rank
additivity gives 2k ≤ 4s. The feared ℤ₄-module machinery and uncontrolled corrections N(α)
evaporate — the corrections are diagonal, linear in ε, and cancel instead of needing bounds.

**Numerics (`calibration-upper-bound.md` + 4 scripts in scratchpad).** Decomposition verified
exactly (integer arithmetic) for (t,k) ∈ {(1,1),(2,1),(2,2),(3,1)} up to 2^19 points; the r²
phases are linearly independent; no sub-r² decomposition found by any search. Bonus **Lemma 3**:
any (−1)^P with deg P ≥ 3 needs ≥ 4 classical quadratic phases (so t=1 classical minimum is
exactly 4); exhaustive nonclassical search gives frank₃ ≥ 3 at (t,k)=(1,1), and the n=3 analog
(−1)^{z₀z₁z₂} needs exactly 4 nonclassical terms — nonclassical phases don't beat classical on
the smallest cubic instance.

**Novelty (prior-art check, `prior-art-check.md`).** No quadratic-query decision-tree model
exists in the literature; the family appears nowhere; closest prior is PSV §1.5 (arbitrary
functions of stabilizer functions, linear bound, one function, no matching upper bound). KLT
2016 (Russian, Math-Net.ru) improves d=2 constants only — retrieve before final claims.

**Referee-flagged weaknesses to address in a write-up:** self-contained appendix proving the
p=2, d=2 canonical form; constant 4s → 2s via Parseval; intermediate regime k ≪ r open
(is rank₃ = Θ(min(r,k))?); exact-regime only (fine by design).

**Open ends this creates:** (a) frank₃(F) = Ω(r²) matching lower bound for the family itself —
would need the certificate/cluster machinery (steps 2–3 of the plan), and the family is now the
natural test case for it; (b) the 3-vs-4 nonclassical gap at n = 5.

## 4c. RESULT (2026-07-31): step 2 — the regularity toolkit is proved; verification round done

All in `calibration/step2-regularity-toolkit.md` (proofs), `calibration-verification.md`
(adversarial referee of the calibration proof), `calibration/step2-numerics.md` + step2_*.py
(8/8 numerical stress tests, zero counterexamples).

**Proved (goes into the tex note):**
- Twisted form B(Q) = B_{M_Q} + Diag(d_Q), twisted rank ρ; additivity with the depth-1 carry
  rule (carry lands in L, invisible to B); ρ(Q−Q') is a pseudometric; ρ = 0 ⟺ deg ≤ 1.
- Gauss bound |E e(Q)| ≤ 2^{−ρ/2}; numerics: always exactly 0 or exactly 2^{−ρ/2}.
- Exact sparsity: e(Q) has exactly 2^ρ Fourier coefficients, all of modulus 2^{−ρ/2}, on one
  full coset of (rad B)^⊥. Key subtlety: the radical character γ is μ₄-valued a priori but
  {±1} on the radical since B(h,h) = Σd_a h_a = 0 there.
- Regular systems behave like characters: approximate Parseval (ε = (N−1)2^{−R/2}), rigidity/
  linear independence, uniqueness of separated decompositions (union-system hypothesis;
  honest caveat: silent about uniqueness up to character twists), uncertainty Pr[f≠0] ≥ 1/(2N).
- Cluster structure: any exact decomposition = Σ_ℓ e(Q*_ℓ)g_ℓ, g_ℓ Fourier-sparse
  (≤ |C_ℓ|2^{(|C_ℓ|−1)(R−1)}), representatives R-separated, cross-cluster quasi-orthogonality
  with the bound using ρ(Q*_ℓ − Q*_{ℓ'}) (NOT min across-pair — numerics flagged the distinction).
- Magic phase dichotomy: any R-separated exact decomposition of e(|x|/8) has
  N ≥ min(2^{R/2−1}+1, ½(4/3)^{n/2}). Exponential QUP-type bound unconditional under
  separation; also: no single quadratic phase equals the magic phase for any n ≥ 1.

**Referee outcome on the calibration proof: proved as stated.** Fixes to apply in the tex:
(1) Cor 7.3 quantifier: parametrize by ρ* = rank₃(P) ⟹ g(ρ*) ≤ ρ*², hence g(ρ) ≤ 4ρ² for all
ρ by monotonicity; (2) phrase as *constraining* Problem 6.1 (not negatively resolving — ω(rank)
still open); (3) cosmetic: Def 1.2 parenthetical type, missing |·| in Lemma 5.1 chain;
(4) add one-line remark why 4^{−s} beats literal Prop 3.10 (depth ≤ 1).

**Numerics-only findings (NOT for the tex, keep here):** the (3/4)^{n/4} correlation bound is
not tight — empirical max is exactly cos(π/8)^n (product maximizers; consistent with T-state
stabilizer-fidelity multiplicativity). Conjecture: max_Q |⟨e(P_T), e(Q)⟩| = cos(π/8)^n; proving
it would improve Thm 8's constant to ~1.0824^{−n}... i.e. base (1/cos²(π/8))^{1/2}. Local search
stalls badly without structured starts (Q = 0 is itself a strict local max). Approx-Parseval
Gershgorin factor (N−1) loose in practice (sign cancellation). Cluster sparsity bound attained
exactly (sharp).

**Still open after step 2 (the honest list, from the toolkit's §9):** no bound for clustered
decompositions; certificate lemma (anti-correlation of e(P_T) against twisted-linear objects
e(Q)g — Fact 8.0 is the g = character case; triangle inequality loses ‖ĝ‖₁); no regularization
procedure (merging leaves the pure-phase class); exact-only (no L² stability); no
affine-subspace/stabilizer-rank bridge yet.

## 5. Key sources

- Sanyal, *Fourier sparsity and dimension*, ToC 15(11), 2019. doi:10.4086/toc.2019.v015a011
- Tsang–Wong–Xie–Zhang, FOCS 2013, arXiv:1304.1245 (Lemma 30 = certificate; Prop 14, Lemma 16)
- Mehraban–Tahmasbi, STOC 2024, arXiv:2305.10277 (Thm 1.1 quadratic χ_δ; Thm 1.4 mod-8)
- Williams, CCC 2018, arXiv:1802.09121 (Lovett's n/2 for AND, App. A); Chen–Williams, CCC 2019
- FHH⁺14 Simons open problems (QUP, Hatami 2011)
- Peleg–Shpilka–Volk, Quantum 6:652 (2022), arXiv:2106.03214 (§1.4–1.5 mod-8 bridge, barriers)
- Lovitz–Steffan, Quantum 6:692 (2022), arXiv:2110.07781 (exact vs approximate collapse)
- Gowers–Wolf, GAFA 21 (2011), arXiv:1002.2209 (ℓ¹ quadratic decompositions — approximate only)
- Milićević / Cohen–Moshkovitz / Janzer: polynomial partition-rank vs analytic-rank
- Briët–Castro-Silva, arXiv:2505.13134 (near-optimal quadratic Goldreich–Levin, 2025)
- Arunachalam–Dutt, STOC 2025, arXiv:2408.06289 (inverse Gowers-3 for quantum states);
  Bu–Gu–Jaffe, arXiv:2508.15908 (quantum uniformity norms / Clifford hierarchy)
- Kalra–Sinha, Quantum (2026), arXiv:2503.04101 (Barnes Wall monotones, fidelity–rank tradeoffs)
- Bhowmick–Lovett, CCC 2015, arXiv:1412.4719 (nonclassical barrier — check every step against
  nonclassical Q_i)
