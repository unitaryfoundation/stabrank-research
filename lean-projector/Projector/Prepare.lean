import Projector.Walsh
noncomputable section
namespace Projector
open Finset Matrix
variable {k r l R : ℕ}

def divisor (k r : ℕ) := (2:ℂ)^r*normBell (3*k)
def project (G : Code r k) (s : Bits r) (v : Triple k → ℂ) (a : Pair k) :=
  (divisor k r)⁻¹ * ∑ d, sign (dot d s) * v (a,G d)
def hashState (h : Hash k l) (v : Pair k → ℂ) (p : Pair k × Bits l) :=
  ∑ a, bell k p.1 a * (if h a = p.2 then 1 else 0) * v a

lemma project_span (G : Code r k) (s : Bits r) {v : Triple k → ℂ} (hv : Span v R) :
    Span (project G s v) R := by
  let A := LinearMap.fst Bit (Pair k) (Bits r)
  let B := LinearMap.snd Bit (Pair k) (Bits r)
  have he : Ray (fun p : Pair k × Bits r => sign (dot p.2 s)) := by
    simpa using ray_dot B (0 : Pair k × Bits r →ₗ[Bit] Bits r) 0 s
  have hh := hv.pull (A.prod (G.comp B)) 0
  simp only [add_zero] at hh
  exact ((hh.phase he).sum_bits).scale _

lemma bell_ray (k : ℕ) : Ray (fun p : Pair k × Pair k => bell k p.1 p.2) := by
  let A := LinearMap.fst Bit (Pair k) (Pair k)
  let B := LinearMap.snd Bit (Pair k) (Pair k)
  let X := LinearMap.fst Bit (Bits k) (Bits k)
  let Y := LinearMap.snd Bit (Bits k) (Bits k)
  have hp := ray_dot (X.comp A) (Y.comp B) 0 0
  have hz := ray_linear (delta_ray (0:Bits k) 1) (Y.comp A - (X.comp A + X.comp B))
  have hh := ray_scale (ray_product hz hp) (normBell k)
  convert hh using 1
  funext p
  simp [bell,A,B,X,Y,sub_eq_zero,ite_mul,mul_ite]

lemma hash_span (h : Hash k l) {v : Pair k → ℂ} (hv : Span v R) :
    Span (hashState h v) R := by
  let A := LinearMap.fst Bit (Pair k × Bits l) (Pair k)
  let B := LinearMap.snd Bit (Pair k × Bits l) (Pair k)
  let X := (LinearMap.fst Bit (Pair k) (Bits l)).comp A
  let C := (LinearMap.snd Bit (Pair k) (Bits l)).comp A
  have hh := hv.pull B 0
  simp only [add_zero] at hh
  have hh' := ray_linear (bell_ray k) (X.prod B)
  have hz := ray_linear (delta_ray (0:Bits l) 1) (h.comp B - C)
  have hx := hh.phase (ray_product hh' hz)
  have hy : Span (fun p : (Pair k × Bits l) × Pair k =>
      bell k p.1.1 p.2 * (if h p.2 = p.1.2 then 1 else 0) * v p.2) R := by
    simpa [A,B,X,C,sub_eq_zero] using hx
  let D := LinearMap.fst Bit ((Pair k × Bits l) × Bits k) (Bits k)
  let E := LinearMap.snd Bit ((Pair k × Bits l) × Bits k) (Bits k)
  let Z := (LinearMap.fst Bit (Pair k × Bits l) (Bits k)).comp D
  let W := (LinearMap.snd Bit (Pair k × Bits l) (Bits k)).comp D
  have hsum := hy.pull (Z.prod (W.prod E)) 0
  simp only [add_zero] at hsum
  have hf := hsum.sum_bits.sum_bits
  unfold hashState
  simp_rw [Fintype.sum_prod_type (α₁ := Bits k) (α₂ := Bits k)]
  exact hf

def shiftCode (G : Code r k) : Code r (3*k) :=
  (index3 k).toLinearMap.comp ((LinearMap.inr Bit (Pair k) (Bits k)).comp G)
def syndrome (G : Code r k) (s : Bits r) (e : Bits (3*k)) := s + dualCode (shiftCode G) e
def phase3 (e : Bits (3*k)) (a : Pair k) := dot (index3 k (a,0)) e

lemma projected_ideal (G : Code r k) (s : Bits r) (a : Pair k) :
    project G s (CCZ k) a = keep G s a := by
  have hn : divisor k r ≠ 0 := by
    unfold divisor normBell
    exact mul_ne_zero (by norm_num) (inv_ne_zero (Complex.ofReal_ne_zero.mpr (by positivity)))
  have he : ∑ d, sign (dot d s) * CCZ k (a,G d) = divisor k r * keep G s a := by
    unfold divisor
    rw [mul_right_comm, ← projection_sum, sum_mul]
    apply sum_congr rfl
    intro d _
    unfold CCZ
    ring
  rw [project, he, inv_mul_cancel_left₀ hn]

lemma projected_fault (G : Code r k) (s : Bits r) (e : Bits (3*k)) (a : Pair k) :
    project G s (fault e) a = sign (phase3 e a)*keep G (syndrome G s e) a := by
  rw [← projected_ideal]
  unfold project
  rw [mul_left_comm]
  congr 1
  rw [mul_sum]
  apply sum_congr rfl
  intro d _
  have hx : index3 k (a,G d) = index3 k (a,0) + shiftCode G d := by
    change _ = _ + index3 k (0,G d)
    rw [← map_add]; simp
  have he : dot d (syndrome G s e) = dot d s + dot d (dualCode (shiftCode G) e) := by
    rw [syndrome, dot_comm, dot_add, dot_comm s, dot_comm (dualCode _ _)]
  rw [fault, hx,dot_add,dual_dot,he,sign_add,sign_add,phase3]
  ring

lemma project_twirl (G : Code r k) (s : Bits r) (v : Triple k → ℂ) (u : Triple k) (a : Pair k) :
    project G s (twirlInput v u) a = keep G s a +
      ∑ e, (sign (dot (index3 k u) e) * coeffs (v-CCZ k) e) *
        (sign (phase3 e a)*keep G (syndrome G s e) a) := by
  rw [← projected_ideal]
  simp_rw [← projected_fault]
  unfold project
  simp_rw [twirl_expansion,mul_add,sum_add_distrib]
  rw [mul_add]
  congr 1
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro e _
  apply sum_congr rfl
  intros
  ring

end Projector
