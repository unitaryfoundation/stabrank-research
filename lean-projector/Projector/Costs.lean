import Projector.Parameters
noncomputable section
namespace Projector.Current
open Finset Matrix
open scoped Matrix

/-- N summands, each with a local decoder on the third register. -/
def Prepared {k : ℕ} (l N : ℕ) (X : Mat (Pair k)) : Prop :=
  ∃ (v : Fin N → Pair k × Bits l → ℂ) (D : Fin N → Bits l → Pair k → ℂ),
    (∀ i, Ray (v i)) ∧ X = ∑ i, decodedTerm (v i) (D i)

/-- External data, specialized to the formats used here. The cost functions
are envelopes over systems, hence only upper bounds are needed for products.
The target is in H units with the zero tensor charged 0. The rectangle and
triangle envelopes are in F units. The two orientations of a triangle and
complex conjugates can be included in the same envelope. -/
structure Spectrum (k : ℕ) where
  target : Mat (Pair k) → ℝ
  rect : Mat (Pair k) → ℝ
  tri : Mat (Pair k) → ℝ
  tz : target 0 = 0
  rpos : ∀ X, X ≠ 0 → 0 < rect X
  tpos : ∀ X, X ≠ 0 → 0 < tri X
  /-- Subadditivity from folding direct sums. -/
  add_target : ∀ X Y, X-Y ≠ 0 →
    (2:ℝ)^(target (X-Y)/width 0.61767) ≤ 2^(target X/width 0.61767) + 2^(target Y/width 0.61767)
  tn : ∀ X, 0 ≤ target X
  add_rect : ∀ {I : Type} (s : Finset I) (f : I → Mat (Pair k)),
    rect (∑ i ∈ s, f i) ≤ ∑ i ∈ s, rect (f i)
  add_tri : ∀ {I : Type} (s : Finset I) (f : I → Mat (Pair k)),
    tri (∑ i ∈ s, f i) ≤ ∑ i ∈ s, tri (f i)
  /-- Wire values, scalar monotonicity and multiplication for a permutation
  consisting of two straight or two exchanged wires in each coordinate. -/
  permutation : ∀ (d : Bits k) (c : ℂ), rect (c • swapM d) ≤
    (2:ℝ)^((4*(k-wt d:ℝ)+4*height 0.85672*wt d)/width 0.85672)
  /-- BFG counts plus local monotonicity for a map on the third register.
  The three pair counts correspond to AB, AO, BO. -/
  normal_form : ∀ {l : ℕ} (v : Pair k × Bits l → ℂ) (D : Bits l → Pair k → ℂ),
    Ray v → ∃ p a b g : ℕ, p+a+g ≤ k ∧ p+b+g ≤ k ∧ a+b+g ≤ l ∧
      tri (decodedTerm v D) ≤ (2:ℝ)^((1.14662*(p:ℝ)+a+b+1.57331*g)/1.57331)
  /-- Monotonicity under leg contractions with transport wires, in H units. -/
  move_rect : ∀ X, X ≠ 0 →
    target X ≤ eta*width 0.85672*lg (rect X) + 4*k*wire 0.85672
  join_tri : ∀ (c : ℂ) X Y, c • (X*Yᴴ) ≠ 0 →
    target (c • (X*Yᴴ)) ≤ eta*1.57331*(lg (tri X)+lg (tri Y)) + 4*k*wire 0.57331
  /-- ATG 8.1 at the four unit-radius sites. -/
  comparison : ∀ X, let d := energy (X-1)/2^(2*k)
                    alpha d < 1 → ∃ K : ℝ, 0 ≤ K ∧ K ≤ k+k+k+k-2*(k+k:ℝ) ∧
                      (1-alpha d)*(4*k-target X) ≤
                      width 0.61767*(Real.binEntropy (alpha d)/Real.log 2)+alpha d*K

variable {k r R : ℕ}

