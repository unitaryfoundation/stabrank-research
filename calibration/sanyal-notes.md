# Notes: Sanyal, "Fourier Sparsity and Dimension", Theory of Computing 15(11):1–13, 2019

Sources read in full: ToC version (v015a011.pdf, 13 pp., DOI 10.4086/toc.2019.v015a011) and, for the imported black-box lemma, Tsang–Wong–Xie–Zhang (TWXZ), "Fourier sparsity, spectral norm, and the Log-rank Conjecture", arXiv:1304.1245 (FOCS 2013) — Sanyal cites "[14, Lemma 28]" (FOCS numbering); in the arXiv version it is **Lemma 30**, whose proof uses TWXZ Proposition 14 and Lemma 16, all transcribed below.

Notation: f : F_2^n → {1,−1}, f(x) = Σ_{γ∈F_2^n} f̂(γ) χ_γ(x), χ_γ(x) = (−1)^{Σγ_i x_i}. sparsity(f̂) = |supp(f̂)|, dim(f̂) = dim of the F_2-span of supp(f̂). Spectral norms ‖f̂‖_p = (Σ_γ |f̂(γ)|^p)^{1/p}.

---

## 1. Main theorem, exact statement and constants

**Theorem 1.2.** Let f be a Boolean function with sparsity(f̂) = s. Then dim(f̂) = O(√s · log s).

