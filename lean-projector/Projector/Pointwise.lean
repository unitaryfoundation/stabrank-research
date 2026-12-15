import Projector.Registers
noncomputable section
namespace Projector
open Finset
variable {P : ℕ} {K : Type} [Field K] [Algebra Bit K]

structure ProductForms (outBit : K →ₗ[Bit] Bit) where
  f : Fin 27 → K →ₗ[Bit] Bit
  g : Fin 27 → K →ₗ[Bit] Bit
  h : Fin 27 → K →ₗ[Bit] Bit
  valid : ∀ x y z, ∑ j, h j z * (f j x * g j y) = outBit (x*y*z)

open scoped Classical in
def activate (σ : Fin P → K) (j : Fin P) : Kˣ :=
  if h : σ j = 0 then 1 else Units.mk0 _ h

open scoped Classical in
def regForms (σ : Fin P → K) (f : Fin 27 → K →ₗ[Bit] Bit) (i : Fin 3) :
    FieldBlocks K P →ₗ[Bit] Bits (27*P) where
  toFun x l := let q : Fin 27 × Fin P := finProdFinEquiv.symm l
               if σ q.2 = 0 then 0 else f q.1 (x i q.2)
  map_add' := by
    intro x y; funext l; dsimp; split <;> simp
  map_smul' := by
    intro c x; funext l; dsimp; split <;> simp

open scoped Classical in
lemma reg_eq (σ : Fin P → K) (f : Fin 27 → K →ₗ[Bit] Bit) (i : Fin 3)
    (x : FieldBlocks K P) (a : Fin 27) (j : Fin P) :
    regForms σ f i x (finProdFinEquiv (a,j)) =
      if σ j = 0 then 0 else f a (x i j) := by
  simp only [regForms,LinearMap.coe_mk,AddHom.coe_mk,Equiv.symm_apply_apply]

variable {outBit : K →ₗ[Bit] Bit}
def gates (σ : Fin P → K) (H : ProductForms outBit) :
    FieldBlocks K P →ₗ[Bit] Triple (27*P) :=
  ((regForms σ H.f 0).prod (regForms σ H.g 1)).prod (regForms σ H.h 2)

lemma gates_correct (σ : Fin P → K) (H : ProductForms outBit) (x : FieldBlocks K P)
    (w : Draws K P) :
    cubic (gates σ H (maskMap (activate σ) w x)) =
      outBit (∑ j, σ j * x 0 j * x 1 j * x 2 j) := by
  classical
  let y := maskMap (activate σ) w x
  let f := fun l => regForms σ H.h 2 y l *
    (regForms σ H.f 0 y l * regForms σ H.g 1 y l)
  change ∑ l, f l = _
  rw [← Equiv.sum_comp (finProdFinEquiv (m:=27) (n:=P)) f,Fintype.sum_prod_type,
    sum_comm,map_sum]
  apply sum_congr rfl
  intro j _
  by_cases h : σ j = 0
  · simp only [f,reg_eq]; simp [h]
  · have he : (activate σ j : K) = σ j := by simp [activate,h]
    have hh : y 0 j*y 1 j*y 2 j = σ j*x 0 j*x 1 j*x 2 j := by
      exact (phase_preserved (activate σ) w.1 w.2 (x 0) (x 1) (x 2) j).trans (by rw [he])
    rw [← hh,← H.valid]
    simp only [f,reg_eq]; simp [h]

end Projector
