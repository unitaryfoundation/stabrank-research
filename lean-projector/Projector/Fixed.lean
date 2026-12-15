import Projector.Bounds
noncomputable section
namespace Projector

lemma lg_natpow {x : ℝ} (n : ℕ) : lg (x^n) = n*lg x := by
  unfold lg
  rw [Real.log_pow, mul_div_assoc]

lemma alphabet : 31/4 ≤ lg 255 := by
  have hh := lg_mono (by norm_num : (0:ℝ) < 2^31) (by norm_num : (2:ℝ)^31 ≤ 255^4)
  rw [lg_pow, lg_natpow] at hh
  norm_num at hh
  linarith

lemma tower_numbers (v : ℕ) (hv : 1 ≤ v) :
    let u := 2*v
    let r := 130*u
    let t := 9*v
    let s := (r+3)/4
    let d := 32*u+s+t-1
    let P := 3*d+1
    s = 65*v ∧ d = 69*u-1 ∧ P = 207*u-2 ∧
      s+P ≤ 240*u ∧ 108*P = 22356*u-216 := by
  dsimp
  omega

lemma tower_error {u f : ℝ} {j t : ℕ} (h : 10^12 ≤ u) (ht : 2*(t:ℝ) = 9*u)
    (hf : 0 < f) (hf' : -(7.46*u) ≤ j*lg f) :
    (2:ℝ)^(0.2035*(130*u))*(2*(130*u)+1)^2 * (1/(f^j*255^t)) ≤ 1/10000 := by
  have U : 10^12 ≤ 130*u := by linarith
  have hp : 0 < 2*(130*u)+1 := by linarith
  have hl := log_labels U
  have ha := mul_le_mul_of_nonneg_left alphabet (Nat.cast_nonneg (α := ℝ) t)
  have hc : lg 10000 ≤ 14 := by
    have := lg_mono (by norm_num : (0:ℝ) < 10000) (by norm_num : (10000:ℝ) ≤ 2^14)
    rw [lg_pow] at this
    norm_num at this
    exact this
  rw [← mul_div_assoc, mul_one, div_le_div_iff₀ (by positivity) (by norm_num), one_mul]
  rw [← Real.log_le_log_iff (by positivity) (by positivity)]
  apply (div_le_div_iff_of_pos_right log2pos).mp
  change lg _ ≤ lg _
  rw [lg_mul (by positivity) (by norm_num), lg_mul (by positivity) (by positivity),
      lg_rpow, lg_natpow, lg_mul (by positivity) (by positivity), lg_natpow, lg_natpow]
  push_cast
  linarith

lemma tower_level (l : ℕ) : 16^(l+1) = 2*(8*16^l) ∧ l+1 < 2*(8*16^l) := by
  have he : 16^(l+1) = 2*(8*16^l) := by rw [pow_succ]; ring
  exact ⟨he, he ▸ Nat.lt_pow_self (by decide : 1 < 16)⟩

/-- Only one sufficiently large tower level is required. The argument
uses j = floor(N/m)+1, including when m divides N. -/
theorem fixed_general {b d m : ℕ} (hd : 0 < (d:ℝ))
    (hbudget : 207*(b:ℝ)+1 ≤ 7.46*d) (hm : 0 < m) {f a : ℝ}
    (hf : (2:ℝ)^(-((m:ℝ)/d)) ≤ f)
    (build : ∀ i v j : ℕ, 16^i = 2*v → 1 ≤ v → b*(207*(2*v)-2) ≤ m*j →
      ∃ e : ℝ, 0 ≤ e ∧ e ≤ 1/(f^j*255^(9*v)) ∧
        Nonempty (Estimates (130*(2*(v:ℝ))) (j*a) e)) :
    (m:ℝ)/d ≤ a := by
  let l := m+10^12
  let v := 8*16^l
  let u := 2*v
  have he : 16^(l+1) = u := (tower_level l).1
  have hl : l+1 < u := (tower_level l).2
  have hu : 10^12 ≤ u := by unfold l at hl; omega
  have hv : 1 ≤ v := by unfold u at hu; omega
  have hum : m ≤ u := by unfold l at hl; omega
  let N := b*(207*u-2)
  let j := N/m + 1
  have hj : N < m*j := Nat.lt_mul_div_succ N hm
  have hj' : m*j ≤ (207*b+1)*u := by
    unfold j
    rw [Nat.mul_add, Nat.mul_one]
    have := Nat.mul_div_le N m
    have hn : N ≤ b*(207*u) := Nat.mul_le_mul_left b (Nat.sub_le _ _)
    calc
      _ ≤ b*(207*u)+u := Nat.add_le_add (this.trans hn) hum
      _ = _ := by rw [add_mul, one_mul, mul_comm 207 b, mul_assoc]
  have hjr : (m:ℝ)*j ≤ (207*(b:ℝ)+1)*(u:ℝ) := by exact_mod_cast hj'
  have hur : (10:ℝ)^12 ≤ (u:ℝ) := by exact_mod_cast hu
  have hp : 0 < f := lt_of_lt_of_le (by positivity) hf
  have hf' := (le_lg_iff hp).mpr hf
  have hfj : -(7.46*(u:ℝ)) ≤ j*lg f := by
    have hbudget' := mul_le_mul_of_nonneg_right hbudget (Nat.cast_nonneg (α := ℝ) u)
    have he' : (m:ℝ)*j/d ≤ 7.46*u := (div_le_iff₀ hd).mpr (by linarith)
    have hh := mul_le_mul_of_nonneg_left hf' (Nat.cast_nonneg (α := ℝ) j)
    rw [mul_neg, ← mul_div_assoc, mul_comm (j:ℝ) (m:ℝ)] at hh
    linarith
  obtain ⟨e, he0, he1, ⟨w⟩⟩ := build (l+1) v j he hv hj.le
  have ht : 2*((9*v:ℕ):ℝ) = 9*(u:ℝ) := by unfold u; push_cast; ring
  have herr := tower_error hur ht hp hfj
  have uu : (u:ℝ) = 2*(v:ℝ) := by unfold u; push_cast; rfl
  rw [uu] at herr hur hjr
  have hx := finite_ccz w (by linarith) he0
    ((mul_le_mul_of_nonneg_left he1 (by positivity)).trans herr)
  by_contra! h
  have := mul_le_mul_of_nonneg_left h.le (Nat.cast_nonneg (α := ℝ) j)
  rw [← mul_div_assoc, mul_comm (j:ℝ) (m:ℝ)] at this
  have hbudget' := mul_le_mul_of_nonneg_right hbudget (Nat.cast_nonneg (α := ℝ) u)
  rw [uu] at hbudget'
  have hjm : (m:ℝ)*j/d ≤ 7.46*(2*(v:ℝ)) := (div_le_iff₀ hd).mpr (by linarith)
  linarith

theorem fixed_rate {m : ℕ} (hm : 0 < m) {f a : ℝ}
    (hf : (2:ℝ)^(-((m:ℝ)/3000)) ≤ f)
    (build : ∀ i v j : ℕ, 16^i = 2*v → 1 ≤ v → 22356*(2*v)-216 ≤ m*j →
      ∃ e : ℝ, 0 ≤ e ∧ e ≤ 1/(f^j*255^(9*v)) ∧
        Nonempty (Estimates (130*(2*(v:ℝ))) (j*a) e)) :
    (m:ℝ)/3000 ≤ a := by
  apply fixed_general (b := 108) (d := 3000) (by norm_num) (by norm_num) hm
  · simpa using hf
  · intro i v j hi hv hj
    exact build i v j hi hv (by omega)

theorem fixed_ccz_rate {m : ℕ} (hm : 0 < m) {f a : ℝ}
    (hf : (2:ℝ)^(-((m:ℝ)/750)) ≤ f)
    (build : ∀ i v j : ℕ, 16^i = 2*v → 1 ≤ v → 5589*(2*v)-54 ≤ m*j →
      ∃ e : ℝ, 0 ≤ e ∧ e ≤ 1/(f^j*255^(9*v)) ∧
        Nonempty (Estimates (130*(2*(v:ℝ))) (j*a) e)) :
    (m:ℝ)/750 ≤ a := by
  apply fixed_general (b := 27) (d := 750) (by norm_num) (by norm_num) hm
  · simpa using hf
  · intro i v j hi hv hj
    exact build i v j hi hv (by omega)

end Projector
