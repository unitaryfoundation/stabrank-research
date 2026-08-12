# Program session log (condensed, from working memory)


The program continues "Stabilizer rank and higher-order Fourier analysis", Quantum 2022,
arXiv 2107.10551 — the PDF in this repo), targeting super-linear exact
stabilizer-rank lower bounds.

GIT (set up 2026-08-02): the project folder is now a git repo. Branch `fable` = all work
through 2026-08-02 (produced with Claude Fable 5), frozen as the baseline commit. Branch
`opus5` = work from 2026-08-02 onward (Opus 5); this is the checked-out branch. The author wants
work distinguishable by model, so keep new commits on the model-appropriate branch.

Established 2026-07-31:

- Ω̃(n²) exact rank for qubit |T⟩^⊗n is already known (Mehraban–Tahmasbi STOC 2024,
  arXiv 2305.10277; their δ=0 remark). Goal re-scoped to: structural/Fourier proof, qudit
  (p ≥ 3) quadratic bounds (MT is qubit-specific), and the general "Problem 6.1" statement
  frank₃(e(P)) ≥ Ω̃(rank₃(P)²) — untouched in the literature, no counterexample; framework
  ceiling is n² since rank₃ ≤ n.
- Sanyal d=2 proof anatomy: certificate lemma (TWXZ folding, source of the √) + generic
  amortization (transfers to quadratic phases). Three walls, all from non-orthogonality:
  uncertainty principle for quadratic-phase sums, rigidity/merging (false without high-rank
  condition), certificate lemma. Single crux: minimal decompositions ⟹ regularity/cluster
  structure (pairwise rank(Q_i−Q_j) control).
- Agreed attack: two-scale cluster bookkeeping (cluster terms by quadratic part mod low-rank;
  within-cluster = linear Fourier + one quadratic twist, Sanyal applies; across-cluster
  quasi-orthogonal via Gauss sums).
- DONE 2026-07-31, step 1 (calibration theorem, plausibly new & publishable): quadratic address
  function F(x,y)=(−1)^{q_x(y)}, r=2^t disjoint rank-2k blocks: min(r,k/2) ≤ rank₃(F) ≤ r+t,
  frank₃(F) ≤ r² ⟹ quadratic is the ceiling for Problem 6.1 at d=3. Proof: fiber-wise
  ℤ₄-Fourier + twisted Gauss sums (depth-1 corrections are diagonal, F₂-linear in ε = α mod 2,
  cancel in an F₂ dependency argument vs disjoint-block rank additivity). Numerically verified;
  rank₃ = HHL survey Def 7.1 (cite their Lemma 7.2, Thms 7.10/7.14, Claim 7.16).
- DONE 2026-07-31, step 2 (regularity toolkit, proved + adversarially verified + 8/8 numerics):
  twisted form B(Q)=B_M+Diag(d), twisted rank ρ; exact sparsity 2^ρ of quadratic phases;
  R-separated systems behave like characters (approx Parseval/rigidity/uniqueness/uncertainty);
  cluster structure of arbitrary exact decompositions; magic-phase dichotomy
  N ≥ min(2^{R/2−1}+1, ½(4/3)^{n/2}) for R-separated exact decompositions of e(|x|/8).
