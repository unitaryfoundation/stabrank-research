/-
**Projection separation** (plan P5 of `PLAN.md`; Lemma `lem:projsep` of the
paper). For every vector `ψ` on `n` qubits, either `|supp ψ| ≤ χ(ψ)`, or
there is a Hermitian Pauli projector `Π = (1 + μ X^a Z^z)/2` with `a ≠ 0` and
`χ(Π ψ) + 1 ≤ χ(ψ)`.

Take an optimal decomposition `S` (`Nat.sInf_mem`). If every term is a point
mass, the support of `ψ` lies in the union of their supports, one point
each, so `|supp ψ| ≤ |S|`. Otherwise some term is killed by a Hermitian
projector with nonzero `X`-part (`IsStabP.exists_killing_proj`), and
`stabRankP_pauliProj_add_one_le` drops that term.
-/
import Dicke.W.Lagrangian

namespace StabRank

open Stabilizer

/-- The number of nonzero entries. -/
noncomputable def suppCard {ι : Type*} [Fintype ι] (ψ : ι → ℂ) : ℕ :=
  (Finset.univ.filter fun i => ψ i ≠ 0).card

/-- A point mass has at most one nonzero entry. -/
theorem suppCard_point_le {ι : Type*} [Fintype ι] [DecidableEq ι] (idx : ι) (c : ℂ) :
    suppCard (fun j => if j = idx then c else 0) ≤ 1 := by
  unfold suppCard
  refine le_trans (Finset.card_le_card (t := {idx}) ?_) (le_of_eq (Finset.card_singleton idx))
  intro j hj
  rw [Finset.mem_filter] at hj
  rw [Finset.mem_singleton]
  by_contra h
  exact hj.2 (if_neg h)

/-- Where every vector of a spanning set vanishes, the span vanishes. -/
theorem apply_eq_zero_of_span {ι : Type*} (S : Finset (ι → ℂ)) {ψ : ι → ℂ}
    (hspan : ψ ∈ Submodule.span ℂ (S : Set (ι → ℂ))) (i : ι) (h : ∀ σ ∈ S, σ i = 0) :
    ψ i = 0 := by
  obtain ⟨f, -, rfl⟩ := Submodule.mem_span_finset.mp hspan
  rw [Finset.sum_apply]
  exact Finset.sum_eq_zero fun σ hσ => by rw [Pi.smul_apply, h σ hσ, smul_zero]

/-- If every term of a spanning set is a point mass, the support of the span
    has at most as many points as there are terms. -/
theorem suppCard_le_card_of_points {ι : Type*} [Fintype ι] [DecidableEq ι] (S : Finset (ι → ℂ))
    {ψ : ι → ℂ} (hspan : ψ ∈ Submodule.span ℂ (S : Set (ι → ℂ)))
    (hpt : ∀ σ ∈ S, ∃ (idx : ι) (c : ℂ), σ = fun j => if j = idx then c else 0) :
    suppCard ψ ≤ S.card := by
  classical
  have hsub : (Finset.univ.filter fun i => ψ i ≠ 0)
      ⊆ S.biUnion fun σ => Finset.univ.filter fun i => σ i ≠ 0 := by
    intro i hi
    rw [Finset.mem_filter] at hi
    rw [Finset.mem_biUnion]
    by_contra hcon
    simp only [not_exists, not_and, Finset.mem_filter, Finset.mem_univ, true_and,
      not_not] at hcon
    exact hi.2 (apply_eq_zero_of_span S hspan i hcon)
  refine le_trans (Finset.card_le_card hsub) (le_trans Finset.card_biUnion_le ?_)
  calc ∑ σ ∈ S, (Finset.univ.filter fun i => σ i ≠ 0).card
      ≤ ∑ _σ ∈ S, 1 := Finset.sum_le_sum fun σ hσ => by
        obtain ⟨idx, c, rfl⟩ := hpt σ hσ
        exact suppCard_point_le idx c
    _ = S.card := by simp

/-- **Projection separation.** -/
theorem projsep {n : ℕ} (ψ : Fin (2 ^ n) → ℂ) :
    suppCard ψ ≤ stabRankP 2 ψ ∨
    ∃ (a z : Fin n → ZMod 2) (μ : ℂ), a ≠ 0 ∧ IsHermPauli a z μ ∧
      stabRankP 2 (pauliProj a z μ ψ) + 1 ≤ stabRankP 2 ψ := by
  obtain ⟨S, hS, hSstab, hSspan⟩ := Nat.sInf_mem (decompCardsP_nonempty 2 n ψ)
  have hrank : stabRankP 2 ψ = S.card := hS.symm
  by_cases hpt : ∀ σ ∈ S, ∃ (idx : Fin (2 ^ n)) (c : ℂ), σ = fun j => if j = idx then c else 0
  · left
    rw [hrank]
    exact suppCard_le_card_of_points S hSspan hpt
  · right
    simp only [not_forall] at hpt
    obtain ⟨σ₀, hσ₀, hnp⟩ := hpt
    obtain ⟨a, z, μ, ha, hμ, hkill⟩ := (hSstab σ₀ hσ₀).exists_killing_proj hnp
    refine ⟨a, z, μ, ha, hμ, ?_⟩
    rw [hrank]
    exact stabRankP_pauliProj_add_one_le hμ ψ S hSstab hSspan hσ₀ hkill

end StabRank
