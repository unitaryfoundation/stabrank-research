import Projector.Matching
noncomputable section
namespace Projector.Current
open Finset
variable {k r R : ℕ}
abbrev Faults (k : ℕ) := Bits (3*(k+k))
def catB (a b : Bits k) := Fin.append a b
def pairMap (π : Shuffle k) (G : Code r k) :
    (Pair k × Bits r) × Bits k →ₗ[Bit] Triple (k+k) where
  toFun p :=
    ((catB p.1.1.1 (shift π.symm p.1.1.1),catB p.1.1.2 (shift π.symm p.1.1.2)),
      catB (G p.1.2+p.2) (shift π.symm p.2))
  map_add' a b := by
    ext i <;> refine Fin.addCases ?_ ?_ i <;> intro j <;>
      simp [Fin.append_right, -Fin.natAdd_eq_addNat, catB,shift,add_assoc,add_left_comm,add_comm]
  map_smul' c a := by
    ext i <;> refine Fin.addCases ?_ ?_ i <;> intro j <;>
      simp [Fin.append_right, -Fin.natAdd_eq_addNat, catB,shift,mul_add]

def pad (j : Bool) : Code k (3*(k+k)) where
  toFun z := index3 (k+k) (0,if j then catB 0 z else catB z 0)
  map_add' a b := by
    rw [← map_add]
    congr 1
    ext i <;> refine Fin.addCases ?_ ?_ i <;> intro x <;> cases j <;> simp [Fin.append_right, -Fin.natAdd_eq_addNat, catB]
  map_smul' c a := by
    rw [RingHom.id_apply,← map_smul]
    congr 1
    ext i <;> refine Fin.addCases ?_ ?_ i <;> intro x <;> cases j <;> simp [Fin.append_right, -Fin.natAdd_eq_addNat, catB]

def fstErr (e : Faults k) := dualCode (pad false : Code k _) e
def sndErr (e : Faults k) := dualCode (pad true : Code k _) e
def ph (π : Shuffle k) (G : Code r k) (e : Faults k) (a : Pair k) :=
  dot (index3 _ (pairMap π G ((a,0),0))) e

lemma pairing_dot (π : Shuffle k) (G : Code r k) (a : Pair k) (d : Bits r) (z : Bits k)
    (e : Faults k) :
    dot (index3 _ (pairMap π G ((a,d),z))) e =
      ph π G e a + (dot (G d) (fstErr e) + dot z (fstErr e)) + dot z (shift π (sndErr e)) := by
  have he : index3 _ (pairMap π G ((a,d),z)) =
      index3 _ (pairMap π G ((a,0),0)) + pad false (G d+z) + pad true (shift π.symm z) := by
    simp only [pad,LinearMap.coe_mk,AddHom.coe_mk,← map_add]
    congr 1
    ext i <;> refine Fin.addCases ?_ ?_ i <;> intro x <;> simp [Fin.append_right, -Fin.natAdd_eq_addNat, pairMap,catB,shift]
  rw [he,dot_add,dot_add,dual_dot,dual_dot,dot_add]
  have hs : dot (shift π.symm z) (sndErr e) = dot z (shift π (sndErr e)) := by
    unfold dot
    apply Fintype.sum_equiv π.symm
    intro i
    simp [shift]
  rw [← hs]
  rfl

lemma product_sign (π : Shuffle k) (G : Code r k) (a : Pair k) (d : Bits r) (z : Bits k) :
    cubic (pairMap π G ((a,d),z)) = dot (G d) (a.1*a.2) := by
  have he : dot (shift π.symm z) ((shift π.symm a.1)*(shift π.symm a.2)) =
      dot z (a.1*a.2) := by
    exact Equiv.sum_comp π.symm (fun i => z i*(a.1 i*a.2 i))
  have h : cubic (pairMap π G ((a,d),z)) = dot (G d+z) (a.1*a.2) +
      dot (shift π.symm z) ((shift π.symm a.1)*(shift π.symm a.2)) := by
    unfold cubic dot
    rw [Fin.sum_univ_add]
    simp [Fin.append_right, -Fin.natAdd_eq_addNat, pairMap,catB]
  rw [h,he,dot_add,add_assoc,bit_add,add_zero]

def divisor2 (k r : ℕ) := (Fintype.card (Bits k):ℂ) * (2:ℂ)^r * normBell (3*(k+k))
def paired (π : Shuffle k) (G : Code r k) (s : Bits r) (v : Triple (k+k) → ℂ) (a : Pair k) :=
  (divisor2 k r)⁻¹ * ∑ d, sign (dot d s) * ∑ z, v (pairMap π G ((a,d),z))