- LaTeX note DONE: project folder note/quadratic-calibration-note.tex (+pdf, 23pp, compiles
  clean); only proven statements, 2 cited imports (TZ classification, Lab22 Prop 4.2); abstract
  separates proved/open per the author's requirement. Exploratory material stays in
  notes-frank3-program.md §4b–4c and calibration/*.md (all copied into the project folder).
- PIVOT 2026-07-31: Problem 6.1 dropped as target after critical assessment (capped at
  quadratic by our calibration, main consumer already served by MT24, no second consumer)
  and removed from the tex entirely. The two objectives now: (1) certificate lemma / exact
  structure theory at degree two, milestone = first super-linear bound for AND against
  quadratic phases (MT24's method provably can't touch AND); (2) the clustered regime
  (where all exponential-type bounds live; atomic case = anti-correlation of e(P_T) vs a
  single twisted-linear object e(Q)g). Supporting: regularization, affine-subspace bridge.
  User prefers no subagents from here on (2026-07-31).
- SESSION 2026-08-01 RESULT (working file: certificate-attack.md in project root): Steps 1–2
  executed by hand. L1 (pencil expansion, ℤ₄ characters), L2 (b-space class bookkeeping),
  L3 (Gur–Tamuz on any finite abelian group — b-space uncertainty unconditional), L4
  (autocorrelation balance: unimodular + difference-separated ⟹ exact Parseval + per-class
  cancellation identities). MAIN FIND — Theorem A: every ≥2-term exact quadratic-phase
  decomposition of a unimodular function contains a cluster OR an approximate parallelogram
  (Sidon + difference-separated is impossible). Hand-verified on the t=1 calibration example
  (each class cancels across a parallelogram pair). This is the exact-regime BSG seed. Next:
  (1) DONE verification 2026-08-01: L1–L3 confirmed; Thm A's hypothesis was UNSATISFIABLE
  (conjugate pairs D,−D always at ρ(2D)=0) — repaired via new L5: distinct conjugate classes
  are EXACTLY orthogonal (⟨e(D),e(−D)⟩ = e(2α)·1[d_D=0]), rigidity proof only needs
  inner-product bounds, Thm A stands with hypothesis "separated off conjugates". Also: keep
  φ: ℤ₄^s → G_Q/C injective during the procedure; deg-≤1 elements of Λ (all 2S) equidistribute
  exactly, harmless. (2) IN PROGRESS — Phase-2 engine identified: querying S = D_{i*j*} merges
  EXACTLY the class of S + conjugate class (λ=2 impossible when separated), and L4(b)'s class
  balance Σ c_ic̄_j e(γ) = 0 is precisely the TWXZ P₊/P₋ mechanism ⟹ ℓ₁-decrement. Also: for
  unimodular f, separated systems can never be Sidon (Thm A) ⟹ parallelogram multiplicity is
  guaranteed in the regular branch.
- SESSION 2026-08-01 (later): Theorem B skeleton ~80% assembled (certificate-attack.md §3b):
  conditional certificate for (R,m)-persistently separated systems, m = O(√N log N) queries,
  APPROXIMATE constancy sup|f − u| ≤ 2^{−R/4}. Verified arithmetic: best-of-4-branch merge gain
  |a+be^{iθ}| ≥ a+b/√2 (identity a²+b²+√2ab−(a+b/√2)² = b²/2); anti-aligned mass ≥ w₀/√2 from
  the Re-part of the class balance; ℓ₁-drop ≥ ab/(a+b) per anti-aligned merge. Class bookkeeping
  on atoms is EXACT; approximation enters only via atom inner products. NEW OBSTRUCTION — the
  exact endgame: TWXZ finishes via exact Parseval on subspaces; our atom-orthogonality is only
  approximate, so ℓ₁ ≤ 1+δ leaves a tiny nonzero residual — exact constancy is not reachable by
  approximate arguments (Lovitz–Steffan fragility inside our own proof).
- SESSION 2026-08-01 (third): ENDGAME OBSTRUCTION RESOLVED for polynomial phase targets.
  Exactification Lemma (trivial, decisive): e(P) for degree-d nonclassical P has values in a
  coset of μ_{2^d} (depth ≤ d−1), value gap c = 2sin(π/2^d); ε-constancy with ε < c/2 ⟹ EXACT
  constancy. Magic phase: μ₈, c ≈ 0.765; AND: μ₂, c = 2. Theorem B + one extra query (the
  surviving representative Q₁) + R ≥ 8 gives EXACT constancy for e(P) targets. Obstruction
  persists only for continuum-valued unimodular f (not our targets). Conceptual: discreteness
  of polynomial phases dodges Lovitz–Steffan fragility — exact-regime theory robust for
  polynomial phases. Route 1 also positive: outer recursion runs on LIVE class count (|γ| >
  ε_atom threshold; ghosts ignorable, ≤ N·ε_atom total; ε-Lemma 3.4: every live element merges
  or ghosts, both decrement live count; leaf values exactified by discreteness). Remaining
  writing: full ε-quantified outer recursion (ghost births, threshold hysteresis).
- SESSION 2026-08-01 (fourth): CW GATE RESOLVED — Lemma CW-nc [PROVED]: a nonclassical
  quadratic level-set condition Q(x)=Q(0) splits EXACTLY into classical linear (parity of
  |x_D|) + classical quadratic (M+L+e₂(x_D), via Lucas: weight bit-k = e_{2^k}) equations;
  CW over F₂ with total degree 3m < n gives second common zero ⟹ rank₃^{nc}(NOR) ≥ n/3
  (≤ ⌈n/2⌉ from pairing). Nonclassicality costs n/2 → n/3 only. Conditional AND corollary
  stated (certificate-attack.md §4d): Thm B + Thm C + CW-nc ⟹ separated decompositions of
  AND-phase have N ≥ Ω̃(n²); fixes the cluster-branch target spec. Write-up lemma list for
  Thms B (B.1–B.6) and C in §4e.
- SESSION 2026-08-01 (fifth): B.1 PROVED (atom densities 4^{−s}(1+η), deg-≤1 combos vanish
  exactly, mean-square branch-typicality via b-Parseval; cross-class atom Gram ≤
  4^s2^{−ρ*_Λ/2}/(1−η)); B.2 PROVED (atom approx Parseval). NEW WRINKLE writing B.3: querying
  S merges ℤ₄S-ORBITS/chains (length ≤ 4), not pairs — no involution as in char-2 TWXZ.
  Partial fixes PROVED: chain-Parseval over branches (best branch |merged| ≥ ‖γ_chain‖₂);
  two-case potential lemma: Φ := ‖γ‖₁ − a₁ drops by ≥ a₂ per top-difference query REGARDLESS
  of interference. Rate: fast when 1−a₁ ≥ Φ/2; OPEN quantitative configuration = tiny-class
  swamp (a₁≈1, Φ in ~N tiny classes) when the two big chain-pairs (1,2) and (k₀,1),
  Q_{k₀}=Q₁+S, cancel each other in the balance. Candidate fixes: query 2S/reversed
  difference to break the degeneracy; ℓ₂-endgame with exception sets + discreteness;
  mixed potential Φ vs Σγ².
- SESSION 2026-08-01 (sixth): SWAMP RESOLVED (certificate-attack.md §4f) via exception-
  indicator idempotency. μ₂ mechanism PROVED: g := f·conj(e(Q₁)) = e(P−Q₁) two-valued;
  1_{A₁} = u₀ + Σc_je(D_j) exactly on the atom; 1² = 1 + third-order rigidity (system
  {0}∪{D_j}∪{D_j+D_k} separated mod Λ) ⟹ either sum-collisions (additive structure ⟹ cluster
  branch = BSG's existing target; sum-collisions ≡ parallelograms) or ALL |c_j| ≤ ε ⟹
  exception density β ≤ ε; branch-averaging keeps exception fraction non-increasing; typical-
  branch errors give β < 1/μ(A_fin) in the application regime (m < n/3) ⟹ clean final atom
  ⟹ f = ζe(Q₁) exactly, one more query finishes. NEW DEPENDENCIES: (1) Thm B hypothesis
  upgraded to 3rd-order (μ₂) / M-th-order (μ_M via g^M = const, magic = μ₈) persistent
  separation; (2) typical-branch (mean-square) error scheme now MANDATORY (crude 4^s scheme
  provably insufficient: ranks cap at n); threading alignment+typicality per round = critical
  path. Consistency: AND's own character swamp is 100% clustered (ρ=0 differences) ✓.
  (superseded same day — see below).
- SESSION 2026-08-01 (seventh) — STRATEGIC COLLAPSE (certificate-attack.md §4g), the key
  finding of the campaign: writing B.3 rigorously showed (1) under (H)(ii) chains have length
  ≤ 2 (a chain neighbor is a Sidon violation at rank 0 mod Λ) — 4-chain interference was
  phantom; (2) then all difference classes are singletons and GLOBAL exact rigidity + L4 give
  c_ic̄_j = 0 per pair: **Theorem A′ [PROVED]: separated + Sidon exact decomposition of a
  unimodular function has ≤ 1 nonzero term.** The regular branch is EMPTY for unimodular
  targets; conditional Thm B and conditional AND corollary are VACUOUS (recorded as dead end
  with salvage list: B.1/B.2, two-case potential, chain-Parseval, swamp/idempotency all
  reusable). The certificate problem IS the additive-structure problem — one branch only.
  NEW UNCONDITIONAL SKELETON (= the BSG program, now the entire game): (1) Target B″:
  quantify Theorem A′ — exact N-term unimodular decomposition forces Λ-relative additive
  energy E ≥ f(N) via balance identities (non-singleton classes must carry the mass);
  (2) BSG/Freiman: E large ⟹ few clusters (coset structure in the quadratics group);
  (3) within clusters: linear objects — exact TWXZ/Sanyal applies (exact Parseval available,
  no endgame problem); (4) assemble unconditional certificate.
- SESSION 2026-08-01 (eighth) — BSG STEP 1 DONE: **Theorem B″ (energy trichotomy) PROVED**
  (certificate-attack.md §6): any exact decomposition of unimodular f with
  2^{−R/2}‖c‖₁⁴ ≤ 1/32 satisfies (1) C₁ ≥ 1/8 (pair-level cluster mass), or (2) M ≥ 1/16
  (dominant term), or (3) E_R ≥ 1/2 (weighted R-energy over non-diagonal non-conjugate
  quadruples). Proof: first moment |1−σ| ≤ C₁ + err; second moment (1−σ)² = Σww̄G split into
  diagonal (σ²−S₄), conjugate (≥ −S₄ via depth-vector partition + L5: Ee(2D) = phase·1[d_i=d_j],
  same-depth is an equivalence relation, T = Σ_groups |Σc̃|² − Σ|c̃|²), low-rank (≥ −E_R),
  high-rank (Gauss). Sanity-checked on calibration example (¾ ≥ ½ ✓), Gauss-identity (case 1),
  Sidon (case 2 = quantitative Thm A′).
- SESSION 2026-08-01 (ninth) — BSG STEP 2 reshaped (certificate-attack.md §6b):
  COUNTEREXAMPLE kills naive "energy ⟹ metric clusters" (k-dim subspace of pairwise-high-rank
  quadratics: max energy, zero clustering; also unimodular e^{iθ(−1)^q} 2-term separated
  non-Sidon examples via classical −D ≡ D). SPAN-COST LEMMA [PROVED, trivial]: phases in a
  coset of a module generated by k quadratics ⟹ f determined by k+1 quadratics — subgroup
  energy is the CHEAPEST win (cost log N), not an enemy. Corrected target: hybrid structure
  (few translates of low-dim module + rank-balls), iterate trichotomy to exhaust weight.
  Literature confirmed: bounded-torsion PFR is a THEOREM (GGMT arXiv:2404.02244, torsion m
  ⟹ (2K)^{O(m³)} translates; our group has exponent 4 — polynomial bounds); bilinear
  Bogolyubov toolbox (Bienvenu–Lê 1711.05349, Hosseini–Lovett 1808.04965 polylog) is the
  closest rank-metric technology. Exact-collision case assemblable (dyadic weights +
  graph-BSG + GGMT) [SKETCH]. Rank-metric case = open core; THREE routes, try (iii) FIRST:
  determination-propagation — each energy quadruple determines Q_i from three phases + <R
  linear forms ⟹ small determination-matroid rank ⟹ few queries directly, NO Freiman needed
  (native to certificate; may bypass rank-metric BSG entirely).
- SESSION 2026-08-01 (tenth) — certificate-attack.md §6c: ROUTE (iii) FAILS on counting
  (per-relation linear budget Ω(R) with disjoint radicals ⟹ Ω(NR) total; sharing ≡ structure)
  — now an argument that the hybrid theorem is the NECESSARY form of Step 2. STEP 2a
  assembled [SKETCH+citations]: dyadic levels → graph-BSG (Schoen) → GGMT exponent-4 PFR →
  span-cost chunk extraction → iterate trichotomy. TWO rigor gaps: multi-level asymmetric BSG
  bookkeeping; REMAINDER RENORMALIZATION (after removing a determined chunk the remainder
  isn't unimodular — B″ needs a "unimodular minus known" variant — load-bearing design point,
  do FIRST). ECONOMICS VALIDATED on calibration function: iteration extracts x-fibers
  (doubling-1 cosets, weight 1/r, cost log r each) ⟹ total √N·polylog = true cost of F_r;
  naive global PFR is vacuous there (K ≈ r) — iterated local extraction essential.
- SESSION 2026-08-01 (eleventh) — B″-rem PROVED (certificate-attack.md §6d): determined
  chunks are CONSTANT on atoms, so rounds always face f|_A = κ + Σc_ie(Q_i), |f| ≡ 1.
  Squaring κ̄h + κh̄ + |h|² ≡ 1−|κ|² gives a five-way trichotomy: (DONE: σ small & |κ|≈1 ⟹
  §4f mechanism ⟹ exact constancy — termination built in), (0: Λ-measurable mass, cheapest),
  (1: pair mass incl. SUMS Q_i+Q_j), (2: dominant ⟹ §4f), (3: triple/quadruple energy ⟹
  extraction; triples feed the module directly). Bonus: the 2|κ|²σ diagonal forces cheap
  cases when much is determined — iteration gets easier as it progresses. Iteration loop now
  legitimate end-to-end in the exact-collision regime. REMAINING: iteration weight-vs-cost
  bookkeeping (mechanical); THE ONE RESEARCH RISK: rank-metric extraction (approximate
  collisions) — routes: Ruzsa covering by rank balls; Hosseini–Lovett rank-increment.
- SESSION 2026-08-01 (twelfth) — RANK-METRIC ATTACK I (certificate-attack.md §6e): metric
  Ruzsa covering PROVED (ball absorbs errors, approximate-ball-group formalism works); ball =
  union of ~2^{nR} compression subgroups H_U (THE difficulty, same as bilinear Bogolyubov);
  quotient trick for support-concentrated energy (mod H_{U*} collisions become exact ⟹ Step
  2a, +dim U* query cost). ENEMY CONFIGURATION found & resolved [SKETCH]: module + per-point
  noise — separated module ⟹ dead by A′-mechanism (noise only increases separation);
  clustered module ⟹ within-cluster LINEAR object of sparsity N·2^{2R₀}, determination cost
  bounded by SANYAL'S THEOREM (d=2 Fourier dimension ≤ √sparsity·log) — full circle.
  MINIMAL-SCALE STRATEGY: run everything at R₀ = 8log₂‖c‖₁+O(1) (B″/B″-rem are scale-free
  down to the error floor): per-chunk quotient cost +R₀, within-cluster Sanyal cost
  √N·2^{O(R₀)}, total Õ(√N)·poly(‖c‖₁). NEW OPEN DEPENDENCE: need ‖c‖₁ ≤ poly(N) for minimal
  exact decompositions [not known; risk register]. Residual work: (a) scale bookkeeping
  across rounds, (b) the ‖c‖₁ question.
- SESSION 2026-08-01 (thirteenth) — COEFFICIENT QUESTION (certificate-attack.md §6f):
  PROVED minimality ⟹ linearly independent phases (kill-a-coefficient argument; c unique;
  Gauss identities give dependent systems but minimal ones exclude them). λ_min formulation:
  ‖c‖₂ ≤ λ_min(G)^{−1/2}. Partial results: same-B clusters internally ORTHONORMAL;
  separated systems λ_min ≥ 1−(N−1)2^{−R/2}; Gram entries QUANTIZED ({0}∪{2^{−k/2}}) with
  pseudometric exponents — Toeplitz-chain test resists near-singularity (symbol ≥ 1/3);
  near-dependency forces Ω(1) coherent negative cross-mass ⟹ cluster/energy structure
  [SKETCH route to conjecture]. QUANTITATIVE-INDEPENDENCE CONJECTURE [OPEN]: λ_min ≥
  1/poly(N) for independent quadratic-phase systems. DECISION: certificate stated
  COEFFICIENT-QUANTIFIED: cost Õ(√N)·poly(‖c‖₁); AND application becomes the dichotomy
  "N ≥ n²/polylog OR ‖c‖₁ ≥ n^{ω(1)}" (bounded-coefficient AND bound — already new).
- SESSION 2026-08-01 (fourteenth) — PLAUSIBILITY SESSION (certificate-attack.md §6g), maximal
  information: (1) QUANTITATIVE-INDEPENDENCE CONJECTURE IS FALSE — telescoping Gauss chain
  counterexample [PROVED]: N = 3k+1 independent phases (triangular block argument),
  ‖c‖₂² ≤ 2, ‖Σc e(Q)‖₂ = 2^{−k} ⟹ λ_min ≤ 2^{−2(N−1)/3}. Ill-conditioning = nearly-contained
  Gauss dependencies; near-null image is a SINGLE phase (non-minimal rep of short object).
  (2) OPERATOR-NORM FIX [PROVED]: B″/B″-rem error terms are quadratic forms in w — op-norm
  bound gives errors N²2^{−R/2}σ, NO ‖c‖₁: intake theorems coefficient-free, R₀ = 4log₂N+O(1).
  Coefficient question made irrelevant (not answered). Replicate ℓ₂-ification in §4f
  extraction steps during verification. (3) TRUE CRITICAL QUESTION EXPOSED — SPARSITY
  INFLATION: within-cluster sparsity can reach N·2^{O(R₀)} = poly(N) exponent>1, making
  within-cluster Sanyal cost exceed Õ(√N) budget. Pure rank-0 clusters fine (cost √N·log);
  AND's own 2ⁿ expansion consistent. OPEN: can a MINIMAL decomposition contain a
  positive-weight cluster with sparsity ≫ N·polylog? NO ⟹ certificate closes; YES ⟹
  2^{O(R₀)}-corrections, recalibrate targets. Attacks: re-clustering exchange; second-level
  trichotomy within clusters at scale < R₀; counterexample hunt.
- SESSION 2026-08-01/02 (fifteenth, agents re-allowed by user then 2 of 3 wedged and were
  killed; hunter agent delivered) — certificate-attack.md §6h: VERIFIED by main session:
  Gauss-chain counterexample (k=2,3,4 exact numerics; sign-alternation correction to §6g
  description), op-norm fix (hand re-verified incl. non-Hermitian C-S), B″ numerics on
  address example. B″-rem referee still PENDING. HUNTER results: Lemma G [PROVED]: generic
  clusters exactly incompressible (compressible c = finite union of proper subspaces) ⟹
  minimality alone can't cap inflation, cap must come from unimodularity constraints; ALL
  observed minimal decompositions inflated (ratio ≥ 2); AND_{2k} pair decomposition = natural
  asymptotic candidate (1 cluster, sparsity N²); frank₃(AND₄)=4 certification running
  detached (infl_followup.py). SYNTHESIS — question sharpened from sparsity to DIMENSION:
  within-cluster cost = spectrum Fourier dimension ≤ min(m·O(R₀), n, Õ(√sparsity));
  AND-type inflated clusters have tiny dimension (harmless); whole-weight cluster =
  recursion not leaf; extremal-dimension linear objects (address) are exactly the
  quadratic-COMPRESSIBLE ones (tension with minimality). DIMENSION QUESTION (decisive):
  can a minimal decomposition have a cluster with m ≫ √N terms, general-position supports,
  dimension ≈ m·R₀, Ω(1) weight? Target: minimality+unimodularity ⟹ within-cluster
  dimension ≤ Õ(√N).
- SESSION 2026-08-02 (sixteenth) — THE INDEPENDENCE UPGRADE (certificate-attack.md §6i):
  frank₃(AND₄)=4 fully certified (detached job, then killed at user request — CPU). Star
  cluster shown to be a REAL danger configuration (rank-≤2 direction perturbations, tight
  cluster, dimension ≈ m). **Theorem A″ PROVED**: the balance argument needs only EXACT
  LINEAR INDEPENDENCE of the class-phase system {1}∪{e(D_class)} — separation was merely one
  certificate for it; a singleton class + independence ⟹ c_ic̄_j = 0. Unlocks the low-rank
  regime (Gram entries ≥ ¼, Gershgorin useless). DEATH-OR-STRUCTURE DICHOTOMY: every
  weight-carrying pair is exactly-parallelogrammed OR dependency-witnessed. Generic star
  clusters DIE (no internal collisions: distinct rank-1 summands can't cancel; distinct
  directions ⟹ independent class phases); adversary forced into shared-support structures
  that reduce dimension. REMAINING BRIDGE (= the dimension theorem, next by hand): dimension
  ≥ T ⟹ extract singleton+independent sub-configuration (A″-death) unless collision/
  dependency structure caps T ≤ Õ(√N) or compresses (vs minimality). Ingredients: (a)
  cross-cluster collision counting, (b) dependency-support lattice dimension, (c)
  compressibility tension as closer.
- SESSION 2026-08-02 (seventeenth) — certificate-attack.md §6j: (1) B″-rem REFEREE PASS DONE
  (self-referee, SOUND): class-mod-(Λ+C) bookkeeping; label-collisions across 𝒲-categories =
  exactly the collision categories; op-norm coefficient-free errors; no-collision+separated ⟹
  Σ|a_W|² = 0 ⟹ five-way statement confirmed (|κ|≈1 → DONE; |κ|≈0 → dominant). (2) SANYAL
  CLOSURE [PROVED]: re-centered cluster of radius r₀ has sparsity ≤ N2^{r₀}; unimodular-
  Sanyal (audit: Boolean-ness only via f·f̄=1) ⟹ dimension ≤ Õ(√(N·2^{r₀})): rank-0 and ALL
  constant-rank clusters (incl. star cluster, generic AND special) have dimension ≤ Õ(√N) —
  STAR CLUSTER DEAD as budget threat; chunk cost ≤ Õ(√N). (3) FINAL RESIDUAL GAP = the
  MIDDLE-RANK ANNULUS: centerless clusters of radius ω(1)..O(log N) — Sanyal inflates 2^{r₀},
  direct query costs m, sub-scale analysis blocked by error floor; scale-invariant. FINAL
  QUESTION: can Ω(1) weight sit on a centerless Θ(log N)-radius cluster in a minimal
  decomposition? Attacks: (a) A″ on annulus pairs (poly-sized independence linear algebra,
  triangular/support method); (b) BSG-inside-annulus via compression-subgroup counting
  (centerless ⟹ spread over many H_U's); (c) honest: reminiscent of intermediate-growth
  hardness. Everything else in the certificate program is now closed or assembled.
- SESSION 2026-08-02 (eighteenth) — SIEGE OF THE ANNULUS (certificate-attack.md §6k):
  (0) radius ≤ diameter trivially (any member is a center): annulus = diameter-Θ(log N)
  clusters. (1) DEPENDENCY THICKNESS LEMMA [PROVED]: exact dependency Σb_De(D)=0 ⟹
  ‖G_off‖op ≥ 1 ⟹ some participant has Gauss-neighborhood mass Σ2^{−ρ/2} ≥ 1; dyadic:
  pairwise ranks ≥ r ⟹ ≥ 2^{r/2}/O(log) participants (dependencies = decompositions of
  zero = maximally structured). (2) collision-evasion KILLED (exact Step 2a is scale-free).
  (3) dependency-evasion forces a THICKNESS CASCADE: constant-scale thickness KILLED
  (defect-support counting n^{O(1)} ≪ forced relations ⟹ concentration ⟹ quotient ⟹
  Step 2a); log-scale thickness reproduces the annulus at smaller size (thick ball =
  cluster with diam ≤ 2log(size)); informative-thickness regime is K ≥ 2^{r/2}; descent
  improves size-vs-scale ratio strictly and bottoms out at killed constant scale.
  REMAINING (= the last lemma of the certificate program): the cascade TERMINATION/
  potential argument, total extraction cost ≤ Õ(√N).
- SESSION 2026-08-02 (nineteenth) — CASCADE SESSION (certificate-attack.md §6l): three new
  PROVED lemmas: (1) STRICT SUPER-CRITICALITY: dependency needs K > 2^{ρ_min/2} strictly;
  exactly-critical equidistant configs are independent (λ_min ≥ 1/K). (2) BALL FACTORIZATION:
  e(D) = e(D₀)e(W) exactly (group structure) — cascade descends with NO error terms:
  ball dependencies ≡ dependencies among rank-≤r phases. (3) DOUBLE-COVERING LEMMA: minimal
  circuits have every character ≥2-covered (private character ⟹ coefficient dies); makes
  §6i scale-separation a theorem. (4) OVERLAP BOUND: |spec(W)∩spec(W′)| ≤
  2^{ρ+ρ′−ρ(W−W′)} — far phases overlap little, in tension with double covering.
  (5) FINAL EXTREMAL PROBLEM: can K ∈ (2^{ρ*/2}, N²] cosets of dim ~ρ*, pairwise overlap
  ≤ 2^{2r−ρ*}, doubly cover their union with vanishing signed sum? NO ⟹ cascade terminates
  ⟹ CERTIFICATE PROGRAM CLOSES; YES ⟹ annulus-counterexample route. Gauss circuits are
  mixed-scale, not annulus-type (sanity ✓). Conjecture NO for ρ* ≥ C log K via second-moment
  covered-character count vs overlap cap. Delegable + numerically probeable at small ρ*.
  NEXT: the second-moment counting attack on the extremal problem (and/or numerics).
