/-
Postselected maps and rank monotonicity (Lemma 1 of the transfer note).

The abstract statement is `stabRank_le_of_linearMap`: if a linear map `L`
sends every vector satisfying a predicate `P` to zero or to a vector
satisfying `P'`, then `stabRank P' (L ψ) ≤ stabRank P ψ`. The proof is the
one of `stabRankP_sliceP_le` in `SliceP.lean`: apply `L` to a minimal
decomposition and drop the zero images. `stabRankP_le_of_map` is the
instance `P = P' = IsStabP p`; since `IsStabP p` absorbs nonzero scalars, the
hypothesis "scalar multiple of a stabilizer state or zero" is the same as
"zero or `IsStabP p`" (`stabRankP_le_of_map_smul`).

The maps used by the transfer, as operations on `Fin (p ^ n) → ℂ` through
the digit strings `digitsP p n`:

* `permVec f v = v ∘ f` on digit strings. For an affine bijection
  `x ↦ e x + b` of `(ZMod p)^n` (a `LinearEquiv` plus a translation) the
  pullback of a `stabVecP` is a `stabVecP` with the base point and the
  generators pulled back (`IsStabP.permVec_affine`). The gates `CNOT`
  (`cnotEquiv`), the wire permutations (`wireEquiv`), and the translations
  (`X` gates) are of this form.
* `phaseVec θ v = ζ ^ θ x * v x`. When `θ ∘ affinePtP x0 W` is a phase
  exponent in the sense of `PhaseP.lean` for every flat (`IsQuadPhase`), the
  phase is absorbed into `Q` and `l` (`IsStabP.phaseVec`). The gates `S^m`
  (`isQuadPhase_sGate`) and `CZ` (`isQuadPhase_czGate`) are of this form.
* `snocQubit f v = v ⊗ (one-qubit amplitude f)`, the inverse of slicing; it
  is `tensorP v (powVecP f 1)`, so `IsStabP.tensor` applies when `f` is a
  stabilizer amplitude.
* `zProjLast a v`, the projector `(1 + (-1)^a Z) / 2` on the last qubit; it
  is the slice at `a` tensored with the point `|a⟩` (`zProjLast_eq_snocQubit`),
  so `IsStabP.slice` applies.
* `sliceP` itself (`SliceP.lean`): coordinate restriction.

Each operation is packaged as a linear map and `stabRankP_le_of_map` gives
the rank bound: `stabRankP_permVec_affine_le` (with equality,
`stabRankP_permVec_affine_eq`, since the inverse is affine too),
`stabRankP_phaseVec_le`, `stabRankP_snocQubit_le` (with equality for `f ≠ 0`
by the projection bound `stabRankP_le_tensorP`), `stabRankP_zProjLast_le`.

Not covered: Clifford unitaries that are not permutations or diagonal
phases (the Hadamard), and Pauli projectors other than `Z`. The Hadamard
and the `X` projector go through the sum of the two slices,
`Dicke/PlusSlice.lean`.
-/
import LeanProofs.Stabilizer.SliceP
import LeanProofs.Stabilizer.TensorP
import LeanProofs.Stabilizer.RankOne
import LeanProofs.Stabilizer.PhaseP

namespace StabRank

open Stabilizer

variable {p : ℕ}

/-! ### Rank monotonicity under a linear map -/

/-- **Rank monotonicity.** A linear map sending every `P`-vector to zero or
    to a `P'`-vector does not increase the rank, provided `ψ` has some
    decomposition. -/
