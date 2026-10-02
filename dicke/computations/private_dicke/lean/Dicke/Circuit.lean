/-
Classical CNOT/Toffoli circuits, their lift to vectors, the substitution of
the four-`T` gadget for every Toffoli, and the circuit-independent part of
the assembly of the transfer theorem.

* `Gate M` is a `CNOT` or a Toffoli on named wires of a register of `M`
  qubits; `Gate.eval` is its action on digit strings, an involution, and
  `Gate.lift` the corresponding permutation of the computational basis
  (`cnot`, `toffoliVec`). A list of gates acts by `evalGates` (first gate
  first) and `liftGates`; `liftGates gs Φ = permVec (pullGates gs) Φ` with
  `pullGates gs` the inverse of `evalGates gs`.
* `toffoliCount gs` is the number of Toffolis. **Gadget substitution**
  (`stabRankP_liftGates_le`): `χ(liftGates gs Φ) ≤ χ(Φ ⊗ |T⟩^{⊗ 4 ·
  toffoliCount gs})`. The resources are appended on the right and consumed
  four at a time from the end, so the step is `toffoliGadget_eq` on the
  register `data ⊕ remaining resources`, with the Toffoli moved to the left
  factor by `toffoliVec_castAdd_tensorP`.
* Assembly. `graphVec P F` is `Σ_{x : P x} |x, F x⟩` on `n + m` wires. The
  start state `|+⟩^{⊗ n} ⊗ |0⟩^{⊗ m}` is a stabilizer state (`isStabP_start`),
  and a circuit whose targets are all fresh wires maps it to the graph of
  `x ↦ fresh part of evalGates gs (x, 0)` (`liftGates_start`). `finish m ops`
  removes the fresh wires from the end, erasing a garbage wire (`none`,
  `plusSlice`) or fixing a digit wire to a value (`some a`, `sliceP`); it does
  not increase the rank (`stabRankP_finish_le`) and turns a graph state into
  the indicator of the strings whose digit wires carry the prescribed values
  (`finish_graphVec`). When that condition is `hammingWeight x = k`, the
  result is `dickeVec n k` (`graphVec_zero_eq_dickeVec`).
* `transfer_of_circuit` puts these together: a circuit with fresh targets,
  a list of final operations, and the classical correctness statement give
  `χ(D(n, k)) ≤ χ(|T⟩^{⊗ 4 · toffoliCount gs})`. The per-`n` modules supply
  the explicit circuit and discharge the classical statement by `decide`.
-/
import Dicke.Toffoli
import Dicke.DickeShared

namespace StabRank

open Stabilizer

/-! ### Gates -/

/-- A `CNOT` or a Toffoli on a register of `M` wires. -/
inductive Gate (M : ℕ) where
  | cnot (c t : Fin M) (h : c ≠ t)
  | toffoli (a b c : Fin M) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)

namespace Gate

variable {M : ℕ}

/-- The classical action on digit strings. -/
def eval : Gate M → (Fin M → ZMod 2) → (Fin M → ZMod 2)
  | cnot c t _ => fun x => x + Pi.single t (x c)
  | toffoli a b c _ _ _ => fun x => x + Pi.single c (x a * x b)

/-- The wire written by the gate. -/
def target : Gate M → Fin M
  | cnot _ t _ => t
  | toffoli _ _ c _ _ _ => c

def isToffoli : Gate M → Bool
  | cnot _ _ _ => false
  | toffoli _ _ _ _ _ _ => true

/-- The permutation of the computational basis. -/
noncomputable def lift : Gate M → (Fin (2 ^ M) → ℂ) → (Fin (2 ^ M) → ℂ)
  | cnot c t h => StabRank.cnot c t h
  | toffoli a b c _ _ _ => toffoliVec a b c

theorem lift_eq_permVec (g : Gate M) (Φ : Fin (2 ^ M) → ℂ) : g.lift Φ = permVec 2 g.eval Φ := by
  cases g <;> rfl

