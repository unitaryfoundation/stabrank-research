/-
A Lagrangian element with nonzero `X`-part for every stabilizer state that
is not a point mass (plan P4 of `PLAN.md`; the dimension argument in the
proof of `lem:projsep` of the paper, done from the canonical data instead).

For `s = c · stabVecP x0 W Q l` with `k ≥ 1` generators and injective
parametrisation `y ↦ x0 + Wᵀ y`, take `a = W 0`, the first generator, which
is nonzero by injectivity. Translating by `a` is the substitution
`y ↦ y + e_0` on the flat, and the phase changes by `ζ^C (-1)^(L y)` with
`L` linear over `F_2` (`phaseZ_add_right` of `Dicke.PlusSlice`,
`zeta_pow_quadPhaseP_add_single`). A `z` with `⟨z, Wᵀ y⟩ = L y` for all `y`
exists because `y ↦ Wᵀ y` is injective, so its dual map is surjective
(`LinearMap.dualMap_surjective_of_injective`); then `X^a Z^z s = θ s` for a
constant `θ` (`exists_pauli_eigen_of_stabVecP`). An eigenvector relation
`X^a Z^z s = θ s` of a nonzero `s` forces `θ^2 = (-1)^⟨a, z⟩`, so
`μ = -θ⁻¹` is Hermitian and `(1 + μ X^a Z^z) s / 2 = 0`
(`IsStabP.exists_killing_proj`). The alternative, `k = 0`, is a point mass
(`IsStabP.point_or_eigen`).
-/
import Dicke.W.PauliProj

namespace StabRank

open Stabilizer

/-! ### The parity form on `F_2^n`, and `zdot` read in `ZMod 2` -/

theorem neg_one_pow_zdot_eq_val {n : ℕ} (z x : Fin n → ZMod 2) :
    ((-1 : ℂ) ^ zdot z x) = (-1) ^ (∑ i, z i * x i).val := by
  rw [neg_one_pow_eq_pow_mod_two (R := ℂ) (n := zdot z x), ← ZMod.val_natCast]
  congr 2
  unfold zdot
  simp only [Nat.cast_sum, Nat.cast_mul, ZMod.natCast_zmod_val]

theorem sum_mul_affinePtP {n k : ℕ} (z x0 : Fin n → ZMod 2) (W : Fin k → Fin n → ZMod 2)
    (y : Fin k → ZMod 2) :
    ∑ i, z i * affinePtP x0 W y i = ∑ i, z i * x0 i + ∑ i, z i * (∑ j, y j * W j i) := by
  simp only [affinePtP, mul_add, Finset.sum_add_distrib]

/-! ### The phase change under `y ↦ y + e_{j₀}` -/

theorem zeta_pow_quadPhaseP_add_single {k : ℕ} (Q : Fin k → Fin k → ZMod 2)
    (l : Fin k → ZMod (stabPeriod 2)) (j0 : Fin k) :
    ∃ (C : ℕ) (N : Fin k → ZMod 2), ∀ y,
      zeta 2 ^ quadPhaseP Q l (y + Pi.single j0 1)
        = zeta 2 ^ quadPhaseP Q l y * zeta 2 ^ C * (-1) ^ (∑ t, y t * N t).val := by
  obtain ⟨C, N, h⟩ := phaseZ_add_right Q l (Pi.single j0 1)
  refine ⟨C.val, N, fun y => ?_⟩
  rw [← zeta_two_pow_two_mul, ← pow_add, ← pow_add]
  apply zeta_pow_eq_of_zmod
  rw [Nat.cast_add, Nat.cast_add, natCast_quadPhaseP, natCast_quadPhaseP, h y,
    ZMod.natCast_zmod_val, Nat.cast_mul]
  unfold qcast
  rw [stabPeriod_two_div, Nat.cast_ofNat]

/-! ### The dual vector -/

/-- `y ↦ Wᵀ y`, the linear part of the parametrisation. -/
def rowComb {n k : ℕ} (W : Fin k → Fin n → ZMod 2) :
    (Fin k → ZMod 2) →ₗ[ZMod 2] (Fin n → ZMod 2) where
  toFun y := fun i => ∑ j, y j * W j i
  map_add' y y' := by
    funext i
    simp [add_mul, Finset.sum_add_distrib]
  map_smul' c y := by
    funext i
    simp [Finset.mul_sum, mul_assoc]

theorem rowComb_apply {n k : ℕ} (W : Fin k → Fin n → ZMod 2) (y : Fin k → ZMod 2) (i : Fin n) :
    rowComb W y i = ∑ j, y j * W j i := rfl

/-- The linear form `y ↦ Σ_t y_t N_t`. -/
def linForm {k : ℕ} (N : Fin k → ZMod 2) : (Fin k → ZMod 2) →ₗ[ZMod 2] ZMod 2 where
  toFun y := ∑ t, y t * N t
  map_add' y y' := by
    simp [add_mul, Finset.sum_add_distrib]
  map_smul' c y := by
    simp [Finset.mul_sum, mul_assoc]

