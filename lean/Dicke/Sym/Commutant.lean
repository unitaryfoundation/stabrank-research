/-
**The Lagrangian of a stabilizer state is its own commutant**, in the form the
symmetry lemma needs (Lemma `lem:symmetry` of the paper, second paragraph of
its proof): for a stabilizer state `s` and a Hermitian Pauli `μ X^a Z^z`,
either `μ X^a Z^z s = ±s`, or some Hermitian Pauli `μ' X^a' Z^z'` with
`(1 + μ' X^a' Z^z') s / 2 = 0` anticommutes with `X^a Z^z`
(`IsStabP.eigen_or_anticomm_kill`).

The proof works on the canonical form `s = c · stabVecP x0 W Q l` with
direction space `V = {Wᵀ y}`. If `a ∉ V`, a linear form vanishing on `V`
and equal to `1` at `a` (`exists_perp_of_not_mem`, from the double
annihilator of a subspace) gives `w` with `Z^w s = ±s`
(`zPauli_eigen_of_perp`) and `⟨w, a⟩ = 1`, so `Z^w` anticommutes with
`X^a Z^z`. If `a = Wᵀ y₁`, the translation by `a` is the substitution
`y ↦ y + y₁` on the flat and `X^a Z^z' s = θ s` for some `z'`
(`exists_pauli_eigen_of_mem`, the general-shift form of
`exists_pauli_eigen_of_stabVecP`). Then `X^a Z^z = X^a Z^z' Z^(z + z')`; if
`z + z'` vanishes on `V`, `Z^(z+z') s = ±s` and `s` is an eigenvector of
`X^a Z^z`, with eigenvalue `±1` after the Hermitian scalar; otherwise
`⟨z + z', Wᵀ y₂⟩ = 1` for some `y₂`, and the Lagrangian element
`X^(Wᵀ y₂) Z^z''` of `s` (again `exists_pauli_eigen_of_mem`) anticommutes
with `X^a Z^z`, because it commutes with `X^a Z^z'` (common eigenvector).
-/
import Dicke.Sym.PauliAlg
import Dicke.W.Lagrangian

namespace StabRank

open Stabilizer

/-! ### A linear form vanishing on the direction space -/

