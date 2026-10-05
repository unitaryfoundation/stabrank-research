/-
Item 2 of the slice lemma (`lem:slice` of the paper): the second slice of a
stabilizer state is zero or a fourth root of unity times a Pauli image of
the first.

The paper argues with the Lagrangian of `s`: its `X`-parts span the
direction space of the support, so when the support meets both hyperplanes
`x_last = 0` and `x_last = 1` there is a Lagrangian element `X^a Z^z` with
`a_last = 1`, and the eigenvector identity `X^a Z^z s = θ s`, read at the
points `(y, 1)`, says `v = θ⁻¹ X^{α} Z^{z'} u` with `α`, `z'` the first `n`
digits of `a`, `z`. Here the same is done from the canonical form
`s = c · stabVecP x0 W Q l`: if every generator `W j` has last digit `0`,
one of the two slices is zero (`stabVecP_snoc_of_last_zero`); otherwise a
generator `W j₀` with last digit `1` gives the eigenvector identity
(`exists_pauli_eigen_row`, the proof of `exists_pauli_eigen_of_stabVecP` of
`Dicke.W.Lagrangian` for an arbitrary generator), `θ⁴ = 1` because
`(X^a Z^z)² = ±1` (`eigen_pow_four`), and the slice identity follows
(`IsStabP.sliceP_one_eq_pauli`). The version with the slices exchanged
(`IsStabP.sliceP_zero_eq_pauli`) is the same statement for `X_last s`;
`X_last` exchanges the slices (`sliceP_xLast`, `pauliVec_xLast_glueP`) and
preserves the rank, so `χ(|0⟩ ⊗ a + |1⟩ ⊗ b) = χ(|0⟩ ⊗ b + |1⟩ ⊗ a)`
(`stabRankP_glueP_comm`).
-/
import Dicke.Slice.Basic

namespace StabRank

open Stabilizer

/-! ### The eigenvector identity for an arbitrary generator -/

/-- `X^{W j₀} Z^z s = θ s` for some `z`, `θ`, for every generator `W j₀` of a
    stabilizer state in canonical form. -/
theorem exists_pauli_eigen_row {n k : ℕ} (c : ℂ) (x0 : Fin n → ZMod 2)
    (W : Fin k → Fin n → ZMod 2) (Q : Fin k → Fin k → ZMod 2)
    (l : Fin k → ZMod (stabPeriod 2)) (hinj : Function.Injective (affinePtP x0 W))
    (j0 : Fin k) :
    ∃ (z : Fin n → ZMod 2) (θ : ℂ),
      pauliVec (W j0) z (fun idx => c * stabVecP 2 n k x0 W Q l (digitsP 2 n idx))
        = θ • (fun idx => c * stabVecP 2 n k x0 W Q l (digitsP 2 n idx)) := by
  have hshift : ∀ y, affinePtP x0 W (y + Pi.single j0 1) = affinePtP x0 W y + W j0 :=
    affinePtP_add_single x0 W j0
  have haa : W j0 + W j0 = 0 := funext fun i => zmod2_add_self (W j0 i)
  obtain ⟨C, N, hphase⟩ := zeta_pow_quadPhaseP_add_single Q l j0
  obtain ⟨z, hz⟩ := exists_dual_vector x0 W hinj N
  refine ⟨z, (-1) ^ (∑ i, z i * x0 i + N j0).val * zeta 2 ^ C, ?_⟩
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
      * (-1) ^ (∑ i, z i * x0 i).val * (-1) ^ (N j0).val) * hLL
  · have h1 : stabVecP 2 n k x0 W Q l x = 0 := by
      by_contra h
      exact hx (stabVecP_ne_zero_imp h)
    have h2 : stabVecP 2 n k x0 W Q l (x + W j0) = 0 := by
      by_contra h
      obtain ⟨y, hy⟩ := stabVecP_ne_zero_imp h
      apply hx
      refine ⟨y + Pi.single j0 1, ?_⟩
      rw [hshift, ← hy, add_assoc, haa, add_zero]
    rw [h1, h2]
    ring

/-- An eigenvalue of a Pauli operator on a nonzero vector is a fourth root
    of unity. -/
