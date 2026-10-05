/-
**Lemma `lem:small`**: `χ(Sym_m) = m + 1` for `m ≤ 4`.

The lower bound is the dimension (`succ_le_stabRankSub_symSpace`). The upper
bound is an explicit spanning set of `m + 1` stabilizer states: among
`|0^m⟩ = φ_0^{⊗ m}`, `|1^m⟩ = δ_{m,m}`, `φ_1^{⊗ m}`, `φ_{-1}^{⊗ m}`, and
`φ_i^{⊗ m}`, whose Dicke coordinates are `(1, 0, …)`, `(…, 0, 1)`,
`(1, 1, …)`, `(1, -1, 1, …)`, and `(1, i, -1, -i, 1)`, any `m + 1` with
`m ≤ 4` span `Sym_m` (a Vandermonde matrix); the coefficient matrices below
are the inverses, and each identity `δ_{m,k} = Σ_j α_{k,j} σ_j` is checked at
every Hamming weight `w ≤ m`. The one-qubit amplitudes `(1, i^c)` are
stabilizer states (`isStabP_phiPow_I_pow_one`), and tensor powers of
stabilizer states are stabilizer states (`isStabP_phiPow_of_one`).
-/
import Dicke.Span.Sym

namespace StabRank

open Stabilizer

/-! ### The spanning states -/

theorem phiPow_zero_eq (m : ℕ) : phiPow 0 m = dickeVec m 0 := by
  funext idx
  rw [phiPow_apply]
  simp only [dickeVec]
  split_ifs with h
  · rw [h, pow_zero]
  · exact zero_pow h

theorem isStabP_phiPow_zero (m : ℕ) : IsStabP 2 (phiPow 0 m) := by
  rw [phiPow_zero_eq]
  exact isStabP_dickeVec_zero m

theorem phiPow_one_one : phiPow 1 1 = powVecP 2 (fun _ : ZMod 2 => (1 : ℂ)) 1 := by
  simp [phiPow]

theorem isStabP_phiPow_one (m : ℕ) : IsStabP 2 (phiPow 1 m) :=
  isStabP_phiPow_of_one (phiPow_one_one ▸ isStabP_powVecP_one_const) m

/-- The one-qubit amplitude `(1, i^c)` is the `stabVecP` with `k = 1`, `W = 1`,
    `Q = 0`, and `l = c`. -/
theorem isStabP_phiPow_I_pow_one (c : ℕ) : IsStabP 2 (phiPow (Complex.I ^ c) 1) := by
  refine ⟨1, 1, 0, idWP 2 1, 0, fun _ => (c : ZMod (stabPeriod 2)), one_ne_zero,
    affinePtP_id_injective 2 1, ?_⟩
  funext idx
  rw [phiPow_apply, stabVecP_id, one_mul, zeta_two, ← pow_mul]
  unfold hammingWeight quadPhaseP
  simp only [Fin.sum_univ_one, Pi.zero_apply, ZMod.val_zero, zero_mul, Finset.sum_const_zero,
    mul_zero, zero_add]
  have hc : ((c : ℕ) : ZMod (stabPeriod 2)).val = c % 4 := ZMod.val_natCast _ c
  rw [hc, I_pow_mod (c * _), I_pow_mod (c % 4 * _)]
  congr 1
  exact ((Nat.mod_modEq c 4).mul_right _).symm

theorem isStabP_phiPow_neg_one (m : ℕ) : IsStabP 2 (phiPow (-1) m) := by
  have h := isStabP_phiPow_I_pow_one 2
  rw [Complex.I_sq] at h
  exact isStabP_phiPow_of_one h m

theorem isStabP_phiPow_I (m : ℕ) : IsStabP 2 (phiPow Complex.I m) := by
  have h := isStabP_phiPow_I_pow_one 1
  rw [pow_one] at h
  exact isStabP_phiPow_of_one h m

/-- `|1^m⟩ = δ_{m,m}` is a point mass. -/
theorem hammingWeight_eq_self_iff {n : ℕ} (x : Fin n → ZMod 2) :
    hammingWeight x = n ↔ x = fun _ => 1 := by
  unfold hammingWeight
  have key := Finset.sum_eq_sum_iff_of_le
    (fun i (_ : i ∈ (Finset.univ : Finset (Fin n))) => Nat.lt_succ_iff.mp (ZMod.val_lt (x i)))
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul, mul_one,
    Finset.mem_univ, true_implies] at key
  rw [key]
  constructor
  · intro h
    funext i
    have hi := h i
    rcases zmod2_cases (x i) with h0 | h1
    · rw [h0] at hi
      exact absurd hi (by decide)
    · exact h1
  · intro h i
    rw [h]
    rfl

theorem isStabP_dickeVec_self (m : ℕ) : IsStabP 2 (dickeVec m m) := by
  rw [dickeVec_eq_single_of (fun _ => 1) hammingWeight_eq_self_iff]
  exact isStabP_single 2 m _

