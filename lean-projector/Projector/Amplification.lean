import Projector.Fault
noncomputable section
namespace Projector
open Finset
variable {V Ω : Type} [AddCommGroup V] [Module Bit V] [Fintype V] [Fintype Ω] [Nonempty Ω]
  {n t R : ℕ}

lemma rescale_budget (v r : V → ℂ) (c : ℂ) {b : ℝ} (hb : 0 ≤ b)
    (hs : Span (fun x => c*v x + r x) R) (hc : 0 < Complex.normSq c)
    (he : sqNorm r ≤ b*Complex.normSq c) : Budget v (Real.sqrt b) R := by
  have hn := Complex.normSq_pos.mp hc
  apply (hs.scale c⁻¹).budget
  have eq : (fun x => c⁻¹*(c*v x+r x))-v = fun x => c⁻¹*r x := by
    funext x
    simp [mul_add,hn]
  rw [eq, norm_scale, map_inv₀, Real.sq_sqrt hb, inv_mul_le_iff₀ hc, mul_comm]
  exact he

/-- Entire error words are indexed by z. Their coefficients need not
factor across resource states. The output of a word is split into an
ideal component and a residual. -/
theorem amplify_words (v : V → ℂ) (a : Bits n → ℂ) (p : Bits n → Ω → ℂ)
    (r : Bits n → Ω → V → ℂ) {δ : ℝ} (hd : δ^2 < 1)
    (ht : ∑ z, Complex.normSq (a z) = 1) (ha : 1-δ^2 ≤ Complex.normSq (a 0))
    (hp : ∀ i, p 0 i = 1) (hr : ∀ i, r 0 i = 0)
    (he : ∀ z, z ≠ 0 → ∑ i, sqNorm (r z i) ≤ (Fintype.card Ω:ℝ)/255^t)
    (hs : ∀ w, Span (fun x => mix a p w*v x + mixVec a r w x) R) :
    Budget v (Real.sqrt (δ^2/(1-δ^2)/255^t)) R := by
  let D := (Fintype.card (Bits n):ℝ)
  let N := (Fintype.card Ω:ℝ)
  have hD : 0 < D := by unfold D; positivity
  have hN : 0 < N := by unfold N; positivity
  have hg : D*N*Complex.normSq (a 0) ≤ ∑ w, Complex.normSq (mix a p w) := by
    rw [scalar_mix]
    have h := single_le_sum (f := fun z => Complex.normSq (a z) * ∑ i, Complex.normSq (p z i))
      (fun z _ => mul_nonneg (Complex.normSq_nonneg _) (sum_nonneg fun _ _ =>
        Complex.normSq_nonneg _)) (mem_univ (0 : Bits n))
    have hh := mul_le_mul_of_nonneg_left h hD.le
    simpa [D,N,hp,mul_assoc,mul_comm,mul_left_comm] using hh
  have hb : ∑ w, sqNorm (mixVec a r w) ≤ D*N*(1-Complex.normSq (a 0))/255^t := by
    rw [vector_mix]
    let f := fun z => Complex.normSq (a z)*∑ i, sqNorm (r z i)
    have h0 : f 0 = 0 := by simp [f,hr,sqNorm]
    have hm : ∑ z, f z ≤ (1-Complex.normSq (a 0))*(N/255^t) := by
      rw [← add_sum_erase univ f (mem_univ 0), h0, zero_add]
      calc
        _ ≤ ∑ z ∈ univ.erase (0:Bits n), Complex.normSq (a z)*(N/255^t) :=
          sum_le_sum (fun z hz => mul_le_mul_of_nonneg_left (he z (mem_erase.mp hz).1)
            (Complex.normSq_nonneg _))
        _ = _ := by rw [← sum_mul, sum_erase_eq_sub (mem_univ _),ht]
    exact (mul_le_mul_of_nonneg_left hm hD.le).trans_eq (by ring)
  obtain ⟨w,hw,hh⟩ := amplify (fun w => Complex.normSq (mix a p w))
    (fun w => sqNorm (mixVec a r w)) (fun w => norm_nonneg' _) (mul_pos hD hN)
    hd ha t hg hb
  have : 0 < 1-δ^2 := by linarith
  exact rescale_budget v _ _ (by positivity) (hs w) hw hh

end Projector
