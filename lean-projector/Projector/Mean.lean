import Projector.Power
import Projector.Four
import Projector.Clifford
import Projector.Walsh

/-! Clifford averaging for the current paper. We convert T to CCZ before
averaging, so the same averaging lemma suffices for both targets. -/
noncomputable section
namespace Projector.Current
open Finset
open scoped ComplexConjugate
variable {k R : ℕ}

lemma add_span {V : Type} [AddCommGroup V] [Module Bit V]
    {u v : V → ℂ} {r s : ℕ} (a : Span u r) (b : Span v s) : Span (u+v) (r+s) := by
  obtain ⟨f,hf,rfl⟩ := a
  obtain ⟨g,hg,rfl⟩ := b
  refine ⟨Fin.append f g,?_,?_⟩
  · intro i
    refine Fin.addCases ?_ ?_ i
    · intro j; simpa using hf j
    · intro j; simpa using hg j
  · rw [Fin.sum_univ_add]
    simp

def overlap (v : Triple k → ℂ) := ∑ x, v x * conj (CCZ k x)

lemma mean_zero (v : Triple k → ℂ) (h : overlap v = 0) (x : Triple k) :
    ∑ u, twirlInput v u x = 0 := by
  have hn : normBell (3*k) ≠ 0 := by
    intro he
    have := normal (3*k)
    simp [he] at this
  have hc : ∀ b : Bit, conj (sign b) = sign b := by intro b; unfold sign; split <;> simp
  have ht : conj (normBell (3*k)) = normBell (3*k) := by simp [normBell]
  have hh : ∑ y, sign (cubic y) * v y = 0 := by
    apply (mul_eq_zero.mp (show normBell (3*k) * (∑ y, sign (cubic y)*v y) = 0 from ?_)).resolve_left hn
    rw [← h, overlap, mul_sum]
    apply sum_congr rfl
    intro i _
    rw [CCZ,map_mul,ht,hc]
    unfold cubic
    ring
  simp only [twirlInput,sign_add,mul_assoc,← mul_sum]
  exact mul_eq_zero_of_right _ ((Equiv.sum_comp (Equiv.addLeft x) (fun y => sign (cubic y)*v y)).trans hh)

lemma twirl_norm (v : Triple k → ℂ) (u : Triple k) :
    sqNorm (twirlInput v u) = sqNorm v := by
  have hs (b : Bit) : Complex.normSq (sign b) = 1 := by unfold sign; split <;> simp
  simp only [sqNorm, twirlInput, Complex.normSq_mul, hs, one_mul]
  exact Equiv.sum_comp (Equiv.addRight u) (fun x => Complex.normSq (v x))

lemma greedy_step {V I : Type} [Fintype V] [Fintype I] [Nonempty I]
    (x : V → ℂ) (e : I → V → ℂ) (hz : ∀ a, ∑ i, e i a = 0) :
    ∃ i, sqNorm (x + e i) ≤ sqNorm x + sqNorm (e i) := by
  suffices hh : ∑ i, sqNorm (x+e i) ≤ ∑ i, (sqNorm x + sqNorm (e i)) by
    obtain ⟨i,_,h⟩ := exists_le_of_sum_le univ_nonempty hh
    exact ⟨i,h⟩
  simp only [sqNorm,Pi.add_apply,Complex.normSq_add,sum_add_distrib]
  rw [show (∑ i, ∑ a, 2 * (x a * conj (e i a)).re) = 0 by
        rw [sum_comm]
        apply sum_eq_zero
        intro a _
        rw [← mul_sum, ← Complex.re_sum, ← mul_sum, ← map_sum, hz]
        simp]
  simp

/-- A deterministic choice from the averaging argument. Each new summand
can be chosen with a nonpositive real cross term. -/
lemma sum_twirl (v : Triple k → ℂ) (hv : Span v R) (h : overlap v = 1) (L : ℕ) :
    ∃ w, Span w (L*R) ∧ sqNorm (w - (L:ℂ) • CCZ k) ≤ L*sqNorm (v-CCZ k) := by
  have hz : overlap (v-CCZ k) = 0 := by
    unfold overlap
    simp only [Pi.sub_apply, sub_mul, sum_sub_distrib, Complex.mul_conj, ← Complex.ofReal_sum]
    change overlap v - (sqNorm (CCZ k) : ℂ) = 0
    rw [h,norm_CCZ]; simp
  induction L with
  | zero =>
    refine ⟨0,⟨fun _ => 0,?_,by simp⟩,by simp [sqNorm]⟩
    simp
  | succ L ih =>
    obtain ⟨w,hw,he⟩ := ih
    obtain ⟨u,hu⟩ := greedy_step (w - (L:ℂ) • CCZ k) (twirlInput (v-CCZ k))
      (mean_zero _ hz)
    rw [twirl_norm] at hu
    rw [Nat.succ_mul]
    refine ⟨_,add_span hw (twirl_span hv u),?_⟩
    have hsub : twirlInput (v-CCZ k) u = twirlInput v u - CCZ k := by
      funext a
      change sign _ * (v _ - CCZ k _) = twirlInput v u a - CCZ k a
      rw [mul_sub]
      exact congrArg (twirlInput v u a - ·) (twirl_ccz u a)
    rw [hsub] at hu
    push_cast
    rw [add_smul, one_smul, show w + twirlInput v u - ((L:ℂ) • CCZ k + CCZ k) =
        w - (L:ℂ) • CCZ k + (twirlInput v u - CCZ k) by abel]
    linarith