theorem eigen_pow_four {n : ℕ} {s : Fin (2 ^ n) → ℂ} (hs0 : s ≠ 0) {a z : Fin n → ZMod 2}
    {θ : ℂ} (hθ : pauliVec a z s = θ • s) : θ ^ 4 = 1 := by
  have h1 := pauliVec_pauliVec a z s
  rw [hθ, pauliVec_smul, hθ, smul_smul] at h1
  have h2 : (θ * θ - (-1) ^ zdot z a) • s = 0 := by
    rw [sub_smul, h1, sub_self]
  rcases smul_eq_zero.mp h2 with h | h
  · have hθ2 : θ ^ 2 = (-1) ^ zdot z a := by linear_combination h
    calc θ ^ 4 = (θ ^ 2) ^ 2 := by ring
      _ = ((-1 : ℂ) ^ zdot z a) ^ 2 := by rw [hθ2]
      _ = 1 := by rw [← pow_mul, pow_mul', neg_one_sq, one_pow]
  · exact absurd h hs0

theorem ne_zero_of_pow_four {θ : ℂ} (h : θ ^ 4 = 1) : θ ≠ 0 := by
  rintro rfl
  norm_num at h

/-! ### A generator with last digit one -/

/-- A stabilizer state with both slices nonzero has a Pauli eigenvector
    identity `X^a Z^z s = θ s` with `a_last = 1`. -/
theorem IsStabP.exists_eigen_last_one {n : ℕ} {s : Fin (2 ^ (n + 1)) → ℂ} (hs : IsStabP 2 s)
    (hu : sliceP 2 s 0 ≠ 0) (hv : sliceP 2 s 1 ≠ 0) :
    ∃ (a z : Fin (n + 1) → ZMod 2) (θ : ℂ),
      a (Fin.last n) = 1 ∧ StabRank.pauliVec a z s = θ • s := by
  obtain ⟨c, k, x0, W, Q, l, hc, hinj, rfl⟩ := hs
  have hslice : ∀ a : ZMod 2,
      sliceP 2 (fun idx => c * stabVecP 2 (n + 1) k x0 W Q l (digitsP 2 (n + 1) idx)) a
        = fun idx => c * stabVecP 2 (n + 1) k x0 W Q l (Fin.snoc (digitsP 2 n idx) a) := by
    intro a
    funext idx
    simp [sliceP]
  by_cases hW : ∀ j, W j (Fin.last n) = 0
  · exfalso
    rcases zmod2_cases (x0 (Fin.last n)) with h | h
    · apply hv
      rw [hslice]
      funext idx
      rw [stabVecP_snoc_of_last_zero x0 W Q l hW, if_neg (by rw [h]; exact zmod2_zero_ne_one'),
        mul_zero]
      rfl
    · apply hu
      rw [hslice]
      funext idx
      rw [stabVecP_snoc_of_last_zero x0 W Q l hW,
        if_neg (by rw [h]; exact zmod2_zero_ne_one'.symm), mul_zero]
      rfl
  · obtain ⟨j0, hj0⟩ := not_forall.mp hW
    obtain ⟨z, θ, hθ⟩ := exists_pauli_eigen_row c x0 W Q l hinj j0
    exact ⟨W j0, z, θ, (zmod2_ne_zero_iff _).mp hj0, hθ⟩

/-! ### Strings -/

theorem zdot_snoc_zero {n : ℕ} (z : Fin (n + 1) → ZMod 2) (w : Fin n → ZMod 2) :
    zdot z (Fin.snoc w 0) = zdot (Fin.init z) w := by
  unfold zdot
  rw [Fin.sum_univ_castSucc]
  simp [Fin.snoc_castSucc, Fin.snoc_last, Fin.init]

theorem snoc_one_add_of_last_one {n : ℕ} (y : Fin n → ZMod 2) (a : Fin (n + 1) → ZMod 2)
    (ha : a (Fin.last n) = 1) :
    (Fin.snoc y 1 : Fin (n + 1) → ZMod 2) + a = Fin.snoc (y + Fin.init a) 0 := by
  conv_lhs => rw [← Fin.snoc_init_self a]
  rw [snoc_add_snoc, ha, zmod2_add_self]

/-! ### Item 2 -/

/-- **Item 2 of the slice lemma.** If the first slice `u` of a stabilizer
    state is nonzero, the second slice `v` is zero or `μ X^α Z^z u` for a
    Pauli operator `X^α Z^z` on `n` qubits and a fourth root of unity `μ`. -/
theorem IsStabP.sliceP_one_eq_pauli {n : ℕ} {s : Fin (2 ^ (n + 1)) → ℂ} (hs : IsStabP 2 s)
    (hu : sliceP 2 s 0 ≠ 0) :
    sliceP 2 s 1 = 0 ∨ ∃ (α z : Fin n → ZMod 2) (μ : ℂ), μ ^ 4 = 1 ∧
      sliceP 2 s 1 = μ • StabRank.pauliVec α z (sliceP 2 s 0) := by
  by_cases hv : sliceP 2 s 1 = 0
  · exact Or.inl hv
  right
  obtain ⟨a, z, θ, ha, hθ⟩ := hs.exists_eigen_last_one hu hv
  have h4 := eigen_pow_four hs.ne_zero hθ
  have hθ0 : θ ≠ 0 := ne_zero_of_pow_four h4
  refine ⟨Fin.init a, Fin.init z, θ⁻¹, by rw [inv_pow, h4, inv_one], ?_⟩
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 n).symm.surjective idx
  have h := congrFun hθ ((digitsP 2 (n + 1)).symm (Fin.snoc y 1))
  rw [pauliVec_apply, Pi.smul_apply, smul_eq_mul, snoc_one_add_of_last_one y a ha,
    zdot_snoc_zero] at h
  rw [Pi.smul_apply, smul_eq_mul, pauliVec_apply, sliceP_apply_symm, sliceP_apply_symm, h,
    inv_mul_cancel_left₀ hθ0]

/-! ### The slices exchanged -/

/-- `X_last` exchanges the two slices. -/
theorem sliceP_xLast {n : ℕ} (s : Fin (2 ^ (n + 1)) → ℂ) (a : ZMod 2) :
    sliceP 2 (pauliVec (Pi.single (Fin.last n) 1) 0 s) a = sliceP 2 s (a + 1) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 n).symm.surjective idx
  rw [sliceP_apply_symm, sliceP_apply_symm, pauliVec_apply, single_last_eq_snoc, snoc_add_snoc,
    add_zero]
  simp [zdot]

/-- **Item 2 with the slices exchanged.** -/
theorem IsStabP.sliceP_zero_eq_pauli {n : ℕ} {s : Fin (2 ^ (n + 1)) → ℂ} (hs : IsStabP 2 s)
    (hv : sliceP 2 s 1 ≠ 0) :
    sliceP 2 s 0 = 0 ∨ ∃ (α z : Fin n → ZMod 2) (μ : ℂ), μ ^ 4 = 1 ∧
      sliceP 2 s 0 = μ • StabRank.pauliVec α z (sliceP 2 s 1) := by
  have hs' := hs.pauliVec (Pi.single (Fin.last n) 1) 0
  have h0 := sliceP_xLast s 0
  have h1 := sliceP_xLast s 1
  rw [zero_add] at h0
  rw [zmod2_add_self] at h1
  have := hs'.sliceP_one_eq_pauli (by rw [h0]; exact hv)
  rwa [h0, h1] at this

/-- A Pauli operator acts termwise on a combination. -/
theorem pauliVec_sum_smul {n r : ℕ} (a z : Fin n → ZMod 2) (c : Fin r → ℂ)
    (s : Fin r → Fin (2 ^ n) → ℂ) :
    pauliVec a z (∑ j, c j • s j) = ∑ j, c j • pauliVec a z (s j) := by
  rw [← pauliLin_apply, map_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [map_smul]
  rfl

/-- `X_last (|0⟩ ⊗ a + |1⟩ ⊗ b) = |0⟩ ⊗ b + |1⟩ ⊗ a`. -/
theorem pauliVec_xLast_glueP {n : ℕ} (a b : Fin (2 ^ n) → ℂ) :
    pauliVec (Pi.single (Fin.last n) 1) 0 (glueP a b) = glueP b a :=
  eq_of_sliceP_eq
    (by rw [sliceP_xLast, zero_add, sliceP_glueP_one, sliceP_glueP_zero])
    (by rw [sliceP_xLast, zmod2_add_self, sliceP_glueP_zero, sliceP_glueP_one])

/-- Exchanging the two slices preserves the rank. -/
theorem stabRankP_glueP_comm {n : ℕ} (a b : Fin (2 ^ n) → ℂ) :
    stabRankP 2 (glueP a b) = stabRankP 2 (glueP b a) := by
  rw [← pauliVec_xLast_glueP a b, stabRankP_pauliVec_eq]

end StabRank
