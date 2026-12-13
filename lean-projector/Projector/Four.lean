import Projector.FourNorm
import Projector.Transfer
noncomputable section
namespace Projector
variable {k R : ℕ}

lemma coeff_ray (w : Bits k) :
    Ray (fun p : Triple k × Bits k => coeff w p.1 p.2) := by
  let A := LinearMap.fst Bit (Triple k) (Bits k)
  let B := LinearMap.snd Bit (Triple k) (Bits k)
  let C := (LinearMap.fst Bit (Pair k) (Bits k)).comp A
  let X := (LinearMap.fst Bit (Bits k) (Bits k)).comp C
  let Y := (LinearMap.snd Bit (Bits k) (Bits k)).comp C
  let Z := (LinearMap.snd Bit (Pair k) (Bits k)).comp A
  apply ray_prod Finset.univ (fun i (p : Triple k × Bits k) =>
    gate (w i) (p.1.1.1 i) (p.1.1.2 i) (p.1.2 i) (p.2 i))
  intro i
  let L : Bits k →ₗ[Bit] Bit := LinearMap.proj i
  exact ray_product (ray_product
    (ray_product (ray_linear (phase_bit 3) (L.comp (B+X)))
      (ray_linear (phase_bit 3) (L.comp (B+Y))))
    (ray_linear (phase_bit 1) (w i • L.comp (B+X+Y))))
    (ray_linear (phase_bit 3) (L.comp (B+Z)))

lemma span4 (w : Bits k) {v : Bits (4*k) → ℂ} (hv : Span v R) : Span (K4 w v) R := by
  let L := (blocks k).symm.toLinearMap
  have hh := hv.pull (L.comp (layout k)) (L ((0,0),(0,w)))
  have ht := (hh.phase (coeff_ray w)).sum_bits
  simp only [LinearMap.comp_apply, ← map_add] at ht
  exact ht

theorem exact_four {δ : ℝ} (hb : Budget (T (4*k)) δ R) :
    Budget (CCZ k) δ R := by
  obtain ⟨u,hu,he⟩ := hb
  let f := ∑ i, u i
  have hf : Span f R := ⟨u,hu,rfl⟩
  let err := fun w : Bits k => K4 w (f-T (4*k))
  have hi : ∑ w, sqNorm (err w) ≤ δ^2 * ∑ w : Bits k, Complex.normSq (gamma4 w) := by
    unfold err
    rw [norm4, gamma_mass,mul_comm (δ^2)]
    exact mul_le_mul_of_nonneg_left he (by positivity)
  obtain ⟨w,hp,herr⟩ := select_branch (fun w : Bits k => Complex.normSq (gamma4 w))
    (fun w => sqNorm (err w)) (fun w => norm_nonneg' _)
    (by rw [gamma_mass]; positivity) (sq_nonneg δ) hi
  have hh := (span4 w hf).scale (gamma4 w)⁻¹
  apply hh.budget
  have hm : gamma4 w ≠ 0 := Complex.normSq_pos.mp hp
  have eq : (fun x => (gamma4 w)⁻¹*K4 w f x) - CCZ k =
      fun x => (gamma4 w)⁻¹ * err w x := by
    funext x
    simp [err,sub4,ideal4,mul_sub,hm]
  rw [eq,norm_scale,map_inv₀,inv_mul_le_iff₀ hp,mul_comm]
  exact herr

theorem four_T : FourT := by
  intro m R δ h
  have cut (a b : ℕ) (hab : a ≤ b) (hb : Budget (T b) δ R) :
      Budget (T a) δ R := by
    obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le hab
    have hh : T (a+n) = tensor (bitSplit a n) (T a) (T n) := by
      funext x
      unfold T tensor
      rw [Fin.prod_univ_add]
      rfl
    rw [hh] at hb
    exact drop_right _ (norm_T n) hb
  exact exact_four (cut _ m (by omega) h)

end Projector
