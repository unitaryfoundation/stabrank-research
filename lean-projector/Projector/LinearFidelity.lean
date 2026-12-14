import Projector.Mean

noncomputable section
namespace Projector.Current
open Filter Finset

/-- The only small-error estimate needed in this file. -/
def HalfRate : Prop :=
  ∀ᶠ k : ℕ in atTop, 0.027225*(k:ℝ) ≤ lg (chi (CCZ (2*k)) (1/2))

lemma half_pos (k : ℕ) : 0 < (chi (CCZ k) (1/2) : ℝ) := by
  by_contra! h
  have hh : chi (CCZ k) (1/2) = 0 := by exact_mod_cast le_antisymm h (by positivity)
  have he := attain (CCZ k) (1/2)
  rw [hh] at he
  obtain ⟨u,_,hu⟩ := he
  have := (fidelity_lower _ _ (norm_CCZ k) (by norm_num) hu).1
  simp at this

/-- Take multiples of d so that all resource counts are integral. -/
lemma remove_overhead (rate : HalfRate) {m d R : ℕ} (hm : 0 < m) (hd : 0 < d)
    {f c : ℝ} (hf : 0 < f) (hc : c*d ≤ 0.027225)
    (h : ∀ n : ℕ, (chi (CCZ (2*(m*n))) (1/2) : ℝ)*f^(d*n) ≤ 5*(R:ℝ)^(d*n)) :
    (2:ℝ)^(c*m)*f ≤ R := by
  have hr : 0 < (R:ℝ) := by
    by_contra! hh
    have hz := le_antisymm hh (Nat.cast_nonneg (α := ℝ) R)
    have h1 := h 1
    rw [hz,mul_one d,zero_pow hd.ne',mul_zero] at h1
    exact (not_lt.mpr h1) (mul_pos (half_pos _) (by positivity))
  rw [← le_div_iff₀ hf, ← le_lg_iff (div_pos hr hf)]
  have he : lg (R/f) = lg R - lg f := by unfold lg; rw [Real.log_div hr.ne' hf.ne', sub_div]
  rw [he]
  by_contra! hh
  let gap := c*m - (lg R - lg f)
  have hg : 0 < gap := by unfold gap; linarith
  obtain ⟨N,hN⟩ := eventually_atTop.1 rate
  obtain ⟨l,hl⟩ := exists_nat_gt (lg 5 / gap)
  let n := N+l
  have hn : l ≤ d*n := by
    exact le_trans (show l ≤ n by unfold n; omega) (Nat.le_mul_of_pos_left n hd)
  have hk : N ≤ m*n := le_trans (show N ≤ n by unfold n; omega) (Nat.le_mul_of_pos_left n hm)
  have hbig := (div_lt_iff₀ hg).mp (hl.trans_le (Nat.cast_le.mpr hn))
  have hs := lg_mono (mul_pos (half_pos _) (pow_pos hf (d*n))) (h n)
  rw [lg_mul (half_pos _) (by positivity),lg_mul (by norm_num) (by positivity),
    lg_natpow,lg_natpow] at hs
  have ht := hN _ hk
  dsimp only [gap] at hbig
  push_cast at hbig hs ht
  linarith [mul_le_mul_of_nonneg_right hc (show 0 ≤ (m:ℝ)*n by positivity)]

variable {V : ℕ → Type} [∀ m, AddCommGroup (V m)] [∀ m, Module Bit (V m)]
  [∀ m, Fintype (V m)]

theorem linear_fidelity (rate : HalfRate) (t : ∀ m, V m → ℂ) (pow : Powers t)
    (d : ℕ) (hd : 0 < d) (c : ℝ) (hc : c*d ≤ 0.027225)
    (convert : ∀ k δ R, Budget (t (d*k)) δ R → Budget (CCZ (2*k)) δ R)
    {m : ℕ} (hm : 0 < m) (v : V m → ℂ) (hv : v ≠ 0) :
    (2:ℝ)^(c*m)*fidelity (t m) v ≤ chi v 0 := by
  by_cases hf : 0 < fidelity (t m) v
  · apply remove_overhead rate hm hd hf hc
    intro n
    obtain ⟨δ,_,he,hb⟩ := pow m (d*n) (d*(m*n)) _ v hv (attain v 0) (by nlinarith)
    have hh := half_cost (pow_pos hf (d*n)) he (convert _ _ _ hb)
    push_cast at hh
    exact hh
  exact (mul_nonpos_of_nonneg_of_nonpos (by positivity) (le_of_not_gt hf)).trans (by positivity)

def FidelityAt {U : Type} [AddCommGroup U] [Module Bit U] [Fintype U]
    (t : U → ℂ) (a : ℝ) := ∀ v, v ≠ 0 → (2:ℝ)^a*fidelity t v ≤ chi v 0

lemma approx {U : Type} [AddCommGroup U] [Module Bit U] [Fintype U]
    {t : U → ℂ} {a : ℝ} (ht : sqNorm t = 1) (h : FidelityAt t a)
    (δ : ℝ) (hd : δ^2 < 1) : (2:ℝ)^a*(1-δ^2) ≤ chi t δ := by
  obtain ⟨u,hu,he⟩ := attain t δ
  obtain ⟨hv,hf⟩ := fidelity_lower _ _ ht hd he
  have hb : Budget (∑ i, u i) 0 (chi t δ) := ⟨u,hu,by simp [sqNorm]⟩
  exact (mul_le_mul_of_nonneg_left hf (by positivity)).trans
    ((h _ hv).trans (Nat.cast_le.mpr (chi_le hb)))

lemma fixed {t : ∀ m, V m → ℂ} {a b : ℝ} (ht : ∀ m, sqNorm (t m) = 1)
    (h : ∀ m, 0 < m → FidelityAt (t m) (a*m)) (hb : b < a)
    (δ : ℝ) (hd : δ^2 < 1) :
    ∀ᶠ m : ℕ in atTop, (2:ℝ)^(b*m) ≤ chi (t m) δ := by
  have hp : 1 < (2:ℝ)^(a-b) := Real.one_lt_rpow (by norm_num) (by linarith)
  filter_upwards [eventually_gt_atTop 0,
    (tendsto_pow_atTop_atTop_of_one_lt hp).eventually (eventually_ge_atTop (1/(1-δ^2)))]
    with m hm he
  apply le_trans _ (approx (ht m) (h m hm) δ hd)
  rw [show a*(m:ℝ) = b*m + (a-b)*m by ring, Real.rpow_add (by norm_num),
    Real.rpow_mul_natCast (by norm_num : (0:ℝ) ≤ 2) (a-b),mul_assoc]
  exact le_mul_of_one_le_right (by positivity) ((div_le_iff₀ (by linarith : 0 < 1-δ^2)).mp he)

theorem T_fidelity (h : HalfRate) (m : ℕ) (hm : 0 < m) :
    FidelityAt (T m) (0.003403125*m) := by
  apply linear_fidelity h T powers_T 8 (by decide) _ (by norm_num) _ hm
  intro k δ R hb
  have := four_T _ _ _ hb
  rwa [show 8*k/4 = 2*k by omega] at this

theorem CCZ_fidelity (h : HalfRate) (m : ℕ) (hm : 0 < m) :
    FidelityAt (CCZ m) (0.0136125*m) :=
  linear_fidelity h CCZ powers_CCZ 2 (by decide) _ (by norm_num) (fun _ _ _ => id) hm

theorem T_fixed (h : HalfRate) (δ : ℝ) (hd : δ^2 < 1) :
    ∀ᶠ m : ℕ in atTop, (2:ℝ)^((0.003403:ℝ)*m) ≤ chi (T m) δ :=
  fixed norm_T (T_fidelity h) (by norm_num) δ hd

theorem CCZ_fixed (h : HalfRate) (δ : ℝ) (hd : δ^2 < 1) :
    ∀ᶠ m : ℕ in atTop, (2:ℝ)^((0.013612:ℝ)*m) ≤ chi (CCZ m) δ :=
  fixed norm_CCZ (CCZ_fidelity h) (by norm_num) δ hd

end Projector.Current
