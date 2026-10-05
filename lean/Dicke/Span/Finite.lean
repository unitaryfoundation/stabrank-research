/-
**Corollary `cor:finite`, integer form**: from the one-step lift
`S(n + 4) ≤ 3 S(n)` (Theorem `thm:lift` with `a = 1`, `q = n - 1`;
`Dicke/Lift/`) and the small values `S(q) = q + 1`, `q ≤ 4`
(`Dicke/Span/Small.lean`), `S(4a + q) ≤ 3^a S(q)` and hence
`S(n) ≤ 3^⌊(n-1)/4⌋ ((n - 1) mod 4 + 2)` for every `n ≥ 1`, which is the
paper's `S(n) ≤ 4 × 3^{(n-3)/4}` with the constant evaluated on each residue
(`2, 3, 4, 5` against `4 × 3^{-1/2}, 4 × 3^{-1/4}, 4, 4 × 3^{1/4}`). Every
vector of `Sym_n`, in particular every layer `δ_{n,k}` and every product
`φ_z^{⊗ n}`, has rank at most this bound (`stabRankP_le_of_mem_symSpace_of_lift`).

The lift is taken as a hypothesis `LiftStep` here, so that this module
builds independently of `Dicke/Lift/`; `Dicke/Span/Bound.lean` discharges it
once the lifting theorem is in place.
-/
import Dicke.Span.Small
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace StabRank

open Stabilizer

/-- The one-step lift `S(n + 4) ≤ 3 S(n)` for `n ≥ 1` (Theorem `thm:lift`). -/
def LiftStep : Prop :=
  ∀ n : ℕ, 1 ≤ n → stabRankSub 2 (symSpace (n + 4)) ≤ 3 * stabRankSub 2 (symSpace n)

/-- `S(4a + q) ≤ 3^a S(q)` for `q ≥ 1`. -/
theorem stabRankSub_symSpace_lift_of (hlift : LiftStep) (a q : ℕ) (hq : 1 ≤ q) :
    stabRankSub 2 (symSpace (4 * a + q)) ≤ 3 ^ a * stabRankSub 2 (symSpace q) := by
  induction a with
  | zero => rw [Nat.mul_zero, Nat.zero_add, pow_zero, one_mul]
  | succ a ih =>
    have h := hlift (4 * a + q) (by omega)
    rw [show 4 * (a + 1) + q = 4 * a + q + 4 by ring]
    calc stabRankSub 2 (symSpace (4 * a + q + 4))
        ≤ 3 * stabRankSub 2 (symSpace (4 * a + q)) := h
      _ ≤ 3 * (3 ^ a * stabRankSub 2 (symSpace q)) := Nat.mul_le_mul_left 3 ih
      _ = 3 ^ (a + 1) * stabRankSub 2 (symSpace q) := by ring

/-- The integer bound of Corollary `cor:finite`:
    `S(n) ≤ 3^⌊(n-1)/4⌋ ((n - 1) mod 4 + 2)` for `n ≥ 1`. -/
def finiteBound (n : ℕ) : ℕ := 3 ^ ((n - 1) / 4) * ((n - 1) % 4 + 2)

theorem stabRankSub_symSpace_le_finiteBound_of (hlift : LiftStep) (n : ℕ) (hn : 1 ≤ n) :
    stabRankSub 2 (symSpace n) ≤ finiteBound n := by
  have h := stabRankSub_symSpace_lift_of hlift ((n - 1) / 4) ((n - 1) % 4 + 1) (by omega)
  rw [show 4 * ((n - 1) / 4) + ((n - 1) % 4 + 1) = n by omega,
    stabRankSub_symSpace_small ((n - 1) % 4 + 1) (by omega)] at h
  unfold finiteBound
  omega

/-- Every vector of `Sym_n` has rank at most `finiteBound n`. -/
theorem stabRankP_le_finiteBound_of (hlift : LiftStep) {n : ℕ} (hn : 1 ≤ n)
    {ψ : Fin (2 ^ n) → ℂ} (hψ : ψ ∈ symSpace n) : stabRankP 2 ψ ≤ finiteBound n :=
  le_trans (stabRankP_le_stabRankSub hψ) (stabRankSub_symSpace_le_finiteBound_of hlift n hn)

