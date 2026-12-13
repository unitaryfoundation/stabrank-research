import Projector.Packed
noncomputable section
namespace Projector
open Finset
variable {n : ℕ} {A B : Type} [Field A] [Algebra Bit A] [Field B] [Algebra Bit B]

structure Products (A : Type) [Field A] [Algebra Bit A] (n : ℕ) where
  f : Fin n → A →ₗ[Bit] Bit
  g : Fin n → A →ₗ[Bit] Bit
  v : Fin n → A
  valid : ∀ x y, x*y = ∑ i, (f i x*g i y) • v i

def oneProduct : Products Bit 1 where
  f := fun _ => LinearMap.id
  g := fun _ => LinearMap.id
  v := fun _ => 1
  valid := by intros; simp

/-- Coordinates in a two-dimensional extension. -/
structure QuadraticBasis (A B : Type) [Field A] [Algebra Bit A] [Field B] [Algebra Bit B] where
  inc : A →ₐ[Bit] B
  X : B
  lo : B →ₗ[Bit] A
  hi : B →ₗ[Bit] A
  expand : ∀ x, x = inc (lo x) + inc (hi x)*X

def stepProducts (Q : QuadraticBasis A B) (H : Products A n) : Products B (3*n) := by
  let L : Fin 3 → B →ₗ[Bit] A := ![Q.lo,Q.hi,Q.lo+Q.hi]
  let d : Fin 3 → B := ![1-Q.X,Q.X^2-Q.X,Q.X]
  let split : Fin (3*n) ≃ Fin 3 × Fin n := finProdFinEquiv.symm
  refine ⟨fun i => (H.f (split i).2).comp (L (split i).1),
    fun i => (H.g (split i).2).comp (L (split i).1),
    fun i => Q.inc (H.v (split i).2) * d (split i).1,?_⟩
  intro x y
  let term := fun p : Fin 3 × Fin n =>
    (H.f p.2 (L p.1 x)*H.g p.2 (L p.1 y)) • (Q.inc (H.v p.2) * d p.1)
  change x*y = ∑ i, term (split i)
  rw [Equiv.sum_comp split term,Fintype.sum_prod_type]
  have hi (i : Fin 3) : (∑ j, term (i,j)) = Q.inc (L i x * L i y) * d i := by
    rw [H.valid,map_sum,sum_mul]
    simp only [term,map_smul,smul_mul_assoc]
  simp_rw [hi]
  rw [Fin.sum_univ_three]
  change x*y = Q.inc (Q.lo x*Q.lo y)*(1-Q.X) +
    Q.inc (Q.hi x*Q.hi y)*(Q.X^2-Q.X) +
    Q.inc ((Q.lo x+Q.hi x)*(Q.lo y+Q.hi y))*Q.X
  simp only [map_add,map_mul]
  calc
    x*y = (Q.inc (Q.lo x)+Q.inc (Q.hi x)*Q.X) *
        (Q.inc (Q.lo y)+Q.inc (Q.hi y)*Q.X) := congrArg₂ (· * ·) (Q.expand x) (Q.expand y)
    _ = _ := by ring

def forms_of_products (outBit : B →ₗ[Bit] Bit) (H : Products B 27) : ProductForms outBit where
  f := H.f
  g := H.g
  h := fun i => outBit.comp (LinearMap.mul Bit B (H.v i))
  valid := by
    intro x y z
    rw [H.valid x y,sum_mul,map_sum]
    apply sum_congr rfl
    intro j _
    rw [smul_mul_assoc,map_smul,smul_eq_mul,mul_comm]
    rfl

def three_steps {C : Type} [Field C] [Algebra Bit C]
    (outBit : C →ₗ[Bit] Bit) (Q₁ : QuadraticBasis Bit A)
    (Q₂ : QuadraticBasis A B) (Q₃ : QuadraticBasis B C) : ProductForms outBit :=
  forms_of_products outBit (stepProducts Q₃ (stepProducts Q₂ (stepProducts Q₁ oneProduct)))

end Projector
