/-
**The thirty-six-edge tile** (Proposition `prop:records`, the case `k = 3`):
the `3`-uniform hypergraph on the eight vertices `0, …, 7` consisting of the
complete `K^{(3)}_7` on `{0, …, 6}` and the one edge `{0, 1, 7}` through the
eighth vertex, with `36` edges and rank `3`.

Upper bound: the explicit decomposition, Equation (tile36) of the paper,

  1_{E(K^{(3)}_7)} + |e_0 + e_1 + e_7⟩
    = (1/2) 1_A - (1/2) τ_A + (|e_0 + e_1 + e_7⟩ - |1^7 0⟩),

with `A = {x : x_7 = 0, |x| odd}` (a flat of dimension six), `τ_A` the
vector with amplitude `(-1)^{C(|x|, 2)}` on `A` and `0` elsewhere, and the
two-point term on the line `{e_0 + e_1 + e_7, 1^7 0}` with phases
`(+1, -1)`. Each term is a `stabTerm 2 8 k x0 W Q l` with the pivot columns
of `W`, and the identity is decided by the kernel on integer vectors in the
basis `B4` at all 256 digit strings (`key`), as in `Dicke.Layer.Tile16`. In
the parametrization `x = e_0 + Σ_j y_j (e_0 + e_j)` of `A` the phase of
`τ_A` is `(-1)^{C(|y|, 2)}`, the strictly upper triangular `Q` with `l = 0`.

Lower bound: fixing the last coordinate (the eighth vertex) to `0` leaves
`K^{(3)}_7`, that is `dickeVec 7 3`, of rank at least `3` by the linear lower
bound `dicke_linear_lower` (`⌈(7 - 3 + 1)/2⌉ = 3`), and slicing does not
increase the rank.

The data are those of
`attacks/dicke-program/proofs/tile_hit_ctrl_T36=K7^3+f.json` with the base
point of the flat moved from `e_6` to `e_0`.
-/
import Dicke.Layer.Hypergraph

set_option linter.style.longLine false

namespace StabRank

open Stabilizer

/-- The edge predicate of the tile: an edge of `K^{(3)}_7` on `{0, …, 6}`
    (`x_7 = 0` and weight three), or the edge `{0, 1, 7}`. -/
def tile36Pred (x : Fin 8 → ZMod 2) : Prop :=
  (x 7 = 0 ∧ hammingWeight x = 3) ∨ x = ![1, 1, 0, 0, 0, 0, 0, 1]

instance : DecidablePred tile36Pred := fun x => by
  unfold tile36Pred
  infer_instance

/-- The edge set of the tile, as strings in `Fin 8 → ZMod 2`. -/
def tile36Edges : Finset (Fin 8 → ZMod 2) := Finset.univ.filter tile36Pred

theorem mem_tile36Edges (x : Fin 8 → ZMod 2) : x ∈ tile36Edges ↔ tile36Pred x := by
  simp [tile36Edges]

/-- The tile has thirty-six edges. -/
theorem tile36Edges_card : tile36Edges.card = 36 := by
  decide +kernel

namespace Tile36

/-- The amplitude of the indicator as an integer vector in the basis `B4`. -/
def tgt (x : Fin 8 → ZMod 2) : Fin 4 → ℤ := if tile36Pred x then unitZ 1 else 0

theorem edgeInd_eq_ev (idx : Fin (2 ^ 8)) :
    edgeInd 8 tile36Edges idx = ev B4 (tgt (digitsP 2 8 idx)) := by
  unfold edgeInd tgt
  simp only [mem_tile36Edges]
  split_ifs
  · rw [ev_unitZ B4 (by norm_num) B4_zero]
    simp
  · rw [ev_zero]

/-- The scalar in front of the target: none. -/
noncomputable def scalar : ℂ := 1

