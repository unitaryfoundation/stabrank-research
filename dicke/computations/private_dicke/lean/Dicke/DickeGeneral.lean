/-
The uniform "not a stabilizer state" bound: for every `n ≥ 3` and every
`1 ≤ k ≤ n - 1`, the Dicke vector `dickeVec n k` of `Dicke/DickeShared.lean`
is not a stabilizer state, so its stabilizer rank is at least `2`.

The argument is the affine closure of `IsStabP.support_affine` with the three
strings written as indicators of predicates on positions (`indStr`), whose
Hamming weight is a `Finset.card` (`hammingWeight_indStr`).

* For `k + 2 ≤ n`: the strings `{j} ∪ {3, …, k + 1}` for `j = 0, 1, 2` have
  weight `k`, and their sum over `F_2` is the indicator of `{0, …, k + 1}`,
  of weight `k + 2`.
* For `k = n - 1`: the strings with a single zero at `j = 0, 1, 2` have weight
  `n - 1`, and their sum is the indicator of `{3, …, n - 1}`, of weight
  `n - 3`.
-/
import Dicke.DickeShared

namespace StabRank

open Stabilizer

/-- The binary string with a `1` at the positions where `P` holds. -/
def indStr (n : ℕ) (P : ℕ → Prop) [DecidablePred P] : Fin n → ZMod 2 :=
  fun i => if P i.val then 1 else 0

theorem indStr_apply (n : ℕ) (P : ℕ → Prop) [DecidablePred P] (i : Fin n) :
    indStr n P i = if P i.val then 1 else 0 := rfl

/-- The weight of an indicator string is the number of positions below `n`
    satisfying the predicate. -/
theorem hammingWeight_indStr (n : ℕ) (P : ℕ → Prop) [DecidablePred P] :
    hammingWeight (indStr n P) = ((Finset.range n).filter P).card := by
  unfold hammingWeight indStr
  have h : ∀ i : Fin n, ((if P i.val then (1 : ZMod 2) else 0)).val
      = if P i.val then 1 else 0 := by
    intro i
    split_ifs <;> rfl
  simp only [h]
  rw [Fin.sum_univ_eq_sum_range (fun i => if P i then 1 else 0) n, Finset.sum_boole]
  simp

/-! ### Case `k + 2 ≤ n` -/

/-- `{j} ∪ {3, …, k + 1}` as a predicate. -/
def lowP (k j : ℕ) (i : ℕ) : Prop := i = j ∨ (3 ≤ i ∧ i < k + 2)

instance (k j : ℕ) : DecidablePred (lowP k j) := fun i => by
  unfold lowP
  infer_instance

theorem card_lowP (n k j : ℕ) (hj : j < 3) (hk : 1 ≤ k) (hkn : k + 2 ≤ n) :
    ((Finset.range n).filter (lowP k j)).card = k := by
  have hset : (Finset.range n).filter (lowP k j) = insert j (Finset.Ico 3 (k + 2)) := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_insert, Finset.mem_Ico, lowP]
    omega
  rw [hset, Finset.card_insert_of_notMem (by simp only [Finset.mem_Ico]; omega), Nat.card_Ico]
  omega

theorem lowP_sum (n k : ℕ) (hk : 1 ≤ k) :
    indStr n (lowP k 0) - indStr n (lowP k 1) + indStr n (lowP k 2)
      = indStr n (fun i => i < k + 2) := by
  funext i
  simp only [Pi.add_apply, Pi.sub_apply, indStr_apply, lowP]
  split_ifs <;> first | decide | omega

theorem card_lt (n m : ℕ) (h : m ≤ n) : ((Finset.range n).filter (fun i => i < m)).card = m := by
  have hset : (Finset.range n).filter (fun i => i < m) = Finset.range m := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_range]
    omega
  rw [hset, Finset.card_range]

