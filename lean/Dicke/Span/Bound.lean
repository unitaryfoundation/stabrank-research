/-
**Corollary `cor:finite`** with the lift discharged: `S(n) ≤ 4 × 3^{(n-3)/4}`
for every `n ≥ 1`, in the integer form `S(4a + q) ≤ 3^a S(q)` with the small
values `S(q) = q + 1`, `q ≤ 4`.

The one-step lift `S(q + 5) ≤ 3 S(q + 1)` is `stabRankSub_symSub_add_five_le`
of `Dicke.Lift.Lift` (Theorem `thm:lift` with `a = 1`), stated for the
symmetric subspace `Lift.symSub`, which equals `symSpace` (`symSub_eq_symSpace`).
This discharges `LiftStep` of `Dicke.Span.Finite` and specializes its bounds:
the spanning number, every symmetric vector, the middle layer `δ_{2m,m}`, and
`T^{⊗ m}`. The exact value `S(5) = 6` follows (`stabRankSub_symSpace_five`),
and the integer bound gives `S(6) ≤ 9`, `S(7) ≤ 12`, `S(8) ≤ 15`, `S(9) ≤ 18`,
`S(11) ≤ 36`, `S(12) ≤ 45`, `S(13) ≤ 54`, `S(14) ≤ 81`.
-/
import Dicke.Span.Finite
import Dicke.Span.Middle
import Dicke.Lift.Lift

namespace StabRank

open Stabilizer

theorem symSub_eq_symSpace (n : ℕ) : Lift.symSub n = symSpace n := by
  apply le_antisymm
  · rw [Lift.symSub, Submodule.span_le]
    rintro _ ⟨k, rfl⟩
    exact dickeVec_mem_symSpace n k
  · rw [symSpace_le_iff]
    intro k
    exact Lift.dickeVec_mem_symSub n k

/-- The one-step lift `S(n + 4) ≤ 3 S(n)`, `n ≥ 1`, from Theorem `thm:lift`. -/
theorem liftStep : LiftStep := by
  intro n hn
  obtain ⟨q, rfl⟩ : ∃ q, n = q + 1 := ⟨n - 1, by omega⟩
  have h := Lift.stabRankSub_symSub_add_five_le q
  rw [symSub_eq_symSpace, symSub_eq_symSpace] at h
  exact h

/-- `S(4a + q) ≤ 3^a S(q)` for `q ≥ 1`. -/
theorem stabRankSub_symSpace_lift (a q : ℕ) (hq : 1 ≤ q) :
    stabRankSub 2 (symSpace (4 * a + q)) ≤ 3 ^ a * stabRankSub 2 (symSpace q) :=
  stabRankSub_symSpace_lift_of liftStep a q hq

/-- **Corollary `cor:finite`, integer form**: `S(n) ≤ 3^⌊(n-1)/4⌋ ((n-1) mod 4 + 2)`. -/
theorem stabRankSub_symSpace_le_finiteBound (n : ℕ) (hn : 1 ≤ n) :
    stabRankSub 2 (symSpace n) ≤ finiteBound n :=
  stabRankSub_symSpace_le_finiteBound_of liftStep n hn

/-- **Corollary `cor:finite`**: `S(n) ≤ 4 × 3^{(n-3)/4}` for `n ≥ 1`. -/
theorem stabRankSub_symSpace_le_real (n : ℕ) (hn : 1 ≤ n) :
    (stabRankSub 2 (symSpace n) : ℝ) ≤ 4 * (3 : ℝ) ^ (((n : ℝ) - 3) / 4) :=
  stabRankSub_symSpace_le_real_of liftStep n hn

/-- Every symmetric vector on `n ≥ 1` qubits has rank at most `finiteBound n`. -/
theorem stabRankP_le_finiteBound {n : ℕ} (hn : 1 ≤ n) {ψ : Fin (2 ^ n) → ℂ}
    (hψ : ψ ∈ symSpace n) : stabRankP 2 ψ ≤ finiteBound n :=
  stabRankP_le_finiteBound_of liftStep hn hψ

/-- Every symmetric vector on `n ≥ 1` qubits has rank at most `4 × 3^{(n-3)/4}`. -/
theorem stabRankP_le_real {n : ℕ} (hn : 1 ≤ n) {ψ : Fin (2 ^ n) → ℂ} (hψ : ψ ∈ symSpace n) :
    (stabRankP 2 ψ : ℝ) ≤ 4 * (3 : ℝ) ^ (((n : ℝ) - 3) / 4) :=
  stabRankP_le_real_of liftStep hn hψ

