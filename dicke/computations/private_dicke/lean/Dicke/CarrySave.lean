/-
The carry-save Hamming-weight circuit for general `n` (Lemma 4 of the
transfer note), on wires indexed by `ℕ`, with its classical correctness.

Wires carry bits (`ℕ → ZMod 2`); a state is zero on every wire not yet
allocated. `NGate` is a `CNOT` or a Toffoli on `ℕ` wires, `evalN` runs a list
of gates. The full adder `fa a b c d` and the half adder `ha a b d` are the
gate lists of the note; on distinct wires with `d` fresh they leave the sum
bit on `c` (resp. `b`) and the carry on `d`, and the integer identities
`(a ⊕ b ⊕ c) + 2 MAJ(a, b, c) = a + b + c` and `(a ⊕ b) + 2ab = a + b` are
`fa_val` and `ha_val`.

`level B nxt` processes one bag `B` of wires of equal weight with fresh
wires from `nxt`: full adders while at least three wires remain, a half
adder at two; it returns the gates, the surviving wire (the digit), the
carries (the fresh wires `nxt, …, nxt' - 1`), and the next fresh wire. Its
specification `level_spec` is the value identity

  `bagSum s' surv + 2 · bagSum s' carries = bagSum s B`

for the output state `s'`, together with: wires outside `B` and below `nxt`
are untouched, wires at or above `nxt'` are still zero, the survivor is in
`B`, the gate wires are in `B` or fresh, every gate is valid (distinct
wires), and the Toffoli count is the number of carries, `B.length / 2`.

`levels f B nxt` iterates over the levels (`f` is fuel, `B.length` suffices);
`levels_spec` gives `digitsVal s' D = bagSum s B` for the digit list `D`
(little-endian), the untouched and fresh-zero properties, `D.Nodup`, the
location of the digit wires and gate wires, and the count: the Toffoli
count is `nxt'' - nxt`, which is at most `B.length - 1` for `B ≠ []`
(`levels_count_le`).

`weightCircuitN n` copies the data wires `0, …, n - 1` onto `n, …, 2n - 1`
and runs `levels` from that bag; `weightCircuitN_spec` is the correctness
statement used by `Dicke/TransferGeneral.lean`: for an input that is zero
off the data wires, the digit wires carry the little-endian binary digits
of the Hamming weight, all digit and target wires are fresh and below the
final `nxt`, every gate is valid, and the Toffoli count is at most `n - 1`.
-/
import Dicke.Circuit

namespace StabRank

/-! ### Gates on `ℕ` wires -/

/-- A `CNOT` or a Toffoli on `ℕ`-indexed wires. -/
inductive NGate where
  | cnot (c t : ℕ)
  | toffoli (a b c : ℕ)
  deriving DecidableEq

namespace NGate

/-- The classical action on a state `ℕ → ZMod 2`. -/
def eval : NGate → (ℕ → ZMod 2) → (ℕ → ZMod 2)
  | cnot c t => fun s => Function.update s t (s t + s c)
  | toffoli a b c => fun s => Function.update s c (s c + s a * s b)

def target : NGate → ℕ
  | cnot _ t => t
  | toffoli _ _ c => c

def wires : NGate → List ℕ
  | cnot c t => [c, t]
  | toffoli a b c => [a, b, c]

def isToffoli : NGate → Bool
  | cnot _ _ => false
  | toffoli _ _ _ => true

/-- All wires below `M` and pairwise distinct. -/
def Valid (M : ℕ) (g : NGate) : Prop := (∀ w ∈ g.wires, w < M) ∧ g.wires.Nodup

theorem target_mem_wires (g : NGate) : g.target ∈ g.wires := by
  cases g <;> simp [target, wires]

theorem eval_apply_of_ne (g : NGate) (s : ℕ → ZMod 2) (w : ℕ) (hw : w ≠ g.target) :
    g.eval s w = s w := by
  cases g <;> simp [eval, target] at hw ⊢ <;> simp [Function.update_of_ne hw]

end NGate

/-- Run a list of gates, first gate first. -/
def evalN : List NGate → (ℕ → ZMod 2) → (ℕ → ZMod 2)
  | [] => id
  | g :: gs => fun s => evalN gs (g.eval s)

theorem evalN_nil (s : ℕ → ZMod 2) : evalN [] s = s := rfl

theorem evalN_cons (g : NGate) (gs : List NGate) (s : ℕ → ZMod 2) :
    evalN (g :: gs) s = evalN gs (g.eval s) := rfl

theorem evalN_append (g1 g2 : List NGate) (s : ℕ → ZMod 2) :
    evalN (g1 ++ g2) s = evalN g2 (evalN g1 s) := by
  induction g1 generalizing s with
  | nil => rfl
  | cons g gs ih => simp [evalN, ih]

/-- Wires that no gate of the list writes are untouched. -/
theorem evalN_apply_of_forall_ne (gs : List NGate) (s : ℕ → ZMod 2) (w : ℕ)
    (hw : ∀ g ∈ gs, w ≠ g.target) : evalN gs s w = s w := by
  induction gs generalizing s with
  | nil => rfl
  | cons g gs ih =>
    rw [evalN_cons, ih _ (fun g' hg' => hw g' (List.mem_cons_of_mem g hg')),
      NGate.eval_apply_of_ne g s w (hw g (List.mem_cons_self ..))]

/-- The number of Toffoli gates. -/
def toffoliCountN : List NGate → ℕ
  | [] => 0
  | NGate.cnot _ _ :: gs => toffoliCountN gs
  | NGate.toffoli _ _ _ :: gs => toffoliCountN gs + 1