def x0_0 : Fin 8 → ZMod 2 := ![1, 0, 0, 0, 0, 0, 0, 0]
def W0 : Fin 6 → Fin 8 → ZMod 2 := ![![1, 1, 0, 0, 0, 0, 0, 0], ![1, 0, 1, 0, 0, 0, 0, 0], ![1, 0, 0, 1, 0, 0, 0, 0], ![1, 0, 0, 0, 1, 0, 0, 0], ![1, 0, 0, 0, 0, 1, 0, 0], ![1, 0, 0, 0, 0, 0, 1, 0]]
def Q0 : Fin 6 → Fin 6 → ZMod 2 := ![![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0], ![0, 0, 0, 0, 0, 0]]
def l0 : Fin 6 → ZMod (stabPeriod 2) := ![0, 0, 0, 0, 0, 0]
def piv0 : Fin 6 → Fin 8 := ![1, 2, 3, 4, 5, 6]
theorem piv0_ok : ∀ j j', W0 j (piv0 j') = if j = j' then 1 else 0 := by
  decide +kernel
noncomputable def t0 : Fin (2 ^ 8) → ℂ := stabTerm 2 8 6 x0_0 W0 Q0 l0
theorem t0_isStab : IsStabP 2 t0 :=
  isStabP_stabTerm 2 8 6 _ _ _ _ (affinePtP_injective_of_pivots _ _ piv0 piv0_ok)
def C0 : Fin 4 → ℤ := ![1, 0, 0, 0]

def x0_1 : Fin 8 → ZMod 2 := ![1, 0, 0, 0, 0, 0, 0, 0]
def W1 : Fin 6 → Fin 8 → ZMod 2 := ![![1, 1, 0, 0, 0, 0, 0, 0], ![1, 0, 1, 0, 0, 0, 0, 0], ![1, 0, 0, 1, 0, 0, 0, 0], ![1, 0, 0, 0, 1, 0, 0, 0], ![1, 0, 0, 0, 0, 1, 0, 0], ![1, 0, 0, 0, 0, 0, 1, 0]]
def Q1 : Fin 6 → Fin 6 → ZMod 2 := ![![0, 1, 1, 1, 1, 1], ![0, 0, 1, 1, 1, 1], ![0, 0, 0, 1, 1, 1], ![0, 0, 0, 0, 1, 1], ![0, 0, 0, 0, 0, 1], ![0, 0, 0, 0, 0, 0]]
def l1 : Fin 6 → ZMod (stabPeriod 2) := ![0, 0, 0, 0, 0, 0]
def piv1 : Fin 6 → Fin 8 := ![1, 2, 3, 4, 5, 6]
theorem piv1_ok : ∀ j j', W1 j (piv1 j') = if j = j' then 1 else 0 := by
  decide +kernel
noncomputable def t1 : Fin (2 ^ 8) → ℂ := stabTerm 2 8 6 x0_1 W1 Q1 l1
theorem t1_isStab : IsStabP 2 t1 :=
  isStabP_stabTerm 2 8 6 _ _ _ _ (affinePtP_injective_of_pivots _ _ piv1 piv1_ok)
def C1 : Fin 4 → ℤ := ![(-1), 0, 0, 0]

def x0_2 : Fin 8 → ZMod 2 := ![1, 1, 0, 0, 0, 0, 0, 1]
def W2 : Fin 1 → Fin 8 → ZMod 2 := ![![0, 0, 1, 1, 1, 1, 1, 1]]
def Q2 : Fin 1 → Fin 1 → ZMod 2 := ![![0]]
def l2 : Fin 1 → ZMod (stabPeriod 2) := ![2]
def piv2 : Fin 1 → Fin 8 := ![7]
theorem piv2_ok : ∀ j j', W2 j (piv2 j') = if j = j' then 1 else 0 := by
  decide +kernel
noncomputable def t2 : Fin (2 ^ 8) → ℂ := stabTerm 2 8 1 x0_2 W2 Q2 l2
theorem t2_isStab : IsStabP 2 t2 :=
  isStabP_stabTerm 2 8 1 _ _ _ _ (affinePtP_injective_of_pivots _ _ piv2 piv2_ok)
def C2 : Fin 4 → ℤ := ![2, 0, 0, 0]

def Den : ℤ := 2

