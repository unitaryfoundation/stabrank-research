import Projector.Eliminate
noncomputable section
namespace Projector
open Finset
open scoped ComplexConjugate

def ζ : ℂ := Complex.exp (Real.pi*Complex.I/4)
lemma zeta2 : ζ^2 = Complex.I := by
  unfold ζ
  rw [sq, ← Complex.exp_add, show (Real.pi:ℂ)*Complex.I/4 + Real.pi*Complex.I/4 =
    (Real.pi:ℂ)/2 * Complex.I by ring, Complex.exp_pi_div_two_mul_I]

def iph (a : ZMod 4) (x : Bit) : ℂ := Complex.I^(a*x.val : ZMod 4).val
def gate (w x y z b : Bit) :=
  iph 3 (b+x) * iph 3 (b+y) * iph 1 (w*(b+x+y)) * iph 3 (b+z)
def inputPhase (w x y b : Bit) : ℂ :=
  ζ^b.val * ζ^(b+x).val * ζ^(b+y).val * ζ^(b+x+y+w).val

lemma iph_zero (a : ZMod 4) : iph a 0 = 1 := by simp [iph]
lemma iph_three : iph 3 1 = -Complex.I := by
  change Complex.I ^ (3*(1:Bit).val : ZMod 4).val = _
  rw [show (3*(1:Bit).val : ZMod 4).val = 3 by decide, pow_succ,Complex.I_sq]
  ring
lemma iph_one : iph 1 1 = Complex.I := by
  unfold iph
  rw [show (1*(1:Bit).val : ZMod 4).val = 1 by decide, pow_one]

lemma gate_unit (w x y z b : Bit) : Complex.normSq (gate w x y z b) = 1 := by
  have hh (t : Bit) : Complex.normSq (iph 3 t) = 1 := by
    rcases binary t with rfl | rfl <;> simp [iph_three,iph_zero]
  have hi (t : Bit) : Complex.normSq (iph 1 t) = 1 := by
    rcases binary t with rfl | rfl <;> simp [iph_one,iph_zero]
  simp [gate,Complex.normSq_mul,hh,hi]

lemma bit_sum (f : Bit → ℂ) : ∑ b, f b = f 0 + f 1 := by
  rw [show (univ : Finset Bit) = {0,1} by decide,sum_pair (by decide : (0 : Bit) ≠ 1)]

lemma gate_orthogonal (w x y a b : Bit) :
    ∑ z, conj (gate w x y z a) * gate w x y z b = if a=b then (2:ℂ) else 0 := by
  by_cases h : a = b
  · subst b
    rw [bit_sum]
    simp [← Complex.normSq_eq_conj_mul_self, gate_unit]
    norm_num
  rw [if_neg h, bit_sum]
  unfold gate
  rcases binary a with rfl | rfl <;> rcases binary b with rfl | rfl <;>
    first | contradiction | (simp [bit_add,iph_three,iph_zero]; ring)

set_option maxHeartbeats 2400000 in
lemma gate_ideal (w x y z : Bit) :
    ∑ b, gate w x y z b * inputPhase w x y b =
    ((1-Complex.I)*ζ^w.val)* sign (z*(x*y)) := by
  rw [bit_sum]
  have h2 := zeta2
  have hi := Complex.I_sq
  have h0 : (0:Bit).val = 0 := by decide
  have h1 : (1:Bit).val = 1 := by decide
  rcases binary w with rfl | rfl <;> rcases binary x with rfl | rfl <;>
    rcases binary y with rfl | rfl <;> rcases binary z with rfl | rfl <;>
    simp [gate,inputPhase,sign,bit_add,iph_three,iph_zero,iph_one,h0,h1] <;> grind

end Projector
