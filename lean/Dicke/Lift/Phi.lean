/-
**The lifting theorem, part 1: the product vectors `φ_z^{⊗n}` and the
symmetric subspace** (Section 3.1 of the paper, conventions of Appendix A).

`phiPow z n` is `φ_z^{⊗n}` with `φ_z = |0⟩ + z |1⟩`, the vector with
amplitude `z^{|x|}` at the string `x`; it is `Σ_k z^k δ_{n,k}` with
`δ_{n,k} = dickeVec n k` (`phiPow_eq_sum`), it factors over a split of the
qubits (`phiPow_add`), and its slices along the last qubit are
`z^a φ_z^{⊗n}` (`sliceP_phiPow`). `symSub n` is the symmetric subspace
`Sym_n`, the span of the layer indicators `δ_{n,k}`.

The coefficient comparison of the proof of Theorem `thm:lift` is
`symSub_le_of_forall_phiPow_mem`: if `φ_z^{⊗n}` lies in a subspace `V` for
every `z : ℂ`, then so does every `δ_{n,k}`, hence `Sym_n ≤ V`. It is proved
through a linear functional `f` vanishing on `V`: the scalar polynomial
`Σ_k f(δ_{n,k}) X^k` vanishes on all of `ℂ`, so every coefficient is zero
(`mem_of_forall_sum_pow_smul_mem`).
-/
import Dicke.W.Pairing
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Algebra.Polynomial.Roots

namespace StabRank.Lift

open Stabilizer

/-! ### `φ_z^{⊗n}` -/

/-- `φ_z^{⊗n}`: the amplitude `z^{|x|}` at the string `x`. -/
noncomputable def phiPow (z : ℂ) (n : ℕ) : Fin (2 ^ n) → ℂ :=
  fun idx => z ^ hammingWeight (digitsP 2 n idx)

theorem phiPow_apply (z : ℂ) (n : ℕ) (x : Fin n → ZMod 2) :
    phiPow z n ((digitsP 2 n).symm x) = z ^ hammingWeight x := by
  simp [phiPow]

theorem zmod2_val_le_one (a : ZMod 2) : a.val ≤ 1 := by
  rcases zmod2_cases a with rfl | rfl <;> decide

theorem hammingWeight_le {n : ℕ} (x : Fin n → ZMod 2) : hammingWeight x ≤ n := by
  unfold hammingWeight
  calc ∑ i, (x i).val ≤ ∑ _i : Fin n, 1 := Finset.sum_le_sum fun i _ => zmod2_val_le_one (x i)
    _ = n := by simp

/-- `δ_{n,k} = 0` for `k > n`. -/
theorem dickeVec_eq_zero_of_lt {n k : ℕ} (h : n < k) : dickeVec n k = 0 := by
  funext idx
  simp only [dickeVec, Pi.zero_apply, ite_eq_right_iff, one_ne_zero, imp_false]
  have := hammingWeight_le (digitsP 2 n idx)
  omega

/-- `φ_z^{⊗n} = Σ_{k ≤ n} z^k δ_{n,k}`. -/
theorem phiPow_eq_sum (z : ℂ) (n : ℕ) :
    phiPow z n = ∑ k ∈ Finset.range (n + 1), z ^ k • dickeVec n k := by
  funext idx
  simp only [phiPow, Finset.sum_apply, Pi.smul_apply, dickeVec, smul_eq_mul, mul_ite, mul_one,
    mul_zero]
  rw [Finset.sum_ite_eq, if_pos]
  exact Finset.mem_range.mpr (Nat.lt_succ_of_le (hammingWeight_le _))

/-- `φ_z^{⊗(n + m)} = φ_z^{⊗n} ⊗ φ_z^{⊗m}`. -/
theorem phiPow_add (z : ℂ) (n m : ℕ) :
    phiPow z (n + m) = tensorP 2 (phiPow z n) (phiPow z m) := by
  funext idx
  simp only [tensorP, phiPow, Equiv.apply_symm_apply]
  rw [hammingWeight_split, pow_add]

/-- The slice of `φ_z^{⊗(n+1)}` at last digit `a` is `z^a φ_z^{⊗n}`. -/
theorem sliceP_phiPow (z : ℂ) (n : ℕ) (a : ZMod 2) :
    sliceP 2 (phiPow z (n + 1)) a = z ^ a.val • phiPow z n := by
  funext idx
  simp only [sliceP, phiPow, Equiv.apply_symm_apply, hammingWeight_snoc, Pi.smul_apply,
    smul_eq_mul, pow_add]
  ring

theorem phiPow_one_apply (z : ℂ) (a : ZMod 2) :
    phiPow z 1 ((digitsP 2 1).symm fun _ => a) = z ^ a.val := by
  rw [phiPow_apply]
  simp [hammingWeight]

/-! ### The symmetric subspace -/

/-- `Sym_n`, the span of the layer indicators `δ_{n,k}` (those with `k > n`
    are zero). -/
noncomputable def symSub (n : ℕ) : Submodule ℂ (Fin (2 ^ n) → ℂ) :=
  Submodule.span ℂ (Set.range fun k : ℕ => dickeVec n k)

theorem dickeVec_mem_symSub (n k : ℕ) : dickeVec n k ∈ symSub n :=
  Submodule.subset_span ⟨k, rfl⟩

theorem phiPow_mem_symSub (z : ℂ) (n : ℕ) : phiPow z n ∈ symSub n := by
  rw [phiPow_eq_sum]
  exact Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _ (dickeVec_mem_symSub n k)

theorem symSub_le_iff {n : ℕ} {V : Submodule ℂ (Fin (2 ^ n) → ℂ)} :
    symSub n ≤ V ↔ ∀ k, dickeVec n k ∈ V := by
  simp [symSub, Submodule.span_le, Set.range_subset_iff]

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
    (h : ∀ z : ℂ, phiPow z n ∈ V) : symSub n ≤ V := by
  rw [symSub_le_iff]
  intro k
  by_cases hk : k < n + 1
  · exact mem_of_forall_sum_pow_smul_mem V n (dickeVec n)
      (fun z => by rw [← phiPow_eq_sum]; exact h z) hk
  · rw [dickeVec_eq_zero_of_lt (by omega)]
    exact V.zero_mem

end StabRank.Lift
