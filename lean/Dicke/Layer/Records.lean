/-
**The records at `k = 4, 5, 6`** (Proposition `prop:records` of the paper,
the last three values; note 06g, Table 1): `c*_4 ≤ 9/256`, `c*_5 ≤ 1/64`,
`c*_6 ≤ 27/4096` come from the products of the two tiles,

  tile_4 = tile16 * tile16   (14 vertices, 4-uniform, 256 edges, rank ≤ 9),
  tile_5 = tile16 * tile36   (15 vertices, 5-uniform, 576 edges, rank ≤ 9),
  tile_6 = tile16 * tile_4   (21 vertices, 6-uniform, 4096 edges, rank ≤ 27),

where `H1 * H2` is the join of `Dicke.Layer.Product` (edges `F1 ∪ F2` on
disjoint vertex sets). The explicit decomposition of each record is the
tensor product of the tile decompositions of `Dicke.Layer.Tile16` and
`Dicke.Layer.Tile36` (9, 9, and 27 terms), and the rank bound is
`stabRankP_edgeJoin_le`, the product inequality, applied to the two
kernel-checked tile identities; a pointwise kernel check of the product
identities themselves would run over `2^14`, `2^15`, and `2^21` digit strings
and is not attempted. The efficiencies are `256/9`, `576/9 = 64`, and
`4096/27`, the reciprocals of the three bounds.
-/
import Dicke.Layer.Product
import Dicke.Layer.Tile16
import Dicke.Layer.Tile36

namespace StabRank

open Stabilizer

/-! ### Uniformity of the tiles and of joins -/

theorem tile16Edges_subset_layer : tile16Edges ⊆ layer 7 2 := by
  decide +kernel

theorem tile36Edges_subset_layer : tile36Edges ⊆ layer 8 3 := by
  decide +kernel

theorem edgeJoin_subset_edgeJoin {n m : ℕ} {E1 F1 : Finset (Fin n → ZMod 2)}
    {E2 F2 : Finset (Fin m → ZMod 2)} (h1 : E1 ⊆ F1) (h2 : E2 ⊆ F2) :
    edgeJoin E1 E2 ⊆ edgeJoin F1 F2 := by
  intro z hz
  rw [mem_edgeJoin] at hz ⊢
  exact ⟨h1 hz.1, h2 hz.2⟩

/-! ### `k = 4`: two sixteen-edge tiles -/

/-- The `4`-uniform record on `14` vertices: `tile16 * tile16`. -/
def tile4Edges : Finset (Fin (7 + 7) → ZMod 2) := edgeJoin tile16Edges tile16Edges

theorem tile4Edges_card : tile4Edges.card = 256 := by
  rw [tile4Edges, edgeJoin_card, tile16Edges_card]

theorem tile4Edges_subset_layer : tile4Edges ⊆ layer (7 + 7) (2 + 2) :=
  (edgeJoin_subset_edgeJoin tile16Edges_subset_layer tile16Edges_subset_layer).trans
    (edgeJoin_layer_subset 7 7 2 2)

/-- **The `k = 4` record**: `256` edges, rank at most `9`, so `c*_4 ≤ 9/256`. -/
theorem tile_4_stabRankP_le : stabRankP 2 (edgeInd (7 + 7) tile4Edges) ≤ 9 := by
  refine le_trans (stabRankP_edgeJoin_le _ _) ?_
  exact Nat.mul_le_mul tile16_stabRankP_le_three tile16_stabRankP_le_three

/-! ### `k = 5`: a sixteen-edge and a thirty-six-edge tile -/

/-- The `5`-uniform record on `15` vertices: `tile16 * tile36`. -/
def tile5Edges : Finset (Fin (7 + 8) → ZMod 2) := edgeJoin tile16Edges tile36Edges

theorem tile5Edges_card : tile5Edges.card = 576 := by
  rw [tile5Edges, edgeJoin_card, tile16Edges_card, tile36Edges_card]

theorem tile5Edges_subset_layer : tile5Edges ⊆ layer (7 + 8) (2 + 3) :=
  (edgeJoin_subset_edgeJoin tile16Edges_subset_layer tile36Edges_subset_layer).trans
    (edgeJoin_layer_subset 7 8 2 3)

/-- **The `k = 5` record**: `576` edges, rank at most `9`, so `c*_5 ≤ 1/64`. -/
theorem tile_5_stabRankP_le : stabRankP 2 (edgeInd (7 + 8) tile5Edges) ≤ 9 := by
  refine le_trans (stabRankP_edgeJoin_le _ _) ?_
  exact Nat.mul_le_mul tile16_stabRankP_le_three tile36_stabRankP_le_three

/-! ### `k = 6`: three sixteen-edge tiles -/

/-- The `6`-uniform record on `21` vertices: `tile16 * (tile16 * tile16)`. -/
def tile6Edges : Finset (Fin (7 + (7 + 7)) → ZMod 2) := edgeJoin tile16Edges tile4Edges

theorem tile6Edges_card : tile6Edges.card = 4096 := by
  rw [tile6Edges, edgeJoin_card, tile16Edges_card, tile4Edges_card]

theorem tile6Edges_subset_layer : tile6Edges ⊆ layer (7 + (7 + 7)) (2 + (2 + 2)) :=
  (edgeJoin_subset_edgeJoin tile16Edges_subset_layer tile4Edges_subset_layer).trans
    (edgeJoin_layer_subset 7 (7 + 7) 2 (2 + 2))

/-- **The `k = 6` record**: `4096` edges, rank at most `27`, so
    `c*_6 ≤ 27/4096`. -/
theorem tile_6_stabRankP_le : stabRankP 2 (edgeInd (7 + (7 + 7)) tile6Edges) ≤ 27 := by
  refine le_trans (stabRankP_edgeJoin_le _ _) ?_
  exact Nat.mul_le_mul tile16_stabRankP_le_three tile_4_stabRankP_le

end StabRank
