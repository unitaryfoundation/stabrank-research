import Projector
open Projector

-- Current manuscript. Print the entire external interface in addition
-- to logical dependencies, as hypotheses do not show up in #print axioms.
#print Current.Spectrum
#check Current.decoder
#print axioms Current.decoder
#print axioms Current.half_cost
#print axioms Current.paired_rate
#check Current.paired_rate
#print axioms Current.t_linear
#check Current.t_linear
#print axioms Current.ccz_linear
#check Current.ccz_linear
#print axioms Current.finite_error
#check Current.finite_error
#print axioms Current.fixed_error
#check Current.fixed_error

-- Earlier high-precision and tower development.
#print axioms theorem_one
#print axioms theorem_one_refined
#print axioms theorem_two
#print axioms fixed_ccz
#print axioms reconstruct
#print axioms Byte.triple
#print axioms multiplier_count
#print axioms kernel_average
#print axioms amplify
#print axioms evaluation_weights
#print axioms independent
#check theorem_one
#check theorem_two
#print axioms fixed_approximate
#print axioms fixed_approximate_ccz
#print axioms powers_CCZ
#print axioms powers_T
#print axioms amplify_words
#print axioms transfer_rank
#print axioms fixed_T_bound
#print axioms fixed_CCZ_bound
#check fixed_T_bound
#check fixed_CCZ_bound
#print axioms four_T
#print axioms prepare
#print axioms high_precision
#check high_precision

#print axioms paper_precision
#check paper_precision
#print axioms precision_bounds
#check precision_bounds
#print axioms error_reduction
#check error_reduction
#print axioms tower_circuits
#check tower_circuits
#print axioms paper_fidelity
#check paper_fidelity
#print axioms paper_fixed
#check paper_fixed
#print axioms ccz_fidelity
#check ccz_fidelity
#print axioms ccz_fixed
#check ccz_fixed
#print axioms squared_exponent
#check squared_exponent
#print axioms fixed_asymptotic
#check fixed_asymptotic
#print axioms fidelity_all
#check fidelity_all
#print axioms fixed_all
#check fixed_all
