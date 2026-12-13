import Projector.FourMap
noncomputable section
namespace Projector
open Finset
open scoped ComplexConjugate
variable {k : ℕ}

lemma coeff_orthogonal (w : Bits k) (p : Pair k) (a b : Bits k) :
    ∑ z : Bits k, conj (coeff w (p,z) a)*coeff w (p,z) b =
      if a=b then (2:ℂ)^k else 0 := by
  simp only [coeff,map_prod,← prod_mul_distrib]
  rw [← Fintype.prod_sum (κ := fun _ => Bit)
    (fun i z => conj (gate (w i) (p.1 i) (p.2 i) z (a i)) *
      gate (w i) (p.1 i) (p.2 i) z (b i))]
  simp_rw [gate_orthogonal]
  rw [prod_ite_zero]
  simp [funext_iff]

lemma parseval4 (w : Bits k) (p : Pair k) (v : Bits k → ℂ) :
    ∑ z : Bits k, Complex.normSq (∑ b, coeff w (p,z) b * v b) =
      2^k*sqNorm v := by
  apply Complex.ofReal_injective
  simp only [sqNorm, Complex.ofReal_sum,Complex.ofReal_mul,Complex.ofReal_pow,
    Complex.ofReal_ofNat,Complex.normSq_eq_conj_mul_self,map_sum,map_mul]
  have h (a b : Bits k) :
      ∑ z, conj (coeff w (p,z) a)*conj (v a)*(coeff w (p,z) b * v b) =
        (if a=b then (2:ℂ)^k else 0)*(conj (v a)*v b) := by
    rw [← coeff_orthogonal w p, sum_mul]
    apply sum_congr rfl
    intros
    ring
  simp only [sum_mul,mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  simp only [h,ite_mul,zero_mul,sum_ite_eq',mem_univ,if_true]

theorem norm4 (v : Bits (4*k) → ℂ) :
    ∑ w : Bits k, sqNorm (K4 w v) = 2^k*sqNorm v := by
  let e := Equiv.ofBijective (addr k) (addr_bijective k)
  have he := Equiv.sum_comp e (fun x => Complex.normSq (v x))
  rw [Fintype.sum_prod_type] at he
  simp_rw [Fintype.sum_prod_type (α₁ := Pair k) (α₂ := Bits k)] at he
  unfold sqNorm
  rw [← he,mul_sum]
  apply sum_congr rfl
  intro w _
  rw [Fintype.sum_prod_type,mul_sum]
  apply sum_congr rfl
  intro p _
  exact parseval4 w p (fun b => v (addr k (w,p,b)))

theorem gamma_mass (k : ℕ) :
    ∑ w : Bits k, Complex.normSq (gamma4 w) = 2^k := by
  have hh := norm4 (k := k) (T (4*k))
  simp_rw [ideal4, norm_scale, norm_CCZ, norm_T, mul_one] at hh
  exact hh

lemma sub4 (w : Bits k) (f g : Bits (4*k) → ℂ) :
    K4 w (f-g) = K4 w f-K4 w g := by
  funext p
  simp [K4,mul_sub,sum_sub_distrib]

end Projector
