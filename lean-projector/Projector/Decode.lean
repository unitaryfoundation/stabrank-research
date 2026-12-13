import Projector.Covariance
import Projector.Buckets
noncomputable section
namespace Projector
open Finset Matrix
open scoped Matrix
variable {ι H B : Type} [Fintype ι] [DecidableEq ι] [Fintype H] [DecidableEq B]

lemma unitary_energy (P : Mat ι) (hp : Pᴴ * P = 1) (X : Mat ι) :
    energy (P*X) = energy X := by
  unfold energy
  rw [conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc Pᴴ, hp, Matrix.one_mul]

omit [DecidableEq ι] in
lemma sparse_row (v : ι → ℂ) (hs : ∀ i j, v i ≠ 0 → v j ≠ 0 → i = j) :
    Complex.normSq (∑ i, v i) = ∑ i, Complex.normSq (v i) := by
  by_cases h : ∃ i, v i ≠ 0
  · obtain ⟨i,hi⟩ := h
    have hz : ∀ j ∈ univ, j ≠ i → v j = 0 := by
      intro j _ hn
      by_contra he
      exact hn (hs j i he hi)
    rw [sum_eq_single_of_mem i (mem_univ i) hz, sum_eq_single_of_mem i (mem_univ i)]
    intro j hj hn
    simp [hz j hj hn]
  · push Not at h
    simp [h]

omit [DecidableEq ι] in
/-- Row disjointness makes the column energies add without cross terms. -/
theorem sparse_energy (D W : Mat ι)
    (hs : ∀ x a b, D x a ≠ 0 → D x b ≠ 0 → a = b) :
    energy (D*W) = ∑ j, ∑ a, (∑ x, Complex.normSq (D x a))*Complex.normSq (W a j) := by
  rw [energy_entries]
  apply sum_congr rfl
  intro j _
  simp only [Matrix.mul_apply, Finset.sum_mul]
  rw [sum_comm (f := fun a x => Complex.normSq (D x a)*Complex.normSq (W a j))]
  apply sum_congr rfl
  intro x _
  simp only [← Complex.normSq_mul]
  apply sparse_row
  intro a b ha hb
  exact hs x a b (left_ne_zero_of_mul ha) (left_ne_zero_of_mul hb)

def selector (S : Finset ι) : Mat ι := Matrix.diagonal fun a => if a ∈ S then 1 else 0
def decode (S T : Finset ι) (h : ι → B) (active : ι → Bool) (phase : ι → Bit) : Mat ι :=
  Matrix.of fun x a =>
    if x ∈ T ∧ a ∈ S ∧ active a = true ∧ h a = h x then sign (phase x) else 0

omit [Fintype ι] in
lemma decode_sparse (S T : Finset ι) (h : ι → B) (active : ι → Bool) (phase : ι → Bit)
    (iso : ∀ a ∈ S, active a = true → ∀ b ∈ S, h a = h b → a = b) :
    ∀ x a b, decode S T h active phase x a ≠ 0 →
      decode S T h active phase x b ≠ 0 → a = b := by
  intro x a b ha hb
  simp only [decode, of_apply, ne_eq] at ha hb
  split at ha <;> try contradiction
  split at hb <;> try contradiction
  grind

lemma decode_column (S T : Finset ι) (h : ι → B) (active : ι → Bool)
    (phase : ι → Bit) (a : ι) :
    ∑ x, Complex.normSq (decode S T h active phase x a) ≤
      if a ∈ S then (hits T a h : ℝ) else 0 := by
  have hsign (i : ι) : Complex.normSq (sign (phase i)) = 1 := by
    unfold sign; split <;> simp
  by_cases ha : a ∈ S
  · rw [if_pos ha]
    unfold hits
    have hr : ∑ x ∈ T.filter (fun x => h a = h x), Complex.normSq (decode S T h active phase x a) =
        ∑ x, Complex.normSq (decode S T h active phase x a) := by
      apply sum_subset (subset_univ _)
      intro x _ hx
      simp only [mem_filter] at hx
      simp only [decode, of_apply]
      rw [if_neg (fun h' => hx ⟨h'.1,h'.2.2.2⟩), Complex.normSq_zero]
    rw [← hr]
    simpa only [nsmul_eq_mul, mul_one] using sum_le_card_nsmul
      (T.filter (fun x => h a = h x)) (fun x => Complex.normSq (decode S T h active phase x a))
      1 (by intro x _; simp only [decode, of_apply]; split <;> simp [hsign])
  · simp [decode,ha]

theorem bucket_energy (P : Mat ι) (hp : Pᴴ*P = 1) (S T : Finset ι)
    (h : H → ι → B) (active : H → ι → Bool) (phase : ι → Bit)
    (hi : ∀ i, ∀ a ∈ S, active i a = true → ∀ b ∈ S, h i a = h i b → a = b)
    (hh : ∀ a, ∑ i, hits T a (h i) ≤ 4*Fintype.card H) (W : Mat ι) :
    ∑ i, energy (P * decode S T (h i) (active i) phase * Wᴴ) ≤
      (Fintype.card H : ℝ)*4*energy (P * selector S * Wᴴ) := by
  let D := fun i => decode S T (h i) (active i) phase
  have col (a : ι) : ∑ i, ∑ x, Complex.normSq (D i x a) ≤
      if a ∈ S then (Fintype.card H:ℝ)*4 else 0 := by
    refine (sum_le_sum (s := univ) (fun i _ =>
      decode_column S T (h i) (active i) phase a)).trans ?_
    by_cases ha : a ∈ S
    · simp only [ha, if_true, ← Nat.cast_sum]
      rw [mul_comm]
      exact_mod_cast hh a
    · simp [ha]
  have hs (i : H) := sparse_energy (D i) Wᴴ (decode_sparse S T _ _ phase (hi i))
  simp only [Matrix.mul_assoc, unitary_energy P hp]
  change ∑ i, energy (D i * Wᴴ) ≤ _
  simp_rw [hs]
  rw [energy_entries, sum_comm, mul_sum]
  apply sum_le_sum
  intro j _
  rw [sum_comm, mul_sum]
  apply sum_le_sum
  intro a _
  rw [← Finset.sum_mul]
  refine (mul_le_mul_of_nonneg_right (col a) (Complex.normSq_nonneg _)).trans ?_
  by_cases ha : a ∈ S <;> simp [selector, diagonal_mul, ha]

end Projector
