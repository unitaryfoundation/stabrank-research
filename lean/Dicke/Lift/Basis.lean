/-
**The six slot vectors are a basis of `Sym_5`** (the first assertion of
Lemma `lem:fiveblock`), and `A_p` is injective.

The layer indicators `δ_{5,k}` are explicit combinations of the slot
vectors (`dickeVec_five_*_eq`), so the slots span `Sym_5`
(`span_slotFam_eq`), and six vectors spanning the six-dimensional `Sym_5`
(`finrank_symSpace` of `Dicke.Span.Sym`) are linearly independent
(`slotFam_linearIndependent`).
-/
import Dicke.Lift.LiftMap
import Dicke.Span.Sym
import Mathlib.LinearAlgebra.Dimension.OrzechProperty

namespace StabRank.Lift

open Stabilizer

/-- The six vectors `y_{p,β}` as one family. -/
noncomputable def slotFam (pb : Fin 3 × ZMod 2) : Fin (2 ^ 5) → ℂ := slot pb.1 pb.2

theorem slot_mem_span (p : Fin 3) (β : ZMod 2) :
    slot p β ∈ Submodule.span ℂ (Set.range slotFam) :=
  Submodule.subset_span ⟨(p, β), rfl⟩

/-! ### The layer indicators as combinations of the slots -/

theorem dickeVec_five_zero_eq : dickeVec 5 0 = slot 2 0 := by
  rw [slot_zero, slot0_two]

theorem dickeVec_five_five_eq : dickeVec 5 5 = slot 2 1 := by
  rw [slot_one, slot1_two]

theorem dickeVec_five_two_eq : dickeVec 5 2 = (1 / 2 : ℂ) • slot 0 0 - (1 / 2 : ℂ) • slot 1 0 := by
  rw [slot_zero, slot_zero, slot0_zero, slot0_one]
  funext idx
  simp only [Pi.sub_apply, Pi.smul_apply, Pi.add_apply, smul_eq_mul]
  ring

theorem dickeVec_five_four_eq :
    dickeVec 5 4 = (1 / 2 : ℂ) • slot 0 0 + (1 / 2 : ℂ) • slot 1 0 - slot 2 0 := by
  rw [slot_zero, slot_zero, slot_zero, slot0_zero, slot0_one, slot0_two]
  funext idx
  simp only [Pi.sub_apply, Pi.smul_apply, Pi.add_apply, smul_eq_mul]
  ring

theorem dickeVec_five_three_eq : dickeVec 5 3 = (1 / 2 : ℂ) • slot 0 1 - (1 / 2 : ℂ) • slot 1 1 := by
  rw [slot_one, slot_one, slot1_zero, slot1_one]
  funext idx
  simp only [Pi.sub_apply, Pi.smul_apply, Pi.add_apply, smul_eq_mul]
  ring

theorem dickeVec_five_one_eq :
    dickeVec 5 1 = (1 / 2 : ℂ) • slot 0 1 + (1 / 2 : ℂ) • slot 1 1 - slot 2 1 := by
  rw [slot_one, slot_one, slot_one, slot1_zero, slot1_one, slot1_two]
  funext idx
  simp only [Pi.sub_apply, Pi.smul_apply, Pi.add_apply, smul_eq_mul]
  ring

/-- The slots span `Sym_5`. -/
theorem symSpace_five_le_span_slotFam : symSpace 5 ≤ Submodule.span ℂ (Set.range slotFam) := by
  rw [symSpace_le_iff_nat]
  intro k
  have hm := slot_mem_span
  by_cases hk : k ≤ 5
  · interval_cases k
    · rw [dickeVec_five_zero_eq]
      exact hm _ _
    · rw [dickeVec_five_one_eq]
      exact Submodule.sub_mem _ (Submodule.add_mem _ (Submodule.smul_mem _ _ (hm _ _))
        (Submodule.smul_mem _ _ (hm _ _))) (hm _ _)
    · rw [dickeVec_five_two_eq]
      exact Submodule.sub_mem _ (Submodule.smul_mem _ _ (hm _ _)) (Submodule.smul_mem _ _ (hm _ _))
    · rw [dickeVec_five_three_eq]
      exact Submodule.sub_mem _ (Submodule.smul_mem _ _ (hm _ _)) (Submodule.smul_mem _ _ (hm _ _))
    · rw [dickeVec_five_four_eq]
      exact Submodule.sub_mem _ (Submodule.add_mem _ (Submodule.smul_mem _ _ (hm _ _))
        (Submodule.smul_mem _ _ (hm _ _))) (hm _ _)
    · rw [dickeVec_five_five_eq]
      exact hm _ _
  · rw [dickeVec_eq_zero_of_lt (by omega)]
    exact Submodule.zero_mem _

