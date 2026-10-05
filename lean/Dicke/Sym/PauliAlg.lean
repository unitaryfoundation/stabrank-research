/-
The algebra of the Pauli operators `X^a Z^z` of `Dicke.W.Pauli` (first module
of the symmetry layer `Dicke/Sym/`, for Lemma `lem:symmetry` of the paper):
the composition law

  X^a Z^z X^a' Z^z' = (-1)^⟨z, a'⟩ X^(a + a') Z^(z + z')        (pauliVec_comp),

the commutation sign

  X^a Z^z X^a' Z^z' = (-1)^(⟨z, a'⟩ + ⟨z', a⟩) X^a' Z^z' X^a Z^z   (pauliVec_comm),

the predicate `PauliAnticomm` (the sign is `-1`), and two consequences for
eigenvectors: two Pauli operators with a common nonzero eigenvector commute
(`neg_one_pow_eq_one_of_eigen`), and a Hermitian `μ X^a Z^z` with a nonzero
eigenvector has eigenvalue `±1` on it (`herm_eigen_pm`), with the killing
projector `(1 - θ⁻¹ X^a Z^z)/2` of an eigenvector relation `X^a Z^z s = θ s`
(`killing_of_eigen`, the scalar step of `IsStabP.exists_killing_proj`).
-/
import Dicke.W.Pauli

namespace StabRank

open Stabilizer

/-! ### `zdot` -/

theorem zdot_zero_right {n : ℕ} (z : Fin n → ZMod 2) : zdot z 0 = 0 := by
  simp [zdot]

theorem zdot_zero_left {n : ℕ} (x : Fin n → ZMod 2) : zdot 0 x = 0 := by
  simp [zdot]

/-- `(-1)^⟨z + z', x⟩ = (-1)^⟨z, x⟩ (-1)^⟨z', x⟩`. -/
theorem neg_one_pow_zdot_add_left {n : ℕ} (z z' x : Fin n → ZMod 2) :
    ((-1 : ℂ) ^ zdot (z + z') x) = (-1) ^ zdot z x * (-1) ^ zdot z' x := by
  rw [zdot_comm, neg_one_pow_zdot_add, zdot_comm x z, zdot_comm x z']

theorem neg_one_pow_zdot_sq {n : ℕ} (z x : Fin n → ZMod 2) :
    ((-1 : ℂ) ^ zdot z x) * (-1) ^ zdot z x = 1 := by
  rw [← mul_pow]
  simp

/-! ### Composition and commutation -/

/-- `X^a Z^z X^a' Z^z' = (-1)^⟨z, a'⟩ X^(a + a') Z^(z + z')`. -/
theorem pauliVec_comp {n : ℕ} (a z a' z' : Fin n → ZMod 2) (v : Fin (2 ^ n) → ℂ) :
    pauliVec a z (pauliVec a' z' v)
      = ((-1 : ℂ) ^ zdot z a') • pauliVec (a + a') (z + z') v := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [pauliVec_apply, pauliVec_apply, Pi.smul_apply, smul_eq_mul, pauliVec_apply]
  simp only [← add_assoc]
  have hsq := neg_one_pow_zdot_sq z a'
  rw [neg_one_pow_zdot_add_left, neg_one_pow_zdot_add z (x + a) a']
  linear_combination (-((-1 : ℂ) ^ zdot z (x + a) * (-1) ^ zdot z' (x + a + a')
    * v ((digitsP 2 n).symm (x + a + a')))) * hsq

/-- `X^a Z^z X^a' Z^z' = (-1)^(⟨z, a'⟩ + ⟨z', a⟩) X^a' Z^z' X^a Z^z`. -/
theorem pauliVec_comm {n : ℕ} (a z a' z' : Fin n → ZMod 2) (v : Fin (2 ^ n) → ℂ) :
    pauliVec a z (pauliVec a' z' v)
      = ((-1 : ℂ) ^ (zdot z a' + zdot z' a)) • pauliVec a' z' (pauliVec a z v) := by
  rw [pauliVec_comp, pauliVec_comp, add_comm a' a, add_comm z' z, smul_smul, pow_add,
    mul_assoc, neg_one_pow_zdot_sq, mul_one]

/-- `X^a Z^z` and `X^a' Z^z'` anticommute. -/
def PauliAnticomm {n : ℕ} (a z a' z' : Fin n → ZMod 2) : Prop :=
  ((-1 : ℂ) ^ (zdot z a' + zdot z' a)) = -1

theorem PauliAnticomm.symm {n : ℕ} {a z a' z' : Fin n → ZMod 2} (h : PauliAnticomm a z a' z') :
    PauliAnticomm a' z' a z := by
  unfold PauliAnticomm at *
  rw [add_comm]
  exact h

/-- Anticommuting operators: `X^a Z^z X^a' Z^z' v = -X^a' Z^z' X^a Z^z v`. -/
theorem pauliVec_pauliVec_of_anticomm {n : ℕ} {a z a' z' : Fin n → ZMod 2}
    (h : PauliAnticomm a z a' z') (v : Fin (2 ^ n) → ℂ) :
    pauliVec a z (pauliVec a' z' v) = -pauliVec a' z' (pauliVec a z v) := by
  rw [pauliVec_comm, h, neg_one_smul]

/-! ### Eigenvectors -/

/-- The eigenvalue of `X^a Z^z` on a nonzero eigenvector is nonzero. -/
theorem eigen_ne_zero {n : ℕ} {a z : Fin n → ZMod 2} {s : Fin (2 ^ n) → ℂ} (hs : s ≠ 0)
    {θ : ℂ} (h : pauliVec a z s = θ • s) : θ ≠ 0 := by
  rintro rfl
  rw [zero_smul] at h
  have h1 := pauliVec_pauliVec a z s
  rw [h, pauliVec_zero] at h1
  exact hs ((smul_eq_zero.mp h1.symm).resolve_left (pow_ne_zero _ (by norm_num)))

/-- `θ² = (-1)^⟨a, z⟩` for an eigenvalue `θ` of `X^a Z^z` on a nonzero vector. -/
theorem eigen_sq {n : ℕ} {a z : Fin n → ZMod 2} {s : Fin (2 ^ n) → ℂ} (hs : s ≠ 0)
    {θ : ℂ} (h : pauliVec a z s = θ • s) : θ ^ 2 = (-1) ^ zdot z a := by
  have h1 := pauliVec_pauliVec a z s
  rw [h, pauliVec_smul, h, smul_smul] at h1
  have h2 : (θ * θ - (-1) ^ zdot z a) • s = 0 := by
    rw [sub_smul, h1, sub_self]
  rcases smul_eq_zero.mp h2 with h3 | h3
  · linear_combination h3
  · exact absurd h3 hs

/-- **Two Pauli operators with a common nonzero eigenvector commute.** -/
theorem neg_one_pow_eq_one_of_eigen {n : ℕ} {a z a' z' : Fin n → ZMod 2}
    {s : Fin (2 ^ n) → ℂ} (hs : s ≠ 0) {θ θ' : ℂ} (h : pauliVec a z s = θ • s)
    (h' : pauliVec a' z' s = θ' • s) :
    ((-1 : ℂ) ^ (zdot z a' + zdot z' a)) = 1 := by
  have hθ := eigen_ne_zero hs h
  have hθ' := eigen_ne_zero hs h'
  obtain ⟨idx, hidx⟩ := Function.ne_iff.mp hs
  have h1 := congrFun (pauliVec_comm a z a' z' s) idx
  rw [h', pauliVec_smul, h, pauliVec_smul, h'] at h1
  simp only [Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at h1 hidx
  have h4 : θ * θ' * s idx * (1 - (-1 : ℂ) ^ (zdot z a' + zdot z' a)) = 0 := by
    linear_combination h1
  rcases mul_eq_zero.mp h4 with h5 | h5
  · exact absurd h5 (mul_ne_zero (mul_ne_zero hθ hθ') hidx)
  · linear_combination -h5

/-- Two Pauli operators with a common nonzero eigenvector do not anticommute. -/
theorem not_anticomm_of_eigen {n : ℕ} {a z a' z' : Fin n → ZMod 2}
    {s : Fin (2 ^ n) → ℂ} (hs : s ≠ 0) {θ θ' : ℂ} (h : pauliVec a z s = θ • s)
    (h' : pauliVec a' z' s = θ' • s) : ¬ PauliAnticomm a z a' z' := by
  intro hanti
  have h1 := neg_one_pow_eq_one_of_eigen hs h h'
  unfold PauliAnticomm at hanti
  rw [hanti] at h1
  norm_num at h1

/-- **A Hermitian Pauli has eigenvalue `±1`** on any nonzero eigenvector:
    `μ X^a Z^z s = ±s`. -/
theorem herm_eigen_pm {n : ℕ} {a z : Fin n → ZMod 2} {μ : ℂ} (hμ : IsHermPauli a z μ)
    {s : Fin (2 ^ n) → ℂ} (hs : s ≠ 0) {θ : ℂ} (h : pauliVec a z s = θ • s) :
    μ • pauliVec a z s = s ∨ μ • pauliVec a z s = -s := by
  have hθ2 := eigen_sq hs h
  have h1 : (μ * θ) * (μ * θ) = 1 := by
    unfold IsHermPauli at hμ
    linear_combination hμ + μ ^ 2 * hθ2
  rcases mul_self_eq_one_iff.mp h1 with h2 | h2
  · left
    rw [h, smul_smul, h2, one_smul]
  · right
    rw [h, smul_smul, h2, neg_one_smul]

/-- An eigenvector relation `X^a Z^z s = θ s` of a nonzero `s` gives the
    Hermitian killing projector with `μ = -θ⁻¹`. -/
theorem killing_of_eigen {n : ℕ} {a z : Fin n → ZMod 2} {s : Fin (2 ^ n) → ℂ} (hs : s ≠ 0)
    {θ : ℂ} (h : pauliVec a z s = θ • s) :
    IsHermPauli a z (-θ⁻¹) ∧ pauliProj a z (-θ⁻¹) s = 0 := by
  have hθ0 := eigen_ne_zero hs h
  have hθ2 := eigen_sq hs h
  constructor
  · unfold IsHermPauli
    rw [neg_sq, inv_pow, hθ2]
    exact inv_mul_cancel₀ (pow_ne_zero _ (by norm_num))
  · rw [pauliProj_eq_zero_iff, h, smul_smul, neg_mul, inv_mul_cancel₀ hθ0, neg_one_smul]

/-- A killing projector read as an eigenvector relation. -/
theorem eigen_of_kill {n : ℕ} {a z : Fin n → ZMod 2} {μ : ℂ} (hμ : IsHermPauli a z μ)
    {s : Fin (2 ^ n) → ℂ} (hkill : pauliProj a z μ s = 0) :
    pauliVec a z s = (-μ⁻¹) • s := by
  have hμ0 : μ ≠ 0 := by
    rintro rfl
    unfold IsHermPauli at hμ
    norm_num at hμ
  rw [pauliProj_eq_zero_iff] at hkill
  calc pauliVec a z s = μ⁻¹ • (μ • pauliVec a z s) := by
        rw [smul_smul, inv_mul_cancel₀ hμ0, one_smul]
    _ = (-μ⁻¹) • s := by rw [hkill, smul_neg, neg_smul]

/-- The eigenvector relation of a `±1`-eigenvector of a Hermitian Pauli. -/
theorem eigen_of_pm {n : ℕ} {a z : Fin n → ZMod 2} {μ : ℂ} (hμ : IsHermPauli a z μ)
    {s : Fin (2 ^ n) → ℂ} (h : μ • pauliVec a z s = s ∨ μ • pauliVec a z s = -s) :
    ∃ θ : ℂ, pauliVec a z s = θ • s := by
  have hμ0 : μ ≠ 0 := by
    rintro rfl
    unfold IsHermPauli at hμ
    norm_num at hμ
  have hinv : pauliVec a z s = μ⁻¹ • (μ • pauliVec a z s) := by
    rw [smul_smul, inv_mul_cancel₀ hμ0, one_smul]
  rcases h with h | h
  · exact ⟨μ⁻¹, by rw [hinv, h]⟩
  · exact ⟨-μ⁻¹, by rw [hinv, h, smul_neg, neg_smul]⟩

end StabRank
