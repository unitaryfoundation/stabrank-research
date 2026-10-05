/-
**Theorem `thm:spanning`, the upper direction**: if a set `D` of stabilizer
states spans a subspace `U`, every vector of `U` has stabilizer rank at most
`|D|`; in the notation of `Dicke.Common.SpanRank`, `χ(ψ) ≤ χ(U)` for
`ψ ∈ U` (`stabRankP_le_stabRankSub` there). The converse direction of the
theorem, that the maximum of `χ` over `U` equals `χ(U)`, is not formalized.

Also here: the span of a finite family `v_i` has spanning number at most
`Σ_i χ(v_i)` (`stabRankSub_span_range_le_sum`), by taking the union of
optimal decompositions; this is the subadditivity used by
Corollary `cor:middle`.
-/
import Dicke.Common.SpanRank

namespace StabRank

open Stabilizer

variable {p : ℕ} [Fact p.Prime]

/-- **Theorem `thm:spanning`, upper direction**: `U ≤ span D` with `D` a set of
    stabilizer states gives `χ(ψ) ≤ |D|` for every `ψ ∈ U`. -/
theorem stabRankP_le_card_of_span {n : ℕ} {U : Submodule ℂ (Fin (p ^ n) → ℂ)}
    {D : Finset (Fin (p ^ n) → ℂ)} (hD : ∀ σ ∈ D, IsStabP p σ)
    (hU : U ≤ Submodule.span ℂ (D : Set (Fin (p ^ n) → ℂ)))
    {ψ : Fin (p ^ n) → ℂ} (hψ : ψ ∈ U) :
    stabRankP p ψ ≤ D.card :=
  Stabilizer.stabRank_le_of_decomp hD (hU hψ)

/-- The spanning number of a span of finitely many vectors is at most the sum
    of their ranks. -/
theorem stabRankSub_span_range_le_sum {ι : Type*} [Fintype ι] {n : ℕ}
    (v : ι → (Fin (p ^ n) → ℂ)) :
    stabRankSub p (Submodule.span ℂ (Set.range v)) ≤ ∑ i, stabRankP p (v i) := by
  classical
  choose D hDcard hDstab hDspan using fun i => Nat.sInf_mem (decompCardsP_nonempty p n (v i))
  refine le_trans (stabRankSub_le_of_span (D := Finset.univ.biUnion D) ?_ ?_) ?_
  · intro σ hσ
    obtain ⟨i, -, hi⟩ := Finset.mem_biUnion.mp hσ
    exact hDstab i σ hi
  · rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    refine Submodule.span_mono ?_ (hDspan i)
    intro x hx
    exact Finset.mem_coe.mpr (Finset.mem_biUnion.mpr ⟨i, Finset.mem_univ _, Finset.mem_coe.mp hx⟩)
  · refine le_trans Finset.card_biUnion_le (le_of_eq ?_)
    exact Finset.sum_congr rfl fun i _ => hDcard i

end StabRank
