/-
Spectator wires, and the states of the converse transfer.

A gate on a wire `i` commutes with multiplication by any function `d` of the
digit string that does not depend on `x_i` (`Spectator d i`): `cnot_dmul`,
`sgate_dmul`, `had_dmul`, `zproj_dmul`, `xproj_dmul`, where `dmul d v` is
`x ↦ d x * v x`. This is how the converse-transfer identities are reduced to
their active wires: a state of the form `(spectator factor) * (core on the
active wires)` is mapped to `(spectator factor) * (image of the core)`, and
the image of the core is a finite case check.

The states are `cczState B h`: the product amplitude `∏_w h w (x_w)`
(`mixVec h`) times the CCZ phases `(-1)^(x_a x_b x_g)` of the triples
`(a, b, g) ∈ B`. With `B = ∅` this is a product vector; with `h = 1` on a
triple it is a CCZ state on those wires.
-/
import Dicke.Bridge

namespace StabRank

open Stabilizer

/-! ### Spectator functions -/

/-- `d` does not depend on the digit at wire `i`. -/
def Spectator {M : ℕ} (d : (Fin M → ZMod 2) → ℂ) (i : Fin M) : Prop :=
  ∀ x a, d (Function.update x i a) = d x

theorem Spectator.add_single {M : ℕ} {d : (Fin M → ZMod 2) → ℂ} {i : Fin M}
    (hd : Spectator d i) (x : Fin M → ZMod 2) (v : ZMod 2) : d (x + Pi.single i v) = d x := by
  rw [add_single_eq_update]
  exact hd x _

