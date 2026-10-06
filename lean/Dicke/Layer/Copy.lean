/-
**A copy of a hypergraph has exactly the rank of the original**: for an
injective `φ : Fin v → Fin n` and an edge set `E` on `v` coordinates,
`χ(φ(E)) = χ(E)` (`stabRankP_edgeInd_image_eq`); the inequality `≤` is
`stabRankP_edgeInd_image_le` of `Dicke.Layer.Hypergraph`, and this module
proves `≥`.

The converse map is the pullback along `extLin φ`,
`(unpadVec φ ψ) x = ψ (extLin φ x)`, which recovers the indicator of `E`
from the indicator of the copy (`unpadVec_edgeInd_image`). To see that it
does not increase the rank, write `n = v + m` and choose a permutation `σ`
of the coordinates sending `φ j` to the `j`-th of the first `v` coordinates
(`extendPerm`, by `Equiv.extendSubtype`); then `unpadVec φ` is the wire
permutation `permVec (wireEquiv σ)`, an affine bijection of the digit
strings that preserves the rank (`stabRankP_permVec_le` with
`IsStabP.permVec_linear`), followed by the slice of the last `m`
coordinates at `0` (`sliceMany`, iterated `sliceP`, each step
`stabRankP_sliceP_le`). The passage through `σ` is pointwise:
`(x ++ 0) ∘ σ = extLin φ x` (`append_zero_comp_extendPerm`).
-/
import Dicke.Layer.Hypergraph

namespace StabRank

open Stabilizer

/-! ### Iterated slices -/

/-- The slice of the last `m` coordinates at the pattern `a`. -/
noncomputable def sliceMany {n : ℕ} :
    {m : ℕ} → (Fin (2 ^ (n + m)) → ℂ) → (Fin m → ZMod 2) → (Fin (2 ^ n) → ℂ)
  | 0, ψ, _ => ψ
  | m + 1, ψ, a => sliceMany (sliceP 2 ψ (a (Fin.last m))) (Fin.init a)

theorem sliceMany_zero {n : ℕ} (ψ : Fin (2 ^ (n + 0)) → ℂ) (a : Fin 0 → ZMod 2) :
    sliceMany ψ a = ψ := rfl

theorem sliceMany_succ {n m : ℕ} (ψ : Fin (2 ^ (n + (m + 1))) → ℂ) (a : Fin (m + 1) → ZMod 2) :
    sliceMany ψ a = sliceMany (sliceP 2 ψ (a (Fin.last m))) (Fin.init a) := rfl

theorem sliceMany_apply {n : ℕ} :
    ∀ {m : ℕ} (ψ : Fin (2 ^ (n + m)) → ℂ) (a : Fin m → ZMod 2) (idx : Fin (2 ^ n)),
      sliceMany ψ a idx = ψ ((digitsP 2 (n + m)).symm (Fin.append (digitsP 2 n idx) a))
  | 0, ψ, a, idx => by
    rw [sliceMany_zero]
    congr 1
    rw [Equiv.eq_symm_apply]
    funext i
    induction i using Fin.addCases with
    | left j =>
      rw [Fin.append_left]
      rfl
    | right j => exact j.elim0
  | m + 1, ψ, a, idx => by
    rw [sliceMany_succ, sliceMany_apply, sliceP, Equiv.apply_symm_apply]
    conv_rhs => rw [← Fin.snoc_init_self a]
    rw [Fin.append_snoc]
    rfl

theorem stabRankP_sliceMany_le {n : ℕ} :
    ∀ {m : ℕ} (ψ : Fin (2 ^ (n + m)) → ℂ) (a : Fin m → ZMod 2),
      stabRankP 2 (sliceMany ψ a) ≤ stabRankP 2 ψ
  | 0, _, _ => le_rfl
  | m + 1, ψ, a => by
    rw [sliceMany_succ]
    exact le_trans (stabRankP_sliceMany_le (sliceP 2 ψ (a (Fin.last m))) (Fin.init a))
      (stabRankP_sliceP_le (n := n + m) ψ _)

/-! ### A permutation extending a coordinate injection -/

/-- A permutation of `Fin (v + m)` sending `φ j` to `Fin.castAdd m j`. -/
noncomputable def extendPerm {v m : ℕ} {φ : Fin v → Fin (v + m)} (hφ : Function.Injective φ) :
    Equiv.Perm (Fin (v + m)) := by
  classical
  exact Equiv.extendSubtype
    ((Equiv.ofInjective φ hφ).symm.trans (Equiv.ofInjective (Fin.castAdd m) (Fin.castAdd_injective v m)))

theorem extendPerm_apply {v m : ℕ} {φ : Fin v → Fin (v + m)} (hφ : Function.Injective φ) (j : Fin v) :
    extendPerm hφ (φ j) = Fin.castAdd m j := by
  classical
  unfold extendPerm
  rw [Equiv.extendSubtype_apply_of_mem _ _ (Set.mem_range_self j)]
  simp only [Equiv.trans_apply]
  rw [show (⟨φ j, Set.mem_range_self j⟩ : Set.range φ) = Equiv.ofInjective φ hφ j from
    (Equiv.ofInjective_apply φ hφ j).symm, Equiv.symm_apply_apply, Equiv.ofInjective_apply]

