/-
The sum of the two slices of a qubit stabilizer state is zero or a stabilizer
state: `(1 ⊗ ⟨+|) v` with `⟨+| = ⟨0| + ⟨1|`. This is the one operation of the
transfer that is neither a permutation of the digit strings nor a diagonal
phase nor a slice; it gives the Hadamard (`Dicke/Hadamard.lean`) and the
`X` projector `(1 + X) / 2` (`Dicke/Erasure.lean`).

`plusSlice v x = v (x, 0) + v (x, 1)`. For `v = c · stabVecP x0 W Q l` the sum
over the two values of the last digit removes the last coordinate from the
parametrisation: `plusSlice v = c · stabVecP (init x0) (init ∘ W) Q l`
(`stabVecP_snoc_zero_add_one`), a `stabVecP` whose parametrisation
`y ↦ init (x0 + Wᵀ y)` may fail to be injective.

* If it is injective, this is already the stabilizer form.
* Otherwise two parameters `y₁ ≠ y₂` have the same image, and `y₀ = y₁ + y₂`
  satisfies `x0 + Wᵀ (y + y₀) = x0 + Wᵀ y + e_n` for every `y`
  (`exists_y0_of_not_injective`): the direction space contains `e_n`. The
  sum over `y` is then a sum over the `y` with `(x0 + Wᵀ y)_n = 0` of
  `ζ^r(y) + ζ^r(y + y₀)` (`stabVecP_init_eq_sum_pair`). The phase difference
  `r(y + y₀) - r(y)` is `C + 2 L(y)` in `ZMod 4` with `L` linear over `F_2`
  (`phaseZ_add_right`), so the factor `1 + ζ^(C + 2 L(y))` is either `2` times
  the indicator of the hyperplane `L(y) = b` (for `C` even) or a nonzero
  constant times the phase `i^(m L(y))` (for `C` odd) (`plus_factor_cases`).
  In the odd case the modified phase is again a quadratic phase
  (`IsPhaseExp.mul_liftD_affine`) and the sum is a slice of a stabilizer
  state on `n + 1` qubits; in the even case the hyperplane condition is
  encoded as one more coordinate `L(y)` and the sum is a double slice of a
  stabilizer state on `n + 2` qubits. `stabVecP_snoc_cases` of `SliceP.lean`
  finishes both.

The rank bound `stabRankP_plusSlice_le` follows from `stabRankP_le_of_map`.
-/
import Dicke.PostSel

namespace StabRank

open Stabilizer

/-! ### Small facts about `ZMod 2` and `ZMod 4` -/

theorem zmod2_add_self (a : ZMod 2) : a + a = 0 := by decide +revert

theorem zmod2_one_ne_zero : (1 : ZMod 2) ≠ 0 := by decide

theorem zmod2_ne_zero_iff (a : ZMod 2) : a ≠ 0 ↔ a = 1 := by decide +revert

theorem zmod2_one_eq_add_one_iff (a : ZMod 2) : (1 : ZMod 2) = a + 1 ↔ 0 = a := by
  decide +revert

theorem liftD_two_add (u v : ZMod 2) :
    liftD 2 (u + v) = liftD 2 u + liftD 2 v + 2 * (liftD 2 u * liftD 2 v) := by
  decide +revert

theorem two_mul_liftD_val (l : ZMod (stabPeriod 2)) :
    2 * liftD 2 ((l.val : ℕ) : ZMod 2) = 2 * l := by
  decide +revert

theorem zmod4_cases (C : ZMod (stabPeriod 2)) : C = 0 ∨ C = 1 ∨ C = 2 ∨ C = 3 := by
  decide +revert

/-! ### The sum of the two slices -/

/-- `(1 ⊗ ⟨+|) v`, with `⟨+| = ⟨0| + ⟨1|` unnormalized. -/
noncomputable def plusSlice {n : ℕ} (v : Fin (2 ^ (n + 1)) → ℂ) : Fin (2 ^ n) → ℂ :=
  fun idx => sliceP 2 v 0 idx + sliceP 2 v 1 idx

