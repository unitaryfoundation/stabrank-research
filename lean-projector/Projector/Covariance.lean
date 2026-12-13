import Projector.Twirl
import Projector.Bounds
noncomputable section
namespace Projector
open Finset Matrix
open scoped Matrix
variable {n : ℕ} {ι J H : Type} [Fintype ι] [Fintype J] [Fintype H]

def decodedError (a : Bits n → ℂ) (A : Bits n → H → J → Mat ι)
    (w : H × Bits n) : Mat ι := twisted a (fun e => ∑ j, A e w.1 j) w.2

/-- Lemma 9 in quadratic-form form. W may have just one nonzero row.
No independence between the J maps after conditioning is required. -/
theorem covariance (a : Bits n → ℂ) (A : Bits n → H → J → Mat ι)
    (U : Mat ι) {e : ℝ} (ha : ∑ z, Complex.normSq (a z) ≤ e)
    (bucket : ∀ z j (W : Mat ι), ∑ h, energy (A z h j * Wᴴ) ≤
      (Fintype.card H : ℝ)*4*energy (U*Wᴴ)) (W : Mat ι) :
    ∑ w, energy (decodedError a A w * Wᴴ) ≤
      (Fintype.card (H × Bits n) : ℝ) * beta (Fintype.card J) e * energy (U * Wᴴ) := by
  let L := (Fintype.card J : ℝ)
  let N := (Fintype.card H : ℝ)
  let D := (Fintype.card (Bits n) : ℝ)
  have hl : 0 ≤ L := by unfold L; positivity
  have hn : 0 ≤ N := by unfold N; positivity
  have hd : 0 ≤ D := by unfold D; positivity
  have hw := energy_nonneg (U*Wᴴ)
  have bound (z : Bits n) :
      ∑ h, energy (∑ j, A z h j * Wᴴ) ≤ L*(L*(N*4*energy (U*Wᴴ))) := by
    calc
      _ ≤ ∑ h, L * ∑ j, energy (A z h j * Wᴴ) :=
        sum_le_sum (fun h _ => energy_sum (fun j => A z h j * Wᴴ))
      _ ≤ _ := by
        rw [← mul_sum, sum_comm]
        apply mul_le_mul_of_nonneg_left _ hl
        have h := sum_le_card_nsmul univ (fun j => ∑ h, energy (A z h j * Wᴴ))
          (N*4*energy (U*Wᴴ)) (fun j _ => bucket z j W)
        rw [card_univ, nsmul_eq_mul] at h
        exact h
  have ht (h : H) :
      ∑ b, energy (decodedError a A (h,b) * Wᴴ) =
        D * ∑ z, Complex.normSq (a z)*energy (∑ j, A z h j * Wᴴ) := by
    simpa only [decodedError, twisted, Finset.sum_mul, Matrix.smul_mul] using
      twirl_energy a (fun z => ∑ j, A z h j * Wᴴ)
  rw [Fintype.sum_prod_type, Fintype.card_prod, Nat.cast_mul]
  simp_rw [ht]
  rw [← mul_sum, sum_comm]
  calc
    _ ≤ D * ∑ z, Complex.normSq (a z)*(L*(L*(N*4*energy (U*Wᴴ)))) := by
      apply mul_le_mul_of_nonneg_left _ hd
      apply sum_le_sum
      intro z _
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (bound z) (Complex.normSq_nonneg _)
    _ ≤ D*(e*(L*(L*(N*4*energy (U*Wᴴ))))) := by
      rw [← Finset.sum_mul]
      gcongr
    _ = _ := by unfold beta L N D; ring

theorem reconstruction [Nonempty H] (a : Bits n → ℂ) (A : Bits n → H → J → Mat ι)
    (U : Mat ι) {e M : ℝ} (he : 0 ≤ e) (ha : ∑ z, Complex.normSq (a z) ≤ e)
    (hu : energy (U*Uᴴ) ≤ M)
    (bucket : ∀ z j (W : Mat ι), ∑ h, energy (A z h j * Wᴴ) ≤
      (Fintype.card H : ℝ)*4*energy (U*Wᴴ)) :
    ∃ i j, energy (deviation U (decodedError a A i) (decodedError a A j)) ≤
      3*(2*beta (Fintype.card J) e + beta (Fintype.card J) e ^ 2)*M :=
  restore_tested _ _ _ _ (by unfold beta; positivity) hu (covariance a A U ha bucket)

end Projector