theorem extendPerm_not_mem {v m : ℕ} {φ : Fin v → Fin (v + m)} (hφ : Function.Injective φ)
    (i : Fin (v + m)) (hi : ∀ j, φ j ≠ i) (j : Fin v) : Fin.castAdd m j ≠ extendPerm hφ i := by
  classical
  have h := Equiv.extendSubtype_not_mem
    ((Equiv.ofInjective φ hφ).symm.trans (Equiv.ofInjective (Fin.castAdd m) (Fin.castAdd_injective v m)))
    i (fun ⟨j, hj⟩ => hi j hj)
  intro hj
  exact h ⟨j, hj⟩

/-- Pointwise: padding `x` with zeros and relabeling by `σ` is `extLin φ x`. -/
theorem append_zero_comp_extendPerm {v m : ℕ} {φ : Fin v → Fin (v + m)}
    (hφ : Function.Injective φ) (x : Fin v → ZMod 2) :
    (Fin.append x (0 : Fin m → ZMod 2)) ∘ extendPerm hφ = extLin φ x := by
  funext i
  simp only [Function.comp_apply]
  by_cases hi : ∃ j, φ j = i
  · obtain ⟨j, rfl⟩ := hi
    rw [extendPerm_apply, Fin.append_left, extLin_apply_of_injective hφ]
  · simp only [not_exists] at hi
    have h0 : extLin φ x i = 0 := by
      rw [extLin_apply]
      exact Finset.sum_eq_zero fun j _ => if_neg (hi j)
    rw [h0]
    generalize ht : extendPerm hφ i = t
    have ht' : ∀ j, Fin.castAdd m j ≠ t := fun j => ht ▸ extendPerm_not_mem hφ i hi j
    induction t using Fin.addCases with
    | left j => exact absurd rfl (ht' j)
    | right j => simp [Fin.append_right]

/-! ### The pullback along `extLin φ` -/

/-- `(unpadVec φ ψ) x = ψ (extLin φ x)`: the amplitudes of `ψ` on the strings
    supported in `φ(Fin v)`, read on `v` coordinates. -/
noncomputable def unpadVec {v n : ℕ} (φ : Fin v → Fin n) (ψ : Fin (2 ^ n) → ℂ) :
    Fin (2 ^ v) → ℂ :=
  fun idx => ψ ((digitsP 2 n).symm (extLin φ (digitsP 2 v idx)))

theorem unpadVec_eq_sliceMany_permVec {v m : ℕ} {φ : Fin v → Fin (v + m)}
    (hφ : Function.Injective φ) (ψ : Fin (2 ^ (v + m)) → ℂ) :
    unpadVec φ ψ = sliceMany (permVec 2 (fun x => wireEquiv 2 (extendPerm hφ) x) ψ) 0 := by
  funext idx
  rw [sliceMany_apply, permVec, Equiv.apply_symm_apply, wireEquiv_apply_fun,
    append_zero_comp_extendPerm hφ]
  rfl

theorem stabRankP_unpadVec_le {v m : ℕ} {φ : Fin v → Fin (v + m)} (hφ : Function.Injective φ)
    (ψ : Fin (2 ^ (v + m)) → ℂ) : stabRankP 2 (unpadVec φ ψ) ≤ stabRankP 2 ψ := by
  rw [unpadVec_eq_sliceMany_permVec hφ]
  exact le_trans (stabRankP_sliceMany_le _ _)
    (stabRankP_permVec_le _ (fun _ hσ => hσ.permVec_linear _) ψ)

/-- The pullback of the indicator of a copy is the indicator of the original. -/
theorem unpadVec_edgeInd_image {v n : ℕ} {φ : Fin v → Fin n} (hφ : Function.Injective φ)
    (E : Finset (Fin v → ZMod 2)) :
    unpadVec φ (edgeInd n (E.image (extLin φ))) = edgeInd v E := by
  funext idx
  simp only [unpadVec, edgeInd, Equiv.apply_symm_apply]
  by_cases h : digitsP 2 v idx ∈ E
  · rw [if_pos h, if_pos (Finset.mem_image_of_mem _ h)]
  · rw [if_neg h, if_neg]
    intro h'
    obtain ⟨x, hx, hxe⟩ := Finset.mem_image.mp h'
    exact h (extLin_injective hφ hxe ▸ hx)

/-! ### The equality -/

/-- **A copy has exactly the rank of the original**: for an injective
    `φ : Fin v → Fin n`, `χ(φ(E)) = χ(E)`. -/
theorem stabRankP_edgeInd_image_eq {v n : ℕ} {φ : Fin v → Fin n} (hφ : Function.Injective φ)
    (E : Finset (Fin v → ZMod 2)) :
    stabRankP 2 (edgeInd n (E.image (extLin φ))) = stabRankP 2 (edgeInd v E) := by
  have hv : v ≤ n := by simpa using Fintype.card_le_of_injective φ hφ
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hv
  refine le_antisymm (stabRankP_edgeInd_image_le hφ E) ?_
  rw [← unpadVec_edgeInd_image hφ E]
  exact stabRankP_unpadVec_le hφ _

/-- A copy of `K^{(k)}_v` inside `n` coordinates has rank `χ(D(v, k))`. -/
theorem stabRankP_edgeInd_image_layer {v n : ℕ} {φ : Fin v → Fin n} (hφ : Function.Injective φ)
    (k : ℕ) :
    stabRankP 2 (edgeInd n ((layer v k).image (extLin φ))) = stabRankP 2 (dickeVec v k) := by
  rw [stabRankP_edgeInd_image_eq hφ, dickeVec_eq_edgeInd]

end StabRank