theorem eval_eval (g : Gate M) (x : Fin M → ZMod 2) : g.eval (g.eval x) = x := by
  cases g with
  | cnot c t h =>
    funext i
    simp only [eval, Pi.add_apply, Pi.single_apply, if_neg h]
    split_ifs <;> simp only [add_zero] <;> (try rw [add_assoc, zmod2_add_self, add_zero])
  | toffoli a b c hab hac hbc =>
    funext i
    simp only [eval, Pi.add_apply, Pi.single_apply, if_neg hac, if_neg hbc]
    split_ifs <;> simp only [add_zero] <;> (try rw [add_assoc, zmod2_add_self, add_zero])

theorem eval_apply_of_ne (g : Gate M) (x : Fin M → ZMod 2) (i : Fin M) (hi : i ≠ g.target) :
    g.eval x i = x i := by
  cases g <;> simp [eval, target] at hi ⊢ <;> simp [hi]

end Gate

/-! ### Gate lists -/

variable {M : ℕ}

/-- The classical action of a list of gates, first gate first. -/
def evalGates : List (Gate M) → (Fin M → ZMod 2) → (Fin M → ZMod 2)
  | [] => id
  | g :: gs => fun x => evalGates gs (g.eval x)

/-- The inverse action: last gate first. -/
def pullGates : List (Gate M) → (Fin M → ZMod 2) → (Fin M → ZMod 2)
  | [] => id
  | g :: gs => fun x => g.eval (pullGates gs x)

/-- The lift to vectors, first gate first. -/
noncomputable def liftGates : List (Gate M) → (Fin (2 ^ M) → ℂ) → (Fin (2 ^ M) → ℂ)
  | [] => id
  | g :: gs => fun Φ => liftGates gs (g.lift Φ)

/-- The number of Toffoli gates. -/
def toffoliCount : List (Gate M) → ℕ
  | [] => 0
  | Gate.cnot _ _ _ :: gs => toffoliCount gs
  | Gate.toffoli _ _ _ _ _ _ :: gs => toffoliCount gs + 1

theorem liftGates_eq_permVec (gs : List (Gate M)) (Φ : Fin (2 ^ M) → ℂ) :
    liftGates gs Φ = permVec 2 (pullGates gs) Φ := by
  induction gs generalizing Φ with
  | nil => simp [liftGates, pullGates, permVec_id]
  | cons g gs ih =>
    simp only [liftGates, pullGates]
    rw [ih, Gate.lift_eq_permVec, permVec_comp]
    rfl

theorem evalGates_pullGates (gs : List (Gate M)) (x : Fin M → ZMod 2) :
    evalGates gs (pullGates gs x) = x := by
  induction gs with
  | nil => rfl
  | cons g gs ih =>
    simp only [evalGates, pullGates, Gate.eval_eval]
    exact ih

theorem pullGates_evalGates (gs : List (Gate M)) (x : Fin M → ZMod 2) :
    pullGates gs (evalGates gs x) = x := by
  induction gs generalizing x with
  | nil => rfl
  | cons g gs ih =>
    simp only [evalGates, pullGates]
    rw [ih, Gate.eval_eval]

/-! ### Gates on the left factor of a tensor product -/

theorem castAdd_ne_natAdd {n m : ℕ} (i : Fin n) (j : Fin m) :
    Fin.castAdd m i ≠ Fin.natAdd n j := by
  intro h
  have := congrArg Fin.val h
  simp only [Fin.val_castAdd, Fin.val_natAdd] at this
  omega

theorem castAdd_ne {n m : ℕ} {i j : Fin n} (h : i ≠ j) : Fin.castAdd m i ≠ Fin.castAdd m j :=
  fun e => h (Fin.castAdd_injective n m e)

theorem splitLP_append {n m : ℕ} (a : Fin n → ZMod 2) (b : Fin m → ZMod 2) :
    splitLP (Fin.append a b) = a := by
  funext i
  simp [splitLP, Fin.append_left]

