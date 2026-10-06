/-
The spanning number of a subspace (shared by `Dicke/Span/` and
`Dicke/Lift/`).

For a subspace `U` of the `n`-qudit space `Fin (p ^ n) → ℂ`, `stabRankSub p U`
is the least cardinality of a finite set `D` of stabilizer states
(`IsStabP p`) whose span contains `U`; this is `χ(U)` of the paper
(Section `sec:spanning`, Appendix `app:conventions`). The module is kept
minimal: the definition, its agreement with `stabRankP p` on a line
(`stabRankSub_span_singleton`), monotonicity under inclusion
(`stabRankSub_mono`), the bound `χ(ψ) ≤ χ(U)` for `ψ ∈ U`
(`stabRankP_le_stabRankSub`), and the dimension lower bound
`finrank U ≤ χ(U)` (`finrank_le_stabRankSub`).
-/
import LeanProofs.Stabilizer.IsStabP
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Basic

namespace StabRank

open Stabilizer

variable {p : ℕ} [Fact p.Prime]

/-- The cardinalities of the finite sets of stabilizer states whose span
    contains `U`. -/
def spanCards (p : ℕ) [Fact p.Prime] {n : ℕ} (U : Submodule ℂ (Fin (p ^ n) → ℂ)) : Set ℕ :=
  { k | ∃ D : Finset (Fin (p ^ n) → ℂ), D.card = k ∧ (∀ σ ∈ D, IsStabP p σ) ∧
      U ≤ Submodule.span ℂ (D : Set (Fin (p ^ n) → ℂ)) }

/-- **The spanning number** `χ(U)` of a subspace `U`: the least number of
    stabilizer states whose span contains `U`. -/
noncomputable def stabRankSub (p : ℕ) [Fact p.Prime] {n : ℕ}
    (U : Submodule ℂ (Fin (p ^ n) → ℂ)) : ℕ :=
  sInf (spanCards p U)

omit [Fact p.Prime] in
/-- Every vector lies in the span of the computational basis. -/
theorem mem_span_singles {n : ℕ} (ψ : Fin (p ^ n) → ℂ) :
    ψ ∈ Submodule.span ℂ
      (((Finset.univ : Finset (Fin (p ^ n))).image
        fun idx => (Pi.single idx (1 : ℂ) : Fin (p ^ n) → ℂ) : Finset _) : Set _) := by
  classical
  have hψ : ψ = ∑ idx : Fin (p ^ n), ψ idx • (Pi.single idx (1 : ℂ) : Fin (p ^ n) → ℂ) := by
    funext j
    simp [Finset.sum_apply, Pi.single_apply]
  rw [hψ]
  refine Submodule.sum_mem _ (fun idx _ => Submodule.smul_mem _ _ (Submodule.subset_span ?_))
  simp only [Finset.coe_image, Finset.coe_univ, Set.image_univ, Set.mem_range]
  exact ⟨idx, rfl⟩

/-- The computational basis spans every subspace, so `spanCards` is nonempty. -/
theorem spanCards_nonempty {n : ℕ} (U : Submodule ℂ (Fin (p ^ n) → ℂ)) :
    (spanCards p U).Nonempty := by
  classical
  refine ⟨_, (Finset.univ : Finset (Fin (p ^ n))).image
      (fun idx => (Pi.single idx (1 : ℂ) : Fin (p ^ n) → ℂ)), rfl, ?_, ?_⟩
  · intro σ hσ
    obtain ⟨idx, _, rfl⟩ := Finset.mem_image.mp hσ
    exact isStabP_single p n idx
  · intro ψ _
    exact mem_span_singles ψ

/-- A spanning set of stabilizer states bounds the spanning number. -/
theorem stabRankSub_le_of_span {n : ℕ} {U : Submodule ℂ (Fin (p ^ n) → ℂ)}
    {D : Finset (Fin (p ^ n) → ℂ)} (hD : ∀ σ ∈ D, IsStabP p σ)
    (hU : U ≤ Submodule.span ℂ (D : Set (Fin (p ^ n) → ℂ))) :
    stabRankSub p U ≤ D.card :=
  Nat.sInf_le ⟨D, rfl, hD, hU⟩

/-- An optimal spanning set exists. -/
theorem exists_span_of_stabRankSub {n : ℕ} (U : Submodule ℂ (Fin (p ^ n) → ℂ)) :
    ∃ D : Finset (Fin (p ^ n) → ℂ), D.card = stabRankSub p U ∧ (∀ σ ∈ D, IsStabP p σ) ∧
      U ≤ Submodule.span ℂ (D : Set (Fin (p ^ n) → ℂ)) :=
  Nat.sInf_mem (spanCards_nonempty U)

/-- **Agreement with the rank of a vector**: `χ(ℂ ψ) = χ(ψ)`. -/
theorem stabRankSub_span_singleton {n : ℕ} (ψ : Fin (p ^ n) → ℂ) :
    stabRankSub p (Submodule.span ℂ {ψ}) = stabRankP p ψ := by
  unfold stabRankSub stabRankP Stabilizer.stabRank
  congr 1
  ext k
  simp only [spanCards, DecompCards, Set.mem_setOf_eq]
  constructor
  · rintro ⟨D, hk, hD, h⟩
    exact ⟨D, hk, hD, (Submodule.span_singleton_le_iff_mem ψ _).mp h⟩
  · rintro ⟨D, hk, hD, h⟩
    exact ⟨D, hk, hD, (Submodule.span_singleton_le_iff_mem ψ _).mpr h⟩

/-- **Monotonicity**: `U ≤ V` gives `χ(U) ≤ χ(V)`. -/
theorem stabRankSub_mono {n : ℕ} {U V : Submodule ℂ (Fin (p ^ n) → ℂ)} (h : U ≤ V) :
    stabRankSub p U ≤ stabRankSub p V := by
  obtain ⟨D, hD, hDstab, hV⟩ := exists_span_of_stabRankSub V
  rw [← hD]
  exact stabRankSub_le_of_span hDstab (le_trans h hV)

/-- `χ(ψ) ≤ χ(U)` for every `ψ ∈ U`. -/
theorem stabRankP_le_stabRankSub {n : ℕ} {U : Submodule ℂ (Fin (p ^ n) → ℂ)}
    {ψ : Fin (p ^ n) → ℂ} (hψ : ψ ∈ U) : stabRankP p ψ ≤ stabRankSub p U := by
  rw [← stabRankSub_span_singleton]
  exact stabRankSub_mono ((Submodule.span_singleton_le_iff_mem ψ U).mpr hψ)

/-- **The dimension lower bound**: `dim U ≤ χ(U)`. -/
theorem finrank_le_stabRankSub {n : ℕ} (U : Submodule ℂ (Fin (p ^ n) → ℂ)) :
    Module.finrank ℂ U ≤ stabRankSub p U := by
  obtain ⟨D, hD, -, hU⟩ := exists_span_of_stabRankSub U
  rw [← hD]
  exact le_trans (Submodule.finrank_mono hU) (finrank_span_finset_le_card D)

end StabRank
