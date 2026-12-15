import Projector.Karatsuba
noncomputable section
namespace Projector
open Finset
variable {K : Type} [Field K] [Algebra Bit K]

/-- Polynomial basis with the constant coefficient functional. -/
structure PolynomialBasis (outBit : K →ₗ[Bit] Bit) where
  X : K
  relation : X^8 = X^4 + X^3 + X + 1
  coord : ∀ i : ℕ, i < 8 → outBit (X^i) = if i = 0 then 1 else 0

def moment : ℕ → Bit
  | 0 => 1
  | 1 | 2 | 3 | 4 | 5 | 6 | 7 => 0
  | n+8 => moment (n+4) + moment (n+3) + moment (n+1) + moment n

def support4 : Fin 4 → Finset ℕ := ![{0},{2,3},{3,4,5,6},{1,3,4,5,6}]

set_option maxHeartbeats 8000000 in
set_option maxRecDepth 8192 in
theorem finite_moments : ∀ i j k : Fin 4,
    (∑ a ∈ support4 i, ∑ b ∈ support4 j, ∑ c ∈ support4 k, moment (a+b+c)) =
    if i = j ∧ j = k then 1 else 0 := by
  decide +kernel

variable {outBit : K →ₗ[Bit] Bit}
lemma moment_correct (D : PolynomialBasis outBit) (n : ℕ) :
    outBit (D.X^n) = moment n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases hn : n < 8
    · rw [D.coord n hn]
      interval_cases n <;> rfl
    obtain ⟨m,rfl⟩ := Nat.exists_eq_add_of_le (le_of_not_gt hn)
    rw [add_comm 8 m,moment,pow_add,D.relation,mul_add,mul_add,mul_add,
      mul_one,← pow_add,← pow_add,show D.X^m*D.X = D.X^(m+1) from (pow_succ _ _).symm]
    simp only [map_add,ih (m+4) (by omega),ih (m+3) (by omega),
      ih (m+1) (by omega),ih m (by omega)]

def diagonal_of_basis (D : PolynomialBasis outBit) : Diagonal outBit where
  e := fun i => ∑ a ∈ support4 i, D.X^a
  valid := by
    intro i j k
    rw [if_congr (show (i = j ∧ j = k) ↔ (k = j ∧ j = i) by grind) rfl rfl,← finite_moments k j i]
    · simp only [sum_mul,mul_sum,map_sum,← pow_add,moment_correct D]
      apply sum_congr rfl
      intro c _
      apply sum_congr rfl
      intro b _
      apply sum_congr rfl
      intro a _
      rw [show a+b+c = c+b+a by omega]


end Projector
