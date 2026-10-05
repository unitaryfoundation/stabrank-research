/-
**The lifting theorem, part 1: the product vectors `φ_z^{⊗n}` and the
symmetric subspace** (Section 3.1 of the paper, conventions of Appendix A).

The vectors and the subspace are those of `Dicke.Span.Sym`: `phiPow z n` is
`φ_z^{⊗n}` with `φ_z = |0⟩ + z |1⟩`, the vector with amplitude `z^{|x|}` at
the string `x`, and `symSpace n` is the symmetric subspace `Sym_n`, the span
of the layer indicators `δ_{n,k} = dickeVec n k`. This module adds what the
lift needs: the expansion `Σ_{k ≤ n} z^k δ_{n,k}` summed over
`Finset.range (n + 1)` (`phiPow_eq_sum_range`), the factorization over a
split of the qubits (`phiPow_add`), the slices along the last qubit,
`z^a φ_z^{⊗n}` (`sliceP_phiPow`), and the membership criterion over all
`k : ℕ` (`symSpace_le_iff_nat`).

The coefficient comparison of the proof of Theorem `thm:lift` is
`symSub_le_of_forall_phiPow_mem` (the name dates from a local copy `symSub`
of `Sym_n`, merged into `symSpace`): if `φ_z^{⊗n}` lies in a subspace `V`
for every `z : ℂ`, then so does every `δ_{n,k}`, hence `Sym_n ≤ V`. It is
proved through a linear functional `f` vanishing on `V`: the scalar
polynomial `Σ_k f(δ_{n,k}) X^k` vanishes on all of `ℂ`, so every
coefficient is zero (`mem_of_forall_sum_pow_smul_mem`).
-/
import Dicke.Span.Sym
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Algebra.Polynomial.Roots

namespace StabRank.Lift

open Stabilizer

/-! ### `φ_z^{⊗n}` -/

theorem phiPow_apply_symm (z : ℂ) (n : ℕ) (x : Fin n → ZMod 2) :
    phiPow z n ((digitsP 2 n).symm x) = z ^ hammingWeight x := by
  rw [phiPow_apply, Equiv.apply_symm_apply]

/-- `φ_z^{⊗n} = Σ_{k ≤ n} z^k δ_{n,k}`, summed over `Finset.range (n + 1)`. -/
theorem phiPow_eq_sum_range (z : ℂ) (n : ℕ) :
    phiPow z n = ∑ k ∈ Finset.range (n + 1), z ^ k • dickeVec n k := by
  funext idx
  rw [phiPow_apply]
  simp only [Finset.sum_apply, Pi.smul_apply, dickeVec, smul_eq_mul, mul_ite, mul_one, mul_zero]
  rw [Finset.sum_ite_eq, if_pos]
  exact Finset.mem_range.mpr (Nat.lt_succ_of_le (hammingWeight_le _))

/-- `φ_z^{⊗(n + m)} = φ_z^{⊗n} ⊗ φ_z^{⊗m}`. -/
theorem phiPow_add (z : ℂ) (n m : ℕ) :
    phiPow z (n + m) = tensorP 2 (phiPow z n) (phiPow z m) := by
  funext idx
  simp only [tensorP, phiPow_apply, Equiv.apply_symm_apply]
  rw [hammingWeight_split, pow_add]

/-- The slice of `φ_z^{⊗(n+1)}` at last digit `a` is `z^a φ_z^{⊗n}`. -/
theorem sliceP_phiPow (z : ℂ) (n : ℕ) (a : ZMod 2) :
    sliceP 2 (phiPow z (n + 1)) a = z ^ a.val • phiPow z n := by
  funext idx
  simp only [sliceP, phiPow_apply, Equiv.apply_symm_apply, hammingWeight_snoc, Pi.smul_apply,
    smul_eq_mul, pow_add]
  ring

theorem phiPow_one_apply (z : ℂ) (a : ZMod 2) :
    phiPow z 1 ((digitsP 2 1).symm fun _ => a) = z ^ a.val := by
  rw [phiPow_apply_symm]
  simp [hammingWeight]

/-! ### The symmetric subspace -/

/-- `Sym_n ≤ V` iff every layer indicator `δ_{n,k}`, `k : ℕ`, lies in `V`
    (those with `k > n` are zero). -/
theorem symSpace_le_iff_nat {n : ℕ} {V : Submodule ℂ (Fin (2 ^ n) → ℂ)} :
    symSpace n ≤ V ↔ ∀ k : ℕ, dickeVec n k ∈ V := by
  constructor
  · intro h k
    exact h (dickeVec_mem_symSpace n k)
  · intro h
    rw [symSpace_le_iff]
    intro k
    exact h k.val

/-! ### Coefficient comparison -/


/-- If `Σ_{k ≤ n} z^k d_k ∈ V` for every `z : ℂ`, then every `d_k ∈ V`. -/
theorem mem_of_forall_sum_pow_smul_mem {E : Type*} [AddCommGroup E] [Module ℂ E]
    (V : Submodule ℂ E) (n : ℕ) (d : ℕ → E)
    (h : ∀ z : ℂ, (∑ k ∈ Finset.range (n + 1), z ^ k • d k) ∈ V) {k : ℕ} (hk : k < n + 1) :
    d k ∈ V := by
  by_contra hx
  obtain ⟨f, hf, hfV⟩ := V.exists_dual_map_eq_bot_of_notMem hx inferInstance
  have hfz : ∀ z : ℂ, ∑ j ∈ Finset.range (n + 1), f (d j) * z ^ j = 0 := by
    intro z
    have hmem : f (∑ j ∈ Finset.range (n + 1), z ^ j • d j) ∈ V.map f :=
      Submodule.mem_map_of_mem (h z)
    rw [hfV, Submodule.mem_bot, map_sum] at hmem
    simp only [map_smul, smul_eq_mul] at hmem
    rw [← hmem]
    exact Finset.sum_congr rfl fun j _ => mul_comm _ _
  set P : Polynomial ℂ := ∑ j ∈ Finset.range (n + 1), Polynomial.C (f (d j)) * Polynomial.X ^ j
    with hPdef
  have hP : P = 0 := by
    apply Polynomial.funext
    intro z
    simp only [hPdef, Polynomial.eval_finset_sum, Polynomial.eval_mul, Polynomial.eval_C,
      Polynomial.eval_pow, Polynomial.eval_X, Polynomial.eval_zero]
    exact hfz z
  have hcoeff : P.coeff k = f (d k) := by
    simp only [hPdef, Polynomial.finset_sum_coeff, Polynomial.coeff_C_mul_X_pow]
    rw [Finset.sum_ite_eq, if_pos (Finset.mem_range.mpr hk)]
  rw [hP, Polynomial.coeff_zero] at hcoeff
  exact hf hcoeff.symm

/-- **Coefficient comparison for `Sym_n`**: if `φ_z^{⊗n} ∈ V` for every
    `z : ℂ`, then `Sym_n ≤ V`. -/
theorem symSub_le_of_forall_phiPow_mem {n : ℕ} {V : Submodule ℂ (Fin (2 ^ n) → ℂ)}
    (h : ∀ z : ℂ, phiPow z n ∈ V) : symSpace n ≤ V := by
  rw [symSpace_le_iff_nat]
  intro k
  by_cases hk : k < n + 1
  · exact mem_of_forall_sum_pow_smul_mem V n (dickeVec n)
      (fun z => by rw [← phiPow_eq_sum_range]; exact h z) hk
  · rw [dickeVec_eq_zero_of_lt (by omega)]
    exact V.zero_mem

end StabRank.Lift
