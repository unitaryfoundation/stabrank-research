/-
**The sixteen-edge tile** (Theorem `thm:tile16`, Section 6.1 of the paper):
the graph `G` on the seven vertices `0, …, 6` consisting of `K_6` on
`B = {1, …, 6}` and the pendant edge `{0, 6}`, with `|E(G)| = 16` and
`χ(G) = 3`.

Upper bound: the explicit decomposition, Equation (tile16) of the paper,

  1_{E(G)} = (1/2) 1_A - (1/2) τ_A + (|e_0 + e_6⟩ - |e_B⟩),

with `A = {x : x_0 = 0, |x_B| even}` (a flat of dimension five), `τ_A` the
vector with amplitude `(-1)^{C(|x_B|, 2)}` on `A` and `0` elsewhere, and the
two-point term on the line `{e_0 + e_6, e_B}` with phases `(+1, -1)`. Each
term is a `stabTerm 2 7 k x0 W Q l` with the pivot columns of `W`, as in the
witness modules `Dicke/Dicke*Rank*.lean`, and the identity is decided by
the kernel on integer vectors in the basis `B4 = (1, √2, i, √2 i)` at all
128 digit strings (`key`), then carried to `ℂ` by `ev_termZ`. In the
parametrization `x = Σ_j y_j (e_j + e_6)` of `A` the phase of `τ_A` is
`(-1)^{C(|y|, 2) + |y|}`, which is the strictly upper triangular `Q` with
`l = 2` on every generator.

Lower bound: fixing the last coordinate (the hub `6`) to `1` leaves the six
edges at the hub, that is `W_6 = dickeVec 6 1`, of rank `3` by the W theorem
(`w_theorem`), and slicing does not increase the rank
(`stabRankP_sliceP_le`).

The data are those of
`attacks/dicke-program/proofs/tile_hit_ctrl_G16=K6+pend.json` with the
vertices relabeled so that the hub is the last coordinate.
-/
import Dicke.Layer.Hypergraph

set_option linter.style.longLine false

namespace StabRank

open Stabilizer

/-- The edge predicate of the tile: an edge of `K_6` on `{1, …, 6}` (`x_0 = 0`
    and weight two), or the pendant edge `{0, 6}`. -/
def tile16Pred (x : Fin 7 → ZMod 2) : Prop :=
  (x 0 = 0 ∧ hammingWeight x = 2) ∨ x = ![1, 0, 0, 0, 0, 0, 1]

instance : DecidablePred tile16Pred := fun x => by
  unfold tile16Pred
  infer_instance

/-- The edge set of the tile, as strings in `Fin 7 → ZMod 2`. -/
def tile16Edges : Finset (Fin 7 → ZMod 2) := Finset.univ.filter tile16Pred

theorem mem_tile16Edges (x : Fin 7 → ZMod 2) : x ∈ tile16Edges ↔ tile16Pred x := by
  simp [tile16Edges]

/-- The tile has sixteen edges. -/
theorem tile16Edges_card : tile16Edges.card = 16 := by
  decide +kernel

namespace Tile16

/-- The amplitude of the indicator as an integer vector in the basis `B4`. -/
def tgt (x : Fin 7 → ZMod 2) : Fin 4 → ℤ := if tile16Pred x then unitZ 1 else 0

theorem edgeInd_eq_ev (idx : Fin (2 ^ 7)) :
    edgeInd 7 tile16Edges idx = ev B4 (tgt (digitsP 2 7 idx)) := by
  unfold edgeInd tgt
  simp only [mem_tile16Edges]
  split_ifs
  · rw [ev_unitZ B4 (by norm_num) B4_zero]
    simp
  · rw [ev_zero]

/-- The scalar in front of the target: none. -/
noncomputable def scalar : ℂ := 1

