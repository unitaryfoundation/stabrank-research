/-
**The lifted maps `(I ⊗ A_p J_p)`** (the maps of Equation (lifted) of the
paper for one block, `a = 1`), on the last qubit.

For a vector `s` on `q + 1` qubits, `liftLast p s` is `(I ⊗ A_p J_p) s` on
`q + 5` qubits, written through the slices of `s` along its last qubit:

  liftLast p s = (s|_{x_last = 0}) ⊗ (A_p J_p |0⟩) + (s|_{x_last = 1}) ⊗ (A_p J_p |1⟩),

with `wVec p β = A_p J_p |β⟩` (`wVec_*`: the slot vectors up to sign). On
the product vectors, `liftLast p φ_z^{⊗(q+1)} = φ_z^{⊗q} ⊗ A_p J_p φ_z`
(`liftLast_phiPow`), so the five-block identity tensored with
`φ_z^{⊗q}` reads `φ_z^{⊗(q+5)} = Σ_p σ_p(z) liftLast p φ_z^{⊗(q+1)}`
(`phiPow_eq_sum_liftLast`), the one-block case of Equation (expanded).

**Stabilizer images.** Each `liftLast p` maps stabilizer states to
stabilizer states (`IsStabP.liftLast`), by a gate form on the digit
strings `(x, b)`, `x` the first `q` digits and `b` the five block digits:

* `p = 0` (`A_1 X`): `s(x, 1 + |b|)`, the pullback of `s ⊗ |+⟩^{⊗4}` along
  the affine involution `(x, b) ↦ (x, 1 + Σ_i b_i, b_1, …, b_4)`;
* `p = 1` (`A_2 XZ`): `-i · i^{|b|}` times the `p = 0` form of `S³ s`, a
  diagonal phase after `liftLast 0`;
* `p = 2` (`A_3 Z`): `(-1)^{b_0} s(x, b_0) [b_1 = ⋯ = b_4 = b_0]`, the pullback
  of `s ⊗ |0⟩^{⊗4}` along the linear involution
  `(x, b) ↦ (x, b_0, b_0 + b_1, …, b_0 + b_4)`, then `Z` on the block.

All three are compositions of the library's stabilizer-preserving
operations (`IsStabP.tensor`, `IsStabP.permVec_affine`, `IsStabP.phaseVec`,
`IsStabP.sgate`). The one-qubit case `q = 0` is the stabilizer-image
statement for `A_p J_p` itself (`isStabP_blockMap_pauliJ`).
-/
import Dicke.Lift.FiveBlock

namespace StabRank.Lift

open Stabilizer

/-! ### `A_p J_p |β⟩` -/

theorem ket1_inj {a b : ZMod 2} : ket1 a = ket1 b ↔ a = b := by
  constructor
  · intro h
    exact congrFun ((digitsP 2 1).symm.injective h) 0
  · rintro rfl
    rfl

theorem single_ket1_apply (β γ : ZMod 2) :
    (Pi.single (ket1 β) (1 : ℂ) : Fin (2 ^ 1) → ℂ) (ket1 γ) = if γ = β then 1 else 0 := by
  simp only [Pi.single_apply, ket1_inj]

/-- `A_p J_p |β⟩`. -/
noncomputable def wVec (p : Fin 3) (β : ZMod 2) : Fin (2 ^ 5) → ℂ :=
  blockMap p (pauliJ p (Pi.single (ket1 β) 1))

theorem wVec_zero_zero : wVec 0 0 = slot1 0 := by
  rw [wVec, blockMap_apply, pauliJ_apply_ket1, pauliJ_apply_ket1, single_ket1_apply,
    single_ket1_apply]
  simp [jX, jZ, zmod2_one_add_one, slot_zero, slot_one]

theorem wVec_zero_one : wVec 0 1 = slot0 0 := by
  rw [wVec, blockMap_apply, pauliJ_apply_ket1, pauliJ_apply_ket1, single_ket1_apply,
    single_ket1_apply]
  simp [jX, jZ, zmod2_one_add_one, slot_zero, slot_one]

theorem wVec_one_zero : wVec 1 0 = slot1 1 := by
  rw [wVec, blockMap_apply, pauliJ_apply_ket1, pauliJ_apply_ket1, single_ket1_apply,
    single_ket1_apply]
  simp [jX, jZ, zmod2_one_add_one, slot_zero, slot_one]

theorem wVec_one_one : wVec 1 1 = -slot0 1 := by
  rw [wVec, blockMap_apply, pauliJ_apply_ket1, pauliJ_apply_ket1, single_ket1_apply,
    single_ket1_apply]
  simp [jX, jZ, zmod2_one_add_one, zmod2_val_one, slot_zero, slot_one]

