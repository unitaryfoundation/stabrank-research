import Projector.Postselect
import Projector.Power
noncomputable section
namespace Projector
open Finset
variable {V : Type} [AddCommGroup V] [Module Bit V]

def consMap (V : Type) [AddCommGroup V] [Module Bit V] (n : ℕ) :
    (V × Bit) × Bits n →ₗ[Bit] V × Bits (n+1) where
  toFun p := (p.1.1,Fin.cons p.1.2 p.2)
  map_add' := by
    intro x y
    apply Prod.ext
    · rfl
    · funext i; cases i using Fin.cases <;> simp
  map_smul' := by
    intro c x
    apply Prod.ext
    · rfl
    · funext i; cases i using Fin.cases <;> simp

lemma ray_sum_bits {k : ℕ} {v : V × Bits k → ℂ} (hv : Ray v) :
    Ray (fun x => ∑ y, v (x,y)) := by
  induction k generalizing V with
  | zero =>
    have eq : (fun x => ∑ y, v (x,y)) = fun x => v (x,0) := by
      funext x
      rw [sum_eq_single_of_mem (0 : Bits 0) (mem_univ _)]
      intro y _ h; exact (h (Subsingleton.elim _ _)).elim
    rw [eq]
    exact ray_linear hv (LinearMap.inl _ _ _)
  | succ k ih =>
    have hh := ray_sum_bit (ih (ray_linear hv (consMap V k)))
    convert hh using 1
    funext x
    rw [← Equiv.sum_comp (Fin.consEquiv (fun _ : Fin (k+1) => Bit)) (fun y => v (x,y)),
      Fintype.sum_prod_type]
    rfl

lemma ray_prod {I : Type} (s : Finset I) (f : I → V → ℂ) (h : ∀ i, Ray (f i)) :
    Ray (fun x => ∏ i ∈ s, f i x) := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    simp only [prod_empty]
    exact ⟨⊤,0,1,fun _ => 0,⟨0,by simp⟩,by simp⟩
  | @insert i s hi ih =>
    simp only [prod_insert hi]
    exact ray_product (h i) ih

lemma Span.sum_bits {k R : ℕ} {v : V × Bits k → ℂ} (hv : Span v R) :
    Span (fun x => ∑ y, v (x,y)) R := by
  obtain ⟨u,hu,rfl⟩ := hv
  refine ⟨fun i x => ∑ y, u i (x,y), fun i => ray_sum_bits (hu i),?_⟩
  funext x
  simp only [Finset.sum_apply]
  rw [sum_comm]

lemma Span.phase {R : ℕ} {v w : V → ℂ} (hv : Span v R) (hw : Ray w) :
    Span (fun x => w x*v x) R := by
  obtain ⟨u,hu,rfl⟩ := hv
  refine ⟨fun i x => w x*u i x,fun i => ray_product hw (hu i),?_⟩
  funext x
  simp [Finset.sum_apply, mul_sum]

end Projector
