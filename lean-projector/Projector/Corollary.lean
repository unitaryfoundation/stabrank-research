import Projector.Main
noncomputable section
namespace Projector
open Finset

lemma norm_T (m : ℕ) : sqNorm (T m) = 1 := by
  have hp : Complex.normSq (Complex.exp (Real.pi*Complex.I/4)) = 1 := by
    rw [Complex.normSq_eq_norm_sq, Complex.norm_exp]
    norm_num [Complex.div_re,Complex.mul_re]
  have hs : Complex.normSq (Real.sqrt 2 : ℂ) = 2 := by
    rw [Complex.normSq_ofReal, ← sq, Real.sq_sqrt (by norm_num)]
  have he (x : Bits m) : Complex.normSq (T m x) = (1/2:ℝ)^m := by
    simp [T,map_prod,map_div₀,hp,hs]
  unfold sqNorm
  simp_rw [he]
  simp [Bits, Bit, ZMod.card]

lemma norm_CCZ (m : ℕ) : sqNorm (CCZ m) = 1 := by
  have hs (b : Bit) : Complex.normSq (sign b) = 1 := by unfold sign; split <;> simp
  have hc : Fintype.card (Triple m) = Fintype.card (Bits (3*m)) := by
    simp [Triple,Pair,Bits,Bit,ZMod.card,show 3*m = m+m+m by omega,pow_add]
  have hn : (Fintype.card (Bits (3*m)) : ℝ) ≠ 0 := by positivity
  simp only [sqNorm, CCZ, Complex.normSq_mul, hs, mul_one, sum_const, card_univ,
    nsmul_eq_mul, hc, normBell, map_inv₀, Complex.normSq_ofReal]
  rw [← sq, Real.sq_sqrt (by positivity), mul_inv_cancel₀ hn]

lemma approximate_of_exact {V : Type} [AddCommGroup V] [Module Bit V] [Fintype V]
    (v : V → ℂ) (hv : sqNorm v = 1) (c δ : ℝ)
    (h : ∀ w, w ≠ 0 → (2:ℝ)^(-c) ≤ fidelity v w → (2:ℝ)^c ≤ chi w 0)
    (hd : (2:ℝ)^(-c) ≤ 1 - δ^2) : (2:ℝ)^c ≤ chi v δ := by
  obtain ⟨u,hu,he⟩ := attain v δ
  have hh : δ^2 < 1 := by linarith [show (0:ℝ) < 2^(-c) by positivity]
  obtain ⟨hw,hf⟩ := fidelity_lower _ _ hv hh he
  have hb : Budget (∑ i, u i) 0 (chi v δ) := by
    refine ⟨u,hu,?_⟩
    simp [sqNorm]
  exact (h _ hw (hd.trans hf)).trans (Nat.cast_le.mpr (chi_le hb))

theorem fixed_approximate (prep : Preparation) (p : ∀ k, Planar k) (four : FourT)
    (transfer : TowerTransfer) (powers : Powers T) {m : ℕ} (hm : 0 < m)
    (δ : ℝ) (hd : (2:ℝ)^(-((m:ℝ)/3000)) ≤ 1-δ^2) :
    (2:ℝ)^((m:ℝ)/3000) ≤ chi (T m) δ :=
  approximate_of_exact _ (norm_T m) _ _ (theorem_two prep p four transfer powers hm) hd

theorem fixed_approximate_ccz (prep : Preparation) (p : ∀ k, Planar k)
    (transfer : TowerTransfer) (powers : Powers CCZ) {m : ℕ} (hm : 0 < m)
    (δ : ℝ) (hd : (2:ℝ)^(-((m:ℝ)/750)) ≤ 1-δ^2) :
    (2:ℝ)^((m:ℝ)/750) ≤ chi (CCZ m) δ :=
  approximate_of_exact _ (norm_CCZ m) _ _ (fixed_ccz prep p transfer powers hm) hd

end Projector
