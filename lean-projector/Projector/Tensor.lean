import Projector.Rays
import Projector.Branch
noncomputable section
namespace Projector
open Finset
open scoped ComplexConjugate
variable {V W Z : Type} [AddCommGroup V] [Module Bit V]
  [AddCommGroup W] [Module Bit W] [AddCommGroup Z] [Module Bit Z]

def Span (v : V → ℂ) (R : ℕ) :=
  ∃ u : Fin R → V → ℂ, (∀ i, Ray (u i)) ∧ ∑ i, u i = v

lemma Span.scale {v : V → ℂ} {R : ℕ} (h : Span v R) (c : ℂ) :
    Span (fun x => c*v x) R := by
  obtain ⟨u,hu,rfl⟩ := h
  refine ⟨fun i x => c*u i x,fun i => ray_scale (hu i) c,?_⟩
  funext x
  simp [Finset.sum_apply,mul_sum]

lemma Span.pull {v : V → ℂ} {R : ℕ} (h : Span v R) (A : W →ₗ[Bit] V) (b : V) :
    Span (fun x => v (A x+b)) R := by
  obtain ⟨u,hu,rfl⟩ := h
  refine ⟨fun i x => u i (A x+b),fun i => ray_affine (hu i) A b,?_⟩
  funext x
  simp [Finset.sum_apply]

def tensor (L : Z ≃ₗ[Bit] V × W) (v : V → ℂ) (w : W → ℂ) (z : Z) :=
  v (L z).1 * w (L z).2

lemma Span.tensor {v : V → ℂ} {w : W → ℂ} {R S : ℕ}
    (hv : Span v R) (hw : Span w S) (L : Z ≃ₗ[Bit] V × W) :
    Span (Projector.tensor L v w) (R*S) := by
  obtain ⟨a,ha,rfl⟩ := hv
  obtain ⟨b,hb,rfl⟩ := hw
  let f := fun t : Fin R × Fin S => Projector.tensor L (a t.1) (b t.2)
  refine ⟨fun i => f (finProdFinEquiv.symm i),?_,?_⟩
  · intro i
    exact ray_product (ray_linear (ha _) ((LinearMap.fst _ _ _).comp L.toLinearMap))
      (ray_linear (hb _) ((LinearMap.snd _ _ _).comp L.toLinearMap))
  · rw [Equiv.sum_comp, Fintype.sum_prod_type]
    funext z
    simp only [f, Projector.tensor, Finset.sum_apply]
    rw [Finset.sum_mul]
    simp_rw [mul_sum]

variable [Fintype V] [Fintype W] [Fintype Z]
omit [AddCommGroup V] [Module Bit V] in
lemma norm_nonneg' (v : V → ℂ) : 0 ≤ sqNorm v :=
  sum_nonneg fun _ _ => Complex.normSq_nonneg _

omit [AddCommGroup V] [Module Bit V] in
lemma eq_zero_of_norm {v : V → ℂ} (h : sqNorm v ≤ 0) : v = 0 := by
  funext x
  apply Complex.normSq_eq_zero.mp
  exact le_antisymm ((single_le_sum (f := fun i => Complex.normSq (v i))
    (fun _ _ => Complex.normSq_nonneg _) (mem_univ x)).trans h) (Complex.normSq_nonneg _)

lemma span_exact {v : V → ℂ} {R : ℕ} (h : Budget v 0 R) : Span v R := by
  obtain ⟨u,hu,he⟩ := h
  rw [zero_pow (by decide : 2 ≠ 0)] at he
  exact ⟨u,hu,sub_eq_zero.mp (eq_zero_of_norm he)⟩

lemma Span.budget {v w : V → ℂ} {R : ℕ} {e : ℝ} (h : Span w R)
    (he : sqNorm (w-v) ≤ e^2) : Budget v e R := by
  obtain ⟨u,hu,rfl⟩ := h
  exact ⟨u,hu,he⟩

lemma norm_tensor (L : Z ≃ₗ[Bit] V × W) (v : V → ℂ) (w : W → ℂ) :
    sqNorm (tensor L v w) = sqNorm v * sqNorm w := by
  have he := Equiv.sum_comp L.toEquiv (fun x => Complex.normSq (v x.1*w x.2))
  rw [Fintype.sum_prod_type] at he
  unfold sqNorm tensor
  simp only [LinearEquiv.coe_toEquiv] at he
  rw [he, sum_mul]
  simp_rw [Complex.normSq_mul, mul_sum]

lemma fidelity_tensor (L : Z ≃ₗ[Bit] V × W) (u v : V → ℂ) (w x : W → ℂ) :
    fidelity (tensor L u w) (tensor L v x) = fidelity u v * fidelity w x := by
  have hh : ∑ z, tensor L u w z * conj (tensor L v x z) =
      (∑ i, u i*conj (v i))*(∑ j, w j*conj (x j)) := by
    rw [sum_mul]
    simp_rw [mul_sum]
    rw [← Fintype.sum_prod_type (fun t : V × W => (u t.1*conj (v t.1))*(w t.2*conj (x t.2)))]
    apply Fintype.sum_equiv L.toEquiv
    intro z
    simp only [tensor, LinearEquiv.coe_toEquiv, map_mul]
    ring
  unfold fidelity
  rw [hh, norm_tensor, Complex.normSq_mul, div_mul_div_comm]

omit [AddCommGroup V] [Module Bit V] in
lemma norm_scale (v : V → ℂ) (c : ℂ) :
    sqNorm (fun i => c*v i) = Complex.normSq c * sqNorm v := by
  simp [sqNorm,Complex.normSq_mul,mul_sum]

lemma drop_right (L : Z ≃ₗ[Bit] V × W) {v : V → ℂ} {w : W → ℂ}
    {R : ℕ} {δ : ℝ} (hw : sqNorm w = 1) (h : Budget (tensor L v w) δ R) :
    Budget v δ R := by
  obtain ⟨u,hu,he⟩ := h
  let f := ∑ i, u i
  have hf : Span f R := ⟨u,hu,rfl⟩
  let b := fun y x => (f - tensor L v w) (L.symm (x,y))
  have hs : ∑ y, sqNorm (b y) = sqNorm (f-tensor L v w) := by
    unfold sqNorm b
    rw [sum_comm, ← Fintype.sum_prod_type
      (fun z : V × W => Complex.normSq ((f-tensor L v w) (L.symm z)))]
    exact Equiv.sum_comp L.symm.toEquiv (fun z => Complex.normSq ((f-tensor L v w) z))
  have hn : ∑ y, Complex.normSq (w y) = 1 := hw
  obtain ⟨y,hy,hb⟩ := select_branch (fun y => Complex.normSq (w y)) (fun y => sqNorm (b y))
    (fun y => norm_nonneg' _) (by rw [hn]; norm_num) (sq_nonneg δ)
    (by rw [hn, mul_one, hs]; exact he)
  have hy' := Complex.normSq_pos.mp hy
  have hh := (hf.pull (L.symm.toLinearMap.comp (LinearMap.inl Bit V W)) (L.symm (0,y))).scale (w y)⁻¹
  apply hh.budget
  have eq : (fun x => (w y)⁻¹*f ((L.symm.toLinearMap.comp (LinearMap.inl Bit V W)) x +
        L.symm (0,y))) - v = fun x => (w y)⁻¹*b y x := by
    funext x
    change (w y)⁻¹ * f (L.symm (x,0)+L.symm (0,y)) - v x = _
    rw [← map_add]
    simp [b,tensor]
    field_simp
  rw [eq, norm_scale, map_inv₀, inv_mul_le_iff₀ hy, mul_comm]
  exact hb

end Projector
