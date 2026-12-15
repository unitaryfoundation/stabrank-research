import Projector.Preparation
noncomputable section
namespace Projector
open Finset Matrix
open scoped Matrix

def decodedTerm {k l : ℕ} (v : Pair k × Bits l → ℂ) (D : Bits l → Pair k → ℂ) :
    Mat (Pair k) := Matrix.of fun x y => ∑ z, v (x,z)*D z y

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
    (2:ℝ)^(target (X-Y)/2.8) ≤ 2^(target X/2.8) + 2^(target Y/2.8)
  tn : ∀ X, 0 ≤ target X
  add_rect : ∀ {I : Type} (s : Finset I) (f : I → Mat (Pair k)),
    rect (∑ i ∈ s, f i) ≤ ∑ i ∈ s, rect (f i)
  add_tri : ∀ {I : Type} (s : Finset I) (f : I → Mat (Pair k)),
    tri (∑ i ∈ s, f i) ≤ ∑ i ∈ s, tri (f i)
  /-- Wire values, scalar monotonicity and multiplication for a permutation
  consisting of two straight or two exchanged wires in each coordinate. -/
  permutation : ∀ (d : Bits k) (c : ℂ), rect (c • swapM d) ≤
    (2:ℝ)^((4*(k-wt d:ℝ)+4*height 0.84*wt d)/width 0.84)
  /-- BFG counts plus local monotonicity for a map on the third register.
  The three pair counts correspond to AB, AO, BO. -/
  normal_form : ∀ {l : ℕ} (v : Pair k × Bits l → ℂ) (D : Bits l → Pair k → ℂ),
    Ray v → ∃ p a b g : ℕ, p+a+g ≤ k ∧ p+b+g ≤ k ∧ a+b+g ≤ l ∧
      tri (decodedTerm v D) ≤ (2:ℝ)^(((p:ℝ)+a+b+1.5*g)/1.5)
  /-- Monotonicity under leg contractions with transport wires, in H units. -/
  move_rect : ∀ X, X ≠ 0 →
    target X ≤ eta*width 0.84*lg (rect X) + 4*k*wire 0.84
  join_tri : ∀ (c : ℂ) X Y, c • (X*Yᴴ) ≠ 0 →
    target (c • (X*Yᴴ)) ≤ eta*1.5*(lg (tri X)+lg (tri Y)) + 4*k*wire 0.5
  /-- ATG 8.1 at the four unit-radius sites. -/
  comparison : ∀ X, let d := energy (X-1)/2^(2*k)
                    alpha d < 1 → ∃ K : ℝ, 0 ≤ K ∧ K ≤ k+k+k+k-2*(k+k:ℝ) ∧
                      (1-alpha d)*(4*k-target X) ≤
                      2.8*(Real.binEntropy (alpha d)/Real.log 2)+alpha d*K

variable {k r R : ℕ}

lemma folded (s : Spectrum k) (X Y : Mat (Pair k)) :
    s.target (X-Y) ≤ max (s.target X) (s.target Y) + 2.8 := by
  by_cases h : X-Y = 0
  · rw [h,s.tz]
    exact add_nonneg ((s.tn X).trans (le_max_left _ _)) (by norm_num)
  let A := max (s.target X) (s.target Y)
  have he : (2:ℝ)^(s.target (X-Y)/2.8) ≤ 2^(A/2.8+1) := by
    rw [Real.rpow_add (by norm_num : (0:ℝ)<2), Real.rpow_one, mul_two]
    apply (s.add_target X Y h).trans
    apply add_le_add
    · exact Real.rpow_le_rpow_of_exponent_le (by norm_num)
        (div_le_div_of_nonneg_right (le_max_left _ _) (by norm_num))
    · exact Real.rpow_le_rpow_of_exponent_le (by norm_num)
        (div_le_div_of_nonneg_right (le_max_right _ _) (by norm_num))
  have hh := lg_mono (by positivity) he
  rw [lg_rpow,lg_rpow] at hh
  change _ ≤ A + 2.8
  rw [div_le_iff₀ (by norm_num : (0:ℝ) < 2.8),add_mul,div_mul_cancel₀ _ (by norm_num),one_mul] at hh
  exact hh

lemma eq_q : q = (2:ℝ)^(-penalty) := by
  rw [Real.rpow_def_of_pos (by norm_num : (0:ℝ)<2), mul_neg, mul_comm]
  rfl

lemma wire_weight (s : Spectrum k) (d : Bits k) (c : ℂ) :
    s.rect (c • swapM d) ≤ (2:ℝ)^(4*k/width 0.84) * weight d := by
  apply (s.permutation d c).trans
  unfold weight
  rw [eq_q, ← Real.rpow_mul_natCast (by norm_num : (0:ℝ) ≤ 2), ← Real.rpow_add (by norm_num)]
  apply le_of_eq
  congr 1
  unfold penalty
  ring

lemma swap_cost (s : Spectrum k) (G : Code r k) (z : Bits r)
    (h : mass G ≤ (2:ℝ)^r*((1+q)/2)^k) :
    s.target (correctionM G z) - 4*k*wire 0.84 ≤
      eta*(4*k + width 0.84*(r+k*lg ((1+q)/2))) := by
  have hw : 0 < width 0.84 := by unfold width; linarith [ht84]
  have hw' : width 0.84 ≤ 3 := by unfold width; linarith [ht84]
  have hq : 0 < (1+q)/2 := by linarith [q_bounds]
  have hη : 0 < eta := by unfold eta; norm_num
  by_cases hz : correctionM G z = 0
  · rw [hz,s.tz]
    have hn : (0:ℝ) ≤ wire 0.84 := Real.sqrt_nonneg _
    have hl : -1 ≤ lg ((1+q)/2) := by
      rw [le_lg_iff hq, Real.rpow_neg_one]
      linarith [q_bounds]
    have hx : 0 ≤ 4*(k:ℝ)+width 0.84*(r+k*lg ((1+q)/2)) := by
      have hh := mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg (α := ℝ) k)
      nlinarith [Nat.cast_nonneg (α := ℝ) r, Nat.cast_nonneg (α := ℝ) k]
    exact (sub_nonpos.mpr (by positivity)).trans (mul_nonneg hη.le hx)
  have hh : s.rect (correctionM G z) ≤
      (2:ℝ)^(4*k/width 0.84) * (2^r*((1+q)/2)^k) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left h (by positivity))
    unfold correctionM mass
    rw [mul_sum]
    exact (s.add_rect _ _).trans (sum_le_sum (fun d _ => wire_weight s (G d) _))
  have hl := lg_mono (s.rpos _ hz) hh
  rw [lg_mul (by positivity) (by positivity), lg_rpow, lg_mul (by positivity) (by positivity),
    lg_pow, lg_natpow] at hl
  have hh' := mul_le_mul_of_nonneg_left hl (mul_pos hη hw).le
  have hdiv : eta*width 0.84*(4*k/width 0.84) = eta*(4*k) := by field_simp
  linarith [s.move_rect _ hz]

end Projector
