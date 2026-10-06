/-
**The bipartite comparison** (Proposition `prop:bipartite` of the paper, the
finite inequalities behind Theorem `thm:sandwich`; card S0320 of the
ledger).

* `gamma_le_dicke_two`: `γ(a, b) ≤ χ(δ_{a+b,2})`. The product
  `Π⁻_{Z_L} Π⁻_{Z_R}` of the odd-parity projectors of the two blocks
  `L = {0, …, a-1}` and `R = {a, …, a+b-1}` keeps exactly the weight-two
  strings with one `1` in each block, so it maps `δ_{a+b,2}` to
  `W_a ⊗ W_b` (`proj_proj_dickeVec_two`), and Pauli projections do not
  increase `χ` (`stabRankP_pauliProj_le`). The paper states this for every
  bipartition `A ⊔ B`; the version here is the bipartition into the first
  `a` and the last `b` coordinates, the other bipartitions being qubit
  permutations of it.
* `dicke_two_double_le`: `χ(δ_{2m,2}) ≤ 2 χ(δ_{m,2}) + γ(m, m)`, from the
  edge partition `K_{2m} = K_m + K_m + K_{m,m}`, that is
  `δ_{2m,2} = δ_{m,2} ⊗ |0^m⟩ + |0^m⟩ ⊗ δ_{m,2} + W_m ⊗ W_m`
  (`dickeVec_two_split`), subadditivity (`stabRankP_add_le`), and the
  product bound with a stabilizer factor.
-/
import Dicke.Sym.Gamma
import Dicke.Sym.Parity
import Dicke.W.Pairing

namespace StabRank

open Stabilizer

/-! ### The odd-parity projector -/

/-- `(1 - Z^w)/2` keeps the strings with `⟨w, x⟩` odd. -/
theorem pauliProj_zero_neg_one_apply {n : ℕ} (w : Fin n → ZMod 2) (v : Fin (2 ^ n) → ℂ)
    (x : Fin n → ZMod 2) :
    pauliProj 0 w (-1) v ((digitsP 2 n).symm x)
      = if Odd (zdot w x) then v ((digitsP 2 n).symm x) else 0 := by
  rw [pauliProj_apply, add_zero]
  rcases Nat.even_or_odd (zdot w x) with h | h
  · rw [h.neg_one_pow, if_neg (Nat.not_odd_iff_even.mpr h)]
    ring
  · rw [h.neg_one_pow, if_pos h]
    ring

theorem isHermPauli_zero_neg_one {n : ℕ} (w : Fin n → ZMod 2) : IsHermPauli 0 w (-1) := by
  unfold IsHermPauli
  rw [zdot_zero_right, pow_zero, mul_one, neg_one_sq]

/-- `Π⁻_{Z_L} Π⁻_{Z_R} δ_{a+b,2} = W_a ⊗ W_b`. -/
theorem proj_proj_dickeVec_two (a b : ℕ) :
    pauliProj 0 (indic (leftBlock a b)) (-1)
        (pauliProj 0 (indic (rightBlock a b)) (-1) (dickeVec (a + b) 2))
      = tensorP 2 (wVec a) (wVec b) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (a + b)).symm.surjective idx
  rw [pauliProj_zero_neg_one_apply, pauliProj_zero_neg_one_apply, tensorP_wVec_apply,
    dickeVec_apply', zdot_indic, zdot_indic, card_filter_leftBlock, card_filter_rightBlock,
    hammingWeight_split]
  have key : ∀ p q : ℕ,
      (if Odd p then (if Odd q then (if p + q = 2 then (1 : ℂ) else 0) else 0) else 0)
        = (if p = 1 then 1 else 0) * (if q = 1 then 1 else 0) := by
    intro p q
    simp only [Nat.odd_iff]
    split_ifs <;> first | (exfalso; omega) | simp
  exact key _ _

/-- **`γ(a, b) ≤ χ(δ_{a+b,2})`** (Proposition `prop:bipartite`, first
    claim, for the bipartition into the first `a` and the last `b`
    coordinates). -/
theorem gamma_le_dicke_two (a b : ℕ) : gamma a b ≤ stabRankP 2 (dickeVec (a + b) 2) := by
  unfold gamma
  rw [← proj_proj_dickeVec_two]
  exact le_trans (stabRankP_pauliProj_le (isHermPauli_zero_neg_one _) _)
    (stabRankP_pauliProj_le (isHermPauli_zero_neg_one _) _)

/-! ### The edge partition `K_{2m} = K_m + K_m + K_{m,m}` -/

/-- `δ_{2m,2} = δ_{m,2} ⊗ |0^m⟩ + |0^m⟩ ⊗ δ_{m,2} + W_m ⊗ W_m`. -/
theorem dickeVec_two_split (m : ℕ) :
    dickeVec (m + m) 2
      = tensorP 2 (dickeVec m 2) (dickeVec m 0) + tensorP 2 (dickeVec m 0) (dickeVec m 2)
        + tensorP 2 (wVec m) (wVec m) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (m + m)).symm.surjective idx
  simp only [Pi.add_apply, tensorP, Equiv.apply_symm_apply, dickeVec_apply', wVec_apply,
    hammingWeight_split]
  have key : ∀ p q : ℕ, (if p + q = 2 then (1 : ℂ) else 0)
      = (if p = 2 then 1 else 0) * (if q = 0 then 1 else 0)
        + (if p = 0 then 1 else 0) * (if q = 2 then 1 else 0)
        + (if p = 1 then 1 else 0) * (if q = 1 then 1 else 0) := by
    intro p q
    split_ifs <;> first | (exfalso; omega) | simp
  exact key _ _

/-- **`χ(δ_{2m,2}) ≤ 2 χ(δ_{m,2}) + γ(m, m)`** (Proposition
    `prop:bipartite`, second claim). -/
theorem dicke_two_double_le (m : ℕ) :
    stabRankP 2 (dickeVec (m + m) 2) ≤ 2 * stabRankP 2 (dickeVec m 2) + gamma m m := by
  rw [dickeVec_two_split]
  have h1 : stabRankP 2 (tensorP 2 (dickeVec m 2) (dickeVec m 0)) ≤ stabRankP 2 (dickeVec m 2) :=
    stabRankP_tensorP_le_of_isStabP _ (isStabP_dickeVec_zero m)
  have h2 : stabRankP 2 (tensorP 2 (dickeVec m 0) (dickeVec m 2)) ≤ stabRankP 2 (dickeVec m 2) :=
    le_trans (stabRankP_tensor_le _ _)
      (le_trans (Nat.mul_le_mul_right _ (stabRankP_le_one_of_isStabP (isStabP_dickeVec_zero m)))
        (by simp))
  have h3 := stabRankP_add_le
    (tensorP 2 (dickeVec m 2) (dickeVec m 0) + tensorP 2 (dickeVec m 0) (dickeVec m 2))
    (tensorP 2 (wVec m) (wVec m))
  have h4 := stabRankP_add_le (tensorP 2 (dickeVec m 2) (dickeVec m 0))
    (tensorP 2 (dickeVec m 0) (dickeVec m 2))
  unfold gamma
  omega

end StabRank
