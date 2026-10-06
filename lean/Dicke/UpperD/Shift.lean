/-
The counting circuit of `thm:upper-d`: one parity register and one weight
circuit per letter, on `ℕ`-indexed wires, with its classical correctness.

Register layout for `m` copies of a `d`-qubit state: the data wires are
`0, …, m d - 1`, block `j` at `j d, …, j d + d - 1`; the group `u < 2^d`
(the letter `v_u = digitsP 2 d u`, `letterOf`) owns the `3 m` wires from
`off d m u = m d + 3 m u`: its parity register `off + j`, `j < m`, and the
`2 m` fresh wires of its weight circuit. `cnotsRows d m u m` copies
`⟨v_u, x_j⟩` onto the parity wire `off + j` by `CNOT`s from the data wires
`j d + i` with `(v_u)_i = 1` (`cnotsRow`, one row per block), then
`weightFor` runs `weightCircuitN m` shifted by `off d m u` (`NGate.shift`);
the zero letter gets no weight circuit. `groupsN d m u` is the concatenation
of the groups below `u`, and `fullN d m = groupsN d m (2^d)` the whole
circuit.

`evalN_map_shift` identifies the shifted evaluation with the original one on
the shifted wires (`unshift`). The invariant `GroupsInv` after the groups
below `u`, on the input `inputN x` (the data string extended by zero): the
data wires are unchanged, the wires at or beyond `off u` are still zero, and
for every processed group `u' < u` with nonzero letter the digit wires of
its weight circuit carry the binary digits of `parWeight x u' =
Σ_j ⟨v_{u'}, x_j⟩` (`groupsInv`). `fullN_valid`, `fullN_target_ge`, and
`toffoliCountN_fullN` (`= (2^d - 1) tN m`) are what the assembly in
`Dicke.UpperD.Transfer` needs.
-/
import Dicke.UpperD.Letters

namespace StabRank

open Stabilizer

/-! ### Shifting a gate list -/

namespace NGate

/-- Add `o` to every wire. -/
def shift (o : ℕ) : NGate → NGate
  | cnot c t => cnot (o + c) (o + t)
  | toffoli a b c => toffoli (o + a) (o + b) (o + c)

theorem shift_target (o : ℕ) (g : NGate) : (g.shift o).target = o + g.target := by
  cases g <;> rfl

theorem shift_wires (o : ℕ) (g : NGate) : (g.shift o).wires = g.wires.map (o + ·) := by
  cases g <;> rfl

end NGate

/-- The state seen from the wires shifted by `o`. -/
def unshift (o : ℕ) (s : ℕ → ZMod 2) : ℕ → ZMod 2 := fun v => s (o + v)

theorem update_unshift (o t : ℕ) (s : ℕ → ZMod 2) (a : ZMod 2) :
    unshift o (Function.update s (o + t) a) = Function.update (unshift o s) t a := by
  funext w
  simp only [unshift, Function.update_apply, Nat.add_left_cancel_iff]

theorem NGate.shift_eval_unshift (o : ℕ) (g : NGate) (s : ℕ → ZMod 2) :
    unshift o ((g.shift o).eval s) = g.eval (unshift o s) := by
  cases g with
  | cnot c t =>
    simp only [NGate.shift, NGate.eval, update_unshift]
    rfl
  | toffoli a b c =>
    simp only [NGate.shift, NGate.eval, update_unshift]
    rfl

theorem NGate.shift_eval_lt (o : ℕ) (g : NGate) (s : ℕ → ZMod 2) (w : ℕ) (hw : w < o) :
    (g.shift o).eval s w = s w := by
  apply NGate.eval_apply_of_ne
  rw [NGate.shift_target]
  omega

theorem evalN_map_shift (o : ℕ) (gs : List NGate) (s : ℕ → ZMod 2) :
    unshift o (evalN (gs.map (NGate.shift o)) s) = evalN gs (unshift o s) := by
  induction gs generalizing s with
  | nil => rfl
  | cons g gs ih =>
    simp only [List.map, evalN_cons]
    rw [ih, NGate.shift_eval_unshift]

