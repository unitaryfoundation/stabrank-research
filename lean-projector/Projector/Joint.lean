import Projector.HashStep
noncomputable section
namespace Projector.Current
open Finset Matrix
open scoped Matrix
variable {k l N R t r : ℕ}

def matrixOf (w : Pair k → Vec k) : Mat (Pair k) := Matrix.of fun x a => (w a).ofLp x

/-- All columns share the same list of N stabilizer terms. The final
right multiplier can be chosen independently for each output column. -/
def Reach (l N : ℕ) (E : Space k) :=
  ∀ w : Pair k → Vec k, (∀ a, w a ∈ E) → Prepared l N (bell k * matrixOf w)

lemma Reach.empty (k l : ℕ) : Reach l 0 (⊥ : Space k) := by
  intro w hw
  have he : w = 0 := funext (fun a => by simpa using hw a)
  refine ⟨fun _ => 0,fun _ => 0,by simp,?_⟩
  have hz : matrixOf w = 0 := by ext; simp [he,matrixOf]
  simp [hz]

lemma prepared_add {X Y : Mat (Pair k)} (hx : Prepared l N X) (hy : Prepared l R Y) :
    Prepared l (N+R) (X+Y) := by
  obtain ⟨v,D,hv,rfl⟩ := hx
  obtain ⟨w,C,hw,rfl⟩ := hy
  refine ⟨Fin.append v w,Fin.append D C,?_,?_⟩
  · intro i
    refine Fin.addCases ?_ ?_ i
    · intro j; simpa using hv j
    · intro j; simpa using hw j
  · rw [Fin.sum_univ_add]
    simp

lemma Reach.join {E F : Space k} (h : Reach l N E) (g : Reach l R F) :
    Reach l (N+R) (E ⊔ F) := by
  intro w hw
  choose x hx y hy he using fun a => Submodule.mem_sup.mp (hw a)
  have he' : matrixOf w = matrixOf x + matrixOf y := by
    ext i a
    simp [matrixOf,← he a]
  rw [he',Matrix.mul_add]
  exact prepared_add (h x hx) (g y hy)

lemma reach_bucket {v : Pair k → ℂ} (hv : Span v R) (h : Hash k l) :
    Reach l R (space v h) := by
  intro w hw
  choose c hc using fun a => (Submodule.mem_span_range_iff_exists_fun ℂ).mp (hw a)
  obtain ⟨u,hu,he⟩ := hash_span h hv
  refine ⟨u,fun _ y a => c a y,hu,?_⟩
  ext i a
  rw [Matrix.sum_apply]
  have hr : ∑ j, decodedTerm (u j) (fun y a => c a y) i a =
      ∑ y, hashState h v (i,y) * c a y := by
    rw [← he]
    simp only [decodedTerm,of_apply,Finset.sum_apply,Finset.sum_mul]
    rw [sum_comm]
  rw [hr,Matrix.mul_apply]
  simp only [matrixOf,of_apply,← hc a,WithLp.ofLp_sum,Finset.sum_apply,hashState,
    Finset.mul_sum,Finset.sum_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro y _
  apply sum_congr rfl
  intro b _
  simp [bucket,mul_ite,mul_comm,mul_left_comm,mul_assoc]

lemma start (S : Finset (Pair k)) : total ⊥ S = S.card := by
  have he (a : Pair k) : distSq ⊥ a = 1 := by
    have hz : (⊥ : Space k).starProjection (axis a) = 0 :=
      by simp
    rw [distSq,hz,sub_zero,EuclideanSpace.norm_sq_eq]
    simp [axis,apply_ite norm]
  simp [total,he]

/-- Joint-span decoder, via repeated choices at most as costly as the
conditional mean. No probability space for an infinite sequence is needed. -/
lemma iterate (v : Triple (k+k) → ℂ) (G : Code r k) (s : Bits r) (t : ℕ)
    (hv : sqNorm (v-CCZ _) ≤ 1/4) (hs : Span v R)
    {B : ℕ} (hB : ∀ z, (labels G z).card ≤ B)
    (hA : 4*(unionLabels G s t).card ≤ 2^l) (j : ℕ) :
    ∃ E : Space k, Reach l (j*R) E ∧
      total E (labels G s) ≤ (labels G s).card *
        ((3/4:ℝ)^j + 4*(B/(2*2^l*2^t : ℝ))) := by
  induction j with
  | zero =>
    rw [zero_mul,pow_zero]
    refine ⟨⊥,Reach.empty k l,?_⟩
    rw [start]
    exact le_mul_of_one_le_right (by positivity) (le_add_of_nonneg_right (by positivity))
  | succ j ih =>
    obtain ⟨E,hE,he⟩ := ih
    obtain ⟨w,h,hw,hh⟩ := one_trial v G s t hv hs hB hA E
    rw [Nat.succ_mul,pow_succ]
    exact ⟨_,hE.join (reach_bucket hw h),by linarith⟩
end Projector.Current