- SESSION 2026-08-02 (twentieth; AUTHOR DIRECTIVE: no scripts, reasoning only — see
  the no-scripts directive) — certificate-attack.md §6m: (1) plain second-moment count
  VACUOUS at r ≈ ρ* (honest negative). (2) PROJECTION IDENTITY [PROVED]: b = −G_off·b for
  circuits; nonvanishing-row lemma: some row has ≥ 2^{ρ*/2} nonzero Gram entries (alignment
  structure forced). (3) CONSTRUCTIBLE CIRCUITS EXPONENTIALLY SUPER-CRITICAL [PROVED]:
  q ↦ e(q) homomorphism ⟹ subspace circuits = deficient-image characters; equidistribution
  ⟹ full image for k < ρ*/2; deficiency needs k > n ⟹ K > 2^n ≫ N² — excluded from annulus
  budget. (4) THE CONSTANTS GAME [PROVED reduction]: C = 4 clustering scale + budget K ≤ N²
  ⟹ program CLOSES iff CIRCUIT-EXPONENT QUESTION: min circuit size ≥ 2^{(1/2+ε)ρ*} for some
  fixed ε > 0 (any sliver of the exponential gap 2^{ρ*/2}..2^n suffices). (5) G² route:
  square-root cancellation in Gauss-phase sums ⟹ exponent 2/3 (ε = 1/6); adversarial phase
  alignment = exact structure (death-or-structure one level deeper).
- SESSION 2026-08-02 (twenty-first) — HOMOGENEOUS BREAKTHROUGH (certificate-attack.md §6n):
  (1) trace re-derivation of super-criticality [PROVED]. (2) vanishing-entries route: row
  alignment ≤ K^{1−c} ⟹ exponent 1/(2−c) [PROVED conditional]; but all-homogeneous configs
  are fully aligned — route can't close homogeneous case. (3) HOMOGENEOUS CIRCUITS = K-sparse
  character combo vanishing on image(Φ) [PROVED via q↦(−1)^q homomorphism]. (4) L3
  uncertainty ⟹ image misses ≥ 2^k/K values ⟹ unattained value forces T(V) =
  Σ2^{−rank(λ·W)/2} ≥ 1 ⟹ SPAN of any homogeneous circuit is rank-metrically THICK
  [PROVED — Thickness Lemma re-proved at span level via uncertainty+equidistribution].
  (5) thick span ⟹ (compression-space structure [GAP-α]) low-rank part on common O(r)-dim
  support ⟹ quotient by H_U at cost O(log N) ⟹ T < 1 in quotient ⟹ full image ⟹ dependency
  DIES ⟹ homogeneous circuits are EXTRACTABLE (better than impossible — dependency-evasion
  terminates in extraction like every other siege route). REMAINING TASK LIST (complete):
  [GAP-α] F₂ compression-structure theorem (cite or prove); [GAP-β] non-homogeneous branch
  (affine/depth parts; alignment-vanishing + routes 3–5 combine); [GAP-γ] final assembly
  (thread extraction through cascade bookkeeping; state the certificate theorem).
  NEXT: GAP-α.