theorem wVec_two_zero : wVec 2 0 = slot0 2 := by
  rw [wVec, blockMap_apply, pauliJ_apply_ket1, pauliJ_apply_ket1, single_ket1_apply,
    single_ket1_apply]
  simp [jX, jZ, slot_zero, slot_one]

theorem wVec_two_one : wVec 2 1 = -slot1 2 := by
  rw [wVec, blockMap_apply, pauliJ_apply_ket1, pauliJ_apply_ket1, single_ket1_apply,
    single_ket1_apply]
  simp [jX, jZ, zmod2_val_one, slot_zero, slot_one]

/-- `A_p J_p v = v(0) A_p J_p |0⟩ + v(1) A_p J_p |1⟩`. -/
theorem blockMap_pauliJ_eq (p : Fin 3) (v : Fin (2 ^ 1) → ℂ) :
    blockMap p (pauliJ p v) = v (ket1 0) • wVec p 0 + v (ket1 1) • wVec p 1 := by
  have hv : v = v (ket1 0) • (Pi.single (ket1 0) (1 : ℂ) : Fin (2 ^ 1) → ℂ)
      + v (ket1 1) • (Pi.single (ket1 1) (1 : ℂ) : Fin (2 ^ 1) → ℂ) := by
    funext idx
    rw [eq_ket1 idx]
    have hne : ket1 (0 : ZMod 2) ≠ ket1 1 := fun h => zero_ne_one (ket1_inj.mp h)
    rcases zmod2_cases (digitsP 2 1 idx 0) with h | h <;> rw [h] <;>
      simp [Pi.single_apply, hne, hne.symm]
  conv_lhs => rw [hv]
  simp only [map_add, map_smul, wVec]

/-! ### Linear-algebra helpers -/

