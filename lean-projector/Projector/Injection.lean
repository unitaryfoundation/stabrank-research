import Projector.Normalize
noncomputable section
namespace Projector
open Finset
variable {r b k R : ℕ}

abbrev Encoder (r b k : ℕ) := Triple r × Bits b →ₗ[Bit] Triple k

def wordBit (L : Encoder r b k) (z : Bits (3*k)) (x : Triple r × Bits b) :=
  dot (index3 k (L x)) z

lemma synd_add (L : Encoder r b k) (z : Bits (3*k)) (x y : Triple r × Bits b) :
    wordBit L z (x+y) = wordBit L z x + wordBit L z y := by
  simp only [wordBit,map_add,dot_add]

def passes (L : Encoder r b k) (z : Bits (3*k)) :=
  ∀ y, wordBit L z (0,y) = 0

open scoped Classical in
def branch (L : Encoder r b k) (z : Bits (3*k)) (x : Triple r) :=
  if passes L z then sign (wordBit L z (x,0))*CCZ r x else 0

lemma branch_norm (L : Encoder r b k) (z : Bits (3*k)) :
    sqNorm (branch L z) ≤ 1 := by
  by_cases h : passes L z
  · have hs (a : Bit) : Complex.normSq (sign a) = 1 := by unfold sign; split <;> simp
    simp only [sqNorm,branch,if_pos h,Complex.normSq_mul,hs,one_mul]
    exact (norm_CCZ r).le
  · simp [sqNorm,branch,h]

def gain (r b k : ℕ) :=
  normBell (3*r) / (normBell (3*k) * (Fintype.card (Bits b):ℂ))

lemma inject_word (L : Encoder r b k) (hc : ∀ x y, cubic (L (x,y)) = cubic x)
    (z : Bits (3*k)) (x : Triple r) :
    gain r b k * (∑ y, fault z (L (x,y))) = branch L z x := by
  have he (y : Bits b) : fault z (L (x,y)) =
      sign (wordBit L z (x,y))*(normBell (3*k)*sign (cubic x)) := by
    rw [← hc x y]; rfl
  simp_rw [he]
  rw [← sum_mul]
  by_cases h : passes L z
  · have ha (y : Bits b) : wordBit L z (x,y) = wordBit L z (x,0) := by
      simpa [h y] using synd_add L z (x,0) (0,y)
    have hn : normBell (3*k) ≠ 0 := by
      exact inv_ne_zero (Complex.ofReal_ne_zero.mpr (Real.sqrt_pos.mpr (by positivity)).ne')
    have hm : (Fintype.card (Bits b):ℂ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_pos.ne'
    simp only [ha,sum_const,card_univ,nsmul_eq_mul,branch,if_pos h,gain,CCZ,cubic]
    field_simp
  · have hz : (∑ y, sign (wordBit L z (x,y))) = 0 := by
      unfold passes at h
      push Not at h
      obtain ⟨y,hy⟩ := h
      apply cancel_sign _ y
      intro g
      have ha := synd_add L z (x,g) (0,y)
      simp only [Prod.mk_add_mk,add_zero] at ha
      rw [ha,sign_add,show sign (wordBit L z (0,y)) = -1 from if_neg hy,mul_neg_one]
    rw [hz,zero_mul,mul_zero,branch,if_neg h]

lemma inject_span (L : Encoder r b k) (hc : ∀ x y, cubic (L (x,y)) = cubic x)
    (v : Triple k → ℂ) (hv : Span v R) (u : Bits (3*k)) :
    Span (fun x => ∑ z, sign (dot u z)*(coeffs v z*branch L z x)) R := by
  have hs := (((twirl_span hv ((index3 k).symm u)).pull L 0).sum_bits).scale (gain r b k)
  convert hs using 1
  funext x
  simp only [add_zero,twirl_full,LinearEquiv.apply_symm_apply]
  rw [sum_comm (f := fun y z => sign (dot u z)*(coeffs v z*fault z (L (x,y)))),mul_sum]
  apply sum_congr rfl
  intro z _
  rw [← inject_word L hc, ← mul_sum, ← mul_sum]
  ring

end Projector
