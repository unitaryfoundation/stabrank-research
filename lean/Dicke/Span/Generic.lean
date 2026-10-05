/-
**Theorem `thm:spanning`, the converse direction**: `χ(U)` is the largest
rank of a vector of `U`, attained off a finite union of proper subspaces of
`U`.

Stabilizer states span finitely many lines (`stabLines_finite`): a state is a
nonzero multiple of a `stabTerm` whose data range over a finite type once
`k ≤ n` is known from the injectivity of the parametrisation. Hence for each
`r` there are finitely many subspaces spanned by at most `r` stabilizer
states (`spansLe n r`): the vectors of rank at most `r` are exactly the
vectors of their union (`exists_mem_spansLe_of_stabRankP_le`), and a
subspace contained in one of them has spanning number at most `r`
(`stabRankSub_le_of_le_mem_spansLe`). For `r = χ(U) - 1` each `U ⊓ W`,
`W ∈ spansLe n r`, is a proper subspace of `U`, and a vector space over an
infinite field is not a finite union of proper subspaces
(`Submodule.exists_forall_notMem_of_forall_ne_top` of Mathlib), so some
`ψ ∈ U` has `χ(ψ) ≥ χ(U)`; with `stabRankP_le_stabRankSub` this is
`thm_spanning_generic` and `isGreatest_stabRankSub`.
-/
import Dicke.Common.SpanRank
import LeanProofs.Stabilizer.PhaseP
import Mathlib.Algebra.Module.Submodule.Union

namespace StabRank

open Stabilizer

variable {p : ℕ} [Fact p.Prime]

/-! ### Finitely many stabilizer lines -/

/-- The canonical data of a stabilizer state with at most `n` generators. -/
abbrev StabData (p n : ℕ) : Type :=
  Σ k : Fin (n + 1), (Fin n → ZMod p) × (Fin k → Fin n → ZMod p) × (Fin k → Fin k → ZMod p)
    × (Fin k → ZMod (stabPeriod p))

/-- The line spanned by the `stabTerm` of a datum. -/
noncomputable def stabLine (n : ℕ) (d : StabData p n) : Submodule ℂ (Fin (p ^ n) → ℂ) :=
  Submodule.span ℂ {stabTerm p n d.1 d.2.1 d.2.2.1 d.2.2.2.1 d.2.2.2.2}

/-- An injective affine parametrisation of `(ZMod p)^k` into `(ZMod p)^n` forces `k ≤ n`. -/
theorem le_of_affinePtP_injective {n k : ℕ} {x0 : Fin n → ZMod p} {W : Fin k → Fin n → ZMod p}
    (h : Function.Injective (affinePtP x0 W)) : k ≤ n := by
  have hc := Fintype.card_le_of_injective _ h
  simp only [Fintype.card_fun, ZMod.card, Fintype.card_fin] at hc
  exact (Nat.pow_le_pow_iff_right (Fact.out : p.Prime).one_lt).mp hc

theorem span_singleton_mem_range_stabLine {n : ℕ} {s : Fin (p ^ n) → ℂ} (hs : IsStabP p s) :
    Submodule.span ℂ {s} ∈ Set.range (stabLine (p := p) n) := by
  obtain ⟨c, k, x0, W, Q, l, hc, hinj, rfl⟩ := hs
  refine ⟨⟨⟨k, Nat.lt_succ_of_le (le_of_affinePtP_injective hinj)⟩, x0, W, Q, l⟩, ?_⟩
  have h : (fun idx => c * stabVecP p n k x0 W Q l (digitsP p n idx))
      = c • stabTerm p n k x0 W Q l := by
    funext idx
    simp [stabTerm]
  rw [h, Submodule.span_singleton_smul_eq (IsUnit.mk0 c hc)]
  rfl

/-- The set of lines spanned by stabilizer states is finite. -/
theorem stabLines_finite (n : ℕ) :
    {L : Submodule ℂ (Fin (p ^ n) → ℂ) | ∃ s, IsStabP p s ∧ L = Submodule.span ℂ {s}}.Finite :=
  (Set.finite_range (stabLine (p := p) n)).subset (by
    rintro L ⟨s, hs, rfl⟩
    exact span_singleton_mem_range_stabLine hs)

/-! ### The subspaces spanned by at most `r` stabilizer states -/

/-- The finite family of subspaces spanned by at most `r` stabilizer states. -/
noncomputable def spansLe (p n : ℕ) [Fact p.Prime] (r : ℕ) :
    Finset (Submodule ℂ (Fin (p ^ n) → ℂ)) := by
  classical
  exact ((stabLines_finite (p := p) n).toFinset.powerset.filter fun T => T.card ≤ r).image
    fun T => T.sup id

