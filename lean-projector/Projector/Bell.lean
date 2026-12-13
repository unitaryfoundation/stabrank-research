import Projector.Branch
noncomputable section
namespace Projector
open Finset Matrix
open scoped Matrix
abbrev Bit := ZMod 2
abbrev Bits (k : ℕ) := Fin k → Bit
abbrev Pair (k : ℕ) := Bits k × Bits k

def sign (x : Bit) : ℂ := if x = 0 then 1 else -1

lemma bit_add (x : Bit) : x+x = 0 := by revert x; decide
lemma sign_add (x y : Bit) : sign (x+y) = sign x * sign y := by
  have hh : ∀ a b : Bit, ((a+b=0) ↔ (a=0 ↔ b=0)) := by decide
  unfold sign
  rw [if_congr (hh x y) rfl rfl]
  split_ifs <;> first | ring1 | tauto

variable {k : ℕ}
def dot (x y : Bits k) : Bit := ∑ i, x i * y i
lemma dot_add (x y z : Bits k) : dot (x+y) z = dot x z + dot y z := by
  simp [dot, add_mul, sum_add_distrib]
lemma dot_comm (x y : Bits k) : dot x y = dot y x := by
  simp [dot, mul_comm]
lemma bits_add (x : Bits k) : x+x = 0 := by funext i; simp [bit_add]

lemma ortho (y z : Bits k) :
    (∑ x : Bits k, sign (dot x y)*sign (dot x z)) =
      if y = z then (Fintype.card (Bits k) : ℂ) else 0 := by
  by_cases h : y = z
  · subst z
    simp only [← sign_add, bit_add]
    simp [sign]
  rw [if_neg h]
  have hx : ∃ i, y i ≠ z i := Function.ne_iff.mp h
  obtain ⟨i, hi⟩ := hx
  let u : Bits k := fun j => if i = j then 1 else 0
  have hu : ∀ v, dot u v = v i := by
    intro v
    simp [dot, u, ite_mul]
  have hn : y i + z i ≠ 0 := by
    exact (by decide : ∀ a b : Bit, a ≠ b → a+b ≠ 0) _ _ hi
  apply cancel_sign _ u
  intro g
  simp only [dot_add, hu, sign_add]
  have hs : sign (y i) * sign (z i) = -1 := by rw [← sign_add]; simp [sign, hn]
  linear_combination sign (dot g y) * sign (dot g z) * hs

def normBell (k : ℕ) : ℂ := ((Real.sqrt (Fintype.card (Bits k) : ℝ) : ℂ))⁻¹
def bell (k : ℕ) : Matrix (Pair k) (Pair k) ℂ :=
  Matrix.of fun p a =>
    if p.2 = p.1 + a.1 then normBell k * sign (dot p.1 a.2) else 0

lemma normal (k : ℕ) : normBell k ^ 2 * (Fintype.card (Bits k) : ℂ) = 1 := by
  have hp : (Fintype.card (Bits k) : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  unfold normBell
  rw [inv_pow, ← Complex.ofReal_pow, Real.sq_sqrt (by positivity), Complex.ofReal_natCast,
    inv_mul_cancel₀ hp]

theorem bell_orthogonal (k : ℕ) : (bell k)ᵀ * bell k = 1 := by
  ext ⟨x,y⟩ ⟨w,z⟩
  rw [Matrix.mul_apply, Fintype.sum_prod_type, Matrix.one_apply]
  by_cases hh : x = w
  · subst w
    simp only [transpose_apply, bell, of_apply, Prod.mk.injEq, true_and,
      ite_mul, zero_mul, mul_ite, mul_zero, sum_ite_eq', mem_univ, if_true]
    simp_rw [show ∀ a b : ℂ, normBell k*a*(normBell k*b) = normBell k^2*(a*b)
      from fun a b => by ring]
    rw [← mul_sum, ortho]
    split
    · exact normal k
    · exact mul_zero _
  · simp [transpose_apply, bell, ite_mul, mul_ite, hh, Ne.symm hh]

/-- Pullback along the coordinate swap. Both bits are translated by their
difference in the selected coordinates. -/
def swap (d : Bits k) (p : Pair k) : Pair k :=
  let v := d * (p.1+p.2)
  (p.1+v, p.2+v)

def swapM (d : Bits k) : Matrix (Pair k) (Pair k) ℂ :=
  Matrix.of fun p t => if swap d p = t then 1 else 0

lemma swap_eigen (d : Bits k) (p a : Pair k) :
    bell k (swap d p) a = sign (dot d (a.1*a.2)) * bell k p a := by
  let v := d * (p.1+p.2)
  have he : p.2+v = p.1+v+a.1 ↔ p.2 = p.1+a.1 := by
    rw [add_right_comm p.1 v a.1, add_left_inj]
  change (if p.2+v = p.1+v+a.1 then normBell k * sign (dot (p.1+v) a.2) else 0) = _
  rw [if_congr he rfl rfl]
  by_cases h : p.2 = p.1+a.1
  · have hv : v = d*a.1 := by unfold v; rw [h, ← add_assoc, bits_add, zero_add]
    have hd : dot (d*a.1) a.2 = dot d (a.1*a.2) := by simp [dot, mul_assoc]
    simp only [bell, of_apply, h, if_true, hv, dot_add, hd, sign_add]
    ring
  · simp [h, bell]

theorem swap_diagonal (d : Bits k) (p a : Pair k) :
    (swapM d * bell k) p a = sign (dot d (a.1*a.2))*bell k p a := by
  simp [Matrix.mul_apply, swapM, ite_mul, swap_eigen]

end Projector