lemma normalized {v : Triple k → ℂ} {f : ℝ} (hf : 0 < f)
    (hv : v ≠ 0) (hs : Span v R) (he : f ≤ fidelity (CCZ k) v) :
    ∃ w, Span w R ∧ overlap w = 1 ∧ sqNorm (w-CCZ k) ≤ 1/f := by
  have hp : 0 < sqNorm v := lt_of_not_ge (fun h => hv (eq_zero_of_norm h))
  have hz : conj (overlap v) = ∑ x, CCZ k x * conj (v x) := by
    simp only [overlap,map_sum,map_mul,starRingEnd_self_apply]
    apply sum_congr rfl
    intros
    ring
  unfold fidelity at he
  rw [← hz,Complex.normSq_conj,le_div_iff₀ hp] at he
  have hh := (mul_pos hf hp).trans_le he
  have hn : overlap v ≠ 0 := by intro h; simp [h] at hh
  let w := fun x => (overlap v)⁻¹ * v x
  have h1 : overlap w = 1 := by
    simp only [overlap,w,mul_assoc,← mul_sum]
    exact inv_mul_cancel₀ hn
  refine ⟨w,hs.scale _,h1,?_⟩
  have h2 : sqNorm w ≤ 1/f := by
    rw [show w = (fun x => (overlap v)⁻¹ * v x) from rfl, norm_scale, map_inv₀,
        inv_mul_eq_div,div_le_div_iff₀ hh hf]
    linarith
  have h3 : sqNorm (w-CCZ k) = sqNorm w + sqNorm (CCZ k) - 2*(overlap w).re := by
    simp only [sqNorm, Pi.sub_apply, Complex.normSq_sub, sum_sub_distrib,
      sum_add_distrib, ← mul_sum, Complex.re_sum,overlap]
  rw [h3,norm_CCZ,h1,Complex.one_re]
  linarith

theorem half_cost {δ f : ℝ} (hf : 0 < f) (hδ : 1-δ^2 = f)
    (hb : Budget (CCZ k) δ R) :
    (chi (CCZ k) (1/2) : ℝ) * f ≤ 5*R := by
  obtain ⟨u,hu,he⟩ := hb
  obtain ⟨hv,hh⟩ := fidelity_lower _ _ (norm_CCZ k) (by linarith) he
  rw [hδ] at hh
  obtain ⟨w,hw,ho,hw'⟩ := normalized hf hv (show Span _ R from ⟨u,hu,rfl⟩) hh
  let L := ⌈4/f⌉₊
  have hl : 4/f ≤ L := Nat.le_ceil _
  have hp : 0 < (L:ℝ) := lt_of_lt_of_le (by positivity) hl
  obtain ⟨v,hv',he'⟩ := sum_twirl w hw ho L
  have hb' : Budget (CCZ k) (1/2) (L*R) := by
    apply (hv'.scale (L:ℂ)⁻¹).budget
    have hz : (L:ℂ) ≠ 0 := by exact_mod_cast hp.ne'
    rw [show (fun x => (L:ℂ)⁻¹ * v x) - CCZ k =
        (fun x => (L:ℂ)⁻¹ * (v - (L:ℂ) • CCZ k) x) by
          funext x
          simp only [Pi.sub_apply,Pi.smul_apply,smul_eq_mul,mul_sub,← mul_assoc,inv_mul_cancel₀ hz,one_mul],
        norm_scale,map_inv₀,← Complex.ofReal_natCast,Complex.normSq_ofReal,inv_mul_eq_div,
        div_le_iff₀ (mul_pos hp hp)]
    exact he'.trans ((mul_le_mul_of_nonneg_left hw' hp.le).trans (by
      linarith [mul_le_mul_of_nonneg_left (show 4*(1/f) ≤ (L:ℝ) by linarith [show 4/f = 4*(1/f) by ring]) hp.le]))
  have hL : (L:ℝ) ≤ 5/f := by
    apply (Nat.ceil_lt_add_one (a := 4/f) (by positivity)).le.trans
    field_simp
    nlinarith [sq_nonneg δ]
  have hR : (chi (CCZ k) (1/2) : ℝ) ≤ L*(R:ℝ) := by exact_mod_cast chi_le hb'
  apply (mul_le_mul_of_nonneg_right hR hf.le).trans
  rw [mul_right_comm]
  exact mul_le_mul_of_nonneg_right ((le_div_iff₀ hf).mp hL) (by positivity)

end Projector.Current
