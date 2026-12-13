import Projector.Paper
noncomputable section
namespace Projector
open Filter Asymptotics
open scoped Topology

lemma below_rate (c : ℝ) (e : ℕ → ℝ) (he : ∀ n, 0 ≤ e n)
    (h : ∀ n : ℕ, e n ≤ (2:ℝ)^(-(c*n))) : ExpError e c := by
  refine ⟨he, IsBigO.of_bound 1 (Eventually.of_forall fun n => ?_)⟩
  rw [Real.norm_of_nonneg (he n),Real.norm_of_nonneg (by positivity),one_mul]
  exact h n

variable (s : ∀ k, Spectrum k)
include s in
theorem squared_exponent :
    0.01455 ≤ liminf (fun m : ℕ =>
      lg (chi (T m) ((2:ℝ)^(-((m:ℝ)^2)))) / m) atTop := by
  have he := below_rate 0.10175 (fun _ => 0) (by simp) (by intro n; positivity)
  have hd := below_rate 0.0254375 (fun n => (2:ℝ)^(-((n:ℝ)^2))) (by intro n; positivity)
    (by
      intro n
      apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
      rcases Nat.eq_zero_or_pos n with h|h
      · simp [h]
      · have : (1:ℝ) ≤ n := by exact_mod_cast h
        nlinarith)
  exact (precision_bounds s he hd).2

lemma eventual_threshold (a δ : ℝ) (ha : 0 < a) (hd : δ^2 < 1) :
    ∀ᶠ m : ℕ in atTop, (2:ℝ)^(-((m:ℝ)/a)) ≤ 1-δ^2 := by
  obtain ⟨n,hn⟩ := exists_nat_gt (-a*lg (1-δ^2))
  filter_upwards [eventually_ge_atTop n] with m hm
  have ht : (n:ℝ) ≤ m := by exact_mod_cast hm
  rw [← le_lg_iff (by linarith),neg_le,le_div_iff₀ ha]
  linarith

include s in
theorem fixed_asymptotic {K : Type} [Field K] [Algebra Bit K] [Finite K] [Fintype Kˣ]
    (F : FieldData K) (H : TowerInput K) (δ : ℝ) (hd : δ^2 < 1) :
    ∀ᶠ m : ℕ in atTop, (2:ℝ)^((m:ℝ)/3000) ≤ chi (T m) δ ∧
                         (2:ℝ)^((m:ℝ)/750) ≤ chi (CCZ m) δ := by
  filter_upwards [eventually_gt_atTop 0,eventual_threshold 3000 δ (by norm_num) hd,
    eventual_threshold 750 δ (by norm_num) hd] with m hm ht hc
  exact ⟨paper_fixed s F H hm δ ht, ccz_fixed s F H hm δ hc⟩

lemma nonzero_rank {m : ℕ} (v : Bits m → ℂ) (hv : v ≠ 0) : 1 ≤ chi v 0 := by
  by_contra! h
  have hh := attain v 0
  rw [show chi v 0 = 0 by omega] at hh
  obtain ⟨u,_,he⟩ := hh
  have he' : sqNorm v ≤ 0 := by simpa [sqNorm] using he
  obtain ⟨x,hx⟩ := Function.ne_iff.mp hv
  have hn : 0 < sqNorm v :=
    (Complex.normSq_pos.mpr hx).trans_le
      (Finset.single_le_sum (f := fun x => Complex.normSq (v x))
        (fun i _ => Complex.normSq_nonneg _) (Finset.mem_univ x))
  exact hn.not_ge he'

variable {K : Type} [Field K] [Algebra Bit K] [Finite K] [Fintype Kˣ]
  (F : FieldData K) (H : TowerInput K)
include s F H

theorem fidelity_all {m : ℕ} (v : Bits m → ℂ) (hv : v ≠ 0)
    (hf : (2:ℝ)^(-((m:ℝ)/3000)) ≤ fidelity (T m) v) :
    (2:ℝ)^((m:ℝ)/3000) ≤ chi v 0 := by
  rcases Nat.eq_zero_or_pos m with h|h
  · subst m
    simpa using (Nat.cast_le (α := ℝ)).mpr (nonzero_rank v hv)
  exact paper_fidelity s F H h v hv hf

theorem fixed_all (m : ℕ) (δ : ℝ)
    (hd : (2:ℝ)^(-((m:ℝ)/3000)) ≤ 1-δ^2) :
    (2:ℝ)^((m:ℝ)/3000) ≤ chi (T m) δ :=
  approximate_of_exact _ (norm_T m) _ _ (fidelity_all s F H) hd

end Projector