lemma folded (s : Spectrum k) (X Y : Mat (Pair k)) :
    s.target (X-Y) ≤ max (s.target X) (s.target Y) + width 0.61767 := by
  have hw : 0 < width 0.61767 := by unfold width; linarith [hx]
  by_cases h : X-Y = 0
  · rw [h,s.tz]
    exact add_nonneg ((s.tn X).trans (le_max_left _ _)) hw.le
  let A := max (s.target X) (s.target Y)
  have he : (2:ℝ)^(s.target (X-Y)/width 0.61767) ≤ 2^(A/width 0.61767+1) := by
    rw [Real.rpow_add (by norm_num : (0:ℝ)<2), Real.rpow_one, mul_two]
    apply (s.add_target X Y h).trans
    apply add_le_add
    · exact Real.rpow_le_rpow_of_exponent_le (by norm_num)
        (div_le_div_of_nonneg_right (le_max_left _ _) (by linarith))
    · exact Real.rpow_le_rpow_of_exponent_le (by norm_num)
        (div_le_div_of_nonneg_right (le_max_right _ _) hw.le)
  have hh := lg_mono (by positivity) he
  rw [lg_rpow,lg_rpow] at hh
  change _ ≤ A + width 0.61767
  rw [div_le_iff₀ (by exact hw : (0:ℝ) < width 0.61767),add_mul,div_mul_cancel₀ _ hw.ne',one_mul] at hh
  exact hh

lemma eq_q : q = (2:ℝ)^(-penalty) := by
  rw [Real.rpow_def_of_pos (by norm_num : (0:ℝ)<2), mul_neg, mul_comm]
  rfl

lemma wire_weight (s : Spectrum k) (d : Bits k) (c : ℂ) :
    s.rect (c • swapM d) ≤ (2:ℝ)^(4*k/width 0.85672) * weight d := by
  apply (s.permutation d c).trans
  unfold weight
  rw [eq_q, ← Real.rpow_mul_natCast (by norm_num : (0:ℝ) ≤ 2), ← Real.rpow_add (by norm_num)]
  apply le_of_eq
  congr 1
  unfold penalty
  ring

lemma swap_cost (s : Spectrum k) (G : Code r k) (z : Bits r)
    (h : mass G ≤ (2:ℝ)^r*((1+q)/2)^k) :
    s.target (correctionM G z) - 4*k*wire 0.85672 ≤
      eta*(4*k + width 0.85672*(r+k*lg ((1+q)/2))) := by
  have hw : 0 < width 0.85672 := by unfold width; linarith [hu]
  have hw' : width 0.85672 ≤ 3 := by unfold width; linarith [hu]
  have hq : 0 < (1+q)/2 := by linarith [q_bounds]
  have hη : 0 < eta := by unfold eta; norm_num
  by_cases hz : correctionM G z = 0
  · rw [hz,s.tz]
    have hn : (0:ℝ) ≤ wire 0.85672 := Real.sqrt_nonneg _
    have hl : -1 ≤ lg ((1+q)/2) := by
      rw [le_lg_iff hq, Real.rpow_neg_one]
      linarith [q_bounds]
    have hx : 0 ≤ 4*(k:ℝ)+width 0.85672*(r+k*lg ((1+q)/2)) := by
      have hh := mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg (α := ℝ) k)
      nlinarith [Nat.cast_nonneg (α := ℝ) r, Nat.cast_nonneg (α := ℝ) k]
    exact (sub_nonpos.mpr (by positivity)).trans (mul_nonneg hη.le hx)
  have hh : s.rect (correctionM G z) ≤
      (2:ℝ)^(4*k/width 0.85672) * (2^r*((1+q)/2)^k) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left h (by positivity))
    unfold correctionM mass
    rw [mul_sum]
    exact (s.add_rect _ _).trans (sum_le_sum (fun d _ => wire_weight s (G d) _))
  have hl := lg_mono (s.rpos _ hz) hh
  rw [lg_mul (by positivity) (by positivity), lg_rpow, lg_mul (by positivity) (by positivity),
    lg_pow, lg_natpow] at hl
  have hh' := mul_le_mul_of_nonneg_left hl (mul_pos hη hw).le
  have hdiv : eta*width 0.85672*(4*k/width 0.85672) = eta*(4*k) := by field_simp
  linarith [s.move_rect _ hz]


variable {l N : ℕ}
def price (k l : ℕ) : ℝ := (1.14662*k+0.42669*l)/1.57331

lemma tri_single (s : Spectrum k) (v : Pair k × Bits l → ℂ)
    (D : Bits l → Pair k → ℂ) (hv : Ray v) :
    s.tri (decodedTerm v D) ≤ (2:ℝ)^(price k l) := by
  obtain ⟨p,a,b,g,hp,ha,hb,h⟩ := s.normal_form v D hv
  apply h.trans
  apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
  have hp' : (p:ℝ)+a+g ≤ k := by exact_mod_cast hp
  have ha' : (p:ℝ)+b+g ≤ k := by exact_mod_cast ha
  have hb' : (a:ℝ)+b+g ≤ l := by exact_mod_cast hb
  unfold price
  apply div_le_div_of_nonneg_right _ (by norm_num)
  linear_combination 0.57331 * hp' + 0.57331 * ha' + 0.42669 * hb'

lemma tri_cost (s : Spectrum k) (X : Mat (Pair k)) (hx : X ≠ 0)
    (hN : 0 < (N:ℝ)) (h : Prepared l N X) :
    lg (s.tri X) ≤ lg N + price k l := by
  obtain ⟨v,D,hv,he⟩ := h
  have hu : s.tri X ≤ (N:ℝ)*2^(price k l) := by
    rw [he]
    apply (s.add_tri _ _).trans
    have hh := sum_le_card_nsmul univ (fun i => s.tri (decodedTerm (v i) (D i)))
      ((2:ℝ)^(price k l)) (fun i _ => tri_single s (v i) (D i) (hv i))
    simpa only [card_univ,Fintype.card_fin,nsmul_eq_mul] using hh
  have hl := lg_mono (s.tpos _ hx) hu
  rw [lg_mul hN (by positivity), lg_rpow] at hl
  exact hl

lemma contract_cost (s : Spectrum k) (X : Mat (Pair k))
    (hN : 0 < (N:ℝ)) (hp : Prepared l N X) :
    s.target ((2:ℂ)^r • (X*Xᴴ)) ≤
      eta*(2.29324*k+0.85338*l+3.14662*lg N) + 4*k*wire 0.57331 := by
  by_cases hz : (2:ℂ)^r • (X*Xᴴ) = 0
  · rw [hz,s.tz]
    have hn : (0:ℝ) ≤ wire 0.57331 := Real.sqrt_nonneg _
    have hl := rank_pos_log N
    unfold eta
    positivity
  have hh := s.join_tri _ _ _ hz
  have ht := tri_cost s X (by intro h; simp [h] at hz) hN hp
  unfold price at ht
  unfold eta at hh ⊢
  norm_num at ht hh ⊢
  linear_combination hh + (3.14662/100000000)*ht

end Projector.Current