theorem toffoliCountN_append (g1 g2 : List NGate) :
    toffoliCountN (g1 ++ g2) = toffoliCountN g1 + toffoliCountN g2 := by
  induction g1 with
  | nil => simp [toffoliCountN]
  | cons g gs ih => cases g <;> simp [toffoliCountN, ih] <;> omega

/-- The sum of the bits of a state over a bag of wires, as a natural number. -/
def bagSum (s : ℕ → ZMod 2) (B : List ℕ) : ℕ := (B.map fun w => (s w).val).sum

theorem bagSum_nil (s : ℕ → ZMod 2) : bagSum s [] = 0 := rfl

theorem bagSum_cons (s : ℕ → ZMod 2) (w : ℕ) (B : List ℕ) :
    bagSum s (w :: B) = (s w).val + bagSum s B := rfl

theorem bagSum_congr {s s' : ℕ → ZMod 2} {B : List ℕ} (h : ∀ w ∈ B, s' w = s w) :
    bagSum s' B = bagSum s B := by
  unfold bagSum
  congr 1
  exact List.map_congr_left fun w hw => by rw [h w hw]

/-! ### The adders -/

/-- Full adder on `a, b, c` with fresh `d`: afterwards `c` holds `a ⊕ b ⊕ c`
    and `d` holds the majority. -/
def fa (a b c d : ℕ) : List NGate :=
  [NGate.cnot c a, NGate.cnot c b, NGate.toffoli a b d, NGate.cnot c d, NGate.cnot a c,
    NGate.cnot b c]

/-- Half adder on `a, b` with fresh `d`: afterwards `b` holds `a ⊕ b` and `d`
    holds `ab`. -/
def ha (a b d : ℕ) : List NGate := [NGate.toffoli a b d, NGate.cnot a b]

section Adders

variable {a b c d : ℕ} (hab : a ≠ b) (hac : a ≠ c) (had : a ≠ d) (hbc : b ≠ c) (hbd : b ≠ d)
  (hcd : c ≠ d) (s : ℕ → ZMod 2)

/-- Evaluate the nested updates of an adder at a wire, with all distinctness
    facts available, then decide the residual `ZMod 2` identity. -/
