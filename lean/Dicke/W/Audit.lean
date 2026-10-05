/-
Axiom audit of the W-theorem modules: every theorem below should depend
only on `propext`, `Classical.choice`, and `Quot.sound`; the two previously open
statements of `Statement.lean` no longer report `sorryAx`; all are
proved.
-/
import Dicke.W.Pairing

namespace StabRank

#print axioms wVec_wLike
#print axioms IsStabP.pauliVec
#print axioms pauliVec_pauliVec
#print axioms stabRankP_pauliVec_eq
#print axioms pauliProj_pauliProj
#print axioms stabRank_le_of_linearMap_kill
#print axioms permVec_pauliProj
#print axioms cnot_pauliProj
#print axioms permVec_swapLast_pauliProj
#print axioms sgate_pauliProj
#print axioms czgate_pauliProj
#print axioms IsHermPauli.sgate
#print axioms IsHermPauli.czgate
#print axioms pauliProj_stab_single
#print axioms pauliProj_stab_zero_zero
#print axioms IsStabP.pauliProj
#print axioms stabRankP_pauliProj_le
#print axioms stabRankP_pauliProj_add_one_le
#print axioms exists_dual_vector
#print axioms exists_pauli_eigen_of_stabVecP
#print axioms IsStabP.point_or_eigen
#print axioms IsStabP.exists_killing_proj
#print axioms suppCard_le_card_of_points
#print axioms projsep
#print axioms WLike.slice_pauliProj
#print axioms WLike.exists_wLike_le
#print axioms w_weighted_lower
#print axioms w_lower
#print axioms dicke_linear_lower
#print axioms isStabP_twoPoint
#print axioms w_upper
#print axioms w_theorem

end StabRank
