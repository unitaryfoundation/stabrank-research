/-
The bridge between the two magic states: `|T⟩ = |0⟩ + ω|1⟩` (`magicT`) and
the library's H-type state `|H⟩ = cos(π/8)|0⟩ + sin(π/8)|1⟩` (`hVec`) are
related by the one-qubit Clifford word `H S H` (and back by `H S³ H`), so
their tensor powers have the same stabilizer rank:

  `stabRankP_hVec_eq_magicT : stabRankP 2 (hVec m) = stabRankP 2 (magicT m)`.

A product vector on `m` wires with a possibly different one-qubit amplitude
on each wire is `mixVec g`, `g : Fin m → ZMod 2 → ℂ`; `powVecP 2 f m` is the
constant case. A one-wire gate acts on a product vector factor by factor
(`had_mixVec`, `sgate_mixVec`), with `hadAmp f = f 0 + (-1)^u f 1` and
`sAmp k f = i^(k u) f u` the one-qubit actions of `√2 H` and `S^k`. The two
amplitude identities are

  `hadAmp (sAmp 1 (hadAmp tAmp)) = cTH • hAmp1`,
  `hadAmp (sAmp 3 (hadAmp hAmp1)) = cHT • tAmp`,

with nonzero scalars `cTH`, `cHT`; `stabRankP_powVecP_le_of_word` converts
the wires one at a time (`convVec m j` has the first `j` wires converted) and
gives the rank inequality in each direction.

`dicke_transfer_h` is the transfer theorem with the H-type right-hand side,
`stabRankP 2 (dickeVec n k) ≤ stabRankP 2 (hVec (4 * (n - hBits n)))`, and
`dicke_3_transfer_h` checks that it composes with the public bound
`qubit_h_m4_stabRankP_le_four`.
-/
import Dicke.TransferCount
import LeanProofs.QubitProjection
import LeanProofs.QubitHStabRank

namespace StabRank

open Stabilizer

/-! ### Product vectors with a different amplitude on each wire -/

/-- `mixVec g = ⊗_i g i`, on digit strings. -/
noncomputable def mixVec {m : ℕ} (g : Fin m → ZMod 2 → ℂ) : Fin (2 ^ m) → ℂ :=
  fun idx => ∏ i, g i (digitsP 2 m idx i)

theorem mixVec_apply {m : ℕ} (g : Fin m → ZMod 2 → ℂ) (x : Fin m → ZMod 2) :
    mixVec g ((digitsP 2 m).symm x) = ∏ i, g i (x i) := by
  simp [mixVec]

theorem powVecP_eq_mixVec (f : ZMod 2 → ℂ) (m : ℕ) : powVecP 2 f m = mixVec (fun _ => f) := rfl

/-- The one-qubit action of `√2 H`. -/
noncomputable def hadAmp (f : ZMod 2 → ℂ) : ZMod 2 → ℂ := fun u => f 0 + (-1) ^ u.val * f 1

/-- The one-qubit action of `S^k`. -/
noncomputable def sAmp (k : ℕ) (f : ZMod 2 → ℂ) : ZMod 2 → ℂ := fun u => zeta 2 ^ (k * u.val) * f u

theorem update_apply_fun {m : ℕ} (g : Fin m → ZMod 2 → ℂ) (i : Fin m) (f : ZMod 2 → ℂ)
    (x : Fin m → ZMod 2) (j : Fin m) :
    Function.update g i f j (x j) = Function.update (fun j => g j (x j)) i (f (x i)) j := by
  by_cases h : j = i
  · subst h
    simp
  · simp [h]

theorem apply_update_fun {m : ℕ} (g : Fin m → ZMod 2 → ℂ) (i : Fin m) (a : ZMod 2)
    (x : Fin m → ZMod 2) (j : Fin m) :
    g j (Function.update x i a j) = Function.update (fun j => g j (x j)) i (g i a) j := by
  by_cases h : j = i
  · subst h
    simp
  · simp [h]

/-- `∏_j (update g i f) j (x j) = f (x i) * ∏_{j ≠ i} g j (x j)`. -/
theorem prod_update_fun {m : ℕ} (g : Fin m → ZMod 2 → ℂ) (i : Fin m) (f : ZMod 2 → ℂ)
    (x : Fin m → ZMod 2) :
    ∏ j, Function.update g i f j (x j) = f (x i) * ∏ j ∈ Finset.univ.erase i, g j (x j) := by
  simp_rw [update_apply_fun g i f x]
  rw [Finset.prod_update_of_mem (Finset.mem_univ i), Finset.sdiff_singleton_eq_erase]