theorem tensorP_add_left {n m : ℕ} (ψ ψ' : Fin (2 ^ n) → ℂ) (φ : Fin (2 ^ m) → ℂ) :
    tensorP 2 (ψ + ψ') φ = tensorP 2 ψ φ + tensorP 2 ψ' φ := by
  funext idx
  simp [tensorP, add_mul]

theorem tensorP_add_right {n m : ℕ} (ψ : Fin (2 ^ n) → ℂ) (φ φ' : Fin (2 ^ m) → ℂ) :
    tensorP 2 ψ (φ + φ') = tensorP 2 ψ φ + tensorP 2 ψ φ' := by
  funext idx
  simp [tensorP, mul_add]

theorem sliceP_add {n : ℕ} (u v : Fin (2 ^ (n + 1)) → ℂ) (a : ZMod 2) :
    sliceP 2 (u + v) a = sliceP 2 u a + sliceP 2 v a := by
  funext idx
  simp [sliceP]

theorem sliceP_smul {n : ℕ} (c : ℂ) (u : Fin (2 ^ (n + 1)) → ℂ) (a : ZMod 2) :
    sliceP 2 (c • u) a = c • sliceP 2 u a := by
  funext idx
  simp [sliceP]

/-! ### The lifted map -/

/-- `(I ⊗ A_p J_p) s` on the last qubit of `s`, through the slices of `s`. -/
noncomputable def liftLast (p : Fin 3) {q : ℕ} (s : Fin (2 ^ (q + 1)) → ℂ) :
    Fin (2 ^ (q + 5)) → ℂ :=
  tensorP 2 (sliceP 2 s 0) (wVec p 0) + tensorP 2 (sliceP 2 s 1) (wVec p 1)

/-- `liftLast p` as a linear map. -/
noncomputable def liftLin (p : Fin 3) (q : ℕ) :
    (Fin (2 ^ (q + 1)) → ℂ) →ₗ[ℂ] (Fin (2 ^ (q + 5)) → ℂ) where
  toFun := liftLast p
  map_add' u v := by
    simp only [liftLast, sliceP_add, tensorP_add_left]
    abel
  map_smul' c v := by
    simp only [liftLast, sliceP_smul, tensorP_smul_left, smul_add, RingHom.id_apply]

theorem liftLin_apply (p : Fin 3) {q : ℕ} (s : Fin (2 ^ (q + 1)) → ℂ) :
    liftLin p q s = liftLast p s := rfl

/-- `liftLast p φ_z^{⊗(q+1)} = φ_z^{⊗q} ⊗ A_p J_p φ_z`. -/
theorem liftLast_phiPow (p : Fin 3) (q : ℕ) (z : ℂ) :
    liftLast p (phiPow z (q + 1)) = tensorP 2 (phiPow z q) (blockMap p (pauliJ p (phiPow z 1))) := by
  rw [blockMap_pauliJ_eq, phiPow_ket1, phiPow_ket1, zmod2_val_zero, zmod2_val_one, pow_zero,
    pow_one, one_smul, tensorP_add_right, tensorP_smul_right, liftLast, sliceP_phiPow,
    sliceP_phiPow, zmod2_val_zero, zmod2_val_one, pow_zero, pow_one, one_smul, tensorP_smul_left]

/-- **The five-block identity, tensored with `φ_z^{⊗q}`**:
    `φ_z^{⊗(q+5)} = Σ_p σ_p(z) (I ⊗ A_p J_p) φ_z^{⊗(q+1)}`. -/
theorem phiPow_eq_sum_liftLast (q : ℕ) (z : ℂ) :
    phiPow z (q + 5) = ∑ p : Fin 3, sigma p z • liftLast p (phiPow z (q + 1)) := by
  rw [phiPow_add z q 5, fiveblock z, tensorP_sum_right]
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [tensorP_smul_right, liftLast_phiPow]

/-! ### Digit-string bookkeeping on `q + 5 = (q + 1) + 4` -/

theorem splitLP_append {n m : ℕ} (a : Fin n → ZMod 2) (c : Fin m → ZMod 2) :
    splitLP (Fin.append a c) = a := by
  funext i
  simp [splitLP, Fin.append_left]

theorem splitRP_append {n m : ℕ} (a : Fin n → ZMod 2) (c : Fin m → ZMod 2) :
    splitRP (Fin.append a c) = c := by
  funext i
  simp [splitRP, Fin.append_right]

theorem append_add {n m : ℕ} (a a' : Fin n → ZMod 2) (c c' : Fin m → ZMod 2) :
    Fin.append a c + Fin.append a' c' = Fin.append (a + a') (c + c') := by
  funext i
  refine Fin.addCases (fun i => ?_) (fun i => ?_) i
  · simp [Fin.append_left]
  · simp [Fin.append_right]

theorem append_smul {n m : ℕ} (r : ZMod 2) (a : Fin n → ZMod 2) (c : Fin m → ZMod 2) :
    r • Fin.append a c = Fin.append (r • a) (r • c) := by
  funext i
  refine Fin.addCases (fun i => ?_) (fun i => ?_) i
  · simp [Fin.append_left]
  · simp [Fin.append_right]

theorem splitLP_add {n m : ℕ} (u v : Fin (n + m) → ZMod 2) :
    splitLP (u + v) = splitLP u + splitLP v := rfl

theorem splitRP_add {n m : ℕ} (u v : Fin (n + m) → ZMod 2) :
    splitRP (u + v) = splitRP u + splitRP v := rfl

theorem splitLP_smul {n m : ℕ} (r : ZMod 2) (u : Fin (n + m) → ZMod 2) :
    splitLP (r • u) = r • splitLP u := rfl

theorem splitRP_smul {n m : ℕ} (r : ZMod 2) (u : Fin (n + m) → ZMod 2) :
    splitRP (r • u) = r • splitRP u := rfl

/-- The first `q + 1` digits of `(x, c)` are `(x, c_0)`. -/
theorem splitLP_append_succ {q : ℕ} (x : Fin q → ZMod 2) (c : Fin 5 → ZMod 2) :
    splitLP (n := q + 1) (m := 4) (Fin.append x c : Fin (q + 5) → ZMod 2) = Fin.snoc x (c 0) := by
  funext i
  refine Fin.lastCases ?_ (fun j => ?_) i
  · simp only [splitLP, Fin.snoc_last]
    rw [show (Fin.castAdd 4 (Fin.last q) : Fin (q + 5)) = Fin.natAdd q (0 : Fin 5) from
      Fin.ext rfl]
    exact Fin.append_right x c 0
  · simp only [splitLP, Fin.snoc_castSucc]
    rw [show (Fin.castAdd 4 (Fin.castSucc j) : Fin (q + 5)) = Fin.castAdd 5 j from Fin.ext rfl]
    exact Fin.append_left x c j

/-- The last four digits of `(x, c)` are `c_1, …, c_4`. -/
theorem splitRP_append_succ {q : ℕ} (x : Fin q → ZMod 2) (c : Fin 5 → ZMod 2) :
    splitRP (n := q + 1) (m := 4) (Fin.append x c : Fin (q + 5) → ZMod 2) = fun i => c i.succ := by
  funext i
  simp only [splitRP]
  rw [show (Fin.natAdd (q + 1) i : Fin (q + 5)) = Fin.natAdd q i.succ from
    Fin.ext (by simp only [Fin.val_natAdd, Fin.val_succ]; omega)]
  exact Fin.append_right x c i.succ

/-- `(s ⊗ t)(x, c) = s(x, c_0) t(c_1, …, c_4)` for `s` on `q + 1` and `t` on
    four qubits. -/
theorem tensorP_apply_append {q : ℕ} (s : Fin (2 ^ (q + 1)) → ℂ) (t : Fin (2 ^ 4) → ℂ)
    (x : Fin q → ZMod 2) (c : Fin 5 → ZMod 2) :
    tensorP 2 s t ((digitsP 2 (q + 5)).symm (Fin.append x c))
      = s ((digitsP 2 (q + 1)).symm (Fin.snoc x (c 0)))
        * t ((digitsP 2 4).symm fun i => c i.succ) := by
  have h : digitsP 2 (q + 1 + 4) ((digitsP 2 (q + 5)).symm (Fin.append x c)) = Fin.append x c :=
    Equiv.apply_symm_apply (digitsP 2 (q + 5)) (Fin.append x c)
  show s ((digitsP 2 (q + 1)).symm (splitLP (digitsP 2 (q + 1 + 4)
      ((digitsP 2 (q + 5)).symm (Fin.append x c)))))
    * t ((digitsP 2 4).symm (splitRP (digitsP 2 (q + 1 + 4)
      ((digitsP 2 (q + 5)).symm (Fin.append x c))))) = _
  rw [h, splitLP_append_succ, splitRP_append_succ]

/-- `liftLast p s` at the digit string `(x, b)`. -/
theorem liftLast_apply (p : Fin 3) {q : ℕ} (s : Fin (2 ^ (q + 1)) → ℂ) (x : Fin q → ZMod 2)
    (b : Fin 5 → ZMod 2) :
    liftLast p s ((digitsP 2 (q + 5)).symm (Fin.append x b))
      = s ((digitsP 2 (q + 1)).symm (Fin.snoc x 0)) * wVec p 0 ((digitsP 2 5).symm b)
        + s ((digitsP 2 (q + 1)).symm (Fin.snoc x 1)) * wVec p 1 ((digitsP 2 5).symm b) := by
  simp only [liftLast, Pi.add_apply, tensorP, sliceP, Equiv.apply_symm_apply, splitLP_append,
    splitRP_append]

/-- Two vectors on `q + 5` qubits agreeing at every `(x, b)` are equal. -/
theorem ext_append {q : ℕ} {u v : Fin (2 ^ (q + 5)) → ℂ}
    (h : ∀ (x : Fin q → ZMod 2) (b : Fin 5 → ZMod 2),
      u ((digitsP 2 (q + 5)).symm (Fin.append x b)) = v ((digitsP 2 (q + 5)).symm (Fin.append x b))) :
    u = v := by
  funext idx
  obtain ⟨w, rfl⟩ := (digitsP 2 (q + 5)).symm.surjective idx
  obtain ⟨x, b, rfl⟩ : ∃ x b, w = Fin.append x b := ⟨_, _, (append_splitLP_splitRP w).symm⟩
  exact h x b

/-! ### The slot vectors by Hamming weight -/

theorem par_eq_cast (b : Fin 5 → ZMod 2) :
    (∑ j, b j) = ((hammingWeight b % 2 : ℕ) : ZMod 2) := by
  rw [ZMod.natCast_mod]
  simp [hammingWeight, Nat.cast_sum]

theorem slot0_zero_apply (b : Fin 5 → ZMod 2) :
    slot0 0 ((digitsP 2 5).symm b) = if hammingWeight b % 2 = 0 then 1 else 0 := by
  have hw := hammingWeight_le b
  simp only [slot0_zero, Pi.add_apply, dickeVec_apply', Equiv.apply_symm_apply]
  generalize hammingWeight b = w at hw ⊢
  interval_cases w <;> simp

theorem slot1_zero_apply (b : Fin 5 → ZMod 2) :
    slot1 0 ((digitsP 2 5).symm b) = if hammingWeight b % 2 = 1 then 1 else 0 := by
  have hw := hammingWeight_le b
  simp only [slot1_zero, Pi.add_apply, dickeVec_apply', Equiv.apply_symm_apply]
  generalize hammingWeight b = w at hw ⊢
  interval_cases w <;> simp

theorem hammingWeight_eq_card_iff {n : ℕ} (x : Fin n → ZMod 2) :
    hammingWeight x = n ↔ ∀ i, x i = 1 := by
  rw [hammingWeight_eq_card]
  have hc : (Finset.univ.filter fun i => x i = 1).card = n ↔
      (Finset.univ.filter fun i => x i = 1) = Finset.univ := by
    rw [← Finset.card_eq_iff_eq_univ, Fintype.card_fin]
  rw [hc, Finset.eq_univ_iff_forall]
  simp

theorem slot0_two_apply (b : Fin 5 → ZMod 2) :
    slot0 2 ((digitsP 2 5).symm b) = if ∀ i, b i = 0 then 1 else 0 := by
  simp only [slot0_two, dickeVec_apply', Equiv.apply_symm_apply, hammingWeight_eq_zero_iff,
    funext_iff, Pi.zero_apply]

theorem slot1_two_apply (b : Fin 5 → ZMod 2) :
    slot1 2 ((digitsP 2 5).symm b) = if ∀ i, b i = 1 then 1 else 0 := by
  simp only [slot1_two, dickeVec_apply', Equiv.apply_symm_apply, hammingWeight_eq_card_iff]

/-! ### The block involutions -/

/-- `b ↦ (Σ_i b_i, b_1, …, b_4)`. -/
def gOneFun (b : Fin 5 → ZMod 2) : Fin 5 → ZMod 2 :=
  fun i => if i = 0 then ∑ j, b j else b i

def gOne : (Fin 5 → ZMod 2) →ₗ[ZMod 2] (Fin 5 → ZMod 2) where
  toFun := gOneFun
  map_add' u v := by
    funext i
    simp only [gOneFun, Pi.add_apply, Finset.sum_add_distrib]
    split_ifs <;> rfl
  map_smul' r u := by
    funext i
    simp only [gOneFun, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    split_ifs <;> simp [Finset.mul_sum]

theorem gOne_apply (b : Fin 5 → ZMod 2) : gOne b = gOneFun b := rfl

theorem zmod2_two_eq_zero : (2 : ZMod 2) = 0 := by decide

theorem gOne_involutive : Function.Involutive gOne := by
  intro b
  funext i
  simp only [gOne_apply, gOneFun]
  by_cases hi : i = 0
  · subst hi
    simp only [if_true, Fin.sum_univ_five, Fin.isValue]
    simp only [show (1 : Fin 5) ≠ 0 by decide, show (2 : Fin 5) ≠ 0 by decide,
      show (3 : Fin 5) ≠ 0 by decide, show (4 : Fin 5) ≠ 0 by decide, if_false]
    linear_combination (b 1 + b 2 + b 3 + b 4) * zmod2_two_eq_zero
  · simp [hi]

/-- `b ↦ (b_0, b_0 + b_1, …, b_0 + b_4)`. -/
def gThreeFun (b : Fin 5 → ZMod 2) : Fin 5 → ZMod 2 :=
  fun i => if i = 0 then b 0 else b 0 + b i

def gThree : (Fin 5 → ZMod 2) →ₗ[ZMod 2] (Fin 5 → ZMod 2) where
  toFun := gThreeFun
  map_add' u v := by
    funext i
    simp only [gThreeFun, Pi.add_apply]
    split_ifs
    · rfl
    · abel
  map_smul' r u := by
    funext i
    simp only [gThreeFun, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    split_ifs
    · rfl
    · ring

theorem gThree_apply (b : Fin 5 → ZMod 2) : gThree b = gThreeFun b := rfl

theorem gThree_involutive : Function.Involutive gThree := by
  intro b
  funext i
  simp only [gThree_apply, gThreeFun]
  by_cases hi : i = 0
  · subst hi
    simp
  · simp only [hi, if_false, if_true]
    linear_combination b 0 * zmod2_two_eq_zero

/-- The block map `g` extended by the identity on the first `q` qubits. -/
def spreadLin (q : ℕ) (g : (Fin 5 → ZMod 2) →ₗ[ZMod 2] (Fin 5 → ZMod 2)) :
    (Fin (q + 5) → ZMod 2) →ₗ[ZMod 2] (Fin (q + 5) → ZMod 2) where
  toFun u := Fin.append (splitLP u) (g (splitRP u))
  map_add' u v := by
    rw [splitLP_add, splitRP_add, map_add, append_add]
  map_smul' r u := by
    rw [splitLP_smul, splitRP_smul, map_smul, append_smul, RingHom.id_apply]

theorem spreadLin_apply (q : ℕ) (g : (Fin 5 → ZMod 2) →ₗ[ZMod 2] (Fin 5 → ZMod 2))
    (u : Fin (q + 5) → ZMod 2) : spreadLin q g u = Fin.append (splitLP u) (g (splitRP u)) := rfl

theorem spreadLin_append (q : ℕ) (g : (Fin 5 → ZMod 2) →ₗ[ZMod 2] (Fin 5 → ZMod 2))
    (x : Fin q → ZMod 2) (b : Fin 5 → ZMod 2) :
    spreadLin q g (Fin.append x b) = Fin.append x (g b) := by
  rw [spreadLin_apply, splitLP_append, splitRP_append]

theorem spreadLin_involutive (q : ℕ) {g : (Fin 5 → ZMod 2) →ₗ[ZMod 2] (Fin 5 → ZMod 2)}
    (hg : Function.Involutive g) : Function.Involutive (spreadLin q g) := by
  intro u
  rw [spreadLin_apply q g u, spreadLin_append, hg, append_splitLP_splitRP]

/-- The affine involution of the digit strings as a linear equivalence. -/
def spreadEquiv (q : ℕ) (g : (Fin 5 → ZMod 2) →ₗ[ZMod 2] (Fin 5 → ZMod 2))
    (hg : Function.Involutive g) : (Fin (q + 5) → ZMod 2) ≃ₗ[ZMod 2] (Fin (q + 5) → ZMod 2) :=
  LinearEquiv.ofInvolutive (spreadLin q g) (spreadLin_involutive q hg)

theorem spreadEquiv_apply (q : ℕ) (g : (Fin 5 → ZMod 2) →ₗ[ZMod 2] (Fin 5 → ZMod 2))
    (hg : Function.Involutive g) (u : Fin (q + 5) → ZMod 2) :
    spreadEquiv q g hg u = spreadLin q g u := rfl

/-! ### Ancilla amplitudes -/

/-- `|+⟩^{⊗n}`, unnormalized. -/
noncomputable def plusPow (n : ℕ) : Fin (2 ^ n) → ℂ := powVecP 2 (fun _ => 1) n

/-- `|0⟩^{⊗n}`. -/
noncomputable def zeroPow (n : ℕ) : Fin (2 ^ n) → ℂ :=
  powVecP 2 (fun a => if a = 0 then 1 else 0) n

theorem plusPow_apply (n : ℕ) (idx : Fin (2 ^ n)) : plusPow n idx = 1 := by
  simp [plusPow, powVecP]

theorem zeroPow_apply (n : ℕ) (c : Fin n → ZMod 2) :
    zeroPow n ((digitsP 2 n).symm c) = if ∀ i, c i = 0 then 1 else 0 := by
  simp [zeroPow, powVecP, Finset.prod_ite_zero]

theorem isStabP_powVecP_of_one {f : ZMod 2 → ℂ} (hf : IsStabP 2 (powVecP 2 f 1)) :
    ∀ n, IsStabP 2 (powVecP 2 f n)
  | 0 => by
    have h : powVecP 2 f 0 = Pi.single ((digitsP 2 0).symm Fin.elim0) 1 := by
      funext idx
      rw [eq_of_fin_pow_zero idx ((digitsP 2 0).symm Fin.elim0)]
      simp [powVecP]
    rw [h]
    exact isStabP_single 2 0 _
  | n + 1 => by
    rw [← tensorP_powVecP]
    exact (isStabP_powVecP_of_one hf n).tensor hf

theorem isStabP_plusPow (n : ℕ) : IsStabP 2 (plusPow n) :=
  isStabP_powVecP_of_one isStabP_powVecP_one_const n

theorem isStabP_zeroPow (n : ℕ) : IsStabP 2 (zeroPow n) :=
  isStabP_powVecP_of_one (isStabP_powVecP_one_point 0) n

/-! ### The gate form for `p = 0` -/

/-- The translation `(0, e_0)`: it flips the first block digit. -/
def tOne (q : ℕ) : Fin (q + 5) → ZMod 2 := Fin.append 0 (Pi.single 0 1)

theorem zmod2_mod_two_cases (w : ℕ) :
    ((w % 2 : ℕ) : ZMod 2) = 0 ∧ w % 2 = 0 ∨ ((w % 2 : ℕ) : ZMod 2) = 1 ∧ w % 2 = 1 := by
  rcases Nat.mod_two_eq_zero_or_one w with h | h
  · left
    simp [h]
  · right
    simp [h]

/-- `(I ⊗ A_1 X) s` is the pullback of `s ⊗ |+⟩^{⊗4}` along `(x, b) ↦ (x, 1 + Σ b, b_1, …, b_4)`. -/
theorem liftLast_zero_eq {q : ℕ} (s : Fin (2 ^ (q + 1)) → ℂ) :
    liftLast 0 s = permVec 2 (fun u => spreadEquiv q gOne gOne_involutive u + tOne q)
      (tensorP 2 (n := q + 1) (m := 4) s (plusPow 4)) := by
  apply ext_append
  intro x b
  rw [liftLast_apply, permVec_apply, spreadEquiv_apply, spreadLin_append, tOne, append_add,
    add_zero, tensorP_apply_append, plusPow_apply, mul_one, wVec_zero_zero, wVec_zero_one,
    slot1_zero_apply, slot0_zero_apply]
  have h0 : (gOne b + Pi.single (0 : Fin 5) (1 : ZMod 2) : Fin 5 → ZMod 2) 0
      = ((hammingWeight b % 2 : ℕ) : ZMod 2) + 1 := by
    simp [gOne_apply, gOneFun, par_eq_cast]
  rw [h0]
  rcases zmod2_mod_two_cases (hammingWeight b) with ⟨h, h'⟩ | ⟨h, h'⟩
  · rw [h, h', zero_add]
    simp
  · rw [h, h', zmod2_one_add_one]
    simp

/-! ### The gate form for `p = 1` -/

theorem IsQuadPhase.sum' {n : ℕ} {ι : Type*} (t : Finset ι) (θ : ι → (Fin n → ZMod 2) → ℕ)
    (h : ∀ i ∈ t, IsQuadPhase 2 (θ i)) : IsQuadPhase 2 (fun x => ∑ i ∈ t, θ i x) := by
  intro k x0 W
  have := IsPhaseExp.sum (p := 2) t
    (fun i y => ((θ i (affinePtP x0 W y) : ℕ) : ZMod (stabPeriod 2))) (fun i hi => h i hi k x0 W)
  simpa only [Nat.cast_sum] using this

/-- The phase `i^{|b|}` on the block is a stabilizer phase (`S` on each block qubit). -/
theorem isQuadPhase_blockWeight (q : ℕ) :
    IsQuadPhase 2 (fun u : Fin (q + 5) → ZMod 2 => hammingWeight (splitRP u)) := by
  have h : (fun u : Fin (q + 5) → ZMod 2 => hammingWeight (splitRP u))
      = fun u => ∑ i : Fin 5, 1 * (u (Fin.natAdd q i)).val := by
    funext u
    simp [hammingWeight, splitRP]
  rw [h]
  exact IsQuadPhase.sum' _ _ fun i _ => isQuadPhase_sGate (Fin.natAdd q i) 1

theorem slot0_one_apply (b : Fin 5 → ZMod 2) :
    slot0 1 ((digitsP 2 5).symm b)
      = Complex.I ^ hammingWeight b * (if hammingWeight b % 2 = 0 then 1 else 0) := by
  have hw := hammingWeight_le b
  simp only [slot0_one, Pi.add_apply, Pi.sub_apply, dickeVec_apply', Equiv.apply_symm_apply]
  generalize hammingWeight b = w at hw ⊢
  have h5 : Complex.I ^ 5 = Complex.I := by rw [pow_succ, Complex.I_pow_four, one_mul]
  interval_cases w <;> simp [Complex.I_sq, Complex.I_pow_four, h5]

theorem slot1_one_apply (b : Fin 5 → ZMod 2) :
    slot1 1 ((digitsP 2 5).symm b)
      = -Complex.I * Complex.I ^ hammingWeight b * (if hammingWeight b % 2 = 1 then 1 else 0) := by
  have hw := hammingWeight_le b
  simp only [slot1_one, Pi.add_apply, Pi.sub_apply, dickeVec_apply', Equiv.apply_symm_apply]
  generalize hammingWeight b = w at hw ⊢
  have h5 : Complex.I ^ 5 = Complex.I := by rw [pow_succ, Complex.I_pow_four, one_mul]
  interval_cases w <;> simp [Complex.I_sq, Complex.I_pow_four, h5]

/-- `(I ⊗ A_2 XZ) s = -i · i^{|b|} (I ⊗ A_1 X)(S³ s)`. -/
theorem liftLast_one_eq {q : ℕ} (s : Fin (2 ^ (q + 1)) → ℂ) :
    liftLast 1 s = (-Complex.I) • phaseVec 2 (fun u => hammingWeight (splitRP u))
      (liftLast 0 (sgate (Fin.last q) 3 s)) := by
  apply ext_append
  intro x b
  rw [liftLast_apply, Pi.smul_apply, phaseVec_apply, liftLast_apply, sgate_apply, sgate_apply,
    Fin.snoc_last, Fin.snoc_last, splitRP_append, wVec_one_zero, wVec_one_one, wVec_zero_zero,
    wVec_zero_one, Pi.neg_apply, slot1_one_apply, slot0_one_apply, slot1_zero_apply,
    slot0_zero_apply, zeta_two, zmod2_val_zero, zmod2_val_one, mul_zero, mul_one, pow_zero,
    I_pow_three, smul_eq_mul]
  linear_combination (-(Complex.I ^ hammingWeight b * s ((digitsP 2 (q + 1)).symm (Fin.snoc x 1))
    * (if hammingWeight b % 2 = 0 then (1 : ℂ) else 0))) * Complex.I_sq

/-! ### The gate form for `p = 2` -/

theorem zmod2_one_add_eq_zero_iff (c : ZMod 2) : 1 + c = 0 ↔ c = 1 := by
  rcases zmod2_cases c with rfl | rfl <;> decide

/-- `(I ⊗ A_3 Z) s`: the pullback of `s ⊗ |0⟩^{⊗4}` along
    `(x, b) ↦ (x, b_0, b_0 + b_1, …, b_0 + b_4)`, then `Z` on the first block qubit. -/
theorem liftLast_two_eq {q : ℕ} (s : Fin (2 ^ (q + 1)) → ℂ) :
    liftLast 2 s = sgate (Fin.natAdd q (0 : Fin 5)) 2
      (permVec 2 (fun u => spreadEquiv q gThree gThree_involutive u)
        (tensorP 2 (n := q + 1) (m := 4) s (zeroPow 4))) := by
  apply ext_append
  intro x b
  rw [liftLast_apply, sgate_apply, permVec_apply, spreadEquiv_apply, spreadLin_append,
    tensorP_apply_append, zeroPow_apply, Fin.append_right, wVec_two_zero, wVec_two_one,
    Pi.neg_apply, slot0_two_apply, slot1_two_apply, zeta_two]
  have h0 : gThree b 0 = b 0 := by simp [gThree_apply, gThreeFun]
  have hs : ∀ i : Fin 4, gThree b i.succ = b 0 + b i.succ := by
    intro i
    simp [gThree_apply, gThreeFun, Fin.succ_ne_zero]
  simp only [h0, hs]
  rcases zmod2_cases (b 0) with hb | hb
  · simp [Fin.forall_fin_succ, hb]
  · simp [Fin.forall_fin_succ, hb, zmod2_val_one, zmod2_one_add_eq_zero_iff, Complex.I_sq]
    try (split_ifs <;> simp)

/-! ### Stabilizer images -/

theorem isStabP_liftLast_zero {q : ℕ} {s : Fin (2 ^ (q + 1)) → ℂ} (hs : IsStabP 2 s) :
    IsStabP 2 (liftLast 0 s) := by
  rw [liftLast_zero_eq]
  have h : IsStabP 2 (n := q + 5) (tensorP 2 (n := q + 1) (m := 4) s (plusPow 4)) :=
    hs.tensor (isStabP_plusPow 4)
  exact h.permVec_affine (spreadEquiv q gOne gOne_involutive) (tOne q)

theorem isStabP_liftLast_one {q : ℕ} {s : Fin (2 ^ (q + 1)) → ℂ} (hs : IsStabP 2 s) :
    IsStabP 2 (liftLast 1 s) := by
  rw [liftLast_one_eq]
  exact ((isStabP_liftLast_zero (hs.sgate (Fin.last q) 3)).phaseVec
    (isQuadPhase_blockWeight q)).smul (neg_ne_zero.mpr Complex.I_ne_zero)

theorem isStabP_liftLast_two {q : ℕ} {s : Fin (2 ^ (q + 1)) → ℂ} (hs : IsStabP 2 s) :
    IsStabP 2 (liftLast 2 s) := by
  rw [liftLast_two_eq]
  have h : IsStabP 2 (n := q + 5) (tensorP 2 (n := q + 1) (m := 4) s (zeroPow 4)) :=
    hs.tensor (isStabP_zeroPow 4)
  exact (h.permVec_linear (spreadEquiv q gThree gThree_involutive)).sgate _ 2

/-- **`(I ⊗ A_p J_p)` maps stabilizer states to stabilizer states.** -/
theorem _root_.StabRank.IsStabP.liftLast (p : Fin 3) {q : ℕ} {s : Fin (2 ^ (q + 1)) → ℂ}
    (hs : IsStabP 2 s) : IsStabP 2 (liftLast p s) := by
  match p with
  | 0 => exact isStabP_liftLast_zero hs
  | 1 => exact isStabP_liftLast_one hs
  | 2 => exact isStabP_liftLast_two hs

/-- A stabilizer state lifts to a nonzero vector. -/
theorem liftLast_ne_zero (p : Fin 3) {q : ℕ} {s : Fin (2 ^ (q + 1)) → ℂ} (hs : IsStabP 2 s) :
    liftLast p s ≠ 0 :=
  (hs.liftLast p).ne_zero

theorem append_zero_left (x : Fin 0 → ZMod 2) (b : Fin 5 → ZMod 2) :
    (Fin.append x b : Fin (0 + 5) → ZMod 2) = b := by
  funext i
  have hi : i = Fin.natAdd 0 i := Fin.ext (Nat.zero_add _).symm
  conv_lhs => rw [hi]
  exact Fin.append_right x b i

theorem snoc_zero_left (x : Fin 0 → ZMod 2) (a : ZMod 2) :
    (Fin.snoc x a : Fin (0 + 1) → ZMod 2) = fun _ => a := by
  funext i
  have hi : i = Fin.last 0 := Fin.ext (Nat.lt_one_iff.mp i.isLt)
  rw [hi, Fin.snoc_last]

/-- **The one-qubit case**: `A_p J_p` maps one-qubit stabilizer states to
    stabilizer states (the stabilizer-image statement of Lemma
    `lem:fiveblock`). -/
theorem isStabP_blockMap_pauliJ (p : Fin 3) {s : Fin (2 ^ 1) → ℂ} (hs : IsStabP 2 s) :
    IsStabP 2 (blockMap p (pauliJ p s)) := by
  have e : liftLast p (q := 0) s = blockMap p (pauliJ p s) := by
    apply ext_append
    intro x b
    rw [liftLast_apply, blockMap_pauliJ_eq, Pi.add_apply, Pi.smul_apply, Pi.smul_apply,
      smul_eq_mul, smul_eq_mul, append_zero_left, snoc_zero_left, snoc_zero_left]
    rfl
  rw [← e]
  exact hs.liftLast p

end StabRank.Lift