def x0_0 : Fin 7 → ZMod 2 := ![0, 0, 0, 0, 0, 0, 0]
def W0 : Fin 5 → Fin 7 → ZMod 2 := ![![0, 1, 0, 0, 0, 0, 1], ![0, 0, 1, 0, 0, 0, 1], ![0, 0, 0, 1, 0, 0, 1], ![0, 0, 0, 0, 1, 0, 1], ![0, 0, 0, 0, 0, 1, 1]]
def Q0 : Fin 5 → Fin 5 → ZMod 2 := ![![0, 0, 0, 0, 0], ![0, 0, 0, 0, 0], ![0, 0, 0, 0, 0], ![0, 0, 0, 0, 0], ![0, 0, 0, 0, 0]]
def l0 : Fin 5 → ZMod (stabPeriod 2) := ![0, 0, 0, 0, 0]
def piv0 : Fin 5 → Fin 7 := ![1, 2, 3, 4, 5]
theorem piv0_ok : ∀ j j', W0 j (piv0 j') = if j = j' then 1 else 0 := by
  decide +kernel
noncomputable def t0 : Fin (2 ^ 7) → ℂ := stabTerm 2 7 5 x0_0 W0 Q0 l0
theorem t0_isStab : IsStabP 2 t0 :=
  isStabP_stabTerm 2 7 5 _ _ _ _ (affinePtP_injective_of_pivots _ _ piv0 piv0_ok)
def C0 : Fin 4 → ℤ := ![1, 0, 0, 0]

def x0_1 : Fin 7 → ZMod 2 := ![0, 0, 0, 0, 0, 0, 0]
def W1 : Fin 5 → Fin 7 → ZMod 2 := ![![0, 1, 0, 0, 0, 0, 1], ![0, 0, 1, 0, 0, 0, 1], ![0, 0, 0, 1, 0, 0, 1], ![0, 0, 0, 0, 1, 0, 1], ![0, 0, 0, 0, 0, 1, 1]]
def Q1 : Fin 5 → Fin 5 → ZMod 2 := ![![0, 1, 1, 1, 1], ![0, 0, 1, 1, 1], ![0, 0, 0, 1, 1], ![0, 0, 0, 0, 1], ![0, 0, 0, 0, 0]]
def l1 : Fin 5 → ZMod (stabPeriod 2) := ![2, 2, 2, 2, 2]
def piv1 : Fin 5 → Fin 7 := ![1, 2, 3, 4, 5]
theorem piv1_ok : ∀ j j', W1 j (piv1 j') = if j = j' then 1 else 0 := by
  decide +kernel
noncomputable def t1 : Fin (2 ^ 7) → ℂ := stabTerm 2 7 5 x0_1 W1 Q1 l1
theorem t1_isStab : IsStabP 2 t1 :=
  isStabP_stabTerm 2 7 5 _ _ _ _ (affinePtP_injective_of_pivots _ _ piv1 piv1_ok)
def C1 : Fin 4 → ℤ := ![(-1), 0, 0, 0]

def x0_2 : Fin 7 → ZMod 2 := ![1, 0, 0, 0, 0, 0, 1]
def W2 : Fin 1 → Fin 7 → ZMod 2 := ![![1, 1, 1, 1, 1, 1, 0]]
def Q2 : Fin 1 → Fin 1 → ZMod 2 := ![![0]]
def l2 : Fin 1 → ZMod (stabPeriod 2) := ![2]
def piv2 : Fin 1 → Fin 7 := ![0]
theorem piv2_ok : ∀ j j', W2 j (piv2 j') = if j = j' then 1 else 0 := by
  decide +kernel
noncomputable def t2 : Fin (2 ^ 7) → ℂ := stabTerm 2 7 1 x0_2 W2 Q2 l2
theorem t2_isStab : IsStabP 2 t2 :=
  isStabP_stabTerm 2 7 1 _ _ _ _ (affinePtP_injective_of_pivots _ _ piv2 piv2_ok)
def C2 : Fin 4 → ℤ := ![2, 0, 0, 0]

def Den : ℤ := 2