theorem evalN_map_shift_lt (o : ℕ) (gs : List NGate) (s : ℕ → ZMod 2) (w : ℕ) (hw : w < o) :
    evalN (gs.map (NGate.shift o)) s w = s w := by
  induction gs generalizing s with
  | nil => rfl
  | cons g gs ih =>
    simp only [List.map, evalN_cons]
    rw [ih, NGate.shift_eval_lt o g s w hw]

theorem toffoliCountN_map_shift (o : ℕ) (gs : List NGate) :
    toffoliCountN (gs.map (NGate.shift o)) = toffoliCountN gs := by
  induction gs with
  | nil => rfl
  | cons g gs ih => cases g <;> simp [NGate.shift, toffoliCountN, ih]

theorem toffoliCountN_eq_zero_of_cnot (gs : List NGate) (h : ∀ g ∈ gs, ∃ c t, g = NGate.cnot c t) :
    toffoliCountN gs = 0 := by
  induction gs with
  | nil => rfl
  | cons g gs ih =>
    obtain ⟨c, t, rfl⟩ := h g (List.mem_cons_self ..)
    simp only [toffoliCountN]
    exact ih fun g' hg' => h g' (List.mem_cons_of_mem _ hg')

/-! ### The layout and the letters -/

/-- The first wire of group `u`. -/
def off (d m u : ℕ) : ℕ := m * d + 3 * m * u

/-- The letter of group `u`. -/
def letterOf (d : ℕ) (u : ℕ) : Fin d → ZMod 2 :=
  if h : u < 2 ^ d then digitsP 2 d ⟨u, h⟩ else 0

/-- The letter of group `u`, read on `ℕ` (zero beyond `d`). -/
def letterOfN (d u : ℕ) (i : ℕ) : ZMod 2 := if h : i < d then letterOf d u ⟨i, h⟩ else 0

theorem letterOfN_fin (d u : ℕ) (i : Fin d) : letterOfN d u i.val = letterOf d u i := dif_pos i.isLt

/-- The number of fresh wires. -/
def freshCount (d m : ℕ) : ℕ := 2 ^ d * (3 * m)

theorem off_le (d m : ℕ) {u u' : ℕ} (h : u ≤ u') : off d m u ≤ off d m u' := by
  unfold off
  have := Nat.mul_le_mul_left (3 * m) h
  omega

theorem off_succ (d m u : ℕ) : off d m (u + 1) = off d m u + 3 * m := by
  unfold off
  ring

theorem off_top (d m : ℕ) : off d m (2 ^ d) = m * d + freshCount d m := by
  unfold off freshCount
  ring

theorem md_le_off (d m u : ℕ) : m * d ≤ off d m u := by
  unfold off
  omega

theorem row_lt {d m : ℕ} {j i : ℕ} (hj : j < m) (hi : i < d) : j * d + i < m * d :=
  block_lt (m := m) (d := d) ⟨j, hj⟩ ⟨i, hi⟩

/-! ### One row of `CNOT`s -/

/-- The `CNOT`s from the data wires `j d + i`, `i < k`, with `(v_u)_i = 1`,
    into the wire `t`. -/
def cnotsRow (d u j t : ℕ) : ℕ → List NGate
  | 0 => []
  | k + 1 => cnotsRow d u j t k ++ (if letterOfN d u k = 1 then [NGate.cnot (j * d + k) t] else [])

theorem mem_cnotsRow {d u j t k : ℕ} {g : NGate} (hg : g ∈ cnotsRow d u j t k) :
    ∃ i < k, g = NGate.cnot (j * d + i) t := by
  induction k with
  | zero => cases hg
  | succ k ih =>
    simp only [cnotsRow, List.mem_append] at hg
    rcases hg with hg | hg
    · obtain ⟨i, hi, rfl⟩ := ih hg
      exact ⟨i, by omega, rfl⟩
    · split_ifs at hg
      · rw [List.mem_singleton] at hg
        exact ⟨k, by omega, hg⟩
      · cases hg

theorem evalN_cnotsRow_other (d u j t k : ℕ) (s : ℕ → ZMod 2) (w : ℕ) (hw : w ≠ t) :
    evalN (cnotsRow d u j t k) s w = s w := by
  apply evalN_apply_of_forall_ne
  intro g hg
  obtain ⟨i, _, rfl⟩ := mem_cnotsRow hg
  exact hw

