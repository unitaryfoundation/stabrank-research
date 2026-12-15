import Projector.Clifford
noncomputable section
namespace Projector
open Finset
variable {k n : ℕ}

def index3 (k : ℕ) : Triple k ≃ₗ[Bit] Bits (3*k) := by
  rw [show 3*k=k+k+k by omega]
  exact (((bitSplit k k).symm.prodCongr (LinearEquiv.refl Bit (Bits k))).trans
    (bitSplit (k+k) k).symm)

def walsh (f : Bits n → ℂ) (e : Bits n) :=
  normBell n * ∑ x, sign (dot e x)*f x

lemma walsh_inv (f : Bits n → ℂ) (x : Bits n) : walsh (walsh f) x = f x := by
  have hh (y : Bits n) :
      ∑ e, sign (dot x e)*(normBell n*(sign (dot e y)*f y)) =
      (if x=y then (Fintype.card (Bits n):ℂ) else 0)*(normBell n*f y) := by
    rw [← ortho, sum_mul]
    apply sum_congr rfl
    intro e _
    rw [dot_comm x e]; ring
  unfold walsh
  have expand (e : Bits n) :
      sign (dot x e)*(normBell n * ∑ y, sign (dot e y)*f y) =
      ∑ y, sign (dot x e)*(normBell n*(sign (dot e y)*f y)) := by simp only [mul_sum]
  simp_rw [expand]
  rw [sum_comm]
  simp_rw [hh]
  simp only [ite_mul,zero_mul,sum_ite_eq,mem_univ,if_true]
  linear_combination f x * normal n

lemma norm_walsh (f : Bits n → ℂ) : sqNorm (walsh f) = sqNorm f := by
  have hh : Complex.normSq (normBell n) * Fintype.card (Bits n) = 1 := by
    have hc : (Fintype.card (Bits n) : ℝ) ≠ 0 := by positivity
    simp only [normBell,map_inv₀,Complex.normSq_ofReal,← sq,
      Real.sq_sqrt (Nat.cast_nonneg (α := ℝ) (Fintype.card (Bits n))),inv_mul_cancel₀ hc]
  simp only [sqNorm, walsh, Complex.normSq_mul, ← mul_sum]
  rw [twirl_entry,← mul_assoc,hh,one_mul]

lemma sign_sq (b : Bit) : sign b * sign b = 1 := by
  rw [← sign_add,bit_add]; simp [sign]

def inBasis (v : Triple k → ℂ) (x : Bits (3*k)) : ℂ :=
  sign (cubic ((index3 k).symm x)) * v ((index3 k).symm x)
def coeffs (v : Triple k → ℂ) := walsh (inBasis v)
def fault (e : Bits (3*k)) (p : Triple k) := sign (dot (index3 k p) e) * CCZ k p

lemma coeffs_norm (v : Triple k → ℂ) : ∑ e, Complex.normSq (coeffs v e) = sqNorm v := by
  change sqNorm (walsh (inBasis v)) = _
  rw [norm_walsh]
  apply Fintype.sum_equiv (index3 k).symm.toEquiv
  intro i
  have h (b : Bit) : Complex.normSq (sign b) = 1 := by unfold sign; split <;> simp
  simp [inBasis,Complex.normSq_mul,h]

lemma expand_fault (v : Triple k → ℂ) (p : Triple k) :
    v p = ∑ e, coeffs v e * fault e p := by
  have h := walsh_inv (inBasis v) (index3 k p)
  change normBell (3*k)*(∑ e, sign (dot (index3 k p) e)*coeffs v e) = _ at h
  simp only [inBasis, LinearEquiv.symm_apply_apply] at h
  calc
    _ = sign (cubic p)*(normBell (3*k)*(∑ e, sign (dot (index3 k p) e)*coeffs v e)) := by
      rw [h, ← mul_assoc, sign_sq, one_mul]
    _ = _ := by
      simp only [mul_sum, fault, CCZ, cubic]
      apply sum_congr rfl
      intros
      ring

lemma twirl_ccz (u p : Triple k) : twirlInput (CCZ k) u p = CCZ k p := by
  change sign (cubic p+cubic (p+u)) * (normBell _ * sign (cubic (p+u))) =
    normBell _ * sign (cubic p)
  rw [sign_add]
  linear_combination normBell (3*k) * sign (cubic p) * sign_sq (cubic (p+u))

lemma twirl_fault (u p : Triple k) (e : Bits (3*k)) :
    twirlInput (fault e) u p = sign (dot (index3 k u) e)*fault e p := by
  have hh := twirl_ccz u p
  unfold twirlInput at *
  simp only [fault, map_add, dot_add, sign_add] at *
  linear_combination sign (dot (index3 k p) e)*sign (dot (index3 k u) e)*hh

lemma twirl_expansion (v : Triple k → ℂ) (u p : Triple k) :
    twirlInput v u p = CCZ k p +
    ∑ e, (sign (dot (index3 k u) e) * coeffs (v-CCZ k) e)*fault e p := by
  have h (e : Bits (3*k)) := twirl_fault u p e
  have h0 := twirl_ccz u p
  have hh := expand_fault (v-CCZ k) (p+u)
  rw [Pi.sub_apply] at hh
  unfold twirlInput at *
  rw [← sub_eq_iff_eq_add', ← h0, ← mul_sub, hh, mul_sum]
  apply sum_congr rfl
  intro e _
  linear_combination coeffs (v-CCZ k) e * h e

end Projector
