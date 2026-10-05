/-
**The symmetry lemma** (Lemma `lem:symmetry` of the paper; card S0316 of the
ledger). A Hermitian Pauli operator is `μ X^a Z^z` with `IsHermPauli a z μ`
(so that it squares to the identity), and `Π = (1 + μ' X^a' Z^z')/2` is the
projector `pauliProj a' z' μ'` of `Dicke.W.Pauli`.

Let `P = μ X^a Z^z` be Hermitian with `P φ = ±φ`, and let `Q = μ' X^a' Z^z'`
be Hermitian with `X^a' Z^z'` anticommuting with `X^a Z^z`. Then
`χ(Π_Q φ) = χ(φ)` (`stabRankP_pauliProj_eq_of_anticomm`; both signs of `Q`
are covered because `μ'` ranges over both Hermitian scalars), because
`Π_P Π_Q φ = φ/2` (`pauliProj_pauliProj_of_anticomm`) and Pauli projections
do not increase `χ` (`stabRankP_pauliProj_le`). Consequently every term `s`
of every optimal decomposition of `φ` satisfies `P s = ±s`
(`symmetry_terms`): otherwise the commutant lemma
`IsStabP.eigen_or_anticomm_kill` gives a Hermitian projector `Π_Q` killing
`s` with `Q` anticommuting with `P`, and `stabRankP_pauliProj_add_one_le`
gives `χ(Π_Q φ) + 1 ≤ χ(φ)`.

The paper's hypothesis `φ ≠ 0` is not needed: for `φ = 0` the optimal
decomposition is empty.
-/
import Dicke.Sym.Commutant
import Dicke.W.ProjSep

namespace StabRank

open Stabilizer

/-! ### The free projection -/

