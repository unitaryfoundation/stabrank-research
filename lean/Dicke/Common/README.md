# Shared modules

`SpanRank.lean` defines the spanning number `stabRankSub p U` of a subspace
`U` (the paper's `χ(U)`), with its agreement with `stabRankP`, monotonicity,
`χ(ψ) ≤ χ(U)` for `ψ ∈ U`, and the dimension lower bound. Both
`Dicke/Span/` and `Dicke/Lift/` import it.

The product vectors `φ_z^{⊗ m}` and the symmetric subspace already live in
`Dicke/Span/Sym.lean` as `StabRank.phiPow z m` (amplitude `z^{|x|}`, with
`phiPow_apply`, `phiPow_eq_sum`, `phiPow_mem_symSpace`, and the stabilizer
cases `isStabP_phiPow_zero/one/neg_one/I` in `Dicke/Span/Small.lean`) and
`StabRank.symSpace m` (the span of `dickeVec m k`, `k ≤ m`, with
`symSpace_le_iff`, `dickeVec_mem_symSpace`, `finrank_symSpace`, and
`succ_le_stabRankSub_symSpace`). Import `Dicke.Span.Sym` and use these
names rather than redefining them (`Dicke/Lift/Phi.lean` imports them and
adds `phiPow_eq_sum_range`, `phiPow_add`, `sliceP_phiPow`, and
`symSpace_le_iff_nat`); `hammingWeight_le`, `wtStr`, and
`dickeVec_eq_zero_of_lt` are there too.