/-- `Wᵀ (e_j) = W j`. -/
theorem rowComb_single {n k : ℕ} (W : Fin k → Fin n → ZMod 2) (j : Fin k) :
    rowComb W (Pi.single j 1) = W j := by
  funext i
  rw [rowComb_apply, Finset.sum_eq_single j]
  · simp
  · intro j' _ hj'
    simp [Pi.single_eq_of_ne hj']
  · simp

/-- **A separating form.** If `a` is not in the span of the rows of `W`,
    some `w` is orthogonal to every row combination and has `⟨w, a⟩ = 1`. -/
theorem exists_perp_of_not_mem {n k : ℕ} (W : Fin k → Fin n → ZMod 2) (a : Fin n → ZMod 2)
    (hmem : ¬ ∃ y1 : Fin k → ZMod 2, ∀ i, a i = ∑ j, y1 j * W j i) :
    ∃ w : Fin n → ZMod 2, (∀ y : Fin k → ZMod 2, ∑ i, w i * (∑ j, y j * W j i) = 0) ∧
      ∑ i, w i * a i = 1 := by
  have ha : a ∉ LinearMap.range (rowComb W) := by
    rintro ⟨y1, hy1⟩
    exact hmem ⟨y1, fun i => by rw [← hy1]; rfl⟩
  rw [← Subspace.dualAnnihilator_dualCoannihilator_eq (W := LinearMap.range (rowComb W)),
    Submodule.mem_dualCoannihilator] at ha
  push_neg at ha
  obtain ⟨φ, hφ, hφa⟩ := ha
  rw [Submodule.mem_dualAnnihilator] at hφ
  refine ⟨fun i => φ (fun j => if i = j then 1 else 0), fun y => ?_, ?_⟩
  · have h1 : φ (rowComb W y) = 0 := hφ _ (LinearMap.mem_range_self _ y)
    rw [LinearMap.pi_apply_eq_sum_univ φ (rowComb W y)] at h1
    refine Eq.trans ?_ h1
    refine Finset.sum_congr rfl fun i _ => ?_
    dsimp only
    rw [smul_eq_mul, rowComb_apply]
    exact mul_comm _ _
  · rw [zmod2_ne_zero_iff, LinearMap.pi_apply_eq_sum_univ φ a] at hφa
    refine Eq.trans ?_ hφa
    refine Finset.sum_congr rfl fun i _ => ?_
    dsimp only
    rw [smul_eq_mul]
    exact mul_comm _ _

/-! ### `Z^w` on a flat orthogonal to `w` -/

/-- `Z^w s = (-1)^⟨w, x0⟩ s` when `w` is orthogonal to the direction space. -/
theorem zPauli_eigen_of_perp {n k : ℕ} (c : ℂ) (x0 : Fin n → ZMod 2)
    (W : Fin k → Fin n → ZMod 2) (Q : Fin k → Fin k → ZMod 2)
    (l : Fin k → ZMod (stabPeriod 2)) (w : Fin n → ZMod 2)
    (hperp : ∀ y : Fin k → ZMod 2, ∑ i, w i * (∑ j, y j * W j i) = 0) :
    pauliVec 0 w (fun idx => c * stabVecP 2 n k x0 W Q l (digitsP 2 n idx))
      = ((-1 : ℂ) ^ (∑ i, w i * x0 i).val)
          • (fun idx => c * stabVecP 2 n k x0 W Q l (digitsP 2 n idx)) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [pauliVec_apply, Pi.smul_apply, smul_eq_mul, add_zero]
  simp only [Equiv.apply_symm_apply]
  by_cases hx : ∃ y, x = affinePtP x0 W y
  · obtain ⟨y, rfl⟩ := hx
    rw [neg_one_pow_zdot_eq_val, sum_mul_affinePtP, hperp, add_zero]
  · have h1 : stabVecP 2 n k x0 W Q l x = 0 := by
      by_contra h
      exact hx (stabVecP_ne_zero_imp h)
    rw [h1]
    ring

/-! ### The eigenvector relation for a translation inside the flat -/

/-- The phase change under `y ↦ y + y₀` (the general-shift form of
    `zeta_pow_quadPhaseP_add_single`). -/
theorem zeta_pow_quadPhaseP_add {k : ℕ} (Q : Fin k → Fin k → ZMod 2)
    (l : Fin k → ZMod (stabPeriod 2)) (y0 : Fin k → ZMod 2) :
    ∃ (C : ℕ) (N : Fin k → ZMod 2), ∀ y,
      zeta 2 ^ quadPhaseP Q l (y + y0)
        = zeta 2 ^ quadPhaseP Q l y * zeta 2 ^ C * (-1) ^ (∑ t, y t * N t).val := by
  obtain ⟨C, N, h⟩ := phaseZ_add_right Q l y0
  refine ⟨C.val, N, fun y => ?_⟩
  rw [← zeta_two_pow_two_mul, ← pow_add, ← pow_add]
  apply zeta_pow_eq_of_zmod
  rw [Nat.cast_add, Nat.cast_add, natCast_quadPhaseP, natCast_quadPhaseP, h y,
    ZMod.natCast_zmod_val, Nat.cast_mul]
  unfold qcast
  rw [stabPeriod_two_div, Nat.cast_ofNat]

/-- **A row combination gives a Lagrangian element.** If `a = Wᵀ y₁`, then
    `X^a Z^z s = θ s` for some `z` and `θ`. -/
theorem exists_pauli_eigen_of_mem {n k : ℕ} (c : ℂ) (x0 : Fin n → ZMod 2)
    (W : Fin k → Fin n → ZMod 2) (Q : Fin k → Fin k → ZMod 2)
    (l : Fin k → ZMod (stabPeriod 2)) (hinj : Function.Injective (affinePtP x0 W))
    (a : Fin n → ZMod 2) (y1 : Fin k → ZMod 2) (ha : ∀ i, a i = ∑ j, y1 j * W j i) :
    ∃ (z : Fin n → ZMod 2) (θ : ℂ),
      pauliVec a z (fun idx => c * stabVecP 2 n k x0 W Q l (digitsP 2 n idx))
        = θ • (fun idx => c * stabVecP 2 n k x0 W Q l (digitsP 2 n idx)) := by
  have hshift : ∀ y, affinePtP x0 W (y + y1) = affinePtP x0 W y + a := by
    intro y
    rw [affinePtP_add]
    congr 1
    funext i
    rw [ha i, Finset.sum_apply]
    rfl
  have haa : a + a = 0 := funext fun i => zmod2_add_self (a i)
  obtain ⟨C, N, hphase⟩ := zeta_pow_quadPhaseP_add Q l y1
  obtain ⟨z, hz⟩ := exists_dual_vector x0 W hinj N
  refine ⟨z, (-1) ^ (∑ i, z i * x0 i + ∑ t, y1 t * N t).val * zeta 2 ^ C, ?_⟩
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [pauliVec_apply, Pi.smul_apply, smul_eq_mul]
  simp only [Equiv.apply_symm_apply]
  by_cases hx : ∃ y, x = affinePtP x0 W y
  · obtain ⟨y, rfl⟩ := hx
    rw [← hshift y, stabVecP_apply_affinePtP _ _ _ _ hinj, stabVecP_apply_affinePtP _ _ _ _ hinj,
      hphase y, neg_one_pow_zdot_eq_val, sum_mul_affinePtP, hz]
    simp only [Pi.add_apply, add_mul, Finset.sum_add_distrib]
    rw [neg_one_pow_val_add, neg_one_pow_val_add, neg_one_pow_val_add]
    have hLL : ((-1 : ℂ) ^ (∑ t, y t * N t).val) * (-1) ^ (∑ t, y t * N t).val = 1 := by
      rw [← mul_pow]
      simp
    linear_combination (c * zeta 2 ^ quadPhaseP Q l y * zeta 2 ^ C
      * (-1) ^ (∑ i, z i * x0 i).val * (-1) ^ (∑ t, y1 t * N t).val) * hLL
  · have h1 : stabVecP 2 n k x0 W Q l x = 0 := by
      by_contra h
      exact hx (stabVecP_ne_zero_imp h)
    have h2 : stabVecP 2 n k x0 W Q l (x + a) = 0 := by
      by_contra h
      obtain ⟨y, hy⟩ := stabVecP_ne_zero_imp h
      apply hx
      refine ⟨y + y1, ?_⟩
      rw [hshift, ← hy, add_assoc, haa, add_zero]
    rw [h1, h2]
    ring

/-! ### The commutant -/

/-- `X^a Z^z = X^a Z^z' Z^(z + z')`. -/
theorem pauliVec_eq_comp_zPauli {n : ℕ} (a z z' : Fin n → ZMod 2) (v : Fin (2 ^ n) → ℂ) :
    pauliVec a z v = pauliVec a z' (pauliVec 0 (z + z') v) := by
  rw [pauliVec_comp, zdot_zero_right, pow_zero, one_smul, add_zero]
  congr 2
  funext i
  simp only [Pi.add_apply]
  rw [add_left_comm, zmod2_add_self, add_zero]