omit [Fact p.Prime] in
theorem span_finset_eq_sup {n : ℕ} (D : Finset (Fin (p ^ n) → ℂ)) :
    Submodule.span ℂ (D : Set (Fin (p ^ n) → ℂ)) = D.sup fun s => Submodule.span ℂ {s} := by
  rw [Finset.sup_eq_iSup, Submodule.span_eq_iSup_of_singleton_spans]
  rfl

theorem span_mem_spansLe_of_decomp {n r : ℕ} {D : Finset (Fin (p ^ n) → ℂ)}
    (hstab : ∀ σ ∈ D, IsStabP p σ) (hD : D.card ≤ r) :
    Submodule.span ℂ (D : Set (Fin (p ^ n) → ℂ)) ∈ spansLe p n r := by
  classical
  simp only [spansLe, Finset.mem_image, Finset.mem_filter, Finset.mem_powerset]
  refine ⟨D.image fun s => Submodule.span ℂ {s}, ⟨?_, le_trans Finset.card_image_le hD⟩, ?_⟩
  · intro L hL
    rw [Set.Finite.mem_toFinset]
    obtain ⟨s, hs, rfl⟩ := Finset.mem_image.mp hL
    exact ⟨s, hstab s hs, rfl⟩
  · rw [span_finset_eq_sup, Finset.sup_image]
    rfl

theorem exists_decomp_of_mem_spansLe {n r : ℕ} {W : Submodule ℂ (Fin (p ^ n) → ℂ)}
    (hW : W ∈ spansLe p n r) :
    ∃ D : Finset (Fin (p ^ n) → ℂ), (∀ σ ∈ D, IsStabP p σ) ∧ D.card ≤ r ∧
      Submodule.span ℂ (D : Set (Fin (p ^ n) → ℂ)) = W := by
  classical
  simp only [spansLe, Finset.mem_image, Finset.mem_filter, Finset.mem_powerset] at hW
  obtain ⟨T, ⟨hTL, hTr⟩, rfl⟩ := hW
  have hT : ∀ L ∈ T, ∃ s, IsStabP p s ∧ L = Submodule.span ℂ {s} := by
    intro L hL
    have h := hTL hL
    rw [Set.Finite.mem_toFinset] at h
    exact h
  choose! f hf using hT
  refine ⟨T.image f, ?_, le_trans Finset.card_image_le hTr, ?_⟩
  · intro σ hσ
    obtain ⟨L, hL, rfl⟩ := Finset.mem_image.mp hσ
    exact (hf L hL).1
  · rw [span_finset_eq_sup, Finset.sup_image]
    exact Finset.sup_congr rfl fun L hL => ((hf L hL).2).symm

/-- A vector of rank at most `r` lies in one of the subspaces of `spansLe p n r`. -/
theorem exists_mem_spansLe_of_stabRankP_le {n r : ℕ} {ψ : Fin (p ^ n) → ℂ}
    (h : stabRankP p ψ ≤ r) : ∃ W ∈ spansLe p n r, ψ ∈ W := by
  obtain ⟨D, hD, hDstab, hDspan⟩ := Nat.sInf_mem (decompCardsP_nonempty p n ψ)
  refine ⟨_, span_mem_spansLe_of_decomp hDstab ?_, hDspan⟩
  rw [hD]
  exact h

/-- A subspace inside one of the subspaces of `spansLe p n r` has spanning number
    at most `r`. -/
theorem stabRankSub_le_of_le_mem_spansLe {n r : ℕ} {U W : Submodule ℂ (Fin (p ^ n) → ℂ)}
    (hW : W ∈ spansLe p n r) (hU : U ≤ W) : stabRankSub p U ≤ r := by
  obtain ⟨D, hDstab, hDr, rfl⟩ := exists_decomp_of_mem_spansLe hW
  exact le_trans (stabRankSub_le_of_span hDstab hU) hDr

/-! ### The theorem -/

open Classical in
/-- The proper subspaces of `U` carrying the vectors of rank below `χ(U)`:
    the intersections `U ⊓ W` for `W` spanned by fewer than `χ(U)` stabilizer
    states. -/
noncomputable def lowRankSubs {n : ℕ} (U : Submodule ℂ (Fin (p ^ n) → ℂ)) :
    Finset (Submodule ℂ (Fin (p ^ n) → ℂ)) :=
  (spansLe p n (stabRankSub p U - 1)).image fun W => U ⊓ W

