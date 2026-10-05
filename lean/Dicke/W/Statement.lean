/-
The W theorem: statement.

`wVec n = dickeVec n 1` is the unnormalized `W` vector on `n` qubits, the
indicator of the strings of Hamming weight one. The theorem is
`stabRankP 2 (wVec n) = ⌈n/2⌉`, written `(n + 1) / 2` in `ℕ`, against the
library's `IsStabP 2`; its weighted form says that every vector of the class
`WLike m`, that is `ζ |0^m⟩ + Σ_i α_i |e_i⟩` with every `α_i ≠ 0` and any
`ζ`, has rank at least `⌈m/2⌉`; and the corollary for Dicke states says
`stabRankP 2 (dickeVec n k) ≥ ⌈(n - k + 1)/2⌉` for `1 ≤ k ≤ n`.

This module fixes the statements. `w_weighted_lower` and `w_upper` are the
two results still to be proved (`sorry`); everything else here is proved
from them: the lower bound for `wVec n` is the weighted bound at
`ζ = 0`, `α = 1` (`wVec_wLike`), and the Dicke corollary is the slice
monotonicity `sliceP_dickeVec_one` of `DickeShared` iterated `k - 1` times.
The plan for the two open results is `PLAN.md`.
-/
import Dicke.DickeShared

namespace StabRank

open Stabilizer

/-- The unnormalized `W` vector: the indicator of the weight-one strings. -/
noncomputable def wVec (n : ℕ) : Fin (2 ^ n) → ℂ := dickeVec n 1

theorem wVec_apply (n : ℕ) (x : Fin n → ZMod 2) :
    wVec n ((digitsP 2 n).symm x) = if hammingWeight x = 1 then 1 else 0 := by
  simp [wVec, dickeVec]

/-- **The weighted class `F_m`**: `ζ |0^m⟩ + Σ_i α_i |e_i⟩` with every
    `α_i ≠ 0`, read on digit strings. -/
def WLike (m : ℕ) (ψ : Fin (2 ^ m) → ℂ) : Prop :=
  ∃ (ζ : ℂ) (α : Fin m → ℂ), (∀ i, α i ≠ 0) ∧
    ∀ x : Fin m → ZMod 2, ψ ((digitsP 2 m).symm x)
      = (if x = 0 then ζ else 0) + ∑ i, if x = Pi.single i 1 then α i else 0

/-! ### `wVec n` lies in the class -/

theorem zmod2_val_eq_ite (a : ZMod 2) : a.val = if a = 1 then 1 else 0 := by
  rcases zmod2_cases a with rfl | rfl <;> decide

theorem hammingWeight_eq_card {n : ℕ} (x : Fin n → ZMod 2) :
    hammingWeight x = (Finset.univ.filter fun i => x i = 1).card := by
  unfold hammingWeight
  rw [Finset.card_filter]
  exact Finset.sum_congr rfl fun i _ => zmod2_val_eq_ite (x i)

theorem eq_single_iff {n : ℕ} (x : Fin n → ZMod 2) (i : Fin n) :
    x = Pi.single i 1 ↔ ∀ j, x j = 1 ↔ j = i := by
  constructor
  · rintro rfl j
    rw [Pi.single_apply]
    constructor
    · intro h
      by_contra hj
      rw [if_neg hj] at h
      exact zero_ne_one h
    · intro h
      rw [if_pos h]
  · intro h
    funext j
    rw [Pi.single_apply]
    split_ifs with hj
    · exact (h j).mpr hj
    · have : x j ≠ 1 := fun h1 => hj ((h j).mp h1)
      rcases zmod2_cases (x j) with h0 | h1
      · exact h0
      · exact absurd h1 this

/-- Hamming weight one means `x = e_i` for exactly one `i`. -/
theorem hammingWeight_eq_one_iff {n : ℕ} (x : Fin n → ZMod 2) :
    hammingWeight x = 1 ↔ ∃ i, x = Pi.single i 1 := by
  rw [hammingWeight_eq_card, Finset.card_eq_one]
  constructor
  · rintro ⟨i, hi⟩
    refine ⟨i, (eq_single_iff x i).mpr fun j => ?_⟩
    have := Finset.ext_iff.mp hi j
    simpa using this
  · rintro ⟨i, hi⟩
    refine ⟨i, Finset.ext fun j => ?_⟩
    have := (eq_single_iff x i).mp hi j
    simpa using this