theorem dickeVec_not_isStabP_low (n k : ℕ) (hk : 1 ≤ k) (hkn : k + 2 ≤ n) :
    ¬ IsStabP 2 (dickeVec n k) := by
  refine dickeVec_not_isStabP_of (indStr n (lowP k 0)) (indStr n (lowP k 1))
    (indStr n (lowP k 2)) ?_ ?_ ?_ ?_
  · rw [hammingWeight_indStr, card_lowP n k 0 (by norm_num) hk hkn]
  · rw [hammingWeight_indStr, card_lowP n k 1 (by norm_num) hk hkn]
  · rw [hammingWeight_indStr, card_lowP n k 2 (by norm_num) hk hkn]
  · rw [lowP_sum n k hk, hammingWeight_indStr, card_lt n (k + 2) hkn]
    omega

/-! ### Case `k = n - 1` -/

/-- All positions except `j`. -/
def highP (j : ℕ) (i : ℕ) : Prop := i ≠ j

instance (j : ℕ) : DecidablePred (highP j) := fun i => by
  unfold highP
  infer_instance

theorem card_highP (n j : ℕ) (hj : j < n) :
    ((Finset.range n).filter (highP j)).card = n - 1 := by
  have hset : (Finset.range n).filter (highP j) = (Finset.range n).erase j := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_erase, highP]
    tauto
  rw [hset, Finset.card_erase_of_mem (Finset.mem_range.mpr hj), Finset.card_range]

theorem highP_sum (n : ℕ) :
    indStr n (highP 0) - indStr n (highP 1) + indStr n (highP 2)
      = indStr n (fun i => 3 ≤ i) := by
  funext i
  simp only [Pi.add_apply, Pi.sub_apply, indStr_apply, highP]
  split_ifs <;> first | decide | omega

theorem card_ge (n m : ℕ) : ((Finset.range n).filter (fun i => m ≤ i)).card = n - m := by
  have hset : (Finset.range n).filter (fun i => m ≤ i) = Finset.Ico m n := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Ico]
    omega
  rw [hset, Nat.card_Ico]

theorem dickeVec_not_isStabP_high (n : ℕ) (hn : 3 ≤ n) :
    ¬ IsStabP 2 (dickeVec n (n - 1)) := by
  refine dickeVec_not_isStabP_of (indStr n (highP 0)) (indStr n (highP 1))
    (indStr n (highP 2)) ?_ ?_ ?_ ?_
  · rw [hammingWeight_indStr, card_highP n 0 (by omega)]
  · rw [hammingWeight_indStr, card_highP n 1 (by omega)]
  · rw [hammingWeight_indStr, card_highP n 2 (by omega)]
  · rw [highP_sum, hammingWeight_indStr, card_ge n 3]
    omega

/-! ### The uniform statements -/

/-- **No Dicke state with `n ≥ 3` and `0 < k < n` is a stabilizer state.** -/
theorem dickeVec_not_isStabP (n k : ℕ) (hn : 3 ≤ n) (hk : 1 ≤ k) (hkn : k < n) :
    ¬ IsStabP 2 (dickeVec n k) := by
  rcases Nat.lt_or_ge (k + 1) n with h | h
  · exact dickeVec_not_isStabP_low n k hk (by omega)
  · have hk' : k = n - 1 := by omega
    rw [hk']
    exact dickeVec_not_isStabP_high n hn

theorem dickeVec_ne_zero (n k : ℕ) (hkn : k ≤ n) : dickeVec n k ≠ 0 :=
  dickeVec_ne_zero_of (indStr n (fun i => i < k))
    (by rw [hammingWeight_indStr, card_lt n k hkn])

/-- **`χ(D(n, k)) ≥ 2` for every `n ≥ 3` and `0 < k < n`**, against `IsStabP 2`. -/
theorem dickeVec_stabRankP_gt_one (n k : ℕ) (hn : 3 ≤ n) (hk : 1 ≤ k) (hkn : k < n) :
    stabRankP 2 (dickeVec n k) > 1 :=
  dickeVec_stabRankP_gt_one_of (dickeVec_not_isStabP n k hn hk hkn)
    (dickeVec_ne_zero n k hkn.le)

end StabRank