theorem splitRP_append {n m : ℕ} (a : Fin n → ZMod 2) (b : Fin m → ZMod 2) :
    splitRP (Fin.append a b) = b := by
  funext j
  simp [splitRP, Fin.append_right]

/-- A map of the first `n` digits, extended by the identity on the last `m`. -/
def extL {n m : ℕ} (f : (Fin n → ZMod 2) → (Fin n → ZMod 2)) (z : Fin (n + m) → ZMod 2) :
    Fin (n + m) → ZMod 2 :=
  Fin.append (f (splitLP z)) (splitRP z)

theorem permVec_extL_tensorP {n m : ℕ} (f : (Fin n → ZMod 2) → (Fin n → ZMod 2))
    (Φ : Fin (2 ^ n) → ℂ) (R : Fin (2 ^ m) → ℂ) :
    permVec 2 (extL f) (tensorP 2 Φ R) = tensorP 2 (permVec 2 f Φ) R := by
  funext idx
  obtain ⟨z, rfl⟩ := (digitsP 2 (n + m)).symm.surjective idx
  rw [permVec_apply]
  simp only [tensorP, Equiv.apply_symm_apply, extL, splitLP_append, splitRP_append, permVec_apply]

theorem cnotMap_castAdd {n m : ℕ} (c t : Fin n) :
    (fun z : Fin (n + m) → ZMod 2 => z + Pi.single (Fin.castAdd m t) (z (Fin.castAdd m c)))
      = extL (fun x => x + Pi.single t (x c)) := by
  funext z i
  refine Fin.addCases (fun i => ?_) (fun j => ?_) i
  · simp [extL, Fin.append_left, splitLP, Pi.single_apply, Fin.castAdd_inj]
  · simp [extL, Fin.append_right, splitRP, (castAdd_ne_natAdd t j).symm]

theorem toffoliMap_castAdd {n m : ℕ} (a b c : Fin n) :
    (fun z : Fin (n + m) → ZMod 2 =>
        z + Pi.single (Fin.castAdd m c) (z (Fin.castAdd m a) * z (Fin.castAdd m b)))
      = extL (fun x => x + Pi.single c (x a * x b)) := by
  funext z i
  refine Fin.addCases (fun i => ?_) (fun j => ?_) i
  · simp [extL, Fin.append_left, splitLP, Pi.single_apply, Fin.castAdd_inj]
  · simp [extL, Fin.append_right, splitRP, (castAdd_ne_natAdd c j).symm]

theorem cnot_castAdd_tensorP {n m : ℕ} (c t : Fin n) (h : c ≠ t) (Φ : Fin (2 ^ n) → ℂ)
    (R : Fin (2 ^ m) → ℂ) :
    cnot (Fin.castAdd m c) (Fin.castAdd m t) (castAdd_ne h) (tensorP 2 Φ R)
      = tensorP 2 (cnot c t h Φ) R := by
  unfold cnot
  simp only [cnotEquiv_apply]
  rw [cnotMap_castAdd, permVec_extL_tensorP]

theorem toffoliVec_castAdd_tensorP {n m : ℕ} (a b c : Fin n) (Φ : Fin (2 ^ n) → ℂ)
    (R : Fin (2 ^ m) → ℂ) :
    toffoliVec (Fin.castAdd m a) (Fin.castAdd m b) (Fin.castAdd m c) (tensorP 2 Φ R)
      = tensorP 2 (toffoliVec a b c Φ) R := by
  unfold toffoliVec
  rw [toffoliMap_castAdd, permVec_extL_tensorP]

/-! ### Gadget substitution -/

