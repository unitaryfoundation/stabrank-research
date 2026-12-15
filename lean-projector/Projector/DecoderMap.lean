import Projector.Prepare
noncomputable section
namespace Projector
open Finset Matrix
variable {k r l J : ℕ}

def Lentry (h : Hash k l) (S : Finset (Pair k)) (active : Pair k → Bool)
    (b : Bits l) (y : Pair k) : ℂ :=
  if y ∈ S ∧ active y = true ∧ h y = b then 1 else 0

def part (h : Hash k l) (S : Finset (Pair k)) (active : Pair k → Bool) :
    (Pair k → ℂ) →ₗ[ℂ] Mat (Pair k) where
  toFun v := Matrix.of fun x y => ∑ a, bell k x a * Lentry h S active (h a) y * v a
  map_add' := by intros; ext; simp [mul_add,sum_add_distrib]
  map_smul' := by
    intro c v; ext
    simp only [of_apply, Pi.smul_apply, Matrix.smul_apply, smul_eq_mul, RingHom.id_apply, mul_sum]
    apply sum_congr rfl
    intros
    ring

lemma part_entry (h : Hash k l) (S : Finset (Pair k)) (active : Pair k → Bool)
    (v : Pair k → ℂ) (x y : Pair k) :
    part h S active v x y = ∑ b, hashState h v (x,b) * Lentry h S active b y := by
  simp only [part, LinearMap.coe_mk, AddHom.coe_mk, of_apply,hashState,Finset.sum_mul]
  rw [sum_comm (f := fun b a => bell k x a * (if h a = b then (1:ℂ) else 0) *
    v a * Lentry h S active b y)]
  apply sum_congr rfl
  intro a _
  rw [sum_eq_single_of_mem (h a) (mem_univ _)]
  · simp; ring
  intro b _ hn
  simp [hn.symm]

lemma part_fault (h : Hash k l) (S : Finset (Pair k)) (active : Pair k → Bool)
    (G : Code r k) (t : Bits r) (phase : Pair k → Bit) :
    part h S active (fun a => sign (phase a)*keep G t a) =
      bell k * decode S (labels G t) h active phase := by
  ext x y
  rw [Matrix.mul_apply]
  apply sum_congr rfl
  intro a _
  simp only [decode, of_apply, labels, mem_filter, mem_univ, true_and,keep,Lentry]
  split_ifs <;> first | ring1 | grind

def reassemble (h : Fin J → Hash k l) (S : Finset (Pair k)) (pick : Pair k → Fin J) :=
  ∑ j : Fin J, part (h j) S (fun a => decide (pick a = j))

lemma reassemble_ideal (h : Fin J → Hash k l) (G : Code r k) (s : Bits r)
    (pick : Pair k → Fin J)
    (iso : ∀ a ∈ labels G s, ∀ b ∈ labels G s, h (pick a) a = h (pick a) b → a=b) :
    reassemble h (labels G s) pick (keep G s) = columns G s := by
  ext x y
  rw [columns,mul_diagonal]
  simp only [reassemble,LinearMap.sum_apply,Matrix.sum_apply]
  by_cases hy : y ∈ labels G s
  · rw [sum_eq_single_of_mem (pick y) (mem_univ _)]
    · change ∑ a, bell k x a * Lentry (h (pick y)) (labels G s)
          (fun b => decide (pick b = pick y)) (h (pick y) a) y * keep G s a = _
      rw [sum_eq_single_of_mem y (mem_univ _)]
      · simp [Lentry,hy]
      intro a _ hn
      by_cases ha : a ∈ labels G s
      · have hne : h (pick y) y ≠ h (pick y) a := fun e => hn (iso _ hy _ ha e).symm
        simp [Lentry,hne]
      · simp [labels] at ha
        simp [keep,ha]
    intro j _ hj
    simp [part,Lentry,hj.symm]
  · have hn : sector G y ≠ s := by simpa [labels] using hy
    simp [part,Lentry,hy,keep,hn]

lemma prepared_sum {R : ℕ} (h : Fin (2*k+1) → Hash k (2*k-r+1))
    (S : Finset (Pair k)) (pick : Pair k → Fin (2*k+1)) {v : Pair k → ℂ} (hv : Span v R) :
    Prepared k r R (reassemble h S pick v) := by
  choose u hu he using fun j => hash_span (h j) hv
  let L := fun j => Lentry (h j) S (fun a => decide (pick a = j))
  let e : Fin ((2*k+1)*R) ≃ Fin (2*k+1) × Fin R := finProdFinEquiv.symm
  refine ⟨fun i => u (e i).1 (e i).2,fun i => L (e i).1,fun i => hu _ _,?_⟩
  intro x y
  rw [Equiv.sum_comp e (fun ji => ∑ b, u ji.1 ji.2 (x,b) * L ji.1 b y),
    Fintype.sum_prod_type]
  simp only [reassemble, LinearMap.sum_apply, Matrix.sum_apply]
  apply sum_congr rfl
  intro j _
  rw [part_entry, ← he j, sum_comm (f := fun i b => u j i (x,b) * L j b y)]
  simp only [Finset.sum_apply, Finset.sum_mul,L]

end Projector
