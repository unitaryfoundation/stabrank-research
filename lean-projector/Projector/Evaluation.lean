import Projector.Sampling
import Projector.Branch
noncomputable section
namespace Projector
open Finset
variable {K B S : Type} [Field K] [Fintype B] [DecidableEq B] [Fintype S]

omit [DecidableEq B] in
/-- RR gives injectivity on the space of triple products at transmitted
places. A linear left inverse gives all weights simultaneously. -/
theorem evaluation_weights {V : Type} [AddCommGroup V] [Module K V]
    (out : V →ₗ[K] (B → K)) (res : V →ₗ[K] (S → K))
    (hi : Function.Injective out) :
    ∃ σ : B → K, ∀ v, ∑ j, σ j * out v j = ∑ i, res v i := by
  obtain ⟨L,hL⟩ := out.exists_leftInverse_of_injective (LinearMap.ker_eq_bot.mpr hi)
  let F : (B → K) →ₗ[K] K :=
    { toFun := fun x => ∑ i, res (L x) i
      map_add' := by intros; simp [sum_add_distrib]
      map_smul' := by intros; simp [mul_sum] }
  refine ⟨fun j => F (Pi.basisFun K B j),?_⟩
  intro v
  have he := congrArg F ((Pi.basisFun K B).sum_repr (out v))
  simp only [map_sum, map_smul, smul_eq_mul, Pi.basisFun_repr] at he
  have hx : L (out v) = v := DFunLike.congr_fun hL v
  simp_rw [mul_comm (F _)]
  rw [he]
  change ∑ i, res (L (out v)) i = _
  rw [hx]

omit [Fintype B] [Fintype S] in
theorem kernel_separates {V : Type} [AddCommGroup V] [Module K V]
    (out : V →ₗ[K] (B → K)) (res : V →ₗ[K] (S → K)) (t : ℕ)
    (onto : ∀ s : Finset B, s.card ≤ t → ∀ x : S → K, ∀ y : B → K,
      ∃ v, res v = x ∧ ∀ j ∈ s, out v j = y j) :
    Separates (out '' (LinearMap.ker res : Set V)) t := by
  intro s hs i _
  obtain ⟨v,hv,he⟩ := onto s hs 0 (fun j => if j = i then 1 else 0)
  exact ⟨out v,⟨v,hv,rfl⟩,he⟩

/-- For fixed first multiplier a, the third multiplier is a permutation
of the second. Zero-weight coordinates can use arbitrary dummy units. -/
def thirdPerm (σ a : B → Kˣ) : Equiv.Perm (B → Kˣ) where
  toFun b j := σ j / (a j * b j)
  invFun c j := σ j / (a j * c j)
  left_inv := by
    intro b; funext j
    apply Units.ext
    simp only [Units.val_div_eq_div_val, Units.val_mul]
    field_simp
  right_inv := by
    intro c; funext j
    apply Units.ext
    simp only [Units.val_div_eq_div_val, Units.val_mul]
    field_simp

omit [Fintype B] [DecidableEq B] in
theorem phase_preserved (σ a b : B → Kˣ) (x y z : B → K) (j : B) :
    ((a j:K)*x j)*((b j:K)*y j)*(((thirdPerm σ a b j):K)*z j) =
      (σ j:K)*x j*y j*z j := by
  change _ * _ * (((σ j / (a j * b j) : Kˣ) : K)*z j) = _
  simp only [Units.val_div_eq_div_val, Units.val_mul]
  field_simp

lemma third_marginal [Fintype Kˣ] (σ : B → Kˣ) (f : (B → Kˣ) → ℝ) :
    ∑ a : B → Kˣ, ∑ b : B → Kˣ, f (thirdPerm σ a b) =
      (Fintype.card (B → Kˣ) : ℝ) * ∑ c, f c := by
  have hp (a : B → Kˣ) := Equiv.sum_comp (thirdPerm σ a) f
  simp [hp]

omit [DecidableEq B] in
/-- Fourier cancellation on the kernel is exact, with no bound on
the size of the error coefficients. -/
lemma kernel_average (U : Submodule K (B → K)) [Fintype U]
    (L : K →+ ZMod 2) (hl : ∃ x, L x ≠ 0) (c : B → K)
    (hbad : ¬ ∀ w ∈ (U : Set (B → K)), ∑ i, c i*w i = 0) :
    ∑ w : U, (if L (∑ i, c i*w.val i) = 0 then (1:ℂ) else -1) = 0 := by
  have h : ¬ ∀ w ∈ (U : Set (B → K)), L (∑ i, c i*w i) = 0 :=
    fun h => hbad (annihilator (U := (U : Set (B → K)))
      (fun w hw a => U.smul_mem a hw) hl c h)
  push Not at h
  obtain ⟨w,hw,hne⟩ := h
  apply cancel_sign _ (⟨w,hw⟩ : U)
  intro x
  simp only [Submodule.coe_add, Pi.add_apply, mul_add, sum_add_distrib, map_add]
  have toggle := (by decide : ∀ p q : ZMod 2, q ≠ 0 → (p+q = 0 ↔ p ≠ 0))
    (L (∑ i, c i*x.val i)) _ hne
  rw [if_congr toggle rfl rfl]
  by_cases hh : L (∑ i, c i*x.val i) = 0
  · rw [if_neg (not_not.mpr hh), if_pos hh]
  · rw [if_pos hh, if_neg hh, neg_neg]

end Projector
