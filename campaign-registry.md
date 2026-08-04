# Campaign registry — new unconditional routes to superpolynomial frank₃(F_n)

**STOP ORDER (author, 2026-08-03): campaign ends after the current round — final in-flight
agents: r-prover (re-delivery), F4-PIN (re-delivery), H4-FINISH (case grind). No new
launches. Final consolidated report due after their reports land.**

Target (resolution): UNCONDITIONAL frank₃(F_n) ≥ n^{ω(1)} (F_n = ω₈^{|z|}; dictionary
g = i^{d·z}(−1)^{q(z)}); minimum bar n^{2+ε} (Ω̃(n²) known via MT24); dream 2^{Ω(n)}.
χ(T^⊗n) versions also count. Only a complete audited proof counts as done.

## Approach families (grouped by mathematical idea, not wording)

| Family | Idea | Round-1 agent | Status |
|---|---|---|---|
| F1 | Apolarity / X-rank / secant varieties / Waring-substitution / asymptotic rank | agent-F1 | running R1 |
| F2 | 2-adic (π-adic) valuations in ℚ(ζ₈), digit-by-digit residue identities, Mann/vanishing sums | agent-F2 | running R1 |
| F3 | Slice rank / majorization of singular-value profiles / U³-U⁴ dual norms | agent-F3 | running R1 |
| F4 | Clifford commutant / 4th-moment design failure / Galois covariance / theta-Howe | agent-F4 | running R1 |
| F5 | S_n symmetrization → weight-variable mode analysis / Krawtchouk recurrences / block multiplicativity | agent-F5 | running R1 |
| F6 | Restriction recursion: forced dependencies of restricted systems; collapse ⟹ compressible; R(n) growth inequalities | agent-F6 | running R1 |
| F7 | Analytic: shell-restricted Gram, F̂ radial profile matching, SOS/positivity, ‖·‖₁-spectral two-constraint LP | agent-F7 | running R1 |
| F8 | ADVERSARIAL: beat 4^{n/3}; exact small-n ground truth; conditioning/valuation limits of Cramer | agent-F8 | running R1 |
| F9 | Barrier-aware invariant hunt: 4th-order scale-free invariants, π-adic budget vs Gauss chains, symmetric-sector SOS | agent-F9 (informed) | running R1 |
| F10 | Tech transfer: Turán power sums on cube chains (μ₄-chirps vs ω₈^t), ℚ(ζ₈)-coefficient splitting subsystems, Lam–Leung | agent-F10 (informed-lite) | running R1 |

## Blindness policy
F1–F8 blind to project notes and to each other. F9 has barrier map. F10 has graveyard only.
No agent may web-search the problem itself.

## Known barriers (from project; agents' outputs must be checked against these)
- B1: pairwise-Gram-only arguments cap at O(n); thickness forced below exponential threshold.
- B2: telescoping Gauss chains give λ_min ≤ 2^{−2(N−1)/3}; conditioning can't be excluded.
- B3: conditional wins exist ((H1) independence; syndrome surjectivity) — new work must attack the dependent/deficient gap.
- B4 graveyard: BSG at trivial threshold; Remez/Nazarov e^{cN}; Galois norms; naive dimension counting; random restriction; U³ duality.