macro "adder_eval" : tactic => `(tactic|
  (simp only [fa, ha, evalN, NGate.eval, id, Function.update_apply, *, if_true, if_false]
   <;> (try (generalize s a = A; generalize s b = B; generalize s c = C; generalize s d = D;
             revert A B C D; decide))))

include hab hac had hbc hbd hcd in
theorem fa_apply_a : evalN (fa a b c d) s a = s a + s c := by
  have := hab.symm; have := hac.symm; have := had.symm; have := hbc.symm; have := hbd.symm
  have := hcd.symm
  adder_eval

include hab hac had hbc hbd hcd in
theorem fa_apply_b : evalN (fa a b c d) s b = s b + s c := by
  have := hab.symm; have := hac.symm; have := had.symm; have := hbc.symm; have := hbd.symm
  have := hcd.symm
  adder_eval

include hab hac had hbc hbd hcd in
theorem fa_apply_c : evalN (fa a b c d) s c = s a + s b + s c := by
  have := hab.symm; have := hac.symm; have := had.symm; have := hbc.symm; have := hbd.symm
  have := hcd.symm
  adder_eval

include hab hac had hbc hbd hcd in
theorem fa_apply_d : evalN (fa a b c d) s d = s d + (s a + s c) * (s b + s c) + s c := by
  have := hab.symm; have := hac.symm; have := had.symm; have := hbc.symm; have := hbd.symm
  have := hcd.symm
  adder_eval

theorem fa_apply_of_ne (w : ℕ) (hwa : w ≠ a) (hwb : w ≠ b) (hwc : w ≠ c) (hwd : w ≠ d) :
    evalN (fa a b c d) s w = s w := by
  simp only [fa, evalN, NGate.eval, id, Function.update_apply, hwa, hwb, hwc, hwd, if_false]

/-- The integer identity `(a ⊕ b ⊕ c) + 2 MAJ(a, b, c) = a + b + c`. -/
theorem fa_val (A B C : ZMod 2) :
    (A + B + C).val + 2 * ((A + C) * (B + C) + C).val = A.val + B.val + C.val := by
  revert A B C
  decide

include hab had hbd in
theorem ha_apply_a : evalN (ha a b d) s a = s a := by
  have := hab.symm; have := had.symm; have := hbd.symm
  adder_eval

include hab had hbd in
theorem ha_apply_b : evalN (ha a b d) s b = s b + s a := by
  have := hab.symm; have := had.symm; have := hbd.symm
  adder_eval

include hab had hbd in
theorem ha_apply_d : evalN (ha a b d) s d = s d + s a * s b := by
  have := hab.symm; have := had.symm; have := hbd.symm
  adder_eval

theorem ha_apply_of_ne (w : ℕ) (hwa : w ≠ a) (hwb : w ≠ b) (hwd : w ≠ d) :
    evalN (ha a b d) s w = s w := by
  simp only [ha, evalN, NGate.eval, id, Function.update_apply, hwa, hwb, hwd, if_false]

/-- `(a ⊕ b) + 2ab = a + b`. -/
theorem ha_val (A B : ZMod 2) : (B + A).val + 2 * (A * B).val = A.val + B.val := by
  revert A B
  decide

theorem fa_target_mem (g : NGate) (hg : g ∈ fa a b c d) : g.target ∈ [a, b, c, d] := by
  simp only [fa, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl <;> simp [NGate.target]

theorem fa_wires_mem (g : NGate) (hg : g ∈ fa a b c d) (w : ℕ) (hw : w ∈ g.wires) :
    w ∈ [a, b, c, d] := by
  simp only [fa, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl <;>
    simp only [NGate.wires, List.mem_cons, List.not_mem_nil, or_false] at hw ⊢ <;> omega

include hab hac had hbc hbd hcd in
theorem fa_valid (g : NGate) (hg : g ∈ fa a b c d) : g.wires.Nodup := by
  simp only [fa, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl | rfl | rfl | rfl | rfl <;>
    simp [NGate.wires, hab, hac, had, hbc, hbd, hcd, hab.symm, hac.symm, had.symm, hbc.symm,
      hbd.symm, hcd.symm]

theorem fa_count : toffoliCountN (fa a b c d) = 1 := rfl

theorem ha_target_mem (g : NGate) (hg : g ∈ ha a b d) : g.target ∈ [a, b, d] := by
  simp only [ha, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl <;> simp [NGate.target]

theorem ha_wires_mem (g : NGate) (hg : g ∈ ha a b d) (w : ℕ) (hw : w ∈ g.wires) :
    w ∈ [a, b, d] := by
  simp only [ha, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl <;>
    simp only [NGate.wires, List.mem_cons, List.not_mem_nil, or_false] at hw ⊢ <;> omega

include hab had hbd in
theorem ha_valid (g : NGate) (hg : g ∈ ha a b d) : g.wires.Nodup := by
  simp only [ha, List.mem_cons, List.not_mem_nil, or_false] at hg
  rcases hg with rfl | rfl <;> simp [NGate.wires, hab, had, hbd, hab.symm, had.symm, hbd.symm]

theorem ha_count : toffoliCountN (ha a b d) = 1 := rfl

end Adders

/-! ### One level of the carry-save tree -/

/-- The output of one level: gates, surviving wire(s), carries, next fresh wire. -/
structure LevelOut where
  gates : List NGate
  surv : List ℕ
  carries : List ℕ
  nxt : ℕ

/-- Process one bag with fresh wires from `nxt`. -/
def level : List ℕ → ℕ → LevelOut
  | a :: b :: c :: rest, nxt =>
      let r := level (c :: rest) (nxt + 1)
      ⟨fa a b c nxt ++ r.gates, r.surv, nxt :: r.carries, r.nxt⟩
  | [a, b], nxt => ⟨ha a b nxt, [b], [nxt], nxt + 1⟩
  | [a], nxt => ⟨[], [a], [], nxt⟩
  | [], nxt => ⟨[], [], [], nxt⟩

/-- The specification of one level. -/
structure LevelSpec (B : List ℕ) (nxt : ℕ) (r : LevelOut) : Prop where
  nxt_le : nxt ≤ r.nxt
  carries_mem : ∀ w, w ∈ r.carries ↔ nxt ≤ w ∧ w < r.nxt
  carries_nodup : r.carries.Nodup
  carries_length : r.carries.length = B.length / 2
  nxt_eq : r.nxt = nxt + r.carries.length
  surv_sub : ∀ w ∈ r.surv, w ∈ B
  surv_length : r.surv.length ≤ 1
  surv_length_eq : B ≠ [] → r.surv.length = 1
  target_mem : ∀ g ∈ r.gates, g.target ∈ B ∨ (nxt ≤ g.target ∧ g.target < r.nxt)
  wires_mem : ∀ g ∈ r.gates, ∀ w ∈ g.wires, w ∈ B ∨ (nxt ≤ w ∧ w < r.nxt)
  valid : ∀ g ∈ r.gates, g.wires.Nodup
  count : toffoliCountN r.gates = r.carries.length
  value : ∀ s : ℕ → ZMod 2, (∀ w, nxt ≤ w → s w = 0) →
    bagSum (evalN r.gates s) r.surv + 2 * bagSum (evalN r.gates s) r.carries = bagSum s B
  untouched : ∀ s : ℕ → ZMod 2, ∀ w, w ∉ B → w < nxt → evalN r.gates s w = s w
  fresh_zero : ∀ s : ℕ → ZMod 2, (∀ w, nxt ≤ w → s w = 0) → ∀ w, r.nxt ≤ w → evalN r.gates s w = 0

theorem level_spec (B : List ℕ) (nxt : ℕ) (hnd : B.Nodup) (hlt : ∀ w ∈ B, w < nxt) :
    LevelSpec B nxt (level B nxt) := by
  induction B, nxt using level.induct with
  | case1 a b c rest nxt ih =>
    have hnd' : (c :: rest).Nodup := hnd.of_cons.of_cons
    have hlt' : ∀ w ∈ c :: rest, w < nxt + 1 := fun w hw =>
      Nat.lt_succ_of_lt (hlt w (List.mem_cons_of_mem a (List.mem_cons_of_mem b hw)))
    have ih := ih hnd' hlt'
    set r := level (c :: rest) (nxt + 1) with hr
    have ha : a < nxt := hlt a (by simp)
    have hb : b < nxt := hlt b (by simp)
    have hc : c < nxt := hlt c (by simp)
    have hab : a ≠ b := by simp only [List.nodup_cons, List.mem_cons] at hnd; tauto
    have hac : a ≠ c := by simp only [List.nodup_cons, List.mem_cons] at hnd; tauto
    have hbc : b ≠ c := by simp only [List.nodup_cons, List.mem_cons] at hnd; tauto
    have had : a ≠ nxt := ha.ne
    have hbd : b ≠ nxt := hb.ne
    have hcd : c ≠ nxt := hc.ne
    have ha_rest : a ∉ rest := by simp only [List.nodup_cons, List.mem_cons] at hnd; tauto
    have hb_rest : b ∉ rest := by simp only [List.nodup_cons, List.mem_cons] at hnd; tauto
    have hc_rest : c ∉ rest := by simp only [List.nodup_cons] at hnd; exact hnd.2.2.1
    have hfa_untouched : ∀ (s : ℕ → ZMod 2) w, w ≠ a → w ≠ b → w ≠ c → w ≠ nxt →
        evalN (fa a b c nxt) s w = s w :=
      fun s w h1 h2 h3 h4 => fa_apply_of_ne s w h1 h2 h3 h4
    show LevelSpec _ _ ⟨fa a b c nxt ++ r.gates, r.surv, nxt :: r.carries, r.nxt⟩
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · exact le_trans (Nat.le_succ nxt) ih.nxt_le
    · intro w
      simp only [List.mem_cons, ih.carries_mem]
      have := ih.nxt_le
      omega
    · rw [List.nodup_cons, ih.carries_mem]
      exact ⟨by omega, ih.carries_nodup⟩
    · simp only [List.length_cons, ih.carries_length]
      omega
    · simp only [List.length_cons, ih.nxt_eq]
      omega
    · intro w hw
      exact List.mem_cons_of_mem a (List.mem_cons_of_mem b (ih.surv_sub w hw))
    · exact ih.surv_length
    · intro _
      exact ih.surv_length_eq (by simp)
    · intro g hg
      rw [List.mem_append] at hg
      have hn := ih.nxt_le
      rcases hg with hg | hg
      · have h := fa_target_mem g hg
        simp only [List.mem_cons, List.not_mem_nil, or_false] at h
        rcases h with h | h | h | h <;> rw [h]
        · left; simp
        · left; simp
        · left; simp
        · right; dsimp only; omega
      · rcases ih.target_mem g hg with h | h
        · left
          exact List.mem_cons_of_mem a (List.mem_cons_of_mem b h)
        · right
          dsimp only
          omega
    · intro g hg w hw
      rw [List.mem_append] at hg
      have hn := ih.nxt_le
      rcases hg with hg | hg
      · have h := fa_wires_mem g hg w hw
        simp only [List.mem_cons, List.not_mem_nil, or_false] at h
        rcases h with h | h | h | h <;> rw [h]
        · left; simp
        · left; simp
        · left; simp
        · right; dsimp only; omega
      · rcases ih.wires_mem g hg w hw with h | h
        · left
          exact List.mem_cons_of_mem a (List.mem_cons_of_mem b h)
        · right
          dsimp only
          omega
    · intro g hg
      rw [List.mem_append] at hg
      rcases hg with hg | hg
      · exact fa_valid hab hac had hbc hbd hcd g hg
      · exact ih.valid g hg
    · rw [toffoliCountN_append, ih.count, fa_count]
      simp only [List.length_cons]
      omega
    · intro s hs
      rw [evalN_append]
      set s1 := evalN (fa a b c nxt) s with hs1
      have hs1_fresh : ∀ w, nxt + 1 ≤ w → s1 w = 0 := fun w hw => by
        rw [hs1, hfa_untouched s w (by omega) (by omega) (by omega) (by omega)]
        exact hs w (by omega)
      have hv := ih.value s1 hs1_fresh
      have hu := ih.untouched s1 nxt (by
          intro h
          have := hlt nxt (List.mem_cons_of_mem a (List.mem_cons_of_mem b h))
          omega) (Nat.lt_succ_self nxt)
      have hrest : bagSum s1 rest = bagSum s rest := bagSum_congr fun w hw => by
        rw [hs1, hfa_untouched s w (fun h => ha_rest (h ▸ hw)) (fun h => hb_rest (h ▸ hw))
          (fun h => hc_rest (h ▸ hw)) (fun h => (hlt w (by simp [hw])).ne (h ▸ rfl))]
      have hc' : s1 c = s a + s b + s c := by
        rw [hs1, fa_apply_c hab hac had hbc hbd hcd]
      have hd' : s1 nxt = (s a + s c) * (s b + s c) + s c := by
        rw [hs1, fa_apply_d hab hac had hbc hbd hcd, hs nxt le_rfl, zero_add]
      have key := fa_val (s a) (s b) (s c)
      rw [bagSum_cons, hc', hrest] at hv
      simp only [bagSum_cons]
      rw [hu, hd']
      omega
    · intro s w hwB hwn
      rw [evalN_append]
      have hw' : w ∉ c :: rest := fun h => hwB (List.mem_cons_of_mem a (List.mem_cons_of_mem b h))
      rw [ih.untouched _ w hw' (Nat.lt_succ_of_lt hwn)]
      exact hfa_untouched s w (fun h => hwB (by simp [h])) (fun h => hwB (by simp [h]))
        (fun h => hwB (by simp [h])) hwn.ne
    · intro s hs w hw
      rw [evalN_append]
      refine ih.fresh_zero _ ?_ w hw
      intro w' hw'
      rw [hfa_untouched s w' (by omega) (by omega) (by omega) (by omega)]
      exact hs w' (by omega)
  | case2 a b nxt =>
    have hab : a ≠ b := by simp only [List.nodup_cons, List.mem_cons] at hnd; tauto
    have hlta : a < nxt := hlt a (by simp)
    have hltb : b < nxt := hlt b (by simp)
    have had : a ≠ nxt := hlta.ne
    have hbd : b ≠ nxt := hltb.ne
    show LevelSpec _ _ ⟨ha a b nxt, [b], [nxt], nxt + 1⟩
    refine ⟨Nat.le_succ nxt, ?_, by simp, by simp, by simp, ?_, by simp, fun _ => by simp, ?_, ?_,
      ?_, by simp [ha, toffoliCountN], ?_, ?_, ?_⟩
    · intro w
      simp only [List.mem_cons, List.not_mem_nil, or_false]
      omega
    · intro w hw
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hw
      simp [hw]
    · intro g hg
      have h := ha_target_mem g hg
      simp only [List.mem_cons, List.not_mem_nil, or_false] at h
      rcases h with h | h | h <;> rw [h]
      · left; simp
      · left; simp
      · right; dsimp only; omega
    · intro g hg w hw
      have h := ha_wires_mem g hg w hw
      simp only [List.mem_cons, List.not_mem_nil, or_false] at h
      rcases h with h | h | h <;> rw [h]
      · left; simp
      · left; simp
      · right; dsimp only; omega
    · exact fun g hg => ha_valid hab had hbd g hg
    · intro s hs
      simp only [bagSum_cons, bagSum_nil, add_zero]
      rw [ha_apply_b hab had hbd, ha_apply_d hab had hbd, hs nxt le_rfl, zero_add]
      exact ha_val (s a) (s b)
    · intro s w hwB hwn
      exact ha_apply_of_ne s w (fun h => hwB (by simp [h])) (fun h => hwB (by simp [h])) hwn.ne
    · intro s hs w hw
      change nxt + 1 ≤ w at hw
      rw [ha_apply_of_ne s w (by omega) (by omega) (by omega)]
      exact hs w (by omega)
  | case3 a nxt =>
    show LevelSpec _ _ ⟨[], [a], [], nxt⟩
    refine ⟨le_rfl, fun w => by simp, by simp, by simp, by simp, fun w hw => by simpa using hw,
      by simp, fun _ => by simp, fun g hg => by simp at hg, fun g hg => by simp at hg,
      fun g hg => by simp at hg, rfl, fun s _ => by simp [bagSum, evalN], fun s w _ _ => rfl,
      fun s hs w hw => hs w hw⟩
  | case4 nxt =>
    show LevelSpec _ _ ⟨[], [], [], nxt⟩
    refine ⟨le_rfl, fun w => by simp, by simp, by simp, by simp, fun w hw => by simp at hw,
      by simp, fun h => absurd rfl h, fun g hg => by simp at hg, fun g hg => by simp at hg,
      fun g hg => by simp at hg, rfl, fun s _ => by simp [bagSum, evalN], fun s w _ _ => rfl,
      fun s hs w hw => hs w hw⟩

/-! ### All levels -/

/-- The little-endian value of the bits on a list of digit wires. -/
def digitsVal (s : ℕ → ZMod 2) : List ℕ → ℕ
  | [] => 0
  | d :: D => (s d).val + 2 * digitsVal s D

theorem digitsVal_nil (s : ℕ → ZMod 2) : digitsVal s [] = 0 := rfl

theorem digitsVal_cons (s : ℕ → ZMod 2) (d : ℕ) (D : List ℕ) :
    digitsVal s (d :: D) = (s d).val + 2 * digitsVal s D := rfl

theorem digitsVal_append (s : ℕ → ZMod 2) (D1 D2 : List ℕ) :
    digitsVal s (D1 ++ D2) = digitsVal s D1 + 2 ^ D1.length * digitsVal s D2 := by
  induction D1 with
  | nil => simp [digitsVal]
  | cons d D ih =>
    simp only [List.cons_append, digitsVal_cons, ih, List.length_cons, pow_succ]
    ring

theorem digitsVal_congr {s s' : ℕ → ZMod 2} {D : List ℕ} (h : ∀ d ∈ D, s' d = s d) :
    digitsVal s' D = digitsVal s D := by
  induction D with
  | nil => rfl
  | cons d D ih =>
    simp only [digitsVal_cons, h d (List.mem_cons_self ..),
      ih fun d' hd' => h d' (List.mem_cons_of_mem d hd')]

theorem zmod2_val_le_one (a : ZMod 2) : a.val ≤ 1 := Nat.lt_succ_iff.mp (ZMod.val_lt a)

theorem digitsVal_lt (s : ℕ → ZMod 2) (D : List ℕ) : digitsVal s D < 2 ^ D.length := by
  induction D with
  | nil => simp [digitsVal]
  | cons d D ih =>
    simp only [digitsVal_cons, List.length_cons, pow_succ]
    have := zmod2_val_le_one (s d)
    omega

/-- The `i`-th digit wire carries the `i`-th binary digit of the value. -/
theorem digitsVal_bit (s : ℕ → ZMod 2) (D : List ℕ) (i : ℕ) (hi : i < D.length) :
    (s D[i]).val = digitsVal s D / 2 ^ i % 2 := by
  induction D generalizing i with
  | nil => simp at hi
  | cons d D ih =>
    have hv := zmod2_val_le_one (s d)
    cases i with
    | zero =>
      simp only [List.getElem_cons_zero, digitsVal_cons, pow_zero, Nat.div_one]
      omega
    | succ i =>
      simp only [List.getElem_cons_succ, digitsVal_cons]
      rw [ih i (by simpa using hi), pow_succ', ← Nat.div_div_eq_div_mul]
      congr 2
      omega

/-- Iterate the levels; `f` is fuel (`B.length` suffices). Returns the gates,
    the digit wires (little-endian), and the next fresh wire. -/
def levels : ℕ → List ℕ → ℕ → List NGate × List ℕ × ℕ
  | 0, _, nxt => ([], [], nxt)
  | f + 1, B, nxt =>
      let r := level B nxt
      let r' := levels f r.carries r.nxt
      (r.gates ++ r'.1, r.surv ++ r'.2.1, r'.2.2)

theorem level_nil (nxt : ℕ) : level [] nxt = ⟨[], [], [], nxt⟩ := rfl

theorem levels_nil (f nxt : ℕ) : levels f [] nxt = ([], [], nxt) := by
  induction f with
  | zero => rfl
  | succ f ih => simp [levels, level_nil, ih]

theorem nodup_of_length_le_one (l : List ℕ) (h : l.length ≤ 1) : l.Nodup := by
  match l, h with
  | [], _ => exact List.nodup_nil
  | [a], _ => exact List.nodup_singleton a
  | a :: b :: _, h => simp at h

/-- The specification of the full carry-save tree on one bag. -/
structure LevelsSpec (B : List ℕ) (nxt : ℕ) (out : List NGate × List ℕ × ℕ) : Prop where
  nxt_le : nxt ≤ out.2.2
  digits_nodup : out.2.1.Nodup
  digits_mem : ∀ d ∈ out.2.1, (d ∈ B ∨ nxt ≤ d) ∧ d < out.2.2
  target_mem : ∀ g ∈ out.1, g.target ∈ B ∨ nxt ≤ g.target
  wires_lt : ∀ g ∈ out.1, ∀ w ∈ g.wires, w < out.2.2
  valid : ∀ g ∈ out.1, g.wires.Nodup
  count : toffoliCountN out.1 = out.2.2 - nxt
  count_le : B ≠ [] → out.2.2 ≤ nxt + (B.length - 1)
  value : ∀ s : ℕ → ZMod 2, (∀ w, nxt ≤ w → s w = 0) →
    digitsVal (evalN out.1 s) out.2.1 = bagSum s B
  untouched : ∀ s : ℕ → ZMod 2, ∀ w, w ∉ B → w < nxt → evalN out.1 s w = s w
  fresh_zero : ∀ s : ℕ → ZMod 2, (∀ w, nxt ≤ w → s w = 0) → ∀ w, out.2.2 ≤ w → evalN out.1 s w = 0

theorem levels_spec (f : ℕ) (B : List ℕ) (nxt : ℕ) (hf : B.length ≤ f) (hnd : B.Nodup)
    (hlt : ∀ w ∈ B, w < nxt) : LevelsSpec B nxt (levels f B nxt) := by
  induction f generalizing B nxt with
  | zero =>
    have hB : B = [] := List.eq_nil_of_length_eq_zero (Nat.le_zero.mp hf)
    subst hB
    simp only [levels]
    exact ⟨le_rfl, List.nodup_nil, fun d hd => by simp at hd, fun g hg => by simp at hg,
      fun g hg => by simp at hg, fun g hg => by simp at hg, by simp [toffoliCountN],
      fun h => absurd rfl h, fun s _ => by simp [digitsVal, bagSum, evalN], fun s w _ _ => rfl,
      fun s hs w hw => hs w hw⟩
  | succ f ih =>
    have L := level_spec B nxt hnd hlt
    set r := level B nxt with hr
    have hC_lt : ∀ w ∈ r.carries, w < r.nxt := fun w hw => ((L.carries_mem w).mp hw).2
    have hC_ge : ∀ w ∈ r.carries, nxt ≤ w := fun w hw => ((L.carries_mem w).mp hw).1
    have hCf : r.carries.length ≤ f := by
      rw [L.carries_length]
      omega
    have IH := ih r.carries r.nxt hCf L.carries_nodup hC_lt
    set o := levels f r.carries r.nxt with ho
    show LevelsSpec B nxt (r.gates ++ o.1, r.surv ++ o.2.1, o.2.2)
    have hsurv_lt : ∀ d ∈ r.surv, d < nxt := fun d hd => hlt d (L.surv_sub d hd)
    have hsurv_notC : ∀ d ∈ r.surv, d ∉ r.carries := fun d hd hdC =>
      absurd (hC_ge d hdC) (not_le.mpr (hsurv_lt d hd))
    refine ⟨le_trans L.nxt_le IH.nxt_le, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · refine List.Nodup.append (nodup_of_length_le_one _ L.surv_length) IH.digits_nodup ?_
      intro d hd hd'
      rcases (IH.digits_mem d hd').1 with h | h
      · exact hsurv_notC d hd h
      · exact absurd (le_trans L.nxt_le h) (not_le.mpr (hsurv_lt d hd))
    · intro d hd
      rw [List.mem_append] at hd
      rcases hd with hd | hd
      · exact ⟨Or.inl (L.surv_sub d hd), lt_of_lt_of_le (hsurv_lt d hd)
          (le_trans L.nxt_le IH.nxt_le)⟩
      · obtain ⟨h1, h2⟩ := IH.digits_mem d hd
        refine ⟨Or.inr ?_, h2⟩
        rcases h1 with h1 | h1
        · exact hC_ge d h1
        · exact le_trans L.nxt_le h1
    · intro g hg
      rw [List.mem_append] at hg
      rcases hg with hg | hg
      · rcases L.target_mem g hg with h | h
        · exact Or.inl h
        · exact Or.inr h.1
      · rcases IH.target_mem g hg with h | h
        · exact Or.inr (hC_ge _ h)
        · exact Or.inr (le_trans L.nxt_le h)
    · intro g hg w hw
      rw [List.mem_append] at hg
      rcases hg with hg | hg
      · rcases L.wires_mem g hg w hw with h | h
        · exact lt_of_lt_of_le (hlt w h) (le_trans L.nxt_le IH.nxt_le)
        · exact lt_of_lt_of_le h.2 IH.nxt_le
      · exact IH.wires_lt g hg w hw
    · intro g hg
      rw [List.mem_append] at hg
      rcases hg with hg | hg
      · exact L.valid g hg
      · exact IH.valid g hg
    · rw [toffoliCountN_append, L.count, IH.count]
      have := L.nxt_eq
      have := IH.nxt_le
      dsimp only
      omega
    · intro hB
      have hB1 : 1 ≤ B.length := List.length_pos_of_ne_nil hB
      by_cases hC : r.carries = []
      · have ho' : o = ([], [], r.nxt) := by rw [ho, hC, levels_nil]
        have h1 := L.nxt_eq
        have h2 := L.carries_length
        show o.2.2 ≤ nxt + (B.length - 1)
        rw [ho']
        show r.nxt ≤ nxt + (B.length - 1)
        omega
      · have h0 := IH.count_le hC
        have h1 := L.nxt_eq
        have h2 := L.carries_length
        show o.2.2 ≤ nxt + (B.length - 1)
        omega
    · intro s hs
      rw [evalN_append]
      set s1 := evalN r.gates s with hs1
      have hs1_fresh : ∀ w, r.nxt ≤ w → s1 w = 0 := L.fresh_zero s hs
      have hv := IH.value s1 hs1_fresh
      have hlv := L.value s hs
      rw [digitsVal_append, hv]
      have hsurv : digitsVal (evalN o.1 s1) r.surv = digitsVal s1 r.surv :=
        digitsVal_congr fun d hd => IH.untouched s1 d (hsurv_notC d hd)
          (lt_of_lt_of_le (hsurv_lt d hd) L.nxt_le)
      rw [hsurv]
      rcases hsv : r.surv with _ | ⟨d, rest⟩
      · have hB : B = [] := by
          by_contra hB
          have := L.surv_length_eq hB
          rw [hsv] at this
          simp at this
        subst hB
        have hC : r.carries = [] := List.eq_nil_of_length_eq_zero (by rw [L.carries_length]; rfl)
        rw [hC]
        simp [digitsVal, bagSum]
      · rcases rest with _ | ⟨e, rest'⟩
        · rw [hsv] at hlv
          simp only [digitsVal_cons, digitsVal_nil, List.length_singleton, pow_one, bagSum_cons,
            bagSum_nil] at hlv ⊢
          omega
        · have := L.surv_length
          rw [hsv] at this
          simp at this
    · intro s w hwB hwn
      rw [evalN_append]
      have hwC : w ∉ r.carries := fun h => absurd (hC_ge w h) (not_le.mpr hwn)
      rw [IH.untouched _ w hwC (lt_of_lt_of_le hwn L.nxt_le)]
      exact L.untouched s w hwB hwn
    · intro s hs w hw
      rw [evalN_append]
      exact IH.fresh_zero _ (L.fresh_zero s hs) w hw

/-! ### Copying the data wires and the whole circuit -/

/-- `CNOT(i, n + i)` for `i < k`. -/
def copiesAux (n : ℕ) : ℕ → List NGate
  | 0 => []
  | i + 1 => copiesAux n i ++ [NGate.cnot i (n + i)]

theorem copiesAux_apply (n i : ℕ) (hi : i ≤ n) (s : ℕ → ZMod 2) (hs : ∀ w, n ≤ w → s w = 0)
    (w : ℕ) : evalN (copiesAux n i) s w = if n ≤ w ∧ w < n + i then s (w - n) else s w := by
  induction i generalizing w with
  | zero =>
    simp [copiesAux, evalN]
  | succ i ih =>
    simp only [copiesAux, evalN_append, evalN, NGate.eval, id, Function.update_apply]
    rw [ih (by omega) w, ih (by omega) (n + i), ih (by omega) i]
    by_cases hw : w = n + i
    · subst hw
      rw [if_pos rfl, if_neg (by omega), if_neg (by omega), if_pos ⟨by omega, by omega⟩,
        hs (n + i) (by omega), zero_add]
      congr 1
      omega
    · rw [if_neg hw]
      by_cases h1 : n ≤ w ∧ w < n + i
      · rw [if_pos h1, if_pos ⟨h1.1, by omega⟩]
      · rw [if_neg h1, if_neg (by omega)]

theorem copiesAux_count (n i : ℕ) : toffoliCountN (copiesAux n i) = 0 := by
  induction i with
  | zero => rfl
  | succ i ih => simp [copiesAux, toffoliCountN_append, ih, toffoliCountN]

theorem copiesAux_mem (n i : ℕ) (g : NGate) (hg : g ∈ copiesAux n i) :
    ∃ j, j < i ∧ g = NGate.cnot j (n + j) := by
  induction i with
  | zero => simp [copiesAux] at hg
  | succ i ih =>
    simp only [copiesAux, List.mem_append, List.mem_singleton] at hg
    rcases hg with hg | rfl
    · obtain ⟨j, hj, rfl⟩ := ih hg
      exact ⟨j, by omega, rfl⟩
    · exact ⟨i, by omega, rfl⟩

/-- The initial bag: the copy wires `n, …, 2n - 1`. -/
def bag0 (n : ℕ) : List ℕ := (List.range n).map (n + ·)

theorem bag0_mem (n w : ℕ) : w ∈ bag0 n ↔ n ≤ w ∧ w < 2 * n := by
  simp only [bag0, List.mem_map, List.mem_range]
  constructor
  · rintro ⟨i, hi, rfl⟩
    omega
  · intro h
    exact ⟨w - n, by omega, by omega⟩

theorem bag0_nodup (n : ℕ) : (bag0 n).Nodup :=
  (List.nodup_range).map (add_right_injective n)

theorem bag0_length (n : ℕ) : (bag0 n).length = n := by simp [bag0]

theorem sum_map_range (f : ℕ → ℕ) (n : ℕ) :
    ((List.range n).map f).sum = ∑ i ∈ Finset.range n, f i := by
  induction n with
  | zero => rfl
  | succ n ih => rw [List.range_succ, List.map_append, List.sum_append, ih, Finset.sum_range_succ]; simp

theorem bagSum_bag0 (n : ℕ) (s : ℕ → ZMod 2) :
    bagSum s (bag0 n) = ∑ i ∈ Finset.range n, (s (n + i)).val := by
  simp only [bagSum, bag0, List.map_map]
  exact sum_map_range _ n

/-- The weight circuit: copy the data, then the carry-save tree. Returns the
    gates, the digit wires (little-endian), and the next fresh wire. -/
def weightCircuitN (n : ℕ) : List NGate × List ℕ × ℕ :=
  let o := levels n (bag0 n) (2 * n)
  (copiesAux n n ++ o.1, o.2.1, o.2.2)

/-- The specification of the weight circuit. -/
structure WeightSpec (n : ℕ) (out : List NGate × List ℕ × ℕ) : Prop where
  nxt_ge : 2 * n ≤ out.2.2
  nxt_le : 1 ≤ n → out.2.2 ≤ 3 * n - 1
  digits_nodup : out.2.1.Nodup
  digits_mem : ∀ d ∈ out.2.1, n ≤ d ∧ d < out.2.2
  target_ge : ∀ g ∈ out.1, n ≤ g.target
  wires_lt : ∀ g ∈ out.1, ∀ w ∈ g.wires, w < out.2.2
  valid : ∀ g ∈ out.1, g.wires.Nodup
  count : toffoliCountN out.1 = out.2.2 - 2 * n
  value : ∀ x : ℕ → ZMod 2, (∀ w, n ≤ w → x w = 0) →
    digitsVal (evalN out.1 x) out.2.1 = ∑ i ∈ Finset.range n, (x i).val

theorem weightCircuitN_spec (n : ℕ) : WeightSpec n (weightCircuitN n) := by
  have hB : ∀ w ∈ bag0 n, w < 2 * n := fun w hw => ((bag0_mem n w).mp hw).2
  have hBn : ∀ w ∈ bag0 n, n ≤ w := fun w hw => ((bag0_mem n w).mp hw).1
  have L := levels_spec n (bag0 n) (2 * n) (by rw [bag0_length]) (bag0_nodup n) hB
  set o := levels n (bag0 n) (2 * n) with ho
  show WeightSpec n (copiesAux n n ++ o.1, o.2.1, o.2.2)
  refine ⟨L.nxt_le, ?_, L.digits_nodup, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro hn
    have hne : bag0 n ≠ [] := by
      intro h
      have := bag0_length n
      rw [h] at this
      simp at this
      omega
    have := L.count_le hne
    rw [bag0_length] at this
    dsimp only
    omega
  · intro d hd
    obtain ⟨h1, h2⟩ := L.digits_mem d hd
    refine ⟨?_, h2⟩
    rcases h1 with h1 | h1
    · exact hBn d h1
    · omega
  · intro g hg
    rw [List.mem_append] at hg
    rcases hg with hg | hg
    · obtain ⟨j, hj, rfl⟩ := copiesAux_mem n n g hg
      simp [NGate.target]
    · rcases L.target_mem g hg with h | h
      · exact hBn _ h
      · omega
  · intro g hg w hw
    rw [List.mem_append] at hg
    rcases hg with hg | hg
    · obtain ⟨j, hj, rfl⟩ := copiesAux_mem n n g hg
      simp only [NGate.wires, List.mem_cons, List.not_mem_nil, or_false] at hw
      have := L.nxt_le
      dsimp only
      omega
    · exact L.wires_lt g hg w hw
  · intro g hg
    rw [List.mem_append] at hg
    rcases hg with hg | hg
    · obtain ⟨j, hj, rfl⟩ := copiesAux_mem n n g hg
      simp [NGate.wires]
      omega
    · exact L.valid g hg
  · rw [toffoliCountN_append, copiesAux_count, L.count, zero_add]
  · intro x hx
    rw [evalN_append]
    set s1 := evalN (copiesAux n n) x with hs1
    have hs1_apply : ∀ w, s1 w = if n ≤ w ∧ w < n + n then x (w - n) else x w :=
      fun w => copiesAux_apply n n le_rfl x hx w
    have hs1_fresh : ∀ w, 2 * n ≤ w → s1 w = 0 := fun w hw => by
      rw [hs1_apply, if_neg (by omega)]
      exact hx w (by omega)
    rw [L.value s1 hs1_fresh, bagSum_bag0]
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [Finset.mem_range] at hi
    rw [hs1_apply, if_pos ⟨by omega, by omega⟩]
    congr 2
    omega

end StabRank
