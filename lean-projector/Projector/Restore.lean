import Projector.Branch
noncomputable section
namespace Projector
open Finset Matrix
open scoped Matrix ComplexOrder
variable {ι Ω : Type} [Fintype ι] [Fintype Ω]
abbrev Mat (ι : Type) := Matrix ι ι ℂ
def energy (A : Mat ι) := (Aᴴ * A).trace.re
def gram (E : Ω → Mat ι) := ∑ b, (E b)ᴴ * E b

lemma energy_nonneg (A : Mat ι) : 0 ≤ energy A :=
  (Complex.nonneg_iff.mp (posSemidef_conjTranspose_mul_self A).trace_nonneg).1

lemma energy_star (A : Mat ι) : energy Aᴴ = energy A := by
  unfold energy
  rw [conjTranspose_conjTranspose, trace_mul_comm]

lemma energy_product (A B : Mat ι) :
    energy (A * Bᴴ) = ((Aᴴ * A) * (Bᴴ * B)).trace.re := by
  unfold energy
  rw [conjTranspose_mul, conjTranspose_conjTranspose, Matrix.mul_assoc,
      trace_mul_comm B]
  simp only [Matrix.mul_assoc]

/-- Summation over the product of two independent copies is essential. -/
theorem independent (E F : Ω → Mat ι) :
    ∑ i, ∑ j, energy (E i * (F j)ᴴ) = (gram E * gram F).trace.re := by
  unfold gram
  rw [Finset.sum_mul]
  simp only [energy_product, Finset.mul_sum, trace_sum, Complex.re_sum]

set_option maxHeartbeats 600000 in
lemma energy_three (A B C : Mat ι) :
    energy (A+B+C) ≤ 3*(energy A + energy B + energy C) := by
  have ab := energy_nonneg (A-B)
  have bc := energy_nonneg (B-C)
  have ac := energy_nonneg (A-C)
  unfold energy at *
  simp only [conjTranspose_add, conjTranspose_sub, add_mul, mul_add, sub_mul, mul_sub,
    trace_add, trace_sub, Complex.add_re, Complex.sub_re] at *
  linarith

lemma test_gram (E : Ω → Mat ι) (U W : Mat ι) (b : ℝ)
    (h : ((b:ℂ) • (Uᴴ*U) - gram E).PosSemidef) :
    ∑ i, energy (E i * Wᴴ) ≤ b * energy (U * Wᴴ) := by
  have ht := (Complex.nonneg_iff.mp (h.mul_mul_conjTranspose_same W).trace_nonneg).1
  rw [trace_mul_cycle, mul_sub, Matrix.mul_smul, trace_sub, trace_smul,
      Complex.sub_re, smul_eq_mul] at ht
  simp only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero] at ht
  rw [trace_mul_comm (Wᴴ*W) (Uᴴ*U), trace_mul_comm (Wᴴ*W) (gram E)] at ht
  simp only [gram, Finset.sum_mul, trace_sum, Complex.re_sum] at ht
  simp only [energy_product]
  exact sub_nonneg.mp ht

lemma mixed_comm (A B : Mat ι) : energy (A * Bᴴ) = energy (B * Aᴴ) := by
  rw [energy_product, energy_product, trace_mul_comm]

def deviation (U A B : Mat ι) := (U+A)*(U+B)ᴴ - U*Uᴴ

/-- Selection without a matrix-valued expectation. b is the covariance
bound scaled by the number of draws. -/
theorem restore_tested [Nonempty Ω] (U : Mat ι) (E : Ω → Mat ι)
    (β M : ℝ) (hb : 0 ≤ β) (hu : energy (U*Uᴴ) ≤ M)
    (bound : ∀ W, ∑ i, energy (E i * Wᴴ) ≤ (Fintype.card Ω : ℝ)*β * energy (U * Wᴴ)) :
    ∃ i j, energy (deviation U (E i) (E j)) ≤ 3*(2*β+β^2)*M := by
  let N := (Fintype.card Ω : ℝ)
  have hN : 0 < N := by unfold N; positivity
  have hm := (bound U).trans (mul_le_mul_of_nonneg_left hu (by positivity))
  obtain ⟨i,_,hi⟩ := exists_le_of_sum_le (f := fun i => energy (E i * Uᴴ))
    (g := fun _ => β*M) univ_nonempty (by
      rw [sum_const, card_univ, nsmul_eq_mul, ← mul_assoc]; exact hm)
  have h2 := bound (E i)
  rw [mixed_comm U (E i)] at h2
  have h3 := h2.trans (mul_le_mul_of_nonneg_left hi (by positivity))
  obtain ⟨j,_,hj⟩ := exists_le_of_sum_le
    (f := fun j => energy (E j * Uᴴ) + energy (E j * (E i)ᴴ))
    (g := fun _ => β*M + β^2*M) univ_nonempty (by
      rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul]
      change _ ≤ N * _
      linarith)
  refine ⟨i,j,?_⟩
  have hd : deviation U (E i) (E j) = E i * Uᴴ + U * (E j)ᴴ + E i * (E j)ᴴ := by
    unfold deviation
    rw [conjTranspose_add, add_mul, mul_add, mul_add]
    abel
  rw [hd]
  rw [mixed_comm (E j) U, mixed_comm (E j) (E i)] at hj
  linarith [energy_three (E i * Uᴴ) (U * (E j)ᴴ) (E i * (E j)ᴴ)]

theorem restore [Nonempty Ω] (U : Mat ι) (E : Ω → Mat ι)
    (β M : ℝ) (hb : 0 ≤ β) (hu : energy (U*Uᴴ) ≤ M)
    (h : ((((Fintype.card Ω : ℝ)*β : ℝ) : ℂ) • (Uᴴ*U) - gram E).PosSemidef) :
    ∃ i j, energy (deviation U (E i) (E j)) ≤ 3*(2*β+β^2)*M := by
  exact restore_tested U E β M hb hu (fun W => test_gram E U W _ h)

end Projector