theorem tensorP_powVecP_add_four {n : ℕ} (f : ZMod 2 → ℂ) (ψ : Fin (2 ^ n) → ℂ) (m : ℕ) :
    tensorP 2 (n := n) (m := m + 4) ψ (powVecP 2 f (m + 4))
      = snocQubit 2 f (snocQubit 2 f (snocQubit 2 f (snocQubit 2 f
          (tensorP 2 ψ (powVecP 2 f m))))) := by
  rw [tensorP_powVecP_succ (m := m + 3), tensorP_powVecP_succ (m := m + 2),
    tensorP_powVecP_succ (m := m + 1), tensorP_powVecP_succ (m := m)]

/-- One Toffoli, with the resources consumed from the end. -/
theorem stabRankP_toffoli_step {M : ℕ} (a b c : Fin M) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (Φ : Fin (2 ^ M) → ℂ) (t : ℕ) :
    stabRankP 2 (tensorP 2 (n := M) (m := 4 * t) (toffoliVec a b c Φ) (magicT (4 * t)))
      ≤ stabRankP 2 (tensorP 2 (n := M) (m := 4 * t + 4) Φ (magicT (4 * t + 4))) := by
  have h := stabRankP_toffoliGadget_le (Fin.castAdd (4 * t) a) (Fin.castAdd (4 * t) b)
    (Fin.castAdd (4 * t) c)
    (snocQubit 2 tAmp (snocQubit 2 tAmp (snocQubit 2 tAmp (snocQubit 2 tAmp
      (tensorP 2 Φ (magicT (4 * t)))))))
  rw [toffoliGadget_eq _ _ _ (castAdd_ne hab) (castAdd_ne hac) (castAdd_ne hbc),
    stabRankP_snocQubit_eq isStabP_pt0, stabRankP_snocQubit_eq isStabP_pt0,
    stabRankP_snocQubit_eq isStabP_pt0, stabRankP_snocQubit_eq isStabP_powVecP_one_two,
    toffoliVec_castAdd_tensorP] at h
  unfold magicT at h ⊢
  rw [tensorP_powVecP_add_four]
  exact h

/-- **Gadget substitution**: `χ(liftGates gs Φ) ≤ χ(Φ ⊗ |T⟩^{⊗ 4 · toffoliCount gs})`. -/
theorem stabRankP_liftGates_le (gs : List (Gate M)) (Φ : Fin (2 ^ M) → ℂ) :
    stabRankP 2 (liftGates gs Φ)
      ≤ stabRankP 2 (tensorP 2 (n := M) (m := 4 * toffoliCount gs) Φ (magicT (4 * toffoliCount gs))) := by
  induction gs generalizing Φ with
  | nil =>
    simp only [liftGates, id, toffoliCount, Nat.mul_zero, magicT, tensorP_powVecP_zero]
    exact le_rfl
  | cons g gs ih =>
    cases g with
    | cnot c t h =>
      simp only [liftGates, Gate.lift, toffoliCount]
      refine le_trans (ih _) (le_of_eq ?_)
      rw [← cnot_castAdd_tensorP, stabRankP_cnot_eq]
    | toffoli a b c hab hac hbc =>
      simp only [liftGates, Gate.lift, toffoliCount]
      exact le_trans (ih _) (stabRankP_toffoli_step a b c hab hac hbc Φ _)

/-! ### Graph states and the finishing operations -/

open Classical in
/-- `Σ_{x : P x} |x, F x⟩` on `n + m` wires. -/
noncomputable def graphVec {n m : ℕ} (P : (Fin n → ZMod 2) → Prop)
    (F : (Fin n → ZMod 2) → (Fin m → ZMod 2)) : Fin (2 ^ (n + m)) → ℂ :=
  fun idx => if P (splitLP (digitsP 2 (n + m) idx))
      ∧ splitRP (digitsP 2 (n + m) idx) = F (splitLP (digitsP 2 (n + m) idx)) then 1 else 0

