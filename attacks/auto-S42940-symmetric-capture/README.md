# auto-S42940-symmetric-capture

## Card

[[S42940]] (Conjecture CAP_poly: $f^*(d)=\sup_n\sup_W\|P_WT^{\otimes n}\|^2/F^n\le Ad^C$ over $d$-dimensional stabilizer spans $W$). Priority normal, live (in Weights), no attempts recorded. It reaches the goal [[S41800]] through [[S42943]] (CAP_poly implies TE) and [[S41584]]. Agent D, run 19, 2026-12-02. Reserved ids: S43700-S43739 (PR 119 holds S43660-S43699).

## Why this card

CAP_poly concerns $T^{\otimes n}$ itself, not general low-rank vectors, so the symmetries of $T^{\otimes n}$ are available. Every proved bound on $f^*$ so far ([[S2305]], [[S42860]], the merge bound) is vector-blind. Hypothesis (exploratory): symmetrising over the Clifford stabilizer of $T^{\otimes n}$ (qubit permutations and the single-qubit Clifford fixing $|T\rangle$) either gives an exact handle on spans invariant under these symmetries or shows where invariant spans could beat $d^CF^n$.

## Method

1. Exact capture formulas: the $Z$-translate identity $\sum_x\|P_WZ^xT^{\otimes n}\|^2=\dim W$, and, for permutation-invariant $W$, the reduction of the capture to the symmetric subspace, with $\dim W$ read off the Schur-Weyl isotypic decomposition.
2. Orbit spans $W=\mathrm{span}(S_n\cdot s)$ of stabilizer states $s=|a\rangle^{\otimes(n-k)}\otimes\sigma$: compute $\mathrm{cap}_W/F^n$ and $\dim W$, and test whether they can beat SA_T ([[S41673]]) or any power $d^C$.

## Log

- 2026-12-02 claim opened.
