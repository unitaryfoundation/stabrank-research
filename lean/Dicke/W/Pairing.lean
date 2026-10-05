/-
**The pairing upper bound and the W theorem** (plan W3 of `PLAN.md`; Lemma
`lem:pairing` of the paper and the equality of Theorem `thm:W`).

`χ(W_n) ≤ ⌈n/2⌉` by induction in steps of two: on `n + 2` qubits,

  W_{n+2} = W_n ⊗ |00⟩ + |0^n⟩ ⊗ (|01⟩ + |10⟩),

the first summand has rank at most `χ(W_n)` (a product with a point mass,
`stabRankP_tensor_le`), the second is a stabilizer state (a product of a
point mass and a two-point indicator, `isStabP_twoPoint`), and the rank is
subadditive (`stabRankP_add_le`). The bases are `W_0 = 0` and `W_1 = |1⟩`.
With `w_lower` of `Dicke.W.Lower` this is `w_theorem : χ(W_n) = ⌈n/2⌉`.
-/
import Dicke.W.Lower

namespace StabRank

open Stabilizer

/-! ### Subadditivity and the rank of zero -/

theorem stabRankP_zero' {n : ℕ} : stabRankP 2 (0 : Fin (2 ^ n) → ℂ) = 0 := by
  classical
  refine Nat.eq_zero_of_le_zero ?_
  have h := Stabilizer.stabRank_le_of_decomp (IsStab := IsStabP 2) (ψ := (0 : Fin (2 ^ n) → ℂ))
    (S := ∅) (fun σ hσ => absurd hσ (Finset.notMem_empty σ)) (Submodule.zero_mem _)
  simpa using h

theorem stabRankP_add_le {n : ℕ} (ψ φ : Fin (2 ^ n) → ℂ) :
    stabRankP 2 (ψ + φ) ≤ stabRankP 2 ψ + stabRankP 2 φ := by
  classical
  obtain ⟨S, hS, hSstab, hSspan⟩ := Nat.sInf_mem (decompCardsP_nonempty 2 n ψ)
  obtain ⟨T, hT, hTstab, hTspan⟩ := Nat.sInf_mem (decompCardsP_nonempty 2 n φ)
  unfold stabRankP Stabilizer.stabRank
  rw [← hS, ← hT]
  refine le_trans (Stabilizer.stabRank_le_of_decomp (S := S ∪ T) ?_ ?_) (Finset.card_union_le S T)
  · intro σ hσ
    rcases Finset.mem_union.mp hσ with h | h
    · exact hSstab σ h
    · exact hTstab σ h
  · rw [Finset.coe_union]
    exact Submodule.add_mem _ (Submodule.span_mono Set.subset_union_left hSspan)
      (Submodule.span_mono Set.subset_union_right hTspan)

/-! ### Point masses and two-point indicators -/

/-- A Dicke vector whose weight condition picks one string is a point mass. -/
theorem dickeVec_eq_single_of {n k : ℕ} (x0 : Fin n → ZMod 2)
    (h : ∀ x : Fin n → ZMod 2, hammingWeight x = k ↔ x = x0) :
    dickeVec n k = Pi.single ((digitsP 2 n).symm x0) 1 := by
  funext idx
  rw [Pi.single_apply]
  simp only [dickeVec, h, Equiv.eq_symm_apply]

theorem hammingWeight_eq_zero_iff {n : ℕ} (x : Fin n → ZMod 2) : hammingWeight x = 0 ↔ x = 0 := by
  unfold hammingWeight
  rw [Finset.sum_eq_zero_iff]
  constructor
  · intro h
    funext i
    exact (ZMod.val_eq_zero _).mp (h i (Finset.mem_univ i))
  · rintro rfl i _
    simp

theorem dickeVec_zero_eq_single (n : ℕ) : dickeVec n 0 = Pi.single ((digitsP 2 n).symm 0) 1 :=
  dickeVec_eq_single_of 0 hammingWeight_eq_zero_iff

theorem isStabP_dickeVec_zero (n : ℕ) : IsStabP 2 (dickeVec n 0) := by
  rw [dickeVec_zero_eq_single]
  exact isStabP_single 2 n _

theorem dickeVec_one_one_eq_single : dickeVec 1 1 = Pi.single ((digitsP 2 1).symm (Pi.single 0 1)) 1 := by
  refine dickeVec_eq_single_of _ fun x => ?_
  rw [hammingWeight_eq_one_iff, Fin.exists_fin_one]

/-- The indicator of two distinct strings `p`, `q`. -/
noncomputable def twoPoint (n : ℕ) (p q : Fin n → ZMod 2) : Fin (2 ^ n) → ℂ :=
  fun idx => (if digitsP 2 n idx = p then 1 else 0) + (if digitsP 2 n idx = q then 1 else 0)

theorem affinePtP_two_zero {n : ℕ} (p q : Fin n → ZMod 2) :
    affinePtP p (fun _ : Fin 1 => p + q) ![0] = p := by
  funext i
  simp [affinePtP]

theorem affinePtP_two_one {n : ℕ} (p q : Fin n → ZMod 2) :
    affinePtP p (fun _ : Fin 1 => p + q) ![1] = q := by
  funext i
  simp only [affinePtP, Fin.sum_univ_one, Matrix.cons_val_zero, one_mul, Pi.add_apply]
  rw [← add_assoc, zmod2_add_self, zero_add]