/-- The layers: `χ(δ_{n,k}) ≤ 4 × 3^{(n-3)/4}`. -/
theorem stabRankP_dickeVec_le_real {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    (stabRankP 2 (dickeVec n k) : ℝ) ≤ 4 * (3 : ℝ) ^ (((n : ℝ) - 3) / 4) :=
  stabRankP_le_real hn (dickeVec_mem_symSpace n k)

/-- The middle layer: `χ(δ_{2m,m}) ≤ 4 × 3^{(2m-3)/4}`. -/
theorem stabRankP_dickeVec_middle_le_real {m : ℕ} (hm : 1 ≤ m) :
    (stabRankP 2 (dickeVec (2 * m) m) : ℝ) ≤ 4 * (3 : ℝ) ^ ((2 * (m : ℝ) - 3) / 4) := by
  have h := stabRankP_dickeVec_le_real (n := 2 * m) (by omega) m
  push_cast at h
  exact h

/-- The products: `χ(φ_z^{⊗ n}) ≤ 4 × 3^{(n-3)/4}`. -/
theorem stabRankP_phiPow_le_real {n : ℕ} (hn : 1 ≤ n) (z : ℂ) :
    (stabRankP 2 (phiPow z n) : ℝ) ≤ 4 * (3 : ℝ) ^ (((n : ℝ) - 3) / 4) :=
  stabRankP_le_real hn (phiPow_mem_symSpace z n)

/-- The magic state: `χ(T^{⊗ m}) ≤ 4 × 3^{(m-3)/4}`. -/
theorem stabRankP_magicT_le_real {m : ℕ} (hm : 1 ≤ m) :
    (stabRankP 2 (magicT m) : ℝ) ≤ 4 * (3 : ℝ) ^ (((m : ℝ) - 3) / 4) :=
  stabRankP_le_real hm (magicT_mem_symSpace m)

/-! ### Numeric consequences -/

/-- `S(5) = 6`. -/
theorem stabRankSub_symSpace_five : stabRankSub 2 (symSpace 5) = 6 :=
  le_antisymm (stabRankSub_symSpace_le_finiteBound 5 (by norm_num))
    (succ_le_stabRankSub_symSpace 5)

/-- `S(m) = m + 1` for `m ≤ 5`. -/
theorem stabRankSub_symSpace_le_five (m : ℕ) (hm : m ≤ 5) :
    stabRankSub 2 (symSpace m) = m + 1 := by
  rcases Nat.lt_or_ge m 5 with h | h
  · exact stabRankSub_symSpace_small m (by omega)
  · rw [show m = 5 by omega]
    exact stabRankSub_symSpace_five

theorem stabRankSub_symSpace_six_le : stabRankSub 2 (symSpace 6) ≤ 9 :=
  stabRankSub_symSpace_le_finiteBound 6 (by norm_num)

theorem stabRankSub_symSpace_seven_le : stabRankSub 2 (symSpace 7) ≤ 12 :=
  stabRankSub_symSpace_le_finiteBound 7 (by norm_num)

theorem stabRankSub_symSpace_eight_le : stabRankSub 2 (symSpace 8) ≤ 15 :=
  stabRankSub_symSpace_le_finiteBound 8 (by norm_num)

theorem stabRankSub_symSpace_nine_le : stabRankSub 2 (symSpace 9) ≤ 18 :=
  stabRankSub_symSpace_le_finiteBound 9 (by norm_num)

theorem stabRankSub_symSpace_ten_le : stabRankSub 2 (symSpace 10) ≤ 27 :=
  stabRankSub_symSpace_le_finiteBound 10 (by norm_num)

theorem stabRankSub_symSpace_eleven_le : stabRankSub 2 (symSpace 11) ≤ 36 :=
  stabRankSub_symSpace_le_finiteBound 11 (by norm_num)

theorem stabRankSub_symSpace_twelve_le : stabRankSub 2 (symSpace 12) ≤ 45 :=
  stabRankSub_symSpace_le_finiteBound 12 (by norm_num)

theorem stabRankSub_symSpace_thirteen_le : stabRankSub 2 (symSpace 13) ≤ 54 :=
  stabRankSub_symSpace_le_finiteBound 13 (by norm_num)

theorem stabRankSub_symSpace_fourteen_le : stabRankSub 2 (symSpace 14) ≤ 81 :=
  stabRankSub_symSpace_le_finiteBound 14 (by norm_num)

end StabRank
