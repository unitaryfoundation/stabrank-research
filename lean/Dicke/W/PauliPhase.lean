/-
Conjugation of `X^a Z^z` and of `(1 + μ X^a Z^z)/2` by the diagonal gates
`S^k` on a wire and `CZ` on a pair of wires (plan P2 of `PLAN.md`, second
half).

  S_i^k X^a Z^z S_i^(-k) = i^(k a_i) X^a Z^(z + k a_i e_i),
  CZ_ij X^a Z^z CZ_ij    = (-1)^(a_i a_j) X^a Z^(z + a_j e_i + a_i e_j),

(`sgate_pauliVec`, `czgate_pauliVec`), from the pointwise identities on the
bits of one or two coordinates. The projector conjugates with `μ` replaced
by `μ c` for the scalar `c` of the gate (`sgate_pauliProj`,
`czgate_pauliProj`), the Hermitian condition is carried along
(`IsHermPauli.sgate`, `IsHermPauli.czgate`), and `S_i^k` is undone by
`S_i^(3k)` while `CZ` is its own inverse (`sgate_sgate_three`,
`czgate_czgate`). With `Dicke.W.PauliConj` this is the full gate set of
the reduction of plan P3.
-/
import Dicke.W.PauliConj

namespace StabRank

open Stabilizer

/-! ### Scalar facts about `i` and the bits -/

theorem zeta_two_pow_two_mul (m : ℕ) : zeta 2 ^ (2 * m) = (-1) ^ m := by
  rw [pow_mul, zeta_two_sq]

theorem zeta_two_pow_four_mul (m : ℕ) : zeta 2 ^ (4 * m) = 1 := by
  rw [pow_mul, show zeta 2 ^ 4 = 1 from zeta_pow_period 2, one_pow]

theorem neg_one_pow_mod_two' (m : ℕ) : ((-1 : ℂ) ^ (m % 2)) = (-1) ^ m :=
  (neg_one_pow_eq_pow_mod_two (R := ℂ) (n := m)).symm

/-- The one-coordinate identity behind the `S^k` conjugation. -/
theorem sgate_bit_identity (k : ℕ) (xi ai : ZMod 2) :
    zeta 2 ^ (k * xi.val)
      = zeta 2 ^ (k * ai.val) * ((-1) ^ (((k : ZMod 2) * ai).val * (xi + ai).val)
          * zeta 2 ^ (k * (xi + ai).val)) := by
  rcases zmod2_cases ai with rfl | rfl
  · simp
  · rcases zmod2_cases xi with rfl | rfl
    · simp only [zero_add, mul_one, zmod2_val_one, ZMod.val_natCast]
      rw [zmod2_val_zero, mul_zero, pow_zero, neg_one_pow_mod_two']
      have hk : zeta 2 ^ k * zeta 2 ^ k = (-1 : ℂ) ^ k := by
        rw [← pow_add, ← two_mul, zeta_two_pow_two_mul]
      have hk2 : ((-1 : ℂ) ^ k) * (-1) ^ k = 1 := by
        rw [← mul_pow]
        simp
      linear_combination (-(-1 : ℂ) ^ k) * hk - hk2
    · rw [zmod2_add_self]
      simp

/-- The two-coordinate identity behind the `CZ` conjugation. -/
theorem czgate_bit_identity (xi xj ai aj : ZMod 2) :
    ((-1 : ℂ) ^ (xi.val * xj.val))
      = (-1) ^ (ai.val * aj.val)
          * ((-1) ^ (aj.val * (xi + ai).val) * (-1) ^ (ai.val * (xj + aj).val)
            * (-1) ^ ((xi + ai).val * (xj + aj).val)) := by
  rcases zmod2_cases ai with rfl | rfl <;> rcases zmod2_cases aj with rfl | rfl <;>
    rcases zmod2_cases xi with rfl | rfl <;> rcases zmod2_cases xj with rfl | rfl <;>
    norm_num [ZMod.val_add, zmod2_val_zero, zmod2_val_one, zmod2_val_two]

/-- `(-1)^⟨z + w, x⟩ = (-1)^⟨z, x⟩ (-1)^⟨w, x⟩`. -/
theorem neg_one_pow_zdot_add_left {n : ℕ} (z w x : Fin n → ZMod 2) :
    ((-1 : ℂ) ^ zdot (z + w) x) = (-1) ^ zdot z x * (-1) ^ zdot w x := by
  rw [zdot_comm, neg_one_pow_zdot_add, zdot_comm x z, zdot_comm x w]

/-! ### `S^k` on wire `i` -/

theorem sgate_sgate_three {m : ℕ} (i : Fin m) (k : ℕ) (v : Fin (2 ^ m) → ℂ) :
    sgate i (3 * k) (sgate i k v) = v := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 m).symm.surjective idx
  rw [sgate_apply, sgate_apply, ← mul_assoc, ← pow_add]
  rw [show 3 * k * (x i).val + k * (x i).val = 4 * (k * (x i).val) by ring,
    zeta_two_pow_four_mul, one_mul]

