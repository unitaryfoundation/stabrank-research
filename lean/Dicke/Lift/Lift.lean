/-
**The lifting theorem** (Theorem `thm:lift` of the paper, Section 3.1):
`S(5a + q) ≤ 3^a S(a + q)` for the spanning number `S(m) = χ(Sym_m)`.

One block (`a = 1`, on the last qubit): if the stabilizer states of a
finite set `S` span `Sym_{q+1}`, then the `3 |S|` vectors
`(I ⊗ A_p J_p) s`, `p ∈ Fin 3`, `s ∈ S` (`liftSet S`), are stabilizer
states (`liftSet_isStabP`, by `IsStabP.liftLast`) whose span contains
`Sym_{q+5}` (`symSub_le_span_liftSet`). The span statement is the
coefficient comparison of the paper: `φ_z^{⊗(q+5)} = Σ_p σ_p(z)
(I ⊗ A_p J_p) φ_z^{⊗(q+1)}` lies in the span for every `z` (the tensored
five-block identity `phiPow_eq_sum_liftLast`), so every `δ_{q+5,k}` does
(`symSub_le_of_forall_phiPow_mem`). Hence `S(q + 5) ≤ 3 S(q + 1)`
(`stabRankSub_symSub_add_five_le`), and `a` blocks are `a` such steps
(`symSpan_lift`), each applied to the last qubit of the current register,
which is legitimate because the statement is about the symmetric subspace.

The spanning number of a subspace is `stabRankSub` of
`Dicke.Common.SpanRank`, which agrees with `stabRankP` on a line
(`stabRankSub_span_singleton` there).
-/
import Dicke.Lift.LiftMap
import Dicke.Common.SpanRank

namespace StabRank.Lift

open Stabilizer

/-! ### The lifted set -/

/-- The `3 |S|` vectors `(I ⊗ A_p J_p) s`, `p ∈ Fin 3`, `s ∈ S`. -/
noncomputable def liftSet {q : ℕ} (S : Finset (Fin (2 ^ (q + 1)) → ℂ)) :
    Finset (Fin (2 ^ (q + 5)) → ℂ) := by
  classical
  exact (Finset.univ ×ˢ S).image fun ps => liftLast ps.1 ps.2

theorem liftSet_card_le {q : ℕ} (S : Finset (Fin (2 ^ (q + 1)) → ℂ)) :
    (liftSet S).card ≤ 3 * S.card := by
  classical
  simp only [liftSet]
  refine le_trans Finset.card_image_le ?_
  rw [Finset.card_product, Finset.card_univ, Fintype.card_fin]

theorem liftSet_isStabP {q : ℕ} {S : Finset (Fin (2 ^ (q + 1)) → ℂ)}
    (hS : ∀ σ ∈ S, IsStabP 2 σ) : ∀ τ ∈ liftSet S, IsStabP 2 τ := by
  classical
  intro τ hτ
  simp only [liftSet, Finset.mem_image, Finset.mem_product, Finset.mem_univ, true_and] at hτ
  obtain ⟨⟨p, s⟩, hs, rfl⟩ := hτ
  exact (hS s hs).liftLast p

theorem liftLast_mem_span_liftSet {q : ℕ} (p : Fin 3) {S : Finset (Fin (2 ^ (q + 1)) → ℂ)}
    {ψ : Fin (2 ^ (q + 1)) → ℂ} (hψ : ψ ∈ Submodule.span ℂ (S : Set (Fin (2 ^ (q + 1)) → ℂ))) :
    liftLast p ψ ∈ Submodule.span ℂ (liftSet S : Set (Fin (2 ^ (q + 5)) → ℂ)) := by
  classical
  have h1 : liftLin p q ψ ∈ Submodule.span ℂ ((liftLin p q) '' (S : Set (Fin (2 ^ (q + 1)) → ℂ))) :=
    Submodule.apply_mem_span_image_of_mem_span (liftLin p q) hψ
  refine Submodule.span_mono ?_ h1
  rintro τ ⟨s, hs, rfl⟩
  simp only [liftSet, Finset.coe_image, Set.mem_image, Finset.mem_coe, Finset.mem_product,
    Finset.mem_univ, true_and]
  exact ⟨(p, s), hs, rfl⟩