- Trivial bounds (Eq. 1.1): log₂ s ≤ dim(f̂) ≤ s.
- Tightness: the address function Add_s : {0,1}^{(1/2)log s + √s} → {1,−1}, Add_s(x, y₁,…,y_{√s}) = (−1)^{y_x} (s a power of 2), has sparsity exactly √s·√s = s and dimension ≥ √s (each fresh character (−1)^{y_x̄} appears in the spectrum). So dim(Âdd_s) = Θ(√(sparsity)), and Theorem 1.2 is tight up to the O(log s) factor. (Footnote: Khalyavin–Lobanov–Tarannikov have a slightly better-gap example, by a constant factor.)
- Prior work: Gavinsky–Kirshner–Samorodnitsky–de Wolf (unpublished, 2014): dim = O(s/log s). Sanyal's preliminary ICALP'15/arXiv/ECCC version: O(s^{2/3}); the tightening to O(√s log s) was observed by Avishay Tal.
- No explicit constant is given (all O(·)); unwinding the proof gives roughly dim ≤ C·√s·H_s with H_s = Σ_{k≤s}1/k ≈ ln s, where C is a small constant multiple of the constant in Lemma 1.3 (which from TWXZ's proof is ≤ ~2, see below; so C·√s·H_s ≈ c√s ln s with c a single-digit constant).
- Corollary (communication): any XOR function F(x,y)=f(x⊕y) has a **simultaneous** (one-round, referee) protocol of complexity O(√r log r), r = rank of the communication matrix (= Fourier sparsity of f). Alice and Bob just evaluate a fixed spanning set S of O(√s log s) parities on their halves.
- Discussion / limits of the method: Conjecture 1.4 (TWXZ Conjecture 27): ∃c>0 s.t. every Boolean f of sparsity s is constant on an affine subspace of codimension O(log^c s). By Hatami–Hosseini–Lovett this is equivalent to the log-rank conjecture for XOR functions. Assuming Conjecture 1.4, Sanyal's analysis improves only to the optimal O(√s) (removes the log), never below — the address function is a hard instance for the NADT procedure itself — so Theorem 1.2 neither confirms nor refutes Conjecture 1.4.

---

## 2. Lemma-by-lemma roadmap

### 2.1 Preliminaries (Section 2 of the paper)

**Lemma 2.2 (Parseval).** For Boolean f, ‖f̂‖₂ = 1.
*Proof:* orthonormality of {χ_γ} plus E[f²] = 1 since f² ≡ 1.

**Claim 2.3.** For Boolean f with sparsity s: ‖f̂‖₁ ≤ √s.
*Proof:* Cauchy–Schwarz ‖f̂‖₁ ≤ ‖f̂‖₂·√s and Lemma 2.2. (One line in the paper.)

**Theorem 2.4 (Uncertainty Principle; Gur–Tamuz, Chicago J. Theor. CS 2013).** Let p : R^n → R be a nonzero real multilinear polynomial with s monomials. Then Pr_{x∼U({1,−1}^n)}[p(x) ≠ 0] ≥ 1/s.
*Proof sketch (standard):* Multiply p by the monomial χ_T where T indexes a largest-magnitude coefficient; this is a pointwise multiplication by ±1, so it preserves the zero set and the monomial count, and makes the constant coefficient the largest one, of value a_max = E[p·χ_T]. Then a_max = |E[pχ_T]| ≤ E[|p|·1_{p≠0}] ≤ Pr[p≠0]^{1/2}·(E p²)^{1/2} = Pr[p≠0]^{1/2}·‖p̂‖₂ ≤ Pr[p≠0]^{1/2}·√s·a_max by Cauchy–Schwarz and Parseval. Cancel a_max and square.

**Theorem 2.5 (TWXZ, "Lemma 28" FOCS = Lemma 30 arXiv).** If f : F_2^n → {1,−1} has ‖f̂‖₁ = A, then there is an affine subspace V of codimension O(A) on which f is constant. (Equivalently: min parity-certificate complexity C_{⊕,min}(f) = O(‖f̂‖₁).)

*Complete proof sketch (from TWXZ arXiv:1304.1245, §5, needed for the audit):*
Supporting facts from TWXZ:
- **Lemma 16 (folding).** Restricting f to a codimension-1 affine subspace H = {x : χ_t(x) = b} produces a function on F_2^{n−1} whose Fourier coefficients are exactly f̂(s) + (−1)^b f̂(s+t) over the unordered pairs {s, s+t} (cosets of {0,t}). In particular ‖ f̂|_H ‖_p ≤ ‖f̂‖_p for p ∈ {0,1} ("folding over t"). Iterating handles any codimension.
- **Proposition 14 (Boolean autocorrelation).** f : F_2^n → R has range {±1} **iff** Σ_t f̂(t)² = 1 and Σ_t f̂(t)f̂(s+t) = 0 for every s ≠ 0. (This is f·f = 1 read through the convolution theorem and uniqueness of the expansion.)

Proof of Lemma 30: order |f̂(α₁)| = a₁ ≥ a₂ ≥ … ≥ a_s. Greedy folding step: fold over β = α₁+α₂ choosing the halfspace b so that the two top coefficients merge with aligned signs; the new top coefficient has magnitude a₁+a₂ (Lemma 16), and ‖·‖₁ never increases, so A remains a valid upper bound for all subfunctions.
- **Phase 1 (boosting).** By Parseval, 1 − a₁² = Σ_{i≥2} a_i² ≤ a₂(‖f̂‖₁ − a₁), so while a₁ ≤ 1/2: a₂ ≥ (1−a₁²)/(A−a₁) > 3/(4A). Each fold increases a₁ by a₂ > 3/(4A), so after O(A) folds a₁ > 1/2.
- **Phase 2 (ℓ₁ decay).** The drop of ‖f̂‖₁ in a fold over β is exactly 2·Σ_{(α_i,α_j)∈P₋(β)} min(a_i,a_j), where P₊/P₋ are the pairs {s,t}, s+t=β, with f̂(s)f̂(t) of equal/opposite sign. By Proposition 14, Σ_{P₊} a_i a_j = Σ_{P₋} a_i a_j. Since the aligned top pair (α₁,α₂) ∈ P₊, a₁a₂ ≤ Σ_{P₋} a_i a_j ≤ a₃ Σ_{P₋} min(a_i,a_j), hence the ℓ₁-drop is ≥ 2a₁a₂/a₃ ≥ 2a₁ > 1 once a₁ > 1/2. So ≤ A more folds bring ‖f̂‖₁ ≤ 1; then Parseval forces f = ±χ_γ (1 = ‖f̂‖₂² ≤ ‖f̂‖₁² with equality iff a single ±1 coefficient), and one more fold makes f constant. Total codimension O(A) (roughly ≤ 2A + O(1)).

**Lemma 1.3 (corollary, the form Sanyal uses).** Boolean f with sparsity s is constant on an affine subspace of codimension O(√s). *Proof:* Theorem 2.5 with A = ‖f̂‖₁ ≤ √s (Claim 2.3).

**Definition 2.6.** NADT_⊕(f) = min t such that ∃ γ₁,…,γ_t ∈ F_2^n with f determined by the evaluations χ_{γ₁}(x),…,χ_{γ_t}(x) (non-adaptive parity decision tree complexity).

**Proposition 2.7 (Gopalan–O'Donnell–Servedio–Shpilka–Wimmer, SICOMP 2011).** For every Boolean f, NADT_⊕(f) = dim(f̂).
*Proof sketch:* (≤) If dim(f̂)=k, pick a basis γ₁,…,γ_k of span(supp(f̂)); every character in the expansion is a product of the χ_{γ_i}, so their values determine f. (≥) If f = G(χ_{γ₁},…,χ_{γ_t}), expand G multilinearly in the ±1 variables χ_{γ_i}: this exhibits a Fourier expansion of f supported in span{γ₁,…,γ_t}; by **uniqueness** of the Fourier expansion, supp(f̂) ⊆ span{γ_i}, so dim(f̂) ≤ t.

### 2.2 Section 3: the procedure NADT and its analysis

**Procedure NADT(f).** Maintain Γ (parities queried), F (current leaves = restrictions of f), S (union of Fourier supports of leaves). Init Γ = ∅, F = {f}, S = supp(f̂). While S ≠ {0}: (a) pick g ∈ F of **largest** Fourier sparsity; let A be a largest affine subspace on which g is constant, of codimension n_g, cut out by parities γ₁,…,γ_{n_g} = values b₁,…,b_{n_g}; (b) Γ ← Γ ∪ {γ₁,…,γ_{n_g}}; (c) for **every** b ∈ F_2^{|Γ|} let V_b = {x : γ(x)=b_γ ∀γ∈Γ} and set F ← {f|_{V_b} : b}; (d) S ← ∪_{h∈F} supp(ĥ). Return Γ.

Key point (non-adaptivity): at each iteration the **same** parities are added at every leaf, and the choice of g depends only on the partial tree (i.e., on Γ so far), not on any input; so Γ is a fixed set and, at termination (all leaves constant), f is determined by the evaluations of Γ. Hence NADT_⊕(f) ≤ |Γ|.

Bookkeeping after iteration i (superscript (i)): two parities δ₁, δ₂ get identified on every V_b iff δ₁+δ₂ ∈ span Γ^{(i)}. This partitions supp(f̂) into ℓ^{(i)} equivalence classes = cosets of span Γ^{(i)} meeting supp(f̂); the partition depends only on Γ^{(i)}, not on b. Class j has representative β_j^{(i)} and k_j^{(i)} elements β_j^{(i)}+α_{j,l}^{(i)}, α_{j,l}^{(i)} ∈ span Γ^{(i)}. Define
P_j^{(i)}(x) := Σ_{l=1}^{k_j^{(i)}} f̂(β_j^{(i)}+α_{j,l}^{(i)}) χ_{α_{j,l}^{(i)}}(x), so that f = Σ_{j=1}^{ℓ^{(i)}} P_j^{(i)}(x) χ_{β_j^{(i)}}(x),
and each P_j^{(i)} is constant on each V_b (it depends only on the queried parity values b), i.e., P_j^{(i)} is a multilinear polynomial in the variables {(−1)^{b_γ} : γ ∈ Γ^{(i)}} with k_j^{(i)} monomials. (Technicality: the paper ranges over all b ∈ F_2^{|Γ|}; for existence statements over b one should take Γ linearly independent — dependent parities cost no extra queries and empty V_b can be discarded.)

**Observation 3.1.** Σ_j k_j^{(i)} = s. *Proof:* the classes partition supp(f̂).

**Proposition 3.2.** |S^{(i)}| = ℓ^{(i)}.
*Proof:* ≤: on each V_b, the expansion of f|_{V_b} is Σ_j P_j^{(i)}(b) χ_{β_j^{(i)}}, one term per class, so each leaf's support ⊆ {β_j}. ≥: each P_j^{(i)} is a nonzero polynomial, hence nonzero at some assignment b; at that leaf the coefficient of β_j^{(i)} in f|_{V_b} is P_j^{(i)}(b) ≠ 0 (uses uniqueness of the restricted expansion), so β_j^{(i)} ∈ S^{(i)}.

**Lemma 3.3 (a leaf with large support exists).** After iteration i there is h ∈ F^{(i)} with |supp(ĥ)| ≥ (ℓ^{(i)})²/s.
*Proof:* |supp( f̂|_{V_b} )| = #{j : P_j^{(i)}(b) ≠ 0}. For random uniform b, each P_j^{(i)} is a nonzero multilinear polynomial with k_j^{(i)} monomials in the ±1 variables (−1)^{b_γ}, so by the Uncertainty Principle (Thm 2.4) Pr_b[P_j^{(i)}(b) ≠ 0] ≥ 1/k_j^{(i)}. Hence E_b|supp| ≥ Σ_j 1/k_j^{(i)} ≥ ℓ^{(i)}·(ℓ^{(i)}/Σ_j k_j^{(i)}) = (ℓ^{(i)})²/s by Jensen (convexity of 1/x, i.e., AM–HM) and Observation 3.1. Take h attaining the mean.

**Lemma 3.4 (sparsity of the chosen leaf lower-bounds the class-count drop).** Suppose neither f nor its complement is a character, and NADT runs t iterations. Let g^{(i)} be the leaf chosen in step (a) of iteration i, s^{(i)} = sparsity(ĝ^{(i)}), Δℓ^{(i)} = ℓ^{(i−1)} − ℓ^{(i)}. Then Δℓ^{(i)} ≥ s^{(i)}/2 for all i ∈ [t].
*Proof:* Let γ₁,…,γ_{n_{g^{(i)}}} be the queried parities; g^{(i)} is constant on some V_b.
- **Case s^{(i)} ≥ 2.** The restriction of g^{(i)} to V_b is the constant ±1, so every Fourier coefficient of g^{(i)}|_{V_b} is 0 or ±1. But by Parseval every coefficient of g^{(i)} satisfies |ĝ^{(i)}(α)| < 1 (sparsity ≥ 2 and Σ coef² = 1, all nonzero). If some α₁ ∈ supp(ĝ^{(i)}) were alone in its identification class, its coefficient would survive unchanged in the restriction — neither 0 nor ±1, contradiction (uses uniqueness of the restricted expansion). Hence **every** α₁ ∈ supp(ĝ^{(i)}) is identified with some other α₂ ∈ supp(ĝ^{(i)}): α₁+α₂ ∈ span{γ₁,…}. Crucially, identification depends only on the span, **not on b**: so in every leaf V_{b′}, every parity of supp(ĝ^{(i)}) merges with another one. Since supp(ĝ^{(i)}) ⊆ S^{(i−1)} (as classes/cosets), the number of classes drops by ≥ s^{(i)}/2; by Prop. 3.2, Δℓ^{(i)} ≥ s^{(i)}/2.
- **Case s^{(i)} = 1** (g^{(i)} = ±character): since f itself is not (±)a character, s^{(1)} = s ≥ 2, so this can only happen for i ≥ 2; for i ≥ 1 the zero vector 0 ∈ S^{(i)} (constant leaves exist), and querying g^{(i)}'s character merges its class with the class of 0, so Δℓ^{(i)} = 1 ≥ s^{(i)}/2.

**Proof of Theorem 1.2 (assembly).** If f or its complement is a character, dim ≤ 1. Else run NADT; let q^{(i)} = #queries in iteration i. By Lemma 1.3 applied to g^{(i)} (a Boolean function of sparsity s^{(i)}): q^{(i)} = O(√(s^{(i)})). By Lemma 3.4: q^{(i)}/Δℓ^{(i)} = O(1/√(s^{(i)})). By Lemma 3.3 (applied after iteration i−1) and maximality of g^{(i)}: s^{(i)} ≥ (ℓ^{(i−1)})²/s, so 1/√(s^{(i)}) ≤ √s/ℓ^{(i−1)}. Hence q^{(i)} = √s·O(Δℓ^{(i)}/ℓ^{(i−1)}). Since ℓ^{(0)} = s and ℓ^{(i−1)} = s − Σ_{j<i} Δℓ^{(j)}, each ratio Δℓ^{(i)}/ℓ^{(i−1)} is dominated by the harmonic block Σ_{k=ℓ^{(i)}+1}^{ℓ^{(i−1)}} 1/k, so Σ_i q^{(i)} ≤ √s·O(Σ_{k=1}^{s} 1/k) = O(√s log s). All leaves are then constant, so NADT_⊕(f) ≤ O(√s log s), and dim(f̂) = NADT_⊕(f) by Proposition 2.7. ∎

Informal engine of the proof: paying O(√(s^{(i)})) queries buys a class-count decrease of Ω(s^{(i)}) — an amortized price of O(1/√(s^{(i)})) per killed class — and Lemma 3.3 guarantees s^{(i)} stays large ((ℓ)²/s) as long as many classes ℓ remain, so the total price telescopes to √s times a harmonic sum.

---

## 3. Step-by-step audit against the checklist

Checklist: (a) orthonormality/Parseval/uniqueness of expansion; (b) Booleanness f²=1; (c) granularity/integrality of coefficients; (d) group structure of the spectrum; (e) behavior under affine restriction; (f) linear-algebra counting for linear forms.

| Step | Uses | Details |
|---|---|---|
| Lemma 2.2 (Parseval) | a, b | Orthonormality of characters + f² ≡ 1. Only unimodularity of f is needed (works verbatim for complex f with \|f\|=1, with \|f̂(γ)\|²). |
| Claim 2.3 (‖f̂‖₁ ≤ √s) | a, b | Cauchy–Schwarz + Parseval. Needs a genuine orthonormal-basis Parseval tied to the *same* support notion as s. |
| Thm 2.4 (uncertainty principle) | a, d | Multiplication by a character χ_T preserves the zero set (unimodular values) and the monomial count (group structure: χ_T·χ_γ = χ_{T+γ}, a bijection on monomials); then Parseval + Cauchy–Schwarz. Does *not* need p Boolean. |
| TWXZ Lemma 16 (folding) | a, d, e | Restriction to {χ_t=b} pairs coefficients along cosets of {0,t}: group structure + uniqueness of the restricted expansion; also the self-similarity: the restriction of a Boolean function to an affine subspace is again a Boolean function on F_2^{n−1} with the same Fourier formalism. ℓ₁ non-increase under folding is the triangle inequality on the paired sums. |
| TWXZ Prop 14 (autocorrelation) | a, b, d | Exactly f·f = 1 pushed through the convolution theorem: f̂ ⋆ f̂ = δ₀. Needs uniqueness (to equate coefficients) + Booleanness + the difference structure s+t=β (group). For unimodular complex f the identity becomes Σ_t f̂(t)·conj(f̂(t+β)) = δ_{β=0} — still true. |
| TWXZ Lemma 30, Phase 1 | a, b, d, e | Parseval lower-bounds the 2nd coefficient: 1 − a₁² ≤ a₂(A − a₁) (b via ‖f̂‖₂=1); sign-alignment of the top two coefficients uses that fold offsets are ±1 (real coefficients — see §4 for the complex caveat); folding = d,e. |
| TWXZ Lemma 30, Phase 2 | a, b, d, e | The exact P₊/P₋ mass balance is Prop 14 — pure Booleanness + uniqueness. Endgame "‖f̂‖₁ ≤ 1 ⟹ f=±χ" is Parseval again. **No fine-grained granularity (c) is used anywhere** — only the weak consequences of Parseval: "constant Boolean ⟹ coefficients ∈ {0,±1}" and "sparsity ≥ 2 ⟹ all \|coef\| < 1". |
| Prop 2.7 (NADT = dim) | a, d, f | (≤) span/basis counting of linear forms (f) + characters multiply within the group (d). (≥) uniqueness of the Fourier expansion (a) — this is the only reason "spectral span" = "functional dependence on parities". |
| NADT bookkeeping (classes, P_j) | d, e, f | Identification classes = cosets of span Γ: purely group-theoretic; independent of the leaf b (this exactness powers non-adaptivity). Also self-similarity of the category under restriction (e), and the exact equidistribution: independent parities take all 2^{|Γ|} value patterns, each on an affine subspace of the same size (f). |
| Obs 3.1 | d | Partition of supp into cosets. |
| Prop 3.2 | a, d | "P_j ≢ 0 ⟹ nonzero at some b" (uniqueness of multilinear representation) and "P_j(b) is *the* coefficient of β_j in f\|_{V_b}" (uniqueness of the restricted expansion). |
| Lemma 3.3 | a, d, f | Applies Thm 2.4 to P_j in the b-variables. Hidden but essential: the queried parities, as x ranges over F_2^n, induce the **uniform** distribution on b ∈ F_2^{|Γ|} (exact equidistribution of independent linear forms, f), so "random leaf" = "random b". Jensen is generic. |
| Lemma 3.4, Case 1 | a, b, (weak c), d, e | Constant restriction has coefficients 0/±1 (b); all coefficients of a sparsity ≥2 Boolean function have modulus < 1 (a+b; the only "granularity" used, and it follows from Parseval); surviving singleton coefficient is visible in the restriction (a, uniqueness); "merging in one leaf ⟹ merging in all leaves" (d: identification is a coset condition independent of b). |
| Lemma 3.4, Case 2 | a, d | 0 ∈ S^{(i)}; a character's class merges with the 0-class. |
| Thm 1.2 assembly | f + arithmetic | Harmonic-sum telescoping; ℓ^{(0)} = s; Prop 2.7 to convert queries to dimension. |

Summary of the audit: the proof leans on (a) constantly — Parseval three ways (Claim 2.3, Thm 2.4, Lemma 3.4) and uniqueness of the expansion four ways (Prop 14, Prop 2.7, Prop 3.2, Lemma 3.4); on (b) only through f·f̄ = 1 (so unimodularity suffices); on (c) not at all beyond "|coef|<1"; on (d) and (e) structurally everywhere; and on (f) through two *exact* linear-algebra facts: cosets of span Γ classify identification, and independent parities equidistribute exactly.

---

## 4. Assessment for the degree-3 analogue

Target setting: P a (possibly nonclassical) cubic polynomial F_2^n → (1/8)Z/Z, f = e(P) with values in μ₈; frank₃(f) = min k with f = Σ_{i≤k} c_i e(Q_i), deg Q_i ≤ 2 (nonclassical, values in (1/4)Z/Z, so e(Q_i) ∈ μ₄-valued phases); rank₃(P) = min r with P = Γ(Q₁,…,Q_r). Question: frank₃(e(P)) ≳ rank₃(P)²/polylog.

### 4.1 What survives if f is merely μ₈-valued (but the expansion is still in characters)

Everything that used Booleanness survives for unimodular f with the correct complex conjugates:
- Parseval: ‖f̂‖₂ = 1 needs only |f| ≡ 1.
- Prop 14 becomes Σ_t f̂(t)·conj(f̂(t+β)) = δ_{β=0} (from f·conj(f) = 1) — still an exact identity.
- "Constant unimodular function has spectrum {0} ∪ {one unimodular coefficient}" survives; "sparsity ≥ 2 ⟹ all |f̂| < 1" survives (Parseval).
- One genuine degradation: in TWXZ Phase 1, an F_2-fold offers only a ± choice, which aligns two *real* coefficients perfectly (|a₁|+|a₂|) but two *complex* coefficients only up to max(|a+b|,|a−b|) ≥ (|a|²+|b|²)^{1/2}. Naively this slows the boosting phase from O(A) folds to O(A²). For coefficients in the cyclotomic ring Z[ζ₈]·2^{−k} (which is what sparse μ₈-valued functions have) the phase misalignment per fold is bounded (cos π/8 factor if one can also multiply by i, e.g. by choosing the merge partner), so an O(A) or O(A log A) version is plausible but must be reproved; it is not free.
So: **the Boolean-vs-μ₈ axis is not the obstruction.** Sanyal's proof is really a proof about unimodular functions with a *unique, orthonormal, group-indexed* expansion.

### 4.2 What survives when characters are replaced by quadratic phases

Survives (structurally):
1. **Group structure (d).** Degree-≤2 nonclassical polynomials form an abelian group under addition and e(Q)e(Q′) = e(Q+Q′). So: multiplication by e(Q₀) is unimodular, preserves the zero set of any function, and maps k-term decompositions to k-term decompositions (frank₃ is invariant). The "identification classes = cosets of the subgroup generated by queried Q's" bookkeeping, the decomposition f = Σ_j P_j(x) e(β_j)(x) with P_j collecting one coset, and Observation 3.1 all make sense verbatim as *identities of decompositions*.
2. **Prop 2.7 analogue is definitional.** If e(P) is determined by the values Q₁(x),…,Q_t(x) then P = Γ(Q₁,…,Q_t) pointwise, so rank₃(P) ≤ t; conversely querying rank₃ many quadratics determines f. NAQDT(e(P)) = rank₃(P) with no uniqueness needed — precisely because rank₃ is *defined* functionally, whereas dim(f̂) needed uniqueness to coincide with its functional characterization. This is the one step that gets *easier*.
3. **Affine restriction monotonicity.** deg ≤ 2 is preserved under composition with affine maps, so frank₃(f|_V) ≤ frank₃(f) for affine V. (But see breakage 4: the *relevant* restrictions are no longer affine.)
4. **Derivatives as a substitute tool.** Δ_h f(x) = f(x+h)·conj(f(x)) = e(Δ_h P) has degree ≤ 2 phase and frank-type complexity ≤ frank₃(f)² — the degree-lowering operator exists (this is the actual entry point of higher-order Fourier analysis; note it parallels TWXZ's *other*, degree-based Lemma 24/26 route, not Sanyal's route).

Breaks fundamentally:
1. **(a) Orthonormality / uniqueness — the central breakage.** Quadratic phases are not orthogonal: ⟨e(Q), e(Q′)⟩ is a Gauss sum of modulus 2^{−rank(Q−Q′)/2}, nonzero whenever Q−Q′ has bounded rank, and decompositions f = Σ c_i e(Q_i) are wildly non-unique ("the coefficient of e(Q) in f" is not a well-defined notion). This kills, in order:
 - Claim 2.3: Σ|c_i| ≤ √k has no proof; without a Parseval, a minimal decomposition could a priori have huge, cancelling coefficients (the Gram matrix of the e(Q_i) can be near-singular).
 - Thm 2.4 (uncertainty): the proof normalizes by "the largest coefficient", a non-notion here; whether a nonzero k-term quadratic-phase combination must be nonzero on a ≥ 1/poly(k) fraction of points is itself open (subspace-indicator examples show 1/k is the best one could hope for; nothing rules out much smaller support without near-orthogonality).
 - Prop 3.2 and Lemma 3.4 Case 1: "the class-coefficient survives visibly in the restriction" and "constancy of the restriction forces every term to merge with another term mod the queried subgroup" both equate coefficients of two decompositions — illegal without uniqueness. Concretely, a constant function admits many k-term quadratic-phase decompositions with **no** two phases congruent modulo a given subgroup (Gauss-sum identities such as e(q) = 2^{−n/2} Σ_γ ±χ_γ for full-rank classical q, multiplied through by phases, manufacture such witnesses). So "leaf became constant ⟹ support halves" — the engine of Lemma 3.4 — is simply false for an arbitrary minimal decomposition.
 - TWXZ Prop 14 analogue: f·conj(f) = 1 expands to Σ_{i,j} c_i conj(c_j) e(Q_i − Q_j) = 1, but one cannot compare coefficients on the two sides; the exact P₊/P₋ mass balance that drives Phase 2 evaporates.
2. **(e) The category is not closed under the relevant restrictions.** The analogue of "query χ_γ and restrict to a hyperplane" is "query Q and restrict to a level set {Q = c}" — not an affine subspace, not a group; e(P) restricted there is not "e(cubic) on F_2^m". Sanyal's self-similar recursion (each leaf is again a Boolean function on a smaller F_2-vector space, with the same theory) has no direct counterpart. If one insists on affine restrictions only, restrictions do not reduce rank₃ the way they reduce dim, and the TWXZ folding endgame ("one more fold makes it constant") has no analogue.
3. **(f) Exact equidistribution fails.** In Lemma 3.3, "uniformly random leaf b" = "uniformly random x" because independent linear forms equidistribute exactly over F_2^{|Γ|}. A tuple (Q₁(x),…,Q_m(x)) equidistributes over (Z₄)^m only approximately, and only if the family {Q_i} is high-rank (regular) — Green–Tao / Kaufman–Lovett equidistribution. For a generic minimal decomposition the queried quadratics need not be regular, and the counting in Lemma 3.3 (and the very meaning of "the 2^{|Γ|} leaves partition the space evenly") acquires errors controlled by rank, not by dimension.
4. **The TWXZ merging/boosting dynamics.** Even granting a notion of "top coefficient" (fix one decomposition), the fold "merge Q_i with Q_j by conditioning on Q_i − Q_j" conditions on a quadratic — breakage 2 — and the increments/decrements of the potential functions (a₁ and ‖·‖₁) were justified by Parseval and Prop 14 — breakage 1. No step of Lemma 30's proof survives as stated. An analogue of Lemma 1.3 — "frank₃(e(P)) = k ⟹ P is constant on a common level set of O(√k) quadratics" — is exactly the missing ingredient, and nothing in the linear proof transfers to it.

### 4.3 Partial repairs and what a degree-3 proof would need

- **Approximate orthogonality after regularization.** If all pairwise differences Q_i − Q_j (i≠j) have rank ≥ R, then ⟨e(Q_i), e(Q_j)⟩ ≤ 2^{−R/2}, the Gram matrix is 2^{−R/2}k-close to identity, and one recovers: approximate Parseval (Σ|c_i|² = 1 ± ε), approximate uniqueness/rigidity (‖Σ c_i e(Q_i)‖₂ small ⟹ all |c_i| small), an approximate uncertainty principle, and approximate equidistribution of (Q_i(x))_i (fixing breakages 1 and 3 *simultaneously*, since both are rank-controlled). The program would be: regularize the minimal decomposition (refine {Q_i} to a high-rank family via the quadratic regularity machinery), then rerun Sanyal's amortized argument with ε-versions of Prop 3.2 / Lemma 3.3 / Lemma 3.4. The cost of regularization — how the number of terms and the coefficient ℓ₁-mass grow when refining k quadratics to rank ≥ R ≈ C log k — is the crux; known bounds are superpolynomial in general and would eat far more than the polylog budget unless the decomposition's minimality can be leveraged (e.g., minimal decompositions might be automatically "somewhat regular" — a rigidity statement that is currently unproven and is, in my assessment, the key new lemma to aim for).
- **Where the "b-space" viewpoint helps.** Once quadratics Q₁,…,Q_m are queried, the class-polynomials P_j(b) are genuine characters-in-b of (Z₄)^m — in b-space orthogonality is exact. So Lemma 3.3's uncertainty step survives *in b-space*; the only gap is transferring from uniform b to the distribution induced by x (equidistribution again — high rank suffices). This cleanly isolates breakage (f) from breakage (a).
- **Keep unimodularity, drop Booleanness.** As §4.1 shows, no step truly needs f ∈ {±1}; f·conj(f) = 1 is the right axiom and e(P) satisfies it. The μ₈-values only degrade sign-alignment constants.
- **Honest bottom line.** The skeleton (NAQDT = rank₃; coset bookkeeping; amortized charging of queries against destroyed classes) transfers. The three load-bearing walls do not: (i) an uncertainty principle for k-term quadratic-phase combinations, (ii) a rigidity/merging lemma for decompositions of constant functions ("constancy forces pairing mod the queried subgroup", true only approximately and only under high rank), (iii) a TWXZ-type certificate lemma "frank₃ = k ⟹ constant on a common level set of O(√k) quadratics". All three are open, all three reduce to rank/regularity control of minimal decompositions, and (iii) is where I would start, since in Sanyal's architecture it is the sole supplier of the √ in the exponent: Lemma 1.3 is the *only* place √s enters — the rest of the proof converts "codim O(√·) certificates" into "dimension O(√s log s)" by generic amortization that would transfer wholesale.

### 4.4 File pointers

- Sanyal PDF: /private/tmp/claude-501/-Users-farrokhlabib-Documents-stabrank-research/4974396d-8b0d-4b16-a166-1a42cd7eaa02/scratchpad/sanyal.pdf
- TWXZ PDF/text: same directory, twxz.pdf / twxz.txt (Lemma 30 proof at §5; Prop 14 and Lemma 16 in §2).
