/-
Axiom audit of the symmetry layer `Dicke/Sym/`: every theorem below should
depend only on `propext`, `Classical.choice`, and `Quot.sound`, and on no
other axiom.
-/
import Dicke.Sym.Bipartite

namespace StabRank

#print axioms pauliVec_comp
#print axioms pauliVec_comm
#print axioms neg_one_pow_eq_one_of_eigen
#print axioms herm_eigen_pm
#print axioms exists_perp_of_not_mem
#print axioms zPauli_eigen_of_perp
#print axioms exists_pauli_eigen_of_mem
#print axioms IsStabP.eigen_or_anticomm_kill
#print axioms pauliProj_pauliProj_of_anticomm
#print axioms stabRankP_pauliProj_eq_of_anticomm
#print axioms symmetry_terms
#print axioms symmetry_terms_eigen
#print axioms symmetry_terms_eq
#print axioms symmetry_comm
#print axioms WBlock.restrict
#print axioms WBlock.prod_card_le_suppCard
#print axioms zres_zres_pauliProj
#print axioms WBlock.blockBound_le
#print axioms WBlock.sum_ceil_le
#print axioms wBlock_tensorP_wVec
#print axioms two_block_lower
#print axioms gamma_additive_lower
#print axioms tensorP_wVec_terms_zsym
#print axioms tensorP_wVec_terms_odd_odd
#print axioms gamma_ge_half_sum
#print axioms pauliVec_one_dickeVec
#print axioms dicke_terms_parity
#print axioms proj_proj_dickeVec_two
#print axioms gamma_le_dicke_two
#print axioms dickeVec_two_split
#print axioms dicke_two_double_le

end StabRank