lemma paired_span (π : Shuffle k) (G : Code r k) (s : Bits r) {v : Triple (k+k) → ℂ}
    (hv : Span v R) : Span (paired π G s v) R := by
  let B := LinearMap.snd Bit (Pair k) (Bits r)
  have he : Ray (fun p : Pair k × Bits r => sign (dot p.2 s)) := by
    simpa using ray_dot B (0 : Pair k × Bits r →ₗ[Bit] Bits r) 0 s
  have hh := hv.pull (pairMap π G) 0
  simp only [add_zero] at hh
  exact ((hh.sum_bits.phase he).sum_bits).scale _

def outWord (π : Shuffle k) (G : Code r k) (s : Bits r) (e : Faults k) (a : Pair k) :=
  if shift π (sndErr e) = fstErr e then
    sign (ph π G e a) * keep G (s+dualCode G (fstErr e)) a else 0

lemma paired_fault (π : Shuffle k) (G : Code r k) (s : Bits r) (e : Faults k) (a : Pair k) :
    paired π G s (fault e) a = outWord π G s e a := by
  have hn : divisor2 k r ≠ 0 := by
    unfold divisor2 normBell
    exact mul_ne_zero (mul_ne_zero (Nat.cast_ne_zero.mpr Fintype.card_pos.ne') (by norm_num))
      (inv_ne_zero (Complex.ofReal_ne_zero.mpr (by positivity)))
  let u := s + dualCode G (fstErr e)
  let c := sign (ph π G e a) * normBell (3*(k+k))
  let m := ∑ z, sign (dot z (shift π (sndErr e))) * sign (dot z (fstErr e))
  have hh (d : Bits r) : sign (dot d s) * (∑ z, fault e (pairMap π G ((a,d),z))) =
      (sign (dot d u) * sign (dot (G d) (a.1*a.2))) * c * m := by
    have hu : dot d u = dot d s + dot (G d) (fstErr e) := by
      unfold u
      rw [dual_dot, dot_comm, dot_add, dot_comm s, dot_comm (dualCode _ _)]
    unfold m c
    rw [mul_sum,mul_sum]
    apply sum_congr rfl
    intro z _
    rw [fault, pairing_dot, hu]
    change _ * (_ * (normBell _ * sign (cubic _))) = _
    rw [product_sign]
    simp only [sign_add]
    ring
  unfold paired
  simp_rw [hh]
  rw [← sum_mul,← sum_mul,projection_sum]
  unfold m outWord
  rw [ortho]
  split
  · apply (mul_right_injective₀ hn)
    dsimp only
    rw [mul_inv_cancel_left₀ hn]
    unfold divisor2 c u
    ring
  · ring

lemma paired_ideal (π : Shuffle k) (G : Code r k) (s : Bits r) (a : Pair k) :
    paired π G s (CCZ (k+k)) a = keep G s a := by
  have hh := paired_fault π G s 0 a
  have hz : fault (0 : Faults k) = CCZ (k+k) := by ext; simp [fault,dot,sign]
  have hd {l n : ℕ} (A : Code l n) : dualCode A 0 = 0 := by ext; simp [dualCode,dot]
  rw [hz] at hh
  simpa [outWord,fstErr,sndErr,hd,ph,dot,sign,shift,Function.comp_def,show (fun _ : Fin k => (0:Bit)) = 0 from rfl] using hh

lemma paired_twirl (π : Shuffle k) (G : Code r k) (s : Bits r)
    (v : Triple (k+k) → ℂ) (u : Faults k) (a : Pair k) :
    paired π G s (twirlInput v ((index3 _).symm u)) a = keep G s a +
      ∑ e, sign (dot u e) * (coeffs (v-CCZ _) e * outWord π G s e a) := by
  rw [← paired_ideal π G]
  simp_rw [← paired_fault]
  unfold paired
  simp_rw [twirl_expansion,LinearEquiv.apply_symm_apply,sum_add_distrib,mul_add,sum_add_distrib]
  rw [mul_add]
  congr 1
  simp_rw [mul_sum]
  conv_rhs => rw [sum_comm]
  apply sum_congr rfl
  intro d _
  rw [sum_comm]
  apply sum_congr rfl
  intro e _
  apply sum_congr rfl
  intros
  ring
end Projector.Current