/-- **The commutant lemma.** For a stabilizer state `s` and a Hermitian
    `μ X^a Z^z`: either `μ X^a Z^z s = ±s`, or a Hermitian Pauli projector
    annihilating `s` has a Pauli part anticommuting with `X^a Z^z`. -/
theorem IsStabP.eigen_or_anticomm_kill {n : ℕ} {s : Fin (2 ^ n) → ℂ} (hs : IsStabP 2 s)
    (a z : Fin n → ZMod 2) {μ : ℂ} (hμ : IsHermPauli a z μ) :
    (μ • StabRank.pauliVec a z s = s ∨ μ • StabRank.pauliVec a z s = -s) ∨
    ∃ (a' z' : Fin n → ZMod 2) (μ' : ℂ), IsHermPauli a' z' μ' ∧
      StabRank.pauliProj a' z' μ' s = 0 ∧ PauliAnticomm a z a' z' := by
  have hs0 : s ≠ 0 := hs.ne_zero
  obtain ⟨c, k, x0, W, Q, l, hc, hinj, rfl⟩ := hs
  set s : Fin (2 ^ n) → ℂ := fun idx => c * stabVecP 2 n k x0 W Q l (digitsP 2 n idx) with hsdef
  by_cases hmem : ∃ y1 : Fin k → ZMod 2, ∀ i, a i = ∑ j, y1 j * W j i
  · obtain ⟨y1, hy1⟩ := hmem
    obtain ⟨z', θ, hθ⟩ := exists_pauli_eigen_of_mem c x0 W Q l hinj a y1 hy1
    by_cases hperp : ∀ y : Fin k → ZMod 2, ∑ i, (z + z') i * (∑ j, y j * W j i) = 0
    · left
      have hw := zPauli_eigen_of_perp c x0 W Q l (z + z') hperp
      refine herm_eigen_pm hμ hs0 (θ := (-1) ^ (∑ i, (z + z') i * x0 i).val * θ) ?_
      rw [pauliVec_eq_comp_zPauli a z z', hw, pauliVec_smul, hθ, smul_smul]
    · right
      push_neg at hperp
      obtain ⟨y2, hy2⟩ := hperp
      rw [zmod2_ne_zero_iff] at hy2
      obtain ⟨z'', θ'', hθ''⟩ :=
        exists_pauli_eigen_of_mem c x0 W Q l hinj (fun i => ∑ j, y2 j * W j i) y2 (fun i => rfl)
      obtain ⟨hμ'', hkill⟩ := killing_of_eigen hs0 hθ''
      refine ⟨_, z'', -θ''⁻¹, hμ'', hkill, ?_⟩
      have hcomm := neg_one_pow_eq_one_of_eigen hs0 hθ hθ''
      have hodd : ((-1 : ℂ) ^ zdot (z + z') (fun i => ∑ j, y2 j * W j i)) = -1 := by
        rw [neg_one_pow_zdot_eq_val]
        have h1 : (∑ i, (z + z') i * (fun i => ∑ j, y2 j * W j i) i) = 1 := hy2
        rw [h1, zmod2_val_one, pow_one]
      rw [neg_one_pow_zdot_add_left] at hodd
      unfold PauliAnticomm
      rw [pow_add] at hcomm ⊢
      have hB := neg_one_pow_zdot_sq z' (fun i => ∑ j, y2 j * W j i)
      linear_combination (-((-1 : ℂ) ^ zdot z (fun i => ∑ j, y2 j * W j i)
          * (-1) ^ zdot z'' a)) * hB
        + ((-1 : ℂ) ^ zdot z' (fun i => ∑ j, y2 j * W j i) * (-1) ^ zdot z'' a) * hodd
        - hcomm
  · right
    obtain ⟨w, hwperp, hwa⟩ := exists_perp_of_not_mem W a hmem
    have hw := zPauli_eigen_of_perp c x0 W Q l w hwperp
    have hsq : ((-1 : ℂ) ^ (∑ i, w i * x0 i).val) * (-1) ^ (∑ i, w i * x0 i).val = 1 := by
      rw [← mul_pow]
      simp
    refine ⟨0, w, -((-1) ^ (∑ i, w i * x0 i).val), ?_, ?_, ?_⟩
    · unfold IsHermPauli
      rw [zdot_zero_right, pow_zero, mul_one, neg_sq, sq, hsq]
    · rw [pauliProj_eq_zero_iff, hw, smul_smul, neg_mul, hsq, neg_one_smul]
    · unfold PauliAnticomm
      rw [zdot_zero_right, zero_add, neg_one_pow_zdot_eq_val, hwa, zmod2_val_one, pow_one]

end StabRank
