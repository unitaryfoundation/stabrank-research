/-
Axiom audit of the `thm:upper-d` modules (`Dicke/UpperD/`): every theorem
below should depend only on `propext`, `Classical.choice`, and
`Quot.sound`.
-/
import Dicke.UpperD.Transfer

namespace StabRank

-- Letters: the basis, the parity injectivity, the count
#print axioms blockPow_eq_sum
#print axioms eq_of_par_sums
#print axioms card_letterCounts_le
#print axioms stabRankP_blockPow_le
-- Shift: the circuit and its classical invariant
#print axioms toffoliCountN_fullN
#print axioms groupsInv
-- Transfer: the assembly and the theorem
#print axioms transfer_of_circuit_pred
#print axioms opsD_class
#print axioms stabRankP_deltaMu_le
#print axioms upper_d

end StabRank
