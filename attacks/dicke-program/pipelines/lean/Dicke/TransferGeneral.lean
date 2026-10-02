/-
The transfer theorem for every `n`: `χ(D(n, k)) ≤ χ(|T⟩^{⊗ 4 t(n)})` with
`t(n)` the Toffoli count of the carry-save weight circuit of
`Dicke/CarrySave.lean`, and `t(n) ≤ n - 1`.

The `ℕ`-wire circuit `weightCircuitN n` is converted to a gate list on the
register `Fin (n + 2n)` (`gatesFin`; `NGate.toGate` needs the validity of
each gate, which `weightCircuitN_spec` provides, and the wires are below
`3n - 1`). The bridge `extendN_evalGates` identifies the two evaluations
through `extendN`, the extension of a string by zero. The final operations
`opsN n k` fix the digit wires to the binary digits of `k` and erase every
other fresh wire; the classical hypothesis of `transfer_of_circuit` follows
from the value identity `digitsVal s' D = hammingWeight x`
(`weightCircuitN_spec.value`), the digit extraction `digitsVal_bit`, and the
uniqueness of binary digits below `2 ^ D.length` (`eq_of_bits_lt`), with
`n < 2 ^ D.length` obtained from the all-ones input.

`dicke_transfer_count` is the bound with the exact circuit count
`tN n = nxt - 2n`, and `dicke_transfer_linear` the bound
`χ(D(n, k)) ≤ χ(|T⟩^{⊗ 4(n - 1)})` for `1 ≤ n` and `k ≤ n`, by monotonicity
in the number of copies.
-/
import Dicke.CarrySave

namespace StabRank

open Stabilizer

/-! ### Strings on `Fin M` as strings on `ℕ` -/

/-- Extend a string on `Fin M` by zero. -/
def extendN {M : ℕ} (x : Fin M → ZMod 2) : ℕ → ZMod 2 :=
  fun w => if h : w < M then x ⟨w, h⟩ else 0

theorem extendN_apply_lt {M : ℕ} (x : Fin M → ZMod 2) (w : ℕ) (h : w < M) :
    extendN x w = x ⟨w, h⟩ := dif_pos h

theorem extendN_apply_ge {M : ℕ} (x : Fin M → ZMod 2) (w : ℕ) (h : M ≤ w) :
    extendN x w = 0 := dif_neg (not_lt.mpr h)

theorem extendN_apply_fin {M : ℕ} (x : Fin M → ZMod 2) (i : Fin M) : extendN x i.val = x i := by
  rw [extendN_apply_lt x i.val i.isLt]

/-! ### Valid `ℕ`-gates as gates on `Fin M` -/

theorem NGate.Valid.cnot_lt_c {M c t : ℕ} (h : (NGate.cnot c t).Valid M) : c < M :=
  h.1 c (by simp [NGate.wires])

theorem NGate.Valid.cnot_lt_t {M c t : ℕ} (h : (NGate.cnot c t).Valid M) : t < M :=
  h.1 t (by simp [NGate.wires])

theorem NGate.Valid.cnot_ne {M c t : ℕ} (h : (NGate.cnot c t).Valid M) : c ≠ t := by
  have := h.2
  simp [NGate.wires] at this
  exact this

theorem NGate.Valid.tof_lt_a {M a b c : ℕ} (h : (NGate.toffoli a b c).Valid M) : a < M :=
  h.1 a (by simp [NGate.wires])

theorem NGate.Valid.tof_lt_b {M a b c : ℕ} (h : (NGate.toffoli a b c).Valid M) : b < M :=
  h.1 b (by simp [NGate.wires])

theorem NGate.Valid.tof_lt_c {M a b c : ℕ} (h : (NGate.toffoli a b c).Valid M) : c < M :=
  h.1 c (by simp [NGate.wires])

