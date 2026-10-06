/-
The frame of the slice lemma (`lem:slice` of the paper, Appendix "Slices
and lifts"): item 1, the restriction of decompositions, and the rank
monotonicity of both slices.

The library slices on the last digit: `sliceP 2 t a` is `x ↦ t (x, a)`. So
`t = |0⟩ ⊗ a + |1⟩ ⊗ b` of the paper reads, with the sliced qubit last,
`t = glueP a b`, where `glueP a b` is the vector with
`sliceP 2 (glueP a b) 0 = a` and `sliceP 2 (glueP a b) 1 = b`
(`sliceP_glueP_zero`, `sliceP_glueP_one`), and every `t` is
`glueP (sliceP 2 t 0) (sliceP 2 t 1)` (`glueP_sliceP`). The facts:

* item 1 (`slice_item1`, the library's `IsStabP.slice` for both digits):
  each slice of a stabilizer state is zero or a stabilizer state;
* slicing is linear (`sliceP_sum_smul`), so a decomposition
  `t = Σ_j c_j s_j` restricts to `a = Σ_j c_j u_j` and `b = Σ_j c_j v_j`
  with `u_j`, `v_j` the slices of `s_j` (`slice_decomp`);
* `χ(a) ≤ χ(t)` and `χ(b) ≤ χ(t)` (`stabRankP_slices_le`, the library's
  `stabRankP_sliceP_le` for both digits; `stabRankP_le_glueP_left` and
  `stabRankP_le_glueP_right` in the `glueP` form).

Item 2 is `Dicke.Slice.Pauli`, the lift (item 3 of the paper) is
`Dicke.Slice.Controlled`, and item 4 with the equivalence is
`Dicke.Slice.Optimal`.
-/
import Dicke.W.Slice
import Dicke.W.Lagrangian

namespace StabRank

open Stabilizer

/-! ### Reassembling a vector from its two slices -/

/-- `|0⟩ ⊗ a + |1⟩ ⊗ b` with the new qubit last: the vector whose slices at
    `x_last = 0` and `x_last = 1` are `a` and `b`. -/
noncomputable def glueP {n : ℕ} (a b : Fin (2 ^ n) → ℂ) : Fin (2 ^ (n + 1)) → ℂ :=
  fun idx =>
    if digitsP 2 (n + 1) idx (Fin.last n) = 0
      then a ((digitsP 2 n).symm (Fin.init (digitsP 2 (n + 1) idx)))
      else b ((digitsP 2 n).symm (Fin.init (digitsP 2 (n + 1) idx)))

theorem glueP_apply {n : ℕ} (a b : Fin (2 ^ n) → ℂ) (y : Fin n → ZMod 2) (c : ZMod 2) :
    glueP a b ((digitsP 2 (n + 1)).symm (Fin.snoc y c))
      = if c = 0 then a ((digitsP 2 n).symm y) else b ((digitsP 2 n).symm y) := by
  simp [glueP, Fin.snoc_last, Fin.init_snoc]

theorem sliceP_glueP_zero {n : ℕ} (a b : Fin (2 ^ n) → ℂ) : sliceP 2 (glueP a b) 0 = a := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [sliceP_apply_symm, glueP_apply, if_pos rfl]

theorem sliceP_glueP_one {n : ℕ} (a b : Fin (2 ^ n) → ℂ) : sliceP 2 (glueP a b) 1 = b := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [sliceP_apply_symm, glueP_apply, if_neg zmod2_zero_ne_one'.symm]

/-- Two vectors with the same two slices are equal. -/
theorem eq_of_sliceP_eq {n : ℕ} {s t : Fin (2 ^ (n + 1)) → ℂ}
    (h0 : sliceP 2 s 0 = sliceP 2 t 0) (h1 : sliceP 2 s 1 = sliceP 2 t 1) : s = t := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (n + 1)).symm.surjective idx
  refine Fin.snocCases (fun y c => ?_) x
  rcases zmod2_cases c with rfl | rfl
  · have := congrFun h0 ((digitsP 2 n).symm y)
    rwa [sliceP_apply_symm, sliceP_apply_symm] at this
  · have := congrFun h1 ((digitsP 2 n).symm y)
    rwa [sliceP_apply_symm, sliceP_apply_symm] at this

/-- Every vector is the glue of its two slices. -/
theorem glueP_sliceP {n : ℕ} (t : Fin (2 ^ (n + 1)) → ℂ) :
    glueP (sliceP 2 t 0) (sliceP 2 t 1) = t :=
  eq_of_sliceP_eq (sliceP_glueP_zero _ _) (sliceP_glueP_one _ _)

/-! ### Slicing is linear -/

theorem sliceP_add {n : ℕ} (s t : Fin (2 ^ (n + 1)) → ℂ) (a : ZMod 2) :
    sliceP 2 (s + t) a = sliceP 2 s a + sliceP 2 t a :=
  (sliceLinP 2 a).map_add s t

theorem sliceP_smul {n : ℕ} (c : ℂ) (s : Fin (2 ^ (n + 1)) → ℂ) (a : ZMod 2) :
    sliceP 2 (c • s) a = c • sliceP 2 s a :=
  (sliceLinP 2 a).map_smul c s

theorem sliceP_zero' {n : ℕ} (a : ZMod 2) : sliceP 2 (0 : Fin (2 ^ (n + 1)) → ℂ) a = 0 :=
  (sliceLinP 2 a).map_zero

/-- A sum of scaled vectors slices termwise. -/
theorem sliceP_sum_smul {n r : ℕ} (c : Fin r → ℂ) (s : Fin r → Fin (2 ^ (n + 1)) → ℂ)
    (a : ZMod 2) : sliceP 2 (∑ j, c j • s j) a = ∑ j, c j • sliceP 2 (s j) a := by
  rw [show sliceP 2 (∑ j, c j • s j) a = sliceLinP 2 a (∑ j, c j • s j) from rfl, map_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [map_smul]
  rfl

/-- `glueP` is linear in the pair. -/
theorem glueP_sum_smul {n r : ℕ} (c : Fin r → ℂ) (u v : Fin r → Fin (2 ^ n) → ℂ) :
    glueP (∑ j, c j • u j) (∑ j, c j • v j) = ∑ j, c j • glueP (u j) (v j) := by
  refine eq_of_sliceP_eq ?_ ?_
  · rw [sliceP_glueP_zero, sliceP_sum_smul]
    simp only [sliceP_glueP_zero]
  · rw [sliceP_glueP_one, sliceP_sum_smul]
    simp only [sliceP_glueP_one]

/-! ### Item 1, the restriction of decompositions, and rank monotonicity -/

/-- **Item 1 of the slice lemma.** Each slice of a stabilizer state is zero
    or a stabilizer state. -/
theorem slice_item1 {n : ℕ} {s : Fin (2 ^ (n + 1)) → ℂ} (hs : IsStabP 2 s) :
    (sliceP 2 s 0 = 0 ∨ IsStabP 2 (sliceP 2 s 0))
      ∧ (sliceP 2 s 1 = 0 ∨ IsStabP 2 (sliceP 2 s 1)) :=
  ⟨hs.slice 0, hs.slice 1⟩

/-- **A decomposition restricts to both slices**: `t = Σ_j c_j s_j` gives
    `a = Σ_j c_j u_j` and `b = Σ_j c_j v_j`. -/
theorem slice_decomp {n r : ℕ} (c : Fin r → ℂ) (s : Fin r → Fin (2 ^ (n + 1)) → ℂ)
    {t : Fin (2 ^ (n + 1)) → ℂ} (ht : t = ∑ j, c j • s j) :
    sliceP 2 t 0 = ∑ j, c j • sliceP 2 (s j) 0
      ∧ sliceP 2 t 1 = ∑ j, c j • sliceP 2 (s j) 1 := by
  subst ht
  exact ⟨sliceP_sum_smul c s 0, sliceP_sum_smul c s 1⟩

/-- **`χ(a) ≤ χ(t)` and `χ(b) ≤ χ(t)`.** -/
theorem stabRankP_slices_le {n : ℕ} (t : Fin (2 ^ (n + 1)) → ℂ) :
    stabRankP 2 (sliceP 2 t 0) ≤ stabRankP 2 t ∧ stabRankP 2 (sliceP 2 t 1) ≤ stabRankP 2 t :=
  ⟨stabRankP_sliceP_le t 0, stabRankP_sliceP_le t 1⟩

theorem stabRankP_le_glueP_left {n : ℕ} (a b : Fin (2 ^ n) → ℂ) :
    stabRankP 2 a ≤ stabRankP 2 (glueP a b) := by
  have h := stabRankP_sliceP_le (glueP a b) 0
  rwa [sliceP_glueP_zero] at h

theorem stabRankP_le_glueP_right {n : ℕ} (a b : Fin (2 ^ n) → ℂ) :
    stabRankP 2 b ≤ stabRankP 2 (glueP a b) := by
  have h := stabRankP_sliceP_le (glueP a b) 1
  rwa [sliceP_glueP_one] at h

end StabRank
