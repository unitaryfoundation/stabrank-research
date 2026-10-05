/-
Axiom audit of the spanning-number modules: every theorem below should
depend only on `propext`, `Classical.choice`, and `Quot.sound`.
-/
import Dicke.Span.Spanning
import Dicke.Span.Submult
import Dicke.Span.Middle
import Dicke.Span.Small
import Dicke.Span.Generic
import Dicke.Span.Finite
import Dicke.Span.Bound

namespace StabRank

#print axioms stabRankSub_span_singleton
#print axioms stabRankSub_mono
#print axioms stabRankP_le_stabRankSub
#print axioms finrank_le_stabRankSub
#print axioms stabRankP_le_card_of_span
#print axioms stabRankSub_span_range_le_sum
#print axioms finrank_symSpace
#print axioms succ_le_stabRankSub_symSpace
#print axioms phiPow_mem_symSpace
#print axioms stabRankSub_symSpace_add_le
#print axioms stabRankP_dickeVec_le_middle
#print axioms stabRankSub_symSpace_le_middle
#print axioms stabRankP_magicT_le_stabRankSub_symSpace
#print axioms middle_layer
#print axioms stabRankSub_symSpace_small
#print axioms stabLines_finite
#print axioms isGreatest_stabRankSub
#print axioms thm_spanning_generic
#print axioms stabRankSub_symSpace_le_finiteBound_of
#print axioms finiteBound_le_real
#print axioms stabRankSub_symSpace_le_real_of
#print axioms liftStep
#print axioms stabRankSub_symSpace_lift
#print axioms stabRankSub_symSpace_le_finiteBound
#print axioms stabRankSub_symSpace_le_real
#print axioms stabRankP_le_real
#print axioms stabRankP_dickeVec_middle_le_real
#print axioms stabRankP_magicT_le_real
#print axioms stabRankSub_symSpace_five
#print axioms stabRankSub_symSpace_fourteen_le

end StabRank
