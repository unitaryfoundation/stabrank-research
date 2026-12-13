import Projector.Bounds
noncomputable section
namespace Projector
open Real Filter Asymptotics
open scoped Topology

/-- An explicit little-o threshold suffices at both lengths k=n and k=⌊n/4⌋. -/
lemma input_small {e n k a : ℝ} (he : 0 ≤ e) (hn : 1 ≤ n) (hk : 0 ≤ k)
    (hkn : k ≤ n) (ha : 0.2035*k ≤ a+a)
    (hs : e ≤ 1/300 * ((2:ℝ)^(-a) / n)) :
    (2:ℝ)^(0.2035*k)*(2*k+1)^2*e^2 ≤ 1/10000 := by
  have hp : (0:ℝ) < 2 := by norm_num
  have hu : (2:ℝ)^(0.2035*k) ≤ ((2:ℝ)^a)^2 := by
    rw [sq, ← Real.rpow_add hp]
    exact Real.rpow_le_rpow_of_exponent_le (by norm_num) ha
  have hl : 2*k+1 ≤ 3*n := by linarith
  have hN : 0 < n := by linarith
  calc
    _ ≤ ((2:ℝ)^a)^2 * (3*n)^2 * (1/300 * ((2:ℝ)^(-a)/n))^2 := by gcongr
    _ = _ := by
      rw [Real.rpow_neg hp.le]
      have h : 0 < (2:ℝ)^a := by positivity
      field_simp
      ring

def Decays (e : ℕ → ℝ) (c : ℝ) : Prop :=
  (∀ n, 0 ≤ e n) ∧ e =o[atTop] (fun n : ℕ => (2:ℝ)^(-(c*n)) / n)

lemma eventual_error {e : ℕ → ℝ} {c : ℝ} (h : Decays e c) :
    ∀ᶠ n : ℕ in atTop, e n ≤ 1/300 * ((2:ℝ)^(-(c*n))/n) := by
  filter_upwards [isLittleO_iff.mp h.2 (by norm_num : (0:ℝ) < 1/300)] with n hn
  rwa [Real.norm_of_nonneg (h.1 n), Real.norm_of_nonneg (by positivity :
    (0:ℝ) ≤ (2:ℝ)^(-(c*n))/n)] at hn

/-- The input a is the binary logarithm of the rank. Providing witnesses
on the tail avoids any requirement on large errors at small lengths. -/
theorem ccz_rate {e a : ℕ → ℝ} (h : Decays e 0.10175)
    (upper : ∀ᶠ n : ℕ in atTop, a n / n ≤ 3)
    (build : ∀ᶠ n : ℕ in atTop, Nonempty (Estimates n (a n) (e n ^ 2))) :
    0.0582 ≤ liminf (fun n : ℕ => a n / n) atTop := by
  apply le_liminf_of_le (isCoboundedUnder_ge_of_eventually_le _ upper)
  filter_upwards [eventual_error h, build, eventually_ge_atTop (10^12 : ℕ)] with n he hb hn
  have hn' : 10^12 ≤ (n:ℝ) := by exact_mod_cast hn
  obtain ⟨w⟩ := hb
  apply (le_div_iff₀ (show (0:ℝ) < n by linarith)).mpr
  exact (finite_ccz w hn' (sq_nonneg _)
    (input_small (h.1 n) (by linarith) (by positivity) le_rfl (by linarith) he)).le

/-- The length lost by the four-T conversion is bounded by three. -/
theorem t_rate {e a : ℕ → ℝ} (h : Decays e 0.0254375)
    (upper : ∀ᶠ n : ℕ in atTop, a n / n ≤ 1)
    (build : ∀ᶠ n : ℕ in atTop, Nonempty (Estimates ((n/4:ℕ):ℝ) (a n) (e n ^ 2))) :
    0.01455 ≤ liminf (fun n : ℕ => a n / n) atTop := by
  have ev : ∀ᶠ n : ℕ in atTop, 0.01455*n-1 < a n := by
    filter_upwards [eventual_error h, build, eventually_ge_atTop (4*10^12 : ℕ)] with n he hb hn
    obtain ⟨w⟩ := hb
    let k := n/4
    have hu : 4*(k:ℝ) ≤ n := by exact_mod_cast (show 4*k ≤ n by unfold k; omega)
    have hl : (n:ℝ) ≤ 4*(k:ℝ)+3 := by exact_mod_cast (show n ≤ 4*k+3 by unfold k; omega)
    have hk : 10^12 ≤ (k:ℝ) := by exact_mod_cast (show 10^12 ≤ k by unfold k; omega)
    have hx := finite_ccz w hk (sq_nonneg _)
      (input_small (h.1 n) (by linarith) (by positivity) (by linarith) (by linarith) he)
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
