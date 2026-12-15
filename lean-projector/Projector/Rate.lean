import Projector.Costs
noncomputable section
namespace Projector.Current
open Finset Matrix Filter
open scoped Matrix

lemma wire_est {b d : ℝ} (h : d ≤ slope b) (hu : slope b ≤ 1) :
    wire b ≤ 1-eta*d+eta^2 := by
  apply (transport b hu).trans
  unfold eta
  linarith

lemma corr_gap {k r c : ℝ} (hk : 0 ≤ k) (hr : r ≤ 0.21507*k)
    (hc : c - 4*k*wire 0.85672 ≤ eta*(4*k + width 0.85672*(r+k*lg ((1+q)/2)))) :
    c ≤ 4*k-k/10^15 := by
  have hw : 2.7450035 ≤ width 0.85672 := by unfold width; linarith [hu]
  have hw' : 0 ≤ width 0.85672 := by linarith
  have hs : 0.93480031 ≤ slope 0.85672 ∧ slope 0.85672 ≤ 1 := by
    unfold slope
    constructor <;> nlinarith [hx.1,hx.2,hu.1,hu.2]
  have hi := mul_le_mul_of_nonneg_left
    (show r+k*lg ((1+q)/2) ≤ -0.0950156*k by
      linarith [mul_le_mul_of_nonneg_left code_log hk]) hw'
  have ht := mul_le_mul_of_nonneg_left (wire_est hs.1 hs.2) hk
  unfold eta at hc ht
  linarith [mul_le_mul_of_nonneg_right hw hk]

lemma src_gap {k l a c : ℝ} (hk : 0 ≤ k) (hl : l ≤ 1.8924651*k)
    (ha : a ≤ 0.0272251*k)
    (hc : c ≤ eta*(2.29324*k+0.85338*l+3.14662*a) + 4*k*wire 0.57331) :
    c ≤ 4*k-k/10^15 := by
  have hs : 0.99847485 ≤ slope 0.57331 ∧ slope 0.57331 ≤ 1 := by
    unfold slope
    constructor <;> nlinarith [hx.1,hx.2,hb.1,hb.2]
  have ht := mul_le_mul_of_nonneg_left (wire_est hs.1 hs.2) hk
  unfold eta at hc ht
  linarith

lemma stability_gap {k : ℕ} (s : Spectrum k) (X Y : Mat (Pair k))
    (hk : 10^24 ≤ (k:ℝ)) (hs : s.target X ≤ 4*k-k/10^15)
    (hc : s.target Y ≤ 4*k-k/10^15)
    (he : energy (X-Y-1)/2^(2*k) ≤ 1/100) : False := by
  have hw : 0 < width 0.61767 ∧ width 0.61767 ≤ 3 := by unfold width; constructor <;> linarith [hx]
  have ht := (folded s X Y).trans (add_le_add_left (max_le hs hc) _)
  let d := energy (X-Y-1)/2^(2*k)
  have hh : alpha d ≤ 1/2 := by
    have hu : Real.sqrt d ≤ 1/10 := by
      rw [Real.sqrt_le_iff]
      exact ⟨by norm_num, (show d ≤ 1/100 from he).trans (by norm_num)⟩
    unfold alpha
    rw [lg_le_iff (by positivity), ← Real.sqrt_eq_rpow]
    apply Real.le_sqrt_of_sq_le
    nlinarith [Real.sqrt_nonneg d]
  obtain ⟨K,hK,hu,h⟩ := s.comparison (X-Y) (show alpha d < 1 by linarith)
  have hz : K = 0 := by linarith
  rw [hz,mul_zero,add_zero] at h
  have hent : Real.binEntropy (alpha d)/Real.log 2 ≤ 1 :=
    (div_le_iff₀ log2pos).mpr (by simpa using Real.binEntropy_le_log_two (p := alpha d))
  have hm := mul_le_mul_of_nonneg_left hent hw.1.le
  have hp := mul_le_mul (show (1:ℝ)/2 ≤ 1-alpha d by linarith)
    (show (90:ℝ) ≤ 4*k-s.target (X-Y) by linarith) (by norm_num) (by linarith)
  unfold d at *
  linarith

