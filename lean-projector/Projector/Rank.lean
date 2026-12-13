import Projector.Bell
import Projector.Bounds
noncomputable section
namespace Projector
open Finset
open scoped Classical ComplexConjugate

/-- Homogeneous Z/4 quadratic phases, with polar form twice a binary
bilinear form. Constants are absorbed in the complex scalar. -/
def Quadratic {V : Type} [AddCommGroup V] [Module Bit V] (f : V → ZMod 4) : Prop :=
  ∃ b : V →ₗ[Bit] V →ₗ[Bit] Bit, ∀ x y,
    f (x+y) = f x + f y + if b x y = 0 then 0 else 2

/-- Affine-support description, allowing zero and arbitrary rescalings. -/
def Ray {V : Type} [AddCommGroup V] [Module Bit V] (v : V → ℂ) : Prop :=
  ∃ (L : Submodule Bit V) (x : V) (c : ℂ) (f : V → ZMod 4), Quadratic f ∧
    ∀ y, v y = if y-x ∈ L then c * Complex.I ^ (f y).val else 0

def sqNorm {V : Type} [Fintype V] (v : V → ℂ) := ∑ x, Complex.normSq (v x)

variable {V : Type} [AddCommGroup V] [Module Bit V] [Fintype V]

def Budget (v : V → ℂ) (e : ℝ) (R : ℕ) : Prop :=
  ∃ u : Fin R → V → ℂ, (∀ i, Ray (u i)) ∧ sqNorm ((∑ i, u i)-v) ≤ e^2

omit [Fintype V] in
lemma delta_ray (x : V) (c : ℂ) : Ray (fun y => if y = x then c else 0) := by
  refine ⟨⊥,x,c,fun _ => 0,⟨0,by simp⟩,?_⟩
  intro y
  simp [sub_eq_zero]

theorem basis_budget (v : V → ℂ) (e : ℝ) : Budget v e (Fintype.card V) := by
  let d := fun x y : V => if y = x then v x else (0:ℂ)
  refine ⟨fun i => d ((Fintype.equivFin V).symm i),fun _ => delta_ray _ _,?_⟩
  have he : ∑ x, d x = v := by
    funext y
    simp [Finset.sum_apply, d]
  rw [Equiv.sum_comp, he, sub_self]
  simpa [sqNorm] using sq_nonneg e

def chi (v : V → ℂ) (e : ℝ) :=
  Nat.find (show ∃ r, Budget v e r from ⟨_,basis_budget v e⟩)

theorem attain (v : V → ℂ) (e : ℝ) : Budget v e (chi v e) := Nat.find_spec _
theorem chi_le {v : V → ℂ} {e : ℝ} {r : ℕ} (h : Budget v e r) : chi v e ≤ r :=
  Nat.find_min' _ h
theorem dim_bound (v : V → ℂ) (e : ℝ) : chi v e ≤ Fintype.card V :=
  chi_le (basis_budget v e)

def fidelity (v w : V → ℂ) : ℝ :=
  Complex.normSq (∑ x, v x * conj (w x)) / sqNorm w

omit [AddCommGroup V] [Module Bit V] in
lemma fidelity_lower (v w : V → ℂ) (hv : sqNorm v = 1) {δ : ℝ}
    (hd : δ^2 < 1) (he : sqNorm (w-v) ≤ δ^2) :
    w ≠ 0 ∧ 1-δ^2 ≤ fidelity v w := by
  have hw : w ≠ 0 := by
    intro hz
    rw [hz, zero_sub] at he
    have hh : sqNorm (-v) = sqNorm v := by simp [sqNorm]
    linarith
  have hn : 0 < sqNorm w := by
    obtain ⟨x,hx⟩ := Function.ne_iff.mp hw
    exact (Complex.normSq_pos.mpr hx).trans_le
      (single_le_sum (f := fun x => Complex.normSq (w x))
        (fun i _ => Complex.normSq_nonneg _) (mem_univ x))
  let z := ∑ x, v x * conj (w x)
  have heq : sqNorm (w-v) = sqNorm w + sqNorm v - 2*z.re := by
    simp only [sqNorm, Pi.sub_apply, Complex.normSq_sub, sum_sub_distrib,
      sum_add_distrib, ← mul_sum, z, Complex.re_sum, Complex.mul_re, Complex.conj_re,
      Complex.conj_im]
    simp [mul_comm]
  refine ⟨hw, (le_div_iff₀ hn).mpr ?_⟩
  change _ ≤ Complex.normSq z
  rw [Complex.normSq_apply]
  nlinarith [sq_nonneg (sqNorm w - z.re), sq_nonneg z.im,
    mul_le_mul_of_nonneg_right he hn.le, congrArg (fun x => x*sqNorm w) heq]

abbrev Triple (k : ℕ) := Pair k × Bits k
def T (m : ℕ) (x : Bits m) : ℂ :=
  ∏ i, (Complex.exp (Real.pi*Complex.I/4) ^ (x i).val / (Real.sqrt 2 : ℂ))
def CCZ (k : ℕ) (p : Triple k) : ℂ :=
  normBell (3*k) * sign (dot p.2 (p.1.1*p.1.2))

lemma log_dimension (v : V → ℂ) (e : ℝ) {d : ℕ} (h : Fintype.card V = 2^d) :
    lg (chi v e) ≤ d := by
  by_cases hz : chi v e = 0
  · simp [hz,lg]
  have hp : (0:ℝ) < chi v e := by exact_mod_cast Nat.pos_of_ne_zero hz
  have hu : (chi v e:ℝ) ≤ 2^d := by exact_mod_cast (dim_bound v e).trans_eq h
  exact (lg_mono hp hu).trans_eq (lg_pow d)

end Projector
