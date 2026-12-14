import Projector.Projection
noncomputable section
namespace Projector.Current
open Finset
variable {k l t r R : ℕ}

lemma charge_total (v : Pair k → ℂ) (A : Finset (Pair k)) (D : ℝ) :
    ∑ b, charge A v D b = A.card*D + 2*tailMass A v := by
  rw [← sum_add_sum_compl A]
  have h1 : ∑ b ∈ A, charge A v D b = ∑ _ ∈ A, D :=
    sum_congr rfl fun b hb => if_pos hb
  have h2 : ∑ b ∈ Aᶜ, charge A v D b = ∑ b ∈ Aᶜ, 2*Complex.normSq (v b) :=
    sum_congr rfl fun b hb => if_neg (mem_compl.mp hb)
  rw [h1,h2,sum_const,nsmul_eq_mul,← mul_sum]
  rfl

lemma hash_mean [Fintype (Hash k l)] (A : Finset (Pair k)) (v : Pair k → ℂ)
    {D : ℝ} (hd : 0 ≤ D) (a : Pair k) (hA : 4*A.card ≤ 2^l) :
    (∑ h : Hash k l, collisionCost A v D h a) ≤
      ∑ _ : Hash k l, (D/4 + 2*tailMass A v / 2^l) := by
  let N := (Fintype.card (Hash k l) : ℝ)
  have hn : 0 ≤ N := by unfold N; positivity
  have hh (b : Pair k) (hb : b ∈ univ.erase a) :
      ∑ h : Hash k l, (if h a = h b then charge A v D b else 0) =
        N/(2:ℝ)^l * charge A v D b := by
    have hc := pair_law (l := l) a b (mem_erase.mp hb).1.symm
    rw [show Fintype.card (Bits l) = 2^l by simp [Bits,Bit,ZMod.card]] at hc
    rw [← sum_filter,sum_const,nsmul_eq_mul]
    congr 1
    rw [eq_div_iff (by positivity)]
    unfold N
    unfold collision runHash at hc
    exact_mod_cast hc
  unfold collisionCost
  rw [sum_comm,sum_congr rfl hh,← mul_sum,sum_const,card_univ,nsmul_eq_mul]
  apply (mul_le_mul_of_nonneg_left (sum_le_sum_of_subset_of_nonneg (erase_subset a univ)
      (fun b _ _ => charge_nonneg A v hd b)) (by positivity : 0 ≤ N/(2:ℝ)^l)).trans
  rw [charge_total,div_mul_eq_mul_div,mul_div_assoc]
  apply mul_le_mul_of_nonneg_left _ hn
  rw [add_div]
  apply add_le_add_left
  rw [div_le_iff₀ (by positivity)]
  have he : 4*(A.card:ℝ) ≤ 2^l := by exact_mod_cast hA
  linarith [mul_le_mul_of_nonneg_right he hd]

def total (E : Space k) (S : Finset (Pair k)) := ∑ a ∈ S, distSq E a

lemma choose_hash (E : Space k) (A S : Finset (Pair k)) (v : Pair k → ℂ)
    (hA : 4*A.card ≤ 2^l) :
    ∃ h : Hash k l, total (E ⊔ space v h) S ≤
      2*(∑ a ∈ S, Complex.normSq (v a-1)*distSq E a) +
      total E S / 4 + S.card*(2*tailMass A v / 2^l) := by
  classical
  letI : Fintype (Hash k l) := Fintype.ofInjective
    (fun h : Hash k l => (h : Pair k → Bits l)) DFunLike.coe_injective
  let score (a : Pair k) := 2*Complex.normSq (v a-1)*distSq E a +
    (distSq E a/4 + 2*tailMass A v / 2^l)
  have hm : (∑ h : Hash k l, total (E ⊔ space v h) S) ≤ ∑ _ : Hash k l, ∑ a ∈ S, score a := by
    unfold total
    rw [sum_comm,sum_comm (s := univ) (t := S) (f := fun (_ : Hash k l) a => score a)]
    apply sum_le_sum
    intro a _
    apply (sum_le_sum (fun h _ => charged E A v h a)).trans
    unfold score
    rw [sum_add_distrib,sum_add_distrib (f := fun (_ : Hash k l) => 2*Complex.normSq (v a-1)*distSq E a)]
    exact add_le_add le_rfl (hash_mean A v (sq_nonneg _) a hA)
  obtain ⟨h,_,hh⟩ := exists_le_of_sum_le univ_nonempty hm
  refine ⟨h,hh.trans_eq ?_⟩
  simp only [score,total,sum_add_distrib,← sum_div,sum_const,nsmul_eq_mul,mul_assoc,← mul_sum]
  ring

lemma one_trial (v : Triple (k+k) → ℂ) (G : Code r k) (s : Bits r) (t : ℕ)
    (hv : sqNorm (v-CCZ _) ≤ 1/4) (hs : Span v R)
    {B : ℕ} (hB : ∀ z, (labels G z).card ≤ B)
    (hA : 4*(unionLabels G s t).card ≤ 2^l) (E : Space k) :
    ∃ (w : Pair k → ℂ) (h : Hash k l), Span w R ∧
      total (E ⊔ space w h) (labels G s) ≤
        3/4 * total E (labels G s) + (labels G s).card * (B/(2*2^l*2^t : ℝ)) := by
  obtain ⟨π,u,hu⟩ := twirl_choice v G s t hv hB (distSq E) (fun _ => sq_nonneg _)
    ((labels G s).card/(2:ℝ)^l) (by positivity)
  obtain ⟨h,hh⟩ := choose_hash E _ (labels G s) (sample v π G s u) hA
  refine ⟨_,h,paired_span π G s (twirl_span hs ((index3 _).symm u)),?_⟩
  apply hh.trans
  unfold total
  linear_combination 2 * hu

end Projector.Current
