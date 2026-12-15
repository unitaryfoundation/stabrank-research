import Mathlib
/-! Quantitative estimates for Sections 2 and 3. Logs are base two. -/
noncomputable section
namespace Projector
open Real

def lg (z : ℝ) : ℝ := Real.log z / Real.log 2
def height (b : ℝ) := Real.sqrt (1-b^2)
def slope (b : ℝ) := 0.6*b + 0.8*height b
def width (b : ℝ) := 2*(b+height b)
def penalty := 4*(1-height 0.84) / width 0.84
def q := Real.exp (-(penalty * Real.log 2))

lemma ht84 : 0.54258 ≤ height 0.84 ∧ height 0.84 ≤ 0.54259 := by
  unfold height
  constructor
  · apply Real.le_sqrt_of_sq_le
    norm_num
  · rw [Real.sqrt_le_iff]
    norm_num

lemma ht50 : 0.866025 ≤ height 0.5 ∧ height 0.5 ≤ 0.867 := by
  unfold height
  constructor
  · apply Real.le_sqrt_of_sq_le
    norm_num
  · rw [Real.sqrt_le_iff]
    norm_num

lemma penalty_bounds : 0.66166 ≤ penalty ∧ penalty ≤ 1 := by
  have H := ht84
  have hw : 0 < width 0.84 := by unfold width; linarith
  unfold penalty
  rw [le_div_iff₀ hw, div_le_iff₀ hw]
  unfold width
  constructor <;> linarith

set_option maxHeartbeats 800000 in
lemma q_bounds : 1/2 ≤ q ∧ q ≤ 0.63216 := by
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
    have he := Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 0.45862) 8
    have hh : Real.exp 0.45862 ≤ Real.exp (penalty * Real.log 2) :=
      Real.exp_le_exp.mpr (by nlinarith)
    norm_num [Finset.sum_range_succ, Nat.factorial] at he
    linarith

set_option maxHeartbeats 800000 in
lemma code_log : lg ((1+q)/2) ≤ -0.2932 := by
  have h := q_bounds
  have l := Real.log_two_gt_d9
  unfold lg
  rw [div_le_iff₀ (by linarith : 0 < Real.log 2),
      Real.log_div (by linarith : 1+q ≠ 0) (by norm_num)]
  have he := Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 0.48991) 8
  norm_num [Finset.sum_range_succ, Nat.factorial] at he
  have hu : Real.log (1+q) ≤ 0.48991 := by
    rw [Real.log_le_iff_le_exp (by linarith : 0 < 1+q)]
    linarith
  linarith

/-- Charging the EPR/GHZ factors in the BFG normal form. -/
lemma triangle {b A B L p q' r g : ℝ} (hb : 0 ≤ b) (hb' : b ≤ 1)
    (ha : p+q'+g ≤ A) (hc : p+r+g ≤ B) (hl : q'+r+g ≤ L) :
    2*b*p+q'+r+(1+b)*g ≤ b*(A+B)+(1-b)*L := by
  have hb0 : 0 ≤ 1-b := sub_nonneg.mpr hb'
  linear_combination b * ha + b * hc + (1-b) * hl

def eta : ℝ := 1/100000
def wire (b : ℝ) := Real.sqrt (1 - 2*eta*slope b + eta^2)

/-- The transport cost, using a fixed scale and a quadratic bound. -/
lemma transport (b : ℝ) (hs : slope b ≤ 1) :
    wire b ≤ 1-eta*slope b+eta^2 := by
  unfold wire
  rw [Real.sqrt_le_iff]
  constructor
  · unfold eta; linarith
  · nlinarith [sq_nonneg (eta*slope b-eta^2)]

lemma correction_gap {k r c : ℝ} (hk : 0 ≤ k) (hr : r ≤ 0.2035*k)
    (hc : c ≤ eta*(4*k + width 0.84*(r+k*lg ((1+q)/2))) + 4*k*wire 0.84) :
    c ≤ 4*k-k/10^10 := by
  have h := ht84
  have hs : slope 0.84 ≤ 1 := by unfold slope; linarith
  have hw : 0 ≤ width 0.84 := by unfold width; linarith
  have hi := mul_le_mul_of_nonneg_left
    (show r+k*lg ((1+q)/2) ≤ -0.0897*k by
      linarith [mul_le_mul_of_nonneg_left code_log hk]) hw
  have ht := mul_le_mul_of_nonneg_left (transport _ hs) hk
  have hy := mul_le_mul_of_nonneg_left h.1 hk
  unfold slope at ht
  unfold width at hi hc
  unfold eta at hc ht
  linarith

lemma source_gap {k r j a c : ℝ} (hk : 1000000 ≤ k)
    (hr : 0.2034*k-1 ≤ r) (hj : j ≤ k/200000) (ha : a ≤ 0.0582*k)
    (hc : c ≤ eta*(4*k-(r-1)+3*(j+a)) + 4*k*wire 0.5) :
    c ≤ 4*k-k/10^10 := by
  have h := ht50
  have hs : slope 0.5 ≤ 1 := by unfold slope; linarith
  have kn : 0 ≤ k := by linarith
  have ht := mul_le_mul_of_nonneg_left (transport _ hs) kn
  have hy := mul_le_mul_of_nonneg_left h.1 kn
  unfold slope at ht
  unfold eta at hc ht
  linarith

/-- The extra term in ATG 8.1 vanishes at the centre of the rectangle. -/
lemma center {nA nB K : ℝ} (lo : 0 ≤ K)
    (hi : K ≤ nA+nB+nA+nB-2*(nA+nB)) : K = 0 := by linarith

end Projector
