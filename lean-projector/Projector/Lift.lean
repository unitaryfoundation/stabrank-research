import Projector.Packed
noncomputable section
namespace Projector
open Finset
variable {P r s t : ℕ} {K : Type} [Field K] [Algebra Bit K] [Finite K] [Fintype Kˣ]
  {V : Type} [AddCommGroup V] [Module K V] [Module Bit V] [IsScalarTower Bit K V] [Finite V]

def regs (r : ℕ) : Triple r →ₗ[Bit] (Fin 3 → Bits r) where
  toFun x := ![x.1.1,x.1.2,x.2]
  map_add' := by intros; funext i; fin_cases i <;> rfl
  map_smul' := by intros; funext i; fin_cases i <;> rfl

theorem lift_circuit (outBit : K →ₗ[Bit] Bit) (D : Diagonal outBit)
    (H : ProductForms outBit) (hn : Fintype.card Kˣ = 255)
    (hr : r ≤ s*4) (out : V →ₗ[K] (Fin P → K)) (res : V →ₗ[K] (Fin s → K))
    (onto : ∀ a : Finset (Fin P), a.card ≤ t → ∀ x : Fin s → K, ∀ y : Fin P → K,
      ∃ v, res v = x ∧ ∀ j ∈ a, out v j = y j)
    (σ : Fin P → K)
    (prod : ∀ x y z, ∑ j, σ j * out x j * out y j * out z j =
      ∑ i, res x i * res y i * res z i) :
    PhaseCircuit P r t := by
  classical
  have hs : Function.Surjective res := by
    intro x
    obtain ⟨v,hv,_⟩ := onto ∅ (by simp) x 0
    exact ⟨v,hv⟩
  obtain ⟨sec,hsec⟩ := res.exists_rightInverse_of_surjective (LinearMap.range_eq_top.mpr hs)
  let U := LinearMap.ker res
  let b := Module.finrank Bit (Fin 3 → U)
  let masks : Bits b ≃ₗ[Bit] (Fin 3 → U) := (Module.finBasis Bit (Fin 3 → U)).equivFun.symm
  let lift : Triple r × Bits b →ₗ[Bit] (Fin 3 → V) :=
    { toFun := fun p i => sec (packBits D r s (regs r p.1 i)) + (masks p.2 i).val
      map_add' := by intros; funext i; simp; abel
      map_smul' := by intros; funext i; simp [smul_add] }
  let E : Triple r × Bits b →ₗ[Bit] FieldBlocks K P :=
    { toFun := fun p i => out (lift p i)
      map_add' := by intros; funext i; simp
      map_smul' := by intros; funext i; simp }
  have he (x : Triple r) (y : Bits b) (i : Fin 3) :
      res (lift (x,y) i) = packBits D r s (regs r x i) := by
    change res (sec _ + (masks y i).val) = _
    rw [map_add,show res (masks y i).val = 0 from (masks y i).property,add_zero]
    exact DFunLike.congr_fun hsec _
  have hl : ∃ v, outBit v ≠ 0 := ⟨D.e 0*D.e 0*D.e 0,by rw [D.valid]; simp⟩
  apply register_circuit outBit hl hn (activate σ) (gates σ H) E _
    (out '' (U : Set V)) (kernel_separates out res t onto)
  · rintro _ ⟨v,hv,rfl⟩ a
    exact ⟨a • v,U.smul_mem a hv, by rw [map_smul]; rfl⟩
  · rintro i _ ⟨v,hv,rfl⟩
    refine ⟨masks.symm (Pi.single i (⟨v,hv⟩ : U)),?_⟩
    funext j
    by_cases h : j = i
    · subst j; simp [E,lift]
    · simp [E,lift,h]
  · intro w x y
    rw [gates_correct]
    change outBit (∑ j, σ j * out (lift (x,y) 0) j * out (lift (x,y) 1) j *
      out (lift (x,y) 2) j) = _
    rw [prod]
    simp_rw [he]
    exact packed_all D hr x

end Projector
