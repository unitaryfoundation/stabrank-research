/-
Axiom audit of the lifting modules `Dicke/Lift/`: every theorem below
should depend only on `propext`, `Classical.choice`, and `Quot.sound`.
-/
import Dicke.Lift.Lift
import Dicke.Lift.Basis

namespace StabRank.Lift

#print axioms fiveblock
#print axioms phiPow_eq_sum_liftLast
#print axioms symSub_le_of_forall_phiPow_mem
#print axioms StabRank.IsStabP.liftLast
#print axioms isStabP_blockMap_pauliJ
#print axioms liftLast_ne_zero
#print axioms symSub_le_span_liftSet
#print axioms liftSet_isStabP
#print axioms liftSet_card_le
#print axioms stabRankSub_symSub_add_five_le
#print axioms symSpan_lift
#print axioms symSpan_le_of_le
#print axioms span_slotFam_eq
#print axioms slotFam_linearIndependent
#print axioms blockMap_injective

end StabRank.Lift
