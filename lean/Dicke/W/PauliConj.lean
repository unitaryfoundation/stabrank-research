/-
Conjugation of `X^a Z^z` and of the projector `(1 + μ X^a Z^z)/2` by the
pullbacks along linear bijections of the digit strings: wire permutations
and `CNOT` (plan P2 of `PLAN.md`, first half; the diagonal gates `CZ` and
`S` are the second half).

For a linear bijection `e` of `(ZMod 2)^n` and a map `eT` on `Z`-parts with
`(-1)^⟨z, e x⟩ = (-1)^⟨eT z, x⟩` for all `x`,

  permVec e ∘ X^a Z^z = X^(e⁻¹ a) Z^(eT z) ∘ permVec e

(`permVec_pauliVec`), pointwise from the definitions, and the same for the
projectors with the same `μ` (`permVec_pauliProj`); the Hermitian
condition is carried along (`IsHermPauli.conj`). The instances are the wire
permutations `wireEquiv σ` with `eT z = z ∘ σ.symm` and `cnotEquiv c t`
with `eT z = z + z_t e_c`.

`pauliProj_stab_of_conj` is the transfer used by the reduction of plan P3:
if `Π_{a,z,μ} = G' ∘ Π_{a',z',μ'} ∘ G` with `G`, `G'` linear and preserving
`IsStabP 2`, then the stabilizer-or-zero property of `Π_{a',z',μ'}` gives
that of `Π_{a,z,μ}`.
-/
import Dicke.W.Pauli

namespace StabRank

open Stabilizer

/-! ### The generic conjugation by a linear bijection -/

/-- `eT` is a transpose of `e` for the parity form `(-1)^⟨·,·⟩`. -/
def IsParityTranspose {n : ℕ} (e : (Fin n → ZMod 2) ≃ₗ[ZMod 2] (Fin n → ZMod 2))
    (eT : (Fin n → ZMod 2) → (Fin n → ZMod 2)) : Prop :=
  ∀ z x, ((-1 : ℂ) ^ zdot z (e x)) = (-1) ^ zdot (eT z) x

theorem permVec_pauliVec {n : ℕ} (e : (Fin n → ZMod 2) ≃ₗ[ZMod 2] (Fin n → ZMod 2))
    {eT : (Fin n → ZMod 2) → (Fin n → ZMod 2)} (heT : IsParityTranspose e eT)
    (a z : Fin n → ZMod 2) (v : Fin (2 ^ n) → ℂ) :
    permVec 2 (fun x => e x) (pauliVec a z v)
      = pauliVec (e.symm a) (eT z) (permVec 2 (fun x => e x) v) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [permVec_apply, pauliVec_apply, pauliVec_apply, permVec_apply, ← heT z (x + e.symm a),
    e.map_add, LinearEquiv.apply_symm_apply]

theorem permVec_pauliProj {n : ℕ} (e : (Fin n → ZMod 2) ≃ₗ[ZMod 2] (Fin n → ZMod 2))
    {eT : (Fin n → ZMod 2) → (Fin n → ZMod 2)} (heT : IsParityTranspose e eT)
    (a z : Fin n → ZMod 2) (μ : ℂ) (v : Fin (2 ^ n) → ℂ) :
    permVec 2 (fun x => e x) (pauliProj a z μ v)
      = pauliProj (e.symm a) (eT z) μ (permVec 2 (fun x => e x) v) := by
  unfold pauliProj
  rw [← permLin_apply, map_smul, map_add, map_smul, permLin_apply, permLin_apply,
    permVec_pauliVec e heT]

/-- The Hermitian condition is invariant under conjugation. -/
theorem IsHermPauli.conj {n : ℕ} (e : (Fin n → ZMod 2) ≃ₗ[ZMod 2] (Fin n → ZMod 2))
    {eT : (Fin n → ZMod 2) → (Fin n → ZMod 2)} (heT : IsParityTranspose e eT)
    {a z : Fin n → ZMod 2} {μ : ℂ} (h : IsHermPauli a z μ) :
    IsHermPauli (e.symm a) (eT z) μ := by
  unfold IsHermPauli at h ⊢
  have := heT z (e.symm a)
  rw [LinearEquiv.apply_symm_apply] at this
  rw [← this]
  exact h

/-- `permVec e.symm` undoes `permVec e`. -/
theorem permVec_symm_permVec {n : ℕ} (e : (Fin n → ZMod 2) ≃ₗ[ZMod 2] (Fin n → ZMod 2))
    (v : Fin (2 ^ n) → ℂ) :
    permVec 2 (fun x => e.symm x) (permVec 2 (fun x => e x) v) = v := by
  rw [permVec_comp]
  have : ((fun x => e x) ∘ fun x => e.symm x) = id := by
    funext x
    simp
  rw [this, permVec_id]

