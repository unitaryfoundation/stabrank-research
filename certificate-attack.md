# Certificate lemma attack: level-set queries and forced additive structure

*Working notes, 2026-08-01. Status labels: [PROVED-HERE] = complete argument written below,
pending one independent verification pass; [SKETCH] = believed, argument outlined, not complete;
[OPEN] = the target. Notation as in the note (`note/quadratic-calibration-note.tex`): dictionary
= nonclassical degree-≤2 polynomials Q over F₂ⁿ, canonical form Q = α + ι(M_Q + L_Q) + ¼Σd_a|z_a|,
twisted form B(Q), twisted rank ρ(Q), Gauss bound, exact sparsity 2^ρ, rigidity for R-separated
systems (note Thm "separated systems behave like characters").*

**Goal (certificate lemma).** If f = Σ_{i=1}^N c_i e(Q_i) exactly, with |f| ≡ 1, show f is
constant on the joint level sets of s quadratics with s = o(N) (dream: Õ(√N)).

---

## 1. Step 1: the query machinery [PROVED-HERE]

**L1 (pencil expansion).** Let S be a quadratic with values in θ + ¼ℤ/ℤ. For v in that coset:

  1[S(z) = v] = ¼ Σ_{λ=0}^{3} e(λ(S(z) − v)).

*Proof.* S(z) − v ∈ ¼ℤ/ℤ ≅ ℤ₄; this is character orthogonality on ℤ₄. ∎

Moreover, mod degree ≤ 1: 2S has degree ≤ 1 (doubling kills the quadratic part; depth-1 falls
to ι(Σd_a z_a) — proved in the note's addition law), and 3S = −S ≡ S. So the pencil {λS}
contributes only B(S) or 0 to twisted forms: **B(λS) = (λ mod 2)B(S)**.

**Consequence.** Everything about joint level sets of queries S₁,…,S_s reduces to global
twisted Gauss sums over the module Λ := {Σ_j λ_j S_j : λ ∈ ℤ₄^s} (a subgroup of the quadratics
mod constants, |Λ| ≤ 4^s). Restriction to quadric level sets never leaves the toolkit.

**L2 (class structure / b-space bookkeeping).** Given queries S₁,…,S_s, partition the terms:
i ~ i′ iff Q_i − Q_{i′} ∈ Λ + (constants). Then on each atom A_b = {z : S_j(z) = b_j ∀j}:

  f|_{A_b} = Σ_{classes j} P_j(b) · e(Q_{rep_j})|_{A_b},

where P_j(b) = Σ_{i ∈ class j} c_i e(θ_i) χ_{λ_i}(b) is a k_j-term **character sum on ℤ₄^s**
(k_j = |class j|, λ_i ∈ ℤ₄^s the coordinates of Q_i − Q_{rep_j} in Λ). This is verbatim
Sanyal's class bookkeeping with value group ℤ₄^s in place of F₂^s. [Straightforward; the only
care point is choosing representatives when the S_j are module-dependent.]

**L3 (b-space uncertainty; Gur–Tamuz on any finite abelian group).** If p(b) = Σ_{t=1}^k a_t χ_t(b)
with distinct characters χ_t of a finite abelian group G and not all a_t zero, then
Pr_b[p(b) ≠ 0] ≥ 1/k.

*Proof.* WLOG |a₁| maximal; multiply by χ̄₁ (preserves zero set and k). Then
|a₁| = |E_b p χ̄₁| ≤ E[|p|·1_{p≠0}] ≤ (E|p|²)^{1/2} Pr[p≠0]^{1/2} = ‖a‖₂ Pr^{1/2}
≤ √k |a₁| Pr^{1/2}, using orthonormality (exact Parseval on G). Cancel and square. ∎

So the b-space half of Sanyal's engine (his Prop 3.2 + Lemma 3.3) is **unconditional** here.
The x-space half (atoms have near-uniform density; restricted class-phases near-orthogonal on
atoms) holds when classes are separated **modulo Λ**: min_{L∈Λ} ρ(Q_i − Q_{i′} + L) ≥ R for
cross-class pairs — by expanding atom indicators via L1 and applying the Gauss bound. [SKETCH —
the quantitative statement needs the same care as the note's Thm 6; expected to be routine.]

---

## 2. Step 2, regular branch: what unimodularity buys [PROVED-HERE, the session's main find]

**L4 (autocorrelation balance).** Suppose |f| ≡ 1 and f = Σ_{i=1}^N c_i e(Q_i), all c_i ≠ 0,
phases pairwise distinct mod constants. Let 𝒟 be the set of distinct nonzero difference classes
{Q_i − Q_j mod constants : i ≠ j}. Suppose the phase family {1} ∪ {e(D)}_{D∈𝒟} is C-linearly
independent (by the note's rigidity theorem this holds whenever the differences-of-differences
are separated: ρ((Q_i−Q_j) − (Q_k−Q_l)) ≥ R₂ for distinct classes, with |𝒟|·2^{−R₂/2} < 1).
Then expanding 1 = f·f̄ = Σ_{i,j} c_i c̄_j e(Q_i − Q_j) and equating coefficients:

  (a) ‖c‖₂² = 1 (exact Parseval — not approximate), and
  (b) for every nonzero class D: Σ_{(i,j): Q_i − Q_j ≡ D} c_i c̄_j e(θ_{ij}) = 0.

*Proof.* Group the N² terms of f·f̄ by difference class; linear independence forces each class
coefficient to match the expansion of the constant 1. ∎

**L5 (conjugate pairs are exactly orthogonal).** [PROVED-HERE] For any quadratic D:
⟨e(D), e(−D)⟩ = E e(2D) = e(2α_D) E (−1)^{ℓ_D(z)}, where ℓ_D(z) = Σ_a d_{D,a} z_a. Hence:
either d_D ≠ 0 and e(D) ⊥ e(−D) EXACTLY, or d_D = 0 (D classical mod const), in which case
−D ≡ D mod constants and the two classes coincide. (2D = 2α + ι(ℓ_D) by the addition law.)

**Theorem A (unimodularity forces additive structure) — CORRECTED after verification pass.**
[PROVED-HERE] Let |f| ≡ 1 admit an exact N-term decomposition, N ≥ 2, with all c_i ≠ 0 and
phases pairwise distinct mod constants. Then the phase system CANNOT be simultaneously:
  (i) Sidon on ordered pairs: D_{ij} ≡ D_{kl} mod constants ⟹ (i,j) = (k,l); and
  (ii′) separated off conjugates: ρ(D_{ij}) ≥ R₂ for all i ≠ j, and ρ(D_{ij} − D_{kl}) ≥ R₂
        for all pairs of distinct classes with D_{kl} ∉ {D_{ij}, −D_{ij}},
        where (N² )·2^{−R₂/2} < 1.

*Proof.* Under (ii′) the Gram matrix of {1} ∪ {e(D)}_{D∈𝒟} has off-diagonal entries bounded
by 2^{−R₂/2} except at conjugate-pair positions, where L5 gives EXACTLY 0 (a conjugate pair
of distinct classes forces d_D ≠ 0 by L5). The rigidity proof (Gershgorin on the Gram matrix)
uses only these inner-product bounds, so {1} ∪ {e(D)} is linearly independent. L4 then gives
per-class cancellation; under (i) each class holds one ordered pair, so some c_i c̄_j = 0 —
contradiction. ∎

**Why the correction was needed (recorded honestly).** The original hypothesis (ii) demanded
separation of ALL differences-of-differences — unsatisfiable: conjugate classes always sit at
twisted-rank distance ρ(2D) = 0, since doubling kills the quadratic part. The repair is not a
weakening but a sharpening: the offending pairs are exactly orthogonal (L5), which is stronger
than separated. The contrapositive is unchanged: every exact multi-term decomposition of a
unimodular function contains a cluster (some ρ(D_{ij}) < R₂), an approximate parallelogram
(ρ(D_{ij} − D_{kl}) < R₂ for a non-conjugate class pair), or a Sidon violation (an exact
parallelogram).

**Contrapositive, plainly:** every exact quadratic-phase decomposition of a unimodular function
(with more than one term) contains either
  • a **cluster** (two terms whose difference has low twisted rank — including the degree-≤1
    "same quadratic part" case), or
  • an **approximate parallelogram**: (i,j) ≠ (k,l) with ρ((Q_i−Q_j) − (Q_k−Q_l)) small,
    i.e. genuine additive structure in the phase system.

Sanity checks: the r² decomposition of the calibration function has exact parallelograms
(Q₁−Q₃ = Q₂−Q₄ = q₀−q₁ at t=1) AND rank-0 differences (Q₁−Q₂ = ι(x)); Gauss-sum identity
decompositions of (−1)^q are entirely clustered. No known decomposition violates Theorem A. ✓

**Hand verification of L4(b) on the t=1 calibration example.** f = ½[(−1)^{q₀} + (−1)^{x+q₀}
+ (−1)^{q₁} − (−1)^{x+q₁}], c = (½,½,½,−½), ‖c‖₂² = 1 ✓ (a). Nonzero difference classes and
their coefficient sums:
  • D = ι(x): pairs (1,2) and (3,4): ¼ + (½·(−½)) = ¼ − ¼ = 0 ✓
  • D = ι(q₀+q₁): pairs (1,3) and (2,4): ¼ + (½·(−½)) = 0 ✓
  • D = ι(q₀+q₁+x): pairs (1,4) and (2,3): −¼ + ¼ = 0 ✓
(conjugate classes symmetric). Every nonzero class cancels — and each cancellation happens
across a parallelogram pair, exactly the mechanism Theorem A says must be present. The example
satisfies unimodularity *because of* its additive structure, not despite it.

**Why this matters.** This is the exact-regime seed of a Balog–Szemerédi–Gowers-type argument:
unimodularity *forces* the phase multiset to be additively non-generic. Iterating (every
"difference-collision-free and separated" sub-configuration is forbidden) should force
macroscopic additive structure — many parallelograms ⟹ the phases correlate with a coset of a
small subgroup of the quadratics group ⟹ few clusters/low-dimensional Λ-structure. This is the
missing bridge between "arbitrary decomposition" and the structured decompositions our two
theorems handle. It is also exactly the quadratic analogue of the role TWXZ's Prop 14
(autocorrelation) plays in the linear proof.

---

## 3. Step 2, both branches assembled [SKETCH]

Regular branch (all relevant systems separated): approximate Parseval gives ‖c‖₁ ≤ √(2N) —
the analogue of Sanyal's Claim 2.3. Folding: query S = Q_{i*} − Q_{j*} for the two heaviest
terms; on each of the 4 level sets the pair merges with relative phase ω₄^λ, and on at least
one branch alignment within π/4 gives |merged| ≥ |c_{i*}| + cos(π/4)|c_{j*}| — a TWXZ Phase-1
boosting step with constant-factor loss. [SKETCH]

**Phase-2 engine identified (2026-08-01, after the verification pass).** [SKETCH, promising]
Note first a consequence of Theorem A: for unimodular f, a separated system can NEVER be Sidon
— exact parallelograms must exist, i.e. in the regular branch the difference classes have
multiplicity. Now query S = D_{i*j*}. Which pairs merge on the level sets of S? Pair (i,j)
merges iff D_{ij} ∈ {λS mod constants}: λ = 2 is impossible in the regular branch (2S has
ρ = 0 < R), so the merging pairs are EXACTLY the class of S (λ=1) and its conjugate class
(λ=3) — i.e. one query simultaneously merges the heaviest pair AND all of its parallelogram
partners, and nothing else. Moreover L4(b) says the class coefficient sum vanishes:
Σ_{class} c_i c̄_j e(γ_{ij}) = 0. So the heaviest product c_{i*}c̄_{j*} is cancelled within
its own class by the partners — on the branch where we align the heaviest pair positively,
the partners are in aggregate anti-aligned. This is structurally identical to the P₊/P₋
balance that drives TWXZ's Phase-2 ℓ₁-decrement (their Prop 14 ⟹ aligned mass = anti-aligned
mass ⟹ every fold destroys ℓ₁ proportional to the top coefficient). The pieces of a
conditional certificate theorem for separated systems are therefore all present:
  Phase 1 (boost top coefficient via ℓ₁ ≤ √(2N) and aligned merges),
  Phase 2 (ℓ₁ decrement via class balance),
  and the merge bookkeeping is CLASS-wise (each query kills a whole difference class).
To be written carefully: atom-relative inner products (regularity errors per round), the ℤ₄
four-branch recursion (certificate must determine f on every branch), and how separation
degrades as queries accumulate (each query adds elements to Λ; cross-class separation must be
re-checked modulo the growing Λ — this is where the cluster branch can be triggered mid-run).
Target statement: a unimodular N-term decomposition whose system remains R-separated mod Λ
throughout is constant on a joint level set of O(√N · polylog) quadratics.

Cluster branch: by Theorem A the only escapes from the regular branch are clusters and
parallelograms. Clusters merge by the cluster theorem into e(Q)·(Fourier-sparse) objects;
parallelograms feed the BSG-type iteration above. The recursion must therefore run on the mixed
class {Σ_ℓ e(Q_ℓ) g_ℓ : g_ℓ sparse} — equivalently, clustered pure decompositions.

---

## 3b. Theorem B: the conditional certificate — assembled skeleton (2026-08-01) [SKETCH, ~80%]

**Target statement (approximate form — see the endgame obstruction below for why).**
Let |f| ≡ 1 with exact N-term decomposition, and suppose the system is *(R,m)-persistently
separated*: for every chain of ≤ m queries the procedure below can make, all class differences
remain ρ ≥ R modulo the growing module Λ, with 4^m·N²·2^{−R/2} ≤ 2^{−R/4} (so R ≳ m + log N
suffices; with m = O(√N log N) the hypothesis reads R ≥ C√N log N — strong, but this is the
conditional branch). Then there is a chain of ≤ m = O(√N log N) level-set queries and a branch
choice such that on the final atom A, sup_{z∈A} |f(z) − u| ≤ 2^{−R/4} for a unimodular
constant u.

**Assembly, with the arithmetic verified this session:**

*Phase 0 (exact bookkeeping).* On every atom in the chain, f|_A = Σ_j γ_j e(Q_j^rep)|_A holds
EXACTLY (class members restrict to scalar multiples of the representative — no approximation).
Approximation enters only through the atom-relative inner products (atom densities and
orthogonality), controlled by the separation hypothesis. ‖γ‖₂² ≈ 1 (approx Parseval on the
atom); ‖γ‖₁ ≤ √(2N)(1 + o(1)) initially and never increases under merging (triangle
inequality).

*Phase 1 (boosting).* Query S = difference of the two heaviest classes. λ = 2 merging is
impossible (ρ(D) ≥ R > 0), so as the branch value ranges over ℤ₄ the relative phase of the
merging pair takes all four values ω₄^k·const; the best branch has relative angle ≤ π/4, and
  |γ_{j*} + e^{iθ}γ_{k*}| ≥ |γ_{j*}| + |γ_{k*}|/√2   whenever cos θ ≥ 1/√2
(verified exactly: a² + b² + √2ab − (a + b/√2)² = b²/2 ≥ 0). With a₂ ≥ (3/4 − ε)/‖γ‖₁ from
approximate Parseval, O(‖γ‖₁) = O(√N) queries boost the top class coefficient past 1/2.

*Phase 2 (ℓ₁ decrement via the balance).* The atom-level analogue of L4(b) holds
approximately: each class-coefficient of |f|² = 1 is ≤ ε in modulus. For the queried class
this gives a four-sector version of TWXZ's P₊/P₋ balance. Verified arithmetic:
  (i) from Re Σ w_p e^{iθ_p} = 0 (± ε) with the top pair contributing w₀ at angle ≤ π/4,
      the anti-aligned mass (cos < 0) is ≥ w₀/√2 − ε;
  (ii) an anti-aligned merge of magnitudes a, b (cos θ ≤ 0) drops ℓ₁ by ≥ ab/(a+b) ≥ min(a,b)/2
      (from |a + be^{iθ}| ≤ √(a²+b²) ≤ (a+b) − ab/(a+b)).
Together: once a₁ > 1/2, each query drops ‖γ‖₁ by a constant, so O(√N) further queries bring
‖γ‖₁ ≤ 1 + δ. Crucially, one query merges the ENTIRE difference class of S simultaneously
(all parallelogram partners — the multiplicity Theorem A guarantees), which is what makes
many-pairs-per-query possible, exactly as folding does in TWXZ.

*Error management.* Two schemes: (worst case) demand R ≳ 4^{#queries}-free bounds via
system-regularity of the queried module — gives R ≳ m + log N as in the hypothesis; (average
case) b-space Parseval shows Σ_b (density(A_b) − 4^{−s})² = small, so TYPICAL branches have
small error — but Phase 1/2 need a SPECIFIC branch (the aligning one), so the average-case
scheme needs the alignment and typicality events to intersect; deferred.

**THE ENDGAME OBSTRUCTION — RESOLVED for the intended targets (2026-08-01, second session).**
Original formulation: TWXZ finish with ℓ₁ ≤ 1 + EXACT Parseval; our atom-orthogonality is
approximate, so a tiny nonzero residual survives and no approximate argument kills it.
Both proposed routes were tried; results:

**Route 2 (exactification) — RESOLVED by discreteness. [PROVED-HERE, elementary]**

*Exactification Lemma.* If f takes values in a finite set V ⊂ C with minimum pairwise
distance c > 0, A ≠ ∅, and sup_{z∈A}|f(z) − u| ≤ ε < c/2 for some constant u, then f is
EXACTLY constant on A. (Any two values of f on A are within 2ε < c, hence equal.) ∎

This applies to every target we actually care about: f = e(P) with P a nonclassical
polynomial of degree d has depth ≤ d−1, so its values lie in a coset of μ_{2^d}; the value
gap is c = 2sin(π/2^d). Magic phase (d = 3): values in μ₈·e(α), c = 2sin(π/8) ≈ 0.765;
AND-phase: μ₂, c = 2. So for Theorem B applied to polynomial phase functions: run the engine,
add ONE extra query (the surviving representative Q₁, so that γ₁e(Q₁) is constant on the
final sub-atom), get sup|f − const| ≤ δ′ ≤ 2^{−R/4}; for R ≥ 8 this is below c/2, and the
Lemma upgrades to EXACT constancy. The obstruction exists only for unimodular functions with
continuum-valued phases — outside our targets. Conceptual point worth recording: discreteness
of polynomial phase values is a rigidity resource that exactly dodges the Lovitz–Steffan
fragility; the exact-regime theory is robust FOR POLYNOMIAL PHASES even though it is fragile
for arbitrary states. The general question (must a sup-small exact clustered combination
vanish on a large structured set?) remains open and interesting but is NO LONGER BLOCKING.

**Route 1 (ε-tolerant outer recursion) — POSITIVE, with one new device. [SKETCH]**

The quadratic analogue of Sanyal's outer recursion faces lingering "ghost" classes: even with
exact leaf constancy (which discreteness now provides), atom-level rigidity is approximate,
so vanishing of a separated system on an atom forces only |γ_j| ≤ ε_atom, not γ_j = 0.
Resolution — thresholded counting:
  • call a class LIVE if |γ| > ε_atom, GHOST otherwise;
  • ε-version of Sanyal's Lemma 3.4: on a leaf made (exactly) constant, every live class must
    merge with some other class mod the new queries — a surviving singleton would retain its
    coefficient exactly, contradicting |γ| > ε_atom vs the atom-rigidity bound; so per round,
    every live spectrum element of the chosen leaf merges or ghosts;
  • BOTH channels decrement the live-class count, so Sanyal's amortization runs on live
    classes; ghosts contribute ≤ N·ε_atom to any value, and every value conclusion is
    exactified by the Exactification Lemma at each leaf.
Remaining to write: the full ε-quantified recursion (ghost births at branchings, threshold
hysteresis when live+ghost merge, error accumulation ≤ #rounds·N·ε_atom ≪ c). No visible
obstruction; bookkeeping only.

## 4. The potential function [OPEN — the target for next sessions]

Wanted: μ(decomposition) with (1) μ ≥ (number of queries needed to finish), (2) μ decreases by
a definite amount per query round in BOTH branches, (3) μ(N pure separated terms) = Õ(√N).
Candidate shapes: μ = Σ_ℓ w(‖ĝ_ℓ‖₁) over the cluster representation, w concave (√ ?); or a
two-term potential (Sanyal class count) + (total cluster ℓ₁-mass), with the exchange rate
between the two calibrated by the merging costs. The forced-parallelogram theorem suggests a
third component: an additive-energy term E(Q₁,…,Q_N) (number of low-rank parallelograms), with
L4 guaranteeing E > 0 and BSG converting large E into cluster progress.

Concrete next tasks, in order:
1. ~~Independent verification pass of L1–L4 and Theorem A~~ DONE 2026-08-01: L1–L3 confirmed;
   L4/Theorem A had an unsatisfiable hypothesis (conjugate pairs at distance ρ(2D) = 0),
   repaired via L5 (conjugate pairs exactly orthogonal). Corrected Theorem A above.
2. Write the regular-branch Phase 1/Phase 2 in full (the O(√N) conditional certificate).
3. Formalize "iterated Theorem A ⟹ additive energy lower bound" (the BSG step) — this is
   where the real novelty/risk sits.
4. Only then: the combined potential.

## 4b. Verification-pass notes (2026-08-01)

- L1: values of S confined to α + ¼ℤ/ℤ verified from the canonical form; 4S ∈ constants
  (φ: ℤ₄^s → G_Q/C is a well-defined ℤ₄-module map); B(λS) = (λ mod 2)B(S) via 2S = 2α + ι(Σd_a z_a).
- L2 subtlety 1: the procedure must keep φ INJECTIVE (skip any query lying in Λ mod constants
  — it refines nothing); otherwise formal b-labels overcount atoms and b-space arguments misfire.
- L2 subtlety 2: Λ always contains degree-≤1 elements (all 2S). These have ρ = 0 but are
  harmless: nonconstant degree-≤1 phases are characters and equidistribute EXACTLY. Atom-density
  regularity must be demanded only of the genuinely quadratic elements of Λ:
  atom densities = 4^{−s}(1 + error), |error| ≤ Σ_{λ: deg(λ·S)=2} 2^{−ρ(λ·S)/2}; need
  R > 4s + O(1) for the crude bound, or per-λ bookkeeping for better constants.
- L3: proof is verbatim valid for any finite abelian group (only orthonormality used).
- L4/Thm A: gap found and fixed as documented above. Distinct-conjugate classes force d_D ≠ 0;
  the Gershgorin argument in the note's rigidity theorem uses only inner-product bounds, so
  exact zeros at conjugate positions are fine (a remark to that effect should be added to the
  note's Thm 6 if this is ever written up).

## 4c. The Chevalley–Warning gate: nonclassical quadratics — RESOLVED POSITIVELY (2026-08-01)
[PROVED-HERE]

**Lemma CW-nc.** Let Q₁,…,Q_m be nonclassical polynomials of degree ≤ 2 on F₂ⁿ with 3m < n.
Then there is x* ≠ 0 with Q_i(x*) = Q_i(0) for all i. Consequently, if NOR (or AND, after the
affine shift x ↦ x + 1ⁿ, which preserves the dictionary) is determined by m nonclassical
quadratics — NOR = Γ(Q₁,…,Q_m) — then m ≥ n/3.

*Proof.* Write Q_i canonically: Q_i − Q_i(0) = ι(M_i + L_i) + ¼ Σ_{a∈D_i} |x_a| where
D_i = supp(d_i). The level-set condition Q_i(x) = Q_i(0) is the ℤ₄ equation
2|M_i(x)+L_i(x)| + |x_{D_i}| ≡ 0 (mod 4), where |x_{D_i}| is the Hamming weight on D_i.
Split by bits:
  • bit 0: |x_{D_i}| must be even, i.e. the CLASSICAL LINEAR equation ℓ_i(x) := Σ_{a∈D_i} x_a = 0
    (if |x_{D_i}| is odd the ℤ₄ equation fails outright, since 2|M+L| is even);
  • bit 1: given evenness, |x_{D_i}| ≡ 2s_i(x) (mod 4) where s_i(x) = second bit of the weight
    = e₂(x_{D_i}) mod 2 (Lucas: the k-th bit of the Hamming weight is e_{2^k} mod 2) — so the
    condition becomes the CLASSICAL QUADRATIC equation M_i(x) + L_i(x) + e₂(x_{D_i}) = 0.
So each nonclassical level-set condition is EXACTLY equivalent to one classical linear plus one
classical quadratic equation, all vanishing at 0. Total degree of the system: m·(1+2) = 3m < n.
By Chevalley–Warning over F₂ the number of common zeros is even; 0 is one; a second x* ≠ 0
exists. For the determination consequence: NOR(x*) = Γ(Q(x*)) = Γ(Q(0)) = NOR(0) = 1 forces
x* = 0 — contradiction. ∎

Remarks: (i) the classical bound n/2 degrades only to n/3 — nonclassicality costs exactly the
extra linear equation per polynomial; (ii) upper bound rank₃(NOR) ≤ ⌈n/2⌉ via pairing, so
n/3 ≤ rank₃^{nc}(NOR) ≤ ⌈n/2⌉; (iii) plausible generalization to degree d−1, depth ≤ d−2:
each level-set condition splits into d−1 classical bit-conditions of growing degrees — not
worked out, not needed now.

## 4d. The conditional AND corollary — statement and proof chain [stated; modulo B and C]

**Corollary (conditional).** Assume Theorem B (regular-branch certificate, exact form for
polynomial phases) and Theorem C (the ε-quantified outer recursion). Then every exact
quadratic-phase decomposition of the AND-phase (−1)^{x₁⋯x_n} whose phase system is
(R,m)-persistently separated satisfies N ≥ Ω̃(n²).

*Chain:* separated N-term decomposition ⟹ [Thm C, using Thm B as the per-leaf certificate,
values in μ₂ so the Exactification Lemma applies with gap c = 2] AND is determined by
m = O(√N log N) nonclassical quadratics ⟹ [Lemma CW-nc] m ≥ n/3 ⟹ N ≥ Ω̃(n²). ∎

Notes: (a) the anti-correlation route provably cannot give this — the AND-phase has correlation
1 − 2^{1−n} with the constant function, so magic-phase-style dichotomies are useless for AND;
only the exact determination route works; (b) unconditional version requires the cluster
branch (BSG + potential), whose target specification this chain now fixes: the cluster branch
must convert an arbitrary decomposition into one the (B, C) pipeline accepts, at cost
polylog(N) in the query count.

## 4e-progress (2026-08-01, fifth session): B.1–B.2 written; B.3/B.5 quantitative design issues found

**Lemma B.1 [PROVED-HERE].** Queries S₁,…,S_s with φ: ℤ₄^s → G_Q/C injective; S_λ := Σλ_jS_j.
(a) Atom densities: |A_b|/2ⁿ = 4^{−s}(1 + η_b) with η_b = Σ_{λ≠0} e(−λ·b)E e(S_λ); each term
with deg(S_λ) ≤ 1 nonconstant vanishes EXACTLY; each degree-2 term is ≤ 2^{−ρ(S_λ)/2}. Crude:
|η_b| ≤ 4^s 2^{−R_sys/2}, R_sys := min deg-2 system rank. Mean-square (branch-typicality):
E_b|η_b|² = Σ_{λ≠0}|E e(S_λ)|² ≤ 4^s 2^{−R_sys} (Parseval over b ∈ ∏(θ_j + ¼ℤ/ℤ)).
(b) Cross-class atom Gram: for D ∉ Λ + C,
|⟨e(Q), e(Q′)⟩_{L²(A_b)}| ≤ 4^s 2^{−ρ*_Λ(D)/2}/(1 − |η_b|), ρ*_Λ(D) := min over λ with
deg(D + S_λ) = 2 of ρ(D + S_λ) (deg-≤1 combinations again contribute exactly 0).

**Lemma B.2 [PROVED-HERE].** On any atom, with the exact class decomposition f|_A = Σγ_je_j|_A
and cross-class Gram ≤ ε_atom: |1 − ‖γ‖₂²| ≤ ε_atom‖γ‖₁² (each ‖e_j‖_{L²(A)} = 1 exactly).

**The ℤ₄-chain wrinkle (found while writing B.3).** Querying S merges classes in ℤ₄S-ORBITS
(chains …, Q+S, Q, Q−S, …, length up to 4), not pairs — translation by S is not an involution
(char-2 luxury TWXZ had). Consequences: (i) the top pair's aligned merge can suffer
interference from the other chain members; (ii) the balance B_S ≈ 0 contains TWO potentially
big pairs, (1,2) and (k₀,1) where Q_{k₀} = Q₁ + S — they can cancel each other, starving the
tiny-pair mass that the TWXZ ratio trick feeds on.

**Partial resolutions found [PROVED-HERE where marked]:**
  • Chain-Parseval: over the 4 branches, Σ_m |merged(m)|² = 4Σ_{r∈chain}|γ_r|², so the best
    branch has |merged| ≥ ‖γ_chain‖₂ ≥ √(a₁² + a₂²) — interference cannot destroy ℓ₂ mass.
  • Two-case potential lemma [PROVED-HERE]: let Φ := ‖γ‖₁ − a₁ (mass outside the top class).
    One query on the top difference drops Φ by ≥ a₂ REGARDLESS of interference: if the merged
    class is the new top, Φ′ = Φ + a₁ − Σ_chain|γ_r| ≤ Φ − a₂; if not, the merged magnitude g
    is ≤ the new top |γ_k|, and Φ′ − Φ = a₁ − Σ_chain + g − |γ_k| ≤ −a₂. (Uses only
    Σ_chain ≥ a₁ + a₂ and triangle inequalities.)
  • Rate analysis: a₂ ≥ (1 − a₁² − ε)/Φ (from B.2), giving Φ-decrement ≥ (1 − a₁² − ε)/Φ per
    query: in the regime 1 − a₁ ≥ Φ/2 this is ≥ 1/2 per query (fast); the SLOW regime is
    a₁ ≈ 1 with Φ carried by many tiny classes (Θ(N) classes of size ~Φ/N) — decrement only
    ~Φ/N. In that regime the balance-driven ratio trick gives ℓ₁ drop ≥ a₁/(2√2) per query
    PROVIDED the two big chain-pairs don't cancel each other in the balance — the (k₀,1)
    cancellation case is the one OPEN quantitative configuration.

**Status of B.3/B.5:** correct in the 2-chain (involution-like) case and in the fast regime;
the open design problem was the tiny-class swamp with big-pair balance cancellation —
RESOLVED below (§4f), 2026-08-01, sixth session.

## 4f. THE SWAMP RESOLUTION: exception-indicator idempotency [mechanism PROVED-HERE (μ₂);
quantitative threading SKETCH]

**Setup (swamp).** Atom A, exact class decomposition f|_A = γ₁e(Q₁)|_A + Σ_{j≥2}γ_je(Q_j)|_A,
a₁ = |γ₁| ≈ 1, residual ℓ₂-small (Parseval) but possibly ℓ₁-large across many tiny classes.
f = e(P) a polynomial phase; μ₂ case (AND target): g := f·conj(e(Q₁)) = e(P − Q₁) is a
polynomial phase with values in a fixed coset {ζ, −ζ}. Exact identity on A:
g = γ₁ + Σ_{j≥2}γ_je(D_j), D_j := Q_j − Q₁.

**Step 1 (the exception set is a phase combination).** A₁ := {z ∈ A : g(z) = −ζ}. Then, exactly
on A:  1_{A₁} = (1 − ζ̄g)/2 = u₀ + Σ_{j≥2}c_je(D_j),  u₀ := (1 − ζ̄γ₁)/2, c_j := −ζ̄γ_j/2.
β := E_A 1_{A₁} = exception density; β ≈ u₀ up to Gram errors.

**Step 2 (idempotency forces the dichotomy).** 1_{A₁}² = 1_{A₁} on A. Expanding the square:
u₀² + 2u₀Σ_jc_je(D_j) + Σ_{j,k}c_jc_ke(D_j + D_k) = u₀ + Σ_jc_je(D_j) on A.
Under THIRD-ORDER separation — the system {0} ∪ {D_j} ∪ {D_j + D_k}_{j≠k} pairwise separated
mod Λ off forced coincidences — atom rigidity matches coefficients:
  (a) for a non-colliding sum class D_j + D_k:  |c_j c_k| ≤ ε₃ — all products of residual
      coefficients are tiny;
  (b) for the class of D_j:  |c_j(1 − 2u₀) − (collision terms)| ≤ ε₃; with u₀ ≈ β small and
      no collisions, |c_j| ≤ ε₃′ for EVERY j.
Dichotomy: EITHER the sums collide massively (D_j + D_k ≡ D_l or ≡ D_{j′} + D_{k′} mod Λ+C at
low rank) — genuine additive structure ⟹ CLUSTER BRANCH by definition (and precisely the
additive-energy phenomenon the BSG step targets — sum-collisions and parallelograms are the
same object) — OR all residual coefficients collapse: Σ_j|c_j|² ≤ Nε₃′², hence
β = E 1_{A₁}² ≈ u₀² + Σ|c_j|² ≤ ε₃″: the exception DENSITY is error-small.

**Step 3 (clean branch chains kill the exception set).** Exception fraction is non-increasing
along well-chosen branches: averaging μ(A₁ ∩ branch)/μ(branch) over the 4 sub-branches
(weights μ(branch)/μ(A)) equals the current fraction, so some branch does not increase it.
Hence once β ≤ ε₃″, along a good chain the final atom A_fin has exception count
≤ β·μ(A_fin) < 1 — i.e. A₁ ∩ A_fin = ∅ — PROVIDED β < 1/μ(A_fin). In the application regime
(m < n/3 queries, μ(A_fin) ≥ 2^{n/3}), this needs β ≲ 2^{−n/3}: the CRUDE error scheme
(ε ~ 4^s·2^{−R/2}, ranks capped at n) CANNOT deliver this, but the TYPICAL-BRANCH scheme
(B.1 mean-square: per-level errors ~2^{−R/2} without the 4^s factor along typical chains)
gives β ≲ N²·2^{−R₃/2} ≤ 2^{−n/2+polylog} < 2^{−n/3}. ✓
On the clean final atom, g ≡ ζ exactly, i.e. f = ζ·e(Q₁): one further query (Q₁) and f is
EXACTLY constant. ∎ (mechanism)

**Consequences and new dependencies (honest ledger):**
  1. Theorem B's hypothesis upgrades to THIRD-order persistent separation (sums of class
     differences included). For general μ_M targets (magic phase: μ₈) the same mechanism runs
     on g^M = const, requiring M-th-order separation [SKETCH — combinatorial bookkeeping of
     the multinomial expansion; conceptually identical]. Configurations violating higher-order
     separation are, by definition, additive structure — cluster-branch input, exactly what
     the BSG step was already tasked with. The interface is CONSISTENT: no new branch needed.
  2. The typical-branch (mean-square) error scheme is PROMOTED from optional refinement to
     mandatory component: the swamp endgame needs β below 1/μ(A_fin), unreachable by the
     crude scheme. Threading it through B.3–B.6 (alignment choice AND typicality must hold on
     a common branch — Markov + union bound over the two events per round) is now on the
     critical path of the write-up.
  3. The swamp of the AND-phase itself (its character decomposition: top ≈ 1 plus 2ⁿ tiny
     classes) is 100% CLUSTERED (all differences have ρ = 0) — regular-branch swamps are the
     separated ones, and Step 2 shows those self-destruct. Reassuring consistency check.

## 4e. Write-up plan for Theorems B and C (lemma list; to be filled in coming sessions)

Theorem B full proof = L B.1 (atom inner products: densities and phase Gram bounds under
(R,m)-persistent separation, worst-case scheme) → L B.2 (approx Parseval on chained atoms)
→ L B.3 (Phase-1 boosting lemma, |a+be^{iθ}| ≥ a + b/√2 arithmetic) → L B.4 (atom-level class
balance, ε-version of L4(b)) → L B.5 (Phase-2 decrement, four-sector arithmetic) → L B.6
(endgame: one extra query + Exactification). Theorem C = ε-Lemma 3.4 (live/ghost dichotomy)
→ live-class amortization (Sanyal's harmonic telescoping on live counts) → error accumulation
budget (#rounds·N·ε_atom < c/2). Each lemma gets the same treatment as the note's theorems:
full proof, then verification pass.

## 4g. STRATEGIC COLLAPSE OF THE CONDITIONAL THEOREM (2026-08-01, seventh session)
[the most important finding of the campaign so far]

While writing B.3 in full under hypothesis (H) (persistent second-order separation), the
following chain of simplifications closed into a proof:

1. Under (H)(ii) (differences-of-differences separated off conjugates), the ℤ₄S-chains have
   length ≤ 2 automatically: a chain neighbor Q_{k₀} = Q₁ + S would give the pair (k₀,1) the
   SAME difference class as (1,2) — a Sidon violation at rank 0 mod Λ, excluded by (H)(ii).
   So the 4-chain interference problem (§4e-progress) is PHANTOM in the conditional regime —
   it is real only where additive structure exists.
2. But then every difference class is a singleton, and the GLOBAL balance identities (L4(b),
   exact, via the note's rigidity theorem + L5 conjugate-orthogonality) give
   c_i c̄_j = 0 EXACTLY for every pair. Hence:

**Theorem A′ (exact collapse — supersedes Theorem A).** [PROVED-HERE, short] Let |f| ≡ 1 admit
an exact decomposition f = Σ_{i=1}^N c_i e(Q_i) whose phase system is Sidon (all ordered
difference classes distinct mod constants) with the difference phases linearly independent
(guaranteed by pairwise separation off conjugates at rank R with N²2^{−R/2} < 1, using L5 for
conjugate positions). Then at most ONE c_i is nonzero: f is a single quadratic phase.
*Proof:* L4(b) holds exactly (global rigidity); each class is a singleton, so each pairwise
product c_ic̄_je(θ_{ij}) = 0. ∎

3. Consequence: **the "regular branch" is EMPTY for unimodular targets.** Fully separated
   multi-term decompositions of unimodular functions do not exist. The conditional Theorem B
   and the conditional AND corollary are VACUOUSLY true and content-free — a separated
   decomposition has one term, and there is nothing to certify. All Phase-1/Phase-2
   scaffolding built for the separated regime (B.3–B.6 as scoped) is MOOT; recorded in §5
   as a dead end with its salvageable pieces listed.

**What survives (all still true and needed):**
  • L1–L5, Theorem A′ (stronger than the old Theorem A), CW-nc, Exactification Lemma;
  • B.1/B.2 atom machinery — foundational for cluster-side analysis;
  • the swamp/idempotency mechanism (§4f) — a tool for collapsed configurations,
    independent of how they arise;
  • the strategic clarity: EVERY genuine multi-term exact decomposition of a unimodular
    function carries additive structure (Theorem A′ is now a full structure theorem, not an
    obstruction) — the certificate problem IS the additive-structure problem. There is no
    second branch. BSG is not the next step; it is the whole remaining problem.

**The new unconditional skeleton (the BSG program, now concrete):**
Define the Λ-relative additive energy E of the phase system: the number of quadruples with
D_{ij} ≡ D_{kl} (mod Λ + C, or within twisted rank < R). Then:
  (1) Theorem A′ (quantified): E at the Sidon floor ⟹ ≤ 1 effective term. TARGET B″:
      interpolate — an exact N-term decomposition of a unimodular f forces
      E ≥ (quantitative function of N), via the balance identities (each nonzero class must
      internally cancel: classes with k pairs give k-term vanishing constraints, and MANY
      classes must be non-singleton to carry Σ|c|² ≈ 1).
  (2) Freiman/BSG step: E large ⟹ the multiset {Q_i} has large intersection with a
      low-complexity coset structure in the quadratics group (B(Q)-image + linear parts) ⟹
      cluster decomposition with FEW clusters.
  (3) Within a cluster: f-parts are e(Q*)·(character sums) — LINEAR objects; the exact
      linear theory (TWXZ/Sanyal — exact Parseval available there!) applies WITHIN clusters.
      The exact endgame that plagued the separated regime is not an issue inside clusters.
  (4) Assemble: few clusters, each linearly certificated ⟹ the unconditional certificate.
This replaces the two-branch design: there is one branch, and it starts from forced energy.

## 6. THE BSG PROGRAM — Step 1 done: the energy trichotomy (2026-08-01, eighth session)
[PROVED-HERE]

**Definitions.** For an exact decomposition f = Σ_{i=1}^N c_ie(Q_i) of a unimodular f, and
R ≥ 1, define with D_{ij} := Q_i − Q_j and w_{ij} := c_ic̄_j:
  • pair-level cluster mass:  C₁ := Σ_{i≠j: ρ(D_{ij}) < R} |c_ic_j|;
  • R-energy: E_R := Σ |c_ic_jc_kc_l| over quadruples ((i,j),(k,l)), i≠j, k≠l,
    (k,l) ∉ {(i,j),(j,i)}, with ρ(D_{ij} − D_{kl}) < R  (diagonal and conjugate quadruples
    excluded — the conjugates are FORCED at ρ(2D) = 0 and carry no information);
  • M := max_i |c_i|²,  S₄ := Σ_i|c_i|⁴,  σ := ‖c‖₂².

**Theorem B″ (energy trichotomy).** Let |f| ≡ 1, f = Σ_{i=1}^N c_ie(Q_i) exactly, and let
R satisfy 2^{−R/2}‖c‖₁⁴ ≤ 1/32 (note ‖c‖₁ ≥ ‖f‖_∞ = 1, so R ≥ 8log₂‖c‖₁ + 10 suffices).
Then at least one of:
  (1) CLUSTER-HEAVY:  C₁ ≥ 1/8;
  (2) DOMINANT TERM:  M ≥ 1/16;
  (3) ENERGY-RICH:    E_R ≥ 1/2.

*Proof.* Two exact identities from |f|² = 1.

FIRST MOMENT. 1 = E|f|² = σ + Σ_{i≠j} w_{ij}·E e(D_{ij}). Low-rank pairs contribute at most
C₁ in modulus; high-rank pairs at most 2^{−R/2}‖c‖₁² by the Gauss bound. Hence
|1 − σ| ≤ C₁ + 2^{−R/2}‖c‖₁².   (I)

SECOND MOMENT. The pointwise identity Σ_{i≠j}w_{ij}e(D_{ij}) = 1 − σ + (σ − ‖c‖₂²)… more
precisely |f|² = 1 gives Σ_{i≠j}w_{ij}e(D_{ij}(z)) = 1 − σ for all z; take E|·|²:
(1 − σ)² = Σ_{(i,j),(k,l)} w_{ij}w̄_{kl}\,E\,e(D_{ij} − D_{kl}). Split the quadruples:
  (a) diagonal (k,l) = (i,j): contributes S₂ := Σ_{i≠j}|c_i|²|c_j|² = σ² − S₄.
  (b) conjugate (k,l) = (j,i): the factor is E e(2D_{ij}) = e(2(α_i − α_j))·1[d_i = d_j]
      (2D has degree ≤ 1; the expectation vanishes unless the depth vectors of Q_i, Q_j agree
      — L5's computation). "Same depth vector" is an equivalence relation (depth vectors
      subtract), so with c̃_i := c_i²e(2α_i) (|c̃_i| = |c_i|²), the total conjugate
      contribution is T = Σ_{groups g}[|Σ_{i∈g} c̃_i|² − Σ_{i∈g}|c̃_i|²] ≥ −S₄.
  (c) low-rank non-diagonal non-conjugate quadruples: bounded in modulus by E_R.
  (d) high-rank quadruples: bounded by 2^{−R/2}‖c‖₁⁴.
Hence (1 − σ)² ≥ (σ² − S₄) − S₄ − E_R − 2^{−R/2}‖c‖₁⁴, i.e.
  E_R ≥ (2σ − 1) − 2S₄ − 2^{−R/2}‖c‖₁⁴.   (II)

ASSEMBLY. Suppose (1) and (2) fail: C₁ < 1/8, M < 1/16. By (I) and 2^{−R/2}‖c‖₁² ≤ 1/32:
σ ≥ 1 − 1/8 − 1/32 and σ ≤ 1 + 1/8 + 1/32. Then S₄ ≤ M·σ < (1/16)(1.157) < 0.0723, and by
(II): E_R ≥ 2(0.844) − 1 − 2(0.0723) − 1/32 = 1.688 − 1 − 0.145 − 0.031 > 1/2. ∎

**Sanity checks (verified):**
  • t = 1 calibration example (c = (½,½,½,−½)): bound demands E_R ≥ 1/2 (σ = 1, S₄ = ¼
    gives (II): E ≥ 1 − ½ = ½); actual energy: 12 exact-parallelogram quadruples × 1/16 = ¾ ✓.
  • Gauss-identity decomposition of a single quadratic phase (N = 2^ρ, |c_i| = N^{−1/2}):
    fully clustered, C₁ ≈ N·N^{−1} ≈ 1 ≥ 1/8 — lands in case (1) ✓.
  • Sidon-separated: E_R = 0 and C₁ = 0 force case (2): M ≥ 1/16, one dominant term —
    the quantitative shadow of Theorem A′ ✓.

**Interpretation.** Every exact quadratic-phase decomposition of a unimodular function is
cluster-heavy, dominated by a single term, or energy-rich at the constant level — with the
energy weighted by coefficients, which is the correct normalization for unbalanced
decompositions. Case (2) is the collapsed configuration (idempotency mechanism applies);
cases (1) and (3) are first-order and fourth-order additive structure respectively.

## 6b. BSG Step 2 (2026-08-01, ninth session): counterexample, corrected target, and the
friendly-structure lemma

**Counterexample to the naive Step 2.** "Energy ⟹ few small-diameter rank-metric clusters"
is FALSE: take {Q_i} = a k-dimensional F₂-subspace V of pairwise-high-rank classical
quadratics (N = 2^k). Exact quadruple collisions Q_i − Q_j = Q_k − Q_l abound (∼N³): energy
is maximal, yet there is NO metric clustering (pairwise separated). Also constructed: genuine
unimodular functions with separated non-Sidon systems exploiting −D ≡ D for classical D
(e.g. e^{iθ(−1)^q} = c₀ + c₁(−1)^q, c₀ ⊥ c₁ — a 2-term separated decomposition whose balance
is satisfied through the classical-conjugate collision; such f are polynomial phases exactly
when θ is dyadic). Lesson: subgroup/coset structure and rank-ball structure are DISTINCT
energy sources, and Step 2's output must be the hybrid.

**But subgroup structure is FRIENDLY — the span-cost lemma [PROVED-HERE, trivial].** If
{Q_i} ⊆ Q₀ + span_{F₂-ish}(V₁,…,V_k) (a coset of the module generated by k quadratics), then
f = e(Q₀)·Γ(V₁(z),…,V_k(z)) for some Γ — i.e. f is DETERMINED by k + 1 quadratics: the
certificate cost of a dim-k coset configuration is k + 1 queries, regardless of N ≤ |span|.
(Determination is exactly what the certificate wants; subspace-energy is not an enemy but the
cheapest possible win: cost log₂N.) Rank-ball clusters are the other friendly outcome (cost =
within-cluster linear sparsity, TWXZ territory). So BOTH structure types convert to queries;
the corrected Step-2 target is:

**Corrected Step-2 target (hybrid structure theorem).** If E_R ≥ 1/2 (weights ℓ₂-normalized
per B″), then a subset carrying ≥ δ of the ℓ₂-weight is contained in
    ∪_{ℓ=1}^{L} [ T_ℓ + H + B_ρ(R′) ],
where H is a module generated by ≤ k quadratics, T_ℓ are phases, B_ρ(R′) is a twisted-rank
ball, and k, L, 1/δ, R′/R are polynomial in the energy parameters. Iterate on the remaining
weight (re-run the B″ trichotomy) to exhaust the decomposition.

**Status of the ingredients (literature check 2026-08-01):**
  • EXACT-collision case: weighted-to-set reduction by dyadic weight levels (lose polylog),
    then graph-BSG, then Freiman in our ambient group — which has EXPONENT 4, and the
    bounded-torsion Polynomial Freiman–Ruzsa theorem is now a THEOREM (Gowers–Green–Manners–
    Tao, arXiv:2404.02244): |A+A| ≤ K|A| in torsion-m groups ⟹ A covered by (2K)^{O(m³)}
    translates of a subgroup H, |H| ≤ |A|. With m = 4 the bounds are polynomial. This case
    is assemblable with citations. [SKETCH — to write]
  • RANK-METRIC (approximate-collision) case: the genuinely open technical core — a
    "weighted BSG/PFR in the rank metric" for symmetric F₂-matrices (collisions =
    rank(B_i − B_j − B_k + B_l) < R). Not off-the-shelf. Closest toolbox: the bilinear
    Bogolyubov line (Bienvenu–Lê arXiv:1711.05349; Gowers–Milićević; Hosseini–Lovett
    arXiv:1808.04965 with polylog bounds — their method controls ranks of linear combinations
    of linear maps, exactly our metric). Candidate routes: (i) Ruzsa covering with rank-balls
    (rank-<R ball = R-fold sumset of the rank-1 variety — a coset-progression-like object);
    (ii) adapt Hosseini–Lovett's rank-increment machinery; (iii) BYPASS structure theory
    entirely via determination-propagation: each energy quadruple gives
    e(Q_i) = e(Q_j)e(Q_k)ē(Q_l)·e(W + affine) with ρ(W) < R, i.e. Q_i is determined by three
    other phases plus < R linear forms — high energy ⟹ the "determination matroid" of the
    phase system has small rank ⟹ small generating set ⟹ few queries directly, no Freiman
    needed. Route (iii) is native to our application (we want determination, not structure)
    and should be tried FIRST next session.
  • HONEST FLAG: the rank-metric BSG, if needed in full, is plausibly a standalone
    paper-sized contribution; route (iii) may avoid it.

Step 3 remains: within-cluster exact linear certificates (TWXZ); assembly after.

## 6c. Step 2 continued (2026-08-01, tenth session): route (iii) fails informatively;
Step 2a assembled; the economics check out on the calibration function

**Route (iii) [determination-propagation] FAILS — recorded as a dead end.** Counting kills it:
each quadruple relation determines one phase from three others at the price of < R fresh
linear queries whose radicals differ per relation; walking phase-by-phase costs Ω(N·R)
queries. Sharing the linear budget across relations requires the corrections W to live in a
common low-dimensional patch — which is exactly coset/ball structure. Conclusion: at the
certificate's economics (Õ(√N) total, amortized 1/√N per phase), determination must happen
in BULK, and bulk determination ≡ the hybrid structure theorem. Structure is unavoidable;
route (iii) collapses back into Step 2. (Value: this is now an argument for WHY the hybrid
theorem is the necessary form of Step 2, not one option among several.)

**Step 2a (exact-collision hybrid extraction) — assembled [SKETCH with citations].**
Given E_exact ≥ ε (collisions D_ij ≡ D_kl mod constants):
  1. Dyadic weight levels (T = O(log(N/ε)) levels; tail |c_i| ≤ ε/4N contributes ≤ ε/4);
     pigeonhole a level 4-tuple carrying energy ≥ ε/T⁴; on fixed levels weights are
     comparable and weighted energy becomes quadruple COUNTING.
  2. Graph-BSG (Balog–Szemerédi–Gowers, Schoen's bounds) on the popular-difference bipartite
     graph: extract A′ with |A′ − A′| ≤ K|A′|, K = poly(T/ε).
  3. Bounded-torsion PFR [GGMT, arXiv:2404.02244; our group has exponent 4]: A′ covered by
     (2K)^{O(4³)} = poly(1/ε, log N) translates of a subgroup H, |H| ≤ |A′| — a module
     generated by ≤ log₂|A′| quadratics.
  4. Span-cost lemma: the structured chunk (weight δ ≥ 1/poly(T/ε)·[level mass]) is
     determined by dim H + #translates + 1 queries. Remove it; re-run the B″ trichotomy on
     the remainder; iterate until the weight is exhausted.
To be done for full rigor: the multi-level asymmetric BSG bookkeeping; the re-normalization
of B″ after chunk removal (the remainder of an exact decomposition of unimodular f is no
longer unimodular — B″ must be applied to f minus determined chunks on the appropriate
atoms, or the trichotomy re-derived for "unimodular minus known" targets — DESIGN POINT for
next session, nontrivial).

**Economics sanity check on the calibration function [worked out, PASSES].** The r²-term
decomposition of the address function F_r (|c| = 1/r each, N = r²): its energy is E ≈ r
(class sizes r across ~r³ classes). BSG on it extracts an x-FIBER {Q_{α,x′}: α ∈ F₂^t}
(fixed x′): a genuine coset of the character module V₁, doubling constant 1, chunk weight
δ = 1/r, chunk cost ≈ t + 1 = log₂ r + 1. Full iteration: r fibers ⟹ total cost
≈ r·log r = √N·polylog — EXACTLY the true certificate cost of F_r (rank₃ = Θ(r)). The
iteration cannot do better (rank₃(F_r) ≥ r), and doesn't do worse: the design's economics
(chunk cost/chunk weight ≤ Õ(√N) uniformly) are validated on the extremal example. Also
note: global PFR applied naively to the whole address system has doubling K ≈ r and is
vacuous — the ITERATED local extraction is essential, not a convenience.

**State of Step 2 after this session:** exact-collision case assembled modulo (a) multi-level
BSG bookkeeping, (b) the remainder-renormalization design point. Rank-metric case still the
open core (routes: Ruzsa covering by rank balls; Hosseini–Lovett rank-increment machinery).

## 6d. The remainder trichotomy B″-rem (2026-08-01, eleventh session)
[PROVED-HERE at B″-rigor; conjugate-category bookkeeping replicates B″(b); constants loose]

**Setting.** The iteration queries quadratics, restricts to atoms, and removes determined
chunks. Key observation making the remainder problem well-posed: a chunk determined by the
queries is CONSTANT on each atom. So the round-(t+1) object is always: |f| ≡ 1 with
f|_A = κ + h,  h = Σ_{i=1}^{N′} c_i e(Q_i)|_A  exactly on the atom A (κ ∈ ℂ the accumulated
determined value on A; phases non-Λ-measurable WLOG — measurable ones fold into κ or case (0)).

**Theorem B″-rem.** Pointwise on A: κ̄h + κh̄ + |h|² ≡ 1 − |κ|². Squaring and taking E_A,
with the system 𝒲 := {Q_i} ∪ {−Q_i} ∪ {D_ij} ∪ {0} and weights a_{Q_i} = κ̄c_i,
a_{−Q_i} = κc̄_i, a_{D_ij} = c_ic̄_j, a₀ = σ − (1−|κ|²), the diagonal gives
    2|κ|²σ + (σ² − S₄) + a₀²
and must be absorbed by collision mass and Gauss error (B.1 atom bounds; conjugate categories
via the depth-partition trick of B″(b)). Hence, with thresholds as in B″, at least one of:
  (DONE) σ ≤ small AND |κ| ≈ 1: the remainder is negligible; the §4f idempotency/discreteness
     mechanism applies verbatim (with the constant phase in place of e(Q₁)) and upgrades to
     f EXACTLY constant on a further sub-atom — the iteration TERMINATES on this branch.
     [The exit condition is built into the theorem.]
  (0) Λ-MEASURABLE MASS: C₀ = Σ|c_i|·1[ρ_Λ(Q_i) < R] ≥ threshold — phases nearly determined
     by existing queries: the cheapest chunk (few low-rank/linear top-ups).
  (1) PAIR MASS: Σ|c_ic_j| over ρ_Λ(Q_i ∓ Q_j) < R ≥ threshold — note SUMS Q_i + Q_j now
     count too (they arise from the κh̄ cross terms): cluster chunk.
  (2) DOMINANT TERM: M ≥ σ/16-type — collapse mechanism (§4f).
  (3) TRIPLE/QUADRUPLE ENERGY: Σ|κ c_ic_jc_k| over ρ_Λ(Q_i − Q_j + Q_k) < R, or E (quadruple)
     ≥ threshold — BSG/extraction input. Triples are BETTER than quadruples: a triple
     collision expresses Q_i from two phases + low rank (module extraction feeds directly).
Structural remark: the κ-diagonal term 2|κ|²σ can only be cancelled by the low-order
collision categories, so a large determined part FORCES the cheap cases — the iteration gets
easier as it progresses, not harder. All five outcomes are handled by existing components;
the iteration loop is now legitimate end to end in the exact-collision regime.

**Updated dependency map:** Certificate = [B″ + B″-rem intake] → [chunk handlers: §4f
collapse; cluster theorem + TWXZ; span-cost + Step 2a extraction] → [iteration bookkeeping:
weight-vs-cost potential — still to be written, mechanical given the above] → the ONLY
remaining research risk: RANK-METRIC extraction (approximate collisions).

## 6e. Rank-metric attack I: covering, compression subgroups, the enemy configuration, and
the minimal-scale strategy (2026-08-01, twelfth session)

**1. Metric Ruzsa covering [PROVED-HERE].** In G = Sym_n(F₂) (equivalently quadratics mod
degree ≤ 1 via B), the rank ball B(R) is symmetric, contains 0, and B(R) + B(R′) ⊆ B(R+R′).
Covering lemma: if A + B(R)-translates of A cover A + A with multiplicity bound K (formally:
a maximal subset X ⊆ A with {x + A + B(R)} pairwise disjoint has |X| ≤ K), then
A ⊆ X + A − A + B(2R), |X| ≤ K. Proof verbatim Ruzsa, with the ball absorbing errors via
subadditivity. Iterates: mA ⊆ (m−1)X + A + B((m−1)R) — controlled growth; the approximate-
ball-group formalism is available. [Metric BSG at scale R → doubling at scale O(R): the
path-of-length-3 proof adapts, defects adding along paths — SKETCH, routine.]

**2. Structure of the ball: union of compression subgroups.** Every W with rank(W) < R is
supported on an (R−1)-dimensional subspace U (its column space): W ∈ H_U := {symmetric
matrices supported on U} — a genuine SUBGROUP of dimension ≈ nR. So B(R) = ∪_{dim U < R} H_U:
the ball is a union of ~2^{nR} subgroups. This union structure is the entire difficulty
(the same phenomenon as in bilinear Bogolyubov). QUOTIENT TRICK: if a 1/poly fraction of the
energy's defect matrices W_{ijkl} share (up to small dim) a common support U*, then modulo
the FIXED subgroup H_{U*} those collisions become EXACT and Step 2a (BSG + GGMT) finishes in
the quotient; pulling back costs only + dim U* ≤ R′ extra linear queries per chunk (H_{U*}-
coset elements are functions of dim U* coordinates — cheap). So support-CONCENTRATED energy
is handled. [Formalized; proofs at Step-2a rigor.]

**3. THE ENEMY CONFIGURATION identified: module + per-point noise.** Q_i = T + m_i + E_i
with m_i in a module and E_i individual low-rank noise with spread supports. All quadruples
collide at scale ~4·rank(E), supports spread — support-pigeonhole fails, and naive per-point
determination costs N·rank(E), fatal. THIS is the configuration any rank-metric theorem must
kill. RESOLUTION FOUND [SKETCH — the day's main result]:
  • If the module part is rank-SEPARATED: the noise makes phases MORE separated; global
    rigidity applies, difference classes are singletons, exact balance forces c_ic̄_j = 0 —
    dead by the Theorem A′ mechanism. Separated noise cannot carry weight.
  • If the module part is rank-CLUSTERED: all phases lie within rank ~2R₀ + cluster-diameter
    of one center: case (1) cluster chunk; within the cluster the object is e(Q*)·g with g
    LINEAR of sparsity ≤ N·2^{2R₀} — and the within-cluster determination cost is g's Fourier
    DIMENSION, bounded by SANYAL'S THEOREM: O(√(N·2^{2R₀})·log) = √N·2^{R₀}·polylog.
    The d = 2 theory is the endgame tool — full circle to where the campaign started.

**4. The MINIMAL-SCALE STRATEGY (emerging master plan for the rank-metric case).** B″ and
B″-rem are scale-free: they hold at every R ≥ R₀ := 8log₂‖c‖₁ + O(1) (the error-term floor).
Run the ENTIRE iteration at the minimal scale R₀ = O(log‖c‖₁):
  • defects of scale-R₀ collisions have supports of dim < R₀ = small: per-chunk quotient
    costs +R₀ queries only;
  • within-cluster objects have sparsity ≤ N·2^{O(R₀)}: Sanyal bounds their cost by
    √N·2^{O(R₀)}·polylog;
  • total over ~polylog·√N-many chunks: Õ(√N)·2^{O(R₀)} = Õ(√N)·poly(‖c‖₁).
NEW FLAGGED DEPENDENCE: the final cost is polynomial in ‖c‖₁. For the certificate to be
Õ(√N), minimal decompositions need ‖c‖₁ ≤ poly(N) — a coefficient bound for minimal exact
decompositions that is NOT currently known [OPEN — add to the risk register; plausibly
approachable via the rigidity/uniqueness theory; note ‖c‖₁ ≥ 1 always and ‖c‖₁ ≤ √N·‖c‖₂
with ‖c‖₂ controlled when separation is present, but clusters can inflate ‖c‖₂].

**Honest status after this session:** the rank-metric problem no longer looks like a monolith:
(concentrated supports → quotient + Step 2a) + (spread supports → enemy configuration →
separated-dead / clustered-Sanyal dichotomy) + (minimal-scale bookkeeping). The residual
risks are now (a) making the scale bookkeeping rigorous across iteration rounds, and (b) the
‖c‖₁ question. Neither looks like a wall; both look like work.

## 6f. The coefficient question (2026-08-01, thirteenth session): minimality ⟹ independence;
the λ_min formulation; partial results and the quantitative-independence conjecture

**1. Minimal decompositions have linearly independent phases [PROVED-HERE, standard].**
If {e(Q_i)} were dependent, Σa_ie(Q_i) = 0 nontrivially; adding t·a to c and choosing t to
kill one coefficient gives a strictly shorter exact representation — contradicting
minimality. Consequences: for a minimal decomposition the coefficient vector is UNIQUE given
the phase set, and the Gram matrix G (of the unit vectors e(Q_i) in L²) is nonsingular.
(Exact dependencies DO exist among quadratic phases — Gauss identities
(−1)^q = 2^{−ρ/2}Σ±χ give 2^ρ + 1 dependent phases — but minimal systems exclude them.)

**2. The λ_min formulation.** c = G^{−1}·(⟨f, e(Q_i)⟩)_i, so ‖c‖₂ ≤ λ_min(G)^{−1/2}‖f‖₂ and
‖c‖₁ ≤ √N‖c‖₂. The coefficient question is EXACTLY: how well-conditioned can N linearly
independent quadratic phases be forced to be? Equivalently (near-null-vector form): can
‖Σc_ie(Q_i)‖₂ ≪ 1/poly(N) with ‖c‖₂ = 1 and independent phases?

**3. Partial results [PROVED-HERE].**
  (a) Same-B clusters are internally ORTHONORMAL (e(Q)χ_α for fixed Q): λ_min = 1 within a
      cluster. Ill-conditioning can only come from cross-cluster interactions.
  (b) R-separated systems: λ_min ≥ 1 − (N−1)2^{−R/2} (Gershgorin; the note's rigidity
      theorem) — conditioning is perfect in the separated regime.
  (c) Structure of the Gram matrix in general: |G_{ij}| ∈ {0} ∪ {2^{−k/2}: k ≥ 1} (Gauss
      dichotomy — entries are QUANTIZED), and the exponent ρ_ij is a pseudometric. Test
      computation (geometric-decay Toeplitz chain, worst-phase choice): the symbol stays
      bounded below (≥ 1/3 in the alternating-phase chain) — the quantization + pseudometric
      structure resists the near-singular configurations that generic unit vectors allow.
  (d) A near-dependency ‖Σc_ie(Q_i)‖₂ = ε, ‖c‖₂ = 1 forces Σ_{i≠j}c_ic̄_j⟨e_i,e_j⟩ ≈ −1:
      Ω(1) of coherent negative cross-mass ⟹ by the B″ mechanism, near-dependencies carry
      cluster/energy structure — they cannot be "generic". [SKETCH: iterate to show
      near-dependencies live inside clusters, where (a) forbids them — a plausible route to
      the conjecture below.]

**4. Quantitative-independence conjecture [OPEN — risk register].** For every linearly
independent system of N quadratic phases, λ_min(G) ≥ 1/poly(N) (or at worst 2^{−polylog N}).
Route: (d) + within-cluster orthonormality. Standalone interest: conditioning of Gauss-sum
Gram matrices; also feeds the uniqueness/rigidity theory of the note.

**5. DECISION (final theorem shape).** [Superseded same day by §6g — the conjecture is FALSE
and the coefficient dependence is removable anyway.]

## 6g. Plausibility session on quantitative independence (2026-08-01, fourteenth session):
CONJECTURE FALSE; the operator-norm fix; and the true critical question exposed

**1. The conjecture is FALSE [counterexample, PROVED-HERE].** The *telescoping Gauss chain*:
disjoint 2-variable blocks with q_j = y₁^{(j)}y₂^{(j)}; start from the Gauss identity
(−1)^{q₁} = ½(1 + χ₁ + χ₂ − χ₁χ₂), drop one character, and repeatedly re-expand the residual
phase through the next block's identity (χ = χ·(−1)^{q_j}·(−1)^{q_j}, expanding one factor,
dropping one term). After k levels: N = 3k + 1 phases, coefficient vector with ‖c‖₂² ≤ 2,
and ‖Σc_ie(Q_i)‖₂ = 2^{−k}. INDEPENDENCE holds by a triangular block argument (level-j
phases are the only ones depending on block j; the top-level combination must vanish, induct
down). Hence λ_min(G) ≤ 2^{−2(N−1)/3}: EXPONENTIALLY ill-conditioned independent systems
exist. Anatomy: ill-conditioning arises from nearly-contained Gauss dependencies, and the
near-null image is itself a single phase — the ill-conditioned representation is a wildly
non-minimal representation of a short object. (Optional question v2: does a near-null vector
always have an image of small frank₃? Not needed below.)

**2. The operator-norm fix [PROVED-HERE — removes coefficients from the intake].** B″'s
error term was bounded crudely: Σ over high-rank quadruples of w_{ij}w̄_{kl}·G is a QUADRATIC
FORM in w, so |·| ≤ ‖G_high‖_op·‖w‖₂² ≤ (N²·2^{−R/2})·σ² — and the first moment likewise
≤ N·2^{−R/2}·σ. NO ‖c‖₁ anywhere. B″ and B″-rem restated with errors N²2^{−R/2}σ-type hold
with R₀ = 4log₂N + O(1), UNIFORMLY in the coefficients. The coefficient question exits the
program not by being answered but by being made irrelevant to the intake theorems. (The same
ℓ₂-ification applies to the §4f coefficient-extraction steps — to replicate in the
verification pass.)

**3. THE TRUE CRITICAL QUESTION EXPOSED — sparsity inflation of clusters.** With R₀ = Θ(log N)
forced by error floors, within-cluster objects g = Σc_ie(E_i) (ρ(E_i) < R₀) have character
sparsity up to N·2^{O(R₀)} = poly(N) with exponent > 1, and the within-cluster Sanyal cost
√(sparsity) can then EXCEED the Õ(√N) budget (e.g. √(N·N⁴) = N^{2.5}). Checks: pure rank-0
clusters (sparsity = term count) are FINE — cost √N·log, and the AND-phase's own 2ⁿ-term
expansion is consistent (cost n ≪ √N there). The danger is INFLATED clusters: rank-≈R₀ noise
makes sparsity ≫ term count. Minimality does NOT obviously forbid this — compression is what
clusters are, and minimality favors compression. So the program's decisive question is now:

  **Sparsity-inflation question [OPEN — replaces both the coefficient question and part of
  the scale bookkeeping as THE critical risk]:** can a minimal N-term exact decomposition of
  a unimodular (polynomial-phase) function contain a positive-weight cluster whose character
  sparsity exceeds N·polylog(N)? If NO (minimality caps inflation at polylog): the Õ(√N)
  certificate closes along the §6 chain. If YES: the certificate's true shape carries
  2^{O(R₀)} = poly(N) corrections, and the target statements must be re-calibrated (the AND
  application survives in weakened exponent form; exact shape to be worked out).

Candidate attacks on the inflation question: (a) re-clustering/minimality exchange arguments
(an inflated cluster admits alternative groupings; does some grouping shorten?); (b) the
balance identities applied WITHIN an inflated cluster (the E_i system has its own energy
structure at scale < R₀ — a second-level trichotomy); (c) hunt for a counterexample: f whose
minimal decomposition provably uses rank-R₀-noisy clusters (would refine the certificate
conjecture itself — informative either way).

## 6h. Verification round + inflation synthesis (2026-08-01/02, fifteenth session)

**Verification verdicts (main-session, scripts verify6_main.py in scratchpad):**
  • Telescoping Gauss chain (§6g.1): CONFIRMED in exact numerics for k = 2,3,4 — residual
    exactly 2^{−k}, ‖c‖₂² < 2, full rank (independence), λ_min ≤ 2^{−2(N−1)/3} with ~2×
    slack. One correction to the §6g description: the recursion's residual coefficients
    ALTERNATE in sign (−c_r/2 each level); norms as claimed. Conjecture-falsity stands.
  • Operator-norm fix (§6g.2): re-verified by hand — |w†Gw| ≤ ‖G‖_op‖w‖₂² holds for any
    (non-Hermitian) matrix via Cauchy–Schwarz; ‖G‖_op ≤ √(max-row-ℓ₁·max-col-ℓ₁) ≤
    N²2^{−R/2}. Fix stands; B″/B″-rem coefficient-free.
  • B″ trichotomy: numerically consistent on the address example (cluster-heavy case fires:
    C₁ = 1 at R = 1; E_R at rank-metric scale counts more quadruples than the exact-collision
    hand count — 3.5 vs 0.75 — as the definition intends). B″-rem: referee pass still
    PENDING (the killed agent never reached it) — carry forward.

**Hunter results (agent report, inflation-hunt.md; verdict leans YES on inflation):**
  • Lemma G [PROVED]: for independent atoms, compressible coefficient vectors form a finite
    union of proper subspaces — GENERIC clusters are exactly incompressible. Minimality
    alone cannot cap inflation; any cap must come from the unimodularity constraints
    (non-generic coefficients). Cluster-local exchange (attack (a)) is generically dead.
  • Every certified-minimal multi-term decomposition observed is inflated (ratio ≥ 2);
    the minimal Tprod₃ decompositions route through genuinely nonclassical depth-one atoms
    and are MORE inflated than the non-minimal engineered ones. AND_{2k}'s pair
    decomposition (N = 2^k, one cluster, sparsity N²) is the natural asymptotic candidate.
  • frank₃(AND₄) = 4 now FULLY CERTIFIED [NUMERICALLY-EXACT]: the complete 3-term search
    over the full nonclassical dictionary found 0 exact 3-term decompositions (t = 998s;
    infl_followup.out). So the AND₄ pair decomposition (N = 4, single cluster at R = 3,
    sparsity 16 = N², inflation ratio N) is a certified minimal inflated instance — the
    base case of the AND_{2k} asymptotic candidate family. (Job terminated after this
    result at user request — remaining queued targets were nice-to-haves.)

**SYNTHESIS — the question sharpens from sparsity to DIMENSION.** Inflation per se does NOT
break the budget: the within-cluster certificate cost is the spectrum's Fourier DIMENSION,
not √sparsity, and dim ≤ min(m·O(R₀), n, Õ(√sparsity)) (spectrum ⊆ union of m cosets of
dim < 2R₀). The observed inflated clusters (AND-type) have TINY dimension — consistent with
their tiny true certificate cost. Two structural remarks: (i) a cluster containing ~all the
weight is not a leaf but a RECURSION (recenter by e(Q*) and the within-cluster system is
again a quadratic-phase decomposition); (ii) the extremal-dimension linear objects (address
functions, dim ≈ √sparsity) are exactly the ones the calibration theorem shows are
COMPRESSIBLE in the quadratic dictionary — in direct tension with minimality. Hence:

  **DIMENSION QUESTION (final sharpened form of the inflation question):** can a minimal
  N-term decomposition contain a cluster with m ≫ √N terms whose spectrum dimension is
  ≈ m·R₀ (supports in general position), carrying Ω(1) weight? Equivalently: does
  minimality + unimodularity force within-cluster spectrum dimension ≤ Õ(√N)?
  The binding cost bound is min(m·O(log N), n); danger requires m ≫ √N AND general-position
  supports AND minimality — and remark (ii) suggests general-position/extremal-dimension
  configurations are precisely the quadratic-compressible ones. Attack next (by hand):
  the B″-rem-style balance applied WITHIN a big cluster (g enters unimodularity via
  |κ + e(Q*)g + …|² = 1), at second-level scales, targeting "minimal ⟹ within-cluster
  dimension ≤ Õ(√N + m^{1/2}·polylog)".

## 6i. THE INDEPENDENCE UPGRADE — Theorem A″ and the death-or-structure dichotomy
(2026-08-02, sixteenth session) [A″ PROVED-HERE; the rest is the identified program]

**Preliminary observation.** The danger configuration exists: a STAR CLUSTER — E_i = E_1 +
F_i with F_i rank-≤2 "direction" perturbations (e.g. B(F_i) = u_iu_iᵀ-type) in m independent
directions u_i — has pairwise ρ(E_i − E_j) ≤ 4 (a legitimate tight cluster at any scale)
while its spectrum dimension is ≈ m. So low cluster diameter does NOT force low dimension;
the dimension question is genuinely about whether MINIMALITY + UNIMODULARITY kill such
configurations. They do, generically, by the following upgrade:

**Theorem A″ (independence version of A′ — separation was never the point).** [PROVED-HERE]
Let |f| ≡ 1 with exact decomposition f = Σ_{i=1}^N c_ie(Q_i), c_i ≠ 0, N ≥ 2. Group ordered
pairs into difference classes mod constants; suppose (i) the system {1} ∪ {e(D_class)} is
LINEARLY INDEPENDENT (as functions), and (ii) some pair (i,j) has a singleton class. Then
c_ic̄_j = 0 — contradiction. In particular, if ALL classes are singletons (Sidon) and the
class-phase system is independent, no such decomposition exists.
*Proof.* 1 = |f|² = Σ|c_i|² + Σ_{classes} A_D e(D_rep) exactly; independence forces every
A_D = 0; a singleton class gives A_D = c_ic̄_je(γ_{ij}). ∎
The old Theorem A′ is the special case where rank-separation certifies independence via the
rigidity theorem. But EXACT independence — with no conditioning quantifier — suffices,
because the balance identity is exact. This unlocks the low-rank regime where Gauss/Gershgorin
arguments are useless (Gram entries ≥ 2^{−2}).

**Consequence — the death-or-structure dichotomy.** Since f EXISTS, the contrapositive of A″
says: for every pair (i,j) with c_i, c_j ≠ 0, EITHER its difference class collides (an exact
parallelogram: some (k,l) with D_kl ≡ D_ij mod constants) OR the full class-phase system has
a linear DEPENDENCY. Every weight-carrying pair is exactly-parallelogrammed or
dependency-witnessed — Theorem A upgraded from approximate to exact, with the failure modes
made precise and checkable.

**Application to the star cluster [worked, generic case]:** internal collisions require
u_iu_iᵀ + u_ju_jᵀ + u_ku_kᵀ + u_lu_lᵀ = 0, impossible for distinct directions (rank-1
symmetric summands must pair up); dependencies among the rank-≤2 class phases require shared
supports (a triangular/block argument as in the Gauss-chain shows distinct-direction systems
are independent). So a GENERIC star cluster carrying ≥ 2 nonzero coefficients contradicts
A″: generic high-dimension clusters are DEAD, and the adversary is forced into special
direction-structures (shared supports, cross-cluster collisions) — precisely the structures
that REDUCE dimension or create exploitable relations.

**Remaining bridge (the next by-hand target — the dimension theorem):** quantify
"special ⟹ small dimension": show that if a positive-weight cluster has spectrum dimension
≥ T, then it contains a sub-configuration whose classes are singleton and whose class-phases
are independent relative to the full system (⟹ A″-death, absurd), unless the
collision/dependency structure itself caps the dimension at T ≤ Õ(√N) or yields a
compression (contradicting minimality). Ingredients to develop: (a) collisions across
clusters force shared direction-structure — a counting/rank argument; (b) dependencies among
low-rank phases live on shared supports — dimension of the dependency-support lattice;
(c) the compressibility tension (§6h remark (ii)) as the closing move. ALSO STILL PENDING:
B″-rem referee pass (carried).

## 6j. B″-rem referee pass + the Sanyal closure of the constant-rank case
(2026-08-02, seventeenth session)

**1. B″-rem referee pass [DONE — self-referee; verdict SOUND].** Re-derived from scratch
with clean bookkeeping: group the system 𝒲 = {Q_i} ∪ {−Q_i} ∪ {D_ij} ∪ {0} into classes mod
(Λ + C); label-collisions across categories are EXACTLY the collision categories (0)–(3)
(D_ij vs ±Q_k are the triples; Q_i vs ±Q_j the pairs/sums; forced coincidences: Q_i vs −Q_i
via 2Q_i deg ≤ 1 — depth-partition/L5 handles; D_ij vs D_ji conjugates as in B″). Under
no-collisions + separation mod Λ, the op-norm error factor (coefficient-free, §6g.2 style,
error ≤ 4N′²·2^{−R/2}/(1−η)) multiplies the whole diagonal: Σ|a_W|² ≤ err·Σ|a_W|² ⟹ all
a_W = 0. Unpacking the diagonal components (|κ|²σ, σ²−S₄, a₀²): a₀ = 0 forces σ = 1−|κ|²;
|κ|²σ = 0 forces |κ| ≈ 0 or σ ≈ 0 — reproducing exactly the five-way statement: (DONE) when
|κ| ≈ 1, (2)-dominant when |κ| ≈ 0 (σ ≈ 1, S₄ ≈ σ²), and otherwise a collision category
fires. §6d's statement CONFIRMED; the full write-up needs the class-mod-(Λ+C) taxonomy
paragraph and the op-norm error propagation, both now specified here. (An eventual
independent referee pass remains desirable; no longer blocking.)

**2. THE SANYAL CLOSURE: dimension theorem for constant-rank clusters [PROVED-HERE].**
Reduction: a cluster re-centered by its best center has phases e(F_i) with ρ(F_i) ≤ r₀
(cluster radius). The cluster function (after recentering f′ = f·e(−Q*), still a unimodular
polynomial phase) factors through the span of the F_i-spectra; its ordinary sparsity is
≤ Σ_i 2^{ρ(F_i)} ≤ N·2^{r₀}. Now apply SANYAL'S THEOREM — which, per our original audit
(sanyal-notes.md §4.1), holds for UNIMODULAR functions (Boolean-ness enters only through
f·f̄ = 1; the complex-alignment loss costs constants): Fourier dimension ≤
O(√(sparsity)·log) = O(√(N·2^{r₀})·log N). Hence:
  • RANK-0 clusters: dimension ≤ Õ(√N) — literally Sanyal; the AND family sits here. ✓
  • CONSTANT-RANK clusters (r₀ = O(1)) — including the STAR CLUSTER danger case with any
    direction structure, generic or special: dimension ≤ Õ(√N). The A″ mechanism handled
    the generic case; Sanyal now covers ALL constant-radius cases uniformly. THE STAR
    CLUSTER IS DEAD as a budget threat. ✓
  • The certificate cost of a constant-radius cluster chunk: ≤ dimension + r₀ + 1 ≤ Õ(√N). ✓

**3. The residual gap — THE MIDDLE-RANK ANNULUS [the final enemy, sharply bounded].**
What survives all our tools: CENTERLESS clusters of radius r₀ ∈ (ω(1), O(log N)] — pairwise
differences < R₀ but no center within distance O(1). There: Sanyal costs √(N·2^{r₀}) (the
2^{r₀} inflation), direct query costs m, and sub-scale separation analysis is blocked by the
error floor (pairs at rank < R₀ never reach the N²2^{−R/2}-small regime). Scale-invariant:
choosing a different base scale reproduces the annulus. FINAL QUESTION OF THE PROGRAM:
  can Ω(1) weight sit on a CENTERLESS cluster of radius Θ(log N) in a minimal decomposition
  of a unimodular polynomial phase?
Candidate attacks: (a) A″/death-or-structure applied to the annulus pairs (their difference
phases have rank Θ(log N): spectra of size poly(N) — the independence question is a
poly-sized linear algebra question, maybe tractable via the triangular/support method);
(b) a Balog–Szemerédi-type argument INSIDE the annulus: pairwise-close-but-centerless is an
approximate-metric-space pathology that additive structure may forbid (in a group, a set of
diameter 2r₀ sits within r₀·O(1) of ... — false in general metric spaces but rank-metric
balls have the compression-subgroup structure: a centerless configuration must spread over
many compression subgroups — a counting handle); (c) honest note: this annulus is
structurally reminiscent of the intermediate-growth regimes that plague all of higher-order
Fourier analysis; it may be genuinely hard. But it is ONE question, about ONE narrow band of
scales, with all other regimes closed.

## 6k. The siege of the annulus (2026-08-02, eighteenth session)

**0. Clarification [trivial but reshaping].** Any cluster member is a center within the
diameter, so "centerless" clusters don't exist in the strong sense: the annulus is exactly
the clusters of DIAMETER Θ(log N) (radius and diameter comparable, both ω(1)).

**1. Dependency Thickness Lemma [PROVED-HERE, new].** Any exact linear dependency
Σ_D b_D e(D) = 0 among quadratic phases satisfies, on its support: 0 = b†Gb = ‖b‖₂² + b†G_off b
⟹ ‖G_off‖_op ≥ 1 ⟹ (Hermitian row-sum bound) some participating D has Gauss-neighborhood
mass Σ_{D′≠D} 2^{−ρ(D−D′)/2} ≥ 1. Dyadic corollary: an exact dependency among phases with
pairwise twisted ranks ≥ r has ≥ 2^{r/2}/O(log) participants — dependencies require
EXPONENTIAL-in-scale metric thickness. (Dependencies are decompositions of zero; zero is the
most structured function of all.)

**2. Collision-evasion is closed [assembled].** If an annulus cluster evades A″ mainly via
EXACT collisions (parallelograms), the exact-collision machinery (Step 2a: graph-BSG +
GGMT exponent-4 PFR + span-cost) applies with NO scale floor — exact additive combinatorics
is scale-free. Massive collision structure ⟹ module extraction ⟹ cheap chunk. KILLED.

**3. Dependency-evasion forces a THICKNESS CASCADE.** By the Thickness Lemma, dependencies
witnessing annulus pairs need their class phases to be rank-metrically thick at some dyadic
scale r: occupancy ≥ 2^{r/2}/O(log) in an r-ball. Two regimes:
  • r = O(1): constant-scale thickness ⟹ quadruple defects have O(1)-dim supports; counting
    (#supports ≈ n^{O(1)} ≪ #forced relations) gives SUPPORT CONCENTRATION ⟹ quotient by
    the common compression subgroup ⟹ exact collisions in the quotient ⟹ Step 2a. KILLED.
  • r = Θ(log): the thick ball is itself a cluster with diameter ≤ 2log(its size) — the
    annulus REPRODUCES at smaller size: a self-similar cascade. Descending, sizes shrink
    (occupancy ≥ 2^{r/2} forces size ≥ exponential in scale, so scales shrink as sizes do)
    and the cascade bottoms out at constant scale — which is killed. THE REMAINING WORK is
    the cascade bookkeeping: a potential argument showing the descent terminates with total
    extracted-structure cost Õ(√N) — i.e., that the adversary cannot sustain infinitely
    regenerating log-scale thickness without either exhausting N or dropping to a killed
    regime. Care point: thickness is vacuous when the ball is the whole sub-cluster
    (occupancy bound must bite against size — the informative regime is K ≥ 2^{r/2}), so
    the descent argument must track the size-vs-scale ratio, which improves strictly at
    each genuine descent step.

**Status after the siege session:** both evasion routes (collisions, dependencies) terminate
in extraction except through the self-similar cascade; the annulus question is reduced to
ONE termination/bookkeeping argument (with the honest caveat that self-similar structures
sometimes hide real hardness in exactly such bookkeeping). Next: the cascade potential.

## 6l. The cascade session: three new lemmas and the final extremal problem
(2026-08-02, nineteenth session)

**1. Strict super-criticality [PROVED-HERE, sharpens the Thickness Lemma].** For a
dependency among phases with pairwise ranks ≥ ρ_min: ‖G_off‖_op ≤ (K−1)·2^{−ρ_min/2}, so a
dependency requires K > 2^{ρ_min/2} STRICTLY. At exactly critical density (K = 2^{ρ_min/2},
"equidistant configurations"), λ_min ≥ 1/K > 0: independent — the critical configuration
itself cannot carry dependencies; only strictly super-critical ones can.

**2. Ball factorization [PROVED-HERE, makes the cascade exact].** Since the quadratics form
a group, D = D₀ + W exactly, so e(D) = e(D₀)e(W) pointwise: a dependency among phases in a
rank-r ball around D₀ holds IFF the same dependency holds among the rank-≤r phases {e(W_D)}.
The cascade descends EXACTLY (no error terms): annulus dependencies = dependencies among
rank-≤r phases, r = Θ(log N).

**3. Double-Covering Lemma [PROVED-HERE, new & strong].** In a MINIMAL dependency (circuit)
Σb_De(W_D) = 0, every character in any participant's spectrum is covered by ≥ 2 of the
participants' spectra. (A privately-covered character has coefficient b_D·(±2^{−ρ/2})·unit,
which must vanish, forcing b_D = 0 — contradiction with minimality of the circuit.)
Corollary: the scale-separation heuristic of §6i is now a theorem — a low-rank phase in a
circuit must have its (large-coefficient) spectrum doubly covered, quantifying how many
high-rank participants any mixed-scale dependency needs.

**4. Overlap bound [PROVED-HERE].** Spectra of e(W), e(W′) are cosets of the row-space
complements; rank subadditivity gives dim(rowsp∩) ≤ ρ(W) + ρ(W′) − ρ(W−W′), hence
|spectrum(W) ∩ spectrum(W′)| ≤ 2^{ρ(W)+ρ(W′)−ρ(W−W′)}: PAIRWISE-FAR phases have SMALL
spectral overlap — in tension with the double covering that dependencies require.

**5. THE FINAL EXTREMAL PROBLEM (the cascade's remaining core).** The stall point of the
cascade is the strictly-super-critical near-equidistant configuration: K > 2^{ρ*/2} phases,
pairwise ranks ≈ ρ*, in a ball of radius r ≈ ρ* — and by (2)+(3)+(4) a dependency there is
a system of K cosets (dimensions ≈ ρ*) that DOUBLY COVERS its union while pairwise overlaps
are ≤ 2^{2r−ρ*} ≈ 2^{ρ*}·(small). QUESTION (self-contained, finite, design-theoretic): can
K ∈ (2^{ρ*/2}, N²] cosets of dimension ~ρ* in F₂ⁿ-dual doubly cover their union under the
pairwise-overlap cap — with coefficients making the signed sum vanish? If NO (counting /
linear-algebra obstruction): dependencies at log-scale die; the cascade terminates; THE
CERTIFICATE PROGRAM CLOSES. If YES: the construction would be a candidate route to a genuine
annulus counterexample — informative either way. This problem is delegable and numerically
probeable at small ρ*.
Sanity anchors: the Gauss identity IS a legitimate circuit (one rank-ρ phase + 2^ρ characters:
double covering holds: each character covered by the big spectrum + itself... check: the
characters' 1-point spectra ⊂ the big coset ✓ each covered twice ✓; occupancy: K = 2^ρ + 1
phases with pairwise ranks... character-character distances are 0 — NOT super-critical at
scale ρ: consistent with our framework: Gauss circuits are mixed-scale, not annulus-type ✓).
The question is whether circuits can exist with all pairwise distances ≈ ρ* — no known
example; my conjecture: NO for ρ* ≥ C·log K, via a second-moment count of covered characters
against the overlap cap.

**Honest status:** cascade termination NOT yet closed; but the remaining core is now a
concrete finite extremal problem about doubly-covering coset systems, with a conjectured
answer and a counting attack — no longer amorphous "bookkeeping".

## 6m. The constants game and the circuit-exponent question
(2026-08-02, twentieth session — reasoning only, per Farrokh's standing directive)

**1. The plain second-moment count is VACUOUS [honest negative, worked].** At ball radius
r ≈ ρ*, the overlap cap 2^{2r−ρ*} ≈ 2^{ρ*} is too weak: the covering count yields only
K ≥ 2^{2ρ*−2r} ≈ 1. Double covering + overlap alone do not close the problem.

**2. Projection identity [PROVED-HERE].** For any circuit, projecting the dependency onto
each participant: b = −G_off·b exactly (b is a (−1)-eigenvector of the off-diagonal Gram).
Corollary (nonvanishing-row lemma): summing |b_j| ≤ Σ_{D∈Z_j}|b_D|·2^{−ρ*/2} over j, where
Z_j = {D : ⟨e(W_D), e(W_j)⟩ ≠ 0}: some row has |Z_j| ≥ 2^{ρ*/2} NONZERO Gram entries. By
the Gauss dichotomy, nonzero entries are an algebraic alignment condition (the difference's
spectrum coset passes through the origin): circuits force massive alignment structure.

**3. Constructible circuits are exponentially super-critical [PROVED-HERE].** The map
q ↦ e(q) is a group homomorphism (pointwise products), so a k-dimensional space V of
quadratics with min-rank ≥ ρ* yields 2^k phases = the characters of z ↦ (q₁(z),…,q_k(z))
composed with Φ; dependencies exist IFF Φ's image is deficient. Equidistribution (bias
≤ 2^{−ρ*/2} for every nonzero combination) forces a FULL image whenever k < ρ*/2 — matching
strict super-criticality — and in general deficiency requires 2^k > |image|, where the image
can only be smaller than F₂^k if k > n. So group-constructed circuits require K > 2^n:
exponentially above the critical density 2^{ρ*/2}. (Rank-metric-code subspaces of dimension
≫ n with min-rank ρ* exist, so such circuits DO exist — but only at size > 2^n.) In the
annulus application K ≤ N² ≪ 2^n: group circuits are EXCLUDED by the budget. The known
world of circuits sits at ≥ 2^n; the needed world sits at ≤ N²; the gap is exponential.

**4. THE CONSTANTS GAME [PROVED reduction — the program's final question, now an exponent].**
The clustering scale is OURS to choose: R₀ = C·log₂N with C = 4 forced by error floors, and
any C ≥ 4 available. Annulus dependencies live at scales ρ* ≈ C·log₂N with participant
budget K ≤ N² = 2^{2log₂N}. Hence: IF every circuit with pairwise ranks ≥ ρ* requires
K ≥ 2^{(1/2+ε)ρ*} for some fixed ε > 0, THEN annulus circuits would need
2^{(1/2+ε)·4log₂N} = N^{2+4ε} > N² participants — impossible: the annulus DIES, the cascade
terminates, and the certificate program CLOSES. The entire program is now equivalent to:

  **CIRCUIT-EXPONENT QUESTION: does every exact linear dependency among quadratic phases
  with pairwise twisted ranks ≥ ρ* have size ≥ 2^{(1/2+ε)ρ*} for some fixed ε > 0?**

Anchors bracketing the truth: lower bound 2^{ρ*/2} (strict; §6l.1); all known constructions
at ≥ 2^n (item 3). Only a sliver of the exponential gap is needed: exponent 1/2 → 1/2 + ε.

**5. The G²/phase-cancellation route to ε = 1/6 [identified attack].** From b = −G_off·b:
‖b‖₂² = b†G_off²b. The entries of G_off² are sums Σ_D ⟨e_j,e_D⟩⟨e_D,e_l⟩ of ±-phased Gauss
products; SQUARE-ROOT CANCELLATION in these phase sums would give ‖G_off‖_op ≤ K^{3/4}2^{−ρ*/2},
hence K ≥ 2^{2ρ*/3} — exponent 2/3, far more than needed. The Gauss-sum phases are quadratic
data in the configuration; total adversarial alignment of them is itself an exact algebraic
constraint — death-or-structure one level deeper: either phases cancel (⟹ exponent 2/3 ⟹
program closes) or the alignment structure is extractable. Making one branch of this
dichotomy rigorous is the next by-hand target.

## 6n. The homogeneous breakthrough: circuits force thick spans, thick spans are
extractable (2026-08-02, twenty-first session — reasoning only)

**1. Trace re-derivation [PROVED-HERE, cleaner].** b = −G_off b ⟹ G_off² has eigenvalue 1
⟹ 1 ≤ tr(G_off²) = Σ_{j≠D}|G_{jD}|² ≤ K²2^{−ρ*}: super-criticality by trace. Higher traces
give nothing without cancellation; the gain must come from VANISHING entries or phases.

**2. Vanishing-entries route [PROVED-HERE, conditional].** If each row has ≤ K^{1−c}
nonzero (= aligned) entries, then tr(G_off²) ≤ K^{2−c}2^{−ρ*}, so K ≥ 2^{ρ*/(2−c)} —
exponent 1/(2−c) > 1/2. But fully-aligned configurations exist (all-homogeneous phases have
ALL Gauss sums nonzero), so this route alone cannot close the homogeneous case — which
instead closes as follows.

**3. Homogeneous circuits = sparse vanishing on the image [PROVED-HERE].** For homogeneous
classical W's: q ↦ (−1)^q is a homomorphism, so with V = span{W_D} (dim k) and
Φ: z ↦ (basis-evaluations) ∈ F₂^k, the phases are distinct characters of F₂^k composed with
Φ. A circuit Σb_De(W_D) = 0 is EXACTLY a K-sparse character-combination F on F₂^k vanishing
on S := image(Φ).

**4. Uncertainty ⟹ image deficiency ⟹ SPAN THICKNESS [PROVED-HERE].** By our L3 (Gur–Tamuz
on F₂^k), a nonzero K-sparse F is nonzero on ≥ 2^k/K points, so S misses ≥ 2^k/K values.
But an unattained value v forces 0 = 2^{n−k}(1 + Σ_{λ≠0}(−1)^{⟨λ,v⟩}bias(λ·W)) with
bias(λ·W) = ±2^{−rank(λ·W)/2}, hence T(V) := Σ_{λ≠0}2^{−rank(λ·W)/2} ≥ 1: dyadically, the
SPAN of any homogeneous circuit contains ≥ 2^{r/2}/O(log) elements of rank ≤ r for some r ≤
2log₂ dim-scale — the Thickness Lemma reappears at the level of the SPAN, proved by a
completely different route (uncertainty + equidistribution, not Gram norms).

**5. Thick spans are EXTRACTABLE [the closing move; one citation-or-proof gap].** A subspace
containing ≥ 2^{r/2} elements of rank ≤ r should, by compression-space structure theory
(linear spaces of low-rank symmetric matrices; Meshulam-type dimension bounds over F₂ —
STATUS: the exact counting version needed here is flagged as [GAP-α], citable-or-provable),
concentrate its low-rank part on a common support U of dimension O(r). Then QUOTIENT by
H_U (cost dim U = O(r) = O(log N) queries): in the quotient the span has T < 1 ⟹ full
image ⟹ the characters are independent on the image ⟹ THE DEPENDENCY DIES. So homogeneous
circuits are not impossible — they are EXTRACTABLE: their existence forces compression
structure that costs O(log N) queries to remove, after which A″ applies in the quotient.
STRATEGIC NOTE: this is even better than the exponent improvement the constants game asked
for — instead of making annulus circuits impossible, it makes them CHEAP: the
dependency-evasion route terminates in extraction, matching every other route of the siege.

---
# PART II — opus5 branch (from 2026-08-02). Reasoning only, no scripts.

## 7.1 GAP-α is FALSE as stated [counterexample, PROVED]

Claim tested: "a subspace V ⊆ Sym_n(F₂) with ≥ 2^{r/2} elements of rank ≤ r has its low-rank
part on a common support U, dim U = O(r)."

**Counterexample: the diagonal space.** V = {Diag(d) : d ∈ F₂ⁿ} (legitimate twisted forms:
Diag(d) = B(Q) for Q = ¼Σ_a d_a|z_a|, a genuine nonclassical quadratic phase). rank(Diag(d))
= |d|, so V has Σ_{i≤r}C(n,i) ≈ n^r elements of rank ≤ r — hugely thick — yet their supports
are ALL the weight-≤r coordinate sets: no common O(r)-dim support exists. Also
T(V) = Σ_{d≠0}2^{−|d|/2} = (1+2^{−1/2})ⁿ − 1 ≈ 1.707ⁿ ≫ 1, so V is "thick" in the §6n sense.
∎

**Why §6n's argument is not dead: the diagonal space carries NO circuits [PROVED].** The
phases are e(Q_d) = ⊗_a v_{d_a} with v_0 = (1,1), v_1 = (1,i) ∈ C² (per-coordinate tensor
factors). Since v_0, v_1 are linearly independent in C², the 2ⁿ tensor products are a BASIS of
C^{2ⁿ}: all diagonal phases are linearly independent, so no dependency exists there. ∎
Moral: thickness of the span is NOT the right certificate for extractability — §6n.5 must be
re-derived from the CIRCUIT itself (which is more than its span). The §6n chain (1)–(4) —
homogeneous circuit ⟹ sparse vanishing on image ⟹ image deficiency ⟹ span thickness — stands;
only the closing move (5) fails, and GAP-α is retired as a target.

## 7.2 Prism rigidity: unimodularity kills common-difference doubling [PROVED]

**Theorem P.** Let f = Σ_{i=1}^m [a_i e(Q_i) + b_i e(Q_i + D)] be exact and unimodular, with
all a_i, b_i ≠ 0, D ≠ 0 fixed, and the Q_i "generic" (the only coincidences among the 2m
phases' pairwise differences are the forced ones). If the class system is independent, then
m ≤ 2.
*Proof.* For i≠j the class of Q_i − Q_j contains exactly the ordered pairs ((i,0),(j,0)) and
((i,1),(j,1)), so balance (L4(b)) gives a_iā_j + b_ib̄_j = 0. Put b_i = t_ia_i: t_it̄_j = −1
for all i≠j. For distinct i,j,k: (t_it̄_j)(t_jt̄_k) = |t_j|²t_it̄_k = (−1)(−1) = 1 while
t_it̄_k = −1, forcing |t_j|² = −1. Contradiction for m ≥ 3. ∎
Consistency: m = 2 is solvable (t_1 = 1, t_2 = −1) and is EXACTLY the coefficient pattern
(½,½,½,−½) of the t=1 calibration function ✓. Corollary: the naive "every difference doubled
by a common shift" configuration — the obvious way to keep additive energy at the trivial
threshold while keeping span dimension ≈ N/2 — is unimodularity-forbidden.

## 7.3 QUANTITATIVE NO-GO: B″ can never feed BSG [PROVED — kills §6c Step 2a as designed]

B″ case (3) delivers weighted energy E_R ≥ 1/2. In the balanced regime |c_i|² = 1/N (which
the adversary may always choose, and which case (2) of B″ explicitly permits since M = 1/N),
each colliding quadruple contributes N^{−2}, so B″ guarantees only
    #(non-diagonal, non-conjugate colliding quadruples) ≥ N²/2.
Additive energy at this level is the TRIVIAL threshold: E(A) ≥ N² holds for every set, and
E = Θ(N²) is the Sidon/near-Sidon regime. Balog–Szemerédi–Gowers requires E ≥ N³/K to output
structure with poly(K) loss; here K ≈ N, so BSG (and a fortiori the PFR step) is VACUOUS.
Hence the §6c "Step 2a" pipeline (dyadic levels → graph-BSG → GGMT-PFR → span-cost) cannot be
driven by B″: the energy Fable's intake theorem produces is a factor N/polylog short of the
BSG threshold. §6c's economics check on the calibration function was not a counterexample to
this: that family has E ≈ N^{2.5}, i.e. it is energy-rich for reasons B″ does not supply.
**Status:** the extraction architecture needs a stronger intake than B″. Repair candidate:
the moment hierarchy (§7.4).

**Remaining gaps, named (Fable's list, updated):** [GAP-α] RETIRED — false (§7.1); the F₂
compression-structure theorem (subspace with many
low-rank points ⟹ low-rank part concentrated on O(r)-dim support) — classical-flavored,
needs citation or proof; [GAP-β] the non-homogeneous branch (affine/depth-one parts):
mechanisms identified — alignment conditions either vanish entries (route 2 exponent gain)
or impose the affine structure; expected to combine routes 2 + 3–5; [GAP-γ] final assembly:
thread the extraction through the cascade/iteration bookkeeping and state the certificate
theorem. These three are the program's complete remaining task list.

## 5. Dead ends recorded

- Affine-only restriction: merging a pair at twisted-rank distance R costs ~R/2 codimension per
  merge; economics cap at linear certificates. (This is why [Lab22]/[PSV22]-style subspace
  methods stop at Ω(n).)
- Bounded-N case analysis: asymptotically uninformative for the certificate shape; the only
  value is harvesting compression examples (addressing, clustering — both already known).
- THE CONDITIONAL SEPARATED-REGIME PROGRAM (2026-08-01): Theorem B/Phase 1/Phase 2 for
  (R,m)-persistently separated systems, and the conditional AND corollary — VACUOUS by
  Theorem A′ (separated ⟹ single term; the regular branch is empty for unimodular targets).
  Salvage: B.1/B.2 (atom machinery), the two-case potential lemma, chain-Parseval, the
  best-of-4-branch alignment arithmetic, the swamp/idempotency mechanism — all reusable in
  the cluster program. Lesson: the failed write-up was maximally informative — it converted
  a two-branch design into a one-branch program and prevented a content-free paper section.

## 7.4 THE MOMENT HIERARCHY [new tool — repair candidate for the §7.3 no-go]

Fable used only the 2nd moment |f|² = 1. The identities |f|^{2k} = 1 give further constraint
systems. Logical status (important): if the order-2 class system is INDEPENDENT, all class
sums A_D vanish and the higher identities follow automatically — no new content. The
hierarchy has content EXACTLY in the dependent branch (circuits), i.e. precisely the branch
that blocks the annulus:
  • 2nd moment: Σ_D A_D e(D) = 0 ⟹ in the dependent branch (A_D) is a nonzero vector of the
    circuit space, not necessarily 0.
  • 4th moment: the square must vanish too: Σ_{D,D'} A_D A_{D'} e(D + D') = 0 — the class-sum
    vector must be a circuit whose sumset-square is again a circuit.
  • 2k-th: all k-fold products remain circuits.
Since circuits are rank-metrically THICK (§6k.1, §6n.4), a vector all of whose powers stay
circuits is pushed toward support closed under iterated sumsets ⟹ subgroup structure ⟹ the
span-cost lemma converts it to cheap queries. This is the first tool that could yield subgroup
structure WITHOUT BSG, sidestepping §7.3 entirely.
Sanity: near-Sidon sets (E = Θ(N²) — the §7.3 adversary) have generic 4-fold combinations
uniquely represented, and the 4th-moment identity then forces c_ic̄_jc_kc̄_l = 0 — a
contradiction. So the 4th moment kills the §7.3 adversary whenever some 4-fold combination is
uniquely represented. CONCRETE NEXT LEMMA: "E(A) = O(N²) ⟹ some 4-fold combination
Q_i−Q_j+Q_k−Q_l is uniquely represented (with nonzero coefficient product)", quantitatively.

## 7.5 DIRECT ROUTE TO AND, bypassing the certificate entirely [PROVED parts + one conjecture]

Let δ = δ_{x₀}; the AND-phase is 1 − 2δ_{1ⁿ}, so frank₃(AND-phase) = frank₃(δ) ± 1.
Let δ = Σ_{i=1}^N c_i e(Q_i) be exact and minimal (so the Gram matrix G is invertible).
  (a) ⟨δ, e(Q_j)⟩ = 2^{−n}·(unit) for every j ⟹ **Gc = 2^{−n}u with |u_j| = 1 for all j**.
  (b) δ(x₀) = 1 ⟹ ‖c‖₁ ≥ 1.
  (c) c = 2^{−n}G^{−1}u ⟹ 1 ≤ ‖c‖₁ ≤ 2^{−n}√N‖G^{−1}u‖₂ ≤ 2^{−n}N/λ_min(G), hence
      **N ≥ λ_min(G)·2ⁿ**  [PROVED].
Any bound λ_min ≥ 2^{−g(N)} for N-element quadratic-phase systems gives g(N) + log N ≥ n;
with g(N) = Õ(√N) this yields N ≥ n²/polylog — THE AND MILESTONE — with no certificate lemma,
no clusters, no BSG. BUT the telescoping Gauss chain (§6g.1) has λ_min ≤ 2^{−2(N−1)/3}, so
g(N) = Θ(N) in general and the plain route caps at N ≳ n (the known bound). The exploitable
gap: ill-conditioning must be compatible with the SPECIFIC right-hand side, which by (a) is
FLAT (all |(Gc)_j| equal).
  **FLAT-RHS CONJECTURE [sharpened target]:** for every N-element quadratic-phase system,
  max{‖G^{−1}u‖₁ : |u_j| = 1 ∀j} ≤ 2^{Õ(√N)}.
This suffices for N ≥ n²/polylog by (b)+(c). Evidence: the chain's near-null vector has
geometrically decaying coefficients and a SINGLE-phase image (concentrated spectrum), whereas
δ's flat spectrum forces every coordinate of Gc to be equally tiny — visible tension.
Fourier form: δ = Σc_ie(Q_i) forces ∪_i spec(Q_i) to cover all 2ⁿ characters with near-perfect
cancellation |Σ_{i∋α}c_iγ_{i,α}2^{−ρ_i/2}| = 2^{−n} at EVERY α; under square-root-cancellation
heuristics this alone gives N ≥ 2^{Ω(n)} (Hatami), so the entire content is the
perfect-alignment structure of Gauss-sum phases (the §6m.5 question) — but the target here
(n², not exponential) is modest.

## 7.6 FLAT-RHS CONJECTURE IS FALSE; but the delta route survives in sharper form [PROVED]

Falsification: for the telescoping chain, let b be the near-null unit vector (λ_min ≈ 2^{−2N/3}).
Choosing u_j := b̄_j/|b_j| (flat, |u_j| = 1) gives ⟨u,b⟩ = ‖b‖₁ ≥ 1, so
‖G^{−1}u‖₂ ≥ ‖b‖₁/λ_min ≥ 2^{2N/3}. Hence max over flat u is exponential. ∎
BUT in the application u is NOT adversarial: u_j = conj(e(Q_j(x₀))) is the EVALUATION vector at
the isolated point. The surviving question is whether an evaluation vector can align with a
near-null direction. Averaging: (1/2ⁿ)Σ_x |⟨u^{(x)}, b⟩|² = b†Ḡb ≈ λ_min, so ALL BUT a
2^{−n}-fraction of evaluation vectors are nearly orthogonal to b; the decomposition needs the
single point x₀ to be the exception. This is the correct sharpened form.

## 7.7 THE CONDITIONING ROUTE: what the best possible bound on this route is [PROVED framing]

From §7.5(c): frank₃(δ) = N ≥ λ_min(G)·2ⁿ. Equivalently, with G = 2^{−n}W†W (W = 2ⁿ×N matrix
of phase values), the content is an ANTICONCENTRATION statement:
  **CONDITIONING CONJECTURE.** For any N distinct quadratic phases and any unit c ∈ C^N,
      E_x |Σ_i c_i e(Q_i(x))|² ≥ 2^{−cN}  for an absolute constant c.
  Consequence: frank₃(δ_n) ≥ (n − log₂N)/c, i.e. a LINEAR-in-n bound with constant 1/c.
Calibration of what is attainable: the telescoping chain (§6g.1) forces c ≥ 2/3, and if the
chain is extremal (c = 2/3) the route yields **frank₃(δ) ≥ 1.5n** — a 3× improvement on the
n/2 record of Lovett–Williams, by a completely different (analytic, not Chevalley–Warning)
mechanism. Note this route CANNOT give superlinear bounds: c is an absolute constant. So it is
a "consolation prize" route: new technique, better constant, no asymptotic breakthrough.
Attack sketch (dual recursion): normalize Q_N = 0; on the spectral coset C_1 of the
largest-coefficient phase, cancellation forces
  c_1 2^{−ρ_1/2} + Σ_{j≥2} c_j 2^{−ρ_j/2}·(quadratic phase in α)·1[α ∈ C_1∩C_j] ≈ 0,
again a quadratic-phase identity, on the dual side, with one fewer free term but an enlarged
dictionary (phases restricted to sub-cosets). Induction on N with the enlarged dictionary is
the natural line.

## 7.8 A NEW UPPER BOUND FOR THE QUADRATIC UNCERTAINTY PRINCIPLE [PROVED — nontrivial]

**Theorem U.** frank₃(δ_{0^n}) ≤ 4^{n/3}, hence the AND-phase (−1)^{x_1⋯x_n} = 1 − 2δ_{1^n}
satisfies frank₃ ≤ 4^{n/3} + 1 = 2^{0.667n} + 1.
*Proof.* Block of size 3: on F₂³ the Hamming weight |z| takes the four values 0,1,2,3, which are
DISTINCT residues mod 4, so by character orthogonality on Z_4,
    1[|z| = 0] = ¼ Σ_{a∈Z_4} i^{a|z|},
and each i^{a|z|} = e(a(|z_1|+|z_2|+|z_3|)/4) is a legitimate nonclassical quadratic phase
(depth-one, per-coordinate — the Tao–Ziegler canonical form). So frank₃(δ_{0³}) ≤ 4.
δ_{0^n} = ⊗_{blocks} δ_{0³} and frank₃ is submultiplicative under tensor products (multiply the
decompositions; block phases add, staying in the dictionary), giving 4^{n/3}. ∎
Remarks. (i) The classical (Boolean-phase) dictionary cannot do this: the construction uses
genuinely NONCLASSICAL depth-one phases, another instance of the nonclassical dictionary
earning its keep. (ii) Small cases: frank₃(δ_{0²}) ≤ 3 explicitly
(δ = ½·1 + ((1+i)/4)i^{|z|} + ((1−i)/4)i^{−|z|}, verified at all four points by hand), giving
the weaker 3^{n/2} = 2^{0.79n}; the size-3 block is better. (iii) Block size 4 costs 8
(weights 0 and 4 collide mod 4; separating them costs a factor 2), i.e. 2^{0.75n} — worse. So
b = 3 is the optimum of this family. (iv) Any block b with frank₃(δ_{0^b}) < 4^{b/3} improves
the exponent; the truth of the QUP is between the n/2 lower bound and 2^{0.667n}.

## 7.9 HARDNESS CALIBRATION: the certificate lemma implies a super-linear QUP bound [PROVED]

rank₃(δ_{0^n}) ≥ n/3 (CW-nc, §4c). If the certificate lemma holds in the form
rank₃(f) ≤ Õ(√(frank₃(f))) for unimodular polynomial phases, then applying it to the AND-phase
gives frank₃ ≥ n²/polylog. So **the certificate lemma is at least as hard as proving a
super-linear lower bound for the quadratic uncertainty principle** — the problem Hatami posed
in 2011, that Williams (CCC 2018) singled out as beyond current techniques, and whose record
(n/2, Chevalley–Warning) has not moved since. Consequence for planning: proving the certificate
lemma outright is not a realistic target for this program. The realistic deliverables are
(i) new techniques with sub-quadratic gains, (ii) no-go/barrier theorems delimiting the
approach, (iii) upper bounds (§7.8), (iv) structural theorems of independent interest
(A″, prism rigidity, thickness, double covering).

## 7.10 BARRIER THEOREM: Gram-level arguments cannot beat O(n) [PROVED]

Formalize the class of arguments used throughout Parts I–II for the delta/AND target: they
consume (i) the Gram matrix G of the phase system and (ii) the evaluation vector
w = (e(Q_j(x₀)))_j at the isolated point (equivalently, the correlation vector, since
⟨δ, e(Q_j)⟩ = 2^{−n}w̄_j). The exact content of the pair (G, w) is the single scalar equation
    **w†G^{−1}w = 2ⁿ**
(from c = 2^{−n}G^{−1}w̄ and c^Tw = δ(x₀) = 1). Since w†G^{−1}w ≤ ‖w‖₂²/λ_min = N/λ_min, the
STRONGEST conclusion derivable from (G, w) alone is N ≥ λ_min(G)·2ⁿ. The telescoping Gauss
chain realizes λ_min = 2^{−2(N−1)/3−O(1)}, so a system with N = 1.5n + O(log n) already
satisfies the constraint: no contradiction is derivable below that size.
**Therefore: no argument whose only inputs are the Gram matrix and the evaluation vector can
prove a QUP lower bound better than 1.5n + O(log n).** In particular the conditioning route
(§7.7) is capped at Θ(n) by construction, and any super-linear bound must use strictly finer
data — e.g. the joint value-distribution of the map x ↦ (Q_1(x),…,Q_N(x)) (which the class
structure of §§A″/B″ partially sees), not merely its second-order statistics. This is the
precise sense in which the analytic half of the program is closed.

## 7.11 ★ THEOREM H (coset rigidity): THE CERTIFICATE LEMMA IS TRUE FOR PRODUCT
CONFIGURATIONS, WITH THE ADDRESS FUNCTION EXTREMAL [PROVED — best result of the opus5 branch]

**Setting.** Let H be a finite subgroup of the group 𝒬 of nonclassical quadratics mod constants,
and let Q_1,…,Q_m be representatives of distinct H-cosets that are *generic mod H*: for
(i,j) ≠ (k,l) with i≠j, k≠l, the differences satisfy Q_i − Q_j ∉ Q_k − Q_l + H (a Sidon
condition modulo H). Consider the "product configuration"
    A = {Q_i + η : i ∈ [m], η ∈ H},  N = |A| = m·h,  h = |H|,
and an exact decomposition f = Σ_{i,η} c_{i,η} e(Q_i + η) of a unimodular f, all c_{i,η} ≠ 0,
with the class-phase system linearly independent.

**Theorem H.** m ≤ h.
*Proof.* Fix i ≠ j and τ ∈ H. By genericity, the difference class of Q_i − Q_j + τ consists
exactly of the ordered pairs ((i,η),(j,η−τ)) for η ∈ H, and each such pair realizes the class
value exactly. The balance identity (L4(b), available since the class system is independent)
gives
    Σ_{η∈H} c_{i,η} c̄_{j,η−τ} = 0   for every τ ∈ H.
So the cross-correlation of the vectors c_{i,·}, c_{j,·} ∈ C^H vanishes identically; by the
cross-correlation theorem on the finite abelian group H,
    ĉ_i(χ)·conj(ĉ_j(χ)) = 0  for every character χ ∈ Ĥ.
Hence the Fourier supports S_i := {χ : ĉ_i(χ) ≠ 0} are pairwise DISJOINT. Each S_i is nonempty
(c_{i,·} ≢ 0), so m ≤ Σ_i|S_i| ≤ |Ĥ| = h. ∎

**Corollary H1 (certificate lemma for product configurations).** For such f,
    rank₃(f) ≤ dim span(A) + 1 ≤ m + rank(H) + 1 ≤ √N + log₂N + 1 = Õ(√N),
using m ≤ h, mh = N ⟹ m ≤ √N, and rank(H) ≤ log₂h ≤ log₂N (H has exponent 4, so its minimal
number of generators is ≤ log₂|H|). ∎
So the d = 3 certificate lemma — hence the √N exponent conjectured throughout this program —
is a THEOREM for all product configurations.

**Tightness.** The calibration function F_r of Part I is exactly this configuration with
H = the character group {⟨α,x⟩ : α ∈ F₂^t} (h = r) and the m = r block quadratics q_{x'}:
m = h = r, N = r², dim span = r + t. Theorem H is tight (m = h) and Corollary H1 is tight
(Õ(√N)) on it. So the extremal example of the whole program is the extremal example of
Theorem H.

**Corollary H2 (generalizes §7.2).** Prism rigidity is the case h = 2: m ≤ 2, matching the
hand computation there. Theorem H also re-proves A′/A″ in the case H = {0} (m ≤ 1: no
multi-term unimodular decomposition with fully generic phases).

**Mechanism, stated plainly.** Unimodularity forces the coefficient profiles of distinct orbits
to occupy DISJOINT Fourier modes of the symmetry group H. The symmetry group therefore has to
be at least as large as the number of orbits — which is precisely the trade-off that pins the
certificate cost at √N: many orbits (expensive to determine) force a large symmetry group
(cheap to determine, since a subgroup costs only log|H| generators), and vice versa.

**Route to the general case [next target].** For an arbitrary minimal decomposition, take H to
be an approximate symmetry group of the phase set A (e.g. generated by the differences of high
multiplicity in the difference multiset). The balance identities give vanishing
cross-correlations along H-translates whenever the corresponding classes are "clean" (no extra
coincidences); the obstruction to running the argument verbatim is (i) A need not be a union of
H-cosets (partial orbits), and (ii) unclean classes mix orbits. A robust version — "disjointness
of Fourier supports up to an error controlled by the class-collision defect" — would give the
certificate lemma in general and, by §7.9, a super-linear QUP bound. This is now THE target.

## 7.12 ★★ THE AUTOCORRELATION REDUCTION: the certificate lemma (independent branch)
IS Sanyal's theorem on the dual group [PROVED — the structural breakthrough]

**Setup.** f unimodular, f = Σ_{i=1}^N c_i e(Q_i) exact, all c_i ≠ 0, constants absorbed into
the c_i (so each phase function p_i := e(Q_i) satisfies p_i⁴ = 1). Let Γ := ⟨p_1,…,p_N⟩ inside
the multiplicative group of functions — a finite abelian group of exponent dividing 4. Define
    C : Γ → C,   C(p_i) = c_i,  C = 0 off {p_i}.
Assume the CLASS SYSTEM IS INDEPENDENT: the distinct functions {p_ip_j^{-1}} ∪ {1} are
C-linearly independent. (This is the branch complementary to circuits/dependencies.)

**Step 1 (balance = perfect autocorrelation).** 1 = |f|² = Σ_{i,j}c_ic̄_j p_ip_j^{-1}
= Σ_{g∈Γ} R_C(g)·g, where R_C(g) = Σ_{p} C(p)conj(C(pg^{-1})) is the autocorrelation. By
independence, matching coefficients: R_C(g) = 0 for g ≠ 1 and R_C(1) = Σ|c_i|² = 1.
So **C has perfect autocorrelation** — equivalently, by Fourier inversion on Γ,
    **|Ĉ(ξ)| = 1 for every ξ ∈ Γ̂**  (Ĉ is UNIMODULAR).

**Step 2 (dualize).** Put U := Ĉ: Γ̂ → C. Then U is unimodular and its Fourier transform is
(up to normalization) C, whose support is the phase set A = {p_i}, of size N. That is:
**U is a unimodular function on the abelian group Γ̂ with Fourier sparsity N, and the Fourier
dimension of U — the rank of the group generated by its spectrum — equals rank(Γ)**, which is
precisely the quantity the span-cost lemma converts into a certificate:
    rank₃(f) ≤ rank(Γ) + 1.

**Step 3 (apply the degree-2 theorem).** Sparsity-versus-dimension for unimodular functions
(Sanyal, ToC 2019: Fourier dimension ≤ O(√s·log s) for sparsity s; the proof uses Boolean-ness
only through f·f̄ = 1, see sanyal-notes.md §4.1, so it extends to unimodular values at constant
loss) gives rank(Γ) ≤ O(√N log N), hence
    **rank₃(f) ≤ Õ(√N) — THE CERTIFICATE LEMMA, in the independent-class branch.**

**Scope of Step 3 (honest).** (i) If all Q_i are CLASSICAL, then Γ has exponent 2, Γ̂ ≅ F₂^k,
and Sanyal applies on the nose (modulo unimodular-vs-Boolean, which the audit supports).
(ii) In general Γ has exponent 4 and one needs the Z_4-analogue of Sanyal — a
sparsity-vs-dimension theorem over finite abelian groups of bounded exponent. LITERATURE
QUESTION (open in this file): is that known? Even the weaker exponents suffice below.
(iii) Any bound dim ≤ O(s^{1−c}) suffices for a super-linear conclusion; e.g. the earlier
O(s^{2/3}) bound of Sanyal's ICALP version, or the O(s/log s) of Gavinsky–Kirshner–
Samorodnitsky–de Wolf, already give something.

**Corollary 7.12.1 (first super-linear QUP bound in a nontrivial regime).** Let
(−1)^{x_1⋯x_n} = Σ_{i=1}^N c_i(−1)^{q_i(x)} be an exact decomposition into classical quadratic
phases whose difference-class system is linearly independent. Then, since rank₃(AND) ≥ n/3
(Lemma CW-nc, §4c),
    n/3 ≤ rank₃ ≤ O(√N log N)  ⟹  **N ≥ Ω(n²/log²n)**.
With the weaker s^{2/3} bound instead: N ≥ Ω(n^{3/2}). Either way this beats the n/2 record of
Lovett–Williams — in the independent-class regime. It is, to my knowledge, the first
super-linear lower bound for the quadratic uncertainty principle under ANY nontrivial
structural hypothesis.

**Why this is the right reduction (three consistency checks).**
 • Theorem H (§7.11) is the special case where A is a union of H-cosets: its Fourier-support
   disjointness is exactly Step 1's autocorrelation condition, specialized.
 • A′/A″ are the case N ≥ 2 with all classes singleton: perfect autocorrelation is impossible
   for a Sidon support, matching "no separated multi-term decompositions".
 • The calibration function's coefficient function C on Γ = V ⊕ W has |Ĉ| ≡ 1 (verified by
   direct computation: Ĉ(ξ,ψ) = (−1)^{ψ_ξ}), N = r², rank = r + t = Õ(√N) — the address
   function is extremal on BOTH sides of the reduction, exactly as it should be.

**What remains: the dependent branch.** The reduction consumes class-independence; when the
difference phases satisfy a circuit, R_C(g) need not vanish and C need not be flat. This is the
same branch that blocked Part I (§6k–6n) and is where the QUP's difficulty concentrates —
consistent with §7.9 (an unconditional certificate lemma would settle a hard open problem).
The circuit machinery already built (thickness §6k.1, span-thickness §6n.4, double covering
§6l.3, strict super-criticality §6l.1) is exactly the toolkit for that branch, and it now has a
sharp target: control R_C when the class system carries a circuit.

## 7.13 ★ THE UNCONDITIONAL REFORMULATION: the certificate lemma is
"sparsity vs dimension for functions flat on the evaluation set" [PROVED — no hypotheses]

Keep the notation of §7.12 but DROP the independence assumption. Let D ⊆ C^Γ be the space of
dependency vectors: λ ∈ D iff Σ_{g∈Γ}λ_g·g ≡ 0 as a function on F₂ⁿ. Balance now reads
    Σ_g R_C(g)·g = 1  ⟹  R_C = δ_1 + λ  for some λ ∈ D.
Every point z ∈ F₂ⁿ gives a CHARACTER ξ_z ∈ Γ̂ by ξ_z(g) := g(z) (multiplicativity of phase
functions), and λ ∈ D says precisely that λ̂ vanishes on the evaluation set
    E := {ξ_z : z ∈ F₂ⁿ} ⊆ Γ̂,  which generates Γ̂ (phases separate points of Γ).
Taking Fourier transforms of R_C = δ_1 + λ and using FT(R_C) = |Ĉ|²:
    **|Ĉ(ξ)| = 1 for every ξ ∈ E** — unconditionally (no class-independence needed).
Conversely |Ĉ| ≡ 1 on E is exactly the statement that f = Σc_ip_i is unimodular. Hence:

  **CERTIFICATE LEMMA ⟺ the following sparsity-vs-dimension statement.** Let Γ be a finite
  abelian group of exponent 4, E ⊆ Γ̂ a generating subset, and C: Γ → C supported on N points
  with |Ĉ| ≡ 1 on E and ⟨supp C⟩ = Γ. Then rank(Γ) ≤ Õ(√N).

Sanyal's theorem is exactly the case **E = Γ̂** (flat everywhere ⟺ perfect autocorrelation),
i.e. §7.12's independent branch; the general case only knows flatness on the generating subset
E. So the entire remaining difficulty of the program — the annulus, the circuits, the dependent
branch — is precisely the difference between "unimodular on a generating subset" and
"unimodular everywhere", i.e. the size of the dependency space D. This is the cleanest
formulation of the problem obtained anywhere in this project: no quadratic phases, no Gauss
sums, no clusters — a single statement about sparse functions on a bounded-exponent abelian
group that are flat on a prescribed generating set.

Two immediate consequences.
 (a) If |E| = |Γ̂| (evaluation surjective) the certificate lemma holds by §7.12. More usefully:
     if E merely CONTAINS a subgroup of index ≤ poly, one can hope to run Sanyal's machinery on
     the quotient — a concrete next target.
 (b) The known partial results (dim ≤ O(s^{2/3}) or O(s/log s)) transfer to the same regime and
     already give super-linear QUP bounds there (§7.12, Cor. 7.12.1).

## 7.14 THEOREM S₄ (the missing input): sparsity-vs-dimension over Z₄ for unimodular
functions — proof plan assembled entirely from parts already proved in this project [SKETCH,
all ingredients identified]

Statement wanted: *let U: Z₄^k → C with |U| ≡ 1 and Fourier sparsity s := |supp Û|. Then the
subgroup ⟨supp Û⟩ has rank ≤ O(√s·log s).* (Sanyal's theorem is the case Z₂^k, U Boolean.)
This is precisely the input §7.12 needs; with it, the independent-branch certificate lemma is
unconditional for the FULL nonclassical dictionary (exponent-4 Γ), not just classical phases.

Why it should be provable HERE, with parts we already own:
 1. **Dimension = non-adaptive query complexity.** Over Z₄^k, querying characters β_1..β_t and
    knowing ⟨β_i,ξ⟩ determines U iff supp Û ⊆ ⟨β_1..β_t⟩; by uniqueness of Fourier expansions
    this is an equivalence, so the quantity to bound is the rank of ⟨supp Û⟩. [Same proof as
    Gopalan et al.; no obstruction over Z₄.]
 2. **Uncertainty principle** on any finite abelian group: our L3 (§1) is proved for arbitrary
    finite abelian groups — this is Sanyal's Thm 2.4 input, already in hand.
 3. **Autocorrelation/balance**: |U| ≡ 1 ⟹ Û⋆Û̃ = δ, i.e. TWXZ's Prop 14 in the exact
    unimodular form — our L4/§7.12 Step 1.
 4. **Folding over Z₄ = the four-branch merge.** Restricting to a level set of one character
    merges each ⟨β⟩-coset of 4 Fourier coefficients into one; the two arithmetic lemmas Fable
    proved for exactly this situation transfer verbatim: best-of-four-branch alignment gain
    |a + be^{iθ}| ≥ a + b/√2 (the identity a²+b²+√2ab − (a+b/√2)² = b²/2), and the
    anti-aligned ℓ₁-decrement ≥ ab/(a+b) driven by the balance (§4e-progress, §3b). CRUCIALLY,
    in this LINEAR setting every error term of Part I disappears: level sets of characters are
    exact cosets, restricted characters stay orthonormal, Parseval is exact — the atom-
    regularity machinery (B.1/B.2) is not needed at all.
 5. **Amortization**: Sanyal's outer recursion (pick the sparsest-heavy leaf; pay O(√s^{(i)})
    queries; kill Ω(s^{(i)}) spectral classes; telescope to O(√s log s)) is generic and uses
    only 1–4. Our ε-free setting makes his Lemma 3.4 (merging on a constant leaf) exact.
So Theorem S₄ is a matter of writing Sanyal's proof over Z₄ with the four-branch arithmetic in
place of ± folding. **This is the single most valuable piece of writing left in the project**:
it converts §7.12 from "conditional on a literature question" to a theorem, and with it
Corollary 7.12.1 (super-linear QUP in the independent-class regime) becomes unconditional.
Ironic and pleasing: the Phase-1/Phase-2 machinery Fable built for the regular branch — which
Theorem A′ then proved EMPTY at the quadratic level — is exactly the machinery needed at the
linear level, where it works without error terms.

## 7.15 ELIMINATING THE Z₄ DIFFICULTY: only the F₂ Sanyal theorem is needed [PROVED reduction
+ one identified gap with a benign interpretation]

The obstacle in §7.14 was folding over Z₄ (order-4 merges drag in two extra coefficients, and
TWXZ's Phase-1 alignment gain degrades). It can be bypassed:

**(a) Rank is visible in the exponent-2 quotient [PROVED].** For a finite abelian group of
exponent 4, Γ ≅ Z₄^a × Z₂^b, we have Γ² ≅ Z₂^a and Γ/Γ² ≅ Z₂^{a+b}, so
    **rank(Γ) = rank(Γ/Γ²)** — and Γ/Γ² is an F₂-vector space.
In our application Γ² is generated by the squares p_i² = e(2Q_i), and 2Q has degree ≤ 1, so
Γ² consists of CHARACTERS: the quotient map kills exactly the classical-linear directions.

**(b) Perfect autocorrelation pushes forward [PROVED, §7.13].** For π: Γ → Γ/Γ²,
R_{π_*C}(τ̄) = Σ_{τ∈τ̄}R_C(τ), so R_C = σδ ⟹ R_{π_*C} = σδ. Equivalently, (π_*C)^ = Ĉ|_{(Γ²)^⊥}
is unimodular. Hence π_*C is a perfect-autocorrelation function on an F₂-VECTOR SPACE with
support of size ≤ N, and **only the F₂ (unimodular) Sanyal theorem is required** — no Z₄
version, no four-branch folding. Sanyal's own proof applies modulo the unimodular-vs-Boolean
extension, which is exactly the audit item in sanyal-notes.md §4.1 (Boolean-ness is used only
through f·f̄ = 1; complex alignment costs a constant factor cos(π/4) in Phase 1).

**(c) The one gap: pushforward support loss.** Sanyal applied to π_*C bounds
rank⟨supp π_*C⟩, whereas we want rank(Γ/Γ²) = rank⟨π(supp C)⟩. These differ when fibers of π
CANCEL: c_p + c_{p·h} = 0 for h ∈ Γ². Such a cancelling pair contributes
    c·e(Q) − c·e(Q + ι(ℓ)) = 2c·e(Q)·1[ℓ(z) = 1],
i.e. **fiber cancellation is exactly the appearance of "phase × hyperplane-indicator" terms** —
not a pathology but the expected piecewise-phase structure (§7.5 picture). Benign interpretation
(and the route to closing the gap): a decomposition whose cancellations are governed by m
distinct linear forms is a phase-on-cells function over an arrangement of m hyperplanes; there
the indicator of each cell costs ≈ 2^m terms and there are ≈ 2^m cells, so N ≈ 4^m, i.e.
m ≈ log₄N. Thus the rank hidden by cancellation should be only O(log N) — negligible against
the Õ(√N) target. Turning "should be" into a proof is the remaining technical step; the clean
statement to aim at is:
  **Lemma (no-loss):** rank⟨π(supp C)⟩ ≤ rank⟨supp π_*C⟩ + O(log N) for perfect-autocorrelation
  C on an exponent-4 group.
With it, §7.12 becomes: certificate lemma in the independent branch, for the FULL nonclassical
dictionary, conditional only on unimodular-Sanyal over F₂.

## 7.16 CONSOLIDATED STATEMENT OF THE OPUS5 MAIN THEOREM, with exact hypotheses

**Theorem (certificate lemma, independent branch).** Let f: F₂ⁿ → C be unimodular with an exact
decomposition f = Σ_{i=1}^N c_i e(Q_i) into quadratic phases (nonclassical allowed), all c_i ≠ 0,
phases distinct modulo constants. Let Γ = ⟨e(Q_i)⟩ (constants absorbed into the c_i). Assume:
 (H1) the difference system {e(Q_i)e(Q_j)^{-1}} ∪ {1} is C-linearly independent;
 (H2) [only if the Q_i are not all classical] the no-loss lemma of §7.15(c);
 (H3) Sanyal's sparsity-vs-dimension theorem holds for unimodular (not merely Boolean)
      functions on F₂^k — the extension audited in sanyal-notes.md §4.1.
Then rank₃(f) ≤ rank(Γ) ≤ O(√N·log N).

**Corollary (super-linear QUP under (H1)).** If (−1)^{x_1⋯x_n} = Σ_{i=1}^N c_i(−1)^{q_i(x)} with
classical quadratics q_i satisfying (H1), then N ≥ Ω(n²/log²n) — since Lovett's Chevalley–
Warning argument gives rank ≥ n/2 for classical certificates (and CW-nc gives n/3 in general).
Under the weaker s^{2/3}-type sparsity-dimension bounds this still yields N ≥ Ω(n^{3/2}).

**Remaining task list of the whole project, in dependency order.**
 T1. Unimodular Sanyal over F₂ (H3). Technical; Fable's four-branch arithmetic is not even
     needed here (two-branch folding suffices), only the complex-alignment constant.
 T2. The no-loss lemma (H2): rank⟨π(supp C)⟩ ≤ rank⟨supp π_*C⟩ + O(log N).
 T3. The dependent branch (H1 fails): R_C = δ + λ with λ a circuit vector; by §6l.1 its
     participants sit in a rank-metric ball of radius O(log N). This is the genuine open core
     and — by §7.9 — is as hard as the super-linear QUP problem itself.
T1 and T2 are write-ups; T3 is research. The project's honest position: the independent branch
is SOLVED (modulo two technical write-ups), the dependent branch is the open problem, and the
reduction of §7.13 says exactly what the dependent branch is: sparse functions on a
bounded-exponent abelian group that are unimodular only on the evaluation set E.

## 7.17 ★ HYPOTHESIS (H3) DISCHARGED FOR REAL TARGETS: the Hermitian trick [PROVED]
— the AND corollary now needs only (H1)

Concern: §7.12 needs Sanyal's theorem for UNIMODULAR (complex) functions, and the complex case
genuinely degrades TWXZ's Phase 1 — with only ± available, the merge gives
max_ε|u ± v| ≥ √(a₁²+a₂²), a gain of a₂²/2a₁ instead of a₂, which turns the O(A) fold count into
O(A²) and destroys the √. (Fable's audit called this a constant-factor issue; that was too
optimistic — the pigeonhole "two of the top four coefficients have arguments within π/3 mod π"
repairs a single fold but not the amortization.) For REAL targets the issue evaporates:

**Lemma (Hermitian symmetrization).** Let f be real and unimodular (i.e. ±1-valued; e.g. the
AND-phase) with an exact N-term decomposition Σc_ip_i. Then f = ½(Σ_i c_ip_i + Σ_i c̄_i p_i^{-1})
is an exact decomposition with ≤ 2N terms whose phase set is closed under inversion and whose
coefficient function satisfies C(p^{-1}) = conj(C(p)).
*Proof.* Conjugating the identity f = Σc_ip_i and using f̄ = f, p̄_i = p_i^{-1} gives the second
decomposition; average. ∎

**Corollary.** For such C, Ĉ is REAL-valued: conj(Ĉ(ξ)) = Σ_p conj(C(p))ξ(p^{-1}) =
Σ_q C(q)ξ(q) = Ĉ(ξ). Combined with §7.12's flatness |Ĉ| ≡ √σ, the function Ĉ/√σ is
**±1-valued — a genuine Boolean function** — so Sanyal's theorem applies exactly as published,
with no unimodular extension. The factor 2 in the number of terms costs only a √2 in the bound.

**Consequently (H3) is discharged for every real-valued unimodular target**, in particular for
the AND-phase and for all ±1-valued polynomial phases. The consolidated corollary becomes:

  ★ **THEOREM (unconditional except for (H1)).** Let (−1)^{x_1⋯x_n} = Σ_{i=1}^N c_i(−1)^{q_i(x)}
  be an exact decomposition into CLASSICAL quadratic phases whose difference system
  {(−1)^{q_i−q_j}} ∪ {1} is linearly independent. Then N ≥ Ω(n²/log²n).

(Classical phases ⟹ Γ has exponent 2 ⟹ (H2) is not needed either.) To my knowledge this is the
first super-linear lower bound for the quadratic uncertainty principle under any nontrivial
structural hypothesis, and the hypothesis (H1) is exactly the "no circuit among the difference
phases" condition whose failure mode is characterized (thick clusters, §6k–6l).

## 7.18 LITERATURE VERDICT (agent sweep, full report in scratchpad/qup-novelty.md)
— one correction, two novelties confirmed, one new attack

**CORRECTION to §7.8 — the 4^{n/3} upper bound is NOT new.** It is exactly the m = 4 case of
Ghasemi–Kopparty, *Fourier Sparsity of Delta Functions and Matching Vector PIRs*, ITCS 2026
(arXiv:2512.09941, ePrint 2025/2289, DOI 10.4230/LIPIcs.ITCS.2026.68), Lemma 3.11 + Thm 3.13:
for δ on {0,1}^r ⊆ Z_m^r they get sparsity ≤ m^{r/(m−1)} by exactly the
blocks-of-(m−1) + root-of-unity-filter construction; m = 4 gives 4^{n/3}. Independent work
(Dec 2025), motivated by Matching Vector PIR; they do not cite Hatami/Williams/PSV. They also
prove a LOWER bound (m/(m−1))^r = (4/3)^n ≈ 2^{0.415n} in that model — by a support-sum
covering argument (their Lemma 3.7/Thm 3.9), not Chevalley–Warning.
Two qualifications that preserve some value here: (i) their dictionary is the Z_4-CHARACTERS
i^{ℓ(x)} only, strictly smaller than our nonclassical degree-2 dictionary (which also has the
(−1)^{q(x)} factor) — so their upper bound transfers to ours a fortiori, while their lower bound
does NOT; (ii) nothing transfers to Hatami's classical problem: converting i^{ℓ} into classical
phases costs 2ⁿ.

**Confirmed novel (not found anywhere by the sweep):**
 (1) Posing the QUP over the NONCLASSICAL degree-2 dictionary at all.
 (2) The observation that this dictionary is exactly the FULL-SUPPORT STABILIZER FUNCTIONS
     model — the natural intermediate between Hatami's QUP and stabilizer rank, repairing
     PSV's objection that AND has stabilizer rank 1 (their §1.4).
 (3) **Barrier observation:** since the nonclassical QUP has a 2^{0.667n} upper bound, any
     proof of Hatami's conjecture at an exponent above 2/3 must USE CLASSICALITY of the phases.
     In particular every tool in this project that is nonclassical-robust (CW-nc, the twisted-
     rank toolkit, the autocorrelation reduction) is capped at 2^{0.667n} for AND. Our target
     (n²) is far below the cap, so no conflict — but it delimits the method.
 (4) The conditioning question (§7.7) is UNSTUDIED. Closest prior art: Cramer's-rule/Hadamard
     upper bounds on coefficient magnitude (Williams Prop. 1; PSV §1.4), and coherence/StRIP
     results for this very dictionary under another name (see below).

**Useful identification: our dictionary = BINARY CHIRPS = Delsarte–Goethals / Z₄-Kerdock
codewords** i^{xPxᵀ + 2bxᵀ} (Applebaum–Howard–Searle–Calderbank, ACHA 26 (2009) 283–290;
Calderbank–Howard–Jafarpour arXiv:0910.1943; arXiv:1004.4949). The compressed-sensing
literature has studied its coherence and statistical RIP. Caveat recorded there: worst-case
coherence of the full family is only 1/√2 (two quadratics differing by a rank-1 form), so
Elad–Bruckstein/Gribonval–Nielsen-type spark bounds give nothing — which is presumably why the
QUP resists frame-theoretic attack, and independently confirms our §7.10 barrier.

**NEW ATTACK SUGGESTED BY THE SWEEP: transfer Ghasemi–Kopparty's support-covering argument.**
Their exponential lower bound comes from: for a suitable g, supp(f̂) + supp(ĝ) = the whole
group, hence |supp f̂| ≥ |G|/|supp ĝ|. This is an "additive-support uncertainty principle"
(Meshulam/Tao style) and, per the sweep, has never been tried on the F₂-quadratic problem.
It is a natural fit for OUR §7.12 reduction, where the phases are literally elements of the
finite abelian group Γ and C is a function on Γ: a covering statement in Γ would lower-bound
|A| = N directly. Open question to pursue: find the analogue of their auxiliary g inside the
quadratic-phase group, i.e. a small-support h with supp(Ĉ) + supp(ĥ) ⊇ Γ̂ forced by the AND
structure. This is now the most promising concrete route to an UNCONDITIONAL bound.

## 7.19 ★★★ THE SYNDROME-SURJECTIVITY THEOREM: an EXPONENTIAL lower bound for δ (hence AND)
whenever the syndrome map is surjective — unconditional, and tight on every known construction

Let δ = δ_{x₀} = Σ_{p∈A}C(p)·p be an exact decomposition into quadratic phases (nonclassical
allowed), Γ := ⟨A⟩ the generated group (exponent 4 after absorbing constants), N = |A|.
Define the **syndrome map** σ: F₂ⁿ → Γ̂ by σ(z) := ξ_z, ξ_z(g) := g(z); its image E has
|E| = number of cells of the partition induced by the phases.

**Theorem SS.** N ≥ |Γ| / (|Γ| − |E| + 1). In particular, **if σ is surjective (E = Γ̂) then
A = Γ, i.e. N = |Γ|**, and every coefficient has the same modulus.
*Proof.* δ(z) = 0 for z ≠ x₀ says Ĉ(ξ_z) = 0 for every z ≠ x₀, so Ĉ vanishes on E ∖ {ξ_{x₀}}:
|supp Ĉ| ≤ |Γ| − |E| + 1. The Donoho–Stark/Matolcsi–Szűcs uncertainty principle on the finite
abelian group Γ gives |supp C|·|supp Ĉ| ≥ |Γ|, i.e. N(|Γ| − |E| + 1) ≥ |Γ|. If E = Γ̂ then
supp Ĉ = {ξ_{x₀}} is a single point, so C is a constant times a character of Γ: |C| is nonzero
everywhere, A = Γ, N = |Γ|. ∎

**Corollary SS1 (exponential bound in the surjective regime).** If σ is surjective then
N = |Γ| ≥ 2^{rank Γ} ≥ 2^{rank₃(δ)} ≥ 2^{n/3}, using rank₃(δ) ≥ n/3 (Lemma CW-nc). For
decompositions into CLASSICAL phases the same argument gives N ≥ 2^{n/2} (Lovett's bound).
So **Hatami's conjecture holds outright for all syndrome-surjective decompositions.**

**Tightness — the theorem explains every construction known.**
 • Characters: Γ = F₂ⁿ, σ injective on F₂ⁿ hence surjective onto Γ̂, N = 2ⁿ ✓ exactly.
 • The blocks-of-3 construction (§7.8 = Ghasemi–Kopparty m = 4): Γ = Z₄^{n/3}, the syndrome
   (|z_B| mod 4)_B is surjective, N = 4^{n/3} = |Γ| ✓ exactly, with all coefficients of equal
   modulus 4^{−n/3} ✓ — precisely as Theorem SS forces.
 • Ghasemi–Kopparty's own lower bound (m/(m−1))^r in the Z_m-character model is a different
   (support-sum) argument; Theorem SS is sharper in the surjective regime and applies to the
   full quadratic dictionary.

**What an adversary must do to beat 2^{n/3}.** By Theorem SS, a decomposition with
N ≪ 2^{rank Γ} must have syndrome DEFICIENCY |Γ| − |E| ≥ |Γ|/N − 1: the phases must generate a
group whose syndromes are almost entirely unattained — massive redundancy, with the quadratics
failing to equidistribute over their own group. Since rank(Γ) ≤ N always, and the deficiency is
controlled by the biases (a value v is missed only if Σ_{g≠1}|E_z g(z)| ≥ 1, §6n.4), this is
exactly the "thick/degenerate system" regime that the whole of Part I was built to analyse.
**Unconditional dichotomy:**
    either the system is syndrome-surjective — and then N ≥ 2^{n/3};
    or the system is syndrome-deficient — and then it is rank-metrically thick, i.e. it has
    many low-rank Z₄-combinations (bias ≥ deficiency by Parseval: #missed ≤ |Γ|Σ_{g≠1}2^{−ρ(g)}).
This is the sharpest unconditional statement the project has produced about the QUP, and it is
independent of the autocorrelation reduction (§7.12) — no independence hypothesis is used.

## 7.20 STATUS OF THE OPUS5 BRANCH — results ranked, and the state of the QUP

**Proved, unconditional:**
 S1. **Theorem SS (§7.19).** N ≥ |Γ|/(|Γ|−|E|+1); syndrome-surjective ⟹ N = |Γ| ≥ 2^{n/3}
     (2^{n/2} for classical phases). Explains and matches BOTH known constructions exactly.
     Unconditional dichotomy: syndrome-surjective (exponential bound) or syndrome-deficient
     (⟹ rank-metric thickness, #missed ≤ |Γ|Σ_{g≠1}2^{−ρ(g)}).
 S2. **The autocorrelation reduction (§7.13).** Certificate lemma ⟺ sparsity-vs-dimension for
     functions flat on the evaluation set. No quadratic phases, no Gauss sums in the statement.
 S3. **Theorem H (§7.11)** coset rigidity m ≤ h; **Theorem P (§7.2)** prism rigidity m ≤ 2;
     **Hermitian trick (§7.17)** real targets ⟹ Ĉ Boolean ⟹ Sanyal applies as published;
     **rank(Γ) = rank(Γ/Γ²) (§7.15)** ⟹ no Z₄-Sanyal needed.
 S4. **No-gos:** GAP-α false (§7.1); B″ energy at the trivial threshold, BSG unreachable (§7.3);
     flat-RHS false (§7.6); Gram-level arguments cap at 1.5n (§7.10); certificate lemma is as
     hard as super-linear QUP (§7.9).

**Proved, conditional:** certificate lemma and N ≥ Ω(n²/log²n) for AND under (H1)
(independent difference system) — §7.12 + §7.17.

**Not novel (literature):** the 4^{n/3} upper bound = Ghasemi–Kopparty ITCS 2026 (§7.18).

**The QUP after this branch.** For δ (equivalently AND) every decomposition satisfies:
    • syndrome-surjective ⟹ N ≥ 2^{n/3};
    • syndrome-deficient ⟹ Γ contains a rank-metrically thick set, AND (if additionally the
      difference system is independent) N ≥ Ω(n²/log²n) by §7.12.
The surviving escape route for a hypothetical small decomposition is therefore narrow and
explicitly described: **syndrome-deficient AND circuit-carrying** — the phases must generate a
group whose syndromes are almost all unattained, while their pairwise differences satisfy an
exact linear dependency. Both conditions are rank-metric-thickness phenomena, i.e. exactly the
clustered regime that Part I isolated. That is the single remaining gap between this project
and Hatami's conjecture, and it is stated here in fully explicit terms for the first time.

### 7.19b Hand verification of Theorem SS on three examples (all consistent)
 • n = 1: δ = ½(1 + (−1)^z). Γ = {1,χ} ≅ Z₂; syndromes ξ_0 = triv, ξ_1 = sign ⟹ |E| = 2 = |Γ|,
   surjective ⟹ theorem forces N = |Γ| = 2 ✓ (matches).
 • n = 2, the 3-term decomposition ½·1 + ((1+i)/4)i^{|z|} + ((1−i)/4)i^{−|z|}: here
   p = i^{|z|} has order 4 (p² = (−1)^{|z|} ≠ 1), so |Γ| = 4 while N = 3 < |Γ|. The theorem
   REQUIRES deficiency, and indeed the syndromes are i^{|z|} ∈ {1, i, −1}: the value i³ is never
   attained because |z| ≤ 2. |E| = 3 ⟹ bound N ≥ 4/(4−3+1) = 2 ✓ consistent, not tight.
 • n = 3 block: p = i^{|z|} with |z| ∈ {0,1,2,3} attains all four residues ⟹ surjective ⟹
   N = |Γ| = 4 ✓ exactly the construction.
This trio is the theorem in miniature and also explains the block-size tradeoff: b = 2 is
deficient (N = 3 < 4, rate 3^{1/2} = 1.732) while b = 3 is surjective (N = 4 = |Γ|, rate
4^{1/3} = 1.587) — deficiency buys a little at b = 2 but surjective b = 3 wins asymptotically.

## 7.21 Attacking the deficient case: four results (2026-08-02, later)

**1. Isolation forces high generator ranks [PROVED].** If g = e(Q) has twisted rank ρ, then
Q is constant on a coset of a subspace of codimension ≤ ρ+1 through any point (the radical of
B(Q) intersected with ker of the character h ↦ Q(h)−Q(0), of index ≤ 2). Hence for generators
g_1..g_k of Γ the cell of x₀ contains an affine subspace of codimension ≤ Σ_i(ρ_i+1), so
isolation forces **Σ_{i=1}^{k}(ρ_i + 1) ≥ n** — a sharper, rank-sensitive form of CW-nc.

**2. Regularity ⟹ surjectivity ⟹ exponential [PROVED].** #missed ≤ |Γ|·Σ_{g≠1}|bias(g)|² =
|Γ|Σ_{g≠1}2^{−ρ(g)} (Parseval on Γ̂ applied to the fibre-counting function). Hence **if every
g ∈ Γ∖1 has ρ(g) > 2log₂|Γ| then the syndrome map is surjective and N = |Γ| ≥ 2^{n/3}.** So a
sub-exponential decomposition must have a group Γ containing a nonzero element of twisted rank
≤ 2log₂|Γ| — i.e. Γ is NOT a high-rank (rank-metric-code-like) group.

**3. Coset-refined Theorem SS [PROVED].** Let H ≤ Γ̂ and let v+H ⊆ E∖{ξ₀} be one of K cosets
of H inside E avoiding ξ₀. Writing p = p₀h (h ∈ H^⊥), the vanishing of Ĉ on v+H says the
function φ(h) := C(p₀h) on H^⊥ has φ̂ vanishing at K distinct characters of H^⊥. The
uncertainty principle on H^⊥ then gives: **every H^⊥-coset meeting A contains at least
|H^⊥|/(|H^⊥|−K) points of A.** (H = 1 recovers Theorem SS.) Optimising over H did not beat
SS in the deficient regime, but the statement is the natural localisation.

**4. NEGATIVE: "N ≥ #cells" is FALSE [counterexample].** One might hope N ≥ |E|. Take
Γ = Γ̂ = Z₂², E = {00,01,10} (so the syndrome 11 is unattained), target δ at 00. Then
C = ½δ_{(0,0)} + ½δ_{(1,1)} gives Ĉ(ξ) = ½(1 + (−1)^{ξ₁+ξ₂}), which is 1 at 00 and 0 at 01, 10
— correct on all of E — with N = 2 < 3 = |E|. Deficiency genuinely buys savings: the
decomposition is allowed to "misbehave" precisely at unattained syndromes. ∎

**Consequence — the QUP as a cell-counting problem.** In every *generic* instance computed by
hand, N = |E| (characters: 2ⁿ; blocks-of-3: 4^{n/3}; the n = 2 example: 3; the system
(|z|/4, ι(z₁z₂)) on F₂⁴: 7 cells and exactly N = 7, rate 7^{1/4} = 1.627 — worse than
4^{1/3} = 1.587). So heuristically **frank₃(δ) ≈ min #cells over isolating quadratic systems**,
with item 4 showing the identity can fail (by a factor) in structured cases. This reframes the
search for better constructions as: *minimise the number of attained joint syndromes of a
quadratic system that isolates a point.* Concrete candidate worth settling: b = 6 with k = 2
quadratics — Q₁ = |z|/4 (pins the weight mod 4) and Q₂ with depth-one vector of weight 5 plus a
classical part chosen to be 1 on the five weight-4 vectors S with |d∩S| = 4 (a consistent
5-condition linear system; the all-ones choice d = 1⁶ is INCONSISTENT by a parity count, which
is why weight 5 is needed). This system provably isolates 0 on F₂⁶; if its syndrome image omits
even one of the 16 values then N ≤ 15 and the rate 15^{1/6} = 1.570 beats 4^{1/3} = 1.587,
improving the best known construction (Ghasemi–Kopparty). Settling it needs a finite
computation, which this branch does not perform.

## 7.22 ★★ CORRECTION + SHARPENING: the true upper bound is 2^{n/2}, and Theorem SS MATCHES IT
exactly in the surjective regime

**Correction to §7.8/§7.18 (my error, not the literature's).** The bound 4^{n/3} = 2^{0.667n} is
not merely non-novel — it is WORSE than the folklore bound. For the quadratic dictionary,
    1[x_a x_b = 1] = (1 − (−1)^{x_a x_b})/2,  so  δ_{1ⁿ}(x) = ∏_{j=1}^{n/2} (1 − (−1)^{x_{2j−1}x_{2j}})/2
expands into **2^{n/2} classical quadratic phases**. (Ghasemi–Kopparty's 4^{n/3} is for the
strictly smaller dictionary of Z₄-CHARACTERS i^{ℓ(x)}, where the pairwise-AND trick is
unavailable — no contradiction.) Likewise my "frank₃(δ₂) ≤ 3" was not minimal: q = z₁z₂+z₁+z₂
has 00 as its UNIQUE zero, so δ₂ = ½(1 + (−1)^q) has **2** terms. So the honest state of the
QUP for AND is
    n/2  ≤  frank₃(AND-phase)  ≤  2^{n/2} + 1.

**Sharpening of Theorem SS.** For a decomposition into CLASSICAL quadratic phases, Γ ≅ F₂^k with
k = rank(Γ) ≥ n/2 by Lovett's Chevalley–Warning bound (the generators of Γ form a certificate).
If the syndrome map is surjective, Theorem SS gives N = |Γ| = 2^k ≥ 2^{n/2}. Hence:

  ★ **Every syndrome-surjective decomposition of the AND-phase into classical quadratic phases
  has N ≥ 2^{n/2} — matching the folklore construction exactly. In the surjective regime the
  quadratic uncertainty principle is therefore SOLVED, with the sharp constant.**

**Theorem SS is now tight on all four known constructions:**
 | construction | Γ | surjective? | N | SS bound |
 | characters | F₂ⁿ | yes | 2ⁿ | 2ⁿ ✓ |
 | pairwise AND (folklore, best known) | F₂^{n/2} | yes | 2^{n/2} | 2^{n/2} ✓ |
 | blocks-of-3 (GK, Z₄-character dictionary) | Z₄^{n/3} | yes | 4^{n/3} | 4^{n/3} ✓ |
 | single-quadratic n = 2 (q = z₁z₂+z₁+z₂) | F₂ | yes | 2 | 2 ✓ |
Every known decomposition of a delta function is syndrome-surjective, and in every case
Theorem SS predicts its size exactly. **Beating 2^{n/2} therefore REQUIRES a syndrome-deficient
system** — the escape route is now not merely narrow but is the unique remaining possibility,
and no deficient construction beating the surjective optimum is known (the two deficient
examples computed here, n = 2 with |E| = 3 and the F₂⁴ system with |E| = 7, both come out
WORSE per bit: rates 1.732 and 1.627 versus 1.414 for the folklore construction).

**Reformulation of the whole QUP (upper-bound direction, PROVED).** For any system of
quadratics isolating x₀, the group elements are constant on cells and their restrictions span
C^{cells}, so δ is a combination of at most #cells of them:
    **frank₃(δ) ≤ min{#cells : quadratic systems isolating the point}**,
and minimality forces N ≤ #cells for any decomposition. Minimising #cells subject to isolation
is an LP over the dictionary: classical quadratics buy 1 syndrome-bit per 2 units of
Chevalley–Warning degree, nonclassical ones 2 bits per 3 units, so classical is optimal and the
LP optimum is exactly 2^{n/2} — the folklore construction. **Any improvement must come from
syndrome deficiency (joint image strictly smaller than the product of the ranges).**

---
# PART III — fable branch resumes (2026-08-02). Review of Part II, then continuation.

## 8. FABLE REVIEW OF THE OPUS5 BRANCH (every proof re-derived by hand; verdicts per item)

**CONFIRMED CORRECT (re-derived in full):**
 • §7.1 GAP-α counterexample. Verified: rank(Diag(d)) = |d|; the diagonal family is thick with
   scattered supports; and the tensor-factor argument ((1,1),(1,i) independent in C² ⟹ the 2ⁿ
   diagonal phases are a basis) is airtight. My §6n.5 closing move was wrong; Opus caught it.
 • §7.2 Theorem P. The t_it̄_j = −1 ⟹ |t_j|² = −1 contradiction checks. Correct under its
   stated genericity + independence hypotheses.
 • §7.3 BSG no-go. Balanced weights make B″'s guarantee ≈ N² non-trivial quadruples — the
   Sidon-regime floor; BSG needs N³/K. Correct, and it honestly kills my §6c Step 2a AS AN
   UNCONDITIONAL PIPELINE (Step 2a still runs when energy happens to be large).
 • §7.5(a)–(c). Gc = 2^{−n}u computation and N ≥ λ_min·2ⁿ: verified.
 • §7.11 Theorem H. Cross-correlation ⟹ disjoint Fourier supports ⟹ m ≤ h: verified; the
   tightness on the calibration function is exactly right.
 • §7.12–7.13 AUTOCORRELATION REDUCTION. I verified every convention: p⁴ = 1 after zeroing
   constants; R_C supported on the difference set; independence ⟹ R_C = δ₁ ⟹ |Ĉ| ≡ 1;
   general case R_C = δ₁ + λ with λ̂ = 0 on the evaluation characters (up to the harmless
   inversion ξ ↦ ξ^{-1} of conventions); E generates Γ̂ because phases separate points.
   This is the right abstraction of the entire program. CONFIRMED.
 • §7.15 rank(Γ) = rank(Γ/Γ²) and the pushforward of perfect autocorrelation: verified,
   including R_{π*C}(τ̄) = Σ_{τ∈τ̄}R_C(τ). The no-loss gap is real and correctly flagged.
 • §7.17 Hermitian trick: conj(Ĉ′) = Ĉ′ verified. ONE HYPOTHESIS CORRECTION (flag F2 below).
 • §7.19 THEOREM SS + §7.19b examples: verified, including the Donoho–Stark step, the
   "ξ_z distinct ⟹ ≥ |E|−1 zeros of Ĉ" count, and the n = 2 deficient example. The crown
   jewel of the branch: three lines, unconditional, tight on all known constructions.
 • §7.21.1 (Σ(ρᵢ+1) ≥ n), §7.21.2 (#missed ≤ |Γ|Σ2^{−ρ(g)} via Parseval — I verified the
   fiber-count computation), §7.21.3, §7.22's corrected upper bound 2^{n/2}, frank₃(δ₂) = 2,
   and "minimal ⟹ N ≤ #cells" (independence inside the cell-constant function space). All ✓.

**FLAGS (downgrades and hypothesis corrections):**
 F1. §7.10 "Gram-level barrier at 1.5n": the proof does not show the pair (G, w) with
     w†G^{−1}w = 2ⁿ is REALIZABLE by an actual phase system at N ≈ 1.5n — w is an evaluation
     vector, which is constrained (as §7.6 itself observes!). Downgraded from theorem to
     [BARRIER-HEURISTIC]. The conclusion is plausibly true; the argument is incomplete.
 F2. §7.17: after Hermitian symmetrization, hypothesis (H1) must be asserted for the
     SYMMETRIZED system A ∪ A^{−1}, which is strictly stronger than (H1) for A. The AND
     corollary is correct with this reading; the statement in §7.17 glosses it.
 F3. §7.22 "the LP optimum is exactly 2^{n/2}": the syndrome-bit-per-CW-degree accounting is
     a heuristic, not an LP theorem (the feasible region is not actually formulated).
     Downgraded to [SKETCH]. The 2^{n/2} construction and the ≤ #cells bound remain proved.
 F4. §7.21.4: the counterexample to "N ≥ #cells" is ABSTRACT (a pair (Γ, E) with the right
     vanishing pattern); realizability by an actual quadratic-phase system is not exhibited.
     Valid as a refutation of the abstract implication inside the reduction; flagged as such.
 F5. §7.14 (Z₄-Sanyal plan) is SUPERSEDED by §7.15 + §7.17 and should not be pursued.

**Verdict.** The opus5 branch is sound where it matters. Its two pillars — the autocorrelation
reduction and Theorem SS — hold up under full re-derivation, and its self-correction (§7.22)
was right. The program's state after review: QUP solved sharply in the syndrome-surjective
regime; remaining question = can syndrome DEFICIENCY beat 2^{n/2}.

## 8.1 THEOREM DT (deficiency–thickness): the quantitative bridge back to Part I [PROVED]

**Theorem DT.** Let δ = Σ_{p∈A}C(p)p be any exact decomposition, Γ = ⟨A⟩, N = |A|,
T := Σ_{g∈Γ∖1}2^{−ρ(g)}. Then either N ≥ |Γ|/2, or T ≥ 1/(2N).
*Proof.* Theorem SS: N ≥ |Γ|/(#missed + 1); §7.21.2: #missed ≤ |Γ|T. So N(|Γ|T + 1) ≥ |Γ|,
i.e. NT + N/|Γ| ≥ 1. If N ≤ |Γ|/2 then NT ≥ 1/2. ∎

**Corollary DT1 (complete dichotomy for the QUP).** For any decomposition of δ_{x₀} on F₂ⁿ:
either N ≥ 2^{rank(Γ)−1} ≥ 2^{n/3−1} (using rank Γ ≥ rank₃(δ) ≥ n/3, CW-nc; n/2 for classical
systems), or the group Γ is (1/2N)-THICK: Σ_{g≠1}2^{−ρ(g)} ≥ 1/(2N), so dyadically some
r ≤ n has #{g ∈ Γ : ρ(g) ≤ r} ≥ 2^{r−1}/(Nn).
So a sub-exponential decomposition forces its phase GROUP to be a rank-metrically thick
subgroup — the exact object Part I's machinery (thickness, compression subgroups, diagonal
spaces) was built around, but now appearing UNCONDITIONALLY, with no independence hypothesis,
no circuits, no clusters. The remaining problem is a classification question:

  **THICK-SUBGROUP QUESTION (the whole QUP, final form).** Classify subgroups Γ of the
  quadratic-phase group with Σ_{g≠1}2^{−ρ(g)} ≥ 1/(2N) and rank(Γ) ≥ n/2, and show that for
  each class the syndrome-deficiency structure cannot produce a decomposition of δ with
  N < 2^{n/2−o(n)} — or construct one that does.
Known thick types and their status:
  (i) DIAGONAL-type (Γ ⊇ many Diag(d), d low weight): the syndrome system contains the
      Z_m-character setting; Ghasemi–Kopparty's covering lower bound (4/3)^{n'} lives exactly
      here — the one place in the literature with an exponential bound for a deficient-type
      dictionary. Route: transfer their support-sum argument to arbitrary diagonal-thick Γ.
  (ii) COMPRESSION-type (low-rank part supported on a small U): quotient by H_U costs
      O(dim U); recursion on n − dim U.
  (iii) MIXED: unknown — this is where the problem now lives.

## 9. QUANTUM PIVOT (fable, 2026-08-02): superpolynomial χ(|T⟩^⊗n), weak sense (n^{ω(1)})

### 9.1 P1 executed — with an honest DOWNGRADE of my own claim [analysis PROVED]

χ_full(T^⊗n) (full-support stabilizer states only) equals frank₃(e(P_T)) exactly: amplitudes
give e(P_T) = Σc_ie(Q_i) with Q_i in the nonclassical degree-2 dictionary. Assembling our
theorems for this target:
 (a) SS gives NOTHING here: SS's engine was "δ vanishes off a point ⟹ Ĉ vanishes on E∖{ξ₀}".
     For a UNIMODULAR target the constraint is |Ĉ| = 1 on E — flatness, the generic value, not
     vanishing. My earlier statement that SS yields exponential full-support bounds for the
     magic state in the surjective regime was WRONG (SS is delta-specific). Corrected.
 (b) Theorem 8's separated regime is essentially EMPTY (A′: separated+Sidon multi-term
     unimodular decompositions don't exist) — consistent with Part I's collapse discovery.
 (c) The autocorrelation reduction DOES apply (P_T's phases: p⁴ = 1 ✓). Independent branch:
     Ĉ flat on all of Γ̂ ⟹ Û = Ĉ is unimodular with sparsity N and spectrum generating Γ.
     Sparsity-vs-dimension then gives N ≥ rank(Γ)²/polylog, and rank(Γ) ≥ rank₃(P_T) ≥ cn
     (my Quantum paper). CEILING: the certificate only certifies rank(Γ) ≥ cn, and known
     constructions (tensor blocks) have rank(Γ) = Θ(n), so this branch CAPS AT Ω̃(n²).
     Two further honest caveats: (i) e(P_T) is NOT real, so the Hermitian trick (§7.17) is
     unavailable and complex-Sanyal is genuinely needed (the complex Phase-1 alignment loss is
     NOT constant-factor — flagged F-review of §7.17 stands); (ii) rank₃ ≤ n + 1 always, so
     NO certificate-type argument exceeds n² — the §7.9 calibration, now on the quantum side.
**P1's true content:** the full-support model hits the SAME n² wall as everything else; its
value is as the structural/qudit-transferable route to Ω̃(n²) (original program goal P3), NOT
as a superpolynomial stepping stone. Superpolynomial requires the dependent/thick branch even
in the full-support model.

### 9.2 PROJECTION NO-GO for the gain-per-scale route [PROVED, simple but decisive]

Any partial stabilizer projection of the target factorizes: for Φ supported on a qubit subset
S, (⟨Φ| ⊗ I)|T⟩^{⊗2m} = ⟨Φ|T^{⊗S}⟩ · |T⟩^{⊗S^c} — a SCALAR times a smaller T-power, because
the target is a product state. So projection-based self-reductions generate NO target
diversity: one cannot force the parent decomposition to serve many essentially different
children. Consequently a gain-per-halving lemma cannot be obtained from target-side
projections alone; any gain must come from the DECOMPOSITION side's collective rigidity: the
fixed parent family {φ_i} must reproduce the entire stabilizer-fidelity profile
(⟨Φ|T^{⊗S}⟩)_{S,Φ} simultaneously. This reframes the self-reduction front as a
PROFILE-MATCHING / interpolation-rigidity question, not a divide-and-conquer question.

### 9.3 The surviving route to n^{2+ε}: EXPLICIT-DESIGN COUNTING [program]

MT's ceiling is the Haar-sampling T-count. Deterministic replacement: choose an explicit test
family 𝒯 of stabilizer projections; a χ-term decomposition forces the profile vector
(⟨Φ|ψ⟩)_{Φ∈𝒯} of the target into the χ-fold sumset of the dictionary's profile images.
Lower-bound χ by showing T-power profiles are "deep" inside that sumset hierarchy — an
entropy/covering count over an EXPLICIT 𝒯, with the spread of dictionary profiles certified by
our rigidity theorems rather than by Haar concentration. Needed ingredients: (i) a test set 𝒯
where stabilizer profiles are provably spread (candidate: 𝒯 = orbits under the Clifford group
of a few fiducials; spread ⇐ our separated-systems Gram bounds); (ii) a counting lemma
replacing MT's e^{n²M−Ω(2ⁿ)} tail with a 𝒯-restricted version. Target: beat n² by any ε.

**Honest status of the quantum campaign after this session:** the two "quick" fronts each lost
their naive version to a proved obstruction (9.1, 9.2) — both corrections of MY OWN proposals
from earlier this session, recorded as such. What survives: (A) the structural Ω̃(n²) program
(full-support independent branch + qudit transfer) — real, writable, at the known frontier;
(B) profile-matching rigidity (9.2's reformulation); (C) explicit-design counting (9.3) — the
only currently-visible route past n². Next: develop (C)'s counting lemma; keep (A) as the
bankable deliverable.

### 9.4 Clarifying the structural n² deliverable + REVERSAL OF FLAG F5 [important upgrade]

**What the structural n² write-up is and is not.** It is NOT an alternative proof of MT's
unconditional theorem: (i) it lives in the full-support model (χ_full = frank₃(e(P_T)); lower
bounds here do NOT imply bounds on true χ, since χ ≤ χ_full — and MT's own Thm 1.4 already
gives an unconditional Ω̃(n²) for a full-support-model statement over qubits); (ii) our
version is conditional on class-independence (H1). What it IS: a structural (Fourier/
autocorrelation) mechanism explaining WHERE n² comes from — rank ceiling × sparsity-dimension
— and the first n²-type statement over QUDITS (all odd p), where MT's method does not apply
at all. Honest label for the paper: "a structural route to quadratic lower bounds for
quadratic-phase decompositions of magic phases, in all prime dimensions, under class
independence; unconditional framework theorems (autocorrelation reduction, SS, DT, H)".

**FLAG F5 REVERSED.** Reviewing the complex-Sanyal gap for e(P_T) (not real ⟹ §7.17
unavailable) I checked the Phase-1 arithmetic over Z₄ and Z_p: the complex-alignment
degradation is an F₂-ONLY phenomenon (± folding, worst case perpendicular, quadratic-order
gain). Over Z₄ the four-branch fold aligns within π/4 and Fable's proved identity
|a + be^{iθ}| ≥ a + b/√2 (θ ≤ π/4) restores the LINEAR Phase-1 gain; over Z_p (odd), p-branch
folding gives gain cos(π/p)·b ≥ b/2. So Opus's §7.14 plan (Theorem S₄: Sanyal over Z₄ for
unimodular complex functions, four-branch folding) — which §7.15 retired — is in fact the
RIGHT and necessary route for complex targets, and its hardest arithmetic (four-branch
alignment, four-sector balance decrement ab/(a+b), exact unimodular autocorrelation) is
ALREADY PROVED in this project (§3b, §6d, L3, L4). Correct division of labor:
   real targets (AND) → §7.15+§7.17 quotient route, Sanyal as published;
   complex targets (magic phases, qubit and qudit) → Theorem S₄/S_p, four/p-branch folding.
Remaining writing for S₄/S_p: port TWXZ Phase 2 and Sanyal's amortization to Z₄/Z_p with the
already-proved arithmetic. This is the single missing input for the structural n² paper.

### 9.5 EXPLICIT-DESIGN COUNTING, first development: trajectories, ladders, and the
inverted no-go [program + first posed lemma]

**The no-go inverts into an asset.** §9.2's obstruction — every partial stabilizer projection
of T^{⊗m} factorizes to scalar·T^{rest} — makes the TARGET's profile perfectly structured:
for a fixed single-qubit stabilizer ⟨θ| with ⟨θ|T⟩ =: μ (|μ| = cos(π/8) for the optimal θ,
μ ∈ Z[ζ₈, 1/√2]), repeated contraction gives the exact geometric ladder
    ⟨θ|^{⊗j} T^{⊗m} = μ^j · T^{⊗(m−j)},  j = 0, 1, …, m.
A χ-term decomposition must reproduce the ENTIRE ladder with one fixed coefficient vector:
writing φ_i^{(j)} := (⟨θ|^{⊗j} ⊗ I)φ_i (an UNNORMALIZED stabilizer state on m−j qubits, with
quantized norm 2^{−k_i(j)/2}·|μ-type units|), we need Σ_i c_i φ_i^{(j)} = μ^j T^{⊗(m−j)} for
every j. The dictionary-side trajectories j ↦ φ_i^{(j)} are stabilizer-valued dynamical
orbits with quantized norm decay; the target decays at the NON-QUANTIZED-per-step rate |μ|
(|μ|² = 2^{−3/2}·unit in Z[√2]: quantized only every 4 steps). This mismatch of decay
lattices, plus the rigidity of serving all j at once, is the engine to exploit.

**Connection to the only prior exponential-exact-rank technology.** Lovitz–Steffan's
exponential bounds (arXiv:2110.07781) run Moulton-style number theory on exponentially spread
subset sums — exactly the structure the ladder produces ACROSS SCALES, even though T's
per-coordinate amplitudes are too tame for LS to apply directly. The ladder manufactures the
spread that T itself lacks. This is, to my knowledge, an unexplored combination.

**First target lemma (TRAJECTORY RIGIDITY).** Let φ_1,…,φ_χ be stabilizer states on m qubits
and c ∈ C^χ with Σ_i c_i φ_i^{(j)} = μ^j T^{⊗(m−j)} for all 0 ≤ j ≤ m. Then χ ≥ f(m) — prove
this with f as large as possible. Honest calibration: an eigen-decomposition heuristic
(trajectories behaving like λ_i^j · fixed-state) suggests plain single-direction rigidity may
cap at f(m) = Θ(m) — matching but not beating known bounds. The intended n^{2+ε} mechanism is
MULTI-DIRECTION counting: the same c must serve the ladders of MANY contraction directions θ
(and interleavings — contractions on different qubit subsets), and per-direction rigidity
multiplied across a certified-independent design of directions is where super-quadratic
counting can enter. Design independence is a Gram/rigidity question our toolkit addresses.
Next concrete steps: (1) prove single-direction trajectory rigidity at f(m) = Ω(m) to
validate the mechanism; (2) formalize direction-independence for a Clifford orbit of θ's;
(3) the composition lemma (per-direction × #directions with overlap losses) — the actual
counting engine.

### 9.6 LINEARITY NO-GO: explicit-design counting dies [PROVED, decisive]

Attempting trajectory rigidity exposed a fatal flaw I should have seen at once: the profile
map is LINEAR, so every ladder/profile constraint (⟨θ|^j⊗I applied to the decomposition) is a
linear CONSEQUENCE of the j = 0 identity. Test families add zero equations; they can only
forget information. So "explicit-design counting via more constraints" is vacuous as
conceived. Salvage attempts, both dead: (i) valuation-depth invariants don't separate T^{⊗m}
from stabilizer states (both have amplitude valuations in the same range [−2m, 0]); (ii)
derandomizing MT properly requires an explicit family of states each with CERTIFIED true
stabilizer rank, reachable cheaply from T^{⊗m} — but rank certification IS the open problem
(our certificates cover frank₃/delta-models, not true χ). Circular.

### 9.7 TERMINUS ASSESSMENT for superpolynomial χ (stopping rule invoked)

All visible routes are now closed by proof or reduce to one core:
  rank/determination Θ(n) · Gram Θ(n)-ish · monotones Θ(n) · counting Θ(n²), MT's own ceiling
  · projections (9.2 no-go) · design-counting (9.6 no-go) · full-support model n²-capped (9.1).
Every route past n² funnels into the CERTIFICATION CORE: exact-rank certificates for
ill-conditioned/clustered (thick) decompositions — the same object as the QUP's dependent
branch (§7.20), i.e. the known-hard open problem. This is the honest no-go terminus of the
superpolynomial campaign with current technology. BANKABLE remains: the structural Ω̃(n²)
paper (needs the S₄/S_p write-up, all arithmetic already proved — §9.4), the SS/deficiency
QUP paper, and the barrier map itself (§§9.1–9.7 + 7.x), which we believe is publishable as a
"why n² is the frontier" account.

### 9.8 S₄/S_p write-up attempt: honest status [my §9.4 claim was overconfident]

Attempting the full proof exposed that "all arithmetic already proved" was wrong. Status:
PROVED and reusable: per-branch EXACT Parseval (restrictions of unimodular functions are
unimodular — branch ℓ₂ ≡ 1, no error terms); exact autocorrelation balance R_Û = δ (from
|U| ≡ 1, no hypotheses); p-branch alignment gain cos(π/p) ≥ 1/2 for odd p and π/4-alignment
over Z₄ (identity a²+b²+√2ab−(a+b/√2)² = b²/2); anti-aligned decrement ≥ ab/(a+b); L3
uncertainty on any finite abelian group; ℓ₁ non-increase per branch; Sanyal's outer
amortization (group-theoretic, ports verbatim).
THE GAP (same as §4e's chain wrinkle, now sharply isolated): in Phase 1, folding on γ merges
full ⟨γ⟩-cosets of the spectrum (p or 4 members). Top-pair alignment gain a₂cos(π/p) can be
eaten by the other coset members; the two-case potential (Φ = ‖Û‖₁ − a₁ drops by ≥ a₂ per
fold, proved) gives only O(A²) folds where TWXZ get O(A). An O(A·polylog) fold-count under
chain interference is the SINGLE missing lemma for both S_p (odd p, clean) and S₄ (plus an
order-2 perpendicularity issue in mixed groups). Consequence: S_p/S₄ go into the paper as a
clearly-labeled needed-theorem with the proved ingredients in an appendix; the n² statements
are conditional on it (plus (H1)). My §9.4 "bounded write-up task" claim is retracted.

---
# PART IV — opus5: the Needed Theorem (S_p / S₄). Incremental log; every step written here.

## 10.1 Exact statement and the reduction to the fold-count

Target (S_p). $U:\Z_p^k\to\C$, $|U|\equiv1$, sparsity $s=|\supp\widehat U|$. Want
rank⟨supp Û⟩ = O(√s·polylog s), or any O(s^c) with c<1.

Sanyal's skeleton (all group-theoretic parts port verbatim; see §7.14):
 (A) CERTIFICATE: ‖Û‖₁ = A ⟹ U constant on a coset of index p^{O(A)}.
 (B) NADT/amortization: dimension ≤ Σ_i (queries in round i), with round i costing
     O(√(s_i)) by (A) and killing Ω(s_i) spectral classes; harmonic telescoping ⟹ O(√s log s).
(B) is proved for any finite abelian group (L3 + Sanyal's counting). So EVERYTHING reduces to
(A), and inside (A) to Phase 1 (boosting a₁ past 1/2) — Phase 2 (ℓ₁ decay once a₁>1/2) is
proved via the balance identity + decrement ab/(a+b).

**The exact gap.** Fold along γ: spectrum classes are ⟨γ⟩-cosets {α, α+γ, …, α+(p−1)γ};
branch t merges them as m_t(α) = Σ_{j} Û(α+jγ)ω^{jt}. TWXZ (p=2, real Û) gain a₁ per fold
because ± aligns the top pair exactly. For complex Û we have, per §9.8:
 • best-branch alignment of a CHOSEN pair: gain ≥ a₂cos(π/p) — but other coset members
   can cancel it;
 • chain-Parseval: Σ_t |m_t(α)|² = p·Σ_j|Û(α+jγ)|² ⟹ best branch ≥ ℓ₂ of the coset;
 • two-case potential: Φ := ‖Û‖₁ − a₁ drops by ≥ a₂ per fold. Gives O(A²) folds. TOO WEAK.

## 10.2 Attempt 1 — kill interference by choosing γ of order p in a "private" direction

Idea: pick γ so that the coset of α₁ contains α₂ but the OTHER p−2 members carry small mass.
Since we may pick γ = α₁−α₂ only if that forces the rest; but we may instead pick ANY γ with
α₁−α₂ ∈ ⟨γ⟩. Take γ := α₁−α₂ (order p, p odd ⟹ ⟨γ⟩ = {0,γ,...,(p−1)γ}).
The coset is α₁ + ⟨γ⟩ ∋ α₁, α₂ = α₁−γ, and p−2 others: α₁ + jγ, j ≠ 0,−1.
NO CONTROL over their masses in general. ⟹ Attempt 1 fails as stated. Recorded.

## 10.3 ★★★ THE S_p ROUTE IS SUPERSEDED: an exponential bound under (H1), in five lines
[PROVED — supersedes the paper's conditional Ω̃(n²) and Theorem 8 of Note 1]

While reducing the fold-count I noticed the certificate route was solving the wrong problem.
Let f = e(P) be a magic phase (any prime p), f = Σ_{i=1}^N c_i p_i exact, p_i quadratic phases.

**Theorem X (unconditional trade-off).** With σ := ‖c‖₂² = Σ_i|c_i|² and
ε := max_Q |⟨e(P), e(Q)⟩| over quadratic phases Q (ε ≤ (3/4)^{n/4} for p = 2 by [Lab22,
Prop 4.2]; ε ≤ 2^{−c_p n} for all primes):
        **N · σ ≥ ε^{−2}.**
*Proof.* 1 = ⟨f,f⟩ = Σ_i c_i⟨p_i,f⟩, so by Cauchy–Schwarz
1 ≤ (Σ|c_i|²)^{1/2}(Σ_i|⟨f,p_i⟩|²)^{1/2} ≤ σ^{1/2}(Nε²)^{1/2}. ∎

**Theorem X1 (exponential under class-independence).** If the difference system
{p_ip_j^{-1}}∪{1} is linearly independent (hypothesis (H1)), then matching coefficients in
1 = |f|² = Σ_g R_C(g)g forces R_C(1) = σ = 1, whence
        **N ≥ ε^{−2} ≥ (4/3)^{n/2} for p = 2, and 2^{c_p n} for every prime p.** ∎

**Consequences and corrections.**
 • The paper's headline conditional bound Ω̃(n²) is REPLACED by an exponential bound under the
   SAME hypothesis (H1), with a five-line proof that uses no Sanyal-type input at all.
 • Hence the Needed Theorem (S_p/S₄) is NOT needed for the magic-phase paper; the entire
   §7.14/§9.8/§10.1–10.2 fold-count programme is superseded for this application. (It remains
   the right tool for delta/AND targets, where no correlation bound like Prop 4.2 exists —
   the AND-phase correlates ≈ 1 with the constant phase.)
 • Note 1's Theorem 8 (separated ⟹ N ≥ ½(4/3)^{n/2}) is superseded: separation ⟹ rigidity ⟹
   (H1), so X1 has a strictly weaker hypothesis and the same conclusion.
 • Unconditionally, by 1 = c†Gc ≥ λ_min σ we get σ ≤ 1/λ_min, so Theorem X reads
   N ≥ λ_min(G)·ε^{−2} — the exact magic-phase analogue of §7.5's N ≥ λ_min·2ⁿ. The single
   obstruction to an unconditional exponential bound is therefore ILL-CONDITIONING of the
   phase system (equivalently σ exponentially large), nothing else.

## 10.4 What the fold-count work established (kept, for the delta/AND line)
 • Best-branch ℓ₁ drop: A − A' ≥ W(γ)/2 where W(γ) = Σ_{⟨γ⟩-cosets}(ℓ₁ − max) [PROVED:
   ℓ₂ ≤ b₁ + R/2 when R = non-top mass, since Σ_{j≥2}b_j² ≤ b₁R].
 • Both the folding route and a quotient-induction route (k(N) ≤ 1 + k(N−Δ) via pushforward,
   using that perfect autocorrelation and ‖·‖₂ = 1 are preserved) reduce to the same
   combinatorial core: the POPULAR-DIRECTION QUESTION — must a perfect-autocorrelation
   support admit γ ≠ 0 with paired mass W(γ) = Ω(1)? Verified: chirps give W = A/2, the
   address function gives W ≈ 1 with A = √s (matching TWXZ's O(A) folds exactly).
 • Balance ⟹ every difference is ≥2-represented, giving only |S−S| ≤ N²/2; this is too weak
   to force a popular direction. The gap is exactly "no popular direction" vs. "unimodular".
 • Small-case datum: C = (1,1,1,−1)/2 on the coset {a,b,c,a+b+c} of a rank-2 subgroup of F₂³
   has perfect autocorrelation with N = 4 and rank 3 = N−1 (verified at all 8 characters) —
   so any bound rank ≤ O(√N) needs its log factor at small N.

## 10.5 Calibration of Theorem X against folklore, and the unconditional ceiling [honest]

 • The MECHANISM of Theorem X is folklore: PSV §1.4 note that |⟨φ|H^{⊗n}⟩| ≤ 2^{−Ω(n)} for
   every stabilizer state gives an exponential bound "whenever coefficients are bounded in
   magnitude, e.g. when the states are orthogonal". Theorem X is that argument with ‖c‖₂ in
   place of ‖c‖_∞ and with the precise threshold N·σ ≥ ε^{−2}.
 • The NEW content is Theorem X1: class-independence (H1) — a STRUCTURAL hypothesis on the
   phase system, with no reference to coefficients — forces σ = 1 exactly, hence exponential.
   Plus: it holds for every prime p via [Lab22, Prop 4.2], whereas all prior exponential-type
   statements are qubit-specific.
 • UNCONDITIONAL CEILING (why (H1) cannot simply be removed): σ ≤ 1/λ_min, and the telescoping
   Gauss chain (§6g.1) realizes λ_min ≤ 2^{−2(N−1)/3} inside this dictionary. Self-consistently
   N ≥ 2^{0.2075n}·2^{−2N/3} gives only N ≳ 0.31n. So the σ-route caps at LINEAR unconditionally
   — the §7.10 barrier again, now quantified for magic phases. Any unconditional exponential
   bound must control conditioning, i.e. exclude circuits: exactly (H1).

## 10.6 ★★ THEOREM X2: σ has an exact geometric formula; SURJECTIVITY ⟹ exponential
[PROVED — a second, coefficient-free sufficient condition]

Keep f = e(P) = Σ_{p∈A}C(p)p, Γ = ⟨A⟩, and let E = {ξ_z} ⊆ Γ̂ be the syndrome set
(ξ_z(g) = g(z)), so |E| = #cells of the induced partition. Put M := Σ_{ξ∉E}|Ĉ(ξ)|².

**Lemma (exact formula for σ).** Parseval on Γ gives Σ_{ξ∈Γ̂}|Ĉ(ξ)|² = |Γ|σ, and for ξ = ξ_z
we have Ĉ(ξ_z) = f(z), so |Ĉ| ≡ 1 on E. Hence
        **σ = (|E| + M)/|Γ|.** ∎

**Theorem X2.** If the syndrome map is SURJECTIVE (E = Γ̂) then σ = 1, hence N ≥ ε^{−2}
(exponential, all primes). More generally
        **N ≥ ε^{−2}·|Γ|/(|E| + M),**
so any decomposition with M = O(|Γ|) — in particular any with M ≤ |E| — is exponentially
long. The ONLY escape is M ≫ |Γ|: the formal extension of the decomposition to
NON-REALIZED syndromes must have exponentially large L²-mass. ∎

Consistency: the character decomposition of e(P_T) has Γ = the character group, syndrome map
injective hence surjective onto Γ̂, σ = 1, and N = 2ⁿ ≥ (4/3)^{n/2} ✓.

**Unified picture (magic phases).** Three sufficient conditions for the exponential bound,
each coefficient-free: (H1) class independence; (SURJ) syndrome surjectivity; (M) off-syndrome
mass M = O(|Γ|). All are instances of σ = O(1), and σ = (|E|+M)/|Γ| is exact. Deficiency of
the syndrome map is once again the sole escape route — the same phenomenon Theorem SS
isolated for delta targets (§7.19), now appearing for unimodular targets through σ.

## 10.7 Attempts to remove the hypothesis (all recorded, all obstructed)

 (a) **Restriction to a random subspace V (dim m).** f|_V is again a product magic phase
     e(Σ_j|ℓ_j(y)|/8) and retains exponential decorrelation ε_V ≈ 2^{−min(m,n/2)/4}. If the
     RESTRICTED system were syndrome-surjective we would get N ≥ N_V ≥ ε_V^{−2} = 2^{Ω(m)}
     unconditionally. OBSTRUCTION: surjectivity requires |Γ_V| ≤ 2^m, while rank(Γ_V) can be
     as large as N; for N > m/2 surjectivity is impossible. The trick therefore only
     re-proves what it assumes. Recorded as a dead end.
 (b) **U³-duality.** ‖e(P_T)‖_{U³} = (3/4)^{n/8} (the double derivative of |x|/8 is linear and
     is constant only when h∘h' = 0), and quadratic phases have U³-dual norm 1, giving
     ‖c‖₁ ≥ (4/3)^{n/8}. Via ‖c‖₁ ≤ √(Nσ) this yields Nσ ≥ (4/3)^{n/4} — WEAKER than
     Theorem X's (4/3)^{n/2}. Recorded: the U³ route is subsumed.
 (c) **Bounding M or σ intrinsically.** σ = v†G^{−2}v with v†G^{−1}v = 1 and |v_i| ≤ ε gives
     λ_min ≤ ‖v‖² ≤ Nε² — i.e. ANY decomposition of a magic phase forces exponential
     ill-conditioning; and this inequality is EXACTLY equivalent to Theorem X. So no further
     information is extractable from second-order data. Combined with the chain construction
     (λ_min ≤ 2^{−2N/3}), the unconditional ceiling of the whole σ-route is N = Θ(n).

**Session verdict.** The Needed Theorem (S_p/S₄) is not needed and the paper is strictly
stronger without it: conditional Ω̃(n²) → conditional EXPONENTIAL, under three alternative
coefficient-free hypotheses (class independence; syndrome surjectivity; bounded off-syndrome
mass), in ALL prime dimensions. What remains open is exactly the syndrome-deficient,
circuit-carrying, ill-conditioned branch — the same object every route in this project has
identified, now with the sharpest possible formulation: σ = (|E| + M)/|Γ| must be
exponentially large, i.e. the formal extension of the decomposition to unrealized syndromes
must blow up exponentially.

## 10.8 Does relaxing EXPONENTIAL → QUASIPOLYNOMIAL open an unconditional route? [ANALYSIS]

Answer: essentially no — but the hypothesis weakens a lot, which is worth banking.

**(i) The σ-route's ceiling is LINEAR regardless of the target [PROVED].** Theorem X gives
N ≥ λ_min·ε^{−2} with ε^{−2} = 2^{0.415n/2}= 2^{0.2075n} (p = 2 form: ε^{-2}=(4/3)^{n/2}).
Even GRANTING the conditioning conjecture λ_min ≥ 2^{−2N/3} (which the telescoping Gauss
chain shows is best possible), self-consistency gives
    log₂N ≥ 0.415n − 2N/3  ⟹  N ≳ 0.62n.
The fixed point is linear: the target size never enters. So no relaxation of the goal
(exponential → quasipolynomial → n^{2+ε}) changes what this route can prove. Same for MT-type
counting (ceiling n²) and rank-type arguments (ceiling n): all ceilings are POLYNOMIAL and sit
far below quasipolynomial, so the relaxation cannot be exploited by any technique we have.

**(ii) What the relaxation DOES buy: a much weaker hypothesis [PROVED].** Since
N ≥ ε^{−2}/σ, the target N ≥ n^{log n} requires only
    σ ≤ ε^{−2}/n^{log n} = 2^{0.2075n − log²n},
whereas the exponential conclusion needed σ = O(1). So the conditional theorem can be stated
with the hypothesis "the coefficients are not MAXIMALLY large" rather than "σ = 1":

  **Corollary Q.** If σ = ‖c‖₂² ≤ ε^{−2}/n^{log n} then N ≥ n^{log n}. More usefully: for any
  δ > 0, σ ≤ 2^{(0.2075−δ)n} implies N ≥ 2^{δn} — still exponential. Quasipolynomial is
  therefore what one gets only in the extreme regime where σ is within a quasipolynomial
  factor of its maximum possible value.

**(iii) Consequence for how to state the paper.** The clean dichotomy is:
   either ‖c‖₂² ≤ 2^{(0.2075−δ)n} — and then N ≥ 2^{δn}, exponential;
   or ‖c‖₂ ≥ 2^{(0.104−δ/2)n} — the coefficients are exponentially large, within a
   sub-exponential factor of the maximum permitted by 1 = c†Gc.
No decomposition of a magic phase can avoid both. This is the strongest unconditional
statement the method yields, and it is stated in the paper as the trade-off N·σ ≥ ε^{−2}.

## 10.9 GOING ALL OUT ON ‖c‖₂ FOR MINIMAL DECOMPOSITIONS — five routes, results and verdicts

Setting: f = Σ_{i=1}^N c_i p_i minimal (so G invertible, c = G^{-1}v unique), v_i = ⟨f,p_i⟩,
|v_i| ≤ ε, 1 = c†Gc = v†G^{-1}v, σ = ‖c‖₂² = v†G^{-2}v.

**(1) Near-null avoidance [PROVED].** For any unit u, ⟨v,u⟩ = ⟨f, Σ_iu_ip_i⟩, so
    |⟨v,u⟩| ≤ ‖Σ_iu_ip_i‖₂ = (u†Gu)^{1/2}.
Spectrally: w_j := |⟨v,u_j⟩|² ≤ λ_j for every eigenpair. Hence with t_j := w_j/λ_j ∈ [0,1],
Σ_j t_j = 1 (this IS 1 = v†G^{-1}v) and σ = Σ_j t_j/λ_j. So v cannot load the near-null
directions more than √λ. UNFORTUNATELY the constraint set {t_j ≥ 0, Σt_j = 1,
Σt_jλ_j ≤ Nε²} yields exactly σ ≥ 1/(Nε²) (Theorem X) and NO upper bound: putting all weight
on λ_min is consistent. So second-order data is exhausted — any upper bound on σ needs
information beyond (G, v).

**(2) Algebraic/Cramer route [PROVED to be too lossy].** All data lie in Z[ζ₈,1/2]. Nice
sub-fact: for σ ∈ Gal(Q(ζ₈)/Q), σ(e(Q)) = e(kQ) with k odd, and B(kQ) = B(Q), so
ρ(kQ) = ρ(Q): **all Galois conjugates of a Gram entry have EQUAL modulus**
(|A_ij| = 2^{n−ρ_ij/2}, A := 2ⁿG). But the norm bound then gives only
|det A| ≥ (N^{N/2}2^{nN})^{-3}, whence σ ≤ 1/λ_min ≤ 2^{O(nN)} — the exponent scales with
N·n, while we need σ ≤ 2^{0.2n}. Determinant/Cramer bounds CANNOT work: every such bound
carries N in the exponent.

**(3) Sparse-polynomial (Remez/Nazarov) route [NEW ANGLE].** Writing ξ ∈ Γ̂ in generator
coordinates, Ĉ(ξ) = Σ_p C(p)∏_jξ_j^{a_{p,j}} is an N-TERM exponential polynomial in k
variables, with |Ĉ| ≡ 1 on the syndrome set E. A Remez/Turán-type inequality for sparse
exponential sums (Nazarov) bounds the sup off E by (C|Γ|/|E|)^{N−1}, giving
    **σ ≤ 1 + (C·|Γ|/|E|)^{2N}.**
So σ can be large only if the system is syndrome-DEFICIENT *and* the phantom values blow up
at the Remez rate. Useful qualitatively (it re-derives "surjective ⟹ σ = O(1)" and shows the
escape needs deficiency ratio ≥ 2^{Ω(n/N)}), but the exponential-in-N Remez constant is
unavoidable for sparse polynomials, so it does not give the target bound either.

**(4) Cluster/separation route [PROVED, subsumes the known conditions].** If the phase system
is R-separated with (N−1)2^{−R/2} ≤ 1/2 then λ_min ≥ 1/2 and σ ≤ 2. Generalization: if the
system splits into RANK-0 clusters (phases sharing a quadratic part, differing by characters
— exactly the full-support expansion of a stabilizer state) with cross-cluster separation R,
the within-cluster Gram is the IDENTITY (distinct characters are orthonormal), so the same
conclusion holds. In the stabilizer setting this recovers the folklore "quasi-orthogonal
states ⟹ exponential rank".

**(5) Verdict.** No unconditional bound on ‖c‖₂ was obtained, and routes (1)–(3) each fail for
the SAME structural reason: every available handle (spectral, algebraic, extremal-polynomial)
degrades exponentially in N, whereas the target σ ≤ 2^{0.2075n} must hold for N up to
quasi-polynomial. This is the precise form of the barrier: **bounding ‖c‖₂ is equivalent to
proving that quadratic-phase systems that decompose a magic phase cannot be as ill-conditioned
as generic quadratic-phase systems are allowed to be** (the telescoping chain). Any proof must
therefore use the TARGET (that f is a magic phase) beyond its correlation profile ε — the one
thing none of routes (1)–(4) does.

## 10.10 One more structural consequence: σ large ⟹ thickness [PROVED — near-null Thickness]

**Lemma NT.** If σ = ‖c‖₂² ≥ 2 then some phase p_i satisfies
        Σ_{j≠i} 2^{−ρ(p_ip_j^{-1})/2} ≥ 1 − 1/σ ≥ 1/2,
i.e. the system is rank-metrically THICK around p_i.
*Proof.* Put u := c/‖c‖₂. Then u†Gu = 1/σ, so with G = I + G_off,
|u†G_off u| = 1 − 1/σ, hence ‖G_off‖_op ≥ 1 − 1/σ. For a Hermitian matrix the operator norm
is at most the maximum absolute row sum, so some row i has Σ_{j≠i}|G_ij| ≥ 1 − 1/σ; and
|G_ij| = |bias(p_ip_j^{-1})| ≤ 2^{−ρ(p_ip_j^{-1})/2}. ∎

This is the near-null analogue of the exact Thickness Lemma (§6k.1) and it upgrades the
dichotomy to a purely structural one:
  **either σ = O(1) — and then N ≥ ε^{−2}/O(1), exponential —
   or the phase system contains a thick cluster: ≥ 2^{r/2}/O(log) phases within twisted rank
   r of a common phase, for some dyadic r.**
Since a stabilizer state's full-support expansion IS a rank-0 cluster, the second branch is
exactly the "stabilizer-like/clustered" regime, and this is the sharpest formulation of what
must be ruled out. It also explains the failure of routes (1)–(4) of §10.9: they are all
insensitive to clustering, whereas the entire difficulty lives there.

**FINAL STATUS of the ‖c‖₂ question.** Unconditional bound: NOT obtained, and I now regard it
as equivalent to the core open problem, for the reason isolated in §10.9(5): every available
handle degrades exponentially in N while the target must survive to N quasi-polynomial. What
IS obtained is a complete chain of equivalent structural reformulations — σ = O(1) ⟺
N exponential (Thm X); σ = (|E| + M)/|Γ| (Thm X2); σ ≥ 2 ⟹ thickness (Lemma NT) — so that the
single remaining question can be stated without reference to coefficients at all:
  **must the phase system of a minimal decomposition of a magic phase be rank-metrically
  thick?** If no (for some minimal decomposition), that decomposition is exponentially long.

## 10.11 ★ THE THICKNESS QUESTION IS SETTLED: THICK, NECESSARILY — and therefore the
dichotomy is CIRCULAR [PROVED, both directions]

**Theorem T (thickness is forced).** Every exact decomposition of a magic phase with
    N < ε^{−2}/2   (i.e. N < (4/3)^{n/2}/2 for p = 2)
is rank-metrically thick; quantitatively, some phase p_i satisfies
    Σ_{j≠i} 2^{−ρ(p_ip_j^{-1})/2} ≥ ‖G_off‖_op ≥ 1 − Nε² = 1 − o(1).
*Proof.* If every row sum of |G_off| were < 1/2 then ‖G_off‖_op < 1/2, so λ_min(G) > 1/2 and
σ ≤ 1/λ_min < 2; Theorem X then gives N ≥ ε^{−2}/σ > ε^{−2}/2, a contradiction. For the
quantitative form: Theorem X gives σ ≥ ε^{−2}/N, so λ_min ≤ 1/σ ≤ Nε², whence
‖G_off‖_op ≥ 1 − λ_min ≥ 1 − Nε², and the operator norm of a Hermitian matrix is at most its
largest absolute row sum. ∎

**Corollary (the route is circular).** The dichotomy "either σ ≤ 2 (⟹ N ≥ ε^{−2}/2) or the
system is thick" has an EMPTY first branch below the exponential threshold: a non-thick
decomposition can only exist if N is already ≥ ε^{−2}/2. Hence proving non-thickness for some
minimal decomposition is not a route to the exponential bound — it is LOGICALLY EQUIVALENT to
it. This settles the question the program has been circling: **thickness is not an obstacle to
be removed; it is a theorem, and the "good branch" of every thickness-style dichotomy in this
project is vacuous.**

**Consistency with all known decompositions [verified].**
 • Character decomposition (N = 2ⁿ): every difference is a character, ρ = 0, so the row sums
   are N − 1 — maximally thick ✓.
 • Blocks-of-b constructions: for the block-of-3 decomposition of the magic phase
   (f = Π_B e(|x_B|/8), each block expanded in the four phases i^{a|x_B|}, giving
   N ≤ 4^{n/3} = 2^{0.667n}), the row sums equal (2 + 2·2^{−3/2})^{n/3} − 1 = 2.707^{n/3} ≫ 1 ✓.
 • Two-qubit blocks give frank₃ ≤ 3^{n/2} (verified by hand: e(|x|/8) on two bits lies in the
   span of 1, i^{|x|}, i^{−|x|}), superseded by the block-of-3 bound 4^{n/3}.
So the best known upper bound for the full-support model is frank₃(e(P_T)) ≤ 4^{n/3}, every
known decomposition is thick, and Theorem T explains why: anything shorter than 2^{0.2075n}
MUST be.

**What this closes and what survives.**
 CLOSED: the σ/thickness dichotomy as a proof strategy (§10.10's Corollary is vacuous in the
 useful regime); with it, the last route that used only second-order data.
 SURVIVES: the conditional theorems (X1, X2 — (H1)/surjectivity are hypotheses on the phase
 system that are NOT implied by Theorem T, since thickness does not imply dependence or
 deficiency), and the upper bound 4^{n/3}.
 The honest position: within second-order/Gram-based methods the problem is now provably
 closed; an unconditional bound requires a genuinely different invariant — one sensitive to
 the target beyond its correlation profile, as §10.9(5) already indicated.

## 11. INVARIANTS BEYOND THE CORRELATION PROFILE — a wandering, with one real find

### 11.1 ★★★ THE DIGIT (LUCAS) REDUCTION: the magic phase IS a degree-4 symmetric phase
[PROVED — equivalence up to a factor 16]

By Kummer/Lucas, for x ∈ F₂ⁿ the k-th binary digit of the Hamming weight is
    bit_k(|x|) = C(|x|, 2^k) mod 2 = e_{2^k}(x) mod 2,
where e_j is the j-th elementary symmetric polynomial. Hence |x| ≡ e₁ + 2e₂ + 4e₄ (mod 8) and
    **f(x) = ζ₈^{|x|} = ζ₈^{e₁(x)}·i^{e₂(x)}·(−1)^{e₄(x)}.**
Now ζ₈^{e₁} and i^{e₂} are TWO-VALUED, hence each is a 2-term combination of dictionary
elements: ζ₈^{e₁} = A + B(−1)^{e₁} with (−1)^{e₁} a character; i^{e₂} = C + D(−1)^{e₂} with
(−1)^{e₂} a classical quadratic phase. Since quadratic phases form a group under multiplication,
multiplying a decomposition by a dictionary element preserves term count, so
    **frank₃(e(P_T)) ≤ 4·frank₃((−1)^{e₄})  and  frank₃((−1)^{e₄}) ≤ 4·frank₃(e(P_T)).**
So, up to a factor 16, the full-support magic-state problem IS the following purely classical
question:
    **how many quadratic phases are needed to write (−1)^{e₄(x)}, e₄ = the 4th elementary
    symmetric polynomial over F₂ (equivalently, the ±1 function of the 4's-bit of |x|)?**
This is an invariant of a completely different type: it replaces the analytic correlation
profile ε by an algebraic DEGREE-4 SYMMETRIC structure. Consequences and opportunities:
 • The target is now SYMMETRIC (weight-based), so the whole symmetric-function toolkit applies:
   Grolmusz–Tardos, the Constant Degree Hypothesis line, and in particular Kawałek–Weiß
   (STACS 2025, arXiv:2311.17440) who prove CDH for SYMMETRIC circuits. Our target is exactly a
   symmetric degree-4 phase against MOD2∘AND₂-type sums.
 • It explains the appearance of the mod-8 indicator in Mehraban–Tahmasbi's Theorem 1.4: their
   hard function is the same object viewed through its level sets.
 • It suggests a graded attack: the analogous reduction for depth-d magic states gives
   (−1)^{e_{2^{d−1}}}, so the difficulty is exactly the degree jump 2 → 4 (dictionary degree 2,
   target degree 4).

### 11.2 Other invariants considered (recorded, weaker)
 • **Galois equivariance.** For odd k, σ_k(e(Q)) = e(kQ) and σ_k(f) = f^k = f·i^{|x|} (a
   dictionary multiple, since f³ = f·i^{|x|}). Applying σ_k to a minimal decomposition yields
   another minimal decomposition; hence the SET of minimal decompositions is invariant under
   p ↦ p^k·(i^{|x|})^{-1}. If the minimizer is unique, its phase set is Galois-invariant.
 • **Permutation symmetry.** f is symmetric, so the set of minimal decompositions is
   S_n-invariant. Concrete fact [PROVED]: there are only EIGHT symmetric quadratic phases up to
   constants — (−1)^{a e₁ + b e₂}i^{c|x|}, a,b,c ∈ {0,1} — and every one of them has period 4
   in |x|, whereas f has period 8; so f is NOT in their span. Any decomposition therefore uses
   non-symmetric phases, hence (if unique) full S_n-orbits, of size ≥ n.
 • **π-adic filtration.** In Z[ζ₈], π = 1 − ζ₈ has residue field F₂ and every root of unity is
   ≡ 1 (mod π); writing p_i(x) = (1−π)^{a_i(x)} and f(x) = (1−π)^{|x|} and matching π-adic
   orders relates the digits of |x| (i.e. e₁, e₂, e₄ — the same objects as §11.1) to the
   dictionary data. At order π⁰ it only gives "the number of minimal-valuation coefficients is
   even". The useful content is exactly the digit identity of §11.1.
 • **Value-lattice.** Each f(x) lies in the finite set {Σc_iu_i : u_i ∈ μ₄}; combined with
   f(x) ∈ μ₈ this constrains the coefficient lattice, but weakly.
 • **Increment (winding).** Every edge of the cube changes f by a PRIMITIVE 8th root, while each
   dictionary phase changes by a 4th root — the same depth obstruction as §11.1, in local form.

### 11.3 REFEREE VERDICT on §11.1–11.2 (independent adversarial check) — reduction CONFIRMED,
four of my justifications corrected

**Confirmed sound:** the Lucas digit identity (checked weight by weight, m = 0..12); the
factorization f = ζ₈^{e₁}i^{e₂}(−1)^{e₄} (with the 0/1 lift load-bearing); two-valuedness of the
first two factors with A = (1±ζ₈)/2, C = (1±i)/2 all nonzero; (−1)^{e₁},(−1)^{e₂} ∈ D; group
closure of D including the depth-one carry ¼(d⊕d′) + ½(dd′)·x (the carry lands in the classical
linear slot, so degree ≤ 2 survives); and the equivalence, with the SHARP constants
    **¼·frank₃((−1)^{e₄}) ≤ frank₃(ζ₈^{|x|}) ≤ 4·frank₃((−1)^{e₄}).**
(My "factor 16" was the chained bound; 4 each way is the honest statement.)

**Corrections to my justifications (mine, not the referee's):**
 (C1) My reason for i^{e₂} ∉ D was WRONG. I claimed "(1/4)|q| has degree 4"; false in general —
     for n = 2, ¼|x₁||x₂| is a Tao–Ziegler monomial of degree 3. Correct proof is a three-point
     evaluation: x = 0 forces α = 0; x = e_a forces ½ℓ_a + ¼d_a = 0 hence ℓ_a = d_a = 0;
     x = e_a + e_b then forces ¼ = ½M̃ ∈ {0,½}, contradiction. Same style proves
     (−1)^{e₄} ∉ D for n ≥ 4.
 (C2) MISSING HYPOTHESES: n ≥ 4 is needed in "(−1)^{e₄} ∉ D" and in the period-4 argument (for
     n ≤ 3 the eight symmetric phases DO span the functions of |x| mod 4 and f IS in their span);
     uniqueness of the Tao–Ziegler canonical form should be cited where used.
 (C3) The eight-symmetric-phases fact yields only frank₃(f) ≥ 2 — a decomposition need not have
     symmetric terms, and symmetrizing costs n!. Do not advertise it as more.
 (C4) The GALOIS item has a genuine logical gap (σ ∈ Gal(Q(ζ₈)/Q) does not act on complex
     coefficients; also α ∈ T need not be dyadic). Repairable — the linear system is
     Q(ζ₈)-definable, so solvability over C descends — but then VACUOUS: f³ = f·i^{|x|},
     f⁵ = f·(−1)^{|x|}, f⁷ = f·(−i)^{|x|}, so frank₃(f^k) = frank₃(f) already follows from group
     closure. Galois symmetry gives NO leverage. Recorded as a dead end.

### 11.4 LITERATURE VERDICT on the e₄ target — the reduction is a REDISCOVERY (in cleaner form),
and the target already carries the known bounds

**Not virgin territory.** PSV §1.4 already observes that T_n(x) depends only on |x| mod 8 and
writes T_n = Σ_{j=0}^{7}b_jM_j with M_j the level-set indicators, explicitly stating that a
super-linear bound on the mod-8 function's rank gives one for χ(H^{⊗n}). My Lucas factorization
f = ζ₈^{e₁}i^{e₂}(−1)^{e₄} is a MULTIPLICATIVE refinement of that observation: it isolates a
SINGLE function (−1)^{e₄} with a factor-4 equivalence, rather than a 8-term additive spread.
Honest status: the equivalence class was known; this presentation of it (and the fact that the
period-4 part of the mod-8 structure is FREE — (−1)^{e₂} has sparsity 1) appears not to be in
print, but it is a repackaging, not a new theorem.

**Consequently the known bounds transfer to g = (−1)^{e₄}, in both dictionaries** (classical and
nonclassical: full-support i^{ℓ}(−1)^q functions ARE stabilizer states, so bounds stated against
all of Stab_n apply):
    exact: Ω(n) [PSV Thm 1.1]; and Ω̃(n²) via MT's δ = 0 remark (which our own first-session
    sweep already established: MT Thm 1.1 holds at δ = 0 for any magic state);
    approximate (constant δ, L²): Ω̃(n²) [MT Thm 1.4, verbatim about exactly |x| ≡ 0 mod 8];
    upper: OUR block construction gives frank₃(g) ≤ 4·4^{n/3} = O(2^{0.667n}), better than the
    trivial 2ⁿ the sweep found (stabilizer constructions like BSS/QPG do NOT transfer, since
    they use proper affine supports and converting costs 2^{codim}).
**So the reduction buys no new bound by itself** — its only value is as a change of language that
might admit a new technique. Calibration unchanged: an exact ω(n²) bound for g is precisely the
open problem.

**Kawałek–Weiß (symmetric CDH) does NOT transfer [verified].** Two independent blockers: their
top gate is MOD_q (converting to SUM_ℂ costs 2^s), and they require SYNTACTIC circuit symmetry,
which a minimal sparse decomposition need not have (symmetrizing costs n!). Encouraging only as
a diagnostic: their period obstruction p^{k_p} > d is sensitive to exactly the period-4 vs
period-8 distinction that makes e₄ hard, and in THEIR model Theorem 1 does give 2^{Ω(n)} for e₄.
Also confirmed: Lovett's Chevalley–Warning argument does not apply to g (it needs a single-point
indicator; g is balanced-ish), and PSV state their own barrier ("our techniques extend to
arbitrary functions of r stabilizer functions") which applies to g as well.

**Reading list from the sweep:** MT §§1.2, 3–4 (the δ = 0 scope); PSV §§1.3–1.5; Kawałek–Weiß §4
+ Grolmusz's Degree Decreasing Lemma (DMTCS 4(2):247–254, 2001) — the only machinery in the
literature that trades degree for size in a modular dictionary, i.e. structurally our
degree-4 → degree-2 question.

---
# PART V — fable review of opus5 Part IV (§§10–11), and one addition

## 12. VERDICTS (every proof re-derived by hand)

**§10.3 Theorem X — SOUND, and the best thing in Part IV.** 1 = ⟨f,f⟩ = Σ_ic_i⟨p_i,f⟩ and
Cauchy–Schwarz give N·σ ≥ ε^{−2}; with 1 = c†Gc ≥ λ_min σ this is exactly N ≥ λ_min ε^{−2}. Both
forms verified. The five-line proof genuinely supersedes the whole S_p/fold-count programme for
magic phases (my §9.4/§9.8 work), which I confirm is now unnecessary for this target.

**§10.3 Theorem X1 — SOUND, and NOT vacuous [I checked the point opus did not].** Under (H1)
the identity 1 = Σ_g R(g)g forces R(1) = σ = 1 (using that constants are absorbed, so the p_i
are distinct as functions and R(1) = Σ|c_i|²). Crucially: **(H1) is satisfiable and compatible
with thickness** — the character expansion of e(P_T) has all differences equal to characters,
which are linearly independent, so (H1) HOLDS there while the system is maximally thick, and
X1 correctly predicts N ≥ (4/3)^{n/2} against the actual N = 2ⁿ. So Theorem T does not empty
X1's hypothesis; the two are independent. This is the strongest statement in the project.

**§10.6 Theorem X2 — SOUND.** σ|Γ| = Σ_{ξ∈Γ̂}|Ĉ(ξ)|² = |E| + M by Parseval, since |Ĉ| = 1 on the
evaluation set; surjectivity gives σ = 1. Verified against the character expansion (syndrome map
injective, |E| = |Γ| = 2ⁿ).

**§10.10 Lemma NT and §10.11 Theorem T — SOUND, and the circularity verdict is right.**
u = c/‖c‖₂ gives u†G_off u = 1/σ − 1, hence ‖G_off‖_op ≥ 1 − 1/σ, and for Hermitian matrices
the operator norm is at most the largest absolute row sum. Theorem T then follows by
contradiction with Theorem X. I confirm the conclusion opus drew: the "either σ ≤ 2 or thick"
dichotomy has an empty first branch below the exponential threshold, so it cannot yield an
unconditional bound. Good, honest self-refutation.

**§11.1 Lucas reduction — SOUND (I re-derived it independently), and the calibration in §11.4
is right.** |x| ≡ e₁+2e₂+4e₄ (mod 8) by Lucas; the first two factors are two-valued with all
four constants nonzero; D is closed under multiplication; hence ¼·frank₃((−1)^{e₄}) ≤
frank₃(e(P_T)) ≤ 4·frank₃((−1)^{e₄}). It is a multiplicative repackaging of PSV §1.4 — cleaner,
but not new mathematics, and it inherits rather than improves the known bounds.

**Overall.** Part IV is opus5's strongest work: it replaced a conditional Ω̃(n²) with a
conditional EXPONENTIAL bound under two independent, checkable, coefficient-free hypotheses, and
it correctly identified and then closed its own remaining route. Nothing in §§10–11 needs
retraction.

## 12.1 One addition: when can (H1) fail? [PROVED]

(H1) fails exactly when the difference system carries a circuit Σ_g λ_g g ≡ 0. By strict
super-criticality (§6l.1), a circuit among phases with pairwise twisted ranks ≥ R needs more
than 2^{R/2} participants; the participants here are difference phases, of which there are at
most N². Hence
    **(H1) can fail only if some two difference phases lie within twisted rank 4log₂N of each
    other** — i.e. only if the difference system is non-separated at the logarithmic scale.
Combined with §12's observation that (H1) holds for the character expansion, this places (H1) in
the right light: it is a genericity condition on the DIFFERENCE system, orthogonal to thickness
of the phase system itself, and it fails only in a rank-metrically degenerate regime.

---

# PART VI — main branch, Fable 5 (2026-08-11). REDIRECTION: general bounds only.
# The deficient case opened.

## 13. Owner directive and reorientation

Owner (2026-08-11): general asymptotic lower bounds are the goal; no more exact
values of frank₃ for finite magic states. Target confirmed: **frank₃(F_n) / frank₃(δ)
asymptotics** (the QUP), not χ. The finite-value lines (r(n), frank₃(F₄) = 6) stay
closed per route-assessment.md.

Where the general frontier stands (from Parts II–V): Theorem SS is sharp on every
known construction, all of which are syndrome-surjective; the LP over the dictionary
(§7.22) shows the surjective optimum is exactly 2^{n/2}. Therefore
**the entire remaining problem is the syndrome-deficient case** (Theorem DT's thick
branch). This part attacks it. Conventions as in §7.19: δ = δ_{x₀} = Σ_{p∈A} C(p)p,
Γ := ⟨A⟩ inside the group of μ₄-valued quadratic phases (constants absorbed,
exponent 4), N = |A|, syndrome map σ(z) = ξ_z ∈ Γ̂ with ξ_z(g) = g(z), E = im σ,
D := |Γ| − |E|, ξ₀ := ξ_{x₀}. Fourier convention Ĉ(χ) := Σ_{p∈Γ} C(p)χ(p), so
δ(z) = Ĉ(ξ_z).

## 13.1 Lemma D1 (sparsest-function reformulation) [PROVED, exact]

Fix a subgroup Γ of the quadratic-phase group and a point x₀. Say Γ *isolates* x₀
if σ^{-1}(ξ₀) = {x₀}.
(a) If Γ does not isolate x₀ then NO exact decomposition of δ_{x₀} with phases in Γ
exists (a z ≠ x₀ with ξ_z = ξ₀ would force δ(z) = Ĉ(ξ₀) = δ(x₀) = 1 ≠ 0).
(b) If Γ isolates x₀ then
    N_min(Γ, x₀) = min{ |supp C| : C: Γ → C, Ĉ = 0 on E∖{ξ₀}, Ĉ(ξ₀) = 1 }.
*Proof.* δ(z) = Ĉ(ξ_z), so the decomposition identity is EXACTLY the two displayed
spectral conditions; conversely any such C, restricted to its support, is a legal
decomposition (every element of Γ is a constant times a dictionary phase, and the
constant folds into C). ∎
Modulation-invariance: replacing C by C·ξ₀ translates supp Ĉ by ξ₀^{-1} without
changing supp C, so WLOG the spectrum constraint set is S₀ := (Γ̂∖E)ξ₀^{-1} ∪ {1}
with f̂(1) = 1. **The deficient QUP is the problem: how sparse can a function on Γ
be whose spectrum lies in the (modulated) missed-syndrome set plus the trivial
character?**

## 13.2 Lemma D2 (the attained set generates the dual) [PROVED]

⟨E⟩ = Γ̂ always. *Proof.* If g ≠ 1 in Γ then g ≠ 1 as a function on F₂ⁿ, so some z
has ξ_z(g) = g(z) ≠ 1. Hence ∩_{v∈E} ker v = {1}, i.e. ⟨E⟩^⊥ = 1, i.e. ⟨E⟩ = Γ̂. ∎
So the missed set M := Γ̂∖E never contains the complement of a proper subgroup: E is
always a generating set, however deficient the system.

## 13.3 ★ Lemma D3 (self-defeating extremals): uncertainty equality forces N ≥ |Γ|/4
[PROVED — the first structural bound on deficiency savings]

**Lemma D3.** If a decomposition attains the Theorem-SS uncertainty bound with
EQUALITY, N(D+1) = |Γ|, then supp C is a full coset of a subgroup K ≤ Γ, and
consequently N ≥ |Γ|/4 ≥ 2^{rank(Γ)−2} ≥ 2^{n/3−2} (2^{n/2−2} classical).

*Proof.* Step 1 (equality forces DS-equality with full missed spectrum): supp Ĉ ⊆
M ∪ {ξ₀} has size ≤ D+1, and Donoho–Stark gives N·|supp Ĉ| ≥ |Γ|; equality in
N(D+1) = |Γ| forces |supp Ĉ| = D+1 and DS-equality.
Step 2 (DS equality analysis, hand proof): write f = C, s = |supp f|, ŝ = |supp f̂|,
sŝ = |Γ|. For x* ∈ argmax|f|:
   |f(x*)| ≤ (1/|Γ|) Σ_{χ∈supp f̂} |f̂(χ)| ≤ (ŝ/|Γ|)·max|f̂| ≤ (ŝ·s/|Γ|)·|f(x*)|,
and the two ends are equal, so every inequality is tight. Tightness of the third
forces, for EVERY χ ∈ supp f̂: |f(x)| = max|f| on all of supp f AND the argument of
f(x)χ(x) constant over x ∈ supp f. Hence for χ₁, χ₂ ∈ supp f̂ the character χ₁χ₂^{-1}
is CONSTANT on supp f, so supp f lies in one coset of K := Q^⊥ where
Q := ⟨supp f̂ · (supp f̂)^{-1}⟩ ≤ Γ̂. Then s ≤ |K| = |Γ|/|Q| ≤ |Γ|/ŝ = s, so equality
throughout: supp f is a FULL coset of K (and supp f̂ a full coset of Q).
Step 3 (generation is the killer): A = supp C = x*K, so Γ = ⟨A⟩ = ⟨x*⟩·K, and x* has
order dividing 4 (exponent-4 group), so |Γ| ≤ 4|K| = 4N. With rank Γ ≥ rank₃(δ) ≥ n/3
(CW-nc; n/2 classical, Lovett) this is exponential. ∎

**Corollary D3.1.** In any sub-exponential decomposition (N < 2^{rank Γ − 2}) the
uncertainty inequality is STRICT: the adversary cannot sit at the Donoho–Stark
extremal. The §7.21.4 counterexample (N = 2 = |Γ|/2 on Γ = Z₂²) is exactly the
extremal mechanism and exactly obeys the cap — its savings factor |Γ|/N = 2 ≤ 4.
**Deficiency at the extremal exchange rate is structurally unavailable: the support
would have to be a subgroup coset, but the support must GENERATE Γ, and a coset
generates almost nothing.** This is a new use of minimal-Γ generation as a
constraint — none of Parts I–V used it against the uncertainty extremals.

## 13.4 Lemma D4 (spectral coset-covering bound) [PROVED]

If supp Ĉ is covered by t cosets of a subgroup H ≤ Γ̂, then N ≥ |Γ|/(t·|H|).
*Proof.* Write supp Ĉ ⊆ ∪_{i≤t} χ_iH. For y ∈ Γ and h ∈ H^⊥ (annihilator in Γ,
|H^⊥| = |Γ|/|H|), Fourier inversion gives C(yh) = Σ_{i≤t} a_i(y)·χ_i(h): on every
H^⊥-coset, C is a ≤ t-term character sum on H^⊥. By DS on H^⊥, each coset carries
either 0 or ≥ |H^⊥|/t points of supp C; since C ≠ 0, N ≥ |H^⊥|/t. ∎
So coset-structured missed sets cannot produce sub-exponential decompositions
unless t·|H| is itself exponential: **savings require SPECTRAL SPREAD — a missed
set that is far from a bounded union of subgroup cosets.**

## 13.5 Lemma D5 (the syndrome map is quadratic) [PROVED]

σ(z+w) = σ(z)·σ(w)·σ(0)^{-1}·β(z,w), where β(z,w) ∈ Γ̂ is the bi-additive map
β(z,w): e(Q) ↦ e(B_Q(z,w)), B_Q(z,w) := Q(z+w) − Q(z) − Q(w) + Q(0).
*Proof.* The identity is the definition of B_Q read through ξ. For deg Q ≤ 2 all
double derivatives D_uD_vQ are constants, so telescoping over coordinates makes
B_Q(z,w) bi-additive in (z,w); B_{Q+Q'} = B_Q + B_{Q'} and constancy of Q−Q' kills
well-definedness issues, so each β(z,w) is a character of Γ and β is bi-additive
into Γ̂. ∎
Consequences. (i) E is the image of an explicit QUADRATIC map F₂ⁿ → Γ̂ — the missed
set is a quadratic-image complement, the object of §6n, not an arbitrary set.
(ii) If β ≡ 1 (all phases linear characters) then σ is a homomorphism times a
constant, E is a coset of a subgroup, M is coset-structured, and Lemma D4 applies
directly — deficiency is carried entirely by the bilinear twist β.

## 13.6 The new named target: (DS-STAB), with honest status

**(DS-STAB).** Does N(D+1) ≤ λ·|Γ| force supp C to be covered by O_λ(1) cosets of
a subgroup K ≤ Γ with |K| = O_λ(N)?
If yes with polynomial (even quasi-polynomial) dependence on λ, then Step 3 of D3
generalises: A ⊆ ∪_{i≤t}p_iK ⟹ Γ = ⟨A⟩ ≤ ⟨p_1..p_t⟩K ⟹ |Γ| ≤ 4^t|K| — and
**deficiency can never beat the surjective bound by more than the stability
constants: Hatami's conjecture for AND follows up to 2^{o(n)}.**
Honest status: this is an inverse/stability theorem for the uncertainty principle
on abelian 2-groups — same family as the quantitative idempotent theorem
(Green–Sanders), which needs ‖Ĉ‖_A control we do not have; for integer/Boolean
valued functions sparse spectrum forces junta/coset structure, but C is
complex-valued. Product examples (tensor powers of the Z₂² extremal) stay
coset-structured at every λ = 2^m, so no cheap counterexample; a genuine
counterexample would itself be a new deficient-construction candidate — either
outcome is progress. This is the right difficulty to be stuck on: it replaces
"classify thick subgroups" (DT) by a single clean stability question with no
rank-metric quantifiers in it.

## 13.7 Compression-branch recursion [program, one caveat]

Missedness of v is the level-set condition Σ_{g≠1} v̄(g)·bias(g) = −1 (from
#fiber(v) = 0), and by DT the bias mass concentrates on the low-rank part
Γ_low = {g : ρ(g) ≤ r}. To the extent the high-rank tail is negligible, the
condition depends only on v̄|_{Γ_low}, so M is (approximately) a union of cosets of
H := Γ_low^⊥ ≤ Γ̂, with the number of cosets t = #missed restricted syndromes ON
Γ_low. Lemma D4 then gives N ≥ |Γ|/(t|H|) = |Γ_low|/t — i.e. **the deficiency
question RECURSES onto the low-rank subgroup**: sub-exponential N needs Γ_low to be
missing almost all of ITS syndromes, one scale down. Caveat before this becomes a
theorem: the tail Σ_{g high} |bias(g)| is an ℓ¹ quantity and thickness only
controls ℓ²-type sums; the approximation step needs an exception-set argument
(§4f-style) or a scale cutoff. This is the precise form of DT's branch (ii)
"quotient + recursion", now with the quantitative engine (D4) identified.

## 13.8 Next steps (in order)

1. (DS-STAB) on F₂^k first (classical systems, exponent 2): try the polynomial
   method / dimension argument directly on "sparse function, spectrum in M ∪ {1}".
2. Make §13.7 rigorous at a single scale (exception sets for the ℓ¹ tail).
3. Diagonal branch: transfer Ghasemi–Kopparty's support-sum bound to
   diagonal-thick Γ (DT branch (i)) — the one literature tool for deficient-type
   dictionaries.
4. Counterexample hunt (BY HAND, small cases): a deficient isolating system whose
   missed set is NOT coset-structured; §7.21's b = 6, k = 2 candidate is the
   natural first configuration to analyse — but analytically, not by census.

## 14. The sign-problem correspondence (owner's question, 2026-08-11) [ANALYSIS]

Question: does the QMC sign problem relate to the coefficient-vector obstruction
(large ‖c‖ with miraculous cancellation)? Answer: yes, precisely — and the
mapping shows our ℓ¹ layer is already sharp, our wall is their wall, and their
one genuinely unmined idea has exactly the shape §10.11 demands.

**The dictionary.** Quasiprobability simulation over stabilizer frames samples
i ∝ |c_i| and reweights by arg(c_i); cost/variance ∝ ‖c‖₁² (negativity). The
ℓ¹ minimum over decompositions is the STABILIZER EXTENT ξ (pure-state
robustness of magic); the field's dual-witness bound is ξ ≥ 1/F², F = stabilizer
fidelity = our ε, and BBCCGH's multiplicativity (≤3-qubit factors) gives
ξ(T^⊗n) = ε^{-2} EXACTLY (not multiplicative in general — Heimendahl et al.).
Under this dictionary Theorem X (N·σ ≥ ε^{-2}) is: extent dual-witness bound
(‖c‖₁ ≥ ε^{-1}, witness = the state itself) + Cauchy–Schwarz ‖c‖₁² ≤ Nσ.
"Average sign" ⟨s⟩ ≈ ‖f‖/‖c‖₁, so Theorem X rearranged says: **any decomposition
with N < ε^{-2} has average sign ≤ √N·ε — every small decomposition is an
exponentially severe sign-problem representation of the magic state.** σ = ‖c‖₂²
is the (squared) inverse-average-sign in our normalisation; Theorem T (thickness
forced) is the statement that this severity cannot be excluded by any
Gram/second-order method.

**The wall is shared.** The owner's diagnosis (coefficients arbitrarily large,
miraculous cancellation) is exactly §6g's telescoping Gauss chain + §10.11's
closure verdict. The sign-problem field's core results CORROBORATE the verdict
rather than bypass it: deciding/curing sign problems is NP-hard (Troyer–Wiese;
Marvian–Hastings et al.) — the space of cancelling representations is genuinely
unstructured. Their ℓ¹/witness technology is fully absorbed already (= our ε
bounds); ℓ¹ is solved sharply on both sides, and the open gap on both sides is
identical: ℓ⁰ vs ℓ¹, i.e. σ.

**The importable idea: INTRINSIC sign problems.** Recent TQFT results prove some
phases admit NO sign-problem-free representation under any local basis change
(Smith–Golan–Ringel PRResearch 2020 ×2; Ringel–Kovrizhin; arXiv:2503.21925
"nonpositive Gauss sum as an indicator"). The obstruction is an INVARIANT of the
phase (anyon statistics / modular data not forming complete root-of-unity sets —
and in 2503.21925, literally the sign of a Gauss sum), NOT a dual witness. This
is exactly the shape §10.11 demands ("an invariant sensitive to the target beyond
its correlation profile ε"). Ellison–Kato–Liu–Hsieh (Quantum 5, 612 (2021),
"Symmetry-protected sign problem and magic") already connect sign problems to
MAGIC — the closest existing bridge between the fields. OPEN TRANSFER QUESTION
(worth one session): is there an intrinsic-cancellation invariant of e(P_T) —
candidate: the μ₈ level / the Lucas layer e₄ (§11.1), the exact analogue of
"statistics not exhausting roots of unity" — that lower-bounds σ for ALL
decompositions, where ε provably cannot? Calibration to check first: the
invariant must vanish for δ/AND-type targets or it would contradict the 2^{n/2}
folklore construction's σ = 1... no — folklore is σ = 1 with N = 2^{n/2}; the
invariant must obstruct SMALL-N-with-large-σ, i.e. bound N directly or bound σ
on SPARSE supports only. That sparsity-restriction is where the novelty would
have to sit — flag this as the honest difficulty before investing.

**Convergence with Part VI.** In the deficiency frame the correspondence is
exact: surjectivity forces |Ĉ| ≡ 1 (zero cancellation freedom — "sign-free" in
modulus, SS sharp); the missed set M is precisely where Ĉ is unconstrained,
i.e. THE ONLY PLACE CANCELLATION CAN HIDE. (DS-STAB) is literally a
"no miraculous cancellation without coset structure" theorem-candidate. The
sign-problem intuition and the current line are the same question.

**Conditional calibration (verify before citing):** fine-grained results
(Huang–Newman–Szegedy-type) give ETH-conditional exponential lower bounds for
strong simulation, hence conditionally for χ — evidence the truth is
exponential; exact statement to be re-checked before use.

## 15. SOLVING ATTEMPT (2026-08-11, full session): the normal form and the λ-adic
invariant. Two theorems proved; the problem not solved; the ceiling of each new
tool located honestly.

### 15.1 ★ Theorem D6 (normal form: every decomposition is a coset lift of a
primitive one) [PROVED — resolves the coset half of (DS-STAB) for free]

Let C decompose δ_{x₀} with group Γ = ⟨A⟩, modulated so the spectrum contains 1.
Let H := ⟨supp Ĉ⟩ ≤ Γ̂ be the spectral group and K := H^⊥ ≤ Γ.
(a) C = (character) × (lift of a function g on Q := Γ/K): supp C is a union of
    s_Q FULL cosets of K, where s_Q = |supp g|. Hence **N = s_Q·|K| exactly.**
    *Proof.* C = χ₀·u with u := (1/|Γ|)Σ_{η∈H}Ĉ(χ₀η)η a combination of H-characters,
    hence K-periodic. ∎
(b) On the cell V := Cell_K(x₀) = {z : g(z) = g(x₀) ∀g ∈ K}, every element of K
    is constant, so Q acts as a group of functions on V; the conditions
    Ĉ(ξ_z) = δ_{z,x₀} hold automatically for z ∉ V (spectrum ⊆ ξ₀H and
    ξ_z ∈ ξ₀H ⟺ z ∈ V by biduality), and for z ∈ V they say exactly that
    **g is an exact decomposition of δ_{x₀} ON THE CELL V with phase group Q,
    whose spectral ratios generate ALL of Q̂ (primitive).**
(c) Consequences. (i) Deficiency savings through subgroup/coset structure are
    completely classified: they pay |K| per quotient term (N = s_Q|K|) and
    reduce the problem to a primitive one on a quadratic cell — the recursion
    suspected in §13.7, now exact and unconditional, no ℓ¹-tail caveat needed.
    (ii) (DS-STAB)'s coset half is automatic: EVERY decomposition has
    perfectly coset-structured support; the entire question is the size s_Q of
    the PRIMITIVE CORE. (iii) The primitive core restated: a function g on a
    group Q, |supp g| = s, spectrum generating Q̂ and avoiding the attained
    syndromes of the cell; the open question is a lower bound on s. The D3
    generation argument gives only s ≥ rank(Q) here — LINEAR. The wall stands,
    but it now has a single, clean face.

### 15.2 ★★ THE λ-ADIC INVARIANT: forced denominators [Theorem V, PROVED]

Motivation (owner's sign-problem question, §14): archimedean cancellation of
huge coefficients is unconstrained (§10.11), but decompositions are forced to be
ALGEBRAIC, and cancellation at the finite place above 2 is governed by exact
F₂ carry algebra. This evades the §10.11 closure: v_λ is not a function of the
correlation profile ε. In-repo precedent: the λ-adic exclusion at n = 2
(r_der log, 2026-08-06/07).

Setup. WLOG coefficients lie in Q(i): the defining linear system has entries in
Z[i] (dictionary values in μ₄), and solvability over C implies solvability over
the base field with support no larger. Let λ := 1 − i (so λ² = −2i, 2 = iλ²,
i = 1 − λ, v := v_λ, v(2) = 2, Z[i]/λ = F₂), digits b_k(x) ∈ {0,1} of the
λ-adic expansion x = Σ_k b_k(x)λ^k, unique.

**Carry-weight Lemma.** Let x₁,…,x_N be λ-integral. Then each digit
b_k(Σᵢxᵢ) is a finite F₂-polynomial in the digits {b_a(xᵢ) : a ≤ k}, and every
monomial with m digit-factors satisfies  k ≥ (min layer of its factors) + 2log₂m.
*Proof.* Layer-wise integer sums: Σᵢxᵢ = Σ_a λ^a n_a with n_a = Σᵢb_a(xᵢ) ∈ Z≥0,
and bit_t(n_a) = e_{2^t}(b_a(x_·)) mod 2 (Lucas): a multiplicity-2^t monomial.
Rewrite 2^t = i^tλ^{2t} — cost exactly 2t layers for multiplicity 2^t — then
eliminate unit/integer constants via i = 1 − λ, −1 = 1 + λ² + λ³ + … and binary
splitting of integer constants: each such step raises the layer by ≥ 0 and adds
no digit-factors. Iterate; every path from source layer a to sink layer k
strictly increases the layer, so finitely many paths (coefficients in F₂ =
path-count parity). Composition: merging pieces of multiplicities m₁, m₂ at
layers k₁, k₂ costs ≥ 2 layers and gives m ≤ 2max(mᵢ), so
2log₂m ≤ 2 + max(kᵢ) − a ≤ k − a; induction closes. Idempotent reduction b² = b
only lowers m, which only weakens the requirement. ∎

**Theorem V (forced denominators).** Every exact decomposition
δ_0 = Σᵢcᵢpᵢ over the μ₄ quadratic dictionary satisfies
    minᵢ v_λ(cᵢ) ≤ −2log₂(n/3)   (classical dictionary: ≤ −2log₂(n/2)),
and the top carry layer must involve ≥ n/3 (classical: n/2) DISTINCT terms,
re-deriving N ≥ n/3 (resp. N ≥ n/2 — the sharp Lovett/CW constant) with no
Chevalley–Warning input.
*Proof.* V := −minᵢv(cᵢ) ≥ 1: else reduce mod λ; pᵢ ≡ 1, so the left side is
constant in z while δ₀ mod λ is not (n ≥ 1). Multiply by λ^V: Σc̃ᵢpᵢ = λ^Vδ₀
with all c̃ᵢ integral, some c̃ᵢ a unit. Fix z: the right side has digits
b_j = 0 (j ≠ V) and b_V = δ₀(z). Each summand c̃ᵢpᵢ(z) takes one of only FOUR
values {c̃ᵢ, ic̃ᵢ, −c̃ᵢ, −ic̃ᵢ} selected by (q₀ᵢ(z), q₁ᵢ(z)) — the two bits of
Qᵢ(z), with deg q₀ᵢ ≤ 1 (bit-0 of the Z₄-linear part) and deg q₁ᵢ ≤ 2 (the
classical quadratic plus binary carries of the linear part, quadratic by Lucas).
So every digit function z ↦ b_a(c̃ᵢpᵢ(z)) is a Boolean function of two bits:
an F₂-polynomial of degree ≤ 3 (classical: one bit, degree ≤ 2). By the Lemma,
b_V(S(·)) = δ₀ is a finite sum of carry monomials; δ₀ = Π(1+zᵢ) has degree n,
so some single monomial has z-degree ≥ n; a monomial with d distinct terms has
z-degree ≤ 3d, so d ≥ n/3, hence N ≥ n/3 and m ≥ d ≥ n/3, so
V ≥ 2log₂(n/3) by the Lemma (min layer ≥ 0). Classical: 3 → 2 throughout. ∎

### 15.3 Calibration and consistency checks

 • Classical constant is SHARP at the linear level: N ≥ n/2 = Lovett's bound,
   derived purely λ-adically. The μ₄ constant n/3 matches CW-nc. The mechanism
   is the right 2-adic home of the degree bound (Ax–Katz-flavoured; the
   denominator statement for DECOMPOSITIONS appears new — literature check
   pending, not run today).
 • Folklore construction: coefficients 2^{−n/2}, v = −n ≤ −2log₂(n/2) ✓ (the
   theorem is far from tight there; truth plausibly −Θ(n) for minimal systems).
 • n = 2, two-term witness (q = z₁z₂+z₁+z₂): v(1/2) = −2 ≤ 0 ✓; V ≥ 1 matches.
 • Magic-phase target e(P_T): its digit layers stop at degree 4 (Lucas: |z|, e₂,
   e₄), so Theorem V's engine gives only O(1) forced layers there — the λ-adic
   route as constituted is a DELTA/AND tool, consistent with the programme
   split (SS/deficiency for δ; the magic phase still needs an invariant beyond
   ε — v_λ is a candidate FAMILY but with no leverage yet on unimodular targets).
 • §10.11 compatibility: v_λ is not determined by the correlation profile, so
   the closure verdict does not apply to it — this is the first post-closure
   invariant in the project with a proved nontrivial consequence.

### 15.4 Honest status of the solving attempt

NOT SOLVED. Both new tools individually cap at LINEAR today: D6's generation
bound gives s_Q ≥ rank(Q); Theorem V's degree count gives N ≥ n/3. What is
genuinely new: (1) the deficient/coset escape route is now a NORMAL FORM, not
an enemy — all savings are |K|-per-term subgroup passes down to a primitive
core on a quadratic cell; (2) the coefficient-blowup intuition is now a
THEOREM (denominators are forced, growing with n) in a formalism the Gram
closure cannot see. The two levers for superlinear, in order:
 (λ1) INTERMEDIATE LAYERS: Theorem V uses only the top layer V and one
      monomial. Layers 1..V−1 must all vanish identically while unit
      coefficients are present — a hierarchy of ~V·(monomial count)
      F₂-constraints against ~N·(V + n²) digit freedoms. Count it. The known
      constructions satisfy it with N = 2^{n/2}; the question is whether
      N = poly(n) is compatible with the FULL hierarchy, not just the top.
 (λ2) CELL VERSION of Theorem V (for the D6 recursion): degrees must be read
      modulo the cell ideal; if the forced-denominator bound survives
      restriction to cells, the two tools compose: primitive core on a cell
      + λ-adic hierarchy on that cell. Composition is where a superlinear
      bound would first plausibly appear.

## 16. THE HIERARCHY COUNTED (2026-08-11, continuation): Theorem V upgraded from
logarithmic to LINEAR and tight. The λ-adic programme reaches its own sharp
linear milestone; the superlinear residue isolated as a lattice question.

### 16.1 Classical linearization and the window system [exact reformulation]

Classical phases: (−1)^{q(z)} = 1 − 2q(z) EXACTLY as integer-valued functions
(q(z) ∈ {0,1} the Boolean value of the degree-≤2 polynomial). So an exact
decomposition δ₀ = Σᵢcᵢ(−1)^{qᵢ} is, after clearing denominators, an INTEGER
identity
    Σᵢ aᵢ qᵢ(z) = A − B·δ₀(z)   for all z ∈ F₂ⁿ,
with aᵢ ∈ Z not all even (normalise by dividing out common 2s), A, B ∈ Z,
B ≠ 0, and min v₂(cᵢ) = −1 − v₂(B). Apply the multilinear-coefficient
functionals c_T (Möbius over the subcube of T ⊆ [n], off-T coordinates at 0):
c_T(δ₀) = (−1)^{|T|} for every T. Hence the ENTIRE decomposition identity is
equivalent to the window system
    (W_T):   Σᵢ aᵢ·c_T(qᵢ) = A·[T = ∅] − B·(−1)^{|T|}     for ALL T ⊆ [n].
One equation per window T; the full λ-adic hierarchy of §15 is exactly the
2-adic content of this system.

### 16.2 Granularity of low-degree Boolean functions [PROVED, self-contained]

**Lemma G1 (exponential-sum divisibility, Ax over F₂ with a 3-line proof).**
For P ∈ F₂[s₁..s_k] of degree ≤ d: v₂(Σ_{s∈F₂^k}(−1)^{P(s)}) ≥ ⌈k/d⌉.
*Proof.* (−1)^{P} = Π_{U∈mon(P)}(1 − 2s^U); expand: Σ_{J⊆mon(P)}(−2)^{|J|}s^{∪J};
sum over s: Σ_s s^W = 2^{k−|W|}; the J-term has v₂ = |J| + k − |∪J| with
|∪J| ≤ min(k, d|J|): if d|J| ≥ k this is ≥ |J| ≥ k/d, else ≥ k − (d−1)|J| > k/d. ∎

**Lemma G2 (granularity).** For Boolean f of F₂-degree ≤ d and T ≠ ∅:
v₂(c_T(f)) ≥ ⌈|T|/d⌉ − 1.
*Proof.* c_T(f) = Σ_{S⊆T}(−1)^{|T∖S|}f(1_S) and f = (1−(−1)^f)/2 pointwise, and
Σ_{S⊆T}(−1)^{|T∖S|} = 0, so c_T(f) = −½Σ_{s∈F₂^{|T|}}(−1)^{|s| + f|_T(s)}: half an
exponential sum of a degree-≤d polynomial (f restricted to the T-subcube plus a
linear term). Apply G1. ∎

**Lemma G3 (exact valuations for quadratics).** For deg-2 q, the inner sum is a
classical quadratic Gauss sum over F₂^{|T|}: it is 0 or ±2^{|T| − r_T/2} where
r_T = rank of the symplectic form B_q(x,y) = q(x+y)+q(x)+q(y) restricted to the
T-subcube. Hence
    v₂(c_T(q)) = |T| − 1 − r_T/2   (or ∞).
The window system (W_T) is therefore a 2-ADICALLY GRADED, RANK-METRIC-INDEXED
lattice system: Part I's rank metric returns, now carrying exact 2-adic weights
over all coordinate windows simultaneously.

### 16.3 ★★★ THEOREM V′ (linear forced denominators, TIGHT AT EVERY n) [PROVED]

**Theorem V′.** v₂(B) ≥ ⌈n/2⌉ − 1. Equivalently: every exact decomposition of
δ₀ into classical quadratic phases has a coefficient with
    v₂(cᵢ) ≤ −⌈n/2⌉,  i.e. denominator at least 2^{⌈n/2⌉}.
*Proof.* Window T = [n] of (W_T): Σᵢaᵢc_{[n]}(qᵢ) = −B(−1)ⁿ. By G2 (d = 2)
every term has v₂ ≥ ⌈n/2⌉ − 1, so v₂(B) ≥ ⌈n/2⌉ − 1; and
min v₂(cᵢ) = −1 − v₂(B). ∎

**Tightness at every n.** The folklore construction (pair the coordinates; for
odd n tensor one 1-qubit factor (1+(−1)^z)/2) has denominators exactly
2^{⌈n/2⌉}. So Theorem V′ is sharp on the nose, all n. This CLOSES the
forced-denominator question for classical decompositions of δ, and supersedes
§15's Theorem V (whose top-layer count gave only 2log₂(n/2)). The owner's
"coefficients blow up miraculously" is now fully quantified at the finite
place: the blowup is exactly 2^{n/2}, forced, with zero slack.

### 16.4 Corollaries of the window system [all PROVED]

 (a) **Integral sign-problem bound.** Window T = {j} (any j): c_{{j}}(qᵢ) ∈
     {−1,0,1}, so Σᵢ|aᵢ| ≥ |B| ≥ 2^{⌈n/2⌉−1}: after clearing denominators the
     integer coefficient mass is exponential — the exact-arithmetic avatar of
     the severe sign problem, unconditional.
 (b) **Full-rank parity.** At T = [n], terms achieve v₂ = ⌈n/2⌉−1 only if
     r_{[n]} is maximal and aᵢ is odd (G3): dividing (W_{[n]}) by 2^{⌈n/2⌉−1},
     when v₂(B) = ⌈n/2⌉−1 the number of full-rank quadratics with odd aᵢ (and
     nonvanishing Gauss sum) is ODD — in particular ≥ 1: every
     minimal-denominator decomposition contains a full-rank quadratic phase.
 (c) **The local–global pincer: a third proof of the near-linear bound.**
     Minimality ⟹ phases linearly independent (§6f) ⟹ an invertible N×N value
     matrix M′ = ((−1)^{qᵢ(zⱼ)}); Cramer gives V ≤ v₂(det M′); det M′ is a
     NONZERO INTEGER, so its 2-part is bounded by its archimedean size:
     v₂(det M′) ≤ log₂|det M′| ≤ (N/2)log₂N (Hadamard). With Theorem V′:
         (N/2)·log₂N ≥ ⌈n/2⌉ − 1,  i.e.  N ≥ Ω(n/log n).
     A number-theoretic pincer — the 2-adic and archimedean places squeezing
     the same determinant — entirely independent of CW, of Gauss-sum
     correlations, and of the uncertainty principle.

### 16.5 Honest ceilings, and the superlinear residue in its new form

 • The single-determinant pincer CAPS AT LINEAR for a structural reason:
   ±1 matrices always have v₂(det) ≥ N − 1, so no strengthening of the
   determinant-valuation bound can push (c) beyond N ≳ n/2 — which would
   merely re-match the sharp constant. Superlinear cannot come from one
   Cramer solve.
 • The true residue is the LATTICE-REACH QUESTION (LAT): let L ⊆ Z^{2ⁿ} be
   the lattice generated by the N columns (c_T(qᵢ))_T (rank-graded by G3).
   (W_T) says B·((−1)^{|T|})_T ∈ L + Z·e_∅ with v₂(B) ≈ n/2. The Sylvester–
   Hadamard/subgroup systems realise this with N = 2^{n/2}; nothing smaller
   is known; every mechanism so far (degree, uncertainty, generation,
   determinant) caps at linear. (LAT) is where a superlinear bound now lives:
   show that N quadratic columns cannot 2-adically reach the all-±1 vector
   at depth n/2 unless N = ω(n). The grading by restricted symplectic ranks
   across all windows is strong, code-like structure (2-adic weight
   enumerators / MacWilliams-type constraints are the natural imports), and
   it composes with the D6 normal form: primitivity excludes the known
   (subgroup) extremals. This is the sharpest formulation the programme has
   ever had of the superlinear question, and the first with exact integral
   structure rather than analytic inequalities.
 • Extensions pending (not claimed): μ₄ dictionary version of V′ (λ-adic
   Gauss sums; expected v_λ(B) ≥ n − O(1), nonclassicality buying only the
   n/3 vs n/2 isolation constant); cell version for the D6 recursion.

## 17. THE (LAT) SIEGE (2026-08-11, continuation 2): a tight height–length
tradeoff theorem; the design laws of the window system; the wall in final form.

### 17.1 ★★ Theorem H (height–length tradeoff, both ends tight) [PROVED]

Normalize any classical decomposition to its integer form Σaᵢqᵢ = A − Bδ₀
(§16.1: aᵢ ∈ Z not all even). Let H := maxᵢ|aᵢ| (the height). Then
    **N · H ≥ |B| ≥ 2^{⌈n/2⌉−1}.**
*Proof.* Window T = {j}: c_{{j}}(qᵢ) ∈ {−1,0,1}, so
2^{⌈n/2⌉−1} ≤ 2^{v₂(B)} ≤ |B| = |Σᵢaᵢc_{{j}}(qᵢ)| ≤ N·H — using Theorem V′ and
the fact that a nonzero integer is at least its 2-part. ∎

Sharpness at BOTH ends: the folklore construction has H = 1, N = 2^{n/2}
(equality up to the −1); and Cramer solutions at small N have exponential
height, as they must. Consequences:
 (a) **Bounded-height decompositions are exponentially long, unconditionally:**
     H ≤ 2^{o(n)} ⟹ N ≥ 2^{n/2−o(n)} — Hatami's conjecture holds with the
     sharp constant against every sub-exponential-height adversary. This is
     the exact-integer sharpening of the coefficient dichotomy the programme
     kept circling (§6f, §10.9): not ℓ¹ vs N (trivial for δ: folklore has
     ‖c‖₁ = 1) but HEIGHT-after-normalisation vs N, with constant 2^{1/2}
     per qubit, tight.
 (b) **Small decompositions are doubly monstrous:** N = poly(n) forces
     integer heights ≥ 2^{⌈n/2⌉−1}/poly AND denominators ≥ 2^{⌈n/2⌉}
     (Theorem V′) simultaneously. The "miraculous cancellation" is now
     quantified on both the archimedean and the 2-adic side, with matching
     exponential rates — the two-place squeeze conjectured in §14, proved.

### 17.2 Design laws of the window system [PROVED, the structural residue]

 (i) **Covering law.** For every T ≠ ∅ some c_T(qᵢ) ≠ 0 (else the window sum
     is 0 ≠ ±B). Cheap to satisfy (the complete-graph quadratic
     Σ_{i<j}zᵢzⱼ + Σzᵢ covers all windows alone — computed via the corank-1
     kernel 1_T; covering is not the obstruction).
 (ii) **Min-level parity law.** Fix T; let m_T := minᵢ v₂(aᵢc_T(qᵢ)) (over
     nonvanishing entries) and S_T its achiever set. If m_T < v₂(B) then
     |S_T| is EVEN. With G3 this is a rank-design condition: the terms
     maximizing (restricted symplectic rank − 2v₂(aᵢ)) must pair up at every
     window where they overshoot. At T = [n] it reproduces §16.4(b).
 (iii) **Restriction laws.** Fixing z_j = 0 preserves the identity with the
     SAME (aᵢ, A, B) — the one coefficient vector solves the δ-problem on
     every 0-subcube simultaneously. Fixing z_j = 1 yields a FLAT identity
     Σaᵢq̃ᵢ = A: i.e. every off-subcube carries an exact integer DEPENDENCY
     among ≤ N+1 restricted phases (subtract the constant, a phase). By
     strict super-criticality (§6l.1), the restricted system has two phases
     within twisted rank 2log₂(N+1) — every decomposition of δ is
     rank-metrically clustered in EVERY off-restriction, re-deriving
     Theorem T's thickness at all scales from the integer identity alone.

### 17.3 Depth is exhausted at n/2; superlinear needs solution-coupled depth

Universal congruences (functionals Φ with Φ(profile of q) ≡ 0 mod 2^M for ALL
quadratics q and Φ(w) odd) cannot certify depth beyond ⌈n/2⌉−1: the folklore
solution has v₂(B) = ⌈n/2⌉, so any deeper universal congruence would be
violated by it. Theorem V′ is therefore the END of the universal-congruence
line, exactly as far as it goes. A forced-depth theorem that beats it must
COUPLE depth to N: "few generators can reach w only deeply". The pincer
(§16.4c: v₂(B) ≤ v₂(det M′) ≤ (N/2)log₂N for minimal systems) then converts
any such theorem into an N-bound:
    **forced-depth h(N) with h(N) > (N/2)log₂N at N = Õ(n) ⟹ superlinear N**
(e.g. h(N) ≈ n²/√N would give N ≥ n^{4/3}; consistency with folklore requires
only h(2^{n/2}) ≤ n/2). No such theorem is proved; this is the sharpest
target the λ-adic line now has.

### 17.4 The wall, in final form

All results — V′ (tight), H (tight both ends), the pincer, folklore — are
mutually consistent around one uncharted corner:
    **integer solutions of the window system with N = O(n) and height
    H = 2^{Θ(n)}.**
Nothing known forbids them; nothing known constructs them. Ruling them out is
equivalent to the superlinear QUP for AND along this route. Concretely: does
the lattice slice {a ∈ Z^N : Σaᵢc_T(qᵢ) = −B(−1)^{|T|} ∀T} with
v₂(B) ≥ n/2−1, over ANY choice of N = O(n) quadratics, contain a point of
height 2^{O(n)}? The available structure for an attack: the exact rank-graded
valuations (G3), the design laws (17.2), the restriction recursion (same
vector on all subcubes — a strong self-consistency), and D6-primitivity
excluding subgroup extremals. Natural imports: 2-adic weight enumerators /
MacWilliams identities for the rank-graded column code; counting solutions
mod 2^k layer by layer against the C(n,k)-many window constraints per size.

## 18. THE DERIVATIVE CALCULUS ON DECOMPOSITIONS (2026-08-11, continuation 3):
exact second-difference formulas, derived circuits, a new conditional
exponential exclusion (Theorem F), and the critical depth–rank balance.

### 18.1 Lemma ∂ (exact second-difference formulas) [PROVED]

For Boolean q of F₂-degree ≤ 2, directions u, v, symplectic form B_q, define
    ∂_{uv}q := q + D_uq + D_vq + D_uq·D_vq   (F₂; D = F₂-derivative).
Then, as INTEGER-valued functions (Δ = integer difference):
 (B1) if B_q(u,v) = 1:  Δ_uΔ_v q       =  (−1)^{∂_{uv}q},
 (B0) if B_q(u,v) = 0:  Δ_uΔ_v q       =  −2·D_uq·D_vq·(−1)^{q},
 (P1) if B_q(u,v) = 1:  Δ_uΔ_v(−1)^q   =  −2·(−1)^{∂_{uv}q},
 (P0) if B_q(u,v) = 0:  Δ_uΔ_v(−1)^q   =  +4·D_uq·D_vq·(−1)^{q}.
*Proof.* For Booleans a−b = (a⊕b)(−1)^b; so Δ_vq(z→) = D_vq·(−1)^{q}-type
splits; case-check on (D_uq, D_vq) gives (B1)/(B0). For phases,
Δ_v(−1)^q = −2D_vq(−1)^q, and one more difference splits the same way. ∎
Verified by direct evaluation on q = z₁z₂ (n = 2), q = z₁z₂+z₂z₃ (n = 3),
q = z₁z₂+z₃z₄ (n = 4, where ∂q = z₃z₄+z₁+z₂ shows the residual form is the
COMPLEMENTARY quadratic: ∂ kills exactly the rank-2 piece on the (u,v)-plane).
The costs: a flagged step (B = 1) costs one factor 2 and reduces rank by 2;
an unflagged step (B = 0) costs 2² and attaches the indicator D_uqD_vq — which
is a RESTRICTION to a codim-≤2 affine piece: the derivative calculus and the
D6 cell recursion are the same operation seen from two sides.

### 18.2 Derived circuits [PROVED]

Differentiating Σaᵢ(−1)^{qᵢ} = 2Bδ₀ (phase-integer form) at any (u,v):
    Σ_{Bᵢ(u,v)=1} aᵢ(−1)^{∂qᵢ}  −  2Σ_{Bᵢ(u,v)=0} aᵢD_uqᵢD_vqᵢ(−1)^{qᵢ}
        = −B·(δ₀ − δ_u − δ_v + δ_{u+v}).
Every direction pair yields an exact integer identity for a 4-point signed
delta, with INHERITED coefficients, reduced-rank phases on the flagged part,
and 2-weighted restricted phases on the unflagged part. Off the 4 points this
is an exact circuit: all of Part I's circuit theory (super-criticality,
thickness) applies to every derived system simultaneously — one decomposition
spawns ~4ⁿ coupled circuits.

### 18.3 ★ Theorem F (flag-depletion exclusion) [PROVED, conditional]

Suppose there are pairs (u₁,v₁),…,(u_k,v_k) with {uⱼ,vⱼ} linearly independent
(2k vectors), such that at every step j EVERY surviving phase is flagged
(B^{(j−1)}_i(uⱼ,vⱼ) = 1), and after k steps all phases are affine. Then
iterating (P1):
    (−2)^k Σᵢaᵢ(−1)^{φᵢ} = 2B·(±4^k-point signed combination),  φᵢ affine.
Grouping by distinct affine forms: a nonzero combination of ≤ N distinct
characters supported on ≤ 4^k points; Donoho–Stark gives 2ⁿ/N ≤ 4^k:
    **N ≥ 2^{n−2k}.**
(Nonvacuity of the RHS: the 4^k points are distinct by independence and carry
coefficients ±2B/2^k ≠ 0.) Corollaries:
 (a) k = 0: character decompositions need N = 2ⁿ (known ✓ SS-surjective case).
 (b) **Single-cluster exclusion:** if all qᵢ share one quadratic part of rank
     r (arbitrary affine parts), flags are automatically common and k = r/2
     depletes: N ≥ 2^{n−r}. Pure clusters are exponentially expensive,
     unconditionally — the integral form of the Part-I cluster-branch bound,
     and it extends to UNEQUAL quadratic parts whenever a common depleting
     flag sequence exists.
 (c) Folklore evades the hypothesis exactly as it must: its terms' forms
     B_{q_S}(e₁,e₂) = [pair 1 ∈ S] are not simultaneously flagged. Theorem F
     is a genuine new conditional exponential bound COMPLEMENTARY to SS:
     SS covers syndrome-surjective systems, F covers flag-coherent low-rank
     systems; the open middle is flag-INcoherent, syndrome-deficient.

### 18.4 The critical depth–rank balance [observation, proved constraints]

Each flagged derivative buys rank−2 at 2-cost 1; Theorem V′ caps the total
2-budget at v ≈ n/2; full depletion of a rank-n form needs exactly n/2 steps.
The budget and the requirement COINCIDE exactly: the system is critically
balanced, with zero slack — a second structural explanation (after V′/H
tightness) of why the 2^{n/2} folklore construction sits precisely on every
extremal line at once. Consequence worth pursuing (next session's target, the
RANK-RIGIDITY LAW): odd-coefficient terms cannot afford ANY rank deficit —
a term of rank n − 2s reaches affine s steps early, and the surviving depth
must be spent as class-sum 2-divisibility on its character class (the §17.2
parity laws are the first shadow of this). Making the mixed-path bookkeeping
(flags + restrictions + carries) rigorous would upgrade 16.4(b) from "one
full-rank term exists" to "the whole odd layer is full-rank" — and a
rank-rigid odd layer is exactly the regime where the window design laws have
the fewest degrees of freedom. That is the sharpest concrete path to the wall
that the calculus has exposed.

## 19. UNIFORMITY SESSION (2026-08-11, continuation 4): the master coverage-cost
lemma; V′ and H extended to the full nonclassical dictionary with the SAME
constants; the rank-rigidity law corrected by counterexample.

### 19.1 ★ Master Lemma (coverage-cost) [PROVED — one lemma under everything]

Write any μ₄ quadratic phase as a product of elementary factors:
    p(z) = Π_{j∈L₁}(1 − (1−i^{a_j})z_j) · Π_{V}(1 − 2 z^V)   (|V| ≤ 2),
(depth-one linear factors: cost v_λ = 1, cover 1 variable; classical
linear/quadratic factors: cost 2, cover ≤ 2 variables — in every case
COST ≥ COVERAGE). Expanding the product and applying the window functional,
the subcube Möbius sum annihilates every expansion term whose variable set
does not CONTAIN T (computed coordinatewise: Σ_{s_t}(−1)^{1−s_t}[...] = 0
unless t is covered), leaving
    c_T(p) = Σ_{J : ∪J ⊇ T} coef_J,   v_λ(coef_J) = cost(J) ≥ |∪J| ≥ |T|.
Hence  **v_λ(c_T(p)) ≥ |T| for every μ₄ quadratic phase and every window T.**
Checks: p = i^z, T = {1}: c = i−1, v_λ = 1 = |T| ✓; p = (−1)^{z₁z₂},
T = {1,2}: c = −2, v_λ = 2 = |T| ✓ (equality at classical full rank:
v_λ = 2|T| − r). This single bound re-derives G1/G2 (classical granularity)
and is exactly the statement "reaching a window costs one λ per variable".

### 19.2 ★★ Theorems V′₄ and H₄ (full-dictionary versions, same constants) [PROVED]

Normalize a μ₄-dictionary decomposition of δ₀ over Q(i) (linear-system
argument as in §16.1; coefficients WLOG in Q(i)) to Σᵢaᵢpᵢ = 2Bδ₀ with
aᵢ ∈ Z[i], not all ≡ 0 mod λ, B ∈ Z[i]∖0.
 • **V′₄:** window T = [n] plus the Master Lemma: v_λ(2B) ≥ n, i.e.
   v_λ(B) ≥ n − 2 — the SAME n/2-order forced denominators as the classical
   case (v_λ = 2v₂ on rationals). Nonclassicality changes the isolation
   constant (n/3 vs n/2, CW-nc) but does NOT weaken the 2-adic forcing:
   the λ-adic invariant is dictionary-uniform.
 • **H₄:** window T = {j}: |c_{{j}}(pᵢ)| ≤ 2, so N·H ≥ |B|/2 ≥ 2^{n/2−O(1)}
   with H := max|aᵢ| — bounded-height nonclassical decompositions of δ are
   exponentially long, unconditionally.
Consequence: the invariant now covers the ACTUAL QUP dictionary (Hatami's
setting, the frank₃ dictionary of this programme), not a classical toy: every
sub-exponential-length decomposition of the AND-phase delta, classical or
nonclassical, must carry exponential heights AND exponential λ-denominators.
Calibration: the 2-qubit-block construction (rate 3^{1/2}) has coefficients
(1±i)/4 with v_λ = −7 at n = 2 — deeper than classical (−4), consistent with
uniform forcing.

### 19.3 Rank-rigidity law: COUNTEREXAMPLE and correction [honest negative]

The §18.4 target ("every odd-coefficient term is full-rank") is FALSE as
stated: at n = 2, δ₀ = ½(1 + (−1)^{z₁+z₂+z₁z₂}) has the CONSTANT phase
(rank 0) with odd normalized coefficient. Diagnosis: the constant is
INVISIBLE at every window T ≠ ∅ (its Gauss sums vanish: c_T(1) = 0), so the
window design laws never see it. The corrected surviving statement is the
visibility-restricted law (§17.2(ii) as stated, now understood as sharp):
    at every window, among the VISIBLE terms (nonvanishing compatible Gauss
    sum), the minimal-level set has even parity unless the level equals
    v₂(B) — and low-rank terms escape only by invisibility, which for a
    nonconstant phase fails on the windows inside its compatibility support.
So the rigidity question becomes quantitative: how much odd-coefficient,
low-rank, PARTIALLY VISIBLE mass can the design laws tolerate? The n = 2
example shows: at least constants. Whether anything between constants and
full rank survives is the sharpened open question (visibility-weighted
window counting), and it is the right next lever together with the cell
version of the Master Lemma (windows adapted to D6 cells, which are not
subcubes — genuinely new bookkeeping needed).

## 20. MINOR DEPTH AND BALL VANISHING (2026-08-11, continuation 5): three new
theorems; every first-order use of the window system provably caps at linear.

### 20.1 ★★ Theorem M (minor depth) [PROVED]

Let the decomposition be minimal (phases linearly independent, §6f), so the
window matrix C = (c_T(qᵢ)) has rank N. Then EVERY invertible N×N minor M_R
of C (any N windows R) satisfies
    v₂(det M_R) ≥ v₂(2B) ≥ ⌈n/2⌉.
*Proof.* The rows R give M_R·a = 2B·w_R; Cramer at a column j₀ with a_{j₀}
odd: a_{j₀}·det M_R = 2B·det(M_R^{j₀←w_R}), and the right determinant is an
integer. ∎
This strengthens the §16.4(c) pincer from one determinant to ALL of them:
the entire window matrix of a small decomposition is 2-adically deep at rank
N. Archimedean consequence (product formula per minor): any N windows of
sizes k₁..k_N carrying an invertible minor satisfy
    Σᵢkᵢ + (N/2)log₂N ≥ n/2 − O(N)
— invertibility is impossible using only light windows.

### 20.2 ★★ Theorem BV (ball-vanishing dependency) [PROVED]

If N(k + log₂N) < n/2 then all N-minors on windows of size ≤ k vanish, so the
light-window data has rank ≤ N−1: there is μ ∈ Q^N ∖ 0 with Σⱼμⱼc_T(qⱼ) = 0
for all |T| ≤ k. Since h(1_S) = Σ_{T⊆S}c_T(h), the function
h := Σⱼμⱼ(−1)^{qⱼ} (nonzero by minimality) VANISHES ON THE HAMMING BALL
B(0, k). Taking k = ⌊n/(2N)⌋ − ⌈log₂N⌉:
    **every minimal decomposition with N ≲ n/(4log₂N) terms forces a nonzero
    rational combination of its phases vanishing on a Hamming ball of radius
    ≈ n/(2N).**
A brand-new necessary condition: small decompositions carry ball-flat
dependencies. Contrapositive: if quadratic-phase combinations cannot vanish
on radius-ω(1) balls with few terms, then N ≳ n/log n. Connections: ball
vanishing = Reed–Muller coset weight structure; also the same shape as the
staircase annihilator systems (r(n) programme) — machinery exists on both
sides.

### 20.3 Theorem V′_cell (cells cost linearly) [PROVED — the un-restriction trick]

If the identity Σaᵢpᵢ = 2Bδ_{x₀} holds only ON A CELL V cut by κ quadrics
g₁..g_κ (the D6 primitive core), multiply by the cell indicator
1_V = 2^{−κ}Σ_{W⊆[κ]}±(−1)^{g_W}: this converts it into a FULL-CUBE identity
with N·2^κ terms and target 2^{κ+1}Bδ_{x₀}. Applying V′ there:
    v₂(B) ≥ ⌈n/2⌉ − κ − 1.
Forced depth degrades only LINEARLY in the number of cutting quadrics, while
the D6 coset lift pays |K| ≥ 2^κ in N per term — so the λ-adic forcing
composes with the deficiency normal form: syndrome-deficiency cannot evade it
unless κ ≈ n/2, at which point the lift cost is itself exponential. (Theorem
H needed no cell version: it already applies to arbitrary decompositions.)

### 20.4 The multilinear-extension identity, and an honest meta-theorem

The window system is exactly the polynomial identity Σᵢaᵢp̃ᵢ(x) = 2BΠ(1−xᵢ)
of multilinear extensions over Z — so window rows exhaust ALL linear
functionals; along the diagonal it is the noise-curve identity
Σᵢaᵢ·E[(−1)^{qᵢ(Z_t)}] = 2B(1−t)ⁿ (Bernoulli(t) inputs), whose t = ½ point
is the bias identity Σaᵢ·bias(qᵢ) = B/2^{n−1}.

META-OBSERVATION (the linear horizon). Every FIRST-ORDER use of the window
system proved today and before — single window (V′/V′₄), single row + height
(H/H₄), single Cramer (pincer), all-minors depth (M), light-window rank (BV),
flag depletion (F), derived circuits — caps at N = Θ(n/polylog) or is
conditional, each for its own structural reason (±1-determinant floor,
1/N-radius shrinkage, criticality of the depth–rank balance). This is the
window-system analogue of method-ceiling.md's low-degree ceiling for r(n):
first-order/linear-functional extraction from ONE exact identity yields
linear bounds, provably in several cases. The superlinear question is now
cleanly: extract SECOND-ORDER information — many minors' simultaneous depth
(Theorem M gives exponentially many independent congruences: exploited so
far only one at a time), or the joint solvability of the design laws across
all windows. That is a counting problem over an explicitly presented integer
system, no longer an analytic one.

### 20.5 Erratum to §20.2 (precision). Theorem BV's conclusion is that the
combination h = Σμⱼ(−1)^{qⱼ} is CONSTANT on the ball B(0,k) (the empty window
is not controlled by the light-window rank argument); h − h(0)·1 is then a
nonzero combination of ≤ N+1 dictionary phases vanishing on the ball. All
uses unaffected. Corrected in the banked note (paper/twoadic-note.tex).

## 21. THE BUDGET BARRIER AND THE PARITY-DESIGN REDIRECT (2026-08-11, cont. 6)

### 21.1 ★ The budget cap [PROVED] — why depth bookkeeping can never go superlinear

Proposition (budget cap). For a minimal decomposition whose quadratics are
F₂-linearly independent modulo constants, the ≤2-windows already carry an
invertible N×N minor (the mod-2 window matrix IS the coefficient matrix of
the q̄ᵢ, supported on |T| ≤ 2), so by Theorem M and Hadamard:
    v₂(B) ≤ v₂(det M_R) ≤ log₂|det M_R| ≤ N(1 + ½log₂N).
THE ENTIRE 2-ADIC BUDGET IS Õ(N). Consequently ANY argument of the form
"each of ≤ N objects absorbs bounded depth, total ≥ v₂(B)" is capped at
linear N — not for lack of cleverness but because the fuel itself is Õ(N).
This is the proved form of §20.4's linear horizon: valuation bookkeeping on
the single identity is structurally exhausted. (If the quadratics are
F₂-DEPENDENT, each dependency is the first floor of a congruence tower —
see 21.2 — and the system recurses; either way no superlinear from depth.)

### 21.2 Smith-form reformulation: congruence-dependency towers [PROVED]

Let s₁ | … | s_N be the elementary divisors of the window matrix C (minimal
system, rank N), and ρ_j := #{i : v₂(sᵢ) < j} (the rank over Z/2^j). Theorem
M says v₂(d_N) = Σᵢv₂(sᵢ) ≥ v₂(B), i.e.
    Σ_{j≥1}(N − ρ_j) ≥ ⌈n/2⌉ − 1:
the window matrix must be rank-deficient across 2-adic layers with TOTAL
deficiency ≥ n/2, and each unit of deficiency at layer j is a primitive
μ ∈ Z^N with Σμᵢqᵢ = γ + 2^j·G (G integer-valued, non-constant by
minimality): a CONGRUENCE-DEPENDENCY of depth j. So every small
decomposition carries a tower of congruence-dependencies among its own
quadratics of total depth ≥ n/2. Per-dependency depth costs height
(j ≤ n − 1 + log₂‖μ‖₁, by evaluating a top window), and — by 21.1 — no
counting of tower depth alone can exceed linear.

### 21.3 The parity-design laws are DEPTH-FREE — hand verification at n = 4

The §17.2(ii) parity laws consume no budget: they are mod-2 constraints at
every window, and there are ~2ⁿ of them. Hand check on the folklore system
at n = 4 (q's: 0, p₁, p₂, p₁⊕p₂ with pⱼ = z_{2j−1}+z_{2j}+z_{2j−1}z_{2j};
a = (1,1,1,1), A = B = 2, v = 1 — integer identity Σqᵢ = 2 − 2δ₀ verified
pointwise):
 • T = {1}: window values (0,1,0,1), sum 2 = B ✓; min-level achievers
   {q_{p₁}, q_{p₁⊕p₂}}, count 2, EVEN ✓ (level 0 < v: parity required).
 • T = {1,3}: window values (0,0,0,−2), sum −2 = −B ✓; single achiever at
   level 1 = v: count ODD, permitted exactly by the level-v exception ✓.
The laws hold with zero slack, through the exception clause, on the real
extremal object — as they must.

### 21.4 Structure of the laws at small windows [PROVED consequences]

At 2-windows T = {t,t′}: c_T(q) = Δ_tΔ_{t′}q ∈ {±1} iff M_q has edge
(t,t′), else ∈ {0,±2} (Lemma ∂). The mod-2 window law at every 2-window
says: Σ_{i: aᵢ odd} Mᵢ = 0 as alternating matrices — the odd layer's
symplectic forms SUM TO ZERO (the quadratic part of the layer-0
dependency). Note also that 2-window data determines an alternating matrix
completely (M_{tt′} = r_{{t,t′}}/2), so "rank-profile locking" is
equality: parity pairing at higher windows cannot be faked by distinct
forms with identical profiles.

### 21.5 THE REDIRECTED TARGET (the only route left standing)

**PARITY-DESIGN QUESTION.** Do there exist, for N = O(n) (or poly(n)):
alternating matrices M₁..M_N over F₂, affine parts, and weights
w_i = v₂(aᵢ), such that (i) the odd layer sums to zero (forms and, with
carries, all higher symmetric layers of the §16 hierarchy), and (ii) at
EVERY window T with |T| ≤ ⌈n/2⌉−1, the set of visible terms attaining the
minimal level v₂(aᵢ) + |T| − 1 − r_{T,i}/2 has EVEN cardinality?
The count of constraints is ~2ⁿ and depth-free (the budget cap does not
apply); the folklore solution satisfies them with N = 2^{n/2}; every
smaller candidate must thread all of them simultaneously. This is now the
sharpest surviving formulation of the superlinear question in this
programme: a design-theoretic extremal problem about principal-rank
patterns of alternating matrices — no valuations, no analysis, pure
combinatorics of symplectic rank profiles.

## 22. THE HEIGHT-FREE ODD-LAYER SYSTEM (2026-08-11, cont. 7): explicit 3- and
4-window laws; Pfaffian designs; heights are OUT of the level-1 system.

### 22.1 The 3-window law, exactly [PROVED + verified]

For a quadratic q write mᵢⱼ for its symplectic entries and ℓ_t := q(e_t)+q(0)
(so over F₂ with z² = z, ℓ IS the linear part; (M, ℓ) determines the phase up
to sign — distinct terms of a minimal decomposition have DISTINCT (M,ℓ)).
At a 3-window T = {j,k,l}, c_T(q) is always even, and its parity bit is
    φ_T(q) = m_{jk}ℓ_l + m_{jl}ℓ_k + m_{kl}ℓ_j + e₂(m_{jk}, m_{jl}, m_{kl}).
Verified on five hand cases (z₁z₂; z₁z₂+z₃; z₁z₂+z₁z₃; the triangle;
z₁z₃+z₂) and globally on the folklore system at n = 4, where Σφ ≡ 1 is
required (v = 1 there) and holds exactly. For n ≥ 6 (v ≥ 2):
    **LAW-3: Σ_{i∈O} φ_T(qᵢ) ≡ 0 (mod 2) for every triple T**, O = odd layer.
These are C(n,3) LINEAR constraints on aggregate moment tensors of the odd
layer (Σ Mᵢ⊗ℓᵢ and the path products of the Mᵢ).

### 22.2 The 4-window law is a PFAFFIAN design [PROVED]

At a 4-window, the finest scale is carried by terms with M|_T nondegenerate,
i.e. Pf(M|_T) = m₁₂m₃₄ + m₁₃m₂₄ + m₁₄m₂₃ = 1, whose Gauss sums never vanish
and whose parity bit is 1 regardless of ℓ (signs are invisible mod 2). For
n ≥ 8:
    **LAW-4: Σ_{i∈O} Pf(Mᵢ|_T) ≡ 0 (mod 2) for every 4-set T.**
The odd layer's forms are a Pfaffian design — THE STAIRCASE PROGRAMME'S
OBJECTS REAPPEAR: sum conditions on alternating matrices plus Pfaffian
cancellation on all principal 4-sets is exactly the shape of the r(n) family
systems (pair rigidity, Pfaffian additivity, no-4-family). Cross-transfer of
that machinery is now on the table.

### 22.3 ★ Heights are OUT: the level-1 system lives on the odd layer alone

At every k-window, the finest 2-adic scale is populated only by terms with
BOTH aᵢ odd AND maximal restricted structure; even-aᵢ terms enter one level
up. So the level-1 laws — for every T of every size within range:
    (k even)  Σ_{i∈O} [Mᵢ|_T nondegenerate] ≡ 0,
    (k odd)   Σ_{i∈O} [corank-1 structure]·(affine bit; for k = 3 it is φ_T)
              ≡ 0,
are HEIGHT-FREE: they constrain only the set {(Mᵢ, ℓᵢ) : i ∈ O}. A lower
bound on |O| from this system is a lower bound on N with no height
hypothesis — the first constraint family in the campaign for which the
unbounded-height escape is structurally unavailable.

### 22.4 First support bounds and the |O| = 4 frontier [begun]

 • |O| ≥ 1 always (normalization). |O| = 1: LAW-2 forces M = 0, LAW-1
   forces ℓ = 0: the constant phase; but then the 1-window equations make B
   odd-impossible for n ≥ 4 — excluded. |O| = 2: ΣM = 0 and Σℓ = 0 force
   the two (M,ℓ) pairs EQUAL, contradicting distinctness. So |O| ≥ 3, and
   parity of the top-window law suggests |O| even: |O| ≥ 4.
 • |O| = 4 analysis (the live frontier): pairing ansätze (M,ℓ₁),(M,ℓ₂),
   (M′,ℓ₃),(M′,ℓ₄) satisfy LAW-4 automatically and LAW-3 iff
   D := M+M′ obeys D_{jk}δ_l + D_{jl}δ_k + D_{kl}δ_j = 0 with
   δ = ℓ₁+ℓ₂ — solved exactly by symmetrized rank-≤2 perturbations
   D = u∘δ (checked: the cyclic sum cancels mod 2). BUT the odd-k laws for
   k ≥ 5 demand: for every corank-1 window of the common form, the count of
   ℓᵢ's satisfying the window's affine visibility condition is EVEN. The
   four ℓ's form a 2-flat-like configuration, and a generic affine
   subspace meets a 2-flat in an ODD number of points on many windows —
   the tension is real and explicit. Whether ANY |O| = 4 configuration
   threads every window is now a concrete finite-by-hand question; its
   answer calibrates the entire system: if small odd layers are impossible
   at rate f(n), then N ≥ f(n) UNCONDITIONALLY.

### 22.5 Status

The parity-design system has become: an explicit, height-free, purely
combinatorial constraint family on a SET of distinct pairs (M, ℓ) —
alternating matrix + vector — with ~2ⁿ constraints (one per window),
satisfied by the folklore layer at size 2^{n/2}, provably unsatisfiable at
sizes 1 and 2, and with the size-4 case reduced to a concrete
visibility-parity analysis. The staircase machinery (Pfaffian additivity,
pair rigidity, the normal form of no-4-family) is the right toolset for the
low-|O| exclusions and transfers to exactly this shape. NEXT: settle
|O| = 4 (then 6, 8, ...) by hand with the r(n) toolkit; any superpolynomial
growth of the minimal |O| is an unconditional superpolynomial bound on N.

## 23. THE |O| = 4 TEST: SETTLED, NEGATIVELY (2026-08-11, cont. 8) — the
common-M escape; precision fix to §22; honest reassessment of the route.

### 23.1 Precision fix to §22.3 (odd-window visibility bit)

The general odd-k level-1 law reads: at a corank-1 window T with radical
generator ρ = ρ_T(M), the term contributes iff |ρ| + q(ρ) = 0 over F₂,
where q(ρ) = Σ_{edges}ρ_jρ_k + ℓ·ρ INCLUDES the quadratic self-evaluation
(not just the affine pairing; my §22.4 tension analysis used the imprecise
form). Verified against the exact k = 3 formula on all three edge patterns:
single edge (ρ = e_l: bit = ℓ_l ✓), path (ρ = e_k + e_l: bit = 1 + ℓ_k +
ℓ_l ✓), triangle (ρ = 1: bit = Σℓ + 1 ✓, catching a sign error in the
radical computation en route — the triangle IS visible at ℓ = 0).

### 23.2 ★ The common-M escape [PROVED]: |O| = 4 satisfies the entire
level-1 system

Take M₁ = M₂ = M₃ = M₄ = M arbitrary, and any distinct ℓ₁, ℓ₂, ℓ₃,
ℓ₄ := ℓ₁+ℓ₂+ℓ₃ (a cluster: four phases sharing one quadratic part). Then:
 • LAW-1/2: Σℓᵢ = 0, ΣMᵢ = 4M = 0 ✓.
 • All even-k laws: Σᵢ Pf(Mᵢ|_T) = 4Pf = 0 ✓ automatically.
 • All odd-k laws: at a corank-1 window with radical ρ, the four bits are
   [c(T) + ℓᵢ·ρ = 0] with c(T) common; since Σᵢ(ℓᵢ·ρ) = (Σℓᵢ)·ρ = 0, the
   four values ℓᵢ·ρ have even weight, so the count of any fixed value is
   0, 2, or 4 — EVEN, for every window, automatically. ✓
So the height-free level-1 system ADMITS |O| = 4. The hoped-for
superpolynomial growth of the minimal odd layer is dead at level 1: the
route caps at |O| ≥ 4 (with |O| ∈ {1,2} still excluded, §22.4). The
staircase-transfer plan is moot for level 1 (the design constraints are
satisfiable by clusters, which trivialize every Pfaffian condition).

### 23.3 What survives, and the reconvergence to linear

The common-M escape is a CLUSTER, so the burden moves to the level-coupled
system: level-2 laws (mod 4, involving carry parities e₂ of the level-1
bits and the weight-1 layer) constrain the escape configuration, heights
re-entering only through the 2-adic weight filtration of the aᵢ. Assessment
(not a proof, but forced by the budget cap of §21.1): the level-coupled
hierarchy has ~v ≤ Õ(N) levels; even if every level forces a fresh
cluster-or-4-terms dichotomy, the yield is N = Ω(v) = Ω(n) — LINEAR. Every
route opened today, including the height-free design, ultimately meters the
single identity through its 2-adic budget, which is Θ(n) on the target
side. This is now understood as structural, not bad luck.

### 23.4 Honest status of the campaign (end of 2026-08-11)

Banked and tight: V′/V′₄, H/H₄, M, BV, F, D6 + cells, budget cap, the
window design laws with their exact 3-/4-window forms, and today's
closure of the level-1 design route. Every mechanism is now either
(a) proved tight at linear, or (b) proved to reduce to the standing wall:
integer window-solutions with N = O(n), H = 2^{Θ(n)} — equivalently the
level-coupled parity hierarchy at unbounded weight depth. No known
mathematics crosses that wall today; the campaign's contribution is that
the wall is now exactly localized, with tight structures on every
approach to it, and a publishable note of intermediate theorems. The
sane continuations: (i) an independent verification pass over §§15–23;
(ii) the thick-subgroup/deficiency branch (Part III) with the new 2-adic
tools; (iii) small-n calibration (N_min at n = 5) to test whether the
wall is even tight at accessible sizes; (iv) rest the problem and let the
new formulations breathe.

## 24. ★★★ THE SQUARING DICHOTOMY (2026-08-11, cont. 9): second-order at last.
δ₀² = δ₀ turns every decomposition into an idempotency-or-circuit dichotomy;
the idempotent branch is solved SHARPLY via the Veronese variety.

### 24.1 Setup: the convolution square [exact]

Classical case. Let V := {polynomials of deg ≤ 2, zero constant term},
dim V = D = n + C(n,2); phases φ_q := (−1)^q multiply EXACTLY:
φ_qφ_{q'} = φ_{q+q'} (signs absorbed into coefficients, so a: V → Z is the
signed integer coefficient function, supp a = A, |A| = N, and
f := Σ_v a(v)φ_v = 2Bδ₀). Since δ₀² = δ₀: f² = 2B·f, and expanding,
    Σ_u (a★a)(u)·φ_u = 2B Σ_u a(u)·φ_u   (★ = convolution on the group V).
Define c := a★a − 2B·a : V → Z, supported on (A+A) ∪ A (≤ N(N+3)/2 points).
Then Σ_u c(u)φ_u = 0 identically on F₂ⁿ.

### 24.2 ★★★ Theorem SQ (squaring dichotomy) [PROVED]

Every exact classical decomposition satisfies exactly one of:
 (i) IDEMPOTENT BRANCH: c ≡ 0, i.e. a★a = 2B·a exactly on V. Then
     e := a/2B satisfies e★e = e, so ê(ξ) ∈ {0,1} for every ξ ∈ V̂:
     ê = 1_Ξ for a set Ξ ⊆ V̂, and the evaluation computation
         Σ_{q∈V}(−1)^{⟨ξ,q⟩ + q(z)} = |V|·[ξ = ev_z]
     (both exponents are linear in q) gives f = 2B·[ev_z ∈ Ξ]. Hence
     f = 2Bδ₀ ⟺ **Ξ meets the evaluation (Veronese) variety
     {ev_z : z ∈ F₂ⁿ} ⊆ V̂ exactly in ev₀ = 0.**
 (ii) CIRCUIT BRANCH: c ≠ 0 is a nonzero exact integer circuit among
     quadratic phases, supported INSIDE THE PRODUCT CLOUD A+A of the
     decomposition itself, with coefficients determined by a.

### 24.3 ★★★ The idempotent branch is solved at the sharp exponent [PROVED
for subgroup spectra; general case reduced to sparse-Boolean structure]

Subgroup case: Ξ = W a subgroup avoiding the punctured Veronese. Writing
W = {ξ : ⟨ξ, g_i⟩ = 0, i ≤ c} for quadratics g₁..g_c, the avoidance
condition W ∩ {ev_z : z ≠ 0} = ∅ says exactly: no z ≠ 0 has g₁(z) = … =
g_c(z) = 0 — **the g_i ISOLATE 0**. By Chevalley–Warning c ≥ n/2, and then
    N = |supp 1̂_W| = |W^⊥| = |⟨g₁..g_c⟩| = 2^c ≥ 2^{⌈n/2⌉},
with equality achieved: the pairing quadratics g_j = z_{2j−1}+z_{2j}+
z_{2j−1}z_{2j} isolate 0 with c = ⌈n/2⌉, and the resulting idempotent IS
the folklore construction (support = the subspace they span, constant
|coefficients| — exactly its known structure). So in the idempotent branch
with subgroup spectrum, **Hatami's bound N ≥ 2^{⌈n/2⌉} holds SHARPLY, and
the extremal object is forced to be the folklore construction's shape:
minimum isolating systems ↔ maximal Veronese-avoiding subgroups.**
General Ξ: 1_Ξ is a BOOLEAN function on V̂ with Fourier sparsity N; the
structure theory of Fourier-sparse Boolean functions (Sanyal-type /
sparsity ⟹ coset-structure results) is the one external input needed to
force the general case to the subgroup case — next session's target, with
citeable literature.

### 24.4 The circuit branch: first structure [PROVED]

 (a) Mod 2: 2Ba ≡ 0 and (a★a) ≡ (a mod 2)★(a mod 2), so
     **c ≡ 1_O ★ 1_O (mod 2)** — the circuit's odd part is the
     representation-parity function of the ODD LAYER's sumset. The §23
     common-M escape has O+O affine: its circuit is odd-supported on
     characters, which are linearly independent — the escape must pay
     with even-layer/deeper structure to build c at all.
 (b) Super-criticality (§6l.1) applied to c: the participants lie in
     A+A (≤ N² elements), so some two participants are within twisted
     rank 4log₂N — re-deriving thickness (Theorem T) from the square,
     and now with the circuit's coefficients pinned to a.
 (c) Consequence of the dichotomy: **beating 2^{⌈n/2⌉} REQUIRES the
     decomposition's own product cloud to carry a nonzero exact circuit
     with prescribed coefficients a★a − 2Ba.** Hatami's conjecture is
     equivalent (given 24.3's general case) to: no small product cloud
     carries its own circuit. The wall is no longer a free integer
     system: it is self-referential — the obstruction must be built
     from the solution's own sumset.

### 24.5 Why this is different from everything before it

Every prior mechanism (Parts VI–§23) probed the identity with LINEAR
functionals and was capped by the 2-adic budget. Theorem SQ uses the
identity's MULTIPLICATIVE self-consistency (δ² = δ) — second-order,
budget-free, and it splits the problem into a branch solved at the sharp
exponent and a branch that is a single new object (self-supported
circuits). The barrier theorems of §§20–21 do not apply to it. NEXT:
(1) close the general idempotent branch via sparse-Boolean structure;
(2) attack self-supported circuits with the circuit theory of Part I
(double covering, ball factorization, constructible super-criticality)
plus the 2-adic pinning of c; (3) the μ₄ version (signs/torsor
bookkeeping: φφ' = ±φ'' — the sign character is itself Veronese-linear).

## 25. BRANCH (i) CLOSED AT QUADRATIC; THE CIRCUIT BRANCH DEMYSTIFIED
(2026-08-11, cont. 10): Sanyal on the idempotent branch; the Veronese
interpolation reformulation; the (SANYAL-V) reduction.

### 25.1 ★★★ Theorem SQ-i (general idempotent branch: SUPERLINEAR) [PROVED]

In branch (i), 1_Ξ: V̂ → {0,1} is a Boolean function with Fourier support
A ∪ {0} (sparsity ≤ N+1). Two facts collide:
 (a) SANYAL'S THEOREM (the program's founding citation): a Boolean function
     of Fourier sparsity s has Fourier DIMENSION dim span(supp) ≤
     O(√s·log s).
 (b) ISOLATION: span(A) must isolate 0 — if some z₀ ≠ 0 had q(z₀) = 0 for
     all q ∈ A then f(z₀) = Σaᵢ = f(0) = 2B ≠ 0, contradiction — so by
     Chevalley–Warning dim span(A) ≥ ⌈n/2⌉.
Together: n/2 ≤ C√(N+1)·log(N+1), i.e.
    **N ≥ Ω(n² / log² n)  in the idempotent branch, unconditionally.**
(The subgroup-spectrum sub-case remains sharply exponential, §24.3; the
general Boolean case is at least quadratic — matching both the §9.1
prediction that the independent branch caps at Ω̃(n²) and the shape of the
Mehraban–Tahmasbi χ bound.)

### 25.2 The Veronese interpolation reformulation [PROVED, exact]

For any function G on V̂: Ĝ evaluated... conversely, since
(−1)^{q_u(z)} = (−1)^{⟨ev_z, u⟩}, a combination Σ_u a(u)φ_u equals the
Fourier evaluation â(ev_z) on the Veronese. Hence, EXACTLY:
    **frank_cl(δ₀) = min{ Fourier sparsity of F: V̂ → C such that
                          F|_Veronese = 2B·δ₀-normalised }**
— the whole problem is SPARSE INTERPOLATION ON THE VERONESE VARIETY: extend
δ₀ from the 2ⁿ Veronese points to all of V̂ ≅ F₂^D with minimal spectrum.
Under this reformulation:
 • Branch (i) = Boolean-valued extensions (F/2B ∈ {0,1} everywhere): closed
   at Ω̃(n²) by 25.1, at 2^{n/2} sharp for subgroup spectra.
 • Branch (ii) demystified: ĉ = â² − 2Bâ vanishes on the Veronese
   AUTOMATICALLY (it is the original identity restated), so the circuit
   branch is simply: F is {0,1}-valued ON the variety but NON-Boolean
   somewhere off it. The circuit is not an exotic object — it is the
   default; its entire content is the failure of Boolean-ness off-variety.

### 25.3 ★ The (SANYAL-V) reduction [PROVED reduction; question named]

**(SANYAL-V).** If F: V̂ → C has Fourier sparsity s and F is {0,1}-valued
on the Veronese variety (a 2ⁿ-point degree-2 structured subset), must
dim span(supp F̂) ≤ Õ(√s) — or any bound o(s)?
**Reduction theorem: (SANYAL-V) with bound d(s) implies
frank_cl(δ₀) ≥ d^{-1}(n/2) unconditionally** — e.g. d(s) = Õ(√s) gives the
full Ω̃(n²), superlinear, closing the program's stated goal at the
quadratic level for the AND-delta. The isolation step (25.1b) needs no
Boolean-ness and survives as-is. Honest assessment: Sanyal's proof uses
Boolean-ness under all coset restrictions; the Veronese meets cosets
thinly, so partial-Sanyal is genuinely new Fourier analysis — but it is a
single, clean, well-posed question, and EVERYTHING else is now proved
around it. Calibration sanity: folklore has full Boolean spectrum (deep in
branch (i)); no known construction is non-Boolean off-variety with small
sparsity; a (SANYAL-V) counterexample would itself be the first candidate
ever for beating the folklore shape.

### 25.4 Status after the squaring campaign

    N ≥ Ω̃(n²)  for every Boolean-spectrum (idempotent) decomposition;
    N ≥ 2^{⌈n/2⌉} sharp for subgroup-spectrum decompositions;
    the general case is superlinear iff (SANYAL-V)-type dimension
    collapse holds for variety-Boolean sparse functions.
The program's goal (superlinear for the QUP/AND) is now one named
Fourier-analytic question away, with the reduction fully proved and both
flanks (subgroup, Boolean) closed at or above the target.

## 26. DISCLOSURE, THE RANK-PROFILE INEQUALITY, AND THE NEW SHAPE OF BRANCH (ii)
(2026-08-12)

### 26.1 Disclosure: Theorem SQ's overlap with the autocorrelation reduction

Checked against Part II: Theorem SQ is the §7.12 autocorrelation reduction
SPECIALIZED to the real target δ₀ (f² = 2Bf is |f|²-flatness for a real
two-valued f), and SQ-i's mechanism is Cor 7.12.1's. What is genuinely new
in §§24–25: (a) the δ-specialization needs only PLAIN F₂ Sanyal — the
S₄/complex-Sanyal caveats (§7.14, F5) vanish, so the branch-(i) bound is
unconditional-within-branch rather than (H1)-conditional; (b) the branch
condition c ≡ 0 is checkable and exactly complementary (c ≠ 0 IS the
dependent branch λ ≠ 0 of Part II, with the NEW pinning supp c ⊆ A+A,
c ≡ 1_O★1_O mod 2); (c) the Veronese geometry and the sharp subgroup
analysis (isolating systems ↔ avoiding subgroups; folklore forced) are new.
The campaign has, honestly, come around the great circle to Part II's open
dependent branch — but with new weapons. One of them, found today, changes
that branch's economics:

### 26.2 ★★ Theorem R (rank-profile / character-covering inequality) [PROVED]

A classical quadratic phase of symplectic rank ρ has character-support of
size 2^ρ (Gauss expansion on the row space). δ₀ has FULL character support
(δ̂₀ ≡ 2^{−n} ≠ 0). A decomposition must cover every character:
    **Σ_{i=1}^{N} 2^{ρ_i} ≥ 2ⁿ.**
Elementary, unconditional, and target-generic: it holds for ANY target with
full Fourier support — including e(P_T), hence for frank₃ of the magic
phase (μ₄ version via twisted-rank supports). Folklore satisfies it with
slack (Σ = 5^{n/2}). Corollaries:
 (a) **Low-rank decompositions are exponentially impossible:** all ranks
     ≤ ρ₀ ⟹ N ≥ 2^{n−ρ₀}.
 (b) **Theorem F's cluster corollary strengthened for free:** if all
     phases share a quadratic part q₀ (any rank!), conjugating by
     (−1)^{q₀} fixes δ₀ pointwise (δ₀·(−1)^{q₀} = ±δ₀) and re-centers the
     cluster at rank 0: N ≥ 2ⁿ — not 2^{n−r}. More generally A ⊆ ball(q₀,R)
     in the rank metric ⟹ N ≥ 2^{n−2R}: **the cluster branch at radius R
     is dead below 2^{n−2R}; at the thickness scale R = O(log N) this
     forces N ≥ 2^{n−O(log N)}, i.e. clusters are exponentially dead.**
 (c) The rank profile of any small decomposition must be top-heavy:
     ≥ 2^{n−1} of the covering mass sits on terms of rank ≥ n − 1 − log₂N.

### 26.3 The new shape of branch (ii) [assessment, with the derivation]

Branch (ii): the circuit c ≠ 0, supp c ⊆ A+A, and the dependency-thickness
lemma (§6k.1) forces a rank-metric cluster at some scale ≤ 4log₂N inside
the product cloud. Part I's extraction machinery (§6d–§6l) converts
product-cloud thickness into A-structure, and its terminal difficulty was
always the CLUSTER/ANNULUS LEAF — the configuration the iteration bottoms
out on. Theorem R(b) kills that leaf EXPONENTIALLY for the δ-target: any
cluster the extraction isolates dies at rate 2^{n−2R}. What remains open is
not the leaf but the EXTRACTION BOOKKEEPING: threading §6d's B″-rem
five-way trichotomy and §6k's cascade from "thick spot in A+A" to "cluster
in (a positive-weight part of) A" with controlled losses. This was exactly
the §6l/§6m residual question — but the game is now easier: the cascade no
longer needs to terminate in a *bounded* number of steps against a hard
leaf; ANY arrival at a cluster of radius O(log N) ends the game
exponentially. NEXT (the concrete lemma to attempt): a δ-specific
extraction — use that c's coefficients are PINNED (c = a★a − 2Ba) to run
the §6d trichotomy on the circuit directly, aiming for "either A contains
a positive-fraction radius-O(log N) cluster (dead by R) or N ≥ Ω̃(n²)
(matching branch (i))".

## 27. THE EXTRACTION ATTEMPT (2026-08-12, cont.): a gap in §26.3 found and
fixed; the exact peeling identity (remainder renormalization with zero
error); partial extraction; the two lemmas that remain.

### 27.1 Correction to §26.3 [gap found by own attack]

The claim "positive-fraction cluster ⟹ dead by Theorem R" is WRONG as
stated. Theorem R kills clusters that carry the COVERING DUTY (all of A, or
the terms responsible for the 2ⁿ character coverage). A positive-fraction
cluster can coexist with a high-rank remainder that covers: peeling
f = f_clu + f_rest leaves f_rest decomposing a MODIFIED target
2Bδ₀ − f_clu, and nothing yet bounds the rest. The extraction target lemma
must be run as a PEELING RECURSION with target corrections — exactly the
remainder-renormalization problem §6c flagged as the load-bearing design
point. Today's find: in the squaring frame that renormalization is EXACT:

### 27.2 ★★ Theorem P (the peeling identity) [PROVED — zero error terms]

Let h be any function (the peeled cluster part), f_rest := 2Bδ₀ − h, and
λ := 2B − 2h(0). Then
    **f_rest² − λ·f_rest = h·(h + λ).**
*Proof.* (2Bδ−h)² = (4B² − 4Bh(0))δ + h² using δ² = δ, δh = h(0)δ; subtract
λ(2Bδ − h) and the δ-coefficient cancels identically by the choice of λ. ∎
So the remainder satisfies a PERTURBED idempotency whose defect h(h+λ) has
character sparsity ≤ S_h² + S_h, with S_h ≤ |clu|·2^{2R} for a radius-R
cluster (Gauss expansion after conjugation). Peeling a log-radius cluster
costs a defect of sparsity 2^{O(log² N)} — exponentially small compared to
the 2ⁿ Veronese. In the convolution frame: a★a − λa equals a defect of
controlled support plus a circuit; the §6d five-way trichotomy now has an
exact, error-free algebraic skeleton. This is the identity the 2026-08-01
programme wanted ("B″-rem ... do FIRST") and could not have in the
approximate setting.

### 27.3 Partial extraction [PROVED, one regime]

In the top-scale-thick regime of branch (ii) (the dependency mass of the
circuit sitting at scale R = O(log N): ~N² pairs (v,w) with all sums in a
rank-R ball around u*), fixing a partner w of maximal pair-degree d ≥
(#pairs)/N ≈ N and subtracting pairs (v₁,w), (v₂,w) gives
rank(v₁ − v₂) ≤ 2R: **a cluster of size ~N at radius O(log N) inside A
itself.** This is the first rigorous "thick product cloud ⟹ cluster in A"
step; other spread regimes need the full trichotomy iteration.

### 27.4 Self-duality [PROVED, structural]

Fourier transform maps the problem to itself: the dual of a quadratic
phase is a coset-supported quadratic phase and vice versa (Gauss), δ₀ ↔
constant, so frank_cl(δ₀) equals the minimal signed quadratic-coset-atom
tiling of the constant function. Any future asymmetric tool can be applied
on either side.

### 27.5 The honest remaining architecture

The extraction lemma ("cluster or Ω̃(n²)") reduces, via Theorem P and
27.3, to TWO named lemmas:
 (L1) PERTURBED (SANYAL-V): a function of Fourier sparsity s on V̂ that is
      {0,λ}-valued on all but 2^{O(log²s)} points of the Veronese has
      Fourier dimension Õ(√s) (or any o(s)). [The terminal state of the
      peeling recursion: branch (i) with defect exceptions.]
 (L2) SPREAD EXTRACTION: in the non-top-scale regimes of branch (ii), the
      §6d/§6k trichotomy iteration reaches either a peelable cluster or
      Ω̃(n²) directly, with the defect budget of Theorem P respected.
Both are well-posed; neither is proved; nothing else is missing. Every
other component of the superlinear claim for the AND-delta is now a
theorem in this file: branch (i) at Ω̃(n²) (SQ-i), subgroup case sharp
(SQ), total clusters exponentially dead (R), peeling exact (P), one
extraction regime done (27.3).

## 28. THE (L1) ATTACK (2026-08-12, cont. 2): the formulation error owned;
the certificate-lemma identity of the gap; ★ the local generation theorem
for circuits — a new attack surface with exactly n²/2 generators.

### 28.1 (L1) as stated in §27.5 is wrong-shaped [owned]

Two errors of formulation. (a) Peeling INFLATES the count: characters are
rank-0 dictionary elements, so replacing a cluster by its Gauss expansion
is a re-expansion inside the same dictionary — N increases by the factor
2^{O(R)}, and with R = Θ(log N) the defect budget 2^{O(log²N)} eats any
poly(n) bound. (b) The defect h(h+λ) is small in CHARACTER sparsity, not
in pointwise support: the terminal state is not "Boolean on the Veronese
minus few exceptions". Correcting both: the statement actually needed is
(SANYAL-V) with NO exceptions — F of sparsity s, exactly {0,λ}-valued on
the whole Veronese, must have dimension collapse. But that is precisely:
any two-valued function with an N-term quadratic-phase decomposition has
dim span ≤ Õ(√N) — **the certificate lemma at degree 2, the programme's
original crux**, exactly as the §7.9 calibration predicted (it is
equivalent-hardness to the super-linear QUP; there was never going to be
a shortcut around it). The squaring dichotomy's true contribution stands
unchanged: the c ≡ 0 case of the certificate lemma is PROVED (honest
Sanyal on V̂), for every two-valued target, not just δ.

### 28.2 ★★ Theorem I-GEN (local generation of all circuits) [PROVED]

Let I := ker(eval: Q[V] → functions on F₂ⁿ) — the ideal of ALL circuits
among classical quadratic phases (an ideal: eval is an algebra map, since
phases multiply exactly). Writing X_i := (−1)^{z_i}, X_{ij} := (−1)^{z_iz_j},
the pointwise identity
    2(−1)^{z_iz_j} = 1 + X_i + X_j − X_iX_j
(checked on all four points) says the five-term local element
    g_{ij} := 2x_{ij} − 1 − x_i − x_j + x_ix_j ∈ Q[V]
is a circuit. A character ξ of Q[V] assigns ±1 freely to the generators;
ξ kills all g_{ij} iff X_{ij} is DETERMINED as (−1)^{z_iz_j} with
z_i := (1−X_i)/2 — i.e. iff ξ = ev_z. So the common zero set of
{g_{ij}}_{i<j} is EXACTLY the Veronese, and since Q[V] ≅ Q^{2^{|V|}} is
semisimple (ideals ↔ character subsets, and any elements cutting out a
character set generate its vanishing ideal):
    **I = ( g_{ij} : 1 ≤ i < j ≤ n ) — every circuit among quadratic
    phases, of any size and complexity, is a group-algebra combination of
    the C(n,2) local five-term circuits.**
The syzygies of the entire dictionary are locally generated, with exactly
n(n−1)/2 generators — the first finite presentation of the circuit ideal
in this programme, and (suggestively) the generator count is the very
quantity Ω(n²) the goal demands.

### 28.3 The new attack surface: syzygy complexity [programme]

Branch (ii)'s circuit now has a certificate: c = a★a − 2B·a =
Σ_{i<j} m_{ij} ★ g_{ij} for multipliers m_{ij} ∈ Q[V]. Crisp questions:
 (Q1) ACTIVATION COUNT: must Ω(n²) of the g_{ij} appear (m_{ij} ≠ 0) for
      the δ-target? (δ₀ is full-dimensional: no coordinate is spared —
      plausible via a specialization argument: setting z_j = 0 kills all
      g_{ij} involving j and must collapse the certificate consistently
      with the restriction laws of §17.2.)
 (Q2) ACTIVATION vs N: does each activated generator force a distinct
      "witness" inside A+A (supp c ⊆ A+A pins the certificate's reach)?
      An affirmative pair (Q1)+(Q2) is a route N² ≳ n² … i.e. N ≥ Ω(n) —
      LINEAR again unless witnesses multiply; honest note: the naive
      count caps at linear (supp c ≤ N² vs n² activations gives nothing);
      the leverage must come from the multipliers' SUPPORT geometry.
 (Q3) NULLSTELLENSATZ DEGREE: minimal total support of certificates for
      the specific c of a small decomposition — the 2-adic tools (V′, M)
      apply to the certificate equation itself.
Status: I-GEN is proved and new; the counting questions are open; no
overclaim — the certificate lemma remains the crux, now with a finite
presentation of its obstruction ideal to work against.

## 29. THE FINE STRUCTURE OF THE CIRCUIT IDEAL (2026-08-12, cont. 3):
minimum circuit weight is 4, not 5; complete classification; the minimal
circuits do NOT generate — the five-term generators are essential.

### 29.1 ★ Theorem W4 (minimum weight and classification) [PROVED]

(a) No 2- or 3-element set of distinct classical quadratic phases is
linearly dependent (flip argument: a nonconstant combination changes at a
point where one exponent flips and the others do not; the excluded cases
force equality or a constant offset, impossible for zero-constant-term
representatives).
(b) There ARE 4-term circuits, and my implicit §28 assumption (minimum
weight 5) was wrong. Classification: all weight-4 circuits are translates
and scalings of
    1 − (−1)^{r} − (−1)^{r'} + (−1)^{r+r'} = 0   whenever  r·r' ≡ 0
(pointwise disjoint supports as Boolean functions). Verified example:
r = z₁z₂, r' = z₁ + z₁z₂ (product ≡ 0):
    1 + (−1)^{z₁} − (−1)^{z₁z₂} − (−1)^{z₁+z₁z₂} = 0,
checked at all four points. Derivation of the classification: the flip
argument forces each exponent to be a pointwise Boolean function of the
other two; image-size analysis (|T| = 2 impossible by distinctness and
zero constant terms) leaves exactly the XOR-of-disjoint-pair pattern with
coefficient signs (1,−1,−1,1).
(c) Byproduct: a THREE-term expression for pure product phases,
(−1)^{z₁z₂} = 1 + (−1)^{z₁} − (−1)^{z₁+z₁z₂} — the dictionary has more
local redundancy than the five-term g's suggested.

### 29.2 ★ Theorem NG (the minimal circuits do not generate) [PROVED]

The weight-4 circuits do NOT generate the ideal I. A character ξ of Q[V]
satisfies a 4-relation 1 − ξ(r) − ξ(r') + ξ(rr'-sum) = 0 by forcing
ξ(r+r') = ξ(r)ξ(r')… EXCEPT at the corner ξ(r) = ξ(r') = −1, where the
relation forbids nothing beyond consistency (0 = 0). Concretely: fix i,j
and take ξ with ξ(x_i) = ξ(x_j) = −1 but ξ(x_{ij}) = +1 (off-Veronese);
every 4-circuit constraining x_{ij} does so through a disjoint-support
pair that is "off" at this corner — and no nonzero quadratic with zero
constant term vanishes on the whole set {z_i ∨ z_j = 1} (its ideal needs
(1+z_i)(1+z_j), constant term 1), so no 4-circuit forces the corner. Hence
the 4-circuit variety strictly contains the Veronese, and
    I ⊋ (weight-4 circuits):  **the five-term generators g_{ij} of
    Theorem I-GEN are essential — the ideal is generated at weight 5,
    not at its minimum distance 4.**
A rare shape: an ideal whose minimum-weight elements are not generators.
The essential content of the g_{ij} is exactly the (−1,−1) corner — the
statement "z_i = z_j = 1 forces the product phase negative" — which is
the multiplicative heart of AND. This localizes WHERE the hardness of
the delta problem sits inside the syzygy structure: any certificate for
a branch-(ii) circuit must engage the corner constraints, not just the
XOR-type redundancies.

### 29.3 Status

New fine structure, hand-verified throughout; no N-bound advance today.
The syzygy surface now has: generators (I-GEN, weight 5, essential),
minimum distance (4, classified), and the hardness localized at the AND
corners. Next concrete steps: (Q1') does the corner-engagement count of a
certificate lower-bound anything? (Q2') is I generated by the g_{ij}
TOGETHER with 4-circuits in fewer than C(n,2) essential generators (a
minimal generating set = the right notion of "activation dimension")?

## 30. ENGAGEMENT MADE COMPUTABLE; THE ZERO-ONE LAW (2026-08-12, cont. 4)

### 30.1 ★★ Theorem ENG (engagement criterion) [PROVED]

The generator x_{ij} appears in exactly one generator g_{kl} (namely
kl = ij: the elements {x_kl, 1, x_k, x_l, x_kx_l} never contain x_{ij}
otherwise, V being free on its generators). Hence dropping g_{ij} frees
exactly the x_{ij}-coordinate, and the variety of I_{−(ij)} is the
Veronese PLUS its ij-flip {ev_z^{(ij)}: flip the x_{ij}-value}. By
semisimplicity: (i,j) is needed in EVERY certificate of c = a★a − 2Ba
    ⟺ ĉ does not vanish on the ij-flipped Veronese
    ⟺ ∃z: T_{ij}(z) ∉ {0, 2B},   where T_{ij} := f − 2f_{ij}
and f_{ij} := Σ_{q ∋ edge ij} a_q(−1)^q is the EDGE PART of the
decomposition. Equivalently: (i,j) is NON-engaged iff the edge part is a
B-quantized indicator: f_{ij} = −B·1_{S_{ij}} off 0 (values {0,−B};
{0,B} at 0). Engagement is now computable from the decomposition itself,
not certificate-relative. Verification on folklore (n = 4, a = 1, B = 2):
f_{edge 1} = (−1)^{p₁}(1 + (−1)^{p₂}) takes values −2 = −B off 0 and
+2 = +B only at 0: NON-engaged ✓ — as it must be, folklore being branch
(i) with c ≡ 0 and zero engagement.

### 30.2 The twist lattice [PROVED, structural]

Iterating edge flips over all F ⊆ E(K_n) reaches ALL characters whose
linear coordinates are point evaluations — i.e. the ENTIRE character
group. Hence: branch (i) ⟺ every iterated edge-twist of the
decomposition is {0,2B}-valued ⟺ â Boolean on all characters; engagement
depth (minimal flips to a failure) stratifies branch (ii).

### 30.3 ★★★ Theorem Φ (the zero-one law / failure abundance) [PROVED]

Let Φ := {ξ : â(ξ) ∉ {0, 2B}} (the failure set; Φ ∩ Veronese = ∅ always).
Then ĉ(ξ) = â(ξ)(â(ξ) − 2B) vanishes EXACTLY off Φ, so supp ĉ = Φ; and
the inverse transform of ĉ is c, supported on ≤ N(N+1)/2 + N points.
Donoho–Stark on the character group (order 2^D, D = n + C(n,2)):
    **branch (ii) ⟹ |Φ| ≥ 2^D / N².**
Combined with branch (i): THERE IS NO MIDDLE GROUND —
    either â is {0,2B}-valued on ALL 2^D characters (and then
    N ≥ Ω̃(n²), Theorem SQ-i),
    or â fails Boolean-ness on at least a 1/N² FRACTION of the entire
    character space, while remaining perfectly Boolean on the
    2ⁿ-point Veronese island (a 2^{n−D}-measure subset).
Every small decomposition is thus a sparse-spectrum function that is
Boolean on a vanishingly small special variety and non-Boolean almost
everywhere else. This is the sharpest form the crux has taken: the
certificate lemma's remaining case is not "slightly non-Boolean" — it is
maximally non-Boolean, pinned to Boolean-ness exactly on the Veronese.

### 30.4 Status

ENG and Φ are new and hand-verified; no N-bound moved. What Φ changes:
any future argument may now ASSUME failure abundance — density ≥ 1/N²
of witnesses ĉ ≠ 0 — e.g. for averaging/second-moment arguments over
twist positions, which were previously blocked by "the failure could be
a single point". Next: second moments of ĉ over the twist lattice
(Parseval gives Σ_ξ|ĉ|² = 2^D Σ_u c(u)² — the failure MASS is pinned to
the coefficients; combining with per-edge structure of 30.1 may bound
engagement counts from below).

## 31. THE SECOND-MOMENT RUN (2026-08-12, cont. 5): certificates are canonical
on fibers; the integrality gap; the first quantitative bound on the canonical
circuit; the I-adic depth invariant.

### 31.1 ★★ Theorem CERT-FIBER (canonical certificates) [PROVED]

On the ij-flip fiber {ev_z^{(ij)}}, every generator transform ĝ_kl with
kl ≠ ij VANISHES (the flip preserves kl-correctness), while
ĝ_ij(ev_z^{(ij)}) = −4(−1)^{z_iz_j} ≠ 0 (direct evaluation using the
five-term identity). Hence for ANY certificate c = Σ m_kl ★ g_kl:
    ĉ(ev_z^{(ij)}) = m̂_ij(ev_z^{(ij)}) · (−4)(−1)^{z_iz_j},
so the multiplier transforms are DETERMINED on their own fibers:
    m̂_ij|_fiber = ∓¼·T_ij(T_ij − 2B)·(−1)^{z_iz_j},   T_ij = f − 2f_ij.
Certificates are canonical on the depth-1 layer; all syzygy freedom lives
off-fiber. (Integrality check: T even ⟹ T(T−2B) ≡ 0 mod 4 ✓.)

### 31.2 ★ The integrality gap and the circuit mass bound [PROVED]

â(ξ) ∈ Z for every character (a is integral), so on the failure set Φ:
ĉ = â(â − 2B) with â ∉ {0,2B} integer, giving |ĉ(ξ)| ≥ 2B − 1 — failures
are never faint. Combining with Theorem Φ (|Φ| ≥ 2^D/K, K := |supp c| ≤
N(N+3)/2) and Parseval (Σ_ξ ĉ² = 2^D‖c‖₂²):
    **‖c‖₂ ≥ (2B−1)/N   and   max_u |c(u)| ≥ (2B−1)/N².**
The canonical circuit of any branch-(ii) decomposition carries coefficient
mass at least 2^{n/2}/N — the first quantitative lower bound on the
obstruction object itself. (Branch (i) trivially consistent: c = 0 and the
bound's hypothesis is empty.)

### 31.3 The fiber-average identity and layer masses [computed; first order
is Parseval-trivial]

Averaging over twists at fixed z: E_F[T_F(z)] = f₀(z) (affine part),
E_F[T_F(z)²] = Σ_M |f_M(z)|² (exact-form cluster masses), and the layer
Parseval Σ_{z,M}|f_M(z)|² = 2ⁿΣ_q a_q² is an identity — the first-order
moments over the lattice carry no tension by themselves. The leverage is
NOT in raw moments; it is in the grading:

### 31.4 ★ The I-adic depth invariant [new structure, PROVED basics]

Products g_ij★g_kl vanish on the entire depth-1 layer, so I² lies inside
the ideal of (Veronese ∪ all single flips): the filtration I ⊇ I² ⊇ …
grades branch (ii) by the I-ADIC ORDER k* of the canonical circuit:
k* = 1 ⟺ some pair is engaged (failure at depth 1, CERT-FIBER pins the
certificate); k* ≥ 2 ⟺ all single twists two-valued but some deeper twist
fails — "deep hiding". k*(decomposition) is a canonical new invariant.
OPEN and load-bearing: is deep hiding possible at all (∃ decompositions
with k* ≥ 2), and is k* bounded? If failures must surface at depth 1,
engagement counting becomes available; if not, the depth-k fibers see the
degree-k multiplier products (CERT-FIBER generalizes layer by layer) and
the counting must run up the filtration.

### 31.5 Honest status

No N-bound moved. New today: canonical certificates on fibers, the
integrality gap, the circuit mass bound ‖c‖₂ ≥ (2B−1)/N, and the I-adic
depth stratification with its open bounded-depth question. The
second-moment landscape is now mapped: first-order lattice moments are
identities; the information sits in the I-adic grading and in WHERE the
failure mass lives — which the mass bound now says is substantial.

## 32. DEEP HIDING SETTLED — AGAINST US (2026-08-12, cont. 6): erratum to the
I-adic framing; deep hiding exists at every depth; the engagement route is
closed; where the siege honestly stands.

### 32.1 Erratum to §31.4 (the I-adic language was wrong)

In the semisimple algebra Q[V] ≅ Q^{2^D} every ideal is idempotent: I² = I
(single-point indicators off the variety are their own squares). The
"I-adic order" does not exist; what §31.4 correctly identified is the
VARIETY FILTRATION J_k := ideal of (Veronese ∪ depth-≤k flip layers).
CERT-FIBER is unaffected (its proof never used I-adic structure), and
depth ≥ 2 is correctly characterized as: every certificate's multipliers
satisfy χ_ij·m_ij ∈ I (twisted-circuit multipliers), equivalently
c ∈ J₁. My statement "products g★g vanish on depth 1, hence I² ⊆ deep"
was about generator products, not the ideal I².

### 32.2 ★★ Theorem DH (deep hiding exists at every depth) [PROVED]

Let a₀ be any decomposition (e.g. folklore) and w ∈ J_k ∖ 0 any nonzero
integer element of the depth-k ideal (these exist in abundance: J_k
constrains ≤ n^{2k}·2ⁿ of the 2^D characters). Then a := a₀ + t·w (generic
integer scaling t) is again a decomposition of 2Bδ₀, and its canonical
circuit satisfies
    ĉ = ŵ_t·(2â₀ + ŵ_t − 2B),   ŵ_t := t·ŵ,
which vanishes wherever ŵ does — in particular on the whole depth-≤k
region — and is nonzero at any ξ₀ with ŵ(ξ₀) ≠ 0 for generic t. Hence:
**decompositions with canonical circuits hiding to arbitrary depth k
exist** (at N = 2^{n/2} + |supp w|). Consequences:
 (a) The hoped-for theorem "failures must surface at depth 1" is FALSE;
     engagement counting cannot carry a lower bound without coupling
     depth to N — and Φ-abundance provides no such coupling (avoiding
     the depth-≤k region costs nothing at |Φ| ≥ 2^D/N²).
 (b) The fiber-geometry programme (engagement, depth, canonical
     certificates) describes the geometry of the SOLUTION FIBER
     a₀ + (I ∩ Z-lattice), on which all depths occur at large N.
     Minimal N is an extremal property of that fiber which the depth
     stratification alone provably does not see.

### 32.3 Where the siege honestly stands (end of 2026-08-12)

Routes now closed or capped BY PROOF, this campaign: all linear-functional
/2-adic budgets (§§20–21); level-1 height-free designs (§23); raw
twist-lattice moments (§31.3); engagement/depth counting (§32.2). Routes
solved: branch (i)/Boolean spectra at Ω̃(n²), subgroup spectra sharp,
total clusters, coherent flags, low-rank profiles (Theorems SQ-i, SQ, R,
F). Standing open, unrefuted, and now carrying the full weight:
 (α) (SANYAL-V) = the certificate lemma: Boolean-on-the-Veronese sparse
     spectra with zero-one failure geometry (Φ abundant, integrally
     bounded away from Boolean, mass-pinned) — the crux, enriched by
     every structural theorem above;
 (β) the extraction bookkeeping (thick product cloud ⟹ positive-weight
     cluster) with the exponential leaf (Theorem R) waiting.
Assessment: the enemy configuration is boxed into a shape with a dozen
proved unnatural properties, and two genuinely open walls hold it. The
marginal yield of further same-frame sessions is declining; the rational
next moves are consolidation (fold §§24–32 into the note), then a
dedicated multi-session assault on (α) with the failure-geometry
enrichments as new hypotheses Sanyal's induction never had.

## 33. SIEGE OF (α), PHASE 1 (2026-08-12, cont. 8): Sanyal's proof audited from
the source; the two consumption points of Boolean-ness; the transport map; the
2-adic TWXZ target.

### 33.1 Citation verified (and a version trap avoided)

Fetched both versions. arXiv:1407.3500v1 proves dim ≤ O(s^{2/3})
unconditionally (Õ(√s) only under TWXZ Conjecture 27); the FINAL version
(S. Sanyal, "Fourier Sparsity and Dimension", Theory of Computing 15 (2019),
article 11) proves **dim(f) ≤ O(√s·log s) unconditionally** — confirmed from
the journal page. Theorem SQ-i and the squaring-note's Ω(n²/log²n) stand as
stated; the bibliography entry can now be completed. (Had the truth been
s^{2/3}, SQ-i would have degraded to Ω(n^{3/2}) — this check was necessary.)

### 33.2 Proof anatomy (from the source) and the Boolean-ness audit

Architecture (arXiv version; the ToC version refines the engine, Phase-2
audit pending): dim = non-adaptive parity decision tree complexity (Prop 2.7,
Boolean-free); a procedure queries, at each round, the parities that make the
currently-largest-sparsity leaf CONSTANT, then re-restricts every leaf;
constancy forces every nonzero parity of that leaf to pair up (class
merging); a convexity + uncertainty-principle count (Lemma 3.3: some leaf has
support ≥ ℓ²/s; Thm 2.4 holds for ARBITRARY real sparse polynomials) drives
ℓ^{(i)} ≤ 4s/i; summing √ℓ^{(i)} gives the bound. Boolean-ness is consumed at
EXACTLY TWO points:
 (C1) TWXZ Lemma 30: a ±1-valued function with ‖f̂‖₁ = A is constant on an
      affine subspace of codimension O(A) — the folding/constancy engine;
 (C2) ‖f̂‖₁ ≤ √s via Parseval ‖f‖₂ = 1 — Boolean values normalize the
      spectral ℓ₁ norm;
 (C3) (structural) restrictions of Boolean functions are Boolean — the class
      is closed under the procedure's own moves.
Everything else — uncertainty principle, merging counts, arithmetic — is
Boolean-free and transports verbatim.

### 33.3 The transport map: Sanyal's induction IS the level-set plan

For our F = â/2B on V̂ (sparsity ≤ N+1, Boolean on the Veronese E only):
affine hyperplanes of V̂ are cut by elements w ∈ V, and
E ∩ {⟨ξ,w⟩ = b} = {ev_z : w(z) = b} — restriction in Sanyal's procedure
corresponds EXACTLY to restricting the z-domain to a quadric level set. The
transported induction is the July programme's "level-set query" procedure,
and the class "Boolean on the (restricted) variety" is closed under it
(C3-transport ✓, with the variety shrinking by ~half per balanced query).
The two consumption points transport onto ALREADY-MAPPED walls:
 (C2-transport) ‖F̂‖₁ = ‖a‖₁/2B is EXPONENTIAL for the enemy — this is not a
      technical inconvenience but a THEOREM of this campaign (V′/H: small-N
      decompositions have exponential heights). The ℓ₁-wall of §6e–§6g
      reappears precisely where the audit says it must. Consequence: any
      transported proof MUST replace ℓ₁-control by what the enemy provably
      does have — INTEGRALITY and bounded λ-adic depth (V′ tight at n/2).
 (C1-transport) constancy on E ∩ V_b does not kill parities (off-variety
      values keep them alive); it gives IDEAL MEMBERSHIP: g − const ∈
      (ideal of the sub-variety). The merging step becomes certificate
      calculus over the local generators — CERT-FIBER is exactly its
      depth-1 case. The merging count must be replaced by syzygy counting.

### 33.4 Phase-2 targets (the concrete siege plan)

 (T1) Audit the ToC engine (the unconditional √s log s needs a stronger
      constancy/folding lemma than arXiv v1; obtain and dissect it).
 (T2) 2-ADIC TWXZ (the candidate substitute for C1+C2): TWXZ's greedy kills
      the largest |coefficient|; our enemy's coefficients have denominators
      of λ-depth EXACTLY ≤ n/2+O(1) (V′, tight). Target lemma: a greedy that
      kills the DEEPEST DENOMINATOR per quadric-cell query, with total
      budget = the V′ depth: "every decomposition admits a quadric-cell
      restriction of co-depth O(v₂(B)) on which the system collapses" —
      note this is the D6 recursion with a termination guarantee, and the
      un-restriction trick (V′_cell) already controls how depth moves under
      exactly these restrictions. The two-adic toolkit was built, without
      knowing it, for the two holes in Sanyal's transported proof.
 (T3) Syzygy merging count: replace Lemma 3.4's pairing by certificate
      bookkeeping at depth 1 (canonical, by CERT-FIBER), with the zero-one
      law bounding how much failure mass a leaf can carry.

## 34. SIEGE PHASE 2 (2026-08-12, cont. 9): the ToC engine audited to the
bottom; the 2-adic folding lemma; the popular-difference identification; an
erratum to §24.2(a).

### 34.1 ToC audit complete: the improvement is amortization, not engine

Full text obtained and read. The ToC version's √s·log s comes from Tal's
amortization of the SAME procedure as the arXiv version: pick the
largest-sparsity leaf g^{(i)} (sparsity s^{(i)}), make it constant at cost
q^{(i)} = O(√s^{(i)}) (TWXZ), get Δℓ^{(i)} ≥ s^{(i)}/2 (constancy forces
every parity of ĝ to pair up — Lemma 3.4), and use Lemma 3.3
(s^{(i)} ≥ (ℓ^{(i−1)})²/s, via the uncertainty principle for arbitrary REAL
sparse polynomials — Boolean-free) so that q^{(i)} = √s·O(Δℓ/ℓ): the
harmonic telescope gives O(√s log s). CONFIRMED FINAL: Boolean-ness is
consumed only in (C1) TWXZ folding-to-constancy (±1 values: ‖f̂‖∞ ≥ 1/‖f̂‖₁
and the endgame) and (C2) Parseval ‖f̂‖₁ ≤ √s. All counting and
amortization transports verbatim.

### 34.2 ★ The 2-adic folding lemma [PROVED — first piece of the 2-adic TWXZ]

Folding F along w ∈ V (restricting V̂ to ⟨ξ,w⟩ = b) merges coefficient
pairs a(q) ± a(q+w) — and on the variety side restricts z to the quadric
cell {w(z) = b}. If a(q), a(q+w) have EQUAL 2-adic depth d (both odd after
scaling by 2^{−d}), then on at least one side the merged coefficient has
depth ≥ d+1 (odd + odd = even): **folding two equal-depth coefficients
along their difference strictly gains depth on one side, at cost one
quadric-cell query.** The deepest layer of the coefficient vector can
always be reduced pairwise; the V′-tight depth (n/2) is the total budget.

### 34.3 The popular-difference identification [the transported engine's
efficiency criterion — third independent arrival]

One fold merges ALL pairs at difference w simultaneously. So the 2-adic
folding engine is EFFICIENT iff the deep coefficient layers have POPULAR
DIFFERENCES (many pairs sharing one difference), and expensive (≈ |layer|
folds) iff the layers are difference-Sidon. This is exactly the
POPULAR-DIRECTION question of §10.4 (fold-count programme), reached now a
third time and from the TWXZ side: the enemy evades the transported Sanyal
engine only by keeping every 2-adic layer of its coefficient vector
Sidon-like in the difference sense — while simultaneously satisfying the
odd-layer design laws (ΣM = 0, Σℓ = 0, the Pfaffian design), the zero-one
failure geometry, and exponential heights. SIDON-LAYER QUESTION (Phase 3):
can the odd layer of a small decomposition be difference-Sidon? (Part I's
Theorem A′ killed Sidon systems for unimodular targets; the δ-target
version is open.)

### 34.4 Erratum to §24.2(a) (mod-2 pinning is vacuous off the origin)

In an F₂-vector space, v + w = u with v = w is impossible for u ≠ 0, so
(a★a)(u) = Σ_{ordered pairs} is automatically EVEN for every u ≠ 0: the
statement "c ≡ 1_O★1_O (mod 2)" is true but contentless off 0 (both sides
vanish identically there). The real pinning starts one layer deeper:
    **c(u) ≡ 2·r_O(u) (mod 4) for u ≠ 0, n ≥ 6,**
where r_O(u) := #{unordered pairs {o,o′} ⊆ O, o ≠ o′, o + o′ = u} — the
circuit's mod-4 layer reads the UNORDERED sumset representation function of
the odd layer. (The 2Ba term has v₂ ≥ v+1 and is invisible mod 4 for
n ≥ 6.) Downstream uses unaffected (Φ, mass, ENG, CERT-FIBER, DH used
exact values); the squaring-note's Theorem statement to be corrected.

## 35. SIEGE PHASE 3 (2026-08-12, cont. 10): the determinant reformulation of
the design laws; the |O| = 4 Sidon kill; the disjoint-pair example; the
sharpened enemy criterion.

### 35.1 ★★ The determinant reformulation [PROVED]

For an alternating M over F₂, the Pfaffian-minor expansion holds as
functions on F₂-points (x² = x):
    det(M + diag(x)) = Σ_T Pf(M|_T)·x^{[n]∖T}
(verified at n = 2: both sides are x₁x₂ + m on all four points). Hence the
FULL even-window design-law system Σ_{i∈O} Pf(Mᵢ|_T) ≡ 0 is equivalent to
pointwise cancellation of characteristic-type functions:
    **Σ_{i∈O} det(Mᵢ + diag(x)) ≡ (boundary terms) for all x ∈ F₂ⁿ,**
with the T = ∅ artifact carrying |O| mod 2 on x^{[n]} and the T = [n]
window carrying the §16.4(b) exception. Rigidity: M is readable off its
det-function (the degree-(n−2) coefficients are the entries), so distinct
forms give distinct det-functions and the cancellation is a genuine
nonlinear design condition on the multiset {Mᵢ}.

### 35.2 ★ The |O| = 4 Sidon kill [PROVED]

The layer satisfies Σ_{o∈O} o = 0 in V (the layer-0 dependency). For
|O| = 4 this FORCES an additive quadruple: o₄ = o₁+o₂+o₃ gives
o₁+o₂ = o₃+o₄ with {o₁,o₂} ≠ {o₃,o₄}. **Four-element odd layers are never
difference-Sidon.** Pleasingly consistent with §23: the |O| = 4 escape was
the common-M cluster — maximally NON-Sidon, i.e. maximally foldable: the
zero-sum law pushes small layers toward exactly the structure the 2-adic
folding engine eats.

### 35.3 The disjoint-pair example: Sidon layers are NOT excluded [computed]

|O| = 3 zero-sum sets {o₁, o₂, o₁+o₂} ARE Sidon (all three differences
distinct). Take M₁ = pair(1,2), M₂ = pair(3,4) at n = 4: with a = x₁x₂,
b = x₃x₄, the det-functions are (a+1)b, a(b+1), (a+1)(b+1), and their sum
is ab + 1: ALL interior window coefficients vanish; the two nonzero
coefficients sit exactly at the ∅-artifact and the [n]-exception window.
So this Sidon layer passes every interior even-window law. (Odd-window
laws involve the ℓᵢ and are not checked here — flagged.) HOWEVER: the
example has additive DIMENSION 2 — its difference set lies in its own
2-dimensional span, so two folds collapse it: Sidon-ness alone is not the
enemy criterion.

### 35.4 The sharpened criterion: dimension, not Sidon-ness

One fold clears all pairs at one difference; a layer of additive dimension
d collapses in ~d well-chosen folds regardless of Sidon-ness. The
transported engine is defeated only by deep layers that are large, spread
(Sidon-like), AND of additive dimension exceeding the folding budget
Õ(√N). The Phase-3 question therefore sharpens to:
    **can the deepest 2-adic layer of a small decomposition have additive
    dimension ≫ √N, given that it must satisfy: zero-sum, the determinant
    cancellation of 35.1, the odd-window ℓ-laws, and the mod-4 sumset
    pinning c ≡ 2r_O (§34.4)?**
This is the certificate-lemma shape (dimension vs size) reappearing one
2-adic level down — but for the FIRST time, the recursion GAINS structure
on descent: the layer is not an arbitrary sparse set (as A was) but a
zero-sum, design-law-constrained, determinant-cancelling multiset. Each
level of the 2-adic filtration imposes the full law system afresh. Whether
the gained structure compounds into a dimension bound is the next
question — and it is quantitative design theory, not open-ended analysis.

## 36. SIEGE PHASE 4 (2026-08-12, cont. 11): level-1 laws do NOT cap dimension
(generalized escape, proved); the matching-cover invariant μ; the final form
of the folding question.

### 36.1 ★ The generalized common-M escape [PROVED — closes §35.4's route]

For ANY alternating M, any δ ≠ 0, and any even-size set L ⊆ F₂ⁿ, the layer
    O = { (M, ℓ), (M, ℓ+δ) : ℓ ∈ L }
passes EVERY level-1 height-free law: even windows are ℓ-blind and see 2|L|
copies of M (even); at every odd window with radical ρ, each pair
contributes 0 mod 2 if δ·ρ = 0 and exactly 1 if δ·ρ = 1, so the aggregate
is |L| ≡ 0 either way; Σℓ = 2Σ_L ℓ + |L|δ = 0; LAW-3's ℓ-part is linear in
Σℓ and its e₂-part is doubled. The span of O can be as large as n+1: THE
LEVEL-1 SYSTEM PROVABLY DOES NOT CAP THE LAYER'S ADDITIVE DIMENSION.
(§35.4's hope, as stated, is dead — third escape of the design-law family,
each found before anything was built on it.)

### 36.2 ★★ The matching-cover invariant μ [the right quantity, at last]

But dimension was the wrong invariant. One fold along w clears ALL pairs at
difference w simultaneously; to clear a (deepest) layer the engine needs a
PARALLEL MATCHING COVER: a partition of O into pairs whose differences use
as few distinct directions as possible. Define
    **μ(O) := min #directions {w₁..w_k} such that O partitions into pairs
    with differences among the wᵢ.**
Folding cost of clearing the layer = μ(O) queries (+ recursion). The
generalized escape of 36.1 has span up to n but μ = 1 — one fold along
(0,δ) annihilates it: FOLDABILITY AND SPAN DECOUPLE, and μ, not dimension,
is the cost. Calibration: Sidon layers have μ = |O|/2 (maximal); subspace
layers have μ ≤ log₂|O|; the folklore construction's layers are subspace-
structured (μ logarithmic — consistent with its constructibility).

### 36.3 Where the law system actually bites pair structures [computed]

For pair-structured layers {(Mⱼ,ℓⱼ),(Mⱼ,ℓⱼ+δⱼ)}: singleton windows are
corank-1 for EVERY M with radical e_t, so the aggregate law forces
Σⱼδⱼ = 0; windows where exactly one Mⱼ is corank-1-active force
δⱼ ⊥ (exclusive radicals). |O| = 2 dies instantly (δ ⊥ all e_t ⟹ δ = 0 —
re-deriving §22.4 from the law system ✓); distinct Mⱼ's generate exclusive
windows whose radicals squeeze the δⱼ; ONLY repeated-M structures escape
freely — and repeated-M structures have small μ. The mechanism visibly
pushes law-compliant layers toward small μ; making that quantitative is
exactly the remaining work.

### 36.4 The final form of the folding question

    **(μ-QUESTION) Can the deepest 2-adic layer of a small decomposition
    have matching-cover number μ ≫ Õ(√N), while satisfying the full law
    hierarchy (all levels, with carries), the zero-sum, the determinant
    cancellation, and the mod-4 sumset pinning c ≡ 2r_O?**
NO ⟹ the 2-adic folding engine clears layers within Sanyal's budget, the
transported amortization runs, and the certificate lemma — hence the
unconditional superlinear QUP — follows. YES ⟹ an explicit obstruction to
the last known engine. Status of evidence: level-1 laws alone cannot decide
(36.1); the bite must come from level-≥2 couplings (carry parities — where
heights re-enter, but only mod small powers) together with 36.3's
exclusive-radical squeeze. μ is precisely a popular-difference measure: the
§10.4 / §34.3 three-fold convergence point, now carried by a single named
combinatorial invariant of a constrained design.

## 37. SIEGE PHASE 5 (2026-08-12, cont. 12): the carry-absorption structure of
level 2; the fixed-point discovery; the log-rank calibration.

### 37.1 Level 2 = carry absorption [derived]

At each window T the level-2 (mod-4) law reads: bit₁(C(T)) + Σ_{i∈O} γᵢ·
bit_T(i) + Σ_{i∈O₂} bit_T(i) ≡ 0, where C(T) = #on-terms of the odd layer,
γᵢ = the second coefficient bit (FREE to the adversary), and O₂ = the
weight-1 layer (also free). Since bit₁(C(T)) = e₂(bit-functions of O), the
level-2 system says exactly:
    **the elementary-symmetric square e₂ of the odd layer's det-type bit
    functions must be expressible as a (|O| + |O₂|)-sparse linear
    combination of det-type bit functions.**
The adversary escapes level 2 iff the quadratic content of its own layer is
sparsely re-expressible in the dictionary of layer-functions. Forcing
|O₂| ≥ f(m, μ) for high-μ layers would cascade down the weight filtration —
but each level's forcing question is AGAIN "quadratic content needs many
linear terms": the certificate-lemma shape.

### 37.2 ★ The fixed-point discovery [assessment, load-bearing]

Every reduction this campaign has produced — the squaring dichotomy, the
window hierarchy, the design laws, the folding engine, now the carry
absorption — reproduces, at its final step, the SAME question shape:
sparse expressibility of quadratic content in a quadratic-phase-type
dictionary. The problem is a FIXED POINT of its own reduction structure:
it is self-similar at every 2-adic level, every window scale, and every
branch. This is not an accident of our methods; it is strong evidence that
no elementary bootstrap closes the gap, because any bootstrap re-enters
the crux one level down with the same face.

### 37.3 The log-rank calibration [from the literature, verifiable]

Sanyal's paper records (attributed to Hatami–Hosseini–Lovett, SICOMP 2018)
that the TWXZ polylog-constancy conjecture — the statement that would
improve his engine to optimal — is EQUIVALENT to the log-rank conjecture
for XOR functions. Our crux ((SANYAL-V)/the certificate lemma, and now the
μ-question) is a variety-restricted relative of exactly that circle: the
same folding economics, the same constancy engines, the same fixed-point
shape. Honest calibration: the residual gap of this programme plausibly
sits at log-rank-conjecture difficulty — a famous, decades-open barrier —
and the campaign's fixed-point phenomenology is consistent with exactly
that. This does NOT diminish what is proved (branch-(i) superlinear
unconditionally within branch; the sharp subgroup case; the reduction of
everything else to μ); it locates the residue among problems where
breakthroughs are measured in decades, and where the right next move is
exposure to the community, not another private session.

### 37.4 Programme status (end of siege phases 1–5)

PROVED this siege: the transport map, the 2-adic folding lemma, the
determinant reformulation, the |O|=4 Sidon kill, the generalized escape,
the μ-invariant identification, the carry-absorption structure. The
programme's standing results: superlinear Ω̃(n²) for every idempotent
decomposition; sharp 2^{⌈n/2⌉} for subgroup spectra; exponential kills for
clusters/low-rank/flag-coherent/surjective classes — together these cover
every construction type known to exist. The single residue: the μ-question
(equivalently the certificate lemma), calibrated at log-rank difficulty.
RECOMMENDATION: fold the siege results into the notes; state the
μ-question as the programme's flagship open problem; seek external eyes.

## 38. THE χ-HEIGHT ATTEMPT (2026-08-12, cont. 13): an arithmetic error found
and fixed (Master Lemma floor is 2|T|, not |T|); the magic-phase forced-
denominator theorem; the barrier for unrestricted χ.

### 38.1 Erratum to §19.2 / twoadic-note V′₄ [arithmetic]

In Z[ω₈], λ = 1 − ω₈, (2) = (λ)⁴, N(λ) = 2. The §19.2 check claimed
v_λ(i−1) = 1; in fact N_{K/Q}(1−i) = (N_{Q(i)/Q}(1−i))² = 4, so
v_λ(1−i) = 2. Consequently every elementary factor of a μ₄ phase has
λ-cost ≥ TWICE its coverage (depth-1 linear: cost 2, covers 1; classical:
cost 4, covers ≤ 2), and the Master Lemma floor improves to
    **v_λ(c_T(p)) ≥ 2|T| for every μ₄ quadratic phase** (attained: i^z at
singletons gives v(i−1) = 2; full-rank classical pairs give v(−2) = 4).
V′₄ correspondingly improves to v_λ(β) ≥ 2n − O(1) for δ-targets — NOW
genuinely tight against classical folklore inside the μ₄ frame
(v_λ(2B) = 4⌈n/2⌉ ≈ 2n ✓); the note's earlier tightness remark (folklore
"within 1") was wrong (folklore sits at 2n, the old bound at n).

### 38.2 ★★ Theorem MD (magic-phase forced denominators) [PROVED]

Target ω₈^{|z|}: the window coefficients FACTOR: c_T(ω₈^{|·|}) =
(ω₈−1)^{|T|} = (−λ)^{|T|}, so v_λ(target at T) = |T| EXACTLY — the magic
target sits on the OLD (understated) floor; against the CORRECTED floor
2|T| there is linear slack. For any full-support decomposition
Σaᵢpᵢ = β·ω₈^{|z|} (μ₄ phases; a ∈ Z[ω₈] normalized λ-primitively): the
top window gives 2n ≤ v_λ(β) + n:
    **v_λ(β) ≥ n:  full-support stabilizer (= frank₃) decompositions of
    the magic phase have forced denominators of λ-depth n (2-adic depth
    n/4).**
This overturns §15.3's belief that the λ-adic route bites only for
δ-targets — that belief rested on the understated floor.

### 38.3 ★★ Theorem Hχ (height–length tradeoff, full-support magic) [PROVED]

Singleton windows: c_{{j}}(p) = p(e_j) − 1, |c| ≤ 2; target coefficient
−λ. Some Galois conjugate has |σ(β)| ≥ |N(β)|^{1/4} ≥ 2^{v_λ(β)/4} ≥
2^{n/4}; conjugating the whole identity (σ maps the dictionary to itself)
and applying the singleton window there:
    **N · H̃ ≥ c₀·2^{n/4},  H̃ := max house of the aᵢ, c₀ = sin(π/8):**
bounded-height full-support stabilizer decompositions of |T⟩^{⊗n} are
exponentially long. Consistency: blocks-of-3 (N = 4^{n/3}, H̃ = O(1)) and
characters (N = 2ⁿ) satisfy it with room ✓. Tightness of the n/4 exponent
unknown (both constructions overshoot; recorded as open).

### 38.4 ★ Theorem Bχ (barrier for unrestricted χ) [PROVED]

For the FULL stabilizer dictionary, every window admits unit-valuation
terms: c_T(δ_x) = ±[supp x ⊆ T], and more generally any
full-rank-on-support state attains the minimum. Hence NO window functional
forces coefficient depth for unrestricted stabilizer decompositions: the
λ-adic tradeoff mechanism provably does not transport to χ proper. This
is an arithmetic explanation of the strict χ < frank gap: the full-support
sub-dictionary is λ-adically rigid; adding low-support states makes the
dictionary λ-adically complete. (Small positive remnant: decompositions
into strictly-degenerate-on-support states obey a covering bound
Σ2^{ρᵢ−kᵢ} ≥ 1.)

### 38.5 Note patches required

twoadic-note: correct the μ₄ tightness remark and strengthen V′₄ to 2n;
demos-note: add Demonstration D (§§38.1–38.4). The criticality pattern
(the magic state sits exactly on extremal floors — SS-tightness,
depth–rank balance, and now the window floor) continues.

### 38.6 CORRECTION TO §38.1: not an erratum — a unit conversion [same session]

§38.1 wrongly accused §19.2/twoadic-note of an arithmetic error. The note
works in Z[i] with λ₄ = 1−i, e(2) = 2: there v(1−i) = 1 and the floor |T|
and the tightness claims are all CORRECT as written. Today's computation
was in Z[ω₈] with λ₈ = 1−ω₈, e(2) = 4, where every Z[i]-valuation doubles:
the "improved floor 2|T|" is the SAME floor in different units. No patch
to the twoadic-note is needed; §38.1's erratum label is retracted.

What SURVIVES, restated in consistent λ₈-units (v := v_{λ₈}, v(2) = 4):
 • Dictionary floor: v(c_T(μ₄ phase)) ≥ 2|T| [= the note's |T| in its
   units ✓].
 • Magic target: c_T(ω₈^{|·|}) = (−λ₈)^{|T|}: v = |T| EXACTLY — visible
   ONLY in the enlarged field K = Q(ω₈), since ω₈^{|z|} ∉ Q(i). The slack
   2|T| − |T| = |T| is real, and §15.3's old belief ("λ-adic route bites
   only for δ") was an artifact of working in the too-small field:
 • ★★ Theorem MD stands: full-support decompositions of the magic phase
   have v_{λ₈}(β) ≥ n (2-adic denominator depth ≥ n/4).
 • ★★ Theorem Hχ stands: N·H̃ ≥ sin(π/8)·2^{n/4} (H̃ = house of the
   normalized integral coefficients) — bounded-height FULL-SUPPORT
   stabilizer decompositions of |T⟩^{⊗n} are exponentially long.
 • ★ Theorem Bχ stands: unrestricted χ admits unit-valuation terms at
   every window (basis states) — no window functional forces depth for
   the full stabilizer dictionary; an arithmetic account of χ < frank.
The methodological lesson joins the correction trail: valuations must be
stated with their field; cross-field comparisons need the ramification
index. The criticality pattern sharpens: in the RIGHT field the magic
state sits at exactly HALF the dictionary floor — the slack that powers
MD/Hχ.

## 39. ALGORITHMIC PAYOFFS OF THE TOOLKIT (2026-08-12, survey; owner question)

Four candidate algorithm families, ranked by immediacy; none developed yet.

(A) SEARCH PRUNING FOR EXACT-DECOMPOSITION HUNTING [immediately practical].
The forced-denominator theorems FIX the 2-adic shape of coefficients in
advance (search over a/2^v with v known, not over Q); the level-1 design
laws (height-free!) are poly-time necessary conditions per window — sample
windows to prune candidate supports; window-matrix rank + Smith tests
prune further. Directly retrofittable to this repo's own machine campaigns
(the frank₃(F₄) census's 32^4/32^5 lift spaces would have shrunk by the
V′-shape constraint). Deliverable shape: a pruned enumeration/SAT pipeline.

(B) A RESOURCE FRONTIER FOR EXACT STRONG SIMULATION [cost-model theorem].
Hχ in log form: log₂N + log₂H̃ ≥ n/4 for full-support stabilizer
decompositions of T^⊗n — terms and coefficient precision are exchangeable
resources with a proven floor on their product; the 2-adic folding engine
is a preprocessing transform trading precision against cell-branching.
Speaks directly to BBCCGH-style simulators (which prefer nice
coefficients: our theorems say nice ⟹ exponentially many terms).

(C) EXACT SPARSE QUADRATIC-PHASE INTERPOLATION [new algorithm, one careful
session to pin]. Prony/Ben-Or–Tiwari analogue over the quadratic-phase
dictionary: autocorrelation E_z[f(z)f̄(z+u)] peaks reveal the forms'
radicals (regularity toolkit: separated systems have exact
Parseval/uniqueness = identifiability); the integrality gap quantizes the
peaks so sampling + rounding is EXACT for bounded-height systems;
conjugate-and-recurse via the derivative calculus. Positioning: the exact
bounded-height separated-regime complement of Tulsiani–Wolf's approximate
quadratic Goldreich–Levin (and the 2025 near-optimal version) — no exact
analogue found in the literature. Guarantees would need: sample complexity
poly(N, n, log H) and the cluster case handled by cell-splitting.

(D) CERTIFICATE ALGORITHMS [small, clean]. Window-valuation lower-bound
certificates are poly-time verifiable refutations ("this f needs ≥ X
terms with ≥ Y precision"); CERT-FIBER gives constructive depth-1 ideal
membership for the circuit ideal (explicit multiplier formulas — no
Gröbner machinery). Could power an automated small-n prover (e.g., the
N_min(δ, n=5) calibration).
