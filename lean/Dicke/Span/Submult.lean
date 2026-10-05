/-
**Proposition `prop:submult`**: `χ(Sym_{a+b}) ≤ χ(Sym_a) χ(Sym_b)`.

A layer indicator on `a + b` qubits splits along the blocks as
`δ_{a+b,k} = Σ_{j + l = k} δ_{a,j} ⊗ δ_{b,l}` (`dickeVec_add_eq_sum`), so
`Sym_{a+b} ⊆ Sym_a ⊗ Sym_b`; if `S` spans `Sym_a` and `T` spans `Sym_b`,
the pairwise products `tensorSetP 2 S T` span `Sym_{a+b}`
(`symSpace_add_le_span_tensorSetP`), are stabilizer states, and number at
most `|S| |T|`.
-/
import Dicke.Span.Sym

namespace StabRank

open Stabilizer

/-- `δ_{a+b,k} = Σ_{j + l = k} δ_{a,j} ⊗ δ_{b,l}`. -/
theorem dickeVec_add_eq_sum (a b k : ℕ) :
    dickeVec (a + b) k = ∑ j ∈ Finset.range (a + 1), ∑ l ∈ Finset.range (b + 1),
      (if j + l = k then (1 : ℂ) else 0) • tensorP 2 (dickeVec a j) (dickeVec b l) := by
  funext idx
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, tensorP_dickeVec_apply]
  simp only [dickeVec, hammingWeight_split]
  have hL := hammingWeight_le (splitLP (digitsP 2 (a + b) idx))
  have hR := hammingWeight_le (splitRP (digitsP 2 (a + b) idx))
  rw [Finset.sum_eq_single (hammingWeight (splitLP (digitsP 2 (a + b) idx)))]
  · rw [Finset.sum_eq_single (hammingWeight (splitRP (digitsP 2 (a + b) idx)))]
    · simp
    · intro l _ hl
      simp [Ne.symm hl]
    · intro h
      exact absurd (Finset.mem_range.mpr (Nat.lt_succ_of_le hR)) h
  · intro j _ hj
    simp [Ne.symm hj]
  · intro h
    exact absurd (Finset.mem_range.mpr (Nat.lt_succ_of_le hL)) h

/-- `Sym_{a+b} ⊆ span (S ⊗ T)` when `S` spans `Sym_a` and `T` spans `Sym_b`. -/
theorem symSpace_add_le_span_tensorSetP {a b : ℕ} {S : Finset (Fin (2 ^ a) → ℂ)}
    {T : Finset (Fin (2 ^ b) → ℂ)}
    (hS : symSpace a ≤ Submodule.span ℂ (S : Set (Fin (2 ^ a) → ℂ)))
    (hT : symSpace b ≤ Submodule.span ℂ (T : Set (Fin (2 ^ b) → ℂ))) :
    symSpace (a + b) ≤ Submodule.span ℂ (tensorSetP 2 S T : Set (Fin (2 ^ (a + b)) → ℂ)) := by
  rw [symSpace_le_iff]
  intro k
  rw [dickeVec_add_eq_sum]
  refine Submodule.sum_mem _ fun j _ => Submodule.sum_mem _ fun l _ => Submodule.smul_mem _ _ ?_
  exact tensorP_mem_span (hS (dickeVec_mem_symSpace a j)) (hT (dickeVec_mem_symSpace b l))

/-- **Proposition `prop:submult`**: `χ(Sym_{a+b}) ≤ χ(Sym_a) χ(Sym_b)`. -/
theorem stabRankSub_symSpace_add_le (a b : ℕ) :
    stabRankSub 2 (symSpace (a + b)) ≤ stabRankSub 2 (symSpace a) * stabRankSub 2 (symSpace b) := by
  obtain ⟨S, hS, hSstab, hSspan⟩ := exists_span_of_stabRankSub (p := 2) (symSpace a)
  obtain ⟨T, hT, hTstab, hTspan⟩ := exists_span_of_stabRankSub (p := 2) (symSpace b)
  rw [← hS, ← hT]
  exact le_trans (stabRankSub_le_of_span (tensorSetP_isStabP hSstab hTstab)
    (symSpace_add_le_span_tensorSetP hSspan hTspan)) (tensorSetP_card_le S T)

end StabRank