theorem prod_apply_update {m : ℕ} (g : Fin m → ZMod 2 → ℂ) (i : Fin m) (a : ZMod 2)
    (x : Fin m → ZMod 2) :
    ∏ j, g j (Function.update x i a j) = g i a * ∏ j ∈ Finset.univ.erase i, g j (x j) := by
  simp_rw [apply_update_fun g i a x]
  rw [Finset.prod_update_of_mem (Finset.mem_univ i), Finset.sdiff_singleton_eq_erase]

theorem prod_eq_mul_prod_erase {m : ℕ} (g : Fin m → ZMod 2 → ℂ) (i : Fin m)
    (x : Fin m → ZMod 2) :
    ∏ j, g j (x j) = g i (x i) * ∏ j ∈ Finset.univ.erase i, g j (x j) :=
  (Finset.mul_prod_erase Finset.univ (fun j => g j (x j)) (Finset.mem_univ i)).symm

/-- `√2 H` on wire `i` acts on the factor `g i`. -/
theorem had_mixVec {m : ℕ} (i : Fin (m + 1)) (g : Fin (m + 1) → ZMod 2 → ℂ) :
    had i (mixVec g) = mixVec (Function.update g i (hadAmp (g i))) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [had_apply, mixVec_apply, mixVec_apply, mixVec_apply, prod_update_fun, prod_apply_update,
    prod_apply_update]
  unfold hadAmp
  ring

/-- `S^k` on wire `i` acts on the factor `g i`. -/
theorem sgate_mixVec {m : ℕ} (i : Fin m) (k : ℕ) (g : Fin m → ZMod 2 → ℂ) :
    sgate i k (mixVec g) = mixVec (Function.update g i (sAmp k (g i))) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 m).symm.surjective idx
  rw [sgate_apply, mixVec_apply, mixVec_apply, prod_update_fun, prod_eq_mul_prod_erase g i]
  unfold sAmp
  ring

theorem mixVec_update_smul {m : ℕ} (g : Fin m → ZMod 2 → ℂ) (i : Fin m) (c : ℂ)
    (f : ZMod 2 → ℂ) :
    mixVec (Function.update g i (c • f)) = c • mixVec (Function.update g i f) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 m).symm.surjective idx
  rw [Pi.smul_apply, mixVec_apply, mixVec_apply, prod_update_fun, prod_update_fun]
  simp only [Pi.smul_apply, smul_eq_mul]
  ring

/-! ### One wire: the word `H S^k H` -/

/-- Converting one wire: if the one-qubit word `√2 H ∘ S^k ∘ √2 H` sends the
    amplitude `f` to `c • f'` with `c ≠ 0`, then replacing a factor `f` of a
    product vector by `f'` does not increase the rank. -/
