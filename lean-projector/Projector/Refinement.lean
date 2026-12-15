import Projector.Rates
noncomputable section
namespace Projector
open Real Filter Asymptotics
open scoped Topology

/-- Smaller code dimension suggested in the review of PR 15. -/
def Refined (k a e : ℝ) : Prop := ∃ H : Estimates k a e, (H.r:ℝ) ≤ 0.2034*k

theorem refined_finite {k a e c x : ℝ} (h : Refined k a (e^2)) (hk : 10^12 ≤ k)
    (hc : 0 < c) (hlarge : 2*lg c + 14 ≤ 0.00009*k)
    (hx : 0.10175*k ≤ x) (he : 0 ≤ e) (hs : e ≤ c*(2:ℝ)^(-x)) : 0.0582*k < a := by
  obtain ⟨H, hr⟩ := h
  apply finite_ccz_at H hk (sq_nonneg _)
  have hj : 0 < 2*k+1 := by linarith
  calc
    _ ≤ (2:ℝ)^H.r * (2*k+1)^2 * (c*(2:ℝ)^(-x))^2 := by gcongr
    _ ≤ (2:ℝ)^(-(14:ℝ)) := by
      rw [← lg_le_iff (by positivity), lg_mul (by positivity) (by positivity),
        lg_mul (by positivity) (by positivity), lg_pow, sq (2*k+1), sq (c*(2:ℝ)^(-x)),
        lg_mul hj hj, lg_mul (by positivity) (by positivity), lg_mul hc (by positivity),
        lg_rpow]
      linarith [log_labels hk]
    _ ≤ 1/10000 := by
      rw [Real.rpow_neg (by norm_num : (0:ℝ) ≤ 2)]
      norm_num

def ExpError (e : ℕ → ℝ) (c : ℝ) : Prop :=
  (∀ n, 0 ≤ e n) ∧ e =O[atTop] (fun n : ℕ => (2:ℝ)^(-(c*n)))

lemma exp_tail {e : ℕ → ℝ} {c : ℝ} (h : ExpError e c) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ n : ℕ in atTop,
      e n ≤ C*(2:ℝ)^(-(c*n)) ∧ 2*lg C + 14 ≤ 0.00009*(((n/4:ℕ)):ℝ) := by
  obtain ⟨C,hC,hb⟩ := h.2.exists_pos
  refine ⟨C,hC,?_⟩
  obtain ⟨N,hN⟩ := exists_nat_gt ((2*lg C+14)/0.00009)
  filter_upwards [hb.bound, eventually_ge_atTop (4*N)] with n he hn
  rw [Real.norm_of_nonneg (h.1 n), Real.norm_of_nonneg (by positivity :
    (0:ℝ) ≤ (2:ℝ)^(-(c*n)))] at he
  have hh : (N:ℝ) ≤ ((n/4:ℕ):ℝ) := by exact_mod_cast (show N ≤ n/4 by omega)
  rw [div_lt_iff₀ (by norm_num : (0:ℝ) < 0.00009)] at hN
  exact ⟨he, by linarith⟩

theorem refined_ccz_rate {e a : ℕ → ℝ} (h : ExpError e 0.10175)
    (upper : ∀ᶠ n : ℕ in atTop, a n / n ≤ 3)
    (build : ∀ᶠ n : ℕ in atTop, (Refined n (a n) (e n ^ 2))) :
    0.0582 ≤ liminf (fun n : ℕ => a n / n) atTop := by
  obtain ⟨C,hC,hT⟩ := exp_tail h
  apply le_liminf_of_le (isCoboundedUnder_ge_of_eventually_le _ upper)
  filter_upwards [hT, build, eventually_ge_atTop (10^12 : ℕ)] with n he hb hn
  have hn' : 10^12 ≤ (n:ℝ) := by exact_mod_cast hn
  have hdiv : ((n/4:ℕ):ℝ) ≤ n := by exact_mod_cast Nat.div_le_self n 4
  apply (le_div_iff₀ (show (0:ℝ) < n by linarith)).mpr
  exact (refined_finite hb hn' hC (by linarith [he.2]) le_rfl (h.1 n) he.1).le

/-- The length lost by the four-T conversion is bounded by three. -/
theorem refined_t_rate {e a : ℕ → ℝ} (h : ExpError e 0.0254375)
    (upper : ∀ᶠ n : ℕ in atTop, a n / n ≤ 1)
    (build : ∀ᶠ n : ℕ in atTop, (Refined ((n/4:ℕ):ℝ) (a n) (e n ^ 2))) :
    0.01455 ≤ liminf (fun n : ℕ => a n / n) atTop := by
  obtain ⟨C,hC,hT⟩ := exp_tail h
  have ev : ∀ᶠ n : ℕ in atTop, 0.01455*n-1 < a n := by
    filter_upwards [hT, build, eventually_ge_atTop (4*10^12 : ℕ)] with n he hb hn
    let k := n/4
    have hu : 4*(k:ℝ) ≤ n := by exact_mod_cast (show 4*k ≤ n by unfold k; omega)
    have hl : (n:ℝ) ≤ 4*(k:ℝ)+3 := by exact_mod_cast (show n ≤ 4*k+3 by unfold k; omega)
    have hk : 10^12 ≤ (k:ℝ) := by exact_mod_cast (show 10^12 ≤ k by unfold k; omega)
    have hx := refined_finite hb hk hC he.2 (by linarith : 0.10175*(k:ℝ) ≤ 0.0254375*n) (h.1 n) he.1
    linarith
  have lo : ∀ᶠ n : ℕ in atTop, (-1:ℝ) ≤ a n / n := by
    filter_upwards [ev, eventually_ge_atTop (1:ℕ)] with n he hn
    have hh : (1:ℝ) ≤ n := by exact_mod_cast hn
    rw [le_div_iff₀ (by linarith : (0:ℝ) < n)]
    linarith
  rw [le_liminf_iff (isCoboundedUnder_ge_of_eventually_le _ upper) ⟨-1, lo⟩]
  intro y hy
  obtain ⟨N, hN⟩ := exists_nat_gt (1/(0.01455-y))
  filter_upwards [ev, eventually_ge_atTop N] with n he hn
  have hgt := hN.trans_le (Nat.cast_le.mpr hn)
  have hn' : (0:ℝ) < n := by exact lt_trans (by apply div_pos <;> linarith) hgt
  rw [div_lt_iff₀ (by linarith : 0 < 0.01455-y)] at hgt
  rw [lt_div_iff₀ hn']
  linarith

end Projector
