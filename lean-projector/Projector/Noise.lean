import Projector.ProductTest

noncomputable section
namespace Projector.Current
open Finset
variable {k r t l R : ℕ}

def unionLabels (G : Code r k) (s : Bits r) (t : ℕ) :=
  (protectedSet k t).biUnion fun z => labels G (s+dualCode G z)

lemma subset_union (G : Code r k) (s : Bits r) (t : ℕ) :
    labels G s ⊆ unionLabels G s t := by
  intro a ha
  refine mem_biUnion.mpr ⟨0,protect_zero _ _,?_⟩
  have hd : dualCode G 0 = 0 := by ext; simp [dualCode,dot]
  rwa [hd,add_zero]

def sample (v : Triple (k+k) → ℂ) (π : Shuffle k) (G : Code r k)
    (s : Bits r) (u : Faults k) :=
  paired π G s (twirlInput v ((index3 _).symm u))

def variance (v : Triple (k+k) → ℂ) (π : Shuffle k) (G : Code r k)
    (s : Bits r) (a : Pair k) :=
  ∑ e, Complex.normSq (coeffs (v-CCZ _) e) * Complex.normSq (outWord π G s e a)

lemma twirl_var (v : Triple (k+k) → ℂ) (π : Shuffle k) (G : Code r k)
    (s : Bits r) (a : Pair k) :
    ∑ u, Complex.normSq (sample v π G s u a - keep G s a) =
      (Fintype.card (Faults k):ℝ)*variance v π G s a := by
  simp only [sample,paired_twirl,add_sub_cancel_left]
  rw [twirl_entry]
  simp only [variance,Complex.normSq_mul]

lemma var_single (v : Triple (k+k) → ℂ) (π : Shuffle k) (G : Code r k)
    (s : Bits r) (a : Pair k) :
    variance v π G s a ≤ sqNorm (v-CCZ _) := by
  rw [← coeffs_norm]
  apply sum_le_sum
  intro e _
  apply mul_le_of_le_one_right (Complex.normSq_nonneg _)
  unfold outWord sign keep
  split_ifs <;> norm_num

lemma word_tail (π : Shuffle k) (G : Code r k) (s : Bits r) (t : ℕ) (e : Faults k)
    {B : ℕ} (hB : ∀ z, (labels G z).card ≤ B) :
    ∑ a ∈ (unionLabels G s t)ᶜ, Complex.normSq (outWord π G s e a) ≤
      if fstErr e ∉ protectedSet k t ∧ shift π (sndErr e) = fstErr e then (B:ℝ) else 0 := by
  split
  · rename_i h
    let z := s+dualCode G (fstErr e)
    have hu : ∑ a, Complex.normSq (outWord π G s e a) = ((labels G z).card:ℝ) := by
      have hh (a : Pair k) : Complex.normSq (sign (ph π G e a)) = 1 := by
        unfold sign; split <;> simp
      simp only [outWord,h.2,if_true,Complex.normSq_mul,hh,one_mul]
      unfold keep labels z
      simp [apply_ite Complex.normSq,sum_boole]
    exact (sum_le_sum_of_subset_of_nonneg (subset_univ _)
      (fun a _ _ => Complex.normSq_nonneg _)).trans (hu.le.trans (Nat.cast_le.mpr (hB _)))
  · rename_i h
    apply le_of_eq
    apply sum_eq_zero
    intro a ha
    unfold outWord
    split
    · rename_i he
      have hl : fstErr e ∈ protectedSet k t := by by_contra hn; exact h ⟨hn,he⟩
      have hz : sector G a ≠ s + dualCode G (fstErr e) := by
        intro hz
        exact (mem_compl.mp ha) (mem_biUnion.mpr ⟨_,hl,mem_filter.mpr ⟨mem_univ _,hz⟩⟩)
      simp [keep,hz]
    · simp