theorem stabRankP_mixVec_update_le {m : ℕ} (i : Fin (m + 1)) (g : Fin (m + 1) → ZMod 2 → ℂ)
    {f f' : ZMod 2 → ℂ} {k : ℕ} {c : ℂ} (hc : c ≠ 0) (hw : hadAmp (sAmp k (hadAmp f)) = c • f')
    (hg : g i = f) :
    stabRankP 2 (mixVec (Function.update g i f')) ≤ stabRankP 2 (mixVec g) := by
  have h : had i (sgate i k (had i (mixVec g))) = c • mixVec (Function.update g i f') := by
    rw [had_mixVec, sgate_mixVec, had_mixVec]
    simp only [Function.update_self, Function.update_idem]
    rw [hg, hw, mixVec_update_smul]
  rw [← stabRankP_smul _ hc, ← h]
  exact le_trans (stabRankP_had_le _ _)
    (le_trans (stabRankP_sgate_le _ _ _) (stabRankP_had_le _ _))

/-- The product vector with the first `j` wires holding `f'` and the rest `f`. -/
noncomputable def convVec (f f' : ZMod 2 → ℂ) (m j : ℕ) : Fin (2 ^ m) → ℂ :=
  mixVec (fun i : Fin m => if i.val < j then f' else f)

theorem convVec_zero (f f' : ZMod 2 → ℂ) (m : ℕ) : convVec f f' m 0 = powVecP 2 f m := by
  unfold convVec
  rw [powVecP_eq_mixVec]
  exact congrArg mixVec (funext fun i => by simp)

theorem convVec_top (f f' : ZMod 2 → ℂ) (m : ℕ) : convVec f f' m m = powVecP 2 f' m := by
  unfold convVec
  rw [powVecP_eq_mixVec]
  exact congrArg mixVec (funext fun i => by simp [i.isLt])

theorem convVec_succ (f f' : ZMod 2 → ℂ) (m j : ℕ) (hj : j < m) :
    convVec f f' m (j + 1)
      = mixVec (Function.update (fun i : Fin m => if i.val < j then f' else f) ⟨j, hj⟩ f') := by
  unfold convVec
  congr 1
  funext i
  by_cases h : i = ⟨j, hj⟩
  · subst h
    simp
  · have h' : i.val ≠ j := fun e => h (Fin.ext e)
    rw [Function.update_of_ne h]
    by_cases hlt : i.val < j
    · simp [hlt, Nat.lt_succ_of_lt hlt]
    · have : ¬ i.val < j + 1 := fun e => h' (Nat.lt_succ_iff.mp e |>.antisymm (Nat.le_of_not_lt hlt))
      simp [hlt, this]

/-- **Converting every wire.** -/
theorem stabRankP_powVecP_le_of_word {f f' : ZMod 2 → ℂ} {k : ℕ} {c : ℂ} (hc : c ≠ 0)
    (hw : hadAmp (sAmp k (hadAmp f)) = c • f') (m : ℕ) :
    stabRankP 2 (powVecP 2 f' m) ≤ stabRankP 2 (powVecP 2 f m) := by
  cases m with
  | zero =>
    have : powVecP 2 f' 0 = powVecP 2 f 0 := by
      funext idx
      simp [powVecP]
    rw [this]
  | succ m =>
    have key : ∀ j, j ≤ m + 1 → stabRankP 2 (convVec f f' (m + 1) j)
        ≤ stabRankP 2 (powVecP 2 f (m + 1)) := by
      intro j
      induction j with
      | zero =>
        intro _
        rw [convVec_zero]
      | succ j ih =>
        intro hj
        have hj' : j < m + 1 := hj
        refine le_trans ?_ (ih (Nat.le_of_lt hj'))
        rw [convVec_succ f f' (m + 1) j hj']
        exact stabRankP_mixVec_update_le ⟨j, hj'⟩ _ hc hw (by simp)
    have := key (m + 1) le_rfl
    rwa [convVec_top] at this

/-! ### The two amplitude identities -/

theorem omega8_eq : omega8 = (Real.sqrt 2 : ℂ) / 2 * (1 + Complex.I) := exp_pi_div_four_mul_I

/-- The scalar in `H S H |T⟩ = cTH |H⟩`. -/
noncomputable def cTH : ℂ := ((1 + (Real.sqrt 2 : ℂ)) + Complex.I) / (cH : ℂ)

/-- The scalar in `H S³ H |H⟩ = cHT |T⟩`. -/
noncomputable def cHT : ℂ := ((cH : ℂ) + sH) - Complex.I * ((cH : ℂ) - sH)

theorem cTH_ne_zero : cTH ≠ 0 := by
  unfold cTH
  refine div_ne_zero ?_ cH_ne_zero
  intro h
  have := congrArg Complex.im h
  simp at this

theorem cHT_ne_zero : cHT ≠ 0 := by
  intro h
  have h2 : cHT * (((cH : ℂ) + sH) + Complex.I * ((cH : ℂ) - sH)) = 2 := by
    unfold cHT
    linear_combination (2 : ℂ) * cH_sq + 2 * sH_sq - ((cH : ℂ) - sH) ^ 2 * Complex.I_sq
  rw [h, zero_mul] at h2
  exact two_ne_zero h2.symm

theorem word_tAmp_zero :
    hadAmp (sAmp 1 (hadAmp tAmp)) 0 = (1 + (Real.sqrt 2 : ℂ)) + Complex.I := by
  simp only [hadAmp, sAmp, tAmp, zmod2_val_zero, zmod2_val_one, mul_zero, mul_one, pow_zero,
    pow_one, one_mul, zeta_two]
  rw [omega8_eq]
  linear_combination (-(Real.sqrt 2 : ℂ) / 2) * Complex.I_sq

theorem word_tAmp_one :
    hadAmp (sAmp 1 (hadAmp tAmp)) 1 * (cH : ℂ) = ((1 + (Real.sqrt 2 : ℂ)) + Complex.I) * sH := by
  simp only [hadAmp, sAmp, tAmp, zmod2_val_zero, zmod2_val_one, mul_zero, mul_one, pow_zero,
    pow_one, one_mul, zeta_two]
  rw [omega8_eq, cH_eq]
  linear_combination ((sH : ℂ) * ((Real.sqrt 2 : ℂ) ^ 2 / 2 + (Real.sqrt 2 : ℂ) / 2)) * Complex.I_sq
    + ((sH : ℂ) * Complex.I) * sqrt2_sq_c

/-- `√2 H ∘ S ∘ √2 H` sends `|0⟩ + ω|1⟩` to `cTH (cos(π/8)|0⟩ + sin(π/8)|1⟩)`. -/
theorem word_tAmp : hadAmp (sAmp 1 (hadAmp tAmp)) = cTH • hAmp1 := by
  have hc := cH_ne_zero
  funext u
  rcases zmod2_cases u with rfl | rfl
  · rw [word_tAmp_zero]
    simp only [Pi.smul_apply, smul_eq_mul, hAmp1, if_true, cTH]
    rw [div_mul_cancel₀ _ hc]
  · have h := word_tAmp_one
    simp only [Pi.smul_apply, smul_eq_mul, hAmp1, one_ne_zero, if_false, cTH]
    rw [div_mul_eq_mul_div, eq_div_iff hc]
    exact h

theorem word_hAmp1_zero : hadAmp (sAmp 3 (hadAmp hAmp1)) 0 = cHT := by
  simp only [hadAmp, sAmp, hAmp1, zmod2_val_zero, zmod2_val_one, mul_zero, mul_one, pow_zero,
    pow_one, one_mul, zeta_two, cHT, if_true, one_ne_zero, if_false]
  linear_combination (Complex.I * ((cH : ℂ) - sH)) * Complex.I_sq

theorem word_hAmp1_one : hadAmp (sAmp 3 (hadAmp hAmp1)) 1 = cHT * omega8 := by
  simp only [hadAmp, sAmp, hAmp1, zmod2_val_zero, zmod2_val_one, mul_zero, mul_one, pow_zero,
    pow_one, one_mul, zeta_two, cHT, if_true, one_ne_zero, if_false]
  rw [omega8_eq, cH_eq]
  linear_combination ((sH : ℂ) * (-(Real.sqrt 2 : ℂ) * Complex.I + (Real.sqrt 2 : ℂ) ^ 2 / 2))
    * Complex.I_sq + (-(sH : ℂ)) * sqrt2_sq_c

/-- `√2 H ∘ S³ ∘ √2 H` sends `cos(π/8)|0⟩ + sin(π/8)|1⟩` to `cHT (|0⟩ + ω|1⟩)`. -/
theorem word_hAmp1 : hadAmp (sAmp 3 (hadAmp hAmp1)) = cHT • tAmp := by
  funext u
  rcases zmod2_cases u with rfl | rfl
  · rw [word_hAmp1_zero]
    simp [tAmp]
  · rw [word_hAmp1_one]
    simp [tAmp, zmod2_val_one]

/-! ### The bridge -/

theorem stabRankP_hVec_le_magicT (m : ℕ) : stabRankP 2 (hVec m) ≤ stabRankP 2 (magicT m) :=
  stabRankP_powVecP_le_of_word cTH_ne_zero word_tAmp m

theorem stabRankP_magicT_le_hVec (m : ℕ) : stabRankP 2 (magicT m) ≤ stabRankP 2 (hVec m) :=
  stabRankP_powVecP_le_of_word cHT_ne_zero word_hAmp1 m

/-- **The two magic states have the same rank in every tensor power.** -/
theorem stabRankP_hVec_eq_magicT (m : ℕ) : stabRankP 2 (hVec m) = stabRankP 2 (magicT m) :=
  le_antisymm (stabRankP_hVec_le_magicT m) (stabRankP_magicT_le_hVec m)

/-- **The transfer theorem with the H-type right-hand side.** -/
theorem dicke_transfer_h (n k : ℕ) (hk : k ≤ n) :
    stabRankP 2 (dickeVec n k) ≤ stabRankP 2 (hVec (4 * (n - hBits n))) := by
  rw [stabRankP_hVec_eq_magicT]
  exact dicke_transfer n k hk

/-- Composition check with the public bound `χ(|H⟩^{⊗4}) ≤ 4`. -/
theorem dicke_3_transfer_h (k : ℕ) (hk : k ≤ 3) : stabRankP 2 (dickeVec 3 k) ≤ 4 := by
  have h := dicke_transfer_h 3 k hk
  have e : 4 * (3 - hBits 3) = 4 := by decide
  rw [e] at h
  exact le_trans h qubit_h_m4_stabRankP_le_four

end StabRank