/-- `Π_P Π_Q φ = φ/2` when `P φ = φ` and `Q` anticommutes with `P`. -/
theorem pauliProj_pauliProj_of_anticomm {n : ℕ} {a z a' z' : Fin n → ZMod 2} {μ μ' : ℂ}
    (hanti : PauliAnticomm a z a' z') {φ : Fin (2 ^ n) → ℂ} (hφ : μ • pauliVec a z φ = φ) :
    pauliProj a z μ (pauliProj a' z' μ' φ) = (1 / 2 : ℂ) • φ := by
  have h1 : μ • pauliVec a z (pauliVec a' z' φ) = -pauliVec a' z' φ := by
    rw [pauliVec_pauliVec_of_anticomm hanti, smul_neg, ← pauliVec_smul, hφ]
  unfold pauliProj
  rw [pauliVec_smul, pauliVec_add, pauliVec_smul]
  funext idx
  have h1' := congrFun h1 idx
  have hφ' := congrFun hφ idx
  simp only [Pi.smul_apply, Pi.add_apply, Pi.neg_apply, smul_eq_mul] at h1' hφ' ⊢
  linear_combination (1 / 4 : ℂ) * hφ' + (1 / 4 * μ') * h1'

/-- **Projection onto the anticommuting Pauli preserves the rank.** If
    `μ X^a Z^z` is Hermitian with `μ X^a Z^z φ = ±φ`, and `μ' X^a' Z^z'` is
    Hermitian with `X^a' Z^z'` anticommuting with `X^a Z^z`, then
    `χ((1 + μ' X^a' Z^z') φ / 2) = χ(φ)`. -/
theorem stabRankP_pauliProj_eq_of_anticomm {n : ℕ} {a z : Fin n → ZMod 2} {μ : ℂ}
    (hμ : IsHermPauli a z μ) {φ : Fin (2 ^ n) → ℂ}
    (hφ : μ • pauliVec a z φ = φ ∨ μ • pauliVec a z φ = -φ)
    {a' z' : Fin n → ZMod 2} {μ' : ℂ} (hμ' : IsHermPauli a' z' μ')
    (hanti : PauliAnticomm a z a' z') :
    stabRankP 2 (pauliProj a' z' μ' φ) = stabRankP 2 φ := by
  have key : ∀ ν : ℂ, IsHermPauli a z ν → ν • pauliVec a z φ = φ →
      stabRankP 2 (pauliProj a' z' μ' φ) = stabRankP 2 φ := by
    intro ν hν hνφ
    refine le_antisymm (stabRankP_pauliProj_le hμ' φ) ?_
    have h := stabRankP_pauliProj_le hν (pauliProj a' z' μ' φ)
    rw [pauliProj_pauliProj_of_anticomm hanti hνφ, stabRankP_smul _ (by norm_num)] at h
    exact h
  rcases hφ with h | h
  · exact key μ hμ h
  · refine key (-μ) ?_ ?_
    · unfold IsHermPauli at hμ ⊢
      rw [neg_sq]
      exact hμ
    · rw [neg_smul, h, neg_neg]

/-! ### Optimal decompositions -/

/-- An optimal decomposition exists. -/
theorem exists_optimal_decomp {n : ℕ} (ψ : Fin (2 ^ n) → ℂ) :
    ∃ S : Finset (Fin (2 ^ n) → ℂ), S.card = stabRankP 2 ψ ∧ (∀ σ ∈ S, IsStabP 2 σ) ∧
      ψ ∈ Submodule.span ℂ (S : Set (Fin (2 ^ n) → ℂ)) :=
  Nat.sInf_mem (decompCardsP_nonempty 2 n ψ)

/-! ### Every term of an optimal decomposition is an eigenvector -/

/-- **The symmetry lemma.** Let `μ X^a Z^z` be Hermitian with
    `μ X^a Z^z φ = ±φ`, and let `S` be an optimal decomposition of `φ` into
    stabilizer states (`|S| = χ(φ)`). Then `μ X^a Z^z s = ±s` for every
    `s ∈ S`. -/
theorem symmetry_terms {n : ℕ} {a z : Fin n → ZMod 2} {μ : ℂ} (hμ : IsHermPauli a z μ)
    {φ : Fin (2 ^ n) → ℂ} (hφ : μ • pauliVec a z φ = φ ∨ μ • pauliVec a z φ = -φ)
    (S : Finset (Fin (2 ^ n) → ℂ)) (hS : ∀ σ ∈ S, IsStabP 2 σ)
    (hspan : φ ∈ Submodule.span ℂ (S : Set (Fin (2 ^ n) → ℂ))) (hopt : S.card = stabRankP 2 φ) :
    ∀ s ∈ S, μ • pauliVec a z s = s ∨ μ • pauliVec a z s = -s := by
  intro s hs
  rcases (hS s hs).eigen_or_anticomm_kill a z hμ with h | ⟨a', z', μ', hμ', hkill, hanti⟩
  · exact h
  · exfalso
    have h1 := stabRankP_pauliProj_add_one_le hμ' φ S hS hspan hs hkill
    rw [stabRankP_pauliProj_eq_of_anticomm hμ hφ hμ' hanti, hopt] at h1
    omega

/-- **The sign is the sign of `φ`**: if `μ X^a Z^z φ = φ`, every term of an
    optimal decomposition satisfies `μ X^a Z^z s = s` (the sign `-` is
    excluded, since the projector `(1 + μ X^a Z^z)/2` fixes `φ` and would
    kill `s`). -/
theorem symmetry_terms_eq {n : ℕ} {a z : Fin n → ZMod 2} {μ : ℂ} (hμ : IsHermPauli a z μ)
    {φ : Fin (2 ^ n) → ℂ} (hφ : μ • pauliVec a z φ = φ)
    (S : Finset (Fin (2 ^ n) → ℂ)) (hS : ∀ σ ∈ S, IsStabP 2 σ)
    (hspan : φ ∈ Submodule.span ℂ (S : Set (Fin (2 ^ n) → ℂ))) (hopt : S.card = stabRankP 2 φ) :
    ∀ s ∈ S, μ • pauliVec a z s = s := by
  intro s hs
  rcases symmetry_terms hμ (Or.inl hφ) S hS hspan hopt s hs with h | h
  · exact h
  · exfalso
    have hkill : pauliProj a z μ s = 0 := (pauliProj_eq_zero_iff _ _ _ _).mpr h
    have h1 := stabRankP_pauliProj_add_one_le hμ φ S hS hspan hs hkill
    rw [(pauliProj_eq_self_iff _ _ _ _).mpr hφ] at h1
    omega

/-- The symmetry lemma in eigenvector form: every term of an optimal
    decomposition is an eigenvector of `X^a Z^z`. -/
theorem symmetry_terms_eigen {n : ℕ} {a z : Fin n → ZMod 2} {μ : ℂ} (hμ : IsHermPauli a z μ)
    {φ : Fin (2 ^ n) → ℂ} (hφ : μ • pauliVec a z φ = φ ∨ μ • pauliVec a z φ = -φ)
    (S : Finset (Fin (2 ^ n) → ℂ)) (hS : ∀ σ ∈ S, IsStabP 2 σ)
    (hspan : φ ∈ Submodule.span ℂ (S : Set (Fin (2 ^ n) → ℂ))) (hopt : S.card = stabRankP 2 φ) :
    ∀ s ∈ S, ∃ θ : ℂ, pauliVec a z s = θ • s :=
  fun s hs => eigen_of_pm hμ (symmetry_terms hμ hφ S hS hspan hopt s hs)

/-- **Every Pauli symmetry of `φ` commutes with every Lagrangian element of
    every term**: if `μ' X^a' Z^z'` is Hermitian and its projector kills a
    term `s` of an optimal decomposition, `X^a' Z^z'` commutes with
    `X^a Z^z`. -/
theorem symmetry_comm {n : ℕ} {a z : Fin n → ZMod 2} {μ : ℂ} (hμ : IsHermPauli a z μ)
    {φ : Fin (2 ^ n) → ℂ} (hφ : μ • pauliVec a z φ = φ ∨ μ • pauliVec a z φ = -φ)
    (S : Finset (Fin (2 ^ n) → ℂ)) (hS : ∀ σ ∈ S, IsStabP 2 σ)
    (hspan : φ ∈ Submodule.span ℂ (S : Set (Fin (2 ^ n) → ℂ))) (hopt : S.card = stabRankP 2 φ)
    {s : Fin (2 ^ n) → ℂ} (hs : s ∈ S) {a' z' : Fin n → ZMod 2} {μ' : ℂ}
    (hμ' : IsHermPauli a' z' μ') (hkill : pauliProj a' z' μ' s = 0) :
    ((-1 : ℂ) ^ (zdot z a' + zdot z' a)) = 1 := by
  obtain ⟨θ, hθ⟩ := symmetry_terms_eigen hμ hφ S hS hspan hopt s hs
  exact neg_one_pow_eq_one_of_eigen (hS s hs).ne_zero hθ (eigen_of_kill hμ' hkill)

end StabRank
