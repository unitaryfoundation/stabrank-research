/-
The symmetric subspace `Sym_m` and the product vectors `φ_z^{⊗ m}`.

`symSpace m` is the span of the layer indicators `dickeVec m k`, `0 ≤ k ≤ m`
(Appendix `app:conventions` of the paper). The indicators have disjoint
supports and are nonzero, so they are linearly independent and
`finrank (symSpace m) = m + 1`; with `finrank_le_stabRankSub` this is the
dimension lower bound `m + 1 ≤ χ(Sym_m)` (`succ_le_stabRankSub_symSpace`).
`phiPow z m` is `φ_z^{⊗ m}` for `φ_z = |0⟩ + z |1⟩`, the vector with
amplitude `z^{|x|}`; its Dicke expansion `Σ_k z^k δ_{m,k}` (`phiPow_eq_sum`)
puts it in `symSpace m`.
-/
import Dicke.Common.SpanRank
import Dicke.DickeGeneral
import Dicke.W.Pairing

namespace StabRank

open Stabilizer

/-! ### Hamming weight -/

/-- `|x| ≤ n`. -/
theorem hammingWeight_le {n : ℕ} (x : Fin n → ZMod 2) : hammingWeight x ≤ n := by
  unfold hammingWeight
  calc ∑ i, (x i).val ≤ ∑ _i : Fin n, 1 :=
        Finset.sum_le_sum fun i _ => Nat.lt_succ_iff.mp (ZMod.val_lt (x i))
    _ = n := by simp

theorem dickeVec_eq_zero_of_lt {m k : ℕ} (h : m < k) : dickeVec m k = 0 := by
  funext idx
  simp only [dickeVec, Pi.zero_apply]
  rw [if_neg]
  have := hammingWeight_le (digitsP 2 m idx)
  omega

/-- The string `1^k 0^(n - k)`. -/
def wtStr (n k : ℕ) : Fin n → ZMod 2 := indStr n (fun i => i < k)

theorem hammingWeight_wtStr {n k : ℕ} (hk : k ≤ n) : hammingWeight (wtStr n k) = k := by
  unfold wtStr
  rw [hammingWeight_indStr]
  have h : (Finset.range n).filter (fun i => i < k) = Finset.range k := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_range]
    omega
  rw [h, Finset.card_range]

/-! ### The symmetric subspace -/

/-- **The symmetric subspace** `Sym_m`: the span of the layer indicators
    `δ_{m,k}`, `0 ≤ k ≤ m`. -/
noncomputable def symSpace (m : ℕ) : Submodule ℂ (Fin (2 ^ m) → ℂ) :=
  Submodule.span ℂ (Set.range fun k : Fin (m + 1) => dickeVec m k)

theorem dickeVec_mem_symSpace (m k : ℕ) : dickeVec m k ∈ symSpace m := by
  by_cases hk : k ≤ m
  · exact Submodule.subset_span ⟨⟨k, Nat.lt_succ_of_le hk⟩, rfl⟩
  · rw [dickeVec_eq_zero_of_lt (not_le.mp hk)]
    exact Submodule.zero_mem _

theorem symSpace_le_iff {m : ℕ} {V : Submodule ℂ (Fin (2 ^ m) → ℂ)} :
    symSpace m ≤ V ↔ ∀ k : Fin (m + 1), dickeVec m k ∈ V := by
  rw [symSpace, Submodule.span_le, Set.range_subset_iff]
  exact Iff.rfl

/-- The layer indicators are linearly independent (disjoint supports). -/
theorem dickeVec_linearIndependent (m : ℕ) :
    LinearIndependent ℂ fun k : Fin (m + 1) => dickeVec m k := by
  rw [linearIndependent_iff']
  intro s g hg k hk
  have h := congrFun hg ((digitsP 2 m).symm (wtStr m k))
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, dickeVec, Equiv.apply_symm_apply,
    Pi.zero_apply, hammingWeight_wtStr (Nat.lt_succ_iff.mp k.isLt)] at h
  rw [Finset.sum_eq_single k] at h
  · simpa using h
  · intro j _ hj
    have hne : (k : ℕ) ≠ (j : ℕ) := fun h' => hj (Fin.ext h'.symm)
    simp [hne]
  · intro hk'
    exact absurd hk hk'

theorem finrank_symSpace (m : ℕ) : Module.finrank ℂ (symSpace m) = m + 1 := by
  rw [symSpace, finrank_span_eq_card (dickeVec_linearIndependent m)]
  simp

/-- **The dimension lower bound** `m + 1 ≤ χ(Sym_m)`. -/
theorem succ_le_stabRankSub_symSpace (m : ℕ) : m + 1 ≤ stabRankSub 2 (symSpace m) := by
  have h := finrank_le_stabRankSub (p := 2) (symSpace m)
  rwa [finrank_symSpace] at h

/-! ### The product vectors `φ_z^{⊗ m}` -/

/-- `φ_z^{⊗ m}` for `φ_z = |0⟩ + z |1⟩`: the amplitude `z^{|x|}` at `x`. -/
noncomputable def phiPow (z : ℂ) (m : ℕ) : Fin (2 ^ m) → ℂ :=
  powVecP 2 (fun a => z ^ a.val) m

theorem phiPow_apply (z : ℂ) (m : ℕ) (idx : Fin (2 ^ m)) :
    phiPow z m idx = z ^ hammingWeight (digitsP 2 m idx) := by
  simp only [phiPow, powVecP, hammingWeight, Finset.prod_pow_eq_pow_sum]

/-- The Dicke expansion `φ_z^{⊗ m} = Σ_k z^k δ_{m,k}`. -/
theorem phiPow_eq_sum (z : ℂ) (m : ℕ) :
    phiPow z m = ∑ k : Fin (m + 1), z ^ (k : ℕ) • dickeVec m k := by
  funext idx
  rw [phiPow_apply, Finset.sum_apply]
  simp only [Pi.smul_apply, smul_eq_mul, dickeVec]
  have hw := hammingWeight_le (digitsP 2 m idx)
  rw [Finset.sum_eq_single ⟨hammingWeight (digitsP 2 m idx), Nat.lt_succ_of_le hw⟩]
  · simp
  · intro j _ hj
    have hne : hammingWeight (digitsP 2 m idx) ≠ (j : ℕ) := fun h => hj (Fin.ext h.symm)
    simp [hne]
  · intro h
    exact absurd (Finset.mem_univ _) h

theorem phiPow_mem_symSpace (z : ℂ) (m : ℕ) : phiPow z m ∈ symSpace m := by
  rw [phiPow_eq_sum]
  exact Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _ (dickeVec_mem_symSpace m k)

/-- A tensor power of a one-qubit stabilizer amplitude is a stabilizer state. -/
theorem isStabP_phiPow_of_one {z : ℂ} (hz : IsStabP 2 (phiPow z 1)) (m : ℕ) :
    IsStabP 2 (phiPow z m) := by
  induction m with
  | zero =>
    have h : phiPow z 0 = Pi.single ((digitsP 2 0).symm Fin.elim0) (1 : ℂ) := by
      funext idx
      rw [eq_of_fin_pow_zero idx ((digitsP 2 0).symm Fin.elim0)]
      simp [phiPow, powVecP]
    rw [h]
    exact isStabP_single 2 0 _
  | succ m ih =>
    change IsStabP 2 (powVecP 2 _ (m + 1))
    rw [← tensorP_powVecP]
    exact ih.tensor hz

end StabRank
