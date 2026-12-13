import Projector.Evaluation
import Projector.Tensor
import Projector.Twirl
noncomputable section
namespace Projector
open Finset
variable {B K V Ω : Type} [Fintype B] [DecidableEq B] [Field K] [Fintype Kˣ]
  [Fintype V] [Fintype Ω]

/-- A single nonzero fault form in any one of the three blocks suffices.
Only its marginal distribution is used. -/
theorem fault_expectation (U : Set (B → K)) {t : ℕ} (h : Separates U t)
    (hq : Fintype.card Kˣ = 255) (β : B → K) (hb : ∃ i, β i ≠ 0)
    (draw : Ω → B → Kˣ)
    (uniform : ∀ g : (B → Kˣ) → ℝ,
      (Fintype.card (B → Kˣ):ℝ) * ∑ w, g (draw w) =
        (Fintype.card Ω:ℝ) * ∑ x, g x)
    (v : Ω → V → ℂ) (hn : ∀ w, sqNorm (v w) ≤ 1)
    (hk : ∀ w, ¬ Accept U β (draw w) → v w = 0) :
    ∑ w, sqNorm (v w) ≤ (Fintype.card Ω:ℝ)/255^t := by
  classical
  let A := univ.filter (Accept U β)
  let g := fun x => if x ∈ A then (1:ℝ) else 0
  have hh : ∑ w, sqNorm (v w) ≤ ∑ w, g (draw w) := by
    refine sum_le_sum ?_
    intro w _
    by_cases hw : Accept U β (draw w)
    · simpa [g,A,hw] using hn w
    · simp [g,A,hw,hk w hw,sqNorm]
  have hcount := multiplier_count h hb A (fun x hx => (mem_filter.mp hx).2)
  rw [hq] at hcount
  have hc : (A.card:ℝ)*255^t ≤ (Fintype.card (B → Kˣ):ℝ) := by
    rw [Fintype.card_fun,hq]
    exact_mod_cast hcount
  have hg : ∑ x, g x = (A.card:ℝ) := by simp [g]
  have hp : (0:ℝ) < Fintype.card (B → Kˣ) := by positivity
  apply hh.trans
  rw [le_div_iff₀ (by positivity : (0:ℝ) < 255^t)]
  apply le_of_mul_le_mul_left _ hp
  rw [← mul_assoc, uniform, hg, mul_assoc]
  exact (mul_le_mul_of_nonneg_left hc (by positivity :
    (0:ℝ) ≤ Fintype.card Ω)).trans_eq (mul_comm _ _)

variable {n : ℕ}

def mix (a : Bits n → ℂ) (f : Bits n → Ω → ℂ) (w : Ω × Bits n) : ℂ :=
  ∑ z, sign (dot w.2 z)*(a z * f z w.1)

theorem scalar_mix (a : Bits n → ℂ) (f : Bits n → Ω → ℂ) :
    ∑ w, Complex.normSq (mix a f w) =
      (Fintype.card (Bits n):ℝ) * ∑ z, Complex.normSq (a z) * ∑ i, Complex.normSq (f z i) := by
  rw [Fintype.sum_prod_type]
  have h (i : Ω) : ∑ b, Complex.normSq (mix a f (i,b)) =
      (Fintype.card (Bits n):ℝ)*∑ z, Complex.normSq (a z*f z i) :=
    twirl_entry (fun z => a z*f z i)
  simp_rw [h,Complex.normSq_mul]
  rw [← mul_sum,sum_comm]
  simp_rw [mul_sum]

def mixVec (a : Bits n → ℂ) (f : Bits n → Ω → V → ℂ) (w : Ω × Bits n) (x : V) :=
  mix a (fun z i => f z i x) w

theorem vector_mix (a : Bits n → ℂ) (f : Bits n → Ω → V → ℂ) :
    ∑ w, sqNorm (mixVec a f w) =
      (Fintype.card (Bits n):ℝ) * ∑ z, Complex.normSq (a z) * ∑ i, sqNorm (f z i) := by
  unfold sqNorm mixVec
  rw [sum_comm]
  simp_rw [scalar_mix]
  rw [← mul_sum,sum_comm]
  congr 1
  apply sum_congr rfl
  intro z _
  rw [← mul_sum,sum_comm]

end Projector
