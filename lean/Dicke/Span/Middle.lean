/-
**Corollary `cor:middle`**: `χ(T^{⊗ m}) ≤ χ(Sym_m) ≤ (m + 1) χ(δ_{2m,m})`, and
`χ(δ_{m,k}) ≤ χ(δ_{2m,m})` for every `k`.

`T^{⊗ m} = φ_ω^{⊗ m}` lies in `Sym_m`, which gives the first inequality
through `stabRankP_le_stabRankSub`. For the second, `δ_{m,k}` is a coordinate
restriction of `δ_{2m,m}`: slicing `m - k` qubits at `1` and `k` qubits at
`0` (`sliceP_dickeVec_one`, `sliceP_dickeVec_zero` of `DickeShared`,
iterated), and slicing does not increase the rank (`stabRankP_sliceP_le`).
`Sym_m` is spanned by the `m + 1` indicators, so its spanning number is at
most the sum of their ranks (`stabRankSub_span_range_le_sum`).
-/
import Dicke.Span.Sym
import Dicke.Span.Spanning
import Dicke.Injection

namespace StabRank

open Stabilizer

/-! ### Coordinate restrictions of the middle layer -/

theorem stabRankP_dickeVec_le_add_left (n k j : ℕ) :
    stabRankP 2 (dickeVec n k) ≤ stabRankP 2 (dickeVec (n + j) k) := by
  induction j with
  | zero => exact le_rfl
  | succ j ih => exact le_trans ih (stabRankP_dickeVec_le_succ_left (n + j) k)

theorem stabRankP_dickeVec_le_add_right (n k j : ℕ) :
    stabRankP 2 (dickeVec n k) ≤ stabRankP 2 (dickeVec (n + j) (k + j)) := by
  induction j with
  | zero => exact le_rfl
  | succ j ih => exact le_trans ih (stabRankP_dickeVec_le_succ_right (n + j) (k + j))

/-- `χ(δ_{m,k}) ≤ χ(δ_{2m,m})` for every `k` (the layers of `Sym_m` are
    restrictions of the middle layer on `2m` qubits). -/
theorem stabRankP_dickeVec_le_middle (m k : ℕ) :
    stabRankP 2 (dickeVec m k) ≤ stabRankP 2 (dickeVec (2 * m) m) := by
  by_cases hk : k ≤ m
  · have h1 := stabRankP_dickeVec_le_add_right m k (m - k)
    have h2 := stabRankP_dickeVec_le_add_left (m + (m - k)) (k + (m - k)) k
    rw [show k + (m - k) = m by omega] at h1 h2
    rw [show m + (m - k) + k = 2 * m by omega] at h2
    exact le_trans h1 h2
  · rw [dickeVec_eq_zero_of_lt (not_le.mp hk), stabRankP_zero']
    exact Nat.zero_le _

/-! ### The spanning number of `Sym_m` against the middle layer -/

theorem stabRankSub_symSpace_le_sum (m : ℕ) :
    stabRankSub 2 (symSpace m) ≤ ∑ k : Fin (m + 1), stabRankP 2 (dickeVec m k) :=
  stabRankSub_span_range_le_sum _

/-- `χ(Sym_m) ≤ (m + 1) χ(δ_{2m,m})`. -/
theorem stabRankSub_symSpace_le_middle (m : ℕ) :
    stabRankSub 2 (symSpace m) ≤ (m + 1) * stabRankP 2 (dickeVec (2 * m) m) := by
  refine le_trans (stabRankSub_symSpace_le_sum m) ?_
  have h := Finset.sum_le_card_nsmul (Finset.univ : Finset (Fin (m + 1)))
    (fun k => stabRankP 2 (dickeVec m k)) (stabRankP 2 (dickeVec (2 * m) m))
    (fun k _ => stabRankP_dickeVec_le_middle m k)
  simpa using h

/-! ### `T^{⊗ m}` lies in `Sym_m` -/

theorem magicT_eq_phiPow (m : ℕ) : magicT m = phiPow omega8 m := rfl

theorem magicT_mem_symSpace (m : ℕ) : magicT m ∈ symSpace m := by
  rw [magicT_eq_phiPow]
  exact phiPow_mem_symSpace omega8 m

/-- `χ(T^{⊗ m}) ≤ χ(Sym_m)`. -/
theorem stabRankP_magicT_le_stabRankSub_symSpace (m : ℕ) :
    stabRankP 2 (magicT m) ≤ stabRankSub 2 (symSpace m) :=
  stabRankP_le_stabRankSub (magicT_mem_symSpace m)

/-- **Corollary `cor:middle`**: `χ(T^{⊗ m}) ≤ χ(Sym_m) ≤ (m + 1) χ(δ_{2m,m})`. -/
theorem middle_layer (m : ℕ) :
    stabRankP 2 (magicT m) ≤ stabRankSub 2 (symSpace m) ∧
      stabRankSub 2 (symSpace m) ≤ (m + 1) * stabRankP 2 (dickeVec (2 * m) m) :=
  ⟨stabRankP_magicT_le_stabRankSub_symSpace m, stabRankSub_symSpace_le_middle m⟩

end StabRank