lemma choose_tail (v : Triple (k+k) → ℂ) (G : Code r k) (s : Bits r) (t : ℕ)
    (hv : sqNorm (v-CCZ _) ≤ 1/4) {B : ℕ} (hB : ∀ z, (labels G z).card ≤ B) :
    ∃ π : Shuffle k, ∑ a ∈ (unionLabels G s t)ᶜ, variance v π G s a ≤ B/(4*(2:ℝ)^t) := by
  let w (e : Faults k) := Complex.normSq (coeffs (v-CCZ _) e)
  obtain ⟨π,hπ⟩ := choose_shuffle fstErr sndErr w (fun _ => Complex.normSq_nonneg _) t
  refine ⟨π,?_⟩
  let cond (e : Faults k) := fstErr e ∉ protectedSet k t ∧ shift π (sndErr e) = fstErr e
  classical
  have hw : ∑ e, w e ≤ 1/4 := (coeffs_norm _).le.trans hv
  have hh : (∑ e, if cond e then w e else 0) * 2^t ≤ 1/4 := by
    simpa only [cond] using hπ.trans hw
  unfold variance
  rw [sum_comm]
  apply le_trans (b := ∑ e, (if cond e then w e else 0) * (B:ℝ))
  · apply sum_le_sum
    intro e _
    rw [← mul_sum]
    apply (mul_le_mul_of_nonneg_left (word_tail π G s t e hB) (Complex.normSq_nonneg _)).trans
    unfold cond w
    split <;> simp
  rw [← sum_mul,le_div_iff₀ (by positivity)]
  linarith [mul_le_mul_of_nonneg_right hh (Nat.cast_nonneg (α := ℝ) B)]

def tailMass (A : Finset (Pair k)) (v : Pair k → ℂ) := ∑ a ∈ Aᶜ, Complex.normSq (v a)

/-- Conditional expectation over the twirl for arbitrary previous
column errors D. The permutation was fixed by choose_tail. -/
lemma twirl_choice (v : Triple (k+k) → ℂ) (G : Code r k) (s : Bits r) (t : ℕ)
    (hv : sqNorm (v-CCZ _) ≤ 1/4) {B : ℕ} (hB : ∀ z, (labels G z).card ≤ B)
    (D : Pair k → ℝ) (hd : ∀ a, 0 ≤ D a) (c : ℝ) (hc : 0 ≤ c) :
    ∃ π u, (∑ a ∈ labels G s, Complex.normSq (sample v π G s u a - 1)*D a) +
       c*tailMass (unionLabels G s t) (sample v π G s u) ≤
       (∑ a ∈ labels G s, D a)/4 + c*(B/(4*(2:ℝ)^t)) := by
  obtain ⟨π,hπ⟩ := choose_tail v G s t hv hB
  refine ⟨π,?_⟩
  let N := (Fintype.card (Faults k):ℝ)
  have hn : 0 ≤ N := by unfold N; positivity
  have hh : ∑ u, ∑ a ∈ labels G s, Complex.normSq (sample v π G s u a - 1)*D a ≤
      N*((∑ a ∈ labels G s,D a)/4) := by
    rw [sum_comm,sum_div,mul_sum]
    apply sum_le_sum
    intro a ha
    rw [← sum_mul,← show keep G s a = 1 from if_pos (mem_filter.mp ha).2,twirl_var]
    apply (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left
      ((var_single v π G s a).trans hv) hn) (hd a)).trans
    unfold N
    exact le_of_eq (by ring)
  have ht : ∑ u, tailMass (unionLabels G s t) (sample v π G s u) ≤ N*(B/(4*(2:ℝ)^t)) := by
    unfold tailMass
    rw [sum_comm]
    apply le_trans _ (mul_le_mul_of_nonneg_left hπ hn)
    rw [mul_sum]
    apply sum_le_sum
    intro a ha
    have hz : sector G a ≠ s := fun h =>
      (mem_compl.mp ha) (subset_union G s t (mem_filter.mpr ⟨mem_univ _,h⟩))
    simpa only [keep,if_neg hz,sub_zero,N] using (twirl_var v π G s a).le
  obtain ⟨u,_,hu⟩ := exists_le_of_sum_le (s := univ)
    (f := fun u => (∑ a ∈ labels G s, Complex.normSq (sample v π G s u a - 1)*D a) +
      c*tailMass (unionLabels G s t) (sample v π G s u))
    (g := fun _ => (∑ a ∈ labels G s, D a)/4 + c*(B/(4*(2:ℝ)^t))) univ_nonempty (by
      rw [sum_add_distrib,← mul_sum,sum_const,card_univ,nsmul_eq_mul]
      unfold N at hh ht
      linarith [mul_le_mul_of_nonneg_left ht hc])
  exact ⟨u,hu⟩
end Projector.Current