/-- The integer side of `Σ_j C_j · σ_j` at a digit string. -/
def rhsZ (x : Fin 8 → ZMod 2) : Fin 4 → ℤ :=
  termZ MI4 C0 x0_0 W0 Q0 l0 piv0 x
    + termZ MI4 C1 x0_1 W1 Q1 l1 piv1 x
    + termZ MI4 C2 x0_2 W2 Q2 l2 piv2 x

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
/-- The identity on integer vectors, decided by the kernel at every index. -/
theorem key : ∀ idx : Fin (2 ^ 8), Den • tgt (digitsP 2 8 idx) = rhsZ (digitsP 2 8 idx) := by
  decide +kernel

noncomputable def terms : Fin 3 → (Fin (2 ^ 8) → ℂ) :=
  ![t0, t1, t2]
def Cs : Fin 3 → Fin 4 → ℤ := ![C0, C1, C2]

theorem terms_isStab : ∀ j, IsStabP 2 (terms j) := by
  intro j
  fin_cases j
  exacts [t0_isStab, t1_isStab, t2_isStab]

set_option linter.unusedSimpArgs false in
/-- **Equation (tile36)**: the indicator of the tile as a combination of the
    three terms. -/
theorem target_eq : edgeInd 8 tile36Edges = ∑ j, (scalar / 2 * ev B4 (Cs j)) • terms j := by
  funext idx
  have hk := congrArg (ev B4) (key idx)
  rw [ev_zsmul] at hk
  simp only [rhsZ, ev_add, Den, Int.cast_one, Int.cast_ofNat, one_mul, ev_termZ B4 MI4_represents piv0_ok, ev_termZ B4 MI4_represents piv1_ok, ev_termZ B4 MI4_represents piv2_ok] at hk
  have ht : edgeInd 8 tile36Edges idx = scalar * ev B4 (tgt (digitsP 2 8 idx)) := by
    have h := edgeInd_eq_ev idx
    unfold scalar
    linear_combination h
  rw [Finset.sum_apply, ht]
  simp only [Pi.smul_apply, smul_eq_mul, Fin.sum_univ_succ, Fin.sum_univ_zero, Matrix.cons_val_zero,
    Matrix.cons_val_succ, add_zero, terms, Cs, t0, t1, t2, stabTerm]
  linear_combination (scalar / 2) * hk

end Tile36

/-- **Rank at most `3` for the thirty-six-edge tile.** -/
theorem tile36_stabRankP_le_three : stabRankP 2 (edgeInd 8 tile36Edges) ≤ 3 :=
  stabRankP_le_of_terms 2 Tile36.terms _ Tile36.terms_isStab Tile36.target_eq

/-- Fixing the eighth vertex to `0` leaves `K^{(3)}_7`, that is `D(7, 3)`. -/
theorem tile36_sliceP_zero : sliceP 2 (edgeInd 8 tile36Edges) 0 = dickeVec 7 3 := by
  have key : ∀ x : Fin 7 → ZMod 2,
      tile36Pred (Fin.snoc x 0 : Fin 8 → ZMod 2) ↔ hammingWeight x = 3 := by
    decide +kernel
  funext idx
  simp only [sliceP, edgeInd, dickeVec, Equiv.apply_symm_apply, mem_tile36Edges, key]

/-- **Rank at least `3`**: the slice at the eighth vertex is `D(7, 3)`, of
    rank at least `3` by the linear lower bound. -/
theorem three_le_tile36_stabRankP : 3 ≤ stabRankP 2 (edgeInd 8 tile36Edges) := by
  have h := stabRankP_sliceP_le (edgeInd 8 tile36Edges) 0
  rw [tile36_sliceP_zero] at h
  have h' := dicke_linear_lower 7 3 (by norm_num) (by norm_num)
  omega

/-- **The thirty-six-edge tile has rank exactly `3`** (Proposition
    `prop:records`, `k = 3`, the finite statement): with `tile36Edges_card`,
    the efficiency `36/3 = 12`, so `c*_3 ≤ 1/12`. -/
theorem tile36_stabRankP_eq_three : stabRankP 2 (edgeInd 8 tile36Edges) = 3 :=
  le_antisymm tile36_stabRankP_le_three three_le_tile36_stabRankP

end StabRank
