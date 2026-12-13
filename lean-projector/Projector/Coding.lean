import Projector.Sector
import Projector.Bounds
noncomputable section
namespace Projector
open Finset
variable {r k : ℕ}

lemma uniform_sum {A B R : Type} [AddCommGroup A] [AddCommGroup B]
    [Fintype A] [Fintype B] [CommSemiring R] (f : A →+ B)
    (hf : Function.Surjective f) (w : B → R) :
    (Fintype.card B : R) * ∑ a, w (f a) = (Fintype.card A : R) * ∑ b, w b := by
  have shift : ∀ b, ∑ a, w (f a + b) = ∑ a, w (f a) := by
    intro b
    obtain ⟨a,rfl⟩ := hf b
    simp_rw [← map_add]
    exact Equiv.sum_comp (Equiv.addRight a) (fun x => w (f x))
  calc
    _ = ∑ b : B, ∑ a, w (f a+b) := by simp [shift]
    _ = _ := by
      rw [sum_comm]
      have h : ∀ a, ∑ b, w (f a+b) = ∑ b, w b :=
        fun a => Equiv.sum_comp (Equiv.addLeft (f a)) w
      simp [h]

def evalCode (k : ℕ) (d : Bits r) : Code r k →+ Bits k where
  toFun G := G d
  map_zero' := rfl
  map_add' _ _ := rfl

theorem uniform_bits {d : Bits r} (hd : d ≠ 0) : Function.Surjective (evalCode k d) := by
  intro x
  obtain ⟨i,hi⟩ := Function.ne_iff.mp hd
  have h1 := (by decide : ∀ b : Bit, b ≠ 0 → b = 1) (d i) hi
  let L : Bits r →ₗ[Bit] Bit := LinearMap.proj i
  refine ⟨L.smulRight x, ?_⟩
  change d i • x = x
  rw [h1, one_smul]

def wt (x : Bits k) := (univ.filter (fun i => x i ≠ 0)).card
def weight (x : Bits k) := q ^ wt x

lemma weight_sum (k : ℕ) : ∑ x : Bits k, weight x = (1+q)^k := by
  let g (i : Fin k) (b : Bit) := if b ≠ 0 then q else (1:ℝ)
  have he : ∀ x : Bits k, weight x = ∏ i, g i (x i) := by
    intro x
    unfold weight wt g
    rw [← Finset.prod_filter, prod_const]
  have hbit : (univ : Finset Bit) = {0, 1} := by decide
  have hg : ∀ i, ∑ b, g i b = 1+q := by intro i; rw [hbit]; simp [g]
  simp_rw [he]
  rw [← Fintype.prod_sum (κ := fun _ => Bit) g]
  simp [hg]

def mass (G : Code r k) := ∑ d ∈ univ.erase (0 : Bits r), weight (G d)

theorem random_code (r k : ℕ) :
    ∃ G : Code r k, mass G ≤ (2:ℝ)^r*((1+q)/2)^k := by
  classical
  letI : Fintype (Code r k) := Fintype.ofInjective
    (fun G : Code r k => (G : Bits r → Bits k)) DFunLike.coe_injective
  let M := (Fintype.card (Code r k) : ℝ)
  have hu : ∀ d ∈ univ.erase (0 : Bits r),
      (∑ G : Code r k, weight (G d)) = M * ((1+q)/2)^k := by
    intro d hd
    have hh := uniform_sum (evalCode k d) (uniform_bits (mem_erase.mp hd).1) weight
    rw [weight_sum] at hh
    have hn : (Fintype.card (Bits k):ℝ) = 2^k := by simp [Bits, Bit, ZMod.card]
    rw [hn] at hh
    rw [div_pow, ← mul_div_assoc, eq_div_iff (by positivity)]
    rw [mul_comm]
    exact hh
  have hm : 0 ≤ M := by unfold M; positivity
  have hq : 0 ≤ q := by linarith [q_bounds]
  have hbound : ∑ G : Code r k, mass G ≤ ∑ _G : Code r k, (2:ℝ)^r*((1+q)/2)^k := by
    unfold mass
    rw [sum_comm]
    calc
      _ = ∑ _ ∈ univ.erase (0 : Bits r), M*((1+q)/2)^k := sum_congr rfl hu
      _ ≤ ∑ _ : Bits r, M*((1+q)/2)^k :=
        sum_le_sum_of_subset_of_nonneg (erase_subset _ _) (by intros; positivity)
      _ = _ := by
        simp only [sum_const, card_univ, nsmul_eq_mul]
        have hn : (Fintype.card (Bits r):ℝ) = 2^r := by simp [Bits, Bit, ZMod.card]
        rw [hn]
        unfold M
        ring
  obtain ⟨G, _, hG⟩ := exists_le_of_sum_le univ_nonempty hbound
  exact ⟨G,hG⟩

theorem good_code (r k : ℕ) (hk : 0 < k) (hr : (r:ℝ) ≤ 0.2035*k) :
    ∃ G : Code r k, Function.Injective G ∧ mass G ≤ (2:ℝ)^r*((1+q)/2)^k ∧ mass G < 1 := by
  obtain ⟨G,hG⟩ := random_code r k
  have hq : 0 < q := by linarith [q_bounds]
  have h0 : 0 < (1+q)/2 := by positivity
  have hh : mass G < 1 := by
    refine hG.trans_lt ?_
    have hp : 0 < (2:ℝ)^r*((1+q)/2)^k := by positivity
    by_contra! h
    have hl := lg_mono zero_lt_one h
    rw [lg_mul (by positivity) (by positivity), lg_pow] at hl
    have he : lg (((1+q)/2)^k) = k*lg ((1+q)/2) := by
      unfold lg; rw [Real.log_pow, mul_div_assoc]
    have he' : lg 1 = 0 := by simp [lg]
    have hk' : (0:ℝ) < k := by exact_mod_cast hk
    linarith [mul_le_mul_of_nonneg_left code_log hk'.le]
  refine ⟨G, (injective_iff_map_eq_zero G).mpr ?_, hG, hh⟩
  intro d hd
  by_contra hn
  have hle : weight (G d) ≤ mass G := single_le_sum
    (f := fun i => weight (G i)) (by intros; unfold weight; positivity)
    (mem_erase.mpr ⟨hn,mem_univ _⟩)
  rw [hd] at hle
  have ho : weight (0 : Bits k) = 1 := by simp [weight, wt]
  linarith

end Projector
