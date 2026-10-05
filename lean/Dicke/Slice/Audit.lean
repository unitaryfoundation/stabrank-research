/-
Axiom audit of the slice-lemma modules (`Dicke/Slice/`, `lem:slice` of the
paper): every theorem below should depend only on `propext`,
`Classical.choice`, and `Quot.sound`.
-/
import Dicke.Slice.Optimal

namespace StabRank

-- Basic: item 1, the restriction of decompositions, rank monotonicity
#print axioms glueP_sliceP
#print axioms slice_item1
#print axioms slice_decomp
#print axioms stabRankP_slices_le
#print axioms stabRankP_le_glueP_left
#print axioms stabRankP_le_glueP_right
-- Pauli: item 2
#print axioms exists_pauli_eigen_row
#print axioms IsStabP.exists_eigen_last_one
#print axioms IsStabP.sliceP_one_eq_pauli
#print axioms IsStabP.sliceP_zero_eq_pauli
#print axioms stabRankP_glueP_comm
-- Controlled: item 3 (the lifts)
#print axioms isQuadPhase_czPhase
#print axioms isStabP_glueP_zero
#print axioms isStabP_glueP_pauli
#print axioms isStabP_lift
-- Optimal: item 4 and the lifting criterion
#print axioms optimal_terms
#print axioms slice_item4
#print axioms exists_fin_decomp
#print axioms stabRankP_glueP_eq_iff
#print axioms slice_item4_exchanged
#print axioms stabRankP_glueP_eq_iff'

end StabRank
