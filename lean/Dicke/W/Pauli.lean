/-
Pauli operators `X^a Z^z` and the projectors `(1 + μ X^a Z^z)/2` on qubit
vectors, against the library's `IsStabP 2` (plan P1 of `PLAN.md`).

In the function form of the paper (Appendix A, after (eq:pauli)),

  (X^a Z^z ψ)(x) = (-1)^⟨z, x + a⟩ ψ(x + a),

which on digit strings is the pullback along the translation `x ↦ x + a`
(`permVec`) of the diagonal phase `i^(2⟨z, x⟩)` (`phaseVec`); both preserve
`IsStabP 2` (`IsStabP.permVec_translate`, `IsStabP.phaseVec`), so
`X^a Z^z` maps stabilizer states to stabilizer states (`IsStabP.pauliVec`).
The square is `(-1)^⟨a, z⟩` (`pauliVec_pauliVec`), so `(1 + μ X^a Z^z)/2`
is the projector of the paper exactly when `μ^2 (-1)^⟨a, z⟩ = 1`
(`IsHermPauli`), and it annihilates `ψ` exactly when `μ X^a Z^z ψ = -ψ`
(`pauliProj_eq_zero_iff`).

The rank bounds are stated with the stabilizer-preservation of the
projector as a hypothesis (`stabRankP_pauliProj_le_of`,
`stabRank_le_of_linearMap_kill`), so that they are usable now and are
instantiated once `IsStabP.pauliProj` (plan P3) is proved.
-/
import Dicke.WireOps

namespace StabRank

open Stabilizer

/-! ### The inner product over `F_2`, read in `ℕ` -/

/-- `⟨z, x⟩ = Σ_i z_i x_i` with the bits read as `0/1` integers. -/
def zdot {n : ℕ} (z x : Fin n → ZMod 2) : ℕ := ∑ i, (z i).val * (x i).val

theorem zmod2_val_two : (2 : ZMod 2).val = 0 := by decide

theorem neg_one_pow_val_add (u v : ZMod 2) :
    ((-1 : ℂ) ^ (u + v).val) = (-1) ^ u.val * (-1) ^ v.val := by
  rcases zmod2_cases u with rfl | rfl <;> rcases zmod2_cases v with rfl | rfl <;>
    norm_num [ZMod.val_add, zmod2_val_zero, zmod2_val_one, zmod2_val_two]

theorem neg_one_pow_mul_val_add (c u v : ZMod 2) :
    ((-1 : ℂ) ^ (c.val * (u + v).val)) = (-1) ^ (c.val * u.val) * (-1) ^ (c.val * v.val) := by
  rcases zmod2_cases c with rfl | rfl <;> rcases zmod2_cases u with rfl | rfl <;>
    rcases zmod2_cases v with rfl | rfl <;>
    norm_num [ZMod.val_add, zmod2_val_zero, zmod2_val_one, zmod2_val_two]

/-- `(-1)^⟨z, x + y⟩ = (-1)^⟨z, x⟩ (-1)^⟨z, y⟩`. -/
theorem neg_one_pow_zdot_add {n : ℕ} (z x y : Fin n → ZMod 2) :
    ((-1 : ℂ) ^ zdot z (x + y)) = (-1) ^ zdot z x * (-1) ^ zdot z y := by
  unfold zdot
  rw [← Finset.prod_pow_eq_pow_sum, ← Finset.prod_pow_eq_pow_sum, ← Finset.prod_pow_eq_pow_sum,
    ← Finset.prod_mul_distrib]
  refine Finset.prod_congr rfl fun i _ => ?_
  exact neg_one_pow_mul_val_add (z i) (x i) (y i)

theorem zdot_comm {n : ℕ} (z x : Fin n → ZMod 2) : zdot z x = zdot x z := by
  unfold zdot
  exact Finset.sum_congr rfl fun i _ => mul_comm _ _

/-! ### The phase `(-1)^⟨z, x⟩` is a stabilizer phase -/