theorem stabRank_le_of_linearMap {ι κ : Type*} (P : (ι → ℂ) → Prop) (P' : (κ → ℂ) → Prop)
    (L : (ι → ℂ) →ₗ[ℂ] (κ → ℂ)) (ψ : ι → ℂ) (hne : (DecompCards P ψ).Nonempty)
    (hL : ∀ σ, P σ → L σ = 0 ∨ P' (L σ)) :
    Stabilizer.stabRank P' (L ψ) ≤ Stabilizer.stabRank P ψ := by
  classical
  obtain ⟨S, hS, hSstab, hSspan⟩ := Nat.sInf_mem hne
  rw [show Stabilizer.stabRank P ψ = S.card from hS.symm]
  refine le_trans (Stabilizer.stabRank_le_of_decomp
    (S := (S.image fun σ => L σ).erase 0) ?_ ?_)
    (le_trans Finset.card_erase_le Finset.card_image_le)
  · intro τ hτ
    rw [Finset.mem_erase, Finset.mem_image] at hτ
    obtain ⟨hne0, σ, hσ, rfl⟩ := hτ
    rcases hL σ (hSstab σ hσ) with h | h
    · exact absurd h hne0
    · exact h
  · have h1 : L ψ ∈ Submodule.span ℂ ((fun σ => L σ) '' (S : Set (ι → ℂ))) :=
      Submodule.apply_mem_span_image_of_mem_span L hSspan
    have h2 : (fun σ => L σ) '' (S : Set (ι → ℂ))
        ⊆ insert (0 : κ → ℂ) (((S.image fun σ => L σ).erase 0 : Finset (κ → ℂ)) : Set (κ → ℂ)) := by
      rintro τ ⟨σ, hσ, rfl⟩
      by_cases h0 : L σ = 0
      · exact Or.inl h0
      · right
        rw [Finset.mem_coe, Finset.mem_erase, Finset.mem_image]
        exact ⟨h0, σ, hσ, rfl⟩
    have h3 := Submodule.span_mono h2 h1
    rwa [Submodule.span_insert_zero] at h3

/-- **Rank monotonicity against `IsStabP p`.** -/
theorem stabRankP_le_of_map [Fact p.Prime] {n m : ℕ}
    (L : (Fin (p ^ n) → ℂ) →ₗ[ℂ] (Fin (p ^ m) → ℂ))
    (hL : ∀ σ, IsStabP p σ → L σ = 0 ∨ IsStabP p (L σ)) (ψ : Fin (p ^ n) → ℂ) :
    stabRankP p (L ψ) ≤ stabRankP p ψ :=
  stabRank_le_of_linearMap (IsStabP p) (IsStabP p) L ψ (decompCardsP_nonempty p n ψ) hL

/-- The same with the hypothesis in the form "a scalar multiple of a
    stabilizer state" (the scalar may be zero). -/
theorem stabRankP_le_of_map_smul [Fact p.Prime] {n m : ℕ}
    (L : (Fin (p ^ n) → ℂ) →ₗ[ℂ] (Fin (p ^ m) → ℂ))
    (hL : ∀ σ, IsStabP p σ → ∃ (c : ℂ) (τ : Fin (p ^ m) → ℂ), IsStabP p τ ∧ L σ = c • τ)
    (ψ : Fin (p ^ n) → ℂ) : stabRankP p (L ψ) ≤ stabRankP p ψ := by
  refine stabRankP_le_of_map L (fun σ hσ => ?_) ψ
  obtain ⟨c, τ, hτ, hLσ⟩ := hL σ hσ
  rcases eq_or_ne c 0 with rfl | hc
  · left
    rw [hLσ, zero_smul]
  · right
    rw [hLσ]
    exact hτ.smul hc

/-- A stabilizer state has rank at most one. -/
theorem stabRankP_le_one_of_isStabP [Fact p.Prime] {n : ℕ} {t : Fin (p ^ n) → ℂ}
    (ht : IsStabP p t) : stabRankP p t ≤ 1 :=
  stabRankP_le_of_terms p (fun _ : Fin 1 => t) (fun _ => 1) (fun _ => ht)
    (by simp)

/-- A stabilizer state is nonzero. -/
theorem IsStabP.ne_zero [Fact p.Prime] {n : ℕ} {v : Fin (p ^ n) → ℂ} (hv : IsStabP p v) :
    v ≠ 0 := by
  obtain ⟨c, k, x0, W, Q, l, hc, hinj, rfl⟩ := hv
  intro h
  have := congrFun h ((digitsP p n).symm (affinePtP x0 W 0))
  simp only [Equiv.apply_symm_apply, Pi.zero_apply,
    stabVecP_apply_affinePtP x0 W Q l hinj] at this
  exact mul_ne_zero hc (pow_ne_zero _ (zeta_ne_zero p)) this

/-! ### Pullback along a map of digit strings -/

/-- `(permVec f v) x = v (f x)` on digit strings. For a bijection `f` this is
    the unitary `|x⟩ ↦ |f⁻¹ x⟩`. -/
noncomputable def permVec (p : ℕ) [NeZero p] {n : ℕ}
    (f : (Fin n → ZMod p) → (Fin n → ZMod p)) (v : Fin (p ^ n) → ℂ) : Fin (p ^ n) → ℂ :=
  fun idx => v ((digitsP p n).symm (f (digitsP p n idx)))

/-- `permVec` as a linear map. -/
noncomputable def permLin (p : ℕ) [NeZero p] {n : ℕ}
    (f : (Fin n → ZMod p) → (Fin n → ZMod p)) :
    (Fin (p ^ n) → ℂ) →ₗ[ℂ] (Fin (p ^ n) → ℂ) where
  toFun := permVec p f
  map_add' u v := by
    funext idx
    simp [permVec]
  map_smul' c v := by
    funext idx
    simp [permVec]

theorem permLin_apply [NeZero p] {n : ℕ} (f : (Fin n → ZMod p) → (Fin n → ZMod p))
    (v : Fin (p ^ n) → ℂ) : permLin p f v = permVec p f v := rfl

theorem permVec_apply [NeZero p] {n : ℕ} (f : (Fin n → ZMod p) → (Fin n → ZMod p))
    (v : Fin (p ^ n) → ℂ) (x : Fin n → ZMod p) :
    permVec p f v ((digitsP p n).symm x) = v ((digitsP p n).symm (f x)) := by
  simp [permVec]

theorem permVec_comp [NeZero p] {n : ℕ} (f g : (Fin n → ZMod p) → (Fin n → ZMod p))
    (v : Fin (p ^ n) → ℂ) : permVec p f (permVec p g v) = permVec p (g ∘ f) v := by
  funext idx
  simp [permVec]

theorem permVec_id [NeZero p] {n : ℕ} (v : Fin (p ^ n) → ℂ) : permVec p id v = v := by
  funext idx
  simp [permVec]

theorem affinePtP_eq_add_sum {n k : ℕ} (x0 : Fin n → ZMod p) (W : Fin k → Fin n → ZMod p)
    (y : Fin k → ZMod p) : affinePtP x0 W y = x0 + ∑ j, y j • W j := by
  funext i
  simp [affinePtP, Finset.sum_apply]

/-- **The pullback of a stabilizer state along an affine bijection is a
    stabilizer state.** The base point becomes `e⁻¹ (x₀ - b)` and the
    generators `e⁻¹ W_j`; the phase data are unchanged. -/
theorem IsStabP.permVec_affine [Fact p.Prime] {n : ℕ}
    (e : (Fin n → ZMod p) ≃ₗ[ZMod p] (Fin n → ZMod p)) (b : Fin n → ZMod p)
    {v : Fin (p ^ n) → ℂ} (hv : IsStabP p v) : IsStabP p (permVec p (fun x => e x + b) v) := by
  obtain ⟨c, k, x0, W, Q, l, hc, hinj, rfl⟩ := hv
  have h1 : ∀ y, affinePtP (e.symm (x0 - b)) (fun j => e.symm (W j)) y
      = e.symm (affinePtP x0 W y - b) := by
    intro y
    simp only [affinePtP_eq_add_sum, map_sub, map_add, map_sum, map_smul]
    abel
  have key : ∀ y x, (e x + b = affinePtP x0 W y)
      ↔ (x = affinePtP (e.symm (x0 - b)) (fun j => e.symm (W j)) y) := by
    intro y x
    rw [h1, LinearEquiv.eq_symm_apply, eq_sub_iff_add_eq]
  have hinj' : Function.Injective (affinePtP (e.symm (x0 - b)) (fun j => e.symm (W j))) := by
    intro y y' h
    rw [h1, h1] at h
    exact hinj (sub_left_injective (e.symm.injective h))
  refine ⟨c, k, e.symm (x0 - b), fun j => e.symm (W j), Q, l, hc, hinj', ?_⟩
  funext idx
  simp only [permVec, Equiv.apply_symm_apply]
  congr 1
  unfold stabVecP
  refine Finset.sum_congr rfl fun y _ => ?_
  by_cases h : e (digitsP p n idx) + b = affinePtP x0 W y
  · rw [if_pos h, if_pos ((key y _).mp h)]
  · rw [if_neg h, if_neg (fun h' => h ((key y _).mpr h'))]

/-- The linear case `b = 0`. -/
theorem IsStabP.permVec_linear [Fact p.Prime] {n : ℕ}
    (e : (Fin n → ZMod p) ≃ₗ[ZMod p] (Fin n → ZMod p))
    {v : Fin (p ^ n) → ℂ} (hv : IsStabP p v) : IsStabP p (permVec p (fun x => e x) v) := by
  have := hv.permVec_affine e 0
  simpa using this

/-- The translation case `e = 1` (the `X` gates). -/
theorem IsStabP.permVec_translate [Fact p.Prime] {n : ℕ} (b : Fin n → ZMod p)
    {v : Fin (p ^ n) → ℂ} (hv : IsStabP p v) : IsStabP p (permVec p (fun x => x + b) v) :=
  hv.permVec_affine (LinearEquiv.refl (ZMod p) (Fin n → ZMod p)) b

/-- Rank monotonicity for a pullback preserving `IsStabP p`. -/
theorem stabRankP_permVec_le [Fact p.Prime] {n : ℕ} (f : (Fin n → ZMod p) → (Fin n → ZMod p))
    (hf : ∀ σ, IsStabP p σ → IsStabP p (permVec p f σ)) (ψ : Fin (p ^ n) → ℂ) :
    stabRankP p (permVec p f ψ) ≤ stabRankP p ψ :=
  stabRankP_le_of_map (permLin p f) (fun σ hσ => Or.inr (hf σ hσ)) ψ

theorem stabRankP_permVec_affine_le [Fact p.Prime] {n : ℕ}
    (e : (Fin n → ZMod p) ≃ₗ[ZMod p] (Fin n → ZMod p)) (b : Fin n → ZMod p)
    (ψ : Fin (p ^ n) → ℂ) :
    stabRankP p (permVec p (fun x => e x + b) ψ) ≤ stabRankP p ψ :=
  stabRankP_permVec_le _ (fun _ hσ => hσ.permVec_affine e b) ψ

/-- **An affine bijection of the digit strings preserves the rank.** -/
theorem stabRankP_permVec_affine_eq [Fact p.Prime] {n : ℕ}
    (e : (Fin n → ZMod p) ≃ₗ[ZMod p] (Fin n → ZMod p)) (b : Fin n → ZMod p)
    (ψ : Fin (p ^ n) → ℂ) :
    stabRankP p (permVec p (fun x => e x + b) ψ) = stabRankP p ψ := by
  refine le_antisymm (stabRankP_permVec_affine_le e b ψ) ?_
  have h := stabRankP_permVec_affine_le e.symm (-(e.symm b)) (permVec p (fun x => e x + b) ψ)
  rw [permVec_comp] at h
  have hid : ((fun x => e x + b) ∘ fun x => e.symm x + -(e.symm b)) = id := by
    funext x
    simp
  rwa [hid, permVec_id] at h

/-! ### The gates that are affine bijections -/

/-- `CNOT` with control `c` and target `t ≠ c`: `x_t ↦ x_t + x_c`. -/
def cnotEquiv (p : ℕ) {n : ℕ} (c t : Fin n) (hct : c ≠ t) :
    (Fin n → ZMod p) ≃ₗ[ZMod p] (Fin n → ZMod p) where
  toFun x := x + Pi.single t (x c)
  invFun x := x - Pi.single t (x c)
  map_add' x y := by
    funext i
    simp only [Pi.add_apply, Pi.single_apply]
    split_ifs <;> ring
  map_smul' a x := by
    funext i
    simp only [Pi.smul_apply, Pi.add_apply, Pi.single_apply, smul_eq_mul, RingHom.id_apply]
    split_ifs <;> ring
  left_inv x := by
    funext i
    simp only [Pi.sub_apply, Pi.add_apply, Pi.single_apply, if_neg hct, add_zero]
    split_ifs <;> ring
  right_inv x := by
    funext i
    simp only [Pi.sub_apply, Pi.add_apply, Pi.single_apply, if_neg hct, sub_zero]
    split_ifs <;> ring

theorem cnotEquiv_apply {n : ℕ} (c t : Fin n) (hct : c ≠ t) (x : Fin n → ZMod p) :
    cnotEquiv p c t hct x = x + Pi.single t (x c) := rfl

theorem cnotEquiv_apply_target {n : ℕ} (c t : Fin n) (hct : c ≠ t) (x : Fin n → ZMod p) :
    cnotEquiv p c t hct x t = x t + x c := by
  simp [cnotEquiv_apply]

theorem cnotEquiv_apply_of_ne {n : ℕ} (c t : Fin n) (hct : c ≠ t) (x : Fin n → ZMod p)
    (i : Fin n) (hi : i ≠ t) : cnotEquiv p c t hct x i = x i := by
  simp [cnotEquiv_apply, hi]

/-- Relabeling the wires by a permutation `σ`: `(x ∘ σ)`. -/
def wireEquiv (p : ℕ) {n : ℕ} (σ : Equiv.Perm (Fin n)) :
    (Fin n → ZMod p) ≃ₗ[ZMod p] (Fin n → ZMod p) where
  toFun x := x ∘ σ
  invFun x := x ∘ σ.symm
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
  left_inv x := by
    funext i
    simp
  right_inv x := by
    funext i
    simp

theorem wireEquiv_apply {n : ℕ} (σ : Equiv.Perm (Fin n)) (x : Fin n → ZMod p) (i : Fin n) :
    wireEquiv p σ x i = x (σ i) := rfl

theorem wireEquiv_apply_fun {n : ℕ} (σ : Equiv.Perm (Fin n)) (x : Fin n → ZMod p) :
    wireEquiv p σ x = x ∘ σ := rfl

/-! ### Diagonal phase gates -/

/-- `(phaseVec θ v) x = ζ_D ^ θ x * v x`. -/
noncomputable def phaseVec (p : ℕ) [NeZero p] {n : ℕ} (θ : (Fin n → ZMod p) → ℕ)
    (v : Fin (p ^ n) → ℂ) : Fin (p ^ n) → ℂ :=
  fun idx => zeta p ^ θ (digitsP p n idx) * v idx

noncomputable def phaseLin (p : ℕ) [NeZero p] {n : ℕ} (θ : (Fin n → ZMod p) → ℕ) :
    (Fin (p ^ n) → ℂ) →ₗ[ℂ] (Fin (p ^ n) → ℂ) where
  toFun := phaseVec p θ
  map_add' u v := by
    funext idx
    simp [phaseVec, mul_add]
  map_smul' c v := by
    funext idx
    simp [phaseVec]
    ring

theorem phaseLin_apply [NeZero p] {n : ℕ} (θ : (Fin n → ZMod p) → ℕ) (v : Fin (p ^ n) → ℂ) :
    phaseLin p θ v = phaseVec p θ v := rfl

theorem phaseVec_apply [NeZero p] {n : ℕ} (θ : (Fin n → ZMod p) → ℕ) (v : Fin (p ^ n) → ℂ)
    (x : Fin n → ZMod p) :
    phaseVec p θ v ((digitsP p n).symm x) = zeta p ^ θ x * v ((digitsP p n).symm x) := by
  simp [phaseVec]

/-- `θ` is a stabilizer phase: on every flat it is a constant plus a
    quadratic-linear phase of the flat coordinates, read in `ZMod D`. -/
def IsQuadPhase (p : ℕ) {n : ℕ} (θ : (Fin n → ZMod p) → ℕ) : Prop :=
  ∀ (k : ℕ) (x0 : Fin n → ZMod p) (W : Fin k → Fin n → ZMod p),
    IsPhaseExp p (fun y => ((θ (affinePtP x0 W y) : ℕ) : ZMod (stabPeriod p)))

theorem zeta_pow_eq_of_zmod [NeZero p] {a b : ℕ}
    (h : (a : ZMod (stabPeriod p)) = (b : ZMod (stabPeriod p))) : zeta p ^ a = zeta p ^ b :=
  zeta_pow_eq_of_mod p ((ZMod.natCast_eq_natCast_iff' a b (stabPeriod p)).mp h)

/-- **A stabilizer phase preserves `IsStabP p`**: it is absorbed into `Q`
    and `l`, with a constant `ζ^C` in front. -/
theorem IsStabP.phaseVec [Fact p.Prime] {n : ℕ} {θ : (Fin n → ZMod p) → ℕ}
    (hθ : IsQuadPhase p θ) {v : Fin (p ^ n) → ℂ} (hv : IsStabP p v) :
    IsStabP p (phaseVec p θ v) := by
  obtain ⟨c, k, x0, W, Q, l, hc, hinj, rfl⟩ := hv
  obtain ⟨C, Q', l', hC⟩ := hθ k x0 W
  refine ⟨c * zeta p ^ C.val, k, x0, W, Q + Q', l + l',
    mul_ne_zero hc (pow_ne_zero _ (zeta_ne_zero p)), hinj, ?_⟩
  funext idx
  simp only [StabRank.phaseVec]
  set x := digitsP p n idx with hx
  unfold stabVecP
  rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun y _ => ?_
  by_cases h : x = affinePtP x0 W y
  · rw [if_pos h, if_pos h, h]
    rw [mul_left_comm, ← pow_add, mul_assoc, ← pow_add]
    congr 1
    apply zeta_pow_eq_of_zmod
    push_cast
    rw [show ((θ (affinePtP x0 W y) : ℕ) : ZMod (stabPeriod p)) = C + phaseZ p Q' l' y from hC y,
      natCast_quadPhaseP, natCast_quadPhaseP, phaseZ_add, ZMod.natCast_zmod_val]
    ring
  · rw [if_neg h, if_neg h]
    simp

theorem stabRankP_phaseVec_le [Fact p.Prime] {n : ℕ} {θ : (Fin n → ZMod p) → ℕ}
    (hθ : IsQuadPhase p θ) (ψ : Fin (p ^ n) → ℂ) :
    stabRankP p (phaseVec p θ ψ) ≤ stabRankP p ψ :=
  stabRankP_le_of_map (phaseLin p θ) (fun _ hσ => Or.inr (hσ.phaseVec hθ)) ψ

theorem affinePtP_apply_eq_affineP {n k : ℕ} (x0 : Fin n → ZMod p) (W : Fin k → Fin n → ZMod p)
    (y : Fin k → ZMod p) (j : Fin n) :
    affinePtP x0 W y j = affineP (x0 j) (fun t => W t j) y := by
  simp only [affinePtP, affineP]
  congr 1
  exact Finset.sum_congr rfl fun t _ => mul_comm _ _

/-- The gate `S^m` on wire `j`: the phase `ζ_D ^ (m x_j)`, which for `p = 2`
    is `i ^ (m x_j)`. -/
theorem isQuadPhase_sGate [Fact p.Prime] {n : ℕ} (j : Fin n) (m : ℕ) :
    IsQuadPhase p (fun x => m * (x j).val) := by
  intro k x0 W
  have h : ∀ y : Fin k → ZMod p,
      (((m * ((affinePtP x0 W y) j).val : ℕ)) : ZMod (stabPeriod p))
        = (m : ZMod (stabPeriod p)) * liftD p (affineP (x0 j) (fun t => W t j) y) := by
    intro y
    rw [affinePtP_apply_eq_affineP]
    push_cast
    rfl
  obtain ⟨C, Q', l', hQ⟩ :=
    IsPhaseExp.mul_liftD_affine (p := p) (k := k) (m : ZMod (stabPeriod p)) (x0 j) (fun t => W t j)
  exact ⟨C, Q', l', fun y => by rw [← hQ y]; exact h y⟩

/-- The gate `CZ` on wires `i`, `j`: the phase `ζ_D ^ ((D / p) x_i x_j)`,
    which for `p = 2` is `(-1) ^ (x_i x_j)`. -/
theorem isQuadPhase_czGate [Fact p.Prime] {n : ℕ} (i j : Fin n) :
    IsQuadPhase p (fun x => (stabPeriod p / p) * (x i).val * (x j).val) := by
  intro k x0 W
  have h : ∀ y : Fin k → ZMod p,
      (((stabPeriod p / p) * ((affinePtP x0 W y) i).val * ((affinePtP x0 W y) j).val : ℕ)
          : ZMod (stabPeriod p))
        = qcast p (1 * affineP (x0 i) (fun t => W t i) y * affineP (x0 j) (fun t => W t j) y) := by
    intro y
    rw [one_mul, qcast_mul, affinePtP_apply_eq_affineP, affinePtP_apply_eq_affineP]
    push_cast
    unfold liftD
    ring
  obtain ⟨C, Q', l', hQ⟩ := IsPhaseExp.qcast_mul_affine_affine (p := p) (k := k) 1 (x0 i) (x0 j)
    (fun t => W t i) (fun t => W t j)
  exact ⟨C, Q', l', fun y => by rw [← hQ y]; exact h y⟩

/-! ### Appending a qubit -/

/-- `v ⊗ f` with `f` a one-qudit amplitude on the new last wire. -/
noncomputable def snocQubit (p : ℕ) [NeZero p] {n : ℕ} (f : ZMod p → ℂ)
    (v : Fin (p ^ n) → ℂ) : Fin (p ^ (n + 1)) → ℂ :=
  fun idx => v ((digitsP p n).symm (Fin.init (digitsP p (n + 1) idx)))
    * f (digitsP p (n + 1) idx (Fin.last n))

noncomputable def snocLin (p : ℕ) [NeZero p] {n : ℕ} (f : ZMod p → ℂ) :
    (Fin (p ^ n) → ℂ) →ₗ[ℂ] (Fin (p ^ (n + 1)) → ℂ) where
  toFun := snocQubit p f
  map_add' u v := by
    funext idx
    simp [snocQubit, add_mul]
  map_smul' c v := by
    funext idx
    simp [snocQubit]
    ring

theorem snocLin_apply [NeZero p] {n : ℕ} (f : ZMod p → ℂ) (v : Fin (p ^ n) → ℂ) :
    snocLin p f v = snocQubit p f v := rfl

theorem snocQubit_apply [NeZero p] {n : ℕ} (f : ZMod p → ℂ) (v : Fin (p ^ n) → ℂ)
    (x : Fin n → ZMod p) (a : ZMod p) :
    snocQubit p f v ((digitsP p (n + 1)).symm (Fin.snoc x a)) = v ((digitsP p n).symm x) * f a := by
  simp [snocQubit, Fin.init_snoc, Fin.snoc_last]

/-- Slicing undoes appending. -/
theorem sliceP_snocQubit [NeZero p] {n : ℕ} (f : ZMod p → ℂ) (v : Fin (p ^ n) → ℂ) (a : ZMod p) :
    sliceP p (snocQubit p f v) a = f a • v := by
  funext idx
  simp [sliceP, snocQubit_apply, mul_comm]

theorem snocQubit_eq_tensorP [NeZero p] {n : ℕ} (f : ZMod p → ℂ) (v : Fin (p ^ n) → ℂ) :
    snocQubit p f v = tensorP p v (powVecP p f 1) := by
  funext idx
  simp only [snocQubit, tensorP, powVecP, Fin.prod_univ_one, Equiv.apply_symm_apply]
  have hL : splitLP (n := n) (m := 1) (digitsP p (n + 1) idx) = Fin.init (digitsP p (n + 1) idx) := by
    funext i
    rfl
  have hR : splitRP (n := n) (m := 1) (digitsP p (n + 1) idx) 0
      = digitsP p (n + 1) idx (Fin.last n) := rfl
  rw [hL, hR]

/-- The one-qudit all-ones amplitude `|+⟩ = Σ_a |a⟩` is a stabilizer state. -/
theorem isStabP_powVecP_one_const [Fact p.Prime] :
    IsStabP p (powVecP p (fun _ : ZMod p => (1 : ℂ)) 1) := by
  refine ⟨1, 1, 0, idWP p 1, 0, 0, one_ne_zero, affinePtP_id_injective p 1, ?_⟩
  funext idx
  simp [powVecP, stabVecP_id, quadPhaseP]

/-- The one-qudit point `|a⟩` is a stabilizer state. -/
theorem isStabP_powVecP_one_point [Fact p.Prime] (a : ZMod p) :
    IsStabP p (powVecP p (fun u => if u = a then (1 : ℂ) else 0) 1) := by
  have h : powVecP p (fun u => if u = a then (1 : ℂ) else 0) 1
      = Pi.single ((digitsP p 1).symm fun _ => a) (1 : ℂ) := by
    funext idx
    simp only [powVecP, Fin.prod_univ_one, Pi.single_apply]
    congr 1
    apply propext
    rw [Equiv.eq_symm_apply]
    constructor
    · intro h
      funext i
      rw [Subsingleton.elim i 0, h]
    · intro h
      rw [h]
  rw [h]
  exact isStabP_single p 1 _

theorem IsStabP.snocQubit [Fact p.Prime] {n : ℕ} {v : Fin (p ^ n) → ℂ} (hv : IsStabP p v)
    {f : ZMod p → ℂ} (hf : IsStabP p (powVecP p f 1)) :
    IsStabP p (snocQubit p f v) := by
  rw [snocQubit_eq_tensorP]
  exact hv.tensor hf

/-- **Tensoring with a stabilizer state does not increase the rank.** -/
theorem stabRankP_tensorP_le_of_isStabP [Fact p.Prime] {n m : ℕ} (ψ : Fin (p ^ n) → ℂ)
    {t : Fin (p ^ m) → ℂ} (ht : IsStabP p t) : stabRankP p (tensorP p ψ t) ≤ stabRankP p ψ :=
  le_trans (stabRankP_tensor_le ψ t)
    (le_trans (Nat.mul_le_mul_left _ (stabRankP_le_one_of_isStabP ht)) (by simp))

/-- **Tensoring with a stabilizer state preserves the rank.** -/
theorem stabRankP_tensorP_eq_of_isStabP [Fact p.Prime] {n m : ℕ} (ψ : Fin (p ^ n) → ℂ)
    {t : Fin (p ^ m) → ℂ} (ht : IsStabP p t) : stabRankP p (tensorP p ψ t) = stabRankP p ψ :=
  le_antisymm (stabRankP_tensorP_le_of_isStabP ψ ht) (stabRankP_le_tensorP ψ t ht.ne_zero)

theorem stabRankP_snocQubit_le [Fact p.Prime] {n : ℕ} {f : ZMod p → ℂ}
    (hf : IsStabP p (powVecP p f 1)) (ψ : Fin (p ^ n) → ℂ) :
    stabRankP p (snocQubit p f ψ) ≤ stabRankP p ψ := by
  rw [snocQubit_eq_tensorP]
  exact stabRankP_tensorP_le_of_isStabP ψ hf

theorem stabRankP_snocQubit_eq [Fact p.Prime] {n : ℕ} {f : ZMod p → ℂ}
    (hf : IsStabP p (powVecP p f 1)) (ψ : Fin (p ^ n) → ℂ) :
    stabRankP p (snocQubit p f ψ) = stabRankP p ψ := by
  rw [snocQubit_eq_tensorP]
  exact stabRankP_tensorP_eq_of_isStabP ψ hf

/-! ### The `Z` projector on the last wire -/

/-- `(1 + (-1)^a Z) / 2` on the last qubit, for `p = 2`: keep the strings
    whose last digit is `a`. -/
noncomputable def zProjLast (p : ℕ) [NeZero p] {n : ℕ} (a : ZMod p)
    (v : Fin (p ^ (n + 1)) → ℂ) : Fin (p ^ (n + 1)) → ℂ :=
  fun idx => if digitsP p (n + 1) idx (Fin.last n) = a then v idx else 0

noncomputable def zProjLin (p : ℕ) [NeZero p] {n : ℕ} (a : ZMod p) :
    (Fin (p ^ (n + 1)) → ℂ) →ₗ[ℂ] (Fin (p ^ (n + 1)) → ℂ) where
  toFun := zProjLast p a
  map_add' u v := by
    funext idx
    simp only [zProjLast, Pi.add_apply]
    split_ifs <;> simp
  map_smul' c v := by
    funext idx
    simp only [zProjLast, Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    split_ifs <;> simp

theorem zProjLin_apply [NeZero p] {n : ℕ} (a : ZMod p) (v : Fin (p ^ (n + 1)) → ℂ) :
    zProjLin p a v = zProjLast p a v := rfl

/-- The `Z` projector is the slice tensored with the point `|a⟩`. -/
theorem zProjLast_eq_snocQubit [NeZero p] {n : ℕ} (a : ZMod p) (v : Fin (p ^ (n + 1)) → ℂ) :
    zProjLast p a v = snocQubit p (fun u => if u = a then 1 else 0) (sliceP p v a) := by
  funext idx
  simp only [zProjLast, snocQubit, sliceP, Equiv.apply_symm_apply]
  split_ifs with h
  · rw [mul_one, ← h, Fin.snoc_init_self, Equiv.symm_apply_apply]
  · rw [mul_zero]

theorem IsStabP.zProjLast [Fact p.Prime] {n : ℕ} (a : ZMod p) {v : Fin (p ^ (n + 1)) → ℂ}
    (hv : IsStabP p v) : zProjLast p a v = 0 ∨ IsStabP p (zProjLast p a v) := by
  rw [zProjLast_eq_snocQubit]
  rcases hv.slice a with h | h
  · left
    rw [h]
    funext idx
    simp [StabRank.snocQubit]
  · right
    exact h.snocQubit (isStabP_powVecP_one_point a)

theorem stabRankP_zProjLast_le [Fact p.Prime] {n : ℕ} (a : ZMod p) (ψ : Fin (p ^ (n + 1)) → ℂ) :
    stabRankP p (zProjLast p a ψ) ≤ stabRankP p ψ :=
  stabRankP_le_of_map (zProjLin p a) (fun _ hσ => hσ.zProjLast a) ψ

end StabRank
