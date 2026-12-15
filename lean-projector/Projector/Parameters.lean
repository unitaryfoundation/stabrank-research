import Projector.LinearFidelity
import Projector.Comparison

/-! Rational certificates for the parameters in Section 5. We take the
transport scale 10^(-8) and an even code dimension 2 floor(0.107535 k). -/
noncomputable section
namespace Projector.Current
open Real Finset
def slope (b : ℝ) := 0.61767*b + height 0.61767*height b
def penalty := 4*(1-height 0.85672) / width 0.85672
def q := Real.exp (-(penalty * Real.log 2))
lemma hx : 0.786437391 ≤ height 0.61767 ∧ height 0.61767 ≤ 0.786437392 := by
  unfold height
  constructor
  · apply Real.le_sqrt_of_sq_le
    norm_num
  · rw [Real.sqrt_le_iff]
    norm_num

lemma hu : 0.515781777 ≤ height 0.85672 ∧ height 0.85672 ≤ 0.515781778 := by
  unfold height
  constructor
  · apply Real.le_sqrt_of_sq_le
    norm_num
  · rw [Real.sqrt_le_iff]
    norm_num

lemma hb : 0.819338540 ≤ height 0.57331 ∧ height 0.57331 ≤ 0.819338541 := by
  unfold height
  constructor
  · apply Real.le_sqrt_of_sq_le
    norm_num
  · rw [Real.sqrt_le_iff]
    norm_num


lemma penalty_bounds : 0.7055994 ≤ penalty ∧ penalty ≤ 1 := by
  have H := hu
  have hw : 0 < width 0.85672 := by unfold width; linarith
  unfold penalty
  rw [le_div_iff₀ hw, div_le_iff₀ hw]
  unfold width
  constructor <;> linarith

set_option maxHeartbeats 1800000 in
lemma q_bounds : 1/2 ≤ q ∧ q ≤ 0.6131877 := by
  have h := penalty_bounds
  have l := Real.log_two_gt_d9
  unfold q
  rw [Real.exp_neg, ← one_div]
  constructor
  · apply one_div_le_one_div_of_le (Real.exp_pos _)
    rw [← Real.exp_log (by norm_num : (0:ℝ) < 2)]
    simp only [Real.log_exp, Real.exp_le_exp]
    nlinarith
  · rw [div_le_iff₀ (Real.exp_pos _)]
    have he := Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 0.48908423) 11
    have hh : Real.exp 0.48908423 ≤ Real.exp (penalty * Real.log 2) :=
      Real.exp_le_exp.mpr (by nlinarith)
    norm_num [Finset.sum_range_succ, Nat.factorial] at he
    linarith

set_option maxHeartbeats 1800000 in
lemma code_log : lg ((1+q)/2) ≤ -0.3100856 := by
  have h := q_bounds
  have l := Real.log_two_gt_d9
  unfold lg
  rw [div_le_iff₀ (by linarith : 0 < Real.log 2),
      Real.log_div (by linarith : 1+q ≠ 0) (by norm_num)]
  have he := Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 0.47821217) 11
  norm_num [Finset.sum_range_succ, Nat.factorial] at he
  have hu : Real.log (1+q) ≤ 0.47821217 := by
    rw [Real.log_le_iff_le_exp (by linarith : 0 < 1+q)]
    linarith
  linarith


def eta : ℝ := 1/100000000
def wire (b : ℝ) := Real.sqrt (1 - 2*eta*slope b + eta^2)

/-- The transport cost, using a fixed scale and a quadratic bound. -/
lemma transport (b : ℝ) (hs : slope b ≤ 1) :
    wire b ≤ 1-eta*slope b+eta^2 := by
  unfold wire
  rw [Real.sqrt_le_iff]
  constructor
  · unfold eta; linarith
  · nlinarith [sq_nonneg (eta*slope b-eta^2)]


variable {r k : ℕ}
def weight (x : Bits k) := q ^ wt x