theorem graphVec_apply {n m : ℕ} (P : (Fin n → ZMod 2) → Prop)
    (F : (Fin n → ZMod 2) → (Fin m → ZMod 2)) (z : Fin (n + m) → ZMod 2) [Decidable (P (splitLP z) ∧ splitRP z = F (splitLP z))] :
    graphVec P F ((digitsP 2 (n + m)).symm z)
      = if P (splitLP z) ∧ splitRP z = F (splitLP z) then 1 else 0 := by
  simp only [graphVec, Equiv.apply_symm_apply]

theorem graphVec_congr {n m : ℕ} {P P' : (Fin n → ZMod 2) → Prop}
    {F : (Fin n → ZMod 2) → (Fin m → ZMod 2)} (h : ∀ x, P x ↔ P' x) :
    graphVec P F = graphVec P' F := by
  classical
  funext idx
  simp only [graphVec]
  exact if_congr (by rw [h]) rfl rfl

/-- Remove the last fresh wire: erase it (`none`) or fix it to `a` (`some a`). -/
noncomputable def finishOp {N : ℕ} : Option (ZMod 2) → (Fin (2 ^ (N + 1)) → ℂ) → (Fin (2 ^ N) → ℂ)
  | none => plusSlice
  | some a => fun v => sliceP 2 v a

theorem stabRankP_finishOp_le {N : ℕ} (o : Option (ZMod 2)) (v : Fin (2 ^ (N + 1)) → ℂ) :
    stabRankP 2 (finishOp o v) ≤ stabRankP 2 v := by
  cases o with
  | none => exact stabRankP_plusSlice_le v
  | some a => exact stabRankP_sliceP_le v a

/-- Remove the `m` fresh wires from the end. -/
noncomputable def finish {n : ℕ} : (m : ℕ) → (Fin m → Option (ZMod 2)) →
    (Fin (2 ^ (n + m)) → ℂ) → (Fin (2 ^ n) → ℂ)
  | 0, _, v => v
  | m + 1, ops, v => finish m (fun j => ops (Fin.castSucc j)) (finishOp (ops (Fin.last m)) v)

theorem stabRankP_finish_le {n : ℕ} (m : ℕ) (ops : Fin m → Option (ZMod 2))
    (v : Fin (2 ^ (n + m)) → ℂ) : stabRankP 2 (finish m ops v) ≤ stabRankP 2 v := by
  induction m with
  | zero => exact le_rfl
  | succ m ih =>
    simp only [finish]
    exact le_trans (ih _ _) (stabRankP_finishOp_le _ _)

theorem splitLP_snoc' {n m : ℕ} (z : Fin (n + m) → ZMod 2) (a : ZMod 2) :
    splitLP (n := n) (m := m + 1) (Fin.snoc z a) = splitLP z := splitLP_snoc z a

theorem finishOp_none_graphVec {n m : ℕ} (P : (Fin n → ZMod 2) → Prop)
    (F : (Fin n → ZMod 2) → (Fin (m + 1) → ZMod 2)) :
    finishOp none (graphVec (n := n) (m := m + 1) P F)
      = graphVec (n := n) (m := m) P (fun x => Fin.init (F x)) := by
  classical
  funext idx
  obtain ⟨z, rfl⟩ := (digitsP 2 (n + m)).symm.surjective idx
  simp only [finishOp]
  erw [plusSlice_apply, graphVec_apply, graphVec_apply, graphVec_apply, splitLP_snoc',
    splitLP_snoc', splitRP_snoc, splitRP_snoc]
  by_cases hP : P (splitLP z)
  · simp only [hP, true_and]
    conv_lhs => rw [← Fin.snoc_init_self (F (splitLP z))]
    simp only [Fin.snoc_inj]
    rcases zmod2_cases (F (splitLP z) (Fin.last m)) with h | h <;> rw [h] <;>
      by_cases hz : splitRP z = Fin.init (F (splitLP z)) <;>
      simp [hz, zmod2_one_ne_zero.symm]
  · simp [hP]

theorem finishOp_some_graphVec {n m : ℕ} (P : (Fin n → ZMod 2) → Prop)
    (F : (Fin n → ZMod 2) → (Fin (m + 1) → ZMod 2)) (a : ZMod 2) :
    finishOp (some a) (graphVec (n := n) (m := m + 1) P F)
      = graphVec (n := n) (m := m) (fun x => P x ∧ F x (Fin.last m) = a)
          (fun x => Fin.init (F x)) := by
  classical
  funext idx
  obtain ⟨z, rfl⟩ := (digitsP 2 (n + m)).symm.surjective idx
  simp only [finishOp]
  erw [sliceP_apply', graphVec_apply, graphVec_apply, splitLP_snoc', splitRP_snoc]
  conv_lhs => rw [← Fin.snoc_init_self (F (splitLP z))]
  simp only [Fin.snoc_inj]
  by_cases hP : P (splitLP z)
  · by_cases hz : splitRP z = Fin.init (F (splitLP z))
    · by_cases ha : F (splitLP z) (Fin.last m) = a
      · simp [hP, hz, ha]
      · simp [hP, hz, ha, Ne.symm ha]
    · simp [hP, hz]
  · simp [hP]

/-- The finishing operations turn a graph state into the indicator of the
    strings whose digit wires carry the prescribed values. -/
theorem finish_graphVec {n : ℕ} (m : ℕ) (ops : Fin m → Option (ZMod 2))
    (P : (Fin n → ZMod 2) → Prop) (F : (Fin n → ZMod 2) → (Fin m → ZMod 2)) :
    finish m ops (graphVec P F)
      = graphVec (n := n) (m := 0) (fun x => P x ∧ ∀ j a, ops j = some a → F x j = a)
          (fun _ => Fin.elim0) := by
  induction m generalizing P with
  | zero =>
    simp only [finish]
    have hF : F = fun _ => Fin.elim0 := funext fun x => funext fun j => j.elim0
    rw [hF]
    refine graphVec_congr fun x => ?_
    constructor
    · intro h
      exact ⟨h, fun j => j.elim0⟩
    · intro h
      exact h.1
  | succ m ih =>
    simp only [finish]
    rcases h : ops (Fin.last m) with _ | a
    · rw [finishOp_none_graphVec, ih]
      refine graphVec_congr fun x => ?_
      simp only [Fin.forall_fin_succ', h, Fin.init, and_congr_right_iff]
      intro _
      constructor
      · intro hf
        exact ⟨hf, fun a h' => by cases h'⟩
      · intro hf
        exact hf.1
    · rw [finishOp_some_graphVec, ih]
      refine graphVec_congr fun x => ?_
      simp only [Fin.forall_fin_succ', h, Fin.init, and_assoc]
      constructor
      · rintro ⟨hP, ha, hf⟩
        exact ⟨hP, hf, fun a' h' => by rw [← Option.some.inj h']; exact ha⟩
      · rintro ⟨hP, hf, ha⟩
        exact ⟨hP, ha a rfl, hf⟩

theorem splitLP_zero {n : ℕ} (z : Fin (n + 0) → ZMod 2) : splitLP (n := n) (m := 0) z = z := by
  funext i
  rfl

/-- With no fresh wire left, a graph state is the indicator of `P`; when `P`
    is `hammingWeight x = k`, it is the Dicke vector. -/
theorem graphVec_zero_eq_dickeVec {n k : ℕ} (P : (Fin n → ZMod 2) → Prop)
    (F : (Fin n → ZMod 2) → (Fin 0 → ZMod 2)) (hP : ∀ x, P x ↔ hammingWeight x = k) :
    graphVec (n := n) (m := 0) P F = dickeVec n k := by
  classical
  funext idx
  obtain ⟨z, rfl⟩ := (digitsP 2 (n + 0)).symm.surjective idx
  rw [graphVec_apply, splitLP_zero]
  have e : digitsP 2 n ((digitsP 2 (n + 0)).symm z) = z := Equiv.apply_symm_apply _ _
  simp only [dickeVec, e, hP]
  have h0 : splitRP (n := n) (m := 0) z = F z := funext fun j => j.elim0
  simp [h0]

/-! ### The start state and the circuit map -/

/-- `|+⟩^{⊗ n} ⊗ |0⟩^{⊗ m}`, unnormalized. -/
noncomputable def startVec (n m : ℕ) : Fin (2 ^ (n + m)) → ℂ :=
  tensorP 2 (powVecP 2 (fun _ => (1 : ℂ)) n) (powVecP 2 pt0 m)

theorem isStabP_powVecP_zero (f : ZMod 2 → ℂ) : IsStabP 2 (powVecP 2 f 0) := by
  have h : powVecP 2 f 0 = Pi.single ((digitsP 2 0).symm Fin.elim0) (1 : ℂ) := by
    funext idx
    rw [eq_of_fin_pow_zero idx ((digitsP 2 0).symm Fin.elim0)]
    simp [powVecP]
  rw [h]
  exact isStabP_single 2 0 _

theorem isStabP_powVecP (f : ZMod 2 → ℂ) (hf : IsStabP 2 (powVecP 2 f 1)) (m : ℕ) :
    IsStabP 2 (powVecP 2 f m) := by
  induction m with
  | zero => exact isStabP_powVecP_zero f
  | succ m ih =>
    rw [← tensorP_powVecP]
    exact ih.tensor hf

theorem isStabP_start (n m : ℕ) : IsStabP 2 (startVec n m) :=
  (isStabP_powVecP _ isStabP_powVecP_one_const n).tensor (isStabP_powVecP _ isStabP_pt0 m)

theorem prod_pt0 {m : ℕ} (y : Fin m → ZMod 2) : ∏ j, pt0 (y j) = if y = 0 then 1 else 0 := by
  by_cases hy : y = 0
  · subst hy
    simp [pt0]
  · rw [if_neg hy]
    obtain ⟨j, hj⟩ := Function.ne_iff.mp hy
    rw [Pi.zero_apply] at hj
    exact Finset.prod_eq_zero (Finset.mem_univ j) (by simp [pt0, hj])

theorem startVec_apply (n m : ℕ) (z : Fin (n + m) → ZMod 2) :
    startVec n m ((digitsP 2 (n + m)).symm z) = if splitRP z = 0 then 1 else 0 := by
  simp only [startVec, tensorP, Equiv.apply_symm_apply, powVecP, Finset.prod_const_one, one_mul]
  exact prod_pt0 _

/-- Every gate writes a fresh wire (index at least `n`). -/
def FreshTargets (n : ℕ) {m : ℕ} (gs : List (Gate (n + m))) : Prop :=
  ∀ g ∈ gs, n ≤ (Gate.target g).val

instance (n : ℕ) {m : ℕ} (gs : List (Gate (n + m))) : Decidable (FreshTargets n gs) :=
  List.decidableBAll _ gs

theorem Gate.eval_castAdd {n m : ℕ} (g : Gate (n + m)) (hg : n ≤ (Gate.target g).val)
    (x : Fin (n + m) → ZMod 2) (i : Fin n) :
    g.eval x (Fin.castAdd m i) = x (Fin.castAdd m i) := by
  apply Gate.eval_apply_of_ne
  intro h
  have := congrArg Fin.val h
  simp only [Fin.val_castAdd] at this
  omega

theorem evalGates_castAdd {n m : ℕ} (gs : List (Gate (n + m))) (hgs : FreshTargets n gs)
    (x : Fin (n + m) → ZMod 2) (i : Fin n) :
    evalGates gs x (Fin.castAdd m i) = x (Fin.castAdd m i) := by
  induction gs generalizing x with
  | nil => rfl
  | cons g gs ih =>
    simp only [evalGates]
    rw [ih (fun g' hg' => hgs g' (List.mem_cons_of_mem g hg')),
      Gate.eval_castAdd g (hgs g (List.mem_cons_self ..))]

theorem splitLP_evalGates {n m : ℕ} (gs : List (Gate (n + m))) (hgs : FreshTargets n gs)
    (x : Fin (n + m) → ZMod 2) : splitLP (evalGates gs x) = splitLP x := by
  funext i
  exact evalGates_castAdd gs hgs x i

/-- The fresh-wire function computed by the circuit on input `(x, 0)`. -/
def circuitF {n m : ℕ} (gs : List (Gate (n + m))) (x : Fin n → ZMod 2) : Fin m → ZMod 2 :=
  splitRP (evalGates gs (Fin.append x 0))

/-- **The circuit map on the start state is the graph of `circuitF`.** -/
theorem liftGates_start {n m : ℕ} (gs : List (Gate (n + m))) (hgs : FreshTargets n gs) :
    liftGates gs (startVec n m) = graphVec (fun _ => True) (circuitF gs) := by
  classical
  funext idx
  obtain ⟨z, rfl⟩ := (digitsP 2 (n + m)).symm.surjective idx
  rw [liftGates_eq_permVec, permVec_apply, startVec_apply, graphVec_apply]
  simp only [true_and]
  congr 1
  apply propext
  constructor
  · intro h
    have hz : z = evalGates gs (Fin.append (splitLP z) 0) := by
      have e1 : pullGates gs z = Fin.append (splitLP z) 0 := by
        rw [← append_splitLP_splitRP (pullGates gs z), h]
        congr 1
        rw [← evalGates_pullGates gs z, splitLP_evalGates gs hgs, evalGates_pullGates]
      rw [← e1, evalGates_pullGates]
    rw [circuitF, ← hz]
  · intro h
    have hw : evalGates gs (Fin.append (splitLP z) 0) = z := by
      conv_rhs => rw [← append_splitLP_splitRP z]
      rw [h, circuitF]
      conv_lhs => rw [← append_splitLP_splitRP (evalGates gs (Fin.append (splitLP z) 0))]
      rw [splitLP_evalGates gs hgs, splitLP_append]
    rw [← hw, pullGates_evalGates, splitRP_append]

/-! ### The transfer from an explicit circuit -/

/-- **The transfer theorem from a weight circuit.** If every gate writes a
    fresh wire and the final operations `ops` select, on the digit wires,
    exactly the strings of Hamming weight `k`, then
    `χ(D(n, k)) ≤ χ(|T⟩^{⊗ 4 · toffoliCount gs})`. -/
theorem transfer_of_circuit {n m : ℕ} (gs : List (Gate (n + m))) (hgs : FreshTargets n gs)
    (ops : Fin m → Option (ZMod 2)) (k : ℕ)
    (hclass : ∀ x : Fin n → ZMod 2,
      (∀ j a, ops j = some a → circuitF gs x j = a) ↔ hammingWeight x = k) :
    stabRankP 2 (dickeVec n k) ≤ stabRankP 2 (magicT (4 * toffoliCount gs)) := by
  have h1 : dickeVec n k = finish m ops (liftGates gs (startVec n m)) := by
    rw [liftGates_start gs hgs, finish_graphVec]
    symm
    exact graphVec_zero_eq_dickeVec _ _ fun x => by simp only [true_and]; exact hclass x
  rw [h1]
  refine le_trans (stabRankP_finish_le m ops _) (le_trans (stabRankP_liftGates_le gs _) ?_)
  refine le_trans (stabRankP_tensor_le _ _) ?_
  have hs : stabRankP 2 (startVec n m) ≤ 1 := stabRankP_le_one_of_isStabP (isStabP_start n m)
  calc stabRankP 2 (startVec n m) * stabRankP 2 (magicT (4 * toffoliCount gs))
      ≤ 1 * stabRankP 2 (magicT (4 * toffoliCount gs)) := Nat.mul_le_mul_right _ hs
    _ = _ := one_mul _

end StabRank