/-- **The one-block lift**: if `Sym_{q+1} ≤ span S`, then
    `Sym_{q+5} ≤ span (liftSet S)`. -/
theorem symSub_le_span_liftSet {q : ℕ} {S : Finset (Fin (2 ^ (q + 1)) → ℂ)}
    (hS : symSpace (q + 1) ≤ Submodule.span ℂ (S : Set (Fin (2 ^ (q + 1)) → ℂ))) :
    symSpace (q + 5) ≤ Submodule.span ℂ (liftSet S : Set (Fin (2 ^ (q + 5)) → ℂ)) := by
  apply symSub_le_of_forall_phiPow_mem
  intro z
  rw [phiPow_eq_sum_liftLast]
  refine Submodule.sum_mem _ fun p _ => Submodule.smul_mem _ _ ?_
  exact liftLast_mem_span_liftSet p (hS (phiPow_mem_symSpace z (q + 1)))

/-! ### The spanning number of `Sym_m` -/

/-- `χ(Sym_{q+5}) ≤ 3 χ(Sym_{q+1})`. -/
theorem stabRankSub_symSub_add_five_le (q : ℕ) :
    stabRankSub 2 (symSpace (q + 5)) ≤ 3 * stabRankSub 2 (symSpace (q + 1)) := by
  obtain ⟨S, hcard, hstab, hspan⟩ := exists_span_of_stabRankSub (p := 2) (symSpace (q + 1))
  rw [← hcard]
  exact le_trans (stabRankSub_le_of_span (liftSet_isStabP hstab) (symSub_le_span_liftSet hspan))
    (liftSet_card_le S)

/-- The spanning number `S(m) = χ(Sym_m)` of the paper. -/
noncomputable def symSpan (m : ℕ) : ℕ := stabRankSub 2 (symSpace m)

theorem symSpan_add_five_le (q : ℕ) : symSpan (q + 5) ≤ 3 * symSpan (q + 1) :=
  stabRankSub_symSub_add_five_le q

/-- **The lifting theorem** (Equation (lift)): `S(5a + q) ≤ 3^a S(a + q)`
    for all `a, q ≥ 0`. -/
theorem symSpan_lift (a q : ℕ) : symSpan (5 * a + q) ≤ 3 ^ a * symSpan (a + q) := by
  induction a generalizing q with
  | zero => simp
  | succ a ih =>
    have e1 : 5 * (a + 1) + q = 5 * a + (q + 5) := by ring
    have e2 : a + (q + 5) = (a + q) + 5 := by ring
    have e3 : (a + q) + 1 = a + 1 + q := by ring
    rw [e1]
    calc symSpan (5 * a + (q + 5)) ≤ 3 ^ a * symSpan (a + (q + 5)) := ih (q + 5)
      _ = 3 ^ a * symSpan ((a + q) + 5) := by rw [e2]
      _ ≤ 3 ^ a * (3 * symSpan ((a + q) + 1)) :=
        Nat.mul_le_mul_left _ (symSpan_add_five_le (a + q))
      _ = 3 ^ (a + 1) * symSpan (a + 1 + q) := by rw [e3, pow_succ]; ring

/-- The same as `S(m) ≤ 3^a S(m - 4a)` for `5a ≤ m`. -/
theorem symSpan_le_of_le {a m : ℕ} (h : 5 * a ≤ m) : symSpan m ≤ 3 ^ a * symSpan (m - 4 * a) := by
  have h1 : m = 5 * a + (m - 5 * a) := by omega
  have h2 : m - 4 * a = a + (m - 5 * a) := by omega
  rw [h2]
  conv_lhs => rw [h1]
  exact symSpan_lift a (m - 5 * a)

end StabRank.Lift