lemma weight_sum (k : ℕ) : ∑ x : Bits k, weight x = (1+q)^k := by
  let g (i : Fin k) (b : Bit) := if b ≠ 0 then q else (1:ℝ)
  have he : ∀ x : Bits k, weight x = ∏ i, g i (x i) := by
    intro x
    unfold weight wt g
    rw [← Finset.prod_filter, prod_const]
  have hbit : (univ : Finset Bit) = {0, 1} := by decide
  have hg : ∀ i, ∑ b, g i b = 1+q := by intro i; rw [hbit]; simp [g]
  simp_rw [he]
  rw [← Fintype.prod_sum (κ := fun _ => Bit) g]
  simp [hg]

def mass (G : Code r k) := ∑ d ∈ univ.erase (0 : Bits r), weight (G d)

theorem random_code (r k : ℕ) :
    ∃ G : Code r k, mass G ≤ (2:ℝ)^r*((1+q)/2)^k := by
  classical
  letI : Fintype (Code r k) := Fintype.ofInjective
    (fun G : Code r k => (G : Bits r → Bits k)) DFunLike.coe_injective
  let M := (Fintype.card (Code r k) : ℝ)
  have hu : ∀ d ∈ univ.erase (0 : Bits r),
      (∑ G : Code r k, weight (G d)) = M * ((1+q)/2)^k := by
    intro d hd
    have hh := uniform_sum (evalCode k d) (uniform_bits (mem_erase.mp hd).1) weight
    rw [weight_sum] at hh
    have hn : (Fintype.card (Bits k):ℝ) = 2^k := by simp [Bits, Bit, ZMod.card]
    rw [hn] at hh
    rw [div_pow, ← mul_div_assoc, eq_div_iff (by positivity)]
    rw [mul_comm]
    exact hh
  have hm : 0 ≤ M := by unfold M; positivity
  have hq : 0 ≤ q := by linarith [q_bounds]
  have hbound : ∑ G : Code r k, mass G ≤ ∑ _G : Code r k, (2:ℝ)^r*((1+q)/2)^k := by
    unfold mass
    rw [sum_comm]
    calc
      _ = ∑ _ ∈ univ.erase (0 : Bits r), M*((1+q)/2)^k := sum_congr rfl hu
      _ ≤ ∑ _ : Bits r, M*((1+q)/2)^k :=
        sum_le_sum_of_subset_of_nonneg (erase_subset _ _) (by intros; positivity)
      _ = _ := by
        simp only [sum_const, card_univ, nsmul_eq_mul]
        have hn : (Fintype.card (Bits r):ℝ) = 2^r := by simp [Bits, Bit, ZMod.card]
        rw [hn]
        unfold M
        ring
  obtain ⟨G, _, hG⟩ := exists_le_of_sum_le univ_nonempty hbound
  exact ⟨G,hG⟩

theorem good_code (r k : ℕ) (hk : 0 < k) (hr : (r:ℝ) ≤ 0.21507*k) :
    ∃ G : Code r k, Function.Injective G ∧ mass G ≤ (2:ℝ)^r*((1+q)/2)^k ∧ mass G < 1 := by
  obtain ⟨G,hG⟩ := random_code r k
  have hq : 0 < q := by linarith [q_bounds]
  have h0 : 0 < (1+q)/2 := by positivity
  have hh : mass G < 1 := by
    refine hG.trans_lt ?_
    have hp : 0 < (2:ℝ)^r*((1+q)/2)^k := by positivity
    by_contra! h
    have hl := lg_mono zero_lt_one h
    rw [lg_mul (by positivity) (by positivity), lg_pow] at hl
    have he : lg (((1+q)/2)^k) = k*lg ((1+q)/2) := by
      unfold lg; rw [Real.log_pow, mul_div_assoc]
    have he' : lg 1 = 0 := by simp [lg]
    have hk' : (0:ℝ) < k := by exact_mod_cast hk
    linarith [mul_le_mul_of_nonneg_left code_log hk'.le]
  refine ⟨G, (injective_iff_map_eq_zero G).mpr ?_, hG, hh⟩
  intro d hd
  by_contra hn
  have hle : weight (G d) ≤ mass G := single_le_sum
    (f := fun i => weight (G i)) (by intros; unfold weight; positivity)
    (mem_erase.mpr ⟨hn,mem_univ _⟩)
  rw [hd] at hle
  have ho : weight (0 : Bits k) = 1 := by simp [weight, wt]
  linarith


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


end Projector.Current
