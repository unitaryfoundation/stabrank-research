/-
Letters, letter counts, and the generalized Dicke basis of `Sym_m(ℂ^q)`
(item 1 of `thm:upper-d` of the paper, and Lemma `lem:parity`).

A vector on `m d` qubits is indexed by strings `x : Fin (m d) → ZMod 2`; the
`j`-th block `block x j : Fin d → ZMod 2` occupies the wires `j d, …, j d +
d - 1`, and the blocks are the letters of `x`. The letter count
`letterCount x y` is the number of blocks equal to `y`; the generalized
Dicke indicator `deltaMu μ` is the indicator of the strings with letter
count `μ`, and `blockPow d m ψ = ψ^{⊗ m}` expands as
`Σ_μ ψ^μ δ_μ` over the letter counts that occur (`blockPow_eq_sum`), whose
number is at most `binom(m + q - 1, q - 1)` (`card_letterCounts_le`, through
the multisets `Sym (Fin d → ZMod 2) m`).

`par v y = ⟨v, y⟩` read in `{0, 1}` is the parity of the letter `y` along
`v`; `sum_block_par` is `|π_v(x)| = Σ_y μ_y(x) ⟨v, y⟩`, and
`eq_of_par_sums` is the injectivity of `lem:parity`: two letter counts with
the same total and the same parity sums along every nonzero `v` are equal
(Walsh inversion, `sum_neg_one_pow_par`).

The rank side: `stabRankP_sum_le` (subadditivity over a finite sum) and
`stabRankP_blockPow_le`, the bound `χ(ψ^{⊗ m}) ≤ binom(m + q - 1, q - 1) B`
from a uniform bound `χ(δ_μ) ≤ B`.
-/
import Mathlib.Data.Sym.Card
import Dicke.TransferCount
import Dicke.W.Pairing
import Dicke.W.Slice

namespace StabRank

open Stabilizer

variable {d m : ℕ}

/-! ### Blocks and letter counts -/

theorem block_lt (j : Fin m) (i : Fin d) : j.val * d + i.val < m * d := by
  have h1 : j.val * d + i.val < (j.val + 1) * d := by
    rw [add_mul, one_mul]
    exact Nat.add_lt_add_left i.isLt _
  exact lt_of_lt_of_le h1 (Nat.mul_le_mul_right d j.isLt)

/-- The `j`-th block (letter) of a string on `m d` qubits. -/
def block (x : Fin (m * d) → ZMod 2) (j : Fin m) : Fin d → ZMod 2 :=
  fun i => x ⟨j.val * d + i.val, block_lt j i⟩

/-- The number of blocks of `x` equal to the letter `y`. -/
def letterCount (x : Fin (m * d) → ZMod 2) : (Fin d → ZMod 2) → ℕ :=
  fun y => (Finset.univ.filter fun j => block x j = y).card

theorem sum_letterCount (x : Fin (m * d) → ZMod 2) : ∑ y, letterCount x y = m := by
  unfold letterCount
  rw [← Finset.card_eq_sum_card_fiberwise (fun j _ => Finset.mem_univ (block x j))]
  simp

/-- A sum over the blocks is a weighted sum over the letters. -/
theorem sum_block_eq (x : Fin (m * d) → ZMod 2) (g : (Fin d → ZMod 2) → ℕ) :
    ∑ j, g (block x j) = ∑ y, letterCount x y * g y := by
  rw [Finset.sum_comp]
  simp only [smul_eq_mul]
  refine Finset.sum_subset (Finset.subset_univ _) fun y _ hy => ?_
  rw [Finset.mem_image] at hy
  push_neg at hy
  have : (Finset.univ.filter fun j => block x j = y) = ∅ :=
    Finset.filter_eq_empty_iff.mpr fun j _ => hy j (Finset.mem_univ j)
  simp [this]

/-- A product over the blocks is a product of powers over the letters. -/
theorem prod_block_eq (x : Fin (m * d) → ZMod 2) (g : (Fin d → ZMod 2) → ℂ) :
    ∏ j, g (block x j) = ∏ y, g y ^ letterCount x y := by
  rw [Finset.prod_comp]
  refine Finset.prod_subset (Finset.subset_univ _) fun y _ hy => ?_
  rw [Finset.mem_image] at hy
  push_neg at hy
  have : (Finset.univ.filter fun j => block x j = y) = ∅ :=
    Finset.filter_eq_empty_iff.mpr fun j _ => hy j (Finset.mem_univ j)
  simp [letterCount, this]