/-- Conjugated form of the projector: `Π_{a,z,μ} = permVec e.symm ∘ Π_{a',z',μ} ∘ permVec e`. -/
theorem pauliProj_eq_conj {n : ℕ} (e : (Fin n → ZMod 2) ≃ₗ[ZMod 2] (Fin n → ZMod 2))
    {eT : (Fin n → ZMod 2) → (Fin n → ZMod 2)} (heT : IsParityTranspose e eT)
    (a z : Fin n → ZMod 2) (μ : ℂ) (v : Fin (2 ^ n) → ℂ) :
    pauliProj a z μ v
      = permVec 2 (fun x => e.symm x)
          (pauliProj (e.symm a) (eT z) μ (permVec 2 (fun x => e x) v)) := by
  rw [← permVec_pauliProj e heT, permVec_symm_permVec]

/-! ### Transfer of the stabilizer-or-zero property -/

/-- If `Π = G' ∘ Π' ∘ G` with `G`, `G'` linear and `IsStabP`-preserving, the
    stabilizer-or-zero property passes from `Π'` to `Π`. -/
theorem pauliProj_stab_of_conj {n m : ℕ} (a z : Fin n → ZMod 2) (μ : ℂ)
    (a' z' : Fin m → ZMod 2) (μ' : ℂ)
    (G : (Fin (2 ^ n) → ℂ) →ₗ[ℂ] (Fin (2 ^ m) → ℂ))
    (G' : (Fin (2 ^ m) → ℂ) →ₗ[ℂ] (Fin (2 ^ n) → ℂ))
    (hG : ∀ s, IsStabP 2 s → IsStabP 2 (G s)) (hG' : ∀ s, IsStabP 2 s → IsStabP 2 (G' s))
    (hconj : ∀ v, pauliProj a z μ v = G' (pauliProj a' z' μ' (G v)))
    (hP' : ∀ s : Fin (2 ^ m) → ℂ, IsStabP 2 s →
      pauliProj a' z' μ' s = 0 ∨ IsStabP 2 (pauliProj a' z' μ' s)) :
    ∀ s : Fin (2 ^ n) → ℂ, IsStabP 2 s → pauliProj a z μ s = 0 ∨ IsStabP 2 (pauliProj a z μ s) := by
  intro s hs
  rw [hconj]
  rcases hP' (G s) (hG s hs) with h | h
  · left
    rw [h, map_zero]
  · right
    exact hG' _ h

/-- The instance for a linear bijection of the strings. -/
theorem pauliProj_stab_of_permVec {n : ℕ} (e : (Fin n → ZMod 2) ≃ₗ[ZMod 2] (Fin n → ZMod 2))
    {eT : (Fin n → ZMod 2) → (Fin n → ZMod 2)} (heT : IsParityTranspose e eT)
    (a z : Fin n → ZMod 2) (μ : ℂ)
    (hP' : ∀ s : Fin (2 ^ n) → ℂ, IsStabP 2 s →
      pauliProj (e.symm a) (eT z) μ s = 0 ∨ IsStabP 2 (pauliProj (e.symm a) (eT z) μ s)) :
    ∀ s : Fin (2 ^ n) → ℂ, IsStabP 2 s → pauliProj a z μ s = 0 ∨ IsStabP 2 (pauliProj a z μ s) :=
  pauliProj_stab_of_conj a z μ (e.symm a) (eT z) μ (permLin 2 fun x => e x)
    (permLin 2 fun x => e.symm x) (fun _ hs => hs.permVec_linear e)
    (fun _ hs => hs.permVec_linear e.symm) (fun v => pauliProj_eq_conj e heT a z μ v) hP'

/-! ### Wire permutations -/

theorem zdot_comp_perm {n : ℕ} (σ : Equiv.Perm (Fin n)) (z x : Fin n → ZMod 2) :
    zdot z (x ∘ σ) = zdot (z ∘ σ.symm) x := by
  unfold zdot
  rw [← Equiv.sum_comp σ (fun i => ((z ∘ σ.symm) i).val * (x i).val)]
  simp only [Function.comp_apply, Equiv.symm_apply_apply]

theorem isParityTranspose_wireEquiv {n : ℕ} (σ : Equiv.Perm (Fin n)) :
    IsParityTranspose (wireEquiv 2 σ) (fun z => z ∘ σ.symm) := by
  intro z x
  rw [wireEquiv_apply_fun, zdot_comp_perm]

theorem wireEquiv_symm_apply {n : ℕ} (σ : Equiv.Perm (Fin n)) (a : Fin n → ZMod 2) :
    (wireEquiv 2 σ).symm a = a ∘ σ.symm := rfl