theorem mem_lowRankSubs {n : ℕ} {U W' : Submodule ℂ (Fin (p ^ n) → ℂ)} :
    W' ∈ lowRankSubs U ↔ ∃ W ∈ spansLe p n (stabRankSub p U - 1), U ⊓ W = W' := by
  classical
  rw [lowRankSubs, Finset.mem_image]

theorem lowRankSubs_lt {n : ℕ} {U : Submodule ℂ (Fin (p ^ n) → ℂ)} (hU : stabRankSub p U ≠ 0)
    {W : Submodule ℂ (Fin (p ^ n) → ℂ)} (hW : W ∈ lowRankSubs U) : W < U := by
  obtain ⟨W, hW', rfl⟩ := mem_lowRankSubs.mp hW
  rw [inf_lt_left]
  intro hUW
  exact absurd (stabRankSub_le_of_le_mem_spansLe hW' hUW) (not_le.mpr (Nat.sub_one_lt hU))

/-- A vector of `U` outside every member of `lowRankSubs U` has rank `χ(U)`. -/
theorem stabRankP_eq_of_forall_notMem {n : ℕ} {U : Submodule ℂ (Fin (p ^ n) → ℂ)}
    {ψ : Fin (p ^ n) → ℂ} (hψ : ψ ∈ U) (h : ∀ W ∈ lowRankSubs U, ψ ∉ W) :
    stabRankP p ψ = stabRankSub p U := by
  refine le_antisymm (stabRankP_le_stabRankSub hψ) ?_
  by_contra hlt
  obtain ⟨W, hW, hψW⟩ := exists_mem_spansLe_of_stabRankP_le (ψ := ψ)
    (r := stabRankSub p U - 1) (Nat.le_sub_one_of_lt (not_le.mp hlt))
  exact h (U ⊓ W) (mem_lowRankSubs.mpr ⟨W, hW, rfl⟩) (Submodule.mem_inf.mpr ⟨hψ, hψW⟩)

/-- Some vector of `U` avoids every member of `lowRankSubs U` (for `χ(U) ≠ 0`;
    when `χ(U) = 0`, `U = ⊥` and `lowRankSubs U = {⊥}`). -/
theorem exists_forall_notMem_lowRankSubs {n : ℕ} {U : Submodule ℂ (Fin (p ^ n) → ℂ)}
    (hU : stabRankSub p U ≠ 0) : ∃ ψ ∈ U, ∀ W ∈ lowRankSubs U, ψ ∉ W := by
  classical
  obtain ⟨x, hx⟩ := Submodule.exists_forall_notMem_of_forall_ne_top
    (fun W : lowRankSubs U => (W : Submodule ℂ (Fin (p ^ n) → ℂ)).comap U.subtype)
    (fun W => by
      rw [Ne, Submodule.comap_subtype_eq_top]
      exact not_le_of_gt (lowRankSubs_lt hU W.2))
  refine ⟨x, x.2, fun W hW hxW => hx ⟨W, hW⟩ ?_⟩
  simpa [Submodule.mem_comap] using hxW

/-- **Theorem `thm:spanning`**: `χ(U)` is the largest rank of a vector of `U`. -/
theorem isGreatest_stabRankSub {n : ℕ} (U : Submodule ℂ (Fin (p ^ n) → ℂ)) :
    IsGreatest ((fun ψ => stabRankP p ψ) '' (U : Set (Fin (p ^ n) → ℂ))) (stabRankSub p U) := by
  refine ⟨?_, ?_⟩
  · by_cases hU : stabRankSub p U = 0
    · exact ⟨0, U.zero_mem, le_antisymm (stabRankP_le_stabRankSub U.zero_mem)
        (by rw [hU]; exact Nat.zero_le _)⟩
    · obtain ⟨ψ, hψ, h⟩ := exists_forall_notMem_lowRankSubs hU
      exact ⟨ψ, hψ, stabRankP_eq_of_forall_notMem hψ h⟩
  · rintro _ ⟨ψ, hψ, rfl⟩
    exact stabRankP_le_stabRankSub hψ

/-- **Theorem `thm:spanning`, generic attainment**: there is a finite family of
    proper subspaces of `U` off whose union every vector of `U` has rank
    `χ(U)`, and that complement is nonempty. -/
theorem thm_spanning_generic {n : ℕ} (U : Submodule ℂ (Fin (p ^ n) → ℂ)) :
    ∃ 𝒲 : Finset (Submodule ℂ (Fin (p ^ n) → ℂ)), (∀ W ∈ 𝒲, W < U) ∧
      (∀ ψ ∈ U, (∀ W ∈ 𝒲, ψ ∉ W) → stabRankP p ψ = stabRankSub p U) ∧
      ∃ ψ ∈ U, ∀ W ∈ 𝒲, ψ ∉ W := by
  classical
  by_cases hU : stabRankSub p U = 0
  · refine ⟨∅, by simp, fun ψ hψ _ => ?_, 0, U.zero_mem, by simp⟩
    exact le_antisymm (stabRankP_le_stabRankSub hψ) (by rw [hU]; exact Nat.zero_le _)
  · exact ⟨lowRankSubs U, fun W hW => lowRankSubs_lt hU hW,
      fun ψ hψ h => stabRankP_eq_of_forall_notMem hψ h, exists_forall_notMem_lowRankSubs hU⟩

end StabRank