theorem sgate_add {m : ℕ} (i : Fin m) (k : ℕ) (u v : Fin (2 ^ m) → ℂ) :
    sgate i k (u + v) = sgate i k u + sgate i k v :=
  (phaseLin 2 (fun x => k * (x i).val)).map_add u v

theorem sgate_smul {m : ℕ} (i : Fin m) (k : ℕ) (c : ℂ) (v : Fin (2 ^ m) → ℂ) :
    sgate i k (c • v) = c • sgate i k v :=
  (phaseLin 2 (fun x => k * (x i).val)).map_smul c v

/-- `S_i^k X^a Z^z = i^(k a_i) X^a Z^(z + k a_i e_i) S_i^k`. -/
theorem sgate_pauliVec {m : ℕ} (i : Fin m) (k : ℕ) (a z : Fin m → ZMod 2)
    (v : Fin (2 ^ m) → ℂ) :
    sgate i k (pauliVec a z v)
      = (zeta 2 ^ (k * (a i).val)) • pauliVec a (z + Pi.single i ((k : ZMod 2) * a i))
          (sgate i k v) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 m).symm.surjective idx
  rw [sgate_apply, pauliVec_apply, Pi.smul_apply, smul_eq_mul, pauliVec_apply, sgate_apply]
  have h1 : ((-1 : ℂ) ^ zdot (z + Pi.single i ((k : ZMod 2) * a i)) (x + a))
      = (-1) ^ zdot z (x + a) * (-1) ^ (((k : ZMod 2) * a i).val * ((x + a) i).val) := by
    rw [neg_one_pow_zdot_add_left, zdot_single_left]
  rw [h1, Pi.add_apply, sgate_bit_identity k (x i) (a i)]
  ring

theorem sgate_pauliProj {m : ℕ} (i : Fin m) (k : ℕ) (a z : Fin m → ZMod 2) (μ : ℂ)
    (v : Fin (2 ^ m) → ℂ) :
    sgate i k (pauliProj a z μ v)
      = pauliProj a (z + Pi.single i ((k : ZMod 2) * a i)) (μ * zeta 2 ^ (k * (a i).val))
          (sgate i k v) := by
  unfold pauliProj
  rw [sgate_smul, sgate_add, sgate_smul, sgate_pauliVec, smul_smul, mul_comm μ]