/-- Each slot lies in `Sym_5`. -/
theorem slot_mem_symSpace (p : Fin 3) (β : ZMod 2) : slot p β ∈ symSpace 5 := by
  have h := dickeVec_mem_symSpace 5
  rcases zmod2_cases β with rfl | rfl
  · rw [slot_zero]
    match p with
    | 0 => exact Submodule.add_mem _ (Submodule.add_mem _ (h 0) (h 2)) (h 4)
    | 1 => exact Submodule.add_mem _ (Submodule.sub_mem _ (h 0) (h 2)) (h 4)
    | 2 => exact h 0
  · rw [slot_one]
    match p with
    | 0 => exact Submodule.add_mem _ (Submodule.add_mem _ (h 1) (h 3)) (h 5)
    | 1 => exact Submodule.add_mem _ (Submodule.sub_mem _ (h 1) (h 3)) (h 5)
    | 2 => exact h 5

/-- **The slots span exactly `Sym_5`.** -/
theorem span_slotFam_eq : Submodule.span ℂ (Set.range slotFam) = symSpace 5 :=
  le_antisymm
    (Submodule.span_le.mpr (Set.range_subset_iff.mpr fun pb => slot_mem_symSpace pb.1 pb.2))
    symSpace_five_le_span_slotFam

/-- **The six slots are linearly independent**, hence a basis of `Sym_5`. -/
theorem slotFam_linearIndependent : LinearIndependent ℂ slotFam := by
  rw [linearIndependent_iff_card_eq_finrank_span, Set.finrank, span_slotFam_eq,
    finrank_symSpace]
  simp [Fintype.card_prod, ZMod.card]

/-! ### `A_p` is injective -/

theorem blockMap_apply_zeros (p : Fin 3) (v : Fin (2 ^ 1) → ℂ) :
    blockMap p v ((digitsP 2 5).symm 0) = v (ket1 0) := by
  rw [blockMap_apply, Pi.add_apply, Pi.smul_apply, Pi.smul_apply, smul_eq_mul, smul_eq_mul,
    slot_zero, slot_one]
  match p with
  | 0 => simp [slot0_zero, slot1_zero, dickeVec, hammingWeight]
  | 1 => simp [slot0_one, slot1_one, dickeVec, hammingWeight]
  | 2 => simp [slot0_two, slot1_two, dickeVec, hammingWeight]

theorem blockMap_apply_ones (p : Fin 3) (v : Fin (2 ^ 1) → ℂ) :
    blockMap p v ((digitsP 2 5).symm fun _ => 1) = v (ket1 1) := by
  rw [blockMap_apply, Pi.add_apply, Pi.smul_apply, Pi.smul_apply, smul_eq_mul, smul_eq_mul,
    slot_zero, slot_one]
  match p with
  | 0 => simp [slot0_zero, slot1_zero, dickeVec, hammingWeight, zmod2_val_one]
  | 1 => simp [slot0_one, slot1_one, dickeVec, hammingWeight, zmod2_val_one]
  | 2 => simp [slot0_two, slot1_two, dickeVec, hammingWeight, zmod2_val_one]

/-- `A_p` is injective, so `A_p J_p s ≠ 0` for `s ≠ 0`. -/
theorem blockMap_injective (p : Fin 3) : Function.Injective (blockMap p) := by
  intro u v h
  funext idx
  rw [eq_ket1 idx]
  rcases zmod2_cases (digitsP 2 1 idx 0) with h0 | h0 <;> rw [h0]
  · have := congrFun h ((digitsP 2 5).symm 0)
    rwa [blockMap_apply_zeros, blockMap_apply_zeros] at this
  · have := congrFun h ((digitsP 2 5).symm fun _ => 1)
    rwa [blockMap_apply_ones, blockMap_apply_ones] at this

end StabRank.Lift
