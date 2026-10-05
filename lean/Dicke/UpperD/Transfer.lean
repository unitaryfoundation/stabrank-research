/-
The upper bound of `thm:upper-d` (the first inequality of `thm:universal`):
for a vector `ψ` on `d` qubits, `q = 2^d`, and `m ≥ 1`,

  `χ(ψ^{⊗ m}) ≤ binom(m + q - 1, q - 1) χ(|T⟩^{⊗ 4 (q - 1)(m - h(m))})`.

Assembly. `transfer_of_circuit_pred` is the library's `transfer_of_circuit`
for an arbitrary predicate: a circuit with fresh targets and final
operations selecting exactly the strings with `P` gives
`χ(indVec P) ≤ χ(|T⟩^{⊗ 4 · toffoliCount})`. The circuit is `fullN d m` of
`Dicke.UpperD.Shift` on the register `Fin (m d + freshCount d m)`
(`gatesD`), with `(2^d - 1) tN m` Toffolis. The final operations `opsD μ`
fix, for every group `u` with nonzero letter, the digit wires of its weight
circuit to the binary digits of `p_u(μ) = Σ_y μ_y ⟨v_u, y⟩`, and erase every
other fresh wire; `opsD_class` is the classical statement: the selected
strings are exactly those with letter count `μ`, by the uniqueness of
binary digits below `2^L` in one direction and by `lem:parity`
(`eq_of_par_sums`) in the other. `stabRankP_deltaMu_le` is item 2 of the
theorem, and `upper_d` is item 3, through `stabRankP_blockPow_le` and the
exact count `tN m = m - h(m)` (`tN_eq`).
-/
import Dicke.UpperD.Shift

namespace StabRank

open Stabilizer

variable {d m : ℕ}

/-! ### The transfer from a circuit, for any predicate -/

theorem graphVec_zero_eq_indVec {n : ℕ} (P : (Fin n → ZMod 2) → Prop)
    (F : (Fin n → ZMod 2) → (Fin 0 → ZMod 2)) :
    graphVec (n := n) (m := 0) P F = indVec P := by
  classical
  funext idx
  obtain ⟨z, rfl⟩ := (digitsP 2 (n + 0)).symm.surjective idx
  rw [graphVec_apply, splitLP_zero]
  have e : digitsP 2 n ((digitsP 2 (n + 0)).symm z) = z := Equiv.apply_symm_apply _ _
  simp only [indVec, e]
  have h0 : splitRP (n := n) (m := 0) z = F z := funext fun j => j.elim0
  simp [h0]

/-- **The transfer theorem from a circuit, for any predicate.** -/
theorem transfer_of_circuit_pred {n m : ℕ} (gs : List (Gate (n + m))) (hgs : FreshTargets n gs)
    (ops : Fin m → Option (ZMod 2)) (P : (Fin n → ZMod 2) → Prop)
    (hclass : ∀ x : Fin n → ZMod 2,
      (∀ j a, ops j = some a → circuitF gs x j = a) ↔ P x) :
    stabRankP 2 (indVec P) ≤ stabRankP 2 (magicT (4 * toffoliCount gs)) := by
  have h1 : indVec P = finish m ops (liftGates gs (startVec n m)) := by
    rw [liftGates_start gs hgs, finish_graphVec, ← graphVec_zero_eq_indVec P (fun _ => Fin.elim0)]
    exact graphVec_congr fun x => by
      simp only [true_and]
      exact (hclass x).symm
  rw [h1]
  refine le_trans (stabRankP_finish_le m ops _) (le_trans (stabRankP_liftGates_le gs _) ?_)
  refine le_trans (stabRankP_tensor_le _ _) ?_
  have hs : stabRankP 2 (startVec n m) ≤ 1 := stabRankP_le_one_of_isStabP (isStabP_start n m)
  calc stabRankP 2 (startVec n m) * stabRankP 2 (magicT (4 * toffoliCount gs))
      ≤ 1 * stabRankP 2 (magicT (4 * toffoliCount gs)) := Nat.mul_le_mul_right _ hs
    _ = _ := one_mul _

/-! ### The circuit on `Fin` -/

/-- The counting circuit as a gate list on `m d + freshCount d m` wires. -/
def gatesD (d m : ℕ) (hm : 1 ≤ m) : List (Gate (m * d + freshCount d m)) :=
  (fullN d m).pmap (NGate.toGate (m * d + freshCount d m)) (fullN_valid hm)

theorem toffoliCount_gatesD (hm : 1 ≤ m) : toffoliCount (gatesD d m hm) = (2 ^ d - 1) * tN m := by
  rw [gatesD, toffoliCount_pmap, toffoliCountN_fullN]

theorem gatesD_fresh (hm : 1 ≤ m) : FreshTargets (m * d) (gatesD d m hm) := by
  intro g hg
  rw [gatesD, List.mem_pmap] at hg
  obtain ⟨g', hg', rfl⟩ := hg
  rw [NGate.toGate_target]
  exact fullN_target_ge hm g' hg'