theorem NGate.Valid.tof_ne {M a b c : ℕ} (h : (NGate.toffoli a b c).Valid M) :
    a ≠ b ∧ a ≠ c ∧ b ≠ c := by
  have := h.2
  simp [NGate.wires] at this
  exact ⟨this.1.1, this.1.2, this.2⟩

/-- A valid `ℕ`-gate as a gate on `Fin M`. -/
def NGate.toGate (M : ℕ) : (g : NGate) → g.Valid M → Gate M
  | NGate.cnot c t, h =>
      Gate.cnot ⟨c, h.cnot_lt_c⟩ ⟨t, h.cnot_lt_t⟩ (fun e => h.cnot_ne (Fin.mk.inj_iff.mp e))
  | NGate.toffoli a b c, h =>
      Gate.toffoli ⟨a, h.tof_lt_a⟩ ⟨b, h.tof_lt_b⟩ ⟨c, h.tof_lt_c⟩
        (fun e => h.tof_ne.1 (Fin.mk.inj_iff.mp e)) (fun e => h.tof_ne.2.1 (Fin.mk.inj_iff.mp e))
        (fun e => h.tof_ne.2.2 (Fin.mk.inj_iff.mp e))

theorem NGate.toGate_target (M : ℕ) (g : NGate) (h : g.Valid M) :
    (Gate.target (g.toGate M h)).val = g.target := by
  cases g <;> rfl

theorem NGate.toGate_isToffoli (M : ℕ) (g : NGate) (h : g.Valid M) :
    Gate.isToffoli (g.toGate M h) = g.isToffoli := by
  cases g <;> rfl

/-- The bridge between the two evaluations of one gate. -/
theorem extendN_eval (M : ℕ) (g : NGate) (h : g.Valid M) (x : Fin M → ZMod 2) :
    extendN (Gate.eval (g.toGate M h) x) = g.eval (extendN x) := by
  funext w
  cases g with
  | cnot c t =>
    have hc := h.cnot_lt_c
    have ht := h.cnot_lt_t
    simp only [NGate.toGate, Gate.eval, NGate.eval, Function.update_apply]
    by_cases hw : w < M
    · rw [extendN_apply_lt _ w hw, extendN_apply_lt _ t ht, extendN_apply_lt _ c hc]
      simp only [Pi.add_apply, Pi.single_apply, Fin.mk.injEq]
      by_cases hwt : w = t
      · subst hwt
        simp
      · rw [if_neg hwt, if_neg hwt, add_zero, extendN_apply_lt _ w hw]
    · rw [extendN_apply_ge _ w (not_lt.mp hw), if_neg (fun e => hw (by rw [e]; exact ht)),
        extendN_apply_ge _ w (not_lt.mp hw)]
  | toffoli a b c =>
    have ha := h.tof_lt_a
    have hb := h.tof_lt_b
    have hc := h.tof_lt_c
    simp only [NGate.toGate, Gate.eval, NGate.eval, Function.update_apply]
    by_cases hw : w < M
    · rw [extendN_apply_lt _ w hw, extendN_apply_lt _ a ha, extendN_apply_lt _ b hb,
        extendN_apply_lt _ c hc]
      simp only [Pi.add_apply, Pi.single_apply, Fin.mk.injEq]
      by_cases hwc : w = c
      · subst hwc
        simp
      · rw [if_neg hwc, if_neg hwc, add_zero, extendN_apply_lt _ w hw]
    · rw [extendN_apply_ge _ w (not_lt.mp hw), if_neg (fun e => hw (by rw [e]; exact hc)),
        extendN_apply_ge _ w (not_lt.mp hw)]

theorem extendN_evalGates (M : ℕ) (gs : List NGate) (hv : ∀ g ∈ gs, g.Valid M)
    (x : Fin M → ZMod 2) :
    extendN (evalGates (gs.pmap (NGate.toGate M) hv) x) = evalN gs (extendN x) := by
  induction gs generalizing x with
  | nil => rfl
  | cons g gs ih =>
    simp only [List.pmap, evalGates, evalN]
    rw [ih, extendN_eval]

