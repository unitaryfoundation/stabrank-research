/-
Axiom audit of the layer-constant modules `Dicke/Layer/`: every theorem
below should depend only on `propext`, `Classical.choice`, and `Quot.sound`,
and none on `sorryAx`. The modules are `Hypergraph` (edge indicators, the
padding map, the tiling and packing inequalities), `Restrict` (coordinate
restriction and slice monotonicity), `Product` (the join of two hypergraphs
and the product inequality), `Tile16` (the sixteen-edge tile of rank three),
`Tile36` (the thirty-six-edge tile of rank three), `Records` (the
`k = 4, 5, 6` records as joins of the tiles), and `Copy` (a copy of a
hypergraph has exactly the rank of the original).
-/
import Dicke.Layer.Hypergraph
import Dicke.Layer.Restrict
import Dicke.Layer.Product
import Dicke.Layer.Tile16
import Dicke.Layer.Tile36
import Dicke.Layer.Records
import Dicke.Layer.Copy

namespace StabRank

-- Hypergraph
#print axioms dickeVec_eq_edgeInd
#print axioms layer_card
#print axioms stabRankP_sum_le
#print axioms edgeInd_biUnion
#print axioms stabRankP_edgeInd_biUnion_le
#print axioms stabRankP_edgeInd_le_card
#print axioms extLin_injective
#print axioms affinePtP_extLin
#print axioms IsStabP.padVec
#print axioms stabRankP_padVec_le
#print axioms edgeInd_image_eq_padVec
#print axioms stabRankP_edgeInd_image_le
#print axioms dicke_packing_le
#print axioms dicke_tiling_le

-- Restrict
#print axioms sliceP_edgeInd
#print axioms stabRankP_edgeRestrict_le
#print axioms mem_edgeRestrictMany
#print axioms stabRankP_edgeRestrictMany_le
#print axioms edgeRestrictMany_layer
#print axioms stabRankP_dickeVec_le_of_restrict

-- Product
#print axioms edgeJoin_card
#print axioms edgeInd_edgeJoin
#print axioms stabRankP_edgeJoin_le
#print axioms edgeJoin_layer_subset

-- Tile16
#print axioms tile16Edges_card
#print axioms Tile16.target_eq
#print axioms tile16_stabRankP_le_three
#print axioms tile16_sliceP_one
#print axioms three_le_tile16_stabRankP
#print axioms tile16_stabRankP_eq_three

-- Tile36
#print axioms tile36Edges_card
#print axioms Tile36.target_eq
#print axioms tile36_stabRankP_le_three
#print axioms tile36_sliceP_zero
#print axioms three_le_tile36_stabRankP
#print axioms tile36_stabRankP_eq_three

-- Records
#print axioms tile4Edges_card
#print axioms tile4Edges_subset_layer
#print axioms tile_4_stabRankP_le
#print axioms tile5Edges_card
#print axioms tile5Edges_subset_layer
#print axioms tile_5_stabRankP_le
#print axioms tile6Edges_card
#print axioms tile6Edges_subset_layer
#print axioms tile_6_stabRankP_le

-- Copy
#print axioms sliceMany_apply
#print axioms stabRankP_sliceMany_le
#print axioms extendPerm_apply
#print axioms append_zero_comp_extendPerm
#print axioms stabRankP_unpadVec_le
#print axioms unpadVec_edgeInd_image
#print axioms stabRankP_edgeInd_image_eq
#print axioms stabRankP_edgeInd_image_layer

end StabRank
