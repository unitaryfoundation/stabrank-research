import Projector.Comparison
import Projector.Transfer
noncomputable section
namespace Projector
open Finset
open scoped ComplexConjugate
variable {k R : ℕ}

lemma zero_coeff (v : Triple k → ℂ) :
    coeffs v 0 = conj (∑ x, CCZ k x * conj (v x)) := by
  unfold coeffs walsh
  rw [map_sum,mul_sum]
  apply Fintype.sum_equiv (index3 k).symm.toEquiv
  intro i
  have hs (b : Bit) : conj (sign b) = sign b := by unfold sign; split <;> simp
  have hd : dot 0 i = 0 := by simp [dot]
  simp only [hd, inBasis, LinearEquiv.coe_toEquiv, map_mul, starRingEnd_self_apply,
    CCZ, normBell, map_inv₀, Complex.conj_ofReal, hs, cubic]
  simp [show sign 0 = 1 by simp [sign],mul_assoc]

lemma normalized_input {d : ℝ} (hd : d^2 < 1) (h : Budget (CCZ k) d R) :
    ∃ v, Span v R ∧ (∑ z, Complex.normSq (coeffs (k:=k) v z)) = 1 ∧
      1-d^2 ≤ Complex.normSq (coeffs v 0) := by
  obtain ⟨u,hu,he⟩ := h
  let f := ∑ i, u i
  have hs : Span f R := ⟨u,hu,rfl⟩
  obtain ⟨hw,hf⟩ := fidelity_lower _ f (norm_CCZ k) hd he
  have hn : 0 < sqNorm f := by
    obtain ⟨x,hx⟩ := Function.ne_iff.mp hw
    exact (Complex.normSq_pos.mpr hx).trans_le
      (single_le_sum (f := fun x => Complex.normSq (f x))
        (fun i _ => Complex.normSq_nonneg _) (mem_univ x))
  let c := (Real.sqrt (sqNorm f) : ℂ)⁻¹
  have hc : Complex.normSq c = (sqNorm f)⁻¹ := by
    unfold c
    rw [map_inv₀, Complex.normSq_ofReal, ← sq, Real.sq_sqrt hn.le]
  refine ⟨_,hs.scale c,?_,hf.trans_eq ?_⟩
  · rw [coeffs_norm, norm_scale, hc, inv_mul_cancel₀ hn.ne']
  · have eq : (∑ x, CCZ k x * conj (c * f x)) =
        conj c * ∑ x, CCZ k x * conj (f x) := by
      simp only [map_mul,mul_sum]
      apply sum_congr rfl
      intros
      ring
    rw [zero_coeff,eq,Complex.normSq_conj,Complex.normSq_mul,Complex.normSq_conj,hc,
      fidelity,div_eq_mul_inv,mul_comm]

lemma twirl_full (v : Triple k → ℂ) (u p : Triple k) :
    twirlInput v u p =
      ∑ e, sign (dot (index3 k u) e) * (coeffs v e * fault e p) := by
  have h (e : Bits (3*k)) := twirl_fault u p e
  unfold twirlInput at *
  rw [expand_fault v (p+u),mul_sum]
  apply sum_congr rfl
  intro e _
  linear_combination coeffs v e * h e

end Projector