theorem circuitF_gatesD (hm : 1 ≤ m) (x : Fin (m * d) → ZMod 2) (j : Fin (freshCount d m)) :
    circuitF (gatesD d m hm) x j = evalN (fullN d m) (inputN x) (m * d + j.val) := by
  have h := congrFun (extendN_evalGates (m * d + freshCount d m) (fullN d m) (fullN_valid hm)
    (Fin.append x 0)) (m * d + j.val)
  rw [extendN_apply_lt _ _ (by have := j.isLt; omega)] at h
  exact h

/-! ### The final operations -/

/-- `p_u(μ) = Σ_y μ_y ⟨v_u, y⟩`, the parity weight prescribed by `μ`. -/
noncomputable def pU (d : ℕ) (μ : (Fin d → ZMod 2) → ℕ) (u : ℕ) : ℕ :=
  ∑ y, μ y * par (letterOf d u) y

theorem pU_le (μ : (Fin d → ZMod 2) → ℕ) (hμ : ∑ y, μ y = m) (u : ℕ) : pU d μ u ≤ m := by
  unfold pU
  rw [← hμ]
  refine Finset.sum_le_sum fun y _ => ?_
  calc μ y * par (letterOf d u) y ≤ μ y * 1 := Nat.mul_le_mul_left _ (par_le_one _ _)
    _ = μ y := mul_one _

theorem parWeight_le (x : Fin (m * d) → ZMod 2) (u : ℕ) : parWeight d m x u ≤ m := by
  unfold parWeight
  calc ∑ j : Fin m, par (letterOf d u) (block x j) ≤ ∑ _j : Fin m, 1 :=
        Finset.sum_le_sum fun j _ => par_le_one _ _
    _ = m := by simp

theorem parWeight_eq_pU (x : Fin (m * d) → ZMod 2) (u : ℕ) :
    parWeight d m x u = pU d (letterCount x) u :=
  sum_block_par x _

theorem fresh_index_lt {u w : ℕ} (hu : u < 2 ^ d) (hw : w < 3 * m) :
    3 * m * u + w < freshCount d m := by
  unfold freshCount
  have h1 : 3 * m * (u + 1) ≤ 3 * m * 2 ^ d := Nat.mul_le_mul_left _ hu
  rw [mul_add, mul_one] at h1
  rw [mul_comm (2 ^ d)]
  omega

/-- The final operations for the letter count `μ`: the digit wires of each
    group with nonzero letter are fixed to the binary digits of `p_u(μ)`,
    every other fresh wire is erased. -/
noncomputable def opsD (d m : ℕ) (μ : (Fin d → ZMod 2) → ℕ) :
    Fin (freshCount d m) → Option (ZMod 2) := fun j =>
  if letterOf d (j.val / (3 * m)) ≠ 0 ∧ j.val % (3 * m) ∈ digitWires m
    then some (((pU d μ (j.val / (3 * m))
      / 2 ^ List.idxOf (j.val % (3 * m)) (digitWires m)) % 2 : ℕ) : ZMod 2)
    else none

/-- **The classical correctness**: the final operations select exactly the
    strings with letter count `μ`. -/
