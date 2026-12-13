import Mathlib
/-! Multipliers in Section 4. We count the full space of unit assignments,
including coordinates at which the fault form is zero. -/
namespace Projector
open Finset
variable {ι K : Type} [Fintype ι] [DecidableEq ι] [Field K]

def Separates (U : Set (ι → K)) (t : ℕ) : Prop :=
  ∀ s : Finset ι, s.card ≤ t → ∀ i ∈ s, ∃ w ∈ U,
    ∀ j ∈ s, w j = if j = i then 1 else 0

def Accept (U : Set (ι → K)) (β : ι → K) (a : ι → Kˣ) : Prop :=
  ∀ w ∈ U, ∑ j, β j * (a j : K) * w j = 0

lemma detect {U : Set (ι → K)} {t : ℕ} (h : Separates U t)
    {c : ι → K} (ha : ∀ w ∈ U, ∑ j, c j * w j = 0)
    {s : Finset ι} (hs : s.card ≤ t) (hz : ∀ j ∉ s, c j = 0) :
    ∀ i ∈ s, c i = 0 := by
  intro i hi
  obtain ⟨w, hw, he⟩ := h s hs i hi
  have hh := ha w hw
  rw [sum_eq_single i] at hh
  · simpa [he i hi] using hh
  · intro j _ hj
    by_cases hj' : j ∈ s
    · simp [he j hj', hj]
    · simp [hz j hj']
  · simp

theorem multiplier_count [Fintype Kˣ] {U : Set (ι → K)} {t : ℕ}
    (h : Separates U t) {β : ι → K} (hb : ∃ i, β i ≠ 0)
    (A : Finset (ι → Kˣ)) (ha : ∀ a ∈ A, Accept U β a) :
    A.card * (Fintype.card Kˣ)^t ≤ (Fintype.card Kˣ)^(Fintype.card ι) := by
  classical
  let S := univ.filter (fun i => β i ≠ 0)
  have mem : ∀ i, i ∈ S ↔ β i ≠ 0 := by simp [S]
  by_cases hs : S.card ≤ t
  · have empty : A = ∅ := by
      apply eq_empty_of_forall_notMem
      intro a ha'
      obtain ⟨i, hi⟩ := hb
      exact mul_ne_zero hi (a i).ne_zero
        (detect h (c := fun j => β j * (a j : K)) (ha a ha') hs
          (by intro j hj; simp [not_not.mp (mt (mem j).mpr hj)]) i ((mem i).mpr hi))
    simp [empty]
  obtain ⟨T, hT, hcard⟩ := exists_subset_card_eq (le_of_lt (not_le.mp hs))
  let f : A → (↥(Tᶜ : Finset ι) → Kˣ) := fun a j => a.val j.val
  have hf : Function.Injective f := by
    intro a b hab
    have same : ∀ j ∉ T, a.val j = b.val j := by
      intro j hj
      exact congrFun hab ⟨j, mem_compl.mpr hj⟩
    let c := fun j => β j * (a.val j : K) - β j * (b.val j : K)
    have hc : ∀ w ∈ U, ∑ j, c j * w j = 0 := by
      intro w hw
      simp only [c, sub_mul, sum_sub_distrib, ha a.val a.property w hw,
        ha b.val b.property w hw, sub_self]
    apply Subtype.ext
    funext j
    by_cases hj : j ∈ T
    · have h0 := detect h hc hcard.le (by intro l hl; simp [c, same l hl]) j hj
      exact Units.ext (mul_left_cancel₀ ((mem j).mp (hT hj)) (sub_eq_zero.mp h0))
    · exact same j hj
  have hd := Fintype.card_le_of_injective f hf
  simp only [Fintype.card_fun, Fintype.card_coe, card_compl, hcard] at hd
  have ht : t ≤ Fintype.card ι := hcard ▸ card_le_univ T
  calc
    _ ≤ (Fintype.card Kˣ)^(Fintype.card ι - t) * (Fintype.card Kˣ)^t :=
      Nat.mul_le_mul_right _ hd
    _ = _ := by rw [← pow_add, Nat.sub_add_cancel ht]

omit [DecidableEq ι] in
/-- Passing from zero trace to a field equation needs just one
nonzero value of the linear functional and closure under scaling. -/
theorem annihilator {U : Set (ι → K)} (hu : ∀ w ∈ U, ∀ a : K, (fun i => a*w i) ∈ U)
    {L : K → ZMod 2} (hl : ∃ x, L x ≠ 0) (c : ι → K)
    (hz : ∀ w ∈ U, L (∑ i, c i*w i) = 0) :
    ∀ w ∈ U, ∑ i, c i*w i = 0 := by
  intro w hw
  by_contra hn
  obtain ⟨x, hx⟩ := hl
  let a := x / (∑ i, c i*w i)
  apply hx
  have he : ∑ i, c i*(a*w i) = x := by
    simp_rw [mul_left_comm (c _) a]
    rw [← mul_sum, div_mul_cancel₀ _ hn]
  exact he ▸ hz _ (hu w hw a)

end Projector
