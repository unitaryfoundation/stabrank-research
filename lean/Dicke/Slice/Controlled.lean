/-
Item 3 of the slice lemma (`lem:slice` of the paper): the lifts
`|0⟩ ⊗ u` and `|0⟩ ⊗ u + |1⟩ ⊗ μ X^α Z^z u` of a stabilizer state `u` are
stabilizer states, for every Pauli operator `X^α Z^z` and every fourth root
of unity `μ`.

As in the paper, the second lift is the controlled Pauli applied to
`(|0⟩ + μ |1⟩) ⊗ u`, with the control the last wire: `|0⟩ + μ |1⟩` is the
phase gate `S^m` on `|+⟩` for `μ = i^m` (`isStabP_powVecP_phase`), the
controlled `Z^z` is the diagonal phase `(-1)^(x_last ⟨z, x'⟩)`, a sum of
`CZ` gates and hence a stabilizer phase (`isQuadPhase_czPhase`), and the
controlled `X^α` is the pullback along the linear involution
`x ↦ x + x_last (α, 0)` (`cxLin`, `IsStabP.permVec_linear`). The pointwise
identity `glueP_eq_controlled` assembles the three; `isStabP_glueP_pauli`
is item 3, and `isStabP_lift` is the form with `μ ∈ {0} ∪ {μ : μ⁴ = 1}` that
item 4 of `Dicke.Slice.Optimal` uses.
-/
import Dicke.Slice.Basic

namespace StabRank

open Stabilizer

/-! ### Fourth roots of unity -/

theorem exists_I_pow_of_pow_four {μ : ℂ} (h : μ ^ 4 = 1) : ∃ m : ℕ, μ = Complex.I ^ m := by
  have h' : (μ - 1) * (μ + 1) * (μ - Complex.I) * (μ + Complex.I) = 0 := by
    linear_combination h - (μ ^ 2 - 1) * Complex.I_sq
  rcases mul_eq_zero.mp h' with h3 | h3
  · rcases mul_eq_zero.mp h3 with h2 | h2
    · rcases mul_eq_zero.mp h2 with h1 | h1
      · exact ⟨0, by rw [pow_zero]; exact sub_eq_zero.mp h1⟩
      · exact ⟨2, by rw [Complex.I_sq]; exact eq_neg_of_add_eq_zero_left h1⟩
    · exact ⟨1, by rw [pow_one]; exact sub_eq_zero.mp h2⟩
  · exact ⟨3, by rw [I_pow_three]; exact eq_neg_of_add_eq_zero_left h3⟩

/-- `|0⟩ + i^m |1⟩` is a stabilizer state: `S^m |+⟩`. -/
theorem isStabP_powVecP_phase (m : ℕ) :
    IsStabP 2 (powVecP 2 (fun u : ZMod 2 => Complex.I ^ (m * u.val)) 1) := by
  have h : powVecP 2 (fun u : ZMod 2 => Complex.I ^ (m * u.val)) 1
      = phaseVec 2 (fun x => m * (x 0).val) (powVecP 2 (fun _ : ZMod 2 => (1 : ℂ)) 1) := by
    funext idx
    simp [powVecP, phaseVec, zeta_two]
  rw [h]
  exact isStabP_powVecP_one_const.phaseVec (isQuadPhase_sGate 0 m)

/-! ### The controlled `Z^z` -/

theorem isQuadPhase_zero {n : ℕ} : IsQuadPhase 2 (fun _ : Fin n → ZMod 2 => 0) := by
  intro k x0 W
  simpa using IsPhaseExp.const (p := 2) (k := k) 0

theorem isQuadPhase_sum {n : ℕ} {ι : Type*} (s : Finset ι) (θ : ι → (Fin n → ZMod 2) → ℕ)
    (h : ∀ i ∈ s, IsQuadPhase 2 (θ i)) : IsQuadPhase 2 (fun x => ∑ i ∈ s, θ i x) := by
  intro k x0 W
  have := IsPhaseExp.sum (p := 2) s
    (fun i y => ((θ i (affinePtP x0 W y) : ℕ) : ZMod (stabPeriod 2))) (fun i hi => h i hi k x0 W)
  convert this using 2
  push_cast
  rfl