def halfDim (k : ℕ) := ⌊0.107535*(k:ℝ)⌋₊
def bits (k t : ℕ) := 2*k-t+⌈lg ((k:ℝ)+1)⌉₊+24

lemma overhead {k : ℕ} (hk : 10^24 ≤ (k:ℝ)) :
    (bits k (halfDim k):ℝ) ≤ 1.8924651*k ∧ lg (4*(k:ℝ)) ≤ 0.0000001*k := by
  have hp : (1:ℝ) ≤ k := by linarith
  have ht : (halfDim k:ℝ) ≤ 0.107535*k := Nat.floor_le (by positivity)
  have ht' : 0.107535*(k:ℝ) < halfDim k + 1 := Nat.lt_floor_add_one _
  have hn : halfDim k ≤ 2*k := by exact_mod_cast (show (halfDim k:ℝ) ≤ 2*k by linarith)
  have hs : Real.sqrt (4*k) ≤ k/100000000 := by
    rw [Real.sqrt_le_iff]; constructor
    · positivity
    · nlinarith [mul_le_mul_of_nonneg_right hk (Nat.cast_nonneg (α := ℝ) k)]
  have hl := Real.log_le_rpow_div (by positivity : 0 ≤ 4*(k:ℝ)) (show (0:ℝ) < 1/2 by norm_num)
  rw [← Real.sqrt_eq_rpow] at hl
  have h4 : lg (4*(k:ℝ)) ≤ 0.00000005*k := by
    unfold lg
    rw [div_le_iff₀ log2pos]
    nlinarith [Real.log_two_gt_d9]
  have h1 := lg_mono (by positivity : 0 < (k:ℝ)+1) (show (k:ℝ)+1 ≤ 4*k by linarith)
  have hc := Nat.ceil_lt_add_one (a := lg ((k:ℝ)+1))
    (div_nonneg (Real.log_nonneg (by linarith)) log2pos.le)
  unfold bits
  rw [Nat.cast_add,Nat.cast_add,Nat.cast_sub hn,Nat.cast_mul]
  norm_num
  constructor <;> linarith

/-- Finite reconstruction goal. No rank conclusion or geometric assumption. -/
def Decoder : Prop :=
  ∀ (k t R : ℕ), 10^24 ≤ (k:ℝ) → (2:ℝ)*t ≤ 0.21507*k →
    Budget (CCZ (2*k)) (1/2) R → ∀ G : Code (2*t) k, mass G < 1 →
    ∃ (s : Bits (2*t)) (W : Mat (Pair k)), Prepared (bits k t) (4*k*R) W ∧
      energy ((2:ℂ)^(2*t) • (W*Wᴴ) - correctionM G s - 1)/2^(2*k) ≤ 1/100

theorem half_rate (sp : ∀ k, Spectrum k) (dec : Decoder) : HalfRate := by
  filter_upwards [eventually_ge_atTop (10^24 : ℕ)] with k hk
  have hk' : 10^24 ≤ (k:ℝ) := by exact_mod_cast hk
  have hp : 0 < k := by omega
  let t := halfDim k
  have ht : (t:ℝ) ≤ 0.107535*k := Nat.floor_le (by positivity)
  have hr : ((2*t:ℕ):ℝ) ≤ 0.21507*k := by push_cast; linarith
  obtain ⟨G,_,hg,hm⟩ := good_code _ _ hp hr
  obtain ⟨s,W,hw,he⟩ := dec k t _ hk' (show (2:ℝ)*t ≤ 0.21507*k by linarith) (attain _ _) G hm
  have hcor := corr_gap (Nat.cast_nonneg k) hr (swap_cost (sp k) G s hg)
  have hR := half_pos (2*k)
  have hcost := contract_cost (r := 2*t) (sp k) W (by push_cast; positivity) hw
  push_cast at hcost
  rw [lg_mul (by positivity) hR] at hcost
  obtain ⟨hl,ha⟩ := overhead hk'
  by_contra! h
  exact stability_gap (sp k) _ _ hk' (src_gap (by positivity) hl (by linarith) hcost) hcor he

end Projector.Current