theorem evalN_cnotsRow_target (d u j t k : ℕ) (s : ℕ → ZMod 2) (hk : ∀ i < k, j * d + i ≠ t) :
    evalN (cnotsRow d u j t k) s t
      = s t + ∑ i ∈ Finset.range k, letterOfN d u i * s (j * d + i) := by
  induction k with
  | zero => simp [cnotsRow, evalN_nil]
  | succ k ih =>
    simp only [cnotsRow]
    rw [evalN_append, Finset.sum_range_succ, ← add_assoc, ← ih (fun i hi => hk i (by omega))]
    have hctrl : evalN (cnotsRow d u j t k) s (j * d + k) = s (j * d + k) :=
      evalN_cnotsRow_other d u j t k s _ (hk k (by omega))
    rcases zmod2_cases (letterOfN d u k) with h | h
    · rw [h, if_neg zmod2_zero_ne_one', zero_mul, add_zero]
      rfl
    · rw [h, if_pos rfl, one_mul, evalN_cons, evalN_nil]
      simp [NGate.eval, hctrl]

/-! ### The rows of all blocks -/

/-- The parity rows of the blocks below `j`, into the parity wires `off + j'`. -/
def cnotsRows (d m u : ℕ) : ℕ → List NGate
  | 0 => []
  | j + 1 => cnotsRows d m u j ++ cnotsRow d u j (off d m u + j) d

theorem mem_cnotsRows {d m u j : ℕ} {g : NGate} (hg : g ∈ cnotsRows d m u j) :
    ∃ j' < j, ∃ i < d, g = NGate.cnot (j' * d + i) (off d m u + j') := by
  induction j with
  | zero => cases hg
  | succ j ih =>
    simp only [cnotsRows, List.mem_append] at hg
    rcases hg with hg | hg
    · obtain ⟨j', hj', i, hi, rfl⟩ := ih hg
      exact ⟨j', by omega, i, hi, rfl⟩
    · obtain ⟨i, hi, rfl⟩ := mem_cnotsRow hg
      exact ⟨j, by omega, i, hi, rfl⟩

theorem evalN_cnotsRows_other (d m u j : ℕ) (s : ℕ → ZMod 2) (w : ℕ)
    (hw : w < off d m u ∨ off d m u + j ≤ w) : evalN (cnotsRows d m u j) s w = s w := by
  apply evalN_apply_of_forall_ne
  intro g hg
  obtain ⟨j', hj', i, _, rfl⟩ := mem_cnotsRows hg
  simp only [NGate.target]
  omega

theorem evalN_cnotsRows_target (d m u : ℕ) (j : ℕ) (hj : j ≤ m) (s : ℕ → ZMod 2) (j' : ℕ)
    (hj' : j' < j) :
    evalN (cnotsRows d m u j) s (off d m u + j')
      = s (off d m u + j') + ∑ i ∈ Finset.range d, letterOfN d u i * s (j' * d + i) := by
  induction j with
  | zero => omega
  | succ j ih =>
    simp only [cnotsRows]
    rw [evalN_append]
    have hmd := md_le_off d m u
    by_cases h : j' = j
    · rw [h]
      have hrow : ∀ i, i < d → j * d + i < m * d := fun i hi =>
        row_lt (m := m) (j := j) (i := i) (by omega) hi
      rw [evalN_cnotsRow_target _ _ _ _ _ _ (fun i hi => by have := hrow i hi; omega),
        evalN_cnotsRows_other _ _ _ _ _ _ (Or.inr le_rfl)]
      congr 1
      refine Finset.sum_congr rfl fun i hi => ?_
      rw [evalN_cnotsRows_other _ _ _ _ _ _ (Or.inl (by
        have := hrow i (Finset.mem_range.mp hi); omega))]
    · rw [evalN_cnotsRow_other _ _ _ _ _ _ _ (by omega)]
      exact ih (by omega) (by omega)

/-! ### The groups -/

/-- The weight circuit of group `u`, shifted to its wires (none for the zero
    letter). -/
def weightFor (d m u : ℕ) : List NGate :=
  if letterOf d u = 0 then [] else (weightCircuitN m).1.map (NGate.shift (off d m u))

def groupGates (d m u : ℕ) : List NGate := cnotsRows d m u m ++ weightFor d m u

/-- The groups below `u`. -/
def groupsN (d m : ℕ) : ℕ → List NGate
  | 0 => []
  | u + 1 => groupsN d m u ++ groupGates d m u

/-- The whole counting circuit. -/
def fullN (d m : ℕ) : List NGate := groupsN d m (2 ^ d)

theorem mem_weightFor {d m u : ℕ} {g : NGate} (hg : g ∈ weightFor d m u) :
    letterOf d u ≠ 0 ∧ ∃ g' ∈ (weightCircuitN m).1, g = g'.shift (off d m u) := by
  unfold weightFor at hg
  split_ifs at hg with h
  · cases hg
  · rw [List.mem_map] at hg
    obtain ⟨g', hg', rfl⟩ := hg
    exact ⟨h, g', hg', rfl⟩

/-- Every target of group `u` lies in `[off u, off (u + 1))`. -/
theorem groupGates_target {d m u : ℕ} (hm : 1 ≤ m) {g : NGate} (hg : g ∈ groupGates d m u) :
    off d m u ≤ g.target ∧ g.target < off d m (u + 1) := by
  rw [off_succ]
  unfold groupGates at hg
  rw [List.mem_append] at hg
  rcases hg with hg | hg
  · obtain ⟨j, hj, i, _, rfl⟩ := mem_cnotsRows hg
    simp only [NGate.target]
    omega
  · obtain ⟨_, g', hg', rfl⟩ := mem_weightFor hg
    rw [NGate.shift_target]
    have S := weightCircuitN_spec m
    have h1 := S.target_ge g' hg'
    have h2 := S.wires_lt g' hg' _ (NGate.target_mem_wires g')
    have h3 := S.nxt_le hm
    omega

/-- Every wire of group `u` is a data wire or lies in `[off u, off (u + 1))`. -/
theorem groupGates_wires {d m u : ℕ} (hm : 1 ≤ m) {g : NGate} (hg : g ∈ groupGates d m u)
    (w : ℕ) (hw : w ∈ g.wires) : w < m * d ∨ (off d m u ≤ w ∧ w < off d m (u + 1)) := by
  rw [off_succ]
  unfold groupGates at hg
  rw [List.mem_append] at hg
  rcases hg with hg | hg
  · obtain ⟨j, hj, i, hi, rfl⟩ := mem_cnotsRows hg
    have := row_lt (m := m) hj hi
    simp only [NGate.wires, List.mem_cons, List.mem_singleton, List.not_mem_nil, or_false] at hw
    rcases hw with rfl | rfl
    · left
      exact this
    · right
      omega
  · obtain ⟨_, g', hg', rfl⟩ := mem_weightFor hg
    rw [NGate.shift_wires, List.mem_map] at hw
    obtain ⟨w', hw', rfl⟩ := hw
    have S := weightCircuitN_spec m
    have h2 := S.wires_lt g' hg' _ hw'
    have h3 := S.nxt_le hm
    right
    omega

theorem groupGates_valid {d m u : ℕ} {g : NGate} (hg : g ∈ groupGates d m u) :
    g.wires.Nodup := by
  unfold groupGates at hg
  rw [List.mem_append] at hg
  rcases hg with hg | hg
  · obtain ⟨j, hj, i, hi, rfl⟩ := mem_cnotsRows hg
    have := row_lt (m := m) hj hi
    have := md_le_off d m u
    simp only [NGate.wires, List.nodup_cons, List.mem_singleton, List.not_mem_nil,
      not_false_eq_true, List.nodup_nil, and_true]
    omega
  · obtain ⟨_, g', hg', rfl⟩ := mem_weightFor hg
    rw [NGate.shift_wires]
    exact ((weightCircuitN_spec m).valid g' hg').map (add_right_injective _)

theorem toffoliCountN_groupGates (d m u : ℕ) :
    toffoliCountN (groupGates d m u) = if letterOf d u = 0 then 0 else tN m := by
  unfold groupGates weightFor
  rw [toffoliCountN_append, toffoliCountN_eq_zero_of_cnot (cnotsRows d m u m) (fun g hg => by
    obtain ⟨j, _, i, _, rfl⟩ := mem_cnotsRows hg
    exact ⟨_, _, rfl⟩), zero_add]
  split_ifs
  · rfl
  · rw [toffoliCountN_map_shift, (weightCircuitN_spec m).count]
    rfl

theorem mem_groupsN {d m u : ℕ} {g : NGate} (hg : g ∈ groupsN d m u) :
    ∃ u' < u, g ∈ groupGates d m u' := by
  induction u with
  | zero => cases hg
  | succ u ih =>
    simp only [groupsN, List.mem_append] at hg
    rcases hg with hg | hg
    · obtain ⟨u', hu', hg'⟩ := ih hg
      exact ⟨u', by omega, hg'⟩
    · exact ⟨u, by omega, hg⟩

theorem toffoliCountN_groupsN (d m u : ℕ) :
    toffoliCountN (groupsN d m u)
      = ((Finset.range u).filter fun u' => letterOf d u' ≠ 0).card * tN m := by
  induction u with
  | zero => simp [groupsN, toffoliCountN]
  | succ u ih =>
    simp only [groupsN]
    rw [toffoliCountN_append, ih, toffoliCountN_groupGates, Finset.range_add_one,
      Finset.filter_insert]
    by_cases h : letterOf d u = 0
    · rw [if_pos h, if_neg (not_not.mpr h), add_zero]
    · rw [if_neg h, if_pos h, Finset.card_insert_of_notMem (by simp), add_mul, one_mul]

/-! ### Validity and targets of the whole circuit -/

theorem fullN_valid {d m : ℕ} (hm : 1 ≤ m) :
    ∀ g ∈ fullN d m, g.Valid (m * d + freshCount d m) := by
  intro g hg
  obtain ⟨u, hu, hg'⟩ := mem_groupsN hg
  refine ⟨fun w hw => ?_, groupGates_valid hg'⟩
  rcases groupGates_wires hm hg' w hw with h | ⟨_, h⟩
  · unfold freshCount
    omega
  · have := off_le d m (show u + 1 ≤ 2 ^ d by omega)
    rw [off_top] at this
    omega

theorem fullN_target_ge {d m : ℕ} (hm : 1 ≤ m) : ∀ g ∈ fullN d m, m * d ≤ g.target := by
  intro g hg
  obtain ⟨u, _, hg'⟩ := mem_groupsN hg
  have := (groupGates_target hm hg').1
  have := md_le_off d m u
  omega

/-- Exactly one group below `2^d` has the zero letter. -/
theorem card_filter_letterOf_ne_zero (d : ℕ) :
    ((Finset.range (2 ^ d)).filter fun u => letterOf d u ≠ 0).card = 2 ^ d - 1 := by
  have h1 : ((Finset.range (2 ^ d)).filter fun u => letterOf d u ≠ 0)
      = (Finset.range (2 ^ d)).erase ((digitsP 2 d).symm 0).val := by
    ext u
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_erase]
    constructor
    · rintro ⟨hu, hne⟩
      refine ⟨fun h => hne ?_, hu⟩
      unfold letterOf
      rw [dif_pos hu]
      have : (⟨u, hu⟩ : Fin (2 ^ d)) = (digitsP 2 d).symm 0 := Fin.ext h
      rw [this, Equiv.apply_symm_apply]
    · rintro ⟨hne, hu⟩
      refine ⟨hu, fun h => hne ?_⟩
      unfold letterOf at h
      rw [dif_pos hu] at h
      have : (⟨u, hu⟩ : Fin (2 ^ d)) = (digitsP 2 d).symm 0 := by
        rw [Equiv.eq_symm_apply]
        exact h
      exact congrArg Fin.val this
  rw [h1, Finset.card_erase_of_mem (Finset.mem_range.mpr (Fin.isLt _)), Finset.card_range]

/-- **The Toffoli count**: `2^d - 1` weight circuits. -/
theorem toffoliCountN_fullN (d m : ℕ) : toffoliCountN (fullN d m) = (2 ^ d - 1) * tN m := by
  unfold fullN
  rw [toffoliCountN_groupsN, card_filter_letterOf_ne_zero]

/-! ### The classical invariant -/

/-- `|π_{v_u}(x)| = Σ_j ⟨v_u, x_j⟩`. -/
def parWeight (d m : ℕ) (x : Fin (m * d) → ZMod 2) (u : ℕ) : ℕ :=
  ∑ j : Fin m, par (letterOf d u) (block x j)

/-- The input state: the data string, zero elsewhere. -/
def inputN {d m : ℕ} (x : Fin (m * d) → ZMod 2) : ℕ → ZMod 2 :=
  extendN (Fin.append x (0 : Fin (freshCount d m) → ZMod 2))

theorem inputN_lt {d m : ℕ} (x : Fin (m * d) → ZMod 2) (w : ℕ) (hw : w < m * d) :
    inputN (d := d) x w = x ⟨w, hw⟩ := by
  unfold inputN
  rw [extendN_append_zero, dif_pos hw]

theorem inputN_ge {d m : ℕ} (x : Fin (m * d) → ZMod 2) (w : ℕ) (hw : m * d ≤ w) :
    inputN (d := d) x w = 0 := by
  unfold inputN
  rw [extendN_append_zero, dif_neg (not_lt.mpr hw)]

/-- The invariant after the groups below `u`. -/
structure GroupsInv (d m : ℕ) (x : Fin (m * d) → ZMod 2) (u : ℕ) (s : ℕ → ZMod 2) : Prop where
  data : ∀ w (hw : w < m * d), s w = x ⟨w, hw⟩
  fresh : ∀ w, off d m u ≤ w → s w = 0
  digits : ∀ u' < u, letterOf d u' ≠ 0 →
    digitsVal (unshift (off d m u') s) (digitWires m) = parWeight d m x u'

theorem groupsInv_zero {d m : ℕ} (x : Fin (m * d) → ZMod 2) :
    GroupsInv d m x 0 (inputN x) where
  data w hw := inputN_lt x w hw
  fresh w hw := inputN_ge x w (le_trans (md_le_off d m 0) hw)
  digits u' hu' := absurd hu' (Nat.not_lt_zero _)

/-- The parity sum of a row on the data string is the parity of the block. -/
theorem sum_row_eq_par {d m : ℕ} (x : Fin (m * d) → ZMod 2) (u : ℕ) (j : Fin m)
    (s : ℕ → ZMod 2) (hs : ∀ w (hw : w < m * d), s w = x ⟨w, hw⟩) :
    (∑ i ∈ Finset.range d, letterOfN d u i * s (j.val * d + i)).val
      = par (letterOf d u) (block x j) := by
  unfold par
  congr 1
  rw [Finset.sum_range]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [letterOfN_fin, hs _ (block_lt j i)]
  rfl

/-- The digit wires of a group lie below the next group. -/
theorem digit_lt_off_succ {d m : ℕ} (hm : 1 ≤ m) (u : ℕ) {w : ℕ} (hw : w ∈ digitWires m) :
    off d m u + w < off d m (u + 1) := by
  have S := weightCircuitN_spec m
  have h1 := (S.digits_mem w hw).2
  have h2 := S.nxt_le hm
  rw [off_succ]
  omega

theorem groupsInv_succ {d m : ℕ} (hm : 1 ≤ m) (x : Fin (m * d) → ZMod 2) (u : ℕ)
    {s : ℕ → ZMod 2} (hs : GroupsInv d m x u s) :
    GroupsInv d m x (u + 1) (evalN (groupGates d m u) s) := by
  have hmd := md_le_off d m u
  have S := weightCircuitN_spec m
  set o := off d m u with ho
  -- the parity register
  set s1 := evalN (cnotsRows d m u m) s with hs1
  have h1_other : ∀ w, w < o ∨ o + m ≤ w → s1 w = s w := fun w hw =>
    evalN_cnotsRows_other d m u m s w hw
  have h1_reg : ∀ j : Fin m, (s1 (o + j.val)).val = par (letterOf d u) (block x j) := by
    intro j
    rw [hs1, evalN_cnotsRows_target d m u m le_rfl s j.val j.isLt, hs.fresh _ (by omega), zero_add]
    exact sum_row_eq_par x u j s hs.data
  have h1_data : ∀ w (hw : w < m * d), s1 w = x ⟨w, hw⟩ := fun w hw => by
    rw [h1_other w (Or.inl (by omega))]
    exact hs.data w hw
  have h1_fresh : ∀ w, o + m ≤ w → s1 w = 0 := fun w hw => by
    rw [h1_other w (Or.inr hw)]
    exact hs.fresh w (by omega)
  have h1_digits : ∀ u' < u, letterOf d u' ≠ 0 →
      digitsVal (unshift (off d m u') s1) (digitWires m) = parWeight d m x u' := by
    intro u' hu' hne
    rw [← hs.digits u' hu' hne]
    refine digitsVal_congr fun w hw => ?_
    simp only [unshift]
    refine h1_other _ (Or.inl ?_)
    have := digit_lt_off_succ (d := d) hm u' hw
    have := off_le d m (show u' + 1 ≤ u by omega)
    omega
  -- the weight circuit
  unfold groupGates
  rw [evalN_append, ← hs1]
  by_cases hz : letterOf d u = 0
  · rw [weightFor, if_pos hz, evalN_nil]
    refine ⟨h1_data, fun w hw => h1_fresh w (by rw [off_succ] at hw; omega), ?_⟩
    intro u' hu' hne
    rcases Nat.lt_succ_iff_lt_or_eq.mp hu' with h | rfl
    · exact h1_digits u' h hne
    · exact absurd hz hne
  · rw [weightFor, if_neg hz]
    set wc := (weightCircuitN m).1 with hwc
    set t := unshift o s1 with ht
    have h2_shift : unshift o (evalN (wc.map (NGate.shift o)) s1) = evalN wc t :=
      evalN_map_shift o wc s1
    have h2_lt : ∀ w, w < o → evalN (wc.map (NGate.shift o)) s1 w = s1 w := fun w hw =>
      evalN_map_shift_lt o wc s1 w hw
    have h2_ge : ∀ w, o ≤ w → evalN (wc.map (NGate.shift o)) s1 w = evalN wc t (w - o) := by
      intro w hw
      have := congrFun h2_shift (w - o)
      simp only [unshift] at this
      rw [Nat.add_sub_cancel' hw] at this
      exact this
    have ht0 : ∀ w, m ≤ w → t w = 0 := fun w hw => h1_fresh _ (by omega)
    have hval : digitsVal (evalN wc t) (digitWires m) = ∑ i ∈ Finset.range m, (t i).val :=
      S.value t ht0
    have h_untouched : ∀ w, (weightCircuitN m).2.2 ≤ w → evalN wc t w = t w := by
      intro w hw
      apply evalN_apply_of_forall_ne
      intro g hg
      have := S.wires_lt g hg _ (NGate.target_mem_wires g)
      omega
    refine ⟨fun w hw => ?_, fun w hw => ?_, ?_⟩
    · rw [h2_lt w (by omega)]
      exact h1_data w hw
    · rw [off_succ] at hw
      have hnxt := S.nxt_le hm
      rw [h2_ge w (by omega), h_untouched _ (by omega)]
      exact h1_fresh _ (by omega)
    · intro u' hu' hne
      rcases Nat.lt_succ_iff_lt_or_eq.mp hu' with h | rfl
      · rw [← h1_digits u' h hne]
        refine digitsVal_congr fun w hw => ?_
        simp only [unshift]
        refine h2_lt _ ?_
        have := digit_lt_off_succ (d := d) hm u' hw
        have := off_le d m (show u' + 1 ≤ u by omega)
        omega
      · rw [h2_shift, hval]
        unfold parWeight
        rw [Finset.sum_range]
        refine Finset.sum_congr rfl fun j _ => ?_
        exact h1_reg j

theorem groupsInv (d m : ℕ) (hm : 1 ≤ m) (x : Fin (m * d) → ZMod 2) (u : ℕ) :
    GroupsInv d m x u (evalN (groupsN d m u) (inputN x)) := by
  induction u with
  | zero => exact groupsInv_zero x
  | succ u ih =>
    simp only [groupsN]
    rw [evalN_append]
    exact groupsInv_succ hm x u ih

end StabRank