noncomputable def plusSliceLin {n : ℕ} : (Fin (2 ^ (n + 1)) → ℂ) →ₗ[ℂ] (Fin (2 ^ n) → ℂ) where
  toFun := plusSlice
  map_add' u v := by
    funext idx
    simp only [plusSlice, sliceP, Pi.add_apply]
    ring
  map_smul' c v := by
    funext idx
    simp only [plusSlice, sliceP, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    ring

theorem plusSliceLin_apply {n : ℕ} (v : Fin (2 ^ (n + 1)) → ℂ) : plusSliceLin v = plusSlice v :=
  rfl

theorem plusSlice_apply {n : ℕ} (v : Fin (2 ^ (n + 1)) → ℂ) (x : Fin n → ZMod 2) :
    plusSlice v ((digitsP 2 n).symm x)
      = v ((digitsP 2 (n + 1)).symm (Fin.snoc x 0)) + v ((digitsP 2 (n + 1)).symm (Fin.snoc x 1)) := by
  simp [plusSlice, sliceP]

/-- The two indicators of `(x, a) = A` for `a = 0, 1` add up to the indicator
    of `x = init A`. -/
theorem ite_snoc_add {n : ℕ} (x : Fin n → ZMod 2) (A : Fin (n + 1) → ZMod 2) (z : ℂ) :
    (if (Fin.snoc x 0 : Fin (n + 1) → ZMod 2) = A then z else 0)
      + (if (Fin.snoc x 1 : Fin (n + 1) → ZMod 2) = A then z else 0)
      = if x = Fin.init A then z else 0 := by
  conv_lhs => rw [← Fin.snoc_init_self A]
  simp only [Fin.snoc_inj]
  rcases zmod2_cases (A (Fin.last n)) with h | h <;> rw [h] <;> by_cases hx : x = Fin.init A <;>
    simp [hx, zmod2_one_ne_zero.symm]

/-- Summing a `stabVecP` over the two values of the last digit drops the last
    coordinate of the parametrisation. -/
theorem stabVecP_snoc_zero_add_one {n k : ℕ} (x0 : Fin (n + 1) → ZMod 2)
    (W : Fin k → Fin (n + 1) → ZMod 2) (Q : Fin k → Fin k → ZMod 2)
    (l : Fin k → ZMod (stabPeriod 2)) (x : Fin n → ZMod 2) :
    stabVecP 2 (n + 1) k x0 W Q l (Fin.snoc x 0) + stabVecP 2 (n + 1) k x0 W Q l (Fin.snoc x 1)
      = stabVecP 2 n k (Fin.init x0) (fun j => Fin.init (W j)) Q l x := by
  unfold stabVecP
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun y _ => ?_
  rw [ite_snoc_add, init_affinePtP]

/-- `plusSlice` of a stabilizer term, as a `stabVecP` on `n` qubits with the
    last coordinate dropped (its parametrisation need not be injective). -/
theorem plusSlice_stabTerm {n k : ℕ} (c : ℂ) (x0 : Fin (n + 1) → ZMod 2)
    (W : Fin k → Fin (n + 1) → ZMod 2) (Q : Fin k → Fin k → ZMod 2)
    (l : Fin k → ZMod (stabPeriod 2)) :
    plusSlice (fun idx => c * stabVecP 2 (n + 1) k x0 W Q l (digitsP 2 (n + 1) idx))
      = fun idx => c * stabVecP 2 n k (Fin.init x0) (fun j => Fin.init (W j)) Q l
          (digitsP 2 n idx) := by
  funext idx
  simp only [plusSlice, sliceP, Equiv.apply_symm_apply]
  rw [← mul_add, stabVecP_snoc_zero_add_one]

/-! ### The degenerate case: the direction space contains `e_n` -/

theorem affinePtP_add {n k : ℕ} (x0 : Fin n → ZMod 2) (W : Fin k → Fin n → ZMod 2)
    (y y0 : Fin k → ZMod 2) :
    affinePtP x0 W (y + y0) = affinePtP x0 W y + ∑ j, y0 j • W j := by
  simp only [affinePtP_eq_add_sum, Pi.add_apply, add_smul, Finset.sum_add_distrib]
  abel

/-- If the parametrisation with the last coordinate dropped is not injective
    while the full one is, some `y₀` shifts every point by `e_n`. -/
theorem exists_y0_of_not_injective {n k : ℕ} (x0 : Fin (n + 1) → ZMod 2)
    (W : Fin k → Fin (n + 1) → ZMod 2) (hinj : Function.Injective (affinePtP x0 W))
    (hnot : ¬ Function.Injective (affinePtP (Fin.init x0) (fun j => Fin.init (W j)))) :
    ∃ y0 : Fin k → ZMod 2, ∀ y,
      affinePtP x0 W (y + y0) = affinePtP x0 W y + Pi.single (Fin.last n) 1 := by
  obtain ⟨y1, y2, h12, hne⟩ := Function.not_injective_iff.mp hnot
  refine ⟨y1 + y2, fun y => ?_⟩
  rw [affinePtP_add]
  congr 1
  set D : Fin (n + 1) → ZMod 2 := ∑ j, (y1 + y2) j • W j with hD
  have hinit : Fin.init D = 0 := by
    have h := h12
    rw [affinePtP_eq_add_sum, affinePtP_eq_add_sum] at h
    have h' : ∑ j, y1 j • Fin.init (W j) = ∑ j, y2 j • Fin.init (W j) := add_left_cancel h
    funext i
    simp only [hD, Fin.init, Finset.sum_apply, Pi.smul_apply, Pi.add_apply, smul_eq_mul,
      Pi.zero_apply, add_mul, Finset.sum_add_distrib]
    have h1 := congrFun h' i
    simp only [Finset.sum_apply, Pi.smul_apply, Fin.init, smul_eq_mul] at h1
    rw [h1, ← two_mul]
    have : (2 : ZMod 2) = 0 := by decide
    rw [this, zero_mul]
  have hDne : D ≠ 0 := by
    intro h0
    apply hne
    apply hinj
    have e := affinePtP_add x0 W y2 (y1 + y2)
    rw [← hD, h0, add_zero] at e
    rw [← e]
    congr 1
    funext j
    simp only [Pi.add_apply]
    rw [add_comm (y2 j), add_assoc, zmod2_add_self, add_zero]
  have hlast : D (Fin.last n) = 1 := by
    rw [← zmod2_ne_zero_iff]
    intro h0
    apply hDne
    rw [← Fin.snoc_init_self D, hinit, h0]
    funext i
    refine Fin.lastCases ?_ (fun i => ?_) i
    · simp [Fin.snoc_last]
    · simp [Fin.snoc_castSucc]
  rw [← Fin.snoc_init_self D, hinit, hlast]
  funext i
  refine Fin.lastCases ?_ (fun i => ?_) i
  · simp [Fin.snoc_last]
  · simp [Fin.snoc_castSucc, (Fin.castSucc_lt_last i).ne]

/-- `(x, 1) = v + e_n` exactly when `(x, 0) = v`, over `F_2`. -/
theorem snoc_one_eq_add_single_iff {n : ℕ} (x : Fin n → ZMod 2) (v : Fin (n + 1) → ZMod 2) :
    (Fin.snoc x 1 : Fin (n + 1) → ZMod 2) = v + Pi.single (Fin.last n) 1
      ↔ (Fin.snoc x 0 : Fin (n + 1) → ZMod 2) = v := by
  have hv : v + Pi.single (Fin.last n) 1
      = Fin.snoc (Fin.init v) (v (Fin.last n) + 1) := by
    funext i
    refine Fin.lastCases ?_ (fun i => ?_) i
    · simp [Fin.snoc_last]
    · simp [Fin.snoc_castSucc, Fin.init, (Fin.castSucc_lt_last i).ne]
  rw [hv]
  conv_rhs => rw [← Fin.snoc_init_self v]
  simp only [Fin.snoc_inj]
  rw [zmod2_one_eq_add_one_iff]

/-- In the degenerate case the dropped-coordinate `stabVecP` is a sum over the
    `y` with `(x0 + Wᵀ y)_n = 0` of the pair `ζ^r(y) + ζ^r(y + y₀)`. -/
theorem stabVecP_init_eq_sum_pair {n k : ℕ} (x0 : Fin (n + 1) → ZMod 2)
    (W : Fin k → Fin (n + 1) → ZMod 2) (Q : Fin k → Fin k → ZMod 2)
    (l : Fin k → ZMod (stabPeriod 2)) (y0 : Fin k → ZMod 2)
    (hy0 : ∀ y, affinePtP x0 W (y + y0) = affinePtP x0 W y + Pi.single (Fin.last n) 1)
    (x : Fin n → ZMod 2) :
    stabVecP 2 n k (Fin.init x0) (fun j => Fin.init (W j)) Q l x
      = ∑ y, if (Fin.snoc x 0 : Fin (n + 1) → ZMod 2) = affinePtP x0 W y
          then zeta 2 ^ quadPhaseP Q l y + zeta 2 ^ quadPhaseP Q l (y + y0) else 0 := by
  rw [← stabVecP_snoc_zero_add_one]
  unfold stabVecP
  have hre := Equiv.sum_comp (Equiv.addRight y0)
    (fun y => if (Fin.snoc x 1 : Fin (n + 1) → ZMod 2) = affinePtP x0 W y
      then zeta 2 ^ quadPhaseP Q l y else (0 : ℂ))
  simp only [Equiv.coe_addRight] at hre
  rw [← hre, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun y _ => ?_
  simp only [hy0 y, snoc_one_eq_add_single_iff]
  split_ifs <;> simp

/-! ### The phase difference `r(y + y₀) - r(y)` -/

/-- **The phase difference is `C + 2 L(y)` with `L` linear over `F_2`.** -/
theorem phaseZ_add_right {k : ℕ} (Q : Fin k → Fin k → ZMod 2) (l : Fin k → ZMod (stabPeriod 2))
    (y0 : Fin k → ZMod 2) :
    ∃ (C : ZMod (stabPeriod 2)) (N : Fin k → ZMod 2), ∀ y,
      phaseZ 2 Q l (y + y0) = phaseZ 2 Q l y + C + qcast 2 (∑ t, y t * N t) := by
  refine ⟨∑ i, ∑ j, qcast 2 (Q i j * y0 i * y0 j) + ∑ i, l i * liftD 2 (y0 i),
    fun t => ∑ j, Q t j * y0 j + ∑ j, Q j t * y0 j + ((l t).val : ZMod 2) * y0 t, fun y => ?_⟩
  unfold phaseZ
  simp only [Pi.add_apply]
  have hq : ∀ i j, qcast 2 (Q i j * (y i + y0 i) * (y j + y0 j))
      = qcast 2 (Q i j * y i * y j) + qcast 2 (Q i j * y0 i * y0 j)
        + (qcast 2 (y i * (Q i j * y0 j)) + qcast 2 (y j * (Q i j * y0 i))) := by
    intro i j
    rw [← qcast_add, ← qcast_add, ← qcast_add]
    congr 1
    ring
  have hl : ∀ i, l i * liftD 2 (y i + y0 i)
      = l i * liftD 2 (y i) + l i * liftD 2 (y0 i) + qcast 2 (y i * (((l i).val : ZMod 2) * y0 i)) := by
    intro i
    rw [liftD_two_add, ← mul_assoc (y i), qcast_mul_mul', stabPeriod_two_div, Nat.cast_ofNat]
    have h2 := two_mul_liftD_val (l i)
    linear_combination (-(liftD 2 (y i) * liftD 2 (y0 i))) * h2
  simp only [hq, hl, Finset.sum_add_distrib]
  have hN : qcast 2 (∑ t, y t * (∑ j, Q t j * y0 j + ∑ j, Q j t * y0 j + ((l t).val : ZMod 2) * y0 t))
      = ∑ t, ∑ j, qcast 2 (y t * (Q t j * y0 j)) + ∑ t, ∑ j, qcast 2 (y t * (Q j t * y0 j))
        + ∑ t, qcast 2 (y t * (((l t).val : ZMod 2) * y0 t)) := by
    rw [qcast_sum]
    have e : ∀ t, qcast 2 (y t * (∑ j, Q t j * y0 j + ∑ j, Q j t * y0 j + ((l t).val : ZMod 2) * y0 t))
        = ∑ j, qcast 2 (y t * (Q t j * y0 j)) + ∑ j, qcast 2 (y t * (Q j t * y0 j))
          + qcast 2 (y t * (((l t).val : ZMod 2) * y0 t)) := by
      intro t
      rw [mul_add, mul_add, qcast_add, qcast_add, Finset.mul_sum, Finset.mul_sum, qcast_sum,
        qcast_sum]
    simp only [e, Finset.sum_add_distrib]
  have hc : ∑ t, ∑ j, qcast 2 (y t * (Q j t * y0 j)) = ∑ t, ∑ j, qcast 2 (y j * (Q t j * y0 t)) :=
    Finset.sum_comm
  rw [hN, hc]
  ring

/-! ### The factor `1 + ζ^(C + 2u)` -/

theorem one_add_I_ne_zero : (1 : ℂ) + Complex.I ≠ 0 := by
  intro h
  have := congrArg Complex.re h
  simp at this

theorem one_sub_I_ne_zero : (1 : ℂ) - Complex.I ≠ 0 := by
  intro h
  have := congrArg Complex.re h
  simp at this

/-- `1 + ζ^(C + 2u)` for `C ∈ ZMod 4` and `u ∈ ZMod 2`: for `C` even it is
    twice the indicator of `u = C / 2`; for `C` odd it is a nonzero constant
    times the phase `i^(m u)`, `m = 3` for `C = 1` and `m = 1` for `C = 3`. -/
theorem plus_factor_cases (C : ZMod (stabPeriod 2)) :
    (∃ b : ZMod 2, ∀ u : ZMod 2,
      1 + zeta 2 ^ (C + qcast 2 u).val = if u = b then 2 else 0) ∨
    (∃ (κ : ℂ) (m : ZMod (stabPeriod 2)), κ ≠ 0 ∧ ∀ u : ZMod 2,
      1 + zeta 2 ^ (C + qcast 2 u).val = κ * zeta 2 ^ (m * liftD 2 u).val) := by
  rcases zmod4_cases C with rfl | rfl | rfl | rfl
  · left
    refine ⟨0, fun u => ?_⟩
    rcases zmod2_cases u with rfl | rfl
    · rw [show ((0 : ZMod (stabPeriod 2)) + qcast 2 0).val = 0 from by decide, if_pos rfl]
      norm_num
    · rw [show ((0 : ZMod (stabPeriod 2)) + qcast 2 1).val = 2 from by decide, zeta_two,
        if_neg zmod2_one_ne_zero, Complex.I_sq]
      norm_num
  · right
    refine ⟨1 + Complex.I, 3, one_add_I_ne_zero, fun u => ?_⟩
    rcases zmod2_cases u with rfl | rfl
    · rw [show ((1 : ZMod (stabPeriod 2)) + qcast 2 0).val = 1 from by decide,
        show ((3 : ZMod (stabPeriod 2)) * liftD 2 0).val = 0 from by decide, zeta_two]
      norm_num
    · rw [show ((1 : ZMod (stabPeriod 2)) + qcast 2 1).val = 3 from by decide,
        show ((3 : ZMod (stabPeriod 2)) * liftD 2 1).val = 3 from by decide, zeta_two, I_pow_three]
      linear_combination Complex.I_sq
  · left
    refine ⟨1, fun u => ?_⟩
    rcases zmod2_cases u with rfl | rfl
    · rw [show ((2 : ZMod (stabPeriod 2)) + qcast 2 0).val = 2 from by decide, zeta_two,
        if_neg zmod2_one_ne_zero.symm, Complex.I_sq]
      norm_num
    · rw [show ((2 : ZMod (stabPeriod 2)) + qcast 2 1).val = 0 from by decide, if_pos rfl]
      norm_num
  · right
    refine ⟨1 - Complex.I, 1, one_sub_I_ne_zero, fun u => ?_⟩
    rcases zmod2_cases u with rfl | rfl
    · rw [show ((3 : ZMod (stabPeriod 2)) + qcast 2 0).val = 3 from by decide,
        show ((1 : ZMod (stabPeriod 2)) * liftD 2 0).val = 0 from by decide, zeta_two, I_pow_three]
      ring
    · rw [show ((3 : ZMod (stabPeriod 2)) + qcast 2 1).val = 1 from by decide,
        show ((1 : ZMod (stabPeriod 2)) * liftD 2 1).val = 1 from by decide, zeta_two]
      linear_combination Complex.I_sq

theorem sum_mul_eq_affineP {k : ℕ} (N y : Fin k → ZMod 2) :
    ∑ t, y t * N t = affineP 0 N y := by
  simp only [affineP, zero_add]
  exact Finset.sum_congr rfl fun t _ => mul_comm _ _

/-! ### The main theorem -/

/-- **The sum of the two slices of a qubit stabilizer state is zero or a
    stabilizer state.** -/
theorem IsStabP.plusSlice {n : ℕ} {v : Fin (2 ^ (n + 1)) → ℂ} (hv : IsStabP 2 v) :
    plusSlice v = 0 ∨ IsStabP 2 (plusSlice v) := by
  obtain ⟨c, k, x0, W, Q, l, hc, hinj, rfl⟩ := hv
  rw [plusSlice_stabTerm]
  by_cases hinj' : Function.Injective (affinePtP (Fin.init x0) (fun j => Fin.init (W j)))
  · right
    exact ⟨c, k, _, _, Q, l, hc, hinj', rfl⟩
  obtain ⟨y0, hy0⟩ := exists_y0_of_not_injective x0 W hinj hinj'
  obtain ⟨C, N, hCN⟩ := phaseZ_add_right Q l y0
  have hpair : ∀ y, zeta 2 ^ quadPhaseP Q l y + zeta 2 ^ quadPhaseP Q l (y + y0)
      = zeta 2 ^ quadPhaseP Q l y * (1 + zeta 2 ^ (C + qcast 2 (∑ t, y t * N t)).val) := by
    intro y
    rw [mul_add, mul_one, ← pow_add]
    congr 1
    apply zeta_pow_eq_of_zmod
    push_cast
    rw [natCast_quadPhaseP, natCast_quadPhaseP, ZMod.natCast_zmod_val, hCN y]
    ring
  have hsum : ∀ x, stabVecP 2 n k (Fin.init x0) (fun j => Fin.init (W j)) Q l x
      = ∑ y, if (Fin.snoc x 0 : Fin (n + 1) → ZMod 2) = affinePtP x0 W y
          then zeta 2 ^ quadPhaseP Q l y * (1 + zeta 2 ^ (C + qcast 2 (∑ t, y t * N t)).val)
          else 0 := by
    intro x
    rw [stabVecP_init_eq_sum_pair x0 W Q l y0 hy0 x]
    exact Finset.sum_congr rfl fun y _ => by rw [hpair y]
  rcases plus_factor_cases C with ⟨b, hb⟩ | ⟨κ, m, hκ, hm⟩
  · -- `C` even: the hyperplane `L(y) = b`, encoded as one more coordinate
    set x0' : Fin (n + 1 + 1) → ZMod 2 := Fin.snoc x0 0 with hx0'
    set W' : Fin k → Fin (n + 1 + 1) → ZMod 2 := fun j => Fin.snoc (W j) (N j) with hW'
    have haff : ∀ y, affinePtP x0' W' y = Fin.snoc (affinePtP x0 W y) (∑ t, y t * N t) := by
      intro y
      funext i
      refine Fin.lastCases ?_ (fun i => ?_) i
      · simp [affinePtP, hx0', hW', Fin.snoc_last]
      · simp [affinePtP, hx0', hW', Fin.snoc_castSucc]
    have hinj'' : Function.Injective (affinePtP x0' W') := by
      intro y y' h
      apply hinj
      have := congrArg Fin.init h
      rwa [haff, haff, Fin.init_snoc, Fin.init_snoc] at this
    have hval : ∀ x, stabVecP 2 n k (Fin.init x0) (fun j => Fin.init (W j)) Q l x
        = 2 * stabVecP 2 (n + 1 + 1) k x0' W' Q l (Fin.snoc (Fin.snoc x 0) b) := by
      intro x
      rw [hsum]
      unfold stabVecP
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun y _ => ?_
      rw [hb]
      simp only [haff, Fin.snoc_inj]
      by_cases h1 : (Fin.snoc x 0 : Fin (n + 1) → ZMod 2) = affinePtP x0 W y
      · by_cases h2 : (∑ t, y t * N t) = b
        · rw [if_pos h1, if_pos h2, if_pos ⟨h1, h2.symm⟩]
          ring
        · rw [if_pos h1, if_neg h2, if_neg (fun h => h2 h.2.symm)]
          ring
      · rw [if_neg h1, if_neg (fun h => h1 h.1)]
        ring
    rcases stabVecP_snoc_cases x0' W' Q l hinj'' b with h | ⟨c1, k1, x1, W1, Q1, l1, hc1, hinj1, h⟩
    · left
      funext idx
      simp only [Pi.zero_apply]
      rw [hval, h, mul_zero, mul_zero]
    · rcases stabVecP_snoc_cases x1 W1 Q1 l1 hinj1 0 with h' | ⟨c2, k2, x2, W2, Q2, l2, hc2, hinj2, h'⟩
      · left
        funext idx
        simp only [Pi.zero_apply]
        rw [hval, h, h', mul_zero, mul_zero, mul_zero]
      · right
        refine ⟨c * (2 * (c1 * c2)), k2, x2, W2, Q2, l2,
          mul_ne_zero hc (mul_ne_zero two_ne_zero (mul_ne_zero hc1 hc2)), hinj2, ?_⟩
        funext idx
        rw [hval, h, h']
        ring
  · -- `C` odd: the modified phase is a quadratic phase, and the sum is a slice
    have hph : IsPhaseExp 2
        (fun y : Fin k → ZMod 2 => phaseZ 2 Q l y + m * liftD 2 (affineP 0 N y)) :=
      IsPhaseExp.add ⟨0, Q, l, fun y => (zero_add _).symm⟩
        (IsPhaseExp.mul_liftD_affine m 0 N)
    obtain ⟨C', Q', l', hC'⟩ := hph
    have hval : ∀ x, stabVecP 2 n k (Fin.init x0) (fun j => Fin.init (W j)) Q l x
        = κ * zeta 2 ^ C'.val * stabVecP 2 (n + 1) k x0 W Q' l' (Fin.snoc x 0) := by
      intro x
      rw [hsum]
      unfold stabVecP
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun y _ => ?_
      split_ifs with h1
      · rw [hm, mul_left_comm, mul_assoc, ← pow_add, ← pow_add]
        congr 1
        apply zeta_pow_eq_of_zmod
        push_cast
        rw [natCast_quadPhaseP, natCast_quadPhaseP, ZMod.natCast_zmod_val, ZMod.natCast_zmod_val,
          sum_mul_eq_affineP]
        have := hC' y
        beta_reduce at this
        rw [this]
      · simp
    rcases stabVecP_snoc_cases x0 W Q' l' hinj 0 with h | ⟨c1, k1, x1, W1, Q1, l1, hc1, hinj1, h⟩
    · left
      funext idx
      simp only [Pi.zero_apply]
      rw [hval, h, mul_zero, mul_zero]
    · right
      refine ⟨c * (κ * zeta 2 ^ C'.val * c1), k1, x1, W1, Q1, l1,
        mul_ne_zero hc (mul_ne_zero (mul_ne_zero hκ (pow_ne_zero _ (zeta_ne_zero 2))) hc1),
        hinj1, ?_⟩
      funext idx
      rw [hval, h]
      ring

/-- **Rank monotonicity for the sum of the two slices.** -/
theorem stabRankP_plusSlice_le {n : ℕ} (ψ : Fin (2 ^ (n + 1)) → ℂ) :
    stabRankP 2 (plusSlice ψ) ≤ stabRankP 2 ψ :=
  stabRankP_le_of_map plusSliceLin (fun _ hσ => hσ.plusSlice) ψ

end StabRank