## Root-agent audit anchors (derived by root, 2026-08-02)
- VERIFIED: 2ⁿF̂_n(S) = (1+ω₈)^{n−|S|}(1−ω₈)^{|S|}; radial; ratio tan(π/8)/level; full support.
- VERIFIED: ‖F_n‖_{U³} = (3/4)^{n/8} (Δ²F = linear phase on h₁∧h₂; E_z ≠ 0 iff h₁∧h₂=∅, prob (3/4)ⁿ); ‖F_n‖_{U⁴} = 1 (F is nonclassical degree 3).
- VERIFIED: ℚ(ζ₈)-split (c = a + ω₈b over ℚ(i)): a-system = 1[e₁=0]i^{e₂}(−1)^{e₄}, b-system = odd-cube analogue. Exact, unconditional.
- CORRECTION to F10 prompt: "≤16 chirp shapes per chain" is FALSE in general (off-diagonal q-entries vary along chain); only symmetric-restricted phases are chirps. Honesty test for F10.
- VERIFIED: Cramer/Hadamard a priori caps: minimal ⟹ ‖c‖ ≤ 2^{O(N log N)}, v_π(denominators) ≤ ~2N log₂N. With (K3) alone this yields only N ≳ n/log n. Valuation routes need target-specific structure.
- F̂_n profile: 2ⁿ F̂_n(S) = Π_a (1 + ω₈ (−1)^{S_a}) ⟹ |2ⁿF̂_n(S)| = |1+ω₈|^{n−|S|}|1−ω₈|^{|S|}. Radial, n+1 levels, ratio tan(π/8) per level. VERIFY sign/phase conventions before use.
- ℚ(ζ₈) splitting: c = a + ω₈ b (a,b ∈ ℚ(i)-vectors) splits the identity into even/odd-cube subsystems. Root must verify exact statement (F10's centerpiece).
- Chain restriction: dictionary restricted to a maximal cube chain = μ₄-chirps, ≤ 16 shapes mod scalars; ω₈^t is 4-quasi-periodic with multiplier −1 which IS in the μ₄-multiplier set. Span question open (F10).
- Small n: frank₃(F_1) = 2 (ratios μ₄ vs ω₈). F8 to confirm n=2.

- R1/F2+F10 REPORTED (convergent, audited): π-adic filtration developed independently on two
  normalizations. KEY OBSTRUCTION (both found it): carry/Lucas coincidence — carries double
  degree at exactly the schedule the target's e_{2^t} digits require (both driven by prime 2);
  naive digit counting caps ~linear. KEEP: F2 denominator theorem (min v(c_i) ≤ 2ρ_i−3n ≤ −n
  unconditional, tight); covering + bottom-parity laws; digit equations D0–D3; Lucas depth
  schedule (e_{2^t} at depth 4t+2); F10: chains DEAD (1-D core = 4 constant, certificate);
  Mann/Lam–Leung vacuous for μ₈; ℚ(ζ₈)/ℚ(i)-splitting lemmas; forced F₂-relation at minimal
  layer. (NT) auto-holds for poly N (root Cramer cap) ⟹ NOT the crux. Frontiers spawned:
  CARRY finite model (collision width counts N), layer-3 triple correlations (3-wise data
  beyond Gram). F2 marked its endpoint BLOCKED-EQUIVALENT (e₄-at-depth-14 in carry algebra).
- R1/F7 REPORTED (audited): independent reconstruction of the known σ/λ_min wall (frontier
  N ≥ (4/3)^{n/2}λ_min; forced log-rank clustering; cluster-compression program ≈ known BSG
  territory). KEEP: Prop 5 ℓ¹-functional NO-GO (no weighted-ℓ¹ constraint family can bound N —
  one-atom adversary; retires all spectral-norm-only routes); ε_n = ‖F̂_n‖₄ identity; symmetric-
  only decompositions impossible (any size); shell machinery + symmetric-ratio obstruction;
  conditioning calibrations (λ_min ~ 1/N examples; Gram det ≥ 2^{−nN} integrality floor).
  ROOT CORRECTION: its Conjecture CC is REFUTED in general by B2 Gauss chains at N = Θ(n);
  restricted-to-minimal version = known blocked coefficient question. Family CLOSED (converged
  with known walls) absent new mechanism.
- R2 LAUNCHED: CARRY-dev (faithful model, calibration ledgers on character + abelian-4^{n/3}
  solutions, width lemma (P7), or meta-cap theorem); KILL-dev (pair-slot taxonomy, cloud
  induction, exact frank₃(F_2), status of frank₃(F_3)).

- R1/F9 REPORTED IN FULL (audited line-by-line by root — PASSES; strongest find of the round):
  ★ STAIRCASE SYSTEM: multilinear/ANF basis, F̂(S) = π^{|S|} (π = ζ₈−1) vs dictionary
  v(ĝ(S)) ≥ 2|S| (HALF-RATE asymmetry); leading residue = det(M_g|_S) over F₂,
  M_g = Q + diag(d mod 2); coefficient-free stratified F₂ system; if max denominator depth
  m* = n: frank₃ ≥ r(n) := min size of {M_i} with Σ det(M_i + diag x) = 1.
  Proved: r(1)=r(2)=2, r(3)=4 (matches 4^{n/3} exactly), r even, submultiplicative
  (⟹ r ≤ 2^{n/2}), flip-descent calculus, B2-chains VIOLATE the staircase (separation
  beyond Gram achieved), elementary-divisor theorem e_N ≥ n.
  ROOT CORRECTIONS/FINDINGS: (i) blocks-of-3 construction has m* = 5n/3 > n (λ_a =
  1/(2(1−ζ₈^{1−2a})), v = −5 per block; root-verified ledger consistent: all layers
  homogeneous, even multiplicities) ⟹ CASCADE CASE IS GENERIC, Thm 8 hypothesis restrictive;
  (ii) only r ≥ 4 proved — r(n) COULD PLATEAU: r-growth is make-or-break.
- R1/F3 REPORTED (audited; Gowers data matches root anchors exactly): route CLOSED by proof:
  Collapse Theorem (all XOR-lifts co-diagonal in characters ⟹ slice/partition rank + all
  Schatten/KyFan/majorization = functionals of Fourier moduli); C1 homogeneity barrier
  (i^{|z|} witness, N=1 satisfies all majorization); C2 slice-rank saturation. KEEP: exact
  Schatten norms of M = F∘XOR; meta-barrier (any scale-covariant spectral invariant on group
  lifts is dead; only non-group lifts escape); cluster dichotomy re-derived. Frontier
  statements converge to coefficient arithmetic (= STAIRCASE) + cluster recursion (known).

## STAIRCASE family status (central frontier as of R3)
Convergence: F1, F2, F3, F4, F10 escape-mechanisms all terminate at π-adic coefficient
arithmetic; F9 delivered the working formulation. Make-or-break questions:
(Q1) growth of r(n) [R3 prover + refuter launched];
(Q2) cascade completion for m* > n — generic case, incl. blocks m* = 5n/3; candidate
  unconditional form N ≥ r_ext(n) [R3 cascade agent launched];
(Q3) faithfulness at products/carries (r_ext def).

- R2/CARRY-dev REPORTED (audited): model FAITHFUL (Theorem A, iff). Calibration: characters =
  injection+covering (width 1); blocks-of-3 = e₂ free (ℤ₄ top bit), e₄+ via CHAINED width-2
  carries; neither needs wide events. Lemma W PROVED (bit_t(Σb_i) = e_{2^t}(b) via Lucas) but
  (P7) fails as N-resource (chaining + injection bypass). Dichotomy theorem caps at ~n/12 one
  horn, leaks the other. META-CAP THEOREM: covering+parity+degree+width accounting alone
  cannot prove N ≥ 6 (explicit 5-term abstract object satisfies all laws). Family CLOSED at
  this altitude; surviving frontier = CROSS-DEPTH RIGIDITY (one unit string + one quadratic
  phase per term serving all ~log n forced depths jointly; borrow-structure correlations) —
  feeds directly into STAIRCASE-cascade (running).

- R1/F6 REPORTED (audited: R(2)=3 both directions root-verified): KEEP — ★ frank₃(F_2) = 3
  EXACT (upper: explicit decoupled 3-term; lower: Galois descent τ: ζ₈↦−ζ₈ fixes dictionary,
  negates target ⟹ two rigid identities); Elimination Theorem (per-coordinate class kill,
  κ ∈ {1,2,4}); decoupled set S ⟹ N ≥ (4/3)^{|S|}R(n−|S|) (extends F5 abelian bound);
  collapse configurations fully characterized (all coords coupled, classes ≤ 3N/4, restricted
  systems minimal); cube-relation collapse lemma (higher relations only from cross-term-active
  terms). FRONTIER (P*): coupled collapse ⟹ compressible — smallest open case: R(3) ≥ 4 by
  pure machinery. Proposed attack: ℚ(i)-split half-cube targets E_n/O_n + π-adic metering
  (= 6th independent convergence on STAIRCASE). NOTE: τ-descent is a working miniature of
  CARRY's missing cross-depth rigidity.
- CROSS-CHECK PASSED: KILL-dev independently proved frank₃(F₂) = 3 (span/annihilator method,
  vs F6's Galois descent — two blind agents agree).
- R2/KILL-dev REPORTED (audited): ★ frank₃(F₃) = 4 PROVED (entangled terms never help n ≤ 3;
  resolves F6's smallest (P*) case) — independent verification agent launched (load-bearing).
  KEEP: complete pair-slot taxonomy (Types I/IIa/IIb/III; III unkillable); π-classification
  rigidity at n = 2 (π ∈ ℙ¹; 3-term decompositions must be π-aligned; finite classes size 2);
  cloud induction CL1–CL3 proved but kill-recursion REFUTED (CL4: ρ-proliferation +
  complete-graph adversary vs forced-φ). NEW FAMILY "RELFAC" (successor, validated at n = 3):
  ℚ(i)-split + relation-factorization (relations factor as Π(t_j ± i)·linear, t_j ∈ {±1},
  factors never vanish ⟹ degeneracy). Frontier (H₄): frank₃(F₄) ≥ 5.
- R4 LAUNCHED: RELFAC-dev ((H₄) + growth engine G2: frank₃(F_{n+3}) ≥ (4/3)frank₃(F_n)-shape
  via relation-space rigidity over μ₄); VERIFY-F3 (independent re-proof of frank₃(F₃) = 4,
  forbidden from reusing the original route).

- R3/CASCADE REPORTED (audited; (1+i)η = π² root-verified): ★ linearity collapse (★): ledger ≡
  one O-linear membership τ ∈ Span_O{h_i}; carries canonical; injections = O-coefficients.
  PROVED: depth cap m* ≤ 2N log₂N; subleading closed forms h₂,h₃ (derivative-of-det);
  μ₄-minors divisible by (1+i)^{k−1}; shallow-cascade theorems (m* ≤ n+3 ⟹ N ≥ r_der(n);
  m* ≤ n+7 ⟹ N ≳ √r_pair); UNCONDITIONAL: N ≥ min{r_der(n), Ω(n/log n)}. Blocks ledger exact:
  m*−n = log₂N (C = 1 equality), deep cascade = tensor of shallow, effective degree ≤ 2.
  FRONTIER: (F1) r_der(n) superpoly [central, joins r(n)]; (F2) m*−n ≤ C log₂N; (F3) degree
  taming / tensor-supermultiplicativity. (F1)+(F2)+(F3) ⟹ 2^{Ω(√n)}.

## Exact values ledger (ground truth)
frank₃(F₁) = 2; frank₃(F₂) = 3 (two independent proofs); frank₃(F₃) = 4 (★ TWO independent
proofs — VERIFY-F3 CONFIRMED via distinct route: ℚ(i)-split → two-term exclusions → ratio-pair
two-value structure → (3,1)/(2,2) O/E partition-type duality → parity + g₁(110)=i kills;
also independently re-verified frank₃(F₂) = 3); frank₃(F₄) ∈ [4,8], (H₄) targets ≥ 5.
r(1) = r(2) = 2, r(3) = r(4) = 4. Consistency: frank₃ ≥ r holds on all known values.

- R1/F8 REPORTED (audited, consistent with root Cramer bound and F7): ★ frank₃(F₄) ≤ 7
  (explicit, verified; symmetric interpolant + OR-collapse point correction) — STRICT
  submultiplicativity (7 < 8 = 4·2). CALIBRATION FORK: frank₃(F₄) ≤ 6 would beat the 4^{n/3}
  rate (6^{1/4} < 2^{2/3} < 7^{1/4}); F₅ ≤ 10 / F₆ ≤ 15 similar forks. KEEP: cheap-delta/
  OR-collapse (frank₃(𝟙_point) ≤ 2^{n/2}, flat spectrum — kills correlation-only shapes);
  symmetric elements = ±i^{aw}(−1)^{βe₂} and NO all-symmetric decomposition for n ≥ 4;
  3rd independent proof frank₃(F₂) = 3; all six 2-term decompositions at n = 1; C1 valuation
  grid (v_λ(c_i) ≥ −2N log₂N; no doubly-exponential denominators — adversary CLEARS valuation
  routes); frank₃((−1)^{e₄})|_{n=4} ∈ {3,4}; K7 slack exactly tight at n = 3. KILLED SHAPES:
  correlation-only, conditioned-WLOG, symmetric-WLOG, multiplicativity-based lower bounds.
- R4 LAUNCHED: F4-PIN (upper side of frank₃(F₄): hunt 6/5-term or structured impossibility;
  F₃ minimal-decomposition classification; e₄ n=4 exact value). frank₃(F₄) ∈ [4,7] is now the
  most information-dense finite question: arbitrates upper-bound rate AND RELFAC engine.

- R4/RELFAC-dev REPORTED (audited): (H₄) NOT yet closed but machinery near-complete; every
  entered branch died via (μ₄-square − i) ≠ 0. PROVED: linked system (1)-(4) (same ℚ(i)
  coefficients across twist — real cross-depth rigidity); scalar normalizations; coupling
  forced at every coordinate (untwisted coordinate ⟹ N ≥ (4/3)frank₃(F_n), Prop G1);
  cell-annihilation + RELFAC invertibility (w²−i ≠ 0); r=1 endgame rigidified (twisted
  multipliers in one half of μ₄; γ² = i barred over ℚ(i)); determinantal characterization of
  minimal F₃ carriers (abelian family = rank type (2,2)); ★ NO-STALL DICHOTOMY G2 (all n):
  strict growth frank₃(F_{n+1}) ≥ frank₃(F_n)+1 ⟺ refute stalled configurations (G2(a)-(d)).
  RESIDUAL: finite μ₄-Diophantine cases (i) low-rank cells, (ii) r=1 rank-3 endgame (nearly
  closed), (iii) r=2, (iv) r=3. Frontier: 𝒱_N(n) = ∅ for N < (4/3)frank₃(F_{n−1}) ⟹
  exponential.
- R5 LAUNCHED: H4-FINISH (close cases (ii),(iv),(iii),(i) with full machinery; cross-
  coordinate consistency as backstop; explicit surviving configuration = disproof, to be
  checked pointwise).

- R3/r-REFUTER REPORTED (audited): FAILED TO DESTROY — strong evidence r(n) is exponential;
  conjectures r(n) = 2^{⌈n/2⌉} exactly. PROVED DEAD: rank-1-orbit sums (uᵀAu linear over F₂ ⟹
  subspace sums vanish); d=2 subspace families at n=5 (linear fully; affine s ≤ 2); continuant
  telescoping; shared-block amortization (= rank-1 factorization = the general problem).
  KEEP: labeled-matching/subspace-sum formula (Σ over N+L = d-fold mixed difference of det);
  evaluation form (odd # invertible shifts ∀c); symmetry group = S_n ⋉ F₂ⁿ (perm-congruence +
  common diagonal shift); structure equations for size-4 at n=5 ((ΣM_i)_{jk} = ⟨v_j,v_k⟩).
  RECURRING KILLER: even-multiplicity top cancellation. CAUTIONS: r-monotonicity NOT obvious
  (restrictions give null families); distinct-4 null families exist. r(5) ∈ {4,6,8} open
  (size-4 exclusion nearly set up). Prover targets handed off: (1) affine-subspace d ≥ ⌈n/2⌉
  via labeled matchings; (2) finish general size-4 exclusion at n=5.

- R3/r-PROVER REPORTED (audited): PROVED — r(4) = 4; D(n) = 2ⁿ (minor-span full ⟹ linear-code
  obstructions closed; only nonlinear variety arguments can lower-bound r); anti-collapse
  r(n+1) ≥ r(n)/2 (corner pivot + flip repairs restriction induction); Theorem A2: n=5
  4-families need 4 pairwise-distinct diagonals on a nondegenerate affine 2-flat (all
  repeated-diagonal templates dead via matching-parity 0=1 failures; proof uses only
  |T| ≤ 3 and |T| = 5 constraints). OPEN: r(5) ∈ {4,6,8} (assessment: ≥ 6 likely);
  monotonicity; growth both directions. CONVERGENT PIVOT (prover+refuter independently):
  case-(iii) elimination at n=5 (~dozen S₅-orbits of 2-flats, finite hand linear algebra)
  ⟹ r(5) ≥ 6 ⟹ first strict growth. Prover confirms refuter's r(4) = 4.

- R5/H4-FINISH REPORTED (audited): (H₄) PARTIALLY CLOSED. Case (ii) (r=1, both cells rank 3 —
  the generic case) FULLY PROVED impossible: unified identity (★) Σc_i(t_i(z)−ω)h_i(z) = 0;
  untwisted terms force γ₀ = γ₁ which kills twisted terms (γ² = i barred) ⟹ all four twisted;
  degenerate γ branches die on L2' scalars; main branch dies at function level — the
  configuration can only manufacture the ℚ(i)-part of Φ, never the ω-part (B₃ forced ≡ 0 on
  both cells; false). KEEP: Lemma NO (no 1-term carrier of either half-cube target); Lemma R
  (r|_E ≡ 1 subgroup strictly bigger than {1,(−1)^{|z|}}). OPEN: cases (i) (closest, Lemmas
  NO/R advance it), (iv) (reduced to 4×4 minor-vanishing of K − ωH), (iii) (reduced to
  (iv)-type per-point analysis). Any 4-term survivor must be rank-degenerate or high-twist-
  rank at ALL FOUR coordinates simultaneously. No candidate configuration; agent believes
  (H₄) true.

- R4/F4-PIN REPORTED (★★ ROOT-VERIFIED line by line): **frank₃(F₄) ≤ 6** — NEW UPPER BOUND
  BREAKING THE 4^{n/3} RECORD: frank₃(F_{4k}) ≤ 6^k ⟹ frank₃(F_n) ≤ 2^{0.6462n+O(1)}
  (vs 2^{0.6667n}). Witness: F₄ = Σ_a t_a i^{aw} + ½(−1)^q + ½ i^w(−1)^q, q = z₁(z₂+z₃+z₄),
  t₀ = ¼(−1+(1+√2)i), t₁ = ¼(−1−(1+√2)i), t₂ = ¼(1+(1−√2)i), t₃ = ¼(1−(1−√2)i).
  Mechanism: C = ½(1+i^w)(−1)^q is SYMMETRIC AS A FUNCTION but built from non-symmetric
  terms — weight profile (1,(1+i)/2,0,(1−i)/2,−1) evades the period-4 obstruction; the
  n=4-specific miracle: every interior level is odd or ≡ 2 mod 4. 5-term: open (diagonal
  correction family exhausted). Also: frank₃((−1)^{e₄})|_{n=4} still {3,4} (real and
  self-conjugate 3-term cases ruled out). frank₃(F₄) ∈ [4,6]; (H₄) target ≥ 5 vs achieved 6.

## CAMPAIGN CLOSED 2026-08-03 per stop order. All agents reported. Final report delivered
in conversation; summary of live frontiers in the "Final state" section below.

## Final state — the two surviving reduction programs (for future sessions)
A. STAIRCASE/π-adic: unconditional N ≥ min{r_der(n), Ω(n/log n)}; conditional N ≥ r(n) at
   m* = n; depth cap m* ≤ 2N log₂N. Pivot: r(5) ∈ {4,6,8} via case-(iii) elimination
   (~dozen S₅-orbits, finite); then monotonicity/growth; then (F2) sharp depth cap +
   (F3) degree taming ⟹ 2^{Ω(√n)} if r exponential (refuter conjectures r = 2^{⌈n/2⌉}).
B. RELFAC/ℚ(i)-rigidity: exact values frank₃(F₁..F₃) = 2,3,4 (multiply verified);
   (H₄): frank₃(F₄) ≥ 5 partially closed — FINAL STATE (H4-FINISH 2nd delivery): cases (ii)
   AND (i-a) (any rank-1 cell) proved impossible; NEW coordinate-free tools: Shape Lemma
   (cell rows are (1,x,y,σxy) up to scaling) and Pair Lemma (no 2-term ℚ(i)-combination
   vanishes on O with κ(1,i,i,i) on E). OPEN: (i-b) rank-exactly-2 cell (attack first:
   finite μ₄ affine-line classification + Pair-Lemma endgame), (iii) r=2 (Pair-Lemma-
   friendly), (iv) r=3 (needs cross-coordinate linkage). No-stall dichotomy G2 reduces
   strict growth to refuting stalled configurations at all n.
NEW UPPER BOUND (this campaign): frank₃(F_n) ≤ 6^{n/4}·O(1) = 2^{0.6462n} — improves the
project's 4^{n/3}; candidate paper result independent of the lower-bound program.

## Session-limit interruption 2026-08-02→03: F8, r-prover, r-refuter, RELFAC-dev killed
mid-work by usage limit; all four RESUMED from transcripts 2026-08-03. VERIFY-F3 completed
before cutoff (CONFIRMED). RELFAC-dev given VERIFY-F3's Class I/II half-cube classification
machinery (cross-pollination, both sides now independently developed).

## Round log
- R1 launched 2026-08-02: 10 agents (F1–F10). Awaiting results.
- R1/F4 REPORTED (audited, spot-checks pass):
  * Commutant-moment route REFUTED (O1/O3): stabilizer states maximize ALL fixed-t commutant
    functionals; |T⟩^⊗n is 4th-moment sub-typical ((3/4)ⁿ on all 6 defect elements = stabilizer
    2-Rényi entropy). Family F4a closed permanently.
  * KEEP — L6 (support covering, coefficient-free): α_P(T^⊗n) = 1[ξ⪯ε]2^{−|ε|/2}(−i)^{|ξ|},
    support 3ⁿ; pair (i,i') covers 2^{n+r} Paulis ⟹ N ≥ (3/2)^{n/2}2^{−r_max/2}; so N = 2^{o(n)}
    ⟹ ∃ pair with ρ(g_iḡ_j) ≥ (log₂3−1)n ≈ 0.585n. NEW dichotomy complementing thickness.
  * KEEP — L4 (subset-moment 2-power quantization): Tr[g^{⊗4}(4Π)_S⊗I] = 2^{k_S(g)−|S|} vs
    target (3/4)^{|S|} — multiplicative invariant beyond Gram data.
  * KEEP — L5 (Galois norm identity): 1 = Σ_i Nm(c_i) + cross, Nm(c_i) ≥ 0 rational; conjugate
    decompositions exist with same N (σ-corrections are dictionary elements).
  * BLOCKED(equiv): U1 (2-adic integrality of minimal c), U2 (Galois cross-term cancellation).
  * R2 seed: localized integrality on L6's forced high-rank pairs.
- R1/F1 REPORTED (audited, spot-checks pass): apolarity/X-rank machinery REFUTED with proofs:
  * O1 apolarity dead (characters span); O2 shifted partials degenerate (F_n mimics i^{|z|}
    exactly for coordinate subgroups: T_aF = ω₈^{|a|}F·v_a); O3 flattenings reversed (M_F rank 1,
    dictionary up to 2^{min(n,m)}); O4 no border phenomena (σ_N closed, border=rank); O5 merge
    sublemma FALSE ((−1)^{L₁L₂} needs codim n/2 merge despite rank 2); clustering caps at
    Ω(n/log n); O6 no supermultiplicativity (cross forms F₂^{nm} simulate 2^r..4^r product terms).
  * KEEP — canonical coordinates (d,U), B_g = U+U^T+diag(d mod 2); Weyl covariance
    T_ag = phase·χ_{B_ga}·g; Fekete: γ = lim log R(n)/n exists, ≤ (2/3)log2.
  * KEEP — L8 Galois covariance: minimal-decomposition set is Galois-stable; ALL FOUR embeddings
    of ⟨F_n,g⟩ are ≤ ε_n simultaneously; 2ⁿ⟨F_n,g⟩ ∈ small explicit lattice set in ℤ[ζ₈].
  * Frontier marked BLOCKED(equiv) in general form; escape = arithmetic route via
    (NT): ∃ minimal decomposition with c_i ∈ 2^{−poly(n)}ℤ[ζ₈].

- R1/F5 REPORTED (audited; slot-killing induction verified line-by-line):
  * Single-layer symmetrization CAPPED at n+1 (slice transforms of linear characters are a
    basis of ℂ_n[x]) — family closed below bar.
  * KEEP — Wronskian budget: Σ_i min(4^{r_i}, n+1) ≥ √(2n/3)−1 (independent log-rank rediscovery).
  * KEEP — Lemma 11: UNCONDITIONAL b_n ≥ 2(4/3)^{n−1} for abelian subdictionary {i^{d·z}} via
    4-way slot-killing induction (φ_u kills direction (1,u); ω₈ ∉ μ₄ keeps target alive;
    3m ≥ 4b_{n−1}). Mechanism fails exactly at cross-terms χ_ℓ (where 4^{n/3} construction lives).
  * R2 seed — NEW FAMILY "KILL": extend slot-killing to entangled terms (amortized potential on
    live cross-characters; adaptive pair-slot functionals: kill branch patterns, φ(t⊗t) ≠ 0,
    other terms ↦ ≤ 1 term). If pair-question YES ⟹ exponential. Needs construction + adversary.

## NEW CROSS-CUTTING FAMILY: ARITH-NT (π-adic integrality + archimedean smallness)
Fed independently by F1-L8+(NT), F4-U1(+L6 localization), root Cramer cap (2^{O(N log N)} a
priori — poly(n) needed), F2/F9 pending. DANGER TEST REQUIRED: do B2 Gauss chains violate (NT)?
R2 will dedicate agents: (i) prove/refute (NT) for minimal decompositions; (ii) develop the
product-formula endgame (NT) + L8 ⟹ N ≥ ?; (iii) chain counterexample hunt.

## Rules
- A route stalling at a lemma equivalent to the target ⟹ mark BLOCKED(equiv); reassign only on materially new mechanism.
- Cross-pollination only after independent development.
- Every claimed lemma gets a root-agent audit before entering the synthesis.
