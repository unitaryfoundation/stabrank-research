import Projector.Coding
noncomputable section
namespace Projector
open Finset
variable {k r : ℕ}

lemma sign_sum {I : Type} (s : Finset I) (f : I → Bit) :
    sign (∑ i ∈ s, f i) = ∏ i ∈ s, sign (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [sign]
  | @insert a s h ih => rw [sum_insert h, prod_insert h, sign_add, ih]

lemma one_site (b : Bit) : ∑ x : Bit, ∑ y : Bit, sign (b*(x*y)) =
    (4:ℂ) * (if b ≠ 0 then 1/2 else 1) := by
  have hh : (univ : Finset Bit) = {0, 1} := by decide
  have he : b = 0 ∨ b = 1 := (by decide : ∀ b : Bit, b = 0 ∨ b = 1) b
  rcases he with rfl | rfl <;> norm_num [hh, sign]

lemma swap_trace (d : Bits k) :
    ∑ a : Pair k, sign (dot d (a.1*a.2)) = (4:ℂ)^k*(1/2:ℂ)^wt d := by
  rw [Fintype.sum_prod_type]
  simp only [dot, Pi.mul_apply, sign_sum]
  have hi (x : Bits k) :
      ∑ y : Bits k, ∏ i, sign (d i * (x i * y i)) =
        ∏ i, ∑ b : Bit, sign (d i * (x i * b)) :=
    (Fintype.prod_sum (κ := fun _ => Bit)
      (fun i b => sign (d i * (x i * b)))).symm
  simp_rw [hi]
  rw [← Fintype.prod_sum (κ := fun _ => Bit) (fun i a => ∑ b, sign (d i * (a*b)))]
  simp_rw [one_site]
  rw [prod_mul_distrib, ← prod_filter, prod_const, prod_const, card_univ, Fintype.card_fin]
  rfl

def labels (G : Code r k) (s : Bits r) :=
  univ.filter (fun a => sector G a = s)

theorem sizes (G : Code r k) (s : Bits r) (hm : mass G < 1) :
    0 < (labels G s).card ∧ (labels G s).card * 2^r ≤ 2*4^k := by
  let c (d : Bits r) := sign (dot d s) * ((4:ℂ)^k * (1/2:ℂ)^wt (G d))
  have hs : ∑ d, c d = (2:ℂ)^r * (labels G s).card := by
    calc
      _ = ∑ d : Bits r, ∑ a : Pair k, sign (dot d s) * sign (dot (G d) (a.1*a.2)) := by
        apply sum_congr rfl
        intro d _
        rw [← mul_sum, swap_trace]
      _ = _ := by
        rw [sum_comm]
        simp_rw [projection_sum]
        rw [← mul_sum]
        simp [keep, labels, sum_boole]
  have hc : c 0 = (4:ℂ)^k := by simp [c, sign, dot, wt]
  have hu : ‖∑ d ∈ univ.erase (0 : Bits r), c d‖ < (4:ℝ)^k := by
    refine (norm_sum_le _ _).trans_lt ?_
    have hb (d : Bits r) : ‖c d‖ ≤ (4:ℝ)^k*weight (G d) := by
      have hh : ‖sign (dot d s)‖ = 1 := by unfold sign; split <;> simp
      simp only [c, norm_mul, norm_pow, norm_div, norm_one, hh, one_mul, weight]
      norm_num
      gcongr
      exact q_bounds.1
    refine (sum_le_sum (fun d _ => hb d)).trans_lt ?_
    rw [← mul_sum]
    exact mul_lt_of_lt_one_right (by positivity) hm
  rw [sum_erase_eq_sub (mem_univ _), hs, hc] at hu
  have hr : |(2:ℝ)^r * (labels G s).card - (4:ℝ)^k| < 4^k := by
    rw [← Real.norm_eq_abs, ← Complex.norm_real]
    push_cast
    exact hu
  rw [abs_lt] at hr
  constructor
  · by_contra! h
    have := Nat.eq_zero_of_le_zero h
    rw [this, Nat.cast_zero, mul_zero] at hr
    linarith
  · have hh : ((labels G s).card:ℝ) * 2^r ≤ 2*4^k := by linarith
    exact_mod_cast hh

end Projector
