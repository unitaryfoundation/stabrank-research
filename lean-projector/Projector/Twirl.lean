import Projector.Bell
import Projector.Restore
noncomputable section
namespace Projector
open Matrix Finset
open scoped Matrix ComplexConjugate

variable {n : ℕ} {ι J : Type} [Fintype ι] [Fintype J]

lemma sign_star (x : Bit) : star (sign x) = sign x := by unfold sign; split <;> simp

lemma twirl_entry (v : Bits n → ℂ) :
    ∑ b : Bits n, Complex.normSq (∑ e, sign (dot b e) * v e) =
      (Fintype.card (Bits n) : ℝ) * ∑ e, Complex.normSq (v e) := by
  apply Complex.ofReal_injective
  simp only [Complex.ofReal_sum, Complex.ofReal_mul, Complex.ofReal_natCast,
    Complex.normSq_eq_conj_mul_self, map_sum, map_mul, ← Complex.star_def, sign_star]
  have eins : ∀ i j : Bits n,
      ∑ b, (sign (dot b i) * star (v i)) * (sign (dot b j) * v j) =
       (if i = j then (Fintype.card (Bits n) : ℂ) else 0) * (star (v i) * v j) := by
    intro i j
    rw [← ortho, sum_mul]
    apply sum_congr rfl
    intros
    ring
  simp only [Finset.sum_mul, Finset.mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  simp only [eins, ite_mul, zero_mul, sum_ite_eq', mem_univ, if_true]

lemma energy_entries (A : Mat ι) :
    energy A = ∑ j, ∑ i, Complex.normSq (A i j) := by
  simp only [energy, Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Complex.re_sum,
    conjTranspose_apply, Complex.star_def, ← Complex.normSq_eq_conj_mul_self,
    Complex.ofReal_re]

lemma energy_sum (A : J → Mat ι) :
    energy (∑ j, A j) ≤ (Fintype.card J : ℝ) * ∑ j, energy (A j) := by
  simp only [energy_entries, Matrix.sum_apply]
  rw [sum_comm (f := fun j c => ∑ i, Complex.normSq (A j i c)), mul_sum]
  apply sum_le_sum
  intro c _
  rw [sum_comm (f := fun j i => Complex.normSq (A j i c)), mul_sum]
  apply sum_le_sum
  intro i _
  simp only [Complex.normSq_eq_norm_sq]
  have hh := sum_mul_sq_le_sq_mul_sq univ (fun _ : J => (1:ℝ)) (fun j => ‖A j i c‖)
  simp only [one_mul, one_pow, sum_const, card_univ, nsmul_eq_mul, mul_one] at hh
  exact le_trans (pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le _ _) 2) hh

def twisted (a : Bits n → ℂ) (A : Bits n → Mat ι) (b : Bits n) : Mat ι :=
  ∑ e, (sign (dot b e)*a e) • A e

theorem twirl_energy (a : Bits n → ℂ) (A : Bits n → Mat ι) :
    ∑ b, energy (twisted a A b) =
      (Fintype.card (Bits n) : ℝ) * ∑ e, Complex.normSq (a e) * energy (A e) := by
  simp only [energy_entries, twisted, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul,
    mul_assoc, Finset.mul_sum]
  rw [sum_comm, sum_comm (f := fun e j =>
    ∑ i, (Fintype.card (Bits n) : ℝ) * (Complex.normSq (a e) * Complex.normSq (A e i j)))]
  apply sum_congr rfl
  intro j _
  rw [sum_comm, sum_comm (f := fun e i =>
    (Fintype.card (Bits n) : ℝ) * (Complex.normSq (a e) * Complex.normSq (A e i j)))]
  apply sum_congr rfl
  intro i _
  simpa only [Complex.normSq_mul, Finset.mul_sum] using
    twirl_entry (fun e => a e * A e i j)

end Projector
