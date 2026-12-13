import Mathlib
/-! Selecting a pure branch, including branches with no ideal component. -/
namespace Projector
open Finset
variable {B : Type} [Fintype B]

lemma select_branch (good bad : B → ℝ) (hn : ∀ i, 0 ≤ bad i)
    (hp : 0 < ∑ i, good i) {a : ℝ} (ha : 0 ≤ a)
    (h : ∑ i, bad i ≤ a * ∑ i, good i) :
    ∃ i, 0 < good i ∧ bad i ≤ a*good i := by
  by_contra! hno
  have ex : ∃ i, 0 < good i := by
    by_contra! h
    exact (not_le.mpr hp) (sum_nonpos fun i _ => h i)
  obtain ⟨i, hi⟩ := ex
  rw [mul_sum] at h
  apply (not_lt_of_ge h)
  apply sum_lt_sum _ ⟨i, mem_univ i, hno i hi⟩
  intro j _
  by_cases hj : 0 < good j
  · exact (hno j hj).le
  exact (mul_nonpos_of_nonneg_of_nonpos ha (le_of_not_gt hj)).trans (hn j)

/-- p is the squared ideal overlap. The unnormalised branch masses use
the same normalisation N on both sides. -/
theorem amplify (good bad : B → ℝ) (hn : ∀ i, 0 ≤ bad i)
    {p δ N : ℝ} (hN : 0 < N) (hd : δ^2 < 1) (hp : 1-δ^2 ≤ p)
    (t : ℕ) (hg : N*p ≤ ∑ i, good i)
    (hb : ∑ i, bad i ≤ N*(1-p)/(255:ℝ)^t) :
    ∃ i, 0 < good i ∧ bad i ≤ δ^2 / (1-δ^2) / 255^t * good i := by
  have hd' : 0 < 1 - δ^2 := by linarith
  have hh := (mul_le_mul_of_nonneg_left hp hN.le).trans hg
  apply select_branch good bad hn ((mul_pos hN hd').trans_le hh) (by positivity)
  refine hb.trans ?_
  calc
    _ ≤ N*δ^2/(255:ℝ)^t := by
        gcongr
        linarith
    _ = δ^2/(1-δ^2)/(255:ℝ)^t * (N*(1-δ^2)) := by field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left hh (by positivity)

/-- A shift negating a character forces exact cancellation. -/
theorem cancel_sign {G : Type} [Fintype G] [AddGroup G]
    (χ : G → ℂ) (u : G) (hu : ∀ g, χ (g + u) = -χ g) :
    ∑ g, χ g = 0 := by
  have h := Equiv.sum_comp (Equiv.addRight u) χ
  change (∑ g, χ (g+u)) = ∑ g, χ g at h
  simp_rw [hu, sum_neg_distrib] at h
  exact neg_eq_self.mp h

/-- Jones temporary AND, in the integers before reducing phases modulo eight. -/
theorem temporary_and (b x y : Bool) :
    (b.toNat : ℤ) - (b ^^ x).toNat - (b ^^ y).toNat + (b ^^ x ^^ y).toNat =
      (-2+4*(b.toNat : ℤ))*x.toNat*y.toNat := by
  cases b <;> cases x <;> cases y <;> decide

end Projector