/-! ### Spanning sets from explicit Dicke coordinates -/

/-- `χ(Sym_m) ≤ r` from `r` stabilizer states `σ_j` and identities
    `δ_{m,k} = Σ_j α_{k,j} σ_j`. -/
theorem stabRankSub_symSpace_le_of_terms {m r : ℕ} (σ : Fin r → (Fin (2 ^ m) → ℂ))
    (α : Fin (m + 1) → Fin r → ℂ) (hσ : ∀ j, IsStabP 2 (σ j))
    (h : ∀ k : Fin (m + 1), dickeVec m k = ∑ j, α k j • σ j) :
    stabRankSub 2 (symSpace m) ≤ r := by
  classical
  refine le_trans (stabRankSub_le_of_span (D := Finset.univ.image σ) ?_ ?_)
    (le_trans Finset.card_image_le (by simp))
  · intro τ hτ
    obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hτ
    exact hσ j
  · rw [symSpace_le_iff]
    intro k
    rw [Finset.coe_image, Finset.coe_univ, Set.image_univ]
    exact mem_span_of_eq_sum σ (α k) (h k)

/-- The pointwise reduction: an identity between functions of the Hamming
    weight is checked at every weight `w ≤ m`. -/
theorem dickeVec_eq_of_weight {m : ℕ} (k : ℕ) (f : Fin (2 ^ m) → ℂ) (g : ℕ → ℂ)
    (hf : ∀ idx, f idx = g (hammingWeight (digitsP 2 m idx)))
    (h : ∀ w, w ≤ m → (if w = k then (1 : ℂ) else 0) = g w) :
    dickeVec m k = f := by
  funext idx
  rw [hf, dickeVec]
  exact h _ (hammingWeight_le _)

theorem stabRankSub_symSpace_zero_le : stabRankSub 2 (symSpace 0) ≤ 1 := by
  refine stabRankSub_symSpace_le_of_terms ![phiPow 0 0] ![![1]] ?_ ?_
  · intro j
    fin_cases j
    exact isStabP_phiPow_zero 0
  · intro k
    fin_cases k
    refine dickeVec_eq_of_weight _ _ (fun w => (0 : ℂ) ^ w) ?_ ?_
    · intro idx
      simp [phiPow_apply]
    · intro w hw
      interval_cases w
      simp

theorem stabRankSub_symSpace_one_le : stabRankSub 2 (symSpace 1) ≤ 2 := by
  refine stabRankSub_symSpace_le_of_terms ![phiPow 0 1, dickeVec 1 1] ![![1, 0], ![0, 1]] ?_ ?_
  · intro j
    fin_cases j
    · exact isStabP_phiPow_zero 1
    · exact isStabP_dickeVec_self 1
  · intro k
    fin_cases k
    · refine dickeVec_eq_of_weight _ _ (fun w => (0 : ℂ) ^ w) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
      · intro w hw
        interval_cases w <;> simp
    · refine dickeVec_eq_of_weight _ _ (fun w => if w = 1 then (1 : ℂ) else 0) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
      · intro w hw
        interval_cases w <;> simp

theorem stabRankSub_symSpace_two_le : stabRankSub 2 (symSpace 2) ≤ 3 := by
  refine stabRankSub_symSpace_le_of_terms ![phiPow 0 2, dickeVec 2 2, phiPow 1 2]
    ![![1, 0, 0], ![-1, -1, 1], ![0, 1, 0]] ?_ ?_
  · intro j
    fin_cases j
    · exact isStabP_phiPow_zero 2
    · exact isStabP_dickeVec_self 2
    · exact isStabP_phiPow_one 2
  · intro k
    fin_cases k
    · refine dickeVec_eq_of_weight _ _ (fun w => (0 : ℂ) ^ w) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
      · intro w hw
        interval_cases w <;> simp
    · refine dickeVec_eq_of_weight _ _
        (fun w => -(0 : ℂ) ^ w - (if w = 2 then 1 else 0) + 1) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
        (try split_ifs) <;> ring
      · intro w hw
        interval_cases w <;> norm_num
    · refine dickeVec_eq_of_weight _ _ (fun w => if w = 2 then (1 : ℂ) else 0) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
      · intro w hw
        interval_cases w <;> simp

