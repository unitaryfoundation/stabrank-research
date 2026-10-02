/-
Axiom audit of every final theorem of the Dicke modules: each `#print axioms`
line must list only `propext`, `Classical.choice`, and `Quot.sound`. Compile
with `tools/compile.sh Dicke/Audit` after the other modules.
-/
import Dicke.DickeGeneral
import Dicke.DickeW4Rank2
import Dicke.DickeD42Rank2
import Dicke.DickeD52Rank2
import Dicke.DickeW5SymRank3
import Dicke.DickeW5PairsRank3
import Dicke.DickeW6Rank3
import Dicke.DickeW7Rank4
import Dicke.DickeW8Rank4
import Dicke.DickeD62Rank3
import Dicke.DickeD63Rank2
import Dicke.DickeD73Rank3
import Dicke.DickeD84Rank3
import Dicke.DickeD72Rank6
import Dicke.DickeD83Rank6
import Dicke.DickeD82Rank7
import Dicke.DickeD82Rank6
import Dicke.Toffoli
import Dicke.Erasure
import Dicke.TransferN3
import Dicke.TransferN4
import Dicke.TransferN5
import Dicke.TransferN6
import Dicke.TransferN7
import Dicke.TransferN8
import Dicke.TransferGeneral
import Dicke.TransferCount
import Dicke.Bridge
import Dicke.Catalysis
import Dicke.Concentration
import Dicke.Converse
open StabRank
#print axioms StabRank.stabRankP_dickeVec_ge_max
#print axioms StabRank.stabRankP_dickeVec_le_succ_left
#print axioms StabRank.stabRankP_dickeVec_le_succ_right
#print axioms StabRank.IsStabP.support_affine
#print axioms StabRank.dickeVec_stabRankP_gt_one
#print axioms StabRank.dickeVec_stabRankP_gt_one_4_1
#print axioms StabRank.dickeVec_stabRankP_gt_one_8_4
#print axioms StabRank.dicke_4_1_stabRankP_le_two
#print axioms StabRank.dicke_4_2_stabRankP_le_two
#print axioms StabRank.dicke_5_2_stabRankP_le_two
#print axioms StabRank.dicke_5_1_sym_stabRankP_le_three
#print axioms StabRank.dicke_5_1_pairs_stabRankP_le_three
#print axioms StabRank.dicke_6_1_stabRankP_le_three
#print axioms StabRank.dicke_7_1_stabRankP_le_four
#print axioms StabRank.dicke_8_1_stabRankP_le_four
#print axioms StabRank.dicke_6_2_stabRankP_le_three
#print axioms StabRank.dicke_6_3_stabRankP_le_two
#print axioms StabRank.dicke_7_3_stabRankP_le_three
#print axioms StabRank.dicke_8_4_stabRankP_le_three
#print axioms StabRank.dicke_7_2_stabRankP_le_six
#print axioms StabRank.dicke_8_3_stabRankP_le_six
#print axioms StabRank.dicke_8_2_stabRankP_le_seven
#print axioms StabRank.dicke_8_2_stabRankP_le_six
-- Transfer modules: rank monotonicity (a), injection (b), erasure (c), the
-- four-T Toffoli (d), and the sanity theorem (e).
#print axioms StabRank.stabRank_le_of_linearMap
#print axioms StabRank.stabRankP_le_of_map
#print axioms StabRank.stabRankP_le_of_map_smul
#print axioms StabRank.IsStabP.permVec_affine
#print axioms StabRank.stabRankP_permVec_affine_eq
#print axioms StabRank.IsStabP.phaseVec
#print axioms StabRank.stabRankP_phaseVec_le
#print axioms StabRank.stabRankP_tensorP_eq_of_isStabP
#print axioms StabRank.IsStabP.zProjLast
#print axioms StabRank.stabRankP_zProjLast_le
#print axioms StabRank.IsStabP.plusSlice
#print axioms StabRank.stabRankP_plusSlice_le
#print axioms StabRank.IsStabP.hadLast
#print axioms StabRank.stabRankP_hadLast_le
#print axioms StabRank.IsStabP.xProjLast
#print axioms StabRank.stabRankP_xProjLast_le
#print axioms StabRank.IsStabP.had
#print axioms StabRank.IsStabP.xproj
#print axioms StabRank.IsStabP.zproj
#print axioms StabRank.stabRankP_had_le
#print axioms StabRank.stabRankP_xproj_le
#print axioms StabRank.stabRankP_zproj_le
#print axioms StabRank.injection_slice
#print axioms StabRank.injection_slice_inv
#print axioms StabRank.injection_zproj
#print axioms StabRank.garbage_erasure
#print axioms StabRank.garbage_erasure_half
#print axioms StabRank.garbage_erasure_rank
#print axioms StabRank.toffoli_core
#print axioms StabRank.toffoliGadget_eq
#print axioms StabRank.toffoliGadget_tensorP
#print axioms StabRank.stabRankP_toffoliGadget_le
#print axioms StabRank.stabRankP_toffoliVec_le
#print axioms StabRank.stabRankP_toffoliVec_le_mul
#print axioms StabRank.toffoli3_gadget_eq
#print axioms StabRank.toffoli3_rank_le
-- Phase 2: gate lists, gadget substitution, assembly, and the n = 3 transfer.
#print axioms StabRank.stabRankP_liftGates_le
#print axioms StabRank.liftGates_start
#print axioms StabRank.finish_graphVec
#print axioms StabRank.graphVec_zero_eq_dickeVec
#print axioms StabRank.transfer_of_circuit
#print axioms StabRank.gates3_class
#print axioms StabRank.dicke_3_transfer
#print axioms StabRank.dicke_4_transfer
#print axioms StabRank.dicke_5_transfer
#print axioms StabRank.dicke_6_transfer
#print axioms StabRank.dicke_7_transfer
#print axioms StabRank.dicke_8_transfer
-- M3a: the carry-save circuit for every n and the linear transfer.
#print axioms StabRank.level_spec
#print axioms StabRank.levels_spec
#print axioms StabRank.weightCircuitN_spec
#print axioms StabRank.gatesFin_class
#print axioms StabRank.tN_le
#print axioms StabRank.dicke_transfer_count
#print axioms StabRank.dicke_transfer_linear
-- M3b: the exact count n - h(n).
#print axioms StabRank.tcount_eq
#print axioms StabRank.tN_eq
#print axioms StabRank.dicke_transfer
-- M4: the bridge to the library's H-type state.
#print axioms StabRank.had_mixVec
#print axioms StabRank.sgate_mixVec
#print axioms StabRank.word_tAmp
#print axioms StabRank.word_hAmp1
#print axioms StabRank.stabRankP_powVecP_le_of_word
#print axioms StabRank.stabRankP_hVec_eq_magicT
#print axioms StabRank.dicke_transfer_h
#print axioms StabRank.dicke_3_transfer_h
-- M5a: one catalytic round and chi(T^3) <= 2 chi(CCZ).
#print axioms StabRank.round_core
#print axioms StabRank.round_cczState
#print axioms StabRank.stabRankP_round_le
#print axioms StabRank.round_cczVec
#print axioms StabRank.stabRankP_magicT_one_le_two
#print axioms StabRank.stabRankP_magicT_three_le_tensor
#print axioms StabRank.stabRankP_magicT_three_le
-- M5b: the six-copy concentration and chi(CCZ) <= chi(psi^6), chi(T^3) <= 2 chi(psi^6).
#print axioms StabRank.parC_zproj_parC
#print axioms StabRank.flipD_conj
#print axioms StabRank.xi_core
#print axioms StabRank.xiBlock_cczState
#print axioms StabRank.stabRankP_xiBlock_le
#print axioms StabRank.xiBlock_psiVec
#print axioms StabRank.stabRankP_cczVec_le
#print axioms StabRank.converse_transfer_one
-- M5c: the assembly for every k.
#print axioms StabRank.stabRankP_mixVec_eq_magicT
#print axioms StabRank.tCount_ampB_final
#print axioms StabRank.stabRankP_start_le
#print axioms StabRank.stabRankP_phaseA
#print axioms StabRank.stabRankP_phaseB
#print axioms StabRank.converse_transfer
#check @StabRank.dicke_transfer
#check @StabRank.dicke_transfer_h
#check @StabRank.stabRankP_hVec_eq_magicT
#check @StabRank.stabRankP_magicT_three_le
#check @StabRank.round_cczState
#check @StabRank.stabRankP_cczVec_le
#check @StabRank.converse_transfer_one
#check @StabRank.xiBlock_cczState
#check @StabRank.converse_transfer
#check @StabRank.stabRankP_mixVec_eq_magicT
#check @StabRank.dicke_transfer_count
#check @StabRank.dicke_transfer_linear
#check @StabRank.dicke_8_transfer
#check @StabRank.transfer_of_circuit
#check @StabRank.dicke_3_transfer
#check @StabRank.stabRankP_le_of_map
#check @StabRank.IsStabP.plusSlice
#check @StabRank.injection_slice
#check @StabRank.garbage_erasure
#check @StabRank.toffoliGadget_tensorP
#check @StabRank.stabRankP_toffoliVec_le
#check @StabRank.dicke_8_2_stabRankP_le_seven
#check @StabRank.dicke_8_2_stabRankP_le_six
#check @StabRank.dickeVec_stabRankP_gt_one
#check @StabRank.stabRankP_dickeVec_ge_max