theorem linForm_apply {k : ℕ} (N : Fin k → ZMod 2) (y : Fin k → ZMod 2) :
    linForm N y = ∑ t, y t * N t := rfl

theorem rowComb_injective {n k : ℕ} (x0 : Fin n → ZMod 2) (W : Fin k → Fin n → ZMod 2)
    (hinj : Function.Injective (affinePtP x0 W)) : Function.Injective (rowComb W) := by
  intro y y' h
  apply hinj
  funext i
  have := congrFun h i
  simp only [affinePtP]
  rw [← rowComb_apply, ← rowComb_apply, this]

/-- **The dual vector**: for independent generators there is `z` with
    `⟨z, Wᵀ y⟩ = Σ_t y_t N_t` for every `y`. -/
theorem exists_dual_vector {n k : ℕ} (x0 : Fin n → ZMod 2) (W : Fin k → Fin n → ZMod 2)
    (hinj : Function.Injective (affinePtP x0 W)) (N : Fin k → ZMod 2) :
    ∃ z : Fin n → ZMod 2, ∀ y : Fin k → ZMod 2,
      ∑ i, z i * (∑ j, y j * W j i) = ∑ t, y t * N t := by
  obtain ⟨φ, hφ⟩ :=
    LinearMap.dualMap_surjective_of_injective (rowComb_injective x0 W hinj) (linForm N)
  refine ⟨fun i => φ (fun j => if i = j then 1 else 0), fun y => ?_⟩
  have h1 : φ (rowComb W y) = ∑ t, y t * N t := by
    have := LinearMap.congr_fun hφ y
    rw [LinearMap.dualMap_apply, linForm_apply] at this
    exact this
  have h2 : φ (rowComb W y)
      = ∑ i, φ (fun j => if i = j then 1 else 0) * (∑ j, y j * W j i) := by
    rw [LinearMap.pi_apply_eq_sum_univ φ (rowComb W y)]
    exact Finset.sum_congr rfl fun i _ => by rw [smul_eq_mul, mul_comm, rowComb_apply]
  rw [← h2, h1]

/-! ### The eigenvector relation -/

theorem affinePtP_add_single {n k : ℕ} (x0 : Fin n → ZMod 2) (W : Fin k → Fin n → ZMod 2)
    (j0 : Fin k) (y : Fin k → ZMod 2) :
    affinePtP x0 W (y + Pi.single j0 1) = affinePtP x0 W y + W j0 := by
  rw [affinePtP_add]
  congr 1
  rw [Finset.sum_eq_single j0]
  · simp
  · intro j _ hj
    simp [Pi.single_eq_of_ne hj]
  · simp

theorem sum_single_mul {k : ℕ} (j0 : Fin k) (N : Fin k → ZMod 2) :
    ∑ t, (Pi.single j0 (1 : ZMod 2) : Fin k → ZMod 2) t * N t = N j0 := by
  rw [Finset.sum_eq_single j0]
  · simp
  · intro j _ hj
    simp [Pi.single_eq_of_ne hj]
  · simp

/-- **A non-point stabilizer state has a Pauli eigenvector relation with
    nonzero `X`-part.** -/