theorem quadPhaseP_zero_zero {k : ℕ} (y : Fin k → ZMod 2) :
    quadPhaseP (p := 2) (0 : Fin k → Fin k → ZMod 2) (0 : Fin k → ZMod (stabPeriod 2)) y = 0 := by
  simp [quadPhaseP]

/-- `twoPoint n p q` is the `stabTerm` with base point `p`, one generator
    `p + q`, and no phase. -/
theorem twoPoint_eq_stabTerm {n : ℕ} (p q : Fin n → ZMod 2) :
    twoPoint n p q = stabTerm 2 n 1 p (fun _ => p + q) 0 0 := by
  funext idx
  simp only [twoPoint, stabTerm, stabVecP_two_k1, affinePtP_two_zero, affinePtP_two_one,
    quadPhaseP_zero_zero, pow_zero]

theorem isStabP_twoPoint {n : ℕ} (p q : Fin n → ZMod 2) (hpq : p ≠ q) :
    IsStabP 2 (twoPoint n p q) := by
  rw [twoPoint_eq_stabTerm]
  obtain ⟨i, hi⟩ := Function.ne_iff.mp hpq
  refine isStabP_stabTerm 2 n 1 p (fun _ => p + q) 0 0
    (affinePtP_injective_of_pivots p _ (fun _ => i) fun j j' => ?_)
  rw [Fin.fin_one_eq_zero j, Fin.fin_one_eq_zero j', if_pos rfl]
  rcases zmod2_cases (p i) with h0 | h1 <;> rcases zmod2_cases (q i) with h0' | h1'
  · exact absurd (h0.trans h0'.symm) hi
  · simp [h0, h1']
  · simp [h1, h0']
  · exact absurd (h1.trans h1'.symm) hi

/-- `|01⟩ + |10⟩ = D(2, 1)` is a stabilizer state. -/
theorem isStabP_dickeVec_two_one : IsStabP 2 (dickeVec 2 1) := by
  have h : dickeVec 2 1 = twoPoint 2 (Pi.single 0 1) (Pi.single 1 1) := by
    funext idx
    simp only [dickeVec, twoPoint, hammingWeight_eq_one_iff]
    rw [← sum_ite_eq_single (digitsP 2 2 idx), Fin.sum_univ_two]
  rw [h]
  exact isStabP_twoPoint _ _ (by
    intro h
    have := congrFun h 0
    simp at this)

/-! ### The decomposition `W_{n+2} = W_n ⊗ |00⟩ + |0^n⟩ ⊗ (|01⟩ + |10⟩)` -/

theorem hammingWeight_split {n m : ℕ} (x : Fin (n + m) → ZMod 2) :
    hammingWeight x = hammingWeight (splitLP x) + hammingWeight (splitRP x) := by
  unfold hammingWeight
  rw [Fin.sum_univ_add]
  rfl

theorem tensorP_dickeVec_apply (n m k k' : ℕ) (idx : Fin (2 ^ (n + m))) :
    tensorP 2 (dickeVec n k) (dickeVec m k') idx
      = (if hammingWeight (splitLP (digitsP 2 (n + m) idx)) = k then 1 else 0)
        * (if hammingWeight (splitRP (digitsP 2 (n + m) idx)) = k' then 1 else 0) := by
  simp only [tensorP, dickeVec, Equiv.apply_symm_apply]

theorem wVec_succ_succ (n : ℕ) :
    wVec (n + 2) = tensorP 2 (dickeVec n 1) (dickeVec 2 0) + tensorP 2 (dickeVec n 0) (dickeVec 2 1) := by
  funext idx
  rw [Pi.add_apply, tensorP_dickeVec_apply, tensorP_dickeVec_apply, wVec, dickeVec,
    hammingWeight_split]
  split_ifs <;> first | (exfalso; omega) | norm_num

/-! ### The upper bound and the theorem -/

theorem wVec_zero : wVec 0 = 0 := by
  funext idx
  simp [wVec, dickeVec, hammingWeight]

/-- `χ(W_n) ≤ ⌈n/2⌉` (Lemma `lem:pairing`). -/
theorem w_upper : ∀ n : ℕ, stabRankP 2 (wVec n) ≤ (n + 1) / 2
  | 0 => by
    rw [wVec_zero, stabRankP_zero']
  | 1 => by
    rw [wVec, dickeVec_one_one_eq_single]
    exact stabRankP_le_one_of_isStabP (isStabP_single 2 1 _)
  | n + 2 => by
    rw [wVec_succ_succ]
    refine le_trans (stabRankP_add_le _ _) ?_
    have h1 : stabRankP 2 (tensorP 2 (dickeVec n 1) (dickeVec 2 0)) ≤ stabRankP 2 (wVec n) := by
      refine le_trans (stabRankP_tensor_le _ _) ?_
      rw [wVec]
      exact le_trans (Nat.mul_le_mul_left _ (stabRankP_le_one_of_isStabP (isStabP_dickeVec_zero 2)))
        (by simp)
    have h2 : stabRankP 2 (tensorP 2 (dickeVec n 0) (dickeVec 2 1)) ≤ 1 :=
      stabRankP_le_one_of_isStabP ((isStabP_dickeVec_zero n).tensor isStabP_dickeVec_two_one)
    have h3 := w_upper n
    omega

/-- **The W theorem**: `χ(W_n) = ⌈n/2⌉` for every `n`. -/
theorem w_theorem (n : ℕ) : stabRankP 2 (wVec n) = (n + 1) / 2 :=
  le_antisymm (w_upper n) (w_lower n)

end StabRank
