/-
**The weight-parity corollary of the symmetry lemma** (the last clause of
card S0316): every term of every optimal decomposition of the Dicke vector
`δ_{n,k}` is supported on the strings of Hamming weight `≡ k (mod 2)`
(`dicke_terms_parity`).

`Z^{⊗n} = Z^{1^n}` acts on `|x⟩` by `(-1)^|x|`, so `(-1)^k Z^{⊗n}` is a
Hermitian Pauli symmetry of `δ_{n,k}` (`pauliVec_one_dickeVec`). By the
symmetry lemma with the sign of the target (`symmetry_terms_eq`) every
term `s` of an optimal decomposition satisfies `(-1)^k Z^{⊗n} s = s`,
which says that `s` vanishes off the strings of weight `≡ k (mod 2)`.
-/
import Dicke.Sym.Block

namespace StabRank

open Stabilizer

/-- `⟨1^n, x⟩ = |x|`. -/
theorem zdot_one {n : ℕ} (x : Fin n → ZMod 2) : zdot (fun _ => 1) x = hammingWeight x := by
  unfold zdot hammingWeight
  exact Finset.sum_congr rfl fun i _ => by rw [zmod2_val_one, one_mul]

theorem dickeVec_apply' (n k : ℕ) (x : Fin n → ZMod 2) :
    dickeVec n k ((digitsP 2 n).symm x) = if hammingWeight x = k then 1 else 0 := by
  simp [dickeVec]

/-- `Z^{⊗n} δ_{n,k} = (-1)^k δ_{n,k}`. -/
theorem pauliVec_one_dickeVec (n k : ℕ) :
    pauliVec 0 (fun _ => 1) (dickeVec n k) = ((-1 : ℂ) ^ k) • dickeVec n k := by
  apply pauliVec_zero_eq_smul_of_support
  intro x hx
  rw [dickeVec_apply'] at hx
  rw [zdot_one]
  split_ifs at hx with h
  · rw [h]
  · exact absurd rfl hx

/-- **Weight parity of the terms.** Every term `s` of every optimal
    decomposition of `δ_{n,k}` into stabilizer states vanishes at every
    string whose Hamming weight is not `≡ k (mod 2)`. -/
theorem dicke_terms_parity (n k : ℕ) (S : Finset (Fin (2 ^ n) → ℂ)) (hS : ∀ σ ∈ S, IsStabP 2 σ)
    (hspan : dickeVec n k ∈ Submodule.span ℂ (S : Set (Fin (2 ^ n) → ℂ)))
    (hopt : S.card = stabRankP 2 (dickeVec n k)) :
    ∀ s ∈ S, ∀ x : Fin n → ZMod 2, s ((digitsP 2 n).symm x) ≠ 0 →
      hammingWeight x % 2 = k % 2 := by
  intro s hs x hx
  have hsq : ((-1 : ℂ) ^ k) * (-1) ^ k = 1 := by
    rw [← mul_pow]
    simp
  have hμ : IsHermPauli (n := n) 0 (fun _ => (1 : ZMod 2)) ((-1 : ℂ) ^ k) := by
    unfold IsHermPauli
    rw [zdot_zero_right, pow_zero, mul_one, sq, hsq]
  have hδ : ((-1 : ℂ) ^ k) • pauliVec 0 (fun _ => 1) (dickeVec n k) = dickeVec n k := by
    rw [pauliVec_one_dickeVec, smul_smul, hsq, one_smul]
  have h := symmetry_terms_eq hμ hδ S hS hspan hopt s hs
  have h' := congrFun h ((digitsP 2 n).symm x)
  rw [Pi.smul_apply, pauliVec_zero_apply, zdot_one, smul_eq_mul] at h'
  have h2 : ((-1 : ℂ) ^ (k + hammingWeight x) - 1) * s ((digitsP 2 n).symm x) = 0 := by
    rw [pow_add]
    linear_combination h'
  rcases mul_eq_zero.mp h2 with h3 | h3
  · have h4 : ((-1 : ℂ) ^ (k + hammingWeight x)) = 1 := by linear_combination h3
    obtain ⟨m, hm⟩ := (neg_one_pow_eq_one_iff_even (by norm_num)).mp h4
    omega
  · exact absurd h3 hx

end StabRank