/-- The layers: `χ(δ_{n,k}) ≤ finiteBound n`. -/
theorem stabRankP_dickeVec_le_finiteBound_of (hlift : LiftStep) {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    stabRankP 2 (dickeVec n k) ≤ finiteBound n :=
  stabRankP_le_finiteBound_of hlift hn (dickeVec_mem_symSpace n k)

/-- The products: `χ(φ_z^{⊗ n}) ≤ finiteBound n`. -/
theorem stabRankP_phiPow_le_finiteBound_of (hlift : LiftStep) {n : ℕ} (hn : 1 ≤ n) (z : ℂ) :
    stabRankP 2 (phiPow z n) ≤ finiteBound n :=
  stabRankP_le_finiteBound_of hlift hn (phiPow_mem_symSpace z n)

/-- The values of the bound at the first residues: `finiteBound (4a + 1) = 2 · 3^a`,
    `finiteBound (4a + 2) = 3^(a+1)`, `finiteBound (4a + 3) = 4 · 3^a`,
    `finiteBound (4a + 4) = 5 · 3^a`. -/
theorem finiteBound_add_one (a : ℕ) : finiteBound (4 * a + 1) = 2 * 3 ^ a := by
  unfold finiteBound
  rw [show 4 * a + 1 - 1 = 4 * a by omega, Nat.mul_div_cancel_left a (by norm_num),
    Nat.mul_mod_right]
  ring

theorem finiteBound_add_two (a : ℕ) : finiteBound (4 * a + 2) = 3 ^ (a + 1) := by
  unfold finiteBound
  rw [show 4 * a + 2 - 1 = 4 * a + 1 by omega, show (4 * a + 1) / 4 = a by omega,
    show (4 * a + 1) % 4 = 1 by omega]
  ring

theorem finiteBound_add_three (a : ℕ) : finiteBound (4 * a + 3) = 4 * 3 ^ a := by
  unfold finiteBound
  rw [show 4 * a + 3 - 1 = 4 * a + 2 by omega, show (4 * a + 2) / 4 = a by omega,
    show (4 * a + 2) % 4 = 2 by omega]
  ring

theorem finiteBound_add_four (a : ℕ) : finiteBound (4 * a + 4) = 5 * 3 ^ a := by
  unfold finiteBound
  rw [show 4 * a + 4 - 1 = 4 * a + 3 by omega, show (4 * a + 3) / 4 = a by omega,
    show (4 * a + 3) % 4 = 3 by omega]
  ring

/-! ### The real form `4 × 3^{(n-3)/4}` -/

theorem le_mul_rpow_of_pow_four {x t : ℝ} (hx : 0 ≤ x)
    (h : x ^ 4 ≤ 256 * (3 : ℝ) ^ (4 * t)) : x ≤ 4 * (3 : ℝ) ^ t := by
  have h3 : (0 : ℝ) ≤ 3 := by norm_num
  refine (pow_le_pow_iff_left₀ hx (by positivity) (by norm_num : (4 : ℕ) ≠ 0)).mp ?_
  rw [mul_pow, ← Real.rpow_natCast ((3 : ℝ) ^ t) 4, ← Real.rpow_mul h3]
  push_cast
  rw [mul_comm t 4, show (4 : ℝ) ^ 4 = 256 by norm_num]
  exact h

/-- `finiteBound n ≤ 4 × 3^{(n-3)/4}` for `n ≥ 1`: the residues give
    `2, 3, 4, 5 ≤ 4 × 3^{-1/2}, 4 × 3^{-1/4}, 4, 4 × 3^{1/4}`. -/
theorem finiteBound_le_real (n : ℕ) (hn : 1 ≤ n) :
    (finiteBound n : ℝ) ≤ 4 * (3 : ℝ) ^ (((n : ℝ) - 3) / 4) := by
  obtain ⟨a, r, hr, rfl⟩ : ∃ a r, r < 4 ∧ n = 4 * a + r + 1 :=
    ⟨(n - 1) / 4, (n - 1) % 4, Nat.mod_lt _ (by norm_num), by omega⟩
  have h3 : (0 : ℝ) < 3 := by norm_num
  have key : (((4 * a + r + 1 : ℕ) : ℝ) - 3) / 4 = (a : ℝ) + ((r : ℝ) - 2) / 4 := by
    push_cast
    ring
  rw [key, Real.rpow_add h3, Real.rpow_natCast]
  unfold finiteBound
  rw [show 4 * a + r + 1 - 1 = 4 * a + r by omega, show (4 * a + r) / 4 = a by omega,
    show (4 * a + r) % 4 = r by omega]
  push_cast
  rw [mul_comm (4 : ℝ), mul_assoc]
  refine mul_le_mul_of_nonneg_left ?_ (by positivity)
  have hexp : (4 : ℝ) * (((r : ℝ) - 2) / 4) = (((r : ℤ) - 2 : ℤ) : ℝ) := by
    push_cast
    ring
  rw [mul_comm]
  refine le_mul_rpow_of_pow_four (by positivity) ?_
  rw [hexp, Real.rpow_intCast]
  interval_cases r <;> norm_num

/-- **Corollary `cor:finite`**: `S(n) ≤ 4 × 3^{(n-3)/4}` for `n ≥ 1`. -/
theorem stabRankSub_symSpace_le_real_of (hlift : LiftStep) (n : ℕ) (hn : 1 ≤ n) :
    (stabRankSub 2 (symSpace n) : ℝ) ≤ 4 * (3 : ℝ) ^ (((n : ℝ) - 3) / 4) :=
  le_trans (Nat.cast_le.mpr (stabRankSub_symSpace_le_finiteBound_of hlift n hn))
    (finiteBound_le_real n hn)

/-- Every symmetric vector on `n ≥ 1` qubits has rank at most `4 × 3^{(n-3)/4}`
    (Corollary `cor:csym`, the rank bounds). -/
theorem stabRankP_le_real_of (hlift : LiftStep) {n : ℕ} (hn : 1 ≤ n) {ψ : Fin (2 ^ n) → ℂ}
    (hψ : ψ ∈ symSpace n) : (stabRankP 2 ψ : ℝ) ≤ 4 * (3 : ℝ) ^ (((n : ℝ) - 3) / 4) :=
  le_trans (Nat.cast_le.mpr (stabRankP_le_finiteBound_of hlift hn hψ)) (finiteBound_le_real n hn)

end StabRank
