import Projector.Noise

/-! Work in Bell coordinates. A hashed column is a bucket of coefficients.
We bound the distance to the joint span for each target label separately. -/
noncomputable section
namespace Projector.Current
open Finset
open scoped InnerProductSpace
variable {k l : ℕ}

abbrev Vec (k : ℕ) := EuclideanSpace ℂ (Pair k)
abbrev Space (k : ℕ) := Submodule ℂ (Vec k)
def axis (a : Pair k) : Vec k := WithLp.toLp 2 (fun b => if b = a then 1 else 0)
def bucket (v : Pair k → ℂ) (h : Hash k l) (y : Bits l) : Vec k :=
  WithLp.toLp 2 (fun b => if h b = y then v b else 0)
def space (v : Pair k → ℂ) (h : Hash k l) :=
  Submodule.span ℂ (Set.range (bucket v h))
def distSq (E : Space k) (a : Pair k) := ‖axis a - E.starProjection (axis a)‖^2

lemma proj_mem (E : Space k) (x : Vec k) : E.starProjection x ∈ E :=
  (E.orthogonalProjection x).property

lemma best (E : Space k) (x y : Vec k) (hy : y ∈ E) :
    ‖x - E.starProjection x‖ ≤ ‖x-y‖ := by
  have he := Eᗮ.norm_starProjection_apply_le (x-y)
  rw [Submodule.starProjection_orthogonal',ContinuousLinearMap.sub_apply,
    ContinuousLinearMap.one_apply,map_sub,Submodule.starProjection_eq_self_iff.mpr hy,
    sub_sub_sub_cancel_right] at he
  exact he

lemma dist_mono {E F : Space k} (h : E ≤ F) (a : Pair k) : distSq F a ≤ distSq E a :=
  pow_le_pow_left₀ (norm_nonneg _) (best F _ _ (h (proj_mem E _))) 2

def off (v : Pair k → ℂ) (h : Hash k l) (a b : Pair k) : ℝ :=
  if h a = h b then Complex.normSq (v b) else 0

lemma off_energy (v : Pair k → ℂ) (h : Hash k l) (a : Pair k) :
    ‖bucket v h (h a) - v a • axis a‖^2 = ∑ b ∈ univ.erase a, off v h a b := by
  rw [EuclideanSpace.norm_sq_eq,← sum_erase_add _ _ (mem_univ a)]
  have he : ‖(bucket v h (h a) - v a • axis a).ofLp a‖^2 = 0 := by simp [bucket,axis]
  rw [he,add_zero]
  apply sum_congr rfl
  intro b hb
  have hn := (mem_erase.mp hb).1
  by_cases hh : h a = h b
  · simp [off,bucket,axis,hn,hh,Complex.normSq_eq_norm_sq]
  · simp [off,bucket,axis,hn,hh,Ne.symm hh]

lemma improvement (E : Space k) (v : Pair k → ℂ) (h : Hash k l) (a : Pair k) :
    distSq (E ⊔ space v h) a ≤ 2*Complex.normSq (v a - 1)*distSq E a +
      2 * ∑ b ∈ univ.erase a, off v h a b := by
  let p := E.starProjection (axis a)
  let u := (1-v a) • (axis a - p)
  let w := bucket v h (h a) - v a • axis a
  have hm : (1-v a) • p + bucket v h (h a) ∈ E ⊔ space v h :=
    Submodule.mem_sup.mpr ⟨_,E.smul_mem _ (proj_mem _ _),_,
      Submodule.subset_span (Set.mem_range_self _),rfl⟩
  have ht := best _ (axis a) _ hm
  rw [show axis a - ((1-v a) • p + bucket v h (h a)) = u-w by
    unfold u w; simp only [smul_sub,sub_smul,one_smul]; abel] at ht
  have hu : ‖u‖^2 = Complex.normSq (v a - 1) * distSq E a := by
    unfold u distSq p
    rw [norm_smul,mul_pow,Complex.normSq_eq_norm_sq,norm_sub_rev (v a) 1]
  rw [mul_assoc, ← hu, ← off_energy]
  apply (pow_le_pow_left₀ (norm_nonneg _) (ht.trans (norm_sub_le _ _)) 2).trans
  change _ ≤ 2*‖u‖^2 + 2*‖w‖^2
  nlinarith [sq_nonneg (‖u‖-‖w‖)]

def charge (A : Finset (Pair k)) (v : Pair k → ℂ) (D : ℝ) (b : Pair k) :=
  if b ∈ A then D else 2*Complex.normSq (v b)

def collisionCost (A : Finset (Pair k)) (v : Pair k → ℂ) (D : ℝ)
    (h : Hash k l) (a : Pair k) :=
  ∑ b ∈ univ.erase a, if h a = h b then charge A v D b else 0

lemma charge_nonneg (A : Finset (Pair k)) (v : Pair k → ℂ) {D : ℝ} (hd : 0 ≤ D)
    (b : Pair k) : 0 ≤ charge A v D b := by
  unfold charge; split
  · exact hd
  · exact mul_nonneg (by norm_num) (Complex.normSq_nonneg _)

lemma charged (E : Space k) (A : Finset (Pair k)) (v : Pair k → ℂ)
    (h : Hash k l) (a : Pair k) :
    distSq (E ⊔ space v h) a ≤ 2*Complex.normSq (v a-1)*distSq E a +
      collisionCost A v (distSq E a) h a := by
  have hd : 0 ≤ distSq E a := sq_nonneg _
  by_cases hh : ∃ b ∈ univ.erase a, h a = h b ∧ b ∈ A
  · obtain ⟨b,hb,he,ha⟩ := hh
    apply (dist_mono (le_sup_left : E ≤ E ⊔ space v h) a).trans
    apply le_add_of_nonneg_of_le (mul_nonneg (mul_nonneg (by norm_num) (Complex.normSq_nonneg _)) hd)
    unfold collisionCost
    have hu := single_le_sum (f := fun b => if h a = h b then charge A v (distSq E a) b else 0)
      (fun i _ => ite_nonneg (charge_nonneg _ _ hd _) le_rfl) hb
    simpa only [if_pos he, charge, if_pos ha] using hu
  apply (improvement E v h a).trans
  apply add_le_add_right
  unfold collisionCost
  rw [mul_sum]
  apply sum_le_sum
  intro b hb
  by_cases he : h a = h b
  · have hn : b ∉ A := fun ha => hh ⟨b,hb,he,ha⟩
    simp [off,charge,he,hn]
  · simp [off,he]
end Projector.Current
