import Projector.Experiment
import Projector.Sizes
noncomputable section
namespace Projector
open Finset Matrix
open scoped Matrix
variable {r k l n : ℕ}

abbrev Hash (k l : ℕ) := Pair k →ₗ[Bit] Bits l
def runHash (h : Hash k l) : Pair k → Bits l := ⇑h

def evalPair (l : ℕ) (a : Pair k) : Hash k l →+ Bits l where
  toFun h := h a
  map_zero' := rfl
  map_add' _ _ := rfl

lemma uniform_pair (a : Pair k) (ha : a ≠ 0) : Function.Surjective (evalPair l a) := by
  intro x
  by_cases hh : a.1 = 0
  · have hb : a.2 ≠ 0 := by intro h; exact ha (Prod.ext hh h)
    obtain ⟨G,hG⟩ := uniform_bits hb x
    exact ⟨G.comp (LinearMap.snd _ _ _),hG⟩
  obtain ⟨G,hG⟩ := uniform_bits hh x
  exact ⟨G.comp (LinearMap.fst _ _ _),hG⟩

lemma pair_law [Fintype (Hash k l)] (a b : Pair k) (hn : a ≠ b) :
    (collision (runHash (l := l)) a b).card * Fintype.card (Bits l) =
    Fintype.card (Hash k l) := by
  have hh := uniform_sum (evalPair l (a-b)) (uniform_pair _ (sub_ne_zero.mpr hn))
    (fun x => if x = 0 then (1:ℕ) else 0)
  rw [mul_comm]
  unfold collision
  simpa [evalPair,runHash,sub_eq_zero,sum_boole] using hh

lemma bell_real (k : ℕ) : (bell k)ᴴ = (bell k)ᵀ := by
  ext i j
  simp only [conjTranspose_apply, transpose_apply, bell, of_apply]
  split <;> simp [StarMul.star_mul, sign_star, normBell, mul_comm]

lemma select_columns (G : Code r k) (s : Bits r) :
    bell k * selector (labels G s) = columns G s := by
  unfold selector columns
  congr 2
  funext a
  simp [labels,keep]

def correctionM (G : Code r k) (s : Bits r) :=
  ∑ d ∈ univ.erase (0 : Bits r), sign (dot d s) • swapM (G d)

def sourceM (G : Code r k) (s : Bits r) (E F : Mat (Pair k)) :=
  (2:ℂ)^r • ((columns G s+E)*(columns G s+F)ᴴ)

lemma subtract_identity (G : Code r k) (s : Bits r) (E F : Mat (Pair k)) :
    sourceM G s E F - correctionM G s - 1 =
    (2:ℂ)^r • deviation (columns G s) E F := by
  have hr : (columns G s)ᴴ = (columns G s)ᵀ := by
    unfold columns
    rw [conjTranspose_mul, transpose_mul, bell_real, diagonal_conjTranspose, diagonal_transpose]
    have hk : star (keep G s) = keep G s := by
      funext a
      simp only [Pi.star_apply, keep]
      split <;> simp
    rw [hk]
  have hi : (1 : Mat (Pair k)) = (2:ℂ)^r • (columns G s * (columns G s)ᴴ) - correctionM G s := by
    rw [hr]; exact sector_identity G s
  rw [hi]
  unfold sourceM deviation
  rw [smul_sub]
  abel

lemma scale_energy {ι : Type} [Fintype ι] (A : Mat ι) (c : ℂ) :
    energy (c • A) = Complex.normSq c * energy A := by
  simp only [energy_entries, Matrix.smul_apply, smul_eq_mul, Complex.normSq_mul, Finset.mul_sum]

lemma relative_error (G : Code r k) (s : Bits r) (E F : Mat (Pair k))
    (hs : (labels G s).card * 2^r ≤ 2^(2*k)) {b : ℝ} (hb : 0 ≤ b)
    (he : energy (deviation (columns G s) E F) ≤ 3*(2*b+b^2)*(labels G s).card) :
    energy (sourceM G s E F - correctionM G s - 1) / 2^(2*k) ≤ 3*2^r*(2*b+b^2) := by
  rw [subtract_identity, scale_energy, div_le_iff₀ (by positivity)]
  have hc : Complex.normSq ((2:ℂ)^r) = (2:ℝ)^r * 2^r := by
    rw [Complex.normSq_eq_norm_sq, norm_pow]
    norm_num [sq]
  have hs' : ((labels G s).card:ℝ)*2^r ≤ 2^(2*k) := by exact_mod_cast hs
  rw [hc]
  calc
    _ ≤ (2:ℝ)^r*2^r*(3*(2*b+b^2)*(labels G s).card) :=
      mul_le_mul_of_nonneg_left he (by positivity)
    _ = 3*2^r*(2*b+b^2)*((labels G s).card*2^r) := by ring
    _ ≤ _ := by gcongr

lemma sector_capacity (G : Code r k) (hm : mass G < 1) (hr : r ≤ 2*k) :
    ∃ s, (labels G s).card * 2^r ≤ 2^(2*k) ∧
      0 < (labels G s).card ∧ 2*(labels G s).card ≤ 2^(2*k-r+1) ∧
      ∀ t, (labels G t).card ≤ 2^(2*k-r+1) := by
  obtain ⟨s,hs⟩ := small_sector G
  have eq : 2^(2*k-r+1)*2^r = (2:ℕ)*2^(2*k) := by
    rw [pow_succ, mul_right_comm, Nat.pow_sub_mul_pow _ hr, mul_comm]
  refine ⟨s,hs,(sizes G s hm).1,?_,?_⟩
  · apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^r by positivity)
    rw [eq, mul_assoc]
    exact Nat.mul_le_mul_left _ hs
  · intro t
    apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^r by positivity)
    rw [eq, pow_mul]
    exact (sizes G t hm).2

end Projector
