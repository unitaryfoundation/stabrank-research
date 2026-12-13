import Projector.Geometry
noncomputable section
namespace Projector
open Real

lemma log2pos : 0 < Real.log 2 := by linarith [Real.log_two_gt_d9]

lemma lg_mono {x y : ℝ} (hx : 0 < x) (h : x ≤ y) : lg x ≤ lg y :=
  div_le_div_of_nonneg_right (Real.log_le_log hx h) log2pos.le

lemma lg_pow (n : ℕ) : lg ((2:ℝ)^n) = n := by
  unfold lg
  rw [Real.log_pow]
  exact mul_div_cancel_right₀ _ log2pos.ne'

lemma lg_mul {x y : ℝ} (hx : 0 < x) (hy : 0 < y) : lg (x*y) = lg x+lg y := by
  unfold lg
  rw [Real.log_mul hx.ne' hy.ne', add_div]

lemma lg_rpow (z : ℝ) : lg ((2:ℝ)^z) = z := by
  unfold lg
  rw [Real.log_rpow (by norm_num : (0:ℝ) < 2)]
  exact mul_div_cancel_right₀ _ log2pos.ne'

lemma lg_le_iff {x z : ℝ} (hx : 0 < x) : lg x ≤ z ↔ x ≤ (2:ℝ)^z := by
  rw [← Real.log_le_log_iff hx (by positivity : 0 < (2:ℝ)^z),
      Real.log_rpow (by norm_num : (0:ℝ) < 2)]
  exact div_le_iff₀ log2pos

lemma le_lg_iff {x z : ℝ} (hx : 0 < x) : z ≤ lg x ↔ (2:ℝ)^z ≤ x := by
  rw [← Real.log_le_log_iff (by positivity : 0 < (2:ℝ)^z) hx,
      Real.log_rpow (by norm_num : (0:ℝ) < 2)]
  exact le_div_iff₀ log2pos

lemma log_labels {k : ℝ} (hk : 10^12 ≤ k) : lg (2*k+1) ≤ k/200000 := by
  have hn : 0 < 2*k+1 := by linarith
  have hs : Real.sqrt (2*k+1) ≤ k/700000 := by
    rw [Real.sqrt_le_iff]
    constructor
    · linarith
    · nlinarith
  have hl := Real.log_le_rpow_div hn.le (show (0:ℝ) < 1/2 by norm_num)
  rw [← Real.sqrt_eq_rpow] at hl
  unfold lg
  rw [div_le_iff₀ log2pos]
  nlinarith [Real.log_two_gt_d9]

def beta (J e : ℝ) := 4 * J^2 * e
def alpha (d : ℝ) := lg (1+3*Real.sqrt d)

/-- e is the squared input error, d is the squared relative output error. -/
lemma small_error {e J D d : ℝ} (he : 0 ≤ e) (hD : 1 ≤ D)
    (hs : D*J^2*e ≤ 1/10000)
    (hd : d ≤ 3*D*(2*beta J e + beta J e ^ 2)) : alpha d ≤ 1/2 := by
  have hb : 0 ≤ beta J e := by unfold beta; positivity
  have hu : D*beta J e ≤ 4/10000 := by unfold beta; linarith
  have hu' : beta J e ≤ 4/10000 := by nlinarith
  have hd' : d ≤ 1/100 := by
    have := mul_le_mul hu hu' hb (by norm_num)
    nlinarith
  have hs' : Real.sqrt d ≤ 1/10 := by rw [Real.sqrt_le_iff]; constructor <;> linarith
  unfold alpha
  rw [lg_le_iff (by positivity), ← Real.sqrt_eq_rpow]
  apply Real.le_sqrt_of_sq_le
  nlinarith [Real.sqrt_nonneg d]

/-- Scalar consequences required of the reconstruction at a single length.
This interface does not assert existence of any of the tensors. -/
structure Estimates (k a e : ℝ) where
  r : ℕ
  floor_lo : 0.2034*k-1 ≤ r
  floor_hi : (r:ℝ) ≤ 0.2035*k
  source : ℝ
  correction : ℝ
  cost : ℝ
  error : ℝ
  covariance : error ≤ 3*(2:ℝ)^r*(2*beta (2*k+1) e + beta (2*k+1) e ^ 2)
  src : source ≤ eta*(4*k-(r-1:ℝ)+3*(lg (2*k+1)+a)) + 4*k*wire 0.5
  corr : correction ≤ eta*(4*k + width 0.84*(r+k*lg ((1+q)/2))) + 4*k*wire 0.84
  fold : cost ≤ max source correction + 2.8
  stable : alpha error < 1 →
    (1-alpha error)*(4*k-cost) ≤ 2.8*(Real.binEntropy (alpha error)/Real.log 2)

theorem finite_ccz_at {k a e : ℝ} (h : Estimates k a e) (hk : 10^12 ≤ k)
    (he : 0 ≤ e) (hs : (2:ℝ)^h.r*(2*k+1)^2*e ≤ 1/10000) :
    0.0582*k < a := by
  by_contra! ha
  have h1 := source_gap (by linarith : 1000000 ≤ k) h.floor_lo (log_labels hk) ha h.src
  have h2 := correction_gap (by linarith : 0 ≤ k) h.floor_hi h.corr
  have hc := h.fold.trans (add_le_add_left (max_le h1 h2) 2.8)
  have hh : alpha h.error ≤ 1/2 := by
    apply small_error he (one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2)) _ h.covariance
    exact hs
  have hst := h.stable (by linarith)
  have hb : Real.binEntropy (alpha h.error)/Real.log 2 ≤ 1 :=
    (div_le_iff₀ log2pos).mpr (by simpa using
      (Real.binEntropy_le_log_two (p := alpha h.error)))
  have ht := mul_le_mul (show (1:ℝ)/2 ≤ 1-alpha h.error by linarith)
    (show (90:ℝ) ≤ 4*k-h.cost by linarith) (by norm_num) (by linarith)
  linarith

theorem finite_ccz {k a e : ℝ} (h : Estimates k a e) (hk : 10^12 ≤ k)
    (he : 0 ≤ e) (hs : (2:ℝ)^(0.2035*k)*(2*k+1)^2*e ≤ 1/10000) :
    0.0582*k < a := by
  have hr : (2:ℝ)^h.r ≤ (2:ℝ)^(0.2035*k) := by
    rw [← Real.rpow_natCast]
    exact Real.rpow_le_rpow_of_exponent_le (by norm_num) h.floor_hi
  exact finite_ccz_at h hk he ((by gcongr : (2:ℝ)^h.r*(2*k+1)^2*e ≤
    (2:ℝ)^(0.2035*k)*(2*k+1)^2*e).trans hs)

end Projector
