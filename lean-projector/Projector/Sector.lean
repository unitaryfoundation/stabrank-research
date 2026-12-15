import Projector.Bell
noncomputable section
namespace Projector
open Finset Matrix
open scoped Matrix
variable {r k : ℕ}
abbrev Code (r k : ℕ) := Bits r →ₗ[Bit] Bits k

def dualCode (G : Code r k) (v : Bits k) : Bits r :=
  fun i => dot (G ((Pi.basisFun Bit (Fin r)) i)) v

lemma dual_dot (G : Code r k) (v : Bits k) (d : Bits r) :
    dot (G d) v = dot d (dualCode G v) := by
  let L : Bits k →ₗ[Bit] Bit :=
    { toFun := fun x => dot x v
      map_add' := fun x y => dot_add x y v
      map_smul' := by
        intro c x
        simp [dot, mul_assoc, mul_sum] }
  have he := congrArg (L.comp G) ((Pi.basisFun Bit (Fin r)).sum_repr d)
  simp only [map_sum, map_smul, Pi.basisFun_repr, LinearMap.comp_apply, smul_eq_mul] at he
  exact he.symm

def sector (G : Code r k) (a : Pair k) := dualCode G (a.1*a.2)
def keep (G : Code r k) (s : Bits r) (a : Pair k) : ℂ :=
  if sector G a = s then 1 else 0
def columns (G : Code r k) (s : Bits r) :=
  bell k * Matrix.diagonal (keep G s)

lemma projection_sum (G : Code r k) (s : Bits r) (a : Pair k) :
    (∑ d : Bits r, sign (dot d s) * sign (dot (G d) (a.1*a.2))) =
      (2:ℂ)^r * keep G s a := by
  simp_rw [dual_dot]
  rw [ortho]
  simp [keep, sector, Bits, Bit, ZMod.card, eq_comm]

lemma keep_idem (G : Code r k) (s : Bits r) :
    Matrix.diagonal (keep G s) * Matrix.diagonal (keep G s) =
      Matrix.diagonal (keep G s) := by
  rw [diagonal_mul_diagonal]
  congr 1
  funext a
  unfold keep
  split <;> simp

lemma columns_gram (G : Code r k) (s : Bits r) :
    (columns G s)ᵀ * columns G s = Matrix.diagonal (keep G s) := by
  unfold columns
  rw [transpose_mul, diagonal_transpose, Matrix.mul_assoc,
    ← Matrix.mul_assoc (bell k)ᵀ, bell_orthogonal, Matrix.one_mul, keep_idem]

lemma all_swaps (G : Code r k) (s : Bits r) :
    (∑ d : Bits r, sign (dot d s) • swapM (G d)) =
      (2:ℂ)^r • (columns G s * (columns G s)ᵀ) := by
  have hi : bell k * (bell k)ᵀ = 1 := mul_eq_one_comm.mp (bell_orthogonal k)
  have he : (∑ d : Bits r, sign (dot d s) • swapM (G d)) * bell k =
      (2:ℂ)^r • columns G s := by
    ext p a
    rw [Finset.sum_mul, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul]
    simp only [smul_mul_assoc, Matrix.smul_apply, smul_eq_mul, swap_diagonal]
    unfold columns
    rw [mul_diagonal]
    calc
      _ = (∑ d : Bits r, sign (dot d s) * sign (dot (G d) (a.1*a.2))) * bell k p a := by
        rw [Finset.sum_mul]; apply sum_congr rfl; intros; ring
      _ = _ := by rw [projection_sum]; ring
  have hm := congrArg (fun X => X * (bell k)ᵀ) he
  simp only [Matrix.mul_assoc, hi, Matrix.mul_one, smul_mul_assoc] at hm
  rw [hm]
  unfold columns
  rw [transpose_mul, diagonal_transpose, Matrix.mul_assoc, Matrix.mul_assoc,
    ← Matrix.mul_assoc (Matrix.diagonal _), keep_idem]

theorem sector_identity (G : Code r k) (s : Bits r) :
    (1 : Matrix (Pair k) (Pair k) ℂ) =
      (2:ℂ)^r • (columns G s * (columns G s)ᵀ) -
        ∑ d ∈ univ.erase (0 : Bits r), sign (dot d s) • swapM (G d) := by
  have h0 : swapM (0 : Bits k) = 1 := by
    ext p t
    simp [swapM, swap, Matrix.one_apply]
  rw [eq_sub_iff_add_eq, ← all_swaps, ← add_sum_erase univ _ (mem_univ (0 : Bits r))]
  simp [h0, sign, dot]

theorem small_sector (G : Code r k) :
    ∃ s : Bits r, (univ.filter (fun a => sector G a = s)).card * 2^r ≤ 2^(2*k) := by
  have ht := sum_fiberwise univ (sector G) (fun _ => (1:ℕ))
  simp only [sum_const, smul_eq_mul, mul_one, card_univ] at ht
  by_contra! h
  have hl := sum_lt_sum_of_nonempty (s := univ) (f := fun _ : Bits r => 2^(2*k))
    (g := fun s => (univ.filter (fun a => sector G a = s)).card * 2^r)
    univ_nonempty (fun s _ => h s)
  rw [← Finset.sum_mul, ht, sum_const, card_univ, smul_eq_mul] at hl
  simp only [Pair, Bits, Bit, Fintype.card_prod, Fintype.card_pi_const, ZMod.card,
    two_mul, pow_add] at hl
  rw [mul_comm (2^r)] at hl
  exact lt_irrefl _ hl

end Projector
