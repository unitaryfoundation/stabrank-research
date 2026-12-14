import Projector.Joint
noncomputable section
namespace Projector.Current
open Finset Matrix
open scoped Matrix
variable {k r l R : ℕ}

def asVec (X : Mat (Pair k)) (a : Pair k) : Vec k := WithLp.toLp 2 (fun x => X x a)
def projected (E : Space k) (X : Mat (Pair k)) :=
  matrixOf (fun a => E.starProjection (asVec X a))
lemma col_energy (X : Mat (Pair k)) : energy X = ∑ a, ‖asVec X a‖^2 := by
  simp only [energy_entries,EuclideanSpace.norm_sq_eq,asVec,
    Complex.normSq_eq_norm_sq]

lemma col_product (X Y : Mat (Pair k)) (a : Pair k) :
    asVec (X*Y) a = ∑ b, Y b a • asVec X b := by
  ext i
  simp only [asVec,WithLp.ofLp_toLp,WithLp.ofLp_sum,Finset.sum_apply,
    WithLp.ofLp_smul,Pi.smul_apply,smul_eq_mul,Matrix.mul_apply,mul_comm]

lemma project_product (E : Space k) (X Y : Mat (Pair k)) :
    energy (projected E X * Y) ≤ energy (X*Y) := by
  rw [col_energy,col_energy]
  apply sum_le_sum
  intro a _
  have he : asVec (projected E X * Y) a = E.starProjection (asVec (X*Y) a) := by
    rw [col_product,col_product,map_sum]
    apply sum_congr rfl
    intro b _
    rw [map_smul]
    rfl
  rw [he]
  exact pow_le_pow_left₀ (norm_nonneg _) (E.norm_starProjection_apply_le _) _

lemma selector_contract (S : Finset (Pair k)) (X : Mat (Pair k)) :
    energy (selector S * X) ≤ energy X := by
  rw [energy_entries,energy_entries]
  apply sum_le_sum
  intro a _
  apply sum_le_sum
  intro b _
  by_cases hb : b ∈ S
  · simp [selector,diagonal_mul,hb]
  · simpa [selector,diagonal_mul,hb] using Complex.normSq_nonneg (X b a)

lemma projection_error (E : Space k) (S : Finset (Pair k)) :
    energy (projected E (selector S) - selector S) = total E S := by
  have he (a : Pair k) : asVec (selector S) a = if a ∈ S then axis a else 0 := by
    ext x
    by_cases h : x = a
    · subst x
      by_cases ha : a ∈ S <;> simp [asVec,selector,axis,ha]
    · by_cases ha : a ∈ S <;> simp [asVec,selector,axis,ha,diagonal_apply,h]
  rw [col_energy,total,← sum_filter_of_ne (s := univ) (p := fun a => a ∈ S)]
  · rw [filter_mem_eq_inter,univ_inter]
    apply sum_congr rfl
    intro a ha
    change ‖E.starProjection (asVec (selector S) a) - asVec (selector S) a‖^2 = _
    rw [he,if_pos ha,norm_sub_rev]; rfl
  · intro a _ hne
    by_contra hn
    apply hne
    change ‖E.starProjection (asVec (selector S) a) - asVec (selector S) a‖^2 = 0
    simp [he,hn]

lemma energy_two (X Y : Mat (Pair k)) :
    energy (X+Y) ≤ 2*(energy X+energy Y) := by
  have h := energy_nonneg (X-Y)
  unfold energy at *
  simp only [conjTranspose_add,conjTranspose_sub,Matrix.add_mul,Matrix.sub_mul,
    Matrix.mul_add,Matrix.mul_sub,trace_add,trace_sub,Complex.add_re,Complex.sub_re] at *
  linarith

lemma restore_projection (G : Code r k) (s : Bits r) (E : Space k)
    (h : Reach l R E) : ∃ W, Prepared l R W ∧
    energy ((2:ℂ)^r • (W*Wᴴ) - correctionM G s - 1) ≤
      (2:ℝ)^r*2^r*(4*total E (labels G s)) := by
  let S := labels G s
  let U := columns G s
  let W := bell k * projected E (selector S)
  have ho : (bell k)ᴴ * bell k = 1 := by rw [bell_real,bell_orthogonal]
  have hu : U = bell k * selector S := (select_columns G s).symm
  have hW : Prepared l R W := h _ (fun a => proj_mem E _)
  have hdiff : energy (W-U) = total E S := by
    rw [hu]
    unfold W
    rw [← Matrix.mul_sub,unitary_energy _ ho,projection_error]
  have h1 : energy (W*(W-U)ᴴ) ≤ total E S := by
    rw [← hdiff,← energy_star (W-U)]
    unfold W
    rw [Matrix.mul_assoc,unitary_energy _ ho]
    exact (project_product _ _ _).trans (selector_contract _ _)
  have h2 : energy ((W-U)*Uᴴ) ≤ total E S := by
    rw [mixed_comm,← hdiff,← energy_star (W-U),hu,Matrix.mul_assoc,unitary_energy _ ho]
    exact selector_contract _ _
  have hh : energy (W*Wᴴ - U*Uᴴ) ≤ 4*total E S := by
    rw [show W*Wᴴ - U*Uᴴ = W*(W-U)ᴴ + (W-U)*Uᴴ by
          rw [conjTranspose_sub,Matrix.mul_sub,Matrix.sub_mul]; abel]
    linarith [energy_two (W*(W-U)ᴴ) ((W-U)*Uᴴ)]
  have hid := subtract_identity G s (W-U) (W-U)
  change (2:ℂ)^r • ((U+(W-U))*(U+(W-U))ᴴ) - _ - 1 =
    (2:ℂ)^r • ((U+(W-U))*(U+(W-U))ᴴ - U*Uᴴ) at hid
  rw [show U+(W-U) = W by abel] at hid
  refine ⟨W,hW,?_⟩
  have hc : Complex.normSq ((2:ℂ)^r) = (2:ℝ)^r * 2^r := by
    rw [Complex.normSq_eq_norm_sq,norm_pow]
    norm_num [sq]
  rw [hid,scale_energy,hc]
  exact mul_le_mul_of_nonneg_left hh (by positivity : 0 ≤ (2:ℝ)^r * 2^r)
end Projector.Current