theorem toffoliCount_pmap (M : ℕ) (gs : List NGate) (hv : ∀ g ∈ gs, g.Valid M) :
    toffoliCount (gs.pmap (NGate.toGate M) hv) = toffoliCountN gs := by
  induction gs with
  | nil => rfl
  | cons g gs ih =>
    cases g <;> simp [List.pmap, NGate.toGate, toffoliCount, toffoliCountN, ih]

/-! ### The circuit on `Fin (n + 2n)` -/

theorem weightCircuitN_zero : weightCircuitN 0 = ([], [], 0) := rfl

theorem weightCircuitN_valid (n : ℕ) :
    ∀ g ∈ (weightCircuitN n).1, g.Valid (n + 2 * n) := by
  intro g hg
  have S := weightCircuitN_spec n
  refine ⟨fun w hw => ?_, S.valid g hg⟩
  have h1 := S.wires_lt g hg w hw
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · rw [weightCircuitN_zero] at hg
    simp at hg
  · have h2 := S.nxt_le hn
    omega

/-- The weight circuit as a gate list on `n + 2n` wires. -/
def gatesFin (n : ℕ) : List (Gate (n + 2 * n)) :=
  (weightCircuitN n).1.pmap (NGate.toGate (n + 2 * n)) (weightCircuitN_valid n)

/-- The digit wires of the weight circuit. -/
def digitWires (n : ℕ) : List ℕ := (weightCircuitN n).2.1

/-- The Toffoli count of the weight circuit. -/
def tN (n : ℕ) : ℕ := (weightCircuitN n).2.2 - 2 * n

theorem toffoliCount_gatesFin (n : ℕ) : toffoliCount (gatesFin n) = tN n := by
  rw [gatesFin, toffoliCount_pmap, (weightCircuitN_spec n).count]
  rfl

theorem tN_le (n : ℕ) (hn : 1 ≤ n) : tN n ≤ n - 1 := by
  have S := weightCircuitN_spec n
  have h1 := S.nxt_le hn
  have h2 := S.nxt_ge
  unfold tN
  omega

theorem gatesFin_fresh (n : ℕ) : FreshTargets n (gatesFin n) := by
  intro g hg
  rw [gatesFin, List.mem_pmap] at hg
  obtain ⟨g', hg', rfl⟩ := hg
  rw [NGate.toGate_target]
  exact (weightCircuitN_spec n).target_ge g' hg'

/-- The final operations for weight `k`: the digit wires are fixed to the
    binary digits of `k`, every other fresh wire is erased. -/
noncomputable def opsN (n k : ℕ) : Fin (2 * n) → Option (ZMod 2) := fun j =>
  if n + j.val ∈ digitWires n
    then some (((k / 2 ^ List.idxOf (n + j.val) (digitWires n)) % 2 : ℕ) : ZMod 2) else none

/-! ### The classical correctness on `Fin n → ZMod 2` -/