theorem single_one_eq_single_one_iff {n : ℕ} (i j : Fin n) :
    (Pi.single i (1 : ZMod 2) : Fin n → ZMod 2) = Pi.single j 1 ↔ i = j := by
  constructor
  · intro h
    have := congrFun h i
    simp only [Pi.single_eq_same, Pi.single_apply] at this
    by_contra hij
    rw [if_neg hij] at this
    exact one_ne_zero this
  · rintro rfl
    rfl

theorem sum_ite_eq_single {n : ℕ} (x : Fin n → ZMod 2) :
    (∑ i, if x = Pi.single i 1 then (1 : ℂ) else 0)
      = if ∃ i, x = Pi.single i 1 then 1 else 0 := by
  split_ifs with h
  · obtain ⟨i, rfl⟩ := h
    rw [Finset.sum_eq_single i]
    · simp
    · intro j _ hj
      rw [if_neg]
      intro hji
      exact hj ((single_one_eq_single_one_iff i j).mp hji).symm
    · simp
  · simp only [not_exists] at h
    exact Finset.sum_eq_zero fun i _ => if_neg (h i)

/-- `wVec n` is the member of `F_n` with `ζ = 0` and every `α_i = 1`. -/
theorem wVec_wLike (n : ℕ) : WLike n (wVec n) := by
  refine ⟨0, fun _ => 1, fun _ => one_ne_zero, fun x => ?_⟩
  rw [wVec_apply, sum_ite_eq_single]
  simp [hammingWeight_eq_one_iff]

/-! ### The theorems -/

/-- **The weighted W bound** (Theorem `thm:W`, Equation (W-weighted)):
    every `ζ |0^m⟩ + Σ_i α_i |e_i⟩` with all `α_i ≠ 0` has rank at least
    `⌈m/2⌉`. Open: proved in `PLAN.md`'s modules W1, W2. -/
theorem w_weighted_lower {m : ℕ} {ψ : Fin (2 ^ m) → ℂ} (h : WLike m ψ) :
    (m + 1) / 2 ≤ stabRankP 2 ψ := by
  sorry

/-- `χ(W_n) ≥ ⌈n/2⌉`. -/
theorem w_lower (n : ℕ) : (n + 1) / 2 ≤ stabRankP 2 (wVec n) :=
  w_weighted_lower (wVec_wLike n)

/-- `χ(W_n) ≤ ⌈n/2⌉` by pairing the weight-one strings (Lemma
    `lem:pairing`). Open: `PLAN.md`, module W3. -/
theorem w_upper (n : ℕ) : stabRankP 2 (wVec n) ≤ (n + 1) / 2 := by
  sorry

/-- **The W theorem**: `χ(W_n) = ⌈n/2⌉` for every `n`. -/
theorem w_theorem (n : ℕ) : stabRankP 2 (wVec n) = (n + 1) / 2 :=
  le_antisymm (w_upper n) (w_lower n)

/-- **The linear lower bound for Dicke states** (Corollary `thm:linear`):
    `χ(D(n, k)) ≥ ⌈(n - k + 1)/2⌉` for `1 ≤ k ≤ n`, by slicing `k - 1`
    coordinates to `1`. -/
theorem dicke_linear_lower (n k : ℕ) (hk : 1 ≤ k) (hkn : k ≤ n) :
    (n - k + 2) / 2 ≤ stabRankP 2 (dickeVec n k) := by
  induction k generalizing n with
  | zero => exact absurd hk (by norm_num)
  | succ k ih =>
    rcases Nat.eq_zero_or_pos k with rfl | hkpos
    · have h := w_lower n
      rw [wVec] at h
      rw [show n - (0 + 1) + 2 = n + 1 by omega]
      exact h
    · obtain ⟨n', rfl⟩ : ∃ n', n = n' + 1 := ⟨n - 1, by omega⟩
      have h1 := ih n' hkpos (by omega)
      have h2 := stabRankP_dickeVec_le_succ_right n' k
      calc (n' + 1 - (k + 1) + 2) / 2 = (n' - k + 2) / 2 := by congr 1; omega
        _ ≤ stabRankP 2 (dickeVec n' k) := h1
        _ ≤ stabRankP 2 (dickeVec (n' + 1) (k + 1)) := h2

end StabRank