/-- The integer side of `Σ_j C_j · σ_j` at a digit string. -/
def rhsZ (x : Fin 7 → ZMod 2) : Fin 4 → ℤ :=
  termZ MI4 C0 x0_0 W0 Q0 l0 piv0 x
    + termZ MI4 C1 x0_1 W1 Q1 l1 piv1 x
    + termZ MI4 C2 x0_2 W2 Q2 l2 piv2 x

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
/-- The identity on integer vectors, decided by the kernel at every index. -/
theorem key : ∀ idx : Fin (2 ^ 7), Den • tgt (digitsP 2 7 idx) = rhsZ (digitsP 2 7 idx) := by
  decide +kernel

noncomputable def terms : Fin 3 → (Fin (2 ^ 7) → ℂ) :=
  ![t0, t1, t2]
def Cs : Fin 3 → Fin 4 → ℤ := ![C0, C1, C2]

theorem terms_isStab : ∀ j, IsStabP 2 (terms j) := by
  intro j
  fin_cases j
  exacts [t0_isStab, t1_isStab, t2_isStab]

set_option linter.unusedSimpArgs false in
/-- **Equation (tile16)**: the indicator of the tile as a combination of the
    three terms. -/
theorem target_eq : edgeInd 7 tile16Edges = ∑ j, (scalar / 2 * ev B4 (Cs j)) • terms j := by
  funext idx
  have hk := congrArg (ev B4) (key idx)
  rw [ev_zsmul] at hk
  simp only [rhsZ, ev_add, Den, Int.cast_one, Int.cast_ofNat, one_mul, ev_termZ B4 MI4_represents piv0_ok, ev_termZ B4 MI4_represents piv1_ok, ev_termZ B4 MI4_represents piv2_ok] at hk
  have ht : edgeInd 7 tile16Edges idx = scalar * ev B4 (tgt (digitsP 2 7 idx)) := by
    have h := edgeInd_eq_ev idx
    unfold scalar
    linear_combination h
  rw [Finset.sum_apply, ht]
  simp only [Pi.smul_apply, smul_eq_mul, Fin.sum_univ_succ, Fin.sum_univ_zero, Matrix.cons_val_zero,
    Matrix.cons_val_succ, add_zero, terms, Cs, t0, t1, t2, stabTerm]
  linear_combination (scalar / 2) * hk

end Tile16

/-- **`χ(G) ≤ 3` for the sixteen-edge tile.** -/
theorem tile16_stabRankP_le_three : stabRankP 2 (edgeInd 7 tile16Edges) ≤ 3 :=
  stabRankP_le_of_terms 2 Tile16.terms _ Tile16.terms_isStab Tile16.target_eq

/-- Fixing the hub to `1` leaves the star at the hub, `W_6`. -/
theorem tile16_sliceP_one : sliceP 2 (edgeInd 7 tile16Edges) 1 = wVec 6 := by
  have key : ∀ x : Fin 6 → ZMod 2,
      tile16Pred (Fin.snoc x 1 : Fin 7 → ZMod 2) ↔ hammingWeight x = 1 := by
    decide +kernel
  funext idx
  simp only [sliceP, edgeInd, wVec, dickeVec, Equiv.apply_symm_apply, mem_tile16Edges, key]

/-- **`χ(G) ≥ 3`**: the slice at the hub is `W_6`, of rank `3`. -/
theorem three_le_tile16_stabRankP : 3 ≤ stabRankP 2 (edgeInd 7 tile16Edges) := by
  have h := stabRankP_sliceP_le (edgeInd 7 tile16Edges) 1
  rw [tile16_sliceP_one, w_theorem] at h
  omega

/-- **The sixteen-edge tile has rank exactly `3`** (Theorem `thm:tile16`, the
    finite statement): with `tile16Edges_card`, the efficiency `16/3`, so
    `c*_2 ≤ 3/16`. -/
theorem tile16_stabRankP_eq_three : stabRankP 2 (edgeInd 7 tile16Edges) = 3 :=
  le_antisymm tile16_stabRankP_le_three three_le_tile16_stabRankP

end StabRank