- ORIGINAL PLAN (2026-08-01, superseded by the above progress): attack the certificate lemma via an
  adaptive dichotomy argument. Key insight: level-set restriction is cheap —
  1[Q₀=v] = ¼Σ_λ ω₄^{−λv} e(λQ₀) reduces everything to twisted Gauss sums over pencils, so the
  obstruction is regularity of the data, not a missing operation (third convergence on the same
  crux). Steps: (1) define the level-set query procedure precisely (b-space bookkeeping);
  (2) write the two branches per round — cluster branch (low-rank differences vs queried pencil
  span → cluster-theorem merge) and regular branch (separated-systems theorem → Sanyal
  accounting); (3) THE NEW WORK: a potential function decreasing in both branches (hybrid of
  Sanyal's class count and cluster sparsity cost); (4) test on AND, success = beat the n/2
  Chevalley–Warning bound. Affine-only methods cap at linear because a merge costs ~R/2
  codimension; level-set queries cost 1 query per merge — right economics.
- Numerics-only (not in tex): conjectured max_Q|⟨e(P_T),e(Q)⟩| = cos(π/8)^n (vs proved (3/4)^{n/4}).
- OPUS5 BRANCH (2026-08-02, git branch `opus5`, working file certificate-attack.md Part II §7):
  ★ BREAKTHROUGH §7.12–7.13 — THE AUTOCORRELATION REDUCTION. Absorb constants into c_i so each
  phase p_i = e(Q_i) has p_i⁴ = 1; let Γ = ⟨p_i⟩ (finite abelian, exponent 4) and C: Γ → C,
  C(p_i) = c_i. Then |f|² = 1 ⟺ autocorrelation R_C = δ_1 + λ with λ in the dependency space,
  and λ̂ vanishes on the evaluation set E = {ξ_z: z ∈ F₂ⁿ} ⊆ Γ̂ (ξ_z(g) := g(z)). Hence
  UNCONDITIONALLY |Ĉ| ≡ 1 on E, and the CERTIFICATE LEMMA ⟺ "sparsity-vs-dimension for
  functions flat on a generating subset E": rank(Γ) ≤ Õ(√N) where N = |supp C|. If the class
  system is INDEPENDENT then λ = 0, Ĉ is flat everywhere, and the statement is exactly
  SANYAL'S THEOREM on the dual group ⟹ certificate lemma PROVED in that branch ⟹
  Cor 7.12.1: any decomposition of the AND-phase with independent class system has
  N ≥ Ω(n²/log²n) — first super-linear QUP bound under a nontrivial hypothesis. Needs
  Theorem S₄ = Sanyal over Z₄ for unimodular functions (§7.14): proof plan assembled from
  parts already owned (L3 uncertainty on any abelian group; L4 balance; Fable's four-branch
  merge arithmetic; Sanyal amortization) — in the LINEAR setting all Part-I error terms vanish.
  Also §7.11 Theorem H (coset rigidity, m ≤ h) = special case, address function extremal.
  NO-GOS PROVED: §7.1 GAP-α false (diagonal space); §7.3 B″ energy is at the trivial threshold
  ⟹ can never feed BSG (kills §6c Step 2a as designed); §7.6 flat-RHS false; §7.10 Gram-level
  arguments cap at 1.5n. NEW UPPER BOUND §7.8: frank₃(δ_{0ⁿ}) ≤ 4^{n/3} = 2^{0.667n} via
  1[|z|=0] = ¼Σ_a i^{a|z|} on blocks of 3 (weights 0..3 = distinct residues mod 4); b=3 optimal
  because a single quadratic isolates a point only for b ≤ 3 (CW-nc divisibility).
  §7.9 calibration: certificate lemma ⟹ super-linear QUP, so unconditional proof is as hard as
  a known open problem. NEXT: write Theorem S₄ in full; then the dependent branch (λ ≠ 0),
  where §6l strict super-criticality forces the participating differences into a rank-metric
  ball of radius O(log N).
- OPUS5 HEADLINE (2026-08-02): ★ THEOREM SS (certificate-attack.md §7.19, unconditional):
  for δ = Σ_{p∈A}C(p)p with Γ = ⟨A⟩ and syndrome map σ(z) = ξ_z (ξ_z(g) = g(z)), E = im σ
  (= #cells): N ≥ |Γ|/(|Γ|−|E|+1); if σ is SURJECTIVE then Ĉ is supported on one point, so C
  is a character of Γ and N = |Γ| ≥ 2^{rank Γ} ≥ 2^{n/3} (2^{n/2} classical) — i.e. HATAMI'S
  CONJECTURE HOLDS for all syndrome-surjective decompositions. Proof = Donoho–Stark
  uncertainty principle on Γ + "δ vanishes off x₀ ⟹ Ĉ vanishes on E∖{ξ_{x₀}}". Tight on BOTH
  known constructions (characters: |Γ|=2ⁿ; blocks-of-3: |Γ|=4^{n/3}); verified by hand on
  n=1,2,3 incl. the deficient n=2 case (N=3<|Γ|=4 because syndrome i³ is unattained).
  Remaining escape for a small decomposition: syndrome-DEFICIENT *and* circuit-carrying
  (deficiency ⟹ rank-metric thickness by Parseval: #missed ≤ |Γ|Σ_{g≠1}2^{−ρ(g)}).
- OPUS5 SHARPENING (2026-08-02, §7.22): CORRECTED my own upper bound — the folklore bound for
  AND is 2^{n/2} (pairwise trick: 1[x_ax_b=1] = (1−(−1)^{x_ax_b})/2, product over n/2 pairs),
  strictly better than the 4^{n/3} I had reported (GK's bound is for the smaller Z₄-CHARACTER
  dictionary, where the pairwise trick is unavailable). Also frank₃(δ₂) = 2 not 3 (q = z₁z₂+z₁+z₂
  has 00 as unique zero). With this, Theorem SS becomes SHARP: for classical phases Γ ≅ F₂^k with
  k ≥ n/2 (Lovett CW), so a syndrome-SURJECTIVE decomposition has N = |Γ| = 2^k ≥ 2^{n/2} =
  exactly the best construction ⟹ **the QUP is solved, with the sharp constant, for all
  syndrome-surjective decompositions**. SS is tight on all four known constructions (characters
  2ⁿ; pairwise 2^{n/2}; blocks-of-3 4^{n/3}; n=2 single quadratic 2) — all of which are
  surjective. Hence: **Hatami's conjecture ⟺ no syndrome-DEFICIENT system beats 2^{n/2}**.
  Also proved: frank₃(δ) ≤ min #cells over isolating systems, and minimality ⟹ N ≤ #cells; the
  LP over the dictionary (classical: 1 syndrome-bit per 2 CW-degrees; nonclassical: 2 bits per 3)
  gives optimum 2^{n/2} = the folklore construction, so any improvement needs deficiency.
- FABLE REVIEW + CONTINUATION (2026-08-02, branch `fable`, certificate-attack.md Part III §8):
  Reviewed all of opus5 Part II by hand. CONFIRMED: §7.1 (GAP-α false — my §6n.5 was wrong),
  §7.2, §7.3 (BSG no-go), §7.5, §7.11, §7.12–7.13 (autocorrelation reduction — every convention
  checked), §7.15, §7.17, §7.19 Theorem SS (+examples), §7.21.1–3, §7.22 (2^{n/2} folklore,
  frank₃(δ₂)=2, N ≤ #cells). FLAGS: F1 §7.10 barrier is heuristic (realizability of (G,w) at
  N≈1.5n not shown); F2 (H1) must hold for the SYMMETRIZED system A ∪ A^{-1}; F3 §7.22 LP
  optimality is a sketch; F4 §7.21.4 counterexample abstract; F5 §7.14 superseded. Merged
  opus5 → fable (--no-ff, f22391c). NEW: **Theorem DT [PROVED]**: either N ≥ |Γ|/2 or
  T = Σ_{g≠1}2^{−ρ(g)} ≥ 1/(2N) — combining SS with the missed-syndrome Parseval bound.
  Corollary DT1: unconditional dichotomy — N ≥ 2^{n/3−1} (2^{n/2−1} classical) OR Γ is a
  (1/2N)-thick subgroup with rank ≥ n/3. THE QUP's FINAL FORM = THICK-SUBGROUP QUESTION:
  classify thick Γ (diagonal-type → transfer Ghasemi–Kopparty covering bound; compression-type
  → quotient+recursion; mixed → open) and show deficiency can't beat 2^{n/2}. NEXT: (i) the
  diagonal branch via GK's support-sum argument, (ii) compression-branch recursion bookkeeping,
  (iii) mixed-type structure. No scripts (standing directive); agents allowed.
- QUANTUM PIVOT (2026-08-02, fable, certificate-attack.md §9): target = superpolynomial
  χ(T^⊗n) in the WEAK sense (n^{ω(1)}, e.g. 2^{log²n}); ladder runs through n^{2+ε} (open).
  §9.1 P1 DOWNGRADED (self-correction): χ_full = frank₃(e(P_T)); SS is delta-specific (gives
  nothing for unimodular targets — my surjective-exponential claim was wrong); Thm 8 regime
  empty (A′); independent branch caps at Ω̃(n²) via rank ceiling (rank₃ ≤ n; known
  constructions have rank(Γ) = Θ(n)); Hermitian trick unavailable (e(P_T) not real) so
  complex-Sanyal genuinely needed there. Full-support model = same n² wall; its value =
  structural/qudit Ω̃(n²) route. §9.2 PROJECTION NO-GO [PROVED]: partial stabilizer
  projections of a product target factorize to scalar·T^{rest} — no target diversity;
  gain-per-scale must become PROFILE-MATCHING rigidity (parent family must reproduce the whole
  stabilizer-fidelity profile). §9.3 the surviving route past n²: EXPLICIT-DESIGN COUNTING —
  derandomize MT: explicit test family 𝒯 of stabilizer projections, profile vectors, χ-fold
  sumset covering count, spread certified by our Gram/rigidity theorems instead of Haar.
  NEXT: (C) develop the 𝒯-restricted counting lemma; (A) bankable structural n² write-up.
- OPUS5 SESSION 2026-08-02 (branch opus5, merged fable first; certificate-attack.md Part IV
  §10): attacked the Needed Theorem (S_p/S₄) and SUPERSEDED IT. ★ Theorem X [PROVED,
  unconditional]: for a magic phase f = e(P) = Σc_i p_i, with σ = ‖c‖₂² and ε = max_Q
  |⟨e(P),e(Q)⟩| (≤ (3/4)^{n/4} for p=2 by Lab22 Prop 4.2, 2^{−c_p n} all primes):
  **N·σ ≥ ε^{−2}**, equivalently N ≥ λ_min(G)ε^{−2}. Proof: 1 = Σc_i⟨p_i,f⟩ + Cauchy–Schwarz.
  ★ Theorem X1: class-independence (H1) ⟹ R_C = δ₁ ⟹ σ = 1 ⟹ **N ≥ (4/3)^{n/2}**, EXPONENTIAL,
  all prime dimensions — replaces the paper's conditional Ω̃(n²) and supersedes Note 1's Thm 8
  (separation ⟹ (H1), so weaker hypothesis, same conclusion). No Sanyal/S_p input needed ⟹ the
  whole fold-count programme is unnecessary for magic phases (still relevant for AND, which has
  no correlation bound). ★ Theorem X2: exact formula **σ = (|E| + M)/|Γ|** where E = syndrome
  set (#cells) and M = off-syndrome Fourier mass ⟹ syndrome SURJECTIVITY ⟹ σ=1 ⟹ exponential;
  generally N ≥ ε^{−2}|Γ|/(|E|+M). Three coefficient-free sufficient hypotheses now: (H1),
  (SURJ), M = O(|Γ|). Honest ceiling: λ_min ≤ Nε² is FORCED (equivalent to Thm X), and the
  chain gives λ_min ≤ 2^{−2N/3}, so the unconditional σ-route caps at N = Θ(n). Failed
  removal attempts recorded (§10.7): random-subspace restriction (surjectivity needs
  |Γ_V| ≤ 2^m, fails for N > m/2), U³-duality (gives only Nσ ≥ (4/3)^{n/4}), intrinsic σ
  bounds (equivalent to Thm X). Paper note2/structural-magic.tex REWRITTEN around X/X1/X2,
  7pp, compiles clean. Fold-count work kept in §10.4 for the AND line (drop ≥ W(γ)/2;
  everything reduces to the POPULAR-DIRECTION question: must a perfect-autocorrelation support
  have a direction with paired mass Ω(1)? — verified for chirps (W = A/2) and the address
  function (W ≈ 1, A = √s, matching TWXZ's O(A) folds)).
- OPUS5 2026-08-02 (later): ‖c‖₂ attack (§10.9–10.11). Lemma NT [PROVED]: σ ≥ 2 ⟹ system is
  rank-metrically thick (c/‖c‖₂ near-null ⟹ ‖G_off‖op ≥ 1−1/σ ⟹ row sum). ★ THEOREM T
  [PROVED, settles the thickness question]: EVERY decomposition with N < ε^{−2}/2 is thick,
  with row sum ≥ 1−Nε² = 1−o(1). Hence the σ/thickness dichotomy is CIRCULAR — its non-thick
  branch is empty below the exponential threshold, so proving non-thickness ≡ proving the
  exponential bound. Verified on all known decompositions (characters: all differences rank 0;
  block-of-3: row sums 2.707^{n/3}). Also recorded: frank₃(e(P_T)) ≤ 4^{n/3} = 2^{0.667n}
  (blocks of 3 via the four phases i^{a|x_B|}; two-qubit blocks give the weaker 3^{n/2}).
  Failed routes with proofs of failure: near-null avoidance (equivalent to Thm X);
  algebraic/Cramer (Galois conjugates of Gram entries have EQUAL modulus since σ(e(Q)) = e(kQ),
  B(kQ)=B(Q) for odd k — but norm bounds still give only σ ≤ 2^{O(nN)}); sparse-polynomial
  Remez/Nazarov (σ ≤ 1 + (C|Γ|/|E|)^{2N}, exponential-in-N constant unavoidable);
  cluster/separation (recovers folklore). VERDICT: second-order/Gram-based methods are now
  provably closed for this problem; an unconditional bound needs an invariant sensitive to the
  target beyond its correlation profile ε.
- FABLE REVIEW OF OPUS5 PART IV (2026-08-02, branch `fable`, merged a5e36c5; §12): all of
  §§10–11 re-derived by hand and CONFIRMED — Theorem X (N·σ ≥ ε^{−2}), X1 ((H1) ⟹ σ=1 ⟹
  N ≥ (4/3)^{n/2}, all primes), X2 (σ = (|E|+M)/|Γ|, surjectivity ⟹ σ=1), Lemma NT, Theorem T
  (thickness forced ⟹ that dichotomy is circular), and the Lucas reduction. NEW CHECK Opus did
  not do: **(H1) is NOT vacuous and is compatible with thickness** — the character expansion of
  e(P_T) has all differences = characters (linearly independent ⟹ (H1) holds) while being
  maximally thick, and X1 correctly gives N ≥ (4/3)^{n/2} vs the actual 2ⁿ. So Theorem T does
  not empty X1. ADDITION §12.1 [PROVED]: (H1) fails only if two difference phases lie within
  twisted rank 4log₂N (strict super-criticality + ≤ N² participants) — (H1) is a genericity
  condition on the DIFFERENCE system, orthogonal to thickness of the phase system.
  Current headline: conditional EXPONENTIAL lower bound for magic phases in the full-support
  model, all prime dimensions, under either (H1) or syndrome surjectivity; paper
  note2/structural-magic.tex (8pp, compiles clean). S_p/fold-count programme is superseded for
  magic phases (still the right tool for AND).

- CAMPAIGN 2026-08-02/03 (fable, multi-agent): new-approaches search; closed by stop order.
  Full record in campaign-registry.md. Outcome: frank3(F_4) <= 6 hence frank3(F_n) <= 6^{n/4}
  (new record upper bound); exact values frank3(F_1..F_3) = 2,3,4; STAIRCASE and RELFAC
  reduction programs with finite isolated gaps; ~12 barrier theorems closing method families.

- SESSION 2026-08-04 (Fable 5, successor session) — STAIRCASE pivot resolved:
  r(5) ∈ {6, 8} (staircase-r5.md, Theorem R5). Reconstructed the r(n) system
  from the registry (symmetric matrices are load-bearing: asymmetric relaxation
  has a 2-family at n = 3, cyclic + zero); re-derived matchings determinant,
  parity, product bound, case split. All three diagonal patterns for 4-families
  at n = 5 killed: (i) one line; (ii) all supports s = 1..5 via determined
  difference matrix + even-multiplicity top cancellation; (iii) all ten
  S₅ × GL₂ orbits of 2-flats via the compact top-constraint form
  (Q_φ-bilinear over disjoint edge pairs) and the symmetric-representability
  criterion (SYM) for orbits with a type-0 vertex. Every kill uses only
  |T| ≤ 3 + C_{[5]}; |T| = 4 never needed. Mid-session: two algebra slips at
  O7 caught by an explicit core example (logged in file); corrected machinery
  then killed O5–O7 uniformly. First strict growth r(4) = 4 < r(5) confirms
  the prover/refuter convergent pivot in the growth direction; conjecture
  r(n) = 2^{⌈n/2⌉} remains open (6 vs 8 at n = 5 undecided). Pending: one
  independent verification pass; optional sanctioned SAT sanity check.

- SESSION 2026-08-04 (Fable 5, cont.) — r(5) = 6 DECIDED, conjecture refuted:
  owner sanctioned a machine campaign ("next computational steps"). (1) Theorem
  R5 verified twice independently: affine-space check over all 1024 diagonal
  configs (machine/r5_verify.c, C_{[5]} ≡ 0 on the |T| ≤ 3 space everywhere),
  and SAT exhaustion including |T| = 4 (machine/family_sat.py, all UNSAT;
  encoder controls reproduce r(3) = r(4) = 4 and the odd-n N = 2 kill).
  (2) 6-family search at n = 5: 2²⁰ diagonal configs reduce to 86 canonical
  orbits (machine/canon.c); SAT hit at orbit 17, diagonals (0,0,e₁,e₁,e₂,e₂).
  Explicit witness in staircase-r5.md §7.2, verified against the original
  definition by two independent implementations (bit-level + sympy exact).
  So r(5) = 6 (Theorem R6): lower from R5, upper from witness. The refuter's
  conjecture r(n) = 2^{⌈n/2⌉} is FALSE; all known values r(1..5) = 2,2,4,4,6
  fit r(n) = 2⌈n/2⌉ (linear). Program reorientation: linear r(n) would cap
  the plain staircase route at linear bounds; next pivot is r(6) = 6 vs 8
  (orbit enumeration at n = 6 running). r(2) = 2 settled en passant.

- SESSION 2026-08-04 (Fable 5, cont.) — r(6) = 6: staircase-r6.md. Upper:
  zero-diagonal 6-family at n = 6 (SAT, first of 218 orbits; sympy-verified).
  Lower: no 4-family at n = 6, exhaustive over 23 diagonal orbits: 16 by
  bitsliced enumeration (machine/kill4.c, also re-verifies R5 at n = 5 a third
  way), 6 sharded at free dim 35, and the zero-diagonal orbit (free 45) by the
  D₀ reduction (machine/zero6.c, validated on the n = 4 count 129024). The
  zero-diag case reduces analytically to a Pfaffian additivity lemma
  (local mixed-pm orthogonality on 4-sets ⟹ Pf₆ additive), machine-true,
  no degree-≤1 certificate (machine/cert.py); hand proof open. Data now
  r(1..6) = 2,2,4,4,6,6 = 2⌈n/2⌉ throughout. SAT abandoned for exclusions
  (XOR Tseitin UNSAT instances are resolution-hard; one run wedged >25 min
  and was killed). Next: r(7) data point (8-family search needs anfgen
  table); mathematical pivot to derived variants / RELFAC since linear r(n)
  caps the plain staircase route.

- SESSION 2026-08-04 (Fable 5, cont.) — r(7) ≤ 8: staircase-r7.md. Explicit
  8-family at n = 7, diagonals (0,0,e₁,e₁,e₂,e₂,e₃,e₃) (budgeted SAT over
  structured paired-diagonal candidates, C ANF table; witness verified twice).
  Beats product bound 12; matches linear prediction. 4-family exclusion at
  n = 7 NOT run (free dims 38/48 after linear elimination, ~230 core-hours;
  zero-diag orbit dies analytically). Doubling identity isolated:
  det(M+E_ab+X)+det(M+X) = minor on complement of {a,b}; gives r(n) ≤ 2r(n−2)
  (product bound reproved); additive 2⌈n/2⌉ construction still open. Next
  theorem targets: no-4-family for all n ≥ 5 (R5 mechanism + D₀/Pfaffian
  machinery); closed-form linear-size families.

- SESSION 2026-08-04 (Fable 5, cont.) — n=7 4-family exclusion mostly done:
  orbits 2-8 ((0,0,d,d) two-pair patterns, free dim 48) killed in seconds by
  the pair-substituted affine method (machine/kill4p.c): M2=M1+U, M4=M3+U;
  substituted constraints that become affine are harvested as rows; feasible
  U count = 0 for ALL 2^21 U in every orbit, at n=5 and n=7 alike (n=4
  control reproduces 129024). Orbit 1 analytic. Remaining 23 orbits (free 38)
  running on remote box UNATCO (qLDPC search stopped with owner permission,
  results preserved; 184 sharded kill4 jobs, resume-safe runner + watchloop
  under ~/work/k74/). If all return 0: r(7) in {6,8}. Local N=6 hunt at n=7
  continues (all UNKNOWNs so far). New conjecture: two-pair case dies at the
  substituted affine level for every odd n.

- SESSION 2026-08-05 (Fable 5, cont.) — PAIR RIGIDITY THEOREM proved for all
  odd n (staircase-pair-rigidity.md; paper Theorem 5.4 with proof + figure).
  Route: kill4p cert mode extracted the inconsistency certificates for the
  (0,0,d,d) exclusions; every certificate was the substituted top constraint
  ALONE, at n = 5 and n = 7, sparse and full-support d alike. Read off and
  generalized: T3 classifies U (cut delta(A) inside supp d + W joined to all
  of supp d); pair-sum identity turns C_[n] into a polynomial whose
  coefficients count matchings covering W; parity argument (w>=2: factor w!;
  w=1: two cancelling terms; w=0: m(a,b) odd for a+b odd) shows all
  coefficients even, so C_[n] = 0 != 1. Parity facts brute-verified before
  commit. Consequence: the two-pair case of no-4-family closed for ALL odd n;
  remaining family for a general theorem: 2-flat diagonal patterns. Paper
  draft (paper/rn-note.tex, 9pp): values, witnesses appendix, doubling
  identity, R5 outline, methodology + epistemic status, pair rigidity
  theorem, Pfaffian additivity conjecture, open problems. r(8) assessed:
  deciding it needs a 6-family exclusion at free dim >= 84, ~2^46 times the
  n=7 campaign; hardware (boxes, GPUs) buys linear factors against an
  exponential wall, so only structural reductions can open it.

- SESSION 2026-08-05 (Fable 5, cont.) — n=7 EXCLUSION COMPLETE: all 184
  shards on UNATCO returned zero solutions; with orbit 1 analytic and
  orbits 2-8 under the pair rigidity theorem, no 4-family at n = 7. So
  r(7) in {6, 8}; table r(1..7) = 2,2,4,4,6,6,{6,8}, linear formula intact.
  Solution-set program: minimal classes computed (n=3: 1 class, weight 2;
  n=4: 1 class, weight 4, a 2-FLAT; n=5: 16 classes, weight 10,
  pair-telescopes); phase change flats->pairs at n=5 explains why
  2^ceil(n/2) fit n<=4 exactly. n=7 minimal-weight descent inconclusive
  (budget UNKNOWNs); next: ansatz-constrained search + the queued lift
  experiment (owner-approved) + degree-3 additivity certificate on the
  freed box. Box now idle; owner may want the qLDPC search restarted.

- SESSION 2026-08-06/07 (Fable 5, overnight) — r(8) WITNESS + r_der
  reconstruction begun. (1) n=8 zero-diagonal 8-family found by a 12-instance
  clause-shuffled SAT fleet on UNATCO (~7h), independently sympy-verified:
  r(8) <= 8; the witness is necessarily non-flat (8 = 2^3), so the linear
  formula survives its mechanism-separation stress test; fleet stopped, box
  idle; paper updated. (2) Lift experiment: minimal skeletons at n=4,5 do NOT
  lift to exact omega_8 decompositions (inconsistent over Q(omega_8)):
  frank_3 hardness is phase-level, invisible mod 2. (3) The tempting
  "exhaustive lift-check decides (H4)" shortcut was invalidated by an odd-N
  counterexample (frank_3(F_2) = 3 vs even-only r-families) BEFORE any sweep
  ran; correction committed. (4) r_der reconstruction log entries 1-4:
  squaring/level structure; n=1 ledger = monic Z[i] quadratic (verified
  against the known decomposition); n=2 solved completely (exactly 4
  decompositions = 3-subsets of the swap-symmetric sub-dictionary;
  frank_3(F_2) = 3 is a symmetric-subspace dimension); 2-term exclusion
  re-verified (0 of 28 pairs) with the lambda-adic valuation mechanism
  identified (lambda = 1 - omega_8; v(omega_8 alpha - 1) = 1 vs
  v(mu - 1) in {2,4}). Next: composition at n=3 (the cascade, depth m*).

- SESSION 2026-08-07 (Fable 5) — ★ (H4) RESOLVED: frank_3(F_4) >= 5
  (h4-theorem.md). Route: entry-5 dimension analysis identified (H4) as the
  point where the symmetric mechanism exhausts; exhaustive classification
  showed F_3 has a UNIQUE 4-term decomposition (the symmetric one; 1 of
  635,376 supports; robustness rerun at 1e-5 confirmed); restriction
  argument (coordinate-by-coordinate, merging excluded by frank_3(F_3)=4)
  forces any 4-term F_4 decomposition into the symmetric sub-dictionary;
  exact span check shows F_4 is not in it. Ledger now
  frank_3(F_1..F_4) = 2, 3, 4, {5,6}. The growth engine's gate is open;
  central question: does the restriction+uniqueness+span template iterate
  (uniqueness of minimal decompositions at n = 4 would feed n = 5, etc.)?

- SESSION 2026-08-07 (Fable 5, cont.) — ★★ frank_3(F_4) = 6 EXACTLY
  (frank34-theorem.md). Restriction-compatibility sweep over the sound
  266-classification: 3208 survivors, ZERO admit all-nonzero exact
  solutions; with the known 6-term witness, the value is 6. Ledger
  2, 3, 4, 6: jump of 2 where the symmetric mechanism dies; 6^{n/4} upper
  bound TIGHT at n = 4; growth exceeds the engine's (4/3) rate at this
  step. Template has closed two rungs; next rung (frank_3(F_5) via 6-term
  census at n = 3, C(64,6) = 74M) is compute-bound.

- SESSION 2026-08-08 (Fable 5) — DICTIONARY ERRATUM + CORRECTED RESULT.
  Self-check found that my frank_3 dictionary omitted linear terms in q
  (2^n too small; (-1)^{z_1} absent). Retracted frank_3(F_4) >= 5 and = 6;
  stopped the census built on them. Materiality: 120/121 sampled
  decompositions used the omitted terms, and the corrected 4-term census of
  F_3 over the true 512-term dictionary has 1368 members versus 1 before,
  which killed the retracted proof's uniqueness mechanism outright.
  REDONE: frank_3(F_4) >= 5 restored (frank34-corrected.md) by a
  uniqueness-free argument: restrictions of a 4-term F_4 decomposition are 4
  distinct census members (mergers impossible since frank_3(F_3) = 4);
  1368 anchors x 32^4 lifts, 760 survivors, zero exact over Q(omega_8).
  Independently verified on a different anchor coordinate; the identical
  per-shard counts with differing sets are forced by S_4-symmetry of the
  survivor condition. Status: frank_3(F_4) in {5,6}; the = 6 rung stays
  retracted and unscheduled (needs the 5-term census, C(512,5) = 2.9e11).

- SESSION 2026-08-09 (Fable 5) — frank_3(F_4) >= 6 PROVED over the true
  dictionary (frank34-final.md). Route: 5-term census of F_3 rewritten in C
  (incremental Gram-Schmidt) turned a 6-day job into 2h, giving 282,767
  members; restriction sweep 282,767 x 32^5 with pair-cooccurrence pruning
  gave 85,174 survivors; exact Q(omega_8) arithmetic killed all of them.
  Second bug of the campaign caught en route: excl5 used a different n=3
  index field-order than the census generators, voiding a first run that
  had reported the same conclusion for no reason. Both consumers now
  self-validate at startup, and a POSITIVE control confirms the checker
  recognises a genuine decomposition (residual 0) while F_4 sits at 1.165
  with min-over-20k-survivors 0.433. Value: frank_3(F_4) = 6 modulo the
  registry's inherited <= 6; self-contained range {6,7,8}. Ledger
  2, 3, 4, 6. NOTE: this does not advance the quasi-polynomial goal; it
  settles one finite value and closes the (H4) frontier the earlier
  campaign left open.
  UPDATE same session: upper bound closed too. Local search over 6-subsets
  found an explicit 6-term decomposition of F_4, verified exactly in
  Q(sqrt2,i) at all 16 points with all coefficients nonzero. So
  frank_3(F_4) = 6 is now fully self-contained, and frank_3(F_n) <= 6^{n/4}
  is confirmed tight at n = 4. Ledger 2, 3, 4, 6 complete.
  F_5 UPPER-BOUND LINE OPENED AND CLOSED same session: any k <= 9 at n = 5
  would beat the 6^{1/4} record rate. Local search found nothing at k = 8, 9,
  but the positive control (k = 12, where tensoring guarantees a solution)
  ALSO failed, so the searcher is too weak at a 1M-term dictionary and the
  nulls are uninformative. Line closed per pre-commitment rather than
  reported as "no improvement". Byproduct: explicit verified 12-term
  decomposition of F_5 (rate 12^{1/5}, worse than the record, so not an
  improvement). frank_3(F_5) <= 9 remains the concrete open target; a
  serious attempt needs seeded annealing or an algebraic encoding, and
  should reproduce the k = 12 control first as a qualification test.

- SESSION 2026-08-11 (Fable 5, main) — REDIRECTION + DEFICIENT CASE OPENED
  (certificate-attack.md Part VI §13). Owner directive: general asymptotic
  lower bounds only; no more finite frank_3 values (target confirmed:
  frank_3 asymptotics, not chi). Since Theorem SS is sharp on every known
  construction and all are syndrome-surjective (§7.22), the whole remaining
  QUP is the deficient case. New results, all by hand: D1 exact
  reformulation (deficient QUP = sparsest function on Gamma with spectrum in
  the missed set + trivial character; isolation is forced); D2 the attained
  syndrome set always generates the dual; ★ D3 SELF-DEFEATING EXTREMALS:
  any decomposition attaining the uncertainty bound with equality has
  supp C = full coset of a subgroup (hand proof of the DS equality case),
  but supp C generates Gamma, so |Gamma| <= 4N — extremal-rate deficiency
  savings are capped at factor 4 and unavailable below the exponential
  regime (the §7.21.4 counterexample is exactly this mechanism, obeying the
  cap); D4 spectral coset-covering bound N >= |Gamma|/(t|H|) — savings
  require spectral spread; D5 the syndrome map is quadratic (bi-additive
  twist beta into the dual; beta = 1 ⟹ coset-structured E ⟹ D4 applies:
  deficiency is carried by the bilinear twist). NEW NAMED TARGET (DS-STAB):
  stability of the uncertainty extremal — bounded-ratio N(D+1) <= λ|Gamma|
  forces O_λ(1)-coset structure of supp C? YES ⟹ Hatami for AND up to
  2^{o(n)} via the D3 generation argument; NO ⟹ the counterexample is a
  new deficient-construction candidate. §13.7: compression branch recurses
  onto the low-rank subgroup via D4 (one ℓ¹-tail caveat). Next: DS-STAB
  over F_2^k by the polynomial method; single-scale recursion; GK transfer.

- SESSION 2026-08-11 (Fable 5, cont.) — SOLVING ATTEMPT on the general bound
  (certificate-attack.md §15). Owner asked for a direct attempt. Result: NOT
  solved; two new theorems, both proved by hand, each currently capped at
  linear. (1) ★ Theorem D6 (normal form): every decomposition is a
  character-modulated lift of a PRIMITIVE decomposition on a quadratic cell —
  supp C is always a union of full cosets of K = (spectral group)^perp,
  N = s_Q·|K| exactly, and the quotient problem is the same problem on the
  cell Cell_K(x_0) with spectral ratios generating the full dual. All
  deficiency savings are subgroup passes; the coset half of (DS-STAB) is
  automatic; the open core is a lower bound on the primitive size s_Q
  (generation gives only rank — linear). (2) ★★ Theorem V (λ-adic forced
  denominators), the sign-problem-inspired invariant: coefficients are WLOG
  in Q(i); with λ = 1−i, every exact decomposition of δ has
  min v_λ(c_i) ≤ −2log₂(n/3) (classical: −2log₂(n/2)), proved via a
  carry-weight lemma (digit-monomials of an N-term sum with m factors sit at
  layer ≥ 2log₂m; e_{2^t} carries cost exactly 2t layers). Byproduct: N ≥ n/2
  (classical) re-derived with NO Chevalley–Warning input — the sharp Lovett
  constant from pure 2-adic carry algebra; μ₄ gives n/3 matching CW-nc.
  v_λ is not a function of the correlation profile, so §10.11's closure does
  not apply — first post-closure invariant with a proved consequence. Magic
  phase: digit degrees cap at 4 (Lucas), so the tool bites only for δ/AND.
  Levers identified for superlinear: (λ1) count the FULL vanishing hierarchy
  at layers 1..V−1 against digit freedoms (Theorem V uses only the top
  layer); (λ2) prove the cell version so it composes with the D6 recursion.

- SESSION 2026-08-11 (Fable 5, cont. 2) — HIERARCHY COUNTED, THEOREM V
  UPGRADED TO LINEAR AND TIGHT (certificate-attack.md §16). Lever (λ1)
  executed in the classical case via the linearization (−1)^q = 1 − 2q:
  a decomposition is an INTEGER identity Σaᵢqᵢ = A − Bδ₀, and applying
  multilinear-coefficient functionals gives the window system (W_T) over
  all T ⊆ [n] — the whole λ-adic hierarchy in one line. Granularity lemmas:
  3-line self-contained proof of Ax-over-F₂ (product expansion (1−2s^U));
  exact valuations v₂(c_T(q)) = |T| − 1 − r_T/2 with r_T the restricted
  symplectic rank — the rank metric returns, 2-adically graded over all
  windows. ★★★ Theorem V′: v₂(B) ≥ ⌈n/2⌉ − 1, i.e. every classical
  decomposition of δ₀ has a coefficient with denominator ≥ 2^{⌈n/2⌉} —
  TIGHT AT EVERY n (folklore attains it exactly). The forced-denominator
  question is CLOSED; §15's Theorem V (log) superseded. Corollaries:
  integer ℓ¹ mass ≥ 2^{n/2−1} after clearing denominators (the exact
  integral sign-problem statement); every minimal-denominator decomposition
  contains a full-rank quadratic (parity at T = [n]); local–global pincer
  (Cramer + "a nonzero integer's 2-part is at most its size" + Hadamard)
  gives a third, independent N ≥ Ω(n/log n). Honest ceilings: the
  single-determinant pincer caps at linear (±1 dets always have
  v₂ ≥ N−1); the superlinear residue is now the LATTICE-REACH question
  (LAT): can N rank-graded quadratic Möbius columns 2-adically reach the
  all-±1 vector at depth n/2 with N = O(n)? Known realizations only at
  N = 2^{n/2} (subgroup/Sylvester); natural imports: 2-adic weight
  enumerators/MacWilliams; composes with D6 (primitivity excludes the
  known extremals). Pending: μ₄ and cell versions of V′.

- SESSION 2026-08-11 (Fable 5, cont. 3) — (LAT) SIEGE (certificate-attack.md
  §17). ★★ Theorem H (height–length tradeoff): in the normalized integer
  form, N·max|aᵢ| ≥ |B| ≥ 2^{⌈n/2⌉−1} — one line from V′ + a singleton
  window + "a nonzero integer is at least its 2-part". TIGHT AT BOTH ENDS
  (folklore: H=1, N=2^{n/2}; Cramer: small N, exponential H). So:
  bounded-height decompositions of δ are exponentially long UNCONDITIONALLY
  (Hatami with the sharp constant against every 2^{o(n)}-height adversary),
  and small decompositions are doubly monstrous — exponential heights AND
  exponential denominators, the two-place squeeze proved. Design laws: 
  covering (cheap — complete-graph quadratic covers everything); min-level
  parity (rank-design pairing at every window); restriction laws (same
  integer vector solves δ on every 0-subcube; every 1-restriction is an
  integer circuit ⟹ super-criticality ⟹ clustering at scale 2log N in
  every off-restriction — Theorem T re-derived integrally). Proved meta:
  universal congruences are EXHAUSTED at depth n/2 (folklore blocks
  anything deeper), so superlinear needs solution-coupled depth; pincer
  conversion: any forced-depth h(N) > (N/2)log₂N at N = Õ(n) ⟹
  superlinear. THE WALL, FINAL FORM: rule out integer window-solutions
  with N = O(n) and height 2^{Θ(n)} — nothing known forbids or constructs
  them. Next imports: MacWilliams/2-adic weight enumerators for the
  rank-graded column code; mod-2^k solution counting per window size;
  μ₄ and cell versions of V′.

- SESSION 2026-08-11 (Fable 5, cont. 4) — DERIVATIVE CALCULUS
  (certificate-attack.md §18). New machinery: exact integer second-difference
  formulas for Boolean quadratics and their phases (Lemma ∂, four cases,
  hand-verified at n = 2,3,4): a flagged step (B(u,v)=1) costs one factor 2
  and kills rank 2, an unflagged step costs 4 and attaches a codim-2
  restriction indicator — derivatives and D6 cell recursion are the same
  operation. Derived circuits: every direction pair maps the decomposition
  to an exact 4-point-delta identity with inherited coefficients; one
  decomposition spawns ~4ⁿ coupled circuits feeding Part I's circuit
  theory. ★ Theorem F (flag-depletion exclusion): if a common flag sequence
  depletes all phases to affine in k steps, N ≥ 2^{n−2k} (Donoho–Stark on
  the depleted character system vs the 4^k-point target). Corollary:
  single-cluster decompositions (shared quadratic part of rank r) have
  N ≥ 2^{n−r} unconditionally. Complementary to SS: SS = surjective branch,
  F = flag-coherent low-rank branch; the open middle = flag-incoherent
  deficient. Critical balance observed: V′'s depth budget (n/2) exactly
  equals the rank-depletion requirement (n/2 steps) — zero slack, third
  independent explanation of folklore's extremality. Next target named:
  RANK-RIGIDITY LAW (whole odd layer must be full-rank) via mixed-path
  bookkeeping; would collapse the window design laws' freedom at the wall.

- SESSION 2026-08-11 (Fable 5, cont. 5) — UNIFORMITY + SELF-CORRECTION
  (certificate-attack.md §19). ★ Master coverage-cost lemma: writing any μ₄
  quadratic phase as a product of elementary factors (depth-1 linear: cost
  1 covers 1; classical: cost 2 covers ≤ 2), the window Möbius kills terms
  not covering T, giving v_λ(c_T(p)) ≥ |T| — one lemma now underlies every
  granularity statement (G1/G2 re-derived). ★★ Theorems V′₄ and H₄: forced
  denominators v_λ(B) ≥ n − 2 and the height–length tradeoff extend to the
  FULL nonclassical dictionary with the same n/2-order constants — the
  λ-adic invariant is dictionary-uniform and now covers Hatami's actual
  setting: every sub-exponential decomposition of the AND-delta, classical
  or nonclassical, carries exponential heights and exponential
  λ-denominators. HONEST NEGATIVE: the §18.4 rank-rigidity law is FALSE as
  stated — n = 2 counterexample: the constant phase has rank 0 and odd
  coefficient but is invisible at every window (vanishing Gauss sums).
  Corrected to the visibility-restricted parity law; sharpened open
  question: how much odd, low-rank, partially-visible mass can the design
  laws tolerate (constants yes; anything between constants and full rank?).
  Next levers: visibility-weighted window counting; cell version of the
  Master Lemma (D6 cells are not subcubes — new bookkeeping).

- SESSION 2026-08-11 (Fable 5, cont. 6) — MINORS, BALLS, CELLS
  (certificate-attack.md §20). ★★ Theorem M (minor depth): for minimal
  systems EVERY invertible N×N minor of the window matrix is divisible by
  2^{⌈n/2⌉} (Cramer at an odd coefficient) — the pincer upgraded from one
  determinant to all of them; corollary: invertibility is impossible on
  light windows (Σ sizes ≥ n/2 − Õ(N)). ★★ Theorem BV (ball vanishing):
  N ≲ n/(4log N) forces the light-window data to be rank-deficient, hence
  a nonzero rational combination of the phases VANISHING ON A HAMMING BALL
  of radius ≈ n/(2N) — a brand-new necessary condition on small
  decompositions (Reed–Muller coset / staircase-annihilator shaped).
  ★ Theorem V′_cell via the un-restriction trick (multiply by the cell
  indicator, apply V′ on the full cube): cells cut by κ quadrics lose only
  κ + 1 in forced depth, so the λ-adic forcing composes with the D6
  deficiency recursion (lift cost 2^κ vs depth cost κ — deficiency cannot
  evade). Multilinear/noise-curve identity recorded (windows = all linear
  functionals; bias identity at t = ½). META (the linear horizon): every
  first-order extraction from the window system — V′, H, pincer, M, BV, F —
  caps at Θ(n/polylog), each provably for its own reason (±1-det floor,
  1/N-radius shrinkage, depth–rank criticality): the window-system
  analogue of method-ceiling.md. Superlinear = second-order counting: use
  the exponentially many independent minor congruences of Theorem M
  jointly, or the joint solvability of the design laws. The problem is now
  a counting question over an explicit integer system, not analysis.

- SESSION 2026-08-11 (Fable 5, cont. 7) — RESULTS BANKED: paper/twoadic-note
  (.tex + .pdf, 9pp, compiles clean). "Two-adic rigidity of quadratic-phase
  decompositions of delta functions": self-contained write-up of the
  campaign's proved results — forced denominators V′/V′₄ (tight),
  height–length tradeoff H/H₄ (tight both ends), minor depth M, ball
  flatness BV (stated correctly: CONSTANT on the ball; §20.5 erratum
  recorded), derivative calculus + flag depletion F with the cluster
  corollary, deficiency normal form + linear cell cost, the linear-horizon
  meta-theorems, and the two open questions (the (N,H) wall; N_min at
  n = 5). Epistemic-status section per house style: hand-proved, checked
  at n ≤ 4, unrefereed, citations provisional. Bibliography: Ax, BBCCGH,
  GK (placeholder), Howard–Campbell, Labib, Mehraban–Tahmasbi.

- SESSION 2026-08-11 (Fable 5, cont. 8) — BUDGET BARRIER + PARITY REDIRECT
  (certificate-attack.md §21). ★ Budget cap [PROVED]: for F₂-independent
  minimal systems the ≤2-windows already carry an invertible minor, so
  v₂(B) ≤ N(1 + ½log₂N) — the ENTIRE 2-adic budget is Õ(N), hence every
  depth-bookkeeping argument is structurally capped at linear (the proved
  form of the linear horizon; dependent systems recurse through towers).
  Smith-form reformulation: total 2-adic rank deficiency of the window
  matrix across layers ≥ n/2; each unit = a congruence-dependency
  Σμᵢqᵢ = γ + 2^jG among the quadratics themselves (new object: towers).
  Parity design laws hand-verified on folklore at n = 4, including the
  level-v exception firing exactly where it must (T = {1}: two achievers,
  even ✓; T = {1,3}: one achiever at level v, odd, permitted ✓). At
  2-windows the law says: the odd layer's symplectic forms sum to zero.
  REDIRECT (the only route left standing): the PARITY-DESIGN QUESTION —
  ~2ⁿ depth-free mod-2 constraints on principal-rank patterns of
  alternating matrices; folklore satisfies them at N = 2^{n/2}; the
  superlinear question = can N = O(n) thread them all. Pure combinatorics
  of symplectic rank profiles; the budget cap does not apply to it.

- SESSION 2026-08-11 (Fable 5, cont. 9) — HEIGHT-FREE ODD-LAYER SYSTEM
  (certificate-attack.md §22). The parity-design laws made fully explicit
  at 3- and 4-windows. LAW-3: the parity bit of c_T(q) at a triple is
  φ_T = Σ m_{jk}ℓ_l + e₂(edges) — derived, verified on five hand cases
  AND globally on folklore at n = 4 (where Σφ ≡ 1 is required since v = 1,
  and holds). LAW-4: the finest 4-window scale is carried exactly by
  terms with Pf(M|_T) = 1, sign-blind mod 2: the odd layer is a PFAFFIAN
  DESIGN — the staircase programme's objects reappear inside the frank
  programme (sum conditions + principal-Pfaffian cancellation = the r(n)
  family shape; pair rigidity / Pfaffian additivity / no-4-family
  machinery transfers). ★ KEY STRUCTURAL FACT: the level-1 laws at every
  window are HEIGHT-FREE — only odd-coefficient terms populate the finest
  scale, so the system constrains the set of distinct pairs (Mᵢ, ℓᵢ) of
  the odd layer alone: a lower bound on minimal |O| is an UNCONDITIONAL
  lower bound on N, with no height escape. First exclusions: |O| = 1, 2
  impossible (distinctness vs Σℓ = ΣM = 0); |O| = 4 reduced to a concrete
  visibility-parity question (pairing ansatz solves LAW-3 via D = u∘δ
  perturbations but the odd-k ≥ 5 visibility parities put a 2-flat of
  ℓ's against generic affine subspaces — explicit tension). NEXT: settle
  |O| = 4, 6, 8 by hand with the staircase toolkit; superpolynomial
  minimal-|O| growth = the unconditional superpolynomial bound.

- SESSION 2026-08-11 (Fable 5, cont. 10) — |O| = 4 SETTLED NEGATIVELY
  (certificate-attack.md §23). Attempted the odd-layer exclusion and
  instead PROVED the escape: the common-M cluster ansatz (four phases
  sharing one quadratic part, ℓ₄ = ℓ₁+ℓ₂+ℓ₃) satisfies the ENTIRE
  height-free level-1 system — even-k laws vanish 4-fold, and at every
  corank-1 odd window the four bits ℓᵢ·ρ have even weight since Σℓᵢ = 0,
  so every count is 0/2/4. The height-free route caps at |O| ≥ 4; the
  staircase-transfer plan is moot at level 1 (clusters trivialize the
  Pfaffian conditions). Also: precision fix to the general odd-window
  law — the visibility bit is [|ρ| + q(ρ) = 0] including the quadratic
  self-evaluation on the radical (verified on all three k = 3 edge
  patterns; a sign error in the triangle case caught en route).
  Assessment: the level-coupled hierarchy reconverges to linear via the
  §21.1 budget cap (≤ Õ(N) levels, each yielding O(1) forced terms).
  END-OF-DAY STATUS: every route opened today is either proved tight at
  linear or reduces to the standing wall (N = O(n), H = 2^{Θ(n)} integer
  window-solutions ≡ unbounded-weight parity hierarchy); the wall is
  exactly localized with tight structure on every approach; the 2-adic
  note is banked. Sane continuations listed: verification pass over
  §§15–23; deficiency branch with the new tools; N_min(δ) at n = 5
  calibration; or rest the problem.

- SESSION 2026-08-11 (Fable 5, cont. 11) — ★★★ THEOREM SQ: THE SQUARING
  DICHOTOMY (certificate-attack.md §24). The first genuinely second-order
  use of the identity: δ₀² = δ₀ ⟹ f² = 2Bf ⟹ (a★a − 2Ba) is either zero
  or an exact circuit supported in the decomposition's OWN product cloud
  A+A. Branch (i) (idempotent): ê ∈ {0,1}, and the evaluation sum
  Σ_q(−1)^{⟨ξ,q⟩+q(z)} = |V|[ξ = ev_z] identifies the constraint as:
  the spectrum set Ξ meets the VERONESE variety {ev_z} ⊆ V̂ only at ev₀.
  For subgroup spectra this is SOLVED SHARPLY: avoiding subgroups ↔
  isolating quadratic systems (⟨W-cutting functionals⟩ = the isolating
  quadratics), Chevalley–Warning gives codim ≥ n/2, so N = 2^c ≥
  2^{⌈n/2⌉} with the folklore construction forced as the extremal object
  (its support IS the span of the minimal isolating system). General
  spectra: reduced to the structure theory of Fourier-sparse BOOLEAN
  functions (one citeable external input). Branch (ii): the circuit is
  pinned — c ≡ 1_O★1_O mod 2 (odd-layer sumset representation parity),
  super-criticality re-derives thickness with coefficients now
  prescribed. CONSEQUENCE: beating 2^{n/2} requires one's own product
  cloud to carry an exact circuit with prescribed coefficients — the
  wall is now SELF-REFERENTIAL, and the §§20–21 barriers (linear
  functional / budget) do NOT apply to this mechanism. Next: close
  general branch (i) via sparse-Boolean structure; attack self-supported
  circuits with Part I circuit theory + 2-adic pinning; μ₄ version.

- SESSION 2026-08-11 (Fable 5, cont. 12) — BRANCH (i) CLOSED SUPERLINEAR;
  (SANYAL-V) NAMED (certificate-attack.md §25). ★★★ Theorem SQ-i: in the
  idempotent branch, 1_Ξ is Boolean with Fourier support A ∪ {0}, so
  Sanyal's dimension theorem (dim ≤ Õ(√sparsity) — the program's founding
  citation, now load-bearing at last) collides with Chevalley–Warning
  isolation (span(A) isolates 0 ⟹ dim ≥ n/2):
  **N ≥ Ω(n²/log²n) unconditionally in the idempotent branch** —
  superlinear, matching the §9.1 ceiling prediction and the MT24 shape;
  subgroup spectra remain sharply exponential. Veronese interpolation
  reformulation (exact): frank_cl(δ₀) = minimal Fourier sparsity of ANY
  extension of δ₀ from the Veronese variety to V̂ — branch (i) = Boolean
  extensions, and the circuit branch is demystified: ĉ vanishes on the
  Veronese automatically, so branch (ii) is precisely "Boolean on the
  variety, non-Boolean somewhere off it" — the default, not an exotic
  object. ★ The (SANYAL-V) reduction [PROVED]: if variety-Boolean sparse
  functions obey a Sanyal-type dimension collapse d(s), then
  frank ≥ d^{-1}(n/2) unconditionally — Õ(√s) gives the full Ω̃(n²).
  The superlinear goal is now ONE named Fourier-analytic question away,
  with both flanks (subgroup, full-Boolean) closed at or above target.
  No known construction lives off-branch-(i); a (SANYAL-V) counterexample
  would be the first candidate ever to beat the folklore shape.

- SESSION 2026-08-12 (Fable 5) — DISCLOSURE + THEOREM R + BRANCH (ii)
  RESHAPED (certificate-attack.md §26). Integrity check first: Theorem SQ
  is the §7.12 autocorrelation reduction specialized to the real target δ₀,
  and SQ-i is Cor 7.12.1's mechanism — disclosed in the file. Genuinely
  new in §§24–25: the δ-specialization needs only plain F₂ Sanyal (S₄ and
  complex-Sanyal caveats vanish — unconditional within branch, vs
  (H1)-conditional); the checkable branch condition c ≡ 0 with the pinning
  supp c ⊆ A+A, c ≡ 1_O★1_O mod 2; the Veronese geometry and sharp
  subgroup analysis. ★★ Theorem R (rank-profile inequality): every
  decomposition of a FULL-Fourier-support target satisfies
  Σᵢ2^{ρᵢ} ≥ 2ⁿ (character covering; applies to δ AND the magic phase).
  Corollaries: all-ranks-≤ρ₀ decompositions have N ≥ 2^{n−ρ₀}; conjugation
  strengthens Theorem F's cluster corollary to N ≥ 2ⁿ (shared part of ANY
  rank — δ₀·(−1)^{q₀} = ±δ₀ pointwise); radius-R rank-metric balls die at
  N ≥ 2^{n−2R}, so thickness-scale clusters (R = O(log N)) are
  EXPONENTIALLY dead. Consequence: the Part-I extraction machinery's
  terminal difficulty — the cluster/annulus leaf — is now exponentially
  dead for the δ-target; the surviving gap is the extraction BOOKKEEPING
  (thick spot in A+A ⟹ cluster in a positive-weight part of A), to be
  run with c's pinned coefficients. Target lemma: "cluster or Ω̃(n²)."

- SESSION 2026-08-12 (Fable 5, cont.) — EXTRACTION ATTEMPT: GAP OWNED,
  PEELING MADE EXACT (certificate-attack.md §27). The extraction lemma did
  NOT fall; the attack instead: (1) found a gap in §26.3's claim —
  positive-fraction clusters are NOT directly dead by Theorem R (only
  covering-duty clusters die); corrected to a peeling recursion with
  target corrections. (2) ★★ Theorem P (exact peeling identity):
  f_rest² − λf_rest = h(h+λ) with λ = 2B − 2h(0) — the remainder
  renormalization that §6c flagged as THE load-bearing design point, now
  with ZERO error terms; peeling a log-radius cluster costs a defect of
  character sparsity 2^{O(log²N)} vs the 2ⁿ Veronese. (3) Partial
  extraction PROVED in the top-scale regime: thick product cloud at scale
  O(log N) ⟹ a size-~N cluster inside A itself (shared-partner
  subtraction). (4) Self-duality: the problem is Fourier self-dual
  (δ ↔ constant, phases ↔ coset-atoms). REMAINING (nothing else): (L1)
  perturbed (SANYAL-V) — Boolean-on-Veronese-minus-2^{polylog}-exceptions
  ⟹ dimension collapse; (L2) spread-regime extraction respecting the
  defect budget. Every other component of the superlinear claim for the
  AND-delta is now a theorem in the working file.

- SESSION 2026-08-12 (Fable 5, cont. 2) — (L1) ATTACK: ERROR OWNED,
  LOCAL GENERATION FOUND (certificate-attack.md §28). The (L1) of §27.5
  is wrong-shaped, twice: peeling re-expands clusters INSIDE the
  dictionary (characters are rank-0 phases — N inflates by 2^{O(R)},
  and the 2^{O(log²N)} defect budget eats poly(n) bounds); and the
  defect is small in character sparsity, not pointwise, so the terminal
  state is not "Boolean minus few exceptions". Corrected: the statement
  needed is (SANYAL-V) with no exceptions = the CERTIFICATE LEMMA at
  degree 2 — the programme's original crux, exactly as §7.9's
  equivalent-hardness calibration predicted. No shortcut existed; the
  squaring dichotomy's real contribution stands (the c ≡ 0 case of the
  certificate lemma is proved for every two-valued target). ★★ Theorem
  I-GEN: the ideal of ALL circuits among classical quadratic phases is
  generated by the C(n,2) LOCAL five-term circuits
  g_ij = 2x_{ij} − 1 − x_i − x_j + x_ix_j (pointwise identity checked;
  characters killing all g_ij are exactly the Veronese; semisimplicity
  finishes). First finite presentation of the obstruction ideal;
  generator count n(n−1)/2 — suggestively the Ω(n²) the goal demands.
  New surface: syzygy complexity of c = Σ m_ij ★ g_ij with supp c ⊆ A+A
  (Q1 activation count, Q2 activation-vs-N, Q3 certificate degree with
  the 2-adic tools); honest note: naive counting caps at linear, the
  leverage must come from multiplier support geometry.

- SESSION 2026-08-12 (Fable 5, cont. 3) — CIRCUIT IDEAL FINE STRUCTURE
  (certificate-attack.md §29). ★ Theorem W4: the minimum circuit weight
  of the classical quadratic-phase dictionary is 4, not 5 (my implicit
  §28 assumption corrected): complete classification — all 4-circuits
  are translates of 1 − (−1)^r − (−1)^{r'} + (−1)^{r+r'} with r·r' ≡ 0
  pointwise (verified: r = z₁z₂, r' = z₁+z₁z₂, all four points);
  byproduct: 3-term product-phase identity. ★ Theorem NG: the minimal
  (weight-4) circuits do NOT generate the ideal — the (−1,−1) corner
  characters (ξ(xᵢ) = ξ(xⱼ) = −1, ξ(x_ij) = +1) satisfy every 4-relation
  (no quadratic with zero constant term vanishes on {zᵢ∨zⱼ = 1}), so the
  4-circuit variety strictly contains the Veronese: the five-term g_ij
  are ESSENTIAL, and the ideal is generated at weight 5 while its
  minimum distance is 4. The hardness of the delta problem is localized
  at the AND corners — the multiplicative heart of the target inside the
  syzygy structure. No N-bound advance today; next: corner-engagement
  counting (Q1'), minimal generating sets as activation dimension (Q2').

- SESSION 2026-08-12 (Fable 5, cont. 4) — ENGAGEMENT COMPUTABLE + THE
  ZERO-ONE LAW (certificate-attack.md §30). ★★ Theorem ENG: x_ij appears
  in exactly one generator, so pair (i,j) is needed in EVERY certificate
  ⟺ ĉ ≠ 0 on the ij-flipped Veronese ⟺ the EDGE PART
  f_ij = Σ_{q ∋ ij}a_q(−1)^q fails B-quantized-indicator structure
  (values {0,−B} off 0). Engagement is a property of the decomposition,
  computable, not certificate-relative. Folklore verified: all pairs
  non-engaged (consistent: branch (i), c ≡ 0). Twist lattice: iterated
  edge flips reach the ENTIRE character group — branch (i) ⟺ every
  iterated twist of the decomposition is two-valued. ★★★ Theorem Φ
  (zero-one law): supp ĉ = Φ := {ξ: â ∉ {0,2B}} EXACTLY, and c has
  ≤ N²-ish support, so Donoho–Stark gives |Φ| ≥ 2^D/N² in branch (ii):
  NO MIDDLE GROUND — either perfectly Boolean on all 2^D characters
  (⟹ N ≥ Ω̃(n²), SQ-i) or non-Boolean on a ≥ 1/N² fraction of the whole
  character space while staying Boolean on the tiny Veronese island.
  The sharpest form of the crux to date. Failure abundance unlocks
  averaging/second-moment arguments over twist positions (previously
  blocked by "failure could be one point"); Parseval pins the failure
  mass to Σc(u)². Next: second moments of ĉ over the twist lattice vs
  per-edge structure to bound engagement counts.

- SESSION 2026-08-12 (Fable 5, cont. 5) — SECOND-MOMENT RUN
  (certificate-attack.md §31). ★★ Theorem CERT-FIBER: on the ij-flip
  fiber, every ĝ_kl with kl ≠ ij vanishes and ĝ_ij = −4(−1)^{z_iz_j}, so
  the multiplier transforms of ANY certificate are DETERMINED on their
  own fibers: m̂_ij|fiber = ∓¼T_ij(T_ij−2B)(−1)^{z_iz_j} — certificates
  are canonical at depth 1, syzygy freedom lives off-fiber. ★ Integrality
  gap: â integral ⟹ |ĉ| ≥ 2B−1 on the failure set (failures are never
  faint). ★ Circuit mass bound: with Theorem Φ's abundance + Parseval:
  ‖c‖₂ ≥ (2B−1)/N and max|c(u)| ≥ (2B−1)/N² — the first quantitative
  lower bound on the canonical obstruction (mass ≥ 2^{n/2}/N). Computed:
  first-order twist-lattice moments are Parseval identities (E_F[T_F] =
  affine part, E_F[T_F²] = exact-form cluster masses; layer Parseval
  trivial) — raw moments carry no tension; the information sits in the
  I-ADIC GRADING: I² vanishes on the whole depth-1 layer, so the
  canonical circuit has an I-adic order k* (new invariant): k* = 1 ⟺
  engagement (canonical certificates); k* ≥ 2 = "deep hiding", open and
  load-bearing: if failures must surface at depth 1, engagement counting
  opens; if not, CERT-FIBER generalizes layer-by-layer up the filtration.
  No N-bound moved; honest status recorded.

- SESSION 2026-08-12 (Fable 5, cont. 6) — DEEP HIDING SETTLED, AGAINST US
  (certificate-attack.md §32). Erratum first: I² = I in the semisimple
  group algebra (every ideal idempotent — §31.4's "I-adic order" was
  wrong; the correct object is the variety filtration J_k; CERT-FIBER
  unaffected; depth ≥ 2 ⟺ twisted-circuit multipliers, proved). ★★
  Theorem DH: deep hiding EXISTS at every depth — a := a₀ + t·w with
  w ∈ J_k∖0 and generic integer t is a decomposition whose canonical
  circuit ĉ = ŵ_t(2â₀ + ŵ_t − 2B) vanishes on the whole depth-≤k region
  yet is nonzero. Consequences: "failures surface at depth 1" is FALSE;
  engagement counting is closed as a route (Φ-abundance gives no
  depth-N coupling — avoiding depth-≤k costs nothing); the
  fiber-geometry programme describes the solution fiber a₀ + I, on
  which all depths occur — minimal N is invisible to depth
  stratification alone. END-OF-CAMPAIGN ASSESSMENT: proved-closed this
  campaign: linear-functional/2-adic budgets, level-1 designs, raw
  lattice moments, engagement/depth counting. Proved-solved: branch (i)
  at Ω̃(n²), subgroup sharp, clusters, flags, low-rank profiles.
  Standing: (α) the certificate lemma enriched with the zero-one
  failure geometry (Φ abundant, integrally separated, mass-pinned);
  (β) extraction bookkeeping with the exponential leaf waiting.
  Recommendation recorded: consolidate §§24–32 into the note, then a
  dedicated multi-session assault on (α).

- SESSION 2026-08-12 (Fable 5, cont. 7) — CONSOLIDATION: paper/squaring-note
  (.tex + .pdf, compiles clean). "The squaring dichotomy, the circuit
  ideal, and the failure geometry of quadratic-phase decompositions":
  companion to twoadic-note, consolidating §§22–32 — squaring dichotomy
  (with provenance remark re §7.12), idempotent branch (Veronese
  reformulation; subgroup case sharp with folklore forced; general case
  Ω(n²/log²n) via Sanyal + isolation), rank-profile inequality with
  cluster kills, circuit ideal structure (I-GEN local generation, W4
  minimum weight 4 + classification, NG essential generators / AND
  corners), failure geometry (zero-one law, integrality gap, circuit
  mass, engagement criterion, canonical fiber certificates), deep hiding
  (DH — engagement route closed) with the corrected variety-filtration
  framing, exact peeling identity with scope note, the height-free
  design laws with the common-M escape, and the standing walls (α)/(β).
  Epistemic-status section documents the full five-item correction
  trail. Citations provisional (Sanyal reference to complete).

- SESSION 2026-08-12 (Fable 5, cont. 8) — SIEGE OF (α), PHASE 1
  (certificate-attack.md §33). Sanyal audited FROM SOURCE: fetched
  arXiv:1407.3500v1 (proves only O(s^{2/3}) unconditionally!) and
  verified the ToC 2019 journal version proves O(√s·log s)
  UNCONDITIONALLY — Theorem SQ-i and the squaring-note stand as stated;
  version trap avoided and the [San19] bibliography entry completed.
  AUDIT: Boolean-ness is consumed at exactly two points — (C1) TWXZ
  constancy (codim O(‖f̂‖₁) subspace where the leaf is constant) and
  (C2) Parseval ‖f̂‖₁ ≤ √s; everything else (uncertainty principle on
  real sparse polynomials, merging counts, dim = NADT) is Boolean-free
  and transports verbatim. TRANSPORT MAP: hyperplanes of V̂ are cut by
  w ∈ V and meet the Veronese in quadric level sets — Sanyal's
  induction transported IS the July level-set-query plan; the class
  "Boolean on the restricted variety" is closed under the procedure.
  The consumption points land on already-mapped walls: (C2) ↔ the
  height/ℓ₁ wall (PROVED real by V′/H — the enemy genuinely has
  exponential ‖F̂‖₁, so ℓ₁-control must be replaced by
  integrality/λ-depth, which V′ bounds TIGHTLY at n/2); (C1) ↔
  constancy-on-variety = ideal membership, merging becomes certificate
  calculus (CERT-FIBER = its depth-1 case). PHASE-2 TARGETS: (T1) audit
  the ToC engine; (T2) 2-ADIC TWXZ — greedy on deepest denominators
  with the V′ depth as budget, over quadric-cell queries (= D6
  recursion with a termination guarantee; V′_cell already controls
  depth under exactly these moves); (T3) syzygy merging count with the
  zero-one law. The two-adic toolkit turns out to have been built for
  precisely the two holes in the transported proof.

- SESSION 2026-08-12 (Fable 5, cont. 9) — SIEGE PHASE 2
  (certificate-attack.md §34). ToC engine audited to the bottom from the
  full text: the √s·log s improvement over arXiv v1 is TAL'S AMORTIZATION
  of the same procedure (largest-sparsity leaf, TWXZ constancy at cost
  O(√s^{(i)}), Δℓ ≥ s^{(i)}/2 from forced pairing, harmonic telescope);
  Boolean-ness consumption confirmed final at (C1) TWXZ folding and (C2)
  Parseval-ℓ₁; all counting Boolean-free. ★ 2-ADIC FOLDING LEMMA
  [PROVED]: folding along w merges a(q) ± a(q+w) and restricts the
  variety to the quadric cell {w = b}; two EQUAL-depth coefficients gain
  depth on one side (odd+odd = even) at cost one query — the first piece
  of the 2-adic TWXZ, with V′'s tight n/2 depth as total budget. THE
  POPULAR-DIFFERENCE IDENTIFICATION: one fold merges all pairs at one
  difference, so the engine is efficient iff deep layers have popular
  differences and expensive iff they are difference-Sidon — §10.4's
  popular-direction question reached a THIRD time, now as the exact
  efficiency criterion of the transported Sanyal engine. Phase-3 target:
  the SIDON-LAYER QUESTION (can a small decomposition's odd layer be
  difference-Sidon under the design laws?). ERRATUM found and fixed in
  the squaring-note: the mod-2 pinning c ≡ 1_O★1_O is vacuous off 0
  (ordered-pair symmetry in char 2); corrected to c(u) ≡ 2r_O(u) mod 4
  (unordered representation counts) — downstream results unaffected;
  correction trail updated in the note.

- SESSION 2026-08-12 (Fable 5, cont. 10) — SIEGE PHASE 3
  (certificate-attack.md §35). ★★ Determinant reformulation: via the
  Pfaffian-minor expansion det(M + diag(x)) = Σ_T Pf(M|_T)x^{[n]∖T}
  (verified at n = 2), the full even-window design-law system is
  equivalent to POINTWISE CANCELLATION of characteristic-type functions
  Σᵢ det(Mᵢ + diag(x)) ≡ boundary terms; M is readable off its
  det-function (rigidity). ★ |O| = 4 Sidon kill: the zero-sum law forces
  an additive quadruple (o₁+o₂ = o₃+o₄), so four-element odd layers are
  never difference-Sidon — small layers are PUSHED toward the foldable
  structure the 2-adic engine eats (consistent with §23's common-M
  escape being maximally non-Sidon). Disjoint-pair example (|O| = 3,
  M₁ = pair(12), M₂ = pair(34), M₃ = M₁+M₂ at n = 4): det-sum = ab + 1 —
  all interior even-window laws PASS, violations only at the ∅-artifact
  and the [n]-exception window; but the example has additive dimension 2
  and collapses in two folds: Sidon-ness is NOT the enemy criterion —
  DIMENSION is. SHARPENED PHASE-3 QUESTION: can the deepest 2-adic
  layer of a small decomposition have additive dimension ≫ √N under
  zero-sum + determinant cancellation + odd-window ℓ-laws + mod-4
  sumset pinning? The certificate-lemma shape one 2-adic level down —
  but with the recursion GAINING structure per descent for the first
  time (the layer is a constrained design, not an arbitrary sparse
  set). Next: test whether determinant cancellation caps dimension
  (small-|O| classification; block structure of cancelling families).

- SESSION 2026-08-12 (Fable 5, cont. 11) — SIEGE PHASE 4
  (certificate-attack.md §36). ★ Generalized common-M escape [PROVED]:
  O = {(M,ℓ),(M,ℓ+δ): ℓ ∈ L}, |L| even, passes EVERY level-1 height-free
  law (odd windows: each pair contributes δ·ρ ∈ {0,1}, aggregate |L| ≡ 0;
  even windows ℓ-blind) with span up to n+1 — the level-1 system provably
  does NOT cap layer dimension; §35.4's route as stated is dead (third
  design-law escape, caught before building on it). ★★ THE
  MATCHING-COVER INVARIANT μ(O) := min #directions covering a perfect
  pairing of O — the true folding cost: the escape has span n but μ = 1
  (one fold kills it); Sidon layers have μ = m/2 (maximal); subspace
  layers μ ≤ log m; folklore is subspace-structured ✓. Span and
  foldability DECOUPLE; μ is the right quantity. Law bite on pair
  structures computed: singleton radicals force Σδⱼ = 0; exclusive
  corank-1 windows of distinct Mⱼ's squeeze δⱼ toward 0 (|O| = 2
  re-derived dead from the law system); only repeated-M structures
  escape freely — and they have small μ: the laws visibly push
  compliant layers toward small μ. FINAL FORM (μ-QUESTION): can the
  deepest 2-adic layer have μ ≫ Õ(√N) under the full law hierarchy +
  zero-sum + determinant cancellation + mod-4 pinning? NO ⟹ folding
  engine within Sanyal's budget ⟹ certificate lemma ⟹ unconditional
  superlinear QUP. Level-1 provably insufficient to decide; the bite is
  at level-≥2 carries + exclusive radicals. μ = the popular-difference
  measure: the three-fold convergence point now carried by one named
  invariant of a constrained design.

- SESSION 2026-08-12 (Fable 5, cont. 12) — SIEGE PHASE 5: THE FIXED POINT
  (certificate-attack.md §37). Level-2 analysis: the mod-4 laws are CARRY
  ABSORPTION — bit₁ of the odd layer's window counts equals e₂ of its
  det-type bit functions, and the law says this quadratic object must be
  (|O|+|O₂|)-sparsely re-expressible in det-type functions, with the
  second coefficient bits and the weight-1 layer as the adversary's free
  absorbers. Forcing questions at every level have the SAME shape:
  sparse expressibility of quadratic content — ★ THE FIXED-POINT
  DISCOVERY: the problem is self-similar under every reduction the
  campaign owns (squaring, windows, designs, folding, carries); no
  elementary bootstrap closes it because every bootstrap re-enters the
  crux one level down. LOG-RANK CALIBRATION (from Sanyal's paper, citing
  Hatami–Hosseini–Lovett SICOMP 2018): the TWXZ polylog-constancy
  conjecture is EQUIVALENT to the log-rank conjecture for XOR functions;
  our residue (μ-question / certificate lemma) is a variety-restricted
  relative of that circle — plausibly log-rank-hard. What stands proved:
  superlinear for every idempotent decomposition; sharp subgroup case;
  exponential kills covering every known construction type; everything
  else reduced to μ. RECOMMENDATION RECORDED: consolidate the siege into
  the notes, state the μ-question as the flagship open problem, seek
  external eyes — the residue now belongs to the community-scale
  difficulty class, and the campaign's proper deliverable is the map.

- SESSION 2026-08-12 (Fable 5, cont. 13) — FINAL NOTE BANKED:
  paper/folding-note (.tex + .pdf, compiles clean). "Folding, the
  matching-cover invariant, and the residue of the quadratic uncertainty
  principle" — third and final note of the trilogy: the Sanyal transport
  and audit (two consumption points; quadric-cell restriction moves;
  version discrepancy documented), the 2-adic folding lemma, the
  determinant reformulation, the size-4 Sidon kill, the generalized
  escape (level-1 cannot cap dimension), the μ-invariant with its
  calibrations, carry absorption and the fixed-point observation, the
  campaign LEDGER TABLE (every known construction type covered by a
  proved bound), and the μ-QUESTION stated as the flagship open problem
  with the log-rank calibration (HHL: TWXZ conjecture ⟺ log-rank for
  XOR). Epistemic status: full correction trail continued; TWXZ/HHL
  citations flagged for verification against originals. THE TRILOGY:
  twoadic-note (arithmetic rigidity) + squaring-note (multiplicative
  structure) + folding-note (the engine and the residue). Programme
  deliverable complete; residue handed to the community-scale question.

- SESSION 2026-08-12 (Fable 5, cont. 14) — TECHNIQUES BANKED:
  paper/toolkit-note (.tex + .pdf, compiles clean). "Exact quadratic
  Fourier analysis: a toolkit" — owner-requested synthesis extracting
  every reusable TECHNIQUE of the programme (July 2026 → siege end) in
  general form, each with Mechanism / Origin pointer / honest Scope:
  normalization + window calculus; valuation technology (3-line Ax,
  coverage-cost, forced denominators with tightness-calibration
  discipline, height–length, pincers/minor depth, un-restriction);
  group-algebra + Veronese frame (squaring/autocorrelation, sparse
  interpolation on a variety, syndrome/uncertainty, correlation duals);
  circuit ideal + certificate calculus (I-GEN presentation, failure
  geometry, canonical fiber certificates); difference + folding calculi
  (second-difference formulas, 2-adic folding, μ, transport-and-audit
  methodology); rank-metric + covering tools (twisted-rank toolkit,
  rank-profile inequality, super-criticality/thickness); design-law
  extraction (parity laws, Pfaffian designs, determinant reformulation);
  counterexample technology (escape hunting as method, exactification);
  THE BOUNDARY MAP (all nine barrier theorems in one place + fixed point
  + log-rank calibration); composition patterns (the three assembled
  engines). Extract-and-restate only — proves nothing new; generality
  flags noted for pre-external-use checking. Corpus now: toolkit +
  trilogy + calibration/structural-magic + working file.

- SESSION 2026-08-12 (Fable 5, cont. 15) — TOOLKIT DEMONSTRATIONS:
  paper/demos-note (.tex + .pdf, compiles clean). Owner asked for proof
  that the tools are useful outside the programme: reprove known results
  more simply and/or prove overlooked new ones. Literature-checked
  (character-dictionary deg₂ ≤ log₂(sparsity) is classical; no
  quadratic-dictionary analogue found; no literature on exact relations
  among quadratic phase functions). THREE DEMONSTRATIONS: (A) NEW PROOF
  of the sharp linear bound — isolation c ≥ ⌈n/2⌉ and decomposition
  N ≥ ⌈n/2⌉ (n/3 for μ₄) — by pure binary-carry counting (carry-degree
  lemma, distinct-count and span forms), NO Chevalley–Warning, no
  algebraic geometry; reveals the linear bound and the forced-denominator
  bound as one phenomenon at two layers. Proof tightened during
  write-up (span form fixes the isolation case). (B) NEW THEOREM
  (degree–complexity): for every Boolean f, every exact quadratic-phase
  representation satisfies v₂(B) ≥ ⌈deg₂f/2⌉−1 and
  N·H ≥ 2^{⌈deg₂f/2⌉−t₀(f)} — deg₂f ≤ 2log₂(NH) + 2t₀ + 2; tight at
  AND/folklore; generalizes Theorem H; the quadratic-level analogue of
  the classical granularity–degree fact with exponent doubled and
  heights necessarily included; corollary: nearly half of all Boolean
  functions have N·H ≥ 2^{n/2−1}; monomial case correctly vacuous.
  (C) STANDALONE STRUCTURE THEOREM: the relation module of the
  quadratic-phase dictionary (3-independence; 4-term relations
  classified; 5-term local generation; minimal relations don't
  generate; content localized at AND corners) — consolidated with proof
  pointers. Candidate next demos flagged, incl. the χ-height tradeoff
  for stabilizer decompositions (delicate, not claimed). Epistemic
  status with novelty caveats recorded.

- SESSION 2026-08-12 (Fable 5, cont. 16) — χ-HEIGHT ATTEMPT: MAGIC-PHASE
  THEOREMS + χ BARRIER (certificate-attack.md §38; demos-note Demo D).
  Mid-session self-correction of a self-correction: briefly mislabeled a
  Z[i]-vs-Z[ω₈] unit conversion as an erratum to twoadic-note (v(1−i) is
  1 in Z[i], 2 in Z[ω₈]: ramification doubles) — retracted in §38.6; the
  note is correct as written; lesson added to the trail (valuations must
  carry their field). SURVIVING NEW THEOREMS (in λ₈-units): the magic
  target's windows FACTOR: c_T(ω₈^{|·|}) = (−λ₈)^{|T|}, v = |T| exactly
  — HALF the dictionary floor 2|T|, slack visible only in Q(ω₈) (the
  §15.3 "λ-adics bite only for δ" belief was a too-small-field
  artifact). ★★ Theorem MD: full-support stabilizer (= frank₃)
  decompositions of the magic phase have v_λ₈(β) ≥ n (2-adic denominator
  depth ≥ n/4). ★★ Theorem Hχ: N·H̃ ≥ sin(π/8)·2^{n/4} (house heights,
  Galois-conjugated singleton window) — bounded-height full-support
  stabilizer decompositions of |T⟩^⊗n are exponentially long; consistent
  with blocks-of-3 and characters; n/4 attainability open. ★ Theorem Bχ:
  the FULL stabilizer dictionary admits unit-valuation terms at every
  window (basis states) — no window functional forces depth for
  unrestricted χ: an arithmetic account of the strict χ < frank gap.
  Demo D added to demos-note (now "Four demonstrations"); next-demo list
  updated with the support-codimension transition question.

- SESSION 2026-08-12 (Fable 5, cont. 17) — ALGORITHMIC SURVEY
  (certificate-attack.md §39). Owner asked whether the toolkit yields
  algorithms. Four families identified and recorded: (A) search pruning
  for exact-decomposition hunting (coefficient-shape fixing from V′,
  height-free design-law filters, window-rank tests — retrofittable to
  the repo's own past censuses); (B) the resource frontier for exact
  strong simulation (log N + log H̃ ≥ n/4: terms × precision floor;
  folding as precision-vs-branching preprocessing); (C) exact sparse
  quadratic-phase interpolation — Prony/Ben-Or–Tiwari analogue via
  autocorrelation peaks + integrality-gap rounding + separated-system
  uniqueness; literature check: Tulsiani–Wolf (+ 2025 near-optimal,
  cubic GL) are all APPROXIMATE/U³ regime — no exact analogue exists;
  (D) certificate algorithms (poly-verifiable lower-bound refutations;
  constructive depth-1 ideal membership from CERT-FIBER). None
  developed yet; (C) needs one careful session, (A) is immediately
  practical.

- SESSION 2026-08-12 (Fable 5, cont. 18) — ALGORITHM DEVELOPED:
  paper/interp-note (.tex + .pdf, compiles clean). "Exact interpolation
  of sparse quadratic-phase functions" — the toolkit's first algorithm.
  Contents: (1) ILL-POSEDNESS IN GENERAL, explained exactly by the W4
  circuit classification: splitting a 4-circuit 2+2 gives two distinct
  2-term representations of one function ((−1)^r + (−1)^{r'} =
  1 + (−1)^{r+r'} for rr' ≡ 0) — the identifiability boundary IS the
  minimum-circuit theory, and ambiguity is a cluster phenomenon;
  (2) identifiability for R-separated representations with
  2^{R/2} > (2N)² (separated rigidity + super-criticality, constants
  deferred to toolkit citations); (3) THE ALGORITHM — subspace Gauss
  spectroscopy: random core C of dim R + 2log(N/δ), subspaces
  W_ij = C + ⟨eᵢ,eⱼ⟩, exact WHT per subspace, cloud extraction by
  quantized modulus + affine span-closure (overlap bound caps
  contamination), dual-form sign-fitting recovers restricted forms and
  coefficients, matching across subspaces by (c, q|_C) keys, assembly,
  Las Vegas verification; query complexity O(n²·2^R·(N/δ)²) —
  POLYNOMIAL for R = O(log N) vs trivial 2ⁿ; (4) sampling variant:
  integrality/forced-denominator grid makes rounding exact for
  bounded-height representations — the lower-bound theory and the
  algorithm's cost agree; (5) clustered instances via the folding
  reduction (term-count guarantee per fold; canonical forms open);
  (6) positioning: exact-regime complement of Tulsiani–Wolf quadratic
  Goldreich–Levin; Veronese-confined evaluations explain why subspace
  spectroscopy replaces Prony recurrences. Three open questions (optimal
  R-dependence via fold-first; μ₄/stabilizer extension; confluent
  rewriting modulo the five-term relations). Epistemic status: design
  note at draft rigor, no implementation (no-numerics directive),
  referee items listed.

- SESSION 2026-08-12 (Fable 5, cont. 19) — IMPLEMENTATION + FULL PAPER.
  Owner lifted the no-numerics directive for implementing the
  interpolation algorithm. machine/interp.py (pure Python, exact integer
  arithmetic): subspace Gauss spectroscopy v3 with block harvesting,
  fixed-core fingerprints, attestation-gated chase, hole-completion
  (punctured-coset sign search), singleton fallback, peeling rounds,
  Gray-code query enumeration, ANF quadratic verification. DEBUGGING
  TRAIL (all recorded): (1) overlap fragility killed the all-pairs-clean
  design; (2) degenerate test instances (linear parts inside form
  images ⟹ all clouds through 0 — a real geometric phenomenon);
  (3) phantom local characters (2^d-divisible collision values) exploded
  the chase — attestation gate; (4) block-order vs sorted-key swap bug;
  (5) out-of-range test literal; (6) fixed-core/pair dependence at small
  n — core validated against all pairs. ALL TESTS PASS: T1 (n=20, N=4,
  exact, ×4.2 queries saved), T1b degenerate (exact via
  hole-completion), T2 ambiguous cluster → canonical character form,
  T3.0–4 random (5/5 exact), T4 showcase (n=28: exact in 29s, 1.78M
  queries vs 2^28 — ×151 savings). FULL PAPER: paper/qfa-paper
  (.tex+.pdf, compiles clean, ToC): toolkit (compact, with boundary
  map) + demonstrations A–D + algorithm + real numerics table +
  applications section (tomography, resource frontiers, exact learning,
  higher-order differential cryptanalysis, programme microscope) +
  aggregate correction trail incl. implementation findings.