theorem stabRankSub_symSpace_three_le : stabRankSub 2 (symSpace 3) ≤ 4 := by
  refine stabRankSub_symSpace_le_of_terms
    ![phiPow 0 3, dickeVec 3 3, phiPow 1 3, phiPow (-1) 3]
    ![![1, 0, 0, 0], ![0, -1, 1/2, -1/2], ![-1, 0, 1/2, 1/2], ![0, 1, 0, 0]] ?_ ?_
  · intro j
    fin_cases j
    · exact isStabP_phiPow_zero 3
    · exact isStabP_dickeVec_self 3
    · exact isStabP_phiPow_one 3
    · exact isStabP_phiPow_neg_one 3
  · intro k
    fin_cases k
    · refine dickeVec_eq_of_weight _ _ (fun w => (0 : ℂ) ^ w) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
      · intro w hw
        interval_cases w <;> simp
    · refine dickeVec_eq_of_weight _ _
        (fun w => -(if w = 3 then (1 : ℂ) else 0) + 1/2 - 1/2 * (-1) ^ w) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
        (try split_ifs) <;> ring
      · intro w hw
        interval_cases w <;> norm_num
    · refine dickeVec_eq_of_weight _ _
        (fun w => -(0 : ℂ) ^ w + 1/2 + 1/2 * (-1) ^ w) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
        ring
      · intro w hw
        interval_cases w <;> norm_num
    · refine dickeVec_eq_of_weight _ _ (fun w => if w = 3 then (1 : ℂ) else 0) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
      · intro w hw
        interval_cases w <;> simp

theorem stabRankSub_symSpace_four_le : stabRankSub 2 (symSpace 4) ≤ 5 := by
  refine stabRankSub_symSpace_le_of_terms
    ![phiPow 0 4, dickeVec 4 4, phiPow 1 4, phiPow (-1) 4, phiPow Complex.I 4]
    ![![1, 0, 0, 0, 0],
      ![Complex.I, Complex.I, 1/4 - Complex.I/4, -1/4 - Complex.I/4, -(Complex.I/2)],
      ![-1, -1, 1/2, 1/2, 0],
      ![-Complex.I, -Complex.I, 1/4 + Complex.I/4, -1/4 + Complex.I/4, Complex.I/2],
      ![0, 1, 0, 0, 0]] ?_ ?_
  · intro j
    fin_cases j
    · exact isStabP_phiPow_zero 4
    · exact isStabP_dickeVec_self 4
    · exact isStabP_phiPow_one 4
    · exact isStabP_phiPow_neg_one 4
    · exact isStabP_phiPow_I 4
  · intro k
    fin_cases k
    · refine dickeVec_eq_of_weight _ _ (fun w => (0 : ℂ) ^ w) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
      · intro w hw
        interval_cases w <;> simp
    · refine dickeVec_eq_of_weight _ _
        (fun w => Complex.I * (0 : ℂ) ^ w + Complex.I * (if w = 4 then 1 else 0)
          + (1/4 - Complex.I/4) - (1/4 + Complex.I/4) * (-1) ^ w
          - Complex.I/2 * Complex.I ^ w) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
        (try split_ifs) <;> ring
      · intro w hw
        interval_cases w <;> simp [Complex.ext_iff] <;> norm_num
    · refine dickeVec_eq_of_weight _ _
        (fun w => -(0 : ℂ) ^ w - (if w = 4 then 1 else 0) + 1/2 + 1/2 * (-1) ^ w) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
        (try split_ifs) <;> ring
      · intro w hw
        interval_cases w <;> norm_num
    · refine dickeVec_eq_of_weight _ _
        (fun w => -(Complex.I * (0 : ℂ) ^ w) - Complex.I * (if w = 4 then 1 else 0)
          + (1/4 + Complex.I/4) + (-1/4 + Complex.I/4) * (-1) ^ w
          + Complex.I/2 * Complex.I ^ w) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
        (try split_ifs) <;> ring
      · intro w hw
        interval_cases w <;> simp [Complex.ext_iff] <;> norm_num
    · refine dickeVec_eq_of_weight _ _ (fun w => if w = 4 then (1 : ℂ) else 0) ?_ ?_
      · intro idx
        simp [Fin.sum_univ_succ, phiPow_apply, dickeVec]
      · intro w hw
        interval_cases w <;> simp

/-! ### The values -/

/-- **Lemma `lem:small`**: `χ(Sym_m) = m + 1` for `m ≤ 4`. -/
theorem stabRankSub_symSpace_small (m : ℕ) (hm : m ≤ 4) :
    stabRankSub 2 (symSpace m) = m + 1 := by
  refine le_antisymm ?_ (succ_le_stabRankSub_symSpace m)
  interval_cases m
  · exact stabRankSub_symSpace_zero_le
  · exact stabRankSub_symSpace_one_le
  · exact stabRankSub_symSpace_two_le
  · exact stabRankSub_symSpace_three_le
  · exact stabRankSub_symSpace_four_le

theorem stabRankSub_symSpace_one : stabRankSub 2 (symSpace 1) = 2 :=
  stabRankSub_symSpace_small 1 (by norm_num)

theorem stabRankSub_symSpace_two : stabRankSub 2 (symSpace 2) = 3 :=
  stabRankSub_symSpace_small 2 (by norm_num)

theorem stabRankSub_symSpace_three : stabRankSub 2 (symSpace 3) = 4 :=
  stabRankSub_symSpace_small 3 (by norm_num)

theorem stabRankSub_symSpace_four : stabRankSub 2 (symSpace 4) = 5 :=
  stabRankSub_symSpace_small 4 (by norm_num)

end StabRank