/-! ### Parities along a vector -/

/-- `⟨v, y⟩` read in `{0, 1}`. -/
def par (v y : Fin d → ZMod 2) : ℕ := (∑ i, v i * y i).val

theorem par_le_one (v y : Fin d → ZMod 2) : par v y ≤ 1 :=
  Nat.lt_succ_iff.mp (ZMod.val_lt _)

theorem par_zero_left (y : Fin d → ZMod 2) : par 0 y = 0 := by
  simp [par]

theorem par_comm (v y : Fin d → ZMod 2) : par v y = par y v := by
  unfold par
  congr 1
  exact Finset.sum_congr rfl fun i _ => mul_comm _ _

theorem neg_one_pow_par_add (v y y' : Fin d → ZMod 2) :
    ((-1 : ℂ) ^ par v (y + y')) = (-1) ^ par v y * (-1) ^ par v y' := by
  unfold par
  rw [← neg_one_pow_val_add]
  congr 2
  simp [mul_add, Finset.sum_add_distrib]

theorem par_single_left (i0 : Fin d) (z : Fin d → ZMod 2) :
    par (Pi.single i0 1) z = (z i0).val := by
  unfold par
  rw [Finset.sum_eq_single i0]
  · simp
  · intro i _ hi
    simp [Pi.single_apply, hi]
  · simp

/-- `|π_v(x)| = Σ_y μ_y(x) ⟨v, y⟩`. -/
theorem sum_block_par (x : Fin (m * d) → ZMod 2) (v : Fin d → ZMod 2) :
    ∑ j, par v (block x j) = ∑ y, letterCount x y * par v y :=
  sum_block_eq x (par v)

/-! ### Walsh inversion: the parity sums determine the letter count -/

/-- `Σ_v (-1)^⟨v, z⟩` is `2^d` at `z = 0` and `0` elsewhere. -/
theorem sum_neg_one_pow_par (z : Fin d → ZMod 2) :
    ∑ v : Fin d → ZMod 2, ((-1 : ℂ) ^ par v z) = if z = 0 then (2 : ℂ) ^ d else 0 := by
  by_cases hz : z = 0
  · subst hz
    simp [par, Finset.card_univ, ZMod.card]
  · rw [if_neg hz]
    obtain ⟨i0, hi0⟩ := Function.ne_iff.mp hz
    rw [Pi.zero_apply, zmod2_ne_zero_iff] at hi0
    set e : Fin d → ZMod 2 := Pi.single i0 1 with he
    have h := Fintype.sum_equiv (Equiv.addRight e) (fun v => ((-1 : ℂ) ^ par (v + e) z))
      (fun v => (-1 : ℂ) ^ par v z) (fun v => rfl)
    have h2 : ∀ v : Fin d → ZMod 2, ((-1 : ℂ) ^ par (v + e) z) = -((-1) ^ par v z) := by
      intro v
      rw [par_comm, neg_one_pow_par_add, par_comm, par_comm z e, par_single_left, hi0,
        zmod2_val_one, pow_one, mul_neg_one]
    simp only [h2, Finset.sum_neg_distrib] at h
    have hS : (∑ x : Fin d → ZMod 2, (-1 : ℂ) ^ par x z) + ∑ x : Fin d → ZMod 2, (-1 : ℂ) ^ par x z
        = 0 := by
      linear_combination -h
    exact add_self_eq_zero.mp hS

/-- **The injectivity of `lem:parity`.** Two letter counts with the same total
    and the same parity sums along every nonzero `v` coincide. -/
theorem eq_of_par_sums {μ μ' : (Fin d → ZMod 2) → ℕ} (hsum : ∑ y, μ y = ∑ y, μ' y)
    (hpar : ∀ v : Fin d → ZMod 2, v ≠ 0 → ∑ y, μ y * par v y = ∑ y, μ' y * par v y) :
    μ = μ' := by
  set f : (Fin d → ZMod 2) → ℂ := fun y => (μ y : ℂ) - μ' y with hf
  have h0 : ∑ y, f y = 0 := by
    simp only [hf, Finset.sum_sub_distrib]
    rw [sub_eq_zero]
    exact_mod_cast hsum
  have h1 : ∀ v, ∑ y, f y * par v y = 0 := by
    intro v
    by_cases hv : v = 0
    · subst hv
      simp [par_zero_left]
    · simp only [hf, sub_mul, Finset.sum_sub_distrib]
      rw [sub_eq_zero]
      exact_mod_cast hpar v hv
  have hpm : ∀ v y : Fin d → ZMod 2, ((-1 : ℂ) ^ par v y) = 1 - 2 * par v y := by
    intro v y
    rcases Nat.le_one_iff_eq_zero_or_eq_one.mp (par_le_one v y) with h | h <;> rw [h] <;> norm_num
  have h2 : ∀ v, ∑ y, f y * (-1 : ℂ) ^ par v y = 0 := by
    intro v
    simp only [hpm, mul_sub, Finset.sum_sub_distrib, mul_one, h0, mul_left_comm (f _) (2 : ℂ),
      ← Finset.mul_sum, h1, mul_zero, sub_zero]
  have h3 : ∀ y0, (2 : ℂ) ^ d * f y0 = 0 := by
    intro y0
    calc (2 : ℂ) ^ d * f y0
        = ∑ y, f y * (if y + y0 = 0 then (2 : ℂ) ^ d else 0) := by
          rw [Finset.sum_eq_single y0]
          · rw [if_pos (vec_add_self y0), mul_comm]
          · intro y _ hy
            rw [if_neg (fun h => hy ((vec_add_eq_zero_iff y y0).mp h)), mul_zero]
          · intro h
            exact absurd (Finset.mem_univ y0) h
      _ = ∑ y, f y * ∑ v, (-1 : ℂ) ^ par v (y + y0) := by
          simp only [sum_neg_one_pow_par]
      _ = ∑ v, (-1 : ℂ) ^ par v y0 * ∑ y, f y * (-1 : ℂ) ^ par v y := by
          simp only [neg_one_pow_par_add, Finset.mul_sum]
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun v _ => Finset.sum_congr rfl fun y _ => by ring
      _ = 0 := by simp [h2]
  funext y0
  rcases mul_eq_zero.mp (h3 y0) with h | h
  · exact absurd h (pow_ne_zero _ two_ne_zero)
  · exact_mod_cast sub_eq_zero.mp h

/-! ### The generalized Dicke basis and the expansion of `ψ^{⊗ m}` -/

open Classical in
/-- The indicator of a predicate on strings. -/
noncomputable def indVec {n : ℕ} (P : (Fin n → ZMod 2) → Prop) : Fin (2 ^ n) → ℂ :=
  fun idx => if P (digitsP 2 n idx) then 1 else 0

theorem indVec_apply {n : ℕ} (P : (Fin n → ZMod 2) → Prop) (x : Fin n → ZMod 2)
    [Decidable (P x)] : indVec P ((digitsP 2 n).symm x) = if P x then 1 else 0 := by
  simp only [indVec, Equiv.apply_symm_apply]

/-- `ψ^{⊗ m}` on `m d` qubits, blockwise. -/
noncomputable def blockPow (d m : ℕ) (ψ : Fin (2 ^ d) → ℂ) : Fin (2 ^ (m * d)) → ℂ :=
  fun idx => ∏ j : Fin m, ψ ((digitsP 2 d).symm (block (digitsP 2 (m * d) idx) j))

/-- The generalized Dicke indicator `δ_μ`. -/
noncomputable def deltaMu (d m : ℕ) (μ : (Fin d → ZMod 2) → ℕ) : Fin (2 ^ (m * d)) → ℂ :=
  indVec fun x : Fin (m * d) → ZMod 2 => letterCount x = μ

/-- `ψ^μ = Π_y ψ(y)^{μ_y}`. -/
noncomputable def psiPow (d : ℕ) (ψ : Fin (2 ^ d) → ℂ) (μ : (Fin d → ZMod 2) → ℕ) : ℂ :=
  ∏ y, ψ ((digitsP 2 d).symm y) ^ μ y

/-- The letter counts that occur. -/
noncomputable def letterCounts (d m : ℕ) : Finset ((Fin d → ZMod 2) → ℕ) :=
  Finset.univ.image (letterCount (d := d) (m := m))

theorem sum_eq_of_mem_letterCounts {μ : (Fin d → ZMod 2) → ℕ} (hμ : μ ∈ letterCounts d m) :
    ∑ y, μ y = m := by
  obtain ⟨x, _, rfl⟩ := Finset.mem_image.mp hμ
  exact sum_letterCount x

/-- **`ψ^{⊗ m} = Σ_μ ψ^μ δ_μ`.** -/
theorem blockPow_eq_sum (ψ : Fin (2 ^ d) → ℂ) :
    blockPow d m ψ = ∑ μ ∈ letterCounts d m, psiPow d ψ μ • deltaMu d m μ := by
  classical
  funext idx
  simp only [Finset.sum_apply, Pi.smul_apply, deltaMu, indVec, smul_eq_mul, mul_ite, mul_one,
    mul_zero]
  rw [Finset.sum_ite_eq, if_pos (show letterCount _ ∈ letterCounts d m from
    Finset.mem_image_of_mem _ (Finset.mem_univ _))]
  unfold blockPow psiPow
  exact prod_block_eq _ fun y => ψ ((digitsP 2 d).symm y)

/-! ### The number of letter counts -/

theorem card_letterCounts_le :
    (letterCounts d m).card ≤ (m + (2 ^ d - 1)).choose (2 ^ d - 1) := by
  classical
  have hcard : Fintype.card (Sym (Fin d → ZMod 2) m) = (m + (2 ^ d - 1)).choose (2 ^ d - 1) := by
    rw [Sym.card_sym_eq_multichoose, Nat.multichoose_eq, Fintype.card_fun, ZMod.card,
      Fintype.card_fin]
    have h1 : 2 ^ d + m - 1 = m + (2 ^ d - 1) := by
      have := Nat.one_le_two_pow (n := d)
      omega
    rw [h1, Nat.choose_symm_add]
  let f : ((Fin d → ZMod 2) → ℕ) → Multiset (Fin d → ZMod 2) :=
    fun μ => ∑ y, μ y • ({y} : Multiset _)
  have hf_count : ∀ μ y, (f μ).count y = μ y := by
    intro μ y
    simp [f, Multiset.count_sum', Multiset.count_nsmul, Multiset.count_singleton]
  have hf_card : ∀ μ, Multiset.card (f μ) = ∑ y, μ y := by
    intro μ
    simp [f, Multiset.card_sum, Multiset.card_nsmul]
  have himg : (Finset.univ.image fun σ : Sym (Fin d → ZMod 2) m =>
      (σ : Multiset (Fin d → ZMod 2))).card = Fintype.card (Sym (Fin d → ZMod 2) m) := by
    rw [Finset.card_image_of_injective _ Sym.coe_injective, Finset.card_univ]
  rw [← hcard, ← himg]
  refine Finset.card_le_card_of_injOn f ?_ ?_
  · intro μ hμ
    rw [Finset.mem_coe, Finset.mem_image]
    refine ⟨⟨f μ, ?_⟩, Finset.mem_univ _, rfl⟩
    rw [hf_card]
    exact sum_eq_of_mem_letterCounts hμ
  · intro μ _ μ' _ h
    funext y
    rw [← hf_count μ y, h, hf_count]

/-! ### The rank side -/

theorem stabRankP_sum_le {n : ℕ} {ι : Type*} (s : Finset ι) (v : ι → Fin (2 ^ n) → ℂ) :
    stabRankP 2 (∑ i ∈ s, v i) ≤ ∑ i ∈ s, stabRankP 2 (v i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [stabRankP_zero']
  | insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha]
    exact le_trans (stabRankP_add_le _ _) (Nat.add_le_add_left ih _)

theorem stabRankP_smul_le {n : ℕ} (c : ℂ) (v : Fin (2 ^ n) → ℂ) :
    stabRankP 2 (c • v) ≤ stabRankP 2 v := by
  rcases eq_or_ne c 0 with rfl | hc
  · simp [stabRankP_zero']
  · rw [stabRankP_smul _ hc]

/-- **From a uniform bound on the `δ_μ` to `ψ^{⊗ m}`.** -/
theorem stabRankP_blockPow_le (ψ : Fin (2 ^ d) → ℂ) (B : ℕ)
    (hB : ∀ μ ∈ letterCounts d m, stabRankP 2 (deltaMu d m μ) ≤ B) :
    stabRankP 2 (blockPow d m ψ) ≤ (m + (2 ^ d - 1)).choose (2 ^ d - 1) * B := by
  rw [blockPow_eq_sum]
  refine le_trans (stabRankP_sum_le _ _) ?_
  refine le_trans (Finset.sum_le_sum fun μ hμ => le_trans (stabRankP_smul_le _ _) (hB μ hμ)) ?_
  rw [Finset.sum_const, smul_eq_mul]
  exact Nat.mul_le_mul_right B card_letterCounts_le

end StabRank