theorem Spectator.mul {M : ℕ} {d d' : (Fin M → ZMod 2) → ℂ} {i : Fin M}
    (hd : Spectator d i) (hd' : Spectator d' i) : Spectator (fun x => d x * d' x) i := by
  intro x a
  simp only [hd x a, hd' x a]

theorem Spectator.prod {M : ℕ} {ι : Type*} (s : Finset ι) (d : ι → (Fin M → ZMod 2) → ℂ)
    {i : Fin M} (hd : ∀ t ∈ s, Spectator (d t) i) : Spectator (fun x => ∏ t ∈ s, d t x) i := by
  intro x a
  exact Finset.prod_congr rfl fun t ht => hd t ht x a

theorem spectator_amp {M : ℕ} (h : Fin M → ZMod 2 → ℂ) {w i : Fin M} (hw : w ≠ i) :
    Spectator (fun x => h w (x w)) i := by
  intro x a
  simp [Function.update_of_ne hw]

theorem spectator_prod_amp {M : ℕ} (h : Fin M → ZMod 2 → ℂ) (s : Finset (Fin M)) {i : Fin M}
    (hi : i ∉ s) : Spectator (fun x => ∏ w ∈ s, h w (x w)) i :=
  Spectator.prod s (fun w x => h w (x w)) fun _ hw => spectator_amp h (fun e => hi (e ▸ hw))

/-! ### Multiplication by a function of the digit string -/

/-- `x ↦ d x * v x`. -/
noncomputable def dmul {M : ℕ} (d : (Fin M → ZMod 2) → ℂ) (v : Fin (2 ^ M) → ℂ) :
    Fin (2 ^ M) → ℂ :=
  fun idx => d (digitsP 2 M idx) * v idx

theorem dmul_apply {M : ℕ} (d : (Fin M → ZMod 2) → ℂ) (v : Fin (2 ^ M) → ℂ) (x : Fin M → ZMod 2) :
    dmul d v ((digitsP 2 M).symm x) = d x * v ((digitsP 2 M).symm x) := by
  simp [dmul]

theorem dmul_smul {M : ℕ} (d : (Fin M → ZMod 2) → ℂ) (c : ℂ) (v : Fin (2 ^ M) → ℂ) :
    dmul d (c • v) = c • dmul d v := by
  funext idx
  simp only [dmul, Pi.smul_apply, smul_eq_mul]
  ring

theorem cnot_dmul {M : ℕ} (c t : Fin M) (hct : c ≠ t) {d : (Fin M → ZMod 2) → ℂ}
    (hd : Spectator d t) (v : Fin (2 ^ M) → ℂ) :
    cnot c t hct (dmul d v) = dmul d (cnot c t hct v) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 M).symm.surjective idx
  rw [cnot_apply, dmul_apply, dmul_apply, cnot_apply, hd.add_single]

theorem sgate_dmul {M : ℕ} (i : Fin M) (k : ℕ) (d : (Fin M → ZMod 2) → ℂ) (v : Fin (2 ^ M) → ℂ) :
    sgate i k (dmul d v) = dmul d (sgate i k v) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 M).symm.surjective idx
  rw [sgate_apply, dmul_apply, dmul_apply, sgate_apply]
  ring

theorem had_dmul {m : ℕ} (i : Fin (m + 1)) {d : (Fin (m + 1) → ZMod 2) → ℂ} (hd : Spectator d i)
    (v : Fin (2 ^ (m + 1)) → ℂ) : had i (dmul d v) = dmul d (had i v) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [had_apply, dmul_apply, dmul_apply, dmul_apply, had_apply, hd, hd]
  ring

theorem zproj_dmul {m : ℕ} (i : Fin (m + 1)) (a : ZMod 2) (d : (Fin (m + 1) → ZMod 2) → ℂ)
    (v : Fin (2 ^ (m + 1)) → ℂ) : zproj i a (dmul d v) = dmul d (zproj i a v) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [zproj_apply, dmul_apply, dmul_apply, zproj_apply]
  split_ifs <;> simp

theorem xproj_dmul {m : ℕ} (i : Fin (m + 1)) {d : (Fin (m + 1) → ZMod 2) → ℂ} (hd : Spectator d i)
    (v : Fin (2 ^ (m + 1)) → ℂ) : xproj i (dmul d v) = dmul d (xproj i v) := by
  funext idx
  obtain ⟨x, rfl⟩ := (digitsP 2 (m + 1)).symm.surjective idx
  rw [xproj_apply, dmul_apply, dmul_apply, dmul_apply, xproj_apply, hd.add_single]
  ring

/-! ### Products over all wires with a few wires singled out -/

theorem prod_split1 {M : ℕ} (F : Fin M → ℂ) (a : Fin M) :
    ∏ w, F w = F a * ∏ w ∈ Finset.univ.erase a, F w :=
  (Finset.mul_prod_erase Finset.univ F (Finset.mem_univ a)).symm

theorem prod_erase_split {M : ℕ} (F : Fin M → ℂ) (s : Finset (Fin M)) {a : Fin M} (ha : a ∈ s) :
    ∏ w ∈ s, F w = F a * ∏ w ∈ s.erase a, F w :=
  (Finset.mul_prod_erase s F ha).symm

/-! ### The CCZ-block states -/

/-- The CCZ phase of a triple of wires. -/
noncomputable def cczPhase {M : ℕ} (t : Fin M × Fin M × Fin M) (x : Fin M → ZMod 2) : ℂ :=
  (-1) ^ ((x t.1).val * (x t.2.1).val * (x t.2.2).val)

theorem spectator_cczPhase {M : ℕ} (t : Fin M × Fin M × Fin M) {i : Fin M} (h1 : t.1 ≠ i)
    (h2 : t.2.1 ≠ i) (h3 : t.2.2 ≠ i) : Spectator (cczPhase t) i := by
  intro x a
  simp [cczPhase, Function.update_of_ne h1, Function.update_of_ne h2, Function.update_of_ne h3]

/-- The product amplitude `h` with the CCZ phases of the triples in `B`. -/
noncomputable def cczState {M : ℕ} (B : Finset (Fin M × Fin M × Fin M)) (h : Fin M → ZMod 2 → ℂ) :
    Fin (2 ^ M) → ℂ :=
  fun idx => (∏ t ∈ B, cczPhase t (digitsP 2 M idx)) * ∏ w, h w (digitsP 2 M idx w)

theorem cczState_apply {M : ℕ} (B : Finset (Fin M × Fin M × Fin M)) (h : Fin M → ZMod 2 → ℂ)
    (x : Fin M → ZMod 2) :
    cczState B h ((digitsP 2 M).symm x) = (∏ t ∈ B, cczPhase t x) * ∏ w, h w (x w) := by
  simp [cczState]

theorem cczState_empty {M : ℕ} (h : Fin M → ZMod 2 → ℂ) : cczState ∅ h = mixVec h := by
  funext idx
  simp [cczState, mixVec]

/-- The triples of wires, reindexed into a register with one more wire. -/
def castSuccTriple (M : ℕ) : (Fin M × Fin M × Fin M) ↪ (Fin (M + 1) × Fin (M + 1) × Fin (M + 1)) :=
  ⟨fun t => (Fin.castSucc t.1, Fin.castSucc t.2.1, Fin.castSucc t.2.2), fun t t' e => by
    simp only [Prod.mk.injEq, Fin.castSucc_inj] at e
    exact Prod.ext e.1 (Prod.ext e.2.1 e.2.2)⟩

theorem castSuccTriple_apply {M : ℕ} (t : Fin M × Fin M × Fin M) :
    castSuccTriple M t = (Fin.castSucc t.1, Fin.castSucc t.2.1, Fin.castSucc t.2.2) := rfl

/-- Appending a wire to a `cczState`. -/
theorem cczState_snocQubit {M : ℕ} (B : Finset (Fin M × Fin M × Fin M)) (h : Fin M → ZMod 2 → ℂ)
    (f : ZMod 2 → ℂ) :
    snocQubit 2 f (cczState B h) = cczState (B.map (castSuccTriple M)) (Fin.snoc h f) := by
  funext idx
  obtain ⟨y, rfl⟩ := (digitsP 2 (M + 1)).symm.surjective idx
  rw [snocQubit_apply', cczState_apply, cczState_apply, Finset.prod_map, Fin.prod_univ_castSucc]
  simp only [castSuccTriple_apply, Fin.snoc_castSucc, Fin.snoc_last]
  have : ∀ t : Fin M × Fin M × Fin M, cczPhase t (Fin.init y)
      = cczPhase (Fin.castSucc t.1, Fin.castSucc t.2.1, Fin.castSucc t.2.2) y := by
    intro t
    simp [cczPhase, Fin.init]
  simp only [this, Fin.init]
  ring

end StabRank
