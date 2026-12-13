import Projector.Circuit
noncomputable section
namespace Projector
open Finset
variable {P : ℕ} {K : Type} [Field K] [Algebra Bit K] [Finite K]

/-- Every binary form on one block has field coefficients, for any
nonzero choice of the output bit. -/
lemma block_dual (outBit : K →ₗ[Bit] Bit) (hl : ∃ v, outBit v ≠ 0)
    (f : (Fin P → K) →ₗ[Bit] Bit) :
    ∃ β : Fin P → K, ∀ x, f x = outBit (∑ j, β j * x j) := by
  let A : (Fin P → K) →ₗ[Bit] ((Fin P → K) →ₗ[Bit] Bit) :=
    { toFun := fun β =>
        { toFun := fun x => outBit (∑ j, β j*x j)
          map_add' := by intros; simp [mul_add,sum_add_distrib]
          map_smul' := by intros; simp [← smul_sum] }
      map_add' := by intros; ext; simp [add_mul,sum_add_distrib]
      map_smul' := by intros; ext; simp [← smul_sum] }
  have hi : Function.Injective A := by
    apply (injective_iff_map_eq_zero _).mpr
    intro β h
    funext j
    by_contra hn
    obtain ⟨v,hv⟩ := hl
    have hh := DFunLike.congr_fun h (Pi.single j (v / β j))
    change outBit (∑ i, β i*(Pi.single j (v/β j) : Fin P → K) i) = 0 at hh
    simp only [Pi.zero_apply] at hn
    simp [Pi.single_apply,mul_ite] at hh
    rw [mul_div_cancel₀ _ hn] at hh
    exact hv hh
  have he : Module.finrank Bit (Fin P → K) =
      Module.finrank Bit ((Fin P → K) →ₗ[Bit] Bit) := by
    rw [Module.finrank_linearMap,Module.finrank_self,mul_one]
  obtain ⟨β,hβ⟩ := (LinearMap.injective_iff_surjective_of_finrank_eq_finrank he).mp hi f
  exact ⟨β,fun x => DFunLike.congr_fun hβ.symm x⟩

abbrev FieldBlocks (K : Type) (P : ℕ) := Fin 3 → Fin P → K

omit [Finite K] in
lemma find_register (f : FieldBlocks K P →ₗ[Bit] Bit) (h : ∃ x, f x ≠ 0) :
    ∃ i : Fin 3, ∃ y : Fin P → K, f (Pi.single i y) ≠ 0 := by
  by_contra! hh
  obtain ⟨x,hx⟩ := h
  have he : ∑ i, Pi.single i (x i) = x := by
    funext j
    simp [Finset.sum_apply,Pi.single_apply]
  apply hx
  rw [← he,map_sum]
  exact sum_eq_zero (fun i _ => hh i _)

end Projector