theorem IsHermPauli.sgate {m : ℕ} (i : Fin m) (k : ℕ) {a z : Fin m → ZMod 2} {μ : ℂ}
    (h : IsHermPauli a z μ) :
    IsHermPauli a (z + Pi.single i ((k : ZMod 2) * a i)) (μ * zeta 2 ^ (k * (a i).val)) := by
  unfold IsHermPauli at h ⊢
  rw [neg_one_pow_zdot_add_left, zdot_single_left, mul_pow,
    ← pow_mul, show k * (a i).val * 2 = 2 * (k * (a i).val) by ring, zeta_two_pow_two_mul]
  have hb : ((-1 : ℂ) ^ (k * (a i).val)) * (-1) ^ (((k : ZMod 2) * a i).val * (a i).val) = 1 := by
    rcases zmod2_cases (a i) with h0 | h1
    · rw [h0]
      simp
    · rw [h1]
      simp only [mul_one, zmod2_val_one, ZMod.val_natCast, neg_one_pow_mod_two', ← mul_pow]
      simp
  linear_combination ((-1 : ℂ) ^ zdot z a * μ ^ 2) * hb + h

/-- Conjugated form: `Π_{a,z,μ} = S_i^(3k) ∘ Π_{a,z',μ c} ∘ S_i^k`. -/
theorem pauliProj_eq_sgate_conj {m : ℕ} (i : Fin m) (k : ℕ) (a z : Fin m → ZMod 2) (μ : ℂ)
    (v : Fin (2 ^ m) → ℂ) :
    pauliProj a z μ v
      = sgate i (3 * k) (pauliProj a (z + Pi.single i ((k : ZMod 2) * a i))
          (μ * zeta 2 ^ (k * (a i).val)) (sgate i k v)) := by
  rw [← sgate_pauliProj, sgate_sgate_three]

theorem pauliProj_stab_of_sgate {m : ℕ} (i : Fin m) (k : ℕ) (a z : Fin m → ZMod 2) (μ : ℂ)
    (hP' : ∀ s : Fin (2 ^ m) → ℂ, IsStabP 2 s →
      pauliProj a (z + Pi.single i ((k : ZMod 2) * a i)) (μ * zeta 2 ^ (k * (a i).val)) s = 0
      ∨ IsStabP 2 (pauliProj a (z + Pi.single i ((k : ZMod 2) * a i))
          (μ * zeta 2 ^ (k * (a i).val)) s)) :
    ∀ s : Fin (2 ^ m) → ℂ, IsStabP 2 s → pauliProj a z μ s = 0 ∨ IsStabP 2 (pauliProj a z μ s) :=
  pauliProj_stab_of_conj a z μ _ _ _ (phaseLin 2 (fun x => k * (x i).val))
    (phaseLin 2 (fun x => 3 * k * (x i).val)) (fun _ hs => hs.sgate i k)
    (fun _ hs => hs.sgate i (3 * k)) (fun v => pauliProj_eq_sgate_conj i k a z μ v) hP'

/-! ### `CZ` on wires `i`, `j` -/

/-- `CZ_ij`: the phase `(-1)^(x_i x_j)`, written with the library's exponent. -/
noncomputable def czgate {m : ℕ} (i j : Fin m) (v : Fin (2 ^ m) → ℂ) : Fin (2 ^ m) → ℂ :=
  phaseVec 2 (fun x => (stabPeriod 2 / 2) * (x i).val * (x j).val) v

theorem czgate_apply {m : ℕ} (i j : Fin m) (v : Fin (2 ^ m) → ℂ) (x : Fin m → ZMod 2) :
    czgate i j v ((digitsP 2 m).symm x)
      = (-1) ^ ((x i).val * (x j).val) * v ((digitsP 2 m).symm x) := by
  rw [czgate, phaseVec_apply, stabPeriod_two_div, mul_assoc, zeta_two_pow_two_mul]

theorem IsStabP.czgate {m : ℕ} (i j : Fin m) {v : Fin (2 ^ m) → ℂ} (hv : IsStabP 2 v) :
    IsStabP 2 (czgate i j v) :=
  hv.phaseVec (isQuadPhase_czGate i j)

theorem czgate_czgate {m : ℕ} (i j : Fin m) (v : Fin (2 ^ m) → ℂ) :
    czgate i j (czgate i j v) = v := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 m).symm.surjective idx
  rw [czgate_apply, czgate_apply, ← mul_assoc, ← mul_pow]
  simp

theorem czgate_add {m : ℕ} (i j : Fin m) (u v : Fin (2 ^ m) → ℂ) :
    czgate i j (u + v) = czgate i j u + czgate i j v :=
  (phaseLin 2 (fun x => (stabPeriod 2 / 2) * (x i).val * (x j).val)).map_add u v

theorem czgate_smul {m : ℕ} (i j : Fin m) (c : ℂ) (v : Fin (2 ^ m) → ℂ) :
    czgate i j (c • v) = c • czgate i j v :=
  (phaseLin 2 (fun x => (stabPeriod 2 / 2) * (x i).val * (x j).val)).map_smul c v