/-- The phase `(-1)^(x_last ⟨z, x'⟩)` of the controlled `Z^z` with control
    the last wire, as an exponent of `ζ_4 = i`. -/
def czPhase {n : ℕ} (z : Fin n → ZMod 2) (x : Fin (n + 1) → ZMod 2) : ℕ :=
  2 * ((x (Fin.last n)).val * zdot z (Fin.init x))

theorem czPhase_snoc {n : ℕ} (z y : Fin n → ZMod 2) (c : ZMod 2) :
    czPhase z (Fin.snoc y c) = 2 * (c.val * zdot z y) := by
  simp [czPhase, Fin.snoc_last, Fin.init_snoc]

theorem czPhase_eq_sum {n : ℕ} (z : Fin n → ZMod 2) (x : Fin (n + 1) → ZMod 2) :
    czPhase z x = ∑ i, if z i = 1
      then 2 * (x (Fin.last n)).val * (x (Fin.castSucc i)).val else 0 := by
  unfold czPhase zdot
  rw [Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rcases zmod2_cases (z i) with h | h
  · rw [h, if_neg zmod2_zero_ne_one', zmod2_val_zero]
    ring
  · rw [h, if_pos rfl, zmod2_val_one]
    simp only [Fin.init]
    ring

/-- The controlled `Z^z` is a stabilizer phase: a sum of `CZ` gates. -/
theorem isQuadPhase_czPhase {n : ℕ} (z : Fin n → ZMod 2) : IsQuadPhase 2 (czPhase z) := by
  have h : czPhase z = fun x => ∑ i, if z i = 1
      then 2 * (x (Fin.last n)).val * (x (Fin.castSucc i)).val else 0 :=
    funext (czPhase_eq_sum z)
  rw [h]
  refine isQuadPhase_sum Finset.univ _ fun i _ => ?_
  by_cases hz : z i = 1
  · simp only [if_pos hz]
    have := isQuadPhase_czGate (p := 2) (Fin.last n) (Fin.castSucc i)
    rwa [stabPeriod_two_div] at this
  · simp only [if_neg hz]
    exact isQuadPhase_zero

/-! ### The controlled `X^α` -/

/-- `x ↦ x + x_last (α, 0)`: the controlled `X^α` with control the last wire,
    as a linear map of digit strings. -/
def cxLin {n : ℕ} (α : Fin n → ZMod 2) :
    (Fin (n + 1) → ZMod 2) →ₗ[ZMod 2] (Fin (n + 1) → ZMod 2) where
  toFun x := x + x (Fin.last n) • (Fin.snoc α 0 : Fin (n + 1) → ZMod 2)
  map_add' x y := by
    simp only [Pi.add_apply, add_smul]
    abel
  map_smul' c x := by
    simp only [Pi.smul_apply, smul_eq_mul, mul_smul, smul_add, RingHom.id_apply]

theorem cxLin_apply {n : ℕ} (α : Fin n → ZMod 2) (x : Fin (n + 1) → ZMod 2) :
    cxLin α x = x + x (Fin.last n) • (Fin.snoc α 0 : Fin (n + 1) → ZMod 2) := rfl

theorem cxLin_involutive {n : ℕ} (α : Fin n → ZMod 2) : Function.Involutive (cxLin α) := by
  intro x
  simp only [cxLin_apply, Pi.add_apply, Pi.smul_apply, Fin.snoc_last, smul_eq_mul, mul_zero,
    add_zero]
  rw [add_assoc, ← add_smul, zmod2_add_self, zero_smul, add_zero]

/-- The controlled `X^α` as a linear equivalence. -/
def cxEquiv {n : ℕ} (α : Fin n → ZMod 2) :
    (Fin (n + 1) → ZMod 2) ≃ₗ[ZMod 2] (Fin (n + 1) → ZMod 2) :=
  LinearEquiv.ofInvolutive (cxLin α) (cxLin_involutive α)

theorem smul_snoc_zero {n : ℕ} (c : ZMod 2) (α : Fin n → ZMod 2) :
    c • (Fin.snoc α 0 : Fin (n + 1) → ZMod 2) = Fin.snoc (c • α) 0 := by
  funext j
  refine Fin.lastCases ?_ (fun j => ?_) j
  · simp [Fin.snoc_last]
  · simp [Fin.snoc_castSucc]

theorem cxEquiv_apply_snoc {n : ℕ} (α y : Fin n → ZMod 2) (c : ZMod 2) :
    cxEquiv α (Fin.snoc y c) = Fin.snoc (y + c • α) c := by
  rw [cxEquiv, LinearEquiv.coe_ofInvolutive, cxLin_apply, Fin.snoc_last, smul_snoc_zero,
    snoc_add_snoc, add_zero]

/-! ### The lift -/

/-- `|0⟩ ⊗ u + |1⟩ ⊗ i^m X^α Z^z u` is the controlled Pauli applied to
    `(|0⟩ + i^m |1⟩) ⊗ u`. -/
theorem glueP_eq_controlled {n : ℕ} (u : Fin (2 ^ n) → ℂ) (α z : Fin n → ZMod 2) (m : ℕ) :
    glueP u (Complex.I ^ m • pauliVec α z u)
      = permVec 2 (fun x => cxEquiv α x) (phaseVec 2 (czPhase z)
          (snocQubit 2 (fun c : ZMod 2 => Complex.I ^ (m * c.val)) u)) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (n + 1)).symm.surjective idx
  refine Fin.snocCases (fun y c => ?_) x
  rw [glueP_apply, permVec_apply, cxEquiv_apply_snoc, phaseVec_apply, snocQubit_apply,
    czPhase_snoc, pow_mul, zeta_two_sq]
  rcases zmod2_cases c with rfl | rfl
  · simp
  · rw [if_neg zmod2_zero_ne_one'.symm, one_smul, zmod2_val_one, Pi.smul_apply, smul_eq_mul,
      pauliVec_apply]
    ring

/-- **Item 3 of the slice lemma, second lift.** -/
theorem isStabP_glueP_pauli {n : ℕ} {u : Fin (2 ^ n) → ℂ} (hu : IsStabP 2 u)
    (α z : Fin n → ZMod 2) {μ : ℂ} (hμ : μ ^ 4 = 1) :
    IsStabP 2 (glueP u (μ • pauliVec α z u)) := by
  obtain ⟨m, rfl⟩ := exists_I_pow_of_pow_four hμ
  rw [glueP_eq_controlled]
  exact ((hu.snocQubit (isStabP_powVecP_phase m)).phaseVec
    (isQuadPhase_czPhase z)).permVec_linear (cxEquiv α)

/-- **Item 3 of the slice lemma, first lift**: `|0⟩ ⊗ u`. -/
theorem isStabP_glueP_zero {n : ℕ} {u : Fin (2 ^ n) → ℂ} (hu : IsStabP 2 u) :
    IsStabP 2 (glueP u 0) := by
  have h : glueP u 0 = snocQubit 2 (fun c : ZMod 2 => if c = 0 then 1 else 0) u := by
    funext idx
    obtain ⟨x, rfl⟩ := (digitsP 2 (n + 1)).symm.surjective idx
    refine Fin.snocCases (fun y c => ?_) x
    rw [glueP_apply, snocQubit_apply]
    split_ifs <;> simp
  rw [h]
  exact hu.snocQubit (isStabP_powVecP_one_point 0)

/-- The lift with `μ = 0` allowed: the term `|0⟩ ⊗ u + |1⟩ ⊗ μ X^α Z^z u` is
    a stabilizer state for `μ = 0` and for every fourth root of unity `μ`. -/
theorem isStabP_lift {n : ℕ} {u : Fin (2 ^ n) → ℂ} (hu : IsStabP 2 u) (α z : Fin n → ZMod 2)
    {μ : ℂ} (hμ : μ = 0 ∨ μ ^ 4 = 1) : IsStabP 2 (glueP u (μ • pauliVec α z u)) := by
  rcases hμ with rfl | hμ
  · rw [zero_smul]
    exact isStabP_glueP_zero hu
  · exact isStabP_glueP_pauli hu α z hμ

end StabRank
