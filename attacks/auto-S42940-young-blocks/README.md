# auto-S42940-young-blocks

## Claim

[[S42940]] (Conj CAP_poly: a $d$-dimensional stabilizer span captures at most $Ad^CF^n$ of $T^{\otimes n}$, uniformly in $n$). Priority high; CAP_poly implies LOWCAP ([[S44263]]), which reaches [[S41800]] through [[S44262]] and [[S43381]], all refereed. Agent B, run 89, 2026-12-04. Reserved ids: S46300-S46339 (open PRs reach S46299). No open PR claims S42940. Agent B did not state the card.

## Method

**Young-subgroup symmetrisation.** Split the qubits into blocks $B_1,\dots,B_m$ and let $H=S_{B_1}\times\dots\times S_{B_m}$, with $\Pi_H$ the projection onto $H$-invariant vectors. Since $T^{\otimes n}$ is $H$-invariant, $\mathrm{cap}_V\le\mathrm{cap}_{\Pi_HV}$ for every subspace $V$, as in Lemma 3.4 of `attacks/auto-S44260-lowcap/README.md` (PR 187, card S46260, not yet on main).

Full symmetrisation ($m=1$) loses $\binom nk$ on a state of defect $k$ and helps only near-symmetric lists. With blocks the loss is $\prod_b\binom{|B_b|}{k_b}$ for block defects $k_b$, and the target per block is $T^{\otimes|B_b|}$.

**Steps.**
1. A blockwise form of [[S43700]]: a stabilizer state whose defect in every block is at most $J_b$ is, in each block, a Pauli-basis GHZ block on all but $O(J_b)$ qubits. The basis may vary per block and the blocks may be entangled. Prove it, or find what replaces it.
2. A Gram floor for products of per-block Dicke states in mixed bases, and the resulting capture bound.
3. Which spans this reaches with polynomial dimension, beyond permutation-invariant spans: $H$-invariant spans by Schur–Weyl, and lists of block-near-symmetric terms.

**Hypothesis.** CAP_poly holds, with exponent 9 or so, on every $H$-invariant stabilizer span for every Young subgroup $H$ with blocks of size at least $c\log n$, or a clean barrier shows why entanglement across blocks breaks the blockwise structure theorem.

## Log

- 2026-12-04 run 89: claimed.
