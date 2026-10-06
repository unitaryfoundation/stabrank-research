/-
The base cases of the Pauli-projector lemma (plan P3 of `PLAN.md`): the
projectors `(1 ± X_i)/2` and `(1 ± 1)/2` map stabilizer states to
stabilizer states or zero.

`(1 + X_i)/2` is half the unnormalized `xproj i` of `Dicke.WireOps`, whose
stabilizer property `IsStabP.xproj` comes from `IsStabP.plusSlice`;
`(1 - X_i)/2 = Z_i (1 + X_i)/2 Z_i` is the `S^2` conjugation of
`Dicke.W.PauliPhase`. The Hermitian condition on `(e_i, 0)` says
`μ^2 = 1`, so these two signs are all of it. The remaining work of P3 is
the reduction of a general `(a, z)` with `a ≠ 0` to `(e_i, 0)`, and of
`(0, z)` with `z ≠ 0` to the `Z`-projector `zproj`, by the gates of
`PauliConj` and `PauliPhase`.
-/
import Dicke.W.PauliPhase

namespace StabRank

open Stabilizer

theorem zdot_zero_left {n : ℕ} (x : Fin n → ZMod 2) : zdot 0 x = 0 := by
  simp [zdot]

/-! ### `Q = 1` -/

theorem pauliVec_zero_zero {n : ℕ} (v : Fin (2 ^ n) → ℂ) : pauliVec 0 0 v = v := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [pauliVec_apply, zdot_zero_left, pow_zero, one_mul, add_zero]

theorem pauliProj_zero_zero {n : ℕ} (μ : ℂ) (v : Fin (2 ^ n) → ℂ) :
    pauliProj 0 0 μ v = ((1 + μ) / 2) • v := by
  unfold pauliProj
  rw [pauliVec_zero_zero, smul_add, smul_smul]
  funext idx
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  ring

/-- `(1 + μ)/2` with `μ = ±1` is `1` or `0`. -/
theorem pauliProj_stab_zero_zero {n : ℕ} {μ : ℂ} (hμ : IsHermPauli (0 : Fin n → ZMod 2) 0 μ) :
    ∀ s : Fin (2 ^ n) → ℂ, IsStabP 2 s → pauliProj 0 0 μ s = 0 ∨ IsStabP 2 (pauliProj 0 0 μ s) := by
  intro s hs
  rw [pauliProj_zero_zero]
  unfold IsHermPauli at hμ
  rw [zdot_zero_left, pow_zero, mul_one, sq, mul_self_eq_one_iff] at hμ
  rcases hμ with rfl | rfl
  · right
    exact hs.smul (by norm_num)
  · left
    simp

/-! ### `Q = X_i` -/

theorem pauliVec_single_zero {m : ℕ} (i : Fin (m + 1)) (v : Fin (2 ^ (m + 1)) → ℂ) :
    pauliVec (Pi.single i 1) 0 v
      = fun idx => v ((digitsP 2 (m + 1)).symm (digitsP 2 (m + 1) idx + Pi.single i 1)) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [pauliVec_apply, zdot_zero_left, pow_zero, one_mul, Equiv.apply_symm_apply]

/-- `(1 + X_i)/2` is half the unnormalized `xproj i`. -/
theorem pauliProj_single_one {m : ℕ} (i : Fin (m + 1)) (v : Fin (2 ^ (m + 1)) → ℂ) :
    pauliProj (Pi.single i 1) 0 1 v = (1 / 2 : ℂ) • xproj i v := by
  unfold pauliProj
  rw [one_smul, pauliVec_single_zero]
  rfl

theorem pauliProj_stab_single_one {m : ℕ} (i : Fin (m + 1)) :
    ∀ s : Fin (2 ^ (m + 1)) → ℂ, IsStabP 2 s →
      pauliProj (Pi.single i 1) 0 1 s = 0 ∨ IsStabP 2 (pauliProj (Pi.single i 1) 0 1 s) := by
  intro s hs
  rw [pauliProj_single_one]
  rcases hs.xproj i with h | h
  · left
    rw [h, smul_zero]
  · right
    exact h.smul (by norm_num)

/-- `(1 - X_i)/2 = Z_i (1 + X_i)/2 Z_i`. -/
theorem pauliProj_stab_single_neg_one {m : ℕ} (i : Fin (m + 1)) :
    ∀ s : Fin (2 ^ (m + 1)) → ℂ, IsStabP 2 s →
      pauliProj (Pi.single i 1) 0 (-1) s = 0 ∨ IsStabP 2 (pauliProj (Pi.single i 1) 0 (-1) s) := by
  refine pauliProj_stab_of_sgate i 2 (Pi.single i 1) 0 (-1) ?_
  have h1 : (0 : Fin (m + 1) → ZMod 2)
      + Pi.single i (((2 : ℕ) : ZMod 2) * (Pi.single i (1 : ZMod 2) : Fin (m + 1) → ZMod 2) i)
      = 0 := by
    rw [show ((2 : ℕ) : ZMod 2) = 0 by decide, zero_mul, Pi.single_zero, add_zero]
  have h2 : (-1 : ℂ)
      * zeta 2 ^ (2 * ((Pi.single i (1 : ZMod 2) : Fin (m + 1) → ZMod 2) i).val) = 1 := by
    rw [Pi.single_eq_same, zmod2_val_one, mul_one, zeta_two_sq]
    norm_num
  rw [h1, h2]
  exact pauliProj_stab_single_one i

/-- **The base case `(e_i, 0)`**: for every Hermitian `μ`, that is `μ = ±1`. -/
theorem pauliProj_stab_single {m : ℕ} (i : Fin (m + 1)) {μ : ℂ}
    (hμ : IsHermPauli (Pi.single i 1 : Fin (m + 1) → ZMod 2) 0 μ) :
    ∀ s : Fin (2 ^ (m + 1)) → ℂ, IsStabP 2 s →
      pauliProj (Pi.single i 1) 0 μ s = 0 ∨ IsStabP 2 (pauliProj (Pi.single i 1) 0 μ s) := by
  unfold IsHermPauli at hμ
  rw [zdot_zero_left, pow_zero, mul_one, sq, mul_self_eq_one_iff] at hμ
  rcases hμ with rfl | rfl
  · exact pauliProj_stab_single_one i
  · exact pauliProj_stab_single_neg_one i

end StabRank