/-- `CZ_ij X^a Z^z = (-1)^(a_i a_j) X^a Z^(z + a_j e_i + a_i e_j) CZ_ij`. -/
theorem czgate_pauliVec {m : ℕ} (i j : Fin m) (a z : Fin m → ZMod 2)
    (v : Fin (2 ^ m) → ℂ) :
    czgate i j (pauliVec a z v)
      = ((-1 : ℂ) ^ ((a i).val * (a j).val))
          • pauliVec a (z + Pi.single i (a j) + Pi.single j (a i)) (czgate i j v) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 m).symm.surjective idx
  rw [czgate_apply, pauliVec_apply, Pi.smul_apply, smul_eq_mul, pauliVec_apply, czgate_apply]
  have h1 : ((-1 : ℂ) ^ zdot (z + Pi.single i (a j) + Pi.single j (a i)) (x + a))
      = (-1) ^ zdot z (x + a) * (-1) ^ ((a j).val * ((x + a) i).val)
          * (-1) ^ ((a i).val * ((x + a) j).val) := by
    rw [neg_one_pow_zdot_add_left, neg_one_pow_zdot_add_left, zdot_single_left, zdot_single_left]
  rw [h1, Pi.add_apply, Pi.add_apply, czgate_bit_identity (x i) (x j) (a i) (a j)]
  ring

theorem czgate_pauliProj {m : ℕ} (i j : Fin m) (a z : Fin m → ZMod 2) (μ : ℂ)
    (v : Fin (2 ^ m) → ℂ) :
    czgate i j (pauliProj a z μ v)
      = pauliProj a (z + Pi.single i (a j) + Pi.single j (a i))
          (μ * (-1) ^ ((a i).val * (a j).val)) (czgate i j v) := by
  unfold pauliProj
  rw [czgate_smul, czgate_add, czgate_smul, czgate_pauliVec i j, smul_smul, mul_comm μ]

theorem IsHermPauli.czgate {m : ℕ} (i j : Fin m) {a z : Fin m → ZMod 2} {μ : ℂ}
    (h : IsHermPauli a z μ) :
    IsHermPauli a (z + Pi.single i (a j) + Pi.single j (a i))
      (μ * (-1) ^ ((a i).val * (a j).val)) := by
  unfold IsHermPauli at h ⊢
  rw [neg_one_pow_zdot_add_left, neg_one_pow_zdot_add_left, zdot_single_left, zdot_single_left,
    mul_pow, ← pow_mul]
  have hb : ((-1 : ℂ) ^ ((a i).val * (a j).val * 2))
      * ((-1) ^ ((a j).val * (a i).val) * (-1) ^ ((a i).val * (a j).val)) = 1 := by
    rw [mul_comm (a j).val, ← pow_add, ← pow_add]
    rw [show (a i).val * (a j).val * 2 + ((a i).val * (a j).val + (a i).val * (a j).val)
      = 2 * (2 * ((a i).val * (a j).val)) by ring, pow_mul]
    simp
  linear_combination ((-1 : ℂ) ^ zdot z a * μ ^ 2) * hb + h

/-- Conjugated form: `Π_{a,z,μ} = CZ_ij ∘ Π_{a,z',μ c} ∘ CZ_ij`. -/
theorem pauliProj_eq_czgate_conj {m : ℕ} (i j : Fin m) (a z : Fin m → ZMod 2)
    (μ : ℂ) (v : Fin (2 ^ m) → ℂ) :
    pauliProj a z μ v
      = czgate i j (pauliProj a (z + Pi.single i (a j) + Pi.single j (a i))
          (μ * (-1) ^ ((a i).val * (a j).val)) (czgate i j v)) := by
  rw [← czgate_pauliProj i j, czgate_czgate]

theorem pauliProj_stab_of_czgate {m : ℕ} (i j : Fin m) (a z : Fin m → ZMod 2) (μ : ℂ)
    (hP' : ∀ s : Fin (2 ^ m) → ℂ, IsStabP 2 s →
      pauliProj a (z + Pi.single i (a j) + Pi.single j (a i))
          (μ * (-1) ^ ((a i).val * (a j).val)) s = 0
      ∨ IsStabP 2 (pauliProj a (z + Pi.single i (a j) + Pi.single j (a i))
          (μ * (-1) ^ ((a i).val * (a j).val)) s)) :
    ∀ s : Fin (2 ^ m) → ℂ, IsStabP 2 s → pauliProj a z μ s = 0 ∨ IsStabP 2 (pauliProj a z μ s) :=
  pauliProj_stab_of_conj a z μ _ _ _
    (phaseLin 2 (fun x => (stabPeriod 2 / 2) * (x i).val * (x j).val))
    (phaseLin 2 (fun x => (stabPeriod 2 / 2) * (x i).val * (x j).val))
    (fun _ hs => hs.czgate i j) (fun _ hs => hs.czgate i j)
    (fun v => pauliProj_eq_czgate_conj i j a z μ v) hP'

end StabRank