theorem exists_pauli_eigen_of_stabVecP {n k' : ℕ} (c : ℂ) (x0 : Fin n → ZMod 2)
    (W : Fin (k' + 1) → Fin n → ZMod 2) (Q : Fin (k' + 1) → Fin (k' + 1) → ZMod 2)
    (l : Fin (k' + 1) → ZMod (stabPeriod 2)) (hinj : Function.Injective (affinePtP x0 W)) :
    ∃ (a z : Fin n → ZMod 2) (θ : ℂ), a ≠ 0 ∧
      pauliVec a z (fun idx => c * stabVecP 2 n (k' + 1) x0 W Q l (digitsP 2 n idx))
        = θ • (fun idx => c * stabVecP 2 n (k' + 1) x0 W Q l (digitsP 2 n idx)) := by
  have hshift : ∀ y, affinePtP x0 W (y + Pi.single 0 1) = affinePtP x0 W y + W 0 :=
    affinePtP_add_single x0 W 0
  have ha : W 0 ≠ 0 := by
    intro ha0
    have h := hinj (show affinePtP x0 W (0 + Pi.single 0 1) = affinePtP x0 W 0 by
      rw [hshift, ha0, add_zero])
    have := congrFun h 0
    simp at this
  have haa : W 0 + W 0 = 0 := funext fun i => zmod2_add_self (W 0 i)
  obtain ⟨C, N, hphase⟩ := zeta_pow_quadPhaseP_add_single Q l 0
  obtain ⟨z, hz⟩ := exists_dual_vector x0 W hinj N
  refine ⟨W 0, z, (-1) ^ (∑ i, z i * x0 i + N 0).val * zeta 2 ^ C, ha, ?_⟩
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [pauliVec_apply, Pi.smul_apply, smul_eq_mul]
  simp only [Equiv.apply_symm_apply]
  by_cases hx : ∃ y, x = affinePtP x0 W y
  · obtain ⟨y, rfl⟩ := hx
    rw [← hshift y, stabVecP_apply_affinePtP _ _ _ _ hinj, stabVecP_apply_affinePtP _ _ _ _ hinj,
      hphase y, neg_one_pow_zdot_eq_val, sum_mul_affinePtP, hz]
    simp only [Pi.add_apply, add_mul, Finset.sum_add_distrib, sum_single_mul]
    rw [neg_one_pow_val_add, neg_one_pow_val_add, neg_one_pow_val_add]
    have hLL : ((-1 : ℂ) ^ (∑ t, y t * N t).val) * (-1) ^ (∑ t, y t * N t).val = 1 := by
      rw [← mul_pow]
      simp
    linear_combination (c * zeta 2 ^ quadPhaseP Q l y * zeta 2 ^ C
      * (-1) ^ (∑ i, z i * x0 i).val * (-1) ^ (N 0).val) * hLL
  · have h1 : stabVecP 2 n (k' + 1) x0 W Q l x = 0 := by
      by_contra h
      exact hx (stabVecP_ne_zero_imp h)
    have h2 : stabVecP 2 n (k' + 1) x0 W Q l (x + W 0) = 0 := by
      by_contra h
      obtain ⟨y, hy⟩ := stabVecP_ne_zero_imp h
      apply hx
      refine ⟨y + Pi.single 0 1, ?_⟩
      rw [hshift, ← hy, add_assoc, haa, add_zero]
    rw [h1, h2]
    ring

/-! ### Point masses, or a killing projector -/

/-- A stabilizer state is a point mass, or it has a Pauli eigenvector
    relation with nonzero `X`-part. -/
theorem IsStabP.point_or_eigen {n : ℕ} {s : Fin (2 ^ n) → ℂ} (hs : IsStabP 2 s) :
    (∃ (idx : Fin (2 ^ n)) (c : ℂ), s = fun j => if j = idx then c else 0) ∨
    ∃ (a z : Fin n → ZMod 2) (θ : ℂ), a ≠ 0 ∧ StabRank.pauliVec a z s = θ • s := by
  obtain ⟨c, k, x0, W, Q, l, hc, hinj, rfl⟩ := hs
  cases k with
  | zero =>
    left
    refine ⟨(digitsP 2 n).symm x0, c, ?_⟩
    have hW : W = fun j => Fin.elim0 j := funext fun j => j.elim0
    have hQ : Q = fun i _ => Fin.elim0 i := funext fun i => i.elim0
    have hl : l = fun i => Fin.elim0 i := funext fun i => i.elim0
    subst hW hQ hl
    funext j
    rw [stabVecP_zero]
    by_cases hj : j = (digitsP 2 n).symm x0
    · subst hj
      simp
    · rw [if_neg hj, if_neg, mul_zero]
      intro h
      apply hj
      rw [← h]
      simp
  | succ k' =>
    right
    exact exists_pauli_eigen_of_stabVecP c x0 W Q l hinj

/-- **A killing projector.** Every stabilizer state that is not a point mass
    is annihilated by a Hermitian Pauli projector with nonzero `X`-part. -/
theorem IsStabP.exists_killing_proj {n : ℕ} {s : Fin (2 ^ n) → ℂ} (hs : IsStabP 2 s)
    (hnp : ¬ ∃ (idx : Fin (2 ^ n)) (c : ℂ), s = fun j => if j = idx then c else 0) :
    ∃ (a z : Fin n → ZMod 2) (μ : ℂ), a ≠ 0 ∧ IsHermPauli a z μ ∧ StabRank.pauliProj a z μ s = 0 := by
  rcases hs.point_or_eigen with h | ⟨a, z, θ, ha, hθ⟩
  · exact absurd h hnp
  have hs0 : s ≠ 0 := hs.ne_zero
  have hθ0 : θ ≠ 0 := by
    rintro rfl
    rw [zero_smul] at hθ
    have h1 := pauliVec_pauliVec a z s
    rw [hθ, pauliVec_zero] at h1
    exact hs0 ((smul_eq_zero.mp h1.symm).resolve_left (pow_ne_zero _ (by norm_num)))
  have hθ2 : θ ^ 2 = (-1) ^ zdot z a := by
    have h1 := pauliVec_pauliVec a z s
    rw [hθ, pauliVec_smul, hθ, smul_smul] at h1
    have h2 : (θ * θ - (-1) ^ zdot z a) • s = 0 := by
      rw [sub_smul, h1, sub_self]
    rcases smul_eq_zero.mp h2 with h | h
    · linear_combination h
    · exact absurd h hs0
  refine ⟨a, z, -θ⁻¹, ha, ?_, ?_⟩
  · unfold IsHermPauli
    rw [neg_sq, inv_pow, hθ2]
    exact inv_mul_cancel₀ (pow_ne_zero _ (by norm_num))
  · rw [pauliProj_eq_zero_iff, hθ, smul_smul, neg_mul, inv_mul_cancel₀ hθ0, neg_one_smul]

end StabRank