theorem extendN_append_zero {n m : ℕ} (x : Fin n → ZMod 2) (w : ℕ) :
    extendN (Fin.append x (0 : Fin m → ZMod 2)) w = if h : w < n then x ⟨w, h⟩ else 0 := by
  by_cases hw : w < n
  · rw [dif_pos hw, extendN_apply_lt _ w (by omega)]
    have : (⟨w, by omega⟩ : Fin (n + m)) = Fin.castAdd m ⟨w, hw⟩ := Fin.ext rfl
    rw [this, Fin.append_left]
  · rw [dif_neg hw]
    by_cases hw' : w < n + m
    · rw [extendN_apply_lt _ w hw']
      have : (⟨w, hw'⟩ : Fin (n + m)) = Fin.natAdd n ⟨w - n, by omega⟩ := Fin.ext (by simp; omega)
      rw [this, Fin.append_right]
      rfl
    · exact extendN_apply_ge _ w (by omega)

/-- The uniqueness of binary digits below `2 ^ L`. -/
theorem eq_of_bits_lt (a b L : ℕ) (ha : a < 2 ^ L) (hb : b < 2 ^ L)
    (h : ∀ i < L, a / 2 ^ i % 2 = b / 2 ^ i % 2) : a = b := by
  apply Nat.eq_of_testBit_eq
  intro i
  by_cases hi : i < L
  · rw [Nat.testBit_eq_decide_div_mod_eq, Nat.testBit_eq_decide_div_mod_eq, h i hi]
  · have hL : 2 ^ L ≤ 2 ^ i := Nat.pow_le_pow_right (by norm_num) (not_lt.mp hi)
    rw [Nat.testBit_lt_two_pow (lt_of_lt_of_le ha hL), Nat.testBit_lt_two_pow (lt_of_lt_of_le hb hL)]

theorem hammingWeight_eq_sum_range {n : ℕ} (x : Fin n → ZMod 2) :
    hammingWeight x = ∑ i ∈ Finset.range n, (extendN (Fin.append x (0 : Fin (2 * n) → ZMod 2)) i).val := by
  unfold hammingWeight
  rw [← Fin.sum_univ_eq_sum_range]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [extendN_append_zero, dif_pos i.isLt]

/-- The data register has fewer than `2 ^ D.length` strings of each weight:
    the all-ones input gives `n < 2 ^ D.length`. -/
theorem n_lt_two_pow_digits (n : ℕ) : n < 2 ^ (digitWires n).length := by
  have S := weightCircuitN_spec n
  have hv := S.value (extendN (Fin.append (fun _ : Fin n => (1 : ZMod 2)) (0 : Fin (2 * n) → ZMod 2)))
    (fun w hw => by rw [extendN_append_zero, dif_neg (not_lt.mpr hw)])
  have hsum : ∑ i ∈ Finset.range n,
      (extendN (Fin.append (fun _ : Fin n => (1 : ZMod 2)) (0 : Fin (2 * n) → ZMod 2)) i).val = n := by
    rw [Finset.sum_congr rfl fun i hi => by
      rw [extendN_append_zero, dif_pos (Finset.mem_range.mp hi)]]
    simp [zmod2_val_one]
  rw [hsum] at hv
  have := digitsVal_lt (evalN (weightCircuitN n).1
    (extendN (Fin.append (fun _ : Fin n => (1 : ZMod 2)) (0 : Fin (2 * n) → ZMod 2))))
    (weightCircuitN n).2.1
  rw [hv] at this
  exact this

/-- The classical correctness in the form `transfer_of_circuit` needs. -/
theorem gatesFin_class (n k : ℕ) (hk : k ≤ n) (x : Fin n → ZMod 2) :
    (∀ (j : Fin (2 * n)) (a : ZMod 2), opsN n k j = some a → circuitF (gatesFin n) x j = a)
      ↔ hammingWeight x = k := by
  have S := weightCircuitN_spec n
  have hnd : (digitWires n).Nodup := S.digits_nodup
  have hDge : ∀ d ∈ digitWires n, n ≤ d := fun d hd => (S.digits_mem d hd).1
  have hDlt : ∀ d ∈ digitWires n, d < n + 2 * n := fun d hd => by
    have := (S.digits_mem d hd).2
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · simp [digitWires, weightCircuitN_zero] at hd
    · have := S.nxt_le hn
      omega
  have hnL : n < 2 ^ (digitWires n).length := n_lt_two_pow_digits n
  have hx0_zero : ∀ w, n ≤ w → extendN (Fin.append x (0 : Fin (2 * n) → ZMod 2)) w = 0 :=
    fun w hw => by rw [extendN_append_zero, dif_neg (not_lt.mpr hw)]
  have hval : digitsVal (evalN (weightCircuitN n).1
      (extendN (Fin.append x (0 : Fin (2 * n) → ZMod 2)))) (digitWires n) = hammingWeight x :=
    (S.value _ hx0_zero).trans (hammingWeight_eq_sum_range x).symm
  have hcirc : ∀ j : Fin (2 * n), circuitF (gatesFin n) x j
      = evalN (weightCircuitN n).1 (extendN (Fin.append x (0 : Fin (2 * n) → ZMod 2))) (n + j.val) := by
    intro j
    have h := congrFun (extendN_evalGates (n + 2 * n) (weightCircuitN n).1 (weightCircuitN_valid n)
      (Fin.append x 0)) (n + j.val)
    rw [extendN_apply_lt _ _ (by omega)] at h
    exact h
  have hwL : hammingWeight x ≤ n := by
    unfold hammingWeight
    calc ∑ i, (x i).val ≤ ∑ _i : Fin n, 1 := Finset.sum_le_sum fun i _ => zmod2_val_le_one (x i)
      _ = n := by simp
  set s' := evalN (weightCircuitN n).1 (extendN (Fin.append x (0 : Fin (2 * n) → ZMod 2)))
    with hs'
  set D := digitWires n with hD
  constructor
  · intro H
    refine eq_of_bits_lt _ _ D.length (lt_of_le_of_lt hwL hnL) (lt_of_le_of_lt hk hnL) ?_
    intro i hi
    have hdmem : D[i] ∈ D := List.getElem_mem hi
    have hdlt := hDlt _ hdmem
    have hdge := hDge _ hdmem
    have hj : (⟨D[i] - n, by omega⟩ : Fin (2 * n)).val = D[i] - n := rfl
    have hops : opsN n k ⟨D[i] - n, by omega⟩
        = some (((k / 2 ^ i) % 2 : ℕ) : ZMod 2) := by
      simp only [opsN, show n + (D[i] - n) = D[i] by omega]
      rw [List.idxOf_getElem hnd i hi]
      exact if_pos hdmem
    have hs := H _ _ hops
    rw [hcirc, hj, show n + (D[i] - n) = D[i] by omega] at hs
    rw [← hval, ← digitsVal_bit s' D i hi, hs, ZMod.val_natCast]
    exact Nat.mod_mod _ _
  · intro H j a hja
    simp only [opsN] at hja
    split_ifs at hja with hmem
    have hi : List.idxOf (n + j.val) D < D.length := List.idxOf_lt_length_of_mem hmem
    have hget : D[List.idxOf (n + j.val) D] = n + j.val := List.getElem_idxOf hi
    have hbit := digitsVal_bit s' D _ hi
    rw [hget] at hbit
    rw [hcirc]
    apply ZMod.val_injective
    rw [hbit, hval, H, ← Option.some.inj hja, ZMod.val_natCast,
      Nat.mod_eq_of_lt (Nat.mod_lt _ two_pos)]

/-! ### The theorem for every `n` -/

/-- **The transfer theorem with the circuit count**: `χ(D(n, k)) ≤ χ(|T⟩^{⊗ 4 tN n})`
    for `k ≤ n`. -/
theorem dicke_transfer_count (n k : ℕ) (hk : k ≤ n) :
    stabRankP 2 (dickeVec n k) ≤ stabRankP 2 (magicT (4 * tN n)) := by
  rw [← toffoliCount_gatesFin]
  exact transfer_of_circuit (gatesFin n) (gatesFin_fresh n) (opsN n k) k (gatesFin_class n k hk)

/-- **The linear transfer**: `χ(D(n, k)) ≤ χ(|T⟩^{⊗ 4(n - 1)})` for `1 ≤ n` and `k ≤ n`. -/
theorem dicke_transfer_linear (n k : ℕ) (hn : 1 ≤ n) (hk : k ≤ n) :
    stabRankP 2 (dickeVec n k) ≤ stabRankP 2 (magicT (4 * (n - 1))) :=
  le_trans (dicke_transfer_count n k hk)
    (stabRankP_powVecP_mono tAmp tAmp_ne_zero (Nat.mul_le_mul_left 4 (tN_le n hn)))

end StabRank
