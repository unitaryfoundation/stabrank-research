import Projector.Spectrum
noncomputable section
namespace Projector
open Finset Matrix
open scoped Matrix
variable {k r R : ℕ}

lemma rank_pos_log (n : ℕ) : 0 ≤ lg n := by
  by_cases hn : n=0
  · simp [hn,lg]
  exact div_nonneg (Real.log_nonneg (by exact_mod_cast Nat.pos_of_ne_zero hn :
    (1:ℝ) ≤ n)) log2pos.le

lemma tri_single (s : Spectrum k) (v : Pair k × Bits (2*k-r+1) → ℂ)
    (D : Bits (2*k-r+1) → Pair k → ℂ) (hv : Ray v) (hr : r ≤ 2*k) :
    s.tri (decodedTerm v D) ≤ (2:ℝ)^((2*k-((r:ℝ)-1)/2)/1.5) := by
  obtain ⟨p,a,b,g,hp,ha,hb,h⟩ := s.normal_form v D hv
  apply h.trans
  apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
  have hp' : (p:ℝ)+a+g ≤ k := by exact_mod_cast hp
  have ha' : (p:ℝ)+b+g ≤ k := by exact_mod_cast ha
  have hb' : (a:ℝ)+b+g+r ≤ 2*k+1 := by exact_mod_cast
    (show a+b+g+r ≤ 2*k+1 by omega)
  apply div_le_div_of_nonneg_right _ (by norm_num)
  linarith

lemma tri_cost (s : Spectrum k) (X : Mat (Pair k)) (hx : X ≠ 0)
    (hr : (r:ℝ) ≤ 0.2035*k) (h : Prepared k r R X) :
    lg (s.tri X) ≤ lg (2*k+1)+lg R+(2*k-((r:ℝ)-1)/2)/1.5 := by
  obtain ⟨v,D,hv,he⟩ := h
  have hr' : r ≤ 2*k := by
    exact_mod_cast (show (r:ℝ) ≤ 2*k by linarith [Nat.cast_nonneg (α := ℝ) k])
  have he' : X = ∑ i, decodedTerm (v i) (D i) := by
    ext x y
    rw [Matrix.sum_apply]
    exact he x y
  let z := (2*(k:ℝ)-((r:ℝ)-1)/2)/1.5
  have hu : s.tri X ≤ (2*k+1:ℝ)*R*2^z := by
    rw [he']
    apply (s.add_tri _ _).trans
    have hh := sum_le_card_nsmul univ (fun i => s.tri (decodedTerm (v i) (D i)))
      ((2:ℝ)^z) (fun i _ => tri_single s (v i) (D i) (hv i) hr')
    simpa only [card_univ,Fintype.card_fin,nsmul_eq_mul,Nat.cast_mul,Nat.cast_add,
      Nat.cast_one,Nat.cast_ofNat] using hh
  have hpos := (s.tpos _ hx).trans_le hu
  have hR : 0 < (R:ℝ) := by
    by_contra! hR
    have := le_antisymm hR (Nat.cast_nonneg (α := ℝ) R)
    rw [this,mul_zero,zero_mul] at hpos
    exact (lt_irrefl _ hpos)
  have hl := lg_mono (s.tpos _ hx) hu
  rw [lg_mul (by positivity) (by positivity), lg_mul (by positivity) hR, lg_rpow] at hl
  exact hl

lemma contract_cost (s : Spectrum k) (X Y : Mat (Pair k))
    (hr : (r:ℝ) ≤ 0.2035*k) (hx : Prepared k r R X) (hy : Prepared k r R Y) :
    s.target ((2:ℂ)^r • (X*Yᴴ)) - 4*k*wire 0.5 ≤
      eta*(4*k-((r:ℝ)-1)+3*(lg (2*k+1)+lg R)) := by
  by_cases hz : (2:ℂ)^r • (X*Yᴴ) = 0
  · rw [hz,s.tz]
    have hn : 0 ≤ wire 0.5 := Real.sqrt_nonneg _
    have hl : 0 ≤ lg (2*k+1) :=
      div_nonneg (Real.log_nonneg (by linarith [Nat.cast_nonneg (α := ℝ) k])) log2pos.le
    apply (sub_nonpos.mpr (by positivity)).trans
    apply mul_nonneg (by unfold eta; norm_num)
    linarith [rank_pos_log R,Nat.cast_nonneg (α := ℝ) k]
  have hu := s.join_tri _ _ _ hz
  have h1 := tri_cost s X (by intro h; simp [h] at hz) hr hx
  have h2 := tri_cost s Y (by intro h; simp [h] at hz) hr hy
  unfold eta at hu ⊢
  norm_num at hu h1 h2 ⊢
  linear_combination hu + (3/200000)*h1 + (3/200000)*h2

def Spectrum.planar (s : Spectrum k) : Planar k where
  target := s.target
  localCost := fun b X => s.target X - 4*k*wire b
  fold := folded s
  stability := by
    intro X
    dsimp only
    intro h
    obtain ⟨K,hK,hu,hh⟩ := s.comparison X h
    have hz : K = 0 := by linarith
    simpa only [hz,mul_zero,add_zero] using hh
  move := by intros; exact le_of_eq (sub_add_cancel _ _).symm
  swaps := fun G z _ _ h => swap_cost s G z h
  contract := fun X Y h hx hy => contract_cost s X Y h hx hy

theorem precision_bounds (s : ∀ k, Spectrum k) {e d : ℕ → ℝ}
    (he : ExpError e 0.10175) (hd : ExpError d 0.0254375) :
    0.0582 ≤ Filter.liminf (fun k : ℕ => lg (chi (CCZ k) (e k)) / k) Filter.atTop ∧
    0.01455 ≤ Filter.liminf (fun m : ℕ => lg (chi (T m) (d m)) / m) Filter.atTop :=
  high_precision (fun k => (s k).planar) he hd

end Projector