/-- `Z^z` is the diagonal phase `i^(2⟨z, x⟩)`, a sum of `S^(2 z_i)` exponents. -/
theorem isQuadPhase_zPauli {n : ℕ} (z : Fin n → ZMod 2) :
    IsQuadPhase 2 (fun x => 2 * zdot z x) := by
  intro k x0 W
  have h : ∀ y : Fin k → ZMod 2,
      (((2 * zdot z (affinePtP x0 W y) : ℕ)) : ZMod (stabPeriod 2))
        = ∑ i, ((2 * (z i).val : ℕ) : ZMod (stabPeriod 2))
            * liftD 2 (affineP (x0 i) (fun t => W t i) y) := by
    intro y
    unfold zdot
    rw [Finset.mul_sum, Nat.cast_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [affinePtP_apply_eq_affineP]
    push_cast
    unfold liftD
    ring
  have hsum : IsPhaseExp 2 (fun y : Fin k → ZMod 2 =>
      ∑ i, ((2 * (z i).val : ℕ) : ZMod (stabPeriod 2))
        * liftD 2 (affineP (x0 i) (fun t => W t i) y)) :=
    IsPhaseExp.sum _ _ fun i _ =>
      IsPhaseExp.mul_liftD_affine (p := 2) (k := k) _ (x0 i) (fun t => W t i)
  obtain ⟨C, Q', l', hQ⟩ := hsum
  exact ⟨C, Q', l', fun y => by rw [← hQ y]; exact h y⟩

/-! ### `X^a Z^z` -/

/-- `(X^a Z^z v)(x) = (-1)^⟨z, x + a⟩ v(x + a)`, as the pullback along
    `x ↦ x + a` of the phase `i^(2⟨z, x⟩)`. -/
noncomputable def pauliVec {n : ℕ} (a z : Fin n → ZMod 2) (v : Fin (2 ^ n) → ℂ) :
    Fin (2 ^ n) → ℂ :=
  permVec 2 (fun x => x + a) (phaseVec 2 (fun x => 2 * zdot z x) v)

/-- `X^a Z^z` as a linear map. -/
noncomputable def pauliLin {n : ℕ} (a z : Fin n → ZMod 2) :
    (Fin (2 ^ n) → ℂ) →ₗ[ℂ] (Fin (2 ^ n) → ℂ) :=
  (permLin 2 (fun x => x + a)).comp (phaseLin 2 (fun x => 2 * zdot z x))

theorem pauliLin_apply {n : ℕ} (a z : Fin n → ZMod 2) (v : Fin (2 ^ n) → ℂ) :
    pauliLin a z v = pauliVec a z v := rfl

theorem pauliVec_apply {n : ℕ} (a z : Fin n → ZMod 2) (v : Fin (2 ^ n) → ℂ)
    (x : Fin n → ZMod 2) :
    pauliVec a z v ((digitsP 2 n).symm x)
      = (-1) ^ zdot z (x + a) * v ((digitsP 2 n).symm (x + a)) := by
  unfold pauliVec
  rw [permVec_apply, phaseVec_apply, pow_mul, zeta_two_sq]

theorem pauliVec_add {n : ℕ} (a z : Fin n → ZMod 2) (u v : Fin (2 ^ n) → ℂ) :
    pauliVec a z (u + v) = pauliVec a z u + pauliVec a z v :=
  (pauliLin a z).map_add u v

theorem pauliVec_smul {n : ℕ} (a z : Fin n → ZMod 2) (c : ℂ) (v : Fin (2 ^ n) → ℂ) :
    pauliVec a z (c • v) = c • pauliVec a z v :=
  (pauliLin a z).map_smul c v

theorem pauliVec_zero {n : ℕ} (a z : Fin n → ZMod 2) : pauliVec a z (0 : Fin (2 ^ n) → ℂ) = 0 :=
  (pauliLin a z).map_zero

/-- **`X^a Z^z` maps stabilizer states to stabilizer states.** -/
theorem IsStabP.pauliVec {n : ℕ} (a z : Fin n → ZMod 2) {v : Fin (2 ^ n) → ℂ}
    (hv : IsStabP 2 v) : IsStabP 2 (pauliVec a z v) :=
  (hv.phaseVec (isQuadPhase_zPauli z)).permVec_translate a

theorem stabRankP_pauliVec_le {n : ℕ} (a z : Fin n → ZMod 2) (ψ : Fin (2 ^ n) → ℂ) :
    stabRankP 2 (pauliVec a z ψ) ≤ stabRankP 2 ψ :=
  stabRankP_le_of_map (pauliLin a z) (fun _ hσ => Or.inr (hσ.pauliVec a z)) ψ

/-- `(X^a Z^z)^2 = (-1)^⟨a, z⟩`. -/
theorem pauliVec_pauliVec {n : ℕ} (a z : Fin n → ZMod 2) (v : Fin (2 ^ n) → ℂ) :
    pauliVec a z (pauliVec a z v) = ((-1 : ℂ) ^ zdot z a) • v := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [pauliVec_apply, pauliVec_apply, Pi.smul_apply, smul_eq_mul]
  have hx : x + a + a = x := by
    funext i
    simp only [Pi.add_apply]
    rw [add_assoc, zmod2_add_self, add_zero]
  rw [hx, neg_one_pow_zdot_add z x a]
  have h1 : ((-1 : ℂ) ^ zdot z x) * (-1) ^ zdot z x = 1 := by
    rw [← mul_pow]
    simp
  linear_combination ((-1 : ℂ) ^ zdot z a * v ((digitsP 2 n).symm x)) * h1

/-- `X^a Z^z` is invertible, with inverse `(-1)^⟨a, z⟩ X^a Z^z`; so the rank
    is preserved. -/
theorem stabRankP_pauliVec_eq {n : ℕ} (a z : Fin n → ZMod 2) (ψ : Fin (2 ^ n) → ℂ) :
    stabRankP 2 (pauliVec a z ψ) = stabRankP 2 ψ := by
  refine le_antisymm (stabRankP_pauliVec_le a z ψ) ?_
  have h := stabRankP_pauliVec_le a z (pauliVec a z ψ)
  rw [pauliVec_pauliVec, stabRankP_smul _ (pow_ne_zero _ (by norm_num : (-1 : ℂ) ≠ 0))] at h
  exact h

/-! ### The projector `(1 + μ X^a Z^z)/2` -/

/-- `μ X^a Z^z` squares to the identity: the Hermitian condition. -/
def IsHermPauli {n : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ) : Prop :=
  μ ^ 2 * (-1) ^ zdot z a = 1

/-- `Π = (1 + μ X^a Z^z)/2`. -/
noncomputable def pauliProj {n : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ) (v : Fin (2 ^ n) → ℂ) :
    Fin (2 ^ n) → ℂ :=
  (1 / 2 : ℂ) • (v + μ • pauliVec a z v)

/-- The projector as a linear map. -/
noncomputable def pauliProjLin {n : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ) :
    (Fin (2 ^ n) → ℂ) →ₗ[ℂ] (Fin (2 ^ n) → ℂ) :=
  (1 / 2 : ℂ) • (LinearMap.id + μ • pauliLin a z)

theorem pauliProjLin_apply {n : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ) (v : Fin (2 ^ n) → ℂ) :
    pauliProjLin a z μ v = pauliProj a z μ v := rfl

theorem pauliProj_apply {n : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ) (v : Fin (2 ^ n) → ℂ)
    (x : Fin n → ZMod 2) :
    pauliProj a z μ v ((digitsP 2 n).symm x)
      = (1 / 2 : ℂ) * (v ((digitsP 2 n).symm x)
          + μ * ((-1) ^ zdot z (x + a) * v ((digitsP 2 n).symm (x + a)))) := by
  simp only [pauliProj, Pi.smul_apply, Pi.add_apply, smul_eq_mul, pauliVec_apply]

theorem pauliProj_add {n : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ) (u v : Fin (2 ^ n) → ℂ) :
    pauliProj a z μ (u + v) = pauliProj a z μ u + pauliProj a z μ v :=
  (pauliProjLin a z μ).map_add u v

theorem pauliProj_smul {n : ℕ} (a z : Fin n → ZMod 2) (μ c : ℂ) (v : Fin (2 ^ n) → ℂ) :
    pauliProj a z μ (c • v) = c • pauliProj a z μ v :=
  (pauliProjLin a z μ).map_smul c v

/-- `Π v = 0` exactly when `μ X^a Z^z v = -v`. -/
theorem pauliProj_eq_zero_iff {n : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ) (v : Fin (2 ^ n) → ℂ) :
    pauliProj a z μ v = 0 ↔ μ • pauliVec a z v = -v := by
  unfold pauliProj
  rw [smul_eq_zero, or_iff_right (by norm_num), add_eq_zero_iff_eq_neg']

/-- `Π v = v` exactly when `μ X^a Z^z v = v`. -/
theorem pauliProj_eq_self_iff {n : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ) (v : Fin (2 ^ n) → ℂ) :
    pauliProj a z μ v = v ↔ μ • pauliVec a z v = v := by
  unfold pauliProj
  constructor
  · intro h
    have h2 := congrArg (fun w => (2 : ℂ) • w) h
    simp only [smul_smul] at h2
    rw [show (2 : ℂ) * (1 / 2) = 1 by norm_num, one_smul] at h2
    have := congrArg (fun w => w - v) h2
    simp only [add_sub_cancel_left] at this
    rw [this, two_smul]
    simp
  · intro h
    rw [h, ← two_smul ℂ v, smul_smul]
    norm_num

/-- The projector is idempotent under the Hermitian condition. -/
theorem pauliProj_pauliProj {n : ℕ} (a z : Fin n → ZMod 2) {μ : ℂ} (hμ : IsHermPauli a z μ)
    (v : Fin (2 ^ n) → ℂ) : pauliProj a z μ (pauliProj a z μ v) = pauliProj a z μ v := by
  unfold pauliProj
  rw [pauliVec_smul, pauliVec_add, pauliVec_smul, pauliVec_pauliVec]
  unfold IsHermPauli at hμ
  funext idx
  simp only [Pi.smul_apply, Pi.add_apply, smul_eq_mul]
  linear_combination (1 / 4 : ℂ) * v idx * hμ

/-! ### Rank bounds, conditional on the projector lemma -/

/-- `χ(Π ψ) ≤ χ(ψ)` once `Π` is known to map stabilizer states to
    stabilizer states or zero (plan P3). -/
theorem stabRankP_pauliProj_le_of {n : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ)
    (hP : ∀ σ : Fin (2 ^ n) → ℂ, IsStabP 2 σ →
      pauliProj a z μ σ = 0 ∨ IsStabP 2 (pauliProj a z μ σ))
    (ψ : Fin (2 ^ n) → ℂ) : stabRankP 2 (pauliProj a z μ ψ) ≤ stabRankP 2 ψ :=
  stabRankP_le_of_map (pauliProjLin a z μ) hP ψ

/-- **One term killed.** If a linear map `L` sends every `P`-vector to zero
    or a `P'`-vector, and annihilates one term `σ₀` of a decomposition `S`
    of `ψ`, then `L ψ` has a decomposition with fewer than `|S|` terms. -/
theorem stabRank_le_of_linearMap_kill {ι κ : Type*} (P : (ι → ℂ) → Prop) (P' : (κ → ℂ) → Prop)
    (L : (ι → ℂ) →ₗ[ℂ] (κ → ℂ)) (ψ : ι → ℂ) (S : Finset (ι → ℂ))
    (hS : ∀ σ ∈ S, P σ) (hspan : ψ ∈ Submodule.span ℂ (S : Set (ι → ℂ)))
    (hL : ∀ σ, P σ → L σ = 0 ∨ P' (L σ)) {σ₀ : ι → ℂ} (hσ₀ : σ₀ ∈ S) (hkill : L σ₀ = 0) :
    Stabilizer.stabRank P' (L ψ) + 1 ≤ S.card := by
  classical
  have h0 : (0 : κ → ℂ) ∈ S.image fun σ => L σ := by
    rw [Finset.mem_image]
    exact ⟨σ₀, hσ₀, hkill⟩
  have hcard : ((S.image fun σ => L σ).erase 0).card + 1 ≤ S.card := by
    rw [Finset.card_erase_of_mem h0]
    have h1 : 1 ≤ (S.image fun σ => L σ).card := Finset.card_pos.mpr ⟨0, h0⟩
    have h2 := Finset.card_image_le (s := S) (f := fun σ => L σ)
    omega
  refine le_trans (Nat.add_le_add_right ?_ 1) hcard
  refine Stabilizer.stabRank_le_of_decomp (S := (S.image fun σ => L σ).erase 0) ?_ ?_
  · intro τ hτ
    rw [Finset.mem_erase, Finset.mem_image] at hτ
    obtain ⟨hne, σ, hσ, rfl⟩ := hτ
    rcases hL σ (hS σ hσ) with h | h
    · exact absurd h hne
    · exact h
  · have h1 : L ψ ∈ Submodule.span ℂ ((fun σ => L σ) '' (S : Set _)) :=
      Submodule.apply_mem_span_image_of_mem_span L hspan
    have h2 : (fun σ => L σ) '' (S : Set _)
        ⊆ insert (0 : κ → ℂ) (((S.image fun σ => L σ).erase 0 : Finset _) : Set _) := by
      rintro τ ⟨σ, hσ, rfl⟩
      by_cases h0' : L σ = 0
      · exact Or.inl h0'
      · right
        rw [Finset.mem_coe, Finset.mem_erase, Finset.mem_image]
        exact ⟨h0', σ, hσ, rfl⟩
    have h3 := Submodule.span_mono h2 h1
    rwa [Submodule.span_insert_zero] at h3

/-- The instance for `IsStabP 2` and a Pauli projector: a decomposition
    `S` of `ψ` with a term killed by `Π` gives `χ(Π ψ) + 1 ≤ |S|`. -/
theorem stabRankP_pauliProj_add_one_le_of {n : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ)
    (hP : ∀ σ : Fin (2 ^ n) → ℂ, IsStabP 2 σ →
      pauliProj a z μ σ = 0 ∨ IsStabP 2 (pauliProj a z μ σ))
    (ψ : Fin (2 ^ n) → ℂ) (S : Finset (Fin (2 ^ n) → ℂ)) (hS : ∀ σ ∈ S, IsStabP 2 σ)
    (hspan : ψ ∈ Submodule.span ℂ (S : Set (Fin (2 ^ n) → ℂ))) {σ₀ : Fin (2 ^ n) → ℂ}
    (hσ₀ : σ₀ ∈ S) (hkill : pauliProj a z μ σ₀ = 0) :
    stabRankP 2 (pauliProj a z μ ψ) + 1 ≤ S.card :=
  stabRank_le_of_linearMap_kill (IsStabP 2) (IsStabP 2) (pauliProjLin a z μ) ψ S hS hspan hP
    hσ₀ hkill

end StabRank