theorem opsD_class (hm : 1 ≤ m) (μ : (Fin d → ZMod 2) → ℕ) (hμ : ∑ y, μ y = m)
    (x : Fin (m * d) → ZMod 2) :
    (∀ (j : Fin (freshCount d m)) (a : ZMod 2),
        opsD d m μ j = some a → circuitF (gatesD d m hm) x j = a)
      ↔ letterCount x = μ := by
  have S := weightCircuitN_spec m
  set D := digitWires m with hD
  have hnd : D.Nodup := S.digits_nodup
  have hDlt : ∀ w ∈ D, w < 3 * m := fun w hw => by
    have := (S.digits_mem w hw).2
    have := S.nxt_le hm
    omega
  have hmL : m < 2 ^ D.length := n_lt_two_pow_digits m
  set s' := evalN (fullN d m) (inputN x) with hs'
  have inv : GroupsInv d m x (2 ^ d) s' := groupsInv d m hm x (2 ^ d)
  have hcirc : ∀ j : Fin (freshCount d m), circuitF (gatesD d m hm) x j = s' (m * d + j.val) :=
    circuitF_gatesD hm x
  have h3m : 0 < 3 * m := by omega
  have hdig : ∀ u < 2 ^ d, letterOf d u ≠ 0 → ∀ i (hi : i < D.length),
      (s' (off d m u + D[i])).val = parWeight d m x u / 2 ^ i % 2 := by
    intro u hu hne i hi
    rw [← inv.digits u hu hne]
    exact digitsVal_bit (unshift (off d m u) s') D i hi
  constructor
  · intro H
    have hpar : ∀ u < 2 ^ d, letterOf d u ≠ 0 → parWeight d m x u = pU d μ u := by
      intro u hu hne
      refine eq_of_bits_lt _ _ D.length (lt_of_le_of_lt (parWeight_le x u) hmL)
        (lt_of_le_of_lt (pU_le μ hμ u) hmL) ?_
      intro i hi
      have hdmem : D[i] ∈ D := List.getElem_mem hi
      have hdlt := hDlt _ hdmem
      have hjlt : 3 * m * u + D[i] < freshCount d m := fresh_index_lt hu hdlt
      have hj : (3 * m * u + D[i]) / (3 * m) = u := by
        rw [Nat.mul_add_div h3m, Nat.div_eq_of_lt hdlt, add_zero]
      have hj' : (3 * m * u + D[i]) % (3 * m) = D[i] := by
        rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hdlt]
      have hops : opsD d m μ ⟨3 * m * u + D[i], hjlt⟩
          = some (((pU d μ u / 2 ^ i) % 2 : ℕ) : ZMod 2) := by
        simp only [opsD, hj, hj']
        rw [if_pos ⟨hne, hdmem⟩, ← hD, List.idxOf_getElem hnd i hi]
      have hs := H _ _ hops
      rw [hcirc] at hs
      have hw : m * d + (3 * m * u + D[i]) = off d m u + D[i] := by
        unfold off
        ring
      simp only [hw] at hs
      rw [← hdig u hu hne i hi, hs, ZMod.val_natCast]
      exact Nat.mod_mod _ _
    refine eq_of_par_sums (by rw [sum_letterCount, hμ]) fun v hv => ?_
    set u := ((digitsP 2 d).symm v).val with hu
    have hu2 : u < 2 ^ d := Fin.isLt _
    have hlet : letterOf d u = v := by
      unfold letterOf
      rw [dif_pos hu2]
      have : (⟨u, hu2⟩ : Fin (2 ^ d)) = (digitsP 2 d).symm v := Fin.ext rfl
      rw [this, Equiv.apply_symm_apply]
    have := hpar u hu2 (by rw [hlet]; exact hv)
    unfold parWeight pU at this
    rw [hlet, sum_block_par] at this
    exact this
  · intro hμx j a hja
    simp only [opsD] at hja
    split_ifs at hja with hcond
    · obtain ⟨hne, hmem⟩ := hcond
      have hu2 : j.val / (3 * m) < 2 ^ d := by
        rw [Nat.div_lt_iff_lt_mul h3m]
        have := j.isLt
        have h' : freshCount d m = 2 ^ d * (3 * m) := rfl
        omega
      have hi : List.idxOf (j.val % (3 * m)) D < D.length := List.idxOf_lt_length_of_mem hmem
      have hget : D[List.idxOf (j.val % (3 * m)) D] = j.val % (3 * m) := List.getElem_idxOf hi
      have hbit := hdig _ hu2 hne _ hi
      rw [hget] at hbit
      rw [hcirc]
      have hwire : m * d + j.val = off d m (j.val / (3 * m)) + j.val % (3 * m) := by
        unfold off
        have := Nat.div_add_mod j.val (3 * m)
        omega
      rw [hwire]
      apply ZMod.val_injective
      rw [hbit, ← Option.some.inj hja, ZMod.val_natCast, Nat.mod_eq_of_lt (Nat.mod_lt _ two_pos),
        parWeight_eq_pU, hμx]

/-! ### The theorem -/

/-- **Item 2 of `thm:upper-d`**: `χ(δ_μ) ≤ χ(|T⟩^{⊗ 4 (2^d - 1) tN m})` for every
    letter count `μ` of total `m`. -/
theorem stabRankP_deltaMu_le (hm : 1 ≤ m) (μ : (Fin d → ZMod 2) → ℕ) (hμ : ∑ y, μ y = m) :
    stabRankP 2 (deltaMu d m μ) ≤ stabRankP 2 (magicT (4 * ((2 ^ d - 1) * tN m))) := by
  rw [← toffoliCount_gatesD hm]
  exact transfer_of_circuit_pred (gatesD d m hm) (gatesD_fresh hm) (opsD d m μ) _
    (opsD_class hm μ hμ)

/-- **`thm:upper-d`, item 3 (the first inequality of `thm:universal`)**: for a
    vector `ψ` on `d` qubits and `m ≥ 1`,
    `χ(ψ^{⊗ m}) ≤ binom(m + 2^d - 1, 2^d - 1) χ(|T⟩^{⊗ 4 (2^d - 1)(m - h(m))})`. -/
theorem upper_d (d m : ℕ) (hm : 1 ≤ m) (ψ : Fin (2 ^ d) → ℂ) :
    stabRankP 2 (blockPow d m ψ)
      ≤ (m + (2 ^ d - 1)).choose (2 ^ d - 1)
          * stabRankP 2 (magicT (4 * (2 ^ d - 1) * (m - hBits m))) := by
  rw [mul_assoc 4, ← tN_eq]
  exact stabRankP_blockPow_le ψ _ fun μ hμ =>
    stabRankP_deltaMu_le hm μ (sum_eq_of_mem_letterCounts hμ)

end StabRank