/-- Conjugating `X^a Z^z` by the wire permutation `σ` permutes both parts. -/
theorem permVec_wireEquiv_pauliVec {n : ℕ} (σ : Equiv.Perm (Fin n)) (a z : Fin n → ZMod 2)
    (v : Fin (2 ^ n) → ℂ) :
    permVec 2 (fun x => wireEquiv 2 σ x) (pauliVec a z v)
      = pauliVec (a ∘ σ.symm) (z ∘ σ.symm) (permVec 2 (fun x => wireEquiv 2 σ x) v) :=
  permVec_pauliVec (wireEquiv 2 σ) (isParityTranspose_wireEquiv σ) a z v

theorem permVec_wireEquiv_pauliProj {n : ℕ} (σ : Equiv.Perm (Fin n)) (a z : Fin n → ZMod 2)
    (μ : ℂ) (v : Fin (2 ^ n) → ℂ) :
    permVec 2 (fun x => wireEquiv 2 σ x) (pauliProj a z μ v)
      = pauliProj (a ∘ σ.symm) (z ∘ σ.symm) μ (permVec 2 (fun x => wireEquiv 2 σ x) v) :=
  permVec_pauliProj (wireEquiv 2 σ) (isParityTranspose_wireEquiv σ) a z μ v

/-- The swap `(i, last)` of `WireOps`, which is its own inverse. -/
theorem permVec_swapLast_pauliProj {m : ℕ} (i : Fin (m + 1)) (a z : Fin (m + 1) → ZMod 2)
    (μ : ℂ) (v : Fin (2 ^ (m + 1)) → ℂ) :
    permVec 2 (swapLast i) (pauliProj a z μ v)
      = pauliProj (swapLast i a) (swapLast i z) μ (permVec 2 (swapLast i) v) := by
  have h := permVec_wireEquiv_pauliProj (Equiv.swap i (Fin.last m)) a z μ v
  simp only [Equiv.symm_swap] at h
  exact h

/-! ### `CNOT` -/

theorem zdot_single_right {n : ℕ} (z : Fin n → ZMod 2) (t : Fin n) (u : ZMod 2) :
    zdot z (Pi.single t u) = (z t).val * u.val := by
  unfold zdot
  rw [Finset.sum_eq_single t]
  · simp
  · intro j _ hj
    simp [hj]
  · simp

theorem zdot_single_left {n : ℕ} (c : Fin n) (u : ZMod 2) (x : Fin n → ZMod 2) :
    zdot (Pi.single c u) x = u.val * (x c).val := by
  rw [zdot_comm, zdot_single_right, mul_comm]

theorem isParityTranspose_cnotEquiv {n : ℕ} (c t : Fin n) (hct : c ≠ t) :
    IsParityTranspose (cnotEquiv 2 c t hct) (fun z => z + Pi.single c (z t)) := by
  intro z x
  rw [cnotEquiv_apply, neg_one_pow_zdot_add, zdot_single_right, zdot_comm (z + _),
    neg_one_pow_zdot_add, zdot_comm x z, zdot_comm x, zdot_single_left, mul_comm]

theorem cnotEquiv_symm_apply {n : ℕ} (c t : Fin n) (hct : c ≠ t) (a : Fin n → ZMod 2) :
    (cnotEquiv 2 c t hct).symm a = a + Pi.single t (a c) := by
  change a - Pi.single t (a c) = a + Pi.single t (a c)
  rw [sub_eq_add_neg]
  congr 1
  funext j
  simp only [Pi.neg_apply, Pi.single_apply]
  split_ifs
  · exact ZMod.neg_eq_self_mod_two _
  · simp

/-- Conjugating `X^a Z^z` by `CNOT(c, t)`: `a_t ← a_t + a_c`, `z_c ← z_c + z_t`. -/
theorem cnot_pauliVec {n : ℕ} (c t : Fin n) (hct : c ≠ t) (a z : Fin n → ZMod 2)
    (v : Fin (2 ^ n) → ℂ) :
    cnot c t hct (pauliVec a z v)
      = pauliVec (a + Pi.single t (a c)) (z + Pi.single c (z t)) (cnot c t hct v) := by
  unfold cnot
  rw [permVec_pauliVec (cnotEquiv 2 c t hct) (isParityTranspose_cnotEquiv c t hct),
    cnotEquiv_symm_apply]

theorem cnot_pauliProj {n : ℕ} (c t : Fin n) (hct : c ≠ t) (a z : Fin n → ZMod 2) (μ : ℂ)
    (v : Fin (2 ^ n) → ℂ) :
    cnot c t hct (pauliProj a z μ v)
      = pauliProj (a + Pi.single t (a c)) (z + Pi.single c (z t)) μ (cnot c t hct v) := by
  unfold cnot
  rw [permVec_pauliProj (cnotEquiv 2 c t hct) (isParityTranspose_cnotEquiv c t hct),
    cnotEquiv_symm_apply]

end StabRank
