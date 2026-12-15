import Projector.Rebuild

/-! Theorem 1 of the December 14 manuscript (genesis-publications ab8a493).
The specialized geometric input is defined in Costs.lean. In particular
there is no tower, half-error rank, sampling or decoder hypothesis. -/
noncomputable section
namespace Projector.Current
open Filter

theorem paired_rate (sp : ∀ k, Spectrum k) :
    ∀ᶠ k : ℕ in atTop, 0.027225*(k:ℝ) ≤ lg (chi (CCZ (2*k)) (1/2)) :=
  half_rate sp decoder

lemma weaken {U : Type} [AddCommGroup U] [Module Bit U] [Fintype U]
    {t : U → ℂ} {a b : ℝ} (h : FidelityAt t a) (hle : b ≤ a) : FidelityAt t b := by
  intro v hv
  have hn : 0 ≤ fidelity t v := div_nonneg (Complex.normSq_nonneg _) (norm_nonneg' _)
  exact (mul_le_mul_of_nonneg_right
    (Real.rpow_le_rpow_of_exponent_le (by norm_num : (1:ℝ) ≤ 2) hle) hn).trans (h v hv)

theorem t_linear (sp : ∀ k, Spectrum k) {m : ℕ} (hm : 0 < m)
    (v : Bits m → ℂ) (hv : v ≠ 0) :
    (2:ℝ)^((0.003403:ℝ)*m)*fidelity (T m) v ≤ chi v 0 :=
  weaken (T_fidelity (paired_rate sp) m hm)
    (mul_le_mul_of_nonneg_right (by norm_num) (Nat.cast_nonneg (α := ℝ) m)) v hv

theorem ccz_linear (sp : ∀ k, Spectrum k) {m : ℕ} (hm : 0 < m)
    (v : Triple m → ℂ) (hv : v ≠ 0) :
    (2:ℝ)^((0.013612:ℝ)*m)*fidelity (CCZ m) v ≤ chi v 0 :=
  weaken (CCZ_fidelity (paired_rate sp) m hm)
    (mul_le_mul_of_nonneg_right (by norm_num) (Nat.cast_nonneg (α := ℝ) m)) v hv

theorem finite_error (sp : ∀ k, Spectrum k) {m : ℕ} (hm : 0 < m)
    (δ : ℝ) (hd : δ^2 < 1) :
    (2:ℝ)^((0.003403:ℝ)*m)*(1-δ^2) ≤ chi (T m) δ ∧
    (2:ℝ)^((0.013612:ℝ)*m)*(1-δ^2) ≤ chi (CCZ m) δ :=
  ⟨approx (norm_T m) (t_linear sp hm) δ hd,approx (norm_CCZ m) (ccz_linear sp hm) δ hd⟩

theorem fixed_error (sp : ∀ k, Spectrum k) (δ : ℝ) (hd : δ^2 < 1) :
    ∀ᶠ m : ℕ in atTop, (2:ℝ)^((0.003403:ℝ)*m) ≤ chi (T m) δ ∧
      (2:ℝ)^((0.013612:ℝ)*m) ≤ chi (CCZ m) δ :=
  (T_fixed (paired_rate sp) δ hd).and (CCZ_fixed (paired_rate sp) δ hd)
end Projector.Current
