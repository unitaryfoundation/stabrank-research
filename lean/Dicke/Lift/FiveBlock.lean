/-
**The five-block identity** (Lemma `lem:fiveblock` of the paper, Section 3.1).

On five qubits the six vectors `y_{p,β}` of Equation (slots) are
`slot p β` (`p : Fin 3` is the paper's `p + 1`, `β : ZMod 2`), the maps
`A_p : ℂ² → Sym_5` with `A_p |β⟩ = y_{p,β}` are `blockMap p`, the Pauli
operators `J_1 = X`, `J_2 = XZ`, `J_3 = Z` are `pauliJ p = X^{jX p} Z^{jZ p}`
(the library's `pauliLin`), and the coefficient polynomials
`σ_1(z) = z(1 + z²)/2`, `σ_2(z) = z(1 - z²)/2`, `σ_3(z) = 1 - z⁴` are
`sigma p z`. The identity (fiveblock),

  φ_z^{⊗5} = Σ_p σ_p(z) A_p J_p φ_z,

is `fiveblock`, for every `z : ℂ`; it is a polynomial identity in `z` at
each of the six Hamming weights. The stabilizer-image property of
`A_p J_p` is proved for the lifted map `(I ⊗ A_p J_p)` in
`Dicke.Lift.LiftMap`, of which the one-qubit case is `A_p J_p` itself.
-/
import Dicke.Lift.Phi
import Dicke.W.Pauli

namespace StabRank.Lift

open Stabilizer

/-! ### One-qubit indices -/

/-- The basis index of the one-qubit digit `β`. -/
def ket1 (β : ZMod 2) : Fin (2 ^ 1) := (digitsP 2 1).symm fun _ => β

theorem digitsP_ket1 (β : ZMod 2) : digitsP 2 1 (ket1 β) = fun _ => β :=
  Equiv.apply_symm_apply _ _

theorem eq_ket1 (idx : Fin (2 ^ 1)) : idx = ket1 (digitsP 2 1 idx 0) := by
  unfold ket1
  rw [Equiv.eq_symm_apply]
  funext i
  rw [Subsingleton.elim i 0]

theorem phiPow_ket1 (z : ℂ) (β : ZMod 2) : phiPow z 1 (ket1 β) = z ^ β.val :=
  phiPow_one_apply z β

theorem zmod2_one_add_one : (1 : ZMod 2) + 1 = 0 := by decide

/-! ### The slot vectors -/

/-- `y_{p,0}`: `δ_{5,0} + δ_{5,2} + δ_{5,4}`, `δ_{5,0} - δ_{5,2} + δ_{5,4}`, `δ_{5,0}`. -/
noncomputable def slot0 : Fin 3 → (Fin (2 ^ 5) → ℂ)
  | 0 => dickeVec 5 0 + dickeVec 5 2 + dickeVec 5 4
  | 1 => dickeVec 5 0 - dickeVec 5 2 + dickeVec 5 4
  | 2 => dickeVec 5 0

/-- `y_{p,1}`: `δ_{5,1} + δ_{5,3} + δ_{5,5}`, `δ_{5,1} - δ_{5,3} + δ_{5,5}`, `δ_{5,5}`. -/
noncomputable def slot1 : Fin 3 → (Fin (2 ^ 5) → ℂ)
  | 0 => dickeVec 5 1 + dickeVec 5 3 + dickeVec 5 5
  | 1 => dickeVec 5 1 - dickeVec 5 3 + dickeVec 5 5
  | 2 => dickeVec 5 5

/-- The six vectors `y_{p,β}` of Equation (slots). -/
noncomputable def slot (p : Fin 3) (β : ZMod 2) : Fin (2 ^ 5) → ℂ :=
  if β = 0 then slot0 p else slot1 p

theorem slot_zero (p : Fin 3) : slot p 0 = slot0 p := if_pos rfl
theorem slot_one (p : Fin 3) : slot p 1 = slot1 p := if_neg one_ne_zero

theorem slot0_zero : slot0 0 = dickeVec 5 0 + dickeVec 5 2 + dickeVec 5 4 := rfl
theorem slot0_one : slot0 1 = dickeVec 5 0 - dickeVec 5 2 + dickeVec 5 4 := rfl
theorem slot0_two : slot0 2 = dickeVec 5 0 := rfl
theorem slot1_zero : slot1 0 = dickeVec 5 1 + dickeVec 5 3 + dickeVec 5 5 := rfl
theorem slot1_one : slot1 1 = dickeVec 5 1 - dickeVec 5 3 + dickeVec 5 5 := rfl
theorem slot1_two : slot1 2 = dickeVec 5 5 := rfl

/-! ### The maps `A_p` and `J_p` -/

/-- `A_p : ℂ² → Sym_5`, the linear map with `A_p |β⟩ = y_{p,β}`. -/
noncomputable def blockMap (p : Fin 3) : (Fin (2 ^ 1) → ℂ) →ₗ[ℂ] (Fin (2 ^ 5) → ℂ) where
  toFun v := v (ket1 0) • slot p 0 + v (ket1 1) • slot p 1
  map_add' u v := by
    simp only [Pi.add_apply, add_smul]
    abel
  map_smul' c v := by
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply, smul_add, smul_smul]

theorem blockMap_apply (p : Fin 3) (v : Fin (2 ^ 1) → ℂ) :
    blockMap p v = v (ket1 0) • slot p 0 + v (ket1 1) • slot p 1 := rfl

/-- The `X`-parts of `J_1 = X`, `J_2 = XZ`, `J_3 = Z`. -/
def jX : Fin 3 → ZMod 2
  | 0 => 1
  | 1 => 1
  | 2 => 0

/-- The `Z`-parts of `J_1 = X`, `J_2 = XZ`, `J_3 = Z`. -/
def jZ : Fin 3 → ZMod 2
  | 0 => 0
  | 1 => 1
  | 2 => 1

theorem jX_zero : jX 0 = 1 := rfl
theorem jX_one : jX 1 = 1 := rfl
theorem jX_two : jX 2 = 0 := rfl
theorem jZ_zero : jZ 0 = 0 := rfl
theorem jZ_one : jZ 1 = 1 := rfl
theorem jZ_two : jZ 2 = 1 := rfl

/-- `J_p = X^{jX p} Z^{jZ p}` on one qubit, as a linear map. -/
noncomputable def pauliJ (p : Fin 3) : (Fin (2 ^ 1) → ℂ) →ₗ[ℂ] (Fin (2 ^ 1) → ℂ) :=
  pauliLin (fun _ => jX p) (fun _ => jZ p)

theorem zdot_const_one (a b : ZMod 2) :
    zdot (fun _ : Fin 1 => a) (fun _ => b) = a.val * b.val := by
  simp [zdot]

/-- `(J_p v)(β) = (-1)^{jZ_p (β + jX_p)} v(β + jX_p)`. -/
theorem pauliJ_apply_ket1 (p : Fin 3) (v : Fin (2 ^ 1) → ℂ) (β : ZMod 2) :
    pauliJ p v (ket1 β) = (-1) ^ ((jZ p).val * (β + jX p).val) * v (ket1 (β + jX p)) := by
  simp only [pauliJ, pauliLin_apply, ket1, pauliVec_apply]
  have h : ((fun _ : Fin 1 => β) + fun _ => jX p) = fun _ => β + jX p := rfl
  rw [h, zdot_const_one]

/-- The coefficient polynomials `σ_1, σ_2, σ_3` of Equation (fiveblock). -/
noncomputable def sigma : Fin 3 → ℂ → ℂ
  | 0 => fun z => z * (1 + z ^ 2) / 2
  | 1 => fun z => z * (1 - z ^ 2) / 2
  | 2 => fun z => 1 - z ^ 4

theorem sigma_zero (z : ℂ) : sigma 0 z = z * (1 + z ^ 2) / 2 := rfl
theorem sigma_one (z : ℂ) : sigma 1 z = z * (1 - z ^ 2) / 2 := rfl
theorem sigma_two (z : ℂ) : sigma 2 z = 1 - z ^ 4 := rfl

/-! ### The identity -/

/-- `A_1 X φ_z = z y_{1,0} + y_{1,1}`. -/
theorem blockMap_pauliJ_zero (z : ℂ) :
    blockMap 0 (pauliJ 0 (phiPow z 1)) = z • slot0 0 + slot1 0 := by
  simp only [blockMap_apply, pauliJ_apply_ket1, phiPow_ket1, jX_zero, jZ_zero, zmod2_val_zero,
    zero_mul, pow_zero, one_mul, zero_add, zmod2_one_add_one, zmod2_val_one, pow_one, slot_zero,
    slot_one, one_smul]

/-- `A_2 XZ φ_z = -z y_{2,0} + y_{2,1}`. -/
theorem blockMap_pauliJ_one (z : ℂ) :
    blockMap 1 (pauliJ 1 (phiPow z 1)) = (-z) • slot0 1 + slot1 1 := by
  simp only [blockMap_apply, pauliJ_apply_ket1, phiPow_ket1, jX_one, jZ_one, zmod2_val_one,
    one_mul, zero_add, zmod2_one_add_one, zmod2_val_zero, pow_one, pow_zero, slot_zero, slot_one,
    one_smul, neg_mul, mul_one]

/-- `A_3 Z φ_z = y_{3,0} - z y_{3,1}`. -/
theorem blockMap_pauliJ_two (z : ℂ) :
    blockMap 2 (pauliJ 2 (phiPow z 1)) = slot0 2 + (-z) • slot1 2 := by
  simp only [blockMap_apply, pauliJ_apply_ket1, phiPow_ket1, jX_two, jZ_two, zmod2_val_one,
    one_mul, add_zero, zmod2_val_zero, pow_one, pow_zero, slot_zero, slot_one, one_smul,
    neg_mul, mul_one]

theorem dickeVec_apply' (n k : ℕ) (idx : Fin (2 ^ n)) :
    dickeVec n k idx = if hammingWeight (digitsP 2 n idx) = k then 1 else 0 := rfl

/-- **The five-block identity** (Equation (fiveblock)):
    `φ_z^{⊗5} = Σ_p σ_p(z) A_p J_p φ_z` for every `z : ℂ`. -/
theorem fiveblock (z : ℂ) :
    phiPow z 5 = ∑ p : Fin 3, sigma p z • blockMap p (pauliJ p (phiPow z 1)) := by
  rw [Fin.sum_univ_three, blockMap_pauliJ_zero, blockMap_pauliJ_one, blockMap_pauliJ_two]
  funext idx
  have hw := hammingWeight_le (digitsP 2 5 idx)
  simp only [phiPow_apply, Pi.add_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul, slot0_zero,
    slot0_one, slot0_two, slot1_zero, slot1_one, slot1_two, sigma_zero, sigma_one, sigma_two,
    dickeVec_apply']
  generalize hammingWeight (digitsP 2 5 idx) = w at hw ⊢
  interval_cases w <;> simp <;> ring

end StabRank.Lift
